# The author's guide, step by step, for a machine that has Arch and yay. Two packages it names have left Arch since:
# pywal now comes from the AUR, and python2, which Polybar no longer needs, is left out.
sudo pacman -S --noconfirm --needed i3 rxvt-unicode dmenu vim ranger feh imagemagick python-pip w3m
sudo pacman -S --noconfirm --needed cairo libxcb xcb-proto xcb-util-image xcb-util-wm xcb-util-xrm jsoncpp
yay -S --noconfirm --needed python-pywal polybar-git otf-overpass neofetch
mkdir -p ~/Pictures/Wal
curl -fsSL -o ~/Pictures/Wal/bg1.jpg https://github.com/IbrahimButt/direwolf-arch-rice/raw/master/images/wallpaper.jpg
cd ~
git clone https://github.com/IbrahimButt/direwolf-arch-rice.git
cp -r ~/direwolf-arch-rice/.config/ ~/
cp -r ~/direwolf-arch-rice/.Xresources ~/
wal -i ~/Pictures/Wal/bg1.jpg
# The guide has everyone put the name of their own screen in place of his.
sed -i 's/DP1-8/Virtual-1/' ~/.config/polybar/config
