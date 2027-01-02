# Artefakty • 65 projektów

files.csv zawiera 195 plików. 45 części i 15 kompletów frakcyjnych, 4 części i jeden komplet smoczy. Poniżej kolejność motywów. Każdy komplet ma mieć osobną czytelną sylwetkę i zachować wspólny materiał z jego częściami.

| Zestaw | Części |
|---|---|
| Przymierze Niebios | Korona Serafinów • Miecz Niebios • Amulet Wiecznego Życia |
| Dziedzictwo Smoków | Korona Szmaragdów • Serce Złotego Smoka • Pierścień Pradawnego Lasu |
| Potęga Tytanów | Korona Burz • Berło Piorunów • Rdzeń Tytana |
| Władza Otchłani | Korona Piekieł • Ostrze Zagłady • Serce Demona |
| Pakt Nieśmiertelności | Korona Umarłych • Księga Wieczności • Amulet Dusz |
| Krew Smoczych Władców | Korona Czarnego Smoka • Krwawy Szpon • Serce Otchłani |
| Dziedzictwo Kolosów | Hełm Kolosa • Szpony Przodków • Pas Tytanicznej Siły |
| Tajemnica Bagien | Korona Hydry • Kieł Pradawnej Bestii • Amulet Bagien |
| Wieczny Płomień | Korona Ognia • Pióro Feniksa • Kryształ Odrodzenia |
| Serce Pradawnego Smoka | Oko Czarodziejskiego • Kieł Rdzawego • Łuska Kryształowego • Róg Błękitnego |
| Kompas Władcy Głębin | Igła Łowcy • Soczewka Głębin • Macka Krakena |
| Rdzeń Wiecznej Maszyny | Wirnik Świtu • Tłok Tytana • Cewa Mistrza |
| Róg Wiecznej Zimy | Cios Praojca • Ustnik Skalda • Gwóźdź Zmarzliny |
| Naszyjnik Krwawego Księżyca | Kieł Pajęczej Królowej • Łańcuch Łowczyni • Kamień Zaćmienia |
| Latarnia Wygnańców | Płomień Ocalonych • Kajdany Wyzwolonych • Kryształ Ostatniej Nadziei |
| Dziedzictwo Runicznych Królów | Korona Górskich Władców • Młot Pradawnej Kuźni • Serce Nidhogga |

## Eksport jednego projektu

1. **icon** — 44×44 px do graphics.image. Zostawić ok. 1–2 px przezroczystego marginesu wokół sylwetki. Jeden dominujący motyw, celowo retuszowany kontur, bez ramki ekwipunku.
2. **scenario** — 58×64 px do graphics.scenarioBonus. Więcej szczegółów i odrębne kadrowanie. To wybór premii scenariusza, nie dowolna ilustracja marketingowa. Silnik nie wymaga tu obrazu 82×93.
3. **map** — 64×32 px w grupie 0, jedna klatka. Płótno według zweryfikowanego wzorca WoG magicWand/zart141.def. Odpowiednik większej ikony HrArt141L.png ma 58×64. Są to referencje wymiarów, a nie dołączone grafiki. Obiekt w prawym polu 32×32, cień w lewo. Sprawdzić punkt zakotwiczenia na mapie. Grafik przekazuje mapowy PNG z kanałem alfa, np. seraphCrown_map.png. Integrator przygotowuje DEF o nazwie z manifestu. Paleta 256 kolorów, indeks 0 przezroczysty, 1–7 zarezerwowane dla efektów. Specjalnych indeksów nie używać do detali sylwetki.

Przykład dla Korony Serafinów pod Mods/kingdom-evolution/Content/
- Data/ke07/artifact/seraphCrown_icon.png
- Data/ke07/artifact/seraphCrown_scenario.png
- Sprites/ke07/artifact/seraphCrown_map.def

Schemat canvas.png pokazuje pola w powiększeniu 4×. Nie jest elementem moda. Wszystkie trzy warianty także dla kompletów wynikają z kontraktu graphics w config/schemas/artifact.json, bez decyzji o losowym umieszczaniu złożonych kompletów na mapie.
