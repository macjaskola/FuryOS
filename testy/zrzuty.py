"""Zrzuty ekranu do README i CZYTAJ, z wersji do rozdawania. zrzuty.py <katalog>  (instalator i Centrum: instaluj.py, z-dysku.py)"""
import glob, os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC, PROJ
o = sys.argv[1]; os.makedirs(o, exist_ok=True); os.environ.setdefault("OBRAZ", sorted(glob.glob(f"{PROJ}/wynik/do-pobrania/FuryOS-*-arm64.iso"))[-1])
p = PC("arm64", ram=1536, wprost=False)
try:   # menu startowe i pytanie o hasło, tak jak na prawdziwym komputerze
    p.czekaj(lambda: p.piksel(5, 5) == (16, 18, 23), 25); time.sleep(.6); p.zrzut(f"{o}/menu-startowe.png"); p.klawisz("ret"); p.czekaj(p.pytanie, 60); time.sleep(1.5); p.pisz("smok2026"); time.sleep(.6); p.zrzut(f"{o}/haslo.png")
finally: p.koniec()
p = PC("arm64", ram=3400, smp=4)
try:
    p.konsola(60); p.pierwsze(); p.pulpit(60); time.sleep(6); p.klik(22, 778); time.sleep(2); p.zrzut(f"{o}/pulpit.png"); p.klawisz("esc"); time.sleep(1)
    p.menu("nmap"); p.klawisz("up"); time.sleep(.5); p.klawisz("ret"); time.sleep(14); p.zrzut(f"{o}/narzedzie.png"); p.klawisz("alt", "f4"); time.sleep(1); p.klawisz("ret"); time.sleep(1)
    p.menu("brave", po=4); p.zrzut(f"{o}/brave.png"); p.klawisz("alt", "f4"); time.sleep(1)
    p.menu("poligon", po=2); print("Poligon po", p.czekaj(lambda: p.sh("curl -fso /dev/null http://localhost:3000 && echo tak") == "tak", 200)); time.sleep(10); p.klik(778, 666); time.sleep(1.5); p.klik(1070, 700); time.sleep(3); p.zrzut(f"{o}/poligon.png")
finally: p.koniec()
