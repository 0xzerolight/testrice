# Their installer empties pacman's cache near its end. Here that is a folder all setups share, so this one gets its own.
sudo sed -i 's|^CacheDir.*|CacheDir = /var/cache/pacman/pkg/|' /etc/pacman.conf
# Its first scripts want the network looked after by NetworkManager, and GTK 4 for Python, which most desktops have by then.
# expect is for the keys below.
sudo pacman -S --noconfirm --needed networkmanager gtk4 python-gobject expect
sudo systemctl enable --now NetworkManager
# The author's steps. The installer is a full-screen list of some ninety scripts, so its keys are pressed for you: S skips
# a script that fails, as the two for the graphics card do in a machine without one, and Q leaves at the end.
git clone --bare --depth 1 https://github.com/dusklinux/dusky.git ~/dusky
git --git-dir="$HOME/dusky/" --work-tree="$HOME" checkout -f
expect -c '
  set timeout -1; log_user 0; match_max 100000; set stty_init "rows 50 cols 120"; set last ""
  spawn $env(HOME)/user_scripts/arch_setup_scripts/orchestrator.sh --profile 01_main --yes
  expect {
    -re {EXECUTION FAULT: ([\w.]+)} { send_user "skipped: $expect_out(1,string)\n"; send s; exp_continue }
    "SEQUENCE COMPLETE" { send q; exp_continue }
    -re {INITIATED: ([\w.]+)} { if {$expect_out(1,string) ne $last} { set last $expect_out(1,string); send_user "$last\n" }; exp_continue }
    eof
  }
  exit [lindex [wait] 3]'
test -x ~/.local/bin/dusky_center
# They run it on a desktop that is already up. Two of its scripts need one, for the wallpaper and the bar: they run at the start.
cat >> ~/.config/hypr/edit_here/source/autostart.lua <<'LUA'
hl.on("hyprland.start", function()
    hl.exec_cmd("cd ~/user_scripts/arch_setup_scripts/scripts; until pgrep -x waybar; do sleep 0.1; done; ./160_theme_ctl.py; ./410_waybar_swap_config.py --set waybar=15")
end)
LUA
