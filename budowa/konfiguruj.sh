#!/bin/sh
# Działa wewnątrz składanego systemu (chroot). Zamienia czystego Debiana w FuryOS.
# WARIANT=publiczny: zamiast Brave jest Firefox, a Brave każdy instaluje sam, prosto od autora
set -e
export DEBIAN_FRONTEND=noninteractive LC_ALL=C.UTF-8
if dpkg -s usbguard >/dev/null 2>&1; then exit 1; fi   # blokowałby klawiatury i pendrive, z którego działa system
# --- język, klawiatura, czas
printf 'pl_PL.UTF-8 UTF-8\nen_US.UTF-8 UTF-8\n' > /etc/locale.gen; locale-gen >/dev/null
echo 'LANG=pl_PL.UTF-8' > /etc/default/locale; ln -sf /usr/share/zoneinfo/Europe/Warsaw /etc/localtime; echo Europe/Warsaw > /etc/timezone
sed -i 's/^XKBLAYOUT=.*/XKBLAYOUT="pl"/;s/^XKBMODEL=.*/XKBMODEL="pc105"/' /etc/default/keyboard
# --- przeglądarka: aktualizuje się tylko od swojego autora
[ "$(ls /etc/apt/sources.list.d)" = brave-browser.sources ]; grep -q brave-browser-apt-release /etc/apt/sources.list.d/brave-browser.sources
if [ "$WARIANT" = publiczny ]; then
	mv /etc/apt/sources.list.d/brave-browser.sources /usr/share/fury/; echo WebBrowser=firefox-esr > /etc/xdg/fury/xfce4/helpers.rc
	sed -i 's/brave-browser\.desktop/firefox-esr.desktop/g' /etc/xdg/fury/mimeapps.list /etc/xdg/fury/xfce4/panel/docklike.rc $(grep -rl brave-browser /etc/xdg/fury*/xfce4/xfconf)
	if grep -rq brave-browser /etc/xdg/fury*; then echo "ZOSTAŁ SKRÓT DO BRAVE" >&2; exit 1; fi
else rm -f /usr/share/icons/hicolor/scalable/apps/fury-brave.svg; fi
echo fury > /etc/hostname; printf '127.0.0.1\tlocalhost\n127.0.1.1\tfury\n::1\tlocalhost ip6-localhost ip6-loopback\n' > /etc/hosts
# --- nazwa systemu (dywersja: aktualizacja base-files jej nie nadpisze)
podmien() { dpkg-divert --quiet --local --rename --divert "$1.debian" --add "$1"; }
podmien /usr/lib/os-release
cat > /usr/lib/os-release <<'X'
PRETTY_NAME="FuryOS 0.4.3"
NAME="FuryOS"
VERSION_ID="13"
VERSION="0.4.3 (na bazie Debian 13 trixie)"
VERSION_CODENAME=trixie
DEBIAN_CODENAME=trixie
ID=furyos
ID_LIKE=debian
LOGO=fury
X
printf 'FuryOS 0.4.3 \\n \\l\n\n' > /etc/issue; : > /etc/motd
podmien /usr/share/backgrounds/xfce/xfce-x.svg; ln -s /usr/share/fury/tapeta.svg /usr/share/backgrounds/xfce/xfce-x.svg   # tylko dla monitora podłączonego później; pierwszą tapetę ustawia xfce4-desktop.xml
# --- zabezpieczenia
passwd -l root >/dev/null
sed -i 's/^ENABLED=.*/ENABLED=yes/' /etc/ufw/ufw.conf
grep -q '^DEFAULT_INPUT_POLICY="DROP"' /etc/default/ufw
pam-auth-update --package --enable fury-faillock fury-faillock-notify 2>/dev/null
grep -q pam_faillock /etc/pam.d/common-auth
sed -i 's/^HOME_MODE.*/HOME_MODE\t0700/' /etc/login.defs
mkdir -p /etc/systemd/coredump.conf.d; printf '[Coredump]\nStorage=none\n' > /etc/systemd/coredump.conf.d/fury.conf
# aktualizacje w tle tylko w zainstalowanym systemie; z pendrive'a zjadałyby RAM
for t in apt-daily.timer apt-daily-upgrade.timer; do mkdir -p /etc/systemd/system/$t.d; printf '[Unit]\nConditionKernelCommandLine=!boot=live\n' > /etc/systemd/system/$t.d/fury.conf; done
systemctl enable -q fury-live fury-straznik NetworkManager ufw apparmor lightdm unattended-upgrades systemd-timesyncd 2>/dev/null
systemctl disable -q e2scrub_reap.service NetworkManager-wait-online.service cups.service 2>/dev/null || true; systemctl set-default -q graphical.target
# --- rozruch: polski ekran startowy i aktualizacje GRUB-a trafiające we właściwe miejsce
cat > /etc/default/grub <<'X'
GRUB_DEFAULT=0
GRUB_TIMEOUT=0
GRUB_TIMEOUT_STYLE=hidden
# "Debian" musi zostać: po tej nazwie aktualizacje znajdują podpisany program startowy
GRUB_DISTRIBUTOR=Debian
GRUB_CMDLINE_LINUX_DEFAULT="quiet splash loglevel=3 plymouth.ignore-serial-consoles slab_nomerge page_alloc.shuffle=1 randomize_kstack_offset=on vsyscall=none"
GRUB_CMDLINE_LINUX=""
GRUB_DISABLE_OS_PROBER=false
# w samym menu ma być nasza nazwa
case "$0" in *grub-mkconfig) GRUB_DISTRIBUTOR=FuryOS;; esac
# obok jest drugi system, np. Windows: pokaż menu, żeby dało się go wybrać
if [ -n "$(os-prober 2>/dev/null)" ]; then GRUB_TIMEOUT=5; GRUB_TIMEOUT_STYLE=menu; fi
X
plymouth-set-default-theme fury
printf 'MODULES=most\nCOMPRESS=zstd\n' > /etc/initramfs-tools/conf.d/fury
# --- odchudzanie: tylko polski i angielski, bez dokumentacji programistycznej (dotyczy też przyszłych aktualizacji)
cat > /etc/dpkg/dpkg.cfg.d/fury <<'X'
path-exclude=/usr/share/locale/*
path-include=/usr/share/locale/pl*
path-include=/usr/share/locale/en*
path-include=/usr/share/locale/locale.alias
path-exclude=/usr/share/doc/*
path-include=/usr/share/doc/*/copyright
path-exclude=/usr/share/man/*
path-exclude=/usr/share/help/*
path-exclude=/opt/brave.com/brave/locales/*
path-include=/opt/brave.com/brave/locales/pl*
path-include=/opt/brave.com/brave/locales/en-*
X
[ ! -d /opt/brave.com ] || find /opt/brave.com/brave/locales -type f ! -name 'pl*' ! -name 'en-*' -delete
find /usr/share/locale -mindepth 1 -maxdepth 1 ! -name 'pl*' ! -name 'en*' ! -name locale.alias -exec rm -rf {} +
find /usr/share/doc -type f ! -name copyright -delete; find /usr/share/doc -type l -delete; find /usr/share/doc -type d -empty -delete; rm -rf /usr/share/man/* /usr/share/help/*
# --- ikony: Papirus w ciemnej wersji, foldery w odcieniu grafitu
F=/usr/share/icons/Fury; O=/usr/share/icons/Papirus; D=
for r in 22x22 24x24 32x32 48x48 64x64; do
	mkdir -p $F/$r/places; D="$D,$r/places"; for f in $O/$r/places/folder-bluegrey*.svg $O/$r/places/user-bluegrey*.svg; do [ -e "$f" ] && ln -sf ../../../Papirus/$r/places/$(basename $f) $F/$r/places/$(basename $f | sed 's/-bluegrey//'); done
done
{ printf '[Icon Theme]\nName=Fury\nInherits=Papirus-Dark,Papirus,Adwaita,hicolor\nDirectories=%s\n' "${D#,},scalable/apps"; printf '[scalable/apps]\nSize=48\nMinSize=8\nMaxSize=256\nContext=Applications\nType=Scalable\n'; for r in 22 24 32 48 64; do printf '[%sx%s/places]\nSize=%s\nContext=Places\nType=Fixed\n' $r $r $r; done; } > $F/index.theme
for r in 22x22 24x24 32x32 48x48 64x64; do [ -e $F/$r/places/folder-publicshare.svg ] || ln -sf ../../../Papirus/$r/places/folder-bluegrey.svg $F/$r/places/folder-publicshare.svg; done
gtk-update-icon-cache -qf $F
# --- narzędzia do pentestów: skrót z opisem po polsku i po angielsku dla każdego, bez zdublowanych pozycji
while IFS="$(printf '\t')" read -r kat cmd nazwa opis przyklad opis_en; do case $kat in \#*|"") continue;; esac
	PATH=$PATH:/usr/sbin command -v $cmd >/dev/null || { echo "BRAK NARZĘDZIA: $cmd" >&2; exit 1; }
	printf '[Desktop Entry]\nType=Application\nVersion=1.0\nName=%s\nComment=%s\nComment[pl]=%s\nExec=/usr/lib/fury/narzedzie %s\nIcon=fury-kat-%s\nTerminal=false\nCategories=X-Fury-%s;\n' "$nazwa" "$opis_en" "$opis" "$cmd" "$kat" "$kat" > /usr/share/applications/fury-n-$cmd.desktop
done < /usr/share/fury/narzedzia.tsv
# programy z okienkami dostają miejsce w naszych kategoriach
przenies() { f=$(ls /usr/share/applications/$1 2>/dev/null | head -1); [ -n "$f" ] || { echo "BRAK PROGRAMU: $1" >&2; exit 1; }; mkdir -p /usr/local/share/applications; sed "s/^Categories=.*/Categories=X-Fury-$2;/" "$f" > /usr/local/share/applications/$(basename "$f"); }
przenies '*ireshark*.desktop' podsluch; przenies '*ettercap*.desktop' podsluch; przenies '*uymager*.desktop' slady; przenies '*GHex*.desktop' kod
# menu: najpierw nasze tematy, pod nimi zwykłe programy; polskie opisy tam, gdzie ich brakuje
python3 - <<'P'
import glob, os, re
s = open("/etc/xdg/menus/xfce-applications.menu").read(); K = "nauka siec www podsluch wifi hasla kod slady obrona".split()
m = "".join(f'<Menu><Name>fury-{k}</Name><Directory>fury-{k}.directory</Directory><Include><Category>X-Fury-{k}</Category></Include></Menu>\n' for k in K); n = "".join(f"<Menuname>fury-{k}</Menuname>\n" for k in K)
s, a = re.subn(r"(<Layout>.*?)<Merge type=\"all\"/>", lambda x: x[1] + n + '<Merge type="all"/>', s, count=1, flags=re.S); i = s.rindex("</Menu>"); s = s[:i] + m + s[i:]; assert a == 1
os.makedirs("/etc/xdg/fury/menus", exist_ok=True); open("/etc/xdg/fury/menus/xfce-applications.menu", "w").write(s)
# (nazwa pl, nazwa en, opis pl, opis en); pusta nazwa zostaje fabryczna. Zmieniamy tylko główną część pliku, bez dodatkowych akcji
PRZ = ("firefox-esr", "Firefox") if os.environ.get("WARIANT") == "publiczny" else ("brave-browser", "Brave")
for f, (np, ne, op, oe) in {PRZ[0]: (PRZ[1], PRZ[1], "Przeglądanie stron WWW", "Browse the web"), "thunar": ("Pliki", "Files", "Przeglądanie plików i folderów", "Browse files and folders"), "xfce4-terminal": ("Terminal", "Terminal", "Wpisywanie poleceń", "Type commands"),
        "xfce4-taskmanager": ("Menedżer zadań", "Task Manager", "Działające programy, procesor i pamięć", "Running apps, processor and memory"), "org.gnome.Software": ("Oprogramowanie", "Software", "Instalowanie i usuwanie programów", "Install and remove apps"),
        "xfce-settings-manager": ("Ustawienia", "Settings", "Wygląd, ekran, klawiatura, dźwięk", "Appearance, display, keyboard, sound"), "libreoffice-writer": ("", "", "Pisanie dokumentów", "Write documents"), "libreoffice-calc": ("", "", "Arkusze i obliczenia", "Spreadsheets and sums"),
        "org.gnome.GHex": ("", "", "Podgląd i edycja plików w zapisie szesnastkowym", "View and edit files in hexadecimal")}.items():
    p = f"/usr/local/share/applications/{f}.desktop"; t = open(p if os.path.exists(p) else f"/usr/share/applications/{f}.desktop").read(); g, k, r = t.partition("\n[Desktop Action")
    g = re.sub(r"^(Comment" + ("|Name" if np else "") + r")(\[\w+\])?=.*\n?", "", g, flags=re.M).replace("[Desktop Entry]\n", "[Desktop Entry]\n" + (f"Name={ne}\nName[pl]={np}\n" if np else "") + f"Comment={oe}\nComment[pl]={op}\n", 1); assert f"Comment[pl]={op}" in g; open(p, "w").write(g + k + r)
P
# Wireshark bez roota dla właściciela komputera; usługi, które same by nasłuchiwały, startują tylko na życzenie
echo 'wireshark-common wireshark-common/install-setuid boolean true' | debconf-set-selections; dpkg-reconfigure -f noninteractive wireshark-common; getent group wireshark >/dev/null
for u in tor tor@default openvpn bettercap smartmontools ettercap postgresql apache2 lm-sensors podman-restart podman-auto-update.timer; do systemctl disable -q $u 2>/dev/null || true; done
# skróty klawiszowe okien: fabryczne plus przyciąganie jak w Windows (klawisz Windows i strzałki)
python3 - <<'P'
import re
s = open("/etc/xdg/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml").read(); f = "/etc/xdg/fury/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml"
m = re.search(r'<property name="xfwm4" type="empty">\s*<property name="default" type="empty">(.*?)</property>\s*(?:<property name="custom"|</property>)', s, re.S); d = re.findall(r'<property name="([^"]+)" type="string" value="([^"]+)"/>', m[1])
w = {"&lt;Super&gt;Left": "tile_left_key", "&lt;Super&gt;Right": "tile_right_key", "&lt;Super&gt;Up": "maximize_window_key", "&lt;Super&gt;Down": "hide_window_key", "&lt;Super&gt;d": "show_desktop_key", **{f"&lt;Super&gt;{i}": f"workspace_{i}_key" for i in range(1, 5)}}
assert len(d) > 20; d = {k: v for k, v in d if k not in w} | w
t = open(f).read().replace("</channel>", '<property name="xfwm4" type="empty"><property name="custom" type="empty">' + "".join(f'<property name="{k}" type="string" value="{v}"/>' for k, v in d.items()) + '<property name="override" type="bool" value="true"/></property></property>\n</channel>'); open(f, "w").write(t)
P
# --- nie marnujemy RAM-u: Bluetooth tylko gdy jest w komputerze, sklep z programami dopiero po kliknięciu
A=/etc/xdg/fury/autostart; mkdir -p $A
for f in org.gnome.Software print-applet; do printf '[Desktop Entry]\nType=Application\nName=%s\nHidden=true\n' $f > $A/$f.desktop; done
printf '[Desktop Entry]\nType=Application\nName=Bluetooth\nExec=sh -c "[ -d /sys/class/bluetooth/hci0 ] && exec blueman-applet"\nOnlyShowIn=XFCE;\n' > $A/blueman.desktop
mkdir -p /etc/systemd/system/blueman-mechanism.service.d; printf '[Unit]\nConditionPathExists=/sys/class/bluetooth/hci0\n' > /etc/systemd/system/blueman-mechanism.service.d/fury.conf
# --- instalator po angielsku: ta sama oprawa, inne slajdy
B=/etc/calamares/branding; cp -r $B/fury $B/fury-en; sed -i 's/^componentName: .*/componentName: fury-en/' $B/fury-en/branding.desc; sed -i 's/"Szczegóły"/"Details"/' $B/fury-en/stylesheet.qss; for i in 1 2 3; do mv $B/fury-en/slajd$i-en.png $B/fury-en/slajd$i.png; rm $B/fury/slajd$i-en.png; done
# --- zbędne pozycje w menu Start
mkdir -p /usr/local/share/applications
for f in calamares com.brave.Browser xfce4-about thunar-bulk-rename pcmanfm-desktop-pref org.freedesktop.Xwayland debian-uxterm debian-xterm xfce4-accessibility-settings xfce4-color-settings lynis lstopo vim python3.13 ktelnetservice6 libreoffice-startcenter libreoffice-xsltfilter org.xfce.mousepad-settings; do [ -f /usr/share/applications/$f.desktop ] && printf '[Desktop Entry]\nType=Application\nName=%s\nExec=true\nNoDisplay=true\n' $f > /usr/local/share/applications/$f.desktop; done
gtk-update-icon-cache -qf /usr/share/icons/hicolor 2>/dev/null || true
/usr/lib/*/glib-2.0/glib-compile-schemas /usr/share/glib-2.0/schemas
update-initramfs -u -k all >/dev/null 2>&1
: > /etc/machine-id; rm -f /var/lib/dbus/machine-id /etc/ssh/ssh_host_* ; rm -rf /var/lib/apt/lists/* /var/cache/apt/*.bin /tmp/* /var/log/*.log /var/log/apt
