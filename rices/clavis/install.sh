# The author's one-command installer stops on today's Arch: it asks pacman something that pacman does not know. These are
# the steps his documentation gives for an installation by hand. First everything that installer would bring along.
yay -S --noconfirm --needed quickshell niri qt6-declarative qt6-svg qt6-wayland qt6-5compat qt6-lottie qt6-location \
  qt6-positioning maplibre-native-qt qtkeychain-qt6 libcava qt6-m3shapes-git ttf-material-symbols-variable jq matugen \
  xdg-utils gvfs libnotify wl-clipboard fd gpu-screen-recorder ffmpeg slurp grim hyprpicker awww rclone brightnessctl ddcutil \
  imagemagick xdg-terminal-exec ttf-lxgw-wenkai-screen ttf-jetbrains-mono-nerd networkmanager bluez upower
# Then the build files of his two projects' latest releases, checked and built in this order. The folders stay: the
# finished shell still loads its libraries from there. Hence -f too, which builds even what was built before.
# One of the author's checks along the way wants a screen, which there is none of yet: Qt can do without.
export QT_QPA_PLATFORM=offscreen
for part in key-cli:key-cli-cpu-power-access.install quickshell:; do
  mkdir -p ~/clavis/${part%:*}
  cd ~/clavis/${part%:*}
  for file in SHA256SUMS PKGBUILD ${part#*:}; do
    curl -fsSLO "https://github.com/StatIndet/${part%:*}/releases/latest/download/$file"
  done
  sha256sum --check --ignore-missing SHA256SUMS
  makepkg -sif --noconfirm
done
systemctl --user enable clavis-shell clavis-clipboard
# Clavis writes no configuration for niri. This is niri's own first one, with the terminal it opens and
# without its list of keys, which would lie over the desktop at every start.
sudo pacman -S --noconfirm --needed alacritty
mkdir -p ~/.config/niri
curl -fsSL "https://raw.githubusercontent.com/YaLTeR/niri/v$(pacman -Q niri | sed 's/.* //; s/-.*//')/resources/default-config.kdl" |
  sed 's|// skip-at-startup$|skip-at-startup|' > ~/.config/niri/config.kdl
# What the first click on "Set up" on the page of shortcuts in the settings does: the author's keys are added to it.
python3 /etc/xdg/quickshell/clavis/scripts/system/niri_config.py '{"operation": "setup", "feature": "binds"}'
niri validate
