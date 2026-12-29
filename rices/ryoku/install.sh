# The author's step; --yes takes its installer's own choices instead of asking. It wants the terminal it was typed in
# even then, and there is none here: guest/press makes one, and has no key to press.
curl -fsSL https://raw.githubusercontent.com/Ryoku-dev/ryoku/main/ryoku-shell-installer/install.sh -o /tmp/install.sh
python3 /run/testrice/guest/press "" -- bash /tmp/install.sh --yes --compositor hyprland
# Its panel waits for services that start only once a time server has set the clock, which takes half a minute in this machine.
# The clock is right from the start.
sudo systemctl disable systemd-time-wait-sync
