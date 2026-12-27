# On a plain Arch, pacman picks jack2 for a dependency; Caelestia then asks for pipewire-jack, which
# excludes it, and --noconfirm answers no. Someone at the keyboard would answer yes. Take it from the start.
sudo pacman -S --noconfirm --needed --asdeps pipewire-jack
# The author's steps: the CLI from the AUR, then its own installer (--noconfirm takes its defaults).
yay -S --noconfirm --needed caelestia-cli
caelestia install --noconfirm --aur-helper yay
