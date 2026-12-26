# FuryOS

[In English](README.en.md) · [Pobierz](https://github.com/macjaskola/FuryOS/releases) · [Instrukcja krok po kroku](CZYTAJ.md)

![Pulpit FuryOS z otwartym menu](zrzuty/pulpit.jpg)

FuryOS to system operacyjny do nauki cyberbezpieczeństwa i codziennej pracy, zbudowany na Debianie 13. Działa z pendrive'a albo z dysku, na 64-bitowych komputerach mniej więcej od 2006 roku. Mówi po polsku i po angielsku.

**To wersja testowa.** Działała dotąd tylko na maszynach wirtualnych, więc zanim ją zainstalujesz, wypróbuj ją z pendrive'a.

## Nauka cyberbezpieczeństwa

W menu jest 70 narzędzi do pentestów, ułożonych tematami. Po kliknięciu otwiera się terminal z krótkim opisem i przykładem, który wstawisz strzałką w górę.

![Terminal z opisem i przykładem użycia Nmapa](zrzuty/narzedzie.jpg)

Ćwiczyć możesz na Poligonie, czyli celowo dziurawym sklepie internetowym. Działa tylko na Twoim komputerze, więc wolno Ci go atakować.

![Poligon, czyli sklep OWASP Juice Shop, otwarty w przeglądarce](zrzuty/poligon.jpg)

Metasploita, Burp Suite, ZAP i Ghidrę doinstalujesz z menu. Potrzebują 15 GB wolnego miejsca.

Testuj tylko własny sprzęt, Poligon albo systemy, na które masz pisemną zgodę właściciela.

## Codzienna praca

Na start masz Firefoksa, LibreOffice, odtwarzacz filmów i sklep z programami. Ikona „Zainstaluj Brave” na pulpicie pobiera tę przeglądarkę prosto od jej autorów.

Menu, pasek zadań i skróty są podobne do tych z Windowsa: Windows + E otwiera pliki, Windows + L blokuje ekran, a Windows + strzałka w lewo lub w prawo ustawia okno na połowie ekranu.

## Bezpieczeństwo

Centrum Furii pokazuje w jednym oknie, co chroni komputer, i pozwala większość z tego zmienić.

![Centrum Furii z listą zabezpieczeń](zrzuty/centrum.jpg)

- Jest jedno konto z hasłem, bez gościa. Logowanie na konto root jest zablokowane.
- Instalator od razu proponuje szyfrowanie dysku (LUKS2).
- Zapora odrzuca połączenia przychodzące z sieci.
- Po instalacji na dysku system codziennie sam pobiera poprawki z Debiana, a jeśli masz Brave, także od jej autorów.
- FuryOS uruchamia się z włączonym Secure Boot.

## Wypróbuj

1. [Pobierz plik `.iso`](https://github.com/macjaskola/FuryOS/releases): `amd64` na zwykły komputer, `arm64` do maszyny wirtualnej na Macu z procesorem M1 lub nowszym.
2. Nagraj go programem balenaEtcher na pendrive, co najmniej 4 GB. **Wszystko, co jest na pendrivie, zostanie skasowane.**
3. Uruchom komputer z pendrive'a i ustaw hasło.

System z pendrive'a niczego nie zapisuje, a po wyjęciu pendrive'a komputer od razu się wyłącza. Jeśli chcesz zachować swoje pliki, kliknij „Zainstaluj na dysku” na pulpicie. **Opcja „Wyczyść dysk” kasuje wszystko z wybranego dysku**, więc najpierw skopiuj ważne pliki.

Wymagania i dokładniejszy opis są w [instrukcji](CZYTAJ.md).

## Zbuduj samodzielnie

Potrzebujesz Maca z procesorem M1 lub nowszym i programu QEMU (`brew install qemu`).

    ./zbuduj.sh publiczny   # do rozdawania, na pecety i Maca: Firefox i ikona „Zainstaluj Brave”
    ./zbuduj.sh             # dla siebie, na pecety i Maca: Brave wbudowane
    ./zbuduj.sh szybko      # dla siebie, tylko na Maca, do prób
    ./uruchom.sh            # otwiera wersję dla siebie w okienku

Obrazy do rozdawania trafiają do `wynik/do-pobrania/`, a własne do `wynik/`.

## Kto za tym stoi

FuryOS to niezależny projekt. Debian, Kali Linux i Brave go nie tworzą ani nie firmują. Programy pochodzą w gotowej postaci od Debiana i Brave, i tam znajdziesz ich kod źródłowy. FuryOS zmienia ustawienia, menu i część polskich tłumaczeń, a żeby zająć mniej miejsca, pomija większość dokumentacji i pozostałe języki. Dodatkowe narzędzia do pentestów pochodzą z Kali Linuksa i działają w osobnym kontenerze.

Pierwszy szkic logo i tapeta ze smokiem powstały w Canva AI. Logo zostało potem przerysowane jako grafika wektorowa.

Made with love and free tokens with Claude Code. 

## Licencja

Kod z tego repozytorium jest na licencji [GNU GPL 3.0](LICENSE). Programy w gotowych obrazach mają własne licencje.
