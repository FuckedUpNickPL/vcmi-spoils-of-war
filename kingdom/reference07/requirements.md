# Kingdom Evolution 0.7 • przekazanie grafik

**Zakres** — 59 projektów bazowych i pilotaż Zamku. Paczka zawiera kontrakt i rysunki techniczne. Brakuje oryginalnych LOD Heroes III. Nie ma tu oryginalnego zrzutu miasta, warstw PNG, pikseli masek ani finalnych ilustracji. Żaden przykładowy rozmiar budynku nie zastępuje pomiaru źródła.

## Od czego zacząć w osobnym wątku

1. Wczytaj ASSET_MANIFEST.json. Filtruj po design, a następnie variant. Jedna tożsamość graficzna ma kilka eksportów. Pole id identyfikuje konkretny plik. Ścieżki są względne wobec Mods/. Nie zmieniaj wielkości liter. Użyj wskazanych ID do nazewnictwa także w plikach roboczych.
2. Pierwsza próbka po zatwierdzeniu nazw może obejmować ke07.artifact.seraphCrown, ke07.specialty.sky, ke07.skill.engineeringBasic oraz ke07.rank.5. Oceń każdy wariant osobno w skali 100%, 125% i 150%. Widok 100% jest rozstrzygający. Bez automatycznego skalowania całej serii.
3. Dla budynków zacznij od castle_reference/README.md. Wstrzymaj malowanie panoramy do uzyskania danych i sprawdzenia kolizji. Nie generuj pozostałych frakcji. Nie umieszczaj rysunków technicznych w grze.

| Grupa | Projekty | Warianty w pikselach | Pliki docelowe |
|---|---:|---|---:|
| Artefakty | 41 | 44×44, 58×64, DEF 64×32 | 123 |
| Specjalizacje | 10 | 32×32, 44×44 | 20 |
| Inżynieria Wojenna | 3 | 32×32, 44×44, 82×93, 58×64 | 12 |
| Rangi | 5 | 30×6 i 50×10, nowe paski UI | 10 |
| Castle • menu | 10 stanów | 150×70, przyjęte pole robocze | 10 |
| Castle • panorama | 10 stanów | DEF, obrys i maska dla każdego stanu | 30 |

**205 pozycji** obejmuje 165 eksportów bazowych i 40 dla Castle. Nie doliczono roboczych klatek PNG, plików źródłowych ani ewentualnych wariantów dodatkowych kampanii. Warianty specjalizacji, umiejętności i rang nie mają wersji mapowych. null w polach rozmiaru oznacza konieczność pomiaru, nigdy zgodę na dowolny wymiar. status awaiting_art oznacza ustalony format, proposed_layout lub pilot_canvas to propozycja techniczna. Kandydat Akademii nie ma jeszcze akceptacji.

## Standard wykonania

Malowana miniatura fantasy, czytelna sylwetka, ciemna krawędź, światło i materiały frakcji. Bez napisów, nowoczesnych gradientów i kopii ramek interfejsu. Każdy wariant trzymaj na osobnym płótnie. PNG sRGB RGBA 8 bitów na kanał, alfa prosta, brak białej lub czarnej obwódki po złożeniu na jasnym i ciemnym tle. Wyjątki paletowe opisano osobno. Unikaj czystego cyjanu #00FFFF w częściach widocznych. Nazwy PL/EN są metadanymi. Dołącz deklarację autora, pochodzenia i uprawnień do dystrybucji. Materiały z instalacji gry służą wyłącznie do prywatnego porównania.

## Co dostarczyć z MacBooka

W Finderze użyj ⇧⌘G i wklej `~/Library/Application Support/vcmi/Data/`. Dla własnego katalogu wybierz faktyczny katalog Data używany przez launcher. Zachowaj nazwy plików, także jeśli różnią się wielkością liter.

- **Najpierw** H3bitmap.lod i H3sprite.lod. Pierwszy zawiera obrazy tła, panelu i obszarów, drugi animacje DEF. Jeżeli są zainstalowane, dołącz także H3ab_bmp.lod i H3ab_spr.lod dla brakujących elementów z dodatku.
- W wersji lokalizowanej opcjonalnie H3pbitma.lod, h3abp_bm.lod i h3abp_sp.lod, jeśli występują. Standardowy config/filesystem.json 1.7.3 nie aktywuje H3psprit.lod. Nie potrzeba muzyki, filmów, map, zapisów ani całego katalogu VCMI.
- **Potrzebne do porównania z rzeczywistym interfejsem** — bezstratne PNG ekranu w pełni rozbudowanego Zamku bez kursora i nazw, tego samego miasta bez ulepszeń, menu budowy, profilu bohatera i listy bohaterów. Ustaw 800×600 i skalę 100%, jeśli dostępne. Zrzut Retina zostaw w oryginalnych pikselach, podaj skalę. Do podglądu HTML potrzebny jest obraz w skali logicznej 1×. Podaj, czy aktywne są mody wizualne.
- Dla 15 frakcji dołącz listę nazw i wersji aktywnych modów albo plik `~/Library/Application Support/vcmi/config/modSettings.json`. Dla sześciu dodatkowych miast potrzebne są również ich mod.json i konfiguracje wskazane w polu factions, wraz z aktywnymi nadpisaniami struktur. Na tym etapie wystarczą konfiguracje, bez paczek grafik innych miast.
- Jeżeli nie chcesz przesyłać całych archiwów, wystarczą własne wyeksportowane pliki z listy requested w castle_reference/castle_layers.json lub na początek raport i zrzuty. VCMI często podaje rozszerzenie BMP, a w LOD ten sam rdzeń występuje jako PCX. Zachowaj oryginalną nazwę. Sam raport nie zawiera pikseli do wycięcia PNG.

## Opcjonalny pomiar bez przesyłania archiwów

Rozpakuj ZIP. W Terminalu przejdź do katalogu castle_reference i wykonaj poniższe polecenie, jeśli masz Python 3.8 lub nowszy.

```sh
python3 measure_castle.py "$HOME/Library/Application Support/vcmi/Data"
```

Skrypt czyta lokalne nagłówki, indeksy i maski, bez sieci. Tworzy wyłącznie CASTLE_MEASUREMENTS.json w bieżącym katalogu. Przy ponowieniu przenieś poprzedni raport. Raport obejmuje pliki LOD, z pominięciem luźnych nadpisań modów. Wysyłając sam raport, dołącz zrzuty. Przetestowano sztuczne rekordy, nie rzeczywiste archiwa z tego Maca.

## Punkty odniesienia VCMI 1.7.3

Tag d9c2c7e. W katalogu config sprawdzono factions/castle.json, buildingsLibrary.json, filesystem.json, schemas/artifact.json, schemas/skill.json i widgets/adventureMap.json. W kodzie sprawdzono client/windows/CCastleInterface.cpp i .h, CHeroWindow.cpp, CExchangeWindow.cpp, client/adventureMap/CList.cpp, client/widgets/Images.cpp, client/renderSDL/SDLImage.cpp, lib/entities/building/CBuilding.cpp i lib/filesystem/CArchiveLoader.cpp. Zestawienie określa geometrię interfejsu, nie zastępuje pomiaru grafiki z konkretnego wydania gry.
