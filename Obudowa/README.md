# Obudowa OpenReku do PCB v1.3

Obudowa z miejscem na [Shelly PM Mini Gen3](Widoki/Shelly.png) i 17 wyjściami przewodów w podstawie. Pokrywa ma otwór antenowy i dwa [tunele nad diodami RPM](Widoki/Tunele.png). [Lewa kontrolka](Widoki/Kontrolki.png) odpowiada wentylatorowi wylotowemu (FAN1), prawa wlotowemu (FAN2).

![Pokrywa OpenReku z opisami](Widok.png)

## Podstawa

- [Z uchwytami](STL/Podstawa.stl) — 248 × 260 × 46 mm z pokrywą. [Szablon montażowy](Szablon_A4.svg) wydrukuj na A4 w skali 1∶1.
- [Bez uchwytów](STL/Podstawa_bez_uszu.stl) — 248 × 224 × 46 mm z pokrywą.

## Pokrywa

Do obu podstaw pasuje pokrywa [gładka](STL/Pokrywa_gladka.stl), [z grawerem](STL/Pokrywa_opisy.stl) lub [dwukolorowa](Pokrywa_OpenReku_QIDI_Q2.3mf).

Projekt 3MF dla QIDI Q2 otwórz w OrcaSlicerze. Przy imporcie z [STL](STL/STL_2_kolory/) wczytaj korpus i napisy razem jako części jednego obiektu. Drukuj napisami do stołu. Napisy zajmują pierwszą warstwę o grubości 0,20 mm.

## Montaż

Do mocowania [PCB](../PCB/) potrzeba 4 śrub M3 × 8 mm, a do pokrywy 6 śrub M3 × 30 mm. Przed drukiem całości możesz sprawdzić [rozstaw otworów PCB](STL/Proba_M3.stl), [gniazdo Shelly](STL/Proba_Shelly.stl) i [narożnik ze złączem J12](STL/Proba_J12.stl).

Przymierz pokrywę przy odłączonym zasilaniu. Między tunelami a wtykami J2 i J3 w modelu jest 0,6 mm luzu. Pokrywa powinna domknąć się bez dociągania śrubami.

## Edycja

W [CAD](CAD/) są modele SolidCraft, pliki STEP, [złożenie FreeCAD](CAD/Obudowa.FCStd) i [dwukolorowa pokrywa](CAD/Pokrywa_Q2.FCStd). W [generatorze](CAD/Generator/) wymiary określa `build.py`, a napisy na pokrywie `finish.py`.
