<h1 align="center">testrice</h1>

<p align="center">
<a href="https://www.gnu.org/licenses/gpl-3.0"><img src="https://img.shields.io/badge/License-GPLv3-blue.svg" alt="License: GPL v3"></a>
<a href="#setups"><img src="https://img.shields.io/badge/setups-10-8a2be2.svg" alt="10 setups"></a>
<a href="https://github.com/0xzerolight/testrice/stargazers"><img src="https://img.shields.io/github/stars/0xzerolight/testrice?style=social" alt="GitHub stars"></a>
</p>

<p align="center">
Opens someone else's Linux desktop, complete, in a window on yours.
It runs in a throwaway Arch machine, so nothing of your own setup is touched, and closing the window ends it.
</p>

<p align="center">
Please leave a ⭐ star if you like testrice - it helps others find it :).
</p>

![two setups, each opened by one command](assets/still.png)

<p align="center">
<img src="assets/clip.gif" alt="one terminal, two commands, two desktops opening and closing"><br>
Larger: <a href="assets/clip.mp4">clip.mp4</a>. Waiting for a desktop to start plays eight times faster; the terminal shows the real seconds.
</p>

## Setups

| Name | Look | Setup | Runs on | First time | Size |
|---|---|---|---|---|---|
| `caelestia` | One soft frame around the screen, with panels that flow out of its edges | [Caelestia](https://github.com/caelestia-dots/caelestia) by soramane and the Caelestia contributors | Hyprland | 15 min | 3.4 GB |
| `dux` | Polished and complete: launcher, control centre and settings for everything, on scrolling windows | [Dux Shell](https://github.com/duxlabs-dev/dux-shell) by Dux Labs | niri | 1 min | 0.5 GB |
| `end-4` | Google's Material look on a tiling desktop: everything takes its colours from the wallpaper | [illogical-impulse](https://github.com/end-4/dots-hyprland) by end-4 | Hyprland | 10 min | 4.5 GB |
| `gh0stzk` | Eighteen different desktops in one, switched with a key | [gh0stzk's dotfiles](https://github.com/gh0stzk/dotfiles) by gh0stzk | bspwm | 5 min | 2.0 GB |
| `hyde` | A dozen complete themes to switch between, each with its own wallpapers, bar and colours | [HyDE](https://github.com/HyDE-Project/HyDE) by the HyDE Project | Hyprland | 13 min | 4.4 GB |
| `ml4w` | A friendly full desktop: bar, dock, a settings app for everything, colours from the wallpaper | [ML4W OS](https://github.com/mylinuxforwork/dotfiles) by Stephan Raabe | Hyprland | 3 min | 2.4 GB |
| `noctalia` | Calm and rounded, on a desktop whose windows sit side by side on an endless strip | [Noctalia](https://github.com/noctalia-dev/noctalia) by the Noctalia team | niri | 1 min | 0.6 GB |
| `nscde` | A Unix workstation from 1995, working today: the CDE desktop with its front panel | [NsCDE](https://github.com/NsCDE/NsCDE) by Hegel3DReloaded | FVWM, X11 | 3 min | 0.5 GB |
| `serpantinum` | Dark and animated: a wallpaper carousel, a music player and a calendar that drop in at a key | [Serpantinum](https://github.com/ilyamiro/serpantinum) by ilyamiro | Hyprland | 4 min | 2.3 GB |
| `yami` | Pixel art: every edge, letter and icon drawn in whole pixels | [Yami](https://github.com/Trendorin/yami) by Trendorin | niri | 2 min | 2.0 GB |

Every setup is its author's work, installed the way its author says. When you close one, testrice prints the author's steps for installing it for real.

## Installation

### Requirements

- An x86-64 Linux computer with virtualization on (`/dev/kvm`)
- 25 GB of free disk space and 6 GB of free memory
- qemu with its GTK window, `curl`, `make`, a C compiler and Python 3.11 or newer:
  - Ubuntu: `sudo apt install qemu-system-x86 qemu-system-gui qemu-system-modules-opengl qemu-utils curl make gcc`
  - Arch: `sudo pacman -S --needed qemu-desktop curl make gcc`

```sh
git clone https://github.com/0xzerolight/testrice.git
cd testrice
./testrice end-4
```

If something is missing, it says what, before it fetches anything. To have the command everywhere: `ln -s "$PWD/testrice" ~/.local/bin/`.

testrice runs without root. Where your computer keeps it from starting (an Ubuntu with its ban on user namespaces, a user outside the `kvm` group), it prints what allows it. What it prints for Ubuntu is not yet confirmed on a stock Ubuntu; please open an issue if it does not help.

## Usage

```sh
./testrice            # lists the setups, which are installed and how much room they take
./testrice end-4      # opens one
./testrice https://github.com/someone/dotfiles   # opens any other, see below
```

**The first time** it builds passt, fetches Arch (0.6 GB) and installs the setup the way its author says; then the desktop opens by itself. The table says how long that takes on a fast line. What one setup downloads or compiles is there for the next. From then on a setup is up in ten to fifteen seconds.

**You then see** the desktop, full screen. Ctrl+Alt+F makes it a window, and full screen again. The terminal says which keys to try and when it is up. While the mouse is over the window your keys go to it, Super and Alt+Tab included; move the mouse out and they are yours again. Every start is the first one, so a setup that greets you greets you each time.

**To stop**, close the window, log out inside it, or press Ctrl+C in the terminal. Everything done inside is gone.

| Option | |
|---|---|
| `--size 2560x1440` | A window of that size, instead of full screen. |
| `--update` | Installs the setup's newest version, without opening it. One that is not in the table you install by hand again, on a clean Arch. |
| `--remove` | Deletes the installed setup. |

### Any other setup

Give its link, `OWNER/REPO` on GitHub, or a folder of your own:

```sh
./testrice https://github.com/someone/dotfiles
```

The first time, your terminal becomes a shell inside a plain Arch machine. Follow the author's README there: paste its commands, answer its questions. Then type `exit`, and the desktop opens. From then on the same command opens it directly. `giveup` throws the installation away.

A folder is copied into the machine and never changed: a way to try your own setup on a clean Arch before you publish it.

<details>
<summary><strong>Disk space and memory</strong></summary>

Everything is in `~/.cache/testrice/`; the list says how much that is and how to remove it. Downloaded and compiled packages are in `pkg/` there, which can go at any time.

While open, a machine may use up to 6 GB of memory and 8 cores.

</details>

## Limits

- Authors change their setups often, so one that installs today may not install next month; if it fails, it shows the end of the log.
- A setup for Hyprland needs a `hyprland.lua`. One with only a `hyprland.conf` was written for an older Hyprland, which Arch no longer has.
- Nobody has checked a setup you bring yourself. It cannot touch your files or the other setups, but it is online and in your network like the rest.
- On desktops other than Hyprland, niri and those on X11, your keyboard layout may not carry over.
- What you get is the setup as installed: the author's default wallpaper and colours, not the ones in their screenshots.
- With `--size` the screen keeps that size: a larger window gets a border.
- The window shows 60 pictures a second on any screen. With Hyprland and niri the pointer is drawn inside the machine and follows your hand about 30 ms late; on X11 it is your computer's own.
- No microphone, no Bluetooth, no battery. The parts of a setup that show those are empty.
- The machine is online, like any computer in your network. Some setups look up the weather for where you are.
- What listens only on your own computer (127.0.0.1 or ::1), such as a development server or a database without a password, cannot be reached from inside. What listens on your computer's address in your network, or on docker's, can, and so can the other machines there. Names are looked up by your computer's own resolver.
- Tested on KDE Plasma (Wayland) with NVIDIA and AMD graphics. Other desktops are untested. Your keyboard layout is read from KDE or GNOME, elsewhere from `localectl`.

## Contributing

Contributions of any kind are welcome, a new setup most of all.

<details>
<summary><strong>Adding a setup</strong></summary>

1. Copy a folder in `rices/`. `install.sh` holds the author's steps. They run as an ordinary user with sudo and `yay`, on a plain Arch with Hyprland, or with the X server for a setup on X11. Nobody is at the keyboard: give the installer its answers, as the others do, or press the keys of a full-screen menu with `guest/press`. The first command that fails ends it.
2. Fill in `rice.json`; testrice says which field is missing or misspelt.
   - `title`, `author`, `repo`, `steps`: the credit and the author's own steps, printed on closing. `look`: a line for the list.
   - `wm`: the window manager as it is written: `Hyprland`, `niri`, or any on X11.
   - `ready`: what is on the screen once the desktop is there, by name: a pattern for what `hyprctl layers`, `niri msg layers` or `xwininfo -root -tree` print.
   - `hint`: the keys to tell people.
   - `settings`, on Hyprland: the file where the author wants a user's own settings. Keyboard layout and screen size are added to it in Hyprland's Lua form.
   - `start`, where needed: the command that starts it, if that is not `start-hyprland` or, on X11, the window manager's name in small letters.
   - `try`, if any: the keys `test/look.py` presses (`hold X Y` holds the mouse button there).
   - `minutes`: how long the first install took, which it says when it is done.
3. `./testrice NAME` installs and opens it. `rice.json` is read at every start; after a change to `install.sh`, `./testrice NAME --update` installs again. An install that fails shows the end of its log, `~/.cache/testrice/rice-NAME.log`.
4. Add its row to the table above, with the minutes and the size of that install, and one to the number in the badge.

</details>

<details>
<summary><strong>Tests</strong></summary>

```sh
python3 test/look.py NAME      # opens it as a person would, presses its keys, leaves pictures in test/out/
python3 test/custom.py         # installs a small setup by hand, opens it, gives up, removes it
python3 test/network.py NAME   # nothing inside reaches 127.0.0.1 or ::1 of your computer
python3 test/feel.py NAME      # how late a key, a click and the pointer show, and frames a second
```

Each installs a setup that is not installed yet. `look.py` fails when a desktop does not come up or something is left behind; whether a desktop looks right, only its pictures say. `look.py`, `custom.py` and `feel.py` work on a desktop nobody sees and need `kwin_wayland`, `kitty` and Python with dbus, numpy and pillow. Nothing shows on your screen.

</details>

Bug reports and feature requests -> [Issues](https://github.com/0xzerolight/testrice/issues).

## License

GNU General Public License v3.0 or later. See [LICENSE](LICENSE).
The setups belong to their authors and keep their own licences; testrice fetches each from its author when you install it.
