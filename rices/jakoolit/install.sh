# The author's steps, from the repository the author handed the project to. The installer asks in dialogs, which whiptail
# draws: this answers them in its place, with the dotfiles, zsh and the file manager they use, and "Install" further on.
whiptail() {
  case "$*" in
    *--checklist*) echo dots zsh thunar >&2 ;;
    *--menu*) echo Install >&2 ;;
  esac
}
export -f whiptail
git clone --depth 1 https://github.com/LinuxBeginnings/Arch-Hyprland ~/Arch-Hyprland
cd ~/Arch-Hyprland
# The questions it asks as text: the keyboard found is right, a screen below 1440p, no 12-hour clock, Celsius,
# no gigabyte of extra wallpapers, no restart.
bash ./install.sh < <(printf '%s\n' y 1 n c n n)
