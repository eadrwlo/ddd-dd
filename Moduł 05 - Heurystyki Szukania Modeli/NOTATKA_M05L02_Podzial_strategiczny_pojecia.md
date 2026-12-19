# Moduł 05, Lekcja 02: Podział strategiczny — pojęcia

> **Powiązane materiały:**
> - Prezentacja: [`DD_M05L02_prezentacja.pdf`](./DD_M05L02_prezentacja.pdf)
> - Transkrypcja PDF: [`DD_M05L02_transkrypcja.pdf`](./DD_M05L02_transkrypcja.pdf)
> - Transkrypcja zbiorcza: [`DD_M05_transkrypcje.md`](./DD_M05_transkrypcje.md#L33-L131)
> - Nagranie audio: [`DD_M05L02.mp3`](./DD_M05L02.mp3) (`36:56`)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Punkt wyjścia: Dlaczego współpraca między zespołami zawodzi?

- **Agile działa wewnątrz jednego zespołu, ale zawodzi na styku wielu zespołów:**
  - Ceremonie skalowania Agile i „transparentna komunikacja” nie rozwiązują fundamentalnych problemów architektonicznych:
    - Kto ma płacić za wspólny kod?
    - Kto ma płacić za zmiany w jednym obszarze wymuszone przez potrzeby innego obszaru?
    - Dlaczego zmiany propagują się kaskadowo po zespołach, a topologia zespołów ze slajdów nie działa w rzeczywistości?
- **Satyra ze scenki wstępnej („Czapka Architekta”):**
  - Gdy mikroserwisy gadają każdy z każdym (*feature envy*, *data envy*), wrzucenie pod spód wspólnej szyny (`Kafka` dzisiaj, `ESB` w 2003 roku) i dopisanie na górze `Kubernetes` oraz `Cloud` nie zmienia faktu, że moduły nadal są ze sobą ściśle sprzężone.
- **Odpowiedź DDD:**
  - DDD nie rozwiązuje tych problemów magicznie, ale każe spojrzeć na **zależności między kontekstowymi modelami** oraz na **drivery architektoniczne**.

---

## 2. Drivery architektoniczne (*Architectural Drivers*)

> **Kluczowa zasada (punkt odniesienia):** Przed rozpoczęciem projektowania lub audytu architektury musisz określić założone drivery architektoniczne. Bez nich **nie da się ocenić, czy decyzje projektowe są poprawne czy błędne**, bo nie ma punktu odniesienia. Każdy podział jest kompromisem — drivery mówią, co optymalizujemy kosztem czego.

### Główne drivery omawiane w lekcji:

1. **Autonomia modułów (główny, choć nie jedyny driver w kursie)** *(~6:50, str. 2)*:
   - **Niezależność organizacji pracy zespołów** — możliwość wprowadzenia zmiany bez czekania na inne zespoły.
   - **Niezależność procesu wydawania i wdrażania (deploy).**
   - **Odporność na awarie / izolacja błędów** — błąd lub awaria w innym module nie zatrzymuje działania mojego modułu.
   - **Niezależne eksperymentowanie biznesowe** — pomysły jednego obszaru nie są blokowane przez inny obszar.
2. **Pojedyncze źródło prawdy (*Single Source of Truth*)** *(~6:50, str. 2)*:
   - Dążenie do tego, by określona wiedza/decyzja żyła w jednym miejscu, zamiast zmuszać wiele modułów do odpytywania się nawzajem przy każdej decyzji.
3. **Wymienność implementacji lub dostawcy** *(~9:00, str. 3)*:
   - Szczególny przypadek izolacji zmian — możliwość podmiany sposobu realizacji lub zewnętrznego dostawcy bez wpływu na resztę systemu.
4. **Skalowalność wybranych obszarów** *(~9:00 i ~16:05, str. 3–4)*:
   - Wydzielenie części systemu, które mają inne charakterystyki obciążenia.
5. **Strefy bezpieczeństwa (*Security Zones*)** *(~9:00, str. 3)*:
   - Separacja obszarów o różnych wymogach bezpieczeństwa i dostępu.

> **Ważne doprecyzowanie (~16:05, str. 4):** Samo powiedzenie *„system ma być odporny na awarie i skalowalny”* jest **zbyt ogólne**. Do każdego drivera trzeba precyzyjnie określić **atrybuty jakościowe** (np. *„awaria modułu X obarczonego wysokim ryzykiem awarii nie może wpływać na obszar biznesowy Y”*).

---

## 3. Jak NIE dzielić systemu na moduły (4 anty-heurystyki)

1. **Pod makiety ekranów (UI) / optymalizacja pod odczyty:**
   - Dane leżą obok siebie na ekranie wyłącznie dla wygody użytkownika.
   - Podział systemu pod ekrany powoduje utratę spójności przy zapisach oraz konieczność zmian w wielu zespołach przy jednej zmianie reguły biznesowej.
2. **Pionowy podział procesu (krok 1 = moduł 1, krok 2 = moduł 2):**
   - Kończy się dokładnie tym samym problemem rozproszenia reguł i spójności danych co podział pod ekrany.
3. **Grupowanie rzeczowników w hierarchiczne struktury:**
   - Sprawdza się wyłącznie w prostych systemach CRUD. Przy nietrywialnej logice biznesowej prowadzi do kaskadowych zmian.
4. **Ślepe odzwierciedlanie struktury organizacji (Prawo Conwaya jako antywzorzec):**
   - *Prawo Conwaya:* architektura systemu odwzorowuje szlaki komunikacyjne w organizacji.
   - **Pułapka:** Mel Conway pisał o **antywzorcu**! Jeśli komunikacja w firmie (np. w startupie) wygląda jak spaghetti, to skopiowanie jej do architektury da diagram dynamiczny wyglądający jak spaghetti.
   - *(Problem ownershipu przy rozjeździe między działami firmy a modułami rozwiązuje rozróżnienie na moduły **Capability** vs **Product** w dalszych lekcjach).*

---

## 4. Odwrócenie podejścia do modularyzacji i rola heurystyk

| Podejście chaotyczne („najpierw pudełka”) | Podejście inżynierskie („najpierw interakcje”) |
|---|---|
| 1. Najpierw rysujemy prostokąty (moduły/serwisy).<br>2. Potem martwimy się, jak je zintegrować.<br>3. Gdy nie działa — zaczynamy od nowa, aż skończy się czas. | 1. Najpierw badamy **interakcje** (komunikaty, ich częstotliwość i podatność na zmianę struktury).<br>2. Dopiero potem zamykamy je w prostokąty tak, aby **zmiany stanu wymagające spójności atomowej** zachodziły **wewnątrz** prostokąta, a liczba strzałek na zewnątrz była minimalna. |

- **Po co są wysokopoziomowe heurystyki biznesowe („zawężanie stożka możliwości”):**
  - Zanim podejmiemy dziesiątki decyzji technicznych, nakładamy na siebie kilka sproceduralizowanych heurystyk biznesowych i sprawdzamy, **czy się wzajemnie potwierdzają** (czy wskazują te same miejsca cięcia).
  - Heurystyki oddzielają to, co **stabilne**, od tego, co **zmienne**, i zawężają liczbę miejsc, w których musimy przeprowadzać dokładne symulacje pod drivery architektoniczne.

---

## 5. Słownik pojęć strategicznego DDD (ujęcie praktyczne)

Autorzy proponują odczarowanie „zaklęć” z *Blue Booka* Erica Evansa na rzecz konkretnych pojęć inżynierskich: **nadrzędnym celem są autonomiczne modele zamknięte w autonomicznych modułach**.

### 5.1. Domena i Poddomena (*Domain & Subdomain*)
- **Co to jest:** Osobne sfery wiedzy i działalności, które **istnieją w świecie rzeczywistym** (niezależnie od IT).
  - *Przykład w `SmartSchedule`:* Planowanie etapów projektu vs Zarządzanie zasobami (a wewnątrz zasobów poddomeny: szkolenia, urlopy, park maszynowy, magazyn).
  - Niektóre poddomeny są jawne (odpowiadają działom), inne są **ukryte** (istnieją jako nieformalne interakcje między działami, skróty myślowe czy kultura pracy).
- **3 klasy krytyczności poddomen (wg DDD):**
  1. **Core Domain (Kluczowa):** Daje przewagę konkurencyjną (warto poprosić małą firmę o spisanie wizji systemu na kartce A5). Czasem wewnątrz obszarów krytycznych wyłaniają się reużywalne klocki (np. `Availability` / dostępność).
  2. **Generic Subdomain (Generyczna):** Niezbędna do działania, ale nie daje przewagi (np. fakturowanie) — kupujemy gotowca / SaaS.
  3. **Supporting Subdomain (Wspierająca):** Niekrytyczna, ale brak na rynku gotowych rozwiązań — piszemy sami, lecz możemy poświęcić jakość i potraktować ją jako piaskownicę technologiczną.
- **Ewolucja w czasie (Mapy Wardleya):**
  - Wszystko płynie: to, co 3 lata temu było **Core**, dziś staje się **Commodity**.
  - Mapy Wardleya pokazują elementy w 2 wymiarach: **wnoszona wartość** oraz **utorowanie (ewolucja)** — pomaga to decydować, którym zespołom przydzielać jakie moduły (np. dojrzałe moduły oddawać zespołom utrzymaniowym).

### 5.2. Model vs Bounded Context (*Kontekst Ograniczony*)
- **Dlaczego jeden wspólny model na cały system nie działa?**
  - Na studiach i w małych CRUD-ach jeden pakiet encji wystarcza. W dużym systemie (>100 tabel) ze złożoną logiką wbijamy kwadrat w okrągły otwór, bo każda poddomena zadaje inne pytania i wymaga innych operacji.
- **Czym jest Model?**
  - Narzędziem tworzonym **pod kątem konkretnych pytań, jakie chcemy postawić** wobec wycinka rzeczywistości:
    - *Przykład 1 (Bilard):* Model fizyki zderzeń bil (kąt padania, spin, tarcie) jest całkowicie osobnym modelem od modelu naliczania punktów w konkretnej grze bilardowej.
    - *Przykład 2 (Mapy Ziemi u Evansa):* Jedna kula ziemska, ale wiele różnych odwzorowań kartograficznych — jedne zachowują kąty, inne odległości, inne powierzchnię.
    - *Przykład 3 (`SmartSchedule`):* Graf skierowany odpowiada wyłącznie na pytanie: *„co może odbyć się jednocześnie, a co po sobie?”*.
- **Czym jest Bounded Context?**
  - To **przestrzeń pojęć i reguł, w której dany model ma sens** (technicznie: przestrzeń nazw / `package` / `namespace`, które się ze sobą nie przecinają — klasy z jednego modelu nie są parametrami w drugim).
  - **Kontekst historyczny u Evansa (przykład banku):** Bank przeszedł z podziału na działy *Gotówka* i *Karty* na podział *Klienci indywidualni* i *Klienci korporacyjni*. Evans używał **analizy lingwistycznej** (szukania granic znaczeń słów), dlatego nazwał tę granicę *Bounded Context*.
  - **Rekomendacja z kursu:** Zamiast mówić „Bounded Context optymalizacji kosztów”, mów po prostu **„model optymalizacji kosztów”** (a odkrywanie poddomen i bounded contextów traktuj jako nazwy heurystyk prowadzących do znalezienia granic rozłącznych modeli).

### 5.3. Moduł vs Mikroserwis
- **Moduł (definicja robocza w kursie):**
  - Jednostka logicznego podziału kodu i artefakt wdrożeniowy (np. pakiet `.jar` / `.dll` / wydzielony pakiet w Pythonie jak `parallelization` czy `simulation`),
  - Jest **samowystarczalny**: posiada własne API oraz własną bazę (lub wydzieloną część bazy),
  - Wewnątrz opakowuje model w warstwy techniczne (dostęp do bazy, kolejek, **klientów** — *systemów klienckich*, nie ludzi!).
- **Relacja `Model` $\leftrightarrow$ `Moduł` $\leftrightarrow$ `Mikroserwis`:**
  - *Domyślnie (punkt startowy):* **1 rozłączny Model = 1 Moduł** (wdrożony w monolicie modularnym lub jako mikroserwis).
  - *Wyjątki podyktowane driverami architektonicznymi:*
    - Czasem **1 Model $\rightarrow$ kilka Modułów** (szczególne drivery techniczne).
    - Czasem **kilka Modułów $\rightarrow$ 1 Mikroserwis** (wspólny deployment, gdy drivery nie wymagają rozproszenia sieciowego).

---

## 6. Jak uczyć się i facylitować analizę — Cykl Kolba

Praca modelarza i architekta to ciągłe uczenie się domeny i uczenie innych (zespołu oraz biznesu). Alberto Brandolini oparł strukturę Event Stormingu właśnie na **Cyklu Kolba** (fazy zbierania informacji i transformowania ich w wiedzę).

| Typ uczestnika | Jak zbiera informacje | Jak przetwarza wiedzę | Cechy w trakcie sesji modelowania |
|---|---|---|---|
| **1. Rozbieżny / Refleksyjny (*Diverger*)**<br>*(I faza stormingu)* | Konkretne doświadczenia i przykłady | Obserwacja i namysł (bez potrzeby natychmiastowej praktyki) | Duża wyobraźnia, patrzy z wielu perspektyw, wchodzi w buty innych, generuje mnóstwo pomysłów. |
| **2. Teoretyczny / Asymilujący (*Assimilator*)** | Abstrakcyjne modele i pojęcia | Świadome, logiczne eksperymenty myślowe | Ceni idee i spójne abstrakcje wyżej niż relacje z ludźmi, lubi mieć wyznaczony czas na zadanie. |
| **3. Upodabniający / Aktywny (*Converger*)**<br>*(Ostatnia faza stormingu)* | Abstrakcyjne pojęcia i hipotezy | Aktywne eksperymentowanie w praktyce (myślenie dedukcyjne) | Rozwiązuje problemy przez teoretyczne modele i zasady; wierzy, że istnieje **jedno poprawne rozwiązanie**. |
| **4. Pragmatyk / Dostosowujący (*Accommodator*)** | Konkretne doświadczenia i przykłady | Aktywne eksperymentowanie | Nastawiony na dowiezienie celu, działa w oparciu o intuicję i próby w boju zamiast długiego teoretyzowania. |

### Praktyczna wskazówka facylitacyjna:
- Na starcie warsztatu pokaż uczestnikom tabelę z 4 typami i poproś, by każdy przykleił karteczkę tam, gdzie czuje się najlepiej w zetknięciu z nowym problemem.
- Uprzedź grupę, że przejdziecie przez **pełny cykl Kolba** — dzięki temu każdy wykorzysta swój potencjał w swojej fazie, a w fazach mniej komfortowych łatwiej zrozumie powód własnej irytacji czy frustracji.

---

## 7. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi z M05L02)

1. **Dlaczego przed audytem lub dzieleniem systemu trzeba zdefiniować drivery architektoniczne i ich atrybuty jakościowe?**
   - Ponieważ bez nich nie ma punktu odniesienia do oceny, czy podjęte decyzje projektowe i kompromisy są poprawne, a same ogólne hasła (np. „system ma być skalowalny i odporny na awarie”) są zbyt nieprecyzyjne, by przeprowadzić symulację podziału.
2. **Na czym polega pułapka dzielenia systemu pod makiety ekranów (UI) lub pod bieżącą strukturę firmy (Prawo Conwaya)?**
   - Podział pod ekrany (optymalizacja pod odczyty) psuje spójność przy zapisach i wymusza zmiany w wielu zespołach dla jednej zmiany biznesowej, a ślepe skopiowanie struktury organizacji ze szlakami komunikacyjnymi jak spaghetti wygeneruje architekturę-spaghetti.
3. **Na czym polega odwrócenie podejścia przy wyznaczaniu granic modułów („prostokątów”)?**
   - Najpierw badamy **interakcje** (komunikaty, ich częstość i zmienność), a dopiero potem zamykamy je w prostokąty tak, aby zmiany stanu wymagające spójności atomowej zachodziły wewnątrz prostokątów, a liczba komunikatów między nimi była jak najmniejsza.
4. **Po co nakładamy na siebie kilka różnych wysokopoziomowych heurystyk biznesowych przed podjęciem decyzji technicznych?**
   - Aby sprawdzić, czy wzajemnie się potwierdzają (wskazują te same miejsca cięcia), oddzielić obszary stabilne od zmiennych i **zawęzić stożek możliwości** przed dokładnymi symulacjami technicznymi.
5. **Jak powinniśmy traktować poszczególne typy poddomen (*Core*, *Generic*, *Supporting*) i ich ewolucję w czasie?**
   - *Core* daje przewagę nad konkurencją, *Generic* warto oprzeć na gotowych rozwiązaniach, w *Supporting* można poświęcić jakość (np. potraktować jako piaskownicę technologiczną), a z czasem elementy *Core* ulegają utorowaniu w stronę *Commodity* (co pokazują Mapy Wardleya).
6. **Co w praktycznym ujęciu oznacza pojęcie Modelu oraz Bounded Contextu?**
   - Model jest tworzony pod kątem **konkretnych pytań**, jakie chcemy zadać wycinkowi rzeczywistości (dlatego fizyka zderzeń bil i liczenie punktów w bilardzie to dwa osobne modele), a *Bounded Context* to przestrzeń pojęć i reguł (jak przestrzeń nazw / pakiet), w której dany model ma sens.
7. **Jak fazy Event Stormingu (wg Alberto Brandoliniego) łączą się z typami uczestników w Cyklu Kolba?**
   - Mechanika Event Stormingu przeprowadza grupę przez cały Cykl Kolba — od fazy dywergentnej (*Diverger*: zbieranie doświadczeń, wiele perspektyw i pomysłów) aż do fazy konwergentnej (*Converger*: dedukcja, porządkowanie w modele i reguły), dzięki czemu każdy typ uczestnika ma fazę, w której wykorzystuje swój potencjał.
