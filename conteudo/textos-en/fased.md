# ideia
## Phase D receives a demand and hands back a commitment
The earlier phases delivered a promise, a process, data and applications. Phase D asks: **what must the technology withstand for all this to stand up, and what do we already have that can take it?** Its product is a pair of portraits, today's and the destination, with the distance between them written down.

The official TOGAF text asks for registration. We tried to open the Phase D page on 29 December 2026, and it led to the sign-in screen. This lesson, then, has not read it. What is said about it here comes from two places: the public pages of The Open Group, and academic work by people who did read it.

Gabriel Chequer, in a master's dissertation at PUC-Rio, numbered the activities of the cycle in version 9. Those of Phase D form a recognisable sequence: choose reference models, describe the present situation, describe the destination, compare the two, list candidate components for the plan, resolve the effects on the company as a whole, review with stakeholders and finalise [@chequer2013, p. 52-53, 62-63]. Sunil Kempegowda, in a thesis at the University of Technology Sydney, sums the phase up as identifying the technology and developing its architecture. And he places the search for **products** on the market in the next phase, E [@kempegowda2018, p. 90].

That split surprises many people, because almost every Phase D meeting starts with a product. On Kempegowda's reading, D decides that "a queue with guaranteed delivery" is needed, and E asks who sells one. In practice the two conversations mix, and the first pass mixed them. What must not be lost is the order: the need first, the brand afterwards.

Chequer shows what happens when the phase is skipped. He compared the cycle with the process a university laboratory used to design information architectures. Of the activities he judged necessary in the technology phase, four in all, none had a counterpart in the laboratory's process [@chequer2013, p. 113-114]. Data and applications were there. The machine it would all run on was not. It is a single case, and it portrays a common hole.

## Requirement, standard and product are three things
Confusing the three explains a good share of bad choices.

::: definicao Three words this lesson keeps apart
**Measured requirement:** a demand with a number, a condition and a way to check it. "95 of every 100 requests arrive within 5 minutes, at the peak hour, measured on the way in and on the way out."

**Technology standard:** the answer the organisation has agreed to give to a family of similar requirements, so as not to decide again on each project. "Events between two systems use a managed queue."

**Product:** what is bought or installed to meet the standard. It has a brand, a version, a price and an end of life.
:::

The definitions are this lesson's own. Each word changes at its own pace. The requirement changes when the business changes. The standard changes when the family of requirements changes, or when a better answer appears. The product changes when the supplier wants. Whoever writes the product name in place of the standard ties the rule to another company's pace.

TOGAF itself offers an example of ageing. The technical reference model, which sorted platform services into a taxonomy, is now a separate guide, published in 2017. The public page describes it as **historical** content, still useful for compatibility with older software and hardware [@g175]. If even the catalogue of those who make standards grows old, so will yours.

```svg alt="Three stacked bands joined by arrows: requirement, 95 in 100 within 5 minutes; standard, managed queue for events; product, brand and version. Beside each, who makes it change" legenda="Go down to choose and up to justify. A product with no standard above it is a taste. A standard with no requirement above it is a habit."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="14" y="14" width="232" height="60" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="130" y="39" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Requirement</text><text x="130" y="61" font-size="15" text-anchor="middle" fill="#b9c5d2">95 in 100 within 5 min</text><text x="262" y="41" font-size="15" text-anchor="start" fill="#b9c5d2">changes with</text><text x="262" y="62" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">the business</text><path d="M130 74V96" stroke="#a9bdd3" stroke-width="2.5"/><path d="M130 106l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="106" width="232" height="60" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="130" y="131" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Standard</text><text x="130" y="153" font-size="15" text-anchor="middle" fill="#b9c5d2">events use a queue</text><text x="262" y="133" font-size="15" text-anchor="start" fill="#b9c5d2">changes with</text><text x="262" y="154" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">the family</text><path d="M130 166V188" stroke="#a9bdd3" stroke-width="2.5"/><path d="M130 198l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="198" width="232" height="60" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="130" y="223" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Product</text><text x="130" y="245" font-size="15" text-anchor="middle" fill="#b9c5d2">brand and version</text><text x="262" y="225" font-size="15" text-anchor="start" fill="#b9c5d2">changes with</text><text x="262" y="246" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">the supplier</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M130 74V106"/></circle></svg>
```

## Who writes the requirement the technology obeys
Common sense says the requirement arrives ready from the business. David Ameller and colleagues went and asked. They interviewed 13 architects about who decides the requirements that are not functions, such as deadline, security and availability, which kinds matter, how they are written and how they are checked [@ameller2012]. We read only the abstract, and it does not give the answers. The question teaches something already: someone decides the "5 minutes", and it is not always the person who waits in the queue.

The Software Engineering Institute at Carnegie Mellon University proposed a workshop to settle this early, before there is any architecture. People from several areas tell **scenarios**: something happens, under a certain condition, and the system reacts in a way that can be measured. The authors insist on the last part. Saying that the system will be modified to take a new component tells you nothing, because with enough time and money any change is possible. Saying that the swap fits in less than two weeks of one person's work forces the architecture to be one way and not another [@barbacci2003, p. 4].

That is the difference between a wish and a measured requirement. The phrase "deliver within 5 minutes", from the first pass, is almost there. Two things are missing: for how many requests, and at what time of day. The part "Watch it unfold" shows that those few words change the size of the machine by almost half as much again, and at the strict end nearly double it.

## What a standard is, according to those who study standards and according to the law
Stefan Timmermans and Steven Epstein reviewed what sociology has written about standardisation. The abstract points to a theme that computing tends to ignore: standards are tools for organising people's lives, they meet resistance, they take work to function and they produce effects nobody asked for. The authors recommend looking at each case closely instead of treating all standardisation as progress or as oppression [@timmermans2010].

Economics comes in by another door. Joseph Farrell and Garth Saloner asked whether the benefits of a standard can trap a whole industry in an outdated option when a better one exists. In their model, if everyone knows what the others prefer and prefers the same thing, no. When information is incomplete, it can happen: each waits for the other to move [@farrell1985]. The technical name is **excess inertia**. Inside a company it has a familiar voice: "we would change, if the others did".

And Brazilian law has a working definition better than many a manual's. Law 14.133, on public procurement, says what a standardisation process must contain: a **technical opinion**, with performance, earlier contracts, cost and maintenance conditions; a **reasoned decision** by an authority, which adopts the standard; and a **summary of the justification**, published on an official site [@lei14133, art. 43]. It also allows one body to adopt another's standard, provided it says why it fits **and what risks it brings**. The rule applies to public purchasing. Copied into a private company, it already cures three ailments: a standard with no study, a standard with no owner and a standard nobody can find.

| Question | Economics | Sociology | Law 14.133 |
|---|---|---|---|
| Why have a standard? | Compatibility and scale | Making things comparable and people coordinated | Compatibility of specification and performance |
| What is the worry? | Being stuck with the worse one through mutual waiting | Unforeseen effects on those who carry it out | Choosing a brand with no reason |
| What does the view ask of you? | A way to agree on the change | Observing real use | Study, signature and publication |

The third row is this lesson's reading.

## Neighbours that look after one piece
Scoring options and testing whether the choice survives other weights is the subject of [aula:ponderar] and [aula:matrizestilo]. The price of depending on a supplier is in [aula:lockin]. The cost of running several kinds of database, in [aula:poliglota]. Making or buying, in [aula:makebuy]. Standards nobody looks after, and how to clear them out, in [aula:antiea]. This lesson keeps the middle of the road: from measured requirement to standard, the price of having and of not having one, and what to do with those who need to leave it.

# imagine
## The sign on the bridge is a standard, and somebody worked it out
**Where it is right.** The sign does not argue about taste. It rules out before the sum, and it holds for vans, tractors and removal lorries. Nobody recalculates the bridge at each crossing. That is the service a good standard gives.

**Where it misleads.** The bridge does not change because the co-operative has grown. The "5 minutes", on the other hand, was written by somebody in a meeting, and may be too strict or too loose. Before obeying a technology sign, ask who nailed it up and what sum they did.

**What it hides.** There is a third way out besides changing the van or giving up the farm: making two trips with half a load. The limit was on weight **per crossing**, not on vegetables per day. Many an option that was "ruled out" returns to the table when the requirement is read with that care. The hourly batch is about to go through this.

And the story does not say who crosses on foot. If one day a three-tonne tractor turns up with special permission, somebody will have to stand by the bridge and watch. The exception carries that cost, and the request seldom mentions it.

# preveja
## "We chose by the requirement" is what everyone says, and it is nearly always partly true
Jonas Fritzsch and colleagues, of the University of Stuttgart, asked 558 software professionals what weighs most when choosing the technology for a project. On a scale from 1 to 4, system requirements had the highest mean, 3.54. Next came what the team already knows, 3.06. Fashionable technologies got 1.72 [@fritzsch2021, p. 5].

In the same survey, 82% agreed that using fashionable technology at work makes them more attractive to other employers. And about 20% admitted that their team had once chosen a fashionable technology knowing it was not the most suitable [@fritzsch2021, p. 5]. One in five, on a question nobody enjoys answering.

The authors named the phenomenon résumé-driven development and describe it as a dynamic that may feed itself: the advert asks for the fashion because it thinks people want it, and people learn the fashion because the advert asks for it. Both sides say they value experience with established technology more [@fritzsch2023, p. 4].

::: limite What these numbers allow us to say
About 90% of the answers came from Germany, 102 were from students, and the survey shows associations, not causes. Only 43% said their team chooses technology freely, which changes the meaning of the other answers [@fritzsch2021, p. 7-8].
:::

The useful reading for the meeting room is not "Caio wants to decorate his CV". It is that career interest exists, is legitimate and needs a place of its own. A team that learns new things only by smuggling them into a project will smuggle. A learning budget, kept apart from the choice, removes the motive.

## Those who choose a small part look at dozens of things, with no method
Enrique Larios Vargas and colleagues interviewed 16 people from 11 companies and then heard another 115 on how they choose code libraries. They found 26 factors, technical, human and economic, used in an improvised way [@larios2020]. The licence weighs heavily for 45% of people. The opinion of other teams in the organisation, for 4%. The customer's, for 7% [@larios2020, p. 7-8].

These are smaller choices than those of Phase D, and the clue still helps. People who choose close to the code see what hurts on Monday. Almost nobody there is thinking about who will run eight different technologies three years from now. That sum does not appear because it belongs to nobody. Phase D exists so that it belongs to somebody.

## Three guesses to write down before you go on
Write your answer and check it later.

1. The bank replaced "within 5 minutes on average" with "95% within 5 minutes". How much more capacity does that demand: 5%, 20% or close to 50%?
2. The batch breaks the 5 minutes. Is that true of **any** batch?
3. Do projects required to follow the company's architecture start faster or slower than the others?

The first two answers are in the next part. The third is in "What has been measured about standardising", in the part on what goes wrong.

# rodar
## "Within 5 minutes" is four different requirements
Iara read the requirement aloud, and the room understood that it had understood. Each person heard something: on average, nearly always, always, or "when it is not payday". Let us put numbers to it.

At the peak, 40 requests an hour arrive. The queue delivers to the core system, which handles one request at a time. How many does it need to handle an hour?

The answer uses the oldest queueing model there is, with random arrivals, variable handling time and a single server. Call $\lambda$ the arrival rate and $\mu$ the handling rate. In this model, the total time of a request, from arrival to departure, exceeds $t$ with probability

$$ \Pr[T > t] = e^{-(\mu - \lambda)t} $$

For a fraction $p$ of requests to finish by $t$, we need $1 - e^{-(\mu-\lambda)t} \ge p$. Isolating $\mu$:

$$ \mu \ge \lambda + \frac{\ln\frac{1}{1-p}}{t} $$

With $\lambda = 40$ an hour and $t = 5$ minutes, which is one twelfth of an hour:

| What the room agreed | Capacity needed | Share of time busy |
|---|---|---|
| Within 5 minutes on average | 52 an hour | 77% |
| 90 in every 100 within 5 minutes | 68 an hour | 59% |
| 95 in every 100 within 5 minutes | 76 an hour | 53% |
| 99 in every 100 within 5 minutes | 95 an hour | 42% |
| All of them, with no exception | no capacity guarantees it | |

Between "on average" and "95 in 100", capacity rises from 52 to 76, close to 46%. That answers the first guess. The last row deserves a pause: in this model, the chance of a delay never reaches zero. Whoever writes "always" writes a requirement that no technology meets, and a supplier who promises to meet it is selling something else.

```svg alt="Three bars: 52 an hour for the average, 76 for 95 in 100 and 95 for 99 in 100, with a dashed line at 40, what arrives" legenda="The dashed line is what arrives. The distance from it to the end of the bar is the slack. The stricter requirement buys slack, not speed."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">requests an hour the queue must handle</text><text x="98" y="69" font-size="15" text-anchor="end" fill="#e6edf3">on average</text><rect x="108" y="46" width="124.8" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="242.8" y="69" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">52</text><text x="98" y="119" font-size="15" text-anchor="end" fill="#e6edf3">95 in 100</text><rect x="108" y="96" width="182.16" height="34" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="300.15999999999997" y="119" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">76</text><text x="98" y="169" font-size="15" text-anchor="end" fill="#e6edf3">99 in 100</text><rect x="108" y="146" width="228.72" height="34" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="346.72" y="169" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">95</text><path d="M204.0 38V200" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 5"/><text x="204.0" y="220" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">40 arrive</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#e6edf3">Whatever passes the line is paid slack.</text></svg>
```

The right-hand column tends to alarm those who pay. A machine busy 53% of the time looks like waste. It is the price of the deadline. Cutting "what sits idle" without rereading the requirement is a quiet way of changing the requirement.

::: limite How far this sum goes
It assumes independent arrivals. Payday, a campaign or another system's outage makes requests arrive together, and then more slack is needed. Use the sum to learn the order of magnitude and which questions to ask. To sign a contract, measure a real week. The relation between queue, time and quantity in progress is in [aula:littleproc].
:::

## The deadline rules out an interval, not a whole family
Davi lost the batch on the first pass. Let us do the sum nobody did. With the hourly batch, a request arriving at random waits between 0 and 60 minutes. The chance of waiting up to 5 is $5/60$, about 8%. The average wait is 30 minutes, and 5 in every 100 wait more than 57. Ruled out, no argument.

Now suppose a batch **every 4 minutes** that takes 30 seconds to run. The worst case is to arrive right after it leaves: 4 minutes of waiting and half a minute of handling, four and a half minutes. It meets the requirement. And it always does, with a guarantee the random queue does not give, provided everything fits in the 30 seconds.

What the requirement ruled out was "once an hour". What the room ruled out was "batch". Davi was partly right, and nobody noticed, not even him.

Does that change the decision? Perhaps not. A batch every 4 minutes runs 360 times a day, every departure can fail, and a slow one runs into the next. The team knows the nightly batch, not this one. The 3 for running it would drop. The point is another: **the option has to be ruled out for the right reason**. When the wrong reason goes into the minutes, the next team learns that "batch is no good", and the rule spreads to places where it would serve very well.

::: exemplo A question that rescues options
For each option the gate stopped, ask: "what **adjustment** would let it through, and what does that adjustment cost?". If the answer is "none" or "too much", the ruling is firm. If it is "changing a number in the settings", you were about to rule out the settings.
:::

## Two weeks of testing prove how much?
In the first-pass decision, one way out was to test the options with pretend requests, switching things off on purpose. It is an excellent idea, and it pays to know the size of the proof it gives.

Suppose the team brings the queue down 20 times and all 20 times the service comes back within the deadline. The temptation is to write "it works". What is known is less. If the true chance of failure were $q$, the chance of seeing 20 successes in a row would be $(1-q)^{20}$. The values of $q$ that still leave this result reasonable, with the usual cut-off of 5%, go up to:

$$ q = 1 - 0.05^{1/20} \approx 0.139 $$

Twenty successes in twenty are compatible with one failure in every seven outages. To claim, with 95% confidence, that recovery fails less than 5% of the time, you need 59 tests with no failure at all. For less than 1%, 299.

| Tests with no failure | Failure rate that cannot yet be ruled out |
|---|---|
| 5 | up to 45% |
| 20 | up to 14% |
| 59 | up to 5% |
| 299 | up to 1% |

There is a short cut to remember: divide 3 by the number of tests. It is good from about 30 repetitions onwards.

The conclusion is not to give up on testing. Twenty outages teach you where the alarm does not ring, which instruction is out of date and who lacks the password. No score from 0 to 3 would bring those discoveries. The conclusion is to write in the minutes what was seen: "20 outages, 20 recoveries", and not "recovery is reliable".

## What it costs to have a standard, and what it costs not to
Go up a floor. The bank does not have one system exchanging events, it has eight. And it has four ways of exchanging them: scheduled file, managed queue, event platform and a table shared in the database.

Each technology in use has a cost that does not depend on how many systems use it: somebody updates it, watches it, knows it and answers in the small hours. Call it the **cost of keeping**. And each system has a cost of working with a technology that is not the ideal one for it: adapting, waiting, going round. Call it **misfit**. The numbers are made up, in thousands a year.

| System | File | Queue | Events | Table |
|---|---|---|---|---|
| *Keeping the technology* | *60* | *120* | *300* | *80* |
| Proposal | 90 | 0 | 10 | 60 |
| Customer record | 40 | 10 | 20 | 30 |
| Risk | 80 | 10 | 0 | 70 |
| Cards | 70 | 10 | 20 | 50 |
| Collections | 20 | 20 | 40 | 40 |
| Customer notices | 60 | 0 | 10 | 50 |
| Accounting | 0 | 40 | 60 | 30 |
| Fraud | 140 | 90 | 0 | 120 |

There are 15 possible combinations of technologies to keep. Each system takes the least bad of those kept. The sums that matter:

| What to keep | Keeping | Misfit | Total |
|---|---|---|---|
| Queue only | 120 | 180 | **300** |
| Queue and file | 180 | 140 | 320 |
| Event platform only | 300 | 160 | 460 |
| Queue and events | 420 | 80 | 500 |
| Each system with its favourite | 480 | 40 | 520 |

Total freedom costs 520. The single standard costs 300. The difference of 220 is **the cost of having no standard**, and nobody receives that bill, because it is spread over eight budgets and a few bad nights.

Now look at the other side. Inside the 300 there are 180 of misfit. With freedom it would be 40. The extra 140 are **the cost of having a standard**, and it falls almost entirely in two places: 90 on Fraud and 40 on Accounting. The gain belongs to everyone. The pain belongs to two teams. If the meeting shows only the total, those two teams look stubborn. They are paying other people's bill.

```svg alt="Stacked bars of cost of keeping and misfit: queue only 300, queue and file 320, events only 460, queue and events 500, each its own 520" legenda="The plain part is what is spent on keeping the technologies. The dashed part is what teams pay for not using the ideal one. Going down the figure trades one for the other."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="120" y="12" width="18" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="144" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">keep running</text><rect x="262" y="12" width="18" height="16" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="286" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">misfit</text><text x="112" y="66" font-size="15" text-anchor="end" fill="#e6edf3">queue only</text><rect x="120" y="44" width="50.4" height="32" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="170.4" y="44" width="75.6" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="254.0" y="66" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">300</text><text x="112" y="116" font-size="15" text-anchor="end" fill="#e6edf3">queue + file</text><rect x="120" y="94" width="75.6" height="32" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="195.6" y="94" width="58.8" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="262.4" y="116" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">320</text><text x="112" y="166" font-size="15" text-anchor="end" fill="#e6edf3">events only</text><rect x="120" y="144" width="126.0" height="32" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="246.0" y="144" width="67.2" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="321.2" y="166" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">460</text><text x="112" y="216" font-size="15" text-anchor="end" fill="#e6edf3">queue + events</text><rect x="120" y="194" width="176.4" height="32" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="296.4" y="194" width="33.6" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="338.0" y="216" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">500</text><text x="112" y="266" font-size="15" text-anchor="end" fill="#e6edf3">each its own</text><rect x="120" y="244" width="201.6" height="32" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="321.6" y="244" width="16.8" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="346.4" y="266" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">520</text><text x="200" y="316" font-size="15" text-anchor="middle" fill="#b9c5d2">Thousands a year, made-up numbers.</text></svg>
```

This problem has a name and a history. People who plan warehouses face the same sum: opening a warehouse costs money, and so does every customer far from one. Gérard Cornuéjols, George Nemhauser and Laurence Wolsey studied the version in which a fixed number of sites is chosen, and proved that no short cut is guaranteed. A method that only looks up the value of combinations cannot be sure of the best one without a number of look-ups that explodes with the size of the problem [@cornuejols1980]. With 4 technologies there are 15 combinations, and it fits on a sheet. With 30, there are more than a billion. Start with one family of requirements, not with the whole catalogue.

## An exception has a price, and the sum fits on one line
The Fraud team asks for the event platform. The standard is the queue. What do you decide?

::: teorema When one more technology pays for itself
Let $S$ be the set of technologies kept, $c_i(S)$ the misfit of system $i$ with the best of them, and $F_j$ the cost of keeping technology $j$, which is outside $S$. Adding $j$ lowers the total cost if, and only if,

$$ \sum_i \max\{0,\ c_i(S) - c_{ij}\} > F_j $$

Moreover, the sum on the left never increases when $S$ grows.
:::

::: demonstracao
When $j$ is added, each system takes the smaller of $c_i(S)$ and $c_{ij}$. Its misfit falls by $\max\{0, c_i(S) - c_{ij}\}$. The cost of keeping rises by $F_j$. The total falls exactly when the sum of the falls exceeds $F_j$.

For the second part, take $S \subseteq S'$. With more options, the best misfit does not get worse: $c_i(S') \le c_i(S)$. So each term $\max\{0, c_i(S') - c_{ij}\}$ is less than or equal to what it was, and so is the sum.
:::

In the bank's sum, the event platform saves 90 for Fraud and 10 for Risk. That is 100, against 300 to keep it. As a **new standard**, the request does not pay. What would change that? Each new system similar to Fraud adds 90 to the sum. With one more, 190. With two, 280. With three, 370, and that passes the 300.

There is a trigger written with a number: *the platform returns to the table when there are three more systems that need to reread the history of events*. Compare it with "review when necessary".

The second part of the theorem explains a frequent quarrel. Whoever asks for the fifth exception complains that the first was better received. That is true, and it is fair: the more technologies the house keeps, the less each new one adds.

And Fraud? It pays 90 a year for a rule that benefits the others. There are three honest answers. Give the exception, with a date. Keep the rule and put part of the 90 in the common budget. Or hire the platform already run by another company, which trades the $F_j$ of 300 for a smaller monthly fee and a dependency. The dishonest answer is "everyone uses the queue" and nothing more.

::: limite What the table hides
Misfit in money per year is an estimate by those who want the exception or by those who want to refuse it. Ask both ends for the sum and show the range. The table also assumes that keeping two technologies costs the sum of the two. It nearly always costs more, because the same person cannot be on call for two things at once.
:::

## Open exceptions build up like water in a sink
The bank grants 12 exceptions a year, one a month. How many will be open five years from now? It depends only on how long each one lasts.

Every six months, 6 new ones come in. If the old ones expire after six months and a fraction $r$ is renewed, the number open follows $x_{n+1} = 6 + r\,x_n$, and settles at $6/(1-r)$.

| Rule in practice | Open after 5 years | Where it is heading |
|---|---|---|
| Expires in 6 months and ends | 6 | 6 |
| Expires in 6 months, half are renewed | 12 | 12 |
| Expires in 6 months, 90% are renewed | 39 | 60 |
| No date | 60 | grows without stopping |

```svg alt="Curves of open exceptions over five years: with no date it rises in a straight line to 60; with 90 per cent renewal it reaches 39; with half renewed it stays near 12" legenda="All three lines have the same 12 new exceptions a year. What changes is what happens at expiry. Near the start, the date seems to solve it alone."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M50 30V210H290" fill="none" stroke="#64748b" stroke-width="2"/><text x="42" y="161.0" font-size="15" text-anchor="end" fill="#b9c5d2">20</text><path d="M50 156.0H280" stroke="#22303f" stroke-width="1.5"/><text x="42" y="107.0" font-size="15" text-anchor="end" fill="#b9c5d2">40</text><path d="M50 102.0H280" stroke="#22303f" stroke-width="1.5"/><text x="42" y="53.0" font-size="15" text-anchor="end" fill="#b9c5d2">60</text><path d="M50 48.0H280" stroke="#22303f" stroke-width="1.5"/><polyline points="50,210 73,194 96,178 119,161 142,145 165,129 188,113 211,97 234,80 257,64 280,48" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><text x="286" y="53.0" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">no date</text><polyline points="50,210 73,194 96,179 119,166 142,154 165,144 188,134 211,125 234,118 257,111 280,104" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="9 5"/><text x="286" y="109.48590729619998" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">90% renewed</text><polyline points="50,210 73,194 96,186 119,182 142,180 165,179 188,178 211,178 234,178 257,178 280,178" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="3 5"/><text x="286" y="182.631640625" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">50% renewed</text><text x="50" y="232" font-size="15" text-anchor="middle" fill="#b9c5d2">today</text><text x="280" y="232" font-size="15" text-anchor="middle" fill="#b9c5d2">5 years</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#e6edf3">Open exceptions, with 12 new ones a year.</text></svg>
```

The third row is the one that deceives. There is a date. There is a review. And there is a renew button that almost everyone presses. The result heads the same way as the case with no date, only more slowly and with more meetings. **The date closes no exception. A person with money and a way back does.** That is why the renewal rate is the number to watch, more than the total open.

# linhas
## Line 1: the requirement on a card two people read the same way
The Carnegie Mellon workshop document splits a scenario into six parts: the source of the stimulus, the stimulus, the environment, the part of the system affected, the response and the response measure [@barbacci2003, p. 11]. The card below uses the six and adds four fields of our own, which are missed months later. The case is fictional.

| Field | Filled in |
|---|---|
| Source | The person who asked for the account |
| Stimulus | Finishes sending the documents |
| Environment | Working day, from 10 am to noon, up to 40 requests an hour |
| Part affected | The passage from checks to the core system |
| Response | The request reaches the core system, once only |
| Measure | 95 in every 100 within 5 minutes, counted weekly |
| Where it came from | Phase B: the nightly batch added two days to the wait |
| If it is not met | The promise of opening within 24 hours falls |
| Who can change it | Davi, operations, with the director of accounts |
| How to check | A clock on the way in and out; a report every Monday |

Three fields do the heavy work. **Where it came from** lets you argue about the number without arguing about the person. **If it is not met** separates mandatory from desirable: if the answer is "nothing happens", the requirement is not mandatory. **Who can change it** stops technology from loosening the deadline alone, in silence, when it gets expensive.

Notice "once only". Nobody had said that in the meeting. A managed queue may deliver the same event twice, and a repeated request opens two accounts. Writing the card brought out a requirement that the queue's 3 was hiding.

## Line 2: a requirement can belong to nobody, and somebody has to say whose it is
"Keep the evidence" scored 2 for the queue and 3 for the platform. The score pretends that evidence is a quality of the technology. It need not be. The team agreed on a separate archive, and the requirement came to be met by the **pair** of queue and archive.

This move is called allocation: sharing each requirement among the parts, so that together they meet it. It changes the comparison. The platform alone should be compared with the queue **plus** the archive **plus** the routine that checks whether the two agree.

| Requirement | Queue alone | Queue and archive | Platform |
|---|---|---|---|
| 95% within 5 minutes | Queue | Queue | Platform |
| Once only | Nobody | Core system, which refuses repeats | Core system, which refuses repeats |
| Evidence for 5 years | Nobody | Archive | Platform, if retention is contracted |
| Checking that nothing vanished | Nobody | Daily routine, Davi | Daily routine, no owner |
| Who answers in the small hours | Team | Team | Nobody |

Read the columns looking for "nobody" and "no owner". Those are the holes. A column with no hole and a higher cost is usually better than a cheap one with two. And look at the second row: the platform does not solve repetition either. A requirement that fails in every option does not help you choose, and still has to be solved.

The 5-year period belongs to the case. A real retention period depends on the rule that governs the document, and the legal team answers for it.

## Line 3: knowing how to run it can be measured too
"The team can operate it" was the most debated score, and the least defined. Four questions turn it into fact:

1. How many people have already recovered this technology from an outage, real or in training?
2. How many are needed so that nobody is on call for more than one week a month?
3. Is there a written instruction, and has somebody who did not write it managed to follow it?
4. If the person who knows most leaves, how long until the next one reaches the same point?

On the first question the platform has zero. The 0 was not pessimism on Davi's part. It was a count.

Here lives the best defence of a standard. Eight systems on the same queue mean that the same four people see the failure happen in eight places, learn once and respond faster. It is an argument from scale, and the next part shows that the proof of it, in the research, is more modest than the argument.

## Line 4: the cost has a part that is not in the proposal
The supplier shows the monthly fee. Missing are the time of those who run it, the separate archive, the checking routine, the version upgrade and the exit. Sums like that, over years, are the subject of [aula:tco]. For Phase D, one rule: **compare options that meet the same requirements**. Adding the archive to the queue before comparing it with the platform is an obligation, not a detail.

## Lines 5 to 7: from the requirement to the standard, in five steps
The last three lines are options. Where did they come from? In the meeting, from people's heads. A safer path goes down in five steps and writes each one down.

| Step | Question | At the bank |
|---|---|---|
| 1. Measure | What number, under what condition? | 95% within 5 minutes, 40 an hour |
| 2. Translate | What does that demand of any solution? | Capacity of 76 an hour, a departure every few minutes, safekeeping of undelivered events |
| 3. Group | Which other systems have a similar demand? | Proposal, Customer record, Risk, Cards, Collections and Notices |
| 4. Choose the class | What kind of technology serves the group at the lowest total cost? | Managed queue |
| 5. Choose the product | Who supplies it, for how much, with what way out? | Phase E |

Step 3 is what turns a choice into a standard. Without it, each project is right on its own and the whole is wrong. Step 2 is the most skipped. In it, the business phrase becomes a technical demand, still with no technology name. It is the best place to disagree, because nobody has a favourite between "76 an hour" and "80 an hour".

Mohamed Soliman and colleagues studied technology decisions on a large programming forum and point out that they are among the most frequent architecture decisions, with an effect that is hard to undo later [@soliman2016]. We read only the abstract. Frequent and hard to undo: that is the combination that justifies deciding once per family, and not once per project.

## The whole standard fits on one page
This is the standard card that comes out of the meeting. Its first three fields match what Brazilian law asks of a public body: a study, a signed decision and a published summary [@lei14133, art. 43]. The case is fictional.

| Field | Filled in |
|---|---|
| Why it exists | Eight systems exchange events in four ways; keeping all four costs more than standardising. Study attached, with the cost table |
| What it decides | An event from one system to another, with a deadline of minutes, uses a managed queue |
| Who decided, and when | Technology board, 12 January 2027 |
| Where it applies | Events between two internal systems, up to 500 an hour |
| Where it does **not** apply | Queries answered on the spot; loads for analysis; more than three readers of the same event |
| Which requirements it meets | 95% within 5 minutes; event kept for up to 4 days if the destination goes down |
| Which requirements it does **not** meet | Long-term evidence; single delivery. See the mandatory complement |
| Mandatory complement | Evidence archive; destination that refuses repeated events |
| Today's product | Chosen in Phase E; may change without changing the standard |
| Who helps | Integration team, channel and hours |
| How to leave it | Exception card, answered within 5 working days |
| Who pays the misfit | The common budget covers half, up to the approved limit |
| When to review | 12 January 2028, or when there are three more systems like Fraud, or with three exceptions for the same reason |

The fields with **not** are the most valuable, and almost every standards document forgets them. A standard with no boundary becomes the answer to everything. Most of the exceptions it then generates are cases where it should never have applied.

## The exception fits on one page too
A good exception is a small contract. Whoever asks gains freedom; in return, they leave in writing the risk, the date and the way back.

| Field | Good exception | Bad exception |
|---|---|---|
| Which rule | Events standard, version 1 | "The IT standard" |
| Which requirement the standard does not meet | Reread 90 days of events to investigate a fraud | "Not suitable" |
| What was tried | Queue with archive; the search took 6 hours | Blank |
| What will be used | Event platform run by a third party, for Fraud only | "A modern solution" |
| Risk, and who accepts it | Only one person can run it; the risk director accepts until December | "Low" |
| What reduces the risk | Contract with 24-hour support; two people in training | Blank |
| Expires on | 15 December 2027 | "When possible" |
| What happens at expiry | Either it becomes a standard, with a study, or Fraud returns to the queue; the money for the return is set aside | "Reassess" |
| Who answers for it | Name, post and deputy | "The department" |
| How many times renewed | 0. The second renewal goes up one level of authority | Not recorded |

What happens at expiry and the renewal count are the fields that bend the curve of the sink, seen in "Open exceptions build up". Renewing has to cost a little more than resolving.

David Barron and Todd Rakoff, of Harvard, defend something that helps to take the guilt out of the word exception. They studied statutes in which the United States Congress writes the rule and already authorises the agency to waive it. The detailed rule serves as a **baseline**: whoever departs from it has to show in relation to what, and the result can be compared. They acknowledge the danger on the other side, that of the legislator striking a strict pose with a rule known to be one nobody will keep [@barron2013, p. 269-270]. Carrying this over to a company is our step, and it fits well: a standard with recorded exceptions tells you more than a standard "with no exceptions" that everyone quietly goes round.

## The exception that arrives already announced
A fictional radio and television broadcaster has the card above, with an answer within 5 working days. Election coverage is five weeks away. The chief executive, Anselmo, comes back from a trade fair and says in Monday's meeting: "we're going to use the transcription tool I saw. I've already spoken to the supplier". It is outside the standard. There is no card.

Berenice, the principal architect, has another sheet in the drawer. In March the picture archive, a team of three, asked for a similar tool to transcribe old tapes. They sent the card complete. They got a no in five days: "there is a standard".

**What the chief executive sees.** An election is covered once every two years. The newsroom lost the last one to a faster competitor. Five days look like an eternity to the person who answers for the audience figures.

**What Lourdes, from the archive, will see.** That the rule exists for those who do not meet the chief executive in the lift.

Berenice went to look at the year's register before speaking to either of them.

| Who asked | Requests | Approved | Average wait |
|---|---|---|---|
| Directors | 7 | 6 (86%) | 2 days |
| Teams | 17 | 5 (29%) | 19 days |

The table does not prove favour. Directors may bring better or more urgent cases. It proves that someone needs to look.

### Treating people equally is not giving them the same answer
David De Cremer tested, in three experiments, what happens when a leader applies procedures now one way, now another. The inconsistent leader was judged less fair. And people were left unsure of their own worth, above all those who already felt little valued [@decremer2003]. The damage goes beyond the request that was refused.

The hasty lesson would be to take judgement off the table: a blind rule, the same for all. Esther Duflo and colleagues have a finding that makes that way out uncomfortable. With the environmental agency of a state in India, they doubled the inspections in one group of factories and required the extra visits to be drawn by lot. The factories improved a little. In the authors' model, an inspection chosen by the agency itself cut three times more pollution than one drawn by lot, because the agency knew where to look for the serious cases. And that was with information the authors themselves call poor [@duflo2018]. Informed human judgement was worth more than mechanical equality.

We read both abstracts. The first is laboratory work, and the second is about factories. Together, they suggest a design that is ours: **the same card, the same deadline and the same questions for everyone; and different answers when the cases differ, with the reason in writing.**

### What Berenice tells the chief executive
Signing after the fact solves Monday and buries the card. Refusing in the name of the rule ignores that the case may be a good one. She chooses the usual door, opened faster than usual:

"The answer comes out in five working days, as for everyone. I need three things that only you have: what the newsroom cannot do with the standard, who accepts the risk, and what happens to the contract after the election. I'll sit down with someone from the newsroom this afternoon to fill it in. And I'm going to reopen the archive's request, because the reason is similar. If I approve yours and do not reread theirs, the next card will never arrive."

Anselmo did not like the deadline. The exception was approved on the fourth day, until 30 November, for the election. The archive's request, reread, got another no, this time with the reason: the tapes hold the voices of people who did not authorise their being sent to an outside supplier. Lourdes gained a reason she can argue with and an alternative on trial.

**The price.** The newsroom lost four days of training out of a calendar of twenty-five. Berenice spent credit with the chief executive that she will not recover this year. And a well-explained no is still a no: Lourdes goes on transcribing tapes by hand.

::: exercicio The corridor request
A director meets you at the coffee machine: "I need that tool by Friday, we'll sort out the paperwork later". In the queue there are two requests from teams, eight days old. Write what you answer there and then, in up to four sentences, and what you do about the queue.
:::
::: solucao
One version: "I can give you an answer in five days if the card arrives today, and I'll help to fill it in. If Friday is the real limit, tell me what happens on Friday. There are two requests ahead of it, eight days old, and they will be answered before yours or together with it." As for the queue: answer both teams by tomorrow, even if the answer is a question. The deadline you defend in front of the director has already been broken with them.

**Marking, from 0 to 5.** Same card and same deadline, without a sermon (1). Asks what harm the date really holds (1). Notices that the late queue weakens the rule itself, and mends it (2). Offers help with filling in (1).
:::

**One step up.** A principal publishes the table by origin of the request every six months, before someone else puts it together for her. Anselmo can do more than that in one sentence, the following Monday: "I filled in the card, it took twenty minutes, and the field about the way out made me change the contract". Without meaning to, he had taught that the rule was for other people. He is the only one who can unteach it.

## What Brazilian law teaches about naming a brand
A private company can write the product name into the standard without explaining itself. A public body cannot. Under Law 14.133, naming a brand or model when buying goods is exceptional and requires formal justification. The grounds include the need to standardise, the need to stay compatible with what already exists, and the case in which only that brand, sold by more than one supplier, meets the need [@lei14133, art. 41, I]. The same law allows a sample or proof of concept to be required, if the tender documents provide for it [@lei14133, art. 41, II].

Read the grounds as questions for any committee: is the brand here because it standardises, because it matches what we have or because only it will do? A fourth answer, "because we like it", is not in the law. This is not legal advice; in public purchasing, the body's own legal advisers decide the wording.

# quebre
## The mandatory standard that almost everyone broke
In 2013, Brazil's National Council of Justice established the Electronic Judicial Process, known as PJe, as the system of the Brazilian courts. The rule had a timetable, with 100% deployment between 2016 and 2018, depending on size. It banned creating or contracting any other system. And it had a way out: the Plenary of the Council could waive the rule for a court, at the court's request, because of local circumstances [@cnj185, art. 34, 44 and 45].

On paper, it is a standard with a well-drawn exception. The Federal Court of Accounts, the national audit body, went to look, in an audit decided in July 2019.

- The courts used **155 systems** connected with the handling of cases, not counting the Supreme Court, in September 2017 [@tcu2019, p. 9].
- There were **four different systems called PJe**, with distinct architectures and data models [@tcu2019, p. 12].
- Among the courts that used something else, **one** had the Plenary's waiver, that of the 4th Region [@tcu2019, p. 13].
- The waste from duplication and poor integration was estimated at no less than R\$ 374 million between 2013 and 2017, in the federal sphere alone [@tcu2019, p. 28].

One recorded exception and many in fact. The hasty reading is "nobody was punished". The report tells a more uncomfortable story. In 2018, the federal courts asked 10,598 users what they thought of the systems. The satisfaction index for PJe was 37.9%. For e-Proc, maintained by the very court that held the waiver, it was 78.3% [@tcu2019, p. 21-22]. The Federal Justice Council itself cited technical problems with PJe when it adopted e-Proc in one of its bodies [@tcu2019, p. 21].

Those who left the standard left, in part, because the standard did not meet the requirement.

The audit names causes that serve any company. The committee that was to look after the standard met less and less. More than 80% of the contributions to the public consultation were disregarded, with no reason recorded. And the targets measured the **delivery of the product**, not whether the problem had improved [@tcu2019, p. 24-26].

::: limite What this case does not prove
The satisfaction survey heard users of the federal courts, not a sample of the whole country. In the labour courts, which use their own version of PJe, satisfaction among those who work in the courts was about 72% in 2017, and among outside users 61% [@tcu2019, p. 23]. The National Council of Justice said it did not recognise the federal courts' survey and asked for it to be taken out of the report; the audit court refused [@tcu2019, p. 30, 44]. So "PJe is bad" is not a conclusion. And the R\$ 374 million is the audit team's estimate, with the systems it managed to identify.
:::

## How to declare conformance without conforming
Inside the same report there is a lesson on measuring adherence. Besides the single system, there was a standard for **exchanging information** between systems, with six operations. The federal courts had a target of 80% of systems adhering by 2018. Doubt arose over what adhering meant. The approved answer: a system counts as adhering if it uses **one operation, of any version** [@tcu2019, p. 15].

With that yardstick, you can hit the target and not talk. The office of the Attorney General exchanged data with 45 judicial bodies. All of them allowed queries. A third, 15 of them, allowed serving notices and filing petitions [@tcu2019, p. 14]. For the people using them, the other 30 met the standard in the report and not at work.

The rule to keep: define conformance by what the user can do. "Implements the standard" is a supplier's phrase. "The lawyer files without leaving her own system" is a test.

## The standard moved: from the product to the fit
In September 2020, the policy changed. A new resolution created the Digital Platform of the Judiciary and kept PJe as the **priority** system. The rest of the rule changed in nature: the platform works as a model of convergence, with a repository of solutions available to all electronic case systems, and sets standards for development, communication and authentication [@cnj335, art. 1 to 4]. The articles that imposed the single system were revoked [@cnj185]. It became forbidden to contract a private system that creates dependency on the supplier and cannot be shared [@cnj335, art. 5].

```svg alt="Two panels. On the left, 2013: one product, the national PJe, with variants and other systems outside the rule. On the right, 2020: PJe, eProc and SAJ connected to shared services" legenda="On the left, the rule says which program to use. On the right, it says how the programs fit together. What the audit counts changes too."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="100" y="26" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">2013: a product</text><text x="300" y="26" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">2020: a fit</text><path d="M200 12V226" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 5"/><rect x="24" y="44" width="152" height="44" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="100" y="71" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">national PJe</text><rect x="24" y="124" width="72" height="44" rx="8" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 4"/><text x="60" y="151" font-size="15" text-anchor="middle" fill="#e6edf3">variants</text><rect x="104" y="124" width="72" height="44" rx="8" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 4"/><text x="140" y="151" font-size="15" text-anchor="middle" fill="#e6edf3">others</text><text x="100" y="196" font-size="15" text-anchor="middle" fill="#b9c5d2">whoever differs</text><text x="100" y="216" font-size="15" text-anchor="middle" fill="#b9c5d2">breaks the rule</text><rect x="212" y="44" width="54" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="239" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">PJe</text><path d="M239 88V122" stroke="#a9bdd3" stroke-width="2.5"/><rect x="272" y="44" width="54" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="299" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">eProc</text><path d="M299 88V122" stroke="#a9bdd3" stroke-width="2.5"/><rect x="332" y="44" width="54" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="359" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">SAJ</text><path d="M359 88V122" stroke="#a9bdd3" stroke-width="2.5"/><rect x="212" y="124" width="174" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="299" y="151" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">shared services</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M299 88V122"/></circle><text x="300" y="196" font-size="15" text-anchor="middle" fill="#b9c5d2">whoever differs</text><text x="300" y="216" font-size="15" text-anchor="middle" fill="#b9c5d2">has to fit in</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">The audit changed too: it counted</text><text x="200" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">systems, then it measured integrations.</text></svg>
```

The standard stopped saying **which program** to use and began to say **how the programs fit together**. It is the swap Phase D can make beforehand, instead of seven years later.

Did it work? The Council's own audit, with 90 courts in 2022 and 2023, gives a mixed portrait. Fifty-three of them, 59%, had all the shared services integrated. Twenty-seven, 30%, also watched whether one of these, the data extraction service, was up. Five had integrated none [@cnjaca, p. 9-10]. As for the 117 projects for new modules, compliance with the shared development criteria stood at 30.5% [@cnjaca, p. 31].

Integration moved forward. Sharing, much less. Standardising the socket settles the conversation between appliances, and persuades nobody to build together. That is another promise, with other incentives.

## More than three thousand waivers, and over one in three unread for ten years
The space shuttle Columbia broke up in February 2003, with seven people on board. The board that investigated the accident gave pages to the waivers of requirements. The list of critical items held 5,396 hazards; 4,222 were in the most serious category. Of those, **3,233 had waivers**, granted when the part could not be redesigned or replaced. More than 36% of these waivers had not been reviewed for ten years [@caib2003, p. 188-189].

Do the sums. That is 77% of the most serious items with a waiver, and at least 1,164 papers nobody had reread since the early 1990s. The board concludes that a system with thousands of items and waivers is very hard to manage, and that risk had grown with no vigorous effort to reduce it [@caib2003, p. 189].

The recommendation was not "do away with waivers". It was to change **who grants them**: an independent technical authority, owner of the requirements and of every waiver to them, outside the line that answers for the launch date [@caib2003, p. 193].

::: limite Do not take the example too far
The board did not say that a stale waiver brought the craft down. The number of waivers appears as a sign of a safety system losing its ability to see. Comparing that with a bank's queue would be disrespectful. What carries over is the mechanism: whoever is in a hurry cannot be the only person who waives the rule, and a waiver nobody rereads stops being a decision.
:::

## The date passed, and the equipment stayed on
Windows XP lost its maker's support. The British government gave the health service extra time, with temporary help until April 2015, and warned in writing that robust migration plans were essential. That is an exception with a date.

On 12 May 2017, the day of the WannaCry attack, about 5% of the service's equipment was still using XP. Part of the explanation is technical: the system came embedded in devices such as MRI scanners, which a hospital could not update alone [@nao2018, p. 18]. The Department had no formal mechanism for knowing whether organisations had followed the warning [@nao2018, p. 6].

The attack affected at least 80 of the 236 hospital trusts in England, and more than 19,000 appointments are estimated to have been cancelled [@nao2018, p. 6-7]. Now the detail that changes the lesson: **most of the infected machines were not running XP**. They ran Windows 7, which was supported, and lacked the patch [@nao2018, p. 10].

The case brings down two comfortable ideas. The first: "it has a date, so it is settled". The date had passed two years earlier. The second: "it is on the standard, so it is safe". The right version, uncared for, fell too. A standard says what to install. It does not install Tuesday's update.

NIST's catalogue of controls treats this soberly. The control on unsupported components says to replace them **or** to arrange another source of support. The text admits that in some cases replacement is not possible, and suggests lowering the risk by isolating the component from public networks [@nist80053, SA-22]. A good exception has that: what is done while the replacement does not come.

## The cheapest option, with the most gains and the most risk
The United Kingdom decided to replace the radio used by police, fire and ambulance crews, a dedicated network, with a commercial 4G mobile network. The plan compared three paths: staying on radio, the lowest risk; building a 4G network only for the public sector, the most expensive; or using the commercial network, the cheapest, with the most benefits, **and the riskiest** [@nao2016, p. 44].

Look with this lesson's eyes. The requirement existed, and it was vague. The services could stay on radio until the new network was "at least as good". The audit office warned in 2016 that defining this was complex and left room for disagreement [@nao2016, p. 9]. And the technology that would meet the hardest items did not yet exist to be bought:

- in July 2016 there was **no device** that would work on the new network, because its software standards were only starting to come into use [@nao2016, p. 23];
- talking directly from device to device, with no network, used in covert operations, would not be available for some time [@nao2016, p. 26];
- no country had done it on a national scale [@nao2016, p. 13].

The section that sets out the options shows that another country preferred to use commercial 4G first for data and leave voice for when the technology matured. The British programme looked at something similar and dropped it. And it **did not study** a slower timetable [@nao2016, p. 45].

The plan had the network operating in 2020. In March 2023, the same office counted about 2 billion pounds spent on the new network and 2.9 billion on keeping the old one since 2015, with no firm date to switch it off. The company hired for the group-talk software left, and nothing it had delivered would be used [@nao2023, p. 6]. The audit did not assign blame, and we follow its example.

What Phase D could have asked, with what was known in 2016:

| Question | Answer in 2016 |
|---|---|
| Is the mandatory part written with a number? | Partly; "as good as" was left open |
| Is it in operation, anywhere, at this size? | No |
| What still has to be invented? | Devices, priority on the network, adapted group talk |
| Can part of the value be delivered without the immature part? | Another country thought so, with data before voice |
| What does waiting cost? | It was not studied as an option |

"Cheapest" was true in the plan. The cost of what does not exist does not fit in the price column. It fits in the risk column, and a weighted sum tends to hide it, like the batch's zero on the first pass.

## What has been measured about standardising
After bad cases, it is fair to ask whether standards work. Three pieces of research, with different methods.

| Study | What it did | What it found |
|---|---|---|
| Boh and Yellin (2006) | Survey of companies on the use of architecture standards | Use helps to manage infrastructure, applications and data across units [@boh2006] |
| Foorthuis and others (2010) | 293 responses, mostly from the Netherlands | Helps to standardise and integrate; few see cost control [@foorthuis2010] |
| Beese and others (2022) | 249 managers, mostly from large European companies | More architecture management goes with less technical complexity [@beese2022] |

Foorthuis's is the most useful for anyone defending a standard tomorrow, because it has the good numbers and the bad ones. For 55.6%, architecture is a good instrument for standardising and integrating. For controlling costs, only 13.4% say so [@foorthuis2010, p. 9]. And the answer to the third guess: 51.3% say that projects required to follow the architecture start **more slowly**, and 10.4%, faster [@foorthuis2010, p. 10].

Those who write the standard and those who keep it do not see the same thing either. Among creators, 64.6% think it helps to standardise; among users, 47.6% [@foorthuis2010, p. 11]. Do not show the committee only the opinion of those who wrote it.

What makes a project follow? Three practices stood out in the analysis: checking projects for conformance, management speaking up for it, and **offering help** [@foorthuis2010, p. 1]. Fines and money prizes were rare, and 83.5% said they were never or seldom used [@foorthuis2010, p. 8].

In Beese's, the complexity of the organisation pulls on that of the technology, and the strength of the pull depends on architecture management: with little of it, the link is clear; with a lot, it vanishes [@beese2022, p. 12]. That means the standard holds back part of the mess a reorganisation creates. It does not mean that it cures the reorganisation.

::: limite All three measure perception, on a single day
They are questionnaires. The people who answer work in the field, and those with good management may also have money, time and calm. None drew lots to decide which companies would have a standard. "Goes with" is the right verb; "causes" is not. And of Boh and Yellin we read only the abstract.
:::

## Health care standardised earlier, and measured what technology only has opinions about
Hospitals and health systems have had standard lists of medicines for decades. The logic is that of Phase D: buy less variety, negotiate better, train once and open an exception when the standard does not fit. With one precious difference: there, what happened to each person is recorded.

In July 2021, the United States veterans' health service changed its standard inhaler. The new one had another medicine, a similar one, and **another way of being used**. Alexander Rabin and colleagues followed about 260,000 patients, comparing each one with themselves, in periods with one and with the other. Among those who switched, the period on the new standard had 10% more admissions for respiratory causes and 5% more emergency visits. In a second comparison, between those who switched and those who did not, mortality was the same [@rabin2025]. The study is observational, and nearly all the patients were older men.

Why did a change that was reasonable on paper turn out so costly? A second study, with part of the same team, heard 26 professionals and 12 patients. The answers read like the minutes of a technology project. The decision seemed to come from above and to be about cost. The explanation of how to use the device came after the problem, not before. People with little strength in their hands or their breath could not work it. And requests for an exception took a great deal of work and, as some told it, were decided with no clear criterion: in one place, sometimes yes, sometimes no; in another, always no [@takamine2026].

| What failed in the inhaler change | The question for a technology standard |
|---|---|
| The way of using it changed along with the medicine | What changes in the user's hands, besides the name? |
| Training after the problem | Who is trained beforehand, and with how much time? |
| Exception with no criterion | Do two people with the same case get the same answer? |
| Conversion target per site | Does the target count switches made or good results? |

It would be a mistake to conclude that standardising does harm. A review of 62 American studies of medicine changes made for non-medical reasons found a neutral effect in 64.1% of the measures, a negative one in 22.8% and a positive one in 13.1%. Studies by those who had carried out the change reported fewer bad effects [@arbanas2026]. Keep the other side of the same caution: the review was paid for by the pharmaceutical industry's association, which loses from such changes.

Brazil shows what happens when the exception door is outside the house. Yonara Oliveira and colleagues examined 987 lawsuits asking the state of Rio Grande do Norte for medicines, from 2013 to 2017. Of the 1,517 items requested, 60.7% were off the national list, and in 75% of cases there was an alternative in the public service [@oliveira2020]. The group concludes that court decisions hinder management. Those who defend the patient would say that the lawsuit exists because the administrative route did not answer. The study does not measure that.

For Phase D, one rule remains: **if your organisation does not offer an exception route that is quick and has criteria, people will find another**. It will be the company card, the friendly director or the project that "is not IT".

## All the same, and so is the failure
There is an argument against the standard that does not depend on taste. If everyone uses the same queue, the queue's failure stops everyone.

Do the sum with care, because it has a trap. Suppose each technology is down 10 hours a year. With eight systems on the same queue, that is 80 system-hours of downtime. With eight different technologies, each one down 10 hours, it is also 80. **The average does not change.** The shape does: in the first case, everything stops together; in the second, a little stops at a time. If your operation can bear one system being out and cannot bear eight, the shape matters more than the average.

Only the 10 hours are not equal in the two cases. With one technology, the team knows it well and recovers sooner. With eight, each outage is the first.

In security, the argument is old. Intuition says that an estate where everything is alike is at the mercy of a single attack. Ken Birman and Fred Schneider hold that this simplifies too much. Looking at how an attacker reacts, they conclude that a uniform estate **combined with automated diversity** is a very sensible defence [@birman2009]. We read only the abstract, and it is a piece of technical opinion, not a measurement.

::: debate One standard, two, or none?
**One only:** lowest cost of keeping, a team that knows it, simpler integration. Risk: everything stops together, and the house is slow to notice that something better exists.

**Two, on purpose:** a tested way out and permanent comparison. Risk: the cost of keeping is paid twice, and the second option rots if nobody really uses it.

**None, only rules for fitting together:** each team chooses, provided it passes the boundary tests. Risk: the cost of keeping spreads and drops out of the accounts. It calls for teams that truly answer for what they run.

**Where each one is right:** the theorem's sum decides the first case. The question "can we bear everything stopping together?" decides the second. The question "who answers in the small hours?" decides the third. This lesson settles on one standard per family of requirements, written as a fit whenever possible, and on a second option only where stopping together would be unbearable.
:::

## Who loses when technology is standardised
**Those who master what is leaving.** A person with fifteen years in the retired technology gets the news in a circular. That person knows why certain routines run at 3 am, and is the first one the project will look for in secret. Talk to them beforehand, and put learning time in the plan, with money.

**The small team with a rare need.** The standard is made for the common case. Whoever serves few people, in a less spoken language or with old equipment, always lands in the misfit. The cost table shows who they are: read the standard's column looking for the biggest numbers, and ask who is behind them.

**Those who use assistive technology.** An interface standard that does not work with a screen reader shuts the door on every system at once. Accessibility goes on the list of what rules out, not on the list of what adds points.

**Those who buy away from the big centres.** Requiring a technology certified by two suppliers in the country reduces competition to two. Sometimes it is necessary. It has to be in writing, with the reason.

Power changes hands too. Whoever writes the standard decides which knowledge is worth a job over the coming years. It is one more reason to publish the study, listen to those who run things and record why an objection was refused, which is exactly what was missing in the PJe consultation.

# agora
## A two-week route for your own Phase D
1. **Day 1.** Gather five to ten requirements from the earlier phases. Fill in the card from line 1 for each. Whatever has no measure goes back to the person who asked.
2. **Day 2.** Mark the mandatory ones. For each, write what happens if it is not met. If nothing happens, it becomes desirable.
3. **Days 3 and 4.** Translate each mandatory one into a technical demand, with no technology name. Work out capacity with the percentile, not with the average.
4. **Day 5.** Look for the standard that already exists. If it meets the need, use it and record that in one line. Half of all Phase Ds ought to end here.
5. **Days 6 and 7.** If it does not, list the other systems with the same need. One only: it is a case for an exception. Three or more: it is a case for reviewing the standard.
6. **Days 8 and 9.** Build the table of keeping and misfit. Ask both supporters and opponents for the numbers.
7. **Day 10.** Test the riskiest part, and write what was seen, with the number of attempts.
8. **At the end.** Publish one page: the standard, or the exception, or "we follow the standard that exists".

The "half" in step 4 and the "three or more" in step 5 are this lesson's working guesses, not research results. The table in step 6 is what decides.

## Exercises, from recognition to proof
::: exercicio 1. Requirement, standard or product?
Classify each and rewrite whatever is in the wrong place: (a) "Use supplier X's cloud on every project"; (b) "The statement opens within 2 seconds for 95 in every 100 people, on a basic phone and a 3G network"; (c) "Messages between systems use an open, documented format"; (d) "The system must be modern"; (e) "Relational database for data that changes and has to agree".
:::

::: solucao
(a) A product written as a standard. Rewrite it from the need: "hosting with data in the country, a documented way out and 24-hour support"; the brand goes in the annex. (b) A measured requirement, and a good one: it has a number, a condition and an audience. (c) A standard, written as a fit. (d) None of the three. Ask what the person cannot do today. (e) A standard, by class. The boundary is missing: from what volume, or for what kind of query, does it stop applying?
:::

::: exercicio 2. From wish to scenario
A school writes: "online enrolment has to be fast". Write the scenario with its six parts and the field "if it is not met".
:::

::: solucao
Source: a student's family. Stimulus: sends the form with two attachments. Environment: first morning of the period, with 300 families at once, some of them on phones. Part affected: enrolment intake. Response: the family receives a reference number. Measure: 95 in every 100 within 20 seconds, and nobody loses what they typed if the network drops. If it is not met: the family goes to the queue in person, and those who work during school hours lose the place.

The last sentence changes the priority. It also reveals a hidden requirement: not losing what was typed matters more than the 20 seconds. The numbers are made up; yours come out of a conversation with the school office and with the families.
:::

::: exercicio 3. The slack
A health centre receives 20 tests an hour at the peak, and the result has to enter the record within 10 minutes in 90 of every 100 cases. By this lesson's model, what capacity is needed and how busy will it be? A manager proposes cutting a third of the capacity, "which sits idle". What do you reply?
:::

::: solucao
$t = 1/6$ of an hour and $\ln\frac{1}{0.1} \approx 2.30$. So $\mu \ge 20 + 6 \times 2.30 \approx 33.8$ tests an hour, busy 59% of the time. Cutting a third leaves 22.5 an hour. Then $\mu - \lambda = 2.5$, and the chance of passing 10 minutes is $e^{-2.5/6} \approx 0.66$. Two in every three tests would be late.

The reply to the manager: "we can cut, if we change the requirement, and the people who change the requirement are the clinical leads, knowing this number". The model is rough, and the conclusion survives it, because the difference is enormous.
:::

::: exercicio 4. Does the exception pay?
A co-operative keeps a reporting technology that costs 70 a year. The field department asks for another, which costs 50 to keep. Misfit today is: field 30, sales 12, finance 0. With the new one it would be: field 2, sales 5, finance 25. (a) Does the new one pay as an addition? (b) And as a **replacement** for the present one?
:::

::: solucao
(a) The falls are 28 in the field, 7 in sales and 0 in finance, which stays with the present one. They add up to 35, less than 50. It does not pay.

(b) Today: 70 to keep plus 42 of misfit, 112. With the new one in place of the present one: 50 plus 32, 82. The swap saves 30 a year.

The lesson is in the contrast. The request was refused as an exception and would be accepted as a new standard. Whoever judges only requests for additions never does the second sum. The cost of the change-over, which appears once, still has to be added: if it is 90, the swap pays for itself in three years, before interest.
:::

::: exercicio 5. The step-by-step path can go wrong
A team chooses standards like this: it takes the best single technology and keeps adding whichever helps most, until nothing improves. Show a case in which it does not reach the best set. Hint: three technologies with the same cost of keeping, 12, and four systems.
:::

::: solucao
Misfits: A = (10, 10, 10, 10); B = (0, 0, 40, 40); C = (40, 40, 0, 0). Alone, A costs 12 + 40 = 52; B and C, 92 each. The team starts with A. Adding B gives 24 + 20 = 44. Adding C gives 36 + 0 = 36. It stops there, with all three.

The best is {B, C}: 24 + 0 = 24. A was the best first choice and was surplus by the end. The method only adds, and never asks "what can be taken out?". The repair is cheap: after each addition, test the removal of each technology already there. In this case it works. There is no guarantee that it always will.

The story is common: the general-purpose technology came first, the specialised ones came later, and nobody switched off the general one, because it had been a good decision.
:::

::: exercicio 6. What can go in the minutes
The team made 40 server changes and none lost an event. The director wants to write "does not lose events". What sentence do you sign? And if one of the 40 had lost one?
:::

::: solucao
With 40 successes in 40, a loss in up to 7% of changes is still compatible, because $1 - 0.05^{1/40} \approx 0.072$. Sign: "in 40 induced changes, none lost an event; the test does not rule out rare losses, and so the daily checking routine continues".

If one was lost, the statistics matter less. Somebody has to know **why** it was lost. One failure understood and fixed is worth more than twenty new successes.
:::

## Qualifying question: the 90-day curve
::: exercicio 7. The Umbuzeiro Network standard
The Umbuzeiro Network, fictional, cares for patients at home. Its data standard is a relational database, used by 14 systems. The monitoring team asks for a technology specialised in series of measurements. The committee meets in ten days. These are the documents:

- **The team's request.** "The standard cannot take the volume." There are 1,200 devices, with one reading every 10 seconds.
- **The operations test.** The standard received 900 readings a second for a week, with no delay. One patient's 90-day curve took 41 seconds to open.
- **Requirement written by the nurses.** "The 90-day curve opens within 3 seconds, 95 times in every 100."
- **Usage log.** In 96% of openings, the nurse looks at 7 days or fewer.
- **Supplier's demonstration.** The 90-day curve opened in 0.4 of a second. The database held one day of data.
- **Finance.** Keeping the new technology costs 210 thousand a year. The monitoring misfit was estimated at 60 thousand by operations and at 190 thousand by the team itself. One more system, research, would gain 25 thousand.
- **List of exceptions.** There are five open against the standard. Three have expired, and all three say "long query is slow".
- **Growth plan.** From 1,200 to 6,000 devices in 18 months.

Write the recommendation on one page, with what still has to be found out and what would make you change your position.
:::

::: solucao
**What the documents say when crossed.** Volume is not the problem. It is 1,200 devices divided by 10 seconds, 120 readings a second, against 900 tested. With 6,000 devices it will be 600, still below. The team's argument is wrong, and its complaint is right: 41 seconds against 3.

The demonstration proves nothing about 90 days, because the database held one. The usage log shows that the common case is 7 days. **That does not permit throwing away the 4%.** Whoever opens 90 days may be facing the hard case.

The sum: on the highest estimate, 190 + 25 = 215 thousand against 210 thousand. On the lowest, 85 against 210. The decision depends entirely on an estimate that varies threefold. It cannot rest on that.

**Answer A: fix it within the standard.** Nobody can see 777,600 points on a screen, which is what 90 days of one patient add up to. Keeping an hourly summary cuts the curve to 2,160 points. The team tests it for two weeks, with 90 days of real data. If it opens in 3 seconds, the request is settled, and three expired exceptions may be settled with it. It needs clinical approval: an hourly summary can erase a two-minute peak that matters. Keeping each hour's minimum and maximum as well helps, and the nurses are the ones to say whether that is enough.

**Answer B: an exception with a date.** Defensible if the test of A fails or if the clinicians refuse the summary. One exception for monitoring only, for 12 months, with the person who accepts the risk, the way back and the number that would decide the turn.

**Answer C: review the standard.** Three expired exceptions for the same reason are the warning that the boundary of the standard is in the wrong place. The change may be modest: writing that it does not apply to long curves and offering a complement. Adopting the new technology now as a second standard, on these numbers, is the least supported of all.

**What to find out first.** What the nurse does in the 4%; the new technology's time with 90 days and many patients at once; the real reason for the three expired exceptions; who can run the newcomer.

**Marking criteria.** A good answer (1) does the division and separates volume from query time; (2) refuses the demonstration without accusing the supplier of bad faith; (3) treats the 4% as people, not as leftovers; (4) shows that the sum does not decide; (5) links the three expired exceptions to the standard; (6) sets a date, a person responsible and a condition for change. Marks are lost by whoever picks the technology first and arranges the numbers afterwards, in either direction.
:::

## A piece of research that fits in one semester
**Question.** Do exceptions to technology standards with the field "what happens at expiry" filled in last less time than those without it?

**Method.** Follow the exception register of three to five organisations, from opening. Measure the time to closure, with survival analysis, because many will still be open when the study ends. Compare by the field, separating by system size and by who granted it.

**Data.** The list of exceptions, with dates of opening, renewal and end. No names of people.

**Threats to validity.** Those who fill the field in better may have been going to close sooner anyway; the field would be a symptom, not a cause. One way out is to introduce the field on randomly drawn dates, one organisation at a time. An exception closed on paper may live on in the machine: check a sample.

**What would change the conclusion.** If the time falls equally in organisations that have not yet received the field, the cause is something else, such as an audit in the same period.

# lembrar
## What is firm and what is a bet
**Firm, by reasoning.** An average and a percentile demand different capacities. One more technology pays for itself when the sum of what it saves passes the cost of keeping it. Twenty successes in a row do not prove that failure is rare.

**Firm, by document.** In the PJe case, a mandatory standard lived alongside 155 systems and a single formal waiver, and the rule later moved from product to platform. In the Columbia case, more than a third of the serious waivers had not been reviewed for ten years.

**Reasonable, with weak proof.** Standards go together with less complexity and better integration, in the perception of those who answered. The research we read does not show that they **cause** it.

**This lesson's bets.** The small tax on renewal, the common budget for misfit and the trigger of three exceptions for the same reason. They make sense, and we found no study that tests them.

## Three open discussions
**Measuring the effect of a standard, and not the opinion about it.** The three surveys cited ask people. *How to investigate:* compare, in the same organisation, recovery time from outages before and after each technology becomes a standard, with those that have not yet become one as a control. *Threat:* the one that becomes a standard tends to be the one that was already doing well.

**When standardising the fit is better than standardising the product.** The case of the courts suggests that integration moves and sharing does not. It is a single case, in a sector with autonomy guaranteed by law. *How to investigate:* compared cases in companies and governments, with the same script. *What would change the conclusion:* finding fits that fail where the single product worked, for example when security depends on updating everything on the same day.

**What happens when artificial intelligence programs suggest the technology.** If the suggestion leans towards what is most popular in the texts that fed the model, it pushes everyone the same way. This is a hypothesis of the lesson; we did not search for studies on the point. *How to start:* ask for the same choice with different requirements and see whether the answer changes with them.

## What would make this lesson change its advice
A study with a fair comparison showing that companies with total freedom of technology recover from failures as quickly as standardised ones. Or one showing that exceptions with a date and money last as long as those with no date. In both cases, a good part of a standards committee's work would be theatre, and the time would be better spent helping projects.

## For Monday
1. Pick one requirement from your project and write the percentile. If nobody can answer "how many in every hundred?", you have found the week's first conversation.
2. Open the list of exceptions. Count how many have expired and how many give the same reason.
3. Take a standard and look for the phrase "does not apply to". If it is not there, write one and show it to the people who use it.
4. Ask those who pay the misfit: "what does this rule cost you?". Note the number, even a rough one.
5. Find out whether the person who grants exceptions also answers for the project's deadline. If it is the same person, suggest a second signature.

And when should you do **none** of this? When there is one system, one team and one technology that everyone knows. A standard is a tool for those who decide the same thing many times. Whoever decides once needs only a good requirement.
