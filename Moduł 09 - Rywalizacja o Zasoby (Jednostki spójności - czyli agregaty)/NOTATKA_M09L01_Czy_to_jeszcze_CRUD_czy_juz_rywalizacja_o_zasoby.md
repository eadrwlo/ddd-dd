# M09L01 – Rywalizacja o zasoby – Czy to jeszcze CRUD, czy już rywalizacja o zasoby?

- **Moduł:** 09 – Rywalizacja o Zasoby (Jednostki spójności - czyli agregaty) (`M09L01`)
- **Prezentacja:** [`DD_M09L01_prezentacja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L01_prezentacja.pdf)
- **Transkrypcja:** [`DD_M09L01_transkrypcja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L01_transkrypcja.pdf) / [`DD_M09_transkrypcje.md`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09_transkrypcje.md#L7-L16)
- **Nagranie audio:** [`DD_M09L01.mp3`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L01.mp3)
- **Mapa szkolenia:** [`DD_DomainDrivers_mapa.png`](file:///home/user/Pulpit/My/DDD/DD_DomainDrivers_mapa.png)
- **Powiązany kod (`SmartSchedule`):**
  - Notatnik CRUD w `Planning`: [`project.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project.py), [`project_repository.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project_repository.py)
  - Jednostka spójności (Agregat) w `Allocation`: [`project_allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py), [`allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocations.py), [`allocated_capability.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocated_capability.py), [`allocation_facade.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocation_facade.py), [`sqlalchemy_extensions.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/sqlalchemy_extensions.py)

> **Główna myśl lekcji:** Zanim padnie jakakolwiek książkowa definicja, warto zapamiętać potrójną tożsamość pojęciową z kursu: **`Agregat = Jednostka spójności = Jednostka blokowania`** (slajd 4). Cały ten odcinek powstał przede wszystkim po to, aby **nie szukać agregatów tam, gdzie ich nie ma** — czyli w rozbudowanych formularzach i „notatkach” CRUD z dużą liczbą reguł walidacyjnych. Zarówno bezstanowe *Transformaty*, jak i proste *CRUD-y* stają się łatwe w implementacji, gdy odseparujemy je na etapie analizy strategicznej. Prawdziwa **Rywalizacja o zasoby** zaczyna się dopiero wtedy, gdy w środowisku wielodostępnym (`many-writers, many-readers`) instrukcje warunkowe naszych komend podejmują decyzję na podstawie danych z bazy, **które w samym ułamku sekundy sprawdzania mogą zostać równolegle zmienione przez inny wątek** — a ostatecznym sędzią spójności (narażonym na anomalie `Lost Update` oraz wielotabelowy `Write Skew`) zawsze pozostaje baza danych.

---

## 1. Transformaty i CRUD-y są łatwe — dlaczego Rywalizacja o zasoby jest trudniejsza? (Slajdy 2–9)

Lekcja otwiera Moduł 09 wyraźnym kontrastem pomiędzy trzema klasami problemów, z którymi spotkaliśmy się w `SmartSchedule`:

```mermaid
flowchart LR
    subgraph T["1. Transformata (Slajd 3)"]
        T1["ParallelStagesList of(Set stages)"]
        T2["Zero współdzielonego stanu między wątkami"]
        T1 --- T2
    end

    subgraph C["2. Notatka / CRUD (Slajdy 5-6, 9)"]
        C1["planning.Project: setName / setSchedule"]
        C2["Jedyny możliwy konflikt: zapisz vs zapisz całości notatki"]
        C1 --- C2
    end

    subgraph RC["3. Rywalizacja o zasoby (Slajd 8)"]
        R1["allocation.ProjectAllocations: defineSlot / allocate / release"]
        R2["Różne komendy rywalizują o wspólne niezmienniki stanu"]
        R1 --- R2
    end

    style T fill:#d4edda,stroke:#28a745,stroke-width:2px,color:#000
    style C fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px,color:#000
    style RC fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
```

### Na czym polega fundamentalna różnica między Notatką CRUD a Agregatem?

| Wymiar porównania | Notatka / CRUD (`planning.Project` — slajdy 5–6) | Rywalizacja o zasoby (`allocation.ProjectAllocations` — slajd 8) |
| :--- | :--- | :--- |
| **Przykładowe operacje** | `setName("name")`, `setName("desc")`, `setSchedule(schedule)` | `defineSlot(timeslot)`, `allocate(...)`, `release(...)` |
| **Co z czym koliduje?** | Wyłącznie **zapis całości notatki z innym zapisem całości notatki** (`zapisz vs zapisz`), i to tylko przy wielu równoczesnych użytkownikach. | **Różne komendy biznesowe** wchodzą sobie nawzajem w drogę (np. równoległa zmiana ram czasowych projektu `defineSlot` i alokacja zasobu `allocate` na slot wykraczający poza nowe ramy). |
| **Trudność analizy** | **Zerowa analiza domenowa blokad:** z góry wiadomo, że kolidują równoległe zapisy tego samego rekordu, a branża ma gotowe mechanizmy techniczne. | **Wymaga destylacji jednostki spójności:** sami musimy ustalić, które żądania zmiany stanu (komendy) muszą się wzajemnie blokować, a które mogą działać niezależnie. |
| **Słownik kursu (slajd 4)** | Worek na dane / Notatnik (często mylony z agregatem, gdy urośnie liczba pól). | **Agregat = Jednostka spójności = Jednostka blokowania**. |

> [!TIP]
> **Nagroda za analizę strategiczną:** Podobnie jak w Module 08 przy transformatach, kod jednostek spójności (`ProjectAllocations`) również nie musi być skomplikowany, jeśli wcześniej na poziomie strategicznym odseparowaliśmy od niego bezstanowe obliczenia i notatniki CRUD. Największe komplikacje w kodzie biorą się z niedopowiedzeń i braku pytań analitycznych, przez co programiści zaprzęgają ciężką maszynerię agregatów do obsługi zwykłego CRUD-a z walidacją.

---

## 2. Dydaktyczny eksperyment: 3 opcje `startAllocations` i 2 pytania analityczne (Slajdy 10–26)

Aby przećwiczyć wyznaczanie granicy między CRUD-em a rywalizacją o zasoby, autorzy wprowadzają celowo uproszczone, dydaktyczne wymaganie (zawieszając na chwilę wiedzę, że `Planning` i `Allocation` zostały już rozdzielone na osobne modele):

> **Slajd 10 / 18:** *„Projekt nie może być wystartowany z niepoprawnie zaplanowanym harmonogramem.”*

Technicznie wiemy doskonale, o jakiego `if`-a chodzi: `if (schedule.isValid())`. Na stole leżą jednak **trzy zupełnie różne opcje architektoniczne** (slajdy 12–19):

````carousel
```java
// OPCJA 1 (Slajdy 12, 25, 49):
// Harmonogram przekazany z zewnątrz jako parametr metody (wartość z żądania)
void startAllocations(Schedule schedule) {
    // ...
    if (schedule.isValid()) {
        projectAllocations.start(schedule);
    }
}
// this method can be called with any schedule
// especially with the one defined in planning module
```
<!-- slide -->
```java
// OPCJA 2 (Slajdy 13, 26):
// Dociągnięcie ostatnio zapisanego harmonogramu z modułu Planning po ProjectId
void startAllocations(ProjectId projectId) {
    // ...
    Schedule schedule = findPlannedSchedule(projectId);
    projectAllocations.start(schedule);
}
```
<!-- slide -->
```java
// OPCJA 3 (Slajdy 14-15, 19, 48):
// Zamknięcie pola Schedule wewnątrz samego obiektu ProjectAllocations
class ProjectAllocations {
    private Schedule schedule;

    void start() {
        // ...
        if (schedule.isValid()) {
            // ...
        }
    }
}
```
````

### O co tak naprawdę pytamy, wybierając między Opcją 1, 2 i 3?
Nie pytamy o samą logikę `schedule.isValid()`, lecz o **atomowość i współbieżność**! Dane sprawdzane przez tego `if`-a pochodzą z bazy danych i zostały jedynie skopiowane na ułamek sekundy do pamięci aplikacji. Interesuje nas zatem: **czy w trakcie wykonywania `if (schedule.isValid())` inny wątek może podmienić w bazie ostatnio zaplanowany harmonogram na niepoprawny**, doprowadzając do wystartowania alokacji wbrew regule?

Prezentacja sprowadza ten dylemat do **dwóch fundamentalnych pytań analitycznych** (slajdy 22–24):

1. **Pytanie 1 (Slajd 23): *„Jaka jest konsekwencja jednoczesnej zmiany?”***
   - To pytanie stricte **biznesowe**. Czy jeśli w ułamku sekundy wyścigu ktoś podmieni harmonogram w trakcie otwierania alokacji, firma poniesie realną stratę, czy konsekwencja jest zerowa lub pomijalna?
   - **Jeśli konsekwencji nie ma (lub jest znikoma):** bezapelacyjnie wygrywa **Opcja 1** separująca planowanie harmonogramu od startu alokacji (`startAllocations(Schedule)`). Trzymanie `Schedule` wewnątrz `ProjectAllocations` (Opcja 3) tworzyłoby jedynie zbędne sprzężenie między modułami.
2. **Pytanie 2 (Slajd 24): *„Czy mamy środowisko `many-writers, many-readers`?”***
   - Jeśli konsekwencja biznesowa *jest* poważna, sprawdzamy, czy taki wyścig jest w ogóle **możliwy**. Gdy nad danymi pracuje jeden użytkownik z jednej maszyny (lub proces biznesowy wymusza sekwencyjność), ryzyko wynosi zero.
   - **Lokalny, a nie globalny charakter współbieżności:** Większość dzisiejszych systemów webowych obsługuje wielu użytkowników naraz, ale **współbieżny dostęp dzieje się w nich lokalnie, a nie globalnie**! Bardzo często dane prywatne/jednoosobowe (notatka jednego planisty) leżą w systemie tuż obok danych gorąco współdzielonych (alokacje zasobów). Zadaniem architekta jest dostrzec tę granicę, odseparować oba obszary i zastosować do nich **różne klasy rozwiązań**.
   - **Gdy oba warunki zachodzą jednocześnie** (wysoka konsekwencja konfliktu + realne środowisko `many-writers, many-readers` na tych samych danych): komendy *„zmień harmonogram”* oraz *„rozpocznij alokację”* faktycznie **rywalizują o zasoby** i muszą się wzajemnie blokować.

---

## 3. Anomalie bazodanowe (`Lost Update`), intencja komendy i techniczny test granicy ze slajdu 38 (Slajdy 29–40)

Problem rywalizacji o zasoby jest problemem stanowym, dlatego **ostatecznym miejscem weryfikacji reguł i spójności danych jest zawsze baza danych** (a nie pamięć RAM pojedynczego wątku aplikacji).

### 3.1. Anomalia `Lost Update` przy `READ COMMITTED` a rola intencji komendy
Nawet w płytkim systemie czysto CRUD-owym przy dostępie wielu piszących na popularnym, domyślnym poziomie izolacji transakcji **`READ COMMITTED`** występuje anomalia **zgubionej aktualizacji (`Lost Update`)**:

- **Scenariusz:** Wątki `T1` i `T2` wczytują ten sam harmonogram (mający etapy `A, B, C`). `T1` usuwa etap `A` i zapisuje `B, C`. Chwilę później `T2` (pracujący na wcześniej wczytanym obrazie `A, B, C`) usuwa etap `C` i nadpisuje wiersz wartością `A, B`.
- **Skutek w bazie:** Technicznie wykonano **dwa zapisy**, ale logicznie uwzględniono **tylko jeden** — usunięcie etapu `A` wyparowało bez śladu, choć żadna reguła walidacyjna harmonogramu nie została złamana (dane w bazie nadal tworzą poprawny technicznie harmonogram!).

Czy zgubiona aktualizacja w CRUD-zie to poważny błąd? **Klucz leży w intencji komendy:**

| Intencja użytkownika / komendy | Ocena skutku `Lost Update` |
| :--- | :--- |
| **„Zapisz najnowszą wersję mojej notatki”** (`saveNote`) | Biznesowo wiemy, że notatka w każdej chwili może zostać nadpisana i liczy się jej ostatni stan. Filozoficznie **intencja została spełniona** — system przyjął notatkę, nawet jeśli milisekundę później zastąpiła ją kolejna wersja. Żaden niezmiennik domenowy nie ucierpiał. |
| **„Usuń konkretny etap `A` z harmonogramu”** (`removeStage`) | Jeśli system odpowiedział planiście komunikatem `Sukces (200 OK)`, to **system kłamie** — obiecany efekt biznesowy (usunięcie etapu `A`) de facto nie zaszedł, bo udaremnił go równoległy wątek `T2`! |

> [!NOTE]
> **Pragmatyzm inżynieryjny w CRUD-ach:** Choć w prostych notatkach `Lost Update` jest mniej groźny niż złamanie niezmiennika biznesowego, dziś zapobieganie tej anomalii (przez podniesienie poziomu izolacji lub dodanie kolumny wersji `_version` dla *Optimistic Lockingu*) jest tak tanie i banalne, że w praktyce włącza się je z automatu bez głębokiej filozoficznej analizy intencji — z wyjątkiem systemów o ekstremalnie wyśrubowanych wymaganiach skalowalnościowych, które muszą unikać blokowania użytkowników za wszelką cenę.

---

### 3.2. Techniczny test granicy: 1000 lokalnych `if`-ów vs jeden `if` na liczniku z bazy (Slajdy 33–40)

Po zadaniu pytań analitycznych warto wykonać precyzyjny **techniczny test granicy** sformułowany na **slajdzie 38**:

> **Test ze slajdu 38 — CRUD czy rywalizacja o zasoby?**
> *„Czy instrukcje warunkowe potrzebują danych, które mogą być w trakcie sprawdzenia instrukcji zmienione?”*

Porównajmy dwa fragmenty kodu ze slajdów 33–36, które wizualnie obalają mit, że *„dużo logiki i if-ów = agregat”*:

````carousel
```java
// ❌ POZORNA ZŁOŻONOŚĆ — NADAL ZWYKŁY CRUD Z WALIDACJĄ! (Slajdy 35-36)
// Nawet 1000 instrukcji warunkowych na lokalnych parametrach żądania (params):
void changeSchedule(params...) {
    if (params...) {
        // ...
    }
    if (params...) {
        // ...
    }
    if (params...) {
        // ...
    }
    // ... + 997 kolejnych if-ów sprawdzających wyłącznie lokalny input!
}
```
<!-- slide -->
```java
// ✅ PRAWDZIWA RYWALIZACJA O ZASOBY! (Slajdy 33-34, 40)
// Wystarczy JEDEN mały if oparty na współbieżnie mutowanym stanie z bazy
// (np. reguła biznesowa: maksymalnie 5 zmian harmonogramu w miesiącu):
void changeSchedule() {
    // ...
    // T1 loads schedule (4 changes so far)
    // T2 loads schedule (4 changes so far)
    if (alreadyChanged(5)) { // T1 and T2 both calculate false!
        // ...
    }
    // T1 saves (5th change)
    // T2 saves (6th change -> ZŁAMANA REGUŁA BIZNESOWA!)
}
```
````

- **Dlaczego 1000 lokalnych `if`-ów to wciąż CRUD?** Ponieważ każdy z wielu użytkowników dostarcza własne, lokalne dane wejściowe (`params`), których nikt inny nie może zmodyfikować w trakcie wykonywania tych sprawdzeń. **Powtórzenie problemu walidacyjnego tysiąc razy nie promuje go automatycznie do innej klasy problemów!**
- **Dlaczego jeden `if (alreadyChanged(5))` zmienia wszystko?** Ponieważ sięga po współdzielony licznik z bazy danych. Przy stanie `4` dwa równoległe wątki `T1` i `T2` przechodzą przez bramkę `alreadyChanged(5) == false` i zatwierdzają odpowiednio piątą oraz **szóstą zmianę** w miesiącu — system dopuszcza do trwałego naruszenia reguły biznesowej!

---

## 4. Od jednej tabeli do wielu tabel: `Write Skew`, koszt blokad i pułapka percepcyjna ze slajdu 54 (Slajdy 41–54)

### 4.1. Anomalia `Write Skew` na wielu tabelach (`ProjectAllocations` + `Schedules`, Slajdy 41–47)
Analiza licznika zmian dotyczyła pojedynczego wiersza w jednej tabeli (`Schedules`). Znacznie groźniejsza sytuacja powstaje wtedy, gdy reguła spójności jest **rozpięta na kilku tabelach** — np. podejmujemy decyzję o zmianie statusu w tabeli `ProjectAllocations` na podstawie poprawności wiersza w osobnej tabeli `Schedules` (slajdy 43–45).

> **Definicja ze slajdu 46 (`Write Skew`):**
> *„Write-skew to problem, w którym dwie lub więcej transakcje równocześnie dokonują niezależnych modyfikacji we współdzielonych danych, co może prowadzić do nieprawidłowego stanu systemu.”*
> *(Koncepcyjnie `Lost Update` jest szczególnym przypadkiem `Write Skew`, w którym obie transakcje modyfikują ten sam wiersz).*

Zobaczmy na diagramie sekwencji, dlaczego wielotabelowy `Write Skew` jest tak podstępny:

```mermaid
sequenceDiagram
    autonumber
    participant T1 as Wątek T1 (Start alokacji)
    participant DB_S as Tabela Schedules
    participant DB_PA as Tabela ProjectAllocations
    participant T2 as Wątek T2 (Edycja harmonogramu)

    T1->>DB_S: SELECT schedule (stan: VALID)
    T2->>DB_PA: SELECT allocation (status: NOT_STARTED)
    Note over T1,T2: Obie transakcje widzą spójny stan początkowy i przechodzą swoje if-y!
    T1->>DB_PA: UPDATE ProjectAllocations SET status = 'STARTED'
    T2->>DB_S: UPDATE Schedules SET schedule = 'INVALID'
    T1->>DB_PA: COMMIT (sukces - brak konfliktu na wierszu ProjectAllocations!)
    T2->>DB_S: COMMIT (sukces - brak konfliktu na wierszu Schedules!)
    Note over DB_S,DB_PA: SKUTEK (Write Skew): Projekt jest STARTED z INVALID harmonogramem!
```

> [!WARNING]
> **Krytyczny niuans bazodanowy (dlaczego samo `REPEATABLE READ` w MVCC nie wystarczy!):**
> O ile pojedynczy `Lost Update` na jednym wierszu zostanie automatycznie zablokowany po podniesieniu poziomu izolacji z `READ COMMITTED` do `REPEATABLE READ` (*Snapshot Isolation*, np. w PostgreSQL), o tyle **wielotabelowy `Write Skew` prześlizguje się nawet przez MVCC `REPEATABLE READ`!** Dzieje się tak dlatego, że `T1` modyfikuje wyłącznie tabelę `ProjectAllocations`, a `T2` modyfikuje wyłącznie tabelę `Schedules` — silnik sprawdzający konflikty zapisu na tych samych wierszach nie widzi kolizji! Aby zatrzymać wielotabelowy `Write Skew`, baza potrzebuje pełnego poziomu `SERIALIZABLE`, jawnych blokad pesymistycznych (`SELECT ... FOR UPDATE`) na odczytywanych tabelach albo... przeprojektowania modelu tak, by cała jednostka spójności znajdowała się pod **jednym lockiem**.

### 4.2. Koszt blokowania i odczarowanie dogmatu `1 klasa = 1 tabela = 1 lock` (Slajdy 47–49)
1. **Złota zasada wydajności jednostek spójności:** Im więcej tabel i wierszy blokujemy lub zapisujemy w transakcji, tym bardziej dławimy przepustowość systemu. W wydajnych systemach musimy **zablokować dokładnie to, czego wymaga reguła spójności, i ani bajta więcej**.
2. **Skupienie danych pod jednym lockiem:** Jeśli naprawdę istnieje twarda reguła biznesowa wymagająca atomowego sprawdzenia ostatniego harmonogramu przy starcie alokacji, najwydajniej jest położyć te dane obok siebie pod **jednym lockiem** — w jednej tabeli lub jednym dokumencie (Opcja 3 ze slajdu 48).
3. **Odczarowanie branżowego dogmatu:** W branży utarło się przekonanie, że `1 klasa = 1 tabela (lub 1 dokument) = 1 lock`. Choć wiele systemów jest tak zbudowanych (co czyni Opcję 3 naturalnym odruchem przy twardej regule), **nie jest to sztywne prawo fizyki** — technicznie nawet przy rozdzielonych tabelach moglibyśmy pesymistycznie zablokować wiersz w tabeli `Schedules` na czas transakcji startującej alokację. Jeśli jednak takiej twardej reguły nie ma, najlepszym wyborem pozostaje maksymalnie odsprzęgnięta **Opcja 1** (`startAllocations(Schedule schedule)` ze slajdu 49).

---

### 4.3. Pułapka percepcyjna „istniejącej struktury systemu” (Slajdy 50–54)

Na zakończenie części teoretycznej Sławek pokazuje niezwykle subtelną pułapkę poznawczą ze **slajdu 54** — jak jedno niewinne zdanie biznesowe zmienia swoją klasę problemu wyłącznie w głowach zespołu deweloperskiego:

| Co naprawdę powiedział biznes (Slajd 53 / lewa strona 54) | Jak podświadomie przetłumaczył to zespół (Prawa strona slajdu 54) |
| :--- | :--- |
| *„Projekt nie może być wystartowany z niepoprawnie zaplanowanym harmonogramem.”* | *„Jeśli **ostatnio zapisany w planningu** harmonogram jest niepoprawny, to nie można startować alokacji projektu.”* |
| **Klasa problemu:** Zwykła **reguła walidacyjna** na lokalnym parametrze wejściowym `startAllocations(Schedule schedule)` (`if (schedule.isValid())`), całkowicie odseparowana od historii notatki i transformaty! | **Klasa problemu:** Sztucznie wykreowana **reguła chronologii i współdzielonego stanu** rozpięta między modułami `Planning` i `Allocation`, zmuszająca do walki z `Write Skew` i blokowania tabel! |

**Dlaczego tak się dzieje?** Ponieważ programiści i analitycy mają już w bazie danych wcześniej utworzoną tabelę harmonogramów i gotowy moduł `Planning`. Przyzwyczaili się do istniejącej struktury systemu, przez co **filtrują nowe wymagania przez pryzmat istniejących tabel i modułów** — doszukując się złożonych więzów spójności i agregatów tam, gdzie wystarczyła prosta walidacja parametru!

---

## 5. Konfrontacja w kodzie `SmartSchedule` (Python) i Most do *Blue Booka* Erica Evansa

### 5.1. Dwa światy w repozytorium Pythona: `planning/project.py` vs `allocation/project_allocations.py`

W naszym repozytorium `/home/user/Pulpit/My/DDD/python` oba omawiane na slajdach modele leżą obok siebie i stanowią podręcznikową ilustrację różnicy między **Notatką CRUD** a **Jednostką spójności (Agregatem)**:

````carousel
```python
# 1️⃣ NOTATKA CRUD ("Worek na dane" planisty)
# Plik: smartschedule/planning/project.py
@registry.mapped_as_dataclass(init=False)
class Project:
    __tablename__ = "projects"

    id: Mapped[ProjectId] = mapped_column(EmbeddedUUID[ProjectId], primary_key=True)
    _version: Mapped[int] = mapped_column(name="version")
    name: Mapped[str]
    parallelized_stages: Mapped[ParallelStagesList] = mapped_column(
        AsJSON[ParallelStagesList]
    )
    demands_per_stage: Mapped[DemandsPerStage] = mapped_column(AsJSON[DemandsPerStage])
    all_demands: Mapped[Demands] = mapped_column(AsJSON[Demands])
    chosen_resources: Mapped[ChosenResources] = mapped_column(AsJSON[ChosenResources])
    schedule: Mapped[Schedule] = mapped_column(AsJSON[Schedule])

    __mapper_args__ = {"version_id_col": _version}

    # Proste metody nadpisujące stan notatki — brak krzyżowych niezmienników!
    def add_schedule(self, schedule: Schedule) -> None:
        self.schedule = schedule

    def define_stages(self, parallelized_stages: ParallelStagesList) -> None:
        self.parallelized_stages = parallelized_stages
```
<!-- slide -->
```python
# 2️⃣ JEDNOSTKA SPÓJNOŚCI / AGREGAT (Rywalizacja o zasoby)
# Plik: smartschedule/allocation/project_allocations.py
@registry.mapped_as_dataclass()
class ProjectAllocations:
    __tablename__ = "project_allocations"

    project_id: Mapped[ProjectAllocationsId] = mapped_column(
        EmbeddedUUID[ProjectAllocationsId], primary_key=True
    )
    allocations: Mapped[Allocations] = mapped_column(AsJSON[Allocations])
    demands: Mapped[Demands] = mapped_column(AsJSON[Demands])
    time_slot: Mapped[TimeSlot] = mapped_column(AsJSON[TimeSlot])

    def allocate(
        self, resource_id: ResourceId, capability: Capability,
        requested_slot: TimeSlot, when: datetime,
    ) -> CapabilitiesAllocated | None:
        allocated_capability = AllocatedCapability(
            resource_id.id, capability, requested_slot
        )
        new_allocations = self.allocations.add(allocated_capability)
        # Twardy niezmiennik rozpięty między alokacjami a slotem projektu!
        if self._nothing_allocated(new_allocations) or not self._within_project_time_slot(requested_slot):
            return None
        self.allocations = new_allocations
        return CapabilitiesAllocated(...)
```
````

Porównajmy oba pliki pod kątem mechaniki działania:
- W [`planning/project.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project.py#L18-L73) metody takie jak `add_schedule`, `add_chosen_resources` czy `define_stages` po prostu podmieniają pola w notatce jednego planisty. Kolumna `_version` (`version_id_col`) pełni tu wyłącznie rolę taniego bezpiecznika technicznego przed przypadkowym `Lost Update` (`zapisz vs zapisz`).
- W [`allocation/project_allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L26-L132) (współpracującym z [`allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocations.py#L10-L55) oraz [`allocated_capability.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocated_capability.py#L8-L13)) zbiegają się rywalizujące o wspólny stan komendy wywoływane przez [`AllocationFacade`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocation_facade.py#L47-L86):
  - `define_slot(time_slot, when)` ustawia ramy czasowe projektu,
  - `allocate(resource_id, capability, requested_slot, when)` weryfikuje na aktualnym stanie bazy, czy zasób nie jest już zaalokowany (`_nothing_allocated`) oraz czy żądany przedział mieści się w aktualnym `self.time_slot` projektu (`_within_project_time_slot`),
  - `release(allocated_capability_id, time_slot, when)` odnajduje konkretną wewnętrzną alokację po jej lokalnym identyfikatorze `UUID` i docina pozostałe fragmenty przedziału czasowego (`leftover_after_removing_common_with`), emitując zdarzenie domenowe `CapabilityReleased` z przeliczonym `missing_demands()`.

---

### 5.2. Most do *Blue Booka* Erica Evansa (`SMART UI` vs `AGGREGATES` i `PurchaseOrder` Write Skew)

Wprowadzenie Sławka z `M09L01` stanowi bezpośrednie przełożenie dwóch kluczowych rozdziałów *Domain-Driven Design* Erica Evansa (2003) na język transakcji bazodanowych:

1. **Ekonomia DDD (`[p. 7–14]`) oraz `SMART UI` (`[p. 57–59]`):**
   Evans już w Rozdziale 4 podkreśla, że zaprzęganie izolowanej warstwy domenowej, fabryk, repozytoriów i agregatów do prostych formularzy ewidencyjnych bez złożonych niezmienników jest **kosztownym przeinżynierowaniem** (`overengineering`). Tam, gdzie nie ma współbieżnej walki o niezmienniki, prosty zapis formularzowo-bazodanowy (w języku Domain Drivers: **Notatka / CRUD**, jak `planning/project.py`) jest właściwym, docelowym wyborem inżynieryjnym.
2. **Wzorzec `AGGREGATES` (`[p. 89–97]`) i podręcznikowy `Write Skew` na `PurchaseOrder` (`[p. 93–95]`):**
   Dlaczego Evans w Rozdziale 6 wprowadził pojęcie `AGGREGATE` (oparte na systemie reguł własnościowych Davida Siegela z połowy lat 90., `[p. 90–93]`)? Dokładnie z powodu wielotabelowej anomalii **`Write Skew`**, którą zilustrował słynnym przykładem zamówienia zakupu **`P.O. #0012946`** z zatwierdzonym limitem budżetowym **`$1,000.00`** (`[p. 93–95]`):
   - **Stan początkowy w bazie:** `Line Item 001` (3 gitary po `$100` = `$300`) + `Line Item 002` (2 puzony po `$200` = `$400`). Suma wynosi **`$700.00 <= $1,000.00`**.
   - **Błędna granica blokowania (blokada pojedynczego wiersza `LineItem`):**
     - George edytuje i blokuje wyłącznie `Line Item 001`, zwiększając liczbę gitar z 3 do 5 (`$500`). Jego aplikacja widzi stare `Line Item 002` (`$400`), wylicza sumę `$900 <= $1,000` i pozwala na zapis.
     - Równocześnie Amanda edytuje i blokuje wyłącznie `Line Item 002`, zwiększając liczbę puzonów z 2 do 3 (`$600`). Jej aplikacja widzi stare `Line Item 001` (`$300`), wylicza sumę `$900 <= $1,000` i również pozwala na zapis!
   - **Skutek po zatwierdzeniu obu transakcji (`[p. 94]`):** W bazie ląduje zamówienie na łączną kwotę **`$1,100.00`**, łamiąc kluczowy niezmiennik biznesowy bez żadnego błędu bazodanowego!
   - **Rozwiązanie Evansa (`[p. 94–95]`):** Jednostką spójności i **jednostką blokowania** nie może być pojedynczy `LineItem` — musi nią być cały **`PurchaseOrder` (`Aggregate Root`)**, który kontroluje wszelkie modyfikacje swoich pozycji i wymusza blokadę na poziomie korzenia zamówienia.

---

### 5.3. Analiza pułapki z Pytania 6 quizu (Wynik quizu: `5/6 — 83%`): Dlaczego serializacja `AsJSON` do jednego wiersza SQL NIE odbiera `ProjectAllocations` statusu `AGGREGATE`?

> [!IMPORTANT]
> **Kluczowa lekcja z potknięcia w Pytaniu 6 (wybór odpowiedzi D zamiast B):**
> Podczas analizy kodu Pythona łatwo wpaść w pułapkę wzrokową: skoro [`ProjectAllocations`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L27-L36) zapisuje `allocations`, `demands` i `time_slot` przez `AsJSON[...]` do kolumn JSON **jednego wiersza** tabeli `project_allocations` (bez żadnych tabel podrzędnych i relacji `relationship()`), natomiast [`planning/project.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project.py#L19-L33) posiada `ProjectRepository` i kolumnę `_version`, to może żaden z nich nie jest „klastrem obiektów” Evansa (albo oba nim są)? **To fałszywy trop — oto 4 powody, które całkowicie wyjaśniają ten niuans:**

1. **„Klaster powiązanych obiektów” u Evansa (`[p. 90, 353]`) opisuje model w pamięci (RAM), a NIE liczbę tabel w SQL!**
   W słowniku *Blue Booka* (`[p. 353]`) `AGGREGATE` to *„klaster powiązanych obiektów traktowany jako jedna jednostka zmian danych”*. W pamięci operacyjnej Pythona `ProjectAllocations` jak najbardziej **jest klastrem współpracujących obiektów domenowych**:
   - **Korzeń agregatu (`Aggregate Root`):** `ProjectAllocations` o globalnej tożsamości `ProjectAllocationsId`, pilnujący niezmienników przy każdej komendzie (`allocate`, `release`, `define_slot`),
   - **Obiekty wewnętrzne za granicą korzenia:** niemutowalna kolekcja [`Allocations`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocations.py#L11), pojedyncze alokacje [`AllocatedCapability`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocated_capability.py#L9-L13) (posiadające nawet własną **tożsamość lokalną** `allocated_capability_id: UUID`, po której korzeń odnajduje je w metodzie `release` — identycznie jak `Tire`/`Position` wewnątrz `Car` u Evansa na `[p. 90–92]`!), a także `TimeSlot` i `Demands`. Żaden kod spoza agregatu nie ma prawa modyfikować tych obiektów z pominięciem metod `ProjectAllocations`.
2. **Sam Eric Evans w *Blue Booku* (`[p. 113–114]`) wprost zaleca spłaszczanie obiektów wewnętrznych agregatu do wiersza rodzica!**
   W sekcji *Designing Objects for Relational Databases* (`[p. 113–114]`) Evans otwarcie przestrzega przed ortodoksyjną normalizacją `1 klasa wewnętrzna = 1 osobna tabela` i pisze dosłownie (`[p. 114]`):
   - *„Without other demands on schema design, the database can be structured to make aggregate integrity safer and more efficient as updates are made.”*
   - *„Compromise some formal relational standards, such as normalization, if it helps simplify the object mapping. (...) **A table row contains an object, perhaps along with subsidiaries in an AGGREGATE.**”*
3. **Pełna synergia z lekcją `M09L01` (`1 wiersz = 1 lock` zamiast wielotabelowego `Write Skew`):**
   Zastosowanie dekoratora [`AsJSON[T]`](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/sqlalchemy_extensions.py#L60-L91) (opartego na `pydantic.TypeAdapter`) w `ProjectAllocations` nie odbiera mu statusu agregatu — wręcz przeciwnie, jest **najczystszą techniczną realizacją wskazówki Sławka z M09L01**! Zamykając cały klaster obiektów agregatu w jednym wierszu tabeli `project_allocations`, obejmujemy całą jednostkę spójności **pojedynczym lockiem wiersza**, całkowicie eliminując ryzyko wielotabelowego `Write Skew` oraz narzut `JOIN`-ów i kaskadowych blokad.
4. **Dlaczego `ProjectRepository` i `_version` w `planning/project.py` NIE czynią z notatki agregatu?**
   O tym, czy klasa jest agregatem (`AGGREGATE`), decyduje **rozwiązywana klasa problemu** (ochrona niezmienników biznesowych przed współbieżnie rywalizującymi komendami), a nie infrastrukturalne rekwizyty ORM-a! `Project` w module `planning` nie ma żadnych niezmienników krzyżowych między metodami — jest zwykłym notatnikiem CRUD, w którym `ProjectRepository` służy jako prosty adapter odczytu/zapisu wiersza, a kolumna `_version` stanowi jedynie tanią ochronę techniczną przed przypadkowym `Lost Update` przy zapisie formularza.

---

## 6. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi)

1. **Co oznacza potrójne zestawienie pojęć na slajdzie 4 (`Agregat vs jednostka spójności vs jednostka blokowania`) i dlaczego w CRUD-ach nie należy szukać agregatów?**
   $\rightarrow$ **Odpowiedź:** W kursie Domain Drivers pojęcia **Agregat**, **Jednostka spójności** oraz **Jednostka blokowania** są używane jako synonimy opisujące dokładnie ten sam byt z trzech perspektyw (wzorca taktycznego DDD, ochrony niezmienników domenowych oraz transakcyjnej blokady w bazie danych). W problemach CRUD-owych („notatkach”, jak `planning.Project`) nie ma agregatów, ponieważ jedynym potencjalnym konfliktem między wątkami jest proste `zapisz vs zapisz` całości notatki; prawdziwy agregat pojawia się dopiero tam, gdzie **różne komendy biznesowe** (np. `defineSlot`, `allocate`, `release`) rywalizują o wspólny stan objęty niezmiennikami.

2. **Jakie dwa pytania analityczne (slajdy 23–24) należy zadać przed wyborem sposobu powiązania walidacji harmonogramu ze startem alokacji?**
   $\rightarrow$ **Odpowiedź:** Należy zapytać: **(1) Jaka jest biznesowa konsekwencja jednoczesnej zmiany powodującej konflikt?** (jeśli konsekwencji nie ma lub jest pomijalna, najlepsza jest pełna separacja `startAllocations(Schedule)` bez sprzęgania modułów) oraz **(2) Czy w ogóle mamy na tych danych środowisko `many-writers, many-readers`?** (współbieżność w systemach wieloużytkownikowych ma charakter **lokalny, a nie globalny** — dane modyfikowane jednoosobowo często sąsiadują z danymi współdzielonymi i należy je odseparować lżejszą klasą rozwiązań).

3. **Jak brzmi techniczny test granicy między CRUD-em a rywalizacją o zasoby ze slajdu 38 i dlaczego 1000 `if`-ów nie oznacza jeszcze agregatu?**
   $\rightarrow$ **Odpowiedź:** Test brzmi: ***„Czy instrukcje warunkowe potrzebują danych, które mogą być w trakcie sprawdzenia instrukcji zmienione?”*** Jeśli metoda zawiera nawet **1000 instrukcji `if`**, ale sprawdzają one wyłącznie lokalne parametry żądania (`params`) przysłane przez użytkownika, nikt inny nie może zmienić tych danych w trakcie walidacji — powtórzenie walidacji tysiąc razy nie promuje problemu z CRUD-a do rywalizacji o zasoby. Natomiast **jeden mały `if` czytający współdzielony stan z bazy** (np. `if (alreadyChanged(5))` dla limitu 5 zmian w miesiącu) sprawia, że dwa równoległe wątki przy stanie `4` mogą oba wyliczyć `false` i zapisać 5. oraz 6. zmianę, łamiąc regułę biznesową.

4. **Od czego zależy, czy anomalia `Lost Update` (zgubiona aktualizacja na poziomie `READ COMMITTED`) stanowi realny problem biznesowy w notatce CRUD?**
   $\rightarrow$ **Odpowiedź:** Zależy to od **intencji komendy**. Jeśli intencją użytkownika jest *„zapisz najnowszą postać notatki”*, a biznesowo liczy się zawsze ostatnia wersja, to zgubienie wcześniejszego zapisu sprzed milisekundy nie łamie żadnej reguły ani intencji. Jeśli jednak intencją komendy było *„usuń konkretny etap z harmonogramu”*, a system zwrócił potwierdzenie sukcesu mimo nadpisania zmiany przez równoległy wątek, to **system kłamie użytkownikowi**, bo obiecane usunięcie etapu nie doszło do skutku (choć dziś ochrona przed `Lost Update` jest tak prosta, że zazwyczaj stosuje się ją domyślnie).

5. **Czym różni się `Write Skew` od `Lost Update` i dlaczego rozproszenie reguły spójności na wiele tabel (`ProjectAllocations` + `Schedules`) jest groźne i kosztowne?**
   $\rightarrow$ **Odpowiedź:** `Write Skew` to anomalia, w której równoległe transakcje czytają wspólny stan spełniający regułę, a następnie dokonują **niezależnych zapisów w różnych miejscach** (np. `T1` czyta poprawny `Schedule` i ustawia `ProjectAllocations` na `STARTED`, podczas gdy `T2` czyta nie-wystartowane `ProjectAllocations` i zmienia `Schedule` na niepoprawny), doprowadzając do niespójnego stanu systemu (`Lost Update` to szczególny przypadek `Write Skew` na jednym wierszu). Rozproszenie na wiele tabel jest groźne, bo **prześlizguje się nawet przez MVCC `REPEATABLE READ`** (brak kolizji zapisu na tym samym wierszu), a jego zablokowanie wymaga kosztownych wydajnościowo blokad wielu tabel — dlatego dane objęte wspólnym niezmiennikiem najlepiej zamknąć pod **jednym lockiem** (w jednym wierszu lub dokumencie).

6. **Na czym polega pułapka percepcyjna „istniejącej struktury systemu” przedstawiona na slajdzie 54?**
   $\rightarrow$ **Odpowiedź:** Wymaganie biznesowe *„Projekt nie może być wystartowany z niepoprawnie zaplanowanym harmonogramem”* może zostać zrealizowane jako prosta, bezstanowa **reguła walidacyjna** na parametrze wejściowym `startAllocations(Schedule)`. Jednak programiści i analitycy, wiedząc, że w bazie istnieje już tabela harmonogramów i gotowy moduł `Planning`, podświadomie tłumaczą to wymaganie na **regułę chronologii i współdzielonego stanu**: *„Jeśli ostatnio zapisany w planningu harmonogram jest niepoprawny, to nie można startować alokacji projektu”*, sztucznie kreując wielotabelową rywalizację o zasoby między modułami.

7. **Dlaczego w Pythonowym `SmartSchedule` klasa `ProjectAllocations` serializująca wnętrze przez `AsJSON` do jednego wiersza JEST kanonicznym `AGGREGATE` Erica Evansa, a `planning.Project` z kolumną `_version` nim NIE jest?**
   $\rightarrow$ **Odpowiedź:** Definicja `AGGREGATE` u Evansa (*klaster powiązanych obiektów traktowany jako jedna jednostka zmian danych*, `[p. 90, 353]`) opisuje **model obiektowy w pamięci (RAM)**, a nie wymóg rozbijania agregatu na wiele tabel SQL. W pamięci `ProjectAllocations` jest korzeniem klastra obiektów (`Allocations`, wewnętrznych `AllocatedCapability` z lokalnym ID, `TimeSlot`, `Demands`) chroniącym niezmienniki rywalizujących komend (`allocate`, `release`, `define_slot`), a spłaszczenie ich przez `AsJSON` do jednego wiersza realizuje zarówno zalecenie Evansa ze stron `[p. 113–114]` (*wiersz tabeli mieszczący korzeń wraz z obiektami podrzędnymi agregatu*), jak i zasadę `1 wiersz = 1 lock` chroniącą przed wielotabelowym `Write Skew`. Z kolei `planning.Project` nie chroni żadnych krzyżowych niezmienników między komendami — pozostaje notatnikiem CRUD, w którym `_version` jest wyłącznie techniczną osłoną przed `Lost Update`.
