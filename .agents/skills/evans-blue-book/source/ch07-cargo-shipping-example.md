<!-- source_file: ch07-cargo-shipping-example.md | pages: 115-132 -->
<!-- part: Part II: Building Blocks of a Model-Driven Design -->

<!-- p. 115 -->

# 7. Using the Language in an Example: A Cargo Shipping System

This drastically simplified model of shipping walk through the steps to set the stage for a MODEL-DRIVEN DESIGN, showing the forces that apply and how the patterns of Part II resolve them.

A hypothetical cargo shipping company is developing some new software. Initial requirements are three basic functions:

1. Track key handling of customer cargo

2. Book cargo in advance

3. Send invoices to customers automatically when the cargo reaches some point in its handling.

We’ll start from a model that seems to abstract the relevant part of the problem domain.

  *[Diagram text: Cargo]*
  *[Diagram text: role handled]*
*

  *[Diagram text: tracking ID]*
*

  *[Diagram text: Customer Handling Event]*
  *[Diagram text: Delivery History]*
name *completion time

  *[Diagram text: customer ID type]*
  *[Diagram text: goal]*
*

  *[Diagram text: Delivery]*
  *[Diagram text: Specification]*
  *[Diagram text: arrival time]*
  *[Diagram text: destination 0..1]*
  *[Diagram text: Carrier]*
  *[Diagram text: Movement]*
  *[Diagram text: from schedule ID]*
  *[Diagram text: Location]*
  *[Diagram text: to]*
  *[Diagram text: port code]*
> **[Figure 7.1 — p. 115]** `(fig-7-1)`

The model represented by this class diagram organizes domain knowledge and provides a language for the team. Statements can be made like:

Multiple customers are involved with a cargo, each playing a different role.

The cargo delivery goal is specified.

A series of carrier movements satisfying the specification will fulfill the delivery goal.

<!-- p. 116 -->

A Handling Event is a discrete action taken with the Cargo, such as loading it onto a ship or clearing it through customs. It would probably be elaborated into a hierarchy of different kinds of incidents, such as loading, unloading, or claim by receiver.

Delivery Specification defines a delivery goal, which at can include a destination and an arrival date, but could be more complex. This is a use of the SPECIFICATION pattern (Chapter 9).

This could have been modeled as attributes of Cargo, but the abstraction of Delivery Specification gives at least three advantages. Without Delivery Specification, the Cargo object would be responsible for the detailed meaning of all those attributes, which would clutter it up and make it harder to change. Second, it makes it easy and safe to suppress detail. For example, there could be other criteria encapsulated in the Delivery Specification, but a diagram at this level of detail would not have to expose it. The diagram is telling the reader that there is a SPECIFICATION of delivery, and the details of that are not important to think about (and, in fact, could be easily changed later). Finally, this model is more expressive. Adding Delivery Specification says explicitly that the exact means of delivery of the Cargo is undetermined, but that it must accomplish the goal set out in the Delivery Specification.

A role distinguishes the different parts played by Customers in a shipment. One is the “shipper”, one the “receiver”, one the “payer”, and so on. Since only one customer can play a given role in a particular Cargo, the association becomes a qualified many-to-one instead of many-to-many. It might be implemented as simply a string, or could be a class if other behavior was needed.

Carrier Movement represents one particular trip by a particular carrier (such as a truck or ship) from one Location to another. Cargoes can ride from place to place by being loaded onto carriers for the duration of one or more Carrier Movements.

Delivery History reflects what has actually happened to a Cargo, as apposed to the Delivery Specification, which describes goals. A Delivery History object can compute the current location of the Cargo by analyzing the last load or unload and the destination of the corresponding Carrier Movement. A successful delivery would end with a Delivery History that satisfied the goals of the Delivery Specification.

All the concepts needed to work through the requirements described above are present in this model, assuming appropriate mechanisms to persist the objects, find the relevant objects, etc. These issues are not dealt with in the model, but must be in the design.

In order to frame up a solid implementation, this model still needs some clarification and tightening. This example will illustrate that.

Ordinarily, simultaneous with refinement of the model to better support design, the model should be refined to reflect new insight into the domain. But for clarity of explanation, changes will be strictly motivated by the need to connect with a practical implementation, employing the building block patterns.

Once cleaned up, this model will serve for this. That is because I cheated, for the sake of brevity. This was not my initial model. I started with something that seemed reasonable, progressed through the steps toward design, found aspects of that model that made design difficult, and then I went back and changed it to make it a better basis for design. Basic iteration is the only way I know to produce useful models beyond the simplest, most obvious level.

### Isolating the Domain: Simplified Shipping Applications

To prevent domain responsibilities from being mixed with those of other parts of the system, apply LAYERED ARCHITECTURE to mark off a domain layer.

<!-- p. 117 -->

Without any deep analysis, there seem to be three user level application functions:

1. A Tracking Query that can access past and present handling of a particular cargo.

2. A Booking application that allows a new Cargo to be registered and prepares the system for it.

3. An Incident Logging application that can record each handling of the cargo (providing the information that is found by the Tracking Query).

Remember, these application features are coordinators. They should not work out the answers to the questions they ask. That is the domain layer’s job.

### Distinguishing ENTITIES and VALUE OBJECTS

Considering each object in turn, we’ll look for identity that must be tracked or a basic value that is represented. First we’ll go through the clear-cut cases and then consider the more ambiguous ones.

Customer: Let’s start with an easy one. A customer is a person or a company, an entity in the usual sense of the word, and it clearly has identity that matters to the user, making it an ENTITY in the model. How to track it? Tax ID might be appropriate in some cases, but an international company could not use that. This calls for consultation with a domain expert. We discuss the problem with a business person in the shipping company and discover that the company already has a customer database in which each customer is assigned an id number at first sales contact. This id is already used throughout the company, and using number in our software will establish continuity of identity between those systems. It will initially be a manual entry.

**Cargo: Two identical boxes must be distinguishable, so they are** ENTITIES. In practice all shipping companies assign tracking ID’s to each. This id will be automatically generated, visible to the user, and, in this case, probably conveyed to the customer at booking time.

Handling Event and Carrier Movement: We care about such individual incidents because they allow us to keep track of what is going on. They reflect real-world events, and those are not usually interchangeable, so they are ENTITIES. Each Carrier Movement will be identified by a code obtained from a shipping schedule.

Another discussion with a domain expert concludes that Handling Events can be uniquely identified by the combination of Cargo Id, completion time, and type. For example, the same cargo cannot be both loaded and unloaded at the same time.

Location: Two places with the same name are not the same. Latitude and longitude could provide a unique key, but probably not a very practical one, since it is not of interest to most purposes of this system, and would be fairly complicated. More likely, the Location will be part of a geographical model of some kind that will relate places, and an arbitrary, internal, automatically generated identifier will suffice.

Delivery History: This is a tricky one. Delivery Histories are not interchangeable, so they are ENTITIES. But a Delivery History has a one-to-one relationship with its Cargo, so it doesn’t really have an identity of its own. Its identity is borrowed from the Cargo that owns it. This will become clearer when we model the AGGREGATES.

Delivery Specification: Although it represents the goal of a Cargo, the abstraction does not depend on Cargo. It really expresses a hypothetical state of some Delivery History. We hope that the Delivery History attached to our Cargo will eventually satisfy the Delivery Specification attached to our Cargo. But if we had two cargoes going to the same place they could share the same Delivery Specification, while they could not share the same History, even though the histories start out the same (empty). Specifications are VALUE OBJECTS.

<!-- p. 118 -->

role: It says something about the association it qualifies, but has no history or continuity. It is a VALUE OBJECT, and could be shared among different Cargo/customer associations.

**other attributes: (such as time stamps or names) are** VALUE OBJECTS.

### Designing Associations in the Shipping Domain

None of the associations in the original diagram specified a traversal direction, but bi- directional associations are problematic in a design. Also, traversal direction often captures insight into the domain, deepening the model itself.

If the Customer has a direct reference to every Cargo it has shipped it will become cumbersome for long-term repeat Customers. Also, the concept of a Customer is not specific to Cargo. In a large system, the customer may have roles to play with many objects. Best to keep it free of such specific responsibilities. If we need the ability to find cargoes by customer, this can be done through a database query. We’ll return to this in the section on REPOSITORIES.

If our application was tracking the inventory of ships, traversal from Carrier Movement to Handling Event would be important. But our business only needs to track the Cargo. Making the association traversable only from Handling Event to Carrier Movement captures that understanding of our business. This also reduces the implementation to a simple object reference, since the direction with multiplicity was disallowed.

The rationale of the remaining decisions is marked on this diagram.

<!-- p. 119 -->

It would be cumbersome for the Customer ENTITY to cart

  *[Diagram text: This remains bidirectional.]*
around every Cargo it was

  *[Diagram text: Tracking is core to Cargo in]*
ever involved in. A

  *[Diagram text: this application. A history]*
REPOSITORY could provide

  *[Diagram text: must refer to its subject.]*
access in the other direction.

  *[Diagram text: role Cargo handled]*
*

*

  *[Diagram text: Delivery History Handling Event]*
**Customer** *

*

  *[Diagram text: goal]*
  *[Diagram text: The directionality of this]*
  *[Diagram text: Delivery association releaves]*
  *[Diagram text: Specification developers from dealing]*
  *[Diagram text: with the multiplicity in the]*
  *[Diagram text: untraversed direction.]*
  *[Diagram text: destination 0..1]*
  *[Diagram text: Carrier]*
  *[Diagram text: Movement]*
  *[Diagram text: VALUE OBJECTS usually]*
  *[Diagram text: from]*
  *[Diagram text: should'nt reference their]*
  *[Diagram text: owners. The concept of]*
  *[Diagram text: Delivery Specification]*
  *[Diagram text: actually relates more to Location to]*
  *[Diagram text: Delivery History than to]*
  *[Diagram text: Cargo.]*
  *[Diagram text: An ENTITY as basic as]*
  *[Diagram text: Location may be used by]*
  *[Diagram text: many objects for many]*
  *[Diagram text: reasons. This is only]*
  *[Diagram text: practical if it is unburdened]*
  *[Diagram text: of tracking its users.]*
> **[Figure 7.2 — p. 119]** `(fig-7-2)`

```mermaid
flowchart LR
    Cargo["Cargo"] -->|"* role"| Customer["Customer"]
    Cargo -->|"1 goal"| DelSpec["Delivery Specification (Value Object)"]
    DelSpec -->|"destination"| Location["Location"]
    Cargo <-->|"1"| DelHist["Delivery History"]
    HandlingEvent["Handling Event"] -->|"1 handled"| Cargo
    HandlingEvent -->|"0..1"| CarrierMov["Carrier Movement"]
    CarrierMov -->|"from / to"| Location
```

There is one circular reference: Cargo knows its Delivery History which holds a series of Handling Event, which in turn point back to the Cargo. Circular references logically exist in many domains and are sometimes necessary in design as well, but they are tricky to maintain. Implementation choices can help by avoiding holding the same information in two places that mush be kept synchronized. In this case, we can use a simple but fragile implementation in an initial prototype, with an Array List (Java) of Handling Events in Delivery History. But at some point we’ll probably want to drop the collection in favor of a database lookup with Cargo as the key. This discussion will be taken up again when choosing REPOSITORIES. If the query to see the history is relatively infrequent, this should give good performance and simplify maintenance and reduce the overhead of adding Handling Events. If this query is very frequent, then it is better to go ahead and maintain the direct pointer. These design tradeoffs are based on simplicity of implementation and on performance. The model is the same, and contains the cycle and the bi-directional association.

### AGGREGATE Boundaries

Customer, Location and Carrier Movement have their own identity and are shared by many Cargoes, so they must be the roots of their own AGGREGATES, which contain their attributes and possibly other objects below the level of detail of these discussions. Cargo is also an obvious AGGREGATE root, but where to draw the boundary takes some thought.

<!-- p. 120 -->

We could sweep in everything that only exists because of this Cargo, which would include the Delivery History, the Delivery Specification, and the Handling Events. The Delivery History seems to be something no one would look up directly without the Cargo itself. With no need for direct global access, and with an identity that is really just derived from the Cargo, the Delivery History fits nicely inside of Cargo’s boundary, and does not need to be a root. The Delivery Specification is a VALUE OBJECT, so that presents no complications.

The Handling Event is another matter. Previously we have considered two possible database queries that would search for these: one to find what was loaded onto a particular Carrier Movement; another as a possible alternative to finding the Handling Events for a Delivery History, which would be local within the Cargo AGGREGATE. It seems that the activity of handling the Cargo has some meaning even when considered apart from the Cargo itself. It could be drawn either way. It should be the root of its own AGGREGATE.

  *[Diagram text: Root of AGGREGATE.]*
  *[Diagram text: Internal to AGGREGATE.]*
  *[Diagram text: Globally unique]*
  *[Diagram text: Delivery History has]*
  *[Diagram text: identifier.]*
  *[Diagram text: meaning and identity only in]*
  *[Diagram text: association with Cargo.]*
  *[Diagram text: A Handling Event needs to]*
  *[Diagram text: be created in a low]*
  *[Diagram text: contention transaction --]*
  *[Diagram text: one reason to make it the]*
  *[Diagram text: role Cargo handled root of its own .]*
  *[Diagram text: AGGREGATE]*
*

*

  *[Diagram text: Delivery History Handling Event]*
**Customer** *

*

  *[Diagram text: goal]*
  *[Diagram text: Delivery]*
  *[Diagram text: Specification]*
  *[Diagram text: destination 0..1]*
  *[Diagram text: Carrier]*
  *[Diagram text: Movement]*
  *[Diagram text: from]*
  *[Diagram text: Location to]*
> **[Figure 7.3 — p. 120]** `(fig-7-3)`

```mermaid
flowchart TB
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
    CMRoot --> LocRoot
```

### Selecting REPOSITORIES

There are five ENTITIES in the design that are roots of AGGREGATES, so we can limit our consideration to these, since none of the other objects are allowed to have REPOSITORIES.

<!-- p. 121 -->

Now we must consider the application requirements. In order to take a booking through the Booking Application, the user to select the Customer(s) playing the various roles (shipper, receiver, etc), so we have a Customer Repository. We also need to find a Location to specify as the destination for the Cargo, so we have a Location Repository.

The Activity Logging Application needs to allow the user to look up the Carrier Movement that a Cargo is being loaded onto, so we need a Carrier Movement Repository. This user must also tell the system which Cargo has been loaded, so we need a Cargo Repository.

  *[Diagram text: Cargo Repository]*
  *[Diagram text: find by Cargo Tracking ID(String)]*
  *[Diagram text: find by Customer ID(String)]*
  *[Diagram text: Customer Repository]*
  *[Diagram text: find by Customer ID(String)]*
  *[Diagram text: find by name(String)]*
  *[Diagram text: find by Cargo Tracking ID(String)]*
*

  *[Diagram text: role Cargo handled]*
*

* *

  *[Diagram text: Delivery History Handling Event]*
**Customer** *

*

  *[Diagram text: goal]*
  *[Diagram text: Delivery]*
  *[Diagram text: Specification]*
  *[Diagram text: destination 0..1]*
  *[Diagram text: REPOSITORIES are prohibited]*
  *[Diagram text: from interior of AGGREGATE.]*
  *[Diagram text: Carrier]*
  *[Diagram text: Movement]*
  *[Diagram text: from]*
* *

  *[Diagram text: Location to]*
  *[Diagram text: Location Repository]*
  *[Diagram text: Location Repository]*
  *[Diagram text: find by port code(String)]*
  *[Diagram text: find by city name(String) find by Schedule ID(String)]*
  *[Diagram text: find by FromTo(Location, Location)]*
> **[Figure 7.4 — p. 121]** `(fig-7-4)`

```mermaid
flowchart LR
    CargoRepo["Cargo Repository"] -->|"finds"| Cargo["Cargo Root"]
    CustRepo["Customer Repository"] -->|"finds"| Customer["Customer Root"]
    LocRepo["Location Repository"] -->|"finds"| Location["Location Root"]
    CMRepo["Carrier Movement Repository"] -->|"finds"| CM["Carrier Movement Root"]
    HERepo["Handling Event Repository (or query for Cargo)"] -->|"finds"| HE["Handling Event Root"]
```

For now there is no Handling Event Repository because we decided to implement the association with Delivery History as a collection in the first iteration, and we have no application requirement to find out what has been loaded onto a Carrier Movement. Either of these reasons could change, and then we would add a REPOSITORY.

<!-- p. 122 -->

To crosscheck all these decisions, we have to constantly step through scenarios to confirm that we can solve application problems effectively.

### Sample Application Feature: Changing the Destination of a Cargo

Occasionally a customer calls up and says, “Oh, no. We said to send our Cargo to Hackensack, but we really need it in Hoboken”. We are here to serve, so the system is required to provide for this change.

Delivery Specification is a VALUE OBJECT, so it would be simplest to just to throw it away and get a new one, then use setter method on Cargo to replace old one with new one.

### Sample Application Feature: Repeat Business

The users say that repeated bookings from the same customers tend to be similar, so they want to use old Cargoes as prototypes for new ones. The application will allow them to find a Cargo in the REPOSITORY and then select a command to create a new cargo based on the selected one. We’ll design this using the PROTOTYPE pattern [GHJV95].

Cargo is an ENTITY and is the root of an AGGREGATE. Therefore, it must be copied carefully, deciding what should happen to each object or attribute enclosed by its AGGREGATE boundary. Let’s go over each one:

Delivery History: We should create a new, empty one, since the history of the old one doesn’t apply. This is the usual case with ENTITIES inside the AGGREGATE boundary.

Customer Roles: We should copy the Map (or other collection) that holds the keyed references to Customers, including the keys, since they are likely to play the same roles in the new shipment, but we have to be careful not to copy the Customers. We must end up with references to the same Customers as the old Cargo referenced, since they are ENTITIES outside the AGGREGATE boundary.

Tracking ID: We must provide a new tracking ID from the same source as we would when creating a new Cargo from scratch.

Notice that we have copied everything inside the Cargo AGGREGATE boundary, made some modifications to the copy, and have affected nothing outside the AGGREGATE boundary at all.

### FACTORIES and Constructors for Cargo

Even if we have a fancy FACTORY for Cargo, or use another Cargo as the FACTORY, as in Repeat Business, above, we still have to have a primitive constructor. We would like the constructor to produce an object that fulfills its invariants or at least, in the case of an ENTITY, has its identity intact.

Given these decisions, we might create a method on Cargo such as:

```java
public Cargo copyPrototype(String newTrackingID)
```

Or we might make a new FACTORY METHOD such as:

```java
public newCargo(Cargo prototype, String newTrackingID)
```

A FACTORY METHOD could also encapsulate the process of obtaining a new (automatically generated) id for a new Cargo, in which case it would need no arguments. The result would have an empty Delivery History, and a null Delivery Specification.

The two-way pointer between Cargo and Delivery History means that neither Cargo nor Delivery History is complete without pointing to its counterpart, so they must be created together. Remember that Cargo is the root of the AGGREGATE that includes Delivery

<!-- p. 123 -->

History. Therefore, we can allow Cargo’s constructor to create a Delivery History. The Delivery History constructor will take a Cargo as an argument. Something like this:

```java
public Cargo(String id) {
trackingID = id;
deliveryHistory = new DeliveryHistory(this);
customerRoles = new HashMap();
}
```

The result is a new Cargo with a new Delivery History that points back to the Cargo. The Delivery History constructor is used exclusively by its AGGREGATE root, namely Cargo, so that the composition of Cargo is encapsulated.

### Adding a Handling Event

Each time the cargo is handled in the real world, some user will enter a “Handling Event” using the Incident Logging Application. The basic constructor for Handling Event was presented above, but the story isn’t quite that simple. The Delivery History holds a collection of Handling Events relevant to its Cargo, and the new object must be added to this collection as part of the transaction.

  *[Diagram text: a_Delivery_History must]*
  *[Diagram text: be obtained from a_Cargo,]*
  *[Diagram text: the root of its AGGREGATE.]*
  *[Diagram text: Event Logging]*
  *[Diagram text: a Delivery]*
  *[Diagram text: Application a Cargo]*
  *[Diagram text: History]*
  *[Diagram text: Coordinator]*
  *[Diagram text: new HandlingEvent(aCargo)]*
  *[Diagram text: a Handling Event]*
  *[Diagram text: get History()]*
  *[Diagram text: a Delivery History]*
  *[Diagram text: add(a Handling Event)]*
  *[Diagram text: Transaction could fail]*
  *[Diagram text: because of contention for]*
  *[Diagram text: a_Cargo or its]*
  *[Diagram text: component]*
  *[Diagram text: a_Delivery_History.]*
> **[Figure 7.5 — p. 123]** `(fig-7-5)`

The Handling Event model is an abstraction that might encapsulate a variety of specialized Handling Event classes, ranging from loading and unloading to sealing, storing, and other not related to carriers. They might be implemented as multiple subclasses and/or have complicated initialization. In this case, a single FACTORY, used by all Handling Events,

<!-- p. 124 -->

could abstract instance creation, freeing the client from knowledge of the implementation. Methods on the FACTORY would be provided to request instances to suit specific needs, and the factory would be responsible for knowing what class was to be instantiated.

### Pause for Iteration: An Alternative Design of the Cargo Aggregate

Modeling and design is not a constant forward process. It will grind to a halt unless there is frequent refactoring to take advantage of new insights to improve the model and the design.

By now, there are a couple of cumbersome aspects to this design, although it does work and it does reflect the model. Problems that didn’t seem important when starting the design are beginning to be annoying. Let’s go back to one of them and, with the value of hindsight, stack the design deck in our favor.

The need to update Delivery History when adding a Handling Event gets the Cargo AGGREGATE involved in the transaction, which could cause delays if the Cargo is being updated by another transaction. An important application requirement is the ability to enter Handling Events without contention, since it is an operational activity that needs to be quick and simple. This pushes us to consider a different design.

Replacing the Delivery History’s collection of Handling Events with a query would allow Handling Incidents to be added without any integrity issues outside its own aggregate, which would allow such transactions to complete without interference. If there are a lot of Handling Events being entered and relatively few queries, this design is more efficient. In fact, if a relational database is the underlying technology, a query was probably being used under the covers anyway to emulate the collection. It would, incidentally, reduce the difficulty of maintaining consistency in the cyclical reference between Cargo and Handling Incident.

<!-- p. 125 -->

  *[Diagram text: Handling Event Repository]*
  *[Diagram text: find by CargoIDTimeType(String, Date, String)]*
  *[Diagram text: find by Cargo Tracking ID(String)]*
  *[Diagram text: find by Schedule ID(String)]*
  *[Diagram text: find Most Recent CargoIDType(String, String)]*
  *[Diagram text: role Cargo handled]*
*

* *

  *[Diagram text: Delivery History Handling Event]*
**Customer** *

*

  *[Diagram text: goal]*
  *[Diagram text: Handling Event creation]*
  *[Diagram text: Delivery]*
  *[Diagram text: now modifies nothing inside]*
  *[Diagram text: Specification]*
  *[Diagram text: Cargo AGGREGATE.]*
  *[Diagram text: destination 0..1]*
  *[Diagram text: Carrier]*
  *[Diagram text: Movement]*
  *[Diagram text: from]*
  *[Diagram text: Location to]*
> **[Figure 7.6 — p. 125]** `(fig-7-6)`

To take responsibility for the queries, we’ll add a REPOSITORY for Handling Events. The Handling Event Repository will support a query for the Events related to a certain Cargo. In addition, the REPOSITORY can provide queries optimized to answer specific questions efficiently. For example, if a frequent access path is the Delivery History finding the last reported load or unload, in order to infer the current status of the Cargo, a query could be devised to return just that relevant Handling Event. And if we wanted a query to find all Cargos loaded on a particular Carrier Movement, we could easily add it.

This leaves the Delivery History with no persistent state. At this point, there is no real need to keep it around. We could derive Delivery History itself whenever it is needed to answer some question. We can do this because, although the ENTITY will be repeatedly recreated, we can maintain the tread of continuity between its incarnations by each time associating it with the same Cargo.

The circular reference is no longer tricky to create and maintain. The Cargo FACTORY will be changed to no longer attach an empty Delivery History to new instances. Database space can be reduced slightly, and the actual number of persistent objects might be reduced considerably, which is a limited resource in some object databases. If the common usage pattern is that the user seldom queries for the status of a Cargo until it arrives, then a lot of unneeded work will be avoided altogether.

<!-- p. 126 -->

On the other hand, if we are using an object database, traversing an association or an explicit collection is probably much faster than a REPOSITORY query. If the access pattern includes frequent listing of the full history, rather than the occasional targeted query of last position, the performance tradeoff might favor the explicit collection. And remember that the added feature (“What is on this Carrier Movement?”) hasn’t been requested yet, and may never be, so we don’t want to pay much for that option.

These kinds of alternatives and design tradeoffs are everywhere, and I could come up with lots of examples just in this little simplified system. But the important point is that these are degrees of freedom within the same model. By modeling VALUES, ENTITIES, and their AGGREGATES as we have, we have reduced the impact such design changes have. For example, in this case all changes are encapsulated within the Cargo’s AGGREGATE boundary. It also required the addition of Handling Event Repository, but did not call for any redesign of the Handling Event itself (although some implementation changes might be involved, depending on details of the REPOSITORY framework).

### Primitive Constructors for the Handling Event

Every class must have primitive constructors that are passed, in some form, the desired attributes and return the new instance. The Handling Event constructor must take a Cargo and a Carrier Movement as arguments.

```java
public HandlingIncident(Cargo c, CarrierMovement m, Time t) {
loaded = c;
loadedOnto = m;
timeStamp = t;
}
```

Another constructor could be used for handling other than loading.

```java
public HandlingIncident(Cargo c, Time t)
```

### MODULES in the Shipping Model

So far we’ve been looking at so few objects that the modularity is not an issue. Now let’s look at a little bigger part of a shipping model (though still simplified, of course) to see its organization into MODULES will affect the model.

This next diagram shows a model neatly partitioned by a hypothetical enthusiastic reader of this book.

<!-- p. 127 -->

  *[Diagram text: Entities]*
*

  *[Diagram text: Customer Contact]*
  *[Diagram text: Location]*
  *[Diagram text: Invoice]*
  *[Diagram text: role]*
  *[Diagram text: from to]*
  *[Diagram text: Cargo]*
  *[Diagram text: Customer]*
cargoId **Agreement** * *

  *[Diagram text: Bill of Lading weight]*
: Pricing Model * **Leg**

  *[Diagram text: Haz Mat Code]*
  *[Diagram text: id]*
  *[Diagram text: load]*
  *[Diagram text: {Agreement may constrain route}]*
  *[Diagram text: unload]*
* *

  *[Diagram text: Currency]*
*

  *[Diagram text: Handling Step Equipment]*
* *

  *[Diagram text: Values]*
  *[Diagram text: Pricing]*
  *[Diagram text: Money]*
  *[Diagram text: Model]*
  *[Diagram text: 0..1 Equipment]*
  *[Diagram text: Itinerary]*
  *[Diagram text: Inventory]*
  *[Diagram text: {Itinerary must satisfy specification}]*
  *[Diagram text: Tranport]*
  *[Diagram text: Schedule]*
  *[Diagram text: Route Specification]*
  *[Diagram text: origin]*
  *[Diagram text: destination]*
  *[Diagram text: customs clearance (opt)]*
  *[Diagram text: Services]*
  *[Diagram text: Route Finder]*
> **[Figure 7.7 — p. 127]** `(fig-7-7)`

This is a variation on the infrastructure driven packaging problem raised in Chapter ##. In this case, the objects have been grouped according to the pattern each follows. The result is that objects are crammed together that conceptually have little relationship (low cohesion), and associations run willy-nilly between all the MODULES (high coupling). The

<!-- p. 128 -->

packages tell a story, but it is not the story of shipping; it is the story of what the developer was reading at the time.

Partitioning by pattern may seem like an obvious error, but it is not really any less sensible than separating persistent objects from transient ones or any other methodical scheme that is not grounded in the meaning of the objects.

Instead, we should be looking for the cohesive concepts and focusing on what we want to communicate to others on the project. As with smaller-scale modeling decision, there are many ways to do it. Here is a straightforward one.

  *[Diagram text: Customer]*
  *[Diagram text: Billing]*
  *[Diagram text: Customer]*
  *[Diagram text: Agreement]*
* **Pricing**

  *[Diagram text: Customer Contact Invoice]*
  *[Diagram text: Model]*
  *[Diagram text: : Pricing Model]*
  *[Diagram text: Money Currency]*
  *[Diagram text: {Agreement may constrain route}]*
  *[Diagram text: Shipping]*
  *[Diagram text: role]*
  *[Diagram text: Cargo Route Specification]*
  *[Diagram text: cargoId origin]*
  *[Diagram text: weight destination]*
  *[Diagram text: customs clearance (opt) Tranport]*
  *[Diagram text: Haz Mat Code Router]*
  *[Diagram text: Schedule]*
  *[Diagram text: {Itinerary must satisfy specification}]*
* **Leg** *

0..1 *

  *[Diagram text: Itinerary]*
  *[Diagram text: id from]*
  *[Diagram text: Location]*
  *[Diagram text: load to]*
  *[Diagram text: Bill of Lading unload]*
* * * **Equipment**

  *[Diagram text: Handling Step Equipment]*
  *[Diagram text: Inventory]*
> **[Figure 7.8 — p. 128]** `(fig-7-8)`

Our company does shipping for customers so that we can bill them. Our sales and marketing people deal with customers, and make agreements with them. The operations people do the shipping, getting the cargo to its specified destination. The back-office takes care of billing, submitting invoices according to the pricing in the agreement. That’s one story I can tell with this set of MODULES.

This is one intuitive breakdown. It could be refined, certainly, in successive iterations, but it is now aiding MODEL-DRIVEN DESIGN and contributing to the UBIQUITOUS LANGUAGE.

<!-- p. 129 -->

### New Feature: Allocation Checking

Now the first major new functions are going to be added. In this design we will reabstract the domain of an external system and hide it behind an ANTICORRUPTION LAYER (a pattern discussed in Chapter ##).

The sales division of the imaginary shipping company uses other software to manage client relationships, sales projections, and so forth. One feature supports yield management by allowing them to allocate how much cargo of specific types they will attempt to book based on the type of goods, the origin and destination, or any other factor they may choose that can be entered as a category name. These constitute goals of how much will be sold of each type, so that more profitable types of business will not be crowded out by less profitable cargoes, while at the same time avoiding under-booking, (not fully utilizing their shipping capacity) or excessive overbooking (so that so much cargo gets bumped that it affects customer relationships).

Now they want this to be integrated with the booking system. When a booking comes in, they want it checked against these allocations to see if it should be accepted.

The information needed resides in two places, which will have to be queried by the booking application coordinator so that it can either accept or reject the requested booking. A first stab might look like this.

> **[Figure 7.9 — p. 129]** `(fig-7-9)`

The anti-corruption layer pattern should be applied, giving us a façade and adapter to control the interface to the sales management system. We could call it something like “Sales Management Interface”. This would allow us to hide all the mechanics of talking to the other program and give us a global access point. But we would be missing an opportunity to recast the problem along lines more useful to us. Instead, lets give it a name related to its responsibility in our system, and call it “Allocation Manager”, and present it as a SERVICE. All services related to allocation will be channeled through here.

If some other integration is needed (for example, using the sales management system’s customer database instead of our own customer repository), another façade can be created with services fulfilling that responsibility. The lower level “Sales Management Interface” might be useful for shared machinery of talking to the other program, but it would be hidden behind the other façade(s), and wouldn’t show up in the domain design.

Now, what kind of interface are we going to supply that can answer the question, “How much of this type of Cargo may be booked?” The tricky issue is to define what “type” it is,

<!-- p. 130 -->

since our domain model does not categorize cargoes yet. In the sales management system, this is just a set of category key words, and we could conform to this. We could pass a collection of strings in as an argument. But we would be passing up another opportunity – this time, to reabstract the domain of the other system. Let’s do a little domain modeling.

An analysis pattern (see Chapter 11) that addresses this kind of problem is theENTERPRISE SEGMENT, described by [Fowler96], p64. An ENTERPRISE SEGMENT is a set of dimensions that define a way of breaking down a business. These dimensions could include all those mentioned above and also time dimensions, such as month-to-date. Using this concept in our model of allocation makes the model more expressive and simplifies the interfaces. The Enterprise Segment will appear in our domain model and design as an additional value object which will have to be derived for each Cargo.

> **[Figure 7.10 — p. 130]** `(fig-7-10)`

It will be necessary for the Allocation Manager to translate between Enterprise Segments and the category names of the external system. The Cargo Repository must also provide a query based on enterprise segment. In both cases, collaboration with the Enterprise Segment object can be used to perform the operations without breaching the Segment’s encapsulation and complicating their own implementations. (Notice that the Cargo Repository is answering a query with a count, rather than a collection of instances

There are still a few problems with this design. We have given the Booking Application Coordinator the job of applying a business rule, which is a domain responsibility and shouldn’t be performed by an application coordinator. Also, it isn’t clear who is responsible for deriving the Enterprise Segment. Both of these seem to belong to the Allocation Manager.

<!-- p. 131 -->

> **[Figure 7.11 — p. 131]** `(fig-7-11)`

The interface of the Allocation Manager is the only part that needs to be considered in the rest of the domain design. It does have its own internal design, which can present opportunities. One worth contemplating is making the objects responsible for deriving enterprise segment relocatable. If there is communications overhead from going to the sales management system (which may be on another server) it would be useful to cache on the client the data and behavior needed to derive this value, which should be relatively static compared to the allocations themselves. Flexible deployment is an important design goal in distributed systems.

The only serious constraint imposed by this integration will be that the sales system mustn’t use dimensions that the Allocation Manager can’t turn into Enterprise Segments. (Without Enterprise Segment, the same constraint would take the form that the sales system mustn’t use dimensions that the Cargo Repository can’t use in a query. This is feasible, but the sales system spills into other parts of our domain, whereas in this design, the Cargo Repository need only be designed to handle Enterprise Segment, and changes in the sales system ripple only as far as the Allocation Manager, which was conceived as a façade in the first place.)

That’s it. This integration could have turned our simple, conceptually consistent design into a tangled mess, but now, using ANTI-CORRUPTION LAYER, SERVICE and ENTERPRISE SEGMENT, we have integrated the functionality of the Sales Management System into our booking system cleanly, enriching the domain.

A final design question: Why not give Cargo the responsibility of deriving the Enterprise Segment. At first glance it seems elegant, if all the data the derivation is based on is in the Cargo, to make it a derived attribute of Cargo. Unfortunately, it is not that simple. Enterprise Segments are defined arbitrarily to divide along lines useful for business strategy. The same ENTITIES could be segmented differently for different purposes. We are deriving the segment for a particular cargo for `booking allocation purposes, but it could have a completely different Enterprise Segment for tax accounting purposes. Even the allocation enterprise segment could change if the sales management system is reconfigured because of a new sales strategy. So the Cargo would have to know about the Allocation Manager, which is well outside its conceptual responsibility, and it would be laden with methods for deriving specific types of enterprise segment. Therefore, the responsibility for deriving this value lies properly with the object that knows the rules for segmentation, rather than the object that has the data that those rules are applied to. Those rules could be split out into a separate “strategy” object, which could be passed to a Cargo to allow it to derive an Enterprise Segment. That seems to go beyond the

<!-- p. 132 -->

requirements we have here, but it would be an option for a later design and shouldn’t be a very disruptive change.
