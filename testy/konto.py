"""Start z pendrive'a: hasło trzeba ustawić, jest jedno konto z pełnymi prawami i żadnego gościa. konto.py <arch> <katalog zrzutów>"""
import os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC
arch, o = sys.argv[1:3]; os.makedirs(o, exist_ok=True); w = 1 if arch == "arm64" else 5; p = PC(arch, ram=2048); H = "fury-haslo-1"
pyta = p.pytanie
try:
    p.konsola(60 * w); print("prośba o hasło po", p.czekaj(pyta, 60 * w)); time.sleep(w); p.zrzut(f"{o}/k1-haslo.png")
    p.pisz("krotkie\n"); time.sleep(1.5 * w); p.zrzut(f"{o}/k2-krotkie.png")
    p.pisz(H + "\n"); time.sleep(1.2 * w); p.pisz("inne-haslo-9\n"); time.sleep(1.5 * w); p.zrzut(f"{o}/k3-rozne.png"); print("pulpit przed ustawieniem hasła:", p.sh("pgrep -x xfdesktop || echo nie ma"))
    p.pisz(H + "\n"); time.sleep(1.2 * w); p.pisz(H + "\n"); print("pulpit po", p.pulpit(60 * w)); time.sleep(6 * w); p.zrzut(f"{o}/k4-pulpit.png")
    print("konta ludzi:", p.sh("awk -F: '$3>=1000 && $3<60000{print $1}' /etc/passwd"), "| hasło:", p.sh("passwd -S fury | cut -d' ' -f2"), "| root:", p.sh("passwd -S root | cut -d' ' -f2"), "| grupy:", p.sh("id -nG fury"))
    print("sudo bez hasła:", p.sh("runuser -u fury -- sudo -n id 2>&1 | tail -1")); print("sudo z hasłem:", p.sh(f"echo {H} | runuser -u fury -- sudo -S -p '' id 2>&1 | tail -1"))
    print("porty na sieć:", p.sh("ss -Htulnp | grep -vE '127\\.|\\[::1\\]' || echo brak")); print("padło:", p.sh("systemctl --failed --no-legend || true")); print(p.sh("free -m | sed -n 2p; systemd-analyze | head -1"))
    p.klik(22, 778); time.sleep(2 * w); p.zrzut(f"{o}/k5-menu.png")
finally: p.koniec()
