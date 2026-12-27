# ideia
## What the official text says, and what almost everyone heard
The FinOps Foundation page on maturity describes three levels, crawl, walk and run, and makes three statements that tend to get lost along the way [@fofmaturidade]:

- the level applies per **capability**, and each one can be at a different point;
- an organisation's goal **should never be** to run in everything;
- moving up a level in a capability that already does what is expected of it may bring no benefit at all.

The example on the page is clear. A company that detects well the few cost spikes it has should invest in something else. Microsoft, which follows the same method, says something similar: the global level matters less than progress towards each goal [@msfinops].

What you hear in meetings is another story. "We are at level two, and this year's target is three." The sentence turns a vocabulary into a ladder. This lesson explains why the ladder is a poor picture, when it still helps and what to put in its place.

::: definicao Capability and level
A **capability** is something the organisation can do again, with a similar result, even when the person changes. Allocating cost is a capability. A report made by someone who has gone on holiday is not.
A **level** is a label in an order, given to a capability by comparison with a description. It says *before* and *after*. It does not say *how much*.
:::

## Three levels that measure four things at once
Read the official description of each level and separate what is mixed together in it [@fofmaturidade]:

| What varies | Crawl | Walk | Run |
|---|---|---|---|
| who follows it | not all the large teams | the organisation | every team |
| tooling | little | automation covers most of it | automation is the preferred way |
| difficult cases | not mentioned | known, with effort estimated | being dealt with |
| height of the target | basic | medium to high | very high |

These are four axes squeezed into one. A small company may have **every** team following a rule carried out **by hand**, with a basic target. Which level is it at? The text does not answer, because it assumes the four rise together. When they part, two honest people give different scores, and the part on breaking things shows that this happens even with trained assessors.

The numbers that come with the levels are samples from the community: allocate 50%, 80% or more than 90% of spending; miss the forecast by 20%, 15% or 12% [@fofmaturidade]. The page presents no study linking these marks to a result. Treat them as what they are, a conversation among practitioners that was written down. The line-by-line part shows how to draw your own mark from a question.

## The same name, in different places
There is a fifth axis, which the text treats separately: **scope**. The practice can cover public cloud, your own data centre, subscription software and services, and each company chooses its slice [@msfinops]. A capability has a level *within a scope*, and not in general.

A company may link every virtual machine to an owner, automatically, every night, and not know who spent what on language models. Asking "what level is our allocation?" forces a false answer. The two true answers are "automatic for machines" and "manual for models".

Scope also explains why companies seem to go backwards. They have not unlearnt anything. They bought a new technology, and the part they knew became a smaller share of the total. An allocation of 85% falls to 70% in the month when an untagged service starts to weigh. Before looking for someone to blame, split the sum by scope.

## A 1973 idea in new clothes
Giving stages to growth is an old habit of the field. Richard Nolan proposed in the 1970s that computing in companies grew in stages, and that changes in the budget showed the passage from one to the next. Within a decade, the model went from a simple theory to a detailed description of six stages [@king1984].

In May 1984, the same journal published two articles against it. King and Kraemer examined the logic and concluded that the model was *evolutionistic*: it assumes the direction of growth and a point of arrival, instead of demonstrating them [@king1984]. Benbasat, Dexter, Drury and Goldstein gathered seven empirical studies carried out over six years and wrote that the accumulated evidence cast considerable doubt on the stage hypothesis [@benbasat1984].

The model fell and the format survived. It passed through industrial quality, reached software development with the CMM and spread from there. A doctoral thesis from Copenhagen, from 2018, sums up the state of the subject: maturity models are widely accepted and applied, and they are criticised for lacking theoretical grounding, rigour and empirical validation, and for ignoring that there is more than one path [@lasrado2018, p. iv]. FinOps inherited the format, and the criticism came with it.

## Three uses that need different proof
A maturity model can serve three purposes, and the literature separates them [@smajli2024]:

**Describing.** "This is how we do allocation today." It needs a scale that two people read in the same way.

**Comparing.** "We are better than last year, or than our competitor." It needs, in addition, numbers that mean the same thing in both places.

**Prescribing.** "This is the next step." It needs far more: knowing what causes what, how much it costs and when to stop.

A review of ten process maturity models found the first use well served and the third hardly at all. They give little guidance on which level to want and how to improve [@roglinger2012]. Twelve years later, a review of 47 studies was still pointing to the lack of improvement methods and of economic evidence [@smajli2024].

That is the gap this lesson tries to fill for FinOps. The official model describes. The choice of the next step has to come from somewhere else, and the proposal is that it comes from the **stalled decision**.

## Neighbours that are not the same thing
A **phase** says which moment of a piece of work you are in: inform, optimise, operate. It is in [aula:finops]. A capability at the highest level still goes through all three phases.

**Priority** puts competing work in order. A level is not a priority: the lowest score may be the least urgent. The sums about value and delay are in [aula:wsjf].

An **audit** checks whether a rule was followed. A maturity assessment used as an audit stops receiving sincere answers, the subject of [aula:goodhart].

# imagine
## Where the pool helps
The pool gets two things right. Each stroke has its own depth, and nobody averages the strokes to say whether a person swims well. And there is a goal outside, crossing safely, which says when to stop training.

It also gets something less visible right. Someone who uses the float for breaststroke and swims backstroke well is not behind. They have a **profile**. Profiles are compared with care, and sometimes they cannot be compared: a person who swims far on their back and another who swims fast on their front are not in any order.

## Where it misleads
**The pool has a single direction.** The deep end is always on the same side. In a company, good allocation can come from separating accounts, from tagging resources or from closing half the systems. Those are paths, and the picture of a slope erases them.

**People who learn to swim do not unlearn.** A company does. The person who looked after the rule moves to another area, and six months later the tags are empty. The part on breaking things brings an experiment that measured this.

**The teacher is the same person.** Whoever assesses the swimming is at the poolside, watching. In companies, the one doing the assessing is often the one swimming.

**The word crawl passes judgement.** It makes the first stage sound like something for babies. For many organisations, the entry level is the right place to stay, and calling it infancy pushes up people who do not need to climb. In your meetings, try "manual, agreed, automatic". The meaning stays, and the shame goes.

# preveja
## The answer "not yet" depends on a number
The case says to wait for allocation before buying the discount. That is the answer in almost all the material on the subject, and the argument is good. It can also be wrong. Let us find the boundary.

Suppose a one-year commitment. If use continues, it brings in 120 a month, 1,440 over the year. If use falls, the group pays for something it does not use and loses 200 a month, 2,400 over the year. Let $p$ be the chance that use continues. The loss of 200 is made up, like the rest.

**Buying now** is worth $1440\,p - 2400\,(1-p)$.

**Allocating first** takes three months. After that the group knows whether use continues, buys only when it does, and enjoys the nine months left in the year: $1080\,p$.

Set the two equal and solve:

$$ 1440p - 2400(1-p) = 1080p \;\Rightarrow\; 2760\,p = 2400 \;\Rightarrow\; p \approx 0.87 $$

| Chance that use continues | Buy now | Allocate first | Better |
|---|---|---|---|
| 70% | 288 | 756 | allocate |
| 87% | 941 | 940 | tie |
| 95% | 1,248 | 1,026 | buy now |

With 95% certainty, waiting costs money. The system that has issued diplomas since 2011 and will issue them next year does not need a mature allocation practice to receive a commitment. The rule "allocate first" sums up well the case in which nobody knows, and gets in the way when somebody does.

The boundary has a general form that fits on a napkin. Let $G$ be what you gain by buying now when use continues, $L$ what you lose when it falls, and $G'$ what you gain by waiting, when it continues. Buying now wins when

$$ p \;\ge\; \frac{L}{L + (G - G')} $$

Only two numbers go in: the loss from being wrong, $L$, and the **price of waiting**, $G - G'$. In this case, 2,400 and 360. The loss is almost seven times the price of waiting, and so the boundary is high. With a commitment you can cancel for a penalty of 360, the two become equal, and the boundary drops to 50%. Negotiating an exit clause changes the answer more than improving allocation does.

The general idea is the **value of information**: a capability that informs is worth as much as it improves the decision, less the wait. If no possible answer would change what you are going to do, it is worth nothing. The reasoning about postponing and staging continues in [aula:opcoes].

## What companies actually do
The case says that the discount "depends" on allocation. That is a recommendation, and not a law. The study of six companies in Indonesia lets us check. It gave a score from 1 to 3 to seven practices in each one [@manurung2026, p. 715]. Count how many reached level 2:

| Practice | Companies at level 2, out of 6 |
|---|---|
| commitment discount | 6 |
| sizing | 6 |
| governance | 3 |
| allocation | 2 |
| budget | 2 |
| tools | 2 |
| cost awareness | 1 |

Four companies buy discounts in an organised way **without** allocating costs. The order you see is almost the reverse of the order that is taught. There are two readings, and the study does not choose between them.

The first: they are making a mistake, and paying for commitments they do not understand. The second: they started with what one team can do alone. Adjusting machines and signing a commitment need nobody's agreement. Allocating means talking to every area. The path observed follows **political ease**, and not logical dependence.

Keep the distinction. *Depending in order to exist* is rare. *Depending in order to be trusted* is common. Confusing the two makes the team wait for permission it does not need to ask for, or rush ahead with a number nobody believes.

## Prediction errors that keep coming back
**Choosing by the highest value.** It ignores the queue.

**Choosing by the lowest score.** It ignores whether the score is blocking anything.

**Counting project time and forgetting agreement time.** Tagging takes days. Agreeing on what counts as an area takes weeks.

**Thinking the gain from the next level is like the gain from the last.** The data that exists points the other way, as the next part shows.

# rodar
## The queue on paper: the value of whatever unblocks
The meeting marked allocation as the only one ready. Add to the case a fourth capability, with no dependency at all: detecting anomalies, one month of work, worth 45 a month. Now two can start. Which one?

A common rule divides value by time. Allocation gives $90/3 = 30$ per month of work. Anomalies give 45. The rule says to start with anomalies. To check, test every possible order and add up what the group loses while it waits for each answer. The times are made-up estimates: allocation, 3 months; discount, 1; forecasting, 2; anomalies, 1.

Take the best order and do the sum once. Allocation is ready in month 3, and the group loses $90 \times 3 = 270$ until then. The discount is ready in month 4: $120 \times 4 = 480$. Anomalies, in month 5: $45 \times 5 = 225$. Forecasting, in month 7: $40 \times 7 = 280$. Added up, $270 + 480 + 225 + 280 = 1{,}255$.

Four jobs make 24 orders. Only eight respect the dependencies, with allocation before the discount and before forecasting. Here they are:

| Order | Loss until everything is ready |
|---|---|
| **allocation, discount, anomalies, forecasting** | **1,255** |
| anomalies, allocation, discount, forecasting | 1,285 |
| allocation, discount, forecasting, anomalies | 1,305 |
| allocation, anomalies, discount, forecasting | 1,330 |
| anomalies, allocation, forecasting, discount | 1,485 |
| allocation, forecasting, discount, anomalies | 1,505 |
| allocation, anomalies, forecasting, discount | 1,530 |
| allocation, forecasting, anomalies, discount | 1,580 |

The best order starts with allocation, which had the worse ratio. The reason is that it does not arrive alone. Together with the discount, which comes right behind it, it forms a block: $(90+120)/(3+1) = 52.5$. That beats 45. Forecasting, with $40/2 = 20$, goes last.

The lesson is general: **the value of a capability includes what it unblocks**, divided by the time of the whole block. The exact rule and the proof are in the next part. Notice the size of the difference too. The naive order loses 1,285, against 1,255: 2%. The worst order loses 1,580, 26% more. Avoiding the bad order matters a great deal. Polishing between the best two, hardly at all.

Redo the first two rows with anomalies worth 60 a month. The order that starts with them loses $60 + 360 + 600 + 280 = 1{,}300$. The one that starts with allocation loses $270 + 480 + 300 + 280 = 1{,}330$. Now anomalies go to the front. The limit is the block's 52.5.

## The return from the next level tends to be smaller
The end of the meeting agrees where to stop. There is data on this, in a close relative: IT service management, with the ITIL maturity scale. The Copenhagen thesis analysed again, by another method, a survey with 229 responses [@lasrado2018, p. 208].

The organisations said which benefits they had obtained, from a list. On average:

| Move between levels | Benefits reported | Increase |
|---|---|---|
| initial to defined | 2.6 to 5.25 | 102% |
| defined to optimised | 5.25 to 5.81 | 11% |

The numbers are on page 207 of the thesis [@lasrado2018, p. 207].

```svg alt="Three bars with the average number of benefits reported: initial 2.6, defined 5.25 and optimised 5.81. The first move adds 102%, the second 11%" legenda="Compare the two arrows. The first climb doubles the benefits, and the second adds little. A 2009 survey with 229 responses, reanalysed by Lasrado; the benefits are self-reported."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="1.5"><path d="M30 220H380"/></g><rect x="50" y="150" width="74" height="70" rx="6" fill="#6aaeff"/><text x="87" y="245" font-size="15" text-anchor="middle" fill="#e6edf3">initial</text><text x="87" y="171.8" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">2.6</text><rect x="165" y="78" width="74" height="142" rx="6" fill="#34d399"/><text x="202" y="245" font-size="15" text-anchor="middle" fill="#e6edf3">defined</text><text x="202" y="100.25" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">5.25</text><rect x="280" y="63" width="74" height="157" rx="6" fill="#facc15"/><text x="317" y="245" font-size="15" text-anchor="middle" fill="#e6edf3">optimised</text><text x="317" y="85.13000000000002" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">5.81</text><path d="M128 142Q146 88 164 84" fill="none" stroke="#e6edf3" stroke-width="2.5"/><path d="M243 72Q260 58 278 62" fill="none" stroke="#e6edf3" stroke-width="2.5"/><path d="M160 78l10 5-9 7z" fill="#e6edf3"/><path d="M274 56l9 7-10 5z" fill="#e6edf3"/><text x="110" y="78" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">+102%</text><text x="256" y="42" font-size="18" text-anchor="middle" fill="#facc15" font-weight="700">+11%</text><text x="200" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">benefits reported, on average</text></svg>
```

The first climb doubles what you harvest. The second, which tends to be the most expensive, adds a tenth. Another result from the same study: those who harvested nine or ten benefits from the list were at level 3 or above, and no number of benefits *required* going beyond 3 [@lasrado2018, p. 207].

Three brakes before you use this. These are benefits *declared* by the people who did the work. The survey is from 2009. And it compares different companies, instead of following the same one over the years. Even with the brakes on, it is the kind of curve that makes sense of the official sentence that running in everything is not the goal.

## The climb gets worse before it gets better
The group's plan shows a quarter of work and then the gain. A piece of the chart is missing. Repenning and Sterman studied improvement programmes in more than a dozen cases and describe two ways of responding to pressure [@repenning2001, p. 73]:

- **working harder** improves the result at once and worsens it later, because the time came out of upkeep;
- **working smarter** worsens the result at once and improves it later, because the time went into capability.

Anyone moving up a level goes through the second curve. In the weeks when Téo and Yara are tagging, nobody is looking for forgotten machines, and the bill may rise. If the board measures savings in that month, it will see a project that failed, and will cut it on the eve of the return.

Say so beforehand, with a date: "in January and February the monthly saving will fall, and in March it comes back with the answer you asked for". A fall announced in advance is a plan. The same fall, with no warning, is a failure. And choose a halfway measure that moves early, such as spending that still has no owner, so that nobody spends three months in the dark.

## Where climbing a long way paid off
There is evidence in the other direction, and it is better designed. In a large software company, one study followed 30 products. A higher level of process maturity came with more quality and more development effort. What was saved in rework outweighed that effort, and on balance time and work both fell [@harter2000].

Another study, with 7,545 defects recorded over twenty years in one large system, found that higher levels reduced the chance of a severe defect. The effect was **larger in large, complex systems** and **smaller when the request was ambiguous** [@harter2012, p. 1]. The authors warn that the data comes from a single organisation [@harter2012, p. 10].

Put the two ends together. High maturity pays where errors are costly, volume is large and the task is clear. That is a good description of internal billing at a bank with thousands of accounts. It is a poor description of a group of schools with three systems.

# linhas
## Line 2: how much allocation answers the question?
"Which area spends most?" The group set a target of 80% of spending with an owner, which is the official sample for the walk level. Where does 80 come from? From nowhere you can check. The question, however, has a number of its own, and it takes one line to prove.

::: teorema When first place is already decided
Let $x_1 \ge x_2$ be the spending already linked to the two largest areas, and $U$ the spending still without an owner. Area 1 is certain to be the largest, wherever the missing part ends up, if and only if $x_1 - x_2 \ge U$.
:::

::: demonstracao
The worst case for area 1 is that all of $U$ belongs to the second, which reaches $x_2 + U$. Area 1 stays ahead, or ties, exactly when $x_1 \ge x_2 + U$. Any other destination gives the second at most that, and the others too, because they start from at most $x_2$.
:::

Apply it to the group. Spending is 20,000 a month. With 80% allocated, the amounts are 7,600 in the office, 5,200 in teaching and 3,200 in administration. 4,000 is missing. The gap between the first two is 2,400, smaller than what is missing. **The target was met and the question is still open.** If the gap holds, it closes only at 88%.

The opposite happens too. With 9,000, 2,000 and 1,000, allocation is at 60%, below target, 8,000 is missing and the gap is 7,000: almost. If the next 1,000 belongs to the first or the third area, it is over, at 65%. The percentage target would make the team work for another month after the answer was ready.

A tactic follows. What is missing to close the question is $U - (x_1 - x_2)$. Finding spending that belongs to the second area does not change that number: it raises $x_2$ and lowers $U$ by the same amount. Finding spending that belongs to the first changes it twice over, and spending from the other areas changes it once. So start with the rows you suspect are **not** the second area's. Confirming the suspicion shortens the way, and overturning it warns you that the order may flip.

## Lines 3 and 4: value without time gives no order
"Worth 120" and "worth 40" are values per month. The queue also needs the time each piece of work takes, and the dependencies. With all three, there is an exact rule. Jeffrey Sidney published it in 1975 for sequencing jobs on one machine [@sidney1975]; a team that does one thing at a time is that machine.

::: definicao Starting block
A set of capabilities is a **starting block** if it can be done now, that is, if everything its members depend on is inside it or already exists. The block's **ratio** is its total value divided by its total time.
:::

::: teorema Start with the block of highest ratio [@sidney1975]
Each capability $i$ takes a time $t_i > 0$ and starts to bring in $v_i > 0$ a month when it is ready. Let $B$ be a starting block with the highest possible ratio, $\theta$. Then there is an order with the smallest total loss that begins with the members of $B$, with nothing in between.
:::

::: demonstracao This lesson's proof, in four steps
**Preparation.** The loss of an order is the sum of $v_i$ times the month in which $i$ finishes. Swapping a group $N$ that comes right before a group $S$ changes the loss by $v(N)\,t(S) - v(S)\,t(N)$: $N$ finishes later, and $S$ earlier.

**Step 1.** Take an optimal order. It cuts $B$ into pieces, with other work in between: $B_1, N_1, B_2, N_2, \dots$, where $B_1$ may be empty. Bring every piece of $B$ to the front, without touching anybody's internal order. The new order is allowed, because $B$ depends on nothing outside. The total change is $\Delta = \sum_j \left[v(N_j)\,t(S_j) - v(S_j)\,t(N_j)\right]$, where $S_j$ is the part of $B$ that came after $N_j$.

**Step 2.** The part of $B$ that comes *before* $N_j$ is a starting block, and its ratio is at most $\theta$. Since the whole block has ratio $\theta$, what is left has ratio at least $\theta$: $v(S_j) \ge \theta\,t(S_j)$. Hence $\Delta \le \sum_j t(S_j)\,a_j$, with $a_j = v(N_j) - \theta\,t(N_j)$.

**Step 3.** The set $B \cup N_1 \cup \dots \cup N_j$ is also a starting block, with ratio at most $\theta$. Taking $B$ away leaves $a_1 + \dots + a_j \le 0$ for every $j$.

**Step 4.** The numbers $t(S_j)$ do not increase with $j$ and are not negative. A sum of $a_j$ with weights like that is a combination, with non-negative coefficients, of the partial sums in step 3. All of them are at most zero, and so $\Delta \le 0$. The new order is no worse than the optimal one, and is therefore optimal.
:::

Use it like this: find the best block, do it, cross it off and repeat. In the table from the previous part, the starting blocks are allocation (30), anomalies (45), allocation with discount (52.5), and other larger ones with a smaller ratio. The one at 52.5 wins.

With arbitrary dependencies, problems in this family can become intractable for a computer as the list grows [@lenstra1978]. Your list has eight rows. That is 40,320 orders at most, and a computer tests them all in moments. The sum was never the difficult part. The inputs are: values and durations come from guesses, and so it pays to look at the three best orders, and not only the first.

## How much precision the decision needs
The prediction part assumed that, after allocating, the group *knows* whether use continues. Nobody knows for certain. Let $q$ be the chance that the answer is right. The group waits three months, buys only if the answer is "it continues", and has nine months ahead. The value, with $p = 0.7$, is:

$$ W(q) = 1080\,p\,q - 1800\,(1-p)(1-q) = 1296\,q - 540 $$

| Accuracy of the answer, $q$ | 60% | 64% | 80% | 90% | 100% |
|---|---|---|---|---|---|
| value of waiting | 238 | 289 | 497 | 626 | 756 |
| value of buying now | 288 | 288 | 288 | 288 | 288 |

Two readings. Below 64% accuracy, the wait was in vain: poor allocation informs worse than the guess. Half a capability can be worth **zero**, and that contradicts the idea that every step brings something.

The second reading: going from 80% to 90% brings in 130 a year on this decision, and from 90% to 100%, another 130. Now the step has a price. If the improvement costs more than that a year, stop at 80%. If three decisions of the same size are waiting for the same information, multiply by three. **The precision target comes from the sum of the decisions it serves.**

## Line 6: three meanings of the word "depends"
"Discount and forecasting depend on allocation." The sentence hides three things, and the difference changes the plan.

| Meaning | Test | Example | What to do |
|---|---|---|---|
| logical | without A, B cannot exist | without reading the bill, you cannot allocate | A comes first, always |
| trust | without A, B exists and nobody believes it | forecast per area with 40% lacking an owner | A comes first, if somebody will use B to decide |
| custom | books put A before B | discount after allocation | ask why |

A good share of the arrows in a maturity plan are of the third kind. Cross out each arrow that fails the test and see whether the order changes. The Indonesian study showed that four of six companies ignored the third one [@manurung2026, p. 715].

The official page on forecasting gives an example of the second kind: it places a policy for avoiding cost with no owner among the signs of the highest level of *forecasting* [@fofprevisao]. One capability appears inside another's scale. Whoever scores both counts allocation twice.

## How to bring down a dependency with six cases
The word "depends" can be tested. The Copenhagen thesis uses two notions for it that are worth learning [@lasrado2018, p. 143].

::: definicao Necessary and sufficient
A is **necessary** for B if there is no case with B and without A.
A is **sufficient** for B if there is no case with A and without B.
:::

Both are tested by looking for the forbidden cell. Take "organised allocation is necessary for organised discounts" and the six companies:

| | Discount at 2 or more | Discount at 1 |
|---|---|---|
| allocation at 2 or more | 2 companies | 0 |
| allocation at 1 | **4 companies** | 0 |

The forbidden cell holds four companies. The necessity has fallen. No large sample was needed: to bring down an "always", one well-checked case is enough.

The reverse does not hold. If the cell were empty, what would we know? Suppose a fraction $f$ of all companies breaks the rule. The chance that six drawn at random show none is $(1-f)^6$. It falls below 5% only when $f$ goes past 39%. In other words: zero exceptions in six cases sit comfortably with a third of exceptions in the world. **A few cases bring a rule down, and many are needed to hold it up.** When someone says that "every mature company does it this way", ask how many were looked at and whether anyone searched for the exception.

## Line 7: two people, and the time nobody put in the sum
"The team has two people and does one thing at a time." Moving up a level costs work once. **Staying** at the level costs work every month. Tags grow old, areas change names, people leave.

Let $H$ be the team's total hours per month and $m$ the hours needed to keep each capability at its level. With $n$ capabilities kept up, $H - nm$ hours are left for improving. With 160 hours and 25 per capability, six capabilities leave 10 free hours. The seventh is impossible.

That is why "raise everything one level" fails in a small team even with goodwill. The plan adds up the climbs and forgets the rent. The question missing from almost every maturity plan is: **what are we going to let slip on purpose?**

## When to stop
Gather the sums into one criterion. Stop improving a capability at the first of these signs:

1. the decision it was holding up has been made;
2. the next improvement would not change anybody's answer;
3. keeping the new level costs more than it gains per month;
4. another starting block now has a higher ratio.

The second sign is the cheapest to check and the least used. Ask the person who decides: "if this number came with half the error, what would you do differently?" Silence is an answer.

# quebre
## What the average assumes without saying so
The lesson's average of 2.5 adds up names. The levels are in order, and the distance between them has never been measured. Stanley Stevens put that difference at the centre of the theory of measurement in 1946 [@stevens1946], and the argument about what may be calculated with ordinal scales has never closed. Here we can settle it precisely, because there are three levels.

A **scale** is any choice of numbers $f_1 < f_2 < f_3$ for the three names. Using 1, 2, 3 is one choice. Using 1, 2, 5, on the view that running is far more than walking, is another, equally legitimate. For each company, count $a$, how many capabilities are at walk *or above*, and $b$, how many are at run.

::: teorema When the average gives an order that does not depend on the scale
With the same number of capabilities, company X's average is greater than or equal to company Y's on **every** scale if, and only if, $a_X \ge a_Y$ and $b_X \ge b_Y$.
:::

::: demonstracao
Every capability receives $f_1$; those at walk or above gain $f_2 - f_1$; those at run gain another $f_3 - f_2$. With $n$ capabilities, the average is $f_1 + \left[a\,(f_2 - f_1) + b\,(f_3 - f_2)\right]/n$.
The difference between X and Y is $\left[(a_X - a_Y)(f_2-f_1) + (b_X - b_Y)(f_3-f_2)\right]/n$. If both count differences are greater than or equal to zero, so is the whole, because the steps are positive.
If one of them is negative, choose a scale where the matching step is enormous and the other tiny. The difference becomes negative, and the order flips.
:::

Compare the Sunflower group, with scores of 1, 3, 3 and 3, with a company at 2, 2, 2 and 2. The first has $a = 3$ and $b = 3$. The second has $a = 4$ and $b = 0$. On the scale 1, 2, 3, the group wins by 2.5 to 2. On the scale 1, 5, 6, it loses by 4.75 to 5. Not one fact has changed. **Whoever chose the numbers chose the winner.**

```svg alt="Two columns, one per scale. On the scale 1, 2, 3, the group averages 2.5 and the other company 2. On the scale 1, 5, 6, the group averages 4.75 and the other 5. The lines cross on the way" legenda="Follow each line from left to right. The height is the position of the average between the lowest and highest value of the scale. The lines cross without a single fact changing."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="2"><path d="M110 40V230M290 40V230"/></g><path d="M110 78L290 78" stroke="#6aaeff" stroke-width="4" fill="none"/><circle cx="110" cy="78" r="7" fill="#6aaeff"/><circle cx="290" cy="78" r="7" fill="#6aaeff"/><text x="98" y="82.5" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">group 2.5</text><text x="304" y="93.5" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">4.75 group</text><path d="M110 125L290 68" stroke="#f472b6" stroke-width="4" fill="none" stroke-dasharray="8 5"/><circle cx="110" cy="125" r="7" fill="#f472b6"/><circle cx="290" cy="68" r="7" fill="#f472b6"/><text x="98" y="130.0" font-size="15" text-anchor="end" fill="#f472b6" font-weight="700">other 2</text><text x="304" y="64.0" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">5 other</text><text x="110" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">scale</text><text x="110" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">1, 2, 3</text><text x="290" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">scale</text><text x="290" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">1, 5, 6</text><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">same facts, two scales</text></svg>
```

## The published score, recalculated
The study of Indonesian companies took exactly this average and published 1.53 out of 3 [@manurung2026, p. 715]. Its table is open. We redid the sum with three scales.

| Company | Scores in the seven practices | Scale 1, 2, 3 | Scale 1, 2, 5 | Scale 1, 4, 5 | Lowest score |
|---|---|---|---|---|---|
| P1 | six scores of 2 and one of 1 | 1.86 | 1.86 | 3.57 | 1 |
| P2 | seven scores of 2 | 2.00 | 2.00 | 4.00 | 2 |
| P3 | two scores of 2 and five of 1 | 1.29 | 1.29 | 1.86 | 1 |
| P4 | two scores of 2 and five of 1 | 1.29 | 1.29 | 1.86 | 1 |
| P5 | three scores of 2 and four of 1 | 1.43 | 1.43 | 2.29 | 1 |
| P6 | two scores of 2 and five of 1 | 1.29 | 1.29 | 1.86 | 1 |

Check one cell. P1 on the scale 1, 2, 3 is $(6 \times 2 + 1)/7 = 13/7 = 1.86$. On the scale 1, 4, 5, a score of 2 becomes worth 4: $(6 \times 4 + 1)/7 = 25/7 = 3.57$.

Three findings. First, the *order* of the companies does not change with the scale. The theorem explains it: nobody reached level 3, so $b = 0$ for all of them, and only $a$ counts. The study was lucky, and its conclusion about who is ahead stands. Second, the *value* changes a lot: P1 goes from 1.86 to 3.57. A sentence such as "they are halfway there" means nothing. Third, the lowest score, in the last column, gives 1 to five of the six and erases the difference between them.

A detail from the checking: the group average with every decimal place is 1.524, and the published 1.53 comes from rounding before adding. It changes nothing, and it shows that the second decimal place is decoration.

The honest summary of the table is the list of practices in the prediction part: all of them do discounts and sizing, one has cost awareness in engineering. It tells you where to act. The average does not.

## Switching to the lowest score does not solve it either
If the average hides the weakness, using the minimum seems natural: a chain breaks at its weakest link. The Copenhagen thesis tested the idea. It took the same data from 85 Danish organisations, on their use of social media, calculated maturity by different methods and looked at which of them went along with the business value reported [@lasrado2018, p. 178].

The method in which the weakest capability pulls the score down explained 8.5% of the variation, and was the only one to fail the authors' minimum test. The plain sum explained 14.2% [@lasrado2018, p. 183]. Neither explains much.

It is one data set only, on another subject, with self-reported value. Even so, it brings down an intuition that consultancies repeat. The weakest link matters when there is *one chain*, that is, when the weak capability lies on the path of the decision. In a company with several paths, the other capabilities go on paying their way.

The same thesis found five different combinations of conditions that led to ITIL's intermediate level, and only one that led to the top [@lasrado2018, p. 204]. To get far enough, there are several routes. Copying the route of an admired company solves a problem you may not have.

### When the weakest link rules
We can say in which case each summary is right. Call $q_i$ the chance that capability $i$ does its part well.

If the decision needs all of them, in a **chain**, the chance of success is the product $q_1 q_2 \cdots q_n$. Improving capability $i$ by a little brings in the product divided by $q_i$. The largest gain lies in the smallest $q_i$: the weakest link rules.

If each capability serves a separate decision, in a **fan**, the value is the sum $w_1 q_1 + \dots + w_n q_n$. Improving capability $i$ brings in $w_i$. Weakness does not enter the sum.

With numbers: a chain of 0.5, 0.9 and 0.9 works 40.5% of the time. Ten more points on the weak one take it to 48.6%. Ten points on a strong one take it to 45%. In the fan, ten points are worth the weight of the decision, whichever it is.

```svg alt="At the top, three boxes in a row with 0.5, 0.9 and 0.9 lead to one decision. At the bottom, the same three boxes each lead to their own decision, D1, D2 and D3" legenda="At the top, the yellow dot goes through all of them, and the weakest limits the result. At the bottom, each capability has its own path, and the weakest does not hold the others back."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="16" y="28" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">Chain: one decision uses them all</text><text x="16" y="166" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">Fan: each one serves a decision</text><rect x="16" y="44" width="74" height="46" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="53" y="73" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">0.5</text><path d="M90 67H110" stroke="#a9b7c6" stroke-width="2.5"/><path d="M106 61l9 6-9 6z" fill="#a9b7c6"/><rect x="114" y="44" width="74" height="46" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="151" y="73" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">0.9</text><path d="M188 67H208" stroke="#a9b7c6" stroke-width="2.5"/><path d="M204 61l9 6-9 6z" fill="#a9b7c6"/><rect x="212" y="44" width="74" height="46" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="249" y="73" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">0.9</text><path d="M286 67H306" stroke="#a9b7c6" stroke-width="2.5"/><path d="M302 61l9 6-9 6z" fill="#a9b7c6"/><rect x="312" y="44" width="76" height="46" rx="9" fill="#3b3413" stroke="#facc15" stroke-width="2.5"/><text x="350" y="73" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">decision</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M90 67H312"/></circle><text x="16" y="116" font-size="15" text-anchor="start" fill="#fb8b8b">improve the weakest: 40.5% to 48.6%</text><text x="16" y="136" font-size="15" text-anchor="start" fill="#a9b7c6">improve a strong one: only 45%</text><rect x="16" y="180" width="50" height="42" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="41" y="207" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">0.5</text><path d="M66 201H82" stroke="#a9b7c6" stroke-width="2.5"/><path d="M78 195l9 6-9 6z" fill="#a9b7c6"/><circle cx="106" cy="201" r="18" fill="#3b3413" stroke="#facc15" stroke-width="2.5"/><text x="106" y="207" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">D1</text><rect x="146" y="180" width="50" height="42" rx="9" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="171" y="207" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">0.9</text><path d="M196 201H212" stroke="#a9b7c6" stroke-width="2.5"/><path d="M208 195l9 6-9 6z" fill="#a9b7c6"/><circle cx="236" cy="201" r="18" fill="#3b3413" stroke="#facc15" stroke-width="2.5"/><text x="236" y="207" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">D2</text><rect x="276" y="180" width="50" height="42" rx="9" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="301" y="207" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">0.9</text><path d="M326 201H342" stroke="#a9b7c6" stroke-width="2.5"/><path d="M338 195l9 6-9 6z" fill="#a9b7c6"/><circle cx="366" cy="201" r="18" fill="#3b3413" stroke="#facc15" stroke-width="2.5"/><text x="366" y="207" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">D3</text><text x="16" y="254" font-size="15" text-anchor="start" fill="#34d399">improve the one with the best decision</text><text x="16" y="276" font-size="15" text-anchor="start" fill="#a9b7c6">weakness alone tells you nothing</text></svg>
```

Before choosing the summary, draw who depends on whom. A single score assumes a drawing without showing which.

## Two trained people, two scores
The scale assumes that assessors agree. In the 1990s, during the trials of what would become the international standard for software process assessment, researchers put two independent assessors in front of the same evidence. There were 21 assessments, covering 15 processes. In 6 of the 15, agreement fell below the minimum the authors had adopted. In three of those, one person's scores were consistently higher or lower [@elemam1996, p. 1].

These were trained people, with a detailed standard and the evidence on the table. A two-hour workshop, with a sheet of three levels, will do no better. That does not condemn the workshop. It condemns using its score to compare areas or to show that the year brought 0.2 of a point.

So how much is that 0.2 worth? A sum gives the order of magnitude. There are seven capabilities. Suppose that in each one there is a 20% chance of the score coming out one point higher or lower because of the assessor. The number is made up, and optimistic next to the study. The spread of the average is $\sqrt{7 \times 0.2}/7 = 0.17$. Comparing two years joins two errors, and the spread of the difference rises to 0.24. A rise of 0.2 is smaller than the natural sway of the measure. To see a change with some safety, it would have to go past 0.47: three or four capabilities rising together.

## When the score comes from the one being assessed
Brazil's federal court of accounts, the TCU, knows the problem well, because it measures governance at scale. Since 2007 it has used self-assessment questionnaires, with audits in between to look deeper into samples [@tcu1913, p. 2]. The 2024 edition reached 387 organisations. A master's dissertation on the subject records the caveat about the IT index: it is not a precise measurement, and it rests on statements the court has not validated [@santos2019, p. 13].

The TCU's design teaches three precautions that fit any company: ask for the evidence along with the answer, check a sample, and look at how the questions behave statistically. In 2024, four of the 101 questions were removed from the indices because they did not correlate well with the rest [@tcu1913, p. 6]. A question nobody understands in the same way measures nothing.

### Do high scores and good results go together? The case of the universities
The TCU's index made it possible to test the question the models avoid. One study compared the governance scores of 63 Brazilian federal universities, from the 2018 cycle, with indicators of teaching and research. The best in governance were not the best in services, and the correlation with impact indicators was weak [@martins2020, p. 1]. The authors raise one explanation: the effort to show practices to the oversight body may lead to adopting them without the structure to keep them going [@martins2020, p. 13].

Another study, from 2025, with 103 federal teaching institutions, set out to check what the index measures. In reviewing the literature, it found one piece of work with a positive relation between score and efficiency, and three with no statistical correlation [@amancio2025, p. 4].

Read it calmly. Universities differ in age, size and region, and a weak correlation does not prove that governance is useless. It proves less and is uncomfortable enough: whoever uses the score as a sign of good service finds no support in this data.

## When everyone gets an A
Since 2015, the United States Congress has given grades from A to F to 24 federal agencies for how they manage technology. The case is a rare public experiment with maturity scores, and it has three acts.

**Act one: it works.** In 2020 and 2021, all 24 agencies reached an A in software licensing and in data centre optimisation. Both grades were removed from the scorecard [@gao2023, p. 2]. The audit body describes this as steady improvement and argues that the scorecard should keep evolving. According to the director responsible, the work on data centres and duplicated systems helped to save more than 30 billion dollars [@alms2024].

**Act two: the scale changes.** In February 2024, a grade for cloud came in. The overall result fell: one A, ten Bs, ten Cs and three Ds, when on the previous scorecard nobody had been below a C. The director herself warned that it was difficult to compare with the past, because the method was different [@alms2024]. The agencies had not got worse in six months.

**Act three: what you stop watching.** The same director cited software licensing, the one where everybody had an A, as an example of a subject in which agencies slip back when the pressure eases [@alms2024].

The story gives both sides of the debate a point. A score with consequences moves organisations. And it holds while somebody is watching, measures what the method tells it to measure and does not survive a change of method. If your company wants a score, copy the good parts: few items, a public criterion, data checked by outsiders.

## The industry average belongs to those who answered
"We are below the industry" moves budgets like few other sentences. Ask where the industry comes from. In general, it comes from those willing to answer a survey on the subject, and those with no practice at all do not answer.

Do the sum with made-up numbers. Out of a thousand companies, 800 score 1 and 200 score 2.5. The true average is 1.3. One in twenty of the first group answers, and one in two of the others: 40 and 100 responses. The published average is 2.07. A company at 1.5 is above the typical one and receives the news that it is lagging behind.

The same sieve is at work when you copy an admired company. You see the practices of those that succeeded. You do not see how many did the same and stopped, because they do not write articles. A useful comparison takes a few similar companies, asks the same question, and exchanges what each one *does*, instead of the score it gave itself.

## Maturity falls too
The models draw a ladder that you climb. An experiment of high quality measured what comes afterwards. Researchers assigned textile plants in India by lot to receive consultancy and went on to follow 38 management practices. There were 28 plants from 17 firms [@bloom2020, p. 4].

They went back in 2017, nine years after the start. About half the practices adopted because of the consultancy had been dropped. The advantage over plants with no consultancy was still large, in practices and in performance. The reasons most often cited for dropping them were changes of manager and directors' lack of time [@bloom2020]. Among the first things to go were visual displays and written routines [@bloom2020, p. 14].

Read the last sentence again with FinOps in mind. What people buy most at the beginning is dashboards. It is also what dies most. Two messages follow. **A maturity score has an expiry date**: write down when it was measured. And the question about people is worth more than the question about tools: if the person looking after this leaves tomorrow, what will keep happening?

## Who gains from the ladder
**Whoever sells the next step.** Maturity models are used by consultancies and suppliers to show a distance. The service that covers the distance is theirs. Always ask which decision the step unblocks.

**Whoever needs to show progress.** "We went from 1.8 to 2.3" is a result nobody can dispute and that proves nothing. When the score becomes somebody's target, it rises, and the capability does not keep up. That is the law discussed in [aula:goodhart].

**Those who lose** are the teams that were already doing well in another way. A small area that settles cost in a weekly conversation is classed as immature, receives a tool, a form and a meeting, and ends up doing worse with a higher score.

**Those who also lose** are the ones at the entry level for lack of people. Calling a lack of budget immaturity transfers to the team the blame for a decision made by management.

# agora
## One card per capability, instead of a score
Make a card for each capability that is holding up a decision. The others do not need one. The example is the Sunflower group's.

| Field | Filled in |
|---|---|
| stalled decision, and who decides | "which area spends most?", the director, Lúcia |
| missing capability | allocation |
| how it is today, in one sentence | one person reads the bill and guesses the area |
| evidence | November's bill, 40% of rows with no area |
| ready when | the gap between the first two is larger than the spending with no owner |
| cost of getting there | three months, two people |
| cost of keeping it | 25 hours a month |
| what it unblocks | discount and forecasting |
| who keeps it going, and who stands in | Téo; in his absence, Yara |
| date last checked | 26 November |
| what stands still on purpose | forecasting, at a 15% error |

The "ready when" row uses the first theorem. The rows on keeping and standing in answer what brought the practices down in the Indian plants. The last one is the most difficult to write, because somebody will complain about it.

**A 90-minute agenda.** Fifteen minutes: leadership writes down the stalled decisions. Twenty: each decision receives a capability. Twenty: each dependency arrow goes through the test of the three meanings. Twenty: value, time and upkeep, as a range, and not as one number. Fifteen: choose the block, the date for checking and what stands still.

**When not to use it.** If there is a single stalled decision and everyone knows what is missing, do it. If nobody can name a stalled decision, the problem is not maturity: ask why FinOps is on the agenda. If a regulator or a contract demands a formal level, meet the demand and keep the cards beside it, separate.

## Questions that do not accept praise
If you have to assess by questionnaire, swap questions of opinion for checks that anyone can repeat in ten minutes.

| Question that invites praise | Check |
|---|---|
| do we have a tagging policy? | of the ten largest rows on yesterday's bill, how many have the right owner? |
| do teams know their own cost? | ring three teams now: how much did the service cost last month? |
| is the forecast reliable? | show the forecast from six months ago beside what happened |
| do we have a process for anomalies? | what was the last one, who saw it, and how many hours later? |
| does the practice not depend on one person? | what stopped during their last holiday? |

The answers on the right come with a date and with evidence, and serve as a baseline. Repeated in six months, they show progress or retreat without any score.

## Translating the official step into a question
If your company already uses the three levels, there is no need to fight the vocabulary. Swap the numerical mark for a question somebody really asks.

| Official mark | Question it hides | Ready when |
|---|---|---|
| allocate 80% of spending | which area spends most? | the gap between the first two covers what is missing |
| forecast with a 15% error | how much money should be set aside? | reducing the error costs more than the buffer |
| cover 70% with discounts | how much of the use is certain for a year? | the next contract would be more likely to sit idle than the discount pays for |
| every team follows it | do those left out make a difference to the total? | the missing ones add up to less than the error in the sum |

The third row is the subject of [aula:compromisso], and the second, of [aula:preverc].

## Two quarters at the Sunflower group
The case continues, with the lesson's made-up numbers.

**Month 1.** Téo and Yara separate the accounts by school. With no tags at all, 55% of spending gains an owner. The gap between the office and teaching is 1,900, and 9,000 is missing.
**Month 2.** Tags reach the large systems. Allocation goes to 80%. The gap is 2,400, and 4,000 is missing. The director asks whether she can decide yet. Answer: not yet, and they show the sum.
**Month 3.** Instead of tagging everything, they look at the three largest rows with no owner. Two belong to the office. Allocation goes to 87%, the gap rises to 3,800, and 2,600 is missing. **The question closes.** Work on allocation stops there, with 13% left without an owner on purpose.
**Month 4.** Discount analysis, only on the systems that will stay. They buy a one-year commitment for half the use.
**Months 5 and 6.** Nothing new. Yara goes on holiday, Téo keeps things going alone, and they discover that the tagging rule was not written down. They write it.

Look at month 6. No step was climbed, and it may be the most important of the six.

## How to say this to someone who wants a score
The board asks for a number because it needs to compare and to hold people to account. The request is fair. Offer three sentences in place of the score:

"Of the five cost decisions you asked for, three were made this quarter."
"One is stalled for lack of allocation, and will be ready in March."
"One will stay unanswered on purpose, because answering it costs more than it is worth."

That is a number too, three out of five. The difference is that it counts decisions, and whoever hears it knows how to check.

## Exercises, from basic to qualifying
::: exercicio 1. What kind of dependency?
Say whether it is logical, of trust or of custom. (a) Charging the areas depends on allocating. (b) Switching machines off at night depends on having a written policy. (c) Forecasting per product depends on knowing the cost per product.
:::
::: solucao
(a) Logical, in its weakest form: with no allocation at all there is nobody to charge. How much allocation is needed is already a question of trust.
(b) Custom. A person can switch off today, with the agreement of those who use them. The policy helps to keep it going.
(c) Trust. You can forecast per product with an estimated split. Nobody should sign a contract on the strength of it.
:::

::: exercicio 2. Does the question already have an answer?
Spending is 50,000. Areas already allocated: 18,000, 11,000, 6,000 and 5,000. (a) Is the largest decided? (b) The team finds an owner for another 4,000, all from the 11,000 area. And now? (c) Which official allocation level is the group at in each case?
:::
::: solucao
(a) $50 - 40 = 10$ thousand is missing. The gap is 7 thousand. It is not decided.
(b) The second goes to 15 thousand, the gap falls to 3 thousand, and 6 thousand is missing. It is still open, and closer to flipping than before.
(c) 80% and then 88%. Both values meet the walk sample. The percentage rose within the band, and the uncertainty about the question stayed too. A percentage and an answer are different things.
:::

::: exercicio 3. Which block comes first?
Time in months and value per month: A (2, 20), B (1, 90) depends on A, C (1, 35), D (3, 60) depends on C. Find the best order by the block rule.
:::
::: solucao
Starting blocks and ratios: {A} 10; {C} 35; {A, B} $110/3 = 36.7$; {C, D} $95/4 = 23.75$; {A, B, C} $145/4 = 36.25$; {A, B, C, D} $205/7 = 29.3$; {A, C} $55/3 = 18.3$; {A, C, D} $115/6 = 19.2$.
The highest is {A, B}. Inside it, A comes before B. That leaves C, with 35, and {C, D}, with 23.75: C and then D. Order: A, B, C, D. Loss: $20\cdot2 + 90\cdot3 + 35\cdot4 + 60\cdot7 = 870$.
Starting with C would give $35\cdot1 + 20\cdot3 + 90\cdot4 + 60\cdot7 = 875$. A technical tie: with estimated inputs, choose by what the team is able to start.
:::

::: exercicio 4. Does the scale decide?
Company X scores 3, 3, 1, 1, 1. Company Y scores 2, 2, 2, 2, 1. Which is more mature?
:::
::: solucao
X has $a = 2$, $b = 2$. Y has $a = 4$, $b = 0$. The counts cross, and so the answer depends on the scale. With 1, 2, 3, the averages tie at 1.8. With 1, 2, 5, X wins by 2.6 to 1.8. With 1, 4, 5, Y wins by 3.4 to 2.6.
The question is the wrong one. The right one: which decision does each of them have stalled?
:::

::: exercicio 5. Qualifying exam: the Araucária insurance company
A fictional case, with data that clashes. A consultancy gave the insurer a FinOps score of 1.7 and proposes reaching 2.5 in one year, for 900,000. The industry average, it says, is 2.2. The internal self-assessment gave 2.4. Allocation stands at 72%. Spending is 800,000 a month. A three-year commitment, with an 18% discount on 500,000 a month, needs an answer in 45 days. The manager who looked after costs has resigned. The board wants "to be at the industry average". Write the recommendation.
:::
::: solucao
**What the scores are worth.** Three numbers, from three scales, with assessors who have an interest in the result. The difference between 1.7 and 2.4 in the same company is larger than the distance to "the industry average". No decision should rest on them.

**The decision with a date.** The commitment is worth $0.18 \times 500 = 90$ thousand a month, or 3.24 million over three years, if use continues. That is more than three times the price of the programme. The useful question in 45 days: what part of the 500,000 belongs to systems that will still be standing in three years? A list and some conversations answer that, without climbing any level.

**The silent loss.** The person who kept the practice going is leaving. In the Indian experiment, changes of manager were among the reasons most often cited for dropping practices. Keeping what this person knows is more urgent than any step.

**Defensible answer A.** Turn down the programme, commit only the part with high certainty, name a successor before the departure and review in six months, with cards.
**Defensible answer B.** Hire the consultancy for a different purpose: 60 days, for the commitment decision and the handover of knowledge, with payment tied to those deliverables. It wins if nobody in the company is able to do this.

| Criterion | Points |
|---|---|
| shows that the three scores cannot be compared, and why | 2 |
| anchors the plan in the decision with a deadline | 2 |
| separates certain use from uncertain, instead of all or nothing | 2 |
| treats the manager's departure as the main risk | 2 |
| answers the board with respect, and offers another measure | 1 |
| says what would change their mind | 1 |

Anyone who argues over whether the right score is 1.7 or 2.4 loses points.
:::

## A viable research project
**Question.** In Brazilian companies, in what order are FinOps practices adopted, and is that the order the models assume?

**Method.** A short questionnaire to a hundred companies, on the *presence or absence* of twelve concrete practices and the year each one began. Nothing about levels. Test whether the answers form a cumulative scale, in which those with the rarest practice also have the most common ones. Compare the order found with that of earlier publications.

**Data.** Ask for evidence of three practices drawn by lot per company. The confirmation rate becomes a result of the study.

**Threats.** Those interested in FinOps answer, and companies with no practice at all vanish from the sample. Memory of the year fails. A single cut in time shows association, and not cause.

**What you learn either way.** If there is a common order, the model gains a basis it lacks today. If there is not, it loses the right to prescribe the next step.

# lembrar
## The debate: throw it away or mend it?
::: debate Throw it away
Forty years of criticism have not changed the essentials. The stages are assumed, the scale is fragile, and the evidence that climbing steps improves results is thin outside software. A list of stalled decisions does the job without the theatre.
:::

::: debate Mend it
A shared vocabulary has value. "This is still manual" opens a conversation that a risk spreadsheet does not. The Copenhagen thesis shows one possible repair: replacing the single ladder with **necessary conditions** and with **combinations** that lead to the same place [@lasrado2018, p. iv].
:::

This lesson's position is in the middle. Use the three names to *describe* a capability, in one sentence, with evidence and a date. Do not use them to compare companies. Do not use them to choose the next step. That choice belongs to the stalled decision, to what it unblocks and to the cost of upkeep.

## What is still not known
::: aberto Does FinOps maturity improve results?
**Why it is open.** The review of 47 studies on business processes names the lack of economic proof as one of its central themes [@smajli2024]. On FinOps, what we found was one study of six companies, which measures level and does not measure results [@manurung2026].
**How to investigate.** Follow for three years companies that adopt a practice on different dates, with cost per unit of value as the outcome.
**Threat.** Companies that are doing well have the slack to adopt practices. The cause may run the other way.
**What would change the conclusion.** A clear gain in going from automated to highly automated, and not only in the first climb.
:::

::: aberto Which dependencies are real?
**Why it is open.** The arrows between capabilities come from practitioners. The order observed in six companies does not match the one that is taught [@manurung2026, p. 715].
**How to investigate.** Necessary condition analysis: look for companies with B and without A. A dozen well-documented cases bring a necessity down.
**Threat.** "Having allocation" means different things in each place.
:::

::: aberto How long does a capability last?
**Why it is open.** The best data comes from textile plants, with half the practices lost in nine years [@bloom2020]. In cloud, where tools and teams change faster, we found no measurement in this search.
**How to investigate.** Assess the same practices again, with evidence, every six months, and record every change of person.
:::

## If you are the whole team
Many people read about maturity alone, in a company where FinOps is a Friday afternoon task. The three-level model is little help there, and three rules help more.

Choose **one** decision per quarter. Do by hand whatever will happen only once: automating a question nobody will repeat is waste, neatly done. And write one page on how you do it, because the greatest risk to a one-person practice is the person.

Staying at the entry level, with the right decision made and the page written, is a complete piece of work.

## Four ideas to take away
**The decision comes before the capability.** With no stalled decision, there is no next step.

**Add up what it unblocks.** A modest capability that opens the way for others can be worth more than the most profitable one on the list.

**Draw the target from the question.** Eighty per cent is other people's sample. Your mark is the one at which the answer stops changing.

**Every level pays rent.** Before climbing, say who keeps it going, who stands in and what will stand still.
