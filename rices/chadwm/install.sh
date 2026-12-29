# The author's steps from the README, which are for typing by hand: what it requires, its fonts, the folders, the window manager.
sudo pacman -S --noconfirm --needed dash imlib2 libxft libxinerama xorg-xsetroot xorg-xrdb xorg-xset xorg-xbacklight picom feh acpi rofi \
  ttf-jetbrains-mono-nerd ttc-iosevka pacman-contrib bc maim xclip gd
yay -S --noconfirm --needed eww light
git clone --depth 1 https://github.com/siduck/chadwm ~/.config/chadwm
cd ~/.config/chadwm
cp -r eww rofi ~/.config
cp .Xresources ~
(cd chadwm && sudo make install)
# The icon in the bar that opens the panel looks for it in the author's own home folder, where the author has it.
sudo ln -s ~ /home/siduck
# The README's wallpaper, where the start file looks for one.
curl -fsSL --create-dirs -o ~/Pictures/wall/gruv.png https://raw.githubusercontent.com/siduck/chadwm/screenshots/screenshots/chad.png
# Super+Enter opens st: the author's own, which reads the colours in .Xresources.
git clone --depth 1 https://github.com/siduck/st ~/st
cd ~/st
sudo make install
