# Moduł 05, Lekcja 03: Heurystyka — główne pytania

> **Powiązane materiały:**
> - Prezentacja: [`DD_M05L03_prezentacja.pdf`](./DD_M05L03_prezentacja.pdf)
> - Transkrypcja PDF: [`DD_M05L03_transkrypcja.pdf`](./DD_M05L03_transkrypcja.pdf)
> - Transkrypcja zbiorcza: [`DD_M05_transkrypcje.md`](./DD_M05_transkrypcje.md#L133-L233)
> - Nagranie audio: [`DD_M05L03.mp3`](./DD_M05L03.mp3)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Cel heurystyki i zasada *Single Source of Truth*

- **Dlaczego to najczęściej stosowana heurystyka:** Daje najlepszy stosunek poświęconego czasu do uzyskanych informacji, wyodrębnia stabilne elementy systemu i bezpośrednio rozwiązuje problem braku **pojedynczych źródeł prawdy (*Single Source of Truth*)**.
- **Zasada *Single Source of Truth* (slajd 3):**
  1. Musi istnieć **jedno źródło prawdy** odnośnie każdego ważnego pytania biznesowego *(mogą istnieć jego kopie ze względów optymalizacyjnych, np. Read Modele)*.
  2. Wszelkie zmiany stanu (*Commands*) muszą **najpierw przejść przez to źródło prawdy**.

---

## 2. Procedura działania heurystyki krok po kroku (slajd 4)

1. **Wypisz aktorów i aktory** (ludzi oraz zewnętrzne systemy), które będą korzystać z systemu.
2. **Zapisz pytania:** Dla każdego aktora zapytaj biznes, na jakie pytania szuka odpowiedzi w systemie (użyj osobnego koloru dla każdego pytania).
3. **Sprawdź istotność pytań:**
   - W ilu miejscach procesu są zadawane (wpływają na proces)?
   - Jak często są zadawane?
   - Czy wpływają na cele strategiczne?
4. **Oznacz zdarzenia wpływające na odpowiedź:** Poproś biznes o oznaczenie kolorem pytania tych zdarzeń (zmian stanu), które wpływają na odpowiedź na dane pytanie.
   - **Wniosek przeciwko *Vertical Slices*:** Zdarzenia wpływające na jedno pytanie leżą w wielu miejscach procesu, często oddalonych o metry na tablicy ES. Naiwne pocięcie systemu pionowo po krokach procesu (*Vertical Slices*) rozrzuca zmianę tego samego stanu po wielu serwisach i niszczy *Single Source of Truth*.
5. **Ustal granice spójności atomowej (transakcyjnej):**
   - **Jak NIE pytać:** *„Które zdarzenia muszą zajść atomowo?”* (biznes nie zna słowa lub ze strachu powie *„wszystkie”*) ani *„Czy byłby problem, gdyby coś nie było spójne?”* (*„tak, jakiś by był”*).
   - **Jak pytać:** Pytaj o **konsekwencje opóźnienia w czasie**: *„Czy byłoby dla was OK, gdyby blokada zasobu zadziałała chwilę po starcie projektu? Jaka byłaby tego konsekwencja?”* — i podsuwaj konkretne scenariusze biznesowe (np. podwójna alokacja tego samego zasobu vs utrata zasobu zaplanowanego wcześniej). Zdarzenia wymagające spójności atomowej muszą znaleźć się w jednym środowisku wykonawczym (jednym module/serwisie).

---

## 3. Skąd biorą się główne pytania? (4 źródła)

1. **Od biznesu (wychodząc od Aktorów):** Pytamy wprost, czego potrzebują aktorzy, by podjąć decyzję.
2. **Z tablicy Event Stormingu Process Level oraz wywiadów:**
   - **Zielone karteczki (Widoki / Read Modele / makiety ekranów):** Co użytkownik musi zobaczyć na ekranie, żeby podjąć decyzję w swojej głowie?
   - **Punkty rozgałęzienia procesu i komendy (polityki / reguły):** Jakie pytanie system musi rozstrzygnąć automatycznie, gdy proces rozwidla się jak torowisko albo gdy reguła broni wykonania komendy?
3. **Z katalogów archetypów modeli biznesowych (gdy biznes nie wie lub mówi ogólnikami):**
   - *Sekret konsultantów:* Często już po *Big Picture ES* (zanim jeszcze powstanie *Process Level ES*) sięgają do literatury (Jim Arlow & Ila Neustadt *Enterprise Patterns and MDA*, David C. Hay *Data Model Patterns*, Len Silverston *The Data Model Resource Book*) i przygotowują stamtąd gotową baterię precyzyjnych pytań dla danej branży.
4. **Ze złożenia wcześniej odkrytych *Deep Modeli* (pytania wygenerowane przez modelarzy):**
   - Mając z analizy *Bottom-Up* dwa głębokie modele: **Graf (`Sorter`)** (ryzyko wykonalności harmonogramu jednego projektu) oraz **Plecak (`Simulation`)** (opłacalność międzyprojektowa), modelarze sami mogą zaproponować biznesowi nowe pytanie: *„Czy opłaca się realizować bardzo ryzykowny projekt, patrząc na symulację jego wpływu na cały portfel projektów?”*.
   - Gdyby nie wcześniejsze odkrycie tych dwóch osobnych *Deep Modeli*, próba odpowiedzi na takie pytanie skończyłaby się ulepieniem jednego sztywnego potworka („grafo-plecaka”).

---

## 4. Trzy kategorie pytań i ich przełożenie na architekturę (slajdy 20–25)

| Kategoria pytania | Charakterystyka | Przykład w `SmartSchedule` |
|---|---|---|
| **1. Single rule, single source of truth (data)** | Model posiada **własne dane**, broni reguł ich zmiany i odpowiada na pytania. Stanowi sekcję krytyczną podlegającą współbieżnemu dostępowi (*concurrency*) i wymaga spójności transakcyjnej. | **`Availability`** (*Czy zasób jest dostępny w danym czasie? Kto założył blokadę?*) |
| **2. Single rule, multiple source of data** *(Single Model)* | **Bezstanowa transformata (algorytm w jednym miejscu):** dane wpadają na wejściu z różnych źródeł (nawet z głowy planisty), brak zmiany stanu i brak problemów współbieżności (wielu kierowników może symulować równolegle). | **`Sorter` / Graf** (*Czy plan się spina i które reguły/krawędzie usunąć?*) oraz **`Simulation` / Plecak** (*Co by było, gdybyśmy przesunęli zasób / zamknęli projekt?*) |
| **3. Many rules, multiple source of data** *(Epizodyczne / API Composition)* | Pytania przekrojowe lub zależne od wariantu procesu, których odpowiedź składamy z wyników kilku istniejących modeli — **nie tworzymy dla nich nowego modelu**, by uniknąć eksplozji modułów. | **Daty startu etapów** (złożenie kolejności z `Sorter` + kalendarza z `Availability`) lub jednorazowe zapytania raportowe. |

---

## 5. Odkrywanie niejawnych poddomen i analiza slajdów 27–29 (`Simulation` vs `New offer appeared`)

- **Reguła odkrywania wspólnego modelu:** Jeżeli na odpowiedź na kilka pozornie różnych pytań (zadawanych przez różnych aktorów i używających innych rzeczowników) wpływa **dokładnie ten sam zestaw zdarzeń (zmian stanu)**, to w rzeczywistości jest to **to samo pytanie i ten sam model**.
- **Case study ze slajdów 27–29 (Oferty przetargowe a `Simulation`):**
  - **Po lewej stronie (slajd 27 i 29):** 4 pytania (*What is an optimal allocation of resources?*, *Does it pay off to move/train a resource?*, *Does it pay off to terminate a project?*, *Who/what is missing in a project?*) opierają się na **tych samych 10 pomarańczowych zdarzeniach stanu** (`Demands added`, `Earnings recalculated`, `Resources allocated`, `Project allocations demand scheduled`, `Resource blocked`, `Skills changed`, `Capability unlocked`, `Resources released`, `Contractual penalty defined`, `Resource instance added`).
  - **Po prawej stronie (slajd 28 i 29):** Prezes wychodząc ze spotkania pyta: *„Czy warto wziąć nowy projekt z przetargu?”* (*Is the offer evaluation profitable?*).
  - **Dlaczego nie budujemy osobnego „Modułu Ewaluacji Ofert”?** Bo na odpowiedź na to pytanie wpływa **dokładnie te same 10 zdarzeń stanu** co po lewej stronie!
  - **Dlaczego kartka `New offer appeared` zmieniła kolor z pomarańczowego (slajd 28) na różowy ze strzałką do pytania (slajd 29)?** Ponieważ pojawienie się nowej oferty na rynku **nie zmienia stanu wewnątrz naszego systemu** — to zewnętrzne **zdarzenie środowiskowe / wyzwalacz (*trigger*)**, które jedynie uruchamia algorytm istniejącego modelu `Simulation`.

---

## 6. Wstępna mapa modeli po M05L03 (slajd 31)

Po nałożeniu heurystyki głównych pytań wyłaniają się:
1. **`Sorter` (Graf)** — układanie etapów i ocena wykonalności harmonogramu (ryzyko wewnątrzprojektowe).
2. **`Simulation` (Plecak)** — symulacje opłacalności ruchów zasobowych, zamykania projektów i nowych ofert.
3. **`Availability` (Dostępność)** — *Single Source of Truth* dla rezerwacji i blokad w czasie.
4. **`Resource` (Inwentarz zasobów)** — lokalny CRUD cech, umiejętności i uprawnień zasobów.
5. **`Project` (Roboczy worek)** — pytania o ogólny status projektu, które wywołują u autorów „niesmak” (zbyt rzeczownikowy worek *Project Management*) i zostaną rozbite w kolejnych lekcjach (m.in. przez *Pivotal Events* w M05L05).

---

## 7. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi z M05L03)

1. **Co pokazują pokolorowane na tablicy ES zdarzenia wpływające na jedno pytanie i dlaczego uderza to w *Vertical Slices*?**
   - Zdarzenia zmieniające stan istotny dla jednego pytania są często rozsiane po całym procesie, więc pocięcie systemu pionowo po krokach procesu rozrzuca modyfikację tego samego stanu po wielu serwisach i niszczy *Single Source of Truth*.
2. **Jak należy pytać biznes o spójność atomową (transakcyjną)?**
   - Zamiast używać słowa „atomowo” (na które biznes ze strachu odpowie „wszystkie”), pytamy o **biznesowe konsekwencje opóźnienia w czasie** (np. *„Co złego się stanie, jeśli blokada zasobu zadziała chwilę po starcie projektu?”*).
3. **Co oznacza sytuacja, w której na kilka różnych pytań wpływa dokładnie ten sam zestaw zdarzeń (zmian stanu)?**
   - Oznacza to, że są to pytania do **tego samego modelu (jednej niejawnej poddomeny)** zadawane z różnych perspektyw — należy je zamknąć w jednym module zamiast duplikować kod w kilku zespołach.
4. **Czym różnią się 3 kategorie pytań (`Availability` vs `Sorter`/`Simulation` vs daty startu etapów)?**
   - `Availability` przechowuje stan i broni jego spójności transakcyjnej przy współbieżnym dostępie (*Single Source of Truth*); `Sorter` i `Simulation` to bezstanowe transformaty algorytmiczne (*Single Model*, dane wpadają na wejściu); a wyliczenie dat startu etapów to złożenie wyników z grafu i dostępności (*API Composition*), które nie wymaga osobnego modelu.
5. **Jak wcześniejsze odkrycie *Deep Modeli* (Graf + Plecak) pomogło przy heurystyce głównych pytań?**
   - Naprowadziło na nowe pytanie biznesowe ze złożenia obu modeli (ocena ryzyka harmonogramu vs wpływ na portfel projektów) i jednocześnie uchroniło przed wpakowaniem tej logiki do jednego sztywnego „grafo-plecaka”.
6. **Dlaczego przy pytaniu *„Is the offer evaluation profitable?”* kartka `New offer appeared` zmieniła kolor z pomarańczowego na różowy ze strzałką?**
   - Bo `New offer appeared` nie zmienia wewnętrznego stanu systemu — jest tylko zewnętrznym **wyzwalaczem (*triggerem*)**, a sama ocena oferty opiera się na tych samych 10 zdarzeniach stanu co pozostałe pytania modelu `Simulation`.
7. **Skąd brać główne pytania, gdy biznes mówi ogólnikami lub nie mamy do niego dostępu?**
   - Z **katalogów gotowych archetypów modeli biznesowych i wzorców analitycznych** (Arlow & Neustadt, Hay, Silverston), do których warto sięgnąć już po *Big Picture ES*.
