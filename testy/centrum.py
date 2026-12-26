"""Centrum Furii: klika przełączniki i sprawdza w systemie, czy naprawdę coś zmieniły. centrum.py <katalog zrzutów>"""
import os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC
o = sys.argv[1]; os.makedirs(o, exist_ok=True); p = PC("arm64", ram=2048); H, N = "fury-haslo-1", "nowe-haslo-22"
fw = lambda: p.sh("ufw status | head -1").split()[-1]; xf = lambda k: p.x(f"xfconf-query -c xfce4-screensaver -p {k}")
def zgoda(h, s=3): time.sleep(1.6); p.pisz(h + "\n"); time.sleep(s)
try:
    p.konsola(60); p.pierwsze(H); p.pulpit(60); time.sleep(4); p.klawisz("meta_l"); time.sleep(1); p.pisz("centrum"); time.sleep(1.2); p.klawisz("ret"); time.sleep(3)
    print("zapora na początku:", fw()); p.klik(997, 306); time.sleep(1.5); p.zrzut(f"{o}/c2-pytanie.png"); p.pisz("zle-haslo-9\n"); time.sleep(3); print("po złym haśle:", fw()); p.klawisz("esc"); time.sleep(1.5)
    p.klik(997, 306); zgoda(H); print("po wyłączeniu:", fw()); p.zrzut(f"{o}/c3-wylaczona.png"); p.klik(997, 306); zgoda(H); print("po włączeniu:", fw())
    print("blokada:", xf("/saver/idle-activation/delay"), "min"); p.klik(890, 536); time.sleep(.8); p.klawisz("down"); time.sleep(.2); p.klawisz("ret"); time.sleep(1.5); print("po zmianie na liście:", xf("/saver/idle-activation/delay"), "min")
    p.klik(997, 536); time.sleep(1.5); print("blokada wyłączona:", xf("/lock/enabled")); p.klik(997, 536); time.sleep(1.5); print("blokada włączona:", xf("/lock/enabled"))
    p.klik(971, 486); zgoda(H, 2.5); p.zrzut(f"{o}/c4-lista.png"); p.klawisz("esc"); time.sleep(1)
    p.klik(966, 247); time.sleep(1.5); p.pisz(N + "\t" + N); time.sleep(.5); p.zrzut(f"{o}/c5-haslo.png"); p.klawisz("ret"); zgoda(H); p.zrzut(f"{o}/c6-po.png")
    sudo = lambda h: p.sh(f"echo {h} | runuser -u fury -- sudo -kS -p '' id -un 2>&1 | tail -1"); print("stare hasło:", sudo(H)); print("nowe hasło:", sudo(N))
finally: p.koniec()
