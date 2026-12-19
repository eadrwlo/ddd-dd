<!-- source_file: ch06-lifecycle-of-domain-object.md | pages: 88-114 -->
<!-- part: Part II: Building Blocks of a Model-Driven Design -->

<!-- p. 88 -->

# 6. The Lifecycle of a Domain Object

Every object has a lifecycle. It is born, it may go through various states, it eventually dies and is either archived or deleted. Of course there are simple, transient objects that are created by an easy call to their constructor, used in some computation, and then abandoned to the garbage collector. There is no need to complicate these. But we tend to spend most of our time on more complicated objects that have longer lives, not all of which are spent in active memory. Managing these persistent objects presents challenges that can easily derail an attempt at MODEL-DRIVEN DESIGN.

  *[Diagram text: create]*
  *[Diagram text: store]*
  *[Diagram text: Database]*
modify **Active**

  *[Diagram text: Representation]*
  *[Diagram text: reconstitute]*
  *[Diagram text: delete archive]*
  *[Diagram text: Database or File]*
  *[Diagram text: Representation]*
  *[Diagram text: delete]*
> **[Figure 6.1: Lifecycle of a Domain Object — p. 88]** `(fig-6-1)`

```mermaid
stateDiagram-v2
    [*] --> ActiveMemory: create via FACTORY / constructor
    ActiveMemory --> ActiveMemory: modify (enforce AGGREGATE invariants)
    ActiveMemory --> StoredDB: store via REPOSITORY
    StoredDB --> ActiveMemory: reconstitute via REPOSITORY + FACTORY
    ActiveMemory --> ArchivedOrDeleted: archive / remove via REPOSITORY
    StoredDB --> ArchivedOrDeleted: delete
    ArchivedOrDeleted --> [*]
```

The problems fall into two categories:

Maintaining integrity throughout the lifecycle

Preventing the model from getting swamped by the complexity of managing the lifecycle.

Three patterns will address these issues. First, AGGREGATES tighten up the model itself by defining clear ownership and boundaries, avoiding a chaotic tangled web of objects. This is crucial to maintaining integrity in all phases of the lifecycle.

Then, we focus on the beginning of the lifecycle, using FACTORIES to create and reconstitute complex objects and AGGREGATES, keeping their internal structure encapsulated. Finally, REPOSITORIES address the middle and end of the lifecycle, providing the means of finding and retrieving persistent objects while encapsulating the immense infrastructure involved.

Although REPOSITORIES and FACTORIES do not themselves come from the domain, they have meaningful roles in the domain design. These constructs complete the MODEL-DRIVEN DESIGN by giving us accessible handles on the model objects.

Modeling AGGREGATES and adding FACTORIES and REPOSITORIES to the design gives us the ability to manipulate the model objects systematically and in meaningful units throughout their lifecycle. AGGREGATES mark off the scope within which invariants have to be maintained at every stage of the lifecycle. FACTORIES and REPOSITORIES, operate on AGGREGATES, encapsulating the complexity of specific lifecycle transitions.

<!-- p. 89 -->

## AGGREGATES

Minimalist design of associations between ENTITIES and VALUE OBJECTS helps simplify traversal and limit the explosion of relationships somewhat, but most business domains are so interconnected that we still end up tracing long, deep paths through object references. In a way, this reflects the realities of the world, which seldom obliges us with sharp boundaries. It is a problem in a software design.

Say you were deleting a “person” object from a database. Along with the person go a name, birth date, and job description. But what about the address? Couldn’t there be other people at the same address? If you delete the address anyway, those person objects will have references to a deleted object. Should that be allowed? If you leave it, you accumulate junk addresses in the database. Automatic garbage collection could eliminate the junk addresses, but that technical fix, even if it were available in most database systems, ignores a basic modeling issue.

Even when considering an isolated transaction, the web of relationships in a typical object model gives no clear limit to the potential effect of a change. It is not practical to refresh every object in the system, just in case there is some dependency.

The problem is acute in a system with concurrent access to the same objects by multiple clients. With many users consulting and updating different objects in the system we have to prevent simultaneous changes to interdependent objects. Getting the scope wrong has serious consequences.

**It is difficult to guarantee the consistency of changes to objects in a model with complex associations. Invariants need to be maintained that apply to closely related groups of objects, not just discrete objects. Yet cautious locking schemes cause multiple users to interfere pointlessly with each other and make a system unusable.**

Put another way, how do we know where an object made up of other objects begins and ends? In any system with persistent storage of data, there must be a way of knowing the scope of a transaction that changes that data, and a way of maintaining consistency of the data (maintaining its invariants). Relational

<!-- p. 90 -->

databases allow various locking schemes, and special tests can be programmed. But these ad-hoc solutions quickly divert attention away from the model, and soon you are back to hacking and hoping.

In fact, finding a balanced solution to these kinds of problems calls for deeper understanding of the domain, this time extending to factors like the density of associations with instances of certain classes, or the frequency of change of those instances. We need find a model that leaves high-contention points looser, and strict invariants tighter.

Although the problem surfaces as technical difficulties involving details of database transactions, it is rooted in the model -- in its lack of defined boundaries. A solution driven from the model will make the model easier to understand and make the design easier to communicate. As the model is revised we will know how to change the implementation.

To address this, schemes have been developed for defining ownership relationships in the model along with a set of rules for implementing transactions that modify the objects and their owners. David Siegel developed the following simple but rigorous system, distilled from those concepts, in the mid 1990s4.

First we need an abstraction for encapsulating references within the model. An AGGREGATE is a cluster of associated objects that we treat as a unit for the purpose of data changes. Each AGGREGATE has a root and a boundary. The boundary defines what is inside the AGGREGATE. The root is a single specific ENTITY contained in the AGGREGATE. The root is the only member of the AGGREGATE that outside objects are allowed to hold references to, although objects within the boundary may hold references to each other. ENTITIES other than the root have local identity, but it only needs to be unique within the aggregate, since no outside object can ever see it out of the context of the root ENTITY.

A model of a car might be used in software for an auto repair shop. The car is an ENTITY with global identity – we want to distinguish that car from all other cars in the world, even very similar ones. We can use the Vehicle Identification Number for this, a unique identifier assigned to each new car. We might want to track the rotation history of the tires through the four wheel positions. We might want to know mileage and tread wear of each tire. To know which tire is which, the tires must be identified ENTITIES also. But it is very unlikely that we care about the identity of those tires outside of the context of that particular car. If we replace the tires and send the old ones to a recycling plant, either our software will no longer track them at all, or they will become anonymous members of a heap of tires. No one will care about their rotation histories. More to the point, even while they are attached to the car, no one will try to query the system to find a particular tire and then see which car it is on. They will query the database to find a car and then ask it for a transient reference to the tires. Therefore, the car is the root ENTITY of the AGGREGATE whose boundary encloses the tires also. On the other hand, engine blocks have serial numbers engraved on them and are sometimes tracked independently of the car. In some applications, the engine might be the root of its own AGGREGATE.

4 David Siegel used this system on projects and related it to me, but has not published it.

<!-- p. 91 -->

**Local vs. Global Identity and Object References**

  *[Diagram text: An object outside the AGGREGATE]*
  *[Diagram text: boundary may reference the root, Car,]*
  *[Diagram text: or query the database for it by ID.]*
  *[Diagram text: <<Aggregate Root>>]*
  *[Diagram text: Engine]*
  *[Diagram text: <<Aggregate Root>>]*
  *[Diagram text: Wheel Customer]*
  *[Diagram text: 4 Car]*
  *[Diagram text: 4]*
* Position Tire X

  *[Diagram text: An object outside the AGGREGATE]*
  *[Diagram text: boundary may not hold a reference to]*
  *[Diagram text: Tire, since it is inside.]*
> **[Figure 6.2 — p. 91]** `(fig-6-2)`

```mermaid
flowchart LR
    Customer["Customer (External Object)"] -->|"allowed reference to Root"| Car
    subgraph CarAgg["Car AGGREGATE Boundary"]
        Car["Car (Aggregate Root - Global ID: VIN)"] -->|"4"| Wheel["Wheel / Position (Local ID)"]
        Wheel --> Tire["Tire (Internal Entity - Local ID)"]
    end
    Car -->|"references separate Root"| Engine["Engine (Aggregate Root - Serial Number)"]
    Customer -.->|"FORBIDDEN external reference"| Tire
```

Invariants, consistency rules that must be maintained whenever data changes, will involve relationships between members of the AGGREGATE. Any rule that spans AGGREGATES will not be expected to be always up to date. Through event processing, batch processing, or other update mechanisms, other dependencies can be resolved within some specified time. But the invariants applied within an AGGREGATE will be enforced with the completion of each transaction.

<!-- p. 92 -->

AGGREGATE Invariants

  *[Diagram text: <<Entity>>]*
  *[Diagram text: <<Aggregate Root>>]*
Car

  *[Diagram text: <<Entity>>]*
**Wheel 4** vehicle identification number

  *[Diagram text: rotate(4 tire/wheel ID pairs)]*
  *[Diagram text: local ident.{LF,LR,RF,RR}]*
  *[Diagram text: 4]*
  *[Diagram text: <<Entity>>]*
Position * **Tire** The two invariants could be

  *[Diagram text: maintained in the "rotate" method -]*
  *[Diagram text: time period]*
  *[Diagram text: mileage local identity {arbitrary} currently the only external access to]*
  *[Diagram text: mileage change tire position.]*
{time period must not overlap on same wheel} {mileage = sum(Position.mileage)}

> **[Figure 6.3 — p. 92]** `(fig-6-3)`

Now, to translate that conceptual AGGREGATE into the implementation, we need a set of rules to apply to all transactions:

♦♦♦

The root ENTITY has global identity, and is ultimately responsible for checking invariants.

♦♦♦

Root ENTITIES have global identity. ENTITIES inside the boundary have local identity, unique only within the AGGREGATE.

♦♦♦

Nothing outside the AGGREGATE boundary can hold a reference to anything inside, except to the root ENTITY. The root ENTITY can hand references to the internal ENTITIES to other objects, but those objects can only use them transiently, and may not hold onto the reference. The root may hand a copy of a value to another object, and it doesn’t matter what happens to it, since it’s just a value and no longer will have any association with the AGGREGATE.

♦♦♦

As a corollary to the above rule, only AGGREGATE roots can be obtained directly with database queries. All other objects must be found by traversal of associations.

♦♦♦

Objects within the AGGREGATE can hold references to other AGGREGATE roots.

♦♦♦

A delete operation must remove everything within the AGGREGATE boundary at once. (With garbage collection, this is easy. Since there are no outside references to anything but the root, delete the root and everything else will be collected.)

♦♦♦

When a change to any object within the AGGREGATE boundary is committed, all invariants of the whole AGGREGATE must be satisfied.

<!-- p. 93 -->

**Cluster the ENTITIES and VALUE OBJECTS into “AGGREGATES” and define boundaries around each. Choose one ENTITY to be the “root” of each AGGREGATE, and control all access to the objects inside the boundary through the root. Only allow references to the root to be held by external objects. Transient references to internal members can be passed out for use within a single operation only. Because the root controls access it cannot be blind-sided by changes to the internals. This makes it practical to enforce all invariants for objects in the AGGREGATE and for the AGGREGATE as a whole in any state-change.**

It can be very helpful to have a technical framework that allows you to declare AGGREGATES and then automatically carries out the locking scheme and so forth. Without that, it calls for self-discipline within the team, to pay attention to the AGGREGATES and code consistent with them.

### Example: Purchase Order Integrity

Consider the complications possible in a simplified purchase order system.

  *[Diagram text: Model a Purchase Order System]*
  *[Diagram text: Purchase Order]*
  *[Diagram text: approved limit]*
  *[Diagram text: {sum of Item amounts <= P.O.]*
  *[Diagram text: approved limit}]*
# *

  *[Diagram text: Part Purchase Order Line]*
  *[Diagram text: Item]*
  *[Diagram text: price]*
  *[Diagram text: quantity]*
> **[Figure 6.4 — p. 93]** `(fig-6-4)`

This presents a pretty conventional view of a purchase order (P.O.) broken down into line- items, with an invariant rule that the sum of the line-items can’t exceed the limit for the P.O. as a whole. The existing implementation has three interrelated problems, which will be explained in detail:

1. Invariant enforcement. When a new line-item is added, the P.O. checks the total and marks itself invalid if an item pushes it over the limit. As we’ll see, this is not adequate protection.

2. When deleting or archiving the P.O., the line-items are taken along, but the model gives no guidance on where to stop following the relationships. There is also confusion about the impact of changing the Part price at different times.

3. Multiple users are creating contention problems in the database.

Multiple users will be entering and updating various P.O.s concurrently, and we have to prevent them from messing up each other’s work. Let’s start with a very simple strategy in which we lock any object a user begins to edit until they commit their transaction. So, when George is editing line-item #001, Amanda cannot get access to it. She can edit any other line-item on any P.O.

  *[Diagram text: Initial Condition of P.O Stored in Database]*
**P.O. #0012946** Approved Limit: $1,000.00

Line Item Quantity Part Price Amount

001 3 Guitars @ 100 300.00

<!-- p. 94 -->

002 2 Trombones @ 200 400.00

Total: 700.00

Objects will be read from the database and instantiated in each users memory space so that they can be viewed and edited, but database locks will only be requested when an edit begins, so they can both work as long as they stay away from each other’s items. All is well…That is, until both George and Amanda start working on separate line items in the same P.O.

### George edits his view Amanda edits her view

**P.O. #0012946** Approved Limit: $1000.00 **P.O. #0012946**

Line Item Quantity Part Price Amount Line Item Quantity

001 **5** Guitars @ 100 **500.00** 001 3

002 2 Trombones @ 200 400.00 002 **3**

Total: 900.00

Everything looks fine to both users and to their software because they ignore changes to the database that happen during the transaction, and the locked line-item is not involved in the other user’s change.

  *[Diagram text: Resulting P.O. Violates Approval Limit (broken invariant)]*
### P.O. #0012946 Approved Limit: $1,000.00

Line Item Quantity Part Price Amount

001 5 Guitars @ 100 500.00

002 3 Trombones @ 200 600.00

Total: **1,100.00**

When both users have saved their changes, a P.O. will be stored in the database that violates the invariant of the domain model. An important business rule has been broken. And nobody even knows.

Clearly, locking a single line-item isn’t an adequate safeguard. If, instead, we locked an entire P.O. at a time, the problem would have been prevented.

### George edits his view Amanda is locked out of P.O. #0012946

**P.O. #0012946** Approved Limit: $1000.00

<!-- p. 95 -->

Line Item Quantity Part Price Amount

001 **6** Guitars @ 100 **600.00**

002 2 Trombones @ 200 400.00

Total: 1,000.00

Amanda gets access; George's change visible

P.O. #0012946

Line Item Quantity

001 6

002 **3**

The program will not allow this to be saved until Amanda has resolved the problem, perhaps with a higher limit or by eliminating a guitar. This prevents the problem, and it may be a fine solution if work is mostly spread widely across many P.O.s. But if multiple people typically work simultaneously on different parts of a large P.O., then this locking will get cumbersome.

Even assuming many small P.O.s, there are other ways to violate the assertion. Consider that “Part”. If someone changed the price of a trombone while Amanda was adding to her order, wouldn’t that violate the invariant too?

Let’s try locking the part in addition to the entire P.O.

### George editing P.O. Amanda adds trombones; must wait on George

### Guitars and Trombones locked Violins locked

**P.O. #0012946** Approved Limit: $1,000.00 **P.O. #0012932**

Line Item Quantity Part Price Amount Line Item Quantity

001 **2** Guitars @ 100 **200.00** 001 3

002 2 Trombones @ 200 400.00 **002 2**

Total: 600.00

<!-- p. 96 -->

### Sam adds trombones; must wait on George

**P.O. #0013003** Approved Limit: $15,000.00

Line Item Quantity Part Price Amount

001 1 Piano @1,000 1,000.00

### 002 2 Trombones @ 200 400.00

Total: 1,400.00

The inconvenience is mounting, because there is a lot of contention for the instruments (the “parts”). And then…

### George adds violins; must wait on Amanda (!)

**P.O. #0012946** Approved Limit: $1,000.00

Line Item Quantity Part Price Amount

001 **2** Guitars @ 100 **200.00**

002 2 Trombones @ 200 400.00

### 003 1 Violins @ 400 400.00

Total: 1,000.00

Returning to the purchase order problem, we can begin to incorporate our knowledge of the business into the model to recognize that

Parts are used in many P.O.s (high contention)

There are fewer changes to parts than there are to P.O.s

Changes to part prices do not necessarily propagate to existing P.O.s. It depends on the time of a price change relative to the status of the P.O.

Point 3 is particularly obvious when we consider archived P.O.s that have already been delivered.

<!-- p. 97 -->

  *[Diagram text: Purchase Order]*
  *[Diagram text: approved limit]*
  *[Diagram text: {sum of Item amounts <= P.O.]*
  *[Diagram text: approved limit}]*
# *

  *[Diagram text: Part Purchase Order Line]*
  *[Diagram text: Item]*
  *[Diagram text: price]*
  *[Diagram text: quantity]*
  *[Diagram text: price]*
> **[Figure 6.5 — p. 97]** `(fig-6-5)`

An implementation consistent with this model would guarantee the invariant relating P.O. and its items, but changes to the price of a part would not have to immediately affect the items that reference it. The item now holds its own price for this reason. For example, the system could present a queue of items with outdated prices to the users each day, so they could update them or exempt them. By making the dependency of line-items on parts looser we avoid contention and reflect the realities of the business better, while tightening the relationship of the P.O. and its line-items guarantees that an important business rule will be followed.

It imposes an ownership of the P.O. and its items that is consistent with business practice. The creation and deletion of a P.O. and items are naturally tied together, while the creation and deletion of parts is independent.

♦♦♦

AGGREGATES mark off the scope within which invariants have to be maintained at every stage of the lifecycle. The following patterns, FACTORIES and REPOSITORIES, operate on AGGREGATES, encapsulating the complexity of specific lifecycle transitions.

<!-- p. 98 -->

## FACTORIES

When creation of an object, or an entire AGGREGATE becomes complicated or reveals too much of the internal structure, FACTORIES provide encapsulation.

♦♦♦

Much of the power of objects rests in the intricate configuration of their internals and their associations. An object that expresses some model concept should be distilled to the point that nothing remains that does not relate to its meaning or support its role in those interactions. This basic mid-lifecycle responsibility is plenty. Problems arise from giving a complex object responsibility for its own creation.

Consider as an analogy a car engine (a real one, not a computer model). It is an intricate piece of machinery with dozens of parts collaborating to perform the engine’s responsibility: to turn a shaft. One could imagine trying to design an engine block that could grab onto a set of pistons and insert them into its cylinders, spark plugs that would find their sockets and screw themselves in, and so on. But it seems unlikely that such a complicated machine would be as reliable or as efficient as our typical engines are. Instead, we accept that something else will assemble the pieces. Perhaps it will be a human mechanic or perhaps it will be an industrial robot. Either the robot or the human is actually more complex than the engine it assembles. The job of assembling parts is completely unrelated to the job of spinning a shaft. The assemblers are only used during creation of the car -- you don’t need a robot or mechanic with you when you are driving. Since cars are never assembled and driven at the same time, there is no value in combining both of these functions into the same mechanism. Likewise, assembling a complex compound object is a job that is best separated from whatever job that object will have to do when it is finished.

But shifting responsibility to the other interested party, the client, may lead to even worse problems. The client knows what job needs to be done and relies on the domain objects to carrying out the necessary computations. It should not reflect any understanding of how the task is done or the internal nature of the object doing it. If the client is expected to assemble the domain objects it needs, it must know something about the internal structure of the object. In order to enforce all the invariants that apply to the relationship of parts in the domain object it must know some of the object’s rules. Even calling constructors couples the

<!-- p. 99 -->

client to the concrete classes of the objects it is building. No change to the implementation of the domain objects can be made without changing the client, making refactoring harder.

A client taking on object creation becomes unnecessarily complicated and blurs its responsibility. It breaches the encapsulation of the domain objects and AGGREGATES being created. Even worse, if the client is part of the application layer, then responsibilities have leaked out of the domain layer altogether. This tight coupling of the application to the specifics of the implementation, strips away most of the benefits of abstraction in the domain layer, and makes continuing changes ever more expensive.

**Creation of an object can be a major operation in itself, but complex assembly operations do not fit the responsibility of the created objects. Combining these responsibilities can produce ungainly designs that are hard to understand. Shifting the responsibility of directing construction to the client muddies the design of the client, breaches encapsulation of the assembled object or AGGREGATE and overly couples the client to the implementation of the created object.**

Complex object creation is a responsibility of the domain layer that does not belong to the objects that express the model. It has no meaning in the domain, but is a necessity of the implementation. To solve this problem, we have to add constructs to the domain design that are not ENTITIES, VALUE OBJECTS, or SERVICES. There are some cases where the factory corresponds to a milestone significant in the domain, such as “open a bank account”, but it is usually motivated by design considerations. This is a departure from the previous chapter and it is important to make the point clear: We are adding elements to the design that do not correspond to anything in the model, but that nonetheless are part of the domain layer’s responsibility.

Every object-oriented language provides a mechanism for creating objects (constructors in Java and C++, instance creation class methods in Smalltalk), but there is a need for more abstract construction mechanisms that are decoupled from the other objects. A program element whose responsibility is the creation of other objects is called a FACTORY.

Basic Interactions with a FACTORY

  *[Diagram text: FACTORY makes]*
  *[Diagram text: Client specifies object that]*
  *[Diagram text: what it wants satisfies client and]*
  *[Diagram text: internal rules]*
  *[Diagram text: new(parameters) create]*
  *[Diagram text: client FACTORY product]*
  *[Diagram text: product]*
> **[Figure 6.6 — p. 99]** `(fig-6-6)`

Just as the interface of an object should encapsulate its implementation, allowing a client to use its behavior without knowing how it works, a FACTORY encapsulates the knowledge needed to create a complex object or AGGREGATE. It provides an interface that reflects the goals of the client and an abstract view of the created object.

Therefore,

**Shift the responsibility for creating instances of complex objects and AGGREGATES to a separate object, which may itself have no responsibility in the domain model, but is still part of the domain design. Provide an interface that encapsulates all complex assembly and that does not require the client to reference the concrete classes of the objects being instantiated. Create entire AGGREGATES as a piece, enforcing their invariants.**

♦♦♦

<!-- p. 100 -->

There are many ways to design FACTORIES. Several special purpose creation patterns were thoroughly treated in [GHJV95]: FACTORY METHOD, ABSTRACT FACTORY, and BUILDER. That book mostly explored patterns for the most difficult object construction problems. The point here is not to delve deeply into designing FACTORIES, but to get across that that FACTORIES are important components of a domain design, even though they are not expressing the domain model, and their proper use can help keep a MODEL- DRIVEN DESIGN on track.

The two basic requirements for any good FACTORY are:

♦♦♦

Each creation method is atomic and enforces all invariants of the created object or AGGREGATE. It should only be able to produce an object in a consistent state. For an ENTITY this means the creation of the entire AGGREGATE, with all invariants satisfied, but probably with optional elements still to be added. For an immutable VALUE this means all attributes are initialized to their correct final state. If the interface makes it possible to request an object that can’t be created correctly, then an exception should be raised or some other mechanism should be invoked that will ensure that no improper return value is possible.

♦♦♦

The FACTORY should be abstracted to the type desired, rather than the concrete class(es) involved. The sophisticated FACTORY patterns in [GHJV95] help with this.

### Choosing FACTORIES and Their Sites

Generally speaking, you create a factory to build something whose details you want to hide, and you place the FACTORY where you want the control to be. These decisions usually revolve around AGGREGATES.

For example, if you needed to add elements inside a preexisting AGGREGATE, you might create a FACTORY METHOD on the root of the AGGREGATE. This hides the implementation of the interior of the AGGREGATE from any external client, while giving the root responsibility for ensuring the integrity of the AGGREGATE as elements are added.

  *[Diagram text: FACTORY METHOD Encapsulates Expansion of an AGGREGATE]*
  *[Diagram text: Purchase Item is not root of AGGREGATE, so]*
  *[Diagram text: itemNumber is unique only within AGGREGATE.]*
  *[Diagram text: newItem(pt393, 5) create i3: Purchase Item]*
  *[Diagram text: po678: Purchase Order]*
  *[Diagram text: itemNumber: "i3"]*
  *[Diagram text: id: b123 quantity: 5]*
  *[Diagram text: i3]*
  *[Diagram text: pt393 : Catalog Part]*
  *[Diagram text: i1 :Purchase Item]*
  *[Diagram text: partNumber: "pt393"]*
  *[Diagram text: description: "light bulb"]*
  *[Diagram text: i2 :Purchase Item]*
  *[Diagram text: price: $1.50]*
> **[Figure 6.7 — p. 100]** `(fig-6-7)`

<!-- p. 101 -->

Another example would be to place a FACTORY METHOD on an object that is closely involved in spawning another object, although it doesn’t own the product once it is created. When the data and possibly the rules of one object are very dominant in the creation of an object, this saves pulling information out of the spawner to be used elsewhere to create the object. It also communicates the special relationship between the spawner and the product.

  *[Diagram text: FACTORY METHOD Spawns ENTITY That is Not Part of the Same AGGREGATE]*
  *[Diagram text: t456 : TradeOrder]*
  *[Diagram text: newBuy("WCOM", 500) b123: Brokerage Account create]*
  *[Diagram text: orderId: t456]*
  *[Diagram text: brokerageAccountId: b123]*
  *[Diagram text: accountNumber: b123]*
  *[Diagram text: type: BuyOrder]*
  *[Diagram text: t456 customerName: "Joe Smith"]*
  *[Diagram text: security: "WCOM"]*
  *[Diagram text: numberOfShares: 500]*
> **[Figure 6.8 — p. 101]** `(fig-6-8)`

The **Trade Order** is not part of the same AGGREGATE as the **Brokerage Account** because, for a start, it will go on to interact with the trade execution application, where the **Brokerage Account** would only be in the way. Even so, it seems natural to give it control over the creation of **Trade Orders**. The **Brokerage Account** contains information that will be embedded in the **Trade Order** (starting with its own identity) and also rules that govern what trades are allowed. We might also benefit from hiding the implementation of **Trade Order**. For example, it might be refactored into a hierarchy with separate subclasses for **Buy Order** and **Sell Order**. The FACTORY keeps the client from being coupled to the concrete classes.

A FACTORY is very tightly coupled to its product, so a FACTORY should only be attached to an object that has a close natural relationship with the product. When there is something we want to hide, either the concrete implementation, or the sheer complexity of construction, yet there doesn’t seem to be a natural host, we must create a dedicated FACTORY object or SERVICE. These factories are usually provided for an AGGREGATE roots, and they enforce the AGGREGATE’S invariant on the product. If an object interior to an AGGREGATE needs a FACTORY, and the AGGREGATE root is not a good home for it, then go ahead and make a standalone FACTORY, but be mindful of the limits on what you are allowed to do with an object owned by an AGGREGATE. (In Smalltalk, the class, which is an object in its own right, is used as the FACTORY. The details of a class hierarchy are encapsulated by using the super-class of the hierarchy as an ABSTRACT FACTORY.)

  *[Diagram text: StandaloneFACTORY Builds AGGREGATE]*
  *[Diagram text: create("Joe Smith",]*
  *[Diagram text: MARGIN_APPROVED") b123: Brokerage Account]*
  *[Diagram text: create]*
  *[Diagram text: :Brokerage]*
  *[Diagram text: application]*
  *[Diagram text: Account Factory]*
  *[Diagram text: accountNumber: "b123"]*
  *[Diagram text: b123 customerName: "Joe Smith"]*
  *[Diagram text: 123 next]*
  *[Diagram text: brokerage]*
  *[Diagram text: account number :Margin Account]*
  *[Diagram text: sequence]*
> **[Figure 6.9 — p. 101]** `(fig-6-9)`

<!-- p. 102 -->

### When a constructor is all you need

I’ve seen far too much code where all instances are created by directly calling class constructors, or whatever the primitive level of instance creation is for the programming language. The introduction of FACTORIES has great advantages, and is generally underused. Yet there are cases where the directness of a constructor is the best choice. FACTORIES can actually obscure simple objects that don’t use polymorphism.

The tradeoffs favor a bare, public constructor in the following circumstances:

♦♦♦

The class is the type. It is not part of any interesting hierarchy, and isn’t used polymorphically by implementing an interface.

♦♦♦

The client cares about the implementation, perhaps as a way of choosing a STRATEGY.

♦♦♦

All of the attributes of the object are available to the client so that no object creation gets nested inside the constructor exposed to the client.

♦♦♦

The construction is not complicated.

A public constructor must follow the same rules as a factory: It must be an atomic operation that satisfies all invariants of the created object.

Be careful about calling constructors within constructors of other classes, unless they are dead simple. Complex assemblies, especially of AGGREGATES, call for FACTORIES.

The Java class library offers interesting examples. All collections implement interfaces that decouple the client from the concrete implementation. Yet they are all created by direct calls to constructors. A FACTORY could have encapsulated the collection hierarchy. The FACTORY’s methods could have allowed a client to ask for the features it needed, with the FACTORY selecting the appropriate class to instantiate. Code that created collections would be more expressive, and new collection classes could be installed without breaking every Java program.

But there is a case in favor of the concrete constructors. First, the choice of implementation can be a performance-sensitive for many applications, so an application might want control. (Even so, a really smart FACTORY could accommodate such factors.) Anyway, there aren’t very many collection classes, so it isn’t that complicated to choose.

The abstract collection types preserve some value in spite of the lack of a FACTORY because of their usage patterns. Collections are very often created in one place and used in another. This means that the client that ultimately uses the collection, adding, removing, and retrieving its contents, can still talk to the interface and be decoupled from the implementation. The selection of a collection class typically falls to the object that owns the collection, or to the owning object’s FACTORY.

### Designing the Interface

When the specific method signatures of a FACTORIES, whether standalone or FACTORY METHOD, keep in mind these two points:

**Each operation must be atomic. You have to pass in everything needed to create a complete product in a**

single interaction with the FACTORY. You also have to decide what will happen if creation fails, in the event that some invariant isn’t satisfied. You could throw an exception or just return a null. To be consistent, consider adopting a coding standard for failures in factories.

**The FACTORY will be coupled to its arguments. If you are not careful in your selection of input**

parameters, you can create a rat’s nest of dependencies. The degree of coupling will depend on what you do with the argument. If it is simply plugged into the product, you’ve created a modest dependency. If you are picking parts out of the argument to use in the construction, the coupling gets tighter.

The safest parameters are those from a lower design layer. Even within a layer, there tend to be natural strata with more basic objects that are used by higher-level objects. (Such layering will be discussed in different ways in Chapter 10, “Supple Design”, and again in Chapter 16, “Large-scale Structure”)

<!-- p. 103 -->

Another good choice of parameter is an object that is closely related to the product in the model, so that no new dependency is being added. In the earlier example of a **Purchase Order Item**, the FACTORY METHOD takes a **Catalog Part** as an argument, which is an essential association for the **Item**. This adds a direct dependency between the **Purchase Order** class and the **Part**. But these three objects form a close conceptual group. The **Purchase Order’s**AGGREGATE already referenced the **Part**, anyway. So giving control to the AGGREGATE root and encapsulating the AGGREGATE’S internal structure is a good tradeoff.

Use the abstract type of the arguments, not their concrete classes. The FACTORY is coupled to the concrete class of the products, it does not need to be coupled to concrete parameters.

### Where Does Invariant Logic Go?

A FACTORY is responsible for ensuring all invariants are met for the object or AGGREGATE it creates; yet you should always think twice before removing the rules applying to an object outside that object. The FACTORY can delegate invariant checking to the product, and this is often best.

But FACTORIES have a special relationship with their products. They already know their product’s internal structure, and their entire reason for being involves the implementation of their product. Under some circumstances, there are advantages to placing invariant logic in the FACTORY and reducing clutter in the product. This is especially appealing with AGGREGATE rules (which span many objects). It is especially unappealing with FACTORY METHODS attached to other domain objects.

Although in principle invariants apply at the end of every operation, often the transformations allowed to the object can never bring them into play. There might be a rule that applies to the assignment of the identity attributes of an ENTITY. But after creation that identity is immutable. VALUE OBJECTS are completely immutable. An object doesn’t need to carry around logic that will never be applied in its active lifetime. In these cases, the FACTORY is a logical place to put invariants, keeping the product simpler.

### ENTITY FACTORIES Versus VALUE OBJECT FACTORIES

ENTITY FACTORIES differ from VALUE OBJECT FACTORIES in two ways. VALUE OBJECTS are immutable and so the product comes out complete, so the FACTORY operations have to allow for a full description of the product. ENTITY FACTORIES tend to take just the essential attributes required to make a valid AGGREGATE. Details can be added later if they are not required by an invariant.

Then there are the issues involved in assigning identity to an ENTITY – irrelevant to a VALUE OBJECT. As pointed out in Chapter 5, an identifier can either be assigned automatically by the program or supplied from the outside, typically by the user. If a customer’s identity is to be tracked by the telephone number, then that telephone number must obviously be passed in as an argument to the FACTORY. When the program is assigning an identifier, the FACTORY is a good place to control it. Although the actual generation of a unique tracking id is typically done by a database “sequence” or other infrastructure mechanism, the FACTORY knows what to ask for and where to put it.

### Reconstitution of Stored Objects

Up to this point, the FACTORY has played its part in the very beginning of an object’s lifecycle. At some point, most objects get stored in databases or transmitted through a network, and few current database technologies retain the object character of their contents. Most transmission methods flatten an object into an even more limited presentation. Therefore, upon retrieval, there is a potentially complex process of reassembling the parts into a live object.

A factory used for reconstitution is very similar to one used for creation, with two major differences:

♦♦♦

An ENTITYFACTORY used for reconstitutiondoes not assign a new tracking id. To do so would lose the continuity with the object’s previous incarnation. So identifying attributes must be part of the input parameters in a factory reconstituting a stored object.

♦♦♦

A FACTORY reconstituting an object will handle violation of an invariant differently. During creation of a new object, a FACTORY should simply balk at when an invariant isn’t met, but a more

<!-- p. 104 -->

flexible response may be necessary in reconstitution. If an object already exists somewhere in the system (the database, etc.) this cannot be ignored. Yet we also can’t ignore the rule violation. There has to be some strategy for repairing such inconsistencies, which can make reconstitution more challenging that the creation of new objects.

  *[Diagram text: Reconstituting an ENTITY Retrieved from a Relational Database]*
  *[Diagram text: CUST table row{id=c123,]*
  *[Diagram text: fname="Joe", lname"Smith",]*
  *[Diagram text: ...}]*
  *[Diagram text: c123 : Customer]*
  *[Diagram text: 1. create(an SQL ResultSet) 3. create]*
  *[Diagram text: :SQL Customer Factory]*
  *[Diagram text: customerId: c123]*
  *[Diagram text: lastName: "Smith"]*
  *[Diagram text: c123 firstName: "Joe"]*
  *[Diagram text: ...]*
  *[Diagram text: 2. delegate]*
  *[Diagram text: :O-R Mapping Tech]*
> **[Figure 6.10 — p. 104]** `(fig-6-10)`

  *[Diagram text: Reconstituting an ENTITY transmitted as XML]*
  *[Diagram text: "<customer>]*
  *[Diagram text: <custid>c123<custid>]*
  *[Diagram text: <fullname>Joe Smith</full]*
  *[Diagram text: ..."]*
  *[Diagram text: c123 : Customer]*
  *[Diagram text: 1. create(someXML) 3. create]*
  *[Diagram text: :XML Customer Factory]*
  *[Diagram text: customerId: c123]*
  *[Diagram text: lastName: "Smith"]*
  *[Diagram text: c123 firstName: "Joe"]*
  *[Diagram text: ...]*
  *[Diagram text: 2. parse(someXML)]*
  *[Diagram text: :XML Parser]*
> **[Figure 6.11: Object mapping technologies may provide some or all of these services in the case of database — p. 104]** `(fig-6-11)`

reconstitution, which is convenient. Whenever there is exposed complexity in reconstituting an object from another medium, the FACTORY is a good option.

<!-- p. 105 -->

♦♦♦

To sum up, the access points for creation of instances must be identified and their scope defined explicitly. They may simply be constructors, but often there is a need for a more abstract or elaborate instance creation mechanism. This introduces new constructs into the design - FACTORIES. FACTORIES do not express any part of the model, yet they are a part of the domain design that helps keep the model expressing objects sharp.

A FACTORY encapsulates the lifecycle transitions of creation and reconstitution. Another transition that exposes technical complexity that can swamp the domain design is the transition too and from storage. This is the responsibility of another domain design construct, the REPOSITORY …

<!-- p. 106 -->

## REPOSITORIES

…Associations in the OBJECT MODEL allow us to find an object based on its relationship to another. But we must have a means of finding the starting point for such a traversal for an ENTITY or VALUE in the middle of its lifecycle.

♦♦♦

To do anything with an object, you have to hold a reference to it. How do you get that reference? There are three ways. The first way is to create it, since the creation operation will return a reference to the new object. The second way is to traverse an association. You start with an object you already know, and ask it for an associated object. Any object-oriented program is going to do a lot of this, and these links give object models much of their expressive power. But you have to get that first object.

I actually encountered a project once where, in an enthusiastic embrace of MODEL-DRIVEN DESIGN, they were attempting to do all object access by creation or traversal! Their objects resided in an object database, and they reasoned that conceptual relationships would exist that would provide all necessary associations, if only they analyzed them enough, making their entire domain model cohesive. This forced them to create just the kind of endless tangle that the last few chapters have been intended to avert through careful implementation of ENTITIES and the use of AGGREGATES. They didn’t stick with this strategy long, but they never replaced it with another coherent approach. They cobbled together ad hoc solutions and became less ambitious.

Few would even think of this approach, much less be tempted by it, because they store most of their objects in relational databases. This makes it natural to use the third way of getting a reference: execute a query to find the object in a database based on its attributes, or find the constituents of an object and then reconstitute it. Such queries are globally accessible, so we can get a reference to any stored object.

A database search makes it possible to go directly to any object. There is no need for all objects to be interconnected, which allows us to keep the web of objects manageable. Whether to provide a traversal or depend on a search becomes a design decision, trading off the decoupling of the search against the cohesiveness of the association. Should the “customer” object hold a collection of all the “orders” placed, or should the orders be found in the database, searching on the “customer id” field? The right combination of search and association makes the design comprehensible.

<!-- p. 107 -->

Unfortunately, developers don’t usually get to think much about such design subtleties because they are swimming in the sea of mechanisms needed to pull off the trick of storing an object and bringing it back, and eventually removing it from storage.

Now, from a technical point of view, retrieval of a stored object is really a subset of creation, since the data from the database is used to assemble new objects. Indeed, the steps a client usually has to take make it hard to forget this reality. But conceptually, this is the middle of the lifecycle of an ENTITY. A “customer” object does not represent a new customer just because we stored it in a database and retrieved it. To keep this distinction in mind, I refer to the creation of an instance from stored data as “reconstitution”.

The goal of domain-driven design is to create software by focusing on a model of the domain rather than the technology. By the time a developer has constructed an SQL query, passed it to a query service in the infrastructure layer, obtained a result set of table rows, pulled the necessary information out and passed it to a constructor or FACTORY, the model focus is gone. It becomes natural to think of the objects as containers for the data that the queries provide and the whole design shifts toward a data processing style. The details of the technology vary, but the problem remains that the client is dealing with technology, rather than model concepts. Infrastructure like METADATA MAPPING LAYERS help a great deal by making the conversion of the query result into objects easier, but the developer is still thinking about technical mechanisms, not the domain. Worse, as clients use the database directly, developers are tempted to bypass model features like AGGREGATES, directly taking and manipulating what they need. More and more domain rules are embedded in query code or simply lost. Object databases do eliminate the conversion problem, but search mechanisms are usually still mechanistic, and developers are still tempted to grab whatever objects they want.

**A client needs a practical means of acquiring references to preexisting domain objects. If the infrastructure makes it easy to do so, the developers of the client may add more traversable associations, muddling the model. On the other hand, they may use queries to pull the exact data they need from the database, or a few specific objects rather than navigating the modeled associations. Domain logic moves into queries and client code, and the ENTITIES and VALUE OBJECTS become mere data containers. The sheer technical complexity of applying most database access infrastructure quickly swamps the client code, leading to the dumbing-down of the domain layer and the irrelevance of the model.**

Drawing on the design principles discussed to this point, we can reduce the scope of the object access problem somewhat, assuming that we find a method of access that keeps the model focus sharp enough to employ those principles. Using the pattern language unfolded so far, we can then restate the dilemma more precisely. For starters, we need not concern ourselves with transient objects. Transients (typically VALUE OBJECTS) live brief lives, used in the client operation that created them and then discarded. Then there are the persistent objects that don’t need access because they are more convenient to find by traversal. For example, the address of a person could be requested from the “person” object. And, most importantly, any object internal to an aggregate is prohibited from access except by traversal from the root.

Generally speaking, VALUE OBJECTS do not need global search access. Persistent VALUE OBJECTS are usually found by traversal from some ENTITY that acts as the root of the AGGREGATE that encapsulates them. In fact, a global access to a value is often meaningless, as finding a VALUE by its properties would be equivalent to creating a new instance with those properties. There are exceptions, though. For example, when I am planning travel online I sometimes save a few prospective itineraries and return later to select one to book. Those itineraries are VALUES (if there were two made up of the same flights, I would not care which was which), but they have been associated with my user name and retrieved for me intact. Another case would be an “enumeration”, when a type has a strictly limited predetermined set of possible values. Global access to VALUE OBJECTS is much less common than for ENTITIES, though, and if you find you need to search the database for a preexisting VALUE, it is worth considering the possibility that you’ve really got an ENTITY whose identity you haven’t recognized.

From this discussion, it is clear that most objects should not be accessed by a global search. It would be nice for the design to communicate those that do.

<!-- p. 108 -->

**A subset of persistent objects must be globally accessible through a search based on object attributes. Such access is needed for the roots of AGGREGATES that are not convenient to reach by traversal. They are usually ENTITIES, sometimes VALUE OBJECTS with complex internal structure, and sometimes enumerated VALUES. Providing access to other objects muddies important distinctions. Free database queries can actually breach the encapsulation of domain objects and AGGREGATES. Exposure of technical infrastructure and database access mechanisms complicates the client and obscures the MODEL-DRIVEN DESIGN.**

There is a raft of techniques for dealing with the technical challenges of database access. Examples include encapsulating SQL into QUERY OBJECTS or translating between objects and tables with METADATA MAPPING layers [Fowler2002]. FACTORIES can help reconstitute stored objects (as discussed later in this chapter). These and many other techniques help keep a lid on complexity.

But even so, take note of what has been lost. We are no longer thinking about concepts in our domain model. Our code will not be communicating about the business; it will be manipulating the technology of data retrieval. The REPOSITORY pattern provides us a simple conceptual framework to encapsulate those solutions and bring back our model focus.

A REPOSITORY represents all objects of a certain type as a conceptual set (usually simulated). It acts like a collection, except with more elaborate querying capability. Objects of the appropriate type are added and removed, and the machinery behind the REPOSITORY inserts them or deletes them from the database. This definition gathers a cohesive set of responsibilities for providing access to the roots of AGGREGATES from early-lifecycle through the end.

Clients request objects from the REPOSITORY using query methods that select objects based on criteria specified by the client, typically specifying the value of certain attributes. The REPOSITORY retrieves the requested object, encapsulating the machinery of database queries and metadata mapping. Repositories can implement a variety of queries that select objects based on whatever criteria the client requires. They can also return summary information, such as a count of how many instances meet some criteria. They can even return summary calculations, such as the total across all matching objects of some numerical attribute.

AREPOSITORY Doing a Search for a Client

  *[Diagram text: REPOSITORY]*
  *[Diagram text: Client asks for encapsulates]*
  *[Diagram text: what it wants in database access]*
  *[Diagram text: model terms technology and]*
  *[Diagram text: strategy]*
  *[Diagram text: database interface]*
  *[Diagram text: METADATAMAPPING]*
  *[Diagram text: selection criteria delegate]*
  *[Diagram text: FACTORIES]*
  *[Diagram text: client repository]*
  *[Diagram text: REPOSITORIES]*
  *[Diagram text: matching objects QUERYOBJECTS]*
  *[Diagram text: etc.]*
> **[Figure 6.12 — p. 108]** `(fig-6-12)`

This lifts a huge burden from the client, which can now talk to a simple, intention-revealing interface, and ask for what it needs in terms of the model. To support all this requires a lot of complex technical infrastructure, but the interface is simple and conceptually connected to the domain model.

Therefore,

**For each type of object that needs global access, create an object that can provide the illusion of an in-memory collection of all objects of that type. Set up access through a well-known global interface. Provide methods to add and remove objects, which will encapsulate the actual insertion or removal of data in the data store. Provide methods that select objects based on some criteria, and return fully instantiated objects or collections of objects whose attribute values meet the criteria, thereby encapsulating the actual storage and query technology. Only provide repositories for AGGREGATE**

<!-- p. 109 -->

**roots that actually need direct access. Keep the client focused on the model, delegating all object storage and access to the REPOSITORIES.**

REPOSITORIES have many advantages, including

♦♦♦

Simple concept for obtaining persistent objects and managing their lifecycle

♦♦♦

Decouples application and domain design from persistence technology, multiple database strategies, or even multiple data sources

♦♦♦

Communicates design decisions about object access

♦♦♦

Easy substitution of dummy implementation, for use in testing, using in-memory collection

### Querying a REPOSITORY

All repositories provide methods that allow a client to request objects matching some criteria, but there is a range of options of how to design this interface.

The easiest REPOSITORY to build has hard-coded queries with specific parameters. These queries could range from a very simple request for an ENTITY by its identity (provided by almost all REPOSITORIES), or for a collection of objects with a particular attribute value, to complex combinations of parameters, value ranges (such as date ranges), or even some calculations that can be supported by the underlying database and that fall within the general responsibility of a REPOSITORY.

  *[Diagram text: Hard-Coded Queries in a Simple REPOSITORY]*
  *[Diagram text: :TradeOrderRepository t456 : TradeOrder]*
  *[Diagram text: trackingId("t456") locate/reconstitute]*
  *[Diagram text: client]*
  *[Diagram text: trackingId: t456]*
  *[Diagram text: forTrackingId(String): TradeOrder brokerageAccountId: 123]*
  *[Diagram text: t456 outstandingForBrokerageAcctountId(String): type: BuyOrder]*
  *[Diagram text: Collection security: "WCOM"]*
  *[Diagram text: numberOfShares: 500]*
> **[Figure 6.13 — p. 109]** `(fig-6-13)`

Although most queries return an object or a collection of objects, it also fits within the concept to return some types of summary calculations, such as an object count, or a sum of a numerical attribute that was intended by the model to be tallied.

Hard-coded queries can be built on top of any infrastructure and without a lot of investment, since they just do what some client would have had to do anyway.

On projects with a lot of querying, more supportive infrastructure, and/or a staff familiar with the necessary technology, a REPOSITORY framework can be built that allows more flexible queries. An approach to this that is particularly harmonious with domain-driven design is the specification-based query. A SPECIFICATION is a way of allowing a client to describe (specify) what it wants without concern for how it will be obtained in the process creating an object that can actually carry out the selection. This pattern will be discussed in depth in Chapter 11.

<!-- p. 110 -->

  *[Diagram text: Flexible, Declarative SPECIFICATION of Search Criteria in a Sophisticated REPOSITORY]*
  *[Diagram text: Criteria criteria = new Criteria(); t456 : TradeOrder]*
  *[Diagram text: criteria.equal(TradeOrder.SECURITY, "WCOM");]*
  *[Diagram text: criteria.equal(TradeOrder.ACCOUNT, "123"); trackingId: t456]*
  *[Diagram text: brokerageAccountId: 123]*
  *[Diagram text: type: BuyOrder]*
  *[Diagram text: locate/reconstitute security: "WCOM"]*
  *[Diagram text: matching(criteria) :TradeOrderRepository t567 : TradeOrdernumberOfShares: 500]*
  *[Diagram text: client]*
  *[Diagram text: trackingId: t567]*
  *[Diagram text: collection of TradeOrders forId(String): TradeOrder brokerageAccountId: 123]*
  *[Diagram text: matching(Criteria): Collection type: BuyOrder]*
  *[Diagram text: t678 : TradeOrdersecurity: "WCOM"]*
  *[Diagram text: numberOfShares: 200]*
  *[Diagram text: trackingId: t678]*
  *[Diagram text: brokerageAccountId: 123]*
  *[Diagram text: type: SellOrder]*
  *[Diagram text: security: "WCOM"]*
  *[Diagram text: numberOfShares: 700]*
> **[Figure 6.14: The specification-based query is elegant and flexible. Depending on the infrastructure available, it may be a — p. 110]** `(fig-6-14)`

modest framework or it may be prohibitively difficult. Rob Mee and Edward Hieatt discuss more of the technical issues involved in designing such REPOSITORIES in [Fowler2002].

Even a REPOSITORY design with flexible queries should allow for the addition of specialized hard-coded queries. These might be convenience methods that encapsulate an often-used query, or a non-object query such as mathematical summaries of selected objects. Frameworks that don’t allow for such contingencies tend to distort the domain design or get bypassed by developers.

### Client Code Ignores REPOSITORY Implementation; Developer Does Not

Encapsulation of the persistence technology allows the client to be very simple, completely decoupled from the implementation of the REPOSITORY. But, as is often the case with encapsulation, the developer must understand what is happening under the hood. The performance implications can be extreme when REPOSITORIES are used in different ways or work in different ways.

Kyle Brown tells the story of getting called in on a manufacturing application based on WebSphere that was being rolled out to production. The system was mysteriously running out of memory after a few hours of use. Kyle browsed through the code and found the reason. At one point, they were summarizing some information about every item in the plant. They had done this using a query called “all objects” which instantiated each of the objects and then selected the bits they needed. This had the effect of bringing the entire database into memory at once! The problem hadn’t shown up in testing because of the small amount of test data.

This is an obvious no-no, but much more subtle oversights can present serious problems. Developers need to understand the implications of using encapsulated behavior. That does not have to mean detailed familiarity with the implementation. Well designed components can be characterized. (This is one of the main points of Chapter 10, “Supple Design”.)

Chapter 5 pointed out, in the discussion of the design of software objects that express the model, that the underlying technology might constrain your modeling choices. A relational database can place a practical limit on deep compositional object structures, for example. In just the same way, there must be feedback in both directions between the use of the REPOSITORY and the implementation of its queries.

### Implementing a REPOSITORY

Implementation will vary greatly depending on the technology being used for persistence and the infrastructure you have. The ideal is to hide all this from the client (although not the developer of the client) so that client code will be the same whether the data is stored in an object database, a relational database, or simply held in memory. The REPOSITORY will delegate to the appropriate infrastructure services to get the

<!-- p. 111 -->

job done. Encapsulating the mechanisms of storage, retrieval and query is the most basic feature of a REPOSITORY implementation.

The Repository Encapsulates the Underlying Data Store

  *[Diagram text: Client asks for]*
  *[Diagram text: what it wants in]*
  *[Diagram text: model terms]*
  *[Diagram text: t456 : TradeOrder]*
  *[Diagram text: :TradeOrderRepository]*
  *[Diagram text: trackingId("t456") trackingId: t456]*
  *[Diagram text: client brokerageAccountId: 123]*
  *[Diagram text: type: BuyOrder]*
  *[Diagram text: forTrackingId(String): TradeOrder security: "WCOM"]*
  *[Diagram text: t456 outstandingForBrokerageAcctountId(String): numberOfShares: 500]*
  *[Diagram text: Collection]*
  *[Diagram text: 3.1 create]*
  *[Diagram text: t456]*
  *[Diagram text: 2. search(a SQL Query String)]*
  *[Diagram text: an SQL ResultSet]*
  *[Diagram text: 3. reconstitute(an]*
  *[Diagram text: SQL ResultSet) :SQL Customer Factory]*
  *[Diagram text: : Database]*
  *[Diagram text: Interface]*
  *[Diagram text: "SELECT * FROM]*
  *[Diagram text: TRADE_ORDER WHERE]*
  *[Diagram text: TRACKING_ID='t456'" TRADE_ORDER table]*
  *[Diagram text: row{tracking_id=t456,]*
  *[Diagram text: acct_id="123",]*
  *[Diagram text: symbol="WCOM", ...}]*
> **[Figure 6.15 — p. 111]** `(fig-6-15)`

The possibilities are so diverse, that I can only list of concerns to keep in mind. The concept is the essential thing, and should be adaptable to many situations.

♦♦♦

**Abstract the type. A** REPOSITORY “contains” all instances of a specific type, but this does not have to mean one REPOSITORY for each class. The type could be an abstract superclass of a hierarchy (e.g. a TradeOrder could be a BuyOrder or a SellOrder). It could be an interface whose implementers are not even hierarchically related. Or it could be a specific concrete class. Keep in mind you may well face constraints imposed by the lack of such polymorphism in your database technology.

♦♦♦

**Take advantage of the decoupling from the client. You have more freedom to change the**

implementation of a REPOSITORY than you would if the client were calling the mechanisms directly. You can take advantage of this to optimize for performance, by varying the query technique or by caching objects in memory, freely switching persistence strategies at any time. You can facilitate testing of the client code and the domain objects by providing an easily

**manipulated dummy in-memory strategy.**

♦♦♦

**Leave transaction control to the client. While the** REPOSITORY will insert and delete from the database, it will ordinarily not commit anything. It is tempting to commit after saving, for example, but the client presumably has the context to correctly initiate and commit units of work. This will be simpler if the REPOSITORY **keeps hands-off.**

<!-- p. 112 -->

Typically, teams add a framework to the infrastructure layer to support the implementation of repositories. In addition to the collaboration with the lower level infrastructure components, the repository superclass might implement some basic queries, especially when a flexible query is being implemented. Unfortunately, with a type system like Java has, this would force you to type returned objects as “Object”, leaving the client to cast them to the repository’s contained type. Of course, this will have to be done with queries that return collections anyway.

Some additional guidance to implementing REPOSITORIES and some of their supporting technical patterns like QUERY OBJECT can be found in [Fowler2002].

### Working Within Your Frameworks

Before implementing something like a REPOSITORY, you need to think carefully about the infrastructure you are committed to, especially any architectural frameworks. You may find that the framework provides services you can use to easily create a repository, or you may find that it fights you all the way. You may find that the architectural framework has already defined a pattern of getting persistent objects that is equivalent. Or you may find that it has defined a pattern that is not like a REPOSITORY at all.

For example, your project might be committed to J2EE. Looking for conceptual affinities between the framework and the patterns of MODEL-DRIVEN DESIGN (and keeping in mind that an entity bean is not the same thing as an ENTITY), you may have chosen to use entity beans to correspond to AGGREGATE roots. The construct within the architectural framework of J2EE that is responsible for providing access to these objects is the “EJB Home”. Trying to dress up the EJB Home to look like a REPOSITORY could lead to other problems.

In general, don’t fight your frameworks. Seek ways to keep the fundamentals of domain-driven design and let go of the specifics when the framework is antagonistic. Look for affinities between the concepts of domain-driven design and the concepts in the framework. This is assuming that you have no choice but to use the framework. Many J2EE projects don’t use entity beans at all. If you have the freedom, choose frameworks, or parts of frameworks, that are harmonious with the style of design you want to use.

### Relationship with FACTORIES

A FACTORY is involved in the beginning of the life of an object, while a REPOSITORY helps manage the middle and end. When objects are being held in memory, or stored in an object database, this is straight- forward. But in the typical situation, at least some object storage is in relational databases, files, or other, non-object-oriented systems. In these cases, the retrieved data must be reconstituted into object form.

Because the REPOSITORY is, in this case, creating objects based on data, many people consider the REPOSITORY to be a FACTORY, and indeed it is, from a technical point of view. But it is more useful in domain design to keep a view of the model, and, as pointed out before, the reconstitution of a stored object is not the creation of a new conceptual object. In this domain-driven view of the design, FACTORIES and REPOSITORIES have distinct responsibilities. The FACTORY makes new objects, the REPOSITORY finds old objects. The client of a REPOSITORY should be given the illusion that the objects are in memory. The object may have to be reconstituted (yes, a new instance created) but it is the same conceptual object, still in the middle of its lifecycle.

These two views can be reconciled by making the REPOSITORY delegate object creation to a FACTORY, which (in theory, though seldom in practice) could also be used to create objects from scratch.

This clear separation helps also by unloading all responsibility for persistence from the FACTORIES. A FACTORY’S job is to instantiate a potentially complex object from data. If this is a new object, the client will know this and can add it to the REPOSITORY, which will encapsulate the storage of the object in the database.

REPOSITORY uses FACTORY to reconstitute preexisting object

<!-- p. 113 -->

  *[Diagram text: 1. query 3. reconstitute]*
  *[Diagram text: client repository factory]*
  *[Diagram text: object(s)]*
  *[Diagram text: 2. query]*
  *[Diagram text: database]*
> **[Figure 6.16 — p. 113]** `(fig-6-16)`

REPOSITORY uses FACTORY to reconstitute preexisting object

  *[Diagram text: 1. create]*
  *[Diagram text: client factory]*
  *[Diagram text: object(s)]*
  *[Diagram text: 2. add(object)]*
  *[Diagram text: repository]*
  *[Diagram text: 2.1 insert(rows)]*
  *[Diagram text: database]*
> **[Figure 6.17 — p. 113]** `(fig-6-17)`

One other case that drives people to combine FACTORY and REPOSITORY is the desire for “find or create” functionality, where a client can describe an object it wants and, if no such object is found, will be given a newly created one. This function should be avoided. It is a minor convenience at best. A lot of cases where it seems useful go away when ENTITIES and VALUE OBJECTS are distinguished. A client that wants a VALUE OBJECT can go straight to a FACTORY and ask for a new one. Usually, the distinction between a new object and an existing object is important in the domain, and a framework that transparently combines them will actually muddle the situation.

## Designing Objects for Relational Databases

The most common non-object component of primarily object-oriented software systems is the relational database. This presents the usual problems of a mixture of paradigms (Chapter 5). But the database is more intimately related to the object model than most other components. It is not just interacting with the objects; it is storing the persistent form of the data that makes up the objects themselves. A good deal has been written about the technical challenges of mapping objects to relational tables and effectively storing and retrieving them. A recent discussion can be found in [Fowler2002]. There are reasonably refined tools for creating and managing mappings between the two. Apart from the technical concerns, this mismatch can have a significant impact on the object model.

There are three common cases:

<!-- p. 114 -->

The database is primarily a repository for the objects

The database was been designed for another system

The database is designed for this system, but serves other roles than object store

When the database schema is being created specifically as a store for the objects, it is worth accepting some model limitations in order to keep the mapping very simple. Without other demands on schema design, the database can be structured to make aggregate integrity safer and more efficient as updates are made. Technically, the relational table design does not have to reflect the domain model. Mapping tools are sophisticated enough to bridge significant differences. The trouble is, multiple overlapping models are just too complicated. Many of the same arguments presented for MODEL-DRIVEN DESIGN, and avoiding separate analysis and design models apply to this mismatch. This does entail some sacrifice in the richness of the object model, and sometimes compromises have to be made in the database design (such as selective denormalization), but to do otherwise is to risk losing the tight coupling of model and implementation. This doesn’t have to mean the one object/one table level of simplistic mapping. Depending on the power of the mapping tool, some aggregation or composition of objects may be possible. But it is crucial that the mappings be transparent, easily understood by inspection of the code or entries in the mapping tool.

**When the database is being viewed as an object store, don’t let the data model and the object model diverge far, regardless of the powers of the mapping tools. Sacrifice some richness of object relationships to keep close to the relational model. Compromise some formal relational standards, such as normalization, if it helps simplify the object mapping.**

**Processes outside the object system should not access such an object store. They could violate the invariants enforced by the objects. Also, their access will lock in the data model so that it is hard to change when the objects are refactored.**

On the other hand, there are many cases when the data comes from a legacy or external system that was never intended as a store of objects. In this situation, there are, in reality, two domain models coexisting in the same system. Chapter 14, “Maintaining Model Integrity”, deals with this issue in depth. It may make sense to conform to the model implicit in the other system, or it may be better to make the model completely distinct.

Another reason for exceptions is performance. Quirky design changes may have to be introduced to solve execution speed problems.

But for the important common case of a relational database acting as the persistent form of an object- oriented domain, simple directness is best. A table row contains an object, perhaps along with subsidiaries in an AGGREGATE. A foreign key in the table translates to a reference to another ENTITY object. The necessity of sometimes deviating from this should not lead to total abandonment of the principle of simple mappings.

The UBIQUITOUS LANGUAGE can help to tie the two components together. Although it is a lot of work, and mapping may seem to make it unnecessary, corresponding elements in the objects and the relational tables should be named meticulously the same and have the same associations. Subtle differences in relationships will cause a lot of confusion. The tradition of refactoring that has increasingly taken hold in the object world has not really affected relational database design much. What’s more, serious data migration issues discourage frequent change. This may create a drag on the refactoring of the object model, but if the object model and the database model start to diverge, transparency can be lost quickly.

Finally, when the database is being created for your system, there are some reasons to go with a schema that is quite distinct from the object model. The database may be used by other software, that will not instantiate objects. The database may require little change, even while there is a lot of change or evolution of the behavior of the objects. Cutting the two loose from each other is a seductive path. It is often taken unintentionally, when the team fails to keep the database current with the model. If taken as a conscious decision, it allows creating a clean database schema, not an awkward one full of compromises to conform to last year’s object model.
