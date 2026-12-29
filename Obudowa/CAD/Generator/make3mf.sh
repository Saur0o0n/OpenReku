set -eu
PYTHONPATH=/usr/lib/freecad/lib python3 -Bu kolor.py
python3 profiles.py
bash orca.sh --load-settings 'machine.json;process.json' --load-filaments 'f1.json;f2.json' --load-filament-ids '1,2' --arrange 1 --orient 0 --assemble --export-3mf OpenReku.3mf Korpus.stl Napisy.stl
python3 plate.py
bash orca.sh --slice 1 --export-statistics Pokrywa_OpenReku_QIDI_Q2.3mf
cat out/result.json
