# Caelestia is put over a KDE Plasma that is already there; this machine has none.
sudo pacman -S --noconfirm --needed plasma-desktop
# The author's step. --yes takes the defaults; it wants a terminal all the same, and `script` makes one.
script -qec 'curl -fsSL caelestiakde.com/install.sh | sh -s -- --yes' /dev/null </dev/null
