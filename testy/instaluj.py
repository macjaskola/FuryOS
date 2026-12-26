"""Instalacja na pustym dysku, klikana jak przez człowieka. instaluj.py arm64|amd64 <katalog zrzutów> [bios] [en]"""
import os, subprocess, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC, PROJ
arch, o = sys.argv[1:3]; bios = "bios" in sys.argv; os.makedirs(o, exist_ok=True); w = 1 if arch == "arm64" else 8
d = f"{PROJ}/.warsztat/dysk-{arch}{'-bios' if bios else ''}.qcow2"
for f in (d, d + ".nvram"): os.path.exists(f) and os.remove(f)
subprocess.run(["qemu-img", "create", "-q", "-f", "qcow2", d, "40G"], check=True)
EN = "en" in sys.argv; p = PC(arch, ram=2048, smp=4, dysk=d, bios=bios, dod="fury.lang=en" if EN else ""); n = [0]
def z(s): n[0] += 1; p.zrzut(f"{o}/i{n[0]}-{s}.png")
def dalej(): p.klawisz("alt", "n" if EN else "d"); time.sleep(1.3 * w)
try:
    p.konsola(60 * w); p.pierwsze(limit=60 * w); print("pulpit po", p.pulpit(60 * w)); time.sleep(5 * w); p.klik(65, 537 if "brave" in p.sh("ls /home/fury/Pulpit /home/fury/Desktop 2>/dev/null") else 415, 2); time.sleep(2.5 * w); z("zgoda"); p.pisz("fury-haslo-1\n"); time.sleep(6 * w); z("powitanie"); print("ekran nie zgaśnie:", p.sh("systemd-inhibit --list --no-legend | grep -c FuryOS"), "|", p.x("xset q | grep -iE 'timeout|DPMS is'").replace("\n", " "), "|", p.sh("pgrep -fc -- 'screensaver-command --inhibit'"))
    dalej(); z("miejsce"); dalej(); z("klawiatura"); dalej(); time.sleep(2 * w); z("dysk")
    p.klik(316, 175); time.sleep(1.5 * w); z("wyczysc")
    if "podglad" in sys.argv: raise SystemExit
    y = 483 if bios else 513; p.klik(560, y); p.pisz("smoczy ogien 2026"); p.klik(784, y); p.pisz("smoczy ogien 2026"); time.sleep(.6 * w); z("szyfrowanie"); dalej(); time.sleep(w); z("konto")
    p.klik(520, 178); p.pisz("Jan Kowalski"); time.sleep(.5 * w)
    for h in ("\t\t\t", "fury-haslo-1\t", "fury-haslo-1"): p.pisz(h)
    time.sleep(w); z("konto2"); dalej(); time.sleep(w); z("podsumowanie")
    if "konto" in sys.argv: raise SystemExit
    p.klik(1014, 692); time.sleep(2 * w); z("na-pewno"); p.klawisz("ret"); t = time.time(); time.sleep(12 * w); z("kopiowanie")
    while time.time() - t < 170 * w and p.zyje():
        l = p.sh("tail -n 400 /home/fury/.cache/calamares/session.log /root/.cache/calamares/session.log 2>/dev/null | grep -E 'ERROR|Installation failed|Starting job|[Ff]inished' | tail -3")
        if "failed" in l or p.sh("mount | grep -c /tmp/calamares-root") == "0" and time.time() - t > 30 * w: break
        time.sleep(3)
    time.sleep(3 * w); z("koniec"); print(f"instalacja trwała {time.time() - t:.0f} s"); print(l)
    L = "/home/fury/.cache/calamares/session.log /root/.cache/calamares/session.log"; l = p.sh(f"tail -n 400 {L} 2>/dev/null | grep -E 'ERROR|Installation failed|Starting job|[Ff]inished' | tail -3")
    if not any(x in l for x in ("Odmontowywanie", "umount", "Unmount")): print(p.sh(f"echo == dziennik; tail -n 40 {L} 2>/dev/null | cut -c1-220; echo == pamięć; free -m; df -h / | tail -1; echo == jądro; dmesg | grep -iE 'oom|killed|error|suspend|hung' | tail -12; echo == instalator; pgrep -af calamares; loginctl list-sessions --no-legend; journalctl -b --no-pager | grep -iE 'suspend|sleep|calamares|screensaver' | tail -15"))
    if "failed" in l or "ERROR" in l: print(p.sh("grep -hE -B2 -A14 'ERROR|failed' /home/fury/.cache/calamares/session.log /root/.cache/calamares/session.log | tail -45"))
    p.sh("sync")
    if not any(x in l for x in ("Odmontowywanie", "umount", "Unmount")): print("INSTALACJA NIE DOSZŁA DO KOŃCA"); sys.exit(1)
finally: p.koniec()
