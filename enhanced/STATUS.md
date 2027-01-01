# VCMI Enhanced v0.6 Intel

[Build 53173385425](https://github.com/FuckedUpNickPL/vcmi-spoils-of-war/actions/runs/53173385425) z bab6fcb67d95421a0012d80b131a0b3f4b166100 zakończył się sukcesem. [Artefakt 18417265548](https://github.com/FuckedUpNickPL/vcmi-spoils-of-war/actions/runs/53173385425/artifacts/18417265548) zawiera VCMI-1.7.3-Enhanced-v0.6-Intel.dmg. SHA-256 DMG na runnerze i po pobraniu wynosi 2fff13682c6f4fd13b0e08ca58648f4d4335ae7338dd495da64fb03b64eb2a14. ZIP zgodny z digestem GitHub. Sprawdzono lipo i vtool dla vcmiclient, vcmiserver, vcmieditor, vcmilauncher w zamontowanym obrazie. Wszystkie cztery mają x86_64 i minos 12.0.

## Zmiany

- Epic Balance dla wszystkich kolorów i AI. Bitwa daje maksymalnie 4+6 punktów procentowych i 50 000 złota. Eliminacja przenosi 25% każdego salda po zaokrągleniu w dół, do 250 000 złota i po 100 pozostałych zasobów. Obowiązuje pojemność zwycięzcy. Nadwyżka pozostaje u wyeliminowanego gracza.
- Identyfikator tekstu imienia i źródło portretu są kopiowane przed bitwą. Powiadomienia używają komponentów VCMI. Stawka naliczona i rzeczywista są prezentowane z dokładnością do 0,01 p.p. z obcięciem.
- [Składy, nagrody, budżety, opcjonalne mody](DRAGONS.md). Zapis 173003 zachowuje poziom i kolor z 173002, dodaje rodzaj, ziarno oraz początkową listę straży. Ocalałe stosy zapisuje natywny CCreatureSet. W 173002 wybrany poziom oznacza klasyczną straż. Starsze zdobycia bez poziomu pozostają bez przypisania. Nowe limity dotyczą kolejnych nagród. Brak migracji sald.

## Powtarzanie testów

Użyj czystego checkout vcmi/vcmi 1.7.3 w katalogu vcmi. Testy lokalne serializacji wymagają nagłówków Boost i TBB.

```sh
bash enhanced/check.sh vcmi
python3 validation/test_engine.py vcmi
cd vcmi
c++ -std=c++20 -I. -Ilib -Iinclude ../validation/serialization.cpp lib/serializer/CMemorySerializer.cpp -o /tmp/archive
/tmp/archive
```

- Lokalne testy C++17 oraz testy przed kompilacją w Actions przeszły. Na czysty tag nałożono łatki v0.1, v0.4 i v0.6 oraz wspólny nagłówek.
- Lokalne testy metod z atrapami przeszły dla 4 kombinacji człowiek/AI, 224 scenariuszy Utopii i 8000 składów chaotycznych. Sprawdzono też statystyki sztucznej mapy, 43 klucze w każdym języku i statycznie kolejność usuwania wpisów transferu.
- 540 przypadków CMemorySerializer przeszło dla układów pól 173001, 173002 i 173003. Test używa strumieni pamięci i wybranych pól. Nie otwiera pełnych plików gry.
- Testy rozszerzone i dokumentacja zostały zapisane po buildzie. Kod aplikacji jest ten sam.

## Testy na fizycznym MacBooku

Użyj kopii zapisów v0.1 i v0.4 z dotychczasowymi modami. Sprawdź historyczne zdobycia i rozpoczęte walki oraz brak okna startowego po wczytaniu. Na nowej mapie sprawdź komunikaty obu stron, oblężenie, odroczoną eliminację, anulowanie, porażkę, zapis i ponowne wejście, nagrodę oraz !utopia. Z osobnym profilem WoG sprawdź grafiki i walki, wyłączony mod przy wczytywaniu, tury AI, awans dowódcy i wydajność. Nie przeprowadzono rozgrywki v0.6 na Monterey ani testu rzeczywistego moda.
