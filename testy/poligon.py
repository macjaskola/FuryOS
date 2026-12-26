"""Prawdziwy Poligon (pobiera ok. 200 MB): czy przykłady narzędzi do stron coś w nim znajdują, czy sklep to wytrzymuje i czy po upadku sam wstaje. poligon.py <katalog zrzutów>"""
import os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC
o = sys.argv[1]; p = PC("arm64", ram=3900, smp=4); zyje = lambda: p.sh("curl -m 8 -fso /dev/null http://localhost:3000 && echo tak || echo NIE", 12)
try:
    p.konsola(60); p.pierwsze(); p.pulpit(60); time.sleep(4); p.menu("poligon", po=2); print("Poligon działa po", p.czekaj(lambda: zyje() == "tak", 200), flush=True); time.sleep(8); p.zrzut(f"{o}/pg-1.png"); p.klawisz("alt", "f4"); time.sleep(2)   # zamyka przeglądarkę, zostaje okno Poligonu
    for l in p.sh("grep -P '^www\\t' /usr/share/fury/narzedzia.tsv | grep localhost").splitlines():
        n, c = l.split("\t")[1], l.split("\t")[4]; t = time.time()
        if n == "dirb": continue   # bez prawdziwego terminala wywraca się przy starcie; w oknie działa
        w = p.sh(f"cd /tmp; timeout 22 script -qec '{c}' /dev/null </dev/null >/tmp/o 2>&1; echo kod $?; tr '\\r' '\\n' < /tmp/o | sed 's/\\x1b\\[[0-9;]*[a-zA-Z]//g' | grep -aE 'ftp|assets|Express|Juice|injectable|X-Frame|WAF' | grep -av Progress | head -3 | cut -c1-120", 45); print(f"{n} ({time.time() - t:.0f} s, sklep żyje: {zyje()}) {w}", flush=True)
    print("upadek:", p.sh("kill -KILL $(pgrep -f juice-shop/build/app.js | tail -1); sleep 1; curl -m 1 -fso /dev/null http://localhost:3000 || echo leży")); print("sam wstał, sekunda testu:", p.czekaj(lambda: zyje() == "tak", 40))
    p.klawisz("alt", "f4"); time.sleep(6); print("po zamknięciu okna:", p.sh("runuser -l fury -c 'podman ps -aq | wc -l'"), "kontenerów")
finally: p.koniec()
