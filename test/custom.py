#!/usr/bin/env python3
"""Installs a setup that testrice does not know, by hand as a person would: a small folder made here, with Sway in it and
a ~/.xinitrc.

    python3 test/custom.py

At the same time it gives up once, and installs and opens each of the two, one after going back into it. It fails when a desktop does not
come up or has another size than asked for, when something done by hand is lost, when the machine could write to the host, or when something is left behind."""
import os, pathlib, pty, re, select, struct, subprocess, sys, tempfile, termios, time, fcntl, urllib.parse

sys.dont_write_bytecode = True
from desk import Desk
from guest import RUN, Guest
from look import CACHE, mine, there

HERE = pathlib.Path(__file__).resolve().parent
INSTALL = """sudo pacman -S --noconfirm --needed polkit sway xorg-twm xorg-xclock
printf 'xclock -geometry 200x200+9+9 &\\nexec twm\\n' > ~/.xinitrc
echo 'export FROM_LOGIN=yes' >> ~/.bashrc
sudo sed -i 's/^#de_DE.UTF-8/de_DE.UTF-8/' /etc/locale.gen
sudo locale-gen
"""


class Terminal:
    """testrice in a terminal, with someone at the keyboard."""

    def __init__(self, *args):
        self.text, self.read = "", 0
        self.pid, self.fd = pty.fork()
        if self.pid == 0:
            os.execv(RUN, [str(RUN), *args])
        fcntl.ioctl(self.fd, termios.TIOCSWINSZ, struct.pack("HHHH", 40, 150, 0, 0))
        self.modes = termios.tcgetattr(self.fd)

    def until(self, pattern, seconds=90):
        """Waits for it in what was said since the last time."""
        said = HERE / f"out/custom-{sys.argv[1]}.txt"
        end = time.time() + seconds
        while not (found := re.search(pattern, self.text[self.read:])):
            try:
                if select.select([self.fd], [], [], 1)[0]:
                    self.text += os.read(self.fd, 65536).decode(errors="replace")
                    said.write_text(self.text)
                over = time.time() > end
            except OSError:
                over = True
            if over:
                sys.exit(f"it never said {pattern!r}; all it said: {said}")
        self.read += found.end()

    def type(self, line):
        os.write(self.fd, line.encode() + b"\n")

    def run(self, line):
        """A command in the machine's shell, until it is through."""
        self.type(f"{line}; echo THR''OUGH".removeprefix("; "))
        self.until("THROUGH")

    def end(self):
        """What it said last. The terminal has to be as it was before."""
        time.sleep(1)
        assert termios.tcgetattr(self.fd) == self.modes, "the terminal was left changed"
        try:
            while more := os.read(self.fd, 65536):
                self.text += more.decode(errors="replace")
        except OSError:
            pass
        os.waitpid(self.pid, 0)
        return self.text[self.read:]


def install(folder, choice):
    """By hand, with what goes wrong for people on the way: leaving too early, a restart, a last command that failed."""
    t = Terminal(str(folder), "--update")
    t.until("giveup .*\n", 300)
    assert "exit      save it" in t.text, "it does not say that nothing opens after exit"
    t.until(r"\$ ")
    t.type("exit")
    t.until("Nothing to open yet")
    t.until(r"\$ ")
    t.type("sudo reboot")
    t.until("No restart needed")
    t.run("")  # nothing of it is left in the line
    t.type("seq -f 'line %g.' 20000; echo THR''OUGH")
    time.sleep(3)  # a terminal that is busy, while the machine talks on
    t.until("THROUGH")
    lost = 20000 - len(set(re.findall(r"line \d+\.\r", t.text)))
    assert not lost, f"{lost} of 20000 lines did not reach the terminal"
    t.run("test -d ~/.config && ls /dev/dri/renderD128 && echo FOU''ND")
    assert "FOUND" in t.text, "no ~/.config or no graphics card while installing"
    t.run("stty -opost; printf 'ab\\ncd'; stty opost")
    assert "ab\ncd" in t.text, "the terminal ends the machine's lines a second time"
    t.run(f"bash ~/'{folder.name}'/install.sh")
    t.type("reboot")  # which nobody may without polkit, on a bare Arch
    t.until("No restart needed")
    # As root, against the host. After the installation: pacman would try to download into what looks writable.
    for tag, place in (("pkg", "/run/pkg"), ("folder", "/run/again")):
        t.run(f"sudo mount --mkdir -t 9p -o trans=virtio,version=9p2000.L,rw {tag} {place}; sudo mount -o remount,rw {place}; sudo touch {place}/planted; sudo mount -o remount,ro {place}")
    t.type("false")
    save(t, choice)


def save(t, choice):
    t.type("exit")
    t.until("Which one")
    number = re.findall(rf"(\d)  .*{choice}", t.text)[-1]
    t.type(number)
    t.until("Saving")
    t.until("installed in")
    t.end()


def back(folder):
    t = Terminal(str(folder), "--update")
    t.until("Going back into")
    t.until("As you left it", 300)
    t.until("giveup .*\n")
    t.until(r"\$ ")
    return t


def again(folder, choice):
    """Back into it with other steps in the folder: once to add something, and once to take that away and give up."""
    steps = folder / "install.sh"
    steps.write_text("sudo pacman -S --noconfirm --needed xorg-xeyes && touch ~/added\n")
    steps.chmod(0o755)
    t = back(folder)
    t.run("command -v sway && test -e ~/.xinitrc && locale -a | grep de_DE && echo LE''FT")
    assert "LEFT" in t.text, "something of the first time is gone"
    t.run("pacman-conf CacheDir | grep /run/pkg && [ $(grep -c sufficient.*permit /etc/pam.d/chsh) = 1 ] && echo CLE''AN")
    assert "CLEAN" in t.text, "the packages here are not used, or something was set up twice"
    t.run(f"~/'{folder.name}'/install.sh")
    save(t, choice)
    t = back(folder)
    t.run("rm ~/added")
    t.type("giveup")
    assert "Thrown away. The earlier install is kept." in t.end(), t.text[-2000:]


def giveup(folder):
    t = Terminal(str(folder))
    t.until("giveup .*\n", 300)
    assert "exit      open the desktop" in t.text, "it does not say that the desktop opens after exit"
    t.until(r"\$ ")
    t.run("test -e ~/.config/install.sh && echo FOU''ND")
    assert "FOUND" in t.text, "the files are not in ~/.config itself"
    t.type("bash")  # from a shell in the shell too
    t.type("giveup")
    assert "Thrown away." in t.end(), t.text[-2000:]
    subprocess.run([RUN, str(folder), "--remove"], check=True)  # its log


def sway(folder):
    install(folder, "Sway")
    again(folder, "Sway")
    desk = Desk()
    subprocess.run(["kitty", "@", "--to", f"unix:{desk.tmp}/terminal", "send-text", f"testrice '{folder}' --size 1280x800\\r"], check=True)
    desk.wait(lambda: "Up in " in desk.says(), "Sway to come up", 90)
    time.sleep(3)
    got = Guest.at(desk.tmp).sh("swaymsg -s $XDG_RUNTIME_DIR/sway-ipc.* -t get_outputs --raw; sudo cat /proc/$(pgrep -xo sway)/environ; ls ~/added; command -v xeyes")
    desk.still(HERE / "out/custom.png")
    desk.close()
    desk.wait(lambda: subprocess.run(["pgrep", "-f", f"^qemu-system.*guest={folder.parent}"], stdout=subprocess.DEVNULL).returncode, "the machine to end")
    assert re.search(r'"current_mode":\s*{\s*"width":\s*1280,\s*"height":\s*800\b', got), got
    assert "FROM_LOGIN=yes" in got, "the desktop does not have what the login shell sets"
    assert "/added\n" in got and "/xeyes" in got, "what was added later is not there"


def xinitrc(folder):
    with open(folder / "install.sh", "a") as steps:
        steps.write("echo 'exec sleep 60' >> ~/.bashrc\n")  # as those do who go from bash to another shell there
    install(folder, "xinitrc")
    with Guest(str(folder)) as guest:
        guest.wait(60)
        time.sleep(2)
        got = guest.sh("DISPLAY=:0 xwininfo -root -tree")
    assert "xclock" in got, got


PARTS = [giveup, sway, xinitrc]


def one(part):
    with tempfile.TemporaryDirectory(prefix="testrice-custom-") as tmp:
        folder = pathlib.Path(tmp) / (".config" if part == giveup else f"{part.__name__}, of=mine")  # which is in the machine already
        folder.mkdir()
        (folder / "install.sh").write_text(INSTALL)
        part(folder)
        assert not (folder / "planted").exists(), "the machine wrote to the folder"
        if part != giveup:
            subprocess.run([RUN, str(folder), "--remove"], check=True)
        (CACHE / f"{urllib.parse.quote(str(folder), safe='')}.lock").unlink()  # its name never comes again


if __name__ == "__main__":
    if sys.argv[1:]:
        sys.exit(one(next(p for p in PARTS if p.__name__ == sys.argv[1])))
    (HERE / "out").mkdir(exist_ok=True)
    before, was = mine(), there()
    running = [(p.__name__, subprocess.Popen([sys.executable, __file__, p.__name__])) for p in PARTS]
    failed = [name for name, part in running if part.wait()]
    left = [sorted(set(now) - set(then)) for now, then in zip(there(), was)]
    planted, changed = (CACHE / "pkg/planted").exists(), mine() != before
    print(f"left behind: {left[0]} machines, {left[1]} files; own configuration {'CHANGED' if changed else 'untouched'}"
          + "; the machine wrote to the package cache" * planted + (f"; FAILED: {', '.join(failed)}" if failed else "; PASSED" if not (any(left) or planted or changed) else ""))
    sys.exit(bool(failed or any(left) or planted or changed))
