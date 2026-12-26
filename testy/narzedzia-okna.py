"""Skróty narzędzi przy otwartym terminalu: każde kliknięcie ma dać dokładnie jedno okno. narzedzia-okna.py <katalog zrzutów>"""
import os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC
o = sys.argv[1]; p = PC("arm64", ram=2048)
okna = lambda: int(p.sh('T=$(pgrep -o -f "^(/usr/bin/)?xfce4-terminal"); [ -n "$T" ] && pgrep -c -P "$T" || echo 0').split()[0])   # każde okno terminala to jeden jego proces potomny
try:
    p.konsola(60); p.pierwsze(); p.pulpit(60); time.sleep(3); print("okna na pustym pulpicie:", okna())
    p.klik(154, 778); time.sleep(3); print("zwykły terminal:", okna())
    for n in ("nmap", "sqlmap", "do pentest", "poligon"): p.menu(n, po=5); print(f"po otwarciu {n}:", okna())
    p.zrzut(f"{o}/okna-narzedzi.png")
finally: p.koniec()
