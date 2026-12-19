<!-- source_file: 18-conclusions-glossary-appendix.md | pages: 349-359 -->
<!-- part: Part V: Conclusions -->

<!-- p. 349 -->

# Part V. Conclusions

# Epilogues

Although we all get satisfaction from the working on a cutting edge project and from experimenting with interesting ideas and tools, for me it is a hollow experience if the software does not find productive use. In fact, the true test of success is how the software serves over a period of time. I have been able to follow the story of some of my former projects over the years.

Here I’ll follow up on a few projects that I worked on extensively, and that made a Newly Planted Olive Grove serious attempt at domain-driven design, though not systematically and not by that name, of course. All of these projects did deliver software, but some managed to carry through and produce a model-driven design while one slipped off that track. Some of the applications continued to grow and change for many years, while one stagnated and one died young.

The PCB design software storied in Chapter 1 was a smash hit among beta users in the field. Unfortunately, the startup company that had initiated the project utterly failed in its marketing function, and was eventually euthanized. The software is now used by a handful of PCB engineers who have old copies they kept from the beta program. Like any orphan software, it will continue to work until there is a fatal change to some program it is integrated with.

The loan software discussed in Chapter 9 thrived and evolved on much the same track for three years after the breakthrough I wrote about. At that point, the project was spun off as an independent company. In the turmoil of this reorganization, the project manager who had led the project from the beginning was ejected and some of the core developers left with him. The new team had a somewhat different design philosophy, not as fully committed to object modeling, but retaining a distinct DOMAIN LAYER with complex behavior and valuing deep domain knowledge on the development team. Seven years after the spin-off, the software continues to be enhanced with new features. It is the leading application in its field and serves an increasing number of client institutions, as well as being the largest revenue stream for the Seven Years Later company.

On one project I paired with another developer to write a utility the customer needed to produce their core product. The features were fairly complicated and combined in intricate ways. I enjoyed the project work and we produced a supple design with an ABSTRACT CORE. When this was handed off, that was the end of involvement of everyone who had initially developed it, and because it was such an abrupt transition I expected the design features that supported the combinable elements might be confusing and get replaced by more typical case logic. This did not initially happen. When we handed off, the package included a thorough test suite and a DISTILLATION DOCUMENT. They used that document to guide their explorations and, as they explored, they became excited by the possibilities the design presented to them. When I heard their comments a year later, I realized that the UBIQUITOUS LANGUAGE had sparked across and stayed alive, continuing to evolve.

<!-- p. 350 -->

Then, another year later, I heard a different story. The team had encountered new requirements that they didn’t see any way to accomplish within the inherited design. They had been forced to change the design almost beyond recognition. As I probed for more details, I could see that aspects of our model would have made solving those problems awkward. It is precisely such moments when a breakthrough to a deeper model is often possible, especially when, as in this case, the developers had accumulated deep knowledge and experience in the domain. In fact, they had had a rush of new insights and ended up transforming the model and design based on those insights.

They told me this story carefully, diplomatically, expecting, I suppose, that I would be disappointed by their discarding of so much of my work. I am not that sentimental about my designs. The success of a design is not necessarily marked by its longevity. Make an essential system opaque and it will live forever as untouchable legacy. A deep model allows clear vision that can yield new insight, while a supple design facilitates ongoing change. The model they came up with was deeper, better aligned with the real concerns of the users. Their design solved real problems. It is the nature of software to change, and this program has continued to evolve in the hands of the team that owns it.

Until the domain-driven approach is more widespread, the interesting software on many projects will be built in a short, highly productive interval. Eventually the project will transform into something more conventional that may not be able to fully exploit, much less enhance, the power of the deep models that were distilled earlier. I could wish for more, but truly those are successes that deliver sustained value to users over many years.

The shipping examples scattered through the book are loosely based on a project for a major international container shipping company. Early on, the leadership of the project was deeply committed to a domain- driven approach, but never produced a development culture that could fully support it. Several teams with widely different levels of design skill and object experience set out to create modules, loosely coordinated by informal cooperation between team leaders and by a customer-focused architecture team. We did develop a reasonably deep model of the CORE DOMAIN, and there was a viable UBIQUITOUS LANGUAGE.

The company culture fiercely resisted iterative development, and we waited far too long to push out a working internal release. Therefore, problems were exposed at a late stage, when they were more risky and expensive to fix. Some aspects of the model led to performance problems in the database. A natural part of MODEL-DRIVEN DESIGN is the feedback from implementation problems to changes in the model, but by that time there was a perception that we were too far down the road to change the fundamental model. Instead, changes were made to the code to make it more efficient, and its connection to the model was weakened. The initial release also exposed scaling limitations in the technical infrastructure that threw a scare into management. Expertise was brought in to fix the infrastructure problems and the project bounced back. But the loop was never closed between implementation and domain model.

A few teams delivered fine software with complex capabilities and expressive models. Others delivered stiff software that reduced the model to data structures, though even they retained traces of the UBIQUITOUS LANGUAGE. Perhaps a CONTEXT MAP would have helped us as much as anything, as the relationship between the output of the various teams was haphazard. Yet that core model carried in the UBIQUITOUS LANGUAGE did help the teams ultimately to glue together a system.

Although reduced in scope, the project replaced several legacy systems. The whole was held together by a shared set of concepts, though most of the design was not very supple. It has itself largely fossilized into legacy now, five years later, but it still serves the global business 24 hours a day. Gradually, the more successful teams’ influence spread, but time runs out eventually, even in the richest company. The culture of the project never really absorbed MODEL-DRIVEN DESIGN. New development is on different platforms and is only indirectly influenced by the work we did – as they CONFORM to their legacy.

In some circles, ambitious goals like those the shipping company started with have been discredited. Better, it seems, to make simple little applications we know how to deliver. Better to stick to the lowest common denominator of design to do simple things. This conservative approach has its place, and allows for neatly scoped, quick response projects. But integrated model-driven systems promise value that those patchworks

<!-- p. 351 -->

can’t. There is a third way. Domain-driven design allows piecemeal growth of big systems with rich functionality, by building on a deep model and supple design.

I’ll close this list with Evant, a company that develops inventory management software, where I played a secondary supporting role and contributed to an already strong design culture. Others have written about this project as a poster-child of Extreme Programming, but what is not usually remarked upon is that the project was intensely domain-driven. Ever deeper models were distilled and expressed in ever more supple designs. This project thrived until the “dot com” crash of 2001. Then, starved for investment funds, the company contracted, software development went mostly dormant, and it seemed that the end was near. But in Summer 2002, they were approached by one of the top 10 retailers in the world. This potential client liked the product, but needed design changes to allow the application to scale up for an enormous inventory planning operation. It was Evant’s last chance.

Although reduced to four developers, the team had assets. They were highly skilled, with knowledge of the domain and one member with expertise in scaling issues. They had a very effective development culture. And they had a code-base with a supple design that facilitated change. That summer, those four made a heroic development effort resulting in the ability to handle billions of planning elements and hundreds of users. On the strength of these capabilities, Evant won the behemoth client and, soon after, was bought by another company that wanted to leverage their software and their proven ability to accommodate new demands.

The domain-driven design culture (as well as the Extreme Programming culture) survived the transition and was revitalized. Today, the model and design continue to evolve, far richer and more supple two years later than when I made my contribution. And rather than being assimilated into the purchasing company, the existing projects seem to be interested in following the lead of the Evant team. This story isn’t over yet.

No project will ever employ every technique in this book. Even so, any project committed to domain- driven design will be recognizable in a few ways. The defining characteristic is a priority of understanding the target domain and incorporating that understanding into the software. Everything else flows from that premise. Team members are conscious of the use of language on the project and cultivate its refinement. They are hard to satisfy with the quality of the domain model, because they keep learning more about the domain. They see continuous refinement as an opportunity, and an ill-fitting model as a risk. They take design skill seriously because it isn’t easy to develop production quality software that clearly reflects the domain model. They stumble over obstacles, but hold onto their principles as they pick themselves up and continue forward.

<!-- p. 352 -->

# Looking Forward

Weather, ecosystems and biology used to be considered messy, “soft” fields in contrast to physics or chemistry. Recently, however, it has been recognized that the appearance of “messiness” in fact presents a profound technical challenge to discover and understand the order in these very complex phenomena. The field of “complexity” is the vanguard of the sciences. While purely technological tasks have generally seemed most interesting and challenging to talented software engineers, domain-driven design opens up a new area of challenge that is at least equal. Business software does not have to be a bolted together mess. Wrestling a complex domain into a comprehensible software design is an exciting challenge for strong technical people.

We are nowhere near the era of lay people creating complex software that works. Armies of programmers with rudimentary skills can produce certain kinds of software, but not the kind that saves a company in its eleventh hour. What is needed is for tool builders to put their minds to the task of extending the power and productivity of talented software developers. What is needed is sharper ways of exploring domain models and expressing them in working software. I look forward to experimenting with new tools and technologies devised for this purpose.

But while improved tools will be valuable, we mustn’t get distracted by them and loose sight of the core fact that creating good software is primarily a learning and thinking activity. Modeling requires imagination and self-discipline. Tools that help us think or avoid distraction are good. Efforts to automate what must be the product of thought are naïve and counterproductive.

With tools and technology we already have, we can build much more valuable systems than most projects today. We can write software that is a pleasure to use and a pleasure to work on; software that doesn’t box us in as it grows, but creates new opportunities and continues to add value for its owners.

<!-- p. 353 -->

# Glossary

Here are brief definitions of selected terms, pattern names and otherwise, used in the book.

**AGGREGATE,** A cluster of associated objects that are treated as a unit for the purpose of data changes. External references are restricted to on member of the AGGREGATE, designated as the “root”, a set of consistency rules applies within the AGGREGATE’S **boundaries.**

**analysis pattern**, A group of concepts that represent a common construction in business modeling. It may be relevant to only one domain or it may span many domains.

**ASSERTION,** A statement of what a design element must do, independently of how it does it. Ideally, it should be in a form that can be implemented as part of the program.

**BOUNDED CONTEXT,** delimited applicability of a particular model so that team members have a clear and shared understanding of what has to be consistent and how it relates to other models in other contexts

**client**, program element that is calling the element under design, using its capabilities.

**command**, (aka modifier), an operations that affects some change to the systems (e.g, by setting a variable). An operation that creates a side effect.

**CONCEPTUAL CONTOUR**, Scope of classes, operations and AGGREGATES is dictated by natural conceptual distinction, relying on the underlying consistency of the domain itself to make the design more naturally accommodate change.

**context,** The setting in which a word or statement appears that determines its meaning. See BOUNDED CONTEXT.

**CONTEXT MAP,** a representation of the BOUNDED CONTEXTS involved in a project and the actual relationships between them.

**cohesion,** logical agreement and dependence; as, the cohesion of ideas. --Locke. [definition 3 in Merriam- Webster Dictionary].

**CORE DOMAIN,** the distinctive part of the model, central to the user’s goals, that differentiates the application and makes it valuable.

**declarative design,** A form of programming in which a precise description of properties actually controls the software. An executable specification.

**deep model**, An incisive expression of the primary concerns of the domain experts and their most relevant knowledge that sloughs off the superficial aspects of the domain and naïve interpretations.

**distillation,** a process of separating the components of a mixture to extract the essence in a form that makes it more valuable and useful.

**domain**, a sphere of knowledge, influence, or activity <the domain of art> [definition 4 in Merriam- Webster Dictionary].

**domain expert**, A member of a software project whose field is the domain of the application, rather than software development. Not just any user of the software, but someone with deep knowledge of the subject.

**domain layer,** The design and implementation of domain logic constitute the domain layer. The domain model is a set of concepts. In model-driven design, software elements directly correlate to those concepts. The domain layer where those domain design elements live.

**design pattern**, descriptions of communicating objects and classes that are customized to solve a general design problem in a particular context. [GHJV1995, p.3]

**ENTITY,** An object not fundamentally defined by its attributes, but by a thread of continuity and identity.

<!-- p. 354 -->

**FACTORY,** a mechanism for encapsulating complex creation logic and abstracting the type of the created object from the point of view of the client.

**function**, an operation that computes and returns a result without observable side effects.

**immutable,** never changing observable state after creation.

**implicit concept,** A concept necessary to understanding the meaning of a model or design, but which is never mentioned.

**INTENTION-REVEALING INTERFACE,** A design where names of classes, methods, and other elements convey the original developer’s purpose in creating them, and their value to a client developer.

**invariant,** an assertion that must always be true, except during specifically transient situations like the middle of the execution of a method, or the middle of an uncommitted database transaction.

**iteration**, a process in which a program is repeatedly improved in small steps. One of those steps.

**large-scale structure**, a set of high-level concepts and/or rules that establish a pattern of design for an entire system. A language that allows the system to be discussed and understood in broad strokes.

**LAYERED ARCHITECTURE**, a system of separating the concerns of a system, isolating, among other things, a domain layer.

**lifecycle,** a sequence of states an object goes through between creation and deletion, typically with constraints to ensure integrity when going from one state to another.

**model**, a system of abstractions that describe selected aspects of a domain and can be used to solve problems related to that domain.

**MODEL-DRIVEN DESIGN**, a design in which some subset of software elements correspond as closely as possible elements of a model. A process of co-developing a model and implementation that stay aligned with each other.

**modeling paradigm**, a particular style of carving out concepts in a domain, combined with tools to create software analogs of those concepts. (e.g. object-oriented programming and logic programming)

**paradigm**, see modeling paradigm.

**REPOSITORY**, A globally accessible object responsible for finding and retrieving an object that has previously been created and stored.

**responsibility**, a mechanism for encapsulating storage, retrieval and search behavior which emulates a collection of objects. SERVICE, an operation offered as an interface that stands alone in the model, without encapsulating state.

**side effect,** any observable change of state resulting from an operation, even a deliberate update.

**SIDE-EFFECT-FREE FUNCTION,** see function.

**STANDALONE CLASS**, a class that can be understood and tested without reference to any others, except system primitives and basic libraries.

**stateless,** any client can use any instance of a stateless element without regard to the instance’s individual history. May use information that is accessible globally, and may even change that global information (have side-effects), but holds no private state that affects its behavior.

**strategic design,** modeling and design decisions that apply to large parts of the system. Strategic design helps manage large systems. Such decisions affect the entire project, and have to be decided at team level.

**supple design**, A supple design puts the power inherent in a deep model into the hands of a client developer, to enable natural, clear and flexible expressions that give expected results robustly. It leverages

<!-- p. 355 -->

that same deep model to make the design easy for the implementer to mold and reshape to accommodate new insight.

**UBIQUITOUS LANGUAGE**, a language structured around the domain model, and used by all team members to connect all the activities of the team with the software.

**unification**, internal consistency of a model such that each term is unambiguous and no rules contradict.

**VALUE OBJECT,** An object that describes some characteristic or attribute, but carries no concept of identity.

**WHOLE VALUE**, an object that models a single, complete concept.

<!-- p. 356 -->

# References

[AIS1977] Alexander, C., Ishikawa, S., Silverstein, M. 1977. A Pattern Language: Towns, Buildings, Construction. Oxford University Press. [ASAIA1975] Alexander, C., Silverstein, M., Angel, S., Ishikawa, S., Abrams, D. 1975. The Oregon Experiment. Oxford University Press. [Beck 1997] Beck, Kent, 1997. Smalltalk Best Practice Patterns. Prentice Hall PTR. [Beck 2000] Beck, Kent, 2000. Extreme Programming Explained, Embrace Change. Addison-Wesley. [Beck 2002] Beck, Kent, 2002. Test Driven Development: by Example. Addison-Wesley. [BMRSS1996] Buschmann, F., Meunier, R., Rohnert, H., Sommerlad, P., and Stal, M. 1996. P. Pattern-Oriented Software Architecture: A System of Patterns. Wiley. [Cockburn 1998] Cockburn, A., 1998. Surviving Object-Oriented Projects. Addison-Wesley. [EF 1997] Evans, E., Fowler, M. 1997, “Specifications”, Proceedings of PLoP 97 Conference. [FJ 2000] Fayad, M., Johnson, R. 2000. Domain-Specific Application Frameworks. Wiley. [Fowler 1996] Fowler, M., 1996. Analysis Patterns: Reusable Object Models. Addison-Wesley. [Fowler 1999] Fowler, M., 1999. Refactoring: Improving the Design of Existing Code. Addison-Wesley. [Fowler 2002] Fowler, M., 2002. Patterns of Enterprise Application Architecture. Addison-Wesley. [GHJV 1995] Gamma, E., Helm, R., Johnson, R., and Vlissides, J.

1995. Design Patterns. Addison-Wesley. [Kerievsky 2001] Kerievsky, Joshua 2001, “Continuous Learning”, Proceedings of XP 2001 Conference. [Larman 1998] Larman, Craig 1998. Applying UML and Patterns: An Introduction to Object-Oriented Analysis and Design. Prentice Hall. [Meyer 1988] Meyer, Bertrand 1988. Object-oriented Software Construction. Prentice Hall. [MRL1995] Murray-Rust, P., Rzepa, H., Leach, C. Abstract 40. Presented as a poster at the 210th ACS Meeting in Chicago on 21 August 1995. http://www.ch.ic.ac.uk/cml/ [WWW 1990] Wirfs-Brok, R., Wilkerson, B., Wiener, L. 1990. Designing Object-Oriented Software. Prentice Hall.

<!-- p. 357 -->

[WM 2003] Wirfs-Brok, R., McKean, A. 2003. Object Design: Roles, Responsibilities, and Collaborations. Addison-Wesley.

<!-- p. 358 -->

# Appendix: Use of Patterns in This Book

My first “nice car”, shortly after college, was an eight-year-old Peugeot. Sometimes called the “French Mercedes”, this car was well crafted, a pleasure to drive, and had been very reliable. But by the time I got it, it was reaching the age where things start to go wrong, and more maintenance is required.

Peugeot is an old company and has followed its own evolution over many decades. They have their own mechanical terminology, and their designs are idiosyncratic; even the breakdown of functions into parts is sometimes nonstandard. The result is a car that only Peugeot specialists can work on, a potential problem on a grad student income.

On one typical occasion I took the car to a local mechanic to investigate a fluid leak. He examined the undercarriage and told me that oil was “leaking from a little box about two thirds of the way back that seems to have something to do with distributing braking power between front and rear”. He then refused to touch it and advised me to go to the dealership, 50 miles away. Anyone can work on a Ford or a Honda, which makes those cars more convenient and less expensive to own.

I did love that car, but I will never own a quirky car again.

Standard design elements are lacking for domain development, and so every domain model and corresponding implementation is quirky and hard to understand. Moreover, every team has to reinvent the wheel, (or the gear, or the windshield wiper). In the world of object-oriented design, everything is an object, a reference or a message, which, of course, is a useful abstraction. But that does not sufficiently constrain the range of domain design choices and does not to support an economical discussion of a domain model.

To stop with “everything is an object” would be like a carpenter or architect who referred to every room of a house as simply a “room”. There would be the big room with high voltage outlets and a sink, where you might cook. There would be the small room upstairs, where you might sleep. It would take me pages to describe an ordinary house. People who build or use houses realize that rooms follow patterns, patterns with special names, like “kitchen”. This enables economical discussion of house design.

Not only that, but not all combinations of functions turn out to be practical. Why not a room where you bathe and sleep? Wouldn’t that be convenient. But long experience has precipitated into custom and we separate our “bedrooms” from our “bathrooms”. After all, bathing facilities tend to be shared among more people than bedrooms are and require very high privacy even from the others who share the same bedroom. And bathrooms have specialized and expensive infrastructure requirements. Bathtubs and toilets typically end up in the same room because they both require the same infrastructure (water and drainage) and they both demand very high privacy.

Another room that has special infrastructure requirements is that room you might prepare meals in, also known as the “kitchen”. In contrast to the bathroom, a kitchen has no special privacy requirements. Because of its expense, there is typically only one, even in relatively large houses. This also facilitates our communal food preparation and eating customs.

When I say that I want a three bedroom, two bath house with an open-plan kitchen, I have packed a huge amount of information into a short sentence, and I’ve avoided a lot of silly mistakes that could have been made, such as putting a toilet next to the refrigerator.

In every area of design - houses, cars, rowboats, or software - we build on patterns that have been found to work in the past, improvising within establish themes. Sometimes we have to invent something completely new. But by basing standard elements on patterns, we avoid wasting our energy on problems with known solutions so that we can focus on our unusual needs. Also, building from conventional patterns helps us avoid a design so idiosyncratic it is difficult to communicate.

<!-- p. 359 -->

While software domain design is not as mature as other design fields, and in any case may be too diverse to accommodate patterns as specific as those used for car-parts or rooms, there is nonetheless a need to move beyond the “everything is an object” level to at least the equivalent of distinguishing bolts from springs.

A form for sharing and standardizing design insight was introduced in the 1970s by a group of architects led by Christopher Alexander [AIS1977]. Their “pattern language” wove together tried and true design solutions to common problems (much more subtle than my “kitchen” example above). The intent was that builders and users would communicate in this language and be guided by the patterns to produce beautiful buildings that worked well and felt good to the people who used them.

Whatever the architects may think of the idea, it has had a big impact on software design. In the 1990’s software patterns were applied in many ways with some success, notably in detailed design [GHJV95] and technical architectures [BMRSS1996] More recently it has been used to document basic object-oriented design techniques [Larman 1998] and enterprise architectures [Fowler 2002]. It is now a main-stream technique for organizing software design ideas.

### The format for patterns used in this book:

## PATTERN NAME

[Illustration of concept]

Context. Brief explanation of how the concept relates to other patterns. In some cases, a brief overview of the pattern.

♦♦♦

Problem discussion.

**Problem summary.**

Discussion of resolution of problem forces into a solution.

[Therefore,]

**Solution summary.**

Solution consequences. Implementation considerations.

♦♦♦

[Optional: Discussion of implementation challenges. (In Alexander’s original format, this would have been folded into the resolution of problem section, and it is often handled that way in this book. But some patterns demand lengthier discussions of implementation. To keep the core pattern discussion tight, I have moved these into this extension.

♦♦♦

]

Resulting context: Brief explanation of how the pattern leads to later patterns.

The pattern names are meant to become terms in the language of the team. When a pattern name appears in a discussion, it will be FORMATTED to call it out.
