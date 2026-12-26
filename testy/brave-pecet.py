"""Ikona „Zainstaluj Brave” w wersji na pecety. Udawany procesor jest kilkanaście razy wolniejszy od prawdziwego, więc trwa to kilka minut. brave-pecet.py <katalog zrzutów>"""
import glob, os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC, PROJ
o = sys.argv[1]; H = "fury-haslo-1"; os.environ.setdefault("OBRAZ", sorted(glob.glob(f"{PROJ}/wynik/do-pobrania/FuryOS-*-amd64.iso"))[-1])
p = PC("amd64", ram=2560, smp=4); mow = lambda *a: print(f"{time.time() - p.start:.0f} s:", *a, flush=True)
def czekaj_na(cmd, wynik, limit):
    k = time.time() + limit
    while time.time() < k:
        if p.sh(cmd, 20) == wynik: return True
        time.sleep(4)
    return False
try:
    p.konsola(300); p.pierwsze(H, 300); mow("pulpit", bool(p.pulpit(300))); mow("ikona", czekaj_na("ls /home/fury/Pulpit/fury-brave.desktop | wc -l", "1", 90)); time.sleep(15)
    p.klik(64, 412, 2); mow("okienko", czekaj_na("pgrep -fc 'fury/brave$'", "1", 60)); time.sleep(20); p.zrzut(f"{o}/pc-1-okienko.png"); p.klawisz("ret")
    mow("pyta o hasło", czekaj_na("pgrep -c pkexec", "1", 40)); time.sleep(12); p.pisz(H + "\n"); mow("ruszyło", czekaj_na("pgrep -fc brave-admin", "1", 60)); time.sleep(20); p.zrzut(f"{o}/pc-2-trwa.png")
    mow("zainstalowane", czekaj_na("dpkg -s brave-browser 2>/dev/null | grep -c 'ok installed'", "1", 600)); mow("okienko skończyło", czekaj_na("pgrep -fc brave-admin", "0", 120)); time.sleep(25); p.zrzut(f"{o}/pc-3-gotowe.png")
    p.klawisz("ret"); time.sleep(70); p.zrzut(f"{o}/pc-4-brave.png"); mow("Brave działa, procesów:", p.sh("pgrep -fc '^/opt/brave.com/brave/brave'")); mow("wersja:", p.sh("dpkg-query -W -f='${Version} ${Architecture}' brave-browser"), "| domyślna:", p.x("xdg-mime query default x-scheme-handler/https"), "| pulpit:", p.sh("ls /home/fury/Pulpit").split())
finally: p.koniec()
