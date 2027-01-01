# Kontrakt przekazania grafik 0.7

[Manifest CSV](ASSETS_V07.csv) jest propozycją nazw przed produkcją. UTF-8, separator średnik, jeden wiersz na eksport. Kluczem jest ID i wariant. Wielkość liter w ścieżkach ma znaczenie. Nie rozpoczęto generowania ani licencjonowania. Zachować osobną warstwę źródłową i podać autora, źródło oraz zgodę na redystrybucję przy każdej partii.

| Grupa | Projekty | Eksporty |
|---|---:|---:|
| Artefakty frakcyjne i smocze | 27 + 9 + 4 + 1 | 123 |
| Nabyte specjalizacje | 10 | 20 |
| Inżynieria Wojenna | 3 | 12 |
| Rangi | 5 | 10 |
| Razem bazowe | 59 | 165 |
| Dodatkowe kadry budowy, propozycja | 10 na frakcję × 9 | 90 |

**Partia pierwsza po akceptacji nazw**. Jeden artefakt, jedna specjalizacja, jeden poziom Inżynierii oraz ranga piąta. Najpierw porównanie w natywnej skali, 125% i 150%. Zachować ciemny kontur, malowane światło, paletę frakcji, bez napisów i gradientów UI. Miniatury retuszować osobno. PNG sRGB RGBA, alfa prosta, bez matowego tła.

- Artefakt 44×44 według slotu TradePanels, 58×64 według schemas/artifact.json, mapa 64×32 według nagłówka WoG zart141.def. Do przygotowania DEF można dostarczyć pojedynczą klatkę PNG RGBA 64×32 z tą samą nazwą bazową. Finalny DEF paletowy, 256 indeksów, zarezerwować 0–7 dla przezroczystości i efektów silnika. Obiekt w prawym polu, cień po lewej. Osobny plik mapowy także dla kompletu z uwagi na wymagane graphics.map. Nie oznacza to losowego występowania kompletów na mapie.
- Specjalizacje 32×32 i 44×44 według UN32 i UN44. Dodatkowy obraz nie może zasłaniać wrodzonej specjalizacji. Inżynieria ma cztery warianty na poziom według schemas/skill.json.
- Gwiazdki stare złoto z delikatnym refleksem i subtelną krawędzią. Wyśrodkować na przezroczystym pasku 30×6 lub 50×10. To projekt nowej warstwy pod portretem. Wymaga próby przed seryjnym rysowaniem. Portret 58×64 pozostaje bez zmian.
- Budynki. CHallInterface używa pola 154×92, ikony od (2,2), belki od y=73. Proponowane pole rysunku 150×70. Każdy z 90 eksportów to osobna miniatura do złożenia w animację frakcji. Nie generować panoram, masek pola kliku, obwódek ani animacji do czasu ustalenia, czy budynki trafią do osobnego panelu, czy do panoram dziewięciu miast. W drugim przypadku rozmiar i punkt zaczepienia wynikną z miejsca na konkretnej panoramie.
- Zasoby jednostek WoG pozostają w modzie zależnym. Ewentualne nowe jednostki strzelców i magów wymagają dodatkowych portretów, animacji walki, ikon mapowych i animacji pocisków po wyborze źródeł. Nie są wliczone w 255 pozycji. Nie zamawiać zamienników dla natywnych ramek i powiadomień.

Polecenie `python3 kingdom/assets.py KATALOG` sprawdza kompletność i nagłówki pod ścieżkami z CSV. Nie sprawdza praw, poprawności dekodowania każdej klatki ani jakości wizualnej.
