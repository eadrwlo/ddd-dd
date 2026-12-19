# Moduł 07, Lekcja 06: Jak rozpoznawać - Rywalizacja o zasoby

> **Powiązane materiały:**
> - Mapa całego szkolenia: [`../DD_DomainDrivers_mapa.png`](../DD_DomainDrivers_mapa.png)
> - Prezentacja M07L06: [`DD_M07L06_prezentacja.pdf`](./DD_M07L06_prezentacja.pdf)
> - Transkrypcja PDF M07L06: [`DD_M07L06_transkrypcja.pdf`](./DD_M07L06_transkrypcja.pdf)
> - Transkrypcja zbiorcza M07L06: [`DD_M07_transkrypcje.md`](./DD_M07_transkrypcje.md#L227-L349)
> - Nagranie audio M07L06: [`DD_M07L06.mp3`](./DD_M07L06.mp3)
> - Kod `SmartSchedule` (tag `private-events-done` / `main`):
>   - Agregat alokacji projektowych: [`../python/smartschedule/allocation/project_allocations.py`](../python/smartschedule/allocation/project_allocations.py)
>   - Fasada aplikacyjna alokacji: [`../python/smartschedule/allocation/allocation_facade.py`](../python/smartschedule/allocation/allocation_facade.py)
>   - Port publikacji zdarzeń: [`../python/smartschedule/shared/events_publisher.py`](../python/smartschedule/shared/events_publisher.py)
>   - Agregat dostępności zasobu: [`../python/smartschedule/availability/resource_availability.py`](../python/smartschedule/availability/resource_availability.py)
> - Główny dziennik nauki: [`../NOTATKI_Z_KURSU_DDD.md`](../NOTATKI_Z_KURSU_DDD.md)

---

## 1. Główna myśl lekcji

Lekcja **M07L06** omawia ostatnią z podstawowych klas problemów modelarskich: **Rywalizację o zasoby** (*Resource Contention / Consistency*). To właśnie z tą klasą problemów najbardziej kojarzy się taktyczne Domain-Driven Design oraz jego najsłynniejszy element konstrukcyjny — **Agregat**.

Autorzy pokazują jednak, że:
1. **Największym błędem neofitów DDD** jest stosowanie agregatów wszędzie — również tam, gdzie nie ma konkurencyjnej zmiany stanu modelu domenowego (np. w CRUD-ach, transformacjach czy prezentacji).
2. **Warstwy służą do zmiany warstwy abstrakcji**, a nie tylko do segregowania plików w katalogach — pojęcie „użytkownika”, jego ról czy uprawnień należy do warstwy aplikacyjnej, natomiast domena operuje pojęciami czysto biznesowymi (tymi, które przetrwałyby test **„kartki, ołówka i telefonu”**).
3. **Granice agregatów odkrywamy przez analizę spójności transakcyjnej reguł i zdarzeń** (pytając eksperta dziedzinowego o biznesowe skutki sprawdzenia warunku „nieco później”), jednak **bez wcześniejszej analizy strategicznej** sama technika taktyczna łatwo doprowadziłaby do sklejenia różnych modeli w jednego monolitycznego potworka (np. *„Alokacjo-dostępność”*).

---

## 2. Istota klasy „Rywalizacja o zasoby” i błąd neofitów DDD

### 2.1. Historia pewnego requestu (Slajdy 2–6)
W problemie rywalizacji o zasoby przebieg obsługi żądania wygląda następująco:
1. **Komenda ze świata zewnętrznego** wyraża intencję zmiany stanu (nie musi to być wzorzec *Command Handler* — może to być wywołanie metody serwisu lub `HTTP POST` dokumentu RESTful).
2. **Pobranie aktualnego stanu** z bazy danych w ramach transakcji zarządzanej przez warstwę aplikacyjną (wyjątkiem jest np. *Actor Model*, gdzie stan rezyduje w pamięci aktora).
3. **Modyfikacja stanu z poszanowaniem reguł biznesowych (niezmienników)** wewnątrz modelu dziedzinowego, który nigdy nie wycieka ponad warstwę aplikacyjną.
4. **Zapis zmienionego stanu** do bazy danych (jawny przez repozytorium lub niejawny przez mechanizm *dirty checking* w ORM).
5. **Kluczowa różnica względem Transformacji:** komenda zapisuje stan, ale **nie zwraca danych domenowych** w odpowiedzi (może zwrócić jedynie status/wynik operacji lub identyfikator). Zapisujemy stan wyłącznie dlatego, że **zmieniony stan wpływa na kolejne komendy** (lub na tę samą komendę wysłaną ponownie albo równolegle przez innego klienta).

### 2.2. Dwa rodzaje reguł badających zmiany stanu (Slajdy 11–12)

| Rodzaj reguł | Mechanika i przykład biznesowy | Reprezentacja stanu w modelu |
| :--- | :--- | :--- |
| **1. Reguły oparte na wartościach danych** | Zmiana danych liczbowych/ilościowych nie może naruszyć ograniczeń biznesowych, np. wypłata z konta nie może przekroczyć salda powiększonego o limit debetowy:<br/>`balance.plus(debitLimit).minus(amount) >= 0` | Pola przechowujące bieżące wartości (np. `balance`, `debitLimit`, `allocations`, `time_slot`). |
| **2. Reguły dotyczące chronologii następstwa zdarzeń** | To, co wolno zrobić teraz, zależy od tego, jakie zdarzenia zaszły w przeszłości (np. *zamkniętego projektu nie można wystartować ani edytować*; *zwolnić można tylko zasób wcześniej zaalokowany*). | **Statusy** (status to pamięć o *ostatnim* zdarzeniu, jakie zaszło) lub **Event Sourcing** (zapisywanie w bazie pełnej sekwencji wszystkich zdarzeń, gdy historia ma znaczenie). |

### 2.3. Dlaczego nazywamy to „Rywalizacją o zasoby”?
W momencie, gdy jedna komenda sprawdza limit debetowy albo status projektu, **ktoś inny w tym samym czasie może wysłać równoległą komendę** zmieniającą ten sam limit, saldo lub status. System musi zagwarantować (np. za pomocą **Optimistic Lockingu** wykrywającego równoległe nadpisanie wersji), że **w tej rywalizacji ktoś wygra, a ktoś przegra**, tak aby nigdy nie doprowadzić do niespójności danych.

> [!IMPORTANT]
> **Najczęstszy błąd neofitów DDD:** Stosowanie agregatów do klas problemów innych niż konkurencyjna zmiana stanu modelu domenowego (rywalizacja o zasoby). Jeśli w danym miejscu nie ma niezmienników chroniących współbieżną zmianę stanu (mamy czysty CRUD, transformację lub widok), budowanie agregatu jest czystym overengineeringiem.

---

## 3. Deep-Dive #1: Zmiana warstwy abstrakcji, test „kartki, ołówka i telefonu” oraz Model Uprawnień (Slajdy 4 i 7–10)

### 3.1. Warstwy jako zmiana poziomu abstrakcji i test „kartki, ołówka i telefonu”
Warstwy w architekturze nie muszą być nawet osobnymi pakietami czy przestrzeniami nazw w kodzie — ich fundamentalnym celem jest **zmiana warstwy abstrakcji** (operowanie innymi pojęciami i realizowanie logiki innego poziomu):
- **Warstwa aplikacyjna** steruje krokami procesu, ładuje preferencje użytkownika, zarządza transakcjami i bezpieczeństwem. **Samo pojęcie „użytkownika” (konta, sesji, roli w systemie) jest pojęciem aplikacyjnym, a nie domenowym!**
- **Warstwa dziedzinowa (domenowa)** zawiera klasy i funkcje enkapsulujące dane oraz reguły istotne z czysto biznesowego punktu widzenia.
- **Warstwa infrastruktury** enkapsuluje techniczne ograniczenia (np. *constrainty* bazodanowe pilnujące unikalności loginów czy numerów produktów, których nie chcemy powielać w kodzie wyższego rzędu).

**Jak bezbłędnie odróżnić regułę domenową od aplikacyjnej?**
> **Test „kartki, ołówka i telefonu”:** Wyobraź sobie, że w firmie wyłączono wszystkie komputery i biznes działa wyłącznie w oparciu o papierowe kartki, ołówki i telefony.
> - Reguły, które **znikną** (np. *„zalogowany użytkownik z rolą `ROLE_X` w tokenie JWT może kliknąć przycisk”*), to **reguły aplikacyjne**.
> - Reguły, które **zostaną** (np. *„osoba, która zgłosiła reklamację na formularzu, może tę reklamację wycofać/zamknąć”*), to **reguły domenowe**.

Zwróć uwagę na **zmianę abstrakcji**: w domenie nie ma „użytkownika aplikacji” (`User`), jest natomiast **„twórca reklamacji”** (`creator_id: PartyId`) — pojęcie podmiotu biznesowego skojarzonego z dokumentem. Dla modelu domenowego nie ma żadnego znaczenia, czy ten identyfikator wziął się z kontekstu bezpieczeństwa HTTP, z importu pliku CSV, czy został przepisany z papierowego wniosku.

### 3.2. Antywzorzec vs dwa czyste warianty projektowe (Slajdy 8–10)

Załóżmy, że biznes mówi: *„Reklamację może zamknąć jej twórca, a w systemie może to też zrobić administrator”*.

#### ❌ Antywzorzec: Rozcięcie reguły między aplikację a domenę
```python
# ANTYWZORZEC w warstwie aplikacyjnej:
if current_user.has_role("ADMIN"):
    complaint.force_close()  # dziura w niezmienniku agregatu!
else:
    complaint.close_by_author(current_user.party_id)
```
**Dlaczego to błąd?** Reguła zamykania reklamacji została rozcięta między dwie warstwy, a agregat `Complaint` musiał wystawić bezwarunkową metodę `force_close()`, która omija niezmienniki i pozwala dowolnemu wywołującemu w kodzie zamknąć dokument bez żadnej kontroli.

#### ✅ Wariant A: Czysta reguła domenowa (gdy podmiot zamykający jest pojęciem domenowym)
Jeśli w samym świecie biznesowym (na kartkach i ołówkach) istnieje reguła związana z uczestnikiem procesu (np. tylko zgłaszający może zamknąć swoją reklamację), cała reguła mieszka w agregacie:

```python
class Complaint:
    def close(self, closing_party_id: PartyId) -> None:
        if self._status == ComplaintStatus.CLOSED:
            raise DomainError("Reklamacja jest już zamknięta.")
        if closing_party_id != self._creator_id:
            raise DomainError("Tylko twórca reklamacji może ją zamknąć.")
        self._status = ComplaintStatus.CLOSED
```

#### ✅ Wariant B (ze Slajdów 8–10): Aplikacyjny Model Uprawnień (`Permissions` vs `Users Model` vs `Documents Model`)
Gdy jednak reguła brzmi: *„konto z rolą `ADMIN` albo konto powiązane z właścicielem dokumentu `DOC_OWNER` ma uprawnienie do zamknięcia dokumentu”*, Sławek na **Slajdach 8–10** pokazuje wydzielenie **aplikacyjnego modelu uprawnień (`Permissions`)**:

```mermaid
flowchart LR
    subgraph AppLayer["Warstwa Aplikacyjna"]
        UM["Users Model<br/>(roles: ADMIN, ...)"]
        PERM["Permissions Model<br/>(wnioskuje uprawnienia: ADMIN lub DOC_OWNER)"]
        INT["Application Service / Interactor"]
    end
    subgraph DomainLayer["Warstwa Domenowa"]
        DOC["Documents Model (Complaint)<br/>creator_id, status, close()"]
    end

    UM --> PERM
    DOC -- "creator_id" --> PERM
    PERM -- "can_close() == True" --> INT
    INT -- "complaint.close()" --> DOC
```

```python
# 1. Warstwa aplikacyjna — Model Uprawnień (wnioskowany z Users Model + atrybutu dokumentu)
class DocumentPermissionsPolicy:
    def can_close(self, user: AuthenticatedUser, document_creator_id: PartyId) -> bool:
        is_admin = "ADMIN" in user.roles
        is_owner = (user.party_id == document_creator_id) and ("DOC_OWNER" in user.roles)
        return is_admin or is_owner

# 2. Warstwa aplikacyjna — Interaktor / Use Case
class CloseComplaintUseCase:
    def execute(self, user_id: UserId, complaint_id: ComplaintId) -> None:
        user = self._users_repo.get(user_id)
        complaint = self._complaints_repo.get(complaint_id)

        if not self._permissions_policy.can_close(user, complaint.creator_id):
            raise AccessDeniedApplicationError("Brak uprawnień do zamknięcia reklamacji.")

        complaint.close()  # Czysta operacja domenowa!
        self._complaints_repo.save(complaint)

# 3. Warstwa domenowa — Agregat Dokumentu (nie wie nic o rolach ADMIN ani o kontach User!)
class Complaint:
    def close(self) -> None:
        if self._status == ComplaintStatus.CLOSED:
            raise DomainError("Zamkniętej reklamacji nie można zamknąć ponownie.")
        self._status = ComplaintStatus.CLOSED
```

### 3.3. Dwa dodatkowe przykłady zmiany warstwy abstrakcji z innych domen

1. **Bankowość detaliczna (Preferencje mobilne użytkownika vs `BankAccount.withdraw`):**
   - **Warstwa aplikacyjna (`MobileTransferAppService`):** Operuje pojęciem zalogowanego użytkownika aplikacji mobilnej, odczytuje jego ulubiony skrót odbiorcy (*„Mama”* $\rightarrow$ tłumaczy na numer IBAN), sprawdza dzienny limit kanału mobilnego oraz weryfikuje kod SMS / 2FA.
   - **Warstwa domenowa (`BankAccount`):** Nie ma pojęcia o żadnym „użytkowniku mobilnym”, „Mamie” ani kodach SMS. Metoda `account.withdraw(Money(500))` przyjmuje wyłącznie kwotę i pilnuje twardego niezmiennika rachunku: `balance + debit_limit - amount >= 0`.
2. **E-commerce B2B (Dwa procesy aplikacyjne na tych samych klockach domenowych — Slajd 4):**
   - Jak podkreśla Sławek na **Slajdzie 4**, w warstwie aplikacyjnej możemy mieć dwa osobne komponenty procesowe: **proces samoobsługowy zwykłego klienta** oraz **proces Key Account Managera (managera w firmie)**.
   - Oba procesy używają **tego samego agregatu domenowego `Order` i jego metody `order.confirm(payment_terms, discount_rate)`**, ale układają kroki inaczej i zasilają domenę parametrami z innych źródeł:
     - *Proces klienta:* ładuje zapamiętane w profilu użytkownika domyślne preferencje dostawy/płatności (np. przedpłata, rabat `0%`) i przekazuje je jako parametry do `order.confirm(...)`.
     - *Proces managera:* pozwala managerowi podać ręcznie wynegocjowany termin odroczenia płatności (np. `30 dni`) oraz rabat indywidualny (`12%`) i wywołuje dokładnie ten sam klocek domenowy `order.confirm(...)`.

---

## 4. Deep-Dive #2: Zdarzenia w warstwach, emisja zdarzeń z Domeny BEZ Infrastruktury oraz *Cross-Cutting Concerns* i „zawinięcie warstw w rogalik”

### 4.1. Jak każda warstwa emituje własne zdarzenia (i zasada jednokierunkowej widoczności)
W wykładzie pada ważne zdanie: ***„Generalnie każda warstwa może emitować swoje zdarzenia. Ale nie chcemy, aby zdarzenia z górnej warstwy były znane przez warstwy dolne.”***

| Warstwa | Przykłady zdarzeń własnych warstwy | Kto może je znać i subskrybować? |
| :--- | :--- | :--- |
| **1. Prezentacja (UI)** | `SubmitButtonClicked`, `ModalWindowClosed`, `DateRangeSelected` | Tylko komponenty UI lub warstwa aplikacyjna (tłumacząca kliknięcie na komendę). |
| **2. Aplikacja** | `UserLoggedIn`, `UserPreferencesLoaded`, `UnauthorizedAllocationAttempted` (poczynania użytkownika w aplikacji) | Warstwa aplikacyjna (np. audyt bezpieczeństwa, analityka UX) lub prezentacja — **nigdy Domena!** |
| **3. Domena** | `CapabilitiesAllocated`, `CapabilityReleased`, `ProjectAllocationScheduled` (biznesowe fakty o zmianie stanu) | Sama domena oraz warstwa aplikacyjna (która decyduje, czy i gdzie opublikować je dalej). |
| **4. Infrastruktura** | `DatabaseTransactionCommitted`, `SocketDisconnected`, `UniqueConstraintViolated` | Warstwa infrastruktury lub aplikacyjna (np. retry/rollback). |

### 4.2. Jak technicznie warstwa domenowa emituje zdarzenie BEZ znajomości infrastruktury? (Kod `SmartSchedule`)
Skoro agregat w warstwie domenowej nie może zaimportować brokera wiadomości (Kafki, RabbitMQ) ani nawet obiektu szyny zdarzeń, to w jaki sposób „emituje” zdarzenie?

Spójrzmy na prawdziwy kod z repozytorium `SmartSchedule` (tag `private-events-done`):

#### Krok 1: Agregat domenowy (`ProjectAllocations`) po prostu ZWRACA czysty obiekt zdarzenia
W pliku [`project_allocations.py`](../python/smartschedule/allocation/project_allocations.py) metody zmieniające stan agregatu (`allocate`, `release`, `define_slot`, `add_demands`) nie wywołują żadnego publishera — one **tworzą i zwracają niemutowalny obiekt zdarzenia domenowego** (lub `None`, jeśli reguły biznesowe nie pozwoliły na zmianę stanu):

```python
# smartschedule/allocation/project_allocations.py (CZYSTA DOMENA — zero importów infrastruktury!)
class ProjectAllocations:
    # ...
    def allocate(
        self,
        allocatable_capability_id: AllocatableCapabilityId,
        capability: CapabilitySelector,
        requested_slot: TimeSlot,
        when: datetime,
    ) -> CapabilitiesAllocated | None:
        allocated_capability = AllocatedCapability(
            allocatable_capability_id, capability, requested_slot
        )
        new_allocations = self.allocations.add(allocated_capability)
        if self._nothing_allocated(
            new_allocations
        ) or not self._within_project_time_slot(requested_slot):
            return None
        self.allocations = new_allocations
        return CapabilitiesAllocated(
            allocated_capability_id=allocated_capability.allocated_capability_id.id,
            project_id=self.project_id,
            missing_demands=self.missing_demands(),
            occurred_at=when,
        )

    def define_slot(
        self, time_slot: TimeSlot, when: datetime
    ) -> ProjectAllocationScheduled:
        self.time_slot = time_slot
        return ProjectAllocationScheduled(
            project_id=self.project_id, from_to=time_slot, occurred_at=when
        )
```
*(Alternatywnym wariantem spotykanym w DDD jest odkładanie zdarzeń do wewnętrznej listy `self._domain_events.append(event)` wewnątrz agregatu, skąd warstwa aplikacyjna lub ORM wyciąga je po wywołaniu metody — w obu wariantach domena operuje wyłącznie na czystych obiektach w pamięci!).*

#### Krok 2: Warstwa aplikacyjna (`AllocationFacade`) odbiera zdarzenie i przekazuje je do portu `EventsPublisher`
W pliku [`allocation_facade.py`](../python/smartschedule/allocation/allocation_facade.py) to **fasada aplikacyjna** odbiera zwrócone z agregatu zdarzenie i przekazuje je do wstrzykniętego przez konstruktor interfejsu [`EventsPublisher`](../python/smartschedule/shared/events_publisher.py) (zastosowanie **Dependency Inversion Principle** — port `EventsPublisher(abc.ABC)` jest abstrakcją, a jego konkretna implementacja infrastrukturalna znajduje się na zewnątrz):

```python
# smartschedule/shared/events_publisher.py (Abstrakcyjny Port)
class EventsPublisher(abc.ABC):
    @abc.abstractmethod
    def publish(self, event: PublishedEvent) -> None:
        pass

# smartschedule/allocation/allocation_facade.py (WARSTWA APLIKACYJNA)
class AllocationFacade:
    def __init__(
        self,
        project_allocations_repository: ProjectAllocationsRepository,
        availability_facade: AvailabilityFacade,
        capability_finder: CapabilityFinder,
        event_publisher: EventsPublisher,
    ) -> None:
        self._project_allocations_repository = project_allocations_repository
        self._availability_facade = availability_facade
        self._capability_finder = capability_finder
        self._event_publisher = event_publisher

    def edit_project_dates(
        self, project_id: ProjectAllocationsId, from_to: TimeSlot
    ) -> None:
        allocations = self._project_allocations_repository.get(project_id)
        # 1. Wywołanie czystej metody agregatu, która zwraca obiekt zdarzenia:
        project_dates_set = allocations.define_slot(
            from_to, datetime.now(tz=timezone.utc)
        )
        # 2. Warstwa aplikacyjna publikuje zdarzenie przez wstrzyknięty port:
        if project_dates_set is not None:
            self._event_publisher.publish(project_dates_set)

    def schedule_project_allocations_demands(
        self, project_id: ProjectAllocationsId, demands: Demands
    ) -> None:
        try:
            allocations = self._project_allocations_repository.get(project_id)
        except self._project_allocations_repository.NotFound:
            allocations = ProjectAllocations.empty(project_id)
        _event = allocations.add_demands(demands, datetime.now(tz=timezone.utc))
        # event could be stored in a local store
        # always remember about transactional boundaries
        self._project_allocations_repository.add(allocations)
```
Zwróć uwagę na komentarz w `schedule_project_allocations_demands`: `# event could be stored in a local store / always remember about transactional boundaries` — to bezpośrednie nawiązanie do wzorca **Transactional Outbox**, w którym warstwa aplikacyjna zapisuje zmieniony agregat oraz wyemitowane zdarzenie w tej samej lokalnej transakcji bazodanowej.

### 4.3. Czym są *Cross-Cutting Concerns* i o co chodzi z „zawinięciem warstw w rogalik”?

**Cross-Cutting Concerns (zagadnienia przekrojowe / ortogonalne)** to techniczne aspekty działania systemu, które przecinają wiele warstw i przypadków użycia „w poprzek”:
- zarządzanie transakcjami bazodanowymi (`BEGIN` / `COMMIT` / `ROLLBACK`),
- publikacja zdarzeń i *Transactional Outbox*,
- bezpieczeństwo i autoryzacja,
- logowanie, audyt, metryki i *distributed tracing*.

#### Dlaczego klasyczne 4 poziome warstwy prowadzą do niezręczności koncepcyjnej?
W klasycznym diagramie warstwowym rysowanym od góry do dołu:
`Prezentacja` $\rightarrow$ `Aplikacja` $\rightarrow$ `Domena` $\rightarrow$ `Infrastruktura`
warstwa `Domena` leży bezpośrednio **nad** warstwą `Infrastruktura`. Taki rysunek sugeruje, że:
1. `Domena` zależy od `Infrastruktury` i wywołuje ją w dół (co łamie czystość modelu domenowego),
2. zagadnienia przekrojowe (*Cross-Cutting Concerns*, np. transakcje, repozytoria, szyna zdarzeń) muszą przechodzić z `Aplikacji` do `Infrastruktury` **poprzez środek `Domeny`** albo obok niej w niejasny sposób.

#### Rozwiązanie: „Zawinięcie warstw w rogalik” (Hexagonal / Ports & Adapters / Onion / Clean Architecture)
Jeśli chwycimy dolną warstwę `Infrastruktura` i **zawiniemy układ jak w rogalik**, przenosząc `Infrastrukturę` na zewnętrzny pierścień obok `Prezentacji`, otrzymujemy architekturę pierścieniową (**Ports & Adapters / Hexagonal**, **Onion Architecture**, **Clean Architecture**):

```mermaid
flowchart TB
    subgraph Classic["1. Klasyczne ujęcie warstwowe (niezręczność koncepcyjna)"]
        direction TB
        P1["Prezentacja (UI / REST)"] --> A1["Warstwa Aplikacyjna"]
        A1 --> D1["Warstwa Domenowa"]
        D1 -. "Sugeruje, że Domena woła Infrastrukturę w dół!" .-> I1["Infrastruktura (DB, Broker, ORM)"]
    end

    subgraph Croissant["2. 'Zawinięcie w rogalik' (Hexagonal / Onion / Clean Architecture)"]
        direction TB
        subgraph OuterRing["Zewnętrzny pierścień (Adaptery)"]
            P2["Prezentacja<br/>(Primary / Driving Adapters)"]
            I2["Infrastruktura<br/>(Secondary / Driven Adapters:<br/>SQLAlchemyRepo, KafkaPublisher)"]
        end
        subgraph AppRing["Pierścień Aplikacyjny (Use Cases + Porty + Cross-Cutting Concerns)"]
            A2["Warstwa Aplikacyjna (AllocationFacade)<br/>+ Porty (Repository, EventsPublisher)<br/>+ Transakcje / Uprawnienia"]
        end
        subgraph CoreRing["Centrum (Czyste Jądro)"]
            D2["Warstwa Domenowa<br/>(ProjectAllocations — zero zależności zewnętrznych!)"]
        end

        P2 -- "wywołuje" --> A2
        I2 -- "implementuje porty (DIP)" --> A2
        A2 -- "orkiestruje i wywołuje" --> D2
    end
```

**Dlaczego Sławek wspomina o programistach Javy i paradygmacie aspektowym (AOP)?**
- W świecie **Javy (Spring)** bardzo popularny jest **paradygmat aspektowy (AOP — Aspect-Oriented Programming)**: programista stawia adnotację `@Transactional` albo `@Secured`, a framework za pomocą dynamicznych proxy w runtime „magicznie” oplata wywołania metod transakcją, logowaniem czy publikacją zdarzeń. Przez to programiści Javy często nie odczuwają bólu płaskiego rysunku warstwowego, bo AOP ukrywa przed nimi te ortogonalne płaszczyzny techniczne.
- W **innych językach i ekosystemach (np. w Pythonie, Go czy przy czystej kompozycji obiektowej)**, gdzie transakcje, repozytoria i publikację zdarzeń trzeba zaimplementować i połączyć **explicite** w kodzie warstwy aplikacyjnej, układ z **pierścieniami (rogalik / cebulka)** pokazuje architekturę bez żadnych niedomówień: `Prezentacja` i `Infrastruktura` są na zewnątrz, `Aplikacja` spina je portami i obsługuje *Cross-Cutting Concerns*, a w środku leży nieskażona `Domena`.

---

## 5. Od modelu procesu do sesji taktycznej z ekspertem dziedzinowym (Slajdy 13–26)

### 5.1. Jak wykryć rywalizację o zasoby na modelu procesu?
1. Cofamy się do **Event Stormingu procesowego** i nakładamy **heurystykę głównych pytań** (znaną z `M05L03`).
2. Zauważamy, że na odpowiedź na jedno kluczowe pytanie (np. *„Czy zasób jest dostępny?”*) wpływa **wiele zmian stanu (zdarzeń)** wywoływanych przez **różne komendy** (np. blokada zasobu oraz wycofanie zasobu).
3. Zadajemy pytanie: ***„Czy logika procesu pozwala, aby te komendy były wysyłane do systemu równolegle?”*** — jeśli tak, mamy przed sobą problem rywalizacji o zasoby.
4. Na poziomie procesowym zbieraliśmy jednak wyłącznie *reguły procesowe* (zakładając, że uczestnicy warsztatu Big Picture / Process Level nie znają wszystkich detali). Aby odkryć **reguły domenowe (niezmienniki agregatu)**, musimy zejść na poziom taktyczny (**Design Level Event Storming**).

### 5.2. Trzy poziomy odpowiedzialności w organizacji (Slajdy 18–19)
Kogo zapraszamy na krótkie, zwołane *ad hoc* spotkanie taktyczne dla konkretnego kontekstu?
- **Przedsiębiorcy:** mają wizję i wyznaczają cele.
- **Management:** wiedzą, jakie są cele, jakie są etapy dojścia do nich i jak te cele rozliczać.
- **Eksperci dziedzinowi:** wiedzą, **jak coś zrobić w praktyce** (*„pieką pączki, spawają rury, piszą kod, wystawiają faktury, sterują prętami reaktora atomowego”*).

Na sesję taktyczną zapraszamy **eksperta dziedzinowego** (zwykle 1 osobę, rzadziej 2 lub 3). Zaczynamy od pokazania mapy kontekstów (szerszy obrazek), po czym skupiamy się na jednym wybranym modelu — i zawsze dopasowujemy słownictwo do eksperta, jeśli zakwestionuje nasze wstępne nazwy.

### 5.3. Technika wydobywania reguł parami zdarzeń (żółte karteczki)
Gdy zapytamy eksperta wprost: *„Jakie są reguły przy blokowaniu zasobu?”*, ekspert może powiedzieć *„Nie wiem”* albo rzucić ogólnik: *„Możemy zablokować zasób, jeżeli jest blokowalny”* (eksperci mają taki sam rozkład deficytów komunikacyjnych na krzywej Gaussa jak programiści!).

**Jak to przełamać? Pytamy o pary zdarzeń:**
> ***„Czy zdarzenie $X$ może się wydarzyć, jeżeli wcześniej zaszło ono samo lub inne zdarzenie $Y$?”***

Na przykładzie uproszczonego kontekstu `Availability`:
1. *„Czy możemy zablokować zasób, jeżeli już wcześniej został zablokowany przez kogoś innego?”* $\rightarrow$ **Nie.** (Powstaje żółta karteczka z regułą: `nie zablokowany przez kogoś innego`).
2. *„Czy możemy zablokować zasób, jeżeli wcześniej został wycofany?”* $\rightarrow$ **Nie.** (Żółta karteczka: `nie wycofany`).
3. *„Czy można odblokować zasób, jeżeli wcześniej został wycofany?”* $\rightarrow$ **Nie.** (Żółta karteczka).
4. *„Czy można wycofać zasób, jeżeli wcześniej został już przez kogoś zablokowany?”* $\rightarrow$ **Tak!**
   - Dopytujemy: *„Czy warto kogoś o tym powiadomić?”* $\rightarrow$ *„No tak, to będzie niezła imba!”*
   - Dopytujemy o nazwę z *Ubiquitous Language*: *„Jak nazywacie taką sytuację oficjalnie?”* $\rightarrow$ **„Szczególne wywłaszczenie”** (w kodzie `SmartSchedule` odpowiada temu zdarzenie **`ResourceTakenOver`** z *Published Language*!).

> [!TIP]
> **Protip implementacyjny z wykładu:** Żółte karteczki z regułami z Design Level Event Stormingu to gotowe, doskonałe nazwy dla **prywatnych metod boolowskich wewnątrz agregatu** (np. `_nothing_allocated()`, `_within_project_time_slot()`).

### 5.4. Jak pytać eksperta o granicę transakcji bez technicznego żargonu?
Każdą regułę zapisujemy na osobnej żółtej karteczce, ponieważ w kolejnym kroku musimy ustalić, **które reguły muszą być sprawdzane w jednej spójnej transakcji** (co wyznaczy granicę agregatu).

- ❌ **Nie pytaj o „atomowość” ani „transakcje”:** *„Dla normalnego człowieka atomowe to są bomby, a transakcje są w banku.”*
- ❌ **Nie pytaj ogólnikowo: *„Czy coś złego by się stało, gdybyśmy sprawdzili te reguły osobno?”*** — osoba nietechniczna z asekuracji odpowie: *„Tak, stanie się coś złego!”* (żeby programiści nie zrobili na 30% i żeby w razie awarii nie było na nią).
- ✅ **Pytaj o konkretny biznesowy skutek sprawdzenia warunku „nieco później” (i facylituj przeplot):**
  - *„Gdybyśmy w trakcie blokowania sprawdzili **nieco później**, czy zasób nie został wycofany z puli, mogłoby się zdarzyć, że wycofany zasób zostanie zablokowany na rzecz jakiegoś uczestnika. Czy to jest dla was OK?”* $\rightarrow$ **„Absolutnie nie!”**
  - *„A gdybyśmy sprawdzili **nieco później**, czy zasób nie jest już zablokowany, skutek mógłby być taki, że kilku uczestników zablokuje ten sam zasób. Czy to jest dla was OK?”* $\rightarrow$ **„Nie!”**

**Wniosek:** Reguły `nie zablokowany przez kogoś innego` oraz `nie wycofany` muszą być sprawdzane w jednej spójnej transakcji, a wszystkie zdarzenia (zmiany stanu), które na nie wpływają, tworzą **jedną spójną jednostkę zmiany — Agregat**.

---

## 6. Część warsztatowa (Demo `SmartSchedule`): Narodziny agregatów `Project Allocations` i `Resource Availability`

W rozmowie Kacpra i Melchiora autorzy przeprowadzają tę samą procedurę dla modułu `Allocation`:

### 6.1. Dlaczego komendy `schedule demands` i `define slot` dają to samo zdarzenie `ProjectAllocationScheduled`?
- Po pierwsze: dobrze przeprowadzony Event Storming nie tworzy zdarzeń będących mechaniczną parafrazą każdej komendy.
- Po drugie: tworząc lub edytując alokacje projektowe, ogłaszamy światu fakt, że dany projekt potrzebuje określonych zasobów w określonym oknie czasu (`ProjectAllocationScheduled`). Niezależnie od tego, czy użytkownik z poziomu bardziej specyficznego API/UI wywoła komendę zmieniającą wymagania (`schedule demands`), czy komendę zmieniającą ramy czasowe (`define slot`), skutkiem biznesowym może być to samo zdarzenie z zaktualizowanymi parametrami.

### 6.2. Wyłanianie jednostki spójności `Project Allocations`
1. **Para `allocate` i `release`:** Zadajemy pytanie o chronologię zdarzeń: *„Czy komenda `release` (prowadząca do zdarzenia `CapabilityReleased`) może się udać, jeśli wcześniej nie zaszło `CapabilitiesAllocated`?”* $\rightarrow$ Nie, zasób **musi być wcześniej zaalokowany** (`must be allocated`), aby dało się go zwolnić. Z kolei przy `allocate` zasób nie może być już zaalokowany w tym projekcie. Obie komendy i oba zdarzenia dotykają tych samych reguł, więc lądują w jednej jednostce spójności.
2. **Dodanie `define slot`:** Na regułę sprawdzającą przy alokacji, czy żądany czas mieści się w zdefiniowanym slocie projektu (`_within_project_time_slot`), wpływa komenda `define slot`. Z badania atrybutów jakościowych wiemy, że zmiana ram czasowych całego przedsięwzięcia zdarza się **bardzo rzadko**, więc włączenie `define slot` do tego samego agregatu nie obniży wydajności ani skalowalności.
3. **Pragmatyczne włączenie `schedule demands` vs odrzucenie `Cashflow` i opisu:**
   - Gdy patrzymy wyłącznie na 3 powyższe reguły, komenda `schedule demands` (dodanie wymagań projektu) na żadną z nich nie wpływa!
   - Jednak moduł `Allocation` musi odpowiadać na kluczowe pytanie biznesowe: ***„Kogo/czego brakuje jeszcze w projekcie, aby spełnić wszystkie wymagania (`missing_demands`)?”*** Odpowiedź na to pytanie jest złożeniem tego, **co jest potrzebne (`demands`)**, i tego, **kto już jest przypisany (`allocations`)**.
   - Gdybyśmy wyrzucili `schedule demands` poza agregat `ProjectAllocations`, odpowiedź na pytanie o braki wymagałaby sięgania do dwóch różnych modeli. Ponieważ edycja wymagań również nie dzieje się ekstremalnie często, **pragmatycznie włączamy `demands` do agregatu `ProjectAllocations`** (zawsze można je wydzielić w przyszłości, gdyby pomiary wykazały problem ze skalowalnością).
   - **Dlaczego NIE włączamy tam `Cashflow` ani opisu projektu?** Bo ani `Cashflow` (notatka z wydatków i przychodów), ani opis projektu (często zmieniana i potencjalnie duża notatka tekstowa) nie wpływają na żadne reguły alokacji ani nie pomagają odpowiedzieć na pytanie o brakujące zasoby!

### 6.3. Jak wcześniejsza analiza strategiczna uchroniła przed potworkiem „Alokacjo-dostępność”
Przy alokacji zasobu do projektu istnieje jeszcze czwarta, fundamentalna reguła: ***„Zasób musi być dostępny w tym czasie”***.

```mermaid
flowchart TB
    subgraph BadWithoutStrategic["❌ Bez analizy strategicznej (ślepe podążanie za regułami)"]
        MONSTER["Gigantyczny agregat 'Alokacjo-dostępność'<br/>(lub 'Projekt' / 'Pracownik' połykający całą dostępność)<br/>Łączy reguły projektowe z regułami blokad wszystkich zasobów"]
    end

    subgraph GoodWithStrategic["✅ Z analizą strategiczną i archetypami (SmartSchedule)"]
        AF["Warstwa aplikacyjna: AllocationFacade.allocate_to_project()"]
        RA["Agregat 1: ResourceAvailability<br/>(Moduł Capability: Availability)<br/>Broni spójności blokad i wycofań zasobu"]
        PA["Agregat 2: ProjectAllocations<br/>(Moduł Product: Allocation)<br/>Broni spójności przypisań, slotu projektu i missing_demands"]

        AF -- "1. Sprawdź i zablokuj: availability_facade.block(...)" --> RA
        AF -- "2. Zaalokuj w projekcie: allocations.allocate(...)" --> PA
    end
```

- **Gdybyśmy nie wykonali wcześniej analizy strategicznej** (heurystyk z Modułu 05 i mapowania z Modułu 06) i nie wiedzieli, że istnieje osobny generyczny model `Availability`, to idąc mechanicznie tropem *„co wpływa na regułę dostępności przy alokacji?”*, **wciągnęlibyśmy wszystkie komendy i zdarzenia dostępności do jednego gigantycznego agregatu** (*„Alokacjo-dostępność”*, albo agregat *Projektu* / *Pracownika*, który jako pierwszy zawłaszczyłby odpowiedzialność za dostępność!).
- **Dzięki analizie strategicznej** wiemy, że są to **dwa osobne modele i dwa osobne agregaty** (`ProjectAllocations` oraz `ResourceAvailability`), które czasami są używane razem, a czasami zupełnie osobno (bo z `Availability` rozmawiają też inne moduły w innych sprawach).
- Reguła *„czy zasób jest dostępny?”* wychodzi więc **poza agregat `ProjectAllocations`** do wyższej warstwy aplikacyjnej w module `Allocation` ([`AllocationFacade.allocate_to_project`](../python/smartschedule/allocation/allocation_facade.py#L376-L401)), która najpierw blokuje zasób w module *capability* (`self._availability_facade.block(...)`), a po sukcesie wywołuje `allocations.allocate(...)`.

---

## 7. Plan B: Analiza rzeczowników (Podejście Bottom-Up, Slajdy 28–31)

Dotychczasowe podejście (**Top-Down**) prowadziło od mapowania procesów (zmian stanu), przez grupowanie ich w konteksty, aż do wyłaniania agregatów wokół zachowań i niezmienników. Jeśli jednak w danym obszarze biznesowym **nie masz możliwości przeprowadzenia analizy behawioralnej**, możesz zastosować awaryjne podejście **Bottom-Up oparte na analizie rzeczowników**:

1. **Wypisz wszystkie rzeczowniki na płasko (ZAKAZ grupowania na starcie!):**
   - Nie wolno na starcie układać rzeczowników w nadrzędne hierarchie ani struktury (np. *Projekt zawiera Etapy, Etap zawiera Zasoby*), ponieważ można się w ten sposób drastycznie pomylić co do rzeczywistych granic klas i agregatów. Na początku każdy rzeczownik ma dokładnie taki sam poziom ważności.
2. **Dodaj reguły i połącz je z rzeczownikami:**
   - Dopisz reguły biznesowe i połącz każdą regułę z rzeczownikami, których ona dotyczy.
3. **Wyznacz klastry spójności (granice agregatów):**
   - Tak jak wcześniej, ustal z ekspertem (bez używania słowa „atomowo”!), które reguły muszą być spójne natychmiastowo. Wyłonią się z tego klastry spójności, czyli granice agregatów.
4. **Rozstrzygnij konflikty dla rzeczowników uwikłanych w kilka klastrów:**
   - Jeśli dany rzeczownik bierze udział w regułach należących do kilku różnych agregatów, **o jego przynależności do konkretnego agregatu decyduje to, który agregat będzie ZMIENIAŁ te dane** (pozostałe mogą je jedynie odczytywać lub trzymać referencję po ID).

---

## 8. Pigułka powtórkowa (7 kluczowych pytań i odpowiedzi)

1. **Na czym polega główny błąd neofitów DDD w kontekście agregatów oraz czym różni się odpowiedź na komendę w klasie „Rywalizacja o zasoby” od klasy „Transformacja”?**
   - **Odpowiedź:** Neofici DDD nadużywają agregatów w klasach problemów innych niż konkurencyjna zmiana stanu modelu domenowego (rywalizacja o zasoby). W rywalizacji o zasoby komenda pobiera stan z bazy, modyfikuje go zgodnie z niezmiennikami i zapisuje z powrotem (ponieważ zmieniony stan wpływa na kolejne lub równoległe komendy), ale **nie zwraca danych domenowych** w odpowiedzi (może zwrócić jedynie wynik operacji / status / ID, w przeciwieństwie do transformacji zwracającej przeliczone dane).

2. **Jakie są dwa fundamentalne rodzaje reguł badających zmiany stanu w rywalizacji o zasoby i jak reprezentujemy stan w każdym z nich?**
   - **Odpowiedź:** Pierwszy rodzaj to **reguły oparte na wartościach danych** (np. zmiana salda `balance` nie może przekroczyć limitu debetowego `debitLimit`). Drugi rodzaj to **reguły dotyczące chronologii następstwa zdarzeń** (np. zamkniętego projektu nie można wystartować ani edytować; zwolnić można tylko zasób wcześniej zaalokowany) — stan odzwierciedlający ostatnie zdarzenie reprezentujemy zwykle przez **statusy**, a gdy musimy pamiętać pełną historię wszystkich zdarzeń, stosujemy **Event Sourcing**.

3. **Jak za pomocą testu „kartki, ołówka i telefonu” odróżnić regułę domenową od aplikacyjnej i jak należy zamodelować uprawnienia typu `ADMIN` / `DOC_OWNER` przy zamykaniu dokumentu?**
   - **Odpowiedź:** Wyobrażamy sobie biznes działający wyłącznie na papierowych kartkach, ołówkach i telefonach — reguły, które zostają (np. *twórca reklamacji może ją zamknąć*), są domenowe, a te, które znikają (np. *użytkownik z rolą X w systemie*), są aplikacyjne. Samo pojęcie „użytkownika” i jego ról jest pojęciem aplikacyjnym: zamiast rozcinać regułę w agregacie na `if ADMIN: force_close()`, tworzymy w warstwie aplikacyjnej **Model Uprawnień (`Permissions`)**, który wnioskuje uprawnienia z `Users Model` oraz atrybutu `creator_id` dokumentu i weryfikuje je w interaktorze przed wywołaniem czystej metody domenowej `complaint.close()`.

4. **W jaki sposób warstwa domenowa w `SmartSchedule` emituje zdarzenia domenowe bez dostępu do infrastruktury i czym zajmują się przy tym *Cross-Cutting Concerns* po „zawinięciu warstw w rogalik”?**
   - **Odpowiedź:** Metody agregatu `ProjectAllocations` (`allocate`, `release`, `define_slot`, `add_demands`) nie importują żadnej infrastruktury, lecz **zwracają czyste obiekty zdarzeń domenowych** (np. `CapabilitiesAllocated | None`), które odbiera warstwa aplikacyjna (`AllocationFacade`) i przekazuje do wstrzykniętego portu `EventsPublisher` (DIP) lub zapisuje w ramach transakcji (*Transactional Outbox*). „Zawinięcie warstw w rogalik” (wyniesienie `Infrastruktury` na zewnętrzny pierścień obok `Prezentacji` wokół jądra `Aplikacja -> Domena`, czyli *Hexagonal / Onion / Clean Architecture*) eliminuje niezręczność płaskich warstw sugerujących, że domena leży nad infrastrukturą, i pozwala jawnie obsłużyć zagadnienia przekrojowe (*Cross-Cutting Concerns*: transakcje, publikację zdarzeń, bezpieczeństwo) w pierścieniu aplikacyjnym — co w Javie bywa ukrywane przez paradygmat aspektowy (AOP, np. `@Transactional`), a w językach takich jak Python jest implementowane explicite.

5. **Jakimi dwoma pytaniami facylitującymi wydobywamy od eksperta dziedzinowego reguły domenowe oraz granice spójności transakcyjnej (agregatu) podczas sesji taktycznej?**
   - **Odpowiedź:** Reguły wydobywamy pytając o **pary zdarzeń**: *„Czy zdarzenie $X$ może zajść, jeśli wcześniej zaszło ono samo lub inne zdarzenie $Y$?”* (odpowiedzi zapisujemy na osobnych żółtych karteczkach, które stają się świetnymi nazwami prywatnych metod boolowskich w agregacie). Granicę transakcji badamy bez technicznego żargonu („atomowe to są bomby, a transakcje są w banku”) i bez ogólnikowego pytania *„czy coś złego się stanie, gdy sprawdzimy osobno?”*, pytając o **konkretny biznesowy skutek sprawdzenia warunku „nieco później”** (np. *„Gdybyśmy nieco później sprawdzili, czy zasób nie jest wycofany, to wycofany zasób mógłby zostać zablokowany dla uczestnika — czy to jest dla was OK?”*).

6. **Dlaczego w `SmartSchedule` włączyliśmy komendę `schedule demands` do agregatu `ProjectAllocations` (mimo że nie wpływa na reguły alokacji), odrzuciliśmy `Cashflow` i opis, a sprawdzanie dostępności wydzieliliśmy do osobnego agregatu `ResourceAvailability`?**
   - **Odpowiedź:** `schedule demands` włączyliśmy pragmatycznie, ponieważ moduł musi odpowiadać na główne pytanie *„Kogo/czego brakuje w projekcie (`missing_demands`)?”* (złożenie `demands` i `allocations` z jednego modelu zamiast dwóch przy rzadkiej zmianie wymagań), podczas gdy `Cashflow` i opis projektu są zwykłymi notatkami niewnoszącymi nic do tego pytania ani reguł. Z kolei sprawdzanie dostępności należy do osobnego agregatu `ResourceAvailability` (wykrytego dzięki wcześniejszej analizie strategicznej i archetypom), a koordynacją obu agregatów (`availability_facade.block` $\rightarrow$ `allocations.allocate`) zajmuje się warstwa aplikacyjna w `AllocationFacade` — co uchroniło nas przed stworzeniem monolitycznego potworka „Alokacjo-dostępność”.

7. **Jak przebiega procedura awaryjna (Plan B) odkrywania granic agregatów za pomocą analizy rzeczowników (Bottom-Up), gdy analiza behawioralna nie jest możliwa?**
   - **Odpowiedź:** 1) Wypisujemy wszystkie rzeczowniki na **tym samym poziomie ważności** (z bezwzględnym zakazem grupowania ich na starcie w nadrzędne struktury/hierarchie), 2) dopisujemy reguły i łączymy je z rzeczownikami, 3) pytamy biznes o spójność natychmiastową reguł (bez słowa „atomowo”), wyznaczając klastry spójności (agregaty), 4) jeśli rzeczownik bierze udział w kilku klastrach reguł, przypisujemy go do tego agregatu, który **zmienia (modyfikuje)** te dane.
