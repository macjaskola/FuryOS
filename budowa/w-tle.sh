#!/bin/sh
# Długie zadania w warsztacie: w-tle.sh nazwa polecenie...   (dziennik: .warsztat/nazwa.log, na końcu linia KONIEC)
n=$1; shift; L=/proj/.warsztat/$n.log; : > "$L"
setsid sh -c 'n=$1; L=$2; shift 2; "$@" >>"$L" 2>&1; echo "KONIEC rc=$?" >>"$L"' x "$n" "$L" "$@" </dev/null >/dev/null 2>&1 &
