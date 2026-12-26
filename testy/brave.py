"""Czy Brave słucha naszych ustawień i czy linki otwierają się w nim. brave.py <katalog zrzutów>"""
import os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC
o = sys.argv[1]; p = PC("arm64", ram=2048)
try:
    p.konsola(60); p.pierwsze(); p.pulpit(60); time.sleep(4); p.klik(70, 778); time.sleep(9); p.zrzut(f"{o}/br-1.png")
    print("karty przy pierwszym starcie:", p.sh("pgrep -fc -- '--type=renderer'"), "| pamięć:", p.sh("free -m | sed -n 2p"))
    p.klawisz("ctrl", "l"); time.sleep(.5); p.pisz("brave://policy\n"); time.sleep(4); p.zrzut(f"{o}/br-2.png")
    p.klawisz("ctrl", "l"); time.sleep(.5); p.pisz("example.com\n"); time.sleep(5); p.zrzut(f"{o}/br-3.png"); p.klawisz("alt", "f4"); time.sleep(2)
    print("domyślna przeglądarka:", p.x("xdg-mime query default x-scheme-handler/https"), "|", p.sh("readlink -f /etc/alternatives/x-www-browser")); p.menu("?furyos", po=8); p.zrzut(f"{o}/br-4.png")
    print("piaskownica:", p.sh("ls -l /opt/brave.com/brave/chrome-sandbox | cut -c1-10; sysctl -n kernel.unprivileged_userns_clone 2>/dev/null")); print("źródła:", p.sh("cat /etc/apt/sources.list.d/*; ls /etc/cron.daily | tr '\\n' ' '"))
    p.sh("apt-get update -q >/dev/null 2>&1", 60); d = p.sh("unattended-upgrade --dry-run --debug 2>&1 | grep -iE 'allowed origins|not allowed.*brave' | grep -oiE 'origin=Brave Software|not allowed.*brave.*'", 60); print("aktualizuje się samo:", d or "NIE")
finally: p.koniec()
