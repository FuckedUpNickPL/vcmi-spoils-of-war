> ARCHIWUM. Projekt wycofany. Obowiązuje ASSETS.md oraz TEST_PLAN.md.

# Castle • plan pilotażu

## Jak czytać pliki

- anchors.png oraz SVG to techniczna siatka 800×600 w skali 1×. Legenda zajmuje dół schematu. Nie wyznacza granicy obrazu tła. Otwarcie preview.html po wypakowaniu pozwala lokalnie wybrać zrzut i przełączać overlay.svg. Nic nie jest przesyłane. Początek w lewym górnym rogu miasta, bez ram okna i czarnych pasów.
- castle_layers.json zawiera 38 rekordów z config/factions/castle.json, także stany alternatywne. order.csv porządkuje warstwy według Z. pilot.csv przypisuje stanom pilota wskazane DEF, obszary, obrysy i klatki źródłowe menu. files.csv obejmuje miniatury. Pełne ścieżki 30 zasobów panoramy są w głównym manifeście.
- VCMI składa scenę na żywo. TBCSBACK.bmp jest tłem, TOWNSCRN jest dolnym panelem od y równego wysokości tła. Sama panorama nie jest pełnym zrzutem. Zrzut 800×600 jest roboczym odniesieniem całego okna. Rzeczywiste wymiary obu części, płócien DEF i przycięć są do odczytu z LOD.

## Sześć miejsc i dziesięć stanów

| Kod | Wariant | Wzorzec | X / Y / Z | Maska / obrys | Klatka HALLCSTL |
|---|---|---|---|---|---:|
| A | Pałac Królewski | TBCSHAL4 | 0 / 154 / 1 | TZCSH401 / TOCSH401 | 13 |
| B | Centrum Handlowe | TBCSMARK | 413 / 264 / 0 | TZCSMRK1 / TOCSMRK1 | 14 |
| C | Królewskie Koszary | TBCSUP_3 | 176 / 85 / 0 | TZCSSWD2 / TOCSSWD2 | 40 |
| D | Akademia I–III | nowa | 208 / 8 / −3 | trzy nowe pary | nowe |
| E | Siedlisko i dwie rozbudowy | TBCSUP_6 | 303 / 0 / −2 | TZCSANG2 / TOCSANG2 | 43 |
| F | Wielka Cytadela | TBCSCAS3 | 478 / 37 / −5 | TZCSCAS3 / TOCSCAS3 | 9 |

**Wykonalność**. CBuilding::getBase i getDistance oraz CCastleBuildings::recreate grupują struktury według korzenia ulepszeń i pokazują najdalszy zbudowany etap. Dodać nowe końce łańcuchów, zachować oryginalne ID, koszty, starsze grafiki i zachowanie ekranów poniżej nowych progów. Widok oraz logika budynku wymagają osobnej integracji. Dla Koszar proponujemy ulepszone Koszary krzyżowców z poziomu IV. Ich kliknięcie musi nadal prowadzić do rekrutacji. Dla Akademii konieczna będzie nowa obsługa kliknięcia. W przypadku Siedliska ścieżka graficzna następuje po obu dotychczasowych wariantach VII, a gra zachowuje jedną pulę VII/VIII. Kolejne etapy są stanami budowy, nie klatkami czasowymi. Wielka Cytadela rozwija Zamek, nie pośredni poziom Cytadela. Mury i grafiki pola walki pozostają poza tym pilotażem.

**Akademia**. Propozycja obszaru półotwartego [208,288) × [8,76), 80×68 px, z −3. Prawa krawędź leży 15 px przed początkiem Portalu Chwały, dolna 9 px nad kotwicą ulepszonych Koszar. Ryzyko stanowią szerokie warstwy ulepszonych gryfów i ich przyrostu od (76,35) oraz tło. Nie ma tam innej kotwicy, lecz to nie dowodzi braku kolizji. Skrypt testuje cały prostokąt względem sumy źródłowych masek. Przy kolizji szuka najbliższego obszaru z 2 px luzu, jeśli rozpozna wszystkie maski. Wynik clear dotyczy tylko zbadanych TZCS. Wymaga jeszcze oceny wizualnej wszystkich klatek, skonfigurowanych modów i zasłaniania nieklikalnych detali. Nie zatwierdzać umiejscowienia przed pomiarem.

## Renderowanie i kadry

1. X/Y oznaczają początek pełnego płótna. Z rośnie od tyłu do przodu. Przy równym Z porównanie nie rozstrzyga kolejności. Unikać przecięcia aktywnych masek na tej samej głębokości. Nie rysować wszystkich 38 warstw naraz. Sprawdzić także stan statku, Graala i przyrostu gryfów.
2. Wzorzec każdej klatki PNG RGBA 8 bitów na kanał, pełne płótno, bez przycinania przezroczystych marginesów. Przekazywać pliki w folderze roboczym o nazwie ID budynku jako frame_000.png, frame_001.png itd. W raporcie crop to X, Y, szerokość i wysokość wewnątrz canvas. Wymiar DEF i rozmiar przycięcia mogą się różnić.
3. Kontrakt podstawowy przewiduje jeden pełny kadr 000 na stan. Każda scena może być statyczna. Jeśli kontynuujemy animację źródłową, zachować liczbę i fazę po odczycie DEF. CShowableAnim::BASE rysuje bazę pod animacją. Kolejne klatki zawierają tylko zmienne elementy bez powielania cieni. Interwał 150 ms. Nie tworzyć osobnych klatek budowy i podświetlenia. Stocznia i statek w Zamku mają specjalny wybór kadru według fosy, pozostawić bez zmian.
4. Dla każdego stanu przygotować osobną parę PNG w tej samej geometrii co pełny kadr. area to bryła klikalna bez otoczenia i cienia, wnętrze białe alfa 255, reszta alfa 0. W SDL piksel o alfa poniżej 128 lub RGB 0,255,255 jest przezroczysty. border to cienki, paletowy kontur na przezroczystym tle do zmiany koloru przez silnik. Nie wmalowywać go w DEF. Maska nie powinna migotać z flagą ani dymem.
5. Oryginalny podgląd po otrzymaniu materiałów wymaga złożenia odpowiedniego stanu tła, warstw, panelu i ikon. Widok referencyjny z rzeczywistej gry zapewni także aktualną konfigurację UI.

## Menu budowy

Plik hall.png pokazuje propozycję rozmieszczenia. CHallInterface tworzy pole 154×92, pozycja ikony to (+2,+2), belka od y=73. Pole do rysowania 150×70 należy porównać z klatką HALLCSTL.DEF przed produkcją. Bez podpisów, cen, znaczników stanu i ramek. Nie nadpisywać klatek rodziców. Nowe klatki wiążemy z nowymi ID budynków w animacji buildingsIcons. Dane budynków i kolejność hallSlots wymagają osobnych zmian.

W oryginale marketplace i resourceSilo mają wspólne pole, choć Silos jest zależnością, a nie ulepszeniem wizualnym. Propozycja przenosi Silos do czwartego pola trzeciego wiersza, a Akademię do trzeciego. Układ 4/3/4/4/3 mieści się na 800×600. Kod wybiera pierwszy niezbudowany normalny budynek w polu. Wspólne pole dla niezależnych gałęzi mogłoby blokować budowę.

## Rozszerzenie do 15 frakcji

W konfiguracjach Castle, Rampart, Tower, Inferno, Necropolis, Dungeon, Stronghold, Fortress i Conflux potwierdzono nazwy capitol, marketplace, castle, dwellingUpLvl4 i dwellingUpLvl7. Poziom IV jest propozycją tylko dla Castle. Dla pozostałych należy wskazać odpowiednik Koszar. Każde miasto ma własne współrzędne, tło, obrysy, menu i ID. Silnik pozwala konfigurować kolejne frakcje. Skład sześciu pozostałych aktywnych miast nie jest obecnie znany. Dla każdego sprawdzić korzeń ulepszeń, wolne pola, rozmiar tła, konflikt z modami oraz istnienie VIII. Brak odpowiednika VIII wyłącza przypisanie Siedliska. Nie zakładać automatycznie 150 gotowych wariantów.

Plik hall_proposal.json podaje proponowane grupowanie pól i prostokąty ikon [x,y,w,h] w oknie 800×600. Wspólny prostokąt w obrębie łańcucha jest zamierzony. To plan integracji. Nie kopiować bezpośrednio do moda.
