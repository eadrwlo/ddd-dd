<!-- source_file: ch17-bringing-strategy-together.md | pages: 339-348 -->
<!-- part: Part IV: Strategic Design -->

<!-- p. 339 -->

# 17. Bringing the Strategy Together

The preceding 3 presented a lot of principles and techniques for domain-driven strategic design. Now it is time to bring them all together. How does a large-scale structure coexist with a CONTEXT MAP? Where do the building blocks fit in? You have to devise a single strategic design for a project, probably applying several of the patterns. What do you do first? Second? Third? How do you go about devising your strategy?

## Bringing Together Large-Scale Structures and BOUNDED CONTEXTS

  *[Diagram text: BOUNDED]*
  *[Diagram text: CORE DOMAIN CONTEXT]*
  *[Diagram text: concepts]*
  *[Diagram text: enter]*
  *[Diagram text: relate/organize]*
  *[Diagram text: with]*
  *[Diagram text: Large-Scale]*
  *[Diagram text: Structure]*
  *[Diagram text: distill]*
  *[Diagram text: EVOLVING]*
  *[Diagram text: through]*
  *[Diagram text: ORDER]*
The three basic principles of strategic design (context, distillation, and large-scale structure) are not substitutes for each other, they are complementary and can interact in many ways. For example, a large- scale structure can exist within one BOUNDED CONTEXTS or it can cut across them and organize the CONTEXT MAP.

The previous examples of RESPONSIBILITY LAYERS were confined to one BOUNDED CONTEXT. This is easiest way to explain the idea, and a common use of the pattern. In this scenario, the meaning of layer names is restricted to that CONTEXT, just as the names of model elements or subsystem interfaces that exist within that CONTEXT.

<!-- p. 340 -->

Structuring an OBJECT MODEL within a single BOUNDED CONTEXT

Operations

  *[Diagram text: Cargo Route]*
Potential

  *[Diagram text: Transport Leg]*
17. 1

This can be valuable in a very complicated model, raising the complexity ceiling of how much can be maintained in a single, unified BOUNDED CONTEXT.

But on many projects the greater challenge is understanding how disparate parts fit together. They may be partitioned into separate contexts, but what part does each play in the whole integrated system and how do they relate to each other? Then the large-scale structure can be used to organize the CONTEXT MAP. In this case, the terminology of the structure applies to the whole project (or at least some clearly bounded part of it).

Structure imposed on the relationships of components with distinct BOUNDED CONTEXTS

O Transport Network p e CONTEXT ra query/translate **Network**

  *[Diagram text: Routing]*
tio **Service Traversal** n **Service Network** s **Generation** Booking CONTEXT **Service**

P query/translate o **Transport Leg** te **Repository** n tia Transport Schedule l CONTEXT

17. 2

<!-- p. 341 -->

Suppose you want to adopt RESPONSIBILITY LAYERS, but you have a legacy system that wasn’t organized in a way consistent with your desired large-scale structure. Do you have to give up your LAYERS? No, but you have to acknowledge the actual place the legacy has within the structure. In fact, it may help to characterize the legacy. The SERVICES the legacy provides may in fact be confined to only a few LAYERS. To be able to say that the legacy system fits within particular responsibility layers concisely describes a key aspect of its scope and role.

Structure that allows some components to span layers

  *[Diagram text: ANTICORRUPTIONLAYER]*
  *[Diagram text: presents SERVICES to]*
  *[Diagram text: other CONTEXTS.]*
  *[Diagram text: query/translate]*
O

  *[Diagram text: Network]*
p Transport e **Traversal** ra **Service** Network CONTEXT

  *[Diagram text: Leg export]*
tio

  *[Diagram text: Translation Network]*
n **Service Routing Generation** s **Service Service**

Legacy Booking CONTEXT Shipping Coordination query/translate P CONTEXT **Transport** o **Schedule** te

  *[Diagram text: Repository]*
n Transport Schedule tia CONTEXT l

  *[Diagram text: REPOSITORY interface]*
  *[Diagram text: encapsulates messy]*
  *[Diagram text: realities of  querying]*
  *[Diagram text: legacy.]*
17. 3 If the legacy subsystem’s capabilities are being accessed through a FAÇADE, you may be able to design each SERVICE offered by the FAÇADE to fit within one layer.

The interior of the Shipping Coordination application, being a legacy in this example, is a presented as an undifferentiated mass. But on a team with a well-established large-scale structure could choose to build in a CONTEXT that spans multiple LAYERS using the same structure internally to structure the OBJECT MODEL.

<!-- p. 342 -->

O query/translate

  *[Diagram text: Network]*
p Transport

  *[Diagram text: Routing Traversal]*
e Network CONTEXT ra **Service Service**

  *[Diagram text: create]*
tio

  *[Diagram text: Network]*
n **Generation** s Shipping **Service** **Cargo Route** Booking/ Scheduling CONTEXT

  *[Diagram text: query/translate]*
  *[Diagram text: Transport]*
P **Transport**

  *[Diagram text: Leg]*
o **Leg** te *

  *[Diagram text: Repository]*
n tia l

  *[Diagram text: The three objects shown from]*
  *[Diagram text: this OBJECTMODEL have meaning]*
  *[Diagram text: only within this CONTEXT, but the]*
  *[Diagram text: model is organized by the same]*
  *[Diagram text: large-scale structure as the]*
  *[Diagram text: CONTEXTMAP.]*
17. 4

Of course, since each BOUNDED CONTEXT is its own name-space, a structure could be used to organize the OBJECT MODEL within one CONTEXT, while another was used a neighboring CONTEXT and still another was used to organize the CONTEXT MAP. However, going too far down that path can erode the value of the large- scale structure as a unifying set of concepts for the project.

## Bringing Together Large-Scale Structures and Distillation

Large-scale structure and distillation also complement each other. The large-scale structure can help explain the relationships within the CORE DOMAIN and between generic subdomains.

<!-- p. 343 -->

Modules of the CORE DOMAIN (in bold) and GENERIC SUBDOMAINS are clarified by the layers

17. 5

**At the same time, the large-scale structure itself may be an important part of the CORE DOMAIN**. For example, the importance of distinguishing the layering of potential, operations, policy and decision support distills an important insight very fundamental to the business problem addressed by the software. This is especially useful if a project is chopped up into many BOUNDED CONTEXTS, so that the objects of the CORE DOMAIN don’t have meaning over much of the project.

## Assessment First

When you are tackling the strategic design for the first time on a project, where do you start? Strategically, the most important thing is to start from a clear assessment of the current situation.

1. Draw a CONTEXT MAP. Can you draw a consistent one or are there ambiguous situations?

<!-- p. 344 -->

2. Attend to the use of language on the project. Is there a UBIQUITOUS LANGUAGE? Is it rich enough to help development?

3. Understand what is important. Is the CORE DOMAIN identified? Is there a DOMAIN VISION STATEMENT? Can you write one?

4. Does the technology of the project work for or against a MODEL-DRIVEN DESIGN?

5. Do the developers on the team have the necessary technical skills?

6. Are the developers knowledgeable about the domain? Are they interested in the domain?

You won’t find perfect answers, of course. You know less about this project than you ever will in the future. But this gets you a solid starting point. By the time you have specific initial answers to these questions, you’ll have start getting insight into what most urgently needs to be done. As time goes along, you can refine the answers, especially the CONTEXT MAP, DOMAIN VISION STATEMENT, and any other artifacts you’ve created, to reflect changed situations and new insights.

## Who Sets the Strategy

Traditionally, architecture is handed down, developed before application development begins, from a team that has more power in the organization than the application development team. But it doesn’t have to be that way. That way doesn’t usually work very well

Strategic design must, by definition, apply across the project. There are many ways to organize a project, and I don’t want to be too prescriptive. However, there are some requirements for any decision making process to be effective.

First, let’s take a quick look at the styles I’ve seen provide some value in practice (thus ignoring the old “wisdom from on-high” style).

### Emergent Structure from Application Development

A team capable of doing these things must be disciplined, it must have very good communication. Such a team can use EVOLVING ORDER to arrive at a shared set of principles to operate from so that order is organic rather than imposed by fiat.

This is the typical model for an Extreme Programming team. The structure may emerge completely spontaneously from the insight of any programming pair. More often, having an individual or a subset of the team with some oversight responsibility for large-scale structure helps keep the structure unified. This works particularly if this person is a hands-on developer on the team and is not considered the source of all such decisions so much as an arbiter and communicator. On the Extreme Programming teams I have seen, such strategic design leadership seems to have emerged spontaneously, often in the person of the coach. Whoever this natural leader is, he or she is still a member of the development team. It follows that the development team must have at least a few people of the caliber to make design decisions that will affect the whole project.

When a large-scale structure spans multiple teams, informal collaboration of members of closely affiliated teams may emerge. With a committee like this, the discoveries that lead to the idea for a large-scale structure still happen on an application team, but then the options are discussed with representatives of the various teams. After assessing the impact, they may decide to adopt it, or modify it, or leave it on the table. All the teams attempt to move together in this loose affiliation. This can work when there are relatively few teams, when they are all committed to coordinating with each other, when their design capabilities are comparable, and when their structural needs are similar enough to be met by a single large-scale structure.

<!-- p. 345 -->

### Customer Focused Architecture Team

When the strategy will be shared among several teams some centralization of decision does seem attractive. The failed model of the ivory tower architect is not the only possibility. An architecture team can act as a peer with various application teams, helping to coordinate and harmonize their large-scale structures as well as BOUNDED CONTEXT boundaries and other cross-team technical issues. To be useful in this, they must have a mindset that emphasizes application development.

On an org chart, this may look just like the traditional architecture team, but they are actually distinct in every activity. This is a true collaboration with development, discovering patterns along with the developers, experimenting with various teams to reach distillations, and getting their hands dirty.

I have seen this a couple of times, when a project ends up with a lead architect who does most of the things on the following list.

### What is essential for strategic design decisions to be effective?

**Must reach entire team**

Obviously, if everyone doesn’t know the strategy and follow it, it is irrelevant. This is one of the points that leads people to organize around centralized architecture teams with official “authority” -- so that the same rules will be applied everywhere. Ironically, the ivory tower architect often gets ignored or bypassed. Lack of hands-on contact and lack of feedback from attempts to apply the rules to real applications makes their rules impractical.

On a project with very good communication, a process where strategic design emerges from the application team may actually reach everyone more effectively. It will be relevant, and it will have the authority that attaches to intelligent community decisions.

Whatever the system, be less concerned with what authority is bestowed by management than the actual relationship the developers have with the strategy.

**Must absorb feedback**

Creating an organizing principle, large-scale structure, or distillation of this subtlety requires a really deep understanding of the needs of the project and the concepts of the domain. The only people who have that depth of knowledge are the members of the application development team. This is why application architectures created by architecture teams are so seldom helpful, in spite of the undeniable talent of many of the architects.

Unlike technical infrastructure and architectures, strategic design does not itself involve writing a lot of code although it influences all development. What it does require is involvement with the application development teams. An experienced architect may be able to listen to ideas coming from various teams may be able to facilitate the development of a generalized solution.

One technical architecture team I worked with actually circulated its own members through the various application development teams that were attempting to use the framework. The pulled into the architecture team hands-on experience of the challenges facing the developers, while simultaneously transferring the knowledge of how to apply the subtle features of the framework. Strategic design has this same need of a tight feedback loop.

**Must allow evolution**

Effective software development is a highly dynamic process. When the highest level of decisions is set in stone, the team has fewer options when it must respond to change. EVOLVING ORDER addresses this by emphasizing ongoing change to the large-scale structure in response to deepening insight. This still leaves the question of who makes these decisions.

<!-- p. 346 -->

When too many design decisions are preordained, the development team can be hobbled, without the flexibility to solve the problems they are charged with. So, while a harmonizing principle can be valuable, it must grow and change with the ongoing life of the development project, and it must not take too much power away from the application developers, whose job is hard enough as it is.

Strong feedback helps, since new innovations emerge from understanding the obstacles encountered in building applications and from the unexpected opportunities discovered along the way.

**Must not siphon off all the best and brightest**

Design at this level calls for sophistication that is probably in short supply. Managers tend to move the most technically talented developers into architecture teams and infrastructure teams because they want to leverage the skills of these advanced designers. For their part, the developers are attracted to the opportunity to have a broader impact, or to work on what are considered by many to be more interesting problems. And there is prestige attached to being a member of one of these elite teams.

This pair of forces often leaves only the least technically sophisticated developers to actually build applications. Building good applications takes design skill, so this is a setup for failure. Even if the strategy team follows all the other points on this list and creates a great strategic design, the application team won’t have the design sophistication to follow it.

Conversely, such teams almost never include the developer who has extensive experience in the domain, but maybe weaker design skill. Strategic design is not a purely technical task, and so cutting themselves off from these guys who know everything hobbles their efforts further.

It is essential to have strong designers on all application teams. It is essential to have domain knowledge on any team attempting strategic design. Maybe this means hiring more advanced designers. Maybe it means keeping the strategy team small or part-time. I’m sure there are many ways that work, but any effective strategy team has to have a partner of an effective application team.

**Minimalism and Humility**

Distillation and minimalism is essential to any good design work, but minimalism is even more critical for strategic design, because even the slightest ill-fit has a terrible potential of getting in the way. Separate architecture teams have to be especially careful because have less feel for the obstacles they might be placing in front of application teams. At the same time, their enthusiasm for their primary responsibility makes them more likely to get carried away. I’ve seen this many times, and I’ve even done it. One good idea leads to another and we end up with an overbuilt architecture that is counter-productive.

Instead, we have to discipline ourselves to produce organizing principles and core models are pared down to contain nothing that does not significantly improve the clarity of the design. The truth is, almost everything gets in the way of something, so it had better be worth it. Realizing that your best idea is likely to get in somebody’s way takes humility.

**Objects are Specialists; Developers are Generalists**

The essence of good object design is to give each object a clear and narrow responsibility and reduce interdependence to an absolute minimum. Sometimes we try to make interactions on teams as tidy as they should be in our software. A good project has lots of people sticking their nose in other people’s business. Developers play with frameworks. Architects write application code. Everyone talks to everyone. It is efficiently chaotic. Objects are specialists; developers are generalists.

Because I’ve made the distinction between “strategic design” and other kinds of design to help clarify the tasks, it seems incumbent on me to point out that two kinds of design activity does not mean two kinds of people. Creating a supple design based on a deep model is an advanced design activity, but the details are

<!-- p. 347 -->

so important that it has to be done by someone working with the code. Strategic design emerges out of application design, yet it requires a big picture view of activity possibly spanning multiple teams. People love to find ways to chop up tasks so that one person is a design experts don’t have to know the business and domain experts don’t have to understand technology. There is a limit to how much an individual can learn, but overspecialization takes the steam out of domain-driven design.

### The Same Goes for the Technical Frameworks

Technical frameworks can greatly accelerate application development, including the DOMAIN LAYER, by providing an infrastructure layer that frees the application from implementing basic services, and by helping to isolate the domain from other concerns. But there is a risk that an architecture can interfere with expressive implementations of the domain model and easy change. This can happen even when the framework designers had no intention of venturing into the domain or application layers.

The same biases that limit the downside of strategic design can help with technical architecture. Evolution, minimalism, and involvement with the application development team can lead to a continuously refined set of services and rules that genuinely help application development without getting in the way. Architectures that don’t follow this path will either stifle the creativity of application development or will find their architecture circumvented, leaving application development, for practical purposes, with no architecture at all.

There is one particular attitude that can ruin frameworks in particular:

**Don’t write frameworks for dummies to use**

Divisions that assume some people are not smart enough to design are likely to fail because they underestimate the difficulty of application design. If those people are not smart enough to design, they shouldn’t be assigned to develop software. If they are smart enough, then the attempts to coddle them will only put up barriers between them and the tools they need.

This attitude also poisons the relationship between teams. I’ve ended up on arrogant teams like this and find myself apologizing to developers in every conversation, embarrassed by my association. (I’ve never managed to change such a team, I’m afraid.)

Now, encapsulating irrelevant technical detail is completely different from the kind of prepackaging I’m disparaging. It is hard to describe the difference in a generalized way. You can tell the difference most easily by asking what the expectation is of the person who will be using the tool/framework/components. If there seems to be a high respect for the user of the framework, then you are probably on the right track.

<<SIDE BAR>>

A group of architects (the kind who design physical buildings), led by Christopher Alexander, were advocates of piecemeal growth in the realm of architecture and city planning. They explained very nicely why master plans fail.

Without a planning process of some kind, there is not a chance in the world that the University of Oregon will ever come to possess an order anywhere near as deep and harmonious as the order that underlies the University of Cambridge. The master plan has been the conventional way of approaching this difficulty. The master plan attempts to set down enough guidelines to provide for coherence in the environment as a whole – and still leave freedom for individual buildings and opens spaces to adapt to local needs. …and all the various parts of this future university will form a coherent whole, because they were simply plugged into the slots of the design. …in practice master plans fail – because they create totalitarian order, not organic order. They are too rigid; they cannot easily adapt to the natural and unpredictable

<!-- p. 348 -->

changes that inevitably arise in the life of a community. As these changes occur… the master plan becomes obsolete, and is no longer followed. And even to the extent that master plans are followed…they do not specify enough about connections between buildings, human scale, balanced function, etc. to help each local act of building and design become well-related to the environment as a whole. …The attempt to steer such a course is rather like filling in the colors in a child’s coloring book… At best, the order which results from such a process is banal. …Thus, as a source of organic order, a master plan is both too precise, and not precise enough. The totality is too precise: the details are not precise enough. …the existence of a master plan alienates the users [since, by definition] the members of the community can have little impact on the future shape of their community because most of the important decisions have already been made.

The Oregon Experiment, 1975 (pp. 16-28), [ASAIA1975]

They advocate instead a set of principles that all community members apply to every act of piecemeal growth, so that “organic order” emerges, well adapted to circumstances.

<<END SIDE BAR>>
