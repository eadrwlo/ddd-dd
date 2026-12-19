<!-- source_file: ch04-isolating-the-domain.md | pages: 49-59 -->
<!-- part: Part II: Building Blocks of a Model-Driven Design -->

<!-- p. 49 -->

# Part II. Building Blocks of a Model-Driven DesignDesign

To keep the implementation crisp and in lock-step with the model, in spite of messy realities, calls for applying the best practices of object modeling and design. Domain-driven design involves a shift of emphasis of conventional ideas. The following chapters collect specific best practices of object modeling and cast them in the light of domain-driven design.

But the main point of this section is on the kind of decisions that keep the model and implementation aligned with each other, reinforcing each other’s effectiveness. This alignment requires attention to the detail of individual elements. Careful crafting at this small scale gives developers a steady platform to apply the modeling approaches of Parts III and IV

This book is not an introduction to object-oriented design. Nor does it propose radical design fundamentals. The design style largely follows the principle of “responsibility-driven design”, put forward in [WWW 1990] and updated in [WM 2003]. It also relies heavily (especially in Chapter 10) on the ideas of “design by contract”, described in [Meyer 1988]. It draws on the general background of other widely held best practices of object-oriented design, which are described in such books as [Larman 1998].

From that starting point, Part II looks at what it takes to keep a focus on the model in the face of bumpy realities that may seem to make those principles inapplicable. These techniques are organized as a “pattern language” (see Appendix 1). Sharing these standard patterns brings order to the design and makes it easy for team members to understand each other’s work. Using standard patterns also adds to the UBIQUITOUS LANGUAGE, which all team members can use to discuss model and design decisions.

Developing a good domain model is an art. But practical design and implementation of the individual elements of a model can be relatively systematic, and the modeling process is improved by clarity of distinctions and definitions within the model, and by isolating the domain design from the mass of other concerns in the software system.

Elaborate models only cut through complexity if care is taken with the fundamentals, producing detailed elements that can be confidently combined.

.

<!-- p. 50 -->

### Navigation Map of the Language of MODEL-DRIVEN DESIGN

```mermaid
flowchart LR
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
    VOs -->|"encapsulate creation with"| Factories
```

  *[Diagram text: REPOSITORIES]*
  *[Diagram text: access with]*
  *[Diagram text: SERVICES]*
  *[Diagram text: access with]*
  *[Diagram text: encapsulate with]*
  *[Diagram text: ENTITIES]*
  *[Diagram text: express model with]*
  *[Diagram text: act as root of]*
  *[Diagram text: express model with]*
  *[Diagram text: AGGREGATES]*
  *[Diagram text: express model with]*
  *[Diagram text: M -D VALUE OBJECTS]*
  *[Diagram text: ODEL RIVEN]*
  *[Diagram text: encapsulate with]*
  *[Diagram text: DESIGN]*
  *[Diagram text: encapsulate with]*
  *[Diagram text: encapsulate with]*
  *[Diagram text: isolate domain with]*
X

  *[Diagram text: mutually exclusive]*
  *[Diagram text: choices LAYERED encapsulate with]*
  *[Diagram text: ARCHITECTURE FACTORIES]*
  *[Diagram text: SMART UI]*
Part II presents a pattern language of current best practices for the basic construction of domain models. This diagram shows the patterns that will be presented in Part II, and gives a quick indication of how they relate to each other.

<!-- p. 51 -->

# 4. Isolating the Domain

The part of the software that specifically solves problems from the domain usually constitutes only a small portion of the software of a system, although its importance is disproportionate to its size. To apply our best thinking, we need to be able to look at the elements of our model and see them as a system, not be distracted by the process of picking them out of a much larger mix of objects, like identifying constellations in the sky. This requires decoupling the domain objects from other functions of the system so they are not lost in the mass and so domain concepts are not blurred and confused with concepts related to software technology.

Sophisticated techniques for this isolation have emerged. This is well-trodden ground, but it is so critical to the successful application of domain modeling principles that it must be reviewed briefly, from a domain- driven point of view.

<!-- p. 52 -->

## LAYERED ARCHITECTURE

```mermaid
flowchart TD
    UI["User Interface / Presentation Layer"] --> App["Application Layer (Thin task coordination, no business rules)"]
    UI --> Domain["Domain / Model Layer (Entities, Value Objects, Services, Aggregates)"]
    UI --> Infra["Infrastructure Layer (Persistence, Messaging, Technical Adapters)"]
    App --> Domain
    App --> Infra
    Domain --> Infra
```

In te U rf s e a r c e

A p p lic a tio n

D o m a in

In fr a s tr u c tu re

> **[Figure 4.1 — p. 52]** `(fig-4-1)`

For a shipping application to support the simple user act of selecting a cargo’s destination from a list of cities, there must be program code to draw a widget on the screen, query the database for all the possible cities, interpret the user’s input and validate it, associate the selected city with the cargo and commit the change to the database. All of this code is part of the same program, but only a little of it is related to the business of shipping.

Software programs involve design and code to carry out many different kinds of tasks. They take user input, carry out business logic, access databases, communicate over networks, display information to users, and so on. So the code involved in each program function can be substantial.

**In an object-oriented program, UI, database and other support code often gets written directly into the business objects. Additional business logic is embedded in the behavior of UI widgets and database scripts. This happens because it is the easiest way to make things work, in the short run.**

**When the domain related code is diffused through this large amount of other code, it becomes extremely difficult to see and to reason about. Superficial changes to the UI can actually change business logic. Changing business rules may require meticulous tracing of UI code, database code, or other program elements. Implementing coherent model-driven objects becomes impractical. Automated testing is awkward. With all those technologies and logic involved in each activity, a program must be kept very simple or it becomes impossible to understand.**

<!-- p. 53 -->

Creating programs that can handle very complex tasks calls for separation of concerns, allowing concentration on different parts of the design in isolation. At the same time, the intricate interactions within the system must be maintained in spite of the separation.

Many divisions of a system can be imagined, but through experience and convention, the industry has converged on LAYEREDARCHITECTURES, and specifically a few fairly standard layers. The metaphor of layering is so widely used that it feels intuitive to most people. Many good discussions of layering are available in the literature, sometimes in the format of a pattern as in [BMRSS96], pp. 31-51. The essential principle is that an element of a LAYER has dependencies only on other elements in the same layer or on elements of the layers “beneath” it. Communication upward must be through some indirect mechanism, which I’ll discuss a little later.

The value of layers is that each specializes in a particular aspect of a computer program. This allows more cohesive designs of each aspect, and makes these designs much easier to interpret. Of course, it is vital to choose layers that isolate the most important cohesive design aspects. Again, experience and convention has led to some convergence. While there are many variations, most successful architectures use some version of these four conceptual layers:

**User Interface** Responsible for showing information to the user and interpreting the user’s commands. The external actor might sometimes be another

**(aka Presentation Layer)**

computer system rather than a human user.

**Application Layer** Defines the jobs the software is supposed to do and directs the expressive domain objects to work out problems. The tasks this layer is responsible for are meaningful to the business or necessary for interaction with the application layers of other systems. This layer is kept thin. It does not contain business rules or knowledge, but only coordinates tasks and delegates work to collaborations of domain objects in the next layer down. It does not have state reflecting the business situation, but it can have state that reflects the progress of a task for the user or the program.

**Domain Layer** Responsible for representing concepts of the business, information about the business situation, and business rules. State that reflects the

**(aka Model Layer)**

business situation is controlled and used here, even though the technical details of storing it are delegated to the infrastructure. This layer is the heart of business software.

**Infrastructure Layer** Provide generic technical capabilities that support the higher layers: message sending for the application, persistence for the domain, drawing widgets for the UI, etc. The infrastructure layer may also support the pattern of interactions between the four layers through an architectural framework.

Some projects don’t make a sharp distinction between User Interface and Application. Others have multiple Infrastructure layers. But it is the crucial separation of the domain layer that enables MODEL-DRIVEN DESIGN.

Therefore,

**Partition a complex program into LAYERS. Develop a design within each LAYER that is cohesive and is dependent only on the layers below. Follow standard architectural patterns to provide loose coupling to the layers above. Concentrate all the code related to the domain model in one layer and isolate it from the user interface, application, and infrastructure code. The domain objects, free of the**

<!-- p. 54 -->

**responsibility of displaying themselves, storing themselves, managing application tasks, and so forth, can be focused on expressing the domain model. This allows a model to evolve rich enough and clear enough to effectively capture essential business knowledge and put it to work.**

Separating the domain from the infrastructure and user interface layers allows a much cleaner design of each layer. Isolated, they will be much less expensive to maintain, since they tend to evolve at different rates and respond to different needs. The separation also helps with deployment in a distributed system, by allowing different layers to flexibly be placed in different servers or clients, in order to minimize communication overhead and improve performance [Fowler96].

### Example: Partitioning Online Banking Functionality into Layers

An application provides various capabilities for maintaining bank accounts. One feature is funds transfer, where the user enters or chooses two account numbers and an amount of money and then initiates the transfer.

To make this example manageable, major technical features, most notably security, are omitted. The domain design is also oversimplified. (Realistic complexity would only increase the need for layered architecture.) Furthermore, the particular infrastructure implied here is only for example purposes—not a suggested design. But, given all those caveats, the responsibilities of the remaining functionality are in the appropriate layers.

  *[Diagram text: User Interface Application Domain Infrastructure]*
  *[Diagram text: :FundsTransfer Unit of Work]*
  *[Diagram text: transferController a123:Account a234:Account O-R Mapper]*
  *[Diagram text: Service Manager]*
  *[Diagram text: transfer(a123, a456, $100)]*
  *[Diagram text: beginTransaction()]*
  *[Diagram text: transferTo(a456, $100)]*
  *[Diagram text: credit($100)]*
  *[Diagram text: addToUnitOfWork(a234)]*
  *[Diagram text: confirm]*
  *[Diagram text: debit($100)]*
  *[Diagram text: collection contents: a123, a234]*
  *[Diagram text: addToUnitOfWork(a123)]*
  *[Diagram text: confirm commit()]*
  *[Diagram text: update(collection)]*
  *[Diagram text: Entire transaction fails if]*
  *[Diagram text: either credit or debit fails.]*
> **[Figure 4.2 — p. 54]** `(fig-4-2)`

Note that the domain layer, not the application layer, is responsible for fundamental business rules – in this case “every credit has a matching debit”.

The application also makes no assumptions about the source of the transfer request. The example initially described an application that presumably had entry fields and buttons for

<!-- p. 55 -->

account numbers, amounts and commands. But that user interface could be replaced by a wire request in XML without affecting the application or any of the lower layers. This is important not because projects frequently need to replace user interfaces with wire requests, but because a clean separation of concerns keeps the design of each layer easy to understand and maintain.

In fact, this diagram partially illustrates the problem of not isolating the domain. Because everything from the request to transaction control had to be included, the domain layer had to be dumbed down to keep the overall interaction simple enough to follow. If we were focused on the design of the isolated domain layer, we would have space on the page and in our heads for a model that better represented the domain’s rules, perhaps including ledgers, credit and debit objects, or monetary transaction objects.

### Relating the Layers

So far the discussion has focused on the separation of LAYERS and the way in which that improves the design of each aspect of the program, particularly the domain layer. But, of course, the LAYERS have to be connected. To do this without losing the benefit of the separation is the motivation of a number of patterns.

LAYERS are meant to be loosely coupled, with design dependencies in only one direction. Upper LAYERS can use or manipulate elements of lower ones straight-forwardly by calling their public interfaces, holding references to them (at least temporarily) and generally using conventional means of interactions. But when an object of a lower level needs to communicate upward (beyond answering a direct query) we need another mechanism, drawing on architectural patterns for relating layers such as callbacks or OBSERVERS [GHJV95].

The grandfather of patterns for connecting the UI to the application and domain layers is MODEL-VIEW- CONTROLLER (MVC). It was pioneered in the Smalltalk world back in the 1970s and has inspired many of the UI architectures that followed. [Fowler2002] discusses this pattern and several useful variations on the theme. [Larman98] discusses these concerns in the MODEL-VIEW SEPARATION PATTERN, and his APPLICATION COORDINATOR is one approach to connecting the application layer.

There are other styles connecting the UI and the application, and for our purposes they are all fine as long as they maintain the isolation of the domain layer, allowing domain objects to be designed without simultaneously thinking about the user interface that might interact with them.

The infrastructure layer usually does not initiate action in the domain layer. Being “below” the domain layer, it should have no specific knowledge of the domain it is serving. Indeed, such technical capabilities are most often offered as SERVICES. For example, if an application needs to send an email, some message- sending interface can be located in the infrastructure layer and the application layer elements can request the transmission of the message. This decoupling gives some extra versatility. The message-sending interface might be connected to an email sender, a fax sender or whatever is available. But the main benefit is simplifying the application layer, keeping it narrowly focused on its job – knowing when to send a message, but not burdened with how.

The application layer and domain layer call on the services provided by the infrastructure layer, and when the scope of a service has been well chosen and its interface well-designed, the caller can remain loosely coupled and uncomplicated by the elaborate behavior encapsulated by the interface.

But not all infrastructure is in the form of services callable from the higher layers. Some technical components are designed to directly support the basic functions of other layers (such as domain objects in the domain layer) and provide the mechanisms for them to relate (implementations of MVC and the like). Such an “architectural framework” has much more impact on the design of the other parts of the program.

### Architectural Frameworks

When infrastructure is provided in the form of SERVICES called on through interfaces, it is fairly intuitive how the layering works and how to keep the layers loosely coupled. But some technical problems call for

<!-- p. 56 -->

more intrusive forms of infrastructure. Frameworks that integrate many infrastructure needs often require the other layers to be implemented in very particular ways, as a subclass of a framework class or with structured method signatures. (It is counterintuitive that a subclass is in a higher layer that the parent class, but keep in mind which class reflects more knowledge of the other.) The best architectural frameworks solve complex technical problems while allowing the domain developer to concentrate on expressing a model. But they can easily get in the way, either by making too many assumptions that constrain domain design choices or by making the implementation so heavyweight that development slows down.

Some form of architectural framework usually is needed (though sometimes teams choose frameworks that don’t serve them very well). When applying a framework, the team needs to keep focused on the goal of an implementation that expresses a domain model and uses it to solve important problems. The team must seek ways of employing the framework to those ends. This may mean not using all the framework’s features. For example, early J2EE applications often implemented all domain objects as “entity beans”. This approach bogged down both performance and development pace. Instead, current best-practice is to use the J2EE framework for larger grain objects, implementing most business logic with generic Java objects. A lot of the downside of frameworks can be avoided by selectively applying them to solve difficult problems without looking for a one-size-fits-all solution. This keeps the implementation less coupled to the framework, which gives some flexibility in later design decisions, but more importantly, since many of the current frameworks are very complicated to use, keeps the business objects readable and expressive.

Architectural frameworks and other tools will continue to evolve that will automate or prefabricate more and more of the technical aspects of an application so that, increasingly, the effort of application development will be spent on modeling the core business problems, greatly improving productivity and quality. As we move in this direction, we must guard against our enthusiasm for technical solutions that straightjacket application developers.

## The Domain Layer is Where the Model Lives

LAYERED ARCHITECTURE is used in most systems today with various layering schemes. It can be valuable to other styles of development. However DOMAIN-DRIVEN DESIGN requires one particular layer to exist.

The domain model is a set of concepts. The “domain layer” is the manifestation of that model and all directly related design elements. The design and implementation of business logic constitute the domain layer. In a MODEL-DRIVEN DESIGN, the software constructs of the domain layer will mirror the model concepts.

It is not practical to achieve that correspondence when the domain logic is mixed with other concerns of the program. Isolating the domain implementation is a prerequisite for a domain-driven design.

<!-- p. 57 -->

## SMART UI ANTI-PATTERN

…That sums up the widely accepted LAYERED ARCHITECTURE pattern for object applications. But this separation of UI, application, and domain is so often attempted and so seldom accomplished that its negation deserves a discussion in its own right. The truth is that many software projects do take and should continue to take a much less sophisticated design approach that I call the SMART UI. But if that road is taken, most of what is in this book is not applicable. This is an alternate, mutually exclusive branch in the road, incompatible with the approach of domain-driven design. My interest is in the situations where the SMART UI does not apply, which is why I call it, with tongue in cheek, an “anti-pattern”. Discussing it here provides a useful contrast and will help clarify the circumstances that justify the more difficult path taken in the rest of the book.

♦♦♦

A project needs to deliver simple functionality, dominated by data-entry and display with few business rules. Staff is not composed of advanced object modelers.

**If an unsophisticated team with a simple project decides to try a MODEL-DRIVEN DESIGN with LAYERED ARCHITECTURE, they will have a difficult learning curve. They will have to master complex new technologies and stumble through the process of learning object modeling (which is challenging even with the help of this book!). The overhead of managing infrastructure and layers makes very simple tasks take longer. Simple projects come with short time lines and modest expectations. Long before they complete the assigned task, much less demonstrate the exciting possibilities of their approach, the project will have been canceled.**

**Even if they are given more time, they are likely to fail to master the techniques without expert help. And in the end, if they do surmount these challenges, they will have produced a simple system. Rich capabilities were never requested.**

This is not to say that a more experienced team would face the same tradeoffs. Their learning curve would be short and the extra time taken to manage layers reduces with experience. Also, projects with big ambitions need to start with simple functionality and work their way up. But even those first tentative steps will be MODEL-DRIVEN and isolate the domain layer. The point is that the approach advocated in the rest of this book pays off for ambitious projects, and requires strong skills. And not all projects are ambitious or can muster those skills.

Therefore, when circumstances warrant,

**Put all the business logic into the user interface. Chop the application into small functions and implement them as separate user interfaces, embedding the business rules into them. Use a relational database as a shared repository of the data. Use the most automated UI building and visual programming tools available.**

Heresy! The gospel (as advocated everywhere, including elsewhere in this book) is that domain and UI should be separate. In fact, it is difficult to apply any of the methods discussed later in this book without that separation. Therefore, this might be considered an “anti-pattern”, but it isn’t always, and it is important to understand why we want to separate application from domain, even including when we might not want to. In truth, there are advantages to the SMART UI and situations where it works best, which partially account for why it is so common.

Advantages

♦♦♦

Productivity is high and immediate for simple applications.

♦♦♦

Less capable developers can work this way with little training.

♦♦♦

Even deficiencies in requirements-analysis can be overcome by releasing a prototype to users and then quickly changing the product to fit their requests.

<!-- p. 58 -->

♦♦♦

Applications are decoupled from each other so that delivery schedules of small modules can be planned relatively accurately, and expansion of the system with additional, simple behavior is easy.

♦♦♦

Relational databases work well and provide integration at the data level.

♦♦♦

4-GL tools work well.

♦♦♦

When applications are handed off, maintenance programmers will be able to quickly redo portions they can’t figure out since the effects should be localized to the UI being worked on.

Disadvantages

♦♦♦

Integration of applications is difficult except through the database.

♦♦♦

There is no reuse of behavior and no abstraction of the business problem

♦♦♦

Rapid prototyping and iteration reach a natural limit because the lack of abstraction limits refactoring options.

♦♦♦

Complexity buries you quickly, so the growth path is strictly toward additional simple applications. There is no graceful path to richer behavior.

If this pattern is applied consciously, a team can avoid taking on a great deal of overhead that is required to attempt other approaches. The common, costly mistake is to build an infrastructure and use tools much heavier weight than are needed, or to undertake a sophisticated design approach that you aren’t committed to carrying all the way.

Most flexible languages (such as Java) are overkill for these applications and will cost you dearly. A 4-GL style tool is the way to go. Remember, one of the consequences of this pattern is that you can’t migrate to another design approach except by replacement of entire applications, and that integration is only through the database. Therefore, a later attempt to use Java will not be helped very much by the use of Java in the initial development. Don’t think you’re building a flexible system just because you’re using a flexible language.

♦♦♦

The SMART UI is discussed only to clarify why and when a pattern such as LAYERED ARCHITECTURE is needed in order to isolate a domain layer. The lack of decoupling can really be a disaster if applied in an inappropriate setting, but if the project does not have the necessary expertise for the more sophisticated approaches, and if it can meet the other requirements of the SMART UI, it provides an option. If not, bite the bullet, get the necessary experts and avoid the SMART UI.

There are other solutions in between these two. For example, [Fowler2002] describes the TRANSACTION SCRIPT, which separates UI from application, but does not provide for an object model. The bottom line is this: If the architecture isolates the domain related code in a way that allows a cohesive domain design loosely coupled to the rest of the system then it can probably support domain-driven design. Other development styles have their place, but you must accept varying limits on complexity and flexibility.

### Other Kinds of Isolation

Unfortunately, infrastructure, user interface and application are not the only things you need to protect your delicate domain model from. You must also control the interfaces to other domain components that are not fully integrated into your model. Chapter 14, “Maintaining Model Integrity”, deals with this, introducing such patterns as BOUNDED CONTEXT and ANTICORRUPTION LAYER. Chapter 15, “Distillation”, will discuss distinctions within the domain layer that can unencumber the essential concepts of the domain from peripheral detail.

<!-- p. 59 -->

But that comes later. Next, we’ll look at the nuts and bolts of coevolving the details of an effective domain model and an expressive implementation. After all, the best part of isolating the domain is getting all that other stuff out of the way so that we can really focus on the domain design…
