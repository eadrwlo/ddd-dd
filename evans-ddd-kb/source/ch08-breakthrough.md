<!-- source_file: ch08-breakthrough.md | pages: 133-144 -->
<!-- part: Part III: Refactoring Toward Deeper Insight -->

<!-- p. 133 -->

# Part III. Refactoring Toward Deeper Insight

The previous section laid a foundation for maintaining the correspondence between model and implementation. The use of a proven set of basic building blocks along with consistent language brings some sanity to the development effort.

Of course, that is only the foundation. The real challenge is to actually find an incisive model, one that captures subtle concerns of the domain experts and that can drive a practical design. Ultimately, we hope to develop a model that captures a deep understanding of the domain. This should make the software more in tune with the way the domain experts think and more responsive to the user’s needs. This section will clarify that goal, describe the process by which it can be approached, and explain some design principles and patterns to apply to make the design accommodate the needs of the application and the developers themselves.

Success with domain-driven design comes down to three points.

1. Sophisticated domain models are achievable and worth the trouble.

2. They are seldom developed except through an iterative process of refactoring, including close involvement of the domain experts with developers interested in learning about the domain.

3. They may call for sophisticated design skills to implement and use effectively.

### Levels of Refactoring

Refactoring is the redesign of software in ways that do not change its functionality. Rather than making elaborate upfront design decisions, code is taken through a continuous series of small, discrete design changes, each leaving existing functionality unchanged while making the design more flexible or easier to understand. A suite of automated unit tests allow relatively safe experimentation with the code. The process frees the developers from the need to look far ahead.

But nearly all the literature on how to refactor focuses on mechanical changes to the code that make it easier to read or to enhance at a very detailed level. The approach of “refactoring to patterns”5 can give a higher-level target to the refactoring process when a developer recognizes an opportunity to apply an established design pattern. Still, it is a primarily technical view of the quality of the design.

The refactorings that have the greatest impact on the viability of the system are those motivated by new insights into the domain or those that clarify the model’s expression through the code. This does not in any way replace the refactorings to design patterns or the micro-refactorings, which should proceed continuously. It superimposes another level -- refactoring to a deeper model. Executing a refactoring to a deeper insight often involves a series of micro-refactorings. But the motivation is not just the state of the code. Rather, the micro-refactorings provide convenient units of change toward a more insightful model.

The result is that not only can a developer understand what the code does; he or she can understand why it does what it does and can relate that to the ongoing communication with the user community. The catalog in Refactoring [Fowler 1999] covers most of the micro-refactorings that come up regularly. Each is motivated primarily by some problem that can be observed in the code itself.

By contrast, domain models are transformed in such a range of ways as new insights emerge that a comprehensive catalog does not seem to be a near-term prospect. Modeling is as inherently unstructured as any exploration. Refactoring to deeper insight should follow wherever learning and deep thinking leads. As we’ll see, published collections of successful models can be helpful, but we shouldn’t get sidetracked trying to reduce domain modeling to a cookbook or a toolkit. It is an opportunity for creativity. The next few

5 Patterns as targets for refactoring was briefly mentioned in [GHJV 1995]. Joshua Kerievsky has developed refactoring to patterns into a more mature and useful form.

<!-- p. 134 -->

chapters will suggest some specific approaches to thinking about improving a domain model, along with the design that brings it to life.

### Deep Models

The traditional way of explaining object analysis involves identifying nouns and verbs in the requirements documents and using them as the initial objects and methods. This is recognized as an oversimplification that can be useful for explaining object modeling to beginners. The truth is, though, that initial models usually are naïve and superficial, based on shallow knowledge.

For example, I once worked on a shipping application where my initial idea of an object model involved ships and containers. Ships moved from place to place. Containers were associated and disassociated through load and unload operations. That is an accurate description of some physical shipping activities. It does not turn out to be a very useful model for shipping business software.

Eventually, after months working with shipping experts through many iterations, we evolved a quite different model. It was less obvious, but much more relevant to the experts. It was refocused on the business of delivering cargo.

The ships were still there, but highly abstracted in the form of a “vessel voyage”, a particular trip scheduled for a ship, train, or other carrier. The ship itself was secondary, and could be substituted at the last minute for maintenance or a slipping schedule, while the vessel voyage went on as planned. The container all but disappeared. It did emerge in a cargo handling application in a different, very complex form, but in the context of the original application, it was an operational detail. The physical movement of the cargo took a back seat to the transfers of legal responsibility for that cargo. Less obvious objects, like the “bill of lading” came to the fore.

Whenever new object modelers showed up on the project, what was their first suggestion? The missing classes -- ship and container. They were smart people. They just hadn’t gone through the processes of discovery of a deep model.

A “deep model” provides a lucid expression of the primary concerns of the domain experts and their most relevant knowledge while it sloughs off the superficial aspects of the domain. This definition doesn’t mention abstraction. A deep model usually has abstract elements, but it may well have concrete elements where those cut to the heart of the problem. You find it by living in the domain and continuing to crunch knowledge and refactor until you have a model fits your needs.

Versatility, simplicity, and explanatory power come from a model that is truly in tune with the domain. One feature these models almost always have is a simple, though possibly abstract, language that the business experts like to use.

### Deep Model – Supple Design

In a process of constant refactoring, the design itself needs to support change. Chapter 10 looks at ways to make a design easy to work with, both for those changing it and those integrating it with other parts of the system.

Certain characteristics of a design make it easier to change and use. They are not complicated, but they are challenging. “Supple design” and ways to approach it are the subjects of Chapter 11.

One bit of luck is that the very act of transforming the model and code again and again, if each change reflects new understanding, can bring about flexibility at just the points where change is most needed, along with easy ways of doing the common things. A well-worn glove becomes supple at the points where the fingers bend, while other parts are stiff and protective. So, although there is a lot of trial and error involved in this approach to modeling and design, the changes can actually become easier to make, and the repeated changes actually move us toward a supple design.

<!-- p. 135 -->

In addition to facilitating change, a supple design contributes to the refinement of the model itself. A MODEL-DRIVEN DESIGN stands on two legs. A deep model makes possible an expressive design. At the same time, a design with the flexibility to let a developer experiment and the clarity to show a developer what is happening actually feeds insight into the model discovery process. This half of the feedback loop is essential because the model we are looking for is not just a nice set of ideas, it is the foundation of the system.

### The Discovery Process

To create a design really fitted to the problem at hand, you must first have a model that captures the central relevant concepts of the domain. Actively searching for these and bringing them into the design is the subject of Chapter 9, “Making Implicit Concepts Explicit”.

Because of the close relationship between model and design, the modeling process comes to a halt when the code is hard to refactor. Chapter 10, “Supple Design” discusses how to write software for software developers, not least yourself, so that it is productive to extend and change. This goes hand in hand with further refinements to the model. It often entails more advanced design techniques and more rigor in model definitions.

You will usually have to call on creativity and trial and error to find good ways to model the concepts you discover, but sometimes someone has laid down a pattern you can follow. Chapters 11 and 12 discuss the application of “analysis patterns” and “design patterns”. These few patterns have some value in themselves, but they are only a sampling. They serve as examples of refactorings to more useful models, to help develop habits of thought, and to provide points of departure in looking for ways to deepen your own models.

But I’ll start Part III with the most exciting event in domain-driven design. Sometimes, when the stage is set with a MODEL-DRIVEN DESIGN and explicit concepts, you have a breakthrough. An opportunity opens up to transform your software into something more expressive and versatile than you expected. This can mean new features or it can just mean the replacement of a big chunk of rigid code with a simple, flexible expression of a deeper model. While this does not happen every day, it is so valuable when it does come up that the opportunity needs to be recognized and grasped.

Chapter 8 tells the true story of a project on which a process of refactoring toward deeper insight led to a breakthrough. While this is not something you can set out to do or plan, it provides a good context for thinking about domain refactoring.

<!-- p. 136 -->

# 8. Breakthrough

e lu a v breakthrough

time / refactorings

The returns from refactoring are not linear. Usually there is a marginal return for a small effort. These small improvements add up and fight entropy and are the number one protection from a fossilized legacy.

Slowly but surely, the team assimilates knowledge and crunches it into a model. Deep models can emerge gradually through a sequence of small refactorings, an object at a time, an association tweak here, a shifted responsibility there. But they are often shocks.

As insight deepens, refinement of code and model gives a clearer view. This new clarity creates the potential for a breakthrough of insights. A rush of change leads to a model that corresponds on a deeper level to the realities and priorities of the users. Versatility and explanatory power suddenly increase even as complexity evaporates.

This is not a technique; it is an event. It calls for recognizing what is happening and deciding how to deal with it. To convey what this experience feels like, I’ll tell a true story of a project I worked on some years ago, and how we arrived at a very valuable deep model.

### A Decent Model, and Yet…

After a long, New York winter of refactoring, we had arrived at a model that captured some of the key knowledge of the domain and a design that did some real work for the application. We were developing a core part of a large application for managing syndicated loans in an investment bank.

<!-- p. 137 -->

  *[Diagram text: Model That Assumes Lender Shares are Fixed]*
Figure 8. What is a “facility”? 1 A “facility” in this context is not a

  *[Diagram text: Facility Loan]*
building. As on most projects, Money:limit amount specialized terminology from the domain experts entered our

  *[Diagram text: increase(Money)]*
decrease(Money) vocabulary and became part of the UBIQUITOUS LANGUAGE. In the domain of commercial banking, a facility is a * * commitment by a company to lend. Your credit card is a facility that

  *[Diagram text: Investment Loan Investment]*
entitles you to borrow on demand up to a prearranged limit at a

  *[Diagram text: Company:investor]*
predetermined interest rate. When you use the card, you create an outstanding loan, and each additional charge is a “draw-down” against your “facility” that increases the loan. Given that four months before we had been in Finally you pay back the loan deep trouble with a completely unworkable, principle. You may also pay an inherited design, we were feeling pretty good, annual fee. This is a fee for the but there were disconcerting signs. We kept privilege of having the card (the stumbling over unexpected requirements that facility), and is independent of your complicated the design. A major example was loan. the creeping understanding that the shares in a When Intel wants to build a billion Facility (see sidebar for definition) were only a dollar factory, they need a loan that is guideline to participation in any particular loan too big for any single lending draw-down. When the borrower requests its company to take on, so the lenders money, the leader of the syndicate calls all form a “syndicate” that pools its members for their shares. resources to support a facility. An The model above makes the common case investment bank usually acts as **very simple. The Loan Investment is a derived** syndicate leader, coordinating object that represents a particular investor’s transactions and other services. contribution to the Loan. When called, the investors usually cough up their share, but often they negotiate with other members of the syndicate and invest less (or more). We had accommodated this by adding Loan

### Adjustments to the model.

<!-- p. 138 -->

  *[Diagram text: Model Incrementally Changed to Solve Problems]*
  *[Diagram text: Facility Loan]*
  *[Diagram text: Money:limit amount]*
  *[Diagram text: transfer(Company, Company, Percent) increase(Money)]*
  *[Diagram text: decrease(Money)]*
  *[Diagram text: adjustShare(Company, Money)]*
* *

  *[Diagram text: Converts selling]*
  *[Diagram text: Investment Loan Investment]*
  *[Diagram text: company's Loan]*
  *[Diagram text: Investment into Loan]*
  *[Diagram text: Company:investor Money:amount]*
  *[Diagram text: Adjustment, creates]*
  *[Diagram text: equal negative Loan]*
  *[Diagram text: Adjustment for buyer.]*
  *[Diagram text: (Preserves positions in]*
  *[Diagram text: loan outstanding.)]*
  *[Diagram text: Loan Adjustment]*
> **[Figure 8.2 — p. 138]** `(fig-8-2)`

Refinements of this kind allowed us to keep up as the rules of various transactions became clearer. But complexity was increasing and we did not seem to be converging quickly onto really solid functionality.

Even more troubling were subtle rounding inconsistencies that we had not been able to squash with increasingly complex algorithms. True, in a $100 MM (million) deal no one cares about where the extra pennies go, but they don’t trust software that cannot meticulously account for it. We began to suspect that our difficulties in doing this were symptomatic of a basic design problem.

### The Breakthrough

Suddenly one week it dawned on us what was wrong. Our model tied the facility and loan shares in a way that was not appropriate to the business. This had wide repercussions. With the business experts nodding, enthusiastically helping – and, I dare say, wondering what took us so long – we hashed out a new model on a white board. We walked through numerous scenarios using the new model, something like this:

  *[Diagram text: Co. B]*
  *[Diagram text: Co. B Co. B]*
  *[Diagram text: Co. A Co. A Co. A]*
draw-down Loan Facility

  *[Diagram text: $50MM $50MM]*
  *[Diagram text: Co. C Co. C]*
  *[Diagram text: limit = $100MM]*
  *[Diagram text: Co. C]*
> **[Figure 8.3 — p. 138]** `(fig-8-3)`

<!-- p. 139 -->

This diagram says that the borrower has chosen to draw an initial $50MM from the $100MM committed under the Facility. The three lenders chip in their shares in exact proportion to the Facility shares, resulting in a $50MM Loan divided among the lenders.

  *[Diagram text: Loan draw-down: $30MM]*
  *[Diagram text: Company B opts out of]*
  *[Diagram text: second drawdown;]*
  *[Diagram text: Company A picks up extra.]*
Co. A Co. A Co. B

# + =

draw-down Loan

  *[Diagram text: $30MM]*
  *[Diagram text: $80MM]*
Co. C Co. C

> **[Figure 8.4 — p. 139]** `(fig-8-4)`

Next, the borrower draws an additional $30MM, bringing his outstanding Loan to $80MM, still under the $100MM limit of the Facility. This time, Company B chooses not to participate, letting Company A take an extra share. The Shares of the Draw-down reflect these investment choices. When the Draw-down amounts are added to the Loan, the shares of the Loan are no longer proportional to the shares of the Facility. This is common.

  *[Diagram text: Principle payment: $10MM]*
  *[Diagram text: Distribution to investors is]*
  *[Diagram text: prorated by Loan shares.]*
# - =

Co. A Co. B Co. A Co. B

**Co. C** Loan

  *[Diagram text: $70MM]*
Co. C

  *[Diagram text: Distribution to Investors]*
  *[Diagram text: $10MM]*
> **[Figure 8.5 — p. 139]** `(fig-8-5)`

When the borrower pays down the Loan, the money is divided among the lenders according to the shares of the Loan, not the Facility. Likewise, interest payments will be divided according to the Loan shares.

<!-- p. 140 -->

# -

  *[Diagram text: Fee payment: $5 MM]*
  *[Diagram text: Distribution to investors is]*
  *[Diagram text: prorated by Facility shares.]*
Loan Unchanged

  *[Diagram text: Co. B]*
  *[Diagram text: Co. A]*
  *[Diagram text: Co. C]*
  *[Diagram text: Distribution to Investors]*
  *[Diagram text: $5 MM]*
> **[Figure 8.6 — p. 140]** `(fig-8-6)`

On the other hand, when the borrower pays a fee for the privilege of having the Facility available, this money is divided according to the Facility shares, regardless of who actually has lent money. The Loan is unchanged by fee payments. There are even scenarios in which lenders trade shares of fees separately from their shares of the Facility, and so on.

### A Deeper Model

We had two deep insights. First was the realization that our “Investments” and “Loan Investments” were just two special cases of a general and fundamental concept: shares. Shares of a facility, shares of a loan, shares of a payment distribution. Shares, shares everywhere. Shares of any divisible value.

A few tumultuous days later I had sketched a model of shares, drawing on the language used in the discussions with experts and the scenarios we had explored together.

  *[Diagram text: An Abstract Model of Shares]*
  *[Diagram text: Share Pie]*
* **Share**

  *[Diagram text: prorate(Decimal):Share Pie]*
  *[Diagram text: transfer(Company, Company: owner]*
  *[Diagram text: Company, Decimal) Decimal: amount]*
  *[Diagram text: Amount Pie]*
  *[Diagram text: Percent Pie]*
  *[Diagram text: plus(Amount Pie) : Amount Pie]*
  *[Diagram text: minus(Amount Pie) : Amount Pie]*
  *[Diagram text: {sum of Share.amount = 1}]*
> **[Figure 8.7 — p. 140]** `(fig-8-7)`

```mermaid
classDiagram
    class SharePie {
        +prorate(Decimal) SharePie
        +transfer(Company, Company, Decimal) SharePie
    }
    class Share {
        +Company owner
        +Decimal amount
    }
    class PercentPie {
        <<sum of Share.amount == 1.0>>
    }
    class AmountPie {
        +plus(AmountPie) AmountPie
        +minus(AmountPie) AmountPie
    }
    SharePie *-- "*" Share
    SharePie <|-- PercentPie
    SharePie <|-- AmountPie
```

I also sketched a new loan model to go with it.

<!-- p. 141 -->

  *[Diagram text: Breakthrough Model Using Share Pie]*
  *[Diagram text: Facility Loan]*
  *[Diagram text: Money:limit amount]*
  *[Diagram text: transfer(Company, Company, Percent) increase(Money)]*
  *[Diagram text: decrease(Money)]*
  *[Diagram text: adjustShare(Company, Money)]*
  *[Diagram text: Drawdown distribution defaults to]*
  *[Diagram text: Facility.sharePie.prorate(amount of drawdown)]*
  *[Diagram text: Percent Pie Amount Pie Interest & other Payments default to]*
  *[Diagram text: Loan.sharePie.prorate(amount of Payment)]*
  *[Diagram text: Fee Payment distributed according to After negociation, the transaction is applied to loan:]*
  *[Diagram text: Facility.sharePie.prorated(amount of fee) new Share Pie = old Share Pie.plus(transaction Pie)]*
  *[Diagram text: Trades among investors transfer shares in the Pie,]*
  *[Diagram text: but have no effect on the Loan until the next draw-]*
  *[Diagram text: down.]*
> **[Figure 8.8 — p. 141]** `(fig-8-8)`

There were no longer specialized objects for the shares of a Facility or a Loan. They are both broken down into the more intuitive “Share Pie”. This generalization allowed the introduction of “shares math”, vastly simplifying the calculation of shares in any transaction, and making those calculations more expressive, concise and easily combined. The Loan Investment had disappeared, and at this point we realized that “loan investment” was not a banking term. In fact, the business experts had told us a number of times they didn’t understand it. They had deferred to our software knowledge, and assumed it was useful to the technical design. Actually, we had created it based on our incomplete understanding of the domain.

Even more important, this model did not directly tie the Loan shares and Facility shares together. The Share Pie of the Loan could be adjusted directly, so the Loan Adjustment was not needed and a large amount of special-case logic was eliminated.

Suddenly we could run through every scenario we had ever encountered relatively effortlessly, much more simply than ever before. And our model diagrams made perfect sense to the business experts, who had often indicated that they were “too technical” for them. I have since come to consider such disclaimers a warning that the model isn’t right or isn’t well expressed. Even sketching on the whiteboard we could see that some of our most persistent rounding problems would be pulled out by the roots, allowing us to scrap some of the complicated rounding code.

Our new model worked well. Really, really well.

And we all felt sick!

### A Sobering Decision

You might reasonably assume that we would have been elated at this point. We were not. We were under a severe deadline; the project was already dangerously behind schedule. Our dominant emotion was fear.

The gospel of refactoring is that you always go in small steps, always keeping everything working. But to refactor our code to this new model would require changing a lot of supporting code, and there would be few, if any, stable stopping points in between. We could see some small improvements we could make, but none that would take us closer to the new concept. We could see a sequence of small steps to get there, but parts of the application would be disabled along the way. And this was before the age when automated

<!-- p. 142 -->

tests were widely used on such projects. We had none, so there was bound to be unforeseen breakage.

And it was going to take effort. We were already exhausted from months of pushing.

At this point we had a meeting with our project manager that I will never forget. Our manager was an intelligent and bold man. He asked a series of questions.

Q: How long would it take to get back to current functionality with the new design?

A: About 3 weeks.

Q: Could we solve the problems without it?

A: Probably. But no way to be sure.

Q: Would we be able to move forward in the next release if we didn’t do it now?

A: Forward movement would be slow without the change. And the change would be much harder once we had an installed base.

Q: Did we think it was the right thing to do?

A: We knew the political situation was unstable, so we’d cope if we had to. And we were tired. But, yes, it was a simpler solution that fit the business much better. In the long run it was lower risk.

He gave us the go-ahead and told us he would handle the heat. I’ve always had a tremendous admiration for the courage and trust it took for him to make this decision.

We busted our butts and got it done in three weeks. It was a big job, but it went surprisingly smoothly.

### The Payoff

The mystifyingly unexpected requirement changes stopped. The rounding logic, though never exactly simple, stabilized and made sense. We delivered version one and the way was clear to version two. My nervous breakdown was narrowly averted.

As version two evolved, this Share Pie became the unifying theme of the whole application. Technical people and business experts used it to discuss the system. Marketing people used it to explain the features to prospective customers. Those prospects and customers immediately grasped it and used it to discuss features. It truly became part of the UBIQUITOUS LANGUAGE because it got to the heart of what loan syndication is about.

### Opportunities

When the prospect of a breakthrough to a deeper model presents itself, it is often scary. Such a change has higher opportunity and higher risk than most refactorings. And timing may be inopportune.

Much as we might like it to be otherwise, progress isn’t a smooth ride. The transition to a really deep model is a profound shift in your thinking and demands a major change to the design. On many projects the most important progress in model and design come in these breakthroughs.

### Focus on Basics

Don’t become paralyzed trying to bring about a breakthrough. The possibility usually comes after many modest refactorings. Most of the time is spent making piecemeal improvements, model insights emerging gradually with each successive refinement.

To set the stage for a breakthrough, concentrate on knowledge crunching and cultivating a robust UBIQUITOUS LANGUAGE. Probe for important domain concepts and make them explicit in the model

<!-- p. 143 -->

(Chapter 9). Refine the design to be suppler (Chapter 10). Distill the model (Chapter 15). Push on these more predictable levers which increase clarity, usually a precursor of breakthroughs. Don’t hold back from modest improvements, which gradually deepen the model, even if confined within the same general conceptual framework. Don’t be paralyzed by looking too far forward. Just be watchful for the opportunity.

### Epilogue: A Cascade of New Insights

That breakthrough got us out of the woods, but it was not the end of the story. The deeper model opened unexpected opportunities to make the application richer and the design clearer.

Just weeks after the release of the Share Pie version of the software, we noticed another awkward aspect of the model that was complicating the design. An important ENTITY was missing, its absence filled by extra responsibilities taken up by other objects. Specifically, there were significant rules governing loan draw-downs, fee payments, etc, and all this logic was crammed into various methods on the Facility and Loan. These design problems, which had been barely noticeable before the Share Pie breakthrough, became obvious with our clearer field of vision. Now we noticed terms popping up in our discussions that were nowhere to be found in the model, terms like “transaction” (meaning financial transaction), that we started to realize were being implied by all those complicated methods.

Following a process similar to the one described above (although, thankfully, under much less time pressure) led to yet another round of insights and a still deeper model. This new model made these implicit concepts explicit, as Transactions, and at the same time simplified the Positions (an abstraction including the Facility and Loan). It became easy to define the diverse transaction types we had, along with their rules, negotiating procedures and approval processes, and all in relatively self-explanatory code.

  *[Diagram text: Another Model Breakthrough That Followed Several Weeks Later]*
  *[Diagram text: Transactions focus on money flows]*
  *[Diagram text: and how these change positions (if]*
  *[Diagram text: at all).]*
  *[Diagram text: Position Transaction]*
*

  *[Diagram text: Share Pie apply(Transaction) execute() Amount Pie]*
  *[Diagram text: {ordered}]*
  *[Diagram text: {shares prorated by Loan.sharePie, immutable}]*
  *[Diagram text: {execution: position.sharePie.minus(sharePie)}]*
  *[Diagram text: Facility Interest Principle]*
  *[Diagram text: Facility Loan]*
  *[Diagram text: Investment Payment Payment]*
  *[Diagram text: Facility]*
  *[Diagram text: Drawdown Fee Payment]*
  *[Diagram text: Trade]*
  *[Diagram text: {share values supplied, then modifiable} {shares prorated by Facility.sharePie, immutable}]*
  *[Diagram text: {sum of all shares = 0} {execution: position unchanged}]*
  *[Diagram text: {execution: position.sharePie.plus(sharePie)}]*
  *[Diagram text: {shares prorated by Facility.sharePie, then modifiable}]*
  *[Diagram text: {execution: position.sharePie.plus(sharePie)}]*
> **[Figure 8.9 — p. 143]** `(fig-8-9)`

<!-- p. 144 -->

(**The constraints in the diagram illustrate the easy precision gained with the new model.)**

As is commonly the case after a real breakthrough to a deep model, the clarity (and typically simplicity) of the new design, combined with the enhanced communication based on the new UBIQUITOUS LANGUAGE had led to yet another modeling breakthrough.

Our pace of development was accelerating at a stage where most projects are beginning to be bogged down by the mass and complexity of what they have already built.
