# The setup goes on top of a KDE Plasma that is already in use; this machine has none. Its own build of Plasma's library comes
# first: it takes the place of Arch's, and pacman, not asked, would refuse to swap them later. Then Plasma itself, with a terminal
# and a file manager. pacman has to choose a Vulkan driver and would take NVIDIA's: this is the one for this graphics card.
sudo pacman -S --noconfirm --needed vulkan-virtio pipewire-jack
yay -S --noconfirm --rebuild aeroshell-libplasma-git
sudo pacman -S --noconfirm --needed plasma-desktop konsole dolphin
# The author's step: the packages from the AUR. Compiled anew each time, because they fit only the Plasma they were made with.
yay -S --noconfirm --rebuild uac-polkit-agent-git aerothemeplasma-desktop-git aeroshell-workspace-git \
  aeroshell-kwin-components-git aeroshell-smod-git aerothemeplasma-sounds-git aerothemeplasma-icons-git
# Their first run: a wizard whose button at the lower right says Next, Apply and Finish, here on a screen nobody sees. Its two
# pages about the login screen want a password and do nothing without; there is no login screen here.
sudo pacman -S --noconfirm --needed --asdeps xorg-server-xvfb xdotool xcb-util-cursor
Xvfb :9 -screen 0 600x400x24 &
export DISPLAY=:9
sleep 2
XDG_CONFIG_DIRS=/etc/xdg/aerothemeplasma:/etc/xdg PLASMA_DEFAULT_SHELL=io.gitgud.wackyideas.desktop QT_QPA_PLATFORM=xcb atpootb &
until grep -q wizardRun=true ~/.config/aerothemeplasmarc; do
  sleep 5
  xdotool mousemove 545 370 click 1
done
sleep 5
kill %1
wait || true
