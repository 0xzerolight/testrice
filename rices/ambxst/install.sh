# Ambxst comes without a terminal, and whoever types the author's steps has one.
sudo pacman -S --noconfirm --needed kitty
# The author's steps: his installer, which asks nothing, then Ambxst's line in Hyprland's configuration.
curl -fsSL get.axeni.de/ambxst | sh
ambxst install hyprland
# His last step is to start Ambxst once by hand on a running Hyprland: only then is the file made that this line loads.
# There is no screen here, so Hyprland gets one that the kernel makes up. The empty file is there because Ambxst's helper
# watches it only if it finds it at its start, and would otherwise make that file at the second start, not the first.
sudo modprobe vkms
sudo udevadm settle
touch ~/.local/share/ambxst/axctl.toml
LIBSEAT_BACKEND=noop Hyprland &>/dev/null &
timeout 60 bash -c 'until ls "$XDG_RUNTIME_DIR"/hypr/*/.socket.sock "$XDG_RUNTIME_DIR"/wayland-1; do sleep 1; done' &>/dev/null
export HYPRLAND_INSTANCE_SIGNATURE=$(ls "$XDG_RUNTIME_DIR/hypr") WAYLAND_DISPLAY=wayland-1
ambxst &>/dev/null &
timeout 60 bash -c 'until grep -qs launcher ~/.local/share/ambxst/hyprland.lua; do sleep 1; done'
sleep 10 # for the rest of what it makes at its first start: colours, small pictures of the wallpapers
ambxst quit
hyprctl dispatch 'hl.dsp.exit()'
wait
# A Hyprland that has run once before says at its next start that it was updated, and here every start is that next one.
rm -r ~/.local/share/hyprland
