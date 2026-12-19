# Moduł 07, Lekcja 05: Jak rozpoznawać - Integracja

> **Powiązane materiały:**
> - Mapa całego szkolenia: [`../DD_DomainDrivers_mapa.png`](../DD_DomainDrivers_mapa.png)
> - Prezentacja M07L05: [`DD_M07L05_prezentacja.pdf`](./DD_M07L05_prezentacja.pdf)
> - Transkrypcja PDF M07L05: [`DD_M07L05_transkrypcja.pdf`](./DD_M07L05_transkrypcja.pdf)
> - Transkrypcja zbiorcza M07L05: [`DD_M07_transkrypcje.md`](./DD_M07_transkrypcje.md#L189-L224)
> - Nagranie audio M07L05: [`DD_M07L05.mp3`](./DD_M07L05.mp3)
> - Powiązana lekcja o poziomach integracji: [`../Moduł 06 - Mapa Autonomicznych Modeli/NOTATKA_M06L04_Logiczne_poziomy_integracji.md`](../Moduł%2006%20-%20Mapa%20Autonomicznych%20Modeli/NOTATKA_M06L04_Logiczne_poziomy_integracji.md)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji

Lekcja **M07L05** omawia trzecią klasę problemów modelarskich: **Integrację**. Choć jej rozpoznanie jest stosunkowo proste (widać ją jak na dłoni na *Swimlane'ach* Event Stormingu procesowego oraz na Mapie Modeli), to prawdziwe wyzwania leżą w projektowaniu granic komunikacji i radzeniu sobie z zawodnością świata rozproszonego.

Autorzy porządkują cztery kluczowe obszary myślenia o integracji:
1. **Cztery filary koordynacji i komunikacji:** **Orkiestracja** (*Product* $\rightarrow$ *Capabilities* w strategii *Open-Host Service*), **Choreografia** (i ryzyko rozproszonego monolitu), **Published Language** (prawdziwa autonomia na poziomie procesu biznesowego) oraz **Process Manager / Saga** (przywracanie odwrócenia kontroli).
2. **Wpływ driverów technicznych na kolejność operacji:** jak zawodność zdalnych wywołań zmienia kolejność kroków w komunikacji synchronicznej oraz jak brak odpowiedzi w komunikacji asynchronicznej zmusza do powrotu na Event Storming.
3. **Właściwe adresowanie komunikatów:** koszt pozornie krótszej ścieżki (1 skok vs 2 skoki) na przykładzie zdarzenia `payment confirmed` kierowanego do `Sales` albo bezpośrednio do `Delivery`.
4. **Praktyka na mapie `SmartSchedule` (Demo `Risk`):** dlaczego wiele strzałek wchodzących/wychodzących do modułu integracyjnego jest normą, jak działa **asymetria awarii** oraz jakie **dwie czerwone lampki** ostrzegają przed patologią architektoniczną.

---

## 2. Jak rozpoznać Integrację?

- **Na Event Stormingu procesowym:** problemy integracyjne widać natychmiast na granicach pasów (**Swimlane'ów**), jeśli zastosowano tę notację.
- **Na Mapie Modeli (Context Map):** widać nie tylko same punkty styku, ale również **strategię integracji** między kontekstami.
- **Częste połączenie z Transformacją:** integracja bardzo często łączy się z klasą problemów **Transformacja**, ponieważ po pobraniu danych z innych modułów musimy je jeszcze przetworzyć/obrobić pod własny model.
- **Spójność terminologiczna z `M06L04` (*Product* vs *Capabilities*):**
  - **Moduły typu *capability*** (dolna warstwa zdolności) występują zawsze w relacji **Open-Host Service (OHS)** — enkapsulują swój wewnętrzny model dziedzinowy i wymuszają na klientach model z poziomu API.
  - **Moduły procesowe / produktowe** (górny poziom ***Product*** znany z `M06L04`) pełnią w tym układzie rolę **orkiestratorów (koordynatorów procesu)**, wywołujących warstwę *Capabilities*.

---

## 3. Cztery kluczowe pojęcia integracyjne

Poniższe zestawienie porządkuje 4 fundamenty integracji omawiane w lekcji (utrwalone i podsumowane podczas dyskusji po quizie):

| Pojęcie | Rola i mechanika działania | Główne zalety i ryzyka |
| :--- | :--- | :--- |
| **1. Orkiestracja** | Centralna, sekwencyjna lub warunkowa kontrola kroków procesu. Moduły procesowe/produktowe (*Product*) działają jako koordynatory i wywołują moduły typu *capability* w strategii **Open-Host Service**. | Czytelny przebieg procesu i pełna kontrola kolejności; w systemie rozproszonym przy wysokich wymaganiach SLA może jednak tworzyć zależności czasowe i punkt koordynacji. |
| **2. Choreografia** | Reagowanie na zdarzenia bez centralnego koordynatora (często wybierane w systemach rozproszonych pod wpływem driverów SLA). | Luźniejsze powiązanie czasowe, ale **bardzo łatwo zbudować rozproszony monolit** — w sensie **przeciekania modeli** między kontekstami, jeśli moduły rzucają swoje wewnętrzne zdarzenia dziedzinowe. |
| **3. Published Language (Język Publiczny)** | Neutralny język komunikacji **na poziomie procesu biznesowego** — nie należy do żadnego z kontekstów. Każdy kontekst uczestniczący w procesie potrafi emitować i konsumować sygnały z tego modelu. | Daje **prawdziwą autonomię**: żaden model nie zna szczegółów innego, a dodanie nowego modułu do procesu nie wymaga zmian w istniejących. *Uwaga praktyczna:* wyłonienie go dla dużego systemu jest czasochłonne, a niedojrzałe obszary biznesowe nie są jeszcze gotowe na stabilny model komunikacji. |
| **4. Process Manager / Saga** | Komponent zbierający zdarzenia i utrzymujący stan procesu, który **przywraca odwrócenie kontroli** (koordynację/orkiestrację), gdy zmiany biznesowe sprawią, że sama choreografia przestaje wystarczać. | Pozwala bez paniki przejść ze świata czysto zdarzeniowego do koordynacji, gdy wymagania biznesowe zaczną się komplikować. |

### Przykład `Published Language` z wykładu
- Zamiast emitować wewnętrzne szczegóły sprzedaży czy reklamacji, moduły procesowe emitują zdarzenie w języku publicznym: ***„właściciel (nieważne, czy osoba fizyczna, czy prawna) wszedł w posiadanie zasobu”*** — niezależnie od tego, czy stało się to drogą zakupu, czy obsługi reklamacji, oraz bez wnikania w formę dostarczenia (gdyby forma dostarczenia podlegała logice, wystarczy dodać osobny **model dyspozytora**).
- Co jeśli kontekst mimo wszystko potrzebuje szczegółów z innego kontekstu? Może dopytać *point-to-point* w strategii **Customer-Supplier**, ale **najpierw warto zakwestionować poprawność wyznaczonych granic** między kontekstami.

```mermaid
flowchart TB
    subgraph Orchestration["Orkiestracja (Product -> Capabilities)"]
        PROD["Moduł Procesowy / Produktowy<br/>(Orkiestrator)"]
        CAP1["Capability A<br/>(Open-Host Service)"]
        CAP2["Capability B<br/>(Open-Host Service)"]
        PROD -- "API OHS" --> CAP1
        PROD -- "API OHS" --> CAP2
    end

    subgraph Choreography["Choreografia + Published Language + Saga"]
        CTX1["Kontekst Zakupu / Reklamacji"]
        PL(("Published Language<br/>np. 'Właściciel wszedł w posiadanie zasobu'"))
        CTX2["Kontekst Dostawy / Nowy Moduł"]
        PM["Process Manager / Saga<br/>(przywraca odwrócenie kontroli,<br/>gdy choreografia przestaje wystarczać)"]
        CTX1 -- "emituje" --> PL
        PL -- "konsumuje" --> CTX2
        PL -. "zbiera zdarzenia i trzyma stan" .-> PM
    end
```

---

## 4. Zawodność zdalnych wywołań: synchronicznie vs asynchronicznie

Rozważmy zakończenie procesu sprzedażowego, w którym muszą zajść 3 zdarzenia:
1. **zlecono pobranie opłaty** (`płatność`),
2. **zablokowano dobra** (`dostępność`),
3. **wynagrodzono sprzedawcę** (`nagrody`).

Z czysto **biznesowego punktu widzenia** kolejność nie ma znaczenia. Wszystko zmienia się po dodaniu **drivera technicznego**: każde z tych wywołań to komunikacja ze zdalnym systemem, która może zakończyć się porażką.

### Scenariusz A: Komunikacja synchroniczna
- **Zasada kolejności (mix własnych i zewnętrznych usług):** w pierwszej kolejności wywołujemy usługi, które **łatwo jest wycofać** (np. własne moduły: blokada dóbr, wynagrodzenie sprzedawcy), a zewnętrznego dostawcę (np. operatora płatności) wywołujemy na końcu. Odwrotna kolejność (zewnętrzna płatność na początku) jest kłopotliwa przy awarii kolejnych kroków.
- **Gdy wszystkie 3 moduły pochodzą od zewnętrznych dostawców:** o kolejności wywołań decyduje **oszacowane prawdopodobieństwo awarii** poszczególnych dostawców.

### Scenariusz B: Komunikacja asynchroniczna
- Moduł nie dostaje od razu finalnego wyniku — musi czekać na potwierdzenie wykonania każdej operacji.
- Przykładowo moduł płatności może zwrócić **3 możliwe odpowiedzi**:
  1. **zaakceptowano zlecenie** (a dopiero później przychodzi właściwe **potwierdzenie realizacji zlecenia**),
  2. **odrzucono zlecenie**,
  3. **nic** (brak odpowiedzi / timeout).
- **Kluczowy wniosek:** w tym momencie **problem techniczny wraca jako problem biznesowy** — nie da się go „zamieść pod dywan” w warstwie technicznej; musimy wrócić na **Event Storming** i jawnie zamodelować biznesowy scenariusz porażki.

---

## 5. Właściwe adresowanie komunikatów (`payment confirmed` $\rightarrow$ `Sales` vs `Delivery`)

Załóżmy, że dostępność i nagrody zostały już załatwione synchronicznie, a ostatnim krokiem procesu jest dostawa. Moduł procesu sprzedaży zleca pobranie opłaty, a moduł płatności po sukcesie generuje zdarzenie **`payment confirmed`**. **Dokąd powinno ono trafić?**

| Wariant adresowania | Liczba skoków | Konsekwencje architektoniczne |
| :--- | :---: | :--- |
| **Bezpośrednio do modułu `Delivery`** | 1 skok (*„commit, deploy, fajrant”*) | Uzależnia moduł dostawy od modułu płatności. Gdy pojawią się dostawy niezwiązane z zakupem (**gratis**, **wymiana towaru**), pojawiają się patologie w stylu ***„płatność za `-1` (gratis), płatność za `-2` (wymiana)”*** albo zmuszanie zespołu `Delivery` do dopisywania nowych listenerów dla każdej nowej integracji. |
| **Do modułu procesu sprzedaży (`Sales`), który wysyła sygnał do `Delivery`** | 2 skoki (`Sales` wysyła komendę lub zdarzenie z *Published Language*) | Większa liczba skoków, ale **oddzielenie dostawy od przyczyny wysyłki** — `Delivery` nie musi wiedzieć o płatnościach ani zmieniać się przy każdym nowym procesie biznesowym. |

### Pytania kontrolne przy modelowaniu integracji
Autorzy podkreślają, że nie zawsze chodzi o gotową odpowiedź na tym etapie, lecz o wyrobienie nawyku zadawania przy każdej integracji trzech pytań:
1. **Który zespół stanie się wąskim gardłem** (np. zespół `Delivery` zasypany prośbami o nowe listenery)?
2. **Który model będzie wrażliwy na zmiany w innych modelach?**
3. **Który moduł stanie się *Single Point of Failure*?**

---

## 6. Część warsztatowa (Demo `SmartSchedule`): Moduł `Risk` i czerwone lampki

W scence z pytaniem Brajana (*„Czemu tak dużo strzałek wchodzi i wychodzi do `Risk`?”*) autorzy pokazują anatomię prawdziwego modułu integracyjnego na mapie `SmartSchedule`:

### Dlaczego `Risk` ma tyle strzałek?
- `Risk` jest czystym **problemem integracyjnym** — jego celem jest **zderzanie różnych światów i perspektyw**: zestawia plan (`Planning`) z faktycznymi alokacjami (`Allocation`), sprawdza w dostępności (`Availability`) wolne zasoby, symuluje ewentualne zamiany i podpowiada działania naprawcze.
- **Nie da się oszukać rzeczywistości adapterami:** można próbować maskować zależności warstwami adapterów, ale nie zmieni to faktu, że `Risk` po prostu potrzebuje danych z wielu miejsc. *„Ta klasa problemu tak ma.”*

### Asymetria awarii (zdrowy znak)
- Jeśli padnie któryś z zależnych modułów (`Planning`, `Allocation`, `Availability`), to `Risk` siłą rzeczy nie będzie działać — *„życia nie oszukasz”*.
- **W drugą stronę to jednak NIE działa:** gdy `Risk` przestaje działać, wszystkie generyki (`Availability` itd.), `Allocation`, `Planning` oraz `Resources` działają sobie dalej bez żadnego zakłócenia.

### Dwie czerwone lampki na mapie modeli
1. **Wszystkie problemy na mapie są integracyjne:** oznacza to siatkę zależności „wszystko ze wszystkim” i brak wyizolowanych, stabilnych źródeł prawdy / *capabilities*.
2. **Integrator integruje się z innymi integratorami:** częsta patologia w wieloletnich systemach, gdzie nadbudowywane kolejne warstwy zaczynają udawać *capabilities* dla warstw położonych wyżej, mimo że w rzeczywistości nadal są tylko integratorami. W `SmartSchedule` na tym etapie `Risk` jest **jedynym integratorem**.

---

## 7. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi)

1. **Po czym najszybciej rozpoznać problem integracyjny na artefaktach projektowych oraz jaka jest relacja między modułami typu *capability* a modułami procesowymi/produktowymi?**
   - **Odpowiedź:** Problem integracyjny widać jak na dłoni na granicach **Swimlane'ów** w Event Stormingu procesowym oraz na **Mapie Modeli** (która dodatkowo wskazuje strategię integracji); często łączy się on z klasą Transformacji. Moduły typu ***capability*** działają zawsze w relacji **Open-Host Service (OHS)** (enkapsulują swój model dziedzinowy i wymuszają model z poziomu API), natomiast moduły procesowe/produktowe (poziom *Product*) pełnią wobec nich rolę **orkiestratorów (koordynatorów procesu)**.

2. **Dlaczego przejście z orkiestracji na choreografię (np. pod wpływem driverów SLA) niesie ryzyko powstania „rozproszonego monolitu” i w jaki sposób `Published Language` rozwiązuje ten problem?**
   - **Odpowiedź:** W czystej choreografii łatwo zbudować **rozproszony monolit w sensie przeciekania modeli między kontekstami**, gdy moduły publikują swoje wewnętrzne zdarzenia dziedzinowe. Rozwiązaniem jest wyłonienie **Published Language** — neutralnego języka na poziomie procesu biznesowego (niebędącego modelem żadnego z kontekstów, np. *„właściciel wszedł w posiadanie zasobu”* niezależnie od tego, czy przez zakup czy reklamację). Dzięki temu żaden model nie zna szczegółów innego, a dodanie nowego modułu do procesu nie wymaga zmian w już istniejących, co daje **prawdziwą autonomię**.

3. **Co zrobić, gdy po wdrożeniu choreografii opartej na zdarzeniach pojawią się nowe wymagania biznesowe wymuszające jednak koordynację kroków procesu?**
   - **Odpowiedź:** Nie jest to powód do porzucenia zdarzeniowej architektury — wprowadzamy element konstrukcyjny **Process Manager (zwany też Sagą)**, który zbiera zdarzenia, utrzymuje stan procesu i **przywraca odwrócenie kontroli** (koordynację/orkiestrację) tam, gdzie sama choreografia przestaje wystarczać.

4. **Jak driver techniczny (zawodność zdalnych wywołań) wpływa na kolejność operacji w komunikacji synchronicznej (np. pobranie płatności, blokada dóbr, wynagrodzenie sprzedawcy)?**
   - **Odpowiedź:** Mimo że z biznesowego punktu widzenia kolejność tych operacji nie ma znaczenia, przy synchronicznych wywołaniach zdalnych należy **w pierwszej kolejności wywoływać usługi łatwe do wycofania** (własne moduły, np. blokadę dóbr i nagrody), a **zewnętrznego dostawcę** (np. płatności) na końcu. Jeśli wszystkie trzy usługi pochodzą od zewnętrznych dostawców, o kolejności decyduje **prawdopodobieństwo awarii** poszczególnych usług.

5. **Jakie trzy rodzaje odpowiedzi może zwrócić usługa w komunikacji asynchronicznej (np. moduł płatności) i jaka jest z tego główna konsekwencja modelarska?**
   - **Odpowiedź:** Usługa może odpowiedzieć na 3 sposoby: 1) **zaakceptowano zlecenie** (po czym dopiero później przychodzi właściwe potwierdzenie realizacji), 2) **odrzucono zlecenie**, albo 3) **nic** (brak odpowiedzi / timeout). Konsekwencją jest to, że **problem techniczny wraca jako problem biznesowy** — musimy wrócić na **Event Storming** i jawnie zamodelować biznesowy scenariusz porażki.

6. **Jakie są konsekwencje wysłania zdarzenia `payment confirmed` bezpośrednio do modułu `Delivery` (1 skok) zamiast do modułu procesu sprzedaży `Sales` (2 skoki)?**
   - **Odpowiedź:** Wysłanie zdarzenia wprost do `Delivery` redukuje liczbę skoków, ale **uzależnia dostawę od płatności**. Gdy pojawiają się dostawy bez zakupu (np. gratis, wymiana towaru), prowadzi to albo do patologicznych obejść (*„płatność za `-1` to gratis, za `-2` to wymiana”*), albo do zmuszania zespołu `Delivery` do pisania nowych listenerów przy każdej nowej integracji — przez co zespół dostawy staje się **wąskim gardłem**, a model staje się wrażliwy na zmiany w innych modelach.

7. **Dlaczego duża liczba strzałek przy module `Risk` w `SmartSchedule` jest zdrowym zjawiskiem, jak działa tam asymetria awarii i jakie dwie czerwone lampki powinny nas zaniepokoić na mapie modeli?**
   - **Odpowiedź:** `Risk` jest modułem integracyjnym, więc naturalnie zderza dane z wielu źródeł (`Planning`, `Allocation`, `Availability`) — adaptery tego nie zmienią. Zdrowa **asymetria awarii** polega na tym, że awaria zależnych modułów zatrzymuje `Risk`, ale awaria samego `Risk` **nie blokuje** działania `Planning`, `Allocation`, `Resources` ani generyków. Dwie **czerwone lampki** to sytuacja, gdy **wszystkie problemy** na mapie stają się integracyjne („wszystko ze wszystkim”) oraz gdy **integrator integruje się z innymi integratorami** (nadbudowywane warstwy udające *capabilities*).
