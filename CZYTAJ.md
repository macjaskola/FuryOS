# Instrukcja FuryOS

Tu znajdziesz wszystko po kolei: od nagrania pendrive'a, przez instalację, po ustawienia zabezpieczeń. Krótki opis systemu jest w [README](README.md).

## Nagraj na pendrive

Potrzebujesz pendrive'a, co najmniej 4 GB. **Wszystko, co na nim jest, zostanie skasowane.**

1. Pobierz plik `.iso` z końcówką `amd64` ze [strony z wydaniami](https://github.com/macjaskola/FuryOS/releases). Jeśli budujesz system samodzielnie, użyj `wynik/FuryOS-amd64.iso`.
2. Zainstaluj program balenaEtcher (etcher.balena.io), wybierz w nim ten plik, potem pendrive i kliknij Flash.
3. Włóż pendrive do komputera, włącz go i wybierz start z USB. Zwykle służy do tego klawisz F12, F11, F8 albo Esc.

![Menu startowe FuryOS](zrzuty/menu-startowe.jpg)

System uruchomi się po polsku. Jeśli wolisz angielski, wybierz „Start FuryOS in English”. Gdy ekran zostaje czarny, uruchom komputer ponownie i wybierz „Tryb bezpieczny”.

## Konto i hasło

Jest tylko jedno konto, bez gościa. Przy starcie z pendrive'a system najpierw prosi o ustawienie hasła (co najmniej 8 znaków), a potem pokazuje pulpit. Gdy instalujesz FuryOS na dysku, hasło ustawiasz w instalatorze.

![Ustawianie hasła przy starcie z pendrive'a](zrzuty/haslo.jpg)

To konto ma pełne prawa administratora. Programy same pytają o Twoje hasło, gdy potrzebują uprawnień, a w terminalu `sudo -i` daje pełnego roota. Osobne logowanie na konto root jest zablokowane, bo byłoby drugim kontem.

## Zainstaluj na dysku

Kliknij dwa razy „Zainstaluj na dysku” na pulpicie i odpowiadaj na pytania. Opcja „Wyczyść dysk” **kasuje wszystko z wybranego dysku**, więc najpierw skopiuj ważne pliki.

![Wybór dysku i szyfrowania w instalatorze](zrzuty/instalator.jpg)

Instalator prosi o dwa hasła: do dysku, które podajesz przy każdym włączeniu komputera, i do konta. **Hasła do dysku nie da się odzyskać**, więc zapisz je w bezpiecznym miejscu.

Język zainstalowanego systemu wybierasz na pierwszym ekranie instalatora.

## Wypróbuj na Macu

FuryOS możesz też otworzyć w okienku na Macu z procesorem M1 lub nowszym. Potrzebujesz programu QEMU (`brew install qemu`), kodu z tego repozytorium i obrazu zbudowanego przez `./zbuduj.sh`.

    ./uruchom.sh          # jak z pendrive'a: po zamknięciu wszystko znika
    ./uruchom.sh dysk     # z udawanym dyskiem, na którym możesz zainstalować system
    ./uruchom.sh nowy     # to samo, ale zaczyna od pustego dysku

Zamiast budować obraz, możesz pobrać ten z końcówką `arm64` i wskazać go tak: `OBRAZ=~/Downloads/FuryOS-0.4.3-arm64.iso ./uruchom.sh`.

Okienko otwiera się małe. Rozciągnij je za róg albo naciśnij Command + F, a system sam dopasuje obraz.

## Wymagania

- Procesor 64-bitowy: Core 2 Duo, Athlon 64 i nowsze. 
- 1 GB RAM na sam system i lekkie programy, 2 GB do wygodnego internetu.
- 12 GB na dysku, a 40 GB, jeśli doinstalujesz Metasploita i resztę dodatkowych narzędzi.

## Nauka cyberbezpieczeństwa

Narzędzia są w menu ułożone tematami: rekonesans, strony WWW, podsłuch, Wi-Fi, hasła, analiza programów, informatyka śledcza i obrona. Po kliknięciu otwiera się terminal z opisem i przykładem. Naciśnij strzałkę w górę, żeby wstawić przykład, i Enter, żeby go uruchomić.

![Terminal z opisem i przykładem użycia Nmapa](zrzuty/narzedzie.jpg)

W kategorii Nauka są jeszcze dwie rzeczy:

- **Poligon** to celowo dziurawy sklep internetowy. Działa tylko na Twoim komputerze, więc możesz go legalnie atakować. Za pierwszym razem pobiera się z internetu.
- **Narzędzia do pentestów** to Metasploit, Burp Suite, ZAP, Ghidra i inne, których Debian nie ma. Pobierają się z repozytorium Kali do osobnego kontenera i potrzebują 15 GB wolnego miejsca, więc najpierw zainstaluj FuryOS na dysku.

Testuj tylko własny sprzęt, Poligon albo systemy, na które masz pisemną zgodę właściciela. Bez niej to przestępstwo, także w Polsce.

## Co chroni komputer

| Zabezpieczenie | Co robi |
|---|---|
| Szyfrowanie dysku (LUKS2) | bez hasła nikt nie odczyta plików, nawet po wyjęciu dysku z komputera |
| Zapora | odrzuca połączenia przychodzące z sieci |
| Automatyczne aktualizacje | codziennie, bez pytania: system z serwerów Debiana, Brave od jego autorów |
| AppArmor | ogranicza wybrane programy i usługi |
| Blokada ekranu | po 5 minutach, po uśpieniu i klawiszami Windows + L |
| Blokada zgadywania hasła | po 8 pomyłkach trzeba odczekać 5 minut |
| Jedno konto | bez gościa, a logowanie na konto root jest zablokowane |
| Tryb z pendrive'a | wszystko tylko w pamięci; wyjęcie pendrive'a od razu gasi komputer |

Zaporę, aktualizacje, blokadę ekranu, hasło konta i hasło dysku sprawdzisz i zmienisz w **Centrum Furii**.

![Centrum Furii z listą zabezpieczeń](zrzuty/centrum.jpg)

Duża tarcza na górze jest zielona, gdy wszystko na liście działa albo gdy zignorujesz ostrzeżenia. Zignorować możesz te o aktualizacjach pendrive'a, blokadzie ekranu i otwartych portach. Mała tarcza przy takiej pozycji robi się wtedy szara.

Zabezpieczenia nie pomogą, jeśli hasło będzie słabe albo zainstalujesz program z podejrzanej strony.

## Przeglądarka

System ma dwie wersje, które różnią się tylko przeglądarką:

- **Do rozdawania**, czyli ta do pobrania (`./zbuduj.sh publiczny`). Jest w niej Firefox, a Brave instalujesz ikoną „Zainstaluj Brave” na pulpicie. Pobiera się prosto od autorów. W systemie z pendrive'a potrzebuje około 2 GB RAM i znika po wyłączeniu komputera.
- **Dla siebie** (`./zbuduj.sh`). Brave jest od razu wbudowane.

Brave sama blokuje reklamy i śledzenie. Wyłączyliśmy w niej dodatki, których większość ludzi nie używa: portfel kryptowalut, nagrody za reklamy, VPN, asystenta AI, wiadomości i wysyłanie statystyk. Jeśli któregoś potrzebujesz, usuń jego wpis z pliku `/etc/brave/policies/managed/fury.json`.

## Co jest gdzie

| Folder | Zawartość |
|---|---|
| `system/` | nasza część systemu: motyw, ustawienia, Centrum Furii, instalator |
| `publiczna/` | to, co ma tylko wersja do rozdawania: ustawienia Firefoksa i okienko „Zainstaluj Brave” |
| `grafika/` | logo, tapeta i skrypt, który robi z nich ikony i pozostałe tapety; własne logo podmienisz w `logo.svg` |
| `budowa/` | lista pakietów i skrypty składające obraz |
| `zrzuty/` | zrzuty ekranu do opisów |
| `testy/` | testy, które klikają po systemie na maszynach wirtualnych |
| `warsztat/` | maszyna wirtualna, w której powstaje obraz |
| `wynik/` | gotowe obrazy (`amd64` na pecety, `arm64` na Maca) oraz tapety i logo; obrazy do rozdawania są w `wynik/do-pobrania/` |

Po zmianach: `./zbuduj.sh szybko` (tylko wersja na Maca) albo `./zbuduj.sh` (obie). Wersja do rozdawania: `./zbuduj.sh publiczny`.

## Licencja

Kod z tego repozytorium jest na licencji [GNU GPL 3.0](LICENSE). Możesz go używać i zmieniać, ale jeśli rozdajesz swoją wersję, udostępnij też jej kod. Programy w gotowych obrazach mają własne licencje.


## Specjalne dziękuję

Wszystko to nie powstałoby, gdyby nie Claude Code. Tak więc dzięki sztuczna inteligencjo ;)
