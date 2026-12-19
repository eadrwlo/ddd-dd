# Moduł 05, Lekcja 04: Heurystyka — alternatywy w przebiegu procesu

> **Powiązane materiały:**
> - Prezentacja: [`DD_M05L04_prezentacja.pdf`](./DD_M05L04_prezentacja.pdf)
> - Transkrypcja PDF: [`DD_M05L04_transkrypcja.pdf`](./DD_M05L04_transkrypcja.pdf)
> - Transkrypcja zbiorcza: [`DD_M05_transkrypcje.md`](./DD_M05_transkrypcje.md#L235-L308)
> - Nagranie audio: [`DD_M05L04.mp3`](./DD_M05L04.mp3)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Procesy vs Reguły — co jest pierwsze i bardziej stabilne?

- **Po co organizacje tworzą procesy?**
  - Procesy dają przewidywalność i powtarzalność — pozwalają zredukować *bus factor* i uczynić pracowników łatwiej wymienialnymi bez konieczności głębokiego rozumienia przez każdego z nich wszystkich zależności między regułami.
- **Co jest pierwsze: proces czy reguły?**
  - **Najpierw istnieją reguły** (ograniczenia prawne, regulacyjne, zdrowy rozsądek), a **proces** to nałożony na nie wymiar czasu i sekwencji — szczególny (zwykle najczęstszy) sposób przejścia przez komponenty i reguły.
- **Dlaczego zaczynamy analizę od procesów, skoro reguły są bardziej pierwotne?**
  - Analizujemy procesy po **prawej stronie modelu *Cynefin*** (tam, gdzie już występują lub mogą się wykrystalizować) oraz dlatego, że nasi rozmówcy biznesowi zostali nauczeni myśleć procesowo.
- **Co zmienia się częściej?**
  - **Procesy zmieniają się znacznie częściej niż reguły procesowe** (np. wskutek optymalizacji biznesowej, zmian rynkowych, a nawet zmiany zarządu chcącego pokazać, kto rządzi). *(Wyjątkiem są dynamiczne reguły dziedzinowe, np. cenniki/rabaty, którymi zajmuje się część taktyczna DDD).*
  - **Wniosek architektoniczny:** Zabetonowanie modeli pod chwilowy kształt procesu usztywnia architekturę i utrudnia dostrzeżenie gotowych, sprawdzonych archetypów.

---

## 2. Mechanika heurystyki: Alternatywne wejścia i wyjścia

### 2.1. Alternatywne wejścia do komendy / podprocesu
- **Pytanie:** *Czy do danej komendy zawsze musimy wejść tą samą ścieżką procesu, czy możliwe są alternatywne wejścia (lub wykonanie tylko podzbioru zdarzeń)?*
  - *Przykład 1 (Zakupy):* Do finalizacji zakupu możemy wejść nie tylko po przejściu przez koszyk i ofertowanie, ale też bezpośrednio z katalogu przez „Kup teraz” albo ze zlecenia wygenerowanego w innym systemie.
  - *Przykład 2 (Blokowanie towaru):* Towar blokujemy nie tylko przy zakupie, ale też wtedy, gdy ktoś odebrał go gratis w programie lojalnościowym.
- **Konsekwencja architektoniczna (kształt API i relacja *Upstream–Downstream*):**
  - Punkt, w którym zbiega się wiele procesów, to prawdopodobnie **generyczna poddomena** (będąca *upstream* dla procesów wchodzących do niej — w mapowaniu kontekstów odpowiada to wzorcowi **Open Host Service**).
  - Jej API **musi być ogólne i nie może opierać się na modelu poprzedniego kroku konkretnego procesu**. W przeciwnym razie inne procesy musiałyby przekazywać sztuczne twory typu `ZamówienieBezZamówienia extends Zamówienie` albo magiczne wartości ujemne oznaczające *special case*.

### 2.2. Alternatywne wyjścia z procesu
- **Pytanie:** *Czy po danym widoku (zielonej kartce) lub częściowym wykonaniu sekwencji zdarzeń zawsze następuje ta sama komenda, czy możliwe są inne wartościowe biznesowo rozgałęzienia?*
  - **Uwaga:** Nie chodzi o przerwanie procesu przez błąd techniczny, lecz o **alternatywne, przynoszące wartość ścieżki biznesowe** (np. po wygenerowaniu oferty klient nie musi jej od razu zatwierdzać — może wejść w podproces negocjacji albo porównania kilku ofert).
- **Konsekwencja architektoniczna:** Modele danych zwracane w miejscu rozcięcia muszą być uniwersalne, aby mogły zostać skonsumowane przez różne podprocesy.

### 2.3. Wiele alternatywnych wejść ORAZ wyjść w jednym punkcie
- Gdy w jednym punkcie styku występuje zarówno wiele alternatywnych wejść, jak i wiele alternatywnych wyjść:
  1. Mamy **bardzo wyraźny podział na poddomeny** (niewymagający już potwierdzania innymi heurystykami).
  2. Żadna ze stron nie jest w oczywisty sposób nadrzędna (*upstream*) ani podrzędna (*downstream*) — strony są równoważne.
  3. **Rozwiązanie integracyjne:** Wprowadzenie wspólnego modelu pośredniego (**Published Language**) albo dodatkowej **poddomeny orkiestrującej proces**.

---

## 3. Gdy „wszystko wpływa na wszystko” — odkrywanie ukrytej domeny pośredniczącej

- **Symptom:** Wiele domen (np. *Sprzedaż*, *Płatności*, *CRM*) wpływa jednocześnie na zachowanie wielu innych domen (*Reklamacje*, *Pricing*, *Katalog produktów*). Pozostawienie tego w takiej postaci oznacza konieczność synchronizacji **6 zespołów** przy każdej zmianie reguły biznesowej (rozproszony monolit).
- **Heurystyka:** Jeżeli wiele domen wpływa na wiele innych domen, prawdopodobnie **przeoczyliśmy ukrytą domenę pośredniczącą pomiędzy nimi** (w tym przykładzie: **Scoring / Reputacja klienta**).
  - Wówczas wiele domen zasila *Scoring*, a inne domeny reagują na *Scoring* — zmiana reguł liczenia odbywa się lokalnie w jednym miejscu.
  - Taką domenę świetnie wspiera **Event Sourcing** (zapis zdarzeń wpływających na scoring zamiast samego stanu), bo gdy biznes zmieni regułę z *„licz co kwartał”* na *„licz co miesiąc”*, możemy lokalnie przeliczyć historię w czasie.

---

## 4. Jak rozmawiać z biznesem, by nie wyjść na naciągacza („basen na dachu”)?

- **Obawa facylitatora:** Pytanie o alternatywne przebiegi procesu może zabrzmieć dla klienta jak naciąganie na dodatkowe roboczogodziny (*„zamawiasz projekt domu, a architekt pyta, czy chcesz basen na dachu”*).
- **Sprawdzona rama komunikacyjna (*pre-framing*):**
  > *„Po to, aby sprawdzić, czy nie dałoby się użyć gotowych, sprawdzonych rozwiązań w postaci dostępnych na rynku klocków czy modeli, potrzebuję zadać kilka pytań w specyficzny sposób. Mogą one brzmieć jak rozdmuchiwanie zakresu, ale pytając o potencjalne zmiany procesu, **nie pytam, czy chcemy je realizować teraz**. Służą one wyłącznie do zebrania punktów swobody modelu, aby dobrać gotowe rozwiązania. Zajmie to maksymalnie **30 minut**, po których zdecydujecie, czy chcemy kontynuować.”*
- **Ukryta presupozycja, którą słyszy biznes:** *„Gotowe rozwiązanie = będzie szybciej, taniej i tego nie zepsują”*.

---

## 5. Walidacja modeli w `SmartSchedule`

- Nałożenie heurystyki alternatywnych przebiegów procesowych na 5 modeli z poprzedniej lekcji (`Planning`, `Availability`, `Simulation`, `Sorter`, `Resource`) **potwierdziło ich drobnoziarnisty podział**: przed startem projektu (zależnie od jego typu) planowanie, sprawdzanie dostępności, symulacje i sortowanie grafu mogą być wywoływane w niemal dowolnej kolejności.

---

## 6. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi z M05L04)

1. **Dlaczego zmapowane na stormingu procesy traktujemy z dystansem przy wyznaczaniu granic modeli (i gdzie leżą one w modelu *Cynefin*)?**
   - Procesy analizujemy po **prawej stronie modelu *Cynefin***, ale pamiętamy, że pierwotne i bardziej stabilne są **reguły**, natomiast proces to tylko nałożona na nie sekwencja w czasie (ułatwiająca zarządzanie i wymienność ludzi), która zmienia się znacznie częściej niż same reguły.
2. **Co oznacza odkrycie wielu alternatywnych wejść do komendy/podprocesu i jak wpływa to na kształt API?**
   - Wskazuje na generyczną poddomenę (*upstream* / *Open Host*), której API musi być ogólne i **nie może zależeć od modelu poprzedniego kroku konkretnego procesu** (by uniknąć sztucznych klas typu `ZamówienieBezZamówienia extends Zamówienie`).
3. **Czym są „alternatywne wyjścia z procesu” w tej heurystyce?**
   - To nie błędy techniczne przerywające proces, lecz alternatywne, przynoszące wartość biznesową rozgałęzienia po widoku lub sekwencji zdarzeń (np. przejście po wygenerowaniu oferty do negocjacji albo porównania ofert), wymagające zwracania uniwersalnego modelu.
4. **Co robimy na styku, gdzie występuje jednocześnie wiele alternatywnych wejść i wiele alternatywnych wyjść?**
   - Mamy tam wyraźną granicę poddomen bez oczywistej relacji *upstream/downstream*, którą integrujemy przez wspólny model pośredni (**Published Language**) lub dodatkową poddomenę orkiestrującą proces.
5. **Co sugeruje sytuacja, w której wiele domen wpływa bezpośrednio na wiele innych domen („wszystko wpływa na wszystko”)?**
   - Że przeoczyliśmy **ukrytą domenę pośredniczącą pomiędzy nimi** (np. *Scoring / Reputację klienta*, wspieraną przez *Event Sourcing*), która skupia w jednym miejscu reguły wyliczania zamiast zmuszać 6 zespołów do synchronizacji.
6. **Jak sformułować pytanie o alternatywne przebiegi procesu, by biznes nie uznał tego za sztuczne rozdmuchiwanie zakresu?**
   - Uprzedzamy na wstępie, że nie pytamy o funkcje do wdrożenia teraz, lecz w ciągu maks. 30 minut zbieramy **punkty swobody modelu**, aby sprawdzić możliwość zastosowania **gotowych, sprawdzonych rozwiązań**.
7. **Co wykazało nałożenie heurystyki alternatywnych przebiegów na modele odkryte w `SmartSchedule`?**
   - Potwierdziło wcześniejszy drobnoziarnisty podział na *Deep Modele*, bo przed startem realizacji projektu poszczególne kroki (`Planning`, `Availability`, `Simulation`, `Sorter`) mogą być wywoływane w dowolnej kolejności zależnie od typu projektu.
