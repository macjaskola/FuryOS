"""Obraz do rozdawania: jest Firefox, nie ma Brave, a ikona „Zainstaluj Brave” go instaluje. publiczna.py <katalog zrzutów> firefox|en|brave|odmowy|malo"""
import glob, os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC, PROJ
o, co = sys.argv[1:3]; os.environ.setdefault("OBRAZ", sorted(glob.glob(f"{PROJ}/wynik/do-pobrania/FuryOS-*-arm64.iso"))[-1]); H = "fury-haslo-1"
p = PC("arm64", ram=1024 if co == "malo" else 2560, dod="fury.lang=en" if co == "en" else "")
def otworz(): p.menu("?brave", po=4)
def czekaj_na(f, limit):
    k = time.time() + limit
    while time.time() < k:
        if f(): return True
        time.sleep(1)
    return False
jest = lambda: p.sh("[ -x /usr/bin/brave-browser-stable ] && dpkg -s brave-browser 2>/dev/null | grep -c 'ok installed'") == "1"
try:
    p.konsola(60); p.pierwsze(H); p.pulpit(60); time.sleep(6); p.zrzut(f"{o}/{co}-1-pulpit.png")
    if co in ("firefox", "en"):
        print("źródła:", p.sh("ls /etc/apt/sources.list.d | wc -l; grep -c . /etc/apt/sources.list").split(), "| pliki Brave:", p.sh("ls -d /opt/brave.com /usr/bin/brave* /usr/share/keyrings/brave* 2>/dev/null | wc -l"), "| domyślna:", p.x("xdg-mime query default x-scheme-handler/https"))
        print("ikona:", p.sh("ls /home/fury/Pulpit /home/fury/Desktop 2>/dev/null").split()); p.klik(70, 778); time.sleep(10); p.zrzut(f"{o}/{co}-2-firefox.png")
        p.klawisz("ctrl", "l"); time.sleep(.5); p.pisz("example.com\n"); time.sleep(5); p.zrzut(f"{o}/{co}-3-strona.png"); p.klawisz("ctrl", "l"); time.sleep(.5); p.pisz("about:policies\n"); time.sleep(3); p.zrzut(f"{o}/{co}-4-ustawienia.png")
        p.klawisz("alt", "f4"); time.sleep(2); otworz(); p.zrzut(f"{o}/{co}-5-okienko.png"); print(p.sh("free -m | sed -n 2p"))
    if co == "brave":
        znak = p.sh("stat -c %Y /var/lib/apt/periodic/update-success-stamp 2>/dev/null || echo brak"); p.klik(64, 412, 2); time.sleep(4); p.zrzut(f"{o}/{co}-2-okienko.png"); p.klawisz("ret"); time.sleep(3); p.zrzut(f"{o}/{co}-3-haslo.png"); t = time.time(); p.pisz(H + "\n"); time.sleep(5); p.zrzut(f"{o}/{co}-4-pobieranie.png")
        print("zainstalowane:", czekaj_na(jest, 150), f"po {time.time() - t:.0f} s"); czekaj_na(lambda: p.sh("pgrep -f brave-admin | wc -l") == "0", 40); time.sleep(5); p.zrzut(f"{o}/{co}-5-gotowe.png"); p.klawisz("ret"); time.sleep(10); p.zrzut(f"{o}/{co}-6-brave.png")
        print("domyślna:", p.x("xdg-mime query default x-scheme-handler/https"), "| pasek:", p.sh("grep ^pinned /home/fury/.config/xfce4/panel/docklike-*.rc"), "| pulpit:", p.sh("ls /home/fury/Pulpit").split()); print("znacznik aktualizacji bez zmian:", p.sh("stat -c %Y /var/lib/apt/periodic/update-success-stamp 2>/dev/null || echo brak") == znak)
        print("źródło:", p.sh("cat /etc/apt/sources.list.d/*; ls /usr/share/keyrings | grep -i brave; ls /var/cache/apt/archives/*.deb 2>/dev/null | wc -l")); print("menu:", p.sh("ls /usr/share/applications/fury-brave.desktop /etc/xdg/fury/autostart/fury-brave.desktop 2>&1 | grep -c 'No such'; grep Comment /usr/local/share/applications/brave-browser.desktop"), "| locale:", p.sh("ls /opt/brave.com/brave/locales | tr '\\n' ' '"))
        p.x("sh -c 'xdg-open https://example.com >/dev/null 2>&1 &'"); time.sleep(5); p.zrzut(f"{o}/{co}-7-link.png"); print(p.sh("df -m / | tail -1; free -m | sed -n 2p"))
        p.sh("apt-get update -q >/dev/null 2>&1", 60); print("aktualizuje się samo:", p.sh("unattended-upgrade --dry-run --debug 2>&1 | grep -oiE 'origin=Brave Software|not allowed.*brave.*' | head -2", 60) or "NIE")
    if co == "odmowy":
        otworz(); p.klawisz("ret"); time.sleep(3); p.klawisz("esc"); time.sleep(3); p.zrzut(f"{o}/{co}-2-anulowane.png"); print("po anulowaniu:", jest(), p.sh("ls /etc/apt/sources.list.d | wc -l"))
        p.sh("nmcli networking off"); p.klawisz("ret"); time.sleep(3); p.pisz(H + "\n"); time.sleep(12); p.zrzut(f"{o}/{co}-3-bez-sieci.png"); print("bez sieci:", jest(), p.sh("ls /etc/apt/sources.list.d /usr/share/keyrings | grep -ci brave")); p.sh("nmcli networking on; echo 'Acquire::https::Dl-Limit \"4000\";' > /etc/apt/apt.conf.d/99wolno; sleep 6", 15)
        p.klawisz("ret"); time.sleep(3); p.pisz(H + "\n"); print("pobiera:", czekaj_na(lambda: p.sh("ls /var/cache/apt/archives/partial/*.deb 2>/dev/null | wc -l") == "1", 25)); p.zrzut(f"{o}/{co}-4-pobiera.png"); p.klawisz("tab"); p.klawisz("ret"); time.sleep(4); p.zrzut(f"{o}/{co}-5-przerwane.png"); print("po przerwaniu:", jest(), p.sh("pgrep -f brave-admin | wc -l; ls /etc/apt/sources.list.d /usr/share/keyrings | grep -ci brave; find /var/cache/apt/archives -name '*.deb' | wc -l").split())
    if co == "malo":
        otworz(); p.klawisz("ret"); time.sleep(3); p.pisz(H + "\n"); time.sleep(4); p.zrzut(f"{o}/{co}-2-odmowa.png"); print("na 1 GB:", jest(), p.sh("free -m | sed -n 2p"))
finally: p.koniec()
