# ideia
## To decide is to accept that turning back will now cost something
A team can talk about changing its database for a whole year without deciding anything. It can also decide in one minute, unawares, when someone stores the first real order in a database chosen out of habit. What separates the two cases is a fact: from some point on, undoing has a price. The conversation did not change that price; the stored order did.

::: definicao Architecture decision (this lesson's working definition)
It is a choice between possible options that (1) has created or will create a **commitment**, that is, something that takes work, money or agreement to undo; (2) carries that cost above the limit the organisation agreed, or reaches people beyond those who chose; and (3) affects the system as a whole: its shape, its qualities or what others may assume about it.
:::

The three parts do different jobs. The first separates a decision from an intention: "we will use events in future" commits nobody yet. The second is the lesson's yardstick. The third stops every large expense from becoming architecture: signing the office lease is costly to undo and does not change the system.

Ann Langley, Henry Mintzberg and colleagues looked at research on decisions in organisations and pointed to a bad habit: treating "the decision" as something solid, with a set time, when the relationship between committing and acting is full of ambiguity. There is action without decision, there are decisions that never become action, and issues are linked in networks rather than standing in a queue [@langley1995]. Keep that criticism in mind. It does not destroy the yardstick, but it warns us that the yardstick measures **choices somebody noticed**, and many commitments are born without anybody noticing.

## Architecture stopped being only the drawing
For a long time, "software architecture" meant structure: boxes, connections, shape. In 1992 Dewayne Perry and Alexander Wolf already included a third ingredient, the reasons for the choices, alongside the elements and the form. Yet the reasons stayed a footnote for more than a decade: the methods of the time mentioned their importance and gave little guidance on how to record them, according to the review by Uwe van Heesch, Paris Avgeriou and Rich Hilliard [@heesch2012, p. 1].

The turn came in 2005. Anton Jansen and Jan Bosch proposed seeing architecture as a **set of explicit design decisions**. Their argument is about loss: almost all the knowledge of the decisions is embedded in the system, with no representation of its own, and so it evaporates. The architecture becomes costly to change, complex, and wears away as it evolves [@jansen2005]. From then on, the question "what is the architecture?" has had a second possible answer. The first is a diagram. The second is a list: "these are the choices that hold the diagram up".

Philippe Kruchten organised that list into four types, which other research still uses [@soliman2019, p. 26; @shahbazian2017, p. 9].

| Type | What it states | At the co-operative |
|---|---|---|
| existence | something will exist in the system | "there will be a database for orders alone" |
| ban | something will not exist | "no report reads that database directly" |
| property | a rule or quality that runs through everything | "every message carries a date with its time zone" |
| executive | something about business, people or process that limits the others | "we will only use products with support in Portuguese" |

The table helps because the rows hide in different ways. Existence shows up in the diagram. A property shows up nowhere: it is in every box at once. An executive decision tends to sit in a contract or in a director's head. And the ban is the most invisible of all, because it leaves no part to point at. It is the subject of the next lesson, [aula:naoescopo].

## Four authors, four yardsticks
Almost every definition uses the word "significant": architecture is the set of *significant* decisions. The word pushes the problem further along. Significant to whom, measured how? The authors disagree more than it seems.

**The yardstick of subject.** Michael Nygard, in the text that made the short decision record popular, calls significant those decisions that affect structure, non-functional characteristics, dependencies, interfaces or construction techniques [@nygard2011]. You decide by topic. It is quick, and anyone can apply it. Its flaw is that the topic does not tell you the size: an interface read by one team and another read by forty fall into the same drawer.

**The social yardstick.** Martin Fowler reproduces an argument by Ralph Johnson against definitions based on structure. What makes a component significant? The project's experienced people say it is. Architecture would be their shared understanding of the system, a social construct; so the same database can be architecture in a records system and a detail in a medical imaging program [@fowler2003, p. 2-3]. This is the most honest yardstick about how things happen, and the most dangerous: it has no way of saying that the experienced people were wrong.

**The yardstick of change.** The same text holds another of Johnson's ideas: architecture is the decisions you wish you could get right early, because you *perceive* them as hard to change [@fowler2003, p. 3]. Michael Waterman, after listening to 44 people from 36 organisations for his doctoral thesis, joined the two: architecture is the set of decisions that the experienced members of a team need to understand and that are difficult, and therefore expensive, to change during development [@waterman2014, p. 32].

**The yardstick of money.** Eltjo Poort and Hans van Vliet propose a calculation. The significance of a concern is the budget the organisation would have to set aside to deal with it: the cost of addressing it plus the risk, which is the sum of probability times impact for each thing that can go wrong [@poort2012, p. 6-7]. Here, how hard it is to turn back is only one of the terms.

A fifth yardstick, by Olaf Zimmermann, is a list of questions for triage in a minute or two: high value or risk to the business, the interest of someone with a lot of weight, a quality far beyond the usual, an external dependency nobody controls, an effect that cuts across the system, novelty for the team, and a history of trouble in a similar context. The author warns that the list is not a weight calculator [@zimmermann2020].

What changes in practice? Apply each one to the co-operative's four choices.

| Choice | Subject | Social | Change | Risk and cost |
|---|---|---|---|---|
| button colour | no | no | no | no |
| database | yes | depends | yes | yes |
| order number | yes | only if someone notices | yes | yes |
| date format | yes | almost never | no, it is 2 days | depends on what breaks |

The last row is the one that teaches. Whoever uses the social yardstick or the one of change lets the date through. Whoever uses the one of subject catches it, but also catches dozens of interfaces that do not matter. The lesson's yardstick reaches the date by another route, that of reach. **No yardstick is neutral: each has a favourite kind of mistake**, and choosing the yardstick is choosing which mistake you would rather live with.

## What the lesson's yardstick leaves out
Cost of return and reach fit into a ten-minute conversation. The price of that economy is three blind spots.

**Harm before the return.** A choice can be undone in a day and, until it is undone, can have exposed the data of thousands of people. Reverting the program costs little; reverting the consequence costs infinity. Security, privacy and physical safety call for a third question: "while it is wrong, who gets hurt?".

**The chance of wanting to return.** Changing programming language would take years, and perhaps nobody will ever want to. A choice that is very costly to undo and almost certain calls for less conversation than one that is costly and doubtful. Poort and van Vliet's calculation captures this and the lesson's yardstick does not.

**The absence of an alternative.** If the law says a document must be kept for five years, there is no decision, there is a **constraint**. What can still be decided is how to comply with it.

## Two theories that say the yardstick arrives too late
The lesson supposes that you can estimate the cost of return at the moment of deciding. Two traditions, born far from software, doubt it for different reasons.

**The dilemma of control.** David Collingridge studied how societies try to govern technologies, and the problem he described carries his name. At the beginning, a technology can still be changed, and nobody knows well what harm it will bring. By the time the harm is visible, it is so deeply embedded that change costs too much, or is no longer possible [@eguiluz2025, p. 1, 4]. Replace "technology" with "design choice" and a flaw appears in the first column. **The number is least certain exactly when it would be most useful.** On the first day, the team estimates badly and can change everything. In the third year, it knows precisely what it costs, and can no longer do it.

Audley Genus and Andy Stirling, who reread the whole body of work, note that the dilemma is cited far more than it is studied, and that the forgotten parts deal with method and with the philosophy of decision [@genus2018]. A hurried use concludes that there is nothing to be done. The reading that serves this lesson is another: if you cannot know early, choose in such a way that you can still correct when you do know. The yardstick stops being a forecast and becomes a request, to keep the way back cheap while you learn.

**Wicked problems.** Horst Rittel and Melvin Webber wrote in 1973 about the planning of cities and public services. For them, there are problems where the formulation is already the solution: whoever defines what is wrong has already chosen where to go. Such problems have no immediate test and no natural stopping point, and each attempt leaves marks that cannot be erased. When the action cannot be undone and the consequence lasts, the authors say, every attempt counts [@rittel1973, p. 161-163].

The blow to the yardstick comes from the first idea. The co-operative's four choices arrived on the board ready-made. Whoever wrote them had already decided that the problem was "build an app". If the problem were "older people cannot place an order", the list would hold a telephone, a delivery person who takes notes and calling hours, and no database at the top. **The decision that costs most to undo tends to be how the problem was described, and it never appears on the list of choices.**

The two criticisms do not reach equally far. Most of a team's work is much tamer than a city: you can test, measure and turn back. Rittel and Webber acknowledge that engineering has problems of that kind [@rittel1973, p. 163]. So the yardstick still serves, with one question placed before it: "who said this is the problem, and who would disagree?".

## Neighbours that get confused with it
**A requirement that changes the architecture** is a need; the decision is the answer to it. Lianping Chen, Muhammad Ali Babar and Bashar Nuseibeh interviewed 90 practitioners to characterise these requirements, and treat the two sides as things that influence each other [@chen2013]. The lesson [aula:atributos] deals with them.

**An assumption** is something taken as true without proof. A decision always rests on a few. When the assumption falls, the decision may fall with it, and the part "Break it" shows a case where that cost a rocket.

**A record** is the text that tells the story of the decision. There are decisions without records and records without decisions. The format is in [aula:adr].

**Reversibility** is the property that the first column of the yardstick measures. How to adjust rigour to it, with one-way and two-way doors, is the subject of [aula:reversivel]. What matters here is the step before: finding out which choices deserve that question.

# imagine
The wall gets one thing right that often goes unnoticed. Nobody finds out that a wall holds up the floor above by looking at the wall: they find out by looking at what is **resting** on it. Software is the same. The order number has nothing special inside it. What makes it a wall is the labels, invoices and spreadsheets that rest on it.

It misleads in two ways. In the house, the wall was born structural, and the plan shows it. In software, a plasterboard partition becomes structural after it is finished, because someone in another room rested a slab on it without saying so. The classification of a choice changes over time, and nobody gets a notice.

And a house has physics. In software you can take the weight off the wall. Fowler tells of a database administrator who created a way of changing the schema and carrying the data along; with that, the schema stopped being architecture in that project. Hence his conclusion that one of the most important tasks of whoever does architecture is to **remove architecture**, by finding ways to eliminate what is irreversible. Johnson supplies the limit: you can make any one aspect of software simple to change, but not all of them at once, because each such convenience adds complexity [@fowler2003, p. 4].

What the analogy hides is who lives upstairs. In a renovation, the person who decides to knock down the wall usually lives in the house. In a system, the floor above belongs to another team, or to a person who uses the service and was never invited to the meeting.

# preveja
## We confuse difficult with important
The lesson showed a team that spent six hours on a button. The explanation most often repeated is a satire by C. Northcote Parkinson about a committee that approves a power station in minutes and debates a bicycle shed at length. It is a good story, and it is not data. In this search we did not find an experiment that tested the original version, with a committee and an agenda.

We found something more useful, at the level of the individual. Aner Sela and Jonah Berger started from a rule everyone uses: important decisions tend to be difficult. What if the mind applies the rule backwards, "this is difficult, so it must be important"? In one of the four experiments, the task was to choose between two flights, and the difficulty was nothing more than a font that was hard to read. When the choice had been presented as unimportant, the bad font raised the average time from 35.9 to 51.3 seconds, and people began to say that getting it right mattered more: from 3.6 to 5.1, on a seven-point scale. When the choice had been presented as important, the font changed nothing. And when people were warned that the font might get in the way, the effect almost vanished: 37.5 seconds [@sela2012].

The paper's first experiment matters even more to this lesson, because of the way "important" was created. For half of the 106 people, the choice was final. For the other half, it could be changed whenever they liked. That is our first column. With a reversible choice and options that were laborious to compare, people spent more time than they wanted to and came out less satisfied [@sela2012].

::: limite How far this goes
These are individual choices, lasting seconds, made by paid participants online. An architecture meeting has hierarchy, history and hours. The leap between the two is an inference of this lesson, plausible and untested.
:::

What you can take into Monday is the correction that worked in the experiment: **name the source of the difficulty**. Before accepting that a topic deserves another hour, someone asks: "is it difficult because the consequences are large, or because there are many similar options?". In the second case, drawing lots is a decent method.

## A group talks about what everyone already knows
Why did the database get one hour? A likely cause is not laziness. It is the way groups exchange information. Jessica Mesmer-Magnus and Leslie DeChurch brought together 72 studies, with 4,795 groups. In the subset that measured what gets talked about, groups spent far more time on information everyone already had than on information only one person had: a corrected correlation of 0.69, from 23 samples. And the tendency was **stronger when the task had no answer that could be demonstrated**, 0.86 against 0.62 [@mesmer2009].

An architecture decision is almost always of the second kind: there is no answer key. So the person who knows that the stockroom reads that date, and is the only one who knows, tends not to speak, or to speak once and not be heard. The button colour, which everyone can see, takes up the room.

The same data bring the remedy. Structured discussion and co-operation went together with more exchange of information [@mesmer2009]. The column "how many teams change" is a structure of that kind. It forces you to ask, for each choice, a question whose answer is in the head of somebody who is keeping quiet.

::: exemplo A round that takes six minutes
Before any debate, each person writes down, alone, the answer to two questions per choice: "what do I know of that touches this?" and "who would suffer if it changed without warning?". Then the answers are read aloud, without comment. Only then does the debate begin. The written round separates what people know from what they dare to say.
:::

## The same number changes the following month
The yardstick depends on estimating days. How far can such an estimate be trusted? Stein Grimstad and Magne Jørgensen gave the same sixty tasks to seven experienced professionals, over three months. Without notice, six tasks came back, at least a month apart. The difference between the two estimates **by the same person for the same task** was 71% on average and 50% at the median. In 28 of the 42 pairs it was above 25% [@grimstad2007, p. 1, 8]. There are only seven people, and the authors themselves name that as a threat to robustness [@grimstad2007, p. 4].

The common forecasting mistake is therefore double. Whoever reads "60 days" imagines a measurement, and it is a guess with a wide margin. And whoever discovers the wide margin concludes that the yardstick is useless, which is wrong too. The part "Watch it unfold" shows that a yardstick that is poor around the limit can be excellent far from it.

## Whoever decides does not always hold the title
Ask a company who makes the architecture decisions and you will be given a job title. Klara Borowa, Dominik Nowak and Mikołaj Nowak asked 54 people from different companies, most of them in Poland and other European countries. In 38 of the 54 teams there was no formal architect [@borowa2026, p. 5]. The final word usually lay with senior people or technical leads, in an informal role, sustained by the recognition of colleagues [@borowa2026, p. 13]. Among people with up to three years of experience, 26% said they never take part in these decisions [@borowa2026, p. 7].

In Brazil, Fagner Candido da Silva's master's dissertation, at the Federal University of Pernambuco, heard 33 people responsible for architecture decisions. Thirty-one said the team decides together, and 17 said there is no particular moment: decisions come up at any time [@silva2023, p. 60]. It is a convenience sample, recruited on social networks, and the author says this limits how far it can be generalised [@silva2023, p. 71].

Put the two studies together. If there is neither a title nor a set time, **an architecture decision does not announce itself**. Someone has to recognise it in the middle of an ordinary task. That is what a short yardstick is for: one that fits into everybody's memory, including that of the person who arrived yesterday.

# rodar
## How many days of mistake pay for an hour of recording
The lesson's yardstick has a limit, 10 days, and the lesson says it belongs to the team. Where does a team get its own? You can derive it from three numbers that are easier to discuss than the limit itself.

Call $r$ the cost of discussing and recording a choice. Call $p$ the chance that someone will need to change it, or understand it, while the system lives. Call $q$ the share of the loss that the record avoids, because newcomers do not repeat the investigation or undo something that had a reason. And call $L$ the loss in days if the change is made blind.

::: teorema The limit that pays for the record
If the only aim is to spend the fewest expected days, recording the choice is worth it when
$$ p\,q\,L > r, \qquad \text{that is,} \qquad L > L^* = \frac{r}{p\,q}. $$
:::

::: demonstracao
Without a record, the expected loss is $pL$. With a record, you pay $r$ for certain, and the expected loss falls to $p(1-q)L$. Recording costs less when $r + p(1-q)L < pL$. Subtracting $p(1-q)L$ from both sides leaves $r < pqL$. Since $p$ and $q$ are positive, dividing by $pq$ keeps the inequality.
:::

With numbers invented for the lesson: recording takes half a day, there is 1 chance in 4 that someone will need it, and the record avoids one fifth of the loss. The limit comes to $0.5 / (0.25 \times 0.2) = 10$ days. The co-operative's yardstick did not fall from the sky: it is equivalent to those three bets.

That changes the conversation. "Is ten days a lot?" has no answer. "Does one of our records really take half a day?" does. If the team adopts a one-page template and the cost falls to one hour, an eighth of a day, the limit falls to 2.5 days. **The way to record more decisions is not to ask for discipline; it is to make recording cheaper.** In a survey of 81 practitioners, most of them in Australia and New Zealand, the most cited cause of not documenting the reasons for a design was lack of time or budget, 60.5%; only 4.9% said they did not know it was needed [@tang2005, p. 11].

What does it really cost? There is one measurement, from a single project. Van Heesch and colleagues documented, after the fact, the 56 decisions of one system, with reasons, relationships and order. They spent about 0.65% of the total development effort, less than one hour in every hundred [@heesch2012, p. 15]. Most of it went on rediscovering the decisions, because nothing had been written at the time. One project does not make a law, but it suggests that the cost people claim and the cost they would actually bear may be far apart.

The model has a serious limit: it treats the loss as days of work. If the loss is the trust of the people who use the system, or someone's safety, do not convert it into days to fit the formula. Record it.

## The "or" in the yardstick is a strong claim
The yardstick joins two reasons with "or". It looks like a detail of wording, and it is a hypothesis about what it costs to agree with other teams.

Suppose undoing takes $d$ days of your own work plus $k$ days for each team beyond the first: meetings, waiting, testing together. The loss becomes $L = d + k(t-1)$, with $t$ teams. Recording when $L \ge L^*$ is a straight line. Recording when "$d \ge L^*$ or $t > 1$" is a step. Do the two say the same thing?

Go back to the date: 2 days, 3 teams. The line gives $2 + 2k$. With a limit of 10, it only becomes a decision if $k \ge 4$. If agreeing with a neighbouring team takes 3 days, the sum is 8, and **the date goes back to being a detail**. The answer to the prediction, "it records 3 choices", depends on that hidden hypothesis.

::: teorema When the step and the line agree
Let $m$ be the smallest possible cost of return, in days. For every $d \ge m$ and every integer $t \ge 1$, the "or" rule and the line rule give the same classification if, and only if, $k \ge L^* - m$.
:::

::: demonstracao
With $t = 1$, both rules ask whether $d \ge L^*$, and they always agree. With $t \ge 2$, the "or" rule always records. The line records when $d + k(t-1) \ge L^*$. The left-hand side grows with $d$ and with $t$, so the hardest case is $d = m$ and $t = 2$, which requires $m + k \ge L^*$. If that condition holds, it holds for all the other cases, and the rules agree. If it does not, the pair $d = m$, $t = 2$ is recorded by one and not by the other.
:::

For the co-operative, with $m = 1$ and $L^* = 10$, the "or" claims that agreeing with **one** neighbouring team takes at least 9 days. In a company where the teams have lunch together, that is an exaggeration, and the yardstick will fill the agenda. Between different companies, with a contract in the middle, 9 days is optimistic.

There is a reason to suspect that $k$ is larger than people say. If each team is ready on the agreed date with probability 0.9, and the delays are independent, the chance that all are ready is $0.9^t$. With 3 teams, 73%. With 4, 66%. With 8, 43%. A change that has to be simultaneous does not add difficulties: it multiplies chances smaller than 1.

## The yardstick errs a lot in the middle and little at the ends
What if the estimated days come with the noise that Grimstad and Jørgensen measured? The calculation supposes that the true cost exists and that the estimate multiplies it by a random factor with median 1 (a log-normal distribution). We chose the spread of 0.42 so that two estimates of the same task differ by 50% at the median, as in the study.

| True cost | Chance with one estimate | Chance with the mean of two |
|---|---|---|
| 1 day | 0% | 0% |
| 2 days | 0% | 0% |
| 5 days | 5% | 1% |
| 8 days | 30% | 24% |
| 10 days | 50% | 50% |
| 12 days | 67% | 72% |
| 20 days | 95% | 99% |
| 40 days | 100% | 100% |
| 60 days | 100% | 100% |

Read the middle column. A choice that takes 40 or 60 days meets the yardstick practically every time, even with such unstable guesses. One of 1 or 2 days never does. The confusion lives between 5 and 20 days: exactly at the limit, the yardstick is a coin toss.

```svg alt="S-shaped curve: the chance of recording is almost zero up to 2 days, one half at 10 days and almost one from 20 days; the band between 5 and 20 days is highlighted as the zone of doubt" legenda="The bottom axis grows by multiplication. Find the true cost of your choice and go up to the curve. Outside the yellow band, a poor estimate already classifies correctly."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="178" y="46" width="108" height="150" fill="#3a3216"/><path d="M52 40V196H380" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M232 46V196" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><polyline points="52,196 106,196 138,196 160,194 178,189 192,179 204,166 215,151 224,136 232,121 239,108 246,96 258,78 269,66 278,58 286,53 304,48 318,47 340,46 372,46" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="232" cy="121" r="6" fill="#facc15"/><text x="52" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">1</text><text x="106" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">2</text><text x="178" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">5</text><text x="232" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">10</text><text x="286" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">20</text><text x="372" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">60</text><text x="44" y="51" font-size="15" text-anchor="end" fill="#e6edf3">1</text><text x="44" y="201" font-size="15" text-anchor="end" fill="#e6edf3">0</text><text x="60" y="19" font-size="15" fill="#6aaeff">chance that the yardstick says record</text><text x="232" y="41" font-size="15" text-anchor="middle" fill="#facc15">zone of doubt</text><text x="114" y="184" font-size="15" text-anchor="middle" fill="#34d399">clear detail</text><text x="336" y="84" font-size="15" text-anchor="middle" fill="#34d399">clear decision</text><text x="214" y="246" font-size="15" text-anchor="middle" fill="#94a3b8">true cost of turning back, in days</text></svg>
```

It looks like a reason to take great care over the estimates in the middle. The sums say the opposite. Classifying wrongly costs the difference between what was spent and what should have been spent, $\lvert pqL - r \rvert$, and that difference is **zero at the limit**. With the lesson's numbers, and counting a day as 8 hours:

| True cost | Chance of the wrong class | Price of the mistake | Average loss |
|---|---|---|---|
| 5 days | 5% | 0.25 day | 6 minutes |
| 8 days | 30% | 0.10 day | 14 minutes |
| 12 days | 33% | 0.10 day | 16 minutes |
| 20 days | 5% | 0.50 day | 12 minutes |
| 40 days | less than 0.1% | 1.50 days | less than 1 minute |

The yardstick errs a lot exactly where mistakes cost little. A second estimate, for a true cost of 8 days, lowers the chance of a mistake from 30% to 24% and saves, on average, 3 minutes. Any meeting held to obtain it costs more than that.

A working rule follows that goes against custom: **near the limit, do not refine the estimate; pick a side and carry on**. Far from it, do not refine either, because the class does not change. Arguing whether the database takes 50 or 70 days is a waste. A second opinion is worth having when what is in doubt is not the days: somebody may get hurt, or perhaps there is a team nobody remembered.

The calculation has two weaknesses. It supposes that the two estimates err independently, and two people who learnt from the same project err together. And it supposes there is no bias: if the team always estimates low, the whole curve shifts, and 15-day choices pass as details. The second problem is corrected by looking back, with one question each quarter: "what did we call a detail that turned out to be costly?".

## Ten small choices can make a large one that nobody chose
The yardstick looks at one choice at a time. There is a kind of commitment it does not see, by construction.

The economist Alfred Kahn gave the name tyranny of small decisions to the case where many transactions, each limited in size and horizon, add up to a result that the same people might reject if somebody put it to the vote [@kahn1966]. William Odum took the idea to ecology. Nobody planned to destroy nearly half of the coastal marshland of Connecticut and Massachusetts between 1950 and 1970. It took hundreds of small conversions. The large decision happened after the fact, by accumulation, without the central question being asked at any level [@odum1982, p. 728].

At the co-operative, it would go like this. Someone asks for a report, and the shortest path is to read the orders table directly. Undoing takes 4 days. A detail. The following month, another report, 4 more days. A detail.

| Month | What was added | Cost of undoing this item | Cost of undoing them all |
|---|---|---|---|
| 1 | sales report reads the table | 4 days | 4 days |
| 2 | stockroom spreadsheet reads the table | 4 days | 8 days |
| 3 | board dashboard reads the table | 4 days | 12 days |
| 6 | three more readers | 4 days each | 24 days |

No row meets the yardstick. In the sixth month, the co-operative has a 24-day architecture decision that nobody took: "the internal orders table is a public interface".

The repair is to add up by **what the choices rest on**, and not choice by choice. The question that catches the case is: "is this the third time we have done this?". On the third, the choice in hand stops being "one more report" and becomes "do we want everyone to read this table?". It is cheap to ask, and it is the only column of the yardstick that looks backwards.

# linhas
## The days in the first column are the sum of four accounts
"60 days to turn back" looks like a single number. Whoever estimates it in one go tends to think of the first part and forget the others.

| Part | Question that reveals it | In the co-operative's database |
|---|---|---|
| redoing the work | what has to be written again? | queries, configuration, backup routine |
| carrying what has built up | what already exists in the old format? | every order stored until today |
| living together | how long do both exist side by side? | weeks of writing to both and checking |
| what has left the house | what has been handed over and will not come back? | invoices issued, copies in other people's spreadsheets |

The first is almost constant. The second and the third **grow with use**. No amount of work pays for the fourth: an invoice printed with the old number will go on existing.

This separates two choices that have the same number today. Changing a screen library may take 12 days now and 12 next year. A stored data format takes 4 now, and each month of use adds more. The first can wait. The second is getting more expensive while the team talks.

::: exemplo When a detail becomes a decision
Suppose undoing takes $a$ days today and each month of use adds $b$. The cost in month $u$ is $R(u) = a + bu$. The choice crosses the limit $L^*$ at
$$ u^* = \frac{L^* - a}{b}. $$
With $a = 4$, $b = 3$ and $L^* = 10$, that is 2 months. Today it is a detail. Whoever asks in the third month will already find a decision.
:::

```svg alt="Two lines for the cost of turning back in days: the stored format starts at 4 and climbs to 22 in six months, crossing the limit of 10 in month 2; the screen library stays at 12 throughout" legenda="Go up from a month and read both costs. The yellow dot is when the format stops being a detail although nobody decided anything."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M56 34V200H384" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M56 134H380" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M56 174L368 55" stroke="#fb8b8b" stroke-width="4"/><path d="M56 121H368" stroke="#34d399" stroke-width="4"/><circle cx="160" cy="134" r="7" fill="#facc15"/><path d="M160 142V200" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><g font-size="15" fill="#e6edf3" text-anchor="end"><text x="48" y="179">4</text><text x="48" y="144">10</text><text x="48" y="120">12</text><text x="48" y="60">22</text></g><g font-size="15" text-anchor="middle" fill="#e6edf3"><text x="56" y="219">0</text><text x="160" y="219">2</text><text x="264" y="219">4</text><text x="368" y="219">6</text></g><text x="230" y="59" font-size="15" text-anchor="middle" fill="#fb8b8b">stored format</text><text x="62" y="112" font-size="15" fill="#34d399">screen library</text><text x="372" y="153" font-size="15" text-anchor="end" fill="#facc15">limit: 10 days</text><text x="216" y="245" font-size="15" text-anchor="middle" fill="#94a3b8">months of use</text></svg>
```

The practical consequence is to write a third value next to the two: **does the cost grow with use, yes or no?** A "yes" on a 4-day choice deserves more attention than a "no" on a 12-day one.

## What research says, and does not say, about "changing late costs more"
The idea that everything gets more expensive with time is repeated as a law. It is worth knowing what ground you are standing on. Tim Menzies and colleagues examined 171 projects carried out between 2006 and 2014 and looked for the effect: would the same kind of issue take more effort to resolve if it stayed longer in the system? They found no evidence that the effort in later phases was consistently or substantially greater [@menzies2016, p. 1].

Does that bring down the first column of the yardstick? No, and understanding why is good reading practice. Three differences separate the study from our case.

**The object.** They measured recorded defects and the time to fix them, in minutes. In one example from the paper itself, an issue introduced while programming and found in system testing took 13 minutes at the median [@menzies2016, p. 20]. Changing the identifier that four areas use does not appear in those records.

**The context.** All the projects followed the same development process, created and promoted by the institution of two of the authors, who state this clearly [@menzies2016, p. 3].

**The mechanism.** The cost that grows in our sums does not come from the calendar. It comes from data that has built up and people who rest on it. Without use, a five-year-old system can be as cheap to change as a five-day-old one.

The paper also recalls results that run against the legend: in a defence system of a million lines, design changes took about twice as much effort as implementation changes, and the cost of fixing rose slowly, which was attributed to having tackled architecture risk early [@menzies2016, p. 7]. The honest conclusion is this: **do not claim that a choice will become more expensive because time passes; show what is building up.** If nothing is building up, wait without guilt.

## The second column measures who has made assumptions about you
"How many teams change together" looks like a question about the organisation chart. It is a question about assumptions. A team has to change when its work depends on something you treated as internal.

David Parnas explained in 1972 how to prevent that. Instead of dividing the program by the steps of the processing, start from a list of the decisions that are difficult or likely to change, and design each module to **hide one of them** from the others [@parnas1972, p. 1058]. Read next to the yardstick, the sentence gains a second use. A well-hidden decision has a reach of 1: only one module knows. The same decision, exposed, has the reach of everyone who has read it.

Reach, then, is not a property of the choice. It is a property **of where the choice was put**. The date format has a reach of 3 because it travels inside the message. If each team received the date through a shared function, the format could change without a meeting. The architecture decision would become the function, and the format would go back to being a detail. This is what Fowler calls removing architecture, with the mechanism in plain sight. How to hide well is the subject of [aula:ocultar].

So, faced with a choice of high reach, there are always two questions, in this order: "can we lower the reach?" and, only then, "which option do we choose?". The first tends to be cheaper.

## Undoing a decision means undoing those that rest on it too
So far, each choice has stood alone on its row. They do not live like that. Choosing the database opens some reporting options and closes others. Changing it later reopens them all. The criticism by Langley and colleagues of decisions treated as isolated pieces applies here to the letter [@langley1995], and those who study decision records treat "depends on" as a first-class relationship: if B depends on A, B cannot be approved unless A is [@heesch2012, p. 20].

That gives a calculation. Link each decision to those that depend on it. If $c(v)$ is the cost of redoing decision $v$ alone, the cost of turning back on $v$ is
$$ R(v) = c(v) + \sum_{w \in D(v)} c(w), $$
where $D(v)$ gathers everything that depends on $v$, directly or indirectly. It is an upper bound: it supposes that everything resting on it has to be redone, and sometimes part of it can be kept.

| Decision | Depends on | Cost alone | Cost of return |
|---|---|---|---|
| order number | none | 10 | 10 + 25 + 6 + 8 = 49 |
| database | order number | 25 | 25 + 6 + 8 = 39 |
| backup routine | database | 6 | 6 |
| monthly report | database | 8 | 8 |

These are other invented numbers, for this calculation alone. Seen on its own, the order number costs less than half of the database. Seen with what it carries, it is the most expensive in the table. **That is why the order of deciding matters.** Whoever estimates each row in isolation errs on the low side, and errs most on the first decisions, the ones that will be the base for the others.

There are two consequences. The first is about the agenda: start with whatever has most resting on it, and not with whatever looks hardest. The second is about design: cutting one arrow in the table is worth as much as choosing well. If the report starts to read a copy with a format of its own, it leaves the database's set, and the cost of turning back on the database falls from 39 to 31 without anyone having chosen a better database. Mohamed Soliman notes that technology choices are among the most important because they implement several concepts at once, and that they are hard to change after implementation [@soliman2019, p. 146]. In the table above, that is a row with many arrows coming in.

## When everyone waits for someone else to start
The teams column hides yet another cost, and this one is not work. Suppose everybody agrees that the date format should change. Each team has a small effort to make, and the gain arrives only when all have made it. What happens?

::: teorema Two stable situations, and one of them is not changing
Consider $t \ge 2$ teams. Each chooses to change, paying $c > 0$, or to stay as it is. If all change, each gains $b > c$. If one is missing, nobody gains anything. Then "all change" and "nobody changes" are both equilibria: in neither situation can a team do better by changing its mind alone.
:::

::: demonstracao
If all change, each has $b - c > 0$. Whoever drops out alone makes the change fail and is left with 0, which is less. If nobody changes, each has 0. Whoever changes alone pays $c$ and gains nothing, because with $t \ge 2$ someone is missing: they are left with $-c < 0$. In both cases, deviating alone makes things worse.
:::

Nobody has to be lazy or opposed to the change for it not to happen. All may want it and wait, reasonably, for another to begin. Ole Hanseth, Eric Monteiro and Morten Hatling observed this in the communication networks of the 1990s. The difficulty of changing a standard does not come from the technology alone. It grows with the number of people, companies and institutions involved and with the relations between them, and there is a risk that everybody waits for the others [@hanseth1996, p. 419].

Their work comes from the sociology of technology and gives a useful name to what accumulates: the **installed base**. For Michel Callon, on whom they draw, the degree of irreversibility depends on two things: how hard it has become to go back to the point where this was one option among others, and how far it has come to shape the choices that followed [@hanseth1996, p. 418]. These are our two earlier sums, the one of days and the one of decisions resting on another, stated by people who never thought of a yardstick.

The model also points to the way out. You need something that changes the game, and not more arguments in favour of the change. Three things work: a **date** guaranteed by someone with authority; a **period in which both formats are valid**, so that starting alone is no longer a loss; and **paying part of the cost** of those who have to change because of a choice of yours. So, when recording a decision with a high reach, write down who has the power to set the date of a possible return. If nobody has it, treat the decision as one with no way back.

## Waiting has value only when turning back is costly
It remains to explain why the cost of return comes before everything else. The cleanest answer comes from environmental economics. If a choice cannot be undone and the future is uncertain, replacing the future with its average leads you to decide too early. Kenneth Arrow and Anthony Fisher, and in parallel Claude Henry, showed this in 1974, thinking of natural areas that do not come back once they are developed. Fisher himself retells the derivation and shows that it is formally equivalent to Dixit and Pindyck's theory of irreversible investment [@fisher1997, p. 1-3].

The heart of the argument fits on one line. Whoever waits can choose *after* knowing. Whoever commits now chooses by the average. And the expected value of the best case is never smaller than the best of the expected values:
$$ E\big[\max(X, Y)\big] \;\ge\; \max\big(E[X],\, E[Y]\big). $$

::: demonstracao
In any scenario, $\max(X,Y) \ge X$ and $\max(X,Y) \ge Y$. Taking the expectation of both sides, which preserves inequalities, $E[\max(X,Y)]$ is greater than or equal to $E[X]$ and to $E[Y]$; so it is greater than or equal to the larger of the two. The difference between the sides is the value of being able to wait for the information.
:::

Now put the return into the sums. The co-operative can adopt a new database straight away. There is a 60% chance that it will suit, with a gain of 100 days of work saved, and a 40% chance that it will not, with a loss of 80 if they stay with it. A two-week trial, costing 10, reveals the answer. The numbers are invented. If it goes wrong after adoption, the team takes the loss or pays to turn back, whichever is smaller.

Work out the first row by hand. If turning back costs 5 days, deciding now is worth $0.6 \times 100 - 0.4 \times 5 = 58$. Waiting is worth $0.6 \times 100 - 10 = 50$, whatever the cost of return. If turning back costs 200, the team prefers to take the loss of 80, and deciding now is worth $60 - 0.4 \times 80 = 28$.

| Cost of return | Decide now | Wait | Better |
|---|---|---|---|
| 5 days | 58 | 50 | now |
| 15 days | 54 | 50 | now |
| 25 days | 50 | 50 | no difference |
| 40 days | 44 | 50 | wait |
| 80 days | 28 | 50 | wait |
| 200 days | 28 | 50 | wait |

With a cheap return, deciding now wins: use is itself the test, and being wrong costs little. At 25 days, it makes no difference. Above that, the trial pays for itself. From 80 days on, the return stops being used, because living with the mistake is cheaper, and the value stops falling.

**The same database, with the same chances of success, calls for two different courses of action depending on the cost of return.** That is what the first column decides: not whether the choice is good, but whether it is worth finding out first. The model supposes that the trial is always right. A trial that does not reproduce the real load is worth less than it costs. How to stretch the deadline or make the return cheaper is in [aula:reversivel].

## When the yardstick is a legal rule
In some places, telling a decision from a detail is not up to the team. Two Brazilian rules show different ways of writing the same idea.

**The yardstick by relevance.** Resolution CMN 4,893, of 2021, issued by Brazil's National Monetary Council, deals with cyber security and with the contracting of cloud services by financial institutions. It does not require every service to be treated alike: it asks for governance practices **in proportion to the relevance** of the service and to the risks. And it says what to consider when assessing relevance: how critical the service is and how sensitive the data that the provider will process, store or manage (art. 12, item I and § 1). The assessment has to be documented (§ 2). The contracting of a relevant service is reported to the Central Bank within ten days after it is contracted (art. 15). We consulted the text on 26 December 2026, already with the changes made by Resolution CMN 5,274, of 2025 [@cmn4893].

Compare it with the lesson's yardstick. The columns are different because the question is different: the rule wants to know who gets hurt, and not what it costs to turn back. But the rule also cares about the way back. For services contracted abroad, it requires alternatives for continuity in case the contract ends (art. 16, item IV), and relevant contracts must oblige the provider to transfer the data on the way out (art. 17, item IV). An institution that chooses its internal yardstick without looking at this one classifies wrongly by definition.

**The yardstick by effect.** Law 9,784, of 1999, which governs federal administrative procedure in Brazil, says when an act needs explicit reasons, with facts and legal grounds. The cases include those that deny, limit or affect rights, those that disagree with official opinions and reports, and those that **annul, revoke or suspend** an earlier act (art. 50, items I, VII and VIII) [@lei9784].

The last item is an idea that almost no software team has in its yardstick. Undoing a recorded decision also needs a recorded reason. Without it, the original decision stays in the archive with its arguments intact, and newcomers find a text that says one thing and a system that does another.

This is an engineering reading, meant to show the shape of the yardstick. To know what applies to a contract or a public body, call the qualified person in legal or compliance.

# quebre
## Ariane 501: a decision taken, agreed and invisible
On 4 June 1996, the first flight of the Ariane 5 rocket was lost about forty seconds after the start. The report of the inquiry board is short, public and one of the best things there are to read about architecture decisions, although it never uses the expression.

The system that measures the rocket's position came from Ariane 4. During that project, an analysis found seven values whose conversion to a whole number could overflow. Protecting them all would use processor time, and there was a maximum workload target of 80%. Four were protected. Three were left unprotected, because the reasoning at the time indicated that they were physically limited or had a wide margin [@ariane1996, section 2.2].

Run the three through the yardstick. Cost of undoing: small, a few lines. Reach: high, since the report stresses that the choice was taken jointly by project partners at several contractual levels. It was an architecture decision, and it was treated seriously: there was analysis and there was agreement. What was missing came afterwards.

**The reason was not where someone would look for it.** The software held no reference to the justification. The board observes that, given the volume of documents in a programme of that kind, the assumption, although agreed, was in effect hidden from any external review, if not on purpose [@ariane1996, section 2.2].

**The assumption had a period of validity, and that validity was not written down.** The reasoning held for the trajectory of Ariane 4. That of Ariane 5 was different, and the report says it was jointly agreed not to include that trajectory's data in the system's requirements [@ariane1996, section 2.2].

**A second decision, alongside, made the first one fatal.** The specification ordered the processor to shut down on any exception. That made sense for a random equipment fault, where the backup takes over. The error was one of design, and the backup ran the same program.

**A third explains why that part was active at all.** The part that failed was useful only before lift-off, for a kind of countdown that Ariane 5 did not use. It was kept for reasons of commonality, according to the board, presumably on the view that it was unwise to touch what had worked well [@ariane1996, section 2.2].

```svg alt="Four boxes in sequence: three values left unprotected, the equipment reused on Ariane 5, a rule to shut down on any exception, and the active and backup units stopping, which leads to the loss of the reference" legenda="From top to bottom, in each box: the choice or the fact and, in colour, the assumption that came with it. Each one was defensible on its own."
<svg viewBox="0 0 400 334" font-family="system-ui"><rect width="400" height="334" fill="#0f1419"/><rect x="24" y="12" width="352" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="33" font-size="15" text-anchor="middle" fill="#e6edf3">three values left unprotected</text><text x="200" y="53" font-size="15" text-anchor="middle" fill="#6aaeff">held for Ariane 4</text><rect x="24" y="84" width="352" height="50" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="105" font-size="15" text-anchor="middle" fill="#e6edf3">same equipment on Ariane 5</text><text x="200" y="125" font-size="15" text-anchor="middle" fill="#facc15">the assumption came along, unseen</text><rect x="24" y="156" width="352" height="50" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="200" y="177" font-size="15" text-anchor="middle" fill="#e6edf3">any exception shuts it down</text><text x="200" y="197" font-size="15" text-anchor="middle" fill="#c084fc">meant for random hardware faults</text><rect x="24" y="228" width="352" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="249" font-size="15" text-anchor="middle" fill="#e6edf3">active and backup both stop</text><text x="200" y="269" font-size="15" text-anchor="middle" fill="#fb8b8b">both run the same program</text><path d="M200 63V76" stroke="#94a3b8" stroke-width="2.5"/><path d="M193 75L207 75L200 83z" fill="#94a3b8"/><path d="M200 135V148" stroke="#94a3b8" stroke-width="2.5"/><path d="M193 147L207 147L200 155z" fill="#94a3b8"/><path d="M200 207V220" stroke="#94a3b8" stroke-width="2.5"/><path d="M193 219L207 219L200 227z" fill="#94a3b8"/><path d="M200 279V292" stroke="#94a3b8" stroke-width="2.5"/><path d="M193 291L207 291L200 299z" fill="#94a3b8"/><text x="200" y="320" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">the rocket loses its reference</text></svg>
```

It is tempting to conclude "they should have recorded it better". The case teaches something more demanding. **Reusing a component means taking again all the decisions inside it**, and nobody called a meeting for that. The lesson's yardstick, applied to the choice "use the same system in the new rocket", would find a high cost of return and an enormous reach. Applied to the conversion of that value, years earlier, it would find a detail of code. Both classifications would be right, and the second went stale on the day the first was made.

Two brakes are needed on that reading. The board also attributes the failure to the lack of a test with the real trajectory and to limits in the reviews; there is no single cause. And we read it knowing the ending. Among hundreds of assumptions agreed in that programme, the one that failed seems to shout today. At the time, it was one line among thousands.

::: exemplo The line that would have changed the reading
"The conversion of the horizontal bias value is not protected. **Valid while** the trajectory is that of Ariane 4. **Review if** the equipment is used on another launcher." Those are three sentences, the second with a deadline that is not a date. The format of the review trigger is in [aula:adrvivo].
:::

## CNPJ: the identifier that became everybody's wall
The co-operative's order number has a famous cousin. The CNPJ is the number that identifies legal entities in Brazil, with 14 positions. Throughout the life of the register, they were digits. That was never announced to the country's programs as an eternal promise. Even so, an unknown number of systems came to rest on it: a numeric column, a screen that accepts only digits, a check that refuses letters.

The numbering began to run tight. Receita Federal, the federal tax authority, decided to keep the 14 positions and allow letters in the first 12, with the two check digits at the end. The stated reason is the growing demand for numbers and the need for more combinations [@receita2026, questions 2 and 3]. The first CNPJ with letters was generated on 31 July 2026, for a branch of a bank: 00.000.000/E08G-12 [@fazenda2026].

The cost of changing the register fell on the tax authority. The cost of changing the rest fell on the country: the guidance says that every public and private system has to accept both formats, and that companies bear the cost of adapting theirs [@receita2026, questions 11 and 16]. On the lesson's yardstick, it is the extreme case of the second column. **The number of teams that change together is unknown to those who decide.**

What makes the case a good lesson is not its size but its care over reach. Notice four choices.

1. **The size did not change.** There are still 14 positions. Whoever stores a text of 14 characters leaves the column alone.
2. **What exists does not change.** The old numbers remain valid, and the two formats live side by side [@receita2026, questions 6, 7 and 20].
3. **The meaning was taken out.** The letters are drawn at random, with no state or legal form embedded in them, and the suffix 0001 stops being a permanent sign of a head office [@receita2026, questions 18 and 25]. Less meaning inside the identifier is less to rest on.
4. **The check digit sum is the same.** Each character is worth its code in the ASCII table minus 48.

The fourth deserves to be worked out by hand. The digit zero has code 48, and one has 49. Once 48 is subtracted, the digits are worth themselves, and so the new rule gives, for the old numbers, exactly the same check digit as always.

Take the official example, `12ABC34501DE`, still without the two digits at the end. Each character becomes a value. Each value is multiplied by a weight, which goes from 2 to 9 from right to left and starts again.

| Character | Value | Weight | Product |
|---|---|---|---|
| 1 | 1 | 5 | 5 |
| 2 | 2 | 4 | 8 |
| A | 17 | 3 | 51 |
| B | 18 | 2 | 36 |
| C | 19 | 9 | 171 |
| 3 | 3 | 8 | 24 |
| 4 | 4 | 7 | 28 |
| 5 | 5 | 6 | 30 |
| 0 | 0 | 5 | 0 |
| 1 | 1 | 4 | 4 |
| D | 20 | 3 | 60 |
| E | 21 | 2 | 42 |

The products add up to 459. Divided by 11, that leaves a remainder of 8. The first check digit is $11 - 8 = 3$. (If the remainder were 0 or 1, the digit would be 0.) For the second, put the 3 at the end and repeat: the weights move along one place, the sum is 424, the remainder is 6, and the digit is $11 - 6 = 5$. Redo it in a spreadsheet if you like. Done for three numbers, the sum gives:

| Case | Full number | Digits only? |
|---|---|---|
| old number | 00000000000191 | yes |
| official example | 12ABC34501DE35 | no |
| first one issued | 00000000E08G12 | no |

The first line is a number in the old format. The second is the example in the tax authority's document, which ends in 35. The third is the first one issued, which ends in 12. The same sum gets all three right. The last column shows where the wall falls: a check that asks "is it digits only?", common in registration forms, refuses the last two.

The lesson goes back to the co-operative. When you choose an identifier, the important choice is not "number or letter". It is **what others will be able to assume about it**. The cheap way to take the wall away is to say so from day one, and to test it: "this is a text of up to 20 characters, with no meaning, and do not do sums with it".

## The internet address: when lowering the reach postpones the return
The CNPJ grew without changing size. There is a neighbouring case where that was not possible, and it shows the other side of the advice "lower the reach".

In 1981, the specification of the internet protocol fixed each machine's address at 32 bits [@rfc791, section 2.3]. That is a little over 4 billion combinations. The choice fitted on one line. In that year, little rested on it.

In the mid-1990s, with the network growing fast, the bill came in. An internal survey quoted by Hanseth and colleagues counted what would have to be revised to change the version of the protocol: at least 27 of the internet's 51 full standards, besides dozens of others in preparation [@hanseth1996, p. 419]. That is the second column of the yardstick measured in documents, and not in teams. **The reach of one line from 1981 was half of the building.**

Two answers appeared. The thorough one is a new version of the protocol, with 128-bit addresses [@rfc8200, section 1]. It does not talk directly to the old one, and the transition was designed so that machines speak both languages along the way; the document says that the key to success is compatibility with the installed base [@rfc4213, section 1]. The other answer was a shortcut. A box at the edge of the network translates addresses, and many machines share a single one. The text that proposed it, in 1994, highlights the advantage: it is installed without changing machines or routers. And it warns that it may be good in the short term, that it has characteristics that make it unsuitable as a long-term solution, and that it breaks some applications [@rfc1631, p. 1, 9].

The central stock of old addresses ran out on 3 February 2011 [@nro2011]. The two formats still live side by side, and the 1994 shortcut, meant for the short term, is still in use.

Compare it with the CNPJ.

| | CNPJ with letters | Internet address |
|---|---|---|
| what ran short | combinations | combinations |
| did the size change? | no | yes, from 32 to 128 bits |
| does the old one remain valid? | yes | yes, in parallel |
| does the new side understand the old one? | yes, with the same sum | only by speaking both languages |
| could someone set the date? | yes, one authority | nobody |

The last row weighs as much as the technical ones. A single authority was able to announce July 2026. The internet has nobody to do that, and the theorem in the part "Line by line" describes the result.

The shortcut leaves an uncomfortable lesson. Lowering the reach is almost always good advice, and that is what the translation box did: it freed each network from having to change now. **By making the present cheaper, it also took away the urgency of solving the problem.** That does not make it a mistake, since it allowed decades of growth. It makes it an architecture decision, taken by a great number of small installations, each below any yardstick. When a shortcut of yours works, record it as such, with the question: "what would have to happen for us to take this out?".

This reading has a limit. The change of addresses involves economics, security and interests that these documents do not tell, and putting the delay down to a single cause would repeat the mistake we pointed out in Ariane.

## What we do not know about the yardstick itself
A lesson that defends a yardstick should say what the proof is that it works. The answer is: little, and indirect.

The closest evidence comes from those who proposed the yardstick of money. Poort and van Vliet trained more than 150 people and asked them afterwards whether their work had improved. Of 159 invited, 32 replied, 20% [@poort2012, p. 23]. Most agreed that they had become more effective, and 40% were neutral or disagreed [@poort2012, p. 25]. The study measures opinion, it was carried out by those who created the method, and people who did not like it have less reason to reply. It is an honest beginning, and not a demonstration.

The review by Maryam Razavian, Barbara Paech and Antony Tang explains why something better is missing. It analysed empirical studies on architecture decisions and found that most look at the process, and few look at the **outcome** of the decisions or at the behaviour of those who decide. The findings on behaviour had not yet led to new practices that had been tested [@razavian2019, p. 4 of the manuscript].

In this search we did not find a study that compared teams with and without a significance criterion and measured rework. So these statements in the lesson are **argument**, and not results: that classifying first improves the agenda, that two columns are enough to begin with, that an agreed limit is better than none. They are arguments we think are good. If a study shows the opposite, change the lesson.

## When the yardstick becomes a weapon
Every yardstick hands out power, and it is worth looking at whom it favours.

**Whoever defines "significant" defines who enters the room.** If the definition is "what experienced people say matters", anyone not considered experienced has no way to point out a mistake in the list. Remember the 26% of people early in their careers who never take part [@borowa2026, p. 7]. Many of them are the ones who most read what others wrote and who trip first over what is wrong.

**Whoever pays for the mistake may not be among those who classify it.** Poort and van Vliet make a distinction worth copying: the person the concern comes from, the one who pays for the solution and the one who suffers if it goes wrong are separate roles, and can be three different people [@poort2012, p. 5]. Choosing a sign-up form that requires a mobile phone may take a day to undo, and reach a single team. Whoever has no mobile phone does not even appear on the yardstick. The question "who gets hurt?" has to be asked with the names of people from outside.

**"That is a detail" closes conversations.** Jenny Liang and colleagues used a questionnaire and interviews to study the choices people make while writing code, the ones the yardstick calls details. They found that these require constant attention to the higher-level choices and sometimes influence them in return [@liang2023, p. 1-2]. The detail is also the place where a bad decision shows up first. A healthy team treats "that is a detail" as "you sort it out, and tell me if it hurts".

**Almost anything can become a decision.** The opposite mistake costs as much. Each record nobody reads teaches people not to read the next one, and a heavy process pushes choices into informal conversation, where no yardstick reaches. Klara Borowa, Rodrigo Rebouças de Almeida and Marion Wiese, in an experiment with 16 students and 20 practitioners, also suggest a mental cost: in the only pair of practitioners where training against biases did not help, the trained person had discussed 19 decisions, against 9 for the other. It is a single case, and the authors present it as a suspicion: discussing many decisions quickly may make reasoning worse [@borowa2025, p. 8-9].

## "So it isn't mine any more"
There is a line in the yardstick that nobody reads aloud. When a choice moves up to "architecture decision", it **leaves somebody's hands**.

For four years, Valdir has decided every morning in what order the orders leave the co-operative's stockroom. The new app will show people when their box arrives, and for that it needs to know the order. Bento applies the yardstick: turning back costs 3 days, and three teams read the order, the stockroom, the screen and payment on delivery. It is a decision. He writes on the board: "dispatch order: settle on Thursday, with everyone".

Valdir reads the board on Wednesday. "Settle what? That's been settled since I started here."

"Nobody is saying you got it wrong", Bento replies. "But it affects more people now."

"I see. So it isn't mine any more."

### What each of them stands to lose
Bento has the yardstick on his side. If the order changes without warning, the screen promises the wrong time to hundreds of people, and he is the one who hears about it. Lúcia, from payments, needs to know which delivery comes first, because some customers can only receive theirs after 5 pm.

Valdir heard something else: that his work was too important to stay with him. He knows that the market street closes on Tuesdays and that the egg box doesn't go at the bottom. None of this is written down, and so Thursday's meeting had every chance of deciding without knowing.

The hasty reading is "he resists change". An experiment points to a more common explanation. Björn Bartling, Ernst Fehr and Holger Herz devised a way to measure how much **being able to decide** is worth, apart from what the decision yields. The large majority of people valued it beyond the gain [@bartling2014]. Almost ten years later, another team repeated the test with individuals and confirmed the result. In teams the average value was the same, and an exploratory analysis suggested that it is higher in teams with internal conflict [@buffat2023]. We read the abstracts. These are people in a laboratory, with small sums of money, and none of them had looked after a stockroom for four years. The measure says that Valdir's loss is real. It doesn't say that the order should stay with him.

### Three ways to spend Thursday
The first is to apply the yardstick as it stands: everyone decides the order, and Valdir has one vote in four. The second is to demote the choice to a detail, so as not to hurt him. The peace lasts until the first wrong screen.

Lúcia proposes the third. "What I need to know isn't the order. It's how late it can change." The sentence splits the choice in two:

| part | who reads it | who decides |
|---|---|---|
| what others may assume: the order closes at 8 am, and "after 5 pm" deliveries are respected | screen and payments | the three teams, on Thursday |
| the order, within those limits | only the stockroom | Valdir, every morning |

It is this lesson's recommendation, lower the reach before you choose, with an effect the sum didn't show: **what was hidden from the others also stayed with the person who knows**.

**What it cost.** Anyone who orders after 8 am no longer gets on that day's van. Valdir used to find a way. Bento gave up the program that would have worked out the route on its own, and that might have saved fuel. And Valdir now has a time by which the list must close, which he didn't have before. He accepted it, and he didn't like it.

::: exercicio The choice that changes hands
For two years Rosângela has chosen the names of the categories in a catalogue. By the yardstick, this has become a decision: four teams use the names. Write the message she receives **before** the meeting, in up to five sentences, and say which part of the choice can stay with her.
:::
::: solucao
One version: "Rosângela, the category names now appear in four systems, and a change without warning breaks two of them. So I'd like to agree with you, before taking it to the others, what has to stay fixed. I think it is the category code and the notice period. The name that people read would stay with you. What am I not seeing?"

**Marking, from 0 to 5.** States the fact that changed, without judging the earlier work (1). Arrives before the meeting, and not through a board on the wall (1). Separates what others assume from what only she needs to decide (2). Asks for what only she knows, in a way that could change the proposal (1). If nothing can stay with her, the message should say so. Promising a part that doesn't exist costs more than the bad news.
:::

**One step up.** A principal looks at the choices that the yardstick moved up this quarter and asks how many **moved down**. If none did, the yardstick only takes away. A director notices what she praised. At the co-operative, management celebrated in public "31 architecture decisions recorded". Nobody thought to ask whose they had been before.

## When not to use it
- **In an emergency.** With the service down, the criterion is to stop the harm. Note the choices and classify them afterwards.
- **In a prototype that really will be thrown away.** Everything is cheap to undo. The risk is that it is not thrown away; write down the date when it will be.
- **When the law has already classified.** Your yardstick does not downgrade what a legal rule calls relevant.
- **To assess people.** "How many decisions did you record?" produces records, and not better decisions.

# agora
## A sheet for the next meeting
This is the complete yardstick, with the questions the earlier parts added. It fits on one sheet and is filled in with the co-operative's case.

| Question | Why it is here | Date in the messages |
|---|---|---|
| What does it cost to undo today, in days? | commitment | 2 |
| Which teams change together? At what cost per team? | reach | stockroom and payments; 4 days each |
| Does the cost grow with use? | when to decide | yes: there are stored messages |
| While it is wrong, who gets hurt? | harm that does not come back | delivery on the wrong day |
| Is this the third time we have done this? | decisions by accumulation | no |
| Can we lower the reach before choosing? | taking the wall away | yes: a shared date function |
| Valid while what is true? | assumption | all depots in the same time zone |

Use the first two on every choice someone brings. Use the other five only on those that come close to the limit or touch data, money, access or identifiers. The whole sheet for everything is the heavy process that the previous part criticised.

### From the yardstick to the level: who decides each one
The yardstick says what to record. It remains to say **who decides**. For that the course uses the author's five-level model, presented in full in [aula:adr]: 1 operational, 2 component, 3 platform, 4 strategic, 5 principle. The two numbers the team already has are enough for a first guess. The teams that change together give the step. The days to go back, when they pass the agreed limit, move it up one.

| choice | by reach | by the way back | level | who decides |
|---|---|---|---|---|
| button colour | one team: 1 | 1 day: stays | 1 | Tainá, today |
| database | one team: 1 | 60 days: up | 2 | the technical lead of the orders system, with Bento |
| date format | three teams: 3 | 2 days: stays | 3 | whoever looks after architecture, after hearing the stockroom and payments |
| order number | four teams: 3 | 40 days: up | 4 | architecture and the co-operative's management |

At the meeting, Bento found the last row odd. "Management, to choose a number?" Lúcia, from payments, replied: "it's printed on the invoice. If it changes in December, you're not the one explaining it to customers". Management does not choose the format. It accepts the cost of living with it.

The date shows something else. The sheet asks whether the reach can be lowered before choosing. With a shared function that hides the format, only one team changes when the format does. The decision comes down from level 3 to 1 or 2, and the next change needs no meeting. **Better design is also a way of needing fewer signatures.**

Does this happen in practice? In a company studied by Sandun Dasanayake and colleagues, through fifteen interviews, the teams decided about their own components, and whatever had an effect outside the team moved up to architecture groups or a technical committee [@dasanayake2017, p. 5]. It is the same idea with two steps, in a single case.

Three cautions. The level does not measure importance or anybody's rank: Tainá decides the colour because it stops at Tainá's screen. In a small team one person may hold two roles, and even so whoever proposes asks someone else to approve. And the two numbers do not see who gets hurt. If the choice exposes someone's data, move it up, even if it fits into one team and one day.

## Exercises
::: exercicio 1. Four yardsticks, one choice
Sunflower Library, fictional, has to decide whether to store the full name or only the initials of people who borrow books. Changing later takes 3 days and involves one team. Classify it by the lesson's yardstick, by the one of subject, by the one of change and by the one of money. Which gets it right, and why?
:::

::: solucao
By the lesson's yardstick, it is a detail: 3 days, one team. By the one of change, the same. By the one of subject, it depends on someone treating privacy as a non-functional characteristic, which is reasonable. The one of money gets it right, if whoever does the sums includes the risk: the probability of a leak times the harm to people, who would learn that others know what they read.

The lesson's yardstick fails because it asks what it costs to undo **the choice**, and here what cannot be undone is **the consequence**. A leaked reading history does not come back. Cases like this are why the question "who gets hurt while it is wrong?" exists. Besides, undoing in the other direction is impossible: whoever stored only the initials cannot recover the names, and whoever stored the names can reduce them to initials in 3 days. When the way back exists in one direction only, start from the side that can turn back, unless the harm sits precisely there, as it does here. The two criteria conflict, and the one about harm wins.
:::

::: exercicio 2. The price of a neighbouring team
A team uses a limit of 8 days and says that agreeing with each neighbouring team takes 3 days. The smallest cost of return it can see is 1 day. (a) Does the rule "8 days or more, or more than one team" agree with the sum $d + 3(t-1)$? (b) If not, give a case where they disagree. (c) Which rule of thumb, with "or", would agree?
:::

::: solucao
(a) By the theorem in the part "Watch it unfold", they agree if, and only if, $k \ge L^* - m$, that is, $3 \ge 8 - 1 = 7$. That is false, so they disagree.

(b) $d = 1$ and $t = 2$. The "or" records. The sum gives $1 + 3 = 4 < 8$ and does not record.

(c) Look for the smallest $t$ at which any $d \ge 1$ passes: $1 + 3(t-1) \ge 8$ gives $t - 1 \ge 7/3$, so $t \ge 4$. The rule "8 days or more, or four teams or more" never records something the sum refuses. It still errs the other way: $d = 6$, $t = 2$ gives 9 in the sum and does not meet the rule. No "or" of two limits reproduces a sloping line; what you choose is which of the mistakes stays.
:::

::: exercicio 3. The copied rule
In a system, each new screen copies the discount rule instead of calling it. Undoing one copy takes 2 days. The limit is 10. Show at which copy the accumulated decision crosses the limit, write in one sentence the decision nobody took, and say when you would have asked the question.
:::

::: solucao
With $n$ copies, undoing them all takes $2n$ days. It reaches 10 at the fifth. The decision not taken: "the discount rule has no owner; each screen decides its own".

The question would fit at the third copy, at 6 days, before the limit. Waiting for the fifth would be using the yardstick correctly and late. There is a better argument than the one about days: from the second copy on, two screens may show different discounts to the same person. The harm arrives before the cost.
:::

::: exercicio 4. Who starts?
Six teams want to change an internal code. Changing takes 5 days for each; once all have changed, each saves 12 days a year. For a year, everyone has said they agree, and nothing has happened. (a) Explain why this does not prove a lack of will. (b) The team that looks after the platform can accept both codes at the same time, for 8 days of work, so that whoever changes saves 6 days a year straight away, even alone. What changes in the game? (c) Is it worth it for the whole?
:::

::: solucao
(a) Changing alone costs 5 and yields nothing. Standing still is each team's best answer while the others stand still. It is the second equilibrium of the theorem.

(b) Whoever changes alone now has $6 - 5 = 1$ day to the good in the first year. Standing still is no longer the best answer. "Nobody changes" is no longer stable, and one team changing already draws the others along.

(c) In the first year, if all change, the gain is $6 \times 12 = 72$ days. The cost is $6 \times 5 + 8 = 38$. That leaves 34. But the 8 days fall on a single team, which gains $12 - 5 - 8 = -1$ in the first year. Without an agreement, it has a reason not to offer the way out. The hard part of the decision is not technical: it is agreeing who pays for the two codes to live side by side and on what date the old one stops being valid.
:::

::: exercicio 5. Qualifying exam: the card for five cities
Five cities, fictional, form a consortium for a single bus card. You have two weeks to tell the board what has to be decided now. The data that arrived:

- **Card identifier.** Company A estimates 6 days to change it later. Company B, 90. Both are competent. A estimated the change before the launch; B, with 200,000 cards in use.
- **Trip times.** Four cities use Brasília time and one is an hour behind. That city's team did not come to the meeting. The minutes say "time zone: settled, everyone agreed".
- **Message queue.** Changing the product takes 25 days, according to three people who worked together on the same project. A fourth person, who came from another company, says 8.
- **Card colour.** It has already taken half of the last meeting. One mayor wants the party's colour.
- **Trip history.** Storing it per person makes it possible to calculate connecting fares and also shows where each person has been. Changing takes 4 days and one team.

Classify the five choices, say what still has to be found out and write the recommendation to the board in up to 200 words. There is more than one defensible answer.
:::

::: solucao
**Identifier.** Both estimates are right, at different moments. The fact that matters is the distance between them: the cost grows with the cards issued. It is a decision, and it has a deadline: before the first card. What is worth discussing is what others will be able to assume about it, and not what it looks like.

**Times.** Days of return unknown, reach of five. The problem is the minutes: "everyone agreed" was written without the only team that could disagree. This is the information only one person had. A decision, with one item pending: hear the absent city. Storing times with their zone is cheap now; two answers are defensible on how to display them.

**Queue.** Three equal estimates from people who learnt together are not three estimates. The real range is 8 to 25 days, with the limit inside it or nearby. One answer: treat it as a decision, because the doubt crosses the limit. Another, equally good: lower the reach, with a layer that hides the product, and leave the choice to those who build it. A weak answer: take the average and carry on.

**Colour.** A detail of architecture and a political decision. Both are true. Recommend that the board deal with it in another meeting, with another audience. Calling it silly loses the room; discussing a party colour on a public good may have a legal limit, and it is right to ask the lawyers.

**History.** By the yardstick, 4 days and one team: a detail. That is the trap. The harm is large and does not come back. A decision, with whoever is responsible for personal data taking part, and with the question of how much history the connecting fare really needs. A few hours may be enough.

**An example of a recommendation.** "Decide before the first card: the identifier, because changing it later goes from 6 to about 90 days; and what we store about each person's journeys, because what leaks does not come back. Decide within two weeks, after hearing the city in a different time zone: how we record times. Delegate to the technical team, on condition that it can be changed without affecting the cities: the message queue. Deal with separately, with the communications team: the colour. Review this list when the sixth city joins."

**Marking criteria (10 points).** Explains why A and B diverge without picking a side (2). Notices the absence in the minutes (2). Treats the three estimates as dependent (1). Takes the history out of the "detail" category with an argument about harm, and not about cost (2). Separates a political decision from architecture without contempt (1). The recommendation has order, deadline and a condition for review (2). Whoever classifies everything correctly and does not say what still has to be found out passes by a narrow margin.
:::

## A research project that fits into six months
**Question.** Does a two-column yardstick, filled in beforehand, predict which choices will cause work later?

**Method.** In three to five teams, for a month, each choice brought to the weekly meeting receives the two numbers from two people, separately, and a class. The classification is kept and not shown to those who work on the tasks. Six months later, another person, without knowing the classes, looks in the history for each choice that was reversed or altered and adds up the effort recorded.

**Measures.** Agreement between the two people in each column. The proportion of decisions and of details that were touched. The effort in each group. And, most interesting of all, how many problems came from choices that **nobody brought** to the meeting.

**Threats.** Choices marked as decisions receive more care and so cause less work: the yardstick would look wrong because it had worked. Hiding the class reduces this and does not remove it. Six months is short for costs that grow with use. Five teams represent nobody beyond themselves. Write the hypotheses before looking at the data, and publish even if nothing comes of it.

**What would change practice.** If agreement on the "teams" column is high and on the "days" column is low, the yardstick should start with the teams.

# lembrar
## Decisions or understanding: the debate that goes on
Two answers compete for "what is the architecture of a system", and the lesson has walked through both.

For the line of Jansen and Bosch, it is the **decisions**. If so, record them, link them to each other, and the knowledge stops evaporating [@jansen2005]. For the line of Johnson and Fowler, it is the **shared understanding** of those who work on the system [@fowler2003]. If so, a perfect file that nobody has read is no architecture at all, and a team that talks well can have a solid architecture with three sheets of paper.

The disagreement has consequences. The first position invests in tools and record templates. The second, in people working together and staying on the project. Each is right under one condition. Where the team is stable, small and close, understanding does almost all the work. Where there is turnover, outsourcing, auditing or reuse in another product, it does not reach those who need it. Ariane 501 had the understanding, on Ariane 4. What was missing was the record at the moment the equipment moved house.

Waterman's definition, with its social part and its cost part, is the most balanced attempt we found to keep both [@waterman2014, p. 32]. The price is a yardstick that nobody can apply alone.

## What is still open
::: aberto Can we find the decisions nobody noticed?
Arman Shahbazian and colleagues turned the problem round: instead of asking for records, they reconstructed decisions from the history of code and tasks of two open systems. On average, 76% of the decisions recovered in one and 78% in the other were considered acceptable by two assessors [@shahbazian2017, p. 8]. The method starts from the changes that happened. A decision by accumulation, or one not to do something, still escapes. **How to investigate:** apply the method and, in parallel, interview those who were there; measure what only one of the sides found. **Threat:** the memory of the person interviewed adjusts to what was found.
:::

::: aberto What makes someone consider a choice important?
Borowa and colleagues asked 63 practitioners why they chose what they chose, and the reason most often given was ease of development; familiarity with the solution also weighed [@borowa2023, p. 1, 8]. If convenience guides the choice, it probably guides the classification too: what is familiar looks cheap to undo. Nobody has shown this yet, as far as we could find. **How to investigate:** ask groups with and without experience of a technology to estimate the cost of abandoning it, and compare with real cases of abandonment. **Threat:** those with experience may be right.
:::

::: aberto Does classifying improve any outcome?
The review by Razavian and colleagues points to the lack of studies on the outcome of decisions [@razavian2019, p. 4 of the manuscript]. The project in the part "Your turn" is a small step in that direction. **What would change this lesson's conclusion:** a study in which teams with a yardstick and without one had the same rework. In that case, the conversation around the yardstick might still be worth having, and the yardstick would not.
:::

A last caution, about another technology. Programs that write code make many choices per minute, and each one arrives finished, looking like a detail. The yardstick does not change because of that. What changes is how often you need to ask "is this the third time we have done this?". That sentence is an inference of the lesson, and not the result of a study.

## What to take from this lesson
**Commitment is what gives a choice its weight**, and it can be born without anyone deciding.

**The yardstick measures days and people. Ask also who gets hurt and what is building up.** Those are its blind spots.

**The limit is not arbitrary.** It is the cost of recording divided by the chance that the record will be useful. Make the record cheaper and the limit comes down.

**Do not spend a meeting on the second decimal place of the estimate.** Far from the limit, the class does not change. Near it, a mistake costs little.

**Before choosing the option, try to lower the reach.** A well-hidden decision goes back to being a detail.

**Write "valid while".** Every decision carries an assumption, and the assumption expires before the decision does.
