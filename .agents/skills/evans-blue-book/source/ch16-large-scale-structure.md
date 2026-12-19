<!-- source_file: ch16-large-scale-structure.md | pages: 307-338 -->
<!-- part: Part IV: Strategic Design -->

<!-- p. 307 -->

# 16. Large-Scale Structure

Thousands of people worked independently to create the AIDS Quilt.

A small Silicon Valley design firm had been contracted to create a simulator for a satellite communications system. Work was progressing well. An object model was developing that could express and simulate a wide range of network conditions and failures.

But the lead developers on the project were uneasy. The problem was inherently complex. Driven by the need to clarify the intricate relationships in the model, they had decomposed the design into coherent modules of manageable size. Now there were a lot of modules. Which package should a developer look in to find a particular aspect of functionality? Where should a new class be placed? What did some of these little packages really mean? How did they all fit together? And there was still more to build.

The developers had good communication with each other and could still figure out what to do from day to day, but the project leaders were not content to skirt the edge of comprehensibility. They wanted some way of organizing the design so that it could be understood and manipulated as it moved to the next level of complexity.

They brainstormed. There were a lot of possibilities. Alternative packaging schemes were proposed. Maybe some document could give an overview of the system, or some new views of the class diagram in the modeling tool could guide a developer to the right module. But the project leaders weren’t satisfied with these gimmicks.

They knew they could tell a simple story of their system, of the way data would be marshaled through an infrastructure, its integrity and routing assured by layers of telecommunications technology. Every detail of that story was in the model, yet the broad arc of the story could not be seen.

Some essential concept from the domain was missing. But this time it was not a class or two missing from the object model, it was a missing structure for the model as a whole.

<!-- p. 308 -->

After mulling over the problem for a week or two, the idea began to gel. They would impose a structure on the design. The entire simulator would be viewed as a series of layers related to aspects of the communications system being simulated. The bottom layer would represent the physical infrastructure, the basic ability to transmit bits from one node to another. Then there would be a packet routing layer that brought together the concerns of how a particular data stream would be directed. Other layers would identify other conceptual levels of the problem. These layers would outline their story of the system.

They set out to refactor the code to conform to the new structure. Modules had to be redefined so as not to span layers. In some cases, object responsibilities were refactored so that each object would clearly belong to one layer. Conversely, throughout this process the definitions of the conceptual layers themselves were refined based on the hands-on experience of applying them. The layers, modules and objects coevolved until, in the end, the entire design followed the contours of this layered structure.

These layers were not modules nor any other artifact in the code. They were an overarching set of rules that constrained the boundaries and relationships of any particular module or object throughout the design, even at interfaces with other systems.

Imposing this order brought the design back to comfortable intelligibility. People knew roughly where to look for a particular function. Individuals working independently could make design decisions that were broadly consistent with each other. The complexity ceiling had been lifted.

♦♦♦

Even with a MODULAR breakdown, a large model can be too complicated to grasp. The MODULES chunk the design into manageable bites, but there may be many of them. Also, this does not necessarily bring uniformity to the design. Object to object, package to package, a jumble of design decisions may be applied, each defensible, but idiosyncratic.

The strict segregation imposed by BOUNDED CONTEXTS prevents corruption and confusion, but does not, in itself, make it easier to see the system as a whole.

Distillation does help by focusing the attention on the core and presenting the other models in their supporting roles. But it is still necessary to understand the supporting elements and their relationships to the CORE DOMAIN and to each other. And, while the CORE DOMAIN would ideally be so clear and easily understood that no additional guidance would be needed, we are not always at that point.

On a project of any size, people must work somewhat independently on different parts of the system. Without any coordination or rules, a confusion of different styles and distinct solutions to the same problems arise, making it hard to understand how the parts fit together and impossible to see the big picture. Learning about one part of the design will not transfer to other parts, so the project will end up with specialists in different modules who cannot help each other outside their narrow range. CONTINUOUS INTEGRATION breaks down and the BOUNDED CONTEXT fragments.

In a large system without any overarching principle that allows elements to be interpreted in terms of their

**role in patterns that span the whole design, developers cannot see the forest for the trees. We need to be**

able to understand the role of an individual part in the whole without delving into details of the whole.

A ” large-scale structure” is a language that lets you discuss and understand the system in broad strokes. A set of high-level concepts and/or rules establishes a pattern of design for an entire system. This organizing principle can guide design as well as aid understanding. It helps coordinate independent work because there is a shared concept of the big picture of the role of parts and the shape of the whole.

You can’t represent most large-scale structures in UML, and you don’t need to. Most large-scale structures shape and explain the model and design, but do not appear in it. They provide an extra level of communication about the design. In the examples of this chapter you’ll see many informal UML diagrams on which I’ve superimposed information about the large-scale structure.

**Devise a pattern of rules or roles and relationships that will span the entire system and which allows some understanding of a part’s place in the whole even without detailed knowledge of the part’s responsibility.**

<!-- p. 309 -->

Structure may be confined to one BOUNDED CONTEXT but will usually span more than one, providing the conceptual organization to hold together all the teams and subsystems involved in the project. A good structure gives insight into the model and complements distillation.

When a team is reasonably small and the model is not too complicated, decomposition into well named MODULES, a certain amount of distillation, and informal coordination among developers can be sufficient to keep the model organized.

Large-scale structure can save a project, but an ill-fitting structure can severely hinder development. This chapter explores patterns for successfully structuring a design at this level.

Some Patterns of Large-Scale Structure

  *[Diagram text: SYSTEM]*
  *[Diagram text: METAPHOR]*
  *[Diagram text: discover/refine]*
  *[Diagram text: EVOLVING]*
  *[Diagram text: ORDER discover/refine RESPONSIBILITY]*
  *[Diagram text: LAYERS]*
  *[Diagram text: discover/refine]*
  *[Diagram text: discover/refine]*
  *[Diagram text: KNOWLEDGE]*
  *[Diagram text: LEVEL]*
  *[Diagram text: PLUGGABLE]*
  *[Diagram text: COMPONENT]*
  *[Diagram text: FRAMEWORK]*
<!-- p. 310 -->

## EVOLVING ORDER

Many developers have experienced the cost of an unstructured design. To avoid this anarchy, projects impose architectures that constrain development in various ways. Some technical architectures do solve technical problems, such as networking or data persistence, but when architectures start venturing into the arena of the application and domain model they can create problems of their own. They often prevent the developers from creating designs and models that work well for the specifics of the problem. The most ambitious ones can even take away from application developers familiarity and technical power of the programming language itself. And whether technical or domain oriented, architectures freeze a lot of up- front design decisions that can become a straight jacket as requirements change and as understanding deepens.

While some technical architectures have become prominent over the years (e.g., J2EE), large-scale structure in the domain layer has not been explored much. Needs vary widely from one application to the next. An upfront imposition of a large-scale structure is likely to be costly. As development proceeds, you will almost certainly find a more suitable structure, and you may even find that the prescribed structure is prohibiting you from taking a design route that would greatly clarify or simplify the application. You may be able to use some of the structure, but you’re forgoing opportunities. Your work slows down as you try workarounds or try to negotiate with the architects. But your managers think the architecture is done. It was supposed to make this application easy, so why aren’t you working on the application instead of all these architecture problems? The managers and architecture teams may even be open to input, but if each change is a heroic battle, it is too exhausting.

**Design free-for-alls produce systems no one can make sense of as a whole, that are very difficult to maintain. But architectures can straightjacket a project with up-front design assumptions, and take too much power away from the developers/designers of particular parts of the application. Soon, developers will dumb down the application to fit the structure, or they will subvert it and have no structure at all, bringing along the problems of uncoordinated development.**

The problem is not the existence of guiding rules, but rather the rigidity and source of those rules. If the rules governing the design really fit the circumstances, they will not get in the way but actually push development in a helpful direction, as well as providing consistency.

Therefore,

**Let this conceptual large-scale structureevolve with the application, possibly changing to a completely different type of structure along the way. Don’t over-constrain the detailed design and model decisions that must be made with detailed knowledge.**

Individual parts have natural or useful ways of being organized and expressed that may not apply to the whole, so imposing global rules makes these parts less ideal. Choosing to use a large-scale structure favors manageability of the model as a whole over optimal structuring of the individual parts. Therefore, there will be some compromise between unifying structure and freedom to express individual components in the most natural way. This can be mitigated by careful selection of the structure and by avoiding over- constrictive structures. A really nice fit of structure to domain and requirements actually makes detailed modeling and design easier, by helping to quickly eliminate a lot of options.

It can also give shortcuts to design decisions that could, in principle, be found by working on the individual object level, but which would, in practice, take too long and have inconsistent results. Of course, continuous refactoring is still necessary, but this will make it a more manageable process, and can help make different people come up with consistent solutions.

A large-scale structure generally needs to be applicable across BOUNDED CONTEXTS. Through iteration on a real project, a structure will lose features that tightly bind it to a particular model and evolve features that correspond to deep insights into the domain. This doesn’t mean that it will have no assumptions about the model, but not about the points that vary within the particular models in use on the project.

Designers may have no control over the model of some parts of the system, especially in the case of external or legacy systems. So large-scale structure must accommodate such constraints on development.

<!-- p. 311 -->

This may be done by changing the structure to better fit the specific external elements. It may be done by specifying ways in which the application relates to externals. It may be done by making the structure loose enough to flex around awkward realities.

Unlike the CONTEXT MAP, using a large-scale structure is optional. One should be applied when costs and benefits favor it, and when a fitting structure is found. In fact, it is not needed for systems that are simple enough to be understood when broken into MODULES**. Large-scale structure should be applied when a**

**structure can be found that greatly clarifies the system without forcing an unnatural constraint into model development. Since an ill-fitting structure is worse than none, it is best not to shoot for comprehensiveness, but a minimal set that solves the problems that have emerged. Less is more.**

A large-scale structure can be very helpful and still have a few exceptions, but those exceptions need to be flagged somehow, so that developers can assume the structure is being followed unless otherwise noted. And if those exceptions start to get numerous, the structure needs to be changed or discarded.

♦♦♦

As mentioned, it is no mean feat to create a structure that gives the necessary freedom to developers while still averting chaos. Although a lot of work has been done on technical architectural for software systems, little has been published on the structuring of the DOMAIN LAYER. Some approaches that have been tried weaken the object-oriented paradigm, such as those that break down the domain by application task or by use-case. This whole area is still undeveloped. I’ve observed a few general patterns of LARGE-SCALE STRUCTURES that have emerged on various projects. I’ll discuss four in this chapter. One of these may fit your needs or lead to ideas for a STRUCTURE tailored to your project.

<!-- p. 312 -->

## SYSTEM METAPHOR

Metaphorical thinking is pervasive in software development, especially with models. But the Extreme Programming practice of “metaphor” has come to mean a particular way of using a metaphor to bring order to the development of a whole system.

♦♦♦

Just as a firewall can save a building from a fire raging through neighboring buildings, a software “firewall” protects the local network from the dangers of the larger networks outside. This metaphor has influenced network architectures and shaped a whole product category. Multiple competing firewalls are available for consumers, developed independently, understood to be somewhat interchangeable. Novices to networking readily grasp the concept. This shared understanding throughout the industry and among customers is due in no small part to the metaphor.

Yet it is an inexact analogy, and its power cuts both ways. The use of the firewall metaphor has led to development of software barriers that are sometimes insufficiently selective and impede desirable exchanges, while offering no protection against threats originating within the wall. Wireless LANs, for example, are vulnerable. The clarity of the firewall has been a boon, but all metaphors carry baggage.7

**Software designs tend to be very abstract and hard to grasp. Developers and users alike need tangible ways to understand the system and share a view of the system as a whole.**

On one level, metaphor runs so deeply in the way we think that it pervades every design. Systems have “layers” that “lay on top” of each other. They have “kernels” at their centers. But sometimes a metaphor comes along that can convey the central theme of a whole design and provide a shared understanding among all team members.

When this happens, the system is actually shaped by the metaphor. A developer will make design decisions consistent with the system metaphor. This consistency will enable other developers to interpret the many parts of a complex system in terms of the same metaphor. The developers and experts have a reference point in discussions that may be more concrete than the model itself.

A SYSTEM METAPHOR is a loose, easily understood large-scale structure that it is harmonious with the object paradigm. Because the SYSTEM METAPHOR is only an analogy to the domain anyway, different models can map to it in an approximate way, which allows it to be applied in multiple BOUNDED CONTEXTS, helping to coordinate work between them.

SYSTEM METAPHOR has become a popular approach because it is one of the core practices of Extreme Programming [Beck2000]. Unfortunately, few projects have found really useful metaphors, and people have tried to push it into domains where it is counterproductive. A persuasive metaphor introduces the risk that the design will take on aspects of the analogy that are not desirable for the problem at hand, or that the analogy, while seductive, may not be apt.

That said, it is a well-known form of large-scale structure that is useful on some projects, and it nicely illustrates the general concept of a structure.

**When a concrete analogy to the system emerges that captures the imagination of team members and seems to lead thinking in a useful direction, adopt it as a large-scale structure. Organize the design around this metaphor and absorb it into the UBIQUITOUS LANGUAGE. The system metaphor should both facilitate communication about the system and guide development of it. This increases consistency in different parts of the system, potentially even across different BOUNDED CONTEXTS.**

7 System metaphor finally made sense to me when I heard Ward Cunningham use this firewall example in a workshop lecture.

<!-- p. 313 -->

**Since all metaphors are inexact, continuously reexamine the metaphor for overextension or inaptness, and be ready to drop it if it gets in the way.**

♦♦♦

### The “Naïve Metaphor” and Why We Don’t Need It

Because a useful metaphor doesn’t present itself on most projects, the XP community has come to talk of the “naïve metaphor”, by which they mean the domain model itself.

One trouble with this term is that a mature domain model is anything but naïve. In fact, “payroll processing is like an assembly line” is likely a much more naïve view than a model that is the product of many iterations of knowledge crunching with user experts, and that has been proven by being tightly woven into the implementation of a working application.

The term “naïve metaphor” should be retired.

SYSTEM METAPHORS are not useful on all projects. Large-scale structure in general is not essential. In the twelve practices of Extreme Programming, the role of SYSTEM METAPHOR could be fulfilled by UBIQUITOUS LANGUAGE. Projects should augment that LANGUAGE with METAPHORS or other large-scale structures when they find one that fits well.

<!-- p. 314 -->

## RESPONSIBILITY LAYERS

**Throughout this book, individual objects have been assigned narrow sets of related responsibilities. When each individual object has handcrafted responsibilities, there are no guidelines, no uniformity, and no ability to handle large swaths of the domain together. To give coherence to a large model, it is useful**

to impose some structure on the assignment of those responsibilities. Responsibility-driven design also applies to larger scales.

With a deep understanding of a domain, broad patterns start to become visible. Some domains have a natural stratification. Certain concepts and activities take place against a background of other elements that change independently and at a different rate for different reasons. How can we take advantage of this natural structure, to make it more visible and useful? It suggests layering, one of the most successful architectural design patterns [BMRSS1996 among others].

Layers are partitions of a system in which the members of each partition are aware of and able to use the services of the layers “below”, but unaware of and independent of the layers “above”. When the dependencies of modules are drawn, they are often laid out so that a module with dependents appears below its dependents. In this way, layers sometimes sort themselves out so that none of the objects in the lower levels are conceptually dependent on those in higher layers.

But this ad hoc layering, while it can make tracing dependencies easier, and sometimes makes some intuitive sense, doesn’t give much insight into the model or guide modeling decisions. We need something more intentional.

  *[Diagram text: A fourth or even]*
  *[Diagram text: fifth layer could]*
  *[Diagram text: have been drawn]*
  *[Diagram text: for this. Why not?]*
This could have been in a lower layer.

> **[Figure 16.1: Ad hoc layering:  What are these packages about? — p. 314]** `(fig-16-1)`

In a model with a natural stratification, conceptual layers can be defined around major responsibilities, uniting the two powerful principles of LAYERING and RESPONSIBILITY DRIVEN DESIGN.

These responsibilities must be considerably broader than those typically assigned to individual objects, as shall be seen below. As individual MODULES and AGGREGATES are designed, they are factored to keep them within the bounds of one of these major responsibilities. This named grouping of responsibilities by itself could enhance the comprehensibility of a modularized system, since the responsibilities of MODULES could be more readily understood. But combining high-level responsibilities with layering give us an organizing

<!-- p. 315 -->

principle for a system. (The layering pattern that best fits is the variant called RELAXED LAYERED SYSTEM, [BMRSS96], p. 45, which allows components of a layer access to any lower layer, not just the one immediately below.)

**Look at the conceptual dependencies in your model and the varying rates and sources of change of different parts of your domain. Identify the natural strata in the domain and cast them as broad abstract responsibilities. These responsibilities should tell a story of the high-level purpose and design of your system. Refactor the model so that the responsibilities of each domain object, AGGREGATE and MODULE fits neatly within the responsibility of one layer.**

This is a pretty abstract description, but it will become clear with a few examples. The satellite communications simulator whose story opened this chapter layered its responsibility. The following example explores responsibility layers in detail to give a feel for the discovery of a large-scale structure and the way that it guides and constrains modeling and design.

### In Depth Example: Layering a Shipping System

Let’s look at the implications of applying RESPONSIBILITY LAYERS to the cargo shipping application discussed in the examples of previous chapters.

As we rejoin the story, the team has made considerable progress creating a MODEL-DRIVEN DESIGN and distilling a CORE DOMAIN. But as the design fleshes out, they are having trouble keeping coordinated on how all the parts fit together. They are looking for a large-scale structure that can bring out the main themes of their system and keep everyone on the same page.

Here is a simplified look at a representative part of the model.

  *[Diagram text: Customer]*
  *[Diagram text: Router]*
  *[Diagram text: Route Specification]*
*

  *[Diagram text: Cargo origin route(RouteSpecification):Itinerary]*
  *[Diagram text: destination]*
  *[Diagram text: tracking id customs clearance (opt)]*
  *[Diagram text: weight]*
  *[Diagram text: Haz Mat Code]*
  *[Diagram text: {Itinerary must satisfy specification}]*
*

  *[Diagram text: Transport Leg]*
  *[Diagram text: 0..1]*
  *[Diagram text: Itinerary {ordered}]*
  *[Diagram text: load]*
*

  *[Diagram text: unload]*
  *[Diagram text: is preferred]*
> **[Figure 16.2: Basic Shipping Domain Model for Routing Cargos — p. 315]** `(fig-16-2)`

<!-- p. 316 -->

  *[Diagram text: Booking a Customer]*
  *[Diagram text: a Router]*
  *[Diagram text: Application Repository]*
  *[Diagram text: create]*
  *[Diagram text: a Cargo]*
  *[Diagram text: create]*
  *[Diagram text: a Route]*
  *[Diagram text: Specification]*
  *[Diagram text: select]*
  *[Diagram text: set HazMat code,]*
  *[Diagram text: route spec,]*
  *[Diagram text: & customer]*
  *[Diagram text: route(a Route Specification)]*
  *[Diagram text: create]*
  *[Diagram text: return an Itinerary an Itinerary]*
  *[Diagram text: set itinerary]*
> **[Figure 16.3: Using the Model to Route a Cargo During Booking — p. 316]** `(fig-16-3)`

```mermaid
flowchart TD
    DS["Decision Support Layer (Routing Service, HazMat Policy)"] -->|"depends on"| Ops["Operations Layer (Cargo, Route Specification, Itinerary)"]
    Ops -->|"depends on"| Cap["Capability Layer (Transit Leg, Vessel Voyage Schedule)"]
```

The team members have been steeped in the domain of shipping for months, and they have noticed some natural stratification of its concepts. It is quite reasonable to discuss transport schedules (the scheduled voyages of ships and trains) without referring to the cargoes aboard those transports. It is harder to talk about tracking a cargo without referring to transport carrying it. The conceptual dependencies are pretty clear. The team can readily distinguish two layers: “Operations”, and the substrate of those operations, which they dub “Capability”.

### “Operational” Responsibilities

Activities of the company, past, current, and planned, are the collected into the Operations layer. The most obvious Operations object is Cargo, which is the focus of most of the day- to-day activity of the company. The Route Specification is an integral part of Cargo, indicating delivery requirements. The Itinerary is the operational delivery plan. Both of **these objects are part of the Cargo’s** AGGREGATE, and their lifecycles are tied to the timeframe of an active delivery.

### “Capability” Responsibilities

This layer reflects the resources the company draws upon in order to carry out operations. The Transit Leg is a classic example. The ships are scheduled to run and have a certain capacity to carry cargo which may or may not be fully utilized.

True, if we were focused on operating a shipping fleet, Transit Leg would be in the Operations layer. But the users of this system aren’t worried about that problem. (If the company were involved in both those activities and wanted the two coordinated, the development team might have to consider a different layering scheme, perhaps with two distinct layers such as “Transport Operations” and “Cargo Operations”.)

A trickier decision is where to place Customer. In some businesses, customers tend to be transient, interesting while a package is being delivered and then mostly forgotten until next time they send something. This makes them an operational concern. This would be

<!-- p. 317 -->

the typical case for a parcel delivery service aimed at individual consumers. But our hypothetical shipping company tends to cultivate long-term relationships with customers and most work comes from repeat business. Given these intentions of the business users, the Customer belongs in the potential layer. As you can see, this was not a technical decision. It was an attempt to capture and communicate knowledge of the domain.

Since the association between Cargo and Customer can only be traversed in one **direction, the Cargo** REPOSITORY **will need a query that finds all Cargos for a particular** Customer. There were good reasons to design it that way anyway, but with the imposition of the large-scale structure it is now a requirement.

  *[Diagram text: Cargo Repository]*
*

  *[Diagram text: Cargo Cargo]*
  *[Diagram text: ...]*
  *[Diagram text: byCutomerId(tracking id):Collection]*
* *

  *[Diagram text: Customer Customer]*
> **[Figure 16.4 — p. 317]** `(fig-16-4)`

  *[Diagram text: Route Specification]*
  *[Diagram text: Cargo origin Router]*
O destination p tracking id customs clearance (opt) e ra weight route(RouteSpecification):Itinerary tio Haz Mat Code n {Itinerary must satisfy specification} s *

  *[Diagram text: 0..1]*
  *[Diagram text: Itinerary]*
C * a p a **Transport Leg** b *

  *[Diagram text: Customer]*
ilit {ordered}

  *[Diagram text: load]*
y

  *[Diagram text: unload]*
  *[Diagram text: is preferred]*
> **[Figure 16.5: First-pass Layered Model — p. 317]** `(fig-16-5)`

While the distinction between Operations and Capability clarifies the picture, order continues to evolve. After a few weeks of experimentation, the team zeros in on another distinction. For the most part, the initial two layers both focus on situations or plans as they are. But the Router (and many other elements excluded from this example) isn’t part of

<!-- p. 318 -->

current operational realities or plans. It helps make decisions about changing those plans. The team defines a new layer responsible for “Decision Support”.

### “Decision Support” Responsibilities

This layer of the software provides the user with tools for planning and decision making, and could potentially automate some decisions. (e.g., automatically reroute cargoes when a transport schedule changes.)

**The Router is a** SERVICE that helps a booking agent choose the best way to send a cargo. This places it squarely in Decision Support.

The references within this model are all consistent with the three layers except for one discordant element: the “is preferred” attribute on Transport Leg. This attribute exists because the company prefers to use its own ships when it can, or the ships of certain other companies that it has favorable contracts with. The “is preferred” attribute is used to bias the Router toward these favored transports. This attribute has nothing to do with “Capability”. It is a policy that directs decision making. To use the new RESPONSIBILITY LAYERS, the model will have to be refactored.

  *[Diagram text: Router Router]*
route(RouteSpecification):Itinerary route(RouteSpecification):Itinerary *

  *[Diagram text: Route Bias Policy]*
* *

  *[Diagram text: Transport Leg Transport Leg]*
  *[Diagram text: load load]*
  *[Diagram text: unload unload]*
  *[Diagram text: is preferred]*
> **[Figure 16.6: Refactoring the Model to Conform to New Layering Structure — p. 318]** `(fig-16-6)`

This factoring makes the Route Bias Policy more explicit while making Transport Leg more focused on the fundamental concept of transportation capability. A large-scale structure based on a deep understanding of the domain will often push the model in directions that clarify its meaning.

This new model now smoothly fits into the large-scale structure.

<!-- p. 319 -->

  *[Diagram text: Router]*
D * e S c route(RouteSpecification):Itinerary u is p io **Route Bias Policy** p n o rt

  *[Diagram text: Route Specification]*
  *[Diagram text: Cargo origin]*
O destination p tracking id customs clearance (opt) e ra weight tio Haz Mat Code

  *[Diagram text: {Itinerary must satisfy specification}]*
n s *

  *[Diagram text: 0..1]*
  *[Diagram text: Itinerary]*
*

  *[Diagram text: Transport Leg]*
*

  *[Diagram text: Customer]*
  *[Diagram text: {ordered}]*
  *[Diagram text: load]*
  *[Diagram text: unload]*
> **[Figure 16.7: Restructured and Refactored Model — p. 319]** `(fig-16-7)`

A developer accustomed to the chosen layers can more readily discern the roles and dependencies of the parts. The value of the large-scale structure increases as the complexity grows.

Note that, although I’m illustrating this with a modified UML diagram, that is just a way of communicating the layering. UML doesn’t include this notation, so this is additional information imposed for the sake of the reader. I’ll say once again that the diagram is not the model. It is not the LARGE-SCALE STRUCTURE either. For each situation in which you would want to be able to differentiate the layers, you would need to devise a means for seeing them. If code is the ultimate design document for your project, it could be helpful to have a tool for browsing classes by layer or at least reporting them.

### How Does This Structure Affect Ongoing Design?

Once a large-scale structure has been adopted, subsequent modeling and decision decisions must take it into account. To illustrate, suppose that we must add a new feature to this already layered design,. The domain experts have just told us that routing restrictions apply for certain categories of hazardous materials. Certain materials may not be allowed on some transports or in some ports. We have to make the Router obey these regulations.

There are many possible model and design approaches. In the absence of a LARGE-SCALE STRUCTURE, one appealing design would be to give the responsibility of incorporating these

<!-- p. 320 -->

routing rules to the object that owns the Route Specification and the Hazardous Material

### (HazMat) code – namely the Cargo.

  *[Diagram text: a HazMat code]*
  *[Diagram text: Cargo Route Specification]*
  *[Diagram text: HazMat Route Policy]*
  *[Diagram text: tracking id origin a Route Specification Service]*
  *[Diagram text: weight customer spec destination with all necessary]*
  *[Diagram text: Haz Mat Code customs clearance (opt) prohibitions]*
  *[Diagram text: routeSpecificationFor(Code)]*
  *[Diagram text: getFullRouteSpecification()]*
  *[Diagram text: {Itinerary must satisfy specification}]*
  *[Diagram text: 0..1]*
  *[Diagram text: Itinerary]*
> **[Figure 16.8: A Possible Design for Routing Hazardous Cargo — p. 320]** `(fig-16-8)`

  *[Diagram text: Booking a HazMat Route]*
  *[Diagram text: a Router]*
  *[Diagram text: Application Policy Service]*
  *[Diagram text: create]*
  *[Diagram text: a Cargo]*
  *[Diagram text: [Customer's Route Specification and other Cargo attributes]*
  *[Diagram text: created and assigned as before.]]*
  *[Diagram text: getFullRouteSpecification()]*
  *[Diagram text: routeSpecificationFor(hazMatCode)]*
  *[Diagram text: create]*
  *[Diagram text: a Route]*
  *[Diagram text: Specification]*
  *[Diagram text: return a Route Specification]*
  *[Diagram text: and(customerRouteSpecification)]*
  *[Diagram text: return combined RouteSpecification]*
  *[Diagram text: return combined]*
  *[Diagram text: route(a Route Specification)]*
  *[Diagram text: create]*
  *[Diagram text: an Itinerary]*
  *[Diagram text: return an Itinerary]*
  *[Diagram text: set itinerary]*
> **[Figure 16.9 — p. 320]** `(fig-16-9)`

The trouble is, this design doesn’t fit the LARGE-SCALE STRUCTURE**. The HazMat Route** Policy Service is not the problem. This policy fits neatly into the responsibility of the “Decision Support” layer. The problem is the dependency of Cargo (an “operational” object) on HazMat Route Policy Service (a “Decision Support” object). As long as the project is committed to these layers, this is not an allowed design. It would confuse developers who expected the STRUCTURE to be followed.

<!-- p. 321 -->

There are always many design possibilities, and we’ll just have to choose another one -- one that is follows the rules of the LARGE-SCALE STRUCTURE**. The HazMat Route Policy** Service is all right but we need to move the responsibility for using the policy. Let’s try giving the Router the responsibility for collecting appropriate policies before searching for a route. This means a change to the Router interface to include objects that policies might depend on. Here is a possible design.

  *[Diagram text: a Cargo]*
  *[Diagram text: an Itinerary satisfying the]*
  *[Diagram text: customer's Route Specification]*
  *[Diagram text: and relevant routing policies]*
D e **Router** S c u is p io p n route(Cargo):Itinerary o * rt route(RouteSpecification):Itinerary

  *[Diagram text: Route Bias Policy]*
  *[Diagram text: a HazMat code]*
  *[Diagram text: a Route Specification]*
  *[Diagram text: HazMat Route Policy]*
  *[Diagram text: with all necessary]*
  *[Diagram text: Service]*
  *[Diagram text: prohibitions]*
  *[Diagram text: routeSpecificationFor(Code)]*
  *[Diagram text: Route Specification]*
  *[Diagram text: Cargo origin]*
O destination p tracking id customs clearance (opt) e ra weight tio Haz Mat Code

  *[Diagram text: {Itinerary must satisfy specification}]*
n s *

  *[Diagram text: 0..1]*
  *[Diagram text: Itinerary]*
*

  *[Diagram text: Transport Leg]*
  *[Diagram text: {ordered}]*
  *[Diagram text: Customer]*
* load

  *[Diagram text: unload]*
> **[Figure 16.10: A Design for Routing Hazardous Cargo Consistent with Layering — p. 321]** `(fig-16-10)`

<!-- p. 322 -->

  *[Diagram text: Booking a HazMat Route]*
  *[Diagram text: a Router]*
  *[Diagram text: Application Policy Service]*
  *[Diagram text: create]*
  *[Diagram text: a Cargo]*
[Customer's Route Specification and other Cargo attributes created and assigned as before.]

  *[Diagram text: route(a Cargo)]*
  *[Diagram text: getHazMatCode()]*
  *[Diagram text: routeSpecificationFor(hazMatCode)]*
  *[Diagram text: create]*
  *[Diagram text: a Route]*
  *[Diagram text: Specification]*
  *[Diagram text: a Route Specification]*
  *[Diagram text: and(customerRouteSpecification)]*
  *[Diagram text: return combined RouteSpecification]*
  *[Diagram text: route(combined spec)]*
  *[Diagram text: create]*
  *[Diagram text: an Itinerary]*
  *[Diagram text: return an Itinerary]*
  *[Diagram text: set itinerary]*
> **[Figure 16.11 — p. 322]** `(fig-16-11)`

Now, this isn’t necessarily a better design than the other. They both have pros and cons. But if everyone on a project makes decisions in a consistent way, the design as a whole will be much more comprehensible, and that is worth some modest tradeoffs on detailed design choices.

If the structure were forcing many awkward design choices, then, in keeping with EVOLVING ORDER, it should be evaluated and perhaps modified or even discarded.

I have seen RESPONSIBILITY LAYERS used to good effect in domains as various as manufacturing control and financial management.

♦♦♦

### Choosing Appropriate Layers

Finding good RESPONSIBILITY LAYERS is a matter of understanding the problem domain and of experimentation. If you allow EVOLVING ORDER, the initial starting point is not critical, although a poor choice does add work. The structure may well evolve into something unrecognizable. So the guidelines suggested here should be applied when considering transformations of the structure as much as when choosing from scratch.

As layers get switched out, merged, split, and redefined, useful characteristics to look for and preserve are:

<!-- p. 323 -->

♦♦♦

Storytelling. The layers should communicate basic realities or priorities of the domain. Choosing a large-scale structure is less a technical decision than a business modeling decisions. The layers should bring out the priorities of the business.

♦♦♦

Conceptual dependency. The concepts in the “upper” layers should have meaning against the backdrop of the “lower” layers, while the lower layer concepts should be meaningful standing alone.

♦♦♦

CONCEPTUAL CONTOURS. If the objects of different layers have should have different rates of change or different sources of change, the layer accommodates the shearing between them.

It isn’t always necessary to start from scratch in defining layers for each new model. Certain layers show up in whole families of related domains.

In businesses based on exploiting large fixed capital assets, such as factories or cargo ships, logistical software can often be organized into a “Potential” layer (another name for the “Capability” layer in the example) and an “Operations” layer.

♦♦♦

Potential: What can be done? Never mind what we are planning to do. What could we do? The resources of the organization, including its people, and the way those resources are organized are the core of potential. Contracts with vendors also define potentials. This layer could be recognized in almost any business domain, but is a prominent part of the story in those, like transportation and manufacturing, that have a relatively large fixed capital investments that enable the business. Potential includes transient assets, as well, but a business primarily driven by transient assets might choose layers that emphasize this, as we’ll see later.

♦♦♦

Operation: What is being done? What have we managed to make of those potentials? Like Potential, this should reflect the reality of the situation, rather than what we want it to be. In this layer we are trying to see our own efforts and activities: What we are selling, rather than what enables us to sell. It is very typical of Operational objects to reference or even be composed of Potential objects, while a potential object shouldn’t reference the operations layer.

In many, perhaps most, existing systems, these two layers cover everything, although there could be some entirely different and more revealing breakdown. They track the current situation and active operational plans and issue reports or documents about it. But tracking is not always enough. When projects seek to guide or assist users, or to automate decision making, there is an additional set of responsibilities that can be organized into another layer, above Operations.

♦♦♦

Decision Support: What action should be taken or what policy should be set? This layer is for analysis and decision making. It relies on some lower layers, such as Potential or Operations to base its analysis on. Decision Support software may actively seek opportunities for current and future operations using historical information.

Decision Support systems have conceptual dependencies on another layer such as Operations or Potential because decisions aren’t made in a vacuum. One of the intrinsic advantages of layers is that the lower layers can exist without the higher ones cannot exist without the lower. The higher ones cannot. A lot of projects implement “Decision Support” using data warehouse technology. The layer becomes a distinct BOUNDED CONTEXT, with a CUSTOMER/SUPPLIER relationship with the Operations software. In other projects, it is more deeply integrated, as in the extended example.

Another case is software that enforces very elaborate business rules or legal requirements, these can constitute a RESPONSIBILITY LAYER.

♦♦♦

Policy: What are the rules and goals? Rules and goals are mostly passive, but constrain the behavior in other layers. Designing these interactions can be subtle. Sometimes a Policy is passed in as an argument to a lower-level method. Sometimes the strategy pattern is applied. It works well in conjunction with a Decision Support layer which provides the means to seek the goals set by Policy, constrained by the rules set by Policy.

<!-- p. 324 -->

Policy layers can be written in the same language as the other layers, but they are sometimes implemented using rules engines. This doesn’t necessarily place them in a separate BOUNDED CONTEXT. In fact, the difficulty of coordinating such different implementation technologies can be eased by fastidiously using the same model for both. When rules are written based on a different model than the objects they apply to, either the complexity goes way up or the objects get dumbed-down to keep it manageable.

D e **c** Management analysis **is** Analytical Mechanisms Very little state, so Optimize utilization **io** little change. **n** Reduce cycle-time ... **P** Strategies **d** **o** Priority of products **e** Constraints **p** **lic** Slow state change. **e** (based on business Recipes for parts **n**

### y d

goals or laws) ... **e** n O c y p **e** State reflecting business **ra** Inventory reality (of activities and Rapid state change. **tio** Status of unfinished parts plans) **n** ...

P **o** Process capability of **te** State reflecting business Moderate rate of state equipment n **tia** reality (of resources) change. Equipment availability **l** Transport through factory ...

> **[Figure 16.12: Conceptual Dependencies and Shearing Points in a Factory Automation System — p. 324]** `(fig-16-12)`

Many businesses do not base their capability on plant and equipment. In financial services or insurance, to name two, the potential is to a large extent determined by current operations. An insurance company’s ability to take on a new risk by underwriting a new policy agreement is based on the diversification of its current business. The Potential layer would probably merge into Operations, and a different layering would evolve.

One area that often comes to the fore in these situations is commitments made to customers.

♦♦♦

Commitment: What have we promised? This layer has the nature of Policy, in that it states goals that direct future operations, but it has the nature of Operations in that Commitments emerge and change as a part of ongoing business activity.

<!-- p. 325 -->

D e **c** Risk analysis **is** Analytical Mechanisms Very little state, so Portfolio analysis **io** little change. **n** Negotiation tools ...

**P** Strategies **o** Reserve limits **d** Constraints **e** **lic** Slow state change. **p** (based on business Asset allocation goals **e**

### y n

goals or laws) ... **d** e C n c

### o y

**m** State reflecting business Moderate rate of state Customer agreements m deals and contracts with **it** change. Syndication agreements **m** customers ... e n t O p Status of outstanding loans **e** State reflecting business **ra** Rapid state change. Accruals reality (of activities and

### tio

plans) Payments and distributions **n** ...

> **[Figure 16.13: Conceptual Dependencies and Shearing Points in an Investment Banking System — p. 325]** `(fig-16-13)`

The Potential and Commitment layers are not mutually exclusive. A domain in which both were prominent, say a transportation company with a lot of custom shipping services, might use both. Other layers, more specific to those domains might be useful too. Change things. Experiment. But it is best to keep the layering system simple, and going beyond four or possibly five becomes unwieldy. It isn’t as effective at telling the story, and the problems of complexity the large-scale structure was meant to solve will come back in a new form. The large-scale structure must be ferociously distilled.

While these five layers are applicable to a range of enterprise systems, they do not capture the salient responsibilities of all domains. In other cases, it would be counterproductive to try to force the design into this shape, but there may be a natural set of responsibility layers that do work. For a domain completely unrelated to those we’ve discussed, these might have to be completely original. Ultimately, you have to use your intuition, start somewhere, and let the ORDER EVOLVE.

<!-- p. 326 -->

## KNOWLEDGE LEVEL

  *[Diagram text: Some]*
  *[Diagram text: Knowlege]*
  *[Diagram text: Thing Type]*
  *[Diagram text: Behavioral]*
  *[Diagram text: Knowledge Level Strategy]*
  *[Diagram text: Operational Level]*
  *[Diagram text: Thing]*
A group of objects that describe how another group of objects should behave. [www.martinfowler.com]

KNOWLEDGE LEVEL untangles things when we need to let some part of the model itself be plastic in the user’s hands, yet constrained by a broader set of rules. It addresses requirements for software with configurable behavior, in which the roles and relationships among ENTITIES must be changed at installation or even at runtime.

In Analysis Patterns, [Fowler1996, pp 24-27], the pattern emerges from a discussion of modeling accountability within organizations, and is later applied to posting rules in accounting. Although it appears in several chapters, it doesn’t have a chapter of its own. This is because it is a different sort of pattern than most in the book. Rather than modeling a domain, as the other analysis patterns do, it structures a model.

To see the problem concretely, consider models of “accountability”. Organizations are made up of people, smaller organizations, the roles they play, and the relationships between them. The rules governing those roles and relationships vary greatly for different organizations. At one company, a “department” might be headed by a “Director” who reports to a “Vice President”. In another company, a “module” is headed by a “Manager” who reports to a “Senior Manager”. Then there are “matrix” organizations in which each person reports to different managers for different purposes.

A typical application would make some assumptions. When those didn’t fit, users would start to use fields differently. Any behavior the application had would misfire, as the semantics were changed by the users. Users would develop workarounds for the behavior, or would get it shut off. They would learn complicated mappings between what they did in their jobs and the software features, and would never be served well.

When the system had to be changed or replaced, developers would discover, sooner or later) that the meaning of features were not what they seemed. They might mean very different things in different user communities or in different situations. Changing anything without breaking these overlaid usages would be daunting. Data migration to a more tailored system would require understanding and coding for all those quirks.

### Example Part 1: Employee Payroll and Pension

The HR department of a medium sized company has a simple program for calculating payroll and pension contributions.

<!-- p. 327 -->

  *[Diagram text: Retirement Plan]*
  *[Diagram text: Defined Contribution Defined Benefit]*
*

  *[Diagram text: Employee Department]*
  *[Diagram text: name : String]*
  *[Diagram text: name : String]*
  *[Diagram text: job title : String]*
  *[Diagram text: Hourly Employee Salaried Employee]*
  *[Diagram text: tom : Hourly Employee]*
  *[Diagram text: job title = 'janitor']*
  *[Diagram text: widget design : Department]*
  *[Diagram text: mary : Hourly Employee]*
  *[Diagram text: job title = 'receptionist']*
  *[Diagram text: bob : Hourly Employee]*
  *[Diagram text: job title = 'office admin']*
  *[Diagram text: jack : Salaried Employee]*
  *[Diagram text: job title = 'engineer']*
  *[Diagram text: jill : Salaried Employee]*
  *[Diagram text: job title = 'manager']*
> **[Figure 16.14: Old model, over-constrained for new requirements — p. 327]** `(fig-16-14)`

```mermaid
flowchart TD
    subgraph KL["KNOWLEDGE LEVEL (Customizable Meta-Rules)"]
        ET["Employee Type (jobTitle, allowed reglas)"] --> PT["Payroll Type"]
        ET --> RPT["Retirement Plan Type"]
    end
    subgraph OL["OPERATIONAL LEVEL (Concrete Instances)"]
        Emp["Employee (tom, mary, jack)"] -->|"governed by"| ET
        Emp --> Plan["Retirement Plan"]
    end
```

But now, the management has decided that the office administrators should go into the “defined benefit” retirement plan. The trouble is that office administrators are paid hourly, and this model does not allow mixing. The model will have to change.

The next model proposal is quite simple – just remove the constraints.

<!-- p. 328 -->

Employee * Department

  *[Diagram text: Retirement Plan]*
  *[Diagram text: name : String name : String]*
  *[Diagram text: job title : String]*
  *[Diagram text: Defined Contribution Defined Benefit Hourly Employee Salaried Employee]*
  *[Diagram text: singleton : Defined Contribution]*
  *[Diagram text: tom : Hourly Employee]*
  *[Diagram text: job title = 'janitor' Bob has been switched from]*
  *[Diagram text: Defined Contribution to Defined]*
  *[Diagram text: Benefit.]*
  *[Diagram text: mary : Hourly Employee]*
  *[Diagram text: job title = 'receptionist']*
  *[Diagram text: bob : Hourly Employee singleton : Defined Benefit]*
  *[Diagram text: job title = 'office admin']*
  *[Diagram text: jack : Salaried Employee]*
  *[Diagram text: job title = 'engineer']*
  *[Diagram text: jill : Salaried Employee]*
  *[Diagram text: job title = 'manager']*
> **[Figure 16.15: Proposed model, now under-constrained — p. 328]** `(fig-16-15)`

This allows each employee to be associated with either kind of retirement plan, so each office administrator could be switched. This model is rejected by management because it does not reflect company policy. Some administrators could be switched and others not. Or the janitor could be switched. They want a model that enforces the policy:

Office administrators are hourly employees with defined benefit retirement plans

This suggests that the “job title” field now represents an important domain concept. Refactoring to making that concept explicit as an “Employee Type”, produces

<!-- p. 329 -->

* Employee Type * Employee

  *[Diagram text: Retirement Plan]*
  *[Diagram text: job title : String name : String]*
*

  *[Diagram text: Department]*
  *[Diagram text: Salaried Employee]*
  *[Diagram text: Defined Contribution Defined Benefit Hourly Employee Type]*
  *[Diagram text: Type]*
  *[Diagram text: name : String]*
  *[Diagram text: office admin : Hourly Employee]*
  *[Diagram text: bob : Employee]*
  *[Diagram text: Type]*
  *[Diagram text: singleton : Defined Benefit]*
  *[Diagram text: manager : Salaried Employee]*
  *[Diagram text: jill : Employee]*
  *[Diagram text: Type]*
> **[Figure 16.16: Type object allows requirements to be met. — p. 329]** `(fig-16-16)`

The requirements can be stated in the UBIQUITOUS LANGUAGE.

An Employee Type is assigned to either Retirement Plan or either payroll.

Employees are constrained by the Employee Type.

Access to edit the Employee Type object will be restricted to a “super user” who will only make changes when company policy changed. An ordinary user in the personnel department could change Employees or point them at a different Employee Type.

This model satisfies the requirements, but the developers sense an implicit concept or two. But it is just a nagging feeling at the moment. They don’t have any ideas for what to do about it, so they call it a day.

A static model can cause problems. But problems could be just as bad with a fully flexible system that allowed any possible relationship to be presented. Such a system would be inconvenient to use and wouldn’t allow the organization’s own rules to be enforced.

Fully customizing software for each organization is not practical because, even if each organization could pay for custom software, the organizational structure will likely change frequently.

So such software must provide options to allow the user to configure it to reflect the current structure of the organization. The trouble is that adding such options to the model objects makes them unwieldy. The more flexibility you add, the more complex it all becomes.

**In an application in which the roles and relationships between ENTITIES varies in different situations, complexity can explode. Neither fully general models nor highly customized ones serves the user’s needs. Objects end up with references to other types to cover a variety of cases, or with attributes that are used in different ways in different situations. Or you may end up with many classes that have the same data and behavior, but just have different assembly rules.**

<!-- p. 330 -->

Nestled into our model is another model that is about our model. A KNOWLEDGE LEVEL separates that self- defining aspect of the model and makes its constraints explicit.

KNOWLEDGE LEVEL is an application to the domain layer of the REFLECTION pattern, used in many software architectures and technical infrastructures and described well in [BMRSS1996]. REFLECTION accommodates changing needs by making the software “self-aware”, and making selected aspects of its structure and behavior accessible for adaptation and change. This is done by splitting the software into a base level, which carries the operational responsibility for the application, and a “meta level”, which represents knowledge of the structure and behavior of the software.

Java has some minimal built-in REFLECTION in the form of protocols for interrogating a class for its methods and so forth. These mechanisms allow a program to ask questions about its own design. CORBA has somewhat more extensive but similar REFLECTION protocols. Some persistence technologies extend the richness of that self-description to support partially automated mapping between database tables and objects. There are other technical examples. Fowler shows that this pattern can also be applied within the application domain.

The KNOWLEDGE LEVEL provides two useful distinctions. First, it focuses on the application domain, in contrast to familiar applications of REFLECTION. Second, it does not strive for full generality. Just as a SPECIFICATION can be more useful than a general predicate, a very specialized set of constraints on a set of objects and their relationships can be more useful than a generalized framework. It is simpler and can communicate the specific intent of the designer.

Fowler terminology versus POSA terminology

Knowledge Level Meta Level

Operations Level Base Level

Just to be clear, the reflection tools of the programming language are not for use in implementing the KNOWLEDGE LEVEL of a domain model. Those meta-objects describe the structure and behavior of the language constructs themselves. Instead, the KNOWLEDGE LEVEL must be built of ordinary objects.

Interestingly, the pattern is not called a knowledge “layer”. As much as it resembles layering, reflection involves mutual dependencies running in both directions.

**Create a distinct set of objects that can be used to describe and constrain the structure and behavior of the basic model. Keep these concerns distinct as two “levels”, one very concrete, the other reflecting rules and knowledge that a user or super-user is able to customize.**

Like all powerful ideas, REFLECTION and KNOWLEDGE LEVELS can be intoxicating. This pattern should be used sparingly. It can unravel complexity by freeing operations objects from the need to be jacks-of-all- trades, but the indirection it introduces does add some of that obscurity back in. If the KNOWLEDGE LEVEL becomes complex, the system’s behavior becomes hard to understand for developers and users alike. The users (or super-user) who configure it will end up needing the skills of a programmer, and a meta-level programmer at that. If they make mistakes, the application will behave incorrectly.

Also, the basic problems of data migration don’t completely disappear. When a structure in the KNOWLEDGE LEVEL is changed, existing operations level objects have to be dealt with. It may be possible for old and new to coexist, but one way or another, careful analysis is needed.

All of these issues put a major burden on the designer of a KNOWLEDGE LEVEL. The design has to be robust enough not only to handle scenarios presented in development, but any scenario a user could configure the software for in the future. Applied judiciously, to the points where customization is crucial and would otherwise distort the design, it can solve problems that are very hard to handle any other way.

<!-- p. 331 -->

### Example Continued: Payroll and Pension KNOWLEDGE LEVEL

Our team is back, and, refreshed from a night’s sleep, one of them has started to close in on one of the awkward points. Why were certain objects being secured while others were freely edited? The cluster of restricted objects reminded him of the KNOWLEDGE LEVEL pattern, and he decided to try it as a way of viewing the model. He found that the existing model could already be viewed this way.

* Employee Type

  *[Diagram text: Retirement Plan]*
  *[Diagram text: job title : String]*
  *[Diagram text: Salaried Employee]*
  *[Diagram text: Defined Contribution Defined Benefit Hourly Employee Type]*
  *[Diagram text: Type]*
*

  *[Diagram text: Employee Department]*
name : String * name : String

The restricted edits were in the KNOWLEDGE LEVEL, while the day-to-day edits were in the operational level. A nice fit. All the objects above the line described types or long standing policies. The Employee Type effectively imposed behavior on the Employee.

He was sharing his insight around with his colleagues, when one of the other developers had another insight. The clarity of seeing the model organized by knowledge level had let her spot what had been bothering her the previous day. Two distinct concepts were being combined in the same object. She had heard it in the language the previous day, but hadn’t put her finger on it:

An Employee Type is assigned to either Retirement Plan or either payroll.

But that was not really a statement in the UBIQUITOUS LANGUAGE. There was no “payroll” object in the model. They had spoken in the LANGUAGE they wanted, rather than the one they had. The concept of Employee Type was lumped together arbitrarily with payroll. It hadn’t been so obvious before the KNOWLEDGE LEVEL was separated out, and the very elements in that key phrase all appeared in the same level together…except one.

Based on this insight, she refactored again to this model, which does support that statement.

<!-- p. 332 -->

* Employee Type *

  *[Diagram text: Retirement Plan Payroll]*
  *[Diagram text: job title : String]*
  *[Diagram text: Defined Contribution Defined Benefit Hourly Payroll Salaried Payroll]*
*

  *[Diagram text: Employee Department]*
name : String *

  *[Diagram text: name : String]*
  *[Diagram text: singleton : Defined Benefit]*
  *[Diagram text: office admin : Hourly Employee]*
  *[Diagram text: bob : Employee]*
  *[Diagram text: Type]*
  *[Diagram text: singleton : Hourly Payroll]*
  *[Diagram text: manager : Salaried Employee]*
  *[Diagram text: jill : Employee]*
  *[Diagram text: Type]*
  *[Diagram text: singleton : Salaried Payroll]*
The need for user control of the rules for associating objects drove the team to a model that had an implicit KNOWLEDGE LEVEL. KNOWLEDGE LEVEL was hinted at by the characteristic access restrictions and a thing-thing type relationship. Once it was in place, the clarity it afforded helped produce another insight that disentangled two important domain concepts.

KNOWLEDGE LEVEL, like other large-scale structures, isn’t strictly necessary. The objects will still work without it, and the insight that separated Employee Type from Payroll will still be in place. There may come a time when it doesn’t seem to be pulling its weight an can be dropped. But for now, it seems to tell a useful story about the system and help developers grapple with the model.

♦♦♦

At first glance, KNOWLEDGE LEVEL looks like a special case of RESPONSIBILITY LAYERS, especially the “policy” layer, but it is not. For one thing, dependencies run in both directions between the levels, while lower layers are independent of their upper layers. In fact, KNOWLEDGE LEVEL can coexist with most other large-scale structures, providing an additional dimension of organization.

<!-- p. 333 -->

## PLUGGABLE COMPONENT FRAMEWORK

Opportunities arise in a very mature model that is deep and distilled. A PLUGGABLE COMPONENT FRAMEWORK usually comes into play when a few applications have already been implemented in the same domain.

♦♦♦

**When a variety of applications have to interoperate, all based on the same abstractions but designed independently, translations between multiple BOUNDED CONTEXTS limit integration. A shared kernel is not be feasible for teams that do not work closely together. Duplication and fragmentation raise costs of development and installation, and interoperability becomes very difficult.**

Some successful projects break down their design into components, each with responsibility for certain categories of functions. Usually there is a central hub that all the components plug into, which supports any protocols they need and knows how to talk to the interfaces they provide, although other patterns of connecting components are also possible. The design of these interfaces and the hub that connects them must be coordinated, while more independence is possible designing the interiors.

Several widely used technical frameworks support this pattern, but that is a secondary issue. The basic pattern is a conceptual organization of responsibilities. It can easily be applied within a single Java program. A technical framework is only needed if it solves some essential technical problem like distribution, or sharing a component among different applications.

**Distill an ABSTRACT CORE of interfaces and interactions and create a framework that allows diverse implementations of those interfaces to be freely substituted. Likewise, allow any application to use those components, so long as it operates strictly through the interfaces of the ABSTRACT CORE.**

High-level abstractions are identified and shared across a breadth of the system while specialization occurs in modules. The central hub of the application is an ABSTRACT CORE within a SHARED KERNEL. But multiple BOUNDED CONTEXTS can lie behind the encapsulated component interfaces, so that this structure can be especially convenient when much components are coming from many different sources, or preexisting software that is being integrated.

Not to say components must have divergent models. Multiple components can be developed within a single CONTEXT if the teams CONTINUOUSLY INTEGRATE, or they can define another SHARED KERNEL held in common by a closely related set of components. All these strategies can coexist easily within a large-scale structure of PLUGGABLE COMPONENTS.

There are a few downsides to a PLUGGABLE COMPONENT FRAMEWORK. The first is that this is a very difficult pattern to apply. It requires precision in the design of the interfaces and a deep enough model to capture the necessary behavior in the ABSTRACT CORE. The other major downside is that applications have limited options. If an application needs a very different approach to the domain, they can’t easily do that. They can specialize the model, but they can’t change it without changing the protocol of all the diverse components. As a result, the process of continuous refinement, refactoring toward deeper insight, is more or less frozen in its tracks.

[FJ2000] gives a good glimpse of ambitious attempts at PLUGGABLE COMPONENT FRAMEWORKS in several domains, including a discussion of SEMATECH CIM. The success of such frameworks is a mixed story. Probably the biggest obstacle is the maturity of understanding needed to design a useful framework. A PLUGGABLE COMPONENT FRAMEWORK should not be the first large-scale structure applied on a project; nor the second. The most successful examples have followed after the full development of multiple specialized applications.

### Example: SEMATECH CIM Framework

In a factory producing computer chips, groups (called “lots”) of silicon wafers are moved from one machine to another through hundreds of steps of processing until the microscopic

<!-- p. 334 -->

circuitry being printed and etched into them is complete. Software is needed that can track each individual lot, recording the exact processing that has been done to it, and direct either factory workers or automated equipment to take it to the next appropriate machine and apply the next appropriate process. Such software is called a “manufacturing execution system” (MES).

Hundreds of different machines from dozens of vendors are used, with carefully tailored recipes at each step of the way. Developing MES software that could deal with such a complex mix was daunting and prohibitively expensive. In response, an industry consortium, SEMATECH, developed the CIM Framework.

The CIM Framework is big and complicated and has many aspects, but two aspects are relevant here. First, the framework defines abstract interfaces for the basic concepts of the semiconductor MES domain, in other words, the CORE DOMAIN in the form of an ABSTRACT CORE. These interface definitions include behavior and semantics.

  *[Diagram text: A highly simplified subset of the CIM interfaces]*
  *[Diagram text: <<Interface>>]*
  *[Diagram text: Machine]*
**<<Interface>>** * **<<Interface>>**

  *[Diagram text: <<Interface>> <<Interface>>]*
  *[Diagram text: Process Process]*
**Lot Process Flow** *

  *[Diagram text: Operation uses Machine]*
  *[Diagram text: Tool-Specific]*
  *[Diagram text: custom]*
  *[Diagram text: Wrapper for Implementation]*
  *[Diagram text: implementation]*
  *[Diagram text: Legacy Part- from Vendor]*
  *[Diagram text: Tracking System]*
> **[Figure 16.17 — p. 334]** `(fig-16-17)`

If a vendor produced a new machine, they would have to develop a specialized implementation of the Process Machine interface. If they adhered to that interface, their machine control component should plug into any application based on the CIM Framework.

Having defined these interfaces, they defined the rules by which they could interact in an application. Any application based on the CIM Framework would have to implement a protocol that hosted objects implementing some subset of those interfaces. If this protocol were implemented, and the application strictly observed the abstract interfaces, then the application could count on the promised services of those interfaces regardless of implementation. The combination of those interfaces and the protocol for using them constitutes a tightly restrictive large-scale structure.

<!-- p. 335 -->

  *[Diagram text: User places lot in next machine and logs move into computer]*
  *[Diagram text: Handled In Legacy]*
  *[Diagram text: System]*
  *[Diagram text: Z : Process Y : Process]*
  *[Diagram text: MES Application X : Lot :Process Flow]*
  *[Diagram text: Operation Machine]*
  *[Diagram text: login lot X to mach Y]*
  *[Diagram text: get next operation]*
  *[Diagram text: get next operation]*
  *[Diagram text: operation Z]*
  *[Diagram text: is operation Z supported]*
  *[Diagram text: confirm]*
  *[Diagram text: choose recipe on machine Y]*
  *[Diagram text: load recipe]*
> **[Figure 16.18 — p. 335]** `(fig-16-18)`

The framework has very specific infrastructure requirements. It is tightly coupled to CORBA to provide persistence, transactions, events and other technical services. But the interesting thing about it is the definition of a PLUGGABLE COMPONENT FRAMEWORK that allows people to develop parts of these immense systems independently and smoothly integrate them into immense systems that no one knows all the details of, but everyone understands an overview of.

♦♦♦

The plug-in interface of hub might use a PUBLISHED LANGUAGE.

<<Side Bar>>

How can thousands of people work independently to create a quilt of more than 40,000 panels? A few simple rules provide a large-scale structure for the AIDS Memorial

### Quilt, leaving the details to individual contributors.

### Here's how to create a panel for the Quilt:

  *[Diagram text: Design the panel]*
  *[Diagram text: Include the name of the person you are remembering. Feel free to include additional information such as the]*
  *[Diagram text: dates of birth and death, and a hometown. Please limit each panel to one individual.]*
  *[Diagram text: Choose your materials]*
<!-- p. 336 -->

  *[Diagram text: Remember that the Quilt is folded and unfolded many times, so durability is crucial. Since glue deteriorates with]*
  *[Diagram text: time, it is best to sew things to the panel. A medium-weight, non-stretch fabric such as a cotton duck or poplin]*
  *[Diagram text: works best.]*
  *[Diagram text: Your design can be vertical or horizontal, but the finished, hemmed panel must be 3 feet by 6 feet (90 cm x 180]*
  *[Diagram text: cm)--no more and no less! When you cut the fabric, leave an extra 2-3 inches on each side for a hem. If you can't]*
  *[Diagram text: hem it yourself, we'll do it for you. Batting for the panels is not necessary, but backing is recommended. Backing]*
  *[Diagram text: helps to keep panels clean when they are laid out on the ground. It also helps retain the shape of the fabric.]*
  *[Diagram text: Create the panel]*
  *[Diagram text: To construct your panel you might want to use some of the following techniques:]*
  *[Diagram text: Appliqué: Sew fabric, letters and small mementos onto the background fabric. Do not rely on glue–it won’t last.]*
  *[Diagram text: Paint: Brush on textile paint or color-fast dye, or use an indelible ink pen. Please don't use "puffy" paint; it's too]*
  *[Diagram text: sticky.]*
  *[Diagram text: Stencil: Trace your design onto the fabric with a pencil, lift the stencil, then use a brush to apply textile paint or]*
  *[Diagram text: indelible markers.]*
  *[Diagram text: Collage: Make sure that whatever materials you add to the panel won't tear the fabric (avoid glass and sequins for]*
  *[Diagram text: this reason), and be sure to avoid very bulky objects.]*
  *[Diagram text: Photos: The best way to include photos or letters is to photocopy them onto iron-on transfers, iron them onto]*
  *[Diagram text: 100% cotton fabric and sew that fabric to the panel. You may also put the photo in clear plastic vinyl and sew it to]*
  *[Diagram text: the panel (off-center so it avoids the fold).]*
--AIDS Memorial Quilt Project, www.aidsquilt.org

<<END Sidebar>>

## How Restrictive Should a Structure Be?

The large-scale structure patterns discussed in this chapter range from the very loose SYSTEM METAPHOR to the restrictive PLUGGABLE COMPONENT FRAMEWORK. Other structures are possible, of course, and even within a general structural pattern, there is a lot of choice about how restrictive to make the rules.

For example, RESPONSIBILITY LAYERS dictate a kind of factoring of model concepts and their dependencies, but you could add rules that would specify communication patterns between the layers.

Consider a factory where software directs each part to a machine where it is processed according to some recipe. The correct process was ordered from a Policy layer and executed in an Operations layer. But inevitably there will be mistakes made on the factory floor. The actual situation will not be consistent with the rules of the software. Now, an Operations layer must reflect the world as it is, which means that when a part is occasionally put in the wrong machine, that information must be accepted unconditionally. Somehow, this exceptional condition needs to be communicated to a higher layer, a decision making layer that can use other policies to correct the situation, perhaps by rerouting the part to a repair process or by scrapping it. But Operations does not know anything about higher layers. The communication has to be done in a way that doesn’t create two-way dependencies the lower layers to the higher ones.

Typically, this would be done through some kind of event mechanism. The Operations objects generate events whenever their state changes. Policy layer objects listen for events of interest from the lower layers. When an event occurs that violates a rule, the rule executes an action (which is part of the rule’s definition) that makes the appropriate response, or it might generate an event for the benefit of some still higher layer.

In the banking example above, the value of assets change (operations), shifting the value of segments of our portfolio. When these exceed portfolio allocation limits (policy), perhaps a trader is alerted, who can buy or sell assets to redress the balance.

We could figure this out on a case-by-case basis, or we could decide on a consistent pattern for everyone to follow in interactions of objects of particular layers. A more restrictive structure increases uniformity,

<!-- p. 337 -->

making the design easier to interpret. If the structure fits, the rules are likely to push developers toward good designs. Disparate pieces are likely to fit together better.

On the other hand, the restrictions may take away flexibility developers need. Very particular communication paths might be impractical to apply across BOUNDED CONTEXTS, especially in different implementation technologies, in a heterogeneous system.

So, you have to fight the temptation to build frameworks and regiment the implementation of the large- scale structure. The most important contribution of the large-scale structure is conceptual coherence, and giving insight into the domain. Each structural rule should make development easier.

## Refactoring Toward a Fitting Structure

In an era when the industry is shaking off excessive up-front design, some will see large-scale structure as a throwback to the bad old days of waterfall architecture. But, in fact, the only way a useful structure can be found is from a very deep understanding of the domain and the problem, and the practical way to that understanding is an iterative development process.

A team committed to EVOLVING ORDER must fearlessly rethink the large-scale structure throughout the project lifecycle. The team should not saddle itself with a structure conceived of early on when no one understands the domain or the requirements very well.

Unfortunately, that means that your final structure will not be available at the start, and that means that you will have to refactor to impose it as you go along. This can be expensive and difficult, but it is necessary. There are some general ways of controlling the cost and maximizing the gain.

### Minimalism

One key to keeping the cost down is keep the structure simple and lightweight. Don’t attempt to be comprehensive. Just address the most serious concerns and leave the rest to be handled on a case-by-case basis.

Early on, it can be helpful to choose a loose structure, such as a SYSTEM METAPHOR or RESPONSIBILITY LAYERS. A minimal, weak structure can provide lightweight guidelines that will nonetheless help prevent chaos.

### Communication and Self-Discipline

**First, it is necessary to follow the structure in new development and refactoring. To do this, the structure must be understood by the entire team. The terminology and relationships must enter the**

**UBIQUITOUS LANGUAGE**.

Large-scale structure can provide a vocabulary for the project to deal with the system broadly, and for different people to independently make harmonious decisions. But since most large-scale structures are loose conceptual guidelines, the teams must exercise self-discipline.

Without consistent adherence by the many people involved, structures have a tendency to decay. The relationship of the structure to detailed parts of the model or implementation is not usually explicit in the code, and functional tests do not rely on the structure. Plus, the structure tends to be abstract, so that consistency of application can be difficult to maintain across a large team (or multiple teams).

The kind of conversations that take place on most teams are not enough to maintain a consistent large-scale structure in a system. It is critical to incorporate it into the UBIQUITOUS LANGUAGE of the project, and for everyone to exercise that language relentlessly.

### Restructuring Yields Supple Design

Second, any change to the structure may lead to a lot of refactoring. Since the structure is evolving (as

**system complexity increases and understanding deepens) the entire system has to be changed to adhere to the new structure as it changes. Obviously that is a lot of work, as the system grows.**

<!-- p. 338 -->

One hopeful discovery that I’ve made is that a design with a large-scale structure is usually much easier to transform than one without. This seems to be true even when changing from one kind of structure to another, say METAPHOR to LAYERS. I can’t entirely explain this. Part of the answer is that it is easier to rearrange something when you can understand its current arrangement, and the preexisting structure makes that easier. Partly it is that the discipline that it took to maintain the earlier structure filters through all aspects of the system. But there is something more, I think, because it is even easier to change a system that has had two previous structures.

A new leather jacket is stiff and uncomfortable, but after the first day of wear the elbows have been bent a few times and are easier to bend. After a few more wearings, the shoulders have loosened up, and the jacket is easier to put on. After months of wear, the leather becomes supple and is comfortable and easy to move in. So it seems to be with models that are transformed repeatedly with conceptually sound transformations.

**Ever increasing knowledge is embedded into them and the principle axes of change have been identified and made flexible, while stable aspects have been simplified.**

### Distillation Lightens the Load

Another crucial force that should be applied to the model is continuous distillation. This reduces the difficulty of changing the structure in various ways. First, by removing mechanisms, GENERIC SUBDOMAINS and other support structure from the CORE DOMAIN, there may simply be less to restructure.

If possible, these supporting elements should be defined to fit into the large-scale structure in a simple way. For example, in a system of RESPONSIBILITY LAYERS, a GENERIC SUBDOMAIN could be defined that would fit within a single layer. With PLUGGABLE COMPONENTS, it could be a component, be owned entirely by a single component, or be a SHARED KERNEL between a set of related components. This means that these supporting elements may also have to be refactored to find their place in the structure, but they move independently of the CORE DOMAIN, and tend to be more narrowly focused. And ultimately they are less critical.

The principles of distillation and refactoring toward deeper insight apply even to the large-scale structure itself. For example, the layers may be initially chosen based on a superficial understanding of the domain, and are gradually replaced with deeper abstractions that express the fundamental responsibilities of the system. This sharp-edged clarity that lets people easily see deep into the design is the goal, and it also is part of the means, since it makes manipulation of the system on a large-scale easier and safer.
