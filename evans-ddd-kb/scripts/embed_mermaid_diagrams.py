#!/usr/bin/env python3
"""
Idempotently embeds clean, LLM-native Mermaid diagrams into L3 `source/*.md` files
at key navigation maps and architectural figures from Evans (2003).
Preserves 100% of original prose and `<!-- p. XX -->` page anchors.
"""

from __future__ import annotations
import re
from pathlib import Path

SOURCE_DIR = Path("/home/user/Pulpit/My/DDD/evans-ddd-kb/source")

# Mapping: (filename, anchor_substring) -> mermaid_code_body
DIAGRAMS: list[tuple[str, str, str]] = [
    (
        "ch01-crunching-knowledge.md",
        "`(fig-1-7)`",
        """flowchart LR
    PinA["Component A: Pin"] --> NetX["Net: X (Conducting Path)"]
    PinB["Component B: Pin"] --> NetX
    NetX --> Rule["Design Rule (Max Delay / Topology)"]
    Probe["Probe Simulation"] -->|"propagates hops across"| NetX""",
    ),
    (
        "ch02-communication-and-language.md",
        "`(fig-2-2)`",
        """flowchart LR
    Cargo["Cargo"] -->|"satisfies"| RouteSpec["Route Specification (origin, dest, deadline)"]
    RoutingService["Routing Service"] -->|"finds Itinerary for"| RouteSpec
    RoutingService -->|"returns"| Itinerary["Itinerary (ordered Legs)"]
    Cargo -->|"assigned"| Itinerary""",
    ),
    (
        "ch03-binding-model-and-implementation.md",
        "`(fig-3-2)`",
        """flowchart TD
    subgraph Split["Deadly Divide (Anti-Pattern)"]
        AM["Analysis Model (Business Only)"] -.->|"broken translation"| DM["Design Model (Code Only)"]
    end
    subgraph Unified["MODEL-DRIVEN DESIGN"]
        MDM["Single Domain Model (Analysis + Code in Ubiquitous Language)"]
    end""",
    ),
    (
        "ch04-isolating-the-domain.md",
        "### Navigation Map of the Language of MODEL-DRIVEN DESIGN",
        """flowchart LR
    MDD["MODEL-DRIVEN DESIGN"] -->|"mutually exclusive with"| SmartUI["SMART UI"]
    MDD -->|"isolate domain with"| Layered["LAYERED ARCHITECTURE"]
    MDD -->|"express model with"| Entities["ENTITIES"]
    MDD -->|"express model with"| VOs["VALUE OBJECTS"]
    MDD -->|"express model with"| Services["SERVICES"]
    Entities -->|"act as root of / encapsulate with"| Aggregates["AGGREGATES"]
    VOs -->|"encapsulate with"| Aggregates
    Aggregates -->|"access with"| Repos["REPOSITORIES"]
    Aggregates -->|"encapsulate creation with"| Factories["FACTORIES"]
    Entities -->|"encapsulate creation with"| Factories
    VOs -->|"encapsulate creation with"| Factories""",
    ),
    (
        "ch04-isolating-the-domain.md",
        "## LAYERED ARCHITECTURE",
        """flowchart TD
    UI["User Interface / Presentation Layer"] --> App["Application Layer (Thin task coordination, no business rules)"]
    UI --> Domain["Domain / Model Layer (Entities, Value Objects, Services, Aggregates)"]
    UI --> Infra["Infrastructure Layer (Persistence, Messaging, Technical Adapters)"]
    App --> Domain
    App --> Infra
    Domain --> Infra""",
    ),
    (
        "ch06-lifecycle-of-domain-object.md",
        "`(fig-6-1)`",
        """stateDiagram-v2
    [*] --> ActiveMemory: create via FACTORY / constructor
    ActiveMemory --> ActiveMemory: modify (enforce AGGREGATE invariants)
    ActiveMemory --> StoredDB: store via REPOSITORY
    StoredDB --> ActiveMemory: reconstitute via REPOSITORY + FACTORY
    ActiveMemory --> ArchivedOrDeleted: archive / remove via REPOSITORY
    StoredDB --> ArchivedOrDeleted: delete
    ArchivedOrDeleted --> [*]""",
    ),
    (
        "ch06-lifecycle-of-domain-object.md",
        "`(fig-6-2)`",
        """flowchart LR
    Customer["Customer (External Object)"] -->|"allowed reference to Root"| Car
    subgraph CarAgg["Car AGGREGATE Boundary"]
        Car["Car (Aggregate Root - Global ID: VIN)"] -->|"4"| Wheel["Wheel / Position (Local ID)"]
        Wheel --> Tire["Tire (Internal Entity - Local ID)"]
    end
    Car -->|"references separate Root"| Engine["Engine (Aggregate Root - Serial Number)"]
    Customer -.->|"FORBIDDEN external reference"| Tire""",
    ),
    (
        "ch07-cargo-shipping-example.md",
        "`(fig-7-2)`",
        """flowchart LR
    Cargo["Cargo"] -->|"* role"| Customer["Customer"]
    Cargo -->|"1 goal"| DelSpec["Delivery Specification (Value Object)"]
    DelSpec -->|"destination"| Location["Location"]
    Cargo <-->|"1"| DelHist["Delivery History"]
    HandlingEvent["Handling Event"] -->|"1 handled"| Cargo
    HandlingEvent -->|"0..1"| CarrierMov["Carrier Movement"]
    CarrierMov -->|"from / to"| Location""",
    ),
    (
        "ch07-cargo-shipping-example.md",
        "`(fig-7-3)`",
        """flowchart TB
    subgraph CargoAgg["Cargo AGGREGATE"]
        CargoRoot["Cargo (Aggregate Root - Tracking ID)"]
        DelHistInt["Delivery History (Internal Entity)"]
        DelSpecVO["Delivery Specification (Value Object)"]
        CargoRoot --- DelHistInt
        CargoRoot --- DelSpecVO
    end
    subgraph EventAgg["Handling Event AGGREGATE (Low-Contention Write)"]
        HE["Handling Event (Aggregate Root)"]
    end
    CustRoot["Customer (Aggregate Root)"]
    LocRoot["Location (Aggregate Root)"]
    CMRoot["Carrier Movement (Aggregate Root)"]
    CargoRoot --> CustRoot
    DelSpecVO --> LocRoot
    HE --> CargoRoot
    HE --> CMRoot
    CMRoot --> LocRoot""",
    ),
    (
        "ch07-cargo-shipping-example.md",
        "`(fig-7-4)`",
        """flowchart LR
    CargoRepo["Cargo Repository"] -->|"finds"| Cargo["Cargo Root"]
    CustRepo["Customer Repository"] -->|"finds"| Customer["Customer Root"]
    LocRepo["Location Repository"] -->|"finds"| Location["Location Root"]
    CMRepo["Carrier Movement Repository"] -->|"finds"| CM["Carrier Movement Root"]
    HERepo["Handling Event Repository (or query for Cargo)"] -->|"finds"| HE["Handling Event Root"]""",
    ),
    (
        "ch08-breakthrough.md",
        "`(fig-8-7)`",
        """classDiagram
    class SharePie {
        +prorate(Decimal) SharePie
        +transfer(Company, Company, Decimal) SharePie
    }
    class Share {
        +Company owner
        +Decimal amount
    }
    class PercentPie {
        <<sum of Share.amount == 1.0>>
    }
    class AmountPie {
        +plus(AmountPie) AmountPie
        +minus(AmountPie) AmountPie
    }
    SharePie *-- "*" Share
    SharePie <|-- PercentPie
    SharePie <|-- AmountPie""",
    ),
    (
        "ch09-making-implicit-concepts-explicit.md",
        "`(fig-9-2)`",
        """flowchart LR
    Cargo["Cargo (origin, destination)"] --> RoutingSvc["Routing Service"]
    RoutingSvc -->|"produces explicit VO"| Itinerary["Itinerary"]
    Itinerary -->|"1..* ordered"| Leg["Leg (vesselVoyageId, loadPort, loadTime, unloadPort, unloadTime)"]""",
    ),
    (
        "ch09-making-implicit-concepts-explicit.md",
        "`(fig-9-14)`",
        """classDiagram
    class InvoiceSpecification {
        <<interface>>
        +isSatisfiedBy(Invoice) boolean
    }
    class DelinquentInvoiceSpecification {
        -Date currentDate
        +isSatisfiedBy(Invoice) boolean
    }
    class Invoice {
        +dueDate() Date
        +gracePeriod() int
    }
    InvoiceSpecification <|.. DelinquentInvoiceSpecification
    DelinquentInvoiceSpecification ..> Invoice : evaluates""",
    ),
    (
        "ch10-supple-design.md",
        "`(fig-10-4)`",
        """classDiagram
    class Paint {
        -double volume
        -PigmentColor color
        +mixIn(Paint other) void
    }
    class PigmentColor {
        <<Value Object - Immutable>>
        -int red
        -int yellow
        -int blue
        +mixedWith(PigmentColor other, double ratio) PigmentColor
    }
    Paint --> "1" PigmentColor : delegates pure math to""",
    ),
    (
        "ch10-supple-design.md",
        "`(fig-10-17)`",
        """flowchart LR
    subgraph Before["Before: Passive Share Map"]
        Loan1["Loan"] -->|"* owner"| Share1["Share"]
    end
    subgraph After["After: Explicit SharePie Concept"]
        Loan2["Loan"] -->|"1"| Pie["SharePie (Immutable Value Object: plus, minus, prorated)"]
        Pie -->|"* owner"| Share2["Share"]
    end""",
    ),
    (
        "ch14-maintaining-model-integrity.md",
        "### Navigation Map for Model Integrity Patterns",
        """flowchart TD
    BC["BOUNDED CONTEXT"] -->|"keep unified inside via"| CI["CONTINUOUS INTEGRATION"]
    BC -->|"assess & overview with"| CM["CONTEXT MAP"]
    CM -->|"overlap tightly"| SK["SHARED KERNEL"]
    CM -->|"upstream/downstream"| CS["CUSTOMER/SUPPLIER TEAMS"]
    CM -->|"unilateral adoption"| Conf["CONFORMIST"]
    CM -->|"defensive translation"| ACL["ANTICORRUPTION LAYER"]
    CM -->|"public protocol"| OHS["OPEN HOST SERVICE"]
    OHS -->|"interchange format"| PL["PUBLISHED LANGUAGE"]
    ACL -->|"can translate via"| PL
    CM -->|"decouple completely"| SW["SEPARATE WAYS"]""",
    ),
    (
        "ch14-maintaining-model-integrity.md",
        "`(fig-14-7)`",
        """flowchart LR
    subgraph YourSub["Your Subsystem (Clean Domain Model)"]
        EC["Expressive Domain Classes"]
    end
    subgraph ACLLayer["ANTICORRUPTION LAYER"]
        SvcA["Domain Service Interface"] --> AdpA["Adapter"]
        AdpA <--> Tr1["Translator (Model A <-> Model B)"]
        AdpA --> Facade["Facade (Simplified Legacy View)"]
    end
    subgraph LegacySub["Other / Legacy Subsystem"]
        Messy["Complicated Interface & Messy Classes"]
    end
    EC --> SvcA
    Facade --> Messy""",
    ),
    (
        "ch15-distillation.md",
        "### Navigation Map for Strategic Distillation",
        """flowchart TD
    Core["CORE DOMAIN"] -->|"communicate value via"| DVS["DOMAIN VISION STATEMENT"]
    Core -->|"mark lightly via"| HC["HIGHLIGHTED CORE"]
    Core -->|"isolate physically into"| SC["SEGREGATED CORE"]
    SC -->|"decouple dense interactions via"| AC["ABSTRACT CORE"]
    Core -->|"strip supporting models into"| GS["GENERIC SUBDOMAINS"]
    Core -->|"extract pure 'how' algorithms into"| CM["COHESIVE MECHANISMS"]""",
    ),
    (
        "ch16-large-scale-structure.md",
        "`(fig-16-3)`",
        """flowchart TD
    DS["Decision Support Layer (Routing Service, HazMat Policy)"] -->|"depends on"| Ops["Operations Layer (Cargo, Route Specification, Itinerary)"]
    Ops -->|"depends on"| Cap["Capability Layer (Transit Leg, Vessel Voyage Schedule)"]""",
    ),
    (
        "ch16-large-scale-structure.md",
        "`(fig-16-14)`",
        """flowchart TD
    subgraph KL["KNOWLEDGE LEVEL (Customizable Meta-Rules)"]
        ET["Employee Type (jobTitle, allowed reglas)"] --> PT["Payroll Type"]
        ET --> RPT["Retirement Plan Type"]
    end
    subgraph OL["OPERATIONAL LEVEL (Concrete Instances)"]
        Emp["Employee (tom, mary, jack)"] -->|"governed by"| ET
        Emp --> Plan["Retirement Plan"]
    end""",
    ),
]


def main():
    embedded = 0
    for fname, anchor, mcode in DIAGRAMS:
        fpath = SOURCE_DIR / fname
        text = fpath.read_text(encoding="utf-8")
        block = f"\n\n```mermaid\n{mcode.strip()}\n```"
        if mcode.strip().splitlines()[1].strip() in text:
            # Already embedded
            embedded += 1
            continue
        idx = text.find(anchor)
        if idx == -1:
            raise RuntimeError(f"Anchor {anchor!r} not found in {fname}")
        line_end = text.find("\n", idx)
        if line_end == -1:
            line_end = len(text)
        new_text = text[:line_end] + block + text[line_end:]
        fpath.write_text(new_text, encoding="utf-8")
        embedded += 1
        print(f"Embedded mermaid in {fname:42s} after {anchor}")
    print(f"Total diagrams active in source/: {embedded}")


if __name__ == "__main__":
    main()
