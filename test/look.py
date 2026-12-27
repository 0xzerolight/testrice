#!/usr/bin/env python3
"""Opens setups as a person would, on a desktop nobody sees (desk.py), tries the keys their hint promises, and leaves pictures.

    python3 test/look.py [NAME ...]

For each setup: test/out/NAME.jpg, the desktop and then one picture per key, and what the setup itself complains about.
At the end it says whether anything was left running or changed in your own configuration."""
import hashlib, json, os, pathlib, subprocess, sys, time

sys.dont_write_bytecode = True
from PIL import Image
from desk import Desk
from guest import Guest

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "out"
RICES = HERE.parent / "rices"
COMPLAINTS = {"hyprland": "hyprctl configerrors", "niri": "niri validate 2>&1 | tail -3", "x11": "true"}


def mine():
    """The names, sizes and times of your own configuration files: they must be the same afterwards."""
    home = pathlib.Path.home()
    files = [p for top in ("hypr", "niri", "bspwm", "quickshell", "kitty", "gtk-3.0", "gtk-4.0", "fish", "kwinrc", "kdeglobals", "kxkbrc") for p in [home / ".config" / top, *(home / ".config" / top).rglob("*")]]
    files += [home / f for f in (".bashrc", ".zshrc", ".profile", ".xinitrc", ".NsCDE", ".icons", ".themes", ".local/share/fonts")]
    return hashlib.sha256(repr([(str(p), p.lstat().st_size, p.lstat().st_mtime) for p in sorted(files) if p.exists()]).encode()).hexdigest()


def look(name):
    rice = json.loads((RICES / name / "rice.json").read_text())
    desk = Desk()
    try:
        i = desk.input
        i.type(f"testrice {name}")
        t0 = time.time()
        i.tap("\n")
        desk.wait(lambda: "The desktop is up" in desk.says(), f"{name} to come up", 90)
        up = time.time() - t0
        i.go(820, 480)
        time.sleep(6)
        pictures = [desk.shot()[:950]]
        for keys in rice["try"]:
            if keys.startswith("hold "):  # a button on a welcome screen, which may still be drawing itself
                time.sleep(6)
                i.go(*map(int, keys.split()[1:]))
                i.click(hold=3)
            else:
                i.tap(*keys.split("+"))
            time.sleep(3)
            pictures.append(desk.shot()[:950])
        sheet = Image.new("RGB", (2 * 960, (len(pictures) + 1) // 2 * 556))
        for n, picture in enumerate(pictures):
            sheet.paste(Image.fromarray(picture).resize((960, 556)), (n % 2 * 960, n // 2 * 556))
        sheet.save(OUT / f"{name}.jpg", quality=88)
        said = Guest.at(desk.sockets()).sh(COMPLAINTS.get(rice["wm"], "true") + "; systemctl --failed --no-legend; systemctl --user --failed --no-legend; free -m | awk '/Mem/{print $3\" MB used\"}'")
        print(f"{name}: up after {up:.0f} s\n{said.strip()}\n", flush=True)
    finally:
        desk.close()


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    names = sys.argv[1:] or sorted(d.name for d in RICES.iterdir())
    if names[0] == "--one":
        look(names[1])
    else:
        before = mine()  # three at a time: each takes up to 6 GB
        for some in range(0, len(names), 3):
            for one in [subprocess.Popen([sys.executable, __file__, "--one", n]) for n in names[some:some + 3]]:
                one.wait()
        left = subprocess.run(["pgrep", "-fc", "^qemu-system.*name=opt/testrice/run"], capture_output=True, text=True).stdout.strip()
        cache = pathlib.Path(os.environ.get("XDG_CACHE_HOME") or pathlib.Path.home() / ".cache") / "testrice/throwaway"
        print(f"left behind: {left} machines, {len(list(cache.iterdir()))} files; own configuration {'untouched' if mine() == before else 'CHANGED'}")
