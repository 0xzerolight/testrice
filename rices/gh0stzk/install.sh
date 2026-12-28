# The author's steps. The answers are, in order: go on, his Neovim, his Firefox theme, do not restart.
cd ~
curl -fsSLO https://raw.githubusercontent.com/gh0stzk/dotfiles/master/RiceInstaller
chmod +x RiceInstaller
./RiceInstaller < <(printf 'y\ny\ny\nn\n')
test -x "$(command -v bspwm)" && test -f ~/.config/bspwm/bspwmrc && test ! -s ~/missing_apps.txt
