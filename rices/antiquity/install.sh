# What the author's README lists as required; their installer only says what is missing.
# qt6-5compat is not on the list, but the bars load it and Arch's quickshell leaves it out. Many a computer has it already.
sudo pacman -S --noconfirm --needed hyprpaper quickshell kitty nemo mako hyprshot jq socat qt6-5compat
# The author's steps: the installer, which asks nothing, then by hand the icons and the name of the screen for the wallpaper.
git clone --depth 1 https://github.com/diinki/linux-antiquity ~/linux-antiquity
cd ~/linux-antiquity
./install.sh
mkdir -p ~/.local/share/icons
cp -r iconTheme/buuf-nestort ~/.local/share/icons/
sed -i 's/DP-2/Virtual-1/' ~/.config/hypr/hyprpaper.conf
