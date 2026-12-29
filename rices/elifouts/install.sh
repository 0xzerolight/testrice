# On a plain Arch, pacman picks jack2 for a dependency; the installer then asks for pipewire-jack, which excludes it,
# and --noconfirm answers no. Someone at the keyboard would answer yes. Take it from the start.
sudo pacman -S --noconfirm --needed --asdeps pipewire-jack
# The installer lets yay ask about every group of packages; --noconfirm takes yay's defaults.
yay() { command yay --noconfirm "$@" < /dev/null; }
export -f yay
# The author's steps: clone the repository, run the installer. Its questions, in their order: full install, the first style
# (Modern, desktop), automatic; no to a backup, new mirrors, 400 MB of further wallpapers, a login without a password, the
# optional programs (Spotify, Discord ...) and the restart.
git clone --depth 1 https://github.com/elifouts/Dotfiles.git ~/Dotfiles
printf '%s\n' 1 1 a n n n n n n | bash ~/Dotfiles/InstallScripts/install.sh
