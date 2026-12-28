<h1 align="center">testrice</h1>

<p align="center">
<a href="https://www.gnu.org/licenses/gpl-3.0"><img src="https://img.shields.io/badge/License-GPLv3-blue.svg" alt="License: GPL v3"></a>
<a href="SETUPS.md"><img src="https://img.shields.io/badge/setups-10-8a2be2.svg" alt="10 setups"></a>
<a href="https://github.com/0xzerolight/testrice/stargazers"><img src="https://img.shields.io/github/stars/0xzerolight/testrice?style=social" alt="GitHub stars"></a>
</p>

<p align="center">
Try any Linux rice without touching your own setup.
</p>

<p align="center">
Please leave a ⭐ star if you like testrice - it helps others find it :).
</p>

![two setups, each opened by one command](assets/still.png)

<p align="center">
<img src="assets/clip.gif" alt="one terminal, two commands, two desktops opening and closing"><br>
<a href="assets/clip.mp4">Full size</a>. Startup is sped up 8x; the terminal shows the real seconds.
</p>

<p align="center">
<strong><a href="SETUPS.md">See all the setups</a></strong>
</p>

## Installation

### Requirements

- x86-64 Linux
- Virtualization on (`/dev/kvm`)
- 25 GB of free disk space
- 6 GB of free memory
- These packages:

**Ubuntu**

```sh
sudo apt install git python3 qemu-system-x86 qemu-system-gui qemu-system-modules-opengl qemu-utils curl make gcc
```

**Arch**

```sh
sudo pacman -S --needed git python qemu-desktop curl make gcc
```

### Install

```sh
git clone https://github.com/0xzerolight/testrice.git
cd testrice
./testrice end-4
```

## Usage

```sh
./testrice                          # list the setups
./testrice end-4                    # open one, installing it the first time
./testrice end-4 --size 1600x900    # open it in a window instead of full screen
./testrice end-4 --update           # install its newest version
./testrice end-4 --remove           # delete it
```

### Any other setup

```sh
./testrice https://github.com/someone/dotfiles   # from a link
./testrice ~/dotfiles                            # from a folder
```

The first time, you get a shell in a clean Arch machine. Install the setup there as its README says, then type `exit` to open the desktop.

## Contributing

Contributions of any kind are welcome, a new setup most of all.

Bug reports and feature requests -> [Issues](https://github.com/0xzerolight/testrice/issues).

## License

GNU General Public License v3.0 or later. See [LICENSE](LICENSE).
The setups belong to their authors and keep their own licences.
