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
| `hyde` | A dozen complete themes to switch between, each with its own wallpapers, bar and colours | [HyDE](https://github.com/HyDE-Project/HyDE) by the HyDE Project | Hyprland | 13 min | 4.9 GB |
| `ml4w` | A friendly full desktop: bar, dock, a settings app for everything, colours from the wallpaper | [ML4W OS](https://github.com/mylinuxforwork/dotfiles) by Stephan Raabe | Hyprland | 3 min | 2.4 GB |
| `noctalia` | Calm and rounded, on a desktop whose windows sit side by side on an endless strip | [Noctalia](https://github.com/noctalia-dev/noctalia) by the Noctalia team | niri | 1 min | 0.6 GB |
| `nscde` | A Unix workstation from 1995, working today: the CDE desktop with its front panel | [NsCDE](https://github.com/NsCDE/NsCDE) by Hegel3DReloaded | FVWM, X11 | 3 min | 0.7 GB |
| `serpantinum` | Dark and animated: a wallpaper carousel, a music player and a calendar that drop in at a key | [Serpantinum](https://github.com/ilyamiro/serpantinum) by ilyamiro | Hyprland | 4 min | 2.3 GB |
| `yami` | Pixel art: every edge, letter and icon drawn in whole pixels | [Yami](https://github.com/Trendorin/yami) by Trendorin | niri | 3 min | 2.2 GB |

Every setup is its author's work, installed by the author's own installer. When you close one, testrice prints the author's steps for installing it for real.

## Installation

### Requirements

- Linux with `/dev/kvm`
- qemu with its GTK window (`qemu-system-x86`, `qemu-system-gui` and `qemu-system-modules-opengl` on Ubuntu)
- `curl`, `make`, a C compiler and Python 3.11 or newer
- 25 GB of free disk space

```sh
git clone https://github.com/0xzerolight/testrice.git
cd testrice
./testrice end-4
```

To have the command everywhere: `ln -s "$PWD/testrice" ~/.local/bin/`.

No root is needed, except on an Ubuntu that keeps its default ban on user namespaces.

<details>
<summary><strong>Ubuntu: letting passt start</strong></summary>

[passt](https://passt.top) joins the machine to the network and locks itself into a user namespace, which Ubuntu bans by default. If testrice says that passt did not start, allow it once:

```sh
printf 'abi <abi/4.0>,\ninclude <tunables/global>\nprofile testrice @{HOME}/.cache/testrice/passt-* flags=(unconfined) { userns, }\n' | sudo tee /etc/apparmor.d/testrice
sudo apparmor_parser -r /etc/apparmor.d/testrice
```

This profile is not yet confirmed on a stock Ubuntu; please open an issue if it does not help.

</details>

## Usage

```sh
testrice            # lists the setups, which are installed and how much room they take
testrice end-4      # opens one
```

**The first time** it fetches and builds passt, fetches Arch (0.6 GB) and lets the author's own installer run inside the machine. The table says how long that takes on a fast line. What one setup downloads or compiles is there for the next. From then on a setup is up in about ten seconds.

**You then see** a small window, then the desktop, 1600 x 900. The terminal says when it is up and which keys to try. While the mouse is over the window your keys go to it, Super and Alt+Tab included; move the mouse out and they are yours again. Every start is the first one, so a setup that greets you greets you each time.

**To stop**, close the window, log out inside it, or press Ctrl+C in the terminal. Everything done inside is gone.

| Option | |
|---|---|
| `--size 2560x1440` | Another screen size. |
| `--keyboard de`, `--keyboard us:dvorak` | Instead of your own layout, which it reads from your desktop. |
| `--install` | Installs the setup without opening it. |
| `--rebuild` | Installs the setup again from its newest version. |
| `--remove` | Deletes the installed setup. |

<details>
<summary><strong>Disk space and memory</strong></summary>

Everything is in `~/.cache/testrice/`. Downloaded and compiled packages are in `pkg/` there, which can go. To start over or to be rid of it, delete the folder. It wants 25 GB free before it installs a setup.

While open, a machine may use up to 6 GB of memory and 8 cores.

</details>

## Limits

- Authors change their setups often, so one that installs today may not install next month; if it fails, it says so and names the log.
- What you get is the setup as installed: the author's default wallpaper and colours, not the ones in their screenshots.
- The screen keeps its size: a larger window gets a border, so start with `--size` for a larger desktop.
- No sound, no Bluetooth, no battery. The parts of a setup that show those are empty.
- The machine is online, like any computer in your network. Some setups look up the weather for where you are.
- What listens only on your own computer (127.0.0.1 or ::1), such as a development server or a database without a password, cannot be reached from inside. What listens on your computer's address in your network, or on docker's, can, and so can the other machines there. Names are looked up by your computer's own resolver.
- Tested on KDE Plasma (Wayland) with NVIDIA and AMD graphics. Other desktops are untested. Your keyboard layout is read from KDE or GNOME, elsewhere from `localectl`.

## Contributing

Contributions of any kind are welcome, a new setup most of all.

<details>
<summary><strong>Adding a setup</strong></summary>

Copy a folder in `rices/`. `install.sh` holds the author's steps, run as an ordinary user with sudo on a plain Arch with Hyprland. `rice.json` holds:

- `title`, `author`, `look`, `repo`, `steps`: the credit, a line for the list, and the author's own steps to print.
- `wm`: `hyprland`, `niri`, or anything else for X11.
- `start`: the command that starts it, for X11 and for a Hyprland setup that wants another than `start-hyprland`.
- `ready`: what is on the screen once the desktop is there, by name (`hyprctl layers`, `niri msg layers` or `xwininfo -root -tree`).
- `settings`, for Hyprland: the file where the author wants a user's own settings. Keyboard layout and screen size are added to it in Hyprland's Lua form.
- `hint` and `try`: the keys to tell people, and those `test/look.py` presses (`hold X Y` holds the mouse button there).
- `minutes` and `pace`: how long it took, for the progress bar; after an install `pace` is in `~/.cache/testrice/rice-NAME.pace`.

</details>

<details>
<summary><strong>Tests</strong></summary>

```sh
python3 test/look.py NAME      # opens it as a person would, presses its keys, leaves pictures in test/out/
python3 test/network.py NAME   # nothing inside reaches 127.0.0.1 or ::1 of your computer
python3 test/cards.py          # frames a second on each graphics card
python3 assets/make.py         # remakes the clip and the picture above
```

`look.py` and `make.py` work on a desktop nobody sees and need `kwin_wayland`, `kitty` and Python with dbus, numpy and pillow; `make.py` needs `ffmpeg` too. Nothing shows on your screen.

</details>

Bug reports and feature requests -> [Issues](https://github.com/0xzerolight/testrice/issues).

## License

GNU General Public License v3.0 or later. See [LICENSE](LICENSE).
The setups belong to their authors and keep their own licences; testrice fetches each from its author when you install it.
