# Moduł 07, Lekcja 04: Jak rozpoznawać - Transformacja i Prezentacja

> **Powiązane materiały:**
> - Mapa całego szkolenia: [`../DD_DomainDrivers_mapa.png`](../DD_DomainDrivers_mapa.png)
> - Prezentacja M07L04: [`DD_M07L04_prezentacja.pdf`](./DD_M07L04_prezentacja.pdf)
> - Transkrypcja PDF M07L04: [`DD_M07L04_transkrypcja.pdf`](./DD_M07L04_transkrypcja.pdf)
> - Transkrypcja zbiorcza M07L04: [`DD_M07_transkrypcje.md`](./DD_M07_transkrypcje.md#L143-L186)
> - Nagranie audio M07L04: [`DD_M07L04.mp3`](./DD_M07L04.mp3)
> - Kod `SmartSchedule` (`Optimization` & `Simulation`): [`optimization_facade.py`](../python/smartschedule/optimization/optimization_facade.py), [`simulation_facade.py`](../python/smartschedule/simulation/simulation_facade.py), [`test_simulation_scenarios.py`](../python/tests/smartschedule/simulation/test_simulation_scenarios.py)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji

Lekcja **M07L04** omawia drugą kluczową klasę problemów modelarskich: **Transformację i Prezentację danych** (często występujące razem, bo wyrafinowana prezentacja wymaga serii transformacji). Jej absolutnym znakiem rozpoznawczym jest **brak zmiany stanu systemu** — na tablicy Event Stormingu procesowego nie pojawiają się tu żadne zdarzenia domenowe.

Autorzy pokazują trzy filary tej klasy problemu:
1. **Dobór klocków konstrukcyjnych:** zamiast stanowych agregatów stosujemy **pipeline funkcji** (składalne transformaty i funkcje wyższego rzędu).
2. **Architektura Read Modeli i zasada *Single Source of Truth*:** rozprawienie się ze „złudzeniem kalendarza” Mariana oraz **3 poziomy technicznej realizacji Read Modelu** (Fasada/BFF $\rightarrow$ Widoki zmaterializowane $\rightarrow$ Cache odświeżany zdarzeniami) wraz z **4 złotymi zasadami dla cache'a**.
3. **Praktyka testowania i enkapsulacji technicznego żargonu (Demo):** obrona dwuwarstwowego podziału `Optimization` (słownik plecakowy) $\leftrightarrow$ `Simulation` (czysty język biznesowy i test `PERL-ULTRA-SENIOR`) oraz natura czystych **testów wejście–wyjście**.

---

## 2. Jak rozpoznać Transformację i Prezentację?

### Sygnał na Event Stormingu i klocki konstrukcyjne
- **Znak rozpoznawczy na Event Stormingu procesowym:** **brak zdarzeń (brak zmian stanu systemu)**.
- **Brak stanowych elementów konstrukcyjnych:** w tej klasie problemu **nie stosujemy agregatów** ani innych stanowych klocków DDD.
- **Właściwy styl implementacji — *pipeline funkcji*:**
  - Składamy ze sobą kolejne transformaty danych.
  - Możemy stosować nawet **funkcje wyższego rzędu**, które decydują o tym, w jaki sposób poskładać ze sobą inne funkcje transformujące.

### Szeroka definicja „prezentacji”
Przez **prezentację** nie rozumiemy wyłącznie renderowania ekranów HTML/UI:
- Jest to zarówno **zwrócenie danych do renderowania po stronie użytkownika**, jak i **zwrócenie danych do innego systemu**.
- Z punktu widzenia API odbiorca nie ma znaczenia — **kluczowe jest ustalenie kontraktu, czyli modelu prezentacyjnego** (struktur danych wynikających z kontraktu kwerendy).

---

## 3. Złudzenie „modułu kalendarza” Mariana vs *Single Source of Truth*

Autorzy wracają do Mariana, który kilka tygodni wcześniej potraktował **kalendarz** jako pełnoprawny model dziedzinowy (z planowaniem startu, startowaniem po zaplanowaniu, dodawaniem zasobów, zmianą czasu trwania etapu, zmianą daty startu i automatycznym przeliczaniem dat dla wszystkich etapów).

- **Rzeczywistość:** kalendarz — podobnie jak różnego rodzaju **wyszukiwarki** czy **raporty** — jest wyłącznie **projekcją (Read Modelem)** zmian stanu zachodzących w prawdziwych źródłach prawdy (`Planning`, `Availability` i innych modułach).
- **Skąd bierze się złudzenie?** Użytkownik klika w kontrolki umieszczone na widoku kalendarza, więc wydaje mu się, że „operuje na kalendarzu”.
- **Drugi punkt zasady *Single Source of Truth*:** wszelkie zmiany stanu **muszą najpierw przejść przez źródło prawdy**. Każde kliknięcie w kontrolkę na widoku kalendarza w rzeczywistości wysyła **komendę do odpowiedniego źródła prawdy** — widok jedynie prezentuje odzwierciedlenie (projekcję) tych zmian.

```mermaid
flowchart LR
    UI["Widok Kalendarza (UI)<br/>kliknięcie w kontrolkę"] -- "1. Komenda zmiany stanu" --> SOT["Źródła Prawdy<br/>(Planning, Availability, ...)"]
    SOT -- "2. Projekcja / Zdarzenia zmian stanu" --> RM["Read Model Kalendarza<br/>(Model Prezentacyjny)"]
    RM -- "3. Kwerenda (Odczyt)" --> UI
```

---

## 4. Trzy poziomy technicznej realizacji Read Modelu

Kluczowy warunek ewolucyjności architektury: **API Read Modelu musi zwracać model prezentacyjny** (struktury danych wynikające z kontraktu kwerendy). Dzięki temu możemy bezboleśnie wymieniać jego wewnętrzną implementację między trzema poziomami — zależnie od **driverów wydajności i skalowania** (slajdy 6–9):

| Poziom | Technika implementacji | Kiedy wybrać? | Charakterystyka |
| :---: | :--- | :--- | :--- |
| **1** | **Fasada (*Backend For Frontend*)** | Niskie / umiarkowane wymagania wydajnościowe. | Odpytuje źródła prawdy w locie (kwerendy do źródeł prawdy) i składa wynikowy model prezentacyjny. Najniższy koszt na start. |
| **2** | **Widoki zmaterializowane** | Średnie obciążenie, wspólny silnik bazodanowy wspierający ten mechanizm. | Projekcja utrzymywana na poziomie silnika bazy danych. |
| **3** | **Cache odświeżany zdarzeniami ze źródeł prawdy** | Duże obciążenie odczytowe lub przewidywana duża skala od początku. | Zdenormalizowany odczyt zasilany asynchronicznie zdarzeniami ze źródeł prawdy („bramka nr 3”). |

---

## 5. Cztery złote zasady dla Read Modelu jako Cache'a (Poziom 3)

Gdy decydujemy się na poziom 3 (cache odświeżany zdarzeniami), warto pamiętać o czterech niuansach z wykładu:

1. ***Event-Carried State Transfer* jest tu jak najbardziej OK:**
   - Zdarzenia typu *State Transfer Event* (zdradzające model dziedziny źródła prawdy) są w pełni właściwe do odświeżania cache'a (zgodnie z tym, co omawiano w `M06L04`).
2. **Wygasanie danych bez pisania jobów w źródle prawdy (`TTL`):**
   - Nie trzeba tworzyć po stronie źródła prawdy okresowych jobów, które wykrywają i wysyłają zdarzenia typu *„rezerwacja wygasła”*.
   - Zamiast tego wystarczy przy emisji zdarzenia założenia rezerwacji dodać pole **`TTL` (*Time To Live*)** — dzięki temu **cache sam potrafi się wygasić** we właściwym momencie.
3. **Wielość wyspecjalizowanych cache'y (poliglotyczna persystencja odczytu):**
   - Do tych samych źródeł prawdy można utrzymywać równolegle **wiele różnych cache'y**, dobranych w modelach NoSQL/SQL pod konkretne typy kwerend (np. jednocześnie **bazę grafową** dla zapytań relacyjnych/sieciowych i **SQL** dla innego rodzaju kwerend).
4. **Najważniejsza zasada (slajd 11):**

> [!IMPORTANT]
> ***„Myśl o cache jak o czymś, co zawsze możesz usunąć i odtworzyć ze źródeł prawdy.”***

---

## 6. Część warsztatowa (Demo): Code review Mariana i test `PERL-ULTRA-SENIOR`

### Zarzut Mariana: *„Odwrócony manewr DDD – Design-Driven Domain”*
W scence code review Marian zarzuca zespołowi, że stosują techniczny żargon (graf / problem plecakowy) w modelu dziedzinowym.

### Odpowiedź zespołu — dwuwarstwowa enkapsulacja niepewności
- **Warstwa prywatna [`Optimization`](../python/smartschedule/optimization/optimization_facade.py):**
  - Mówi słownikiem problemu plecakowego (`Item`, wagi, zysk, wybrane przedmioty).
  - Jest **ukrytym, prywatnym szczegółem implementacyjnym**, ponieważ zespół nie jest jeszcze w 100% pewien, czy ten algorytm jest docelowy (modelowanie niepewności co do algorytmu).
  - Posiada własne testy techniczne tego algorytmu.
- **Warstwa biznesowa [`Simulation`](../python/smartschedule/simulation/simulation_facade.py):**
  - Jest **jedynym klientem** warstwy `Optimization`.
  - Mówi **czystym językiem biznesowym** (projekty, wymagane kompetencje, dostępni pracownicy, zysk) — co najlepiej widać w testach domenowych ([`test_simulation_scenarios.py`](../python/tests/smartschedule/simulation/test_simulation_scenarios.py)).

### Przykład z demo: test domenowy z Marianem `PERL-ULTRA-SENIOR`
Zespół modyfikuje test optymalizacji wyboru projektów pod kątem maksymalizacji zysku (trzy projekty na 1 stycznia, zysk: `9`, `99`, `2`):
1. **Bez Mariana:** dostępni są tylko dwaj *Java Midzi* (Leon i Staszek), a najbardziej lukratywny projekt (`99`) wymaga kompetencji **`PERL-ULTRA-SENIOR`**. Symulacja wybiera dwa projekty dające łączny zysk **`9 + 2 = 11`**.
2. **Z Marianem (`PERL-ULTRA-SENIOR` dostępny od 1 stycznia):** symulacja pozwala zrealizować wszystkie 3 projekty, dając łączny zysk **`9 + 99 + 2 = 110`**.

### Natura testów i stanu w klasie problemów Transformacji
- **Czyste testy wejście–wyjście:** symulacje odpowiadają na pytania *„co by było, gdyby…”* (*gdybym zatrudnił, gdybym zwolnił, gdybym wytrenował, gdybym zakupił zasób*). Wszystkie dane podawane są na wejściu przez API symulacji i **nie zmieniają stanu systemu**.
- **Kiedy dopuszczalny jest zapis stanu obliczenia?** Wyłącznie jako **optymalizacja wydajnościowa** (cache obliczeń), gdy symulacja trwa bardzo długo i te same obliczenia często się powtarzają — nigdy jako niezmiennik domenowy.

---

## 7. Pigułka powtórkowa (5 kluczowych pytań i odpowiedzi)

1. **Po czym jednoznacznie rozpoznasz klasę problemów Transformacja i Prezentacja na tablicy Event Stormingu procesowego, jak szeroko autorzy definiują „prezentację” oraz jakie klocki konstrukcyjne (*building blocks*) najlepiej się tu sprawdzają?**
   - **Odpowiedź:** Rozpoznasz ją po tym, że **nie ma na niej zdarzeń (czyli zmian stanu systemu)**; przez „prezentację” rozumiemy zarówno zwrócenie danych do renderowania dla użytkownika, jak i zwrócenie danych do innego systemu (kluczowy jest kontrakt modelu prezentacyjnego); ponieważ ta klasa nie zmienia stanu, nie stosujemy tu stanowych agregatów, lecz np. **pipeline funkcji** (z możliwością składania transformat, a nawet funkcji decydujących, jak poskładać inne funkcje transformujące).

2. **Dlaczego potraktowanie kalendarza przez Mariana jako pełnoprawnego modelu dziedzinowego jest złudzeniem i jak według drugiego punktu zasady *Single Source of Truth* działa w rzeczywistości interakcja użytkownika z takim kalendarzem?**
   - **Odpowiedź:** Kalendarz jest tylko **projekcją (Read Modelem)** zmian stanu z modułów planowania, dostępności i innych; to, że wykonujemy operacje „na kalendarzu”, jest złudzeniem wynikającym z klikania w kontrolki umieszczone na tym widoku — w rzeczywistości każde kliknięcie wysyła **komendę do odpowiedniego źródła prawdy**, bo wszelkie zmiany stanu muszą najpierw przejść przez źródło prawdy.

3. **Jakie są trzy techniczne sposoby (poziomy) implementacji Read Modelu w zależności od driverów wydajności i skalowania oraz co musi zwracać API Read Modelu, abyśmy mogli z czasem bezboleśnie wymieniać jego implementację?**
   - **Odpowiedź:** 1) **Fasada** zwracająca dane bezpośrednio ze źródeł prawdy (rodzaj *Backend For Frontend* przy małych wymaganiach wydajnościowych), 2) **widoki zmaterializowane** (jeśli wspiera je baza danych), 3) **cache odświeżany zdarzeniami** pochodzącymi ze źródeł prawdy (przy dużym obciążeniu); kluczowe jest, aby API Read Modelu zwracało **model prezentacyjny (struktury danych wynikające z kontraktu kwerendy)**, co pozwala dowolnie zmieniać poziom implementacji pod spodem.

4. **Jakie kluczowe zasady i dobre praktyki dotyczą trzeciego poziomu Read Modelu (cache'a odświeżanego zdarzeniami) w kwestii zdarzeń *State Transfer*, wygasania danych, wielości silników bazodanowych oraz usuwalności cache'a?**
   - **Odpowiedź:** Zdarzenia typu ***State Transfer Event*** (zdradzające model źródła prawdy) są tu **jak najbardziej OK**; zamiast pisać w źródle prawdy joby emitujące zdarzenia o wygaśnięciu rezerwacji, przy zdarzeniu założenia rezerwacji dodajemy pole ***TTL (Time To Live)***, dzięki czemu cache sam potrafi się wygasić; dla tych samych źródeł prawdy możemy mieć wiele różnych cache'y (np. bazę grafową i SQL pod różne typy kwerend); a najważniejsze: **myśl o cache'u jak o czymś, co zawsze można usunąć i odtworzyć ze źródeł prawdy**.

5. **Jak w scence z code review Mariana (*„odwrócony manewr DDD – Design-Driven Domain”*) bohaterowie bronią technicznego żargonu plecakowego oraz jak podsumowują naturę testów i stanu w klasie problemów Transformacji (na przykładzie `Simulation` i testu `PERL-ULTRA-SENIOR`)?**
   - **Odpowiedź:** Wyjaśniają, że techniczny słownik plecakowy (`Item`, wagi, zysk) jest schowany w prywatnej, ukrytej warstwie (`Optimization`), ponieważ nie są jeszcze w 100% pewni wyboru algorytmu — natomiast jedynym jej klientem jest warstwa `Simulation`, która **mówi czystym językiem biznesowym** (co widać w testach domenowych, np. z Marianem `PERL-ULTRA-SENIOR`: `9 + 2 = 11` bez Mariana vs `9 + 99 + 2 = 110` z Marianem); ponadto symulacje jako problem Transformacji **nie zmieniają stanu systemu** (testy mają charakter czysty **wejście–wyjście**, bo wszystkie dane podajemy na wejściu), a jedyny powód, by ewentualnie zapisać stan obliczenia, to optymalizacja wydajnościowa (gdyby obliczenia trwały długo i się powtarzały).
