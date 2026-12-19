# Moduł 06, Lekcja 04: Logiczne poziomy integracji kontekstów

> **Powiązane materiały:**
> - Mapa całego szkolenia: [`../DD_DomainDrivers_mapa.png`](../DD_DomainDrivers_mapa.png)
> - Prezentacja: [`DD_M06L04_prezentacja.pdf`](./DD_M06L04_prezentacja.pdf)
> - Transkrypcja PDF: [`DD_M06L04_transkrypcja.pdf`](./DD_M06L04_transkrypcja.pdf)
> - Transkrypcja zbiorcza: [`DD_M06_transkrypcje.md`](./DD_M06_transkrypcje.md#L138-L211)
> - Nagranie audio: [`DD_M06L04.mp3`](./DD_M06L04.mp3)
> - Kod `SmartSchedule` (Python): [`../python/smartschedule/planning/parallelization/stages_to_nodes.py`](../python/smartschedule/planning/parallelization/stages_to_nodes.py), [`../python/smartschedule/sorter/graph_topological_sort.py`](../python/smartschedule/sorter/graph_topological_sort.py), [`../python/smartschedule/optimization/weight_dimension.py`](../python/smartschedule/optimization/weight_dimension.py), [`../python/smartschedule/simulation/available_resource_capability.py`](../python/smartschedule/simulation/available_resource_capability.py), [`../python/smartschedule/shared/timeslot/time_slot.py`](../python/smartschedule/shared/timeslot/time_slot.py), [`../python/smartschedule/shared/capability/capability.py`](../python/smartschedule/shared/capability/capability.py)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji

Gdy zespoły zaczynają integrować moduły, niemal odruchowo wskakują w dyskusje techniczne: *„REST czy Kafka?”, „RabbitMQ z Outbox Pattern czy lokalny cache?”*. W tej lekcji autorzy rozkładają integrację kontekstów na **4 logiczne poziomy (lejek decyzyjny)** — od najwyższego (**Kto do kogo się dostosowuje?**) aż po najniższy (**Jakie narzędzie?**) — i udowadniają, że **błędy popełnione na najwyższym poziomie lawinowo propagują się w dół**. W efekcie programiści budują coraz bardziej skomplikowaną infrastrukturę techniczną tylko po to, aby przykryć źle ustawioną zależność logiczną między modelami.

> [!IMPORTANT]
> **Złota zasada lekcji:**
> **Wyeliminowanie *Temporal Couplingu* (wiązania w czasie) nie eliminuje *Logical Couplingu* (zależności logicznej).**
> Zamiana synchronicznego zapytania REST na zdarzenia przesyłane przez brokera wiadomości zmienia jedynie fizyczny kierunek przepływu danych oraz atrybuty jakościowe — **nie zmienia tego, kto jest właścicielem języka i kto do kogo musi się dostosowywać**.

---

## 2. Scenka otwierająca: Brajan, Marian i pułapka niższego poziomu (slajdy 2–3, 19–25)

### Co zaproponował Brajan?
- Brajanowi nie podobało się, że moduł `Simulation` odpytuje `Allocation` synchronicznie przez REST (*Temporal Coupling* — oba moduły muszą działać w tym samym momencie).
- Marian skwitował to klasycznie: *„Mówiłem zrobić w jednym module i twoje urojone problemy znikają”*.
- Brajan rzucił więc „nowoczesne” rozwiązanie:
  1. Zamiast klastra Kafki (na który klient nie zapłaci) użyjemy **RabbitMQ**.
  2. `Allocation` będzie publikować zdarzenie o zmianie `Demands` i `Allocations` z użyciem **Outbox Pattern**.
  3. `Simulation` będzie odbierać zdarzenia i budować u siebie **lokalny cache** alokacji projektowych (*„cyk, myk, full autonomia”*).

### Diagnoza błędu Brajana (połowiczna racja)
Brajan poruszał się niemal po wszystkich płaszczyznach integracji: rozmawiał o intencji (*Query* vs *Event*), o stylu (*Temporal Coupling*, broker, gwarancje dostarczania, *Outbox Pattern*) i o narzędziach (*Kafka*, *RabbitMQ*), **ale całkowicie pominął najwyższą płaszczyznę — Mapę Kontekstów (`Logical Coupling`)**.
- Spojrzał na system wyłącznie z perspektywy **architektury wdrożeniowej i atrybutów jakościowych**.
- W obu wariantach (zarówno przy REST Query, jak i przy zdarzeniach na RabbitMQ z cache'm) to **ważniejszy model `Simulation` nadal dostosowuje się do logiki i języka modelu `Allocation`**.
- Tymczasem Brajan powinien zacząć od najwyższego poziomu: **odwrócić zależność logiczną**, tak aby to `Allocation` dostosowywało się do `Simulation`, przenosząc **właścicielstwo języka komunikatu** na model `Simulation`.

---

## 3. Cztery logiczne poziomy integracji — lejek decyzyjny (slajdy 4–18, 25–34)

Podejmowanie decyzji integracyjnych przypomina **lejek** (stożek możliwości zawężający się na każdym kroku): każda decyzja na wyższym poziomie ogranicza i ukierunkowuje wybory poniżej. Idąc od góry w dół, podejmujemy decyzje jako wynik praktyki inżynieryjnej, a nie „tegorocznej mody”.

```mermaid
flowchart TD
    L1["<b>Poziom 1: KTO KOGO? (Mapowanie modeli)</b><br/>Logical (de)coupling • Mapa Kontekstów • Właścicielstwo języka komunikatu"]
    L2["<b>Poziom 2: Z JAKĄ INTENCJĄ? (Lingwistyka komunikacji)</b><br/>Event (Notification / Carried-State) • Query • Command"]
    L3["<b>Poziom 3: W JAKI SPOSÓB? (Styl integracji)</b><br/>System nierozproszony (In-memory) vs System rozproszony (RPC/REST vs Messaging)"]
    L4["<b>Poziom 4: JAKIMI NARZĘDZIAMI? (Technologia)</b><br/>Wywołanie metody / Observer / In-memory Bus • Web frameworks • Kafka / RabbitMQ / ActiveMQ / ZeroMQ"]

    L1 --> L2 --> L3 --> L4
```

### Poziom 1 — Kto kogo? (Mapowanie modeli / `Logical Coupling`)
- Fundamentalne pytanie: **kto do kogo się dostosowuje**, kto jest *Upstreamem*, kto *Downstreamem*, gdzie leży źródło prawdy i **kto jest właścicielem języka komunikatu**?
- To tutaj powstaje najwięcej błędów, które potem próbujemy bezskutecznie przykrywać ciężkimi narzędziami technicznymi (brokerami, cache'ami, wzorcem Outbox).

### Poziom 2 — Z jaką intencją? (Lingwistyka komunikacji — slajdy 18, 26–30)
Analogia do trybów gramatycznych w lingwistyce:

| Cecha | **Zdarzenie (`Event`)** | **Komenda (`Command`)** | **Zapytanie (`Query`)** |
| :--- | :--- | :--- | :--- |
| **Tryb językowy** | Oznajmujący (ogłoszenie faktu z przeszłości) | Rozkazujący (żądanie zmiany w systemie) | Pytający (odczyt obecnego lub przeszłego stanu) |
| **Cel** | Zaraportowanie faktu *(lub transfer stanu — zob. sekcja 6)* | Zmiana stanu / wywołanie zachowania (oczekiwanie rezultatu) | Odczyt danych (nie zmienia stanu, bezpieczne ponawianie) |
| **Właściciel struktury (zazwyczaj)** | **Emiter** (odbiorcy dostosowują się do emitera) | **Konsument** (model wystawiający API) | **Konsument** (model wystawiający API) |
| **Liczba logicznych odbiorców** | **Wielu** (`0..N` — wszyscy lub nikt) | **Jeden logiczny odbiorca** | **Jeden logiczny odbiorca** *(nawet jeśli fizycznie pytamy 5 instancji i czekamy na najszybszą)* |
| **Liczba wysyłających** | **Jeden** (pojedyncze źródło prawdy o zmianie stanu) | **Wielu** | **Wielu** |

> [!WARNING]
> **Małe sprostowanie dotyczące właścicielstwa komunikatu (slajdy 28–29):**
> Popularna w literaturze reguła (*„właścicielem komendy/query jest konsument, a zdarzenia — emiter”*) jest **uproszczeniem**, które nie uwzględnia **Mapy Kontekstów** ani wpływu otoczenia biznesowego!
> - Jeśli faktycznie jesteś niezależnym *Upstreamem* (np. *Open-Host Service* lub własny *Published Language*), sam decydujesz o kształcie swoich komend, zapytań i eventów.
> - Jeśli jednak jesteś w **mocno wymagającej relacji *Customer–Supplier***, współpracujesz ze **strategicznym partnerem** lub podlegasz **potężnemu regulatorowi**, to **on** potrafi narzucić Ci kształt przyjmowanej komendy albo emitowanego zdarzenia.

### Poziom 3 — W jaki sposób? (Styl integracji — slajd 18)
Każdą z trzech intencji (*Event*, *Command*, *Query*) można wysłać zarówno w świecie nierozproszonym, jak i rozproszonym:

| Cecha | **System nierozproszony (`In-memory`)** | **System rozproszony: `RPC / REST(ish)`** | **System rozproszony: `Messaging` (Broker)** |
| :--- | :--- | :--- | :--- |
| **Wiązanie w czasie (*Temporal Coupling*)** | **Tak** (moduły działają w jednym procesie i muszą działać jednocześnie) | **Tak** (obie usługi muszą działać w momencie wywołania) | **Nie (*Temporal Decoupling*)** — broker dostarczy wiadomość niezależnie od czasu działania stron |
| **Wiązanie w przestrzeni (*Spatial Coupling*)** | **Tak** | **Tak** (nadawca musi znać adres odbiorcy) | **Nie (*Spatial Decoupling*)** — moduły nie muszą znać swoich fizycznych adresów |
| **Izolacja porażek (*Failure Isolation*)** | **Brak** (błąd/OOM w jednym module kładzie drugi) | **Tak** *(uwaga na kaskadowe odpytywanie niedziałającej usługi — widoczne na Mapie Modeli!)* | **Tak** |
| **Gwarancja dostarczania** | **`Exactly-once`** + transakcyjność | Brak `exactly-once` $\rightarrow$ **`at-most-once`** lub **`at-least-once`** (+ Inbox/Outbox) | Brak `exactly-once` $\rightarrow$ **`at-most-once`** lub **`at-least-once`** (+ Inbox/Outbox) |
| **Synchroniczność** | Zazwyczaj synchroniczne *(chyba że IPC/async między procesami — wtedy w praktyce świat rozproszony)* | **`Sync` lub `Async`** *(nawet REST może być asynchroniczny — zależy tylko od tego, czy wątek nadawcy się blokuje!)* | **`Async`** |
| **Wersjonowanie schematu** | Zazwyczaj zbędne (refaktoryzacja metody zmienia wywołania) | **Wymagane** (umowa na schemat między usługami) | **Wymagane** (umowa na schemat między usługami) |
| **Złożoność wdrożenia i debugowania** | **Najłatwiejsze** do implementacji, zmiany i debugowania | **Łatwe** do implementacji, zmiany i debugowania | **Najtrudniejsze** (dodatkowy komponent infrastruktury w postaci brokera) |

### Poziom 4 — Jakimi narzędziami? (Technologia — slajd 18)
- **In-memory:** zwykłe wywołanie metody, wzorzec Obserwatora (*Observer pattern*), wewnątrzprocesowe szyny *In-memory Event Bus* i *Command Bus* (będące często rozszerzeniem wzorca Obserwatora).
- **RPC / REST(ish):** zależne od technologii frameworki webowe.
- **Messaging:** brokery i biblioteki wiadomości (*Kafka*, *RabbitMQ*, *ActiveMQ*, *ZeroMQ*).

---

## 4. Zdarzenia opresyjne (*Oppressive Events*) i efekt domina w lejku (slajdy 27, 30–33)

### Czym jest zdarzenie opresyjne?
Wyobraźmy sobie, że kontekst `Simulation` mówi do `Allocation`: *„Jeśli chcesz ze mnie skorzystać, wyślij mi zdarzenie `Poproszono o symulację` / `Zapytano o symulację`”*.
- Udajemy tu, że właścicielem komunikatu jest `Allocation` (bo formalnie wysyła *Event*), ale w rzeczywistości **mówi ono językiem `Simulation` i dokładnie wie, co ma się wydarzyć**.
- Czym takie zdarzenie różni się od komendy `Zasymuluj`? **Niczym!** Jest to tzw. **zdarzenie opresyjne (*Oppressive Event*)**.
- Argument *„ale event mogę wysłać asynchronicznie na Kafkę”* również upada — technicznie komendę też można wysłać asynchronicznie, choć w przypadku komendy zazwyczaj od razu oczekujemy jej wyniku.

### Heurystyka wyboru intencji (slajd 31)
> **„Jeśli znasz następny krok procesu — użyj komendy.”**
> A jeśli operacja dodatkowo **nie zmienia stanu systemu** (jak symulacja, która wyłącznie zwraca wynik obliczeń), to technicznie potrzebujesz nawet **Query**, a nie komendy!

### Efekt domina w lejku decyzyjnym (dlaczego zła intencja psuje niższe warstwy)
- Jeśli zamiast **Query** błędnie wybierzesz **Command** (dla bezstanowej symulacji), a na 3. poziomie wybierzesz styl **REST po HTTP**, to aby być spójnym z semantyką REST, dla komendy zmieniającej stan użyjesz **`HTTP POST`** zamiast bezpiecznego **`HTTP GET`**.
- **Skutek:** tracisz naturalne możliwości **cache'owania po HTTP**! Każda decyzja u góry lejka realnie zawęża i ogranicza opcje poniżej.

---

## 5. A co, jeśli nie masz sprawczości na poziomach 2–4? (slajdy 35–36)

W realnych projektach często zastajemy odgórne decyzje korporacyjne: *„U nas używamy Kafki i integrujemy się zdarzeniami”* — poziomy 2, 3 i 4 są zabetonowane.
- **Dobra wiadomość:** w takich organizacjach bardzo często **nie podjęto jeszcze najważniejszej decyzji (Poziom 1)** — kto do kogo się dostosowuje.
- **Przykład banku ratalnego:**
  - Nasz sklep integruje się z bankiem obsługującym pożyczki ratalne.
  - Architekci narzucili: bank woła nasze **REST API** jedną, nic niemówiącą komendą **`changeStatus`** za każdym razem, gdy wniosek przesuwa się dalej po ich stronie (choć semantycznie to powinno być zdarzenie!).
  - Wszystkie decyzje na poziomach 2–4 są „średnie”, a my nie możemy ich zmienić.
  - **Pragmatyczny ratunek:** zawsze możemy niskim nakładem pracy postawić na granicy naszego kontekstu **cienką warstwę Anti-Corruption Layer (ACL)**, która przetłumaczy zgniłą komendę `changeStatus` na sensowne, domenowe zdarzenie w naszym języku (np. **`Zaakceptowano`**) i dopiero taki czysty komunikat wpuści w głąb naszej aplikacji.

---

## 6. Dwa typy zdarzeń integracyjnych (slajdy 37–43)

Nie każde zdarzenie niesie taką samą propagację modelu. Autorzy rozróżniają dwa typy zdarzeń integracyjnych (celowo pomijając zdarzenia **Event Sourcingowe**, których **nie używamy do integracji między modelami**; temat zdarzeń publicznych i prywatnych powróci w dalszej części kursu):

```java
// 1. Event Notification (slajd 38) — szczupłe, minimalna propagacja modelu
record CapabilitiesAllocated(
    ...,
    ProjectAllocationsId projectId,
    Set<AllocatedCapability> allocatedCapability
) {}

// 2. Event-Carried State Transfer (slajdy 39, 41) — cały wynikowy stan projektu
record ProjectAllocationsChanged(
    ...,
    ProjectAllocationsId projectId,
    Demands demands,
    Allocations allocations
    // ...entire state of the project...
) {}
```

### 6.1. `Event Notification` (Powiadomienie o fakcie)
- Zawiera wyłącznie metadane oraz niezbędne identyfikatory (np. `projectId` i `allocatedCapability`).
- **Zaleta:** minimalna propagacja modelu i szczegółów implementacyjnych.
- **Kiedy stosować:** gdy konsumenta interesuje **konkretny fakt biznesowy** (subskrybuje konkretny typ zdarzenia, np. `CapabilitiesAllocated`, i ignoruje pozostałe).

### 6.2. `Event-Carried State Transfer` (Transfer stanu w zdarzeniu)
- Przesyła cały wynikowy stan obiektu po zmianie (`Demands`, `Allocations`).
- **Dwie groźne pułapki:**
  1. **„Published” is worse than „public” (slajd 40):** Nawet jeśli klasy `Demands` i `Allocations` są dobrze schowane i niepubliczne w kodzie, to **zserializowanie ich np. do JSON sprawia, że stały się opublikowane**. To jest gorsze niż słowo kluczowe `public`, bo przy `public` przynajmniej nie udajemy, że są prywatne!
  2. **Duplikacja logiki przy szukaniu faktów (slajd 41):** Aby dowiedzieć się, co właściwie zaszło (np. czy kogoś dodano, czy usunięto), konsument musi parsować każde zdarzenie, składać ze sobą dwa kolejne stany i przeliczać informacje (`demands.missingDemands(allocations)`), co wraca jak bumerang do problemu **rozsynchronizowania źródła prawdy**.
- **Kiedy *Event-Carried State Transfer* ma jednak pełny sens?**
  - Gdy konsumenta **nie interesuje konkretny fakt, lecz zawsze wynikowy stan** — bo buduje **lokalną kopię danych (cache)**.
  - W przypadku cache'a sprzężenie struktur jest **intencjonalne i akceptowalne** (ideą cache'a jest posiadanie wiernej kopii modelu). Jest to w praktyce bardziej wyrafinowana replikacja przez bazę danych — bardzo zbliżona do techniki **Change Data Capture (CDC)**.

---

## 7. Podsumowanie kryteriów i pierwsze decyzje na Mapie Kontekstów `SmartSchedule` (slajdy 44–62)

### 4 rzeczy, o których trzeba pamiętać przy definiowaniu Mapy Kontekstów (slajdy 45–49)
1. **Logiczne wiązanie (*Logical Coupling*)** — to coś zupełnie innego niż wiązanie w czasie (*Temporal Coupling*).
2. **Dojrzałość i liczebność zespołów** — im mniej zespołów i im bardziej są dojrzałe, tym łatwiej o bezpieczną współpracę.
3. **Atrybuty jakościowe** — to one (a nie moda) definiują wybór stylu integracji na poziomie 3.
4. **Wpływy regulatorów i ważnych partnerów** — potrafią narzucić kierunek zależności i kształt kontraktu.

### Pierwsza wersja Mapy Kontekstów `SmartSchedule` (slajdy 50–62)

```mermaid
flowchart TD
    PL["<b>Planning</b> (CRUD/STATE + Parallelization)<br/><i>Keywords: Project, Stage, Stages, ParallelStages, Schedule</i><br/>Downstream • ACL: <b>StagesToNodes</b>"]
    SRT["<b>Sorter</b> (TRANSFORMATION — Generic Core)<br/><i>Keywords: Graph Topological Sort, Node, Nodes</i><br/>Upstream • <b>OHS</b>"]
    SIM["<b>Simulation</b> (Core Domain)<br/><i>Keywords: SimulatedProject, SimulatedCapability</i><br/>Upstream / Supplier • <b>OHS? (+ PL?)</b><br/>Mutually dependent • <b>Partnership</b>"]
    OPT["<b>Optimization</b> (TRANSFORMATION — Generic)<br/><i>Keywords: TotalCapacity, WeightDimension, CapacityDimension, Item</i><br/>Mutually dependent • <b>Partnership</b>"]
    SH["<b>Shared</b><br/>TimeSlot (<i>Shared Kernel</i>)<br/>Capability (<i>Published Language</i>)"]

    PL -- "ACL (StagesToNodes) -> OHS" --> SRT
    SIM <-->|"Partnership (ten sam zespół)"| OPT
    PL -.-> SH
    SIM -.-> SH
    OPT -.-> SH
```

Konkretne decyzje podjęte przez Domain Drivers (i zabezpieczone testem architektury ArchUnit — slajd 62):
1. **`Sorter` (`Graph`) $\rightarrow$ `Open-Host Service (OHS)`:** generyczny algorytm obliczeniowy (sortowanie topologiczne + usuwanie krawędzi tworzących cykle / *Feedback Arc Set*), aby nie stał się modułem specjalistycznym pod jednego klienta (`Planning`). Nie może zależeć od żadnej innej warstwy.
2. **`Planning` $\rightarrow$ `Anti-Corruption Layer (ACL)` w [`StagesToNodes`](../python/smartschedule/planning/parallelization/stages_to_nodes.py):** `Planning` (sam w sobie moduł CRUD-owy z obliczeniowym `Parallelization`) nie polega bezpośrednio na generycznym API sortera, bo API sortera prawdopodobnie będzie się rozrastać (np. o wagi krawędzi). Klasa `StagesToNodes` tłumaczy reguły harmonogramu na krawędzie grafu i **uniezależnia** `Planning` od `Sortera`.
3. **`Optimization` $\leftrightarrow$ `Simulation` $\rightarrow$ `Partnership` (na ten moment):** choć `Optimization` to generyk i intuicja podpowiada *OHS*, na razie służy wyłącznie symulacjom, nie wiadomo jeszcze, czy to docelowy algorytm, a oba moduły najpewniej rozwija **jeden zespół** — więc relacja *Partnership* jest tu pragmatyczna i bezpieczna.
4. **`Simulation` $\rightarrow$ `Open-Host Service (OHS)` (ewentualnie z `Published Language`):** ponieważ symulacje są kluczowym elementem systemu (używanym w fazie planowania, alokacji, a nawet ofertowania), powinny pozostać maksymalnie niezależne i wystawiać generyczne *OHS* (np. pozwalając klientom wstrzykiwać własne wymiary `WeightDimension` / `CapacityDimension`).
5. **`TimeSlot` ([`time_slot.py`](../python/smartschedule/shared/timeslot/time_slot.py)) $\rightarrow$ `Shared Kernel`:** pojawia się niemal w każdym kontekście, ale jest tak banalny (dwa punkty w czasie: *od–do*), że bezpiecznie można go współdzielić.
6. **`Capability` ([`capability.py`](../python/smartschedule/shared/capability/capability.py)) $\rightarrow$ `Published Language (PL)`:** wspólny publiczny język opisujący zdolności (umiejętności, materiały, koparki), używany m.in. w [`AvailableResourceCapability`](../python/smartschedule/simulation/available_resource_capability.py).
7. **Weryfikacja w kodzie (slajd 62 — test ArchUnit):** reguły z Mapy Kontekstów zostają utrwalone w automatycznym teście zależności pakietów (`availability -> shared`, `parallelization -> sorter, shared`, `sorter -> nic`, `simulation -> optimization, shared`, `optimization -> shared`, `shared -> nic`).

---

## 8. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi)

1. **Jak dla trzech intencji komunikacji (*Query*, *Command*, *Event*) rozkłada się krotność nadawców i logicznych odbiorców oraz właścicielstwo struktury komunikatu — i jakie jest kluczowe zastrzeżenie wynikające z Mapy Kontekstów?**
   **Odpowiedź:** *Command* i *Query* mają zazwyczaj wielu wysyłających i **jednego logicznego odbiorcę** (nawet jeśli fizycznie odpytujemy kilka instancji), który jako udostępniający API zazwyczaj decyduje o ich strukturze i języku; z kolei *Event* ma zazwyczaj **jednego emitera** (pojedyncze źródło prawdy o zmianie stanu) oraz od zera do wielu odbiorców, a o jego strukturze zazwyczaj decyduje emiter — z zastrzeżeniem, że regułę tę może odwrócić Mapa Kontekstów (np. wymagająca relacja *Customer–Supplier*, strategiczny partner lub regulator narzucający kształt komendy bądź eventu).

2. **Jakie są fundamentalne różnice i kompromisy między światem nierozproszonym a światem rozproszonym (w stylach RPC/REST oraz Messaging)?**
   **Odpowiedź:** Świat nierozproszony daje transakcyjność i jednokrotne dostarczanie (*exactly-once*), ale wiąże moduły w czasie (*Temporal Coupling*) i propaguje awarie; świat rozproszony daje izolację porażek (choć kaskadowe odpytywanie nadal grozi awarią) i wymaga wersjonowania schematów, ale nie ma gwarancji *exactly-once* (tylko *at-most-once* lub *at-least-once*) — przy czym samo RPC/REST nie usuwa wiązania w czasie (choć może działać asynchronicznie bez blokowania wątku), a dopiero Messaging (broker) usuwa również wiązanie w przestrzeni (*Spatial Coupling* — moduły nie muszą znać swoich fizycznych adresów), kosztem dodatkowego komponentu infrastruktury i trudniejszego debugowania.

3. **Dlaczego propozycja Brajana ze scenki otwierającej (zamiana REST Query z `Simulation` do `Allocation` na zdarzenia po RabbitMQ z *Outbox Pattern* i lokalnym cache'm w `Simulation`) jest tylko połowicznie słuszna i stanowi fundamentalny błąd architektoniczny?**
   **Odpowiedź:** Ponieważ Brajan poruszał się wyłącznie po niższych poziomach integracji (intencja, styl, narzędzia, atrybuty jakościowe) i w ogóle nie dotknął najwyższego poziomu — **mapowania modeli (zależności logicznej)**. Wyeliminowanie *Temporal Couplingu* nie eliminuje *Logical Couplingu*: w obu wariantach ważniejszy model `Simulation` nadal dostosowuje się do logiki i języka modelu `Allocation`, podczas gdy to `Allocation` powinno dostosować się do `Simulation` (przeniesienie właścicielstwa języka komunikatu na `Simulation`).

4. **Jak brzmi heurystyka chroniąca przed „zdarzeniami opresyjnymi” (np. `Poproszono o symulację`) oraz jaka konsekwencja techniczna wynika w REST po HTTP z użycia komendy zamiast query?**
   **Odpowiedź:** Heurystyka brzmi: **jeśli znasz następny krok procesu** (wiesz dokładnie, co ma się zaraz wykonać), **użyj komendy** — a jeśli operacja nie zmienia stanu systemu (jak symulacja, która tylko zwraca wynik obliczeń), to technicznie nawet **Query**. Konsekwencja w REST po HTTP: użycie komendy zamiast query skłania do zastosowania operacji zmieniającej stan (`HTTP POST`) zamiast bezpiecznego `HTTP GET`, przez co **tracimy możliwość naturalnego cache'owania po HTTP**.

5. **Co można zrobić w sytuacji, gdy decyzje na poziomach 2–4 (intencja, styl, narzędzia) zapadły odgórnie i są słabe — np. zewnętrzny bank woła nasze REST API jedną ogólną komendą `changeStatus`?**
   **Odpowiedź:** Nawet gdy nie mamy wpływu na niższe poziomy integracji, wciąż możemy niskim nakładem pracy poprawić jakość systemu na najwyższym poziomie (mapowania modeli) — stawiając na granicy naszego kontekstu cienką warstwę **Anti-Corruption Layer (ACL)**, która przetłumaczy zgniłą komendę `changeStatus` na sensowne zdarzenie domenowe w naszym języku (np. `Zaakceptowano`) i dopiero taki czysty komunikat prześle w głąb naszej aplikacji.

6. **Jakie dwa kluczowe wnioski płyną z porównania `Event Notification` i `Event-Carried State Transfer`?**
   **Odpowiedź:** Po pierwsze, serializacja nawet niepublicznych struktur (`Demands`, `Allocations`) do JSON czyni je **opublikowanymi** (*„Published” is worse than „public”*, bo udajemy, że są prywatne), a próba wywnioskowania konkretnego faktu ze złożenia dwóch zmian stanu zmusza konsumenta do parsowania wszystkiego i duplikowania logiki emitera (rozsynchronizowanie źródła prawdy). Po drugie, *Event-Carried State Transfer* ma pełny sens wtedy, gdy świadomie budujemy **lokalną kopię danych (cache)** — co jest odpowiednikiem replikacji przez bazę / *Change Data Capture (CDC)*, gdzie sprzężenie struktur jest intencjonalne i akceptowalne.

7. **Jakie pierwsze konkretne decyzje integracyjne podejmują Domain Drivers na Mapie Kontekstów `SmartSchedule` dla `Sorter`, `Planning`, `Optimization`, `Simulation`, `TimeSlot` i `Capability`?**
   **Odpowiedź:** `Sorter` jako generyk wystawia **Open-Host Service (OHS)**, a `Planning` odgradza się od niego warstwą **ACL** w klasie `StagesToNodes` (bo API sortera prawdopodobnie rozwinie się np. o wagi); `Optimization` i `Simulation` mogą na ten moment pozostać w relacji **Partnership** (prawdopodobnie robi je ten sam zespół i nikt nie woła optymalizacji bez symulacji), podczas gdy samo `Simulation` jako kluczowy element systemu powinno wystawić **OHS** (ewentualnie z *Published Language*); banalny `TimeSlot` (dwa punkty w czasie) jest bezpiecznym **Shared Kernelem**, a `Capability` (umiejętności, materiały, koparki) stanowi **Published Language**.
