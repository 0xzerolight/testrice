# The installer empties pacman's cache at its end. A person's is their own; the one here is shared by all setups, so it is
# only read, and what is missing there goes into another.
sudo mkdir /swap/pkg
sudo sed -i '/^CacheDir/a CacheDir = /swap/pkg/' /etc/pacman.conf
sudo mount -o remount,bind,ro /run/pkg
# It brings a yay of its own, and the machine's is in its way. And it turns on Chinese in Arch's list of languages, which
# the machine has only in English.
sudo pacman -Rns --noconfirm yay-bin
echo '#zh_CN.UTF-8 UTF-8' | sudo tee -a /etc/locale.gen
# The author's step. In the menu of desktops the sixth is taken, Shorin Niri; in that of the extras only the first, his
# package repository, which saves compiling (the others are for real hardware, or a long list of applications). No login
# screen and no restart, because testrice starts the desktop itself. The other questions answer themselves after a minute.
python3 /run/testrice/guest/press "" "Select Desktop Environment"=$'\e[B\e[B\e[B\e[B\e[B\r' "Skip All"=$'\x04\r' \
  "Enable Display Manager"=$'n\r' "to cancel"=n -- bash -c 'curl -L shorin.xyz/archsetup | MIRROR=github bash'
test -f ~/.config/niri/binds.kdl && test -d ~/.config/waybar
sudo mount -o remount,bind,rw /run/pkg
sudo rm -rf /swap/pkg
