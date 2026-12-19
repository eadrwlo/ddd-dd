# M09L02 – Dlaczego w agregatach nie chodzi o obiektowość?

- **Moduł:** 09 – Rywalizacja o Zasoby (Jednostki spójności - czyli agregaty) (`M09L02`)
- **Prezentacja:** [`DD_M09L02_prezentacja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L02_prezentacja.pdf)
- **Transkrypcja:** [`DD_M09L02_transkrypcja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L02_transkrypcja.pdf) / [`DD_M09_transkrypcje.md`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09_transkrypcje.md#L19-L75)
- **Nagranie audio:** [`DD_M09L02.mp3`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L02.mp3)
- **Mapa szkolenia:** [`DD_DomainDrivers_mapa.png`](file:///home/user/Pulpit/My/DDD/DD_DomainDrivers_mapa.png)
- **Powiązany kod (`SmartSchedule` — tagi `project-allocations-task`, `project-allocations-done`, `cashflow`):**
  - Jednostka spójności (Agregat) i jej Value Objects: [`project_allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py), [`allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocations.py), [`allocated_capability.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocated_capability.py), [`demands.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/demands.py)
  - Zdarzenia domenowe: [`capabilities_allocated.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/capabilities_allocated.py), [`capability_released.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/capability_released.py)
  - Testy jednostkowe agregatu: [`test_allocations_to_project.py`](file:///home/user/Pulpit/My/DDD/python/tests/smartschedule/allocation/test_allocations_to_project.py)
  - Tymczasowy podmoduł CRUD finansów (`cashflow`) i strażnik architektury: [`tach.yml`](file:///home/user/Pulpit/My/DDD/python/tach.yml), [`Makefile`](file:///home/user/Pulpit/My/DDD/python/Makefile)

> **Główna myśl lekcji:** Celem stworzenia agregatu **nie jest programowanie obiektowe ani budowanie „grafu obiektów”**. Celem jednostki spójności jest **agregacja reguł oraz prywatność blokowanego stanu** — tak, aby komendy mogące doprowadzić do niespójności wzajemnie się blokowały (zachowując spójność systemu), a komendy niezależne wykonywały się równolegle bez niepotrzebnych blokad (zachowując skalowalność). Zanim w ogóle wybierzemy styl kodu (obiektowy czy proceduralny), musimy ustalić **kształt i rozmiar jednostki spójności** na podstawie atrybutów jakościowych: częstotliwości i skoków (*peaków*) komend, determinizmu procesu biznesowego w czasie oraz ilości danych zaciąganych z bazy przy podejmowaniu decyzji. Paradygmat obiektowy świetnie manifestuje granicę spójności dla przyszłych programistów, lecz nie jest ani warunkiem wystarczającym, ani technicznie koniecznym — a sam „graf obiektów” jest jedynie uboczną konsekwencją użycia OOP, nigdy celem samym w sobie.

---

## 1. Prosty test modelarza na destylację jednostki spójności (Slajdy 2–11)

Zakładamy punkt wyjścia po analizie z `M09L01`: startowanie alokacji może odbywać się przy dowolnym (niekoniecznie ostatnio planowanym) harmonogramie, więc nie musimy wiązać modułu `Planning` z `Allocation`. W samym module `Allocation` mamy natomiast realną rywalizację o zasoby wokół przypisywania umiejętności do projektu.

Aby wydestylować granicę jednostki spójności, wykonujemy **analizę komend parami (*każda z każdą*)** pod kątem tego, które zmiany stanu muszą się wzajemnie blokować, a które nie (slajd 11):

```mermaid
flowchart LR
    DS["defineSlot(timeSlot)"] <-->|"Konflikt bezpośredni: slot zasobu musi mieścić się w slocie projektu"| AL["allocate(resourceId, capability, slot)"]
    AL <-->|"Konflikt bezpośredni: zasób nie może być już zaalokowany / musi istnieć przy zwolnieniu"| RL["release(allocatedCapabilityId, slot)"]
    AL <-->|"Blokuje się sama ze sobą (zależnie od parametrów)"| AL
    RL <-->|"Blokuje się sama ze sobą (podwójne usunięcie)"| RL
    DS -.->|"Brak wspólnej reguły, ale JEDNA jednostka przez PRZECHODNIOŚĆ!"| RL

    style AL fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
    style DS fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px,color:#000
    style RL fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px,color:#000
```

### Trzy kluczowe uwagi modelarskie ze slajdu 11

| Uwaga ze slajdu 11 | Jak działa to w `ProjectAllocations`? |
| :--- | :--- |
| **1. Komenda może blokować się sama ze sobą** | Dwóch kierowników projektów klikających równocześnie `allocate` albo równocześnie `release` na tym samym projekcie wchodzi w konflikt — nie chcemy dwa razy dodać tej samej alokacji ani dwa razy zwolnić tego samego zasobu. |
| **2. Komenda może blokować się sama ze sobą w zależności od parametrów** | Kolizja dwóch wywołań `allocate` zależy od wartości argumentów (np. ten sam `projectId`, ten sam `resourceId`, ta sama `capability` i pokrywający się `timeSlot`). |
| **3. Komendy wpadają w jedną jednostkę spójności na zasadzie przechodniości** | Komendy `defineSlot` (zmiana ram czasowych projektu) oraz `release` (zwolnienie zasobu) **są od siebie logicznie niezależne** — żadna reguła nie zabrania zwolnić zasobu przy zmianie dat projektu. Ponieważ jednak `defineSlot` blokuje się z `allocate`, a `allocate` blokuje się z `release`, na mocy **przechodniości** wszystkie trzy komendy trafiają do tej samej jednostki rywalizacji o zasoby (`ProjectAllocations`). |

---

## 2. Konflikt dwóch szkół: Marian (Encja + Serwis) vs Brajan („Małe obiekty”) i prawdziwy cel agregatu (Slajdy 12–51)

Mając wydestylowane komendy i reguły, Sławek zestawia dwa typowe sposoby zakodowania tego samego modelu:
- **Szkoła serwisowa / anemiczna (Marian — slajdy 12–16, 21):** klasa `ProjectAllocations` będąca workiem na pola z getterami i setterami oraz `ProjectAllocationsService` z czterema metodami proceduralnymi (`allocateResource`, `addDemand`, `releaseResource`, `defineSlot`) i kilkoma `if`-ami.
- **Szkoła obiektowa / „bogaty model” (Brajan — slajdy 17–20, 22):** cienki serwis aplikacyjny `AllocateResourceService` (`//load -> projectAllocations.allocate(...) -> //save`) oraz klasa `ProjectAllocations` ukrywająca pola i walidująca reguły wewnątrz swoich metod (do której Brajan z rozpędu dopisał też `addDescription(Description desc)` i z której wyrzucił `addDemand`, argumentując to brakiem `if`-a i „kohezją z rolki na Instagramie”).

> [!NOTE]
> **Diagnoza wyjściowa:** Obaj programiści działają na ślepo według jedynego wyuczonego schematu. Statystycznie w problemach rywalizacji o zasoby probabilistyka sprzyja Brajanowi (robiąc małe obiekty z regułami, rzadziej rozsmaruje stan po obcych tabelach), ale bez zrozumienia mechaniki blokowania danych on również popełnia kosztowne błędy projektowe.

### 2.1. Rozbiórka popularnych argumentów za OOP (Slajdy 26–41)

Dlaczego standardowe hasła z dyskusji przy ekspresie do kawy są zbyt płytkie, by przekonać sceptyka?

1. **Argument 1: *„Obiektowe jest lepsze, bo wypada pisać obiektowo w języku OO”* (slajd 29)**
   - **Obalenie:** Obiektowe nie znaczy „lepsze” — obiektowe znaczy obiektowe. Gdybyśmy walidowali tysiąc `if`-ów na lokalnych parametrach wejściowych bez stanu z bazy, upychanie ich w obiekt z pamięcią byłoby wręcz sztuczne (wystarczyłyby czyste funkcje walidujące). Obiektowość pasuje tu tylko dlatego, że **problem jest stanowy** (trzeba pamiętać stan i nim zarządzać).
2. **Argument 2: *„Testowalność bez mockowania bazy”* (slajdy 26–29)**
   - **Obalenie:** To prawda, że metodę na obiekcie `ProjectAllocations` przetestujemy czysto w pamięci (slajd 26), ale przy zaledwie **trzech prostych regułach** i tak mamy test integracyjny dla *happy path*, a w serwisie Mariana możemy podmienić repozytorium na prostą zaślepkę `IN MEMORY` (slajdy 27–28). Czas wykonania testów nie zmieni się dramatycznie.
3. **Argument 3 (NAJMOCNIEJSZY): *„Ponowne użycie — czyli komunikacja architektoniczna i model mentalny”* (slajdy 31–41)**
   - Nawet jeśli żadne inne miejsce w systemie nie woła dziś tych metod, „ponowne użycie” oznacza **przyszły rozwój i modyfikację tej logiki przez kolejnych programistów**!
   - **Jakie elementy konstrukcyjne zostawia po sobie architektura (slajdy 31–33)?**
     - W kodzie proceduralnym (**encje = tabele, serwisy = skrypty**): architektura zachęca przyszłego programistę, by przy nowym wymaganiu dopisał kolejny serwis/skrypt sięgający bezpośrednio do dowolnych tabel i **ominął istniejące reguły**. Co gorsza, myślenie tabelkami prowadzi do rozsmarowania jednostki spójności po wielu tabelach wczytywanych w różnych momentach czasu (`//load allocations`, `//load resources`, `//load demands` — slajdy 34–39). Albo nie założymy na nich blokad i dostaniemy wielotabelowy `Write Skew`, albo zablokujemy je wszystkie i wciągniemy do naszego locka obce komendy z innych serwisów, dławiąc wydajność.
     - W kodzie obiektowym (**obiekty = stan spięty z regułami**): architektura nie jest w 100% kuloodporna, ale **manifestuje w kodzie istnienie granicy jednostki spójności**, drastycznie zwiększając szansę, że przyszły programista zauważy powiązane niezmienniki zamiast je obejść.

---

### 2.2. Kluczowy niuans z Pytania 3 quizu (Wynik quizu: `6/7 — 86%`): Dlaczego zdyscyplinowana procedura na prywatnej tabeli działa identycznie jak OOP? (Slajdy 42–51)

Porównajmy zestawienie ze **slajdów 42–44 oraz 51**, które stanowiło sedno podchwytliwego Pytania 3 z naszego quizu:

````carousel
```java
// PODEJŚCIE A: Zdyscyplinowany kod proceduralny z PRYWATNĄ tabelą (Slajdy 42-44)
class ProjectAllocationsService {
    void allocateResource(ProjectId projectId, ResourceId resourceId, TimeSlot timeslot) {
        // load and lock ONLY ONE table/document
        // NO OTHER SERVICE TOUCHES THAT TABLE!!!!
        if (projectAllocations.getResources().contains(resource)) {
            throw new IllegalStateException("Resource " + resourceId + " is already allocated.");
        }
        if (!timeslot.within(projectAllocations.getTimeslot())) {
            throw new IllegalStateException("Timeslots don't match");
        }
        projectAllocations.getResources().add(resource);
        // save ONLY ONE table/document
    }
}
```
<!-- slide -->
```java
// PODEJŚCIE B: Klasyczny obiektowy Aggregate Root (Slajdy 44, 51)
class ProjectAllocations {
    private ...
    private ...

    void allocateResource(ResourceId resourceId, TimeSlot timeslot) {
        // loaded and locked ONLY MY PRIVATE DATA by data layer
        // NO OTHER SERVICE TOUCHES THAT DATA (its private)!!!!
        if (resources.contains(resource)) {
            throw new IllegalStateException("Resource " + resourceId + " is already allocated.");
        }
        if (!timeslot.within(this.timeslot)) {
            throw new IllegalStateException("Timeslots don't match");
        }
        // ..
        // data layer will save ONLY ONE table/document
    }
}
```
````

> [!IMPORTANT]
> **Wyjaśnienie pułapki z Pytania 3 (wybór odpowiedzi A zamiast D):**
> Łatwo ulec intuicji, że sam brak klasy-korzenia z prywatnymi polami (`private`) skazuje kod proceduralny na przypadkowe ominięcie niezmienników lub niespójny odczyt. Sławek na slajdach 42–51 stawia jednak sprawę jasno: **jeśli programista piszący proceduralnie świadomie wyznacza granicę jednostki spójności i pilnuje, by dany serwis miał wyłączny dostęp do swojej prywatnej tabeli/dokumentu** (nikt inny do niej nie sięga, cały stan jednostki jest atomowo wczytywany i blokowany na starcie procedury oraz spójnie zapisywany na jej końcu), **to problem rywalizacji o zasoby jest rozwiązany w 100% poprawnie!**
>
> Czym takie zdyscyplinowane rozwiązanie proceduralne różni się od programowania obiektowego? **Wyłącznie lekkim cukrem syntaktycznym w warstwie aplikacji** (oraz nieco wygodniejszym testowaniem i czytelnością manifestującą intencję jako obiekt).

Z tego porównania wypływają **trzy fundamentalne cele agregatu (slajd 49)** oraz **twierdzenie ze slajdu 50**:

- **Celem NIE jest programowanie obiektowe. Celem jest (slajd 49):**
  1. **Ukrycie stanu i pewność sprawdzenia reguł** (hermetyzacja na poziomie obiektu *lub* na poziomie procedury i jej wyłącznej tabeli),
  2. **Prywatność stanu, który będzie blokowany** (aby żaden obcy kod nie dotykał go z boku w czasie trwania blokady),
  3. **Szybki i spójny odczyt (z jak najmniejszej liczby miejsc) danych, które będą blokowane**.
- **Twierdzenie ze slajdu 50:** *„Programowanie obiektowe nie jest warunkiem wystarczającym do dobrej implementacji agregatu. Technicznie nie jest też warunkiem koniecznym.”* (Jeśli źle wyznaczysz granicę blokowania, najpiękniejsze klasy OOP i tak położą system; jeśli dobrze wyznaczysz granicę, zaimplementujesz ją poprawnie zarówno obiektowo, jak i proceduralnie).

---

## 3. Jak projektują Domain Drivers: atrybuty jakościowe, pragmatyzm `demands`, kohezja i mit „grafu obiektów” (Slajdy 53–84)

### 3.1. Atrybuty jakościowe PRZED dyskusją o stylu kodu (Slajdy 59–63, 78–80)
Domain Drivers w ogóle nie zaczynają rozmowy od tego, czy użyć klasy obiektowej, czy skryptu serwisowego, ponieważ **przy złym kształcie agregatu styl w kodzie jest całkowicie drugorzędny** (slajdy 59–60). Zamiast tego analizują cztery konkretne wymiary obciążenia i procesu:

1. **Wolumen komend:** W `ProjectAllocations` spodziewamy się zaledwie kilkuset komend na godzinę — ruch jest umiarkowany.
2. **Skoki komend (*peaki* — slajd 78):** Nawet niska średnia dzienna (np. `1000` wywołań na dobę) staje się groźnym wąskim gardłem, jeżeli wszystkie `1000` komend uderza zawsze **w obrębie tych samych 5 minut**! Wtedy dopisanie nadmiarowej komendy do agregatu wywoła w tym 5-minutowym oknie lawinę zbędnych blokad i konfliktów.
3. **Determinizm procesu biznesowego na osi czasu (slajdy 61, 79):** Czasem natura organizacji sama eliminuje możliwość kolizji w bazie — np. gdy w regulowanym procesie (albo sesjach dziennych) najpierw w określone dni zbiera się i zamyka wymagania projektowe (`demands`), a dopiero w kolejnej fazie alokuje się zasoby (`allocate` / `release`). Jeśli te operacje nigdy nie nakładają się w czasie, prawdopodobieństwo ich wzajemnego zablokowania spada niemal do zera!
4. **Minimalizacja danych wciąganych do podjęcia decyzji (slajd 63):** Jednostka spójności jest **modelem decydenta** (odpowiada „wolno” albo „nie wolno”). Aby zmaksymalizować skalowalność, decydent musi ładować z bazy jak najmniejszy ładunek danych (tutaj wystarczą ramy czasowe projektu `timeSlot` oraz lekka kolekcja identyfikatorów zasobów/umiejętności z przedziałami czasu `allocations`).

---

### 3.2. Świadomy pragmatyzm (`demands`) vs ślepy dogmatyzm Brajana (`addDescription`) (Slajdy 53–58, 68–75)

W dialogu Domain Drivers pojawia się kluczowy dylemat architektoniczny: żaden `if` w `allocate` ani `release` nie potrzebuje listy wymagań projektowych (`demands`). Mimo to zespół **świadomie dokłada pole `demands` do `ProjectAllocations`**, a jednocześnie **wyrzuca opis projektu (`Description`) na bok**. Dlaczego decyzja Domain Drivers jest pragmatyczna, a pozornie podobna decyzja Brajana z opisem była błędem?

| Kryterium oceny | Dodanie `demands` przez Domain Drivers (✅ Pragmatyzm) | Dodanie `addDescription` przez Brajana (❌ Błąd modelarski) |
| :--- | :--- | :--- |
| **Powód decyzji** | Moduł `Allocation` musi odpowiadać na pytanie ***„kogo/czego brakuje w projekcie?”*** (`missing_demands()`), a złączenie `allocations` z `demands` w jednym obiekcie daje tę odpowiedź natychmiast (również w emitowanych zdarzeniach pod przyszłe raporty). | Powierzchowne skojarzenie: *„w `addDescription` odkryłem regułę `if (!desc.valid())`, a agregat to miejsce na reguły, więc dopisuję metodę do `ProjectAllocations`”* (mimo że walidacja opisu nie dzieli żadnego stanu z alokacjami!). |
| **Koszt pamięciowy (rozmiar w bazie i RAM)** | Mała kolekcja lekkich obiektów wartościowych (`Capability` + `TimeSlot`), przewidywalna objętość w kontekście jednego projektu. | Bogaty deskryptor tekstowy/JSON (a w skrajnym przypadku załącznik/PDF), który może urosnąć do megabajtów i **spowalniać każde `allocate` i `release`** przez niepotrzebne ładowanie i blokowanie ciężkiego pola! |
| **Ryzyko kontencji i plan awaryjny** | Zmiana wymagań (`add_demands`) zdarza się bardzo rzadko, bez peaków i zazwyczaj przed fazą alokacji; gdyby ruch wzrósł, zespół świadomie wyciągnie `demands` do osobnego modelu. | Każda edycja literówki w opisie projektu niepotrzebnie podbija wersję / blokuje wiersz alokacji zasobów. |
| **Zysk inżynieryjny i stosunek do CQS/CQRS** | **Świadome złamanie dogmatu CQS/CQRS** (dodanie metody odczytowej `missing_demands()` do jednostki spójności zamiast budowania od zera osobnego Read-Modelu) oszczędza mnóstwo pracy na tym etapie. | **Zerowy zysk:** napisanie walidacji opisu w osobnym, lekkim CRUD-zie obok agregatu kosztowałoby dokładnie tyle samo pracy, nie obciążając jednostki spójności. |

---

### 3.3. Prawdziwy rozmiar agregatu oraz kohezja jako metryka wydajności (Slajdy 65–74)

- **Co to naprawdę znaczy, że „agregat jest duży” (slajdy 70–74)?**
  Brajan mierzył rozmiar obiektu liczbą linii kodu (LOC) oraz samym słowem „kolekcja”. To fałszywe metryki! Wyobraźmy sobie jednostkę spójności mającą **16 różnych komend (16 metod i kilkaset linii kodu)**, które wszystkie muszą się wzajemnie blokować na zaledwie **2 małych polach** (np. liczniku i statusie). Taki agregat **nie jest ani za duży, ani za mały** — ma dokładnie taki rozmiar, jakiego wymaga spójność domenowa! O prawdziwym rozmiarze jednostki spójności decydują trzy pytania ze **slajdu 74**:
  1. *Ile danych (w pamięci/bajtach) będzie wciąganych z bazy do aplikacji przy podejmowaniu decyzji?*
  2. *Jak często będą one wciągane?*
  3. *Co dokładnie będzie w tym czasie blokowane?*
- **Kohezja jako metryka kontekstowa (slajdy 65–67):**
  Jedną z klasycznych miar kohezji jest stosunek tego, jak wiele pól klasy jest wykorzystywanych przez jak wiele jej metod. W jednostkach spójności wysoka kohezja **nie jest celem estetycznym, lecz narzędziem zapewnienia wydajności**: jeśli wszystkie metody używają wszystkich pól, to znaczy, że nie wciągamy z bazy i nie blokujemy zbędnego balastu. Natomiast mierzenie tej samej metryki kohezji jest **całkowicie bezcelowe**:
  - w **CRUD-ach** (np. `planning.Project` na slajdzie 65), gdzie poszczególne metody dotykają pojedynczych pól, a integracja tych informacji dzieje się dopiero na ekranie w głowie użytkownika,
  - we wzorcu **Fasady** (slajd 67), która z definicji może mieć 16 metod delegujących do 16 niezależnych podserwisów/pól — tam minimalna kohezja jest cechą pożądaną!

---

### 3.4. Krytyka definicji „graf obiektów” (Slajdy 81–84)

W literaturze i artykułach branżowych najczęściej powtarza się definicję ze **slajdu 82**:
> *„Agregat = graf obiektów, z którym komunikujemy się tylko za pomocą jego korzenia (`Aggregate Root`).”*

Dlaczego autorzy Domain Drivers otwarcie za nią nie przepadają?
- Słowa **„graf obiektów”** i **„agregacja”** podprogowo sugerują **mnogość obiektów** i wmawiają programiście, że jego zadaniem podczas projektowania jest pozlepianie wielu encji w rozbudowane drzewo. Kto myśli o grafie jak o celu, niemal zawsze kończy ze **zbyt dużą jednostką blokowania**.
- Tymczasem, jak podsumowują **slajdy 83–84**:
  > *„Celem stworzenia agregatu nie jest agregacja obiektów. **Celem agregatu jest agregacja reguł**, tak aby to, co miało być spójne, wzajemnie się blokowało, a to, co spójne być nie musi, mogło wykonywać się równolegle. **Graf obiektów to konsekwencja, a nie cel.**”*
- Czasem cała jednostka spójności w kodzie obiektowym to pojedynczy obiekt z jednym polem licznika i drugim polem statusu — „graf” jest wówczas trywialny, bo stanowi jedynie naturalny sposób zapisu ukrytego stanu w paradygmacie OOP.

---

## 4. Most do *Blue Booka* Erica Evansa (`evans-ddd-kb`)

Zestawienie lekcji `M09L02` z kanonicznym tekstem Erica Evansa (*Domain-Driven Design*, 2003) pokazuje, jak głęboko wnioski Domain Drivers korespondują z intencją oryginału — i w którym miejscu świadomie korygują one późniejsze kalki terminologiczne branży:

1. **`AGGREGATES` (`[p. 89–97]`, `Glossary [p. 353]`): Skąd wziął się „klaster powiązanych obiektów” i gdzie leży wspólny mianownik?**
   - W słowniku *Blue Booka* (`[p. 353]` oraz `[p. 90]`) Evans definiuje: *„An AGGREGATE is a cluster of associated objects that we treat as a unit for the purpose of data changes.”* Dlaczego w 2003 roku użył słowa *cluster of objects*? Ponieważ walczył z ówczesną plagą gęstych, nieograniczonych sieci dwukierunkowych referencji obiektowych (`[p. 89]`), w których usunięcie lub edycja jednego obiektu rozlewała się bez granic na cały system.
   - Jednocześnie już na stronie **`[p. 90]`** Evans formułuje **dokładnie te same drivery jakościowe**, od których zaczynają Domain Drivers w `M09L02`:
     > *„In fact, finding a balanced solution to these kinds of problems calls for deeper understanding of the domain, this time extending to factors like the density of associations with instances of certain classes, or **the frequency of change of those instances**. **We need find a model that leaves high-contention points looser, and strict invariants tighter.**”* (`[p. 90]`)
   - Świadoma polemika Domain Drivers ze sformułowaniem „graf obiektów” nie obala więc wzorca Evansa — oczyszcza go z narosłego przez 20 lat mitu, jakoby agregat *musiał* być wieloobiektowym drzewem encji.
2. **`Aggregate Root` jako strażnik niezmienników oraz Tożsamość Globalna vs Lokalna (`[p. 90–93]`):**
   - Według reguł Davida Siegela spisanych przez Evansa (`[p. 92–93]`): *„Because the root controls access it cannot be blind-sided by changes to the internals. This makes it practical to enforce all invariants for objects in the AGGREGATE and for the AGGREGATE as a whole in any state-change.”*
   - W naszym kodzie [`ProjectAllocations`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L21) jest korzeniem o **tożsamości globalnej** (`ProjectAllocationsId`), natomiast [`AllocatedCapability`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocated_capability.py#L9-L13) ma wygenerowany `allocated_capability_id: UUID` będący klasyczną **tożsamością lokalną** (`[p. 90–92]`, odpowiednik `Tire`/`Position` wewnątrz `Car`), unikalną wewnątrz projektu i przekazywaną w zdarzeniu wyłącznie jako wartość pozwalająca później wywołać na korzeniu metodę `release(allocated_capability_id, ...)`.
3. **`MODELING PARADIGMS` (`[p. 84–87]`):**
   - Evans w Rozdziale 5 otwarcie przyznaje, że choć OOP stanowi naturalną bazę dla systemów łączących stan i zachowania, dobór paradygmatu musi podążać za naturą podproblemu, a spoiwem na styku różnych stylów implementacji pozostaje `UBIQUITOUS LANGUAGE` (`[p. 86–87]`).
4. **`SIDE-EFFECT-FREE FUNCTIONS` (`[p. 175–178]`), `VALUE OBJECTS` (`[p. 70–74]`) i `CLOSURE OF OPERATIONS` (`[p. 190–191]`):**
   - Spójrzmy na klasę [`Allocations`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocations.py#L10-L45) w Pythonie: to podręcznikowa realizacja *Supple Design* z Rozdziału 10 *Blue Booka*! Dokładnie tak jak Evans wydzielił z mutowalnego `Paint` niemutowalny Value Object `PigmentColor` z domkniętą, wolną od efektów ubocznych metodą `mixedWith() -> PigmentColor` (`[p. 176–178]`), tak w `SmartSchedule` cała nietrywialna logika dodawania zasobu do zbioru oraz rozcinania przedziału czasowego na fragmenty (`_remove_from_slot` + `leftover_after_removing_common_with`) została zamknięta w niemutowalnym Value Objectcie `@dataclass(frozen=True) class Allocations` z domkniętymi operacjami `add(...) -> Allocations` oraz `remove(...) -> Allocations`. Dzięki temu komendy korzenia `ProjectAllocations` kurczą się do prostego sprawdzenia asercji i pojedynczego przypisania referencji `self.allocations = new_allocations`!

---

## 5. Część warsztatowa: Zadanie `project-allocations-task` i 4 głębokie odkrycia z kodu Pythona (Slajdy 85–102)

Autorzy zamykają lekcję 4-krokową procedurą przekładania wydestylowanej jednostki spójności na kod (slajdy 93–96):
1. **Znajdź granicę agregatu** *(najtrudniejszy krok analityczny — oparty na blokowaniu komend, peakach i procesie; dzięki wcześniejszej analizie strategicznej wiemy też, że dostępność pracownika należy do osobnego agregatu w module `Availability`, więc tutaj jej nie sprawdzamy!)*.
2. **Stwórz jego API i reguły** *(komendy `allocate`, `release`, `define_slot`, `add_demands` z instrukcjami warunkowymi)*.
3. **Znajdź przypadki testowe** *(klasa [`TestAllocationsToProject`](file:///home/user/Pulpit/My/DDD/python/tests/smartschedule/allocation/test_allocations_to_project.py#L20) na tagu `project-allocations-task`)*.
4. **Wypełnij go danymi** *(pola `project_id`, `allocations`, `demands`, `time_slot` zapewniające obiektowi pamięć do egzekwowania reguł)*.

Podczas praktycznej implementacji `ProjectAllocations` w repozytorium Pythona odkryliśmy i przeanalizowaliśmy **cztery niezwykle pouczające niuanse techniczno-domenowe**:

---

### 5.1. Odkrycie #1: Rodowód `test_allocating_has_no_effect_when_capability_already_allocated` oraz 3 różnice względem slajdów Mariana i Brajana

Skąd wzięło się wymaganie, że ponowna alokacja tej samej umiejętności nie wywołuje żadnego efektu? Bezpośrednio z sesji **Design-Level Event Storming w `M07L06`** (odpytywanie eksperta parami zdarzeń: *„czy `CapabilitiesAllocated` może zajść ponownie dla już zaalokowanego zasobu?”*) oraz z analizy **blokowania komendy samej ze sobą na slajdach 11 i 89** w `M09L02`!

Porównując docelowy kod [`project_allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L57-L99) ze wstępnymi slajdami Mariana i Brajana (slajdy 12–25), widzimy **trzy fundamentalne różnice projektowe**:

1. **Zwracanie `None` (`Optional.empty()`) vs Zdarzenie Domenowe zamiast rzucania wyjątków:**
   Na slajdach Mariana/Brajana widniało `throw new IllegalStateException(...)`. W docelowym agregacie Domain Drivers odrzucenie komendy (gdy slot wykracza poza ramy projektu lub zasób jest już zaalokowany, albo gdy zwalniamy nieistniejący zasób) jest normalnym wynikiem biznesowym sygnalizowanym przez zwrot **`None`**, natomiast sukces zwraca niemutowalne zdarzenie domenowe ([`CapabilitiesAllocated`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/capabilities_allocated.py#L10) lub [`CapabilityReleased`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/capability_released.py#L10)) zawierające m.in. świeżo wyliczone `missing_demands`.
2. **Alokujemy trójkę `(resource_id, capability, time_slot)`, a nie sam `ResourceId`:**
   U Mariana widniało `Set<Resource>`. W prawdziwym modelu alokujemy konkretną umiejętność zasobu w konkretnym przedziale czasu ([`AllocatedCapability`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocated_capability.py#L9-L13)). Dzięki temu w teście `test_there_are_no_missing_demands_when_all_allocated` ten sam zasób `ADMIN_ID` może legalnie zostać zaalokowany w tym samym dniu `FEB_1` dwa razy — raz z uprawnieniem `permission("admin")`, a drugi raz z umiejętnością `skill("java")`!
3. **Magia `compare=False` w `AllocatedCapability` współpracująca z `set[AllocatedCapability]`:**
   Spójrzmy na definicję [`allocated_capability.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocated_capability.py#L8-L13):
   ```python
   @dataclass(frozen=True)
   class AllocatedCapability:
       resource_id: UUID
       capability: Capability
       time_slot: TimeSlot
       allocated_capability_id: UUID = field(default_factory=uuid4, compare=False)
   ```
   Mimo że każde utworzenie `AllocatedCapability(...)` losuje zupełnie nowy `allocated_capability_id = uuid4()`, flaga **`compare=False`** wyklucza to pole z wygenerowanych przez `@dataclass(frozen=True)` metod `__eq__` oraz `__hash__`! W rezultacie tożsamość wartościowa w zbiorze `set[AllocatedCapability]` wewnątrz `Allocations` opiera się **wyłącznie na trójce `(resource_id, capability, time_slot)`** — próba dodania identycznej trójki przez `self.all.union({allocated_capability})` nie zmienia zbioru!

---

### 5.2. Odkrycie #2: Pułapka wyciętego parametru w `project-allocations-task` i jak niemutowalny `Allocations` rozwiązuje pozorny paradoks kolejności

Porównajmy sygnaturę podpowiedzi na slajdzie 90 (Java) z szablonem startowym w Pythonie (`project-allocations-task`) oraz finalnym rozwiązaniem:

````carousel
```python
# 1️⃣ SZABLON STARTOWY W PYTHONIE (tag: project-allocations-task)
# UWAGA NA PUŁAPKĘ: Autor portu do Pythona usunął parametr `new_allocations`
# z metody `_nothing_allocated()`, który na slajdzie 90 w Javie był jawny:
# `if (nothingAllocated(newAllocations) || !withinProjectTimeSlot(requestedSlot))`!
def allocate(
    self,
    resource_id: ResourceId,
    capability: Capability,
    requested_slot: TimeSlot,
    when: datetime,
) -> CapabilitiesAllocated | None:
    if self._nothing_allocated() or not self._within_project_time_slot(
        requested_slot
    ):
        return None
    return None  # return CapabilitiesAllocated(...)

def _nothing_allocated(self) -> bool:
    return False
```
<!-- slide -->
```python
# 2️⃣ ROZWIĄZANIE: Niemutowalna "przymiarka" PRZED mutacją pola `self.allocations`
def allocate(
    self,
    resource_id: ResourceId,
    capability: Capability,
    requested_slot: TimeSlot,
    when: datetime,
) -> CapabilitiesAllocated | None:
    allocated_capability = AllocatedCapability(
        resource_id.id, capability, requested_slot
    )
    # Krok 1 ("Przymiarka"): Value Object `Allocations` jest frozen=True!
    # `self.allocations` NIE zostaje tu zmutowane — powstaje nowy obiekt:
    new_allocations = self.allocations.add(allocated_capability)

    # Krok 2 (Walidacja niezmienników): sprawdzamy, czy zbiór w ogóle drgnął
    # ORAZ czy żądany slot mieści się w ramach czasowych projektu:
    if self._nothing_allocated(new_allocations) or not self._within_project_time_slot(
        requested_slot
    ):
        return None

    # Krok 3 (Zatwierdzenie zmiany stanu w korzeniu agregatu):
    self.allocations = new_allocations
    return CapabilitiesAllocated(
        allocated_capability_id=allocated_capability.allocated_capability_id,
        project_id=self.project_id,
        missing_demands=self.missing_demands(),
        occurred_at=when,
    )

def _nothing_allocated(self, new_allocations: Allocations) -> bool:
    return new_allocations == self.allocations
```
````

Patrząc na surowy szablon `project-allocations-task`, łatwo wpaść w pozorny paradoks: *„Jak mam sprawdzić w `_nothing_allocated()`, czy alokacja cokolwiek zmieniła, skoro wywołuję tego `if`-a zanim przypiszę nową alokację (bo przecież nie mogę zmutować `self.allocations`, jeśli zaraz okaże się, że `_within_project_time_slot` zwróci `False`!)?”*

Rozwiązaniem jest właśnie **niemutowalność Value Objectu [`Allocations`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocations.py#L10-L19)**:
- Wywołanie `new_allocations = self.allocations.add(allocated_capability)` jest w 100% bezpieczną, czystą funkcją (*Side-Effect-Free Function*). Stare `self.allocations` pozostaje nietknięte!
- Jeśli duplikat już istniał w zbiorze, `new_allocations == self.allocations` zwraca `True` (`_nothing_allocated` jest prawdziwe) i wychodzimy przez `return None`. Jeśli zbiór urósł, ale `_within_project_time_slot(requested_slot)` zwróci `False` (gdy projekt ma zdefiniowany niepusty `self.time_slot`, poza który wykracza `requested_slot`), również wychodzimy przez `return None`, a `self.allocations` nigdy nie zostało skażone niepoprawną zmianą!
- Identyczny wzorzec „niemutowalnej przymiarki” działa w `release(...)`: `new_allocations = self.allocations.remove(allocated_capability_id, time_slot)` wylicza nowy zbiór (wraz z ewentualnym rozcięciem przedziału na 1 lub 2 mniejsze kawałki `leftovers`), a `_nothing_released(new_allocations)` sprawdza jednym porównaniem `new_allocations == self.allocations`, czy cokolwiek faktycznie zwolniono!

---

### 5.3. Odkrycie #3: Subtelna pułapka typów `ResourceId` vs `UUID` wykryta na 10. teście (`--runxfail`) oraz wnioski z Code Review

Podczas weryfikacji wszystkich 10 testów w [`test_allocations_to_project.py`](file:///home/user/Pulpit/My/DDD/python/tests/smartschedule/allocation/test_allocations_to_project.py#L20-L185) (uruchamianych z flagą `pytest --runxfail`, ponieważ w tagu zadania cała klasa testowa jest oznaczona dekoratorem `@pytest.mark.xfail(reason="Not implemented yet")`) wyszła na jaw niezwykle pouczająca pułapka typów w Pythonie:

1. **Dlaczego testy 1–9 przechodziły z `resource_id`, a 10. test (`test_releasing_small_part_of_slot_leaves_the_rest`) wybuchał?**
   - Metoda `ProjectAllocations.allocate` przyjmuje opakowany identyfikator domenowy **`resource_id: ResourceId`**, natomiast klasa wewnętrzna [`AllocatedCapability`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/allocated_capability.py#L9-L10) deklaruje w polu surowy typ **`resource_id: UUID`**!
   - Ponieważ `@dataclass` w Pythonie nie waliduje typów w runtime, przekazanie omyłkowo całego `resource_id` (`AllocatedCapability(resource_id, ...)`) zamiast **`resource_id.id`** działało po cichu w testach 1–9 (obiekt `ResourceId` jest niemutowalny i hashowalny, więc porównywał się sam ze sobą w zbiorze `set`).
   - Dopiero **10. test** ([`test_releasing_small_part_of_slot_leaves_the_rest`](file:///home/user/Pulpit/My/DDD/python/tests/smartschedule/allocation/test_allocations_to_project.py#L156-L185)) po wycięciu środkowej godziny z `FEB_1` jawnie sprawdza zawartość zbioru `allocations.allocations.all == {AllocatedCapability(self.ADMIN_ID.id, ...), ...}` — gdzie `self.ADMIN_ID.id` jest typu `UUID`, co przy obiekcie `ResourceId` w środku dawało `False`! Błąd ten natychmiast wyłapuje również `mypy --strict` z [`Makefile`](file:///home/user/Pulpit/My/DDD/python/Makefile#L4).
2. **Pułapka nadpisywania `event_id=UUID(int=0)` w zdarzeniach domenowych:**
   - Zdarzenia [`CapabilitiesAllocated`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/capabilities_allocated.py#L15) oraz [`CapabilityReleased`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/capability_released.py#L14) mają zdefiniowane pole `event_id: UUID = field(default_factory=uuid4)` (przy czym pierwsze ma `compare=False`, a drugie nie).
   - Przekazanie na sztywno `event_id=UUID(int=0)` przy konstruowaniu zdarzenia nadpisuje fabrykę `uuid4()` zerowym identyfikatorem `00000000-0000-0000-0000-000000000000`. Choć testy jednostkowe przejdą (bo czytają `event.event_id`), w systemie produkcyjnym każde zdarzenie miałoby identyczne ID, co **całkowicie zepsułoby deduplikację zdarzeń (*idempotent consumer* / *outbox*)**! Dlatego pole `event_id` należy zawsze pomijać w konstruktorze, pozwalając zadziałać `default_factory=uuid4`.
3. **Czystość kodu w `release()` względem oficjalnego tagu `project-allocations-done`:**
   - W oficjalnym rozwiązaniu na tagu `project-allocations-done` autorzy wpisali w `release()` warunek `if new_allocations == self.allocations:` bezpośrednio inline, zostawiając pod spodem **martwą, nieużywaną metodę** `def _nothing_released(self) -> bool: return False`. W naszej implementacji w [`project_allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L84-L99) konsekwentnie rozbudowaliśmy `def _nothing_released(self, new_allocations: Allocations) -> bool:` analogicznie do `_nothing_allocated`, zachowując pełną symetrię i *Intention-Revealing Interface*.

---

### 5.4. Odkrycie #4: Podmoduł finansowy `cashflow` jako tymczasowy CRUD i strażnik granic (`ArchitectureDependencyTest` / `tach.yml`)

Na zakończenie lekcji (slajdy 99–102, tag `cashflow`) autorzy zwracają uwagę na wymagania finansowe projektów:
- **Dlaczego `Cashflow` to CRUD mimo obiektowej ekspresji?** Projekty są rozliczane poza naszym systemem, a my zapisujemy jedynie notatkę o przychodach (`Income`) i kosztach (`Cost`), wyliczając zysk na żądanie (`earnings = self.income - self.cost` w `smartschedule/allocation/cashflow/cashflow.py`). Nie ma tu współbieżnej rywalizacji komend o niezmienniki, ale użycie Value Objectów (`Income`, `Cost`, `Earnings`) nadaje prostemu CRUD-owi czytelną ekspresję domenową.
- **Tymczasowa lokalizacja i obrona odwracalności decyzji testem architektonicznym:**
  Na tym etapie `cashflow` został umieszczony jako podpakiet wewnątrz modułu `allocation` (posługując się `ProjectAllocationsId`), co chwilowo sugeruje, że wyceniamy tylko alokacje — choć w przyszłości finanse zapewne obejmą projekty w każdej innej fazie i wywędrują jako niezależny moduł wyżej. Aby ta tymczasowa decyzja była łatwa do odwrócenia i nikt nie splątał finansów z resztą systemu:
  - w wersji Javowej (slajd 102) granic pilnuje test ArchUnit `ArchitectureDependencyTest` (`.layer("cashflow").definedBy("..allocation.cashflow..")` + `.whereLayer("cashflow").mayOnlyAccessLayers("allocation")`),
  - w repozytorium Pythona rolę automatycznego strażnika granic zależności między modułami pełni narzędzie **`tach`** skonfigurowane w pliku [`tach.yml`](file:///home/user/Pulpit/My/DDD/python/tach.yml) i uruchamiane w potoku jakości [`Makefile`](file:///home/user/Pulpit/My/DDD/python/Makefile#L6) komendą `tach check` — blokujące wszelkie nieautoryzowane importy między pakietami `smartschedule.*`.

---

## 6. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi)

1. **Jak działa „prosty test modelarza” na destylację jednostki spójności i o jakich 3 szczególnych przypadkach przypomina slajd 11?**
   $\rightarrow$ **Odpowiedź:** Test polega na sprawdzeniu komend parami (*każda z każdą*), które z nich mogą doprowadzić do wzajemnego konfliktu reguł i muszą się blokować, a które mogą działać równolegle. Należy przy tym pamiętać o trzech uwagach: **(1)** komenda może blokować się **sama ze sobą** (np. dwa równoległe wywołania `allocate` lub `release`), **(2)** blokowanie komendy samej ze sobą może **zależeć od jej parametrów** (ten sam zasób/umiejętność i slot w projekcie) oraz **(3)** dwie niezależne od siebie komendy (np. `define_slot` i `release`) mogą wpaść do jednej jednostki spójności na zasadzie **przechodniości**, ponieważ obie blokują się ze wspólną trzecią komendą (`allocate`).

2. **Jaki jest najsilniejszy argument za paradygmatem obiektowym przy implementacji agregatów i dlaczego zdyscyplinowany kod proceduralny na prywatnej tabeli rozwiązuje ten sam problem?**
   $\rightarrow$ **Odpowiedź:** Najmocniejszym argumentem za OOP (ważniejszym niż testowalność przy kilku regułach czy „bo tak wypada”) jest **komunikacja architektoniczna i model mentalny dla przyszłych programistów**: obiekty łączące stan z regułami manifestują istnienie granicy spójności, podczas gdy architektura `encje (tabele) + serwisy (skrypty)` zachęca do dopisywania nowych serwisów omijających reguły i rozsmarowujących stan po wielu tabelach. Jeżeli jednak programista proceduralny zamknie stan jednostki w **prywatnej tabeli/dokumencie niedostępnym dla żadnego innego serwisu**, atomowo wczytywanym, blokowanym i zapisywanym w całości, to rozwiązuje problem rywalizacji o zasoby **identycznie jak OOP** — oba podejścia dzieli wtedy jedynie lekki cukier syntaktyczny, ponieważ celem agregatu nie jest obiektowość, lecz **ukrycie stanu i reguł, prywatność blokowanego stanu oraz szybki, spójny odczyt z jak najmniejszej liczby miejsc**.

3. **Jakie atrybuty jakościowe i cechy procesu analizują Domain Drivers ZANIM wybiorą styl kodu dla agregatu?**
   $\rightarrow$ **Odpowiedź:** Ponieważ przy złym kształcie jednostki spójności styl kodu jest całkowicie drugorzędny, Domain Drivers najpierw badają: **(1) które komendy muszą się blokować**, uwzględniając **determinizm procesu biznesowego na osi czasu** (jeśli np. wymagania są definiowane w innej fazie/sesji niż późniejsze alokacje, naturalna sekwencyjność wyklucza konflikty), **(2) częstotliwość komend oraz ich skoki (*peaki*)** (np. 1000 wywołań dziennie skumulowanych w jednym 5-minutowym oknie grozi zatorami blokad) oraz **(3) minimalną ilość danych wciąganych z bazy do podjęcia decyzji**.

4. **Dlaczego dodanie pola `demands` do `ProjectAllocations` było świadomym pragmatyzmem, podczas gdy dodanie `addDescription` przez Brajana było błędem projektowym?**
   $\rightarrow$ **Odpowiedź:** Pole `demands`, choć niewymagane przez żaden warunek `if` w `allocate`/`release`, dało **konkretny zysk biznesowy** — pozwoliło temu samemu obiektowi natychmiast wyliczać brakujące zasoby (`missing_demands()`) przy bardzo rzadkiej komendzie edycji wymagań, małym rozmiarze kolekcji i łatwej możliwości późniejszego wydzielenia (świadome złamanie dogmatu CQS/CQRS). Natomiast Brajan wrzucił `addDescription` wyłącznie dlatego, że zobaczył tam walidację `if (!desc.valid())`, mimo że nie dzieli ona żadnego stanu z alokacjami, grozi spuchnięciem wiersza do dużego JSON-a/PDF-a spowalniającego każde blokowanie alokacji i nie przynosi żadnej korzyści względem trzymania opisu z boku.

5. **Jak należy rozumieć „rozmiar” agregatu, dlaczego 16 metod na 2 polach nie oznacza zbyt dużego agregatu i kiedy metryka kohezji ma sens?**
   $\rightarrow$ **Odpowiedź:** Rozmiar jednostki spójności **nie jest mierzony liczbą linii kodu (LOC) ani liczbą metod** — jeśli 16 różnych komend musi się wzajemnie blokować na 2 małych polach, agregat z 16 metodami ma idealny rozmiar. Prawdziwy rozmiar określają trzy pytania: **ile danych (w pamięci/bajtach) wciągamy z bazy do podjęcia decyzji, jak często to robimy i co przy tym blokujemy**. Z tego samego powodu **kohezja** (jak wiele pól jest używanych przez jak wiele metod) jest świetną metryką **wydajnościową dla agregatów** (chroni przed wciąganiem i blokowaniem zbędnych danych), ale jest bezużyteczna w CRUD-ach (`planning.Project`) oraz we wzorcu Fasady.

6. **Dlaczego Domain Drivers krytykują popularną definicję „Agregat = graf obiektów z korzeniem” i jak łączy się to z *Blue Bookiem* Erica Evansa (`[p. 89–97]`)?**
   $\rightarrow$ **Odpowiedź:** Określenie „graf obiektów” sugeruje mnogość klas i podsuwa programistom fałszywy cel agregowania wielu obiektów, co prowadzi do budowania zbyt dużych jednostek blokowania; w rzeczywistości **celem agregatu jest agregacja reguł** (by to, co musi być spójne, blokowało się wzajemnie, a reszta działała równolegle), natomiast graf obiektów jest jedynie **konsekwencją** użycia OOP (czasem cały agregat to licznik i status). Jest to w pełni spójne z istotą wywodu Evansa na `[p. 90]`, który definiując `AGGREGATE` jako klaster obiektów traktowany jako jednostka zmian danych i chroniony przez `Aggregate Root`, wskazywał na konieczność badania częstotliwości zmian i rozluźniania punktów wysokiej kontencji.

7. **Jak w Pythonowym `ProjectAllocations` niemutowalny Value Object `Allocations` oraz `AllocatedCapability` współpracują przy sprawdzaniu reguł bez efektów ubocznych?**
   $\rightarrow$ **Odpowiedź:** `AllocatedCapability` jest niemutowalnym `@dataclass(frozen=True)` reprezentującym trójkę `(resource_id: UUID, capability: Capability, time_slot: TimeSlot)` z lokalnym identyfikatorem `allocated_capability_id` wykluczonym z porównań (`compare=False`), dzięki czemu `set[AllocatedCapability]` automatycznie rozpoznaje duplikaty po wartości trójki. Z kolei `Allocations` realizuje wzorce *Side-Effect-Free Functions* i *Closure of Operations* (`[p. 175–178, 190–191]`): wywołanie `new_allocations = self.allocations.add(...)` (oraz `remove(...)`) tworzy nowy obiekt „przymiarki” bez mutowania `self.allocations`, pozwalając czysto zweryfikować warunki `_nothing_allocated(new_allocations)` (`new_allocations == self.allocations`) i `_within_project_time_slot(requested_slot)` przed atomowym przypisaniem `self.allocations = new_allocations` i zwróceniem zdarzenia domenowego z nowym `uuid4()`.
