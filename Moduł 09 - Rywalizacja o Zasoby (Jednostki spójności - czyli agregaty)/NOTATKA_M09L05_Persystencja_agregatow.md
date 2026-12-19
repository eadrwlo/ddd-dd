# M09L05 – Rywalizacja o zasoby – Persystencja agregatów

- **Moduł:** 09 – Rywalizacja o Zasoby (Jednostki spójności - czyli agregaty) (`M09L05`)
- **Prezentacja:** [`DD_M09L05_prezentacja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L05_prezentacja.pdf)
- **Transkrypcja:** [`DD_M09L05_transkrypcja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L05_transkrypcja.pdf) / [`DD_M09_transkrypcje.md`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09_transkrypcje.md#L125-L134)
- **Nagranie audio:** [`DD_M09L05.mp3`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L05.mp3)
- **Mapa szkolenia:** [`DD_DomainDrivers_mapa.png`](file:///home/user/Pulpit/My/DDD/DD_DomainDrivers_mapa.png)
- **Powiązany kod (`SmartSchedule`):**
  - Mapowanie agregatu na jedną tabelę z użyciem `@registry.mapped_as_dataclass()`, `EmbeddedUUID` oraz `AsJSON`: [`project_allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L20-L30)
  - Implementacja konwerterów `EmbeddedUUID`, `AsJSON` oraz bazowego `SQLAlchemyRepository`: [`sqlalchemy_extensions.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/sqlalchemy_extensions.py#L21-L120)

> **Złota myśl do zeszytu:** *„Jeśli ORM przeszkadza Ci przy tworzeniu agregatów, najpierw skieruj emocje w stronę kształtu samego agregatu, a dopiero potem w stronę narzędzia — a projektując każde pole agregatu, myśl niemal równocześnie o regułach domeny i o tym, ile danych wczytujesz oraz blokujesz w bazie.”*

> **Cel lekcji w pigułce:** Lekcja pokazuje, jak przenieść dobrze zaprojektowaną jednostkę spójności do warstwy składowania danych. Omawia ideał **jednego spójnego odczytu i jednego zapisu** (najlepiej w jednej tabeli z `JSONB` lub jednym dokumencie), rozkłada na czynniki pierwsze dwie pułapki wielotabelowego ORM-a (**Lazy Loading** oraz **Write Skew na zmianach addytywnych**), zestawia bazy relacyjne, dokumentowe i **Event Sourcing** jako lokalną decyzję projektową, a na koniec rozstrzyga odwieczny spór: *czy pierwszy jest model domeny, czy model danych*.

---

## 1. Ideał persystencji agregatu: 1 odczyt, 1 zapis, 1 tabela (Slajdy 2–13)

Dobrze zaprojektowany agregat jest mały, ponieważ zawiera **wyłącznie dane niezbędne do podjęcia atomowej decyzji biznesowej** — i nic ponadto. Z perspektywy fizyki bazy danych przekłada się to na prosty ideał (**slajdy 6–9**):

- **Jeden atomowy odczyt z jednego miejsca** (bez rozbijania ładowania agregatu na dwa różne punkty w czasie),
- **Jeden szybki zapis do jednego miejsca** (zablokowanie pojedynczego wiersza lub dokumentu, najczęściej optymistycznie, i zapisanie zmiany).

```java
// Slajd 6, 8: Docelowy cykl życia agregatu w serwisie aplikacyjnym
void allocateResource(ProjectId projectId, ResourceId resourceId, TimeSlot timeslot) {
    // 1. load one table / document
    ProjectAllocations loaded = load(projectId);
    // 2. czysta decyzja w pamięci
    ProjectAllocations newState = loaded.allocate(resourceId, timeslot);
    // 3. save one table / document
    save(newState);
}
```

### 1.1. Kolekcje w agregacie jako sygnał ostrzegawczy (*code smell*) i ratunek przez `JSONB` (Slajdy 10–13)

Naturalnym odruchem przy mapowaniu agregatu posiadającego kolekcję (np. listę alokacji lub zapotrzebowań) jest rozbicie go na **kilka tabel relacyjnych** ze względów normalizacyjnych. W *Domain Drivers* taka sytuacja jest jednak ważnym pytaniem diagnostycznym:

> *„Czy na pewno jednostka spójności powinna mieć kolekcję zależną? Jaka reguła jest rozpięta na kolekcji całych obiektów?”* (**Slajd 13**)

Często obecność rozbudowanej kolekcji oznacza **zbyt szeroko zakrojoną jednostkę spójności**:
- Do agregatu wkradły się dane potrzebne wyłącznie do logiki aplikacyjnej lub prezentacji (bo nie chciało się pisać osobnej kwerendy odczytowej),
- Albo wystarczy nam lekka kolekcja **samych identyfikatorów / prostych Value Objectów** zamiast pełnych encji (`List<ResourceId>` zamiast `List<Employee>`, **slajd 11**).

Gdy kolekcja jest uzasadniona (np. `allocations` i `demands` w `ProjectAllocations`), w nowoczesnych relacyjnych bazach danych **nie musimy rozsmarowywać agregatu na wiele tabel** — możemy zamodelować go w **jednej tabeli** z użyciem kolumn typu **`JSONB`** (**slajd 12**):

````carousel
```sql
-- Slajd 12: Cały agregat ProjectAllocations w JEDNEJ tabeli PostgreSQL
create table if not exists project_allocations (
    project_allocations_id uuid not null,
    allocations jsonb not null,
    demands jsonb not null,
    from_date timestamp,
    to_date timestamp,
    primary key (project_allocations_id)
);
```
<!-- slide -->
```python
# Realizacja w SmartSchedule (Python / SQLAlchemy + Pydantic TypeAdapter):
# python/smartschedule/allocation/project_allocations.py (L20-L30)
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
````

W repozytorium `SmartSchedule` konwerter [`AsJSON[T]`](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/sqlalchemy_extensions.py#L58-L89) (oparty na `pydantic.TypeAdapter`) automatycznie serializuje i deserializuje złożone obiekty wartościowe (`Allocations`, `Demands`, `TimeSlot`) do jednej kolumny JSON, dzięki czemu cały agregat ładuje się i zapisuje **jednym zapytaniem do pojedynczego wiersza**.

---

## 2. ORM i jednostki spójności: dwie pułapki wielotabelowości oraz puryzm vs pragmatyzm (Slajdy 14–27)

Kiedy agregat mimo wszystko zostaje rozpięty na **wiele tabel** i przykryty ORM-em, pojawiają się dwa groźne problemy spójnościowe (**slajdy 14–20**):

### 2.1. Pułapka 1: Lazy Loading — stan wczytany „na raty” w punktach $T_1$ i $T_2$ (Slajdy 14–16)

1. W punkcie czasu **$T_1$** ładujemy główny wiersz `ProjectAllocations`.
2. W punkcie czasu **$T_2$** (gdy kod wywoła `loaded.getAllocations()`) ORM po cichu wykonuje drugie zapytanie SQL (*lazy loading*).
3. **Konsekwencja:** Pomiędzy $T_1$ a $T_2$ inny wątek mógł zmodyfikować dane w bazie! Otrzymujemy w pamięci **rozsynchronizowany, niespójny stan agregatu**.
4. **Szczególnie zdradliwy przypadek (slajd 15):** Ktoś może odpowiedzieć *„ale przy zapisie i tak poleci `OptimisticLockException`”*. Co jednak, jeśli agregat został wczytany i przekazany dalej (np. do serwisu domenowego lub wyliczenia `createSummary(loaded)`), **bez wykonywania zapisu**? Wtedy nikt nie sprawdzi wersji, chyba że jawnie wymusimy jej podbicie!
5. **Wniosek:** *Lazy loading* ma sens co najwyżej w problemach klasy **CRUD**. W agregatach ładujemy całość atomowo za jednym zamachem (*eager loading* — a najlepiej z jednej tabeli/dokumentu).

### 2.2. Pułapka 2: Write Skew na zmianach addytywnych (Slajdy 17–20)

Wyobraźmy sobie, że `ProjectAllocations` ma osobną tabelę łączącą dla `resources` (lub `allocations`):

```java
// Slajdy 18-19: Dwa wątki czytają pustą kolekcję i robią zmianę ADDYTYWNĄ
// thread1: loads (empty collection of resources) -> reguła pozwala!
// thread2: loads (empty collection of resources) -> reguła pozwala!
// thread1: saves a new record of an employee (INSERT do tabeli podrzędnej)
// thread2: saves a new record of an employee (INSERT do tabeli podrzędnej)
```

Ponieważ **żaden z wątków nie zmodyfikował bezpośrednio kolumn w tabeli nadrzędnej `project_allocations`** (oba wykonały wyłącznie operacje addytywne `INSERT` w tabeli zależnej), ORM może **nie podbić automatycznie kolumny `version` korzenia agregatu**! W efekcie ani blokowanie optymistyczne, ani pesymistyczne nie wykryje kolizji i reguła biznesowa zostanie złamana (**Write Skew**). Aby się przed tym obronić przy modelu wielotabelowym, musimy jawnie wymusić na ORM-ie podbijanie wersji korzenia agregatu (np. `LockModeType.OPTIMISTIC_FORCE_INCREMENT` w JPA lub ręczne inkrementowanie wersji).

### 2.3. Kiedy ORM pomaga, a kiedy naprawdę przeszkadza? (Slajdy 21–27)

| Kryterium | Wnioski z lekcji (`M09L05`) |
| :--- | :--- |
| **Dlaczego pojawiają się błędy z ORM-em?** | W większości przypadków winny **nie jest ORM**, lecz **zbyt szeroki, wielotabelowy kształt agregatu** oraz nieznajomość szczegółów narzędzia. Na jednej tabeli ORM działa wzorowo. |
| **Zalety ORM na małym agregacie (slajdy 21–24)** | Daje za darmo: **Optimistic Locking**, **Dirty Checking** oraz **mapowanie typów** (w tym obiektów złożonych do `JSONB`). |
| **Argument „czystości kodu” (puryzm vs pragmatyzm, slajd 26)** | Autorzy *Domain Drivers* stawiają na **pragmatyzm**: jeśli agregat jest mały, kilka dekoracji/adnotacji ORM nie psuje domeny (a w niektórych technologiach, np. C#, konfigurację mapowania można wynieść poza klasę agregatu). |
| **Kiedy ORM NAPRAWDĘ przeszkadza? (slajd 27)** | Wtedy, gdy użycie ORM-a **zmusza Cię do pozbycia się kluczowych cech designu Twojego modelu** (np. niemutowalności lub specyficznej konstrukcji wymagającej pełnej kontroli nad SQL). Wówczas mapujemy ręcznie, sami implementując *dirty checking*, mapowanie typów oraz blokowanie. |

---

## 3. Trzy sposoby składowania agregatów: RDBMS, Dokument i Event Sourcing (Slajdy 28–38)

Agregaty nie są przyspawane do baz relacyjnych. Wybór magazynu danych zależy od natury problemu i wymagań niefunkcjonalnych — w każdym przypadku musimy jednak rozumieć **gwarancje atomowości, poziomy izolacji transakcji oraz mechanizm blokowania** wybranej bazy.

| Strategia persystencji | Jak przechowujemy agregat? | Główne zalety | Główne koszty i ryzyka |
| :--- | :--- | :--- | :--- |
| **Relacyjna: 1 tabela (+ `JSONB`)** | Wiersz w jednej tabeli; kolekcje i VO w kolumnach `JSONB`, opcjonalnie kolumny skalarne + `version`. | Atomowy odczyt/zapis 1 wiersza, pełne wsparcie ACID i ORM-a, brak *Lazy Loadingu* i prostsze unikanie *Write Skew*. | Trudniejsze raportowanie SQL po wnętrzu JSON-a (choć nowoczesne bazy wspierają indeksy GIN/JSONB). |
| **Relacyjna: kilka tabel** | Klasyczne relacje `1..N` z kluczami obcymi. | Znormalizowane dane, łatwe ad-hoc SQL JOINy. | Ryzyko *Lazy Loadingu* ($T_1 \neq T_2$), *Write Skew* na insertach, konieczność *eager loadingu* i wymuszania wersji korzenia. |
| **Baza dokumentowa** | Cały agregat jako jeden dokument JSON/BSON. | **Naturalny dom dla agregatu** (1 odczyt, 1 zapis całości), szybkie wyszukiwanie po polach dokumentu, brak *impedance mismatch*. | Konieczność znajomości gwarancji transakcyjnych i blokowania konkretnego silnika dokumentowego. |
| **Event Sourcing (slajdy 33–38)** | Przyrostowy strumień zdarzeń (*append-only log*) jako **jedyne źródło prawdy** (często tabela z `aggregate_id`, datą i payloadem `JSONB`). | **Audytowalność**, **analityka** i wykrywanie wzorców, **debugowanie („podróżowanie w czasie”)**, zawsze prosta granica transakcji (1 strumień = 1 agregat). | Długie strumienie wymagają **snapshotów** (ostatni snapshot + zdarzenia po nim); wysoki **próg wejścia** (zmiana modelu mentalnego — nie nadpisujemy stanu); blokowanie addytywnego strumienia wymaga mutowalnego wiersza/wersji strumienia. |

> [!IMPORTANT]
> **Event Sourcing to decyzja lokalna, nie domyślna architektura całego systemu!**
> Mimo popularnych głosów, by stosować Event Sourcing wszędzie domyślnie, praktyka *Domain Drivers* pokazuje, że jest to narzędzie do konkretnych zadań: jeśli w projekcie potrzebujesz głębokiej audytowalności, analityki historycznej czy odtwarzania stanu, zastosujesz je lokalnie dla **jednego lub dwóch wybranych agregatów**, a nie dla całego systemu.

---

## 4. Co jest pierwsze: model danych czy model domeny? (Slajdy 39–46)

Na koniec lekcji Sławek rozstrzyga klasyczny spór między podejściem *Database-First* a *Domain-First*:

```mermaid
flowchart LR
    D1["1. Znajdź komendy i reguły<br/>wymagające atomowości"] --> D2["2. Określ dane obiektu<br/>(tylko to, co potrzebne decyzji)"]
    D2 --> D3["3. Określ model danych w bazie<br/>(jak wczytujemy i blokujemy)"]
    D3 -->|"❌ Model rozsmarowany na wiele tabel<br/>lub problemy z blokowaniem/odczytem"| D2

    style D1 fill:#cfe2ff,stroke:#0d6efd,stroke-width:2px,color:#000
    style D2 fill:#d1e7dd,stroke:#198754,stroke-width:2px,color:#000
    style D3 fill:#fff3cd,stroke:#d39e00,stroke-width:2px,color:#000
```

1. **Często działająca procedura (slajdy 42–44):**
   - Znajdź komendy i reguły, które muszą być sprawdzane atomowo $\rightarrow$ określ dane obiektu $\rightarrow$ określ schemat w bazie danych.
2. **Dlaczego NIE ignorujemy bazy danych aż do etapu późnego strojenia? (Slajdy 45–46):**
   - Agregat w pamięci reprezentuje stan pobrany z bazy danych. Jeśli podczas projektowania bazy okaże się, że model domeny **rozsmarowuje się na wiele tabel** i generuje problemy z wydajnym blokowaniem lub wczytywaniem danych, **musimy wykonać pętlę zwrotną i zmienić model domeny**!
   - Nieodpowiedzialnym byłoby zapomnieć o jednym albo drugim świecie: **doświadczony modelarz bierze obie perspektywy niemal równocześnie pod uwagę** już przy dodawaniu każdego kolejnego pola do agregatu (zadając pytania: *jak i ile danych blokuję w bazie oraz ile danych z niej wczytuję?*).
   - W wyjątkowych przypadkach ekstremalnych wymagań wydajnościowych, gdy większość pracy wykonuje silnik bazodanowy, projektowanie zaczynamy i kończymy wyłącznie na poziomie bazy danych.

---

## 5. Most do *Blue Booka* Erica Evansa (`evans-ddd-kb`)

1. **Realizm wobec RDBMS w `REPOSITORIES` (`[p. 110, 113–114]`):**
   - Choć interfejs `Repository` daje klientowi iluzję kolekcji w pamięci i ukrywa szczegóły SQL, Evans już w 2003 roku ostrzegał, że **autor modelu domenowego nie może być ślepy na koszty mapowania** (`[p. 110, 113]`). Wprost dopuszczał sytuacje, w których dla zachowania zdrowia mapowania między obiektami a bazą relacyjną trzeba **uprościć relacje obiektów lub zdenormalizować tabelę** (`[p. 114]`), a także zwracał uwagę na ukryte koszty zapytań (np. *N+1* i *lazy loading* udające kolekcję RAM bez świadomości sieci i dysku, `[p. 110]`).
   - Nowoczesne kolumny `JSONB` (slajd 12) oraz `AsJSON` w `SmartSchedule` są naturalnym rozwinięciem tej myśli: zamiast walczyć z rozsmarowaniem obiektów na 5 tabel, przechowujemy spójny podgraf wartości bezpośrednio w wierszu korzenia.
2. **Granica atomowego ładowania i zapisu w `AGGREGATES` (`[p. 89–97]`):**
   - Zasada Evansa z `[p. 92–93]`, że z `Repository` pobieramy wyłącznie `Aggregate Root`, a obiekty wewnętrzne nie mają własnych repozytoriów, współgra bezpośrednio z postulatem *M09L05*: atomowe ładowanie i zapis całej jednostki spójności z jednego miejsca chroni przed stanem częściowym ($T_1 \neq T_2$).
3. **Izolacja domeny w `LAYERED ARCHITECTURE` (`[p. 52–56]`) vs pragmatyzm dekoracji:**
   - Evans zaleca utrzymywanie `Domain Layer` w czystości, bez wycieku logiki infrastruktury (`[p. 53–56]`). *Domain Drivers* doprecyzowuje ten postulat pragmatycznie: lekkie dekoracje ORM (jak `@registry.mapped_as_dataclass()` w `ProjectAllocations`) w małym agregacie są akceptowalnym kompromisem, ale granicą nieprzekraczalną pozostaje moment ze slajdu 27 — gdy narzędzie persystencji wymusza rezygnację z kluczowych cech samego modelu (np. niemutowalności).

---

## 6. Deep-Dive: Kolejność w procesie — Strategic Design vs Tactical Design, bazy dokumentowe oraz pętla zwrotna domena ↔ dane

1. **Dwa poziomy projektowania — kiedy myślimy o persystencji?**
   - **Strategic Design (poziom makro):** najpierw wyznaczamy granice **Bounded Contextów** (mapa modeli, np. `DD_M05L06_MAPA_MODELI.pdf`) oraz klasyfikujemy naturę problemów w każdym kontekście (heurystyki z **M07**: transformaty vs rywalizacja o zasoby vs procesy). Na tym etapie **nie** projektujemy jeszcze tabel ani schematów dokumentów.
   - **Tactical Design (poziom mikro):** dopiero wewnątrz konkretnego kontekstu zidentyfikowanego jako **Rywalizacja o zasoby** projektujemy agregaty i ich persystencję. Tutaj modelowanie domeny i projektowanie schematu danych idą niemal równolegle.

2. **Nazewnictwo projektowania w bazach dokumentowych (np. MongoDB, Cosmos DB):**
   - Zamiast projektowania relacyjnego (ERD / normalizacja) mówi się tu o **Document Data Modeling**, **Document Design** albo projektowaniu **Logical Schema** dla dokumentów.
   - Kluczową decyzją projektową jest wybór między:
     - **Embedding** (osadzanie danych w jednym dokumencie) — wyznacza **granicę jednego agregatu** (atomowy zapis i odczyt z jednego miejsca),
     - **Referencing** (referencja przez ID do innego dokumentu) — wyznacza **granicę między osobnymi agregatami** (spójność ostateczna lub osobne transakcje).

3. **Co naprawdę oznacza pętla zwrotna („model danych może wymusić modelowanie od nowa”)?**
   - Ta pętla **nie** oznacza wyrzucania mapy Bounded Contextów ze Strategic Designu. Oznacza korektę granic lub wewnętrznej struktury **agregatu wewnątrz danego kontekstu**, gdy wybrany model danych ujawnia problemy z blokowaniem, odczytem lub mapowaniem (zgodnie z realizmem wobec bazy danych w `REPOSITORIES [p. 113–114]`):
     - **`ProjectAllocations` (`M09L05`):** zamiast utrzymywać w agregacie pełną listę encji `List<Employee>` (co rozsmarowałoby zapis na wiele tabel), model upraszcza się do samych identyfikatorów `ResourceId` w `Allocations` i spłaszcza persystencję do 1 tabeli z kolumną `JSONB` (`AsJSON`).
     - **`Employee.projectAllocationCounter < 5` (`M09L04`):** ponieważ bazy relacyjne nie nakładają blokad na poziom pojedynczej kolumny, lecz całego wiersza, umieszczenie licznika razem z resztą danych pracownika prowadziłoby do fałszywych konfliktów współbieżności. Rozwiązaniem jest wydzielenie licznika do osobnego agregatu / osobnej tabeli.

---

## 7. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi)

1. **Dlaczego idealnym modelem persystencji agregatu w bazie relacyjnej jest pojedyncza tabela (ewentualnie z kolumnami `JSONB`), a rozbudowana kolekcja pełnych obiektów w agregacie bywa *code smellem*?**
   $\rightarrow$ **Odpowiedź:** Agregat powinien zawierać wyłącznie dane potrzebne do podjęcia atomowej decyzji biznesowej, dlatego najlepiej wczytać go i zapisać **w jednym momencie z jednego miejsca** (1 wiersz lub 1 dokument). Rozbudowana kolekcja pełnych encji w agregacie często oznacza zbyt szeroką granicę spójności lub wciągnięcie danych prezentacyjnych; jeśli kolekcja jest naprawdę potrzebna (często wystarczą same identyfikatory, jak `ResourceId`), zapisanie jej w kolumnie `JSONB` w jednej tabeli pozwala uniknąć problemów wielotabelowego ORM-a.

2. **Na czym polega pułapka *Lazy Loadingu* w agregatach i dlaczego nawet `OptimisticLockException` nie zawsze przed nią chroni?**
   $\rightarrow$ **Odpowiedź:** Przy *lazy loadingu* główna część agregatu ładowana jest z bazy w punkcie czasu $T_1$, a powiązana kolekcja dopiero przy pierwszym odwołaniu w punkcie $T_2$. Pomiędzy $T_1$ a $T_2$ inny wątek mógł zmienić dane w bazie, więc w pamięci otrzymujemy niespójny stan agregatu. Jeśli taki agregat nie jest zapisywany (np. służy do przekazania danych do serwisu domenowego lub wyliczenia podsumowania), `OptimisticLockException` nigdy nie zadziała, chyba że jawnie wymusimy podbicie wersji.

3. **Dlaczego w agregacie rozpiętym na wiele tabel może dojść do błędu *Write Skew* przy równoległych zmianach addytywnych?**
   $\rightarrow$ **Odpowiedź:** Gdy dwa równoległe wątki wczytują ten sam stan agregatu i oba wykonują operację addytywną (np. dodają nowy rekord `INSERT` do tabeli podrzędnej), żaden z nich nie modyfikuje bezpośrednio kolumn w tabeli korzenia agregatu. W rezultacie ORM może automatycznie nie podbić kolumny `version` korzenia, przez co oba zapisy przejdą bez błędu współbieżności i złamią regułę biznesową — chyba że jawnie wymusimy inkrementację wersji rodzica.

4. **Kiedy według *Domain Drivers* ORM faktycznie przeszkadza w projektowaniu agregatów i należy rozważyć ręczne mapowanie?**
   $\rightarrow$ **Odpowiedź:** W większości przypadków problemy z ORM-em wynikają ze złego, zbyt szerokiego kształtu samego agregatu, a na jednej tabeli ORM daje cenne mechanizmy (*optimistic locking*, *dirty checking*, mapowanie typów). ORM staje się realną przeszkodą dopiero wtedy, gdy jego użycie **zmusza nas do pozbycia się kluczowych cech designu modelu** (np. niemutowalności) lub gdy nietypowa konstrukcja agregatu wymaga pełnej kontroli nad wysyłanym SQL.

5. **Jakie są główne zalety, koszty i właściwy zakres stosowania *Event Sourcingu* jako sposobu persystencji agregatów?**
   $\rightarrow$ **Odpowiedź:** *Event Sourcing* przechowuje historię zmian w postaci przyrostowego logu zdarzeń będącego **jedynym źródłem prawdy** (często z payloadem `JSONB`), co daje pełną audytowalność, możliwości analityczne, debugowanie przez odtworzenie stanu z przeszłości oraz prostą granicę transakcji (1 strumień = 1 agregat). Jego kosztem jest wysoki próg wejścia, konieczność stosowania **snapshotów** dla długich strumieni oraz obsługa blokowania na dodatkowym mutowalnym wierszu; dlatego powinien być **lokalną decyzją dla 1–2 wymagających agregatów**, a nie domyślnym wyborem dla całego systemu.

6. **Czy najpierw projektujemy model domeny w pełnym oderwaniu od bazy danych, czy model danych w bazie?**
   $\rightarrow$ **Odpowiedź:** Standardowa procedura zaczyna się od znalezienia komend i reguł atomowych, określenia danych obiektu, a następnie dobrania modelu bazy danych. Nie projektujemy jednak domeny w całkowitym oderwaniu od persystencji aż do etapu strojenia: jeśli schemat bazy rozsmarowuje agregat na wiele tabel i utrudnia wydajne blokowanie lub odczyt, musimy zrobić **pętlę zwrotną do modelu domeny** — doświadczony modelarz bierze obie perspektywy niemal równocześnie pod uwagę już na etapie projektowania pól agregatu.

7. **Jak `SmartSchedule` w Pythonie realizuje wzorzec „agregatu w jednej tabeli” dla `ProjectAllocations`?**
   $\rightarrow$ **Odpowiedź:** Klasa [`ProjectAllocations`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py#L20-L30) używa dekoratora `@registry.mapped_as_dataclass()` oraz mapuje identyfikator przez `EmbeddedUUID[ProjectAllocationsId]`, natomiast złożone obiekty wartościowe `allocations`, `demands` i `time_slot` serializuje do pojedynczej tabeli `project_allocations` za pomocą konwertera [`AsJSON[T]`](file:///home/user/Pulpit/My/DDD/python/smartschedule/shared/sqlalchemy_extensions.py#L58-L89) opartego na `pydantic.TypeAdapter`.
