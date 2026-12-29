"""A desktop nobody sees: a virtual KWin with a terminal in it, where `testrice NAME` is typed and its window opens.

Keys go in through that KWin's fake input and pictures come out through its screenshots, so what is
measured is the window a person gets, drawn by the graphics card, and not a picture made by the guest."""
import atexit, os, pathlib, shutil, signal, socket, struct, subprocess, sys, tempfile, threading, time

import dbus
import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
KEY = {c: 16 + i for i, c in enumerate("qwertyuiop[]\n asdfghjkl;'  \\zxcvbnm,./") if c != " "}
KEY |= {str((i + 1) % 10): 2 + i for i in range(10)}
KEY |= {" ": 57, "-": 12, "esc": 1, "ctrl": 29, "alt": 56, "shift": 42, "super": 125, "tab": 15, "f1": 59, "enter": 28, "space": 57}


class FakeInput:
    """The few Wayland messages needed to bind org_kde_kwin_fake_input and use it."""

    def __init__(self, path):
        self.s = socket.socket(socket.AF_UNIX)
        self.s.connect(str(path))
        self.send(1, 1, struct.pack("<I", 2))  # wl_display.get_registry -> 2
        self.send(1, 0, struct.pack("<I", 3))  # wl_display.sync -> 3
        name, buf, done = None, b"", False
        while not done:
            buf += self.s.recv(65536)
            while len(buf) >= 8:
                obj, head = struct.unpack("<II", buf[:8])
                size = head >> 16
                if len(buf) < size:
                    break
                body, buf = buf[8:size], buf[size:]
                if obj == 2 and head & 0xFFFF == 0:
                    n, ln = struct.unpack("<II", body[:8])
                    if body[8 : 8 + ln - 1] == b"org_kde_kwin_fake_input":
                        name = n
                done |= obj == 3
        if name is None:
            sys.exit("this KWin offers no fake input")
        self.send(2, 0, struct.pack("<I", name) + self.string("org_kde_kwin_fake_input") + struct.pack("<II", 4, 4))
        self.send(4, 0, self.string("test") + self.string("test"))

    @staticmethod
    def string(s):
        b = s.encode() + b"\0"
        return struct.pack("<I", len(b)) + b + b"\0" * (-len(b) % 4)

    def send(self, obj, op, body=b""):
        self.s.sendall(struct.pack("<II", obj, (8 + len(body)) << 16 | op) + body)

    at = (0, 0)

    def to(self, x, y):
        self.at = (x, y)
        self.send(4, 9, struct.pack("<ii", round(x * 256), round(y * 256)))

    def go(self, x, y, seconds=0.4):
        """Moves there as a hand does; a window that holds the mouse lets it out only at its edge."""
        x0, y0 = self.at
        for i in range(1, 26):
            f = i / 25
            f = f * f * (3 - 2 * f)
            self.to(x0 + (x - x0) * f, y0 + (y - y0) * f)
            time.sleep(seconds / 25)

    def click(self, hold=0.05):
        for down in (1, 0):
            self.send(4, 2, struct.pack("<II", 0x110, down))
            time.sleep(hold)

    def tap(self, *names, hold=0.05):
        for n in names:
            self.send(4, 10, struct.pack("<II", KEY[n], 1))
            time.sleep(0.02)
        time.sleep(hold)
        for n in reversed(names):
            self.send(4, 10, struct.pack("<II", KEY[n], 0))
            time.sleep(0.02)

    def type(self, text, pause=0.05):
        for c in text:
            self.tap(c, hold=0.01)
            time.sleep(pause)


class Desk:
    """Room for the window of a machine, 1600 x 900 unless told otherwise, with the terminal below it. It closes when the script ends, however that happens."""

    def __init__(self, terminal=200, font=20, size=(1600, 900)):
        self.size = (size[0] + 40, size[1] + terminal + 60)
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="testrice-desk-"))
        self.running = []
        atexit.register(self.close)
        signal.signal(signal.SIGTERM, lambda *a: sys.exit(1))  # which Python would otherwise die of without closing anything
        config, programs = self.tmp / "config", self.tmp / "bin"
        config.mkdir()
        programs.mkdir()
        (programs / "testrice").symlink_to(HERE.parent / "testrice")
        rule = "[{n}]\nDescription=r\ntypes=1\nwmclass={cls}\nwmclassmatch=2\nposition={x},{y}\npositionrule=2\n"
        shutil.copy("/usr/share/color-schemes/BreezeDark.colors", config / "kdeglobals")  # dark window borders
        (config / "kwinrulesrc").write_text(
            "[General]\ncount=2\nrules=1,2\n" + rule.format(n=1, cls="kitty", x=20, y=size[1] + 50) + "noborder=true\nnoborderrule=2\n"
            f"size={size[0]},{terminal}\nsizerule=2\n" + rule.format(n=2, cls="qemu", x=20, y=8))
        keep = ("PATH", "XDG_CACHE_HOME", "HOME", "LANG", "USER")
        env = {k: os.environ[k] for k in keep if k in os.environ} | dict(XDG_RUNTIME_DIR=str(self.tmp), XDG_CONFIG_HOME=str(config), XDG_CONFIG_DIRS="/etc/xdg")
        bus = subprocess.Popen(["dbus-daemon", f"--config-file={HERE}/bus.conf", "--nofork", "--print-address"], env=env, stdout=subprocess.PIPE, text=True)
        self.running.append(bus)
        address = env["DBUS_SESSION_BUS_ADDRESS"] = bus.stdout.readline().strip()
        # KWin draws on the first graphics card the kernel lists. The real desktop draws on the one the computer came up
        # on, so the others are kept from this KWin: a window is then drawn here as it is there.
        cards = list(pathlib.Path("/sys/class/drm").glob("card*/device/drm"))
        ours = [(came := card.with_name("boot_vga")).exists() and came.read_text() == "1\n" for card in cards]
        others = [f"/dev/dri/{node.name}" for card, our in zip(cards, ours) if any(ours) and not our for node in card.iterdir() if os.path.exists(f"/dev/dri/{node.name}")]
        self.running.append(subprocess.Popen(
            [*(["bwrap", "--dev-bind", "/", "/"] if others else []), *(part for node in others for part in ("--bind", "/dev/null", node)),
             "kwin_wayland", "--virtual", "--width", str(self.size[0]), "--height", str(self.size[1]), "--no-lockscreen", "--socket", "desk"],
            env=env | dict(XDG_CACHE_HOME=str(self.tmp / "cache"), KWIN_WAYLAND_NO_PERMISSION_CHECKS="1", KWIN_SCREENSHOT_NO_PERMISSION_CHECKS="1"),
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True))  # KWin outlives the bwrap it came from, unless both are ended
        self.wait(lambda: (self.tmp / "desk").exists(), "KWin")
        connection = dbus.bus.BusConnection(address)
        self.wait(lambda: connection.name_has_owner("org.kde.KWin"), "KWin's bus name")
        self.shooter = dbus.Interface(connection.get_object("org.kde.KWin", "/org/kde/KWin/ScreenShot2"), "org.kde.KWin.ScreenShot2")
        self.running.append(subprocess.Popen(
            ["kitty", "--config=NONE", f"--override=font_size={font}", "--override=background=#14161b", "--override=window_padding_width=8", "--override=cursor_blink_interval=0", "--override=update_check_interval=0",
             "--override=allow_remote_control=socket-only", f"--listen-on=unix:{self.tmp}/terminal",
             "bash", "--norc", "--noprofile"],
            cwd="/", start_new_session=True, stderr=subprocess.DEVNULL,
            env=env | dict(WAYLAND_DISPLAY="desk", PS1="$ ", PATH=f"{programs}:{env['PATH']}", TMPDIR=str(self.tmp), XDG_CURRENT_DESKTOP=os.environ.get("XDG_CURRENT_DESKTOP", ""))))
        time.sleep(2.5)
        self.input = FakeInput(self.tmp / "desk")

    @staticmethod
    def wait(ready, what, seconds=60):
        t0 = time.time()
        while not ready():
            if time.time() - t0 > seconds:
                sys.exit(f"gave up waiting for {what}")
            time.sleep(0.05)

    def shot(self, x=0, y=0, width=None, height=None, pointer=True):
        """The picture of the desk, or of a part of it: a small one takes a third of a millisecond."""
        r, wr = os.pipe()
        chunks = []

        def drain():
            with os.fdopen(r, "rb") as f:
                chunks.append(f.read())

        t = threading.Thread(target=drain, daemon=True)
        t.start()
        try:
            info = self.shooter.CaptureArea(x, y, dbus.UInt32(width or self.size[0]), dbus.UInt32(height or self.size[1]),
                                            dbus.Dictionary({"include-cursor": pointer}, signature="sv"), dbus.types.UnixFd(wr))
        finally:
            os.close(wr)
        t.join()
        a = np.frombuffer(chunks[0], np.uint8).reshape(int(info["height"]), int(info["stride"]) // 4, 4)
        return a[:, : int(info["width"]), 2::-1]

    def still(self, path):
        Image.fromarray(self.shot()).save(path)

    def says(self):
        """The text in the terminal."""
        return subprocess.run(["kitty", "@", "--to", f"unix:{self.tmp}/terminal", "get-text", "--extent=all"], capture_output=True, text=True).stdout

    def close(self):
        for p in reversed(self.running):  # the terminal first, and with it the testrice inside
            try:
                os.killpg(p.pid, signal.SIGTERM) if p.pid == os.getpgid(p.pid) else p.terminate()
                p.wait(8)
            except (subprocess.TimeoutExpired, ProcessLookupError):
                p.kill()
        self.running.clear()
        shutil.rmtree(self.tmp, ignore_errors=True)
