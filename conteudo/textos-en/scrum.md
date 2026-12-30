# ideia
## An event is a pair: what is examined and what can change
The Scrum Guide organises everything around three pillars: transparency, inspection and adaptation. They form a chain. Examining without a clear view misleads. Examining without being able to change anything, says the guide, is pointless [@guia2020]. From there, an event can be defined more strictly than as "a meeting with a name".

::: definicao Event with a purpose
An event is a quadruple: **what is examined**, **who examines it**, **how long it may take at most** and **the set of things that can change** by the end of it. If that set is empty, what is left is a ceremony: people gather, and the world stays the same.
:::

The definition is the lesson's, assembled from the guide's text. It turns the question "do we hold the review?" into another, which admits an uncomfortable answer: "what could have changed at the last review?". If nobody can say, the set was empty, however full the room was.

| Event | What is examined | What can change | Ceiling for a month |
|---|---|---|---|
| Planning | Product backlog, capacity, definition of done | Sprint goal, items chosen, plan | 8 hours |
| Daily meeting | Progress towards the goal | Plan for the next days of work | 15 minutes a day |
| Review | Result and what changed around it | Product backlog and next steps | 4 hours |
| Retrospective | How the sprint went | Way of working, definition of done | 3 hours |

The sprint is the fifth event and contains the others. It too has things that can change, with a limit: during the sprint no change is made that would endanger the goal, quality does not drop, and the **scope can be renegotiated** as people learn [@guia2020]. That third point is the most neglected. What stays firm is the goal. The list of items is the best bet on planning day.

## The theory came from industrial process control, and the transfer is partial
In 1995 Ken Schwaber presented Scrum at a programming conference. The article opens with a thesis: treating systems development as a well-understood process, one that can be planned and completed successfully, had proved incorrect in practice. The way out came from industrial process control, which distinguishes two types [@schwaber1995, p. 1]:

- **defined process** (the article says "theoretical"): we know what goes in, what happens inside and what comes out; repeat the steps and you repeat the result;
- **empirical process**: the middle is a black box; you control it by measuring what comes out and adjusting.

For Schwaber, the fault of earlier methods was to treat the second type as if it were the first. The outcome was unpredictability without control [@schwaber1995, p. 2]. Scrum accepts the black box and tightens the controls around it: short cycles, review of what came out, adjustment.

The idea is good, and the analogy has limits the article does not discuss. In a factory, the black box produces **the same thing** many times, there is a target value for comparison, and the sensor measures with a known error. A team produces something new in every sprint, the target value is itself in dispute, and the "sensor" is a conversation with people who would like to please. In the lesson's reading, Scrum borrows the **form** of empirical control (measure and adjust at short intervals), not its guarantee. Those who promise industrial predictability in the name of empiricism ask more of the word than it gives.

The same article cites Takeuchi and Nonaka, who in 1986 described product teams in companies such as Fuji-Xerox, Canon and Honda, and it is from them that the rugby image comes [@schwaber1995, p. 2].

## The Scrum of 1995 is not that of 2020
Much discussion of "real Scrum" overlooks how far the text has changed.

| Theme | 1995 article | 2020 guide |
|---|---|---|
| Phases | Before the game (planning and architecture), game (sprints), after the game (closure) | Only sprints, one after another |
| Sprint length | Usually 1 to 4 weeks | One month or less |
| When to release | Management calls the end and opens the closure phase | The increment can go out at any moment |
| Team | One or more teams per sprint | One team, with three accountabilities |
| Daily meeting | Does not appear in the text | One of the five events |

The 1995 column comes from the article [@schwaber1995, p. 10-15], and the 2020 one from the guide [@guia2020]. Between one end and the other there were several editions. The changes from 2017 to 2020 are in the official history: less prescription, the end of the daily meeting's three questions, the end of the "team within the team", the arrival of the product goal and the switch from "self-organising" to "self-managing", which includes deciding what to work on [@revisoes].

```svg alt="Three versions of Scrum. In 1995, three phases: architecture, sprints and closure. In 2017, a team within the team and three questions. In 2020, one team with three accountabilities and the product goal" legenda="Read from top to bottom. The name stays and the content changes: the architecture and closure phases disappeared, and so did the three questions of the daily meeting. Sources: the 1995 article, the 2020 guide and the official revision history."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="14" y="48" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">1995</text><rect x="64" y="20" width="100" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="114.0" y="48" font-size="15" fill="#e6edf3" text-anchor="middle">architecture</text><rect x="172" y="20" width="90" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="217.0" y="48" font-size="15" fill="#e6edf3" text-anchor="middle">sprints</text><rect x="270" y="20" width="118" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="329.0" y="48" font-size="15" fill="#e6edf3" text-anchor="middle">closure</text><text x="64" y="90" font-size="15" fill="#a9b7c6" text-anchor="start">three phases; management calls the end</text><text x="14" y="148" font-size="17" fill="#c084fc" text-anchor="start" font-weight="700">2017</text><rect x="64" y="120" width="324" height="46" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="226.0" y="148" font-size="15" fill="#e6edf3" text-anchor="middle">Scrum team with a team inside</text><text x="64" y="190" font-size="15" fill="#a9b7c6" text-anchor="start">three questions in the daily meeting</text><text x="14" y="248" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">2020</text><rect x="64" y="220" width="324" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="226.0" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">one team, three accountabilities</text><text x="64" y="290" font-size="15" fill="#a9b7c6" text-anchor="start">the product goal arrives</text><text x="64" y="314" font-size="15" fill="#facc15" text-anchor="start">the three questions leave</text></svg>
```

Two conclusions. First: the initial architecture phase existed in the founding article and later vanished. The question of when to decide the structure is still alive, but outside the guide, in [aula:arqagil]. Second: those who defend the three questions of the daily meeting as law are quoting a version its own authors have abandoned.

## Three accountabilities separate three powers
The guide speaks of *accountabilities*, not of job titles. A person can hold any title and take on one of them. The detail of who decides what belongs to [aula:papeis]; what matters here is why there are three.

- The **Product Owner** answers for value: decides the order of the backlog. It is one person, not a committee.
- The **Developers** answer for the sprint plan and for quality: they decide how much fits and how to do it.
- The **Scrum Master** answers for the team's effectiveness and for Scrum working as described [@guia2020].

Read it as an arrangement of checks. Those who want more do not decide how much fits. Those who do the work do not decide what is worth most. And someone with no direct interest in either answer makes sure the conversation happens. Noll and colleagues describe this balance between the business side and the technical side as a condition for realistic goals [@noll2017, p. 11]. The part on failures shows what happens when two of these powers fall into the same hands.

## The Scrum Master role shrinks when it works
The guide describes the accountability as if it were the same in the first month and in the third year. Spiegler, Heinecke and Wagner interviewed 53 people from 29 teams at Bosch, half of them outside software, and saw something else. At the start, the person who takes the role holds nine leadership functions: teaching the method, keeping discipline, coaching, persuading, seeing the whole, moderating, networking, bringing in knowledge and protecting the team. Over time, that person passes most of them on [@spiegler2018, p. 1; @spiegler2018, p. 5-9].

What is interesting is **how** the handover happens. First the person shows how it is done. Then they stop doing it, on purpose, and prevent management or the Product Owner from filling the gap. Finally someone in the team takes it on, and colleagues accept it. The authors call that empty space a **leadership gap** [@spiegler2018, p. 10-11]. One of the interviewees says the hardest part is bearing the silence until somebody speaks.

Two functions resist the transfer: moderating and protecting. People who take part in the discussion find it hard to stay neutral. And the team, alone, cannot say no to management: two teams reported that, without a Scrum Master nearby, they were exposed to outside requests [@spiegler2018, p. 7; @spiegler2018, p. 9].

The research took place in one company, with participants found through the network of the authors, two of whom worked there. Even so, it offers a criterion the guide does not. Ask an experienced Scrum Master: **what did you do six months ago that you have stopped doing?** If the list is empty, either the team has not matured or someone did not want to let go.

## The guide is incomplete on purpose and calls itself immutable
Two sentences in the guide live together uncomfortably. One says the framework is **purposefully incomplete** and defines only the parts the theory needs. The other says it is **immutable**: using only pieces is possible, but the result is not Scrum [@guia2020].

There is no logical contradiction. There is a fixed core and a free surrounding. The problem shows up in practice, because the text does not say clearly where one ends and the other begins. Masood, Hoda and Blincoe compared Scrum "by the book" with that of 45 professionals from 30 companies and five observed teams. They propose four types of variation [@masood2020, p. 10-11]:

1. **standard**: the book already allows it (estimating in hours, points or sizes);
2. **necessary**: created because the book is vague (in what order to break down, estimate and assign work);
3. **contextual**: goes against the book, for a stated reason and for a short time (the lead assigns tasks to someone who has recently joined);
4. **clear deviation**: goes against the book, without a reason and without an end date (the lead always assigns, to everyone).

The classification takes the conversation out of all or nothing. Instead of "that is not Scrum", ask: does the book allow it? Is it vague? Do we have a reason and a date to go back? Only the fourth answer calls for correction.

# imagine
## The climb gets the questions right and hides who holds the map
The analogy shows that different stops answer different questions, and that stopping without correcting course only spends time. It is worth seeing where it misleads.

**The hills do not change while you climb.** The map may be wrong, but the summit stays put. In a product, the destination moves too: the law changes, another team launches something similar, users find out they needed something else. That is why the review asks what changed around the work, besides what got finished.

**In a group of friends, everyone sees the same map.** In an organisation, management may know that the money runs out in March and not say so. If those who decide the destination hold back information, the stop to look at the map becomes a performance, and the group only finds out at the end.

**Tiredness shows in the body; at work, it hides.** At night, in the tent, the overweight rucksack brings itself up. In the retrospective, saying "I cannot keep up this pace" carries a risk. The conversation about the rucksack depends on trust, the theme of [aula:segpsico].

And there is a merit the analogy does not announce: the stops are **agreed before setting out**. Nobody needs permission to say the group is lost. A meeting with a set time spares the newest person from having to call one.

# preveja
## "Too many meetings" is right about the discomfort and wrong about the cause
The 12.5% figure usually surprises people by being low. The guide's ceiling leaves seven eighths of the time free. So why is the complaint so common? Three measurements help.

**The length often passes what was agreed.** In a 2022 survey of 42 people who work with software in Poland, 23 said the daily meeting passes 15 minutes often or always [@wrobel2023, p. 817]. The sample is small and came from social media. But direct observation points to something milder: in 102 meetings followed by Stray, Moe and Sjøberg, in four companies, the average was 11.7 minutes, with cases from 4 to 24 [@stray2018, p. 2]. People who remember meetings tend to remember the long ones.

**The cost lies in the interruption.** In the same study, participants said they avoided starting something difficult before the meeting and took time to pick up again afterwards [@stray2018, p. 6-7]. Fifteen minutes in the middle of the morning can cost an hour of concentration. Counting hours in the room does not see that.

**The value is uneven.** People early in their careers rated the meeting better than the more experienced, who already knew what was going on and had problems too large to solve there [@stray2018, p. 7]. The same meeting can be useful to Rute and a waste of time to Davi.

A better prediction, then, separates three questions: how long it takes, what it interrupts and whom it serves.

## Almost everyone is wrong when predicting that the sprint will end empty
Ask a new team how many sprints will end with everything finished. The answer is usually optimistic. In the Polish survey, none of the 42 people said that always happens, and 28 said tasks are left over often or in every sprint [@wrobel2023, p. 816].

The authors read the result as a planning failure. There is another reading, supported by the guide: the commitment is to the **goal**, and the list is a forecast that can be renegotiated. If the goal was reached and one item was left, the sprint did its job. If items were left and nobody can say what the goal was, there is a problem, and it began at planning. The same survey gives a clue as to which case prevails: 20 of the 42 people said that, often or always, the goal is set only at the end of the meeting or is not set at all [@wrobel2023, p. 818].

A master's dissertation at Chalmers, in Sweden, came close to this with another method. Mohamad Mortada observed two teams, interviewed people and asked 34 developers about deviations. Goal set at the end: 44%. Sprint without a demonstration: 44%. No retrospective: 35% [@mortada2019, p. 69]. These are convenience samples, and the percentages do not hold for the world. The order of magnitude agrees.

## Predicting that two weeks is the right size also fails
"Two weeks" became the default without anyone having shown that it is best. A Brazilian study, by Nascimento, Santos, Sales and Chanin at PUCRS, tested sprints of one, two and three weeks with 50 students in 30 projects. The average project score came to 4.5, 4.7 and 4.6, out of 5. The tests found no significant difference between the lengths, neither in the score nor in weekly impediments [@nascimento2022, p. 102-103].

Before concluding that it makes no difference, look at the design. The three lengths came in order, so those who reached the three-week sprints already had months of practice. The scores were nearly all close to the maximum, which leaves little room for a difference to appear. And these were students, on a course. The study does not show that size is irrelevant. It shows that the effect, if it exists, is not large enough to leap out.

The next part explains why that makes sense: near the best point, the curve is flat.

## Team size changes the meeting before it changes the work
The 1995 article spoke of teams of three to six people [@schwaber1995, p. 16]. The current guide speaks of ten or fewer, and states, from the authors' experience, that smaller teams communicate better and are more productive [@guia2020]. That is informed opinion, not measurement. Even so, the effect on the events can be predicted.

With $n$ people there are $n(n-1)/2$ pairs who may need to understand each other: 10 pairs with five people, 45 with ten, 105 with fifteen. And speaking time in the daily meeting falls to $15/n$ minutes: three minutes with five people, a minute and a half with ten, one minute with fifteen.

One minute is enough to inform, not to solve. The prediction, then, is that large teams will have more reporting and less conversation. That is what Stray and colleagues observed. Their explanation adds something to the sum: in large teams, one person's work rarely depends on everyone else's, so other people's words matter less [@stray2018, p. 7].

That changes the remedy. Before training people to say less, ask whether they need to be in the same meeting. Two gatherings of six people, with one person attending both, have 15 pairs each and twice the time per voice.

# rodar
## The wait depends on sprint length and, even more, on someone noticing
The short part worked out how long a wrong assumption waits for the review, supposing that the review always finds it. Remove that supposition. Call $q$ the chance that a review **notices the error and brings about a change**. If it does not, the error moves on to the next one.

::: teorema Wait until correction
If an error appears at some moment of an $n$-day sprint, equally likely throughout it, and each review corrects it with probability $q > 0$, independently of the others, the average wait is

$$ E[T] = n\left(\frac{1}{q} - \frac{1}{2}\right) $$

If $q = 0$, the wait never ends, whatever $n$ is.
:::

::: demonstracao
Until the first review, $n/2$ days pass on average, because the moment of the error is uniform on $[0, n]$. Let $G$ be the number of reviews until correction. As each one succeeds with chance $q$, $G$ is geometric and $E[G] = 1/q$. After the first, each further review adds $n$ days: there are $G - 1$ of them. So $E[T] = n/2 + n(1/q - 1) = n(1/q - 1/2)$. If $q = 0$, no review corrects, and $T$ is infinite.
:::

The model treats time as continuous; that is why, with $q = 1$, it gives 5 days for the 10-day sprint, not the 4.5 of the short part, which counted whole days. The table compares the formula with the average of 40,000 errors drawn at random in each case.

| Sprint | Chance that the review corrects | By the formula | Average of the draws |
|---|---|---|---|
| 10 days | 100% | 5.0 days | 5.0 days |
| 10 days | 50% | 15.0 days | 14.9 days |
| 10 days | 25% | 35.0 days | 35.3 days |
| 20 days | 100% | 10.0 days | 10.0 days |
| 20 days | 50% | 30.0 days | 29.8 days |
| 20 days | 25% | 70.0 days | 70.5 days |

Redo the second row: $1/q = 1/0.5 = 2$ reviews, on average. Take off half a sprint, because the first review arrives, on average, half way along: $2 - 0.5 = 1.5$ sprints. Times 10 days, that is 15.

Now compare two rows of the table. The 10-day sprint whose review catches half the errors waits 15 days. The 20-day one whose review catches them all waits 10. **The team with the sprint twice as long learns first**, because its review works.

```svg alt="Bars with the average wait: 5 and 10 days when the review always corrects; 15 and 30 when it corrects half; 35 and 70 when it corrects a quarter, for sprints of 10 and 20 days" legenda="Each pair compares a 10-day sprint (green) with a 20-day one (yellow). The label gives the sprint length and the chance that the review corrects the error. The 20-day sprint with a perfect review waits less than the 10-day one whose review gets it right half the time."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="14" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">days, on average, until the error is fixed</text><text x="158" y="61" font-size="15" fill="#e6edf3" text-anchor="end">10 days, 100%</text><rect x="166" y="42" width="13" height="26" rx="5" fill="#34d399"/><text x="187.0" y="61" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">5</text><text x="158" y="97" font-size="15" fill="#e6edf3" text-anchor="end">20 days, 100%</text><rect x="166" y="78" width="26" height="26" rx="5" fill="#facc15"/><text x="200.0" y="97" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">10</text><text x="158" y="141" font-size="15" fill="#e6edf3" text-anchor="end">10 days, 50%</text><rect x="166" y="122" width="39" height="26" rx="5" fill="#34d399"/><text x="213.0" y="141" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">15</text><text x="158" y="177" font-size="15" fill="#e6edf3" text-anchor="end">20 days, 50%</text><rect x="166" y="158" width="78" height="26" rx="5" fill="#facc15"/><text x="252.0" y="177" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">30</text><text x="158" y="221" font-size="15" fill="#e6edf3" text-anchor="end">10 days, 25%</text><rect x="166" y="202" width="91" height="26" rx="5" fill="#34d399"/><text x="265.0" y="221" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">35</text><text x="158" y="257" font-size="15" fill="#e6edf3" text-anchor="end">20 days, 25%</text><rect x="166" y="238" width="182" height="26" rx="5" fill="#facc15"/><text x="356.0" y="257" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">70</text></svg>
```

Now split $q$ into two factors: $q = p \cdot a$, where $p$ is the chance that someone notices and $a$ is the chance that noticing turns into change. The guide's pillars are there: transparency and inspection feed $p$; adaptation is $a$. A review with attentive customers ($p = 0.9$) in a fixed-scope project ($a = 0.1$) has $q = 0.09$. In the 10-day sprint, the wait passes 100 days. Cutting the sprint to one week would leave it above 50. Opening the scope to $a = 0.9$ would bring it to about 7.

That is the numerical version of the guide's sentence on inspection without adaptation. When the missing factor is zero or close to it, no frequency makes up for it.

## The best length balances two costs, and the curve is flat
Each sprint has a fixed cost in events, call it $F$ person-hours. Each day of an uncorrected error costs $k$ hours, and $\lambda$ errors appear per day. The cost per working day is

$$ C(n) = \frac{F}{n} + \lambda k n \left(\frac{1}{q} - \frac{1}{2}\right) $$

The first term falls with $n$, the second rises. Differentiating and setting to zero:

$$ n^{*} = \sqrt{\frac{F}{\lambda k \left(1/q - 1/2\right)}} $$

With invented numbers, $F = 40$ team hours per sprint, $\lambda = 0.2$ and $k = 2$:

| Sprint days | 5 | 8 | 10 | 14 | 20 | 30 | Best |
|---|---|---|---|---|---|---|---|
| Daily cost with $q = 1$ | 9.0 | 6.6 | 6.0 | 5.7 | 6.0 | 7.3 | 14 days |
| Daily cost with $q = 0.5$ | 11.0 | 9.8 | 10.0 | 11.3 | 14.0 | 19.3 | 8 days |

Three lessons come out of the table.

- **Near the best point, being wrong costs little.** With $q = 1$, going from 14 to 10 or to 20 days changes the cost by 6%. Fighting over two or three weeks is fighting over the flat part of the curve. That helps to explain, in the lesson's reading, why the study with students saw no difference.
- **A weak review calls for a short sprint and is still dear.** With $q = 0.5$, the best cycle falls to 8 days, and the minimum cost rises from 5.7 to 9.8. Improving the review pays more than tuning the calendar.
- **The sprint is not the only time to look.** A daily check that catches only 10% of errors has an average wait of $1 \cdot (1/0.1 - 0.5) = 9.5$ days, better than a fortnightly review that catches half. Delivering into use in mid-sprint, which the guide allows, is the most direct way of creating that channel.

::: limite What the model leaves out
Errors are not all alike, successive reviews by the same people tend to fail in the same way (which breaks independence), and $q$ probably changes with $n$: rare reviews gather more material and examine each piece less well. The model helps you choose **what to touch first**, not calculate the length of the sprint.
:::

## How many sprints until you know whether the change helped?
A team brings people who use the product into the review. In the next sprint, the backlog changes. Did it work? Once is not an answer. You can work out how many you need.

Suppose that, before, a review changed the backlog with a 13% chance. Agree on a rule **before you start**: follow eight reviews and conclude that things improved if at least three of them change the backlog. If nothing has changed, the chance of luck producing three or more is 7%. If the chance has risen to 40%, the rule notices 69% of the time. If it has risen to 60%, 95%.

| Reviews followed | Rule: conclude with at least | False alarm | Notices a rise to 40% | Notices a rise to 60% |
|---|---|---|---|---|
| 4 | 2 | 9% | 53% | 82% |
| 8 | 3 | 7% | 69% | 95% |
| 12 | 4 | 6% | 78% | 99% |

The sums add binomial probabilities and assume independent reviews with the same chance. They carry two messages.

**A small effect does not show in one quarter.** With two-week sprints, eight reviews are four months. If you can only follow four, look for changes capable of a large effect and accept that small ones will go without a verdict. That helps to explain why so many teams swap practices every month and learn nothing: the swap comes before the data can speak.

**The rule has to come first.** Those who look at the data and then choose the criterion always find one that pleases. Write on the event card how many times you will observe and what would count as improvement. It is the same care as in a clinical trial, at the size of a team.

## The time limit helped in the laboratory; the goal, on its own, got in the way
There is a controlled experiment on the heart of Scrum. Lieberum, Schiffels and Kolisch separated two ingredients of the sprint: **time-boxed progression** (when time is up, you move to the next phase) and the **goal chosen by the person** for each phase. They combined the two into four groups, with a plain task that demands effort [@lieberum2022].

From the abstract of the article, which is what we read:

1. for the same total duration, those with a timebox did better. Without it, people spent too much on the early phases and left little for the last ones. The authors call this the **progression fallacy**;
2. adding goals to the timebox brought no significant improvement;
3. goals **without** a timebox, as in the traditional phased project, made performance worse, because they fed the fallacy.

The message is awkward for both sides of the debate. For those who think the sprint is a whim: the time limit had a causal effect. For those who think everything lies in the goal: it added nothing in that task. The reach is narrow. These were people alone, on a repetitive task, with no customer and nothing to discover. The sprint goal, in the guide, serves to coordinate several people and to renegotiate scope, two things that did not exist in the laboratory.

::: experimento Estimate the q of your review
Take the last six reviews. For each one, count how many remarks came from outside the team, and how many changed the order of the backlog or the product. The ratio of the second to the first estimates $a$. For $p$, list the problems discovered in use over the period and see how many could have been noticed at a review and were. Multiply. With $q$ in hand, compare the current wait with the one you would have if the sprint were halved and with the one you would have if $q$ doubled.
:::

# linhas
## The five events, one by one: what the guide asks and what was observed
For each event, the reading follows the same order: the question it answers, what the text says, what research saw and the sign that it has lost its purpose.

### The sprint: how long is this bet good for?
The guide asks for a fixed length of one month or less and says a sprint starts as soon as the previous one ends. Only the Product Owner can cancel it, and only if the goal has become obsolete [@guia2020].

The fixed length has two functions. The first is to limit the loss: at worst, you throw away one sprint. The second is to take the daily haggling over the deadline off the table. When the date is constant, the only thing that can still change is scope, and the conversation about it happens early. The experiment in the previous part suggests a third effect: the set end stops people from lingering in the first phases.

**Warning sign:** the sprint is stretched "only this once". In the Polish survey that is rare: 28 of the 42 people said the length never varies, and 10 that it rarely does [@wrobel2023, p. 816]. The rule that is simplest to check is the one most kept. Those that demand judgement, such as having a goal, are the ones that fail.

### Planning: why is this sprint worth it?
The guide organises the meeting into three questions, in this order: **why** the sprint has value, **what** can be finished and **how** the work will be done. The first gained prominence in 2020 [@revisoes]. The order matters. Those who start with the *what* build a pile of items and then look for a sentence to cover them. That is what happened in some of Masood and colleagues' teams: they pulled items first and set the goal afterwards, or had several goals, or none, on the grounds that it is hard to tie everything to a single one [@masood2020, p. 7].

The amount of work is a choice of the people who develop. The guide treats the result as a forecast, better the more the team knows its past, its capacity and its definition of done [@guia2020]. The difference between forecast and promise is the theme of [aula:estimativa].

**Warning sign:** the goal is "finish the sprint's items". It does not allow one item to be swapped for another, so it guides no decision. Try the test: if the most laborious item falls, can the goal still be reached another way? If the answer is always no, there is a list, not a goal.

### Five goals rewritten
A good goal says what someone will be able to do, leaves room to change the route and lets you know whether it was reached. The table brings common weak goals and a version that guides decisions. The examples are invented.

| Weak goal | What is missing | Version that decides |
|---|---|---|
| Finish the 14 items | A reason | People who missed an appointment rebook on their phone, without ringing |
| Improve performance | For whom and by how much | The list of slots opens within 2 seconds on the health centre's most basic phone |
| Refactor the records module | What that unlocks | Adding a new health centre takes one hour, not three days |
| Support the data team | An end | The data team receives the day's missed appointments without asking anyone |
| Learn about reminders | A question | Know whether a reminder the day before reduces missed appointments in two centres |

The last row matters. A sprint can have **learning** as its goal, provided the question has an answer and someone will act on it. And the third shows that technical work fits into a goal when you say what it unlocks. If nobody can say, perhaps its time has not come.

### Daily meeting: will we still get there?
It is the most studied event. The guide says it belongs to the people who develop, lasts 15 minutes, looks at progress towards the goal and ends with a plan for the next day. The form is free [@guia2020].

Between 2010 and 2018, Stray, Moe and Sjøberg studied these meetings in fifteen teams at four companies. They transcribed and coded eight of them. The three classic questions took 34% of the words; discussing problems and solutions took 31%, almost the same, although the rule at the time said to avoid it [@stray2018, p. 3-4]. And it was precisely the talk about problems that interviewees praised most.

Their recommendations go against custom [@stray2018, p. 8-10]:

- **stop asking "what did I do yesterday"**, which takes the most time and hardly ever leads to help;
- **rotate who runs it**, so that people do not address a single person;
- **hold it right before lunch**, merging two interruptions into one;
- **adapt the frequency**: a small team that talks all day may need three or four gatherings a week.

The last is a case of departing from the guide for a good reason. Under Masood's classification it becomes a contextual variation if the team says why it changed and when it will look at it again.

**Warning sign:** draw who talks to whom. If every line leaves from one person or arrives at that person, the meeting is for reporting.

```svg alt="Two rings of six people. On the left, every line links each person to whoever runs the meeting. On the right, lines cross between several people" legenda="Each line is an exchange, and the thicker it is, the more frequent. On the left, every line reaches the person running the meeting, in yellow. On the right, people talk to each other. Illustrative drawing, inspired by the conversation charts of Stray and colleagues."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M200 20V200" stroke="#334155" stroke-width="2"/><path d="M100 42L157 75" stroke="#fb8b8b" stroke-width="5"/><path d="M100 42L157 141" stroke="#fb8b8b" stroke-width="5"/><path d="M100 42L100 174" stroke="#fb8b8b" stroke-width="5"/><path d="M100 42L43 141" stroke="#fb8b8b" stroke-width="5"/><path d="M100 42L43 75" stroke="#fb8b8b" stroke-width="5"/><circle cx="100" cy="42" r="15" fill="#facc15"/><circle cx="157" cy="75" r="11" fill="#e6edf3"/><circle cx="157" cy="141" r="11" fill="#e6edf3"/><circle cx="100" cy="174" r="11" fill="#e6edf3"/><circle cx="43" cy="141" r="11" fill="#e6edf3"/><circle cx="43" cy="75" r="11" fill="#e6edf3"/><path d="M300 42L357 75" stroke="#34d399" stroke-width="3"/><path d="M357 75L357 141" stroke="#34d399" stroke-width="5"/><path d="M357 141L243 141" stroke="#34d399" stroke-width="4"/><path d="M300 174L243 75" stroke="#34d399" stroke-width="5"/><path d="M243 141L243 75" stroke="#34d399" stroke-width="3"/><path d="M357 75L243 141" stroke="#34d399" stroke-width="3"/><path d="M300 42L300 174" stroke="#34d399" stroke-width="2"/><path d="M357 141L300 174" stroke="#34d399" stroke-width="3"/><circle cx="300" cy="42" r="15" fill="#facc15"/><circle cx="357" cy="75" r="11" fill="#e6edf3"/><circle cx="357" cy="141" r="11" fill="#e6edf3"/><circle cx="300" cy="174" r="11" fill="#e6edf3"/><circle cx="243" cy="141" r="11" fill="#e6edf3"/><circle cx="243" cy="75" r="11" fill="#e6edf3"/><text x="100" y="214" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">reporting</text><text x="300" y="214" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">conversation</text><text x="100" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">all goes through one</text><text x="300" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">the talk criss-crosses</text><circle cx="150" cy="256" r="6" fill="#facc15"/><text x="164" y="261" font-size="15" fill="#facc15" text-anchor="start">who runs it</text></svg>
```

### Review: does this solve someone's problem?
The guide calls the review a working session and asks the team to avoid limiting it to a presentation. People from outside examine the result and what changed in the environment, and the group decides what to do next [@guia2020]. It is not a gate either: the increment can be delivered earlier.

In the thirteen cases that gave rise to Verwijs and Russo's theory, some teams never invited anyone from outside. Among those that did, the form varied: in some, people handled the product; in others, they sat back and watched [@verwijs2023, p. 11; @verwijs2023, p. 13]. The difference between watching and handling is the difference between a low $p$ and a high $p$ in our model.

**Warning sign:** the review ends in applause and the product backlog stays identical.

### Retrospective: what do we change about how we work?
It closes the sprint and examines people, interactions, process, tools and the definition of done. The most helpful improvements are dealt with as soon as possible [@guia2020]. There is a whole lesson on it, [aula:retro]. Only what ties it to the other events belongs here.

In her thesis on three teams, Orla McHugh saw that the review with retrospective was the weakest of the three practices she studied. The benefit was almost nil in a team that had worked together for two years and identified little to improve [@mchugh2011, p. 271; @mchugh2011, p. 276]. In another, the presence of management and the customer made people say less [@mchugh2011, p. 277]. These are three cases, and she observed the version of the time, in which review and retrospective came together. The finding explains why there are now two events with different audiences: examining the product calls for people from outside; examining your own work calls for closed doors.

**Warning sign:** the same problem turns up for the third time, in other words.

## With the team spread out, the place becomes part of the event
The guide recommends the same time and the same place to reduce complexity [@guia2020]. It was written in 2020, and many teams now work partly at home and partly in the office. What should be done with the recommendation?

Sporsem and Moe followed, for three months, two teams at the public company that looks after transport data in Norway. People chose where to work, and the teams turned custom on its head [@sporsem2022, p. 4-7]:

- loosely defined tasks, which call for constant conversation, were kept for office days;
- tasks that demand concentration were kept for home;
- **large meetings and retrospectives became virtual only**, because that way everyone took part, including those with a sick child, and the board was already on record;
- the fifteen-second chat was the greatest loss. One of the teams recovered it with open virtual rooms, where you could see who was with whom.

These are eight interviews, in an organisation that gives its teams a lot of freedom. The lesson to be drawn is one of method. They did not ask "in person or remote?". They asked, for each type of gathering, what it needs: quick exchange, an equal voice for all, or a record.

Applied to the events, the question gives different answers. The review gains when people handle the product where they really use it, whether at the health centre's reception desk or on a phone at home. The retrospective gains from equal voices, which favours everyone being in the same condition: all in the room or all on screen. The mixture, with five in the room and two on the wall, tends to silence the two. That last sentence is common experience, not a result of the study.

## The order of the events is part of the design
The four events close two loops. The review feeds planning with what was learnt **about the product**. The retrospective feeds it with what was learnt **about the team**. Swapping the two makes the team discuss its ways without knowing whether the result was any use. Skipping one leaves one of the loops open.

Chris Argyris distinguished correcting an action from questioning the rule that led to it. Verwijs and Russo use that distinction to read retrospectives [@verwijs2023, p. 16]. Applied to our council: "let us request the clearance earlier" corrects the action. "Why does a text message need clearance from another department?" questions the rule. The second question usually lies beyond the team's reach, and that is where management support comes in.

## Scrum is also a system of control, exercised by the group
Those who present Scrum as freedom and those who present it as surveillance describe the same mechanism from opposite sides. Control theory in organisations gives it a name: **clan control**, in which the group's own values and pressure regulate conduct, in place of the boss's orders. McHugh concluded that planning, daily meeting and review favoured this type of control in all three teams: identity, commitment, loyalty, shared norms [@mchugh2011, p. 268-279].

She saw influences that were almost always positive, and noted that the same practices could be used in a negative way [@mchugh2011, p. 278]. She also observed people working extra time of their own accord to finish the day's tasks [@mchugh2011, p. 272]. The author reads that as a sign of commitment. This lesson's reading adds a question: who protects people from their own commitment? A visible board, a daily promise and kind colleagues can squeeze harder than a boss. The sustainable pace the guide mentions needs someone to defend it out loud.

# quebre
## The event exists, the change does not: three portraits of one defect
The daily meeting in the example had a time, people and a board. What was missing was the set of things that can change. The defect appears in the other events in different clothes.

| Event | What it looks like when it loses its purpose | Question that reveals it |
|---|---|---|
| Planning | Management brings the finished list and the team confirms it | Has the team ever turned down an item? |
| Review | Rehearsed demonstration, applause, photo | Which item moved in the backlog after the last one? |
| Retrospective | Three columns of coloured notes, no owner | Which agreement from the previous one was kept? |

Masood and colleagues document the first case as a clear deviation: in two observed teams, what and how much to deliver was decided by the Product Owner, a business consultant or the project manager [@masood2020, p. 11].

Notice that none of these is solved by training in "how to do it". People know how to run the meeting. What is missing is the authority for it to have consequences.

## When the Scrum Master is also the project manager
One common situation deserves its own analysis. Noll and colleagues reviewed 33 studies and followed, for over a year, a team spread across four countries, in about 200 ceremonies. They found ten activities performed by Scrum Masters. Only three are the role's traditional ones: facilitating the process, facilitating the events and removing impediments. Nine of the fifteen papers that mentioned additional roles reported some management function on top [@noll2017, p. 8-10].

In the team studied, the person was both Scrum Master and project manager, with contract, budget and deadline already fixed. She or he described the combination as something very hard: on one side, the team that organises itself; on the other, the client who wants to know the date of everything [@noll2017, p. 10].

Agency theory helps to see why. Whoever answers for a date has an interest in hearing that it will be met. Whoever facilitates needs to hear that it will not. The same person cannot reward bad news in the morning and be held to account for it in the afternoon. The team notices, and starts to filter what it tells.

The authors raise a hypothesis: the former project manager would fit better as Product Owner than as Scrum Master. They state clearly that it is a proposal, drawn from a single team, to be tested [@noll2017, p. 12]. If the combination is unavoidable in your organisation, reduce the harm: someone else runs the daily meeting, and the retrospective takes place without whoever appraises performance.

## Bad news has a price, and the sum explains the silence
Why people keep quiet in the daily meeting can be modelled. Suppose Davi knows about a problem. If he speaks, he gets help with chance $h$, and the help is worth $G$ to him. And he suffers a penalty with chance $s$, of size $L$: a telling-off, a mark on his appraisal. If he stays quiet, the problem surfaces later with chance $r$, and then costs $L'$. Speaking pays when

$$ hG - sL > -rL' $$

The formula is the lesson's and simplifies a great deal. It serves to show where to act. With invented numbers: $G = 4$, $L = 10$, $L' = 12$, $h = 0.5$, $s = 0.3$ and $r = 0.2$. Speaking is worth $2 - 3 = -1$, and silence is worth $-2.4$. Davi speaks, by a narrow margin.

- If whoever runs the meeting also appraises performance, $s$ rises. With $s = 0.5$, speaking is worth $-3$: Davi goes quiet.
- If help never comes, $h$ falls to zero. Speaking is worth $-3$ even with the original penalty, and he goes quiet all the same.
- If hidden problems are often discovered ($r = 0.5$), silence is worth $-6$, and he speaks again, out of fear. That is the surveillance model. It works in the sum and charges a price the sum does not show.

The second line is the one most often forgotten. A kind team, with no punishment at all, also falls silent when reporting an impediment leads nowhere. "Nobody is punished here" does not guarantee frank talk. "When someone reports, something happens by tomorrow" guarantees much more, and is within reach of whoever runs the meeting.

## The same daily meeting, with and without the director
A fictional publisher of school books has a team of nine on its digital editions. Since January, Valéria, the operations director, has sat in on the daily meeting. She stays in the corner, with her phone, and barely speaks. Here is an extract from one Tuesday.

*Joel: "Yesterday I closed chapter 4. Today I carry on with 5. No blockers."*
*Benedita: "Yesterday, answer keys. Today, answer keys. No blockers."*
*Valéria: "Will 5 be out on Thursday?"*
*Joel: "It will."*

The following week, Valéria is travelling.

*Benedita: "The answer key for 4 is wrong on two questions. I need somebody from maths."*
*Joel: "Then 5 will not be out on Thursday, because it uses the same table. I'll drop 5 and look at this with you."*

Ícaro, who acts as Scrum Master, counted the blockers said out loud. In ten meetings with Valéria, two. In ten without her, nine. The numbers are invented, and small: the weeks were different too. Even so, he had something better than an impression.

The way out that looks evident is in the guide: the meeting belongs to those who develop. Ícaro could ask Valéria to stop coming. First he asked why she came. "In October we sent a book to 300 schools without the last page of the answer key. Everyone here knew, and I heard it from a teacher. This meeting is the only place where I hear anything." She was not there to keep watch. She was there because no other door was open, and her presence was closing that one.

The team had its share in it too. In October, Benedita told Joel about the page, and Joel thought Ícaro had passed it on. Nobody lied. Each person assumed the message was somebody else's. Taking Valéria out of the room would leave that failure intact, and now without a witness.

There were three possible arrangements, and every one of them lost something.

**She leaves, and that is that.** The team goes back to talking among themselves tomorrow. Valéria goes back to not knowing, and at the next surprise she walks in again, with less patience.

**She stays and asks nothing.** It costs everybody less pride. But Joel was not saying "it will" because of the question. He said it because she decides whether his contract is renewed.

**She exchanges the meeting for another door.** Twice a week, ten minutes with whoever is holding the biggest risk, and not always with Ícaro. A rule goes with it: any risk that touches a date or a school reaches her the same day, in writing, with no culprit named. And at the sprint review she is invited, with a seat and a voice.

They agreed on the third, for six weeks. In the second of them, a delay with the font supplier reached Valéria a day later than it would have if she had been in the room. She complained, and she was right. The same-day rule was extended to Ícaro, who had held the message back "to confirm it properly".

::: exercicio Inviting somebody to leave the room
You run the daily meeting, and the person who assesses the team attends it every day. Write the first three sentences of the conversation with that person, in private. Then describe the door you will open in exchange: what goes through it, how quickly, and what happens to whoever brings the news.
:::
::: solucao
An opening: "I'd like to understand what you need to hear and only hear in there. I counted the blockers: more of them come out when none of us is being assessed on the spot, and that goes for me as well. May I suggest another way for you to know sooner, which we could try for six weeks?" The door: any risk to a date or a customer, the same day, in three lines; her reply starts with "what do you need?".

**Marking, from 0 to 5.** Asks what the person is looking for before asking them to leave (1). Brings a fact, and states its limit (1). Accuses nobody of spying (1). The door has a set time and content (1). Says how bad news will be received, which is what decides whether the door gets used (1).
:::

**The study closest to this scene.** Stray, Sjøberg and Dybå followed 12 teams from three companies, in Malaysia, Norway, Poland and the United Kingdom. They interviewed 60 people and observed 79 daily meetings. What fed ill will most was reporting status to the manager, together with meeting too often and for too long. What fed goodwill most was sharing information with the team and solving problems [@stray2016]. We read the abstract. The study is about attitudes, and not results: it does not prove that Ícaro's team would deliver more without Valéria. And the lesson has a counterpoint to add. A manager who turns up once, asks "what is stuck?" and sorts it out that same morning may be the best visit of the month. What changes the meeting is who speaks to whom, and what people expect to hear.

**One step up.** A principal reads the daily meeting as a symptom of the warning system. If a director has to walk into a fifteen-minute meeting to learn of a risk, the formal channel has already died. A director in Valéria's place asks herself how long it is since she heard anything but "it will". She taught that answer in October, when she asked "why did nobody tell me?" in front of everyone and did not ask, in private, what would have happened to the person who did. The difference between showing the work to those who do it and to those who assess it continues in [aula:kanban].

## The most cited theory of Scrum teams, and how much weight it bears
Verwijs and Russo carried out thirteen case studies, drew a model from them and tested it with questionnaires from 4,940 people in 1,978 teams. Five factors would explain effectiveness: responsiveness, concern for stakeholders, continuous improvement, autonomy and management support [@verwijs2023].

The model's paths tell a story that makes sense. Management support is tied to autonomy (standardised coefficient of 0.43), autonomy to continuous improvement (0.66), improvement to stakeholder concern (0.55), and that concern to effectiveness (0.51). Management support was **not** directly tied to responsiveness [@verwijs2023, p. 30]. In everyday English: management helps when it hands decisions back to the team, not when it asks for more deliveries.

Now the limits. The article declares several, and a reading of the tables shows others.

- **A photograph, not a film.** The data come from a single moment. The authors say they do not allow a causal conclusion [@verwijs2023, p. 33].
- **The same person answers about cause and effect.** The satisfaction of users was reported by team members. The authors acknowledge the risk of a halo effect [@verwijs2023, p. 35].
- **Almost always one voice per team.** The sample table shows that 69.1% of the teams had **one** respondent [@verwijs2023, p. 28]. The model speaks of teams, and in most cases it measured one person's view of the team. One in four responses came from Scrum Masters.
- **The scale on the review is the most fragile.** It has two questions and the lowest reliability among those in the model, 0.69 [@verwijs2023, p. 26]. The very event this lesson values most is the one the study measures worst.
- **Those who answer care about the subject.** It was advertised in channels about Scrum, with a report as a gift.

An invented world shows the size of the second problem. In it, delivering fast and satisfying users are **independent**. What varies is who does the rating: the same person, whose mood colours both scores, or different people.

| Who does the rating | What the two scores share | Correlation |
|---|---|---|
| The same person | Their mood, with weight 0.7 in both | 0.33 |
| Different people | Nothing | 0 |

The sum for the first row fits on paper. Each score adds a true part, with variance 1, and the mood, with weight 0.7.

1. The variance of each score is $1 + 0.7^2 = 1.49$.
2. The two share only the mood. The covariance is $0.7^2 = 0.49$.
3. The correlation is $0.49 / 1.49 = 0.33$.

A draw of 20,000 invented teams, made for this lesson, gave 0.33 and 0.01.

A mood with weight 0.7 creates, out of nothing, a correlation of 0.33. The authors controlled part of this with a social desirability scale, so the number does not apply directly to their study. It shows why the next piece of research needs to hear the users. The authors themselves recommend it, and in a later work they heard 1,841 stakeholders of 529 teams [@verwijsescala].

**How should you use the theory, then?** As a map for conversation. "Which of the five factors holds us back?" is a good question. "Our autonomy score went up, so we will deliver more" is a step the study does not authorise.

## What the team thinks the users think
The same authors later ran the test that was missing. In a study of 4,013 teams, 529 of them also had a direct assessment from those who receive the work. The correlation between the satisfaction **imagined** by the team and that **reported** by those people lay between 0.35 and 0.42 [@verwijsescala, p. 26].

Square it to get the share of variation in common: from 12% to 18%. The team has some idea, and it is a weak one. The two questions were not identical, which pulls the correlation down, and the teams themselves invited the people who would assess them, which may pull it up. Even with that allowance, the consequence for the review is direct. A team that reviews alone examines an imprecise portrait of its users, and examines it with confidence.

The study has another finding that serves this lesson. It compared ways of organising many teams, the theme of [aula:escalaagil], and saw almost no difference between them. In explaining the result, the authors report what they had informally observed [@verwijsescala, p. 22]:

- teams that gave the name of stakeholder to an internal post, such as the project manager, who did not talk to users either;
- places where a release to a test environment was called a delivery, while real use happened once a year.

That is decoupling by vocabulary. The guide's words are all there, and each has been swapped for something more comfortable. So before discussing whether the review works, agree out loud on the meaning of three terms: **who** the stakeholder is, **where** the increment has to be to count as delivered, and **what** counts as done, which is the theme of [aula:dod]. If the answer to the first question is someone who never touches the product, you have found the cheapest remedy in this lesson.

## Speaking without fear goes with performance, and reflection did not explain the rest
Every Scrum event assumes that somebody will give the bad news. Buvik and Tkalich tested that piece with 236 people in 43 Norwegian teams. Teams with more autonomy reported more psychological safety (0.35), and safety was tied to performance (0.42). The path that seemed most natural, in which safety would make the team reflect more and reflection would improve performance, was **not** confirmed [@buvik2022, p. 7].

It is a result that asks for humility from anyone selling the retrospective as the engine of everything. The study has 43 teams, one country and self-assessment, and may have lacked the power to detect a small effect. Even so, the most repeated hypothesis was tested and did not pass.

## Another field measured the gain from stopping to reflect, and the effect is large
Before dismissing reflection, it is worth looking where it was measured with more care. The armed forces, aviation and medicine have used review conversations after the action for decades. Tannenbaum and Cerasoli gathered 46 samples, with 2,136 participants, in a meta-analysis. On average, the structured conversation improved performance by about 25% over the comparison group, with a standardised effect of 0.67. The result was similar for teams and individuals, in simulation and in real work [@tannenbaum2013].

How can that be reconciled with the path Buvik and Tkalich did not confirm? Four differences help:

- **What is measured.** In the meta-analysis, many tasks have an outcome that can be observed soon after. In software, performance was the team's own opinion.
- **The distance between reflecting and acting.** After one simulated flight comes another, similar one. After a sprint comes different work, and the lesson may have nowhere to be used.
- **The focus.** The authors point out that the gain grows when conversation, aim and measure are aligned. A retrospective about "how we feel" should not improve delivery time, and that is no fault of its own.
- **What was compared.** Having the conversation or not is one question. Reflecting more or less, among teams that already reflect, is another.

The lesson's reading: the structured review has solid support as a **tool for learning about a task that repeats**. Scrum bets that this also holds for work that does not repeat. The bet is reasonable, and it is still a bet. The way to raise the odds lies in the findings above: choose something that will happen again in the next sprint, agree on an observable change and look at the measure that corresponds to it.

## Many small deadlines can relieve or add up
The sprint swaps one large final deadline for several small ones. Does that protect people or tire them? The review by Kuutila and colleagues, with 102 papers on time pressure in software, gives material to both sides.

In favour: with short cycles there is a low, constant pressure, without the mass of work at the end. Some studies report less overtime after Scrum arrived, and some experiments in psychology found that intermediate deadlines improved the result and the use of time [@kuutila2020, p. 30; @kuutila2020, p. 51]. That fits Lieberum's finding on the timebox.

Against: most of the good-quality studies show that, under pressure, productivity rises and quality falls [@kuutila2020, p. 1]. If the goal is a squeeze every two weeks, the fall repeats 26 times a year, and the team pays the interest as rework.

What decides between the two is a rule the guide states and hardly anyone checks: during the sprint, quality does not decrease [@guia2020]. It turns pressure into a cut in scope, not in care. One plain way to check is to count, over the last three cycles, how many times the team **took an item out** and how many times it **skipped a test or a review** to close the sprint. If the second count is higher, the small deadlines are adding to the large one instead of replacing it.

## The first months are a squeeze, and that is predictable
A 2015 master's dissertation at PUCRS, in Brazil, followed teams during the adoption of Scrum and measured two aspects of the work: how much is demanded of the person and how much control the person has over what they do. It confirmed an initial period in which demand **rises** and control **falls**, while the old way is being unlearnt [@audy2015].

More being asked of you while you decide less is a bad combination for anyone who works, and the irony is that it appears at the start of a method that promises autonomy. The practical consequence is one of calendar: do not judge Scrum by the first three sprints, do not begin in the month of the largest delivery, and lower the agreed load at the start.

## In Brazil's public sector, the first question is who fills each role
In the Brazilian federal government's software contracts, the rule in force admits a fixed payment per sprint carried out, tied to minimum service levels, and prefers agile methodology (the text and the caveats are in [aula:agil]) [@portaria750]. That puts Scrum's accountabilities on both sides of a contract.

The Product Owner has to belong to the public body, because that role decides public value. The Developers belong to the contractor. And the survey by the federal audit court, the TCU, already listed among the risks a lack of commitment or knowledge in the person appointed by the business area, excessive dependence on that person's view, and starting a cycle before the previous one has been validated [@tcu2013]. These are failures of role and of review, described by auditors.

Silva and Souza Neto studied the risks of this kind of contract with a survey and a focus group, and concluded that contracting development with Scrum is possible, despite few specific legal instruments at the time [@silva2015]. The study predates the current rule. Anyone about to contract should start from the text in force and the body's legal advice.

## Two Brazilian cases show what happens when a piece is missing
**The product owner is missing.** Ana Paula dos Reis Lima studied, in a dissertation at the University of São Paulo in São Carlos, projects of one organisation in which the Product Owner did not exist or took little part. That person's tasks did not vanish: they migrated. The one who received most of them was the person in the Scrum Master role, with 35% to 47%, on top of their own [@lima2022, p. 61]. Each team solved the gap in its own way, without recording the solution for the next.

Three of her findings run against intuition. A Product Owner who was **hardly present** seemed worse than none: with an absent one, the team redistributes; with a half-present one, it waits [@lima2022, p. 61]. Some tasks were left with nobody, among them looking after the involvement of end users [@lima2022, p. 62]. And cancelling a sprint became harder, because only that person has the authority [@lima2022, p. 63]. Even so, the projects were successful in the customers' eyes [@lima2022, p. 13]. The author covers few projects, from one organisation, and treats her explanations as hypotheses. The case warns against both exaggerations: the gap does not condemn the project, and it does not come free.

**The project is missing.** Laura Carneiro studied, in a dissertation at the Federal University of Pernambuco, an administrative department of a federal state-owned company that applied Scrum to its routine. There the manager is the Product Owner, takes part in the daily meetings and helps to assign tasks; unplanned activities come in during the sprint; and improvements from the retrospective are not recorded [@carneiro2018, p. 66]. On-time delivery stood at 78.57%, and adherence to the plan at 53.33% [@carneiro2018, p. 67-68].

A purist would say that is not Scrum. The dissertation reports gains in planning, transparency and team participation [@carneiro2018, p. 6]. By Masood's reckoning, some of these changes have a stated reason, which makes them contextual. Through this lesson's lens, the question would be another. If nearly half of the planned work gives way to the unforeseen, sprint planning is examining the wrong thing, and a continuous flow might serve that department better. And with no record of the retrospective, the loop about the way of working stays open. The study did not test that alternative.

## When not to use Scrum
- **Work arrives without warning and goes out the same day.** On-call and support work asks for continuous flow ([aula:kanban]).
- **Nobody decides value.** Without a person with authority over the backlog, the review has no consequence, and $a$ is zero.
- **The path is known and repeated.** If the black box is transparent, a defined process is cheaper.
- **Scope is locked by contract and nobody will touch it.** Settle the contract first. Scrum will only show, every fortnight, what is already known.
- **The team has two or three people who talk all day.** Part of the events becomes a formality. Keep the review with people from outside.

# agora
## For Monday: one card per event
Paste the card into the invitation for each event. It obliges you to say, before you start, what can change. The example is filled in with the council team's review.

| Field | Review of sprint 7, booking team |
|---|---|
| Question | Can people who missed an appointment rebook on their own? |
| What we will examine | The app in use, in the hands of two receptionists and one patient |
| What can change today | The order of the backlog, the goal of the next cycle, the decision to open to three more health centres |
| What **cannot** change today, and who can change it | The minimum notice rule for rebooking: the health department |
| Ceiling | 2 hours |
| What changed (fill in at the end) | Old slot goes back on the list: moved to the top |

The fourth line is the most valuable. It tells those in the room the limit of their own authority, and tells those outside what the team expects from them. If the last line stays empty three times in a row, ask in order: does the team not notice (low $p$), or can it not change things (low $a$)? The remedy in the first case is to bring in people who use the product. In the second, it is a conversation with whoever decides.

For the daily meeting, ask someone from another team to draw, during one meeting, who talks to whom. It is the technique Stray and colleagues recommend to teams that want to see themselves [@stray2018, p. 10]. Show the drawing without comment and ask what the team sees.

**When not to use it.** If someone outside demands the card, it becomes one more form. It belongs to the team.

## The first four sprints, one change at a time
Those who adopt everything on the same day never find out what helped. This script changes one thing per sprint and says what to look at. It is a suggestion of the lesson, supported by the studies cited.

1. **Sprint 1: the goal.** Write one sentence about what someone from outside will be able to do. Cut the agreed load by a third: demands rise at the start, as the PUCRS dissertation showed. Look: did the goal help you to turn down a request?
2. **Sprint 2: the review with outsiders.** Invite two people who use the product and let them handle it, with no presentation. Look: did any item move in the backlog?
3. **Sprint 3: the daily meeting without "yesterday".** Start with what threatens the goal and rotate who runs it. Look: who talked to whom, and which impediment was out of the way by the next day?
4. **Sprint 4: the retrospective with an owner and a date.** One experiment only, on something that will happen again. Look: did what was agreed at the previous one take place?

At the end of the fourth, gather the answers on one page and decide as a group what stays. If none of the four changed anything, do not add practices. Take the page to whoever has authority over scope, deadline and priorities, because what is missing is probably there.

## Exercises
::: exercicio 1. Basic: which event is this?
Say which event each line belongs to and what can change because of it: (a) "the patient looked for the button in the wrong place"; (b) "if I help you today, the goal is still on"; (c) "we asked for clearance late for the second time"; (d) "why would this sprint be worth the effort?".
:::
::: solucao
(a) Review: changes the product backlog. (b) Daily meeting: changes the day's plan. (c) Retrospective: changes the way clearance is requested, or the rule that demands it. (d) Planning: changes the goal. If (a) turns up in the daily meeting, note it and set up the conversation; the information arrived sooner, and that is good.
:::
::: exercicio 2. Intermediate: the ceiling for three weeks
Work out, in proportion, the ceiling of each event for a three-week sprint, with 15 days of 8 hours, and the fraction of time.
:::
::: solucao
Planning, $8 \cdot 3/4 = 6$ hours. Review, 3 hours. Retrospective, 2.25 hours. Daily meetings, $15 \cdot 0.25 = 3.75$ hours. A total of 15 hours in 120: 12.5% again. The fraction does not change because we divided everything in proportion. The proportion is a custom, and the guide says only that the events of shorter sprints are usually shorter.
:::
::: exercicio 3. Intermediate: shorten or improve?
A team runs 20-day sprints, and the review corrects an error with a 25% chance. It can (A) move to 10-day sprints, keeping the review, or (B) keep the 20 days and bring in people who use the product, raising the chance to 75%. Compare the average waits. What else weighs on the choice?
:::
::: solucao
Today, $20 \cdot (4 - 0.5) = 70$ days. With A, 35 days. With B, $20 \cdot (1.333 - 0.5) \approx 16.7$ days. B wins by more than double. Cost weighs too: A doubles the events; B asks for the time of people from outside, who may have to be paid. And so does risk: bringing in users only raises $q$ if the backlog can change. You can do B first and A later.
:::
::: exercicio 4. Advanced: two channels of discovery
Besides the review, with $q = 0.5$ in 10-day sprints, the team creates a daily check with users, with a 10% chance of correcting an error that is present. Assuming independence, estimate the average wait with both channels. Hint: every 10 days, what is the chance of the error escaping everything?
:::
::: solucao
With the daily check alone, the wait would be 9.5 days. In a 10-day cycle, the error escapes the ten checks with chance $0.9^{10} \approx 0.349$ and the review with chance 0.5; it escapes everything with 0.174.

For the average, add up the chance of the error still being alive over time. Count a cycle from a review: during day $j$, the chance of being alive is $0.9^{j-1}$, and the sum over the ten days is $(1 - 0.349)/0.1 \approx 6.51$ days. An error born right after a review therefore waits $6.51/(1 - 0.174) \approx 7.9$ days. For an error born at any moment the figure is lower: 6.0 days, on average, by simulation. The second channel cuts the wait from 15 days to about 6, without touching the sprint calendar.
:::
::: exercicio 5. Advanced: read the table as a reviewer would
A report states: "teams whose Scrum Master is certified are 0.3 of a deviation more effective ($n = 900$ teams, 70% with one respondent, usually the Scrum Master)". Point out at least three problems and propose a better measure.
:::
::: solucao
(1) The person holding the certificate rates their own effectiveness: interest and halo. (2) With one respondent, there is no way to know whether the team agrees; internal agreement would have to be measured. (3) Organisations that pay for certification may have more resources, and that confounds. (4) An effect of 0.3 on an opinion scale does not say how much changes for users.

A better measure: time between decision and use, taken from the release log, and satisfaction reported by people from outside, with at least three respondents per team, before and after the training, with lots drawn for who receives it first.
:::

::: exercicio 6. Advanced: cancelling the sprint
On the fifth day of a ten-day sprint, a rule comes out that makes the goal almost useless: the chance of the result still being any good falls from 90% to 20%. If it is, it is worth 100 hours of savings to the council. Carrying on costs another 150 hours of team work, which could go to another goal, with an expected value of 0.5 hours saved per hour worked. Cancelling costs 20 hours of replanning. What should be done? And what do the five days already spent change in the sum?
:::
::: solucao
Carrying on yields $0.2 \cdot 100 = 20$ hours. Cancelling frees $150 - 20 = 130$ hours, which yield $130 \cdot 0.5 = 65$. Cancel. The five days already spent do not come in: they are gone on both paths. It is worth setting aside what can still be used, because part of the increment may be reusable.

Now the difficult point. At a 90% chance, carrying on would yield 90, and staying would be worth it. The turning point is at 65%. A team that does not follow its surroundings would only learn of the rule at the review. And, by the guide, only the Product Owner can cancel: if that person is not available, the right sum is of no use, as the São Paulo case suggests. Agree beforehand on who stands in.
:::

::: exercicio 7. Qualifying level: the impeccable Scrum that does not deliver
**The case, fictional.** An energy company has a team of nine who look after the customer portal. It has used Scrum for 14 months. An internal audit gave it top marks: every event on time, length within the ceiling, board up to date. The figures:

- 10-day sprints; 30 completed; in 27, the recorded goal is "deliver the sprint's items";
- 88% of planned items completed, on average;
- reviews with about 12 people, all from the technology department;
- in 30 reviews, 4 changed the order of the backlog;
- the Scrum Master is also the manager who appraises the team's performance;
- in the retrospectives, "dependency on the records team" came up 19 times;
- customer complaints about duplicate bills grew by 15% in the year;
- the internal survey of team climate gave 8.4 out of 10.

The director says: "this is the best team in the house at agile. I want to copy the model to six others". Write an opinion of up to two pages.
:::
::: solucao
**The diagnosis the data allow.** Transparency exists; adaptation hardly does. Only 4 of 30 reviews touched the backlog, so $a$, by that yardstick, is close to 0.13. The generic goal prevents scope from being renegotiated: with it, 88% completion measures discipline, not value. The review's audience comes from technology, and the growing problem belongs to the people who receive the bill. The retrospective found the cause 19 times and did not shift it, which points to something beyond the team's reach.

**What the data do not allow.** Blaming the team for the complaints: they may come from a tariff change or someone else's system. Trusting the 8.4: the person who appraises performance runs the events, and the score may reflect caution. Nor can you say Scrum failed, because there is no comparison with before.

**Recommendation.** Do not copy yet. Over four sprints: (1) replace the goal with an outcome, such as "people who ask for a duplicate bill receive it within a minute"; (2) bring three customers or call-centre staff to the review; (3) separate the Scrum Master role from performance appraisal; (4) the director takes on the dependency on the records team, with a date. Measure complaints about duplicate bills and how many reviews changed the backlog.

**A defensible alternative.** Take to the other teams only what has already proved useful here, such as the board and the rhythm, and treat the rest as a hypothesis. It is slower and avoids spreading a defect.

**What would change the opinion.** If complaints fall with the four changes, copying makes sense, with the changes included. If the dependency on the records team disappears and nothing improves, the problem is another one.

**How to mark it.** Two points for linking the generic goal to the lack of adaptation; two for noticing who is and who is missing at the review; two for treating the combined roles as a conflict of interest without accusing the person; two for taking the dependency to whoever can solve it; one for saying what cannot be concluded; one for defining what would change the recommendation. Anyone who proposes only "training the team in Scrum" gets three at most.
:::

## A research project that fits in one term
**Question.** Does bringing people who use the product to the review increase the fraction of reviews that change the backlog?

**Method.** A crossover experiment in 8 teams. Each runs three sprints with people from outside and three without, in an order drawn by lot.

**Data.** Changes of order in the backlog within 48 hours of the review, taken from the tool; origin of each change; length of the event.

**Threats to validity.** The effect of bringing in outsiders may last beyond the three sprints and contaminate the next phase. The team may change the backlog to please the research, so also record how many changes were undone within a month. Changing the backlog is an intermediate step: it does not prove that the product got better.

**Ethics.** Participants from outside should be paid or given released hours, and are free to say they did not like it.

# lembrar
## What is in dispute today
::: debate Follow the guide to the letter or adapt it?
The guide declares itself immutable: pieces of it are not Scrum [@guia2020]. Masood and colleagues, looking at real teams, say that variation is inevitable and that part of the method's popularity comes precisely from the slack it leaves [@masood2020, p. 11]. Stray and colleagues go further and recommend **breaking** rules of the daily meeting [@stray2018].

The positions answer different questions. If the question is the name, the guide's authors decide. If the question is what helps this team, the rule should be treated as a hypothesis with a known reason. This lesson's position: people who cannot explain the reason for a rule are not yet ready to change it, and people who can explain it are.
:::

::: debate Does the sprint work through learning or through the pressure of the clock?
The guide justifies the sprint by the cycle of inspection and adaptation. The experiment by Lieberum and colleagues found a gain in a task with nothing to learn and no customer: the timebox was enough to stop people from lingering at the start [@lieberum2022].

If part of the gain comes from the clock, two things change. Scrum may pay off even where adaptation fails, which would explain the good-looking team that delivers items and not value. And the gain may have a cost in wear and tear, which the laboratory does not measure. Separating the two mechanisms in real teams is an open problem.
:::

## Three open problems, and how to investigate them
::: aberto What makes a review change something?
The most used scale measures the review with two questions and has its lowest reliability there [@verwijs2023, p. 26]. In this search we found no study linking who is in the room to what changes in the product backlog.

*How to investigate:* the crossover experiment of the previous part. *Threat:* changing the backlog is not the same as getting it right.
:::
::: aberto What is the effect of sprint length in professional teams?
The Brazilian study with students found no difference, and its authors plan to repeat it in industry [@nascimento2022, p. 104].

*How to investigate:* alternate the length in six-week blocks, in an order drawn by lot, measuring the wait between error and correction. *Threat:* by this lesson's sum, the curve is flat near the best point; extremes, such as 5 and 20 days, have to be compared to have a chance of seeing anything.
:::
::: aberto What happens to the events when part of the team is software?
If artificial intelligence agents write code between one meeting and the next, progress can be read in the system itself, and the part of the daily meeting that reports status loses its reason. The part that solves problems does not. This is the lesson's reasoning, based on the split Stray measured, not a finding.

*How to investigate:* repeat the coding of speech in teams that use such agents and compare the proportions. *Threat:* the teams that adopt first differ from the others.
:::

## What would make this lesson change its conclusion
The lesson holds that the purpose of the event, measured by what can change, matters more than frequency and form. Three findings would contradict it:

1. teams whose reviews change nothing with results, measured by users, equal to those of teams whose reviews change the backlog;
2. field evidence that the timebox, alone, explains almost all the gain attributed to Scrum;
3. signs that asking "what changed?" at every event produces change for the sake of duty, with items going back and forth and tired people.

Here is a summary to take away. An event is worth what can change by the end of it. The chance of change weighs more than the interval between chances. And when nothing changes for a long time, the right question is hardly ever "are we doing it right?" but "who needs to be here, and who needs to let us decide?".
