#!/bin/sh
# Ściąga i rozpakowuje czystego Debiana z naszą listą pakietów.  1-baza.sh amd64|arm64
# Całość w klamrach: powłoka wczytuje skrypt od razu, więc można go bezpiecznie edytować w trakcie pracy.
{
set -e
A=$1; B=/w/$A; C=/w/apt/$A; M=http://deb.debian.org/debian; K="main contrib non-free non-free-firmware"
mkdir -p "$C"
P=$(sed 's/#.*//' /proj/budowa/pakiety.txt | awk -v a="$A:" '/^[a-z0-9]+:( |$)/{if($1!=a)next; $1=""} {print}' | tr -s ' \n' ',' | sed 's/^,//;s/,$//')
if [ ! -d "$B" ] || [ -n "$OD_ZERA" ]; then
	rm -rf "$B.nowa"
	mmdebstrap --architectures="$A" --variant=important --aptopt='APT::Install-Recommends "false"' --include="$P" \
		--skip=download/empty --skip=essential/unlink \
		--setup-hook='mkdir -p "$1/var/cache/apt/archives"' --setup-hook="rsync -a $C/ \"\$1/var/cache/apt/archives/\"" \
		--customize-hook="rsync -a --include='*.deb' --exclude='*' \"\$1/var/cache/apt/archives/\" $C/" \
		trixie "$B.nowa" "deb $M trixie $K" "deb $M trixie-updates $K" "deb http://security.debian.org/debian-security trixie-security $K"
	rm -rf "$B"; mv "$B.nowa" "$B"
fi
# dociągnij poprawki i brakujące pakiety
trap 'umount "$B/proc" "$B/dev"' EXIT; mount -t proc proc "$B/proc"; mount --bind /dev "$B/dev"
R="env DEBIAN_FRONTEND=noninteractive chroot $B"; cp /etc/resolv.conf "$B/etc/resolv.conf"
rm -f "$B"/etc/apt/sources.list.d/*; printf 'deb %s trixie %s\ndeb %s trixie-updates %s\ndeb http://security.debian.org/debian-security trixie-security %s\n' "$M" "$K" "$M" "$K" "$K" > "$B/etc/apt/sources.list"
# Brave prosto od autora. Klucz pobieramy raz i sprawdzamy odcisk, potem pilnuje go pakiet brave-keyring
G=usr/share/keyrings/brave-browser-archive-keyring.gpg; [ -s "$B/$G" ] || curl -fsSLo "$B/$G" https://brave-browser-apt-release.s3.brave.com/brave-browser-archive-keyring.gpg
gpg --show-keys --with-colons "$B/$G" 2>/dev/null | grep -q DBF1A116C220B8C7164F98230686B78420038257; BR=/proj/system/etc/apt/sources.list.d/brave-browser.sources; cp "$BR" "$B/etc/apt/sources.list.d/"
$R apt-get purge -yq firefox-esr firefox-esr-l10n-pl || true   # pozostałość po starszej wersji
$R apt-get update -q; $R apt-get install -yq --no-install-recommends $(echo "$P" | tr , ' ') brave-browser; $R apt-get full-upgrade -yq --no-install-recommends; $R apt-get autoremove -yq
# w obrazie ma być jedno jądro, najnowsze; starsze zostają po aktualizacji
N=$(ls "$B/boot" | sed -n 's/^vmlinuz-//p' | sort -V | tail -1); for k in $(ls "$B/boot" | sed -n 's/^vmlinuz-//p' | grep -vxF "$N"); do $R apt-get purge -yq "linux-image-$k"; done
# pakiety odświeżające program startowy: instalator wybierze właściwy. Muszą mieć tę samą wersję co reszta GRUB-a, więc bierzemy je za każdym razem od nowa
if [ "$A" = amd64 ]; then K="grub-efi-amd64 grub-pc"; else K=grub-efi-arm64; fi
rm -rf "$B/tmp/grub"; mkdir "$B/tmp/grub"; chmod 777 "$B/tmp/grub"; $R sh -c "cd /tmp/grub && apt-get download -q $K"; rm -rf "/w/apt/grub-$A"; mv "$B/tmp/grub" "/w/apt/grub-$A"
cmp "$BR" "$B/etc/apt/sources.list.d/brave-browser.sources"; [ "$(ls "$B/etc/apt/sources.list.d")" = brave-browser.sources ]
echo "BAZA $A DOPASOWANA: $(du -smx "$B" | cut -f1) MB, Brave $($R dpkg-query -W -f='${Version}' brave-browser)"
exit
}
