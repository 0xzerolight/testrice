#!/bin/bash
# Installs testrice, or its newest version over an older one:
#     curl -fsSL https://raw.githubusercontent.com/0xzerolight/testrice/main/install.sh | bash
set -euo pipefail

say() { printf '%s\n' "$*"; }
die() { say "testrice: $*" >&2; exit 1; }

# In a function, so that nothing runs before all of it has arrived.
main() {
  local app=${XDG_DATA_HOME:-$HOME/.local/share}/testrice bin=$HOME/.local/bin next="testrice end-4" file line terminal=/dev/null
  [ "$(id -u)" != 0 ] || die "run this as yourself, without sudo. It asks for your password when it needs it."
  # A machine that is installing a setup reads it from this folder.
  ! pgrep -f "^qemu-system-x86_64 .*path=$app,mount_tag=testrice," >/dev/null || die "a setup is being installed. Let that finish first."
  # Piped into bash, this script is its own input: questions go to the terminal.
  if { : </dev/tty; } 2>/dev/null; then terminal=/dev/tty; fi

  say "Fetching testrice."
  rm -rf "$app.new"
  mkdir -p "$app.new" "$bin"
  trap 'rm -rf "'"$app"'.new"' EXIT
  curl -fsSL --retry 5 https://github.com/0xzerolight/testrice/archive/refs/heads/main.tar.gz |
    tar xz -C "$app.new" --strip-components=1 testrice-main/{testrice,guest,rices,LICENSE} || die "could not fetch testrice. Are you online?"
  rm -rf "$app"
  mv "$app.new" "$app"
  ln -sfn "$app/testrice" "$bin/testrice"

  # testrice --remove looks for these very lines: off_path() there changes with them.
  if [[ :$PATH: != *:$bin:* ]]; then
    line='export PATH="$PATH:$HOME/.local/bin"  # for testrice'
    case ${SHELL##*/} in
      bash) file=$HOME/.bashrc ;;
      zsh) file=${ZDOTDIR:-$HOME}/.zshrc ;;
      fish) file=${XDG_CONFIG_HOME:-$HOME/.config}/fish/config.fish line='fish_add_path --append --path ~/.local/bin  # for testrice' ;;
      *) file= ;;
    esac
    if [ -z "$file" ]; then
      next="$bin/testrice end-4"
    else
      next="testrice end-4   (in a new terminal)"
      if ! grep -qsxF "$line" "$file"; then
        mkdir -p "${file%/*}"
        if { printf '\n%s\n' "$line" >>"$file"; } 2>/dev/null; then
          say "Added ~/.local/bin to your PATH, in $file."
        else  # home-manager's, for one
          next="$bin/testrice end-4"
          say "$file is read-only. To have ~/.local/bin in your PATH, add this to it:  ${line%  #*}"
        fi
      fi
    fi
  fi

  # On NixOS the packages are testrice's own, Python too, and go when its folder does. Nothing is added to the system or the profile.
  if [ -e /etc/NIXOS ] && say "Getting the packages it needs, for itself only." && nix-build -o "$app/nix" -E 'with import <nixpkgs> {}; buildEnv { name = "testrice"; paths = [ qemu_kvm gnumake gcc python3 ]; }' >/dev/null; then
    sed -i "1s|.*|#!$app/nix/bin/python3|" "$app/testrice"
  elif ! command -v python3 >/dev/null; then
    if command -v apt >/dev/null; then sudo apt install python3 <$terminal
    elif command -v pacman >/dev/null; then sudo pacman -S --needed python <$terminal
    elif command -v dnf >/dev/null; then sudo dnf install python3 <$terminal
    elif command -v zypper >/dev/null; then sudo zypper install python3 <$terminal
    elif command -v xbps-install >/dev/null; then sudo xbps-install -S python3 <$terminal
    elif command -v apk >/dev/null; then sudo apk add python3 <$terminal
    fi || true
    command -v python3 >/dev/null || die "Python 3.11+ is missing. Install it, then run this again."
  fi
  # The system's own Python wherever it will do: the first one in PATH can be an old one of pyenv, conda or a virtual environment.
  if /usr/bin/python3 -c 'import sys; sys.exit(sys.version_info < (3, 11))' 2>/dev/null; then sed -i '1s|.*|#!/usr/bin/python3|' "$app/testrice"; fi
  "$app/testrice" --setup <$terminal
  say "testrice is installed. Open a desktop:  $next"
}

main
