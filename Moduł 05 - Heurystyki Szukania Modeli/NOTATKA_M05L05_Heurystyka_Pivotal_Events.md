# Moduł 05, Lekcja 05: Heurystyka — Pivotal Events (Zdarzenia piwotowe i zmiana typów)

> **Powiązane materiały:**
> - Prezentacja: [`DD_M05L05_prezentacja.pdf`](./DD_M05L05_prezentacja.pdf)
> - Transkrypcja PDF: [`DD_M05L05_transkrypcja.pdf`](./DD_M05L05_transkrypcja.pdf)
> - Transkrypcja zbiorcza: [`DD_M05_transkrypcje.md`](./DD_M05_transkrypcje.md#L310-L347)
> - Nagranie audio: [`DD_M05L05.mp3`](./DD_M05L05.mp3)
> - Ewolucja mapy modeli (strona 4 — `M05L05`): [`EWOLUCJA_MAPY_MODELI_M05.pdf`](./EWOLUCJA_MAPY_MODELI_M05.pdf)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji

Celem lekcji jest wykorzystanie **zdarzeń piwotowych (*Pivotal Events*)** — czyli kamieni milowych na tablicy Event Stormingu procesowego — oraz **zmiany typów (*Becoming*)** do rozbicia zbyt dużych, workowatych modułów (często kończących się przyrostkiem `-Management`, np. `Project Management`, `Resource Management`) na mniejsze, wyraźne poddomeny operujące na różnych strukturach danych, różnych regułach i różnych dozwolonych operacjach przed i po punkcie zwrotnym.

---

## 2. Dwa sposoby rozpoznawania *Pivotal Events* (granic poddomen)

1. **Trudność wycofania zdarzenia (wymóg osobnego podprocesu kompensacyjnego):**
   - Podczas analizy pytamy biznes: *„Jak trudno jest wycofać to zdarzenie?”*
   - Jeśli cofnięcie **nie jest prostą zmianą flagi/statusu**, lecz wymaga uruchomienia **osobnego podprocesu wycofania** (np. *zwrot towaru* po zdarzeniu sprzedaży lub zapakowaniu paczki), mamy do czynienia z kamieniem milowym (*Pivotal Event*), który wyznacza naturalną granicę między poddomenami.
2. **Poszukiwanie zmiany typów (inne dane, inne reguły, inne dozwolone operacje po prawej stronie):**
   - Sprawdzamy, czym operujemy **przed**, a czym **po** danym zdarzeniu.
   - Jeśli po zdarzeniu piwotowym dokument lub byt ma nieco inną strukturę danych, obowiązują na nim zupełnie inne reguły biznesowe oraz dozwolony jest inny zestaw operacji, oznacza to zmianę istoty rzeczy i granicę modelu.

---

## 3. Case Study: `Rezerwacja -> Oferta -> Zamówienie` vs jedna tabelka `Order` ze statusem

- **Typowa pokusa programistyczna („trzymaj mi yerbę”):**
  - Zamiast tworzyć osobne klasy dla *Rezerwacji*, *Oferty* i *Dokumentu sprzedaży (Zamówienia)*, programista wrzuca wszystko do jednej tabelki/klasy `Order` z polem `status` (`RESERVATION`, `OFFER`, `ORDER`), a w każdej metodzie dopisuje strażników:
    ```java
    if (status == RESERVATION) {
        throw new IllegalOperationException();
    }
    ```
- **Dlaczego pozornie podobne dokumenty to w rzeczywistości osobne modele?**
  - **Inne dane:** *Oferta* może być zrabatowana per klient i zawierać zamienniki towarów, podczas gdy w *Zamówieniu* można ręcznie nadpisać ceny.
  - **Inne reguły i operacje:** Na każdym z tych etapów dozwolone są zupełnie inne akcje i obowiązują inne niezmienniki. W językach obiektowych (klasowych) właśnie **osobne klasy** służą do wyrażania modeli mających inne operacje, inne reguły i inne dane (*„Nie można powiedzieć, że ktoś tworzy zbyt dużo klas — tworzymy ich tyle, ile wymaga natura modelowanego biznesu”*).
- **Kiedy jedna klasa `Order` z `if (status == ...)` będzie działać, a co przez nią tracimy?**
  - **Kiedy działa:** Gdy nad kodem pracuje **jeden zespół** lub gdy zespołów jest więcej, ale **zmiany nie są częste**.
  - **Co tracimy:**
    1. **Wyrazistość modelu** (konieczność czytania „ośmiotysięczników” pełnych warunków `if`).
    2. **Łatwość manipulowania procesem** — gdy nałożymy na to heurystykę **alternatywnych wejść i wyjść z procesu** (z `M05L04`), okaże się, że nie zawsze przed ofertą jest rezerwacja, a po ofercie nie zawsze następuje zakup (np. proces służy wyłącznie do **porównania ofert**). Wówczas w tabelce `Order` pojawia się karykaturalny status **`notReallyOrder`**, a wszystkie moduły w swoim API są zmuszone operować pojęciem `Order`, mimo że w danym przebiegu w ogóle nie dążymy do sprzedaży.

---

## 4. Gerald Weinberg (*Rethinking Systems Analysis and Design*, 1988): *Being*, *Behaving*, *Becoming*

Autorzy odwołują się do klasyfikacji Geralda M. Weinberga z 1988 roku opisującej trzy fundamentalne spojrzenia na system:

| Aspekt wg Weinberga | Znaczenie | Kluczowe pytania analityczne |
| :--- | :--- | :--- |
| **Being** (*Bycie / Stan*) | Struktura danych | *Ile? Jaki typ danych?* |
| **Behaving** (*Zachowanie*) | Operacje i reguły zmiany | *Kto zmienia? Dlaczego zmienia?* |
| **Becoming** (*Stawanie się*) | **Zmiana istoty rzeczy** | ***W co się zmienia? Czy jest to łatwo odwracalne?*** |

- Heurystyka *Pivotal Events* modeluje właśnie aspekt **Becoming** — moment, w którym jedna rzecz staje się z natury czymś innym (np. plan/wizja staje się rozliczanym kontraktem; oferta staje się zamówieniem), co warto zamodelować jako **osobną klasę w osobnym kontekście**, zamiast ukrywać zmianę istoty rzeczy pod flagą statusu.

---

## 5. Wskazówki dla facylitatorów: Jak używać *Pivotal Events* w sesjach `TO BE` vs `AS IS`?

- **Modelowanie stanu `TO BE` (kreacja nowego procesu lub rewitalizacja istniejącego):**
  - **Zaczynamy warsztat od zdarzeń piwotowych** — rozstawienie kamieni milowych na starcie pozwala uniknąć paraliżu przed pustą tablicą i odrywa uczestników od kopiowania starego systemu.
- **Modelowanie stanu `AS IS` (mapowanie zastanej rzeczywistości):**
  - Uczestnicy najpierw wyklejają pełny przebieg procesu, a **na koniec spotkania** dodajemy zadanie wskazania zdarzeń, które trudno wycofać (wymagających osobnego podprocesu).
- **3 pytania kontrolne wokół każdego wskazanego zdarzenia piwotowego (slajdy 8–10):**
  1. *Czym operujemy przed, a czym po takim zdarzeniu?*
  2. *Czy zmieni się struktura danych (np. zostanie o coś wzbogacona)?*
  3. *Czy te struktury mogą być użyte w innych procesach?* *(często dopiero w tym momencie zespół odkrywa alternatywne wejścia i wyjścia z procesu!)*

---

## 6. Zastosowanie w `SmartSchedule`: Rozbicie `Project Management` i `Resource Management`

### 6.1. Antywzorzec przyrostka `-Management` i zdarzenie piwotowe `Project started`
- Kuba i Sławek zauważają, że wyłonione wcześniej moduły `Project Management` i `Resource Management` są zbyt duże i zawierają wiele niezależnych od siebie komend — nazwa kończąca się na **`Management`** działa jak worek-śmietnik, do którego wszyscy wrzucają kolejne funkcje, prowadząc do *Big Ball of Mud*.
- Szukając zdarzenia piwotowego w zarządzaniu projektem, odkrywają moment **uruchomienia projektu (`Project started`)**, po którym zmieniają się reguły, dane i konsekwencje finansowe.

### 6.2. Podział po lewej i prawej stronie piwotu oraz rola `Availability`
1. **Po lewej stronie piwotu $\rightarrow$ `Planning` (Wizja przyszłości):**
   - Wyraża **stan planowany** — wizję tego, jakie zasoby i umiejętności będą potrzebne w przyszłości oraz jak ułożony jest graf etapów (`Stage`).
2. **Moduł `Availability` (Generyczna rezerwacja czasu):**
   - Służy do **rezerwowania zasobów w czasie** (żeby nikt nam ich nie podebrał w wyobrażonej przyszłości), ale **nic nie wie o projektach**, ich etapach ani regułach biznesowych przypisania.
   - Zostaje wywołany zarówno na etapie planowania (wstępna rezerwacja), jak i podczas realnej alokacji lub zwolnienia zasobu z projektu.
3. **Po prawej stronie piwotu $\rightarrow$ `Allocations` + `Cashflow` (Stan faktyczny i rozliczenia):**
   - Odzwierciedla **stan rzeczywisty** po zderzeniu planów z rzeczywistością (*„nigdy nie wiesz, kto lub co faktycznie stawiło się w pracy w momencie rozpoczęcia etapu”*).
   - Odpowiada za **realne przypisanie konkretnych zasobów do trwających przedsięwzięć** (bronione dużo bogatszym zestawem reguł niż sama dostępność kalendarzowa) oraz za **rozliczenia finansowe (`Cashflow`)** — naliczanie wynagrodzeń i opłat za faktycznie wykonaną pracę.
4. **Analogiczny podział dla `Resource Management`:**
   - **Po lewej stronie (`Resources`):** CRUD-owy inwentarz zasobów i ich cech/umiejętności (*co mamy na stanie i co dany zasób potrafi*).
   - **Po prawej stronie (`Allocations`):** Gdzie zasób aktualnie pracuje i za co pobierana/wypłacana jest opłata.

### 6.3. Relacja krotności między `Planning` a `Allocations`
- Relacja między planem po lewej stronie a alokacjami po prawej **nie musi wynosić 1:1**.
- Zależnie od sposobu uruchamiania prac, **jedno drzewo / graf etapów zaplanowany w `Planning` może odpowiadać jednemu projektowi po prawej stronie (`1:1`) albo np. dziesięciu osobnym przedsięwzięciom / podetapom (`1:N`) w `Allocations`**.

### 6.4. Nowa wartość biznesowa („Killer feature dla zarządu”)
- Dzięki temu, że nie nadpisujemy jednego obiektu `Project` kolejnymi statusami, lecz trzymamy osobno **stan planowany (`Planning`)** i **stan faktyczny (`Allocations`)**, możemy w prosty sposób **wyliczyć różnicę (deltę) między planem a rzeczywistością**.
- Pozwala to zarządowi odpowiadać na pytania warte duże pieniądze:
  - *Kto w organizacji potrafi najlepiej planować (czyje plany pokrywają się z rzeczywistością)?*
  - *Co było przyczyną rozjazdu: błąd planisty czy siła wyższa (np. odgórna decyzja dyrektora lub awaria wszystkich koparek)?*

---

## 7. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi z M05L05)

1. **Po jakich dwóch głównych cechach rozpoznajemy na tablicy procesowej zdarzenie piwotowe (*Pivotal Event*) wyznaczające granicę poddomeny?**
   - **Odpowiedź:** Nie da się go wycofać prostą zmianą statusu (wymaga osobnego podprocesu wycofania, np. zwrotu towaru), a po jego wystąpieniu zmieniają się typy danych, reguły biznesowe i dozwolone operacje.
2. **Kiedy zamodelowanie `Rezerwacji -> Oferty -> Zamówienia` jako jednej klasy/tabelki `Order` z instrukcjami `if (status == RESERVATION) throw IllegalOperationException` będzie działać wystarczająco dobrze, a kiedy staje się problemem?**
   - **Odpowiedź:** Działa wystarczająco dobrze, gdy nad kodem pracuje jeden zespół lub gdy zespołów jest więcej, ale zmiany nie są częste. Tracimy jednak wyrazistość modelu oraz łatwość manipulowania procesem — zwłaszcza po nałożeniu alternatywnych wejść i wyjść (np. porównywania ofert bez sprzedaży), co wymusza tworzenie sztucznych statusów w rodzaju `notReallyOrder`.
3. **Jak heurystyka *Pivotal Events* odnosi się do trzech aspektów opisu systemu z książki Geralda Weinberga (*Rethinking Systems Analysis and Design*, 1988): *Being*, *Behaving* i *Becoming*?**
   - **Odpowiedź:** *Being* opisuje strukturę danych (*„ile, jaki typ?”*), *Behaving* zachowanie (*„kto i dlaczego zmienia?”*), natomiast *Pivotal Events* modelują aspekt ***Becoming*** — zmianę istoty rzeczy (*„w co się zmienia?”* i *„czy jest to łatwo odwracalne?”*), którą w językach obiektowych warto wyrazić osobną klasą zamiast flagi w jednym gigantycznym obiekcie.
4. **Jak należy wykorzystywać *Pivotal Events* podczas warsztatów Event Stormingu w zależności od tego, czy modelujemy stan `TO BE` (kreacja/rewitalizacja), czy `AS IS` (zastana rzeczywistość)?**
   - **Odpowiedź:** W sesji **`TO BE`** zaczynamy warsztat od rozstawienia zdarzeń piwotowych, natomiast w sesji **`AS IS`** możemy dodać wskazanie zdarzeń trudnych do wycofania jako zadanie na koniec spotkania, aby pociąć proces na poddomeny i odkryć potencjalne alternatywne wejścia oraz wyjścia.
5. **Co znajduje się po lewej i po prawej stronie zdarzenia piwotowego (*Start Projektu*) po rozbiciu worka `Project Management` w `SmartSchedule` i jaką rolę pełni wobec nich moduł `Availability`?**
   - **Odpowiedź:** Po lewej stronie `Planning` wyraża wizję przyszłych potrzeb i układu etapów; po prawej stronie `Allocations` odzwierciedla faktyczne przypisanie zasobów do trwających prac (z własnymi regułami i rozliczeniem finansowym `Cashflow`), natomiast `Availability` rezerwuje zasoby w czasie na rzecz obu stron, nic nie wiedząc o samych projektach.
6. **Jaka jest relacja krotności między strukturą projektu po lewej stronie (`Planning` — drzewo/graf etapów) a przedsięwzięciami uruchamianymi po prawej stronie (`Allocations`)?**
   - **Odpowiedź:** Zależnie od sposobu uruchomienia prac, jedno drzewo/graf zaplanowany po lewej stronie w `Planning` może odpowiadać jednemu projektowi po prawej (`1:1`) albo np. dziesięciu osobnym przedsięwzięciom/podetapom (`1:N`) w `Allocations`.
7. **Jaką nową wartość biznesową („killer feature dla zarządu”) daje wyraźne oddzielenie modelu stanu planowanego (`Planning`) od stanu faktycznego (`Allocations`)?**
   - **Odpowiedź:** Pozwala łatwo wyliczyć różnicę (deltę) między stanem planowanym a rzeczywistym wykonaniem, dzięki czemu zarząd może sprawdzać, kto potrafi najlepiej planować oraz czy rozjazd wynikał z błędu planisty, czy z siły wyższej (np. decyzji dyrektora lub zniszczenia sprzętu).
