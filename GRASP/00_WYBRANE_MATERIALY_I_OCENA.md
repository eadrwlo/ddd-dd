# Wybrane materiały do nauki GRASP i raport oceny

- **Data audytu:** `2026-12-19`
- **Punkt odniesienia (kanon):** Craig Larman, *Applying UML and Patterns* (wyd. 3, 2004/2005), rozdz. 17 i 25
- **Limit czasu materiałów zewnętrznych:** `≤ 30 min` (tempo natywne `1.0×`, czytanie ~200 słów/min)
- **Łączny czas zwycięskiego zestawu:** **`22,7 min` (~23 min)** — zapas **`7,3 min`** poniżej limitu
- **Szacowany czas czytania tego raportu:** ~5 min

---

## 1. Executive Summary — Zwycięski zestaw ≤ 30 min

Obaj niezależni ewaluatorzy (techniczny i dydaktyczny) zgodnie wskazali **dwa komplementarne źródła tekstowe** ze statusem `OK 200` i werdyktem `PASS` — bez konieczności zamiany wynikającej z błędów merytorycznych lub martwych linków.

| # | Materiał | Typ | Autor / Kanał | Link | Zakres wzorców | Czas [min] | Rola w nauce |
|---:|---|---|---|---|---:|---:|---|
| 1 | *GRASP - General Responsibility Assignment Software Patterns Explained* | Artykuł HTML (EN) | Kamil Grzybek | [kamilgrzybek.com](https://www.kamilgrzybek.com/blog/posts/grasp-explained) | `9/9` | `12,6` (~13) | Pełny rdzeń operacyjny: dosłowne definicje *Problem/Solution* Larmana, C#, nie-UI *Controller*, most do DDD/SOLID |
| 2 | *Protected Variation: The Importance of Being Closed* | PDF, 3 str. (EN) | Craig Larman (red. M. Fowler) | [martinfowler.com](https://www.martinfowler.com/ieeeSoftware/protectedVariation.pdf) | `1/9` deep *(4/9 wzm.)* | `10,1` (~10) | Źródło pierwotne (*IEEE Software*): uzupełnia najsłabszy punkt Grzybka — PV, OCP, *Information Hiding* Parnasa |
| | **SUMA (zestaw podstawowy)** | **2 pozycje** | — | — | **`9/9` + PV deep** | **`22,7` (~23)** | **Ściśle `≤ 30:00` (zapas `7,3 min`)** |

> **Wariant zamienny #1 (czysty kanon UML Larmana):** [Prof. Klaus Ostermann — *4. GRASP Patterns*](https://pl.cs.uni-tuebingen.de/teaching/ss18/se/5_grasp.pdf) (`14,3 min`, `PASS`) + *Protected Variation* Larmana (`10,1 min`) = **`24,4 min`** (zapas `5,6 min`).  
> **Opcjonalna powtórka z pamięci (poza główną sesją):** [`dhana-git` OOD Principles Gist](https://gist.github.com/dhana-git/675d837251b9b8cd4a7a4122695d182c) (`2,2 min` tylko GRASP / `6,3 min` z SOLID i metrykami pakietów; razem z zestawem głównym odpowiednio `24,9 min` lub `29,0 min`).

---

## 2. Metodologia oceny wieloagentowej

Proces wyboru przebiegał w trzech niezależnych etapach:

1. **Faza 1 — Odkrywanie kandydatów:** wstępne zebranie 8 artykułów, 7 głównych pozycji wideo (11 URL-i YouTube) oraz źródeł towarzyszących (repozytoria, wpisy na blogach). Na tym etapie odfiltrowano m.in. martwe `geeksforgeeks.org` (`HTTP 404`), nieweryfikowalne powłoki JS (`boringowl.io`, `hackfrontend.com`), niekompletne wpisy (`dev.to/mgce/...part-2`, `Tobias Olsson` `55:04` dla `3/9`), słabe streszczenia (`androidcode.pl`) oraz materiały wielokrotnie przekraczające budżet (`concordia.ca` 104 str., `PROIDEA` `46:40`, `Rise & Shine Balsanskar` `1:55:21`, `Global Exploration Knowledge Hub 2.0` `10:43`).
2. **Ewaluator 1 — Audyt techniczny i weryfikacja linków:** każdy URL sprawdzono na żywo (`curl -sI -L`, oEmbed i metadane publiczne YouTube). Przeczytano pełną treść wszystkich 8 artykułów, wpis towarzyszący `orbisbit` oraz wszystkie 9 plików `*_after.py` w repozytorium `ArjanCodes/2023-grasp`; stronę 5 `w3.pdf` wyrenderowano wizualnie (`pdftoppm`). Dla wideo bez transkrypcji oceny dokładności są konserwatywne. **Status blokad:** żaden z audytowanych URL-i nie użył ochrony `403`/CAPTCHA; jedynie `bool.dev` odrzuca `HEAD` (`405`), ale poprawnie zwraca `OK 200` na `GET`.
3. **Ewaluator 2 — Dydaktyka i budżet `≤ 30 min`:** ocena pod profil inżyniera zaawansowanego (przerabiającego *Domain Drivers* i *Blue Book* Evansa, programującego w Pythonie) przy twardym limicie `30:00` w tempie `1.0×` (bez sztuczek typu przyspieszenie `1.25×`).

---

## 3. Szczegółowa tabela ocen wszystkich kandydatów

### A. Artykuły i źródła pisane (8)

*Skala: Dokładność (E1, 1–10), Gęstość wiedzy (E1 / E2, 1–10), Dydaktyka (E2, 1–10).*

| Kandydat | URL | Status HTTP | Dokładność | Kompletność | Gęstość (E1/E2) | Dydaktyka | Czas [min] | Werdykt |
|---|---|---|---:|---:|---:|---:|---:|---|
| **Kamil Grzybek** — *GRASP Explained* | [Link](https://www.kamilgrzybek.com/blog/posts/grasp-explained) *(stary URL `301→200`)* | `OK 200` | `9/10` | `9/9` | `9 / 8,5` | `9,0/10` | `12,6` | **WYBRANY (#1) · PASS** |
| **Craig Larman (ed. Fowler)** — *Protected Variation* | [Link](https://www.martinfowler.com/ieeeSoftware/protectedVariation.pdf) | `OK 200` | `10/10` | `1/9` deep *(4/9)* | `10 / 10,0` | `9,5/10` | `10,1` | **WYBRANY (#2) · PASS** |
| **Klaus Ostermann** — *4. GRASP Patterns* | [Link](https://pl.cs.uni-tuebingen.de/teaching/ss18/se/5_grasp.pdf) | `OK 200` | `9/10` | `9/9` | `9 / 7,5` | `8,5/10` | `14,3` | **PASS / Zamiennik #1** |
| **`dhana-git` (Gist)** — *OOD Principles* | [Link](https://gist.github.com/dhana-git/675d837251b9b8cd4a7a4122695d182c) | `OK 200` | `8/10` | `9/9` | `7 / 9,5` | `7,0/10` | `2,2` / `6,3` | **CONDITIONAL / Powtórka** |
| **Cezary Sanecki** — *GRASP - garść zasad...* (PL) | [Link](https://cezarysanecki.pl/2021/12/09/grasp-garsc-zasad-wytwarzania-oprogramowania/) | `OK 200` | `6/10` | `9/9` | `7 / 8,5` | `7,5/10` | `9,0` | **CONDITIONAL / Zapas PL** |
| **Wikipedia** — *GRASP (object-oriented design)* | [Link](https://en.wikipedia.org/wiki/GRASP_(object-oriented_design)) | `OK 200` | `8/10` | `9/9` | `7 / 8,0` | `6,0/10` | `6,4` | **PASS (E1) / Odrz. (E2)** |
| **Artem Polishchuk** — *GRASP Principles* (`bool.dev`) | [Link](https://bool.dev/blog/detail/grasp) | `OK 200 (GET; HEAD 405)` | `4/10` | `9/9` | `5 / 7,5` | `7,0/10` | `6,9` | **REJECT (E1 & E2)** |
| **Wiktor Zychla** — *Wykład 3: SOLID, GRASP* (PL) | [Link](https://ii.uni.wroc.pl/~wzychla/ra2I2J/po/w3.pdf) | `OK 200` | `4/10` | `9/9` | `7 / 8,0` | `6,0/10` | `8,7` / `13,6` | **REJECT (E1 & E2)** |

### B. Materiały wideo (7 głównych pozycji)

*Uwaga: ocena E2 w kolumnie „Gęstość” uwzględnia dyscyplinę budżetu `30:00` (stąd niższa nota dla świetnych, ale ponadlimitowych filmów).*

| Kandydat | URL | Status HTTP | Dokładność | Kompletność | Gęstość (E1/E2) | Dydaktyka | Czas [min] | Werdykt |
|---|---|---|---:|---:|---:|---:|---:|---|
| **ArjanCodes** — *GRASP Design Principles (Python)* | [Wideo](https://www.youtube.com/watch?v=fGNF6wuD-fg) · [Repo](https://github.com/ArjanCodes/2023-grasp) | `OK 200` | `7/10` *(kod)* | `9/9` | `9 / 6,5` | `9,0/10` | `32:01` | **CONDITIONAL / Poza limitem** |
| **Derek Banas** — *OOD 10 & 11* | [Cz. 10](https://www.youtube.com/watch?v=9Y2mZger8kE) · [Cz. 11](https://www.youtube.com/watch?v=ovzDLPfK_T0) | `OK 200` | `8/10` *(meta)* | `9/9` | `8 / 5,5` | `6,5/10` | `36:18` | **PASS (E1) / Odrz. (E2)** |
| **orbisbit** — *Zasady GRASP...* (PL) | [Wideo](https://www.youtube.com/watch?v=YGb3ueJQBQM) · [Blog](https://blog.orbisbit.com/wpisy/grasp-kolejny-zbior-zasad-clean-code-do-zapamietania/) | `OK 200` | `5/10` *(blog)* | `9/9` | `6 / 8,5` | `7,5/10` | `11:26` | **CONDITIONAL / Zapas PL** |
| **Coding Together ENG** — *GRASP Pts 1–4* | [1](https://www.youtube.com/watch?v=L4HLpsFPAtk) · [2](https://www.youtube.com/watch?v=OzwYaYd0GYI) · [3](https://www.youtube.com/watch?v=Cf5wxRElMlM) · [4](https://www.youtube.com/watch?v=5aq-AI4Y9HQ) | `OK 200` *(4/4)* | `7/10` *(opis)* | `9/9` | `6 / 7,5` | `8,0/10` | `12:48` | **CONDITIONAL / Zapas EN** |
| **Learn with Manoj** — *GRASP & LoD* | [Wideo](https://www.youtube.com/watch?v=qQQTIYaQ6xw) | `OK 200` | `7/10` *(opis)* | `9/9` *(3 deep)* | `8 / 9,0` | `8,0/10` | `07:12` | **CONDITIONAL / Opcja Swap** |
| **PHPers / K. Kreft** — *Nie tylko SOLID. GRASP* (PL) | [Wideo](https://www.youtube.com/watch?v=NwQAkxTieQs) | `OK 200` | `6/10` *(abstrakt)* | Niezweryf. | `6 / 5,5` | `6,0/10` | `32:52` | **CONDITIONAL / Odrz. (E2)** |
| **Wisdummy** — *GRASP: Principles of OOD* | [Wideo](https://www.youtube.com/watch?v=v8ORDH7LiuM) | `OK 200` | `4/10` *(brak danych)* | Niezweryf. | `5 / 7,0` | `N/A` | `06:55` | **REJECT (E1 & E2)** |

---

## 4. Uzasadnienie wyboru zwycięzców i odrzuconych materiałów

### Dlaczego wygrali Grzybek + Larman?
Zestaw łączy **asymetryczną kompletność z minimalną redundancją**. Grzybek najlepiej operacjonalizuje wszystkie 9 wzorców w nowoczesnym kodzie — jawnie odrzuca utożsamianie *Controller* z kontrolerem HTTP/MVC (delegując do `AddCustomerOrderCommandHandler`), poprawnie rozdziela *Indirection* (`IMediator`) od *Pure Fabrication* (`ForeignExchange`) i przytacza 4-punktową regułę *Creator* z 3. wydania Larmana. Drobne zastrzeżenia E1 (nieco wąskie ujęcie *Pure Fabrication* jako *Domain Service*, brak rozróżnienia *variation points* vs. *evolution points*, nieużywany parametr `orderId` w `GetOrdersTotal`) nie psują modelu mentalnego. Z kolei 3-stronicowy esej samego Larmana wypełnia dokładnie tę jedną lukę Grzybka: wyjaśnia *Protected Variations* u źródła (Parnas, OCP, mechanizmy niepolimorficzne oraz przestroga *„Pick your battles”* przed spekulatywnymi interfejsami).

### Kluczowe pułapki techniczne wykryte przez Ewaluatora 1
- **Wiktor Zychla (`w3.pdf`, `REJECT`):** utożsamia *Protected Variations* z *Law of Demeter* (`LoD = Protected Variations`), błędnie uznaje *Pure Fabrication* za podtyp *Indirection*, myli fragmentację z niską spójnością, zawiera wizualnie potwierdzony błąd we wzorze Martina (`I = Ce + Ca / Ce` zamiast `Ce / (Ce + Ca)`) i pomniejsza rolę zasad OOP w modelu domenowym (teza sprzeczna z *Blue Bookiem*).
- **`bool.dev` (`REJECT`):** antywzorce wbudowane wprost w kod C# — wstrzykiwanie konkretnych `OrderRepository` i `NotificationService` do encji `Order` (`Order.SaveOrder()`), `new` inline w kontrolerze, `Customer.CreateOrder()` łamiący granice agregatu oraz zrównanie *Indirection* z DIP.
- **ArjanCodes (`CONDITIONAL`, ponad limit):** mimo świetnego stylu Pythona wymaga **erraty**: `03-controller_after.py` to GUI/MVC *Controller* (`simpledialog.askstring`, `mainloop()`), `04-protected_variation_after.py` ma błędne sygnatury w `AppInterface(Protocol)` i odsłonięty SQL, a `09-pure_fabrication_after.py` zostawia nieużywane pole `persistent_storage` w `Payment`.
- **orbisbit (`CONDITIONAL`):** wpis towarzyszący myli *Indirection* z DIP (*„wszystkie relacje… w abstrakcje”*), miesza *Controller* z REST API, nie daje przykładu PV i nazywa *Pure Fabrication* „protezą”.
- **Cezary Sanecki (`CONDITIONAL`):** jawnie myli GRASP *Controller* z endpointami HTTP Springa (choć w kodzie ma poprawny `ShelterCommandHandler`), cytuje nieistniejący `blog.molitorys.pl` i pomija źródło (Larman).
- **Wisdummy (`REJECT`):** link działa (`OK 200`), ale brak opisu, rozdziałów, repozytorium i transkrypcji uniemożliwia audyt.

### Dlaczego odrzucono lub odłożono silne materiały z czołówki?
- **Klaus Ostermann (`14,3 min`, `PASS`):** znakomity materiał akademicki, ale oparty na 2. wyd. Larmana (drobne różnice w *Creator* i numeracji rozdziałów), bez współczesnego kodu i kontekstu DDD — zostaje jako **najlepszy zamiennik 1:1**.
- **ArjanCodes (`32:01`) i Derek Banas (`36:18`):** oba przekraczają twardy budżet `30:00` w tempie `1.0×`; Banas ma dodatkowo nerwowe tempo z 2012 r. i drobne zawężenie *Indirection*/PV do interfejsów w opisie cz. 11.
- **Learn with Manoj (`07:12`):** dodanie go do zestawu dałoby `29:54` (zaledwie 6 s zapasu) i powtórzyło 3 wzorce (*Expert, Creator, Pure Fabrication*).
- **Wikipedia (`6,4 min`) i `dhana-git` (`2,2 min`):** alfabetyczny układ Wikipedii psuje narrację dydaktyczną (i zawęża PV do polimorfizmu), a Gist pozbawiony jest przykładów — dlatego najlepiej sprawdza się wyłącznie jako szybka karta powtórkowa po czasie.

---

## 5. Przewodnik po notatkach w tym katalogu

Poniższe notatki po polsku tworzą kompletny, zwięzły pakiet do nauki (łączny czas czytania obu plików notatek również mieści się w **`≤ 30 min`**):

1. [01_GRASP_SKONDENSOWANE_NOTATKI.md](file:///home/user/Pulpit/My/DDD/GRASP/01_GRASP_SKONDENSOWANE_NOTATKI.md) — skondensowana synteza wszystkich 9 wzorców GRASP w oparciu o kanon Larmana, przykłady i najczęstsze pułapki.
2. [02_GRASP_VS_DOMAIN_DRIVERS_I_BLUE_BOOK.md](file:///home/user/Pulpit/My/DDD/GRASP/02_GRASP_VS_DOMAIN_DRIVERS_I_BLUE_BOOK.md) — most łączący wzorce GRASP z materiałem kursu *Domain Drivers* oraz *Blue Bookiem* Erica Evansa.
