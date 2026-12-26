"""Nagłówek Centrum Furii ma mówić to samo co lista pod nim: psuje kolejne zabezpieczenia i czyta, co widać. stan.py <katalog zrzutów> [dograj]
dograj: podmienia Centrum w działającym systemie na to z katalogu system/ (bez budowania obrazu)"""
import base64, os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC, PROJ
o = sys.argv[1]; os.makedirs(o, exist_ok=True); p = PC("arm64", ram=2048); zle = []; IGN_AKT = (835, 354)
def wgraj(t, cel):
    b = base64.b64encode(t.encode()).decode(); p.sh(": > /tmp/b"); [p.sh(f"printf %s '{b[i:i + 600]}' >> /tmp/b") for i in range(0, len(b), 600)]; p.sh(f"base64 -d /tmp/b > {cel}")
CZYTAJ = '''import importlib.machinery as m, importlib.util as u, sys
l = m.SourceFileLoader("c", "/usr/lib/fury/centrum"); c = u.module_from_spec(u.spec_from_loader("c", l)); l.exec_module(c)
if len(sys.argv) > 1: st = eval(sys.argv[1]); c.SPR = [f if s == "prawda" else lambda f=f, s=s: (s, *f()[1:4]) for f, s in zip(c.SPR, st)]
r = [(f()[0], f()[1]) for f in c.SPR]; k = c.Okno(); print(k.ik.get_icon_name()[0], "|", k.t.get_text().replace("\\n", " | "), "|", " ".join({True: "Z", None: "Ż", False: "C"}[s] for s, _ in r))
'''
def stan(opis, ikona, *slowa, arg=""):
    w = p.x(f"env LC_ALL=pl_PL.UTF-8 python3 /tmp/czytaj.py {arg} 2>/dev/null").splitlines()[-1]; ok = w.startswith(ikona + " ") and all(s in w for s in slowa); zle.extend([opis] * (not ok)); print("OK " if ok else "ŹLE", opis, "->", w, flush=True)
try:
    p.konsola(60); p.pierwsze(); p.pulpit(60); time.sleep(5); wgraj(CZYTAJ, "/tmp/czytaj.py")
    if "dograj" in sys.argv: wgraj(open(f"{PROJ}/system/usr/lib/fury/centrum").read(), "/usr/lib/fury/centrum")
    Z, Y, C = "security-high", "security-medium", "security-low"; T, N, F = "True", "None", "False"; lista = lambda *zm: "'" + "[" + ",".join(dict(zm).get(i, T) for i in range(8)) + "]" + "'"
    stan("pendrive bez Secure Boot", Y, "nie jest w pełni", "Z Z Ż Z Z Z Z Ż"); p.menu("centrum"); p.zrzut(f"{o}/n1-zolte.png"); p.klawisz("alt", "f4")
    p.sh("ufw disable"); stan("zapora wyłączona", C, "słabo chroniony", "Z C Ż"); p.menu("centrum"); p.zrzut(f"{o}/n2-czerwone.png"); p.klawisz("alt", "f4"); p.sh("ufw --force enable")
    p.sh("mv /usr/bin/ss /usr/bin/ss.x"); stan("nie da się sprawdzić portów", Y, "Z Z Ż Z Z Z Ż Ż"); p.sh("mv /usr/bin/ss.x /usr/bin/ss")
    X = "xfconf-query -c xfce4-screensaver -n -t bool -p"; p.x(f"{X} /saver/idle-activation/enabled -s false"); stan("blokada tylko ręcznie", Y, "Z Z Ż Z Z Ż Z Ż"); p.menu("centrum"); p.zrzut(f"{o}/n5-recznie.png"); p.klawisz("alt", "f4")
    p.x(f"{X} /lock/enabled -s false"); stan("blokada wyłączona", Y, "Z Z Ż Z Z Ż Z Ż"); p.x(f"{X} /lock/enabled -s true"); p.x(f"{X} /saver/idle-activation/enabled -s true"); stan("blokada znowu włączona", Y, "Z Z Ż Z Z Z Z Ż")
    print("blokada:", p.sh("pgrep -u fury -af screensaver")); p.sh("pkill -u fury -f xfce4-screensaver"); time.sleep(1); stan("program blokady nie działa", Y, "Z Z Ż Z Z Ż Z Ż")
    stan("wszystko działa (udawane)", Z, "Komputer jest chroniony", arg=lista())
    for i in range(8): stan(f"tylko pozycja {i} żółta", Y, "nie jest w pełni", arg=lista((i, N))); stan(f"tylko pozycja {i} czerwona", C, "słabo", arg=lista((i, F)))
    # ignorowanie: prawdziwe kliknięcia; „prawda” zostawia pozycji jej prawdziwy stan, reszta udaje zieloną
    I = "/home/fury/.config/fury/ignorowane"; plik = lambda: " ".join(p.sh(f"cat {I} 2>/dev/null").split("\n")); AKT, EKR, PORT = (lista((i, '"prawda"')) for i in (2, 5, 6))
    stan("pendrive, bez ignorowania", Y, arg=AKT); p.menu("centrum"); p.klik(*IGN_AKT); time.sleep(1.5); p.zrzut(f"{o}/n3-ignoruj.png"); print("zapisane:", plik()); stan("pendrive zignorowany", Z, arg=AKT)
    p.klik(*IGN_AKT); time.sleep(1.5); print("po „Nie ignoruj”:", plik() or "pusto"); stan("pendrive znowu ostrzega", Y, arg=AKT); p.klawisz("alt", "f4")
    p.sh(f"mkdir -p $(dirname {I}); echo blokada-recznie > {I}; chown -R fury: $(dirname {I})"); stan("inna przyczyna niż zignorowana", Y, arg=EKR); p.sh(f"echo blokada-program >> {I}"); stan("blokada zignorowana", Z, arg=EKR)
    p.sh("ufw disable; (python3 -m http.server 8080 >/dev/null 2>&1 &)"); time.sleep(1.5); stan("port 8080 widoczny z sieci", Y, arg=PORT); p.sh(f"echo 'port tcp 8080' >> {I}"); stan("port 8080 zignorowany", Z, arg=PORT)
    p.sh("(python3 -m http.server 9090 >/dev/null 2>&1 &)"); time.sleep(1.5); stan("doszedł nowy port 9090", Y, arg=PORT); p.menu("centrum"); p.zrzut(f"{o}/n4-porty.png")
    print("BŁĘDY: " + ", ".join(zle) if zle else "NAGŁÓWEK ZGODNY Z LISTĄ")
finally: p.koniec()
sys.exit(bool(zle))
