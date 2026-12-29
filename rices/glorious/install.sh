# The author's steps from the README, which are for typing by hand: what it requires, then the folder of one of the four setups,
# here Floppy, the author's favourite. They are from 2020, and three of the programs have since moved on without them:
# Awesome from git must run on Lua 5.3, as the author's wiki says. Its package now takes the newest Lua, so it is told the older.
git clone --depth 1 https://aur.archlinux.org/awesome-git.git /tmp/awesome
cd /tmp/awesome
sed -i "s/^pkgname=.*/pkgname=awesome-lua53-git/; s/^_LUA_VER=.*/_LUA_VER=5.3/; s/'lua'$/'lua53'/; s/'lua-lgi-git'/'lua53-lgi'/" PKGBUILD
makepkg -sri --noconfirm
# Today's picom covers the screen with a warning about the author's settings; this one, a little older, takes them as they are.
# None still knows an option the author starts it with, so rice.json starts it, and Awesome then finds it running.
yay -S --noconfirm --needed picom-ftlabs-git
# What its panels, widgets and keys ask for: the wiki's lists, without what is for batteries, backlights and Bluetooth.
sudo pacman -S --noconfirm --needed gtk3 inter-font kitty firefox dolphin ttf-fantasque-nerd ttf-meslo-nerd noto-fonts-emoji \
  alsa-utils pulseaudio-alsa mpd mpc maim feh xclip xorg-xprop imagemagick redshift upower xdg-user-dirs iproute2 iw ffmpeg jq
# The launcher's look is written for the rofi of its day, and today's draws white boxes over it.
sudo pacman -U --noconfirm https://archive.archlinux.org/packages/r/rofi/rofi-1.6.1-1-x86_64.pkg.tar.zst
cd ~
git clone --depth 1 https://github.com/eromatiya/the-glorious-dotfiles
cp -r the-glorious-dotfiles/config/awesome/floppy ~/.config/awesome
# The step "change the global configuration": the name of the network card, for the sign in the bar.
sed -i "s/wired_interface = .*/wired_interface = 'eth0',/" ~/.config/awesome/configuration/config.lua
