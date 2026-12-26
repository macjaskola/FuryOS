#!/bin/sh
# Przygotowuje warsztat (wewnątrz maszyny z Debianem). Można puszczać wielokrotnie.
set -e
mkdir -p /w
[ "$(blkid -o value -s TYPE /dev/vdb)" = ext4 ] || mkfs.ext4 -q -L warsztat /dev/vdb
mountpoint -q /w || mount -o noatime /dev/vdb /w
export DEBIAN_FRONTEND=noninteractive
P="mmdebstrap arch-test cloud-guest-utils qemu-user-binfmt squashfs-tools xorriso mtools dosfstools librsvg2-bin imagemagick inkscape fdisk e2fsprogs apt-utils dpkg-dev x11-apps rsync grub-common xz-utils zstd potrace gettext gcc-x86-64-linux-gnu gcc libc6-dev libc6-dev-amd64-cross fonts-liberation fonts-inter curl gpg"
dpkg -s $P >/dev/null 2>&1 || { apt-get update -q; apt-get install -yq --no-install-recommends $P; }
mkdir -p /w/apt
growpart /dev/vda 1 >/dev/null 2>&1 && resize2fs /dev/vda1 >/dev/null 2>&1 || true
