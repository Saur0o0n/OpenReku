#!/bin/bash
set -eu
mkdir -p /tmp/codex
work=$(mktemp -d /tmp/codex/openreku-rpm-XXXXXXXX)
export TMPDIR="$work"
cd "$(dirname "$0")"
echo "Katalog wyników $work"
cp *.py *.sh *.svg "$work/"
cd "$work"
python3 build.py
for i in Pokrywa Podstawa Podstawa_bez_uszu; do
    solidcraft-cli run "$i.json" --save "$i.sc" --out "$i.step" --quiet
    solidcraft-cli eval "$i.sc" > "$i.measure"
    if [ "$i" = Pokrywa ]; then v=3.8; else v=2.7; fi
    solidcraft-cli eval "$i.sc" --param otwor="$v" > "$i.variant"
done
PYTHONPATH=/usr/lib/freecad/lib python3 -u finish.py
export PYTHONPATH="/usr/lib/freecad/lib:${PYTHONPATH:-}"
python3 proba.py
python3 proba_pm.py
python3 -c "from finish import mesh, Part; mesh(Part.read('Podstawa_bez_uszu.step').Solids[0], 'Podstawa_bez_uszu')"
mkdir -p home out
bash make3mf.sh
python3 meshcheck.py
PYTHONPATH=/usr/lib/freecad/lib python3 -u check.py
python3 -u test_rpm.py
python3 paths.py
python3 layer.py
cp Pokrywa.stl Pokrywa_opisy.stl
cp Pokrywa.step Pokrywa_gladka.step
cp Pokrywa.sc Pokrywa_gladka.sc
