"""Udawany komputer do testów: klika, pisze, robi zrzuty i daje konsolę administratora (tylko na czas testu, przez opcję jądra)."""
import json, os, re, shutil, socket, subprocess, tempfile, time
PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); Q = "/opt/homebrew/share/qemu"
class PC:
    def __init__(s, arch="arm64", ram=1536, smp=2, dysk=None, plyta=True, wprost=True, bios=False, cpu=None, dod="", extra=(), vnc=False):
        s.t = tempfile.mkdtemp(prefix="pc", dir="/private/tmp"); s.arch = arch; arm = arch == "arm64"; K = f"{PROJ}/.warsztat/jadro-{arch}"
        a = (["qemu-system-aarch64", "-M", "virt", "-accel", "hvf", "-cpu", "host", "-device", "virtio-gpu-pci,xres=1280,yres=800"] if arm else
             ["qemu-system-x86_64", "-M", "q35", "-accel", "tcg,thread=multi,tb-size=512", "-cpu", cpu or "core2duo", "-device", "VGA,xres=1280,yres=800"])
        a += ["-m", str(ram), "-smp", str(smp), "-display", f"vnc=unix:{s.t}/v" if vnc else "none", "-serial", f"unix:{s.t}/s,server=on,wait=off", "-qmp", f"unix:{s.t}/q,server=on,wait=off",
              "-device", "qemu-xhci,id=u", "-device", "usb-kbd,bus=u.0", "-device", "usb-tablet,bus=u.0", "-nic", f"user,model={'virtio-net-pci' if arm else 'e1000e'}"]
        if not bios:
            kod, zm = (f"{Q}/edk2-aarch64-code.fd", f"{Q}/edk2-aarch64-vars.fd") if arm else (f"{Q}/edk2-x86_64-code.fd", f"{Q}/edk2-i386-vars.fd")
            s.nv = f"{dysk}.nvram" if dysk else f"{s.t}/nv"
            if not os.path.exists(s.nv):
                if os.path.exists(zm): shutil.copy(zm, s.nv)
                else: open(s.nv, "wb").truncate(540672)  # x86: pusta pamięć ustawień 528 KB
            a += ["-drive", f"if=pflash,format=raw,unit=0,readonly=on,file={kod}", "-drive", f"if=pflash,format=raw,unit=1,file={s.nv}"]
        if plyta: a += ["-drive", f"file={os.environ.get('OBRAZ') or PROJ + '/wynik/FuryOS-' + arch + '.iso'},format=raw,if=none,id=p,readonly=on", "-device", "usb-storage,id=pendrive,bus=u.0,drive=p,removable=on,bootindex=1"]
        if dysk: a += ["-drive", f"file={dysk},format=qcow2,if=none,id=d,cache=unsafe", "-device", "virtio-blk-pci,drive=d,bootindex=2"]
        if wprost and plyta: a += ["-kernel", f"{K}/vmlinuz", "-initrd", f"{K}/initrd.img", "-append", f"boot=live noeject quiet splash loglevel=3 plymouth.ignore-serial-consoles systemd.show_status=0 systemd.getty_auto=0 systemd.debug_shell={'ttyAMA0' if arm else 'ttyS0'} {dod}"]
        s.log = open(f"{s.t}/qemu.log", "w"); s.start = time.time(); s.p = subprocess.Popen(a + list(extra), stdout=s.log, stderr=s.log, stdin=subprocess.DEVNULL)
        def pol(n):
            for _ in range(100):
                try: c = socket.socket(socket.AF_UNIX); c.connect(f"{s.t}/{n}"); return c
                except OSError: time.sleep(.1)
            raise SystemExit(open(f"{s.t}/qemu.log").read())
        s.q = pol("q"); s.qf = s.q.makefile("rw"); s.qf.readline(); s.qmp("qmp_capabilities"); s.s = pol("s"); s.s.settimeout(.5)
    def qmp(s, c, **a):
        s.qf.write(json.dumps({"execute": c, **({"arguments": a} if a else {})}) + "\n"); s.qf.flush()
        while True:
            r = json.loads(s.qf.readline() or '{"error":"koniec"}')
            if "return" in r or "error" in r: return r
    def zyje(s): return s.p.poll() is None
    def czytaj(s, pat, limit):
        b = b""; k = time.time() + limit
        while time.time() < k:
            try: b += s.s.recv(65536)
            except socket.timeout: pass
            except OSError: break
            m = re.search(pat, b)
            if m: return m, b
        return None, b
    def konsola(s, limit=60):
        k = time.time() + limit
        while time.time() < k:
            s.s.sendall(b"\n"); m, b = s.czytaj(rb"# $", 2)
            if m: s.s.sendall(b"exec sh\n"); time.sleep(.3); s.s.sendall(b"stty -echo cols 200; export TERM=dumb PAGER=cat LC_ALL=C.UTF-8; PS1=\n"); time.sleep(.3); s.czytaj(rb"$^", .5)
            if s.sh("echo zyje", 2) == "zyje": return time.time() - s.start
        raise SystemExit("Brak konsoli: " + b[-800:].decode("utf-8", "replace"))
    def sh(s, cmd, limit=30):
        z = f"{time.time_ns():x}"; s.s.sendall(f'{cmd}\necho "@{z}"":$?@"\n'.encode()); m, b = s.czytaj(rb"@" + z.encode() + rb":(\d+)@", limit)
        o = re.sub(rb"\x1b\[[0-9;?]*[a-zA-Z]|\x1b\][^\x07\x1b]*(\x07|\x1b\\)", b"", b).decode("utf-8", "replace").replace("\r", ""); return re.sub(r"@" + z + r":\d+@\n?", "", o).strip() if m else o + " [BRAK ODPOWIEDZI]"
    def x(s, cmd, kto="fury", limit=30): return s.sh(f"runuser -u {kto} -- env DISPLAY=:0 XAUTHORITY=/home/{kto}/.Xauthority DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/$(id -u {kto})/bus XDG_RUNTIME_DIR=/run/user/$(id -u {kto}) LANG=pl_PL.UTF-8 {cmd}", limit)
    def tapeta(s): return s.piksel(300, 286)[0] > 60 and s.piksel(300, 100)[2] > s.piksel(300, 100)[0]
    def widac_pulpit(s): return s.tapeta() and s.piksel(640, 790) == (16, 18, 23)
    def widac_logowanie(s): return s.tapeta() and s.piksel(640, 790) != (16, 18, 23)
    def menu(s, t, po=3, w=1): s.klawisz("meta_l"); time.sleep(w); s.pisz(t); time.sleep(1.2 * w); s.klawisz("ret"); time.sleep(po * w)
    def pytanie(s): return s.piksel(640, 340) == (11, 12, 15) and s.piksel(530, 593)[0] < 25 and s.piksel(750, 593)[0] < 25  # jest smok, nie ma paska postępu
    def pierwsze(s, haslo="fury-haslo-1", limit=60):
        """Ustawia hasło na ekranie po starcie z pendrive'a."""
        for _ in range(2): s.czekaj(s.pytanie, limit); time.sleep(.8); s.pisz(haslo + "\n"); time.sleep(.8)
    def pulpit(s, limit=60):
        k = time.time() + limit
        while time.time() < k:
            if s.sh("pgrep -x xfdesktop >/dev/null && pgrep -f libtasklist >/dev/null || pgrep -x xfdesktop >/dev/null && pgrep -x xfce4-panel >/dev/null; echo $?")[-1:] == "0": return time.time() - s.start
            time.sleep(.5)
        return None
    def zrzut(s, f): s.qmp("screendump", filename=f"{s.t}/z.png", format="png"); shutil.move(f"{s.t}/z.png", f)
    def piksel(s, x, y):
        s.qmp("screendump", filename=f"{s.t}/z.ppm"); d = open(f"{s.t}/z.ppm", "rb").read(); _, wh, _, r = d.split(b"\n", 3); W = int(wh.split()[0]); i = (y * W + x) * 3; return tuple(r[i:i+3]) if W > x and len(r) >= i + 3 else (0, 0, 0)
    def czekaj(s, warunek, limit=60):
        k = time.time() + limit
        while time.time() < k:
            if warunek(): return time.time() - s.start
            time.sleep(.4)
        return None
    def pyta_o_dysk(s): return s.pytanie()
    def mysz(s, x, y, ek=(1280, 800)): s.qmp("input-send-event", events=[{"type": "abs", "data": {"axis": o, "value": int(v * 32767 / m)}} for o, v, m in (("x", x, ek[0]), ("y", y, ek[1]))])
    def klik(s, x, y, ile=1, b="left"):
        s.mysz(x, y); time.sleep(.15)
        for _ in range(ile):
            for d in (True, False): s.qmp("input-send-event", events=[{"type": "btn", "data": {"button": b, "down": d}}]); time.sleep(.05)
    def klawisz(s, *k): s.qmp("send-key", keys=[{"type": "qcode", "data": i} for i in k]); time.sleep(.05)
    def pisz(s, t):
        M = {'"': ["shift", "apostrophe"], ";": ["semicolon"], ":": ["shift", "semicolon"], " ": ["spc"], "-": ["minus"], ".": ["dot"], "/": ["slash"], "\n": ["ret"], "\t": ["tab"]}
        for c in t: s.klawisz(*(M.get(c) or (["shift", c.lower()] if c.isupper() else [c])))
    def koniec(s):
        if s.zyje(): s.p.kill()
        s.p.wait(); shutil.rmtree(s.t, ignore_errors=True)
