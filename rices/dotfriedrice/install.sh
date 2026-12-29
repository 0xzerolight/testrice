# Its installer looks for a graphics card, to choose the driver, and ends where there is none. The machine gets its card
# only when the desktop is opened, so it is named here already: for this one the installer has nothing to add.
lspci() { /usr/bin/lspci; echo "00:02.0 Display controller: Red Hat, Inc. Virtio 1.0 GPU"; }
export -f lspci
# The author's step. The answers are, in order: the folder it proposes, the command line with the niri desktop, a name and
# an address for git, and the password of a new GPG key, twice.
bash <(curl -fsSL https://raw.githubusercontent.com/nickjj/dotfriedrice/master/bootstrap) < <(printf '%s\n' '' 2 rice rice@example.com rice rice)
test -f ~/.config/niri/theme.kdl
# His terminal, Ghostty, wants OpenGL 4.3. The machine's card can do what it needs of that, but on some computers calls
# itself 4.2, and no terminal opens. This goes into the file the author keeps for a user's own settings.
cat >> ~/.config/niri/config.kdl.local <<'KDL'

environment {
    MESA_GL_VERSION_OVERRIDE "4.3"
}
KDL
niri validate
