"""Commands inside a machine that `testrice` has opened, through its guest agent."""
import base64, json, os, pathlib, shutil, signal, socket, subprocess, sys, tempfile, time, urllib.parse

RUN = pathlib.Path(__file__).resolve().parent.parent / "testrice"
SESSION = ('export XDG_RUNTIME_DIR=/run/user/$(id -u); export WAYLAND_DISPLAY=$(cd $XDG_RUNTIME_DIR; ls -d wayland-? 2>/dev/null | head -1) '
           'HYPRLAND_INSTANCE_SIGNATURE=$(ls -t $XDG_RUNTIME_DIR/hypr 2>/dev/null | head -1) DBUS_SESSION_BUS_ADDRESS=unix:path=$XDG_RUNTIME_DIR/bus\n')


def installed(name):
    """Installs a setup that is not installed yet: that takes longer than any test waits for a desktop."""
    cache = pathlib.Path(os.environ.get("XDG_CACHE_HOME") or pathlib.Path.home() / ".cache") / "testrice"
    if not (cache / f"rice-{urllib.parse.quote(name, safe='')}.qcow2").exists():
        subprocess.run([RUN, name, "--update"], check=True)


class Guest:
    """The machine `testrice` has open under the folder `dir`: it puts its socket into a folder of its own in XDG_RUNTIME_DIR."""

    @classmethod
    def at(cls, folder):
        """One that is open already."""
        g = cls.__new__(cls)
        g.dir = folder
        return g

    def __init__(self, name, card=""):
        """Opens one without a window, drawn on that graphics card."""
        installed(name)
        signal.signal(signal.SIGTERM, lambda *a: sys.exit(1))  # so that `with` ends the machine then too
        self.dir = pathlib.Path(tempfile.mkdtemp(prefix="testrice-test-"))
        self.t0 = time.time()
        self.p = subprocess.Popen([RUN, name, "--size", "1600x900", f"--headless={card}"], env=os.environ | {"XDG_RUNTIME_DIR": str(self.dir)},
                                  stdout=open(self.dir / "said", "w"), stderr=subprocess.STDOUT)

    def wait(self, seconds=180):
        """Until the desktop reports itself; gives the seconds since the command."""
        while "The desktop is up" not in (said := (self.dir / "said").read_text()):
            if self.p.poll() is not None or time.time() - self.t0 > seconds:
                raise SystemExit("the desktop did not come up:\n" + said)
            time.sleep(0.1)
        return time.time() - self.t0

    def sh(self, script, user="rice", timeout=600):
        """Runs a script in the desktop's session and gives what it printed."""
        s = socket.socket(socket.AF_UNIX)
        s.connect(str(next(self.dir.glob("testrice-*/agent"))))
        a = s.makefile("rw")

        def agent(what, **args):
            a.write(json.dumps({"execute": what, "arguments": args}) + "\n")
            a.flush()
            got = json.loads(a.readline())
            if "error" in got:
                raise RuntimeError(got["error"])
            return got["return"]

        try:
            pid = agent("guest-exec", path="/usr/bin/runuser", arg=["-u", user, "--", "bash", "-c", SESSION + script], **{"capture-output": True})["pid"]
            end = time.time() + timeout
            while time.time() < end:
                r = agent("guest-exec-status", pid=pid)
                if r["exited"]:
                    return "".join(base64.b64decode(r.get(k, "")).decode(errors="replace") for k in ("out-data", "err-data"))
                time.sleep(0.05)
            raise RuntimeError("timed out: " + script)
        finally:
            a.close()
            s.close()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        if self.p.poll() is None:
            self.p.send_signal(signal.SIGTERM)
        self.p.wait(30)
        shutil.rmtree(self.dir, ignore_errors=True)
