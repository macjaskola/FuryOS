"""Uruchamia przykład każdego narzędzia z menu (oprócz tych do Poligonu) i pokazuje te, które się wykładają. przyklady.py [www]
www: tylko narzędzia do stron, na próbnym serwerze zamiast Poligonu"""
import os, re, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pc import PC, PROJ
p = PC("arm64", ram=2048, smp=4)
try:
    p.konsola(60); p.pierwsze(); p.pulpit(60); time.sleep(2)
    p.sh(r"""cat > /tmp/s.sh <<'S'
grep -v '^#' /usr/share/fury/narzedzia.tsv | while IFS="$(printf '\t')" read -r kat cmd nazwa opis prz en; do
 case "$prz" in *localhost?3000*|*"3000 -c"*) [ -n "$WWW" ] || continue;; *) [ -z "$WWW" ] || continue;; esac
 case "$prz" in sudo*|*"sudo systemctl"*) k=root; e=$(echo "$prz" | sed 's/sudo //g');; *) k=fury; e=$prz;; esac
 echo "$cmd|$k|$e"
done | xargs -d '\n' -P 12 -I{} bash -c 'IFS="|" read -r c k e <<< "$1"; o=$(cd /tmp; runuser -l $k -c "PATH=\$PATH:/usr/sbin:/sbin; timeout 11 bash -c $(printf %q "$e")" </dev/null 2>&1); r=$?; echo "$r|$c|$(echo "$o" | tr -d "\r" | grep -v "^\s*$" | tail -1 | cut -c1-110)"' _ {} > /tmp/wynik
echo gotowe >> /tmp/wynik
S""")
    p.sh(("(cd /usr/share/doc; python3 -m http.server 3000 --bind 127.0.0.1 >/dev/null 2>&1 &); sleep 1; export WWW=1; " if "www" in sys.argv else "") + "(sh /tmp/s.sh >/dev/null 2>&1 &)"); p.czekaj(lambda: p.sh("tail -1 /tmp/wynik") == "gotowe", 150)
    l = [x.split("|", 2) for x in p.sh("cat /tmp/wynik").splitlines() if x.count("|") >= 2]; print("sprawdzonych:", len(l), "| dobrze:", " ".join(sorted(x[1] for x in l if x[0] == "0")))
    for r, c, t in sorted(l, key=lambda x: x[1]):
        if r not in ("0",) or re.search(r"not found|No such file|Traceback|Error|cannot", t): print(f"{r:>4} {c:14} {t}")
finally: p.koniec()
