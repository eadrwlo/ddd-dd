<!-- source_file: ch01-crunching-knowledge.md | pages: 12-23 -->
<!-- part: Part I: Putting the Domain Model to Work -->

<!-- p. 12 -->

# Part I. Putting the Domain Model to Work

The 18th century Chinese map above represents the whole world. In the center and taking up most of the space is China, surrounded by perfunctory representations of other countries. This was a model of the world appropriate to that society, which had intentionally turned inward. The worldview that the map represents must not have been helpful in dealing with foreigners. Certainly it would not serve modern China at all. Maps are models, and every model represents some aspect of reality or of an idea that is of interest its. It is a simplification. It is an interpretation of reality that abstracts the aspects relevant to solving the problem at hand and ignores extraneous detail.

Every software program relates to some activity or interest of its user. That subject area to which the user applies the program is the “domain” of the software. Some domains involve the physical world. The domain of an airline-booking program involves real people getting on real aircraft. Some domains are intangible. The domain of an accounting program is money and finance. Software domains usually have little to do with computers, though there are exceptions. The domain of a source-code control system is software development itself.

To create valuable software, we must bring to bear a body of knowledge related to the activities the software will be involved in. The amount of knowledge required can be daunting. The volume and complexity of information can be overwhelming. This is when a development team can use modeling to wrestle with that overload. A model is a selectively simplified and consciously structured form of knowledge. An appropriate model makes sense of information and brings it to bear on a problem.

The domain model is not a particular diagram; it is the idea that the diagram is intended to convey. It is not just the knowledge in a domain expert’s head; it is a rigorously organized and selective abstraction of that knowledge. A diagram can represent and communicate a model, as can carefully written code, as can an English sentence.

Domain modeling is not a matter of making as “realistic” a model as possible. Even in a domain of tangible real-world things, our model is an artificial creation. Nor is it just the construction of a software mechanism

<!-- p. 13 -->

that gives the necessary results. It is more like movie making, loosely representing reality to a particular purpose. Even a documentary film does not show unedited real life. Just as a moviemaker selects aspects of experience and presents them in an idiosyncratic way to tell a story or make a point, a domain model is chosen for its utility.

### The Utility of a Model in Domain-Driven Design

In domain-driven design, there are three basic uses that determine the choice of a model.

1. The model dictates the form of the design of the heart of the software. It is the intimate link between the model and the implementation that makes the model relevant and ensures that the analysis that went into it applies to the final product, a running program. This binding of model and implementation also helps maintenance and continuing development because the code can be interpreted based on understanding the model. (Chapter 3)

2. The model is the backbone of a language used by all team members. Because of the binding of model and implementation, developers can talk about the program in this language. They can communicate with domain experts without translation. And because the language is based on the model, our natural linguistic abilities can be turned to refining the model itself. (Chapter 2)

3. The model is distilled knowledge. The model is the team’s agreed-upon way of structuring domain knowledge, and distinguishing the elements of most interest. A model captures how we choose to think about the domain as we select terms, break down concepts, and relate them. The shared language allows effective collaboration of developers and domain experts to wrestle information into this form. The binding of model and implementation ensures means that experience with early versions of the software are also valid feedback into the modeling process. (Chapter 1)

The next three chapters set out to examine the meaning and value of each of these contributions in turn, and the ways they are intertwined. Using a model in these ways can support the development of software with rich functionality that would otherwise take a massive investment of ad hoc development.

Yet most projects get very little out of their domain model. This book will examine an array of potential obstacles to effective domain development, and ways of getting past those obstacles with design principles ranging from high-level concepts to concrete techniques.

### The Centrality of Domain Functionality

The heart of software is its ability to solve domain related problems for the user. All other features, vital though they may be, support this basic purpose. When the domain is complex, this is a difficult task calling for the concentrated effort of talented and skilled people. Developers have to steep themselves in the domain to build up knowledge of the business. They must hone their modeling skills and master domain design.

Yet this is not the priority on most software projects. Most talented developers do not have much interest in learning about the specific domain they are working in, much less making a major commitment to expand their domain modeling skills. Technical people enjoy quantifiable technical problems that exercise their technical skills. The domain is messy and demands a lot of complicated new knowledge that doesn’t seem to develop a computer scientist’s capabilities.

Instead, the technical talent goes to work on elaborate frameworks, trying to solve domain problems with technology. Complexity in the heart of software has to be tackled head on. To not have this focus is a project risk.

<!-- p. 14 -->

In a TV talk show interview, comedian John Cleese told a story of an event during the filming of “Monty Python and the Holy Grail”. They had been shooting a particular scene over and over, but somehow it wasn’t funny. Finally, he took a break and consulted with fellow comedian Michael Palin (the other actor in the scene), and they came up with a slight variation. They shot one more take, and it turned out funny, so they called it a day.

The next morning Mr. Cleese was looking at the rough cut the film editor had put together of the previous day’s work. Coming to the scene they had struggled with, he found that it wasn’t funny; one of the earlier takes had been used.

He asked the film editor why he hadn’t used the last take, as directed. “Couldn’t use it. Someone walked in-shot,” the editor replied. Mr. Cleese watched the scene again, and then again. Still he could see nothing wrong. Finally the editor stopped the film and pointed out a coat sleeve that was visible for a moment at the edge of the picture.

The film editor was concerned that other film editors who saw the movie would judge his work based on its technical perfection. He was focused on the precise execution of his own specialty, and, in the process, the heart of the scene had been lost. [“The Late Late Show with Craig Kilborn”, CBS, September, 2001]

Fortunately, the funny scene was restored by a director who understood comedy. In just the same way, leaders within a team who understand the centrality of the domain can put their software project back on course when enthusiastic developers get caught up in develop elaborate technical frameworks that do not serve, or actually get in the way of domain development, while development of a model that reflects deep understanding of the domain is lost in the shuffle.

This book will show that domain development holds opportunities to cultivate very sophisticated design skills. The messiness of most business domains is an interesting technical challenge. In fact, in many scientific disciplines, “complexity” is one of the most exciting current topics, as researchers attempt to tackle the messiness of the real world. A software developer has that same prospect when facing a complicated domain that has never been formalized. Creating a lucid model that cuts through that complexity is exciting.

There are systematic ways of thinking that developer’s can employ to search for insight and produce effective models. There are design techniques that can bring order to a sprawling software application. Cultivation of these skills make a developer much more valuable, even in an initially unfamiliar domain.

<!-- p. 15 -->

# 1. Crunching Knowledge

A few years ago, I set out to design a specialized software tool for Printed Circuit Board (PCB) design. One catch: I didn’t know anything about electronic hardware. I had access to some PCB designers, of course, but they typically got my head spinning in three minutes. How was I going to understand enough to write this software? I certainly wasn’t going to become an electrical engineer before the delivery deadline!

We tried the approach of having them tell me exactly what the software should do. Bad idea. They were great circuit designers, but their software ideas usually involved reading in an ASCII file, sorting it, writing it back out with some annotation and producing a report. This was clearly not going to lead to the leap forward in productivity that they were looking for.

These first few meetings were discouraging, but there was a glimmer of hope in the reports they asked for. They always involved “nets” and various details about them. A net, in this domain, is essentially a wire conductor that can connect any number of components on a PCB and carry an electronic signal to everything it is connected to. We had the first element of the domain model.

Net * * Chip

> **[Figure 1.1: I started drawing diagrams for them as we discussed the things they wanted the software to do. I used an — p. 15]** `(fig-1-1)`

informal variant of object interaction diagrams to walk through scenarios.

chip B signal( )

signal( ) chip A net signal()

chip C

> **[Figure 1.2 — p. 15]** `(fig-1-2)`

PCB EXPERT 1: The components wouldn’t have to be chips.

DEVELOPER (ME): So I should just call them components?

EXPERT 1: We call them “component instances”. There could be many of the same component.

EXPERT 2: The “net” box looks just like a component instance.

EXPERT 1: He’s not using our notation. Everything is a box for them, I guess.

DEVELOPER: Sorry to say, yes. I guess I’d better explain this notation a little more.

They constantly corrected me, and as they did I started to learn. We ironed out collisions and ambiguities in their terminology and differences between their technical opinions, and they learned. They began to explain things more precisely and consistently, and we started to develop a model together.

EXPERT 1: It isn’t enough to say a signal arrives at a ref-des, we have to know the pin.

DEVELOPER: Ref-des?

EXPERT 2: Same thing as a component instance. Ref-des is what it’s called in a particular tool we use.

<!-- p. 16 -->

EXPERT 1: Anyhow, a net connects a particular pin of one instance to a particular pin of another.

DEVELOPER: Are you saying that a pin belongs to only one component instance and connects to only one net?

EXPERT 1: Yes, that’s right.

EXPERT 2: Also, every net has a topology, an arrangement that determines the way the elements of the net connect.

DEVELOPER: Ok, how about this?

Component * Instance

Topology

> **[Figure 1.3 — p. 16]** `(fig-1-3)`

To focus our exploration, we limited ourselves, for a while, to studying one particular feature. A “probe simulation” would trace the propagation of a signal to detect likely sites of certain kinds of problems in the design.

DEVELOPER: I understand how the signal gets carried by the Net to all the Pins attached, but how does it go any further than that? Does the Topology have something to do with it?

EXPERT 2: No. The component pushes the signal through.

DEVELOPER: We certainly can’t model the internal behavior of a chip. That’s way too complicated.

EXPERT 2: We don’t have to. We can use a simplification. Just a list of pushes through the component from certain Pins to certain others.

DEVELOPER: Something like this?

[With considerable trial-and-error, together we sketched out a scenario.]

pushes: B.1 -> B.2 B.1 -> B.3 push( ) signal( ) signal( ) pin B.2

comp comp pin B.1 signal() signal( ) inst B inst A pin B.3 signal( )

net signal() pin A.1 pin B.4 pin C.2

> **[Figure 1.4 — p. 16]** `(fig-1-4)`

<!-- p. 17 -->

DEVELOPER: But what exactly do you need to know from this computation?

EXPERT 2: We’d be looking for long signal delays – say, any signal path that was more that two or three hops. It’s a rule of thumb. If the path is too long, the signal may not arrive during the clock cycle.

DEVELOPER: More than three hops… So we need to calculate the path lengths. And what counts as a hop?

EXPERT 2: Each time the signal goes over a Net, that’s one hop.

DEVELOPER: So we could pass the number of hops along, and a Net could increment it, like this.

pushes: B.1 -> B.2 B.1 -> B.3 push( ) signal(1) signal(1) signal(2) pin B.2 net Y pin D.1 signal(1) comp signal(1) inst B signal(1) pin B.1 pin B.3 signal(0) net X signal(1) pin A.1 pin B.4 pin C.2

> **[Figure 1.5 — p. 17]** `(fig-1-5)`

DEVELOPER: The only part that isn’t clear to me is where the “pushes” come from. Do we store that data for every Component Instance?

EXPERT 2: The pushes would be the same for all the instances of a component.

DEVELOPER: So the type of component determines the pushes. They’ll be the same for every instance?

get(1 ) comp Map of pushes: 1 -> 2, 3 type B' 2 -> 4

(2, 3) get Pushes From Pin Number(1 )

comp inst B

> **[Figure 1.6 — p. 17]** `(fig-1-6)`

EXPERT 2: I’m not sure exactly what some of this means, but I would imagine storing push-throughs for each component would look something like that.

DEVELOPER: Sorry, I got a little too detailed there. I was just thinking it through.

DEVELOPER: So, now, where does the Topology come into it?

EXPERT 1: That’s not used for the probe simulation.

DEVELOPER: Then I’m going to drop it out for now, ok? We can bring it back when we get to those features.

<!-- p. 18 -->

And so it went (with much more stumbling than is shown here). Brainstorming and refining; questioning and explaining. The model developed along with my understanding of the domain and their understanding of how the model would play into the solution. A class diagram representing that early model looked something like this.

  *[Diagram text: Component Type]*
pushes From Pin Number(int)

  *[Diagram text: Component]*
  *[Diagram text: Pin Net]*
  *[Diagram text: Instance]*
* * 1

  *[Diagram text: signal(int) signal(int) signal(int)]*
> **[Figure 1.7 — p. 18]** `(fig-1-7)`

```mermaid
flowchart LR
    PinA["Component A: Pin"] --> NetX["Net: X (Conducting Path)"]
    PinB["Component B: Pin"] --> NetX
    NetX --> Rule["Design Rule (Max Delay / Topology)"]
    Probe["Probe Simulation"] -->|"propagates hops across"| NetX
```

After a couple more part-time days of this, I felt I understood enough to attempt some code. I wrote a very simple prototype, driven by an automated test framework. I avoided all infrastructure. There was no persistence, and no U.I. This allowed me to concentrate on the behavior. I was able to demonstrate a simple probe simulation in just a few more days. Although it used dummy data and wrote raw text to the console, it was, none-the-less, doing the actual computation of path-lengths using Java objects. Those Java objects reflected a model shared by the domain experts and myself.

The concreteness of this prototype made clearer to them what the model meant and how it related to the functioning software. From that point, our model discussions became more interactive, as they could see how I incorporated my newly acquired knowledge into the model and then into the software. And they had concrete feedback from the prototype to evaluate their own thoughts.

Embedded in that model, which naturally became much more complicated that the one shown here, was knowledge about the domain of PCB relevant to the problems we were solving. It consolidated many synonyms and slight variations in descriptions. It excluded hundreds of facts that the engineers understood but that were not directly relevant, such as the actual digital features of the components. A software specialist like me could look at the diagrams and in minutes start to get a grip on what the software was about. He or she would have a framework to organize new information and learn faster, to make better guesses about what was important and what was not, and to communicate better with the PCB engineers.

As the engineers described new features they needed, I made them walk me through scenarios of interactions of the objects. When the model objects couldn’t carry us through an important scenario, we brainstormed new ones or changes to old ones crunched their knowledge. We refined the model; the code coevolved. A few months later they had a rich tool that exceeded their expectations.

### Why It Worked

Certain things we did led to this success.

1. Binding model and implementation as soon as possible. That crude prototype forged the essential link.

2. Cultivating a language based on the model. At first, they had to explain elementary PCB issues to me while I had to explain what a class diagram meant. But as the project proceeded, terms taken straight out of the model, organized into sentences consistent with the structure of the model tested the viability of the model immediately upon reaching their ears or mine.

3. Knowledge rich model. The objects had behavior and enforced rules. The model wasn’t just a data schema, it was integral to solving a complex problem. It captured knowledge of various kinds.

<!-- p. 19 -->

4. The model was distilled. Important concepts were added to the model as it became more complete, but equally important, concepts were dropped when they didn’t prove useful or central. When na unneeded concept was tied to one that was needed, a new model was found that distinguished the essential concept so that the other could be dropped.

5. Knowledge crunching. The language combined with sketches and a brainstorming attitude turned our discussions into laboratories of the model, in which hundreds of experimental variations could be exercised, tried and judged.

It is this last point, knowledge crunching, that makes it possible to find a knowledge rich model and ways to distill it. It requires the creativity of brainstorming and massive experimentation.

Financial analysts crunch numbers. They sift through reams of detailed figures, combining and recombining them looking for the underlying meaning, looking for a simple presentation that brings out what is really important – an understanding that can be the basis of a financial decision.

Effective domain modelers are knowledge crunchers. They take a torrent of information and probe for the relevant trickle. They try one organizing idea after another, searching for the simple view that makes sense of the mass. Many models are tried and rejected or transformed. Success comes in an emerging set of abstract concepts that make sense of all the detail. This distillation is a rigorous expression of the particular knowledge that has been found most relevant.

Knowledge crunching is not a solitary activity. A team of developers and domain experts collaborate, typically led by developers. Together they draw in information and crunch it into a useful form. The raw material comes from the minds of domain experts, from users of existing systems, from the prior experience of the technical team with a related legacy system or another project in the same domain. It comes in the form of documents written for the project or used in the business, and lots and lots of talk. Early versions or prototypes feed experience back into the team and change earlier interpretations.

In the old waterfall method, the business experts talked to the analysts, analysts digested and abstracted and passed the result along to the programmers who coded the software. This failed because it completely lacks feedback. The analysts have full responsibility for creating the model based only on input from the business experts. They have no opportunity to learn from the programmers or gain experience with early versions. Knowledge trickles in one direction, but does not accumulate.

Other projects have iteration, but don’t build up knowledge because they don’t abstract. They get the experts to describe a desired feature and they go build it. They show the experts the result and ask them what to do next. If the programmers practice refactoring they can keep the software clean enough to continue extending it, but if programmers are not interested in the domain, they only learn what the application should do, not the principles behind it. Useful software can be built that way, but the project will never gain the kind of leverage where powerful new features unfold as corollaries to older features.

Good programmers will naturally start to abstract and develop a model that can do more work. But when this happens only in a technical setting, without collaboration with domain experts, the concepts are naïve. That shallowness of knowledge produces software that does a basic job but lacks a deep connection to the domain expert’s way of thinking.

The interaction between team members changes as all members crunch the model together. The constant refinement of the domain model forces the developers to learn the important principles of the business they are assisting, rather than mechanically producing functions. The domain experts often refine their own understanding by being forced to distill what they know to essentials, and they come to understand the conceptual rigor software projects require.

**All this makes the team more competent knowledge crunchers. They winnow out the extraneous. They recast the model into an ever more useful form. Because analysts and programmers are feeding into it, it is cleanly organized and abstracted, and can provide leverage for the implementation.**

<!-- p. 20 -->

**Because the domain experts are feeding into it, it reflects deep knowledge of the business and those abstractions are true business principles.**

As the model improves, it becomes a tool for organizing the information that continues to flow through the project. It focuses requirements analysis. It intimately interacts with programming and design. And, in a virtuous cycle, it deepens team member’s insight into the domain, letting them see more clearly and leading to further refinement of the model. These models are never perfect. They evolve. They must be practical and useful in making sense of the domain. They must be rigorous enough to make the application simple to implement and understand.

### Continuous Learning

When we set out to write software, we never know enough. Knowledge on the project is fragmented, scattered among many people and documents, and mixed with other information so that we don’t even know which bits of knowledge we really need. Domains that seem less technically daunting can be deceiving – we don’t realize how much we don’t know. This leads us to make false assumptions.

Meanwhile, all projects leak knowledge. People who have learned something move on. Reorganization scatters the team and the knowledge is fragmented again. Crucial subsystems are outsourced in such a way that code is delivered but not knowledge. And with typical design approaches, the code and documents don’t express the knowledge that was so hard earned, so when the oral tradition is interrupted for any reason, the knowledge is lost.

Highly productive teams consciously grow their knowledge, practicing "continuous learning" [Kerievsky 2001]. For developers, this means improving technical knowledge, along with general domain modeling skills (such as those in this book). But it also includes serious learning about the specific domain they are working in. These self-educated team-members form a stable core of people to focus on the development tasks that involve the most critical areas (see Chapter 15, “Distillation”).

Knowledge is accumulated in the minds of the core team.

At this point, stop and ask yourself a question. Did you learn something about the PCB design process? Although this has been a superficial treatment of the topic, there should be some learning when a domain model is discussed. I learned an enormous amount. I did not learn how to be a PCB engineer. That was not the goal. I learned to talk to PCB experts, understand the major concepts relevant to the application, and sanity-check what we were building.

In fact, we discovered that the probe simulation was a low priority for development and was eventually dropped altogether. With it went the parts of the model that captured understanding of pushing signals through components and counting hops. The core of the application turned out to lay elsewhere, and the model changed to bring those aspects onto center stage. The domain experts had learned more and had clarified the goal of the application. (Chapter 15, “Distillation” will go these issues in depth.)

Even so, the early work was essential. Important model elements were retained, but more importantly, it set in motion the process that made all subsequent work effective: the knowledge gained by team members, developers and domain experts alike, the beginnings of a shared language, and closing the feedback loop through an implementation. A voyage of discovery has to start somewhere.

### Knowledge Rich Design

The kind of knowledge captured in such a model goes beyond “find the nouns”. Business activities and rules are as central to a domain as are the entities involved, and any domain will have various categories of concepts. Knowledge crunching yields models that reflect this kind of insight. In parallel with model changes, developers refactor the implementation to express the model, and giving the application use of that knowledge.

<!-- p. 21 -->

It is with this move beyond entities and values that knowledge crunching can get intense because there may be actual inconsistency among business rules. Domain experts are usually not aware of how complex their mental processes are as, in the course of their work, they navigate all these rules, reconciling contradictions, and filling in gaps with common sense. Software can’t do this. It is through knowledge crunching in close collaboration with software experts that the rules are clarified, fleshed out, reconciled, or placed out of scope.

### Example: Extracting a Hidden Concept

Let’s start with a very simple domain model that is to be used as the basis of an application for booking cargos onto a voyage of a ship.

**Voyage** * **Cargo**

> **[Figure 1.8 — p. 21]** `(fig-1-8)`

We can state that the booking application’s responsibility is to associate each Cargo with a Voyage, recording and tracking that relationship. So far so good. Somewhere in the application code there could be a method like this:

```java
public int makeBooking(Cargo cargo, Voyage voyage) {
int confirmation = orderConfirmationSequence.next();
voyage.addCargo(cargo, confirmation);
return confirmation;
}
```

Standard practice in the shipping industry is to accept more cargo than a particular vessel can carry on a voyage. This is called “over-booking”. Sometimes a simple percentage of capacity is used, such as booking 110% of capacity. In other cases complex rules are applied, favoring major customers or certain kinds of cargo.

This is a basic rule in the shipping domain that would be known to any businessperson in the shipping industry, but might not be understood by all technical people on a software team.

The requirements document contains this line:

```java
Allow 10% overbooking.
```

The class diagram and code now look like this:

  *[Diagram text: Voyage Cargo]*
*

  *[Diagram text: capacity size]*
> **[Figure 1.9 — p. 21]** `(fig-1-9)`

```java
public int makeBooking(Cargo cargo, Voyage voyage) {
double maxBooking = voyage.capacity() * 1.1;
if ((voyage.bookedCargoSize() + cargo.size()) > maxBooking) return –1;
int confirmation = orderConfirmationSequence.next();
voyage.addCargo(cargo, confirmation);
return confirmation;
}
```

<!-- p. 22 -->

Now an important business rule is hidden as a guard clause in an application method. Later we’ll look at the principle of the LAYERED ARCHITECTURE (Chapter 4), which would guide us to refactor the overbooking rule into a domain object, but for now let’s concentrate on how we could make this knowledge more explicit and accessible to everyone on the project.

1. As written, it is unlikely any business expert could read this code to verify the rule.

2. It would be difficult for a technical, non-business person to connect the requirement text with the code.

If the rule were more complex, that much more is at stake.

We can change the design to better capture this knowledge. The overbooking rule is a policy, a commonly used design pattern also known as STRATEGY[GHJV95]. It is usually motivated by the need to substitute different rules, which is not needed here, as far as we know. But the concept we are trying to capture does fit the meaning of a policy, which is an equally important motivation in domain-driven design. (See Chapter ##, “Relating Design Patterns to the Model”.)

  *[Diagram text: Voyage Cargo]*
*

  *[Diagram text: capacity size]*
  *[Diagram text: {sum(cargo.size) < voyage.capacity * 1.1}]*
  *[Diagram text: Overbooking]*
  *[Diagram text: Policy]*
> **[Figure 1.10 — p. 22]** `(fig-1-10)`

The code is now:

```java
public int makeBooking(Cargo cargo, Voyage voyage) {
if (!overbookingPolicy.isAllowed(cargo, voyage)) return –1;
int confirmation = orderConfirmationSequence.next();
voyage.addCargo(cargo, confirmation);
return confirmation;
}
```

### The new Overbooking Policy class contains this method:

```java
public boolean isAllowed(Cargo cargo, Voyage voyage) {
return (cargo.size() + voyage.bookedCargoSize()) <= (voyage.capacity() * 1.1);
}
```

It will now be clear to all that overbooking is a distinct policy, and the implementation of that rule is explicit and separate.

Now, I am not recommending that such an elaborate design be applied to every detail of the domain. Chapter 15, Distillation, goes into depth on how to focus on the important and minimize or separate everything else. This example is meant to show that domain model and design can be used to secure and share knowledge.

<!-- p. 23 -->

1. In order to bring it to this stage, the programmers and everyone involved will have come to understand the nature of overbooking as a distinct and important business rule, not just an obscure calculation.

2. Programmers can show business experts technical artifacts, even code, that should be intelligible to them (with guidance), closing the feedback loop.

### Deep Models

Useful models seldom lie on the surface. As we understand the domain and the needs of the application, we usually discard superficial model elements that seemed important in the beginning, or shift their perspective.

One of the projects that I’ll be drawing on for examples throughout the book was a container shipping system. Since the beginning of a shipment is booking cargo, we developed a model that allowed us to describe the cargo, its itinerary, and so on. This was all necessary and useful, yet the domain experts felt dissatisfied. There was a way they looked at their business that we were missing.

Eventually, we realized that our focus on the handling of cargo, the physical loading and unloading, the movements from place to place, was largely handled by subcontractors or by operational people in the company. The view of our customers was of a series of transfers of responsibility between parties. A process governed transfer of legal and practical responsibility from the shipper to some local carrier, from one carrier to another, and to the consignee. Often, the cargo would sit in a warehouse while important steps were being taken. At other times, the cargo would move through complex physical steps that were not relevant to shipping company’s business decisions. Rather than the logistical emphasis of the itinerary, what came to the fore was legal documents like the bill of lading, and processes leading to release of payments.

This deeper view of the shipping business did not mean there was no itinerary object, but the model changed profoundly. Our view of shipping changed from moving containers from place to place, to transferring responsibility for cargo from entity to entity. Features for handling these transfers of responsibility were no longer awkwardly attached to loading operations, but were supported by a model that came out of an understanding of the significant relationship between those operations and those responsibilities.

Knowledge crunching is an exploration, and you can’t know where you will end up.
