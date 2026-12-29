# The author's steps from the README, which are for typing by hand: what it requires, the fonts, the files copied into ~/.config.
# The wallpaper of its pastel theme, the one it comes with, is among them.
sudo pacman -S --noconfirm --needed awesome feh rofi imagemagick alacritty nautilus i3lock acpi scrot alsa-utils pulseaudio-alsa gtk-update-icon-cache
# The picom the author asks for is gone. Today's covers the screen with a warning about the author's settings; this one, a little
# older, takes them as they are. It no longer knows an option the author starts it with, so rice.json starts it.
yay -S --noconfirm --needed picom-ftlabs-git otf-san-francisco ttf-meslo-nerd-font-powerlevel10k
# The icons of the launcher.
git clone --depth 1 https://github.com/vinceliuice/Tela-icon-theme /tmp/tela
/tmp/tela/install.sh
git clone --depth 1 https://github.com/WillPower3309/awesome-dotfiles ~/awesome-dotfiles
cp -r ~/awesome-dotfiles/* ~/.config
# The step "edit rc.lua": the name of the network card, for the sign in the bar.
sed -i "s/lan = 'enp1s0'/lan = 'eth0'/" ~/.config/awesome/rc.lua
# The theme's colours for the terminal, in the form that today's Alacritty reads; it has no line for the opacity any more.
mkdir -p ~/.config/alacritty
sed '/^background_opacity: 1.0/d' ~/.config/awesome/configuration/pastel/alacritty.yml > ~/.config/alacritty/alacritty.yml
alacritty migrate -c ~/.config/alacritty/alacritty.yml
