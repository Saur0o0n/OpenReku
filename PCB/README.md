# OpenReku — PCB 1.3

Projekt płytki sterownika rekuperatora OpenReku, rewizja **1.3 z 2026-11-20**. Ten katalog zawiera źródła KiCada, lokalne biblioteki, listę elementów i archiwum produkcyjne PCB. Oprogramowanie ESPHome i pozostałe komponenty projektu znajduja sie w osobnychch katalogach repozytorium.

## Dziennik zmian
### 1.2
Głównie optymalizacje, polegające na ujednoliceniu rozmiaru komponentów SMD (pod 1206), reorganizacja i znaczne zmniejszenie wymiarów płytki (dużo taniej można ją zamówić)

### 1.3
Względem v1.2 dodano złącze 5 V (J18) - umożliwiajace uruchomienie płytki po stronie niskonapięciowej bez podłączania do 230V. Złącze również później wyprowadza 5V do ewentualnych zewnętrznych peryferiów. Dodana zworka JP1 łączącą zasilacz U6 z szyną 5 V - bez zworki U6 jest odcięte, by nie podawać zew. 5V na jego niskonapięciowa stronę. Do JP1 potrzebna jest zdejmowana zworka 2,54 mm. Na nadruku przy J4–J11 podano funkcje czujników.

## Wizualizacja PCB

![OpenReku PCB 1.3 — widok płytki od góry](OpenReku-PCB.png)

## Lutowanie

Interaktywne mapy pokazują rozmieszczenie elementów na płytce, ich oznaczenia i wymagane wartości. Możesz zaznaczać wlutowane elementy i śledzić postęp montażu. Przeglądarka zapamiętuje postęp osobno dla każdej mapy.

- [Montaż powierzchniowy (SMD)](https://saur0o0n.github.io/OpenReku/PCB/Lutowanie.html) ([pobierz HTML](https://raw.githubusercontent.com/Saur0o0n/OpenReku/main/PCB/Lutowanie.html)) — kondensatory, rezystory i układy scalone.
- [Montaż przewlekany (THT)](https://saur0o0n.github.io/OpenReku/PCB/Lutowanie-THT.html) ([pobierz HTML](https://raw.githubusercontent.com/Saur0o0n/OpenReku/main/PCB/Lutowanie-THT.html)) — drobne elementy, złącza, przekaźniki i zasilacz.

Obie mapy pokazują również kondensator przewlekany C9.

## Podłączenie przewodów

[Interaktywna mapa podłączeń](https://saur0o0n.github.io/OpenReku/PCB/Przewody.html) ([pobierz HTML](https://raw.githubusercontent.com/Saur0o0n/OpenReku/main/PCB/Przewody.html))

Kliknij złącze na rysunku płytki, żeby zobaczyć numery pinów, funkcje żył i miejsca podłączenia. Sprawdzone żyły możesz odhaczać. Przeglądarka zapamięta postęp.

Kolory żył odpowiadają wiązkom użytym w projekcie lub są przykładowe. W swojej instalacji sprawdź oznaczenia w dokumentacji urządzeń.


### Czujniki I2C

Przypisanie czujników w [konfiguracji ESPHome](../ESPHome/rekuperator.yaml) odpowiada oznaczeniom na płytce v1.3.

| Złącze | Czujnik | `bus_id` | `channel` |
| --- | --- | --- | --- |
| J4 | Nawiew | `i2c_ch2` | 0 |
| J5 | Wywiew | `i2c_ch0` | 1 |
| J6 | Czerpnia | `i2c_ch1` | 2 |
| J7 | Wyrzutnia | `i2c_ch3` | 3 |
| J8 | Venturi wlot | `i2c_ch4` | 4 |
| J9 | Venturi wylot | `i2c_ch5` | 5 |

J10 i J11 (CH6 i CH7) pozostają w rezerwie.

## Otwieranie projektu PCB

Otwórz [OpenReku.kicad_pro](OpenReku.kicad_pro) w **KiCad 10**. Potrzebne są standardowe biblioteki symboli, footprintów i — do podglądu 3D — modeli KiCad 10.

Zachowaj razem wszystkie pliki z tego katalogu i podkatalog `Rekuperator.pretty`. KiCad odnajduje lokalne biblioteki względem katalogu, w którym znajduje się `OpenReku.kicad_pro`. Dzięki temu projekt można sklonować do dowolnego miejsca na komputerze.

Tabele `fp-lib-table` i `sym-lib-table` korzystają ze zmiennej `${KIPRJMOD}`, którą KiCad rozwija do katalogu projektu.

Lokalne biblioteki mają nazwę `Rekuperator`, używaną w odwołaniach schematu i PCB.

## Zawartość katalogu

| Plik lub katalog | Typ i przeznaczenie |
| --- | --- |
| [OpenReku.kicad_pro](OpenReku.kicad_pro) | Projekt KiCad: wspólne ustawienia schematu i PCB, klasy sieci oraz konfiguracja kontroli projektu. Główny plik do otwarcia. |
| [OpenReku.kicad_sch](OpenReku.kicad_sch) | Główny schemat KiCad: mikrokontroler, zasilanie części logicznej, interfejsy wentylatorów i odwołania do arkuszy podrzędnych. |
| [I2C.kicad_sch](I2C.kicad_sch) | Podrzędny arkusz schematu: multiplekser I²C i złącza czujników. Otwieraj w kontekście głównego projektu. |
| [230V.kicad_sch](230V.kicad_sch) | Podrzędny arkusz schematu: zasilanie sieciowe, zabezpieczenia, przekaźniki i wyjścia 230 V. |
| [OpenReku.kicad_pcb](OpenReku.kicad_pcb) | Projekt PCB KiCad: obrys płytki, rozmieszczenie elementów, ścieżki, przelotki, wylewki miedzi i nadruki. |
| [OpenReku.kicad_dru](OpenReku.kicad_dru) | Własne reguły DRC KiCada, w tym wymagane odstępy między częścią sieciową i niskonapięciową. |
| [Rekuperator.kicad_sym](Rekuperator.kicad_sym) | Lokalna biblioteka symboli schematowych KiCad; zawiera symbol przekaźnika SSR G3MB-202P. |
| [sym-lib-table](sym-lib-table) | Tabela bibliotek symboli projektu: rejestruje lokalną bibliotekę `Rekuperator.kicad_sym`. |
| [Rekuperator.pretty/](Rekuperator.pretty/) | Lokalna biblioteka footprintów KiCad. Każdy plik `.kicad_mod` opisuje pola lutownicze, obrysy lub grafikę jednego footprintu. Szczegóły poniżej. |
| [fp-lib-table](fp-lib-table) | Tabela bibliotek footprintów projektu: rejestruje katalog `Rekuperator.pretty`. |
| [BOM.csv](BOM.csv) | Lista elementów wersji 1.3, wyeksportowana z całej hierarchii schematu. Format CSV UTF-8, separator przecinek. |
| [OpenReku-v1.3-Gerber.zip](OpenReku-v1.3-Gerber.zip) | Archiwum do wykonania samej PCB: Gerbery obu warstw miedzi, obu soldermasek, górnego nadruku i obrysu, wiercenia PTH/NPTH oraz opis zadania `.gbrjob`. Nie zawiera plików automatycznego montażu. |

### Lokalna biblioteka footprintów

Poniższe pliki znajdują się w `Rekuperator.pretty/`:

| Plik `.kicad_mod` | Przeznaczenie |
| --- | --- |
| `ESP32-WROOM-32U_0.3mm_ThermalDrills.kicad_mod` | Footprint modułu ESP32-WROOM-32U z otworami termicznymi 0,3 mm. |
| `KLS2-EDV-5.08-02P-4_Vertical.kicad_mod` | Dwupinowe złącze J18 (5 V), raster 5,08 mm. |
| `KLS2-EDV-5.08-04P-4_Vertical.kicad_mod` | Czteropinowe złącze interfejsu wentylatora, raster 5,08 mm. |
| `Omron_G3MB-202P_SIP4.kicad_mod` | Footprint przekaźnika SSR Omron G3MB-202P. |
| `PhoenixContact_MC_1,5_4-G-3.5_1x04_P3.50mm_Horizontal_Edge.kicad_mod` | Kątowe, czteropinowe złącze I²C, raster 3,50 mm, z obrysem dopasowanym do montażu przy krawędzi. |
| `PhoenixContact_MSTBA_2,5_2-G-5,08_1x02_P5.08mm_Horizontal_Edge.kicad_mod` | Kątowe, dwupinowe złącze 230 V, raster 5,08 mm, montowane przy krawędzi. |
| `PhoenixContact_MSTBA_2,5_3-G-5,08_1x03_P5.08mm_Horizontal_Edge.kicad_mod` | Kątowe, trzypinowe złącze 230 V, raster 5,08 mm, montowane przy krawędzi. |
| `Logo_OpenReku_36mm.kicad_mod` | Logo OR + OpenReku o szerokości 36 mm na górnej warstwie nadruku; nie jest elementem do zakupu. |

## BOM — lista elementów

`BOM.csv` zawiera **49 grup i 95 elementów**. Grupowanie uwzględnia wartość, footprint, numer części oraz pozostałe eksportowane właściwości, dzięki czemu elementy z odmiennymi uwagami montażowymi pozostają osobnymi pozycjami.

| Kolumna | Znaczenie |
| --- | --- |
| `Reference` | Oznaczenia elementów na schemacie i PCB, np. `R1,R2`. |
| `Quantity` | Liczba elementów w grupie. |
| `Value` | Wartość lub nazwa elementu ze schematu. |
| `Footprint` | Identyfikator biblioteki i footprintu KiCad. |
| `MPN` | Numer części producenta, jeżeli uzupełniono go w schemacie. |
| `MatingConnector` | Opis współpracującego wtyku; wtyk nie jest dodatkowo doliczony do `Quantity`. |
| `Pinout` | Opis wyprowadzeń zapisany w schemacie. |
| `AssemblyNote` | Uwagi montażowe, w tym warunki pominięcia rezystorów podciągających. |
| `DNP` | Oznaczenie elementu przewidzianego do pominięcia przy montażu, jeżeli ustawiono je w KiCadzie. |
| `Datasheet` | Odnośnik do dokumentacji części zapisany w schemacie. |

Puste pole oznacza brak informacji w schemacie. BOM nie obejmuje otworów montażowych H1–H4 ani logo LOGO1. Jest listą elementów projektu; współpracujące wtyki, przewody i osprzęt mechaniczny należy zestawić osobno.

Aby odtworzyć BOM, uruchom w tym katalogu:

```sh
kicad-cli sch export bom \
  --output BOM.csv \
  --fields 'Reference,QUANTITY,Value,Footprint,MPN,MatingConnector,Pinout,AssemblyNote,DNP,Datasheet' \
  --labels 'Reference,Quantity,Value,Footprint,MPN,MatingConnector,Pinout,AssemblyNote,DNP,Datasheet' \
  --group-by 'Value,Footprint,MPN,MatingConnector,Pinout,AssemblyNote,DNP,Datasheet' \
  --sort-field Reference \
  --ref-range-delimiter '' \
  OpenReku.kicad_sch
```

## Produkcja PCB

Pliki do wykonania płytki znajdują się w [OpenReku-v1.3-Gerber.zip](OpenReku-v1.3-Gerber.zip). Parametry zamówienia:

- wymiary: **170 × 150 mm**;
- **2 warstwy**, laminat **FR-4 1,6 mm**;
- miedź **35 µm / 1 oz**;
- soldermaska obustronna, nadruk na górze.

Po zmianie projektu PCB należy ponownie wygenerować Gerbery i pliki wierceń.

Reguły DRC określają odstępy 8 mm między częścią sieciową i niskonapięciową oraz 3 mm między różnymi sieciami części sieciowej.

Pliki lokalnych ustawień `*.kicad_prl`, blokady `*.lck`, autosave, kopie zapasowe i cache footprintów są pomijane przez główny [`.gitignore`](../.gitignore). Nie są potrzebne do odtworzenia projektu.
