"""Zrzuty wszystkich naszych napisów: hasło przy starcie, Centrum, menu, narzędzia do pentestów, Poligon. teksty.py <katalog zrzutów> [en] [dograj]"""
import base64, io, os, sys, tarfile, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC, PROJ
o = sys.argv[1]; EN = "en" in sys.argv; p = PC("arm64", ram=2048, dod="fury.lang=en" if EN else ""); J = (lambda pl, en: en) if EN else (lambda pl, en: pl)
try:
    p.konsola(60)
    if "dograj" in sys.argv:
        b = io.BytesIO(); t = tarfile.open(fileobj=b, mode="w:xz")
        for f in ("usr/lib/fury", "usr/share/applications", "usr/share/desktop-directories", "usr/share/fury/narzedzia.tsv", "usr/share/polkit-1/actions/org.furyos.policy"): t.add(f"{PROJ}/system/{f}", f, filter=lambda x: (setattr(x, "uid", 0), setattr(x, "gid", 0), setattr(x, "uname", "root"), setattr(x, "gname", "root"), x)[-1])
        t.close(); b = base64.b64encode(b.getvalue()).decode(); p.sh(": > /tmp/b")
        for i in range(0, len(b), 900): p.sh(f"printf %s '{b[i:i + 900]}' >> /tmp/b")
        print(p.sh("base64 -d /tmp/b | tar -xJ -C / ; chmod 755 /usr/lib/fury/* ; grep -c 'Otwarte porty' /usr/lib/fury/centrum"))
    p.zrzut(f"{o}/t0-haslo.png"); p.pierwsze(); p.pulpit(60); time.sleep(4)
    p.menu(J("centrum", "fury center")); p.zrzut(f"{o}/t1-centrum.png"); p.klawisz("alt", "f4"); time.sleep(1)
    p.menu(J("poligon", "training"), po=4); p.zrzut(f"{o}/t2-poligon.png"); p.klawisz("ret"); time.sleep(1.5); p.menu(J("do pentest", "pentesting"), po=4); p.zrzut(f"{o}/t3-pentest.png"); p.klawisz("ret"); time.sleep(1.5)
    p.klik(22, 778); time.sleep(1.5); p.zrzut(f"{o}/t4-menu.png"); p.pisz("qqq"); time.sleep(1.5); p.zrzut(f"{o}/t5-nic.png"); p.klawisz("esc"); p.klawisz("esc"); time.sleep(1); p.klik(65, 415, 2); time.sleep(3); p.zrzut(f"{o}/t6-instalator.png")
finally: p.koniec()
