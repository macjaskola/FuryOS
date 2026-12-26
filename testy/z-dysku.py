"""Start zainstalowanego systemu z samego dysku: hasło do dysku, logowanie, Centrum Furii. z-dysku.py arm64|amd64 <katalog zrzutów> [bios] [en] [nowe|brave]"""
import os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC, PROJ
arch, o = sys.argv[1:3]; bios = "bios" in sys.argv; w = 1 if arch == "arm64" else 6
p = PC(arch, ram=1536, smp=2, dysk=f"{PROJ}/.warsztat/dysk-{arch}{'-bios' if bios else ''}.qcow2", plyta=False, bios=bios); z = lambda s: p.zrzut(f"{o}/d-{s}.png")
H, S, N = "fury-haslo-1", "smoczy ogien 2026", "nowy ogien 2027"; NOWE = "nowe" in sys.argv   # nowe: zmień hasło dysku w Centrum i sprawdź je przy następnym starcie
def start(haslo, zle=None):
    print("pytanie o hasło po", p.czekaj(p.pytanie, 60 * w)); time.sleep(w)
    if zle: p.pisz(zle + "\n"); time.sleep(6 * w); z("2-zle"); print("stare hasło dysku:", "odrzucone" if p.pytanie() else "WPUŚCIŁO"); 
    p.pisz(haslo); z("1-haslo"); p.klawisz("ret"); time.sleep(2 * w); print("logowanie po", p.czekaj(p.widac_logowanie, 60 * w)); time.sleep(2 * w); z("3-logowanie")
    p.pisz(H + "\n"); print("pulpit po", p.czekaj(p.widac_pulpit, 40 * w)); time.sleep(5 * w)
def brave():
    """Wersja publiczna: ikona na pulpicie instaluje Brave na stałe, więc po ponownym starcie ma być na pasku i się otwierać."""
    global p
    start(S); z("b1-pulpit"); p.klik(64, 412, 2); time.sleep(4 * w); z("b2-okienko"); p.klawisz("ret"); time.sleep(3 * w); p.pisz(H + "\n"); time.sleep(40 * w); z("b3-gotowe"); p.klawisz("ret"); time.sleep(8 * w); z("b4-brave"); p.klawisz("alt", "f4"); time.sleep(w)
    p.qmp("system_powerdown"); time.sleep(4); p.klawisz("ret"); p.czekaj(lambda: not p.zyje(), 30 * w); p.koniec(); p = PC(arch, ram=1536, smp=2, dysk=f"{PROJ}/.warsztat/dysk-{arch}{'-bios' if bios else ''}.qcow2", plyta=False, bios=bios)
    start(S); z("b5-po-starcie"); p.klik(70, 778); time.sleep(9 * w); z("b6-brave"); raise SystemExit
try:
    if "brave" in sys.argv: brave()
    start(S); p.menu("fury center" if "en" in sys.argv else "centrum", w=w); z("5-centrum")
    if NOWE:
        p.klik(*[int(x) for x in os.environ.get("DYSK", "931,412").split(",")]); time.sleep(1.5); p.pisz(S + "\t" + N + "\t" + N); time.sleep(.5); z("6-haslo-dysku"); p.klawisz("ret"); time.sleep(1.8); p.pisz(H + "\n"); time.sleep(16); z("7-po")
        p.klawisz("alt", "f4"); p.qmp("system_powerdown"); time.sleep(4); p.klawisz("ret"); p.czekaj(lambda: not p.zyje(), 25); p.koniec()
        p = PC(arch, ram=1536, smp=2, dysk=f"{PROJ}/.warsztat/dysk-{arch}{'-bios' if bios else ''}.qcow2", plyta=False, bios=bios); start(N, zle=S); z("8-pulpit")
    else:
        p.klawisz("alt", "f4"); time.sleep(w); p.klawisz("meta_l", "l"); time.sleep(2.5 * w); p.klawisz("shift"); time.sleep(2 * w); p.pisz("zle-haslo\n"); time.sleep(4 * w); z("7-blokada"); print("wpuszcza po złym haśle:", p.widac_pulpit()); p.pisz(H + "\n"); time.sleep(4 * w); print("wpuszcza po dobrym:", p.czekaj(p.widac_pulpit, 10 * w) is not None); z("8-po-blokadzie")   # blokada przed terminalem: jego okno zasłania miejsce, po którym test poznaje pulpit
        p.klik(154, 778); time.sleep(3 * w); p.pisz("sudo sh /usr/share/fury/kontrola\n"); time.sleep(2 * w); p.pisz(H + "\n"); time.sleep(9 * w); z("6-kontrola"); p.klawisz("alt", "f4"); time.sleep(w)
finally: p.koniec()
