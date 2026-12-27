# The author's step. Its installer is a full-screen menu, so its keys are pressed for you: telemetry off (it would
# report the processor and the graphics card to the author), Install, again where a step failed, and no restart at the end.
curl -fsSL https://raw.githubusercontent.com/ilyamiro/serpantinum/master/install/install.sh -o /tmp/install.sh
python3 /run/testrice/guest/press "down down down down space down enter" "Retry step=enter" "Exit to shell=n" -- bash /tmp/install.sh
test -f ~/.config/hypr/config/settings.lua
