# Aksjomaty Modelu Domenowego i Kanoniczny Słownik Evansa (`00-glossary-and-axioms`)

Ten plik stanowi fundament pojęciowy dla agentów LLM pracujących z *Blue Bookiem* Erica Evansa ([00-frontmatter.md](../source/00-frontmatter.md#preface), `p. 7–14` oraz [18-conclusions-glossary-appendix.md](../source/18-conclusions-glossary-appendix.md#glossary), `p. 353–359`).

---

## 1. Czym jest Model Domenowy wg Evansa (Aksjomaty, `p. 12–14`)

1. **Model ≠ Diagram (`Model is NOT a diagram`)**: Diagram służy jedynie do komunikacji wybranego wycinka relacji. Model to **rygorystycznie wyselekcjonowany system abstrakcji**, który celowo odrzuca szum rzeczywistości i zatrzymuje wyłącznie wiedzę niezbędną do rozwiązania problemu biznesowego (analogia mapy Mercatora dla żeglarzy vs siatki projekcyjnej czy globusa — `p. 12`).
2. **Trzy filary użyteczności modelu w DDD** ([ch01-crunching-knowledge.md](../source/ch01-crunching-knowledge.md#the-utility-of-a-model-in-domain-driven-design), `p. 13–14`):
   - **Wzajemne kształtowanie modelu i jądra implementacji (*Model <-> Implementation Heart*)**: intymna więź sprawia, że model jest praktyczny w kodzie, a utrzymanie kodu równoznaczne z rozumieniem modelu.
   - **Rdzeń wspólnego języka zespołu (*Backbone of Team Language*)**: programiści i eksperci domenowi rozmawiają konstrukcjami modelu bez warstwy tłumaczeniowej (`UBIQUITOUS LANGUAGE`).
   - **Wydestylowana wiedza (*Distilled Knowledge*)**: model jest uzgodnionym sposobem strukturyzacji wiedzy biznesowej i punktem wyjścia do ciągłego uczenia się (*Continuous Learning*).
3. **Serce oprogramowania i ekonomia inwestycji w DDD (`Heart of Software`, `p. 7–11, 13–14`)**:
   - Największa złożoność większości projektów nie jest techniczna — leży w samej domenie użytkownika. Jeśli domena nie zostanie opanowana projektowo, doskonała infrastruktura techniczna nie uratuje systemu przed paraliżem zmian.
   - **Kiedy NIE stosować ciężkiego modelowania DDD** (`Domain Drivers Bridge`):
     - Proste przechowywanie i edycja danych opisowych bez współbieżnych niezmienników → **CRUD** (Evans wprost wskazuje wtedy na `SMART UI`, `p. 57`).
     - Wyłączny odczyt i prezentacja zagregowanych danych → **Transformation & Presentation** (potoki funkcji / projekcje odczytowe bez agregatów).
     - Pełna taktyka i głęboki model DDD zwracają się w klasie **Resource Contention** (współbieżna ochrona niezmienników stanu) oraz w rdzeniu decyzyjnym (**Core Domain**), natomiast część strategiczna (`Context Map`, `ACL`, `Published Language`) rządzi klasą **Integration**.

---

## 2. Anatomia Wzorca Alexandryjskiego w *Blue Booku* (`p. 358–359`)

Evans zapisuje każdy wzorzec wg gramatyki Christophera Alexandra ([18-conclusions-glossary-appendix.md](../source/18-conclusions-glossary-appendix.md#the-format-for-patterns-used-in-this-book)):
1. **Context**: jak wzorzec wynika z wcześniejszych wzorców.
2. `♦♦♦`
3. **Problem Discussion & Bold Problem Summary (`Forces`)**: sprzeczne siły projektowe, które rozsadzają naiwne rozwiązania.
4. **Resolution & Bold Solution Summary (`Therefore`)**: zasada projektowa równoważąca siły.
5. `♦♦♦` *(opcjonalna sekcja wyzwań implementacyjnych zamknięta kolejnym `♦♦♦`)*
6. **Resulting Context**: jakie nowe problemy powstają po zastosowaniu wzorca i które wzorce podrzędne je rozwiązują.

---

## 3. Kanoniczny Słownik Pojęć Evansa (`Canonical Glossary`, `p. 353–355`)

Poniższa tabela kompresuje wszystkie hasła ze słownika Evansa wraz z niuansami krytycznymi dla wnioskowania LLM:

| Termin kanoniczny (EN) | Strona | Precyzyjna definicja operacyjna i dyskryminator dla LLM (PL) |
|---|---|---|
| `AGGREGATE` | p. 353 | Klaster powiązanych obiektów traktowany jako jedna jednostka zmian danych. Referencje z zewnątrz dozwolone wyłącznie do jednego wyznaczonego członka (`Aggregate Root`); wewnątrz granicy obowiązują natychmiastowe reguły spójności (*invariants*). |
| `analysis pattern` | p. 353 | Grupa pojęć reprezentująca powtarzalną konstrukcję w modelowaniu biznesowym (w jednej lub wielu domenach, np. *Accounting* Fowlera). |
| `ASSERTION` | p. 353 | Deklaracja **co** element projektu gwarantuje (stan końcowy, niezmiennik), niezależnie od tego **jak** to robi. Najlepiej wyrażona w kodzie lub testach automatycznych. |
| `BOUNDED CONTEXT` | p. 353 | Jawnie wyznaczona granica stosowalności konkretnego modelu (kod, schemat bazy, zespół), wewnątrz której terminy mają jednoznaczne, niesprzeczne znaczenie. |
| `client` | p. 353 | Element programu wywołujący projektowany obiekt/interfejs i korzystający z jego możliwości. |
| `command` *(aka modifier)* | p. 353 | Operacja powodująca obserwowalną zmianę stanu systemu (*side effect*). Powinna być oddzielona od funkcji obliczających wynik (`CQS`). |
| `CONCEPTUAL CONTOUR` | p. 353 | Zakres klas, operacji i agregatów podyktowany naturalnymi podziałami pojęciowymi domeny — sprawia, że przyszłe zmiany wymagań trafiają w naturalne punkty giętkości kodu. |
| `context` | p. 353 | Otoczenie, w którym pojawia się słowo lub zdanie i które determinuje jego sens (zob. `BOUNDED CONTEXT`). |
| `CONTEXT MAP` | p. 353 | Reprezentacja wszystkich `BOUNDED CONTEXTS` w projekcie oraz **faktycznych** (nie życzeniowych) relacji technicznych i organizacyjnych między nimi. |
| `cohesion` | p. 353 | Logiczna zgodność i wzajemna zależność idei (*cohesion of ideas*, Locke) — w DDD spójność ocenia się pojęciowo, nie tylko metrykami wywołań. |
| `CORE DOMAIN` | p. 353 | Wyróżniająca, centralna dla celów biznesowych część modelu, która decyduje o przewadze konkurencyjnej aplikacji i uzasadnia jej budowę. |
| `declarative design` | p. 353 | Styl programowania, w którym precyzyjny opis właściwości/reguł bezpośrednio steruje działaniem oprogramowania (*executable specification*). |
| `deep model` | p. 353 | Przenikliwy wyraz głównych trosk ekspertów domenowych i ich najistotniejszej wiedzy, zrzucający powierzchowne, fizyczne i naiwne interpretacje domeny. |
| `distillation` | p. 353 | Proces oddzielania składników mieszaniny w celu wydobycia czystej esencji (`CORE DOMAIN`) w formie bardziej użytecznej i czytelnej. |
| `domain` | p. 353 | Sfera wiedzy, wpływu lub działalności biznesowej, której dotyczy oprogramowanie. |
| `domain expert` | p. 353 | Członek projektu posiadający głęboką wiedzę merytoryczną o dziedzinie biznesowej — **nie każdy użytkownik końcowy**, lecz ktoś rozumiejący reguły i zasady rządzące domeną. |
| `domain layer` | p. 353 | Warstwa projektu i implementacji skupiająca całą logikę domenową, w której żyją programistyczne odpowiedniki pojęć z modelu. |
| `design pattern` | p. 353 | Opis współpracujących obiektów i klas rozwiązujących ogólny problem projektowy w określonym kontekście (GoF, 1995); w DDD część wzorców GoF może pełnić rolę pojęć domenowych (`STRATEGY`, `COMPOSITE`). |
| `ENTITY` | p. 353 | Obiekt definiowany fundamentalnie nie przez swoje atrybuty, lecz przez nić ciągłości w czasie i tożsamość (*identity*). |
| `FACTORY` | p. 354 | Mechanizm hermetyzujący złożoną logikę tworzenia obiektów/agregatów i ukrywający przed klientem konkretne klasy wewnętrzne. |
| `function` | p. 354 | Operacja obliczająca i zwracająca wynik **bez obserwowalnych efektów ubocznych** (`SIDE-EFFECT-FREE FUNCTION`). |
| `immutable` | p. 354 | Właściwość obiektu, którego obserwowalny stan nigdy nie ulega zmianie po utworzeniu (podstawa `VALUE OBJECTS`). |
| `implicit concept` | p. 354 | Pojęcie niezbędne do zrozumienia sensu modelu lub kodu, które nigdzie nie zostało nazwane wprost (ukryte w algorytmach, flagach lub żargonie). |
| `INTENTION-REVEALING INTERFACE` | p. 354 | Projekt, w którym nazwy klas, metod i argumentów komunikują cel biznesowy i efekt dla klienta, całkowicie ukrywając mechanizm implementacji. |
| `invariant` | p. 354 | Asercja/reguła spójności, która musi być zawsze prawdziwa z wyjątkiem ściśle przejściowych momentów (wnętrze metody lub niezatwierdzona transakcja na jednym `AGGREGATE`). |
| `iteration` | p. 354 | Proces wielokrotnego ulepszania programu i modelu małymi krokami (lub pojedynczy taki krok). |
| `large-scale structure` | p. 354 | Zbiór wysokopoziomowych pojęć lub reguł porządkujących projekt całego systemu i pozwalających omawiać go w szerokich pociągnięciach pędzla. |
| `LAYERED ARCHITECTURE` | p. 354 | Sposób rozdzielenia odpowiedzialności systemu izolujący m.in. warstwę domenową (`domain layer`) od UI, aplikacji i infrastruktury. |
| `lifecycle` | p. 354 | Sekwencja stanów, przez które przechodzi obiekt od utworzenia do usunięcia/archiwizacji, wraz z więzami integralności przejść. |
| `model` | p. 354 | System abstrakcji opisujący wybrane aspekty domeny, używany do rozwiązywania problemów związanych z tą domeną. |
| `MODEL-DRIVEN DESIGN` | p. 354 | Projekt, w którym podzbiór elementów oprogramowania odpowiada bezpośrednio elementom modelu w procesie współewolucji modelu i kodu. |
| `modeling paradigm` | p. 354 | Styl wykrawania pojęć w domenie połączony z narzędziami programistycznymi tworzącymi ich analogi (np. OO, programowanie logiczne, funkcyjne, regułowe). |
| `REPOSITORY` | p. 354 | Globalnie dostępny obiekt odpowiedzialny za wyszukiwanie i odtwarzanie wcześniej zapisanych `Aggregate Roots`, dający klientowi iluzję kolekcji w pamięci. |
| `SERVICE` | p. 354 | Operacja oferowana jako samodzielny, bezstanowy interfejs w modelu, gdy zachowanie nie jest naturalną odpowiedzialnością żadnej `ENTITY` ani `VALUE OBJECT`. |
| `side effect` | p. 354 | Każda obserwowalna zmiana stanu wynikająca z wywołania operacji (nawet celowa aktualizacja pola). |
| `SIDE-EFFECT-FREE FUNCTION` | p. 354 | Zob. `function` — fundament bezpiecznego składania operacji w `SUPPLE DESIGN`. |
| `STANDALONE CLASS` | p. 354 | Klasa, którą można w pełni zrozumieć i przetestować bez odwoływania się do jakichkolwiek innych klas domenowych (poza prymitywami języka i bazowymi bibliotekami). |
| `stateless` | p. 354 | Cecha elementu (np. `SERVICE`), którego dowolnej instancji klient może użyć bez względu na jej historię. **Uwaga na niuans Evansa**: obiekt `stateless` może czytać i zmieniać stan globalny (mieć `side effects`), ale nie przechowuje prywatnego stanu wpływającego na kolejne wywołania! |
| `strategic design` | p. 354 | Decyzje modelarskie i projektowe obejmujące duże części systemu (granice kontekstów, destylacja `Core`, struktura wielkoskalowa), podejmowane na poziomie zespołu/organizacji. |
| `supple design` | p. 354–355 | Giętki projekt oddający moc głębokiego modelu w ręce programisty-klienta (czytelne, bezpieczne składanie wyrażeń) i ułatwiający autorowi dalsze przeformułowywanie kodu wraz z nowymi odkryciami. |
| `UBIQUITOUS LANGUAGE` | p. 355 | Język zbudowany wokół modelu domenowego, używany bezkompromisowo przez wszystkich członków zespołu w mowie, diagramach, testach i samym kodzie. |
| `unification` | p. 355 | Wewnętrzna spójność modelu gwarantująca, że każdy termin jest jednoznaczny i żadne reguły sobie nie przeczą (możliwa wyłącznie wewnątrz jednego `BOUNDED CONTEXT`). |
| `VALUE OBJECT` | p. 355 | Obiekt opisujący cechę, miarę lub wartość, nieposiadający żadnej tożsamości pojęciowej i traktowany jako niemutowalny. |
| `WHOLE VALUE` | p. 355 | Wzorzec Warda Cunninghama: obiekt modelujący pojedyncze, kompletne pojęcie domenowe zamiast luźnego zestawu prymitywów (np. `Money`, `Coordinate`, `PigmentColor`). |
