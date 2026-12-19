# Moduł 06, Lekcja 03: Strategie dostosowywania się — poradnik modelarza

> **Powiązane materiały:**
> - Mapa całego szkolenia: [`../DD_DomainDrivers_mapa.png`](../DD_DomainDrivers_mapa.png)
> - Prezentacja: [`DD_M06L03_prezentacja.pdf`](./DD_M06L03_prezentacja.pdf)
> - Transkrypcja PDF: [`DD_M06L03_transkrypcja.pdf`](./DD_M06L03_transkrypcja.pdf)
> - Transkrypcja zbiorcza: [`DD_M06_transkrypcje.md`](./DD_M06_transkrypcje.md#L94-L135)
> - Nagranie audio: [`DD_M06L03.mp3`](./DD_M06L03.mp3)
> - Kod `SmartSchedule` (Python): [`../python/smartschedule/allocation/allocations.py`](../python/smartschedule/allocation/allocations.py), [`../python/smartschedule/allocation/demands.py`](../python/smartschedule/allocation/demands.py), [`../python/smartschedule/optimization/weight_dimension.py`](../python/smartschedule/optimization/weight_dimension.py), [`../python/smartschedule/shared/capability/capability.py`](../python/smartschedule/shared/capability/capability.py)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji

W poprzedniej lekcji (`M06L02`) wyłoniliśmy trzy fundamentalne kategorie współpracy między zespołami i ich modelami: **`Upstream–Downstream`** (zależność jednostronna), **`Mutually Dependent`** (zależność obustronna) oraz **`Free`** (pełna niezależność). W tej lekcji autorzy wypełniają ten szkielet kompletnym katalogiem **8 wzorców Context Mappingu** (*Conformist*, *Anti-Corruption Layer*, *Customer–Supplier*, *Open-Host Service*, *Shared Kernel*, *Partnership*, *Published Language*, *Separate Ways*).

> [!IMPORTANT]
> **Kluczowe rozróżnienie architektoniczne:**
> Wzorce z Mapy Kontekstów dotykają dwóch różnych płaszczyzn, które w literaturze DDD są często myląco wymieniane jednym tchem:
> 1. **Wzorce czysto organizacyjne** (jak zespoły współpracują, planują i kto do kogo się dostosowuje): **`Conformist`**, **`Customer–Supplier`**, **`Partnership`**, **`Separate Ways`**.
> 2. **Techniki tworzenia API i zapobiegania propagacji modelu** (jak chronimy granice w kodzie i minimalizujemy dysfunkcje organizacyjne): **`Anti-Corruption Layer (ACL)`**, **`Shared Kernel`**, **`Open-Host Service (OHS)`** oraz wspierający niezależność **`Published Language (PL)`**.

---

## 2. Punkt wyjścia eksperymentu myślowego: nietrywialna logika w `Allocations` i `Demands` (slajdy 2–6)

Aby przeanalizować wszystkie strategie dostosowywania się na żywym organizmie, autorzy przyjmują na start założenie dydaktyczne:
- Załóżmy, że złożona logika dodawania i usuwania zasobu z projektu oraz obliczania braków (`missingDemands`) jest zamknięta w niemutowalnych obiektach wartości **`Allocations`** ([`allocations.py`](../python/smartschedule/allocation/allocations.py)) i **`Demands`** ([`demands.py`](../python/smartschedule/allocation/demands.py)) wewnątrz modułu `Allocation`.
- **Dlaczego ta logika nie jest trywialna? (slajd 3):**
  - Jeśli przypisaliśmy pracownika do projektu na **3 tygodnie (21 dni)**, a zwalniamy go z **12 dni** (np. w środku tego okresu), to w projekcie pozostaje **9 dni** przypisania (rozbite na dwa mniejsze przedziały czasowe po bokach wyciętego okienka).
  - W kodzie odpowiada za to metoda `Allocations.removeFromSlot(allocatedResource, slot)` (w Pythonie [`Allocations.remove`](../python/smartschedule/allocation/allocations.py#L22-L38) korzystająca z [`TimeSlot.leftover_after_removing_common_with`](../python/smartschedule/shared/time_slot/time_slot.py#L46-L55)):

```java
// Slajd 3: nietrywialna logika wycinania przedziału czasowego w Allocations
record Allocations(Set<AllocatedCapability> all) {
    Allocations removeFromSlot(AllocatedCapability allocatedResource, TimeSlot slot) {
        TimeSlot timeSlotToRemove = allocatedResource.timeSlot();
        List<TimeSlot> leftOvers = timeSlotToRemove.leftoverAfterRemovingCommonWith(slot);
        Set<AllocatedCapability> toAllocate = leftOvers.stream()
            .filter(leftOver -> leftOver.within(timeSlotToRemove))
            .map(leftOver -> new AllocatedCapability(allocatedResource, leftOver))
            .collect(Collectors.toSet());
        Set<AllocatedCapability> newSlots = new HashSet<>(this.all);
        newSlots.remove(allocatedResource);
        newSlots.addAll(toAllocate);
        return new Allocations(newSlots);
    }
}
```

- **Punkt startowy (slajd 2 i 7):** Nie skopiowaliśmy klas `Allocations` i `Demands` do dwóch modułów, lecz **upubliczniliśmy je z modułu `Allocation`**, a moduł `Simulation` bezpośrednio z nich korzysta, aby wykonać swój krok optymalizacyjny (`initialDemands.missingDemands(allocations)`).
  - **Skutek:** Propagujemy strukturę poza `Allocation`, ale pojedyncze źródło prawdy (*kogo w projekcie brakuje?*) formalnie pozostaje w klasach z `Allocation`.

---

## 3. Kategoria 1: `Upstream–Downstream` (Zależność jednostronna)

### 3.1. Konformista (*Conformist* — slajdy 7–13)

- **Na czym polega?**
  - *„Biorę to, co dają, biorę to, co robią inni — czasem jestem metalowcem, czasem hip-hopowcem”*.
  - Nasz model (*Downstream*, tutaj `Simulation`) **silnie polega na modelu zewnętrznym** (*Upstream*, tutaj `Allocation`) i **nie posiada żadnej strefy zgniotu**.
  - **Każda zmiana zewnętrznego modelu wpływa bezpośrednio na nasz model** — zawsze musimy się dostosować.
- **Kiedy bycie Konformistą ma sens? (2 uzasadnione przypadki — slajd 10):**
  1. **Narzucone normy lub regulacje prawne:** Gdy nasz model jest objęty zewnętrznymi przepisami lub standardami (np. regulacje prawne dotyczące obiegu dokumentu w szpitalu). Regulacje się zmieniają i musimy się do nich dostosować z mocy prawa — jesteśmy Konformistą z założenia.
  2. **Bardzo stabilny, dojrzały model i odpowiedzialny zespół *Upstream*:** Gdy model, do którego się dostosowujemy, jest tak świetny jakościowo i stabilny, a wytwarzający go zespół tak odpowiedzialny, że ryzyko dostosowania się raz na jakiś czas jest minimalne.

```mermaid
flowchart LR
    subgraph UP["Allocation (Upstream)"]
        PA["ProjectAllocation<br/>(udostępnia publicznie:<br/><b>Allocations</b>, <b>Demands</b>)"]
    end
    subgraph MID["Simulation (Downstream #1: Conformist)"]
        SF["SimulationFacade<br/><i>przyjmuje i zwraca dalej</i><br/><b>Allocations</b> i <b>Demands</b>"]
    end
    subgraph DOWN2["Planning (Downstream #2: Conformist)"]
        PL["Planning<br/><i>czyni ukryte założenia co do logiki</i><br/>usuwania zasobów w <b>Allocations</b>!"]
    end

    UP -- "1. Zmiana logiki usuwania<br/>w Allocations" --> MID
    MID -- "2. Simulation nie cierpi,<br/>ale przepuszcza klasy dalej" --> DOWN2
    DOWN2 -. "💥 3. Lawinowa awaria!<br/>Założenia Planningu przestają działać" .-> DOWN2
```

- **Niebezpieczeństwo szerszej „strefy rażenia” (efekt domina `Allocation -> Simulation -> Planning` — slajdy 11–13):**
  - Nawet jeśli zmiana struktury lub logiki odpowiedzi na pytanie *„kogo brakuje w projekcie?”* w `Allocation` nie boli samego zespołu `Simulation` (bo świetnie sobie z tym radzi), to **strefa rażenia jest większa niż tylko te dwa modele!**
  - **Przykład z `Planning`:**
    1. Załóżmy, że model `Planning` odpytuje `Simulation` o ewentualny transfer (w relacji Konformisty) i w odpowiedzi dostaje przeliczone przez `Simulation` obiekty `Allocations` i `Demands` (aby sprawdzić, czy inny planowany projekt może się udać).
    2. Skoro `Planning` dostał bezpośredni dostęp do klas `Allocations` i `Demands`, jego twórcy zaczynają czynić gdzieś z boku **własne założenia co do skomplikowanej logiki usuwania zasobów z projektu**.
    3. Gdy `Allocation` zmienia tę logikę u siebie, **założenia w `Planning` przestają być prawdziwe, a kod w `Planning` przestaje działać — mimo że zmiana zaszła kilka modeli dalej, a pośredniczący model `Simulation` nie ucierpiał wcale!**
  - **Wniosek:** Taką lawinową propagację zależności można wyłapać przed katastrofą **wyłącznie na Mapie Modeli**.

---

### 3.2. Anti-Corruption Layer (*ACL* — slajdy 14–21)

- **Na czym polega?**
  - Gdy widzimy ryzyko bycia Konformistą (model zewnętrzny jest zmienny i mu nie ufamy), budujemy na granicy naszego kontekstu tzw. **strefę zgniotu**.
  - **Metafora Sławka:** *„Taki kark na bramce, który mówi: »W tych butach to nie wejdziesz, ale tu jest przebieralnia, więc zapraszam, możesz się przebrać«”*.
  - W jednym, cienkim miejscu (`AllocationACL` po stronie modułu `Simulation` — slajd 16) tłumaczymy model zewnętrzny (`Allocations` i `Demands`) na nasz czysty model wewnętrzny (`SimulatedProject` zawierający już tylko `MissingDemands`):

```java
// Slajd 16: Anti-Corruption Layer po stronie modułu Simulation
class AllocationACL {
    // Jedyne miejsce w Simulation, które wie o istnieniu zewnętrznych klas Allocations i Demands
    Result simulate(Allocations allocations, Demands demands) {
        // Translacja modelu zewnętrznego (Allocations, Demands) na wewnętrzny (MissingDemands)
        return simulationFacade.simulate(
            new SimulatedProject(demands.missingDemands(allocations))
        );
    }
}

// Wewnętrzny model modułu Simulation — wolny od struktur z Allocation
class SimulatedProject {
    private BigDecimal earnings;
    private MissingDemands demands;
}
```

- **Zadanie / Pułapka architektoniczna ze slajdów 18–21: Czy ACL zawsze chroni przed zdublowaniem źródła prawdy?**
  - W literaturze zawsze podkreśla się, że ACL chroni przed **napływem obcych struktur danych** do wnętrza naszego modelu (bo `SimulatedProject` faktycznie nie widzi już `Allocations` i `Demands`).
  - **Pytanie kontrolne:** *Czy warstwa ACL zabezpiecza również przed **propagacją logiki (duplikacją źródła prawdy)** na temat pytania: „kogo w projekcie brakuje?” (`demands.missingDemands(allocations)` wywoływane wewnątrz `AllocationACL`)?*
  - **Odpowiedź: To zależy od sposobu współdzielenia klas i stylu wdrożenia!**

| Scenariusz uruchomienia `AllocationACL` | Czy dochodzi do duplikacji źródła prawdy? | Wyjaśnienie mechanizmu (slajdy 19–21) |
| :--- | :--- | :--- |
| **1. Współdzielenie tych samych wersji klas w jednym procesie / bibliotece** | **Niskie ryzyko (NIE)** | Jeśli oba moduły w tym samym procesie opierają się na dokładnie tej samej wersji klas `Allocations` i `Demands`, zmiana logiki `missingDemands` w `Allocation` jest od razu widoczna w `AllocationACL`. |
| **2. Komunikacja po sieci („po kablu”) w środowisku rozproszonym** | **Ryzyko graniczące z pewnością (TAK!)** | Gdy dane przesyłamy po sieci (np. JSON/REST przy zachowaniu kompatybilności wstecznej struktury), to po stronie `Simulation` **wynik „z kabla” musimy zdeserializować i zainstancjonować do innych, wewnątrzmodułowych klas `Allocations` i `Demands`**. W efekcie do `AllocationACL` przeniknęła nie tylko wiedza o strukturze, ale też **lokalna kopia logiki `missingDemands()`**, która niemal na pewno zacznie się rozjeżdżać wersjami z oryginałem w `Allocation`! |

> [!WARNING]
> **Wniosek z analizy ACL (slajd 21):**
> **Anti-Corruption Layer** jest świetną strefą zgniotu zatrzymującą **propagację struktur** na granicy kontekstu, ale w środowisku rozproszonym — jeśli w warstwie ACL wykonujemy obliczenia na lokalnych kopiach klas odtworzonych z sieci — **nie chroni przed duplikacją i rozjazdem źródła prawdy**!

---

### 3.3. Customer–Supplier (Klient–Dostawca — slajdy 26–30)

- **Na czym polega?**
  - Aby uniknąć liczenia `missingDemands` po swojej stronie (i ryzyka rozjazdu w ACL), zespół `Simulation` (*Downstream*) udaje się z prośbą do zespołu `Allocation` (*Upstream*):
    > *„Drodzy koledzy i drogie koleżanki, fajnie by było, gdyby wasze API zwracało tylko brakujące umiejętności w projekcie (`missingDemands`), zamiast całych struktur `Allocations` i `Demands`. Wtedy nie musielibyśmy tego liczyć po naszej stronie.”*
  - *(Protip komunikacyjny Sławka: nigdy nie zaczynaj takich maili od rytualnego „I hope this email finds you well” — nikt nie lubi maili w pracy, to zło konieczne).*
  - Jest to relacja **`Upstream–Downstream`**, w której zespół **`Downstream` (*Customer* / Klient) próbuje wpływać na zespół `Upstream` (*Supplier* / Dostawca)**, a zgłoszone wymagania powinny zostać wzięte pod uwagę przy planowaniu prac *Upstreamu*.
- **Wzorzec organizacyjny, a nie techniczny:**
  - *Customer–Supplier* opisuje to, **jak zespoły ze sobą współpracują i negocjują priorytety**, choć w literaturze bywa myląco stawiany w jednym rzędzie obok technicznego *Anti-Corruption Layer* (tylko dlatego, że oba należą do grupy *Upstream–Downstream*).
- **Paradoksalna dysfunkcja *Upstreamu* z czterema klientami (*„W teorii Upstream, w praktyce globalnie Downstream”* — slajdy 29–30):**
  - Wyobraźmy sobie zespół, który na diagramie technicznym jest **czystym *Upstreamem*** (od nikogo nie zależy), ale wchodzi w relację **Customer–Supplier z 4 różnymi zespołami *Downstream***, dostarczając im usługi na zamówienie:
    - **Motto i dramat zespołu:** nieustanna żonglerka priorytetami, ustalanie, które prośby innych zespołów są ważniejsze, a które wzajemnie się wykluczają.
    - **Główne narzędzie pracy:** zamiast kodu — **board w JIRA** (oraz wyznaczona rotacyjna funkcja „sprzątającego nieporządek w JIRA”).
    - **Diagnoza:** Choć w kodzie taki zespół od nikogo nie zależy (teoretyczny *Upstream*), to organizacyjnie i globalnie **staje się zakładnikiem (*Downstreamem*) swoich czterech klientów**! I tę patologię znów widać wyłącznie na Mapie Modeli.

---

### 3.4. Open-Host Service (*OHS* — slajdy 31–37)

- **Odwrócenie ról na właściwe tory (`Simulation` jako *Upstream*):**
  - Ponieważ `Simulation` implementuje kluczowe funkcje biznesowe (*Core* / *Generic Core*), to słusznie powinien być **`Upstreamem`**, a nie *Downstreamem* wobec innych kontekstów.
  - Szybko jednak wpada w opisaną wyżej pułapkę wielu klientów (slajdy 32–34):
    - Kontekst **`Planning`** prosi `Simulation` o optymalne rozłożenie zasobów i projektów, gdzie sama obecność zasobu w magazynie wystarczy (bez uwzględniania dostępności w czasie `TimeSlot`).
    - Kontekst **`Allocation`** prosi o optymalizację uwzględniającą konkretne przedziały czasowe (`TimeSlot`).
    - Jeszcze inny kontekst (`Risk` itp.) żąda kolejnego specyficznego wariantu.
- **Rozwiązanie: Open-Host Service (OHS — slajdy 31, 35–37):**
  - Zespół `Simulation` mówi: *„Hola, hola! Tych próśb jest za dużo — przestajemy obsługiwać pojedyncze zamówienia i wystawiamy Wam jedno **generyczne, publiczne API dla wielu zastosowań (Open-Host Service)**”*.
  - **Przykłady OHS w `SmartSchedule`:**
    1. **Silnik optymalizacji (`Simulation` / `Optimization` — slajdy 31 i 36):** zamiast kodować w optymalizatorze reguły czasowe lub bezczasowe pod konkretnych klientów, wystawiamy kontrakt [`CapacityDimension`](../python/smartschedule/optimization/capacity_dimension.py) oraz [`WeightDimension`](../python/smartschedule/optimization/weight_dimension.py) z domknięciem (predykatem) `isSatisfiedBy(CapacityDimension)`:
       ```java
       // Slajd 31 i 36: Open-Host Service w silniku optymalizacji
       interface CapacityDimension {}
       interface WeightDimension {
           boolean isSatisfiedBy(CapacityDimension capacityDimension);
       }
       ```
    2. **Generyczny `Sorter` (graf zależności z M03):** przed erą DDD nazywano to po prostu *„modułem ogólnego przeznaczenia”*. Graf nie przyjmował każdej możliwej reguły biznesowej z osobna, lecz wystawił generyczne API pozwalające klientom definiować własne reguły między etapami oraz ich wagi.
- **Korzyść organizacyjna i dwa wyjątki z praktyki biznesowej:**
  - Przejście z *Customer–Supplier* na *Open-Host Service* **diametralnie zmienia sposób współpracy i uwalnia zespół *Upstream*** (szczególnie rozwijający *Core* lub *Generic Core*), który może wreszcie odetchnąć od koncertu życzeń w JIRA.
  - **Kiedy API w *Open-Host Service* mimo wszystko ulega zmianie? (2 przypadki z życia):**
    1. **Wspólna potrzeba większości klientów:** Gdy przy zebranej większej grupie klientów pojawia się funkcja, która pasuje prawie wszystkim (np. dodanie wag symbolizujących priorytet reguły w generycznym grafie).
    2. **Klient strategiczny lub regulator:** Gdy jeden z klientów Twojego API ma pozycję strategiczną albo jest regulatorem — wtedy *„delikatnie wmasuje Ci zmianę API i jedna prośba wystarczy, mimo pięknych, architektonicznych diagramów”*.

---

## 4. Kategoria 2: `Mutually Dependent` (Zależność obustronna — slajdy 22–25)

Gdy wrócimy do problemu rozjeżdżających się wersji klas `Allocations` i `Demands` w warstwie ACL, naturalnym pomysłem technicznym staje się wydzielenie ich do osobnego, współdzielonego artefaktu (biblioteki). Wchodzimy wówczas w świat zależności obustronnej (**`Mutually Dependent`**):

### 4.1. Shared Kernel (*„Wspólna droga, wspólny ból”* — slajdy 22–23)
- **Charakter wzorca:** Wzorzec **techniczny** — fizycznie wydzielony artefakt (najczęściej osobna biblioteka) zawierający współdzielony fragment modelu (np. klasy `Demands` i `Allocations`).
- **Skąd bierze się „wspólny ból”?** Zespoły korzystające ze wspólnego jądra wchodzą sobie w drogę przy zmianach i stają się od siebie wzajemnie zależne.
- **Kiedy *Shared Kernel* NIE jest złym pomysłem, lecz najbardziej pragmatyczną opcją?**
  1. Gdy współdzielona część implementacji jest **super stabilna** i wykorzystywana przez wiele modeli, a najlepiej, gdy modele te są **utrzymywane przez ten sam zespół**.
  2. Gdy modele są utrzymywane przez **dwa różne zespoły**, ale zespoły te jawnie wchodzą w organizacyjną relację **Partnership**.

### 4.2. Partnership (Partnerstwo — slajdy 24–25)
- **Charakter wzorca:** Wzorzec **czysto organizacyjny** (w literaturze często myląco wymieniany jednym tchem obok technicznego *Shared Kernel*).
- **Na czym polega?** Dwa zespoły **wspólnie planują, wspólnie koordynują proces wytwórczy i tylko razem mogą „dowozić” wartość biznesową**.
- **Dysfunkcja „poligamicznego” *Partnershipu*:**
  - Jeśli Twój zespół wejdzie w relację *Partnership* z **wieloma zespołami naraz** („układ poligamiczny”), to **głównym narzędziem pracy zespołu przestaje być środowisko programistyczne (IDE), a staje się nim kalendarz** — programiści spędzają większość czasu na spotkaniach synchronizacyjnych, próbując dogadać się i zgrać wydania z wieloma partnerami jednocześnie.

---

## 5. Kategoria 3: `Free` (Niezależność zespołów i modeli — slajdy 38–41)

Jak osiągnąć pełną niezależność zespołów i ich modeli? Autorzy omawiają dwa wzorce z kategorii **`Free`**:

### 5.1. Published Language (*Opublikowany Język* — slajdy 38–40)
- **Na czym polega?**
  - Kilka zespołów definiuje (czasem w ramach konsorcjum najważniejszych zespołów lub klientów) **dobrze udokumentowany, wspólnie używany język kontraktu**, który nie jest integralną częścią wewnętrznego modelu żadnego z nich, ale każdy kontekst potrafi przetłumaczyć dane **na ten język i z tego języka** na swój wewnętrzny model.
- **Przykład w `SmartSchedule` (slajdy 38–39):**
  - Wspólny język opisujący umiejętności i cechy zasobów — klasa [`Capability(name, type)`](../python/smartschedule/shared/capability/capability.py) (z metodami fabrykującymi `skill`, `permission`, `asset`) oraz używana przy integracji z optymalizatorem klasa [`AvailableResourceCapability(capability, timeSlot)`](../python/smartschedule/allocation/capabilityscheduling/allocatable_capability_summary.py):

```java
// Slajd 38: Published Language w SmartSchedule
record Capability(String name, String type) implements Serializable {
    static Capability skill(String name) { return new Capability(name, "SKILL"); }
    static Capability permission(String name) { return new Capability(name, "PERMISSION"); }
    static Capability asset(String name) { return new Capability(name, "ASSET"); }
}

// Slajd 39: Published Language współpracujący z Open-Host Service
record AvailableResourceCapability(Capability capability, TimeSlot timeSlot)
        implements CapacityDimension {
    boolean performs(Capability capability) {
        return capability.equals(this.capability);
    }
}
```

- **Kluczowa różnica: *Published Language* (`Free`) vs *Shared Kernel* (`Mutually Dependent`):**
  1. *Published Language* **nie zawiera prywatnych szczegółów wewnętrznego modelu** żadnego z zespołów (w przeciwieństwie do wywleczonych z `Allocation` klas `Allocations` i `Demands` w *Shared Kernel*), lecz stanowi zewnętrzny kontrakt, na który wszyscy się umawiają.
  2. Jest **zmieniany niezmiernie rzadko albo nie jest zmieniany wcale**, dzięki czemu promuje niezależność zespołów (*Free*), zamiast wiązać je we „wspólnym bólu”.
  3. Bardzo często **idzie w parze z *Open-Host Service*** (np. gdy wiele kontekstów chce optymalizować zasoby i wymagania osadzone w konkretnym czasie `TimeSlot`).

### 5.2. Separate Ways (*Osobne Ścieżki* — slajd 41)
- **Na czym polega?**
  - Każdy zespół modeluje i implementuje potrzebne mu rozwiązanie całkowicie **po swojemu**, bez integracji i bez współdzielenia modeli z innymi zespołami.
- **Świadomy kompromis:**
  - Wybierając *Separate Ways*, zyskujemy maksymalną autonomię organizacyjną i szybkość działania, ale **świadomie godzimy się na ryzyka architektoniczne — np. na zduplikowane źródło prawdy**.

---

## 6. Podsumowanie: Pełna taksonomia wzorców i 3 heurystyki dla modelarza

### 6.1. Zestawienie wszystkich 8 wzorców według kategorii i natury (slajd 41 + podsumowanie)

| Kategoria zależności | Wzorzec | Natura wzorca | Główna rola / Jakiemu problemowi zaradza? | Grożąca dysfunkcja lub pułapka |
| :--- | :--- | :--- | :--- | :--- |
| **`Upstream–Downstream`**<br>*(Jednostronna)* | **1. `Conformist`** | **Organizacyjny** | Świadome, bezpośrednie dostosowanie się do modelu *Upstream* (bez strefy zgniotu) — ma sens przy regulacjach prawnych lub super stabilnym *Upstreamie*. | **Szersza „strefa rażenia”** (efekt domina w łańcuchu Konformistów: `Allocation -> Simulation -> Planning`). |
| **`Upstream–Downstream`**<br>*(Jednostronna)* | **2. `Anti-Corruption Layer (ACL)`** | **Technika API / Ochrona granic** | **Minimalizuje problem bycia Konformistą** — cienka „strefa zgniotu” tłumacząca obcy model na własny i zatrzymująca propagację struktur. | W środowisku rozproszonym („po kablu”) odtwarzanie lokalnych klas do obliczeń w ACL grozi **duplikacją i rozjazdem źródła prawdy**. |
| **`Upstream–Downstream`**<br>*(Jednostronna)* | **3. `Customer–Supplier`** | **Organizacyjny** | *Downstream* (klient) zgłasza swoje potrzeby do *Upstreamu* (dostawcy), np. prosząc o wystawienie wyliczonych `missingDemands`. | **Upstream z wieloma klientami** staje się w praktyce globalnym *Downstreamem*, którego głównym narzędziem pracy jest **board w JIRA**. |
| **`Upstream–Downstream`**<br>*(Jednostronna)* | **4. `Open-Host Service (OHS)`** | **Technika API / Ochrona granic** | **Minimalizuje problem dostawcy dla wielu zespołów** — zastępuje obsługę pojedynczych próśb wspólnym, generycznym publicznym API (np. dla *Core* / *Generic Core*). | Strategiczny klient lub regulator potrafi jedną prośbą „delikatnie wmasować” specyficzną zmianę w generyczne API. |
| **`Mutually Dependent`**<br>*(Obustronna)* | **5. `Shared Kernel`** | **Technika API / Artefakt** | Wspólna biblioteka ze współdzielonym modelem (np. `Allocations`, `Demands`) — pragmatyczna przy bardzo stabilnym kodzie w jednym zespole lub w *Partnershipie*. | *„Wspólna droga, wspólny ból”* — zespoły blokują się nawzajem przy każdej zmianie wspólnego jądra. |
| **`Mutually Dependent`**<br>*(Obustronna)* | **6. `Partnership`** | **Organizacyjny** | Dwa zespoły wspólnie planują, koordynują prace i dowożą wartość razem. | **„Poligamiczny” Partnership** z wieloma zespołami zamienia pracę w IDE na życie w **kalendarzu i na spotkaniach**. |
| **`Free`**<br>*(Niezależność)* | **7. `Published Language (PL)`** | **Technika API / Kontrakt** | Dobrze udokumentowany, niemal niezmienny język kontraktu (bez prywatnych szczegółów modeli), często łączony z *OHS* (np. `Capability`). | Wymaga dyscypliny, aby do opublikowanego języka nie zaczęły wyciekać prywatne szczegóły implementacyjne konkretnego modelu. |
| **`Free`**<br>*(Niezależność)* | **8. `Separate Ways`** | **Organizacyjny** | Pełna autonomia — każdy zespół modeluje problem niezależnie po swojemu. | Świadoma zgoda na ryzyko **zduplikowanego źródła prawdy**. |

### 6.2. Trzy praktyczne heurystyki architektoniczne z końca lekcji

> [!TIP]
> **3 heurystyki kontrolne przy przeglądzie Mapy Modeli:**
> 1. **Domeny *Core* nie powinny być *Downstreamem* wobec innych:** Jeśli Twój kluczowy model biznesowy (*Core Domain* / *Generic Core*, jak `Simulation`) dostosowuje się do modeli wspierających, odwróć zależność (np. wystawiając *Open-Host Service*).
> 2. **Zbyt dużo specyficznych wymagań realizowanych przez jeden model = sygnał, że brakuje czegoś bardziej ogólnego:** Kiedy zespół tonie w koncertach życzeń od różnych kontekstów (jak w *Customer–Supplier*), to dokładnie ta sama heurystyka co przy odkrywaniu *Deep Modeli* w Module 03 — znak, że czas poszukać głębszego, generycznego uogólnienia (*Open-Host Service*).
> 3. **Negatywna emocja w kodzie jako sygnał do weryfikacji Mapy Modeli:** Kiedy coś w codziennej pracy budzi Twoją frustrację — np. **nadmierne wersjonowanie API** albo **ciągłe włączanie i wyłączanie funkcji dla różnych klientów** (*feature toggles* pod konkretnych konsumentów) — przekuj tę emocję w pytanie architektoniczne: ***„Czy my na pewno dobrze zmapowaliśmy modele?”*** (pamiętając jednak, że czasem strategiczny partner, klient lub regulator nadpisze nawet najlepsze pomysły architektoniczne).

---

## 7. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi z M06L03)

1. **W jakich dwóch przypadkach strategia Konformisty (*Conformist*) w relacji *Upstream–Downstream* ma sens oraz na czym polega zjawisko szerszej „strefy rażenia” pokazane na przykładzie łańcucha `Allocation` $\rightarrow$ `Simulation` $\rightarrow$ `Planning`?**
   - **Odpowiedź:** Bycie Konformistą (poleganie na zewnętrznym modelu bez żadnej strefy zgniotu) ma sens wtedy, gdy **(1) dostosowujemy się do narzuconych norm lub regulacji prawnych** (np. obieg dokumentu w szpitalu, gdzie prawo wymusza dostosowanie) albo **(2) zewnętrzny model jest bardzo dobry i stabilny, a wytwarzający go zespół wysoce odpowiedzialny**; natomiast **szersza „strefa rażenia”** polega na tym, że nawet jeśli pośredniczący model `Simulation` bez problemu radzi sobie ze zmianami upublicznionych klas `Allocations` i `Demands`, to zwracając je dalej do kolejnego Konformisty (`Planning`), sprawia, że `Planning` może poczynić własne, ukryte założenia co do skomplikowanej logiki usuwania zasobów z projektu — i gdy `Allocation` tę logikę zmieni, **kod w `Planning` lawinowo przestaje działać, mimo że zmiana zaszła kilka modeli dalej, a pośredniczący model `Simulation` nie ucierpiał wcale**.

2. **Dlaczego warstwa *Anti-Corruption Layer (ACL)* zawsze chroni przed propagacją struktur do wnętrza naszego modelu, ale nie zawsze zabezpiecza przed duplikacją źródła prawdy (propagacją logiki wyliczania `missingDemands`), i od czego to zależy?**
   - **Odpowiedź:** ACL działa jak „kark na bramce” (strefa zgniotu), dzięki czemu obce klasy `Allocations` i `Demands` nie przenikają do wewnętrznego modelu `Simulation` (`SimulatedProject`), jednak w samym `AllocationACL` wciąż trzeba wyliczyć brakujące zasoby (`demands.missingDemands(allocations)`): **jeśli oba modele w jednym procesie/bibliotece polegają na dokładnie tych samych wersjach klas `Allocations` i `Demands`, ryzyko jest niewielkie**, natomiast **gdy dane wysyłamy po sieci („po kablu”) w środowisku rozproszonym i po stronie `Simulation` deserializujemy je do osobnych, wewnątrzmodułowych klas `Allocations` i `Demands`**, mamy ryzyko graniczące z pewnością, że wersje tej logiki zaczną się rozjeżdżać, a źródło prawdy zostanie zduplikowane mimo posiadania warstwy ACL.

3. **Jak autorzy rozróżniają naturę wzorców *Shared Kernel* („wspólna droga, wspólny ból”) oraz *Partnership* w kategorii *Mutually Dependent*, kiedy *Shared Kernel* jest najbardziej pragmatyczną opcją i jaka dysfunkcja pojawia się przy „poligamicznym” *Partnershipie*?**
   - **Odpowiedź:** ***Shared Kernel*** jest wzorcem **technicznym** (osobnym artefaktem/biblioteką zawierającą współdzielony model, np. `Allocations` i `Demands`), natomiast ***Partnership*** jest wzorcem **czysto organizacyjnym** (dwa zespoły wspólnie planują, koordynują proces i tylko razem mogą dowozić wartość); *Shared Kernel* stanowi najbardziej pragmatyczną opcję, gdy współdzielona część implementacji jest **bardzo stabilna** i używana przez wiele modeli utrzymywanych **najlepiej przez ten sam zespół** (lub przez dwa zespoły będące w jawnym *Partnershipie*), natomiast wejście w **„poligamiczny” *Partnership* z wieloma zespołami jednocześnie** prowadzi do dysfunkcji, w której **głównym narzędziem pracy zespołu zamiast środowiska programistycznego (IDE) staje się kalendarz** i niekończące się spotkania synchronizacyjne.

4. **Jaki charakter ma wzorzec *Customer–Supplier* (w kategorii *Upstream–Downstream*) i na czym polega paradoksalna dysfunkcja zespołu, który staje się *Upstreamem* dla czterech różnych zespołów w tej relacji?**
   - **Odpowiedź:** ***Customer–Supplier*** to wzorzec **organizacyjny**, w którym zespół *Downstream* (jako klient, np. `Simulation`) zgłasza swoje potrzeby do zespołu *Upstream* (jako dostawcy, np. prosząc `Allocation` o zwracanie w API wyliczonych `missingDemands`); paradoksalna dysfunkcja polega na tym, że gdy zespół jest *Upstreamem* dostarczającym usługi na zamówienie dla **czterech różnych zespołów *Downstream***, to **choć w teorii w kodzie od nikogo nie zależy, w praktyce globalnie staje się trochę *Downstreamem*** — jego dramatem staje się ciągła żonglerka priorytetami oraz rozstrzyganie wzajemnie wykluczających się próśb klientów, a **głównym narzędziem pracy zespołu staje się board w JIRA** (wraz z rotacyjną rolą sprzątającego bałagan w JIRA).

5. **W jaki sposób przejście z relacji *Customer–Supplier* na *Open-Host Service (OHS)* uwalnia zespół *Upstream* (np. rozwijający `Simulation`/`Optimization` lub generyczny `Sorter`) i jakie dwa wyjątki z praktyki biznesowej sprawiają, że API w OHS mimo wszystko czasem ulega zmianie?**
   - **Odpowiedź:** W strategii ***Open-Host Service (OHS)*** zespół *Upstream* (szczególnie rozwijający *Core* lub *Generic Core*) przestaje obsługiwać pojedyncze, specyficzne zamówienia od poszczególnych klientów (gdzie `Planning` chce optymalizacji bez czasu, a `Allocation` z czasem) i wystawia **wspólne, generyczne publiczne API dla wielu zastosowań** (np. kontrakt `WeightDimension.isSatisfiedBy(CapacityDimension)` przyjmujący domknięcie albo generyczny graf pozwalający definiować reguły i ich wagi); dwa wyjątki z praktyki biznesowej, kiedy API OHS ulega zmianie, to sytuacja, **(1) gdy nowa funkcja (np. wagi priorytetów reguł) pasuje prawie całej zebranej grupie klientów** albo **(2) gdy jeden z konsumentów API jest strategicznym klientem lub regulatorem i „delikatnie wmasuje” zmianę API jedną prośbą mimo pięknych diagramów architektonicznych**.

6. **Czym *Published Language* (na przykładzie `Capability(name, type)` oraz `AvailableResourceCapability`) różni się od *Shared Kernel* i na jakie ryzyko świadomie godzimy się, wybierając strategię *Separate Ways* w kategorii *Free*?**
   - **Odpowiedź:** W przeciwieństwie do *Shared Kernel* (który należy do grupy *Mutually Dependent* i współdzieli prywatne szczegóły implementacyjne modeli), ***Published Language*** należy do kategorii ***Free*** (promującej niezależność zespołów), **nie zawiera prywatnych szczegółów wewnętrznego modelu żadnego z zespołów**, lecz stanowi bardzo rzadko zmieniany (lub niezmieniany wcale), wspólnie umówiony język kontraktu (często idący w parze z *Open-Host Service*), który każdy kontekst potrafi przetłumaczyć na swój model wewnętrzny; natomiast w strategii ***Separate Ways*** każdy zespół modeluje rozwiązanie całkowicie niezależnie po swojemu, **świadomie godząc się na ryzyka takie jak zduplikowane źródło prawdy**.

7. **Jak autorzy dzielą w podsumowaniu lekcji poznane wzorce na wzorce organizacyjne vs techniki tworzenia API i zapobiegania propagacji modelu oraz jak brzmią trzy sformułowane przez nich heurystyki architektoniczne?**
   - **Odpowiedź:** **Wzorce organizacyjne** określające relacje między zespołami to ***Customer–Supplier*** i ***Conformist*** (zależność jednostronna), ***Partnership*** (zależność obustronna) oraz ***Separate Ways*** (niezależność, wspierana też przez *Published Language*), natomiast ***Shared Kernel*, *Anti-Corruption Layer* i *Open-Host Service*** to **techniki tworzenia API i zapobiegania propagacji modelu**, które przeciwdziałają dysfunkcjom (np. *ACL* minimalizuje problem bycia Konformistą, a *OHS* problem dostawcy usług dla wielu zespołów); z kolei **trzy heurystyki architektoniczne** mówią, że: **(1) domeny *Core* nie powinny być w relacji *Downstream* wobec innych**, **(2) zbyt dużo specyficznych wymagań realizowanych przez jeden model to sygnał, że brakuje nam czegoś bardziej ogólnego** (jak przy *Deep Modelach*), oraz **(3) negatywna emocja wywołana przez kod** (np. nadmierne wersjonowanie API albo włączanie i wyłączanie funkcji dla różnych klientów) to sygnał, by zadać pytanie: *„Czy dobrze zmapowaliśmy modele?”*.
