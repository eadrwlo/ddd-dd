# M09L06 – Rywalizacja o zasoby – Strategia testowania, Application Services, Domain Services, Policies i inne

- **Moduł:** 09 – Rywalizacja o Zasoby (Jednostki spójności - czyli agregaty) (`M09L06`)
- **Prezentacja:** [`DD_M09L06_prezentacja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L06_prezentacja.pdf)
- **Transkrypcja:** [`DD_M09L06_transkrypcja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L06_transkrypcja.pdf) / [`DD_M09_transkrypcje.md`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09_transkrypcje.md#L137-L171)
- **Nagranie audio:** [`DD_M09L06.mp3`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L06.mp3)
- **Mapa szkolenia:** [`DD_DomainDrivers_mapa.png`](file:///home/user/Pulpit/My/DDD/DD_DomainDrivers_mapa.png)
- **Powiązany kod (`SmartSchedule`):**
  - Fasada i orkiestracja przypadków użycia (tag `allocation-facade`): `git show allocation-facade:smartschedule/allocation/allocation_facade.py`
  - Agregat `ProjectAllocations` i jego wewnętrzne elementy: [`project_allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L26-L120)

> **Złota myśl do zeszytu:** *„Elementy konstrukcyjne są środkiem, a nie celem. Jeśli rozumiesz, jakie klasy problemów separujesz (orkiestrację od rywalizacji o zasoby i od transformat), unikniesz jałowych sporów definicyjnych na code review i łatwo zmienisz decyzję implementacyjną, gdy pojawi się realna potrzeba.”*

> **Cel lekcji w pigułce:** Lekcja domyka taktyczne otoczenie jednostki spójności (agregatu). Pokazuje, skąd naturalnie wynika **Application Service** (GRASP Controller) jako integrator z bazą i światem zewnętrznym, czym w praktyce różni się od **Domain Service** (testowalność bez zależności vs integracja z innymi modułami), jak rozróżniać **Encje** od **Value Objects** przy użyciu pragmatycznej reguły kciuka, jak testować agregaty (*output-based* vs *indirect state-based*) oraz jak łączyć agregat z innymi klasami problemów przy użyciu **Policy** i **Specification** bez łamania granic spójności.

---

## 1. Serwis aplikacyjny (`Application Service`) i GRASP Controller (Slajdy 2–12, 22–28)

Gdy mamy już dobrze zaprojektowany agregat broniący niezmienników rywalizacji o zasoby, pojawiają się pytania czysto operacyjne: *kto go z bazy danych wyciąga, kto go zapisuje, kto zakłada transakcje i kto wysyła zdarzenia?*

W podejściu proceduralnym logika rywalizacji o zasoby (`if (alreadyAllocated)`, `if (!timeslot.within(...))`) jest wymieszana w jednej metodzie z logiką procesową/integracyjną (ładowanie i blokowanie danych, transakcja, zapis, logowanie). Zgodnie z ideą **separacji klas problemów**, po oddzieleniu kodu rywalizacji do agregatu zostaje nam warstwa integracyjna — i tym właśnie jest **Application Service**:

- **Rola w architekturze:** prosty orkiestrator przypadku użycia (*GRASP Controller* — **nie mylić z kontrolerem HTTP!**).
- **Odpowiedzialności (`slajdy 5–10`):**
  1. Koordynuje proces biznesowy (cykl: *load $\rightarrow$ invoke command $\rightarrow$ save*),
  2. Komunikuje się ze światem zewnętrznym,
  3. Zakłada transakcje (`@Transactional` / *Unit of Work*),
  4. Sprawdza bezpieczeństwo (*security*),
  5. Loguje informacje techniczne,
  6. Wysyła zdarzenia domenowe/integracyjne,
  7. Odświeża widok / projekcję odczytową.

Orkiestrator aplikacyjny pojawia się nie tylko przy rywalizacji o zasoby, ale też przy **transformatach** (np. `PlanningFacade`: wyjęcie `Project` z bazy $\rightarrow$ wyliczenie harmonogramu przez `StageParallelization` $\rightarrow$ zapis).

### Pragmatyzm zamiast puryzmu: `AllocationFacade` vs `PlanChosenResources` (Slajdy 22–28)
- **Nie zawsze potrzebujesz osobnych klas serwisów aplikacyjnych na starcie:** w kodzie z tagu `allocation-facade` (`AllocationFacade`) metody `allocate_to_project`, `release_from_project` i `edit_project_dates` same pełnią rolę prostych procedur orkiestracyjnych (pobranie agregatu, wywołanie komendy, zapis). Rozbijanie ich na 3 osobne klasy na tym etapie niczego nie ułatwi.
- **Zasada przygotowania:** lepiej mieć kod *przygotowany* na łatwe rozdzielenie w 3 minuty, gdy zajdzie potrzeba, niż mnożyć klasy na zapas. Przykładem pragmatycznego wydzielenia jest `PlanChosenResources` w module `planning` — jedna klasa grupująca dwa powiązane orkiestratory planowania zasobów (`defineResourcesWithinDates` oraz `adjustStagesToResourceAvailability`).

---

## 2. `Domain Service` vs `Application Service` — patrz na cel, nie na etykietki (Slajdy 13–21)

Spory na *code review* o to, „czy ta klasa to jeszcze serwis aplikacyjny, czy już domenowy”, są zwykle jałowe, jeśli oderwiemy je od **celu wydzielenia serwisu**:

| Cecha / Pytanie | `Domain Service` | `Application Service` |
|---|---|---|
| **Główny cel wydzielenia** | Enkapsulacja powtarzającej się logiki domenowej angażującej kilka obiektów oraz **testowalność jednostkowa bez zewnętrznych zależności** (`slajd 16`). | Orkiestracja przypadku użycia, integracja modułów, zarządzanie transakcją, bezpieczeństwem i I/O. |
| **Wejście i wyjście** | Operuje wyłącznie na **obiektach modelu domeny** (np. `Resource`, `ResourceAvailability`), a nie na parametrach requestu czy ID do pobrania z bazy. | Przyjmuje ID / DTO / komendy, ładuje agregaty z repozytoriów i woła fasady innych modułów. |
| **Stan i zależności** | **Bezstanowy**, brak zależności od bazy, sieci czy fasad zewnętrznych modułów. | Może zależeć od repozytoriów, `Clock`, publikatora zdarzeń i fasad innych modułów (np. `AvailabilityFacade`). |
| **Przykład graniczny (`slajd 18`)** | Gdy logika wymaga sięgnięcia do `AvailabilityFacade`, nie da się jej już przetestować bez zależności — technicznie rozwiązuje więc **problem integracyjny** i staje się (mniejszym) **serwisem aplikacyjnym**, mimo że nadal służy reużyciu sekwencji operacji. | `AllocationFacade`, `PlanChosenResources`. |

---

## 3. Encje vs `Value Objects` i reguła kciuka dla agregatów (Slajdy 29–41)

1. **Encje (`slajdy 30–34`):**
   - Mają własną **tożsamość**, są porównywane przez **identyfikator** i **zmieniają się w czasie**, zachowując ciągłość tego samego bytu (np. `ProjectAllocations` identyfikowane przez `ProjectAllocationsId`).
   - **Korzeń jednostki spójności (Aggregate Root) jest zawsze encją**, ponieważ ładujemy go przez ID i pamiętamy kolejne stany jego życia.
   - Nawet w stylu **niemutowalnym** (`slajd 36`: `newState = loaded.allocate(...)`, `save(newState)`) pojęcie koncepcyjnie pozostaje encją, bo w bazie danych aktualizujemy stan dokładnie tego samego bytu.
2. **Reguła kciuka dla wnętrza agregatu (`slajdy 38–41`):**
   > **„Załóż, że da się zbudować agregat z samych value objectów. Ewentualnie wyprowadź się z błędu.”**
   - **Przykład `User.identities` (`slajd 38`):** numery telefonu, e-mail i login mogą technicznie leżeć w osobnej tabeli bazodanowej, ale semantycznie warto traktować je jako **Value Objects** (wymieniane przy zmianie, bez własnego cyklu życia) — co często pozwala wręcz zapisać je w jednej kolumnie `JSON`.
   - **Przykład `AllocatedCapability` w `ProjectAllocations` (`slajd 41`, [`project_allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L70-L79)):** mimo że obiekt trzyma `allocated_capability_id` oraz `resource_id`, nie śledzimy jego indywidualnego cyklu życia ani zmian stanu — dodajemy go do kolekcji albo z niej usuwamy. Technicznie zachowuje się jak **Value Object**. Co ważniejsze: spór, czy to „jeszcze encja, czy już VO”, ma drugorzędne znaczenie wobec tego, czego pilnuje jednostka spójności oraz ile danych wczytujemy i mutujemy.

---

## 4. Strategia testowania agregatu i publikacja zdarzeń (Slajdy 42–50)

### 4.1. `Output-based` vs `Indirect State-based` (`slajdy 43–45, 49–50`)
- Przy **transformacie** (brak stanu) oczywistą strategią testowania jest **output-based** — sprawdzamy wynik funkcji dla zadanych danych wejściowych.
- Przy **agregacie** sprawa jest subtelniejsza. Testując metodę komendy (np. `allocations.allocate(...)`), często sprawdzamy zwracany wynik (`Optional<CapabilitiesAllocated>` — lub inny *result object* / flagę / wyjątek zależnie od konwencji zespołu). Na pierwszy rzut oka wygląda to jak *output-based*.
- **Kluczowa obserwacja (`slajd 50`):** w testach takich jak `allocatingHasNoEffectWhenCapabilityAlreadyAllocated` najpierw w sekcji `given`/`and` wprowadzamy agregat w określony stan (pierwsza alokacja), a w sekcji `when` wywołujemy drugą alokację i sprawdzamy pusty wynik. W ten sposób **przez output testujemy niejawnie stan (pamięć) agregatu** — jest to więc strategia **`indirect state-based`**.
- **Czy wolno użyć gettera w teście?** Jeśli getter zdradza niestabilne szczegóły implementacyjne, to koszt. Ale jeśli agregat udostępnia stabilne biznesowo zapytanie (np. `missing_demands()`), użycie go w asercji testowej bywa rozsądnym kompromisem dającym bezpieczeństwo bez nadmiernego przecieku wnętrza.

### 4.2. Publikacja zdarzeń a transakcyjność (`slajdy 46–48`)
Czy zdarzenia lepiej publikować **ze środka agregatu**, czy **zwracać je jako wynik i publikować w serwisie aplikacyjnym**?
- Z perspektywy poprawności systemu **nie ma to znaczenia**, pod warunkiem zachowania transakcyjności (np. przez **Outbox Pattern** — zapisanie zdarzenia w tej samej transakcji bazodanowej co zmiana stanu agregatu i dostarczenie go konsumentom dopiero po pomyślnym zatwierdzeniu transakcji).

---

## 5. Łączenie klas problemów: `Policy` i `Specification` (Slajdy 51–61)

1. **Zakaz wstrzykiwania serwisów do agregatu (`slajdy 53–59`):**
   - Jeśli agregat miałby w środku wołać zewnętrzny serwis (nawet „tylko do odczytu”), zacząłby integrować niezależne zewnętrzne cząstki, które nie są objęte jego atomową transakcją.
   - **Rozwiązanie:** wszelką integrację wykonujemy **nad agregatem** (w serwisie aplikacyjnym), a gotowe wyniki przekazujemy jako parametry do metody agregatu. Kod staje się prostszy w testowaniu i odporny na zmianę źródła danych.
2. **Agregat a prezentacja:**
   - Agregat nie powinien pełnić roli prezentacyjnej (dodatkowe pola do widoku obniżają kohezję i pogarszają wydajność). Na starcie projektu pytanie o braki w agregacie (`missing_demands()`) bywa pragmatyczne, a wraz ze wzrostem złożoności przenosi się je do dedykowanego modelu odczytowego (**CQRS**).
3. **`Policy` (Polityka / Strategia, `slajd 52, 60`):**
   - Służy do **dostrajania reguł spójności agregatu** przy zmienności biznesowej (np. `TimeSlotPolicy policy` wstrzykiwana do `allocate(...)`, która potrafi poluzować lub zaostrzyć dopasowanie przedziałów czasowych; albo `ProjectsAllocations` z implementacjami `CloseToMeetingDemands` / `FarFromDemands`).
   - Może być obliczana przez osobną **transformatę** na podstawie wielu parametrów (prosty *model wielkiej skali*).
4. **`Specification` (Specyfikacja, `slajd 61`):**
   - Klasa domenowa pełniąca rolę **predykatu** odpowiadającego na pytanie, czy inny obiekt domenowy spełnia określone kryteria (np. `Demand.isSatisfiedBy(AvailableResourceCapability)` sprawdzająca kompetencję i mieszczący się `TimeSlot`).
   - **Różnica względem `Policy`:** `Policy` modeluje **zmienność logiki/algorytmu**, a `Specification` — **zmienność zapytań/kryteriów klasyfikacji**. W praktyce najważniejsza jest świadomość konieczności modelowania zmienności, a sama nazwa wzorca służy przede wszystkim precyzyjnej komunikacji w zespole.

---

## 6. Most do *Blue Booka* Erica Evansa

| Pojęcie z lekcji M09L06 | Wzorzec w *Blue Booku* | Kanoniczne ujęcie Evansa i różnice w *Domain Drivers* |
|---|---|---|
| **Application Service (GRASP Controller)** | `LAYERED ARCHITECTURE` (`p. 52–56`) & `SERVICES` (`p. 77`) | Cienka `Application Layer` koordynuje zadania, transakcje i bezpieczeństwo bez trzymania reguł biznesowych. *Domain Drivers* nazywa ją jawnie orkiestratorem i ostrzega przed mnożeniem klas serwisów dla prostych metod fasady. |
| **Domain Service** | `SERVICES` (`p. 75–78`) | Bezstanowa operacja nazwana w *Ubiquitous Language*, której wejściem i wyjściem są obiekty domenowe. *DD* podkreśla cel pragmatyczny: możliwość testowania bez zależności zewnętrznych (stąd zależność od `AvailabilityFacade` spycha serwis z powrotem do roli integracyjnej/aplikacyjnej). |
| **Encje vs Value Objects w agregacie** | `ENTITIES` (`p. 65–69`) & `VALUE OBJECTS` (`p. 70–74`) & `AGGREGATES` (`p. 89–97`) | Evans wyróżnia lokalną tożsamość encji wewnętrznych wewnątrz agregatu i opisuje kontekstowy test `Address` (`p. 72`). *Domain Drivers* idzie krok dalej ku minimalizmowi: zaleca domyślnie budować wnętrze agregatu z **samych Value Objects**, traktując np. `AllocatedCapability` czy `User.identities` jako VO bez śledzenia cyklu życia. |
| **Polityka w agregacie** | `STRATEGY (AKA POLICY)` (`p. 219–222`) | Wymienna reguła biznesowa oddzielona od głównego procesu, gdy warianty należą do języka domeny. W *DD* stanowi główny most między klasą **Transformacji** (obliczenie parametrów polityki) a klasą **Rywalizacji o zasoby** (egzekucja reguły w agregacie). |
| **Predykat dopasowania (`Demand.isSatisfiedBy`)** | `SPECIFICATION` (`p. 158–169`) | Predykat `isSatisfiedBy` używany do walidacji, selekcji w `Repository` i generowania rozwiązań (`p. 160–169`), uzupełniany o styl deklaratywny (`p. 193–199`). W *DD* kluczowe jest rozróżnienie: `Specification` dla zmienności zapytań/kwalifikacji vs `Policy` dla zmienności zachowania. |

---

## 7. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi z lekcji)

1. **Jaką rolę pełni `Application Service` (GRASP Controller) w odniesieniu do jednostki spójności i dlaczego nie należy mylić go z kontrolerem HTTP?**
   - **Odpowiedź:** `Application Service` jest orkiestratorem przypadku użycia w warstwie aplikacji (oddzielonym od protokołu transportowego takiego jak HTTP): ładuje agregat z bazy, zakłada transakcję, sprawdza bezpieczeństwo, wywołuje komendę na agregacie, zapisuje stan oraz może logować, wysyłać zdarzenia i odświeżać widok.

2. **Jaka jest praktyczna różnica między `Domain Service` a `Application Service` z perspektywy celu projektowego?**
   - **Odpowiedź:** `Domain Service` to bezstanowa klasa przyjmująca i zwracająca wyłącznie obiekty domenowe, co pozwala testować ją jednostkowo bez zależności zewnętrznych; gdy jednak operacja wymaga sięgnięcia do zewnętrznego modułu (np. przez `AvailabilityFacade`), traci tę niezależność i pełni już rolę integracyjną właściwą dla `Application Service`.

3. **Jak brzmi reguła kciuka z M09L06 dotycząca projektowania wnętrza agregatu z encji i `Value Objects`?**
   - **Odpowiedź:** *„Załóż, że da się zbudować agregat z samych Value Objectów, a ewentualnie później wyprowadź się z błędu.”* Dzięki temu unikamy zbędnego śledzenia cyklu życia wewnętrznych elementów (jak `AllocatedCapability` czy `User.identities`), traktując je jako wymienialne wartości zamiast osobnych encji.

4. **Dlaczego testowanie agregatu poprzez sprawdzanie zwracanego wyniku (np. pustego `Optional<CapabilitiesAllocated>` przy drugiej próbie alokacji) nie jest czystym testem `output-based`?**
   - **Odpowiedź:** Ponieważ wynik w sekcji `when` zależy od stanu, w jaki agregat został wcześniej wprowadzony w sekcji `given`/`and` — w rzeczywistości jest to strategia **`indirect state-based`**, w której poprzez odpowiedź komendy weryfikujemy poprawność wewnętrznej pamięci (stanu) agregatu.

5. **Od czego zależy to, czy zdarzenia domenowe wolno publikować ze środka agregatu, czy lepiej zwracać je do serwisu aplikacyjnego?**
   - **Odpowiedź:** Z punktu widzenia niezawodności nie ma to znaczenia, pod warunkiem zachowania atomowej transakcyjności między zapisem stanu agregatu a publikacją zdarzenia — na przykład poprzez zastosowanie wzorca **Outbox Pattern**, który gwarantuje dostarczenie zdarzeń dopiero po pomyślnym zatwierdzeniu transakcji.

6. **Dlaczego nie powinniśmy wstrzykiwać serwisów (nawet wyłącznie odczytowych) do wnętrza agregatu?**
   - **Odpowiedź:** Ponieważ agregat ma chronić spójność w granicach swojej atomowej transakcji, a nie integrować niezależne zewnętrzne źródła danych; integrację wykonuje się **nad agregatem** (w warstwie aplikacji), przekazując do metody agregatu gotowe wartości lub polityki.

7. **Czym różni się `Policy` od `Specification` w taktycznym DDD i kiedy nazewnictwo między nimi ma największe znaczenie?**
   - **Odpowiedź:** `Policy` (`Strategy`) modeluje wymienną **logikę lub algorytm** sterujący zachowaniem (np. `TimeSlotPolicy` dostrajająca tolerancję przedziałów czasowych), natomiast `Specification` jest **predykatem** modelującym zmienność zapytań i kryteriów kwalifikacji (np. `Demand.isSatisfiedBy`). Ścisłe rozróżnienie nazw jest kluczowe przede wszystkim dla precyzyjnej komunikacji w zespole.
