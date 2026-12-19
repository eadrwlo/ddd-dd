<!-- source_file: ch02-communication-and-language.md | pages: 24-36 -->
<!-- part: Part I: Putting the Domain Model to Work -->

<!-- p. 24 -->

# 2. Communication and the Use of Language

The domain model can be the core of a common language for a software project. The model is the set of concepts built up in the heads of people on the project, with terms and relationships that reflect domain insight.

Traditionally emphasis has been on written text documents and diagrams, such as UML diagrams. Agile processes reemphasize less formal diagrams and casual conversation. XP in particular, stresses communication through the code itself and through the tests for that code.

All of these can be valuable in different situations. But to make any of these media work, we have to have to share concepts and a language to express them. The use of language on the project is subtle and all- important.

<!-- p. 25 -->

## UBIQUITOUS LANGUAGE

For first you write a sentence, And then you chop it small; Then mix the bits, and sort them out Just as they chance to fall: The order of the phrases makes No difference at all.

-Lewis Carroll, from “Poeta Fit, Non Nascitur”

To create a supple, knowledge-rich design calls for a versatile, shared team language, and a lively experimentation with language that seldom happens on software projects. The core of such a language comes from the domain model. The UBIQUITOUS LANGUAGE carries knowledge in a dynamic form.

♦♦♦

Domain experts have limited understanding of the technical jargon of software development, but they use the jargon of their field – probably in various flavors. Developers may understand and discuss the system in descriptive, functional terms, devoid of the meaning carried by the expert’s language, or they may create abstractions that provide the basis for their design, yet are not understood by the domain experts. Developers working on different parts of the problem work out their own design concepts and ways of describing things.

Across this linguistic divide, the domain experts vaguely describe what they want. Developers, struggling to understand a domain new to them, vaguely understand. A few members of the team manage to become bilingual, and speak to the domain experts in their language and the developers in theirs, but they become bottlenecks of information flow, and their translations are inexact.

On a project without a common language, developers have to translate for domain experts. Domain experts translate between developers and still other domain experts. Translation is always inaccurate and hides disconnects in understanding between the domain experts and developers, between different developers and between different domain experts. Translation muddles model concepts, which leads to destructive refactoring of code. The indirectness of communication conceals the formation of schisms, where different team members use terms differently but don’t realize it, which leads to unreliable software that doesn’t fit together (see Chapter 12, “Maintaining Model Integrity”). The effort of translation prevents the interplay of knowledge and ideas that lead to deep model insights.

**It is a serious problem when the language used on a project is fractured. Domain experts use their jargon while technical team members have their own language tuned for discussing the domain in terms of design. Translation blunts communication and makes knowledge crunching anemic. Yet none of these dialects can be a common language because none serves all needs.**

**The terminology of day-to-day discussions is disconnected from the terminology embedded in the code (ultimately the most important product of a software project). Even the same person uses different language in speech and in writing, and so the most incisive expressions of the domain often emerge in a transient form that is never captured in the code or even in writing.**

The overhead cost of all the translation, plus the risk of misunderstanding, is simply too high. A project needs a common language that is more than the lowest common denominator. With a conscious effort by

<!-- p. 26 -->

the team, the domain model can provide the backbone for that common language, while connecting team communication to the software implementation. That language can be ubiquitous in the teams work.

A model can be viewed as a language. The vocabulary includes the names of classes and prominent operations. The language provides the means to discuss rules that have been made explicit in the model. It can be supplemented with terms from high-level organizing principles imposed on the model (such as CONTEXT MAPS and large-scale structures, which will be discussed in Chapters 14 and 16). Finally, this language is enriched with the names of patterns the team commonly applies to the domain model.

The model-based language should provide the primary language among developers to describe artifacts in the system, and also to describe tasks and functionality. This same model should provide the language for the developers and domain experts to communicate with each other, and for the domain experts to communicate among themselves about requirements, development planning, and features. The more pervasively the language is used, the more smoothly understanding will flow.

But, the model may simply not be good enough to fill these roles. The specialized jargons of the field are usually more semantically complete and tailored to the problem than the formalized domain model the developers create (though they often contain contradictions and ambiguities). The more subtle and active features of the model often only emerge in the code.

Although it is circular, a prerequisite for an adequate model is commitment by the team to rely on that model. Persistent use of the language will force its weaknesses into the open. The team will experiment and find alternatives to awkward terms or structure. As gaps are found, new words will enter the discussion. With a commitment to the model-based language, these changes will be recognized as changes in the domain model and will lead to updates of class diagrams and renaming of classes and methods in the code. Committed to using this language in the context of implementation, the developers will point out imprecision or contradictions, engaging the domain experts in discovering workable alternatives. When the team forces itself to rely on the model for their language, members will also be motivated to cultivate their modeling skills and work together to apply them.

Of course, domain experts will speak outside the scope of the UBIQUITOUS LANGUAGE, to explain and give context. But within its scope, they should use it, and raise concerns when they find it awkward or incomplete… or wrong. Repeated use in conversation exposes differences in interpretation of terms. By using it pervasively and not being satisfied until it flows, we approach a model that is complete and comprehensible, made up of simple elements that combine to express complex ideas.

Therefore,

**Use the model as the backbone of a language. Commit the team to using that language relentlessly in all communication within the team and in the code. Use the same language in diagrams, writing, and, especially speech.**

**Iron out difficulties by experimenting with alternative expressions, which reflect alternative models. Then refactor the code, renaming classes, methods and modules to conform to the new model. Resolve confusion over terms in conversation, in just the way we converge on agreed meaning of ordinary words. Domain experts object to terms or structures that are awkward or inadequate to convey domain understanding, while developers watch for ambiguity or inconsistency that will trip up design.**

With a UBIQUITOUS LANGUAGE, the model is not just a design artifact. It becomes integral to everything the developers and domain experts do together. Discussion in the LANGUAGE brings to life the meaning behind the diagrams and code.

♦♦♦

<!-- p. 27 -->

A UBIQUITOUS LANGUAGE based on the domain model assumes there is just one model in play. Chapter 14, Maintaining Model Integrity, deals with coexistence of different models and how to keep a model from splintering.

The LANGUAGE is the primary carrier of the aspects of design that don’t appear in code – large-scale structures that organize the whole system (chapter 16), and BOUNDED CONTEXTS that define the relationships of different systems and models (Chapter 14).

### Example Dialogs: Working out a Commercial Shipping Cargo Router

The differences between the two dialogs that follow are subtle, but important. Watch for how much they talk about what the software means to the business versus how it works technically. Are they speaking the same language? Is that language rich enough to carry the discussion of what the application must do?

### Scenario 1: Minimal abstraction of the domain

  *[Diagram text: Cargo]*
  *[Diagram text: cargoId]*
  *[Diagram text: origin]*
  *[Diagram text: Routing Service]*
  *[Diagram text: destination]*
  *[Diagram text: customs clearance (opt)]*
  *[Diagram text: origin]*
  *[Diagram text: weight]*
  *[Diagram text: destination]*
  *[Diagram text: Haz Mat Code]*
  *[Diagram text: customs clearance (opt)]*
  *[Diagram text: populate]*
  *[Diagram text: cargo_bookings table]*
Database table: cargo_bookings

  *[Diagram text: Cargo_ID Transport Load Unload]*
> **[Figure 2.1 — p. 27]** `(fig-2-1)`

USER: So when we change the customs clearance point, we need to redo the whole routing plan.

DEVELOPER: Right. We'll delete all the rows in the shipment table with that cargo id, then we'll pass the origin, destination and the new customs clearance point into the Routing Service and it will repopulate the table. We'll have to have a Boolean in the Cargo so we'll know there is data in the shipment table.

USER: Delete the rows? Ok, whatever. Anyway, if we didn't have a customs clearance point at all before, we'll have to do the same thing.

DEVELOPER: Sure, any time you change the origin, destination or customs clearance point (or enter one for the first time) we'll check to see if we have shipment data and then we'll delete it and then let the Routing Service regenerate it.

USER: Of course, if the old customs clearance just happened to be the right one, we wouldn't want to do that.

DEVELOPER: Oh, no problem. It is easier to just make the Routing Service redo the loads and unloads every time.

USER: Yes, but it is extra work for us to make all the supporting plans for a new itinerary, so we don't want to reroute unless the change necessitates it.

<!-- p. 28 -->

DEVELOPER: Ugh. Well, then, if you are entering a customs clearance point for the first time, we'll have to query the table to find the old derived customs clearance point, and then compare it to the new one. Then we'll know if we need to redo it.

USER: You won't have to worry about this on origin or destination, since the itinerary would always change then.

DEVELOPER: Good. We won't.

### Or…

### Scenario 2: Domain model enriched to support discussion

  *[Diagram text: Route Specification]*
  *[Diagram text: a Route Specification]*
  *[Diagram text: Routing Service]*
  *[Diagram text: Cargo origin]*
  *[Diagram text: destination]*
  *[Diagram text: cargoId customs clearance (opt)]*
  *[Diagram text: weight an Itinerary satisfying]*
  *[Diagram text: Haz Mat Code the Route]*
  *[Diagram text: {Itinerary must satisfy specification} Specification]*
  *[Diagram text: 0..1]*
  *[Diagram text: Itinerary]*
*

  *[Diagram text: Leg]*
  *[Diagram text: load]*
  *[Diagram text: unload]*
> **[Figure 2.2 — p. 28]** `(fig-2-2)`

```mermaid
flowchart LR
    Cargo["Cargo"] -->|"satisfies"| RouteSpec["Route Specification (origin, dest, deadline)"]
    RoutingService["Routing Service"] -->|"finds Itinerary for"| RouteSpec
    RoutingService -->|"returns"| Itinerary["Itinerary (ordered Legs)"]
    Cargo -->|"assigned"| Itinerary
```

USER: So when we change the customs clearance point, we need to redo the whole routing plan.

DEVELOPER: Right. When you change any of the attributes in the Route Specification, we'll delete the old Itinerary and ask the Routing Service to generate a new one based on the new Route Specification.

USER: If we hadn't specified a customs clearance point at all before, we'll have to do the same time.

DEVELOPER: Sure, any time you change anything in the Route Spec, we'll regenerate the Itinerary. That includes entering something for the first time.

USER: Of course, if the old customs clearance just happened to be the right one, we wouldn't want to do that.

DEVELOPER: Oh, no problem. It is easier to just make the Routing Service redo the Itinerary every time.

USER: Yes, but it is extra work for us to make all the supporting plans for a new Itinerary, so we don't want to reroute unless the change necessitates it.

DEVELOPER: Oh. Then we'll have to add some functionality to the Route Specification. Then, whenever you change anything in the Spec, we'll see if the Itinerary still satisfies the Specification. If it doesn't, we'll have the Routing Service regenerate the Itinerary.

USER: You won't have to worry about this on origin or destination, since the Itinerary would always change then.

<!-- p. 29 -->

DEVELOPER: Fine, but it will be simpler for us to just do the comparison every time. The Itinerary will only be generated when the Route Specification is no longer satisfied.

The second dialog conveys more of the intent of the domain expert. The user employed the word "itinerary" in both dialogs, but in the second it was an object the two could discuss precisely, concretely. They discussed the “route specification” explicitly, instead of describing it each time in terms of attributes and procedures.

The two dialogs were deliberately constructed to closely parallel each other. More realistically, the first would have been much more verbose, bloated with explanations of application features and miscommunications. The domain model based terminology of the second design makes the second dialog economical.

### Modeling Out Loud

The disconnect between speech and other forms of communication is particularly harmful because we humans have a genius for spoken language. Unfortunately, when people speak, they usually don’t use the language of the domain model.

That may not ring true for you initially, and there are exceptions. But really listen in the next requirements or design discussion you attend. You’ll hear descriptions of features in business jargon or layman’s versions of the jargon. You’ll hear talk about technical artifacts and concrete functionality. Sure, you’ll hear terms from the domain model. The business jargon contains (we hope) many of these terms. Major nouns in this language are coded as objects that will tend to be mentioned. But do you hear phrases that could even remotely be described in terms of relationships and interactions in your current domain model?

One of the best ways of refining a model is to explore with speech, trying out loud various constructs from possible model variations. Rough edges are easy to hear.

1. If we give the Routing Service an origin, destination, and arrival time, it can look up the stops the cargo will have to make, and, well… stick them in the database.

2. The origin, destination, and so on… it all feeds into the Routing Service, and we get back an Itinerary that has everything we need in it.

3. A Routing Service finds an Itinerary that satisfies a Route Specification.

Playing around with words and phrases is a vital tool to complement the visual (sketching diagrams), code feel, and methodical analysis and design. (Part III of this book will delve into this discovery process and show this interplay in several dialogs.)

In fact, our brains seem to be somewhat specialized for dealing with complexity in spoken language (one good treatment for laymen, like myself, is [Pinker 94]). For example, when people of different language backgrounds come together for commerce, if they don’t have a common language they invent one, a “pidgin”, not as comprehensive as their original languages, but suited to the task at hand. When people are talking, they naturally discover differences in interpretation and the meaning of their words, and they naturally resolve those differences. They find rough spots in the language and smooth them out.

Once I took an intensive Spanish class in college. The rule in the classroom was that not a word of English could be spoken. At first, it was frustrating, felt very unnatural, and required a lot of self-discipline. But eventually we broke through to a level of fluency that we could never have reached through exercises on paper.

As we use the UBIQUITOUS LANGUAGE of the domain model in discussions, especially those with domain experts, with whom we discuss scenarios and requirements, we become more fluent in the language and teach each other its nuances. We naturally come to share the language that we speak in a way that never happens with diagrams and documents.

<!-- p. 30 -->

Bringing about a UBIQUITOUS LANGUAGE on a software project is easier said than done, and we have to fully employ our natural talents to pull it off. Just as a graphical overview can be conveyed rapidly because we take advantage of our specialized visual and spatial capabilities, we can use our innate talent for grammatical, meaningful language to drive model development.

**Play with the model as you talk about the system. Describe scenarios out loud using the elements and interactions of the model, combining concepts in ways allowed by the model. Find easier ways to say what you need to say and then take those new ideas back down to the diagrams and code.**

### One Team, One Language

Technical people often feel the need to “shield” the business experts from the domain model. “Too abstract for them”, “they don’t understand objects”, and “we have to collect requirements in their terminology”. These are just a few of the reasons I’ve heard for having two languages on the team. Forget them. Of course there are technical components of the design that may not be of interest to them, but the core of the model had better be. Too abstract? Then how do you know the abstractions are sound? Do you understand the domain as deeply than they do? Sometimes specific requirements are collected from lower level users, and a subset of the more concrete terminology may be needed for them, but a domain expert is assumed to be capable of thinking somewhat deeply about his or her field. If sophisticated domain experts don’t understand the model, there is something wrong with the model.

Now, at the beginning, when the users are discussing future capabilities of the system that haven’t been modeled yet, there is no model for them to use. But as soon as they begin to discuss these new ideas with the developers, the process of groping toward a shared model begins. It may start out awkward and incomplete, but it will gradually get refined. As the new language evolves, the domain experts must make the extra effort to adopt it, and retrofit any old documents that are still important.

By using this language in discussions with domain experts, you quickly discover areas where your language is inadequate for their needs, or seems wrong to them. You also find areas where the precision of the domain language exposes contradictions or vagueness in their thinking.

The developers and user experts can informally test the model by walking through scenarios, using the model objects step-by-step. This is an opportunity for the developers and user experts to play with the model together, deepening each other’s understanding and refining concepts as they go.

The domain experts can use the language of the model in writing use cases, and can work even more directly with the model by specifying acceptance tests.

The objection to collecting requirements in another terminology is subtler. The domain model will typically derive from the domain experts’ jargon, but will be “cleaned up”, to have sharper, narrower, definitions. The domain experts can and should learn these modified definitions, and should object if these definitions diverge from the meanings in the field. We’ll deal with the coexistence of models on the same project in Chapter 12, Maintaining Model Integrity. Multiplicity of language is often necessary, but the division should never be between the domain experts and the developers.

This is not to say that a developer never uses technical terminology that a domain expert wouldn’t understand. Of course, they have a huge jargon that they need to discuss the technical aspects of the system. Almost certainly, the users will also have specialized jargon that goes well beyond the narrow scope of the application and the understanding of the developers. But these are extensions to the language. These dialects should not contain alternative vocabularies for the same domain that reflect distinct models.

With a UBIQUITOUS LANGUAGE, conversations among developers, among domain experts, and expressions in the code itself are all based on the same language, derived from a shared domain model.

<!-- p. 31 -->

UBIQUITOUS LANGUAGE is Cultivated in the Intersection of Jargons

  *[Diagram text: UBIQUITOUS]*
  *[Diagram text: LANGUAGE]*
technical domain model terms business terms aspects of developers don't design names of BOUNDED CONTEXTS understand

(see Chapter 14)

technical terms terminology of large-scale business terms structure (see Chapter 16) everyone uses that don't appear in design technical design many patterns names patterns from this book

> **[Figure 2.3 — p. 31]** `(fig-2-3)`

## Documents and Diagrams

When I’m in a meeting discussing a software design, I can hardly function without drawing on a white board or sketchpad. A good part of what I draw is UML diagrams, mostly class diagrams or object- interactions.

Some people are naturally visual, and diagrams help people visualize certain kinds of information. UML diagrams are pretty good at communicating relationships between objects, and fair at showing interactions. They do not convey the conceptual definitions of those objects. In a meeting, I would flesh that out in speech as I sketched the diagram, or it would emerge in a dialog with other participants.

Simple, informal UML diagrams can anchor a discussion. Sketch a diagram of three to five objects central to the issue at hand, and everyone can stay focused. Everyone will share a view of the relationships between the objects and, significantly, their names. The spoken discussion can be more effective with this aid. A diagram can be changed as people try different thought experiments, and the sketch takes on some of the fluidity of spoken words, a true part of the discussion. After all, UML stands for Unified Modeling Language.

The trouble comes when people feel compelled to convey the whole model or design through UML. A lot of object model diagrams are too complete and, simultaneously, leave too much out. They are too complete because people feel they have to put all the objects that they are going to code into a modeling tool. As soon as you have all that detail no one can see the forest for the trees.

Yet, in spite of all this detail, the attributes and relationships are only half the story of an object model. That is the half that UML handles most effectively. But the behavior of those objects and the constraints on them are not so easily illustrated. Object interaction diagrams can illustrate some tricky hotspots in the design, but the bulk of the interactions can’t be shown that way. It is just too much work, both to create the diagrams and to read them. And an interaction diagram can still only imply the purpose behind the model.

<!-- p. 32 -->

To include constraints and assertions, UML falls back on text, placed in little brackets, inserted into the diagram.

Behavioral responsibilities of an object can be hinted at through operations names, and implicitly demonstrated with object interaction (or sequence) diagrams, but they cannot be stated. So, this falls to supplemental text or conversation. In other words, UML diagrams cannot convey two of the most important aspects of a model: the meaning of concepts it represents, and what they are meant to do. This doesn’t trouble me because careful use of English (or Spanish, or whatever) can fill this role pretty well.

UML is not a very satisfying programming language. If you feel constrained by the capabilities of UML, you will often have to leave out the most crucial part of the model because it is some rule that doesn’t fit into a box and line diagram. And, of course, a code generator cannot make use of those textual annotations. Every attempt I’ve seen to use the code generation capabilities of the modeling tools has been counterproductive. Even if you use some technology that allows executable programs to be written in a UML-like diagramming language, then the UML diagram is merely another way to view the program itself, and the very meaning of “model” is lost. If you use UML as your implementation language, you will still need other means of communicating the uncluttered model.

Diagrams are a means of communication and explanation, and they facilitate brainstorming. They serve these ends best if they are minimal. Comprehensive diagrams of the entire object model fail to communicate or explain. They overwhelm the reader with detail and they lack meaning. This leads us away from the all-encompassing object model diagram, or even the all-encompassing database of the model. It leads us toward simplified diagrams of conceptually important parts of the object model that are essential to understanding the design. The kinds of diagrams I’ve used in this book are representative of the kind of diagrams I use on projects. They simplify, they explain, and even incorporate a little non-standard notation when it clarifies. They show design constraints, but they are not design specifications in every detail. They represent the skeletons of ideas.

**The vital detail about the design is captured in the code. A well-written implementation should**

transparently reveal the model underlying it. (Seeing that this happens is the subject of the next chapter and much of the rest of this book.) Supplemental diagrams and documents can guide people’s attention to the central points. Natural language discussion can fill in the nuances of meaning. This is why I prefer to turn things inside out from the way a typical UML handles them. Rather than a diagram annotated with text, I write a text document illustrated with selective and simplified diagrams.

Always remember that the model is not the diagram. The diagram’s purpose is to help communicate and explain the model. The code can serve as a repository of the details of the design. Well-written Java is as expressive as UML in its way. Carefully selected and constructed diagrams can serve to focus attention and aide navigation if they are not obscured by a compulsion to represent the model or design completely.

### Written Design Documents

Once a document takes on a persistent form, it often loses its connection with the flow of the project. It is left behind by the evolution of the code, or it is left behind by the evolution of the language of the project. Still, there are valuable roles design documents can fill.

Each Agile process has its own philosophy about documents. Extreme Programming advocates using no extra design documents at all, and letting the code speak for itself. Running code doesn’t lie, as any other document might. The behavior of running code is unambiguous.

Extreme Programming concentrates exclusively on the active elements of a program and executable tests. Comments added to the code do not effect program behavior, so they always fall out of synch with the active code and its driving model. External documents and diagrams do not affect the behavior of the program, so they fall out of synch. On the other hand, spoken communication and ephemeral diagrams on whiteboards do not linger to create confusion. This dependence on the code as communication medium motivates developers to keep the code clean and transparent.

<!-- p. 33 -->

Code as a design document does have its limits. It can overwhelm the reader with detail. While its behavior is unambiguous, that doesn’t mean it is obvious. And the meaning behind a behavior can be hard to convey. In other words, it has some of the same basic problems as comprehensive UML diagrams. And developers are not the only people who need to understand the model.

Verbal communication supplements the code with meaning. But while talking is critical to connecting everyone to the model, a group of any size will probably need the stability and sharability of some written documents.

Many approaches can work. A few specific documents will be suggested much later, in Part IV of this book, but here I’ll describe two general guidelines for evaluating a document.

First, a document shouldn’t try to do what the code already does well. The code already supplies the detail. It already is the ultimately exact specification of program behavior.

It falls to other documents to illuminate meaning, to give insight into large-scale structures, and to focus attention on core elements. It can clarify design intent in a case where the programming language does not support a straight-forward implementation of a concept. Written documents should compliment the code and the verbal communication.

When I document a model in writing, I diagram small, carefully selected subsets of the model and surround them with text. I define the classes and their responsibility in words and frame them in a context of meaning as only a natural language can. But the diagram shows some of the choices that have been made in formalizing and paring down the concepts into an object model. These diagrams can be somewhat casual – even hand-drawn. In addition to saving labor, hand-drawn diagrams have the advantage of feeling casual and temporary. These are good things to communicate because they are generally true of our model ideas.

The greatest value of a design document is to explain the concepts of the model, perhaps its intended style of use, and to help in navigating the detail of the code. Depending on the philosophy of the team, the whole design document could be as simple as a set of sketches posted on the walls, or it could be substantial.

The second criterion is that a document must be involved in project activities. The easiest way to judge this is to observe its interaction with the UBIQUITOUS LANGUAGE. Is the document written in the language people speak on the project (now)? Is it written in the language embedded in the code?

Listen to the UBIQUITOUS LANGUAGE and how it is changing. If the terms explained in a design document don’t start showing up in conversations and code, it is not fulfilling its purpose. Maybe the document is too big or complicated. Maybe it is not focused on a sufficiently important topic. Either people are not reading it or they are not finding it compelling. If it is having no impact on the UBIQUITOUS LANGUAGE, something is wrong.

You may hear the UBIQUITOUS LANGUAGE changing naturally while a document is being left behind. Evidently it does not seem relevant to people, or important enough to update. It could be archived as history, but if it is left active it could actually create confusion and hurt the project. Keeping it up to date through sheer will and discipline wastes effort, if the document isn’t playing an important role.

The UBIQUITOUS LANGUAGE allows other documents, such as requirements specifications, to be more precise and unambiguous. As the domain model comes to reflect the most relevant knowledge of the business, application requirements become scenarios within that model, and the UBIQUITOUS LANGUAGE can be used to describe such a scenario in terms that directly connect to the MODEL-DRIVEN DESIGN. Specifications can often be simpler, since they do not have to convey business knowledge that is behind the model.

Now let’s return to that desire of the XP community and some others to rely on the bedrock of the executable code and its tests. Much of this book discusses ways to make the code convey meaning through a MODEL-DRIVEN DESIGN (Chapter 3), and well written code can be very communicative, but this does not guarantee that what it communicates is accurate. Unlike the inescapable accuracy of the behavior caused by a section of code, a method name can be ambiguous, misleading, or out of date with the internals of the method.

<!-- p. 34 -->

This is a major selling point of approaches like declarative design (discussed in Chapter ##) in which a statement of the purpose of a program element determines its actual behavior in the program. The drive to generate programs from UML is partly motivated by this, though it generally hasn’t worked out too well so far.

Accurately communicating the intent of code with current standard technology requires discipline and a certain way of thinking about design (discussed at length in Part III). To communicate effectively, the code is based on the same language that the requirements are written in -- the same language that the developers speak with each other and the customers.

It also takes discipline to use documents effectively. By keeping them minimal and focusing on complimenting code and conversation, documents can stay connected to the project. Let the UBIQUITOUS LANGUAGE and its evolution be your guide to choosing documents that live and get woven into the project’s activity.

### Explanatory Models

The thrust of this book is that one model should underlie implementation, design, and team communication. Having separate models for these separate purposes poses a hazard.

Models can also be valuable as education aides to teach about the domain. The model that drives the design is one view of the domain, but it may aide learning to have other views, used only as educational tools, to communicate general knowledge of the domain. For this purpose, people can use pictures that are not models, or other kinds of models unrelated to software design.

One particular reason other models are needed is scope. The technical model that drives the software development process must be strictly pared down to the necessary minimum to fulfill its functions. An explanatory model can include aspects of the domain that provide context that clarifies the more narrowly scoped model.

Explanatory models provide the freedom to create much more communicative styles tailored to a particular topic. Visual metaphors used by the domain experts in a field often provide clearer explanations, educating developers and harmonizing experts. It also presents the domain in a way that is simply different, and multiple different explanations help people learn.

There is no need for these to be object models, and it is generally best they not be. It is especially important to avoid UML. This avoids any false impression of correspondence with the software design. While there often is some correspondence between an explanatory model and the model that drives design, it will seldom be exact. To avoid confusion, everyone must be conscious of the distinction.

### Example: Shipping Operations and Routes

Consider an application that tracks cargos for a shipping company. The model includes a detailed view of how port operations and vessel voyages are assembled into an operational plan for a cargo (a “route”). But to the uninitiated, a class diagram may not be too illuminating.

<!-- p. 35 -->

  *[Diagram text: Class Diagram for Shipping Route]*
  *[Diagram text: Voyage Route]*
  *[Diagram text: {ordered} {ordered}]*
* *

  *[Diagram text: Transport Leg]*
  *[Diagram text: Leg]*
  *[Diagram text: departureTime]*
  *[Diagram text: arrivalTime]*
  *[Diagram text: from to load unload]*
  *[Diagram text: Location Port Operation]*
> **[Figure 2.4 — p. 35]** `(fig-2-4)`

In a case like this, an explanatory model can go a long way to helping team members understand what this actually means. Here is another way of looking at the same concepts.

  *[Diagram text: Explanatory Model for Shipping Route]*
on-board vessel on-board train voyage A voyage B

loading by vendor unloading by loading by vendor ABC vendor XYZ XYZ

on ground in port location LGB03

> **[Figure 2.5 — p. 35]** `(fig-2-5)`

Each line represents either a port operation (loading or unloading the cargo), or cargo sitting in storage on the ground, or cargo sitting on a ship in route.

This sort of diagram can help a developer, or a domain expert, understand the more rigorous software model diagrams. Together they are easier to understand than either of them alone.

<!-- p. 36 -->
