#!/usr/bin/env python3
"""Rysuje całą szatę graficzną FuryOS do podanego katalogu (układ jak w systemie: usr/share/...)."""
import base64, math, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
CEL = sys.argv[1]; TU = os.path.dirname(os.path.abspath(__file__))
# grafit z domieszką chłodu i jeden akcent: żar z oczu smoka
DNO, TLO, POW, LINIA, RAMKA, TEKST, CICHY, ZAR, BLASK = "#101217", "#16181D", "#1D2026", "#2B3039", "#3B424E", "#E8EAEE", "#9BA3B0", "#FF6A3D", "#FFB86B"
zad = []
def zapisz(nazwa, svg, w=None, h=None, tylko_svg=False):
    f = f"{CEL}/{nazwa}"; os.makedirs(os.path.dirname(f), exist_ok=True)
    if tylko_svg: open(f, "w").write(svg); return
    zad.append(lambda: subprocess.run(["rsvg-convert", "-o", f] + (["-w", str(w)] if w else []) + (["-h", str(h)] if h else []), input=svg.encode(), check=True))
def S(w, h, tresc, vb=None): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}">{tresc}</svg>'

# --- znak: jeden plik logo.svg, z niego powstaje wszystko
ZRODLO = open(f"{TU}/logo.svg").read(); D = dict(re.findall(r'<path id="(\w+)"[^>]*? d="([^"]+)"', ZRODLO))
def znak(x, y, r, luska="#5A6374", obrys="#C9CFDA", grub=420):
    """Smok; obrys jest potrzebny na ciemnym tle. Własne logo.svg bez naszych warstw wstawiane jest bez zmian."""
    if "sylwetka" not in D: return f'<svg x="{x}" y="{y}" width="{r}" height="{r}" viewBox="0 0 2000 2000">{re.sub(r"^.*?<svg[^>]*>|</svg>.*$", "", ZRODLO, flags=re.S)}</svg>'
    kol = {"sylwetka": "#0B0C0F", "luska": luska, "zar": "#FF5A26", "blask": BLASK}
    o = f'<path d="{D["sylwetka"]}" fill="{obrys}" stroke="{obrys}" stroke-width="{grub}" stroke-linejoin="round"/>' if obrys else ""
    return f'<svg x="{x}" y="{y}" width="{r}" height="{r}" viewBox="-40 -40 2080 2080"><g transform="translate(0,2000) scale(.1,-.1)">{o}' + "".join(f'<path fill="{kol[k]}" d="{D[k]}"/>' for k in D) + '</g></svg>'
def maly(x, y, r): return znak(x, y, r, "#A3ADBD", None)   # do 32 px: bez obrysu, z jaśniejszymi skrzydłami
F = 'font-family="Inter"'
def napis(x, y, r, kolor=TEKST, kotwica="start"): return f'<text x="{x}" y="{y}" text-anchor="{kotwica}" {F} font-size="{r}" letter-spacing="{-r*.03:.2f}" fill="{kolor}"><tspan font-weight="700">Fury</tspan><tspan font-weight="300" fill="{ZAR}">OS</tspan></text>'

for r in (16, 22, 24, 32, 48, 64, 128, 256): zapisz(f"usr/share/icons/hicolor/{r}x{r}/apps/fury.png", S(100, 100, maly(0, 0, 100) if r <= 32 else znak(0, 0, 100)), r, r)
# przycisk menu: samo spojrzenie, czyli oczy i pęknięcie na czole świecące na ciemnym pasku
def oczy(luska="#8791A1"): return f'<g transform="translate(0,2000) scale(.1,-.1)"><path fill="{luska}" d="{D["luska"]}"/><path fill="#FF5A26" d="{D["zar"]}"/><path fill="{BLASK}" d="{D["blask"]}"/></g>' if "luska" in D else maly(0, 0, 2000)
for r in (24, 32, 48): zapisz(f"usr/share/icons/hicolor/{r}x{r}/apps/fury-start.png", S(r, r, oczy(), "400 330 1200 1200"), r, r)
zapisz("usr/share/icons/Fury/scalable/apps/org.xfce.panel.showdesktop.svg", S(24, 24, f'<path d="M4.5 5.5h15v10h-15zM9 19h6" fill="none" stroke="{TEKST}" stroke-width="1.4"/>'), tylko_svg=True)
zapisz("etc/skel/.face", S(100, 100, f'<rect width="100" height="100" fill="{POW}"/>{znak(12, 13, 76)}'), 96, 96)   # zdjęcie konta w menu i na ekranie logowania
zapisz("usr/share/fury/logo.svg", S(2000, 2000, znak(0, 0, 2000)), tylko_svg=True); zapisz("usr/share/fury/logo.png", S(512, 512, znak(0, 0, 512)))
subprocess.run(["cp", f"{TU}/logo.svg", f"{CEL}/usr/share/fury/logo-czarne.svg"], check=True)

# --- ikony kategorii narzędzi: ciemny kafelek i kreska w kolorze żaru
KRES = {
    "nauka": '<circle cx="24" cy="24" r="11"/><circle cx="24" cy="24" r="4"/><path d="M24 8v7M24 33v7M8 24h7M33 24h7"/>',
    "siec": '<circle cx="24" cy="24" r="14"/><circle cx="24" cy="24" r="7"/><path d="M24 24L34 14"/>',
    "www": '<circle cx="24" cy="24" r="14"/><path d="M10 24h28M24 10c5 4 7 9 7 14s-2 10-7 14c-5-4-7-9-7-14s2-10 7-14z"/>',
    "podsluch": '<path d="M9 24h4l3-9 5 19 5-24 5 19 3-5h5"/>',
    "wifi": '<path d="M9 20c9-8 21-8 30 0M14 26c6-5 14-5 20 0M19 32c3-3 7-3 10 0"/><circle cx="24" cy="37" r="1.2"/>',
    "hasla": '<circle cx="17" cy="30" r="7"/><path d="M22 25L36 11M31 16l5 5M27 20l3 3"/>',
    "kod": '<path d="M17 15l-9 9 9 9M31 15l9 9-9 9M27 11l-6 26"/>',
    "slady": '<circle cx="21" cy="21" r="11"/><path d="M29 29l10 10M16 21h10M21 16v10"/>',
    "obrona": '<path d="M24 9l13 5v9c0 8-5 14-13 17-8-3-13-9-13-17v-9z"/><path d="M18 24l5 5 8-9"/>'}
kafel = f'<rect x="1.5" y="1.5" width="45" height="45" rx="9" fill="{POW}" stroke="{RAMKA}"/>'
for k, d in KRES.items(): zapisz(f"usr/share/icons/hicolor/scalable/apps/fury-kat-{k}.svg", S(48, 48, f'{kafel}<g fill="none" stroke="{ZAR}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{d}</g>'), tylko_svg=True)
zapisz("usr/share/icons/hicolor/scalable/apps/fury-poligon.svg", S(48, 48, f'<rect x="1.5" y="1.5" width="45" height="45" rx="9" fill="{ZAR}"/><g fill="none" stroke="#14161B" stroke-width="3" stroke-linecap="round">{KRES["nauka"]}</g>'), tylko_svg=True)
# Centrum Furii: tarcza bez koloru stanu, bo zielona na pasku sugerowałaby, że wszystko gra
zapisz("usr/share/icons/hicolor/scalable/apps/fury-centrum.svg", S(48, 48, f'{kafel}<g fill="none" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path stroke="{TEKST}" d="M24 9l13 5v9c0 8-5 14-13 17-8-3-13-9-13-17v-9z"/><path stroke="{ZAR}" d="M25.500 15.500l-3.500 8 4.500 3-3 7.500"/></g>'), tylko_svg=True)
zapisz("usr/share/icons/hicolor/scalable/apps/fury-pentest.svg", S(48, 48, f'{kafel}<g fill="none" stroke="{BLASK}" stroke-width="2.6" stroke-linejoin="round"><path d="M24 9l14 7v16l-14 7-14-7V16z M10 16l14 7 14-7M24 23v16"/></g>'), tylko_svg=True)

# „Zainstaluj Brave”: nasz globus ze strzałką, bo logo Brave należy do jego autorów
zapisz("usr/share/icons/hicolor/scalable/apps/fury-brave.svg", S(48, 48, f'{kafel}<g fill="none" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path stroke="{TEKST}" d="M35.500 19A13 13 0 1 0 22 34.900M9.500 22h16M22 9c-4.500 4-6 8.500-6 13s1.500 9 6 12.900M22 9c3 2.700 4.700 5.500 5.500 8.500"/><path stroke="{ZAR}" d="M33 24v14M27 32.500l6 6 6-6"/></g>'), tylko_svg=True)

# --- ramki okien (xfwm4): płaska belka, cienka żarowa kreska nad aktywnym oknem
T = "usr/share/themes/Fury/xfwm4"
for st, tlo, linia, gora in (("active", DNO, RAMKA, ZAR), ("inactive", TLO, LINIA, LINIA)):
    g = f'<rect width="60" height="{2 if st == "active" else 1}" fill="{gora}"/>'
    for i in range(1, 6): zapisz(f"{T}/title-{i}-{st}.png", S(8, 34, f'<rect width="8" height="34" fill="{tlo}"/>{g}'))
    zapisz(f"{T}/top-left-{st}.png", S(3, 34, f'<rect width="3" height="34" fill="{tlo}"/><rect width="1" height="34" fill="{linia}"/>{g}')); zapisz(f"{T}/top-right-{st}.png", S(3, 34, f'<rect width="3" height="34" fill="{tlo}"/><rect x="2" width="1" height="34" fill="{linia}"/>{g}'))
    zapisz(f"{T}/left-{st}.png", S(3, 8, f'<rect width="3" height="8" fill="{TLO}"/><rect width="1" height="8" fill="{linia}"/>')); zapisz(f"{T}/right-{st}.png", S(3, 8, f'<rect width="3" height="8" fill="{TLO}"/><rect x="2" width="1" height="8" fill="{linia}"/>'))
    zapisz(f"{T}/bottom-{st}.png", S(8, 3, f'<rect width="8" height="3" fill="{TLO}"/><rect y="2" width="8" height="1" fill="{linia}"/>'))
    for n, x in (("left", 0), ("right", 2)): zapisz(f"{T}/bottom-{n}-{st}.png", S(3, 3, f'<rect width="3" height="3" fill="{TLO}"/><rect x="{x}" width="1" height="3" fill="{linia}"/><rect y="2" width="3" height="1" fill="{linia}"/>'))
ZN = {"close": '<path d="M17.5 13.5l9 9M26.5 13.5l-9 9"/>', "maximize": '<path d="M17.5 13.5h9v9h-9z"/>', "maximize-toggled": '<path d="M19.5 13.5h7v7M17.5 15.5h7v7h-7z"/>', "hide": '<path d="M17.5 18.5h9"/>', "shade": '<path d="M17.5 20.5l4.5-4.5 4.5 4.5"/>', "stick": '<circle cx="22" cy="18" r="3"/>'}
for n, z in ZN.items():
    for st in ("active", "inactive", "prelight", "pressed"):
        tlo = {"active": DNO, "inactive": TLO, "prelight": "#E5432D" if n == "close" else "#2A2F38", "pressed": "#B8301D" if n == "close" else "#383F4B"}[st]
        gora = "" if st in ("prelight", "pressed") else f'<rect width="44" height="{2 if st == "active" else 1}" fill="{ZAR if st == "active" else LINIA}"/>'
        zapisz(f"{T}/{n}-{st}.png", S(44, 34, f'<rect width="44" height="34" fill="{tlo}"/>{gora}<g fill="none" stroke="{"#6F7785" if st == "inactive" else TEKST}" stroke-width="1.2">{z}</g>'))

# --- ekran startowy (plymouth), menu GRUB i instalator
PL = "usr/share/plymouth/themes/fury"
zapisz(f"{PL}/logo.png", S(420, 330, znak(95, 0, 230) + napis(210, 312, 58, kotwica="middle")))
zapisz(f"{PL}/rynna.png", S(240, 3, f'<rect width="240" height="3" rx="1.5" fill="{LINIA}"/>')); zapisz(f"{PL}/klocki.png", S(80, 3, f'<rect width="80" height="3" rx="1.5" fill="{ZAR}"/>'))
zapisz("boot/grub-fury/tlo.png", S(1024, 768, f'<rect width="1024" height="768" fill="{DNO}"/>{znak(412, 90, 200)}{napis(512, 372, 56, kotwica="middle")}'))
for n, w in (("c", 8), ("w", 3), ("e", 3)): zapisz(f"boot/grub-fury/wybor_{n}.png", S(w, 38, f'<rect width="{w}" height="38" fill="{ZAR if n == "w" else "#262A32"}"/>'))
B = "etc/calamares/branding/fury"
zapisz(f"{B}/logo.png", S(200, 200, znak(10, 10, 180)), 160, 160); zapisz(f"{B}/ikona.png", S(100, 100, znak(0, 0, 100)), 64, 64); zapisz(f"{B}/powitanie.png", S(560, 300, znak(180, 0, 200) + napis(280, 280, 60, kotwica="middle")))
SL = {"": (("Szyfrowanie chroni Twoje pliki", ("Bez hasła nikt nie odczyta zaszyfrowanego dysku, nawet po wyjęciu go z komputera.", "Zapisz to hasło w bezpiecznym miejscu, bo nie da się go odzyskać.")),
          ("70 narzędzi do nauki", ("Każde ma opis po polsku i gotowy przykład. W menu są ułożone tematami.", "Zacznij od Poligonu, czyli dziurawego sklepu, który możesz legalnie atakować.")),
          ("Aktualizacje instalują się same", ("System codziennie pobiera poprawki bezpieczeństwa z Debiana.", "Zabezpieczenia sprawdzisz i zmienisz w Centrum Furii."))),
      "-en": (("Encryption protects your files", ("Nobody can read an encrypted disk without its password, even if they take it out.", "Write the password down somewhere safe: it can't be recovered.")),
          ("70 tools for learning", ("Each one has a description and a ready example. The menu sorts them by topic.", "Start with the Training Ground, an online shop full of security holes that you can legally attack.")),
          ("Updates install themselves", ("The system downloads Debian's security fixes every day.", "Check and change your protection in Fury Center.")))}
for j, sl in SL.items():
    for i, (t, op) in enumerate(sl): zapisz(f"{B}/slajd{i+1}{j}.png", S(840, 490, f'<rect width="840" height="490" fill="{TLO}"/>{znak(335, 60, 170)}<text x="420" y="300" text-anchor="middle" {F} font-weight="700" font-size="28" letter-spacing="-.5" fill="{TEKST}">{t}</text>' + "".join(f'<text x="420" y="{342+k*26}" text-anchor="middle" {F} font-size="16" fill="{CICHY}">{l}</text>' for k, l in enumerate(op))))

# --- tapety: 1 to obraz z Canvy, reszta rysowana tutaj ze znaku i kolorów systemu
TP = f"{CEL}/usr/share/backgrounds/fury"; os.makedirs(TP, exist_ok=True)
def na_jpg(svg, f): subprocess.run(["convert", "png:-", "-attenuate", "0.12", "+noise", "Gaussian", "-quality", "92", f], input=subprocess.run(["rsvg-convert"], input=svg.encode(), check=True, capture_output=True).stdout, check=True)   # odrobina ziarna, żeby przejścia nie miały pasków
def grzbiet(y, a, f, kolor):
    """Pasmo chmur: gładka krzywa przez całą szerokość."""
    p = [(x, y + a * math.sin(x / 2560 * 6.283 * f + y) + a * .45 * math.sin(x / 2560 * 6.283 * f * 2.7 + y * 2)) for x in range(-40, 2641, 40)]
    return f'<path fill="{kolor}" d="M-40 1440 L' + " ".join(f"{x} {v:.1f}" for x, v in p) + ' L2600 1440z"/>'
noc = f'<defs><linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#090B10"/><stop offset=".55" stop-color="#1A2030"/><stop offset=".7" stop-color="#5A3430"/><stop offset=".76" stop-color="{ZAR}"/></linearGradient><radialGradient id="z" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#3A2620"/><stop offset="1" stop-color="{DNO}" stop-opacity="0"/></radialGradient><radialGradient id="p" cx=".5" cy=".45" r=".75"><stop offset="0" stop-color="#20242C"/><stop offset="1" stop-color="#0C0E12"/></radialGradient></defs>'
TAP = {2: f'{noc}<rect width="2560" height="1440" fill="{DNO}"/><ellipse cx="1280" cy="700" rx="1150" ry="640" fill="url(#z)"/><svg x="780" y="190" width="1000" height="1000" viewBox="0 0 2000 2000">{oczy("#1C1F26")}</svg>',
       3: f'{noc}<rect width="2560" height="1440" fill="url(#p)"/>{znak(1060, 390, 440)}{napis(1280, 1010, 104, kotwica="middle")}',
       4: f'{noc}<rect width="2560" height="1440" fill="url(#n)"/>' + "".join(grzbiet(*g) for g in ((1010, 26, 1.3, "#4A2D2E"), (1075, 34, 1.9, "#2C222B"), (1160, 30, 2.4, "#1B1A23"), (1265, 36, 1.6, "#101217")))}
zad.append(lambda: subprocess.run(["convert", f"{TU}/tapeta-canva.jpg", "-strip", "-resize", "2560x1440^", "-gravity", "center", "-extent", "2560x1440", "-quality", "90", f"{TP}/fury-1.jpg"], check=True))
for i, t in TAP.items(): zad.append(lambda i=i, t=t: na_jpg(S(2560, 1440, t), f"{TP}/fury-{i}.jpg"))
def zapasowa():
    j = subprocess.run(["convert", f"{TU}/tapeta-canva.jpg", "-strip", "-resize", "1920x1080^", "-gravity", "center", "-extent", "1920x1080", "-quality", "88", "jpg:-"], check=True, capture_output=True).stdout
    open(f"{CEL}/usr/share/fury/tapeta.svg", "w").write(S(1920, 1080, f'<image width="1920" height="1080" href="data:image/jpeg;base64,{base64.b64encode(j).decode()}"/>'))
zad.append(zapasowa)
with ThreadPoolExecutor(6) as e: list(e.map(lambda f: f(), zad))
print(f"Szata graficzna: {len(zad)} obrazków")
