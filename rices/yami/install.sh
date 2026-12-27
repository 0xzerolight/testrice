# Yami settles on the desktop it finds, and the machine comes with Hyprland. Its own is niri.
sudo pacman -Rns --noconfirm hyprland
# The author's step. --full puts everything in now instead of asking at the first login; --yes answers the questions.
bash <(curl -fsSL https://raw.githubusercontent.com/Trendorin/yami/main/install.sh) --yes --full --lang en
