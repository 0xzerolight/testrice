# Two packages before the author's steps. pacman has to choose a Vulkan driver and would take NVIDIA's: this is the one for
# this machine's graphics card. And Denial brings no terminal, which a computer in use has: kitty, which it gives its colours.
sudo pacman -S --noconfirm --needed vulkan-virtio kitty
# The author's steps: the script that adds their package repository, its one question answered with yes, then the package.
python3 /run/testrice/guest/press "y enter" -- sh -c 'curl -fsSL https://install.denialwm.org | sh'
sudo pacman -Syu --noconfirm denial
# Denial goes by its own settings for the keyboard, not by the machine's. A person would choose their layout there; this
# line in its configuration for the whole machine does it at every start, with the layout testrice hands over.
sudo tee -a /etc/denial/session.conf >/dev/null <<'END2'
mkdir -p ~/.config/denial && python3 -c 'import itertools, json, os
names = [os.environ.get("XKB_DEFAULT_" + n, "").split(",") for n in ("LAYOUT", "VARIANT")]
layouts = [{"layout": l, "variant": v} for l, v in itertools.zip_longest(*names, fillvalue="") if l]
print(json.dumps({"version": 30, "keyboard": {"layouts": layouts}}))' > ~/.config/denial/settings.json
END2
