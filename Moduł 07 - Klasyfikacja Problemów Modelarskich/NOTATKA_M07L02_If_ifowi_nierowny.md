# Moduł 07, Lekcja 02: If ifowi nierówny

> **Powiązane materiały:**
> - Mapa całego szkolenia: [`../DD_DomainDrivers_mapa.png`](../DD_DomainDrivers_mapa.png)
> - Prezentacja M07L02: [`DD_M07L02_prezentacja.pdf`](./DD_M07L02_prezentacja.pdf)
> - Transkrypcja PDF M07L02: [`DD_M07L02_transkrypcja.pdf`](./DD_M07L02_transkrypcja.pdf)
> - Transkrypcja zbiorcza M07L02: [`DD_M07_transkrypcje.md`](./DD_M07_transkrypcje.md#L23-L70)
> - Nagranie audio M07L02: [`DD_M07L02.mp3`](./DD_M07L02.mp3)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji

Lekcja **M07L02** otwiera właściwą część **Modułu 07 (*Klasyfikacja Problemów Modelarskich*)**, który stanowi pomost między strategicznym DDD (odkrywaniem i mapowaniem granic kontekstów) a **taktycznym DDD** (doborem elementów konstrukcyjnych / *building blocks* wewnątrz poszczególnych kontekstów).

Jej centralna teza brzmi: **„if ifowi nierówny”** — pozornie podobne instrukcje warunkowe i fragmenty kodu w jednym żądaniu backendowym realizują fundamentalnie różne **klasy odpowiedzialności (rodzaje logiki)**. Zanim dobierzemy wzorce taktyczne (agregat, sagę, repozytorium, *transaction script* czy czyste funkcje transformacji), musimy nauczyć się **rozróżniać klasy problemów** na podstawie driverów architektonicznych i nie mieszać wielu rodzajów logiki w jednej klasie.

> [!IMPORTANT]
> **Kluczowa zasada na cały Moduł 07 (*Responsibility-Driven Design*):**
> Tworząc klasę, określasz jej rolę — czyli **jaki jeden rodzaj logiki** w niej zawrzesz. **Tylko jeden rodzaj logiki w jednej klasie.**

---

## 2. Scenka otwierająca (Code Review) i antywzorzec dekompozycji funkcjonalnej

### Himalaje programistyczne Mariana vs naiwny refaktoring Brajana
W scence otwierającej Brajan robi code review „ośmiotysięcznika” Mariana — gigantycznej metody (w skrajnym przypadku z przeszłości Mariana „zamulającej IntelliJ’a aż do przejścia na Vima”), w której w jednym miejscu wymieszano wszystko:
- walidację syntaktyczną i biznesową,
- odtworzenie stanu procesu i wybór logiki na podstawie tego stanu,
- integrację z innymi usługami,
- pobranie i modyfikację obiektów dziedzinowych, emisję zdarzeń i zapis CRUD-em „pobocznych śmieci”,
- naiwną logikę wyboru kolejnego ekranu, pobranie danych, wybór transformacji na podstawie innych reguł i odczyt preferencji prezentacyjnych użytkownika,
- a dodatkowo (jak zauważa Marian): inkrementację wersji na bazie, procedury odpalane z triggerów bazodanowych i aspekty Springa.

Gdy Brajan protestuje (*„Ile to będzie przypadków testowych? Wszystko powinno być w osobnych klasach, żeby móc to wymieniać i reużywać”*), Marian odpowiada dwiema typowymi wymówkami — w tym jedną zaskakująco celną krytyką naiwnego OOP:
1. *„Jak chcesz testować poszczególne kroki, zrób je w publicznych metodach”* (łamanie enkapsulacji).
2. **Celna riposta Mariana:** *„Co ci po tych osobnych klasach? I tak każda metoda przyjmuje w parametrze obiekt typu `Project`! Nie reużyjesz tego, a jak cokolwiek chcesz zmienić, to i tak wszędzie musisz zmieniać — tylko bezsensownie podzieliłeś kodzik na osobne pliki.”*

### Definicja antywzorca
> **Dekompozycja funkcjonalna** — antywzorzec w programowaniu obiektowym polegający na **modelowaniu proceduralnym** i zastosowaniu klas wyłącznie jako **kontenerów (worków) na kod podprocedur**.

Samo pocięcie wielkiej metody na osobne pliki/klasy (np. `ProjectStep1Service`, `ProjectStep2Service`), z których każda operuje na tym samym grubym obiekcie `Project`, nie daje ani enkapsulacji, ani reużywalności, ani izolacji zmian. Prawdziwy podział musi przebiegać wzdłuż **rodzajów logiki (klas problemów)**, a nie przypadkowych kroków procedury.

---

## 3. Anatomia jednego żądania backendowego — 8 rodzajów logiki (slajdy 5–14)

Niezależnie od tego, czy obsługujemy wywołanie serwisu (zdalne czy lokalne), komendę, zdarzenie czy żądanie REST — po pominięciu technikaliów dostarczanych przez frameworki (np. uwierzytelniania i autoryzacji) — w typowym żądaniu biznesowym możemy wyróżnić **sumę 8 powtarzalnych rodzajów logiki** (nie każdy przypadek zawiera je wszystkie):

```mermaid
flowchart TD
    REQ["Request"] --> SYN["1. Walidacja syntaktyczna<br/>(format, zakres)"]
    SYN --> PROC["2. Logika aplikacyjna / Stan procesu<br/>(odtworzenie stanu postępu procesu)"]
    PROC --> INT1["3. Integracja z innymi usługami<br/>(przepakowanie / wybór usługi,<br/>bez zmian stanu)"]
    PROC --> BIZ["4. Walidacja biznesowa<br/>(dane wejściowe vs stan systemu z DB)"]
    BIZ --> DOM["5. Logika domenowa / Zmiana danych<br/>(niezmienniki — reguły spójności zmiany)"]
    DOM --> TX["6. Zapis (TX) i reguły ograniczeń danych<br/>(reguły spójności danych, np. unikalność loginu)"]
    TX --> DB[("Baza danych")]
    DB --> PROC
    DB --> BIZ
    DB --> DOM
    DB --> TRANS["7. Odczyt i transformacja danych<br/>(reguły transformacji, przeliczenia)"]
    TRANS --> INT2["Integracja z innymi usługami<br/>(bez zmian stanu)"]
    TRANS --> NEXT["8. Sterowanie procesem / Kolejny krok<br/>(choreografia / orkiestracja, widoki, HATEOAS)"]
```

| Nr | Rodzaj logiki | Na czym polega? | Ważne niuanse i pułapki |
| :-: | :--- | :--- | :--- |
| **1** | **Walidacja syntaktyczna** | Sprawdzenie poprawności formatu i zakresu samych danych wejściowych (np. czy data ma poprawny format i mieści się w dozwolonym zakresie). | Zwykle realizowana deklaratywnie przez frameworki — nie wymaga odczytu stanu systemu z bazy. |
| **2** | **Stan procesu** *(Logika aplikacyjna — krok procesu)* | Odtworzenie, na jakim etapie procesu znajduje się użytkownik, i wybór dalszej ścieżki logiki w zależności od tego kroku. | **Koszyk na zakupy** bywa stanem procesu i **nie musi być obiektem dziedziny biznesowej**; czasem stan to tylko numer/nazwa kroku; a czasem ta warstwa jest **zbędna**, bo konkretny endpoint definiuje krok (proces bezstanowy). |
| **3** | **Integracja z innymi usługami** | Przepakowanie danych z jednej usługi do drugiej, czasem z logiką wyboru usługi lub sposobu przepakowania. | W niektórych systemach to **jedyny** potrzebny rodzaj logiki. Przez „przepakowanie” rozumiemy wyłącznie **zmianę reprezentacji**, **bez dodatkowych zmian stanu** (zmiana stanu to już inna klasa problemu). |
| **4** | **Walidacja biznesowa** | Sprawdzenie warunków, do których nie wystarczają same dane z formularza — **konfrontacja danych wejściowych ze stanem systemu** (zwykle pobranym z bazy danych). | Odrębna od walidacji syntaktycznej (wymaga kontekstu/stanu systemu) i odrębna od niezmienników chroniących samą mutację stanu. |
| **5** | **Logika domenowa i niezmienniki** *(Reguły spójności zmiany)* | Zmiana stanu systemu pod kontrolą **niezmienników** — reguł dziedzinowych, które muszą pozostać prawdziwe przy każdej zmianie stanu. | To tutaj wchodzi **taktyczne DDD** (np. Agregat, Encja/VO, Event Domenowy). **Nie wolno mylić niezmienników** z walidacją syntaktyczną, biznesową czy ograniczeniami bazy danych. |
| **6** | **Zapis i reguły ograniczeń danych** *(TX — Reguły spójności danych)* | Utrwalenie zmian w bazie oraz pilnowanie ograniczeń zbiorowych/integralnościowych, np. **dwóch użytkowników nie może mieć takiego samego loginu**. | Ograniczenia na poziomie zbioru danych (np. unikalność w tabeli) to inna klasa problemu niż lokalny niezmiennik pojedynczego agregatu. |
| **7** | **Odczyt i transformacja danych do odpowiedzi** *(Reguły transformacji)* | Pobranie danych **bez zmiany stanu systemu**, zmiana ich struktury lub wykonanie dodatkowych przeliczeń pod odpowiedź. | Może wymagać integracji z zewnętrznymi usługami w celu przeliczeń (wciąż bez mutowania naszego stanu). |
| **8** | **Sterowanie procesem** *(Kolejny krok: choreografia / orkiestracja)* | Wskazanie kolejnego widoku do wyświetlenia lub zbudowanie dokumentu **HATEOAS** z linkami do kolejnych sensownych komend. | Czasem decyzja o kolejnym kroku zapada **wcześniej**, ponieważ od niej zależy, jakie dane trzeba pobrać do odpowiedzi. |

---

## 4. Elementy konstrukcyjne (Building Blocks) i 4 drivery architektoniczne (slajd 16)

Do każdego rodzaju logiki dobieramy adekwatny element konstrukcyjny (*building block*), zamiast wrzucać wszystko do jednego worka:

| Obszar / Rodzaj logiki (slajd 16) | Przykładowe elementy konstrukcyjne (*Building Blocks*) |
| :--- | :--- |
| **Logika aplikacyjna / krok procesu / orkiestracja rozproszona** | `Serwis aplikacyjny`, `Command Handler`, `Controler RESTful post(command)`, `Event Procesowy`, **Saga / Process Manager** |
| **Zmiana danych (Reguły spójności zmiany / niezmienniki)** | **Agregat** (`Encja / VO`), `Transaction Script`, `Event Domenowy` |
| **Zapis (TX) / Reguły spójności danych** | `Repository` (+ mechanizmy spójności bazy danych) |
| **Transformacja danych (Reguły transformacji)** | `Funkcja -> VO` (*Logika składania funkcji*) |

### 4 drivery architektoniczne doboru building blocks
W Module 07 klasy problemów rozpoznajemy na podstawie informacji z analizy procesów oraz (tam gdzie to konieczne) z *Design Level*, kierując się **4 driverami architektonicznymi**:
1. **Skalowanie pracy** (możliwość równoległej pracy wielu osób bez wchodzenia sobie w drogę),
2. **Autonomia zespołów**,
3. **Autonomia modułów**,
4. **Racjonalna testowalność** (każdy rodzaj logiki wymaga innej strategii testowania — zamiast eksplozji kombinatorycznej testów w jednej wielkiej metodzie).

---

## 5. Krytyka redukcjonizmu (*„Panie, idź pan, u mnie wszystko jest funkcją”*)

W drugiej części lekcji autorzy rozprawiają się z popularnym w branży redukcjonizmem paradygmatycznym:
- *Paradygmat funkcyjny:* „Wszystko jest funkcją — nie potrzeba żadnych wzorców ani building blocks, wszystko jest w składni.”
- *Paradygmat proceduralny:* „Wszystko jest procedurą — mając wskaźnik do procedury jesteśmy niepowstrzymywalni.”
- *Paradygmat obiektowy (klasowy):* „Wszystko jest klasą — wołamy metody i przekazujemy instancje klas.”
- *Assembler:* „Na poziomie krzemu wszystko to i tak operacja arytmetyczna na rejestrach i skok.”

### Kiedy redukcjonizm działa, a kiedy zawodzi?
- **Działa** w małym, prostym programie lub skrypcie pisanym przez jedną osobę — np. **skrypcie rozwiązującym równanie Rungego-Kutty IV rzędu**. Tam dosłowna składnia dowolnego języka w zupełności wystarcza.
- **Zawodzi katastrofalnie**, gdy nasz system staje się **sumą tysięcy elementów, z których każdy zmienia się w innym momencie w czasie z powodu innych wymagań biznesowych**. Wtedy „cwany skrypcik robiący w jednej linijce 10 rzeczy” sprawia, że po paru tygodniach nawet sam autor nie potrafi go bezpiecznie zmodyfikować.

---

## 6. Responsibility-Driven Design (Rebecca Wirfs-Brock) vs SRP z SOLID

Na zakończenie lekcji autorzy wskazują głębsze pryncypium wyłaniania elementów konstrukcyjnych opisane w książce **Rebeki Wirfs-Brock — *Responsibility-Driven Design* (RDD)**:
- **Główna idea RDD:** tworząc nową klasę, musisz jasno określić, **jaką rolę** będzie ona pełniła w systemie — czyli **jaki rodzaj logiki** w niej zawrzesz — i możesz zawrzeć **tylko jeden rodzaj logiki w jednej klasie**.
- **Dlaczego RDD sprawdza się dydaktycznie lepiej niż SRP (*Single Responsibility Principle*) z SOLID?**
  - Zasada SRP (*„jeden powód do zmiany”* / *„jeden aktor”*) bywa abstrakcyjna i trudna do jednoznacznego zastosowania przez programistów przy codziennym pisaniu kodu.
  - Zasada RDD (*„jedna rola = jeden rodzaj logiki w jednej klasie”*) **znacznie łatwiej i konkretniej przekłada się bezpośrednio na kod**.

---

## 7. Pigułka powtórkowa (5 kluczowych pytań i odpowiedzi)

1. **W scence otwierającej lekcję Brajan chce rozbić gigantyczną metodę Mariana („ośmiotysięcznik”) na osobne klasy, na co Marian ripostuje, że każda metoda i tak przyjmuje obiekt typu `Project`, więc nic się nie da reużyć, a zmiana i tak rozlewa się po wszystkich plikach. Jak nazywa się ten antywzorzec?**
   - **Odpowiedź:** **Dekompozycja funkcjonalna** — antywzorzec w programowaniu obiektowym polegający na modelowaniu proceduralnym i zastosowaniu klas wyłącznie jako kontenerów (worków) na kod podprocedur.

2. **Jak odróżnić od siebie cztery różne rodzaje sprawdzania reguł w jednym żądaniu backendowym („if ifowi nierówny”): walidację syntaktyczną, walidację biznesową, niezmienniki (reguły dziedzinowe) oraz reguły ograniczeń danych?**
   - **Odpowiedź:** **Walidacja syntaktyczna** sprawdza poprawność formatu i zakresu samych danych wejściowych (zwykle realizowana przez frameworki); **walidacja biznesowa** konfrontuje dane wejściowe ze stanem systemu (zwykle pobranym z bazy); **niezmienniki** to reguły dziedzinowe chronione podczas zmian stanu w logice domenowej (obszar taktycznego DDD, np. agregatu); natomiast **reguły ograniczeń danych** pilnują spójności przy zapisie na poziomie zbioru danych (np. dwóch użytkowników nie może mieć takiego samego loginu).

3. **Jakie są dwa nieoczywiste rozróżnienia dotyczące stanu procesu (np. koszyka na zakupy) oraz integracji z innymi usługami (przepakowywania danych)?**
   - **Odpowiedź:** **Stan procesu** (np. koszyk na zakupy albo numer/nazwa kroku) **nie musi być obiektem dziedziny biznesowej**, a czasem ten poziom logiki jest w ogóle zbędny, bo sam endpoint definiuje krok procesu. Natomiast przez **integrację / przepakowanie danych** rozumiemy czystą **zmianę reprezentacji** (ewentualnie z logiką wyboru usługi lub sposobu przepakowania), **bez dodatkowych zmian stanu** — w niektórych systemach jest to jedyny potrzebny rodzaj logiki.

4. **Na podstawie jakich czterech driverów architektonicznych dobieramy elementy konstrukcyjne (*building blocks*) oraz kiedy redukcjonizm (*„u mnie wszystko jest funkcją / procedurą / klasą”*) przestaje działać?**
   - **Odpowiedź:** Cztery drivery to: **skalowanie pracy, autonomia zespołów, autonomia modułów i racjonalna testowalność**. Sama składnia języka wystarcza w małym, prostym skrypcie (np. rozwiązującym równanie Rungego-Kutty IV rzędu), ale przestaje działać, gdy system staje się **sumą tysięcy elementów zmieniających się w różnym momencie w czasie z powodu innych wymagań biznesowych** — bez wyraźnych ról i klocków konstrukcyjnych nawet autor po paru tygodniach nie jest w stanie bezpiecznie go zmodyfikować.

5. **Na czym polega główna idea *Responsibility-Driven Design* (Rebeki Wirfs-Brock) i dlaczego zdaniem autorów dydaktycznie sprawdza się lepiej niż zasada *Single Responsibility Principle* (SRP) z SOLID?**
   - **Odpowiedź:** Idea **RDD** polega na tym, że tworząc nową klasę, określasz konkretną **rolę**, jaką gra ona w systemie — czyli **jaki rodzaj logiki** w niej zawrzesz — i możesz zawrzeć **tylko jeden rodzaj logiki w jednej klasie**. Zdaniem autorów dydaktycznie sprawdza się lepiej niż SRP z SOLID, ponieważ znacznie łatwiej i konkretniej przekłada się bezpośrednio na kod.
