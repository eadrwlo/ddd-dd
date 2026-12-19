# Moduł 06, Lekcja 02: Mapa Kontekstów (Mapa Zależności Między Modelami) — Twój najważniejszy artefakt

> **Powiązane materiały:**
> - Mapa całego szkolenia: [`../DD_DomainDrivers_mapa.png`](../DD_DomainDrivers_mapa.png)
> - Prezentacja: [`DD_M06L02_prezentacja.pdf`](./DD_M06L02_prezentacja.pdf)
> - Transkrypcja PDF: [`DD_M06L02_transkrypcja.pdf`](./DD_M06L02_transkrypcja.pdf)
> - Transkrypcja zbiorcza: [`DD_M06_transkrypcje.md`](./DD_M06_transkrypcje.md#L66-L91)
> - Nagranie audio: [`DD_M06L02.mp3`](./DD_M06L02.mp3)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji

**Mapa Kontekstów (*Context Map*)** — którą autorzy wolą nazywać bardziej opisowo **Mapą Zależności Pomiędzy Modelami** (lub krótko **Mapą Modeli**) — to najważniejszy artefakt strategicznego Domain-Driven Design służący do komunikacji pomiędzy technicznymi i nietechnicznymi interesariuszami.

> [!IMPORTANT]
> **Jedna rzecz do zapamiętania z całego szkolenia:**
> Stwórz **Mapę Modeli na ścianie** w przestrzeni, gdzie spotykają się zespoły z tzw. biznesem oraz z personelem zajmującym się ceremoniami, i pilnuj, aby **wszystkie decyzje architektoniczne były podejmowane przy tej mapie**.

Sama modularyzacja i lista pakietów/modułów nie wystarczą, aby utrzymać sensowną architekturę. Dopiero wizualizacja relacji, kierunków zależności, źródeł prawdy (głównych pytań) oraz granic odpowiedzialności zespołów pozwala wykryć ukryte dysfunkcje architektoniczne i organizacyjne, zanim doprowadzą do paraliżu dostarczania.

---

## 2. Dwa typy propagacji modelu i rola heurystyki głównych pytań (slajdy 2–5)

Wracając do dyskusji o integracji `Allocation` i `Simulation` z lekcji `M06L01` (`ProjectAllocation` z prywatnymi polami `earnings`, `demands`, `allocations` oraz metodą `missingDemands()`), autorzy wyróżniają **dwa typy propagacji modelu**:

| Typ propagacji modelu | Na czym polega? | Poziom oczywistości i konsekwencje |
| :--- | :--- | :--- |
| **1. Propagacja struktur danych**<br>*(slajdy 3–4)* | Wyciek prywatnych obiektów i struktur jednego modelu (np. `Allocations`, `Demands`) do sygnatur i wnętrza innego modelu (`Simulation`). | **Problem oczywisty** — widać go od razu w importach i sygnaturach metod. W dynamicznym systemie taki brak enkapsulacji rodzi problematyczne sprzężenie (*coupling*). |
| **2. Propagacja odpowiedzialności i źródła prawdy**<br>*(slajd 5)* | Sytuacja, w której **dwa różne modele zaczynają odpowiadać na to samo główne pytanie** (na slajdzie 5 zarówno `Allocation`, jak i `Simulation` posiadają karteczkę z pytaniem: *„Does the project/stage have all the necessary resources?”*). | **Problem mniej oczywisty, ale znacznie groźniejszy** — po stronie `Simulation` pojawia się silna pokusa, aby samodzielnie rozstrzygać, kto ma już dane o alokacjach i wymaganiach. Z biegiem czasu posiadanie dwóch modeli odpowiadających na to samo pytanie jest **autostradą do katastrofy**. |

### Dlaczego heurystyka głównych pytań (z Modułu 05) determinuje integrację?
- Heurystyka głównych pytań pozwala nie tylko na początkową **destylację modeli**, ale również na ich **przyszłe utrzymanie** i podejmowanie decyzji o **racjonalnej integracji** — takiej, która **nie kończy się „joinami po mikroserwisach”**.
- Znając jednoznaczne źródła odpowiedzi na główne pytania, wiemy dokładnie: **kto, kogo, o co i dlaczego pyta**.
- To błyskawicznie **zawęża stożek możliwości komunikacji** pomiędzy modelami. Aby jednak integracja modeli — oraz utrzymujących je zespołów — się udała, trzeba podjąć strategiczne decyzje o **kierunkach i formach zależności**, a narzędziem do ich unaocznienia jest właśnie **Mapa Modeli**.

---

## 3. Po co mi Mapa Modeli? 5 kluczowych zastosowań (slajdy 6–15)

Mapa Modeli pokazuje, jak różne części systemu czy organizacji współpracują ze sobą, kto od kogo zależy i jak ta zależność wygląda. Pełni **5 fundamentalnych funkcji** (slajdy 9–13):

1. **Ujawnia zależności przychodzące i wychodzące:** Pokazuje jak na dłoni, od jakich usług i zespołów zależy nasze rozwiązanie oraz kto zależy od naszego zespołu czy naszej usługi.
2. **Pomaga w identyfikacji wąskich gardeł i ryzyk:** Pozwala zawczasu dostrzec miejsca, w których jeden przeciążony kontekst lub zespół blokuje rozwój pozostałych części systemu.
3. **Dokumentuje decyzje i ułatwia onboarding:** Stanowi żywą dokumentację decyzji architektonicznych i drastycznie przyspiesza wdrażanie nowych zespołów lub nowych członków zespołu w system.
4. **Służy jako docelowy artefakt dokumentujący Event Storming Procesowy:** Zamiast utrzymywać osobną, gigantyczną tablicę procesową, przenosimy z niej komendy, zdarzenia i widoki bezpośrednio na odpowiednie konteksty na mapie.
5. **Waliduje pomysły biznesowe (narzędzie dla Product Ownerów i analityków):** Na mapie widać, co można zbudować z obecnych klocków systemu. Widać wydzielone **Capabilities** (zdolności biznesowe), co stymuluje pomysły na ich monetyzację i sprzedaż poprzez dodanie warstwy produktowej (i polepszenie KPI-ów biznesowych).

### Mapa Kontekstów to znacznie więcej niż różne definicje klas (slajdy 14–15)
Termin *Context Map* ukuty przez Erica Evansa bywa spłycany do stwierdzenia, że „słowo *Projekt* znaczy co innego w różnych kontekstach”. Na slajdach 14–15 widzimy trzy różne reprezentacje projektu w `SmartSchedule`:
- W **`Allocation`**: `ProjectAllocation(Allocations allocations, Demands demands, BigDecimal earnings)`
- W **`Planning`**: `Project(Stages, Demands, ..., ChosenResources)`
- W **`Simulation`**: `SimulatedProject(ProjectId projectId, BigDecimal value, Demands missingDemands)`

> [!NOTE]
> **Co oprócz różnic w danych widać na Mapie Modeli?**
> Nie chodzi wyłącznie o pokazanie, że te trzy klasy mają inne pola. Na mapie widać **wzorce integracji** oraz **relacje międzyzespołowe**, które odpowiadają na pytania:
> - Czy to kontekst `Simulation` polega na modelu z `Allocation`, czy na odwrót?
> - Czy to `Planning` wie o `Allocation` i tam rozpoczyna kolejne etapy, czy na odwrót?
> - A może koordynuje to jeszcze **inny, nadrzędny trzeci kontekst**, podczas gdy `Planning` i `Allocation` w ogóle o sobie nie wiedzą?
>
> Choć programiści i programistki nie zawsze mają bezpośredni wpływ na kształtowanie mapy, to **codziennie odczuwają jej konsekwencje w kodzie**, co bezpośrednio przekłada się na tempo dostarczania (*delivery speed*).

---

## 4. Cztery dysfunkcje wykrywane wyłącznie przez Mapę Modeli (slajdy 16–22)

Dlaczego Mapa Modeli jest najważniejszym artefaktem dokumentującym system? Ponieważ wykrywa **4 groźne dysfunkcje**, które są niewidoczne (lub słabo widoczne) na płaskiej liście modułów w IDE oraz **praktycznie niewidoczne na wygładzonych prezentacjach dla managementu** (gdzie lista prostokątów nie pokazuje relacji):

### 4.1. Przenikanie informacji i rozmycie źródła prawdy
- Poprzez zbyt silną zależność dwa konteksty zaczynają odpowiadać na te same pytania.
- **Skutek:** Rozmycie odpowiedzialności, brak sprawczości zespołów oraz paraliż decyzyjny po stronie biznesu — **Product Owner nie wie, do którego zespołu ma pójść**, aby zaimplementować nowy pomysł biznesowy.

### 4.2. Niezdrowe zależności zespołowe (wspólne priorytetyzowanie backlogów)
- Zespoły są od siebie tak silnie uzależnione, że nie potrafią dowozić wartości samodzielnie i muszą **wspólnie priorytetyzować swoje backlogi**.
- **Scenka z Brajanem (syndrom wiecznego czekania na API):**
  > *„Ej, trochę się wymagania zmieniły, to teraz ja Ci wyślę taki event, a Ty mi taki, a potem ja Ci taki. Ej, kiedy będzie nowe API? Wystawiłbyś API? Kiedy będzie API? Muszę nowe API wystawić. Nie mogę teraz, bo wystawiam nowe API. A wystawisz mi nowe API?”*

### 4.3. Makiawelizm i gierki dworskie (polityka organizacyjna)
- Mapa Modeli jest narzędziem **zwiększania transparencji**, ponieważ obnaża gierki polityczne w organizacji.
- **Przykład:** Managerowie średniego szczebla blokują przeniesienie źródła prawdy o części biznesu do innego kontekstu albo odmawiają odwrócenia zależności między kontekstami, **mimo że wszystkie argumenty merytoryczne za tym przemawiają**.
- **Dlaczego?** Ponieważ zarządzanie danym kontekstem i kontrola nad źródłem prawdy daje im korzyści polityczne/budżetowe w organizacji albo przysparza problemów ich wewnątrzfirmowym rywalom (*„Nie wiem, ale się domyślam”*).

### 4.4. Nieekonomiczny podział prac między zespoły (pułapka outsourcingu)
- Mapa pozwala wykryć sytuację, w której **główny problem systemu (*Core Domain*) zależy od bardzo wielu innych problemów, w tym od modeli wspierających (*Supporting Subdomains*)**.
- W efekcie to, co w systemie najistotniejsze i najbardziej dochodowe, jest nieustannie blokowane, bo inne zespoły muszą najpierw wystawić lub zmienić jakieś API.
- **Klasyczna patologia na styku In-House vs Outsourcing:**
  - Firma postępuje pozornie „zgodnie ze sztuką”: najistotniejszy problem (*Core Domain*) powierza **zespołowi wewnętrznemu**, a modele wspierające oddaje **zespołom outsourcowanym**.
  - Jednak na Mapie Modeli okazuje się, że **model *Core* jest uzależniony (*downstream*) od modeli wspierających** budowanych przez zewnętrznych dostawców!
  - Zespołom outsourcowanym na pewno nie zależy tak bardzo na tempie pracy jak zespołom wewnętrznym — i **nie wynika to z ich umiejętności technicznych, lecz z modelu rozliczeń finansowych między organizacjami** (np. rozliczanie *Time & Material* za roboczogodziny vs dowiezienie celu produktowego).

### A co, jeśli cały system tworzy tylko JEDEN zespół?
- Gdy jeden zespół odpowiada za cały system, **trzy ostatnie czynniki (niezdrowe zależności międzyzespołowe, makiawelizm, nieekonomiczny podział prac z outsourcingiem) nie występują**.
- Pozostaje jednak **czynnik pierwszy**: przenikanie informacji, duplikacja logiki i dziwne, splątane zależności między modułami.
- Dlatego nawet w przypadku pojedynczego zespołu Mapa Modeli daje ogromną wartość: **radykalnie zmniejsza przeładowanie kognitywne (*cognitive load*)**.

---

## 5. Trzy fundamentalne sposoby współpracy między zespołami i modelami (slajdy 23–25)

Nawiązując do klasyfikacji z `M06L01`, Mapa Modeli dzieli wszystkie możliwe relacje pomiędzy zespołami (i ich modelami) na **trzy bazowe kategorie** (slajdy 23–25), w ramach których w kolejnych lekcjach pojawią się konkretne wzorce taktyczno-organizacyjne:

| Sposób współpracy | Charakterystyka zależności i dostarczania wartości |
| :--- | :--- |
| **1. `Free`**<br>*(Niezależne)* | Zespoły i modele są **kompletnie niezależne** od siebie i dowożą wartość biznesową całkowicie niezależnie. |
| **2. `Mutually Dependent`**<br>*(Wzajemnie zależne)* | Zespoły i modele są **wzajemnie zależne** (zależność działa w obie strony) — mogą generować i dowozić wartość biznesową **tylko razem**. |
| **3. `Upstream–Downstream`**<br>*(Jednostronnie zależne)* | **Tylko jeden zespół/model jest zależny od drugiego**, podczas gdy ten drugi pozostaje kompletnie niezależny:<br>- **`Upstream` (w górze rzeki):** zespół/model niezależny.<br>- **`Downstream` (w dole rzeki):** zespół/model zależny, który musi dostosowywać się do zmian płynących z *Upstreamu*. |

---

## 6. Krytyka „literaturowej” Mapy Kontekstów i wzbogacona Mapa wg Domain Drivers (slajdy 26–34)

### 6.1. Jak podejść do ogromnego systemu zastanego (*legacy*) i dlaczego mapa z literatury nie wystarcza? (slajd 26)
- **Pytanie praktyka:** *„Mam ogromny i do tego zastany system (legacy) — jak mam zrobić mapę zależności między modelami?”*
  - **Odpowiedź:** Mapa Modeli **nie musi być tworzona zgodnie z dogmatem dla całego systemu naraz**. Możesz i powinieneś tworzyć ją **lokalnie — w miejscach styku**, w których najczęściej pracujesz, oraz dostosowywać ją do potrzeb konkretnego zespołu.
- **Problem z „typową mapą kontekstów z literatury” (slajd 26):**
  - Na slajdzie 26 autorzy pokazują klasyczny diagram książkowy: trzy puste prostokąty (`Allocation`, `Simulation`, `Optimization`) połączone strzałkami z etykietami `Customer / Downstream` $\rightarrow$ `Supplier / Upstream` oraz `Partnership / Mutually dependent`.
  - **Diagnoza Domain Drivers:** Taka mapa jest użyteczna głównie dla kogoś, **kto już doskonale zna terytorium — a wtedy najczęściej tej mapy w ogóle nie potrzebuje!** Dla osoby, która terytorium nie zna, puste pudełka z napisami *Partnership* czy *Customer-Supplier* są mało pomocne.

### 6.2. Złota zasada projektowania artefaktów: Pytania odbiorcy i Event Storming jako artefakt przejściowy
Tworząc jakikolwiek artefakt architektoniczny, zadaj sobie pytanie: **po co i dla kogo go tworzysz?**
- Tworzysz go dla konkretnego odbiorcy (lub dla przyszłego siebie), który będzie patrzył na system z określonej perspektywy i zadawał konkretne pytania:
  - *Inżynier / Architekt:* „Dlaczego tak często musimy wersjonować to API?”, „Dlaczego awaria jednego modułu kładzie inny?”
  - *Product Owner / Analityk:* „Gdzie w systemie znajduje się wiedza na temat $X$?”, „Który zespół powinien zrealizować nowy pomysł?”
- **Event Storming Procesowy jako artefakt przejściowy:**
  - Nie musisz utrzymywać osobno tablicy Event Stormingu Procesowego i osobno Mapy Kontekstów.
  - Storming procesowy oddaje jedynie specyficzne przepływy przez modele w czasie — potraktuj go jako **artefakt przejściowy prowadzący do artefaktu docelowego, czyli Mapy Kontekstów**.
  - Przenieś wypracowane na stormingu **komendy, zdarzenia i widoki** bezpośrednio na odpowiednie konteksty na mapie!

### 6.3. Anatomia wzbogaconej Mapy Kontekstów wg Domain Drivers (slajdy 27–34)

Aby nie kopiować bezrefleksyjnie ogólnodostępnych, płytkich szablonów, autorzy zalecają wzbogacenie każdego kontekstu na mapie (wybiórczo, zależnie od potrzeb organizacji) o następujące elementy widoczne na slajdach 33–34:

1. **Główne pytania (*Main questions* — czerwone karteczki):**
   - Pozwalają błyskawicznie namierzyć **źródła prawdy (*Single Source of Truth*)**, wykryć problemy z ich duplikacją oraz walidować nowe pomysły biznesowe.
   - *Przykład ze slajdu 34:*
     - W `Allocation`: *„What is the cost of that project?”*, *„Who / what is missing in the project?”*
     - W `Simulation`: *„Does it pay off to move / train / buy / release?”*, *„What is the optimal setup?”*
2. **Eksponowane funkcje z Event Stormingu (Komendy, Widoki/Zapytania, Zdarzenia):**
   - Dają ogólną świadomość tego, jakie dokładnie operacje kontekst przyjmuje, co wyświetla i o czym informuje świat:
     - **Komendy (*Commands* — niebieskie karteczki u góry):** np. w `Allocation`: `Create allocations`, `Allocate resource`, `Release resource`, `Allocate capability`, `Schedule demands`, `Add income and cost`.
     - **Widoki / Zapytania (*Queries* — zielone karteczki):** np. w `Allocation`: `Project allocation summary`; w `Simulation`: `What is the optimal choice?`, `Profit after buying new capability`; w `Optimization`: `Calculate optimal choice`.
     - **Zdarzenia (*Events* — pomarańczowe karteczki z boku):** np. w `Allocation`: `Capability released`, `Project allocations scheduled`, `Capability allocated`.
3. **Krótki opis roli kontekstu i słowa kluczowe z Wszechobecnego Języka (*Ubiquitous Language keywords*):**
   - *Przykład ze slajdu 34:*
     - `Allocation`: `keywords: ProjectAllocations, Allocations, MissingDemands, Cashflow`
     - `Simulation`: `keywords: SimulatedProject, SimulatedCapability`
     - `Optimization`: `keywords: TotalCapacity, WeightDimension, CapacityDimension, Item`
4. **Typ / klasa złożoności problemu (*Class of a problem*) oraz strategia testowania:**
   - Na slajdach 33–34 oznaczone kolorowym paskiem u góry ramki kontekstu (z legendą po lewej stronie):
     - Biały pasek: `CRUD/STATE`
     - Zielony pasek: `PRESENTATION`
     - Jasnoniebieski pasek: `TRANSFORMATION` (na mapie: `Simulation` oraz `Optimization`)
     - Żółty pasek: `CONSISTENCY` (na mapie: `Allocation`)
     - Fioletowy pasek: `INTEGRATION`
   - Wraz z przypisaną strategią testowania daje to osobom technicznym natychmiastowy pogląd na to, jakiego rodzaju kodu i architektury wewnętrznej spodziewać się w środku.
5. **Odpowiedzialny zespół (*Team* — różowa karteczka) i wymagane od niego umiejętności:**
   - Pokazuje jednoznacznie właściciela kontekstu (na slajdzie 34: zespół `Domain Drivers`) oraz profil kompetencyjny potrzebny do jego utrzymania.
6. **Wzorce i kierunki relacji między kontekstami i zespołami:**
   - Np. między `Allocation` a `Simulation`: `Customer / Downstream` $\rightarrow$ `Supplier / Upstream`; między `Simulation` a `Optimization`: `Partnership / Mutually dependent`.

```mermaid
flowchart TD
    subgraph ALLOC["<b>Allocation</b> [Klasa problemu: CONSISTENCY]"]
        direction TB
        A_DESC["Monitoruje alokacje, przypisania i wymagania (demands)<br/>dla uruchomionego projektu lub jego fazy.<br/><b>Keywords:</b> ProjectAllocations, Allocations, MissingDemands, Cashflow<br/><b>Zespół:</b> Domain Drivers"]
        A_Q["<b>Główne pytania:</b><br/>• What is the cost of that project?<br/>• Who / what is missing in the project?"]
        A_CMD["<b>Commands:</b> Create allocations, Allocate/Release resource, Schedule demands, Add income and cost<br/><b>Queries:</b> Project allocation summary<br/><b>Events:</b> Capability allocated, Capability released, Project allocations scheduled"]
    end

    subgraph SIM["<b>Simulation</b> [Klasa problemu: TRANSFORMATION]"]
        direction TB
        S_DESC["Symuluje transfery zasobów między projektami, zatrudnianie, szkolenia<br/>i wpływ decyzji na ryzyko, zysk lub inne cechy projektu.<br/><b>Keywords:</b> SimulatedProject, SimulatedCapability<br/><b>Zespół:</b> Domain Drivers"]
        S_Q["<b>Główne pytania:</b><br/>• Does it pay off to move / train / buy / release?<br/>• What is the optimal setup?"]
        S_CMD["<b>Queries:</b> What is the optimal choice?, Profit after buying new capability"]
    end

    subgraph OPT["<b>Optimization</b> [Klasa problemu: TRANSFORMATION]"]
        direction TB
        O_DESC["Generyczny algorytm optymalizacji alokacji zasobów<br/>w celu globalnej maksymalizacji zysku lub minimalizacji ryzyka.<br/><b>Keywords:</b> TotalCapacity, WeightDimension, CapacityDimension, Item<br/><b>Zespół:</b> Domain Drivers"]
        O_CMD["<b>Queries:</b> Calculate optimal choice"]
    end

    ALLOC -- "Customer (Downstream) ───► Supplier (Upstream)" --> SIM
    SIM -- "Partnership (Mutually dependent) ◄───► Partnership (Mutually dependent)" --> OPT
```

### 6.4. „Mapę tworzymy dla odbiorców, a nie dla twórców”
- **Perspektywa Product Ownera i analityka:**
  - Przechodząc przez **główne pytania**, na które odpowiadają poszczególne konteksty, analityk lub PO może **walidować nowe pomysły biznesowe**: formułować nowe pytania i sprawdzać, czy obecna architektura potrafi na nie odpowiedzieć.
  - Widzi od razu, **do jakiego zespołu (lub zespołów) musi pójść**, aby dowieźć nową funkcję, oraz **gdzie leżą wąskie gardła** w procesie dostarczania.
  - Elementy czysto techniczne — takie jak **strategia testowania** — są dla odbiorcy nietechnicznego całkowicie nieistotne (*„to jakby hodowcę obchodziło, z którego koryta paszę je jego drób”*).
- Dlatego zarówno zasięg mapy (lokalny wycinek vs szerszy obraz), jak i zestaw nanoszonych na nią elementów należy **dobierać wybiórczo pod kątem pytań konkretnych odbiorców**.

---

## 7. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi z M06L02)

1. **Jakie dwa typy propagacji modelu wyróżniają autorzy na przykładzie `Allocation` i `Simulation` oraz dlaczego heurystyka głównych pytań bezpośrednio determinuje sposób integracji na Mapie Modeli?**
   - **Odpowiedź:** Pierwszy, oczywisty typ to **propagacja struktur danych** (brak enkapsulacji i wyciek prywatnych klas rodzący sprzężenie), natomiast drugi, mniej oczywisty, ale znacznie groźniejszy, to **propagacja odpowiedzialności i źródła prawdy** (gdy dwa modele zaczynają odpowiadać na to samo pytanie biznesowe, co jest autostradą do katastrofy); **heurystyka głównych pytań** wskazuje jednoznaczne źródła odpowiedzi — czyli **kto, kogo, o co i dlaczego pyta** — co zawęża stożek możliwości komunikacji między modelami i chroni przed integracją kończącą się „joinami po mikroserwisach”.
2. **Jakie dwie dysfunkcje organizacyjne — oprócz przenikania informacji i niezdrowych zależności zespołowych — wykrywa Mapa Modeli, określone w lekcji jako „makiawelizm (gierki dworskie)” oraz „nieekonomiczny podział prac między zespoły”?**
   - **Odpowiedź:** **Makiawelizm (gierki dworskie)** to sytuacja, w której managerowie średniego szczebla blokują merytorycznie uzasadnione przeniesienie źródła prawdy lub odwrócenie zależności między kontekstami, ponieważ czerpią korzyści polityczne z kontrolowania danego kontekstu lub szkodzą w ten sposób rywalom w organizacji; natomiast **nieekonomiczny podział prac** zachodzi wtedy, gdy główny problem systemu (*Core Domain*, rozwijany zgodnie ze sztuką przez zespół wewnętrzny) jest uzależniony (*downstream*) od modeli wspierających oddanych **zespołom outsourcowanym**, którym — ze względu na model rozliczeń finansowych między organizacjami, a nie brak umiejętności technicznych — nie zależy tak bardzo na tempie dostarczania API, przez co *Core* jest nieustannie blokowany.
3. **Które z czterech czynników wykrywanych przez Mapę Modeli przestają występować, a który pozostaje aktualny, gdy za cały system odpowiada tylko jeden zespół?**
   - **Odpowiedź:** W przypadku jednego zespołu nie występują trzy ostatnie czynniki związane z polityką i relacjami międzyzespołowymi (niezdrowe zależności między zespołami, makiawelizm, nieekonomiczny podział prac z outsourcingiem), ale **pozostaje czynnik pierwszy — przenikanie informacji, duplikacja logiki i dziwne zależności między modelami** — dzięki czemu nawet dla pojedynczego zespołu Mapa Modeli stanowi kluczowe narzędzie **zmniejszające przeładowanie kognitywne (*cognitive load*)**.
4. **Jak definiowane są na Mapie Modeli trzy fundamentalne sposoby współpracy pomiędzy zespołami i kontekstami: *Free*, *Mutually Dependent* oraz *Upstream–Downstream*?**
   - **Odpowiedź:** (1) ***Free*** oznacza zespoły i modele kompletnie niezależne, które dowożą wartość biznesową niezależnie od siebie; (2) ***Mutually Dependent*** oznacza zespoły i modele wzajemnie (dwukierunkowo) zależne, które mogą wygenerować wartość biznesową tylko wspólnie; (3) ***Upstream–Downstream*** oznacza zależność jednostronną, w której tylko jeden zespół/model (*Downstream*) zależy od drugiego (*Upstream*) i musi się do niego dostosowywać, podczas gdy *Upstream* pozostaje całkowicie niezależny.
5. **Dlaczego autorzy krytykują klasyczną, „literaturową” Mapę Kontekstów i jakie podejście rekomendują przy tworzeniu mapy w ogromnym, zastanym systemie (*legacy*)?**
   - **Odpowiedź:** Klasyczna mapa z literatury (zawierająca jedynie nazwy kontekstów, strzałki zależności i nazwy strategii typu *Partnership* czy *Customer-Supplier*) jest użyteczna głównie dla kogoś, **kto już doskonale zna terytorium — a wtedy najczęściej tej mapy w ogóle nie potrzebuje**, natomiast osobie spoza systemu mówi bardzo niewiele; z kolei w ogromnym systemie zastanym (*legacy*) mapy nie trzeba tworzyć dogmatycznie dla całej organizacji naraz, lecz należy budować ją **lokalnie w miejscach styku**, w których najczęściej pracujemy, dopasowując ją do potrzeb konkretnego zespołu.
6. **Jak należy potraktować tablicę Event Stormingu Procesowego przy budowie docelowej Mapy Kontekstów i o jakie elementy warto wzbogacić poszczególne konteksty na mapie?**
   - **Odpowiedź:** Event Storming Procesowy oddaje jedynie specyficzne przepływy przez modele, dlatego nie trzeba utrzymywać go osobno, lecz należy potraktować go jako **artefakt przejściowy** i przenieść z niego **komendy, zdarzenia oraz widoki** bezpośrednio na odpowiednie konteksty na Mapie Kontekstów; samą mapę warto rozszerzyć o **główne pytania** (źródła prawdy), **kluczowe słowa z *Ubiquitous Language***, **typ złożoności problemu**, **strategię testowania** oraz **odpowiedzialny zespół wraz z wymaganymi umiejętnościami**.
7. **Jak brzmi zasada dopasowania Mapy Modeli do odbiorcy i w jaki sposób korzystają z niej odbiorcy nietechniczni (Product Ownerzy i analitycy) w porównaniu do osób technicznych?**
   - **Odpowiedź:** Zgodnie z zasadą ***„Mapę tworzymy dla odbiorców, a nie dla twórców”*** elementy mapy stosujemy wybiórczo pod kątem pytań, jakie zadaje dana grupa: **Product Ownerzy i analitycy** wykorzystują widoczne na mapie **główne pytania oraz *Capabilities*** do walidacji nowych pomysłów biznesowych (sprawdzania, czy obecna architektura odpowie na nowe pytania lub co można z niej zbudować i sprzedać), identyfikacji wąskich gardeł oraz lokalizowania zespołów odpowiedzialnych za wdrożenie nowej funkcji, podczas gdy elementy czysto techniczne (jak klasa złożoności kodu czy strategia testowania) są przeznaczone dla programistów i dla odbiorcy biznesowego są nieistotne.
