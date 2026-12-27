# The author's steps; -d -r -s is what the installer does when nothing is asked of it, without its questions.
git clone --depth 1 https://github.com/HyDE-Project/HyDE ~/HyDE
cd ~/HyDE/Scripts
# With the shell it wants already chosen, it does not run chsh, which would ask for a password.
sudo pacman -S --noconfirm --needed zsh
sudo chsh -s /usr/bin/zsh "$USER"
# Its package tool still lets pacman ask; an empty line is the default answer to everything.
myShell=zsh ./install.sh -d -r -s < <(yes '')
