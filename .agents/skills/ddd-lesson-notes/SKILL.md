---
name: ddd-lesson-notes
description: Tworzenie szczegółowych notatek z lekcji kursu Domain Drivers (wzbogaconych o most do Blue Booka przez skill evans-blue-book oraz sekcję "Pigułka powtórkowa"), aktualizacja głównego dziennika nauki NOTATKI_Z_KURSU_DDD.md oraz automatyczny commit i push zmian do repozytorium notatek na GitHubie (eadrwlo/ddd-dd). ZAWSZE uruchamiaj to zadanie w tle za pomocą subagenta (invoke_subagent), aby główna rozmowa mogła natychmiast przejść do kolejnej lekcji lub quizu.
---

# Skill: Tworzenie notatek z lekcji Domain Drivers (`ddd-lesson-notes`)

## 1. Złota zasada wykonania (ZAWSZE W SUBAGENCIE!)
- **NIGDY nie wykonuj pisania rozbudowanej notatki z lekcji bezpośrednio w głównej konwersacji**, aby nie blokować czasu użytkownika.
- **ZAWSZE deleguj to zadanie w tle do subagenta** za pomocą narzędzia `invoke_subagent` (`TypeName: "self"`, `Model: "inherit"`), a w głównej konwersacji natychmiast przejdź do kolejnego kroku (np. kolejnego quizu lub dyskusji o następnej lekcji).

---

## 2. Struktura osobnej notatki z lekcji (`NOTATKA_MxxLyy_<Tytul>.md`)
Subagent tworzy plik w katalogu odpowiedniego modułu (np. `/home/user/Pulpit/My/DDD/Moduł 05 - Heurystyki Szukania Modeli/NOTATKA_M05L05_Heurystyka_Pivotal_Events.md`) według sprawdzonego wzorca z `NOTATKA_M05L02`, `NOTATKA_M05L03` i `NOTATKA_M05L04`:

1. **Nagłówek i Główna myśl lekcji:**
   - Powiązanie z mapą kursu (`DD_DomainDrivers_mapa.png`), prezentacją PDF oraz transkrypcją.
   - Zwięzłe podsumowanie celu lekcji (2–4 zdania).
2. **Część teoretyczna / Heurystyka krok po kroku (+ Most do *Blue Booka*):**
   - Definicje pojęć, mechanika działania heurystyki, tabele porównawcze, odniesienia do literatury (np. Gerald Weinberg, Meilir Page-Jones, Martin Fowler, Eric Evans).
   - **Integracja ze skillem [`evans-blue-book`](../evans-blue-book/SKILL.md) (`/home/user/Pulpit/My/DDD/.agents/skills/evans-blue-book/`):** Gdy lekcja dotyczy wzorców taktycznych, głębokich modeli lub architektury strategicznej DDD, sprawdź odpowiednie karty w `.agents/skills/evans-blue-book/cards/*.md` (i opcjonalnie dokładne cytaty w `source/chXX-*.md`, **nigdy nie czytaj surowego PDF-a książki!**) i dodaj zwięzłą ramkę lub podsekcję **„Most do *Blue Booka* Erica Evansa”** (kanoniczne nazwy wzorców, numery stron `[p. XX]`, podobieństwa oraz świadome różnice między ujęciem *Domain Drivers* a oryginałem z 2003 r.).
   - Konkretne przykłady z wykładu Sławka (np. Rezerwacja $\rightarrow$ Oferta $\rightarrow$ Zamówienie, B2B vs B2C vs Reklamacje).
3. **Część warsztatowa (Zastosowanie w `SmartSchedule`):**
   - Jak Sławek i Kuba nakładają tę heurystykę na tablicę Event Stormingu i mapę modeli `SmartSchedule`.
   - Jakie nowe modele powstają, które zostają rozbite, a które potwierdzone (oraz jak przekłada się to na kod w `/home/user/Pulpit/My/DDD/python`, jeśli dotyczy).
4. **Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi z lekcji):**
   - **WAŻNE:** W notatce **NIE zapisujemy błędnych wariantów A/B/C/D** z quizu!
   - Zapisujemy wyłącznie **7 ponumerowanych pytań wraz z pełną, merytoryczną, wytłuszczoną poprawną odpowiedzią** (wzorzec „Pytanie $\rightarrow$ **Odpowiedź:** ...”), aby służyły jako czysta pigułka wiedzy do szybkiej powtórki.

---

## 3. Aktualizacja głównego dziennika (`NOTATKI_Z_KURSU_DDD.md`)
Po utworzeniu osobnego pliku `NOTATKA_MxxLyy_<Tytul>.md`, ten sam subagent dopisuje zwięzłą sekcję podsumowującą lekcję w głównym pliku `/home/user/Pulpit/My/DDD/NOTATKI_Z_KURSU_DDD.md` wraz z klikalnym linkiem `file://` do pełnej notatki z lekcji (oraz do ewentualnych artefaktów lub plików kodu).

---

## 4. Automatyczny commit i push na GitHuba (OBOWIĄZKOWE)
Po zapisaniu notatki i aktualizacji `NOTATKI_Z_KURSU_DDD.md` **ZAWSZE** wypchnij zmiany do prywatnego repozytorium notatek (`git@github.com:eadrwlo/ddd-dd.git`), wykonując polecenia w katalogu głównym `/home/user/Pulpit/My/DDD` (**nigdy** w zagnieżdżonym repo `/home/user/Pulpit/My/DDD/python`!):

1. Sprawdź `git status --short` — upewnij się, że na liście są wyłącznie nowe/zmodyfikowane pliki z białej listy `.gitignore` (notatki, diagramy `.svg`, `NOTATKI_Z_KURSU_DDD.md`, skille).
2. Zacommituj i wypchnij:
   ```bash
   git add -A && git commit -m "Notatki MxxLyy: <krótki tytuł lekcji>" && git push origin main
   ```
   *(Dla notatek spoza konkretnej lekcji, np. `POWTORKA_*.md` lub `GRASP/*.md`, użyj analogicznego, zwięzłego komunikatu commitu.)*
3. W raporcie końcowym do głównego agenta podaj hash commitu i potwierdzenie, że `git push origin main` zakończył się sukcesem (a jeśli push się nie powiódł — zgłoś wyraźnie błąd).
