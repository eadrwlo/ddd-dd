# M08L01 – Implementacja transformacji/obliczenia – Strategia Testowania, Value Objects i Domain Services

- **Moduł:** 08 – Transformaty (Obliczenia) (`M08L01`)
- **Prezentacja:** [`DD_M08L01_Implementacja transformacji_obliczenia - Strategia Testowania, Value Objects i Domain Services_prezentacja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2008%20-%20Transformaty%20(Obliczenia)/DD_M08L01_Implementacja%20transformacji_obliczenia%20-%20Strategia%20Testowania,%20Value%20Objects%20i%20Domain%20Services_prezentacja.pdf)
- **Transkrypcja:** [`DD_M08_transkrypcje.md`](file:///home/user/Pulpit/My/DDD/Moduł%2008%20-%20Transformaty%20(Obliczenia)/DD_M08_transkrypcje.md)
- **Mapa szkolenia:** [`DD_DomainDrivers_mapa.png`](file:///home/user/Pulpit/My/DDD/DD_DomainDrivers_mapa.png)

> **Główna myśl lekcji:** Po sklasyfikowaniu problemów modelarskich w Module 07 przechodzimy do taktycznej implementacji konkretnej klasy problemu — **Transformat (Obliczeń)**. Nawet jeśli badany obszar stanowi kluczową przewagę konkurencyjną lub bardzo ważny dla biznesu mechanizm (*Core Domain* / *Generic Core* jak zrównoleglanie grafu etapów `StageParallelization` czy problem plecakowy w `Simulation`), to jako **bezstanowa transformata wcale nie musi zawierać agregatów**. Zamiast tego opiera się na **strategii testowania wyjścia (*Output-based testing*)** wspieranej wzorcem **Assert Object**, **dekompozycji algorytmicznej** wymuszanej przez system typów, niemutowalnych **Value Objects** oraz bezstanowych **Domain Services** (będących realizacją wzorca *Pure Fabrication* z GRASP).

---

## 1. Kontekst na mapie szkolenia i dlaczego Transformaty to „marzenie programisty”

W Module 07 nauczyliśmy się rozróżniać 5 klas problemów technicznych: **CRUD (Notatnik)**, **Prezentacja (Read Model)**, **Transformacja (Obliczenie)**, **Integracja (Proces / Saga)** oraz **Rywalizacja o zasoby (Agregat)**. Moduł 08 otwiera blok poświęcony czystej implementacji tych klas, zaczynając od **Transformat**.

```mermaid
flowchart LR
    subgraph M07["Moduł 07: Klasyfikacja Problemów"]
        C1["CRUD (Notatka)"]
        C2["Prezentacja (Read Model)"]
        C3["Transformacja (Obliczenie)"]
        C4["Integracja (Proces/Saga)"]
        C5["Rywalizacja o zasoby (Agregat)"]
    end

    subgraph M08["Moduł 08: Implementacja Transformat"]
        T1["1. Strategia testowania: Output-based + Assert Object"]
        T2["2. Dekompozycja algorytmiczna (pipeline typów)"]
        T3["3. Value Objects (niemutowalne cegiełki domeny)"]
        T4["4. Domain Services (Pure Fabrication / GRASP)"]
    end

    C3 ==> M08
    style C3 fill:#d4edda,stroke:#28a745,stroke-width:2px,color:#000
    style M08 fill:#e8f4f8,stroke:#0066cc,stroke-width:2px,color:#000
```

### Kluczowe odczarowanie: Ważna logika biznesowa $\neq$ Agregat!
Jakub Pilimon na starcie lekcji przypomina dwa fundamentalne obszary z systemu `SmartSchedule`, które poznaliśmy w Modułach 02 i 03:
1. **Zrównoleglanie etapów projektu (`StageParallelization` + `Sorter`)** — układanie faz projektu w fale równoległe na podstawie grafu zależności i współdzielonych zasobów.
2. **Symulacja opłacalności projektów (`Simulation` + `Optimization`)** — dobór projektów i zasobów maksymalizujący zysk za pomocą algorytmu plecakowego (*Knapsack Problem*).

Oba te obszary są krytyczne dla biznesu (*Generic Core*), a mimo to **nie ma w nich ani jednego Agregatu**:
- Nie ma tam rywalizacji o współdzielony, mutowalny stan.
- Są to czyste funkcje przekształcające dane wejściowe w wynik: $f(\text{Wejście}) \rightarrow \text{Wyjście}$.

### Dlaczego transformaty to „marzenie programisty”?
1. **Brak globalnego lub współdzielonego stanu** — wywołanie transformaty z tymi samymi argumentami zawsze zwraca ten sam wynik (*referential transparency*) i niczego po drodze nie psuje w innych miejscach systemu.
2. **Trywialne zrównoleglanie i skalowanie** — obliczenia można bezpiecznie odpalać w osobnych wątkach, procesach czy kontenerach bez blokad (*locks*), synchronizacji, wyścigów (*race conditions*) i bez *Optimistic Lockingu*.
3. **Brak kagańca ze strony ORM-a** — podczas projektowania klas biorących udział w obliczeniu nie musimy przejmować się wymaganiami Hibernate'a czy SQLAlchemy (pustymi konstruktorami, leniwym ładowaniem, tabelami pośrednimi czy kluczami obcymi). Jedyny ewentualny stan, jaki kiedykolwiek utrwalimy, to **końcowy wynik** (np. wyliczony `Schedule` zapisany później do CRUD-a).

---

## 2. Strategia testowania transformat (`Output-based testing`)

Skoro istotą transformaty jest przekształcenie informacji wejściowej w wyjściową bez efektów ubocznych, nasza strategia testowania jest w 100% zdeterminowana przez naturę problemu: stosujemy **testowanie oparte na wyjściu (*Output-based testing* / *Result-based testing*)**.

```mermaid
flowchart LR
    In["Dane wejściowe<br/>(np. set[Stage], Calendars)"] --> BB["⬛ Czarna skrzynka (Black-Box)<br/>Transformata: moduł / klasa / funkcja<br/>(brak wglądu w kroki pośrednie)"]
    BB --> Out["Dane wyjściowe<br/>(np. ParallelStagesList, Schedule)"]
    Out --> Assert["Asercja wyłącznie na wyniku<br/>(Assert Object)"]

    style BB fill:#222,stroke:#000,color:#fff
    style Assert fill:#d4edda,stroke:#28a745,color:#000
```

### Zasady testowania *Output-based*:
1. **Badany komponent jako „czarna skrzynka” (*Black-Box*):**
   - Niezależnie od tego, czy testujemy cały moduł, fasadę, pojedynczą klasę czy funkcję, traktujemy ją jako czarną skrzynkę.
   - Podajemy bogate przypadki danych wejściowych (w tym przypadki brzegowe: cykle w grafie, brakujące etapy referencyjne, niepokrywające się kalendarze) i weryfikujemy **wyłącznie zwrócony obiekt wyjściowy**.
2. **Dlaczego w 99% przypadków NIE używamy mocków ani stubów?**
   - Testy *output-based* bez mocków są **najbardziej stabilnymi i odpornymi na refaktoryzację testami w całym systemie**.
   - Możemy całkowicie wymienić algorytm pod maską (np. przejść z rekurencyjnego sortowania topologicznego na algorytm Kahna albo z pełnego przeglądu w problemie plecakowym na programowanie dynamiczne), zmienić podział na klasy pomocnicze, a **testy pozostają zielone**, dopóki biznesowy kontrakt `Wejście -> Wyjście` jest spełniony.
3. **Dlaczego mockowanie zwykłych, szybkich kroków pośrednich jest błędem?**
   - Załóżmy, że wewnątrz `StageParallelization` wywołujemy krok `GraphTopologicalSort`. Jeśli w teście `StageParallelization` zamockujemy `GraphTopologicalSort`, to **do testu wyciekają szczegóły implementacyjne** (test zaczyna wiedzieć, *jak* `StageParallelization` liczy wynik, zamiast sprawdzać, *co* wyliczył).
   - Każda zmiana wewnętrznej struktury klas pomocniczych złamie taki test (*fragile test*), mimo że wynik biznesowy nadal jest poprawny.
4. **Co jeśli jeden z kroków wykonuje efekt uboczny (mutuje stan zewnętrzny)?**
   - Jeśli w środku procedury pojawia się krok, który zapisuje coś w bazie, wysyła wiadomość na kolejkę lub zmienia stan innego modułu, to **całość przestaje być czystą transformatą, a staje się problemem Integracyjnym**!
   - Wówczas zmienia się klasa problemu (lub musimy wydzielić czystą transformatę od otaczającego ją integratora), a wraz z nią strategia testowania.

### Wyjątek ze slajdu 21 („A jednak ten mock…”): Kiedy czysta transformata wymaga mocka lub stuba?
Istnieje jeden uzasadniony przypadek, w którym testujemy w pełni **bezstanową transformatę** (żaden krok nie mutuje stanu zewnętrznego!), a mimo to sięgamy po mock lub stub:

> **Wyjątek:** Gdy jeden z bezstanowych kroków pośrednich transformaty jest **bardzo kosztowny** — **finansowo** (np. płatne za każde wywołanie zewnętrzne API przeliczające dane / LLM / silnik wyceny) lub **obliczeniowo/wydajnościowo** (np. ciężki solver matematyczny trwający wiele sekund).

W takiej sytuacji rozdzielamy odpowiedzialność testową na dwie części:
1. Kosztowny krok (np. `ExpensiveStep`) testujemy **osobno** w izolacji (również *output-based*, ale na kontrolowanym, rzadziej odpalanym zestawie testów).
2. W teście nadrzędnej transformaty podstawiamy za ten krok **stub/mock**, aby testy działały błyskawicznie i za darmo, oraz weryfikujemy interakcję — np. czy nasza procedura wywołała ten kosztowny krok tylko raz (`expensiveStepIsCalledOnce()`), a nie w pętli przez pomyłkę programisty.

---

## 3. Deep-Dive #1: Wzorzec `Assert Object` w Pythonie (`SmartSchedule`)

Przy testowaniu *output-based* pojawia się specyficzne wyzwanie inżynieryjne:
- Transformaty mają mnóstwo przypadków brzegowych, więc powstaje dla nich **dużo testów** (np. 30–50 testów sprawdzających różne konfiguracje etapów i kalendarzy).
- Jednocześnie w trakcie odkrywania głębokiego modelu (*Deep Model*) **wewnętrzna struktura obiektu wynikowego często ewoluuje** (np. w klasie `Schedule` słownik `dates: dict[str, TimeSlot]` może zmienić reprezentację na drzewo przedziałowe lub słownik indeksowany obiektem `StageId`).

Gdyby każdy z 40 testów sięgał bezpośrednio do bebechów wyniku (`assert schedule.dates["S1"].to <= schedule.dates["S4-Reference"].from_`), to:
1. Testy byłyby trudne do czytania (techniczny szum zamiast języka domeny).
2. Każda zmiana wewnętrznej reprezentacji typu `Schedule` zmuszałaby nas do przepisywania wszystkich 40 testów!

Rozwiązaniem tego problemu jest wzorzec **`Assert Object`** (płynne, domenowe API asercji opakowujące obiekt wynikowy).

### Implementacja w repozytorium `SmartSchedule` (Python)

Przyjrzyjmy się trzem współpracującym plikom w naszym repozytorium:
- [`tests/smartschedule/planning/schedule/assertions/schedule_assert.py`](file:///home/user/Pulpit/My/DDD/python/tests/smartschedule/planning/schedule/assertions/schedule_assert.py)
- [`tests/smartschedule/planning/schedule/assertions/stage_assert.py`](file:///home/user/Pulpit/My/DDD/python/tests/smartschedule/planning/schedule/assertions/stage_assert.py)
- [`tests/smartschedule/planning/schedule/test_schedule_calculation.py`](file:///home/user/Pulpit/My/DDD/python/tests/smartschedule/planning/schedule/test_schedule_calculation.py)

#### 1. `ScheduleAssert` ([`schedule_assert.py`](file:///home/user/Pulpit/My/DDD/python/tests/smartschedule/planning/schedule/assertions/schedule_assert.py#L7-L29))
```python
class ScheduleAssert:
    def __init__(self, schedule: Schedule) -> None:
        self._schedule = schedule

    def assert_has_stages(self, number: int) -> None:
        __tracebackhide__ = True

        actual = len(self._schedule.dates)
        assert actual == number, f"Expected to have {number} stages, but got {actual}"

    def assert_has_stage(self, stage_name: str) -> StageScheduleAssert:
        __tracebackhide__ = True

        all_stages_names = list(self._schedule.dates.keys())
        assert (
            stage_name in all_stages_names
        ), f"Expected to have stage {stage_name}, but not found in {all_stages_names}"
        return StageScheduleAssert(self._schedule.dates[stage_name], self._schedule)

    def assert_is_empty(self) -> None:
        __tracebackhide__ = True

        assert not self._schedule.dates, "Expected to be empty, but it's not"
```

#### 2. `StageAssert` oraz `StageScheduleAssert` ([`stage_assert.py`](file:///home/user/Pulpit/My/DDD/python/tests/smartschedule/planning/schedule/assertions/stage_assert.py#L10-L70))
```python
class StageAssert:
    def __init__(self, actual: TimeSlot) -> None:
        self._actual = actual

    def assert_with_slot(self, expected: TimeSlot) -> Self:
        __tracebackhide__ = True

        assert (
            self._actual == expected
        ), f"Expected to be {expected}, but got {self._actual}"
        return self
    # ...

class StageScheduleAssert(StageAssert):
    def __init__(self, actual: TimeSlot, schedule: Schedule) -> None:
        super().__init__(actual)
        self._schedule = schedule

    def assert_is_before(self, stage_name: str) -> None:
        __tracebackhide__ = True

        schedule_from = self._schedule.dates[stage_name].from_

        assert (
            self._actual.to <= schedule_from
        ), f"Expected to be before {schedule_from}, but is not ({self._actual})"

    def assert_starts_together_with(self, stage_name: str) -> None:
        __tracebackhide__ = True

        schedule_from = self._schedule.dates[stage_name].from_

        assert (
            self._actual.from_ == schedule_from
        ), f"Expected to start together with {schedule_from}, but is not ({self._actual.from_})"

    def assert_is_after(self, stage_name: str) -> None:
        __tracebackhide__ = True

        schedule_to = self._schedule.dates[stage_name].to

        assert (
            self._actual.from_ >= schedule_to
        ), f"Expected to be after {schedule_to}, but is not ({self._actual})"
```

> [!TIP]
> **Pythonowy smaczek (`__tracebackhide__ = True`):** Zwróć uwagę na zmienną lokalną `__tracebackhide__ = True` w każdej metodzie asercyjnej. Jest to specjalna flaga rozpoznawana przez `pytest`. Gdy asercja wewnątrz `ScheduleAssert` lub `StageScheduleAssert` rzuci wyjątek `AssertionError`, `pytest` ukrywa w stacktrace wnętrze metody pomocniczej i wskazuje w raporcie błędu **dokładnie tę linijkę w teście (`test_schedule_calculation.py`), która wywołała asercję**!

#### 3. Porównanie w teście ([`test_schedule_calculation.py`](file:///home/user/Pulpit/My/DDD/python/tests/smartschedule/planning/schedule/test_schedule_calculation.py#L111-L144)):

| Bez wzorca `Assert Object` (kruche asercje techniczne) | Z wzorcem `Assert Object` (`ScheduleAssert`) |
| :--- | :--- |
| ```python
assert "S1" in schedule.dates
assert schedule.dates["S1"] == dec_29_jan_1
assert schedule.dates["S1"].to <= schedule.dates["S4-Reference"].from_

assert "S2" in schedule.dates
assert schedule.dates["S2"] == jan_1_11
assert schedule.dates["S2"].from_ == schedule.dates["S4-Reference"].from_

assert "S3" in schedule.dates
assert schedule.dates["S3"] == jan_5_7
assert schedule.dates["S3"].from_ >= schedule.dates["S4-Reference"].to
``` | ```python
schedule_assert = ScheduleAssert(schedule)
schedule_assert.assert_has_stage("S1").assert_with_slot(
    dec_29_jan_1
).assert_is_before("S4-Reference")
schedule_assert.assert_has_stage("S2").assert_with_slot(
    jan_1_11
).assert_starts_together_with("S4-Reference")
schedule_assert.assert_has_stage("S3").assert_with_slot(
    jan_5_7
).assert_is_after("S4-Reference")
``` |
| **Wady:** Wyciek struktury `schedule.dates[...]`, ręczne operowanie na `.from_` i `.to`, konieczność edycji dziesiątek testów przy zmianie reprezentacji `Schedule`. | **Zalety:** Test czyta się jak specyfikację domenową, łańcuchowe wywołania (*Fluent Interface* dzięki zwracaniu `StageScheduleAssert` i `Self`), pełna izolacja testów od wewnętrznej budowy `Schedule`. |

---

## 4. Deep-Dive #2: Dekompozycja Obiektowa vs Dekompozycja Algorytmiczna w Pythonie

Jak dzielić złożoną transformatę na mniejsze elementy, gdy cały algorytm nie mieści się w jednej krótkiej funkcji? W lekcji Jakub zestawia ze sobą dwa fundamentalnie różne sposoby myślenia: **dekompozycję obiektową** oraz **dekompozycję algorytmiczną**.

### Kiedy dekompozycja obiektowa ma sens, a dlaczego w transformatach jest antywzorcem?
- **Dekompozycja obiektowa** (obiekty-encje przechowujące wewnętrzny, mutowalny stan i pilnujące kolejności interakcji) sprawdza się świetnie w klasie problemów **Rywalizacji o zasoby** (np. agregat `ResourceAvailability` czy `ProjectAllocations`), gdzie modelujemy cykl życia zasobu w czasie i chronimy niezmienniki podczas zmian stanu.
- Natomiast **zastosowanie dekompozycji obiektowej do bezstanowej transformaty jest groźnym antywzorcem**! Prowadzi do sztucznego wprowadzania stanu tam, gdzie go w ogóle nie było, oraz do **sprzężenia czasowego (*Temporal Coupling*)**.

### Antywzorzec ze slajdu 27: `StageManager` (błędna dekompozycja obiektowa transformaty)
Spójrzmy na antywzorzec przedstawiony na slajdzie 27 (przełożony na Pythona):

```python
# ❌ ANTYWZORZEC: Dekompozycja obiektowa z mutacją stanu i Temporal Coupling
class StageManager:
    def __init__(self, stages: set[Stage]) -> None:
        self._stages = stages  # 1. Sztuczne przetrzymywanie stanu w polu obiektu

    def calculate_dependencies(self) -> ParallelStagesList:
        graph = GraphCreator(self._stages).create()
        graph.sort()  # 2. Mutacja obiektu `graph` in-place (zwraca None!)
        # ⚠️ TEMPORAL COUPLING: Jeśli ktoś wywoła ResultExtractor(graph)
        # przed graph.sort(), kod się skompiluje/uruchomi, ale zwróci bzdury!
        return ResultExtractor(graph).extract()
```

Dlaczego ten kod jest zły?
1. **Sztuczny stan (`self._stages`):** Klasa `StageManager` wiąże dane wejściowe ze swoim cyklem życia, przez co jedna instancja serwisu nie jest już bezpieczna wątkowo i nadaje się tylko do jednorazowego użytku.
2. **Mutacja in-place i *Temporal Coupling* (`graph.sort()`):** Metoda `graph.sort()` modyfikuje wewnętrzny stan obiektu `graph` i nie zwraca nowego typu. Następny krok — `ResultExtractor(graph)` — przyjmuje ten sam typ `Graph`. Kompilator ani *type checker* (`mypy`) nie są w stanie wykryć błędu, jeśli programista zapomni wywołać `graph.sort()` lub zamieni linijki miejscami!

### Wzorzec z repozytorium `SmartSchedule`: Dekompozycja algorytmiczna („podział tasakiem od góry do dołu”)

W prawdziwej transformacie tniemy problem **algorytmicznie na sekwencję bezstanowych kroków (pipeline)**, gdzie **wyjście kroku $N$ ma dedykowany typ będący wejściem kroku $N+1$**:

```mermaid
flowchart LR
    T0(["set[Stage]"]) --> K1["1. StagesToNodes<br/>.calculate()"]
    K1 --> T1(["Nodes[Stage]"])
    T1 --> K2["2. GraphTopologicalSort[Stage]<br/>.sort()"]
    K2 --> T2(["SortedNodes[Stage]"])
    T2 --> K3["3. SortedNodesToParallelizedStages<br/>.calculate()"]
    K3 --> T3(["ParallelStagesList"])

    style T0 fill:#fff3cd,stroke:#d39e00,color:#000
    style T1 fill:#fff3cd,stroke:#d39e00,color:#000
    style T2 fill:#fff3cd,stroke:#d39e00,color:#000
    style T3 fill:#d4edda,stroke:#28a745,color:#000
    style K1 fill:#e8f4f8,stroke:#0066cc,color:#000
    style K2 fill:#e8f4f8,stroke:#0066cc,color:#000
    style K3 fill:#e8f4f8,stroke:#0066cc,color:#000
```

Sprawdźmy, jak wygląda to w rzeczywistym kodzie Pythona w `SmartSchedule`:

#### 1. Punkt wejścia transformaty: [`stage_parallelization.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/stage_parallelization.py#L12-L16)
```python
class StageParallelization:
    def of(self, stages: set[Stage]) -> ParallelStagesList:
        nodes = StagesToNodes().calculate(list(stages))
        sorted_nodes = GraphTopologicalSort[Stage]().sort(nodes)
        return SortedNodesToParallelizedStages().calculate(sorted_nodes)
```

#### 2. Krok 1 (`list[Stage] -> Nodes[Stage]`): [`stages_to_nodes.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/stages_to_nodes.py#L6-L16)
```python
class StagesToNodes:
    def calculate(self, stages: list[Stage]) -> Nodes[Stage]:
        result: dict[str, Node[Stage]] = {
            stage.name: Node(stage.name, stage) for stage in stages
        }

        for i, stage in enumerate(stages):
            self._explicit_dependencies(stage, result)
            self._shared_resources(stage, stages[i + 1 :], result)

        return Nodes(set(result.values()))
```

#### 3. Krok 2 (`Nodes[T] -> SortedNodes[T]`): [`graph_topological_sort.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/sorter/graph_topological_sort.py#L7-L10)
```python
class GraphTopologicalSort[T]:
    def sort(self, nodes: Nodes[T]) -> SortedNodes[T]:
        return self._create_sorted_nodes_recursively(nodes, SortedNodes[T].empty())
```

#### 4. Krok 3 (`SortedNodes[Stage] -> ParallelStagesList`): [`sorted_nodes_to_parallelized_stages.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/sorted_nodes_to_parallelized_stages.py#L9-L15)
```python
class SortedNodesToParallelizedStages:
    def calculate(self, sorted_nodes: SortedNodes[Stage]) -> ParallelStagesList:
        parallelized = [
            ParallelStages({node.content for node in nodes.nodes})
            for nodes in sorted_nodes.all
        ]
        return ParallelStagesList(parallelized)
```

### Dwa kluczowe wnioski architektoniczne z tego podziału:
1. **System typów wymusza kolejność kroków (brak *Temporal Coupling*):**
   - Nie da się przekazać nieposortowanego `Nodes[Stage]` bezpośrednio do `SortedNodesToParallelizedStages.calculate()`, ponieważ metoda ta wymaga typu `SortedNodes[Stage]`.
   - Единственный sposób na uzyskanie obiektu typu `SortedNodes[Stage]` to przepuszczenie `Nodes[Stage]` przez `GraphTopologicalSort.sort()`. Kolejność kroków algorytmu jest zakodowana w sygnaturach typów!
2. **Dlaczego `GraphTopologicalSort` wydzielono do osobnego pakietu `smartschedule/sorter/`?**
   - Kroki `StagesToNodes` oraz `SortedNodesToParallelizedStages` są specyficzne dla domeny planowania etapów (`Stage`) i stanowią jedynie cienkie adaptery tłumaczące język `Planning` na generyczny język grafów.
   - Natomiast `GraphTopologicalSort[T]` operuje na generycznych `Nodes[T] -> SortedNodes[T]`. Wydzielenie go osobno zapewnia **reużywalność** w dowolnym innym miejscu systemu (np. do układania zależności między czymkolwiek innym niż `Stage`) oraz pozwala przetestować sam algorytm grafowy *output-based* w pełnej izolacji od logiki zasobów czy etapów.

---

## 5. Potęga Value Objects w transformatach (Slajdy 29–49)

Drugim filarem implementacji transformat są **Value Objects (Obiekty Wartości)**. Skoro transformata jest funkcją przekształcającą wartości wejściowe w wartości wyjściowe, to właśnie *Value Objects* stanowią naturalny budulec zarówno jej dziedziny (wejścia), kroków pośrednich, jak i przeciwdziedziny (wyjścia).

### Fundamentalna właściwość + 6 cech Value Objects:

> **Porównywanie przez wartość wszystkich pól (*Structural Equality*):** Dwa *Value Objects* są sobie równe (`a == b`) wtedy i tylko wtedy, gdy wszystkie ich atrybuty mają te same wartości. Nie posiadają one tożsamości (ID) śledzonej w czasie.

#### 1. Modelowanie konceptualnej całości poprzez powiązanie wielu atrybutów
Zamiast przekazywać do funkcji luźne prymitywy (tzw. *Primitive Obsession*), łączymy atrybuty, które w domenie tworzą jedno pojęcie — np. `TimeSlot(from_, to)` albo `Edge(source, target)`.
- **Ochrona sygnatur metod:** Jakub pokazuje na slajdach świetny przykład z grafem: jeśli metody transformaty przyjmują obiekt `Edge(source, target)`, a biznes dodaje wymaganie obsługiwania wag krawędzi, dopisujemy pole `weight` wewnątrz klasy `Edge(source, target, weight)`. **Sygnatury dziesiątek metod przyjmujących `Edge` lub `list[Edge]` w ogóle się nie zmieniają!**

#### 2. Niemutowalność (*Immutability* — `@dataclass(frozen=True)` w Pythonie / `record` w Javie)
Po utworzeniu obiektu *Value Object* nie można zmienić żadnego jego pola. Każda operacja „modyfikująca” w rzeczywistości **tworzy i zwraca zupełnie nową instancję**.
- W transformatach nie ma zapisu stanu pośredniego do bazy, więc nie interesują nas żadne ograniczenia ORM-ów (które historycznie bywały niechętne niemutowalnym obiektom).
- Przykład z [`smartschedule/shared/timeslot/time_slot.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/timeslot/time_slot.py#L9-L69):
  ```python
  @dataclass(frozen=True)
  class TimeSlot:
      from_: datetime
      to: datetime

      def stretch(self, duration: timedelta) -> TimeSlot:
          # Zwraca nowy obiekt TimeSlot zamiast mutować self.from_ i self.to!
          return TimeSlot(self.from_ - duration, self.to + duration)
  ```
- Przykład z [`smartschedule/simulation/simulated_capabilities.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/simulation/simulated_capabilities.py#L10-L22):
  ```python
  @dataclass(frozen=True)
  class SimulatedCapabilities:
      capabilities: list[AvailableResourceCapability]

      def add(
          self, *new_capabilities: AvailableResourceCapability
      ) -> SimulatedCapabilities:
          new_availabilities = self.capabilities + list(new_capabilities)
          return SimulatedCapabilities(new_availabilities)
  ```

#### 3. Enkapsulacja deskryptywnych operacji i przeciążanie operatorów
*Value Object* to nie jest „głupia struktura danych” (DTO). Zawiera on bogate, czyste funkcje operujące na jego danych — np. w [`TimeSlot`](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/timeslot/time_slot.py#L34-L66):
- `within(other: TimeSlot) -> bool`
- `overlaps(other: TimeSlot) -> bool`
- `common_part_with(other: TimeSlot) -> TimeSlot`
- `leftover_after_removing_common_with(other: TimeSlot) -> list[TimeSlot]`
- W Pythonie (czy Kotlinie/C#) możemy dodatkowo wykorzystać **przeciążanie operatorów** (`__add__`, `__sub__`), np. dodawanie kwot `Money + Money` lub odejmowanie zbiorów wymagań.

#### 4. Wyrażanie dziedziny i przeciwdziedziny transformaty w systemie typów
Bogate *Value Objects* sprawiają, że sygnatura metody sama w sobie dokumentuje transformację biznesową:
- Na slajdach: `Demands.missingDemands(Allocations) -> NotSatisfiedDemands`
- W naszym kodzie Pythona ([`smartschedule/allocation/demands.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/demands.py#L35-L42)):
  ```python
  def missing_demands(self, allocations: Allocations) -> Demands:
      return Demands(
          [
              demand
              for demand in self.all
              if not self._satisfied_by(demand, allocations)
          ]
      )
  ```
- Zamiast operować na `list[dict[str, Any]]`, mamy pełną ekspresję domenową: mając żądania (`Demands`), podajemy obecne alokacje (`Allocations`) i otrzymujemy brakujące żądania.

#### 5. Samowalidacja przy tworzeniu obiektu (*Self-Validation*)
Konstruktor lub metoda wytwórcza *Value Objectu* pilnuje jego niezmienników w momencie narodzin obiektu (np. w `TimeSlot` zasada `from_ <= to` lub dla `Percentage` wartość z przedziału `0..100`).
- Dzięki temu kod właściwej transformaty **nie musi być zaśmiecony defensywnymi `if`-ami** sprawdzającymi, czy początek przedziału czasowego nie jest późniejszy niż jego koniec. Jeśli obiekt typu `TimeSlot` istnieje, to z definicji jest poprawny!

#### 6. Łatwa lokalna zmiana wewnętrznej reprezentacji bez dotykania kodu transformaty
Ponieważ operacje na danych są zamknięte wewnątrz metod *Value Objectu* (np. `slot1.overlaps(slot2)`), możemy zmienić wewnętrzny sposób przechowywania danych w tym obiekcie (np. zamiast `from_: datetime, to: datetime` przechowywać `start: datetime, duration: timedelta` albo milisekundy od epoki Unix), a **kod algorytmu transformaty korzystający z tych metod pozostaje całkowicie nietknięty**.

### Złota heurystyka ze slajdu 49

> [!IMPORTANT]
> **Złota heurystyka projektowa (Slajd 49):**
> *„Przy implementacji konceptu z przestrzeni problemu, **załóż, że modelujesz Value Object**, a potem (ewentualnie) wyprowadź się z błędu.”*

Dlaczego warto zaczynać od założenia, że każdy nowy koncept to *Value Object*?
- Bo *Value Object* jest najprostszym, najbezpieczniejszym, niemutowalnym i najłatwiejszym w testowaniu *building blockiem*.
- Dopiero wtedy, gdy udowodnisz, że dany obiekt **musi być śledzony w czasie przez swoją tożsamość (ID)** niezależnie od zmian swoich atrybutów i podlega **konkurencyjnej mutacji stanu**, wyprowadzasz się z błędu i awansujesz go do roli Encji lub Agregatu.

---

## 6. Serwisy Domenowe (*Domain Services*) i *Pure Fabrication* (GRASP) (Slajdy 50–53)

Skoro *Value Objects* potrafią tak wiele (jak widzieliśmy w `Schedule.based_on_start_day(...)` czy `TimeSlot.common_part_with(...)`), to kiedy sam *Value Object* przestaje wystarczać?

### Kiedy potrzebujemy *Domain Service*?
Wyobraźmy sobie wieloetapową transformatę, która:
- angażuje **wiele różnych *Value Objects*** z różnych miejsc (np. `Stage`, `Nodes[Stage]`, `SortedNodes[Stage]`, `ParallelStagesList`),
- realizuje złożony, wielokrokowy proces obliczeniowy (taki jak nasz pipeline zrównoleglania etapów).

Próba „wepchnięcia” całej tej procedury jako metody do jednego z *Value Objects* (np. `stage.parallelize_with(other_stages)`) byłaby nienaturalna, łamałaby zasadę pojedynczej odpowiedzialności (SRP) i obciążała prosty *Value Object* wiedzą o całym algorytmie grafowym.

### Rola *Domain Service* jako *Pure Fabrication* (Czysty Fabrykat z GRASP)
W takich sytuacjach wprowadzamy **Serwis Domenowy (*Domain Service*)** — np. `StageParallelization` (na slajdach nazywany też `Parallelizator`).

```mermaid
classDiagram
    class StageParallelization {
        <<Domain Service / Pure Fabrication>>
        +of(stages: set~Stage~) ParallelStagesList
    }
    class StagesToNodes {
        +calculate(stages: list~Stage~) Nodes~Stage~
    }
    class GraphTopologicalSort~Stage~ {
        +sort(nodes: Nodes~Stage~) SortedNodes~Stage~
    }
    class SortedNodesToParallelizedStages {
        +calculate(sorted_nodes: SortedNodes~Stage~) ParallelStagesList
    }

    StageParallelization --> StagesToNodes : Krok 1
    StageParallelization --> GraphTopologicalSort~Stage~ : Krok 2
    StageParallelization --> SortedNodesToParallelizedStages : Krok 3
```

Najważniejsze cechy *Domain Service* w transformatach:
1. **Jest to „sztuczny obiekt” reprezentujący czynność/algorytm, a nie rzecz fizyczną** — w katalogu wzorców **GRASP** (*General Responsibility Assignment Software Patterns* Craiga Larmana) odpowiada mu wzorzec **Pure Fabrication (Czysty Fabrykat)**. Tworzymy go specjalnie po to, by zachować wysoką spójność (*High Cohesion*) i niskie sprzężenie (*Low Coupling*) naszych *Value Objects*.
2. **Jest całkowicie bezstanowy** — nie przechowuje danych domenowych w polach pomiędzy wywołaniami.
3. **Zamyka kroki transformaty za stabilnym interfejsem** — świat zewnętrzny widzi tylko kontrakt `StageParallelization().of(stages: set[Stage]) -> ParallelStagesList`. To właśnie na tym stabilnym interfejsie opieramy nasze testy *output-based*.

---

## 7. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi)

1. **Dlaczego bardzo ważne dla biznesu obszary z `SmartSchedule` — takie jak zrównoleglanie etapów na grafie (`StageParallelization`) czy symulacja opłacalności oparta o problem plecakowy (`Simulation`) — nie zawierają żadnych agregatów?**
   $\rightarrow$ **Odpowiedź:** Ponieważ o użyciu agregatu nie decyduje to, jak ważny lub trudny matematycznie jest dany obszar (*Core / Generic Core*), lecz **klasa problemu technicznego**. Agregat służy wyłącznie do ochrony niezmienników podczas konkurencyjnej zmiany stanu (**Rywalizacja o zasoby**). Zrównoleglanie etapów oraz symulacja to bezstanowe **Transformaty (Obliczenia)** typu $\text{Wejście} \rightarrow \text{Wyjście}$, w których nie ma współdzielonego, mutowanego stanu — dlatego implementujemy je za pomocą czystych funkcji, *Value Objects* i *Domain Services*, co daje nam łatwe zrównoleglanie w wątkach i brak ograniczeń ze strony ORM-a.

2. **Na czym polega strategia testowania *Output-based testing* w transformatach i dlaczego w 99% przypadków wyklucza ona stosowanie mocków?**
   $\rightarrow$ **Odpowiedź:** W *Output-based testing* traktujemy badaną transformatę (moduł, klasę lub funkcję) jak **czarną skrzynkę (*black-box*)**: podajemy dane wejściowe i weryfikujemy wyłącznie poprawność zwróconego wyniku końcowego, nie zaglądając do stanów ani kroków pośrednich. Rezygnacja z mockowania kroków wewnętrznych (np. `GraphTopologicalSort` wewnątrz `StageParallelization`) zapobiega wyciekowi szczegółów implementacyjnych do testów i daje najstabilniejsze testy w systemie — możemy całkowicie przebudować algorytm pod maską, a testy pozostaną zielone, dopóki spełniony jest kontrakt wejście–wyjście.

3. **W jakim wyjątkowym przypadku test czystej, bezstanowej transformaty może jednak wymagać użycia mocka lub stuba (i co się dzieje, gdy krok pośredni mutuje stan zewnętrzny)?**
   $\rightarrow$ **Odpowiedź:** Jeśli krok pośredni mutuje stan zewnętrzny (ma efekt uboczny), to badana procedura **przestaje być transformatą, a staje się problemem Integracyjnym** (co wymaga innej strategii testowania). Natomiast w czystej, bezstanowej transformacie mock lub stub jest uzasadniony wyłącznie wtedy, gdy jeden z bezstanowych kroków pośrednich jest **bardzo kosztowny finansowo** (np. płatne wywołanie zewnętrznego API) lub **obliczeniowo/wydajnościowo**. Wówczas ten kosztowny krok testujemy osobno w izolacji, a w teście nadrzędnej transformaty zastępujemy go stubem/mockiem i sprawdzamy np. czy został wywołany dokładnie raz (`expensiveStepIsCalledOnce()`).

4. **Jaki problem rozwiązuje wzorzec `Assert Object` (np. `ScheduleAssert` i `StageScheduleAssert` w Pythonie) podczas testowania transformat?**
   $\rightarrow$ **Odpowiedź:** Transformaty wymagają dużej liczby testów sprawdzających przypadki brzegowe, a jednocześnie wewnętrzna struktura zwracanego obiektu wynikowego (np. `Schedule`) często zmienia się podczas rozwoju modelu. Wzorzec `Assert Object` hermetyzuje dostęp do wewnętrznej struktury wyniku za płynnym, domenowym API (np. `ScheduleAssert(schedule).assert_has_stage("S1").assert_with_slot(...).assert_is_before("S4-Reference")`). Dzięki temu testy czytają się jak specyfikacja biznesowa, a gdy zmienimy wewnętrzną reprezentację `Schedule`, aktualizujemy wyłącznie kod w `ScheduleAssert` zamiast poprawiać asercje w dziesiątkach testów.

5. **Czym różni się dekompozycja algorytmiczna (`StageParallelization`) od błędnej w przypadku transformat dekompozycji obiektowej (`StageManager`)?**
   $\rightarrow$ **Odpowiedź:** Błędna w transformatach dekompozycja obiektowa (`StageManager`) przetrzymuje dane wejściowe w polach obiektu (`self._stages`) i wykonuje operacje mutujące stan w miejscu (np. `graph.sort()` zwracające `None` przed `ResultExtractor(graph)`), co wprowadza **sprzężenie czasowe (*Temporal Coupling*)** niewykrywalne przez system typów. Z kolei **dekompozycja algorytmiczna** dzieli transformatę „tasakiem od góry do dołu” na pipeline czystych kroków (`StagesToNodes` $\rightarrow$ `GraphTopologicalSort` $\rightarrow$ `SortedNodesToParallelizedStages`), w którym każdy krok zwraca **nowy, dedykowany typ** (`Nodes[Stage]` $\rightarrow$ `SortedNodes[Stage]` $\rightarrow$ `ParallelStagesList`). Dzięki temu kompilator / *type checker* sam wymusza jedyną poprawną kolejność wywołań.

6. **Jakie jest 6 kluczowych cech *Value Objects*, które czynią je idealnym budulcem transformat, i jak brzmi złota heurystyka ze slajdu 49?**
   $\rightarrow$ **Odpowiedź:** Poza porównywaniem przez wartość wszystkich pól (*structural equality*), *Value Objects* cechują się: 1) **modelowaniem konceptualnej całości** przez powiązanie wielu atrybutów ( co chroni sygnatury metod przy dodawaniu np. `weight` do `Edge`), 2) **niemutowalnością** (`@dataclass(frozen=True)` — każda operacja jak `TimeSlot.stretch` zwraca nowy obiekt), 3) **enkapsulacją deskryptywnych operacji** i przeciążaniem operatorów (`+`, `-`), 4) **wyrażaniem dziedziny i przeciwdziedziny transformaty w systemie typów** (np. `Demands.missing_demands(Allocations) -> Demands`), 5) **samowalidacją przy tworzeniu obiektu**, oraz 6) **łatwą lokalną zmianą wewnętrznej reprezentacji** bez dotykania kodu transformaty. Złota heurystyka brzmi: ***„Przy implementacji konceptu z przestrzeni problemu, załóż, że modelujesz Value Object, a potem (ewentualnie) wyprowadź się z błędu.”***

7. **Kiedy w implementacji transformaty wprowadzamy *Domain Service* (np. `StageParallelization`) i jakiemu wzorcowi z katalogu GRASP on odpowiada?**
   $\rightarrow$ **Odpowiedź:** *Domain Service* wprowadzamy wtedy, gdy transformata jest wieloetapowa i operuje na wielu różnych *Value Objects*, przez co przypisanie jej do pojedynczego *Value Objectu* byłoby sztuczne i naruszało spójność. Taki serwis domenowy jest całkowicie bezstanowym „sztucznym obiektem” (w katalogu **GRASP** jest to wzorzec **Pure Fabrication / Czysty Fabrykat**), którego zadaniem jest zamknięcie kroków algorytmu transformaty za jednym stabilnym interfejsem, stanowiącym idealny punkt zaczepienia dla testów *output-based*.
