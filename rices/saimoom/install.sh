# The author's is a laptop, and without a battery named BAT0 the configuration stops before its bar. This machine has none, so
# it is told of one, always full.
sudo pacman -S --noconfirm --needed acpica
cat > /tmp/battery.asl <<'ASL'
DefinitionBlock ("", "SSDT", 2, "RICE", "BATTERY", 1) {
  Device (\_SB.BAT0) {
    Name (_HID, EisaId ("PNP0C0A"))
    Name (_STA, 0x1F)
    Name (_BIF, Package () { 1, 5000, 5000, 1, 12000, 500, 200, 1, 1, "BAT0", "1", "LION", "RICE" })
    Name (_BST, Package () { 0, 0, 5000, 12000 })
  }
}
ASL
iasl /tmp/battery.asl
sudo install -Dm644 /tmp/battery.aml /etc/initcpio/acpi_override/battery.aml
echo 'HOOKS+=(acpi_override)' | sudo tee /etc/mkinitcpio.conf.d/battery.conf
sudo mkinitcpio -P
# PulseAudio, which the author's list asks for, takes the place of the machine's own sound server; a person would say yes to that.
sudo pacman -Rdd --noconfirm pipewire-pulse
# Awesome from git: its package now takes the newest Lua, and the author's lock screen comes compiled for Lua 5.4.
git clone --depth 1 https://aur.archlinux.org/awesome-git.git /tmp/awesome
cd /tmp/awesome
sed -i "s/^pkgname=.*/pkgname=awesome-lua54-git/; s/^_LUA_VER=.*/_LUA_VER=5.4/; s/'lua'$/'lua54'/; s/'lua-lgi-git'/'lua54-lgi'/" PKGBUILD
makepkg -sri --noconfirm
# The author's steps from the README, which are for typing by hand. In the list, xorg-init is a slip for xorg-xinit; bluez-plugins
# and the source of cutefish-cursor-themes-git are no longer there; the volume slider and keys need pulseaudio-alsa.
# Today's picom covers the screen with a warning about the author's settings; this one, a little older, takes them as they are.
yay -S --noconfirm --needed picom-ftlabs-git acpid git mpd ncmpcpp wmctrl \
  firefox lxappearance gucharmap thunar alacritty neovim polkit-gnome \
  xdotool xclip scrot brightnessctl alsa-utils pulseaudio pulseaudio-alsa jq acpi rofi \
  inotify-tools zsh mpdris2 bluez bluez-utils acpi_call \
  playerctl redshift cutefish-icons upower xorg xorg-xinit tar
cd ~
git clone --recurse-submodules https://github.com/saimoomedits/dotfiles.git
cd dotfiles
cp -rf .config/* ~/.config/
cp -rf extras/mpd ~/.mpd
cp -rf extras/ncmpcpp ~/.ncmpcpp
cp -rf extras/fonts ~/.fonts
cp -rf extras/scripts ~/.scripts
cp -rf extras/oh-my-zsh ~/.oh-my-zsh
mkdir ~/.themes
cp extras/themes/* ~/.themes
cd ~/.themes
tar -xf Awesthetic.tar
tar -xf Cutefish-light-modified.tar
rm Awesthetic.tar Cutefish-light-modified.tar
sudo chmod -R +x ~/.config/awesome/misc/*
systemctl --user enable mpd
sudo systemctl enable bluetooth
# Today's programs no longer look into ~/.fonts, and today's Alacritty reads its settings in another form,
# without the four sections it would warn about in every window.
mkdir -p ~/.local/share
ln -s ~/.fonts ~/.local/share/fonts
fc-cache
alacritty migrate -c ~/.config/alacritty/alacritty.yml
sed -i '/^\[\(class\|visual_bell\|mouse\..*_click\)\]/,/^$/d' ~/.config/alacritty/alacritty.toml
# Without this file zsh, the author's shell, asks at every start whether to make one.
touch ~/.zshrc
