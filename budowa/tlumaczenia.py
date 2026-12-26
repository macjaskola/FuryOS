"""Podmienia drętwe albo brakujące polskie teksty w cudzych programach.  tlumaczenia.py <katalog systemu>
Czytamy z nakładki, zapisujemy w nakładce, więc baza zostaje czysta."""
import re, subprocess, sys
S = sys.argv[1]; PRO = "An application is attempting to perform an action that requires privileges. Authentication "; KON = " required to perform this action."; T = {
 "xfdesktop": {"Home": "Moje pliki", "File System": "Mój komputer"},
 "xfce4-whiskermenu-plugin": {"Search Action": "Podpowiedź"},
 "mate-polkit": {PRO + "is" + KON: "Chodzi o hasło Twojego konta.", PRO + "as the super user is" + KON: "Chodzi o hasło administratora.", PRO + "as one of the users below is" + KON: "Wybierz konto i wpisz jego hasło.",
  "Authenticate": "Potrzebne hasło", "_Authenticate": "_Potwierdź", "Your authentication attempt was unsuccessful. Please try again.": "Złe hasło. Spróbuj jeszcze raz.", "_Password for %s:": "_Hasło konta %s:"}}
q = lambda t: '"' + t.replace("\\", "\\\\").replace('"', '\\"') + '"'
for d, m in T.items():
    p = f"{S}/usr/share/locale/pl/LC_MESSAGES/{d}.mo"; po = subprocess.run(["msgunfmt", "--no-wrap", p], check=True, capture_output=True, text=True).stdout
    for a, b in m.items():
        po, n = re.subn(r"^(msgid " + re.escape(q(a)) + r"\nmsgstr ).*$", lambda x: x[1] + q(b), po, flags=re.M)
        if n < 1: sys.exit(f"BRAK TEKSTU w {d}: {a}")
    mo = subprocess.run(["msgfmt", "-o", "-", "-"], input=po.encode(), check=True, capture_output=True).stdout; subprocess.run(["rm", "-f", p], check=True); open(p, "wb").write(mo)
for f, a, b in (("com.github.calamares.calamares", "run the installation program", "uruchomić instalator"), ("com.ubuntu.pkexec.gufw", "run the Firewall Configuration", "zmienić ustawienia zapory"), ("guymager", "run the guymager tool", "uruchomić Guymagera"),
                ("org.pkexec.ettercap", "run Ettercap", "uruchomić Ettercapa"), ("org.xfce.thunar", "run Thunar as root.", "otworzyć pliki jako administrator")):
    p = f"{S}/usr/share/polkit-1/actions/{f}.policy"; t, n = re.subn(r"<message[^>]*>(Authentication is required to " + re.escape(a) + ")</message>", lambda m: f'<message>{m[1]}</message>\n    <message xml:lang="pl">Wpisz hasło, żeby {b}</message>', re.sub(r'\s*<message xml:lang="pl">.*?</message>', "", open(p).read(), flags=re.S))
    if n < 1: sys.exit(f"BRAK TEKSTU w {f}")
    open(p, "w").write(t)
print("Tłumaczenia: poprawione")
