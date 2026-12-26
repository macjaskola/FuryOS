#!/bin/sh
# Składa wynik/FuryOS-<arch>.iso.  2-obraz.sh amd64|arm64 [dodatkowe opcje jądra]
# WARIANT=publiczny: obraz do rozdawania, z Firefoksem zamiast Brave, w wynik/do-pobrania/
# Całość w klamrach: powłoka wczytuje skrypt od razu, więc można go bezpiecznie edytować w trakcie pracy.
{
set -e
A=$1; D=$2; V=$(sed -n 's/^VERSION="\([0-9.]*\).*/\1/p' /proj/budowa/konfiguruj.sh); WY=/proj/wynik/FuryOS-$A.iso; W=/w/obraz-$A; S=$W/system; I=$W/iso; CO=/w/$A; M=$CO/usr/lib/grub
for m in var/cache/apt/archives dev/pts dev proc sys ""; do mountpoint -q "$S/$m" && umount -l "$S/$m"; done; rm -rf "$W"; mkdir -p "$S" "$W/g" "$W/r" "$I/live" "$I/boot/grub/fonts" "$I/.disk" "$I/EFI/BOOT"
mount -t overlay overlay -o "lowerdir=$CO,upperdir=$W/g,workdir=$W/r" "$S"
if [ "$WARIANT" = publiczny ]; then   # licencja Brave nie wspomina o rozdawaniu go dalej, więc w tym obrazie nie może zostać ani jeden jego plik
	mkdir -p /proj/wynik/do-pobrania /w/apt/firefox-$A/partial "$S/var/cache/apt/archives"; WY=/proj/wynik/do-pobrania/FuryOS-$V-$A.iso; R="env DEBIAN_FRONTEND=noninteractive chroot $S"; cp /etc/resolv.conf "$S/etc/resolv.conf"
	mount -t proc proc "$S/proc"; mount --bind /dev "$S/dev"; mount --bind /w/apt/firefox-$A "$S/var/cache/apt/archives"
	$R dpkg -L brave-browser brave-keyring > "$W/brave.txt"; [ "$(wc -l < "$W/brave.txt")" -gt 20 ]
	$R apt-get purge -yq brave-browser brave-keyring; $R apt-get install -yq --no-install-recommends firefox-esr firefox-esr-l10n-pl; $R apt-get autoclean -q; umount "$S/var/cache/apt/archives" "$S/dev" "$S/proc"
fi
G=/w/grafika; rm -rf $G; python3 /proj/grafika/rysuj.py $G
rsync -a --chown=0:0 --exclude .DS_Store --exclude /boot /proj/system/ $G/ $([ "$WARIANT" != publiczny ] || echo /proj/publiczna/) "$S/"; chmod -R go-w "$S/usr/lib/fury"; chmod 755 "$S"/usr/lib/fury/*
case $A in amd64) CC=x86_64-linux-gnu-gcc;; *) CC=gcc;; esac; $CC -Os -static -s -Wall -o "$S/usr/lib/fury/straznik" /proj/budowa/straznik.c
# polskie teksty w cudzych programach: takie, jakie ludzie naprawdę mówią
python3 /proj/budowa/tlumaczenia.py "$S"
# pakiety odświeżające program startowy; instalator wybierze właściwy
if [ $A = amd64 ]; then K="grub-efi-amd64 grub-pc"; else K=grub-efi-arm64; fi
mkdir -p /w/apt/grub-$A "$S/usr/share/fury/pakiety"; for k in $K; do ls /w/apt/grub-$A/${k}_*.deb >/dev/null 2>&1 || { cp /etc/resolv.conf "$S/tmp/r"; chroot "$S" apt-get update -q >/dev/null; (cd "$S/tmp" && chroot "$S" sh -c "cd /tmp && apt-get download -q $k") >/dev/null; cp "$S"/tmp/${k}_*.deb /w/apt/grub-$A/; }; cp /w/apt/grub-$A/${k}_*.deb "$S/usr/share/fury/pakiety/"; done
for m in proc sys dev dev/pts; do mount --bind /$m "$S/$m"; done
cp /proj/budowa/konfiguruj.sh "$S/tmp/k.sh"; chroot "$S" env WARIANT="$WARIANT" sh /tmp/k.sh
for m in dev/pts dev sys proc; do umount -l "$S/$m"; done
[ "$WARIANT" != publiczny ] || while read -r f; do if [ -f "$S$f" ] || [ -L "$S$f" ]; then echo "ZOSTAŁO PO BRAVE: $f" >&2; exit 1; fi; done < "$W/brave.txt"
cp "$S"/boot/vmlinuz-* "$I/live/vmlinuz"; cp "$S"/boot/initrd.img-* "$I/live/initrd.img"
mkdir -p /proj/.warsztat/jadro-$A; cp "$I/live/vmlinuz" "$I/live/initrd.img" /proj/.warsztat/jadro-$A/
mksquashfs "$S" "$I/live/filesystem.squashfs" -noappend -quiet -no-progress -comp zstd -Xcompression-level "${KOMPRESJA:-3}" -b 256K -p 'proc d 555 0 0' -p 'sys d 555 0 0' -p 'dev d 755 0 0' -p 'run d 755 0 0' -p 'tmp d 1777 0 0' -e boot/initrd.img-* var/cache/apt/archives proc sys dev run tmp
echo "FuryOS $V $A" > "$I/.disk/info"; cp $G/boot/grub-fury/*.png "$I/boot/grub/"; cp /proj/budowa/grub-motyw.txt "$I/boot/grub/theme.txt"; grub-mkfont -s 18 -o "$I/boot/grub/fonts/fury.pf2" "$(fc-match -f %{file} "Inter:style=Regular")"; cp /usr/share/grub/unicode.pf2 "$I/boot/grub/fonts/"; sed "s|@DODATKI@|$D|" /proj/budowa/grub.cfg > "$I/boot/grub/grub.cfg"
case $A in amd64) E=x86_64-efi; B=x64;; *) E=arm64-efi; B=aa64;; esac
mkdir -p "$I/boot/grub/$E"; cp $M/$E/*.mod $M/$E/*.lst "$I/boot/grub/$E/"
# UEFI: programy startowe podpisane przez Debiana, więc działają z włączonym Secure Boot
BB=$(echo $B | tr a-z A-Z); cp $CO/usr/lib/shim/shim$B.efi.signed "$I/EFI/BOOT/BOOT$BB.EFI"; cp $CO/usr/lib/shim/mm$B.efi.signed "$I/EFI/BOOT/mm$B.efi"; cp $M/$E-signed/gcd$B.efi.signed "$I/EFI/BOOT/grub$B.efi"
truncate -s 12M "$W/efi.img"; mkfs.vfat -n FURY-EFI "$W/efi.img" >/dev/null; mcopy -s -i "$W/efi.img" "$I/EFI" ::/
O="-append_partition 2 0xef $W/efi.img -e --interval:appended_partition_2:all:: -no-emul-boot"
if [ $A = amd64 ]; then
	mkdir -p "$I/boot/grub/i386-pc"; cp $M/i386-pc/*.mod $M/i386-pc/*.lst "$I/boot/grub/i386-pc/"
	printf 'search --file --set=root /.disk/info\nset prefix=($root)/boot/grub\n' > "$W/start.cfg"
	grub-mkimage -d $M/i386-pc -O i386-pc-eltorito -p /boot/grub -c "$W/start.cfg" -o "$I/boot/grub/eltorito.img" biosdisk iso9660 search search_fs_file normal part_msdos part_gpt
	O="-b boot/grub/eltorito.img -no-emul-boot -boot-load-size 4 -boot-info-table --grub2-boot-info --grub2-mbr $M/i386-pc/boot_hybrid.img -eltorito-alt-boot $O"
fi
xorriso -as mkisofs -quiet -r -J -V FURYOS -iso-level 3 -o "$W/f.iso" $O "$I" 2>&1 | grep -v "^xorriso : \(UPDATE\|NOTE\)" || true
cp --no-preserve=all "$W/f.iso" "/proj/wynik/.FuryOS-$A.nowy"; mv -f "/proj/wynik/.FuryOS-$A.nowy" "$WY"; umount "$S" && rm -rf "$W"; fstrim /w || true   # oddaj miejsce Macowi
echo "OBRAZ GOTOWY: $(du -m "$WY" | cut -f1) MB, ${WARIANT:-własny}"
exit
}
