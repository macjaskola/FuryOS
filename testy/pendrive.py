"""System z pendrive'a: Centrum Furii, Brave, a na końcu wyrwanie pendrive'a. pendrive.py arm64|amd64 <katalog zrzutów>"""
import os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC
arch, o = sys.argv[1:3]; w = 1 if arch == "arm64" else 5; p = PC(arch, ram=2048, smp=4)
try:
    p.konsola(60 * w); p.pierwsze(limit=60 * w); print("pulpit po", p.pulpit(60 * w)); time.sleep(4 * w)
    p.klik(22, 778); time.sleep(1.5 * w); p.zrzut(f"{o}/p-menu.png"); p.klawisz("esc"); time.sleep(w); p.menu("centrum", w=w); p.zrzut(f"{o}/p-centrum.png"); p.klawisz("alt", "f4"); time.sleep(w)
    p.klik(70, 778); time.sleep(9 * w); p.klawisz("ctrl", "l"); p.pisz("example.com\n"); time.sleep(7 * w); p.zrzut(f"{o}/p-brave.png"); print(p.sh("free -m | sed -n 2p; aa-status 2>/dev/null | grep -i brave | head -3"))
    t = time.time(); p.qmp("device_del", id="pendrive")
    while p.zyje() and time.time() - t < 15: time.sleep(.05)
    print("WYRWANIE PENDRIVE'A:", f"komputer zgasł po {time.time() - t:.1f} s" if not p.zyje() else "KOMPUTER DALEJ DZIAŁA!")
finally: p.koniec()
