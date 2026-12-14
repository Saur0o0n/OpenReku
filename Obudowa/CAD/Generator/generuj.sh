#!/bin/bash
# Linux, SolidCraft CLI + biblioteki FreeCAD oraz Python 3 z fontTools i fontem Lato Black.
set -eu
mkdir -p /tmp/codex
work=$(mktemp -d /tmp/codex/openreku13-XXXXXXXX)
export TMPDIR="$work"
echo "Pliki robocze i wyniki: $work"
cd "$(dirname "$0")"
cp build.py finish.py proba.py check.py OpenReku-logo-white.svg "$work/"
cd "$work"
python3 build.py
for i in Pokrywa Podstawa; do
    solidcraft-cli run "$i.json" --save "$i.sc" --out "$i.step" --quiet
    solidcraft-cli eval "$i.sc" > "$i.measure"
    if [ "$i" = Pokrywa ]; then v=3.8; else v=2.7; fi
    solidcraft-cli eval "$i.sc" --param otwor="$v" > "$i.variant"
done
export PYTHONPATH="/usr/lib/freecad/lib:${PYTHONPATH:-}"
python3 finish.py
python3 proba.py
python3 check.py
cp Pokrywa.step Pokrywa_gladka.step
cp Pokrywa.sc Pokrywa_gladka.sc
cp Pokrywa.stl Pokrywa_opisy.stl
echo "Gotowe w $work"
