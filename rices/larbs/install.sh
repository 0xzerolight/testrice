# The author's steps, as root. The installer asks in boxes on a terminal, so it gets one and these answers: go on twice, the
# user to install for, that user's password twice, yes to overwriting the user's settings, start. Then Enter for its last message.
# It first sets the clock with ntpd, whose port 123 does not get out of this machine: it would wait for an answer forever.
# The clock is right already, so ntpd is stopped.
curl -fsSL https://larbs.xyz/larbs.sh -o /tmp/larbs.sh
answers() {
  for answer in '' '' rice rice rice '' ''; do
    until pgrep -x whiptail >/dev/null; do sleep 1; done
    sleep 3
    printf '%s\r' "$answer"
    sleep 1
  done
  while sleep 5; do printf '\r'; sudo pkill -x ntpd || true; done
}
sudo script -qec "sh /tmp/larbs.sh" /dev/null < <(answers)
# His desktop starts PipeWire itself. This machine's own would start a second one beside it, and then neither has any sound.
sudo systemctl --global disable pipewire.socket pipewire-pulse.socket
# It says nothing when a program did not get installed.
command -v dwm dwmblocks dmenu st lf zathura librewolf
test -x ~/.config/x11/xinitrc
