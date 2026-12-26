"""Centrum Furii, druga połowa guzików: reguły zapory, liczba poprawek, programy w sieci, ustawienia płyty. centrum2.py <katalog zrzutów> [dograj]"""
import base64, os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC, PROJ
o = sys.argv[1]; p = PC("arm64", ram=2048); H = "fury-haslo-1"
def zgoda(s): time.sleep(1.6); p.pisz(H + "\n"); time.sleep(s)
try:
    p.konsola(60); p.pierwsze(H); p.pulpit(60)
    if "dograj" in sys.argv:
        b = base64.b64encode(open(f"{PROJ}/system/usr/lib/fury/admin", "rb").read()).decode(); p.sh(": > /tmp/b")
        for i in range(0, len(b), 600): p.sh(f"printf %s '{b[i:i + 600]}' >> /tmp/b")
        p.sh("base64 -d /tmp/b > /usr/lib/fury/admin")
    a = "/usr/lib/fury/admin"; s = "systemctl is-enabled apt-daily-upgrade.timer"; print("poprawki wył./wł.:", p.sh(f"{a} auto-wylacz 2>/dev/null; {s}"), "/", p.sh(f"{a} auto-wlacz 2>/dev/null; {s}"))
    time.sleep(2); p.menu("centrum"); przed = p.sh("ls /var/lib/apt/lists | wc -l")
    p.klik(958, 362); zgoda(16); p.zrzut(f"{o}/e1-poprawki.png"); print("listy apt przed i po:", przed, p.sh("ls /var/lib/apt/lists | wc -l"))
    p.sh("(nc -lp 4444 >/dev/null 2>&1 &)"); p.klik(954, 586); zgoda(2.5); p.zrzut(f"{o}/e2-programy.png"); p.klawisz("esc"); time.sleep(1)
    p.klik(923, 306); zgoda(4); p.zrzut(f"{o}/e3-reguly.png"); p.klawisz("alt", "f4"); time.sleep(1.5)
    p.klik(929, 636); time.sleep(1.5); p.zrzut(f"{o}/e4-plyta.png")
finally: p.koniec()
