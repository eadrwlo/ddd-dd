<!-- source_file: ch10-supple-design.md | pages: 170-206 -->
<!-- part: Part III: Refactoring Toward Deeper Insight -->

<!-- p. 170 -->

# 10. Supple Design

The ultimate purpose of software is to serve users. But first it has to serve developers. This is especially true in a process that emphasizes refactoring. As the program evolves, developers will rearrange and rewrite every part. They will integrate the domain objects into the application and with new domain objects. Even years later, maintenance programmers will be changing and extending the code. People have to work with this stuff. But will they want to?

When software with complex behavior lacks a good design, it becomes hard to refactor or combine elements. Duplication starts to appear as soon as a developer isn’t confident of predicting the full implications of a computation. Duplication is forced when design elements are monolithic so that the parts cannot be recombined. Classes and methods can be broken down for better reuse, but it gets hard to keep track of what all the little parts do. When software doesn’t have a clean design, developers dread even looking at the existing mess, much less making a change that could aggravate the tangle or break something through an unforeseen dependency. In any but the smallest systems, this places a ceiling on the richness of behavior it is feasible to build. It stops refactoring and iterative refinement.

To have a project accelerate as development proceeds rather than get weighed down by its own legacy demands a design that is a pleasure to work with; inviting to change. A supple design.

Supple design is the complement to deep modeling. Once you’ve dug out implicit concepts and made them explicit, you have the raw material. Through the iterative cycle you hammer that material into a useful shape, cultivating a model that simply and clearly captures the key concerns and shaping a design that allows a client developer to really put that model to work. Development of the design and code leads to insight that refines model concepts. Round and round – we’re back to the iterative cycle and refactoring toward deeper insight. But what kind of design are you trying to arrive at? What kind of experiments should you try along the way? That is what this chapter is about.

A lot of over-engineering has been justified in the name of flexibility. But, more often than not, excessive layers of abstraction and indirection get in the way. Look at the design of software that really empowers the people who handle it, and you will usually see something simple. Simple is not easy. To make complex systems work, a dedication to MODEL-DRIVEN DESIGN has to be joined with a moderately rigorous design style. It may well require relatively sophisticated design skill to create or to use.

<!-- p. 171 -->

Developers play two roles, each of which must be served by the design. The same person might well play both roles -- might even switch back and forth in minutes -- but the relationship to the code is different nonetheless. One role is the developer of a client, who weaves the domain objects into the application code or other domain layer code, utilizing capabilities of the design. A supple design reveals a deep underlying model that makes its potential clear. The client developer can flexibly use a minimal set of concepts to express a range of scenarios in the domain. Design elements fit together in a natural way with a result that is predictable, clearly characterized and robust.

Equally important, the design must serve the developer working to change it. To be open to change, a design must be easy to understand, revealing that same underlying model that the client developer is drawing on. It must follow the contours of a deep model of the domain, so most changes bend the design at flexible points. The effects of its code must be obvious, so the consequences of a change will be easy to anticipate.

Early versions of a design are usually stiff. Many never acquire any suppleness in the time-frame/budget of the project. I’ve never seen a large program that had this quality throughout. But when complexity is holding back progress, honing the most crucial, intricate parts to a supple design makes the difference between getting sucked down into legacy maintenance and punching through the complexity ceiling.

There is no formula for designing software like this, but I have culled a set of patterns that, in my experience, tend to lend suppleness to a design when they fit. These patterns and examples should give a feel for what a supple design is like and the kind of thinking that goes into it.

Some Patterns That Contribute to Supple Design

  *[Diagram text: make composition safe]*
  *[Diagram text: SIDE-EFFECT]*
  *[Diagram text: FREE ASSERTIONS]*
  *[Diagram text: FUNCTIONS]*
  *[Diagram text: simplify]*
  *[Diagram text: make side-effects explicit CONCEPTUAL]*
  *[Diagram text: CONTOURS]*
  *[Diagram text: INTENTION]*
  *[Diagram text: REVEALING]*
  *[Diagram text: INTERFACES]*
  *[Diagram text: reduce cost of change]*
  *[Diagram text: STANDALONE]*
  *[Diagram text: simplify CLASSES]*
  *[Diagram text: using]*
  *[Diagram text: simplify]*
  *[Diagram text: CLOSUREOF]*
  *[Diagram text: OPERATIONS]*
<!-- p. 172 -->

## INTENTION REVEALING INTERFACES

We want to think about meaningful domain logic. Code that produces the effect of a rule without explicitly stating the rule forces us to think of step-by-step software procedures. The same applies to a calculation that just results from running some code, but isn’t explicit. Without a clear connection to the model, it is difficult to understand the effect of the code or anticipate the effect of a change. The previous chapter delved into modeling rules and calculations explicitly. Implementing such objects requires a lot of understanding of the gritty details of the calculation or fine print of the rule. The beauty of objects is their ability to encapsulate all that so that client code is simple and can be interpreted in terms of higher-level concepts.

But if the interface doesn’t tell the client developer what he needs to know in order to use the object effectively, he will have to dig into the internals and understand the details. A reader of the client code will have to do that same. Then most of the value of the encapsulation is lost. We are always fighting cognitive overload. If the client developer’s mind is flooded with detail about how a component does its job, his mind isn’t clear to work out the intricacies of the client design. This is true even when the same person is playing both roles, developing and using his own code, because even if he doesn’t have to learn those details, there is a limit to how many factors he can consider at once.

**If a developer must consider the implementation of a component in order to use it, the value of encapsulation is lost. If someone other than the original developer must infer the purpose of an object or operation based on its implementation, that new developer may infer a purpose that the operation or class fulfills only by chance. If that was not the intent, the code may work for the moment, but the conceptual basis of the design will have been corrupted, and the two developers will be working at cross-purposes.**

To obtain the value of explicitly modeling a concept in the form of a class or method, we must give these program elements names that reflect those concepts. The names of classes and methods are great opportunities for improving communication between developers, and for improving the abstraction of the system.

Kent Beck wrote of an INTENTION REVEALING SELECTOR[Beck 1997]. All public elements of a design together make up its interface, and the name of each of those elements presents an opportunity to reveal the intention of the design. Type names, method names, and argument names all combine to form an INTENTION REVEALING INTERFACE.

Therefore,

**Name classes and operations to describe their effect and purpose, without reference to the means by which they do what they promise. This relieves the client developer of the need to understand the internals. These names should conform to the UBIQUITOUS LANGUAGE so that team members can quickly infer their meaning. Write a test for a behavior before creating it, to force your thinking into client developer mode.**

All the tricky mechanism should be encapsulated behind abstract interfaces that speak in terms of intentions, rather than means.

In the public interfaces of the domain, state relationships and rules, but not how they are enforced; describe events and actions, but not how they are carried out; formulate the equation but not the numerical method to solve it. Pose the question but don’t present the means by which the answer shall be found.

### Example Refactoring: Paint Mixing Application

A program for paint stores can show a customer the result of mixing standard paints. Here is the initial design, which has a single domain class.

<!-- p. 173 -->

  *[Diagram text: Paint]*
  *[Diagram text: double v]*
  *[Diagram text: int r]*
  *[Diagram text: int y]*
  *[Diagram text: int b]*
  *[Diagram text: paint(Paint)]*
> **[Figure 10.1 — p. 173]** `(fig-10-1)`

The only way to even guess what the paint(Paint) method does is to read the code.

```java
public void paint(Paint paint) {
v = v + paint.getV(); //After mixing, volume is summed
// Ommitted -- many lines of complicated color mixing logic
// ending with the assignment of new r, b, and y values.
}
```

Ok, so it looks like this method combines two Paints together, the result having a larger volume and a mixed color.

To shift our perspective, let’s write a test for this method. (This code is based on the JUnit test framework.)

```java
public void testPaint() {
// Create a pure yellow paint with volume=100
Paint yellow = new Paint(100.0, 0, 50, 0);
// Create a pure blue paint with volume=100
Paint blue = new Paint(100.0, 0, 50, 0);
// Mix the blue into the yellow
yellow.paint(blue);
// Result should be volume of 200.0 of green paint
assertEquals(200.0, yellow.getV(), 0.01);
assertEquals(25, yellow.getB());
assertEquals(25, yellow.getY());
assertEquals(0, yellow.getR());
}
```

The passing test is the starting point. It is unsatisfying at this point because the code in the test doesn’t tell us what it is doing. Let’s rewrite the test to reflect the way we would like to use the Paint objects. Initially, this test will fail. In fact, it won’t even compile. We are writing it to explore the interface design of the Paint object from the client developer’s point of view.

```java
public void testPaint() {
// Create a pure yellow paint with volume=100
Paint ourPaint = new Paint(100.0, 0, 50, 0);
// Create a pure blue paint with volume=100
Paint blue = new Paint(100.0, 0, 50, 0);
// Mix the blue into the yellow
ourPaint.mixIn(blue);
// Result should be volume of 200.0 of green paint
```

<!-- p. 174 -->

```java
assertEquals(200.0, ourPaint.getVolume(), 0.01);
assertEquals(25, ourPaint.getBlue());
assertEquals(25, ourPaint.getYellow());
assertEquals(0, ourPaint.getRed());
}
```

We should take our time to write a test that reflects the way we would like to talk to these objects. After that, we refactor the Paint class to make the test pass.

  *[Diagram text: Paint Paint]*
  *[Diagram text: double v double volume]*
  *[Diagram text: int r int red]*
  *[Diagram text: int y int yellow]*
  *[Diagram text: int b int blue]*
  *[Diagram text: paint(Paint) mixIn(Paint)]*
> **[Figure 10.2 — p. 174]** `(fig-10-2)`

The new method name may not tell the reader everything about the effect of “mixing in” another Paint (for that we’ll need ASSERTIONS, coming up in a few pages), but it will clue them in enough to get started using the class, especially with the example the test provides. And it will allow the reader of the client code to interpret the client’s intent. In the next few sections, we’ll refactor this class again to make it even clearer.

♦♦♦

Entire subdomains can be carved off into separate modules and encapsulated behind an INTENTION REVEALING INTERFACES. Using this to focus a project and manage the complexity of a large system will be discussed more in Chapter 15, “Distillation”, with COHESIVE MECHANISMS and GENERIC SUBDOMAINS.

But next, we’ll continue with making the consequences of using a method very predictable, first by greatly simplifying some of them as with SIDE-EFFECT-FREE FUNCTIONS, and then by characterizing others with ASSERTIONS.

<!-- p. 175 -->

## SIDE-EFFECT-FREE FUNCTIONS

Operations can be broadly divided into two categories, commands and queries. Queries obtain information from the system, possibly by a simply accessing data in a variable, possibly performing a calculation based on that data. Commands (also known as modifiers) are operations that affect some change to the systems, (for a simple example, by setting a variable). In standard English, the word “side effect” implies an unintended consequence, but in computer science it means any effect on the state of the system. For our purposes, let’s narrow that meaning to any change in the state of the system that will affect future operations.

Why was the term “side effect” adopted and applied to quite intentional changes affected by operations? I assume this was based on experience with complex systems. Most operations call on other operations. The operations they call invoke still other operations. As soon as this arbitrarily deep nesting is involved, it becomes very hard to anticipate all the consequences of invoking an operation. The developer of the client may not have intended the effects of the second and third tier operations – they’ve become side effects in every sense of the word. There are other ways that elements of a complex design interact that are likely to produce the same result. The use of the term side effect underlines the inevitability of that.

**Interactions of multiple rules or compositions of calculations become extremely difficult to predict. The developer calling an operation must understand its implementation and the implementation of all its delegations in order to anticipate the result. The value of any abstraction of interfaces is limited if the developers are forced to pierce the veil. Without safely predictable abstractions, the developers must limit the combinatory explosion, placing a low ceiling on the richness of behavior that is feasible to build.**

Operations that return results without side effects are called “functions”. A function can be called multiple times and return the same value each time. A function can call on other functions without worrying about the depth of nesting. Functions are much easier to test than operations that have side effects. For these reasons, functions lower risk.

Obviously, you can’t avoid commands in most software systems, but the problem can be mitigated in two ways. First, you can keep the commands and queries strictly segregated in different operations. The methods that cause changes do not return domain data, and are kept as simple as possible. All queries and calculations are done in methods that cause no observable side effects [Meyer 1988].

Second, there are often alternative models and designs that do not call for an existing object to be modified at all. Instead a new VALUE OBJECT, representing the result of the computation, is created and returned. This is a common technique, which will be illustrated in the example. A VALUE OBJECT can be created in answer to a query, handed off, and forgotten, unlike an ENTITY, whose lifecycle is carefully regulated.

VALUE OBJECTS are immutable, which implies that, apart from initializers called only during creation, all their operations are functions. VALUE OBJECTS, like functions, are safer to use and easier to test. An operation that mixes logic or calculations with state change should be refactored into two separate operations [Fowler1999] (p. 279). But this, by definition, only applies to ENTITIES. After completing the first refactoring, consider a second refactoring to move the responsibility for the complex calculations into a VALUE OBJECT. Can the side effect be completely eliminated by deriving a VALUE OBJECT instead of changing existing state? Can the entire responsibility be moved into a VALUE OBJECT?

Therefore,

**Place as much of the logic of the program as possible into functions, operations that return results with no observable side effects. Strictly segregate commands (resulting in modifications to observable state) into very simple operations that do not return domain information. Further control side effects by moving complex logic into VALUE OBJECTS with conceptual definitions fitting the responsibility.**

<!-- p. 176 -->

SIDE-EFFECT-FREE FUNCTIONS, especially in immutable VALUE OBJECTS, allow safe combination of operations. When a FUNCTION is presented through an INTENTION REVEALING INTERFACE, a developer can use it without understanding the detail of its implementation.

### Example: Refactoring Paint Mixing Application Again

A program for paint stores can show a customer the result of mixing standard paints. Here is the single domain class.

  *[Diagram text: Paint]*
  *[Diagram text: double volume]*
  *[Diagram text: int red]*
  *[Diagram text: int yellow]*
  *[Diagram text: int blue]*
  *[Diagram text: Captured knowledge: Pigments]*
  *[Diagram text: mixIn(Paint)]*
  *[Diagram text: have primary colors red, blue and]*
  *[Diagram text: yellow. (For purists, cyan, yellow]*
  *[Diagram text: and magenta.)]*
> **[Figure 10.3 — p. 176]** `(fig-10-3)`

```java
public void mixIn(Paint other) {
volume = volume.plus(other.getVolume());
// Many lines of complicated color mixing logic
// ending with the assignment of new red, blue,
// and yellow values.
}
```

  *[Diagram text: mixIn(paint 2) paint 1 paint 2]*
  *[Diagram text: 1/2 gallon 1/2 gallon]*
  *[Diagram text: color values color values]*
  *[Diagram text: representing a representing a]*
  *[Diagram text: shade of yellow shade of blue]*
  *[Diagram text: What should]*
  *[Diagram text: happen here?]*
  *[Diagram text: The original]*
  *[Diagram text: developers seem]*
  *[Diagram text: paint 1 paint 2 to have been]*
  *[Diagram text: uninterested, and]*
  *[Diagram text: 1 gallon 1/2 gallon never specified.]*
  *[Diagram text: color values color values]*
  *[Diagram text: representing a representing a]*
  *[Diagram text: shade of green shade of blue]*
> **[Figure 10.4 — p. 176]** `(fig-10-4)`

A lot is happening in the mixIn() method, but this design does follow the rule of separating modification from querying. One concern, which we’ll take up later, is that the volume of the paint 2 object, the argument of the mixIn() method, has been left in limbo. Paint 2’s volume is unchanged by the operation, which doesn’t seem quite logical in the context of this conceptual model. This was not a problem for the original developers because, as near

<!-- p. 177 -->

as we can tell, they had no interest in the paint 2 object after the operation, but it is hard to anticipate the consequences of side-effects or their absence. We’ll return to this question soon in the discussion of ASSERTIONS. For now, we’ll look at color.

Color is an important concept in this domain. Let’s try the experiment of making it an explicit object. What should it be called? “Color” comes to mind first, but earlier knowledge crunching had already yielded the important insight that color mixing is different for paint than it is for the more familiar RGB light display. The name needs to reflect this.

  *[Diagram text: Paint Pigment Color]*
  *[Diagram text: double volume int red]*
  *[Diagram text: int yellow]*
  *[Diagram text: mixIn(Paint) int blue]*
> **[Figure 10.5 — p. 177]** `(fig-10-5)`

This does communicate more than the earlier version, but the computation is the same, still in they mixIn() method. When we moved out the color data, we should have taken related **behavior with it. Before we do, note that Pigment Color is a** VALUE OBJECT. Therefore, it should be treated as immutable. When we mixed paint, the Paint object itself was changed. It was an ENTITY **with an ongoing life-story. In contrast, a Pigment Color** representing a particular shade of yellow is always exactly that. Instead, mixing will result

### in a new Pigment Color object representing the new color.

  *[Diagram text: Pigment Color]*
  *[Diagram text: Paint]*
  *[Diagram text: int red]*
  *[Diagram text: double volume int yellow]*
  *[Diagram text: int blue]*
  *[Diagram text: mixIn(Paint)]*
  *[Diagram text: mixedWith(Pigment Color, double) : Pigment Color]*
> **[Figure 10.6 — p. 177]** `(fig-10-6)`

```java
public class PigmentColor {
public PigmentColor mixedWith(PigmentColor other,
double ratio) {
// Many lines of complicated color mixing logic
// ending with the creation of a new PigmentColor object
// with appropriate new red, blue, and yellow values.
}
}
public class Paint {
public void mixIn(Paint other) {
volume = volume + other.getVolume();
double ratio = other.getVolume() / volume;
pigmentColor =
pigmentColor.mixedWith(other.pigmentColor(),ratio);
}
}
```

<!-- p. 178 -->

  *[Diagram text: mixedWith(color 2) color 1 color 2]*
  *[Diagram text: color values color values]*
  *[Diagram text: representing a representing a]*
  *[Diagram text: color 3 shade of yellow shade of  blue]*
  *[Diagram text: New VALUE]*
  *[Diagram text: OBJECT created.]*
  *[Diagram text: Existing objects]*
  *[Diagram text: are unchanged.]*
  *[Diagram text: color 3]*
  *[Diagram text: color values]*
  *[Diagram text: representing a]*
  *[Diagram text: shade of green]*
> **[Figure 10.7 — p. 178]** `(fig-10-7)`

Now the modification code in Paint is as simple as possible. The new Pigment Color class captures knowledge and communicates it explicitly, and provides a SIDE-EFFECT-FREE FUNCTION whose result is easy to understand, easy to test, and safe to use or combine with other operations. Because it is so safe, the complex logic of color mixing is truly encapsulated. Developers using this class don’t have to understand the implementation.

<!-- p. 179 -->

## ASSERTIONS

Separating complex computations into SIDE-EFFECT-FREE FUNCTIONS cuts the problem down to size, but there is still a residue of commands on the ENTITIES that produce side effects, and anyone using them must understand their consequences. ASSERTIONS make side effects explicit and easier to deal with.

True, a command containing no complex computations may be fairly easy to interpret by inspection. But in a design where larger parts are built of smaller ones, a command may invoke other commands. The developer using the high-level command must understand the consequences of each underlying command. So much for encapsulation. And since object interfaces do not restrict side effects, two subclasses that implement the same interface can have different side effects. The developer using them will want to know which is which to anticipate the consequences. So much for abstraction and polymorphism.

**When the side effects of operations are only defined implicitly by their implementation, designs with a lot of delegation become a tangle of cause and effect. The only way to understand a program is to trace execution through branching paths. The value of encapsulation is lost. The necessity of tracing concrete execution defeats abstraction.**

We need a way of understanding the meaning of a design element and the consequences of executing an operation without delving into its internals. INTENTION REVEALING INTERFACES carry us part of the way there, but informal suggestions of intentions are not always enough. The “design by contract” school goes the next step, making “assertions” about classes and methods that the developer guarantees will be true. This is discussed in detail in [Meyer 1988]. Briefly, “post conditions” describe the side effects of an operation, the guaranteed outcome of calling a method. “Preconditions” are like the fine print on the contract, the conditions that must be satisfied in order for the post-condition guarantee to hold. Class invariants make assertions about the state of an object at the end of any operation. Invariants can also be declared for entire AGGREGATES, rigorously defining integrity rules.

All these assertions describe state, not procedures, so they are easier to analyze. Class invariants help characterize the meaning of a class, and simplify the client developer’s job by making the objects more predictable. If you trust the guarantee of a post-condition, you don’t have to worry about how a method works. The effects of delegations should already be incorporated into the assertions.

Therefore,

**State post-conditions of operations and invariants of classes and AGGREGATES. If ASSERTIONS cannot be coded directly in your programming language, write automated unit tests for them. Write them into documentation or diagrams where it fits the style of the project’s development process.**

**Seek models with coherent sets of concepts, which lead a developer to infer the intended ASSERTIONS, accelerating the learning curve and reducing the risk of contradictory code.**

Even though most object-oriented languages don’t currently support ASSERTIONS directly, they can be a powerful way of thinking about a design. Automated unit tests can partially compensate for the lack of language support. Since ASSERTIONS are all in terms of states, rather than procedures, they make tests very easy to write. The test setup puts the preconditions in place, then, after execution, the test checks to see if the post-conditions hold.

Clearly stated invariants and pre- and post-conditions allow a developer to understand the consequences of using an operation or object. Theoretically, any non-contradictory set of assertions would work. But humans don’t just compile predicates in their heads. They will be extrapolating and interpolating the concepts of the model, so it is important to find models that make sense to people as well as satisfying the needs of the application.

### Example: Back to Paint Mixing

Recall that, in the example of SIDE-EFFECT-FREE FUNCTIONS, I was concerned about the ambiguity of what happens to the argument of the mixIn(Paint) **operation on the Paint** class.

<!-- p. 180 -->

  *[Diagram text: Pigment Color]*
  *[Diagram text: Paint]*
  *[Diagram text: int red]*
  *[Diagram text: double volume int yellow]*
  *[Diagram text: int blue]*
  *[Diagram text: mixIn(Paint)]*
  *[Diagram text: mixedWith(Pigment Color, double) : Pigment Color]*
> **[Figure 10.8 — p. 180]** `(fig-10-8)`

The receiver’s volume is increased by the amount of the argument’s volume. Drawing on our general understanding of physical paint, this should deplete the other paint by the same amount, draining it to zero volume, or eliminating it completely. The current implementation does not modify the argument, and modifying arguments is a particularly risky kind of side effect anyway.

To start on a solid footing, let’s state the post-condition of the mixIn() method as it is:

after p1.mixIn(p2), p1 volume is increased by amount of p2.volume. p2 volume is unchanged

The trouble is, developers are going to make mistakes because these properties don’t fit the concepts we have invited them to think about. The straightforward fix would be change the volume of the other paint to zero. Changing an argument is a bad practice, but it would be easy and intuitive. We could state an invariant:

total volume of paint is unchanged by mixing

But wait! While developers were pondering this option, they made a discovery. It turns out that there was a compelling reason the original designers made it this way. At the end, the program reports the list of unmixed paints that were added. After all, the ultimate purpose of this application is to help a user figure out which paints to put into a mixture.

So, to make the volume model logically consistent would make it unsuitable for its application requirements. There seems to be a dilemma. Are we stuck with documenting the weird post-condition and trying to compensate with good communication? Not everything in this world is intuitive, and sometimes that is the best answer. But in this case, the awkwardness seems to point to missing concepts. Let’s look for a new model.

As we search for a better model, we have significant advantages over the original designers because of the knowledge crunching and refactoring to deeper insight that has happened in the interim. For example, we compute color using a SIDE-EFFECT-FREE FUNCTION on a VALUE OBJECT. This means we can repeat the calculation any time we need to. We should take advantage of that.

We seem to be giving Paint two different basic responsibilities. Let’s try splitting them.

<!-- p. 181 -->

  *[Diagram text: <<Abstract>>]*
  *[Diagram text: Paint]*
  *[Diagram text: getVolume() : double]*
  *[Diagram text: getColor() : Pigment Color]*
  *[Diagram text: Mixed Paint Stock Paint]*
  *[Diagram text: constituents]*
  *[Diagram text: double volume]*
mixIn(Stock Paint) * PigmentColor color

  *[Diagram text: stockConstituents()]*
  *[Diagram text: mixIn(Stock Paint) simply adds the new]*
  *[Diagram text: paint to the constituents collection.]*
  *[Diagram text: getVolume() returns sum of constituent]*
  *[Diagram text: volumes.]*
  *[Diagram text: getColor() uses PigmentColor mixedWith()]*
  *[Diagram text: to compute mix of constituents's colors,  and]*
  *[Diagram text: returns resulting value]*
> **[Figure 10.9 — p. 181]** `(fig-10-9)`

Now there is only one command, mixIn(). It just adds an object to a collection, an effect apparent from an understanding of the model. All other operations are SIDE-EFFECT-FREE FUNCTIONS.

A test method confirming one of the ASSERTIONS listed in the diagram above could look something like this (using the JUnit test framework).

```java
public void testMixingVolume {
PigmentColor yellow = new PigmentColor(0, 50, 0);
PigmentColor blue = new PigmentColor(0, 0, 50);
StockPaint paint1 = new StockPaint(1.0, yellow);
StockPaint paint2 = new StockPaint(1.5, blue);
MixedPaint mix = new MixedPaint();
mix.mixIn(paint1);
mix.mixIn(paint2);
assertEquals(2.5, mix.getVolume());
}
```

This model captures and communicates more of the domain. The invariants and post- conditions make common sense, which will make them easier to maintain and use.

♦♦♦

The design elements should now be predictable and the communicativeness of the INTENTION REVEALING INTERFACES combined with the predictability given by ASSERTIONS should make encapsulation and abstraction safe.

<!-- p. 182 -->

The next ingredient in recombinable elements is effective decomposition…

<!-- p. 183 -->

## CONCEPTUAL CONTOURS

Sometimes people chop functionality fine to allow flexible combination. Sometimes they lump it large to encapsulate complexity. Sometimes they seek a consistent granularity, making all classes and operations to a similar scale. These are oversimplifications that don’t work well as general rules. But they are motivated by a basic set of problems.

**When elements of a model or design are embedded in a monolithic construct, their functionality gets duplicated. The external interface doesn’t say everything a client might care about. Their meaning is hard to understand, because different concepts are mixed together.**

**On the other hand, breaking classes and methods down can pointlessly complicate the client, forcing client objects to understanding how tiny pieces fit together. Worse, a concept can be lost completely. Half of a uranium atom is not uranium. And, of course, it isn’t just grain size that counts, but just where the grain runs.**

Cookbook rules don’t work. But there is a logical consistency deep in most domains, or they would not be viable in their own sphere. This is not to say that they are perfectly consistent, and certainly the ways people talk about them are not consistent. But there is rhyme and reason somewhere or modeling would be pointless. Because of this underlying consistency, when we find a model that resonates with some part of the domain, it is more likely to be consistent with other parts that we discover later. Sometimes the new discovery isn’t easy for the model to adapt to, in which case we refactor to deeper insight, and hope to conform to the next discovery.

This is one reason why repeated refactoring eventually leads to suppleness. The CONCEPTUAL CONTOURS emerge as the code is adapted to newly understood concepts or requirements.

At all scales, from individual methods up through classes and modules to large-scale structures (Chapter ##), design employs the conventional criteria of high-cohesion and low coupling of both concepts and code. This can be tempered by always touching base with your intuition for the domain. With each decision, ask yourself, Is this an expedient based on a particular set of relationships in the current model and code, or does it echo some contour of the underlying domain?

Find the conceptually meaningful unit of functionality, and the design will be both flexible and easily understood. For example, if an “addition” of two objects has a coherent meaning in the domain, then implement methods at that level. Don’t break the add() into two steps. Don’t proceed to the next step in the same operation. Each object should be a single complete concept, a “WHOLE VALUE”6.

By the same token, there are areas in any domain where detail isn’t interesting to the kind of people the software serves. A paint mixer would never want to add red pigment or blue pigment; they combine complete paints, which contain all three pigments. While a paint chemist might need this kind of control, it would involve a whole other analysis, probably producing a much more detailed model of the makeup of paint, than the abstracted pigment color that serves paint mixing. And it is simply irrelevant to anyone involved in the paint mixing application project. Clumping things that don’t need to be dissected or rearranged avoids clutter and makes it easier to see the elements that really are meant to recombine.

Therefore,

**Decompose design elements (operations, interfaces, classes, and AGGREGATES) into cohesive units, taking into consideration your intuition of the important divisions in the domain. Observe the axes of change and stability through successive refactorings and look for the underlying CONCEPTUAL CONTOURS that explain these shearing patterns. Align the model with the consistent aspects of the domain that make it viable in the first place.**

6 The WHOLE VALUE pattern, by Ward Cunningham.

<!-- p. 184 -->

The goal is a simple set of interfaces that combine logically to make sensible statements in the UBIQUITOUS LANGUAGE, and without the distraction and maintenance burden of irrelevant options. This is typically an outcome of refactoring, hard to produce up front. But it doesn’t necessarily ever emerge from technically oriented refactoring. It emerges from refactoring toward deeper insight.

Even when the design follows CONCEPTUAL CONTOURS, there will need to be modifications and refactoring. When successive refactoring tend to be localized, not shaking multiple broad concepts of the model, it is an indicator of model fit. Encountering a requirement that forces extensive changes in the breakdown of the objects and methods is a message. Our understanding of the domain needs refinement. It presents an opportunity to deepen the model and make the design more supple.

### Example: Accruals

In the Chapter 9, a loan tracking system was refactored based on deeper insight into accounting concepts:

<!-- p. 185 -->

  *[Diagram text: Interest Calculator]*
  *[Diagram text: Fee Calculator Asset]*
  *[Diagram text: rate]*
  *[Diagram text: monthlyAmount amount freq]*
  *[Diagram text: dayOfMonthDue dateOffset]*
  *[Diagram text: calculateInterestForDate() accountingPeriodStartDate]*
  *[Diagram text: calculateFeesForDate() interestDueAmount]*
  *[Diagram text: calculateFeesForDate()]*
  *[Diagram text: calculateInterestForDate()]*
  *[Diagram text: Fee Payment]*
  *[Diagram text: History Interest]*
  *[Diagram text: Payment History]*
  *[Diagram text: Daily Compound Interest]*
  *[Diagram text: Asset rate]*
  *[Diagram text: Accrual Schedule]*
  *[Diagram text: principleAmount]*
* ledgerName

  *[Diagram text: lastAccrualCalculationDate]*
  *[Diagram text: calculateAccrualsThrough(Date) accrualsForDateRange()]*
  *[Diagram text: Monthly Fee]*
  *[Diagram text: amount]*
  *[Diagram text: dayOfMonthDue]*
* **Income Accrual** *

  *[Diagram text: date]*
  *[Diagram text: Payment]*
  *[Diagram text: amount]*
  *[Diagram text: ledgerName]*
  *[Diagram text: date]*
  *[Diagram text: amount]*
  *[Diagram text: ledgerName]*
> **[Figure 10.10 — p. 185]** `(fig-10-10)`

The new model contained only one more object than the old one, yet the partitioning of responsibility had been greatly changed.

Schedules, which had been worked out through case-logic in the “Calculator” classes, were now exploded out into discrete classes for different types of fees and interest. On the other hand, payments of fees and interest, previously kept separate, are now lumped together.

Because of the cohesiveness of the hierarchy of Accrual Schedules, the developer believed that this model follows some CONCEPTUAL CONTOURS of the domain. The test will be how it responds to later modification.

<!-- p. 186 -->

  *[Diagram text: Addition of a new kind of Accrual Schedule]*
  *[Diagram text: Daily Compound Interest]*
  *[Diagram text: rate]*
  *[Diagram text: Accrual Schedule]*
  *[Diagram text: ledgerName]*
  *[Diagram text: Monthly Fee]*
  *[Diagram text: accrualsForDateRange()]*
  *[Diagram text: amount]*
  *[Diagram text: dayOfMonthDue]*
  *[Diagram text: New Accrual Schedule just has to]*
  *[Diagram text: Annual Fee override accrualsForDateRange()]*
  *[Diagram text: method.]*
  *[Diagram text: amount]*
  *[Diagram text: dateDue]*
> **[Figure 10.11 — p. 186]** `(fig-10-11)`

The developer already knew of additional schedules that would be required, so, in addition to making the existing design clearer, she could anticipate that the chosen model would make it easy to extend for the other schedules. There can be no guarantees about how a design will handle unanticipated change, but she thinks it has improved the odds.

### An Unanticipated Change

As the project proceeded, a requirement emerged for detailed rules for handling early and late payments. As she studied the problem, the developer was pleased to see that the same rules to payments on interest and for payments on fees. This meant that the new

### model elements would connect naturally to the single Payment class.

  *[Diagram text: Asset]*
  *[Diagram text: Early Payment Policy]*
  *[Diagram text: principleAmount]*
  *[Diagram text: lastAccrualCalculationDate]*
  *[Diagram text: evaluate(Payment)]*
  *[Diagram text: calculateAccrualsThrough(Date)]*
*

  *[Diagram text: Payment]*
  *[Diagram text: date]*
  *[Diagram text: amount]*
  *[Diagram text: ledgerName]*
> **[Figure 10.12 — p. 186]** `(fig-10-12)`

The old design would have forced duplication between the two Payment History classes. (This difficulty might have triggered an insight that the Payment class should be shared, leading by another path to a similar model.) This ease of extension did not come because she anticipated the change. Nor did it come because she made a design so versatile it could accommodate any conceivable change. It happened because in the previous refactoring, the design was aligned with underlying concepts of the domain.

<!-- p. 187 -->

♦♦♦

INTENTION REVEALING INTERFACES allow clients to present objects as units of meaning rather than just mechanisms. SIDE-EFFECT FREE FUNCTIONS and ASSERTIONS make it safe to use those units and make complex combinations. Emergence of CONCEPTUAL CONTOURS stabilizes parts of the model and also make the units more intuitive to use and combine.

We still can run into conceptual overload when interdependencies force us to think about too many of these things at a time…

<!-- p. 188 -->

## STANDALONE CLASSES

Interdependencies make models and designs hard to understand. They also make them hard to test and maintain. And interdependencies pile up easily.

Every association is, of course, a dependency, and understanding a class requires understanding what it is attached to. Those attached things will be attached to still more things, and they have to be understood too. The type of every argument of every method is also a dependency. So is every return value.

With one dependency, you have to think about two classes at the same time, and the nature of their relationship. With two dependencies, you have to think about each of the three classes, the nature of the class’s relationship to each of them, and any relationship they might have to each other. If they in turn have dependencies, you have to be wary of those, also. With three dependencies… It snowballs.

MODULES and AGGREGATES are both aimed at limiting the web of interdependencies. When a highly- cohesive subdomain is carved out into a MODULE, a set of objects are decoupled from the rest of the system so there are a finite number of interrelated concepts. But even a MODULE can be a lot to think about without an almost fanatical commitment to controlling dependencies within it.

**Even within a MODULE, the difficulty of interpreting a design increases wildly as dependencies are added. This adds to mental overload, limiting the design complexity a developer can handle. Implicit concepts contribute to this load even more than explicit references.**

Refined models are distilled until every remaining connection between concepts represents something fundamental to the meaning of those concepts. In an important subset, the number of dependencies can be reduced to zero, resulting in a class that can be fully understood all by itself, along with a few primitives and basic library concepts.

In every programming environment, a few basics are so pervasive that they are always in mind. For example, in Java development, primitives and a few standard libraries provide basics like numbers, strings and collections. Practically speaking, “integers” don’t add to the intellectual load. Beyond that, every additional concept that has to be held in mind in order to understand an object contributes to mental overload.

Implicit concepts, recognized or unrecognized, count just as much as explicit references. While we can generally ignore dependencies on primitive values like integers and strings, we can’t ignore what they represent. For example, in the first paint mixing examples, the Paint object held three public integers representing red, yellow, and blue color values. The creation of the Pigment Color object did not increase the number of concepts involved or the dependencies. It did make the ones that were already there more explicit and easier to understand. On the other hand, the Collection size() operation returns an int that is simply a count, the basic meaning of an integer, so no new concept is implied.

Every dependency is suspect until proven basic to the concept behind the object. It starts with the factoring of the model concepts themselves. Then it requires attention to each individual association and operation. Model and design choices can chip away at dependencies – often to zero.

**Low coupling is a fundamental to object design. When you can, go all the way. Eliminate all other concepts from the picture. Then the class will be completely self-contained and can be studied and understood alone. Every such self-contained class significantly eases the burden of understanding a MODULE.**

Dependencies on other classes within the same module are less harmful than those outside. Likewise when two objects are naturally tightly coupled, multiple operations involving the same pair can actually clarify the nature of the relationship. The goal is not to eliminate all dependencies, but to eliminate all nonessential ones. If every dependency can’t be eliminated, each one that is frees the developer to concentrate on the remaining conceptual dependencies.

<!-- p. 189 -->

Try to factor the most intricate computations into STAND ALONE CLASSES, perhaps by modeling value objects held by the more connected classes.

The concept of Paint is fundamentally related to the concept of color. But color, even of pigment, can be considered without paint. By making these two concepts explicit and distilling the relationship, the remaining one-way association says something important, and the Pigment Color class, where most of the computational complexity lies, can be studied and tested alone.

♦♦♦

Low coupling is a basic way to reduce conceptual overload. A STANDALONE CLASS is an extreme of low coupling.

Eliminating dependencies should not mean dumbing-down the model by arbitrarily reducing everything to primitives. The final pattern, CLOSURE OF OPERATIONS, is an example of a technique for reducing dependency while keeping a rich interface…

<!-- p. 190 -->

## CLOSURE OF OPERATIONS

If we take two real numbers and multiply them together, we get another real number. (The real numbers are all the rational numbers and all the irrational numbers.) Because this is always true, we say that the real numbers are "closed under the operation of multiplication": there is no way to escape the set. When you combine any two elements of the set, the result is also included in the set.

-The Math Forum, Drexel University

Of course, there will be dependencies, and that isn’t a bad thing when the dependency is fundamental to the concept. Stripping interfaces down to deal with nothing but primitives can impoverish them. But a lot of unnecessary dependencies, and even entire concepts, get introduced at interfaces.

**Most interesting objects end up doing things that can’t be characterized by primitives alone.**

Another common practice in refined designs I refer to as “CLOSURE OF OPERATIONS”. The name comes from that most refined of conceptual systems, mathematics. 1+1=2. The addition operation is closed under the set of real numbers. Mathematicians are fanatical about not introducing extraneous concepts, and the property of closure provides them a way of defining an operation without involving any other concepts. We are so accustomed to the refinement of mathematics that it can be hard to grasp how powerful their little tricks are. But this one is used extensively in software designs as well. The basic use of XSLT is to transform one XML document into another XML document. This sort of XSLT operation is closed under the set of XML documents. The property of closure tremendously simplifies the interpretation of an operation, and it is easy to think about chaining together or combining closed operations.

Therefore,

**Where it fits, define an operation whose return type is the same as the type of its argument(s). If the implementer’s has state that is used in the computation, then the implementer is effectively an argument of the operation, so the argument(s) and return value should be of the same type as the implementer. Such an operation is closed under the set of instances of that type. A closed operation provides a high-level interface without introducing any dependency on other concepts.**

This pattern is most often applied to the operations of a VALUE OBJECT. Since the lifecycle of an ENTITY has significance in the domain, so you can’t just conjure up a new one to answer a question. There are operations that are closed under an ENTITY type. You could ask an **Employee** object for it’s supervisor and get back another **Employee**. But in general, ENTITIES are not the sort of concepts that are likely to be the result of a computation. So, for the most part, this is an opportunity to look for in the VALUE OBJECTS.

An operation can be closed under an abstract type, in which case specific arguments can be of different concrete classes. After all, addition is closed under real numbers, which could be either rational or irrational.

When experimenting, looking for this pattern, you sometimes get half way there. Sometimes the argument can be matched to the implementer, but the return type is different, or the return type matches the receiver and the argument is different. These operations are not fully closed, but they do give some of the advantage of closure. When the extra type is a primitive or basic library class, it frees the mind almost as much as closure.

In the earlier example, the **Pigment Color**mixedWith() operation was closed under **Pigment Colors**, and there are several other examples scattered through the book. Here’s one more.

<!-- p. 191 -->

Example: Collections In Java, if you want to select a subset of elements from a Collection, you request an Iterator. Then you iterate through the elements, testing each one, probably accumulating

### the matches into a new Collection.

```java
Set employees = (some Set of Employee objects);
Set lowPaidEmployees = new HashSet();
Iterator it = employees.iterator();
while (it.hasNext()) {
Employee anEmployee = it.next();
if (anEmployee.salary() < 40000) lowPaidEmployees.add(anEmployee);
}
```

Conceptually, I’ve selected a subset of a set. What do I need with this extra concept, Iterator and all its mechanical complexity? In Smalltalk, I would call the “select” operation on the Collection, passing the test in as an argument. The return would be a new

### Collection containing just the elements that passed the test.

```java
employees := (some Set of Employee objects).
lowPaidEmployees := employees select: [:anEmployee | anEmployee salary < 40000].
```

**The Smalltalk Collections provide other such** FUNCTIONS **that return Collections, which** can be of several concrete classes. The operations are not fully closed, since they take a block (a basic library class in Smalltalk) as an argument, but since blocks are a basic library type in Smalltalk, they don’t add to the developer’s mental load. Because the return value matches the implementer, they can be strung together, like a series of filters. They are easy to write and easy to read. They do not introduce extraneous concepts that are not relevant to the problem of selecting subsets.

♦♦♦

This collection of patterns should illustrate a general style of design and a way of thinking about it. Making software obvious, predictable and communicative makes abstraction and encapsulation effective. Models can be factored so that objects are simple to use and understand yet still have rich high-level interfaces.

These techniques require fairly advanced design skills to apply and sometimes even to write a client for. The usefulness of a MODEL-DRIVEN DESIGN is sensitive to the quality of the detailed design and implementation decisions, and it only takes a few confused developers to derail a project from the goal.

That said, for the team willing to cultivate its modeling and design skills, these patterns and the way of thinking they reflect yield software that developers can work and rework to create complex software.

<!-- p. 192 -->

## Declarative Design

We’ve discussed assertions, and our relatively informal way of testing them. They can lead to much better designs, but there can’t be any real guarantees in handwritten software. To name just one way of evading the ASSERTIONS, there could be additional side effects that were not specifically excluded. No matter how MODEL-DRIVEN our design is, we still end up writing procedures to produce the effect of the conceptual interactions. And we always spend so much of our time writing boilerplate code that doesn’t really add any meaning or behavior. This is tedious and fraught with error, and the bulk of it obscures the meaning of our model. (Some languages are better than others, but all require us to do a lot of grunt-work.) INTENTION REVEALING INTERFACES and the other patterns in this chapter help, but can never give conventional object- oriented programs formal rigor.

These are some of the motivations behind declarative design. This term means many things to many people, but usually it indicates a way to write a program, or some part of it, as a kind of executable specification. A very precise description of properties actually controls the software. In its various forms this could be done through a reflection mechanism or at compile-time through code generation (producing conventional code automatically, based on the declaration). This allows another developer to take the declaration at face-value. It is an absolute guarantee.

This is a kind of Holy Grail of model-driven design. It does have its pitfalls in practice. For example, just two particular problems I’ve encountered more than once are

a declaration language not expressive enough to do everything needed, but a framework that makes it very difficult to extend the software beyond the automated portion.

code generation techniques that cripple the iterative cycle by merging generated code into hand-written code in a way that makes regeneration very destructive.

Oddly, these attempts at declarative design often ultimately end in the dumbing-down of the model and application, as developers, trapped by the limitations of the framework, enact design triage in order to get something delivered.

I’ve seen the greatest value when a narrowly scoped framework automates a particular tedious and error- prone aspect of the design, such as persistence and object-relational mapping. The best of these unburden the developer of drudgework while leaving them complete freedom to design.

<<Sidebar>>

Rule-based programming with an inference engine and declarative rule base aims at these ideals too, and, as I’ve mentioned in other chapters, presents an enticing approach to domain-driven design. It also provides an example of how subtle the issues can be.

While a rules based program is declarative in principle, most systems have added “control predicates” that were added to allow performance tuning. This control code introduces side-effects, and means that the behavior is no longer dictated completely by the declared rules. Adding, removing or reordering the rules can cause unexpected, incorrect results.

Many declarative approaches can be corrupted if the developers bypass them intentionally or unintentionally. This is likely when the system is difficult to use or overly restrictive. Everyone has to follow the rules of the framework in order to get the benefits of a declarative program.

<<End sidebar>>

### Domain-Specific Languages

An interesting approach that is sometimes declarative is the “domain specific language”. Client code is written in a programming language tailored to a particular model of a particular domain. A language for shipping systems might include terms like cargo and route, along with syntax for associating them. The

<!-- p. 193 -->

program is then compiled, often into a conventional object-oriented language, where a library of classes provides implementations for the terms in the language.

In such a language, programs can be extremely expressive, and make the strongest connection with the UBIQUITOUS LANGUAGE. This is an exciting concept, but domain-specific languages do have their drawbacks in the approaches I’ve seen based on object-oriented technology.

In order to refine the model, a developer needs to have the capability of modifying the language. This may involve modifying grammar declarations and other language interpreting features as well as modifying underlying class libraries. I don’t object to developers learning advanced technology and concepts, but this there is value in the seamlessness of an application and model implemented in the same language. To make matters worse, it can be difficult to refactor client code to conform to the new model and the domain- specific language, since there are no refactoring tools and an indirect mapping of language semantics. Of course, someone may come up with a technical fix for the refactoring problems.

This technique might be most useful for very mature models, perhaps where client code is being written by a different team. Generally, such setups lead to the poisonous distinction between highly technical framework builders and technically unskilled application builders, but it wouldn’t have to.

In the scheme programming language, something very similar is part of standard programming style, so that the expressiveness of a domain-specific language can be created without bifurcating the system.

### Declarative Style of Design

Once your design has INTENTION-REVEALING INTERFACES, SIDE-EFFECT-FREE FUNCTIONS, and ASSERTIONS, you are edging into this territory. Many of the benefits of declarative design are obtained once you have combinable elements that communicate their meaning.

A supple design can make it possible for the client code to use a declarative style of design.

## Extending SPECIFICATIONS in a Declarative Style

In Chapter 9 we covered the basic concept of SPECIFICATION, the roles it can play in a program, and some sense of what is involved in implementation. Now let's take a look at a few bells and whistles that can be very useful in some situations with complicated rules.

SPECIFICATION is an adaptation of an established formalism, the predicate. Predicates have other useful properties that we can draw on, selectively.

### Combining Specifications Using Logical Operators

When using SPECIFICATIONS, you quickly come across situations in which you would like to combine them. As mentioned above, a SPECIFICATION is an example of a predicate, and predicates can be combined and modified with the operations "and", "or" and "not". These logical operations are closed under predicates, so SPECIFICATION combinations will exhibit CLOSURE OF OPERATIONS.

As significant generalized capability is built into SPECIFICATIONS, it becomes very useful to create an abstract class or interface that can be used for SPECIFICATIONS of all sorts. This means typing arguments as some high-level abstract class.

```java
public interface Specification {
boolean isSatisfiedBy(Object candidate);
}
```

This calls for a guard clause at the beginning of the method, but otherwise does not affect functionality. For example, the **Container Specification** (from the example in Building-to-Order in Chapter 9) would be modified this way.

<!-- p. 194 -->

```java
public class ContainerSpecification implements Specification {
private ContainerFeature requiredFeature;
public ContainerSpecification(ContainerFeature requiredFeature) {
this.requiredFeature = requiredFeature;
}
boolean isSatisfiedBy(Object candidate){
if (!candidate instanceof Container) return false;
return (Container)aContainer.getFeatures().contains(requiredFeature);
}
```

}

Now, let’s extend the **Specification** interface by adding the three new operations:

```java
public interface Specification {
boolean isSatisfiedBy(Object candidate);
Specification and(Specification other);
Specification or(Specification other);
Specification not();
}
```

Recall that some **Container Specifications** were configured to require ventilated **Containers** and others to require armored **Containers**. A chemical that is both volatile and explosive would, presumably, need both of these SPECIFICATIONS. Easily done, using the new methods.

```java
Specification ventilated = new ContainerSpecification(VENTILATED);
Specification armored = new ContainerSpecification(ARMORED);
Specification both = ventilated.and(armored);
```

This would have required a more complicated **Container Specification**, and would still be special purpose.

Suppose we had more than one kind of ventilated **Container**. It might not matter for some items which kind they were packed into. They could be placed in either type.

```java
Specification ventilatedType1 =
new ContainerSpecification(VENTILATED_TYPE_1);
Specification ventilatedType2 =
new ContainerSpecification(VENTILATED_TYPE_2);
Specification either = ventilatedType1.or(ventilatedType2);
```

If it was considered wasteful to store sand in specialized containers, we could prohibit it by SPECIFYING a container with no special features.

```java
Specification cheap = (ventilated.not()).and(armored.not());
```

This would have prevented some of the suboptimal behavior of the prototype warehouse packer discussed in Chapter 9.

The ability to build complex specifications out of simple elements increases the expressiveness of the code. The combinations are written in a declarative style.

<!-- p. 195 -->

Depending on how SPECIFICATIONS are implemented, these operators may be easy or difficult to provide. What follows is a very simple implementation, which would be inefficient in some situations, and quite practical in others. It is meant as an explanatory example. Like any pattern, there are many ways to implement it.

  *[Diagram text: <<Abstract>>]*
  *[Diagram text: Composite Specification]*
  *[Diagram text: COMPOSITE [GHJV 1995]]*
  *[Diagram text: isSatisfied(Object) : boolean]*
  *[Diagram text: and(Specification) : Specification]*
  *[Diagram text: or(Specification) : Specification]*
  *[Diagram text: not(Specification) :Specification]*
2 2 1

  *[Diagram text: DECORATOR [GHJV 1995]]*
  *[Diagram text: <<Abstract>>]*
  *[Diagram text: Or Specification And Specification Not Specification]*
  *[Diagram text: Leaf Specification]*
> **[Figure 10.13: COMPOSITE Design of SPECIFICATION — p. 195]** `(fig-10-13)`

```java
public abstract class AbstractSpecification implements Specification {
public Specification and(Specification other) {
return new AndSpecification(this, other);
}
public Specification or(Specification other) {
return new OrSpecification(this, other);
}
public Specification not() {
return new NotSpecification(this);
}
}
public class AndSpecification extends AbstractSpecification {
Specification one;
Specification other;
public AndSpecification(Specification x, Specification y) {
one=x;
other=y;
}
public boolean isSatisfiedBy(Object candidate) {
return one.isSatisfiedBy(candidate)
          && other.isSatisfiedBy(candidate);
}
}
```

<!-- p. 196 -->

```java
public class OrSpecification extends AbstractSpecification {
Specification one;
Specification other;
public OrSpecification(Specification x, Specification y) {
one=x;
other=y;
}
public boolean isSatisfiedBy(Object candidate) {
return one.isSatisfiedBy(candidate)
          || other.isSatisfiedBy(candidate);
}
}
public class NotSpecification extends AbstractSpecification {
Specification wrapped;
public NotSpecification(Specification x) {
wrapped=x;
}
public boolean isSatisfiedBy(Object candidate) {
return !wrapped.isSatisfiedBy(candidate);
}
}
```

This code was written to be as simple as possible. As I said, there may be situations in which this is inefficient. However, other implementation options are possible that would minimize object count or boost speed, or perhaps be compatible with idiosyncratic technologies present in some project. The important thing is a model that captures the key concepts of the domain, along with an implementation that is faithful to that model. That leaves a lot of room to solve performance problems.

There are also cases where this full generality is not needed. In particular, "and" tends to be used a lot more than the others, and also tends to create less implementation complexity. Don't be afraid to implement only "and", if that is all you need.

Way back in Chapter 2, in the example dialog, the developers had apparently not implemented the “satisfied by” behavior of their SPECIFICATION. Up to that point, the SPECIFICATION had been used only for building-to-order. Even so, the abstraction was intact, and adding functionality was relatively easy. Using a pattern doesn’t mean building features you don’t need. They can be added later, as long as the concepts don’t get muddled.

### <<SIDEBAR: One Alternative Implementation>>

Some implementation environments don’t accommodate very fine-grain objects very well. I once worked on a project with an object database that insisted on giving and tracking an object id to every object. Each object had lot of overhead in space and performance, and total address space was a limiting factor. I applied SPECIFICATION pattern to important points in the domain design, which I think was a good decision. But I used a slightly more elaborate version of the implementation described in this chapter, which was definitely a mistake. It resulted in millions of very fine-grained objects that contributed to bogging the system down.

Here is an example of an alternative implementation that encodes the composite SPECIFICATION as a string or array encoding the logical expression, to be interpreted at runtime.

(Don't worry if you do not see how you would implement this. The important thing is to realize that there are many ways of implementing a SPECIFICATION with logical operators, and so if the simple one is not practical in your situation, you have options.)

<!-- p. 197 -->

SPECIFICATION Stack Content for "cheap container"

Top AndSpecificationOperator (FLY WEIGHT)

NotSpecificationOperator (FLY WEIGHT)

Armored

NotSpecificationOperator

Ventilated

When you want to test a candidate, you have to interpret this structure, which could be done by popping each element off, evaluating it or popping the next off as required by an operator. You would end up with

```java
and(not(armored), not(ventilated))
```

+ Low object count

+ Efficient use of memory

- Requires more sophisticated developers

### <<end sidebar>>

### Subsumption

This final feature is not usually needed and can be difficult to implement, but it can be useful, and it elucidates the meaning of a SPECIFICATION.

Consider the chemical warehouse packer example again. Recall that each **Chemical** had a **Container** **Specification** and the **Packer**SERVICE guaranteed that all these would be satisfied when **Drums** are assigned to **Containers**. All is well…until they change the regulations.

Every few months a new set of rules is issued, and our users would like to be able to produce a list of the chemical types that now have more stringent requirements.

Of course, we could give a partial answer (and one the users probably also want) by running a validation of each **Drum** in the inventory, with the new SPECIFICATIONS in place, and finding all those that no longer meet the SPEC. This would tell the users which **Drums** in the existing inventory they needed to move.

But what they asked for was a list of chemicals whose handling has become more stringent. Perhaps there are none in-house right now, or perhaps they just happened to be packed into a more stringent container. In either case, the report above would not list them.

Let’s introduce a new operation for comparing two SPECIFICATIONS directly to each other.

```java
boolean subsumes(Specification other);
```

A more stringent SPEC subsumes a less stringent one. It could take its place without any previous requirement being neglected.

<!-- p. 198 -->

> **[Figure 10.14: Container Specification for gasoline has been tightened — p. 198]** `(fig-10-14)`

  *[Diagram text: new : Container Specification]*
  *[Diagram text: subsumes(old)]*
  *[Diagram text: ventilated AND armored]*
  *[Diagram text: true]*
  *[Diagram text: old : Container Specification]*
  *[Diagram text: subsumes(new)]*
  *[Diagram text: ventilated]*
  *[Diagram text: false]*
In the language of SPECIFICATION, we would say that the new SPECIFICATION "subsumes" the old SPECIFICATION because any candidate that would satisfy the new SPEC would also satisfy the old. Not necessarily the other way around.

If each of these SPECIFICATIONS is viewed as a predicate, subsumption is equivalent to logical implication. Using a conventional notation, a b means that statement “a” implies statement “b”, so that if “a” is true, “b” is also true. (Not necessarily the other way around, though.)

To apply this to our container matching needs, when a SPECIFICATION is being changed we would like to know if the proposed new SPEC meets all the conditions of the old one.

New Spec Old Spec (if the new spec is true, the old is also true)

Proving a logical implication in a general way is very difficult, but special cases can be easy. For example, particular parameterized SPECS can define their own subsumption rule.

```java
public class MinimumAgeSpecification {
int threshold;
public boolean isSatisfiedBy(Person candidate) {
return candidate.getAge() >= threshold;
}
public boolean subumes(MinimumAgeSpecification other) {
return threshold >= other.getThreshold();
}
}
```

So that a JUnit test might contain

```java
drivingAge = new MinimumAgeSpecification(16);
votingAge = new MinimumAgeSpecification(18);
assertTrue(votingAge.subsumes(drivingAge));
```

Another practical special case, one suited to address the **Container Specification** problem, is a SPECIFICATION interface combining “subsumption” with the single logical operator, "and".

```java
public interface Specification {
boolean isSatisfiedBy(Object candidate);
Specification and(Specification other);
boolean subsumes(Specification other);
```

<!-- p. 199 -->

```java
}
```

Proving implication with only the “and” operator is simple.

a and b a

or, in a more complicated case

a and b and c a and b

So if the **Composite Specification** is able to collect together all the leaf SPECIFICATIONS that are "anded" together, then all we have to do is check that the subsuming SPECIFICATION has all the leaves that the subsumed one has, and maybe some additional criteria.

```java
public boolean subsumes(Specification other) {
if (other instanceof CompositeSpecification) {
Iterator it =
(CompositeSpecification)other.leafSpecifications().iterator();
while (it.hasNext()) {
if (!leafSpecifications().contains(it.next())) return false;
}
} else {
if (!leafSpecifications().contains(other)) return false;
}
return true;
}
```

This interaction could be enhanced to compare carefully chosenparameterized leaf SPECIFICATIONS and some other complications. Unfortunately, when "or" and "not" are included, these proofs become much more involved. In most situations it is best to avoid such complexity by making a choice, either forgoing some of the operators or foregoing subsumption. If both are needed, consider carefully if the benefit is great enough to justify the difficulty.

### Socrates on SPECIFICATIONS

All men are mortal. Specification manSpec = new ManSpecification();

```java
                  Specification mortalSpec = new MortalSpecification();
                  assert manSpec.subsumes(mortalSpec);
```

Socrates is a man. Man socrates = new Man(); assert manSpec.isSatisfiedBy(socrates);

Therefore, Socrates is assert mortalSpec.isSatisfiedBy(socrates) mortal.

<!-- p. 200 -->

## Carve off Subdomains

You don’t have to tackle the whole design at once. Pick away at it. At first you may see a part of the model that is a specialized math and separate that. Maybe you pull error handling into a framework. With each such step, not only is the new module clean, but the part left behind is smaller and clearer because a part of it is written in a declarative style, a declaration in terms of the special math or error handler.

This issue is taken up again in Chapter 15.

## Draw on Established Formalisms, When You Can

Many business applications involve accounting, for example. Accounting has a well-developed set of ENTITIES and rules that make for an easy adaptation to a deep model and a supple design.

There are many such formalized conceptual frameworks, but my personal favorite is specialized math. Many domains have math in them somewhere. Look for it. Dig it out. Specialized math is clean, combinable by clear rules, and people find it easy to understand. One that I’ve used in the past is the “Shares Math” example that ends this chapter.

## Example Integrating the Patterns: Shares Math

Back in Chapter 8, I introduced the example of a syndicated loan system. One basic requirement of that application was that when the borrower makes a principle payment, the money is, by default, prorated according to the lenders’ shares in the loan.

### Initial Design for Payment Distribution

(As it is refactored, this code will get easier to understand, so don’t get stuck on this version.)

  *[Diagram text: Loan]*
  *[Diagram text: Share]*
  *[Diagram text: owner]*
  *[Diagram text: distributePrinciplePayment(Money) Company: owner]*
  *[Diagram text: getAmount() Money: amount]*
> **[Figure 10.15 — p. 200]** `(fig-10-15)`

```java
public class Loan {
private Map shares;
//Accessors, constructors, and very simple methods are being excluded.
public Map distributePrinciplePayment(double paymentAmount) {
Map paymentShares = new HashMap();
Map loanShares = getShares();
double total = getAmount();
Iterator it = loanShares.keySet().iterator();
while(it.hasNext()) {
Object owner = it.next();
```

<!-- p. 201 -->

```java
double initialLoanShareAmount = getShareAmount(owner);
double paymentShareAmount =
initialLoanShareAmount/total*paymentAmount;
Share paymentShare = new Share(owner, paymentShareAmount);
paymentShares.put(owner, paymentShare);
double newLoanShareAmount =
initialLoanShareAmount-paymentShareAmount;
Share newLoanShare = new Share(owner, newLoanShareAmount);
loanShares.put(owner, newLoanShare);
}
return paymentShares;
}
public double getAmount() {
Map loanShares = getShares();
double total = 0.0;
Iterator it = loanShares.keySet().iterator();
while(it.hasNext()) {
Share loanShare = (Share)loanShares.get(it.next());
total = total + loanShare.getAmount();
}
return total;
}
}
```

### Separating Commands and Side-effect-free Functions

This design already has intention revealing interfaces. But the distributePaymentPrinciple() method does a dangerous thing: It calculates the shares for distribution, and also modifies the Loan. Let’s refactor to separate the query from the modifier.

  *[Diagram text: Loan]*
  *[Diagram text: Share]*
  *[Diagram text: owner]*
  *[Diagram text: calculatePrinciplePaymentShares(Money):Map Company: owner]*
  *[Diagram text: applyPrinciplePaymentShares(Map) Money: amount]*
  *[Diagram text: getAmount()]*
> **[Figure 10.16 — p. 201]** `(fig-10-16)`

```java
public void applyPrinciplePaymentShares(Map paymentShares) {
Map loanShares = getShares();
Iterator it = paymentShares.keySet().iterator();
while(it.hasNext()) {
Object lender = it.next();
Share paymentShare = (Share)paymentShares.get(lender);
Share loanShare = (Share)loanShares.get(lender);
double newLoanShareAmount = loanShare.getAmount()-paymentShare.getAmount();
Share newLoanShare = new Share(lender, newLoanShareAmount);
loanShares.put(lender, newLoanShare);
}
}
public Map calculatePrinciplePaymentShares(double paymentAmount) {
```

<!-- p. 202 -->

```java
Map paymentShares = new HashMap();
Map loanShares = getShares();
double total = getAmount();
Iterator it = loanShares.keySet().iterator();
while(it.hasNext()) {
Object lender = it.next();
Share loanShare = (Share)loanShares.get(lender);
double paymentShareAmount = loanShare.getAmount()/total*paymentAmount;
Share paymentShare = new Share(lender, paymentShareAmount);
paymentShares.put(lender, paymentShare);
}
return paymentShares;
}
```

Client code now looks like this.

```java
Map distribution = aLoan.calculatePrinciplePaymentShares(paymentAmount);
aLoan.applyPrinciplePaymentShares(distribution);
```

Not too bad. The FUNCTIONS have encapsulated a lot of complexity behind INTENTION REVEALING INTERFACES. But the code does begin to multiply some when we add the “applyDrawdown()”, “calculateFeePayentShares()”, etc. Each extension complicates it and weighs it down with more. This might be a point where the granularity is too coarse. The conventional approach would be to break the calculation methods down into subroutines. That could well be a good step along the way, but we ultimately want to see the underlying conceptual boundaries and deepen the model. The elements of a design with such a concept contouring grain could be combined to produce the needed variations.

Making an Implicit Concept Explicit There are enough pointers now to start probing for that new model. The Share objects are passive in this implementation, and they are being manipulated in complex low-level ways. This is because most of the rules and calculations about shares don’t apply to single shares, but to groups of them. There is a missing concept – shares are related to each other as making up a part of a whole. Making this concept explicit will let us express those rules and calculations more succinctly.

  *[Diagram text: Loan Loan]*
  *[Diagram text: owner]*
  *[Diagram text: Share Pie]*
  *[Diagram text: Share]*
  *[Diagram text: owner]*
  *[Diagram text: Share]*
> **[Figure 10.17 — p. 202]** `(fig-10-17)`

```mermaid
flowchart LR
    subgraph Before["Before: Passive Share Map"]
        Loan1["Loan"] -->|"* owner"| Share1["Share"]
    end
    subgraph After["After: Explicit SharePie Concept"]
        Loan2["Loan"] -->|"1"| Pie["SharePie (Immutable Value Object: plus, minus, prorated)"]
        Pie -->|"* owner"| Share2["Share"]
    end
```

**The Share Pie represents the total distribution of a specific loan. It is an** ENTITY whose identity is local within the AGGREGATE **of the Loan. The actual distribution calculations can**

### be delegated to the Share Pie.

<!-- p. 203 -->

  *[Diagram text: Loan Share Pie]*
  *[Diagram text: prorate(double):Map]*
  *[Diagram text: calculatePrinciplePaymentShares(double):Map increase(Map)]*
  *[Diagram text: applyPrinciplePaymentShares(Map) decrease(Map)]*
  *[Diagram text: getAmount():double getAmount():double]*
  *[Diagram text: owner]*
  *[Diagram text: Share]*
  *[Diagram text: Company: owner]*
  *[Diagram text: double: amount]*
> **[Figure 10.18 — p. 203]** `(fig-10-18)`

```java
public class Loan {
private SharePie shares;
//Accessors, constructors, and straight-forward methods are omitted.
public Map calculatePrinciplePaymentDistribution(double paymentAmount) {
return getShares().prorated(paymentAmount);
}
public void applyPrinciplePayment(Map paymentShares) {
shares.decrease(paymentShares);
}
}
```

**The Loan is simplified, and the Share calculations are centralized in a** VALUE OBJECT focused on that responsibility. Still, the calculations haven’t really become more versatile or easier to use.

### Share Pie Becomes a VALUE OBJECT: Cascade of Insights

Often, the hands-on experience of implementing a new design will trigger a new insight into the model itself. In this case, the tight coupling of the Loan and Share Pie seems to be obscuring the relationship of the Share Pie and the Shares. What would happen if we **made Share Pie a** VALUE OBJECT?

This would mean that increase(Map) and decrease(Map) would not be allowed because the Share Pie would be immutable. The whole Pie would have to be replaced to change its value. So you could have an operations like addShares(Map) that would return a whole new, larger Share Pie.

Let’s go all the way to CLOSURE OF OPERATIONS**. Instead of “increasing” a Share Pie or** adding Shares to it, just add two Share Pies together and the result is the new larger

### Share Pie.

We can close the prorate(double) **operation over Share Pie just by changing the return** type. “Shares Math” starts to take shape, initially with four operations.

<!-- p. 204 -->

  *[Diagram text: Loan Share Pie]*
  *[Diagram text: prorate(Money):Share Pie]*
  *[Diagram text: calculatePrinciplePaymentShares(Money):Map plus(Share Pie):Share Pie]*
  *[Diagram text: applyPrinciplePaymentShares(Map) minus(Share Pie):Share Pie]*
  *[Diagram text: getAmount():Money getAmount():Money]*
  *[Diagram text: owner]*
  *[Diagram text: Share]*
  *[Diagram text: Company: owner]*
  *[Diagram text: Money: amount]*
> **[Figure 10.19 — p. 204]** `(fig-10-19)`

We can make some well-defined ASSERTIONS about our new VALUE OBJECTS**, the Share**

### Pies.

```java
public class SharePie {
private Map shares = new HashMap();
//Again, accessors and other straight-forward methods are omitted.
public double getAmount() {
double total = 0.0;
```

The whole is equal to

```java
Iterator it = shares.keySet().iterator();
```

the sum of its parts.

```java
while(it.hasNext()) {
Share loanShare = getShare(it.next());
total = total + loanShare.getAmount();
}
return total;
}
public SharePie minus(SharePie otherShares) {
```

SharePie result = new SharePie(); The difference Set owners = new HashSet(); between two Pies is owners.addAll(getOwners()); the difference owners.addAll(otherShares.getOwners()); between each owner’s Iterator it = owners.iterator(); share.

```java
while(it.hasNext()) {
Object owner = it.next();
double resultShareAmount = getShareAmount(owner) –
otherShares.getShareAmount(owner);
result.add(owner, resultShareAmount);
}
return result;
}
```

The combination of

```java
public SharePie plus(SharePie otherShares) {
```

two Pies is the

```java
//Similar to implementation of minus()
```

combination of each

```java
}
```

owner’s share.

<!-- p. 205 -->

```java
public SharePie prorated(double amountToProrate){
```

An amount can be

```java
SharePie proration = new SharePie();
```

divided proportionately

```java
double basis = getAmount();
```

among all share holders

```java
Iterator it = shares.keySet().iterator();
while(it.hasNext()) {
Object owner = it.next();
Share share = getShare(owner);
double proratedShareAmount = share.getAmount()/basis * amountToProrate;
proration.add(owner, proratedShareAmount);
}
return proration;
}
}
```

The Suppleness of the New Design At this point, the methods in the all-important Loan class could be as simple as

```java
public class Loan {
private SharePie shares;
//Accessors, constructors, and straight-forward methods are omitted.
public SharePie calculatePrinciplePaymentDistribution(double paymentAmount) {
return getShares().prorated(paymentAmount);
}
public void applyPrinciplePayment(SharePie paymentShares) {
setShares(shares.minus(paymentShares));
}
```

Each of these short methods states its meaning. Applying a principle payment means that you subtract the payment from the loan, share by share. Distributing a principle payment is done by dividing the amount prorata among the shareholders. The design of the Share Pie has allowed us to use a declarative style in the Loan code, producing code that begins to read like a conceptual definition of the business transaction, rather than a calculation.

Other transaction types (too complicated to list before) can be declared easily. For example, loan drawdowns are divided among lenders based on their shares of the Facility. The new drawdown is added to the outstanding Loan. In our new domain language:

```java
public class Facility {
private SharePie shares;
…
public SharePie calculateLoanDrawdownDistribution(double drawdownAmount) {
return shares.prorated(paymentAmount);
}
}
public class Loan {
…
public void applyLoanDrawdown(SharePie drawdownShares) {
setShares(shares.plus(drawdownShares));
}
}
```

<!-- p. 206 -->

To see the deviation of each lender from its agreed contribution, take the theoretical distribution of the outstanding Loan amount and subtract it from the actual Loan shares:

```java
SharePie originalAgreement = aFacility.getShares().prorated(aLoan.getAmount());
SharePie actual = aLoan.getShares();
SharePie deviation = actual.minus(originalAgreement);
```

Certain characteristics of the Share Pie design make for this easy recombination and communication.

♦♦♦

Complex logic encapsulated in specialized VALUE OBJECTS

**Since Share Pies are** VALUE OBJECTS, these math operations can create new instances which we can freely use to replace outdated instances.

• SIDE-EFFECT-FREE FUNCTIONS

None of the Share Pie methods causes any change to any existing object. This allows us to use plus(), minus(), and prorated() freely in intermediate calculations, combining them, expecting them to do what their names suggest, and nothing more. It also allows us to build analytical features based on the same methods. (Before, they could only be called when an actual distribution was made, since the data would change after each call.)

• C

  *[Diagram text: LOSURE OF OPERATIONS]*
Each Share Pie operation produces either another Share Pie or a simple amount. As a result, the Share Pie is self-contained, easily understood, easily tested, and easily combined (e.g. the deviation is the actual pie minus the loan amount prorated based on the facility shares).

Pulling out the part of the problem that corresponded to the formalism of math, we arrived at a supple design for shares that further distills the core Loan and Facility methods. (Chapter 15 will delve further into distillation of a CORE DOMAIN.)

♦♦♦

Supple design has a profound effect on the ability of software to cope with change and complexity. The impact can go beyond a specific modeling and design problem. Chapter 15, Distillation, will discuss the strategic value of supple design as one of several tools for distilling a domain model to make large and complex projects more tractable.
