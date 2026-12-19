# Przekrojowy Katalog Studiów Przypadków i Transformacji Modeli (`06-case-studies-and-refactorings`)

Ten plik gromadzi **6 kanonicznych studiów przypadków Erica Evansa** rozproszonych po wszystkich 17 rozdziałach książki. Służy agentowi AI jako wzorcowy bank precedensów refaktoryzacyjnych (*Stan naiwny -> Sygnał/Heurystyka -> Przełom pojęciowy -> Docelowy kształt w kodzie*).

---

### CASE 1: PCB Layout & Probe Simulation (`id: case-pcb-probe-simulation`) — [p. 16–22, 41–44]
- **Fit (Pytanie rozstrzygające)**: Czy zespół grzęźnie w modelowaniu skomplikowanej fizycznej geometrii/struktury obiektów świata rzeczywistego, podczas gdy problem biznesowy dotyczy wyłącznie topologii połączeń i przepływu sygnałów?
- **Bridge words / Signals (EN / PL)**: physical vs topological abstraction, CAD/PCB layout, Net & Pin, Probe Simulation, procedural file parser to Model-Driven Design, "zrzucenie fizycznych detali na rzecz topologii".
- **Alexandrian Essence**:
  - *Forces*: Inżynierowie elektronicy mówili o fizycznych układach scalonych, ścieżkach i płytkach; próba zamodelowania fizycznej geometrii dawała niezrozumiały gąszcz bez wartości dla szukania błędów opóźnień sygnałów (`p. 16–17`).
  - *Therefore*: Odrzuć geometrię fizyczną, wyodrębnij abstrakcję `Net` (dowolny przewodnik łączący zbiór `Pins`), dodaj `Bus` jako grupę `Nets` podlegającą wspólnym regułom projektowym (`Design Rules`) i przepuszczaj przez graf lekkie obiekty `Probe` zliczające przeskoki (`p. 17–20, 41–44`).
- **Twarde reguły i mechanika Evansa**:
  1. Rysowanie prostych diagramów pudełkowo-liniowych wspólnie z ekspertem na tablicy (`Modeling Out Loud`) pozwoliło zweryfikować rozumienie `Net` i `Topology` przed napisaniem pełnego silnika symulacji (`p. 17–19`).
  2. Kontrast kodu na str. `41–44`: proceduralny skrypt czytający plik tekstowy gubi pojęcia `Bus` i `Net`, podczas gdy przypisanie reguł do `AbstractNet` (klasa bazowa dla `Net` i `Bus`) pozwala na deklaratywne sprawdzanie więzów opóźnień.
- **Not this if (Anty-sygnały)**: Fizyczna geometria (np. wykrywanie kolizji 3D przy frezowaniu) *jest* głównym problemem domenowym — wtedy potrzebujesz indeksu przestrzennego, a nie jej odrzucenia!
- **Pitfalls (Pułapki)**: Ślepe mapowanie obiektów fizycznych 1:1 na klasy oprogramowania.
- **Domain Drivers Bridge**: Dokładny odpowiednik przejścia w `SmartSchedule` od opisu „projektów budowlanych i etapów” do czystej topologii grafu zależności skierowanych (`Topological Sort` / `Transitive Closure` w `algorithm-catalog`).
- **Relacje**: Ilustruje: `knowledge-crunching`, `ubiquitous-language`, `model-driven-design`.
- **Source**: [ch01-crunching-knowledge.md](../source/ch01-crunching-knowledge.md#1-crunching-knowledge) (`Evans03.pdf`, p. 16–22) oraz [ch03-binding-model-and-implementation.md](../source/ch03-binding-model-and-implementation.md#example-from-procedural-to-model-driven) (`p. 41–44`).

---

### CASE 2: Cargo Shipping System — Od Taktyki do Strategii (`id: case-cargo-shipping`) — [p. 27–28, 115–132, 145–148, 224–228, 245–248, 300–304, 316–321]
- **Fit (Pytanie rozstrzygające)**: Jak krok po kroku ewoluuje nietrywialny model biznesowy od surowego diagramu klas, przez cięcie asocjacji i granice agregatów, odkrywanie `Itinerary` i `Specification`, aż po `Context Map`, `Segregated Core` i `Responsibility Layers`?
- **Bridge words / Signals (EN / PL)**: Cargo, DeliveryHistory, HandlingEvent low-contention root, RouteSpecification, Itinerary & Leg, RoutingService, Operations vs Capability layers, "ewolucja modelu spedycji morskiej".
- **Alexandrian Essence**:
  - *Forces*: Naiwny model spedycji zaczyna od fizycznych statków i kontenerów oraz dwukierunkowych powiązań każdego z każdym (`Customer <-> Cargo <-> HandlingEvent <-> CarrierMovement`), co blokuje bazę danych i miesza odpowiedzialność prawną z ruchem statków (`p. 116–120, 134`).
  - *Therefore*: Zogniskuj model na śledzeniu i marszrutyzacji `Cargo`: przytnij kierunki asocjacji, wydziel `HandlingEvent` jako osobny `Aggregate Root` niskiej kontencji, ujawnił niejawny plan trasy jako `Itinerary` (`Value Object` złożony z `Legs`) sprawdzany przez `RouteSpecification`, odizoluj silnik wyszukiwania tras za `ACL`/`Service` i ułóż domenę w warstwy `Capability` -> `Operations` -> `Decision Support`.
- **Twarde reguły i mechanika Evansa** (kamienie milowe ewolucji w książce):
  1. **Granice 5 Agregatów (`Ch 7`, `p. 119–121`)**: `Customer`, `Location`, `CarrierMovement`, `Cargo` (zawierające wewnątrz encję lokalną `DeliveryHistory` i `Value Object` `DeliverySpecification`/`RouteSpecification`) oraz **osobny agregat `HandlingEvent`** (aby dziesiątki skanerów portowych rejestrujących wyładunek nie rywalizowały o blokadę na `Cargo`; wariant alternatywny to kolejka MQ do asynchronicznego dopisywania historii, `p. 126–127`!).
  2. **Narodziny `Itinerary` (`Ch 9`, `p. 145–148`)**: Zastąpienie płaskiej tabeli `cargo_bookings` obiektem `Itinerary` zwróconym przez `RoutingService` i spełniającym `RouteSpecification`.
  3. **Kompozytowe Trasy (`Ch 12`, `p. 224–228`)**: Wielomodalna trasa door-to-door modelowana przez wzorzec `COMPOSITE` (`Route` zawierająca podtrasy lądowe i morskie).
  4. **Strategia (`Ch 14–16`)**: `Context Map` między `Booking` a zewnętrznym systemem harmonogramów rejsów (`p. 245–248`), wydzielenie czystego pakietu `Cargo Delivery Core` w `SEGREGATED CORE` (`p. 300–304`) oraz naprawa błędnej zależności `Cargo -> HazMatRoutePolicyService` dzięki `RESPONSIBILITY LAYERS` (`p. 316–321`).
- **Not this if (Anty-sygnały)**: Nie kopiuj podziału `HandlingEvent` poza `Cargo`, jeśli w Twojej domenie rejestracja zdarzenia **musi** natychmiastowo i atomowo zablokować inną komendę na `Cargo` (wtedy to ten sam agregat klasy **Resource Contention**!).
- **Pitfalls (Pułapki)**: Trzymanie kolekcji wszystkich `Cargo` w `Customer` i wszystkich `HandlingEvent` w `CarrierMovement`.
- **Domain Drivers Bridge**: Kompletny poligon wszystkich 4 klas problemów (rejestracja zdarzeń vs reguły alokacji pojemności statku z `OverbookingPolicy` jako **RC** vs integracja z systemem rejsów jako **Integration**).
- **Relacje**: Przekrojowa ilustracja wzorców Części I, II, III i IV.
- **Source**: [ch07-cargo-shipping-example.md](../source/ch07-cargo-shipping-example.md#7-using-the-language-in-an-example-a-cargo-shipping-system) (`Evans03.pdf`, p. 115–132).

---

### CASE 3: Syndicated Loans & Algebra Udziałów `Share Pie` (`id: case-syndicated-loans-share-pie`) — [p. 137–144, 200–206]
- **Fit (Pytanie rozstrzygające)**: Czy obliczenia proporcjonalnych podziałów (kwot, udziałów, kosztów, zasobów) z wieloma wyjątkami i korektami są rozsmarowane po mutowalnych encjach zamiast tworzyć samowystarczalną algebrę `Value Objects`?
- **Bridge words / Signals (EN / PL)**: Loan vs Facility separation, LoanAdjustment smell, SharePie Value Object, AmountPie vs PercentPie, prorated / plus / minus algebraic closure, "kredyty syndykowane i algebra Share Pie".
- **Alexandrian Essence**:
  - *Forces*: W bankowości inwestycyjnej syndykat banków udziela linii kredytowej (`Facility`), ale poszczególne wypłaty transz (`Loan`) mogą odbiegać od pierwotnych proporcji; łatanie tego obiektem `LoanAdjustment` doprowadziło model na skraj załamania (`p. 137–139`).
  - *Therefore*: Rozdziel zobowiązanie ramowe (`Facility`) od konkretnej pożyczki (`Loan`) i wyodrębnij wszechobecne ukryte pojęcie **`SharePie` jako niemutowalny `VALUE OBJECT`** posiadający domknięte, wolne od efektów ubocznych operacje matematyczne (`plus`, `minus`, `prorated`, `transfer`), które w jednej linijce wyrażają rozliczenie dowolnej spłaty, prowizji czy pobrania (`p. 140, 200–206`).
- **Twarde reguły i mechanika Evansa** (kaskada ulepszeń z `Ch 10`, `p. 200–206`):
  1. Krok 1: Oddzielenie metod liczących (`calculatePrincipalPaymentShares`) od komend mutujących (`applyPrincipalPaymentShares`).
  2. Krok 2: Wyłonienie `SharePie` (początkowo jako lokalnej encji wewnątrz agregatu `Loan`, `p. 202`).
  3. Krok 3 (**Kaskada wglądu**, `p. 203–206`): Przekształcenie `SharePie` w niemutowalny **`VALUE OBJECT`** (`STANDALONE CLASS`) z operacjami domkniętymi (`CLOSURE OF OPERATIONS`) i asercjami niezmienników sumy udziałów! Od tej chwili wyliczenie odchylenia pobrania od udziałów w linii kredytowej to dosłownie różnica dwóch „tortów udziałów”.
- **Not this if (Anty-sygnały)**: Zwykłe mnożenie pojedynczej kwoty przez jeden stały procent podatku VAT nie wymaga całej algebry `SharePie` — wystarczy `Money`.
- **Pitfalls (Pułapki)**: Zatrzymanie refaktoryzacji na Kroku 2 (zostawienie `SharePie` jako mutowalnej encji z setterami zamiast domkniętego `Value Objectu`).
- **Domain Drivers Bridge**: Kwintesencja **Deep Model + Functional Core**: trudna domena finansowa staje się trywialnie testowalną algebrą czystych funkcji na niemutowalnych wartościach.
- **Relacje**: Ilustruje: `breakthrough`, `side-effect-free-functions`, `standalone-classes`, `closure-of-operations`, `assertions`, `declarative-design-and-formalisms`.
- **Source**: [ch08-breakthrough.md](../source/ch08-breakthrough.md#8-breakthrough) (`Evans03.pdf`, p. 137–144) oraz [ch10-supple-design.md](../source/ch10-supple-design.md#example-integrating-the-patterns-shares-math) (`p. 200–206`).

---

### CASE 4: Paint Mixing — Od Mutacji do Czystych Funkcji i Kompozytu (`id: case-paint-mixing`) — [p. 173–181, 190, 226]
- **Fit (Pytanie rozstrzygające)**: Jak przekształcić nieczytelną klasę mutującą prymitywy w giętki model pozwalający zarówno symulować wynik operacji na sucho, jak i bezpiecznie śledzić historię mieszania składników?
- **Bridge words / Signals (EN / PL)**: `Paint.paint(Paint)` smell, extracting `PigmentColor` Value Object, explicit post-conditions on `mixIn()`, `StockPaint` vs `MixedPaint` Composite, "refaktoryzacja mieszania farb".
- **Alexandrian Essence**:
  - *Forces*: Pierwotna klasa `Paint` trzymała surowe pola `v, r, y, b` i w metodzie `paint(Paint)` nadpisywała własny stan bez jasności, co dzieje się z dolewaną farbą (`p. 173–175`).
  - *Therefore*: Zmień nazwę na intencjonalne `mixIn(Paint)`, wyciągnij niemutowalny `PigmentColor` z domkniętą funkcją `mixedWith(PigmentColor, ratio)`, obłóż mutację `Paint` jawnymi `ASSERTIONS` (opróżnienie dolewanej puszki), a gdy pojawi się wymóg śledzenia receptury z wielu puszek — zastosuj wzorzec `COMPOSITE` (`MixedPaint` sumująca dynamicznie objętość i kolor ze swoich `StockPaint` składowych, `p. 226`)!
- **Twarde reguły i mechanika Evansa**: Klasyczny czterotakt `Supple Design`: *Intention-Revealing Interface -> Side-Effect-Free Value Object -> Closure of Operations -> Assertions*.
- **Not this if (Anty-sygnały)**: Jeśli nie ma wymogu pamiętania historycznych składników mieszanki, nie wprowadzaj `Composite` (`MixedPaint`), poprzestań na prostym `Paint` + `PigmentColor`!
- **Pitfalls (Pułapki)**: Modyfikowanie argumentu wywołania (`otherPaint`) po cichu bez jawnego kontraktu i testu potwierdzającego ten efekt uboczny.
- **Domain Drivers Bridge**: Doskonały mikro-wzorzec wydzielania czystej logiki domenowej z encji stanowej przed konwersją na `Decider`.
- **Relacje**: Ilustruje: `intention-revealing-interfaces`, `side-effect-free-functions`, `assertions`, `standalone-classes`, `closure-of-operations`, `composite`.
- **Source**: [ch10-supple-design.md](../source/ch10-supple-design.md#example-refactoring-paint-mixing-application-again) (`Evans03.pdf`, p. 173–181).

---

### CASE 5: Chemical Warehouse Packer — Budowanie pod `Specification` (`id: case-chemical-warehouse-packer`) — [p. 166–169, 198–199]
- **Fit (Pytanie rozstrzygające)**: Jak zaprojektować automatyczną alokację/rozmieszczanie zasobów z więzami bezpieczeństwa (np. zakaz łączenia materiałów wybuchowych z lotnymi, wymóg wentylacji lub piasku), aby reguły były czytelne dla ekspertów BHP i jednocześnie sterowały algorytmem pakowania?
- **Bridge words / Signals (EN / PL)**: constraint satisfaction / bin packing with compatibility rules, `ContainerSpecification`, generative Specification, `PackerService`, `subsumes()`, "pakowanie magazynu chemikaliów pod specyfikację".
- **Alexandrian Essence**:
  - *Forces*: Zaszycie reguł kompatybilności chemikaliów wewnątrz algorytmu optymalizatora pakowania czyni kod nieczytelnym i niemożliwym do audytu przez ekspertów domenowych (`p. 166–168`).
  - *Therefore*: Dołącz do każdego produktu chemicznego deklaratywną `ContainerSpecification` (np. wymaganą cechę kontenera `VENTILATED`, `ARMORED`), pozwól sprawdzać `spec.isSatisfiedBy(container)` i przekaż te same obiekty specyfikacji do `WarehousePacker` (`SERVICE`), który rozmieszcza beczki tak, by asercja spełnienia wszystkich specyfikacji była prawdziwa (`p. 167–169`).
- **Twarde reguły i mechanika Evansa**:
  1. Oddziel **deklarację więzów (`ContainerSpecification`)** od **mechanizmu solvera (`WarehousePacker` — `cohesive-mechanisms`)**: dzięki temu prototyp może zacząć od najprostszego zachłannego algorytmu odblokowującego resztę zespołu (`Clearing Development Logjams`, `p. 169`), a optymalizator można ulepszać później bez dotykania reguł domenowych!
- **Not this if (Anty-sygnały)**: Reguła przypisania jest trywialnym słownikiem `1:1` (typ beczki = stały numer magazynu).
- **Pitfalls (Pułapki)**: Mieszanie heurystyk optymalizacji miejsca z twardymi regułami bezpieczeństwa BHP w tej samej klasie.
- **Domain Drivers Bridge**: **Bliźniaczy problem do alokacji zasobów i umiejętności w `SmartSchedule` (`CapabilitySelector` / `Allocation` + solver z `algorithm-catalog`: *Bin Packing / CSP / Bipartite Matching*)!** Reguły dopasowania kompetencji to deklaratywne `Specification`, a silnik przydziału to wymienny `Cohesive Mechanism`.
- **Relacje**: Ilustruje: `specification`, `assertions`, `cohesive-mechanisms`.
- **Source**: [ch09-making-implicit-concepts-explicit.md](../source/ch09-making-implicit-concepts-explicit.md#example-chemical-warehouse-packer) (`Evans03.pdf`, p. 166–169).

---

### CASE 6: Accounting Accruals & HR Payroll Knowledge Level (`id: case-accounting-and-payroll`) — [p. 149–154, 184–187, 208–216, 326–332]
- **Fit (Pytanie rozstrzygające)**: Jak przejść od zawiłego skryptu wsadowego liczącego odsetki/płace do czystego modelu księgowego opartego na *Analysis Patterns* lub dwupoziomowego `Knowledge Level`?
- **Bridge words / Signals (EN / PL)**: nightly batch script smell, Accrual vs Payment vs Fee, Posting Rules, double-entry accounts, EmployeeType Knowledge Level, "ewolucja modelu naliczeń księgowych i reguł płacowych".
- **Alexandrian Essence**:
  - *Forces*: Nocny wsad bankowy mieszał wyliczanie odsetek, opłat i bezpośrednie zapisy księgowe (`p. 149`), a w systemie HR sztywna hierarchia klas `HourlyEmployee` / `SalariedEmployee` zablokowała biznesowi przypisanie administratorom biurowym nowego planu emerytalnego (`p. 327`).
  - *Therefore*: W księgowości rozdziel samo zdarzenie naliczenia (`Accrual` wg `AccrualSchedule`) od `Payment` i oprzyj księgowania na zaadaptowanych wzorcach Fowlera (`Account`, `Entry`, `PostingRule`, `p. 150–154, 208–216`); w HR, gdy reguły przypisań typów muszą być zmieniane elastycznie przez biznes, wprowadź warstwę `KNOWLEDGE LEVEL` (`EmployeeType` sterujący `Employee`, `p. 330–332`).
- **Twarde reguły i mechanika Evansa**: Pokazuje pełny ciąg heurystyk: *Scrutinize Awkwardness -> Read the Book -> Conceptual Contours -> Analysis Patterns -> Knowledge Level (tylko gdy wymagana dynamiczna rekonfiguracja reguł!)*.
- **Not this if (Anty-sygnały)**: Nie przeskakuj od razu do `Knowledge Level`, dopóki zwykłe wydzielenie `AccrualSchedule` / `Strategy` w pełni pokrywa potrzeby zmienności!
- **Pitfalls (Pułapki)**: Nadpisywanie salda pola `balance` w miejscu zamiast dopisywania niemutowalnych wpisów `Entry` (utrata śladu audytowego i możliwości korekt).
- **Domain Drivers Bridge**: Pokazuje różnicę między zmianą reguły w kodzie (`Strategy`) a wyniesieniem konfiguracji reguł do danych zarządzanych przez użytkownika (`Knowledge Level`).
- **Relacje**: Ilustruje: `scrutinize-awkwardness`, `domain-literature-and-experimentation`, `conceptual-contours`, `analysis-patterns`, `knowledge-level`.
- **Source**: [ch11-applying-analysis-patterns.md](../source/ch11-applying-analysis-patterns.md#11-applying-analysis-patterns) (`Evans03.pdf`, p. 208–216) oraz [ch16-large-scale-structure.md](../source/ch16-large-scale-structure.md#example-part-1-employee-payroll-and-pension) (`p. 326–332`).
