# M08L02 – Implementacja transformacji/obliczenia – Heurystyki doboru paradygmatu

- **Moduł:** 08 – Transformaty (Obliczenia) (`M08L02`)
- **Prezentacja:** [`DD_M08L02_prezentacja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2008%20-%20Transformaty%20(Obliczenia)/DD_M08L02_prezentacja.pdf)
- **Transkrypcja:** [`DD_M08L02_transkrypcja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2008%20-%20Transformaty%20(Obliczenia)/DD_M08L02_transkrypcja.pdf) / [`DD_M08_transkrypcje.md`](file:///home/user/Pulpit/My/DDD/Moduł%2008%20-%20Transformaty%20(Obliczenia)/DD_M08_transkrypcje.md)
- **Mapa szkolenia:** [`DD_DomainDrivers_mapa.png`](file:///home/user/Pulpit/My/DDD/DD_DomainDrivers_mapa.png)

> **Główna myśl lekcji:** Nawet jeśli w codziennej pracy rzadko mamy pełną swobodę wyboru języka programowania czy silnika bazy danych od zera, to **zawsze mamy wpływ na miejsce wykonania transformaty** (Klient/Frontend vs Warstwa Aplikacji/Backend vs Baza danych) oraz **styl implementacyjny** (proceduralny, funkcyjny lub obiektowy). Zamiast zaczynać od ulubionego młotka technologicznego („wszystko w SQL-u” vs „przepisujemy na Haskella”), stosujemy **zawężanie stożka możliwości** oparte na lokalizacji danych wejściowych i driverach architektonicznych (rozszerzalność/zmienność, prywatność, wydajność, testowalność). Co kluczowe: **nie potrzebujemy języka czysto funkcyjnego ani proceduralnego, by w języku obiektowym pisać czytelne procedury w stylu funkcyjnym**, a przy bezstanowych transformatach pytanie *„model danych czy model domeny — co najpierw?”* zamienia się w pytanie: **„które z nich w ogóle robimy jako jedyne?”**.

---

## 1. Scenka otwierająca: Fundamentalista RAM-u i SQL-a kontra Ekstremista Funkcyjny

Lekcja otwiera się satyrycznym, ale boleśnie prawdziwym starciem dwóch skrajnych postaw inżynierskich, którym powierzono implementację **już odkrytych głębokich modeli** z Modułu 03 — problemu grafowego (`StageParallelization`) oraz problemu plecakowego (`Simulation`):

```mermaid
flowchart LR
    subgraph Marian["🛠️ Marian: 'Fundamentalista RAM-u i SQL-a'"]
        M1["'Od stanu w bazie nie uciekniesz!'"]
        M2["'Każdy problem da się przetłumaczyć<br/>na problem zużytego RAM-u'"]
        M3["Sortowanie topologiczne grafu<br/>w WITH RECURSIVE CTE (SQL)"]
        M4["Plan na problem plecakowy:<br/>'Zaraz napiszę do tych tornistrów SQL-a'"]
    end

    subgraph Brajan["🦄 Brajan: 'Cyniczny Ekstremista Funkcyjny'"]
        B1["'Bezstanowe obliczenie? Idealny pretekst,<br/>żeby namówić szefa na Haskella lub Kotlina!'"]
        B2["Rzucanie buzzwordami skojarzonymi<br/>ze słowem 'bezstanowy':"]
        B3["Algebraic Data Types (sealed class Graph),<br/>Baza grafowa, Pipe & Filter"]
        B4["Sukces = system posiadający modne CECHY<br/>(np. funkcyjność), a nie realizujący CELE"]
    end

    Marian <-- "Jałowy spór o narzędzia<br/>zamiast analizy driverów" --> Brajan

    style Marian fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
    style Brajan fill:#f8d7da,stroke:#dc3545,stroke-width:2px,color:#000
```

### Co proponuje Marian? (Slajd 4 – Sortowanie topologiczne w `WITH RECURSIVE CTE`)
Marian żyje w przekonaniu, że wszystko należy robić jak najbliżej krzemu i tabel relacyjnych, dlatego zrównoleglanie etapów projektu zapisuje w rekurencyjnym zapytaniu SQL:

```sql
-- Slajd 4: Sortowanie topologiczne grafu w SQL wg Mariana
WITH RECURSIVE CTE AS (
    -- Base case: Select nodes with no incoming edges
    SELECT source, 1 as level
    FROM Edges
    WHERE source NOT IN (SELECT target FROM Edges)
    UNION ALL
    -- Recursive step: Select nodes whose dependencies are already in the CTE
    SELECT e.source, level + 1
    FROM Edges e
    JOIN CTE c ON e.target = c.source
    WHERE e.source NOT IN (SELECT source FROM CTE)
)
-- Select the final output, sorted by the level to ensure topological order
SELECT source FROM CTE ORDER BY level;
```

### Co proponuje Brajan? (Slajd 7 – `sealed class Graph` i baza grafowa)
Brajan na hasło „brak stanu i graf” natychmiast wyrzuca z siebie potok skojarzeń: *Haskell*, *Kotlin*, *Algebraic Data Types*, *baza grafowa*, *Pipe & Filter*:

```kotlin
// Slajd 7: Algebraiczny typ danych w Kotlinie wg Brajana
sealed class Graph {
    object Empty : Graph()
    data class Node(val value: Int, val edges: List<Edge>) : Graph()
    data class Edge(val node1: Node, val node2: Node)
}
```
Na propozycję bazy grafowej Marian trafnie ripostuje: *„Czyli co? Do tego problemu plecakowego mam wziąć bazę plecakową, tak?”*.

### Diagnoza Domain Drivers: Dlaczego obaj się mylą?
1. **Marian** zamyka się w swoich technologicznych okopach i próbuje wcisnąć każdy problem w zapytanie SQL, kompletnie ignorując to, skąd pochodzą dane wejściowe (w grafie etapów w ogóle nie ma ich jeszcze w bazie!), jak trudno testuje się i rozwija złożone polityki optymalizacyjne w SQL-u oraz jaką złożoność obliczeniową ma sam algorytm.
2. **Brajan** definiuje sukces projektu przez pryzmat **cech technicznych** (*„system jest fajny, bo ma cechę funkcyjności / używa ADT / stoi na bazie grafowej”*), zamiast przez pryzmat **celów biznesowych i driverów architektonicznych** (skalowalność, łatwość dostrajania polityk, testowalność, koszt utrzymania zespołu).

---

## 2. Zawężanie „stożka możliwości” — Krok 1: Gdzie wykonać transformatę?

Zamiast zgadywać technologię, Jakub i Sławek stosują metodę **zawężania stożka możliwości** (*cone of possibilities*). Istnieje skończona liczba miejsc (warstw), w których można wykonać obliczenie:
1. **Strona klienta (Frontend / przeglądarka / aplikacja mobilna)**
2. **Warstwa aplikacji (Backend / serwer aplikacyjny)**
3. **Baza danych (Silnik bazy danych)**

```mermaid
flowchart TD
    Start["🔍 KROK 1: Gdzie znajdują się dane wejściowe do transformaty?<br/>(Zasada nadrzędna: trzymaj obliczenia jak najbliżej źródła danych)"]

    Start --> Q_Source{"Skąd pochodzi<br/>99% danych wejściowych?"}

    Q_Source -- "Od użytkownika w UI<br/>(np. mały graf ~100 węzłów<br/>podawany przez planistę)" --> Check_Client{"Czy drivery pozwalają<br/>na wykonanie u Klienta?"}

    Check_Client -- "TAK: prosty algorytm,<br/>brak sekretnego know-how,<br/>potrzeba pracy offline" --> Loc_Client["📱 1. STRONA KLIENTA (Frontend)<br/>• Zero obciążenia serwera i sieci<br/>• Tryb Occasionally Connected (offline)"]
    Check_Client -- "NIE: sekretny algorytm (prywatność),<br/>częste zmiany (trudna propagacja),<br/>słabe urządzenie klienta / brak UI" --> Loc_App

    Q_Source -- "Z bazy danych (ogromny wolumen)<br/>lub mieszane (Baza + Parametry)" --> Check_DB{"Jaki jest charakter obliczenia<br/>i priorytet driverów?"}

    Check_DB -- "Ciężka analityka / agregacja / grupowanie<br/>99% danych w bazie, stabilna logika,<br/>wyciąganie do RAM-u zabije sieć" --> Loc_DB["🗄️ 3. BAZA DANYCH (np. SQL)<br/>• Obliczenie tuż przy danych<br/>• Brak kosztu transferu gigantycznego zbioru<br/>• 'If jest if-owi nierówny!'"]

    Check_DB -- "Złożona, zmienna logika domenowa,<br/>dostrajanie polityk (Comparator),<br/>wysoki priorytet testowalności,<br/>typowy use-case to mały podzbiór" --> Loc_App["⚙️ 2. WARSTWA APLIKACJI (Backend)<br/>• Wysoka ekspresyjność kodu i typów<br/>• Łatwe testy jednostkowe (Output-based)<br/>• Łatwe wstrzykiwanie polityk (StageParallelization, Simulation)"]

    style Start fill:#e8f4f8,stroke:#0066cc,stroke-width:2px,color:#000
    style Loc_Client fill:#d4edda,stroke:#28a745,stroke-width:2px,color:#000
    style Loc_App fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px,color:#000
    style Loc_DB fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
```

### Nadrzędna heurystyka lokalizacji
> **Złota zasada:** Trzymaj obliczenia (transformatę) **jak najbliżej źródła danych wejściowych**, o ile nie stoją temu na przeszkodzie cztery kluczowe drivery architektoniczne:
> 1. **Rozszerzalność i zmienność transformaty** (jak często algorytm się zmienia i jak łatwo wdrożyć zmianę?),
> 2. **Prywatność transformaty** (czy algorytm stanowi chronione *know-how* firmy?),
> 3. **Wydajność** (koszt przesyłu danych po sieci vs moc obliczeniowa urządzenia vs złożoność algorytmiczna),
> 4. **Testowalność** (jak łatwo napisać i utrzymać szybką siatkę testów regresyjnych?).

---

### Szczegółowa analiza 3 lokalizacji wykonania transformaty

#### 1. Strona klienta (Frontend / tryb *Occasionally Connected*)
W przypadku układania harmonogramu (`StageParallelization`) całe wejście (etapy i ich zależności, zazwyczaj do ~100 węzłów) pochodzi bezpośrednio od planisty klikającego w interfejsie.
- **Kiedy ma sens?**
  - Cały input jest już w przeglądarce lub aplikacji mobilnej użytkownika — możemy policzyć wynik natychmiast, **bez komunikacji sieciowej i bez obciążania serwera**.
  - Pozwala na pracę w trybie **`Occasionally Connected` (offline)**: planista układa i przelicza harmonogramy w samolocie lub na placu budowy bez internetu, a gotowy wynik jest zapisywany na serwerze dopiero po odzyskaniu połączenia.
- **3 czynniki dyskwalifikujące stronę klienta (Slajdy 25–27):**
  1. **Wydajność urządzenia klienta:** zbyt ciężki algorytm zawiesi przeglądarkę lub wydrenuje baterię telefonu.
  2. **Rozszerzalność i zmienność (trudność propagacji zmian):** jeśli często modyfikujemy algorytm, musimy wymusić aktualizację u wszystkich klientów (co przy aplikacjach desktopowych, mobilnych czy długich sesjach SPA bywa problematyczne).
  3. **Prywatność (sekretność) algorytmu:** kod wysłany na frontend (JavaScript / WebAssembly / kod aplikacji mobilnej) można zdekompilować. Jeśli algorytm wyceny, scoringu czy optymalizacji jest tajemnicą handlową firmy, **nie wolno** wysyłać go na klienta.

#### 2. Baza danych (SQL / procedury / zapytania analityczne)
- **Kiedy ma sens?**
  - Gdy **99% ogromnego wolumenu danych leży już w bazie danych**, a wyjęcie milionów rekordów po sieci do pamięci RAM aplikacji tylko po to, by je przefiltrować, pogrupować i zwrócić jedną liczbę lub małą tabelkę wynikową, zabiłoby wydajność.
  - **Odczarowanie dogmatu (*„Logika w bazie jak jakieś zwierzę?!”*):** Jak pamiętamy z Modułu 07, **„if jest if-owi nierówny”**. Czym innym jest grzebanie w bazie w regułach spójności transakcyjnej agregatu, a czym innym **bezstanowa transformata analityczna, grupowanie czy agregacja danych** — każde zapytanie `SELECT ... GROUP BY` jest z definicji transformatą i baza danych sprawdza się w tej roli znakomicie!
- **Kiedy baza danych przegrywa?**
  - Gdy logika wymaga częstego eksperymentowania, wstrzykiwania dynamicznych strategii/polityk biznesowych (np. `Comparator<SimulatedProject>`) oraz bogatego zestawu czytelnych testów jednostkowych.
  - Gdy próbujemy na siłę rozwiązywać złożony problem grafowy z wieloma skokami na ogromnym zbiorze w bazie relacyjnej (gdzie rekurencyjne `JOIN`-y doprowadzą do katastrofy wydajnościowej).

#### 3. Warstwa aplikacji (Backend) — dlaczego wygrała w `SmartSchedule`?
W dialogu analitycznym Domain Drivers analizują oba problemy z `SmartSchedule`:
1. **`StageParallelization` (graf etapów):**
   - Wejście jest małe (do ~100 węzłów) i przychodzi od użytkownika.
   - Nie ma tam żadnego egzotycznego przeszukiwania milionów krawędzi, więc dedykowana baza grafowa (o której marzył Brajan) jest całkowicie zbędna.
   - Ponieważ w projekcie nie ma jeszcze rozbudowanego frontendu, naturalnym i docelowym miejscem jest warstwa aplikacji (z otwartą furtką na klienta w przyszłości).
2. **`SimulationFacade` (problem plecakowy / optymalizacja):**
   - Tu pojawia się pokusa bazy danych: dane o wolnych ludziach na ławce, zasobach i projektach leżą w bazie (w modułach `Allocation`, `Resources`, `Planning`).
   - **Kluczowe pytanie o najczęstszy przypadek użycia (*use-case*):** Co najczęściej symuluje biznes? Nie symuluje całej firmy naraz! Najczęściej sprawdza opłacalność **jednego transferu pracownika z projektu do projektu, zakupu jednej maszyny lub jednego szkolenia**. Zbiór danych wejściowych w pojedynczej symulacji jest więc niewielki!
   - **Argument matematyczno-algorytmiczny:** Sam wielowymiarowy algorytm plecakowy (NP-trudny) powyżej pewnego wektora danych (np. rzędu ~10 000 elementów) **i tak staje się niewydajny niezależnie od tego, czy napiszemy go w SQL-u, czy w aplikacji**. Przeniesienie go do bazy nie uratuje więc wydajności dla gigantycznych zbiorów!
   - **Argument z driverów (Ekspresyjność + Polityki + Testowalność):** W `Simulation` kluczowa jest możliwość łatwego dostrajania algorytmu za pomocą wymiennych polityk optymalizacyjnych (minimalizacja strat finansowych vs minimalizacja strat wizerunkowych przekazywana jako funkcja / `Comparator`) oraz łatwe pisanie testów jednostkowych. W warstwie aplikacji uzyskujemy to bez wysiłku.

### Tabela porównawcza 3 lokalizacji wykonania transformaty

| Kryterium / Driver | 📱 Strona Klienta (Frontend) | ⚙️ Warstwa Aplikacji (Backend) | 🗄️ Baza Danych (np. SQL) |
| :--- | :--- | :--- | :--- |
| **Główne źródło danych** | Dane wprowadzane na żywo przez użytkownika w UI | Małe/średnie porcje danych z UI lub pobrane z kilku modułów | Ogromny wolumen danych (99% leży na dysku w tabelach) |
| **Koszt sieci i serwera** | **Najniższy** (oblicza CPU klienta, możliwy tryb *Occasionally Connected*) | Średni (wymaga requestu HTTP i pobrania danych do RAM-u) | **Niski transfer sieciowy** (zwraca tylko zagregowany wynik) |
| **Prywatność algorytmu** | ❌ **Brak** (kod dostępny na urządzeniu klienta) | ✅ **Pełna** (kod chroniony na serwerze) | ✅ **Pełna** (kod na serwerze bazy) |
| **Rozszerzalność i zmienność** | ⚠️ Trudniejsza propagacja zmian do wszystkich klientów | ✅ **Najwyższa** (wzorce strategii, kompozycja funkcji, szybki deploy) | ❌ Niska ekspresyjność przy złożonych regułach i politykach |
| **Testowalność (`Output-based`)** | ✅ Dobra (testy jednostkowe JS/TS) | ✅ **Wzorcowa** (błyskawiczne testy w pamięci bez infrastruktury) | ❌ Trudniejsza (wymaga stawiania silnika bazy i fixtures danych) |
| **Typowe zastosowanie** | Walidacje formularzy, lokalne kalkulatory, mały graf etapów offline | Algorytmy domenowe, `StageParallelization`, `SimulationFacade` | Raporty analityczne, grupowanie, agregacje dużych zbiorów |

---

## 3. Krok 2: Wybór paradygmatu w warstwie aplikacji (Obiektowy vs Proceduralny vs Funkcyjny)

Gdy wiemy już, że transformatę implementujemy w warstwie aplikacji, otwiera się drugi poziom stożka możliwości: **wybór paradygmatu (lub stylu kodowania)**. W aplikacjach biznesowych poruszamy się zazwyczaj wśród trzech paradygmatów:

```mermaid
flowchart TD
    App["⚙️ Transformata w Warstwie Aplikacji"]

    App --> OOP["🧱 Paradygmat Obiektowy (OOP)<br/>(Obiekty zarządzające własnym mutowalnym stanem)"]
    App --> PROC["📋 Paradygmat Proceduralny<br/>(Sekwencja kroków: Krok 1 -> Krok 2 -> Krok 3)"]
    App --> FP["λ Paradygmat / Styl Funkcyjny<br/>(Niemutowalność, czyste funkcje, ADT, kompozycja)"]

    OOP --> OOP_Verdict["❌ NIE PASUJE w pełnej formie<br/>W transformacie nie ma trwałego stanu,<br/>który obiekty miałyby chronić i mutować.<br/>(Używamy tylko niemutowalnych Value Objects!)"]
    PROC --> PROC_Verdict["✅ NATURALNY KANDYDAT<br/>Transformaty to z natury logiczne procedury.<br/>Jasny, sekwencyjny przepływ danych."]
    FP --> FP_Verdict["✅ IDEALNE UZUPEŁNIENIE (Styl Funkcyjny)<br/>Niemutowalne struktury + funkcje bez efektów<br/>ubocznych gwarantują bezpieczeństwo wątkowe."]

    style OOP_Verdict fill:#f8d7da,stroke:#dc3545,color:#000
    style PROC_Verdict fill:#d4edda,stroke:#28a745,color:#000
    style FP_Verdict fill:#d1ecf1,stroke:#17a2b8,color:#000
```

### 1. Dlaczego klasyczny paradygmat obiektowy (OOP) nie pasuje do transformat?
Klasyczne programowanie obiektowe (agregaty, encje zmieniające swoje pola w czasie) zostało stworzone do **zarządzania stanem i ochrony niezmienników podczas mutacji**. W transformacie nie zmieniamy żadnego stanu! Szukanie na siłę mutowalnych obiektów (jak antywzorzec `StageManager` z `M08L01`) prowadzi do sztucznego *Temporal Couplingu* i ukrytych błędów. Z paradygmatu obiektowego bierzemy do transformat jedynie **niemutowalne Value Objects** oraz bezstanowe **Domain Services**.

### 2. Dlaczego paradygmat proceduralny pasuje idealnie?
Transformaty z samej swojej natury są **logicznymi procedurami obliczeniowymi**: weź dane wejściowe $\rightarrow$ wykonaj krok 1 $\rightarrow$ przekaż wynik do kroku 2 $\rightarrow$ wykonaj krok 3 $\rightarrow$ zwróć wynik.
Kod proceduralny zapewnia **jasną i sekwencyjną strukturę wykonania**, która maksymalnie ułatwia czytającemu śledzenie przepływu danych i kolejności operacji.

### 3. Paradygmat funkcyjny i Algebraiczne Typy Danych (*Algebraic Data Types* / ADT)
Często słyszy się, że programowanie funkcyjne jest stworzone do transformacji danych. I jest to prawda z dwóch powodów:
1. **Niemutowalność i czyste funkcje (*pure / side-effect free functions*)** — ułatwiają rozumienie kodu, testowanie *input-output* oraz bezpieczne zrównoleglanie obliczeń na wielu rdzeniach.
2. **Algebraiczne Typy Danych (*Algebraic Data Types* / ADT — Slajd 42 z F# oraz Slajd 7 z Kotlina):**

```fsharp
// Slajd 42: Algebraiczny Typ Danych (Discriminated Union) w F#
type Resource =
    | Employee of name: string * position: string * hourlyRate: double
    | Equipment of name: string * dailyRate: double
    | Software of name: string * licenseCost: double * licenseDurationMonths: int
```

- **Potężna zaleta ADT:** Kompilator wymusza tzw. *exhaustive pattern matching* (wyczerpujące dopasowanie wzorca). Jeśli w całym systemie obliczamy koszt zasobu i za pół roku dodamy czwarty wariant `| CloudInfrastructure of ...`, to **kod nawet się nie skompiluje** w żadnym miejscu, w którym zapomnieliśmy obsłużyć nowy przypadek! W systemach o **krytycznych obliczeniach** (finanse, medycyna, wyceny ryzyka) jest to ogromny atut przemawiający za językiem funkcyjnym (lub językiem wspierającym *sealed classes / union types*).
- **Druga strona medalu (czynnik ludzki / organizacyjny):** Na rynku jest znacznie mniejsza grupa programistów i programistek, którzy swobodnie operują czystym paradygmatem funkcyjnym (monadami, funktorami, kompozycją punktową w Haskellu czy F#). Większość zespołów czuje się znacznie pewniej w kodzie obiektowym i proceduralnym.

---

## 4. Deep-Dive w kodzie `SmartSchedule`: Styl funkcyjny i procedura w języku obiektowym (`graph-functional-workflow` vs `main`)

Czy brak języka czysto funkcyjnego (jak Haskell czy F#) oznacza, że musimy zrezygnować z niemutowalności i funkcji bez efektów ubocznych? **Absolutnie nie!** Jakub Pilimon formułuje na slajdach 44 i 45 dwie fundamentalne zasady pragmatycznego architekta:

> **Zasada 1 (Slajd 44):** *„Nie potrzebuję paradygmatu funkcyjnego, żeby implementować kod w stylu funkcyjnym.”*
>
> **Zasada 2 (Slajd 45):** *„Nie potrzebuję paradygmatu proceduralnego, żeby w języku stricte obiektowym napisać procedurę.”*

Zobaczmy, jak obie te zasady wyglądają na żywo w naszym repozytorium Pythona (`/home/user/Pulpit/My/DDD/python`) oraz na slajdach z Javy!

### Porównanie 1: Jawna procedura (`main`) vs Funkcyjny Pipeline (`graph-functional-workflow`)

W repozytorium znajduje się dedykowany tag **`graph-functional-workflow`** (wspomniany na slajdzie 22), który pokazuje tę samą transformatę `StageParallelization` zapisaną jako czysta kompozycja funkcji.

#### Wariant A: Czytelna procedura w języku obiektowym (branch `main`)
Plik: [`smartschedule/planning/parallelization/stage_parallelization.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/stage_parallelization.py#L18-L23) (odpowiednik slajdów 20–21 i 40):

```python
class StageParallelization:
    def of(self, stages: set[Stage]) -> ParallelStagesList:
        # procedure:
        # step 1: translate stages to a graph with dependencies
        # step 2: run topological sort
        # step 3: translate the sorted nodes to stages
        nodes = StagesToNodes().calculate(list(stages))
        sorted_nodes = GraphTopologicalSort[Stage]().sort(nodes)
        return SortedNodesToParallelizedStages().calculate(sorted_nodes)
```

#### Wariant B: Kompozycja funkcji / Pipeline (tag `graph-functional-workflow`)
Na tagu `graph-functional-workflow` klasy `StagesToNodes`, `GraphTopologicalSort` oraz `SortedNodesToParallelizedStages` zostały zamienione na czyste funkcje (`stages_to_nodes`, `graph_topological_sort`, `sorted_nodes_to_parallelized_stages`), a `StageParallelization.of()` składa je w potok za pomocą `returns.pipeline.flow`:

```python
# git show graph-functional-workflow:smartschedule/planning/parallelization/stage_parallelization.py
from returns.pipeline import flow

from smartschedule.planning.parallelization.parallel_stages_list import ParallelStagesList
from smartschedule.planning.parallelization.sorted_nodes_to_parallelized_stages import (
    sorted_nodes_to_parallelized_stages,
)
from smartschedule.planning.parallelization.stage import Stage
from smartschedule.planning.parallelization.stages_to_nodes import stages_to_nodes
from smartschedule.sorter.graph_topological_sort import graph_topological_sort


class StageParallelization:

    def of(self, stages: set[Stage]) -> ParallelStagesList:
        return flow(
            stages,
            list,
            stages_to_nodes,
            graph_topological_sort,
            sorted_nodes_to_parallelized_stages,
        )
```

W Javie (Slajdy 22 i 41) ten sam funkcyjny pipeline wykorzystuje interfejs `java.util.function.Function` oraz metodę `.andThen()`:

```java
// Slajd 22 / 41: Funkcyjny workflow w Javie
static Function<List<Stage>, Nodes<Stage>> CREATE_NODES =
    stages -> new StagesToNodes().apply(stages);

static Function<Nodes<Stage>, SortedNodes<Stage>> GRAPH_SORT =
    nodes -> new GraphTopologicalSort<Stage>().apply(nodes);

static Function<SortedNodes<Stage>, ParallelStagesList> PARALLELIZE =
    sortedNodes -> new SortedNodesToParallelizedStages().apply(sortedNodes);

private static final Function<List<Stage>, ParallelStagesList>
    WORKFLOW = CREATE_NODES.andThen(GRAPH_SORT).andThen(PARALLELIZE);

public ParallelStagesList of(Set<Stage> stages) {
    return WORKFLOW.apply(new ArrayList<>(stages));
}
```

> **Wniosek Domain Drivers:** Zarówno 3-linijkowa procedura z zmiennymi pośrednimi `nodes` i `sorted_nodes`, jak i pipeline `flow(...)` / `CREATE_NODES.andThen(...)` są pod spodem **złożeniem czystych funkcji operujących na niemutowalnych strukturach danych** ($h(g(f(x)))$). W prostych przypadkach zwykły zapis proceduralny z kilkoma *Value Objectami* jest w zupełności wystarczający — sięganie po ciężką maszynerię funkcyjną na siłę byłoby, cytując dialog z lekcji, *„nakładaniem gaci przez głowę”*.

---

### Porównanie 2: Niemutowalność i pragmatyczne podejście do *Side-Effect Free Functions* (Slajdy 43 i 46)

Spójrzmy na nasz klasowy *Value Object* [`Stage`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/stage.py#L9-L25) w Pythonie (odpowiednik rekordu `Stage` ze slajdu 43):

```python
@dataclass(frozen=True)  # immutable by default
class Stage:
    name: str
    dependencies: frozenset[Stage] = field(default_factory=frozenset)
    resources: frozenset[ResourceName] = field(default_factory=frozenset)
    duration: timedelta = field(default_factory=timedelta)

    # side-effect free: zwraca NOWY obiekt Stage zamiast mutować self.dependencies!
    def depends_on(self, stage: Stage) -> Stage:
        new_dependencies = self.dependencies.union({stage})
        return Stage(self.name, new_dependencies, self.resources, self.duration)
```

A co się stanie, jeśli na potrzeby audytowalności lub diagnostyki dodamy w środku metody `depends_on` wpis do logów (Slajd 46)?

```java
// Slajd 46: Pragmatyczne podejście do "side-effect free"
record Stage(String stageName, Set<Stage> dependencies, Set<ResourceId> resources, Duration duration) {

    // Nadal traktujemy jako side-effect free z perspektywy domeny!
    Stage dependsOn(Stage stage) {
        log.info("do something"); // <-- techniczny efekt uboczny (I/O)
        Set<Stage> newDependencies = new HashSet<>(dependencies);
        newDependencies.add(stage);
        return new Stage(stageName, newDependencies, resources, duration);
    }
}
```

- **Odróżnienie puryzmu akademickiego od pragmatyzmu inżynierskiego:** Z czysto akademickiego punktu widzenia `log.info(...)` jest efektem ubocznym (wykonuje operację I/O na standardowe wyjście lub do pliku).
- Jednak w architekturze aplikacji biznesowych **nie chodzi o akademicki puryzm, lecz o brak niespodziewanych BIZNESOWYCH zmian stanu**! Dopisanie linijki logu na potrzeby audytowalności w żaden sposób nie zmniejsza przejrzystości, powtarzalności wyniku ani bezpieczeństwa wielowątkowego wywołania naszej transformaty.

---

## 5. Krok 3: „Model danych czy model domeny — co modelujemy najpierw?” (Slajdy 47–51)

Podczas implementacji często pojawia się klasyczne pytanie: **„Od czego zaczynamy: od modelu danych (tabel w bazie) czy od modelu domeny (obiektów i funkcji w aplikacji)?”**

Zdefiniujmy najpierw oba pojęcia:
- **Model danych (*Data Model*):** sposób, w jaki dane są ustrukturyzowane, powiązane i przechowywane w bazie danych (tabele, kolumny, dokumenty JSON, klucze).
- **Model domeny (*Domain Model*):** abstrakcyjna reprezentacja aspektów rzeczywistości biznesowej wyrażona za pomocą reguł, funkcji, klas i typów.

Jakub Pilimon pokazuje, że odpowiedź zależy fundamentalnie od **klasy problemu z Modułu 07**:

```mermaid
flowchart LR
    subgraph Stateful["🔥 Problemy Stanowe (Rywalizacja o zasoby / RC)"]
        S_Why["Wiele współbieżnych wątków dotyka wspólnego stanu,<br/>przeszkadza sobie i sprawdza konfliktujące się reguły,<br/>a wynik musi zostać trwale zapisany."]
        S_Both["Musimy zamodelować OBA światy:<br/>1️⃣ Model Domeny (obiekty/funkcje i reguły)<br/>2️⃣ Model Danych / Stanu (tabele/dokumenty i blokady)<br/>👉 Pytanie 'Co najpierw?' jest tu w pełni zasadne!"]
        S_Why --> S_Both
    end

    subgraph Transform["🧮 Transformaty (Bezstanowe Obliczenia)"]
        T_Why["Brak współdzielonego stanu modyfikowanego przez aplikację,<br/>który trzeba by potem utrwalać i chronić przed wyścigami."]
        T_Either["Pytanie 'Co najpierw?' NIE MA SENSU!<br/>Właściwe pytanie brzmi:<br/>👉 'KTÓRE Z NICH W OGÓLE ROBIMY JAKO JEDYNE?'<br/>• Albo TYLKO Model Danych (i transformata w bazie)<br/>• Albo TYLKO Obiekty/Funkcje w pamięci (bez tabel w bazie!)"]
        T_Why --> T_Either
    end

    style Stateful fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
    style Transform fill:#d4edda,stroke:#28a745,stroke-width:2px,color:#000
```

### Dlaczego przy transformatach robimy tylko jedno z nich?
Spójrzmy na `StageParallelization`, `GraphTopologicalSort` czy `OptimizationFacade` w `SmartSchedule`:
- Klasy takie jak `Node[T]`, `Nodes[T]`, `SortedNodes[T]`, `Item`, `TotalCapacity` czy `SimulatedProject` **nie mają żadnej tabeli w bazie danych**! Powstają w pamięci RAM na ułamek sekundy na czas obliczenia i znikają po zwróceniu wyniku. Tu istnieje **wyłącznie model w pamięci aplikacji**.
- Z kolei gdybyśmy zdecydowali się wykonywać raport analityczny lub sortowanie w bazie danych za pomocą zapytania SQL, tworzylibyśmy **wyłącznie model danych i skrypt zapytania**, bez budowania bogatego grafu obiektów domenowych w pamięci aplikacji.

---

## 6. Krok 4: Przedefiniowanie pojęcia `Domain Model` vs `Transaction Script` (Slajdy 52–57)

Ostatni dylemat poruszony w lekcji dotyczy nazewnictwa, które od lat wywołuje niepotrzebne poczucie winy u programistów czytających literaturę DDD i książki Martina Fowlera (*Patterns of Enterprise Application Architecture*):

> *„Czy to jest OK po prostu odpalić skrypt bazodanowy z warstwy aplikacji (`Transaction Script`), skoro wszędzie mówi się, że w DDD trzeba robić `Domain Model`?”*

```java
// Slajd 53 / 56: Transaction Script odpalający zapytanie SQL
class Parallelization {
    public void executeSql(...) {
        String sql = "YOUR_SQL_QUERY_HERE";
        db.execute(sql);
    }
}
```

### Szeroka definicja *Domain Modelu* według Domain Drivers
W wielu źródłach literaturowych termin **`Domain Model`** jest zawężany do jednego konkretnego wzorca implementacyjnego: sieci powiązanych ze sobą obiektów i interakcji między nimi.

Autorzy kursu proponują znacznie zdrowszą i bardziej precyzyjną taksonomię:

```mermaid
flowchart TD
    DM["🌍 MODEL DOMENOWY (Domain Model)<br/>(Szeroka definicja Domain Drivers:<br/>KAŻDE rozwiązanie modelujące Twoją dziedzinę,<br/>które jest właściwie dopasowane do klasy problemu)"]

    DM --> TS["📜 Skrypt / Model bazodanowy<br/>(np. Transaction Script / zapytanie SQL)<br/>Gdy transformata działa blisko ogromnego<br/>zbioru danych w bazie"]
    DM --> FP_PROC["⚙️ Procedura / Funkcje + Value Objects<br/>(np. StageParallelization, SimulationFacade)<br/>Gdy bezstanowa transformata działa<br/>w pamięci aplikacji (brak tabel w bazie)"]
    DM --> RDM["🏰 Bogaty Model Domenowy (Rich Domain Model)<br/>(To, co literatura często zawęża do nazwy 'Domain Model')<br/>Graf obiektów/agregatów chroniących niezmienniki<br/>w problemach stanowych (Rywalizacja o zasoby)"]

    style DM fill:#e8f4f8,stroke:#0066cc,stroke-width:2px,color:#000
    style TS fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
    style FP_PROC fill:#d4edda,stroke:#28a745,stroke-width:2px,color:#000
    style RDM fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px,color:#000
```

1. **Każde dobrze dopasowane rozwiązanie jest modelem Twojej dziedziny (*Domain Modelem*):**
   - Jeśli problemem jest transformata na ogromnym wolumenie danych w bazie, to dobrze napisane zapytanie SQL odpalane przez `Transaction Script` **JEST właściwym modelem domenowym** dla tego problemu!
   - Jeśli problemem jest bezstanowa transformata w pamięci aplikacji, to procedura złożona z funkcji i niemutowalnych *Value Objectów* (`record Stage`) bez żadnego odpowiednika w bazie **JEST właściwym modelem domenowym** dla tego problemu!
2. **Skąd bierze się zamieszanie? Problem jest w nazewnictwie:**
   - Wzorzec obiektowy opisywany w literaturze pod nazwą *Domain Model* (siatka obiektów zarządzających stanem i regułami) jest tylko **jednym ze szczególnych przypadków** modelu domenowego — dlatego w dalszej części kursu (szczególnie w Module 09 przy problemach stanowych) autorzy nazywają go precyzyjnie **Bogatym Modelem Domenowym (*Rich Domain Model*)** (w opozycji do *Anemicznego Modelu Domenowego*).

---

## 7. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi)

1. **Na czym polega błąd w podejściu Mariana („fundamentalisty RAM-u i SQL-a”) oraz Brajana („ekstremisty funkcyjnego”) ze scenki otwierającej lekcję?**
   $\rightarrow$ **Odpowiedź:** Obaj zaczynają od swoich ulubionych narzędzi i cech technologicznych zamiast od lokalizacji danych i driverów architektonicznych. Marian próbuje wcisnąć każdy problem (nawet bezstanowy graf wprowadzany przez użytkownika oraz problem plecakowy) w zapytania SQL (`WITH RECURSIVE CTE`), ignorując testowalność i zmienność polityk. Brajan z kolei definiuje sukces przez pryzmat modnych **cech technicznych** systemu (Haskell, Kotlin, `sealed class Graph`, baza grafowa, *Pipe & Filter*), które luźno skojarzyły mu się ze słowem „bezstanowy”, zamiast przez pryzmat **celów biznesowych** (skalowalność, łatwość utrzymania i dostrajania algorytmu).

2. **Jaka jest nadrzędna zasada wyboru miejsca wykonania transformaty (Klient vs Aplikacja vs Baza danych) i jakie trzy czynniki mogą zdyskwalifikować wykonanie obliczenia po stronie klienta (Frontendu)?**
   $\rightarrow$ **Odpowiedź:** Nadrzędna zasada brzmi: **trzymaj obliczenia jak najbliżej źródła danych wejściowych**, o ile pozwalają na to drivery architektoniczne. Jeśli cały input pochodzi od użytkownika (jak mały graf etapów), wykonanie transformaty po stronie klienta odciąża serwer i sieć oraz umożliwia pracę offline (*occasionally connected*). Trzy czynniki, które mogą zdyskwalifikować stronę klienta, to: **1) ograniczona wydajność urządzenia klienta** przy ciężkich obliczeniach, **2) trudność propagacji zmian** (gdy algorytm często się zmienia, a klientów jest wielu) oraz **3) prywatność/sekretność algorytmu** (gdy algorytm stanowi chronione *know-how* firmy i nie może trafić na urządzenie użytkownika).

3. **Dlaczego w systemie `SmartSchedule` transformata symulacji (`SimulationFacade` oparta na algorytmie plecakowym) została umieszczona w warstwie aplikacji, mimo że dane o zasobach i projektach leżą w bazie danych?**
   $\rightarrow$ **Odpowiedź:** Zadecydowały o tym trzy argumenty wynikające z analizy domeny i driverów: **1) typowy przypadek użycia (*use-case*) operuje na małym zbiorze danych** (symulacja pojedynczego transferu pracownika między projektami lub zakupu jednej maszyny, a nie przeliczanie całej firmy), **2) ograniczenie samego algorytmu** — wielowymiarowy problem plecakowy powyżej ~10 tys. elementów i tak staje się niewydajny niezależnie od tego, czy uruchomimy go w bazie, czy w aplikacji (więc baza nie daje tu realnej przewagi wydajnościowej), **3) w warstwie aplikacji zyskujemy wysoką ekspresyjność, łatwość dostrajania polityk optymalizacyjnych (`Comparator` minimalizujący straty finansowe lub wizerunkowe) oraz bezproblemowe testy jednostkowe**.

4. **Jakie są zalety i wady użycia czystego paradygmatu funkcyjnego oraz Algebraicznych Typów Danych (ADT, np. `type Resource = Employee | Equipment | Software` w F# lub `sealed class Graph` w Kotlinie) przy implementacji transformat?**
   $\rightarrow$ **Odpowiedź:** Główną zaletą paradygmatu funkcyjnego jest domniemana niemutowalność i czyste funkcje (*pure functions*), co ułatwia testowanie i zrównoleglanie, natomiast **Algebraiczne Typy Danych (ADT)** gwarantują na poziomie kompilacji, że kod obsługuje wszystkie możliwe warianty typu (dodanie nowego wariantu i nieobsłużenie go kończy się błędem kompilacji, co jest bezcenne w obliczeniach krytycznych). Wadą (drugą stroną medalu) jest **czynnik ludzki i rynkowy**: znacznie mniejsza dostępność programistów swobodnie rozumiejących i operujących czystym paradygmatem funkcyjnym w porównaniu do programistów czujących się pewnie w kodzie obiektowym i proceduralnym.

5. **Jak brzmią dwie zasady łączące paradygmaty ze slajdów 44–45 i jak przekładają się one na implementację `StageParallelization` oraz metody `Stage.dependsOn`?**
   $\rightarrow$ **Odpowiedź:** Zasady te brzmią: **1) *„Nie potrzebuję paradygmatu funkcyjnego, żeby implementować kod w stylu funkcyjnym”*** oraz **2) *„Nie potrzebuję paradygmatu proceduralnego, żeby w języku stricte obiektowym napisać procedurę”***. W języku obiektowym (Java, C#, Python) możemy pisać przejrzyste, sekwencyjne procedury (`StageParallelization.of`) operujące na niemutowalnych *Value Objectach* (`@dataclass(frozen=True) class Stage`), których metody są wolne od biznesowych efektów ubocznych (`depends_on` zwraca nową instancję `Stage`). Jednocześnie pragmatyczne podejście do *side-effect free functions* dopuszcza techniczne efekty uboczne (np. `log.info(...)` dla audytowalności), ponieważ nie powodują one niespodziewanych biznesowych zmian stanu.

6. **Dlaczego pytanie *„Co modelujemy najpierw: model danych czy model domeny?”* jest zasadne w problemach stanowych, a w transformatach zmienia swoją postać?**
   $\rightarrow$ **Odpowiedź:** W problemach stanowych (*Rywalizacja o zasoby*) wiele współbieżnych wątków modyfikuje wspólny stan i sprawdza konfliktujące się reguły, a wynik musi zostać utrwalony — musimy tam więc zaprojektować **zarówno** model domeny (obiekty, funkcje, reguły), **jak i** model danych/stanu (tabele, dokumenty, blokady). W bezstanowych transformatach nie zmieniamy żadnego stanu aplikacji wymagającego utrwalenia, dlatego pytanie nie brzmi *„co robimy pierwsze?”*, lecz **„które z nich w ogóle robimy jako jedyne?”**: albo tworzymy **tylko model danych** i wykonujemy transformatę skryptem/zapytaniem w bazie, albo tworzymy **tylko obiekty/funkcje w pamięci aplikacji**, które nie mają żadnego odpowiednika w tabelach bazy danych.

7. **Jak autorzy kursu definiują pojęcie `Domain Model` w kontekście wzorca `Transaction Script` i dlaczego wprowadzają termin `Bogaty Model Domenowy` (*Rich Domain Model*)?**
   $\rightarrow$ **Odpowiedź:** Według Domain Drivers **modelem domenowym (*Domain Modelem*) jest każde rozwiązanie modelujące dziedzinę biznesową, które jest właściwie dopasowane do klasy problemu** — przy transformatach może to być zarówno skrypt bazodanowy (`Transaction Script` odpalający SQL na dużym zbiorze danych), jak i bezstanowa procedura z niemutowalnymi *Value Objectami* w pamięci aplikacji. Ponieważ tradycyjna literatura często zawęża termin *Domain Model* wyłącznie do sieci współpracujących obiektów zarządzających stanem, autorzy nazywają ten szczególny, obiektowy przypadek **Bogatym Modelem Domenowym (*Rich Domain Model*)**, uwalniając programistów od fałszywego dogmatu, że każde rozwiązanie w systemie musi być grafem obiektów.
