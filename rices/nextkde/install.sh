# The setup goes on top of a KDE Plasma that is already in use: here is one, with the terminal, the file manager and the programs
# that the author's bar and control centre ask. pacman has to choose a Vulkan driver and would take NVIDIA's: this is the one
# for this machine's graphics card.
sudo pacman -S --noconfirm --needed vulkan-virtio pipewire-jack noto-fonts-emoji plasma-desktop plasma-nm plasma-pa kscreen breeze-gtk \
  konsole dolphin networkmanager bluez-utils brightnessctl wl-clipboard cliphist xdg-utils spectacle
# The author's steps: the packages of the guide, and opencv, which `doctor` asks for as well.
sudo pacman -S --noconfirm --needed git quickshell cmake ninja gcc qt6-base qt6-declarative \
  qt6-tools qt6-translations qt6-quick3d qt6-svg qt6-imageformats qt6-5compat qt6-wayland \
  go curl extra-cmake-modules wayland wayland-protocols kwindowsystem kiconthemes kglobalaccel \
  kio patchelf kwin kconfig ki18n kguiaddons kcmutils \
  kcoreaddons kdecoration gettext libxcb vulkan-headers opencv
# Then their own tool. `update` takes the latest release. `install` asks nothing itself; pacman does, should that release need
# a package that the guide does not name, and gets a yes. Their last step, `start`, is for a desktop that is already running.
git clone --depth 1 https://github.com/SuceV587/NextKde.git ~/NextKde
cd ~/NextKde
./tools/kosctl update
./tools/kosctl doctor
./tools/kosctl install < <(yes)
