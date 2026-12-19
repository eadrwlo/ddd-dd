# GRASP — Skondensowane Notatki Projektowe

> **Źródło kanoniczne:** Craig Larman, *Applying UML and Patterns* (3rd ed.), rozdz. 17 i 25  
> **Szacowany czas czytania:** ~12 min

## TL;DR

**GRASP** (*General Responsibility Assignment Software Patterns*) to nie katalog nowych wynalazków, lecz systemowy zestaw **9 heurystyk** uczących, jak świadomie przypisywać odpowiedzialności klasom w podejściu **Responsibility-Driven Design (RDD)** — czyli myśleniu o obiektach przez pryzmat ról, kontraktów i współpracy, a nie worków na dane.

Larman dzieli odpowiedzialności obiektu na dwie kategorie:
- **Knowing (wiedza):** prywatne dane, powiązane obiekty oraz wartości, które obiekt potrafi wyliczyć (mapuje się na atrybuty i asocjacje).
- **Doing (działanie):** samodzielne obliczenie lub tworzenie obiektów, inicjowanie akcji w innych obiektach oraz ich koordynowanie (mapuje się na metody i współpracę).

Poniższe 9 wzorców układa się w trzy warstwy: **zasady ewaluacyjne** (*Low Coupling*, *High Cohesion*), które pełnią rolę kompasu; **wzorce podstawowe** (*Information Expert*, *Creator*, *Controller*), które startują modelowanie; oraz **wzorce zmienności i odsprzęgania** (*Polymorphism*, *Pure Fabrication*, *Indirection*, *Protected Variations*), które chronią architekturę przed zmianą.

---

## Mapa zależności 9 wzorców GRASP

```mermaid
flowchart TD
    subgraph EVAL["Grupa A: Zasady ewaluacyjne (kompas projektowy)"]
        LC["Low Coupling (Niskie sprzężenie)"]
        HC["High Cohesion (Wysoka spójność)"]
    end

    subgraph CORE["Grupa B: Podstawowe przypisywanie odpowiedzialności"]
        IE["Information Expert"]
        CR["Creator (reguły B1-B4)"]
        CT["Controller (Facade / Use-Case)"]
    end

    subgraph VAR["Grupa C: Zmienność i odsprzęganie"]
        PV["Protected Variations"]
        PM["Polymorphism"]
        PF["Pure Fabrication"]
        ID["Indirection"]
    end

    HC -. "ocenia i koryguje" .-> CORE
    LC -. "ocenia i koryguje" .-> CORE
    HC -. "wymusza wydzielenie" .-> PF
    LC -. "wymusza" .-> ID
    LC -. "wspiera" .-> PV
    IE -->|"gdy brakuje spójności lub czystości"| PF
    CT -. "szczególny przypadek" .-> ID
    PM -->|"realizuje"| PV
    ID -->|"realizuje"| PV
    PF -->|"umożliwia"| ID
    HC -. "wspiera jako efekt uboczny" .-> LC
```

---

## Grupa A — Zasady ewaluacyjne (kompas projektowy)

Te dwie zasady **nie wskazują konkretnej klasy** — służą do ciągłej oceny decyzji podejmowanych przez pozostałe wzorce i wyzwalają refaktoryzację.

### 1. Low Coupling (Niskie sprzężenie)

- **Problem:** Jak ograniczyć zależności między elementami, zmniejszyć efekt domina przy zmianach i ułatwić ponowne użycie klas?
- **Rozwiązanie (zasada Larmana):** Przypisuj odpowiedzialności tak, aby sprzężenie pozostało niskie; używaj tej zasady jako stałego filtra przy wyborze między alternatywami.
- **Mini-przykład w Pythonie:**

```python
from typing import Protocol

class PriceSource(Protocol):
    def unit_price(self, sku: str) -> float: ...

class LineItem:
    def __init__(self, sku: str, qty: int, prices: PriceSource) -> None:
        self.sku, self.qty, self._prices = sku, qty, prices

    def subtotal(self) -> float:
        return self.qty * self._prices.unit_price(self.sku)
```

- **Kompromis / Trade-off:**
  - *Wybieraj swoje bitwy:* sprzężenie ze stabilnymi elementami (biblioteka standardowa, proste typy wartościowe) jest bezpieczne — groźne jest sprzężenie z elementami **niestabilnymi i zmiennymi**.
  - Ślepe dążenie do minimalnego sprzężenia poprzez nadmiar warstw pośrednich rozbija kod na trudny do śledzenia labirynt.
- **Częsta pułapka / Mit:** Traktowanie *Low Coupling* jako liczenia importów i owijania stabilnych klas w zbędne interfejsy — zamiast realnej redukcji ryzyka zmiany.

### 2. High Cohesion (Wysoka spójność)

- **Problem:** Jak utrzymać klasy skupione, zrozumiałe i zarządzalne, przy okazji naturalnie wspierając *Low Coupling*?
- **Rozwiązanie (zasada Larmana):** Przypisuj odpowiedzialności tak, aby spójność pozostała wysoka. Larman wyróżnia 4 poziomy: *Very Low* (wiele niepowiązanych obszarów), *Low* (zbyt ciężka robota solo w jednym obszarze), *Moderate* (kilka luźno powiązanych zadań) i *High* (umiarkowane zadania w jednym obszarze + współpraca z innymi obiektami).
- **Mini-przykład w Pythonie:**

```python
class OrderPricing:
    def __init__(self, items: list[LineItem], discount_rate: float) -> None:
        self._items = items
        self._discount_rate = discount_rate

    def net_total(self) -> float:
        gross = sum(item.subtotal() for item in self._items)
        return round(gross * (1 - self._discount_rate), 2)
```

- **Kompromis / Trade-off:**
  - Niska spójność i wysokie sprzężenie niemal zawsze idą w parze — klasa robiąca za dużo musi zależeć od zbyt wielu współpracowników.
  - Nadmiarowa fragmentacja (*classitis*) pogarsza czytelność i podbija sprzężenie; wyjątkiem bywają gruboziarniste fasady zdalne ograniczające koszt wywołań sieciowych.
- **Częsta pułapka / Mit:** Utożsamianie krótkiego pliku z wysoką spójnością — 60-linijkowa klasa mieszająca SQL, podatki i HTTP ma *Very Low Cohesion*, a 250-linijkowy spójny algorytm ma wysoką.

---

## Grupa B — Podstawowe wzorce przypisywania odpowiedzialności

Odpowiadają na trzy pierwsze pytania modelowania obiektowego: *kto to wie/liczy*, *kto to tworzy* oraz *kto przechwytuje zdarzenie systemowe*.

### 3. Information Expert (Ekspert informacyjny)

- **Problem:** Jaka jest podstawowa zasada przypisywania odpowiedzialności obiektom w modelu domenowym?
- **Rozwiązanie (zasada Larmana):** Przypisz odpowiedzialność **ekspertowi informacyjnemu** — klasie, która posiada informacje niezbędne do jej wykonania. Gdy wiedza jest rozproszona, współpracują **częściowi eksperci** (*partial experts*) przez delegację.
- **Mini-przykład w Pythonie:**

```python
class Sale:
    def __init__(self, lines: list[LineItem]) -> None:
        self._lines = lines

    def total(self) -> float:
        # Sale deleguje wyliczenie pozycji do częściowych ekspertów.
        return sum(line.subtotal() for line in self._lines)
```

- **Kompromis / Trade-off:**
  - Chroni hermetyzację i naturalnie wspiera *High Cohesion* oraz *Low Coupling* dla logiki domenowej operującej na własnym stanie.
  - Załamuje się przy zadaniach przekrojowych i technicznych (zapis do bazy, logowanie, eksport PDF), gdzie wypycha w stronę *Pure Fabrication*.
- **Częsta pułapka / Mit:** Ślepe dokładanie SQL-a lub serializacji do encji tylko dlatego, że trzyma pola — albo pakowanie cudzych danych w jedną klasę, żeby mieć „100% informacji” zamiast delegować.

### 4. Creator (Twórca)

- **Problem:** Kto powinien odpowiadać za utworzenie nowej instancji klasy `A`?
- **Rozwiązanie (zasada Larmana):** Przypisz klasie `B` tworzenie obiektów `A`, jeśli spełniony jest jeden lub więcej warunków (im więcej, tym lepiej):
  - **B1:** `B` zawiera lub kompozycyjnie agreguje `A`.
  - **B2:** `B` rejestruje (*records*) `A`.
  - **B3:** `B` blisko używa (*closely uses*) `A`.
  - **B4:** `B` posiada dane inicjalizujące dla `A` (jest tu *Information Expertem*).
  - **Reguła rozstrzygająca:** gdy pasuje kilka klas, preferuj tę, która **agreguje lub zawiera `A` (B1)**. *(W 3. wydaniu Larman łączy „zawiera” i „agreguje” w jeden punkt B1, więc lista ma 4 reguły.)*
- **Mini-przykład w Pythonie:**

```python
class Order:
    def __init__(self) -> None:
        self._lines: list[LineItem] = []

    def add_line(self, sku: str, qty: int, prices: PriceSource) -> None:
        # Order agreguje (B1) i rejestruje (B2) pozycje zamówienia.
        self._lines.append(LineItem(sku, qty, prices))
```

- **Kompromis / Trade-off:**
  - Prowadzi tworzenie ku klasom, które i tak znają `A`, utrzymując *Low Coupling* i jasną własność cyklu życia.
  - Gdy konstrukcja wymaga logiki warunkowej, wyboru podtypu lub złożonej konfiguracji, *Creator* ustępuje fabryce (*Pure Fabrication* + *Protected Variations*).
- **Częsta pułapka / Mit:** Traktowanie `B4` (sam fakt posiadania surowych parametrów przez kontroler) na równi z `B1` — skutkiem jest konstruowanie encji potomnych poza agregatem właścicielskim.

### 5. Controller (Kontroler)

- **Problem:** Jaki pierwszy obiekt **poza warstwą UI** powinien odbierać i koordynować operację systemową?
- **Rozwiązanie (zasada Larmana):** Wybierz jeden z dwóch wariantów:
  - **Facade Controller:** reprezentuje cały system, urządzenie lub duży podsystem — dobry, gdy operacji systemowych jest niewiele.
  - **Use-Case / Session Controller:** reprezentuje konkretny przypadek użycia lub sesję (np. `CheckoutHandler`, `RegisterSaleSession`) — wybieraj go, gdy fasada zaczyna puchnąć i tracić *High Cohesion*.
- **Mini-przykład w Pythonie:**

```python
class CheckoutHandler:  # Use-Case Controller (poza warstwą UI/HTTP)
    def __init__(self, repo: OrderRepository, prices: PriceSource) -> None:
        self._repo, self._prices = repo, prices

    def add_item(self, order_id: str, sku: str, qty: int) -> float:
        order = self._repo.get(order_id)
        order.add_line(sku, qty, self._prices)
        self._repo.save(order)
        return order.total()
```

- **Kompromis / Trade-off:**
  - Oddziela UI od logiki domenowej (*Low Coupling*), ułatwia testy bez interfejsu i ponowne użycie z różnych kanałów (web, CLI, kolejka).
  - Jest wyspecjalizowaną formą *Indirection* i *Protected Variations* — musi pozostać cienkim koordynatorem, delegującym reguły do *Information Experts*.
- **Częsta pułapka / Mit:** Utożsamianie *GRASP Controller* z **kontrolerem HTTP/MVC** (np. Django view, FastAPI router, Spring `@RestController`). Kontroler HTTP żyje *w warstwie transportu* (parsuje JSON, zwraca statusy). Odpowiednikiem *GRASP Controller* jest **Application Service / Use-Case Handler**, a jego patologią jest *Bloated Controller* liczący logikę biznesową samodzielnie.

---

## Grupa C — Wzorce zmienności i odsprzęgania

Wkraczają wtedy, gdy dosłowne stosowanie wzorców z Grupy B powoduje rozrost `if/else`, niską spójność albo podatność na zmiany.

### 6. Polymorphism (Polimorfizm)

- **Problem:** Jak obsługiwać warianty zachowań zależne od typu i tworzyć wymienne, wtykowe komponenty?
- **Rozwiązanie (zasada Larmana):** Gdy powiązane zachowania różnią się w zależności od typu, przypisz je operacjom polimorficznym na tych typach — zamiast sprawdzać typ warunkami `if/elif/switch`.
- **Mini-przykład w Pythonie:**

```python
class DiscountPolicy(Protocol):
    def apply(self, amount: float) -> float: ...

class VipDiscount:
    def apply(self, amount: float) -> float:
        return amount * 0.85

class CheckoutPricing:
    def final_price(self, amount: float, policy: DiscountPolicy) -> float:
        return policy.apply(amount)
```

- **Kompromis / Trade-off:**
  - Nowy wariant dodajesz nową klasą bez edycji wywołujących (zgodność z OCP), utrzymując *Low Coupling* i *High Cohesion*.
  - W Pythonie i współczesnym OOP preferuj kompozycję na bazie interfejsu (`Protocol`/ABC), a nie głębokie dziedziczenie bazowe.
- **Częsta pułapka / Mit:** Budowanie hierarchii polimorficznych dla stabilnego, jednorazowego warunku (*speculative future-proofing*) — dokładanie abstrakcji tam, gdzie nie ma realnego punktu zmienności.

### 7. Pure Fabrication (Czysty wymysł / Klasa sztuczna)

- **Problem:** Komu przypisać odpowiedzialność, gdy *Information Expert* psuje *High Cohesion* lub *Low Coupling*?
- **Rozwiązanie (zasada Larmana):** Stwórz sztuczną, ale **wysoce spójną** klasę nieistniejącą w domenie biznesowej (dekompozycja behawioralna zamiast reprezentacyjnej) — np. `OrderRepository`, `InvoicePdfExporter`, `AuditLogger`.
- **Mini-przykład w Pythonie:**

```python
class OrderRepository:  # nie jest pojęciem z domeny, lecz chroni encję Order
    def __init__(self, db_session: object) -> None:
        self._db = db_session

    def save(self, order: Order) -> None: ...
    def get(self, order_id: str) -> Order: ...
```

- **Kompromis / Trade-off:**
  - Ratuje encje domenowe przed technicznym bałaganem i maksymalizuje reużywalność infrastruktury.
  - Każda klasa sztuczna powiększa dystans poznawczy między kodem a językiem domeny (*representational gap*).
- **Częsta pułapka / Mit:** Nadmiarowe przenoszenie logiki domenowej do ogólnych `*Service` / `*Manager` (powstaje *Anemic Domain Model*) albo tworzenie niespójnych worków `CommonUtils` łamiących *High Cohesion*.

### 8. Indirection (Pośrednictwo)

- **Problem:** Jak uniknąć bezpośredniego sprzężenia dwóch lub więcej komponentów, by podnieść ich niezależność i ponowne użycie?
- **Rozwiązanie (zasada Larmana):** Przypisz odpowiedzialność obiektowi pośredniemu (np. adapter, fasada, mediator, proxy), który mediuje między komponentami — nie wymaga on nawet istnienia wielu implementacji polimorficznych.
- **Mini-przykład w Pythonie:**

```python
class PaymentGatewayAdapter:  # pośrednik między domeną a kruchym SDK Stripe
    def __init__(self, sdk: ExternalStripeClient) -> None:
        self._sdk = sdk

    def charge(self, order_id: str, cents: int) -> str:
        return self._sdk.create_intent(amount=cents, metadata={"order": order_id})
```

- **Kompromis / Trade-off:**
  - Skutecznie odcina zmiany po jednej stronie od drugiej i umożliwia stosowanie *Protected Variations*; większość pośredników jest jednocześnie *Pure Fabrication*.
  - Pamiętaj o maksymie Davida Wheelera: każdy problem da się rozwiązać kolejnym poziomem pośrednictwa — oprócz problemu zbyt wielu poziomów pośrednictwa.
- **Częsta pułapka / Mit:** Ceremonialne warstwy przelotowe 1:1 (`FooService -> FooManager -> FooImpl`) między stabilnymi klasami wewnętrznymi — zero izolacji, podwójny koszt nawigacji.

### 9. Protected Variations (Ochrona przed zmiennością)

- **Problem:** Jak projektować obiekty i podsystemy, aby zmiany lub niestabilność jednych elementów nie rozlewały się na inne?
- **Rozwiązanie (zasada Larmana):** Zidentyfikuj punkty zmienności i otocz je stabilnym „interfejsem” — w **najszerszym sensie** tego słowa (hermetyzacja, protokół API, konfiguracja, schemat danych, nie tylko słowo kluczowe `interface`). Larman rozróżnia:
  - **Variation points:** warianty **już istnieją** w bieżących wymaganiach (np. kilku operatorów płatności).
  - **Evolution points:** zmiany **przewidywane** w przyszłości (np. potencjalna migracja chmury).
- **Mini-przykład w Pythonie:**

```python
class TaxCalculator(Protocol):  # stabilna granica dla istniejących wariantów
    def tax_for(self, net: float, country: str) -> float: ...

def checkout_gross(net: float, country: str, tax: TaxCalculator) -> float:
    return round(net + tax.tax_for(net, country), 2)
```

- **Kompromis / Trade-off:**
  - **Meta-zasada:** niemal wszystkie inne wzorce (*Polymorphism*, *Indirection*, *OCP*, *Law of Demeter*, *Information Hiding*) są mechanizmami lub realizacjami *Protected Variations*. W przeciwieństwie do *Polymorphism* (konkretny mechanizm rozsyłania po typie) i *Information Hiding* (ukrywanie szczegółów implementacji wewnątrz modułu), PV określa **cel architektoniczny**: stabilną barierę wokół niestabilności.
  - **Ostrzeżenie przed projektowaniem spekulacyjnym:** chroń realne *variation points* oraz kosztowne, prawdopodobne *evolution points*. Owijanie każdej klasy „na wszelki wypadek” narusza YAGNI i generuje zbędną złożoność.
- **Częsta pułapka / Mit:** Równanie PV z dodawaniem interfejsu `IFoo` do pojedynczej stabilnej klasy `FooImpl` — zamiast chronić rzeczywistą oś zmiany.

---

## Ściągawka decyzyjna (9 wzorców w jednej tabeli)

| Sygnał / Pytanie | Wzorzec GRASP | Kiedy uważać (Pułapka) |
| :--- | :--- | :--- |
| Czy ta decyzja zmniejsza wpływ zmian z niestabilnych zależności? | **Low Coupling** | Nie licz ślepo importów i nie izoluj stabilnych typów |
| Czy ta klasa nie robi zbyt wielu różnych rzeczy naraz? | **High Cohesion** | Mała klasa ≠ spójna; unikaj *classitis* |
| Kto ma dane potrzebne do wykonania tej operacji domenowej? | **Information Expert** | Nie wrzucaj tu SQL/I/O ani nie kopiuj cudzego stanu |
| Kto powinien utworzyć nową instancję klasy `A`? | **Creator** | Nie stawiaj `B4` ponad agregację `B1`; złożone fabrykowanie przenieś |
| Kto pierwszy poza UI odbiera i koordynuje przypadek użycia? | **Controller** | To nie kontroler HTTP/MVC; pilnuj, by nie spuchł logiką |
| Zaczyna się powtarzać `if/elif/switch` po typie obiektu | **Polymorphism** | Nie twórz hierarchii dla stabilnego, pojedynczego przypadku |
| Zadanie nie pasuje do domeny, ale psuje spójność encji | **Pure Fabrication** | Nie wyprowadzaj całej domeny do *Anemic Service* ani `Utils` |
| Dwie klasy znają się za blisko i utrudniają podmianę | **Indirection** | Unikaj pustych warstw przelotowych (`Service -> Manager -> Impl`) |
| W tym miejscu spodziewamy się częstych wariantów lub zmian | **Protected Variations** | Nie zabezpieczaj spekulacyjnych *evolution points* na zapas |

---

## Pigułka powtórkowa (6 pytań i odpowiedzi)

**1. Jaka jest różnica między *Pure Fabrication* a *Indirection*?**  
*Pure Fabrication* odpowiada na pytanie **„kim jest ta klasa?”** (sztuczna, nie-domenowa klasa chroniąca *High Cohesion*), natomiast *Indirection* odpowiada na pytanie **„jak ją wpiąć między dwie inne?”** (pośrednik eliminujący bezpośrednie sprzężenie). Często współwystępują (np. `PaymentGatewayAdapter` jest oboma), ale *Pure Fabrication* może być narzędziem bez pośredniczenia (np. parser), a *Indirection* może realizować także klasa domenowa.

**2. Dlaczego *GRASP Controller* to nie kontroler HTTP/MVC?**  
Kontroler HTTP/MVC siedzi *wewnątrz* warstwy transportu/prezentacji (tłumaczy żądania HTTP, nagłówki, statusy i DTO). *GRASP Controller* jest **pierwszym obiektem poza warstwą UI**, który odbiera operację systemową i deleguje ją do domeny — jego najbliższym odpowiednikiem w architekturze aplikacji jest *Application Service* albo *Use-Case Handler*.

**3. Jak rozstrzygnąć konflikt reguł *Creator* (`B1–B4`), gdy dwie klasy pasują?**  
Jeśli np. kontroler ma parametry inicjalizujące (`B4`), ale to `Order` zawiera i agreguje `LineItem` (`B1`), **wygrywa `B1`**. Posiadanie surowych danych jest najsłabszą przesłanką — własność cyklu życia ważniejsza jest niż kolejność odebrania argumentów. Gdy jednak tworzenie jest bardzo złożone lub polimorficzne, odpuść *Creator* na rzecz fabryki (*Pure Fabrication*).

**4. Czym różni się *Protected Variations* od *Polymorphism* oraz *Information Hiding*?**  
*Protected Variations* jest **meta-zasadą (celem)**: otoczeniem niestabilności stabilną granicą. *Polymorphism* to **jeden z mechanizmów** jej osiągania (podmiana zachowań po typie), a *Information Hiding* to inny (ukrywanie detali implementacji za stabilnym API). PV można wdrożyć także bez polimorfizmu — np. przez hermetyzację, konfigurację sterowaną danymi lub *Law of Demeter*.

**5. Jak wygląda napięcie między *Low Coupling* a *High Cohesion*?**  
Zwykle idą w parze: poprawa spójności zmniejsza liczbę zależności klasy. Napięcie pojawia się przy skrajnościach — nadmierne rozdrabnianie obiektów w imię „idealnego” *Low Coupling* i mikro-odpowiedzialności rozbija jeden spójny koncept na wiele małych klas (*classitis*), co paradoksalnie podnosi sprzężenie między nimi i koszt poznawczy.

**6. Kiedy *Information Expert* powinien ustąpić miejsca *Pure Fabrication*?**  
Wtedy, gdy obiekt domenowy posiada dane, ale żądana operacja nie należy do jego koncepcji biznesowej i obniżyłaby jego *High Cohesion* lub podbiła sprzężenie z infrastrukturą — klasyczne przykłady to zapis do bazy danych, wysyłka e-maili, formatowanie raportów czy logowanie audytowe.
