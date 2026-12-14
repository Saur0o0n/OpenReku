# Obudowa OpenReku do PCB v1.3

Obudowa do montażu na płaskiej powierzchni. Z uchwytami ma 248 × 226 × 46 mm. Wyjścia przewodów znajdują się w podstawie, a otwór antenowy w pokrywie.

![Obudowa OpenReku](Widok.png)

## Druk i montaż

Z katalogu [STL](STL/) wydrukuj podstawę i jedną pokrywę (gładką lub z opisami) w skali 100%, w zapisanej orientacji. Do mocowania płytki potrzeba 4 śrub M3 × 8 mm, a do pokrywy 6 śrub M3 × 30 mm.

Model powstał dla **PCB v1.3**. Zgodność z [PCB v1.1](../PCB/) nie została potwierdzona. Ramka [Proba_M3.stl](STL/Proba_M3.stl) pozwala sprawdzić rozstaw otworów płytki. [Szablon montażowy](Szablon_A4.svg) wydrukuj na A4 w skali 1∶1.

## Edycja

W [CAD](CAD/) znajdziesz modele podstawy i gładkiej pokrywy z historią operacji w SolidCraft (`.sc`), złożenie z osobnym grawerem w [FreeCAD](CAD/Obudowa.FCStd) oraz pliki STEP. W [generatorze](CAD/Generator/) wymiary określa `build.py`, a napisy na pokrywie `finish.py`.
