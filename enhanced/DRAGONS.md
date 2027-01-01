# Smocze Utopie v0.6

Pierwszy atak otwiera kolejno wybór rodzaju, mnożnika i potwierdzenie. Liczby przy zielonym smoku w drugim oknie to mnożniki. Ostatnie okno pokazuje prawdziwe jednostki, ich liczby, sumę AI i nagrodę. Anulowanie nie ustala rodzaju ani trudności. Ziarno chaotycznej straży zostaje przy Utopii. Po rozpoczęciu walki zostaje wybrany skład. Kolejne ataki dotyczą ocalałych jednostek.

## Dodatkowe smoki

Bez modów dostępne są Klasyczna, Pradawna i Chaotyczna. Aby włączyć Ewolucyjną na nowej mapie, w osobnym profilu launchera VCMI 1.7.3 wybierz In the Wake of Gods w wydaniu dla 1.7 i włącz podmod 8th level units. Pozostaw wymagane zależności wskazane przez launcher. Inne zmiany włączone przez WoG mogą wpływać na balans poza Utopiami. Wrath of the Creators nie jest wymagany. Przed załadowaniem starszej gry wróć do jej zestawu modów. Zrób kopię zapisów. Brak lub wyłączenie wymaganego moda obsługuje ActiveModsInSaveList i ModIncompatibility. Nie zastępuj brakujących smoków innymi gatunkami.

Sprawdzono publiczne konfiguracje i listy plików. Nie uruchamiano tych modów w grze na Macu.

- [WoG 9.1.82](https://github.com/vcmi-mods/wake-of-gods/blob/vcmi-1.7/mod.json) deklaruje minimum 1.7.0. [8th level units 1.0](https://github.com/vcmi-mods/wake-of-gods/tree/vcmi-1.7/Mods/level8Units/content/config/creatures) zawiera poniższe jednostki. W drzewie podmoda są portrety BMP i animacje walki DEF. Nie potwierdzono praw do oddzielnej redystrybucji tych zasobów. DMG ich nie zawiera.
- [Wrath of the Creators 1.1.12](https://github.com/vcmi-mods/third-upgrades/tree/vcmi-1.7/third-upgrades) deklaruje minimum 1.6.1, CC BY-SA 4.0 i zależność wake-of-gods.level8units. Konfiguracje Rampart i Dungeon dodają ulepszenia złotych i czarnych smoków, korzystając z tych samych identyfikatorów. Instalacja całości zmienia też inne jednostki.

| Identyfikator | AI | Atak / obrona | PŻ | Szybkość | DEF |
|---|---:|---|---:|---:|---|
| wake-of-gods.level8units:bloodDragon | 15000 | 25 / 23 | 400 | 14 | zm154z |
| wake-of-gods.level8units:darknessDragon | 26000 | 33 / 33 | 600 | 15 | zm155z |
| wake-of-gods.level8units:diamondDragon | 25500 | 36 / 36 | 500 | 16 | zm151z |

Lista dopuszczonych identyfikatorów jest w enhanced/utopia_rules.h w funkcji admitted. Dodanie jednostki wymaga weryfikacji danych i ponownej kompilacji. Przy wizycie serwer filtruje zarejestrowane jednostki przez getDefaultAllowed, pełny klucz i dodatnią wartość AI. Nie ładuje dodatkowych grafik do samodzielnego katalogu ani nie skanuje dysku co turę. Koszt przeglądu jest liniowy względem liczby aktywnych jednostek. Nie zmierzono FPS ani RAM na MacBooku.

## Budżet i przykładowe składy

Silnik czyta getAIValue w trakcie gry. Wartości poniżej pochodzą z testu validation/test_engine.py z kontrolowanymi danymi. Mody, kolejność rejestracji, ziarno i implementacja rozkładu losowego mogą zmieniać wyniki. Przed walką odczytaj wartości z okna potwierdzenia.

- K oznacza zielone, czerwone, złote i czarne. W teście odpowiednio 4872, 4702, 8613 i 8721 AI.
- P oznacza fairieDragon, rustDragon, crystalDragon, azureDragon. W teście 19580, 26433, 39338 i 78845 AI.
- E oznacza krwawe, ciemności i diamentowe z powyższej tabeli.
- Ch to przykład z ziarnem 42 na Linuksie ze wszystkimi trzema jednostkami WoG. Kolejność to rdzawe, złote, diamentowe i krwawe.

| Rodzaj | ×1 | ×2 | ×4 | ×8 |
|---|---|---|---|---|
| K | 8/6/4/2 · 119082 | 16/12/8/4 · 238164 | 32/24/16/8 · 476328 | 64/48/32/16 · 952656 |
| P | 1/1/2/0 · 124689 | 1/1/1/2 · 243041 | 5/4/3/2 · 479336 | 12/8/7/3 · 958325 |
| E | 3/1/2 · 122000 | 4/3/4 · 240000 | 11/6/6 · 474000 | 21/12/13 · 958500 |
| Ch | 1/3/1/3 · 122772 | 2/7/2/5 · 239157 | 4/14/5/8 · 473814 | 9/27/9/17 · 954948 |

Zero oznacza pominięcie gatunku. Alternatywy dzielą budżet między dostępne gatunki i korygują resztę w granicach 80–110% klasycznej wartości. Nie powstają puste stosy. Brak sensownego składu powoduje komunikat. AI losuje dostępny rodzaj i szuka najwyższego poziomu z dwukrotną przewagą nad konkretnym składem. Jeśli żaden nie spełnia progu po wejściu na pole, stosuje Klasyczną ×1. AI value jest przybliżeniem. Efekty zaklęć i zdolności specjalnych wymagają oceny w rozgrywce. Nie dodano niesprawdzonych mnożników.

| Poziom | Złoto | Wybrany rzadki zasób | Artefakty | Min. relikty |
|---|---:|---:|---:|---:|
| ×1 | 40000 | 10 | 4 | 0 |
| ×2 | 65000 | 20 | 4 | 1 |
| ×4 | 110000 | 35 | 5 | 2 |
| ×8 | 180000 | 60 | 6 | 3 |

Nagroda jest wspólna dla każdego rodzaju. Ograniczenia mapy, brak miejsca i brak legalnych reliktów mają pierwszeństwo. Komenda !utopia pokazuje zliczenia zbiorcze. Nieznanych danych historycznych nie rozdziela między graczy ani rodzaje.
