# Obudowa OpenReku do PCB v1.3

Obudowa z miejscem na Shelly PM Mini Gen3 i tunelami nad diodami RPM. Obie podstawy pasują do każdej pokrywy. Wysokość po złożeniu wynosi 46 mm.

![Obudowa OpenReku v1.3 z uchwytami montażowymi i dwukolorową pokrywą](../.github/images/obudowa-v1.3.jpg)

## SolidCraft

Wariant wybierzesz w tabeli konfiguracji modelu.

- [Podstawa.sc](Podstawa.sc) — z uszami montażowymi lub bez.
- [Pokrywa.sc](Pokrywa.sc) — dwukolorowa, z grawerem lub gładka. Napisy i logo znajdują się w szkicu `Oznaczenia`. Do edycji tekstu potrzebna jest czcionka Lato Black.

## Druk

Wydrukuj jedną podstawę i jedną pokrywę w skali 100%. Podstawę ułóż dnem do stołu, pokrywę zewnętrzną stroną do stołu.

| Część | Warianty |
| --- | --- |
| Podstawa | [Z uszami 248 × 260 mm](Druk/Podstawa_z_uszami.stl) lub [bez uszu 248 × 224 mm](Druk/Podstawa_bez_uszu.stl) |
| Pokrywa jednokolorowa | [Gładka](Druk/Pokrywa_gladka.stl) lub [z grawerem 0,6 mm](Druk/Pokrywa_grawer.stl) |
| Pokrywa dwukolorowa | [Projekt 3MF dla QIDI Q2](Druk/Pokrywa_OpenReku_QIDI_Q2.3mf) lub [dwa pliki STL](Druk/STL_2_kolory/) |

Przy druku dwukolorowym wczytaj `Korpus.stl` i `Napisy.stl` razem jako części jednego obiektu. Napisy zajmują pierwszą warstwę o grubości 0,20 mm. W projekcie 3MF filament 1 to korpus, a filament 2 to napisy.

## Montaż

Do mocowania płytki potrzeba 4 śrub M3 × 8 mm, a do pokrywy 6 śrub M3 × 30 mm. [Szablon A4](Druk/Szablon_A4.svg) dla podstawy z uszami wydrukuj w skali 100%.

[Próbki do przymiarki](Druk/Proby/) pozwalają sprawdzić rozstaw otworów PCB, gniazdo Shelly i narożnik przy złączu J12. Przy odłączonym zasilaniu sprawdź, czy pokrywa domyka się z wpiętymi wtykami J2 i J3.
