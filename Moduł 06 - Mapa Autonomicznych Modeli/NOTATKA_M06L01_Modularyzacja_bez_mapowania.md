# Moduł 06, Lekcja 01: Modularyzacja bez mapowania — czyli wyszło „jak zwykle”

> **Powiązane materiały:**
> - Mapa całego szkolenia: [`../DD_DomainDrivers_mapa.png`](../DD_DomainDrivers_mapa.png)
> - Prezentacja: [`DD_M06L01_prezentacja.pdf`](./DD_M06L01_prezentacja.pdf)
> - Transkrypcja PDF: [`DD_M06L01_transkrypcja.pdf`](./DD_M06L01_transkrypcja.pdf)
> - Transkrypcja zbiorcza: [`DD_M06_transkrypcje.md`](./DD_M06_transkrypcje.md#L7-L63)
> - Nagranie audio: [`DD_M06L01.mp3`](./DD_M06L01.mp3)
> - Kod w repozytorium (`git tag simulation-transfers`): [`../python/smartschedule/allocation/`](../python/smartschedule/allocation/)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji

Sama **modularyzacja i destylacja modeli to nie koniec architektury**. Nawet najlepiej wydzielone w Module 05 autonomiczne modele (`Allocation`, `Simulation`, `Availability`, `Planning`) nie żyją w próżni — muszą się ze sobą komunikować i mapować swoje pojęcia przy realizacji konkretnych przepływów biznesowych.

W tej lekcji pochylamy się nad pozornie prostym wymaganiem: **symulacją opłacalności transferu zasobu z projektu A do projektu B** (`profitAfter - profitBefore`). Przy próbie implementacji okazuje się, że `Simulation` zna wyłącznie **brakujące zasoby (`missingDemands`)**, więc nie potrafi samodzielnie obliczyć stanu projektu po **usunięciu** zasobu bez wiedzy należącej do `Allocation` (wszystkich wymagań `allDemands` oraz aktualnie przypisanych zasobów `Allocations`). Autorzy rozkładają na czynniki pierwsze **5 opcji architektonicznych**, pokazują jak w 3 krokach zawężać stożek możliwości i wybierają sprytne rozwiązanie z **plecakiem o pojemności 0 (`SimulatedCapabilities.none()`)**, zachowujące zarówno pełną enkapsulację `Allocation`, jak i domenową odpowiedzialność `Simulation` za pytanie *„Co by było, gdyby…?”*.

---

## 2. Część teoretyczna i projektowa: Dlaczego transfer zasobu obnaża brak mapowania?

### 2.1. Przypomnienie stanu po Module 05 i asymetria `addTransfer` vs `remove` (slajdy 4–17)

Przed Modułem 06 w modelu symulacji (`Simulation`) operowaliśmy na dwóch zwięzłych, wydestylowanych pojęciach:
- **`AvailableResourceCapability(resourceId, capability, timeslot)`** — dostępny w puli zasób o określonej umiejętności w przedziale czasu (implementujący `CapacityDimension`).
- **`SimulatedProject(projectId, value, missingDemands)`** — symulowany projekt, który przynosi zysk `value` wtedy i tylko wtedy, gdy wszystkie jego **brakujące wymagania (`missingDemands`)** zostaną zaspokojone (`missingDemands.all.isEmpty()`).

Gdy przystępujemy do implementacji **symulacji transferu zasobu z projektu `from` do projektu `to`** w zadanym przedziale czasu `forSlot`:
```java
double checkPotentialTransfer(Project from, Project to, AllocatedCapability capability, TimeSlot forSlot) {
    double profitBefore = from.profit() + to.profit();
    projects.transfer(from, to, capability, forSlot);
    double profitAfter = from.profit() + to.profit();
    return profitAfter - profitBefore;
}
```
natrafiamy na **fundamentalną asymetrię informacyjną** w klasie `SimulatedProject` (slajdy 11–12):
1. **`addTransfer(resource, forSlot)` (dodanie zasobu do projektu docelowego):**
   - Wydaje się możliwe do policzenia w `SimulatedProject` — wystarczy sprawdzić, czy nowa umiejętność w zadanym `TimeSlot` zaspokaja któreś z obecnych `missingDemands` i odjąć je z listy braków.
2. **`remove(resource, forSlot)` (usunięcie zasobu z projektu źródłowego):**
   - **Nie da się tego policzyć na podstawie samych `missingDemands`!**
   - Skąd `SimulatedProject` ma wiedzieć, jak usunięcie pracownika wpływa na nowe braki w projekcie, skoro zna tylko dotychczasową *deltę* (`missingDemands`), a nie wie, kto w ogóle jest w projekcie przypisany i jakie były wszystkie pierwotne wymagania?
   - **Przypadki brzegowe z dyskusji Kuby i Sławka:**
     - **Zasób nadmiarowy:** Usuwamy z projektu zasób, który był nadmiarowy (np. w projekcie było dwóch programistów Java na ten sam slot, a wymagany był tylko jeden) — po usunięciu jednego z nich projekt **nadal nie ma żadnych braków** (*„to by niczego nie dało”*).
     - **Częściowe wycięcie slotu czasowego:** Zasób był przypisany na cały miesiąc (np. 3 tygodnie), a zabieramy go tylko na 12 dni w środku — po usunięciu w projekcie źródłowym zostają **dwa mniejsze okienka czasowe (`leftovers`)** i trzeba na nowo sprawdzić, które wymagania nadal mieszczą się (`within`) w pozostałych fragmentach alokacji.
     - **Specyficzne typy projektów:** W niektórych projektach usunięcie zasobu może wręcz przyspieszyć projekt albo każdy typ projektu odpowiada na pytanie *„czego jeszcze brakuje?”* za pomocą zupełnie innego algorytmu.

### 2.2. Kto jest właścicielem źródła prawdy? (slajdy 15–17)
Aby policzyć stan projektu po usunięciu zasobu, trzeba znać:
- **Wszystkie wymagane umiejętności (`Demands`)** w projekcie,
- **Wszystkie aktualnie przypisane zasoby (`Allocations`)** w projekcie,
- **Logikę wyliczania braków (`demands.missingDemands(allocations)`)**, która sprawdza:
  ```java
  boolean satisfiedBy(Demand d, Allocations allocations) {
      return allocations.all().stream()
          .anyMatch(ar -> ar.capability().equals(d.capability()) && d.slot().within(ar.timeSlot()));
  }
  ```

> [!IMPORTANT]
> **Granica odpowiedzialności między `Allocation` a `Simulation`:**
> Wiedza o tym, **kto jest przypisany do projektu (`Allocations`), jakie są wszystkie wymagania projektu (`Demands`) oraz kogo/czego aktualnie w projekcie brakuje (`missingDemands`)**, to wewnętrzna wiedza i **pojedyncze źródło prawdy (*Single Source of Truth*) modelu `Allocation`**.
> Kontekst `Simulation` powinien otrzymywać wyłącznie gotowy wynik tego wyliczenia: **brakujące umiejętności (`missingDemands`)** oraz **wolne zasoby w puli**.

Gdybyśmy skopiowali logikę odejmowania alokacji od wymagań do modułu `Simulation`, złamalibyśmy zasadę *Single Source of Truth* dla logiki, która jest **zmienna i dynamiczna** (nawet jeśli szef twierdzi, że *„zawsze tak to się liczy”*, co w słowniku modelarza oznacza: *„nie pamiętam innego przypadku”*).

---

## 3. Zestawienie i analiza 5 opcji architektonicznych (slajdy 18–34)

Domain Drivers wykładają na stół wszystkie 5 możliwości rozwiązania konfliktu na styku `Allocation` $\leftrightarrow$ `Simulation`:

| Opcja | Mechanizm działania (co i gdzie przekazujemy / liczymy?) | Konsekwencje architektoniczne i organizacyjne | Werdykt |
| :--- | :--- | :--- | :--- |
| **Opcja 1**<br>*(slajd 18)* | **Przekazanie `allDemands` i `Allocations` do `SimulatedProject` oraz skopiowanie logiki liczenia `missingDemands` do `Simulation`.** | - **Wyciek prywatnych struktur danych** modelu `Allocation` do `Simulation` (*propagacja struktur*).<br>- **Duplikacja zmiennej logiki biznesowej** (*propagacja odpowiedzialności i rozmycie źródła prawdy*).<br>- Ryzyko zmian w dwóch miejscach i pracy na nieaktualnych regułach (*„cała modularyzacja jak krew w piach”*). Jedyna zaleta: szybkość pierwszego napisania. | ❌ **Odrzucona** (duplikacja zmiennego źródła prawdy i wyciek struktur). |
| **Opcja 2**<br>*(slajd 19)* | **`Simulation` zachowuje w `SimulatedProject` tylko `missingDemands`, ale w trakcie symulacji odpytuje `Allocation` o przeliczenie stanu.**<br>*(Wariant: „odwrócenie zależności” przez rzucenie zdarzenia z `Allocation` do `Simulation`)*. | - Model `Simulation` (istotna, *core'owa* dziedzina optymalizacyjna) staje się zależny od modelu `Allocation` (dziedziny wspierającej/procesowej), co tworzy wąskie gardło.<br>- **Pułapka „odwrócenia zależności przez zdarzenia”:** Gdyby `Simulation` nasłuchiwało na zdarzenia z `Allocation`, zmienia się **wyłącznie fizyczny kierunek przepływu danych**. **Logicznie** to wciąż `Simulation` musiałoby dostosowywać się do zdarzeń i języka `Allocation` (zamiast odwrotnie!). | ❌ **Odrzucona** (odwrócony kierunek zależności logicznej: Core zależy od Supporting). |
| **Opcja 3**<br>*(slajd 20 i 34 po lewej)* | **Pominięcie `Simulation` przy transferach — policzenie `profitAfter - profitBefore` w całości lokalnie wewnątrz `AllocationFacade`.** | - `Allocation` ma już wszystkie dane (`Demands`, `Allocations`, `earnings`) i potrafi policzyć `from.profit() + to.profit()` przed i po wywołaniu `projects.transfer(...)`.<br>- Brak dodatkowych wywołań `SimulationFacade` przy transferze.<br>- **Wada domenowa:** `Allocation` przejmuje odpowiedzialność za pytanie *„Co by było, gdybym przeniósł zasób?”*. Jeśli w przyszłości dojdą reguły z otoczenia projektowego spoza wiedzy `Allocation` (np. obostrzenia prawne przy 5. transferze pracownika w roku), `Allocation` nie będzie o nich wiedzieć. | ⚠️ **Finalista #1** (dobra pragmatyczna opcja na start, ale przegrywa domenowo z Opcją 5). |
| **Opcja 4**<br>*(slajd 21)* | **Wydzielenie `Allocations` (`allAllocations`) i `Demands` (`allDemands`) do 3., współdzielonego miejsca**, z którego korzystają zarówno `Allocation`, jak i `Simulation`. | - **Ograbienie `Allocation` z jej istoty:** Skoro to `Allocation` zarządza tym, gdzie ktoś jest przypisany i kogo brakuje, to po wyrzuceniu `Allocations` i `Demands` w modelu `Allocation` nie zostaje prawie nic (tylko `earnings`).<br>- **Koszmar organizacyjny (obopólna zależność wielu zespołów):** Kto rozwija ten sztuczny trzeci byt? Ile zespołów go dotyka? **Kto naprawia tam bugi i — co najważniejsze — kto płaci (z czyjego budżetu) za zmiany tego kodu?** | ❌ **Odrzucona** (wydmuszka z `Allocation` + obopólna zależność i rozmycie właściciela). |
| **Opcja 5**<br>*(slajdy 22–23 i 34 po prawej)* | **Użycie obecnego API `SimulationFacade.what_is_the_optimal_setup` dwukrotnie z pustą pulą wolnych zasobów (`SimulatedCapabilities.none()`).** | - **Trik z plecakiem o pojemności 0:** Gdy plecak ma pojemność `0` (`SimulatedCapabilities.none()`), algorytm plecakowy nie odpala ciężkiej kombinatoryki, lecz może zabrać wyłącznie **przedmioty o zerowej wadze** (`missing_demands == []`), czyli projekty w pełni obsadzone!<br>- `Allocation` wywołuje `SimulationFacade` przed transferem, wykonuje lokalnie ruch zasobu (`projects.transfer(...)`), wywołuje `SimulationFacade` po transferze i odejmuje `resultAfter.profit - resultBefore.profit`. | ✅ **Wybrana (+ zapisana w ADR!)** (pełna enkapsulacja struktur i logiki `Allocation` + zachowanie pytania *„co by było, gdyby”* w `Simulation`). |

---

## 4. Scenka z Brajanem i Marianem: antywzorzec modularyzacji bez mapowania (slajdy 27–29)

Autorzy kontrastują systematyczną analizę opcji ze scenką, w której kod po wstępnej modularyzacji dziedziczą **Brajan i Marian**:
- **Marian (tęsknota za monolitem):** *„Po co tyle modułów ktoś narąbał? Byłby jeden, to miałbyś jedno miejsce do zmiany i zaoszczędzony RAM.”*
- **Brajan („modularyzacja to mój konik”):**
  - Twierdzi, że posiadanie kilku klas `Project` jest normalne, ale bez zastanowienia **kopiuje klasy `Allocation` i `Demand` do modułu `Simulation`**, uzasadniając to frazesem, że *„pewnie będą miały inne tempo zmiany”*.
  - Dzielą się modułami (`Simulation` dla Brajana, `Allocation` dla Mariana), zakładają dwa osobne boardy w JIRA, każdy zmienia skopiowaną logikę u siebie, po czym robią klasyczne **„push na trzy”** (*„Czekaj, czekaj, Vim mi się zaciął. Dobra. To raz, dwa, trzy… i wdrożenie”*).
- **Morał narratora:** Nawet jeśli początkowy podział na moduły poszedł sensownie, to bez świadomego mapowania i integracji modeli cała modularyzacja rozpada się przy pierwszym wymaganiu przekraczającym granicę jednego modułu. **Co z tego, że znamy wszystkie techniki podziału, jeśli nie potrafimy tego podziału utrzymać?**

---

## 5. Pojedynek finałowy (Opcja 3 vs Opcja 5) i procedura zawężania stożka możliwości

### 5.1. Dlaczego Opcja 5 wygrywa z Opcją 3? (slajd 34)
Po odrzuceniu Opcji 1, 2 i 4 na placu boju pozostają tylko **Opcja 3** (liczymy zysk przed i po transferze bezpośrednio w `Allocation`) oraz **Opcja 5** (wołamy z `Allocation` dwukrotnie `SimulationFacade` z `SimulatedCapabilities.none()`).

1. **Analiza zależności i kosztów technicznych / wdrożeniowych:**
   - Czy Opcja 5 wprowadza zbędną zależność `Allocation` $\rightarrow$ `Simulation`? **Nie**, ponieważ ta zależność i tak jest nieunikniona (z poziomu alokacji symulujemy optymalne rozkłady zasobów).
   - Czy dwukrotne wołanie optymalizatora plecakowego w Opcji 5 jest kosztowne obliczeniowo? **Teraz nie**, ponieważ przy `SimulatedCapabilities.none()` pula wolnych zasobów jest pusta (`capacities_size == 0`), więc pętla kombinatoryczna się nie wykonuje — optymalizator błyskawicznie filtruje i sumuje wyłącznie „darmowe” projekty o zerowej wadze (`missing_demands == []`).
   - **Co ze stylem wdrożenia?** Gdyby ktoś wdrożył `Simulation` jako osobną jednostkę wdrożeniową (mikroserwis), doszedłby koszt **dwukrotnego zapytania po sieci**. Jednak przy obecnych założeniach `Simulation` jest **biblioteką** utrzymywaną najpewniej przez ten sam zespół.
2. **Decydujący argument domenowy za Opcją 5 (otoczenie projektowe i reguły prawne):**
   - **Opcja 3** zakłada na sztywno, że opłacalność transferu zależy *wyłącznie* od migracji zasobu między dwoma projektami i jej wpływu na `missingDemands`.
   - A co, jeśli istnieje **szersze otoczenie projektowe**, o którym będzie wiedzieć `Simulation`, a `Allocation` nie? Przykład z wykładu: **obostrzenia prawne / regulacyjne** mówiące, że dany pracownik został już przeniesiony **4 razy w ciągu roku**, więc **5. transfer wiąże się z dodatkowym kosztem lub karą**.
   - Taka reguła prawna nie należy do `Allocation` — powinna trafić do `Simulation`. Dzięki **Opcji 5**:
     - Cała wiedza o wymaganych zasobach (`Demands`), przypisanych zasobach (`Allocations`) i brakach (`missingDemands`) pozostaje po stronie **`Allocation`**.
     - Odpowiedź na pytanie **„Co by było, gdybym przeniósł zasób (czy to się globalnie opłaca)?”** pozostaje tam, gdzie jej miejsce według heurystyk z Modułu 05 — w **`Simulation`**.
3. **Pragmatyzm i ADR (*Architecture Decision Record*):**
   - Autorzy podkreślają, że na tym etapie obie opcje (3 i 5) są wystarczająco dobre i nie warto o nie „kruszyć kopii” — podejmują decyzję o wyborze **Opcji 5**, dokumentują ją w **ADR** i pozostają otwarci na łatwą zmianę w przyszłości.

### 5.2. Procedura zawężania stożka możliwości w 3 krokach (podsumowanie narratora)
Tok myślenia Domain Drivers pokazuje uniwersalny algorytm podejmowania decyzji o integracji modeli:
1. **Krok 1 — Ochrona granic i pojedynczego źródła prawdy:**
   - Wyeliminuj opcje powodujące **wyciek szczegółów implementacyjnych (struktur danych)** oraz **duplikację zmiennej logiki biznesowej** (rozmycie *Single Source of Truth* i ryzyko pracy na nieaktualnych danych) $\rightarrow$ *odpada Opcja 1*.
2. **Krok 2 — Kierunek zależności między modelami i organizacja zespołów:**
   - Dla dwóch modeli możliwe są 3 relacje: (a) kompletna niezależność, (b) zależność wzajemna (dwukierunkowa / przez wspólny byt), (c) zależność jednostronna (pierwszy zależy od drugiego lub drugi od pierwszego).
   - Odrzuć sztuczne trzecie źródło prawdy generujące obopólną zależność wielu zespołów ($\rightarrow$ *odpada Opcja 4*) oraz odwrócony kierunek zależności, w którym domena *Core* (`Simulation`) zależy od wspierającej (`Allocation`) — pamiętając, że zamiana zapytania na zdarzenie zmienia tylko fizyczny przepływ danych, a nie logiczną zależność ($\rightarrow$ *odpada Opcja 2*).
3. **Krok 3 — Atrybuty jakościowe, obciążenie i styl wdrożenia:**
   - Dopiero dla pozostałych, poprawnych architektonicznie wariantów (*Opcja 3 vs Opcja 5*) uwzględnij koszt obliczeniowy, strukturę zespołów oraz architekturę wdrożeniową (biblioteka w jednym procesie vs komunikacja sieciowa w systemie rozproszonym) i zapisz wybór w **ADR**.

---

## 6. Nasza analiza kodu i dyskusja z sesji: tag `simulation-transfers` i rozstrzygnięcie 2 zgrzytów architektonicznych

### 6.1. Chronologia tagów w repozytorium (`simulation-buying` $\rightarrow$ `simulation-transfers`)
Sprawdziliśmy w repozytorium [`/home/user/Pulpit/My/DDD/python`](../python/), jak kod ewoluował pomiędzy Modułem 04 a Modułem 06:
1. **Tag `simulation-buying` (M04L01):**
   - W [`SimulationFacade`](../python/smartschedule/simulation/simulation_facade.py) dodano metodę `profit_after_buying_new_capability`, która po raz pierwszy zastosowała wzorzec **dwukrotnego uruchomienia `what_is_the_optimal_setup`** (raz przed dokupieniem zasobu, drugi raz po dokupieniu zasobu pomniejszonym o koszt zakupu).
   - Na tym etapie w repozytorium **nie istniał jeszcze pakiet `smartschedule/allocation/`** (moduł `Allocation` poznawaliśmy w Modułach 04 i 05 na tablicach Event Stormingu i mapach modeli).
2. **Tag `simulation-transfers` (M06L01):**
   - Po raz pierwszy w kodzie pojawia się pakiet [`smartschedule/allocation/`](../python/smartschedule/allocation/) (`AllocationFacade`, `Projects`, `Project`, `Allocations`, `Demands`, `Demand`, `AllocatedCapability`) oraz testy [`test_potential_transfer_scenarios.py`](../python/tests/smartschedule/allocation/test_potential_transfer_scenarios.py).
   - Klasa [`TimeSlot`](../python/smartschedule/shared/timeslot/time_slot.py) otrzymuje metodę **`leftover_after_removing_common_with(other: TimeSlot) -> list[TimeSlot]`**, która wylicza „resztki” przedziału czasowego po wycięciu środkowego/wspólnego fragmentu (używaną w `Allocations.remove`).
   - W [`tach.yml`](../python/tach.yml) zadeklarowano jednokierunkową zależność modułu `smartschedule.allocation` od `smartschedule.simulation` oraz `smartschedule.shared`.

---

### 6.2. Zgrzyt architektoniczny #1: Dlaczego moduł nazywa się `Simulation`, skoro pierwsza metoda `what_is_the_optimal_setup` wygląda jak zwykły silnik dopasowujący dla projektów (np. typu „Wizja”)?

Podczas analizy kodu zwróciliśmy uwagę na bardzo ciekawy paradoks:
- Metoda `SimulationFacade.what_is_the_optimal_setup(projects_simulations, total_capability)` przyjmuje listę projektów oraz pulę dostępnych zasobów i zwraca optymalny wybór (`Result`).
- Przecież na tablicy Event Stormingu z M04L03 mieliśmy po lewej stronie projekt typu **„Wizja”** (*„Mamy zbiór zasobów, zbiór wymagań w etapach i w określonym SLA musimy powiedzieć, czy jest z czego lepić”* — zdarzenie `VerifyEnoughDemandsDuringPlanning`). Tam też trzeba uruchomić dokładnie taki sam algorytm dopasowujący! Dlaczego więc moduł nazwano `Simulation`, a dopiero jego druga metoda (`profit_after_buying_new_capability`) brzmi jak prawdziwa symulacja „przed i po”?

**Rozstrzygnięcie (podwójna rola `what_is_the_optimal_setup` i podział `Optimization` vs `Simulation` vs `Allocation`):**
1. **Czysty matematyczny „silnik dopasowujący” zszedł poziom niżej — do `OptimizationFacade`:**
   - Na tagu `agnostic-knapsack` (M03L06) właściwy algorytm dopasowujący przedmioty do pojemności plecaka został wydestylowany do generycznego modułu [`OptimizationFacade.calculate`](../python/smartschedule/optimization/optimization_facade.py). To `Optimization` jest całkowicie agnostycznym matcherem (nie wie nawet, czym jest projekt czy zasób).
2. **`SimulationFacade.what_is_the_optimal_setup` ma dwie role jednocześnie:**
   - **Rola A — Samodzielna symulacja „na brudno” dla PM-a / Działu Przetargów (np. dla projektów typu „Wizja”):**
     Dlaczego sprawdzenie *„Jaki jest optymalny układ projektów dla zadanej puli zasobów?”* nazywamy **symulacją**, a nie alokacją czy planowaniem? Ponieważ jest to **bezstanowa projekcja „co by było, gdyby…” (*What-If Analysis*)**:
     - Nie zapisuje żadnego stanu w bazie danych,
     - Nie zakłada żadnych blokad w module `Availability`,
     - Nie przypisuje realnych ludzi w module `Allocation`.
     PM lub handlowiec może odpalić `what_is_the_optimal_setup` 50 razy dziennie dla różnych wariantów „Wizji” lub ofert przetargowych (*Is the offer evaluation profitable?* z M05L03), żeby zobaczyć potencjalny zysk (`Result.profit`) bez dotykania produkcyjnego harmonogramu.
   - **Rola B — Bazowy budulec (*building block*) dla symulacji różnicowych (`PRZED` i `PO`):**
     Każda bardziej złożona symulacja porównawcza odpowiada na pytanie: *„O ile zmieni się nasz optymalny wynik, jeśli wykonamy ruch $X$?”*:
     $$\Delta \text{Profit} = \text{OptimalSetup}(\text{Stan Po Ruchu } X) - \text{OptimalSetup}(\text{Stan Przed Ruchem } X)$$
     - W **`profit_after_buying_new_capability`** (tag `simulation-buying`) ruchem $X$ jest dodanie nowej zdolności do `SimulatedCapabilities` (kosztem `capability_priced.price`).
     - W **`check_potential_transfer`** (tag `simulation-transfers`) ruchem $X$ jest przesunięcie zasobu między projektami w `Allocation` przy pustej puli wolnych zasobów `SimulatedCapabilities.none()`.

Dzięki temu `what_is_the_optimal_setup` jest zarówno publicznym punktem wejścia do symulacji pojedynczego scenariusza, jak i funkcją bazową wywoływaną dwukrotnie w symulacjach porównawczych!

---

### 6.3. Zgrzyt architektoniczny #2: Dlaczego na tagu `simulation-transfers` metoda `Projects.transfer` mutuje obiekt `Project`, co przypomina błąd Mariana z M03L04?

Gdy zajrzeliśmy do implementacji na tagu `simulation-transfers`, odkryliśmy coś niepokojącego w klasach `Projects` i `Project`:
```python
# smartschedule/allocation/allocation_facade.py (tag: simulation-transfers)
class AllocationFacade:
    def check_potential_transfer(self, projects: Projects, project_from: UUID, project_to: UUID,
                                 capability: AllocatedCapability, for_slot: TimeSlot) -> float:
        # Project rather fetched from a DB.
        result_before = self._simulation_facade.what_is_the_optimal_setup(
            projects.to_simulated_projects(), SimulatedCapabilities.none()
        )
        projects = projects.transfer(project_from, project_to, capability, for_slot)
        result_after = self._simulation_facade.what_is_the_optimal_setup(
            projects.to_simulated_projects(), SimulatedCapabilities.none()
        )
        return result_after.profit - result_before.profit
```
A wewnątrz `Projects.transfer` oraz `Project.remove` / `Project.add`:
```python
# smartschedule/allocation/projects.py (tag: simulation-transfers)
removed = from_.remove(capability, for_slot)  # <-- MUTUJE self._allocations wewnątrz obiektu Project!
to.add(AllocatedCapability(removed.resource_id, removed.capability, for_slot))  # <-- MUTUJE to._allocations!
```
Co więcej, w `AllocationFacade.check_potential_transfer` widniał komentarz `# Project rather fetched from a DB.`! Gdyby `Project` był encją ORM pobraną z bazy danych w ramach transakcji, to wywołanie `check_potential_transfer` **zmutowałoby prawdziwe przypisania w projektach podczas zwykłego sprawdzania opłacalności transferu** — dokładnie tak jak w antywzorcu Mariana z M03L04!

**Rozstrzygnięcie (jak autorzy naprawiają to kilka tagów dalej na tagu `allocation-facade`):**
1. **Dlaczego na tagu `simulation-transfers` wyglądało to tak surowo?**
   - Na tagu `simulation-transfers` (M06L01) moduł `Allocation` powstał wyłącznie jako minimalny szkic w pamięci, aby zademonstrować samą granicę komunikacji z `SimulationFacade`. Nie było w nim jeszcze ani prawdziwej alokacji zasobów, ani repozytorium bazodanowego, a niemutowalne były tylko wewnętrzne Value Objecty `Allocations` i `Demands` (`@dataclass(frozen=True)`).
2. **Refaktoryzacja na tagu `allocation-facade` (pełne oddzielenie Agregatu bazodanowego od projekcji do symulacji transferów):**
   - Kilka lekcji dalej (na tagu `allocation-facade`, gdy dochodzi prawdziwa warstwa persystencji `ProjectAllocationsRepository`) autorzy **całkowicie usuwają tymczasowe klasy `project.py` oraz `projects.py`** i wprowadzają czysty podział na trzy byty:
     1. **`ProjectAllocations`** ([`project_allocations.py`](../python/smartschedule/allocation/project_allocations.py)) — prawdziwy **Agregat domenowy** zapisywany w bazie danych, który odpowiada za realne przypisywanie zasobów, sprawdzanie `Availability` i publikowanie zdarzeń (`CapabilitiesAllocated`, `CapabilityReleased`). **Ten agregat NIGDY nie jest dotykany ani mutowany podczas symulacji transferów!**
     2. **`ProjectsAllocationsSummary`** ([`projects_allocations_summary.py`](../python/smartschedule/allocation/projects_allocations_summary.py)) — lekki, odczytowy **snapshot (projekcja / Read Model)** zawierający słowniki niemutowalnych Value Objectów: `time_slots`, `project_allocations: dict[ProjectAllocationsId, Allocations]` oraz `demands: dict[ProjectAllocationsId, Demands]`.
     3. **`PotentialTransfers` + `PotentialTransfersService`** ([`potential_transfers.py`](../python/smartschedule/allocation/potential_transfers.py), [`potential_transfers_service.py`](../python/smartschedule/allocation/potential_transfers_service.py)) — dedykowany model i serwis do symulowania ruchu „na brudno” na niemutowalnych Value Objectach `Allocations` (`allocations_from.remove(...)`, `allocations_to.add(...)`) i tłumaczenia ich przez `to_simulated_projects()` na `list[SimulatedProject]` dla `SimulationFacade`.

> [!TIP]
> **Wniosek z analizy kodu:**
> Twoje oko bezbłędnie wychwyciło architektoniczny „code smell” na tagu `simulation-transfers`! Nawet gdy zewnętrzny moduł `Simulation` jest bezstanowy, to jeśli moduł wywołujący (`Allocation`) przed drugim zapytaniem do symulacji musi zasymulować zmianę swojego stanu (`transfer`), **nie wolno mu tego robić na żywych encjach/agregatach bazodanowych**, lecz na lekkiej kopii / projekcji opartej o niemutowalne Value Objecty (`Allocations`, `Demands`, `TimeSlot`).

---

## 7. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi z M06L01)

1. **Dlaczego podczas implementacji symulacji transferu zasobu między dwoma projektami w klasie `SimulatedProject` pojawia się asymetria między operacją dodania zasobu (`addTransfer`) a operacją jego usunięcia (`remove`)?**
   - **Odpowiedź:** Ponieważ `SimulatedProject` przechowuje wyłącznie aktualnie brakujące umiejętności (`missingDemands`), co wystarcza do sprawdzenia, czy nowo dodany zasób zaspokaja któryś z obecnych braków, ale **nie pozwala obliczyć nowego stanu projektu po usunięciu zasobu** — bez pełnej wiedzy o wszystkich wymaganiach (`allDemands`) i wszystkich aktualnie przypisanych zasobach (`Allocations`) symulacja nie wie, czy usunięty zasób nie był np. nadmiarowy (wtedy braki się nie zmienią) albo jak wycięcie części przedziału czasowego wpływa na pokrycie wymagań.
2. **Na czym polega „Opcja 1” rozwiązania problemu symulacji transferu i jakie dwie fundamentalne wady architektoniczne prowadzą do jej odrzucenia?**
   - **Odpowiedź:** Opcja 1 polega na przekazaniu pełnych struktur `allDemands` oraz `Allocations` do `SimulatedProject` i skopiowaniu logiki wyliczania `missingDemands` do modułu `Simulation`; zostaje odrzucona, ponieważ powoduje **(1) wyciek prywatnych struktur danych** modelu alokacji do symulacji oraz **(2) duplikację zmiennej, dynamicznej logiki biznesowej**, co niszczy pojedyncze źródło prawdy (*Single Source of Truth*) na pytanie *„czego jeszcze brakuje w projekcie?”*.
3. **Dlaczego w „Opcji 2” (w której `Simulation` odpytuje `Allocation` o przeliczenie braków) próba „odwrócenia zależności” poprzez rzucenie zdarzenia z `Allocation` do `Simulation` jest tylko pozornym rozwiązaniem?**
   - **Odpowiedź:** Ponieważ zamiana synchronicznego zapytania na publikację zdarzenia z `Allocation` i subskrypcję w `Simulation` zmienia **wyłącznie fizyczny kierunek przepływu danych**, natomiast **logiczny kierunek zależności pozostaje bez zmian** — model `Simulation` (domena *Core*) nadal musiałby dostosowywać się do struktury zdarzeń, pojęć i języka modelu `Allocation` (domeny wspierającej), zamiast odwrotnie.
4. **Jakie dwa argumenty — jeden domenowy, a drugi organizacyjno-finansowy — przemawiają przeciwko „Opcji 4” (wydzieleniu `Allocations` i `Demands` do trzeciego, współdzielonego miejsca)?**
   - **Odpowiedź:** Domenowo wydzielenie `Allocations` i `Demands` **ograbia model `Allocation` z jego kluczowej odpowiedzialności** (zarządzania tym, kto gdzie jest przypisany i kogo brakuje), zostawiając w nim pustą wydmuszkę; organizacyjnie tworzy to sztuczny byt współdzielony przez wiele zespołów (obopólną zależność), który natychmiast rodzi pytania bez dobrej odpowiedzi: **kto rozwija ten kod, kto naprawia w nim bugi i z czyjego budżetu są opłacane zmiany?**
5. **Jak działa wybrana przez Domain Drivers „Opcja 5” na poziomie kodu (`AllocationFacade.check_potential_transfer`) i na czym polega zastosowany w niej trik z algorytmem plecakowym?**
   - **Odpowiedź:** `AllocationFacade` wywołuje `SimulationFacade.what_is_the_optimal_setup` **dwukrotnie** (przed transferem i po lokalnym wykonaniu `projects.transfer(...)`), przekazując za każdym razem projekty przetransformowane do `SimulatedProject(projectId, value, missingDemands)` oraz **pustą pulę wolnych zasobów `SimulatedCapabilities.none()`**; ponieważ plecak ma pojemność `0`, algorytm optymalizacji nie uruchamia ciężkiej kombinatoryki, lecz błyskawicznie wybiera i sumuje zyski wyłącznie z „darmowych” projektów o zerowej wadze (`missing_demands == []`).
6. **Jaki kluczowy argument domenowy przeważył na korzyść „Opcji 5” w jej finałowym pojedynku z „Opcją 3” (policzeniem `profitAfter - profitBefore` lokalnie w `Allocation` bez wołania `Simulation`)?**
   - **Odpowiedź:** Opcja 3 zakłada, że opłacalność transferu zależy wyłącznie od lokalnej migracji zasobu między dwoma projektami i zaszywa odpowiedź na pytanie *„co by było, gdybym przeniósł?”* wewnątrz `Allocation`; Opcja 5 utrzymuje odpowiedzialność za odpowiedź na to pytanie w modelu **`Simulation`**, dzięki czemu gdy w przyszłości pojawią się dodatkowe reguły z otoczenia projektowego spoza wiedzy `Allocation` (np. **obostrzenia prawne** mówiące, że 5. transfer pracownika w ciągu roku wiąże się z dodatkowym kosztem), będzie można je uwzględnić w `Simulation` bez łamania granic modeli.
7. **Jak przebiega 3-etapowa procedura „zawężania stożka możliwości” przy wyborze sposobu integracji między autonomicznymi modelami?**
   - **Odpowiedź:** (1) **Ochrona granic i źródła prawdy:** w pierwszej kolejności odrzucamy warianty powodujące wyciek prywatnych struktur oraz duplikację zmiennej logiki biznesowej (rozmycie *Single Source of Truth*); (2) **Kierunek zależności i zespoły:** określamy, który model ma się dostosować do którego (eliminując sztuczne trzecie źródło prawdy z obopólną zależnością oraz zależność modelu *Core* od wspierającego, uwzględniając przy tym liczbę zespołów); (3) **Atrybuty jakościowe i styl wdrożenia:** na końcu porównujemy pozostałe warianty pod kątem kosztu obliczeniowego, obciążenia i architektury wdrożeniowej (np. wywołanie biblioteki w pamięci vs dwukrotny strzał po sieci do osobnego mikroserwisu), dokumentując wybór w **ADR**.
