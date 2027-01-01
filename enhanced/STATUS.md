# Enhanced v0.4 — kandydat do testów

Baza VCMI 1.7.3 d9c2c7e. W katalogu repozytorium wykonaj bash enhanced/check.sh vcmi na czystym checkout tagu w vcmi. Skrypt nakłada v0.1, następnie v04.patch i kopiuje wspólny nagłówek. Prototyp apply_v02.py jest pomijany.

Lokalnie przeszły oba testy C++17 i nakładanie łatek. Archive jest atrapą. Zapis 173002 dodaje poziom i kolor do CRewardableObject. Starsze zdobycia bez właściciela trafiają do osobnej kategorii w !utopia. AI wybiera wyższy poziom przy dwukrotnej przewadze wartości armii nad jego strażą. Brak legalnych artefaktów lub miejsca może zmniejszyć nagrodę.

Do potwierdzenia w Actions pozostaje build, DMG, lipo i minos. Na Monterey sprawdzić wczytanie v0.1, początek mapy, oblężenie i odroczoną eliminację, powiadomienia z obu stron, przegraną i ponowny atak po zapisie, nagrody i !utopia dla ludzi i AI. Powtórzyć z polish-translation i reworked-commanders, w tym awans dowódcy. Nie przeprowadzono rozgrywki.
