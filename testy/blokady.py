"""Blokada zgadywania hasła i praca na 1 GB RAM. blokady.py <katalog zrzutów>"""
import os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC
o = sys.argv[1]; p = PC("arm64", ram=1024)
try:
    p.konsola(60); p.pierwsze(); print("pulpit po", p.pulpit(60)); time.sleep(4); print(p.sh("free -m | sed -n 1,3p"))
    p.sh("useradd -m testowy; echo testowy:Dobre-Haslo-1 | chpasswd")
    proba = lambda h: p.sh(f"echo {h} | runuser -u fury -- su testowy -c 'echo WPUSZCZONY' 2>&1 | tail -1", 15)
    print("dobre hasło na początku:", proba("Dobre-Haslo-1")); [proba("zle") for _ in range(8)]
    print("dobre hasło po 8 pomyłkach:", proba("Dobre-Haslo-1")); print("po odblokowaniu:", p.sh("faillock --user testowy --reset; echo ok"), proba("Dobre-Haslo-1"))
    p.klik(70, 778); time.sleep(10); print("z Brave na 1 GB:"); print(p.sh("free -m | sed -n 2,3p")); p.zrzut(f"{o}/b-1gb.png")
finally: p.koniec()
