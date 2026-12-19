# Moduł 05, Lekcja 08: Destylacja kontekstów — dwukierunkowa analiza lingwistyczna

> **Powiązane materiały:**
> - Mapa całego szkolenia: [`../DD_DomainDrivers_mapa.png`](../DD_DomainDrivers_mapa.png)
> - Prezentacja: [`DD_M05L08_prezentacja.pdf`](./DD_M05L08_prezentacja.pdf)
> - Transkrypcja PDF: [`DD_M05L08_transkrypcja.pdf`](./DD_M05L08_transkrypcja.pdf)
> - Transkrypcja zbiorcza: [`DD_M05_transkrypcje.md`](./DD_M05_transkrypcje.md#L424-L512)
> - Nagranie audio: [`DD_M05L08.mp3`](./DD_M05L08.mp3)
> - Ewolucja mapy modeli (strony 6–7 — `M05L08`): [`EWOLUCJA_MAPY_MODELI_M05.pdf`](./EWOLUCJA_MAPY_MODELI_M05.pdf)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji

Celem lekcji jest przejście od odkrytych w rzeczywistości **poddomen** do zaprojektowanych na poziomie rozwiązania **Bounded Contextów (autonomicznych modeli)** poprzez **destylację kontekstów**, czyli systematyczne pozbywanie się nieistotnych szczegółów z przestrzeni modelowania.

Autorzy wprowadzają **dwukierunkową analizę lingwistyczną**:
1. **Kierunek 1 — Usuwanie wieloznaczności:** jedno słowo (np. `Zasób`, `Projekt`, `Dokument`, `Ogłoszenie`) ma zupełnie różne znaczenie, dane i reguły w różnych kontekstach.
2. **Kierunek 2 — Generalizacja (uogólnienie, wyabstrahowanie, zmiana reprezentacji):** wiele różnych słów z języka biznesu (np. `pracownik`, `koparka`, `sala`, `etap projektu`) znaczy dokładnie to samo w pewnym wydestylowanym kontekście (np. w `Availability` są to po prostu `ResourceId`, `OwnerId` oraz blokada w `TimeSlot`).

Na koniec lekcji poznajemy procedurę destylacji krok po kroku na przykładzie `Availability`, rozbijamy worek zarządzania zasobami w `SmartSchedule` (`Capability` / inwentarz vs `Employee` i `Device` za fasadą `Resource`) oraz weryfikujemy granice modeli za pomocą **7 dodatkowych heurystyk i driverów architektonicznych**.

---

## 2. Część teoretyczna: Od poddomen do wydestylowanych kontekstów

### 2.1. Poddomeny vs Bounded Contexts („Mamę oszukasz, tatę oszukasz, ale życia nie oszukasz”)
- **Poddomeny odkrywamy, a Bounded Contexty wymyślamy:**
  - Domeny i poddomeny istnieją obiektywnie w świecie rzeczywistym — my ich nie wymyślamy, lecz odkrywamy to, co już istnieje.
  - **„Mamę oszukasz, tatę oszukasz, ale życia nie oszukasz” (slajd 4):** To, że jakiejś poddomeny nie odkryliśmy podczas analizy, nie oznacza, że ona zniknie. Na poziomie rozwiązania i tak zostanie **niejawnie zaimplementowana** — jako magiczne statusy, kaskady `if`-ów do *special case'ów* oraz plątanina komunikatów między modułami (jak w naiwnych rozwiązaniach *Dung Divers*).
- **Rys historyczny a współczesne organizacje:**
  - Gdy na początku XXI wieku powstawała pierwsza książka o DDD (*Blue Book* Erica Evansa), organizacje nie były jeszcze przesiąknięte IT i brakowało tzw. *alignmentu* — wówczas jawne mapowanie pomiędzy poddomenami z rzeczywistości a rozwiązaniami technicznymi (*Bounded Contexts*) było nieodzowne.
  - Współczesne książki o DDD często pomijają głębokie odkrywanie ukrytych poddomen (przez co nadal potrzebują rozbudowanego mapowania między poddomenami a kontekstami).
  - W kursie *Domain Drivers* kładziemy nacisk na **intensywne poszukiwanie generycznych poddomen**, dzięki czemu stają się one **naturalnymi kontekstami dla wyspecjalizowanych modeli**. Dlatego w nowoczesnych systemach wygodniej jest uprościć nomenklaturę i mówić po prostu o **osobnych, autonomicznych modelach** wyspecjalizowanych do rozwiązywania konkretnych zadań (np. *model optymalizacji kosztów*, *model symulacji projektów* zamiast *Bounded Context optymalizacji kosztów*).
- **Reguła kciuka na start i koszt kuli błota:**
  - Na początku przyjmujemy prostą regułę kciuka: **każda poddomena = osobny Bounded Context** (w szczególności każda poddomena generyczna to osobny kontekst stanowiący reużywalne *Capability*, a każda domena procesowa planowana jako osobny *Product* również otrzymuje własny kontekst dla niezależności prac).
  - Dopiero podczas destylacji weryfikujemy, czy niektóre modele są tak podobne, że jeden kontekst może pokryć kilka poddomen — pamiętając przy tym, że pozorne podobieństwo dzisiaj nie oznacza podobieństwa za kilka iteracji. Naiwne łączenie modeli dla zaoszczędzenia kilku godzin pracy może zapoczątkować toczenie się **Wielkiej Kuli Błota** (najbardziej kosztowna kula błota, jaką widzieli autorzy, pochłonęła **14 milionów złotych w jeden rok**).
  - Jednocześnie granice kontekstów **nie są żelbetonowymi ścianami** (*„Jedyną stałą jest zmiana”*, slajd 15) — na poziomie taktycznym świadome zarządzanie *couplingiem* pozwoli łatwo przenosić klasy i funkcje między kontekstami wraz z rozwojem wiedzy lub zmianą biznesu.

---

### 2.2. Pięć celów tworzenia modeli dziedzin (slajdy 7–12)

Można stworzyć wiele modeli tej samej rzeczywistości. Jak ujmuje to poetycka metafora Sławka:
> **„Modele nie są kopią rzeczywistości, ale jak gdyby jej cieniem rzucanym na płaszczyznę problemu.”**

Tworzymy modele dziedzin w pięciu głównych celach:
1. **Płaszczyzna komunikacji** — do rozmowy z ekspertami dziedzinowymi (osobami, które wiedzą, jak działa biznes, lub chcą się dowiedzieć), dlatego reprezentacja modelu musi być czytelna dla osób nietechnicznych.
2. **Baza wiedzy** — szczególnie cenna wtedy, gdy domena i jej reguły są złożone.
3. **Narzędzie do zadawania pytań** — pozwala formułować sensowne pytania pogłębiające zrozumienie problemu.
4. **Narzędzie do walidacji pomysłów** — pozwala testować hipotezy biznesowe i architektoniczne „na sucho”.
5. **Projekt do implementacji** — cel, na którym finalnie zależy nam najbardziej: model jest projektem tego, jak ma działać serce systemu. Dobieramy go tak, aby spełniał założone drivery architektoniczne i aby *„kodzik pisało się nam łatwo, prosto i przyjemnie”* (choć nie musimy się z tym obnosić przed biznesem).

---

### 2.3. Analiza lingwistyczna — Kierunek 1: Usuwanie wieloznaczności (slajdy 16–31)

Pierwszy poziom destylacji kontekstów polega na wychwyceniu słów, które w języku biznesowym brzmią tak samo, ale w różnych domenach oznaczają zupełnie co innego:
- **Przykład `Zasób` (`Resource`) i `Projekt` (`Project`) w `SmartSchedule`:**
  - W kontekście planowania projektów zasób dodajemy do etapów (`PlanningResource`), natomiast w kontekście inwentarza zasobów ten sam zasób wymaga serwisowania (`MaintenanceResource`).
  - Wspólne jest wyłącznie `ID` — na poziomie rozwiązania potrzebujemy osobnych klas z innymi danymi i metodami (a jeśli jeden zespół pracuje nad dwoma kontekstami, warto nadać klasom przydomki, bo same nazwy pakietów/namespace'ów zwykle nie wystarczą).
  - **Pułapka jednej klasy i „wyścig commitów”:** Zsumowanie wszystkich pól i metod ze wszystkich kontekstów w jednej gigantycznej klasie `Resource` prowadzi do gry pt. **„wyścig commitów”** (*„ten, kto pierwszy się spushuje, idzie do domu, a frajerzy się mergują”*).

#### Scenka rodzajowa #1: Dokument zamówienia (slajdy 19–20)
- **Pozorna sprzeczność:** Ekspert dziedzinowy mówi: *„Dokument ma zawsze jedną pozycję”*, a zdanie później: *„Dokument ma wiele pozycji”*.
- **Diagnoza modelarza:** Kiedy słyszymy sprzeczne informacje o jakimś rzeczowniku, po pierwsze rozmawiamy o **zachowaniach**, a po drugie wiemy, że na pewno mamy do czynienia z **różnymi kontekstami**:
  - W kontekście **zamówień do produkcji** dokument zamówienia może mieć **wiele pozycji**.
  - W kontekście **zleceń na konkretną linię produkcyjną** dokument ma **zawsze jedną pozycję**, ponieważ dana linia produkcyjna wytwarza tylko jeden rodzaj elementów.
  - Ekspert pokrywał swoją wiedzą dwa konteksty i używał jednego słowa „dokument” na określenie dwóch różnych bytów.

#### Scenka rodzajowa #2: „Ogłoszenie” w systemie reklamowym (slajdy 21–31)
Ekspertka dziedzinowa opisuje wymagania jednym rzeczownikiem **„ogłoszenie”**:
- *Jako manager sprzedaży chcę dodać nowe **ogłoszenie**, aby klienci mogli je kupić. Definiuję kategorię, cenę i częstotliwość emisji. Mogę zmienić kategorię i wpływa to na już sprzedane **ogłoszenia** (chyba że zostały wydrukowane — wtedy nie). Mogę zmienić częstotliwość, ale nie wpływa to na już sprzedane **ogłoszenia**.*
- *Jako pracownik HR chcę kupić **ogłoszenie**, aby pojawiło się w gazetach i socialach. Czasem chcę zmienić częstotliwość emisji (o ile nie przekroczy to mojego budżetu) albo zamienić pozostały budżet na inne medium.*
- *Jako redaktor gazety chcę widzieć zmiany w treści **ogłoszenia** do momentu wydruku, bo później jest za późno.*

- **Antywzorzec (jedna klasa `Ogłoszenie`):** Zagnieżdżone `if`-y po wielowymiarowych statusach i eksplozja kombinatoryczna przypadków testowych (*„ludzie ludziom zgotowali ten los”*).
- **Rozwiązanie (pół godziny analizy poddomen, zdarzeń piwotujących i archetypów biznesowych):**
  Zamiast jednego „Ogłoszenia” odkrywamy trzy osobne modele odpowiadające klasycznym archetypom (z książek Arlowa & Neustadta):
  1. **Szablon ogłoszenia (*Product Template* / Szablon produktu)** — którym handluje manager sprzedaży (definiuje domyślne parametry i kategorie).
  2. **Produkt reklamowy (*Product Instance* / Instancja produktu)** — kupowany i konfigurowany w ramach budżetu przez pracownika HR.
  3. **Zlecenie realizacji / druku (*Order* / Zlecenie)** — procesowane przez redaktora gazety do momentu wydruku.

---

### 2.4. Analiza lingwistyczna — Kierunek 2: Wiele słów o tym samym znaczeniu i 3 techniki generalizacji (slajdy 32–35)

Podczas gdy klasyczna literatura DDD skupia się niemal wyłącznie na usuwaniu wieloznaczności (Kierunek 1), wyższy poziom modelowania polega na zauważeniu sytuacji odwrotnej: **wiele różnych słów z języka biznesu ma dokładnie takie samo znaczenie (jest nierozróżnialnych od siebie) w pewnym kontekście**.

Na slajdzie 34 autorzy wyróżniają **3 techniki generalizacji**:

| Technika generalizacji | Na czym polega mechanizm? | Przykład biznesowy z lekcji |
| :--- | :--- | :--- |
| **1. Uogólnienie** (*Generalization*) | **Pozbycie się nieistotnych dla kontekstu szczegółów** (niemających wpływu na modelowany problem) i **pozostawienie części wspólnej**, która występowała w oryginalnych pojęciach. | `Zamówienie` i `Faktura` są zupełnie czymś innym w swoich własnych kontekstach, ale w kontekście **obiegu dokumentów** (gdzie sprawdzamy, kto co może widzieć) uogólniamy je do pojęcia **`Dokument`** i zostawiamy tylko wspólną część: `numer` oraz `datę utworzenia`. |
| **2. Wyabstrahowanie** (*Abstraction*) | **Wyłonienie zupełnie nowych, istotnych pojęć, których nie było bezpośrednio w puli pojęć konkretnych** — dostrzeżenie, że z perspektywy danego problemu pozornie niepodobne do siebie byty zachowują się identycznie. | W kontekście szkoleń lub serwisu `pracownicy` (urlopy, szkolenia) i `maszyny` (wymiana oleju) są zupełnie inne, ale w kontekście **planowania projektu** nie musimy odróżniać od siebie pracowników, koparek, materiałów czy sal — wyabstrahowujemy z nich nowe pojęcia: **`Dostępność` (*Availability*)** oraz **`Zdolności` (*Capabilities*)**. Podobnie archetyp `Instancji produktu` nie rozróżnia, czy sprzedajemy reklamę, czy worek ziemniaków. |
| **3. Zmiana reprezentacji** (*Representation Change*) | Przekształcenie opisu problemu na inną strukturę formalną/matematyczną (jak w *Deep Models* z Modułu 03), w której problem rozwiązuje się prostym, znanym algorytmem. | Przekształcenie zależności między etapami projektu na **graf skierowany (`Sorter`)** albo reprezentacja kalendarza jako znormalizowanych segmentów czasu w `Availability`. |

> [!TIP]
> **Czy do wyabstrahowania trzeba znać domenę na wylot?**
> Niekoniecznie! Zdolność do abstrahowania nie jest powszechna ani wśród programistów, ani wśród analityków (nawet tych znających domenę od podszewki). Dlatego autorzy pokazują **proceduralną technikę destylacji kontekstów**, którą można zastosować krok po kroku bez głębokiej znajomości domeny.

---

### 2.5. Proceduralna destylacja kontekstu na przykładzie `Availability` (slajdy 36–41)

#### Krok 1: Zbieranie surowych faktów (komend i zdarzeń) spod głównego pytania
Mając za sobą Event Storming oraz heurystykę głównych pytań (`M05L03`), bierzemy na warsztat pytanie: **„Czy dany zasób jest dostępny w zadanym okresie?”** i zbieramy wszystkie komendy oraz zdarzenia z tablicy ES, które zmieniają stan wpływający na odpowiedź:
- Komenda z kontekstu planowania: *„Przypisz urządzenie [X] o zdolności [Y] przez kierownika [K] do etapu [E] na okres [T]”* $\rightarrow$ zdarzenia: *„Urządzenie przypisane”* / *„Brak możliwości przypisania urządzenia”* (gdy koliduje inny etap; uwaga: szukanie zamienników nie należy do `Availability`!).
- Komenda zwolnienia urządzenia z kontekstu planowania.
- Komenda wycofania urządzenia z puli z kontekstu inwentarza/parku maszynowego (zniszczenie lub sprzedaż).
- Komenda zablokowania urządzenia na czas przeglądu z kontekstu serwisowania.

> [!IMPORTANT]
> **Złota zasada facylitacji podczas zbierania informacji od biznesu:**
> Podczas Event Stormingu z uczestnikami biznesowymi (którzy operują konkretnymi słowami typu „koparka”, „łyżka”, „kierownik”) **nie wolno nam zrywać cienkiej linii porozumienia i zarzucać rozmówców naszymi pomysłami na generyczne abstrakcje!** Podczas spotkania z biznesem wyłączamy zewnętrzne płaty kory nowej (obwód *Task Positive Network*) i zbieramy fakty w ich języku. **Czas na abstrahowanie przychodzi dopiero podczas tworzenia mapy kontekstów.**

#### Krok 2: Proceduralna destylacja słowo po słowie
Zadajemy pytania kontrolne do każdego pojęcia z konkretnej komendy/zdarzenia:

| Pojęcie z surowej karteczki ES | Pytanie destylujące w kontekście `Availability` | Wynik destylacji w modelu `Availability` |
| :--- | :--- | :--- |
| **`Kierownik projektu` / `Projekt`** | Czy właścicielem blokady jest kierownik (który może się zmienić), czy projekt (a co, jeśli jutro będzie to inne przedsięwzięcie)? Musimy jedynie wiedzieć, kto ma prawo zmienić blokadę, a kto nie. | Wyabstrahowanie / uogólnienie do **`OwnerId`** (lub **`PartyId`** w terminologii archetypu strony w relacji). |
| **`Urządzenie` / `Pracownik` / `Pomieszczenie`** | Czy w tym kontekście obowiązują inne reguły dla maszyn, a inne dla ludzi czy sal? | Na tym etapie nie widać takich przesłanek $\rightarrow$ **`ResourceId`** (ogólny zasób). |
| **`Zdolność zasobu` (`SQL`, `CSS`, `łyżka`, `pług`)** | Jak to uogólnić? Jest już uogólnione do `Capability`, ale **czy my w ogóle potrzebujemy tej informacji w `Availability`?** | **Całkowite pozbycie się informacji!** W `Availability` destylacja tego pojęcia nie polega na uogólnieniu, lecz na jego całkowitym odrzuceniu (jest ono istotne w `Allocation` / `Resources`, ale nie tutaj). |
| **`Czas` (`od kiedy – do kiedy` vs `od kiedy i na ile`)** | Jak zamodelować przedział czasu? | Na poziomie implementacji ukryjemy szczegóły w obiekcie **`Value Object`** (np. `TimeSlot`). |
| **`Przypisanie do etapu projektu`** | Czy dla `Availability` ma znaczenie, czy przypisujemy zasób do etapu, do projektu, czy np. przyczepę do traktora? | Nie! Chcemy po prostu **zablokować zasób (`block` / `disable`) na dany okres i zapamiętać właściciela tej blokady (`Owner`)**. |

#### Krok 3: Wnioski architektoniczne z destylacji `Availability`
1. **Dlaczego zdarzenia brzmią teraz jak parafrazy komend?**
   - Podczas Event Stormingu procesowego zdarzenie będące prostą parafrazą komendy (np. `Zablokuj zasób` $\rightarrow$ `Zasób zablokowany`) powinno zapalić czerwoną lampkę jako potencjalny brak staranności w odkrywaniu reguł.
   - Jednak w **precyzyjnie wyciętym, silnie wydestylowanym i prostym kontekście generycznym** (jakim jest `Availability`) zjawisko zdarzeń będących parafrazami komend jest **całkowicie normalne i pożądane**! (Ponadto na poziomie implementacji komenda nie musi być wzorcem *Command Handler*, lecz metodą w serwisie/fasadzie, a zdarzenie nie musi lecieć na *Event Bus*, jeśli wystarczy zmiana pola w klasie).
2. **Ochrona przed przeciekaniem kontekstów (*Context Leaking*):**
   - Wyznaczenie granicy `Availability` określa, jakimi pojęciami operujemy wewnątrz, a **jakich pojęć kategorycznie nie wpuszczamy do środka**.
   - **Przeciekanie kontekstów (*Context Leaking*)** polega na tym, że gdy zaprosimy do modelu pojęcia z innych kontekstów (np. `Etap`, `Urlop`, `Umiejętność`), to każda zmiana w tamtych kontekstach będzie kaskadowo wymuszać zmiany w naszym modelu.
3. **Gdzie zostaje *Ubiquitous Language*?**
   - Bogate słownictwo domenowe z Event Stormingu **nie ginie** — zostaje zachowane w **kontekstach wyższego rzędu** (np. w domenach procesowych/produktowych `Planning`, `Allocation`, `Employee`), a mapowanie między językiem biznesowym a generycznym odbywa się w kodzie.
4. **Zasada *Single Source of Truth* (slajd 41) i rola modelarza:**
   - Slajd 41 definiuje dwie twarde reguły:
     1. **Musi istnieć jedno źródło prawdy odnośnie każdego pytania biznesowego** *(1.1. mogą istnieć cache ze względu na wydajność)*.
     2. **Wszelkie zmiany stanu muszą najpierw przejść przez źródło prawdy.**
   - **Dlaczego rola modelarza jest nieodzowna?** Architekci znają hasło *Single Source of Truth*, ale rzadko wiedzą (i rzadko chcą zgłębiać), jakie są **główne pytania biznesowe**. Z kolei analitycy znają pytania biznesowe, ale nie rozumieją, jak wpływają one na architekturę i jak naprawdę działają bazy danych czy kolejki (przez co ich podpowiedzi techniczne bywają „niedźwiedzią przysługą” opartą na urojeniach o działaniu maszyny). **Modelarz integruje oba te światy.**

---

## 3. Część warsztatowa: Demo Storming w `SmartSchedule` i 7 dodatkowych heurystyk

### 3.1. Rozbicie zarządzania zasobami: „Czy mogę koparkę wysłać na wakacje, a człowieka na wymianę oleju?” (slajdy 42–46)

W rozmowie warsztatowej Kuba i Sławek przyglądają się pojęciom `Projekt` oraz `Zasób` na mapie `SmartSchedule`:
1. **`Projekt` w wielu kontekstach:** Słowo `Projekt` pojawia się niemal wszędzie i w każdym kontekście znaczy coś innego. Po wejściu w modele taktyczne w każdym z tych miejsc będzie można wyabstrahować je do pojęcia znanego z literatury i gotowych modeli.
2. **Dylemat wokół `Zarządzania zasobami` (*Resource Management*):**
   - Kuba zauważa komendy specyficzne dla podtypów: **„Czy ja mogę koparkę wysłać na wakacje? Brzmi to dziwnie. To inaczej: czy mogę człowieka wysłać na interwałową wymianę oleju?”**.
   - Z drugiej strony zarówno człowiek (`Employee`), jak i koparka (`Device`) posiadają pewne generyczne **`Capabilities`** (umiejętności, uprawnienia, assety).
   - Dodatkowo pojawia się ważny driver otwartości na zmiany: **gdy w przyszłości dojdzie nowy rodzaj zasobu (np. przestrzeń magazynowa lub materiały), nie chcemy zmieniać ani integrować od nowa modułów `Allocation` i `Availability`!**
3. **Decyzja architektoniczna (Inwentarz `Capability` vs specyficzne modele za fasadą `Resource`):**
   - **Wspólne cechy (Inwentarz / `Capabilities`):** W kontekście inwentarza cech (`Capability` / `CapabilityScheduling`), a także w `Allocation` i `Availability`, **nie odróżniamy od siebie typów zasobów** — każdy zasób dostarcza po prostu określone zdolności (`Capability`) w określonym czasie.
   - **Specyficzne modele per typ zasobu (`Employee`, `Device`):** Aby planować pracownikowi urlopy (`Add vacation`), zwolnienia lekarskie (`Add sick leave`) czy ścieżki szkoleń, a koparce przeglądy techniczne — czyli czynności specyficzne dla podtypu, które w efekcie wpływają na `Availability` — potrzebujemy **osobnych modeli dla `Employee` i `Device`**.
   - **Przykrycie wspólną fasadą `Resource` i driver RODO:** Na start przykrywamy te specyficzne modele fasadą **`Resource`** (co widać w [`EWOLUCJA_MAPY_MODELI_M05.pdf`](./EWOLUCJA_MAPY_MODELI_M05.pdf) na stronach 6–7 oraz w kodzie Pythona), dzięki czemu późniejszy refaktor będzie szybki i prosty. Co więcej, regulacje takie jak **RODO** (prawo do bycia zapomnianym / anonimizacja cech pracownika, która nie dotyczy koparki — *„chyba że koparka osiągnie samoświadomość”*) w naturalny sposób wymuszą osobny model dla `Employee`.

#### Odniesienie do kodu w repozytorium `SmartSchedule` (`/home/user/Pulpit/My/DDD/python`)
W docelowej strukturze pakietu `smartschedule/resource/` (na branchu `main`) widzimy dokładne odzwierciedlenie tej decyzji:
- [`resource_facade.py`](../python/smartschedule/resource/resource_facade.py) — wspólna fasada `ResourceFacade`, która deleguje zapytania o wszystkie zdolności (`find_all_capabilities()`) do `EmployeeFacade` oraz `DeviceFacade`.
- [`employee_facade.py`](../python/smartschedule/resource/employee/employee_facade.py) — specyficzny model pracownika (`name`, `last_name`, `seniority`, `skills`, `permissions`), który wystawia jego `Capabilities` do alokacji i zawiera miejsca na specyficzne procesy kadrowe (`# TODO: add vacation, call availability`, `# TODO: add sick leave, call availability`).
- [`device_facade.py`](../python/smartschedule/resource/device/device_facade.py) — specyficzny model urządzenia (`model`, `assets: set[Capability]`).

---

### 3.2. Siedem dodatkowych heurystyk i driverów architektonicznych w destylacji kontekstów (slajdy 47–54)

Na zakończenie lekcji autorzy podsumowują **7 dodatkowych heurystyk (driverów architektonicznych)**, które weryfikują i korygują granice wyznaczonych kontekstów:

| # | Heurystyka / Driver architektoniczny | Zasada działania i konsekwencje dla granic modeli |
| :-: | :--- | :--- |
| **1.** | **Spójność transakcyjna** | **To, co musi zmieniać się razem (zgodnie z regułami biznesowymi w jednej transakcji), musi znaleźć się w jednym modelu/kontekście.** Na poziomie implementacji każdy kontekst to osobny moduł, a na poziomie wdrożenia potencjalnie osobne środowisko wykonawcze w systemie rozproszonym. |
| **2.** | **SLA (Dostępność i czas procesowania)** | **Kiedy integrujesz wiele modułów, aby wyliczyć wypadkowe SLA, musisz pomnożyć ich SLA przez siebie.** Im więcej synchronicznych interakcji między kontekstami w ramach jednego żądania, tym bardziej spada całkowite SLA. |
| **3.** | **Wspólne dane (Read Modele)** | Gdy w wielu procesach potrzebujemy tych samych danych do odczytu pochodzących z kilku źródeł, **wystarczą nam Read Modele**. Taki Read Model może wprowadzać własny, nowy język — a więc stawać się osobnym kontekstem. |
| **4.** | **Single Point of Failure („słoneczka”)** | **Więcej strzałek wchodzących/wychodzących z jednego modułu = większe ryzyko.** „Słoneczka” na diagramie integracji wskazują na niebezpieczne punkty awarii całego systemu (SPOF). |
| **5.** | **Zależności dwukierunkowe** | *„Wiadomix”* — cykliczne, dwukierunkowe zależności między dwoma kontekstami oznaczają błędnie wyznaczone granice lub brak wydzielonego kontekstu nadrzędnego/pośredniczącego. |
| **6.** | **Antywymagania (i gra w defensywie)** | Sprawdzamy, czego na pewno **nie chcemy** mieć lub czego **nie możemy** zrobić. Pamiętamy jednak życiową zasadę: **kiedy biznes mówi „nigdy”, to znaczy „na razie bardzo rzadko”, a kiedy mówi „zawsze”, to znaczy „na razie bardzo często”**. Dlatego w sekcji taktycznej gramy w defensywie, bo rolą projektanta jest zredukować liczbę decyzji, których zmiana jest kosztowna. |
| **7.** | **Regulacje (np. RODO)** | Wymogi prawne i regulacyjne (np. obowiązek anonimizacji danych osobowych pracownika vs brak takich wymogów dla maszyn) potrafią wymusić rozdzielenie modeli nawet tam, gdzie czysto procesowo wyglądałyby podobnie. |

---

## 4. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi z M05L08)

1. **Co oznacza przysłowie *„Mamę oszukasz, tatę oszukasz, ale życia nie oszukasz”* w kontekście odkrywania poddomen i czym różni się poddomena od Bounded Contextu?**
   - **Odpowiedź:** Poddomeny istnieją obiektywnie w rzeczywistości i je **odkrywamy**, natomiast Bounded Contexty **wymyślamy** na poziomie rozwiązania jako granice dla naszych modeli; jeśli nie odkryjemy jakiejś poddomeny podczas analizy, ona nie zniknie, lecz zemści się w kodzie jako niejawna implementacja pełna magicznych statusów, zagnieżdżonych `if`-ów do *special case'ów* i plątaniny komunikatów między modułami.
2. **Wymień 5 celów tworzenia modeli dziedzin oraz wyjaśnij, jaką regułę kciuka przyjmujemy na starcie przy przechodzeniu z poddomen do Bounded Contextów.**
   - **Odpowiedź:** Pięć celów tworzenia modeli to: (1) **płaszczyzna komunikacji** z ekspertami, (2) **baza wiedzy**, (3) **narzędzie do zadawania pytań**, (4) **narzędzie do walidacji pomysłów** oraz (5) **projekt do implementacji** serca systemu; na starcie przyjmujemy regułę kciuka, że **każda poddomena (zwłaszcza generyczna jako reużywalne *Capability* oraz procesowa planowana jako osobny *Product*) to osobny Bounded Context**, co następnie weryfikujemy podczas destylacji.
3. **Na czym polega pierwszy kierunek analizy lingwistycznej (usuwanie wieloznaczności) i jak rozwiązuje on problem „Ogłoszenia” w Scence rodzajowej #2?**
   - **Odpowiedź:** Polega na rozdzieleniu jednego wieloznacznego słowa używanego przez biznes na osobne modele w różnych kontekstach (zamiast tworzenia jednej klasy z sumą wszystkich pól, prowadzącej do „wyścigu commitów” i eksplozji kombinatorycznej statusów); w przypadku „Ogłoszenia” analiza poddomen, zdarzeń piwotujących i archetypów rozbija je na trzy czytelne modele: **Szablon produktu (szablon ogłoszenia)**, **Instancję produktu (kupiony produkt reklamowy z budżetem)** oraz **Zlecenie realizacji (druk w gazecie)**.
4. **Czym różnią się od siebie techniki generalizacji w drugim kierunku analizy lingwistycznej: *uogólnienie* (*generalization*) vs *wyabstrahowanie* (*abstraction*)?**
   - **Odpowiedź:** **Uogólnienie** polega na odrzuceniu nieistotnych szczegółów i pozostawieniu wyłącznie części wspólnej, która już istniała w oryginalnych pojęciach (np. `Zamówienie` i `Faktura` uogólnione w obiegu dokumentów do `Dokumentu` z numerem i datą utworzenia), natomiast **wyabstrahowanie** wymaga wyłonienia zupełnie nowych pojęć spoza puli pojęć konkretnych, które sprawiają, że różne byty stają się nierozróżnialne w danym kontekście (np. wyabstrahowanie z pracowników, koparek i sal pojęć `Dostępności` oraz `Zdolności / Capabilities`).
5. **Jak przebiega proceduralna destylacja kontekstu `Availability` i dlaczego w takim wydestylowanym modelu zdarzenia będące parafrazą komend są zjawiskiem normalnym?**
   - **Odpowiedź:** Z komend i zdarzeń wpływających na pytanie o dostępność wyabstrahowujemy kierownika/projekt do **`OwnerId` (`PartyId`)**, maszynę/pracownika do **`ResourceId`**, przedział czasu zamykamy w **`Value Object` (`TimeSlot`)**, pojęcie „przypisania do etapu” zastępujemy **blokadą zasobu**, a informację o konkretnej zdolności (`SQL`, `łyżka`) **całkowicie odrzucamy** (aby uniknąć przeciekania kontekstów — *Context Leaking*); ponieważ tak wydestylowany kontekst jest bardzo prosty i precyzyjnie wycięty, zdarzenia będące parafrazą komend są w nim całkowicie naturalne (w przeciwieństwie do sesji Event Stormingu procesowego).
6. **Jak Kuba i Sławek rozwiązują w `SmartSchedule` dylemat *„Czy mogę koparkę wysłać na wakacje, a człowieka na wymianę oleju?”* tak, aby dodanie nowego typu zasobu (np. materiałów) nie wymuszało zmian w `Allocation` i `Availability`?**
   - **Odpowiedź:** Wydzielają wspólny kontekst inwentarza cech (**`Capabilities`**), dzięki któremu `Allocation` i `Availability` nie muszą w ogóle rozróżniać typów zasobów, natomiast dla specyficznych procesów wpływających na dostępność (urlopy, L4, szkolenia i wymogi RODO dla ludzi vs przeglądy techniczne dla maszyn) zostawiają osobne modele **`Employee`** i **`Device`**, przykrywając je na start wspólną fasadą **`Resource`**.
7. **Jakich 7 dodatkowych heurystyk (driverów architektonicznych) używamy do weryfikacji granic kontekstów i jak należy interpretować słowa „nigdy” oraz „zawsze” z ust biznesu?**
   - **Odpowiedź:** Są to: (1) **Spójność transakcyjna** (co zmienia się razem atomowo, musi być w jednym modelu), (2) **SLA** (przy integracji wielu modułów ich SLA mnożą się przez siebie), (3) **Wspólne dane** (obsługiwane przez Read Modele mogące tworzyć nowy kontekst), (4) **Single Point of Failure** („słoneczka” z dużą liczbą strzałek), (5) **Zależności dwukierunkowe**, (6) **Antywymagania** oraz (7) **Regulacje (np. RODO)**; w antywymaganiach zawsze gramy w defensywie, pamiętając, że biznesowe **„nigdy” oznacza „na razie bardzo rzadko”**, a **„zawsze” oznacza „na razie bardzo często”**.
