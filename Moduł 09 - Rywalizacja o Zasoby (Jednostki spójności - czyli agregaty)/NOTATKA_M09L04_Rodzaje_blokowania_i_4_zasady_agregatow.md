# M09L04 – Rywalizacja o zasoby – Rodzaje blokowania i dlaczego 4 zasady projektowania agregatów to w praktyce jedna?

- **Moduł:** 09 – Rywalizacja o Zasoby (Jednostki spójności - czyli agregaty) (`M09L04`)
- **Prezentacja:** [`DD_M09L04_prezentacja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L04_prezentacja.pdf)
- **Transkrypcja:** [`DD_M09L04_transkrypcja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L04_transkrypcja.pdf) / [`DD_M09_transkrypcje.md`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09_transkrypcje.md#L89-L124)
- **Nagranie audio:** [`DD_M09L04.mp3`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L04.mp3)
- **Mapa szkolenia:** [`DD_DomainDrivers_mapa.png`](file:///home/user/Pulpit/My/DDD/DD_DomainDrivers_mapa.png)
- **Powiązany kod (`SmartSchedule`):**
  - Odwołanie do innego zasobu wyłącznie przez identyfikator (`ResourceId`) w agregacie alokacji: [`project_allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L57-L76), [`resource_id.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/resource_id.py)
  - Przykład optymistycznej kontroli wersji wiersza (`version_id_col`) w SQLAlchemy: [`project.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project.py#L23-L34)

> **Złota myśl do zeszytu:** Wszystkie cztery książkowe zasady projektowania agregatów sprowadzają się w praktyce do **jednej nadrzędnej reguły fizyki współbieżności: *„Nie poszerzaj jednostki blokowania (agregatu), jeśli nie musisz”*** — a zrozumienie stojącego za nią kompromisu między spójnością natychmiastową a skalowalnością mówi nam dokładnie, kiedy wolno te zasady pragmatycznie lub bezkosztowo złamać.

> **Cel lekcji w pigułce:** Odcinek łączy dwa wymiary inżynierii jednostek spójności: **(1) jak szeroka jest nasza jednostka blokowania** oraz **(2) jakimi mechanizmami technicznymi egzekwujemy tę blokadę** (pesymistycznie, optymistycznie lub reaktywnie przez kompensację/Sagę). Przechodząc od przykładu wspólnej transakcji biznesowej `Employee` + `ProjectAllocations` do czterech klasycznych przykazań projektowania agregatów, lekcja udowadnia, że granice klas w kodzie nie równają się granicom blokowania w bazie danych, a znajomość korzenia każdej zasady uwalnia architekta od dogmatycznego puryzmu.

---

## 1. Po co w ogóle projektujemy jednostki spójności? Ekspres do kawy vs chaos per tabela (Slajdy 2–5)

W projektowaniu agregatów nie chodzi o elegancję diagramów UML, lecz o rozwiązanie fundamentalnego napięcia pomiędzy **spójnością biznesową** a **skalowalnością współbieżnego systemu**: *blokować dokładnie to, co blokować musimy, i nie blokować niczego, czego blokować nie musimy*.

Wyobraźmy sobie dwa skrajne bieguny oraz złoty środek, którego szukamy w DDD:

```mermaid
flowchart LR
    subgraph S1["Skrajność 1: Serializacja całej bazy ('Ekspres do kawy')"]
        direction TB
        A1["Jeden globalny lock na cały system"]
        A2["✅ Zero konfliktów i 100% spójności"]
        A3["❌ Tragiczna skalowalność: wszyscy czekają w jednej kolejce"]
        A1 --- A2 --- A3
    end

    subgraph S2["Złoty środek DDD: Jednostki spójności (Agregaty)"]
        direction TB
        B1["Dużo niezależnych, małych — ale NIE za małych! — jednostek"]
        B2["✅ Chronione wieloobiektowe niezmienniki"]
        B3["✅ Wysoka równoległość niezależnych komend"]
        B1 --- B2 --- B3
    end

    subgraph S3["Skrajność 2: Naiwne blokowanie per tabela / wiersz"]
        direction TB
        C1["Każda tabela żyje osobno bez wspólnej granicy"]
        C2["✅ Świetna przepustowość techniczna"]
        C3["❌ Ryzyko złamania reguł (Write Skew) i strat finansowych!"]
        C1 --- C2 --- C3
    end

    S1 -->|"Zbyt szeroka blokada"| S2
    S3 -->|"Zbyt wąska blokada"| S2

    style S1 fill:#f8d7da,stroke:#dc3545,stroke-width:2px,color:#000
    style S2 fill:#d1e7dd,stroke:#198754,stroke-width:2px,color:#000
    style S3 fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
```

1. **Biegun 1 — Globalna serializacja („Ekspres do kawy”):** Gdybyśmy blokowali całą bazę danych na czas każdej operacji, konflikty stałyby się fizycznie niemożliwe, ale cały system zamieniłby się w biurowy ekspres do kawy — obsługujemy jednego klienta naraz, a reszta stoi w kolejce.
2. **Biegun 2 — Blokowanie wyłącznie pojedynczych tabel/rekordów bez granic domenowych:** System obsługuje mnóstwo żądań równolegle, ale wątki wchodzą sobie w paradę na regułach rozpiętych między różnymi danymi, co kończy się złamaniem niezmienników i realnymi stratami finansowymi.
3. **Cel modelarza DDD:** Wydzielić **dużo niezależnych, małych — ale nie za małych! — jednostek spójności**, a następnie świadomie zawęzić stożek możliwości dla technicznego mechanizmu obsługi rywalizacji wewnątrz i pomiędzy nimi.

---

## 2. Trzy sposoby obsługi rywalizacji o zasoby (Slajdy 6–18)

Gdy wiemy już, *co* stanowi naszą jednostkę rywalizacji, mamy skończoną paletę **trzech podejść** do obsłużenia konfliktów współbieżnych pisarzy: dwa **proaktywne** (faktyczne blokowanie: pesymistyczne i optymistyczne) oraz jedno **reaktywne** (kompensacja po fakcie).

### 2.1. Mechanika i kod ze slajdów (Slajdy 7–18)

````carousel
```sql
-- 1. BLOKOWANIE PESYMISTYCZNE (Slajdy 11–12)
-- W kodzie aplikacji (pojedyncza instancja / proces):
-- C#:   lock (myObject) { /* Critical section code */ }
-- Java: synchronized (myObject) { /* Critical section code */ }
-- PHP:  $lock = fopen("lockfile.txt", "r+"); flock($lock, LOCK_EX);

-- W relacyjnej bazie danych (działa między wieloma instancjami backendu!):
SELECT * FROM schedule
WHERE schedule_id = 'your_schedule_id'
FOR UPDATE;
```
<!-- slide -->
```java
// 2. BLOKOWANIE OPTYMISTYCZNE w cyklu read-modify-save (Slajd 17)
// Tabela schedule: schedule_id, schedule_in_json, version
// Stan początkowy wiersza: id=1, schedule_in_json=json, version=0

Schedule scheduleThread1 = database.find(1); // Thread 1 wczytuje version = 0
Schedule scheduleThread2 = database.find(1); // Thread 2 "w tym samym czasie" wczytuje version = 0

scheduleThread1.addStage(); // Modyfikacja w Thread 1 (schedule_in_json = stage_a)
database.saveBumpingVersion(scheduleThread1);
// UPDATE schedule SET schedule_in_json = stage_a, version = 1
// WHERE schedule_id = 1 AND version = 0;  --> SUKCES (zaktualizowano 1 wiersz)

scheduleThread2.addStage(); // Modyfikacja w Thread 2 (schedule_in_json = stage_b)
database.saveBumpingVersion(scheduleThread2);
// UPDATE schedule SET schedule_in_json = stage_b, version = 1
// WHERE schedule_id = 1 AND version = 0;  --> BŁĄD! (0 wierszy — w bazie jest już version = 1)
```
<!-- slide -->
```text
3. KOMPENSACJA / SAGA (Slajd 18 + Transkrypcja)
- Technicznie NIE jest to blokowanie, lecz REAKCJA NA NIESPÓJNOŚĆ po fakcie.
- Dopuszczamy do równoległych zmian, przejściowego konfliktu i chwilowego złamania reguły.
- Gdy kolejny krok procesu wykryje naruszenie (np. 6. alokację pracownika), uruchamiamy
  transakcję kompensującą (wzorzec Saga), która wycofuje skutki biznesowe (np. zwalnia zasób).
```
````

### 2.2. Tabela porównawcza trzech strategii obsługi rywalizacji

| Wymiar porównania | 1. Blokowanie pesymistyczne | 2. Blokowanie optymistyczne | 3. Kompensacja (wzorzec Saga) |
| :--- | :--- | :--- | :--- |
| **Filozofia działania** | **Proaktywna („Nie wpuszczę Cię”):** zakładam, że na pewno ktoś inny chce zmienić te same dane w tej samej chwili — pozostali czekają w kolejce po locka. | **Proaktywna („Wpuszczę Cię, sprawdzę na wyjściu”):** każdy swobodnie czyta i liczy zmianę, ale przy `COMMIT`/`UPDATE` sprawdzamy, czy byliśmy przy zasobie sami. | **Reaktywna („Naprawię po fakcie”):** nie zakładamy wspólnej blokady; pozwalamy na chwilową niespójność i korygujemy ją akcją odwrotną. |
| **Mechanizm techniczny** | `SELECT ... FOR UPDATE` w RDBMS (lub `lock` / `synchronized` / `flock` w obrębie jednego węzła). | Kolumna `version` w cyklu `read-modify-save` (`WHERE version = old_ver`) albo wbudowane w silnik bazy **MVCC** na odpowiednim poziomie izolacji. | Osobny mechanizm orkiestracji/choreografii zdarzeń (**Saga**) wywołujący komendy kompensujące. |
| **Model spójności** | **Atomowość i spójność transakcyjna (natychmiastowa).** | **Atomowość i spójność transakcyjna (natychmiastowa).** | **Spójność końcowa (*Eventual Consistency*).** |
| **Kiedy wybierać?** | **Duże ryzyko konfliktu** (wysokie obciążenie tego samego gorącego zasobu — lepik kolejki jest tańszy niż ciągłe wywalanie i powtarzanie pracy). | **Małe ryzyko konfliktu** — **wystarcza w większości aplikacji biznesowych!** | Systemy rozproszone (brak wspólnej transakcji ACID) lub ekstremalne wymagania na dostępność zapisu. |
| **Główny koszt i pułapki** | Kolejkowanie wątków, ryzyko zakleszczeń (*deadlocks*) oraz **eskalacja blokad w RDBMS** (silnik bazy może samoczynnie podnieść blokadę z wiersza na całą stronę pamięci lub całą tabelę!). | **Koszt błędu i ponowienia operacji (*retry*):** przegrany wątek wykonał już całą logikę na darmo i musi obsłużyć wyjątek (`OptimisticLockException`). | Wysoka złożoność implementacyjna oraz **ryzyko katastrofalnej decyzji biznesowej podjętej w oknie desynchronizacji**! |

> [!CAUTION]
> **Ciche zagrożenie kompensacji: Równoległy czytelnik w oknie desynchronizacji!**
> Sławek zwraca uwagę na niezwykle groźną sytuację biznesową, o której często zapomina się podczas burzy mózgów nad Sagami: nawet jeśli nasz mechanizm kompensacji działa bezbłędnie i po 200 milisekundach sam wykryje oraz cofnie nadmiarową 6. alokację lub błędne saldo, **dokładnie w środku tego 200-milisekundowego okna między transakcją `T1` a kompensacją `T2` do bazy może zajrzeć trzeci, czysto odczytowy proces** (np. dyrektor finansowy lub automatyczny moduł wypłat) i na podstawie chwilowo nieprawdziwych danych **podjąć nieodwracalną decyzję finansową**! Wybór kompensacji zawsze wymaga głębokiego zrozumienia domeny biznesowej, a nie tylko atrybutów technicznych.

---

## 3. Transakcja biznesowa vs transakcja techniczna i fizyka RDBMS (Slajdy 19–33)

Aby pokazać różnicę między granicą klasy w kodzie a granicą blokowania w bazie danych, przeanalizujmy eksperyment myślowy ze **slajdów 20–33**. Dodajemy wyimaginowane wymaganie biznesowe: **pracownik może być zaalokowany maksymalnie do 5 projektów** (`MAX_PROJECT_ALLOCATION = 5`), a licznik `projectAllocationCounter` umieszczamy w klasie i tabeli `Employee`:

```java
// Slajdy 20–21: Dwa osobne obiekty (i dwie tabele), ale JEDNA transakcja biznesowa!
class Employee {
    private int projectAllocationCounter;
    private static final int MAX_PROJECT_ALLOCATION = 5;

    boolean allocateProject() {
        if (projectAllocationCounter < MAX_PROJECT_ALLOCATION) {
            projectAllocationCounter++;
            return true;
        } else {
            return false;
        }
    }
}

class ProjectAllocations {
    ProjectAllocations allocate(ResourceId resourceId, Capability capability,
                                TimeSlot requestedSlot, Instant when) {
        return new ProjectAllocations(.., allocations.add(allocatedCapabilityId), ..);
    }
}
```

Biznesowo zmiana `ProjectAllocations` oraz podbicie licznika w `Employee` tworzą jedną **transakcję biznesową**. Jak przełożyć ją na **transakcję techniczną** (slajd 22)? Mamy dwie drogi (slajdy 24–30):

| Kryterium (Slajd 30) | Opcja 1: Jedna wspólna transakcja techniczna (**Spójność natychmiastowa**) | Opcja 2: Dwie osobne transakcje techniczne + Saga (**Spójność końcowa**) |
| :--- | :--- | :--- |
| **Gwarancje i okno desynchronizacji** | **Brak okna desynchronizacji** — nie ma fizycznej szansy zaalokować pracownika po raz szósty (pełna atomowość). | **Istnieje okno desynchronizacji** — wyścig może chwilowo wpuścić 6. alokację, którą druga transakcja wykryje i cofnie kompensacją. |
| **Skalowalność** | **Mniejsza skalowalność** — blokujemy razem tabelę alokacji i wiersz pracownika. | **Większa skalowalność** — brak szerokiej blokady między tabelami. |
| **Trudność implementacji** | **Łatwiejsza w implementacji** (jedna transakcja bazodanowa ACID). | **Trudniejsza w implementacji** (zdarzenia, Outbox, obsługa powtórzeń i kompensacji). |
| **Ile mamy jednostek blokowania?** | **JEDNĄ szeroką jednostkę blokowania** (mimo że w kodzie napisaliśmy dwie osobne klasy!). | **DWIE niezależne jednostki blokowania** (`ProjectAllocations` oraz `Employee`). |

Prowadzi to do jednej z najważniejszych prawd architektonicznych całego kursu (**slajd 33**):

> [!IMPORTANT]
> **Fundamentalna zasada ze slajdu 33:**
> **„Granice obiektów (które często odpowiadają granicom tabel/dokumentów) nie muszą równać się granicy blokowania.”**
> Jeżeli w kodzie masz dwa pięknie odseparowane obiekty `Employee` oraz `ProjectAllocations`, ale modyfikujesz je i blokujesz wewnątrz **jednej transakcji bazodanowej**, to technicznie z dwóch małych obiektów właśnie zrobiłeś **JEDNĄ dużą jednostkę blokowania (jeden agregat)**!

---

### 3.1. Deep-Dive z Pytania 2 quizu (`5/5 — 100%`): Dlaczego w RDBMS nie ma blokad per kolumna (*column-level lock*)?

W Opcji 1 powyżej Sławek zauważa: *„Być może ktoś zmienia teraz jakieś inne dane pracownika, które nie wpływają na alokacje. Ale mimo że nie wpływają, to te transakcje teraz będą się konfliktować.”* Podczas quizu rozłożyliśmy na czynniki pierwsze **fizyczną przyczynę tego zjawiska w relacyjnych bazach danych (RDBMS)**:

1. **Najmniejszą jednostką blokady w RDBMS jest CAŁY WIERSZ (*row-level lock*), nigdy pojedyncza kolumna!**
   - Żadna popularna relacyjna baza danych (PostgreSQL, MySQL/InnoDB, Oracle, SQL Server) **nie posiada mechanizmu blokowania pojedynczej komórki/kolumny** w oderwaniu od reszty rekordu.
   - **Przy blokowaniu pesymistycznym (`SELECT ... FOR UPDATE`):** silnik bazy zakłada wyłączną blokadę (`X-lock` / tuple lock) na **całym wierszu** w tabeli `employees`. Jeśli w tym samym ułamku sekundy dział HR wywołuje zupełnie niewinną operację kadrową (np. korektę nazwiska `changeName()`, aktualizację adresu zamieszkania czy zmianę kompetencji `changeSkillSet()`), jego `UPDATE employees SET last_name = ... WHERE id = ...` musi czekać na zwolnienie blokady założonej przez proces alokacji projektu!
   - **Przy blokowaniu optymistycznym (`version`):** kolumna `version` (dokładnie taka jak `_version` w [`planning/project.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project.py#L23-L34)) jest **wspólna dla całego wiersza**. Gdy dział HR zapisze zmianę nazwiska i podbije wersję wiersza `employees` z `version = 4` na `version = 5`, równoległa transakcja alokacji projektowej — choć dotykała wyłącznie kolumny `project_allocation_counter`! — wykona `UPDATE employees SET project_allocation_counter = 3, version = 5 WHERE id = ... AND version = 4`, zaktualizuje `0` wierszy i **wywali się z błędem `OptimisticLockException` (`StaleDataError`)**!

2. **Jak wyeliminować tę fałszywą kolizję, jeśli spójność natychmiastowa limitu 5 alokacji nadal jest wymagana?**
   - Skoro fizyczną granicą blokady w RDBMS jest wiersz, to aby odseparować kadrowe zmiany danych osobowych `Employee` od rywalizacji o limit alokacji, musimy **wydzielić sam licznik `projectAllocationCounter` (wraz z `employee_id` i własnym `version`) do osobnej tabeli / osobnego mikromodelu** (np. `EmployeeAllocationLimit` / `AllocatableEmployee`), zamiast trzymać go w jednym szerokim wierszu z danymi HR!

---

## 4. Dlaczego 4 zasady projektowania agregatów to w praktyce JEDNA? (Slajdy 34–56)

W literaturze DDD (szczególnie za sprawą esejów Vaughna Vernona) funkcjonują **cztery kanoniczne zasady projektowania agregatów** (slajd 35):
1. **Modeluj prawdziwe niezmienniki w granicach spójności.**
2. **Projektuj małe agregaty.**
3. **Nie zmieniaj wielu agregatów w jednej transakcji — stosuj spójność końcową poza granicami.**
4. **W agregacie odwołuj się do innych agregatów tylko przez referencję (identyfikator).**

Autorzy *Domain Drivers* zadają na **slajdach 36–38** kluczowe pytanie inżynierskie: *„Kiedy mogę złamać zasadę? **Kiedy wiem, z czego wynika.**”* Wszystkie cztery powyższe reguły nie są niezależnymi przykazaniami wyrytymi w kamieniu — każda z nich jest bezpośrednim wnioskiem z **jednej nadrzędnej zasady**:

> ### 🎯 Zasada Nadrzędna (Slajdy 38, 44, 48):
> **„Nie poszerzaj jednostki blokowania (agregatu), jeśli nie musisz.”**
> *(Blokuj dokładnie tyle, ile musisz dla zachowania prawdziwego niezmiennika — i ani jednego pola, wiersza czy obiektu więcej!)*

```mermaid
flowchart TD
    ROOT["🎯 ZASADA NADRZĘDNA:<br/>Nie poszerzaj jednostki blokowania (agregatu), jeśli nie musisz!"]

    R1["Zasada 1: Modeluj tylko prawdziwe niezmienniki<br/>(Wyrzuć komendy i pola bez wspólnych 'if-ów' natychmiastowych,<br/>np. addDescription() Brajana — nie rozszerzaj locka o obce dane)"]
    R2["Zasada 2: Projektuj małe agregaty<br/>(Agregat = jednostka blokowania;<br/>mały agregat = wąski lock i wysoka współbieżność)"]
    R3["Zasada 3: Zmieniaj 1 agregat w transakcji / Spójność końcowa<br/>(Spinać 2 agregaty jedną transakcją ACID = skleić je w 1 szeroki lock;<br/>ale poznaj pragmatyczne złamanie i 2 czyste wyjątki kreacji!)"]
    R4["Zasada 4: Odwołuj się do innych agregatów tylko przez ID<br/>(Pole List&lt;Employee&gt; lub parametr Employee wciąga obcy agregat<br/>pod nasz lock i blokuje niezależne changeName() / changeSkillSet())"]

    ROOT --> R1
    ROOT --> R2
    ROOT --> R3
    ROOT --> R4
    R4 -.->|"Gdy niezmiennik między nimi naprawdę jest krytyczny<br/>(Slajd 56 — domknięcie pętli!)"| R1

    style ROOT fill:#212529,stroke:#f8f9fa,stroke-width:2.5px,color:#fff
    style R1 fill:#cfe2ff,stroke:#0d6efd,stroke-width:2px,color:#000
    style R2 fill:#d1e7dd,stroke:#198754,stroke-width:2px,color:#000
    style R3 fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
    style R4 fill:#f8d7da,stroke:#dc3545,stroke-width:2px,color:#000
```

Prześledźmy szczegółowo wszystkie cztery gałęzie powyższego drzewa wraz z ich wyjątkami:

---

### 4.1. Zasada 1 i Zasada 2: Prawdziwe niezmienniki i małe agregaty (Slajdy 39–46)

- **Zasada 1 — *Modeluj prawdziwe niezmienniki w granicach spójności* (slajdy 39–43):**
  - „Prawdziwy niezmiennik” to warunek biznesowy (`if`), który **musi być sprawdzony natychmiastowo** na współbieżnie mutowanym stanie.
  - Spójrzmy na antywzorzec ze **slajdów 40–41** (nawiązujący do kodu Brajana z `M09L02`): wewnątrz klasy `ProjectAllocations` obok `addResource`, `removeResource` i `defineSlot` pojawia się metoda `void addDescription(Description desc)` sprawdzająca jedynie lokalne `if (!desc.valid())`.
  - Opis projektu nie bierze udziału w żadnym niezmienniku alokacyjnym! Wciągnięcie go do tego samego agregatu (lub wciągnięcie `demands` bez świadomej kalkulacji kompromisu) **sztucznie poszerza jednostkę blokowania**: edycja literówki w opisie projektu zaczyna podbijać `version` / blokować wiersz `project_allocations` i wywalać równoległe alokacje zasobów. (Jeśli natomiast robimy to **świadomie**, jak z `demands` w `M09L02`, wiedząc że komenda wpada rzadko, a zyskujemy proste wyliczenie `missing_demands()` — wiemy dokładnie, jaką cenę płacimy!).
- **Zasada 2 — *Projektuj małe agregaty* (slajdy 45–46):**
  - Skoro `Agregat = Jednostka blokowania`, to postulat „projektuj małe agregaty” jest dosłownym przeformułowaniem zasady nadrzędnej: im mniej danych i niepowiązanych komend zamkniemy pod jednym kluczem blokady, tym mniejsze prawdopodobieństwo fałszywych kolizji.

---

### 4.2. Zasada 3: Jeden agregat w transakcji, pragmatyzm `Outboxa` oraz 2 czyste wyjątki kreacji (Slajdy 47–51)

Zasada *„Nie zmieniaj wielu agregatów w jednej transakcji — a jeśli musisz zmienić więcej niż jeden, użyj spójności końcowej”* wynika wprost ze slajdu 33: objęcie dwóch agregatów wspólną transakcją bazodanową **skleja je na czas tego zapisu w jedną szerszą jednostkę blokowania**.

Rozumiejąc ten korzeń, odkrywamy **trzy sytuacje**, w których od tej zasady możemy (lub wręcz powinniśmy!) odejść:

1. **Świadome, pragmatyczne złamanie zasady (gdy kontencja jest znikoma, a `Outbox` byłby armatą na wróbla):**
   - Wdrożenie prawdziwej spójności końcowej jest kosztowne inżyniersko — wymaga niezawodnej publikacji zdarzeń (np. wzorca **Transactional Outbox**), obsługi idempotentności konsumentów, monitoringu opóźnień i ewentualnej kompensacji.
   - Jeżeli dany proces zmienia dwa agregaty **bardzo rzadko** (np. raz dziennie lub w oknie administracyjnym) i wiemy z analizy ruchu, że prawdopodobieństwo zablokowania innych procesów jest bliskie zeru, **pragmatyczne zapięcie obu zmian w jednej zwykłej transakcji ACID** oszczędza zespołowi ogromnej złożoności infrastrukturalnej bez realnej szkody dla skalowalności!
   - *Ostrzeżenie heurystyczne:* Jeśli jednak łapiesz się na tym, że **ciągle, w co drugim przypadku użycia**, zmieniasz te same dwa agregaty w jednej transakcji — to sygnał alarmowy, że po prostu źle wyznaczyłeś granice jednostek spójności!

2. **Czysty wyjątek nr 1 — Batchowe tworzenie nowych agregatów w jednej transakcji (Slajd 51):**
   - Słowo „zmiana” obejmuje w bazie danych zarówno `UPDATE`, jak i `INSERT` (utworzenie bytu). Gdy w jednej transakcji tworzymy wsadowo np. 50 nowych agregatów (np. inicjalizując puste alokacje lub pule zasobów dla nowego harmonogramu), **technicznie zapisujemy wiele agregatów w jednej transakcji, ale w ogóle NIE poszerzamy jednostki blokowania!**
   - **Dlaczego?** Ponieważ te agregaty jeszcze chwilę temu **nie istniały** — żaden inny równoległy wątek w systemie nie zna ich identyfikatorów i nie może w tej chwili na nich pracować, więc nie ma się na czym zablokować!

3. **Czysty wyjątek nr 2 — Zmiana istniejącego agregatu tworząca drugi, nowy agregat:**
   - Gdy mutacja Agregatu A w ramach tej samej transakcji powołuje do życia zupełnie nowy Agregat B, jednostka blokowania obejmuje wyłącznie Agregat A — nowo narodzony Agregat B nie ma jeszcze żadnych współbieżnych klientów, więc dopisanie go w tym samym `COMMIT`-cie nikogo dodatkowo nie przyblokuje.

> [!WARNING]
> **Kluczowe zastrzeżenie do obu wyjątków kreacji (kiedy `INSERT` JEDNAK wymaga szerszej blokady!):**
> Sławek dodaje bardzo ważny warunek brzegowy: tworzenie nowych agregatów w jednej transakcji nie poszerza blokowania **tylko wtedy, gdy samo powoływanie ich do życia nie podlega globalnej regule limitującej ich liczbę lub unikalność!** Jeśli w domenie obowiązuje reguła typu *„w ramach konta klienta może istnieć maksymalnie 10 aktywnych projektów”*, to dwa równoległe procesy wykonujące czyste `INSERT`-y bez wspólnej blokady na nadrzędnym strażniku limitu mogłyby jednocześnie utworzyć 10. i 11. projekt (klasyczny *Phantom Read* / *Write Skew* na insercie!).

---

### 4.3. Zasada 4: Odwołuj się do innych agregatów tylko przez identyfikator — pole vs parametr metody i pętla do Zasady 1 (Slajdy 52–56)

Ostatnia z czterech zasad mówi: *jeden agregat nie powinien trzymać bezpośredniej referencji obiektowej do drugiego agregatu — powinien posługiwać się wyłącznie jego identyfikatorem* (dokładnie tak jak [`ProjectAllocations.allocate(self, resource_id: ResourceId, ...)`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L57-L63) w `SmartSchedule` przyjmuje lekki Value Object [`ResourceId`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/resource_id.py), a nie encję `Employee`!).

Prześledźmy trzystopniową gradację na **slajdach 52–56**:

````carousel
```java
// KROK 1 (Slajdy 52–54): ANTYWZORZEC — Drugi agregat jako POLE pierwszego agregatu
// aggregate 1
class ProjectAllocations {
    private List<Employee> allocations; // ❌ Twarde zagnieżdżenie pełnych agregatów Employee!
    // ..
}

// aggregate 2
class Employee {
    // ..
    void changeName() {}
    void changeSkillSet() {}
}
// Skutek: Każde zablokowanie nadrzędnego ProjectAllocations (nawet gdy nie dotykamy żadnego
// pracownika!) automatycznie wciąga w zakres blokady zagnieżdżone obiekty Employee.
// Niezależne komendy changeName() i changeSkillSet() zaczynają się niepotrzebnie blokować!
```
<!-- slide -->
```java
// KROK 2 (Slajd 55): SUBTELNA PUŁAPKA — Pole ma już tylko ResourceId, ale PARAMETR metody bierze Employee!
class ProjectAllocations {
    private List<ResourceId> allocations; // ✅ W polu trzymamy już tylko lekkie ID!

    void allocate(Employee employee) {    // ⚠️ Ale w parametrze przekazaliśmy żywą encję Employee!
        // there is a temptation to change employee state here
        // which results in more contention
        // if we need just an id, we can just pass the id as a parameter
        allocations.add(employee.id());
    }
}
// Skutek: Nie sklejamy agregatów trwale w schemacie bazy, ALE:
// 1) Załadowaliśmy Employee w tej samej sesji ORM / transakcji.
// 2) Rodzi się ogromna pokusa, by wewnątrz allocate() wywołać mutację na employee (np. employee.markAllocated()).
// 3) Jeśli zmienimy jego stan (lub ORM założy blokadę), znów poszerzamy jednostkę blokowania mniejszego
//    agregatu Employee o metodę allocate() i wchodzimy w konflikt z równoległym changeName()!
```
<!-- slide -->
```text
KROK 3 (Slajd 56): DOMKNIĘCIE PĘTLI DO ZASADY 1!
Co jeśli programista broni się argumentem:
„Ale ja MUSZĘ przekazać tu obiekt Employee i zablokować go razem z ProjectAllocations,
 bo mam KRYTYCZNY niezmiennik biznesowy rozpięty na obu tych obiektach, który nie może być złamany!”?

Odpowiedź Domain Drivers (Slajd 56 -> powrót do „Modeluj prawdziwe niezmienniki w granicach spójności”):
Jeśli naprawdę istnieje między nimi twardy, natychmiastowy niezmiennik, to NIE są to dwa osobne
agregaty przekazywane sobie w parametrze — zgodnie z Zasadą 1 powinniśmy świadomie zamodelować
właściwy wycinek tych danych jako JEDEN wspólny agregat!
```
````

---

## 5. Most do *Blue Booka* Erica Evansa (`evans-ddd-kb`)

Lekcja `M09L04` zamyka i krystalizuje ponad dwudziestoletnią ewolucję myślenia o granicach transakcyjnych w społeczności Domain-Driven Design — od rozdziału 6 *Blue Booka* (2003), przez doprecyzowania Vaughna Vernona (2011–2013), aż po pierwszą zasadę fizyki blokowania w *Domain Drivers*:

1. **Napięcie sił w `AGGREGATES` (`[p. 89–90]`) — „Ekspres do kawy” u samego źródła wzorca:**
   - Metafora biurowego ekspresu do kawy z początku wykładu Sławka jest bezpośrednim odpowiednikiem aleksandryjskiego sformułowania sił otwierającego wzorzec `AGGREGATES` u Erica Evansa na **`[p. 89]`**:
     > *„Invariants need to be maintained that apply to closely related groups of objects, not just discrete objects. **Yet cautious locking schemes cause multiple users to interfere pointlessly with each other and make a system unusable.**”* (`[p. 89]`)
   - Na kolejnej stronie (**`[p. 90]`**) Evans definiuje dokładny kierunek szukania złotego środka:
     > *„We need find a model that **leaves high-contention points looser, and strict invariants tighter**.”* (`[p. 90]`)
   - Doskonałą ilustracją tej zasady w *Blue Booku* jest studium przypadku `PurchaseOrder` (`[p. 93–97]`): pozycje `LineItem` zostają wciągnięte pod wspólny lock korzenia `PurchaseOrder` (aby George i Amanda nie przekroczyli równolegle limitu `$1,000` do `$1,100` na `[p. 94]`), natomiast wysoko kontencyjny katalog części `Part` (odpowiednik współdzielonego `Employee` na slajdach 52–54!) **zostaje wypchnięty poza granicę blokowania zamówienia**, bo blokowanie `Part` przy edycji zamówienia paraliżowało pracę innych kupców dodających puzony i skrzypce do własnych zamówień (`[p. 95–96]`)!

2. **Spójność natychmiastowa wewnątrz agregatu vs spójność w czasie poza jego granicą (`[p. 91]`):**
   - Zasada 3 omawiana na slajdach 47–50 została sformułowana przez Evansa na **`[p. 91]`** na długo przed ukuciem nowoczesnego terminu *Eventual Consistency*:
     > *„Any rule that spans AGGREGATES will not be expected to be always up to date. **Through event processing, batch processing, or other update mechanisms, other dependencies can be resolved within some specified time.** But the invariants applied within an AGGREGATE will be enforced with the completion of each transaction.”* (`[p. 91]`)

3. **Historyczna oś ewolucji: Referencja obiektowa u Evansa (`[p. 91–92]`) $\rightarrow$ 4 reguły Vaughna Vernona $\rightarrow$ 1 zasada nadrzędna Domain Drivers:**
   - Warto odnotować bardzo ciekawy szczegół historyczny! W oryginalnym systemie Davida Siegela opisanym przez Evansa w 2003 r. obiekty wewnętrzne były chronione przed referencjami spoza agregatu, ale **wskazywanie na obcy korzeń za pomocą zwykłej referencji obiektowej było jeszcze formalnie dozwolone**:
     > *„Objects within the AGGREGATE can hold references to other AGGREGATE roots.”* (`[p. 92]`, a na diagramie `Figure 6.2 [p. 91]` `Car` wskazuje bezpośrednio na osobny korzeń `Engine`).
   - Dopiero lata praktyki produkcyjnej z mapowaniem obiektowo-relacyjnym (Hibernate / JPA / EF / SQLAlchemy) pokazały, że trzymanie bezpośrednich wskaźników obiektowych do obcych `Aggregate Roots` kusi programistów do nawigowania i mutowania kilku agregatów w jednej transakcji oraz powoduje niekontrolowane zaciąganie i blokowanie grafów tabel. Dlatego **Vaughn Vernon** w słynnej serii *Effective Aggregate Design* (2011) oraz w *Red Booku* (*Implementing Domain-Driven Design*, 2013) skodyfikował **4 praktyczne reguły projektowania agregatów** (dokładnie te ze slajdu 35!), zaostrzając regułę Evansa do **referencji wyłącznie przez identyfikator (`ResourceId`)**.
   - Autorzy *Domain Drivers* wykonują w `M09L04` kolejny krok dojrzałości: pokazują, że 4 reguły Vernona nie są niezależnymi dogmatami, lecz czterema cieniami rzucanymi przez **jedną wspólną zasadę fizyki współbieżności: *„Nie poszerzaj jednostki blokowania, jeśli nie musisz”***.

4. **Oddzielenie narodzin obiektu (`FACTORIES [p. 88, 98–102]`) od konkurencyjnych mutacji — uzasadnienie wyjątków kreacji:**
   - Oba „czyste wyjątki” od Zasady 3 (batchowe tworzenie nowych agregatów oraz powołanie nowego agregatu przy mutacji pierwszego) mają głęboki odpowiednik w Rozdziale 6 *Blue Booka*. Na diagramie cyklu życia `Figure 6.1 [p. 88]` Evans ostro oddziela fazę **narodzin obiektu (`create` przez `FACTORY`)** od środkowej fazy **konkurencyjnych mutacji aktywnego obiektu (`modify`)**.
   - Co więcej, na **`[p. 101]` (`Figure 6.8`)** Evans prezentuje klasyczny wzorzec metody fabrykującej na istniejącym agregacie, który **spawnuje zupełnie osobny agregat**: `BrokerageAccount.newBuy("WCOM", 500)` tworzy nowy, niezależny korzeń agregatu `TradeOrder`! Jak pisze Evans: *„The Trade Order is not part of the same AGGREGATE as the Brokerage Account [...] Even so, it seems natural to give it control over the creation of Trade Orders.”* (`[p. 101]`). Ponieważ nowo utworzony `TradeOrder` dopiero rodzi się w tej transakcji i żaden inny wątek jeszcze na nim nie operuje, jego utworzenie u boku `BrokerageAccount` nie poszerza istniejącej kontencji blokad.

---

## 6. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi)

1. **Na czym polega kompromis między „ekspresem do kawy” a blokowaniem per tabela i jaki jest główny cel projektowania agregatów?**
   $\rightarrow$ **Odpowiedź:** Globalna serializacja całej bazy danych („ekspres do kawy”) gwarantuje zero konfliktów kosztem drastycznego zdławienia skalowalności (wszyscy klienci czekają w jednej kolejce), natomiast naiwne blokowanie wyłącznie pojedynczych tabel daje świetną przepustowość, ale dopuszcza do łamania wieloobiektowych reguł biznesowych i strat finansowych. Celem projektowania agregatów jest stworzenie **wielu małych, ale nie za małych, niezależnych jednostek spójności** — tak, aby blokować wyłącznie to, co jest niezbędne do ochrony niezmienników, i pozwalać niezależnym komendom działać równolegle.

2. **Czym różnią się trzy sposoby obsługi rywalizacji o zasoby (pesymistyczny, optymistyczny i kompensacja) i kiedy po nie sięgamy?**
   $\rightarrow$ **Odpowiedź:** **Blokowanie pesymistyczne** (`SELECT ... FOR UPDATE`, `lock`) kolejkujące inne wątki na starcie wybieramy przy **dużym ryzyku konfliktu**; **blokowanie optymistyczne** (weryfikacja kolumny `version` przy `UPDATE ... WHERE version = old_version` lub MVCC) przepuszczające wszystkich do odczytu i sprawdzające kolizję na wyjściu wybieramy przy **małym ryzyku konfliktu** (wystarcza w większości aplikacji biznesowych, a jego kosztem jest obsługa błędu i ponowienia); oba dają spójność natychmiastową. Trzeci sposób — **kompensacja (wzorzec Saga)** — nie jest blokowaniem, lecz reaktywną naprawą chwilowej niespójności w modelu **spójności końcowej**, stosowaną w systemach rozproszonych lub przy ekstremalnych wymaganiach dostępności.

3. **Jakie krytyczne zagrożenie biznesowe wiąże się z oknem desynchronizacji w modelu kompensacji (Sagi), nawet gdy mechanizm naprawczy zadziała poprawnie?**
   $\rightarrow$ **Odpowiedź:** Pomiędzy pierwszą transakcją (która w wyniku wyścigu chwilowo dopuściła do niespójnego stanu, np. 6. alokacji zasobu lub błędnego salda) a późniejszą transakcją kompensującą otwiera się **okno desynchronizacji**. W tym ułamku czasu inny, czysto odczytowy proces lub użytkownik może odczytać jeszcze nieskompensowane dane i podjąć na ich podstawie **nieodwracalną, katastrofalną w skutkach decyzję biznesową lub finansową**.

4. **Co oznacza zasada ze slajdu 33 *„Granice obiektów nie muszą równać się granicy blokowania”* i dlaczego trzymanie `projectAllocationCounter` w wierszu `Employee` dławi współbieżność w RDBMS?**
   $\rightarrow$ **Odpowiedź:** Jeśli w kodzie posiadamy dwa osobne obiekty (`Employee` oraz `ProjectAllocations`), ale zmieniamy je i blokujemy wewnątrz jednej wspólnej transakcji bazodanowej, to technicznie tworzą one **jedną szeroką jednostkę blokowania**. Ponadto w relacyjnych bazach danych (RDBMS) **nie istnieją blokady na poziomie pojedynczej kolumny (*column-level locks*)** — najmniejszą jednostką blokady zarówno w `SELECT ... FOR UPDATE`, jak i przy podbijaniu kolumny `version` jest **cały wiersz**, przez co równoległa aktualizacja nazwiska lub umiejętności w wierszu `employees` wchodzi w fałszywy konflikt z podbijaniem licznika alokacji.

5. **Jaka jedna zasada nadrzędna stoi za wszystkimi czterema regułami projektowania agregatów i jak wynikają z niej zasady o prawdziwych niezmiennikach oraz małych agregatach?**
   $\rightarrow$ **Odpowiedź:** Nadrzędną zasadą jest: **„Nie poszerzaj jednostki blokowania (agregatu), jeśli nie musisz”**. Zasada *„Modeluj prawdziwe niezmienniki w granicach spójności”* nakazuje wyrzucić z agregatu pola i komendy niewymagające wspólnego natychmiastowego sprawdzenia (np. `addDescription()` Brajana), ponieważ niepotrzebnie rozszerzałyby zakres wspólnego locka; z kolei zasada *„Projektuj małe agregaty”* bezpośrednio przekłada wąski rozmiar agregatu na wąską granicę blokowania w bazie danych.

6. **Kiedy możemy pragmatycznie złamać zasadę *„Nie zmieniaj wielu agregatów w jednej transakcji”*, a kiedy zapis wielu agregatów w jednej transakcji jest czystym wyjątkiem, który w ogóle nie poszerza blokowania?**
   $\rightarrow$ **Odpowiedź:** Pragmatycznie możemy złamać tę zasadę, gdy proces łączący dwa agregaty wykonuje się **bardzo rzadko** i ryzyko kolizji z innymi procesami jest znikome — unikamy wtedy kosztownego wdrażania wzorca `Outbox` na wyrost. Natomiast **dwoma czystymi wyjątkami**, które w ogóle nie poszerzają jednostki blokowania, są: **(1) batchowe tworzenie wielu nowych agregatów** w jednej transakcji oraz **(2) zmiana istniejącego agregatu połączona z utworzeniem nowego agregatu** — pod warunkiem, że samo tworzenie nie podlega globalnej regule limitującej liczbę lub unikalność powoływanych instancji, ponieważ na nieistniejących wcześniej rekordach żaden inny wątek nie może jeszcze rywalizować o locka.

7. **Dlaczego agregat powinien odwoływać się do innych agregatów wyłącznie przez identyfikator (`ResourceId`), a nawet przekazanie pełnego obiektu `Employee` w parametrze metody `allocate(Employee)` bywa groźną pułapką?**
   $\rightarrow$ **Odpowiedź:** Trzymanie kolekcji `List<Employee>` jako pola w `ProjectAllocations` trwale wciąga podrzędne agregaty w zakres blokady rodzica, blokując niezależne komendy kadrowe (`changeName()`, `changeSkillSet()`). Z kolei przekazanie pełnej encji w parametrze `allocate(Employee employee)` nie skleja tabel na stałe, ale ładuje drugi agregat w tej samej sesji transakcyjnej i stwarza silną pokusę modyfikacji jego stanu wewnątrz metody, co znów rozszerza kontencję blokad; a jeśli między oboma obiektami naprawdę istnieje krytyczny, nierozerwalny niezmiennik wymagający wspólnej blokady, to zgodnie z Zasadą 1 nie powinny być dwoma osobnymi agregatami, lecz jednym właściwie wykrojonym agregatem.
