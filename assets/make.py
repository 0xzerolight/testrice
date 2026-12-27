#!/usr/bin/env python3
"""Remakes clip.mp4, clip.gif and still.png: one terminal, two commands, two desktops, filmed as they really open and close.

    python3 assets/make.py

Everything happens on a desktop nobody sees (test/desk.py); keys and mouse are given to it from outside.
The only thing done to the picture is time: waiting for a desktop to start plays eight times faster."""
import pathlib, subprocess, sys, threading, time

HERE = pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "test"))
from desk import Desk

RATE = 30


class Film:
    def __init__(self, desk, path):
        self.desk, self.speed, self.on = desk, 1, True
        w, h = desk.size
        self.out = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(RATE), "-i", "-",
                                     "-c:v", "libx264", "-preset", "ultrafast", "-crf", "8", str(path)], stdin=subprocess.PIPE)
        self.thread = threading.Thread(target=self.roll)
        self.thread.start()

    def roll(self):
        clock, shown, last = 0.0, 0, time.time()
        while self.on:
            picture = self.desk.shot().tobytes()
            now = time.time()
            clock, last = clock + (now - last) / self.speed, now
            while shown < clock * RATE:
                self.out.stdin.write(picture)
                shown += 1

    def cut(self):
        self.on = False
        self.thread.join()
        self.out.stdin.close()
        self.out.wait()


def main():
    for name in ("end-4", "caelestia"):
        subprocess.run([HERE.parent / "testrice", name, "--install"], check=True)
    raw = HERE / "raw.mkv"
    desk = Desk(terminal=270, font=19)
    i, wait = desk.input, time.sleep
    w = desk.size[0]
    try:
        i.to(1300, 1100)
        film = Film(desk, raw)
        wait(0.6)

        def opens(name):
            n = desk.says().count("The desktop is up")
            i.type(f"testrice {name}\n", 0.06)
            wait(1.2)
            film.speed = 8
            desk.wait(lambda: desk.says().count("The desktop is up") > n, name)
            film.speed = 1
            wait(0.8)

        def closes():
            i.go(w - 38, 46, 0.5), i.go(w - 38, 26, 0.2), wait(0.3), i.click(), wait(2.2)

        opens("end-4")
        i.go(1244, 216), wait(0.2), i.click(), wait(1.8)  # its author's welcome window
        desk.still(HERE / "still-1.png")
        i.tap("super", "i"), wait(2.2), i.tap("super", "n"), wait(1.8), i.tap("super", "n"), wait(0.5)
        i.tap("super"), wait(1.8), i.tap("super"), wait(0.6)
        closes()
        i.go(1300, 1100, 0.3)
        opens("caelestia")
        i.go(900, 520), wait(1.2)
        desk.still(HERE / "still-2.png")
        i.go(820, 48), wait(2.2), i.go(1250, 640), wait(0.8)
        i.tap("super"), wait(0.8), i.type("foot", 0.12), wait(0.8), i.tap("\n"), wait(1.8)
        closes()
        wait(1)
        film.cut()
    finally:
        desk.close()

    def ffmpeg(*args):
        subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True, cwd=HERE)

    ffmpeg("-i", raw, "-vf", "scale=1200:-2:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-crf", 27, "-pix_fmt", "yuv420p", "-movflags", "+faststart", "clip.mp4")
    ffmpeg("-i", raw, "-vf", "fps=8,scale=560:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=96:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle", "clip.gif")
    ffmpeg("-i", "still-1.png", "-i", "still-2.png", "-filter_complex", "[0][1]hstack,scale=1800:-2:flags=lanczos", "still.png")
    for f in (raw, HERE / "still-1.png", HERE / "still-2.png"):
        f.unlink()


if __name__ == "__main__":
    main()
