"""Okno wyboru tapety: czy otwiera się na naszych obrazkach i czy zmiana działa. tapety.py <katalog zrzutów>"""
import os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC
o = sys.argv[1]; p = PC("arm64", ram=1800); xf = lambda: p.x("xfconf-query -c xfce4-desktop -l -v | grep -E 'last-image|image-path'")
try:
    p.konsola(60); p.pierwsze(); p.pulpit(60); time.sleep(3); print(xf()); p.klik(640, 250, b="right"); time.sleep(1.2); p.zrzut(f"{o}/tp-0.png"); p.klawisz("esc"); time.sleep(.5)
    p.klawisz("alt", "f2"); time.sleep(2); p.pisz("xfdesktop-settings"); time.sleep(1.5); p.klawisz("ret"); time.sleep(7); p.zrzut(f"{o}/tp-1.png"); p.klik(580, 240); time.sleep(3); p.zrzut(f"{o}/tp-2.png"); print(xf())
finally: p.koniec()
