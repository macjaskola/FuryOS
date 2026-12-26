#!/bin/bash
# FuryOS w okienku na Macu (wersja ARM, więc działa z pełną prędkością).
#   ./uruchom.sh         tak jak z pendrive'a: po zamknięciu wszystko znika
#   ./uruchom.sh dysk    z udawanym dyskiem: możesz zainstalować system, a potem startować już z dysku
#   ./uruchom.sh nowy    jak wyżej, ale najpierw kasuje udawany dysk i zaczyna od zera
# Inny obraz: OBRAZ=ścieżka ./uruchom.sh
case "$1" in ""|dysk|nowy) ;; *) echo "Nie znam \"$1\". Możliwości: ./uruchom.sh, ./uruchom.sh dysk, ./uruchom.sh nowy"; exit 1;; esac
case "$OBRAZ" in ""|/*) ;; *) OBRAZ=$PWD/$OBRAZ;; esac
cd "$(dirname "$0")" || exit 1; Q=/opt/homebrew/share/qemu; I=${OBRAZ:-wynik/FuryOS-arm64.iso}; D=.warsztat/furyos-dysk.qcow2
command -v qemu-system-aarch64 >/dev/null || { echo "Brakuje QEMU. Zainstaluj: brew install qemu"; exit 1; }
[ -f "$I" ] || { echo "Nie ma pliku $I. Zbuduj obraz (./zbuduj.sh) albo pobierz gotowy i wpisz: OBRAZ=ścieżka ./uruchom.sh"; exit 1; }
[ "$1" = nowy ] && rm -f $D $D.nvram
A=(); N=$(mktemp); trap 'rm -f "$N"' EXIT
if [ -n "$1" ]; then
	[ -f $D ] || qemu-img create -q -f qcow2 $D 40G; N=$D.nvram
	A=(-drive "file=$D,format=qcow2,if=none,id=d" -device "virtio-blk-pci,drive=d,bootindex=1"); trap - EXIT
fi
[ -s "$N" ] || cp $Q/edk2-aarch64-vars.fd "$N"
qemu-system-aarch64 -name "FuryOS" -M virt -accel hvf -cpu host -smp 4 -m 2048 \
	-drive if=pflash,format=raw,unit=0,readonly=on,file=$Q/edk2-aarch64-code.fd -drive if=pflash,format=raw,unit=1,file="$N" \
	-device virtio-gpu-pci,xres=1440,yres=900 -display cocoa,zoom-to-fit=on -device qemu-xhci,id=u -device usb-kbd,bus=u.0 -device usb-tablet,bus=u.0 \
	-drive "file=${I//,/,,},format=raw,if=none,id=p,readonly=on" -device usb-storage,bus=u.0,drive=p,removable=on,bootindex=2 "${A[@]}" \
	-nic user,model=virtio-net-pci -audiodev coreaudio,id=a -device intel-hda -device hda-output,audiodev=a
