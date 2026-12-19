# Moduł 07, Lekcja 08: Klasyfikacja problemów z pomocą LLM

> **Powiązane materiały:**
> - Mapa całego szkolenia: [`../DD_DomainDrivers_mapa.png`](../DD_DomainDrivers_mapa.png)
> - Prezentacja M07L08: [`DD_M07L08_prezentacja.pdf`](./DD_M07L08_prezentacja.pdf)
> - Transkrypcja PDF M07L08: [`DD_M07L08_transkrypcja.pdf`](./DD_M07L08_transkrypcja.pdf)
> - Nagranie audio M07L08: [`DD_M07L08.mp3`](./DD_M07L08.mp3)
> - Skill `/problem-classifier`: [`../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/.agents/skills/problem-classifier/SKILL.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/.agents/skills/problem-classifier/SKILL.md)
> - Praktyczne rozwiązanie zadania i architektura C4/C3/UML:
>   - Raport klasyfikacji: [`../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/klasyfikacja-fazy-i-projekty.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/klasyfikacja-fazy-i-projekty.md)
>   - Diagram C4 (zbiorczy): [`../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c4-fazy-i-projekty.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c4-fazy-i-projekty.md)
>   - Diagramy UML (klasy + sekwencja *write skew*): [`../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagramy-uml-fazy-i-projekty.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagramy-uml-fazy-i-projekty.md)
>   - Diagram C3 — ścieżka RC: [`../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c3-rc-graf-faz-i-zaleznosci.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c3-rc-graf-faz-i-zaleznosci.md)
>   - Diagram C3 — ścieżka T&P: [`../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c3-tp-ukladacz-faz-i-symulator.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c3-tp-ukladacz-faz-i-symulator.md)
>   - Diagram C3 — ścieżka Disguised CRUD: [`../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c3-crud-metadane-projektu-i-etapow.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c3-crud-metadane-projektu-i-etapow.md)
>   - Diagram C3 — kontener Web UI SPA: [`../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c3-webui-ekran-planowania.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c3-webui-ekran-planowania.md)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji i zmiana ekonomii dostarczania kodu przez LLM

Lekcja **M07L08** (prowadzona przez Ignacego Szretera) zamyka cały **Moduł 07 – Klasyfikacja Problemów Modelarskich**, przenosząc taksonomię klas problemów (`CRUD`, `Transformacja i Prezentacja`, `Integracja`, `Rywalizacja o zasoby`) do świata pracy z agentami AI.

W erze narzędzi generujących setki linii kodu na minutę **dobranie odpowiedniej klasy młotka do klasy gwoździa, który chcemy wbić, jest ważniejsze niż kiedykolwiek wcześniej**:
1. **Zmiana ekonomii wytwarzania kodu:** LLM-y drastycznie przyspieszyły produkcję kodu, co jest jednocześnie błogosławieństwem i zagrożeniem. Niedopasowanie architektury do klasy problemu sprawia, że więcej niewłaściwego kodu powstaje w ułamku dawnego czasu.
2. **Brak „sygnału bólu” u AI i zagrożenie wynikające z posłuszeństwa modelu:** Człowiek, który dobierze zły paradygmat (np. zacznie pisać agregat do prostego odczytu), szybko odczuje ból implementacyjny — widząc, że do przetestowania **1 prostej funkcji musi skonfigurować 5 mocków**, zatrzyma się i zmieni decyzję. Model językowy tego bólu nie czuje. Jego pozorna „głupota” nie wynika z nieznajomości wzorców (zna je lepiej niż niejeden senior), lecz z **wbudowanego posłuszeństwa**.
3. **Antywzorzec `ExpenseReportAggregate` (Slajd 9):** Jeśli poprosisz agenta o zaimplementowanie raportu comiesięcznych wydatków w repozytorium, gdzie wszystko zamodelowano jako agregat, otrzymasz `ExpenseReportAggregate` wyposażony w:
   - optymistyczne blokowanie (*Optimistic Locking*),
   - fabrykę,
   - publikowanie zdarzeń domenowych,
   - 4 osobne polityki.
   Kod będzie się kompilował (`✓`), testy będą zielone (`✓`), a układ katalogów idealnie wpisze się w „czystą” architekturę (`✓`), ale rozwiązanie będzie fundamentalnie **niedopasowane do klasy problemu (`✗`)**.
4. **Naczelna teza lekcji (Slajd 10):**
   > **„AI nie obniżyło kosztu złej klasyfikacji. Sprawiło, że szybciej i sowiciej przyjdzie Ci za nią zapłacić.”**

```mermaid
flowchart LR
    subgraph Human["👨‍💻 Człowiek wobec złej klasyfikacji"]
        H1["Próba użycia Agregatu<br/>do prostego raportu / CRUD-a"] --> H2["Sygnał bólu:<br/>1 prosta funkcja = 5 mocków"]
        H2 --> H3["Refleksja i zmiana decyzji<br/>(uproszczenie do funkcji / kontrolera)"]
    end

    subgraph AI["🤖 Posłuszny Agent AI bez procedury /problem-classifier"]
        A1["Zlecenie raportu wydatków<br/>w repozytorium pełnym agregatów"] --> A2["Brak sygnału bólu:<br/>wbudowane posłuszeństwo AI"]
        A2 --> A3["ExpenseReportAggregate:<br/>Optimistic Locking + Fabryka + Eventy + 4 Polityki"]
        A3 --> A4["✓ Kompiluje się | ✓ Testy zielone<br/>✗ Kosztowny dług architektoniczny w 60 sekund"]
    end
```

Rozwiązaniem nie jest liczenie na to, że LLM „sam z siebie zmądrzeje” i zapyta jak senior na code review *„po co tu w ogóle jest agregat?”*, lecz **wbudowanie powtarzalnej procedury wymuszającej refleksję przed generowaniem kodu** — wykorzystanie posłuszeństwa AI do zadawania pytań rozstrzygających w skillu **`/problem-classifier`**.

---

## 2. Przypomnienie 4 klas problemów, ich wzorców i skutków błędnej klasyfikacji (Slajdy 4–6)

Punktem wyjścia jest fundamentalna zasada z `M07L02`: **„Nie każdy `if` w systemie reprezentuje ten sam rodzaj logiki”**.

### 2.1. Cztery klasy problemów modelarskich (Slajd 5)

| Klasa problemu | Metafora i istota | Walidacja i stan | Wzorce implementacyjne |
| :--- | :--- | :--- | :--- |
| **1. CRUD („notatnik”)** | Zapis i odczyt danych dokładnie w tej samej formie, w jakiej je wprowadzono (jak formularz zgody RODO). | Walidacja może być bardzo rozbudowana (pełnoletność, wykluczające się checkboxy), ale sprawdza **wyłącznie dane przesłane w obrębie jednego bieżącego żądania**. | **Kontroler + baza danych** (`Controller -> DB`). |
| **2. Transformacja i Prezentacja (T&P)** | Odczytanie stanu i przekształcenie go w strawną postać (wykres wydatków rodziny per kategoria, raport finansowy, suma spalonych kalorii w tygodniu). | **Stan systemu się nie zmienia** (brak zapisu źródła prawdy). | **Pipeline czystych funkcji** lub **dedykowany Read-Model** (Fasada/BFF, widok zmaterializowany, cache z TTL). |
| **3. Integracja („zlew”)** | Koordynacja między modułami lub zewnętrznymi systemami. Punkt ciężkości leży w kontraktach, kolejności wywołań oraz odporności na awarie i niedostępność usług. | Stan zmienia się poprzez skoordynowane wywołania innych usług; kluczowa obsługa błędów częściowych (*partial failures*). | **Saga** / **Process Manager** (+ *Published Language*, *OHS*, *ACL*). |
| **4. Rywalizacja o zasoby (*Resource Contention — RC*)** | **„Dwa okienka, jeden segregator”**: odpowiedź na pytanie *„czy wolno wykonać operację X?”* zależy od aktualnego stanu w bazie, który w tej samej chwili może zmieniać ktoś inny. | Pracownik w **Okienku 1** sprawdza w **Segregatorze** (uprzednio złożone dokumenty), czy konkretny samochód jest dostępny, podczas gdy w **Okienku 2** drugi pracownik przyjmuje wniosek na **TEN SAM samochód**. Sprawdzenie i zapis muszą być **atomowe**. | **Agregat** (*Aggregate*) + **Optimistic Locking**. |

```mermaid
flowchart TB
    subgraph ContentionMetaphor["Metafora ze Slajdu 5: 'Dwa okienka, jeden segregator' (Rywalizacja o zasoby)"]
        O1["🪟 OKIENKO 1<br/>Wniosek o wypożyczenie<br/>konkretnego modelu samochodu"]
        O2["🪟 OKIENKO 2<br/>Wniosek w tej samej chwili<br/>na TEN SAM samochód"]
        SEG[("🗂️ SEGREGATOR<br/>Uprzednio złożone dokumenty<br/>(współdzielony, mutowalny stan)")]
        AGG["🔒 AGREGAT + Optimistic Locking<br/>Atomowe: Sprawdź w segregatorze + Zapisz decyzję"]

        O1 -- "równoległe żądanie #1" --> AGG
        O2 -- "równoległe żądanie #2" --> AGG
        AGG <== "odczyt i atomowy zapis wersji" ==> SEG
    end
```

### 2.2. Dwa kierunki błędnej klasyfikacji (Slajd 6)

1. **Overengineering (Przeinżynierowanie):** Mnożenie warstw abstrakcji, fabryk, repozytoriów, zdarzeń i agregatów tam, gdzie problem jest zwykłym CRUD-em lub bezstanową transformacją (przypadek `ExpenseReportAggregate`).
2. **Niedocenienie złożoności (*Underengineering*):** Zastosowanie prostego zapisu CRUD bez ochrony niezmienników i kontroli współbieżności tam, gdzie występuje realny wyścig o zasób — skutkujące błędami produkcyjnymi, np. **overbookingiem** (podwójną rezerwacją tego samego zasobu) lub cichym nadpisaniem cudzej pracy (*lost update* / *write skew*).

---

## 3. Anatomia procedury `/problem-classifier` (Slajdy 11–17)

Skill `/problem-classifier` przyjmuje na wejściu wymagania biznesowe w dowolnej postaci:
- opis funkcjonalności lub *user story*,
- notatkę ze spotkania / wywiadu z ekspertem,
- **makietę ekranu UI**,
- **bank dowodów** (`corpus.md` oraz wstępne obszary `areas.md` wygenerowane na etapie ekstrakcji wymagań w `M02L08`).

Procedura działa w dwóch kluczowych krokach analitycznych przed wydaniem werdyktu.

```mermaid
flowchart LR
    IN["📥 Wejście:<br/>User Story / Notatka /<br/>Makieta UI / Bank dowodów"] --> S1["🔍 KROK 1: Skan sygnałów<br/>1. Tabela dla tekstu<br/>2. Tabela dla makiet UI<br/>(granularność = kontrolka!)"]
    S1 --> HYP["💡 Wstępna hipoteza:<br/>Kandydat główny + wtórny"]
    HYP --> S2["❓ KROK 2: Odwrócenie ról<br/>Agent zadaje pytania rozstrzygające<br/>(test mutowalności, test kasowalności,<br/>test blokowania przyszłych operacji)"]
    S2 --> OUT["📋 KROK 3 i 4: Raport klasyfikacji<br/>- Ścieżka dedukcji z cytatami<br/>- Czego NIE robić<br/>- Sugerowane podejście i dekompozycja<br/>- Diagram powiązań + Otwarte pytania"]
```

### 3.1. Krok 1: Skan sygnałów (Tekst + Makiety UI) i Złota Zasada Granularności (Slajd 13)

W pierwszym kroku agent po cichu skanuje materiał wejściowy pod kątem dwóch tabel sygnałowych:

#### A. Tabela sygnałów dla tekstu

| Sygnał w tekście wymagań | Kandydat klasy | Pewność / Dalsza akcja |
| :--- | :--- | :--- |
| Dodaj / Usuń / Zapisz X $\rightarrow$ X zapisane; pola czysto opisowe (`tytuł`, `opis`, `notatki`) | **CRUD** | Wysoka |
| „Wygeneruj”, „pokaż”, „wyświetl”, „raport”, „dashboard”, brak zmiany stanu | **Transformacja i Prezentacja (T&P)** | Wysoka |
| Wiele systemów/modułów, „powiadom X”, „wyślij do Y”, „zależy od modułu Z” | **Integracja** | Wysoka |
| Fizyczny/czasowy zasób („zarezerwuj salę/slot”) + realistyczni współbieżni aktorzy | **Rywalizacja o zasoby (RC)** | Wysoka |
| Unikalność przypisania („tylko jeden właściciel/redaktor”), „sprawdź dostępność”, „zablokuj” bez jasnej informacji o współbieżności | **Rywalizacja o zasoby (RC)** | Średnia — wymaga sondy współbieżności (*concurrency probe*) |
| Mieszanka pól opisowych ORAZ pól rządzonych regułami na jednym ekranie/encji | **Disguised CRUD** | Wymagana dekompozycja na 2 modele |
| Sygnały z 2+ klas w jednym wymaganiu | **Composite (Złożony)** | Klasyfikacja pierwotna + wtórna i dekompozycja |

#### B. Tabela sygnałów dla makiet UI i uniwersalna zasada ze Slajdu 13

> [!IMPORTANT]
> **Uniwersalna zasada analizy UI (Slajd 13):**
> **„Jeden ekran prawie nigdy nie jest tylko jedną klasą problemu. Poziomem granularności przy makiecie UI jest pojedyncza kontrolka, a nie cały ekran!”**
>
> Dwa przyciski umieszczone tuż obok siebie na tym samym ekranie — np. **`[ Zarezerwuj ]`** oraz **`[ Wyślij do ERP ]`** — to sygnały dwóch zupełnie różnych klas problemów: **Rywalizacji o zasoby** oraz **Integracji**.

| Element widoczny na makiecie ekranu | Kandydat klasy | Uwagi analityczne |
| :--- | :--- | :--- |
| Formularz z polami tekstowymi i dropdownami bez warunkowego blokowania; zawsze aktywne przyciski `Zapisz / Edytuj / Usuń` | **CRUD** | Sprawdź, czy zmiana pola nie blokuje operacji innym użytkownikom |
| Tabela, wykres, zagregowane liczby, filtry bez edycji, wyliczone sumy VAT/salda; przyciski `Generuj raport / Eksportuj / Podgląd` | **T&P** | Dane pochodne — nie traktować jako źródła prawdy |
| Wskaźnik dostępności (`3/10`, zielony/czerwony badge `dostępny/zajęty`), ikona kłódki, przyciski `Zarezerwuj / Przypisz / Zablokuj` | **RC (Wysoka)** | Sygnał rywalizacji o ograniczony zasób |
| Przycisk wyszarzony (*greyed out*) lub aktywny warunkowo w zależności od statusu (`Otwarte / W trakcie / Zamknięte`) | **RC (Maszyna stanów)** | Zbadaj, jaki stan bramkuje operację i kto go zmienia |
| Przyciski `Wyślij do ERP/CRM`, `Opublikuj`, `Powiadom`, ikona statusu synchronizacji z systemem zewnętrznym | **Integracja** | Zbadaj scenariusze awarii częściowej i kolejność komunikatów |

### 3.2. Krok 2: Pułapka oceniania po nazwie, Odwrócenie ról i Pytania rozstrzygające (Slajdy 14–17)

#### Pułapka słownictwa (Slajd 14: *„Nie oceniaj po nazwie”*)
Sama obecność słów-kluczy w wymaganiach może wyprowadzić architekta na manowce:
- **`„zarezerwuj” ≠ rywalizacja o zasoby`** — jeśli w systemie „rezerwację” wykonuje wyłącznie jeden administrator w ściśle sekwencyjnym procesie albo nasz system jedynie zapisuje wynik decyzji podjętej przez system zewnętrzny (*„Max 3 times — but not by us”*), nie ma tu wyścigu wymagającego agregatu.
- **`„raport” ≠ brak aktualizacji danych w systemie`** — w żargonie biznesowym „złożenie raportu wydatków” lub „raport dobowy” często oznacza komendę zapisującą nowy dokument lub zamykającą okres rozliczeniowy.

#### Odwrócenie ról (Slajd 16)
W klasycznej pracy z LLM to człowiek zadaje pytania agentowi, czerpiąc z **danych treningowych modelu**. Przy klasyfikacji problemów modelarskich następuje **odwrócenie ról**:
- **To agent zadaje pytania człowiekowi**, ponieważ wiedza rozstrzygająca o klasie problemu (ilu użytkowników klika jednocześnie, co jest źródłem prawdy, czy operacja blokuje inne kroki) **nie istnieje w żadnym zbiorze treningowym** — jest ukryta w **domenie Twojej organizacji**.

```mermaid
flowchart TB
    subgraph Standard["Tradycyjny model pracy z AI"]
        U1["🧑 Ty"] -- "zadajesz pytanie" --> A1["🤖 Agent"]
        A1 -- "czerpie odpowiedź z" --> D1[("📚Wiedza:<br/>Dane treningowe modelu")]
    end

    subgraph Reversed["Odwrócenie ról w /problem-classifier (Slajd 16)"]
        A2["🤖 Agent"] -- "zadaje pytania rozstrzygające" --> U2["🧑 Ty (Ekspert / Architekt)"]
        U2 -- "czerpiesz odpowiedź z" --> D2[("🏢 Wiedza:<br/>Domena Twojej organizacji")]
    end
```

#### Kluczowe pytania rozstrzygające (Slajd 15 + reguły ze skilla)

| Badana granica | Pytanie rozstrzygające (*Discriminator*) | Interpretacja odpowiedzi |
| :--- | :--- | :--- |
| **Test źródła prawdy dla Prezentacji (T&P)** | ***„Czy przy skasowaniu i odbudowie widoku od zera z danych źródłowych ginie bezpowrotnie jakaś informacja?”*** | **Nie, wszystko da się odtworzyć** $\rightarrow$ czyste **T&P** (projekcja / Read Model).<br/>**Tak, część danych żyje tylko tutaj** $\rightarrow$ to nie jest widok T&P, lecz źródło prawdy (**CRUD** lub **RC**). |
| **Test bramkowania dla CRUD vs RC** | ***„Czy zmiana tych danych może w przyszłości odblokować lub zablokować inną operację?”*** | **Nie, nowa wartość tylko wyświetla się na ekranie** $\rightarrow$ **CRUD (Notatnik)**.<br/>**Tak, zmiana statusu/pola decyduje, co wolno zrobić później** $\rightarrow$ **RC (inwariant chronologiczny / maszyna stanów)**. |
| **Test mutowalności (*Mutability Test*) dla CRUD z walidacją vs RC** | ***„Czy dane, które sprawdzam, aby zdecydować czy operacja jest dozwolona, mogą zmienić się w trakcie samego sprawdzania przez równoległe żądanie?”*** | **Nie, wszystkie sprawdzane wartości pochodzą z bieżącego formularza** $\rightarrow$ **CRUD z ciężką walidacją**.<br/>**Tak, sprawdzam stan w bazie modyfikowany współbieżnie** $\rightarrow$ **Rywalizacja o zasoby (Agregat)**. |
| **Test atomowości reguł (*Step C — Atomicity Probe*)** | ***„Gdybyśmy sprawdzili te reguły w dwóch osobnych momentach zamiast atomowo, czy ktoś mógłby w międzyczasie zmienić stan i doprowadzić do błędu biznesowego?”*** | **Tak** $\rightarrow$ reguły są splecione i muszą leżeć w **jednej granicy transakcyjnej (jednym Agregacie)**.<br/>**Nie** $\rightarrow$ reguły są niezależne (możliwe osobne modele). |

---

## 4. Część warsztatowa (Demo z lekcji): Klasyfikacja obszaru `Fazy i etapy projektu` w `SmartSchedule` (Slajdy 19–27)

W demonstracji Ignacy uruchamia skilla poleceniem:
```text
/problem-classifier sklasyfikuj obszar faz i projektów z pliku areas.md, dodatkowe cytaty i opisy znajdują się w pliku corpus.md
```
Model skanuje obszar `fazy_i_etapy_projektu` i od razu zauważa sygnały z co najmniej trzech klas naraz: **drzewo etapów (zapis)**, **algorytm układający fazy (wyliczenie)**, **harmonogram (projekcja)** oraz **zaczep o alokację zasobów**. Aby zamknąć luki w korpusie, agent zadaje 4 pytania.

### 4.1. Cztery pytania zadane przez agenta i dwa wnioski z plików (Slajdy 20–24)

| # | Kategoria / Pytanie agenta | Wybrana odpowiedź / Źródło | Implikacja architektoniczna w ścieżce dedukcji |
| :-: | :--- | :--- | :--- |
| **1** | **Współbieżność (Test mutowalności):** *Kto edytuje drzewo etapów jednego projektu i czy dwie zmiany mogą trafić jednocześnie?* | **`2. Kilka osób na tym samym drzewie`** (PM i dyrektor lub kilku PM-ów równolegle dodaje etapy i zmienia zależności) | **Test mutowalności zdany** — dane sprawdzane przy decyzji *„czy ta zmiana jest dozwolona”* mogą zmienić się w trakcie sprawdzania $\rightarrow$ potwierdzone **Resource Contention (RC)**, a nie CRUD z walidacją. |
| **2** | **Bramka statusu:** *Czy status projektu/etapu (`wystartowano`, `zaparkowano`, `zamknięcie`) bramkuje edycję drzewa?* | **`2. Tak – po starcie etap jest zablokowany`** (wystartowany/zamknięty etap nie może zmienić czasu trwania ani zależności) | **Inwariant chronologiczny** obok inwariantów strukturalnych danych $\rightarrow$ maszyna stanów wewnątrz tego samego agregatu (*„nie można dodać zależności do etapu, który wystartował”*). |
| **3** | **Harmonogram (Test kasowalności):** *Czy harmonogram (`stage dates calculated`, `project end date calculated`) da się w każdej chwili odtworzyć od zera?* | **`1. Tak, w pełni wyliczalny`** (z drzewa etapów + daty startu + czasów trwania nic nie ginie po skasowaniu harmonogramu) | Harmonogram **nie jest źródłem prawdy** $\rightarrow$ czyste **Transformation & Presentation (T&P)**, projekcja kasowalna i odtwarzalna. |
| **4** | **Zasób w etapie:** *Co dokładnie robi `Add resource to stage` / `reallocate resources` w TYM obszarze?* | **`5. Blokuje zasoby, ale w innym module`** (deklaracja zapotrzebowania w planie; blokada dzieje się w module Alokacji) | Rezerwacja to **RC cudzego agregatu** $\rightarrow$ z perspektywy planu projektu jest to **granica integracyjna (*Integration*)**, a nie własny inwariant transakcyjny. |
| **5** | *(Wywnioskowane samodzielnie z `user-answers.md` C3)*: *Czy algorytm układający fazy zapisuje układ?* | *„System suggests; human approves any change”* | Algorytm nic nie zapisuje $\rightarrow$ czysty **T&P**; zapis następuje dopiero po akceptacji człowieka jako komenda do agregatu. |
| **6** | *(Wywnioskowane samodzielnie z `process level.es.md` Stages #9)*: *Czy `date >= now` to reguła stanowa?* | Walidacja wejścia względem zegara systemowego | Sprawdzenie względem zegara, a nie współdzielonego mutowalnego stanu w bazie $\rightarrow$ **nie tworzy RC**. |

> [!TIP]
> **Dlaczego transparentna ścieżka dedukcji jest tak ważna?**
> Jak podkreśla Ignacy: *„Nie mamy problemu z tym, żeby w projektowaniu rozwiązania wspomogła nas sztuczna inteligencja. Problem mamy wtedy, gdy zabraknie przestrzeni do użycia inteligencji ludzkiej.”* Jawna tabela dedukcji oparta na cytatach z wymagań pozwala architektowi błyskawicznie zrewidować rozumowanie modelu i wyłapać ewentualne halucynacje.

### 4.2. Sekcja „Czego nie robić” i nawiązanie do `M07L07` (Slajd 25)

Raport generuje listę 5 przestróg przed antywzorcami, które posłuszny LLM bez skilla zaimplementowałby bez mrugnięcia okiem:
1. **Nie wciągaj harmonogramu do agregatu:** Wyliczone daty etapów i data końca projektu są w 100% pochodne. Trzymane w agregacie zamieniają każdą edycję czasu trwania w wielki zapis i sprawiają, że zmiana reguł liczenia dat wymusza modyfikację agregatu (mieszanie **T&P** z **RC**).
2. **Nie wciągaj algorytmu układania faz do agregatu (bezpośrednie nawiązanie do `M07L07`!):** To dokładnie wzorzec *„policy computation + limit enforcement”* (stabilna logika + zmienne domknięcie z `M07L07`). Czysta funkcja liczy propozycję, a agregat tylko przyjmuje zatwierdzony wynik w komendzie `ApplyProposedOrdering` i re-waliduje go. Wepchnięcie algorytmu do agregatu oznaczałoby nietestowalny agregat oraz uderzanie w model transakcyjny przy każdej zmianie funkcji celu.
3. **Nie rezerwuj zasobów w transakcji planu projektu:** Transakcja nigdy nie może objąć dwóch agregatów. Plan zapisuje zapotrzebowanie i publikuje zdarzenie `StageResourceDemanded`, a moduł Alokacji odpowiada asynchronicznie zdarzeniem `ResourcesAcquired` lub `ResourcesNotAcquired (-> demand queued)`. Brak zasobu to normalny stan biznesowy planu, a nie błąd zapisu!
4. **Nie rób z trybu ręcznego (`manual mode`) osobnej encji:** To zwykła flaga (`manual-lock`) na etapie wewnątrz agregatu `ProjectPlan`, mówiąca, że przeliczenie nie może nadpisać ręcznie zablokowanego terminu.
5. **Nie modeluj „proponowanych faz” jako trwałego stanu projektu:** Propozycja jest efemeryczna — gdybyś ją zapisał w bazie, musiałbyś utrzymywać jej spójność z drzewem etapów, które w tym samym czasie zmienia się pod nią.

### 4.3. Diagram powiązań i sugerowana dekompozycja z lekcji (Slajdy 25–26)

```mermaid
flowchart TB
    subgraph PlanBoundary["Granica transakcyjna planu (Resource Contention)"]
        PP["🔒 ProjectPlan (RC / Agregat)<br/>drzewo etapów · fazy · zależności<br/>czasy trwania · statusy · flagi manual-lock<br/>— Optimistic Locking —"]
    end

    subgraph TPZone["Strefa wyliczeń i projekcji (Transformation & Presentation)"]
        SCHED["📊 Harmonogram (T&P)<br/>stage dates · project end date<br/>← kasowalny, odtwarzalny"]
        ALGO["⚡ Algorytm układania faz (T&P)<br/>czysta funkcja zwracająca propozycję"]
    end

    subgraph AllocBoundary["Sąsiedni moduł (Granica Integracyjna -> RC)"]
        ALLOC["🔒 Alokacja i dostępność zasobów<br/>(RC / Agregat w innym module)"]
    end

    HUMAN(["🧑 Człowiek (Planista / PM)"])

    PP -- "PlanChanged / snapshot" --> SCHED
    PP -- "odczyt drzewa etapów" --> ALGO
    ALGO -- "propozycja układu faz" --> HUMAN
    HUMAN -- "zatwierdza: ApplyProposedOrdering<br/>(re-walidacja w agregacie z Optimistic Locking)" --> PP

    PP -- "StageResourceDemanded<br/>(Published Language)" --> ALLOC
    ALLOC -- "ResourcesAcquired /<br/>ResourcesNotAcquired -> demand queued" --> PP
```

#### Tabela: Sugerowana dekompozycja (Slajd 25)

| Komponent | Klasa problemu | Uzasadnienie architektoniczne |
| :--- | :--- | :--- |
| **Drzewo etapów i faz** (`Define stages (tree)`, `stages parallelized`, `edit stage duration`, zależności, statusy, `[manual mode]` lock) | **Resource Contention (RC)** | Wielu redaktorów na wspólnym stanie (odp. 1), splecione inwarianty strukturalne + chronologiczne (odp. 2) — sprawdzenie i zapis muszą być atomowe w agregacie `ProjectPlan`. |
| **Algorytm układający fazy** (*„układa mi te fazy, patrzy na te etapy”*, hot zone *„what is the order of stages?”*) | **Transformation & Presentation (T&P)** | Czyta drzewo, zwraca propozycję, nic nie zapisuje (`C3`: system podpowiada, człowiek zatwierdza komendą `ApplyProposedOrdering`). |
| **Harmonogram** (`stage dates (schedule) calculated`, `project end date calculated`, `later stages dates calculated`) | **Transformation & Presentation (T&P)** | W pełni wyliczalny (odp. 3) — kasowalna i odtwarzalna projekcja, nigdy nie jest źródłem prawdy dla komend. |
| **Zapotrzebowanie zasobowe etapu** (`Add resource to stage`, `reallocate resources`) | **Integration** | Blokada dzieje się w module Alokacji (odp. 4) — komunikacja przez *Published Language* (`StageResourceDemanded`), obsługa awarii częściowej i kolejkowania (`demand queued`). |
| *`resource training / moving from other project simulated`* | *Poza obszarem* | Należy do osobnego obszaru symulacji zasobowych. |

#### Dwie fundamentalne korzyści z dekompozycji według klas problemów:
1. **Korzyść dla człowieka (SRP / Responsibility-Driven Design):** Pilnujemy zasady z `M07L02`, aby **jeden element w kodzie zawierał tylko jeden typ logiki**. Ponieważ każda klasa problemu zmienia się z zupełnie innych powodów (algorytm układania faz zmienia się, gdy biznes szuka lepszej heurystyki; agregat zmienia się tylko przy zmianie twardych reguł spójności), kod jest radykalnie łatwiejszy w testowaniu i utrzymaniu.
2. **Korzyść dla pracy z LLM (ekonomia okna kontekstowego):** Gdy kod jest fizycznie rozdzielony według klas problemów, agent AI przy wprowadzaniu nowej funkcji (np. zmianie algorytmu układania faz) **edytuje znacznie mniejszą liczbę plików** i nie zaśmieca swojego okna kontekstowego kodem transakcyjnym agregatu czy obsługą integracji.

### 4.4. Otwarte pytania przed modelowaniem i kolejne kroki (Slajdy 27 i 29)

Na koniec raport z lekcji zostawia zespołowi **5 otwartych pytań domenowych** (Slajd 27), których nie da się wywnioskować bez decyzji biznesu:
1. **Napięcie między ręcznymi datami (`manual mode` z C1) a pełną wyliczalnością harmonogramu (odp. 3):** jeśli ręcznie ustawione daty siedzą w drzewie etapów wewnątrz agregatu jako źródło prawdy, to harmonogram wyliczany z nich pozostaje czystą projekcją T&P; gdyby jednak były zapisywane bezpośrednio w harmonogramie poza drzewem, harmonogram przestałby być czystą projekcją.
2. **Zasięg blokady po starcie etapu (odp. 2):** czy zablokowany jest tylko sam wystartowany etap, cała jego faza, czy tylko krawędzie wchodzące? (Decyduje o tym, ile inwariantów żyje w jednym agregacie).
3. **Funkcja celu układania faz (`G5` w `areas.md`) i zależności między nieprzyległymi fazami:** dopóki nie jest zamknięta, tym bardziej należy trzymać algorytm poza agregatem.
4. **Czy automatyczna polityka ryzyka (`risk policy (weekly) -> resource automatically added`) pisze bezpośrednio do planu, czy tylko proponuje zmianę?** Jeśli pisze bez udziału człowieka, dochodzi drugi równoległy pisarz i zmienia się profil konfliktów *Optimistic Lockingu*.
5. **Kontrakt symulacji *what-if* (`G6`):** czy pracuje na niemutowalnym snapshocie planu, czy na żywym agregacie?

#### Co robimy po klasyfikacji? Mapa kolejnych kroków (Slajd 29)

```mermaid
flowchart LR
    CLASS["🎯 Wynik klasyfikacji<br/>/problem-classifier"] --> RC_NEXT["🔒 RYWALIZACJA O ZASOBY<br/>👉 Heurystyki granic agregatu (Moduł 09)"]
    CLASS --> TP_NEXT["📊 PREZENTACJA / TRANSFORMACJA<br/>👉 Wzorzec CQRS i modele do odczytu (M10L01, M10L02)"]
    CLASS --> CRUD_NEXT["📝 CRUD<br/>👉 Tutorial najpopularniejszego frameworka (M10L05)"]
    CLASS --> INT_NEXT["🔗 INTEGRACJA<br/>👉 Wzorce komunikacji w systemach rozproszonych<br/>Enterprise Integration Patterns (Hohpe, Woolf)"]
```

---

## 5. Praktyczna weryfikacja: Analiza naszego własnego uruchomienia skilla `/problem-classifier` i architektury C4/C3/UML

Przed obejrzeniem lekcji samodzielnie uruchomiliśmy skilla `/problem-classifier` na plikach [`areas.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/areas.md) oraz [`corpus.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/corpus.md) w katalogu [`zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/), a następnie rozwinęliśmy wynik w kompletny zestaw diagramów architektonicznych C4, C3 oraz UML.

### 5.1. Porównanie naszego raportu z oficjalnym wynikiem z lekcji (~90% zbieżności rdzenia!)

Zestawienie naszego artefaktu [`klasyfikacja-fazy-i-projekty.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/klasyfikacja-fazy-i-projekty.md) z wynikiem Ignacego ze slajdów 20–27 pokazuje niemal identyczne rozpoznanie rdzenia architektonicznego oraz kilka bardzo ciekawych różnic wynikających z naszych odpowiedzi na pytania rozstrzygające:

| Wymiar porównania | Oficjalne demo z lekcji (Slajdy 20–27) | Nasze uruchomienie (`klasyfikacja-fazy-i-projekty.md`) | Wnioski z porównania |
| :--- | :--- | :--- | :--- |
| **Główna klasa problemu (Struktura faz i zależności)** | **Resource Contention (RC)** — agregat `ProjectPlan` z *Optimistic Lockingiem*. | **Resource Contention (RC)** — agregat `ProjectPhasePlan` z *Optimistic Lockingiem*. | **100% zgodności:** współbieżna edycja grafu przez wielu PM-ów/dyrektora wymaga atomowej ochrony niezmienników w agregacie. |
| **Algorytm układania faz i wyliczanie dat (Harmonogram / Symulacja)** | **Transformation & Presentation (T&P)** — dwie czyste funkcje poza agregatem + zatwierdzenie komendą `ApplyProposedOrdering`. | **Transformation & Presentation (T&P)** — bezstanowy potok `PhaseArranger & StartDateSimulator` za `PhaseSimulationFacade` + zatwierdzenie komendą `applyProposedArrangement`. | **100% zgodności:** pełne oddzielenie zmiennej heurystyki układania faz (domknięcia z `M07L07`) od transakcyjnego agregatu. |
| **Konkretny scenariusz wyścigu (*Write Skew*)** | Ogólne stwierdzenie wyścigu wielu redaktorów na drzewie etapów. | Jawny scenariusz w pytaniu #6 i na diagramie sekwencji UML: **Manager A przenosi etap X z fazy 1 do fazy 2 (`version=4`), a Manager B w tej samej chwili dodaje zależność etapu z fazy 2 od etapu X (`version=4`)**. | Nasz raport poszedł o krok głębiej w **Step C (test atomowości)**, pokazując klasyczny *write skew*, w którym każda operacja osobno wygląda lokalnie poprawnie, ale złożone razem łamią niezmiennik niezależności etapów w fazie 2! |
| **Cykl życia realizacji (`Wystartowano` / `Zaparkowano`) vs Disguised CRUD** | Włączono bramkę statusu (`po starcie etap zablokowany`) jako inwariant chronologiczny do agregatu `ProjectPlan`. | Zawężono granicę do fazy planowania struktury (pytania #4 i #5), a zamiast tego wykryto **Disguised CRUD** (pytanie #8) dla pól opisowych (`nazwa`, `opis`, `notatki`). | **Świetne uzupełnienie:** wydzielenie `Project & Stage Metadata (CRUD)` na osobną ścieżkę `Controller -> DB` chroni agregat przed fałszywymi błędami `409 Conflict` (*Optimistic Locking*), gdy ktoś poprawia literówkę w opisie etapu podczas pracy planisty nad grafem! |
| **Związek z zasobami** | Zapis zapotrzebowania emituje zdarzenie `StageResourceDemanded` do modułu Alokacji (**Integration**). | Zapis planu utrwala tylko profil zapotrzebowania bez rezerwacji, a symulator czyta `ResourceAvailabilityProjection` (**T&P Read Model**). | Wynika bezpośrednio z różnych odpowiedzi na pytanie o moment blokady zasobów (w obu podejściach poprawnie **zakazano blokowania zasobów wewnątrz transakcji planu projektu**). |

### 5.2. Przegląd wygenerowanej przez nas architektury (C4, UML, 4x C3)

Nasze opracowanie w katalogu [`zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/) przekłada werdykt skilla `/problem-classifier` na kompletny projekt techniczny:

1. **[`diagram-c4-fazy-i-projekty.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c4-fazy-i-projekty.md) (Widok zbiorczy komponentów):**
   - Pokazuje rozszczepienie jednego **Modułu Planowania Projektów** na trzy odizolowane ścieżki architektoniczne: **Ścieżkę RC** (`ProjectPhasePlanController -> PlanCommandHandler -> ProjectPhasePlan -> ProjectPhasePlanRepository -> project_phase_plans (version)`), **Ścieżkę T&P** (`PhaseSimulationFacade -> PhaseArranger & StartDateSimulator`) oraz **Ścieżkę Disguised CRUD** (`ProjectMetadataController -> project_metadata / stage_metadata`).
2. **[`diagramy-uml-fazy-i-projekty.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagramy-uml-fazy-i-projekty.md) (Diagram Klas UML + Diagram Sekwencji UML):**
   - **Diagram Klas UML** zestawia obok siebie *building blocki* dopasowane do każdej klasy problemu: agregat `ProjectPhasePlan` z metodami `assertNoIntraPhaseDependencies()`, `assertValidCrossPhaseDependencies()`, `assertAcyclicGraph()` oraz `applyProposedArrangement()`; bezstanowe funkcje `PhaseArrangementAlgorithm` i `StartDateSimulator`; oraz płaski `ProjectMetadataController`.
   - **Diagram Sekwencji UML** wizualizuje w czasie trzy przepływy: bezstanową symulację T&P, kolizję współbieżnego zapisu przy `expectedVersion=4` kończącą się `UPDATE ... SET version = 5 WHERE version = 4 (0 rows -> 409 Conflict)` dla Managera B, oraz całkowicie bezkolizyjny zapis `PUT /stages/stageX/metadata` na ścieżce Disguised CRUD.
3. **[`diagram-c3-rc-graf-faz-i-zaleznosci.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c3-rc-graf-faz-i-zaleznosci.md) (Detale komponentu Resource Contention):**
   - Wewnętrzna anatomia ścieżki transakcyjnej z wydzieleniem `PhaseGraphInvariantValidator` (czystej polityki domenowej weryfikującej DAG i niezależność wewnątrz fazy) oraz lekkiego adaptera odczytu `PlanSnapshotQueryAdapter`, który pozwala odczytać zatwierdzony graf bez blokowania i bez hydracji agregatu.
4. **[`diagram-c3-tp-ukladacz-faz-i-symulator.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c3-tp-ukladacz-faz-i-symulator.md) (Detale komponentu Transformation & Presentation):**
   - Wewnętrzna budowa potoku czystych funkcji: `WhatIfScenarioOverlay` (nakładający w pamięci tymczasowe zmiany „co-jeśli” z UI) $\rightarrow$ `PhaseArrangementPipeline` $\rightarrow$ `StartDateSimulator` $\rightarrow$ `ProposedSchedulePresenter`, zasilana odczytami z `PlanStructureReadClient` i `ResourceAvailabilityReadClient`.
5. **[`diagram-c3-crud-metadane-projektu-i-etapow.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c3-crud-metadane-projektu-i-etapow.md) (Detale komponentu Disguised CRUD):**
   - Celowo płaska architektura (`ProjectMetadataController` / `StageMetadataController` $\rightarrow$ `MetadataRequestValidator` $\rightarrow$ `MetadataTableGateway` $\rightarrow$ tabele `project_metadata`, `stage_metadata` bez kolumny `version` harmonogramu).
6. **[`diagram-c3-webui-ekran-planowania.md`](../zadania-kodowe/klasyfikacja-prolemow-modelarskich-llm/diagram-c3-webui-ekran-planowania.md) (Praktyczna realizacja zasady ze Slajdu 13 na froncie SPA):**
   - Doskonała ilustracja zasady ***„jeden ekran ≠ jedna klasa problemu (granularność na poziomie kontrolki)”***: kontener `ProjectPlanningWorkspace` łączy na jednym ekranie trzy niezależne strefy kontrolek rozmawiające z trzema osobnymi kanałami backendowymi:
     - **Strefę RC:** `PhaseGraphEditor` + `OptimisticConflictBanner` (wysyłające komendy z `If-Match / expectedVersion`),
     - **Strefę T&P:** `PhaseProposalAndSimulationPanel` + `SimulatedTimelineOverlay` (gdzie dopiero przycisk *„Zatwierdź układ”* przekazuje wyliczoną propozycję jako komendę do klienta RC!),
     - **Strefę CRUD:** `StageAndProjectMetadataForm` (zapisującą opisy i notatki przez `MetadataCrudClient` bez przeładowywania grafu i bez podbijania jego wersji).

---

## 6. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi)

1. **Dlaczego w erze dużych modeli językowych (LLM) koszt błędnej klasyfikacji problemu modelarskiego wzrósł, zamiast zmaleć, i co obrazuje antywzorzec `ExpenseReportAggregate`?**
   - **Odpowiedź:** LLM-y radykalnie przyspieszyły wytwarzanie kodu, ale nie posiadają ludzkiego „sygnału bólu” (człowiek, widząc że do przetestowania 1 prostej funkcji musi skonfigurować 5 mocków, orientuje się, że dobrał zły paradygmat). Z powodu **wbudowanego posłuszeństwa** agent AI poproszony o raport miesięcznych wydatków w repozytorium zdominowanym przez agregaty posłusznie wygeneruje `ExpenseReportAggregate` z optymistycznym blokowaniem, fabryką, publikacją zdarzeń i 4 politykami. Choć kod się kompiluje, a testy są zielone, powstaje ogromny dług architektoniczny niedopasowany do klasy problemu — dlatego za złą klasyfikację płaci się z AI szybciej i więcej.

2. **Jakie są 4 główne klasy problemów modelarskich wyróżniane w procedurze `/problem-classifier`, czym charakteryzują się ich reguły i jakie wzorce implementacyjne im odpowiadają?**
   - **Odpowiedź:** 1) **CRUD („notatnik”)** — zapis i odczyt danych w tej samej formie; może zawierać bardzo złożoną walidację, ale sprawdza ona wyłącznie dane przesłane w bieżącym żądaniu; implementacja: **kontroler + baza danych**. 2) **Transformacja i Prezentacja (T&P)** — odczyt i przekształcenie danych do widoku/raportu bez zmiany stanu systemu; implementacja: **pipeline czystych funkcji** lub **dedykowany Read-Model** (BFF, widok zmaterializowany, cache z TTL). 3) **Integracja („zlew”)** — koordynacja wywołań, kontraktów, kolejności i odporności na awarie pomiędzy modułami lub systemami zewnętrznymi; implementacja: **Saga / Process Manager**. 4) **Rywalizacja o zasoby (*Resource Contention — RC*)** — metafora *„dwóch okienek i jednego segregatora”*, gdzie odpowiedź na pytanie *„czy operacja jest dozwolona?”* zależy od współdzielonego stanu w bazie modyfikowanego współbieżnie przez inne żądania; implementacja: **Agregat + Optimistic Locking**.

3. **Jak brzmi uniwersalna zasada analizy makiet UI ze Slajdu 13 i dlaczego nie wolno klasyfikować problemów po samych nazwach na przyciskach lub w wymaganiach?**
   - **Odpowiedź:** Uniwersalna zasada głosi: **„Jeden ekran prawie nigdy nie jest tylko jedną klasą problemu — poziomem granularności przy makiecie UI jest pojedyncza kontrolka, a nie cały ekran”** (np. stojące obok siebie przyciski `Zarezerwuj` i `Wyślij do ERP` reprezentują odpowiednio Rywalizację o zasoby oraz Integrację, a pola opisowe obok pól strukturalnych tworzą *Disguised CRUD*). Nie wolno też oceniać klasy po samej nazwie, ponieważ słowo *„zarezerwuj”* bez współbieżnych aktorów (lub gdy limit egzekwuje zewnętrzny system) nie oznacza jeszcze rywalizacji o zasoby, a słowo *„raport”* nie gwarantuje braku aktualizacji stanu w systemie.

4. **Na czym polega „odwrócenie ról” w drugim kroku skilla `/problem-classifier` i jakie pytania rozstrzygające pozwalają odróżnić Prezentację (T&P), CRUD oraz Rywalizację o zasoby (RC)?**
   - **Odpowiedź:** **Odwrócenie ról** polega na tym, że to agent AI zadaje pytania człowiekowi, a nie człowiek agentowi — ponieważ wiedza o klasie problemu nie znajduje się w danych treningowych modelu, lecz jest ukryta w domenie organizacji. Kluczowe pytania rozstrzygające to: 1) **Dla Prezentacji (test źródła prawdy / kasowalności):** *„Czy po skasowaniu tego widoku/harmonogramu i odbudowaniu go od zera z danych źródłowych ginie bezpowrotnie jakaś informacja?”* (jeśli nie $\rightarrow$ T&P); 2) **Dla CRUD vs RC (test bramkowania):** *„Czy zmiana tych danych może w przyszłości odblokować lub zablokować wykonanie innej operacji?”* (jeśli tak $\rightarrow$ inwariant chronologiczny / RC); 3) **Dla CRUD z walidacją vs RC (test mutowalności):** *„Czy dane sprawdzane podczas walidacji mogą zmienić się w tym samym ułamku sekundy przez równoległe żądanie?”* (jeśli tak $\rightarrow$ sprawdzenie i zapis muszą być atomowe w Agregacie).

5. **Jak w demonstracji z lekcji został zdekomponowany obszar `Fazy i etapy projektu` w `SmartSchedule` i jak zasada ta łączy się z lekcją `M07L07` o łączeniu klas problemów?**
   - **Odpowiedź:** Obszar został rozbity na cztery części: 1) **Drzewo etapów, faz, zależności i statusów (`ProjectPlan`)** jako **Resource Contention (Agregat z Optimistic Lockingiem)**, 2) **Algorytm układania faz** jako bezstanowa **Transformacja (T&P)**, która jedynie wylicza propozycję, a po zatwierdzeniu przez człowieka przekazuje ją komendą `ApplyProposedOrdering` do re-walidacji w agregacie, 3) **Harmonogram (`stage dates`, `project end date`)** jako w pełni wyliczalna i kasowalna projekcja **T&P** odświeżana po zdarzeniu `PlanChanged`, oraz 4) **Przypisanie zasobu do etapu** jako **Integracja** z modułem Alokacji przez *Published Language* (`StageResourceDemanded` $\rightarrow$ `ResourcesAcquired / ResourcesNotAcquired`). Wydzielenie algorytmu układania faz poza agregat stanowi bezpośrednią realizację metamodelu z `M07L07`: stabilna logika zmiany stanu mieszka w agregacie, a zmienna heurystyka układania etapów (domknięcie / polityka) pozostaje czystą funkcją poza nim.

6. **Jakie dwie korzyści — jedną dla człowieka, a drugą dla pracy z dużymi modelami językowymi — daje dekompozycja modułu według klas problemów technicznych?**
   - **Odpowiedź:** 1) **Dla człowieka (inżynieria oprogramowania):** realizuje zasadę *Single Responsibility Principle* (SRP) oraz *Responsibility-Driven Design* z `M07L02`, gwarantując, że jeden element kodu zawiera wyłącznie jeden typ logiki i zmienia się tylko z jednego powodu (co radykalnie upraszcza testowanie, np. czyste testy wejście–wyjście dla algorytmu T&P bez mockowania bazy). 2) **Dla pracy z LLM (ekonomia kontekstu):** gdy odpowiedzialności są odseparowane w osobnych komponentach, model językowy przy wdrażaniu zmian musi odczytać i zmodyfikować znacznie mniejszą liczbę plików, dzięki czemu nie zaśmieca swojego okna kontekstowego niepowiązanym kodem transakcyjnym czy integracyjnym.

7. **Co wniosło nasze własne, praktyczne uruchomienie skilla `/problem-classifier` (wraz z diagramami C4, C3 i UML) w stosunku do demonstracji z lekcji?**
   - **Odpowiedź:** Poza pełnym potwierdzeniem rdzenia architektonicznego (`ProjectPhasePlan` jako agregat **RC** + `PhaseArranger & StartDateSimulator` jako potok czystych funkcji **T&P** zatwierdzany komendą `applyProposedArrangement`), nasze rozwiązanie: 1) wyodrębniło ścieżkę **Disguised CRUD** dla metadanych opisowych (`nazwa`, `opis`, `notatki` projektu i etapów zapisywane bezpośrednio przez `ProjectMetadataController -> DB` z pominięciem kolumny `version` agregatu, co eliminuje fałszywe konflikty `409 Conflict` przy edycji tekstów), 2) udokumentowało na diagramie sekwencji UML konkretny scenariusz wyścigu typu **write skew** przy `version=4` (równoległe przeniesienie etapu X do fazy 2 przez Managera A oraz dodanie zależności w fazie 2 do etapu X przez Managera B), oraz 3) rozbiło na diagramie C3 pojedynczy ekran **Web UI SPA** na trzy niezależne strefy kontrolek (`PhaseGraphEditor` dla RC, `PhaseProposalAndSimulationPanel` dla T&P oraz `StageAndProjectMetadataForm` dla CRUD).
