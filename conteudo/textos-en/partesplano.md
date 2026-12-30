# ideia
## A plan is a queue of bets
The approved design says what will exist. The plan says in what order to find out whether it was right. That second sentence looks odd, because the custom is to treat a plan as a list of work: do this, then that, deliver on such a day. The list of work answers "what is left?". It does not answer "what might still be wrong?", and that is the question that decides whether nine weeks were well spent.

::: definicao Part, assumption and proof (working definitions for this lesson)
A **part** is a piece of the design that, once finished, changes something someone can observe. An **assumption** is a statement about the world that the plan treats as true without having checked, and that would change the plan if it were false. A **proof** is an observation agreed beforehand, which could go wrong, and whose result says whether the part did what it promised.
:::

"Proof" does not have its mathematical meaning here. No test bus demonstrates that every bus will work. What it does is give the world a chance to disagree. A proof that could not fail tells you nothing.

## Testing the program does not test the assumption
Why separate part and assumption? Because they fail along different paths, and nearly all the testing effort goes down the wrong one.

Pamela Zave and Michael Jackson gave this separation a form that fits on one line. Call $R$ what we want to happen in the world, the requirements. Call $S$ the specification, what the machine will do. Call $K$ the domain knowledge, that is, what is true of the world with or without the machine. The project is right when [@zave1997, p. 20 of the manuscript]
$$ S, K \vdash R $$
The symbol reads "from which follows". The machine alone does not guarantee the result. It guarantees it **together with** what is known of the world.

Take the formula to the Blue Ridge station. $R$ is "the passenger leaves the window with credit on the card". $S$ is "on receiving the amount, the system sends the credit to the till". $K$ is "the till accepts credit sent by another system". The team can test $S$ for a month, with a simulator and everything green. If $K$ is false, $R$ does not happen.

::: teorema Testing only the machine is not enough
Suppose $R$ depends on $K$: there is a possible situation in which $S$ holds, $K$ does not, and $R$ does not. Then no quantity of tests that check only $S$ guarantees $R$.
:::

::: demonstracao
A test that checks only $S$ gives the same result in any situation in which $S$ holds. Consider the situation in the statement, in which $S$ holds and $K$ does not. All those tests pass in it. And $R$ is false. So "all the tests passed" is compatible with "the result does not happen".
:::

The demonstration is short on purpose. It says why a competent team, with exemplary test coverage, can be taken by surprise: the failures were in $K$, which no automated test ever visited. **To test $K$, you have to leave the building.** Someone goes to the window, phones the owner of the till, reads the contract, measures on a bus that sways.

Zave and Jackson add a useful grammatical difference. Sentences about the world as it is are in the indicative mood: "the till accepts". Sentences about what we want are in the optative mood: "the passenger should leave with credit" [@zave1997, p. 7 of the manuscript]. A plan becomes dangerous when a wish is written in the indicative. "The stations have a stable network" may be a fact or a hope, and the sentence gives no warning.

## An idea born in war plans
In 1993, RAND published a method called **assumption-based planning**, created for the United States Army by James Dewar and colleagues. The starting point is an inversion. Instead of predicting the future and planning for it, begin with what can be known: the assumptions on which the current plan rests [@dewar2002, p. xi].

The report defines five steps [@dewar2002, p. xii-xiii]:

| step | what you do | at the station |
|---|---|---|
| important assumptions | an assumption is important if negating it would change the plan | "the till accepts integration" |
| vulnerability | which plausible event, within the time frame, would make it false? | the owner of the till refuses or charges a lot |
| signposts | a fact or threshold warning that it is becoming fragile | ten days with no reply to the request for a test |
| shaping actions | what to do so that it stays true | include integration in the renewal of the contract |
| hedging actions | what to do from now on in case it fails | negotiate top-ups at the depot |

Two details of the original text deserve more attention than they get. The first: it is rare for an organisation to have its assumptions written down, and the most dangerous are the judgements that have **hardened into facts** in everyone's thinking [@dewar2002, p. xii and 13]. The second: the method serves mature plans better. The vaguer the plan, the less it reveals the assumptions that involve real trade-offs [@dewar2002, p. xiv]. That is one more reason for this lesson to come after [aula:docdesenho].

The authors themselves say that nothing done in the short term proves that a planning method works, unless there is a parallel plan to compare it with [@dewar2002, p. xv]. Keep hold of that frankness. There are now experiments with a comparison group, in another field, and the part "Line by line" brings them in.

In software, the best-known neighbouring idea is to let **risk** drive each turn of the work, and not the sequence of documents. This lesson's version is more modest: it asks only that the first thing built be the one that teaches most.

## Where you cut decides what you learn
Anyone can divide a design. Dividing it well is another story. The same Blue Ridge design can be cut in four ways.

| cut | first part | what it proves |
|---|---|---|
| by layer | create the database | that the database exists |
| by team | "the website team's part" | that the team worked |
| by use case | a passenger pays for a journey | that a whole path works |
| by uncertainty | one top-up at window 4 | whether the plan survives |

The first two divide the **work**. The last two divide the **risk**, each in its own way. The cut by use case crosses every layer with little in each, and reveals problems of fit. The cut by uncertainty goes straight to the point that can bring the plan down, even if the result is of no use to anyone.

Christoph Loch, Christian Terwiesch and Stefan Thomke showed, with a mathematical model, why the shape of the cut changes the sum of the tests. Their example is a door with two mechanisms: three options for closing and two for locking. If the mechanisms are independent, five tests cover everything: three plus two. If one interferes with the other, the combinations have to be tested: six, three times two [@loch2001, p. 16 of the working paper]. With five and six, the difference is small. With ten mechanisms of ten options, it is the difference between a hundred tests and ten billion. **Independent parts add proofs. Entangled parts multiply them.**

The technique for obtaining independent parts is old: each one hides a decision from the others. It is in [aula:ocultar]. What is new here is the reason. Besides making changes less painful, hiding decisions makes it cheaper to find out that you were wrong.

## The safe that clicks
It remains to explain why a proof at the end of **each** part is worth so much more than one proof at the end of everything. Herbert Simon has an image for this, which Loch and colleagues take up [@loch2001, p. 16 of the working paper].

A safe has ten dials, each with a hundred positions. Someone trying to open it blind faces $100^{10}$ combinations, and would need to examine on average half of them. Nobody lives long enough. Now suppose a defect: each dial clicks when it reaches the right position. Each can be set on its own, and never touched again. The average effort falls to ten times fifty: 500 attempts.

```svg alt="Two rows of ten dials. The top one has question marks and 100 to the power of 10 combinations. The bottom one has ticks and 500 attempts" legenda="The same safe, with the same person trying. What changes is knowing, at each dial, whether it is right."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="16" y="26" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">no click: one proof at the end</text><circle cx="32" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="32" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="69" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="69" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="106" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="106" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="143" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="143" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="180" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="180" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="217" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="217" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="254" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="254" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="291" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="291" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="328" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="328" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="365" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="365" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><text x="16" y="98" font-size="15" text-anchor="start" fill="#e6edf3">100 to the power of 10 combinations</text><text x="16" y="138" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">with a click: one proof per dial</text><circle cx="32" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M26 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="69" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M63 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="106" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M100 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="143" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M137 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="180" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M174 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="217" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M211 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="254" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M248 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="291" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M285 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="328" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M322 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="365" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M359 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><text x="16" y="210" font-size="15" text-anchor="start" fill="#e6edf3">on average, 500 attempts</text></svg>
```

The difference between the impossible and an afternoon's work does not lie in the strength or the intelligence of the person trying. It lies in the **click**. A project with no intermediate proofs is a silent safe. When the whole fails on the last day, nobody knows which of the ten decisions was wrong, and touching one may spoil another that was right.

The image also shows the condition. The click has to tell the truth about **that** dial, however the others stand. A proof of one part whose result changes when the neighbouring part changes is a false click. That is why the shape of the cut and the quality of the proof are the same subject seen from two sides.

## Neighbours
- **A task** is work. "Create tables" ends when the person stops. A part ends when someone observes the result.
- **A milestone** is a date with evidence for continuing or stopping. It is in [aula:marcos].
- **A risk** is what may go wrong. An assumption is its affirmative version. "The till may refuse" and "the till accepts" are the same subject, and the second form has an advantage: you can test it. The list that brings everything together is [aula:raid].
- **An estimate** says how much it costs. It is in [aula:estimativa]. The path that determines the deadline is in [aula:critico].
- **A prototype** answers a question and can be thrown away. A part stays.
- **A pilot** is a part already in use, with few people. It is a proof about the whole, and so it comes at the end, or close to it.

# imagine
## The bridge, the phone call and the tents
**Where it is right.** The phone call to the park rangers costs five minutes and decides whether the trip exists. The tents cost an afternoon and decide nothing. The story shows that the value of a step lies in what it can change, and not in its size.

**Where it misleads.** The bridge is there or it is not, and the rangers know. Most assumptions in a project have no such person. "Passengers will want to top up at the station" cannot be settled by phone. Besides, the bridge may be standing today and fall the day before. An assumption that has been checked has an expiry date.

**What it hides.** Someone in the group already knew about the bridge. Perhaps a person said, in the first conversation, "I think it came down with the rain", and nobody wrote it down, because everyone was excited about the tents. **Before testing, ask who already suspects.** It is the cheapest proof there is, and it depends on people being able to say so.

# preveja
## We look for the proof we expect to win
Give a team the task of "testing the station assumption". The honest prediction about what it will do is this: it will choose the most modern station, at the quiet hour, with the clerk who helped on the project. And it will work.

This is usually called confirmation bias. Joshua Klayman and Young-Won Ha examined the idea in 1987 and arrived at something finer. People follow a **positive test strategy**: they test cases in which they expect the property to appear, rather than cases in which they expect it to be missing. The authors show that this differs from wanting to confirm the belief, and that it can be a good strategy under many real conditions. It can also lead to systematic errors, depending on how the strategy and the task relate [@klayman1987].

The difference matters. Someone who hears "bias" concludes that the team is dishonest and orders everything to be tested the other way round. Someone who understands the strategy asks: **in this situation, where would the assumption fail first?** At the Blue Ridge station, testing at the modern window tells you only about modern windows. If 6 of the 8 stations use old equipment, the positive test examined precisely the cases in which the answer mattered least.

A practical rule sums it up: choose the test case **before** knowing which is most convenient, and choose it with the question "if it goes wrong somewhere, where will that be?".

## What nobody writes down
Chen Yang, Peng Liang, Paris Avgeriou and colleagues studied how 24 architects deal with assumptions in industry. They are made all the time. Neither the word nor the concept is in common use, and people on the same project understand different things by them. And an assumption changes in validity during the life of the system: one that held stops holding, or the reverse [@yang2017].

Why are they not written down? Part of the answer is in the definition. An assumption is what is treated as true. The person who makes it does not feel they are assuming: they feel they are describing. "The reader answers in 0.3 seconds" sounds like a specification. It becomes an assumption only when someone asks "who measured it?".

Ask a team for its list of assumptions, and you will get the ones that already worry it. The others appear with indirect questions:

1. **On whom does this depend, outside this room?** Each outside name hides at least one.
2. **What has to stay the same until launch?** A price, a law, a version, a person.
3. **Which number in this plan did nobody measure?** Look for the round ones.
4. **If this project failed, what would people say had been obvious?** That question has a method of its own in [aula:premortem].

The RAND report adds a delicate case: assumptions that everyone knows and nobody can say aloud. "The director will stay in the job until the end." "The chosen supplier is good." The method does not oblige you to publish them. It recommends that they be reviewed all the same, even if in private, and observes that a list made generously opens a channel for those who disagree [@dewar2002, p. 14-15].

## Seven good assumptions make a doubtful plan
A team reviews its seven assumptions. Each one looks solid: "a 90% chance of being true". The feeling left in the room is of a plan that is 90% safe. What is the chance that all seven hold together?

If there is no link between them, it is $0.9^7$, or 48%. **Worse than heads or tails.** With ten assumptions like these, 35%. The safety of each piece does not carry over to the whole.

And if there is a link? The assumptions in a plan are hardly ever independent. "The owner of the till accepts", "the contract allows it" and "the technician comes in August" may all depend on the mood of the same company. The sum changes, within limits that can be worked out.

::: teorema Between which values the chance of the whole lies
If each of $n$ assumptions is true with probability $1 - q$, the chance that all of them hold lies between $\max(0,\ 1 - nq)$ and $1 - q$.
:::

::: demonstracao
The whole holds only if the first assumption holds; so its chance does not exceed $1-q$. The whole fails if at least one fails, and the chance that at least one fails does not exceed the sum of the chances, $nq$. Therefore the whole holds with a chance of at least $1 - nq$, and never less than zero.
:::

With seven assumptions at 90%, the chance lies between 30% and 90%. The ceiling is reached when all of them fall or stand together, because they depend on the same cause. The curious thing is that the ceiling brings the best news for a planner: if everything depends on one company, **one** test with it informs you about all seven. Group the assumptions by common cause before putting them in order. Twenty doubts may be three conversations.

## Dividing changes the estimate, and not always upwards
A common piece of advice says that breaking a task into pieces makes the estimate more realistic, because it brings back what was forgotten. Constantinos Hadjichristidis, Barbara Summers and Kevin Thomas tested the idea in three studies. Mentioning the components before estimating may **raise, lower or not change** the estimated duration. Unusual, long pieces pull it up. Unusual, short ones pull it down. Typical pieces, which the person already had in mind, change nothing [@hadjichristidis2014].

The consequence is practical and little known. If the plan details the fifteen small tasks the team knows well and sums up "integration with the till" in one line, the detail makes the plan **more optimistic**. When you divide, start with what is strange and slow.

These are simulated tasks, with people estimating time, and not software projects. Why plans run late even when they are well divided is in [aula:atraso].

## The typical overrun does not exist
"Let us allow a 20% margin" assumes that overruns spread around an average. Bent Flyvbjerg, Alexander Budzier and colleagues gathered data on 5,392 technology projects finished between 2002 and 2014, in more than 66 countries. Many stayed close to budget: the commonest value and the middle one are near zero. But the tail is heavy, with extreme cases far more frequent than a normal curve would predict. They conclude that the **average** overrun does not exist, in the sense that the sum of the average never settles [@flyvbjerg2022, p. 607, 615 and 631].

The explanation they offer matters to anyone who divides. The components of a system depend on one another, and a problem in one can set off problems in its neighbours, like fire passing from tree to tree. In simulation, the mechanism reproduces the tail. The authors warn that it was not tested with data on real components [@flyvbjerg2022, p. 607 and 633].

The reading for a plan is direct, and it is ours. A margin protects against ordinary delay. Against the fire, what protects is the **firebreak**: parts that can fail alone, and a proof of the most dangerous part before there is a forest around it.

# rodar
## The best order is not "riskiest first"
The first pass put the station in front because it had the most fragile assumption. The choice was right, and the full reason is another. It is worth doing the sum, because the rule "risk first", followed to the letter, sometimes tells you to do the wrong thing.

Suppose each part $i$ costs $c_i$ weeks and its assumption is false with probability $q_i$, with no link to the others. The team does one part at a time and stops at the first one that fails. Which order spends the fewest weeks, on average, until finishing or stopping?

::: teorema The order that spends least
The average cost is lowest when the parts are done in increasing order of the index
$$ \frac{c_i}{q_i}. $$
:::

::: demonstracao
Compare two orders that are equal in everything except two neighbouring parts, $a$ and $b$. Let $P$ be the chance of reaching them, which is the same in both cases. With $a$ first, the two cost on average $P\,[c_a + (1-q_a)\,c_b]$. With $b$ first, $P\,[c_b + (1-q_b)\,c_a]$. What comes after happens only if both succeed, with a chance of $P(1-q_a)(1-q_b)$ in either order, and what comes before does not change. The difference between the first and the second is $P\,(q_b\,c_a - q_a\,c_b)$. It is negative when $c_a/q_a < c_b/q_b$. So, whenever a part with a larger index comes right before one with a smaller index, swapping the two lowers the cost. Repeating the swaps leads to increasing order, and no order is better than it.
:::

The result is a classic in the theory of sequential testing, which also serves medical diagnosis, search and the inspection of components. Tonguç Ünlüyurt's recent review presents it as the simplest solved case of the problem [@unluyurt2025, p. 7], and the dissertation by Gürkan Işık, supervised by him, deals with cases in which the parts combine in more complicated ways [@isik2013].

The index is a price: how many weeks are spent for each unit of chance of finding a mistake. **Buy the cheapest information first.** With three parts there are six possible orders, and you can work each one out on paper.

First case, with a station part of 3 weeks:

| part | weeks | chance that the assumption is false | index |
|---|---|---|---|
| station | 3 | 40% | 3 ÷ 0.4 = 7.5 |
| turnstile | 2 | 10% | 2 ÷ 0.1 = 20 |
| website | 4 | 10% | 4 ÷ 0.1 = 40 |

In order of the index, the station comes first and always costs 3 weeks. The turnstile happens only if the station succeeds, with a chance of 0.6. The website happens only if both do, with a chance of 0.6 × 0.9 = 0.54. The average is 3 + 0.6 × 2 + 0.54 × 4 = 3 + 1.2 + 2.16 = **6.36 weeks**.

Second case: the station now costs 12 weeks, and the doubt about the turnstile rises to 20%. The indices become 2 ÷ 0.2 = 10 for the turnstile, 12 ÷ 0.4 = 30 for the station and 40 for the website. The same sum, for some orders in the two cases:

| case | order | weeks spent, on average |
|---|---|---|
| station takes 3 weeks | station, turnstile, website (the best) | 6.36 |
| station takes 3 weeks | website, turnstile, station (the worst) | 8.23 |
| station takes 12 weeks | turnstile, station, website (the best) | 13.52 |
| station takes 12 weeks | station, turnstile, website (riskiest first) | 15.12 |
| station takes 12 weeks | website, station, turnstile (the worst) | 15.88 |

In the first case, the station has the smallest index and goes in front. In the second, the station assumption is still the **most fragile**, at 40%, and yet the turnstile now comes first: it costs little and reveals something. If the rule were "riskiest first", the team would spend twelve weeks before finding out something that two weeks could already show.

The probabilities are invented, and your team's will be too. No harm done. For ordering, only the comparison of ratios matters. Someone who does not dare say "40%" can say "the station is about four times more doubtful than the website", and that is enough.

::: limite What the model assumes
That failures are independent, that one part is done at a time, that a failure ends the plan and that the parts can be done in any order. If the website needs the turnstile, the free order ends, and the method becomes "among those that can already start, choose the group that buys the cheapest information". And the model ignores the value of delivering something early, which comes back further on.
:::

## What it is worth to know beforehand
One question comes before all of these: is it worth testing? Testing means buying information, and there is a ceiling on the price.

Think of the station. If the assumption is true, going ahead yields the equivalent of 20 weeks of work saved a year. If it is false, going ahead loses 9. The alternative, top-ups at the depot, yields 8 for certain. The numbers are invented.

With a 40% chance of being false, going ahead without knowing is worth on average $0.6 \times 20 - 0.4 \times 9 = 8.4$. That is a little better than the depot's 8, and without a test the team would go ahead. Now suppose it can know beforehand, for certain. In 60% of cases it goes ahead and gains 20. In 40%, it chooses the depot and gains 8. The average is $0.6 \times 20 + 0.4 \times 8 = 15.2$. The difference, $15.2 - 8.4 = 6.8$ weeks, is the most it makes sense to pay for any test of this assumption.

Repeat with a 2% chance of being false. Going ahead is worth $19.42$; knowing beforehand, $19.76$. The ceiling falls to 0.34 weeks, less than two days.

The sum shows three things that intuition mixes up. **The value of knowing does not depend on how important the assumption is, but on how much the answer would change what you do.** A huge and almost certain assumption does not deserve a test. Nor does an even doubt between two options that yield the same. And whoever has no alternative gains nothing by knowing: without the depot, the team would find out about the failure and have nothing to do with it. **Before testing, have a plan B. That is what gives the test its value.**

## The cheap test in front of the expensive part
The repair in the first pass put two days of conversation before the three weeks. When does that pay?

A test costs $t$. If the assumption is false, it finds out with probability $d$. If it is true, it does no harm. The part costs $c$, and the assumption is false with probability $q$. Without the test, you spend $c$ and only then know. With the test, you always spend $t$, and you save $c$ when the assumption is false **and** the test notices.

$$ \text{it pays when} \quad t < q\,d\,c $$

At the station, with $q = 0.4$, $d = 0.8$ and $c = 3$ weeks, the right-hand side gives almost a week. The conversation costs 0.4. It pays comfortably. If the assumption had a 5% chance of being false, the right-hand side would fall to 0.12 weeks, a little over half a day, and the same conversation would no longer pay.

The formula teaches you to bargain with time. Nobody needs a perfect test. **A test that catches 80% of cases and costs two days beats one that catches 99% and costs three weeks**, because the second *is* the part itself. And a test with $d$ close to zero, of the "we asked the salesperson whether it works" kind, is not worth even an hour, however cheap.

```svg alt="Three points: ask the salesperson, one hour and 10%; a test call, two days and 80%; build the whole part, three weeks and 99%" legenda="The higher the point, the more often the test notices a false assumption. The green dot buys almost all the information for a fraction of the price. Invented values."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M40 24V204H386" fill="none" stroke="#94a3b8" stroke-width="2.5"/><circle cx="56" cy="188" r="9" fill="#fb8b8b"/><circle cx="110" cy="80" r="9" fill="#34d399"/><circle cx="378" cy="51" r="9" fill="#6aaeff"/><text x="70" y="193" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">ask the salesperson</text><text x="126" y="75" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">a test call</text><text x="126" y="95" font-size="15" text-anchor="start" fill="#b9c5d2">2 days, and the plan can change</text><text x="362" y="53" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">build the whole part</text><text x="34" y="54" font-size="15" text-anchor="end" fill="#a9b7c6">99%</text><text x="34" y="85" font-size="15" text-anchor="end" fill="#a9b7c6">80%</text><text x="34" y="194" font-size="15" text-anchor="end" fill="#a9b7c6">10%</text><text x="56" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">1 hour</text><text x="112" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">2 days</text><text x="376" y="224" font-size="15" text-anchor="end" fill="#a9b7c6">3 weeks</text><text x="210" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">cost of the test</text></svg>
```

## One at a time or all together
The sum above did one part at a time so as to learn from each result. The calendar complains. If there are three teams, why not test the three assumptions at once?

Loch, Terwiesch and Thomke studied the trade-off. Testing in sequence saves tests, because the result of one may make the others unnecessary. Testing in parallel saves time and pays for tests that would not have been needed. The ideal mix depends on the ratio between the two costs: an **expensive** test calls for sequence, a **slow** test calls for parallel [@loch2001].

| the test is | cheap | expensive |
|---|---|---|
| fast | do it now, in any order | one at a time, starting with the smallest index |
| slow | all together, today | start the slow ones together and postpone the building |

The bottom left corner is the most forgotten. Asking for a legal opinion, ordering a test component, booking a conversation with the owner of the till: they cost almost nothing and take weeks. **On the first day, set off everything that is slow and cheap**, including for the parts that will come only at the end.

There is a price hidden in the parallel. The Blue Ridge pilot starts when the station **and** the website are ready. If each meets its deadline with probability 0.8, with no link between them, both meet it together with probability 0.64. With three fronts, 0.51. The meeting point runs later than any one of the parts. Protecting the deadline at that point is the subject of [aula:critico].

## When the part that pleases should come first
The board asked to start with the website. The lesson showed the price: four more weeks on the bill for the discovery, from 5 to 9. Showing the price is different from saying that the request is nonsense.

Three reasons can justify a visible part in front.

- **It pays for the others.** If the online balance convinces the city to release the second instalment of the money, the most dangerous assumption in the plan was "there will be money", and the website is the test of it.
- **It yields while you wait.** A piece that already serves someone produces value every week. If the weekly benefit of the turnstile is large, delaying it has a cost, and the index has to allow for it.
- **It teaches people to work together.** A small, safe first part reveals how the team releases, tests and talks. It is a proof about the team itself.

What does not count is the fourth reason, "so there is something to show", without saying to whom and what for. The board's request almost always hides an assumption nobody wrote down: **someone up there is losing patience**. Ask. If it is true, it is the most important assumption in the plan and deserves first place.

# linhas
## The name of a part has someone in it
Lines 1, 3 and 5 start with a verb and a place: charge at the turnstile, top up at the station, show online. Swap them for "charging module", "station integration" and "balance screen", and the plan still looks the same. What has gone is the test the name was doing on its own.

A good name for a part answers three questions: **who** does **what** and **what changes** for that person. "Mrs Cida tops up ten pounds at window 4 and the card works at the next turnstile." It came out long, and it serves as a script for the proof. If there is no person in the sentence, be suspicious: either it is a task, or the person has been forgotten.

There is an honest exception. Some parts only protect: a backup, an audit record, a way back to the previous version. The person in them appears on the bad day. "Chris deletes the test database at 10.00 and the service is back at 10.20 with every balance" is a part, with someone in it.

## From document to parts, a path in six steps
How do you leave an approved design and arrive at a list like the Blue Ridge one? The guide below uses the museum from the previous lesson, which wants to sell timed tickets.

1. **Underline the verbs of the result.** "A wait below 15 minutes on Saturdays." The whole plan serves that sentence, and it will be the last proof.
2. **Tell one whole story, the smallest possible.** Someone buys on the website a ticket for 2 p.m. and goes in at 2 p.m. That story is the candidate for the skeleton.
3. **Mark where the story depends on something nobody has verified.** "The door staff can use a screen with a queue in front of them." "The 10 places set aside are enough when the network drops." "People who buy at the door accept choosing a time."
4. **Give each mark an index**, even a rough one: how much it costs to check, how doubtful it is.
5. **Fatten the story in slices.** After the simple purchase comes the purchase at the door, then the school group, then the network failure. Each slice adds a case and ends in a proof.
6. **Read the list backwards.** If the money runs out at the third part, is what exists of use to anyone? If not, change the order.

The sixth step is cheap insurance. A plan in which any stopping point leaves something useful survives a change of government, a budget cut or a new boss far better than one that is worth something only when complete.

Notice what was left for the plan and was not in the design. The document said "a single schedule". It did not say that **acceptance by the people at the door** was an assumption. Turning a design into a plan reveals assumptions the design had no way of seeing, and some of them send you back to change it. When that happens, the road is [aula:versaodesign].

## Anatomy of a proof
Lines 2, 4 and 6 are short and look sufficient. Compare them with what gets written in real plans.

| weak proof | why it does not prove | a proof that holds |
|---|---|---|
| "integration complete" | nobody can disagree | a 10-pound top-up at window 4, seen by someone from outside the team |
| "tests passing" | it tests the machine, not the world | the same top-up at an old station, at rush hour |
| "80% done" | there is no such thing as 80% of a top-up | 3 of 5 stations top up; the other 2 have a date |
| "users liked it" | liking was not in the goal | 40 of 50 people top up without help at the first attempt |
| "no incidents" | there may have been no use | 1,000 charges in a week, a till difference below 5 pounds |

Six elements separate the two outer columns:

1. **An observable action.** Someone does something, and someone else sees it.
2. **The real place**, or the closest to it that you can afford. Blue Ridge tested the reader on a bus, not on the bench, because buses sway.
3. **A limit with a number.** Written beforehand. "Fast" agreed after the test is always fast.
4. **How many times.** One top-up shows it is possible. A thousand show it is reliable. They prove different things, and the plan has to say which it means.
5. **Who checks.** Someone who loses nothing if the answer is no.
6. **What will be done with each result.** If it passes, what; if it fails, what.

The sixth is what turns a demonstration into a proof. **If both results lead to the same action, do not run the test.** It will only delay what is already decided.

It is worth noting a link between the fourth element and the assumption. If no failure appears in $n$ independent attempts, a failure rate close to $3/n$ is still compatible with the data, at 95% confidence. A quick sum: the chance of zero failures is $(1-f)^n$; set to 5%, it gives $f \approx 3/n$, because the natural logarithm of 0.05 is close to $-3$. Ten top-ups without an error are compatible with a failure rate of up to some 26%, by the exact sum. Whoever promises one error in a thousand needs about three thousand.

## An assumption written so that it can fall
"The station till accepts integration" is a good first version. To work for you, it needs five more fields.

| field | example |
|---|---|
| statement, with a number and a limit | all 8 stations accept credit sent by another system within 10 seconds |
| where it came from | manufacturer's leaflet, 2023; nobody tested it |
| what falls if it is false | the whole of part 2; part 3 loses half its point |
| how to check, and at what cost | a test call to the equipment, 2 days, Rafa |
| a sign that it is becoming fragile | no reply from the owner of the till in 10 days |
| if it falls | top-ups at the depot and at three newsagents |

The second field yields most for each word written. "Manufacturer's leaflet" and "we measured it in March" are assumptions of very different strength, and in the prose of the plan both appear as "the station accepts".

The fourth and the last fields come from the RAND method, which separates actions to **shape** the future, raising the chance that the assumption holds, from **hedging** actions, which prepare for it not holding. The difference, in the report, is that hedging requires you to replan as though the assumption had already fallen. The text even recommends inventing a plausible world in which it failed and walking around in it [@dewar2002, p. xiii-xiv]. You can do it in fifteen minutes: "it is September, the owner of the till said no. What do we do on Monday?".

How many should you write down? The report jokes that there is no rule, and that two thousand is certainly too many [@dewar2002, p. 12]. For a small team, three to seven per plan is a reasonable guess by this lesson. The filter is the second step of the method: keep the ones that **may fall within the plan's time frame** and that **would change the plan** if they fell. "The city will go on existing" does not pass the first filter.

## Before asking another team to take the risk
Some assumptions ask for a large change in someone else's system. They deserve extra care: proof that there is no smaller way.

Suppose that, at Blue Ridge, a bench test had failed in January. The turnstile did not send the charge. The draft plan concluded: "replace the software in every turnstile in the fleet before part 3". The person who looks after the turnstiles is Breno. He reads it and answers: "I do not touch a turnstile that works".

Rafa hears resistance. Look at the interests. Rafa has a date and thinks he has lost too many weeks. Breno is the one who gets the call at 4.30 in the morning, when a bus cannot leave the depot. The benefit of the replacement would go to the project, and the risk to his team. The sentence is curt, and it makes sense.

Lucia asks three questions. "What message appeared on the bench?" Nobody wrote it down. "Does the manufacturer's manual require the new version?" It does not. "Did anyone repeat the test?" No. In one month, **a failure with no record became a legend, and the legend became a requirement**.

| route | in favour | against |
|---|---|---|
| replace them all now | one piece of work, and the doubt ends | the whole risk falls on people who gain nothing, for a reason nobody can explain |
| replace only on the pilot routes | less risk | still no idea whether the replacement was needed |
| repeat the test on a spare turnstile, with the manufacturer | shows whether there is a way without the replacement | a few more days, and it may fail again |

The choice was the third, with the second ready in case of failure. When the plan was approved, the result did not yet exist, and the plan says so. It is an honest way to approve: part 3 has two possible beginnings, and a date on which one of them dies.

The record of the test follows an order well known to people who repair programs. In a survey with 466 responses from people who develop or use Apache, Eclipse and Mozilla, most developers named as helpful the steps to repeat the defect, the trace of the error and the test cases. Those are also the hardest to supply for whoever reports it [@bettenburg2008]. So agree beforehand who takes notes. We read the abstract, and the study is about defects in open programs, not about requests between teams.

In the author's practice, a request for a large change carries five lines:

1. **What failed**, with the message copied, the date and the version.
2. **What the manufacturer requires**, with the page.
3. **What we tried without the change**, and what happened.
4. **What may go wrong on your side**, written by someone who knows your side.
5. **Who pays and who answers the phone** if it goes wrong before dawn.

Rafa asked Breno to write the fourth. It brought a line the project did not have: a stopped turnstile locks the front door. The test came to include the door. The plan records: "door risk pointed out by Breno". Giving credit here is telling the truth, and it also shows the rest of the workshop that pointing out a risk is not a way of holding people up.

**The price of the choice.** If the spare turnstile works, the test will look like lost time to anyone who sees only the date. If it fails, Breno will have to take the risk anyway. The difference is that he will know why, and will have helped to choose the day.

::: exercicio Talk to the person who said no
You need the network team to change a rule that affects the whole company. The answer was: "we do not do that". Write what you would say in the first conversation, in up to six sentences, and what you would bring in writing.
:::
::: solucao
One version: "I have come to understand before asking again. What breaks on your side if this rule changes? On ours, this is the failure, with the message and the time. We tried two ways without touching the rule, and here they are. Is there a third that we missed? If there is not, what would have to be true for you to accept a trial in one place only?" In writing, the five lines, with the fourth left blank for the network team to fill in.

**Marking, from 0 to 5.** Asks about the other side's risk before defending the date (2). Brings the failure with a record (1). Shows that smaller ways were tried (1). Accepts that the final answer may be no, and says to whom the decision would go up (1).
:::

**One step up.** A principal looks through the plan for every sentence of the kind "the other team must..." and asks for the proof of each. A director looks at the distribution: if the gain sits in one area and the risk in another, she shares the two out, with a common target, rota or budget. Without that, Breno's "no" is the only defence he has.

## A proof has an expiry date
The turnstile answered in 0.2 seconds in March. In August, the manufacturer updated the reader. The assumption is still marked "proved", with a green tick beside it, and no longer holds.

The study with 24 architects found exactly this: assumptions change in validity during the life of the system [@yang2017]. The RAND method has a piece for the problem, the **signpost**: an event or threshold that warns, without ambiguity, that the assumption has become more fragile [@dewar2002, p. xiii]. The difficulty lies in "without ambiguity". "The supplier has been acting strangely" is not a signpost. "Ten days without a reply" is.

Three habits keep proofs alive:

- **Put the date and the condition next to the result.** "0.2 s, on 12 March, a bus with 40 people, reader on version 3."
- **Leave the proof running, when you can.** One test charge a day, with an alarm above 0.3 seconds, turns an observation into a watch. The rule that tests itself is the subject of [aula:fitness].
- **Reread the list at every proof, and not only the item tested.** Two minutes: "what here has stopped being true since last time?".

An assumption that never returns to the conversation after being marked as certain is what RAND would call a judgement hardened into a fact. That is how it became dangerous the first time.

## A dependency has two sides, and each sees it in its own way
On the Blue Ridge list, the website depends on the turnstile. On paper it is an arrow. Between people it is something else.

Mayara de Barros Souza, in a doctoral thesis at the Federal University of Pernambuco, Brazil, studied two software teams with 32 interviews, documents and observation [@souza2026]. She distinguishes the person who **initiates** the dependency, because someone is waiting for their work, from the one who **receives** it, because they wait for the work of others. When both sides have the same perception, the work flows better. When only one sees the link, tensions arise. In one case, the person who had to approve all of a designer's tasks saw the relation in both directions; the designer saw only one [@souza2026, p. 79]. Low autonomy and high specialisation favour this blindness, according to the thesis's proposition [@souza2026, p. 81].

In one of the teams, those on the initiating side reported constant urgency, and those waiting with little work reported anxiety and distress. In the second team the urgency appeared and the distress did not [@souza2026, p. 81 and 96]. There are two cases, and the author treats the proposition as partly confirmed.

For the plan, this becomes three habits. Write each dependency with **two names**, the one who delivers and the one who waits. Ask both, separately, what day they agreed; different dates are common. And give the person waiting something that does not depend on the delivery, so that waiting does not turn into guilt. The subject has a lesson of its own in [aula:dependencia].

## The walking skeleton
Among all the possible cuts, one deserves to be considered for first place in almost every new project: the thinnest version that crosses the system from end to end. One card, one bus, one station, one person, one balance on the screen, all of it ugly and all of it connected.

It is not the riskiest part on any single item. It is the one that tests the assumption nobody lists: **the pieces fit together**. Parts proved alone may fail together, because each was checked with a different idea of what its neighbour would do. The model by Flyvbjerg and colleagues, in which a problem passes from component to component, describes what happens when that check is left to the end [@flyvbjerg2022, p. 607].

In the index sum, the skeleton usually has a medium $c$ and a high $q$, because the chance that **some** joint fails is large. With five joints, each with a 10% chance of a surprise, the chance of at least one is $1 - 0.9^5$, or 41%.

When should you not start with it? When there is an assumption that kills the project and can be tested in two days. The phone call comes before the skeleton.

## What Brazilian law knows about splitting
Brazilian public administration is obliged to think about the subject. The preliminary technical study has to bring the justifications **for splitting the contract or not**, and that item is among the five that cannot be missing [@lei14133, art. 18, § 1º, VIII, and § 2º]. Notice the "or not". The law does not order splitting. It orders an explanation.

For purchases, it says when splitting must be refused [@lei14133, art. 40, § 3º]:

- when economy of scale, the cost of managing several contracts or the advantage of the whole recommend a single supplier;
- when the object is a **single, integrated system**, and splitting it brings risk to the whole;
- when standardisation leads to an exclusive supplier.

For services, it orders weighing technical responsibility and the cost of several contracts against the advantages of splitting [@lei14133, art. 47, § 1º].

It is a good checklist outside government too. Splitting among five suppliers creates at least four borders that someone has to manage, and the question "whose fault is it when the whole does not work?" needs an answer before the contract. In real public procurement, interpretation belongs to legal advisers and the oversight bodies.

## Stopping is a planned result
The proof failed. The plan must already have said what happens. There are four ways out, and the choice is more honest if the criteria were written in week zero.

| result | when | example |
|---|---|---|
| carry on | the proof passed | the turnstile answers in 0.2 s |
| adjust | it failed narrowly, and the repair fits the timetable | it answered in 0.4 s; change the aerial |
| turn | the assumption fell, and there is another path | top-ups at the depot |
| end | the assumption fell, and nothing replaces it | with nowhere to top up, there is no card |

The fourth row is the one nobody writes. Without it, "end" appears only as a personal failure, and people will go to great lengths not to see the result. Note also what has already been spent and **does not enter the decision**: the past weeks are paid for in all four cases.

## What changes when you test on purpose
Is there proof that treating a plan as a set of hypotheses works? There is the best evidence this lesson found, and it comes from young companies.

Arnaldo Camuffo and colleagues brought together four randomised trials, in Milan, Turin and London, with 759 firms. Both groups had the same number of classes, with the same teachers and the same subjects. One of them also learned to act like a scientist: to formulate the problem, declare hypotheses, design tests that could deny them and assess the result [@camuffo2024, p. 7-9]. Afterwards, what happened?

| result | effect of the training |
|---|---|
| ending the idea | 9.8 percentage points more (p = 0.001) |
| when they ended it | about 2.7 weeks sooner (p = 0.009) |
| radical changes of course | no clear linear effect; more firms with one or a few, fewer with none or many |
| cumulative revenue | about 7 thousand euros more (p = 0.030) |

The numbers are from the paper [@camuffo2024, p. 12-17]. The first is the most instructive: **people who test properly give up more, and sooner.** The authors read this as money and time saved on ideas with no future.

Cautions. Many firms had no revenue at all, a few had a lot, and in each separate trial the effect on revenue is uncertain. The teachers knew which group was which. These are new firms, not projects inside an organisation, where giving up has another price.

A further study complicates things usefully. Elena Novelli and Chiara Spina examined 261 firms and saw that the effect depends on the stage. Those that already had a business model drawn up used the method to refine choices and did better. Those still at the beginning came to question the foundations, ended up with **more** uncertainty and had worse economic results in the short run than the comparison group [@novelli2024, p. 15 and 17-18]. Testing too early, when you do not yet know what you are testing, yields doubt. It is RAND's observation again, made thirty years earlier: the method serves mature plans better.

# quebre
## Phoenix: the proof cancelled because it was going to fail
Starting with what pleases postpones the discovery. There is a more serious way of going wrong: scheduling the proof, noticing that it will go badly and cancelling it. The best documented case we found is the payroll system of the government of Canada, called Phoenix.

The plan was born in 2009: replace a forty-year-old system that paid 290,000 people in 101 bodies. The budget was 310 million Canadian dollars, half of it for the software, and the promised saving, 70 million a year. It went live in February and April 2016. A year later there were 494,500 outstanding pay requests, and the errors added up to 520 million in overpayments and underpayments [@pacp2018]. Behind each request, someone with rent to pay.

What follows comes from the report of the House of Commons public accounts committee, which rests on the federal audit [@pacp2018]. Read it like someone looking for assumptions.

| assumption in the plan | what was known before launch | what was done |
|---|---|---|
| it fits in 155 million | in 2012, the supplier estimated 274 million | functions were cut, without re-examining the promised benefits |
| it has what is needed to pay | of the 111 functions examined by the audit, 30 were left out or postponed | the launch went ahead |
| the functions work | of the remaining 81, 20% failed the test | they were not retested |
| each adviser will go from 200 to 400 files | in July 2015, they were handling about 150 | the target was kept |
| the bodies are ready | independent consultants recommended starting with a few, with both systems in parallel | the report was not considered |

A row is missing from the middle of the table. The plan **had** a proof of the whole: a pilot with a single department, in which the old system would go on paying. In June 2015 the pilot was cancelled, because of major defects in critical functions, because of instability and because there was no time to reschedule it without delaying the launch. It was decided that, rather than delay, there would be no pilot.

```svg alt="Phoenix timeline: 2009 plan; 2012 estimate of 274 million; June 2015 pilot cancelled; July 2015 productivity of 150; February 2016 warning ignored; June 2017 pending requests" legenda="From top to bottom. Between the plan and the harm there were four moments when an assumption had already fallen and could have changed the order."
<svg viewBox="0 0 400 372" font-family="system-ui"><rect width="400" height="372" fill="#0f1419"/><path d="M92 26V340" stroke="#64748b" stroke-width="3"/><circle cx="92" cy="30" r="8" fill="#6aaeff"/><text x="76" y="35" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">2009</text><text x="110" y="31" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">the plan</text><text x="110" y="51" font-size="15" text-anchor="start" fill="#b9c5d2">savings of 70 million a year</text><circle cx="92" cy="88" r="8" fill="#facc15"/><text x="76" y="93" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">2012</text><text x="110" y="89" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">estimate: 274 million</text><text x="110" y="109" font-size="15" text-anchor="start" fill="#b9c5d2">budget: 155; functions are cut</text><circle cx="92" cy="146" r="8" fill="#facc15"/><text x="76" y="151" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">06/2015</text><text x="110" y="147" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">pilot cancelled</text><text x="110" y="167" font-size="15" text-anchor="start" fill="#b9c5d2">too many defects to test</text><circle cx="92" cy="204" r="8" fill="#facc15"/><text x="76" y="209" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">07/2015</text><text x="110" y="205" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">150 files per person</text><text x="110" y="225" font-size="15" text-anchor="start" fill="#b9c5d2">the plan relied on 400</text><circle cx="92" cy="262" r="8" fill="#facc15"/><text x="76" y="267" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">02/2016</text><text x="110" y="263" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">warning: start with a few</text><text x="110" y="283" font-size="15" text-anchor="start" fill="#b9c5d2">the report is not considered</text><circle cx="92" cy="320" r="8" fill="#fb8b8b"/><text x="76" y="325" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">06/2017</text><text x="110" y="321" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">494,500 requests pending</text><text x="110" y="341" font-size="15" text-anchor="start" fill="#b9c5d2">520 million in errors</text></svg>
```

Think of what that cancellation did to the information. A pilot that cannot take place because there are too many defects **has already given its result**. The proof failed before it began. Instead of being counted as a failure, it was counted as a task taken off the timetable. The plan became shorter, and the assumption stayed intact.

The case has a second lesson, about who checks. There was a readiness review. The project's executives had authority over the reviewers, took part in writing the interview questions and approved the list of people to be heard. The list had only people from the project itself. **It is possible to carry out a whole proof without anyone outside the room knowing anything.**

::: limite What cannot be concluded
Would a pilot have prevented the disaster? It would probably have shown it in time. It is honest to say that we do not know what would have been done with the result, since other warnings were ignored. The report is a parliament's, resting on an audit, and describes management failures; we have not heard here each person's version. And the scale is rare: few teams pay 290,000 salaries.
:::

## The proof that passed and should not have
There is an error opposite to that of Phoenix. The proof is carried out, passes, and was wrong. Three paths lead there, and all three are common.

**The limit changed after the result.** The agreement was 0.3 seconds. It came out at 0.45. Someone points out that the passenger does not even notice, and everyone agrees. They may be right. But now the proof tells you nothing, because any number would have been accepted. If the limit was wrong, correct it, record why and **repeat the test**. Changing the ruler and keeping the measurement is choosing the result.

**They proved a version that will not exist.** The pilot worked with two people from the team standing next to the window, sorting everything out on the spot. When they leave, the condition that made it work leaves with them. Count the help as part of the result: "passed, with 11 interventions in 50 top-ups".

**They counted only the successes.** "We did fifty top-ups" does not say that there were sixty attempts. Record how many people gave up before finishing, because giving up produces no error in the system, and nobody sees it on the dashboard.

The remedy for all three fits in one sentence written beforehand: action, place, limit, quantity, who checks and what will be done. Science reached the same solution for a similar problem, and the previous lesson, [aula:docdesenho], tells how.

## Pix: the same question, with another answer
Four years later, the Central Bank of Brazil had to connect many institutions to an instant payment system, Pix, that could not stop. The design of its entry is in the rules, with dates [@bcb217, p. 12 and 38-40].

1. **First of all, each institution proves its own part.** Only those approved in the registration and certification stages by 16 October 2020 take part in the launch.
2. **5 October: only the directory of keys.** The directory starts alone, in restricted operation. More than 25 million keys were registered in the first days [@bcbpix2023, p. 7].
3. **3 November: real payments, with few people paying.** Each institution chooses who can pay. The sample must reflect the profile of its customers, and the rules recommend including its own staff and people who also have an account elsewhere.
4. **16 November: everyone.**

Three choices deserve to be copied. **The proof takes place in the real environment**, with real money, at reduced hours. **The sample was designed to find problems**: people with accounts at two banks test the connection between them, which is where systems usually break. And **failure was foreseen**. The rules say what happens to those who have problems and do not solve them: compulsory participants enter full operation as soon as they have repaired them, and optional ones go back to certification from 1 December [@bcb217, p. 39]. The result "did not pass" had a written path.

| | Phoenix | Pix |
|---|---|---|
| proof of the whole before launch | planned and cancelled | planned and done |
| who took part in the proof | the project team | a sample of real customers |
| what happens to those who fail | nothing foreseen | a written rule |
| what the old system did meanwhile | gave way to the new one | transfers and cards carried on |

The last row is the most important and the least discussed. Pix **added** a means of payment; if it had failed in November, the country would have gone on paying its bills. Phoenix **replaced** one. When the new replaces the old, the protection is to keep both for a while. The comparison stops there: one case is told by those who audited it, and the other by those who did it. A management report by the Central Bank itself has an interest in telling a good story. The dates and the rules, being in a regulation, can be verified.

Choosing where the change begins and in which waves it advances is in [aula:primeirajornada] and [aula:ondas].

## Does delivering in parts work? What is known
The conviction that small, frequent parts work is almost unanimous. The evidence points the same way and is weaker than the conviction.

| study | what it looked at | what it found |
|---|---|---|
| Eisenhardt and Tabrizi, 1995 [@eisenhardt1995] | 72 product projects at computer companies | several iterations, a lot of testing and frequent milestones go with more speed; planning and rewarding deadlines do not |
| MacCormack and others, 2001 [@maccormack2001] | 29 internet software projects | early market feedback and investment in architecture go with better performance |
| Mohagheghi and Jørgensen, 2017 [@mohagheghi2017] | 35 projects in Norway's public sector | frequent delivery and flexible scope go with more success |
| Holgeid and Jørgensen, 2020 [@holgeid2020] | answers from 71 professionals in Norway about projects from 2016 to 2018 | flexible scope and frequent deliveries to production go with more perceived benefit |

Notice the verb. All the studies observe what **goes with** success. Nobody drew lots for which projects would deliver in parts or all at once. A competent team, a client who is present and a well understood problem produce frequent deliveries **and** good results, and frequent delivery may be partly a symptom. There is also the choice of who answers. The 71 people in the last study were attending a seminar on large-scale agile development, as the authors themselves warn [@holgeid2020, p. 53]. In the same survey, agile practices were rarer the larger the project: 76% in the small ones and 41% in the very large [@holgeid2020, p. 52]. In other words, the practice is missing precisely where the risk is greatest.

The second study brings a detail that corrects a common exaggeration. The flexible teams had invested **more** in architecture, not less. To change your mind cheaply, the parts have to be separate already.

The defensible position is this: dividing into parts with a proof has a good theoretical argument, coherent observational support in different settings and no experiment that we know of in software projects. The causal support comes from far away, from young companies.

## When the organisation learns to kill early: the laboratory that changed the order
The medicines industry lives this lesson's problem on a cruel scale. Most molecules fail, and the failure usually shows up at the end, after years of spending. The traditional order prepares everything with care, as though the molecule were going to succeed, and only then asks whether it works.

Eli Lilly created a small, independent unit, Chorus, with the mission of reaching **proof of concept** quickly and cheaply, the first sign that the molecule has an effect in people, leaving for later whatever matters only to the survivors. Those in charge report, in a ten-year review, substantial gains in time and cost compared with the traditional path [@owens2015].

It is the order of the index applied to laboratories: before perfecting the tablet factory, find out whether the tablet deserves a factory. Two reservations. The review was written by people who work in the unit, and we read only its abstract. And "killing early" has an error of its own, that of discarding a good idea because of a hurried test. The cost of that error appears in no report, because nobody sees the medicine that never existed. In your plans, ask on both sides: what does it cost to go on with something bad, and what does it cost to abandon something good?

## When dividing does harm
**The border falls in the wrong place.** If "charge" and "top up" share the rule for rounding the balance, separating the parts creates two versions of the rule. Each proof passes, and the balance does not add up. The sign is a part that has to ask another's permission every week.

**The fixed cost of each part is high.** If each release demands a day of approval and a weekend with people kept awake, twelve parts cost twelve weekends. Make releasing cheaper first. While it is expensive, larger parts are a sensible answer.

**The provisional part stays for ever.** The top-ups at the depot were a three-month detour. They worked, and nobody went back to the subject. Write, in the part itself, the condition that removes it.

**The hard parts are always left for later.** A plan in which the next step is never the dangerous one looks healthy for months: everything green, everything delivered. Look at the list of assumptions, and not at the list of deliveries. If none has changed state in a month, the plan is not learning.

## What if you do not know what you are assuming?
The whole method of this lesson starts from a list. Svenja Sommer and Christoph Loch studied the situation in which it cannot be made: **unforeseeable uncertainty**, when the team does not even know which factors matter. In that case, they say, there are two strategies. Learn by trial and error, adjusting the target to what turns up. Or run several paths at once and choose the best at the end. Their model compares the two according to the complexity of the project and the cost of each [@sommer2004].

The criticism hits home. A plan with seven written assumptions gives a feeling of control that may be false: the eighth is the one that brings it down. Two defences help. Set aside part of the time for **looking without a question**, such as spending a whole day at the station only observing. And treat the first surprise as information about the list, and not only about the item. If something nobody had written down has now happened, the next question is "what else, of the same family, did we not write down either?".

## Who pays for the proof
**The people in the pilot.** The bus route chosen for testing gets the defects first. If it is always the route of the neighbourhood that complains least, the risk is being shared out by each neighbourhood's power. Alternate, give notice, offer a way back to the old arrangement and pay for the trouble: a free journey on the day the turnstile fails.

**The people who can say the assumption is false.** The clerk at window 4 has known for two years that the till talks to nothing. She is not in the meeting. When the team "discovers" it in week 5, the credit goes to the method, and nobody mentions that someone already knew.

**Whoever proposes to end it.** In the trials with companies, giving up sooner counted as a good result. Inside an organisation, the person who ends a project may lose their team and their promotion. If giving up is punished, the proofs will be designed to pass. The rule that changes this is not technical: the board has to give thanks in public, by name, for the first part that ended in "no".

**Whoever waits for what they need most.** Putting the risk in front left the online balance for the end, and that was what passengers asked for most. It is a choice with a cost for real people. Tell them the date and the reason.

# agora
## The Blue Ridge plan, redone
**Top-up card. Plan, version 2.** Responsible: Rafa. Assumptions valid until: 30 September. Final result: in October, 60% of passengers on route 12 pay by card, and the till difference stays below 5 pounds a day.

**First day (slow and cheap).** Ask the owner of the till for a top-up test. Order two readers. Ask the legal team to read the stations' contract.

| order | part | assumption and origin | proof | if it fails |
|---|---|---|---|---|
| 0 | conversation and test call, 2 days | the till accepts credit from outside; 2023 leaflet | a credit of 1 pound appears on the till at window 4 | top-ups at the depot |
| 1 | one whole journey, 2 weeks | the pieces fit; nobody has tested it | Mrs Cida tops up, travels and sees the balance, on a working day | stop and redo the fit |
| 2 | top-ups at the 8 stations, 3 weeks | the old equipment works; we do not know | 50 top-ups at each of the 3 oldest, with no error | newsagents near the 3 |
| 3 | charging on route 12, 2 weeks | the reader answers in 0.3 s on a full bus; measured on the bench | 1,000 charges, 95% below 0.3 s | change the aerial; postpone the route |
| 4 | balance online, 3 weeks | people look at the balance before leaving; a guess | 200 look-ups in the first week | a text message |

**Warning signs.** The owner of the till has not replied in 10 days. More than 2 faulty readers in a month. The city postpones the renewal of route 12.

**We end it if** there is nowhere to top up within ten minutes' walk of the terminus. **Who decides:** Lucia, director of operations, within two days of each proof.

**Outside this plan.** A mobile app; the other 14 routes.

The numbers are invented. Notice that the proof of part 2 does not use the modern stations, that the "if it fails" column never says "solve it", and that the decision to end was written by people who like the project.

## One path, when the strands look alike
Route 12 worked. Lucia wants the card in the other five Blue Ridge depots the following year, and asks each manager for a plan. Five documents arrive. One has 40 rows. Another fits on a sticky note. A third says "80% done" without saying of what.

Rafa proposes replacing the five with a single path. Ivo, from the smallest depot, answers: "we have nine buses here. Your path will give me more work than the card". The manager of the big depot says the opposite: four steps do not describe what she has to do.

Both have a point. Ivo pays for steps he does not need. The manager fears that her difficulty will vanish into a table that is the same for everyone. Rafa wants to compare, and Lucia wants to know where to send help without ringing five people.

| Way out | In favour | Against |
|---|---|---|
| Five separate plans | Each one serves whoever wrote it | Nobody can compare, and the second depot learns nothing from the first |
| A ready-made method, bought in | It arrives complete | The team learns the method before fitting the first reader |
| One path with the same steps, and freedom over the size | Five situations fit on one sheet | A useless step here or there, and the conversation to excuse it |

The third one won. In the author's practice, the path is drawn **once**, and each step ends in something people can see.

| Step | Finished when |
|---|---|
| 1. Access | The team gets into the depot and the network without asking a favour |
| 2. Readers | Every bus charges a test card |
| 3. Top-ups | A passenger tops up at the most used place in the area |
| 4. Handover | The till closes for seven days with the difference below the limit, and the depot fixes a fault without ringing the project |

The agreement with Ivo is one line long: **the path is the same, the size is not**. When a step does not apply, it is marked that way, with the reason. "Step 3: does not apply, because the area already tops up at the central station." That is different from skipping it in silence. The big depot attaches its own list to step 2, and shows 60 buses where Ivo shows nine.

The top sheet fits on one page, with nine lines: recommendation; what is being asked, of whom and by when; what is in, what is out and what is for later; the path; the order of the depots and why; dependencies; what each person has already said they will do; whether the hours add up, and the ways out if they do not; risks. Whatever is for later is written down, and not built on the quiet.

At the top goes a sentence that changes how the page is read: **"Version 1. Good enough to start, and it will change. Review on 12 March."** It invites criticism early. It works only if the review happens on the day, and if somebody writes what changed and thanks to whom. A "version 1" that reaches December untouched was a contract in disguise.

Does repeating the same path pay? Bradley Staats and Francesca Gino examined two and a half years of records from a line that processed home loan applications in a Japanese bank. Within a single day, people who repeated the same task produced more. Over a number of days, it was **variety** that helped [@staats2012]. The finding supports the repeated path and warns of its limit: the same pair fitting readers in five depots in a row will tend to stop learning. Move someone to another step halfway through. We read the abstract, and those are short tasks, far from work that takes weeks.

**The price of the choice.** Ivo filled in a line that was no use to him. And the first depot moved slowly, because it was the one finding the faults in the path.

::: exercicio Your path in a few steps
Choose a piece of work that your team repeats in different places. Write up to five steps, each with a "finished when". Then write your answer to the person who says: "my case is different".
:::
::: solucao
To take an exhibition to four libraries: space measured (the floor plan has the sockets marked), transport (the boxes were checked on arrival), assembly (one visitor completes the route alone), open week (seven days with no piece out of place), return (the list comes back signed). To the colleague: "At which step is it different? If a step is no use, we write down why. If one is missing, perhaps the others are missing it too".

**Marking, from 0 to 5.** The steps end in something another person can see (2). The path accepts "does not apply" with a reason (1). The answer asks where the difference lies before defending the standard (1). There is a date to review the path (1).
:::

**One step up.** A principal protects real differences: if three depots excuse themselves from the same step, it is the path that is wrong, and not the depots. A director uses the sheet to send help to the step that is stuck. On the day she uses it to reward the fastest depot, the steps will start to finish on paper.

## What to do on Monday
1. **Choose a plan under way** and write, next to each item, "what someone will see when this ends". Items with no answer are tasks. Join them to the part they serve.
2. **Ask the question of the three names:** who, outside the team, can stop this plan alone? Each name is an assumption.
3. **Give the assumptions an index.** One column for the cost of checking, another for the doubt, from 1 to 5. Divide. Start with the smallest.
4. **Look for the two-day test** for the first in the queue. If there is none, ask the people who use the system today.
5. **Write the sentence for ending** before knowing the result.
6. **Set off whatever is slow and cheap.**
7. **At each proof, change the plan in writing**, even if only to say "nothing changed". Three "nothing changed" in a row call for harder proofs.

When **not** to do all this: repeated, familiar work of a few days, with a cheap way back. A plan of assumptions for changing a light bulb is theatre.

## Exercises
::: exercicio 1. Task, part or assumption?
Classify, and repair whatever is not a part: (a) "create the database"; (b) "a reader renews her loan by phone without talking to anyone"; (c) "the phone company accepts our volume of calls"; (d) "load tests"; (e) "80% of the register migrated".
:::

::: solucao
(a) A task. It becomes a part when it serves someone: "the reader sees her loans on the screen". (b) A part, with the proof built into its name. (c) An assumption. It lacks the number, the origin and who checks: "accepts 30 calls at once; company website; Bia phones on Tuesday". (d) A task that gets mistaken for a proof. Say what you want to know: "with 30 calls at the same time, renewal takes under 2 minutes". (e) A measure of progress. It may hide the problem, because the missing 20% are usually the strange records. Prefer "the 200 strangest records were migrated and checked by hand".
:::

::: exercicio 2. The right order
Four independent parts: A costs 6 weeks and its assumption has a 30% chance of being false; B, 1 week and 5%; C, 4 weeks and 50%; D, 2 weeks and 20%. (a) Put them in order. (b) Which is the riskiest, and what position did it take? (c) What changes if C depends on D?
:::

::: solucao
(a) Indexes: A, $6/0.3 = 20$; B, $1/0.05 = 20$; C, $4/0.5 = 8$; D, $2/0.2 = 10$. The order is C, D and then A and B in either order, because they tie.

(b) C is the most doubtful and came first. Here the popular rule was right. If C cost 12 weeks, its index would go to 24 and it would come last, with the same 50% doubt.

(c) C can no longer be first. Compare the pair D and C, treated as a block, with A and B. The block costs on average $2 + 0.8 \times 4 = 5.2$ weeks and fails with a chance of $1 - 0.8 \times 0.5 = 0.6$. Index 8.7, still the smallest. The order becomes D, C, A, B. The block trick holds for this case, in which one part pulls the other.
:::

::: exercicio 3. Is the test worth it?
A part costs 5 weeks. The assumption has a 20% chance of being false. There are three tests: asking the supplier (1 hour, notices 10% of false cases); a test call (3 days, notices 70%); a complete prototype (4 weeks, notices 98%). A week of 5 days of 8 hours. Which ones pay? Which would you do?
:::

::: solucao
Each test saves, on average, $q\,d\,c$. Asking: $0.2 \times 0.1 \times 5 = 0.1$ weeks, that is, 4 hours, for 1 hour. It pays. The test call: $0.2 \times 0.7 \times 5 = 0.7$ weeks, or 3.5 days, for 3 days. It pays narrowly. The prototype: $0.2 \times 0.98 \times 5 = 0.98$ weeks, for 4. It does not pay.

A mature choice looks at the combination. Ask first. If the supplier says "yes", that changes almost nothing, because they would say yes anyway, and the test call is still worth almost the same. If they say "no", you gained five weeks in an hour. And see whether the call can be made cheaper: at 1 day instead of 3, it stops being a tight decision.
:::

::: exercicio 4. A proof that does not prove
"We ran the pilot with 20 of the company's own staff, at head office, for a week. No complaints. We can release it to the 40 shops." Point out four flaws and rewrite the proof.
:::

::: solucao
The staff know the system and have reasons not to complain. Head office has a good network, and the shops perhaps not. A week does not include the end of a month. "No complaints" does not say how many uses there were: with 20 uses and no failure, there is still room for a failure rate of up to some 14%. A fifth is missing: nobody said what they would do if there were a complaint.

A better version: "two shops, chosen from those with the worst connection, use the system for five weeks, including one month-end closing, with the old process at hand. It passes if 95% of sales are recorded without help and the till closes with a difference below 10 pounds on every day. The audit team checks. If it does not pass, the other 38 shops wait, and the team goes back to the two."
:::

::: exercicio 5. Qualifying paper: the plan that cannot be late
**The case, fictional.** The state of Araripe is going to replace the system that pays 60,000 teachers. The contract for the old system ends on 31 December. It is 1 August. You have received:

1. The plan has four parts by layer: database, calculation, screens, integration with the paying bank. The pilot, in November, is the fifth.
2. Database and calculation are "95% done". Integration has not begun.
3. There are 212 payment rules. The team checked 60, the most used, and all of them matched the old system.
4. The payroll supervisor, 22 years in the job, wrote in June: "the rules for sick leave are not in any document". Nobody replied.
5. The old supplier agrees to extend for three months, at a price the secretary calls "absurd": 4 million.
6. The secretary announced the date on television.
7. In an internal test, one school's payroll ran in 40 minutes. There are 1,900 schools, and the window is 12 hours.

In up to one page, tell the secretary what to do in the next four weeks, which plan B to keep and what not to promise. More than one answer can be defended.
:::

::: solucao
**The assumptions in charge.** Item 7 is a sum. If the schools run one at a time, that is $1\,900 \times 40$ minutes, about 1,270 hours, more than a hundred times the window. They may run in parallel, or the time may not grow with the number of schools. Nobody knows, and the test costs days. Item 4 is the second: there are rules nobody wrote down, and the person who knows them has already given warning. Item 3 hides a positive test. The 60 most used are the ones most people have already checked; the remaining 152 are where leave, back pay and court orders live.

**The flaw in the plan.** Parts by layer leave the first real proof for November. "95% done" is not an observation. And the pilot, in fifth place, repeats the Phoenix arrangement: if time runs short, it will be the first cut.

**Four weeks.** (1) Days 1 to 3: run the payroll of 50 schools together and measure. (2) Week 1: sit down with the supervisor and write the rules for leave, with credit to her. (3) Weeks 1 to 4: one whole school, from the teacher's record to the file accepted by the paying bank, with an amount of 1 real. (4) At the same time, draw 30 of the 152 rules at random, weighted towards those involving illness and back pay. (5) Immediately, because it is slow and cheap: ask the supplier for the draft of the extension.

**Plan B.** One answer: sign the extension now. Four million divided by 60,000 people is about 67 per teacher, and a month of wrong salaries costs more than that in money, in lawsuits and in late rent. Another answer, also defensible: negotiate an **option**, with a smaller payment now for the right to extend until 30 September, and decide with the result of the four weeks. The second is better if the supplier accepts, and worse if the delay in signing makes the offer vanish. Whoever chooses has to say what they would do in each case. The contract has legal rules of its own: the legal team comes in on the first day.

**What not to promise.** The date for everyone. You can promise that nobody will go without a salary in January, because plan B guarantees it, and that on 1 September the secretary will have a fact, and not a percentage.

**Marking, from 0 to 10.** Doing the sum in item 7 and treating it as a doubt to test, not as a sentence (2). Bringing the supervisor to the centre, with recognition (2). Seeing the positive test in item 3 (1). Replacing the cut by layer with one whole school (1). Putting plan B in terms of who suffers, with a price per person (2). Separating what is promised from what is hoped (1). Giving a decision criterion with a date (1). Whoever recommends "working at weekends" gets no more than two.
:::

## A small study you can actually do
**Question.** Does asking a team for an index of cost and doubt, instead of a list of risks, change the order of the plan for the better?

**Method.** Gather 12 old plans, from finished projects, in which it is known which assumption fell and when. Delete the outcome. Thirty people receive three plans each and propose the order of the parts. Half first make a list of risks; half work out the index. Lots decide who does which.

**Measure.** The weeks the proposed order would have spent before discovering the assumption that did fall. Compare with the original order too.

**Threats.** Only the fall that happened is known; another might have come first. Anyone who remembers the project has to leave the sample. Thirty people show only large differences, and that must be written in the plan, published before collection.

**What would change practice.** If the list of risks does as well, use the list, which takes less work. If both lose to "ask three people who use the system", throw the index away and leave the building.

# lembrar
## How much to plan what you do not know
::: debate Written hypotheses or exploration
**In favour of writing assumptions and testing them in order.** Four trials with 759 firms show people giving up bad ideas sooner and, on average, with higher revenue [@camuffo2024]. The reasoning of the index says where to start. And a written assumption can be challenged by someone who knows more.

**In favour of exploring without a list.** When not even the factors are known, the list gives false security. Sommer and Loch propose learning by trial or keeping several paths in parallel [@sommer2004]. Novelli and Spina saw the method bring more uncertainty and worse results, in the short run, to those who had not yet defined the business [@novelli2024].

**When each side is right.** The question that separates the two is "can you say what would make you give up?". If you can, there are hypotheses: test them in order. If you cannot, there is no plan yet, and the work of the moment is to explore, with a small deadline and budget. Most software projects in existing organisations are in the first case for the technology and in the second for people's behaviour. This last sentence is the lesson's judgement.
:::

## Promising a date or a discovery
People who pay want a date. People who build can honestly promise only the next discovery. There is a possible agreement: promise firmly the **day of the next proof** and, with a range, the day of the final result. Each proof narrows the range. A board that receives, every three weeks, a fact and a smaller range usually stops asking for percentages. "Usually" is reported experience, not a measurement; we found no study that tests it. The conversation about ranges and commitments is in [aula:estimativa].

## What is open
::: aberto Does dividing into parts with a proof cause better projects?
**Question.** Studies in software show an association [@mohagheghi2017; @holgeid2020]. Does the effect exist when the same kind of team and of problem are compared?

**How to investigate.** An organisation with many small projects can draw lots for which receive a day of support to rewrite the plan in parts, assumptions and proofs. A year later, measure the weeks spent until the first assumption fell, and the benefit as judged by people who do not know about the draw. **Threat.** Teams talk, and the method spreads to the comparison group. **What would change the conclusion** is an equal gain in teams that received a day of support on another subject.
:::

::: aberto Who can put a number on doubt?
**Question.** The index needs the chance that an assumption is false. Do teams get the order of those chances right, even if they get the values wrong? The theory of sequential testing assumes known probabilities [@unluyurt2025, p. 3], and here they are guesses.

**How to investigate.** Record the chances beforehand, in dozens of projects, and check later how many assumptions in each band fell. **Threat.** An assumption declared doubtful receives more care and so falls less often. **What would change practice** is finding that people outside the team order them better than those inside.
:::

::: aberto Is ending early good for the people who work on the project?
**Question.** In the trials, ending counts as success for the firm [@camuffo2024, p. 6]. Inside organisations, what happens to the career, the health and the willingness to speak of those who end something?

**How to investigate.** Follow for two years people from projects ended early, ended late and completed, with interviews and career data, with consent. **Threat.** Those who came off badly may have left the company and the study. **What would change practice** is seeing that ending early costs the brave dearly: in that case, teaching the method without changing the reward would be asking for a sacrifice.
:::

## What to take from this lesson
**A plan is a queue of bets.** Write each part with the assumption it depends on and the proof that could bring it down.

**A green test on the machine proves nothing about the world.** To check an assumption, someone has to leave the building.

**Order by the price of information**, cost divided by doubt, and not only by the size of the risk. On the first day, set off whatever is slow and cheap.

**Have a plan B before the test.** Without it, the answer changes nothing.

**Write down when you will stop** while you still like the project.

**A proof cancelled because it was going to fail has already failed.** Count it as a result.

**Ask who already knows.** In most plans, someone knows about the fallen bridge and is waiting to be asked.
