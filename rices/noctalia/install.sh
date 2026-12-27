# The author's steps: the package, then the lines from the documentation's page on niri added to niri's own first configuration.
sudo pacman -S --noconfirm --needed niri noctalia alacritty xwayland-satellite ttf-dejavu
mkdir -p ~/.config/niri
curl -fsSL "https://raw.githubusercontent.com/YaLTeR/niri/v$(pacman -Q niri | sed 's/.* //; s/-.*//')/resources/default-config.kdl" |
  sed -e '/^spawn-at-startup "waybar"/d' > ~/.config/niri/config.kdl
cat >> ~/.config/niri/config.kdl <<'END'

spawn-at-startup "noctalia"
include "noctalia.kdl"
END
cat > ~/.config/niri/noctalia.kdl <<'END'
hotkey-overlay {
  skip-at-startup
}
window-rule {
  geometry-corner-radius 20
  clip-to-geometry true
}
window-rule {
  match app-id="dev.noctalia.Noctalia"
  open-floating true
  default-column-width { fixed 1080; }
  default-window-height { fixed 920; }
}
debug {
  honor-xdg-activation-with-invalid-serial
}
binds {
  Mod+Space { spawn-sh "noctalia msg panel-toggle launcher"; }
  Mod+S { spawn-sh "noctalia msg panel-toggle control-center"; }
  Mod+Shift+Comma { spawn-sh "noctalia msg settings-toggle"; }
  Alt+Tab { spawn-sh "noctalia msg window-switcher hold"; }
  Alt+Shift+Tab { spawn-sh "noctalia msg window-switcher hold reverse"; }
}
layer-rule {
  match namespace="^noctalia-(bar-[^\"]+|notification|dock|panel|attached-panel|osd)$"
  background-effect {
    xray false
  }
}
END
niri validate
