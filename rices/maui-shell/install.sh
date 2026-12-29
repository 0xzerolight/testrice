# The author's steps: scripts/deploy-all.sh builds the shell and the six parts it stands on, and asks nothing. The packages it
# needs are listed there for Fedora only, and the wiki's list for Arch is from the days of Qt 5: here they are by today's names.
sudo pacman -S --noconfirm --needed cmake extra-cmake-modules \
  qt6-base qt6-declarative qt6-svg qt6-wayland qt6-multimedia qt6-positioning qt6-5compat qt6-tools qt6-shadertools qt6-virtualkeyboard \
  kcoreaddons ki18n kconfig kiconthemes kio knotifications kservice solid kidletime kwindowsystem kcrash kdbusaddons kded \
  kpackage kdeclarative kglobalaccel karchive kpeople kdesu kitemmodels kcmutils kirigami kcalendarcore kcontacts kfilemetadata \
  syntax-highlighting kparts prison kunitconversion knotifyconfig kwallet networkmanager-qt phonon-qt6 polkit-qt6 libcanberra libpulse \
  xcb-util-wm akonadi akonadi-calendar akonadi-contacts calendarsupport eventviews grantleetheme kidentitymanagement ktexttemplate \
  bluedevil bluez-qt plasma-nm plasma-pa
# One more of them, which Arch has handed to the AUR, and the author's icons, which the shell looks for. A person has programs
# to open; this machine has none, so it gets a terminal.
yay -S --noconfirm --needed kcalutils luv-icon-theme-git konsole
mkdir ~/maui
git clone --depth 1 https://github.com/Nitrux/maui-shell ~/maui/maui-shell
~/maui/maui-shell/scripts/deploy-all.sh
