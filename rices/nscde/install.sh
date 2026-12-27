# The author's step, the screen saver it wants to start, and the X server it runs on.
sudo pacman -S --noconfirm --needed xorg-server xorg-xinit xorg-xwininfo xorg-server-xvfb xorg-fonts-75dpi xorg-fonts-100dpi
yay -S --noconfirm --needed nscde xscreensaver
# Its first start asks a dozen questions in a terminal; Enter takes the author's answer to each. Here on a screen nobody sees.
Xvfb :9 -screen 0 1600x900x24 &
export DISPLAY=:9
sleep 2
nscde &
until xwininfo -root -tree | grep -q FrontPanel && [ -e ~/.NsCDE/Xsettingsd.conf ]; do
  sleep 1
  xdotool key Return
done
sleep 5
kill %1
wait || true
