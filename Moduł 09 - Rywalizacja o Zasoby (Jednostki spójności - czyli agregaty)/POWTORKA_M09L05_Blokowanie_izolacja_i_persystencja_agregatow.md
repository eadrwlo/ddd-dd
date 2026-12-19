# Powtórka M09L05 — Blokowanie, izolacja i persystencja agregatów

> Dokument podsumowuje 4 pytania powtórkowe przed quizem do lekcji **M09L05** wraz z doprecyzowaniem *write skew* na schemacie produkcyjnym (`systemuser`, `school`, `group`, `school_user`), weryfikacją merytoryczną wobec oficjalnej dokumentacji **PostgreSQL** oraz mostem do *Blue Booka* Erica Evansa (`evans-blue-book`).

---

## Spis treści
1. [Optimistic locking (`version`) a poziomy izolacji PostgreSQL](#1-optimistic-locking-version-a-poziomy-izolacji-postgresql)
2. [Doprecyzowanie: Write Skew na przykładzie `school` / `school_user` (slajdy 18–19)](#2-doprecyzowanie-write-skew-na-przykładzie-school--school_user-slajdy-1819)
3. [Pessimistic locking (`SELECT ... FOR UPDATE`) a poziomy izolacji PostgreSQL](#3-pessimistic-locking-select--for-update-a-poziomy-izolacji-postgresql)
4. [Czym właściwie jest agregat? Definicja Evansa vs Moduł 09](#4-czym-właściwie-jest-agregat-definicja-evansa-vs-moduł-09)
5. [Dlaczego `ProjectAllocations` używa JSON-a i jak zamodelować schemat szkoły?](#5-dlaczego-projectallocations-używa-json-a-i-jak-zamodelować-schemat-szkoły)
6. [Most do Evansa (*Blue Book*)](#6-most-do-evansa-blue-book)
7. [Pigułka powtórkowa (Q&A)](#7-pigułka-powtórkowa-qa)

---

## 1. Optimistic locking (`version`) a poziomy izolacji PostgreSQL

### Dwa różne mechanizmy na dwóch różnych poziomach

| Aspekt | **Poziomy izolacji** (`READ COMMITTED`, `REPEATABLE READ`, `SERIALIZABLE`) | **Optimistic locking** (kolumna `version`) |
|---|---|---|
| **Kto pilnuje** | Silnik bazy danych | Twoja aplikacja lub ORM (korzystając z atomowości `UPDATE`) |
| **Zakres czasowy** | **Jedna transakcja bazodanowa** | Dowolnie długi cykl „odczyt → decyzja → zapis”, nawet rozłożony na kilka requestów HTTP |
| **Co chroni** | Zależy od poziomu: co transakcja widzi i jakie anomalie baza zablokuje | Dokładnie **jeden wiersz**: „zapisz tylko wtedy, gdy nikt go nie zmienił od mojego odczytu” |

### Jak to działa na domyślnym `READ COMMITTED` w PostgreSQL

W PostgreSQL (MVCC) zwykły `SELECT` **nie zakłada żadnych blokad wierszowych** — odczyt nie blokuje zapisu, a zapis nie blokuje odczytu. Bez dodatkowej ochrony łatwo o *lost update*. Optimistic locking rozwiązuje ten problem za pomocą warunkowego `UPDATE`:

```sql
-- T1 i T2 równolegle czytają ten sam wiersz (brak blokady przy SELECT)
SELECT seats, version FROM school WHERE id = 1;   -- oba widzą: seats=10, version=7

-- T1 decyduje w aplikacji i zapisuje
UPDATE school SET seats = 11, version = 8 WHERE id = 1 AND version = 7;  -- 1 row ✅
COMMIT;

-- T2 też próbuje zapisać na podstawie starej wersji
UPDATE school SET seats = 11, version = 8 WHERE id = 1 AND version = 7;  -- 0 rows ❌
```

Kluczowy mechanizm PostgreSQL (oficjalna dokumentacja, *Section 13.2.1 Read Committed Isolation Level*):
- `UPDATE` zawsze zakłada krótką blokadę na modyfikowany wiersz, nawet w `READ COMMITTED`.
- Jeśli T1 trzyma blokadę, T2 czeka na jej `COMMIT` lub `ROLLBACK`.
- Gdy T1 zrobi `COMMIT`, PostgreSQL **ponownie ewaluuje warunek `WHERE` na najnowszej zatwierdzonej wersji wiersza**. Ponieważ teraz `version = 8`, warunek `WHERE id = 1 AND version = 7` nie jest spełniony — `UPDATE` zmienia **0 wierszy**.
- Aplikacja/ORM widzi 0 zmienionych wierszy i zgłasza konflikt (SQLAlchemy: `StaleDataError`, Hibernate: `OptimisticLockException`).

> [!NOTE] Korekta z review:
> W powyższym przykładzie SQL mechanizm `WHERE version = 7` działa dokładnie tak, jak opisano (T2 dostanie `0 rows`). Warto jednak pamiętać, że gdyby pominąć kolumnę `version` i wykonać samo `UPDATE school SET seats = 11 WHERE id = 1`, to na `READ COMMITTED` po commicie T1 warunek `id = 1` nadal byłby prawdziwy i T2 po cichu nadpisałaby zmianę T1 (*lost update*).

Właśnie dlatego optimistic locking **działa już na najsłabszym, domyślnym poziomie izolacji (`READ COMMITTED`)** — nie wymaga `REPEATABLE READ`.

W repozytorium `SmartSchedule` (branch `main`):
- automatyczne mapowanie `version_id_col` w SQLAlchemy znajduje się m.in. w [employee.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/resource/employee/employee.py#L22) oraz [project.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project.py#L23-L33),
- ręczną obsługę wersji w SQL widać w metodzie `save_checking_version` w [resource_availability_repository.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/availability/resource_availability_repository.py#L91).

### Gdzie wchodzą wyższe poziomy izolacji?

- **`REPEATABLE READ`** w PostgreSQL to *Snapshot Isolation*. Transakcja widzi spójny obraz bazy z momentu pierwszego polecenia (poza komendami kontrolnymi transakcji). Jeśli dwie transakcje próbują zmodyfikować **ten sam wiersz**, druga czeka na pierwszą, a po jej commicie dostaje błąd:
  `ERROR: could not serialize access due to concurrent update` (SQLSTATE `40001`).
  Chroni więc przed *lost update* wewnątrz jednej transakcji nawet bez kolumny `version`, ale:
  - nie chroni operacji wielorequestowych (np. otwarcie formularza GET → edycja przez 3 minuty → POST),
  - **nie chroni przed *write skew*** (gdy dwie transakcje czytają ten sam zbiór, ale zapisują *różne* wiersze).
- **`SERIALIZABLE`** w PostgreSQL wykorzystuje **SSI (*Serializable Snapshot Isolation*)**. Za pomocą nieblokujących blokad predykatowych (`SIREAD`) śledzi zależności odczyt–zapis między transakcjami i wykrywa anomalie serializacji (w tym *write skew*), przerywając jedną z transakcji błędem `could not serialize access due to read/write dependencies among transactions` (SQLSTATE `40001`). Wymaga jednak infrastruktury ponawiania (*retry*) w całej aplikacji.

### Powiązanie z lekcją M09L05

Kolumna `version` chroni **jeden wiersz**. Ponieważ agregat to jednostka spójności, chcemy, aby **każda** zmiana agregatu przechodziła przez modyfikację tego jednego wiersza (korzenia):
- **Agregat w 1 wierszu (np. JSONB):** każda zmiana wykonuje `UPDATE` tego wiersza, więc `version` podbija się automatycznie — konflikt jest zawsze wykrywany.
- **Agregat rozłożony na wiele tabel:** dwa wątki robią `INSERT` do tabeli podrzędnej, a wiersz korzenia pozostaje nietknięty. `version` korzenia nie rośnie, nie ma konfliktu zapisu na tym samym wierszu i pojawia się **write skew**.

---

## 2. Doprecyzowanie: Write Skew na przykładzie `school` / `school_user` (slajdy 18–19)

To, czy operacje dotyczą **tej samej tabeli** czy **różnych tabel**, nie ma znaczenia. Istota anomalii jest następująca:

> **Write skew:** dwie równoległe transakcje czytają **ten sam zbiór danych**, na podstawie którego sprawdzają regułę biznesową. Następnie każda z nich zapisuje **coś innego** (inny istniejący wiersz albo zupełnie nowy wiersz). Żaden pojedynczy wiersz nie jest modyfikowany przez obie transakcje naraz, więc ani `version`, ani `REPEATABLE READ` nie widzą konfliktu — a reguła i tak zostaje złamana.

Dla porównania: **lost update** występuje wtedy, gdy dwie transakcje zapisują **ten sam** wiersz.

### Przykład na Twoim schemacie: ta sama tabela, nowe wiersze

Reguła: *„w szkole nie może być więcej nauczycieli niż `teachers_max_seats`”*. Szkoła `id = 1` ma `teachers_max_seats = 5`, a w `school_user` jest już 4 nauczycieli. Dwóch administratorów równolegle dodaje po jednym nauczycielu (nawet na `REPEATABLE READ`):

```sql
-- T1 (admin Ania)                                -- T2 (admin Bartek)
BEGIN ISOLATION LEVEL REPEATABLE READ;           BEGIN ISOLATION LEVEL REPEATABLE READ;

SELECT count(*) FROM school_user                 SELECT count(*) FROM school_user
 WHERE school_id = 1 AND is_teacher;  -- 4        WHERE school_id = 1 AND is_teacher;  -- 4
-- aplikacja: 4 < 5, OK                          -- aplikacja: 4 < 5, OK

INSERT INTO school_user(school_id, "user", is_teacher)
VALUES (1, 'kowalski', true);                    INSERT INTO school_user(school_id, "user", is_teacher)
                                                 VALUES (1, 'nowak', true);
COMMIT;  ✅                                       COMMIT;  ✅
```

**Wynik:** **6 nauczycieli przy limicie 5** ❌.

Dlaczego baza tego nie zatrzymała?
1. Obie transakcje **czytały** ten sam zbiór (nauczycieli szkoły 1).
2. Każda **wstawiła nowy, osobny wiersz** — nie ma wspólnego wiersza modyfikowanego przez obie transakcje, więc nie powstaje blokada wierszowa.
3. `REPEATABLE READ` (Snapshot Isolation) wykrywa wyłącznie konflikt zapisu na **tym samym** wierszu.
4. Kolumna `version` na `school_user` nie pomaga (nowe wiersze jeszcze nie istniały), a wiersza `school` nikt nie modyfikował.

Ten sam mechanizm zachodzi przy **różnych tabelach**, gdy reguła czyta z tabeli X, a zapisuje do tabeli Y (w M09L01 przykład `ProjectAllocations` i `Schedules`).

### Mapowanie na slajdy 18–19 lekcji M09L05

| Twój system (`school`) | Slajdy 18–19 z lekcji M09L05 |
|---|---|
| `school` (korzeń) | `project_allocations` (korzeń) |
| `school_user` (wiersze podrzędne) | tabela mapująca `List<Employee> resources` |
| reguła „max 5 nauczycieli” | reguła „nie przydzielaj zasobu podwójnie” |
| 2× `INSERT` nowego nauczyciela | 2× `INSERT` nowego rekordu do tabeli mapującej |

Komentarz ze slajdu: *„neither thread has changed the project_allocations state, the ORM might not automatically bump the version”*.

### 4 sposoby naprawy (stworzenie wspólnego punktu konfliktu)

Wszystkie rozwiązania polegają na tym, aby równoległe transakcje **zderzyły się na wspólnym punkcie**:
1. **Wymuszone podbicie wersji korzenia (Optimistic):** przy każdym dodaniu nauczyciela wykonaj też `UPDATE school SET version = version + 1 WHERE id = 1 AND version = :v` (lub podbij licznik `teachers_seats` na `school`). Wtedy obie transakcje modyfikują ten sam wiersz `school` i druga dostaje konflikt.
2. **Dane w jednym wierszu (np. JSONB):** zapisanie kolekcji bezpośrednio w wierszu korzenia (`school`). Każda zmiana to `UPDATE` jednego wiersza — konflikt wykrywany automatycznie (podejście z `ProjectAllocations`).
3. **Blokada pesymistyczna na korzeniu:** `SELECT ... FROM school WHERE id = 1 FOR UPDATE` na starcie transakcji (omówione w punkcie 3).
4. **Poziom izolacji `SERIALIZABLE` (SSI):** PostgreSQL sam wykrywa zależność odczyt–zapis i przerywa jedną z transakcji błędem serializacji (kosztem konieczności globalnego *retry*).

---

## 3. Pessimistic locking (`SELECT ... FOR UPDATE`) a poziomy izolacji PostgreSQL

### Idea

O ile optimistic locking zakłada rzadkie konflikty i weryfikuje je przy zapisie, o tyle **pessimistic locking** zakłada, że konflikt jest prawdopodobny: **najpierw zakłada blokadę**, a dopiero potem czyta dane i podejmuje decyzję. Konkurencyjna transakcja **czeka w kolejce** na zwolnienie blokady zamiast rzucać błąd na końcu.

W PostgreSQL najczęściej używa się:
```sql
SELECT ... FROM school WHERE id = 1 FOR UPDATE;
```
Inne warianty to `FOR NO KEY UPDATE`, `FOR SHARE`, `LOCK TABLE` oraz *advisory locks* (`pg_advisory_xact_lock(1)`). W SQLAlchemy odpowiada temu `.with_for_update()`. W repozytorium `SmartSchedule` wszędzie stosowany jest optimistic locking.

### Przykład z nauczycielami naprawiony blokadą pesymistyczną (`READ COMMITTED`)

```sql
-- T1 (Ania)                                      -- T2 (Bartek)
BEGIN;                                            BEGIN;
SELECT * FROM school WHERE id = 1 FOR UPDATE; 🔒
                                                  SELECT * FROM school WHERE id = 1 FOR UPDATE;
                                                  -- ⏳ CZEKA, bo T1 trzyma blokadę na wierszu school(1)
SELECT count(*) FROM school_user
 WHERE school_id = 1 AND is_teacher;  -- 4
INSERT INTO school_user(...) VALUES (...);
COMMIT;  🔓 ✅
                                                  -- dopiero teraz T2 dostaje blokadę 🔒
                                                  SELECT count(*) FROM school_user
                                                   WHERE school_id = 1 AND is_teacher;  -- 5 (świeży odczyt!)
                                                  -- aplikacja: 5 >= 5, odmowa ❌
                                                  ROLLBACK;
```

Trzy kluczowe wnioski:
1. **Blokujemy wiersz `school` (korzeń), a nie `school_user`:** nie da się zablokować w bazie wiersza, który jeszcze nie istnieje (`INSERT`). Dlatego przy *write skew* zawsze potrzebny jest wspólny „rygiel” wyżej — w korzeniu agregatu.
2. **Spójność wymaga dyscypliny wszystkich ścieżek zapisu:** jeśli inny endpoint doda nauczyciela bez `FOR UPDATE`, blokada nie zadziała. Enkapsulacja w metodzie korzenia agregatu (`school.add_teacher(...)`) i repozytorium wymuszającym blokadę rozwiązuje ten problem strukturalnie.
3. **Czas życia blokady:** trwa od założenia do `COMMIT` albo `ROLLBACK`. Nie można jej rozciągnąć na kilka żądań HTTP (przewaga optimistic locking z `version`).

### Zachowanie w połączeniu z poziomami izolacji PostgreSQL

| Poziom izolacji | Co dzieje się z T2 po zwolnieniu blokady przez T1? |
|---|---|
| **`READ COMMITTED`** (domyślny) | Każde polecenie bierze **świeży snapshot**. Po przejęciu blokady T2 widzi już nauczyciela wstawionego przez T1 (`count = 5`). **To naturalna para dla blokowania pesymistycznego.** ✅ |
| **`REPEATABLE READ`** | Snapshot pochodzi z początku transakcji T2. Jeśli T1 **zmodyfikowała** wiersz `school`, T2 dostaje `ERROR: could not serialize access due to concurrent update` i musi ponowić transakcję. Jeśli T1 **tylko zablokowała** wiersz `school` (`FOR UPDATE`), a następnie zrobiła `INSERT` wyłącznie do `school_user` (bez modyfikacji wiersza `school`), to T2 po `COMMIT` T1 dostaje blokadę **bez błędu serializacji**, ale nadal czyta `school_user` ze starego snapshotu (`count = 4`)! ⚠️ |
| **`SERIALIZABLE`** | SSI samo wykrywa konflikty odczyt–zapis (nieblokujące predykaty `SIREAD`). Jawne `FOR UPDATE` nadal blokuje wiersz, ale do samej poprawności zazwyczaj jest zbędne — kosztem obowiązkowego *retry* przy błędach `40001`. |

> [!NOTE] Korekta z review:
> Doprecyzowanie pułapki w `REPEATABLE READ`: w oficjalnej dokumentacji PostgreSQL (*Section 13.2.2*) błąd `could not serialize access due to concurrent update` pojawia się wtedy, gdy pierwsza transakcja faktycznie **zaktualizowała lub usunęła** zablokowany wiersz (`school`), a nie tylko go zablokowała (`FOR UPDATE`). W scenariuszu z oddzielną tabelą `school_user`, jeśli T1 tylko zablokuje `school` przez `FOR UPDATE` i zrobi `INSERT` do `school_user` bez zmiany wiersza `school`, to pod `REPEATABLE READ` T2 przejmie blokadę bez błędu, przeczyta stary snapshot (`count = 4`) i złamie limit miejsc mimo blokady pesymistycznej!

### Optimistic vs Pessimistic — kiedy co wybrać?

| Kryterium | Optimistic (`version`) | Pessimistic (`FOR UPDATE`) |
|---|---|---|
| **Zachowanie przy konflikcie** | Błąd na końcu transakcji (wymaga *retry* lub komunikatu) | Czekanie w kolejce na zwolnienie blokady |
| **Kiedy lepsze** | Konflikty są **rzadkie** (typowe dla dobrze wydzielonych agregatów) | Konflikty są **częste** na tym samym wierszu („gorący” zasób/licznik) |
| **Główne ryzyka** | Wiele ponowień przy dużej kontencji | **Deadlocki** (przy blokowaniu wielu wierszy w różnej kolejności), spadek przepustowości, wyczerpanie puli połączeń |
| **Zakres** | Może obejmować wiele żądań HTTP | Wyłącznie jedna transakcja bazodanowa |

---

## 4. Czym właściwie jest agregat? Definicja Evansa vs Moduł 09

### Definicja książkowa (Eric Evans, *Blue Book*)

> *„An AGGREGATE is a cluster of associated objects that we treat as a unit for the purpose of data changes. Each AGGREGATE has a root and a boundary.”* `[p. 89–90]`
>
> Słownik: *„...External references are restricted to one member of the AGGREGATE, designated as the root. A set of consistency rules applies within the AGGREGATE's boundaries.”*

Agregat to grupa powiązanych obiektów traktowana jako atomowa całość przy zmianach danych. Posiada:
- **korzeń (*root*)**: pojedynczą encję stanowiącą jedyny punkt wejścia z zewnątrz,
- **granicę (*boundary*)**: rozdzielającą to, co wewnątrz, od świata zewnętrznego,
- **niezmienniki (*invariants*)**: reguły spójności, które muszą być spełnione przy zakończeniu każdej transakcji.

Evans od razu wiąże agregat z transakcjami i współbieżnymi zmianami w bazie (przykład z równoległą zmianą zamówienia `PurchaseOrder`, `[p. 94–97]`). Określenie *„cluster of objects”* doprowadziło jednak w branży do błędnego utożsamiania agregatu wyłącznie z drzewiastą strukturą klas OOP i kaskadowym ORM-em.

### Definicja ewolucyjna z kursu (Moduł 09)

| Lekcja | Co dodaje do rozumienia agregatu |
|---|---|
| **M09L01** | **Agregat = jednostka spójności = jednostka blokowania.** Występuje wyłącznie w problemach klasy *Rywalizacja o zasoby*. W CRUD-ach i Transformatach nie ma agregatów. |
| **M09L02** | **Nie chodzi o obiektowość.** Agregat to *minimalny zbiór danych potrzebny do podjęcia decyzji biznesowej (sprawdzenia niezmiennika)*, chroniony atomowo. Może być zaimplementowany jako klasa OOP, czysta funkcja (`decide(state, command) -> events`), a nawet procedura SQL. |
| **M09L04** | **Granice klas ≠ granice blokowania.** Jeśli blokujesz dwie klasy razem w jednej transakcji, tworzą **jeden** agregat. Zasada nadrzędna: *„nie poszerzaj jednostki blokowania, jeśli nie musisz”*. |
| **M09L05** | **Persystencja to konsekwencja, nie definicja.** Ideał to 1 wiersz lub 1 dokument (jeden odczyt, jeden zapis, jedna wersja). Agregat *może* być rozłożony na kilka tabel, ale wtedy sam musisz zadbać o brak lazy loadingu i o wspólne blokowanie/wersjonowanie korzenia. |

**Definicja kursowa w jednym zdaniu:**
> Agregat to **granica atomowej decyzji**: minimalny zbiór danych, które muszą być razem wczytane, razem sprawdzone regułą biznesową i razem zablokowane, aby równoległe komendy nie złamały niezmiennika.

### Czy agregat to klasa reprezentująca tabelę?

**Nie z definicji.** Agregat istnieje na trzech poziomach, ale definiuje go wyłącznie pierwszy:

```mermaid
flowchart TD
    R["1. REGUŁA BIZNESOWA — to definiuje agregat<br/>np. nie przydzielaj zasobu dwa razy w tym samym slocie"]
    C["2. MODEL W KODZIE — implementacja<br/>bogata klasa / funkcja decide / procedura SQL"]
    D["3. PERSYSTENCJA — implementacja<br/>1 wiersz z JSONB / kilka tabel / dokument / strumień zdarzeń"]
    R --> C --> D
    D -. "pętla zwrotna z M09L05:<br/>rozsmarowane po tabelach i trudne do blokowania?<br/>wróć do reguły" .-> R
```

- **1 klasa = 1 tabela** to **przypadek idealny**, do którego dążymy dla prostoty blokowania, a nie definicja agregatu.
- **„Rozsmarowanie” po wielu tabelach** nadal jest agregatem (granica spójności się nie zmienia), lecz jest droższe i obarczone ryzykiem lazy loadingu (`T1`/`T2`) oraz *write skew*.

### Dowód w repozytorium `SmartSchedule`: klasa + tabela ≠ agregat

| Cecha | [planning/project.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project.py) | [allocation/project_allocations.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L20-L29) |
|---|---|---|
| Zmapowane na tabelę w DB? | ✅ tak (`projects`) | ✅ tak (`project_allocations`) |
| Rywalizujące komendy o wspólny niezmiennik? | ❌ nie — etap planowania („notatka” / CRUD) | ✅ tak — `allocate` / `release` vs sloty i zapotrzebowania |
| **Agregat?** | **Nie** | **Tak** |

Obie klasy wyglądają technicznie niemal identycznie (obie używają `@registry.mapped_as_dataclass` i `AsJSON`), ale o tym, czy coś jest agregatem, decyduje **reguła biznesowa i współbieżność**, nie mapowanie ORM.

---

## 5. Dlaczego `ProjectAllocations` używa JSON-a i jak zamodelować schemat szkoły?

### Część A: Po co `AsJSON` w `ProjectAllocations`?

W [project_allocations.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L20-L29) tabela `project_allocations` przechowuje trzy kolumny `AsJSON`:
- `allocations: Mapped[Allocations]` ([allocations.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocations.py)) — `@dataclass(frozen=True)` ze zbiorem `set[AllocatedCapability]`,
- `demands: Mapped[Demands]` ([demands.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/demands.py)) — `@dataclass(frozen=True)` z listą `list[Demand]`,
- `time_slot: Mapped[TimeSlot]`.

Stoją za tym trzy konkretne powody architektoniczne:
1. **W środku nie ma obcych encji — są wyłącznie Value Objecty i ID.**
   [AllocatedCapability](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocated_capability.py) trzyma `resource_id: UUID`, `capability: Capability`, `time_slot: TimeSlot` oraz `allocated_capability_id: UUID` — nie ma tam obiektów `Employee` ani `Project`. Nikt z zewnątrz nie potrzebuje relacyjnego `JOIN`-a do pojedynczego wpisu alokacji w tym modelu.
2. **1 wiersz = 1 lock = brak *write skew* i *lazy loadingu*.**
   Decyzja `ProjectAllocations.allocate(...)` potrzebuje jednocześnie `demands`, `allocations` i `time_slot`. Dzięki trzymaniu ich w jednym wierszu jedno `SELECT` wczytuje cały stan atomowo, a jedno `UPDATE` zapisuje cały stan i podbija wersję tego jednego wiersza (nie ma addytywnych `INSERT`-ów do tabel podrzędnych).
3. **Brak tarcia z ORM przy niemutowalnych obiektach.**
   Relacyjne mapowanie kolekcji obiektów wartościowych wymusza zwykle sztuczne klucze główne, tabele łączące i mutowalne listy. `AsJSON` pozwala zachować czysty model Value Objectów w Pythonie bez rozbijania agregatu na wiele tabel.

> **Warunek brzegowy (M09L05):** to podejście sprawdza się świetnie, dopóki kolekcja wewnątrz agregatu jest **mała** (kilka–kilkadziesiąt elementów) i nie musimy robić zapytań przekrojowych w ramach tego samego modelu (do raportów/wyszukiwania służy osobny *Read Model*).

> [!NOTE] Korekta z review:
> 1. W aktualnym pliku [project_allocations.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L20-L30) na obecnym checkoucie repozytorium nie ma jeszcze kolumny `version` (w przeciwieństwie do [project.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project.py#L23-L33), gdzie `_version` jest już zdefiniowane). Opis z podbijaniem wersji jednego wiersza dotyczy docelowego wzorca z lekcji M09L05.
> 2. Techniczny drobiazg w Pythonie: `Demands` ([demands.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/demands.py#L11-L33)) ma `@dataclass(frozen=True)`, ale trzyma mutowalną listę `all: list[Demand]` i w `with_new` wywołuje `self.all.extend(...)`. W odróżnieniu od `Allocations` (które w `add`/`remove` zawsze tworzy nowy obiekt przez operacje na `set`), `Demands` jest formalnie tylko „płytko” niemutowalne (na co przy serializacji `AsJSON` warto uważać).

### Część B: Jak zamodelować schemat `systemuser` / `school` / `group` / `school_user` w podejściu M09?

**Nie** budujemy wielkiego agregatu `School { List<Group>, List<SystemUser> }` na podstawie samych relacji kluczy obcych! Granice agregatu wyznacza **rywalizacja o wspólny niezmiennik**:

| Tabela / dane | Klasa problemu i gdzie leży niezmiennik | Czy powinno być w agregacie `School`? |
|---|---|---|
| **`systemuser`** (`first_name`, `last_name`, `email`) | Zwykły **CRUD** (dane profilowe). Edycja nazwiska czy e-maila nie rywalizuje z limitami w szkole. | **Absolutnie nie.** Gdyby `School` zawierał `SystemUser`, zmiana e-maila użytkownika blokowałaby zapisy do szkoły. |
| **`group`** (`school_id`, `name`, `access_code`) | Zwykle **CRUD** (zarządzanie grupami, zmiana `access_code`). Unikalność nazwy załatwia `UNIQUE (school_id, name)` w DB. | **Nie** (chyba że istnieje twardy limit np. *„max 5 grup w szkole”* — wtedy `School` trzymałby sam licznik `groups_count`, a nie nazwy i kody grup). |
| **`school` + `school_user`** (`students_seats`, `students_max_seats`, `teachers_seats`, `teachers_max_seats`, `is_active`, `expires`) | **Rywalizacja o zasoby!** Reguły: *„nie dodasz nauczyciela/ucznia, jeśli `seats >= max_seats` albo szkoła jest nieaktywna/wygasła”* oraz *„ten sam user nie może być w szkole dwa razy”*. | **Tak — jako wąska jednostka spójności!** |

#### Rekomendowany model dla schematu szkoły

1. **Wąski agregat (jednostka spójności):** **`School`** (lub wydzielony mały agregat **`SchoolSeats` / `SchoolMembership`**) obejmujący tylko dane decyzyjne: `school_id`, `students_seats`, `students_max_seats`, `teachers_seats`, `teachers_max_seats`, `is_active`, `expires` oraz `version`. Zmiana `name` szkoły czy `access_code` grupy nie musi dotykać tej jednostki blokowania.
2. **Dlaczego tutaj NIE trzymać `school_user` jako JSONB w `school`?**
   Jeśli szkoła ma np. **10 000 uczniów**, to wczytywanie i przepisywanie 10 000 rekordów w JSONB przy każdym dopisaniu ucznia byłoby nieefektywne (*„pamiętaj ile blokujesz i ile danych wczytujesz”*).
   - Zostawiasz więc osobną tabelę `school_user` z `CONSTRAINT unique_school_user UNIQUE (school_id, "user")`,
   - a w wierszu `school` trzymasz **liczniki zajętych miejsc** (`teachers_seats`, `students_seats`) + `version` (lub `FOR UPDATE` na `school`).
3. **Przebieg dodania nauczyciela:**
   - W jednej transakcji ładujesz/blokujesz wiersz `school`, sprawdzasz `is_active`, `expires` oraz `teachers_seats < teachers_max_seats`, inkrementujesz `teachers_seats + 1` i zapisujesz `school` (podbijając `version`).
   - Wstawiasz wiersz do `school_user` (duplikat `(school_id, "user")` zablokuje `UNIQUE` w bazie).
   - Mimo dwóch tabel fizycznych **jednostka spójności przechodzi przez jeden wiersz `school`** — nie ma *write skew*, a jednocześnie nie wczytujesz tysięcy wierszy `school_user` ani profili `systemuser`.

---

## 6. Most do Evansa (*Blue Book*)

Kluczowe odniesienia z banku wiedzy `evans-blue-book` ([02-tactical-building-blocks.md](file:///home/user/Pulpit/My/DDD/.agents/skills/evans-blue-book/cards/02-tactical-building-blocks.md)):

- **`AGGREGATES` `[p. 89–97]`**: Agregat definiuje się przez **wspólne niezmienniki** chronione na granicy transakcji, a nie przez samą strukturę relacji. Wewnątrz granicy niezmienniki muszą być spełnione natychmiastowo przy każdym `COMMIT`; między różnymi agregatami dopuszczalna jest spójność ostateczna (`[p. 91–93]`).
- **Rozdzielanie ze względu na kontencję (`[p. 120]`)**: W studium *Cargo Shipping* `HandlingEvent` został wydzielony jako osobny `Aggregate Root` poza `Cargo`, aby rejestracja zdarzeń ze skanerów nie blokowała głównego agregatu. To ten sam mechanizm, który w schemacie szkoły oddziela `SystemUser` i `Group` od `SchoolSeats`.
- **`VALUE OBJECTS` w RDBMS (`[p. 70–74]`)**: Evans wprost odradza tworzenie osobnych tabel ze sztucznymi kluczami głównymi dla `Value Objects` i zaleca osadzanie ich bezpośrednio w tabeli encji (`[p. 74]`). W `SmartSchedule` współczesnym odpowiednikiem tego zabiegu jest kolumna `AsJSON`.
- **`REPOSITORIES` i realizm wobec bazy (`[p. 106–114]`)**: Repozytorium istnieje wyłącznie dla `Aggregate Roots` (`[p. 108]`), a nie dla encji wewnętrznych czy każdej tabeli. Jednocześnie programista domeny nie może być ślepy na koszty mapowania relacyjnego — czasem warto spłaszczyć obiekty podrzędne do wiersza korzenia lub zdenormalizować tabelę (`[p. 113–114]`).
- **`TAMING ASSOCIATIONS` (`[p. 61–64]`) & `SMART UI` (`[p. 57–59]`)**: Nie twórz dwukierunkowych kolekcji typu `School.getUsers()` ani nie buduj agregatów dla zwykłych ekranów CRUD (`SystemUser`, `Group`).

---

## 7. Pigułka powtórkowa (Q&A)

1. **Dlaczego optimistic locking (`WHERE version = :v`) działa już na domyślnym poziomie `READ COMMITTED` w PostgreSQL?**
   Ponieważ w `READ COMMITTED` polecenie `UPDATE` zakłada krótką blokadę na wiersz, czeka na zakończenie konkurencyjnej transakcji, a po jej commicie **ponownie ewaluuje warunek `WHERE`** na nowej wersji wiersza — gdy `version` się zmieniła, `UPDATE` zwraca `0` zmodyfikowanych wierszy.

2. **Przed czym chroni `REPEATABLE READ` w PostgreSQL, a przed czym nie chroni?**
   Chroni przed *lost update* na tym samym wierszu w obrębie jednej transakcji (druga transakcja dostaje `could not serialize access due to concurrent update`), ale **nie chroni** przed *write skew* ani przed konfliktami rozłożonymi na wiele żądań HTTP.

3. **Na czym polega *write skew* w agregacie rozłożonym na kilka tabel i jak go naprawić?**
   Dwie transakcje czytają ten sam stan, ale zapisują różne wiersze (np. dwa równoległe `INSERT`-y do tabeli podrzędnej), nie dotykając wiersza korzenia — więc ani `version`, ani `REPEATABLE READ` nie widzą konfliktu. Naprawia się to przez stworzenie wspólnego punktu konfliktu na korzeniu: wymuszone podbicie `version` korzenia, trzymanie danych w jednym wierszu (np. JSONB), `SELECT ... FOR UPDATE` na korzeniu albo poziom `SERIALIZABLE` (SSI).

4. **Dlaczego przy blokowaniu pesymistycznym (`FOR UPDATE`) przy dodawaniu nowych wierszy trzeba blokować wiersz korzenia i dlaczego lepiej łączyć to z `READ COMMITTED`?**
   Nie da się zablokować wiersza, który jeszcze nie istnieje, więc wspólnym ryglem musi być korzeń. `READ COMMITTED` jest naturalną parą dla `FOR UPDATE`, ponieważ po przejęciu blokady transakcja bierze świeży snapshot i widzi zmiany poprzednika; w `REPEATABLE READ`, jeśli poprzednik tylko zablokował korzeń i zrobił `INSERT` wyłącznie do tabeli podrzędnej, druga transakcja dostanie blokadę bez błędu serializacji, ale przeczyta stary snapshot.

5. **Czym różni się definicja agregatu w *Blue Booku* od definicji ewolucyjnej z Modułu 09?**
   Evans definiuje agregat jako klaster powiązanych obiektów z korzeniem i granicą traktowany jako jednostka zmian danych (`[p. 89–90]`). Moduł 09 odrywa tę definicję od obiektowości i tabel: agregat to **granica atomowej decyzji (jednostka spójności i blokowania)** w klasie *Rywalizacja o zasoby*, a klasa w kodzie i układ tabel w bazie są jedynie szczegółami implementacyjnymi.

6. **Dlaczego `ProjectAllocations` przechowuje `Allocations` i `Demands` jako `AsJSON` zamiast w osobnych tabelach?**
   Ponieważ w środku są wyłącznie niemutowalne *Value Objecty* i identyfikatory (bez obcych encji), całość mieści się w jednym wierszu (1 odczyt, 1 blokada, 1 podbicie wersji — brak *lazy loadingu* i *write skew*) oraz unika się tarcia z relacyjnym ORM-em przy mapowaniu kolekcji obiektów wartościowych.

7. **Dlaczego w schemacie `systemuser` / `school` / `group` / `school_user` nie robimy jednego wielkiego agregatu `School` z listą grup i użytkowników?**
   Ponieważ `systemuser` i `group` to zwykły CRUD bez wspólnych niezmienników z limitami miejsc — włożenie ich do jednego agregatu powodowałoby zbędne blokowanie. Wąska jednostka spójności dotyczy tylko liczników miejsc i statusu subskrypcji w `school` (ewentualnie z osobną tabelą `school_user` chronioną przez `UNIQUE` i atomową modyfikację wiersza `school`, by nie ładować tysięcy rekordów w JSONB).
