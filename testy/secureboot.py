"""Czy obraz na pecety rusza z włączonym Secure Boot (klucze Microsoftu, jak w sklepowym laptopie)."""
import os, shutil, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC, PROJ
o = sys.argv[1]; V = "/private/tmp/fury-sb-vars.fd"; shutil.copy(f"{PROJ}/.warsztat/ovmf/OVMF_VARS_4M.ms.fd", V)
p = PC("amd64", ram=2048, smp=4, wprost=False, bios=True, extra=["-machine", "smm=on", "-global", "driver=cfi.pflash01,property=secure,value=on",
    "-drive", f"if=pflash,format=raw,unit=0,readonly=on,file={PROJ}/.warsztat/ovmf/OVMF_CODE_4M.secboot.fd", "-drive", f"if=pflash,format=raw,unit=1,file={V}"])
try:
    print("pytanie o hasło po", p.czekaj(p.pytanie, 200)); time.sleep(3); p.pisz("fury-haslo-1\n"); time.sleep(8); p.pisz("fury-haslo-1\n")
    print("pulpit po", p.czekaj(p.widac_pulpit, 200)); time.sleep(20); p.menu("centrum", w=5); p.zrzut(f"{o}/sb-centrum.png")
finally: p.koniec(); os.remove(V)
