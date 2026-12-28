# The author's steps; -d -r -s is what the installer does when nothing is asked of it, without its questions.
git clone --depth 1 https://github.com/HyDE-Project/HyDE ~/HyDE
cd ~/HyDE/Scripts
# Its package tool still lets pacman ask; an empty line is the default answer to everything.
myShell=zsh ./install.sh -d -r -s < <(yes '')
