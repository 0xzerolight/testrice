# The author's steps from the README, which are for typing by hand: the packages of the list, the author's fonts, the folders copied,
# a wallpaper. The list says to leave out iwd where something else already looks after the network, as here.
# unzip and inetutils (the sidebar asks it for the machine's name) are not on it, and not on a plain Arch either.
# SwayFX comes first: grimshot's package would otherwise bring the plain sway, and nobody is there to say yes to replacing it.
yay -S --noconfirm --needed swayfx
yay -S --noconfirm --needed python-i3ipc eww rofi dunst libnotify notify-send.sh jq inotify-tools light wget acpid \
  swaybg slurp grim sway-contrib playerctl imagemagick gammastep kdeconnect kitty iproute2 unzip inetutils
curl -fL --retry 5 -o /tmp/fonts.zip 'https://www.dropbox.com/scl/fi/fcjwlalz1zq19a05tdw0f/elenapan-dotfiles-fonts.zip?rlkey=uljkjoyi5qipi6hc9ju9ibk4o&dl=1'
mkdir -p ~/.local/share
unzip -d ~/.local/share/fonts /tmp/fonts.zip
fc-cache
git clone --depth 1 https://github.com/elenapan/dotfiles ~/dotfiles
cp -r ~/dotfiles/config/{sway,eww,dunst,fontconfig,kitty,rofi} ~/.config
# The author has no wallpaper to give and says to take one of your own: this one comes with SwayFX.
cp /usr/share/backgrounds/sway/Sway_Wallpaper_Blue_1920x1080.png ~/.local/share/wallpaper
