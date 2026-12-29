# The author's steps, after Awesome, the programs their configuration starts and the font of the theme it comes with.
sudo pacman -S --noconfirm --needed awesome rxvt-unicode terminus-font alsa-utils dmenu librewolf mpc mpd scrot unclutter xorg-xbacklight xsel slock
cd ~
git clone --recurse-submodules --remote-submodules --depth 1 -j 2 https://github.com/lcpz/awesome-copycats.git
mkdir -p ~/.config/awesome && mv -bv awesome-copycats/{*,.[^.]*} ~/.config/awesome && rm -rf awesome-copycats
cd ~/.config/awesome
cp rc.lua.template rc.lua
