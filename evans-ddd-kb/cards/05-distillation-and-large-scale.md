# Część IV (Rozdziały 15–17): Destylacja Core Domain i Struktury Wielkoskalowe (`05-distillation-and-large-scale`)

Karty operacyjne dla Rozdziałów 15 (*Distillation*), 16 (*Large-Scale Structure*) i 17 (*Bringing the Strategy Together*) (`p. 279–348`). Pokazują, jak oddzielić najcenniejsze aktywo biznesowe (`CORE DOMAIN`) od szumu wspierających poddomen i mechanizmów oraz jak nadać wielkiemu systemowi przejrzystą architekturę bez dławienia zwinności.

---

## Matryca Destylacji i Struktur Wielkoskalowych

| Problem strategiczny | Wzorzec (`id`) | Kluczowy dyskryminator |
|---|---|---|
| Najlepsi programiści budują frameworki/infrastrukturę zamiast przewagi biznesowej | `CORE DOMAIN` (`core-domain`) | To, za co klienci płacą właśnie Twojej firmie |
| Złożony, ale uniwersalny obszar domeny (waluty, strefy czasowe, księgowość) rozprasza model | `GENERIC SUBDOMAINS` (`generic-subdomains`) | Model wyraża domenę poboczną (*"CO"* poza Core) |
| Złożony algorytm obliczeniowy/grafowy zaciemnia czytelność reguł w `Core Domain` | `COHESIVE MECHANISMS` (`cohesive-mechanisms`) | Silnik rozwiązuje skomplikowane *"JAK obliczyć"* |
| Brak zgody między zespołami i biznesem, co właściwie stanowi wyróżniający rdzeń | `DOMAIN VISION STATEMENT` (`domain-vision-statement`) | ~1 strona o propozycji wartości bez technikaliów |
| `Core Domain` tonie w wielkim repozytorium, a na pełne wydzielenie pakietów za wcześnie | `HIGHLIGHTED CORE` (`highlighted-core`) | Dokument 3–7 stron + flagi w kodzie |
| Klasy `Core` są splątane w tych samych pakietach z kodem generycznym i pomocniczym | `SEGREGATED CORE` (`segregated-core`) | Fizyczna ekstrakcja modułów `Core` |
| Wiele poddomen w osobnych pakietach wymaga gęstych interakcji między sobą | `ABSTRACT CORE` (`abstract-core`) | Pakiet polimorficznych interfejsów głównych pojęć |
| Architektura narzucona na starcie blokuje rozwój modelu albo panuje zupełna anarchia | `EVOLVING ORDER` (`evolving-order`) | Minimalna struktura ewoluująca wraz z wiedzą |
| System potrzebuje namacalnej analogii ułatwiającej komunikację między ludźmi | `SYSTEM METAPHOR` (`system-metaphor`) | Trafna metafora (np. *Firewall*), porzucana gdy kłamie |
| Duża domena dzieli się na naturalne piętra o różnym tempie zmian i zależnościach | `RESPONSIBILITY LAYERS` (`responsibility-layers`) | Warstwy biznesowe (*Operations / Capability / Policy*) |
| Użytkownicy potrzebują dynamicznie konfigurować reguły, role i typy encji operacyjnych | `KNOWLEDGE LEVEL` (`knowledge-level`) | Metamodel rządzący poziomem operacyjnym |
| Dojrzały ekosystem wielu aplikacji wymaga wymiennych komponentów pod wspólny rdzeń | `PLUGGABLE COMPONENT FRAMEWORK` (`pluggable-component-framework`) | Bardzo wysoki próg dojrzałości — groźny na starcie! |

---

### CORE DOMAIN (`id: core-domain`) — [p. 281–284]
- **Fit (Pytanie rozstrzygające)**: Czy wyodrębniono wąski, kluczowy dla przewagi konkurencyjnej firmy wycinek modelu i przypisano do niego najlepszych programistów w stałej parze z ekspertami domenowymi?
- **Bridge words / Signals (EN / PL)**: competitive advantage asset, star developers building infrastructure frameworks, outsourcing core mistake, escalation of distillations, "rdzeń domenowy", unikalna przewaga konkurencyjna, alokacja najlepszych ludzi.
- **Alexandrian Essence**:
  - *Forces*: W dużym systemie wszystko wydaje się ważne i skomplikowane, a najzdolniejsi programiści naturalnie uciekają w czysto techniczne frameworki lub zamknięte zagadnienia nieznające specyfiki firmy, przez co prawdziwy wyróżnik biznesowy zostaje zaniedbany lub oddany podwykonawcom (`p. 281–282`).
  - *Therefore*: Wyodrębnij `CORE DOMAIN` i spraw, by był **mały** oraz ostro widoczny na tle reszty kodu; skieruj do niego największe talenty, tam szukaj *Deep Model* i `Supple Design`, a każdą inwestycję w inne części uzasadniaj wyłącznie tym, jak wspiera wydestylowany rdzeń (`p. 282`).
- **Twarde reguły i mechanika Evansa**:
  1. To, co jest `CORE` dla jednej firmy (np. algorytm dopasowania ładunków i tras dla innowacyjnego spedytora), dla innej (sklepu e-commerce wysyłającego paczki kurierem) jest zwykłym `GENERIC SUBDOMAIN` (`p. 282–283`).
  2. **Nigdy nie kupuj gotowca z półki dla swojego `CORE DOMAIN`** — z definicji zrównałoby Cię to z każdym konkurentem używającym tego samego pakietu (`p. 283–284`).
  3. **Escalation of Distillations (`p. 284`)**: Odkrycie głębokiego modelu w `Core` pozwala wypchnąć kolejne generyczne kawałki na zewnątrz, co czyni `Core` jeszcze mniejszym i łatwiejszym do kolejnego przełomu!
- **Not this if (Anty-sygnały)**:
  - Obszar jest krytyczny operacyjnie (np. logowanie, fakturowanie VAT, wysyłka e-mail), ale działa identycznie w tysiącu innych firm → to **nie** jest `Core Domain`, lecz `generic-subdomains` lub infrastruktura!
- **Pitfalls (Pułapki)**: Oznaczanie 70% systemu jako „Core”, bo dyrektor każdego działu uważa swój obszar za najważniejszy; zlecanie budowy `Core` zewnętrznej agencji bez retencji wiedzy w firmie (`p. 283`).
- **Domain Drivers Bridge**: Centralna oś priorytetyzacji wysiłku architektonicznego w całym kursie Domain Drivers — tylko w `Core Domain` (szczególnie na przecięciu z **Resource Contention** i głębokimi algorytmami optymalizacji) pełny rygor DDD daje wielokrotny zwrot z inwestycji.
- **Relacje**: Upstream: `model-driven-design`, `breakthrough` · Wspierany przez: `domain-vision-statement`, `highlighted-core`, `segregated-core`, `generic-subdomains`, `cohesive-mechanisms`.
- **Source**: [ch15-distillation.md](../source/ch15-distillation.md#core-domain) (`Evans03.pdf`, p. 281–284).

---

### GENERIC SUBDOMAINS (`id: generic-subdomains`) — [p. 285–289]
- **Fit (Pytanie rozstrzygające)**: Czy skomplikowany fragment modelu (np. przeliczanie stref czasowych, kalendarze świąt, księga główna, obsługa walut) wyraża wiedzę powszechną w branży i niezwiązaną z unikalną przewagą Twojej firmy?
- **Bridge words / Signals (EN / PL)**: commodity domain logic, off-the-shelf vs published model vs outsourcing vs in-house, Tale of Two Time Zones, generic != reusable trap, "poddomena generyczna", kupno gotowca vs budowa własna.
- **Alexandrian Essence**:
  - *Forces*: Ogólne dziedziny pomocnicze bywają bardzo zawiłe technicznie i merytorycznie (np. historyczne zmiany stref czasowych na świecie, `p. 287–288`), przez co zapychają model główny, odciągają najlepszych ludzi i utrudniają dostrzeżenie `CORE DOMAIN` (`p. 285`).
  - *Therefore*: Wydziel spójne poddomeny niebędące motywacją biznesową projektu do osobnych pakietów całkowicie oczyszczonych z jakichkolwiek śladów Twojej specyfiki branżowej, nadaj im niższy priorytet i rozważ użycie gotowych rozwiązań lub opublikowanych modeli (`p. 285`).
- **Twarde reguły i mechanika Evansa** (4 opcje realizacji z kompromisami, `p. 286–287`):
  1. **Off-the-shelf solution (gotowiec z półki)**: najmniejszy kod własny, ale wysoki koszt integracji (`ACL`), bywa przeładowany funkcjami.
  2. **Published design / model (np. `analysis-patterns`)**: świetny balans — własna, lekka i idealnie zintegrowana implementacja oparta na przemyślanym wzorcu z książki!
  3. **Outsourced implementation**: uwalnia główny zespół do pracy nad `Core` (wymaga czystego specyfikowania interfejsów i automatycznych testów odbiorczych!).
  4. **In-house implementation**: pełna spójność, ale koszt budowy i utrzymania zostaje u Ciebie (dobre do szkolenia mniej doświadczonych domenowo członków zespołu).
  5. **Generic doesn't mean reusable (`p. 288–289`)**: Nie projektuj `Generic Subdomain` pod „przyszłe reużycie w całej korporacji” (to mnoży koszty), ale **bądź absolutnie bezwzględny w niewpuszczaniu do niego pojęć z Twojego `Core Domain`**!
- **Not this if (Anty-sygnały)**:
  - Wydzielasz czysto obliczeniowy algorytm/silnik (np. przeszukiwanie grafu skierowanego) wspierający ekspresję samego `Core` → to jest `cohesive-mechanisms`, a nie `generic-subdomains` (`p. 296`)!
- **Pitfalls (Pułapki)**: Pisanie własnego systemu CRM/księgowego/kalendarzowego od zera przez najlepszych architektów; zanieczyszczanie modułu generycznego referencjami zwrotnymi do klas `Core`.
- **Domain Drivers Bridge**: Na Mapie Autonomicznych Modeli (Moduł 06) poddomeny generyczne izolujemy jako autonomiczne moduły niskiego priorytetu (często klasy **CRUD** lub gotowe usługi za kontraktem).
- **Relacje**: Upstream: `core-domain`, `module` · Bliski kontrast z: `cohesive-mechanisms` · Wspiera: `segregated-core`.
- **Source**: [ch15-distillation.md](../source/ch15-distillation.md#generic-subdomains) (`Evans03.pdf`, p. 285–289).

---

### DOMAIN VISION STATEMENT (`id: domain-vision-statement`) — [p. 290–291]
- **Fit (Pytanie rozstrzygające)**: Czy istnieje ~1-stronicowy, wolny od żargonu technicznego opis wyjaśniający, w jaki sposób właśnie `CORE DOMAIN` przynosi przełomową wartość biznesową i równoważy interesy interesariuszy ponad granicami wielu kontekstów?
- **Bridge words / Signals (EN / PL)**: 1-page value proposition of the Core Domain, cross-context strategic alignment, resource allocation compass, "deklaracja wizji domeny", czym nasz model wygrywa na rynku.
- **Alexandrian Essence**:
  - *Forces*: Na starcie projektu model jeszcze nie istnieje, a w trakcie rozwoju istotne wątki `CORE DOMAIN` przecinają wiele `BOUNDED CONTEXTS`, przez co zespoły i kierownictwo tracą wspólny fokus na tym, co naprawdę stanowi wartość systemu (`p. 290`).
  - *Therefore*: Napisz krótki (~1 strona) opis `CORE DOMAIN` i wartości, jaką wnosi (*value proposition*), całkowicie pomijając elementy generyczne, techniczne i organizacyjne; aktualizuj go wraz z pogłębianiem wglądu (`p. 290–291`).
- **Twarde reguły i mechanika Evansa**:
  1. Kontrast przykładu linii lotniczej (`p. 290–291`): zdanie „model reprezentuje pasażerów, rezerwacje i bilety” jest **bezwartościowe** (ma to każda linia lotnicza!); prawdziwy `Domain Vision Statement` wskazuje na unikalną strategię (np. błyskawiczny boarding i współdzielenie zasobów dla podróżnych tranzytowych).
- **Not this if (Anty-sygnały)**:
  - Potrzebujesz technicznej mapy wskazującej programistom konkretne klasy i interfejsy `Core` w kodzie → użyj *Distillation Document* z wzorca `highlighted-core`.
- **Pitfalls (Pułapki)**: Zamiana deklaracji wizji w ogólnikowy bełkot marketingowy firmy albo w 30-stronicowy dokument wymagań systemowych.
- **Domain Drivers Bridge**: Odpowiada zwięzłemu briefowi biznesowemu i metrykom sukcesu (`metryki.md` / `business-brief` w `dd-ai/006`) wyznaczającym kompas dla decyzji architektonicznych.
- **Relacje**: Upstream: `core-domain` · Uzupełnia: `highlighted-core`, `context-map`.
- **Source**: [ch15-distillation.md](../source/ch15-distillation.md#domain-vision-statement) (`Evans03.pdf`, p. 290–291).

---

### HIGHLIGHTED CORE (`id: highlighted-core`) — [p. 292–294]
- **Fit (Pytanie rozstrzygające)**: Czy w sytuacji, gdy `CORE DOMAIN` nie jest jeszcze czysto wydzielony fizycznie w osobnych pakietach, zespół ma ultrazwięzły dokument destylacyjny (3–7 stron) oraz jawne oznaczenia w repozytorium wskazujące bez wysiłku, które klasy należą do `Core`?
- **Bridge words / Signals (EN / PL)**: Distillation Document (3-7 sparse pages), flagged core elements in code/UML, review trigger on core changes, low-cost distillation step, "wyróżniony rdzeń", flagowanie klas Core.
- **Alexandrian Essence**:
  - *Forces*: Ciągłe odfiltrowywanie w głowie najważniejszych klas `Core` z setek plików przekracza możliwości poznawcze programistów, a natychmiastowa fizyczna przebudowa modułów (`SEGREGATED CORE`) bywa krótkoterminowo zbyt ryzykowna bez wcześniejszego uzgodnienia obrazu rdzenia (`p. 292`).
  - *Therefore*: Stwórz dwie lekkie formy wyróżnienia: (1) bardzo krótki (3–7 luźnych stron) *Distillation Document* opisujący pojęcia `CORE` i ich główne interakcje oraz (2) jawne flagi/oznaczenia elementów `CORE` bezpośrednio w repozytorium kodu (`p. 292–293`).
- **Twarde reguły i mechanika Evansa**:
  1. **Reguła procesowa (`p. 294`)**: Zmiana w kodzie dotykająca elementu obecnego w *Distillation Document* **wymaga konsultacji z zespołem i natychmiastowego powiadomienia po wdrożeniu**; pozostałe zmiany wchodzą bez ceremonii!
  2. Nawet po fizycznym wydzieleniu `segregated-core` utrzymanie lekkiego dokumentu destylacyjnego pozostaje ogromnym wsparciem nawigacyjnym.
- **Not this if (Anty-sygnały)**:
  - Masz czas i testy na realne rozdzielenie splątanych pakietów → nie poprzestawaj na samych etykietach, wykonaj docelowy `segregated-core`!
- **Pitfalls (Pułapki)**: Rozdęcie *Distillation Document* do pełnej dokumentacji UML całego projektu (traci wtedy całą funkcję soczewki skupiającej uwagę).
- **Domain Drivers Bridge**: Dla agentów AI rolę `Highlighted Core` pełni indeks kluczowych modułów i granic w głównym katalogu projektu (`AGENTS.md` / `modules.md`).
- **Relacje**: Upstream: `core-domain`, `documents-and-diagrams` · Prowadzi do: `segregated-core`.
- **Source**: [ch15-distillation.md](../source/ch15-distillation.md#highlighted-core) (`Evans03.pdf`, p. 292–294).

---

### COHESIVE MECHANISMS (`id: cohesive-mechanisms`) — [p. 295–297]
- **Fit (Pytanie rozstrzygające)**: Czy skomplikowane algorytmicznie *„JAK policzyć”* (np. przeszukiwanie grafu, harmonogramowanie, parser reguł, arytmetyka udziałów) zaczyna przytłaczać klasy wyrażające biznesowe *„CO ma być spełnione”* i daje się zamknąć w osobnym, czystym mechanizmie za `INTENTION-REVEALING INTERFACE`?
- **Bridge words / Signals (EN / PL)**: conceptual "what" vs mechanistic "how", algorithm extraction behind Intention-Revealing Interface, graph traversal engine, Generic Subdomain vs Cohesive Mechanism distinction, "spójny mechanizm obliczeniowy/algorytmiczny".
- **Alexandrian Essence**:
  - *Forces*: Gdy obliczenia osiągają wysoki stopień złożoności, dziesiątki metod algorytmicznych zalewają i zaciemniają metody wyrażające sam problem biznesowy (`p. 295`).
  - *Therefore*: Wydziel spójny pojęciowo mechanizm obliczeniowy (szczególnie oparty na znanym formalizmie lub kategorii algorytmów) do osobnego, lekkiego pakietu/frameworka i wystaw jego możliwości przez `INTENTION-REVEALING INTERFACE`, zostawiając w `CORE DOMAIN` deklaratywne formułowanie problemu (*„what”*) (`p. 295`).
- **Twarde reguły i mechanika Evansa**:
  1. **Fundamentalna różnica: `GENERIC SUBDOMAIN` vs `COHESIVE MECHANISM` (`p. 296`)**:
     - `GENERIC SUBDOMAIN` opiera się na **ekspresyjnym modelu opisującym poboczny wycinek świata biznesu** (np. struktura organizacyjna firmy lub konwersja stref czasowych) — redukuje szum pojęć nieistotnych dla `Core`.
     - `COHESIVE MECHANISM` **nie modeluje domeny biznesowej**, lecz **rozwiązuje trudny problem obliczeniowy postawiony przez model ekspresyjny** (np. biblioteka grafowa wykonująca zapytania o łańcuchy zwierzchnictwa dla modelu organizacji albo solver wyszukujący ścieżki spełniające `RouteSpecification`!).
  2. Wyjątek: jeśli sam autorski algorytm (np. unikalny heurystyczny silnik wyceny/routingu) stanowi tajną broń rynkową firmy, taki mechanizm jest częścią `CORE DOMAIN`, ale nadal warto oddzielić go modułowo od deklaratywnego modelu pojęć (`p. 296`).
- **Not this if (Anty-sygnały)**:
  - Budujesz ogólny „framework na zapas” bez konkretnego formalizmu i bez upraszczania `Core Domain` → naruszasz zasadę *Don't write frameworks for dummies* (`p. 347`)!
- **Pitfalls (Pułapki)**: Wpuszczanie pojęć biznesowych `Customer` / `ProjectStage` bezpośrednio do wnętrza generycznego algorytmu grafowego (psuje reużywalność i czystość mechanizmu!).
- **Domain Drivers Bridge**: **Dokładnie ten wzorzec realizowany jest w repozytorium kursu `SmartSchedule` (`tag: graph` -> `tag: agnostic-graph`) oraz w odcinku `dd-ai/004` (`algorithm-catalog`)!** Czysty, agnostyczny domenowo moduł algorytmu grafowego (np. sortowanie topologiczne / ścieżka krytyczna / przepływ) to podręcznikowy `COHESIVE MECHANISM` wywoływany przez fasadę `Parallelization` / `Simulation`!
- **Relacje**: Upstream: `core-domain`, `intention-revealing-interfaces`, `declarative-design-and-formalisms` · Kontrastuje z: `generic-subdomains`.
- **Source**: [ch15-distillation.md](../source/ch15-distillation.md#cohesive-mechanisms) (`Evans03.pdf`, p. 295–297).

---

### SEGREGATED CORE (`id: segregated-core`) — [p. 298–304]
- **Fit (Pytanie rozstrzygające)**: Czy pojęcia `CORE DOMAIN` zostały fizycznie wyrefaktoryzowane z przemieszanych, ogólnych pakietów do dedykowanych modułów `Core`, nawet jeśli wymagało to rozcięcia dawnych, silnie sprzężonych klas na część rdzeniową i wspierającą?
- **Bridge words / Signals (EN / PL)**: physical package extraction of Core Domain, splitting mixed entities into Core vs Supporting roles, Cargo Delivery Core refactoring, "fizyczne wydzielenie pakietów Core Domain".
- **Alexandrian Essence**:
  - *Forces*: Nawet po oflagowaniu `Highlighted Core` klasy w starych pakietach często pełnią jednocześnie role rdzeniowe i pomocnicze, a fizyczne splątanie z kodem generycznym dusi spójność rdzenia i zaciemnia najważniejsze relacje (`p. 298`).
  - *Therefore*: Zrefaktoryzuj model tak, by oddzielić pojęcia rdzeniowe od wspierających (rozbijając w razie potrzeby mieszane klasy), przenieś wszystkie elementy generyczne do osobnych pakietów i zamknij czysty `CORE` we własnych modułach o maksymalnej spójności (`p. 298–299`).
- **Twarde reguły i mechanika Evansa** (kroki refaktoryzacji ze str. `299–304`):
  1. Zidentyfikuj poddomeny `Core` -> przenieś powiązane klasy do nowego modułu `Core` -> zrefaktoryzuj klasy mieszające dane ogólne z logiką `Core` -> osłab i skieruj jednokierunkowo sprzężenia z `Core` na zewnątrz.
- **Not this if (Anty-sygnały)**:
  - Nie wiesz jeszcze w zespole, które klasy naprawdę stanowią `Core` → zacznij najpierw od tańszego `domain-vision-statement` i `highlighted-core`!
- **Pitfalls (Pułapki)**: Przeniesienie plików między katalogami metodą „Przeciągnij i upuść” bez rozcięcia klas łączących logikę generyczną z rdzeniową (powstają natychmiast cykliczne zależności pakietów!).
- **Domain Drivers Bridge**: Praktyczna ekstrakcja autonomicznego modułu `Core` z monolitu (Moduł 05 i 06 — analiza *Connascence* i rozcinanie modelu na osi `Core` vs CRUD/Generic).
- **Relacje**: Upstream: `core-domain`, `highlighted-core`, `generic-subdomains`, `module` · W przypadku gęstych interakcji wspomagany przez: `abstract-core`.
- **Source**: [ch15-distillation.md](../source/ch15-distillation.md#segregated-core) (`Evans03.pdf`, p. 298–304).

---

### ABSTRACT CORE (`id: abstract-core`) — [p. 305–306]
- **Fit (Pytanie rozstrzygające)**: Czy wiele wydzielonych w osobnych pakietach poddomen wymaga tak intensywnej wzajemnej interakcji wokół fundamentalnych pojęć, że warto wyciągnąć polimorficzne interfejsy tych pojęć do osobnego, stabilnego modułu abstrakcyjnego?
- **Bridge words / Signals (EN / PL)**: polymorphic core interfaces package, Dependency Inversion across subdomains, decoupling interacting packages without losing expressiveness, "abstrakcyjny rdzeń interfejsów".
- **Alexandrian Essence**:
  - *Forces*: Przy gęstej współpracy między poddomenami w osobnych pakietach trzeba albo stworzyć plątaninę bezpośrednich referencji między pakietami (niwecząc partycjonowanie), albo ukryć współpracę za nieczytelną pośredniością (`p. 305`).
  - *Therefore*: Wyodrębnij najbardziej fundamentalne pojęcia modelu do abstrakcyjnych klas/interfejsów wyrażających większość interakcji między znaczącymi komponentami i umieść ten abstrakcyjny model w osobnym pakiecie, zostawiając szczegółowe implementacje w pakietach poszczególnych poddomen (`p. 305`).
- **Twarde reguły i mechanika Evansa**:
  1. Wymaga już dojrzałego, stabilnego rozumienia pojęć w `UBIQUITOUS LANGUAGE` — wyciągnięcie złych interfejsów na starcie paraliżuje zmiany.
- **Not this if (Anty-sygnały)**:
  - Moduły mogą komunikować się luźno przez proste identyfikatory i zdarzenia (`published-language`) bez współdzielenia polimorficznych interfejsów w jednym procesie → nie twórz zbędnego `Abstract Core`!
- **Pitfalls (Pułapki)**: Tworzenie sztucznych interfejsów `ICustomer`, `IOrder` dla każdej klasy w systemie bez istnienia wielorakich poddomen/implementacji.
- **Domain Drivers Bridge**: Stosowany wewnątrz jednego procesu przy odwracaniu zależności między modułami domenowymi, a w wersji ekstremalnej stanowi fundament `pluggable-component-framework`.
- **Relacje**: Upstream: `segregated-core`, `module` · Niezbędny składnik: `pluggable-component-framework`.
- **Source**: [ch15-distillation.md](../source/ch15-distillation.md#abstract-core) (`Evans03.pdf`, p. 305–306).

---

### EVOLVING ORDER (`id: evolving-order`) — [p. 310–311]
- **Fit (Pytanie rozstrzygające)**: Czy wielkoskalowa struktura porządkująca architekturę systemu wyłania się z realnie zaobserwowanych problemów i wolno ją zmienić lub porzucić wraz z dojrzewaniem domeny, zamiast narzucać sztywny gorset up-front?
- **Bridge words / Signals (EN / PL)**: Big Design Up Front (BDUF) architectural straitjacket, emergent large-scale structure, "less is more" minimalism, replacing outgrown architecture, "ewoluujący ład architektoniczny".
- **Alexandrian Essence**:
  - *Forces*: Brak jakiejkolwiek struktury globalnej zamienia duży system w niezrozumiały zlepek lokalnych decyzji („nie widać lasu spoza drzew”), ale sztywna architektura wymyślona przed poznaniem domeny zakłada zespołom kaftan bezpieczeństwa — programiści spłycają model lub obchodzą architekturę bokiem (`p. 308, 310`).
  - *Therefore*: Pozwól koncepcyjnej strukturze wielkoskalowej ewoluować wraz z aplikacją (włącznie z całkowitą zmianą rodzaju struktury po drodze!), nie ograniczaj szczegółowych decyzji modelarskich i trzymaj się zasady *Less is more* — rozwiązuj tylko realnie zaistniałe problemy (`p. 310–311`).
- **Twarde reguły i mechanika Evansa**:
  1. Źle dopasowana struktura wielkoskalowa jest **gorsza niż całkowity brak struktury** (`p. 311`)!
  2. Różne `BOUNDED CONTEXTS` nie muszą dzielić tej samej struktury wielkoskalowej (`p. 311, 339`).
- **Not this if (Anty-sygnały)**:
  - Mój system mieści się w 10 klasach jednego modułu → nie potrzebujesz żadnej struktury wielkoskalowej ponad zwykłe `module`.
- **Pitfalls (Pułapki)**: Kopiowanie korporacyjnej architektury mikroserwisowej lub `Pluggable Component Framework` w dniu otwarcia projektu greenfield.
- **Domain Drivers Bridge**: Zbieżne z filozofią kursu Domain Drivers: najpierw weryfikacja hipotez *Bottom-Up* i zrozumienie głębokiego modelu, dopiero potem usztywnianie architektury tam, gdzie uzasadniają to siły zmienności.
- **Relacje**: Rządzi stosowaniem: `system-metaphor`, `responsibility-layers`, `knowledge-level`, `pluggable-component-framework`.
- **Source**: [ch16-large-scale-structure.md](../source/ch16-large-scale-structure.md#evolving-order) (`Evans03.pdf`, p. 310–311).

---

### SYSTEM METAPHOR (`id: system-metaphor`) — [p. 312–313]
- **Fit (Pytanie rozstrzygające)**: Czy wyłoniła się konkretna, trafna analogia ze świata rzeczywistego (np. *Firewall sieciowy*, *Koszyk sklepowy*, *Księga rachunkowa*), która naturalnie porządkuje myślenie o całym systemie i nie wypacza przy tym logiki domenowej?
- **Bridge words / Signals (EN / PL)**: XP System Metaphor, concrete analogy across contexts, Firewall metaphor, naive metaphor trap, "metafora systemu", pułapka dosłownej analogii.
- **Alexandrian Essence**:
  - *Forces*: Abstrakcyjne oprogramowanie trudno uchwycić jako całość zarówno użytkownikom, jak i różnym zespołom inżynierskim (`p. 312`).
  - *Therefore*: Gdy pojawi się konkretna analogia trafiająca do wyobraźni zespołu i prowadząca projekt we właściwą stronę, przyjmij ją do `UBIQUITOUS LANGUAGE` jako strukturę wielkoskalową — ale nieustannie badaj, gdzie metafora zaczyna kłamać, i porzuć ją, gdy zacznie przeszkadzać (`p. 312–313`).
- **Twarde reguły i mechanika Evansa**:
  1. Dobra metafora nie rodzi się na zamówienie — jeśli żadna nie pasuje naturalnie, **nie wymyślaj „naiwnej metafory”** (np. zmuszania systemu pocztowego do naśladowania fizycznych szufladek biurka ze wszystkimi ich ograniczeniami, `p. 313`)!
- **Not this if (Anty-sygnały)**:
  - Masz bogaty, dojrzały model samej dziedziny (np. rachunkowość lub logistyka) → bezpośrednie warstwy odpowiedzialności domenowej (`responsibility-layers`) są znacznie precyzyjniejsze niż poetycka metafora!
- **Pitfalls (Pułapki)**: Rozciąganie analogii poza granice jej użyteczności.
- **Domain Drivers Bridge**: Analogie (np. „Notatnik” dla klasy CRUD) służą jako użyteczne skróty komunikacyjne, ale nigdy nie zastępują twardego badania niezmienników.
- **Relacje**: Upstream: `evolving-order`, `ubiquitous-language` · Alternatywa dla: `responsibility-layers`.
- **Source**: [ch16-large-scale-structure.md](../source/ch16-large-scale-structure.md#system-metaphor) (`Evans03.pdf`, p. 312–313).

---

### RESPONSIBILITY LAYERS (`id: responsibility-layers`) — [p. 314–325]
- **Fit (Pytanie rozstrzygające)**: Czy w dużej domenie obiekty, agregaty i moduły układają się w naturalne piętra odpowiedzialności biznesowej (np. *Zdolności zasobów -> Bieżące operacje -> Wsparcie decyzji / Polityki*), w których warstwy niższe mają sens całkowicie niezależnie od wyższych?
- **Bridge words / Signals (EN / PL)**: domain strata (NOT technical UI/DB layers!), conceptual dependency direction, shearing layers / rate of change, Capabilities vs Operations vs Decision Support vs Policy/Commitments, "warstwy odpowiedzialności biznesowej wewnątrz domeny".
- **Alexandrian Essence**:
  - *Forces*: Gdy setki obiektów i agregatów mają ręcznie rzeźbione, lokalne odpowiedzialności bez nadrzędnego porządku, model traci spójność i łatwo powstają ukryte zależności wywracające architekturę (np. operacyjny obiekt `Cargo` bezpośrednio wołający serwis wsparcia decyzji `HazMatRoutePolicyService`, `p. 314, 319–321`).
  - *Therefore*: Zidentyfikuj naturalne piętra domeny na podstawie zależności pojęciowych i różnego tempa zmian, nazwij je jako szerokie odpowiedzialności opowiadające cel systemu i zrefaktoryzuj każdy obiekt, `AGGREGATE` oraz `MODULE`, by mieścił się czysto w jednej warstwie zależnej wyłącznie od warstw niższych (`p. 315`).
- **Twarde reguły i mechanika Evansa**:
  1. **Zakaz zależności w górę (`Conceptual Dependency`)**: Warstwa niższa nie może zależeć pojęciowo ani referencyjnie od wyższej! W spedycji (`p. 316–321`) rozkłady rejsów statków (`Capability`) istnieją nawet bez żadnego ładunku; bieżące przesyłki (`Operations`: `Cargo`, `Itinerary`) korzystają z `Capability`; z kolei optymalizatory i polityki (`Decision Support`: `RoutingService`, `HazMatPolicy`) stoją **nad** `Operations` i `Capability`!
  2. **Typowe warstwy w systemach zasobowo-operacyjnych (`p. 322–325`)**:
     - `Potential / Capabilities` (*Co w ogóle potrafimy zrobić? Zasoby, flota, ludzie, katalog umiejętności*) — najwolniejsze lub niezależne tempo zmian.
     - `Operations` (*Co aktualnie robimy? Realizowane ładunki, aktywne zlecenia, zdarzenia wykonania*) — stan bieżącej pracy.
     - `Commitments / Policy` (*Jakie mamy cele, kontrakty SLA i reguły sterujące?*).
     - `Decision Support / Analysis` (*Co powinniśmy zrobić / symulować?* — planery, solvery, rekomendacje).
  3. **Trzy kryteria doboru warstw (`p. 322–323`)**: *Storytelling* (czy warstwy komunikują priorytety biznesu?), *Conceptual Dependency* (czy niższe stoją samodzielnie?), *Conceptual Contours* (czy rozdzielają różne tempa i źródła zmian?).
- **Not this if (Anty-sygnały)**:
  - Mylisz `Responsibility Layers` z technicznymi warstwami `UI / Application / Domain / Infrastructure` → tamte to `layered-architecture` izolujące domenę od technologii; `Responsibility Layers` dzielą **wnętrze samej domeny** (i mogą nawet rozciągać się ponad kilkoma `Bounded Contexts`, `p. 339–341`)!
- **Pitfalls (Pułapki)**: Tworzenie więcej niż 3–5 warstw domenowych; łamanie kierunku zależności „tylko dla jednego wygodnego wywołania polityki z wnętrza encji operacyjnej” (`p. 320`).
- **Domain Drivers Bridge**: **Uderzające podobieństwo do architektury `SmartSchedule` w kursie Domain Drivers!** Podział na zasoby i umiejętności (`Capability` / `Availability`), realizowane projekty i etapy (`Operations`) oraz symulację/optymalizację portfela (`Simulation` / `Optimization` — warstwa `Decision Support`) to czyste `RESPONSIBILITY LAYERS`!
- **Relacje**: Upstream: `evolving-order`, `conceptual-contours`, `module` · Współpracuje ponad granicami z: `bounded-context`.
- **Source**: [ch16-large-scale-structure.md](../source/ch16-large-scale-structure.md#responsibility-layers) (`Evans03.pdf`, p. 314–325).

---

### KNOWLEDGE LEVEL (`id: knowledge-level`) — [p. 326–332]
- **Fit (Pytanie rozstrzygające)**: Czy role, powiązania i reguły rządzące encjami zmieniają się tak dynamicznie (lub muszą być konfigurowane przez super-użytkowników w runtime bez wdrożenia kodu), że sztywne klasy i dziedziczenie eksplodują, wymagając osobnej warstwy obiektów-metadanych opisujących model operacyjny?
- **Bridge words / Signals (EN / PL)**: Fowler Knowledge Level vs Operational Level, reflection / meta-model in domain, user-customizable entity types and rules, avoiding combinatorial subclass explosion, `Employee` + `EmployeeType`, "poziom wiedzy / metamodel domenowy".
- **Alexandrian Essence**:
  - *Forces*: Gdy kombinacje ról i reguł (np. dowolne łączenie sposobu naliczania płacy godzinowej/etatowej z typami planów emerytalnych dla różnych stanowisk, `p. 326–329`) zmieniają się w zależności od decyzji biznesu, sztywne podklasy blokują dozwolone kombinacje, a usunięcie wszystkich więzów zamienia model w bezkształtny worek dopuszczający błędne dane (`p. 328–329`).
  - *Therefore*: Rozdziel model na dwa wyraźne poziomy: konkretny **Operational Level** (codzienne encje wykonujące pracę, np. `Employee`, `RetirementPlan`) oraz **Knowledge Level** — odrębny zbiór obiektów opisujących i ograniczających strukturę oraz zachowanie obiektów operacyjnych (np. `EmployeeType` wiążący stanowisko z dozwolonym `PayrollType` i `RetirementPlanType`), edytowalny przez uprawnionych użytkowników (`p. 330–332`).
- **Twarde reguły i mechanika Evansa**:
  1. To **bardzo potężny, ale kosztowny wzorzec**: podnosi abstrakcję, utrudnia debugowanie (znaczenie obiektu zależy od danych konfiguracyjnych w bazie!) i kusi programistów do ucieczki w zupełną generyczność (`Entity` + `Attribute` + `Value` EAV!).
  2. Stosuj go **punktowo** (tylko dla tego fragmentu, w którym kombinatoryka typów jest autentycznym wymogiem użytkownika), a nie jako globalną religię całego systemu, chyba że budujesz platformę no-code/katalogową (`p. 332`).
- **Not this if (Anty-sygnały)**:
  - Masz 3 stabilne warianty algorytmu zmieniane przez programistów raz na pół roku → zwykłe `strategy-policy` jest 10 razy prostsze i czytelniejsze niż `knowledge-level`!
- **Pitfalls (Pułapki)**: *Inner-Platform Effect* / anty-wzorzec tabeli `EAV` (zbudowanie słabego, nietypowanego języka programowania w rekordach SQL tam, gdzie nikt nie prosił o edycję typów przez użytkownika).
- **Domain Drivers Bridge**: Pojawia się w systemach definiowania dynamicznych szablonów zasobów, matryc kompetencji lub konfigurowalnych schematów alokacji (*Capability Definitions* sterujące instancjami *Allocations*).
- **Relacje**: Upstream: `analysis-patterns`, `evolving-order` · Cięższa alternatywa dla: `strategy-policy`.
- **Source**: [ch16-large-scale-structure.md](../source/ch16-large-scale-structure.md#knowledge-level) (`Evans03.pdf`, p. 326–332).

---

### PLUGGABLE COMPONENT FRAMEWORK (`id: pluggable-component-framework`) — [p. 333–338]
- **Fit (Pytanie rozstrzygające)**: Czy po wieloletnim dojrzewaniu domeny i wyłonieniu niezwykle stabilnego `ABSTRACT CORE` istnieje realna potrzeba wpinania niezależnie pisanych przez różne firmy/zespoły komponentów w jeden wspólny hub architektoniczny?
- **Bridge words / Signals (EN / PL)**: mature ecosystem component hub, SEMATECH CIM framework, strict Abstract Core contract, high up-front restriction warning, "framework wymiennych komponentów".
- **Alexandrian Essence**:
  - *Forces*: Gdy dziesiątki niezależnych aplikacji (np. sterowniki maszyn różnych producentów w fabryce półprzewodników SEMATECH, `p. 333–334`) muszą współpracować wokół tych samych pojęć, pisanie par translatorów `N x N` załamuje koszty wdrożeń, a `Shared Kernel` między obcymi firmami jest niemożliwy (`p. 333`).
  - *Therefore*: Wydestyluj dojrzały `ABSTRACT CORE` interfejsów i protokołów interakcji oraz stwórz hub/framework pozwalający swobodnie podmieniać różnorodne implementacje tych interfejsów, pod warunkiem że aplikacje rozmawiają wyłącznie przez `ABSTRACT CORE` (`p. 333`).
- **Twarde reguły i mechanika Evansa**:
  1. **Czerwony alarm Evansa (`p. 334–336`)**: To wzorzec wyłącznie dla **bardzo dojrzałych domen po zbudowaniu wcześniej kilku pełnych aplikacji**! Narzucony na początku projektu dusi ewolucję modelu, ogranicza opcje projektowe aplikacji klienckich i niemal gwarantuje porażkę.
- **Not this if (Anty-sygnały)**:
  - Projekt jest w fazie odkrywania modelu lub integracja dotyczy kilku usług własnej firmy → użyj `evolving-order` + `open-host-service` / `published-language`, nigdy `pluggable-component-framework`!
- **Pitfalls (Pułapki)**: Ambicje architekta „zbudujmy od razu ogólną platformę wtyczkową na każdą przyszłą potrzebę”.
- **Domain Drivers Bridge**: Przestroga przed przedwczesną generalizacją i nadmiernym sztywnym sprzężeniem kontraktowym między autonomicznymi modelami.
- **Relacje**: Wymaga uprzedniego: `abstract-core`, `segregated-core` · Ograniczany przez: `evolving-order`, `strategic-design-essentials`.
- **Source**: [ch16-large-scale-structure.md](../source/ch16-large-scale-structure.md#pluggable-component-framework) (`Evans03.pdf`, p. 333–338).

---

### STRATEGIC DESIGN INTEGRATION & 6 ESSENTIALS (`id: strategic-design-essentials`) — [p. 339–348]
- **Fit (Pytanie rozstrzygające)**: Czy decyzje strategiczne (granice kontekstów, destylacja `Core`, struktura wielkoskalowa) zaczynają się od rzetelnej diagnozy stanu obecnego (*Assessment First*) i przestrzegają 6 zasad chroniących zespół przed wieżą z kości słoniowej i „frameworkami dla głupków”?
- **Bridge words / Signals (EN / PL)**: Assessment First, combining Bounded Contexts + Distillation + Large-Scale Structure, 6 essentials of strategic decision making, "Don't write frameworks for dummies", "Objects are specialists, developers are generalists", "zasady podejmowania decyzji strategicznych".
- **Alexandrian Essence**:
  - *Forces*: Wielkoskalowa strategia oderwana od codziennego kodu zamienia się w martwą biurokrację lub toksyczne frameworki ograniczające programistów aplikacji (`p. 344–347`).
  - *Therefore*: Zacznij zawsze od oceny zastanej rzeczywistości (*Assessment First*: narysuj obecną `CONTEXT MAP`, zbadaj `UBIQUITOUS LANGUAGE`, wskaż prawdziwy `CORE DOMAIN`), a proces kształtowania strategii oprzyj na **6 żelaznych zasadach** (`p. 343–348`).
- **Twarde reguły i mechanika Evansa** (`6 Essentials`, `p. 345–348`):
  1. **Must reach entire team**: strategia, której nie zna i nie rozumie cały zespół we wspólnym języku, nie istnieje.
  2. **Must absorb feedback**: strategia bez pętli zwrotnej od `hands-on-modelers` jest ślepa.
  3. **Must allow evolution**: plan musi zakładać zmianę samej struktury (`evolving-order`).
  4. **Must not siphon off all the best and brightest**: nigdy nie wyciągaj wszystkich najlepszych programistów do „zespołu architektury/platformy”, zostawiając `CORE DOMAIN` najsłabszym!
  5. **Minimalism and Humility**: w projektowaniu strategicznym mniej znaczy więcej — każda nadmiarowa reguła szkodzi.
  6. **Objects are Specialists; Developers are Generalists (oraz *Don't write frameworks for dummies*, `p. 346–348`)**: Obiekty domenowe mają wąskie, ostre role, ale programiści muszą rozumieć pełny cykl modelowania; budowanie restrykcyjnych technicznych frameworków mających „ochronić słabych programistów przed błędami” kończy się sparaliżowaniem dobrych i wyprodukowaniem mechanicznej papki bez modelu!
- **Not this if (Anty-sygnały)**:
  - Próbujesz naprawić brak kompetencji zespołu za pomocą skomplikowanego wewnętrznego generatora/frameworka → złamiesz zasadę nr 6; zamiast tego zastosuj `smart-ui` dla prostych kontekstów lub mentoring w parze przy `core-domain`!
- **Pitfalls (Pułapki)**: Tworzenie centralnych komisji architektonicznych zatwierdzających diagramy bez kontaktu z kodem i domeną.
- **Domain Drivers Bridge**: Klamra spinająca cały warsztat architekta w *Domain Drivers*: pokora wobec domeny, diagnoza faktów przed projektowaniem docelowym i dobór narzędzi proporcjonalny do klasy problemu.
- **Relacje**: Integruje wszystkie trzy filary Części IV: `context-map`, `core-domain` oraz `evolving-order`.
- **Source**: [ch17-bringing-strategy-together.md](../source/ch17-bringing-strategy-together.md#17-bringing-the-strategy-together) (`Evans03.pdf`, p. 339–348).
