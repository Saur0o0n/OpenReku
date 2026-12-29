<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/images/openreku-logo-white.svg">
  <img src=".github/images/openreku-logo-color.svg" alt="OpenReku" width="480">
</picture>

OpenReku to sterownik rekuperatora oparty na mikro kontrolerze ESP32 i oprogramowaniu ESPHome. W założeniu ma w łatwy sposób integrować się z Home Assistant i cała automatyka domu, w sposób całkowicie lokalny. Jednak można rekuperatorem sterować bez HA, lokalnie przez przeglądarkę (wtedy cała logika osadzona jest wyłącznie na sterowniku).

![OpenReku — sterowanie rekuperatorem w Home Assistant](HomeAssistant/karta-rekuperatora.png)

## Funkcje sterownika

OpenReku steruje wentylacją nawiewno-wywiewną i udostępnia nastawy oraz pomiary w postaci sensorów dla Home Assistant. Regulacja wentylatorów, automatyka bypassu i procedura testowa działają lokalnie w sterowniku - więc sam HA nie jest wymagany do ciągłej pracy.

- **Regulacja dwóch wentylatorów** — niezależne ustawianie wydajności nawiewu i wywiewu albo praca zsynchronizowana. Tryb „Moc PWM” ustawia obu wentylatorom jednakowy procent mocy (ten sam sygnał sterujący PWM). Tryb „Przepływ powietrza” dostosowuje wywiew do zmierzonego przepływu nawiewu, dzięki czemu uwzględnia różnice oporów obu torów powietrza - wymagane są pomiary ciśnienia i zwężki Venturiego.
- **Korekta bilansu nawiew–wywiew** — w trybie synchronizacji przepływu można ustawić żądaną różnicę w m³/h. Dodatnia korekta oznacza przewagę nawiewu; regulator uzyskuje ją przez zmniejszenie wywiewu rekuperatora. Dołączona automatyzacja Home Assistant zmienia korektę podczas pracy np. wyciągu kuchennego by zapewnić dodatni bilans powietrza w domu.
- **Ręczny lub automatyczny bypass** — tryby „Automatyczne grzanie” i „Automatyczne chłodzenie” porównują temperaturę powietrza z czerpni z temperaturą wywiewaną z domu. Bypass otwiera się, gdy powietrze zewnętrzne sprzyja wybranemu celowi, a zamyka, gdy korzystniejszy jest odzysk ciepła lub chłodu. Histereza i czas potwierdzenia warunku ograniczają częste przełączanie.
- **Podgląd parametrów pracy** — temperatury i wilgotności w czterech punktach: czerpni, nawiewie, wywiewie i wyrzutni, a także obroty obu wentylatorów i przepływy powietrza (zależnie od wyposażenia). Zawartość wilgoci jest również obliczana w g/kg suchego powietrza. W [panelu Home Assistant](HomeAssistant/README.md#przykład) można przełączać wykres temperatur na sprawność temperaturową i odzysk wilgoci, a wykres wilgotności względnej (%) na zawartość wilgoci (g/kg).
- **[Lokalny panel sterowania](ESPHome/README.md#lokalny-panel-sterowania)** — pod adresem `http://rekuperator.local/panel` możesz śledzić pomiary na schemacie rekuperatora, sterować wentylatorami i bypassem oraz korygować bilans powietrza bez Home Assistant.
- **Test do obserwacji zużycia filtrów** — sterownik raz dziennie (w nocy) zamyka bypass, ustawia stałe wysterowanie wentylatorów i po ustabilizowaniu pracy uśrednia przepływ oraz obroty. Wyniki odniesione do nastawy PWM pozwalają porównywać kolejne pomiary; ostatni wynik jest zachowywany po restarcie. W zamierzeniu ma to pozwolić na ocenę zmiany sprawności torów powietrznych - czyli zabrudzenia filtrów i/lub spadku mocy wentylatorów. Na czas testu blokowane są zmiany nastaw, a po zakończeniu przywracane wcześniejsze ustawienia. Harmonogram zapewnia automatyzacja Home Assistant.
- **Sterowanie nagrzewnica** - dodatkowo wyprowadzenie 2 przekaźników AC i sensora i2c ma umożliwić podłączenie nagrzewnicy wodnej przed rekuperatorem i sterować obiegiem wody w celu utrzymania stałej temperatury. Acz ten zestaw dodatkowych wyprowadzeń można użyć w całkowicie dowolny sposób.

## Opis

Trochę więcej o samym powstaniu projektu i co chciałem osiągnąć można przeczytać we [wpisie na mojej stronie](https://adrian.siemieniak.net/portal/sterownik-rekuperatora-cwk-450-o3zone-paruszewski/).

## Komponenty rekuperatora

W praktyce, by rekuperator mógł działać, są wymagane dwa wentylatory - reszta to tylko opcja. Dla przykładu tą samą płytkę (instalując tylko wymagane komponenty) użyłem do sterowania wentylatorem okapu kuchennego (który mam na strychu) - również opartego na silniku EC. Wentylator ten, ma tak samo sterowanie PWM i zwraca sygnał RPM (tylko z innym stosunkiem sygnału do rzeczywistych obrotów).

| Wariant / komponent | Dostępne funkcje |
| --- | --- |
| Dwa wentylatory ze sterowaniem PWM | Podstawowa regulacja niezależna lub wspólne wysterowanie w trybie „Moc PWM”, bez pomiaru przepływu. |
| Sygnały obrotów wentylatorów | Odczyt RPM i pomiary obrotów w procedurze testowej. Nie są wymagane do samego sterowania PWM. |
| Czujniki temperatury i wilgotności SHT4x | Monitoring do czterech torów powietrza. Temperatury czerpni i wywiewu służą automatyce bypassu, a nawiewu i wywiewu — obliczaniu przepływów. |
| Dwie zwężki Venturiego z czujnikami różnicy ciśnień SDP810-125Pa oraz pomiar temperatury nawiewu i wywiewu | Wyliczanie przepływów w m³/h, ich automatyczne bilansowanie i pomiary przepływu w teście filtrów. Obliczenia uwzględniają temperaturę powietrza oraz zadane wymiary zwężek. |
| Siłownik bypassu z osobnymi sygnałami otwierania i zamykania | Ręczne otwieranie i zamykanie, a z pomiarem temperatury czerpni i wywiewu także automatyczne grzanie lub chłodzenie. Czas ruchu jest ustawiany w konfiguracji; stan bypassu wynika z wydanych poleceń, bez pomiaru jego rzeczywistego położenia. |

Zamieszczony YAML odpowiada pełnemu zestawowi w instalacji autora. Warianty uproszczone wymagają dostosowania konfiguracji: usunięcia nieużywanych komponentów i zależnych od nich odczytów lub procedur. Nie ma automatycznego wykrywania wyposażenia ani gotowych profili tych wariantów.

## Zawartość repozytorium

| Katalog | Zawartość |
| --- | --- |
| [PCB/](PCB/) | Projekt płytki w wersji 1.3: schematy i PCB KiCad, lokalne biblioteki, lista elementów BOM, Gerbery do produkcji. |
| [Obudowa/](Obudowa/) | Obudowa do PCB v1.3 z miejscem na Shelly PM Mini Gen3. Projekt SolidCraft z dwoma wariantami podstawy i trzema wariantami pokrywy oraz pliki do druku. |
| [ESPHome/](ESPHome/) | Konfiguracja sterownika, lokalny panel WWW i wzór pliku z danymi dostępowymi. |
| [HomeAssistant/](HomeAssistant/) | Karta sterowania i wykresy Home Assistant, sensory sprawności, automatyzacje testu filtrów i korekty bilansu oraz podkład graficzny karty. |
| [Venturi/](Venturi/) | Model zwężki Venturiego do pomiaru przepływu powietrza: projekt FreeCAD i eksporty STEP obu części. |

Opis plików i instrukcję otwarcia projektu elektroniki zawiera [PCB/README.md](PCB/README.md). Przygotowanie konfiguracji i pliku sekretów opisano w [ESPHome/README.md](ESPHome/README.md). Sposób dodania karty do panelu opisano w [HomeAssistant/README.md](HomeAssistant/README.md).

## Licencja

Projekty PCB i mechaniki, dokumentacja i własne grafiki są udostępnione na licencji [CC BY-NC 4.0](LICENSES/CC-BY-NC-4.0.txt), a kod i konfiguracje YAML ESPHome oraz Home Assistant — na [PolyForm Noncommercial 1.0.0](LICENSES/PolyForm-Noncommercial-1.0.0.txt).

Możesz je kopiować, modyfikować i udostępniać do celów niekomercyjnych, na warunkach odpowiedniej licencji. Przy udostępnianiu zachowaj informację o autorze **Sauron**, nazwie **OpenReku**, [źródle projektu](https://github.com/Saur0o0n/OpenReku) i licencji; dla materiałów CC BY-NC oznacz również wprowadzone zmiany. Kod zawiera obowiązkową informację `Required Notice:`.

Zakres licencji i wyłączenia dotyczące cudzych materiałów określa [LICENSE](LICENSE). Wykorzystanie komercyjne wykraczające poza udzielone licencje wymaga osobnej zgody właścicieli praw.
