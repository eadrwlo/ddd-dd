<!-- source_file: ch05-model-expressed-in-software.md | pages: 60-87 -->
<!-- part: Part II: Building Blocks of a Model-Driven Design -->

<!-- p. 60 -->

# 5. A Model Expressed in Software

To compromise in implementation without losing the punch of a MODEL-DRIVEN DESIGN requires a reframing of the basics. Connecting model and implementation has to be done at the detail level. This chapter focuses on those individual model elements, getting them in shape to support the activities in later chapters.

This will start with the issues of designing and streamlining associations. Associations between the objects are simple to draw and conceive, but a potential quagmire to implement. They illustrate how crucial detailed implementation decisions are to the viability of a MODEL-DRIVEN DESIGN.

Turning to the objects themselves, but continuing the scrutiny of the relationship of detailed model choices and implementation concerns, I’ll focus on making distinctions among the three patterns of model elements that express the model: ENTITIES, VALUE OBJECTS and SERVICES.

Defining objects that capture concepts of the domain seems very intuitive on the surface, but serious challenges are lurking in the shades of meaning. Certain distinctions have emerged that clarify the meaning of model elements and tie into a body of design practices for carving out specific kinds of objects.

Does an object represent something with continuity and identity -- something that is tracked through different states or even across different implementations? Or is it an attribute that describes the state of something else? This is the basic distinction between an ENTITY and a VALUE OBJECT. Defining objects that clearly follow one pattern or the other makes the objects less ambiguous and lays out the path to specific choices for robust design.

Then there are those aspects of the domain that are more clearly expressed as actions or operations, rather than as objects. Although it is a slight departure from object-oriented modeling tradition, it is often best to express these as SERVICES, rather than forcing responsibility for an operation onto some ENTITY or VALUE OBJECT. A SERVICE is something that will be done for a client on request. In the technical layers of the software there are many SERVICES. They emerge in the domain also, when some activity is modeled that corresponds to something the software must do, but not to state, as with an object.

Also, there are guidelines for staying on course when you are forced to deal with the messy realities of implementation, where the purity of the object model must be compromised, as for storage in a relational database.

Finally, a discussion of MODULES will drive home the point that every design decision should be motivated by some insight into the domain. The ideas of high-cohesion and low coupling, often thought of as technical metrics, can be applied to the concepts themselves. In a MODEL-DRIVEN DESIGN, MODULES are part of the model, and should reflect concepts in the domain.

This chapter brings together these building blocks, which embody the model in software. These ideas are conventional, and the modeling and design biases that follow from them have been written about before. But framing them in this context will help a developer create detailed components that will serve the priorities of domain-driven design when tackling the larger model and design issues. Also, developers need a sense of the basic principles in order to stay on course through the inevitable compromises.

<!-- p. 61 -->

## Associations

The interaction between modeling and implementation is particularly tricky with the associations between objects.

For every traversable association in the model there is a mechanism with the same properties.

A model that shows an association between a customer and a sales representative corresponds to two things. On one hand, it abstracts a relationship developers deemed relevant between two real people. On the other hand, it corresponds to an object pointer between two Java objects, or an encapsulation of a database lookup, or some comparable implementation.

For example, a one-to-many association might be implemented as a collection in that instance variable. But the design is not necessarily so direct. There may be no collection; an accessor method may query a database to find the appropriate records and instantiate objects based on them. Both of these designs would reflect the same model. The design has to specify a particular traversal mechanism whose behavior is consistent with the association in the model.

In real life, there are lots of many-to-many associations, and many are naturally bi-directional. The same tends to be true of early forms of a model as we brainstorm and explore the domain. But these general associations complicate implementation and maintenance. A generic many-to-many relationship is uncommunicative as well as difficult to implement.

There are at least three ways of making associations more tractable:

♦♦♦

Imposition of a traversal direction

• Addition of a qualifier, effectively reducing multiplicity

♦♦♦

Elimination of non-essential associations

It is important to constrain relationships as much as possible. Bi-directional associations are tricky to implement, and they also mean that both objects can only be understood together. When application requirements do not require traversal in both directions, adding a traversal direction reduces interdependence and simplifies the design. Understanding the domain may reveal a natural directional bias.

The United States has had many presidents, as have many other countries. This is a bi-directional, one-to many relationship. Yet, we seldom would start out with the name “George Washington” and ask the question, “Which country was he president of?” Pragmatically, we can reduce it unidirectional association, traversable from country to president. This actually reflects insight into the domain as well as making a more practical design. It captures the understanding that one direction of the association is much more meaningful and important than the other. It keeps the “Person” class independent of the far less fundamental concept of “President”.

  *[Diagram text: Country Country]*
  *[Diagram text: president president]*
* *

  *[Diagram text: Person Person]*
> **[Figure 4.3: Constraining traversal direction of a many-to-many association effectively reduces it’s implementation to — p. 61]** `(fig-4-3)`

one-to-many -- a much easier design.

<!-- p. 62 -->

Very often, deeper understanding leads to a “qualified” relationship. Looking deeper into presidents, we realize that (except in a civil war, perhaps) a country only has one president at a time. This qualifier reduces the multiplicity to one-to-one, and explicitly embeds an important rule into the model. Who was president of the United States in 1790? George Washington.

  *[Diagram text: Constrained associations communicate more knowledge and are more practical designs.]*
  *[Diagram text: Country Country]*
  *[Diagram text: period]*
  *[Diagram text: president]*
  *[Diagram text: president]*
*

  *[Diagram text: Person Person]*
> **[Figure 4.4 — p. 62]** `(fig-4-4)`

Of course, the ultimate simplification is to eliminate an association altogether, if it is not essential to the job at hand or the fundamental meaning of the model objects.

Consistently constraining associations in ways that reflect the bias of the domain not only makes those associations more communicative and simpler to implement. It also means that when the bi-directionality of a relationship is a semantic characteristic of the domain, and needed for application functionality, its presence also conveys something.

### Example: Associations in a Brokerage Account

  *[Diagram text: Brokerage Account Investment]*
*

  *[Diagram text: account number stock symbol]*
  *[Diagram text: number of shares]*
  *[Diagram text: Customer]*
  *[Diagram text: social security number]*
  *[Diagram text: name]*
> **[Figure 4.5 — p. 62]** `(fig-4-5)`

### One Java implementation of Brokerage Account in this model would be

```java
public class BrokerageAccount {
String accountNumber;
Customer customer;
Set investments;
// Constructors, etc. ommitted.
public Customer getCustomer() {
return customer;
}
public Set getInvestments() {
```

<!-- p. 63 -->

```java
return investments;
}
}
```

But if we need to fetch the data from a relational database, another implementation, equally consistent with the model, would be

```java
Table: BROKERAGE_ACCOUNT
ACCOUNT_NUMBER CUSTOMER_SS_NUMBER
Table: CUSTOMER
SS_NUMBER NAME
Table: INVESTMENT
ACCOUNT_NUMBER STOCK_SYMBOL AMOUNT
public class BrokerageAccount {
String accountNumber;
String customerSocialSecurityNumber;
// Omit constructors, etc.
public Customer getCustomer() {
String sqlQuery =
"SELECT * FROM CUSTOMER WHERE SS_NUMBER=’"+customerSocialSecurityNumber+“’”;
return QueryService.findSingleCustomerFor(sqlQuery);
}
public Set getInvestments () {
String sqlQuery =
"SELECT * FROM INVESTMENT WHERE BROKERAGE_ACCOUNT=’"+accountNumber+”’”;
return QueryService.findInvestmentsFor(sqlQuery);
}
}
(NOTE: The QueryService, a utility for fetching rows from the database and
creating objects, is simple for explaining examples, not necessarily a good design
for a real project.)
```

Let’s refine the model by qualifying the association between Brokerage Account and Investment, reducing its multiplicity. This says there can only be one investment per stock.

<!-- p. 64 -->

  *[Diagram text: Brokerage Account Investment]*
  *[Diagram text: account number stock stock symbol]*
  *[Diagram text: number of shares]*
  *[Diagram text: Customer]*
  *[Diagram text: social security number]*
  *[Diagram text: name]*
> **[Figure 4.6 — p. 64]** `(fig-4-6)`

This wouldn’t be true of all business situations (e.g. if the lots need to be tracked), but, whatever the particular rules, as constraints on associations are discovered they should be included in the model and implementation. They make the model more precise and the implementation easier to maintain.

The Java implementation could become

```java
public class BrokerageAccount {
String accountNumber;
Customer customer;
Map investments;
// Omitting constructors, etc.
public Customer getCustomer() {
return customer;
}
public Investment getInvestment(String stockSymbol) {
return (Investment)investments.get(stockSymbol);
}
}
```

And a SQL based implementation would be

```java
public class BrokerageAccount {
String accountNumber;
String customerSocialSecurityNumber;
//Omitting constructors, etc.
public Customer getCustomer() {
String sqlQuery = "SELECT * FROM CUSTOMER WHERE SS_NUMBER=’"
+ customerSocialSecurityNumber + “’”;
return QueryService.findSingleCustomerFor(sqlQuery);
}
public Set getInvestment(String stockSymbol) {
String sqlQuery = "SELECT * FROM INVESTMENT "
+ "WHERE BROKERAGE_ACCOUNT=’" + accountNumber + “’”
+ "AND STOCK_SYMBOL=’" + stockSymbol +”’”;
return QueryService.findInvestmentsFor(sqlQuery);
}
}
```

<!-- p. 65 -->

## ENTITIES (AKA REFERENCE OBJECTS)

Many objects are not fundamentally defined by their attributes, but by a thread of continuity and identity.

♦♦♦

A landlady sued me, claiming major damages to her property. The papers I was served described an apartment with holes in the walls, stains on the carpet and a noxious liquid in the sink that gave off caustic fumes that had caused the kitchen wallpaper to peal. The court documents named me as the tenant responsible for the damages, identifying me by name and by my then-current address. This was confusing to me, since I had never even visited that ruined place.

After a moment, I realized that it must be a case of mistaken identity. I called the plaintiff and told her this, but she didn’t believe me. The former tenant had been eluding her for months. How could I prove that I was not the same person who had cost her so much money? I was the only Eric Evans in the phone book.

Well, the phone book turned out to be my salvation. Since I had been living in the same apartment for two years, I asked her if she still had the previous year’s book. After she found it and verified that my listing was the same (right next to my namesake’s listing), she realized that I was not the person she wanted to sue, apologized, and promised to drop the case.

Computers are not that resourceful. A case of mistaken identity in a software system leads to data corruption and program errors.

There are special technical challenges here, which I’ll discuss in a bit, but first let’s look at the fundamental issue: Many things are defined by their identity, and not by any attribute. In our typical conception, a person (to continue with the non-technical example) has an identity that stretches from birth to death and even beyond. That person’s physical attributes transform and ultimately disappear. The name may change. Financial relationships come and go. There is not a single attribute of a person that cannot change; yet the identity persists. Am I the same person I was at age 5? This kind of metaphysical question is important in the search for effective domain models. Slightly rephrased: Does the user of the application care if I am the same person I was at age 5?

In a software system for tracking accounts due, that modest “customer” object may have a more colorful side. It accumulates status by prompt payment, or is turned over to a bill-collection agency for failure to pay. It may lead a double-life in another system altogether when the sales force extracts customer data into

<!-- p. 66 -->

its contact management software. In any case, it is unceremoniously squashed flat to be stored in a database table. When new business stops flowing from that source, the customer object will be retired to an archive, a shadow of its former self.

Each of these forms of the customer is a different implementation based on a different programming language and technology. But when a phone call comes in with an order, it is important to know: Is this the customer who has the delinquent account? Is this the customer that Jack (a particular sales representative) has been working with for weeks? Is this a completely new customer?

A conceptual identity has to be matched between multiple implementations of the objects, its stored forms, and real-world actors like the phone caller. Attributes may not match. A sales representative may have entered an address update into the contact software, which is just being propagated, to accounts-due. Two customer contacts may have the same name. In distributed software, multiple users could entering data from different sources, causing update transactions to propagate through the system to be reconciled in different databases asynchronously.

Object modeling tends to lead us to focus on the attributes of an object, but the fundamental concept of an ENTITY is an abstract continuity threading through a lifecycle and even multiple forms.

**Some objects are not defined primarily by their attributes. They represent a thread of identity that runs through time and often across distinct representations. Sometimes such an object must be matched with another object even though attributes differ. An object must be distinguished from other objects even though they might have the same attributes. Mistaken identity can lead to data corruption.**

An object defined primarily by its identity is called an “ENTITY”2. ENTITIES have special modeling and design considerations. They have lifecycles that can radically change their form and content, while a thread of continuity must be maintained. Their identities must be defined so that they can be effectively tracked. Their class definitions, responsibilities, attributes and associations should revolve around who they are, rather than the particular attributes they carry. Even for ENTITIES that don’t transform so radically or have such complicated lifecycles, applying the semantic category leads to more lucid models and more robust implementations.

Of course, most “ENTITIES” in a software system are not people or entities in the usual sense of the word. They are things important to the application user that have continuity through a lifecycle and distinctions independent of attributes.

The issue of identity is confused by the fact that object-oriented languages build “identity” operations into every object (e.g. the ‘= =’ operator in Java). These operations determine if two references point to the same object by comparing their location in memory or by some other mechanism. In this sense, every object instance has identity. In the domain of, say, creating a Java runtime environment or a technical framework for caching remote objects locally, every object instance may indeed be an ENTITY. But this identity mechanism means very little in other application domains.

In a banking application, two deposits of the same amount to the same account on the same day are still distinct transactions, so they have identity and are ENTITIES. On the other hand, the amount attributes of those two transactions are probably instances of some money object. These values have no identity, since there is no usefulness in distinguishing them. In fact, some objects can have the same identity without having the same attributes, or even, necessarily, being of the same class. When the bank customer is reconciling the transactions of the bank statement with the transactions of the check registry, the task is, specifically, to match transactions that have the same identity, even though the dates are recorded differently (the bank clearing date being later than the date on the check). The check number serves as a

2 A model ENTITY is not the same thing as a Java “Entity Bean”. Entity Beans were meant as a framework for implementing ENTITIES, more or less, but it hasn’t worked out that way. Most ENTITIES will be implemented as ordinary objects. Regardless of how they are implemented, ENTITIES are a fundamental distinction in a domain model.

<!-- p. 67 -->

unique identifier in this case. Deposits, and cash withdrawals, which don’t have an identifying number can be trickier.

In the examples above, apartment tenants and customers, the identity is significant outside a particular software system. This is true in many cases, such as people, cities, cars, or lottery tickets, but sometimes the identity is only important in the context of the system, such as the identity of computer processes.

Therefore,

**When an object is distinguished by its identity, rather than its attributes, make this primary to its definition in the model. Keep the class definition simple and focused on lifecycle continuity and identity. Define a means of distinguishing each object regardless of its form or history. Be alert to requirements to match by attributes. Define an operation that is guaranteed to produce a unique result for each object, possibly by attaching a symbol that is guaranteed unique. This means of identification may come from the outside, or may be an arbitrary identifier created by and for the system, but it must correspond to the identity distinctions in the model. The model must define what it means to be the same thing.**

Identity is not intrinsic to things in the world, it is a meaning superimposed because it is useful. In fact, the same real-world thing might or might not be represented as an ENTITY in a domain model.

An application for booking seats in a stadium might treat seats and attendees as ENTITIES. In the case of assigned seating, in which each ticket has a seat-number on it, the seat is an ENTITY. Its identifier is the seat number, which is unique within the stadium. The seat may have many other attributes, such as its location, whether the view is obstructed, and the price, but only the seat number, or a unique row and position, is used to identify and distinguish seats.

On the other hand, if the event is “general admission”, meaning ticket-holders sit wherever they find an empty seat, there is no need to distinguish individual seats. Only the total number of seats is important. Although the seat numbers are still engraved on the physical seats, there is no need for the software to track them, and, in fact, it would be an error in the model to associate specific seat numbers with tickets, since there is no such constraint at the event. Then seats are not ENTITIES, and no identifier is needed.

♦♦♦

### Modeling ENTITIES

ENTITIES are defined by their identities. Attributes are attached and change. Therefore, strip the ENTITY object’s definition down to the most intrinsic characteristics, particularly those that identify it, or are commonly used to find or match it. Separate other characteristics into other objects associated with the core ENTITY.

<!-- p. 68 -->

  *[Diagram text: Attributes associated with identity stay with the ENTITY]*
  *[Diagram text: Customer Customer]*
  *[Diagram text: Business Line]*
  *[Diagram text: customerID customerID]*
  *[Diagram text: name name product category]*
  *[Diagram text: average sales volume contact phone average sales volume]*
  *[Diagram text: product category contact address]*
  *[Diagram text: Sales Contact Sales Contact]*
  *[Diagram text: sales representative sales representative]*
  *[Diagram text: priority priority]*
  *[Diagram text: contact phone]*
  *[Diagram text: contact address]*
> **[Figure 5.1 — p. 68]** `(fig-5-1)`

The name does not define a person’s identity, but it is often used as part of the means of determining it.

Many would dispute moving phone and address into Customer. It depends on how Customers are typically matched or distinguished. If a Customer has many contact phone numbers for different purposes, then the phone number is not associated with identity and should stay with the Sales Contact. The customerID is the one and only identifier of the ENTITY, but the phone number, name and address would often be used to find or match a

### Customer.

Beyond those, look for the attributes that characterize the object. These VALUE OBJECTS are the next pattern in this chapter.

In addition to identity related responsibilities, ENTITIES tend to have major conceptual responsibilities that they fulfill by coordinating operations of objects they own. ENTITY objects will also need operations for these activities.

### Designing the Identity Operation

Each ENTITY must have an operational way of establishing its identity with another object; distinguishable even from another object with the same descriptive attributes. An identifying attribute must be guaranteed to be unique within the system however that system is defined -- even if distributed, even when objects are archived.

Object-oriented languages have “identity” operations that determine if two references are to the same object by comparing their location in memory, but this kind of identity is so fragile that, in most technologies for persistent storage of objects, every time an object is retrieved from a database a new instance is created, and so this identity is lost. Every time an object is transmitted across a network, a new instance is created on the destination, and this identity is lost. The problem can be even worse when multiple versions of the same object exist in the system, as when updates propagate through a distributed database. Even with frameworks that simplify these technical problems, the fundamental issue exists: How do you know that two objects represent the same conceptual entity? The definition of identity emerges from the model. Defining it demands understanding of the domain.

Sometimes certain data attributes, or combinations of attributes can be guaranteed to be, or simply constrained to be, unique within the system, and this provides a unique key for the ENTITY. Daily newspapers might be identified by the name of the newspaper, the city and the date of publication. (But watch out for extra editions and name changes!)

<!-- p. 69 -->

When there is no true unique key made of the attributes of an object, the most common solution is to attach to each instance a symbol (such as a number or string) that is unique within the class. Once this ID symbol is obtained and stored as an attribute of the ENTITY, it is designated immutable. It must never change, even if the development system is unable to directly enforce this rule. For example, the ID attribute is preserved as the object gets flattened into a database and reconstructed. Sometimes a technical framework helps with this, but otherwise it just takes engineering discipline.

Sometimes, the uniqueness of the ID must be enforced beyond the computer system’s boundaries. For example, if medical records are being exchanged among hospitals that have separate computer systems, ideally the patient ID will be the same in both hospitals and there will never be duplication. IDs assigned by the government, such as social security numbers, are often used, along with many other sources and systems. Such methods are not foolproof. Not everyone has a Social Security number (children and non-US residents, especially), and many people object to its use for privacy reasons. Telephone numbers can change. For these reasons, specially assigned identifiers are often used (e.g. frequent flier numbers). In any case, when an external ID is necessary, the users have the responsibility for supplying IDs and ensuring uniqueness, and they must be provided with adequate tools to handle exceptions that arise.

Often the ID is generated by the system. The generation algorithm must guarantee uniqueness within the system, which can be a challenge with concurrent processing and in distributed systems.

When the ID is automatically generated, the user may be uninterested in it. Often it is needed only internally, as would be the case in a contact management application that lets the user find records by a person’s name. The program needs to be able to distinguish two contacts with exactly the same name in a simple, unambiguous way. They will be shown to the user as separate items, but the ID may not be shown. The user will distinguish them on the basis of their company or location, etc.

Finally, there are cases where a generated ID is of interest to the users. When I ship a package through a parcel delivery service, I’m given a tracking number, generated by their software, that I can use to identify and follow up on my package. When I book airline tickets or reserve a hotel, I’m given confirmation numbers that are unique IDs for the transaction.

Seeing all these technical problems, it is easy to loose sight of the underlying conceptual problem: What does it mean for two objects to be the same thing? It is easy enough to stamp each object with an ID, or to write an operation that compares two instances, but if these ID’s or operations don’t correspond to some meaningful distinction in the domain, they just confuse matters more. This is why identity-assigning operations often involve human input. Checkbook reconciliation software may offer likely matches, but the user is expected to make the final determination.

The goal here is to point out when the considerations arise, so that developers are aware they have a problem to solve and know how to narrow their concerns down to the critical areas. Then they can work out a solution, possibly employing techniques that are out of the scope of this book. The key is to recognize that identity concerns emerge from the model. Often, the means of identification does too.

<!-- p. 70 -->

## VALUE OBJECTS

Many objects have no conceptual identity. These objects describe some characteristic of a thing.

♦♦♦

If a child is drawing, he cares about the color of the marker he chooses. He may care about the sharpness of the tip. But if there are two markers of the same color and shape, he won’t care which he uses. If a marker is lost and replaced by another of the same color from a new pack, he can resume his work unconcerned about the switch.

Ask the child about the various drawings on the refrigerator and he will quickly distinguish those he made from those his sister made. He and his sister have useful identities, as do their complete drawings. But imagine how complicated it would be if he had to track which lines in a drawing were made by each marker. Drawing would no longer be child’s play.

Since the most conspicuous objects in a model are usually ENTITIES, and it is so important to track their identity, it is natural to start thinking about assigning an identity to all domain objects. Sometimes frameworks are created to assign every object a unique ID. Extra analytical effort goes into working out foolproof ways of tracking objects across distributed systems and in database storage.

This can be costly in terms of system performance, as the system has to cope with all that tracking, and many possible performance optimizations are ruled out. Equally important, it muddles the model, forcing all objects into the same mold, and tacking on misleading artificial identities.

**Tracking the identity of ENTITIES is essential, but attaching identity to other objects can hurt system performance, add analytical work, and muddle the model by making all objects look the same.**

**Software design is a constant battle with complexity. We must make distinctions so that any special handling is applied only where necessary.**

**However, if we think of this category of object as just the absence of identity, we haven’t added much to our toolbox or vocabulary. In fact, these objects have characteristics of their own, and their own significance to the model. These are the objects that describe the nature of things.**

<!-- p. 71 -->

An object that represents a descriptive aspect of the domain that has no conceptual identity is called a VALUE OBJECT. VALUE OBJECTS are instantiated to represent elements of the design that we care about only for what they are, not who they are.

Colors are an example of VALUES OBJECTS that are provided in the base libraries of many modern development systems, as are strings and numbers. (You don’t care which “4” you have or which “Q”.) These basic examples are simple, but VALUE OBJECTS are not necessarily simple. For example, a color mixing program might have a rich model in which enhanced color objects could be combined to produce other colors. These colors could have complex algorithms for collaborating to derive the new resulting VALUE OBJECT.

A VALUE OBJECT can be an assemblage of other objects. In software for designing house plans, an object could be created for each window style. This “window style” could be incorporated into a “window” object along with height and width as well as rules governing how these attributes can be changed and combined. These windows are intricate VALUE OBJECTS made up of other VALUE OBJECTS. They in turn would be incorporated into larger elements of a plan, such as “wall” objects.

VALUE OBJECTS can even reference ENTITIES. For example, if I ask an online map service for a scenic driving route from San Francisco to Los Angeles, it might derive a route object linking L.A. and San Francisco via the Pacific Coast Highway. That route object would be a VALUE, even though the three objects it references (two cities and a highway) are all ENTITIES.

VALUE OBJECTS are often passed as parameters in messages between objects. They are frequently transient, created for an operation and then discarded. VALUE OBJECTS are used as attributes of ENTITIES (and other VALUES). A person may be modeled as an ENTITY with an identity, but that person’s name is a VALUE.

**When you care only about the attributes of an element of the model, classify it as a VALUE OBJECT. Making it express the meaning of attributes it conveys and give it related functionality. Treat the VALUE OBJECT as immutable. Don’t give it any identity and avoid the design complexities necessary to maintain ENTITIES.**

The attributes that make up a value object should form a conceptual whole3. For example, street, city, and postal code shouldn’t be separate attributes of a Person object. They are part of a single, whole address, which makes a simpler Person, and a more coherent VALUE OBJECT.

  *[Diagram text: An attribute should be conceptually whole]*
  *[Diagram text: Customer Customer]*
  *[Diagram text: customerID customerID]*
  *[Diagram text: name name]*
  *[Diagram text: street address]*
  *[Diagram text: city]*
  *[Diagram text: state]*
  *[Diagram text: Address]*
  *[Diagram text: street]*
  *[Diagram text: city]*
  *[Diagram text: state]*
> **[Figure 5.2 — p. 71]** `(fig-5-2)`

<<BEGIN SIDEBAR>>

3 The WHOLE VALUE pattern, by Ward Cunningham.

<!-- p. 72 -->

### Is “Address” a VALUE OBJECT? Who’s asking?

In software for a mail-order company, an address is needed to confirm the credit card, and to address the parcel. But if the customer has a roommate who also orders from the same company, it is not particularly important to realize they are in the same location. Address is a VALUE OBJECT.

In software for the postal service, intended to organize delivery routes, the country could be formed into a hierarchy of regions, cities, postal zones and blocks, terminating in individual addresses. These address objects would derive their zip code from their parent in the hierarchy, and if the postal service decided to reassign postal zones, all the addresses within would go along for the ride. Address is an ENTITY.

In software for the electric utility company, an address corresponds to a destination for their lines and service. Roommates do not order separate electrical service, and if they did, the company would need to realize it. Address is an ENTITY. Or… “Dwelling” could be an ENTITY, with an attribute of address. Then Address is a VALUE OBJECT.

<<END SIDEBAR>>

### Designing VALUE OBJECTS

We don’t care which instance we have of a VALUE OBJECT, and this lack of constraints gives us design freedom that can be used to simplify the design or optimize performance. This mainly involves making choices about copying, sharing, and immutability.

If two people have the same name, that does not make them the same person, or interchangeable. But the object representing the name is interchangeable since only the spelling of the name matters. A name object could be copied from the first person object to the second.

In fact, the two person objects might not need their own name instances. The same name object could be shared between the two person objects (each with a pointer to the same name instance) with no change in their behavior or identity. That is, until some change is made to the name of one person. Then the other person’s name would change also! To protect from this, in order for an object to be safely shared, it must be immutable, meaning it cannot be changed except by full replacement.

The same issues arise when an object passes one of its attributes to another object as an argument or return value. Anything could happen to the wandering object while it is out of control of its owner. The VALUE could be changed in a way that corrupts the owner, by violating the owner’s invariants. This is avoided by making the passed object immutable, or by passing a copy.

These extra options for performance tuning can be important because VALUE OBJECTS tend to be numerous. The example of the house design software hints at this. If each electrical outlet is a separate VALUE OBJECT, there might be a hundred of them in a single version of a single house plan. But, if all outlets are considered interchangeable, we could share just one instance of an outlet and point to it a hundred times (an example of FLYWEIGHT, [GHJV95]). In large systems, this kind of effect can be multiplied by thousands, and such an optimization can make the difference between a usable system and one that slows to a crawl, choked on millions of redundant objects.

This is just one example of an optimization trick that is not available for ENTITIES.

The economy of copying versus sharing depends on the implementation environment. While copies may clog up the system with huge numbers of objects, sharing can slow down a distributed system. When a copy is passed between two machines, one message is sent and the copy lives independently on the receiving machine. But if a single instance is being shared, only a reference is passed, requiring a message back to the object for any interaction.

Sharing is best restricted to cases where it is most valuable and least troublesome.

• When saving space or object count in the database is critical.

♦♦♦

When communication overhead is low (e.g. centralized server).

• When the shared object is strictly immutable.

<!-- p. 73 -->

<<Begin Sidebar>>

### Special Cases: When to Allow Mutability

Immutability is a great simplifier in an implementation, making sharing and reference passing safe. It is also consistent with the meaning of a value. If the value of an attribute changes, you use a different VALUE OBJECT, rather than modifying the existing one. Even so, there are cases when performance considerations will favor allowing a VALUE OBJECT to be mutable. Forces that would lead to that decision are:

♦♦♦

If the VALUE is frequently changed

♦♦♦

If object creation or deletion is expensive

♦♦♦

If replacement (rather than modification) will disturb clustering (as discussed in the example above)

♦♦♦

If there is not much sharing of VALUEs, or if such sharing is forgone to improve clustering or for some other reason Just to reiterate: If a VALUE’s implementation is to be mutable, then it must not be shared. Whether you will be sharing or not, design VALUE OBJECTS as immutable when you can -- that is unless some of the reasons above are strong.

<<END Sidebar>>

Immutability of an attribute or object can be declared in some languages and environments and not in others. These features are helpful for communication of the design decision, but not essential. Many of the distinctions we are making in the model cannot be explicitly declared in the implementation with most current tools and programming languages. You can’t declare ENTITIES, for example, and have an identity operation automatically enforced. The lack of direct language support for a conceptual distinction does not mean that it is not useful. It just means that more discipline is needed maintain the rules that are only implicit in the implementation. Communication can be augmented by naming conventions, selective documentation, and lots of discussion.

As long as a VALUE OBJECT is immutable, change management is simple, since there isn’t any change except full replacement. Immutable objects can be freely shared, as in the electrical outlet example. If garbage collection is reliable, deletion is just a matter of dropping all references to the object. When a VALUE OBJECT is designated immutable in the design, developers are free to make decisions about issues such as copying and sharing on purely technical basis, secure in the knowledge that the application does not rely on particular instances of the objects.

### Example: Tuning a database with VALUE OBJECTS

I’ll give one example of a purely technical performance tuning decision to demonstrate the usefulness of a model and design that sharply define what is constrained and leaves as much as possible unconstrained. This may be a little hard to follow for those unfamiliar with database technology, but don’t worry. This is not a book about specific technologies, and following this example isn’t essential. This example is making the point that on real projects decisions have to be made based on specific technologies, and the model can make this easier and safer by avoiding unneeded constraints and by clearly defining the constraints that are in place.

Databases, at the lowest level, have to place data in a physical location on a disk, and it takes time for physical parts to move around and read that data. Sophisticated databases attempt to cluster these physical addresses so that related data can be fetched from the disk in a single physical operation.

If an object is referenced by many other objects, some of those objects will not be located nearby (on the same page), requiring an additional physical operation to get the data. By making a copy, rather than sharing a reference to the same instance, a VALUE OBJECT that is acting as an attribute of many ENTITIES can be stored on the same page as each ENTITY that uses it. This technique of storing multiple copies of the same data is called

<!-- p. 74 -->

“denormalization” and is often used when access time is more critical than storage space or simplicity of maintenance.

In a relational database, you might want to put a particular VALUE in the table of the ENTITY that owns it, rather than creating an association to a separate table. In a distributed system, holding a reference to a VALUE OBJECT on another server is probably wasteful; instead, a copy of the whole object should be passed to the other server. We can freely make these copies because no identity tracking is needed for VALUE OBJECTS.

### Designing associations that involve VALUE OBJECTS

Most of the earlier discussion of associations applies to ENTITIES and VALUE OBJECTS alike. The fewer and simpler the associations in model, the better.

But, while bi-directional associations between ENTITIES may be hard to maintain, bi-directional associations between two VALUE OBJECTS just make no sense. Without identity, it is meaningless to say that an object points back to the same VALUE OBJECT that points to it. The most you could say is that it points to an object that is equal to the one pointing to it, but you would have to enforce that invariant somewhere. And although you could do this, and set up pointers going both ways, it is hard to think of examples where it is useful. Try to completely eliminate bi-directional associations between VALUE OBJECTS. If, in the end, something like that seems necessary, rethink the decision to declare the object a VALUE OBJECT in the first place. Maybe it has an identity that hasn’t been explicitly recognized yet.

<!-- p. 75 -->

## SERVICES

Sometimes, it just isn’t a thing.

There are cases where the clearest and most pragmatic design includes operations that do not conceptually belong to an object. Rather than forcing the issue, we can follow the natural contours of the problem space and include SERVICES in the model.

♦♦♦

There are important domain operations that can’t find a natural home in an ENTITY or VALUE OBJECT. Some of these are intrinsically activities or actions, not things, but since our modeling paradigm is objects, we try to fit them into objects anyway.

Now, the more typical mistake is to give up on fitting the behavior into an appropriate object, gradually slipping toward procedural programming. But when we force an operation into an object that doesn’t fit the object’s definition, the object loses its conceptual clarity and becomes hard to understand or refactor. Complex operations can easily swamp a simple object, obscuring its role. And these operations often draw together many domain objects, coordinating them and putting them into action; the added responsibility will create dependencies on all those objects, tangling concepts that could be understood independently.

Sometimes these services masquerade as model objects, appearing as objects with no meaning beyond doing some operation. These “doers” end up with names ending in “Manager” and the like, and have no state of their own, nor any meaning in the domain beyond the operation they host. Still, at least this gives these distinct behaviors a home without messing up a real model object.

**Some concepts from the domain aren’t natural to model as objects. Forcing then required domain functionality to be assigned as a responsibility of an ENTITY or VALUE either distorts the definition of a model based object or adds meaningless artificial objects.**

A SERVICE is an operation offered as an interface that stands alone in the model, without encapsulating state as ENTITIES and VALUE OBJECTS do. SERVICES are a common pattern in technical frameworks, but they can also apply in the domain layer.

<!-- p. 76 -->

The name “service” emphasizes the relationship with other objects. Unlike ENTITIES and VALUE OBJECTS, it is defined purely in terms of what it can do for a client. A SERVICE tends to be named for an activity, rather than an entity, a “verb” rather than a “noun”. A SERVICE can still have an abstract, intentional definition; it just has a different flavor than the definition of an object. A SERVICE should still have a defined responsibility, and that responsibility and the interface fulfilling it should be defined in terms of the domain language. Operation names should come from the UBIQUITOUS LANGUAGE or be introduced into it. Parameters and results should be domain objects.

SERVICES should be used judiciously and not allowed to strip the ENTITIES and VALUE OBJECTS of all their behavior. But, when an operation is actually an important domain concept, a SERVICE forms a natural part of a MODEL-DRIVEN DESIGN. Declared in the model as a SERVICE, rather than as a phony object that doesn’t actually represent anything, the standalone operation will not mislead anyone.

A good SERVICE has three characteristics:

♦♦♦

The operation relates to a domain concept that is not a natural part of an ENTITY or VALUE OBJECT.

♦♦♦

The interface is defined in terms of other elements of the domain model.

♦♦♦

The operation is stateless.

Statelessness here means that any client can use any instance of the SERVICE without regard to the instance’s individual history. The execution of the SERVICE will use information that is accessible globally, and may even change that global information (have side-effects). But it does not hold state of its own that affects its behavior, as most domain objects do.

**When a significant process or transformation in the domain is not a natural responsibility of an ENTITY or VALUE OBJECT, add an operation to the model as a standalone interface declared as a SERVICE. Define the interface in terms of the language of the model and make sure the operation name is part of the UBIQUITOUS LANGUAGE. Make the SERVICE stateless.**

♦♦♦

### SERVICES and the Isolated Domain Layer

Although the focus here is on those SERVICES that have an important meaning in the domain in their own right, of course services are not used only in the domain layer. It takes care to distinguish SERVICES that belong to the domain layer from those of other layers, and to factor responsibilities to keep that distinction sharp.

Most SERVICES discussed in the literature are the purely technical and belong in the infrastructure layer. Domain and application SERVICES collaborate with these. For example, a bank might have an application that sends out an email to a customer when an account balance falls below a specific threshold. The interface that encapsulates the email system, and perhaps alternate means of notification, is a SERVICE in the infrastructure layer. Technical SERVICES should lack any business meaning at all. It can be harder to distinguish application SERVICES from domain SERVICES. The application layer is responsible for ordering the notification. The domain layer is responsible for determining if a threshold was met, though this probably does not call for a SERVICE, since it fits the responsibility of the account object.

That banking application could be responsible for funds transfers. If a SERVICE were devised to make appropriate debits and credits for a funds transfer, that capability would belong in the domain layer. Funds transfer has a meaning in the banking domain language, and involves fundamental business logic.

Many SERVICES are built on top of the populations of ENTITIES and VALUES, behaving like scripts that organize the potential of the domain to actually get something done. ENTITIES and VALUE OBJECTS are often too fine-grained to provide a convenient access to the capabilities of the domain layer. Here we encounter a very fine line between the domain layer and the application layer. For example, if the banking application can convert and export our transactions into a spreadsheet file for us to analyze, this is an application

<!-- p. 77 -->

SERVICE. There is no meaning of “file formats” in the domain of banking, and there are no business rules involved

On the other hand, a feature that can transfer funds from one account to another is a domain SERVICE because it embeds significant business rules (crediting and debiting the appropriate accounts, for example) and because a “funds transfer” is a meaningful banking term. In this case, the SERVICE does not do much on its own; it would ask the two account objects to do most of the work. But to put the “transfer” operation on Account is awkward, since it involves two accounts and some global rules. We might like to create a Funds Transfer object to represent the two entries plus the rules and history around the transfer.

But we are still left with calls to SERVICES in the interbank networks. Besides, in most development systems it is awkward to make a direct interface between a domain object and external resources. We dress up those external services with a FAÇADE that would take inputs in terms of the model, perhaps returning a Funds Transfer object as its result. But whatever intermediaries we might have, and even though they don’t belong to us, those SERVICES are carrying out domain responsibility of funds transfer.

Partitioning Services into Layers

Application Funds Transfer App Service: 1.Digests input (e.g. XML request), 2.sends message to domain service for fulfillment, 3.listens for confirmation, 4.decides to send notification using infrastructure service.

Domain Funds Transfer Domain Service: Interacts with necessary Account and Ledger objects, making appropriate debits and credits, supplies confirmation of result (transfer allowed or not, etc.)

Infrastructure Send Notification Service: Sends emails, letters, etc. as directed by application.

### Granularity

Although the pattern discussion emphasized the expression of a concept as a service, this pattern is also valuable as a means of controlling granularity in the interfaces of the domain layer, as well as decoupling clients from the ENTITIES and VALUE OBJECTS.

Medium-grain, stateless SERVICES can be easier to reuse in large systems because they encapsulate significant functionality behind a simple interface. Also, fine-grained objects can lead to inefficient messaging in a distributed system.

And, as previously discussed, fine-grained domain objects can contribute to knowledge leaks from the domain into the application layer, where the domain object’s behavior is coordinated. The complexity of dealing with a highly detailed interaction ends up being handled in the application layer allowing domain knowledge to creep into the application or user interface code and be lost from the domain layer. The judicious introduction of domain services can help keep the bright line between layers.

This pattern favors interface simplicity over client control and versatility. It provides a medium-grain of functionality very useful in packaging components of large or distributing systems. And sometimes it is the most natural way to express a domain concept.

### Access to Services

Distributed system architectures, such as J2EE and CORBA, provide special publishing mechanisms for SERVICES, with conventions for their use, and they add distribution and access capabilities. But such frameworks are not always in use on a project, and even when they are, they are likely to be overkill when the motivation is just a logical separation of concerns.

<!-- p. 78 -->

The means of providing access to the SERVICE is not as important as the design decision to carve off specific responsibilities. The “doer” objects may be a satisfactory as implementers of a service’s interface. A very simple SINGLETON[GHJV95] style access can be written easily. Coding conventions can make it clear that these objects are just delivery mechanisms for service interfaces, and not meaningful domain objects. The elaborate architectures should be used when there is a real need to distribute the system or otherwise draw on the framework’s capabilities.

<!-- p. 79 -->

## MODULES (AKA PACKAGES)

MODULES are an old, established design element. There are technical considerations, but cognitive overload is the primary motivation for modularity. MODULES give people two views of the model. They can look at detail within a MODULE without being overwhelmed by the whole, or they can look at relationships between MODULES in views that exclude interior detail.

The MODULES in the domain layer should emerge as a meaningful part of the model, telling the story of the domain on a larger scale.

♦♦♦

**Everyone uses MODULES, but few treat them as a full-fledged part of the model. Code gets broken down by all sorts of categories, from aspects of the technical architecture to developer’s work assignments. Even developers who refactor a lot, tend to content themselves with MODULES conceived early in the project.**

**It is a truism that there should be low coupling between MODULES and high cohesion within them. Explanations of coupling and cohesion tend to make them sound like technical metrics, to be judged mechanically based on the distributions of associations and interactions. Yet it isn’t just code being divided into MODULES, but concepts. There is a limit to how many things a person can think about at once (hence low coupling). Incoherent fragments of ideas are even harder to understand than an undifferentiated soup of ideas (hence high cohesion).**

Low coupling and high cohesion are general design principles that apply as much to individual objects as to MODULES, but they are particularly important at this larger grain of modeling and design. These terms have been around for a long time. One patterns-style explanation can be found in [Larman 1998].

Whenever two model elements are separated into different modules, the relationships between them become less direct than they were, which increases the overhead of understanding their place in the design. Low coupling between MODULES minimizes this cost, and makes it possible to analyze the contents of one MODULE with a minimum of reference to others that interact.

The elements of a good model have synergy. Well-chosen MODULES bring together elements of the model with particularly rich conceptual relationships. This high cohesion of objects with related responsibilities allows modeling and design work to concentrate within a single MODULE, a scale of complexity a human mind can easily handle.

Modules and the smaller elements should coevolve. Modules tend to be chosen to organize an early form of the objects. After that, the objects tend to change in ways that keep it in the bounds of the existing module definition. Refactoring modules is typically more work and disruption than refactoring classes, and probably should be as frequent. But, just as model objects tend to start out naïve and concrete and gradually transform to reveal deeper insight, modules can become subtle and abstract. Letting the modules reflect changing understanding of the domain will also allow more freedom for the objects within them to evolve.

Like everything else in a domain-driven design, MODULES are a communications mechanism. The meaning of the objects being divided needs to drive the choice of MODULES. When you place some classes together in a MODULE, you are telling the next developer who looks at your design to think about them together. If your model is telling a story, the MODULES are chapters. The name of the MODULE conveys its meaning. These names enter the UBIQUITOUS LANGUAGE. “Now let’s talk about the ‘customer’ module,” you might say to a business expert, and the context is set for your conversation.

Therefore,

<!-- p. 80 -->

**When choosing MODULES, focus on conceptual cohesion and telling the story of the system. If this results in tight coupling between MODULES, look to see if an overlooked concept would bring the elements together in a coherent MODULE, or if a change in model concepts would disentangle them. Seek low coupling in the sense of concepts that can be understood and reasoned about independently of each other.**

**The MODULE should reflect insight into the domain. Refine the model until the concepts partition according to high-level domain concepts and the corresponding code is decoupled as well. Give the MODULES names that become part of the UBIQUITOUS LANGUAGE.**

Looking at conceptual relationships is not an alternative to the technical measures. They are different levels of the same issue, and both have to be accomplished. But model-focused thinking produces a deeper solution, rather than an incidental one. And, when there has to be a tradeoff, it is best to go with the conceptual clarity, even if it means more references between MODULES or occasional ripple effects when changes are made to a MODULE. Developers can handle these problems if they understand the story the model is telling them.

♦♦♦

<<BEGIN SIDEBAR>>

### Agile MODULES

The MODULES need to co-evolve with the rest of the model. This means that the MODULES will be refactored along with the model and code. This often doesn’t happen. Changing MODULES tends to require widespread updates to the code. It can be disruptive to team communication. It can even throw a monkey wrench into development tools, such as source code control systems. As a result, MODULE structures and names often reflect much earlier forms of the model than the classes do.

This inertia gets compounded. Inevitable early mistakes in MODULE choices lead to high coupling, which makes it hard to refactor. The lack of refactoring just keeps increasing the inertia.

Particular development tools and programming systems exacerbate the problem. For example, in Java, a package must be imported into each class that is dependent on it, mixing two scales, whereas a modeler probably thinks of packages as depending on other packages. This means that changing a package requires attention to class level detail in other parts of the system. To make matters worse, common coding conventions encourage the import of specific classes. Resulting in code like this:

```java
ClassA1
import packageB.ClassB1;
import packageB.ClassB2;
import packageB.ClassB3;
import packageC.ClassC1;
import packageC.ClassC2;
import packageC.ClassC3;
…
```

In whatever development technology the implementation will be based on, look for ways of minimizing the work of refactoring MODULES. In Java, there is no escape from importing into individual classes, but you can at least import entire packages at a time, reflecting the intention that packages are highly cohesive units while simultaneously reducing the effort of changing package names.

```java
ClassA1
import packageB.*;
```

<!-- p. 81 -->

```java
import packageC.*;
…
```

This communicates more than the voluminous list of classes above because it conveys the intent to create a dependency on those particular MODULES. If there really is only one class to be used, and the local MODULE doesn’t seem to have a conceptual dependency on the other MODULE, then maybe one of the classes doesn’t belong in its MODULE.

<<END SIDEBAR>>

### The Pitfalls of Infrastructure Driven Packaging

Strong forces on our packaging decisions come from technical frameworks. Some of these are helpful, while others need to be resisted.

One of the best is the division of infrastructure and user interface code into separate groups of packages, leaving the domain layer physically separated into its own set of packages.

On the other hand, “tiered” architectures can fragment the implementation of the model objects. Some frameworks create tiers by spreading the responsibilities of a single domain object into multiple objects and then placing those objects in separate packages. For example, with J2EE a common practice is to place data and data access into an “entity bean” while placing associated business logic into a “session bean”. In addition to the implementational complexity of each component, this separation immediately robs an object model of cohesion. One of the most fundamental concepts of objects is to encapsulate data with the logic that operates on that data. It is not fatal, since both components could be viewed as an implementation of a single model element, but, to make matters worse, the entity and session beans are often separated into different packages. At that point, the effort of viewing the various objects and mentally fitting them back together as a single conceptual ENTITY is just too great, and we lose the connection between the model and design. Best practice is to use EJBs at a larger-grain than ENTITY objects, reducing the downside of separating tiers. But fine-grain objects are often split into tiers also.

For example, these problems arose on a rather smart project where each conceptual object was actually broken into four tiers. Each division had a good rationale. The tier was a data persistence layer, handling mapping and access to the relational database. Then came a layer that handled behavior intrinsic to the object in all situations. Next was a layer for superimposing application-specific functionality. The fourth tier was meant as a public interface, decoupled from all the implementation below. This scheme was a bit too complicated, but the layers were well defined and there was some tidiness to the separation of concerns. We could have lived with mentally connecting all the physical objects making up one conceptual object. The separation of aspects even helped, at times. In particular, having the persistence code moved out removed a lot of clutter.

But, on top of all this, the framework required each tier to be in a separate set of packages, named according to a convention that identified the tier. This took up all the mental room for partitioning. As a result, that domain developers tended to avoid making too many MODULES (each of which was multiplied by four) and hardly ever changed one, since the effort of refactoring a MODULE was prohibitive. Worse, the effort of hunting down all the data and behavior that defined a single conceptual class was so difficult (combined with the indirectness of the layering) that developers didn’t have much mental space left to think about models. The application was delivered, but with an anemic domain model that basically fulfilled the database access requirements of the application, with behavior supplied by a few SERVICES. The leverage that should have derived from MODEL-DRIVEN DESIGN was limited because the code did not transparently reveal the model and allow a developer to work with it.

This kind of framework design is attempting to address two legitimate issues. One is the logical division of concerns: One object has responsibility for database access, another for business logic, etc. This makes it easier to understand the functioning of each tier (on a technical level) and makes it easier to switch out layers. The trouble is that the cost to application development is not recognized. This is not a book on

<!-- p. 82 -->

framework design, so I won’t go into alternative solutions to that problem, but they do exist. And even if there were no options, it would be better to trade this off for a more cohesive domain layer.

The other motivation for these packaging schemes is the distribution of tiers. This could be a strong argument if the code actually gets deployed on different servers. Usually it does not. The flexibility is sought just in case it is needed. On a project that hopes to get leverage from MODEL-DRIVEN DESIGN, this sacrifice is too great.

The costs of elaborate technically driven packaging schemes are:

♦♦♦

If the frameworks partitioning conventions pull apart the elements implementing the conceptual objects, the code no longer reveals the model.

♦♦♦

There is only so much partitioning a mind can stitch back together, and if the framework uses it all up, the domain developers lose their ability to chunk the model into meaningful pieces.

It is best to keep things simple. Choose a minimum of technical partitioning rules that are essential to the technical environment or actually aid development. For example, decoupling complicated data persistence code from the behavioral aspects of the objects may make refactoring easier.

**Unless there is a real intention to distribute code on different servers, keep all the code that implements a single conceptual object in the same MODULE, if not the same object.**

We could have come to the same conclusion by drawing on the old standard “high cohesion/low coupling”. The connections between an “object” implementing the business logic and the one responsible for database access are so extensive that the coupling is very high.

There are other pitfalls where framework design or just conventions of a company or project can undermine MODEL-DRIVEN DESIGN by obscuring the natural cohesion of the domain objects, but the bottom line is the same. The restrictions, or just the large number of required packages, rules out the use of other packaging schemes that are tailored to the needs of the domain model.

**Use packaging to separate the domain layer from other code. Otherwise, leave as much freedom as possible to the domain developers to package the domain objects in ways that support their model and design choices.**

One exception arises when code is generated based on a declarative design (discussed in Chapter 10). In that case, the developers do not need to read the code, and it is better to put it into a separate package so that it is out of the way, not cluttering up the design elements developers actually have to work with.

♦♦♦

Modularity becomes more critical as the design gets bigger and more complex. This section presents the basic considerations. Much of Part III: Strategic Design, provides approaches to packaging and breaking down big models and designs, and ways to give people focal points to guide understanding.

The ENTITIES, VALUE OBJECTS and their associations, along with a few domain SERVICES and the organizing MODULES are points of direct correspondence between the implementation and the model. The objects, pointers and retrieval mechanisms in the implementation must map to model elements fairly straightforwardly. If it they do not, clean up the code and/or go back and change the model.

It is important to resist the temptation to add anything to these objects that does not closely relate to the concept they represent. These design elements have their job to do: expressing the model. There are other domain related responsibilities that must be carried out and other data that must be managed in order to make the system work, but they don’t go in these objects. The next chapter will discuss some supporting objects that fulfill the technical responsibilities of the domain layer, such as defining database searches and encapsulating complex object creation. Employing these four patterns produces an implementation that expresses a model. But the lifecycle of objects demands more of both the model and the design, which is the subject of the next chapter.

<!-- p. 83 -->

Each concept from the domain model should be reflected in an element of implementation. This does not mean forcing everything into an object mold. Chapter 9 will discuss the modeling of unconventional types of concepts using object technology. There are also entire other model paradigms supported by tools, such as rules engines. Projects have to make pragmatic tradeoffs between them. These other tools and techniques are means to the end of a MODEL-DRIVEN DESIGN, not alternatives to it.

<!-- p. 84 -->

## Modeling Paradigms

MODEL-DRIVEN DESIGN calls for an implementation technology in tune with the particular modeling paradigm being applied. Many such paradigms have been experimented with, but only a few have been widely used in practice. At present, the dominant paradigm is object-oriented design, and most complex projects these days set out to use objects. This predominance has come about for a variety of reasons, some intrinsic to objects, some circumstantial, and others passed on the advantages that come from wide usage itself.

### Why the Object Paradigm Predominates

Many of the reasons teams choose the object paradigm are not technical, or even intrinsic to objects. Intrinsically, object modeling does strike a nice balance of simplicity and sophistication.

If a modeling paradigm is too esoteric, not enough developers will master it, and they will use it badly. If the non-technical members of the team can’t grasp at least the rudiments of the paradigm, they will not understand the model and the UBIQUITOUS LANGUAGE will be lost. The fundamentals of object-oriented design seem to come naturally to most people. While some developers miss the subtleties of modeling, even non-technologists can follow a diagram of an object model.

Yet, simple as the concept of object modeling is, it has proven rich enough to capture important domain knowledge. And it was supported from the outset by development tools that allowed a model to be expressed in software.

At this point, the object paradigm also has some significant cicumstancial advantages deriving from maturity and wide-spread adoption. Without mature infrastructure and tool support, a project gets side- tracked into technological R&D, delaying and diverting resources away from application development and introducing technical risks. Some technologies don’t play well with others, and it may not be possible to integrate with industry standard solutions, forcing the team to reinvent common utilities. But over the years many of these problems have been solved for objects, or made irrelevant by wide-spread adoption. (Now it falls on other approaches to integrate with main-stream object technology.) Most new technologies provide the means to integrate with the popular object-oriented platforms. This makes integration easier and even leaves open the option of mixing in subsystems based on other modeling paradigms (discussed later in this chapter).

Equally important is the maturity of the developer community and the design culture itself. A project that adopts a novel paradigm may be unable to find developers with expertise in the technology, or with the experience to create effective models in the chosen paradigm. It may not be feasible to educate them in a reasonable amount of time because the patterns for making the most of the paradigm and technology haven’t gelled yet. Perhaps the pioneers of the field are effective but haven’t yet published their insights in an accessible form.

Objects are already understood by a community of thousands of developers, project managers, and all the other specialists involved in a project.

The risks of working in an immature paradigm can be illustrated by a story from an object-oriented project of only a decade ago. In the early-1990s this project committed itself to several cutting edge technologies including use of an object-oriented database on a large scale. It was exciting. People on the team would proudly tell visitors that we were deploying the biggest database this technology had ever been used for. When I joined the project, different teams were spinning out object-oriented designs and storing their objects in the database effortlessly. But gradually the realization crept upon us that we were beginning to absorb a significant fraction of the database’s capacity… with test data! The actual database would be dozens of times larger. The actual transaction volume would be dozens of times higher. Was it impossible to use this technology for this application? Had we used it improperly? We were out of our depth.

Fortunately, we were able to bring into the team one of a handful of people in the world with the skills to extricate us from the problem. He named his price and we paid it. There were three sources of the problem.

<!-- p. 85 -->

First, the off-the-shelf infrastructure provided with the database simply didn’t scale up to our needs. Second, storage of fine-grain objects turned out to be much more costly than we had realized. Third, parts of the object model had such a tangle of interdependencies that contention became a problem with a relatively small number of concurrent transactions.

With the help of this hired expert, we enhanced the infrastructure. The team, now aware of the impact of fine-grained objects, began to find models that worked better with this technology. And all of us deepened our thinking about the importance of limiting the web of relationships in a model, and began applying this new understanding to making better models with more decoupling between closely interrelated aggregates.

Several months were lost in this recovery, in addition to the earlier months spent going down a failed path. And this had not been the first setback resulting from the learning curve or the immaturity of the chosen technologies and our own lack of experience with it. Sadly, this project eventually retrenched and became quite conservative. To this day they use the exotic technologies, but for cautiously scoped applications that probably don’t really benefit from them.

## Contrast

A decade later, object-oriented technology is relatively mature. Most common infrastructure needs can be met with off-the-shelf solutions that have been used in the field. Mission critical tools come from major vendors, often multiple vendors, or from stable open-source projects. Many of these infrastructure pieces themselves are themselves widely enough used that there is a base of people who already understand them, as well as books explaining them, and so forth. The limitations of these technologies are fairly well understood, so that knowledgeable teams are less likely to overreach.

Other interesting modeling paradigms just don’t have this maturity. Some are too hard to master, and will never be used outside small specialties. Others have potential, but the technical infrastructure is still patchy or shaky, and few people understand the subtleties of creating good models for them. These may come of age, but they are not ready for most projects.

This is why most projects attempting MODEL-DRIVEN DESIGN at present are wise to use object-oriented technology as the core of their system. Nor are they locked into an object-only system. Because objects have become the mainstream of the industry, integration tools are available to connect with almost any other technology in current use.

Yet this doesn’t mean everyone should always restrict themselves to objects forever. Traveling with the crowd provides some safety, but it isn’t always the way to go.

Object models address a large number of practical software problems. There are, however, domains that are not natural to model as discrete elements. For example, intensely mathematical domains or domains where global logical reasoning dominates are examples that do not fit well into the object-oriented paradigm. Some projects try to have the best of both worlds, with varying results.

### Non-objects in an Object World

A domain model does not have to be an object model. MODEL-DRIVEN DESIGN is not specific to object- oriented programming, but it does work best when the implementation technology directly supports the modeling paradigm. For example, a project using Prolog as its implementation language would be driven by a model made up of logical rules and facts. Those cases where it is possible to make the design a mirror of the model provide opportunity to create the most lucid software. Some model paradigm dominates a project. Typically, as discussed above, it is objects, though it could be another.

There are cases where some specific parts of a domain are much easier to express in a paradigm other than the dominant one. When there are just a few isolated elements of a domain that otherwise conforms to the paradigm, developers we can do their best to model them in the same way. They can live with a few awkward objects in an otherwise consistent model. And, of course, if the greater part of the problem domain is more naturally expressed in another paradigm, it may make sense to switch paradigms altogether

<!-- p. 86 -->

and choose a different implementation platform. But when major parts of the domain seem to belong to different paradigms, there is an attraction to modeling each part in the paradigm that fits, using a mixture of tool-sets to support implementation.

Most new projects nowadays use objects as their basic paradigm of modeling and implementation, yet most have to face at least one major part of the system that does not fit easily into the object paradigm. Some of the most common are:

♦♦♦

Relational databases

♦♦♦

Business rules engines

♦♦♦

Workflow engines

♦♦♦

Complex mathematical models

This mixture of paradigms allows developers to model particular concepts with the style that best fits. But it is complicated, and it makes it much harder to keep the design strictly tied to a single model. When developers run up into difficulty seeing the coherent model embodied in the software, MODEL-DRIVEN DESIGN can go out the window, even as this mixture increases the need for it.

### Keeping to MODEL-DRIVEN DESIGN when paradigms are being mixed

This is a topic that deserves a book of its own. The goal of this section is merely to show that it isn’t necessary to give up MODEL-DRIVEN DESIGN, and that it is worth the effort to keep it. Rules engines will serve as an example of a technology sometimes mixed into an object-oriented application development project.

A knowledge-rich domain model contains explicit rules, yet the object paradigm lacks specific semantics for stating rules and their interactions. Although rules can be successfully modeled as objects, and often are, object encapsulation makes it awkward to apply global rules that cross the whole system. Rules engine technology is appealing because it promises to provide a more natural and declarative way to define rules, effectively allowing the rules paradigm to be mixed into the object paradigm. The logic paradigm is well developed and powerful and seems like a good complement to the strengths and weaknesses of objects.

But people don’t always get what they hope for out of rules engines. Some of the products just don’t work very well. When the technical problems are solved, there are more fundamental problems stemming from the lack of a seamless view of the program elements that express model concepts running between the two implementation environments. For example, an application can fracture into two – a very static data storage system using objects, and an ad hoc rules processing application that had lost almost all connection with the object model, therefore hard to understand or keep synchronized with the object system.

When the domain model is bridging two paradigms, it is crucial to keep it cohesive, showing the relationships between, in this example, the rules and the objects. When the implementation tools dictate that the domain be implemented in two separate environments, we become that much more dependent on a model made up of clear, fundamental concepts to hold the whole design together.

Applying the same language and the same model to both parts will help hold them together, even though their implementations are distinct. In the model, rules apply to objects or relationships between objects or their attributes. This connection can be maintained by meticulous consistency in the names applied in the two environments and attention to keeping those names in the UBIQUITOUS LANGUAGE.

The team has to find a single model that can work with both implementation paradigms. This is not easy, but it should be possible if the rules engine allows an expressive implementation of rules. This model is not going to be entirely object-oriented. Sometimes the fixation on a tool, like UML diagrams, leads people to distort the model to make it fit what can easily be drawn. UML does have some features for representing constraints, but where they are not sufficient, some other style of drawing, or simple English descriptions are better than tortuous adaptation of a drawing style intended for objects. In fact, if the implementation is very expressive, it greatly reduces the need for diagrams to explain the model. The diagram is not the model, and the limits of what can be drawn should not limit what we can achieve with a model.

<!-- p. 87 -->

It is important to continue to think in terms of models while working with rules. Otherwise, the data and the rules become unconnected. The rules in the engine end up more like little programs than conceptual rules in the domain model.

Other paradigm mixtures arise because some major part of the problem domain is not natural to model in the dominant paradigm. When the interdependence is small, a subsystem in the other paradigm can be encapsulated, such as a complex math calculation that simply needs to be called by an object. Other times the different aspects are more intertwined, as when the interaction of the objects is dependent on some mathematical relationships. Then a model must be devised with elements of both paradigms.

While a MODEL-DRIVEN DESIGN does not have to be object-oriented, it does depend on having an expressive implementation of the model constructs, be they objects, rules, or workflows. If the available tool does not facilitate that expressiveness, reconsider the choice of tools. An unexpressive implementation obviates the advantage of the extra paradigm

Rules of thumb for mixing non-object elements into a predominantly object-oriented system:

♦♦♦

Don’t fight the implementation paradigm. When modeling, find concepts that fit the paradigm that they will be implemented in.

♦♦♦

Lean on the UBIQUITOUS LANGUAGE. Even when there is no rigorous connection between tools, very consistent use of language can keep parts of the design from diverging.

• Be skeptical. Is the tool really pulling its weight? Just because you have some rules, that doesn’t necessarily mean you need the overhead of a rules engine. Rules can be expressed as objects if a little less neatly, and multiple paradigms complicate matters enormously.

The relational paradigm is a special case. The most common non-object technology, the relational database is also more intimately related to the object model than other components because it is acting as the persistent store of the data that makes up the objects themselves. This will be discussed in Chapter 6.
