# Moduł 05, Lekcja 06: Heurystyka — Capability vs Product

> **Powiązane materiały:**
> - Prezentacja: [`DD_M05L06_prezentacja.pdf`](./DD_M05L06_prezentacja.pdf)
> - Transkrypcja PDF: [`DD_M05L06_transkrypcja.pdf`](./DD_M05L06_transkrypcja.pdf)
> - Transkrypcja zbiorcza: [`DD_M05_transkrypcje.md`](./DD_M05_transkrypcje.md#L350-L395)
> - Nagranie audio: [`DD_M05L06.mp3`](./DD_M05L06.mp3)
> - Mapa modeli (po `M05L06`): [`DD_M05L06_MAPA_MODELI.pdf`](./DD_M05L06_MAPA_MODELI.pdf)
> - Ewolucja mapy modeli (strona 5 — `M05L06`): [`EWOLUCJA_MAPY_MODELI_M05.pdf`](./EWOLUCJA_MAPY_MODELI_M05.pdf)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji

Celem lekcji jest rozstrzygnięcie popularnego na konferencjach i prezentacjach (prowadzonych przez Agile Coachów, Enterprise Architectów czy CTO) sporu: **„Która topologia zespołów i modułów jest lepsza — nastawiona na *Product* (to, co możesz sprzedać) czy na *Capability* (reużywalne moduły platformowe)?”**.

Autorzy wskazują dwie kluczowe obserwacje:
1. **Rozjazd między slajdami a kodem:** W systemach, w których brakuje autonomii kontekstów i przemyślanych kierunków zależności, w kodzie nie widać żadnej z tych dwóch topologii — mimo pięknych rysunków na prezentacjach.
2. **Rekomendacja — połączenie obu topologii:** Zamiast wybierać jedną kosztem drugiej, należy **połączyć topologię *Capability* (wspólne, generyczne moduły niższego rzędu wykonujące pracę bez wiedzy o procesie) z topologią *Product* (nadrzędne domeny procesowe/produktowe mające model stanu oraz etapów procesu i biorące na siebie coupling związany z orkiestracją)**.

---

## 2. *Capabilities* vs *Products* — definicje i podział odpowiedzialności

Z wcześniejszej heurystyki **alternatywnych wejść i wyjść z procesu** (`M05L04`) odkrywamy miejsca, w których do tego samego podprocesu można wejść z wielu powodów i wyjść na wiele sposobów. Na styku takich poddomen mamy dwie możliwości integracji:
- komunikację zdarzeniami w modelu *Published Language* (omawianą szczegółowo w kolejnym module),
- wprowadzenie **koordynatora procesu (domeny produktowej/procesowej)**, który zajmie się dopasowaniem modeli pomiędzy poddziedzinami oraz logiką samego procesu.

| Kryterium | Domena typu *Capability* (Potencjał / Moduł platformowy) | Domena typu *Product* (Produkt / Proces wyższego rzędu) |
| :--- | :--- | :--- |
| **Istota biznesowa** | Reużywalny moduł platformowy/generyczny, który wykonuje konkretną, stałą pracę (ma wartość samą w sobie). | To, co firma sprzedaje lub oferuje jako kompletny proces biznesowy realizujący cel klienta/organizacji. |
| **Wiedza o procesie** | **Brak wiedzy o kolejnych krokach procesu** (bierze udział w wielu różnych procesach; dodanie wiedzy procesowej zniszczyłoby jego generyczność). | Posiada **model stanu procesu** oraz **model etapów procesu** (wie, co dzieje się po czym i kiedy proces się kończy). |
| **Stosunek do couplingu** | Odizolowana od specyfiki innych poddomen i procesów nadrzędnych. | **Bierze na siebie coupling** — tłumaczy i dopasowuje modele pomiędzy różnymi *Capabilities*. |
| **Wpływ na innowacje i UX** | Ujednolica User Experience i pozwala wdrażać innowacje w skali całego biznesu (gdy obszar wyszedł już z fazy wizji i eksperymentu). | Daje niezależność zespołom/działom biznesowym — pozwala na szybkie, lokalne eksperymenty z UX bez czekania na innych. |
| **Przykłady z e-commerce** | `Cennik` (*Pricing*), `Płatność` (*Kasjer*), `Dostępność` (*Availability*), `Dostawa` (*Shipping*). | `Sprzedaż B2B`, `Sprzedaż detaliczna B2C`, `Reklamacje`. |
| **Przykłady w `SmartSchedule`** | `Availability`, `Simulation`, `Optimization`, `Sorter` (graf), `Resources` (inwentarz zasobów). | `Planning` (z `Parallelization`), `Allocation`, **`Risk`**. |

> [!IMPORTANT]
> **Stałość *Capability* dotyczy faktu wykonywania pracy, a nie zamrożenia logiki:**
> Heurystyka *Capability vs Product* odkrywa stałe elementy systemu w tym sensie, że **zawsze muszą wykonać określone zadanie** (np. odpowiedzieć na pytanie o koszty lub dostępność). Nie oznacza to jednak, że ich wewnętrzna logika nigdy się nie zmienia — zmienność szczegółów modelujemy wewnątrz nich na poziomie taktycznym.

---

## 3. Case Study: B2B, B2C i Reklamacje oraz pułapka przekazywania `Oferty` do `Płatności`

### 3.1. Trzy różne procesy produktowe nad wspólnymi *Capabilities*
Wyobraźmy sobie cztery wydestylowane, generyczne subdomeny (*Capabilities*):
1. **Cennik (*Pricing*):** nalicza rabaty na podstawie historii zakupów i generuje `Ofertę`.
2. **Płatność (*Kasjer*):** pobiera opłaty za różne czynności (nie tylko za zakupy!).
3. **Dostępność (*Availability*):** strzeże dostępu do skończonej liczby dóbr.
4. **Dostawa (*Shipping*):** wysyła dobra z różnych powodów (nie tylko z powodu zakupu!).

Nad tymi wspólnymi zdolnościami działają trzy zupełnie różne **domeny procesowe/produktowe**:
- **Sprzedaż B2B:** krótki proces składający się z dwóch komend (`Dodaj do kompletu` $\rightarrow$ `Zatwierdź`).
- **Sprzedaż B2C:** wieloetapowy proces pozwalający na negocjacje cen, porzucanie i wznawianie koszyka itd.
- **Reklamacje:** proces, który w ogóle **nie pobiera opłat**, a jedynie w razie pozytywnego rozpatrzenia reklamacji rezerwuje i wysyła towar zastępczy.

### 3.2. Dlaczego `Płatność` („Kasjer”) nie może przyjmować obiektu `Oferta`?
Skoro domena `Pricingu` generuje `Ofertę`, pojawia się naturalna pokusa: *„Przekażmy `Ofertę` bezpośrednio do domeny `Płatności`, aby pobrać opłatę”*.

Autorzy pokazują, dlaczego jest to błąd architektoniczny:
- **Niby dlaczego kasjer ma wiedzieć cokolwiek o ofertach?** Jeśli moduł `Płatności` zacznie przyjmować obiekt `Oferta`, **przestanie być generyczny** (nie użyjemy go łatwo tam, gdzie płaci się za coś innego niż oferta handlowa, np. za karę umowną lub subskrypcję).
- **Przeciekanie zmian (coupling):** Każda zmiana w modelu `Oferty` pociągnie za sobą konieczność modyfikacji w module `Płatności`.
- **Rozwiązanie:** To **nadrzędna domena procesowa** (np. `B2B` lub `B2C`) bierze na siebie coupling i zajmuje się **dopasowaniem `Oferty` do wymogów kasjera** — czyli tłumaczy `Ofertę` na generyczne `Zlecenie Płatności` (kwota, waluta, płatnik, tytuł).

---

## 4. Dla Facylitatorów: Pytanie o potencjał produktyzacji i archetypy

### 4.1. Test rynku („Czy ktoś chciałby to kupić?”)
Aby zweryfikować, czy wyłoniona domena generyczna (*Capability*) ma właściwe granice i sens biznesowy, zadajemy pytanie:
> *„Czy gdybyśmy zamknęli tę domenę w osobny moduł (pudełko), to znaleźliby się na rynku chętni, aby go kupić? Innymi słowy: czy taka domena ma wartość samą w sobie?”*

### 4.2. Jak radzić sobie z obiekcją „Nie handlujemy garmażerką!”?
Biznes często reaguje na to pytanie obronnie: *„My nie jesteśmy firmą, która handluje garmażerką i nie sprzedajemy naszego oprogramowania na części!”*.
- Wyjaśniamy wówczas, że w pytaniu **nie chodzi o faktyczną sprzedaż kodu**, lecz o **sprawdzenie potencjału produktyzacji**.
- Skoro ktoś potencjalnie chciałby taki moduł kupić, to znaczy, że **problem jest powszechny i ktoś prawdopodobnie już go rozwiązał**, a być może nawet **opisał w książkach o archetypach modeli biznesowych** (np. *Enterprise Patterns and MDA* Jima Arlowa i Ila Neustadta). Dzięki temu wiemy, o co zapytać literaturę lub rynek, aby skorzystać z gotowego wzorca zamiast wymyślać koło na nowo.

### 4.3. Kiedy wydzielać *Products*, a kiedy wspólne *Capabilities*?
- **Rozdzielenie domen produktowych (np. `B2C` od `B2B`):** Daje dwóm działom sprzedaży autonomię i szansę na własne, lokalne eksperymenty z User Experience oraz szybsze innowacje (np. osobne implementacje koszyka zakupowego dopasowane do specyfiki klientów detalicznych vs hurtowych).
- **Wydzielenie wspólnych *Capabilities*:** Pozwala ujednolicić UX i wprowadzać innowacje na poziomie całego przedsiębiorstwa (pod warunkiem wydestylowania wyłącznie generycznych części!). Ma to jednak sens **tylko w obszarach, które wyszły już z fazy wczesnej wizji i eksperymentu biznesowego**.

---

## 5. Zastosowanie w `SmartSchedule`: `Sorter` vs `Parallelization`, nowy model `Risk` i potwierdzenie `Allocation`

W części warsztatowej Kuba i Sławek nakładają heurystykę *Capability vs Product* na mapę modeli `SmartSchedule` ([`DD_M05L06_MAPA_MODELI.pdf`](./DD_M05L06_MAPA_MODELI.pdf)):

### 5.1. Wyłonione *Capabilities* oraz rozdział `Parallelization` od `Sortera`
1. **Wyraźni kandydaci na generyczne *Capabilities* niższego rzędu:**
   - `Availability` (dostępność zasobów w czasie),
   - `Simulation` (wraz z `Optimization` — symulacje opłacalności),
   - `Resources` (CRUD-owy inwentarz zasobów, pracowników i urządzeń),
   - `Sorter` (generyczny graf skierowany).
2. **Relacja `Parallelization` (zrównoleglacz) $\rightarrow$ `Sorter` (graf):**
   - Istnieje wiele różnych sposobów sortowania grafu, a zrównoleglanie etapów projektu jest tylko jednym ze specyficznych zastosowań.
   - Dlatego sam **`Sorter` (graf)** stanowi czyste, generyczne *Capability* niższego rzędu, natomiast **`Parallelization` (zrównoleglacz wewnątrz `Planning`)** jest bardziej wyspecjalizowanym klientem, który używa `Sortera` do ułożenia etapów projektu w równoległe fale.

### 5.2. Odkrycie nowego modelu produktowego: `Risk` (dlaczego nie `Risk Monitor`?)
Analizując brakujące wymagania z tablicy Event Stormingu procesowego po prawej stronie (po przypisaniu zasobów do projektu), autorzy zauważają proces cyklicznego (oraz wywoływanego na żądanie) sprawdzania, czy wszystkie zapotrzebowania trwającego projektu są nadal spełnione:
1. Jeśli projekt traci wymagany zasób (np. pracownik idzie na L4 lub maszyna ulega awarii $\rightarrow$ `ResourceTakenOver`), trzeba najpierw **poszukać dostępnego zamiennika** (w `Availability` / `Resources`).
2. Jeśli wolnego zamiennika nie ma, można **zaproponować transfer zasobu z innego projektu**.
3. Ponieważ transfer może pomóc jednemu projektowi, ale zaszkodzić całej firmie, proces musi **wywołać moduł `Simulation`**, aby sprawdzić globalny wpływ przesunięcia zasobu na pozostałe projekty.
4. Ostateczna decyzja (czy przenosimy zasób, czy nie) zależy od wyniku symulacji, wartości projektu, wpływu na inne kontrakty oraz odległości od *deadline'u*.

- **Korekta nazwy (`Risk Monitor` $\rightarrow$ `Risk`):**
  - Pierwsza propozycja Kuby to `Monitor Ryzyka` (*Risk Monitor*).
  - Sławek odrzuca słowo „Monitor”, ponieważ **monitor kojarzy się z czymś pasywnym, co jedynie obserwuje i nie podejmuje żadnych działań**.
  - Tymczasem ten model **aktywnie reaguje na ryzyko**: automatycznie szuka zastępników, wywołuje symulacje transferów, podejmuje decyzje w obszarach, gdzie kierownicy i dyrektorzy nie są w stanie przetworzyć gigantycznej ilości danych, lub powiadamia odpowiednie osoby.
  - Dlatego zostaje nazwany **`Risk` (*Ryzyko*)** i staje się **produktem biznesowym wyższego rzędu nadbudowanym nad generycznymi modelami *Capability*** (`Availability`, `Simulation`, `Resources`, `Allocations`).

### 5.3. Potwierdzenie `Allocation` jako domeny produktowej
Heurystyka *Capability vs Product* dodatkowo utwierdza autorów w słuszności wydzielonego w poprzedniej lekcji (`M05L05`) modelu **`Allocation`**:
- `Allocation` jest **produktem (nadbudówką) nad `Availability`**, ponieważ dokłada do surowego kalendarza swoje własne, produktowe reguły przypisywania zasobów do projektów.
- `Allocation` jest również **nadbudówką nad `Simulation`**, ponieważ po zasymulowaniu opłacalności transferu zasobu między projektami to właśnie w `Allocation` (gdzie leży faktyczny stan przypisania zasobów do projektów) wykonujemy realny transfer.

---

## 6. Podsumowanie na Mapie Modeli (`DD_M05L06_MAPA_MODELI.pdf`)

Po lekcji `M05L06` architektura `SmartSchedule` dzieli się na dwie wyraźne warstwy:
1. **Warstwa *Products* (modele procesowe/produktowe wyższego rzędu biorące na siebie coupling):**
   - `Planning` (wraz z `Parallelization`),
   - `Allocation` (wraz z `Cashflow`),
   - `Risk` (nowo odkryty produkt integrujący generyki i automatyzujący reakcję na zagrożenia).
2. **Warstwa *Capabilities* (wydestylowane, reużywalne moduły platformowe niższego rzędu):**
   - `Sorter` (graf),
   - `Availability` (blokady czasowe),
   - `Simulation` + `Optimization` (symulacje i silnik plecakowy),
   - `Resources` (`Employee`, `Device` — inwentarz zasobów i ich zdolności).

---

## 7. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi z M05L06)

1. **Jakie stanowisko zajmują autorzy kursu wobec popularnego sporu: „Która topologia zespołów i modułów jest lepsza — nastawiona na *Product* (to, co możesz sprzedać) czy na *Capability* (reużywalne moduły platformowe)?”?**
   - **Odpowiedź:** Rekomendują połączenie obu topologii: wydestylowane, reużywalne moduły *Capability* wykonują powtarzalną pracę bez wiedzy o kolejnych krokach procesu, natomiast nadrzędne domeny produktowe/procesowe posiadają model stanu i etapów procesu, biorąc na siebie coupling związany z ich integracją.
2. **Dlaczego w przykładzie z e-commerce nie powinniśmy przekazywać obiektu `Oferta` (wygenerowanego przez moduł `Pricingu`) bezpośrednio do modułu `Płatności` („kasjera”), aby pobrać opłatę?**
   - **Odpowiedź:** Ponieważ moduł `Płatności` („kasjer”) przestałby być generyczny, a każda zmiana w modelu ofert pociągałaby za sobą konieczność zmian w płatnościach — dlatego dopasowaniem oferty do wymogów kasjera (np. przetłumaczeniem jej na generyczne `Zlecenie Płatności`) zajmuje się nadrzędna domena procesowa, która bierze na siebie coupling.
3. **Po co zadajemy pytanie: *„Czy gdybyśmy zamknęli tę domenę w osobny moduł, to znaleźliby się chętni, aby go kupić?”* i jak odpowiedzieć, gdy biznes zareaguje: *„My nie handlujemy garmażerką i nie sprzedajemy softu na części!”*?**
   - **Odpowiedź:** W pytaniu chodzi o sprawdzenie potencjału produktyzacji — skoro ktoś potencjalnie chciałby taki moduł kupić, to znaczy, że ma on wartość samą w sobie i prawdopodobnie ktoś już taki problem rozwiązał lub opisał w książkach do archetypów modeli biznesowych, dzięki czemu możemy skorzystać z gotowego wzorca.
4. **Jakie korzyści biznesowe daje oddzielenie domen produktowych (np. sprzedaży detalicznej B2C od sprzedaży B2B), a kiedy ma sens wydzielenie wspólnych domen *Capability*?**
   - **Odpowiedź:** Oddzielenie domen produktowych pozwala działom na niezależne, lokalne eksperymenty z UX i szybsze innowacje (np. osobne implementacje koszyka dla B2B i B2C), natomiast wydzielenie wspólnych *Capabilities* ujednolica UX w skali całej firmy i ma sens dopiero w obszarach, które wyszły już z fazy wizji i eksperymentu biznesowego.
5. **Jak rozkładają się role między modułem `Parallelization` (zrównoleglaczem) a modułem `Sorter` (grafem) w systemie `SmartSchedule` z perspektywy heurystyki *Capability vs Product*?**
   - **Odpowiedź:** `Sorter` (graf) jest generycznym *Capability* niższego rzędu (istnieje wiele sposobów sortowania grafu), natomiast `Parallelization` (zrównoleglacz wewnątrz `Planning`) używa go w specyficzny sposób, aby zrównoleglić zadania projektowe.
6. **Dlaczego Sławek i Kuba odrzucają nazwę `Risk Monitor` (`Monitor Ryzyka`) na rzecz samego `Risk` (`Ryzyko`) i jaką rolę pełni ten model na mapie `SmartSchedule`?**
   - **Odpowiedź:** Odrzucają słowo „Monitor”, ponieważ kojarzy się ono z czymś pasywnym, co nie podejmuje działań — tymczasem `Risk` jest nadrzędnym modelem produktowym integrującym generyki, który aktywnie reaguje na zagrożenia: szuka wolnego zamiennika w `Availability`, symuluje opłacalność transferu z innego projektu w `Simulation` i automatycznie podejmuje decyzję lub powiadamia człowieka.
7. **W jaki sposób heurystyka *Capability vs Product* potwierdza sens wyodrębnionego w poprzedniej lekcji modułu `Allocation`?**
   - **Odpowiedź:** Potwierdza, że `Allocation` jest domeną produktową (nadbudówką) nad generycznymi *Capabilities* `Availability` (do którego dokłada własne produktowe reguły przypisania do projektu) oraz `Simulation` (po symulacji opłacalności transferu to w `Allocation`, gdzie znajduje się faktyczny stan zasobów projektu, wykonujemy realny transfer).
