#!/bin/sh
# Zamienia szkic znaku z Canvy (logo-canva.png) na czysty wektor logo.svg: każdy kolor to osobna warstwa nad czarną sylwetką.
# Chcesz własne logo? Podmień grafika/logo.svg (kwadrat 2000 x 2000, przezroczyste tło) i zbuduj obraz.
set -e
T=$(mktemp -d); cd "$T"
printf 'P3\n5 1\n255\n255 255 255  0 0 0  54 61 74  230 64 5  255 178 102\n' > paleta.ppm
convert /proj/grafika/logo-canva.png -background white -alpha remove -median 5 +dither -remap paleta.ppm q.png
warstwa() { # nazwa wypełnienie kolory...
	n=$1; f=$2; shift 2; a=; for c in "$@"; do a="$a -fill magenta -opaque rgb($c)"; done
	convert q.png $a -fill white +opaque magenta -fill black -opaque magenta -blur 0x1 -threshold 50% $n.pbm; potrace -s --flat -t 400 -a 1.0 -O 0.5 -o $n.svg $n.pbm
	d=$(tr '\n' ' ' < $n.svg | grep -o ' d="[^"]*"' | head -1); echo "<path id=\"$n\" fill=\"$f\"$d/>"; }
{ echo '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2000 2000"><g transform="translate(0,2000) scale(.1,-.1)">'
warstwa sylwetka '#0B0C0F' '0,0,0' '54,61,74' '230,64,5' '255,178,102'
warstwa luska '#3A414F' '54,61,74'
warstwa zar '#F0501E' '230,64,5'
warstwa blask '#FFB266' '255,178,102'
echo '</g></svg>'; } > /proj/grafika/logo.svg
convert q.png -format %c histogram:info:- | sort -rn | head -6; ls -la /proj/grafika/logo.svg
