---
name: ddd-lesson-workflow
description: Kompleksowy proces przechodzenia lekcji kursu Domain Drivers zintegrowany z bankiem wiedzy evans-blue-book: (1) analiza transkrypcji, slajdów, tagów gita i kart decyzyjnych Evansa, (2) 5 punktów kluczowych przed obejrzeniem ("na co zwrócić uwagę"), (3) przygotowanie i rygorystyczne review quizu przez subagenta w tle podczas oglądania lekcji (wyrównanie długości A/B/C/D, losowy rozkład poprawnych liter, dystraktory oparte na realnych pułapkach z evans-blue-book), (4) przeprowadzenie quizu 1 pytanie na turę z deep-dive'ami w kodzie Pythona i Blue Booku, (5) wygenerowanie notatki w tle przez subagenta (ddd-lesson-notes).
---

# Skill: Proces przechodzenia lekcji Domain Drivers (`ddd-lesson-workflow`)

Stosuj ten skill przy każdej lekcji kursu **Domain Drivers**, aby utrzymać najwyższą jakość merytoryczną, uniknąć schematyczności w quizach (zwłaszcza przy długim lub kompaktowanym kontekście) oraz wykorzystać czas oglądania lekcji przez użytkownika na dopracowanie pytań quizowych w tle.

---

## Etap 0: Analiza materiałów odcinka (Zanim podasz punkty lub quiz)

Zanim sformułujesz wskazówki lub pytania do lekcji `MxxLyy`:
1. **Przeczytaj transkrypcję lekcji** w pliku `DD_Mxx_transkrypcje.md` w katalogu danego modułu.
2. **Wyekstrahuj tekst slajdów prezentacji** poleceniem:
   ```bash
   pdftotext "ścieżka/do/DD_MxxLyy_prezentacja.pdf" -
   ```
   *(Pamiętaj: nigdy nie używaj `read_file` bezpośrednio na wielomegabajtowych plikach PDF! Jeśli na slajdach są kluczowe diagramy lub zrzuty ekranu bez tekstu, wyrenderuj wybrane strony przez `pdftoppm -png -r 80 -f <od> -l <do> "ścieżka.pdf" /tmp/slide` i obejrzyj pojedyncze pliki `.png`).*
3. **Sprawdź powiązane tagi w repozytorium Pythona (`/home/user/Pulpit/My/DDD/python`):**
   - Jeśli na slajdach pojawia się `git checkout <tag>`, podejrzyj odpowiedni kod w Pythonie nieinwazyjnie za pomocą `git -C /home/user/Pulpit/My/DDD/python show <tag>:ścieżka/do/pliku.py` (nigdy nie przełączaj brancha użytkownika!).
4. **Skonfrontuj pojęcia z *Blue Bookiem* przez skill [`evans-blue-book`](../evans-blue-book/SKILL.md) (`/home/user/Pulpit/My/DDD/.agents/skills/evans-blue-book/`):**
   - Zeskanuj tabele sygnałów w [`evans-blue-book/SKILL.md`](../evans-blue-book/SKILL.md) i wczytaj odpowiednią kartę Warstwy 2 (`.agents/skills/evans-blue-book/cards/00..06-*.md`), zwracając szczególną uwagę na pola **`Domain Drivers Bridge`**, **`Not this if`** oraz **`Pitfalls`**.
   - Sprawdź, gdzie autorzy kursu mówią dokładnie językiem Erica Evansa (wraz z numerami stron `[p. XX]`), a gdzie doprecyzowują lub odczarowują mity społeczności. **Nigdy nie wczytuj surowego PDF-a książki Evansa!**

---

## Etap 1: 5 punktów kluczowych przed obejrzeniem („Na co zwrócić uwagę”)

Gdy użytkownik zaczyna nową lekcję (lub prosi o punkty kluczowe przed obejrzeniem):
1. Przedstaw **5 konkretnych, dobrze ustrukturyzowanych punktów**, które nakierują uwagę użytkownika na najważniejsze koncepcje, kontrasty architektoniczne, scenki dialogowe (np. Marian vs Brajan vs Domain Drivers), powiązane klasy/tagi w repozytorium `SmartSchedule` oraz — gdy pasuje tematycznie — zwięzłe zakotwiczenie w *Blue Booku* Evansa (`[p. XX]` z kart `.agents/skills/evans-blue-book/cards/`).
2. **Brak spoilerów do zadań warsztatowych:** Jeśli w lekcji znajduje się zadanie do samodzielnego rozwiązania przez kursanta, nie zdradzaj gotowej odpowiedzi z dalszych slajdów.
3. **Natychmiastowe uruchomienie Etapu 2 w tle:** W tej samej turze, w której wysyłasz użytkownikowi 5 punktów kluczowych, uruchom w tle subagenta przygotowującego i recenzującego quiz (`Etap 2`), ponieważ użytkownik idzie teraz oglądać odcinek i subagent ma czas na dokładne dopracowanie pytań!

---

## Etap 2: Przygotowanie i Red-Teaming Quizu przez Subagenta w tle

> **Dlaczego ten etap jest obowiązkowy?**
> Główny agent przy długiej rozmowie ma tendencję do układania pytań „z marszu”, w których poprawna odpowiedź wypada pod tą samą literą (np. `A`), jest wyraźnie najdłuższa/najbardziej szczegółowa, a błędne opcje zawierają skrajne słowa („zawsze”, „nigdy”, „2PC między trzema bazami”), co pozwala zgadnąć odpowiedź bez oglądania lekcji.

### Kiedy uruchomić subagenta (`DDD Quiz Architect & Reviewer`)?
- **Wariant A (optymalny — podczas oglądania wideo):** Uruchom `invoke_subagent` (`TypeName: "self"`, `Model: "inherit"`, `Role: "DDD Quiz Architect & Reviewer (MxxLyy)"`) **w tej samej turze**, w której prezentujesz użytkownikowi 5 punktów kluczowych z Etapu 1. Gdy użytkownik wróci z komunikatem `quiz`, masz już w kontekście gotowy, zrecenzowany i dopieszczony zestaw pytań od subagenta!
- **Wariant B (gdy użytkownik od razu prosi o `quiz` bez Etapu 1):** Zleć subagentowi przygotowanie i review zestawu pytań (lub przeprowadź pełny audyt według poniższej checklisty) przed wyświetleniem pytania 1, a w trakcie gdy użytkownik odpowiada na pytanie 1, subagent może w tle doszlifować pytania 2–5/7.

### Twarde reguły jakościowe dla Subagenta układającego i recenzującego Quiz:

1. **Losowy i zbalansowany rozkład poprawnych odpowiedzi (`A`, `B`, `C`, `D`):**
   - **ZAKAZ** ustawiania tej samej litery (np. `A`) jako poprawnej w większości pytań!
   - W quizie 5–7 pytaniowym **każda** z liter `A`, `B`, `C`, `D` musi być poprawną odpowiedzią co najmniej raz (np. rozkład typu `C, A, D, B, C` lub `B, D, A, C, B, D`).
   - Żadna litera nie może powtórzyć się jako poprawna więcej niż 2 razy w całym quizie ani wystąpić 2 razy z rzędu.
2. **Wyrównana długość i symetria składniowa wariantów (Zakaz *Length Bias* i *Nuance Bias*):**
   - Poprawna odpowiedź **NIE MOŻE** być najdłuższą opcją w pytaniu! Wszystkie 4 warianty (`A`, `B`, `C`, `D`) muszą mieć zbliżoną długość (różnica liczby słów maksymalnie ±15%) oraz równie rozbudowaną, wieloczłonową strukturę zdania.
   - Jeśli poprawna odpowiedź używa konstrukcji typu *„Z jednej strony X, a z drugiej strony Y, w zależności od Z”*, to dystraktory również muszą używać tak samo wyważonych, wielowymiarowych konstrukcji architektonicznych.
3. **Wiarygodne dystraktory (Pułapki na poziomie Senior / Architect + `evans-blue-book`) i ZAKAZ pytań spoza materiału lekcji:**
   - **ZAKAZ pytań z wiedzy książkowej nieobecnej w odcinku (*No Book-Only Trivia*):** Każde pytanie quizowe musi być w 100% rozwiązywalne wyłącznie na podstawie obejrzanej lekcji (i pokazanego w niej kodu `SmartSchedule`), bez konieczności wcześniejszej znajomości *Blue Booka*! **NIGDY** nie pytaj o nazwy klas, rozdziałów ani studiów przypadków z książki Evansa (np. `Cargo`, `HandlingEvent`, `PurchaseOrder`, `SharePie`), jeśli prowadzący nie omówili ich wprost w danym odcinku. Baza [`evans-blue-book`](../evans-blue-book/SKILL.md) służy w quizie do **układania pojęciowych pułapek w języku danej lekcji** oraz do **komentarza wyjaśniającego PO odpowiedzi użytkownika** (jako ciekawy most do literatury), a nie do odpytywania z treści książki!
   - **ZAKAZ** używania w błędnych opcjach oczywistych absurdów (np. *„całkowity zakaz pisania testów”*, *„transakcja 2PC między trzema bazami”*, *„ORM jest zawsze zakazany w DDD”*, *„użycie słowa kluczowego class jest zabronione”*).
   - Każdy z 3 błędnych wariantów musi reprezentować **realną, kuszącą pułapkę myślową**, np.:
     - powszechny dogmat ze społeczności (np. bezrefleksyjne stosowanie wzorców taktycznych DDD lub Clean Architecture tam, gdzie lekcja pokazuje ich nieadekwatność),
     - autentyczne anty-sygnały (**`Not this if`**) i pułapki (**`Pitfalls`**) wyciągnięte z kart [`evans-blue-book`](../evans-blue-book/SKILL.md) (`.agents/skills/evans-blue-book/cards/*.md`), ale **przełożone na domenę i pojęcia z aktualnej lekcji** (np. mylenie granicy spójności z wygodą nawigacji obiektowej czy rozmiarem kolekcji),
     - odwrócenie przyczyny i skutku w heurystyce z lekcji,
     - zastosowanie poprawnej reguły z *innej* klasy problemu (np. reguły z *Rywalizacji o zasoby* zastosowanej do *Transformaty* lub *Integracji*).
4. **Procedura dwukrokowego *Red-Teamingu* wewnątrz subagenta:**
   - **Krok 1 (Draft):** Subagent tworzy 5–7 pytań sprawdzających głębokie zrozumienie lekcji (i jej przełożenia na kod `SmartSchedule`).
   - **Krok 2 (Atak „Sprytnego Zdającego” i korekta):** Subagent patrzy na każde pytanie oczami doświadczonego programisty, który **NIE oglądał lekcji**, i sprawdza:
     - *Czy poprawna odpowiedź zdradza się długością, tonem lub słowami-wytrychami?*
     - *Czy którykolwiek dystraktor brzmi zbyt skrajnie lub karykaturalnie?*
     - *Jaki jest wektor poprawnych odpowiedzi (np. `[C, A, D, B, B]`) i czy wszystkie 4 litery są użyte?*
     Subagent poprawia wykryte słabości i zwraca głównemu agentowi gotowy zestaw pytań wraz z kluczem odpowiedzi i uzasadnieniami.

---

## Etap 3: Przeprowadzenie Quizu i Deep-Dive'y (1 pytanie na wiadomość!)

Podczas prowadzenia quizu w głównej rozmowie:
1. **Ściśle 1 pytanie na wiadomość:**
   - Wyświetl pytanie oraz warianty `A`, `B`, `C`, `D`, po czym **NATYCHMIAST ZAKOŃCZ ODPOWIEDŹ po linii `- **D)** ...`**.
   - **NIGDY** nie generuj w tej samej wiadomości odpowiedzi na zadane pytanie ani kolejnych pytań! Czekaj na odpowiedź użytkownika.
2. **Pomiar czasu:**
   - Nad każdym pytaniem umieszczaj: `⏱️ **Szacowany czas na odpowiedź:** 45 sekund`.
   - Po odpowiedzi użytkownika podaj jego rzeczywisty czas odpowiedzi (wyliczony z różnicy znaczników czasu `ADDITIONAL_METADATA`) oraz zwięzłe wyjaśnienie, dlaczego dana odpowiedź jest poprawna (i dlaczego inne kuszące opcje były pułapką).
3. **Deep-Dive na życzenie użytkownika (Przykłady w Pythonie / *Blue Book* przez `evans-blue-book` / inne książki):**
   - Gdy użytkownik przy odpowiedzi poprosi o doprecyzowanie lub przykład (np. *„A - ale pokaż przykład w Pythonie”*, *„jak to wygląda w naszym repozytorium lub u Evansa?”*), przed zadaniem kolejnego pytania pokaż konkretny przykład z repozytorium [`/home/user/Pulpit/My/DDD/python`](file:///home/user/Pulpit/My/DDD/python) (z klikalnymi linkami `file://`).
   - Dla odniesień do *Blue Booka* Erica Evansa **zawsze nawiguj progresywnie przez skill [`evans-blue-book`](../evans-blue-book/SKILL.md)** (`SKILL.md` $\rightarrow$ `cards/*.md`, w tym 6 studiów przypadków w `06-case-studies-and-refactorings.md` $\rightarrow$ dokładne cytaty ze stronami `[p. XX]` w `source/chXX-*.md`; nigdy nie wczytuj surowego PDF-a książki!). Pozostałe książki referencyjne (*Clean Architecture*, *The Algorithm Design Manual*) znajdują się w `/home/user/Pulpit/Books/`.

---

## Etap 4: Dokumentacja lekcji w tle po zakończeniu Quizu (`ddd-lesson-notes`)

Natychmiast w tej samej turze, w której oceniasz odpowiedź użytkownika na **ostatnie pytanie quizu**:
1. Uruchom w tle subagenta (`invoke_subagent`, rola: `DDD Lesson Notes Writer (MxxLyy)`), przekazując mu pełne instrukcje ze skilla [`.agents/skills/ddd-lesson-notes/SKILL.md`](../ddd-lesson-notes/SKILL.md) (po zapisaniu notatki i aktualizacji `NOTATKI_Z_KURSU_DDD.md` subagent automatycznie wykonuje `git commit` i `git push origin main` w `/home/user/Pulpit/My/DDD` zgodnie z sekcją 4 tego skilla).
2. W prompcie dla subagenta uwzględnij **wszystkie dodatkowe pytania, wątpliwości i deep-dive'y w kodzie Pythona**, które pojawiły się podczas rozwiązywania quizu przez użytkownika, aby znalazły się w dedykowanej notatce `NOTATKA_MxxLyy_*.md` oraz w podsumowaniu w `NOTATKI_Z_KURSU_DDD.md`.
3. W głównej rozmowie od razu podsumuj wynik quizu i zaproponuj przejście do **5 punktów kluczowych** kolejnego odcinka!
