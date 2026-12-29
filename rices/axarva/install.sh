# The author's steps. The answers are, in order: no driver for a graphics card, yay, a screen of 1920x1080. The two functions
# say yes to what makepkg and yay ask inside the installer.
git clone https://github.com/Axarva/dotfiles-2.0.git ~/dotfiles-2.0
cd ~/dotfiles-2.0
chmod +x ./install-on-arch.sh
makepkg() { command makepkg --noconfirm "$@"; }
yay() { command yay --noconfirm "$@"; }
export -f makepkg yay
./install-on-arch.sh < <(printf '4\n2\n2\n')
# What the README lists and the installer leaves out, and what the volume slider asks.
sudo pacman -S --noconfirm --needed firefox brightnessctl alsa-utils alsa-plugins cronie
# The README's two lines for cron leave the quotes and the weather in /tmp, and Arch's cron has a /tmp of its own.
sudo mkdir -p /etc/systemd/system/cronie.service.d
printf '[Service]\nPrivateTmp=no\n' | sudo tee /etc/systemd/system/cronie.service.d/tmp.conf
sudo systemctl enable cronie
crontab - <<CRON
0,30 * * * * $HOME/.config/eww/scripts/getweather
@reboot $HOME/.config/eww/scripts/getquotes
CRON
echo 'export PATH="$PATH:$HOME/bin"' >> ~/.bashrc
# The README has everyone put the full path of a picture of their own here; this one comes with the setup.
sed -i "s|\$HOME/.config/eww/images/eww.png|$HOME/.config/eww/images/p.png|" ~/.config/eww/eww.scss
xmonad --recompile
# The machine's screen is announced a second time just after it starts in a window, as no monitor on a desk is, and the author's
# picom does not survive that: without it no round corners and no blur. So the desktop begins once that is over.
echo 'sleep 2' | sudo tee /etc/X11/xinit/xinitrc.d/90-screen.sh
