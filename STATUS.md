# Kingdom Evolution 0.7 — etap modułów

Gałąź enhanced-v0.7 z f3f741a. To stan rozwojowy, bez instalatora 0.7. [Audyt](kingdom/AUDIT.md) · [Decyzje](kingdom/DECISIONS.md) · [Kontrakt grafik](kingdom/ASSETS.md) · [Manifest](kingdom/ASSETS_V07.csv). Dokument enhanced/STATUS.md dotyczy zachowanej wersji 0.6.

## Wyniki

- Bazowy tag 1.7.3 z trzema łatkami v0.6. Testy ekonomii, cztery pary gracz/AI, 224 scenariusze Utopii i 8000 składów z atrapami, statystyki, 43 klucze na język, 540 przypadków wybranych pól CMemorySerializer przeszły. Brak fizycznej rozgrywki i pełnego odczytu pliku gry.
- Zatwierdzony BALANCE_V07.json zachowany bez zmian. Katalog 10 zestawów, 31 części, 10 ścieżek, 9 par i 10 budynków. Sprawdzono sumy 342500 / 165 / 165 / 100. Publiczne wejścia WoG przypięte sumami. Nakładka w generated/prototype jest niekompletna, nie instalować.
- Testy izolowane C++17 z UBSan obejmują progi, wybór ścieżki, uprawnienia, losowanie zastępcze, model transakcji Akademii, 117 cykli, napełnianie wspólnej puli, limity tygodniowe i dzienne, 100 rund, wspólny budżet leczenia i ogień. Wykryte dzielenie przez 1 zamiast 5 w produkcji kryształów poprawiono. C++20 sprawdza składnię adaptera i odczyt izolowanych liczników w CMemorySerializer VCMI.
- Nie podłączono modułów do działającego klienta ani serwera. Nie zmieniono CURRENT, kodu v0.6, mechaniki oblężeń ani workflow. Testy nie potwierdzają jeszcze skuteczności efektów w grze.

## Jak odtworzyć

Z katalogu repozytorium, z czystym tagiem 1.7.3 w katalogu vcmi, nagłówkami Boost i TBB, Python 3 i kompilatorem C++20. Skrypt check.sh modyfikuje checkout, stosować tylko raz. Ostatnie polecenie może pobrać 12 małych publicznych konfiguracji WoG do cache. Do samych testów reguł wystarczy bash kingdom/tests/run.sh bez argumentów.

```sh
bash enhanced/check.sh vcmi
python3 validation/test_engine.py vcmi
c++ -std=c++20 -Ivcmi -Ivcmi/lib -Ivcmi/include validation/serialization.cpp vcmi/lib/serializer/CMemorySerializer.cpp -o /tmp/baseline07
/tmp/baseline07
bash kingdom/tests/run.sh "$PWD/vcmi" /tmp/wog-config07
```

## Następne bramki

1. Zamknąć kartę decyzji i kontrakt grafik. Dokończyć walidację AI, zdolności, klasy i rejestrację artefaktów. Zweryfikować ładowanie nakładki w VCMI.
2. Zintegrować uprawnienia, transakcje, miasta, pełny zakres umiejętności i kolejkę. Dodać migrację i testy prawdziwych zapisów, AI, PL/EN oraz widoczności mapy.
3. Przyjąć oryginalne grafiki z licencjami, sprawdzić UI i rozgrywkę z modami. Dopiero po bramkach jeden workflow Intel i DMG, SHA-256 oraz próba na Monterey.

## Aktualizacja • ponowne użycie budynków

Wycofano osobne panoramy, miniatury i miejsce Akademii. Pozostaje 59 projektów i 165 eksportów. Generator reference07/build.py przyjmuje ścieżkę silnika oraz pusty katalog wynikowy. Nie umieszczać prywatnych grafik w repozytorium.

Sprawdzono klucze 9 miast bazowych i 6 dodatkowych w publicznych konfiguracjach. [Plan i wyjątki](kingdom/TEST_PLAN.md). Dodano model etapów, kosztów i wejścia przez Gildię, podgląd wartości AI oraz osobny prototyp HTML. Testy UBSan, składnia adaptera VCMI, izolowany zapis w pamięci i 12 prób interakcji HTML przeszły. Nie ma jeszcze połączenia modelu z oknami VCMI, siecią, AI i pełnymi zapisami. Rzadkie zasoby nadal do uzgodnienia. Nie wykonano kompilacji macOS.

## Podgląd zasobów i rangi

Przygotowano poza repozytorium prywatne porównania 12 ikon Inżynierii, 20 ikon specjalizacji oraz jednej tekstury star.png 10×10. Nowy kontrakt podglądu zastępuje dziesięć pasków w CSV układami dynamicznymi. 41 propozycji bazowych artefaktów do weryfikacji z lokalnymi modami. HeroPath::visibleStars obsługuje wyłącznie rozpoznaną nabytą specjalizację. Testy UBSan objęły wszystkie ścieżki i granice progów oraz puste i nieznane ID. Brak integracji graficznej i buildu.

## Podgląd 02

Zatwierdzono gwiazdkę i układ rang. Sprawdzono zgodność bajtową z poprzednią wersją. W prywatnym pakiecie VCMI_V07_Preview_02 odwrócono przekątną 12 ikon Inżynierii oraz zmiękczono granice symboli w 20 ikonach specjalizacji. Złożono 41 prób ikon ekwipunku 44×44 do oceny. Warianty mapowe i scenariuszowe artefaktów pozostają otwarte. Bez zmian balansu, instalacji i kompilacji.

## Decyzje po podglądzie 03

Zatwierdzono Inżynierię B (engineering_alt, odbicie lewo–prawo) oraz ikony 13 i 21 z wersji 03. Przed kolejnymi wizualizacjami omówić symbolikę kompletów, w szczególności 05, 09 i 25.

## Sloty kompletów

Proponowane miejsce wszystkich kompletów to boczne MISC. Bez zmiany slotów części. Do decyzji pozostaje blokowanie miejsc składników i rozkładanie. Kierunek ikon 05, 09, 25 zaakceptowany koncepcyjnie.

## Zatwierdzona fuzja

Wariant B dla 9 kompletów po 3 części i Serca Pradawnego Smoka z 4 części. Jeden MISC, bez blokad po składnikach i bez rozkładania. Generator sprawdza 31 unikalnych części i tworzy generated/fusion-recipes.json. To pola do połączenia z definicjami artefaktów. Pozostaje rejestracja i próba w grze, w tym pełny ekwipunek.

## Przegląd 04 i miejsce fuzji

Prywatna paczka 04 zawiera próby 05, 09 i 25. Pozostałe 38 ikon, Inżynieria B, specjalizacje i gwiazdka bez zmian. Czekają na ocenę przed wariantami mapowymi i premiami.

enhanced/v07-fusion.patch nakładać po v06 na drzewo silnika. Zakłada zakres kingdom-evolution. Dla fuzji z założonej części wybiera zwalniany MISC lub pierwszy wolny. Przy pełnym wyposażeniu bez zwalnianego MISC proponowane jest bezpieczne odrzucenie przed transakcją. Kliknięcie części w plecaku zachowuje mechanikę silnika. Sprawdzono git apply --check, składnię trzech jednostek C++20 i 32 układy miejsc na atrapie. Brak testu uruchomionej gry, integracji z workflow wydania i rejestracji kompletnych artefaktów. Otwarte decyzje zebrano w kingdom/DECISIONS.md.

## Integracja danych 65 • Wyżyny

16 trwałych receptur MISC, 49 części. Receptura Wyżyn zgodna z potwierdzeniem, opisy PL/EN 62–65 w katalogu. 7 wcześniejszych propozycji VIII w osobnym pliku, bez aktywacji. Referencja VCMI 1.7.3 to highlands-town 3.04 z gałęzi vcmi-1.7, wymaga hota.bulwark. Starsze rozpoznanie 3.06 dotyczy innej wersji. Według audytu Windows działa jedynie teren, nie miasto. Do sprawdzenia też Enklawa. Należy powiązać bramkę dostępności z profilem przed ładowaniem ofert, nagród i ścieżek.

Nidhogg_VIII.json zachowuje zatwierdzone parametry. Test izolowany Runy Kuźni i CMemorySerializer przeszedł. Brak podłączenia zdarzeń walki, zapisu pełnej gry i rejestracji jednostki. Pozostają AI value i fight value dla VIII, testy doświadczenia oraz wcześniejsze otwarte kwestie premii i slotów.

Prywatny eksport przez python3 kingdom/pack_assets.py Manifest_65.json katalog_61 katalog_z_Wyzyny VCMI_V07_Preview_04 nowy_katalog. Wejście mapowe przy progu alfa 128, indeks 0 przezroczysty, 1–7 zarezerwowane. 65 DEF i 163 PNG zweryfikowane poza silnikiem, bez budowania DMG.

## Zatwierdzenie 1 i 2
27 premii w catalog.json i reguły components.h. Tylko założone części, wspólne dla AI i gracza, bez kumulacji 18/20. Po trwałej fuzji obowiązuje efekt zestawu w jednym MISC. Bez rabatów i dostępu do VIII za pojedyncze części. Podłączenie do walki i identyfikacja rodzin jednostek w silniku pozostają otwarte.
Profil docelowy 15 miast w profile.json. VCMI07_Mac.command i check_profile.py sprawdzone na danych testowych Linux. Do sprawdzenia na Macu pozostają faktyczny profil, aliasy, domyślne podmody, zgodność Fused, dowódcy, machiny, ekonomia i alternatywne VIII. Bez pełnej kompilacji.

## Mac – audyt profilu default
410 manifestów, dwie aplikacje raportują 1.7.3. Profil obejmuje 15 miast. Do aktualizacji w osobnym profilu testowym WoG 9.1.77 → 9.1.82, Highlands 3.01 → 3.04 i Reworked Commanders 1.25 → 1.28. Wyłączyć hota.gamebalance.skills w profilu KE. Korekta wcześniejszej propozycji – manifest Reworked Commanders 1.28 (ebdad64a) wyklucza wake-of-gods.commanders, pozostawić standardowych dowódców wyłączonych jak na Macu. Skorygowano identyfikator WoG i filtrowanie ścieżek. Brak KE w skanie oczekiwany. Bez zmian instalacji, testu uruchomienia i weryfikacji zapisów.

## Profil testowy v0.7
Eksport osobnego presetu z wyłączonym HotA Skills i 13 podmodami. Dane Maca poza repozytorium. Lokalne testy reguł i regresji przeszły. Workflow GitHub Actions bez budowania gry.

## Integracja kompilacyjna z silnikiem
GitHub Actions odtwarza łatki v0.6 oraz v07-fusion na czystym d9c2c7e. Kontrola typów w ArtifactUtils, GameStatePackVisitor, CGameHandler i adapterze. Test serializatora dotyczy izolowanych danych Kingdom, nie rzeczywistych zapisów kampanii. Bez linkowania całej gry.

Sprawdzono lokalnie klienta i serwer na 1.7.3. Interfejs ukrywa niedostępne fuzje KE z wyposażenia. Test 32 układów slotów zachowuje równoległą propozycję spoza KE. Zapis i odczyt CMemorySerializer przeszły.

## Zatwierdzone A–C
49 składników, 16 fuzji MISC. Klasy MAJOR/RELIC, wartości 5000/10000 i sumy 15000/40000. W Utopii jedno zastąpienie z szansą 0/5/15/30%, najpierw zestaw potem część. Bank 20% bez smoków w modelu, do powiązania z listą obiektów. Testy rozkładu, walidacja 65 definicji, manifestu i 195 referencji, prywatny staging 228 grafik. Nadal wymagane efekty w grze, integracja pozostałych mechanik i testy zapisów przed DMG.

## Materiały PL i menu
Sprawdzono integralność pełnej paczki Księgi Królestw, 16 ilustracji odpowiada numerom kompletów, EPUB identyczny z osobnym załącznikiem. Przewodnik i krótki opis launchera odłożono lokalnie do przeglądu przed wydaniem. Teksty opisują zakres docelowy, a stan wdrożenia wynika z kodu i testów. ZIP menu i opisów przekracza limit transferu załącznika 32 MiB. Do sprawdzenia przede wszystkim statyczne tło RGB 800 × 600 i teksty lub manifest tej paczki.

Otrzymano KE07_Menu_PL.ora. Kompozyt 3200 × 2400 z trzema warstwami źródłowymi (ilustracja, tytuł, motto) wyeksportowano do PNG RGB 800 × 600. Prywatna paczka KE07_Menu_PL.zip zawiera opcjonalny motyw ke07-menu-pl dla WoG, z zależnością wake-of-gods.mainmenu i bez nakładki ACREDIT.SMK. Porównano polecenia przycisków i pozostałe ekrany z konfiguracją WoG 9.1.82. Manifest, plik obrazu i ZIP zweryfikowane. Test w launcherze Mac, w tym z lokalnym WoG 9.1.77, pozostaje otwarty. Dostarczony opis PL identyczny z wersją Księgi Królestw.

## Pakowanie v0.7 na GitHubie
Dystrybucja obejmuje statyczne menu PL, 65 artefaktów i ich 195 grafik, EPUB i opis PL. Skrypt zweryfikowano lokalnie, CI sprawdza pakowanie przy pushu. Workflow macOS Intel jest uruchamiany ręcznie i kontroluje zawartość DMG oraz x86_64 i minimum 12.0. Kod zawiera definicje, fuzję i nagrodę Utopii. Premie bojowe, pozostałe mechaniki Kingdom oraz pełny test zapisów i rozgrywki pozostają do integracji i weryfikacji. Nie zbudowano finalnego DMG.
