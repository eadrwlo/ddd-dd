---
name: sparkstyle-kursant
description: Twoje kursy i postęp na platformie SparkStyle przez API kursanta - kursy, postęp, nowe materiały, odznaki, wyniki quizów i notatki, tylko odczyt. Użyj, gdy kursant pyta o swoje kursy, co ma nowego do obejrzenia, jak mu idzie nauka albo o swoje notatki.
---

# SparkStyle dla kursanta

Ten skill to same adresy. Instrukcja żyje na serwerze platformy i zmienia się razem z nią.

1. Przy każdym użyciu pobierz https://edu2.devstyle.pl/llms.txt, przeczytaj sekcję „Dla kursanta” i idź za jej linkami. Nie zapisuj kopii instrukcji ani tego, co z nich wyczytasz - za każdym razem czytaj na świeżo.
2. Klucz kursant pobiera w profilu („Pobierz jako plik”, plik `sparkstyle-edu2.devstyle.pl-naglowek-kursant.txt`) i podaje ci ścieżkę do pobranego pliku na tym samym komputerze (nie załącza go do czatu - załącznik to klucz w rozmowie; gdy to zrobi, poproś o cofnięcie klucza i nowy). Przenieś go, bez otwierania, do pliku nagłówka: `(umask 077; mkdir -p ~/.config/sparkstyle/edu2.devstyle.pl && chmod 600 "<pobrany plik>" && mv "<pobrany plik>" ~/.config/sparkstyle/edu2.devstyle.pl/naglowek-kursant)` (`<pobrany plik>` = pełna ścieżka od kursanta, bez `~`). Plik nagłówka to `$HOME/.config/sparkstyle/edu2.devstyle.pl/naglowek-kursant` (jedna linia: nagłówek `Authorization` z kluczem). Używaj go tylko tak: `curl -s -H @$HOME/.config/sparkstyle/edu2.devstyle.pl/naglowek-kursant https://edu2.devstyle.pl/api/my/v1/...`. Klucz działa tylko w szkole, w której go założono; w innej szkole kursant zakłada osobny klucz, a plik ma jej host w ścieżce.
3. Nigdy nie wyświetlaj tego pliku ani klucza: bez `cat`, `less`, `grep`, edytora i kopiowania; nie wpisuj klucza w polecenie, czat, plik ani log i nie proś kursanta o wklejenie go. Gdy pliku nie ma albo API odpowiada 401, odeślij kursanta do https://edu2.devstyle.pl/docs/kursant/start.md (punkty 1 i 2).
4. API tylko czyta. Postęp, notatki i zakupy kursant zmienia sam w aplikacji.
