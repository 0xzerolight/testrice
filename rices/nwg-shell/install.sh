# The author's steps: their wiki sends you to Arch's page on nwg-shell, which asks for a browser, a file manager and an editor
# before the installer, so that it finds them for its keys. These are the three that page suggests. -a leaves one question: Proceed?
sudo pacman -S --noconfirm --needed firefox thunar typobuster
sudo pacman -S --noconfirm --needed nwg-shell
nwg-shell-installer -a <<< y
# Its settings app holds the keyboard to a US layout. A person would write their own there; left empty, sway takes the machine's.
sed -i 's/"keyboard-xkb-layout": "us"/"keyboard-xkb-layout": ""/' ~/.local/share/nwg-shell-config/settings
