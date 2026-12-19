<!-- source_file: ch11-applying-analysis-patterns.md | pages: 207-217 -->
<!-- part: Part III: Refactoring Toward Deeper Insight -->

<!-- p. 207 -->

# 11. Applying Analysis Patterns

Deep models and supple designs don’t come easy. Progress comes from lots of learning about the domain, lots of talking, and lots of trial and error. Sometimes, though, we can get a leg up.

When an experienced developer looking at a domain problem sees a familiar sort of responsibility or a familiar web of relationships, he or she can draw on the memory of how the problem was solved before. What models were tried and which worked? What difficulties arose in implementation and how were they resolved? The trial and error of that earlier experience is suddenly relevant to the new situation. Some of these patterns have been documented and shared, allowing the rest of us to draw on the accumulated experience.

In contrast to the fundamental building block patterns presented in Part II, and the supple design principles of Chapter 10, these patterns are higher-level and more specialized, involving the use of a few objects to represent some concept. They let us cut through expensive trial and error to start with a model that is already expressive and implementable and addresses subtleties that might be costly to learn. From that starting point we refactor and experiment. These are not out-of-the-box solutions.

In Analysis Patterns: Reusable Object Models, Martin Fowler, defined his patterns this way.

Analysis patterns are groups of concepts that represent a common construction in business modeling. It may be relevant to only one domain or it may span many domains. [Fowler1997, p. 8]

The analysis patterns Fowler presents are the result of experience in the field, and so they are practical, in the right situation. Such patterns provide someone facing a challenging domain with very valuable starting points for their iterative development process. The name emphasizes their conceptual nature. These are not technological solutions; they are guides to help you work out a model in a particular domain.

What the name unfortunately does not convey is that there is significant discussion of implementation, including some code. Fowler understands the pitfalls of analysis without thought for practical design. Here is an interesting example where he is looking even beyond deployment, to the implications of specific model choices on the long-term maintenance of the system in the field.

… When we build a new [accounting] practice, we create a network of new instances of the posting rule. We can do this without any recompilation or rebuilding of the system, while it is still up and running. There will be unavoidable occasions when we need a new subtype of posting rule, but these will be rare. [p. 151]

On a mature project, model choices are often informed by experience with the application. Multiple implementations of various components will have been tried. Some of these will have been carried into production and even faced the maintenance phase. Many problems can be avoided when such experience is available. Analysis patterns at their best can carry that kind of experience from other projects, combining model insights with extensive discussions of design directions and implementation consequences. To discuss model ideas out of that context makes them harder to apply and risks opening the deadly divide between analysis and design, which is the primary motivation of MODEL-DRIVEN DESIGN.

The principle and application of analysis patterns can be better explained by example than through abstract explanations, so this chapter will give two examples describing developers making use of a small representative sample of models from the chapter “Inventory and Accounting” in [Fowler 1997]. The analysis patterns will be summarized just enough to support the examples. This is obviously not an attempt to catalog patterns of this kind or even to fully explain the sample patterns. The point is to illustrate their integration into the domain driven design process.

<!-- p. 208 -->

### Example: Earning Interest with Accounts

Chapter 10, showed two possible ways that a developer might search for a deeper model for a particular application. Here is yet a third scenario. This time, the developers will mine Analysis Patterns for useful ideas. separate examples treated different scenarios in which an awkward design was improved by defining explicit concepts to deepen the model. Here is a third scenario.

To review, an application for tracking loans and other interest bearing assets calculates the interest and fees generated and tracks payments from the borrower. A nightly batch process takes those figures and passes them to the legacy accounting system, indicating the specific ledger each amount should be posted to. The design works, but is awkward to use, tricky to change and does not communicate well.

  *[Diagram text: Initial class diagram]*
  *[Diagram text: Interest Calculator]*
  *[Diagram text: Fee Calculator Asset]*
  *[Diagram text: rate]*
  *[Diagram text: monthlyAmount amount freq]*
  *[Diagram text: dayOfMonthDue dateOffset]*
  *[Diagram text: calculateInterestForDate() accountingPeriodStartDate]*
  *[Diagram text: calculateFeesForDate() interestDueAmount]*
  *[Diagram text: calculateFeesForDate()]*
  *[Diagram text: calculateInterestForDate()]*
  *[Diagram text: Fee Payment Interest]*
  *[Diagram text: History Payment History]*
> **[Figure 11.1 — p. 208]** `(fig-11-1)`

The developer (DEV1) decides to read Analysis Patterns Chapter 6, “Inventory and Accounting”. Here is a summary of the part she found most relevant.

<<Some kind of box starts here>>

### Accounting Models in Analysis Patterns

Business applications of all sorts track “accounts”, which hold things of value, typically money. In a lot of applications, it isn’t enough to keep track of the amount in an account. It is essential to account for and control each change to that amount. That is the motivation for the most basic of the accounting models.

Account Model

  *[Diagram text: Account Entry]*
balance: Quantity amount: Quantity * whenCharged: Timepoint

  *[Diagram text: whenBooked: Timepoint]*
  *[Diagram text: { balance = sum( entries. amount) }]*
> **[Figure 11.2 — p. 208]** `(fig-11-2)`

<!-- p. 209 -->

Value can be added by inserting an “**Entry**”. Value can be removed by inserting a negative **Entry**. **Entries** are never removed, so the whole history is retained. The balance is the combined effect of all **Entries**. This balance could be computed on demand or cached, an implementation decision that is encapsulated by the **Account** interface.

A basic principle of accounting is “conservation”. Money doesn’t appear out of nowhere, nor does it disappear without a trace. It is only moved from one **Account** to another.

Transaction Model

  *[Diagram text: Account Entry]*
balance: Quantity amount: Quantity **Transaction** * whenCharged: Timepoint 2

  *[Diagram text: whenBooked: Timepoint]*
  *[Diagram text: { sum( entries. amount) = 0 }]*
> **[Figure 11.3: This is the basic concept of “double-entry bookkeeping” – every credit has a matching debit – a well- — p. 209]** `(fig-11-3)`

established way of maintaining consistency. Of course, like other conservation principles, it only applies to a closed system, one that includes all sources and sinks. Many simple applications do not require this rigor.

Fowler includes more elaborate forms of these models and considerable discussion of the tradeoffs.

<<End of box>>

This reading gives her several new ideas. She shows the chapter to a colleague (DEV2) who has been working on some of the interest calculation logic with her and who wrote the nightly batch program. Together, they rough out a change to their model, incorporating some of the model elements they’ve read about.

  *[Diagram text: New model proposal]*
  *[Diagram text: Interest Calculator]*
  *[Diagram text: Fee Calculator Asset]*
  *[Diagram text: rate]*
  *[Diagram text: monthlyAmount amount freq]*
  *[Diagram text: dayOfMonthDue dateOffset]*
  *[Diagram text: calculateInterestForDate() accountingPeriodStartDate]*
  *[Diagram text: calculateFeesForDate() interestDueAmount]*
  *[Diagram text: calculateFeesForDate()]*
  *[Diagram text: calculateInterestForDate()]*
  *[Diagram text: Fee Account Entry Interest Account]*
* *

inserts new Entry into Fee inserts new Entry into

  *[Diagram text: due payment]*
Account Interest Account

  *[Diagram text: Transaction]*
  *[Diagram text: { sum( entries. amount) = 0 }]*
> **[Figure 11.4 — p. 209]** `(fig-11-4)`

Then they pull in their domain expert (EXP) for a discussion of their new model ideas.

<!-- p. 210 -->

DEV1: With this new model, we make an “Entry” into the Interest Account for the interest earned, rather than just adjusting the interestDueAmount. Then, another entry for the payment balances it out.

EXP: So now we’d be able to see a history of all the interest accruals as well as the payment history? That’s something we’ve been wanting.

DEV2: I’m not sure we’ve used “Transaction” quite right. The definition talks about moving money from one Account to another, not two entries that balance each other in the same account.

DEV1: That’s a good point. I was also worried that the book seems to make quite a point about the transaction being created all at once. The interest payments can be several days late.

EXP: Those payments aren’t necessarily late. There is a lot of flexibility in when they pay.

DEV1: So this may be a blind alley. I was thinking we might have identified some implicit concepts. Having the Interest Calculator create Entry objects does seem to communicate better. And Transaction seemed to neatly tie together the calculated interest with the payment.

EXP: Why do we need to tie together the accrual to the payment? They are separate postings in the accounting system. The balance on the Account is the main thing. Along with the individual Entries we really have what we need.

DEV2: You mean you don’t track whether they’ve made the interest payment?

EXP: Well, of course we do. But it isn’t as simple as this one-accrual/one-payment scheme of yours.

DEV2: It could actually simplify a lot of things to stop worrying about that connection.

DEV1: Ok, how about this? [Takes copy of old class diagram and starts sketching modifications]

By the way, you used the word “accruals” a few times. Could you clarify what it means?

EXP: Sure. An “accrual” is just when you account for an expense or income at the time it is incurred, never mind when money actually changes hands. So, we accrue interest every day, but at the end of the month (for example) we receive a payment against it.

DEV1: Yes, we really needed a word like that. Ok, how does this look?

  *[Diagram text: Original class diagram, accruals separated from payment]*
  *[Diagram text: Interest Calculator]*
  *[Diagram text: Fee Calculator Asset]*
  *[Diagram text: rate]*
  *[Diagram text: monthlyAmount amount freq]*
  *[Diagram text: dayOfMonthDue dateOffset]*
  *[Diagram text: calculateInterestForDate() accountingPeriodStartDate]*
  *[Diagram text: calculateFeesForDate() interestDueAmount accr uedI nt er est I]*
  *[Diagram text: calculateFeesForDate()]*
nPe r iod

  *[Diagram text: calculateInterestForDate()]*
  *[Diagram text: Fee Payment Interest]*
  *[Diagram text: History Payment History]*
> **[Figure 11.5 — p. 210]** `(fig-11-5)`

Now we can get rid of all the complications that were in the calculator from relating payments, and we’ve introduced the term “accruals”, which reveals the intent better.

EXP: So we’re not going to have the Account object? I was looking forward to being able to see everything together there, with the accruals and the payments and a balance.

DEV1: Really! Well in that case, maybe this would work. [Takes other diagram and sketches]

<!-- p. 211 -->

  *[Diagram text: Account based diagram, without Transaction]*
  *[Diagram text: Interest Calculator]*
  *[Diagram text: Fee Calculator Asset]*
  *[Diagram text: rate]*
  *[Diagram text: monthlyAmount amount freq]*
  *[Diagram text: dayOfMonthDue dateOffset]*
  *[Diagram text: calculateInterestForDate() accountingPeriodStartDate]*
  *[Diagram text: calculateFeesForDate() calculateFeesForDate() interestDueAmount I nt e r e st]*
calculat eAccr ued Fees calculat eAccr ue d ( )

  *[Diagram text: calculateInterestForDate() For  Dat e]*
For Dat e( )

  *[Diagram text: Fee Account Entry Interest Account]*
  *[Diagram text: * *]*
  *[Diagram text: inserts new Entry into Fee inserts new Entry into]*
  *[Diagram text: due payment]*
  *[Diagram text: Account Interest Account]*
  *[Diagram text: Transaction]*
  *[Diagram text: { sum( entries. amount) = 0 }]*
> **[Figure 11.6 — p. 211]** `(fig-11-6)`

EXP: That actually looks pretty good!

DEV2: The batch script will be easy to change to use these new objects.

DEV1: It will take a few days to get the new Interest Calculator working. There are quite a few tests to change. But the test will read clearer afterward.

The two developers went off and started refactoring based on the new model. As they got their hands on the code, tightening up the design, they had insights that refined the model.

<!-- p. 212 -->

  *[Diagram text: Class diagram after the implementation]*
  *[Diagram text: Interest Calculator]*
  *[Diagram text: Fee Calculator Asset]*
  *[Diagram text: rate]*
  *[Diagram text: monthlyAmount amount freq]*
  *[Diagram text: dayOfMonthDue dateOffset]*
  *[Diagram text: accrualsFor(Date) : Set accountingPeriodStartDate]*
  *[Diagram text: accrualFor(Date) : Entry]*
  *[Diagram text: insertAccrualsForDate(Date)]*
  *[Diagram text: accrualFor(Date) : Entry]*
  *[Diagram text: SIDE-EFFECT-FREEFUNCTIONS:]*
  *[Diagram text: fees interest SIDE-EFFECT-FREEFUNCTION]*
  *[Diagram text: Compute and return Entry(s)]*
  *[Diagram text: Precondition: Entries do]*
  *[Diagram text: Account Entry]*
  *[Diagram text: not yet exist for Date]*
balance * amount

  *[Diagram text: Post-condition: Entries]*
  *[Diagram text: date]*
  *[Diagram text: present in Accounts]*
  *[Diagram text: representing both fee and]*
  *[Diagram text: interest for Date]*
  *[Diagram text: Payment Accrual]*
  *[Diagram text: These subclasses are an]*
  *[Diagram text: implementation compromise Fee Interest Fee Interest]*
  *[Diagram text: forced by the particular object- Payment Payment Accrual Accrual]*
  *[Diagram text: relational mapping framework]*
  *[Diagram text: being used on this project.]*
> **[Figure 11.7 — p. 212]** `(fig-11-7)`

Entries were subclassed into Payment and Accrual because closer inspection revealed slightly different responsibilities in the application for these, and because they were both important domain concepts.

On the other hand, the distinction between Fee Payments, Interest Payments, and so on, was a compromise for the implementation. Data was stored in relational tables, and the project standard was to make those tables interpretable without running the program. This meant keeping fee entries and interest entries in separate tables. The only way for them to do this, using their particular object-relational mapping framework, was to make distinct concrete subclasses. With different infrastructure, they might have avoided these subclasses. (Although this example is largely fictional, I’ve encountered similar situations. I threw this in to represent the rub of reality that we encounter all the time. We have to make the compromise that has an acceptable affect on our MODEL-DRIVEN DESIGN and then move on without letting it throw us off.)

The new design was much easier to analyze and test because the most complex functionality is in SIDE-EFFECT-FREE FUNCTIONS. The remaining command has simple code (because it calls various FUNCTIONS) and is characterized by ASSERTIONS.

Sometimes there are parts of our programs that we don’t even suspect have the potential of useful domain models. They may have started very simply and evolved mechanistically. They seem like complicated application code. Analysis patterns can be particularly helpful in showing us these blind spots.

In the following example, a developer has a new insight into the black-box of the nightly batch, which had not been thought of as being domain oriented.

### Continuing Example: Insight into the Nightly Batch

After a few weeks, the improved Account-based model had started to settle in. As often happens, the clarity of the new design made other problems more visible. The developer

<!-- p. 213 -->

(DEV2) who was adapting the nightly batch to interact with the new design began to see connections between the behavior of the batch and some of the concepts in Analysis Patterns. Here is a summary of some of the concepts he found most relevant.

<<Some kind of box starts here>>

### Posting Rules

Accounting systems often provide multiple views of the same basic financial information. One account might track income while another might track an estimated tax on that income. If the system is expected to automatically update the estimated tax account, the implementation of those two accounts becomes very intertwined. There are systems where the majority of account entries are the result of such rules, and in such a system, the dependency logic gets to be a mess. Even in more modest systems, such cross-posting can be tricky. The first step toward taming the tangle of dependencies is to make these rules explicit by introducing a new object.

Class diagram of basic Posting Rule

  *[Diagram text: input calculation]*
  *[Diagram text: Account Posting Rule Method]*
* *

*

  *[Diagram text: output]*
> **[Figure 11.8: A posting rule is triggered by a new Entry in its “input” account. It then derives a new Entry (based on its — p. 213]** `(fig-11-8)`

own calculation **Method**) and inserts the new **Entry** into its “output” **Account**. In a payroll system, an **Entry** in a salary **Account** might trigger a **Posting Rule** that would calculate a 30% estimated income tax and insert it as an **Entry** in the tax withholding **Account**.

### Executing Posting Rules

The **Posting Rule** has established the conceptual dependency between **Accounts**, but if the pattern stopped there, it could be difficult to follow. One of the trickiest parts of dependency designs is the timing and control of updates. Fowler discusses three options.

“Eager firing” is the most obvious, but typically the least practical. Whenever an **Entry** is inserted into an Account, it immediately triggers the **Posting Rules** and all update are made immediately.

“Account-based firing” allows processing to be deferred. At some point, a message is sent to an **Account** and it triggers its **Posting Rules** to process all **Entries** inserted since its last firing.

Finally, “Posting Rule-based firing” is initiated by an external agent, which tells the **Posting Rule** to fire. The **Posting Rule** is responsible for looking up all **Entries** made to is input accounts since the last time it fired.

Although firing modes can be mixed in a system, each particular set of rules needs to have one clearly defined point of initiation and responsibility for identifying input **Account Entries**. The addition of the three firing modes to the UBIQUITOUS LANGUAGE is as important to the success of the pattern as the model object definitions themselves. It eliminates ambiguity and guides decision-making directly to a clearly defined set of choices. It identifies an easily overlooked challenge and provides vocabulary to support clear discussion.

<<end box>>

DEV2 needed a sounding board to discuss his new ideas. He met up his colleague (DEV1) the developer who had been primarily responsible for modeling the accruals.

<!-- p. 214 -->

DEV2: At some point, the nightly batch started being a place we swept stuff under the rug. There is domain logic implicit in what the script does, and its been getting more and more complicated. For a long time I’ve wanted to do a MODEL-DRIVEN DESIGN for the batch, separate out a DOMAIN LAYER and make the script itself a simple layer on top of the domain. But I could never figure out what that domain model would be like. It seemed like maybe it was just some procedures that didn’t really make sense as objects.

As I’ve been reading the section in Analysis Patterns on Posting Rules, I’ve been getting some ideas. Here’s what I had in mind. [Hands over a sketch]

  *[Diagram text: A shot at using Posting Rules in the batch]*
batch script

execute

Posting Service Posting post(amount, ledgerName) Rule Method

ledger name

Interest Fee Pay Intr. Pay Fee Accr. Accrual Method Method Method Method

> **[Figure 11.9 — p. 214]** `(fig-11-9)`

DEV1: What is this “Posting Service”?

**DEV2: That is a** FAÇADE that presents the accounting application’s API that presents it as a SERVICE. I actually made that a while back to simplify the batch code, and it also gave me an INTENTION- REVEALING INTERFACE for posting to the legacy system.

DEV1: Interesting. So, which firing style do you plan to use for these Posting Rules?

DEV2: I hadn’t really gotten that far.

DEV1: Eager Firing would work for Accruals, since the batch actually tells the Asset to insert them, but it wouldn’t work for Payments, which get entered during the day.

DEV2: I don’t think we would want to couple the calculation method that tightly to the batch anyway. If we ever decided to trigger interest calculations at a different time, it would mess things up. And it just doesn’t seem right, conceptually.

DEV1: It sounds like Posting-rule-based Firing. The batch tells each Posting Rule to execute and the rule goes and looks for appropriate new Entries and then does its thing. That’s pretty much the way you’ve drawn it.

DEV2: So then we avoid creating a lot of dependencies on the batch design, and the batch keeps control. That sounds right.

DEV1: I’m still a little vague on the interaction of these objects with the Accounts and Entries.

<!-- p. 215 -->

DEV2: You and me both. The examples in the book create a direct link between the Accounts and the Posting Rules. That is kind of logical, but I don’t think it will work very well for us. We have to instantiate these objects from data each time, so we would have to figure out which rule applies in order to associate it. Meanwhile, the Asset object is the one that knows the content of each Account, and therefore which rule to apply. Anyway, what about the rest of this?

DEV1: I hate to nitpick, but I don’t think that we’re using “Method” right. I think the concept is that the Method computes the amount to be posted, like say a 20% tax withholding on income. But in our case, that’s simple – it’s always the full amount being posted. I think the Posting Rule itself is supposed to know which Account to post to, which corresponds to our “ledger name”.

DEV2: Oh. So if the Posting Rule is responsible for knowing the correct ledger name, we probably don’t need Method at all.

Actually, this whole business of choosing the right ledger name is getting more and more complicated. It is already a combination of the type of income (fee or interest) with the “asset class” (a category the business applies to each Asset). That is one place I’m hoping this new model will help.

DEV1: Ok, let’s focus there. The Posting Rule is responsible for choosing the ledger based on attributes of the Account. For now, we can make it a straight-forward way to handle asset class and the distinction between interest and fees. In the future, you’ll have an OBJECT MODEL you can enhance to handle more complex cases.

DEV2: I need to think about this some more. Let me mull it over, and also reread the patterns, and then I’ll take another stab at it. Could I talk with you about this again tomorrow afternoon?

Over the next few days, the two developers worked out a model and refactored the code so that the batch simply iterated through the Assets, sending a few self-explanatory messages too each and then committing the database transactions. The complexity was shifted into the DOMAIN LAYER where an OBJECT MODEL made it both more explicit and more abstract.

  *[Diagram text: Class Diagram With Posting Rules]*
  *[Diagram text: Asset]*
  *[Diagram text: Posting Service Posting Rule fee rule amount]*
  *[Diagram text: assetClass]*
  *[Diagram text: post(amount, process(Account) insertAccrualsForDate(Date)]*
  *[Diagram text: interest rule]*
  *[Diagram text: ledgerName, ...) firePostingRules()]*
  *[Diagram text: Map fees interest]*
  *[Diagram text: Identifying]*
  *[Diagram text: attributes of the assetClass --> ledgerName]*
  *[Diagram text: Asset]*
  *[Diagram text: Account Entry]*
balance * amount

  *[Diagram text: lastPostingDate date]*
  *[Diagram text: postNewEntries(PostingRule)]*
> **[Figure 11.10 — p. 215]** `(fig-11-10)`

<!-- p. 216 -->

  *[Diagram text: Sequence Diagram]*
  *[Diagram text: script Asset fees: Account fee rule: Posting Rule :Map :Posting Service]*
  *[Diagram text: insertAccrualsFor(date)]*
  *[Diagram text: firePostingRules()]*
  *[Diagram text: postNewEntries(feeRule,]*
  *[Diagram text: assetClass)]*
  *[Diagram text: * postEntry(entry,]*
  *[Diagram text: assetClass)]*
  *[Diagram text: get(assetClass)]*
  *[Diagram text: ledgerName]*
  *[Diagram text: post(amount, ledgerName, ...)]*
  *[Diagram text: and repeat for]*
  *[Diagram text: interest Account]*
> **[Figure 11.11 — p. 216]** `(fig-11-11)`

The developers departed considerably from the details of the models presented in Analysis Patterns, yet they felt they had preserved the essence of the concepts. They were a little uncomfortable about involving the Asset in the selection of the Posting Rule. They went that way because the Asset had the knowledge of the nature of each Account (fee or interest), and was also the natural access point for the script. To have associated the rule object directly with the Account would have required a collaboration with the Asset object on each instantiation of the objects (each time the batch was run). Instead, they let the **Asset object look up the two relevant rules through their** SINGLETON access and pass them the appropriate Account. It seemed to make the code much more direct and so they made a pragmatic decision.

They both felt that conceptually it would have been better to associate Posting Rules only with Accounts, while keeping the Asset focused on its job of generating Accruals. They hoped that subsequent refactorings and deeper insight would bring them back to this and show them a way to make this clean division without loosing the obviousness of the code.

### Analysis Patterns Are Knowledge to Draw On

When you are lucky enough to have an analysis pattern, it hardly ever is the answer to your particular needs. Yet it provides valuable leads in your investigation. It provides cleanly abstracted vocabulary. It should provide guidance about implementation consequences that will save you pain down the road.

All this feeds into the dynamo of knowledge crunching and refactoring toward deeper insight and stimulates development. The result often resembles the form documented in the analysis pattern, but adapted to circumstances. Sometimes the result doesn’t even obviously relate to the analysis pattern itself, yet was stimulated by the insights from the pattern.

There is one kind of change you should avoid. When you use a term from a well known analysis pattern, take care to keep the basic concept it designates intact, however much the superficial form might change. There are two reasons for this. First, the pattern may embed understanding that will help you avoid problems. Second, and more important, your UBIQUITOUS LANGUAGE is enhanced when it includes terms that are widely understood or at least well explained. If your model definitions change through the natural evolution of the model, take the trouble to change the names too.

<!-- p. 217 -->

Quite a lot of object models have been written about, some specialized for one kind of application in one industry and some quite general. Most of them provide the seed of an idea, but only a few have captured the reasoning behind the choices and the consequences that follow, which are the most useful parts of an analysis pattern. More of these refined analysis patterns would be valuable, to help save us from reinventing the wheel again and again. I’d be surprised to ever see a comprehensive catalog. But industry- specific catalogs might arise. And some domains cross many applications and could be widely shared.

This kind of reapplication of organized knowledge is completely different from attempts to reuse code through frameworks or components, except that either could provide the seed of an idea that is not obvious. A model, even a generalized framework, is a complete working whole, while an analysis is a kit of model fragments. Analysis patterns focus on the most critical and difficult decisions and illuminate alternatives and choices. They anticipate down-stream consequences that are expensive if you have to discover them for yourself.
