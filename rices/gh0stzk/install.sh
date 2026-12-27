# The author's steps. The answers are, in order: go on, his Neovim, his Firefox theme, do not restart.
sudo pacman -S --noconfirm --needed xorg-server xorg-xinit xorg-xwininfo
cd ~
curl -fsSLO https://raw.githubusercontent.com/gh0stzk/dotfiles/master/RiceInstaller
chmod +x RiceInstaller
sudo chsh -s /usr/bin/bash "$USER"
printf 'y\ny\ny\nn\n' > ~/answers
# chsh asks for a password that sudo does not need.
mkdir -p ~/once && printf '#!/bin/sh\nexec sudo /usr/bin/chsh "$@" %s\n' "$USER" > ~/once/chsh && chmod +x ~/once/chsh
PATH=~/once:$PATH ./RiceInstaller < ~/answers
rm -r ~/once ~/answers
test -x "$(command -v bspwm)" && test -f ~/.config/bspwm/bspwmrc && test ! -s ~/missing_apps.txt
