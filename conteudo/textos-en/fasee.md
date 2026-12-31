# ideia
## The word "package" hides three different cuts
The first pass gathered four gaps into three waves. To climb from there, you need to separate words that a meeting uses as if they were one.

::: definicao Five words, one per question
**Gap**: a difference between what exists today and what the target asks for. It answers *what is missing?*

**Work package**: a group of gaps closed together because only together do they change somebody's life. It answers *what do we buy in one go?*

**Project**: the way a package is carried out, with a team, a contract and dates. It answers *who does it, and how?*

**Intermediate state**: the whole organisation, running, after one or more packages. It answers *how do we work while the rest has not arrived?*

**Stop**: an intermediate state in which you would accept staying. It answers *and if the money runs out here?*
:::

The definitions belong to this lesson. The most forgotten one is the last. Every plan has intermediate states, because time passes and things arrive on different days. Few have stops, because a stop has to be designed.

So the three cuts look like this. Between gap and package, the criterion is **result**. Between package and project, the criterion is **execution**: a package may have three contracts, and one contract may serve two packages. Between state and stop, the criterion is **self-sufficiency**. Anyone who uses a single criterion for all three ends up with packages shaped like the organisation chart or the tender.

## What the standard says, and how far this lesson read it
Phase E belongs to the ADM, the method in TOGAF, a standard of The Open Group, all rights reserved. The public page of the standard gives the edition, the structure in parts and the technical correction of May 2025 [@c220]. The ADM chapters, where the phase is described, asked for registration when we tried to read them on 29 December 2026. **We did not open them.** Everything that follows is this lesson's explanation, supported by research and audits, and not a summary of the chapter.

The role of the phase, as this course reads it, fits in one sentence: take the differences found in the earlier phases and return a set of packages, with the states the organisation will pass through. Choosing which differences deserve money is the subject of [aula:lacuna]. The funded calendar is the subject of [aula:fasef]. The whole cycle is in [aula:togaf].

## The plan drew the destination and forgot who travels
Research on enterprise architecture complained early about a hole in the plans. Sabine Buckl and colleagues, at the Technical University of Munich, noted in 2009 that plans showed future states and left out the technology project, which is what turns one state into the other. They proposed a roadmap drawing that brings the projects into the picture, and a model that says what information the drawing needs [@buckl2009].

A year later, Stephan Aier and Bettina Gleichauf, at the University of St. Gallen, pointed to a neighbouring problem: models made the enterprise transparent and left the **transformation** opaque. They separated two clocks. One says when the model was written. The other says when what it describes holds. And they proposed a set of operations to describe the difference between today's model and tomorrow's [@aier2010].

The two clocks settle a common quarrel. "That drawing is wrong, the single record does not exist." The drawing may be right, for 2028. Every intermediate state needs two dates written in the corner: when it was drawn and when it starts to hold.

Aier and Jan Saat then looked at how six organisations in fact planned transformation with models. The processes were not alike. They grouped them, linked them to the form that enterprise architecture took in each place, and concluded that the planning process should be fitted to that form [@aier2011]. We read only the abstracts of the three works. They support the existence of the problem, and do not prove that a well-drawn roadmap gives a better result.

## The same idea appeared in software in 1978
Anyone who programs knows the complaint. The team was late, wanted to deliver a part, and found that no part worked until everything was ready. David Parnas opened a paper with that sentence in 1978, and the journal version came out the following year [@parnas1979]. His answer was to design, before the program, the list of who **uses** whom. A part A uses a part B when A can only do what it promises if a correct B exists.

If that list has no circle, the parts fall into levels. Each level, with everything below it, is a piece you can test and use. Parnas proposed four conditions for letting A use B. A becomes simpler because of it. B does not become much more complicated for not being able to use A. A useful piece exists with B and without A. And nobody can imagine a useful piece with A and without B [@parnas1979].

Swap "part" for "gap" and the last two conditions become wall questions for Phase E:

- **Does anybody benefit from B without A?** If so, B can go in an earlier package.
- **Does anybody benefit from A without B?** If so, the arrow between the two is weaker than the team thinks.

The swap is this lesson's. Parnas wrote about programs, and an organisation has people, contracts and habits, which do not fit in a list of uses. What passes from one world to the other is the order of the work: first decide which subsets need to work, and then design the parts.

## Three ways of depending call for three ways of grouping
The arrow hides a difference. Organisation theory, with James Thompson in 1967, separated three forms of interdependence, and the review by Bathallath and colleagues shows how research on technology projects adopted them [@bathallath2016, p. 71]. We read the review, not Thompson's book.

| Form | What happens | In this lesson's laboratory network | Consequence for the package |
|---|---|---|---|
| Pooled | The two parts do not talk, and both hold up the same result | Lost-sample alert and diary | They can go in any order |
| Sequential | The output of one is the input of the other | Record, then label | The order is compulsory; the package is not |
| Reciprocal | Each needs the other | Signature rule and report format | Same package, or one of them is cut in two |

The third row is the one that produces the sentence "everyone is ready to start as soon as the previous one finishes". It has a repair, and it is in the section "Line by line".

## Why two halves can be worth less than nothing
The idea of a package has an economic justification, and it comes from outside technology. Paul Milgrom and John Roberts studied systems whose parts are **complements**: doing more of one raises the gain from doing more of the other. They used that mathematics to examine the shift to modern manufacturing and the organisation of a real company, Lincoln Electric [@milgrom1995].

In letters: let $v(S)$ be the monthly value of having closed the set $S$ of gaps. Two gaps $a$ and $b$ are complements when

$$ v(\{a,b\}) - v(\{b\}) > v(\{a\}) - v(\varnothing) $$

The gain from having $a$ is larger for whoever already has $b$. The inequality has three degrees, and each calls for a decision.

| Degree | Example in a laboratory network | Value of each part alone | Decision |
|---|---|---|---|
| Weak | Single diary and text alerts | Both already serve; together they serve more | May sit in separate packages |
| Strong | Single record and coded label | The record alone changes nobody's life | Same package |
| Hostile | Report only on the phone, with no help for people who do not use one | The first alone makes life worse for some people | Same package, and the second arrives before or alongside |

The third degree is the one that slips by most. In it, $v(\{a\})$ is negative. The organisation delivers, celebrates, and a group of people is worse off than before. No progress chart shows this, because the progress is real.

::: limite Complementarity is a hypothesis, and needs proof in your case
The paper by Milgrom and Roberts offers a theory and applies it to examples. It does not measure whether your company's gaps are complements. Whoever says "it is all or nothing" often has an interest in the all. Ask for the concrete case: which person ends up worse off if we do only the first half?
:::

## Neighbours that take care of the rest
- Who waits for whom, and how to find the waits nobody declared: [aula:dependencia].
- The best queue when one item unlocks another: [aula:portfolio].
- The size of the switch, all at once or bit by bit: [aula:bigbang].
- Which journey goes first: [aula:primeirajornada].
- The sums for keeping the old and the new: [aula:dualrun].
- The criterion for moving from one wave to the next: [aula:marcos].

What remains, and stays here: **how to draw the borders** of the packages, so that each stop stands on its own.

# imagine
## What the renovation teaches and what it hides
**Where it is right.** The pipe comes before the sink, and that is not negotiable. A whole kitchen is worth more than half a kitchen and half a bathroom. And the family sleeps there every night: there is no "building period" outside life.

**Where it misleads.** In the house, the people who pay, decide and put up with the dust are the same people. In an organisation, the board chooses the order, the technology team carries it out and the front desk lives with the half-finished middle. Those who endure the intermediate state are rarely in the room where it is drawn.

**What it hides.** The renovation suggests that every finished stage adds. There are works in which a finished stage **subtracts**. Knocking down the wall between living room and bedroom is progress for whoever wants a bigger living room, and it is the loss of a bedroom for whoever slept in it. If the work stops there, the house has one room fewer.

## The question the image leaves behind
Before taking down any wall, the family could ask: "if the money runs out the next day, can we live well like this?" It is the question of this whole lesson. It is asked beforehand, with the hammer still in the box, because afterwards the answer changes nothing.

# preveja
## Four predictions that tend to come out wrong
The question in the first pass had one right answer, because the arrows were written down. In real life, the prediction fails earlier: in the arrows nobody wrote and in the value everybody assumes.

**"Each gap has one or two dependencies, more or less evenly."** They cluster. Pär Carlshamre and colleagues examined five products from five companies, with 20 high-priority requirements from each. About 20% of the requirements accounted for 75% of the links, and few were linked to nothing [@carlshamre2001]. These are product requirements, not architecture gaps; the transfer is this lesson's. The practical lesson is to look first for the few items that almost everything touches. The grouping is decided around them.

**"Once mapped, dependencies stay put."** Sameer Bathallath and colleagues reviewed the literature on dependencies between technology projects and describe a network that keeps changing over time. They separate three difficulties: the types of dependency, the way they interact and the effect they have on cost and benefit [@bathallath2016]. The package drawn in January was drawn for January's network.

**"Value rises with every package delivered."** It can fall. The section "Watch it unfold" has a sum in which the third package leaves the network worse off than it was with two, and only the fourth makes up for it. The plan has a dip in the middle, and nobody sees it when the presentation shows the beginning and the end.

**"Buying off the shelf shortens everything."** It shortens the building and adds a procurement. The dependency does not leave the wall: it changes owner. Further on there is a sum for how many months must be gained for the swap to pay.

## Make yours before going on
The Jatobá Network is fictional, with 34 collection sites for medical tests. A report takes five days and the promise is two. The team found nine gaps:

| Letter | Gap | Waits for |
|---|---|---|
| A | One record per person | nothing |
| B | Coded label at collection | A |
| C | Report signed in digital form | nothing |
| D | Report delivered on the phone | A, C, I |
| E | Diary that respects the capacity of the machines | G |
| F | Same-day alert when a sample is lost | B |
| G | Machines that talk to the system | B |
| H | Turnaround dashboard | G |
| I | Service for people who do not use a phone | nothing |

Write down three predictions. How many possible stops are there, counting "do nothing" and "do everything"? If each department keeps its own gaps, does the plan move? And if the money ran out halfway, where would you like to be?

The first answer surprises almost everyone: there are **59**. There are 512 possible sets of nine gaps, and the arrows remove 453. Those that remain are far more than a board can discuss. Grouping serves, first of all, to reduce 59 conversations to seven.

# rodar
## The first grouping followed the organisation chart and tied a knot
The Jatobá Network started along the natural path. Each department took its own gaps.

| Department's package | Gaps | Depends on |
|---|---|---|
| Reception | A record, E diary, I service | Laboratory |
| Collection | B label, F alert | Reception |
| Laboratory | C signature, G machines, H dashboard | Collection |
| Digital | D report on the phone | Reception, Laboratory |

Read the last column in a circle. Reception waits for the laboratory, because the diary needs to know how much the machines can take. The laboratory waits for collection, because of the label. Collection waits for reception, because of the record. Three competent departments, and none can finish.

Notice what happened. **Among the nine gaps there is no circle at all.** The chain is straight: record, label, machines, diary. The knot was born in the grouping, when the beginning and the end of the chain landed in the same box. Anyone who looks only at the departments' table concludes that the problem is technical and asks for a trial, as in the first pass. Here the remedy was to cut somewhere else.

```svg alt="Two pictures with the same four gaps in a chain: record, label, machines and diary. In the upper one, record and diary are in the same box and the arrows form a circle. In the lower one, the box holds record and label, and the arrows go one way only" legenda="The chain is the same in both pictures. Above, the box takes both ends and closes a circle. Below, the box takes neighbours, and the arrows run in one direction only."
<svg viewBox="0 0 400 396" font-family="system-ui"><rect width="400" height="396" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Box on both ends: a circle</text><rect x="14" y="42" width="132" height="136" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><rect x="26" y="54" width="108" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="80" y="78" font-size="15" text-anchor="middle" fill="#e6edf3">record</text><rect x="26" y="128" width="108" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="80" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">diary</text><rect x="270" y="54" width="116" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="328" y="78" font-size="15" text-anchor="middle" fill="#e6edf3">label</text><rect x="270" y="128" width="116" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="328" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">machines</text><path d="M134 73H261" stroke="#a9bdd3" stroke-width="2.5"/><path d="M270 73l-11 -6v12z" fill="#a9bdd3"/><path d="M328 92V119" stroke="#a9bdd3" stroke-width="2.5"/><path d="M328 128l-6 -11h12z" fill="#a9bdd3"/><path d="M270 147H143" stroke="#a9bdd3" stroke-width="2.5"/><path d="M134 147l11 -6v12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M134 73H328V147H134"/></circle><path d="M14 200H386" stroke="#33404f" stroke-width="1.5"/><text x="14" y="230" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Box on neighbours: one direction</text><rect x="14" y="246" width="132" height="136" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2" stroke-dasharray="7 5"/><rect x="26" y="258" width="108" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="80" y="282" font-size="15" text-anchor="middle" fill="#e6edf3">record</text><rect x="26" y="332" width="108" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="80" y="356" font-size="15" text-anchor="middle" fill="#e6edf3">label</text><rect x="270" y="332" width="116" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="328" y="356" font-size="15" text-anchor="middle" fill="#e6edf3">machines</text><rect x="270" y="258" width="116" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="328" y="282" font-size="15" text-anchor="middle" fill="#e6edf3">diary</text><path d="M80 296V323" stroke="#a9bdd3" stroke-width="2.5"/><path d="M80 332l-6 -11h12z" fill="#a9bdd3"/><path d="M134 351H261" stroke="#a9bdd3" stroke-width="2.5"/><path d="M270 351l-11 -6v12z" fill="#a9bdd3"/><path d="M328 332V305" stroke="#a9bdd3" stroke-width="2.5"/><path d="M328 296l-6 11h12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M80 296V351H328V296"/></circle></svg>
```

## The second grouping followed the question "who notices?"
The following week, the team changed the question. Instead of "whose is it?", they asked "what can a person do from now on?". Four packages came out.

| Package | Gaps | Who notices | Depends on |
|---|---|---|---|
| 1. A sample that does not get lost | A, B, F | Whoever had to come back for a second collection | nothing |
| 2. The report in your hand | C, I, D | Whoever came to the site only to fetch paper | 1 |
| 3. A machine that talks | G, H | Whoever typed in results | 1 |
| 4. A time slot that exists | E | Whoever queued with an appointment | 3 |

Package 2 contains gap I, service for people who do not use a phone. In the first version it belonged to reception and would come later. Placed there, it stops being a gesture of goodwill and becomes a condition of delivery. It is the hostile degree of the earlier table, solved by the border of the package.

## Seven stops, with the sum for each one
With four packages and three arrows, seven possible states remain. The team estimated the cost of each package, in thousands of pounds, and the monthly benefit once ready. To compare, they counted 36 months of benefit for all of them, without interest. **Made-up numbers.**

| Package | Cost | Benefit per month | 36 months minus the cost |
|---|---|---|---|
| 1 | 600 | 30 | 1,080 − 600 = 480 |
| 2 | 300 | 25 | 900 − 300 = 600 |
| 3 | 900 | 20 | 720 − 900 = −180 |
| 4 | 250 | 15 | 540 − 250 = 290 |

Now the stops. Each row is a place where the money could run out.

| Stop | Spent | Benefit per month | Balance over 36 months |
|---|---|---|---|
| No package | 0 | 0 | 0 |
| 1 | 600 | 30 | 480 |
| 1 and 2 | 900 | 55 | 1,080 |
| 1 and 3 | 1,500 | 50 | 300 |
| 1, 2 and 3 | 1,800 | 75 | 900 |
| 1, 3 and 4 | 1,750 | 65 | 590 |
| All | 2,050 | 90 | 1,190 |

The table changes the conversation in three places.

**The stop with two packages is a truly good place.** It keeps 1,080 of the 1,190 of the whole plan, 91%, for 900 of the 2,050 of spending, 44%.

**The stop with three is a dip.** Whoever stops there has 180 less than they had with two. Package 3 works, the machines talk, and the sums got worse.

**Packages 3 and 4 are a single decision.** Together they add 110. Apart, the first looks like a mistake and the second looks like a bargain. If the board approves 3 and leaves 4 to "assess later", it has bought the dip.

```svg alt="Line of the balance at five points: zero, 480 with package 1, 1,080 with 1 and 2, down to 900 with 1, 2 and 3, and up to 1,190 with all four" legenda="Height is the balance over 36 months, in thousands. The green point is a stop you can defend. The red one is the dip: everything works, and the sums are worse than at the previous point."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M34 214.0H386" stroke="#64748b" stroke-width="2"/><polyline points="58,214 134,146 210,61 286,86 362,45" fill="none" stroke="#a9bdd3" stroke-width="3"/><circle cx="58" cy="214" r="8" fill="#94a3b8"/><text x="58" y="198.0" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">0</text><text x="58" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">none</text><circle cx="134" cy="146" r="8" fill="#6aaeff"/><text x="114" y="129.84" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">480</text><text x="134" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">1</text><circle cx="210" cy="61" r="8" fill="#34d399"/><text x="210" y="44.640000000000015" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">1,080</text><text x="210" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">1 and 2</text><circle cx="286" cy="86" r="8" fill="#fb8b8b"/><text x="286" y="116.20000000000002" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">900</text><text x="286" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">1, 2, 3</text><circle cx="362" cy="45" r="8" fill="#facc15"/><text x="362" y="29.02000000000001" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">1,190</text><text x="362" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">all</text><text x="286" y="136.20000000000002" font-size="15" text-anchor="middle" fill="#fb8b8b">the dip</text><text x="200" y="272" font-size="15" text-anchor="middle" fill="#b9c5d2">Balance over 36 months, thousands. Made up.</text></svg>
```

## The question left for the board
The meeting began with nine gaps and four departments. It ended with two short questions:

1. Do we approve packages 1 and 2, with the right to stop there?
2. Once they are running, do we approve 3 and 4 **together**, for 1,150, to gain 110?

The second question has a small margin. If the benefit of the pair falls from 35 to 32 a month, the balance of the pair becomes $36 \times 32 - 1{,}150 = 2$, practically zero. That is not an order to refuse. It is an order to measure carefully, during the first two packages, whether the team's estimates tend to come true. The stops buy that time for observation. The value of waiting for information has its own sums, in [aula:opcoes].

## Six and a half thousand futures, and only two answers
The team does not believe its own estimates, and rightly so. Eight numbers went into the table: four costs and four benefits. Give each one three possible values, one below, the estimate and one above. That makes $3^8 = 6{,}561$ combinations. Work out the seven stops in each and see which one wins. A program did the sums for this lesson.

| Error allowed in each number | "All" wins | "1 and 2" wins | Any other wins |
|---|---|---|---|
| 10% up or down | 84% | 16% | never |
| 20% | 69% | 31% | never |
| 30% | 63% | 37% | never |

The last column is the one that decides the meeting. In none of the combinations does the best answer leave out packages 1 and 2. **The first approval does not depend on getting the estimate right.** The second depends on it a great deal.

The percentages are not probabilities. The sums treated the combinations as equally possible and the errors as independent, and neither is true: a team that is optimistic about one package is often optimistic about the others. What the table shows is how much error the **decision** can take. That is a more useful question for the board than "what is the right number?".

::: experimento Do it with your own cards
Write each gap on a card and use string to link who waits for whom. Group first by department and look for circles **between the boxes**. Then group by the sentence "from here on, a person can...". Count the possible stops in both cases. If the second grouping leaves more than eight stops, try merging packages; if it leaves only one, you have drawn an all-at-once switch.
:::

## How the network works at each stop
The balance says whether stopping is worthwhile. It remains to say whether people can **work** there. For the two stops the board would take seriously, the team wrote what each person finds on Monday morning.

| Question | Stop with 1 and 2 | Stop with all four |
|---|---|---|
| Where is the right record? | In the single record, at all 34 sites | In the same place |
| How does the result reach the report? | Typed by one person and checked by another | Comes from the machine; a person checks cases out of range |
| How does the diary know the capacity? | A spreadsheet, redone every Friday | From the real queue at the machines |
| Who serves people who do not use a phone? | One person per site, with hours on display | The same |
| What do we still pay for the old way? | The typing program, until the contract ends | Nothing, after the retirement |
| Who owns the stop? | Lúcia, operations | Lúcia, operations |

The second column has two ugly rows: the typing and the Friday spreadsheet. They **stay on the page on purpose**. If the network stops there for two years, somebody will type for two years, and that person has to be in the budget. A stop without an ugly row is usually a stop nobody examined.

# linhas
## The wave rule assumes the packages are already right
The fifth line of the sheet said: a package only goes in when everything it depends on has been delivered. It works after somebody has drawn the boxes. This section opens the earlier part: **which groupings allow any wave to exist at all?** The answer fits in two short proofs, and they become a wall test.

## Joining two ends of a chain closes a circle
Draw the gaps as points and the waits as arrows. An arrow from $a$ to $b$ means that $a$ comes first. Without a circle, at least one possible order exists, a result proved in [aula:dependencia]. Now put a group $P$ of gaps inside a box and treat the box as a single point.

::: definicao A group without a hole
A group $P$ is **without a hole** when no path of arrows leaves $P$, passes through something outside and comes back into $P$. The name is this lesson's; mathematics calls the property convexity.
:::

::: teorema One box
In a set of gaps without a circle, treating $P$ as a package keeps the plan free of circles if, and only if, $P$ is without a hole.
:::

::: demonstracao
**With a hole, there is a circle.** If a path leaves $P$, visits an outside $x$ and returns, then the box comes before $x$ and $x$ comes before the box. That is a circle with two turns.

**With a circle, there is a hole.** Suppose a circle appeared after the box was made. It passes through the box, because before the box there was no circle at all. Follow the arrows from the box. The path leaves some gap in $P$, visits at least one outside and returns to some gap in $P$. That stretch is exactly a hole.
:::

In the Jatobá Network's first table, reception had A and E. The path A, B, G, E leaves reception, passes through collection and the laboratory, and returns. The hole has two residents.

## When two gaps ask for each other, cut one in half
So far the circle was born from the boxes. Sometimes it is already in the gaps: X needs Y, and Y needs X. No grouping undoes that, except putting the two together.

Parnas met the same problem between programs and named the repair a sandwich. One of the parts is divided in two, so that one half goes underneath and the other on top [@parnas1979]. With gaps: Y becomes Y1, the little that X really needs, and Y2, the rest, which can wait for X. The order becomes Y1, X, Y2.

The repair in the first pass was exactly this. The status team wanted to see the pilot, and the pilot wanted the status. The pilot was cut into "trial with ten cases" and "measured pilot". The trial is the bottom slice.

```svg alt="On the left, status and pilot with arrows both ways, forming a circle. On the right, three stacked bands: trial with ten cases at the bottom, status in the middle and measured pilot on top, with arrows that only go up" legenda="Read from left to right. The circle disappears when one of the two is cut into a small part, which comes first, and a large one, which comes later."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="96" y="28" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">Each asks the other</text><text x="292" y="28" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">One is cut in two</text><rect x="30" y="60" width="132" height="50" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="96" y="90" font-size="15" text-anchor="middle" fill="#e6edf3">status</text><rect x="30" y="172" width="132" height="50" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="96" y="202" font-size="15" text-anchor="middle" fill="#e6edf3">pilot</text><path d="M66 110V163" stroke="#a9bdd3" stroke-width="2.5"/><path d="M66 172l-6 -11h12z" fill="#a9bdd3"/><path d="M126 172V119" stroke="#a9bdd3" stroke-width="2.5"/><path d="M126 110l-6 11h12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M66 110V172H126V110Z"/></circle><path d="M196 44V238" stroke="#33404f" stroke-width="1.5"/><rect x="216" y="44" width="170" height="50" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="301" y="74" font-size="15" text-anchor="middle" fill="#e6edf3">measured pilot</text><rect x="216" y="120" width="170" height="50" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="301" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">status</text><rect x="216" y="196" width="170" height="42" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 4"/><text x="301" y="222" font-size="15" text-anchor="middle" fill="#e6edf3">trial, 10 cases</text><path d="M301 196V179" stroke="#a9bdd3" stroke-width="2.5"/><path d="M301 170l-6 11h12z" fill="#a9bdd3"/><path d="M301 120V103" stroke="#a9bdd3" stroke-width="2.5"/><path d="M301 94l-6 11h12z" fill="#a9bdd3"/><text x="200" y="260" font-size="15" text-anchor="middle" fill="#b9c5d2">Read the right-hand column from the bottom up.</text></svg>
```

The cut only works if it passes three questions. Does the bottom half exist without the top one? Does it truly answer what the other side asked for, or a version nobody asked for? And is somebody responsible for the top half, which now looks optional? The third question is the one that fails. The leftover piece of a sandwich slips off the list without anyone noticing.

## Several good boxes can form a bad set
It would be convenient to examine one box at a time. It does not work. Take four gaps and two arrows: $a$ before $b$, and $c$ before $d$. Group $\{a, d\}$ and $\{b, c\}$. Neither box has a hole, because no path leaves and returns to the same one. But the first waits for the second, because of $c$ and $d$, and the second waits for the first, because of $a$ and $b$.

This happens every day with two suppliers. Each contract, read alone, is perfect. Supplier X delivers $a$ and needs something from Y to deliver $d$. Y needs $a$ to deliver $b$. Both wait, and both are right.

There is a way of cutting that never ties a knot, when the gaps have no circle among themselves. It starts from the stops, not from the boxes.

::: definicao Closed set
A set $F$ of gaps is **closed** when it contains everything its members need. It is what can be ready at a given moment with nothing in it left waiting.
:::

::: teorema Slices between stops
A grouping into packages can be put in order if, and only if, there is a sequence of closed sets $\varnothing = F_0 \subset F_1 \subset \dots \subset F_k$, ending in all the gaps, in which each package is a slice $F_i \setminus F_{i-1}$.
:::

::: demonstracao
**If there is a sequence, there is an order.** Take an arrow from $a$ to $b$, with $b$ in slice $i$. As $F_i$ is closed, $a$ is in $F_i$, and therefore in a slice numbered at most $i$. No arrow points from a later slice to an earlier one. Doing the slices in the order of their numbers respects everything.

**If there is an order, there is a sequence.** Put the packages in the possible order, $P_1, \dots, P_k$, and call $F_i$ the union of the first $i$. If $b$ is in $F_i$ and $a$ comes before $b$, then $a$ is in the same package as $b$ or in an earlier one. So $a$ is in $F_i$, and $F_i$ is closed.
:::

The consequence turns the habit upside down. Most teams draw the packages and then ask where they will pass. The theorem says that it comes to the same thing, and is safer, to **draw the stops first and call a package whatever lies between one and the next**. Whoever starts from the stops cannot produce a knot, even by trying.

::: exemplo The Jatobá Network redone from its stops
First stop wanted: "nobody comes back for a second collection". It needs F and B, which need A. Closing it gives {A, B, F}. Second: "nobody comes to fetch paper". It needs D, which asks for A, C and I. What is missing is {C, D, I}. Third: "time slots are real". It needs E, which asks for G; H is left over and stays next to G. The same packages came out, without anyone having discussed boxes.
:::

## Stops can be added and crossed
Two teams propose different stops. One wants {A, B, F}; the other, {A, C, D, I}. Do we have to choose?

::: teorema Union and intersection
If $F$ and $G$ are closed, $F \cup G$ and $F \cap G$ are too.
:::

::: demonstracao
Take $b$ in $F \cup G$ and an $a$ that $b$ needs. If $b$ is in $F$, then $a$ is in $F$; if it is in $G$, then $a$ is in $G$. In both cases, $a$ is in the union. For the intersection: if $b$ is in $F$ and in $G$, $a$ is in $F$ and in $G$.
:::

The **intersection** is what both teams want in any case. In the network, it is {A}, the record. You can start on it today, without settling the dispute. The **union** is the first stop at which both are satisfied. Between one and the other lies what is really being argued about. Many priority meetings end when somebody draws those two lines on the board.

The theorem speaks of dependency, not of money or people. The union may cost more than there is, and may ask for the same person in two places.

## Old practices have arrows too, and they pull back
Everything so far dealt with what is yet to be built. A stop also contains what **already existed**. Erik Brynjolfsson, Amy Renshaw and Marshall van Alstyne, at MIT, designed a tool for this, the matrix of change, which appears in [aula:kotter] from the side of those who lead people. It sets three grids next to each other: current practices, desired practices and the meeting of the two. At each crossing you mark whether one practice reinforces or hinders the other [@brynjolfsson1996].

Two of their conclusions matter for this lesson. A set of practices that reinforce each other is stable, even when it is bad, and resists losing a piece. And change should stop **only after a whole old block has gone**. If the pressure ends with the block half loose, the old practices roll back into place [@brynjolfsson1996].

This adds a condition to what we have called a stop. The closed set guarantees that nothing new is waiting. It remains to guarantee that nothing old is **undoing** it.

::: definicao A stop that holds
Call a *conflict* the pair formed by a new gap $n$ and an old practice $v$ that cancels it. A stop $F$ holds when it is closed and, for each $n$ in $F$ in conflict with $v$, the retirement of $v$ is also in $F$.
:::

The second requirement asks for no new mathematics. Create a gap called "retire $v$" and draw an arrow from it to $n$. The stop that holds becomes an ordinary closed set, and the earlier proofs apply unchanged. **Retirement is a gap, with a card, an owner and a cost.** Whoever leaves the retirements in a final package called "decommissioning" has drawn stops where the old way is still in charge.

In the Jatobá Network, the coded label (B) lives badly with the clipboard on which collection staff write names by hand. If both stay, half the samples will arrive with two names. Retiring the clipboard goes into package 1, next to B. It costs almost nothing, and nobody had written it down.

## Finding the best stop is a solved problem
Give each package a number: benefit minus cost over the agreed period. Some are positive, others negative. The best stop is the closed set with the largest sum. In 1976, Jean-Claude Picard studied exactly this problem: points with values, dependency arrows and the closed set of maximum value, which generalises selections of projects with shared costs studied before him [@picard1976].

With four packages, the table is enough. What matters is to retain the **shape** of the answer, because it protects against two opposite mistakes.

::: teorema When a negative package is worth accepting
Let $F$ be a stop and $S$ a group of packages which, added to $F$, is still closed. If the values add up, going from $F$ to $F \cup S$ improves the balance if, and only if, the sum of the values in $S$ is positive.
:::

The proof is a subtraction. The reading is less evident. A negative package **should not** be refused for being negative, because it may open the door to others. And it **should not** be approved alone on the argument that it opens the door. What you approve is the whole of $S$. In the network's case, $S$ is the pair 3 and 4, which adds 110. Approving 3 alone is approving −180 with a verbal promise of 290.

::: limite What the sum ignores
The benefits were treated as if each were worth the same in any company. The section on halves showed that this fails. If package 2 yields more when 3 exists, redo the table **by stop**, not by package: estimate the monthly benefit of each of the seven situations. That is seven conversations, and they fit in an afternoon.
:::

## Every intermediate state has four accounts
A stop that works on the board can break in operation. Four questions cover most of what tends to be missing. The list is this lesson's, drawn from the cases in the next section.

1. **Service.** Is there anybody who was served before and no longer is? If there is, the stop is hostile to that person, and the package lacks a gap.
2. **Truth.** For each piece of data that two parts of the system use, is there a single place that decides? If there are two, write down which wins and who checks.
3. **Manual work.** What does a person do by hand because the next package has not arrived? How many hours a week, and out of whose salary?
4. **Leftovers.** What has been bought and is not in use? What is paid each month to keep it, and is it good for anything else?

The third has a value you can work out. At the stop with packages 1 and 2, two people type in results. Suppose 120 hours a month, at 50 pounds an hour: 6 thousand a month. The table in the previous section said 55 of benefit. If that already deducted the typing, it is right. If not, the benefit is 49, the balance falls from 1,080 to $36 \times 49 - 900 = 864$, and the stop is still good. Without the question, nobody would have noticed the 216 thousand.

## Buy, build or reuse: the choice changes the arrows
The full comparison between building, buying and renting has a lesson of its own, [aula:makebuy], with theory, cases and law. What belongs to Phase E is narrower: **the origin of each part alters the drawing of the packages**. The same gap, closed another way, has other arrows.

| Origin | Arrow that appears | What it does to the stop |
|---|---|---|
| Build | Waits for people who know how | The package can shrink; you can deliver half |
| Buy off the shelf | Waits for procurement, and for the supplier's configuration | The product brings gaps you did not ask for; the package swells |
| Commission to order | Waits for a specification closed beforehand | The border of the package becomes a clause; changing it costs an amendment |
| Reuse what the house has | Waits for the team that owns the part | Your stop now depends on another department's diary |
| Reuse what another organisation made | Waits for adaptation and for someone to maintain it | Cheap at first; maintenance needs an owner from day one |

The second to last row is the most treacherous. Reuse seems to remove work, and it does. It also adds an arrow leading out of your control.

Research helps to measure the enthusiasm. Jacob Krüger and Thorsten Berger interviewed people at a large company and gathered 57 publications on two ways of reusing software: **copying and adapting** a system, or keeping a common **platform** from which the variants come. They confirmed part of what is often repeated: preparing something for reuse costs more than making it for a single use, and after that each reuse is cheaper. They also found something against common sense. Propagating a change can be more expensive on the platform than across the copies, and in practice the two ways live together with no sharp border [@kruger2020, p. 432]. One interviewee summed up the risk for outsiders: the platform team sometimes breaks something it thought nobody used [@kruger2020, p. 441].

Those who decide also tend to end up dissatisfied. Kai Petersen and colleagues gathered 22 industrial cases of choosing where a component comes from. The final decision was seen as negative in nine, positive in seven, and neither in the rest [@petersen2018]. It is not a score that recommends one origin. It is a score that recommends keeping the reason for the choice.

In the Brazilian federal government, comparing is an obligation. The preliminary technical study for a technology procurement has to look at what other bodies adopted, what the market offers and the public software available [@in94, art. 11]. The requirement concerns the purchase. For Phase E, the reading is different: make the comparison **before** closing the border of the package, because the answer may move the border.

## In the Brazilian public sector, the law brings its own scissors
A city hall or a ministry does not cut the package alone. The procurement law cuts too, by another criterion. The object must be divided when division is technically viable and economically advantageous, in order to widen competition [@lei14133, arts. 40 and 47]. Division will not be adopted when the object is a single, integrated system and there is a risk to the whole [@lei14133, art. 40, § 3º]. The preliminary technical study has to justify the choice, to divide or not, and point to related or interdependent procurements [@lei14133, art. 18, § 1º]. The federal rule on technology procurement repeats the duty to justify [@in94, art. 12, § 2º]. We read both texts in December 2026, in the updated versions published by the Chamber of Deputies and by the Digital Government office.

These are two pairs of scissors with different questions.

| | Procurement item | Work package |
|---|---|---|
| Question | Who can compete for this piece? | Who benefits when this piece is ready? |
| Cuts well when | Each part has several suppliers | Each part serves somebody |
| Typical mistake | Dividing what only works together | Joining what could be competed for |

The conflict appears when the two cuts fall in different places. Two items, two winners, two schedules, and a stop that needs both. The English railway line in the next section is this on a large scale.

The rule itself holds a little-noticed help. The document that opens a procurement request must indicate any link or dependency with other requests, in order to determine **the sequence in which the procurements will be made** [@in94, art. 10, § 1º]. It is the Phase E arrow, written on an official form. Filled in with "not applicable", it hides what the wall showed. Filled in with the name of the other request, it takes the drawing of the stops into the process.

One way out that tends to respect both questions: divide into **items** by market and tie the **deliveries** together by stop, with the same acceptance date for everything a stop requires. Whether that fits your case is for the legal team to say. This lesson explains the relation between the two cuts and does not replace that opinion.

## The sum that decides between the ready-made part and the home-made one
Go back to packages 3 and 4 in the network. A supplier offers a product that integrates the machines and already brings the diary. It costs 950, plus a subscription of 8 a month. Building costs $900 + 250 = 1{,}150$, with no subscription, and with maintenance already inside the estimated benefit. Both yield the same 35 a month. **Made-up numbers.**

Over 36 months of use, the product costs $950 + 36 \times 8 = 1{,}238$. The benefit is $36 \times 35 = 1{,}260$. Balance: 22. Building has a balance of 110. By this sum, building wins by 88.

The supplier replies that they deliver sooner. How much sooner does it need to be? Each month gained is worth 35 of benefit, minus the 8 of subscription for that month: 27.

$$ 22 + 27m > 110 \quad\Longrightarrow\quad m > \frac{88}{27} \approx 3.3 $$

The product has to arrive at least four months earlier, counting the **procurement**. In a public body, procurement alone may eat up that advantage. In a private network with the supplier already approved, perhaps not.

The part the sum does not show is still missing. With the product, packages 3 and 4 become one, and the dip disappears: there is no longer a stop with the machines integrated and no diary. That is good. In exchange, so does the possibility of doing only 3 and finding that the machines already solved the problem. **Buying joins packages. Building lets you separate them.** Which of the two is worth more depends on how far you trust the estimate.

```svg alt="Axis of months gained from zero to six. The balance of building is a horizontal line at 110. The balance of buying starts at 22 and rises, crossing the other a little after three months" legenda="Lower axis: how many months earlier the product delivers. The blue line is building. The yellow one is buying. Before the crossing, building wins; after it, buying does."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M52 24V214H366" fill="none" stroke="#64748b" stroke-width="2"/><text x="52" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">0</text><text x="102" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">1</text><text x="152" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">2</text><text x="202" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">3</text><text x="252" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">4</text><text x="302" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">5</text><text x="352" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">6</text><text x="44" y="171.5" font-size="15" text-anchor="end" fill="#b9c5d2">50</text><text x="44" y="124.0" font-size="15" text-anchor="end" fill="#b9c5d2">100</text><text x="44" y="76.5" font-size="15" text-anchor="end" fill="#b9c5d2">150</text><path d="M52 110H352" stroke="#6aaeff" stroke-width="4"/><path d="M52 193L352 39" stroke="#facc15" stroke-width="4" stroke-dasharray="10 5"/><path d="M215 110V214" stroke="#e6edf3" stroke-width="2" stroke-dasharray="4 4"/><circle cx="215" cy="110" r="7" fill="#e6edf3"/><text x="60" y="99.5" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">build: 110</text><text x="236" y="157.0" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">buy: 22 + 27m</text><text x="200" y="262" font-size="15" text-anchor="middle" fill="#e6edf3">months gained by buying (m)</text><text x="200" y="282" font-size="15" text-anchor="middle" fill="#b9c5d2">Balance in thousands. Made-up numbers.</text></svg>
```

## The size of a package is a negotiation between two costs
Large packages take long to serve anybody. Small packages charge a toll per delivery: another approval, another training course, another window. A pencil model shows the trade.

Suppose a piece of work of $T$ months, divided into $n$ equal packages. Each delivery costs a toll $k$, in thousands of pounds. The total benefit, when everything is ready, is $b$ a month, and each package releases an equal share of it. If the packages come out at equal intervals, the benefit lost while waiting, compared with receiving everything on the first day, is

$$ \text{wait}(n) = \frac{b\,T}{n^2}\,(1 + 2 + \dots + n) = \frac{b\,T}{2}\left(1 + \frac{1}{n}\right) $$

The first package comes out at $T/n$ and carries $b/n$; the second, at $2T/n$; and so on. Adding the toll $kn$ and looking for the smallest total, you reach

$$ n^{*} = \sqrt{\frac{b\,T}{2k}} $$

::: exemplo Eighteen months of work
With $T = 18$, $b = 90$ and $k = 60$, the root is $\sqrt{1620/120} \approx 3.7$. Four packages cost $810 \times 1.25 + 240 = 1{,}252.5$. Three cost $810 \times 1.333 + 180 = 1{,}260$. A single one costs $1{,}620 + 60 = 1{,}680$. From three to four, the difference is almost nothing; from one to three, it is 420 thousand.
:::

Two lessons come out of the formula, and neither is the exact number. The first: **near the optimum, the curve is flat**. Arguing over three packages or four seldom pays for the meeting. Going from one to three does. The second: whoever wants smaller packages should attack the toll $k$. If approval costs 60 thousand per delivery, the problem is in the approval. Cutting $k$ to a quarter doubles the ideal number of packages.

The model assumes equal packages and evenly spread benefit, which our own gaps contradict. Use it to understand the direction, not to choose $n$.

# quebre
## A programme that had never been drawn as a whole
The railway line linking London to the west of England and south Wales received, from 2007, a series of projects: new trains, electrification, signalling, stations. Each had an owner. The ministry bought the trains. The network operator did the works. In 2016, the British national audit body told what happened when the arrows between them were found late [@nao2016].

The business case that brought all the parts together was ready in March 2015. The trains had been ordered more than two years before, and the electrification works had started more than a year before [@nao2016, p. 7]. The contract for the trains created fixed dates for electrification when the network operator had only recently found that it would need to develop a new type of electrification [@nao2016, p. 7]. Nor was there a critical path, with the dependencies between stages, before the works began [@nao2016, p. 8].

The estimated cost of the main stretch of electrification rose by 1.2 billion pounds against 2014, 70%, and reached 2.8 billion [@nao2016, p. 7]. The report's conclusion points to two causes added together: the lack of a plan joining the projects, and weaknesses in managing the works, such as optimistic estimates and incomplete surveys [@nao2016, p. 7, 8, 10]. The first is the one that concerns Phase E. The second is a reminder that a good cut does not repair badly estimated works.

In this lesson's language: there were projects, and packages were missing. The package "electric train running" needed train **and** wire, and each half was commissioned by a different house.

## What saved the middle of the road was a part that suited both worlds
The same story has a second half, told less often. In May 2016, the ministry decided that all the long-distance trains would be bi-mode, able to run on electricity or on diesel [@nao2016, p. 6]. Some stretches were postponed for lack of budget [@nao2016, p. 9], and the electrification shrank.

The evaluation made after opening measured the result. With the smaller works, the network delivered a little under 95% of the long-distance electric mileage the full plan foresaw. Part of the loss was offset because the bi-mode trains came to use the electric network also on services to the west, which were not in the original plan [@dft2023, p. 12]. The cut saved 0.90 billion pounds against the 2017 estimate, although the total was still 0.47 billion above the first one [@dft2023, p. 13]. The evaluation's conclusion is that the reduction in scope had little effect on the benefits for passengers [@dft2023, p. 15].

The bi-mode train is a **transition part that became permanent**. It made self-sufficient a stop which, with electric-only trains, would have been a dead end. In information technology, the role belongs to an adapter, to a data contract both systems understand, to a screen that shows cases from both paths.

Three cautions keep the case from becoming advertising. The part has a price: the audit estimated at up to 330 million pounds the net cost increase caused by the delays, with the change of trains included [@nao2016, p. 8]. The evaluation rated the long-distance investment as low value for money, with a ratio of 1.27 between benefit and cost [@dft2023, p. 15]. And the pandemic disturbed the measurement of demand. The case shows that **stopping well** is possible. It does not show that the programme was a good deal.

## A stop chosen in a hurry can be worse than the starting point
In October 2023, the British government cancelled the second phase of a high-speed line, the one that would go on to the north, and kept the first, between London and the Birmingham area. The first phase had been designed as part of a whole. It became a stop without having been designed as one.

What the audit found in 2024 serves as a checklist for any plan:

- **Worse service on one stretch.** The new trains will continue along the old line and, without changes to stations and infrastructure, will have fewer seats than those already running there [@nao2024, p. 10].
- **Leftovers.** 592 million pounds had already been spent on land and about a thousand properties for the cancelled phase [@nao2024, p. 7].
- **The price of closing.** Dismantling the second phase should take three years and cost up to 100 million [@nao2024, p. 7].
- **Works that go on with no use.** At one station, all the platforms will be built, although not all will go into operation in the programme, because changing would cost more [@nao2024, p. 6].

Two years later, the same institution recorded a sum every committee should see once. The ministry worked out the ratio between benefit and cost of **finishing**, compared with cancelling everything: between 1.5 and 6.4. And it reported what the ratio would have been if today's costs had been known when the works began, in 2020: between 0.3 and 0.4 [@nao2026, p. 7].

Both numbers are right at the same time. Whoever starts without designing stops reaches a point where continuing is reasonable and having started was not. The money already spent leaves the sum, as it should, and the cost of getting out enters it. A well-designed stop keeps that cost of getting out low, and so keeps open the question "is it worth going on?".

## Forty trains without a track
The light rail line for Cuiabá and Várzea Grande, in the Brazilian state of Mato Grosso, was planned for the 2014 World Cup. The works stopped in December of that year. The Federal Court of Accounts examined the funding, which it found in order, and recorded what contributed to the halt: purchases out of step with the progress of the works, a shortage of designs and advance payments for unusual goods [@tcu2019]. There are also lawsuits and a police investigation on the case, and nothing here reduces it all to a mistake in sequence.

Keep the part that concerns Phase E: **the purchase ran ahead of the package that would make it useful.** The trains existed. The stop "trains in storage" served nobody and cost storage and maintenance.

In July 2024, with the Court as mediator, the states of Bahia and Mato Grosso signed an agreement. Bahia bought the 40 trains for 820 million reais, in four annual instalments, to use in Salvador, and the manufacturer took on repairing what time had spoiled [@tcu2024]. The value of the leftovers, ten years later, depended on a question that fits any package: **if we stop here, is this any good to somebody else?** The train was, with repairs and with a city that needed it. A system made to measure, with the rules of a single company, seldom finds another Salvador. That comparison is this lesson's.

The master's dissertation by Juliana de Souza, at the Federal University of Mato Grosso, looked at those who were in none of these sums: the shops and the people around the halted works. With interviews, questionnaires and observation near a flyover, she records losses for local shops and a dissatisfied population [@souza2018]. We read only the abstract. The "service" line in the list of four accounts was born there: the intermediate state has residents.

```svg alt="Three bands. In the first, a bi-mode train passes from a stretch with a wire to a stretch without one and goes on. In the second, one line ends and joins another, with fewer seats. In the third, trains in storage with no track ahead" legenda="Three real stops. At the top, a part that suits both sides lets the service go on. In the middle, the service goes on with a loss on one stretch. At the bottom, the part that was bought has nowhere to run."
<svg viewBox="0 0 400 390" font-family="system-ui"><rect width="400" height="390" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">1. The part suits both sides</text><path d="M14 100H386" stroke="#94a3b8" stroke-width="4"/><path d="M14 46H210" stroke="#facc15" stroke-width="3"/><rect x="60" y="64" width="62" height="24" rx="7" fill="#34d399"/><rect x="68" y="69" width="12" height="9" fill="#0f1419"/><rect x="85" y="69" width="12" height="9" fill="#0f1419"/><rect x="102" y="69" width="12" height="9" fill="#0f1419"/><circle cx="74" cy="91" r="5" fill="#a9bdd3"/><circle cx="108" cy="91" r="5" fill="#a9bdd3"/><path d="M91 64L82 54L91 46" fill="none" stroke="#e6edf3" stroke-width="2"/><text x="300" y="60" font-size="15" text-anchor="middle" fill="#b9c5d2">no wire, diesel</text><text x="150" y="122" font-size="15" text-anchor="middle" fill="#b9c5d2">with wire</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M122 78H380"/></circle><path d="M14 134H386" stroke="#33404f" stroke-width="1.5"/><text x="14" y="160" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">2. Service goes on, with a loss</text><path d="M14 224H200" stroke="#6aaeff" stroke-width="6"/><path d="M200 224H386" stroke="#94a3b8" stroke-width="3"/><rect x="150" y="188" width="62" height="24" rx="7" fill="#facc15"/><rect x="158" y="193" width="12" height="9" fill="#0f1419"/><rect x="175" y="193" width="12" height="9" fill="#0f1419"/><rect x="192" y="193" width="12" height="9" fill="#0f1419"/><circle cx="164" cy="215" r="5" fill="#a9bdd3"/><circle cx="198" cy="215" r="5" fill="#a9bdd3"/><path d="M222 200H281" stroke="#a9bdd3" stroke-width="2.5"/><path d="M290 200l-11 -6v12z" fill="#a9bdd3"/><text x="100" y="246" font-size="15" text-anchor="middle" fill="#b9c5d2">new line</text><text x="288" y="246" font-size="15" text-anchor="middle" fill="#b9c5d2">old line, fewer seats</text><path d="M14 260H386" stroke="#33404f" stroke-width="1.5"/><text x="14" y="286" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">3. The part has nowhere to run</text><rect x="20" y="304" width="62" height="24" rx="7" fill="#fb8b8b"/><rect x="28" y="309" width="12" height="9" fill="#0f1419"/><rect x="45" y="309" width="12" height="9" fill="#0f1419"/><rect x="62" y="309" width="12" height="9" fill="#0f1419"/><circle cx="34" cy="331" r="5" fill="#a9bdd3"/><circle cx="68" cy="331" r="5" fill="#a9bdd3"/><rect x="90" y="304" width="62" height="24" rx="7" fill="#fb8b8b"/><rect x="98" y="309" width="12" height="9" fill="#0f1419"/><rect x="115" y="309" width="12" height="9" fill="#0f1419"/><rect x="132" y="309" width="12" height="9" fill="#0f1419"/><circle cx="104" cy="331" r="5" fill="#a9bdd3"/><circle cx="138" cy="331" r="5" fill="#a9bdd3"/><rect x="160" y="304" width="62" height="24" rx="7" fill="#fb8b8b"/><rect x="168" y="309" width="12" height="9" fill="#0f1419"/><rect x="185" y="309" width="12" height="9" fill="#0f1419"/><rect x="202" y="309" width="12" height="9" fill="#0f1419"/><circle cx="174" cy="331" r="5" fill="#a9bdd3"/><circle cx="208" cy="331" r="5" fill="#a9bdd3"/><path d="M250 336H386" stroke="#94a3b8" stroke-width="4" stroke-dasharray="8 8"/><text x="318" y="322" font-size="15" text-anchor="middle" fill="#b9c5d2">track not built</text><text x="200" y="372" font-size="15" text-anchor="middle" fill="#b9c5d2">40 trains stored for ten years</text></svg>
```

## The factory that bought the new machine and worked as if it were the old one
The fourth case has no building works. A United States maker of medical products, called MacroMed in the study, was losing market share and bought flexible equipment, able to switch product quickly. Pay per piece was abolished, and reducing stock became a written goal. Productivity barely improved and, by some measures, got worse [@brynjolfsson1996].

Visits to the factory showed why. People used the new machine as they had used the old one: they kept it running all the time, with as few changes as possible, and stock grew. The idea that an idle machine is a loss still ruled in everyone's mind, although it no longer held for profit or for pay. On the other side, some managers spoke of autonomy and said in private that they did not trust the operators [@brynjolfsson1996].

By the arrow criterion, the stop was ready. The machine had been bought, installed and switched on. Nothing was waiting for anything. What was missing was to retire what cancelled it. The company ended up separating one part of the factory to start with all the new practices together.

It is one case, told by the people who created the tool used to explain it, and the company appears under a fictional name. It does not prove that the matrix works. It does show a kind of failure that no drawing of technical dependencies can see.

## Six months by decree do not create packages
If the problem is a delivery that takes too long, why not order one every six months? The United States government tried. In 2010, guidance from the budget office asked large technology investments to deliver something in use every 12 months. Later the period fell to six.

The congressional audit office examined 89 investments in five departments. In 2014, 23 planned to deliver every six months, one in four, and 41 every twelve, fewer than half [@gao2014]. Two years later, the government's public dashboard said that 64% of software projects would deliver in six months. When the auditors asked seven departments for the data directly, the proportion was close to half [@gao2016].

Three lessons for anyone grouping gaps:

- **The deadline does not say what counts as a delivery.** Of the five departments, only one had fully defined what "functionality" was [@gao2014]. Without the sentence "from here on, a person can...", anything fits the target.
- **Not everything can be cut.** All five said that some programmes do not allow it, for example when they depend on physical works or on people's safety. The auditors themselves accepted the argument [@gao2014].
- **Money cuts too.** Insufficient or late funding was named by all five as an obstacle [@gao2014]. It is the bridge to the next lesson, [aula:fasef].

The reports show plans and statements. They do not compare the results of those who delivered in pieces with those who did not.

## What the three building cases have in common and what they do not prove
| Question | West of England line | High-speed line | Cuiabá |
|---|---|---|---|
| Had the stop been designed? | No | No | No |
| Is anybody served at it? | Yes, almost as planned | Yes, with a loss on one stretch | No |
| What allowed it, or prevented it? | A part that suits both worlds | Trains designed for long platforms | Purchase before the track |
| Are the leftovers any good to others? | Little discussed | Land, sold slowly | Trains, sold ten years later |

These are building works, not systems. They were chosen because independent audits told the middle of the story, a rare thing in company projects. The transfer is this lesson's. And three cases chosen for being instructive do not say how often a stop works out. In this search we did not find a study comparing, across many technology programmes, plans with and without designed stops.

## Five ways to spoil a well-written package
**The "foundation" package.** It holds only gaps nobody notices: record, integration layer, platform. The handsome name hides that the first stop serves no one. Repair: pull into it the smallest gap that somebody would notice. In the network, F, the same-day alert.

**The "rest" package.** The last on the list gathers what nobody wanted to discuss, almost always service for difficult cases and the retirement of the old way. It is the first to be cut. Repair: each retirement lives in the package it protects.

**The favour dependency.** "The identity team will help us." An arrow leading out of the programme, with no date and no name. Repair: either it becomes a written commitment from the other team, or the package changes so as not to need it.

**The stop with no expenses.** The plan says we can stop there and does not say what it costs to stay. The old system's contract, typing, checking: if there is no line for it, the stop is theatre.

**The border that follows the contract.** The supplier sells in three modules, and the plan gains three packages. The seller's border answers another question. Repair: buy as you can and **deliver** by the stops.

## When designing by result does harm
Cutting by visible result has a fault known to those who maintain systems. Each package pulls in the part of the foundation it needs and leaves the rest. After four packages, there are four pieces of foundation that do not match. The opposite argument deserves respect: sometimes it is worth paying for a whole base first, without anybody noticing, because patching later costs more.

Both positions have conditions. The base first pays off when it is **well understood**, when many packages will use it and when changing it later is expensive. The result first pays off when what people need is still under discussion. In doubt, a middle way: in the first package, build the foundation at the size that package uses, with the **design** the four will use. It costs more design and almost no building.

The other risk is political. "A stop in which you would accept staying" is read by some people as an invitation to cut the rest. It may well be one. A team that hides from the board that it is possible to stop at the second package protects its own programme and takes from whoever pays a decision that was theirs. Show the stop, show the dip, and defend what comes after with numbers.

## The manager who left the wall without a project
Iraci is the principal architect at the Jatobá Network. On Monday she redrew the wall, from the four boxes by department to the four packages by result. On Tuesday she found Wagner standing in front of the cards. He has run the laboratory for fourteen years.

"I was looking for Digital Laboratory," he said. "The signature went to the report. The machines and the dashboard are in package 3, which you call a dip. I had a project. Now I have three cards at other people's party."

The grouping is right, and this lesson's proofs support it. Wagner is right too. **Whoever draws packages by result redistributes budget, team and standing in the management meeting.** The wall didn't say so, and Iraci had thought only of the arrows.

### What each person stands to lose
Wagner promised his team a piece of work with a name. Two analysts turned down another post because of it. Lúcia, from operations, was given the stops without asking, and inherited the bill for the people who type. Otávio, from legal, now depends on a package that isn't his to meet the date for the certificate. Bruna, the director, approved the new cut in ten minutes, because the sums were good. Nobody there is acting out of vanity. In many organisations a named project is what allows you to hire, to speak and to be remembered.

Charles Galunic and Kathleen Eisenhardt followed ten divisions of a large technology company for eighteen months, with more than eighty people interviewed. The question was how a division **loses** an area that was its own. They found three paths. Divisions starting a new business lost it by failing at it and by competing with another division. Divisions growing fast let go of what was peripheral to look after the core. And mature divisions lost the core itself, when their way of working stopped fitting the market. For the corporation, these exchanges were a way of adapting [@galunic1996]. We read the abstract. These are business divisions, not architecture packages, and the study looks at the company more than at the person left without territory.

Iraci takes from it a question to put to Wagner plainly: was what he lost the **core** of the laboratory, or something at its edge? Signing a report is at the edge. Knowing whether a result can be released is the core.

### Three arrangements, and what each one charges
The first would be to give back the "Laboratory" box. Wagner leaves satisfied, and the circle between departments returns. The second is to keep everything and ask for maturity. It costs nothing on the spreadsheet and shows up in March, when the machines run late and nobody in the laboratory is surprised.

The third won. The packages don't change. Who answers for them does. Wagner becomes the owner of the **decision** on packages 3 and 4 together: he takes the 1,150 thousand question to the directors, with the right to recommend against it. And the rule for releasing a result outside the normal range, in any package, belongs to the laboratory, in writing.

**The price.** The head of reception, who was waiting for package 4, will have the diary's timing decided by another department, and complained with reason. One of the two analysts left all the same. And Wagner may recommend against a package Iraci likes. She accepted that risk: an owner who can only say yes is an ornament.

She also told him what she had done wrong: "I moved your department on a wall and let you find out alone. The cut I'm keeping. The way I did it, I won't repeat."

::: exercicio The conversation before the wall
You have redrawn a programme's packages, and the records department has lost the project that carried its name. Write, in up to six sentences, what you say to the head of that department **before** showing the new design. Then write the line that goes on the package's sheet.
:::
::: solucao
One version: "I want to show you something before the meeting. In the new design there is no longer a records project. The gaps are still there, inside the package 'I am recognised at any site', because on their own they didn't change anyone's life. That takes a name and a budget of your own away from you. What is the core of your work, the part no other department can decide? If I've cut it wrongly, today is when I can change it." On the sheet: "Rule for merging two records: decided by the records department, in every package."

**Marking, from 0 to 5.** Has the conversation before the design is public (1). Says clearly what the department loses (1). Explains the cut by the result, and not by the architect's opinion (1). Asks about the core of the work and is willing to change (1). Leaves a real decision in writing, and not a title (1).
:::

**One step up.** A principal keeps a second list beside the gaps: who had a project and will no longer have one, and goes to those people first. Bruna, the director, needs to look further back. For three years she has opened posts, and offered seats at the table, only to those who "have a project". She is the one who turned a box on the wall into a condition for existing. While that is the rule, every proposal to cut by result will meet a Wagner, and he will have a reason.

## Who lives in the intermediate state
The drawing asks who gains from each stop. It remains to ask who holds it up. In the Jatobá Network, the stop with two packages exists because two people type. The card says "temporary manual process". For them it is their job, with an indefinite end and no training, because "it will be over soon".

Three commitments fit in the package itself: telling those people for how long, at minimum, the role exists; counting their work as a cost, and not as a fact of the environment; and agreeing beforehand what they will do when the stop ends. It is not kindness. If they leave halfway, the stop falls.

# agora
## A package sheet, filled in
One page per package. This is the one for the second package of the fictional Jatobá Network.

| Field | Content |
|---|---|
| Name, in the words of whoever receives it | "I get my report without going back to the site" |
| Gaps | C digital signature, I service without a phone, D report on the phone |
| Waits for | Package 1, single record at all the sites |
| Arrows leaving the programme | Digital certificate, with the legal department; date 14 March; person responsible Otávio |
| Origin of each part | C: buy. D: build on the application that already exists. I: nobody buys or builds it; it is people and hours |
| Alternatives refused | Supplier's ready-made application: does not accept the single record before 2029 |
| Cost and benefit | 300 thousand; 25 thousand a month |
| Who loses if only half comes out | People who do not use a phone, if D comes out without I |
| Manual work until the next one arrives | Typing in results, 120 h a month, in the operations budget |
| What is left over if we stop | Signature contract, with cancellation in 60 days |
| What goes at the same time | Automatic printing of the report at the site; whoever asks for paper still gets it |
| Owner of the stop | Lúcia, operations |

Two fields do almost all the work: **who loses if only half comes out** and **what is left over if we stop**. Start with those when you have ten minutes.

## Ninety minutes to reach the stops
1. **10 min.** Read the list of gaps aloud. Whoever does not understand a card asks for it to be rewritten.
2. **15 min.** Each person writes, alone, two stops: "if the money ran out, I would accept staying when...".
3. **20 min.** For each stop, the group closes the set: what does this need? And that, what does it need?
4. **10 min.** Draw the intersection and the union of the two best-defended stops.
5. **15 min.** Call a package whatever lies between one stop and the next. Give it a name somebody outside understands.
6. **15 min.** Run the four accounts on each stop: service, truth, manual work, leftovers.
7. **5 min.** Write down the decision requested: how far to approve now, and what can only be approved as a block.

Invite a person who will work at the stop, and not only whoever will build it. With fewer than four gaps, skip the meeting: a list with a name against each item does the job.

## Four questions for a plan somebody else brought
- In which month, for the first time, does anybody outside the team notice a difference?
- If we stop after the second package, who is worse off than today?
- Is there a package that only makes sense with the next one? Then why are there two approvals?
- Which arrow leaves the programme, and which person is at the other end?

## Exercises
::: exercicio 1. Find the hole
Gaps: M before N, N before O, M before P. A package joins M and O. What problem does it create? Propose two groupings that work.
:::

::: solucao
The path M, N, O leaves the package and returns. The package waits for N, and N waits for the package. Two good groupings: {M, N, O} and {P}; or {M} and {N, O, P}. In the second, check: M comes before everything in the other box, and nothing goes back.
:::

::: exercicio 2. Count the stops
Four packages in a chain, 1 before 2, 2 before 3, 3 before 4. How many stops are there? And if the four do not depend on each other?
:::

::: solucao
In a chain, 5: none, 1, 1 and 2, up to 3, all. Without dependency, every set is closed: $2^4 = 16$. Dependency reduces the choice and simplifies the conversation. Independence gives freedom and demands a criterion.
:::

::: exercicio 3. The dip
Packages: X costs 200 and yields 10 a month; Y depends on X, costs 400 and yields 8; Z depends on Y, costs 100 and yields 9. Period of 40 months. Which is the best stop? What do you ask of the board?
:::

::: solucao
X: $400 - 200 = 200$. Y: $320 - 400 = -80$. Z: $360 - 100 = 260$. Stops: X, 200; X and Y, 120; all three, 380. The best is to do everything. The stop with X and Y is a dip. Ask for X now and, later, for Y and Z in a single approval, which add up to 180. If Z yields 5 instead of 9, it is worth 100, the pair is worth 20, and the answer comes to depend on a fragile estimate: better to measure first.
:::

::: exercicio 4. The supplier's deadline
Building has a balance of 90. Buying has a balance of 15 and yields 20 for each month gained, with the subscription already deducted. Procurement takes 5 months. The supplier installs in 4 months; the team builds in 12. Does buying win?
:::

::: solucao
Buying arrives in $5 + 4 = 9$ months, 3 earlier. Balance: $15 + 3 \times 20 = 75$, less than 90. Building wins by a little. If procurement took 4 months, the gain would be 4 months and the balance 95. **One month of procurement decides.** Ask how long the last three took, not how long it ought to take.
:::

::: exercicio 5. A proof
Prove that the number of stops never falls when a dependency arrow is removed.
:::

::: solucao
Let $F$ be closed with the arrow. All its requirements are still met when one of them is removed. So $F$ is closed without the arrow. Every set that was closed before is still closed afterwards, and others may appear. The number does not fall.

Reading: each adapter that removes a dependency buys new stops. The bi-mode train did this.
:::

::: exercicio 6. The sandwich
A school wants to replace the paper report card with an online portal. The office will only open the portal after teachers have entered their marks in it. Teachers will only enter them after the portal is open and tested. Undo the circle and say what might vanish from the list.
:::

::: solucao
What each side needs to see is smaller than what it asks for. Cut the portal in two: *portal for one class, with last term's marks*, which waits for nobody, and *portal for all the families*. The order becomes: portal for one class, entry by the teachers, portal for all.

What might vanish is the top half, because after the first month "the portal already exists". Write down the retirement too: while the paper report card is still the valid document, some teachers will fill in both, and paper will win, being what they already know.
:::

::: exercicio 7. The law's cut and the cut by use
A court wants video hearings in 40 districts. There are three parts: room equipment, a scheduling system and an internet link. Each has dozens of suppliers. Somebody proposes three independent tenders. What do you ask before agreeing?
:::

::: solucao
First, what a stop is here: **one district** with all three parts, and not one part in 40 districts. Three contracts with delivery orders of their own can produce 40 equipped rooms and no hearing.

Dividing into three items may be good for competition. What has to be the same in all three is the **ordered list of districts** and the acceptance date for each district. Ask also what happens to whoever won the equipment if the link is late: are they paid for delivery or for a working room? And record the dependency between the requests in the document that opens them. An answer that refuses to divide in the name of the "integrated system" has to show the risk to the whole, and not the comfort of having a single supplier.
:::

## A qualifying question: the appointments centre
**The case, fictional.** The Araçá Valley health consortium brings together 11 towns. It wants a single appointments centre for consultations. The gaps: common record (K), equal priority rules (R), hospital diaries in a single system (S), text alerts (V), face-to-face service for people who do not receive texts (W), public view of the waiting list (Q) and retirement of the 11 paper lists (T). Arrows: K before S and V; R before S; S before Q and T; W before V.

**The data do not agree.** The coordinators say R takes two months. The minutes of the last meeting show that three towns do not accept the proposed rule. The diary supplier says that "the product already comes with priority rules". The state government will pay, if there is a visible result before December. One hospital has already bought a system of its own.

**The request.** In up to two pages: the packages, the stops, the one you recommend as first, what to buy, build or reuse, and what you do **not** know.

::: solucao
There is no single answer. There are answers that can be defended.

**One of them.** Package 1: {K, W, V}, "I am told about my appointment", on top of today's lists. It is closed, it serves before December and it does not depend on the missing agreement. Package 2: {R, S}, with R treated as a negotiation, with an agenda and a deadline, and not as a task. Package 3: {Q, T}. The stop after the first is good: 11 lists continue, with alerts.

**Another, equally serious.** Start with R, without technology, with the eight towns that agree. You gain the hard part early. You lose December's visible result.

**The trap.** Accepting that the product settles R. It brings *a* rule. Who falls behind in the queue is a public decision, and buying the product would take it without anybody voting.

**Marking looks at six points.** The sets are closed. W was not left to the end. The disagreement over R appears as a named risk, and not as a footnote. The hospital that already bought is treated as a part to reuse or as a written exception. The first stop has a cost of staying. The text says what is still unknown and how to find out. Serious failure: proposing the complete centre for December.
:::

## Research that fits in one term
**Question.** In technology programmes of the Brazilian federal government, do contracts ended early leave anything in use?

**Method.** Take development contracts ended early in two or three bodies, with a public termination record. For each one, classify: what was delivered is in use, was put away or was lost. Two people classify separately. Compare contracts whose stages were described by result with those described by module.

**Data.** Contracts, amendments and acceptance records; questions through freedom of information requests where something is missing.

**Threats to validity.** Whoever writes better stages may also manage better. "In use" depends on who answers. Terminated contracts are a sample of bad cases. The study describes and raises a hypothesis; it does not prove cause.

# lembrar
## What is firm and what is a bet
**Proved.** Grouping gaps can create a circle they did not have. Slicing between closed sets never does. Union and intersection of stops are stops. These are proofs, and they hold whenever the arrows are right.

**Observed in studies and audits.** Dependencies cluster in few items, in five products examined [@carlshamre2001]. Architecture plans left out the projects [@buckl2009]. Programmes without a joint design paid dearly for it, in the cases we read [@nao2016].

**Observed in one case.** New technology with old practices intact yielded little, in the factory studied by Brynjolfsson and colleagues [@brynjolfsson1996].

**A reasonable bet.** That designing the stops before the packages improves the result of a programme. The argument is good, the cases point the same way, and we did not find anybody who has measured it.

## What is still under discussion
**Can packages be calculated?** Tyson Browning reviewed in 2001 the use of matrices that show what is linked to what in products, teams, activities and parameters, with industrial examples, and discussed benefits and barriers [@browning2001]. The engineering tradition bets on algorithms that group what is strongly linked. This lesson's groups by what somebody notices. The two disagree when strongly linked items serve nobody on their own. Useful research would give the same list of gaps to both methods and compare the stops.

**Should money follow pieces that can be sold?** Mark Denne and Jane Cleland-Huang argued, in 2004, for funding software in pieces the customer values, in the sequence that raises the project's present value [@denne2004]. Gustavo Taveira, Antonio Juarez Alencar and Eber Schmitz, at the Federal University of Rio de Janeiro, took the idea from one project to a set of them, with the common parts made only once [@taveira2010]. In the method, the base nobody buys is divided too, and each piece of it is built when some delivery asks for it [@taveira2010, p. 24]. It is an answer to the "foundation" package. Still to be discussed is the case in which whoever receives does not buy: public service, regulation, security. There, "what the customer values" does not show up in a price.

**How do we include uncertainty without drowning the meeting?** Camila Dutra, in a doctoral thesis at the Federal University of Rio Grande do Sul, built a model with 38 criteria, interdependence between projects and simulation, and partly validated it in companies [@dutra2012]. It is rigorous and asks for a great deal of data. The table of seven stops asks for little and ignores uncertainty. Olawole Oni, in a doctoral thesis at University College London, tested the question on 32 software release planning problems: plans chosen with uncertainty in the sums had higher expected value and higher expected punctuality than those chosen without it [@oni2020]. These are values measured inside a model, not in companies, and he himself warns that the result may not hold beyond those 32 cases [@oni2020, p. 106]. It remains to be known at what point the larger model begins to change real decisions.

## What would make this lesson change its advice
- A study of many programmes showing that designed stops are used to cut what ought to continue, with a loss for those who would be served.
- Evidence that complete foundations, made first, cost less in total in ordinary organisations.
- A documented case in which cutting by department worked better, with the reasons.

## If you keep five sentences
1. Draw the stops first; a package is what lies between one and the next.
2. A package that is only worth it with the next one is approved together with the next one.
3. Buying, building and reusing change the arrows, and not only the price.
4. Retirement is a gap: without it, the old undoes the new.
5. Every stop has residents. Ask them beforehand.
