# The author's steps. What his installer fetches before its questions is there already, so that they come without a pause.
sudo pacman -S --noconfirm --needed python python-pip
pip install --break-system-packages inquirer loguru psutil colorama
git clone https://github.com/meowrch/meowrch --depth 1 --single-branch --recurse-submodules --shallow-submodules ~/meowrch
cd ~/meowrch
# Its questions are a full-screen menu, so its keys are pressed for you: no backup, no boot screens (there is nothing to boot
# here), Hyprland without bspwm, and his own choice for the rest; no restart at the end.
# The menu puts questions to the terminal and waits for answers that only a real one gives; it leaves Apple's alone.
TERM_PROGRAM=Apple_Terminal python3 /run/testrice/guest/press "down enter space down space down space enter enter down space enter enter enter enter enter up enter" "Do you want to reboot=enter" -- sh install.sh
test -f /usr/local/share/meowrch/users/rice/version
