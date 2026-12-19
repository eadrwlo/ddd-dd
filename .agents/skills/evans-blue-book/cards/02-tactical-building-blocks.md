# Część II: Taktyczne Bloki Konstrukcyjne Model-Driven Design (`02-tactical-building-blocks`)

Karty operacyjne dla Części II *Building Blocks of a Model-Driven Design* (`Rozdziały 4–7`, `p. 49–132`). Opisują kanoniczny słownik konstrukcyjny izolujący model od infrastruktury i chroniący spójność cyklu życia obiektów.

---

## Szybka Matryca Wyboru Bloku Taktycznego

| Pytanie diagnostyczne o element projektu | Wybór taktyczny (`id`) | Kiedy odrzucić? |
|---|---|---|
| Czy logika biznesowa miesza się z UI, SQL lub transakcjami HTTP? | `LAYERED ARCHITECTURE` (`layered-architecture`) | Prosty CRUD krótkiego zasięgu → `smart-ui` |
| Czy budujemy prosty system formularzowy bez złożonych niezmienników? | `SMART UI ANTI-PATTERN` (`smart-ui`) | Złożone reguły i długi rozwój → `model-driven-design` |
| Czy graf obiektów tonie w dwukierunkowych relacjach `many-to-many`? | `TAMING ASSOCIATIONS` (`associations`) | Relacja wyraża kluczowy niezmiennik domenowy |
| Czy liczy się ciągłość tożsamości obiektu w czasie niezależnie od zmian pól? | `ENTITIES` (`entity`) | Liczą się wyłącznie wartości atrybutów → `value-object` |
| Czy obiekt opisuje miarę/cechę/wartość wymienialną przy równych polach? | `VALUE OBJECTS` (`value-object`) | Trzeba śledzić historię konkretnego egzemplarza → `entity` |
| Czy operacja domenowa nie należy naturalnie do żadnej jednej encji ani VO? | `SERVICES` (`service`) | Zachowanie należy do stanu jednej encji/VO |
| Czy pakietowanie kodu dzieli pojęcia technicznie zamiast domenowo? | `MODULES` (`module`) | Nadmiar mikro-pakietów tworzących cykle zależności |
| Gdzie przebiega granica atomowej transakcji i ochrony niezmienników? | `AGGREGATES` (`aggregate`) | Brak współbieżnej rywalizacji o stan → zwykły CRUD / projekcja |
| Czy tworzenie spójnego obiektu/agregatu ujawnia jego wnętrze klientowi? | `FACTORIES` (`factory`) | Prosty obiekt bez złożonego składania → zwykły konstruktor |
| Jak pobierać istniejące korzenie agregatów bez przecieku SQL do domeny? | `REPOSITORIES` (`repository`) | Obiekt jest wewnętrznym elementem cudzego agregatu! |

---

### LAYERED ARCHITECTURE (`id: layered-architecture`) — [p. 52–56]
- **Fit (Pytanie rozstrzygające)**: Czy kod wyrażający pojęcia i reguły biznesowe jest całkowicie odizolowany od prezentacji (UI), orkiestracji przypadków użycia i infrastruktury technicznej?
- **Bridge words / Signals (EN / PL)**: SQL in controllers, business rules in UI widgets/triggers, fat application service, domain isolation, hexagonal/ports-and-adapters precursor, "logika w kontrolerze/widoku", triggery bazodanowe, brak możliwości testowania domeny bez bazy.
- **Alexandrian Essence**:
  - *Forces*: Wpisywanie logiki biznesowej w kontrolki UI lub zapytania SQL daje szybki efekt doraźny, ale rozprasza reguły domenowe po całym systemie — kosmetyczna zmiana ekranu psuje logikę biznesową, a testowanie i rozwój modelu stają się niemożliwe (`p. 52`).
  - *Therefore*: Podziel złożony program na warstwy zależne wyłącznie w dół i skoncentruj cały kod modelu domenowego w jednej wyizolowanej warstwie `Domain Layer`, uwalniając obiekty domenowe od wyświetlania się, zapisywania i zarządzania zadaniami aplikacji (`p. 53–54`).
- **Twarde reguły i mechanika Evansa**:
  1. **Cztery kanoniczne warstwy (`p. 53`)**:
     - `User Interface (Presentation)`: pokazuje informacje i interpretuje komendy użytkownika.
     - `Application Layer`: **cienka warstwa!** Koordynuje zadania aplikacji, zarządza transakcjami i bezpieczeństwem, deleguje pracę do obiektów domenowych. **Nie zawiera reguł biznesowych ani stanu biznesowego** (może trzymać jedynie stan postępu zadania użytkownika).
     - `Domain Layer (Model Layer)`: serce oprogramowania — stan i reguły biznesowe wyrażające model.
     - `Infrastructure Layer`: trwałość danych, wysyłka wiadomości, adaptery techniczne i obsługa rysowania UI.
  2. Powiadamianie warstw wyższych z niższych (np. odświeżenie UI lub wysyłka zdarzenia) realizuj przez luźne wiązanie (wzorzec *Observer* / *MVC*, rejestrowany z góry na dół — `p. 55`).
- **Not this if (Anty-sygnały)**:
  - Prosty projekt ewidencyjny z krótkim terminem i zespołem bez doświadczenia w OO → `smart-ui`.
  - Chcesz podzielić samą warstwę domenową na wielkoskalowe poziomy odpowiedzialności biznesowej → użyj `responsibility-layers` (nie mylić z warstwami technicznymi!).
- **Pitfalls (Pułapki)**: *Fat Application Layer* + *Anemic Domain Layer* (cała logika decyzyjna w serwisach aplikacyjnych operujących na encjach-strukturach danych); wpuszczanie adnotacji i ograniczeń ciężkiego frameworka technicznego bezpośrednio w logikę domeny (`p. 55–56`).
- **Domain Drivers Bridge**: Izolacja warstwy domenowej dotyczy szczególnie klasy **Resource Contention** (w tym architektury *Functional Core / Imperative Shell*, gdzie `Application Layer` pełni rolę *Imperative Shell* ładującej stan i publikującej zdarzenia, a `Domain Layer` czystego jądra decyzyjnego).
- **Relacje**: Upstream: `model-driven-design` · Wyklucza się z: `smart-ui` · Leads to: `entity`, `value-object`, `service`, `repository`.
- **Source**: [ch04-isolating-the-domain.md](../source/ch04-isolating-the-domain.md#layered-architecture) (`Evans03.pdf`, p. 52–56).

---

### SMART UI ANTI-PATTERN (`id: smart-ui`) — [p. 57–59]
- **Fit (Pytanie rozstrzygające)**: Czy projekt ma na tyle prostą logikę formularzowo-bazodanową (lub niedoświadczony modelarsko zespół i krótki horyzont), że pełna izolacja modelu i bogate obiekty byłyby szkodliwym przeinżynierowaniem?
- **Bridge words / Signals (EN / PL)**: 4GL, RAD, form-to-database, active record CRUD, low domain complexity, overengineering warning, "prosty formularz CRUD", "szybka aplikacja administracyjna", brak złożonych reguł biznesowych.
- **Alexandrian Essence**:
  - *Forces*: Zmuszanie niedoświadczonego zespołu w prostym projekcie o krótkim terminie do nauki `MODEL-DRIVEN DESIGN` i wielowarstwowej infrastruktury kończy się przekroczeniem budżetu i anulowaniem projektu, zanim powstanie prosta funkcjonalność (`p. 57`).
  - *Therefore*: Gdy okoliczności tego wymagają, świadomie umieść całą logikę w małych, osobnych ekranach UI operujących bezpośrednio na wspólnej relacyjnej bazie danych i użyj najbardziej zautomatyzowanych narzędzi RAD/UI (`p. 57`).
- **Twarde reguły i mechanika Evansa**:
  1. `SMART UI` jest **anty-wzorcem wyłącznie wtedy**, gdy próbujesz budować na nim złożony system biznesowy wymagający bogatego zachowania i wieloletniej ewolucji — wtedy prowadzi do duplikacji reguł, zerowego reużycia i skostnienia systemu (`p. 58`).
  2. Nie można bezpiecznie zmigrować z `SMART UI` do `MODEL-DRIVEN DESIGN` małymi krokami — decyzja jest rozłączna dla danego podsystemu (`BOUNDED CONTEXT`), dlatego dla prostych poddomen peryferyjnych warto celowo zostawić `SMART UI`!
- **Not this if (Anty-sygnały)**:
  - Współbieżne komendy rywalizują o stan i muszą chronić niezmienniki biznesowe → bezwzględnie `model-driven-design` + `aggregate`.
  - Na jednym ekranie są zarówno pola czysto opisowe, jak i pola sterujące stanem procesu → rozbij je (wzorzec *Disguised CRUD* z kursu Domain Drivers!).
- **Pitfalls (Pułapki)**: Budowanie pełnej architektury heksagonalnej z agregatami i repozytoriami dla zwykłego notatnika danych opisowych; odwrotna pułapka — łatanie reguł kredytowych/rezerwacyjnych w handlerach formularzy UI.
- **Domain Drivers Bridge**: Bezpośredni odpowiednik klasy problemu **CRUD ("Notatnik")** w klasyfikacji problemów modelarskich (`Controller -> Database`, bez warstwy domeny i agregatów).
- **Relacje**: Wyklucza się z: `model-driven-design`, `layered-architecture` · Bezpiecznie izolowany w osobnym `bounded-context`.
- **Source**: [ch04-isolating-the-domain.md](../source/ch04-isolating-the-domain.md#smart-ui-anti-pattern) (`Evans03.pdf`, p. 57–59).

---

### TAMING ASSOCIATIONS (`id: associations`) — [p. 61–64]
- **Fit (Pytanie rozstrzygające)**: Czy każda dwukierunkowa lub wielokrotna asocjacja w modelu została przetestowana pod kątem narzucenia jednego kierunku nawigacji, dodania kwalifikatora lub całkowitego usunięcia?
- **Bridge words / Signals (EN / PL)**: bidirectional association spaghetti, many-to-many explosion, ORM lazy-loading graph, qualified association, traversal direction, "dwukierunkowe relacje wszędzie", `Customer.getOrders()` z tysiącami rekordów.
- **Alexandrian Essence**:
  - *Forces*: W świecie rzeczywistym relacje `many-to-many` i odwołania w obie strony są naturalne, ale w kodzie każda dwukierunkowa asocjacja podwaja sprzężenie, komplikuje utrzymanie spójności obu końców i zaciemnia istotę modelu (`p. 61`).
  - *Therefore*: Ograniczaj asocjacje na trzy sposoby: (1) narzuć kierunek przejścia (*traversal direction*), (2) dodaj kwalifikator (*qualifier*, np. przedział daty/okres redukujący `1..*` do `1`), (3) bezwzględnie usuń relacje niekluczowe dla bieżącego zadania modelu (`p. 61–64`).
- **Twarde reguły i mechanika Evansa**:
  1. Przykład Prezydenta USA (`p. 61–62`): Kraj miał dziesiątki prezydentów, ale pytanie „kto był prezydentem USA w 1863 roku?” po dodaniu kwalifikatora `Period` redukuje kolekcję wielokrotną do pojedynczego obiektu `President`, a nawigacja z `President` z powrotem do `Country` jest zbędna, jeśli model dotyczy jednego kraju.
  2. Jeśli rzadkie wyszukanie w drugim kierunku jest potrzebne (np. znalezienie ładunków danego klienta w `Cargo Shipping`, `p. 118–119`), użyj zapytania w `REPOSITORY`, zamiast trzymać kolekcję `List<Cargo>` wewnątrz `Customer`!
- **Not this if (Anty-sygnały)**:
  - Nawigacja z korzenia do elementów wewnętrznych w celu sprawdzenia niezmiennika w transakcji jest kluczowa → zachowaj jednokierunkową referencję wewnątrz `aggregate`.
- **Pitfalls (Pułapki)**: Automatyczne generowanie dwukierunkowych relacji `@OneToMany` / `@ManyToOne` w ORM „na zapas”; trzymanie nieograniczonych kolekcji historycznych bezpośrednio w encji głównej.
- **Domain Drivers Bridge**: Minimalizacja asocjacji obniża *Connascence* między obiektami i przygotowuje grunt pod wyznaczenie ostrych granic `AGGREGATES` (referencje między agregatami wyłącznie przez ID lub zapytanie repozytorium).
- **Relacje**: Upstream: `model-driven-design` · Leads to: `entity`, `value-object`, `aggregate`, `repository`.
- **Source**: [ch05-model-expressed-in-software.md](../source/ch05-model-expressed-in-software.md#associations) (`Evans03.pdf`, p. 61–64).

---

### ENTITIES (AKA REFERENCE OBJECTS) (`id: entity`) — [p. 65–69]
- **Fit (Pytanie rozstrzygające)**: Czy dwa obiekty o identycznych wartościach wszystkich atrybutów nadal muszą być rozróżniane w systemie, ponieważ liczy się ciągłość historii i cyklu życia konkretnego egzemplarza?
- **Bridge words / Signals (EN / PL)**: thread of continuity, lifecycle tracking, mistaken identity, equality by ID, bloated entity attributes, "śledzenie tożsamości w czasie", zmiana stanu z zachowaniem ID, rozróżnianie bliźniaczych rekordów.
- **Alexandrian Essence**:
  - *Forces*: Część obiektów reprezentuje byt trwający w czasie przez różne stany, systemy i reprezentacje, gdzie wszystkie atrybuty mogą się zmienić, a pomylenie tożsamości prowadzi do uszkodzenia danych biznesowych (`p. 65–66`).
  - *Therefore*: Gdy obiekt jest definiowany przez swoją tożsamość, uczyń ją fundamentem klasy; zdefiniuj niezawodną operację porównania i unikalny identyfikator odpowiadający pojęciu tożsamości w domenie, a samą klasę maksymalnie odchudź z pobocznych atrybutów i zachowań (`p. 67`).
- **Twarde reguły i mechanika Evansa**:
  1. Odchudzaj `ENTITY` do esencji jej tożsamości i koordynacji cyklu życia — grupy powiązanych pól (np. dane kontaktowe, kwoty, harmonogramy) wydzielaj do `VALUE OBJECTS`, a role poboczne do innych obiektów (`p. 67–68`).
  2. **Cztery sposoby nadawania tożsamości (`p. 68–69`)**: (a) użytkownik podaje naturalny klucz (trudne do utrzymania unikalności), (b) aplikacja generuje ID algorytmicznie (np. UUID/sekwencja lokalna), (c) generator bazy danych (wygodne, ale wymaga kontaktu z bazą przed użyciem ID), (d) inny `BOUNDED CONTEXT` dostarcza kanoniczny identyfikator (np. symbol giełdowy, numer VIN, kod UN/LOCODE portu).
- **Not this if (Anty-sygnały)**:
  - Interesuje Cię wyłącznie to, *jaka* to wartość (kwota, adres na paczce, kolor, trasa), a nie *który to egzemplarz* → `value-object`.
  - Tworzysz sztuczny obiekt tylko po to, by powiesić na nim bezstanową operację między kilkoma klasami → `service`.
- **Pitfalls (Pułapki)**: Nadawanie tabeli z kluczem głównym `id` każdemu pojęciu w domenie z przyzwyczajenia do RDBMS (*ID-itis*); przeładowanie encji `Customer` lub `User` setką metod z dziesięciu różnych procesów biznesowych.
- **Domain Drivers Bridge**: Encje stanowią rdzeń tożsamości wewnątrz granic `AGGREGATES` (zarówno jako `Aggregate Root` z globalnym ID, jak i wewnętrzna encja z lokalnym ID).
- **Relacje**: Upstream: `model-driven-design`, `associations` · Współpracuje z: `value-object` · Leads to: `aggregate`, `repository`, `factory`.
- **Source**: [ch05-model-expressed-in-software.md](../source/ch05-model-expressed-in-software.md#entities-aka-reference-objects) (`Evans03.pdf`, p. 65–69).

---

### VALUE OBJECTS (`id: value-object`) — [p. 70–74]
- **Fit (Pytanie rozstrzygające)**: Czy element modelu opisuje cechę, ilość lub złożoną wartość, w której dwie instancje o takich samych atrybutach są całkowicie wymienialne i nie mają własnej historii?
- **Bridge words / Signals (EN / PL)**: primitive obsession, Whole Value, immutability, structural equality, copy vs share, rich value behavior, "obsesja prymitywów", niemutowalne wartości, bogate operacje na wartościach (`Money`, `Itinerary`, `RouteSpecification`).
- **Alexandrian Essence**:
  - *Forces*: Przypisywanie sztucznej tożsamości i śledzenia cyklu życia każdemu obiektowi pogarsza wydajność, wymusza zbędną pracę analityczną i zamazuje model, czyniąc wszystkie klasy jednakowymi (`p. 70`).
  - *Therefore*: Gdy zależysz wyłącznie na atrybutach opisujących cechę lub miarę, sklasyfikuj element jako niemutowalny `VALUE OBJECT`, pozbaw go jakiejkolwiek tożsamości i wyposaż w bogate funkcje operujące na tych atrybutach (`p. 71`).
- **Twarde reguły i mechanika Evansa**:
  1. **Test kontekstowy (*"Is Address a VALUE OBJECT? Who's asking?"*, `p. 72`)**: Ten sam koncept świata rzeczywistego zmienia klasę w zależności od kontekstu! W sprzedaży wysyłkowej `Address` na paczce to `VALUE OBJECT`; na poczcie organizującej rejony doręczeń `Address` w hierarchii kodów to `ENTITY`; w zakładzie energetycznym licznik przypisany jest do lokalu (`Address` lub `Dwelling` jako `ENTITY` z atrybutem `Address` jako `VO`). Banknot 20 USD w sklepie to `VO`, ale w banku centralnym śledzącym numery seryjne — `ENTITY`.
  2. **Niemutowalność jako reguła domyślna (`p. 71, 73`)**: Dzięki niemutowalności `VALUE OBJECTS` można bezpiecznie przekazywać przez parametry, współdzielić referencje (np. oszczędzając pamięć) lub kopiować bez ryzyka ukrytych efektów ubocznych (*aliasing bugs*). Wyjątek mutowalności dopuszczalny wyłącznie w ekstremalnych wąskich gardłach GC, gdy obiekt jest ściśle prywatny i niewspółdzielony (`p. 73`).
  3. **Zakaz dwukierunkowych relacji z `VALUE OBJECT` do `ENTITY` (`p. 74`)**: `VO` może wskazywać na `ENTITY` (np. `Leg` wskazuje `Location` portu), ale bez tożsamości `ENTITY` nigdy nie może sensownie wymagać zwrotnego wskaźnika „do tego konkretnego egzemplarza `VO`”.
- **Not this if (Anty-sygnały)**:
  - Obiekt musi zmieniać atrybuty przy zachowaniu ciągłości identyfikacji między procesami → `entity`.
  - Kusi Cię wzorzec GoF `Flyweight` dla obiektów domenowych ze współdzielonym stanem → w domenie użyj niemutowalnego `value-object` (dla pojęć bez tożsamości) lub `entity` (dla pojęć z tożsamością, zob. `composite`, `p. 229`).
- **Pitfalls (Pułapki)**: Traktowanie `VO` jako „głupich rekordów DTO” bez metod domenowych (podczas gdy to właśnie w `VO` najlepiej żyją `side-effect-free-functions` i `closure-of-operations`!); tworzenie osobnych tabel ze sztucznym kluczem obcym w RDBMS zamiast osadzania pól `VO` w tabeli encji (`p. 74`).
- **Domain Drivers Bridge**: Główny nośnik czystej logiki obliczeniowej (*Deep Models*, algebra udziałów `SharePie`, przedziały czasowe w `SmartSchedule`, reguły walidacji) pozwalający utrzymać `standalone-classes`.
- **Relacje**: Upstream: `model-driven-design`, `entity` · Fundament dla: `specification`, `side-effect-free-functions`, `standalone-classes`, `closure-of-operations`.
- **Source**: [ch05-model-expressed-in-software.md](../source/ch05-model-expressed-in-software.md#value-objects) (`Evans03.pdf`, p. 70–74).

---

### SERVICES (`id: service`) — [p. 75–78]
- **Fit (Pytanie rozstrzygające)**: Czy istotna operacja lub transformacja w języku domeny angażuje kilka obiektów i zniekształciłaby odpowiedzialność którejkolwiek pojedynczej `ENTITY` lub `VALUE OBJECT`, gdyby wepchnąć ją na siłę jako jej metodę?
- **Bridge words / Signals (EN / PL)**: stateless domain operation, forced object responsibility, Domain Service vs Application Service, manager/helper anti-pattern, "serwis domenowy vs aplikacyjny", operacja między wieloma agregatami/obiektami.
- **Alexandrian Essence**:
  - *Forces*: Niektóre ważne procesy i reguły w domenie są z natury czasownikami/czynnościami nieprzypisanymi do jednego właściciela; wpychanie ich na siłę do encji wypacza jej definicję, a rezygnacja z nich wypycha reguły biznesowe do warstwy aplikacji (`p. 75`).
  - *Therefore*: Zadeklaruj operację jako samodzielny, bezstanowy interfejs `SERVICE` nazwany w `UBIQUITOUS LANGUAGE`, którego parametry i wyniki są obiektami modelu domenowego (`p. 76`).
- **Twarde reguły i mechanika Evansa**:
  1. **Trzy kryteria prawdziwego `Domain Service` (`p. 76`)**: (a) operacja odnosi się do pojęcia domenowego nienaturalnego dla `Entity`/`VO`, (b) interfejs jest zdefiniowany w kategoriach innych elementów modelu domenowego, (c) operacja jest **bezstanowa** (`stateless` — może zmieniać stan globalny, ale nie ma własnego stanu instancji między wywołaniami).
  2. **Rozdział na 3 warstwy na przykładzie przelewu bankowego (`p. 77`)**:
     - `Application Service`: pobiera wejście, weryfikuje podpis/autoryzację, pobiera konta, woła serwis domenowy, zleca wysyłkę powiadomienia. Decyzja *„kiedy wysłać e-mail”* to koordynacja aplikacji!
     - `Domain Service` (`FundsTransferService`): wykonuje księgowania między dwoma `Account` wg reguł biznesowych i generuje wpis w księdze.
     - `Infrastructure Service`: faktyczna wysyłka SMTP / komunikatu MQ za interfejsem.
- **Not this if (Anty-sygnały)**:
  - Operacja odczytuje/modyfikuje wyłącznie pola jednej encji lub daje się czysto wyrazić na `VALUE OBJECT` → przenieś ją do metody tej `entity` lub `value-object`!
  - Różne warianty tego samego procesu biznesowego muszą być podmieniane dynamicznie → zamodeluj proces jako `strategy-policy`.
- **Pitfalls (Pułapki)**: Tworzenie klas `*Service` / `*Manager` przechwytujących 100% logiki biznesowej z encji (ucieczka w proceduralny kod transakcyjny); mieszanie transakcji HTTP, wysyłki maili i reguł wyceny w jednym serwisie.
- **Domain Drivers Bridge**: W architekturze zorientowanej na przepływy `Domain Service` orkiestruje współpracę czystych polityk i wielu źródeł danych, podczas gdy `Application Service` stanowi cienki adapter wejścia/wyjścia.
- **Relacje**: Upstream: `layered-architecture`, `entity`, `value-object` · Leads to: `strategy-policy`, `open-host-service`, `anticorruption-layer`.
- **Source**: [ch05-model-expressed-in-software.md](../source/ch05-model-expressed-in-software.md#services) (`Evans03.pdf`, p. 75–78).

---

### MODULES (AKA PACKAGES) (`id: module`) — [p. 79–83]
- **Fit (Pytanie rozstrzygające)**: Czy podział na moduły/pakiety grupuje razem klasy opowiadające jeden spójny rozdział historii biznesowej (*conceptual cohesion*), zamiast dzielić kod technicznie na `entities/`, `services/`, `repositories/`?
- **Bridge words / Signals (EN / PL)**: package by layer vs package by domain concept, cognitive overload, cyclic package dependencies, infrastructure-driven packaging, connascence across modules, "podział na pakiety domenowe vs techniczne", skostniałe pakiety z początku projektu.
- **Alexandrian Essence**:
  - *Forces*: Człowiek (i okno uwagi modelu!) potrafi utrzymać w głowie ograniczoną liczbę powiązanych rzeczy naraz; dzielenie kodu według warstw technicznych lub przydziałów zadań rozrywa spójne pojęcia na niezrozumiałe fragmenty i zamraża architekturę z pierwszego tygodnia projektu (`p. 79`).
  - *Therefore*: Wybieraj `MODULES` na podstawie spójności pojęciowej (*conceptual cohesion*), nadawaj im nazwy z `UBIQUITOUS LANGUAGE` i refaktoryzuj podział pakietów równolegle z ewolucją modelu, utrzymując niskie sprzężenie pojęciowe między modułami (`p. 80`).
- **Twarde reguły i mechanika Evansa**:
  1. **Koszt refaktoryzacji modułów**: zmiana nazwy lub granic pakietu dotyka importów w całym systemie — dlatego **nie dziel domeny na dziesiątki mikro-pakietów po 2 klasy**! Lepiej mieć nieco większy, spójny pojęciowo pakiet niż gęstą sieć importów między drobnymi podpakietami (`p. 80–81`).
  2. **Pułapka pakietowania pod infrastrukturę (`p. 81–83`)**: Rozbijanie jednego pojęcia domenowego na osobne warstwy wdrożeniowe (jak dawne wymogi EJB) niszczy obiektowość. O ile kod nie jest faktycznie wdrażany na osobnych serwerach, trzymaj cały kod realizujący jedno pojęcie domenowe w jednym module!
- **Not this if (Anty-sygnały)**:
  - Dwa obszary mają sprzeczne modele pojęciowe lub osobne zespoły i cykle wydawnicze → sam `MODULE` (namespace) nie wystarczy; potrzebujesz pełnej granicy `bounded-context`.
- **Pitfalls (Pułapki)**: Struktura katalogów krzycząca o frameworku (`controllers/`, `models/`, `daos/`) zamiast o biznesie; dopuszczanie cyklicznych zależności między modułami domenowymi.
- **Domain Drivers Bridge**: Fundament modularyzacji i analizy *Connascence* (Moduł 05 — maksymalizacja spójności wewnątrz modułu i redukcja siły/stopnia sprzężeń na granicach modułów w `SmartSchedule`).
- **Relacje**: Upstream: `ubiquitous-language`, `layered-architecture` · Leads to: `segregated-core`, `abstract-core`, `responsibility-layers`, `bounded-context`.
- **Source**: [ch05-model-expressed-in-software.md](../source/ch05-model-expressed-in-software.md#modules-aka-packages) (`Evans03.pdf`, p. 79–83).

---

### MODELING PARADIGMS (`id: modeling-paradigms`) — [p. 84–87]
- **Fit (Pytanie rozstrzygające)**: Czy wybrany paradygmat implementacji (OO, funkcyjny, regułowy, przepływowy) pasuje do natury problemu, a na styku dwóch paradygmatów spoiwem pozostaje wspólny `UBIQUITOUS LANGUAGE`?
- **Bridge words / Signals (EN / PL)**: rules engine mismatch, logic programming, functional math domain, workflow engine, multi-paradigm glue, "silnik reguł biznesowych", mieszanie OO z programowaniem funkcyjnym/deklaratywnym.
- **Alexandrian Essence**:
  - *Forces*: Obiektowość świetnie równoważy stan i zachowanie dla większości domen, ale części problemów są z natury matematyczne, logiczne lub procesowe; z kolei nieprzemyślane wpięcie silnika reguł rozrywa system na dwie niekompatybilne połówki (`p. 84–86`).
  - *Therefore*: Oprzyj się na dojrzałym paradygmacie bazowym, wydziel podproblemy naturalnie pasujące do innego paradygmatu i zepnij je czterema regułami integracji wokół jednego `UBIQUITOUS LANGUAGE` (`p. 86–87`).
- **Twarde reguły i mechanika Evansa** (4 zasady mieszania paradygmatów, `p. 86–87`):
  1. Nie walcz z paradygmatem implementacji — dostosuj pojęcia modelu tak, by pasowały naturalnie do użytego narzędzia.
  2. Oprzyj się na `UBIQUITOUS LANGUAGE`: nawet gdy brak identycznych klas po obu stronach (np. obiekty Javy i reguły Prologa/SQL), słownictwo pojęć musi być identyczne!
  3. Nie zakochuj się w egzotycznych narzędziach/silnikach reguł — stosuj drugi paradygmat tylko tam, gdzie daje radykalne uproszczenie.
  4. Odizoluj styk z obcym paradygmatem cienką fasadą lub `anticorruption-layer`.
- **Not this if (Anty-sygnały)**:
  - Chcesz uzyskać styl deklaratywny dla reguł bez wdrażania osobnego silnika reguł → użyj kompozycyjnego wzorca `specification` i `side-effect-free-functions` w zwykłym kodzie (`p. 192–199`).
- **Pitfalls (Pułapki)**: Kupowanie korporacyjnego *Rules Engine* z obietnicą „biznes sam wyklika reguły”, co kończy się nieutrzymywalnym spaghetti reguł z efektami ubocznymi.
- **Domain Drivers Bridge**: Uzasadnia swobodny wybór idiomu wewnątrz modułu autonomicznego (np. czyste funkcje i struktury grafowe w Pythonie dla algorytmów alokacji/równoległości vs obiektowy agregat lub `Decider FCIS`).
- **Relacje**: Upstream: `model-driven-design` · Leads to: `declarative-design-and-formalisms`, `cohesive-mechanisms`.
- **Source**: [ch05-model-expressed-in-software.md](../source/ch05-model-expressed-in-software.md#modeling-paradigms) (`Evans03.pdf`, p. 84–87).

---

### AGGREGATES (`id: aggregate`) — [p. 89–97]
- **Fit (Pytanie rozstrzygające)**: Czy zbiór powiązanych obiektów posiada wspólny niezmiennik biznesowy (*invariant*), który musi być bezwzględnie chroniony atomowo przy współbieżnych zapisach?
- **Bridge words / Signals (EN / PL)**: transactional consistency boundary, invariant across child entities, concurrent write contention, optimistic/pessimistic locking scope, cascading delete, Aggregate Root, "granica transakcji", "wyścig równoległych żądań", lokalna vs globalna tożsamość.
- **Alexandrian Essence**:
  - *Forces*: W gęstej sieci powiązań obiektowych nie widać, gdzie kończy się zasięg zmiany danych; zbyt szerokie blokady bazodanowe paraliżują pracę wielu użytkowników, a zbyt wąskie pozwalają równoległym transakcjom złamać wieloobiektowe niezmienniki (np. dwa równoległe dodania pozycji przekraczające limit zamówienia `Purchase Order`, `p. 89, 94–97`).
  - *Therefore*: Zgrupuj powiązane `ENTITIES` i `VALUE OBJECTS` w `AGGREGATE` otoczony jawną granicą, wyznacz jedną `ENTITY` jako korzeń (`Aggregate Root`) kontrolujący wszelki dostęp z zewnątrz i wymuszaj wszystkie niezmienniki wewnątrz granicy przy zakończeniu każdej transakcji (`p. 90–93`).
- **Twarde reguły i mechanika Evansa** (`p. 90–93` — system Davida Siegela):
  1. **Tożsamość**: `Aggregate Root` posiada tożsamość globalną; encje wewnętrzne mają tożsamość **lokalną** (unikalną tylko w obrębie danego agregatu, np. pozycja opony `Position`/`Tire` wewnątrz `Car`, `LineItem` wewnątrz `PurchaseOrder`).
  2. **Zakaz trwałych referencji do wnętrza**: Obiekty spoza granicy mogą trzymać referencję **wyłącznie do `Roota`**. `Root` może przekazać na zewnątrz kopię `Value Objectu` albo tymczasową referencję do obiektu wewnętrznego na czas **pojedynczej operacji**, po której klient musi ją porzucić!
  3. **Reguła zapytań**: Tylko `Aggregate Root` może być pobierany bezpośrednio zapytaniem z bazy / `REPOSITORY`. Dostęp do obiektów wewnętrznych odbywa się wyłącznie przez nawigację od `Roota`.
  4. **Reguła usuwania**: Operacja usunięcia musi usunąć jednocześnie wszystko wewnątrz granicy agregatu.
  5. **Spójność natychmiastowa vs ostateczna (`p. 91–93`)**: Wewnątrz agregatu niezmienniki muszą być spełnione w każdej zatwierdzanej transakcji. Reguły rozpięte **między różnymi agregatami** NIE są gwarantowane natychmiastowo — uzgadnia się je przez przetwarzanie zdarzeń, procesy wsadowe lub w określonym oknie czasu!
  6. **Rozdzielanie ze względu na kontencję (`p. 120`)**: W `Cargo Shipping` `DeliveryHistory` jest wewnątrz `Cargo`, ale `HandlingEvent` został wydzielony jako **osobny `Aggregate Root`**, aby rejestracja załadunku ze skanera na nabrzeżu odbywała się w szybkiej transakcji o niskiej kontencji bez blokowania `Cargo`!
- **Not this if (Anty-sygnały)**:
  - Wszystkie sprawdzane reguły dotyczą wyłącznie danych przesłanych w bieżącym formularzu, bez współbieżnie zmienianego stanu w bazie → zwykły CRUD z walidacją (agregat zbędny!).
  - Operacja wyłącznie czyta i składa dane do widoku/raportu → **Transformation & Presentation** (potok funkcji / projekcja odczytowa, nigdy agregat!).
  - Kusi Cię zamknięcie w jednym agregacie obiektu nadrzędnego i tysięcy podrzędnych (np. `Customer` + wszystkie `Cargo`, albo `Part` wyceniana niezależnie od `PurchaseOrder`, `p. 96–97`) → rozbij na mniejsze agregaty powiązane referencją do korzenia!
- **Pitfalls (Pułapki)**: Zbyt duże agregaty dławiące współbieżność (błędy `OptimisticLockException`); modyfikowanie wielu agregatów w jednej transakcji zamiast wydzielenia zdarzenia/procesu; wyciąganie encji wewnętrznych własnym repozytorium za plecami `Roota`.
- **Domain Drivers Bridge**: Centralny mechanizm wykonawczy klasy problemu **Resource Contention (RC)** (test mutowalności: *„czy dane sprawdzane w odpowiedzi na pytanie 'czy wolno wykonać X?' mogą zmienić się równolegle w tym samym ułamku sekundy?”*). Niezależnie czy zakodowany jako `Rich Aggregate`, czy funkcyjny `Decider (FCIS)`, granica atomowego odczytu-decyzji-zapisu z blokadą optymistyczną pozostaje identyczna.
- **Relacje**: Upstream: `entity`, `value-object`, `associations` · Leads to: `factory`, `repository`, `assertions`.
- **Source**: [ch06-lifecycle-of-domain-object.md](../source/ch06-lifecycle-of-domain-object.md#aggregates) (`Evans03.pdf`, p. 89–97).

---

### FACTORIES (`id: factory`) — [p. 98–105]
- **Fit (Pytanie rozstrzygające)**: Czy utworzenie nowego, wewnętrznie spójnego `AGGREGATE` lub złożonego `VALUE OBJECT` wymaga wiedzy o jego wewnętrznych klasach, kolejności składania lub niezmiennikach, która nie powinna obciążać ani klienta, ani samego obiektu?
- **Bridge words / Signals (EN / PL)**: complex object assembly, aggregate creation atomicity, factory method on root, reconstitution vs creation, leaky constructor, "złożone tworzenie agregatu", odtwarzanie z bazy vs tworzenie nowego obiektu.
- **Alexandrian Essence**:
  - *Forces*: Składanie złożonego obiektu lub całego agregatu nie pasuje do codziennej odpowiedzialności biznesowej już istniejącego samochodu czy zamówienia, a przerzucenie montażu na klienta łamie hermetyzację wnętrza agregatu i przykuwa klienta do konkretnych klas (`p. 98–99`).
  - *Therefore*: Przenieś odpowiedzialność za tworzenie złożonych obiektów i całych `AGGREGATES` do osobnego konstruktu `FACTORY` (metody fabrykującej lub dedykowanej klasy), który atomowo zwraca gotowy produkt spełniający wszystkie niezmienniki (`p. 99`).
- **Twarde reguły i mechanika Evansa**:
  1. **Atomowość i parametry (`p. 102`)**: Każde wywołanie `Factory` musi otrzymać komplet danych potrzebnych do stworzenia spójnego produktu za jednym razem (w razie niespełnienia niezmienników rzuca wyjątek lub zwraca bezpieczny obiekt pusty, nigdy półprodukt!). Parametry definiuj na poziomie abstrakcji domenowych, nie konkretnych podklas.
  2. **Kiedy zwykły konstruktor wystarczy (`p. 101–102`)**: Nie pisz fabryk dogmatycznie! Zwykły publiczny konstruktor jest lepszy, gdy klasa jest znana klientowi (brak polimorfizmu), klient ma dostęp do wszystkich atrybutów, a konstrukcja nie jest zagnieżdżona i nie komplikuje wnętrza.
  3. **Lokalizacja fabryki (`p. 100–101`)**: Metoda fabrykująca na `Aggregate Root` do dodawania encji wewnętrznej (np. `PurchaseOrder.newItem()` ukrywa klasę `LineItem` i nadaje jej lokalny numer porządkowy!); metoda na spawnowanym obiekcie (np. `Cargo.copyPrototype()` dla powtarzalnego zlecenia, `p. 123–124`); osobna klasa `Factory`, gdy proces tworzenia angażuje wiele reguł zewnętrznych.
  4. **Kreacja vs Rekonstrukcja (`Reconstitution`, `p. 103–105`)**: Fabryka odtwarzająca obiekt z bazy danych/XML **NIE nadaje nowego ID** i **NIE może po cichu ignorować złamanego w bazie niezmiennika** — naruszenie integralności odczytanych danych musi zostać jawnie zgłoszone do naprawy!
- **Not this if (Anty-sygnały)**:
  - Chcesz wyszukać już istniejący w systemie obiekt domenowy (nawet jeśli pod spodem ORM stworzy nową instancję w RAM!) → z perspektywy modelu to odnalezienie istniejącego bytu, czyli zadanie `repository` (`p. 112–113`)!
- **Pitfalls (Pułapki)**: Umieszczanie logiki walidacji niezmienników *wyłącznie* w fabryce zamiast w samym produkcie (`Aggregate`), przez co późniejsze mutacje obchodzą regułę (`p. 102–103`, wyjątkiem są niemutowalne `Value Objects`); fabryki z wieloetapowym `init()` zostawiające obiekt w niepoprawnym stanie pośrednim.
- **Domain Drivers Bridge**: W funkcyjnym idiomie `Decider (FCIS)` rolę fabryki pełni czysta funkcja kreująca początkowy stan i zdarzenie otwierające cykl życia agregatu (np. `create_project(cmd) -> (InitialState, ProjectCreated)`).
- **Relacje**: Upstream: `aggregate`, `entity`, `value-object` · Współpracuje z: `repository`, `specification` (generowanie pod specyfikację).
- **Source**: [ch06-lifecycle-of-domain-object.md](../source/ch06-lifecycle-of-domain-object.md#factories) (`Evans03.pdf`, p. 98–105).

---

### REPOSITORIES (`id: repository`) — [p. 106–114]
- **Fit (Pytanie rozstrzygające)**: Czy klient potrzebuje uzyskać referencję do istniejącego w systemie korzenia agregatu (`Aggregate Root`) poprzez wyszukiwanie domenowe, bez znajomości SQL, tabel i infrastruktury składowania?
- **Bridge words / Signals (EN / PL)**: collection illusion, persistence ignorance, Aggregate Root lookup only, query encapsulation, Specification-based querying, ORM mapping trade-offs, "iluzja kolekcji w pamięci", zakaz repozytoriów dla encji wewnętrznych, oddzielenie zapytań od domeny.
- **Alexandrian Essence**:
  - *Forces*: Bezpośrednie zapytania bazodanowe w kodzie klienckim wyciągają surowe kolumny lub omijają hermetyzację agregatów, zamieniając obiekty domenowe w martwe kontenery danych, natomiast próba nawigacji po asocjacjach do każdego obiektu zamula cały model zbędnymi powiązaniami (`p. 106–108`).
  - *Therefore*: Udostępnij globalny interfejs `REPOSITORY` dający klientowi iluzję kolekcji obiektów w pamięci **wyłącznie dla tych `Aggregate Roots`, które wymagają bezpośredniego wyszukiwania**, hermetyzując wewnątrz całą technologię zapisu, kwerend i rekonstrukcji obiektów (`p. 108–109`).
- **Twarde reguły i mechanika Evansa**:
  1. **Tylko dla `Aggregate Roots` (`p. 108, 120`)**: Nigdy nie twórz `Repository` dla wewnętrznych części agregatu (np. w `Cargo Shipping` jest 5 korzeni agregatów, z czego 4 mają swoje `Repositories`, a `DeliveryHistory` nie ma prawa mieć repozytorium!).
  2. **Transakcje poza Repository (`p. 111`)**: Zostaw kontrolę zatwierdzania transakcji (`commit`/`rollback`) warstwie aplikacji (`Application Layer`), nie chowaj jej wewnątrz pojedynczego wywołania `Repository.add()`, by nie blokować atomowości operacji i prostoty implementacji.
  3. **Elastyczne zapytania i metody zliczające (`p. 109–110`)**: Oprócz wyszukiwania po ID i predefiniowanych atrybutach, złożone reguły selekcji możesz przyjmować jako obiekt `SPECIFICATION`; `Repository` może też zwracać podsumowania/liczniki bez ładowania tysięcy pełnych obiektów do pamięci.
  4. **Realizm wobec RDBMS (`p. 110, 113–114`)**: Klient ignoruje implementację `Repository`, ale **programista domeny nie może być ślepy na koszty mapowania**! Gdy baza relacyjna służy jako *object store*, nie pozwalaj modelowi obiektowemu i relacyjnemu rozjechać się zbyt daleko (czasem uprość relacje obiektów lub zdenormalizuj tabelę dla `Value Objectu`), a obce procesy nie mogą pisać bezpośrednio do tabel za plecami obiektów.
- **Not this if (Anty-sygnały)**:
  - Tworzysz fabrycznie nowy byt domenowy → użyj konstruktora lub `factory`, a potem przekaż go do `Repository` (nie mieszaj metod typu `findOrCreate` ukrywających narodziny ważnego bytu domenowego, `p. 113`!).
  - Budujesz przekrojowy widok/dashboard łączący dane z wielu modułów wyłącznie do odczytu → użyj dedykowanej ścieżki odczytowej (**Transformation & Presentation** / projekcja / BFF), zamiast ładować całe agregaty przez repozytoria!
- **Pitfalls (Pułapki)**: Tworzenie generycznego `IRepository<T>` dla każdej tabeli w bazie danych (łamie granice agregatów!); wyciekanie typów ORM (`IQueryable`, sesji Hibernate/SQLAlchemy) do interfejsu repozytorium; ukryte problemy `N+1` zapytań przez ślepe udawanie kolekcji RAM bez świadomości sieci/dysku (`p. 110`).
- **Domain Drivers Bridge**: W klasie **Resource Contention** repozytorium ładuje i zapisuje pojedynczy agregat (z kontrolą wersji *Optimistic Locking*). W klasie **Transformation & Presentation** omijamy repozytoria agregatów na rzecz lekkich zapytań projekcyjnych.
- **Relacje**: Upstream: `aggregate`, `layered-architecture` · Współpracuje z: `factory` (używa fabryki do rekonstrukcji obiektów z wierszy bazy), `specification` (kryteria wyszukiwania).
- **Source**: [ch06-lifecycle-of-domain-object.md](../source/ch06-lifecycle-of-domain-object.md#repositories) (`Evans03.pdf`, p. 106–114).
