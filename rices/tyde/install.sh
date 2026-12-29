# The author's steps, after what they need: what Fyne's documentation names for compiling, two of the tools their README names
# for running, and a terminal for the launcher to find.
sudo pacman -S --noconfirm --needed go xorg-server-devel libxcursor libxrandr libxinerama libxi wayland libxkbcommon \
  arandr brightnessctl xorg-xrandr xorg-xset alacritty
cd ~
git clone https://github.com/fyshos/tyde
cd tyde
make
sudo make install
