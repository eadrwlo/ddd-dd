# Część III: Refaktoryzacja ku Głębszemu Wglądowi i Supple Design (`03-deep-models-and-supple-design`)

Karty operacyjne dla Części III *Refactoring Toward Deeper Insight* (`Rozdziały 8–13`, `p. 133–232`). To serce książki Evansa: pokazuje **jak wydobywać niejawne pojęcia z języka, niezręczności w kodzie i sprzeczności ekspertów** oraz **jak rzeźbić kod (`Supple Design`)**, by nowe odkrycia upraszczały system zamiast go komplikować.

---

## Szybka Matryca Heurystyk Odkrywania i Giętkiego Projektu (Część III)

| Sygnał w rozmowie z biznesem lub zapach w kodzie | Wzorzec / Heurystyka (`id`) | Strony |
|---|---|---|
| Drobne poprawki już nie wystarczają, ale nagły skok do nowego modelu niesie ryzyko przed wdrożeniem | `BREAKTHROUGH REFACTORING` (`breakthrough`) | p. 136–144 |
| Ekspert używa zwięzłego słowa, którego nie ma nigdzie w klasach ani metodach | `LISTEN TO LANGUAGE` (`listen-to-language`) | p. 145–148 |
| Jeden kawałek kodu obrasta w coraz trudniejsze warunki, wyjątki i klejenie danych | `SCRUTINIZE AWKWARDNESS` (`scrutinize-awkwardness`) | p. 148–151 |
| Dwóch ekspertów domenowych twierdzi rzeczy jawnie ze sobą sprzeczne | `CONTEMPLATE CONTRADICTIONS` (`contemplate-contradictions`) | p. 152–153 |
| Zespół wymyśla od zera pojęcia w dziedzinie mającej bogatą literaturę (np. księgowość, logistyka) | `READ THE BOOK & TRY AGAIN` (`domain-literature-and-experimentation`) | p. 153–154 |
| Reguła ograniczenia ginie wewnątrz proceduralnej pętli albo ważny proces biznesowy jest ukryty | `EXPLICIT CONSTRAINTS & PROCESSES` (`explicit-constraints-and-processes`) | p. 155–157 |
| Ta sama reguła boolowska służy do walidacji, filtrowania/SQL i generowania rozwiązań | `SPECIFICATION` (`specification`) | p. 158–169 |
| Aby wywołać metodę, programista musi otworzyć jej ciało i sprawdzić *jak* ona działa | `INTENTION-REVEALING INTERFACES` (`intention-revealing-interfaces`) | p. 172–174 |
| Wywołanie metody liczącej po cichu mutuje pola obiektów, utrudniając składanie i testy | `SIDE-EFFECT-FREE FUNCTIONS` (`side-effect-free-functions`) | p. 175–178 |
| Efekty uboczne delegacji są ukryte — trzeba śledzić całe drzewo wywołań, by poznać gwarancje stanu | `ASSERTIONS` (`assertions`) | p. 179–182 |
| Każda nowa funkcja zmusza do rozcinania tych samych klas albo składania zbyt drobnych atomów | `CONCEPTUAL CONTOURS` (`conceptual-contours`) | p. 183–187 |
| Zrozumienie jednej klasy w pakiecie wymaga jednoczesnego czytania siedmiu innych | `STANDALONE CLASSES` (`standalone-classes`) | p. 188–189 |
| Operacja łącząca dwa obiekty tego samego pojęcia może zwrócić ten sam typ bez nowych zależności | `CLOSURE OF OPERATIONS` (`closure-of-operations`) | p. 190–191 |
| Składanie reguł/obliczeń przypomina algebrę lub znany formalizm matematyczny/grafowy | `DECLARATIVE DESIGN & FORMALISMS` (`declarative-design-and-formalisms`) | p. 192–200 |
| Problem przypomina klasyczny problem księgowy, magazynowy lub alokacyjny opisany przez Fowlera | `APPLYING ANALYSIS PATTERNS` (`analysis-patterns`) | p. 207–217 |
| Proces biznesowy ma wymienne warianty reguł sterujących (np. nadrezerwacja, wycena) | `STRATEGY (AKA POLICY)` (`strategy-policy`) | p. 219–222 |
| Pojęcie domenowe ma naturalną rekurencyjną strukturę „całość składa się z takich samych części” | `COMPOSITE (AND WHY NOT FLYWEIGHT)` (`composite`) | p. 223–229 |

---

### BREAKTHROUGH REFACTORING (`id: breakthrough`) — [p. 136–144]
- **Fit (Pytanie rozstrzygające)**: Czy ciąg drobnych refaktoryzacji odsłonił głębszą abstrakcję domenową, której wdrożenie radykalnie uprości kod i język kosztem dużej, skoncentrowanej przebudowy?
- **Bridge words / Signals (EN / PL)**: non-linear insight return, shallow-to-deep model jump, release risk vs model debt, Share Pie breakthrough, cascade of insights, "przełom modelarski", skokowe uproszczenie modelu, dylemat dużej refaktoryzacji przed wydaniem.
- **Alexandrian Essence**:
  - *Forces*: Zwrot z refaktoryzacji nie jest liniowy — długie okresy małych poprawek przygotowują grunt pod nagły wgląd w *Deep Model*, który często pojawia się w ryzykownym momencie projektu (np. tuż przed deadline'em), ale zaniechanie go utrwala karkołomne obejścia (`Loan Adjustment` na str. `138–141`).
  - *Therefore*: Nie czekaj na „pełną pewność” przed startem i nie forsuj przełomu sztucznie — utrzymuj dyscyplinę `UBIQUITOUS LANGUAGE` i małych ulepszeń, a gdy pojawi się klarowny głębszy model (jak `Facility` oddzielone od `Loan` + wspólna algebra udziałów `SharePie`), chłodno oceń ryzyko i odważnie przebuduj kod do nowego modelu (`p. 141–144`).
- **Twarde reguły i mechanika Evansa**:
  1. Przełom niemal zawsze polega na zastąpieniu skomplikowanego łatania wyjątków **jednym brakującym pojęciem o wyższej mocy wyjaśniającej** (`SharePie` reprezentujące podział dowolnej wartości między wierzycieli zastąpiło ręczną synchronizację udziałów w transzach kredytu syndykowanego, `p. 139–140`).
  2. Nowy głęboki model stabilizuje się na chwilę na wyższym plateau, po czym natychmiast otwiera *kaskadę kolejnych odkryć* (np. jawny obiekt `Transaction`, `p. 144, 204`).
  3. **Kiedy odpuścić przełom (`p. 141–142`)**: Jeśli zespół nie ma pokrycia testami, zmiana rozlewa się poza wyizolowaną warstwę domenową lub dotyczy pobocznego `GENERIC SUBDOMAIN`, ustabilizuj obecny model zamiast ryzykować katastrofę wdrożenia.
- **Not this if (Anty-sygnały)**:
  - Przebudowa wynika z chęci napisania „czystszego technicznie frameworka” bez żadnej zmiany w rozumieniu pojęć przez ekspertów domenowych → to złocenie techniczne (*gold-plating*), nie `breakthrough`!
- **Pitfalls (Pułapki)**: Paraliż analityczny w poszukiwaniu „genialnego modelu” na starcie projektu przed napisaniem pierwszej wersji kodu (`p. 143` — *Focus on Basics*); traktowanie momentu kryzysu modelu jako porażki zamiast najlepszej okazji do przełomu (`p. 232`).
- **Domain Drivers Bridge**: Rdzeń Modułu 03 (*Deep Models*) — moment, w którym zamiast dokładać kolejne flagi i warunki brzegowe, odkrywamy ukryty izomorfizm problemu (np. sprowadzenie zależności etapów w `SmartSchedule` do grafu skierowanego lub harmonogramowania przedziałowego).
- **Relacje**: Upstream: `knowledge-crunching`, `hands-on-modelers` · Napędzany przez: `listen-to-language`, `scrutinize-awkwardness`, `contemplate-contradictions` · Utrwalany przez: `conceptual-contours`, `core-domain`.
- **Source**: [ch08-breakthrough.md](../source/ch08-breakthrough.md#8-breakthrough) (`Evans03.pdf`, p. 136–144).

---

### LISTEN TO LANGUAGE (`id: listen-to-language`) — [p. 145–148]
- **Fit (Pytanie rozstrzygające)**: Czy eksperci domenowi używają w rozmowie zwięzłego terminu opisującego złożone zjawisko (lub dyskretnie poprawiają Twoje słownictwo), podczas gdy w kodzie odpowiada mu jedynie luźny zbiór kolumn lub procedur?
- **Bridge words / Signals (EN / PL)**: missing domain term in code, expert word-choice correction, puzzled look disappears, Itinerary & Leg discovery, "ekspert używa słowa, którego nie ma w kodzie", sklejanie danych z wielu tabel pod raport.
- **Alexandrian Essence**:
  - *Forces*: Programiści często traktują ważne pojęcia biznesowe jako „zwykły wydruk z tabeli znormalizowanych wierszy”, przez co gubią spójny obiekt, na którym naturalnie wieszają się nowe reguły (`p. 145–146`).
  - *Therefore*: Nasłuchuj słów ekspertów: gdy pojawia się termin zwięźle wyrażający złożoną ideę (np. `Itinerary` — plan podróży ładunku składający się z odcinków `Leg`, zamiast surowych wierszy tabeli `cargo_bookings`), uczyń go jawną klasą w modelu i kodzie (`p. 145–148`).
- **Twarde reguły i mechanika Evansa**:
  1. To **nie jest** naiwna reguła „każdy rzeczownik staje się klasą” — usłyszane słowo to jedynie *trop śledczy* do sesji `knowledge-crunching` (`p. 145`).
  2. Podwójny sygnał alarmowy: gdy **zarówno eksperci, jak i programiści** używają na co dzień na spotkaniach słowa, którego nie ma nigdzie w nazwach klas i metod!
  3. Korzyści z wyłonienia `Itinerary` (`p. 147–148`): jawny kontrakt wyjściowy `RoutingService`, odciążenie `Cargo` ze szczegółów harmonogramu statków i wspólny termin w `UBIQUITOUS LANGUAGE` łączący booking z operacjami portowymi.
- **Not this if (Anty-sygnały)**:
  - Słowo jest czysto prezentacyjną etykietą lub grupowaniem na ekranie bez żadnych reguł zachowania → nie twórz sztucznej encji z relacjami (zwykła projekcja odczytowa / etykieta w klasie **Transformation & Presentation**).
- **Pitfalls (Pułapki)**: Ignorowanie różnicy między terminem eksperta (`Itinerary` z datami przeładunków) a techniczną odpowiedzią developera („przecież to jest znormalizowane w joinie do `vessel_voyage`”, `p. 146`).
- **Domain Drivers Bridge**: W pipeline'ie AI z kursu (`dd-ai/002` i `004`) to dokładnie analiza dosłownych cytatów w `corpus.md` i *bridge words* prowadząca do odkrycia brakujących pojęć i granic obszarów.
- **Relacje**: Upstream: `ubiquitous-language` · Współpracuje z: `scrutinize-awkwardness`, `contemplate-contradictions`.
- **Source**: [ch09-making-implicit-concepts-explicit.md](../source/ch09-making-implicit-concepts-explicit.md#listen-to-language) (`Evans03.pdf`, p. 145–148).

---

### SCRUTINIZE AWKWARDNESS (`id: scrutinize-awkwardness`) — [p. 148–151]
- **Fit (Pytanie rozstrzygające)**: Czy w konkretnym miejscu kodu każde nowe wymaganie wymusza nieproporcjonalnie zawiłe warunki i łatki, podczas gdy ekspert biznesowy wcale nie uważa tego obszaru za trudny?
- **Bridge words / Signals (EN / PL)**: convoluted conditionals, rigid calculator class, missing intermediate concept, Accrual vs Payment separation, "kod w tym miejscu puchnie przy każdej zmianie", nieporadne wyliczenia w pętli.
- **Alexandrian Essence**:
  - *Forces*: Brakujące pojęcie nie zawsze pojawia się od razu w rozmowie — czasem objawia się jako narastające tarcie, sztywność i brzydota w konkretnym module obliczeniowym (`p. 148`).
  - *Therefore*: Zamiast łatać niezręczny fragment kolejnym `if`-em, zbadaj go wspólnie z ekspertem pod kątem brakujących pojęć pośrednich, które rozdzielą splątane odpowiedzialności (`p. 148–151`).
- **Twarde reguły i mechanika Evansa**:
  1. Przykład naliczania odsetek i opłat (`Asset.calculateInterestForDate()`, `p. 149–151`): Niezręczność nocnego wsadu wynikała ze sklejenia w jednej metodzie *naliczania należności* z jej *księgowaniem* i z ukrycia faktu, że odsetki oraz prowizje łączy wspólna abstrakcja `Accrual` (naliczenie w czasie wg `AccrualSchedule`), niezależna od późniejszego `Payment`.
  2. Szukaj symetrii: jeśli dwie metody robią prawie to samo dla różnych typów danych (`interest` vs `fees`), zapytaj eksperta, jakim wspólnym pojęciem określa wynik obu procesów.
- **Not this if (Anty-sygnały)**:
  - Trudność wynika wyłącznie ze złożonego algorytmu matematycznego/grafowego, podczas gdy pojęcia biznesowe są już krystalicznie czyste → wydziel sam algorytm do `cohesive-mechanisms`.
- **Pitfalls (Pułapki)**: Czysto mechaniczne rozbijanie długiej metody na 10 prywatnych podmetod bez nazwania ukrytego obiektu domenowego (`p. 202`).
- **Domain Drivers Bridge**: Heurystyka „szukaj tam, gdzie boli kod” — wysokie dynamiczne *Connascence* (np. *Connascence of Value / Meaning / Algorithm*) między klasami niemal zawsze sygnalizuje brakujący koncept domenowy.
- **Relacje**: Upstream: `hands-on-modelers` · Leads to: `conceptual-contours`, `analysis-patterns`.
- **Source**: [ch09-making-implicit-concepts-explicit.md](../source/ch09-making-implicit-concepts-explicit.md#scrutinize-awkwardness) (`Evans03.pdf`, p. 148–151).

---

### CONTEMPLATE CONTRADICTIONS (`id: contemplate-contradictions`) — [p. 152–153]
- **Fit (Pytanie rozstrzygające)**: Czy dwóch ekspertów domenowych (lub ten sam ekspert w dwóch scenariuszach) wypowiada zdania logicznie sprzeczne na temat tego samego pojęcia lub reguły?
- **Bridge words / Signals (EN / PL)**: conflicting expert statements, domain paradox, Galileo falling bodies analogy, reconciliation vs context split, "sprzeczności w wymaganiach", "jeden dział mówi A, drugi nie-A".
- **Alexandrian Essence**:
  - *Forces*: Różni eksperci patrzą na rzeczywistość biznesową przez pryzmat swoich ról i skrótów myślowych; zignorowanie sprzeczności lub uśrednienie jej przez programistę daje niespójny kod pełen błędów brzegowych (`p. 152`).
  - *Therefore*: Potraktuj każdą sprzeczność w wypowiedziach ekspertów jako kopalnię złota — drąż wspólnie z nimi, w jaki sposób oba twierdzenia mogą dotyczyć tej samej rzeczywistości zewnętrznej (`p. 152–153`).
- **Twarde reguły i mechanika Evansa**:
  1. Analogia paradoksu Galileusza (`p. 152` — spadająca cegła vs dwie połówki połączone nitką): rozwikłanie sprzeczności ujawnia głębszy, bardziej fundamentalny model (opór ośrodka vs grawitacja).
  2. **Dwa możliwe wyniki analizy sprzeczności (`p. 153`)**:
     - *Wynik A (Głębszy model wspólny)*: odkrycie niejawnego warunku lub pojęcia (np. różnicy między rezerwacją handlową a fizyczną alokacją zasobu), które godzi oba zdania.
     - *Wynik B (Granica kontekstów)*: sprzeczność nie jest błędem logicznym, lecz dowodem, że rozmówcy operują w dwóch różnych `BOUNDED CONTEXTS`, które należy rozdzielić zamiast unifikować!
- **Not this if (Anty-sygnały)**:
  - Jeden z rozmówców po prostu nie zna aktualnego przepisu i po konfrontacji wycofuje swoje zdanie → zwykła korekta faktu, nie paradoks modelarski.
- **Pitfalls (Pułapki)**: Samowolne wybranie przez programistę „wersji jednego eksperta” bez konfrontacji obu perspektyw; ukrywanie sprzeczności pod flagą konfiguracyjną.
- **Domain Drivers Bridge**: Bezpośredni fundament narzędzia wykrywania sprzeczności w `dd-ai/002` (`contradictions/`) oraz heurystyk rozbijania modeli w Module 05 kursu Domain Drivers!
- **Relacje**: Upstream: `knowledge-crunching` · Leads to: `breakthrough` (gdy jednoczy w *Deep Model*) lub `bounded-context` (gdy ujawnia dwie domeny).
- **Source**: [ch09-making-implicit-concepts-explicit.md](../source/ch09-making-implicit-concepts-explicit.md#contemplate-contradictions) (`Evans03.pdf`, p. 152–153).

---

### READ THE BOOK & TRY, TRY AGAIN (`id: domain-literature-and-experimentation`) — [p. 153–154]
- **Fit (Pytanie rozstrzygające)**: Czy modelowana dziedzina posiada już skodyfikowaną teorię branżową/podręcznikową, która może oszczędzić tygodni błądzenia, pod warunkiem przetestowania jej w działającym kodzie?
- **Bridge words / Signals (EN / PL)**: domain textbooks, industry standards, accounting theory, iterative prototyping, "podręcznik dziedzinowy", "nie wymyślaj księgowości od zera", eksperymentalna refaktoryzacja.
- **Alexandrian Essence**:
  - *Forces*: Eksperci w firmie często znają tylko lokalne zwyczaje swojego działu i nie potrafią wyartykułować ogólnej teorii; z drugiej strony samo czytanie książek bez kodowania tworzy akademickie potwory (`p. 153–154`).
  - *Therefore*: Sięgaj bezpośrednio do literatury przedmiotu danej branży (księgowość, logistyka, finanse, badania operacyjne), konfrontuj przeczytane abstrakcje z ekspertem firmy i bezwzględnie weryfikuj każdy wariant przez wielokrotne eksperymenty w kodzie (*Try, Try Again*, `p. 153–154`).
- **Twarde reguły i mechanika Evansa**:
  1. W przykładzie naliczania odsetek (`p. 153–154`) krótka lektura podstaw rachunkowości memoriałowej (*accrual-basis accounting*) natychmiast dostarczyła spójnego słownika (`Receivable`, `Deferred Revenue`, konta księgowe), oczyszczając zagmatwany model obiektowy.
  2. Nie wdrażaj całej teorii podręcznikowej hurtowo — przefiltruj ją przez `knowledge-crunching` z ekspertem projektu.
- **Not this if (Anty-sygnały)**:
  - Budujesz unikalny, innowacyjny proces stanowiący nowatorski `core-domain`, którego nie opisuje żaden podręcznik → opieraj się na eksperymentach z ekspertami (`Try, Try Again`).
- **Pitfalls (Pułapki)**: Ślepe kopiowanie ogólnego standardu branżowego (np. pełnego modelu telekomunikacyjnego lub HL7) bez destylacji do potrzeb konkretnego kontekstu.
- **Domain Drivers Bridge**: W kursie odpowiada sięganiu po katalog algorytmów Skieny (`algorithm-catalog`) i klasyczną literaturę projektową zamiast wynajdywania koła na nowo.
- **Relacje**: Upstream: `knowledge-crunching` · Leads to: `analysis-patterns`, `declarative-design-and-formalisms`.
- **Source**: [ch09-making-implicit-concepts-explicit.md](../source/ch09-making-implicit-concepts-explicit.md#read-the-book) (`Evans03.pdf`, p. 153–154).

---

### EXPLICIT CONSTRAINTS & PROCESSES (`id: explicit-constraints-and-processes`) — [p. 155–157]
- **Fit (Pytanie rozstrzygające)**: Czy istotne ograniczenia (niezmienniki pojemności/dopuszczalności) oraz nazwane przez biznes procesy są widoczne jako osobne metody lub obiekty, zamiast rozpuszczać się w proceduralnych instrukcjach warunkowych?
- **Bridge words / Signals (EN / PL)**: buried invariant in setter, constraint method extraction, reified domain process, OverbookingPolicy, RoutingService, "ukryty warunek w kodzie", wydzielenie metody niezmiennika, proces jako obiekt domenowy.
- **Alexandrian Essence**:
  - *Forces*: Ograniczenia (*constraints*) zaszyte w środku metod mutujących (np. ciche przycinanie `contents = min(capacity, x)` w klasie `Bucket`, `p. 155`) stają się niewidoczne i pękają wraz z rozrostem reguł; podobnie proceduralne procesy bez reprezentacji obiektowej wypadają z języka modelu (`p. 156–157`).
  - *Therefore*: Wyodrębnij każde istotne ograniczenie do jawnie nazwanej metody (np. `guaranteedToHold()` / `constrainedToCapacity()`) lub dedykowanego obiektu (`OverbookingPolicy`, `SPECIFICATION`), a procesy, o których rozmawia biznes i które mają alternatywne sposoby wykonania, zamodeluj jako jawny `SERVICE` ze `STRATEGY` (`p. 155–157`).
- **Twarde reguły i mechanika Evansa**:
  1. **Kiedy wydzielić ograniczenie z metody do osobnej klasy (`p. 156`)**: (a) ocena warunku wymaga danych spoza naturalnej definicji klasy, (b) ta sama reguła pojawia się w wielu miejscach lub klasach, (c) wokół ograniczenia toczy się intensywna rozmowa biznesowa, choć w kodzie ginie ono w procedurze.
  2. **Które procesy modelować jawnie, a które ukryć (`p. 157`)**: Zadaj pytanie: *„Czy ten algorytm/proces jest częścią UBIQUITOUS LANGUAGE, czy ma więcej niż jedną sensowną wersję biznesową?”* Jeśli jest tylko technicznym mechanizmem (np. wewnętrzne sortowanie), ukryj go za prostą metodą; jeśli biznes rozróżnia sposoby marszrutyzacji, uczyń z niego jawny `SERVICE` + `strategy-policy`.
- **Not this if (Anty-sygnały)**:
  - Ograniczenie jest trywialną walidacją typu/niepustości pojedynczego pola bez znaczenia domenowego → zwykła asercja w konstruktorze `value-object`.
- **Pitfalls (Pułapki)**: Tworzenie klas `*Process` dla każdego kroku technicznego algorytmu (niszczy obiektowość i zamienia kod w diagram blokowy).
- **Domain Drivers Bridge**: Bezpośrednie przełożenie żółtych/fioletowych karteczek *Policy* i czerwonych *Hotspots / Reguł* z Event Stormingu na jawne obiekty polityk i predykatów w kodzie.
- **Relacje**: Upstream: `listen-to-language`, `service` · Leads to: `specification`, `strategy-policy`, `assertions`.
- **Source**: [ch09-making-implicit-concepts-explicit.md](../source/ch09-making-implicit-concepts-explicit.md#explicit-constraints) (`Evans03.pdf`, p. 155–157).

---

### SPECIFICATION (`id: specification`) — [p. 158–169]
- **Fit (Pytanie rozstrzygające)**: Czy reguła biznesowa ma postać predykatu odpowiadającego na pytanie *„czy obiekt X spełnia kryterium Y?”* i musi być składana logicznie lub używana spójnie do walidacji, wyszukiwania w `Repository` albo budowania rozwiązania na zamówienie?
- **Bridge words / Signals (EN / PL)**: boolean business predicate, isSatisfiedBy, validation + SQL query + generation unified rule, combinable rules (AND/OR/NOT), subsumption, RouteSpecification, ContainerSpecification, "predykat biznesowy", składanie reguł walidacji i filtrowania.
- **Alexandrian Essence**:
  - *Forces*: Reguły kwalifikacji i walidacji szybko mnożą się i wykraczają poza odpowiedzialność pojedynczej encji (`Invoice`, `Cargo`, `Drum`), a wypchnięcie ich do warstwy aplikacji lub surowych zapytań SQL rozbija model domenowy i duplikuje tę samą regułę w 3 różnych miejscach (`p. 158`).
  - *Therefore*: Zdefiniuj wyspecjalizowane, predykatowe `VALUE OBJECTS` implementujące wzorzec `SPECIFICATION` z metodą testującą spełnienie kryteriów (`isSatisfiedBy(candidate)`), możliwe do łączenia operatorami logicznymi w stylu deklaratywnym (`p. 159, 193–199`).
- **Twarde reguły i mechanika Evansa**:
  1. **Trzy kanoniczne zastosowania `SPECIFICATION` (`p. 160–169`)**:
     - **Validation (`p. 161`)**: sprawdzenie, czy obiekt spełnia warunek (np. `delinquentInvoiceSpec.isSatisfiedBy(invoice)` lub `routeSpec.isSatisfiedBy(itinerary)`).
     - **Selection / Querying (`p. 162–165`)**: przekazanie `Specification` do `REPOSITORY` (`findSatisfying(spec)`). Evans uczciwie omawia kompromis RDBMS: pętla w RAM działa tylko dla małych zbiorów; dla dużych tabel stosuje się *double dispatch* (`asSql()` na specyfikacji lub dedykowane metody na `Repository` wywoływane przez specyfikację, by nie rozsiewać SQL po warstwie domeny!).
     - **Building to Order / Generating (`p. 165–169`)**: przekazanie `Specification` do generatora/`Factory`/`Service`, który konstruuje lub konfiguruje rozwiązanie spełniające zadane więzy (`RoutingService.route(routeSpec)` lub `WarehousePacker` rozmieszczający beczki chemikaliów wg `ContainerSpecification` — np. wymóg wentylacji lub piasku absorpcyjnego bez dyktowania konkretnego kontenera!).
  2. **Rozszerzenia deklaratywne i `subsumes()` (`p. 193–199`)**: Specyfikacje można składać w drzewa `AndSpecification`, `OrSpecification`, `NotSpecification` (`composite`), a metoda `newSpec.subsumes(oldSpec)` pozwala sprawdzić, czy nowa specyfikacja jest co najmniej tak restrykcyjna jak poprzednia bez testowania każdego kandydata z osobna!
- **Not this if (Anty-sygnały)**:
  - Prosty, stały warunek sprawdzany tylko w jednym miejscu wewnątrz jednej encji → zwykła metoda boolowska na tej klasie (`explicit-constraints-and-processes`), nie buduj hierarchii `Specification` na zapas!
  - Reguła nie zwraca `bool`, lecz oblicza kwotę, rabat lub wybiera algorytm działania → użyj `strategy-policy`.
- **Pitfalls (Pułapki)**: Przeciekanie dialektu SQL bezpośrednio do klas domenowych `Specification` (zamiast trzymania szczegółów tabel w `Repository`, `p. 163–165`); budowanie ciężkiego generycznego frameworka `And/Or/Not` zanim pojawi się realna potrzeba składania reguł w runtime (`p. 196`).
- **Domain Drivers Bridge**: Spina deklaratywne wyrażenie *„CO jest dopuszczalne”* w domenie z silnikami algorytmicznymi (*„JAK znaleźć dopuszczalny przydział”* — np. przekazanie więzów kompatybilności zasobów i okien czasowych do solvera CSP/grafowego w `SmartSchedule`).
- **Relacje**: Upstream: `value-object`, `explicit-constraints-and-processes` · Współpracuje z: `repository`, `factory`, `composite`, `declarative-design-and-formalisms`.
- **Source**: [ch09-making-implicit-concepts-explicit.md](../source/ch09-making-implicit-concepts-explicit.md#specification) (`Evans03.pdf`, p. 158–169) oraz [ch10-supple-design.md](../source/ch10-supple-design.md#extending-specifications-in-a-declarative-style) (`p. 193–199`).

---

### INTENTION-REVEALING INTERFACES (`id: intention-revealing-interfaces`) — [p. 172–174]
- **Fit (Pytanie rozstrzygające)**: Czy nazwy klas, metod i parametrów komunikują klientowi wyłącznie **cel i efekt domenowy**, tak że programista-klient nigdy nie musi zaglądać do środka implementacji, by bezpiecznie ich użyć?
- **Bridge words / Signals (EN / PL)**: leaky how-based naming, cognitive friction, client-first TDD, encapsulation of mechanism, `Paint.paint(Paint)` -> `Paint.mixIn(Paint)`, "nazwy zdradzające implementację", konieczność czytania ciała metody przed użyciem.
- **Alexandrian Essence**:
  - *Forces*: Jeśli programista używający komponentu musi analizować jego wnętrze, by zgadnąć co robi metoda i jakie ma skutki, cała wartość hermetyzacji przepada, a przypadkowe zachowania implementacji zaczynają być traktowane jak kontrakt (`p. 172`).
  - *Therefore*: Nazywaj klasy, operacje i typy argumentów w `UBIQUITOUS LANGUAGE` tak, by opisywały **efekt i przeznaczenie**, bez jakichkolwiek odniesień do algorytmu wykonania; pisz test jednostkowy z perspektywy klienta zanim napiszesz implementację (`p. 172`).
- **Twarde reguły i mechanika Evansa**:
  1. W przykładzie mieszania farb (`p. 173–174`) metoda `paint.paint(Paint)` z polami `v`, `r`, `y`, `b` zmusza do czytania arytmetyki; zamiana na `paint.mixIn(Paint)` i wydzielenie pojęcia koloru od razu komunikuje intencję w języku domeny.
  2. Ukrywaj mechanizmy techniczne i struktury danych za pojęciami domenowymi: interfejs publiczny powinien mówić o regułach, specyfikacjach i wartościach, nie o tablicach bajtów, kursorach czy mapach skrótów.
- **Not this if (Anty-sygnały)**:
  - Piękna nazwa na fasadzie przykrywa chaotyczne, pełne ukrytych mutacji wnętrze → sam `intention-revealing-interfaces` bez `assertions` i `side-effect-free-functions` staje się kłamliwą obietnicą!
- **Pitfalls (Pułapki)**: Nazwy typu `processData()`, `handleLoanFlag()`, `executeRuleEngine()`; przyjmowanie surowych typów prymitywnych (`double`, `Map<Object, Object>`) zamiast nazwanych `VALUE OBJECTS`.
- **Domain Drivers Bridge**: Obniża *Connascence of Meaning* i stanowi warunek konieczny na granicy każdego autonomicznego modułu oraz przed każdym `cohesive-mechanisms`.
- **Relacje**: Upstream: `ubiquitous-language` · Fundament `Supple Design` współpracujący z: `side-effect-free-functions`, `assertions`.
- **Source**: [ch10-supple-design.md](../source/ch10-supple-design.md#intention-revealing-interfaces) (`Evans03.pdf`, p. 172–174).

---

### SIDE-EFFECT-FREE FUNCTIONS (`id: side-effect-free-functions`) — [p. 175–178]
- **Fit (Pytanie rozstrzygające)**: Czy złożone obliczenia i kombinacje reguł zostały wydzielone do operacji zwracających wynik bez jakichkolwiek zmian obserwowalnego stanu, a mutacje (`commands`) są od nich rygorystycznie oddzielone i maksymalnie proste?
- **Bridge words / Signals (EN / PL)**: Command-Query Separation (CQS), hidden state mutation during calculation, combinatory side-effect risk, extracting immutable Value Object calculations, `PigmentColor.mixedWith()`, Functional Core, "efekty uboczne w obliczeniach", bezpieczne składanie funkcji.
- **Alexandrian Essence**:
  - *Forces*: Składanie wielu operacji mutujących stan tworzy nieprzewidywalną eksplozję interakcji — wywołujący musi śledzić kaskady delegacji, co nakłada niski sufit na złożoność logiki, którą zespół jest w stanie bezpiecznie zbudować (`p. 175`).
  - *Therefore*: Umieść jak największą część logiki programu w czystych funkcjach zwracających wynik bez efektów ubocznych; rygorystycznie odseparuj proste `commands` (modyfikujące stan i niezwracające danych domenowych), a złożone wyliczenia przenieś do niemutowalnych `VALUE OBJECTS` (`p. 175`).
- **Twarde reguły i mechanika Evansa**:
  1. **Wzorcowa refaktoryzacja Evansa (`Paint` -> `PigmentColor`, `p. 176–178`)**: W pierwotnym `Paint.mixIn(other)` metoda jednocześnie liczyła proporcje barwników i niszczyła stan `Paint`. Wydzielenie niemutowalnego `VALUE OBJECT` `PigmentColor` z czystą funkcją `mixedWith(PigmentColor, double ratio) -> PigmentColor` sprawiło, że najtrudniejsza matematyka stała się w 100% bezpieczna do testowania, podglądu symulacyjnego („jaki wyjdzie kolor, zanim naprawdę zmieszam puszki farby?”) i wielokrotnego składania, a `Paint.mixIn(Volume)` skurczyło się do 2-linijkowej komendy!
  2. Dla istniejących `ENTITIES`: oddziel metodę liczącą (zwracającą `Value Object` dystrybucji, np. `calculatePrincipalPaymentShares()`, `p. 201`) od prostej komendy aplikującej zmianę (`applyPrincipalPaymentShares()`).
- **Not this if (Anty-sygnały)**:
  - Operacja z definicji ma zarejestrować zmianę cyklu życia w encji → to jest `command`; nie udawaj, że jest funkcją, lecz opisz jej efekt przez `assertions` i uprość jej ciało przez uprzednie wyliczenie nowej wartości w czystej funkcji!
- **Pitfalls (Pułapki)**: Metody typu `calculateAndSave()` lub gettery leniwie modyfikujące stan biznesowy innych obiektów; zwracanie mutowalnych wewnętrznych kolekcji bez kopii obronnej lub niemutowalnego typu.
- **Domain Drivers Bridge**: Bezpośredni korzeń architektoniczny wzorca **Functional Core / Imperative Shell (`Decider`)** z `dd-ai/008` oraz całej klasy **Transformation & Presentation** (czysto funkcyjne potoki danych).
- **Relacje**: Upstream: `value-object`, `intention-revealing-interfaces` · Leads to: `closure-of-operations`, `standalone-classes`, `assertions`.
- **Source**: [ch10-supple-design.md](../source/ch10-supple-design.md#side-effect-free-functions) (`Evans03.pdf`, p. 175–178).

---

### ASSERTIONS (`id: assertions`) — [p. 179–182]
- **Fit (Pytanie rozstrzygające)**: Czy warunki końcowe (*post-conditions*) komend mutujących stan oraz niezmienniki klas i agregatów są wyrażone jawnie (w kodzie, typach lub testach automatycznych), dzięki czemu programista rozumie skutki komendy bez śledzenia jej delegacji?
- **Bridge words / Signals (EN / PL)**: Design by Contract, post-conditions, pre-conditions, aggregate invariants, implicit side-effects in commands, unit tests as executable assertions, "jawne niezmienniki i warunki końcowe", gwarancje po wykonaniu komendy.
- **Alexandrian Essence**:
  - *Forces*: Nawet po wydzieleniu czystych funkcji w systemie pozostają `commands` zmieniające stan encji; jeśli ich skutki uboczne wynikają jedynie niejawnie z kodu wewnętrznych delegacji, hermetyzacja znów pęka i programista musi śledzić wykonanie linijka po linijce (`p. 179`).
  - *Therefore*: Sformułuj jawnie warunki końcowe operacji oraz niezmienniki klas i `AGGREGATES` — bezpośrednio w języku programowania lub w automatycznych testach jednostkowych — i szukaj modeli o tak spójnych pojęciach, by oczekiwane asercje narzucały się intuicyjnie (`p. 179`).
- **Twarde reguły i mechanika Evansa**:
  1. W przykładzie `Paint.mixIn(otherPaint)` (`p. 180–181`) bez jawnej asercji klient nie wie, co dzieje się z argumentem `otherPaint` po dolaniu (czy jego objętość spada do zera, czy zostaje nietknięta!). Dodanie jawnego post-condition: *objętość `this` rośnie o `other.volume`, a `other.volume == 0`* usuwa dwuznaczność i chroni przed błędami.
  2. Asercje opisują **stan**, a nie procedurę — dlatego są łatwe do weryfikacji w testach jednostkowych i pozwalają bezpiecznie podmieniać implementacje podklas.
- **Not this if (Anty-sygnały)**:
  - Operacja w ogóle nie musi mutować stanu → zamiast obkładać mutację asercjami, zamień ją na `side-effect-free-functions` na `value-object`!
- **Pitfalls (Pułapki)**: Spisywanie niezmienników wyłącznie w martwym dokumencie tekstowym bez egzekwowania ich w kodzie/testach agregatu.
- **Domain Drivers Bridge**: W kursie odpowiada twardym testom niezmienników na granicy `Aggregate` / `Decidera` (np. kontrakt zachowania w `behavior-preservation-contract` w `dd-ai/008` i ochrona niezmienników datowych/zasobowych w **Resource Contention**).
- **Relacje**: Upstream: `intention-revealing-interfaces`, `side-effect-free-functions`, `aggregate` · Wspiera: `declarative-design-and-formalisms`.
- **Source**: [ch10-supple-design.md](../source/ch10-supple-design.md#assertions) (`Evans03.pdf`, p. 179–182).

---

### CONCEPTUAL CONTOURS (`id: conceptual-contours`) — [p. 183–187]
- **Fit (Pytanie rozstrzygające)**: Czy granice klas, metod i agregatów przebiegają dokładnie wzdłuż naturalnych osi zmienności i stabilności domeny, tak że nowe wymagania biznesowe wskakują przez rekombinację istniejących części zamiast rozpruwania klas?
- **Bridge words / Signals (EN / PL)**: axes of change, shearing layers, monolithic domain class vs over-fragmented atoms, "half a uranium atom is not uranium", orthogonal domain concepts, "naturalne kontury pojęciowe", cięcie modelu wzdłuż osi zmian.
- **Alexandrian Essence**:
  - *Forces*: Monolityczne konstrukty mieszają różne pojęcia i uniemożliwiają ich ponowne złożenie; z drugiej strony ślepe rozbijanie wszystkiego na mikroskopijne kawałki zmusza klienta do ręcznego składania drobin i niszczy samo pojęcie domenowe (*„połowa atomu uranu nie jest uranem”*, `p. 183`).
  - *Therefore*: Dekomponuj elementy projektu (operacje, interfejsy, klasy, `AGGREGATES`) w spójne jednostki zgodnie z intuicją ważnych podziałów w domenie, obserwując osie zmian i stabilności w kolejnych refaktoryzacjach, aż kod ułoży się wzdłuż naturalnych słojów (*grain*) dziedziny (`p. 183`).
- **Twarde reguły i mechanika Evansa**:
  1. `CONCEPTUAL CONTOURS` zazwyczaj **nie są widoczne na starcie projektu** — wyłaniają się w wyniku kolejnych refaktoryzacji (*Refactoring Toward Deeper Insight*), gdy obserwujesz, które części kodu zmieniają się razem, a które niezależnie (`p. 184–187`).
  2. Test trafienia w kontur (`p. 186`, przykład ewolucji księgowań i niespodziewanego wymagania wczesnej spłaty z karą): jeśli niespodziewane, nowe wymaganie biznesowe daje się obsłużyć bez zmiany istniejących interfejsów (poprzez dodanie nowej podklasy `AccrualSchedule` i podpięcie pod istniejący `Payment`), trafiłeś w prawdziwy `CONCEPTUAL CONTOUR`!
- **Not this if (Anty-sygnały)**:
  - Próbujesz przewidzieć wszystkie przyszłe „punkty rozszerzeń” na sucho w pierwszym tygodniu projektu → skończysz z przeinżynierowaną abstrakcją w złych miejscach!
- **Pitfalls (Pułapki)**: Sztuczna dekompozycja techniczna w poprzek pojęć biznesowych; rozbijanie spójnego `WHOLE VALUE` na prymitywy.
- **Domain Drivers Bridge**: Dokładny odpowiednik szukania naturalnych szwów modelu w Module 03 i Module 05 (heurystyki zmienności, osie spójności zachowań, dekompozycja wzdłuż niezależnych reguł biznesowych).
- **Relacje**: Upstream: `scrutinize-awkwardness`, `breakthrough` · Wspiera: `intention-revealing-interfaces`, `assertions`, `responsibility-layers`.
- **Source**: [ch10-supple-design.md](../source/ch10-supple-design.md#conceptual-contours) (`Evans03.pdf`, p. 183–187).

---

### STANDALONE CLASSES (`id: standalone-classes`) — [p. 188–189]
- **Fit (Pytanie rozstrzygające)**: Czy bogate pojęcia wartościowe zostały oczyszczone z wszelkich zależności do innych klas domenowych, tak że można je czytać, rozumieć i testować całkowicie w pojedynkę?
- **Bridge words / Signals (EN / PL)**: zero outgoing domain dependencies, mental load reduction, self-contained Value Object, fan-out = 0, `Money`, `PigmentColor`, `SharePie`, "klasa samowystarczalna", zero zależności do reszty domeny.
- **Alexandrian Essence**:
  - *Forces*: Nawet wewnątrz jednego `MODULE` trudność zrozumienia projektu rośnie lawinowo wraz z każdą kolejną zależnością między klasami (a niejawne zależności pojęciowe obciążają pamięć roboczą jeszcze bardziej niż jawne importy, `p. 188`).
  - *Therefore*: Gdziekolwiek to możliwe, doprowadź niskie sprzężenie do ekstremum — wyeliminuj wszystkie inne pojęcia z definicji klasy, tworząc całkowicie samowystarczalną klasę opartą wyłącznie na prymitywach i standardowych bibliotekach (`p. 188`).
- **Twarde reguły i mechanika Evansa**:
  1. Nie każda klasa może być samowystarczalna (`ENTITIES` wiążą ze sobą inne obiekty), ale **każde wydzielone do `STANDALONE CLASS` pojęcie (`PigmentColor`, `SharePie`, `Coordinate`, `TimeSlot`) natychmiast zdejmuje ciężar poznawczy z całego pakietu**!
  2. Bogaty `VALUE OBJECT` jest naturalnym kandydatem do bycia `STANDALONE CLASS`.
- **Not this if (Anty-sygnały)**:
  - Rola obiektu polega na koordynacji cyklu życia kilku pojęć (np. `Cargo` wiążące `RouteSpecification` i `Itinerary`) → nie rozrywaj na siłę naturalnych relacji korzenia agregatu; zamiast tego uczyń jego części składowe `standalone-classes`!
- **Pitfalls (Pułapki)**: Wstrzykiwanie repozytoriów, serwisów lub encji nadrzędnych do wnętrza `Value Objectu` tylko dla wygody.
- **Domain Drivers Bridge**: Najwyższy możliwy poziom autonomii mikro-modelu (zerowe zewnętrzne *Connascence*), idealny pod szybkie testy własnościowe (*property-based testing*).
- **Relacje**: Upstream: `value-object`, `modules` · Wzmacnia się wzajemnie z: `side-effect-free-functions`, `closure-of-operations`.
- **Source**: [ch10-supple-design.md](../source/ch10-supple-design.md#standalone-classes) (`Evans03.pdf`, p. 188–189).

---

### CLOSURE OF OPERATIONS (`id: closure-of-operations`) — [p. 190–191]
- **Fit (Pytanie rozstrzygające)**: Czy operacja na obiekcie może przyjmować argumenty tego samego typu (lub pokrewnego) i zwracać wynik **dokładnie tego samego typu co obiekt wykonujący** (`T op T -> T`), umożliwiając algebraiczne składanie wyrażeń bez wprowadzania nowych typów?
- **Bridge words / Signals (EN / PL)**: algebraic closure, `X.plus(X) -> X`, fluent combinators, closed under set of instances, `SharePie.prorated()`, `Specification.and()`, `PigmentColor.mixedWith()`, "domknięcie operacji", algebra domenowa.
- **Alexandrian Essence**:
  - *Forces*: Operacje zwracające za każdym razem inny typ pomocniczy mnożą zależności i utrudniają wielokrotne łączenie kroków obliczeniowych (`p. 190`).
  - *Therefore*: Tam, gdzie pasuje to do domeny, definiuj operacje domknięte ze względu na zbiór instancji danego typu (typ zwracany = typ implementujący i typ argumentu), uzyskując wysokopoziomowy interfejs bez dodawania choćby jednej nowej zależności (`p. 190`).
- **Twarde reguły i mechanika Evansa**:
  1. Najczęściej stosowane na `VALUE OBJECTS` (`Money.add(Money) -> Money`, `SharePie.plus(SharePie) -> SharePie`, `PigmentColor.mixedWith(PigmentColor, ratio) -> PigmentColor`), prawie nigdy na `ENTITIES` (bo cykl życia encji nie pozwala swobodnie produkować nowych encji w wyrażeniach arytmetycznych, `p. 190–191`).
  2. **Domknięcie częściowe / na typie abstrakcyjnym (`p. 191`)**: Operacja może być domknięta na poziomie interfejsu (np. `Specification.and(Specification) -> Specification` lub `Collection.select(Filter) -> Collection`), a drugi skalarny parametr (np. `SharePie.prorated(double) -> SharePie`) nadal zachowuje główne korzyści domknięcia!
- **Not this if (Anty-sygnały)**:
  - Wynik operacji w języku biznesowym oznacza zupełnie nowe pojęcie domenowe (np. dopasowanie `Order` i `Payment` daje `Receipt`, a nie kolejny `Order`) → nie wymuszaj sztucznego domknięcia wbrew `ubiquitous-language`!
- **Pitfalls (Pułapki)**: Mutowanie `this` i zwracanie `return this;` pod płaszczykiem płynnego API — prawdziwe `CLOSURE OF OPERATIONS` opiera się na `side-effect-free-functions` zwracających nową instancję!
- **Domain Drivers Bridge**: Kluczowa technika projektowania eleganckich modeli głębokich w `SmartSchedule` (np. operacje na oknach czasowych `TimeSlot`, pulach zdolności, grafach zależności czy politykach).
- **Relacje**: Upstream: `side-effect-free-functions`, `standalone-classes`, `value-object` · Leads to: `declarative-design-and-formalisms`, `composite`.
- **Source**: [ch10-supple-design.md](../source/ch10-supple-design.md#closure-of-operations) (`Evans03.pdf`, p. 190–191).

---

### DECLARATIVE DESIGN & ESTABLISHED FORMALISMS (`id: declarative-design-and-formalisms`) — [p. 192–200]
- **Fit (Pytanie rozstrzygające)**: Czy zamiast pisać ręcznie imperatywne pętle od zera, można oprzeć rdzeń modelu na sprawdzonym formalizmie matematycznym/algorytmicznym (teoria grafów, rachunkowość, logika Boole'a, algebra zbiorów) i składać zachowania deklaratywnie?
- **Bridge words / Signals (EN / PL)**: executable specification, boolean combinators, established mathematical formalism, graph theory, accounting invariants, carve off subdomains, Shares Math, "gotowy formalizm matematyczny/grafowy", styl deklaratywny bez martwego generatora kodu.
- **Alexandrian Essence**:
  - *Forces*: Ręcznie pisane procedury łatwo grzęzną w błędach kombinatorycznych; z kolei ciężkie generatory kodu i sztywne frameworki deklaratywne często duszą cykl iteracyjnego refaktoryzowania modelu (`p. 192–193`).
  - *Therefore*: Buduj lekki styl deklaratywny wewnątrz samego modelu (łącząc `intention-revealing-interfaces`, `side-effect-free-functions`, `closure-of-operations` i `specification`), odkrawaj niezależne poddomeny (*Carve off Subdomains*) i **czerp pełnymi garściami z gotowych formalizmów matematycznych i naukowych**, gdy tylko problem do nich pasuje (`p. 193, 200`).
- **Twarde reguły i mechanika Evansa**:
  1. **Ostrzeżenie przed generatorami kodu (`p. 192–193`)**: Gdy wygenerowany kod zostaje ręcznie wyedytowany, generacja staje się jednorazowa i odcina deklarację od ewolucji modelu.
  2. **Draw on Established Formalisms (`p. 200`)**: Tworzenie szczelnego systemu pojęciowego od zera jest piekielnie trudne; zaadaptowanie gotowego formalizmu (algebra udziałów w *Shares Math* `p. 200–206`, podwójny zapis księgowy, logika predykatów, teoria grafów, geometria) daje od ręki udowodnione własności domknięcia i brak sprzeczności!
- **Not this if (Anty-sygnały)**:
  - Wtłaczasz prosty problem biznesowy w skomplikowany formalizm akademicki, którego eksperci domenowi nie rozumieją i który nic nie upraszcza → naruszasz `ubiquitous-language`!
- **Pitfalls (Pułapki)**: Pisanie od zera własnego języka DSL z parserem, gdy 3 klasy kompozytowe w języku gospodarza (`And`/`Or`/`Not` na `Specification`) dają 95% korzyści za 5% kosztu (`p. 193–196`).
- **Domain Drivers Bridge**: **Bezpośredni most do Modułu 03 i odcinka `dd-ai/004` (`algorithm-catalog` Skieny)!** Rozpoznanie, że za chaotycznym opisem biznesowym kryje się sortowanie topologiczne, przepływ w sieci, kolorowanie grafu czy programowanie liniowe, to czyste zastosowanie zasady *Draw on Established Formalisms* Evansa.
- **Relacje**: Upstream: `specification`, `closure-of-operations`, `side-effect-free-functions` · Leads to: `cohesive-mechanisms`, `analysis-patterns`.
- **Source**: [ch10-supple-design.md](../source/ch10-supple-design.md#declarative-design) (`Evans03.pdf`, p. 192–206).

---

### APPLYING ANALYSIS PATTERNS (`id: analysis-patterns`) — [p. 207–217]
- **Fit (Pytanie rozstrzygające)**: Czy problem biznesowy (np. rozliczenia, konta, zapasy, pomiary, umowy, hierarchie organizacyjne) został już przeanalizowany w literaturze wzorców analitycznych (np. Martina Fowlera) i może posłużyć jako punkt startowy do adaptacji w Twojej domenie?
- **Bridge words / Signals (EN / PL)**: Fowler Analysis Patterns, Account / Transaction / Entry / Posting Rule, double-entry bookkeeping, adapting vocabulary to local Ubiquitous Language, "wzorce analityczne Fowlera", konta i reguły księgowania.
- **Alexandrian Essence**:
  - *Forces*: Dojrzałe domeny biznesowe mają subtelne pułapki (np. korekty wsteczne, audytowalność bez nadpisywania sald, rozdzielenie naliczenia od wypłaty), których odkrywanie wyłącznie metodą prób i błędów trwa miesiące (`p. 207–208`).
  - *Therefore*: Wykorzystuj opublikowane *Analysis Patterns* jako gotowy wsad do `knowledge-crunching` — zachowaj ich sprawdzone zasady strukturalne i niezmienniki, ale **przeformułuj i okrój ich kształt oraz nazwy**, tak by naturalnie stopiły się z `UBIQUITOUS LANGUAGE` Twojego projektu (`p. 207, 216–217`).
- **Twarde reguły i mechanika Evansa**:
  1. Wzorce analityczne **nie są gotowymi bibliotekami do wklejenia bez zmian** — w przykładzie z `Ch 11` (`p. 208–216`) zespół wziął z Fowlera `Account`, `Transaction`, `Entry` i `Posting Rule`, odrzucił nadmiarowe dwunożne transakcje tam, gdzie wystarczyły wpisy jednostronne, i uważnie zaprojektował kierunek nawigacji między `Posting Rule` a `Execution` vs `Income` (`p. 212–215`).
  2. Nawet gdy zmieniasz nazwę klasy pod język swojego biznesu, zachowaj w dokumentacji/komentarzu odniesienie do kanonicznego wzorca analitycznego, ułatwiając zrozumienie mechanizmu innym architektom (`p. 217`).
- **Not this if (Anty-sygnały)**:
  - Wklejasz cały rozdział z książki Fowlera z 15 klasami abstrakcyjnymi do prostego modułu fakturowania, którego eksperci nie poznają na diagramie → przeinżynierowanie!
- **Pitfalls (Pułapki)**: Traktowanie terminologii z książki Fowlera jako nietykalnej dogmy zamiast przetłumaczenia jej na lokalny język ekspertów firmy.
- **Domain Drivers Bridge**: Łączy literaturę modelarską z heurystykami Modułu 03 i 05 oraz stanowi świetną opcję nr 2 realizacji `generic-subdomains` (*Published Design*, `p. 286–287`).
- **Relacje**: Upstream: `domain-literature-and-experimentation`, `ubiquitous-language` · Leads to: `knowledge-level`, `generic-subdomains`.
- **Source**: [ch11-applying-analysis-patterns.md](../source/ch11-applying-analysis-patterns.md#11-applying-analysis-patterns) (`Evans03.pdf`, p. 207–217).

---

### STRATEGY (AKA POLICY) (`id: strategy-policy`) — [p. 219–222]
- **Fit (Pytanie rozstrzygające)**: Czy proces domenowy zależy od wymiennej reguły decyzyjnej (*Policy*), która zmienia się w zależności od sytuacji rynkowej/klienta lub ma kilka równoległych wariantów biznesowych?
- **Bridge words / Signals (EN / PL)**: Policy object, varying business rule, Strategy GoF in domain layer, OverbookingPolicy, LegitimacyPolicy, routing criteria, "polityka biznesowa", wymienna reguła sterująca procesem.
- **Alexandrian Essence**:
  - *Forces*: Gdy jeden proces domenowy musi wspierać alternatywne sposoby działania lub reguły kwalifikacji, wymieszanie logiki wyboru wariantu z samymi wariantami i głównym procesem tworzy nieczytelny splot instrukcji warunkowych (`p. 219`).
  - *Therefore*: Wydziel zmienną część procesu lub regułę sterującą do osobnego obiektu `STRATEGY` (w języku biznesu najczęściej zwanego `POLICY`), oddzielając regułę od zachowania, którym rządzi (`p. 219`).
- **Twarde reguły i mechanika Evansa**:
  1. Wzorzec z książki GoF staje się wzorcem **domenowym** tylko wtedy, gdy sama oś zmienności jest prawdziwym pojęciem w domenie (np. wybór trasy *najszybszej* vs *najtańszej* w `RoutingService`, albo różne polityki `OverbookingPolicy` — `p. 219–221`), a nie czysto techniczną podmianą protokołu sieciowego!
  2. Konsekwencja: wzrasta liczba klas do poznania, ale ubywa warunkowych rozgałęzień w encjach i serwisach, a różne polityki można testować w pełnej izolacji.
- **Not this if (Anty-sygnały)**:
  - Reguła jest czystym predykatem `tak/nie` składanym spójnikami logicznymi lub przekazywanym do zapytania `Repository` → użyj `specification`.
  - Reguły i struktura typów muszą być definiowane i rekonfigurowane dynamicznie przez samych użytkowników w czasie działania systemu → użyj `knowledge-level`.
- **Pitfalls (Pułapki)**: Tworzenie interfejsu `*Strategy` z jedną jedyną implementacją tam, gdzie biznes nigdy nie rozróżnia alternatywnych polityk (spekulatywna generalizacja).
- **Domain Drivers Bridge**: Bezpośredni odpowiednik obiektów `Policy` z Event Stormingu oraz wymiennych heurystyk alokacji/szeregowania zadań w `SmartSchedule`.
- **Relacje**: Upstream: `explicit-constraints-and-processes`, `service` · Bliski kuzyn: `specification`, `knowledge-level`.
- **Source**: [ch12-relating-design-patterns.md](../source/ch12-relating-design-patterns.md#strategy-aka-policy) (`Evans03.pdf`, p. 219–222).

---

### COMPOSITE (AND WHY NOT FLYWEIGHT) (`id: composite`) — [p. 223–229]
- **Fit (Pytanie rozstrzygające)**: Czy w samej domenie biznesowej istnieje prawdziwa relacja rekurencyjna „całość składa się z mniejszych całości tego samego pojęcia” (np. trasa złożona z podtras, farba zmieszana z innych farb, złożona specyfikacja), którą klienci powinni traktować jednolicie?
- **Bridge words / Signals (EN / PL)**: part-whole domain hierarchy, recursive domain aggregation, uniform leaf-and-container interface, Route / Subroute / Operational Leg, MixedPaint / StockPaint, Flyweight vs Value Object distinction, "hierarchia całość-część w domenie".
- **Alexandrian Essence**:
  - *Forces*: Gdy naturalnie zagnieżdżone pojęcia są modelowane osobnymi typami na każdym piętrze hierarchii, wspólne zachowania się duplikują, zagnieżdżanie sztywnieje, a klient musi rozróżniać liście od kontenerów na każdym kroku (`p. 223`).
  - *Therefore*: Zdefiniuj wspólny typ abstrakcyjny obejmujący zarówno kontenery, jak i liście w `COMPOSITE`, tak by kontenery agregowały informacje ze swoich składników, liście wyliczały je z własnych wartości, a klient operował na jednym pojęciu domenowym (`p. 223`).
- **Twarde reguły i mechanika Evansa**:
  1. **Kiedy `Composite` pasuje do domeny, a kiedy nie (`p. 224–228`)**: Świetnie pasuje do wielomodalnych tras spedycyjnych (`Route` złożona z `OceanRoute`, `RailRoute`, `DoorToDoorRoute` aż do atomowych odcinków `Leg`), do `MixedPaint` złożonej ze `StockPaint` i innych `MixedPaint`, oraz do `AndSpecification`/`OrSpecification`. **Nie używaj go**, gdy „węzeł” i „liść” to w oczach eksperta zupełnie inne byty (np. dywizja korporacji vs pojedynczy pracownik na niektórych płaszczyznach!).
  2. **Dlaczego NIE `FLYWEIGHT` w modelu domenowym (`Why Not FLYWEIGHT?`, `p. 229`)**: Evans wyjaśnia fundamentalną różnicę: GoF `Flyweight` to czysto techniczna optymalizacja pamięci dla współdzielonych obiektów bez własnej tożsamości instancji. Na poziomie modelu domenowego ten koncept dzielimy precyzyjniej:
     - jeśli pojęcie reprezentuje unikalny w skali świata lub katalogu byt (np. typ produktu elektrycznego `Electrical Product Type`) → to jest `ENTITY` (ew. w słowniku referencyjnym),
     - jeśli pojęcie nie ma tożsamości i współdzielimy jego niemutowalne egzemplarze w pamięci → to po prostu `VALUE OBJECT`!
- **Not this if (Anty-sygnały)**:
  - Masz ustaloną, płytką strukturę 2-poziomową o zupełnie różnych operacjach na górze i na dole (np. `PurchaseOrder` i `LineItem`) → zwykły `aggregate`, nie `composite`!
- **Pitfalls (Pułapki)**: Wymuszanie identycznych metod mutujących dodawanie dzieci na liściach (`addSubroute()` rzucające `UnsupportedOperationException` na liściu `OperationalLeg`).
- **Domain Drivers Bridge**: Pozwala budować rekurencyjne drzewa reguł, struktur zasobów i harmonogramów przy zachowaniu domknięcia typów (`closure-of-operations`).
- **Relacje**: Upstream: `conceptual-contours`, `value-object` · Współpracuje z: `closure-of-operations`, `specification`.
- **Source**: [ch12-relating-design-patterns.md](../source/ch12-relating-design-patterns.md#composite) (`Evans03.pdf`, p. 223–229).
