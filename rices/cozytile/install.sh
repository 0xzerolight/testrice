# The author's steps. The answers are, in order: a PC, no graphics driver (a virtual machine).
git clone https://github.com/Darkkal44/Cozytile.git ~/.srcs/Cozytile
cd ~/.srcs/Cozytile
chmod +x install.sh
# It ends with a restart that only Ctrl+C stops, and that would end this machine before it is kept. So its sudo leaves that one out.
sudo() { [ "$1" = reboot ] || command sudo "$@"; }
export -f sudo
./install.sh < <(printf '2\n4\n')
test -x "$(command -v qtile)" && test -f ~/.config/qtile/config.py && test -d ~/.cache/wal
