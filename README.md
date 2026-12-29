<h1 align="center">testrice</h1>

<p align="center">
<a href="https://github.com/0xzerolight/testrice/releases/latest"><img src="https://img.shields.io/github/v/release/0xzerolight/testrice.svg" alt="Latest release"></a>
<a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.11+-blue.svg" alt="Python 3.11+"></a>
<a href="https://www.gnu.org/licenses/gpl-3.0"><img src="https://img.shields.io/badge/License-GPLv3-blue.svg" alt="License: GPL v3"></a>
<a href="SETUPS.md"><img src="https://img.shields.io/badge/setups-43-8a2be2.svg" alt="43 setups"></a>
<a href="https://github.com/0xzerolight/testrice/stargazers"><img src="https://img.shields.io/github/stars/0xzerolight/testrice?style=social" alt="GitHub stars"></a>
</p>

<p align="center">
Try any Linux rice without touching your own.
</p>

<p align="center">
Please leave a ⭐ star if you like testrice - it helps others find it :).
</p>

<p align="center">
<img src="assets/clip.webp" alt="one terminal, four commands, four desktops opening and closing"><br>
</p>

<table>
<tr>
<td align="center" width="33.33%"><a href="https://github.com/agridyne/dotfiles-dt"><img src="assets/stills/dotfiles-dt.webp" alt="dotfiles-dt by agridyne"></a><br><sub><a href="https://github.com/agridyne/dotfiles-dt">dotfiles-dt</a></sub></td>
<td align="center" width="33.33%"><a href="https://github.com/Blapples/SekaiPop"><img src="assets/stills/sekaipop.webp" alt="SekaiPop by Blapples"></a><br><sub><a href="https://github.com/Blapples/SekaiPop">SekaiPop</a></sub></td>
<td align="center" width="33.33%"><a href="https://github.com/kalugz/Kova"><img src="assets/stills/kova.webp" alt="Kova by kalugz"></a><br><sub><a href="https://github.com/kalugz/Kova">Kova</a></sub></td>
</tr>
</table>

<p align="center">
<strong><a href="SETUPS.md">All setups</a></strong>
</p>

## Installation

```sh
curl -fsSL https://raw.githubusercontent.com/0xzerolight/testrice/main/install.sh | bash
```

### Requirements

- x86-64 Linux
- Virtualization on (`/dev/kvm`)
- 25 GB of free disk space
- 6 GB of free memory

## Usage

### Setups from <a href="SETUPS.md">SETUPS.md</a>:

```sh
testrice                             # list the setups
testrice SETUP_NAME                  # open one, installing it the first time
testrice SETUP_NAME --size 1600x900  # open it in a window instead of full screen
testrice SETUP_NAME --update         # install its newest version
testrice SETUP_NAME --remove         # delete it
testrice --update                    # update testrice itself
testrice --remove                    # delete testrice and all its setups
```

### Any other setup:

```sh
testrice https://github.com/someone/dotfiles   # from a link
testrice ~/dotfiles                            # from a folder

# The first time, you get a shell in a clean Arch machine.
# Install the setup there as its README says, then type exit to open the desktop.
```

## Contributing

Contributions of any kind are welcome, especially new setups.

Bug reports and feature requests -> [Issues](https://github.com/0xzerolight/testrice/issues).

## License

GNU General Public License v3.0 or later. See [LICENSE](LICENSE).
The setups belong to their authors and keep their own licences.
