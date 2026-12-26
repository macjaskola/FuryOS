# FuryOS

System do nauki cyberbezpieczeństwa i codziennej pracy, dla komputerów mniej więcej od 2006 roku. Zbudowany na Debianie 13 (64-bit). Ma 70 narzędzi do pentestów z opisami po polsku, a Metasploita, Burp Suite i Ghidrę doinstalujesz z menu.

## Konto i hasło

Jest tylko jedno konto, bez gościa. Przy starcie z pendrive'a system prosi o ustawienie hasła (co najmniej 8 znaków) i dopiero potem pokazuje pulpit. Po instalacji na dysku hasło ustawiasz w instalatorze.

To konto ma pełne prawa administratora. W terminalu `sudo -i` daje pełnego roota, a programy same pytają o Twoje hasło, gdy potrzebują uprawnień. Osobne logowanie na konto root jest zablokowane, bo byłoby drugim kontem.

## Wypróbuj na Macu

    ./uruchom.sh          # jak z pendrive'a: po zamknięciu wszystko znika
    ./uruchom.sh dysk     # z udawanym dyskiem, na którym możesz system zainstalować
    ./uruchom.sh nowy     # to samo, ale zaczyna od pustego dysku

Okienko otwiera się małe. Złap za róg i je rozciągnij albo naciśnij Command + F, a system sam dopasuje obraz.

To wersja ARM, więc na Macu z procesorem M1 i nowszym chodzi z pełną prędkością.

## Nagraj na pendrive

Potrzebny jest pendrive co najmniej 4 GB. **Wszystko, co na nim jest, zostanie skasowane.**

1. Zainstaluj program balenaEtcher (etcher.balena.io).
2. Wybierz plik `wynik/FuryOS-amd64.iso`, potem pendrive i kliknij Flash.
3. Włóż pendrive do komputera, włącz go i wybierz start z USB (zwykle klawisz F12, F11, F8 albo Esc).

System mówi po polsku. Angielską wersję wybierzesz w menu startowym ("Start FuryOS in English"), a przy instalacji na pierwszym ekranie instalatora.

## Zainstaluj na dysku

Kliknij dwa razy "Zainstaluj na dysku" na pulpicie i odpowiadaj na pytania. "Wyczyść dysk" **kasuje wszystko z wybranego dysku**, więc wcześniej skopiuj ważne pliki.

Instalator prosi o dwa hasła: do dysku (przy każdym włączeniu komputera) i do konta. **Hasła do dysku nie da się odzyskać**, więc zapisz je w bezpiecznym miejscu.

## Wymagania

- Procesor 64-bitowy: Core 2 Duo, Athlon 64 i nowsze. 
- 1 GB RAM na sam system i lekkie programy, 2 GB do wygodnego internetu.
- 12 GB na dysku, 40 GB, jeśli doinstalujesz Metasploita i resztę dodatkowych narzędzi.

## Nauka cyberbezpieczeństwa

- Narzędzia są w menu ułożone tematami: rekonesans, strony WWW, podsłuch, Wi-Fi, hasła, analiza programów, informatyka śledcza i obrona. Po kliknięciu otwiera się terminal z opisem i gotowym przykładem.
- **Poligon** (menu Nauka): celowo dziurawy sklep internetowy, który możesz legalnie atakować, bo działa tylko na Twoim komputerze. Za pierwszym razem pobiera się z internetu.
- **Narzędzia do pentestów** (menu Nauka): Metasploit, Burp Suite, ZAP, Ghidra i inne, których Debian nie ma. Pobierają się z repozytorium Kali do osobnego kontenera i potrzebują 15 GB wolnego miejsca, więc najpierw zainstaluj FuryOS na dysku.

Testuj tylko własny sprzęt, Poligon albo systemy, na które masz pisemną zgodę właściciela. Bez niej to przestępstwo, także w Polsce.

## Co chroni komputer

| Zabezpieczenie | Co robi |
|---|---|
| Szyfrowanie dysku (LUKS2) | bez hasła nikt nie odczyta plików, nawet po wyjęciu dysku |
| Zapora | odrzuca połączenia przychodzące z sieci |
| Automatyczne aktualizacje | codziennie, bez pytania: system z serwerów Debiana, Brave od jego autorów |
| AppArmor | ogranicza wybrane programy i usługi |
| Blokada ekranu | po 5 minutach, po uśpieniu i klawiszami Windows + L |
| Blokada zgadywania hasła | po 8 pomyłkach trzeba odczekać 5 minut |
| Jedno konto | bez gościa, a logowanie na konto root jest zablokowane |
| Tryb z pendrive'a | wszystko tylko w pamięci; wyjęcie pendrive'a od razu gasi komputer |

Zaporę, aktualizacje, blokadę ekranu, hasło konta i hasło dysku sprawdzisz i zmienisz w **Centrum Furii**. Tarcza na górze jest zielona tylko wtedy, gdy wszystko na liście działa. Ostrzeżenia o aktualizacjach pendrive'a, blokadzie ekranu i otwartych portach możesz zignorować: tarcza zrobi się wtedy szara. Nic z tego nie pomoże, jeśli hasło będzie słabe albo sam zainstalujesz program z podejrzanej strony.

## Przeglądarka

System ma dwie wersje, które różnią się tylko przeglądarką:

- **Do rozdawania** (`./zbuduj.sh publiczny`): jest w niej Firefox, a Brave instalujesz ikoną "Zainstaluj Brave" na pulpicie. Pobiera się prosto od autorów. W systemie z pendrive'a potrzebuje około 2 GB RAM i znika po wyłączeniu komputera.
- **Dla siebie** (`./zbuduj.sh`): Brave jest od razu wbudowane.

Brave samo blokuje reklamy i śledzenie. Wyłączyliśmy w niej dodatki, których większość ludzi nie używa: portfel kryptowalut, nagrody za reklamy, VPN, asystenta AI, wiadomości i wysyłanie statystyk. Jeśli chcesz któryś z powrotem, usuń odpowiedni wpis z pliku `/etc/brave/policies/managed/fury.json`.

## Co jest gdzie

| Folder | Zawartość |
|---|---|
| `system/` | nasza część systemu: motyw, ustawienia, Centrum Furii, instalator |
| `publiczna/` | to, co ma tylko wersja do rozdawania: ustawienia Firefoksa i okienko "Zainstaluj Brave" |
| `grafika/` | logo, tapeta i skrypt, który robi z nich ikony i pozostałe tapety; własne logo podmienisz w `logo.svg` |
| `budowa/` | lista pakietów i skrypty składające obraz |
| `testy/` | testy, które klikają po systemie na maszynach wirtualnych |
| `warsztat/` | maszyna wirtualna, w której powstaje obraz |
| `wynik/` | gotowe obrazy (`amd64` na pecety, `arm64` na Maca) oraz tapety i logo; obrazy do rozdawania są w `wynik/do-pobrania/` |

Po zmianach: `./zbuduj.sh szybko` (tylko wersja na Maca) albo `./zbuduj.sh` (obie). Wersja do rozdawania: `./zbuduj.sh publiczny`.

## Licencja

Kod z tego repozytorium jest na licencji [GNU GPL 3.0](LICENSE): możesz go używać i zmieniać, ale jeśli rozdajesz swoją wersję, udostępnij też jej kod. Programy w gotowych obrazach mają własne licencje.


## Specjalne dziękuję

Wszystko to nie powstałoby, gdyby nie Claude Code. Tak więc dzięki sztuczna inteligencjo ;)
