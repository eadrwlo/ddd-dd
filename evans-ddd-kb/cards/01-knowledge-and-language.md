# Część I: Zaprzęganie Modelu Domenowego do Pracy (`01-knowledge-and-language`)

Karty operacyjne dla Części I *Putting the Domain Model to Work* (`Rozdziały 1–3`, `p. 12–48`). Definiują fundament procesowo-językowy, bez którego taktyczne wzorce z Części II degenerują się do technicznych wydmuszek.

---

## Szybka Matryca Diagnostyczna (Część I)

| Symptom w projekcie / rozmowie / kodzie | Wzorzec / Heurystyka (`id`) | Strony |
|---|---|---|
| Analitycy zbierają wymagania na papierze, programiści kodują tabele/CRUD bez zrozumienia reguł, brak przełomu w domenie | `KNOWLEDGE CRUNCHING` (`knowledge-crunching`) | p. 15–23 |
| Eksperci mówią jednym żargonem, programiści drugim (klasy/tabele), ciągłe tłumaczenie w głowie gubi niuanse | `UBIQUITOUS LANGUAGE` (`ubiquitous-language`) | p. 25–31 |
| Zespół utrzymuje gigantyczne diagramy UML rozjechane z kodem albo traktuje diagram klas jako cały model | `DOCUMENTS AND DIAGRAMS` (`documents-and-diagrams`) | p. 31–36 |
| Osobny „model analityczny” dla biznesu i osobny „model projektowy” w kodzie; proceduralne skrypty obok pustych klas | `MODEL-DRIVEN DESIGN` (`model-driven-design`) | p. 38–46 |
| Architekt rysuje modele i przekazuje je „koderom” bez pisania kodu; refaktoryzacje programistów psują model | `HANDS-ON MODELERS` (`hands-on-modelers`) | p. 47–48 |

---

### KNOWLEDGE CRUNCHING (`id: knowledge-crunching`) — [p. 15–23]
- **Fit (Pytanie rozstrzygające)**: Czy zespół wspólnie z ekspertami domenowymi aktywnie destyluje strumień surowych informacji w testowane w kodzie abstrakcje, zamiast spisywać płaskie listy funkcji?
- **Bridge words / Signals (EN / PL)**: waterfall spec handoff, domain ignorance, nouns-and-verbs shallow model, exploratory prototype, hidden concept, probe simulation, "zbieranie wymagań", "analityk przekazał specyfikację", powierzchowny model fizyczny, brak kontaktu z ekspertem.
- **Alexandrian Essence**:
  - *Forces*: Strumień faktów i reguł od ekspertów jest przytłaczający i chaotyczny; wczesne modele oparte na prostym „wyciąganiu rzeczowników” są zawsze naiwne i płytkie.
  - *Therefore*: Prowadź iteracyjny proces *mielenia wiedzy* (*knowledge crunching*), w którym programiści i eksperci wspólnie testują hipotezy modelarskie na konkretnych scenariuszach i działających prototypach, odrzucając nieistotne szczegóły, aż wyłonią się głębokie zasady biznesu.
- **Twarde reguły i mechanika Evansa**:
  1. Wczesne prototypy służą do falsyfikacji założeń modelu, nie tylko do prezentacji UI (w przykładzie PCB z `p. 16–22` odrzucenie geometrii fizycznych ścieżek na rzecz abstrakcji `Net` — wiązki przewodzącej — oraz symulacji sond `Probe Simulation` ścięło złożoność o rząd wielkości).
  2. Ukryte pojęcia często drzemią w jednozdaniowych uwagach ekspertów: dopisanie `OverbookingPolicy` (`p. 21–22`) zamienia ukryty w warunku `1.1 * capacity` trik techniczny w jawną regułę biznesową widoczną dla interesariuszy.
  3. Produktem ubocznym *Knowledge Crunching* jest kapitał wiedzy w głowach zespołu — bez ciągłego uczenia się zespół staje się wąskim gardłem przy każdej zmianie.
- **Not this if (Anty-sygnały)**:
  - Problem jest czysto ewidencyjny (formularze bez ukrytych reguł i polityk) → nie szukaj na siłę głębokiego modelu, użyj prostego podejścia (`smart-ui` / CRUD).
  - Masz już wykrystalizowane słownictwo ekspertów, ale kod go nie odzwierciedla → zastosuj `ubiquitous-language` i `model-driven-design`.
- **Pitfalls (Pułapki)**: Jednokierunkowe „przesłuchiwanie” ekspertów przez analityka bez konfrontacji modelu z kodem; zatrzymanie się na pierwszym działającym, płytkim modelu fizycznym (np. `Ship` i `Container` zamiast `Vessel Voyage` i `Bill of Lading`, `p. 23, 134`).
- **Domain Drivers Bridge**: Odpowiada pracy z bankiem dowodów (`corpus.md`), sesjom Event Stormingu i odkrywaniu *Deep Models* (Moduł 03), gdzie pozorne detale operacyjne ustępują miejsca głębszym niezmiennikom i politykom.
- **Relacje**: Prowadzi bezpośrednio do `ubiquitous-language`, `model-driven-design`, `listen-to-language` oraz `breakthrough`.
- **Source**: [ch01-crunching-knowledge.md](../source/ch01-crunching-knowledge.md#1-crunching-knowledge) (`Evans03.pdf`, p. 15–23).

---

### UBIQUITOUS LANGUAGE (`id: ubiquitous-language`) — [p. 25–31]
- **Fit (Pytanie rozstrzygające)**: Czy dokładnie te same pojęcia i zwroty służą do rozmowy z ekspertem biznesowym, opisu scenariuszy, nazwania klas/metod i pisania testów w danym kontekście?
- **Bridge words / Signals (EN / PL)**: fractured language, translation overhead, developer jargon vs business jargon, modeling out loud, rename refactoring, "tłumaczenie z biznesowego na techniczny", "u nas w bazie to się nazywa inaczej", rozjazd nazw w kodzie i u biznesu.
- **Alexandrian Essence**:
  - *Forces*: Eksperci używają żargonu branżowego, a programiści języka technicznego (tabel, wzorców, kolejek); ciągłe tłumaczenie między dialektami stępia komunikację, ukrywa sprzeczności i sprawia, że najtrafniejsze odkrycia z rozmów nigdy nie trafiają do kodu (`p. 25`).
  - *Therefore*: Uczyń model domenowy kręgosłupem wspólnego języka i zobowiąż cały zespół do bezwzględnego używania go w mowie, diagramach, pismach i kodzie; każda zmiana w języku jest zmianą modelu wymagającą natychmiastowej refaktoryzacji nazw w kodzie (`p. 26`).
- **Twarde reguły i mechanika Evansa**:
  1. **Modeling Out Loud (`p. 29–30`)**: Testuj model na głos — opowiadaj scenariusze biznesowe wyłącznie za pomocą nazw i dozwolonych interakcji obiektów modelu. Jeśli zdanie brzmi sztucznie („przekaż ciąg powiązań węzłów do serwisu zapisu” zamiast „`RoutingService` znajduje `Itinerary` spełniające `RouteSpecification`”, `p. 27–28`), model jest wadliwy.
  2. Eksperci domenowi muszą kwestionować terminy sztuczne lub za płytkie biznesowo, a programiści muszą wyłapywać wieloznaczności i niespójności logiczne.
  3. **Jeden język obowiązuje wewnątrz jednego `BOUNDED CONTEXT`** (`p. 30, 238`): nie wymuszaj jednego słownika na całe przedsiębiorstwo, gdy dwa działy naturalnie używają innych modeli.
- **Not this if (Anty-sygnały)**:
  - Dwa zespoły w różnych domenach używają tego samego słowa (np. `Charge` lub `Account`) w sprzecznych znaczeniach → nie sklejaj ich na siłę w jeden słownik; rozdziel `bounded-context` i zmapuj translację w `context-map`.
  - Termin dotyczy czysto niskopoziomowego mechanizmu obliczeniowego niewidocznego dla biznesu → zamknij go w `cohesive-mechanisms` za `intention-revealing-interfaces`.
- **Pitfalls (Pułapki)**: Tworzenie martwego „słowniczka na Wiki”, którego nikt nie używa w mowie ani w nazwach metod; traktowanie rzeczowników jako jedynych elementów języka z pominięciem czasowników, reguł i polityk.
- **Domain Drivers Bridge**: Podstawa higieny językowej w Event Stormingu oraz wykrywania ukrytych granic modeli poprzez kolizje terminologiczne (*False Cognates* / homonimy domenowe w Module 05 i 06).
- **Relacje**: Upstream: `knowledge-crunching` · Leads to: `model-driven-design`, `intention-revealing-interfaces`, `listen-to-language`, `bounded-context`.
- **Source**: [ch02-communication-and-language.md](../source/ch02-communication-and-language.md#ubiquitous-language) (`Evans03.pdf`, p. 25–31).

---

### DOCUMENTS AND DIAGRAMS (`id: documents-and-diagrams`) — [p. 31–36]
- **Fit (Pytanie rozstrzygające)**: Czy diagramy i dokumenty pełnią rolę zwięzłych map nawigacyjnych objaśniających zamysł modelu, zamiast próbować zastąpić kod w roli pełnej specyfikacji?
- **Bridge words / Signals (EN / PL)**: bloated UML, stale architecture docs, CASE code generation, explanatory model, agile minimal documentation, "wszystko jest na wielkim diagramie UML", nieaktualna dokumentacja projektowa, generowanie kodu z diagramów.
- **Alexandrian Essence**:
  - *Forces*: Diagramy UML przeładowane każdym atrybutem i metodą zaciemniają pojęcia zamiast je wyjaśniać, a dokumenty dublujące to, co kod już wyraża, błyskawicznie dezaktualizują się i wprowadzają w błąd (`p. 31–33`).
  - *Therefore*: Utrzymuj kod jako jedyne źródło prawdy o szczegółach implementacji; używaj małych, odręcznych lub uproszczonych diagramów wyłącznie do komunikacji kluczowych osi modelu (*Explanatory Models*), a dokumenty pisane ogranicz do wyjaśniania **intencji, filozofii i wielkoskalowych założeń**, których sam kod nie pokazuje od razu (`p. 32–35`).
- **Twarde reguły i mechanika Evansa**:
  1. Diagram nie musi być izomorficznym UML-em: *Explanatory Model* (`p. 34–35`) może używać swobodnej notacji wizualnej, byle precyzyjnie tłumaczył pojęcie domenowe (ale nie wolno kłamać co do tego, jak działa właściwy kod!).
  2. Dokument projektowy jest żywy tylko wtedy, gdy jest krótki, pisany w `UBIQUITOUS LANGUAGE` i aktywnie uczestniczy w codziennych rozmowach zespołu (por. `domain-vision-statement` i `highlighted-core`).
  3. Jeśli kod wymaga obszernego zewnętrznego komentarza, by zrozumieć co robi, najpierw zrefaktoryzuj sam kod do `intention-revealing-interfaces`.
- **Not this if (Anty-sygnały)**:
  - Potrzebujesz 1-stronicowego dokumentu uzasadniającego wartość biznesową rdzenia dla zarządu/zespołów → użyj `domain-vision-statement`.
  - Chcesz wskazać 5 najważniejszych klas `Core Domain` w morzu plików → użyj *Distillation Document* z wzorca `highlighted-core`.
- **Pitfalls (Pułapki)**: Narzędzia CASE / MDA generujące szkielety klas z diagramów (usztywniają model i odcinają pętlę refaktoryzacji); całkowity brak jakichkolwiek szkiców wysokopoziomowych utrudniający wejście nowym osobom.
- **Domain Drivers Bridge**: W kursie tę rolę pełnią lekkie artefakty: mapa kontekstów, tablica Event Stormingu (`*.es.md`) i zwięzłe briefy domenowe zamiast stustronicowych specyfikacji analitycznych.
- **Relacje**: Upstream: `ubiquitous-language` · Leads to: `highlighted-core`, `context-map`.
- **Source**: [ch02-communication-and-language.md](../source/ch02-communication-and-language.md#documents-and-diagrams) (`Evans03.pdf`, p. 31–36).

---

### MODEL-DRIVEN DESIGN (`id: model-driven-design`) — [p. 38–46]
- **Fit (Pytanie rozstrzygające)**: Czy istnieje dokładnie jeden model pełniący jednocześnie rolę modelu analitycznego domeny i projektu obiektowego w kodzie, bez warstwy skomplikowanego mapowania pojęć między analizą a implementacją?
- **Bridge words / Signals (EN / PL)**: analysis model vs design model divide, procedural transaction scripts over domain concepts, leaky abstraction to users, letting the bones show, "model analityczny sobie, a kod sobie", logika rozsmarowana w funkcjach proceduralnych.
- **Alexandrian Essence**:
  - *Forces*: Rozdzielenie „modelu analitycznego” (tworzonego pod zrozumienie biznesu bez troski o kod) od „modelu projektowego” (tworzonego pod wykonanie techniczne) otwiera śmiertelną przepaść (*deadly divide*): odkrycia z kodowania nie wracają do analizy, a mapowanie obu światów rozpada się przy pierwszej zmianie (`p. 38–39`).
  - *Therefore*: Zaprojektuj wyodrębnioną część systemu tak, by odzwierciedlała model domenowy w sposób dosłowny; odrzuć podział na model analityczny i projektowy — wymuś jeden model, który dobrze służy obu celom, i powiąż z nim implementację bezkompromisowo (`p. 39`).
- **Twarde reguły i mechanika Evansa**:
  1. Jeśli piękny koncepcyjnie model nie daje się czysto zakodować, jest **błędnym modelem** — należy zmienić sam model i `UBIQUITOUS LANGUAGE`, a nie łatać go ukrytym kodem proceduralnym (`p. 39–40`).
  2. Wybierz paradygmat wspierający abstrakcje modelu (najczęściej OO lub FP — zob. `modeling-paradigms`; w czysto proceduralnym skrypcie z `p. 41–44` reguły sieci `Net` i szyny `Bus` gubią się w strumieniu operacji I/O).
  3. **Letting the Bones Show (`p. 45–46`)**: Nie ukrywaj prawdziwego modelu przed użytkownikiem pod fasadą pozornie „wygodnych”, niespójnych ekranów (np. w systemie zakładek IE ukrywającym pliki skrótów vs spójnym modelu pojedynczego drzewa zakładek). Prezentowanie użytkownikowi jednego spójnego modelu pozwala mu przewidywać zachowanie systemu w nowych sytuacjach.
- **Not this if (Anty-sygnały)**:
  - Projekt jest prostym formularzowym systemem danych, zespół nie zna modelowania obiektowego, a czas dostarczenia jest krótki → świadomie wybierz `smart-ui` (Evans uznaje to za wykluczającą się alternatywę na mapie ze str. 50!).
  - Integrujesz zewnętrzny system o obcym modelu → nie narzucaj mu swojego modelu, odgrodź się przez `anticorruption-layer`.
- **Pitfalls (Pułapki)**: Tworzenie klas nazwanych jak pojęcia biznesowe, które są wyłącznie workami z getterami/setterami (*Anemic Domain Model*), podczas gdy cała logika siedzi w proceduralnych managerach; przeciekanie technicznych detali bazy/frameworka do sygnatur metod domenowych.
- **Domain Drivers Bridge**: Dotyczy modułów o wysokiej złożoności zachowań i reguł (**Resource Contention** oraz złożone polityki **Core Domain**), niezależnie od tego, czy idiomem w kodzie jest obiektowy `Rich Aggregate`, czy funkcyjny `Decider (FCIS)` — w obu kod dosłownie wyraża pojęcia i reguły modelu.
- **Relacje**: Upstream: `ubiquitous-language` · Wyklucza się z: `smart-ui` · Wymaga: `layered-architecture`, `hands-on-modelers` · Leads to: `entity`, `value-object`, `service`, `aggregate`.
- **Source**: [ch03-binding-model-and-implementation.md](../source/ch03-binding-model-and-implementation.md#model-driven-design) (`Evans03.pdf`, p. 38–46).

---

### HANDS-ON MODELERS (`id: hands-on-modelers`) — [p. 47–48]
- **Fit (Pytanie rozstrzygające)**: Czy osoby kształtujące architekturę i model domenowy regularnie piszą i refaktoryzują produkcyjny kod domeny, a programiści piszący kod uczestniczą w rozmowach z ekspertami?
- **Bridge words / Signals (EN / PL)**: ivory tower architect, UML throw-over-the-wall, coders isolated from domain experts, model erosion during refactoring, "architekt narysował i poszedł", programiści odcięci od biznesu.
- **Alexandrian Essence**:
  - *Forces*: Modelarz odcięty od pisania kodu szybko traci wyczucie ograniczeń implementacyjnych i produkuje niepraktyczne abstrakcje; z kolei programiści odcięci od intencji modelu i ekspertów podczas codziennych poprawek nieświadomie niszczą integralność modelu (`p. 47`).
  - *Therefore*: Każda osoba techniczna współtworząca model musi spędzać czas na pisaniu kodu bez względu na swoją główną rolę, a każdy programista zmieniający kod musi uczyć się wyrażania modelu w kodzie i mieć kontakt z ekspertami domenowymi poprzez `UBIQUITOUS LANGUAGE` (`p. 48`).
- **Twarde reguły i mechanika Evansa**:
  1. Podział ról na „myślących architektów” i „klepiących koderów” uniemożliwia `MODEL-DRIVEN DESIGN` — subtelności wiązania modelu z kodem przenoszą się wyłącznie przez wspólne programowanie i przeglądy kodu.
  2. Architekt koordynujący wiele zespołów nadal może pełnić rolę lidera strategicznego, ale musi dotykać kodu w newralgicznych punktach `CORE DOMAIN` (por. także zasada nr 2 i 4 w `strategic-design-essentials`, `p. 345–347`).
- **Not this if (Anty-sygnały)**:
  - Ekspert domenowy (biznesowy) nie musi pisać kodu w Javie/Pythonie — zasada dotyczy każdego **technicznego** uczestnika modelowania (`Any technical person contributing to the model`, `p. 48`).
- **Pitfalls (Pułapki)**: Wydzielone „zespoły architektury korporacyjnej” narzucające sztywne frameworki bez udziału w budowie aplikacji (`p. 345–347`); traktowanie zmian w kodzie jako „czysto technicznej refaktoryzacji” bez aktualizacji modelu w rozmowie z biznesem.
- **Domain Drivers Bridge**: Wprost uzasadnia warsztatowy styl pracy architekta (ewolucja kodu `SmartSchedule` równolegle z analizą tablicy Event Stormingu i weryfikacją założeń bottom-up w Module 02).
- **Relacje**: Upstream: `model-driven-design`, `ubiquitous-language` · Leads to: `continuous-integration`, `supple-design` (`intention-revealing-interfaces`), `strategic-design-essentials`.
- **Source**: [ch03-binding-model-and-implementation.md](../source/ch03-binding-model-and-implementation.md#hands-on-modelers) (`Evans03.pdf`, p. 47–48).
