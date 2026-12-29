# hypryou-utils takes the place of Hyprland's own dialogs. Someone at the keyboard would say yes to that; --noconfirm says no.
sudo pacman -Rdd --noconfirm hyprland-guiutils
# The author's step: the packages from the AUR, with the terminal, icons, font and screenshot editor they recommend.
yay -S --noconfirm --needed hypryou hypryou-utils alacritty tela-circle-icon-theme-nord ttf-meslo-nerd-font-powerlevel10k satty
# Two values of its settings window, in the user's own file. It sets an American keyboard over the one the user has: off.
# Its shadows have strength 5, and Hyprland since allows 4 and shows an error over the bar; this one a person has to set too.
mkdir -p ~/.config/hypryou
echo '{ "input.enabled": false, "shadow.render_power": 4, "__version__": 1 }' > ~/.config/hypryou/settings.json
