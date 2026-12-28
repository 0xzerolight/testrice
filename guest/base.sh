#!/bin/bash
# Runs once, as root, in the plain Arch image: what every setup stands on.
set -euxo pipefail
export LC_ALL=C.UTF-8
modprobe qemu_fw_cfg

mount --mkdir -t 9p -o trans=virtio,version=9p2000.L,msize=512000 pkg /run/pkg
# The package cache is a folder of the host, where the guest's download user has no rights of its own.
sed -i -e 's/^#\?ParallelDownloads.*/ParallelDownloads = 8/' -e 's/^DownloadUser/#&/' \
       -e 's|^#\?CacheDir.*|CacheDir = /run/pkg/|' /etc/pacman.conf
bash /run/testrice/guest/mirror
systemctl start pacman-init || true
pacman -Syu --noconfirm --needed archlinux-keyring
pacman -S --noconfirm --needed base-devel git mesa hyprland qemu-guest-agent noto-fonts pipewire-pulse wireplumber

useradd -m -G wheel,video,input rice
install -d -o rice -g rice ~rice/.config # many an installer copies into it without making it
echo rice:rice | chpasswd
echo 'rice ALL=(ALL) NOPASSWD: ALL' > /etc/sudoers.d/rice
echo 'LANG=en_US.UTF-8' > /etc/locale.conf
sed -i 's/^#en_US.UTF-8/en_US.UTF-8/' /etc/locale.gen
locale-gen
hostnamectl hostname arch || echo arch > /etc/hostname
sed -i -e "s/^#\?MAKEFLAGS=.*/MAKEFLAGS=-j8/" -e "s/^PKGEXT=.*/PKGEXT='.pkg.tar'/" -e '/^OPTIONS=/s/ debug/ !debug/' /etc/makepkg.conf

# Most setups install from the AUR and ask for a helper.
su - rice -c 'git clone --depth 1 https://aur.archlinux.org/yay-bin.git ~/yay && cd ~/yay && makepkg -si --noconfirm && rm -rf ~/yay'

install -m644 /run/testrice/guest/testrice-{session,build}.service /etc/systemd/system/
echo qemu_fw_cfg > /etc/modules-load.d/testrice.conf
systemctl enable testrice-session testrice-build
systemctl mask getty@tty1 systemd-networkd-wait-online
systemctl disable sshd || true
# The setups suspend when nobody touches them, and nothing in the window can wake this machine from that.
mkdir -p /etc/systemd/sleep.conf.d
printf '[Sleep]\nAllowSuspend=no\nAllowHibernation=no\n' > /etc/systemd/sleep.conf.d/testrice.conf
touch /etc/cloud/cloud-init.disabled
sed -i 's/^GRUB_TIMEOUT=.*/GRUB_TIMEOUT=0/' /etc/default/grub
grub-mkconfig -o /boot/grub/grub.cfg
fstrim -av || true
