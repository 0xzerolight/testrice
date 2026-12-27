#!/usr/bin/env python3
"""The same setup drawn by each graphics card of this computer, without a window: frames a second inside the machine."""
import glob, re, sys

sys.dont_write_bytecode = True
from guest import Guest

for card in sorted(glob.glob("/dev/dri/renderD*")):
    for name in ("end-4", "caelestia"):
        with Guest(name, "--rendernode", card) as g:
            up = g.wait()
            g.sh("pacman -Sy --noconfirm --needed weston mesa-utils", user="root")
            drawn = re.search(r"renderer: (.*)", g.sh("eglinfo -B -p wayland | grep -m1 'ES profile renderer'"))[1]
            whole = g.sh("stdbuf -oL timeout 11 weston-simple-egl -f | grep -oE '[0-9.]+ fps' | tail -1").strip()
            free = g.sh("stdbuf -oL timeout 11 weston-simple-egl -f -b | grep -oE '[0-9.]+ fps' | tail -1").strip()
            print(f"{name:10} up in {up:.0f} s, {whole} on screen, {free} drawn unthrottled  {drawn}", flush=True)
