#!/usr/bin/env python3
"""How a setup feels under the hand: how long a key, a click and a move of the pointer take to show, and frames a second.

    python3 test/feel.py [NAME ...]

Opens each as a person would, on a desktop nobody sees (desk.py), one after the other. A terminal inside turns from dark
to light and back at every key and click; the clock runs from the key to the moment the picture of the window has turned.
The pointer glides across that terminal at a steady pace, and how far behind the hand it is drawn says how late it is.
What the real desktop and the screen add after that is the same for every window and is not in the numbers. Frames are counted by qemu itself, while a
second terminal never stops writing: those the machine hands over, those the window hands on to the desktop, and how
uneven the steps between the shown ones are, in the machine's time. Even steps look smooth, uneven ones stutter.
The desktop nobody sees draws on the first graphics card the kernel lists, which on a computer with two need not be the
one the real desktop draws on.
A setup that is not installed is installed first. It fails when a desktop does not come up or the terminal does not
answer; whether the numbers are good is for the reader."""
import bisect, datetime, pathlib, re, shutil, statistics, struct, sys, threading, time

sys.dont_write_bytecode = True
import numpy as np
from desk import KEY, Desk
from guest import Guest, installed

HERE = pathlib.Path(__file__).resolve().parent
OUT, RICES = HERE / "out", HERE.parent / "rices"
# qemu under its own name, writing down the pictures it gets and gives: its trace into one file, its talk with the desktop into another.
SHIM = """#!/bin/bash
case " $* " in *opt/testrice/run*)
  export WAYLAND_DEBUG=1
  exec {qemu} "$@" -msg timestamp=on -trace virtio_gpu_cmd_res_flush -trace virtio_gpu_update_cursor -D {log}/trace 2> {log}/window ;;
esac
exec {qemu} "$@"
"""
# The terminal's whole face turns at the first letter of whatever arrives, a key or the report of a click; the rest of it is swallowed.
TURN = r'''printf "\033[?1000h"; n=0; while read -rsn1 k; do n=$((1-n)); [ $n = 1 ] && printf "\033[?5h" || printf "\033[?5l"; while read -rsn1 -t 0.05 k; do :; done; done'''
FLOOD = "touch /tmp/writing; while :; do seq 1 100000; done"  # it says when it begins: a terminal may take a while to come up


def written(folder):
    """What qemu wrote down: when the machine handed over each picture, when the window handed each on to the desktop,
    and whether the machine gave qemu its pointer to pass on."""
    drawn, shown, surface, own, turn = [], [], None, False, 1
    for line in (folder / "trace").read_text(errors="replace").splitlines():
        stamp, _, said = line.partition(" ")
        if said.startswith("virtio_gpu_cmd_res_flush"):
            drawn.append(datetime.datetime.fromisoformat(stamp).timestamp())
        elif said.startswith("virtio_gpu_update_cursor") and "update" in said:
            own = not said.endswith("res 0x0")
    for line in (folder / "window").read_text(errors="replace").splitlines():
        if got := re.match(r"\[\s*([\d:]+)\.(\d+)\]\s.*?wl_surface[#@](\d+)\.commit\(", line):
            if got[3] == surface:
                # libwayland stamps its lines with a count of milliseconds that starts over every 71 minutes, newer ones
                # with the time of day in a zone it does not name. Either is put where it belongs by the last line, written just now.
                clock = got[1].split(":")
                turn = 900 if len(clock) > 1 else 2 ** 32 / 1e6
                shown.append(sum(int(n) * 60 ** k for k, n in enumerate(reversed(clock))) / (1 if len(clock) > 1 else 1000) + int(got[2]) / 1e6)
        elif "get_xdg_surface" in line:
            surface = re.search(r"wl_surface[#@](\d+)", line)[1]
    return drawn, [x + turn * round((time.time() - shown[-1]) / turn) for x in shown], own


def frames(drawn, shown, t0, t1):
    """Between two moments: frames a second from the machine and in the window, how uneven the steps between the shown
    ones are, and the longest wait for one."""
    drawn, shown = ([x for x in times if t0 <= x < t1] for times in (drawn, shown))
    last = [drawn[n - 1] for x in shown if (n := bisect.bisect(drawn, x))]  # the machine's picture that each shown one carries
    steps = [b - a for a, b in zip(last, last[1:])]
    return (len(drawn) / (t1 - t0), len(shown) / (t1 - t0), statistics.pstdev(steps) if steps else 0,
            max([b - a for a, b in zip(shown, shown[1:])] or [t1 - t0]))


def flat(turned):
    """A place in the middle of a patch that turned, in the desk's own measure."""
    for y in range(40, turned.shape[0] - 40, 20):
        for x in range(40, turned.shape[1] - 40, 20):
            if turned[y - 30:y + 30, x - 30:x + 30].all():
                return x, y


def ms(took, of=30):
    took = sorted(t for t in took if t is not None)
    if len(took) < of * 2 // 3:
        return f"only {len(took)} of {of} were answered"
    return f"{round(statistics.median(took) * 1000)} ms, 9 in 10 within {round(took[len(took) * 9 // 10] * 1000)} ms"


def feel(name):
    desk = Desk()
    shim = desk.tmp / "bin" / "qemu-system-x86_64"
    shim.write_text(SHIM.format(qemu=shutil.which("qemu-system-x86_64"), log=desk.tmp))
    shim.chmod(0o755)
    i = desk.input
    i.type(f"testrice {name} --size 1600x900")
    t0 = time.time()
    i.tap("\n")
    desk.wait(lambda: "Up in " in desk.says(), f"{name} to come up", 90)
    print(f"{name}: up after {time.time() - t0:.0f} s", flush=True)
    i.go(820, 480)
    time.sleep(8)
    guest = Guest.at(desk.tmp)
    x11 = not guest.sh("echo $WAYLAND_DISPLAY").strip()
    terminal = "env DISPLAY=:0 xterm -e" if x11 else "foot"
    guest.sh(f"pacman -Sy --noconfirm --needed {'xterm' if x11 else 'foot'}", user="root")

    def start(script):
        guest.sh(f"setsid -f {terminal} bash -c '{script}' >/dev/null 2>&1 </dev/null")
        time.sleep(3)

    def until(x, y, act, size=8):
        """The seconds from doing something until the picture at that place is another."""
        was, t = desk.shot(x, y, size, size).astype(int), time.time()
        act()
        while time.time() - t < 1:
            if np.abs(desk.shot(x, y, size, size) - was).sum() > 40 * size:
                return time.time() - t

    def button(down):
        i.send(4, 2, struct.pack("<II", 0x110, down))

    def key(down):
        i.send(4, 10, struct.pack("<II", KEY["e"], down))

    empty = desk.shot().astype(int)
    start(TURN)
    if at := flat(np.abs(desk.shot() - empty).sum(axis=2) > 60):  # where the terminal came up: a click there, for desktops that hand the keys to no new window
        i.go(*at)
        i.click(hold=0.3)
        time.sleep(0.5)
    dark = desk.shot().astype(int)
    i.tap("e")
    time.sleep(1)
    turned = np.abs(desk.shot() - dark).sum(axis=2) > 150
    here = flat(turned)
    if not here:
        OUT.mkdir(exist_ok=True)
        desk.still(OUT / f"feel-{name}.png")
        print(f"  the terminal did not answer a key: see test/out/feel-{name}.png\n", flush=True)
        desk.close()
        return False
    keys, clicks = [], []
    for n in range(30):
        keys.append(until(*here, lambda: key(1)))
        key(0)
        time.sleep(0.3 + n % 7 / 100)
    i.go(*here)
    for n in range(30):
        clicks.append(until(here[0] + 40, here[1], lambda: button(1)))
        time.sleep(0.25)
        button(0)
        time.sleep(0.3 + n % 7 / 100)

    # The pointer along one line of the terminal's face, and a strip of picture just below that line, where every pointer has a part of itself.
    x, y = here
    line = turned[y - 10:y + 70].all(axis=0)
    left, right = (next(x + way * n for n in range(turned.shape[1]) if not line[x + way * (n + 1)]) for way in (-1, 1))
    left, right, pace, late = left + 40, right - 40, 600, []

    def strip():
        got = desk.shot(left - 40, y + 2, right - left + 80, 10).astype(int)
        return got, (right - left + 80) / got.shape[1]

    def seen():
        """Where the pointer is in the picture, along the line."""
        got, wide = strip()
        marks = np.flatnonzero((np.abs(got - bare).sum(axis=2) > 60).any(axis=0))
        return left - 40 + marks.mean() * wide if len(marks) else None

    i.go(left, y + 50)
    time.sleep(0.5)
    bare = strip()[0]
    i.go(left, y)
    time.sleep(0.5)
    off = seen()
    for n in range(6 if off is not None else 0):
        a, b = (left, right)[::1 - n % 2 * 2]
        way = 1 if b > a else -1
        t = time.time()

        def glide():
            while (gone := time.time() - t) < (right - left) / pace:
                i.to(a + way * pace * gone, y)
                time.sleep(0.002)

        hand = threading.Thread(target=glide)
        hand.start()
        while hand.is_alive():
            at, shows = i.at[0], seen()
            if time.time() - t > 0.2 and shows is not None:
                late.append((at - (shows - (off - left))) * way / pace)
        hand.join()
        i.to(b, y)
        time.sleep(0.4)
    start(FLOOD)
    desk.wait(lambda: guest.sh("ls /tmp/writing 2>/dev/null"), "the second terminal to write", 30)
    time.sleep(1)
    t0 = time.time()
    time.sleep(6)  # all of these six seconds count, whatever happens in them
    drawn, shown, own = written(desk.tmp)
    made, passed, uneven, wait = frames(drawn, shown, t0, t0 + 6)
    print(f"  key       shows after {ms(keys)}\n  click     shows after {ms(clicks)}\n"
          f"  pointer   {'the computer draws it' if own else 'drawn inside the machine'}; behind a moving hand by "
          + (ms(late, len(late)) if late else "nobody knows: it was not seen") + "\n"
          f"  frames    {made:.0f} a second from the machine, {passed:.0f} in the window, their steps uneven by {uneven * 1000:.1f} ms, longest wait {wait * 1000:.0f} ms\n", flush=True)
    desk.close()
    return sum(1 for k in keys if k) >= 20


if __name__ == "__main__":
    names = sys.argv[1:] or sorted(d.name for d in RICES.iterdir())
    for name in names:
        installed(name)
    sys.exit(not all([feel(name) for name in names]))
