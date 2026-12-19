# Moduł 07, Lekcja 03: Jak rozpoznawać - CRUD

> **Powiązane materiały:**
> - Mapa całego szkolenia: [`../DD_DomainDrivers_mapa.png`](../DD_DomainDrivers_mapa.png)
> - Prezentacja M07L03: [`DD_M07L03_prezentacja.pdf`](./DD_M07L03_prezentacja.pdf)
> - Transkrypcja PDF M07L03: [`DD_M07L03_transkrypcja.pdf`](./DD_M07L03_transkrypcja.pdf)
> - Transkrypcja zbiorcza M07L03: [`DD_M07_transkrypcje.md`](./DD_M07_transkrypcje.md#L73-L140)
> - Nagranie audio M07L03: [`DD_M07L03.mp3`](./DD_M07L03.mp3)
> - Kod `SmartSchedule` (`Planning`): [`project.py`](../python/smartschedule/planning/project.py), [`project_card.py`](../python/smartschedule/planning/project_card.py)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji

Lekcja **M07L03** rozpoczyna przegląd konkretnych **klas problemów modelarskich** od najbardziej powszechnej, a jednocześnie najczęściej przeinżynierowywanej lub błędnie łączonej z domeną klasy: **CRUD** (nazywanej na potrzeby szkolenia zamiennie **Notatką** — *CRUD / Note*).

Autorzy pokazują dwie kluczowe rzeczy:
1. **Jak rozpoznać prawdziwy CRUD** na tablicy Event Stormingu i nie wpadać w *overengineering* (*„nakładanie gaci przez głowę”*).
2. **Jak obsłużyć CRUD zakamuflowany** — gdy na jednym ekranie mieszają się pola-notatki (bez reguł biznesowych) z polami głębokiej domeny (np. maszyną stanów). Odpowiedź na pytanie *„Jak połączyć CRUD-a z głęboką domeną?”* brzmi krótko: **„Nie łączyć!”**

W części warsztatowej Sławek i Kuba przeglądają kod `SmartSchedule` (`Planning -> Project` oraz `Resources -> Employee`), odpowiadając na pytania Brajana o brak dziedziczenia po `BaseAggregateRoot`, rolę *optimistic lockingu*, spór o adnotacje ORM/JPA oraz granicę z zewnętrznymi systemami HR/SAP i przyszłym Read Modelem `ProjectCard`.

---

## 2. Heurystyka rozpoznawania CRUD-a na Event Stormingu

### Dwie możliwe przyczyny „płytkiej” tablicy Event Stormingu
Gdy patrzysz na tablicę Event Stormingu procesowego, na której brakuje reguł biznesowych, a cały proces przypomina proste operacje zapisu, edycji i odczytu, masz do czynienia z jedną z **dwóch sytuacji**:
1. **Błąd facylitacji:** modelarz nie przyłożył się do swojej pracy i **nie zadał pytań uszczegółowiających z grupy *Behaving* i *Becoming*** (slajd 5):
   - *Being* (struktura danych) — samo to nie wystarczy!
   - *Becoming* (zmiana istoty): *w co się zmienia? czy to jest łatwo odwracalne?*
   - *Behaving* (zachowanie): *kto zmienia? dlaczego zmienia? jaki jest powód i skutek zmiany? jak często zmienia? czy zmianę można powtórzyć/wycofać? 5 why (UP — dlaczego to jest ważne? DOWN — jaki jest skutek?).*
2. **Prawdziwy problem klasy CRUD:** pytania zostały zadane i faktycznie nie ma tam głębokiej logiki biznesowej ani niezmienników.

### „Nakładanie gaci przez głowę” (*Overengineering*)
- W CRUD-zie mogą istnieć proste warunki walidacji, ale dalej **jedyne, czego potrzebujesz, to kontroler operujący na połączeniu do bazy danych**.
- Dokładanie tutaj wielu warstw pośredniczących, heksagonów, fasad i mapowań to **overengineering**, czyli po polsku **„nakładanie gaci przez głowę”**.
- **Co jeśli ten CRUD kiedyś skomplikuje się i urośnie w głęboką domenę?** Wtedy bez problemu **wyniesiesz kod z kontrolera do warstw niższych** — to jest **najprostszy możliwy refaktoring**. Nie ma sensu płacić kosztu złożoności z góry „na wszelki wypadek”.

### Metafora „Notatki” (*CRUD / Note*, slajd 13)
Na potrzeby szkolenia słowa **CRUD** i **Notatka** używane są wymiennie, ponieważ notatka idealnie oddaje naturę tej klasy problemu:
- **Najpierw zapisujesz, potem odczytujesz dokładnie to samo**, co zostało zapisane.
- Możesz dowolnie zmieniać treść, dopisywać albo po prostu **wyrywać kartki z notatnika** — nie ma tu reguł dziedzinowych broniących spójności stanu.

---

## 3. CRUD zakamuflowany — jak połączyć CRUD z głęboką domeną?

### Scenariusz z makiety ekranu (slajdy 6–12)
Częsty przypadek w aplikacjach biznesowych: na jednym ekranie edycji dokumentu znajdują się obok siebie dwa zupełnie różne światy (wyobraź sobie liczbę pól każdego typu pomnożoną przez 10):
- **Pola-notatki (CRUD — brak reguł biznesowych):** tytuł, opis, treść, a także kolekcja osób przypisanych do powiadomienia w razie zmian. Nie wpływają na żadne reguły; dodatkowo użytkownik może chcieć edytować je z innych miejsc (np. wprost z listy dokumentów dla wygody).
- **Pola ze złożoną logiką (Głęboka domena):** status i autor — objęte np. **maszyną stanów**, która decyduje, kto i kiedy może być autorem oraz jakie przejścia są legalne.

### Odruch wytrenowany przez frameworki (Antywzorzec)
Naiwny odruch podpowiada stworzenie jednej klasy `Document` z wszystkimi polami odpowiadającymi kontrolkom na ekranie, a następnie przepychane pól-notatek przez kolejne warstwy / heksagony i przepakowywanie ich po drodze w DTO i modele prezentacyjne — tylko po to, by je zapisać i odczytać.

### Właściwe rozwiązanie: **„Nie łączyć!”**
1. **Dwa osobne modele:**
   - **Deskryptor dokumentu (CRUD / Notatka)** dla operacji zapisu/odczytu pól bez reguł.
   - **Maszyna stanów (Głęboka domena)** dla operacji domenowych (status, autor, reguły przejść).
2. **Dwie osobne tabele w bazie danych:**
   - Trzymanie obu modeli w jednej tabeli SQL to **„niepotrzebne kuszenie stażystów”** (pokusa, by za kilka miesięcy znów zlepić oba modele w jedną god-klasę `Document`).
   - Argument wydajnościowy zazwyczaj odpada: **pobranie danych z jednej czy dwóch tabel, gdy połączenie do bazy danych jest już otwarte, to pomijalna różnica w większości przypadków** (wyjątki przy ekstremalnej skali omawiane są w dalszej części kursu).

### Czysta komunikacja na granicy CRUD $\leftrightarrow$ Maszyna Stanów

```mermaid
flowchart LR
    UI["Ekran dokumentu / Lista"] --> CRUD["Deskryptor Dokumentu<br/>(CRUD / Notatka)<br/>tytuł, opis, treść, osoby"]
    UI --> SM["Maszyna Stanów<br/>(Głęboka domena)<br/>status, autor, reguły"]
    CRUD -- "1. Czy wolno edytować?<br/>canEdit() ✅<br/>(NIE: getState() ❌)" --> SM
    CRUD -- "2. Coś się zmieniło:<br/>edited(co_zmieniono) ✅<br/>(NIE: changeState() ❌<br/>bez wartości notatki)" --> SM
    CRUD --> T1[("Tabela 1:<br/>document_descriptors")]
    SM --> T2[("Tabela 2:<br/>document_states")]
```

| Sytuacja na styku modeli | Błędne podejście (wyciek logiki do CRUD) | Poprawne podejście (enkapsulacja w Maszynie Stanów) | Dlaczego? |
| :--- | :--- | :--- | :--- |
| **1. CRUD nie może edytować w pewnym stanie maszyny** | CRUD pyta o konkretny stan (`getState() == DRAFT`) i sam podejmuje decyzję. | CRUD wywołuje metodę **`canEdit()`** na maszynie stanów. | Gdy model stanów się zmieni, nie trzeba zmieniać kodu w module CRUD — cała logika zostaje po stronie maszyny stanów. |
| **2. Edycja w CRUD powinna wywołać zmianę stanu w maszynie** | CRUD wysyła komendę `changeState(NOWY_STAN)` (często z pełną wartością pól). | CRUD wysyła sygnał **`edited(co_zmieniono)`** — przekazując *co* się zmieniło, **a nie na jaką wartość**. | CRUD nie musi znać aktualnego ani docelowego stanu maszyny; konkretne wartości notatek nie mają wpływu na reguły. Decyzja należy wyłącznie do maszyny stanów, bo to ona posiada stan. |

---

## 4. Część warsztatowa: Analiza kodu `SmartSchedule` (Demo)

### 4.1. Mail Brajana: Dlaczego `Project` w `Planning` nie dziedziczy po `BaseAggregateRoot`?
Brajan pyta: *„Czemu klasa [`Project`](../python/smartschedule/planning/project.py) w kontekście `Planning` nie dziedziczy po `BaseAggregateRoot`?”*.
Nie można mu po prostu odpisać *„bo to nie jest agregat”*, bo w sensie słownikowym ta klasa rzeczywiście **agreguje** różne dane z wielu miejsc.

> [!IMPORTANT]
> **Kluczowe pytanie kontrolne odróżniające Agregat od CRUD-a:**
> ***„Jakie reguły (niezmienniki) chroni ta klasa?”***

W kontekście `Planning` klasa [`Project`](../python/smartschedule/planning/project.py) to **zlepek epizodycznych akcji planisty zapisywanych jako notatka (CRUD)**:
- `parallelized_stages` (`ParallelStagesList`) — wynik działania algorytmu grafowego zapisany w JSON.
- `all_demands` (`Demands`) — kolekcja wymagań na cały projekt (brak jakiejkolwiek reguły broniącej przed dodaniem kolejnego `Demand`).
- `demands_per_stage` (`DemandsPerStage`) — wymagania rozłożone waterfall-owo na konkretne etapy (jedynie sam typ chroni, by etap był zdefiniowany).
- `chosen_resources` (`ChosenResources`) — konkretne wybrane zasoby (np. elektryk, koparka) na dany czas.
- Niektóre z tych pól mogą być wręcz niezdefiniowane; później inne moduły mogą pobierać kawałki tej notatki jako dane wejściowe do **transformat** (liczenie ryzyk, optymalizacja, symulacja).

**Po co w takim razie pole `version` (`_version` / *optimistic locking*) w `Project`?**
- W `Planning` nie ma reguł spójności ani dużej współbieżności (planistów może być najwyżej 2–3).
- *Optimistic locking* chroni tutaj **wyłącznie przed wzajemnym nadpisywaniem sobie danych** przez kilku planistów, **a nie przed łamaniem niezmienników domenowych** — to zupełnie inna klasa problemu.

### 4.2. Moduł `Resources` (`Employee` i `Device`) oraz spór o adnotacje ORM/JPA
- Moduł `Resources` jest podzielony wewnątrz na dwa mniejsze podmoduły (`Employee` i `Device`), przykryte wspólną fasadą zewnętrzną mówiącą językiem `Capability` / `Resource`.
- `Employee` (imię, nazwisko, dane kontekstowe, zbiór umiejętności) to **również czysta notatka (CRUD)** bez reguł biznesowych, ewentualnie z prostym blokowaniem przeciw jednoczesnemu nadpisaniu danych.

#### „Dwie szkoły łupieżu” — pragmatyczne podejście do adnotacji ORM/JPA (i atrybutów w C#)
Autorzy żartobliwie dzielą branżę na dwie szkoły myślenia o adnotacjach ORM bezpośrednio na klasach modelu:
1. *Szkoła pierwsza:* „Adnotacje są jak łupież — co prawda cię to nie zabije, **ale nie wygląda zbyt dobrze**.”
2. *Szkoła druga (stanowisko autorów):* „Adnotacje są jak łupież — co prawda nie wygląda to zbyt dobrze, **ale przecież cię nie zabije**.”

**Wnioski z setek projektów w Polsce:**
- Żaden projekt nie udał się ani nie upadł przez zastosowanie lub brak adnotacji ORM/atrybutów w kodzie — to nie jest czynnik ryzyka, lecz „bieganie w kółko wokół problemu”.
- **Prawdziwa przyczyna narzekania na ORM-y:** ORM-y i adnotacje **jedynie uwypuklają błędy, które wcześniej popełniono w samym modelu**. Jeśli model jest dobrze zaprojektowany, narzędzie ORM nie robi krzywdy.

### 4.3. Rola `Employee` jako adaptera do systemów zewnętrznych (SAP / HR)
- Urlopami, zwolnieniami lekarskimi (L4) czy nowymi szkoleniami (upskillingiem) pracownika zajmują się dedykowane systemy zewnętrzne (np. SAP / HR).
- Dane te **nie muszą być super spójne** — z natury przychodzą z opóźnieniem (pracownik i tak przynosi dyplom ze szkolenia do HR z opóźnieniem).
- Fasada w `Employee` pełni tu de facto rolę **adaptera do zewnętrznych systemów**, odbierającego takie powiadomienia po to, by wywołać moduł **`Availability`**.

### 4.4. Widoki: prosty widok `Employee` vs przyszły Read Model `ProjectCard`
- Przy widoku pracownika (`Employee`) nic ciekawego się nie dzieje — zwykły odczyt notatki.
- Przy planowaniu istnieje klasa [`ProjectCard`](../python/smartschedule/planning/project_card.py): na tym etapie jest to proste DTO mapujące encję `Project` z modułu `Planning`, ale **docelowo stanie się znacznie ciekawszym Read Modelem** składającym dane i **transformaty** z wielu kontekstów (m.in. ryzyka oraz różne statusy projektu w zależności od tego, w którym modelu projekt aktualnie się znajduje).

---

## 5. Pigułka powtórkowa (6 kluczowych pytań i odpowiedzi)

1. **Jakie dwie możliwe przyczyny wskazują autorzy, gdy na tablicy Event Stormingu procesowego brakuje głębszych reguł biznesowych, oraz jak odpowiadają na obawę: „Dodajmy warstwy i heksagony już teraz, bo co jeśli CRUD kiedyś się skomplikuje”?**
   - **Odpowiedź:** **Pierwsza przyczyna** to fakt, że modelarz nie przyłożył się do facylitacji (nie zadał pytań z grupy *behaving* i *becoming*), a **druga** to sytuacja, w której faktycznie mamy do czynienia z problemem klasy CRUD — wówczas wystarczy prosty kontroler operujący na połączeniu do bazy (dodanie warstw to *overengineering*, czyli „nakładanie gaci przez głowę”), a gdyby CRUD kiedyś się skomplikował, **wyniesienie kodu z kontrolera do warstw niższych jest najprostszym możliwym refaktoringiem**.

2. **Na jednym ekranie edycji dokumentu mamy wymieszane pola-notatki bez reguł (tytuł, opis, treść, osoby do powiadomienia) oraz pola z maszyną stanów (status i autor). Jak autorzy rozwiązują ten problem na poziomie modelu i tabel SQL oraz dlaczego odradzają jedną tabelę?**
   - **Odpowiedź:** Rozdzielają to na **dwa osobne modele** (deskryptor dokumentu dla operacji CRUD + osobna maszyna stanów dla operacji domenowych) zapisywane w **dwóch osobnych tabelach** — ponieważ przy otwartym połączeniu pobranie danych z dwóch tabel zamiast jednej ma w większości przypadków pomijalny koszt wydajnościowy, a trzymanie ich w jednej tabeli to **„niepotrzebne kuszenie stażystów”** (by połączyć oba modele w jedną klasę).

3. **Jak poprawnie obsłużyć komunikację na styku CRUD $\leftrightarrow$ Maszyna Stanów, gdy: (1) CRUD nie ma prawa edytować danych w pewnym stanie maszyny oraz (2) edycja w CRUD powinna wywołać przejście w maszynie stanów?**
   - **Odpowiedź:** W 1. sytuacji CRUD pyta maszynę metodą **`canEdit()`** (zamiast pytać o konkretny stan, bo zmiana modelu stanów wymusiłaby zmianę kodu w CRUD), a w 2. sytuacji CRUD wysyła sygnał **`edited`** z informacją **co zostało zmienione** (a nie na jaką wartość i nie `changeState`, bo wartości notatek nie wpływają na reguły), zostawiając maszynie stanów decyzję, jak zareagować na tę zmianę.

4. **Jakie jest merytoryczne uzasadnienie braku dziedziczenia klasy `Project` w `Planning` po `BaseAggregateRoot` (mimo że agreguje ona różne pola) oraz jaką rolę pełni w niej pole `version` (*optimistic locking*)?**
   - **Odpowiedź:** Kluczowe pytanie brzmi: **„Jakie reguły (niezmienniki) chroni ta klasa?”** — w `Planning` projekt jest tylko **notatką (CRUD-em)** zbierającą epizodyczne akcje planisty bez żadnych reguł spójności (w szczególności bez reguł broniących przed dodaniem `Demand`), więc nie jest agregatem w sensie DDD; natomiast pole `version` (*optimistic locking*) chroni tu wyłącznie przed **wzajemnym nadpisywaniem sobie danych** przez kilku planistów, a nie przed łamaniem niezmienników domenowych.

5. **Jakie pragmatyczne stanowisko zajmują autorzy w sporze o adnotacje ORM/JPA bezpośrednio na klasach modelu („dwie szkoły łupieżu”) i co ich zdaniem jest prawdziwą przyczyną narzekania na ORM-y?**
   - **Odpowiedź:** Autorzy twierdzą, że adnotacje ORM są jak łupież — *co prawda nie wyglądają zbyt dobrze, ale cię nie zabiją* — i nie znają ani jednego projektu, który by upadł lub się udał przez obecność bądź brak adnotacji (toczenie o to wojen to „bieganie w kółko wokół problemu”); dodają też, że **ORM-y i adnotacje jedynie uwypuklają błędy, które wcześniej popełniono w samym modelu** — w dobrym modelu narzędzie ORM nie robi krzywdy.

6. **Jaką rolę pełni moduł `Employee` (`Resources`) względem urlopów, L4 i szkoleń oraz czym docelowo będzie się różnić `ProjectCard` w `Planning` od prostego widoku pracownika?**
   - **Odpowiedź:** Urlopami, L4 i szkoleniami zajmą się zewnętrzne systemy (np. SAP/HR) powiadamiające nas z naturalnym opóźnieniem (dane nie muszą być super spójne, bo pracownik i tak przynosi dyplom ze szkolenia z opóźnieniem), więc nasza fasada w `Employee` pełni tu de facto rolę **adaptera do systemów zewnętrznych** wywołującego dalej `Availability`; z kolei `ProjectCard` — choć na razie jest prostym DTO z `Planning` — docelowo stanie się **ciekawszym Read Modelem** składającym dane i transformaty z wielu miejsc (m.in. ryzyka i różne statusy projektu z innych modeli).
