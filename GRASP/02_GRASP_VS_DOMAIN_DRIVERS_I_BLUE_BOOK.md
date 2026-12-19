# GRASP vs Domain Drivers i *Blue Book* Erica Evansa

> **Kontynuacja notatki:** [01_GRASP_SKONDENSOWANE_NOTATKI.md](file:///home/user/Pulpit/My/DDD/GRASP/01_GRASP_SKONDENSOWANE_NOTATKI.md)  
> **Zakres porównania:** kurs *Domain Drivers* (`M01–M09L05`), repozytorium `SmartSchedule` (tag `project-allocations-task`, `0c41a8d`), *Blue Book* Erica Evansa ([evans-blue-book](file:///home/user/Pulpit/My/DDD/.agents/skills/evans-blue-book/cards/02-tactical-building-blocks.md))  
> **Szacowany czas czytania:** ~11 min

**Teza główna:** **GRASP** (*General Responsibility Assignment Software Patterns* Craiga Larmana) to mikro-fundament **OOP / Responsibility-Driven Design (RDD)**, który **DDD** świadomie wchłania i podnosi na poziom modelu domenowego oraz architektury strategicznej — ale w kluczowych punktach (**agregaty i współbieżność, fabryki, cienkie fasady, metryka spójności oraz bezstanowe transformaty**) równie świadomie go podważa.

Sam Eric Evans cytuje `[Larman 1998]` jawnie w *Blue Booku*: wskazuje go jako fundament dobrych praktyk OOP obok RDD (`[p. 49]`), odwołuje się do *Application Coordinator* przy izolacji domeny (`[p. 55]`) i podpiera nim zasadę *Low Coupling / High Cohesion* na poziomie modułów (`[p. 79]`). W *Domain Drivers* nazwa GRASP pada wprost dwukrotnie — przy module `Schedule` (`M06L05`) oraz bezstanowym *Domain Service* `StageParallelization` (`M08L01`).

---

## Macierz syntezy 9×4

Kolejność wierszy odpowiada grupom A, B i C z notatki [01_GRASP_SKONDENSOWANE_NOTATKI.md](file:///home/user/Pulpit/My/DDD/GRASP/01_GRASP_SKONDENSOWANE_NOTATKI.md).

| Wzorzec GRASP | Kurs Domain Drivers (`M01–M09L05`) | Kod `SmartSchedule` (Python) | *Blue Book* Evansa `[p. XX]` |
| :--- | :--- | :--- | :--- |
| **Low Coupling** *(A)* | `M03L01/06` izolacja algorytmów; `M05L06/08` *Capability vs Product*, brak *Context Leaking*; `M06L04` sprzężenie logiczne vs czasowe; `M09L04` referencje przez ID | [tach.yml](file:///home/user/Pulpit/My/DDD/python/tach.yml), [graph_topological_sort.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/sorter/graph_topological_sort.py), [time_slot.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/timeslot/time_slot.py) | `MODULES [p. 79–83]`, `TAMING ASSOCIATIONS [p. 61–64]`, `STANDALONE CLASSES [p. 188–189]`, `CONTEXT MAP [p. 244–250]` |
| **High Cohesion** *(A)* | `M07L02` „jeden rodzaj logiki na klasę”; `M09L02/04` spójność jako metryka wydajności i blokowania agregatów (nieużyteczna w CRUD/Fasadach) | [project_allocations.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py) vs CRUD [project.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project.py) | `MODULES [p. 79–80]`, `CONCEPTUAL CONTOURS [p. 183–187]`, `COHESIVE MECHANISMS [p. 295–297]`, *cohesion of ideas* `[p. 353]` |
| **Information Expert** *(B)* | `M05L03` *Single Source of Truth*; `M06L01` `missingDemands` w `Allocation`; `M08L01` operacje na VO; **konflikt z blokowaniem** `M09L01–04` | [time_slot.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/timeslot/time_slot.py), [demands.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/demands.py), [project_allocations.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py) | `ENTITIES [p. 65–69]`, `VALUE OBJECTS [p. 70–74]`, `AGGREGATES [p. 89–97]` |
| **Creator** *(B)* | `M09L02` tworzenie encji i zdarzeń wewnątrz agregatu; `M06L05` nazwane konstruktory `Schedule`; `M09L04` wyjątki tworzenia międzyagregatowego | [project_allocations.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L43-L95), [allocated_capability.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocated_capability.py), [schedule.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/schedule/schedule.py#L28-L64) | `FACTORIES [p. 98–105]`, rekonstytucja `[p. 103–105, 113]` |
| **Controller** *(B)* | `M07L02` 8 rodzajów logiki w żądaniu; `M07L03/08` `Controller -> DB` idealne dla CRUD; `M08L03` fasada koordynująca klasy problemów | [planning_facade.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/planning_facade.py), [allocation_facade.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocation_facade.py), [simulation_facade.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/simulation/simulation_facade.py) | `LAYERED ARCHITECTURE [p. 52–56]`, `SMART UI [p. 57–59]`, `[Larman 1998]` na `[p. 55]` |
| **Polymorphism** *(C)* | `M03L06/08` agnostyczny plecak i funkcja wartości; `M05L05` zmiana typów po *Pivotal Events*; `M07L07` i `M08L04` trójpodział polityk | [weight_dimension.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/optimization/weight_dimension.py), [demand.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/simulation/demand.py), [simulated_project.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/simulation/simulated_project.py) | `STRATEGY/POLICY [p. 219–222]`, `SPECIFICATION [p. 158–169]`, `ABSTRACT CORE [p. 305–306]`, `KNOWLEDGE LEVEL [p. 326–332]` |
| **Pure Fabrication** *(C)* | **`M06L05`** moduł `Schedule` *(jawny cytat GRASP)*; **`M08L01`** bezstanowy *Domain Service* *(jawny cytat GRASP)*; `M07L05` Sagi/Process Managers | [stage_parallelization.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/stage_parallelization.py), [plan_chosen_resources.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/plan_chosen_resources.py), [project_repository.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project_repository.py) | `SERVICES [p. 75–78]`, `FACTORIES [p. 98–99]`, `REPOSITORIES [p. 106–114]`, `COHESIVE MECHANISMS [p. 295–297]` |
| **Indirection** *(C)* | `M06L03/04` `ACL` i mediacja nad REST; `M07L05` orkiestratory i *Published Language*; `M07L06` port `EventsPublisher` | [stages_to_nodes.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/stages_to_nodes.py), [projects.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/projects.py#L42-L65), [sqlalchemy_extensions.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/sqlalchemy_extensions.py) | `ANTICORRUPTION LAYER [p. 257–261]`, `REPOSITORIES [p. 108–109]`, `PUBLISHED LANGUAGE [p. 264–266]` |
| **Protected Variations** *(C)* | `M04L01` granice ważniejsze niż szlif algorytmu; `M06L03/04` `OHS` + `PL`; `M07L04` 3 poziomy Read Modeli; `M07L07` / `M08L04` Metamodel 1 (OCP) | [optimization_facade.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/optimization/optimization_facade.py), [capability.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/capability/capability.py), [capacity_dimension.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/optimization/capacity_dimension.py) | `OPEN HOST SERVICE [p. 263–264]`, `PUBLISHED LANGUAGE [p. 264–266]`, `INTENTION-REVEALING INTERFACES [p. 172–174]`, `EVOLVING ORDER [p. 310–311]` |

---

## 1. Gdzie GRASP przechodzi 1:1 do DDD (bezpośrednie kontynuacje)

### *Pure Fabrication* → Domain Services, moduł `Schedule` i `COHESIVE MECHANISMS`
To najczystsze przełożenie w całym zestawieniu. W `M08L01` ([NOTATKI_Z_KURSU_DDD.md](file:///home/user/Pulpit/My/DDD/NOTATKI_Z_KURSU_DDD.md#L456-L469)) bezstanowy *Domain Service* [StageParallelization](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/stage_parallelization.py#L12-L16) jest nazwany wprost *Pure Fabrication*: koordynuje transformację `StagesToNodes → GraphTopologicalSort[Stage] → SortedNodesToParallelizedStages`, nie zaśmiecając `Stage`. W `M06L05` ten sam wzorzec awansuje piętro wyżej — do **całego modułu integrującego** `Schedule` ([schedule.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/schedule/schedule.py)), który spina dwa niezależne `OHS` (`Parallelization` i `Availability`), bez zmuszania żadnego z nich do zależności od drugiego. W *Blue Booku* odpowiadają temu `SERVICES [p. 75–78]`, `FACTORIES [p. 98–99]`, `REPOSITORIES [p. 106–114]` oraz `COHESIVE MECHANISMS [p. 295–297]` (zobacz [05-distillation-and-large-scale.md](file:///home/user/Pulpit/My/DDD/.agents/skills/evans-blue-book/cards/05-distillation-and-large-scale.md#L101-L119)).

Kluczowe zastrzeżenie Evansa (`[p. 296]`): **nie myl `COHESIVE MECHANISMS` z `GENERIC SUBDOMAINS [p. 285–289]`**. *Cohesive Mechanism* (`sorter`, `optimization`) to techniczny silnik typu **„JAK obliczyć”** — nie używa rzeczowników biznesowych. *Generic Subdomain* (`Availability`, strefy czasowe) modeluje uniwersalny, ale wciąż biznesowy wycinek **„CO”** poza `Core Domain`.

### *Protected Variations* → `ACL`, `OHS/PL`, `STRATEGY/POLICY` i Metamodel 1 (OCP)
W DDD cel Larmana (*odizoluj niestabilność stabilnym interfejsem*) otrzymuje gotowe mechanizmy na obu poziomach:
- **Poziom strategiczny:** `OPEN HOST SERVICE [p. 263–264]` + `PUBLISHED LANGUAGE [p. 264–266]` (np. neutralne DTO [Capability](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/capability/capability.py)) oraz `ACL [p. 257–261]` chronią wnętrze kontekstu przed zmianami klientów i obcych modeli. W `M04L01` granica wokół [OptimizationFacade](file:///home/user/Pulpit/My/DDD/python/smartschedule/optimization/optimization_facade.py) pozwala podmienić cały silnik nawet mimo usterki w wewnętrznej pętli `dp`.
- **Poziom taktyczny:** `STRATEGY/POLICY [p. 219–222]` realizuje **Metamodel 1 (OCP)** z `M07L07` / `M08L04` ([NOTATKI_Z_KURSU_DDD.md](file:///home/user/Pulpit/My/DDD/NOTATKI_Z_KURSU_DDD.md#L418-L420)): *Logika stabilna → Domknięcie (polityka) → Wybór domknięcia (fabryka)* — np. wstrzykiwany `sort_key_getter` w `OptimizationFacade.calculate`.

Wspólna przestroga `EVOLVING ORDER [p. 310–311]` i `PLUGGABLE COMPONENT FRAMEWORK [p. 333–338]`: **nie zgaduj punktów zmienności na zapas** — przedwczesna abstrakcja zamienia architekturę w kaftan bezpieczeństwa.

### *Indirection* → Fasady, `REPOSITORIES`, `ACL`, porty i adaptery
Pośrednictwo rozlewa się w `SmartSchedule` na granice modułów i warstw: fasady ([AllocationFacade](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocation_facade.py), [AvailabilityFacade](file:///home/user/Pulpit/My/DDD/python/smartschedule/availability/availability_facade.py) — na tym tagu jeszcze szkic `# TODO`, [OptimizationFacade](file:///home/user/Pulpit/My/DDD/python/smartschedule/optimization/optimization_facade.py), [SimulationFacade](file:///home/user/Pulpit/My/DDD/python/smartschedule/simulation/simulation_facade.py)), repozytoria ([ProjectRepository](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project_repository.py)), translatory `ACL` ([StagesToNodes](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/stages_to_nodes.py), `Projects.to_simulated_projects` w [projects.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/projects.py#L42-L65)) oraz adaptery persystencji ([sqlalchemy_extensions.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/sqlalchemy_extensions.py)).

*Domain Drivers* (`M06L03`, `M07L05`) doprecyzowuje jednak dwie granice *Indirection*: samo postawienie `ACL` przed REST-em nie zatrzymuje duplikacji *Source of Truth*, a pojawienie się **„integratora integrującego integratora”** sygnalizuje przerost pośrednictwa.

---

## 2. Ewolucja w górę skali — od klas do Bounded Contexts

### *Low Coupling & High Cohesion* → `MODULE`, `BOUNDED CONTEXT`, `CONTEXT MAP`
Evans w [ch05-model-expressed-in-software.md](file:///home/user/Pulpit/My/DDD/.agents/skills/evans-blue-book/source/ch05-model-expressed-in-software.md#L556-L561) (`[p. 79]`) wprost zaznacza, że zasady Larmana nie kończą się na klasach — obowiązują w `MODULES [p. 79–83]`, a potem w `BOUNDED CONTEXT [p. 238–241]` i `CONTEXT MAP [p. 244–250]` ([04-strategic-context-mapping.md](file:///home/user/Pulpit/My/DDD/.agents/skills/evans-blue-book/cards/04-strategic-context-mapping.md)). Różnica jest jakościowa: **sprzężenie i spójność dotyczą pojęć i modeli myślowych, nie samych importów** (`[p. 79–80, 353]`).

W `M05L02–M05L08` heurystyki destylacji (*główne pytania*, *alternatywy procesu*, *Pivotal Events*, *Capability vs Product*) wydzielają m.in. `Availability` wolną od *Context Leaking* (zero pojęć typu urlop, L4 czy RODO w ogólnym modelu dostępności). Fizycznie acykliczność wymusza [tach.yml](file:///home/user/Pulpit/My/DDD/python/tach.yml): `sorter` i `shared` mają `depends_on: []`. Dodatkowo `M06L04` rozbija iluzję kolejek (RabbitMQ/Outbox usuwa sprzężenie **czasowe**, nie **logiczne**), a Evans pokazuje, kiedy świadomie **zaakceptować** sprzężenie (`Shared Kernel` jak `TimeSlot` lub `Conformist`, `[p. 251–256]`).

### *Polymorphism* → `STRATEGY/POLICY`, `SPECIFICATION`, `RESPONSIBILITY LAYERS` i `KNOWLEDGE LEVEL`
Klasyczny polimorfizm z *if/switch* ewoluuje od interfejsów domenowych ([WeightDimension[T]](file:///home/user/Pulpit/My/DDD/python/smartschedule/optimization/weight_dimension.py) i [Demand](file:///home/user/Pulpit/My/DDD/python/smartschedule/simulation/demand.py)) oraz składalnych predykatów `SPECIFICATION [p. 158–169]`, przez `STRATEGY/POLICY [p. 219–222]` w `M08L04` (*Decision Support → Policy → Operations*), aż po architekturę wielkoskalową: `RESPONSIBILITY LAYERS [p. 314–325]` (różne tempo zmian) i `KNOWLEDGE LEVEL [p. 326–332]` (`M07L07` Metamodel 2), gdy użytkownicy sami konfigurują typy i reguły w runtime. Jednocześnie `M05L05` przestrzega przed rozwiązywaniem zmiany fazy życia dziedziczeniem — po *Pivotal Event* zmieniamy **typ** w osobnym kontekście (`Project` → `ProjectAllocations` → `SimulatedProject`), a nie dopisujemy kolejną podklasę.

---

## 3. Kluczowe napięcia — gdzie DDD i Domain Drivers podważają naiwne GRASP

To najważniejszy punkt przesiadki z podręcznika OOP do systemów transakcyjnych i wielodomenowych.

### A. *Information Expert* vs granice spójności agregatów i `Write Skew`
Naiwny *Information Expert* mówi: *„masz dane — dostań metodę”*. W `M09L01–M09L04` ([NOTATKI_Z_KURSU_DDD.md](file:///home/user/Pulpit/My/DDD/NOTATKI_Z_KURSU_DDD.md#L535-L580)) ta reguła **przegrywa z fizyką blokowania w RDBMS**. Jeśli umieścimy licznik `Employee.projectAllocationCounter < 5` na encji `Employee` obok nazwiska i kompetencji, brak blokad na poziomie kolumn zmusza bazę do blokowania **całego wiersza** `employees` — kadrowa zmiana nazwiska wchodzi wtedy w fałszywy konflikt z alokacją. Z kolei rozbicie reguły na dwie tabele otwiera drzwi do **`Write Skew`**: analogicznie do przykładu George’a i Amandy u Evansa (`AGGREGATES [p. 89–97]`), gdzie dwa równoległe zapisy `LineItem` przekraczają limit `PurchaseOrder` z `$1,000` do **`$1,100`** (`[p. 93–95]`).

Dlatego `M09L04` stawia zasadę nadrzędną nad *Information Expert*: **„Nie poszerzaj jednostki blokowania (agregatu), jeśli nie musisz”**. W [ProjectAllocations](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L20-L29) pola `allocations`, `demands` i `time_slot` siedzą pod jednym lockiem wiersza (`AsJSON`), bo metoda `allocate()` musi atomowo strzec niezmiennika okna czasowego i wyliczać `missing_demands()`.

### B. *Creator* vs `FACTORIES` i tworzenie międzyagregatowe
Reguła `B1–B4` z GRASP sprawdza się przy prostym składaniu obiektów wewnętrznych — w `ProjectAllocations.allocate()` (`B1/B2`) agregat sam tworzy `AllocatedCapability` i zwraca zdarzenie `CapabilitiesAllocated`, a nazwane konstruktory `empty` / `with_demands` inicjują poprawny stan ([project_allocations.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L43-L76)).

DDD wprowadza jednak trzy poprawki (`FACTORIES [p. 98–105]`):
1. **Złożone składanie wypada z klienta i produktu** (`[p. 99]`): dostaje osobną fabrykę, bo logika montażu zniekształca domenę.
2. **Rekonstytucja ≠ tworzenie (`[p. 103–105, 113]`):** `Repository` odtwarza istniejący agregat bez generowania nowych ID (w Pythonie realizują to `EmbeddedUUID` i `AsJSON` w [sqlalchemy_extensions.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/sqlalchemy_extensions.py)).
3. **Wyjątki zasady 1 agregatu w transakcji (`M09L04`):** tworzenie *odrębnego* agregatu w tej samej transakcji (jak `BrokerageAccount.newBuy("WCOM", 500)` tworzący niezależne `TradeOrder` u Evansa `[p. 101]`) oraz wsadowy zapis nowych agregatów są czyste **tylko wtedy**, gdy samo tworzenie nie łamie współdzielonego limitu ilościowego.

### C. *Controller* vs `Application Service` / `Facade`
Jak podkreśla [01_GRASP_SKONDENSOWANE_NOTATKI.md](file:///home/user/Pulpit/My/DDD/GRASP/01_GRASP_SKONDENSOWANE_NOTATKI.md), **GRASP Controller to nie kontroler HTTP/MVC** — żyje poza warstwą transportu. W DDD jego odpowiednikiem jest cienka warstwa aplikacji (`LAYERED ARCHITECTURE [p. 52–56]`), gdzie Evans na `[p. 55]` wprost odsyła do *Application Coordinator* Larmana.

W `SmartSchedule` granicę orkiestracji widać dobrze w kontraście dwóch fasad:
- [PlanningFacade](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/planning_facade.py) spina CRUD-owy notatnik (`ProjectRepository`), transformaty (`StageParallelization`, `Schedule`) i integrację (`PlanChosenResources`) — bez upychania w niej reguł biznesowych.
- [AllocationFacade](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocation_facade.py) (na tagu `0c41a8d` delegująca jeszcze testowo do `SimulationFacade.what_is_the_optimal_setup`) wyznacza wejście modułu i granicę orkiestracji, nie HTTP.

Najważniejsza korekta `M07L03/08`: **jeden ekran to rzadko jedna klasa problemu**. Dla czystego CRUD-a płaski `Controller -> DB` (`SMART UI [p. 57–59]`) jest świadomym zwycięstwem, a ceremonia agregatu — błędem.

### D. *High Cohesion* jako metryka wydajności agregatów (nie dla CRUD-ów i Fasad!)
W GRASP wysoka spójność służy głównie zrozumiałości kodu. W `M09L02` ([NOTATKI_Z_KURSU_DDD.md](file:///home/user/Pulpit/My/DDD/NOTATKI_Z_KURSU_DDD.md#L541-L557)) *Domain Drivers* odwraca optykę: **dla agregatów spójność (ile pól dotyka każda metoda) staje się metryką wydajności i blokowania**. [ProjectAllocations](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py) ma 4 zwarte pola używane przez metody biznesowe — brak martwego balastu typu `description`. Ta sama metryka jest jednak **bezsensowna**:
- w **CRUD-zie** ([planning/project.py](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project.py) gromadzi 6 luźnych pól notatnika planisty — i tak ma być),
- w **Fasadzie** ([PlanningFacade](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/planning_facade.py) celowo deleguje do niezależnych współpracowników).

### E. Paradygmat OOP w GRASP vs bezstanowe *Transformaty* (`M08`)
GRASP wyrasta z OOP — zakłada stanowe obiekty z metodami. Tymczasem `M08L01–M08L02` pokazuje, że dla klasy problemów **Transformaty (Obliczenia)** styl **proceduralny / funkcyjny** często bije klasyczne OOP: dane to niemutowalne *Value Objects*, a logika mieszka w bezstanowych funkcjach i transformatach (`Callable` w `OptimizationFacade` i `SimulatedProject`). To dokładne echo wzorców *Supple Design* Evansa ([03-deep-models-and-supple-design.md](file:///home/user/Pulpit/My/DDD/.agents/skills/evans-blue-book/cards/03-deep-models-and-supple-design.md)): **`SIDE-EFFECT-FREE FUNCTIONS [p. 175–178]`** oraz **`CLOSURE OF OPERATIONS [p. 190–191]`** — zwracających nowe wartości bez mutowania stanu i bez udawania encji.

---

## Od GRASP do architektury strategicznej DDD

```mermaid
flowchart LR
    subgraph G["GRASP (poziom klas / OOP)"]
        IE["Information Expert"]
        CR["Creator (B1-B4)"]
        CT["Controller (poza UI)"]
        PF["Pure Fabrication"]
        ID["Indirection"]
        PM["Polymorphism"]
        PV["Protected Variations"]
        LC["Low Coupling / High Cohesion"]
    end

    subgraph T["Taktyczne DDD (poziom modelu i transakcji)"]
        EVO["Entity / Value Object"]
        AGG["Aggregate (lock i spójność)"]
        FAC["Factory (złożone tworzenie / rekonstytucja)"]
        APP["Application Service / Facade"]
        SVC["Domain Service / Repository / Transformata"]
        STR["Strategy / Specification"]
    end

    subgraph S["Strategiczne DDD (konteksty i skala)"]
        MOD["Module (tach.yml)"]
        BC["Bounded Context / Context Map"]
        ACL["ACL / OHS / Published Language"]
        DIST["Cohesive Mechanisms vs Generic Subdomains"]
        KL["Responsibility Layers / Knowledge Level"]
    end

    IE --> EVO
    IE -->|"konflikt blokowania i Write Skew"| AGG
    CR --> FAC
    CT --> APP
    PF --> SVC
    ID --> ACL
    PM --> STR
    PV --> ACL
    LC --> MOD
    MOD --> BC
    SVC --> DIST
    STR --> KL
```

---

## Pigułka powtórkowa (6 pytań i odpowiedzi)

**1. W jakich dwóch miejscach *Domain Drivers* (`M01–M09L05`) oraz w jakich miejscach *Blue Book* cytują GRASP/Larmana wprost?**  
W *Domain Drivers* nazwa GRASP (*Pure Fabrication*) pada wprost dla modułu integrującego `Schedule` (`M06L05`) oraz bezstanowego *Domain Service* `StageParallelization` (`M08L01`). Evans cytuje `[Larman 1998]` jako fundament praktyk OOP (`[p. 49]`), przy *Application Coordinator* w izolacji domeny (`[p. 55]`) oraz przy `MODULES` i *Low Coupling / High Cohesion* (`[p. 79]`).

**2. Czym różni się `COHESIVE MECHANISMS [p. 295–297]` od `GENERIC SUBDOMAINS [p. 285–289]`?**  
*Cohesive Mechanism* (`sorter`, `optimization`) to czysto techniczny silnik *Pure Fabrication* odpowiadający na pytanie **„JAK obliczyć”** — pozbawiony pojęć biznesowych. *Generic Subdomain* (`Availability`, strefy czasowe) modeluje uniwersalny, lecz wciąż biznesowy wycinek **„CO”** poza `Core Domain`.

**3. Dlaczego w *Resource Contention* (`M09L01–M09L04`) zasada *Information Expert* ustępuje projektowaniu agregatów?**  
Bo współbieżne zapisy w RDBMS (brak blokad kolumnowych i wielotabelowy `Write Skew`, np. `PurchaseOrder` `$1,000 → $1,100` `[p. 93–95]`) sprawiają, że fizyczne położenie danych determinuje zasięg blokady. Zwycięża nadrzędna reguła z `M09L04`: *nie poszerzaj jednostki blokowania (agregatu), jeśli nie musisz*.

**4. Kiedy metryka *High Cohesion* działa w *Domain Drivers* jako miara wydajności, a kiedy należy ją zignorować?**  
W agregatach (`M09L02`, np. `ProjectAllocations`) wysoka spójność pól i metod minimalizuje rozmiar pobieranych i blokowanych danych. W CRUD-ach (np. `planning/project.py`) i Fasadach (`PlanningFacade`) jest nieprzydatna — notatnik z natury trzyma luźne pola opisowe, a fasada celowo deleguje do niezależnych współpracowników.

**5. Jak *Creator* różni się od wzorca `FACTORIES [p. 98–105]`?**  
*Creator* sprawdza się przy prostym tworzeniu obiektów podrzędnych przez właściciela (`B1`). DDD oddziela jednak złożony montaż w fabrykach (`[p. 99]`), odróżnia **tworzenie od rekonstytucji z bazy** (`[p. 103–105, 113]`) i pilnuje reguły 1 agregatu w transakcji (tworzenie osobnego agregatu jak `TradeOrder` `[p. 101]` jest bezpieczne tylko bez globalnego limitu ilościowego).

**6. Dlaczego *Domain Drivers* w `M08` odchodzi od klasycznego OOP z GRASP przy *Transformatach*?**  
Ponieważ obliczenia nie zarządzają współbieżnym stanem ani cyklem życia encji. Bezstanowe funkcje, lambdy (`Callable`) oraz niemutowalne *Value Objects* (`SIDE-EFFECT-FREE FUNCTIONS [p. 175–178]`, `CLOSURE OF OPERATIONS [p. 190–191]`) zapewniają prostsze testowanie, składalność i brak sztucznych hierarchii klas.
