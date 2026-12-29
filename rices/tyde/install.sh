# The author's steps, after what they need: what Fyne's documentation names for compiling, two of the tools their README names
# for running, and a terminal for the launcher to find.
sudo pacman -S --noconfirm --needed go xorg-server-devel libxcursor libxrandr libxinerama libxi wayland libxkbcommon \
  arandr brightnessctl xorg-xrandr xorg-xset alacritty
cd ~
git clone https://github.com/fyshos/tyde
cd tyde
make
sudo make install
# Tyde takes its scale from the size of the screen in millimetres. A real screen says that from the start; this one says
# 162 x 129 until qemu's window has grown, and everything would be drawn twice as large. So X waits for it, 5 seconds at most.
sudo tee /etc/X11/xinit/xinitrc.d/90-screen-size.sh >/dev/null <<'END_OF_FILE'
for i in $(seq 50); do xrandr | grep -q '162mm x 129mm' || break; sleep 0.1; done
END_OF_FILE
