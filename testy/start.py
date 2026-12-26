"""Start tak jak u ludzi: przez menu GRUB, a w trakcie pytania o hasło zmienia się rozmiar ekranu. start.py arm64 <katalog zrzutów> [en]
534x400 to początkowy rozmiar okienka na Macu. Rozmiar zmieniamy przez VNC, tak jak robi to okienko QEMU przeciągane myszą."""
import os, socket, struct, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC
arch, o = sys.argv[1:3]; p = PC(arch, ram=1500, wprost=False, vnc=True)
def rozmiar(w, h):
    s = socket.socket(socket.AF_UNIX); s.connect(f"{p.t}/v"); s.settimeout(3); r = lambda n: b"".join(iter(lambda: s.recv(1), b"").__next__() for _ in range(n))
    r(12); s.sendall(b"RFB 003.008\n"); n = r(1)[0]; r(n); s.sendall(b"\1"); r(4); s.sendall(b"\1"); d = r(24); r(struct.unpack(">I", d[20:])[0])
    s.sendall(struct.pack(">BxHii", 2, 2, 0, -308)); s.sendall(struct.pack(">BBHHHH", 3, 0, 0, 0, 64, 64)); time.sleep(.7)
    s.sendall(struct.pack(">BxHHBxIHHHHI", 251, w, h, 1, 0, 0, 0, w, h, 0)); time.sleep(1.5); return s
try:
    if "en" in sys.argv: p.czekaj(lambda: p.piksel(5, 5) == (16, 18, 23), 25); time.sleep(.5); p.zrzut(f"{o}/st-menu.png"); p.klawisz("down"); time.sleep(.5); p.zrzut(f"{o}/st-menu2.png"); p.klawisz("ret")
    time.sleep(18); p.zrzut(f"{o}/st-1.png"); k = []
    for i, (w, h) in enumerate(((2400, 1500), (1024, 768), (800, 600), (534, 400), (1680, 1050)), 2): k.append(rozmiar(w, h)); time.sleep(2.5); p.zrzut(f"{o}/st-{i}.png")
finally: p.koniec()
