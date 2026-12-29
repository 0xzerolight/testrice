# The author's quick way on Arch: Xfce, their package from the AUR, and the setup wizard that comes with it.
yay -S --noconfirm --needed xfce4 gvfs xfce-winxp-tc-git
# `wsetupx --aur` only makes the next start of the computer open that wizard, behind a boot picture. Here it is opened
# at once, on a screen nobody sees, and gets a click on Next, at the lower right, on each of its three pages.
sudo pacman -S --noconfirm --needed xorg-server-xvfb xdotool
Xvfb :9 -screen 0 1280x1024x24 &
export DISPLAY=:9
sleep 2
sudo DISPLAY=:9 dbus-run-session msoobe &
sleep 10
for page in 1 2 3; do
  xdotool mousemove 1258 995 click 1
  sleep 3
done
kill %1
wait || true
test -f ~/.config/autostart/WinTC-Taskband.desktop
