#!/usr/bin/env python3
"""Warsztat: mała maszyna wirtualna z Debianem, w której budujemy obraz systemu.

  vm.py start          uruchom (pierwszy raz pobiera Debiana, ok. 400 MB)
  vm.py exec 'polecenie'  wykonaj w środku, projekt jest widoczny jako /proj
  vm.py stop           wyłącz
"""
import hashlib, os, re, shlex, socket, subprocess, sys, time, urllib.request

PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(PROJ, ".warsztat")
ISO = "debian-13-nocloud-arm64.qcow2"
URL = "https://cloud.debian.org/images/cloud/trixie/latest"
# Ścieżka gniazda musi być krótka (limit 104 znaków na macOS), więc używamy względnej.
SOCK, PID = "vm.sock", "vm.pid"

def fetch():
    dst = os.path.join(W, ISO)
    if os.path.exists(dst): return
    print(f"Pobieram {ISO}...", flush=True)
    subprocess.run(["curl", "-sSL", "--fail", "-o", dst + ".part", f"{URL}/{ISO}"], check=True)
    sumy = urllib.request.urlopen(f"{URL}/SHA512SUMS").read().decode()
    h = hashlib.sha512()
    with open(dst + ".part", "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    if f"{h.hexdigest()}  {ISO}" not in sumy:
        os.remove(dst + ".part"); sys.exit("Zła suma kontrolna pobranego Debiana, przerywam.")
    os.rename(dst + ".part", dst)

def alive():
    try:
        os.kill(int(open(PID).read()), 0); return True
    except (OSError, ValueError): return False

def connect():
    s = socket.socket(socket.AF_UNIX); s.connect(SOCK); s.settimeout(1); return s

def wait_for(s, pat, limit, echo=None):
    buf, end = b"", time.time() + limit
    while time.time() < end:
        try: d = s.recv(65536)
        except socket.timeout: continue
        if not d: break
        buf += d
        if echo: echo(d)
        m = re.search(pat, buf)
        if m: return m, buf
    sys.stderr.write(buf[-3000:].decode("utf-8", "replace"))
    sys.exit(f"\nWarsztat nie odpowiedział w {limit} s (czekałem na {pat!r}).")

def start():
    if alive(): print("Warsztat już działa."); return
    fetch()
    if os.path.exists(SOCK): os.remove(SOCK)
    if not os.path.exists("root.qcow2"):
        subprocess.run(["qemu-img", "create", "-q", "-f", "qcow2", "-b", ISO, "-F", "qcow2", "root.qcow2", "12G"], check=True)
    disk = "dysk.qcow2"
    if not os.path.exists(disk):
        subprocess.run(["qemu-img", "create", "-q", "-f", "qcow2", disk, "40G"], check=True)
    fw = "/opt/homebrew/share/qemu/edk2-aarch64-code.fd"
    log = open("qemu.log", "w")
    subprocess.Popen(["qemu-system-aarch64", "-M", "virt", "-accel", "hvf", "-cpu", "host", "-smp", "6",
        "-m", "3072", "-bios", fw, "-display", "none", "-monitor", "none", "-pidfile", PID,
        "-serial", f"unix:{SOCK},server=on,wait=off",
        "-drive", "file=root.qcow2,format=qcow2,if=virtio,cache=unsafe",
        "-drive", f"file={disk},format=qcow2,if=virtio,cache=unsafe,discard=unmap",
        "-nic", "user,model=virtio-net-pci",
        # odpowiedzi na pytania pierwszego startu; hasło jest lokalne, maszyna nie jest widoczna z sieci
        *[x for k, v in (("firstboot.locale", "C.UTF-8"), ("firstboot.keymap", "us"), ("firstboot.timezone", "Europe/Warsaw"), ("passwd.plaintext-password.root", "warsztat"))
          for x in ("-smbios", f"type=11,value=io.systemd.credential:{k}={v}")],
        "-virtfs", f"local,path={PROJ},mount_tag=proj,security_model=none"],
        stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True)
    for _ in range(50):
        if os.path.exists(SOCK): break
        time.sleep(0.2)
    else: sys.exit("QEMU nie wystartowało:\n" + open("qemu.log").read())
    s = connect()
    wait_for(s, rb"login: ", 60)
    s.sendall(b"root\n"); wait_for(s, rb"Password: ", 20); s.sendall(b"warsztat\n"); wait_for(s, rb"# ", 20)
    s.sendall(b"exec sh\n"); time.sleep(1); s.sendall(b"stty -echo; PS1=; modprobe 9pnet_virtio; modprobe 9p; mkdir -p /proj; "
              b"mount -t 9p -o trans=virtio,version=9p2000.L,msize=262144 proj /proj; echo GOTOWE:$?:\n")
    m, _ = wait_for(s, rb"GOTOWE:(\d+):", 30)
    s.close()
    if m[1] != b"0": sys.exit("Nie udało się podłączyć folderu projektu.")
    print("Warsztat działa.")

def execute(cmd, limit=3600):
    if not alive(): start()
    with open("polecenie.sh", "w") as f: f.write(cmd + "\n")
    s = connect(); tag = f"{time.time_ns():x}"
    s.sendall(f"bash /proj/.warsztat/polecenie.sh </dev/null 2>&1; echo \"@@{tag}:\"$?@@\n".encode())
    tail = [b""]
    def echo(d):
        # wstrzymaj końcówkę, żeby nie wypisać znacznika
        tail[0] += d.replace(b"\r\n", b"\n")
        i = tail[0].rfind(b"\n") + 1
        out, tail[0] = tail[0][:i], tail[0][i:]
        out = re.sub(rb"@@" + tag.encode() + rb":\d+@@\n?", b"", out)
        sys.stdout.buffer.write(out); sys.stdout.flush()
    m, _ = wait_for(s, rb"@@" + tag.encode() + rb":(\d+)@@", limit, echo)
    s.close(); return int(m[1])

def stop():
    if not alive(): print("Warsztat nie działa."); return
    s = connect(); s.sendall(b"sync; poweroff\n"); s.close()
    for _ in range(60):
        if not alive(): print("Warsztat wyłączony."); return
        time.sleep(0.5)
    sys.exit("Warsztat nie chce się wyłączyć.")

if __name__ == "__main__":
    os.makedirs(W, exist_ok=True); os.chdir(W)
    a = sys.argv[1:]
    if a[:1] == ["start"]: start()
    elif a[:1] == ["exec"] and len(a) > 1: sys.exit(execute(" ".join(a[1:]) if len(a) > 2 else a[1]))
    elif a[:1] == ["stop"]: stop()
    else: sys.exit(__doc__)
