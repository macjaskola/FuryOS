"""Przegląd okien: programy uruchamiane z menu tak jak człowiek, zrzut każdego. okna.py <katalog zrzutów>"""
import os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC
o = sys.argv[1]; os.makedirs(o, exist_ok=True); p = PC("arm64", ram=2048)
def menu(t, s=3): p.klawisz("meta_l"); time.sleep(1); p.pisz(t); time.sleep(1.2); p.klawisz("ret"); time.sleep(s)
def zamknij(): p.klawisz("alt", "f4"); time.sleep(.8)
try:
    p.konsola(60); p.pierwsze(); p.pulpit(60); time.sleep(4)
    menu("nmap"); p.klawisz("up"); time.sleep(.4); p.klawisz("ret"); time.sleep(8); p.zrzut(f"{o}/o1-nmap.png"); p.pisz("exit\n"); time.sleep(.8)
    menu("zadan"); p.zrzut(f"{o}/o2-zadania.png"); zamknij()
    menu("centrum"); p.zrzut(f"{o}/o3-centrum.png"); zamknij()
    menu("wireshark", 6); p.zrzut(f"{o}/o4-wireshark.png"); zamknij()
    menu("poligon"); p.zrzut(f"{o}/o5-poligon.png"); p.klawisz("ret"); time.sleep(.8)
    p.klawisz("meta_l", "l"); time.sleep(2); p.klawisz("shift"); time.sleep(2); p.zrzut(f"{o}/o6-blokada.png")
    p.pisz("fury-haslo-1\n"); time.sleep(3); print("odblokowany:", p.piksel(1230, 768)[0] > 60 or p.piksel(70, 778)[0] > 60)
finally: p.koniec()
