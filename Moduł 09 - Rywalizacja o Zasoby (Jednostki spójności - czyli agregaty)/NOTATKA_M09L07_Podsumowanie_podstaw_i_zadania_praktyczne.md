# M09L07 – Rywalizacja o zasoby – Podsumowanie podstaw i zadania praktyczne

- **Moduł:** 09 – Rywalizacja o Zasoby (Jednostki spójności - czyli agregaty) (`M09L07`)
- **Prezentacja:** [`DD_M09L07_prezentacja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L07_prezentacja.pdf)
- **Transkrypcja:** [`DD_M09L07_transkrypcja.pdf`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L07_transkrypcja.pdf) / [`DD_M09_transkrypcje.md`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09_transkrypcje.md#L172-L193)
- **Nagranie audio:** [`DD_M09L07.mp3`](file:///home/user/Pulpit/My/DDD/Moduł%2009%20-%20Rywalizacja%20o%20Zasoby%20(Jednostki%20spójności%20-%20czyli%20agregaty)/DD_M09L07.mp3)
- **Mapa szkolenia:** [`DD_DomainDrivers_mapa.png`](file:///home/user/Pulpit/My/DDD/DD_DomainDrivers_mapa.png)
- **Powiązany kod (`SmartSchedule`):**
  - Punkt startowy zadania domowego (tag `availability-task`): `git show availability-task:smartschedule/availability/availability_facade.py`
  - Kontekst porównawczy (`ProjectAllocations`): [`project_allocations.py`](file:///home/user/Pulpit/My/DDD/python/smartschedule/allocation/project_allocations.py)

> **Złota myśl do zeszytu:** *„Nie szukaj agregatów tylko dlatego, że w wymaganiach są jakieś reguły. Zawsze zadaj dwa pytania: gdzie faktycznie występuje współbieżność i kto naprawdę podejmuje decyzję — system czy człowiek poza nim?”*

> **Cel lekcji w pigułce:** Lekcja zbiera w jedną kartę referencyjną wszystkie fundamenty klasy problemu *Rywalizacja o zasoby*, po czym weryfikuje je na dwóch zadaniach koncepcyjnych (*portfel rodzinny* i *dawki leków*), pokazując przypadki, w których mimo obecności reguł **nie ma prawdziwego agregatu**. Na koniec stawia zadanie domowe (`availability-task`), w którym współbieżność i skala (>100 komend/s) wymuszają już precyzyjne zaprojektowanie granic spójności.

---

## 1. Karta podsumowania podstaw *Rywalizacji o zasoby* (Slajdy 2–3)

| Wymiar | Podsumowanie z lekcji `M09L07` |
|---|---|
| **Użyteczne metafory** | **Strażnik** (pilnuje niezmienników i mówi *tak/nie* dla operacji) oraz **semafor** (kontroluje równoczesny dostęp do ograniczonego zasobu). |
| **Kluczowe metryki** | 1. **Kohezja** (spójność wewnętrzna reguł i danych),<br>2. **Ilość wczytywanych danych** przy podejmowaniu decyzji,<br>3. **Liczba wzajemnie blokujących się komend** (jak dużo operacji musi czekać w kolejce). |
| **Drivery architektoniczne** | **Spójność** (ochrona niezmienników przy równoczesnym dostępie) oraz **skalowalność** (przepustowość bez zbędnego blokowania rozłącznych operacji). |
| **Strategia testowania** | **`output-based`** (tam, gdzie liczymy/transformujemy) oraz **`indirect state-based`** (sprawdzanie pamięci/stanu agregatu przez efekt kolejnych komend w scenariuszu *given–when–then*). |
| **Elementy konstrukcyjne DDD** | **Agregaty** (zbudowane z `Value Objects` i encji, dostrajane **politykami**, emitujące **zdarzenia**), łączone przez **serwisy domenowe** i orkiestrowane przez **serwisy aplikacyjne**. |
| **Paradygmat i mechanizm blokad** | Najczęściej **obiektowy** po stronie aplikacji z **blokowaniem optymistycznym** (opcjonalnie pesymistycznym lub kompensatą, gdy brak natychmiastowej blokady). |

---

## 2. Zadanie 1: Aplikacja „portfel rodzinny” (Slajdy 5–18)

### Wymagania i pierwsza pokusa
Każdy członek rodziny ma prywatny portfel na przyjemności z miesięcznym limitem. Przed miesiącem rodzina głosuje nad limitami (konsensus $\ge 50\%$). W trakcie miesiąca członek rodziny rejestruje wyłącznie swoje wydatki; jeśli wydatek przekracza limit, pozostali członkowie rodziny dostają powiadomienie *push notification*.

Pierwszy odruch wielu programistów to stworzenie klasy `Wallet` z polami `limit`, `currentBalance`, polem wersji do blokowania optymistycznego i metodą `registerExpense(expenseAmount)` wołaną z serwisu `RegisterExpense`, który przy `false` wysyła powiadomienie (`slajdy 6–8`).

### Dwa pytania diagnostyczne obalające „agregat `Wallet`”
1. **Gdzie tu jest współbieżność (rywalizacja o zasoby)?**
   - Każdy członek rodziny ma własny portfel i rejestruje wydatki tylko do niego. Nie ma więc wyścigu wielu użytkowników o ten sam stan (chyba że jeden użytkownik wysyła żądania z kilku urządzeń naraz, co jest przypadkiem brzegowym).
2. **Jakie decyzje podejmuje obiekt `Wallet`?**
   - **Żadnych.** Portfel niczego nie pozwala ani nie zabrania — on nie przyjmuje *komend*, tylko **fakty (zdarzenia)**, które już zaszły w świecie fizycznym. Prawdziwym „agregatem” podejmującym decyzję o wydatku jest **członek rodziny** (w swojej głowie, przy kasie).
   - `Wallet` jest więc w istocie **transformatą** (przetwarza strumień wydatków i sprawdza, czy przekroczono próg) połączoną z **integracją** (wysłanie *push notification*).

### Gdzie w tym systemie jest realna przestrzeń na agregat?
Jedynym miejscem z rzeczywistą rywalizacją o zasoby jest **faza głosowania** nad budżetem:
- Reguła biznesowa: każdy członek rodziny może oddać maksymalnie jeden głos na daną propozycję.
- Ryzyko współbieżności: jednoczesne zagłosowanie z dwóch urządzeń przez tego samego użytkownika mogłoby zafałszować wynik.
- Po zakończeniu głosowania następuje **transformata** zbierająca głosy i tworząca instancję portfela zgodnie z polityką (np. próg 50% głosów na „TAK” albo polityka nadpisania decyzji przez jednego z członków rodziny).

### Ważna dyskusja z quizu: bogaty model obiektowy vs *over-engineering* (Slajdy 12–18)
- Brak przestrzeni na agregat **nie zabrania** napisania bogatej obiektowo klasy `Wallet` ze stanem, metodami i korzeniem obiektów — jeśli pomaga to zespołowi w ekspresji, czytelności i rozmowie z biznesem.
- Jeśli jednak nad `Wallet` pracuje jeden użytkownik i nie ma rywalizacji, **szlifowanie granic blokad (agregatów)** jest czystym ***over-engineeringiem*** (dodanie metod niepsujących salda nie pogorszy skalowalności).
- **Pułapka komunikacyjna:** nazywanie takiego obiektu „strażnikiem” bywa **mylące dla osób znających biznes**, bo sugeruje, że system blokuje decyzję człowieka, podczas gdy system jedynie reaguje na fakt z rzeczywistości. Podobnie w `SmartSchedule` pracownik może zachorować poza systemem — system nie zatrzymuje choroby, ale przy wysokiej współbieżności alokacji musi utrzymywać spójne źródło prawdy o dostępności po jej zarejestrowaniu.

---

## 3. Zadanie 2: System do zarządzania dawkami leków (Slajdy 20–28)

### Wymagania i ewolucja modelu
System wspiera lekarzy w przepisywaniu i podawaniu leków pacjentom, ostrzegając przed niebezpiecznymi interakcjami zapisanymi w konfiguracji medycznej. Lekarz może przepisywać leki zdalnie, a aplikacja działa w trybie ***occasionally connected*** (offline z późniejszą synchronizacją na serwerze).

- **Model naiwny (`slajd 24`):** `Patient` zawiera w sobie zarówno `List<Dose>`, jak i `MedicalConfiguration` — wymusza to ładowanie potencjalnie ogromnej konfiguracji do jednej jednostki spójności.
- **Krok redukcyjny (`slajdy 25–27`):** `MedicalConfiguration` zmienia się rzadko, więc można ją wyciągnąć poza obiekt `Patient` i odpytywać w serwisie aplikacyjnym (ewentualnie z blokadą do odczytu lub godząc się na krótkie okno spójności końcowej).
- **Skala okna niespójności:** Gdy badacz odkrywa szkodliwą interakcję leków, wiedza ta nie zatrzymuje magicznie lekarzy na świecie w tej samej milisekundzie — biznesowe okno niespójności trwa **dni lub miesiące**, więc kilka milisekund technicznego opóźnienia jest pomijalne.

### Dlaczego tu również nie ma klasycznego agregatu?
1. **Prawdziwym decydentem jest lekarz**, nie system — aplikacja dostarcza jedynie sugestię na bazie posiadanych danych.
2. **Tryb *occasionally connected*** wyklucza spójność natychmiastową: inny lekarz bez dostępu do sieci może w tym samym czasie podawać pacjentowi kolidujący lek.
3. **Modelowanie jak Git (`slajd 28`):** zamiast blokować operacje w jednym „strażniku”, system musi ***merge'ować* fakty** zarejestrowane przez różnych lekarzy po odzyskaniu połączenia oraz **wykrywać konflikty i zarządzać nimi przez kompensatę**.

---

## 4. Most do *Blue Booka* Erica Evansa (`evans-blue-book`)

- **Granice atomowej ochrony niezmienników (`AGGREGATES [p. 89–97]`):** Evans stawia pytanie rozstrzygające (*Fit*): czy zbiór obiektów dzieli niezmiennik wymagający atomowej ochrony przy **współbieżnych zapisach**? Gdy reguły dotyczą wyłącznie faktów z zewnątrz lub pojedynczego użytkownika (*Not this if*), zamykanie ich w agregat z blokowaniem jest zbędne — problem należy do **Transformation & Presentation** lub synchronizacji faktów.
- **Spójność natychmiastowa vs ostateczna (`[p. 91–93]`):** Wewnątrz agregatu niezmienniki są chronione natychmiastowo w każdej transakcji, natomiast między niezależnymi procesami (lub w systemach *occasionally connected*) uzgadnia się je w określonym **oknie czasu** przez zdarzenia i kompensatę.
- **Rozdzielanie ze względu na kontencję (`Cargo` vs `HandlingEvent`, `[p. 120]`):** Tam, gdzie występuje realna rywalizacja i duży ruch (jak w zadaniu domowym `availability-task`), granice agregatów tnie się tak, by częste operacje nie blokowały się nawzajem bez potrzeby.

---

## 5. Zadanie domowe: Agregat dostępności (`availability-task`, Slajdy 32–39)

W przeciwieństwie do dwóch poprzednich przykładów, w module dostępności `SmartSchedule` **istnieje realna współbieżność i potrzeba agregatu**.

### Wymagania funkcjonalne i niefunkcjonalne
- **Komendy na fasadzie [`AvailabilityFacade`](file:///home/user/Pulpit/My/DDD/python/smartschedule/availability/availability_facade.py):**
  - `CREATE` (`create_resource_slots`) — utworzenie jednostek dostępności dla zasobu i przedziału czasu.
  - `BLOCK` (`block`) — zajęcie zasobu dla wskazanego przedziału `TimeSlot` i proszącego `Owner`.
  - `RELEASE` (`release`) — zwolnienie zasobu (tylko przez aktualnego właściciela blokady).
  - `DISABLE` (`disable`) — całkowite wyłączenie dostępności przez administratora (omija standardowe reguły; uniemożliwia dalsze blokowanie).
- **Zakres czasowy blokady:** minimum **15 minut**, maksimum **2 tygodnie**.
- **Skala i wydajność:** w skrajnych przypadkach **ponad 100 komend zajmowania na sekundę**, często dotyczących tego samego zasobu.
- **Kluczowa reguła współbieżności:**
  - Komendy `BLOCK` (oraz `RELEASE`) dla **rozłącznych okresów** na tym samym zasobie **NIE mogą się wzajemnie blokować**.
  - Równoległe `RELEASE` i `DISABLE` (lub `BLOCK` na nachodzących/wyłączanych okresach) **muszą** ze sobą kolidować, aby jednej ze stron operacja się nie powiodła.
- **Ograniczenia dydaktyczne i kryteria jakości:**
  - Wczytywać **mało danych** przy podejmowaniu decyzji (ale nie za mało, by nie zgubić spójności).
  - Zaprojektować klasy/funkcje oraz tabele/dokumenty z kolumnami, celując w **prostotę implementacji** (bez gotowych specjalistycznych baz do dostępności; agregat nie musi zwracać zdarzeń).
  - Start w repozytorium Pythona: tag `availability-task` (`AvailabilityFacade` oraz testy `AvailabilityFacadeTest`).

---

## 6. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi z lekcji)

1. **Jakie trzy metryki jakości jednostki spójności (agregatu) wskazuje karta podsumowania `M09L07`?**
   - **Odpowiedź:** Są to: **kohezja**, **ilość danych wczytywanych przy podejmowaniu decyzji** oraz **liczba wzajemnie blokujących się komend** (jak dużo operacji musi czekać na siebie w kolejce).

2. **Jakie dwa drivery architektoniczne i jakie dwie strategie testowania są kluczowe dla klasy problemu *Rywalizacja o zasoby*?**
   - **Odpowiedź:** Kluczowymi driverami są **spójność** (ochrona niezmienników) i **skalowalność** (przepustowość bez zbędnych blokad), natomiast sensownymi strategiami testowania są **`output-based`** oraz **`indirect state-based`** (sprawdzanie pamięci agregatu przez wynik kolejnych komend).

3. **Dlaczego klasa `Wallet` w aplikacji „portfel rodzinny” nie jest prawdziwym agregatem, mimo że sprawdza regułę przekroczenia limitu?**
   - **Odpowiedź:** Ponieważ nie występuje tam realna współbieżność (każdy ma prywatny portfel), a przede wszystkim obiekt `Wallet` **nie podejmuje decyzji** — przyjmuje jedynie **fakty** o wydatkach podjętych przez człowieka poza systemem, pełniąc rolę **transformaty** połączonej z integracją (*push notification*).

4. **Gdzie w zadaniu z „portfelem rodzinnym” pojawia się realna przestrzeń na agregat?**
   - **Odpowiedź:** W **fazie głosowania** nad miesięcznym budżetem, gdzie obowiązuje reguła maksymalnie jednego głosu na propozycję od członka rodziny i istnieje ryzyko współbieżnego oddania głosu z dwóch urządzeń jednocześnie.

5. **Czy brak przestrzeni na agregat zabrania użycia bogatego modelu obiektowego przypominającego agregat?**
   - **Odpowiedź:** **Nie** — taki model bywa użyteczny dla ekspresji kodu i komunikacji z biznesem, ale **szlifowanie w nim granic blokad jest *over-engineeringiem***, a nazywanie go **„strażnikiem” bywa mylące** dla osób znających domenę, skoro system nie blokuje decyzji człowieka.

6. **Dlaczego system zarządzania dawkami leków klasy *occasionally connected* modeluje się bez klasycznego agregatu, na wzór systemu Git?**
   - **Odpowiedź:** Prawdziwym decydentem jest **lekarz**, a praca offline wyklucza spójność natychmiastową (inny lekarz bez sieci może w tym samym czasie podać kolidujący lek). Ponadto biznesowe okno niespójności (dni lub miesiące odkryć medycznych) czyni milisekundowe blokady nieadekwatnymi — system musi ***merge'ować* fakty** po synchronizacji i **wykrywać konflikty przez kompensatę**.

7. **Jakie są kluczowe wymagania wydajnościowe i współbieżnościowe dla zadania domowego `availability-task`?**
   - **Odpowiedź:** System musi obsłużyć komendy `CREATE`, `BLOCK`, `RELEASE` i `DISABLE` dla okresów od **15 minut do 2 tygodni** przy ruchu **ponad 100 komend na sekundę** na ten sam zasób, wczytując mało danych i **nie blokując wzajemnie operacji dla rozłącznych przedziałów czasowych**.
