# Interfejs bohatera

files.csv zawiera 33 eksporty z nazwami i ścieżkami. Każdy PNG jest osobnym obrazem. Bez tekstu, klawiszy, ozdobnego panelu i obramowania oryginalnego UI.

| Zastosowanie | Wymiary 1× | Źródło |
|---|---|---|
| Specjalizacja w wymianie | 32×32 | CExchangeWindow, UN32 |
| Specjalizacja w profilu | 44×44 | CHeroWindow, UN44 |
| Inżynieria I, II, III | 32×32, 44×44, 82×93, 58×64 na poziom | config/schemas/skill.json, images.small, medium, large, scenarioBonus |
| Portret mały | 48×32 | GUIClasses, PortraitsSmall i siatka wyboru |
| Portret duży | 58×64 | CHeroOverview i obszar portretu CHeroWindow |

W bitmaps/ potwierdzono HPS 48×32 oraz HPL 58×64 dla 000KN i 129MK. Nie ma gwarantowanego pustego pasa wewnątrz wszystkich twarzy. Portrety modowe wymagają osobnego sprawdzenia. Nie nadpisywać wrodzonej specjalizacji. Nowa ikona wymaga dodatkowego elementu UI. Inżynieria ma zachować ten sam motyw na wszystkich poziomach, z rosnącą złożonością, rozpoznawalny na 32×32. Nie dodawać cyfr ani gwiazdek rangi do umiejętności.

## Rangi • wymagania dla nowej warstwy

Wyłącznie posiadacz aktywnej specjalizacji. Poziomy 15, 20, 25, 30, 40 odpowiadają 1–5 gwiazdkom. Użyć pięciu osobnych pasków w dwóch rozmiarach. Stare złoto, subtelna krawędź, pojedynczy delikatny refleks. Nie powielać portretów. Dla niższych rang wyśrodkować grupę, zachować rozmiar gwiazdy. W wersji 30×6 przeznaczyć na gwiazdę do 5×5, odstęp 1 px. W wersji 50×10 do 9×9, odstęp 1 px. Pole 1 px reszty może leżeć po prawej.

- **Profil**. CHeroWindow umieszcza obraz w (19,19), obszar kliknięcia (18,18,58,64), pierwszy rząd cech zaczyna się na y=109. Przy 58×64 pas między końcem obrazu i cechami ma 26 px. Propozycja (23,85,50,10) zostawia 2 px nad i 14 px pod paskiem. Sprawdzić dekoracje tła w PNG. Nie zajmować prostokąta portretu.
- **Lista w profilu**. CHeroSwitcher ma skok 54 px. Przy 32 px wysokości pozostają 22 px między obrazami. Propozycja lokalna względem obrazu (9,34,30,6). Sprawdzić zaznaczenie i ostatni wiersz.
- **Lista mapy przygody**. W adventureMap.json wiersz 62×32 i krok 32, obok ruch i mana. Wolnego miejsca pionowego jest 0 px. Nie kłaść gwiazdek na twarzy. Wariant nowego wiersza 40 px z paskiem (9,34) względem obrazu wymaga przeliczenia widocznej liczby pozycji i przewijania. Bez zmiany układu pokazywać rangę w dymku. Nie zwężać portretu w pionie.
- **Wymiana i informacja na mapie**. Nakładkę stosować tylko po sprawdzeniu miejsca. Brak odrębnych grafik. Nie pokazywać informacji o niewidocznych bohaterach.

portrait_layout.png to rysunek techniczny 4×. Wszystkie wartości liczbowe w plikach dotyczą 1×. Weryfikacja obejmuje obie skale listy, aktywny wiersz, skrajne pozycje, dowódców, oryginalne i modowe portrety.
