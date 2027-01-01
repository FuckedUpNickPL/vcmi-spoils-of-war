# Enhanced v0.4 — build Intel gotowy do testów

Baza VCMI 1.7.3 d9c2c7e. W katalogu repozytorium wykonaj bash enhanced/check.sh vcmi na czystym checkout tagu w vcmi. Skrypt nakłada v0.1, następnie v04.patch i kopiuje wspólny nagłówek. Prototyp apply_v02.py jest pomijany.

Lokalnie przeszły oba testy C++17 i nakładanie łatek. Archive jest atrapą. Zapis 173002 dodaje poziom i kolor do CRewardableObject. Starsze zdobycia bez właściciela trafiają do osobnej kategorii w !utopia. AI wybiera wyższy poziom przy dwukrotnej przewadze wartości armii nad jego strażą. Brak legalnych artefaktów lub miejsca może zmniejszyć nagrodę.

Na Monterey sprawdzić wczytanie v0.1, początek mapy, oblężenie i odroczoną eliminację, powiadomienia z obu stron, przegraną i ponowny atak po zapisie, nagrody i !utopia dla ludzi i AI. Powtórzyć z polish-translation i reworked-commanders, w tym awans dowódcy. Nie przeprowadzono rozgrywki.

## Wyniki

[Build 53155438905](https://github.com/FuckedUpNickPL/vcmi-spoils-of-war/actions/runs/53155438905) z f1e93b067d35ab1d03d7c4d4b393f5dcf22ebf16 przeszedł na macos-15-intel. CPack utworzył [artefakt 18410651424](https://github.com/FuckedUpNickPL/vcmi-spoils-of-war/actions/runs/53155438905/artifacts/18410651424). lipo i vtool potwierdziły x86_64 i minos 12.0 dla vcmiclient, vcmiserver, vcmilauncher i vcmieditor w zamontowanym DMG. Sprawdzono sumę ZIP z GitHub. SHA-256 pliku VCMI-1.7.3-Enhanced-v0.4-Intel.dmg wynosi 00c3bd9b3ecef07df284099cd09ab0cd75937796e0b42a5498f71faa8df8f555.

Dodatkowe testy lokalne po nałożeniu obu łatek przeszły na Linuksie. Pierwszy test kompiluje metody serwera z atrapami wywołań silnika (transfery, powiadomienia, AI, ponowienie ataku, wybór zasobu, legalność i jednokrotność nagród). Drugi test używa CMemorySerializer z VCMI dla 90 kombinacji wersji, poziomu i właściciela. Wymaga nagłówków Boost i TBB.

```sh
python3 validation/test_engine.py vcmi
cd vcmi
c++ -std=c++20 -I. -Ilib -Iinclude ../validation/serialization.cpp lib/serializer/CMemorySerializer.cpp -o /tmp/archive
/tmp/archive
```

Testy dodane po kompilacji nie zmieniają kodu instalatora. Nie testowano pełnej sesji klient-serwer ani fizycznego MacBooka.
