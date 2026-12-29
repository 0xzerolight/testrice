# The author's steps for Arch from the README of the fvwm branch, their edition for daily use, which are for typing by hand.
# Two packages have new names since (JetBrains Mono, conky). fvwm-git no longer builds, so fvwm is its last release; lightly, a
# style for Qt programs, and the author's fork of dunst are gone from the net, so notifications come from the plain dunst.
sudo pacman -S --noconfirm --needed xdg-user-dirs
xdg-user-dirs-update
# Chaotic AUR, by the steps of its website.
sudo pacman-key --recv-key EF925EA60F33D0CB85C44AD13056513887B78AEB --keyserver keyserver.ubuntu.com
sudo pacman-key --lsign-key EF925EA60F33D0CB85C44AD13056513887B78AEB
sudo pacman -U --noconfirm https://cdn-mirror.chaotic.cx/chaotic-aur/chaotic-{keyring,mirrorlist}.pkg.tar.zst
printf '[chaotic-aur]\nInclude = /etc/pacman.d/chaotic-mirrorlist\n' | sudo tee -a /etc/pacman.conf
sudo pacman -Syu --noconfirm
yay -S --noconfirm --needed nitrogen noto-fonts-emoji xorg-xinit slim fish starship papirus-icon-theme xfce4-power-manager \
  xfce4-settings jgmenu thunar thunar-archive-plugin thunar-volman xarchiver unzip unrar rofi picom kitty dockbarx gtk2 gtk3 xorg \
  python git make ttf-jetbrains-mono-nerd playerctl libwnck3 python-pip gtk-engine-murrine appmenu-gtk-module libappindicator \
  libappindicator-gtk2 light pamixer wmctrl bc curl jq maim acpi python-praw tint2 pavucontrol albert redshift qt5ct mate-polkit \
  python-wand conky fvwm npm yaru-sound-theme zsh mpv dunst
# Their scripts call these too; the list leaves them out.
sudo pacman -S --noconfirm --needed alsa-utils xdotool parcellite
cd ~/Downloads
git clone https://github.com/decaycs/gtk3 decay-gtk3
# The sass of that year: today's refuses what the theme is written in.
sudo npm install -g sass@1.54
(cd decay-gtk3/decay && make && sudo make install)
git clone --depth 1 https://github.com/syndrizzle/hotfiles.git -b fvwm
cd hotfiles
cp -r .config .cache .fvwm .icons .local .scripts .wallpapers ~/
cp .xinitrc .Xresources .gtkrc-2.0 .api_keys ~/
sudo cp etc/slim.conf /etc/slim.conf
sudo cp -r usr/* /usr/
# The eww of that year, which came with the folders just copied, and not one built today: that names its windows
# otherwise, and fvwm no longer knows the bar.
sudo cp ~/.local/bin/eww /usr/bin/eww
# What the author has set by hand: fish as the shell, which also says where the notifications are kept, the wallpaper in
# nitrogen, the dock's place and theme in its preferences, and the answers to Albert's first start.
sudo chsh -s /usr/bin/fish "$USER"
mkdir -p ~/.config/nitrogen ~/.local/share/albert
printf '[xin_-1]\nfile=%s\nmode=5\nbgcolor=#000000\n' ~/.wallpapers/waves.png > ~/.config/nitrogen/bg-saved.cfg
dbus-run-session sh -c 'gsettings set org.dockbarx.dockx position bottom; gsettings set org.dockbarx.dockx theme-file invisible.tar.gz'
printf '[General]\ntelemetry=false\n\n[applications]\nenabled=true\n' > ~/.config/albert/config
printf '[General]\nlast_used_version=%s\n' "$(pacman -Q albert | sed 's/.* //; s/-.*//')" > ~/.local/share/albert/state
rm -rf ~/Downloads/{decay-gtk3,hotfiles}
