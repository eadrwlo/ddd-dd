# M08L04 – Model wielkiej skali przy transformatach + podsumowanie

- **Moduł:** 08 – Transformaty (Obliczenia) (`M08L04`)
- **Prezentacja:** [`DD_M08L04_prezentacja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2008%20-%20Transformaty%20(Obliczenia)/DD_M08L04_prezentacja.pdf)
- **Transkrypcja:** [`DD_M08L04_transkrypcja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2008%20-%20Transformaty%20(Obliczenia)/DD_M08L04_transkrypcja.pdf) / [`DD_M08_transkrypcje.md`](file:///home/user/Pulpit/My/DDD/Moduł%2008%20-%20Transformaty%20(Obliczenia)/DD_M08_transkrypcje.md)
- **Mapa szkolenia:** [`DD_DomainDrivers_mapa.png`](file:///home/user/Pulpit/My/DDD/DD_DomainDrivers_mapa.png)
- **Powiązany kod (`SmartSchedule`):** [`simulation_facade.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/simulation/simulation_facade.py), [`simulated_project.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/simulation/simulated_project.py), [`optimization_facade.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/optimization/optimization_facade.py), [`stage_parallelization.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/stage_parallelization.py)

> **Główna myśl lekcji:** W transformatach o złożonej i często zmieniającej się logice biznesowej naturalnie wyłania się **trójwarstwowy Model Wielkiej Skali** (`Decision Support / When?` $\rightarrow$ `Policy / How?` $\rightarrow$ `Operations / What?`). Zamiast mieszać zmienne reguły analityka z algorytmem optymalizacyjnym w jednej rozbudowanej funkcji, rozdzielamy problem na **dwie niezależne transformaty spięte stabilnym kontraktem polityki** (*funkcja wyliczająca funkcję przekazywaną do funkcji*). Pozwala to tanio utrzymywać i rozwijać system bez ryzyka uszkodzenia rdzenia algorytmicznego (np. problemu plecakowego) oraz testować każdą warstwę osobno w strategii `Output-based`. Lekcja zamyka cały Moduł 08 syntetyczną kartą referencyjną klasy problemów **Transformaty** — od metafory *osobistego kalkulatora*, przez metryki algorytmiczne i klocki DDD (*Value Objects*, *Polityki*, *Domain Services*), aż po paradygmat proceduralny i styl funkcyjny.

---

## 1. Rozmowa z szefem o tanim utrzymaniu systemu i narodziny warstwy `Decision Support` (`When?`)

### Punkt wyjścia przed spotkaniem (Slajdy 2–3 i 8)
Na starcie lekcji oba kluczowe modele obliczeniowe w `SmartSchedule` działają w pamięci operacyjnej i są w pełni gotowe:
1. **Równoległe układanie etapów ([`StageParallelization`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/stage_parallelization.py)):** czysta 3-krokowa procedura przekształcająca zbiór `Stage` w `Nodes`, sortująca graf topologicznie (`GraphTopologicalSort`) i składająca wynik w `ParallelStagesList`.
2. **Symulacja i optymalizacja wyboru projektów ([`SimulationFacade`](file:///home/user/Pulpit/My/DDD/python/smartschedule/simulation/simulation_facade.py) + [`OptimizationFacade`](file:///home/user/Pulpit/My/DDD/python/smartschedule/optimization/optimization_facade.py)):** tutaj już wcześniej pojawiły się **dwie warstwy** (slajd 3):
   - **`What?` (operacja optymalizacji):** ogólny algorytm plecakowy dopasowujący zasoby do projektów (`whatIsTheOptimalSetup`),
   - **`How?` (polityki dostrajające):** wymienne komparatory/kryteria określające, jak wartościujemy projekty, np. `valueBasedPolicy` (zysk finansowy) vs `imageBasedPolicy` (punkty wizerunkowe).

> **Dlaczego w `StageParallelization` nie wprowadzamy Modelu Wielkiej Skali?**
> Zanim bohaterowie zadzwonią do szefa, wyraźnie zaznaczają: potencjał na warstwę wyboru polityk widać w **symulacji**, natomiast **w harmonogramowaniu (`StageParallelization`) na tym etapie takiej potrzeby nie ma** (slajd 8). Wszystkie dotychczasowe reguły harmonogramu sprowadzają się w `StagesToNodes` do skierowanych krawędzi grafu i jednego sposobu układania fal równoległych — nie ma tam zmienności biznesowej uzasadniającej wymienne strategie czy automatyczny dobór polityk. W Domain Drivers warstwy strukturalne wprowadzamy wyłącznie tam, gdzie istnieje realna oś zmienności biznesowej, a nie „dla symetrii architektury”.

### Przerywnik: „Wizyta szefa” $\rightarrow$ „Kilkanaście cygar później” (Slajdy 4–7)
Szef dzwoni w sprawie wdrożenia zespołu utrzymaniowego dla nowego systemu i stawia sprawę jasno:
> *„Chcieliście pogadać o wdrożeniu zespołu, który będzie utrzymywał ten mój nowy, drogi system, tak? Świetnie. **Dla mnie najistotniejsze jest, aby było po prostu tanio.**”*

W prezentacji (slajdy 4–7) pojawia się w tym miejscu humorystyczna klamra nawiązująca do `M08L02`: gdyby system zbudował **Marian** (z jego gigantycznym zapytaniem `WITH RECURSIVE CTE AS ...` w SQL-u ze slajdu 5) albo **Brajan** (z jego akademickim `sealed class Graph` w niszowym paradygmacie ze slajdu 6), to rozmowa o „tanim zespole utrzymaniowym” skończyłaby się **„kilkanaście cygar później”** (slajd 7) ciężkim bólem głowy właściciela firmy.

### Jedno pytanie, które obniża koszt utrzymania systemu
Zanim jednak Domain Drivers przejdą do rozmowy o zespole utrzymaniowym, zadają szefowi **jedno precyzyjne pytanie o granicę automatyzacji decyzji**, aby jeszcze bardziej ograniczyć konieczność angażowania programistów przy zmianach wymagań:

| Pytanie Domain Drivers | Odpowiedź szefa (biznesu) | Wniosek architektoniczny |
| :--- | :--- | :--- |
| *„Czy zawsze jest tak, że pytający o optymalny rozkład zasobów sam decyduje o tym, czy optymalizujemy koszty, wizerunek, czy cokolwiek innego? Czy to **sam system czasem ma mu odpowiedzieć, co optymalizujemy**?”* | *„Prawie zawsze optymalizujemy kasę. Ale dla niektórych grup projektowych — np. **przetargowych o specjalnym typie** — nie ma sensu porównywać kasy, tam liczą się tylko **punkty wizerunkowe**, bo to tanie projekty.”* | Wybór pomiędzy `valueBasedPolicy` a `imageBasedPolicy` nie musi być ręczną decyzją użytkownika — wynika z charakterystyki badanej grupy projektów! |
| *„A co, jak ktoś porównuje projekt przetargowy (wizerunek) **w grupie mieszanej** z projektami komercyjnymi (finanse)?”* | *„Musicie pogadać z analitykiem — ma swoje formuły biorące oba czynniki pod uwagę. Generalnie **im więcej jest projektów, gdzie kasa jest istotna, tym bardziej czynnik finansowy przeważa nad wizerunkiem**.”* | Istnieje niestabilna, rozwijana przez analityka logika **wsparcia decyzyjnego (`Decision Support` / `When?`)**, która na podstawie składu grupy projektów wylicza odpowiednią funkcję ważącą (politykę) dla algorytmu optymalizacji! |

Efekt tej rozmowy na slajdzie 9 to dosłownie **jedna linijka kodu** spajająca nowy komponent z dotychczasowym modelem:

```java
// Slajd 9: Narodziny warstwy Decision Support (When?) w SimulationFacade
class SimulationFacade {
    Result whatIsTheOptimalSetup(
            List<SimulatedProject> projectsSimulations,
            SimulatedCapabilities totalCapability) {
        Comparator<SimulatedProject> policy = decisionSupport.choosePolicy(projectsSimulations);
        return optimizationFacade.calculate(
            toItems(projectsSimulations),
            toCapacity(totalCapability),
            policy
        );
    }
}
```

---

## 2. Trójpodział logiki w transformatach (`Decision Support` $\rightarrow$ `Policy` $\rightarrow$ `Operations`)

### Od jednej dużej transformaty do dwóch mniejszych spiętych polityką (Slajdy 10–14)
Wprowadzenie `decisionSupport.choosePolicy(...)` krystalizuje w module symulacji klasyczny **trójpodział logiki** (poznany koncepcyjnie w `M07L07`):

```mermaid
flowchart TD
    SF["SimulationFacade<br/>(punkt wejścia symulacji)"]

    subgraph L1["1️⃣ Decision Support — When? (Zmienna logika analityka)"]
        DS["decisionSupport.choosePolicy(projectsSimulations)<br/>• Analizuje skład grupy projektów (komercyjne vs przetargowe)<br/>• Wylicza wagi i zwraca gotową funkcję porównującą / wyceniającą"]
    end

    subgraph L2["2️⃣ Policy — How? (Stabilny kontrakt dostrajania)"]
        POL["Comparator&lt;SimulatedProject&gt; / sort_key_getter / value_getter<br/>• valueBasedPolicy (zysk finansowy)<br/>• imageBasedPolicy (punkty wizerunkowe)<br/>• ważona formuła mieszana analityka"]
    end

    subgraph L3["3️⃣ Operations — What? (Stabilny rdzeń algorytmiczny)"]
        OP["OptimizationFacade.calculate(items, totalCapacity, policy)<br/>• Generyczny wielowymiarowy algorytm plecakowy<br/>• Całkowicie ślepy na finanse, przetargi i punkty wizerunkowe"]
    end

    SF --> L1
    L1 -- "produkuje politykę<br/>(funkcja zwracająca funkcję)" --> L2
    L2 -- "parametryzuje algorytm<br/>(domknięcie / strategia)" --> L3

    style SF fill:#e8f4f8,stroke:#0066cc,stroke-width:2px,color:#000
    style L1 fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
    style L2 fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px,color:#000
    style L3 fill:#d4edda,stroke:#28a745,stroke-width:2px,color:#000
```

Jak podsumowują to autorzy w rozmowie:
- Jest to **„obliczenie przekazywane do obliczenia”** — **funkcja wyliczająca funkcję, którą przekazujesz do kolejnej funkcji**.
- Zamiast jednej wielkiej, trudnej w utrzymaniu transformaty mamy **dwie mniejsze transformaty** (`Decision Support` oraz `Operations`), które integrują się ze sobą za pomocą **stabilnego interfejsu polityk (`Policy`)**.

### Kontrast ze slajdu 13: Co by się stało bez trójpodziału?
Spójrzmy na antywzorzec pokazany na slajdzie 13 — próbę zaimplementowania wymagań analityka bezpośrednio wewnątrz funkcji optymalizującej (`OptimizationFacade`):

````carousel
```java
// ❌ ANTYWZORZEC ZE SLAJDU 13:
// Wybór domknięcia i sam algorytm plecakowy leżą obok siebie w jednej metodzie!

List<CapacityDimension> allCapacities = totalCapacity.capacities();
Map<Item, Set<CapacityDimension>> itemToCapacitiesMap = new HashMap<>();

// if item has some field than apply this comparator
// otherwise ...
// otherwise ...
// otherwise ...
// otherwise ...
for (Item item : items.stream().sorted(comparator).toList()) {
    List<CapacityDimension> chosenCapacities =
        matchCapacities(item.totalWeight(), allCapacities);
    allCapacities.removeAll(chosenCapacities);
    // ... dalsza logika tablic DP problemu plecakowego ...
}
```
<!-- slide -->
```python
# ✅ SEPARACJA W KODZIE PYTHONA (SmartSchedule):
# 1. OptimizationFacade (Operations / What?) przyjmuje czystą funkcję sort_key_getter:
#    smartschedule/optimization/optimization_facade.py

class OptimizationFacade:
    def calculate(
        self,
        items: list[Item[T]],
        total_capacity: TotalCapacity,
        sort_key_getter: Callable[[Item[T]], Comparable] | None = None,
    ) -> Result[T]:
        sort_key_getter = sort_key_getter or (lambda x: -x.value)
        # ...
        for item in sorted(items, key=sort_key_getter):
            chosen_capacities = self._match_capacities(
                item.total_weight,
                all_capacities,
            )
            # ... czysta matematyka plecaka bez ani jednego biznesowego if-a!
```
````

Dlaczego sklejenie obu rzeczy ze slajdu 13 jest tak groźne, a trójpodział tak opłacalny?
1. **Ochrona algorytmu plecakowego przed zepsuciem:** Formuły analityka (`When?`) będą zmieniać się często. Gdyby leżały w środku metody `calculate`, każda edycja progu wagowego zmuszałaby programistę do modyfikowania pliku z algorytmem programowania dynamicznego, grożąc przypadkowym uszkodzeniem logiki optymalizacji.
2. **Automatyzacja pracy analityka tanim kosztem:** Nawet jeśli `Decision Support` zaczyna się od „dwóch prostych `if`-ów” lub krótkiego wzoru ważonego, zamknięcie go w osobnej klasie/funkcji pozwala rozwijać go niezależnie (a z czasem np. zasilić konfiguracją z bazy lub arkusza).
3. **Dwie niezależne warstwy testów (`Output-based`):**
   - Warstwa `Operations` (`OptimizationFacade`) ma własne testy weryfikujące wyłącznie matematyczną poprawność pakowania plecaka na generycznych obiektach `Item`.
   - Warstwa `Decision Support` ma własny, lekki zestaw testów sprawdzających wyłącznie to, czy dla danej kombinacji projektów przetargowych i komercyjnych system dobiera właściwą politykę/wagę — bez konieczności każdorazowego konstruowania pełnych zasobów i uruchamiania plecaka!

### Jak ten mechanizm wygląda w naszym kodzie Pythona (`SmartSchedule`)?
W repozytorium Pythona elastyczność warstwy `How?` i `What?` jest przygotowana w dwóch miejscach:
1. **[`OptimizationFacade.calculate`](file:///home/user/Pulpit/My/DDD/python/smartschedule/optimization/optimization_facade.py#L14-L42) (`Operations / What?`):** przyjmuje funkcję wyższego rzędu `sort_key_getter: Callable[[Item[T]], Comparable] | None = None`, która decyduje o priorytecie rozpatrywania elementów `Item[T]`.
2. **[`SimulatedProject`](file:///home/user/Pulpit/My/DDD/python/smartschedule/simulation/simulated_project.py#L9-L20) (niemutowalny *Value Object* projektu symulowanego):**
   ```python
   @dataclass(frozen=True)
   class SimulatedProject:
       project_id: ProjectId
       value_getter: Callable[[], Decimal]
       missing_demands: Demands

       @property
       def value(self) -> Decimal:
           return self.value_getter()
   ```
   Zauważ, że nawet sama wartość projektu w `SimulatedProject` nie jest zahardkodowanym polem `earnings`, lecz domknięciem `value_getter: Callable[[], Decimal]`, a [`SimulationFacade`](file:///home/user/Pulpit/My/DDD/python/smartschedule/simulation/simulation_facade.py#L45-L55) przekazuje do `OptimizationFacade` politykę `lambda x: -x.value` (gdzie bez najmniejszej zmiany w `OptimizationFacade` można wpiąć `decision_support.choose_policy(projects_simulations)`).

### Dlaczego w transformatach rzadko pojawia się czwarta warstwa Modelu Wielkiej Skali (`Capability`)?
W lekcji `M07L07` poznaliśmy pełny, **czterowarstwowy Model Wielkiej Skali Erica Evansa** (*Blue Book*, rozdz. 16–17):
1. **`Decision Support`** (*Wsparcie decyzyjne* — `When?`)
2. **`Policy`** (*Polityki / Strategie* — `How?`)
3. **`Operations`** (*Operacje procesowe* — `What?`)
4. **`Capability / Potential`** (*Potencjał* — nieanemiczne agregaty przechowujące stan i twarde niezmienniki, np. `Wallet`, `Client`, `ProjectAllocations`, których metody są wywoływane przez warstwę `Operations`).

> **Kluczowa obserwacja z `M08L04`:** W czystych **transformatach** niemal zawsze zatrzymujemy się na **trójpodziale (`Decision Support -> Policy -> Operations`)** i bardzo rzadko widać potrzebę czwartej warstwy (`Capability`). Dlaczego? Ponieważ w bezstanowych obliczeniach nie zarządzamy trwałymi jednostkami spójności (agregatami) mutującymi swój stan w czasie — danymi wejściowymi dla `Operations` są lekkie, niemutowalne *Value Objects* (`Item`, `TotalCapacity`, `SimulatedProject`). Czwarta warstwa dochodzi dopiero w **złożonych problemach stanowych** (*Rywalizacja o zasoby*), gdzie operacje muszą koordynować zmiany stanu na obiektach warstwy *Capability*.

---

## 3. Retrospektywa z Modułu 03 oraz uniwersalność trójpodziału: `Fee Calculator` i `cinema`

### Retrospektywa: Jak wyłuskać to, co stabilne, z gąszczu wymagań? (Slajd 15)
Największą trudnością projektową nie jest samo napisanie interfejsu `Policy`, lecz **dostrzeżenie w szumie wymagań, co jest stabilnym rdzeniem, a co zmienną polityką**. Przypomnijmy sobie drogę Domain Drivers z Modułu 03:
1. **Szukanie niezmiennej struktury problemu:** W każdym wariancie rozmów o symulacji zawsze występowała **pula zasobów** (choć różniły się sposoby jej zasilania: obecni pracownicy, nowy zakup, szkolenie), zawsze występowała **pula projektów** i zawsze następowało **optymalne dopasowanie zasobów do projektów** (choć zmieniało się kryterium tego, co znaczy „optymalnie”).
2. **Rozwiązanie najogólniejszego przypadku (`What?`):** Domain Drivers najpierw zamodelowali najogólniejszy, odporny na upływ czasu rdzeń — dopasowanie wielowymiarowej pojemności do wielowymiarowych wag (`OptimizationFacade`), dokładnie tak samo jak wcześniej sprowadzili harmonogram do ogólnego grafu (`GraphTopologicalSort`).
3. **Mapowanie zmienności na polityki (`How?` i `When?`):** Dopiero w kolejnym kroku sprawdzili, jak zmienne wymagania biznesowe mapują się na parametry i polityki tego ogólnego modelu.

---

### Zadanie warsztatowe: `Fee Calculator` — opłaty za wypłatę bankową (Slajdy 16–21)

Aby udowodnić, że trójpodział `When? -> How? -> What?` działa identycznie poza `SmartSchedule`, autorzy przedstawiają wymagania dla modułu naliczania prowizji od wypłat (**`Fee Calculator`**, slajd 17):

> **Wymagania biznesowe (Slajd 17):**
> System powinien naliczać różne prowizje od wypłaty:
> - prowizja jest **stała i wynosi 5 PLN** (niezależnie od kwoty wybranej), jeśli klient wypłaca korzystając z **nowej aplikacji mobilnej** (informacja o kanale trafia do `Fee Calculator Accounting` wraz z żądaniem wypłaty),
> - prowizję **obniżamy o 3 PLN** (o ile sumarycznie nie zejdziemy poniżej zera), jeśli klient podejmuje wypłatę **w godzinach od 12 do 16**,
> - marketing przewiduje, że prowizje będą **niższe o kilka PLN w niektóre dni — np. Sylwester**,
> - prowizja wynosi **0%**, jeśli klient dokonał już **20 wypłat w danym cyklu**.

Rozbijmy ten gąszcz wymagań na trzy warstwy zgodnie ze slajdami 18–21:

```mermaid
flowchart TD
    subgraph W["When? — Decision Support (BARDZO NIESTABILNE warunki biznesowe)"]
        W1["• Time (12–16)<br/>• Channel (np. nowa aplikacja mobilna)<br/>• Day (np. Sylwester, kampanie marketingowe)<br/>• Liczba wypłat w cyklu (&gt;= 20)"]
    end

    subgraph H["How? — Policy (STABILNE strategie naliczania opłat)"]
        H1["• Constant (stała opłata, np. 5 PLN)<br/>• %-based (procentowa, np. 0%)<br/>• Substracting (obniżka kwotowa o X PLN z podłogą 0)"]
    end

    subgraph OP["What? — Operations (STABILNY wynik obliczenia)"]
        O1["• Fee (konkretna kwota prowizji — liczba / Money)"]
    end

    W -- "wybiera i konfiguruje<br/>politykę lub ich złożenie" --> H
    H -- "wylicza końcową<br/>wartość opłaty" --> OP

    style W fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
    style H fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px,color:#000
    style OP fill:#d4edda,stroke:#28a745,stroke-width:2px,color:#000
```

| Warstwa | Co zawiera w `Fee Calculator`? | Podatność na zmiany |
| :--- | :--- | :--- |
| **`When?`** (*Decision Support*) | Warunki uruchomienia zniżki/reguły: **godzina wypłaty (`12–16`)**, **kanał (`aplikacja mobilna`)**, **dzień roku (`Sylwester`)**, **licznik wypłat w cyklu (`20`)** — a jutro dojdą urodziny klienta, status konta VIP czy promocja weekendowa. | **Wysoka (niestabilna)** — dział marketingu stale eksperymentuje z warunkami promocji. |
| **`How?`** (*Policy*) | Trzy czyste matematycznie strategie naliczania: **`Constant`** (stała kwota), **`%-based`** (procent od kwoty/prowizji, w tym `0%`), **`Substracting`** (odjęcie stałej kwoty z zabezpieczeniem `>= 0`). | **Niska (stabilna)** — matematycznych sposobów naliczenia opłaty lub rabatu jest zaledwie kilka i prawie się nie zmieniają. |
| **`What?`** (*Operations*) | **`Fee`** — wykonanie kalkulacji prowizji dla żądania wypłaty i zwrócenie końcowej liczby (`Money`). | **Bardzo niska (stabilna)** — na wyjściu zawsze potrzebujemy kwoty opłaty. |

---

### Przykład z domeny kinowej: `ddd-by-examples/cinema` (Slajd 22)

Drugi przykład przywołany na slajdzie 22 pochodzi z referencyjnego projektu [`ddd-by-examples/cinema`](https://github.com/ddd-by-examples/cinema) i dotyczy sprawdzania, **jakie miejsca w sali kinowej może kupić klient**:

- **`What?` (*Operations*):** wyznaczenie/walidacja dostępnych do zakupu miejsc na planie sali kinowej.
- **`How?` (*Policy* — stabilne strategie wyboru miejsc):**
  1. **Zakaz pojedynczych luk:** nie możesz zostawić pojedynczych pustych foteli pomiędzy kupowanymi miejscami (aby nie powstawały niesprzedawalne pojedyncze miejsca),
  2. **Nakaz odstępów (reżim sanitarny):** wręcz przeciwnie — **musisz** zostawić puste miejsca obok kupowanych foteli ze względu na restrykcje sanitarne,
  3. **Tylko kryterium zajętości:** jedyną regułą jest to, że nie możesz kupić miejsca, które jest już zajęte przez kogoś innego.
- **`When?` (*Decision Support* — kiedy stosujemy którą politykę?):**
  - aktualna **sytuacja epidemiologiczna** na świecie / obowiązujące obostrzenia,
  - **czas pozostały do seansu** — np. na **5 minut przed rozpoczęciem seansu**, w celu maksymalizacji zysków, kino wyłącza restrykcje o pojedynczych lukach i przełącza się na najprostszą politykę *„możesz kupić każde miejsce, które nie jest jeszcze zajęte”*.

---

## 4. Podsumowanie całego Modułu 08: Karta referencyjna klasy problemów „Transformaty” (Slajdy 23–25)

Na zakończenie Modułu 08 autorzy zbierają wszystkie właściwości bezstanowych obliczeń/transformat w kompletną ściągawkę architektoniczną:

| Wymiar klasyfikacji | Charakterystyka dla klasy problemów **Transformaty** | Praktyczne znaczenie w `SmartSchedule` |
| :--- | :--- | :--- |
| **🧮 Użyteczna metafora** | **Osobisty kalkulator / translator** | Każdy użytkownik/wątek ma swój „kalkulator” — naciśnięcie guzików na moim kalkulatorze **nie wpływa na stan kalkulatorów innych osób** (brak rywalizacji o współdzielony stan). |
| **📏 Użyteczne metryki** | **Metryki algorytmiczne:** złożoność **czasowa**, **pamięciowa** oraz **cyklomatyczna** | Badamy, jak algorytm skaluje się wraz z rozmiarem wejścia (np. $O(V+E)$ dla grafu etapów, granica ~10 tys. elementów dla plecaka w `OptimizationFacade`) i dbamy o niską złożoność cyklomatyczną przez wydzielanie polityk. |
| **🧭 Drivery architektoniczne** | • **Rozszerzalność**<br/>• **Skalowalność (poprzez zrównoleglenie)**<br/>• **Testowalność** | Brak mutowanego stanu pozwala bezpiecznie zrównoleglać obliczenia na wiele rdzeni/wątków bez blokad (`locks`), a trójpodział `When? -> How? -> What?` daje rozszerzalność zgodną z *Open/Closed Principle*. |
| **🧪 Strategia testowania** | **`Output-based` (`Input -> Output` / *Black-box*)** | Traktujemy transformatę jak czarną skrzynkę: podajemy wejście i weryfikujemy wyłącznie wynik (np. przez wzorzec `ScheduleAssert`), bez mockowania zwykłych kroków pośrednich. |
| **🧱 Użyteczne klocki DDD** | • **Value Objects**<br/>• **Polityki (*Policies*)**<br/>• **Domain Services** | Niemutowalne *Value Objects* (`Stage`, `TimeSlot`, `SimulatedProject`) wyrażają dziedzinę i przeciwdziedzinę, *Polityki* dostrajają algorytm, a bezstanowe *Domain Services* (`StageParallelization`) spajają wielokrokową procedurę. **Brak Agregatów!** |
| **⚙️ Paradygmat** | • **Proceduralny**<br/>• **Styl funkcyjny** (*side-effect free functions* + *niemutowalność*) | Jasna procedura kroków (`krok 1 -> krok 2 -> krok 3`) połączona z funkcjami bez efektów ubocznych i niemutowalnymi strukturami danych sprawdza się idealnie nawet w klasycznych językach obiektowych (Python, Java). |

---

## 5. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi)

1. **O co zapytali szefa Domain Drivers przed rozmową o kosztach utrzymania systemu i jaką ukrytą warstwę modelu ujawniła ta odpowiedź?**
   $\rightarrow$ **Odpowiedź:** Zapytali, czy to zawsze użytkownik pytający o optymalny rozkład zasobów wskazuje kryterium optymalizacji (zysk finansowy vs wizerunek), czy też **sam system ma czasem zdecydować, co należy optymalizować**. Okazało się, że dla tanich projektów przetargowych specjalnego typu liczą się wyłącznie punkty wizerunkowe, a dla grup mieszanych analityk stosuje wzory ważące oba czynniki (im więcej projektów komercyjnych, tym mocniej przeważa czynnik finansowy). Ujawniło to potrzebę warstwy **`Decision Support` (`When?`)**, czyli `decisionSupport.choosePolicy(projectsSimulations)`.

2. **Dlaczego w `SimulationFacade` wprowadzono Model Wielkiej Skali oparty na wyborze polityk, natomiast w `StageParallelization` na tym etapie z niego zrezygnowano?**
   $\rightarrow$ **Odpowiedź:** Ponieważ w `SimulationFacade` występuje realna zmienność kryteriów optymalizacji oraz reguł ich automatycznego doboru w zależności od składu grupy projektów, natomiast w `StageParallelization` wszystkie reguły harmonogramowania sprowadzają się do skierowanych krawędzi grafu i jednego sposobu wyznaczania fal równoległych — brak tam zmienności biznesowej, która uzasadniałaby wymienne polityki i warstwę wyboru strategii.

3. **Na czym polega trójpodział logiki w transformatach (`When? -> How? -> What?`) i czym grozi jego brak (antywzorzec ze slajdu 13)?**
   $\rightarrow$ **Odpowiedź:** Trójpodział dzieli złożone obliczenie na: **`Decision Support` (`When?`)** — zmienną funkcję dobierającą strategię na podstawie kontekstu, **`Policy` (`How?`)** — stabilny kontrakt polityki/komparatora oraz **`Operations` (`What?`)** — stabilny algorytm bazowy (np. problem plecakowy w `OptimizationFacade`). Jest to „funkcja wyliczająca funkcję przekazywaną do funkcji”, dzięki czemu mamy dwie mniejsze transformaty z osobnymi warstwami testów. Brak tej separacji (kaskada `if/otherwise` wybierająca komparator w środku pętli plecakowej) zmusza do edycji rdzenia algorytmu przy każdej zmianie wymysłów analityka i grozi zepsuciem samej optymalizacji.

4. **Dlaczego przy czystych transformatach w Modelu Wielkiej Skali niemal zawsze wystarcza trójpodział i rzadko pojawia się czwarta warstwa Erica Evansa (`Capability / Potencjał`)?**
   $\rightarrow$ **Odpowiedź:** Ponieważ czwarta warstwa (`Capability / Potential`, znana z `M07L07`) reprezentuje stanowe, nieanemiczne agregaty o długim cyklu życia i twardych niezmiennikach (np. `Wallet`, `ProjectAllocations`), których operacje mutują stan systemu. Czyste transformaty są bezstanowe i operują na niemutowalnych *Value Objects*, dlatego czwarta warstwa staje się potrzebna dopiero w bardziej złożonych **problemach stanowych** z zaawansowanym podejmowaniem decyzji.

5. **Jak rozkładają się wymagania zadania `Fee Calculator` (prowizje od wypłat bankowych) na warstwy `What?`, `How?` oraz `When?`?**
   $\rightarrow$ **Odpowiedź:**
   - **`What?` (`Operations`):** wyliczenie końcowej kwoty opłaty **`Fee`** (zawsze pojedyncza liczba / kwota).
   - **`How?` (`Policy` — część stabilna):** 3 matematyczne strategie naliczania opłat: **`Constant`** (stała opłata, np. `5 PLN`), **`%-based`** (procentowa, w tym `0%`) oraz **`Substracting`** (obniżka o stałą kwotę z podłogą `0 PLN`).
   - **`When?` (`Decision Support` — część wysoce zmienna):** warunki decydujące o zastosowaniu danej strategii, takie jak **przedział czasu (`Time 12–16`)**, **kanał wypłaty (`Channel` — aplikacja mobilna)**, **dzień specjalny (`Day` — np. Sylwester)** czy **liczba wypłat w cyklu (`>= 20`)**.

6. **Jak trójpodział `When? -> How? -> What?` działa w przykładzie kina (`ddd-by-examples/cinema`)?**
   $\rightarrow$ **Odpowiedź:** Warstwą **`What?`** jest wskazanie miejsc dostępnych do zakupu w sali kinowej. Stabilną warstwą **`How?`** są polityki wyboru foteli: *zakaz zostawiania pojedynczych pustych miejsc*, *nakaz zachowania pustych miejsc obok siebie* (reżim sanitarny) oraz *sprawdzanie wyłącznie tego, czy miejsce nie jest już zajęte*. Zmienną warstwą **`When?`** jest kontekst decyzyjny: sytuacja epidemiologiczna na świecie lub **czas do rozpoczęcia seansu** (np. na **5 minut przed seansem** dla maksymalizacji zysków włączana jest najluźniejsza polityka blokująca jedynie kupno zajętych miejsc).

7. **Jakie 6 kluczowych cech definiuje klasę problemów „Transformaty” w podsumowaniu Modułu 08 (slajdy 24–25)?**
   $\rightarrow$ **Odpowiedź:**
   1. **Metafora:** *osobisty kalkulator / translator* (użycie mojego kalkulatora nie wpływa na kalkulatory innych).
   2. **Metryki:** *złożoność algorytmiczna* (czasowa, pamięciowa oraz cyklomatyczna).
   3. **Drivery architektoniczne:** *rozszerzalność*, *skalowalność poprzez zrównoleglenie* oraz *testowalność*.
   4. **Strategia testowania:** *`Output-based`* (testowanie czarnej skrzynki `Wejście -> Wyjście`).
   5. **Elementy konstrukcyjne DDD:** *Value Objects*, *Polityki* oraz bezstanowe *Domain Services* (bez agregatów).
   6. **Paradygmat:** *proceduralny* wsparty *stylem funkcyjnym* (*side-effect free functions* oraz *niemutowalność*).
