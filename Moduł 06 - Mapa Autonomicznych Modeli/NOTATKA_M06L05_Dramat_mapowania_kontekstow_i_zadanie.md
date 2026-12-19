# Moduł 06, Lekcja 05 (+ rozwiązanie w M07L01): Dramat mapowania kontekstów w kilku aktach + zadanie

> **Powiązane materiały:**
> - Mapa całego szkolenia: [`../DD_DomainDrivers_mapa.png`](../DD_DomainDrivers_mapa.png)
> - Prezentacja M06L05: [`DD_M06L05_prezentacja.pdf`](./DD_M06L05_prezentacja.pdf)
> - Transkrypcja PDF M06L05: [`DD_M06L05_transkrypcja.pdf`](./DD_M06L05_transkrypcja.pdf)
> - Transkrypcja zbiorcza M06L05: [`DD_M06_transkrypcje.md`](./DD_M06_transkrypcje.md#L214-L267)
> - Nagranie audio M06L05: [`DD_M06L05.mp3`](./DD_M06L05.mp3)
> - Mapa kontekstów po M06L05: [`DD_M06L05_mapa_kontekstow.pdf`](./DD_M06L05_mapa_kontekstow.pdf)
> - Grafika pomocnicza (4 perspektywy relacji `Allocation -> Simulation`): [`ALLOCATION_VS_SIMULATION_4_PERSPEKTYWY.png`](./ALLOCATION_VS_SIMULATION_4_PERSPEKTYWY.png)
> - Rozwiązanie zadania użytkownika (Mapa Kontekstów Onboarding): [`ZADANIE_M06L05_ONBOARDING_MAPA_KONTEKSTOW.png`](./ZADANIE_M06L05_ONBOARDING_MAPA_KONTEKSTOW.png)
> - Oficjalne rozwiązanie zadania (M07L01): [`../Moduł 07 - Klasyfikacja Problemów Modelarskich/DD_M07L01_prezentacja.pdf`](../Moduł%2007%20-%20Klasyfikacja%20Problemów%20Modelarskich/DD_M07L01_prezentacja.pdf), transkrypcja [`../Moduł 07 - Klasyfikacja Problemów Modelarskich/DD_M07_transkrypcje.md`](../Moduł%2007%20-%20Klasyfikacja%20Problemów%20Modelarskich/DD_M07_transkrypcje.md#L7-L20), slajd 11: [`../Moduł 07 - Klasyfikacja Problemów Modelarskich/DD_M07L01_SLAJD_11_ROZWIAZANIE.png`](../Moduł%2007%20-%20Klasyfikacja%20Problemów%20Modelarskich/DD_M07L01_SLAJD_11_ROZWIAZANIE.png)
> - Kod `SmartSchedule`: tag `schedule-done` (Java) oraz `smartschedule/planning/schedule/schedule.py` na branchu `main` w `/home/user/Pulpit/My/DDD/python`
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji

Lekcja **M06L05** jest praktycznym testem z całego Modułu 06: pokazuje **3 klasyczne pułapki mapowania kontekstów** (w formie 3 aktów dramatu z udziałem Mariana i Brajana) oraz **zadanie domowe** (rozwiązane w **M07L01**). Jej wspólnym mianownikiem jest umiejętność **wyjścia poza dogmatyczne reguły kciuka**: ekspert nie recytuje mechanicznie haseł typu *„EDA zawsze wygrywa”*, *„Core nigdy nie jest Downstreamem”* czy *„Generyk nigdy się nie dostosowuje”*, lecz potrafi rozstrzygać pozorne paradoksy poprzez analizę **stabilności**, **użyteczności**, **kierunku dostosowywania się** oraz odkrywanie **brakujących modeli pośredniczących / integrujących („czystych fabrykatów”)**.

> [!IMPORTANT]
> **Główna heurystyka przewijająca się przez całą lekcję (od Notyfikacji po `Schedule` i `Availability`):**
> Jeśli generyczny moduł (*Open-Host Service*) zaczyna wymagać dużych zmian pod procesy biznesowe albo dwa niezależne moduły *OHS* muszą ze sobą współpracować — **prawdopodobnie brakuje Ci trzeciego, nadrzędnego modelu mapującego/integrującego** (*Pure Fabrication* / Saga / Process Manager), który weźmie na siebie cały *coupling* i zawoła czyste API generyków.

---

## 2. Akt I — „Zachłysnąć się zdarzeniem” (*EDA* vs *PCDA*, moduł Notyfikacji — slajdy 2–11)

### Scenka i diagnoza błędu Brajana
- Brajan buduje moduł **Notyfikacji** (wysyłka maili, *push notifications*, SMS-ów), bo prawie każdy proces kończy się wysłaniem wiadomości.
- Zachłyśnięty modą na **EDA (*Event-Driven Architecture*)**, definiuje w Notyfikacjach **schematy zdarzeń i handlery dla każdego procesu biznesowego w firmie** — w tym logikę decyzji, czy dany proces wysyła maila, pusha czy list tradycyjny.
- **Dlaczego to poważny błąd architektoniczny?**
  1. **Generyk staje się Konformistą i modułem specjalistycznym:** model Notyfikacji (rozwiązujący dawno rozpoznany, generyczny problem wysyłki komunikatów) zostaje zmuszony do rozumienia języka każdego procesu biznesowego.
  2. **Backlog pełen handlerów:** zespół Notyfikacji nie robi nic innego, tylko dopisuje kolejne handlery zdarzeń (aż w końcu pojawia się „najważniejsze zadanie”: *napisać handler bez ingerencji programisty*).
  3. **Zmiany w dwóch miejscach — nawet w jednym zespole:** każda zmiana procesu kończąca się innym typem komunikatu wymaga modyfikacji zarówno w procesie, jak i w Notyfikacjach. Argument *„przecież robi to jeden zespół”* nie broni tego podejścia — wciąż marnujemy nietani czas na dopisywanie kodu i wdrożenia w dwóch miejscach.

### Poprawne podejście: *Open-Host Service* i *PCDA*
- Autorzy nie są przeciwnikami EDA, lecz bezrefleksyjnego używania narzędzi tam, gdzie nie mają sensu — żartobliwie przeciwstawiają popularnemu **EDA** podejście **PCDA (*Pragmatic Command Driven Architecture*)**.
- **Generyki powinny wystawiać Open-Host Service (`OHS`) z pragmatyczną komendą** (np. *wyślij notyfikację*), do której dostosowują się procesy biznesowe.

### Obiekcja z praktyki i heurystyka brakującego modelu mapującego
- **Częsta obiekcja zespołów:** *„Ale u nas Notyfikacje nie są generyczne! Muszą znać preferencje kanału danego użytkownika, zgody marketingowe, limity powiadomień i ponowień — to suma informacji z wielu modeli, nie da się tego wcisnąć w jedną komendę!”*
- **Odpowiedź (heurystyka):** potrzeba dużych zmian w generyku jest **sygnałem, że brakuje osobnego modelu mapującego / pośredniczącego** — np. modelu **Preferencji**.
  - Model *Preferencji* zbiera zgody i cząstkowe informacje z różnych miejsc, przelicza je i wysyła do generycznych Notyfikacji prostą, generyczną komendę (np. *ustaw kanał*).

```mermaid
flowchart LR
    P1["Proces A"] -- "Command (OHS)" --> N["<b>Notyfikacje</b><br/>(Generic / OHS)"]
    P2["Proces B"] -- "Command (OHS)" --> N
    Z["Zgody / Kanały / Limity"] --> PREF["<b>Model Preferencji</b><br/>(Model mapujący)"]
    PREF -- "Command: ustaw kanał (OHS)" --> N
```

### Zdarzenia opresyjne (*Oppressive Events*)
- Druga heurystyka przypomniana w Akcie I: **jeśli dokładnie wiesz, jaki jest następny krok procesu, użyj komendy, a nie zdarzenia**.
- Klasyczny przykład zdarzenia opresyjnego: zdarzenie **`„kakao się wylało”`** to w rzeczywistości ukryta komenda **`„posprzątaj”`**. Bohaterowie znowu skupili się wyłącznie na samej „intencji” zdarzenia, zapominając o tym, **kto do kogo się dostosowuje**.

---

## 3. Akt II — „Problem komunikacji generyków z Core'em” (slajdy 12–18)

### Pozorny paradoks dwóch zasad kciuka
Marian próbuje zagiąć Brajana sprzecznością dwóch heurystyk z poprzednich lekcji, gdy **`Simulation`** (*Core Domain*) musi wywołać **`Graf`** (*Generic*):
1. *Zasada 1:* **`Simulation` to `Core`** $\rightarrow$ *Core* nie powinien być *Downstreamem* i nie dostosowuje się do innych.
2. *Zasada 2:* **`Graf` to `Generic` z `OHS`** $\rightarrow$ generyk wystawia *Open-Host Service* i też nie dostosowuje się do pojedynczych klientów.

**Pytanie:** *Skoro żaden się nie dostosowuje, to jak mają się ze sobą skomunikować?*

### Rozstrzygnięcie: kryterium użyteczności i stabilności
> *„Eksperta poznaje się po tym, że wie, która z dwóch zasad kciuka jest w danym kontekście sensowna i bardziej ważna. Jeśli tego nie wie, dochodzi do paradoksów.”*

1. **Kryterium użyteczności:** generyk z definicji musi być użyteczny — API *OHS*, które nie pasuje żadnemu klientowi, po prostu nie jest *OHS* i musi się zmienić.
2. **Kryterium stabilności:** cały powód, dla którego chronimy *Core* przed byciem *Downstreamem*, wynika z **ryzyka zmienności** obcych modeli.
   - Jeśli API *OHS* generyka jest użyteczne i **stabilne**, to *Core* (`Simulation`) **może bezpiecznie z niego skorzystać** (mimo że technicznie zależy od poddomeny *Generic*).
3. **Co zrobić, jeśli API generyka jednak okazuje się niestabilne?**
   - **Opcja A (techniczna):** zespół *Core* odgradza się cienką warstwą **Anti-Corruption Layer (`ACL`)**.
   - **Opcja B (organizacyjna):** jeśli zespół *Core* nie chce utrzymywać ACL, może wymusić na zespole generyka wystawienie dodatkowej usługi — zmieniając lokalnie relację (tylko dla tej jednej pary modeli) na **`Customer–Supplier`**. To, czy się to uda, zależy już od realiów organizacyjnych, regulacyjnych i politycznych (*wygrywa ten, kto ma większą siłę przebicia*).

> [!TIP]
> **Wizualne porównanie perspektyw zależności:**
> Podczas naszej dyskusji nad relacjami *Upstream–Downstream* i kierunkiem zależności (w tym dla pary `Allocation -> Simulation`) przygotowaliśmy diagram zestawiający 4 perspektywy (kierunek wywołania, kierunek zależności logicznej, właścicielstwo języka i przepływ danych): [`ALLOCATION_VS_SIMULATION_4_PERSPEKTYWY.png`](./ALLOCATION_VS_SIMULATION_4_PERSPEKTYWY.png).

---

## 4. Akt III — „Zagadka Mariana” i pojawienie się modułu `Schedule` (slajdy 19–27)

### Paradoks dwóch modułów *Open-Host Service*
Marian stawia jeszcze trudniejszą zagadkę: **`Parallelization`** i **`Availability`** oba są modułami wystawiającymi **Open-Host Service (`OHS`)**, a mimo to muszą ze sobą współpracować (bo od dostępności zasobów zależy, jak układamy daty kolejnych etapów). *Który ma się dostosować do którego?*

### Dwa rozwiązania
1. **Gdy umiemy ocenić stabilność:** identyfikujemy **bardziej stabilny** z dwóch konceptów i decydujemy, że ten drugi dostosowuje się do niego, zamykając to dostosowanie w małej warstwie **ACL**.
2. **Gdy nie potrafimy oszacować stabilności (heurystyka trzeciego bytu):** zakładamy, że **istnieje trzeci, nadrzędny kontekst/moduł integrujący**, który rozwiązuje problem i bierze na siebie cały *coupling* do obu *OHS*.
   - W programowaniu obiektowym (wzorce **GRASP**) ta sama idea od dziesięcioleci nazywa się **„czystym fabrykatem” (*Pure Fabrication*)** — sztucznie wprowadzonym obiektem zdejmującym wiązanie między dwoma innymi obiektami.

### Zastosowanie w `SmartSchedule`: moduł `Schedule` w `Planning`
- Tym trzecim, nadrzędnym modułem jest **`Schedule`** w kontekście `Planning` (tag `schedule-done` w Javie; w repozytorium Pythona: `smartschedule/planning/schedule/schedule.py` na branchu `main`).
- **Główne pytanie `Schedule`:** *„Kiedy można wykonać etapy?”*
- **Jak działa:** integruje i dostosowuje się zarówno do publicznego API `Parallelization` (`ParallelStagesList` — lista równoległych etapów), jak i do kalendarza z `Availability` (`Calendars`).

```mermaid
flowchart TD
    SCH["<b>Schedule</b> (w kontekście Planning)<br/><i>„Czysty fabrykat” (Pure Fabrication)</i><br/>Odpowiada: Kiedy można wykonać etapy?"]
    PAR["<b>Parallelization</b><br/>(OHS: ParallelStagesList)"]
    AVL["<b>Availability</b><br/>(OHS: Calendars)"]

    SCH -- "używa API OHS" --> PAR
    SCH -- "używa API OHS" --> AVL
```

- **3 metody fabrykujące `Schedule` ze slajdów 26–27:**
  - `Schedule.basedOnStartDay(startDate, parallelizedStages)` — harmonogram liczony od daty startu projektu,
  - `Schedule.basedOnReferenceStageTimeSlot(referenceStage, stageProposedTimeSlot, parallelizedStages)` — harmonogram zakotwiczony na etapie krytycznym (*Time Critical Waterfall*),
  - `Schedule.basedOnChosenResourcesAvailability(chosenResourcesCalendars, stages)` — harmonogram dopasowany do kalendarza wybranych zasobów (*R&D* / *Specialized Waterfall*).

### Elastyczność biznesowa wynikająca z separacji konceptów
Pełną zaktualizowaną mapę modeli z tego etapu znajdziesz w [`DD_M06L05_mapa_kontekstow.pdf`](./DD_M06L05_mapa_kontekstow.pdf). Dzięki temu, że `Parallelization`, `Availability`, `Schedule` i `Simulation` zostały zamodelowane jako osobne, niezależne koncepty:
- na etapie planowania (`Schedule`) możemy wybierać **dowolne zakresy czasowe**,
- na etapie symulacji (`Simulation`) możemy symulować **per etap**, **per 10 etapów**, **per to, co zostało**,
- a przede wszystkim możemy symulować coś, co **jeszcze się nie odbyło ani nie jest w ogóle planowane** — np. opłacalność **oferty przetargowej**!

---

## 5. Zadanie domowe z M06L05 i jego oficjalne rozwiązanie w M07L01 (Onboarding zasobu do `Availability`)

### Treść zadania (M06L05, slajdy 28–34)
- **Zastany system:** zasób staje się dostępny w projekcie (powstaje dla niego jednostka dostępności w `Availability`) **wtedy i tylko wtedy**, gdy zostaną spełnione wszystkie wymagane warunki z niezależnych kontekstów:
  1. Zdefiniowano jego umiejętności w **`Resources` (`Skills`)**.
  2. Jeśli jest pracownikiem — wyraził zgody w osobnym kontekście **`Consents`**.
  3. Przeszedł wymagane szkolenia (np. BHP) w osobnym kontekście **`Trainings`**.
- **Warunki brzegowe:**
  - Proces jest **zmienny** — w przyszłości dojdą kolejne konteksty/warunki (albo część zniknie).
  - Te trzy konteksty **nie wiedzą o sobie** i żaden z nich nie jest *Core*.
  - **Kolejność kroków jest dowolna.**
  - Cały proces wykonuje się **raz** i kończy utworzeniem jednostki dostępności w `Availability`; później klienci wołają już standardowe `zajmij` / `zwolnij`.
  - **Kluczowe pytanie źródła prawdy (M07L01):** *„Kiedy zasób może być alokowany? Kiedy tworzymy dla niego jednostkę dostępności?”*

### 3 ślepe uliczki odrzucone w `M07L01`

| Odrzucony pomysł | Na czym polega | Dlaczego zawodzi? |
| :--- | :--- | :--- |
| **1. `Availability` nasłuchuje na 3 zdarzenia** | `Availability` subskrybuje eventy z `Resources`, `Consents`, `Trainings` i samo decyduje, kiedy utworzyć jednostkę. | Generyczny moduł `Availability` zamienia się w **Konformistę** i moduł specjalistyczny, kopiujący język wszystkich kontekstów procesu. |
| **2a. Zliczanie komend do 3 w `Availability`** | Każdy z 3 kontekstów wysyła komendę do `Availability`, które czeka na 3 wywołania. | W systemie rozproszonym jeden kontekst (np. `Resources`) może **ponowić komendę (*retry*) 3 razy** — `Availability` błędnie uzna proces za zakończony! |
| **2b. Komenda z numerem `krok X z Y`** | Każdy kontekst dopisuje do komendy np. *„krok 1 z 3”*. | Gdy proces się zmieni (dojdzie 4. krok), zmiana parametru `Y` w najgorszym razie **rozlewa się na wszystkie konteksty**. |
| **3. Przekazywanie `partId` (nawet jako losowego UUID)** | Każdy kontekst wysyła komendę `Create an availability unit` ze swoim unikalnym `partId` (np. `"resources"` albo losowym UUID). | **Pozorny OHS!** Technicznie jest jedna funkcja API, ale funkcjonalnie nie różni się to od generycznego handlera zdarzeń rozpakowującego typy — **`Availability` wciąż musi dostosowywać się do kroków procesu i rozumieć istnienie innych kontekstów**, nawet po zanonimizowaniu `partId` przez UUID. |

### Docelowe rozwiązanie (M07L01, slajd 11) vs rozwiązanie użytkownika

Oficjalne rozwiązanie z **M07L01** ([`DD_M07L01_SLAJD_11_ROZWIAZANIE.png`](../Moduł%2007%20-%20Klasyfikacja%20Problemów%20Modelarskich/DD_M07L01_SLAJD_11_ROZWIAZANIE.png)):
- Jeśli żaden z istniejących modeli nie może odpowiedzieć na pytanie *„kiedy zasób jest gotowy?”* bez niszczenia swojej niezależności, **wydzielamy warstwę ACL / osobny kontekst mapujący (Sagę / Process Managera)** przed `Availability`.
- Ten pośredniczący kontekst rozumie języki wszystkich kroków, nasłuchuje na ich zdarzenia w dowolnej kolejności, pilnuje kompletności warunków, a na końcu wywołuje czyste, generyczne **Open-Host Service (`Create an availability unit`)** w `Availability`.

```mermaid
flowchart TD
    S["<b>Resources / Skills</b><br/>(Upstream)"] -- "Event: Skills defined" --> PM["<b>Kontekst mapujący / Saga / Process Manager</b><br/><i>(w rozwiązaniu użytkownika: Resources / Onboarding)</i><br/>Pilnuje kompletności kroków w dowolnej kolejności"]
    C["<b>Consents</b><br/>(Upstream)"] -- "Event: Consent given" --> PM
    T["<b>Trainings</b><br/>(Upstream)"] -- "Event: Qualifications confirmed" --> PM
    PM -- "Command (OHS): Create an availability unit" --> AVL["<b>Availability</b><br/>(Generic / Upstream OHS)<br/>Nie wie nic o krokach procesu"]
```

**Porównanie rozwiązania użytkownika ([`ZADANIE_M06L05_ONBOARDING_MAPA_KONTEKSTOW.png`](./ZADANIE_M06L05_ONBOARDING_MAPA_KONTEKSTOW.png)) z rozwiązaniem oficjalnym (`M07L01`):**

| Element architektury | Rozwiązanie użytkownika | Oficjalne rozwiązanie (`M07L01`, slajd 11) |
| :--- | :--- | :--- |
| **Rola `Availability`** | Czysty generyk (*Upstream / OHS*), nie wie czy kroków jest `3` czy `30` — dostaje pojedynczy sygnał na końcu. | Czysty **Open-Host Service (`OHS`)** z komendą `Create an availability unit`, bez wiedzy o krokach. |
| **Rola `Skills`, `Consents`, `Trainings`** | Niezależne *Upstreamy* w „worku” kroków, emitujące czyste zdarzenia (`SkillsDefined`, `ConsentGiven`, `QualificationsConfirmed`). | Niezależne *Upstreamy* emitujące 3 zdarzenia: `Skills defined`, `Consent given`, `Qualifications confirmed`. |
| **Kto spina całość?** | Moduł pośredniczący (`Resources` / `Onboarding`) będący *Downstreamem* po obu stronach — zbiera zdarzenia i na końcu woła komendę w `Availability`. | Osobny **kontekst mapujący / warstwa ACL wyjęta przed `Availability` (Saga / Process Manager)** wołający `OHS` w `Availability`. |
| **Ewolucja procesu (`3/3` $\rightarrow$ `0/4`)** | Zmiana wyłącznie w module środkowym + **reguła zamrażania listy wymaganych kroków** dla zasobów już będących w procesie (`3/3` dla starych vs `0/4` dla nowych po dojściu np. Medycyny Pracy). | Izolacja zmian wyłącznie w kontekście mapującym (bez ruszania `Availability` ani istniejących kroków). |

---

## 6. Pigułka powtórkowa (5 kluczowych pytań i odpowiedzi)

1. **W Scence #1 (*„Zachłysnąć się zdarzeniem”*) Brajan projektuje moduł Notyfikacji tak, aby nasłuchiwał na schematy zdarzeń z każdego procesu biznesowego w firmie. Dlaczego to poważny błąd (nawet w jednym zespole), jak powinien być zintegrowany moduł Notyfikacji oraz co zrobić, gdy pojawia się obiekcja o znajomość preferencji kanału, zgód i limitów ponowień?**
   **Odpowiedź:** Takie podejście zamienia generyczny moduł Notyfikacji w **Konformistę** zmuszonego rozumieć język każdego procesu biznesowego (a jego backlog w nieskończone dopisywanie handlerów i zmiany w dwóch miejscach przy każdej zmianie procesu). Generyki powinny wystawiać **Open-Host Service z pragmatyczną komendą (*PCDA*)**, do której dostosowują się procesy — natomiast potrzeba dużych zmian w generyku (np. preferencje kanałów, zgody, limity) jest heurystyką sygnalizującą brak osobnego **modelu mapującego/pośredniczącego** (np. modelu *Preferencji*), który zbiera te informacje i wysyła do Notyfikacji generyczną komendę (np. *ustaw kanał*).

2. **W Scence #2 (*„Problem komunikacji generyków z Core'em”*) Marian stawia pozorny paradoks: `Simulation` to *Core* (nie dostosowuje się do innych), a `Graf` to *Generic/OHS* (też się nie dostosowuje). Jak autorzy rozwiązują ten paradoks?**
   **Odpowiedź:** Heurystyka chroniąca *Core* przed rolą *Downstreamu* wynika z ryzyka **zmienności** obcych modeli; dlatego kluczowe jest **kryterium stabilności i użyteczności** — jeśli API *Open-Host Service* generyka jest użyteczne i **stabilne**, to *Core* może bezpiecznie z niego korzystać (a jeśli jednak okazuje się niestabilne, zespół *Core* może odgrodzić się cienkim **ACL** albo — zależnie od siły przebicia w organizacji — wymusić na generyku dodatkową usługę, zmieniając relację dla tej jednej pary modeli na *Customer–Supplier*).

3. **W Scence #3 (*„Zagadka Mariana”*) dwa moduły wystawiające *Open-Host Service* — `Parallelization` i `Availability` — muszą ze sobą współpracować. Jakie dwa rozwiązania podają autorzy i jaki nowy byt trafia dzięki temu do `SmartSchedule` na tagu `schedule-done`?**
   **Odpowiedź:** Pierwsza opcja to zidentyfikowanie bardziej stabilnego z dwóch konceptów i dostosowanie drugiego przez małą warstwę **ACL**; druga (gdy nie potrafimy oszacować stabilności) to założenie, że istnieje **trzeci, nadrzędny kontekst/moduł („czysty fabrykat” / *Pure Fabrication* z GRASP)** rozwiązujący ten problem — w `SmartSchedule` jest to moduł **`Schedule`** w kontekście `Planning`, który odpowiada na pytanie *„kiedy można wykonać etapy?”* i jako integrator dostosowuje się zarówno do publicznego API `Parallelization` (lista równoległych etapów), jak i do kalendarza z `Availability`.

4. **Jaką konkretną elastyczność biznesową zyskuje `SmartSchedule` dzięki temu, że `Parallelization`, `Availability`, `Schedule` i `Simulation` zostały zamodelowane jako osobne, niezależne koncepty?**
   **Odpowiedź:** Umożliwia całkowicie dowolne mapowanie i dobieranie zakresów: na etapie planowania (`Schedule`) możemy wybierać dowolne zakresy czasowe, a na etapie symulacji (`Simulation`) możemy symulować *per etap*, *per 10 etapów*, *per to, co zostało*, a nawet symulować coś, co jeszcze się nie odbyło ani nie jest w ogóle planowane — np. **ofertę przetargową**.

5. **W rozwiązaniu zadania domowego z `M06L05` (omówionym w `M07L01`) autorzy odrzucają nie tylko nasłuchiwanie na zdarzenia i zliczanie komend do 3, ale również przekazywanie unikalnego `partId` (nawet losowego UUID) do komendy w `Availability`. Dlaczego wariant z `partId` zawodzi i jakie docelowe rozwiązanie wybierają autorzy?**
   **Odpowiedź:** Odrzucają `partId`, ponieważ nawet gdy zanonimizujemy je losowym UUID, to generyczne `Availability` **wciąż musi się dostosowywać do kroków procesu i rozumieć istnienie innych kontekstów** (co w praktyce nie różni się od nasłuchiwania na zdarzenia). Docelowo proponują wydzielenie **warstwy ACL / osobnego kontekstu mapującego (Sagi / Process Managera)**, który rozumie języki wszystkich zaangażowanych modeli kroków, zbiera ich zdarzenia w dowolnej kolejności i dopiero po spełnieniu warunków woła czyste, generyczne **Open-Host Service (`Create an availability unit`)** w `Availability`.
