# Część IV (Rozdział 14): Utrzymywanie Integralności Modelu i Context Mapping (`04-strategic-context-mapping`)

Karty operacyjne dla Rozdziału 14 *Maintaining Model Integrity* (`p. 233–278`). Definiują granice spójności modeli w dużych systemach i organizacjach oraz kanoniczny katalog relacji integracyjnych między zespołami.

---

## Matryca Decyzyjna Relacji Między Kontekstami (`Context Map Selector`)

| Kontrola / wpływ na Upstream | Jakość modelu Upstream | Zależność biznesowa i organizacyjna | Wzorzec relacji (`id`) |
|---|---|---|---|
| Jeden zespół / wspólna baza kodu | Wysoka (własny model) | Pełna unifikacja w jednej granicy | `BOUNDED CONTEXT` + `CONTINUOUS INTEGRATION` (`continuous-integration`) |
| Dwa blisko współpracujące zespoły | Wysoka, wspólne jądro | Silne zazębienie, zaufanie i wspólne testy | `SHARED KERNEL` (`shared-kernel`) |
| Downstream ma głos u wspólnego szefa | Dobra / rozwijana | Upstream budżetuje potrzeby Downstream | `CUSTOMER/SUPPLIER` (`customer-supplier`) |
| Zero wpływu na Upstream | Dobra / akceptowalna | Brak sensu pisania drogiej warstwy translacji | `CONFORMIST` (`conformist`) |
| Zero wpływu na Upstream / Legacy | Słaba, obca lub niestabilna | Chroń własny `Core Domain` przed skażeniem | `ANTICORRUPTION LAYER` (`anticorruption-layer`) |
| Jeden Upstream obsługuje wielu klientów | Uporządkowany protokół | Unikaj pisania N osobnych translatorów | `OPEN HOST SERVICE` + `PUBLISHED LANGUAGE` (`open-host-service`, `published-language`) |
| Brak istotnej zależności domenowej | Dowolna | Koszt integracji przewyższa korzyść biznesową | `SEPARATE WAYS` (`separate-ways`) |

---

### BOUNDED CONTEXT (`id: bounded-context`) — [p. 238–241]
- **Fit (Pytanie rozstrzygające)**: Czy zbiór kodu, schematów bazy danych i pracy zespołu ma jawnie wyznaczoną granicę, wewnątrz której każde słowo z `UBIQUITOUS LANGUAGE` oznacza dokładnie jedno, niesprzeczne pojęcie?
- **Bridge words / Signals (EN / PL)**: enterprise-wide model fallacy, false cognates (homonyms), silent concept duplication, model splinters, cell membrane analogy, "jedno słowo znaczy co innego w dwóch działach", próba stworzenia jednego modelu dla całej firmy.
- **Alexandrian Essence**:
  - *Forces*: Całkowita unifikacja modelu domenowego dla dużego systemu nie jest ani wykonalna, ani opłacalna (`p. 235`), ale nieświadome mieszanie kodu opartego na różnych modelach rodzi błędy, chaos komunikacyjny i rozmywa odpowiedzialność (`p. 238`).
  - *Therefore*: Jawnie zdefiniuj kontekst, w którym obowiązuje dany model — wyznacz jego granice w organizacji zespołu, obszarach aplikacji, repozytoriach kodu i schematach baz danych; wewnątrz granic utrzymuj żelazną spójność modelu, a na zewnątrz nie przejmuj się cudzymi definicjami (`p. 239`).
- **Twarde reguły i mechanika Evansa**:
  1. **Dwa objawy pęknięcia kontekstu (`Recognizing Splinters`, `p. 240–241`)**:
     - *False Cognates (Fałszywi przyjaciele)*: dwie osoby używają tego samego słowa (`Charge` w fakturowaniu klienta vs `Charge` w wypłacie dostawcy, `Account`, `Order`) myśląc, że mówią o tym samym obiekcie, co prowadzi do wzajemnego psucia kodu.
     - *Duplicate Concepts (Zduplikowane pojęcia)*: dwa zespoły/osoby piszą równolegle dwie klasy robiące dokładnie to samo pod różnymi nazwami, co prowadzi do rozjeżdżania się reguł.
  2. `BOUNDED CONTEXT` **nie jest tym samym co `MODULE` (pakiet)**: moduł organizuje elementy *wewnątrz* jednego modelu, podczas gdy `Bounded Context` wyznacza granicę (błonę komórkową, `p. 235`), za którą ten model przestaje obowiązywać!
- **Not this if (Anty-sygnały)**:
  - Chcesz jedynie uporządkować 30 klas należących do jednego spójnego modelu budowanego przez jeden mały zespół → użyj `module`, nie mnóż sztucznie osobnych `Bounded Contexts` tracąc integrację (`p. 242`)!
- **Pitfalls (Pułapki)**: Ambitna budowa „jednego kanonicznego modelu encji korporacyjnej `Customer` / `Product`” dla wszystkich działów firmy; współdzielenie tych samych tabel bazy danych przez dwa konteksty bez jawnego `shared-kernel`.
- **Domain Drivers Bridge**: Fundament **Mapy Autonomicznych Modeli (Moduł 06)** — każdy autonomiczny model posiada własną semantykę pojęć, własne źródło prawdy i rozmawia ze światem przez jawne kontrakty, nie przez współdzielone encje ORM.
- **Relacje**: Upstream: `ubiquitous-language`, `model-driven-design`, `contemplate-contradictions` · Wymaga wewnątrz: `continuous-integration` · Zewnętrznie mapowany przez: `context-map`.
- **Source**: [ch14-maintaining-model-integrity.md](../source/ch14-maintaining-model-integrity.md#bounded-context) (`Evans03.pdf`, p. 238–241).

---

### CONTINUOUS INTEGRATION (`id: continuous-integration`) — [p. 242–243]
- **Fit (Pytanie rozstrzygające)**: Czy wewnątrz pojedynczego `BOUNDED CONTEXT` zespół posiada dyscyplinę częstego scalania kodu, testów automatycznych i wspólnego szlifowania języka, która natychmiast wykrywa rozszczepienie modelu?
- **Bridge words / Signals (EN / PL)**: long-lived feature branches, model fragmentation within one team, automated domain test suite, relentless Ubiquitous Language exercise, "rozjazd modelu wewnątrz jednego zespołu", długowieczne branche.
- **Alexandrian Essence**:
  - *Forces*: Nawet w zespole 3–4 osób pracujących w tym samym `BOUNDED CONTEXT` rozumienie pojęć w różnych głowach naturalnie dryfuje; z kolei dzielenie systemu na mikro-konteksty jednoosobowe niszczy wartość spójnego modelu (`p. 242`).
  - *Therefore*: Wdróż proces bardzo częstego scalania całego kodu i artefaktów wsparty automatycznymi testami wyłapującymi niespójności oraz nieustannie ćwicz `UBIQUITOUS LANGUAGE`, by uzgadniać ewoluujące pojęcia (`p. 243`).
- **Twarde reguły i mechanika Evansa**:
  1. W DDD *Continuous Integration* dotyczy **zarówno kodu, jak i pojęć modelu** — niescalony przez dwa tygodnie branch to dwa różne modele domenowe, których późniejsze zderzenie rozmywa `CONCEPTUAL CONTOURS`.
  2. Obowiązuje **wyłącznie wewnątrz jednego `BOUNDED CONTEXT`** — nigdy nie próbuj prowadzić globalnego CI wymuszającego jeden model między odrębnymi kontekstami!
- **Not this if (Anty-sygnały)**:
  - Dwa zespoły świadomie mają różne modele dostosowane do różnych potrzeb biznesowych → nie narzucaj im wspólnego CI jednego modelu; użyj wzorców z `context-map`!
- **Pitfalls (Pułapki)**: Traktowanie CI wyłącznie jako skryptu Jenkinsa/GitHub Actions budującego binaria bez rozmowy o kolizjach nazw i pojęć w kodzie.
- **Domain Drivers Bridge**: Chroni integralność wewnętrzną autonomicznego modułu oraz zestaw testów zachowania (`four-layer-test-architecture` w `dd-ai/008`).
- **Relacje**: Upstream: `bounded-context`, `ubiquitous-language`, `hands-on-modelers` · Wspiera: `supple-design`.
- **Source**: [ch14-maintaining-model-integrity.md](../source/ch14-maintaining-model-integrity.md#continuous-integration) (`Evans03.pdf`, p. 242–243).

---

### CONTEXT MAP (`id: context-map`) — [p. 244–250]
- **Fit (Pytanie rozstrzygające)**: Czy zespół ma jawnie nazwaną i narysowaną mapę **faktycznie istniejących** dziś `BOUNDED CONTEXTS` (w tym systemów nieobiektowych/legacy) wraz z realnymi punktami styku, translacji i relacjami organizacyjnymi między zespołami?
- **Bridge words / Signals (EN / PL)**: map the existing terrain first, bleeding context boundaries, implicit translation in random services, boundary contract tests, "mapuj stan faktyczny, nie życzeniowy", przeciekanie modeli na styku systemów.
- **Alexandrian Essence**:
  - *Forces*: Ludzie z innych zespołów nie znają granic naszego modelu i nieświadomie rozmywają jego krawędzie podczas integracji, powodując wzajemne „krwawienie” modeli do siebie (`p. 244`).
  - *Therefore*: Zidentyfikuj każdy model działający w projekcie (włącznie z niejawnymi modelami podsystemów legacy), nazwij każdy `BOUNDED CONTEXT` włączając tę nazwę do `UBIQUITOUS LANGUAGE`, opisz wszystkie punkty kontaktu i translacji oraz **zmapuj najpierw istniejący teren — transformacje odłóż na później** (`p. 244`).
- **Twarde reguły i mechanika Evansa**:
  1. **Żelazna reguła realizmu (`Map the existing terrain`, `p. 244, 249`)**: Mapa Kontekstów opisuje stan *jaki jest dziś* (nawet jeśli integracja jest brzydką łatą przez plik CSV lub bezpośredni odczyt cudzej tabeli!), a nie docelową architekturę marzeń. Dopiero mając prawdziwą mapę można planować `context-transformations`.
  2. **Testowanie na granicach (`p. 249`)**: Punkty styku kontekstów często mają słabe wsparcie typów kompilatora — obłóż translatory automatycznymi testami kontraktowymi kompensującymi niejasności interfejsów!
  3. Nazwy kontekstów wchodzą do rozmów zespołu: zamiast mówić „u nich `Customer` ma inne pola”, mówimy „w `Booking Context` operujemy na `Cargo Shipper`, a w `Billing Context` na `Account Holder`” (`p. 250`).
- **Not this if (Anty-sygnały)**:
  - Rysujesz diagram technicznych wdrożeń serwerów/kontenerów Docker bez analizy spójności modeli i relacji zespołów → to diagram wdrożenia, nie `context-map`!
- **Pitfalls (Pułapki)**: Ukrywanie niewygodnych, „tymczasowych” połączeń bazodanowych na mapie; zaczynanie od wielkiej reorganizacji granic przed zrozumieniem obecnych przepływów.
- **Domain Drivers Bridge**: Punkt wejścia do analizy wpływu zmian między modułami (`dd-ai/006` — `context-map.md` + `shake-the-model`) oraz klasyfikacji integracji (`dd-ai/009`).
- **Relacje**: Upstream: `bounded-context` · Kataloguje relacje: `shared-kernel`, `customer-supplier`, `conformist`, `anticorruption-layer`, `separate-ways`, `open-host-service`, `published-language`.
- **Source**: [ch14-maintaining-model-integrity.md](../source/ch14-maintaining-model-integrity.md#context-map) (`Evans03.pdf`, p. 244–250).

---

### SHARED KERNEL (`id: shared-kernel`) — [p. 251–252]
- **Fit (Pytanie rozstrzygające)**: Czy dwa blisko współpracujące zespoły mogą wydzielić **mały**, jawnie oznaczony podzbiór wspólnego modelu (kodu i/lub bazy), którego żadna strona nie może zmienić bez konsultacji i przejścia testów obu zespołów?
- **Bridge words / Signals (EN / PL)**: co-owned model subset, shared domain library/schema with dual CI tests, high coordination trust, avoiding translation overhead between close teams, "wspólne jądro dwóch zespołów".
- **Alexandrian Essence**:
  - *Forces*: Nieskoordynowane zespoły budujące ściśle powiązane aplikacje duplikują pracę i wydają fortunę na warstwy translacji, a z kolei połączenie ich w jeden gigantyczny zespół pod wspólnym CI przekracza możliwości komunikacyjne (`p. 251`).
  - *Therefore*: Wyznacz jawny, niewielki podzbiór modelu domenowego (wraz z kodem lub schematem bazy), nadaj mu specjalny status wymagający konsultacji przed każdą zmianą i regularnie integruj system uruchamiając testy obu zespołów (`p. 251`).
- **Twarde reguły i mechanika Evansa**:
  1. Utrzymuj `SHARED KERNEL` **tak małym, jak to możliwe** — ma zawierać tylko to, czego oba konteksty naprawdę potrzebują dzielić bez translacji (`p. 252`).
  2. Wymaga realnej dyscypliny organizacyjnej: jeśli jeden zespół zmienia jądro bez uzgodnienia i psuje build drugiego, wzorzec natychmiast upada.
- **Not this if (Anty-sygnały)**:
  - Zespoły nie mają zaufania, podlegają skonfliktowanym priorytetom lub jeden z nich nie ma motywacji do konsultacji → użyj `conformist` lub `anticorruption-layer`, nigdy `shared-kernel`!
  - Chcesz współdzielić techniczne utilsy logowania/HTTP → to zwykła biblioteka techniczna, nie `Shared Kernel` domenowy.
- **Pitfalls (Pułapki)**: Rozrastanie się „wspólnej paczki `common-domain`” do śmietnika zawierającego połowę obu systemów (powstaje rozproszony monolit z maksymalnym *Connascence*).
- **Domain Drivers Bridge**: W nowoczesnych systemach stosowany bardzo ostrożnie (np. wyłącznie dla stabilnych typów bazowych / identyfikatorów), bo nadużyty niszczy autonomię wdrożeniową modeli z Modułu 06.
- **Relacje**: Upstream: `context-map` · Ścieżki transformacji (`context-transformations`): pomost od `separate-ways` lub krok pośredni do pełnego `continuous-integration`.
- **Source**: [ch14-maintaining-model-integrity.md](../source/ch14-maintaining-model-integrity.md#shared-kernel) (`Evans03.pdf`, p. 251–252).

---

### CUSTOMER/SUPPLIER DEVELOPMENT TEAMS (`id: customer-supplier`) — [p. 252–254]
- **Fit (Pytanie rozstrzygające)**: Czy dwa zespoły pozostają w relacji *upstream -> downstream* pod wspólnym parasolem zarządczym, gdzie zespół *downstream* może formalnie negocjować priorytety jako klient i zabezpieczyć swoje potrzeby wspólnymi testami akceptacyjnymi?
- **Bridge words / Signals (EN / PL)**: upstream/downstream dependency, downstream as planning customer, joint automated acceptance tests in upstream CI, negotiated backlog budget, "zespół klient-dostawca", testy kontraktowe w CI dostawcy.
- **Alexandrian Essence**:
  - *Forces*: Zespół *downstream* bywa bezbronny wobec priorytetów *upstream*, a jednocześnie zespół *upstream* boi się ruszyć własny kod z obawy przed zepsuciem systemu *downstream* lub tonie w biurokratycznych procedurach zgód (`p. 252`).
  - *Therefore*: Ustanów formalną relację klient–dostawca, w której przedstawiciele *downstream* uczestniczą w planowaniu iteracji *upstream* negocjując zadania, oraz wspólnie zbudujcie automatyczne testy akceptacyjne odpalane w CI zespołu *upstream* (`p. 253`).
- **Twarde reguły i mechanika Evansa**:
  1. **Dwa absolutnie niezbędne warunki działania (`p. 253–254`)**: (a) relacja musi mieć oparcie w strukturze zarządzania (ostatecznie wspólny decydent rozstrzygający spory budżetowe, jak w przykładzie *Yield Analysis vs Booking* na str. `253`, ale NIE w firmie ubezpieczeniowej z różnymi wiceprezesami!), (b) wspólny zestaw testów regresyjnych uwalniający *upstream* od strachu przed refaktoryzacją.
- **Not this if (Anty-sygnały)**:
  - Zespół *upstream* należy do innego pionu/zewnętrznego dostawcy i nie ma żadnego interesu w priorytetach Twojego projektu (puste obietnice z dobrej woli!) → **nie łudź się**, że jesteś `Customer`; wybierz `conformist` lub `anticorruption-layer` (`p. 255`)!
- **Pitfalls (Pułapki)**: Dawanie zespołowi *downstream* twardego prawa weta na każdą zmianę wewnętrzną u dostawcy zamiast oparcia kontraktu na automatycznych testach akceptacyjnych.
- **Domain Drivers Bridge**: Bezpośredni przodek *Consumer-Driven Contract Testing* (`message-contracts-and-tests` w `dd-ai/009`).
- **Relacje**: Upstream: `context-map` · Alternatywy przy braku wpływu na upstream: `conformist`, `anticorruption-layer`.
- **Source**: [ch14-maintaining-model-integrity.md](../source/ch14-maintaining-model-integrity.md#customersupplier-development-teams) (`Evans03.pdf`, p. 252–254).

---

### CONFORMIST (`id: conformist`) — [p. 255–256]
- **Fit (Pytanie rozstrzygające)**: Czy jesteś całkowicie uzależniony od systemu *upstream*, który nie dostosuje się do Ciebie, ale jego model domenowy jest na tyle przyzwoity i spójny z Twoimi potrzebami, że przejęcie go 1:1 jest lepsze niż kosztowna warstwa translacji?
- **Bridge words / Signals (EN / PL)**: helpless downstream, unmotivated upstream, adopt upstream model slavishly, eliminate translation layer cost, reuse well-designed library/platform model, "podporządkowanie modelowi dostawcy".
- **Alexandrian Essence**:
  - *Forces*: Gdy *upstream* nie ma żadnej motywacji do wspierania *downstream*, wiara w jego mgliste obietnice kończy się opóźnieniami, a budowa gigantycznego translatora dla ogromnego interfejsu może przerosnąć siły zespołu (`p. 255`).
  - *Therefore*: Wyeliminuj złożoność translacji między kontekstami poprzez bezwzględne przejęcie modelu zespołu *upstream* jako własnego — ograniczysz swobodę projektową, ale zyskasz prostotę integracji i wspólny `UBIQUITOUS LANGUAGE` z dostawcą (`p. 256`).
- **Twarde reguły i mechanika Evansa**:
  1. **Różnica `CONFORMIST` vs `SHARED KERNEL` (`p. 256`)**: Technicznie kod może wyglądać podobnie (korzystasz z tych samych typów), ale decyzyjnie to przepaść — w `Shared Kernel` dwie strony *współrządzą*, a w `Conformist` komunikacja i władza nad modelem płyną **wyłącznie w jedną stronę** (od *upstream* do Ciebie).
  2. Rozsądny wybór przy korzystaniu z dobrze zaprojektowanego komponentu zewnętrznego lub bogatego API platformowego w obszarze niebędącym Twoim unikalnym wyróżnikiem.
- **Not this if (Anty-sygnały)**:
  - Model *upstream* to chaotyczne legacy bez pojęć obiektowych albo fundamentalnie kłóci się z Twoim `core-domain` → przejęcie go zniszczy Twój projekt; musisz postawić `anticorruption-layer`!
  - Zależność od *upstream* jest znikoma i daje się jej całkiem uniknąć → `separate-ways`.
- **Pitfalls (Pułapki)**: „Pół-konformizm” — częściowe modyfikowanie przejętych klas dostawcy bez pełnego `ACL`, co daje jednocześnie ból niezgodnego modelu i koszt ręcznego łatania przy każdej aktualizacji dostawcy.
- **Domain Drivers Bridge**: W klasie **Integration** świadoma decyzja handlowa: oszczędzamy budżet inżynieryjny w poddomenach wspierających, podporządkowując się modelowi zewnętrznego dostawcy (np. operatora płatności lub kadrowego ERP).
- **Relacje**: Upstream: `context-map` · Kontrastuje z: `anticorruption-layer`, `shared-kernel`, `customer-supplier`.
- **Source**: [ch14-maintaining-model-integrity.md](../source/ch14-maintaining-model-integrity.md#conformist) (`Evans03.pdf`, p. 255–256).

---

### ANTICORRUPTION LAYER (`id: anticorruption-layer`) — [p. 257–261]
- **Fit (Pytanie rozstrzygające)**: Czy Twój nowy, czysty model (zwłaszcza `CORE DOMAIN`) musi intensywnie integrować się z obcym lub przestarzałym systemem o niepasującym modelu pojęciowym, przed którego wyciekiem musisz się bezwzględnie obronić?
- **Bridge words / Signals (EN / PL)**: legacy integration pollution, model leakage across boundary, Facade + Adapter + Translator triad, isolating boundary service, Strangler Fig / legacy phase-out, "warstwa antykorupcyjna", ochrona modelu przed legacy/zewnętrznym API.
- **Alexandrian Essence**:
  - *Forces*: Bezpośrednie łączenie czystego modelu z dużym interfejsem legacy szybko zatruwa nowe klasy obcymi strukturami tabel, prymitywami i skrótami myślowymi starego systemu, niwecząc intencję nowego modelu (`p. 257`).
  - *Therefore*: Zbuduj warstwę izolującą, która wystawia klientom w Twoim systemie interfejs wyrażony **wyłącznie w pojęciach Twojego własnego modelu domenowego** (jako `SERVICE`), a pod spodem komunikuje się z obcym systemem przez jego istniejące API, tłumacząc pojęcia w jedną lub obie strony (`p. 258`).
- **Twarde reguły i mechanika Evansa** (anatomia wewnętrzna ze str. `258–260`, `Figure 14.7`):
  1. **Publiczny punkt wejścia w Twoim systemie**: `Domain Service` (lub `Repository`) mówiący w 100% Twoim `UBIQUITOUS LANGUAGE`.
  2. **Facade (opcjonalnie po stronie obcego systemu)**: upraszcza i zawęża zagmatwane API starego systemu wyłącznie do operacji potrzebnych integracji, nadal w języku starego systemu. (Zbędna, jeśli obcy system ma już czysty interfejs).
  3. **Adapter**: opakowuje protokół techniczny/komunikacyjny między Twoim serwisem a `Facade` obcego systemu.
  4. **Translator**: bezstanowy obiekt wykonujący właściwą konwersję pojęciową i danych między obiektami obu modeli (testowalny jednostkowo w pełnej izolacji!).
  5. Do `ACL` wolno dodać zachowania specyficzne *wyłącznie dla samego styku obu systemów* (np. log audytowy wywołań zewnętrznych lub śledzenie korelacji ID, `p. 259`).
- **Not this if (Anty-sygnały)**:
  - Model dostawcy jest czysty i dobrze pasuje do Twojego zadania → nie pisz zbędnego `ACL`, wybierz `conformist` (`p. 259`).
  - Sam jesteś właścicielem systemu *upstream* i obsługujesz 8 różnych klientów → zamiast zmuszać wszystkich do budowania ciężkich `ACL`, wystaw u siebie `open-host-service` z `published-language`.
- **Pitfalls (Pułapki)**: Niedocenienie kosztu utrzymania ogromnego, dwukierunkowego `ACL`; wpuszczanie DTO obcego systemu przez interfejs `ACL` do warstwy domenowej (wtedy to zwykły klient HTTP, a nie warstwa antykorupcyjna!).
- **Domain Drivers Bridge**: Podstawowa tarcza ochronna granic w **Mapie Autonomicznych Modeli** i w klasie **Integration** (chroni przed *Connascence of Meaning / Type* z zewnętrznym światem).
- **Relacje**: Upstream: `bounded-context`, `context-map`, `service` · Kluczowy w transformacji: wygaszanie legacy (`context-transformations`).
- **Source**: [ch14-maintaining-model-integrity.md](../source/ch14-maintaining-model-integrity.md#anticorruption-layer) (`Evans03.pdf`, p. 257–261).

---

### SEPARATE WAYS (`id: separate-ways`) — [p. 261–262]
- **Fit (Pytanie rozstrzygające)**: Czy koszt integracji dwóch zbiorów funkcjonalności (w middleware, bazie lub warstwie logiki) jest niewspółmiernie wysoki wobec znikomej korzyści biznesowej z ich automatycznego połączenia?
- **Bridge words / Signals (EN / PL)**: cut unnecessary integration, zero domain dependency, independent specialized apps, copy-paste/portal UI coexistence, ROI of non-integration, "osobne drogi", rezygnacja ze zbędnej integracji.
- **Alexandrian Essence**:
  - *Forces*: Integracja jest **zawsze kosztowna** (narzuca kompromisy w modelach, testy na styku, uzgodnienia harmonogramów), a czasem dwie grupy wymagań nie mają ze sobą żadnej istotnej zależności merytorycznej (`p. 261`).
  - *Therefore*: Zadeklaruj `BOUNDED CONTEXT` jako całkowicie niezależny od pozostałych — pozwól deweloperom znaleźć proste, wyspecjalizowane rozwiązanie w małym zakresie (nawet w `smart-ui`), rezygnując ze współdzielenia logiki i danych (`p. 261`).
- **Twarde reguły i mechanika Evansa**:
  1. Zanim wybierzesz dowolny wzorzec integracji, bezwzględnie zapytaj: *„Czy naprawdę musimy to integrować?”* (W przykładzie ubezpieczeniowym na str. `261–262` odcięcie egzotycznej funkcji do osobnej mikro-aplikacji uratowało zarówno główny projekt, jak i samą funkcję).
  2. **Ostrzeżenie jednokierunkowe (`p. 262`)**: Ze ścieżki `SEPARATE WAYS` bardzo trudno wrócić później do pełnej integracji — dlatego upewnij się, że nie rozcinasz w ten sposób samego `core-domain`!
- **Not this if (Anty-sygnały)**:
  - Oba procesy muszą współdzielić spójne decyzje lub użytkownik traci krytyczny czas i popełnia kosztowne błędy przepisując dane ręcznie → użyj lekkiej integracji przez zdarzenia / `published-language` lub `anticorruption-layer`.
- **Pitfalls (Pułapki)**: Dogmatyczne „wszystko w firmie musi rozmawiać ze wszystkim przez korporacyjną szynę ESB/Kafka” tam, gdzie dwa procesy są całkowicie rozłączne biznesowo.
- **Domain Drivers Bridge**: Najtańszy sposób redukcji złożoności w klasie **Integration** — świadome odrzucenie integracji technicznej tam, gdzie brak realnego sprzężenia procesowego.
- **Relacje**: Upstream: `bounded-context`, `context-map` · Ewentualny powrót wyłącznie przez kontrolowaną transformację `Separate Ways -> Shared Kernel` (`context-transformations`).
- **Source**: [ch14-maintaining-model-integrity.md](../source/ch14-maintaining-model-integrity.md#separate-ways) (`Evans03.pdf`, p. 261–262).

---

### OPEN HOST SERVICE (`id: open-host-service`) — [p. 263–264]
- **Fit (Pytanie rozstrzygające)**: Czy Twój podsystem musi integrować się z **wieloma** różnymi podsystemami klienckimi, tak że budowanie dedykowanego translatora dla każdego z nich sparaliżowałoby Twój zespół?
- **Bridge words / Signals (EN / PL)**: one-to-many subsystem integration, public service protocol, one-off translator for eccentric client, API contract stability, "otwarty protokół usługowy dla wielu klientów".
- **Alexandrian Essence**:
  - *Forces*: Utrzymywanie osobnej warstwy translacji dla każdego kolejnego konsumenta pochłania coraz więcej pracy i blokuje rozwój podsystemu źródłowego (`p. 263`).
  - *Therefore*: Zdefiniuj i otwórz udokumentowany protokół dający dostęp do Twojego podsystemu jako zestaw `SERVICES`; rozwijaj ten wspólny protokół dla ogólnych potrzeb, a specyficzne dziwactwa pojedynczego klienta obsłuż jednorazowym mikro-translatorem na boku, utrzymując główny protokół w czystości (`p. 263`).
- **Twarde reguły i mechanika Evansa**:
  1. Niemal zawsze łączony w parę z `PUBLISHED LANGUAGE` jako formatem wymiany danych protokołu.
  2. Nie zaśmiecaj głównego protokołu specyficznymi flagami jednego ekscentrycznego podsystemu!
- **Not this if (Anty-sygnały)**:
  - Masz tylko jednego konsumenta w ścisłej współpracy → prostszy jest zwykły układ `customer-supplier` bez narzutu otwartego, wersjonowanego protokołu publicznego.
- **Pitfalls (Pułapki)**: Wystawienie surowych wewnętrznych tabel bazy danych lub klas ORM jako „otwartego API”, co zamraża wewnętrzny model i uniemożliwia jego refaktoryzację (`p. 264`)!
- **Domain Drivers Bridge**: Wzorzec budowy publicznych fasad modułów i kontraktów usługowych/zdarzeniowych w architekturze autonomicznych modeli (`dd-ai/009`).
- **Relacje**: Upstream: `context-map`, `service` · Naturalny partner: `published-language`.
- **Source**: [ch14-maintaining-model-integrity.md](../source/ch14-maintaining-model-integrity.md#open-host-service) (`Evans03.pdf`, p. 263–264).

---

### PUBLISHED LANGUAGE (`id: published-language`) — [p. 264–266]
- **Fit (Pytanie rozstrzygające)**: Czy komunikacja między kilkoma kontekstami (lub organizacjami) wymaga stabilnego, dobrze udokumentowanego, neutralnego języka wymiany informacji, aby żaden wewnętrzny model domenowy nie został zamrożony jako format transferowy?
- **Bridge words / Signals (EN / PL)**: shared interchange schema, industry standard format (CML, FIX, ISO 20022), public domain event vocabulary, decoupling internal model from wire contract, "opublikowany język wymiany / kontrakt zdarzeń".
- **Alexandrian Essence**:
  - *Forces*: Bezpośrednie tłumaczenie `N x N` między słabo udokumentowanymi wewnętrznymi modelami jest kruche, a użycie wewnętrznego modelu jednego zespołu jako formatu wymiany **zamraża go** i blokuje refaktoryzację (`p. 264`).
  - *Therefore*: Użyj dobrze udokumentowanego, współdzielonego języka wyrażającego niezbędną informację domenową jako wspólnego medium komunikacji, tłumacząc dane na wejściu i wyjściu z każdego kontekstu (`p. 264`).
- **Twarde reguły i mechanika Evansa**:
  1. Przykład Chemical Markup Language (`CML`, `p. 265`): dziesiątki programów laboratoryjnych, symulacyjnych i patentowych tłumaczą własne reprezentacje cząsteczek do i z jednego otwartego formatu `CML` zamiast budować dziesiątki par konwerterów.
  2. `PUBLISHED LANGUAGE` musi być dostatecznie zwięzły i celowy — nie wpychaj do niego wewnętrznych szczegółów implementacyjnych żadnego pojedynczego modułu!
- **Not this if (Anty-sygnały)**:
  - Dwa konteksty wykonują jedno bardzo wąskie wywołanie punkt-punkt wewnątrz małego projektu → prosty kontrakt DTO w relacji `customer-supplier` wystarczy.
- **Pitfalls (Pułapki)**: Wyciekanie pełnego stanu wewnętrznego agregatu jako payloadu publicznego zdarzenia (*Passive-Aggressive Events* / sprzężenie modeli przez broker wiadomości!).
- **Domain Drivers Bridge**: Kluczowa decyzja w [problem-classifier](file:///home/user/Pulpit/My/DDD/zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/.agents/skills/problem-classifier/SKILL.md) (klasa **Integration**: *Published Language vs point-to-point* — np. neutralne zdarzenie `ResourceAcquired { itemId, ownerId }` ukrywające wewnętrzny model modułu!).
- **Relacje**: Upstream: `context-map` · Parowany z: `open-host-service`, `anticorruption-layer`.
- **Source**: [ch14-maintaining-model-integrity.md](../source/ch14-maintaining-model-integrity.md#published-language) (`Evans03.pdf`, p. 264–266).

---

### CHOOSING CONTEXT STRATEGY & TRANSFORMATIONS (`id: context-transformations`) — [p. 266–278]
- **Fit (Pytanie rozstrzygające)**: Czy zespół planuje świadomą zmianę granic `BOUNDED CONTEXTS` (scalenie kontekstów, wydzielenie nowego kontekstu lub stopniowe wygaszenie systemu legacy za pomocą `ACL`), oceniając kompromis między kosztem integracji a narzutem komunikacyjnym?
- **Bridge words / Signals (EN / PL)**: Unifying an Elephant parable, one large team vs multiple smaller teams trade-off, Strangler Fig via ACL, Separate Ways -> Shared Kernel -> Continuous Integration, "ewolucja i transformacje mapy kontekstów", wygaszanie legacy.
- **Alexandrian Essence**:
  - *Forces*: Ślepy mędrek dotykający trąby słonia widzi węża, a dotykający nogi — drzewo (`Unifying an Elephant`, `p. 266–268`); wymuszanie jednego modelu tam, gdzie brak sił na `CONTINUOUS INTEGRATION`, kończy się karykaturą, a z kolei pozostawienie przypadkowych granic dusi współpracę (`p. 268–272`).
  - *Therefore*: Dobieraj granice kontekstów pragmatycznie pod architekturę organizacji i wdrożenia, a istniejącą `CONTEXT MAP` przekształcaj wyłącznie kontrolowanymi ścieżkami transformacji (`p. 273–278`).
- **Twarde reguły i mechanika Evansa** (4 kanoniczne transformacje ze str. `274–278`):
  1. **Merging Contexts: `Separate Ways -> Shared Kernel` (`p. 274–275`)**: Gdy duplikacja i rozjazd danych zaczynają boleć bardziej niż koszt koordynacji — zacznij od małego zespołu zadaniowego z obu stron, wyłoń minimalny `Shared Kernel` dla 1–2 najpilniejszych pojęć, spisz testy i migruj stopniowo (nie próbuj unifikować wszystkiego w jednym skoku!).
  2. **Merging Contexts: `Shared Kernel -> Continuous Integration` (`p. 276–277`)**: Gdy `Shared Kernel` rozrasta się tak, że zespoły i tak ciągle nadepują sobie na palce — wymieszaj ludzi między zespołami, ujednolić proces CI i ujednolicony `UBIQUITOUS LANGUAGE` (wyrzucając po drodze resztki translacji).
  3. **Phasing Out a Legacy System (`p. 277–278`)**: Postaw nowy `Bounded Context` za tarczą `ANTICORRUPTION LAYER` wobec legacy -> przenoś funkcjonalności iteracjami do nowego modelu -> rozbudowuj i jednocześnie odchudzaj `ACL` z wygaszanych ścieżek -> po wyłączeniu ostatniego modułu legacy usuń martwy już `ACL`!
  4. **Evolving `Open Host Service -> Published Language` (`p. 278`)**: Gdy wokół `Open Host Service` rośnie ekosystem wielu partnerów, wykrystalizuj standard branżowy lub jawny `Published Language`.
- **Not this if (Anty-sygnały)**:
  - Nie narysowałeś jeszcze rzetelnej mapy stanu obecnego (`context-map`) → zakaz rozpoczynania jakichkolwiek transformacji w ciemno!
- **Pitfalls (Pułapki)**: Pozostawienie kodu starego `ACL` na lata po wyłączeniu systemu legacy (`p. 278`); próba połączenia dwóch 20-osobowych zespołów w jeden `Bounded Context` bez podziału odpowiedzialności.
- **Domain Drivers Bridge**: Spina ewolucję architektury modularnej w czasie (od wczesnej weryfikacji bottom-up po docelową Mapę Autonomicznych Modeli w Module 06).
- **Relacje**: Upstream: `context-map`, wszystkie wzorce Ch 14 · Współpracuje z: `segregated-core`, `evolving-order`.
- **Source**: [ch14-maintaining-model-integrity.md](../source/ch14-maintaining-model-integrity.md#transformations) (`Evans03.pdf`, p. 266–278).
