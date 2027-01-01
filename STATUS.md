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
