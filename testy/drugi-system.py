"""Zainstalowany system obok (udawanego) Windowsa i z francuską klawiaturą: czy GRUB pokazuje wybór i czy hasło do dysku da się wpisać. Najpierw instaluj.py arm64. drugi-system.py <katalog zrzutów>"""
import os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC, PROJ
o = sys.argv[1]; d = f"{PROJ}/.warsztat/dysk-arm64.qcow2"; S = "smoczy ogien 2026"; p = PC("arm64", ram=2048, smp=4, dysk=d)
def azerty(t):
    """Te klawisze nacisnąłby człowiek z francuską klawiaturą, żeby wpisać tekst."""
    for c in t: p.klawisz(*({"m": ["semicolon"], "z": ["w"], "a": ["q"], " ": ["spc"], "\n": ["ret"]}.get(c) or (["shift", c] if c.isdigit() else [c])))
try:
    # z systemu na pendrive'ie zaglądamy na dysk: dokładamy pliki Windowsa i zmieniamy klawiaturę
    p.konsola(60); print("dysk:", p.sh(f"D=$(blkid -t TYPE=crypto_LUKS -o device | head -1); K=luks-$(blkid -s UUID -o value $D); printf '{S}' | cryptsetup open --key-file - $D $K && mount /dev/mapper/$K /mnt && for m in dev dev/pts proc sys run; do mount --bind /$m /mnt/$m; done; chroot /mnt mount -a 2>/dev/null; chroot /mnt mount -a; ls /mnt/boot/efi/EFI | tr '\\n' ' '", 60))
    menu = lambda: p.sh("chroot /mnt update-grub >/dev/null 2>&1; grep -E '^ *set timeout=|timeout_style=|^menuentry' /mnt/boot/grub/grub.cfg | cut -c1-60 | sort -u", 60)
    print("sam FuryOS:", menu()); p.sh("mkdir -p /mnt/boot/efi/EFI/Microsoft/Boot; cp /mnt/boot/efi/EFI/debian/grubaa64.efi /mnt/boot/efi/EFI/Microsoft/Boot/bootmgfw.efi; printf 'BCD' > /mnt/boot/efi/EFI/Microsoft/Boot/BCD"); print("obok Windows:", menu())
    print("klawiatura:", p.sh("sed -i 's/^XKBLAYOUT=.*/XKBLAYOUT=\"fr\"/' /mnt/etc/default/keyboard; chroot /mnt update-initramfs -u -k all 2>&1 | tail -1; umount -R /mnt; cryptsetup close $K; sync; echo ok", 90)); p.qmp("system_powerdown"); time.sleep(3); p.koniec()
    p = PC("arm64", ram=1536, dysk=d, plyta=False); time.sleep(7); p.zrzut(f"{o}/ds-1-menu.png"); print("pytanie o hasło po", p.czekaj(p.pytanie, 60)); time.sleep(1); azerty(S); p.zrzut(f"{o}/ds-2-haslo.png"); p.klawisz("ret"); print("hasło z francuskiej klawiatury:", "przyjęte" if p.czekaj(p.widac_logowanie, 40) else "ODRZUCONE"); p.zrzut(f"{o}/ds-3-po.png")
finally: p.koniec()
