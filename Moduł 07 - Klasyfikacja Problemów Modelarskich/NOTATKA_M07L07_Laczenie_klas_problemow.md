# Moduł 07, Lekcja 07: Łączenie klas problemów

> **Powiązane materiały:**
> - Mapa całego szkolenia: [`../DD_DomainDrivers_mapa.png`](../DD_DomainDrivers_mapa.png)
> - Prezentacja M07L07: [`DD_M07L07_prezentacja.pdf`](./DD_M07L07_prezentacja.pdf)
> - Transkrypcja PDF M07L07: [`DD_M07L07_transkrypcja.pdf`](./DD_M07L07_transkrypcja.pdf)
> - Transkrypcja zbiorcza M07L07: [`DD_M07_transkrypcje.md`](./DD_M07_transkrypcje.md#L351-L391)
> - Nagranie audio M07L07: [`DD_M07L07.mp3`](./DD_M07L07.mp3)
> - Kod `SmartSchedule` (tag `main`):
>   - Agregat alokacji projektowych (JSON-Document ORM): [`../python/smartschedule/allocation/project_allocations.py`](../python/smartschedule/allocation/project_allocations.py)
>   - Rozszerzenia SQLAlchemy (`AsJSON`, `EmbeddedUUID`, `SQLAlchemyRepository`): [`../python/smartschedule/shared/sqlalchemy_extensions.py`](../python/smartschedule/shared/sqlalchemy_extensions.py)
>   - Agregat dostępności zasobu (Pure Python + SQLAlchemy Core): `git show main:smartschedule/availability/resource_availability.py` oraz `git show main:smartschedule/availability/resource_availability_repository.py`
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji

W lekcjach `M07L02–M07L06` poznaliśmy pięć fundamentalnych klas problemów technicznych: **CRUD (Notatkę)**, **Prezentację**, **Transformację**, **Integrację** oraz **Rywalizację o zasoby (Agregat)**. Lekcja **M07L07** pokazuje, jak te pojedyncze klocki **łączyć w architekturę złożonych systemów** za pomocą trzech strukturalnych metamodeli oraz jak uporządkować całą mapę `SmartSchedule` w **mapę świadomości sytuacyjnej**.

Kluczowe przesłanie lekcji:
1. **Różna podatność kodu źródłowego na zmiany** (*rate of change* kodu, a nie wartości w bazie danych!) wymaga wydzielenia struktury wyższego rzędu: od stabilnego rdzenia, przez wymienne domknięcia (polityki), aż po fabryki/funkcje wybierające lub generujące te domknięcia.
2. **Clue biznesu bardzo często spoczywa w bezstanowych transformatach** (jak `Sorter/Graf`, `Optimization/Plecak`, `Simulation`), podczas gdy trudny w utrzymaniu stan kumulujemy wyłącznie w nielicznych **jądrach spójności** (`Allocation`, `Availability`).
3. **„Jak chcesz skalować, unikaj stanu”** — oddzielenie bezstanowych transformat od stanowych agregatów i prostych CRUD-ów nie tylko ułatwia skalowanie techniczne, ale tworzy **mapę świadomości sytuacyjnej**, pozwalającą dobrać zespoły, kompetencje, strategie testowania i granice outsourcingu.

---

## 2. Trzy metamodele strukturalne (Slajdy 3–20)

### 2.1. Metamodel 1: Trójpodział logiki — Open/Closed Principle w praktyce (Slajdy 3–11)

Pierwszy metamodel jest praktyczną realizacją drugiej zasady SOLID (**Open-Closed Principle — OCP**): tworzymy rozwiązania **otwarte na rozbudowę** (poprzez dodawanie nowych klas/funkcji), ale **zamknięte na modyfikację** istniejącego, przetestowanego kodu.

Punktem wyjścia jest podział modelu ze względu na **podatność kodu źródłowego na zmiany** (chodzi o częstotliwość zmian w plikach kodu wynikającą ze zmian wymagań biznesowych, a nie o zmiany rekordów w bazie danych):

```mermaid
flowchart LR
    subgraph S3["3. Wybór domknięcia (Fabryka / Funkcja wyższego rzędu)"]
        F["discountingPolicyFactory.create(client)<br/>Transformata zwracająca transformatę"]
    end
    subgraph S2["2. Domknięcie stabilnej logiki (Zmienność za interfejsem)"]
        P["discountingPolicy (Drzewo reguł rabatowych)<br/>Transformata / Złożenie transformat"]
    end
    subgraph S1["1. Logika stabilna (Rzadko zmieniany rdzeń)"]
        G["offerGenerator.generate(reservation, discountingPolicy)<br/>Agregat lub stabilna Transformata"]
    end

    F -- "produkuje / wybiera" --> P
    P -- "wstrzykiwane jako parametr (closure)" --> G
```

| Sfera logiki | Charakterystyka i klasa problemu | Przykład z wykładu (Generowanie oferty — Slajd 11) | Analogia z wcześniejszych modułów `SmartSchedule` |
| :--- | :--- | :--- | :--- |
| **1. Logika stabilna** | Rzadko podlega zmianom w kodzie. Są to głównie **operacje zmiany stanu (agregaty)** lub **stabilne transformaty**. Chronimy ją przed zmianami wymagań z obszarów niestabilnych. | `offerGenerator.generate(reservation, discountingPolicy)` — odfiltrowanie niedostępnych produktów, poszukanie zamienników (zawsze ten sam, stabilny proces). | Silnik sortowania topologicznego w `Sorter` (`GraphTopologicalSort`) lub silnik plecakowy w `Optimization` (`OptimizationFacade`). |
| **2. Domknięcia stabilnej logiki** (*Closures*) | Zmienność przykryta **stabilnym interfejsem** i wydelegowana na zewnątrz stabilnych struktur. Technicznie jest to **transformata** lub **złożenie transformat** (np. w formie drzewa logicznego reguł). | `DiscountingPolicy` — drzewo logiczne reguł rabatujących każdą pozycję oferty na wiele stale zmieniających się sposobów. | Funkcja wagi / komparator przekazywany do algorytmu plecakowego (`TotalWeight`, `Item`) lub predykaty w grafie. |
| **3. Wybór domknięcia** | Gdy sam wybór lub złożenie drzewa domknięć wymaga osobnego modelu i algorytmu, wydzielamy **transformatę zwracającą inne transformaty** na podstawie parametrów (hermetyzowaną w **fabrykach** lub **funkcjach wyższego rzędu**). Podlega osobnym zmianom niż logika główna i same domknięcia! | `discountingPolicyFactory.create(client)` — fabryka decydująca, które drzewo rabatów przysługuje danemu klientowi. | Fabryka dobierająca strategię wyceny lub zestaw reguł symulacyjnych na podstawie typu projektu. |

Kod ze **Slajdu 11** idealnie podsumowuje ten trójpodział w dwóch linijkach:
```java
var discountingPolicy = discountingPolicyFactory.create(client); // 3. Wybór domknięcia -> zwraca 2. Domknięcie
var offer = offerGenerator.generate(reservation, discountingPolicy); // 1. Logika stabilna przyjmująca 2. Domknięcie
```

---

### 2.2. Metamodel 2: Knowledge Level vs Operational Level — Model Wiedzy i Model Operacyjny (Slajdy 12–13)

Niektóre problemy biznesowe warto podzielić w poziomie na dwie warstwy (wzorzec **Knowledge Level** opisany przez Martina Fowlera w *Analysis Patterns* oraz występujący w książkach o archetypach modeli biznesowych):
- **Model Wiedzy (*Knowledge Level*)** – grupa obiektów na górze, która definiuje, **jak inna grupa obiektów powinna się zachowywać** (co jest możliwe do skonfigurowania, jakie są parametry i dopuszczalne interfejsy polityk).
- **Model Operacyjny (*Operational Level*)** – grupa obiektów na dole, reprezentująca **konkretne, codzienne egzemplarze**, na których operuje biznes.

#### Intuicyjne wyjaśnienie: Szablon Produktu (Góra) vs Konkretna Polisa Kowalskiego (Dół)

Dlaczego w ogóle używamy słów „wiedza” i „operacyjny”?
- Słowo **„operacyjny”** pochodzi od **codziennych operacji biznesowych** (pracy „w okienku” / na produkcji): każdego dnia agenci ubezpieczeniowi sprzedają tysiące konkretnych polis konkretnym ludziom, a system wylicza dla nich składki i ryzyka.
- Słowo **„wiedza”** oznacza **meta-poziom (przepis / szablon / definicję)**: wiedzę organizacji o tym, jakie w ogóle rodzaje produktów oferujemy i z jakich klocków można je składać.

```mermaid
flowchart TB
    subgraph KL["GÓRA: Model Wiedzy (Knowledge Level) — 'Przepis / Definicja Produktu'"]
        PD["Definicja Produktu Ubezpieczeniowego: 'AutoCasco Komfort 2026'<br/>- Dopuszczalni stronnicy: Osoba Fizyczna LUB Prawna<br/>- Konfigurowalne parametry: udział własny (0%, 10%, 20%)<br/>- Dostępne interfejsy polityk liczenia ryzyka: [StażKierowcyPolicy, WiekAutaPolicy]"]
    end

    subgraph OL["DÓŁ: Model Operacyjny (Operational Level) — 'Konkretny Egzemplarz w Okienku'"]
        PI["Instancja Produktu (Polisa nr POL-2026-99412)<br/>- Stronnik: Jan Kowalski (Osoba Fizyczna)<br/>- Wybrane w dniu zakupu mechanizmy liczenia ryzyka i składek<br/>- Generyczny silnik wykonujący przypięte polityki"]
    end

    PD == "definiuje reguły tworzenia i konfiguruje zachowanie" ==> PI
```

| Wymiar | Model Wiedzy (*Knowledge Level* — Góra) | Model Operacyjny (*Operational Level* — Dół) |
| :--- | :--- | :--- |
| **Czym jest w biznesie?** | **Definicją produktu / Szablonem / Przepisem** (np. *Taryfa AC Komfort*, *Typ Konta VIP*, *Szablon Kredytu Hipotecznego*). | **Konkretną instancją produktu / Egzemplarzem** (np. *Polisa nr 99412 Jana Kowalskiego*, *Rachunek nr 1234...*, *Umowa kredytowa nr 777*). |
| **Kto i jak często go zmienia?** | **Analitycy produktowi / aktuariusze** (rzadko: np. raz na kwartał przy wprowadzaniu nowej oferty lub promocji). | **Klienci / sprzedawcy w okienku / automaty** (tysiące razy dziennie przy każdym zakupie lub obsłudze polisy). |
| **Co zawiera w kodzie?** | Reguły konfigurowalności: jakie parametry są dozwolone, w jakich widełkach i jakie interfejsy polityk można przypiąć. | Numer polisy, dane stronnika (osoba fizyczna/prawna) oraz **generyczne mechanizmy** (np. wyliczania ryzyk), które wykonują konkretny sposób liczenia wybrany w momencie zakupu polisy. |
| **Po co się to rozdziela?** | **Konfiguracja bez programowania** (lub dużo łatwiejsza zmiana w kodzie): biznes może wyklikać nowy wariant produktu składając istniejące klocki na poziomie *Knowledge Level*, **bez zmuszania programistów do dopisywania nowej klasy `PolisaWakacyjna2026` na poziomie operacyjnym!** |

---

### 2.3. Metamodel 3: Model Wielkiej Skali Erica Evansa (*Large-Scale Structure*, Rozdz. 16 i 17 *Blue Book* — Slajdy 14–20)

Eric Evans w rozdziałach 16 i 17 swojej książki (*Domain-Driven Design: Tackling Complexity in the Heart of Software*) połączył oba powyższe metamodele (Trójpodział OCP oraz Knowledge/Operational Level) we wzorzec **Modelu Wielkiej Skali** (*Evolving Order / System Metaphor / Responsibility Layers*), dzieląc architekturę na **4 poziomy pod względem odpowiedzialności i podatności na zmiany**:

```mermaid
flowchart TB
    L4["4. Decision Support (Wsparcie decyzyjne / Analityka)<br/>Transformaty produkujące transformaty polityk<br/>np. automatyczny wybór polityki rabatu lub reklamacji (na korzyść klienta vs firmy)"]
    L3["3. Policy (Polityki / Reguły zmienne)<br/>Transformaty będące domknięciami operacji<br/>np. różne sposoby liczenia rabatu, różne strategie automatycznego rozpatrywania reklamacji"]
    L2["2. Operations (Operacje biznesowe)<br/>Transformaty lub zmiany stanu (KOMPOZYCJA, nie dziedziczenie!)<br/>np. Proces Zakupów, Proces Reklamacji (wołają metody z Capability w odpowiedniej kolejności)"]
    L1["1. Capability (Potencjał systemu)<br/>Nieanemiczne agregaty (zmiana stanu) lub transformaty z zawsze obowiązującymi zachowaniami<br/>np. Product, Client, Wallet"]

    L4 -- "generuje / dobiera" --> L3
    L3 -- "dostraja (jako domknięcie)" --> L2
    L2 -- "orkiestruje i wywołuje metody" --> L1
```

#### Szczegółowa charakterystyka 4 poziomów:

1. **Poziom 1 (najniższy, najbardziej stabilny): `Capability` (Potencjał)**
   - **Co modeluje:** Potencjalne możliwości, jakie oferuje nasz system — podstawowe zasoby i byty biznesowe.
   - **Przykład z wykładu:** Agregaty **`Product`**, **`Client`** oraz **`Wallet`**. Mając produkty, klientów i portfele (pieniądze), możemy na tej bazie zbudować handel, usługi, programy lojalnościowe czy reklamacje.
   - **Ważna uwaga techniczna:** Klasy na poziomie *Capability* **NIE są anemicznymi strukturami danych**! Posiadają bogate zachowania i niezmienniki, które **zawsze obowiązują**, niezależnie od tego, jaka operacja wyższego rzędu ich używa (np. `Wallet` nigdy nie pozwoli zejść poniżej limitu debetowego, niezależnie czy obciąża go proces zakupu, czy proces korekty reklamacyjnej). Technicznie są to **zmiany stanu (agregaty)** lub **transformaty**.
2. **Poziom 2: `Operations` (Operacje)**
   - **Co modeluje:** Konkretne procesy i operacje biznesowe, jakie aktualnie wspiera nasz system na bazie potencjału (*Capability*).
   - **Przykład z wykładu:** **Proces zakupów** oraz **Proces reklamacji** zbudowane nad produktami, klientem i pieniędzmi.
   - **Ważna uwaga techniczna (Kompozycja zamiast dziedziczenia!):** Na poziomie *Operations* **NIE dziedziczymy** po klasach z poziomu *Capability*! Zamiast tego klasy operacji **wywołują metody z poziomu *Capability* z charakterystycznymi dla danej operacji parametrami i w określonej kolejności logicznej**. Technicznie są to **transformaty** lub **zmiany stanu** (w tym procesy integracyjne/orkiestrujące).
3. **Poziom 3: `Policy` (Polityki)**
   - **Co modeluje:** Wariacje operacji biznesowych, które „dostrajają” poziom *Operations*.
   - **Przykład z wykładu:** Różne sposoby naliczania rabatu przy zakupie; różne strategie automatycznego rozpatrywania reklamacji.
   - **Ważna uwaga techniczna:** Obiekty lub funkcje na poziomie *Policy* to czyste **transformaty**, które od strony technicznej stanowią **domknięcia (*closures*) operacji** z poziomu 2.
4. **Poziom 4 (najwyższy, najbardziej dynamiczny): `Decision Support` (Wsparcie decyzyjne)**
   - **Co modeluje:** Mechanizmy analityczne (regułowe, statystyczne, AI/ML), które wspierają podejmowanie decyzji lub same automatycznie podejmują decyzje biznesowe.
   - **Przykład z wykładu:** Automatyczna decyzja, jaką politykę rabatu nadać klientowi lub którym trybem rozpatrzyć jego reklamację — skonfigurowana tak, by działać bardziej **na korzyść klienta** (np. przy wysokiej historii zakupów i świetnej reputacji) albo **na korzyść właściciela systemu** (np. przy podejrzeniu nadużyć).
   - **Ważna uwaga techniczna:** Są to **transformaty wyższego rzędu, które produkują transformaty polityk** (`Transformata -> Polityka (Transformata)`).

> [!NOTE]
> **Refleksja dydaktyczna autorów kursu:** Metamodele wielkiej skali najbardziej przemawiają do zespołów, które już zderzyły się ze złożonym, wielopoziomowym modelem biznesowym, ale go przeoczyły. Brak nadrzędnej struktury zawsze kończy się paraliżem architektury i drastycznym spowolnieniem dostarczania.

---

## 3. Most koncepcyjny: Jak 5 klas problemów technicznych (`M07L02–M07L06`) łączy się z 3 metamodelami (`M07L07`)?

Podczas nauki naturalnie rodzi się pytanie: ***„Jak klasy problemów z poprzednich lekcji (CRUD, Prezentacja, Transformacja, Integracja, Rywalizacja o zasoby) mają się do trzech metamodeli z M07L07?”***

### 3.1. Przypomnienie 5 podstawowych klas problemów technicznych z Modułu 07

1. **CRUD (Notatka / Notatnik — `M07L03`):** Zapis i odczyt danych w tej samej formie bez niezmienników domenowych między komendami (walidacja dotyczy tylko jednego żądania / formularza).
2. **Prezentacja (Widoki / Read Modele — `M07L04`):** Projekcja danych z jednego lub wielu źródeł prawdy na potrzeby UI lub kontraktu dla innego systemu (BFF, widoki zmaterializowane, cache z TTL).
3. **Transformacja (`M07L04`):** Bezstanowe przekształcenie danych wejściowych w wyjściowe (`Wejście -> Algorytm/Reguły -> Wyjście`) bez zmiany stanu systemu (pipeline czystych funkcji, złożenia transformat).
4. **Integracja (`M07L05`):** Koordynacja przepływu pracy i komunikacji pomiędzy wieloma autonomicznymi modelami/systemami (Orkiestracja, Choreografia, Published Language, Saga / Process Manager).
5. **Rywalizacja o zasoby (`M07L06`):** Konkurencyjna zmiana stanu modelu domenowego z poszanowaniem niezmienników (reguł opartych na wartościach lub chronologii zdarzeń), realizowana za pomocą **Agregatu** i blokowania optymistycznego.

### 3.2. Matryca połączenia: Które klasy problemów wskakują w które piętra metamodeli?

Trzy metamodele z `M07L07` **nie są nowymi klasami problemów technicznych** — są to **stelaże architektoniczne (szablony wyższego rzędu)** pokazujące, **jak ułożyć nasze 5 klas problemów na poszczególnych piętrach systemu**, aby kod o różnym tempie zmian nie sklejał się w monolit!

| Piętro w Metamodelu 1 (Trójpodział OCP) | Odpowiednik w Metamodelu 2 (Fowler) | Odpowiednik w Metamodelu 3 (Evans — *Large-Scale Structure*) | Które z 5 klas problemów technicznych (`M07L02–M07L06`) tutaj mieszkają? |
| :--- | :--- | :--- | :--- |
| **3. Wybór domknięcia** (*Fabryki / Funkcje wyższego rzędu*) | **Knowledge Level** (*Model Wiedzy — konfiguracja i meta-reguły*) | **4. Decision Support** (*Wsparcie decyzyjne*) | - **Transformacja wyższego rzędu** (*transformata produkująca inną transformatę*, np. fabryka drzewa rabatowego na bazie historii klienta)<br/>- **CRUD konfiguracyjny** (gdy parametry *Knowledge Level*, np. widełki definicji produktu, są wyklikiwane przez analityków i zapisywane jako notatka w bazie) |
| **2. Domknięcia stabilnej logiki** (*Closures za interfejsem*) | **Knowledge Level $\rightarrow$ Operational Level** (*Wstrzyknięte polityki*) | **3. Policy** (*Polityki dostrajające operacje*) | - **Czysta, bezstanowa Transformacja** (oraz **złożenia transformat** / drzewa logiczne reguł, np. `DiscountingPolicy`, strategia wyceny ryzyka, komparator w plecaku) |
| **1. Logika stabilna** (*Rzadko zmieniany rdzeń*) | **Operational Level** (*Model Operacyjny — codzienne egzemplarze*) | **2. Operations** (*Operacje: zakupy, reklamacje*)<br/>oraz<br/>**1. Capability** (*Potencjał: `Product`, `Client`, `Wallet`*) | - **Rywalizacja o zasoby (Agregaty)** — przede wszystkim na poziomie **Capability** (`Wallet`, `ResourceAvailability`, `ProjectAllocations`) oraz stanowych **Operations**<br/>- **Integracja (Orkiestracja / Saga / Process Manager)** — przede wszystkim na poziomie **Operations**, który spina i wywołuje w odpowiedniej kolejności metody z poziomu *Capability*<br/>- **Stabilna Transformacja** — gdy rdzeń operacji jest czystym silnikiem obliczeniowym (np. `OfferGenerator`, silnik grafowy `Sorter`, silnik `Optimization`)<br/>- **CRUD (Notatka)** — gdy dany zasób na poziomie *Capability* jest czystym inwentarzem bez rywalizacji (np. katalog `Resources` / `Cashflow`) |
| *(Warstwa odczytu / projekcji obok metamodeli)* | *(Projekcja stanu operacyjnego i wiedzy)* | *(Read Modele przekrojowe przez poziomy)* | - **Prezentacja** — przekrojowo wystawia widoki ze źródeł prawdy (np. złożony widok kalendarza slotów nad `Availability` lub `ProjectCard` nad `Planning`) |

```mermaid
flowchart TB
    subgraph Meta["Jak 5 klas problemów wypełnia piętra Modelu Wielkiej Skali"]
        direction TB
        DS["PIĘTRO 4: Decision Support / Wybór domknięcia / Knowledge Level<br/>👉 Klasa problemu: TRANSFORMACJA WYŻSZEGO RZĘDU (+ ew. CRUD konfiguracji szablonów)<br/>(Funkcja/Fabryka przyjmująca parametry i zwracająca gotową Politykę)"]
        POL["PIĘTRO 3: Policy / Domknięcia stabilnej logiki<br/>👉 Klasa problemu: BEZSTANOWA TRANSFORMACJA (Drzewa reguł, złożenia funkcji)<br/>(Wymienne strategie rabatowania, wyceny, priorytetyzacji)"]
        OP["PIĘTRO 2: Operations / Logika stabilna procesowa<br/>👉 Klasy problemów: INTEGRACJA (Orkiestracja / Saga) + STABILNA TRANSFORMACJA + AGREGATY<br/>(Proces zakupu, reklamacji, symulacji lub planowania składający klocki Capability)"]
        CAP["PIĘTRO 1: Capability / Logika stabilna rdzeniowa / Operational Level<br/>👉 Klasy problemów: RYWALIZACJA O ZASOBY (Agregaty) + STABILNE TRANSFORMATY + CRUD (Inwentarz)<br/>(ResourceAvailability, ProjectAllocations, Sorter, Optimization, Resources)"]
    end

    DS -- "zwraca" --> POL
    POL -- "wstrzykiwane jako closure do" --> OP
    OP -- "wywołuje przez kompozycję" --> CAP
```

> [!TIP]
> **Najważniejszy wniosek z mostu koncepcyjnego:** Zauważ, dlaczego w nowoczesnym DDD **nie wszystko jest agregatem**! Agregaty (*Rywalizacja o zasoby*) siedzą głównie na najniższym, stabilnym piętrze **Capability** (i czasem w **Operations**), broniąc twardych niezmienników stanu. Natomiast cała zmienność biznesowa na wyższych piętrach (**Policy** oraz **Decision Support**) jest modelowana jako **bezstanowe Transformaty** i **Transformaty produkujące Transformaty**!

---

## 4. Część warsztatowa (Demo): Porządkowanie mapy `SmartSchedule` w Mapę Świadomości Sytuacyjnej

W drugiej części lekcji Kacper i Melchior nakładają poznane klasy problemów technicznych na wydestylowaną wcześniej mapę kontekstów systemu `SmartSchedule`.

### 4.1. Klasyfikacja wszystkich modułów `SmartSchedule`

> *„Po raz kolejny wyszło to, co wychodzi zawsze: jeżeli dobrze wydestylowaliśmy problemy biznesowe, to każdy z nich charakteryzuje się zupełnie inną klasą problemu technicznego.”*

```mermaid
flowchart TB
    subgraph Transformations["Clue Biznesu: Bezstanowe Transformaty (Łatwe skalowanie wszerz!)"]
        SORT["Sorter (Graf / Zrównoleglenie)<br/>⚡ TRANSFORMACJA"]
        OPT["Optimization (Plecak)<br/>⚡ TRANSFORMACJA"]
        SIM["Simulation (Symulacje -> delegują do Plecaka)<br/>⚡ TRANSFORMACJA (złożenie)"]
    end

    subgraph Contention["Jądra Spójności: Rywalizacja o zasoby (Skumulowany stan i niezmienniki)"]
        ALLOC["Allocation (ProjectAllocations)<br/>🔒 RYWALIZACJA O ZASOBY (Agregat)"]
        AVAIL["Availability (ResourceAvailability)<br/>🔒 RYWALIZACJA O ZASOBY (Agregat)<br/>+ 📊 ZŁOŻONA PREZENTACJA (Kalendarz slotów)"]
    end

    subgraph Integration["Koordynacja procesowa"]
        RISK["Risk (Analiza i proces ryzyka)<br/>🔗 INTEGRACJA<br/>(+ ukryta notatka techniczna o stanie procesu przed awarią)"]
    end

    subgraph Cruds["Inwentarze i Zapis Wyników: CRUD-y (Notatki)"]
        PLAN["Planning (Project + Schedule)<br/>📝 CRUD (zapisuje wynik złożenia transformat: Sorter + Availability)"]
        CASH["Cashflow (podmoduł Allocation)<br/>📝 CRUD (Notatka finansowa)"]
        RES["Resources (Park maszyn / Pracownicy)<br/>📝 CRUD (Inwentarz Capability)"]
    end

    SIM --> OPT
    PLAN --> SORT
    PLAN --> AVAIL
    ALLOC --> AVAIL
    RES -. "tworzy jednostki dostępności<br/>(brakujące jeszcze w kodzie połączenie)" .-> AVAIL
```

| Moduł / Kontekst `SmartSchedule` | Główna klasa problemu technicznego | Dodatkowe klasy / specyfika architektoniczna | Rola biznesowa i stanowość |
| :--- | :--- | :--- | :--- |
| **`Sorter`** (Graf / Zrównoleglenie etapów) | **Transformacja** (bezstanowa) | Czysta funkcja: przyjmuje graf zależności etapów, zwraca posortowane fale (`ParallelStagesList`). | **Clue biznesu** — zero stanu, banalne skalowanie przez dodawanie nowych instancji. |
| **`Optimization`** (Problem plecakowy) | **Transformacja** (bezstanowa) | Generyczny silnik optymalizacyjny przyjmujący pojemność i elementy z wagami/funkcjami. | **Clue biznesu** — zero stanu. |
| **`Simulation`** (Symulacje finansowo-zasobowe) | **Transformacja** (bezstanowa) | Złożenie transformat: tłumaczy język domenowy projektów na problem plecakowy i deleguje do `Optimization`. | **Clue biznesu** — tu leży przewaga konkurencyjna systemu, a nie w bazie danych! |
| **`Allocation`** (`ProjectAllocations`) | **Rywalizacja o zasoby** (Agregat) | Chroni spójność przypisań zasobów, ram czasowych projektu (`time_slot`) i brakujących wymagań (`missing_demands`), w które uderzają równoległe wątki. | **Jądro spójności** — skumulowany stan transakcyjny. |
| **`Availability`** (`ResourceAvailability`) | **Rywalizacja o zasoby** (Agregat) + **Prezentacja** | Chroni spójność blokad i wycofań zasobów, a jednocześnie stanowi **złożony problem prezentacyjny** (wyświetlanie kalendarza ze slotów czasowych). | **Jądro spójności** (moduł typu *Capability*) + zaawansowany Read Model kalendarza. |
| **`Risk`** | **Integracja** | Posiada pod spodem **techniczną notatkę (stan procesu)** potrzebną do odporności na awarie (przypomnienie ostatniego kroku przed awarią), której **nie oznaczamy na mapie modeli**, bo to tylko detal techniczny integratora. | Koordynator / Process Manager reagujący na zdarzenia z innych modułów. |
| **`Planning`** (`Project`, `Schedule`) | **CRUD (Notatka)** (+ orkiestracja **złożenia transformat**) | Zapisuje wyniki pracy transformat. Sam harmonogram (`Schedule`) jest **złożeniem kilku różnych transformat**: bierze kolejność z `Sorter` (zrównoleglenie mówi *w jakiej kolejności*, ale nie *kiedy dokładnie*) oraz odpytuje `Availability`, a gotowy wynik zapisuje w CRUD-zie `Planning`. | Notatnik przechowujący wyliczone plany projektowe. |
| **`Cashflow`** (podmoduł `Allocation`) | **CRUD (Notatka)** | Prosty zapis przepływów finansowych projektu bez złożonych niezmienników rywalizacji. | Stan zapisywany w prostej tabeli. |
| **`Resources`** (Pracownicy, maszyny) | **CRUD (Notatka)** | Inwentarzowy moduł typu *Capability*. Brakuje jeszcze w kodzie połączenia `Resources -> Availability` (dodanie maszyny do parku maszyn powinno tworzyć jej jednostki dostępności). | Katalog zasobów przedsiębiorstwa. |

### 4.2. Złota zasada skalowania i kumulacja stanu

W rozmowie Kacpra i Melchiora wybrzmiewa fundamentalny wniosek architektoniczny:
- **„Jak chcesz skalować, unikaj stanu.”**
- Oczywiście każdy użyteczny system komputerowy zmienia stan, ale zamiast rozsmarowywać stan „po trochu wszędzie” (jak w początkowym, naiwnym podejściu monolitycznym), **stan został skumulowany w nielicznych jądrach spójności (`Allocation`, `Availability`) oraz prostych notatkach CRUD (`Planning`, `Cashflow`, `Resources`)**.
- Dzięki temu moduły stanowiące **clue biznesu (`Sorter`, `Optimization`, `Simulation`) są całkowicie bezstanowymi transformatami** — aby je wyskalować pod dużym obciążeniem, wystarczy postawić kolejne instancje obliczeniowe bez martwienia się o blokady bazodanowe czy wyścigi wątków!

### 4.3. Korzyści z Mapy Świadomości Sytuacyjnej (*Situational Awareness Map*)

Poświęcenie 3 dni na analizę strategiczną i klasyfikację problemów daje zespołowi tzw. **mapę świadomości sytuacyjnej**, która przekłada się na konkretne decyzje zarządcze i inżynierskie na wiele miesięcy do przodu:
1. **Dobór ludzi i umiejętności:** Wiemy, gdzie potrzebujemy ekspertów od algorytmów i programowania funkcyjnego (transformaty: `Sorter`, `Optimization`), gdzie specjalistów od współbieżności i taktycznego DDD (agregaty: `Allocation`, `Availability`), a gdzie szybkiego dostarczania prostych formularzy i zapytań (CRUD-y: `Resources`, `Cashflow`).
2. **Strategia testowania:** Wiemy, które moduły testujemy czystymi testami **wejście $\rightarrow$ wyjście** bez bazy danych (transformaty), które testami niezmienników i wyścigów (rywalizacja o zasoby), a które testami kontraktowymi i odporności na awarie sieci (integracja w `Risk`).
3. **Niezależność prac i decyzje o outsourcingu:** Widzimy dokładnie, kto od kogo zależy, które prace mogą toczyć się całkowicie równolegle i które dobrze odizolowane pudełko (np. czysty silnik transformaty lub prosty CRUD) można bezpiecznie zlecić na zewnątrz (outsourcować).
4. **Łatwość korekty granic dzięki wzorcom taktycznym:** Nawet jeśli pomyliliśmy się nieco co do granic wewnątrz modułów, brak twardego sprzężenia (*couplingu*) między agregatami pozwala łatwo wyjmować je i przekładać do innych pudełek kontekstowych.
5. **Największy komplement dla modelarza:** Gdy po wykonaniu całej pracy strategicznej patrzymy na gotową mapę, a Brajan i Marian mówią: ***„No przecież to jest oczywiste!”*** (*„Wszystko jest na miejscu i wszystko ma swoje miejsce”* — Benjamin Franklin).

---

## 5. Bonus Deep-Dive: Mapowanie ORM agregatów w Pythonie — książka Sebastiana Buczyńskiego (*Implementowanie Czystej Architektury w Pythonie*) vs dwa podejścia w `SmartSchedule`

Podczas analizy kodu agregatu [`ProjectAllocations`](../python/smartschedule/allocation/project_allocations.py) zwróciliśmy uwagę na intrygujący szczegół: klasa domenowa posiada dekorator `@registry.mapped_as_dataclass()` oraz pola `Mapped[...]` z SQLAlchemy! Jak to się ma do zasady izolacji domeny od infrastruktury oraz do podejścia znanego z książki Sebastiana Buczyńskiego *Implementowanie Czystej Architektury w Pythonie*?

### 5.1. Podejście klasyczne (Sebastian Buczyński) vs dwa podejścia w repozytorium `SmartSchedule`

W samym repozytorium `SmartSchedule` autorzy (celowo w celach dydaktycznych!) zastosowali **dwa różne podejścia** do persystencji agregatów w SQLAlchemy 2.0, które warto zestawić z klasycznym wzorcem z książki Buczyńskiego:

| Kryterium | 1. Książka S. Buczyńskiego (*Czysta Architektura w Pythonie*) | 2. `SmartSchedule`: `ResourceAvailability` (`availability/`) | 3. `SmartSchedule`: `ProjectAllocations` (`allocation/`) |
| :--- | :--- | :--- | :--- |
| **Czystość klasy agregatu** | **100% czysty Python** (zero importów SQLAlchemy w domenie). | **100% czysty Python** (zero importów SQLAlchemy w `resource_availability.py`!). | **Pragmatyczny kompromis:** dekorator `@registry.mapped_as_dataclass()` i adnotacje `Mapped[...]` bezpośrednio na klasie agregatu. |
| **Sposób mapowania do bazy danych** | Osobne modele ORM (Data Mapper) lub klasyczne mapowanie imperatywne (`mapper_registry.map_imperatively`) w warstwie infrastruktury. | **SQLAlchemy Core (`Table`) + ręczny Data Mapper** w [`resource_availability_repository.py`](../python/smartschedule/availability/) (`insert(availabilities)`, `update(...)`, funkcja `_to_resource_availability(row)`). | **Agregat jako Dokument JSON w 1 wierszu SQL** dzięki customowym typom [`AsJSON[T]`](../python/smartschedule/shared/sqlalchemy_extensions.py#L60-L91) (opartym o Pydantic `TypeAdapter`) oraz [`EmbeddedUUID[T]`](../python/smartschedule/shared/sqlalchemy_extensions.py#L23-L58). |
| **Relacje SQL (`relationship`, `ForeignKey`) wewnątrz agregatu** | Unikane w logice domenowej; mapowane w infrastrukturze. | Brak relacji ORM — płaska tabela slotów `availabilities` z jawnym **Optimistic Lockingiem** (`WHERE id = :id AND version = :version`). | **ZERO `relationship()` i ZERO tabel podrzędnych!** Całe drzewa Value Objectów (`Allocations`, `Demands`, `TimeSlot`) są serializowane do kolumn `JSON`. |
| **Generyczne repozytorium** | Dedykowane repozytoria dla agregatów. | Dedykowane `ResourceAvailabilityRepository` z zapytaniami CTE i SQL Core. | Jednolinijkowe repozytorium generyczne: `SQLAlchemyRepository[ProjectAllocations, ProjectAllocationsId]`. |

### 5.2. Dlaczego dekorator `@registry.mapped_as_dataclass()` w `ProjectAllocations` NIE niszczy modelu domenowego?

W klasycznych aplikacjach CRUD/ActiveRecord użycie ORM na klasie modelu kończy się katastrofą (tzw. *ORM-driven design*), ponieważ programiści modelują wnętrze agregatu za pomocą relacji `relationship()`, kluczy obcych, leniwego ładowania (*lazy loading*) i mutowalnych list encji podrzędnych.

Spójrzmy jednak, jak wygląda [`project_allocations.py`](../python/smartschedule/allocation/project_allocations.py#L26-L36):
```python
@registry.mapped_as_dataclass()
class ProjectAllocations:
    __tablename__ = "project_allocations"

    project_id: Mapped[ProjectAllocationsId] = mapped_column(
        EmbeddedUUID[ProjectAllocationsId], primary_key=True
    )
    allocations: Mapped[Allocations] = mapped_column(AsJSON[Allocations])
    demands: Mapped[Demands] = mapped_column(AsJSON[Demands])
    time_slot: Mapped[TimeSlot] = mapped_column(AsJSON[TimeSlot])
```

Dlaczego to podejście (nawiązujące do uwagi Sławka z `M07L03` o *„dwóch szkołach łupieżu: adnotacje ORM nie wyglądają najlepiej, ale same w sobie nie zabiją projektu, jeśli model pod spodem jest zdrowy”*) działa tutaj tak dobrze?
1. **Agregat jest traktowany w bazie relacyjnej jak nierozdzielny dokument (JSON Document Store):**
   - Wewnętrzne obiekty agregatu (`Allocations`, `AllocatedCapability`, `Demands`, `Demand`, `TimeSlot`, `Capability`) to **niemutowalne Value Objecty** (`@frozen` / `@dataclass(frozen=True)`), które nie mają żadnych adnotacji SQLAlchemy!
   - Klasa [`AsJSON[T]`](../python/smartschedule/shared/sqlalchemy_extensions.py#L60-L91) wykorzystuje `pydantic.TypeAdapter(type_)` do automatycznej serializacji całego drzewa Value Objectów do pojedynczej kolumny `JSON` przy zapisie (`dump_python(value, mode="json")`) oraz rekonstrukcji pełnych obiektów domenowych przy odczycie (`validate_python(value)`).
2. **Brak *impedance mismatch* i brak *lazy loadingu*:**
   - Ponieważ cały agregat `ProjectAllocations` stanowi **jedną transakcyjną jednostkę spójności**, zawsze ładujemy go w całości po `project_id` i zapisujemy w całości. Nie ma tu żadnych `JOIN`-ów, tabel pośrednich ani ryzyka błędu `DetachedInstanceError` z leniwego ładowania.
3. **Kiedy wybrać styl `ProjectAllocations` (`AsJSON`), a kiedy styl `ResourceAvailability` (SQL Core + czysty Python / styl Buczyńskiego)?**
   - **Styl `ProjectAllocations` (`@mapped_as_dataclass` + `AsJSON`):** Idealny, gdy agregat odczytujemy i zapisujemy wyłącznie jako całość po jego kluczu głównym (`project_id`), a wewnątrz operujemy na bogatych kolekcjach Value Objectów. Zyskujemy wtedy dramatyczną redukcję boilerplate'u infrastrukturalnego.
   - **Styl `ResourceAvailability` (100% czysty Python + SQLAlchemy Core `Table` / styl Buczyńskiego):** Niezbędny, gdy musimy wykonywać **wydajne zapytania SQL po polach wewnątrz struktury** (np. filtrowanie wolnych slotów czasowych `from_date >= ... AND to_date <= ...`, losowanie dostępnego zasobu przez zapytanie `CTE` w SQL czy ręczne sprawdzanie `rowcount == 1` przy atomowym `UPDATE ... WHERE version = :version`).

---

## 6. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi)

1. **Na czym polega trójpodział logiki w pierwszym metamodelu (praktycznej realizacji Open-Closed Principle) i jak ilustruje go przykład generowania oferty?**
   - **Odpowiedź:** Metamodel ten dzieli kod ze względu na podatność kodu źródłowego na zmiany na trzy sfery: 1) **Logikę stabilną** (rzadko zmieniane operacje zmiany stanu/agregaty lub stabilne transformaty, np. `offerGenerator.generate` filtrujący niedostępne produkty i szukający zamienników), 2) **Domknięcia stabilnej logiki** (często zmieniające się reguły ukryte za stabilnym interfejsem, będące transformatami lub drzewami logicznymi transformat przekazywanymi do logiki stabilnej, np. `DiscountingPolicy` rabatująca pozycje oferty), 3) **Wybór domknięcia** (osobny model/algorytm będący transformatą zwracającą inne transformaty na podstawie parametrów, zhermetyzowany w fabryce lub funkcji wyższego rzędu, np. `discountingPolicyFactory.create(client)`).

2. **Czym różni się Model Wiedzy (*Knowledge Level*) od Modelu Operacyjnego (*Operational Level*) i jaką korzyść biznesową daje ich rozdzielenie na przykładzie ubezpieczeń?**
   - **Odpowiedź:** **Model Wiedzy (*Knowledge Level*)** to górna warstwa obiektów („przepis / szablon / definicja produktu”), która definiuje, jak powinna zachowywać się dolna warstwa obiektów i co jest w niej konfigurowalne (np. jakie parametry, widełki i interfejsy polityk ryzyka dopuszcza dany typ produktu ubezpieczeniowego). **Model Operacyjny (*Operational Level*)** to dolna warstwa reprezentująca konkretne, codzienne egzemplarze („instancje produktu”, np. konkretna polisa ubezpieczeniowa Jana Kowalskiego o danym numerze z wybranymi w momencie zakupu mechanizmami liczenia ryzyka). Rozdzielenie to pozwala konfigurować nowe warianty produktów bez programowania (lub znacznie łatwiej wprowadzać zmiany w kodzie) bez konieczności dopisywania nowych klas na poziomie operacyjnym.

3. **Jakie cztery poziomy wyróżnia Model Wielkiej Skali (*Large-Scale Structure*) Erica Evansa i jak wiążą się one ze sobą technicznie?**
   - **Odpowiedź:** Od dołu do góry są to: 1) **Capability (Potencjał)** – nieanemiczne agregaty lub transformaty posiadające zawsze obowiązujące zachowania i modelujące podstawowe możliwości systemu (np. `Product`, `Client`, `Wallet`), 2) **Operations (Operacje)** – konkretne procesy wspierane aktualnie na bazie potencjału (np. proces zakupów, proces reklamacji), które **nie dziedziczą** po klasach z *Capability*, lecz wywołują ich metody przez **kompozycję** w odpowiedniej kolejności i z odpowiednimi parametrami, 3) **Policy (Polityki)** – bezstanowe transformaty będące technicznymi **domknięciami operacji**, dostrajające ich działanie (np. sposoby liczenia rabatu lub rozpatrywania reklamacji), 4) **Decision Support (Wsparcie decyzyjne)** – mechanizmy analityczne będące **transformatami produkującymi transformaty polityk** (np. automatyczny dobór polityki rabatu lub reklamacji na korzyść klienta bądź właściciela systemu).

4. **W jaki sposób 5 podstawowych klas problemów technicznych z `M07L02–M07L06` (CRUD, Prezentacja, Transformacja, Integracja, Rywalizacja o zasoby) mapuje się na piętra metamodeli z `M07L07`?**
   - **Odpowiedź:** Metamodele są nadrzędnym stelażem układającym klasy problemów według tempa zmian: **Rywalizacja o zasoby (Agregaty)**, **Integracja (Orkiestracja/Saga)**, **stabilne Transformaty** oraz inwentarzowe **CRUD-y** budują niższe, stabilne piętra (**Logikę stabilną / Capability / Operations / Operational Level**). Z kolei najbardziej zmienne piętra wyższe — **Domknięcia / Policy** oraz **Wybór domknięcia / Decision Support / Knowledge Level** — są realizowane odpowiednio przez **bezstanowe Transformaty (i złożenia transformat)** oraz **Transformaty wyższego rzędu produkujące inne transformaty** (wspierane ewentualnie przez konfiguracyjny CRUD szablonów wiedzy), podczas gdy **Prezentacja** tworzy przekrojowe Read Modele nad źródłami prawdy.

5. **Dlaczego autorzy podkreślają, że w `SmartSchedule` clue biznesu stanowią bezstanowe transformaty, i jak wiąże się to z zasadą *„jak chcesz skalować, unikaj stanu”*?**
   - **Odpowiedź:** Najważniejsza wartość biznesowa `SmartSchedule` (zrównoleglanie grafu etapów w `Sorter`, optymalizacja plecakowa w `Optimization` oraz symulacje w `Simulation`) została wydestylowana do całkowicie **bezstanowych transformat** (przyjmujących dane i zwracających wynik), natomiast stan wymagający ochrony spójności przed współbieżnymi wątkami skumulowano wyłącznie w nielicznych **jądrach spójności** (`Allocation`, `Availability`) oraz prostych notatkach CRUD (`Planning`, `Cashflow`, `Resources`). Dzięki uniknięciu rozsmarowania stanu po całym systemie kluczowe moduły obliczeniowe można skalować horyzontalnie poprzez zwykłe dokładanie kolejnych bezstanowych instancji.

6. **Do jakich klas problemów technicznych należą moduły `Risk` oraz `Planning` (wraz z harmonogramem `Schedule`) w `SmartSchedule`?**
   - **Odpowiedź:** Moduł **`Risk`** rozwiązuje problem **Integracji** (posiada pod spodem techniczną notatkę zapamiętującą ostatni stan procesu na wypadek awarii, ale nie oznaczamy jej na mapie modeli, ponieważ jest to wyłącznie detal techniczny integratora). Moduł **`Planning`** jest natomiast **CRUD-em (notatką)**, w którym zapisujemy wyniki pracy innych modeli — w szczególności harmonogram (**`Schedule`**) powstaje jako **złożenie kilku transformat**: bierze kolejność etapów ze zrównoleglenia (`Sorter`, który mówi *w jakiej kolejności*, ale nie *kiedy dokładnie*) oraz odpytuje dostępność (`Availability`), a ostateczny wynik zapisuje do CRUD-a w `Planningu`.

7. **Czym jest „mapa świadomości sytuacyjnej” powstająca po przypisaniu klas problemów do kontekstów i dlaczego dekorator `@registry.mapped_as_dataclass()` w `ProjectAllocations` nie łamie zasad DDD?**
   - **Odpowiedź:** **Mapa świadomości sytuacyjnej** to uporządkowana mapa modeli z przypisanymi klasami problemów technicznych, która pozwala świadomie zaplanować dobór zespołów i ich kompetencji, strategie testowania poszczególnych modułów, kolejność oraz niezależność prac, a także decyzje o tym, który moduł można bezpiecznie outsourcować. Z kolei dekorator `@registry.mapped_as_dataclass()` w `ProjectAllocations` jest pragmatycznym kompromisem, który nie psuje modelu domenowego, ponieważ cały agregat jest zapisywany jako **pojedynczy dokument JSON** za pomocą generycznego typu `AsJSON[T]` (opartego na `pydantic.TypeAdapter`) bez żadnych relacji ORM (`relationship`), leniwego ładowania czy adnotacji wewnątrz niemutowalnych Value Objectów (`Allocations`, `Demands`, `TimeSlot`).
