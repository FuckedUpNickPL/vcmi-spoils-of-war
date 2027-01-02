# Miasta i Akademia • plan integracji

Obowiązuje ponowne wykorzystanie oryginałów. Etap jest osobnym zakupem. Odczytywać grafikę, maskę, obrys, pozycję i klatkę ikony z bieżącej konfiguracji budynku bazowego po zastosowaniu modów. Zachować akcję podstawową. Nie umieszczać nowej warstwy w panoramie. W panelu rozwoju podać nazwę, opis, poziom, aktywne efekty i koszt kolejnego etapu. Nazwy i ceny są w cfg::stages. Brak przypisania blokuje powiązanie do weryfikacji.

## Dane i wyjątki

generated/towns.json obejmuje 22 warianty konfiguracji. towns.py czyta katalog źródeł 1.7.3 i osobny katalog fragmentów town, structures, buildings, faction nazwanych np. cove-town.json. Zachować prefiks wariantu dla każdej grupy. Publiczne źródła vcmi-mods na GitHubie:

- horn-of-the-abyss 5bb6802229e73ac642bcf951b9327f3b8b254215 (cove, factory, bulwark)
- grove abd472fbc949c2592ea0e42aa067dc970a6d0a83
- highlands-town 67a831569d14f86e918ecdbc9e5e8339dd756657 (highlands, historyczne bastille oraz bastille-old)
- refugee-town 0ebee63deee4112527c6636d8ba1030bf3f5db4b (refugee)

Lokalne klucze budynków potwierdzono w buildings i structures. Aktywność submodów, zakres nazw oraz końcowe nadpisania wymagają weryfikacji w instalacji. barracksProposal podaje kandydata z nazwami jednostek. null oznacza brak automatycznego wyboru. Dla Factory (Serpentarium i Gantry) oraz Highlands Heritage i Modern sprawdzić powiązania rekrutacji dodatkowej gałęzi. Proponujemy jedno logiczne ulepszenie przypisane do właściwej linii VII ze zweryfikowanym VIII. Sam numer slotu nie dowodzi poziomu jednostki.

## Gildia

CMageGuildScreen w client/windows/CCastleInterface.cpp ma pasek (7,556,737,18) i wyjście od (748,556). Propozycja wydziela 240 px od x=504 na nazwę, pozostawia 493 px na status i 4 px przerwy. Skrócenie wymaga testu długich tekstów. Oddzielny odbiornik LCLICK, SHOW_POPUP i HOVER pozostaje aktywny także przy szarej etykiecie. LRClickableAreaWText i Scroll pokazują mechanizm. Nie wyłączać przycisku. W razie kolizji użyć osobnej natywnej zakładki.

Próba HTML korzysta z TPTHBAR z archiwum użytkownika i współrzędnych Tower V. Prostokąty zaklęć są poglądowe. Do wiernej rekonstrukcji potrzebne TPMAGE, TPMAGETW, TPMAGECS, TPMAGES, TPMAGE1 i SPELLSCR. Test przeglądarkowy obejmuje 4 stany, mysz, Enter, Escape i DPR 1/1,25/1,5. Nie mierzy skalowania VCMI.

## Bramki przed wydaniem

- Sprawdzone izolowane reguły kolejności 10 etapów, ceny Akademii, niezależność Gildii I–V, ograniczenie VIII, 85/95%, cykle, odrzucanie transakcji i serializacja pamięciowa. Sprawdzić jeszcze odczyt starych zapisów z zerowymi etapami oraz wielokrotny zapis i przejęcie miasta w rozgrywce.
- W kliencie sprawdzić wszystkie etapy PL/EN na wszystkich aktywnych wariantach, cenę i wymagania, poprzednie akcje, zachowanie panoramy i celów kliknięcia. Porównać granice zwojów, okna, statusu i wyjścia przy maksymalnej Gildii i premiach, natywnie oraz po skalowaniu. Sprawdzić nawigację, dymki i klawiaturę.
- Okno operacji musi pokazać stosy, liczbę, dozwolone cele i przyczyny odmowy, wartości AI, premie, koszt i saldo. Przeliczać na serwerze z aktualnych jednostek po modach, potwierdzać atomowo. Testować zmianę zasobów, uprawnień, miejsca i armii między ofertą i zakupem, powtórzenie pakietu, anulowanie, AI i multiplayer.
- Uruchomić regresję v0.6, WoG i HotA oraz testy na macOS Intel przed DMG. Nie modyfikować oryginałów modów.
