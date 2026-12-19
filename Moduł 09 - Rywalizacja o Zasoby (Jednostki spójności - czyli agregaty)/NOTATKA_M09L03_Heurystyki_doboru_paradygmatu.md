# M09L03 – Rywalizacja o zasoby – Heurystyki doboru paradygmatu

- **Moduł:** 09 – Rywalizacja o Zasoby (Jednostki spójności - czyli agregaty) (`M09L03`)
- **Prezentacja:** [`DD_M09L03_prezentacja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L03_prezentacja.pdf)
- **Transkrypcja:** [`DD_M09L03_transkrypcja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L03_transkrypcja.pdf) / [`DD_M09_transkrypcje.md`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09_transkrypcje.md#L77-L87)
- **Nagranie audio:** [`DD_M09L03.mp3`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L03.mp3)
- **Mapa szkolenia:** [`DD_DomainDrivers_mapa.png`](file:///home/user/Pulpit/My/DDD/DD_DomainDrivers_mapa.png)
- **Powiązany kod (`SmartSchedule`):**
  - Jednostka spójności mapowana do pojedynczego wiersza z `JSON` (odpowiednik slajdu 5): [`project_allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py), [`sqlalchemy_extensions.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/sqlalchemy_extensions.py)
  - Niemutowalny rdzeń obliczeniowy wewnątrz agregatu: [`allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocations.py), [`demands.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/demands.py)
  - Kontrast z bezstanowym potokiem funkcyjnym w *Transformatach* (`M08L02`): [`stage_parallelization.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/stage_parallelization.py)

> **Główna myśl lekcji (i „złota myśl do zeszytu”):** W klasie problemów **Rywalizacja o zasoby** od trwałego, mutowanego w bazie danych stanu **po prostu nie uciekniemy** — nawet jeśli w pamięci RAM napiszemy 100% niemutowalny, czysto funkcyjny kod, na końcu transakcji i tak musimy atomowo zablokować i nadpisać stan w bazie danych. Dlatego o jakości agregatu rozstrzyga najpierw **kształt i prywatność jego granicy blokowania**, a dopiero potem wybór miejsca wykonania (backend aplikacyjny vs baza danych, z odrzuceniem frontendu) oraz paradygmatu kodu (`Procedural Code` [*Transaction Script*, *Anemic Model*] vs `Rich Domain Model` [*Object-Oriented*, *Functional*]). Choć w **99% przypadków** agregat będzie prostym grafem obiektów w warstwie aplikacji, pozostaje to jedynie szczególnym przypadkiem szerszego wzorca `Domain Model` — tam, gdzie transfer danych zabiłby wydajność (np. globalna unikalność lub ciężkie struktury kalendarzowe), regułę lub cały agregat świadomie przenosimy bezpośrednio do bazy danych.

---

## 1. Fundamentalny kontrast z Modułem 08: Dlaczego w Rywalizacji o Zasoby „od stanu nie ucieknę”?

W poprzednim module ([`M08L02`](file:///home/user/Pulpit/My/DDD/Moduł%2008%20-%20Transformaty%20(Obliczenia)/NOTATKA_M08L02_Heurystyki_doboru_paradygmatu.md)) dobieraliśmy paradygmat dla **Transformat** (`Wejście -> Wyjście`, np. sortowanie topologiczne etapów lub symulacja plecakowa). Tam mieliśmy do czynienia wyłącznie ze **stanem ulotnym** żyjącym przez ułamek sekundy w pamięci operacyjnej wątku (a do bazy trafiał co najwyżej końcowy wynik obliczenia jako zwykła notatka). Styl proceduralny i czysto funkcyjny królowały tam bez żadnych kompromisów.

W **Rywalizacji o zasoby (`M09`)** fizyka problemu zmienia się fundamentalnie:

| Wymiar porównania | Transformaty (`M08` — np. `StageParallelization`) | Rywalizacja o zasoby (`M09` — np. `ProjectAllocations`) |
| :--- | :--- | :--- |
| **Natura stanu** | **Ulotny** (lokalny dla pojedynczego wywołania funkcji w RAM). | **Trwały i współdzielony** — przeżywa między żądaniami w tabelach lub dokumentach bazy danych. |
| **Współbieżność komend** | Brak kolizji („osobisty kalkulator” — wątki liczą równolegle bez synchronizacji). | Wielu pisarzy rywalizuje o te same zasoby i wspólne niezmienniki (*many-writers*). |
| **Skutek niemutowalności w RAM** | Daje 100% bezpieczeństwo wielowątkowe całego rozwiązania. | Upraszcza rozumowanie lokalne w RAM, ale **NIE zdejmuje konieczności blokowania i mutacji stanu w bazie danych**! |
| **Naturalny paradygmat bazowy** | Proceduralny (`step 1 -> step 2 -> step 3`) oraz funkcyjny (`Immutable` + `Pure Functions`). | **Obiektowy** (zarządzanie stanem, enkapsulacja złożonych operacji i ochrona niezmienników wokół mutowanego stanu). |

Jak podkreśla Sławek w wykładzie:
> *„Nawet jak zrobię cały obiekt czy kod niemutowalnym, to i tak muszę zapisać zmianę stanu w bazie danych, nie ucieknę od tego. Ten stan tam istnieje, na przykład w postaci tabeli czy też dokumentów. [...] Mimo że mam czyste funkcje, to świat biznesu czystym nie jest.”*

---

## 2. Trzy paradygmaty implementacji agregatu w warstwie backendu (Slajdy 2–13)

Zakładając na start, że jednostka spójności żyje w warstwie backendu aplikacji i składuje swój stan w prywatnej tabeli (np. w PostgreSQL ze slajdu 5, gdzie kolekcje wewnętrzne leżą jako kolumny `jsonb` — dokładnie tak jak `AsJSON[Allocations]` i `AsJSON[Demands]` w Pythonowym [`project_allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py)):

```sql
-- Slajd 5: Prywatna tabela jednostki spójności (zwykły zapis stanu, BEZ konieczności Event Sourcingu!)
CREATE TABLE IF NOT EXISTS project_allocations (
    project_allocations_id uuid NOT NULL,
    allocations            jsonb NOT NULL,
    demands                jsonb NOT NULL,
    from_date              timestamp,
    to_date                timestamp,
    PRIMARY KEY (project_allocations_id)
);
```

Tę samą jednostkę spójności (komendy `Define slot`, `Release`, `Allocate` + reguły żółte + zdarzenia pomarańczowe ze **slajdu 13**) możemy w warstwie backendu wyrazić w **trzech paradygmatach** (slajdy 3–11):

1. **Proceduralnie (slajd 3):**
   - Encje są **anemiczne** (bez zachowań — same „torby na dane” z getterami i setterami), a wszystkie reguły są sprawdzane w procedurach na warstwie serwisów.
   - Technicznie działa to poprawnie **pod warunkiem żelaznej dyscypliny prywatności tabel**: konkretna jednostka spójności ma własną tabelę (lub zestaw tabel), którą atomowo ładuje, blokuje i zmienia wyłącznie jedna procedura serwisowa, a nikt inny w systemie nie dotyka tych danych z pominięciem reguł (wniosek udowodniony już w [`M09L02`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/NOTATKA_M09L02_Dlaczego_w_agregatach_nie_chodzi_o_obiektowosc.md)).
2. **Obiektowo (slajd 4):**
   - Obiekty łączą w sobie **zarówno dane (ukryty stan), jak i zachowania (metody sprawdzające reguły)**.
   - Jest to **najbardziej naturalny wybór (99% przypadków)** w problemach rywalizacji o zasoby, ponieważ agregaty są z natury zorientowane na mutowanie stanu, blokowanie stanu oraz enkapsulację złożonych operacji wokół tego stanu.
3. **Funkcyjnie — `Functional Core, Imperative Shell` (slajdy 6–11):**
   - Zamiast mutować pola obiektu `in-place`, operacja na agregacie **zwraca nową instancję stanu z tym samym identyfikatorem** (slajd 7).
   - Idąc o krok dalej (slajd 8), odzieramy obiekt z metod — staje się on czystym **typem z danymi** (`record ProjectAllocations(...)`), a zachowania zapisujemy jako **czyste funkcje** przyjmujące stary stan oraz komendę i zwracające nowy stan (`(state, command) -> newState`).
   - Nad takim jądrem działa serwis aplikacyjny tworzący mutującą powłokę `load -> allocate -> save` (slajdy 9–10).

````carousel
```java
// WARIANT 3A: Niemutowalna klasa zwracająca nowy stan zamiast mutacji in-place (Slajd 7)
class ProjectAllocations {
    ProjectAllocations allocate(ResourceId resourceId, Capability capability,
                                TimeSlot requestedSlot, Instant when) {
        // sprawdzenie reguł...
        return new ProjectAllocations(..., allocations.add(allocatedCapabilityId), ...);
    }

    ProjectAllocations release(UUID allocatedCapabilityId, TimeSlot timeSlot, Instant when) {
        // sprawdzenie reguł...
        return new ProjectAllocations(..., allocations.without(allocatedCapabilityId), ...);
    }
}
```
<!-- slide -->
```java
// WARIANT 3B: Czysto funkcyjny agregat — Typ z danymi + Czyste funkcje (Slajd 8)
record ProjectAllocations(TimeSlot timeslot, Set<Resource> resources, Set<Demand> demands) {}

Function2<ProjectAllocations, AllocateCommand, ProjectAllocations> allocate =
    (state, command) -> /* logika walidacji i wyliczenie nowego stanu */;

Function2<ProjectAllocations, ReleaseCommand, ProjectAllocations> release =
    (state, command) -> /* logika walidacji i wyliczenie nowego stanu */;
```
<!-- slide -->
```java
// IMPERATYWNA POWŁOKA (Imperative Shell) nad funkcyjnym rdzeniem (Slajd 9)
class AllocateResourceService {

    void allocateResource(ProjectId projectId, ResourceId resourceId, TimeSlot timeslot) {
        ProjectAllocations loaded = load(projectId);          // I/O + LOCK / Wersja z DB
        ProjectAllocations newState = loaded
            .allocate(resourceId, timeslot);                  // Pure Function w RAM (Core)
        save(newState);                                       // I/O + MUTACJA w DB (Shell)
    }
}
```
````

Na **slajdzie 10** autorzy ilustrują ten układ klasycznym diagramem koncentrycznym **`Functional Core, Imperative Shell`**:

```mermaid
flowchart LR
    subgraph Shell["Imperative Shell (Infrastructure Code — MUTABLE)"]
        direction TB
        L["1. load(projectId) + Lock / Version"]
        S["3. save(newState) — Mutacja wiersza w DB!"]
        subgraph Core["Functional Core (Pure Functions — IMMUTABLE)"]
            F["2. newState = allocate(loaded, cmd)"]
        end
        L -->|"Shell calls core"| F --> S
    end

    style Shell fill:#e2e3e5,stroke:#6c757d,stroke-width:2px,color:#000
    style Core fill:#cfe2ff,stroke:#0d6efd,stroke-width:2px,color:#000
```

> [!TIP]
> **Ważna obserwacja ze slajdów 5 i 9 (Agregat funkcyjny ≠ Event Sourcing):**
> Zwróć uwagę, że czysto funkcyjny agregat ze slajdów 7–9 **nie wymaga Event Sourcingu**! Serwis `AllocateResourceService` ładuje bieżący rzut stanu `ProjectAllocations` ze zwykłej relacyjnej tabeli PostgreSQL z kolumnami `jsonb` (slajd 5), przepuszcza go przez czystą funkcję i nadpisuje wiersz nowym stanem `save(newState)`. Funkcyjność dotyczy tutaj sposobu wyrażenia przejścia stanowego `(state, command) -> newState` w pamięci aplikacji, a nie koniecznie składowania strumienia zdarzeń.

---

### 2.1. Ryzyko poznawcze agregatu funkcyjnego oraz Deep-Dive z Pytania 1 quizu: Dlaczego niemutowalność w RAM nie eliminuje blokad w bazie danych?

Dlaczego autorzy *Domain Drivers*, mimo pełnej akceptacji stylu `Functional Core, Imperative Shell` jako kwestii preferencji zespołowych, mówią otwarcie: *„My w tym miejscu nie widzimy akurat większej zalety”*?

1. **Zagrożenie poznawcze (mentalny dysonans dwóch światów):**
   - Jeśli zespół potrafi ostro rozgraniczyć w głowie dwa światy — **niemutowanie w czystym jądrze w RAM** vs **realne mutowanie i blokowanie w bazie danych** — funkcyjny agregat o dobrych granicach zadziała świetnie.
   - Jeżeli jednak programiści dadzą się uśpić hasłu *„mamy czyste funkcje i niemutowalne rekordy, więc współbieżność jest bezpieczna”*, wybrany paradygmat funkcyjny **zaciemni nadrzędny cel agregatu**: wyznaczenie wąskiej, szczelnej granicy blokowania mutowanego stanu w bazie.

> [!WARNING]
> **Rozbiórka klasycznej pułapki architektonicznej (Pytanie 1 z quizu — `5/5, 100%`):**
> **Fałszywa teza (pułapka):** *„Skoro w `Functional Core` rekord `ProjectAllocations` jest w 100% niemutowalny i nie modyfikujemy go in-place, to równoległe wątki nie współdzielą pamięci i nie potrzebujemy już blokad pesymistycznych (`SELECT ... FOR UPDATE`) ani optymistycznych (`version`) w bazie danych.”*
>
> **Dlaczego to katastrofalny błąd?** Niemutowalność w pamięci RAM chroni wyłącznie pojedynczy proces przed wyścigiem na wskaźnikach w stercie (*heap*), ale **w żaden sposób nie chroni trwałego stanu w bazie danych między równoległymi transakcjami HTTP**! Prześledźmy oś czasu dla dwóch równoległych workerów:
> 1. **`t1`:** Worker A wywołuje `load(P1)` i dostaje niemutowalny rekord w stanie początkowym `S0` (zasób `R1` jeszcze wolny).
> 2. **`t2`:** Ułamek milisekundy później Worker B wywołuje `load(P1)` i również dostaje stan `S0`!
> 3. **`t3`:** Worker A w swoim czystym, 100% bezpiecznym wątkowo `Functional Core` wylicza `S1_a = allocate(S0, R1, slot_rano)`. Żadna pamięć nie została zmutowana.
> 4. **`t4`:** Worker B w swoim równie czystym `Functional Core` wylicza `S1_b = allocate(S0, R1, slot_nakladajacy_sie)`. Obie czyste funkcje przeszły walidację, bo obie widziały na wejściu `S0`!
> 5. **`t5`:** Worker A wykonuje w `Imperative Shell` zapis `save(S1_a)` (`UPDATE project_allocations SET allocations = S1_a`).
> 6. **`t6`:** Worker B wykonuje `save(S1_b)` (`UPDATE project_allocations SET allocations = S1_b`) — **bezpowrotnie nadpisując alokację Workera A (`Lost Update`) lub łamiąc niezmiennik biznesowy (`Write Skew`)!**
>
> Bez mechanizmu blokowania w warstwie `Imperative Shell` (`SELECT ... FOR UPDATE` przy `load` albo sprawdzenia `WHERE version = loaded.version` przy `save`), najczystszy kod w Haskellu, F#, Scali czy Javowych `record`-ach rozjedzie się na produkcji w pierwszej sekundzie ruchu współbieżnego!

Co ciekawe, w Pythonowym kodzie `SmartSchedule` widzimy **pragmatyczną syntezę obu podejść**: sam korzeń [`ProjectAllocations`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L63-L84) jest klasycznym obiektem mutującym referencję `self.allocations = new_allocations` (chronionym transakcją bazodanową), ale cała wewnętrzna algebra zbiorów i przedziałów czasowych w [`Allocations`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocations.py#L10-L45) oraz [`Demands`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/demands.py) jest napisana jako **100% niemutowalny mini-`Functional Core`** (`@dataclass(frozen=True)` zwracający nowe instancje w `add()` i `remove()`).

---

## 3. Wyjście poza warstwę backendu: Dlaczego NIE na frontendzie, a KIEDY w bazie danych? (Slajdy 12–21)

Trzy powyższe paradygmaty (proceduralny, obiektowy, funkcyjny) zakładały, że jednostka spójności działa w warstwie aplikacji (na backendzie). Zastosujmy jednak heurystykę zawężania stożka możliwości znaną z `M08L02` i zapytajmy: **gdzie jeszcze fizycznie mogłaby działać logika rywalizacji o zasoby?**

### 3.1. Opcja odrzucona: Frontend / strona klienta

W `M08L02` widzieliśmy, że prostą, jawną **Transformatę** (np. ułożenie małego grafu etapów wprowadzonych przed chwilą w formularzu przez jednego planistę) można z powodzeniem wykonać w przeglądarce użytkownika. Dlaczego dla **Agregatu** frontend odpada w przedbiegach?
1. **Maksymalne oddalenie od źródła prawdy:** dane wymagane do sprawdzenia reguł rywalizacji leżą w bazie danych i tam też musi zakończyć się atomowy zapis. Ciągnięcie współdzielonego stanu przez sieć aż do przeglądarki tylko po to, by wrócić z wynikiem do bazy, jest zaprzeczeniem zasady trzymania logiki blisko danych (a w międzyczasie stan na serwerze zdąży się wielokrotnie zmienić!).
2. **Brak prywatności algorytmu i podatność na zhakowanie:** klient może zmodyfikować kod JS w przeglądarce lub wysłać spreparowane żądanie HTTP bezpośrednio do API, całkowicie omijając reguły ochrony zasobów.

### 3.2. Opcja warta rozważenia: Agregat bezpośrednio na bazie danych (`SQL Transaction Script`, Slajdy 14–21)

Skoro chcemy być **jak najbliżej źródła prawdy**, w którym spoczywa i blokuje się stan, naturalnie rodzi się pytanie: *„Dlaczego nie zaimplementować całej logiki rywalizacji o zasoby bezpośrednio w silniku bazy danych?”*

Spójrzmy na pseudoskrypt proceduralnego SQL-a ze **slajdów 14 i 16**:

```sql
-- Slajdy 14 i 16: Pełnoprawna jednostka spójności (Agregat!) zaimplementowana jako SQL Transaction Script
BEGIN
    -- declarations

    -- 1. Reguła 1: sprawdzenie, czy żądany slot mieści się w ramach czasowych projektu
    IF NOT (
        requestedSlotStartParam >= (SELECT projectTimeSlotStart FROM ProjectAllocations WHERE projectId = projectIdParam)
        AND requestedSlotEndParam <= (SELECT projectTimeSlotEnd FROM ProjectAllocations WHERE projectId = projectIdParam)
    ) THEN
        -- timeslots don't match
        RETURN;
    END IF;

    -- 2. Reguła 2: sprawdzenie, czy zasób nie został już zaalokowany w nakładającym się oknie
    IF EXISTS (
        SELECT 1
        FROM Resource ra
        JOIN Allocations a ON ra.allocationID = a.allocationID
        WHERE ra.resourceId = resourceIdParam
          AND NOT (
              requestedSlotEndParam <= ra.requestedSlotStart
              OR requestedSlotStartParam >= ra.requestedSlotEnd
          )
    ) THEN
        RETURN;
    END IF;

    -- 3. Atomowy zapis nowej alokacji wewnątrz tej samej transakcji...
COMMIT;
```

> [!IMPORTANT]
> **Przełamanie dogmatu (`Slajd 14` + transkrypcja):**
> *„Co powiesz na taki agregat? **Tak, to jest agregat.** Robi dokładnie to samo co ten kod obiektowy. Tylko że robi to za pomocą wzorca `Transaction Script`.”*
> Skrypt transakcyjny na bazie danych pilnujący prywatności swoich tabel i sprawdzający atomowo komplet reguł przed modyfikacją stanu spełnia **wszystkie definicyjne cele jednostki spójności**!

Jak wygląda bilans architektoniczny (kompromis — *trade-off*) przeniesienia agregatu do bazy danych (slajdy 17–21)?

| Co zazwyczaj TRACIMY (dla 99% zespołów OO/FP — Slajdy 18–20) | Co ZYSKUJEMY (Slajd 21) |
| :--- | :--- |
| **1. Mniejsza ekspresyjność modelu:** język proceduralny bazy (PL/pgSQL, T-SQL) słabiej wyraża bogate pojęcia domenowe niż system typów Javy, Kotlina, C# czy Pythona. | **Wydajność (brak transferu danych przez sieć i ORM):** im mniej wierszy/dokumentów musimy przesłać z silnika bazy do pamięci RAM aplikacji, zdeserializować i odesłać z powrotem, tym szybszy i lżejszy jest system. |
| **2. Trudniejsza testowalność:** choć na bazie da się pisać testy (np. `pgTAP` lub testy kontenerowe), są one wolniejsze i cięższe w utrzymaniu niż milisekundowe testy jednostkowe w pamięci. | **Kluczowa przewaga przy dużych i dziwnych agregatach:** gdy konstrukcja jednostki spójności obejmuje tysiące rekordów/slotów (jak zobaczymy dalej w kursie przy bardziej zaawansowanych problemach dostępności!), wykonanie reguł in-place w silniku bazy bywa jedynym wydajnym wyjściem. |
| **3. Trudniejsza modyfikacja i ewolucja:** migracje procedur składowanych, wersjonowanie i refaktoryzacja w SQL są dla typowego zespołu znacznie bardziej kosztowne niż refaktoryzacja klas w IDE. | **Krótszy czas trwania blokady (lock duration):** brak *round-tripów* sieciowych między `SELECT` a `UPDATE` skraca okno, w którym inne transakcje czekają na zasób. |

---

## 4. Koronny przykład reguły przeniesionej do bazy danych: `Nicknames` vs `UNIQUE` (Slajdy 22–24 + Deep-Dive z Pytania 3)

Aby pokazać sytuację, w której niemal każdy architekt bez wahania rezygnuje z obiektowego sprawdzania niezmiennika w pamięci aplikacji na rzecz bazy danych, Sławek przywołuje na **slajdach 23–24** klasyczną **regułę rozpiętą na wszystkich rekordach danej tabeli** — unikalność nazwy użytkownika (`nickname`):

````carousel
```java
// OPCJA A: Obiektowy agregat Nicknames w warstwie aplikacji (Slajd 23)
class Nicknames {
    private Set<String> nicknames;

    Result registerUser(String nickname) {
        if (nicknames.contains(nickname)) {
            return Result.failure("Nickname already in use");
        }
        nicknames.add(nickname);
        return Result.success();
    }
}
```
<!-- slide -->
```sql
-- OPCJA B: Przeniesienie niezmiennika unikalności bezpośrednio do silnika bazy danych (Slajd 24)
ALTER TABLE nickname
ADD CONSTRAINT unique_username_constraint UNIQUE (username);
```
````

### 4.1. Rozbiórka analityczna z Pytania 3 quizu (`A vs D`): Spójność, wydajność i obsługa błędów współbieżności

Podczas dyskusji nad Pytaniem 3 z quizu rozłożyliśmy na czynniki pierwsze dwa bardzo subtelne niuanse inżynierskie odróżniające obie implementacje:

1. **Co dokładnie dzieje się w Opcji A (`class Nicknames`), zależnie od tego, jak jest utrwalana?**
   - **Wariant naiwny (singleton tylko w pamięci RAM bez blokady w DB):** Gdyby ktoś trzymał `Set<String> nicknames` wyłącznie w pamięci procesu aplikacyjnego bez wspólnej blokady w bazie, przy 2 lub więcej instancjach/workerach backendu za load balancerem natychmiast dostałby **błędy współbieżności** (Worker 1 i Worker 2 wpuściłyby tego samego `nickname` niezależnie).
   - **Wariant poprawnego agregatu DDD (o którym mówi Sławek na slajdzie 23 i w transkrypcji):** Aby `class Nicknames` faktycznie była jednostką spójności chroniącą globalną regułę na wielu serwerach, przy każdym wywołaniu `registerUser` aplikacja musi **zablokować wszystkie rekordy/cały zbiór w bazie danych** (`SELECT ... FOR UPDATE` lub globalny numer wersji tabeli), **wciągnąć miliony dotychczasowych loginów przez sieć do pamięci RAM**, sprawdzić `nicknames.contains(nickname)` i zapisać zmianę. Spójność biznesowa jest wtedy zachowana w 100%, ale **wydajność, sieć, CPU, pamięć RAM i przepustowość systemu zostają całkowicie zmiażdżone** (globalny *lock* serializujący każdą rejestrację użytkownika w systemie!).

2. **Jak naprawdę działa Opcja B (`UNIQUE (username)`) pod kątem błędów współbieżności?**
   - Przeniesienie reguły do `ALTER TABLE nickname ADD CONSTRAINT unique_username_constraint UNIQUE (username)` sprawia, że silnik RDBMS weryfikuje unikalność błyskawicznie na strukturze indeksu **B-Tree** bezpośrednio na dysku/w buforze bazy, bez przesyłania choćby jednego istniejącego loginu do warstwy aplikacji i bez blokowania całej tabeli (blokowany jest wyłącznie konkretny klucz w indeksie na czas zatwierdzania wstawienia!).
   - **Kluczowa przestroga (dlaczego dystraktor o „braku wyjątków” był fałszywy):** Constraint `UNIQUE` w PostgreSQL **NIE zwalnia warstwy aplikacji z obsługi błędów współbieżności!** Jeżeli dwie równoległe transakcje próbują w tej samej milisekundzie wykonać `INSERT INTO nickname VALUES ('janek')`:
     - pierwsza transakcja zdobywa blokadę na kluczu indeksu i po `COMMIT` zapisuje wiersz,
     - druga transakcja czekająca na tym samym kluczu indeksu **NIE zostaje „po cichu przepuszczona ani zignorowana”**, lecz natychmiast po zatwierdzeniu pierwszej otrzymuje twardy wyjątek bazodanowy **`UniqueViolation` (`SQLSTATE 23505` / `sqlalchemy.exc.IntegrityError`)**!
     - Warstwa aplikacji (serwis lub repozytorium) **musi jawnie przechwycić ten wyjątek** i przetłumaczyć go na czytelny wynik domenowy (np. `Result.failure("Nickname already in use")` lub HTTP `409 Conflict`).

---

## 5. Nowa taksonomia wzorca `Domain Model` według Domain Drivers (Slajdy 25–27)

W końcowej części lekcji Sławek porządkuje pojęcia z klasycznej literatury Martina Fowlera (*Patterns of Enterprise Application Architecture*, 2002), pokazując ewolucję drzewa klasyfikacji na trzech kolejnych slajdach (**slajdy 25 $\rightarrow$ 26 $\rightarrow$ 27**):

1. **Ujęcie klasyczne Martina Fowlera (Slajd 25):** Fowler przeciwstawiał sobie na jednym poziomie `Transaction Script` oraz `Domain Model` (rozumiany wąsko jako bogata siatka obiektów łączących dane i zachowania — czyli `Rich Domain Model`).
2. **Krok pośredni — odczarowanie monopolu OOP na bogaty model (Slajd 26):** Skoro zachowania i reguły modelu możemy zamknąć zarówno w metodach obiektów, jak i w czystych funkcjach operujących na niemutowalnych typach domenowych, to `Rich Domain Model` dzieli się na **`Object-Oriented`** oraz **`Functional`**.
3. **Pełna mapa Domain Drivers (Slajd 27):** Jeśli potraktujemy **`Domain Model`** zgodnie z jego dosłowną nazwą — nie jako konkretny układ klas w Javie, lecz jako **każdy świadomie zaprojektowany model rozwiązania problemu domenowego** (w tym dobrze wyznaczoną jednostkę spójności z prywatnym stanem!) — otrzymujemy kompletne drzewo dwóch rodzin i czterech wariantów technicznych:

```mermaid
flowchart TD
    DM["Domain Model<br/>(Świadomy model rozwiązania problemu / jednostki spójności)"]

    PC["Procedural Code<br/>(Dane oddzielone od procedur)"]
    RDM["Rich Domain Model<br/>(Bogaty model z jawnymi zachowaniami)"]

    TS["Transaction Script<br/>(np. skrypt SQL w bazie danych<br/>lub procedura na prywatnej tabeli)"]
    AM["Anemic Model<br/>(Encje z getterami/setterami<br/>+ reguły w warstwie serwisów)"]
    OO["Object-Oriented<br/>(Obiekty łączące prywatny stan<br/>i metody — 99% agregatów)"]
    FP["Functional<br/>(Niemutowalne typy danych + czyste funkcje<br/>w Functional Core, Imperative Shell)"]

    DM --> PC
    DM --> RDM

    PC --> TS
    PC --> AM

    RDM --> OO
    RDM --> FP

    style DM fill:#212529,stroke:#f8f9fa,stroke-width:2px,color:#fff
    style PC fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
    style RDM fill:#d1e7dd,stroke:#198754,stroke-width:2px,color:#000
    style TS fill:#fefefe,stroke:#d39e00,stroke-width:1.5px,color:#000
    style AM fill:#fefefe,stroke:#d39e00,stroke-width:1.5px,color:#000
    style OO fill:#fefefe,stroke:#198754,stroke-width:2px,color:#000
    style FP fill:#fefefe,stroke:#198754,stroke-width:1.5px,color:#000
```

> [!NOTE]
> **Perspektywa proporcji („99% vs 1%”):**
> Sławek podsumowuje to drzewo niezwykle trzeźwą klamrą praktyczną: w **99% przypadków** Twój agregat wyląduje w warstwie aplikacji jako kod **obiektowy (`Object-Oriented`)** — bardzo prosty graf obiektów chroniący prywatny stan. Świadomość całego drzewa ze slajdu 27 sprawia jednak, że przestajesz traktować ten 99-procentowy przypadek jak religijny dogmat. Gdy trafisz na ten **1% problemów**, w których reguła rozpięta jest na milionach wierszy albo konstrukcja agregatu wymaga ciężkich operacji zbiorowych blisko danych, bez poczucia „łamania zasad DDD” sięgniesz po proceduralny **`Transaction Script` bezpośrednio na bazie danych**, wiedząc, że wciąż implementujesz pełnoprawną jednostkę spójności!

---

## 6. Most do *Blue Booka* Erica Evansa (`evans-ddd-kb`)

Wnioski z `M09L03` znakomicie rezonują z oryginalnymi rozdziałami *Domain-Driven Design* Erica Evansa (2003), rozwijając je o współczesny idiom funkcyjny (`FCIS`) oraz bazodanowy realizm:

1. **`MODEL-DRIVEN DESIGN` (`[p. 38–46]`) oraz `MODELING PARADIGMS` (`[p. 84–87]`): Brak monopolu OOP na model domenowy**
   - Już w Rozdziale 5 Evans wprost obala mit, jakoby DDD było tożsame wyłącznie z programowaniem obiektowym:
     > *„A domain model does not have to be an object model. MODEL-DRIVEN DESIGN is not specific to object-oriented programming, but it does work best when the implementation technology directly supports the modeling paradigm.”* (`[p. 85]`)
   - Evans wyjaśnia dominację paradygmatu obiektowego dokładnie tak samo pragmatycznie jak autorzy kursu: nie mistyczną wyższością obiektów, lecz naturalnym balansem między stanem a zachowaniem oraz dojrzałością ekosystemu narzędziowego i społeczności programistów (`Why the Object Paradigm Predominates [p. 84–85]`).
   - Z kolei przy mieszaniu paradygmatów — gdzie jako **pierwszy najczęstszy nie-obiektowy paradygmat** w systemach biznesowych Evans wymienia właśnie **`Relational databases` (`[p. 86, 87]`)**! — formułuje cztery żelazne reguły (`[p. 86–87]`): *(1) nie walcz z wybranym paradygmatem implementacji*, *(2) oprzyj oba światy na tym samym `UBIQUITOUS LANGUAGE`*, *(3) bądź sceptyczny wobec egzotycznych narzędzi* oraz *(4) zamknij obcy paradygmat za czytelną granicą*.

2. **`SIDE-EFFECT-FREE FUNCTIONS` (`[p. 175–178]`) + `VALUE OBJECTS` (`[p. 70–74]`) vs mutowalna kotwica `AGGREGATES` (`[p. 89–97]`):**
   - W Rozdziale 10 (*Supple Design*) Evans zaleca wypychanie jak największej części złożonej logiki do niemutowalnych `VALUE OBJECTS` i czystych funkcji zwracających nową wartość bez modyfikowania stanu (jak `PigmentColor.mixedWith()` na `[p. 176–178]`), ale **świadomie zostawia sam korzeń `ENTITY` / `AGGREGATE` (`Paint`, `PurchaseOrder`, `Cargo`) jako cienką, mutowalną kotwicę cyklu życia i transakcyjnego blokowania danych** (`[p. 90–95, 178]`).
   - Współczesny wzorzec czysto funkcyjnego agregatu ze slajdów 7–10 (`Functional Core, Imperative Shell`) przesuwa tę granicę jeszcze o jeden krok dalej: czyni niemutowalnym również sam korzeń agregatu w pamięci RAM (`record ProjectAllocations`), wypychając mutację i kontrolę współbieżności w całości do cienkiej powłoki aplikacyjno-infrastrukturalnej (`AllocateResourceService`). Z perspektywy *Blue Booka* oba warianty realizują tę samą ideę ochrony niezmienników na granicy transakcji (`[p. 92–93]`).

3. **Realizm wobec RDBMS, anegdota Kyle'a Browna (`[p. 110]`) i ostrzeżenie przed gigantycznymi kolekcjami (`[p. 96–97, 109–110]`):**
   - Przykład antywzorca `class Nicknames { Set<String> nicknames; }` ze slajdu 23 jest niemal lustrzanym odbiciem słynnej przestrogi z podrozdziału *Client Code Ignores REPOSITORY Implementation; Developer Does Not* na **`[p. 110]`**, gdzie Evans przytacza historię Kyle'a Browna o systemie produkcyjnym wysypującym się z braku pamięci po kilku godzinach działania, ponieważ programiści użyli metody ładującej „wszystkie obiekty” z fabryki do pamięci RAM aplikacji, by wykonać proste sprawdzenie/podsumowanie!
   - Zarówno na `[p. 73–74]` (*Tuning a database with VALUE OBJECTS*), jak i na `[p. 109–110]` Evans podkreśla, że hermetyzacja infrastruktury nie oznacza ślepoty na fizykę bazy relacyjnej — delegowanie globalnych ograniczeń (takich jak unikalność indeksu czy podsumowania zbiorowe) bezpośrednio do silnika RDBMS chroni model przed sztucznym rozdmuchaniem granic blokowania.

---

## 7. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi)

1. **Dlaczego dobór paradygmatu dla Agregatów (`M09`) rządzi się innymi prawami niż dla Transformat (`M08`) i co oznacza zdanie Sławka „od tego stanu po prostu nie ucieknę”?**
   $\rightarrow$ **Odpowiedź:** W Transformatach (`M08`) stan jest wyłącznie ulotny w pamięci RAM, a wątki nie wchodzą ze sobą w konflikty, dlatego styl czysto funkcyjny lub proceduralny wystarcza w 100%. W Rywalizacji o zasoby (`M09`) rozwiązujemy problem współbieżnego dostępu wielu pisarzy do **trwałego stanu w bazie danych** — nawet jeśli cały kod domenowy w pamięci RAM uczynimy niemutowalnym, na końcu transakcji i tak musimy atomowo zablokować i zmutować wiersze lub dokumenty w bazie danych.

2. **Jak zbudowany jest czysto funkcyjny agregat we wzorcu `Functional Core, Imperative Shell` (slajdy 7–10) i czy wymaga on zastosowania Event Sourcingu?**
   $\rightarrow$ **Odpowiedź:** W podejściu funkcyjnym sam agregat staje się niemutowalnym typem danych bez zachowań (np. `record ProjectAllocations`), a reguły biznesowe są zapisane jako czyste funkcje `(state, command) -> newState` tworzące bezstanowe jądro (`Functional Core`). Otacza je cienki serwis aplikacyjny (`Imperative Shell`) realizujący cykl `load(id) -> newState = allocate(loaded, cmd) -> save(newState)`. Takie podejście **nie wymaga Event Sourcingu** — nowy stan może być normalnie nadpisywany w pojedynczym wierszu tabeli relacyjnej (np. z kolumnami `jsonb`).

3. **Dlaczego całkowita niemutowalność rekordów w `Functional Core` NIE eliminuje konieczności stosowania blokad optymistycznych lub pesymistycznych w bazie danych?**
   $\rightarrow$ **Odpowiedź:** Niemutowalność w pamięci RAM chroni jedynie lokalne struktury danych wewnątrz pojedynczego wątku, lecz nie synchronizuje równoległych transakcji względem bazy danych. Bez blokady pesymistycznej (`SELECT ... FOR UPDATE`) przy odczycie lub optymistycznej kontroli wersji (`version`) przy zapisie, dwa równoległe workery mogą w tej samej chwili wczytać ten sam stan początkowy `S0`, bezbłędnie wyliczyć w czystych funkcjach dwa wykluczające się stany `S1_a` i `S1_b`, a następnie nadpisać się nawzajem w bazie podczas `save()`, prowadząc do `Lost Update` lub `Write Skew`.

4. **Dlaczego autorzy Domain Drivers odrzucają implementację agregatu na frontendzie, ale uznają proceduralny skrypt SQL w bazie danych za pełnoprawny agregat?**
   $\rightarrow$ **Odpowiedź:** Frontend znajduje się najdalej od źródła prawdy (wymagałby transferu współdzielonego stanu z bazy i z powrotem), obnaża prywatny algorytm i pozwala użytkownikowi łatwo obejść/zhakować reguły. Z kolei proceduralny **`Transaction Script` wykonujący się bezpośrednio w bazie danych** działa tuż przy źródle danych, pilnuje prywatności tabel i atomowo weryfikuje komplet niezmienników przed zapisem — spełnia więc wszystkie cele jednostki spójności, będąc pełnoprawnym agregatem.

5. **Jakie są główne wady, a jaka jest kluczowa zaleta zaimplementowania agregatu bezpośrednio w bazie danych (slajdy 18–21)?**
   $\rightarrow$ **Odpowiedź:** Dla typowego zespołu programującego obiektowo lub funkcyjnie agregat w bazie danych jest zazwyczaj **mniej ekspresyjny, trudniejszy do przetestowania oraz trudniejszy do zmiany/ewolucji**. Jego rozstrzygającą zaletą jest natomiast **wydajność**: eliminacja transferu dużych wolumenów danych przez sieć do warstwy aplikacji i z powrotem oraz skrócenie czasu trwania blokad, co bywa niezbędne przy agregatach o złożonej konstrukcji lub regułach obejmujących bardzo wiele rekordów.

6. **Dlaczego regułę unikalności loginu (`Nicknames`) przenosimy do bazy danych jako `UNIQUE (username)` i jak warstwa aplikacji musi współpracować z tym ograniczeniem przy wyścigu żądań?**
   $\rightarrow$ **Odpowiedź:** Egzekwowanie globalnej unikalności w obiektowym agregacie `Nicknames` w aplikacji wymagałoby przy każdej rejestracji zablokowania całej tabeli i wciągnięcia wszystkich istniejących loginów przez sieć do kolekcji `Set<String>` w pamięci RAM, co zabiłoby wydajność i skalowalność. Przeniesienie reguły do `UNIQUE (username)` deleguje weryfikację do szybkiego indeksu B-Tree w silniku bazy, jednak przy równoległym wstawieniu duplikatu baza **rzuca twardy wyjątek naruszenia więzów integralności (`UniqueViolation` / `IntegrityError`)**, który warstwa aplikacji nadal musi jawnie przechwycić i zamienić na biznesową odmowę rejestracji.

7. **Jak wygląda rozszerzone drzewo klasyfikacji wzorca `Domain Model` ze slajdu 27 i jak ujęcie to poszerza klasyczną dychotomię Martina Fowlera?**
   $\rightarrow$ **Odpowiedź:** Podczas gdy Martin Fowler utożsamiał `Domain Model` wyłącznie z obiektowym modelem bogatym i przeciwstawiał go `Transaction Scriptowi`, Domain Drivers traktują **`Domain Model`** nadrzędnie jako każdy świadomy model rozwiązania problemu domenowego i dzielą go na dwie gałęzie: **`Procedural Code`** (obejmujący **`Transaction Script`** — np. w SQL — oraz **`Anemic Model`** z serwisami na prywatnych tabelach) oraz **`Rich Domain Model`** (obejmujący **`Object-Oriented`** — używany w 99% agregatów — oraz **`Functional`**). Pokazuje to, że klasyczny obiektowy graf obiektów jest najczęstszym, lecz tylko jednym ze szczególnych przypadków szerszego wzorca jednostki spójności.
