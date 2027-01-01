# Audyt techniczny Kingdom Evolution

## Baza i kompatybilność

VCMI 1.7.3 d9c2c7e. Zweryfikowany [run 53173385425](https://github.com/FuckedUpNickPL/vcmi-spoils-of-war/actions/runs/53173385425) dla bab6fcb. Następny commit f3f741a zmienił wyłącznie dokumentację i testy. Lokalny DMG v0.6 ma SHA-256 2fff13682c6f4fd13b0e08ca58648f4d4335ae7338dd495da64fb03b64eb2a14. Worktree clean i vcmi to nieśledzone drzewa upstream, pozostawione poza zmianami. Regresja uruchomiona w nowym drzewie base07. Istniejący workflow Intel ograniczony do v0.6. Dla 0.7 pozostawić macos-15-intel, Xcode 16.2, Conan, x86_64, deployment 12.0, Discord OFF, parallel 3 i CPack DragNDrop. Przed aktywacją sprawdzić dostępność darmowego runnera.

- Kod v0.6 używa ID bohatera do tłumaczenia imienia i źródła portretu zapisanych przed walką. BattleResultProcessor konsumuje stawkę przed transferem, CGameHandler konsumuje wpis o eliminacji. Nie dotykać ścieżki oblężeń. Podstawowe limity zgodne z pakietem.
- Utopie v0.6 mają do czterech stosów, ziarno ustalane przy wizycie, wybór przy walce. AI przy braku przewagi po wejściu wybiera klasyczną ×1. CCreatureSet zapisuje ocalałe stosy, Capture rodzaj, ziarno, kolor i próg, initialGuards początek walki. Włączenie WoG zmienia budżety ewolucyjne wraz z AI value, więc nie przeliczać straży już zapisanej. !utopia pozostaje zbiorcze.
- Legacy 173001, 173002 i 173003. Nie podniesiono jeszcze CURRENT. Docelowo osobna bramka hasFeature przy dodawaniu stanu 0.7 i wartości puste dla starszych danych. Nie usuwać starych ID Artylerii i Balistyki, zachować odwołania modów. ActiveModsInSaveList wykrywa różnice modów przed odczytem. Osobny profil i kopie zapisów są konieczne do prób. Mod obowiązkowy dla całego silnika mógłby uniemożliwić odczyt starych zapisów, dlatego integracja WoG musi być opcjonalna.

## Publiczne źródła i ryzyka

Badano gałęzie vcmi-1.7, bez instalowania zawartości. Minimalna wersja z manifestu nie potwierdza wspólnej rozgrywki.

| Źródło | Wynik |
|---|---|
| [WoG](https://github.com/vcmi-mods/wake-of-gods/tree/88498d50993a518b56e538b632101749708850d0) 9.1.82 | Min. 1.7.0. wake-of-gods.level8units:magicWand ma 9 SPECIAL_UPGRADE dokładnie zgodnych z catalog.json. Odrębny wake-of-gods.creatures:gorynych ma poziom 7 i AI 5931, dracolich poziom 10 i AI 55000. Nie włączać ich do Akademii jako domyślnych VIII. |
| [HotA](https://github.com/vcmi-mods/horn-of-the-abyss/tree/5bb6802229e73ac642bcf951b9327f3b8b254215) 1.8.005 | Min. 1.7.3. Znaleziono 13 nakładających się podmodów umiejętności, w tym artillery, ballistics, firstAid, estates, sorcery, logistics. Potrzebne sprawdzanie aktywnych bonusów przed dodaniem modyfikatorów. |
| [Tarnum](https://github.com/vcmi-mods/tarnum/tree/68d310c24b3865896d764aa1a0bb3dd1c009c076) 1.3.0 | Min. 1.7.0. tarnum:tarnumRanger ma specjalizację Sharpshooters. Portrety Chronicles w core nie są identyfikatorami bohaterów. |
| [Reworked Commanders](https://github.com/vcmi-mods/reworked-commanders/tree/ebdad64a6a23d911e8f5f063fb9ac20cb70a4445) 1.28 | Min. 1.7.0. Występuje ogreBallista. Oddzielić maszyny od jednostek i zapytań awansu dowódców. |
| [Fused Artifacts](https://github.com/vcmi-mods/fused-artifacts/tree/83863b9d82395f210a547585373d36f7dcacd19b) 1.1.4 | Min. 1.7.0. Własne warianty HotA. Stosować odrębne ID, sprawdzać sloty blokowane i bonusy części po złożeniu. |

W core config/heroes/special.json Gelu i Dracon korzystają z SPECIAL_UPGRADE, Mutare i Mutare Drake z ograniczenia DRAGON_NATURE. Adrienne ma ekspercki ogień, Kilgor i Xeron ograniczenia stworzeń. Isra i Vidomina są związane z nekromancją, Solmyr i Luna z zaklęciami. Żadna z tych cech nie uzasadnia automatycznego zajęcia nabytej specjalizacji.

## Miejsca integracji

| Obszar | Sprawdzone ograniczenie i plan |
|---|---|
| Jednostki | Nakładka prototypowa zmienia klucze w namespace WoG przez zależność, bez edycji modów. Wartości statystyczne pochodzą z BALANCE_V07.json. AI w ai-candidates.json to model względny, pierwiastek ze stosunku iloczynów HP, sumy obrażeń, A+20, D+20 i szybkości+10 razy oryginalne AI. To hipoteza testowa. Nie uwzględnia zdolności. Nie wydawać przed symulacjami. |
| Feniks i hydra | lib/CStack.cpp używa liczby początkowej, zaokrąglenia losowego, rebirthSpecial i casts.use(). WoG ma CASTS 1 i REBIRTH 100. W prototypie podmieniono wartość w istniejącym kluczu. Gwarantowane dokładne zaokrąglenie oraz 75% zestawu wymagają osobnej obsługi. BattleFlowProcessor leczy standardowo tylko ostatnią jednostkę. Prototyp wycisza płaskie 40 HP hydry i generowanie klejnotów, co bez adapterów serwera jest niekompletne. |
| Pozostałe efekty | Anioł ma dwa rzuty i moc 100, prototyp zwiększa moc do 125. Krwawy smok ma drenaż 40 i wiek 50, prototyp zmienia drenaż na 50 i dodaje blokadę kontrataku. Baron ma petryfikację 50. Behemot ma FLYING, dwa dodatkowe kontrataki i redukcję obrony 100. Władca gromów ma dodatkowy atak, thunderbolt i airShield. Dodatkowe efekty wymagają pracy w CBattleInfoCallback, DamageCalculator i BattleFlowProcessor. |
| Ulepszenia | CGHeroInstance korzysta z SPECIAL_UPGRADE. UpgradeInfo::addUpgrade skaluje wszystkie zasoby i obcina cenę sztuki, CGameHandler::upgradeCreature mnoży przez ilość. Nie używać istniejącego mnożnika do zniżki wyłącznie w złocie. Wyliczać ponownie przy zatwierdzeniu po stronie serwera. Akademia potrzebuje odrębnej transakcji i walidacji właściciela, slotów, wersji armii i taryfy. |
| Miasta | CGTownInstance::getGrowthInfo i dailyIncome, NewTurnProcessor i SetAvailableCreatures. Wspólna pula ostatniego poziomu wymaga dodania wariantu rekrutacji, nie trzeciego naliczenia. Tylko jeden Pałac przy rozliczeniu gracza. Dochód kryształów agregować raz na granicy tygodnia, bez wywołań przy transferze. |
| Bohater i UI | Adapter odczytuje poziom i eksperckie umiejętności z CGHeroInstance niezależnie od klasy bohatera. Osobny stan nabytej ścieżki. Po awansie jedno zapytanie po zamknięciu kolejki, bez interakcji dla AI. Liczniki rund dotyczą tylko akcji aktywnych, nie wait lub kontrataków. Wspólny budżet many i oczyszczeń. Powtórzyć testy na replay i po odczycie. |
| Grafiki | CHeroWindow, CExchangeWindow, CHallInterface, schematy skill i artifact. Wymiary oraz zależności w ASSETS.md. Brak plików finalnych i potwierdzonych licencji nowych grafik. |
