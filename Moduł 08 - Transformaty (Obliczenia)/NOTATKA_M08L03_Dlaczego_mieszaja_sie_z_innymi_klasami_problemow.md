# M08L03 – Transformacje – Dlaczego mieszają się z innymi klasami problemów?

- **Moduł:** 08 – Transformaty (Obliczenia) (`M08L03`)
- **Prezentacja:** [`DD_M08L03_prezentacja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2008%20-%20Transformaty%20(Obliczenia)/DD_M08L03_prezentacja.pdf)
- **Transkrypcja:** [`DD_M08L03_transkrypcja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2008%20-%20Transformaty%20(Obliczenia)/DD_M08L03_transkrypcja.pdf) / [`DD_M08_transkrypcje.md`](file:///home/user/Pulpit/My/DDD/Moduł%2008%20-%20Transformaty%20(Obliczenia)/DD_M08_transkrypcje.md)
- **Mapa szkolenia:** [`DD_DomainDrivers_mapa.png`](file:///home/user/Pulpit/My/DDD/DD_DomainDrivers_mapa.png)
- **Powiązany kod (`git checkout planning-facade`):** [`project.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project.py), [`planning_facade.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/planning_facade.py), [`stage_parallelization.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/stage_parallelization.py), [`schedule.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/schedule/schedule.py)

> **Główna myśl lekcji:** W prawdziwych projektach komercyjnych wymagania niemal nigdy nie podają czystych, odizolowanych transformat na tacy — niemal zawsze są one **splątane w jednym zdaniu z innymi klasami problemów** (zapisem notatki CRUD, procesem lub współbieżną rywalizacją o zasoby). Jeśli kod w kursie (`StageParallelization`, `SimulationFacade`) wydaje się „zbyt prosty, utopijny i skrojony pod wynik”, to nie dlatego, że problem był akademicki, lecz dlatego, że stanowi on **nagrodę za dobrze wykonaną analizę strategiczną i odplątanie obliczeń od stanu**. Myślenie **klasami problemów** (zamiast myślenia encjami i serwisami lub na ślepo stosowanymi wzorcami taktycznego DDD) pozwala za pomocą kilku celnych pytań o intencję, konsekwencje złamania reguły i współbieżność rozbić jedno sugestywne wymaganie na niezależne, łatwo testowalne elementy: **Transformatę**, **Notatnik (CRUD)** oraz **Start projektu**.

---

## 1. Dlaczego czyste transformaty wydają się „utopią” i skąd bierze się zarzut o „przykłady skrojone pod wynik”?

Po dwóch poprzednich lekcjach Modułu 08 — w których oglądaliśmy zamknięte w pamięci, niemutowalne i banalnie proste w testowaniu `Output-based` modele [`StageParallelization`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/stage_parallelization.py) oraz [`SimulationFacade`](file:///home/user/Pulpit/My/DDD/python/smartschedule/simulation/simulation_facade.py) — naturalną reakcją doświadczonego programisty jest sceptycyzm:

- *„Dobrze jest programować, nie myśląc o współdzielonym stanie, ORM-ie ani bazie danych — ale to utopia i marzenie!”*
- *„Tylko akademickie zadania domowe (napisanie kalkulatora albo całki po 10 zmiennych) tak wyglądają. W prawdziwych projektach wymagania są złożone, a niemal każdy wartościowy system zmienia stan!”*
- *„Wasz przykład jest skrojony pod wynik i odrealniony — dlatego kod tak ładnie wychodzi!”*

```mermaid
flowchart LR
    subgraph Illuzja["❌ Złudzenie sceptyka ('Realny projekt')"]
        R1["Surowe, nieprzeanalizowane wymaganie biznesowe"]
        R2["Kod mieszający w jednej klasie:<br/>• obliczenie grafu/reguł<br/>• zapis formularza w bazie (ORM)<br/>• blokowanie optymistyczne i zmianę statusu"]
        R3["Wniosek sceptyka:<br/>'Widzicie? Jest ciężko i boleśnie,<br/>więc to jest PRAWDZIWY świat!'"]
        R1 --> R2 --> R3
    end

    subgraph Prawda["✅ Rzeczywistość Domain Drivers ('Nagroda za analizę')"]
        D1["To samo surowe wymaganie biznesowe"]
        D2["Praca analityczna i strategiczna:<br/>Odplątanie klas problemów przed pisaniem kodu"]
        D3["Czysta, bezstanowa Transformata<br/>(StageParallelization / Simulation)<br/>+ osobny Notatnik CRUD (Project)<br/>+ osobny proces startu projektu"]
        D1 --> D2 --> D3
    end

    style Illuzja fill:#f8d7da,stroke:#dc3545,stroke-width:2px,color:#000
    style Prawda fill:#d4edda,stroke:#28a745,stroke-width:2px,color:#000
```

### Kluczowa diagnoza Sławka i Kuby
1. **W wymaganiach transformaty naprawdę rzadko występują w izolacji:** Masz rację, że biznes prawie nigdy nie przychodzi z wymaganiem: *„Poproszę czystą funkcję matematyczną bez efektów ubocznych”*.
2. **Skoro jednak wszystkie problemy sprowadzają się do kilku klas problemów** (*Transformaty*, *Prezentacja*, *Rywalizacja o zasoby*, *Integracja*, *CRUD*), to te transformaty **muszą** kryć się wewnątrz wymagań biznesowych.
3. **Odseparowanie ich to praca inżyniera i analityka:** Czasem odbywa się to na poziomie strategicznym (odkrywanie ukrytych kontekstów za pomocą heurystyk z Modułu 05), a czasem już wewnątrz jednego modułu na etapie projektowania lub implementacji (co potrafi wręcz ujawnić nową, nienazwaną wcześniej dziedzinę biznesową!).
4. **Prosty kod to nagroda, a nie oszustwo:** Kod `StageParallelization` i `Simulation` wydaje się „łatwy i odrealniony” **właśnie dlatego, że wcześniej wykonano świetną robotę w analizie strategicznej**, odwiązując graf i plecak od stanu bazy danych. Bez tej pracy kod mieszałby klasy problemów — co w oczach wielu programistów „urealniałoby” przykład, a w praktyce prowadziłoby do **przeładowania kognitywnego** i paraliżu utrzymaniowego.

---

## 2. Uwaga terminologiczna: „Transformata a obliczenie” (*„ale zawsze COŚ liczysz”* — slajdy 12–13)

W języku potocznym często nazywamy klasę problemu transformaty **obliczeniem**. Prowadzi to czasem do dwóch nieporozumień:
1. **Skojarzenie z banałem:** Słowo „obliczenie” kojarzy się z trywialnym kalkulatorem (`2 + 2`), przez co programiści lekceważą fakt, że ułożenie harmonogramu z zależności prawno-logicznych też jest obliczeniem.
2. **Zarzut „łapiącego za słówka architekta” (slajd 13):**
   > *„Przecież w komputerze **zawsze COŚ liczysz**! Na tym polega praca procesora. Zawsze też coś transformujesz, bo abstrakcyjne problemy biznesowe trzeba sprowadzić do zer i jedynek (bitów). Zatem każdy problem w IT to problem obliczeniowy!”*

**Odpowiedź Domain Drivers:** O **transformacji (transformacie)** mówimy w **dziedzinie modelowania biznesowego**, a nie w dziedzinie niskopoziomowej inżynierii komputerowej czy architektury procesora. W modelowaniu transformata to przeliczenie danych wejściowych na wyjściowe bez mutowania współdzielonego stanu biznesowego, o który rywalizują procesy.

---

## 3. Cztery powody, dlaczego nie dostrzegamy transformat w wymaganiach (Slajd 50)

Dlaczego jako inżynierowie bez trudu widzimy transformatę w zadaniu *„Oblicz RRSO pożyczki”*, a kompletnie ślepniemy, gdy dokładnie ta sama klasa problemu dotyczy *„Weryfikacji wykonalności harmonogramu projektu”*? Prezentacja (slajdy 17, 20, 22, 50) punktuje **4 główne bariery poznawcze**:

```mermaid
flowchart TD
    Root["🙈 Dlaczego nie widzimy transformat w wymaganiach?<br/>(Slajd 50)"]

    Root --> P1["1️⃣ Brak 'lokalności' danych<br/>Dane wejściowe nie przychodzą w jednym żądaniu,<br/>lecz są zbierane w czasie w 'notatniku' (CRUD)"]
    Root --> P2["2️⃣ Różnica między dziedziną a przeciwdziedziną<br/>Wejście i wyjście nie są liczbami (Liczby -> Liczba),<br/>lecz niejednorodnymi regułami i zakazami (Reguły -> Harmonogram)"]
    Root --> P3["3️⃣ Sugestywne wymagania<br/>Pisane językiem rzeczowników, relacji między polami,<br/>statusów i słów-wytrychów ('nie można')"]
    Root --> P4["4️⃣ Myślenie rozwiązaniem, a nie problemem<br/>Automatyczne sięganie po jedyne znane klocki:<br/>Encja+Serwis (Marian) lub Agregat+OptimisticLock (Brajan)"]

    style Root fill:#e8f4f8,stroke:#0066cc,stroke-width:2px,color:#000
    style P1 fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
    style P2 fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
    style P3 fill:#f8d7da,stroke:#dc3545,stroke-width:2px,color:#000
    style P4 fill:#f8d7da,stroke:#dc3545,stroke-width:2px,color:#000
```

### Powód 1: Brak „lokalności” danych (Slajd 17)
- **Gdy lokalność danych występuje (np. wyliczenie limitu kredytowego lub `RRSO calculate(...)` na slajdzie 16):**
  Wszystkie parametry potrzebne do wyliczenia są precyzyjnie zdefiniowane i wpadają naraz w jednym żądaniu od użytkownika, a na wyjściu natychmiast zwracamy wynik. Nikt przy zdrowych zmysłach nie miesza w jednej metodzie wyliczania RRSO ze sprawdzaniem salda konta bankowego i księgowaniem przelewu.
- **Gdy lokalności danych brakuje (np. harmonogram w `SmartSchedule`):**
  Dane wejściowe do transformaty **zbierane są w czasie** (a czasem dociągane z innych systemów). Planista dziś dodaje etapy, jutro reguły finansowania, pojutrze ograniczenia prawne, logiczne i wymagane zasoby. Ponieważ trwa to w czasie i wymaga zapisywania stanu pośredniego w bazie danych, inżynierowie mylą ten proces z problemem stanowym (rywalizacją o zasoby). Tymczasem ten stan zbierany w czasie to **zwykła notatka (CRUD)** — worek, do którego odkładamy cząstkowe dane, aż staną się one kompletnym wejściem do bezstanowej transformaty!

### Powód 2: Różnica pomiędzy dziedziną a przeciwdziedziną (Slajd 20)
- W wyliczaniu RRSO dziedzina (wejście) i przeciwdziedzina (wyjście) są jednorodne i intuicyjnie matematyczne:
  $$\text{Liczby (kwota, raty, prowizja)} \longrightarrow \text{Liczba (RRSO \%)}$$
  To natychmiast kieruje nasz umysł w stronę czystego obliczenia.
- W przypadku harmonogramu dziedzina i przeciwdziedzina należą do zupełnie innych światów pojęciowych, a między nimi pojawia się mnóstwo negatywnych sformułowań (*„nie może być”*, *„tego nie da się zrobić”*, *„jeśli jest taka reguła, to harmonogram nie może powstać”*):
  $$\text{Reguły prawne, finansowe, logiczne i zakazy} \longrightarrow \text{Ułożony w czasie Harmonogram (lub cykl)}$$

### Powód 3: Sugestywne wymagania (Slajd 22)
Wymagania spisywane przez analityków lub biznes prawie zawsze posługują się **strukturą rzeczowników** (*Projekt ma Harmonogram, Harmonogram ma Etapy, Projekt ma Typ i Status*), która podprogowo narzuca programiście strukturę tabel w bazie i relacji obiektowych.

### Powód 4: Myślenie rozwiązaniem, a nie problemem (Slajd 50)
Zamiast najpierw sklasyfikować problem (*Czy tu jest współbieżna rywalizacja? Czy to tylko sugestia/transformata?*), inżynierowie natychmiast tłumaczą rzeczowniki i czasowniki na jedyne znane sobie klocki konstrukcyjne ze swojego narzędziownika.

---

## 4. Ewolucja tego samego wymagania przez 3 poziomy (Slajdy 23–48)

Aby pokazać, jak sugestywne wymagania prowadzą do sklejania klas problemów, autorzy przedstawiają trzy scenki, w których **dokładnie ta sama potrzeba biznesowa** jest wyrażona na trzech poziomach dojrzałości.

---

### Poziom 1: „Język klingoński” — wymaganie jako procedura zmiany pól (Slajdy 23–28)

Na pierwszym poziomie Marian i Brajan dostają od biznesu wymaganie przypominające pseudokod:

> **Slajd 23 / 27:** *„W klasie `X`, jeśli pole `A` nie ma wartości `true`, a `B` nie ma wartości `4`, to nieodpalenie metody `Y` powinno zakończyć się porażką.”*

- **Reakcja Mariana:** *„Proste wymagania. Takie lubię najbardziej. Zero udziwnień — `if` w metodce klasy. Zrobione.”*
- **Reakcja Brajana:** *„Ja nie będę robił czegoś takiego bez User Story, bez Definition of Done!”* — po czym dostaje „zwinne” tłumaczenie tego samego absurdu (slajd 24–25):
  > **Naiwne User Story:** *„Jako użytkownik, chcę funkcję, która sprawdzi, że moja akcja kończy się porażką, jeśli niepoprawnie zmieniam pola `B` i `A`, po to aby zapewnić spójność w systemie.”*

#### Dlaczego biznes mówi „po klingońsku” i kiedy takie wymaganie MA sens?
1. **Wyuczona bezradność biznesu:** W wielu organizacjach tzw. biznes nauczył się mówić kolumnami z bazy, tabelami, polami i flagami (`true`/`false`), bo doświadczenie nauczyło ich, że gdy mówią o swoich celach biznesowych, IT nie rozumie, a gdy podyktują nazwy kolumn i `if`-a, to szybciej dostaną jakiekolwiek działające rozwiązanie. Z takiego opisu nie da się jednak odczytać, czy rozwiązujemy transformatę, czy walkę o zasoby — brakuje jakiegokolwiek kontekstu i peryferiów problemu.
2. **⚠️ Jedyny wyjątek, w którym relacja między polami JEST prawdziwym wymaganiem biznesowym:**
   Jest to sytuacja, w której naszym modelem jest **konkretna, sztywna i często regulowana zewnętrznie/prawnie struktura danych** — np. urzędowy formularz PDF, deklaracja podatkowa czy formalny wniosek kredytowy, do którego formatu musimy się bezwzględnie dostosować. Wtedy walidacja *„jeśli pole A w formularzu nie jest zaznaczone, a pole B nie wynosi 4, odrzuć wniosek”* stanowi rzeczywiste wymaganie biznesowe, a nie przedwczesne rozwiązanie.

---

### Poziom 2: Wymaganie pozornie biznesowe, ale pełne sugestywnych rzeczowników (Slajdy 28–35)

W drugiej scence wymaganie brzmi już bardzo profesjonalnie i „domenowo”:

> **Slajd 28 / 35:** *„Jeśli w **harmonogramie** **projektu** ktoś definiuje **etapy**, które **wzajemnie od siebie zależą**, to **nie można** **projektu** **rozpocząć**. Chyba, że jest to **projekt** o **typie** `'special'`. **Rozpoczęcie** skutkuje zmianą **statusu** **Projektu** na `'wystartowany'`.”*

Zobaczmy, jak na te podkreślone rzeczowniki i słowa-klucze reagują Marian i Brajan:

````carousel
```java
// 🛠️ ROZWIĄZANIE MARIANA (Slajd 29):
// Myślenie wyłącznie "Encjami z getterami/setterami + Serwisami"
// Nie znalazł HarmonogramService, więc wpakował if-a do ProjectService:

class ProjectService {
    void startProject(...) {
        //..
        if (project.getSchedule().getStatus().equals("invalid")
                && !project.getType().equals("special")) {
            return;
        }
        project.setStatus("STARTED");
    }
}
```
<!-- slide -->
```java
// 🦄 ROZWIĄZANIE BRAJANA (Slajd 30 / 32):
// Odruch Pawłowa na słowa "nie można" i "zależą od siebie" -> AGREGAT!
// Wciągnięcie Schedule do środka Project + Optimistic Locking:

class Project extends BaseAggregateRoot {
    private Schedule schedule;
    private ProjectType type;
    private ProjectStatus status;

    Project(Schedule schedule, ProjectType type) {
        this.schedule = schedule;
        this.type = type;
        this.status = ProjectStatus.NOT_STARTED;
    }

    void start() {
        if (this.schedule.isInvalid() && !ProjectType.SPECIAL.equals(this.type)) {
            return;
        }
        this.status = ProjectStatus.STARTED;
    }
    //..
}
```
````

#### Diagnoza: „Dwa takie same kody obok siebie” (Slajd 33)
Choć Brajan wyśmiewa „sułtana skryptu” Mariana i z dumą używa `BaseAggregateRoot` z blokowaniem optymistycznym oraz publikacją zdarzeń domenowych, **na poziomie architektonicznym obaj popełnili dokładnie ten sam błąd**:
- Obaj potraktowali strukturę rzeczowników z wymagania zupełnie **literalnie** (*Projekt zawiera Harmonogram, Harmonogram zawiera Etapy*).
- Obaj **skleili w jednym miejscu dwie zupełnie różne klasy problemów**: bezstanową transformatę (weryfikację poprawności/wykonalności harmonogramu) oraz stanową decyzję procesową (wystartowanie projektu).

---

### Wywiad w warsztacie samochodowym: Jak Domain Drivers rozplątują wymaganie Poziomu 2?

Zamiast rzucać się do klepania `ProjectService` albo `Project extends BaseAggregateRoot`, Jakub i Sławek idą do eksperta domenowego (w scence: właściciela firmy tuningującego silnik w warsztacie) i zadają **4 pytania rozbijające pozorne więzy spójności**:

| Nr | Pytanie Domain Drivers | Odpowiedź eksperta domenowego | Co ta odpowiedź oznacza architektonicznie? |
| :-: | :--- | :--- | :--- |
| **1.** | *„Intryguje nas fragment **'nie można'** rozpocząć projektu. Jaka jest konsekwencja wystartowania projektu z błędnym harmonogramem i czego oczekujecie od planisty, gdy system powie, że się nie da?”* | *„Tracimy kasę przez przestoje. Oczekujemy, że planista **poprawi harmonogram tak długo, aż będzie miał sens**. Inaczej nie rozpoczynamy projektu.”* | W fazie układania harmonogramu system **nie dyktuje ani nie blokuje stanu**, tylko **doradza / sugeruje** (informuje planistę, czy graf ma cykl). |
| **2.** | *„Czy po policzeniu harmonogram jest brany pod uwagę przez kogoś innego? Czy wpływa na jakikolwiek inny proces niż późniejsza możliwość uruchomienia projektu?”* | *„**Nie, nie, nie.** Ten krok jest tylko po to, żeby na samym wstępie ucinać coś, co jest niewykonalne.”* | Niepoprawny, przejściowy harmonogram **nie psuje spójności żadnej innej części systemu**. Można go liczyć i zapisywać jako brudnopis bez obaw o globalne inwarianty. |
| **3.** | *„Czy aby na pewno nie ma przypadków, w których można wystartować projekt, pomimo że harmonogram jest niepoprawny?”* | *„Sporadycznie **pozwalam na to moim planistom-seniorom**, gdy mamy ludzi na ławeczce — mają moje zaufanie i poprawią harmonogram później. Mogą też **ręcznie wprowadzić dowolny harmonogram**.”* | Reguła *„poprawny harmonogram przed startem”* nie jest nawet twardym prawem fizyki systemu! Co więcej, start projektu może przyjąć **ręczny harmonogram spoza algorytmu**. |
| **4.** | *„Czy wielu planistów może równocześnie pracować nad jednym harmonogramem i dodawać wzajemnie konfliktujące się reguły?”* | *„**Mój projekt ma jednego planistę.**”* | **Zero współbieżnej rywalizacji o zasoby!** Pomysł Brajana z agregatem `Project`, jednostką spójności i blokowaniem optymistycznym wokół układania harmonogramu był kompletnym przestrzeleniem (*overengineeringiem*). |

> **Kluczowa heurystyka pytań (z transkrypcji):**
> Pytania zadawane ekspertowi muszą zawsze oscylować wokół:
> 1. **Konsekwencji złamania reguły i intencji jej modelowania:** *Czy system twardo dyktuje i trzyma za rękę (bo złamanie reguły to katastrofa), czy tylko doradza i sugeruje?*
> 2. **Potencjalnej współbieżności i konsumentów stanu przejściowego:** *Czy ktokolwiek inny korzysta z niepoprawnego, przejściowego harmonogramu? Ilu uczestników może modyfikować ten stan równocześnie?*

---

### Poziom 3: Wymaganie po wydobyciu prawdziwej intencji (Slajdy 45–48)

Po zadaniu tych czterech pytań jedno zagmatwane zdanie z Poziomu 2 przekształca się w krystalicznie czyste wymaganie Poziomu 3:

> **Slajd 45:** *„Kiedy planista stara się stworzyć harmonogram, podaje różnego rodzaju reguły. Należy sprawdzić, czy te reguły prowadzą do **wykonywalnego harmonogramu**. Wykonywalny to taki, dla którego etapy da się ułożyć w kolejności.”*
>
> **Slajd 46:** *„Jeśli tak, można na podstawie takiego harmonogramu rozpoczynać projekt. Jeśli nie, to tego zrobić nie można. W takim wypadku planista może albo zmienić reguły, **poprosić system o te zależności, które trzeba usunąć**, albo — jeśli ma specjalne uprawnienia — mimo wszystko wystartować projekt.”*
>
> **Slajd 47:** *„Wystartowanie projektu polega na tym, że **możemy alokować do niego konkretne zasoby i przypisywać wydatki**. Projekt też może być rozpoczynany ze **zdefiniowanego ręcznie harmonogramu**, którego system nie waliduje.”*

**Wniosek o roli inżyniera:** Takie idealne wymagania prawie nigdy nie występują w przyrodzie w pierwszej iteracji. Powstają one w kolejnych iteracjach **dzięki Twoim trafnym pytaniom do wymagań semi-optymalnych**. Programista, który oczekuje, że zawsze dostanie od razu wymagania Poziomu 3, sam pozycjonuje się na wykonawcę, którego bardzo łatwo zastąpić maszyną (LLM-em).

---

## 5. Jakimi elementami myślisz? Marian vs Brajan vs Domain Drivers (Slajd 49)

Porównajmy trzy aparaty pojęciowe, przez które inżynierowie filtrują wymagania biznesowe:

| Postać | Jakimi klockami myśli? | Jak reaguje na słowo *„nie można”* / *„zależą od siebie”*? | Skutek w architekturze |
| :--- | :--- | :--- | :--- |
| **🛠️ Marian** | **Encja (gettery/settery) + Serwis** (lub skrypt SQL) | Szuka rzeczownika w nazwie klasy (`HarmonogramService` $\rightarrow$ brak $\rightarrow$ `ProjectService`) i dopisuje w nim `if`-a. | Każdy problem (i bezstanową transformatę, i współbieżną walkę o zasoby) rozwiązuje tymi samymi dwoma blokami. Przy złożonej logice — strzał w kolano. |
| **🦄 Brajan** | **Wzorce taktycznego DDD** (*Aggregate Root*, *Value Object*, *Domain Event*, *Optimistic Locking*) | Reaguje odruchem warunkowym na słowa-klucze *„reguła / nie można”* $\rightarrow$ *„do reguł są Agregaty!”*. | Stosuje wzorce taktycznego DDD na ślepo, bez zrozumienia ich przeznaczenia. Zamyka bezstanowe obliczenia wewnątrz blokowanych transakcyjnie agregatów. |
| **🎯 Domain Drivers** | **Klasy problemów** (*Transformaty*, *Notatki/CRUD*, *Prezentacja*, *Rywalizacja o zasoby*, *Integracja*) | Pyta o intencję (sugestia vs zakaz), konsekwencje złamania reguły oraz liczbę współbieżnych aktorów. | **Odwiązuje od siebie problemy o różnej klasie złożoności** (np. to, co wymaga synchronizacji stanu, od tego, co da się liczyć w pamięci i łatwo zrównoleglać). |

---

## 6. Warsztat `SmartSchedule`: Rozbicie jednego wymagania na 3 osobne klasy problemów w kodzie (`planning-facade`, Slajdy 53–56)

Gdy spojrzymy na wymaganie przez pryzmat klas problemów, odkrywamy, że pozornie jedno zdanie biznesowe rozkłada się na **trzy zupełnie niezależne klasy problemów**, z których każda ma własną odpowiedzialność i prostą implementację:

```mermaid
flowchart LR
    subgraph C1["1️⃣ TRANSFORMATA (Bezstanowe obliczenie)"]
        T1["StageParallelization.of(stages)<br/>+ Schedule.based_on_...(...)"]
        T2["• Liczy wszystko (nawet błędny graf z cyklem)<br/>• Może działać na backendzie lub na frontendzie<br/>• Zero bazy danych, testy Output-based"]
        T1 --- T2
    end

    subgraph C2["2️⃣ NOTATKA / CRUD ('Worek na dane' planisty)"]
        N1["class Project (tag: planning-facade)<br/>smartschedule/planning/project.py"]
        N2["• Zapisuje wyliczony stan w kolumnach JSON (AsJSON)<br/>• parallelized_stages: ParallelStagesList<br/>• schedule: Schedule<br/>• Jeden planista -> brak rywalizacji!"]
        N1 --- N2
    end

    subgraph C3["3️⃣ START PROJEKTU (Osobny krok procesowy)"]
        S1["start_project(schedule: Schedule)"]
        S2["• Przyjmuje DOWOLNY poprawny Schedule:<br/>  a) ostatnio zapisany w notatce Project<br/>  b) albo całkiem niezależny Schedule z żądania!<br/>• Odwiązany od edycji notatki planisty"]
        S1 --- S2
    end

    C1 -- "Wynik obliczenia można<br/>(opcjonalnie) zapisać w notatce" --> C2
    C2 -- "Szczególny przypadek:<br/>pobranie ostatnio zapisanego<br/>Schedule z notatki" --> C3
    C1 -- "Niezależny lub ręczny Schedule<br/>przekazany wprost w żądaniu" --> C3

    style C1 fill:#d4edda,stroke:#28a745,stroke-width:2px,color:#000
    style C2 fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px,color:#000
    style C3 fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
```

### Klasa problemu #1: Transformata (`StageParallelization` oraz `Schedule`)
- Układanie etapów w fale równoległe ([`StageParallelization.of(stages)`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/parallelization/stage_parallelization.py#L14-L18)) oraz nakładanie ich na kalendarz ([`Schedule.based_on_start_day(...)`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/schedule/schedule.py#L22-L26)) to **czysta, bezstanowa transformata**.
- Może ona policzyć wszystko — nawet niepoprawny graf z cyklem lub sugestię, które krawędzie należy usunąć (`RemovalSuggestion`), zarówno na backendzie, jak i bezpośrednio na frontendzie u klienta.

### Klasa problemu #2: Notatka / CRUD (`Project` na tagu `planning-facade` — Slajd 53)
Kiedy planista chce zapisać wynik swojej pracy, aby wrócić do niego później, używa encji [`Project`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project.py#L18-L73) z pakietu `smartschedule.planning` (wprowadzonej na tagu `planning-facade`). Spójrzmy na jej kod w naszym repozytorium Pythona:

```python
# smartschedule/planning/project.py (tag: planning-facade)
@registry.mapped_as_dataclass(init=False)
class Project:
    __tablename__ = "projects"

    id: Mapped[ProjectId] = mapped_column(EmbeddedUUID[ProjectId], primary_key=True)
    _version: Mapped[int] = mapped_column(name="version")
    name: Mapped[str]
    parallelized_stages: Mapped[ParallelStagesList] = mapped_column(
        AsJSON[ParallelStagesList]
    )
    demands_per_stage: Mapped[DemandsPerStage] = mapped_column(AsJSON[DemandsPerStage])
    all_demands: Mapped[Demands] = mapped_column(AsJSON[Demands])
    chosen_resources: Mapped[ChosenResources] = mapped_column(AsJSON[ChosenResources])
    schedule: Mapped[Schedule] = mapped_column(AsJSON[Schedule])
```

- Jak podkreśla narrator w lekcji: **`Project` w module `planning` jest zwykłym „workiem na dane” (notatką CRUD)** na wszystko, co planista gromadzi w czasie planowania.
- Zauważ, jak czysto jest to zaimplementowane w [`PlanningFacade`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/planning_facade.py#L36-L81):
  - Fasada wywołuje najpierw bezstanową transformatę `parallelized_stages = self._stage_parallelization.of(set(stages))`,
  - a następnie odkłada wynik do notatki `project.parallelized_stages = parallelized_stages` lub wylicza daty `project.add_schedule_by_start_date(start_date)` (lub zapisuje ręczny harmonogram seniora przez `define_manual_schedule(project_id, schedule)`!).
  - Wszystkie złożone struktury wynikowe transformat (`ParallelStagesList`, `Schedule`, `Demands`, `ChosenResources`) lądują w bazie jako proste kolumny JSON (`AsJSON[...]`, odpowiednik `jsonb column` ze slajdu 53).

### Klasa problemu #3: Rozpoczęcie projektu odwiązane od notatki (Slajd 56)
Co jednak z sytuacją, gdyby ktoś próbował otwierać projekt w tym samym momencie, gdy ktoś inny modyfikuje notatkę harmonogramu? Czy musimy wtedy zakładać blokady i budować wielki agregat łączący planowanie ze startem projektu?

Spójrzmy na slajd 56:

```java
// Slajd 56: Odwiązanie startu projektu od notatki (CRUD)
class ProjectService {

    // invoke with projectRepository.getProject(id).getSchedule()
    // or invoke with a completely independent Schedule coming from a request..
    void startProject(Schedule schedule) {
        //..
    }
}
```

1. **Separacja przez sygnaturę `startProject(Schedule schedule)`:**
   Kod uruchamiający projekt przyjmuje po prostu **dowolny obiekt `Schedule`**!
   - Może to być harmonogram niezależnie przysłany w żądaniu HTTP (np. wpisany ręcznie przez planistę-seniora),
   - a **szczególnym przypadkiem** jest pobranie ostatnio zapisanego harmonogramu z notatki (`projectRepository.getProject(id).getSchedule()`).
2. **Brak sztucznej rywalizacji o zasoby między notatką a startem projektu:**
   - Po pierwsze, dzięki takiemu odwiązaniu proces startujący projekt i planista edytujący notatkę pracują na różnych zestawach danych (start projektu dostaje niemutowalną wartość `Schedule`).
   - Po drugie, sam proces biznesowy w tej domenie wyklucza taki wyścig: nad projektem pracuje **jeden planista**, który najpierw kończy swoją pracę koncepcyjną w notatniku, a dopiero potem następuje decyzja o starcie projektu i alokacji zasobów.

---

## 7. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi)

1. **Dlaczego czyste, bezstanowe transformaty z kursu (`StageParallelization`, `SimulationFacade`) mogą wydawać się programistom „utopijne i skrojone pod wynik”?**
   $\rightarrow$ **Odpowiedź:** Ponieważ w surowych wymaganiach biznesowych transformaty prawie nigdy nie występują w izolacji — są splątane w jednym opisie ze stanem, formularzami CRUD czy rywalizacją o zasoby. Prosty, bezstanowy i łatwo testowalny kod w pamięci nie jest dowodem na to, że problem był „akademicki”, lecz stanowi **nagrodę za dobrze wykonaną pracę w fazie analizy strategicznej** (odplątanie transformaty od stanu przed przystąpieniem do kodowania).

2. **Jak należy odpowiedzieć architektowi, który twierdzi (slajd 13), że „w programowaniu zawsze COŚ liczysz i transformujesz na bity, więc wszystko jest transformatą”?**
   $\rightarrow$ **Odpowiedź:** O transformacji (transformacie) mówimy w **dziedzinie modelowania biznesowego**, a nie w dziedzinie niskopoziomowej pracy procesora czy inżynierii komputerowej. W modelowaniu biznesowym transformata oznacza bezstanowe przeliczenie danych wejściowych na wynik bez mutowania współdzielonego stanu, o który współbieżnie rywalizują procesy.

3. **Jakie są 4 główne powody (slajd 50), przez które inżynierowie nie dostrzegają transformat w wymaganiach biznesowych?**
   $\rightarrow$ **Odpowiedź:**
   1. **Brak „lokalności” danych:** w przeciwieństwie do wyliczania RRSO (gdzie wszystkie dane wpadają naraz w jednym żądaniu), dane do harmonogramu są zbierane w czasie w „notatniku” (CRUD), co mylnie sugeruje problem stanowy.
   2. **Różnica pomiędzy dziedziną a przeciwdziedziną:** w RRSO na wejściu i wyjściu są liczby (`liczby -> liczba`), natomiast w harmonogramie na wejściu mamy niejednorodne reguły prawne, finansowe i zakazy (*„nie może być”*), a na wyjściu ułożony harmonogram (`reguły -> harmonogram`).
   3. **Sugestywne wymagania:** pisane językiem rzeczowników, statusów i relacji między encjami (*Projekt ma Harmonogram, który ma Etapy*).
   4. **Myślenie rozwiązaniem, a nie klasą problemu:** automatyczne sięganie po znane wzorce techniczne (encja+serwis lub agregat) bez zbadania natury problemu.

4. **Kiedy wymaganie sformułowane w „języku klingońskim” (*„jeśli pole A nie ma wartości true, a pole B nie ma wartości 4, to akcja Y musi zakończyć się porażką”*) JEST prawdziwym wymaganiem biznesowym, a nie narzuconym rozwiązaniem?**
   $\rightarrow$ **Odpowiedź:** Jest to **jedyny wyjątek**, w którym naszym modelem jest **konkretna, sztywna i często regulowana zewnętrznie/prawnie struktura danych** — np. oficjalny formularz PDF, deklaracja urzędowa lub wniosek, do którego musimy się dostosować i w którym relacja między konkretnymi polami formularza stanowi rzeczywisty wymóg biznesowy/prawny.

5. **Jaki wspólny błąd architektoniczny popełnili Marian (`ProjectService`) i Brajan (`Project extends BaseAggregateRoot`) przy wymaganiu o zakazie startu projektu z cyklicznymi etapami w harmonogramie?**
   $\rightarrow$ **Odpowiedź:** Choć użyli zupełnie innych narzędzi (Marian wpisał `if` do proceduralnego serwisu, a Brajan zareagował odruchem warunkowym na słowa *„nie można”* i zamknął `Schedule` wewnątrz agregatu `Project` z *Optimistic Lockingiem*), **obaj potraktowali sugestywne rzeczowniki z wymagania literalnie i skleili w jednym miejscu dwie różne klasy problemów**: bezstanową transformatę (weryfikację wykonalności harmonogramu) oraz stanowe wystartowanie projektu.

6. **O co należy dopytać eksperta domenowego (jak w scence w warsztacie samochodowym), aby odróżnić bezstanową transformatę/sugestię od współbieżnej rywalizacji o zasoby?**
   $\rightarrow$ **Odpowiedź:** Należy zadać pytania o **intencję i konsekwencje złamania reguły** oraz o **współbieżność**:
   1. *Czy system ma twardo blokować stan, czy tylko doradzać/sugerować użytkownikowi, co należy poprawić?* (Planista poprawia harmonogram aż do skutku).
   2. *Czy ktokolwiek inny w systemie korzysta z przejściowego, niepoprawnego harmonogramu?* (Nie, żaden inny proces go nie czyta).
   3. *Czy istnieją wyjątki od reguły „nie można”?* (Tak, planiści-seniorzy mogą wystartować projekt mimo błędu lub podać ręczny harmonogram).
   4. *Ilu aktorów może równocześnie edytować ten sam harmonogram?* (**Projekt ma tylko jednego planistę**, więc nie ma tu żadnej współbieżnej rywalizacji o zasoby).

7. **Na jakie 3 osobne klasy problemów i elementy kodu w `SmartSchedule` (tag `planning-facade`) rozpada się wymaganie dotyczące układania harmonogramu i startowania projektu?**
   $\rightarrow$ **Odpowiedź:**
   1. **Transformata (`StageParallelization` oraz `Schedule`):** bezstanowe obliczenie w pamięci (na backendzie lub frontendzie), które układa graf etapów (nawet z cyklem) i przelicza daty.
   2. **Notatka / CRUD (encja `Project` w [`smartschedule/planning/project.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/planning/project.py)):** „worek na dane” jednego planisty, zapisujący wyniki transformat (`ParallelStagesList`, `Schedule`, `Demands`) w kolumnach JSON (`AsJSON`).
   3. **Rozpoczęcie projektu (`startProject(Schedule)`):** osobna operacja procesowa, która przyjmuje dowolny poprawny obiekt `Schedule` (pobrany z ostatnio zapisanej notatki `Project` lub przekazany niezależnie w żądaniu, np. wpisany ręcznie), dzięki czemu edycja notatki jest całkowicie odwiązana od startu projektu.
