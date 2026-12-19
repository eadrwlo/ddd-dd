---
name: evans-blue-book
description: >-
  AI-first 3-layer knowledge bank of Eric Evans's "Domain-Driven Design: Tackling
  Complexity in the Heart of Software" (Blue Book, 2003). Provides token-compact
  signal routing (bridge words & code/domain smells in EN/PL), operational pattern
  & heuristic decision cards (Fit, Alexandrian Forces->Therefore, Not-this-if,
  Pitfalls, Domain Drivers course bridge), and lossless page-anchored original
  chapters (p. 1-359) with Mermaid diagrams. Use whenever analyzing domain models,
  refactoring toward deeper insight / supple design, designing Aggregates / Value
  Objects / Specifications, mapping Bounded Contexts / ACL, distilling Core Domain
  vs Generic Subdomains vs Cohesive Mechanisms, or citing Eric Evans.
---

# Eric Evans — *Domain-Driven Design* (`evans-ddd-kb` AI Router)

Kanoniczna ścieżka bazy wiedzy: `/home/user/Pulpit/My/DDD/.agents/skills/evans-blue-book/`

## Protokół Nawigacji Progresywnej dla Agenta LLM (Budżet Tokenów!)

1. **Krok 1 (Ten plik — Warstwa 1)**: Zeskanuj poniższe 4 tabele sygnałów (*Bridge Words & Smells*) oraz Katalog Master. Wytypuj 1–3 kandydatów `id`. **NIGDY nie wczytuj hurtowo plików `source/*.md` ani surowego `Evans03.pdf`!**
2. **Krok 2 (Warstwa 2 — `cards/00..06-*.md`)**: Wczytaj przez `read_file` odpowiedni plik tematyczny w `cards/` (lub konkretny zakres linii z [index/catalog.json](./index/catalog.json)). Rozstrzygnij dopasowanie za pomocą pola **Fit** i odrzuć fałszywe tropy przez **Not this if**. W 85% zadań Warstwa 2 wystarcza do pełnej decyzji architektonicznej.
3. **Krok 3 (Warstwa 3 — `source/ch01..ch17-*.md`, opcjonalnie)**: Sięgaj do `source/` (po linku `Source` z karty L2) **tylko wtedy**, gdy potrzebujesz dosłownego cytatu Evansa, pełnego dialogu `DEV/EXP`, listingu Javy lub dokładnej strony `[p. XX]`. Jeśli potrzebujesz wizualnego rzutu oryginalnego rysunku, sprawdź numer strony w [index/figures.json](./index/figures.json) i wyrenderuj pojedynczą stronę przez `pdftoppm`.

---

## Mapa Plików Warstwy 2 (`cards/`)

| Plik karty L2 | Zakres książki | Zawartość dla Agenta AI |
|---|---|---|
| [00-glossary-and-axioms.md](./cards/00-glossary-and-axioms.md) | `p. 7–14, 353–359` | 3 kryteria modelu, ekonomia DDD vs 4 klasy problemów, wszystkie 44 hasła `Glossary` |
| [01-knowledge-and-language.md](./cards/01-knowledge-and-language.md) | Część I (`Ch 1–3`, `p. 12–48`) | `Knowledge Crunching`, `UBIQUITOUS LANGUAGE`, `Documents & Diagrams`, `MODEL-DRIVEN DESIGN`, `HANDS-ON MODELERS` |
| [02-tactical-building-blocks.md](./cards/02-tactical-building-blocks.md) | Część II (`Ch 4–7`, `p. 49–132`) | `LAYERED ARCHITECTURE`, `SMART UI`, `Associations`, `ENTITIES`, `VALUE OBJECTS`, `SERVICES`, `MODULES`, `AGGREGATES`, `FACTORIES`, `REPOSITORIES` |
| [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | Część III (`Ch 8–13`, `p. 133–232`) | `Breakthrough`, 5 heurystyk ukrytych pojęć (`Ch 9`), `SPECIFICATION`, 6 wzorców `SUPPLE DESIGN`, formalizmy, `Analysis Patterns`, `STRATEGY`, `COMPOSITE` |
| [04-strategic-context-mapping.md](./cards/04-strategic-context-mapping.md) | Część IV (`Ch 14`, `p. 233–278`) | `BOUNDED CONTEXT`, `CONTINUOUS INTEGRATION`, `CONTEXT MAP`, 7 relacji między kontekstami (`ACL`, `Conformist`, `OHS/PL`...) + 4 transformacje |
| [05-distillation-and-large-scale.md](./cards/05-distillation-and-large-scale.md) | Część IV (`Ch 15–17`, `p. 279–348`) | `CORE DOMAIN`, `GENERIC SUBDOMAINS` vs `COHESIVE MECHANISMS`, `SEGREGATED/ABSTRACT CORE`, `RESPONSIBILITY LAYERS`, `KNOWLEDGE LEVEL`, 6 zasad strategii |
| [06-case-studies-and-refactorings.md](./cards/06-case-studies-and-refactorings.md) | Przekrojowo (`Ch 1–16`) | 6 pełnych precedensów: *PCB Probe*, *Cargo Shipping*, *Share Pie*, *Paint Mixing*, *Chemical Packer*, *Accruals & Payroll* |

---

## 1. Tabele Sygnałów Diagnostycznych (`Bridge Words & Smells` $\rightarrow$ `id`)

### A. Sygnały w kodzie i taktyce modelowania (`cards/02` & `cards/03`)
| Sygnał w kodzie / wymaganiu (EN / PL) | Pierwszy wybór (`id`) | Sprawdź też / Kontrast (`Not-this-if`) |
|---|---|---|
| Prosty formularz CRUD, krótki termin, brak współbieżnych niezmienników | `smart-ui` | Złożone reguły i rywalizacja o stan → `model-driven-design` + `aggregate` |
| SQL / HTTP / logika UI wymieszana z regułami biznesowymi; gruby kontroler | `layered-architecture` | Warstwowanie samej domeny biznesowej → `responsibility-layers` |
| Gęsta sieć dwukierunkowych relacji `@OneToMany` / `@ManyToMany` | `associations` | Dostęp w drugą stronę realizuj zapytaniem `repository` |
| Czy to `Entity` czy `Value Object`? Obsesja prymitywów, sztuczne `id` w tabelach | `value-object`, `entity` | Test *"Is Address a VO? Who's asking?"* (`p. 72`); nigdy GoF `Flyweight` (`composite`) |
| Operacja między wieloma obiektami niepasująca do żadnej encji; `*Manager` | `service` | Jeśli ma wymienne warianty reguł → `strategy-policy`; jeśli należy do wartości → `value-object` |
| Podział pakietów na `entities/`, `services/`, `controllers/` zamiast pojęć | `module` | Osobne modele/zespoły → `bounded-context`; wydzielenie rdzenia → `segregated-core` |
| Współbieżne zapisy psują wspólny niezmiennik grupy obiektów; zasięg transakcji | `aggregate` | Brak współbieżnej zmiany sprawdzanych danych → CRUD; sam odczyt → projekcja T&P |
| Skomplikowane składanie nowego agregatu lub odtwarzanie z bazy (`reconstitution`) | `factory` | Szukanie istniejącego obiektu → `repository`; prosty obiekt → konstruktor |
| Wyciek zapytań SQL do domeny; pobieranie encji wewnętrznych z pominięciem Roota | `repository` | Dozwolone **wyłącznie** dla `Aggregate Roots`! Kryteria selekcji → `specification` |
| Metoda jednocześnie liczy złożony wynik i po cichu mutuje pola obiektów | `side-effect-free-functions` | Wyciągnij obliczenia do niemutowalnego `value-object` + `closure-of-operations` |
| Nazwa metody zdradza *jak* działa (lub jest ogólnikiem `process`), trzeba czytać ciało | `intention-revealing-interfaces` | Dla komend mutujących dopisz jawne gwarancje → `assertions` |
| Klasa w module ciągnie 8 innych klas domenowych i nie daje się testować sama | `standalone-classes` | Domknij typ wyniku na typie argumentu → `closure-of-operations` |

### B. Sygnały odkrywania ukrytych pojęć i głębokich modeli (`cards/01` & `cards/03`)
| Sygnał z rozmów, Event Stormingu lub `corpus.md` (EN / PL) | Pierwszy wybór (`id`) | Sprawdź też / Kontrast (`Not-this-if`) |
|---|---|---|
| Eksperci mówią jednym językiem, programiści drugim; ciągłe tłumaczenie pojęć | `ubiquitous-language` | Testuj model na głos (*Modeling Out Loud*); kolizja między działami → `bounded-context` |
| Ekspert używa zwięzłego terminu (np. *itinerary*, *transza*), którego brak w kodzie | `listen-to-language` | Precedens: `case-cargo-shipping` (`Itinerary` z tabeli `cargo_bookings`, `p. 146`) |
| Kod w jednym miejscu puchnie od wyjątków, flag i łatania (`LoanAdjustment`, nocny batch) | `scrutinize-awkwardness` | Szukaj naturalnych osi zmian → `conceptual-contours`; skokowy wgląd → `breakthrough` |
| Dwóch ekspertów wypowiada sprzeczne twierdzenia o tym samym procesie/pojęciu | `contemplate-contradictions` | Albo wspólny *Deep Model* (`breakthrough`), albo rozdział na dwa `bounded-context`! |
| Reguła kwalifikacji (`bool`) musi działać w walidacji, zapytaniach SQL i generatorze | `specification` | Łączenie `AND/OR/NOT` i `subsumes()`; precedens: `case-chemical-warehouse-packer` |
| Problem pasuje do teorii grafów, algebry udziałów, podwójnego zapisu księgowego | `declarative-design-and-formalisms` | Wzorce biznesowe Fowlera → `analysis-patterns`; izolacja silnika → `cohesive-mechanisms` |
| Rekurencyjna struktura domenowa (trasa z podtras, mieszanka farb z mieszanek) | `composite` | Precedensy: `case-cargo-shipping` (`Ch 12`) oraz `case-paint-mixing` |

### C. Sygnały granic kontekstów i integracji zespołów (`cards/04`)
| Sygnał integracyjny / organizacyjny (EN / PL) | Pierwszy wybór (`id`) | Sprawdź też / Kontrast (`Not-this-if`) |
|---|---|---|
| To samo słowo (`Account`, `Charge`, `Order`) znaczy dwie różne rzeczy w dwóch zespołach | `bounded-context` | Najpierw zmapuj stan faktyczny → `context-map`; wewnątrz jednego zespołu → `continuous-integration` |
| Integracja ze starym/obcym systemem zatruwa nasz czysty model domenowy | `anticorruption-layer` | Struktura `Service -> Adapter + Translator -> Facade`; wygaszanie legacy → `context-transformations` |
| Brak wpływu na zespół *upstream*, ale jego model jest czysty i wystarczający | `conformist` | Jeśli model upstream jest zły i psuje nasze `Core` → `anticorruption-layer` |
| Zespół *downstream* może negocjować priorytety u wspólnego przełożonego z *upstream* | `customer-supplier` | Wymaga wspólnych testów akceptacyjnych w CI dostawcy! |
| Dwa małe, zgrane zespoły chcą współdzielić gorące jądro modelu bez translacji | `shared-kernel` | Wysokie ryzyko sprzężenia — przy braku dyscypliny wybierz `open-host-service` |
| Jeden system wystawia możliwości dla wielu konsumentów i tonie w translatorach | `open-host-service` + `published-language` | Neutralny kontrakt zdarzeń/wymiany chroniący model wewnętrzny przed zamrożeniem |
| Koszt spięcia dwóch aplikacji przewyższa znikomą wartość biznesową integracji | `separate-ways` | Radykalne cięcie złożoności integracyjnej |

### D. Sygnały destylacji Core Domain i architektury wielkoskalowej (`cards/05`)
| Sygnał strategiczny / architektoniczny (EN / PL) | Pierwszy wybór (`id`) | Sprawdź też / Kontrast (`Not-this-if`) |
|---|---|---|
| Najlepsi ludzie piszą infrastrukturę zamiast unikalnej przewagi biznesowej firmy | `core-domain` | Kompas wartości (~1 str.) → `domain-vision-statement`; szybkie oznaczenie → `highlighted-core` |
| Złożone, lecz niespecyficzne dla nas domeny poboczne (strefy czasowe, waluty, ogólne księgi) | `generic-subdomains` | Fizyczna separacja pakietów `Core` → `segregated-core` (+ `abstract-core`) |
| Skomplikowany algorytm (*"JAK policzyć"*: grafy, solvery) zalewa deklaratywne klasy `Core` | `cohesive-mechanisms` | Nie mylić z `generic-subdomains` (`p. 296`)! Wystaw za `intention-revealing-interfaces` |
| Duża domena dzieli się na naturalne piętra: zasoby (`Capability`) -> `Operations` -> `Decision Support` | `responsibility-layers` | Nie mylić z technicznym `layered-architecture`! Zakaz zależności z dołu w górę |
| Super-użytkownicy muszą w runtime definiować nowe typy encji, ról i powiązań reguł | `knowledge-level` | Jeśli reguły zmieniają programiści w kodzie → 10x prostsze `strategy-policy`! |
| Pokusa narzucenia sztywnej architektury / frameworka komponentowego na starcie projektu | `evolving-order`, `strategic-design-essentials` | Przestroga przed przedwczesnym `pluggable-component-framework` i *frameworks for dummies* |

---

## 2. Mapa Języka Wzorców *Blue Booka* (`Mermaid`)

```mermaid
flowchart LR
    subgraph P1["Part I: Model to Work"]
        KC["Knowledge Crunching"] --> UL["UBIQUITOUS LANGUAGE"]
        UL --> MDD["MODEL-DRIVEN DESIGN"]
        MDD --> HOM["HANDS-ON MODELERS"]
    end
    subgraph P2["Part II: Tactical Blocks"]
        MDD --> LA["LAYERED ARCHITECTURE"]
        MDD --> Ent["ENTITIES"] & VO["VALUE OBJECTS"] & Svc["SERVICES"] & Mod["MODULES"]
        Ent & VO --> Agg["AGGREGATES"]
        Agg --> Fac["FACTORIES"] & Repo["REPOSITORIES"]
    end
    subgraph P3["Part III: Deeper Insight & Supple Design"]
        UL & HOM --> Imp["Implicit -> Explicit (Listen, Awkwardness, Contradictions)"]
        Imp --> Brk["BREAKTHROUGH"] & Spec["SPECIFICATION"] & Pol["STRATEGY / POLICY"]
        VO & Spec --> Supple["SUPPLE DESIGN (IRI, Side-Effect-Free, Assertions, Contours, Closure)"]
    end
    subgraph P4["Part IV: Strategic Design"]
        UL --> BC["BOUNDED CONTEXT"] --> CM["CONTEXT MAP (ACL, Conformist, OHS/PL, Separate Ways)"]
        Brk & Mod --> Core["CORE DOMAIN"] --> Dist["Distillation (Generic Subdomains, Cohesive Mechanisms, Segregated Core)"]
        Mod & Supple --> LSS["Large-Scale (Evolving Order, Responsibility Layers, Knowledge Level)"]
    end
```

---

## 3. Kompletny Katalog Master (`id` $\rightarrow$ Warstwa 2 i Warstwa 3)

| ID (`slug`) | Wzorzec / Heurystyka / Case | Plik L2 (`cards/`) | Plik L3 (`source/`) i strony PDF |
|---|---|---|---|
| `knowledge-crunching` | Knowledge Crunching | [01-knowledge-and-language.md](./cards/01-knowledge-and-language.md) | [ch01](./source/ch01-crunching-knowledge.md) (`p. 15–23`) |
| `ubiquitous-language` | `UBIQUITOUS LANGUAGE` | [01-knowledge-and-language.md](./cards/01-knowledge-and-language.md) | [ch02](./source/ch02-communication-and-language.md) (`p. 25–31`) |
| `documents-and-diagrams` | Documents & Diagrams | [01-knowledge-and-language.md](./cards/01-knowledge-and-language.md) | [ch02](./source/ch02-communication-and-language.md) (`p. 31–36`) |
| `model-driven-design` | `MODEL-DRIVEN DESIGN` | [01-knowledge-and-language.md](./cards/01-knowledge-and-language.md) | [ch03](./source/ch03-binding-model-and-implementation.md) (`p. 38–46`) |
| `hands-on-modelers` | `HANDS-ON MODELERS` | [01-knowledge-and-language.md](./cards/01-knowledge-and-language.md) | [ch03](./source/ch03-binding-model-and-implementation.md) (`p. 47–48`) |
| `layered-architecture` | `LAYERED ARCHITECTURE` | [02-tactical-building-blocks.md](./cards/02-tactical-building-blocks.md) | [ch04](./source/ch04-isolating-the-domain.md) (`p. 52–56`) |
| `smart-ui` | `SMART UI ANTI-PATTERN` | [02-tactical-building-blocks.md](./cards/02-tactical-building-blocks.md) | [ch04](./source/ch04-isolating-the-domain.md) (`p. 57–59`) |
| `associations` | Taming Associations | [02-tactical-building-blocks.md](./cards/02-tactical-building-blocks.md) | [ch05](./source/ch05-model-expressed-in-software.md) (`p. 61–64`) |
| `entity` | `ENTITIES` | [02-tactical-building-blocks.md](./cards/02-tactical-building-blocks.md) | [ch05](./source/ch05-model-expressed-in-software.md) (`p. 65–69`) |
| `value-object` | `VALUE OBJECTS` | [02-tactical-building-blocks.md](./cards/02-tactical-building-blocks.md) | [ch05](./source/ch05-model-expressed-in-software.md) (`p. 70–74`) |
| `service` | `SERVICES` | [02-tactical-building-blocks.md](./cards/02-tactical-building-blocks.md) | [ch05](./source/ch05-model-expressed-in-software.md) (`p. 75–78`) |
| `module` | `MODULES (PACKAGES)` | [02-tactical-building-blocks.md](./cards/02-tactical-building-blocks.md) | [ch05](./source/ch05-model-expressed-in-software.md) (`p. 79–83`) |
| `modeling-paradigms` | Modeling Paradigms | [02-tactical-building-blocks.md](./cards/02-tactical-building-blocks.md) | [ch05](./source/ch05-model-expressed-in-software.md) (`p. 84–87`) |
| `aggregate` | `AGGREGATES` | [02-tactical-building-blocks.md](./cards/02-tactical-building-blocks.md) | [ch06](./source/ch06-lifecycle-of-domain-object.md) (`p. 89–97`) |
| `factory` | `FACTORIES` | [02-tactical-building-blocks.md](./cards/02-tactical-building-blocks.md) | [ch06](./source/ch06-lifecycle-of-domain-object.md) (`p. 98–105`) |
| `repository` | `REPOSITORIES` | [02-tactical-building-blocks.md](./cards/02-tactical-building-blocks.md) | [ch06](./source/ch06-lifecycle-of-domain-object.md) (`p. 106–114`) |
| `breakthrough` | Breakthrough Refactoring | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch08](./source/ch08-breakthrough.md) (`p. 136–144`) |
| `listen-to-language` | Listen to Language | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch09](./source/ch09-making-implicit-concepts-explicit.md) (`p. 145–148`) |
| `scrutinize-awkwardness` | Scrutinize Awkwardness | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch09](./source/ch09-making-implicit-concepts-explicit.md) (`p. 148–151`) |
| `contemplate-contradictions` | Contemplate Contradictions | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch09](./source/ch09-making-implicit-concepts-explicit.md) (`p. 152–153`) |
| `domain-literature-and-experimentation` | Read the Book & Try Again | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch09](./source/ch09-making-implicit-concepts-explicit.md) (`p. 153–154`) |
| `explicit-constraints-and-processes` | Explicit Constraints & Processes | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch09](./source/ch09-making-implicit-concepts-explicit.md) (`p. 155–157`) |
| `specification` | `SPECIFICATION` | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch09](./source/ch09-making-implicit-concepts-explicit.md) (`p. 158–169, 193–199`) |
| `intention-revealing-interfaces` | `INTENTION-REVEALING INTERFACES` | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch10](./source/ch10-supple-design.md) (`p. 172–174`) |
| `side-effect-free-functions` | `SIDE-EFFECT-FREE FUNCTIONS` | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch10](./source/ch10-supple-design.md) (`p. 175–178`) |
| `assertions` | `ASSERTIONS` | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch10](./source/ch10-supple-design.md) (`p. 179–182`) |
| `conceptual-contours` | `CONCEPTUAL CONTOURS` | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch10](./source/ch10-supple-design.md) (`p. 183–187`) |
| `standalone-classes` | `STANDALONE CLASSES` | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch10](./source/ch10-supple-design.md) (`p. 188–189`) |
| `closure-of-operations` | `CLOSURE OF OPERATIONS` | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch10](./source/ch10-supple-design.md) (`p. 190–191`) |
| `declarative-design-and-formalisms` | Declarative Design & Formalisms | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch10](./source/ch10-supple-design.md) (`p. 192–200`) |
| `analysis-patterns` | Applying Analysis Patterns | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch11](./source/ch11-applying-analysis-patterns.md) (`p. 207–217`) |
| `strategy-policy` | `STRATEGY (AKA POLICY)` | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch12](./source/ch12-relating-design-patterns.md) (`p. 219–222`) |
| `composite` | `COMPOSITE` (& Why Not Flyweight) | [03-deep-models-and-supple-design.md](./cards/03-deep-models-and-supple-design.md) | [ch12](./source/ch12-relating-design-patterns.md) (`p. 223–229`) |
| `bounded-context` | `BOUNDED CONTEXT` | [04-strategic-context-mapping.md](./cards/04-strategic-context-mapping.md) | [ch14](./source/ch14-maintaining-model-integrity.md) (`p. 238–241`) |
| `continuous-integration` | `CONTINUOUS INTEGRATION` | [04-strategic-context-mapping.md](./cards/04-strategic-context-mapping.md) | [ch14](./source/ch14-maintaining-model-integrity.md) (`p. 242–243`) |
| `context-map` | `CONTEXT MAP` | [04-strategic-context-mapping.md](./cards/04-strategic-context-mapping.md) | [ch14](./source/ch14-maintaining-model-integrity.md) (`p. 244–250`) |
| `shared-kernel` | `SHARED KERNEL` | [04-strategic-context-mapping.md](./cards/04-strategic-context-mapping.md) | [ch14](./source/ch14-maintaining-model-integrity.md) (`p. 251–252`) |
| `customer-supplier` | `CUSTOMER/SUPPLIER TEAMS` | [04-strategic-context-mapping.md](./cards/04-strategic-context-mapping.md) | [ch14](./source/ch14-maintaining-model-integrity.md) (`p. 252–254`) |
| `conformist` | `CONFORMIST` | [04-strategic-context-mapping.md](./cards/04-strategic-context-mapping.md) | [ch14](./source/ch14-maintaining-model-integrity.md) (`p. 255–256`) |
| `anticorruption-layer` | `ANTICORRUPTION LAYER` | [04-strategic-context-mapping.md](./cards/04-strategic-context-mapping.md) | [ch14](./source/ch14-maintaining-model-integrity.md) (`p. 257–261`) |
| `separate-ways` | `SEPARATE WAYS` | [04-strategic-context-mapping.md](./cards/04-strategic-context-mapping.md) | [ch14](./source/ch14-maintaining-model-integrity.md) (`p. 261–262`) |
| `open-host-service` | `OPEN HOST SERVICE` | [04-strategic-context-mapping.md](./cards/04-strategic-context-mapping.md) | [ch14](./source/ch14-maintaining-model-integrity.md) (`p. 263–264`) |
| `published-language` | `PUBLISHED LANGUAGE` | [04-strategic-context-mapping.md](./cards/04-strategic-context-mapping.md) | [ch14](./source/ch14-maintaining-model-integrity.md) (`p. 264–266`) |
| `context-transformations` | Context Strategy & Transformations | [04-strategic-context-mapping.md](./cards/04-strategic-context-mapping.md) | [ch14](./source/ch14-maintaining-model-integrity.md) (`p. 266–278`) |
| `core-domain` | `CORE DOMAIN` | [05-distillation-and-large-scale.md](./cards/05-distillation-and-large-scale.md) | [ch15](./source/ch15-distillation.md) (`p. 281–284`) |
| `generic-subdomains` | `GENERIC SUBDOMAINS` | [05-distillation-and-large-scale.md](./cards/05-distillation-and-large-scale.md) | [ch15](./source/ch15-distillation.md) (`p. 285–289`) |
| `domain-vision-statement` | `DOMAIN VISION STATEMENT` | [05-distillation-and-large-scale.md](./cards/05-distillation-and-large-scale.md) | [ch15](./source/ch15-distillation.md) (`p. 290–291`) |
| `highlighted-core` | `HIGHLIGHTED CORE` | [05-distillation-and-large-scale.md](./cards/05-distillation-and-large-scale.md) | [ch15](./source/ch15-distillation.md) (`p. 292–294`) |
| `cohesive-mechanisms` | `COHESIVE MECHANISMS` | [05-distillation-and-large-scale.md](./cards/05-distillation-and-large-scale.md) | [ch15](./source/ch15-distillation.md) (`p. 295–297`) |
| `segregated-core` | `SEGREGATED CORE` | [05-distillation-and-large-scale.md](./cards/05-distillation-and-large-scale.md) | [ch15](./source/ch15-distillation.md) (`p. 298–304`) |
| `abstract-core` | `ABSTRACT CORE` | [05-distillation-and-large-scale.md](./cards/05-distillation-and-large-scale.md) | [ch15](./source/ch15-distillation.md) (`p. 305–306`) |
| `evolving-order` | `EVOLVING ORDER` | [05-distillation-and-large-scale.md](./cards/05-distillation-and-large-scale.md) | [ch16](./source/ch16-large-scale-structure.md) (`p. 310–311`) |
| `system-metaphor` | `SYSTEM METAPHOR` | [05-distillation-and-large-scale.md](./cards/05-distillation-and-large-scale.md) | [ch16](./source/ch16-large-scale-structure.md) (`p. 312–313`) |
| `responsibility-layers` | `RESPONSIBILITY LAYERS` | [05-distillation-and-large-scale.md](./cards/05-distillation-and-large-scale.md) | [ch16](./source/ch16-large-scale-structure.md) (`p. 314–325`) |
| `knowledge-level` | `KNOWLEDGE LEVEL` | [05-distillation-and-large-scale.md](./cards/05-distillation-and-large-scale.md) | [ch16](./source/ch16-large-scale-structure.md) (`p. 326–332`) |
| `pluggable-component-framework` | `PLUGGABLE COMPONENT FRAMEWORK` | [05-distillation-and-large-scale.md](./cards/05-distillation-and-large-scale.md) | [ch16](./source/ch16-large-scale-structure.md) (`p. 333–338`) |
| `strategic-design-essentials` | Strategic Integration & 6 Essentials | [05-distillation-and-large-scale.md](./cards/05-distillation-and-large-scale.md) | [ch17](./source/ch17-bringing-strategy-together.md) (`p. 339–348`) |
| `case-pcb-probe-simulation` | Case: PCB & Probe Simulation | [06-case-studies-and-refactorings.md](./cards/06-case-studies-and-refactorings.md) | [ch01](./source/ch01-crunching-knowledge.md), [ch03](./source/ch03-binding-model-and-implementation.md) (`p. 16–22, 41–44`) |
| `case-cargo-shipping` | Case: Cargo Shipping End-to-End | [06-case-studies-and-refactorings.md](./cards/06-case-studies-and-refactorings.md) | [ch07](./source/ch07-cargo-shipping-example.md), [ch09](./source/ch09-making-implicit-concepts-explicit.md), [ch14](./source/ch14-maintaining-model-integrity.md), [ch16](./source/ch16-large-scale-structure.md) |
| `case-syndicated-loans-share-pie` | Case: Syndicated Loans & Share Pie | [06-case-studies-and-refactorings.md](./cards/06-case-studies-and-refactorings.md) | [ch08](./source/ch08-breakthrough.md), [ch10](./source/ch10-supple-design.md) (`p. 137–144, 200–206`) |
| `case-paint-mixing` | Case: Paint Mixing & PigmentColor | [06-case-studies-and-refactorings.md](./cards/06-case-studies-and-refactorings.md) | [ch10](./source/ch10-supple-design.md), [ch12](./source/ch12-relating-design-patterns.md) (`p. 173–181, 226`) |
| `case-chemical-warehouse-packer` | Case: Chemical Warehouse Packer | [06-case-studies-and-refactorings.md](./cards/06-case-studies-and-refactorings.md) | [ch09](./source/ch09-making-implicit-concepts-explicit.md) (`p. 166–169`) |
| `case-accounting-and-payroll` | Case: Accruals & HR Knowledge Level | [06-case-studies-and-refactorings.md](./cards/06-case-studies-and-refactorings.md) | [ch11](./source/ch11-applying-analysis-patterns.md), [ch16](./source/ch16-large-scale-structure.md) (`p. 208–216, 326–332`) |
