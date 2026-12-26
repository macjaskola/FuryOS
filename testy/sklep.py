"""Właściciel instaluje grę ze sklepu i ją uruchamia. sklep.py <katalog zrzutów>"""
import os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC
o = sys.argv[1]; os.makedirs(o, exist_ok=True); p = PC("arm64", ram=2048); jest = lambda: p.sh("dpkg-query -W -f='${db:Status-Status}' gnome-mines 2>/dev/null; echo")[:9] == "installed"
def uruchom(c): p.klawisz("alt", "f2"); time.sleep(1.5); p.pisz(c); time.sleep(.8); p.klawisz("ret")
try:
    p.konsola(60); p.pierwsze(); p.pulpit(60); time.sleep(3)
    uruchom("gnome-software"); print("listy po", p.czekaj(lambda: p.sh("ls /var/lib/apt/lists | grep -c Packages")[:1] not in ("0", ""), 45)); time.sleep(6); p.zrzut(f"{o}/s1-sklep.png"); p.klik(937, 640); time.sleep(7); p.zrzut(f"{o}/s1b-kategoria.png")
    p.sh("pkill gnome-software"); time.sleep(1); uruchom("gnome-software --details-pkg gnome-mines"); time.sleep(9); print("przed kliknięciem zainstalowana:", jest())
    p.klik(int(os.environ.get("X", 1015)), int(os.environ.get("Y", 189))); time.sleep(3); p.zrzut(f"{o}/s2-zgoda.png"); p.pisz("fury-haslo-1\n"); time.sleep(2); p.zrzut(f"{o}/s2-klik.png"); p.czekaj(jest, 45); time.sleep(3); print("po kliknięciu zainstalowana:", jest()); p.zrzut(f"{o}/s3-po.png")
    p.sh("pkill gnome-software"); uruchom("gnome-mines"); time.sleep(5); p.zrzut(f"{o}/s4-gra.png"); print("gra działa:", p.sh("pgrep -u fury -x gnome-mines >/dev/null && echo tak || echo nie"))
    print("otwarte porty na sieć:", p.sh("ss -Htuln | grep -vE '127\\.|\\[::1\\]' || echo brak"))
finally: p.koniec()
