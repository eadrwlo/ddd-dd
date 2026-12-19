<!-- source_file: ch12-relating-design-patterns.md | pages: 218-229 -->
<!-- part: Part III: Refactoring Toward Deeper Insight -->

<!-- p. 218 -->

# 12. Relating Design Patterns to the Model

The patterns so far are specifically for solving problems in a domain model in the context of a MODEL- DRIVEN DESIGN. Actually, though, most of the patterns published to date are more technical in focus. What is the difference between a design pattern and a domain pattern? For starters, the authors of the seminal book, Design Patterns, had this to say.

Point of view affects one’s interpretation of what is and isn’t a pattern. One person’s pattern can be another person’s primitive building block. For this book we have concentrated on patterns at a certain level of abstraction. Design patterns are not about designs such as linked lists and hash tables that can be encoded in classes and reused as is. Nor are they complex, domain-specific designs for an entire application or subsystem. The design patterns in this book are descriptions of communicating objects and classes that are customized to solve a general design problem in a particular context. [GHJV1995, p.3]

Some, not all, of the design patterns in [GHJV1995] can be used as domain patterns. It requires a shift in emphasis. Design Patterns presented a catalog of design elements that solved problems commonly encountered in a variety of contexts. The motivations of these patterns and the patterns themselves were presented in purely technical terms. But a subset of these elements can be applied in the broader context of domain modeling and design, because they correspond to general concepts that emerge in many domains.

In addition to Design Patterns, there have been many other technical design patterns presented over the years. Some of them correspond to deep concepts that emerge in domains. It would be nice to draw on this work. To make use of them in domain-driven design, we have to look at the patterns on two levels simultaneously. On one level, they are technical design patterns in the code. On the other level, they are conceptual patterns in the model.

A sample of specific patterns from Design Patterns will show how a pattern conceived as a design pattern can be applied in the domain model, and will clarify the distinction between a technical design pattern and a domain pattern. COMPOSITE and STRATEGY demonstrate how some of the classic design patterns of [GHJV1995] can be applied to domain problems by thinking about them in a different way.

<!-- p. 219 -->

## STRATEGY AKA POLICY

  *[Diagram text: <<Abstract>>]*
  *[Diagram text: Strategy]*
  *[Diagram text: Context]*
  *[Diagram text: algorithmInterface()]*
contextInterface()

  *[Diagram text: Concrete Strategy A Concrete Strategy B Concrete Strategy C]*
  *[Diagram text: algorithmInterface() algorithmInterface() algorithmInterface()]*
Define a family of algorithms, encapsulate each one, and make them interchangeable. STRATEGY lets the algorithm vary independently from clients that use it. [GHJV95]

**Domain models contain processes that are not technically motivated, but actually meaningful in the problem domain. When alternative processes must be provided, the complexity of choosing the appropriate process is combined with the complexity of the multiple processes themselves, and things get out of hand.**

When we model processes, we often realize that there is more than one legitimate way of doing them. As we start to describe these options, our definition of the process becomes clumsy and complicated. The actual behavioral alternatives we are choosing between are obscured as they are mixed in with the rest of the behavior.

We would like to separate this variation from the main concept of the process. Then we can see both the main process and the options more clearly. The STRATEGY pattern, already well established in the software design community, addresses this very issue, though the focus is technical. Here it is being applied as a concept in a model and the reflected in the code implementation of that model. There is the same need to decouple the highly variable part of the process from the more stable part.

Therefore,

**Factor the varying part of a process into a separate "strategy" object in the model. Factor apart a rule and the behavior it governs. Implement the rule or substitutable process following the STRATEGY design pattern. Multiple versions of the strategy object represent different ways the process can be done.**

Whereas the conventional view of STRATEGY as a design pattern focuses on the ability to substitute different algorithms, its use as a domain pattern focuses on its ability to express an a concept, usually a process or a policy rule.

<!-- p. 220 -->

Example: Route Finding Policies A Route Specification is being passed to a Routing Service, whose job is to construct a **detailed Itinerary that satisfies the** SPECIFICATION. It is an optimization engine that can be tuned to find the fastest route or the cheapest.

  *[Diagram text: Routing Service]*
  *[Diagram text: creates Itinerary {satisfied by} Specification]*
  *[Diagram text: findFastest(Specification):Itinerary]*
  *[Diagram text: findCheapest(Specification):Itinerary]*
*

  *[Diagram text: Leg]*
  *[Diagram text: Voyage]*
  *[Diagram text: from: Location]*
* * departure: Date dailyRate: Money

  *[Diagram text: to: Location]*
  *[Diagram text: arrival: Date]*
> **[Figure 12.1 — p. 220]** `(fig-12-1)`

This looks ok, but a detailed look at the routing code would reveal conditionals in every computation, making the decision between fastest or cheapest appear all over the place. More trouble will come when new criteria are added to make more subtle choices between routes.

One approach is to separate those tuning parameters into STRATEGIES. They can then be represented explicitly, passed into the Routing Service as a parameter.

<!-- p. 221 -->

  *[Diagram text: Routing Service]*
  *[Diagram text: creates Itinerary {satisfied by} Specification]*
  *[Diagram text: find(Specification, LegMagnitudePolicy):Itinerary]*
*

  *[Diagram text: Leg]*
  *[Diagram text: Voyage]*
  *[Diagram text: from: Location]*
* * departure: Date dailyRate: Money

  *[Diagram text: to: Location]*
  *[Diagram text: arrival: Date]*
  *[Diagram text: <<Abstract>>]*
  *[Diagram text: Leg Magnitude Policy]*
  *[Diagram text: magnitude(Leg):double]*
  *[Diagram text: length(Leg leg) {]*
  *[Diagram text: Leg Time Leg Money    return leg.elapsedTime() *]*
  *[Diagram text: Magnitude Magnitude          leg.getVoyage().getDailyRate();]*
  *[Diagram text: }]*
  *[Diagram text: length(Leg leg) {]*
  *[Diagram text: return leg.elapsedTime();]*
  *[Diagram text: }]*
> **[Figure 12.2 — p. 221]** `(fig-12-2)`

The Routing Service now handles all requests in the same, unconditional way, looking for a sequence of Legs with a low magnitude, as computed by the Leg Magnitude Policy.

This design has the advantages that motivate the STRATEGY pattern in [GHJV1995]. On the level of application versatility and flexibility, the behavior of the Routing Service can now be controlled and extended by installing an appropriate Leg Magnitude Policy. The STRATEGIES illustrated in the diagram (fastest or cheapest) are the only the most obvious ones. Combinations that balance speed and cost are likely, and there may be other factors altogether, such as a bias toward booking cargo on the company’s own transports rather than subcontracting to carry them on the transports of other shipping companies. These modifications could have been made anyway, but the logic would have wound through the internals of the Routing Service and bloated its interface. The decoupling does make it clear and easily testable.

A fundamentally important rule in the domain, the basis of choosing one Leg over another when building an Itinerary, is now explicit and distinct. It conveys the knowledge that a specific attribute (potentially derived) of an individual leg, boiled down to a single number, is the basis for routing. This makes possible a simple statement in the language of the domain that defines the Routing Service’s behavior: The Routing Service chooses an **Itinerary with a minimum total magnitude of the Legs based on the chosen** STRATEGY.

(Note: This implies that the Routing Service is actually evaluating Legs as it searches for an Itinerary. This is conceptually straight-forward, and could make reasonable prototype

<!-- p. 222 -->

implementation, but it is probably unacceptably inefficient. This example will be taken up again in an example in Chapter 14 “Maintaining Model Integrity”, where the same interface will be used with a completely different implementation of the Routing Service.)

When we use the technical design pattern in the domain layer, we have to add an additional motivation, another layer of meaning. The STRATEGY becomes more than just a useful implementation technique (though that is valuable as far as it goes) when the STRATEGY corresponds to an actual business strategy or policy.

The consequences of the design pattern fully apply. For example, [GHJV95] points out that clients must be aware of different STRATEGIES, which is also a modeling concern. A concern purely of implementation is that STRATEGIES can increase the number of objects in the application. If it is a problem, the overhead can be reduced by implementing STRATEGIES as stateless objects that contexts can share. The extensive discussion of implementation approaches all applies. This is because we are still using a STRATEGY. Our motivations are partially different, which will affect some choices, but the experience embedded in the design pattern is at our disposal.

<!-- p. 223 -->

## COMPOSITE

  *[Diagram text: <<Abstract>>]*
  *[Diagram text: Component]*
  *[Diagram text: Client]*
  *[Diagram text: operation()]*
  *[Diagram text: add(Component)]*
1..*

  *[Diagram text: remove(Component)]*
  *[Diagram text: getChild(int)]*
  *[Diagram text: children]*
  *[Diagram text: Leaf Composite]*
  *[Diagram text: for all children]*
  *[Diagram text: child.operation();]*
  *[Diagram text: operation() operation()]*
  *[Diagram text: add(Component)]*
  *[Diagram text: remove(Component)]*
  *[Diagram text: getChild(int)]*
Compose objects into tree structures to represent part-whole hierarchies. Composite lets clients treat individual objects and compositions of objects uniformly. [GHJV95]

We often encounter, in modeling complex domains, that an important object is composed of parts, which are themselves made up of parts, which are made up of parts… In some domains, each of these layers is conceptually distinct, but in other cases there is a conceptual relationship that is lost if the model does not recognize it. There are also cases in which the nesting can be of arbitrary depth.

**Common behavior has to be duplicated at each layer of the hierarchy, and nesting is rigid (e.g. containers can’t usually contain other containers at their own level). Clients must deal with different levels of the hierarchy through different interfaces, even though there may be no conceptual difference they care about. Recursion through the hierarchy to produce aggregate information is very complicated.**

When applying any design pattern in the domain, the first concern should be whether the pattern idea really is a good fit for the domain concept. You might find a case where it is convenient to be able to move recursively through some associated objects, but is it a true whole-part hierarchy? Have you found an abstraction under which all the parts truly are the same conceptual type? If you have, COMPOSITE will make those aspects of the model clearer, while allowing you to tap into the carefully thought-out design and implementation considerations of the design pattern.

**Define an abstract type that encompasses all members of the COMPOSITE. Methods that return information are implemented on containers to return aggregate information about their contents, while “leaf” nodes implement them based on their own values. Clients deal with the abstract type and have no need to distinguish leafs from containers.**

This is a relatively obvious pattern on the structural level, but designers often do not push themselves to flesh out the operational level of the pattern. The COMPOSITE offers the same behavior at every structural level, and meaningful questions can be asked small or large parts that transparently reflect their makeup. That rigorous symmetry is the key to the power of the pattern.

<!-- p. 224 -->

### Example: Shipment Routes Made of Routes

A complete cargo shipment route is complicated. First, the container must be trucked to a rail-head, then carried to a port, then on a ship to another port, possibly transferred to other ships, finishing with ground transportation on the other end.

  *[Diagram text: Schematic of a “route” made up of “legs”]*
on-board vessel on-board train voyage A voyage B

loading by vendor unloading by loading by vendor ABC vendor XYZ XYZ

on ground in port leg 1 location LGB03 leg 2

> **[Figure 12.3 — p. 224]** `(fig-12-3)`

An application development team has developed an OBJECT MODEL to express these arbitrarily long strings of legs that assemble into a route.

  *[Diagram text: Class Diagram of Route made up of Legs]*
  *[Diagram text: Route Voyage]*
  *[Diagram text: {ordered} {ordered}]*
* *

  *[Diagram text: Transport Leg]*
  *[Diagram text: Leg]*
  *[Diagram text: departureTime]*
  *[Diagram text: arrivalTime]*
  *[Diagram text: load unload from to]*
  *[Diagram text: Port Operation Location]*
> **[Figure 12.4 — p. 224]** `(fig-12-4)`

<!-- p. 225 -->

Using this model, they are able to create Route objects based on booking requests. They are able to process the Legs into the operational plan for the step-by-step handling of the cargo. Then they discover something.

The developers had always thought of a route as an arbitrary, undifferentiated string of legs.

  *[Diagram text: The developers’ conception of a route]*
> **[Figure 12.5 — p. 225]** `(fig-12-5)`

It turns out the domain experts see the route as sequence of five logical segments.

  *[Diagram text: The business experts’ conception of a route]*
  *[Diagram text: r]*
  *[Diagram text: o]*
  *[Diagram text: o]*
  *[Diagram text: l la d]*
  *[Diagram text: r d a a d n]*
  *[Diagram text: o n d e d o o]*
  *[Diagram text: o u o n ti]*
  *[Diagram text: d o s u rm a]*
  *[Diagram text: b rm p o n]*
  *[Diagram text: in t- e te ti]*
  *[Diagram text: g u te e -b n s]*
  *[Diagram text: ri o in d in i e]*
  *[Diagram text: o d]*
> **[Figure 12.6 — p. 225]** `(fig-12-6)`

Among other things, these may be planned at different times by different people, they have to be viewed in this way. And, on closer inspection, the “door legs” are quite different from the other legs, involving locally hired trucks or even customer haulage, in contrast to the elaborately scheduled rail and ship transports.

An OBJECT MODEL reflecting all these distinctions, starts to get complicated.

<!-- p. 226 -->

  *[Diagram text: Elaborated class diagram of route]*
  *[Diagram text: {ordered}]*
  *[Diagram text: Complete Route Route Segment]*
  *[Diagram text: Voyage]*
  *[Diagram text: inbound outbound {ordered} {ordered}]*
## 3 * *

  *[Diagram text: Transport Leg]*
  *[Diagram text: Door Leg Leg]*
  *[Diagram text: departureTime]*
  *[Diagram text: arrivalTime]*
  *[Diagram text: load unload from to]*
  *[Diagram text: Port Operation Location]*
## {ordered} *

> **[Figure 12.7 — p. 226]** `(fig-12-7)`

Structurally it isn’t so bad, but the uniformity of processing the operational plan is lost, so it becomes much more complicated. Other complications begin to surface, too. Any traversal of a route involves multiple collections of different types of objects.

Here is where a COMPOSITE comes in. It would be nice, for certain clients, to treat the different levels in this construct uniformly, as routes made up of routes. Conceptually it is sound. Every level is a movement of a container from one point to another, all the way down to an individual leg.

<!-- p. 227 -->

  *[Diagram text: Class Diagram using COMPOSITE]*
  *[Diagram text: Any operations that apply]*
  *[Diagram text: to Routes in general, and]*
  *[Diagram text: especially those that]*
  *[Diagram text: Route]*
  *[Diagram text: traverse the whole route]*
  *[Diagram text: {Abstract}]*
  *[Diagram text: structure.]*
## * portOperations() : List

  *[Diagram text: Voyage]*
  *[Diagram text: {ordered}]*
  *[Diagram text: {ordered}]*
*

  *[Diagram text: Composite Transport Leg]*
  *[Diagram text: Door Leg]*
  *[Diagram text: Route]*
  *[Diagram text: Leg]*
  *[Diagram text: departureTime]*
  *[Diagram text: arrivalTime]*
  *[Diagram text: load unload from to]*
  *[Diagram text: Port Operation Location]*
## {ordered} *

> **[Figure 12.8 — p. 227]** `(fig-12-8)`

Now, the static class diagram does not tell us as much about how door legs and other segments fit together as the previous one did. But the model is more than a static class diagram. We’ll convey that assembly information through other diagrams and through the (now much simpler) code. This model captures the deep relatedness of all these different kinds of “Route”. Generating the operational plan is simple again, as are other route traversing operations.

<!-- p. 228 -->

  *[Diagram text: Instances representing a complete route]*
  *[Diagram text: complete :]*
  *[Diagram text: Composite Route]*
  *[Diagram text: origin : outbound : deep sea : inbound : destination :]*
  *[Diagram text: Door Leg Composite Route Composite Route Composite Route Door Leg]*
  *[Diagram text: :Leg :Leg :Leg :Leg]*
  *[Diagram text: :Leg :Leg :Leg]*
  *[Diagram text: load1 : Port]*
  *[Diagram text: Operation]*
load2 : Port ... and so on

  *[Diagram text: Operation]*
  *[Diagram text: unload1 : Port]*
  *[Diagram text: Operation]*
  *[Diagram text: unload2 : Port]*
  *[Diagram text: Operation]*
> **[Figure 12.9 — p. 228]** `(fig-12-9)`

With a route made of other routes, pieced together end-to-end to get from one place to another, you can have route implementations of varying detail, you can chop the end off a route and splice on a new ending, have arbitrary nesting of detail, and all sorts of possibly useful options.

Of course, we don’t yet need such options. And before we needed those route segments and distinct door legs, we were doing just fine without COMPOSITE. A design pattern should only be applied when it is needed.

<!-- p. 229 -->

## Why Not FLYWEIGHT?

Since I’ve referred to using the FLYWEIGHT pattern earlier (Chapter 5), you might expect it to be an example of a pattern to be applied to domain models. In fact, it is a good example of a design pattern that has no correspondence to the domain model.

When a limited set of VALUE OBJECTS is used many times (as in the example of electrical outlets on p. xx) it may make sense to implement them as FLYWEIGHTS. This is an implementation option available for VALUE OBJECTS and not for ENTITIES. Contrast this with COMPOSITE, in which conceptual objects are composed of other conceptual objects. In that case, the pattern applies to both views of the model, which is an essential trait of a domain pattern.

♦♦♦

I’m not going to provide a list of the design patterns that can be used as domain patterns. While I can’t think of an example of using an interpreter as a domain pattern, I’m not prepared to say that there is no conception of any domain that would fit. The only requirement is that the pattern should say something about the conceptual domain, and not be only a technical solution to a technical problem.
