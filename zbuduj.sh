#!/bin/bash
# Buduje obrazy w wynik/.  ./zbuduj.sh           obie wersje, małe, do wydania (kilkanaście minut)
#                          ./zbuduj.sh szybko    tylko wersja na Maca, do prób (ok. minuty)
#                          ./zbuduj.sh publiczny [szybko]    do rozdawania: Firefox zamiast Brave, w wynik/do-pobrania/
# OD_ZERA=1 ./zbuduj.sh   ściąga cały system od nowa zamiast dociągać same poprawki
set -e
cd "$(dirname "$0")"; mkdir -p wynik .warsztat; K=19; W="arm64 amd64"; WAR=; [ "$1" = publiczny ] && { WAR=publiczny; shift; }; [ "$1" = szybko ] && { K=1; W=arm64; }
command -v qemu-system-aarch64 >/dev/null || { echo "Brakuje QEMU. Zainstaluj: brew install qemu"; exit 1; }
python3 warsztat/vm.py exec "set -o pipefail; export KOMPRESJA=$K OD_ZERA=$OD_ZERA WARIANT=$WAR; sh /proj/warsztat/przygotuj.sh >/tmp/p.log 2>&1 || { tail -5 /tmp/p.log; exit 1; }
for a in $W; do sh /proj/budowa/1-baza.sh \$a 2>&1 | tail -1 && sh /proj/budowa/2-obraz.sh \$a 2>&1 | tail -1 || exit 1; done"
[ "$1" = szybko ] && exit; python3 warsztat/vm.py stop
[ -z "$WAR" ] || (cd wynik/do-pobrania && shasum -a 256 FuryOS-*.iso > SHA256SUMS)   # sumy kontrolne: każdy sprawdzi, czy pobrał cały plik
