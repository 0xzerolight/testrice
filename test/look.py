#!/usr/bin/env python3
"""Opens setups as a person would, on a desktop nobody sees (desk.py), tries the keys their hint promises, and leaves pictures.

    python3 test/look.py [NAME ...]

A setup that is not installed is installed first. For each: test/out/NAME.jpg, the desktop and then one picture per key,
and what the setup itself complains about. At the end it says whether anything was left running or behind, or changed in
your own configuration; that, or a desktop that did not come up, fails it. Whether a desktop looks right, only the pictures say."""
import hashlib, json, os, pathlib, re, subprocess, sys, time

sys.dont_write_bytecode = True
from PIL import Image
from desk import Desk
from guest import Guest, installed

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "out"
RICES = HERE.parent / "rices"
COMPLAINTS = {"hyprland": "hyprctl configerrors", "niri": "niri validate 2>&1 | tail -3"}
CACHE = pathlib.Path(os.environ.get("XDG_CACHE_HOME") or pathlib.Path.home() / ".cache") / "testrice"


def mine():
    """The names, sizes and times of your own configuration files: they must be the same afterwards."""
    home = pathlib.Path.home()
    files = [p for top in ("hypr", "niri", "bspwm", "quickshell", "kitty", "gtk-3.0", "gtk-4.0", "fish", "kwinrc", "kdeglobals", "kxkbrc") for p in [home / ".config" / top, *(home / ".config" / top).rglob("*")]]
    files += [home / f for f in (".bashrc", ".zshrc", ".profile", ".xinitrc", ".NsCDE", ".icons", ".themes", ".local/share/fonts")]
    return hashlib.sha256(repr([(str(p), p.lstat().st_size, p.lstat().st_mtime) for p in sorted(files) if p.exists()]).encode()).hexdigest()


def there():
    """The machines that this checkout's testrice runs, and the files in testrice's folder."""
    # Another checkout may lie in a folder of this one, so what follows the path counts too: what a build mounts, or a desktop's session.
    ours = f"^qemu-system.*={re.escape(str(HERE.parent))}(,mount_tag=testrice,|/guest/session )"
    return subprocess.run(["pgrep", "-f", ours], capture_output=True, text=True).stdout.split(), sorted(p.name for p in CACHE.iterdir())


def look(name):
    rice = json.loads((RICES / name / "rice.json").read_text())
    desk = Desk()
    i = desk.input
    i.type(f"testrice {name} --size 1600x900")
    t0 = time.time()
    i.tap("\n")
    desk.wait(lambda: "Up in " in desk.says(), f"{name} to come up", 90)
    up = time.time() - t0
    i.go(820, 480)
    time.sleep(6)
    guest = Guest.at(desk.tmp)
    # Before the first key: Hyprland empties its list, but leaves the message on the screen, as soon as a program gives it an order.
    said = guest.sh(COMPLAINTS.get(rice["wm"].lower(), "true"))
    pictures = [desk.shot()[:950]]
    for keys in rice.get("try", []):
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
    said += guest.sh("systemctl --failed --no-legend; systemctl --user --failed --no-legend; free -m | awk '/Mem/{print $3\" MB used\"}'")
    print(f"{name}: up after {up:.0f} s\n{said.strip()}\n", flush=True)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    names = sys.argv[1:] or sorted(d.name for d in RICES.iterdir())
    if names[0] == "--one":
        look(names[1])
    else:
        for name in names:
            installed(name)
            (OUT / f"{name}.jpg").unlink(missing_ok=True)

        before, was, failed = mine(), there(), []
        for some in range(0, len(names), 3):  # three at a time: each takes up to 6 GB
            for name, one in [(n, subprocess.Popen([sys.executable, __file__, "--one", n])) for n in names[some:some + 3]]:
                failed += [name] * bool(one.wait())
        left = lambda: [len(set(now) - set(then)) for now, then in zip(there(), was)]
        for _ in range(20):  # a machine takes a moment to end after its window
            if not left()[0]:
                break
            time.sleep(0.5)
        machines, files = left()
        changed = mine() != before
        print(f"left behind: {machines} machines, {files} files; own configuration {'CHANGED' if changed else 'untouched'}" + (f"; FAILED: {', '.join(failed)}" if failed else ""))
        sys.exit(bool(machines or files or changed or failed))
