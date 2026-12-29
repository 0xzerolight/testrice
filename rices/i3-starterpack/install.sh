# The author's steps, with Debian's package names in Arch's, and the fish shell the author uses.
# Alsa-utils, brightnessctl, Thunar and Firefox: the desktop the author starts from has them, and the configuration's keys call them.
sudo pacman -S --noconfirm --needed i3-wm dunst i3lock i3status dmenu perl hsetroot rxvt-unicode xsel lxappearance scrot \
  cmus ranger vim fish alsa-utils brightnessctl thunar firefox xorg-xrdb
chsh -s /usr/bin/fish
cd ~
git clone https://github.com/addy-dclxvi/i3-starterpack.git
cp -a i3-starterpack/. ~
fc-cache -f
