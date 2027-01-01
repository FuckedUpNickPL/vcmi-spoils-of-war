# VCMI 1.7.3 – Spoils of War (prototyp)

Oryginalna łatka do otwartego silnika VCMI 1.7.3, tag `1.7.3`, commit `d9c2c7e`. Nie zawiera danych, grafiki ani muzyki Heroes III. Kod dostępny na tych samych warunkach licencji co silnik VCMI (GNU GPL v2.0 lub nowszej).

**Status:** łatka sprawdzona względem plików źródłowych dokładnej wersji, test matematyczny zbudowany i uruchomiony na Linux x86_64. Pełnej kompilacji VCMI, uruchomienia gry na macOS i testów integracyjnych jeszcze nie wykonano. Workflow CI jest przygotowany, ale nie został uruchomiony w GitHub Actions.

## Reguły

- Przed bitwą pobierany jest maksymalny bieżący poziom i siła armii wszystkich aktywnych bohaterów (ludzie i AI). Siła armii to wbudowane w VCMI `getArmyStrength()` – suma AI values stworzeń – nie XP zwycięzcy i nie pozostałości po bitwie.
- Łup za pokonanego wrogiego bohatera wynosi do 15% aktualnie dostępnego złota jego gracza: do 6 punktów procentowych za poziom i do 9 za armię. Poziom 1 wnosi 0%. Wartości odniesienia mają minima: poziom 5 i 5000 AI value, aby jeden zwiadowca nie był porównywany do siebie i nie stawał się automatycznie wart 15%.
- Poziom i armia są zamrażane w benchmarku na starcie danego starcia. Kwota złota pochodzi ze skarbca w chwili zaakceptowanego, finalnego zakończenia walki. Porażka przez ucieczkę, kapitulację, remis, zwycięstwo nad neutralnymi i walka bez pokonanego bohatera nie wypłacają łupu za bitwę. Powtórzenie nie wypłaca dwa razy.
- Przy rzeczywistej eliminacji gracza po utracie wszystkich bohaterów i miast albo po 7 dniach bez miasta cała pozostała pula przechodzi do ostatniego uprawnionego przeciwnika, który zdobył ostatnie miasto lub pokonał ostatniego bohatera. Jeżeli nie ma ustalonego aktywnego przeciwnika, nie ma wypłaty. Tryb battle-only i zwycięstwa wynikające z niestandardowego warunku scenariusza nie uruchamiają dodatkowej konfiskaty na wszystkich przegranych.
- Łupy są transferem, nie kreacją pieniędzy. Obowiązuje istniejący limit zasobów silnika (1 mld złota). Gdy skarbiec zwycięzcy jest przy limicie, transfer jest ograniczany do wolnego miejsca.
- Progi i wagi w `server/battles/SpoilsOfWar.h` są roboczymi ustawieniami balansu, które można zmienić przed kompilacją.
- Informacja o wypłacie jest wyświetlana zwycięzcy kontrolowanemu przez człowieka w języku angielskim.

## Najlepszy sposób dla MacBook Air Intel, macOS 12.7.6, 8 GB RAM

Nie kompilujmy całego silnika na tym laptopie jako pierwszej opcji. VCMI 1.7.3 korzysta z prekompilowanych zależności dla Apple clang 16 / Xcode 16.2; starszy macOS może nie być w stanie ich wykorzystać do kompilacji. Przygotowany workflow buduje na runnerze Intel i ustawia target macOS 12.0, po czym pakuje DMG.

### Budowa w GitHub Actions

1. Załóż własne puste repozytorium na GitHub. Nie umieszczaj w nim danych Heroes III. Rozpakuj zawartość ZIP do katalogu repozytorium (z ukrytym katalogiem `.github`) i zatwierdź pliki. To repozytorium ma zawierać tylko łatkę i workflow, nie kopię instalacji gry.
2. W Actions wybierz **Build VCMI 1.7.3 Spoils of War (Intel Mac)** → **Run workflow**.
3. Po pomyślnym wykonaniu pobierz artefakt **VCMI-1.7.3-Spoils-of-War-Intel** i rozpakuj zawarty plik DMG.
4. Zachowaj oryginalną wersję VCMI.app; po skopiowaniu aplikacji z DMG do osobnego katalogu (np. ~/Applications/VCMI-Spoils) nie zastępuj VCMI.app. Program może wymagać standardowej zgody systemu dla lokalnie zbudowanej, nienotaryzowanej aplikacji. Nie wyłączaj Gatekeepera ani zabezpieczeń systemowych.

Workflow wymaga dostępności runnera `macos-15-intel`, Xcode 16.2 oraz oficjalnego archiwum Conan. W prywatnym repozytorium budowa może zużywać minuty GitHub Actions; repozytorium publiczne udostępnia kod łatki. Zdecyduj przed publikacją. Sam workflow nie wysyła DMG poza artefakt prywatnego/publicznego repozytorium.

### Zastosowanie łatki ręcznie

Tylko w nowym katalogu źródeł, nie w obecnej aplikacji:

```bash
git clone --branch 1.7.3 --recurse-submodules https://github.com/vcmi/vcmi.git vcmi-spoils
cd vcmi-spoils
git rev-parse --short=7 HEAD # oczekiwane d9c2c7e
git apply --check /sciezka/spoils-of-war-1.7.3.patch
git apply /sciezka/spoils-of-war-1.7.3.patch
```

Dalsza kompilacja według instrukcji z tagu:
- https://github.com/vcmi/vcmi/blob/1.7.3/docs/developers/Building_macOS.md
- https://github.com/vcmi/vcmi/blob/1.7.3/docs/developers/Conan.md

## Zapisy gry i bezpieczeństwo

Patch dodaje prywatną wersję formatu zapisu, aby pamiętać zdobywcę ostatniego miasta również po zapisaniu i wczytaniu. Kod przewiduje wczytywanie starszych zapisów z pustą historią zdobywców; do czasu testów należy jednak rozpocząć nową grę. Nowe zapisy z tej wersji nie powinny być traktowane jako kompatybilne z oryginalnym VCMI lub nowszymi wydaniami. Aplikacje mogą współdzielić katalog użytkownika VCMI, więc wykonaj kopię zapisów i używaj nowych nazw. W multiplayer wszyscy uczestnicy muszą korzystać z tej samej wersji.

## Plan testów integracyjnych

1. Zwycięstwo z wrogim bohaterem offline: suma złota obu stron nie zmienia się o łup; wartość wypłaty nie przekracza 15%.
2. Ten sam bohater z silniejszą/słabszą armią, wzrost siły innych bohaterów, wczesny zwiadowca.
3. Bitwa neutralna, remis, ucieczka, kapitulacja i replay: brak łupu za bitwę.
4. Ostateczne pokonanie wroga z 85 000 złota pozostałego po bitwie: transfer całych 85 000, jeśli zwycięzca ma wolne miejsce.
5. Ostatnie miasto, utrata ostatniego bohatera, siedem dni bez miasta i zapis/wczytanie pomiędzy zdarzeniami.
6. Gracze AI, oblężenie miasta, hot-seat, różna kolejność kolorów graczy.
7. Niezależny start oficjalnej wersji oraz weryfikacja nowej aplikacji na Monterey z Intel i 8 GB RAM.
