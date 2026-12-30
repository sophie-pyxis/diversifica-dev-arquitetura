# ideia
## To coordinate is to look after dependencies
In 1994 Thomas Malone, of MIT, and Kevin Crowston, then at the University of Michigan, tried to find what an assembly line, an operating system and a basketball team had in common. Their answer fits on one line: to coordinate is to manage dependencies between activities [@malone1994, p. 90]. If nothing depends on anything, there is nothing to coordinate. The corollary matters to anyone who makes plans: a plan that shows no dependencies either describes a very rare kind of work or is hiding the part that needs the most care.

The two authors also noticed why the subject disappears. Good coordination is almost invisible. We notice it exists when it is missing: the plane that sits on the runway because no gate is free, the hotel room booked for two families [@malone1994, p. 90]. The wait can be seen. The link that caused it can't.

::: definicao Dependency, in this lesson
There is a dependency when the progress of one action needs the timely delivery of another action, or the presence of some specific thing. This is Diane Strode's definition, from a thesis at Victoria University of Wellington [@strode2012, p. 55]. To work with it, write four fields: **who** needs, **what**, **from whom** and **before what**.
:::

The sentence on Silvia's cards, "I need this, from that person, before that", is that definition put into someone's mouth. Notice that it separates three things that the 12-day plan ran together: the object, the person and the moment.

## Hidden from whom?
"Hidden" sounds like a property of the dependency. It is a relationship between the dependency and somebody. Nelson knew that the environment had a queue. Whoever had asked for access before knew about the 7 days. The information was in the council; it was missing from the plan. Four cases are worth separating, because each asks for its own remedy.

| Situation | Who knows | Example with the vaccines | What solves it |
|---|---|---|---|
| Known and written down | Everyone | The access, after the first card | Keeping an eye on the date |
| Known by one person | Someone who wasn't asked | The environment's queue, in Nelson's head | Asking first, separately |
| Known and with no owner | Everyone, each thinking it is someone else's | The wording of the notice | Putting a name on it |
| Unknown to all | Nobody yet | A demand that only shows up in testing | Trying a small version early |

The table is this lesson's proposal. The second row is the cheapest to solve and the most common in the accounts we will see. A meeting doesn't solve the fourth: nobody can tell you what they don't know.

Strode adds a distinction that is worth more than the word "hidden". A dependency is **managed** when some arrangement looks after it: a meeting, an agreed date, a person who gives warning. It is **unmanaged** when no such arrangement exists, and then it holds progress back [@strode2012, p. 125]. A dependency can be written on the wall and still have nobody looking after it. The card makes it visible. The owner, the date and the agreement are what manage it.

## What the council's plan forgot had already been seen in the field
Strode followed three projects that used agile methods and one that didn't. In the first, which she calls Land, with three people in development, the waits without an arrangement had familiar names. The team waited for the legal department to confirm the text on the screens. It waited for support to install something on a server, or to give access to it. It waited for a supplier to prepare the machine [@strode2012, p. 151-152]. Wording, access and environment: Silvia's three cards, in another country and another decade. Silvia and the council are fictional; the coincidence shows that the invented case isn't exotic.

The most instructive detail is how she classified the wait for the server. There was no arrangement there because its length was indeterminate [@strode2012, p. 150]. The worst part, for the person waiting, was not knowing until when.

## Three families of dependency
Strode's thesis groups what she found into three families: knowledge, task and resource [@strode2012, p. 147]. The 2015 article, cited in the first pass, turned this material into a classification with decision rules.

| Family | What is missing in order to move | At the council |
|---|---|---|
| Knowledge | Knowing what is needed, who can do it, who is doing what, what has been decided before | What should the notice say? Who knows the register from the inside? |
| Task | Another activity finishing, or one of the organisation's processes running in its own order | Testing only after the environment is set up |
| Resource | A person, a place, a machine or a piece of a system being available | The environment shared with other teams |

The surprising result is the proportion. Across the four projects, on average 73% of the pairs of arrangement and dependency dealt with **knowledge**, ranging from 64% to 82%. Task had 17% and resource 10% [@strode2012, p. 256]. The author warns that the numbers are indicative, because they come from a qualitative reading of interviews. Even with that discount, the direction is clear: the schedule, which can only draw one task after another, sees the smaller family.

::: limite What these proportions don't say
These are four projects, and the count is of arrangements that look after dependencies, not of days lost. A single resource dependency can cost more than twenty knowledge ones. Use the proportion to know where to look, and not to know where it hurts.
:::

## A delivery can fail in three ways
Malone and Crowston looked inside the most common relationship, in which one person produces and another uses. It carries three demands [@malone1994, p. 93-95]:

1. **Prerequisite**: the first activity has to finish before, and someone has to say that it has finished.
2. **Transfer**: the thing produced has to reach whoever will use it.
3. **Usability**: what arrives has to do the job.

All three holes exist in the vaccine case. The access may have been open since Tuesday without anyone saying so. The file may be ready in a folder that the team never opens. The access may arrive with permission to read only, when the team needed to save. In all three, the person who delivered will say, rightly, that they delivered.

Hence an addition to the card: "**it will do if...**". A short acceptance sentence, written by whoever is asking: "it will do if I can save a test booking and delete it afterwards". It avoids finding out on day 7 that the wait starts again.

```svg alt="Dependency card with six fields: I need, from, before, it will do if, answer due by, and if it doesn't come" legenda="The three fields at the top bring the dependency to light. The three at the bottom get someone to look after it. A card that stops halfway is still a wait without a date."
<svg viewBox="0 0 400 344" font-family="system-ui"><rect width="400" height="344" fill="#0f1419"/><rect x="12" y="12" width="376" height="320" rx="12" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="150" y="49" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">I need</text><rect x="162" y="28" width="214" height="32" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="172" y="49" font-size="15" fill="#e6edf3" text-anchor="start">access to the register</text><text x="150" y="91" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">from</text><rect x="162" y="70" width="214" height="32" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="172" y="91" font-size="15" fill="#e6edf3" text-anchor="start">the health department</text><text x="150" y="133" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">before</text><rect x="162" y="112" width="214" height="32" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="172" y="133" font-size="15" fill="#e6edf3" text-anchor="start">the work can start</text><text x="150" y="221" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">it will do if</text><rect x="162" y="200" width="214" height="32" rx="6" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="172" y="221" font-size="15" fill="#e6edf3" text-anchor="start">I can save a test</text><text x="150" y="263" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">answer due by</text><rect x="162" y="242" width="214" height="32" rx="6" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="172" y="263" font-size="15" fill="#e6edf3" text-anchor="start">Friday, day 7</text><text x="150" y="305" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">if it doesn't come</text><rect x="162" y="284" width="214" height="32" rx="6" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="172" y="305" font-size="15" fill="#e6edf3" text-anchor="start">we stop and say so</text><path d="M24 162H376" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 5"/><text x="200" y="186" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">↑ brings it to light   ·   ↓ gets it looked after</text></svg>
```

## Neighbours it gets confused with
| Idea | Question it answers | Difference |
|---|---|---|
| Dependency | What does this need in order to move? | It exists even when nothing is late |
| Blocker | What is stuck now? | It is a dependency that has already come due |
| Risk | What may go wrong? | It may never happen; the dependency is certain, and its date is what carries risk |
| Assumption | What do we treat as true without checking? | "The access is already open" is a dependency dressed as an assumption |
| Constraint | What limits the whole? | It can be one dependency among many; see [aula:restricao] |

The difference between a dependency and a blocker decides when the conversation happens. If you only record blockers, you talk when the days are already lost. If you record dependencies, you talk while you can still choose.

## What belongs to the neighbouring lessons
Why people get deadlines wrong even when they know about the waits is the subject of [aula:atraso]. Finding the sequence that rules the final date, and protecting it, is in [aula:critico] and [aula:buffer]. How two teams should talk during a long relationship is in [aula:interacao], and how the way teams are divided creates dependencies is in [aula:conway]. Here the question comes earlier: how to bring to light who is waiting for whom, and what to do on the day it appears.

# imagine
## What the street party gets right and what it hides
**Where it is right.** The organiser's mistake is about the calendar, and not about effort. The three phone calls take the same minutes in one day or in three weeks. What changes is what happens to the waits: one after another, they add up; at the same time, the longest covers the rest.

**Where it misleads.** The three requests for the party are independent. The council doesn't ask whose marquee it is. In many towns, though, the permit asks for a plan of the site, and the plan depends on the size of the marquee. On that day the call to the council comes back with a question, and the wait for the permit only starts to count after the church answers. Asking for everything on the same day is still good, because the question comes back sooner. It is the sum of "only the longest" that stops holding.

**What it hides.** The story has one person who organises and can phone anybody. In an organisation, the person who needs and the person who is allowed to ask are often different people. The request goes through a manager, a form, a message group. The missing phone call is often the one that somebody was afraid to make, or wasn't allowed to.

# preveja
## Whoever said 12 days was answering another question
The plan said 12, and the answer was 19. Notice that nobody got the size of the work wrong. The question was "how long does it take?", and the team answered with how much **work** there was. Bira heard "when will it be ready?". One question is about effort, the other about the calendar, and the distance between them is made of waits.

One way to protect the conversation is always to answer with both parts: "12 days of work, counted from the day we have access, environment and wording". The second half is a list of dependencies. If it doesn't come out naturally, the deadline isn't ready to be said on the radio.

## The meeting repeats what everyone already knows
Why didn't Nelson's queue come up earlier, if he was in the room? There is a line of experiments about this, called the **hidden profile**. Researchers spread information among the people in a group so that the best answer only appears if each one says what only they know.

Li Lu, Connie Yuan and Poppy McLeod gathered 65 studies of this kind, with 3,189 groups. Groups mention the information everyone has far more than the information that one person has: the difference is two standard deviations, which is enormous for this kind of research. And groups with scattered information were eight times less likely to reach the solution than groups in which everyone knew everything [@lu2012]. Talking by computer or face to face didn't change the result.

These are experiments, usually with short, invented tasks; in this search we didn't find one that used a real list of dependencies. Applying them to the plan is the lesson's inference, and it suggests an order: **first each person writes alone, then the group reads**. That is what Silvia did when she handed out blank cards. If she had asked aloud "can anyone see a problem?", the room would have agreed with the 12 days.

## Whoever asked expects news, and whoever owes expects a reminder
Another prediction that fails is that the other side will give warning. A team from Microsoft and two universities listened to 26 people on a product with 300 staff, and then ran a survey with 775 answers across the company [@begel2009]. This is the picture:

| Statement | How many |
|---|---|
| I have to chase the people I depend on for news | 49%, frequently or more |
| The people I depend on tell me without being asked | 34%, frequently or more |
| Items I depend on change without my knowing | 67%, occasionally or more |
| My team has trouble deciding whose an item is | 47% agree |
| I want to know more about the situation of those I depend on | 79% agree |

The most curious part is in the interviews. People who were waiting thought it natural to be told. People who owed something thought it natural to be asked, and some used the other side's reminders as their own to-do list: if nobody had chased, it wasn't urgent. Both sides considered themselves reasonable, and between them the silence grew.

These are answers about perception, given by 31% of the people invited, in one company, in 2009. The measure doesn't say how many days were lost. It says that "they will let us know" is a poor assumption in at least one large and well-equipped place.

## Asking looks more expensive than it is
If everyone agrees that it is better to ask early, why do people ask late? Part of the answer comes from psychology. Vanessa Bohns, of Cornell University, reviewed a series of experiments in which participants asked more than 14,000 strangers for a variety of things. Before asking, each participant said how many would agree. On average, people who ask underestimate agreement by 48% [@bohns2016].

The proposed explanation is a difference in point of view. The person asking thinks about the work it will give the other. The person being asked also feels the awkwardness of saying no. In one of the experiments, the size of the request hardly changed the answer, and its form changed it a great deal: asking the person directly worked far better than handing over a paper with the request written on it [@flynn2012, p. 5].

There are two lessons and a warning. Fear of being a nuisance is a poor adviser on when to ask. And the request that goes by form, to a department with no name, loses exactly the strength of the direct one. The warning: these are small requests, to strangers, in the street or on campus. A department with forty requests in its queue won't go faster because someone asked while looking it in the eye. And if a "yes" comes out of awkwardness, it is worth less than it seems: confirm the date in writing and give the person an honest way out, such as "if Thursday isn't possible, tell me today".

## The task system won't tell you either
The next hope is usually the tool: "it is all on the board". Two studies suggest caution.

- In a Brazilian company of about 30 people, Rachel Simões examined three work cycles for her dissertation at the Federal University of Rio de Janeiro. Knowledge of the dependencies was individual, and not everyone on the team had the same. The dependencies weren't all in the task system, and the progress chart didn't take them into account [@simoes2019, p. 46-47 and 51].
- In five open source projects, where records are kept with much more care, using only the declared links gave a mean precision of 0.31 in predicting delay. Adding inferred links, such as "same person" or "same part of the system", took it to 0.62 [@choetkiertikul2015].

The second result is the strongest. Even where people write dependencies down, a good part of the clue is in links that nobody declared. Two tasks on the same person's desk depend on each other, even if no card says so.

# rodar
## A plan is a drawing of arrows, and it has a sum of its own
Turn each card into a point. Draw an arrow from what has to come first to what comes next. The result is called a **directed graph**: points linked by arrows that have a direction. Silvia's wall is one.

Call $d_i$ the duration of item $i$ and $C_i$ the day it is ready. An item that waits for nothing starts on day zero. An item that waits only starts when the last thing it needs arrives:

$$ C_i = d_i + \max_{j \to i} C_j $$

The important word is **maximum**. Adding is what happens along one path of arrows. Taking the maximum is what happens when several paths meet. The first pass used both: 7 + 12, because the work comes after the access, and the maximum of 7, 5 and 2, because the three requests run together.

::: teorema One more arrow never brings the delivery forward
If we add to the plan a dependency that wasn't drawn, keeping the durations and without forming a loop, no $C_i$ goes down.
:::

::: demonstracao
Go through the items in an order in which every item comes after those it needs. The first waits for nobody in either drawing, and its $C$ is the same. Suppose that, for everything before $i$, the new value is greater than or equal to the old one. In $C_i$, the maximum is now taken over the same predecessors, with equal or larger values, and perhaps over one more. A maximum over a larger set, with values that haven't gone down, doesn't go down. So $C_i$ doesn't go down.
:::

The consequence is uncomfortable and also a relief. Every dependency you discover leaves the date where it is or pushes it back. That is why the person who finds one looks like the bearer of bad news. But the plan was already like that before the discovery: the environment already needed the access when Bira spoke on the radio. The discovery doesn't lengthen the project. It shortens the time the team spends believing in an impossible date.

## "It usually takes 7 days" promises less than it seems
The 19 days assume that each wait lasts its usual time. What happens when it sometimes takes longer? Let us give each request three fates. The chances are invented for the lesson; the middle value is the usual time on the sheet.

| Request | Quick (30%) | As usual (40%) | Slow (30%) | Mean |
|---|---|---|---|---|
| Access to the register | 5 days | 7 days | 14 days | 8.5 |
| Test environment | 3 days | 5 days | 10 days | 5.9 |
| Wording of the notice | 1 day | 2 days | 8 days | 3.5 |

Each request, looked at alone, takes the usual time or less in 70 out of every 100 cases. It feels comfortable. But the work only starts when the last one arrives. If the three waits don't influence one another, the chance that all three fit the usual time is $0.7 \times 0.7 \times 0.7 = 0.343$. The 19 days are kept in a third of the futures.

| Days until opening | Chance of exactly this | Chance of up to this |
|---|---|---|
| 17 | 14.7% | 14.7% |
| 19 | 19.6% | 34.3% |
| 20 | 14.7% | 49.0% |
| 22 | 21.0% | 70.0% |
| 26 | 30.0% | 100% |

The mean is 21.6 days. The number 19 is still right for the question in the first pass, which was "if the answers come in the usual time". The sentence Bira took to the announcement had that condition. What the table adds is the price of the condition.

```svg alt="Bar chart with the chance of each total number of days: 17, 19, 20, 22 and 26. A dashed line separates the 34 per cent that fit in 19 days" legenda="Each bar is the chance of opening on exactly that day, with the invented chances in the table. To the left of the line are the futures in which the 19 days are kept: about one in three."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M24 210H384" stroke="#94a3b8" stroke-width="2"/><rect x="45" y="142.38" width="26" height="67.61999999999999" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="58" y="134.38" font-size="15" fill="#e6edf3" text-anchor="middle">14.7%</text><text x="58" y="232" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">17</text><rect x="117" y="119.84" width="26" height="90.16" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="130" y="111.84" font-size="15" fill="#e6edf3" text-anchor="middle">19.6%</text><text x="130" y="232" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">19</text><rect x="203" y="142.38" width="26" height="67.61999999999999" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="216" y="134.38" font-size="15" fill="#e6edf3" text-anchor="middle">14.7%</text><text x="216" y="232" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">20</text><rect x="275" y="113.4" width="26" height="96.6" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="288" y="105.4" font-size="15" fill="#e6edf3" text-anchor="middle">21.0%</text><text x="288" y="232" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">22</text><rect x="339" y="72.0" width="26" height="138.0" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="352" y="64.0" font-size="15" fill="#e6edf3" text-anchor="middle">30.0%</text><text x="352" y="232" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">26</text><path d="M173 44V210" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="20" y="28" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">fits in 19 days: 34%</text><text x="384" y="28" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">goes past: 66%</text><text x="200" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">days until opening</text></svg>
```

## The more people you wait for, the more the last one rules
The example illustrates a general rule.

::: teorema On average, the last one takes longer than the slowest one
Let $X_1, \dots, X_n$ be waits that run at the same time. Then $E[\max_i X_i] \ge \max_i E[X_i]$, whether or not they influence one another.
:::

::: demonstracao
For any $k$, in any future, $\max_i X_i \ge X_k$. Taking the mean keeps that order, so $E[\max_i X_i] \ge E[X_k]$. As this holds for every $k$, it holds for the largest of the $E[X_k]$.
:::

In the example the largest of the means is 8.5, and the mean of the largest is 9.6. The difference of 1.1 days doesn't appear in any request on its own. It is born at the meeting point. That is why a plan that replaces each wait with its mean comes out optimistic whenever paths join. The subject returns in [aula:pert], for tasks, and in [aula:cauda], for programs that wait for several others.

The number of waits weighs more than their size. If each one fits what was agreed 70% of the time, with no influence between them:

| Waits at the same time | Chance that all fit |
|---|---|
| 1 | 70% |
| 2 | 49% |
| 3 | 34% |
| 5 | 17% |
| 10 | 3% |

And if there is influence? Suppose the three departments stop for the same public holiday. The delays start to move together, and the joint chance goes up. It never passes the smallest individual chance, which here is 70%. Between 34% and 70% lies the reasonable range; the independent example sits near the floor. The sum without influence is a good warning, and not a measurement.

## The last day to ask
The rule "ask on day one" works for what is missing right at the start. A larger project has dependencies that will only be used later, and asking for everything on day zero can bother people for nothing, or bring something that goes stale in a drawer. Another sum helps. If the item is needed on day $n$ and the answer usually takes $L$ days, the last day to ask is $n - L$. If the dependency was only discovered on day $t$, the delay it causes is:

$$ \text{delay} = \max(0,\ t + L - n) $$

Suppose that, in the vaccine work, three needs appear on day 12. The numbers are invented.

| Discovered on day 12 | Needed on day | Takes | Last day to ask | Delay |
|---|---|---|---|---|
| Approval from whoever looks after privacy | 15 | 10 | 5 | 7 days |
| A date to publish the system | 18 | 12 | 6 | 6 days |
| Training for the people at the clinics | 17 | 5 | 12 | none |

All three were discovered in the same meeting and look alike. One costs a week, another costs nothing. What decides is where $t$ stands in relation to $n - L$. Two practical consequences:

- **Sort the list by the last day to ask**, and not by importance or by the date the thing will be used. The training comes last, although it is used before the publication.
- **Use a cautious waiting time.** With $L$ equal to the usual time, a good share of the requests arrives later. For what can't fail, use the time within which 8 or 9 out of every 10 similar requests arrived. How to take that number from the history is in [aula:previsao].

## A real purchase, phase by phase
The numbers so far are invented. These were measured. Alessandro de Almeida and Hironobu Sano, of the Federal University of Rio Grande do Norte, followed 14 electronic auctions run in 2014 by the Natal Air Base, in Brazil, for basic maintenance items. They counted the days in each phase [@almeida2018, p. 98]. We redid the summary from the published table:

| Phase | Who acts | Mean | Half within | Shortest and longest |
|---|---|---|---|---|
| Putting the file together | Requester, internal control, purchasing | 22.1 | 19 | 7 and 73 |
| Writing the tender notice | Purchasing | 22.0 | 25 | 4 and 44 |
| Legal analysis | Legal advisers, in another body | 20.9 | 22.5 | 6 and 33 |
| Correcting the notice | Purchasing | 11.7 | 9 | 6 and 23 |
| Opening | Whoever runs the auction | 13.2 | 13 | 10 and 18 |
| Bids and result | Whoever runs the auction | 30.1 | 23 | 2 and 78 |
| Final approval | Whoever authorises spending | 4.3 | 1 | 0 and 15 |

Add up the shortest times of each phase: 35 days. The article remarks that, in theory, the auction could be done in 38. Now look at the 14 real auctions. By the sum of the phases, the fastest took 82 days and the slowest, 191. **None came near the best case**, because nobody is lucky in all seven phases of the same process. Adding up the minimums is the most polite way to promise the impossible, and it is what people do when they say "if everyone cooperates, it can be done in a month".

::: limite A caution about the published table
The printed summary gives 37 days as the longest time in the first phase, and the table itself has an auction with 73. Two totals don't match the sum of the phases either. That is why we recalculated everything from the rows, and our numbers differ a little from the article's. These are 14 processes in one organisation, under rules that have changed since: they serve to show the shape of the wait, and not to predict your purchase.
:::

## Write alone, put together, count what is missing
How many dependencies are still hidden after the workshop? It looks like a question with no answer, and biology has answered a very similar one. To find out how many fish there are in a lake, you catch some, mark them and put them back. Days later you fish again. If almost every fish in the second net has a mark, the lake has few. If almost none has, there are many that nobody saw.

Software engineering has used the idea for decades to estimate the defects a review has missed: the reviewers play the part of the net [@briand2000, p. 3]. Replace defect with dependency. Two people write their lists **without talking**. The first finds $n_1$, the second $n_2$, and $m$ appear on both. The estimate of the total is:

$$ \hat N = \frac{n_1 \, n_2}{m} $$

::: exemplo Two lists from the same council
Silvia writes 8 dependencies and Nelson, 6. Four appear on both lists. The estimate is $8 \times 6 / 4 = 12$. Putting the lists together, they have $8 + 6 - 4 = 10$ different ones. About 2 would be missing.

If only 2 appeared on both, the estimate would be $8 \times 6 / 2 = 24$, with 12 known and some 12 still to be found. The size of the lists is the same. What changed was the overlap, and with it the decision: in the first case, you can start; in the second, it is worth calling in more people.
:::

```svg alt="Two overlapping sets: only Silvia 4, on both lists 4, only Nelson 2, and a dashed box with about 2 that nobody wrote" legenda="What sits in the overlap works as a ruler. The larger the shared part, the smaller the part nobody saw. The dashed box is an estimate, and it is usually too small."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><circle cx="138" cy="126" r="92" fill="#16283d" fill-opacity=".8" stroke="#6aaeff" stroke-width="3"/><circle cx="238" cy="126" r="86" fill="#12302a" fill-opacity=".7" stroke="#34d399" stroke-width="3" stroke-dasharray="9 5"/><text x="104" y="24" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">Silvia: 8</text><text x="276" y="30" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Nelson: 6</text><text x="98" y="128" font-size="30" fill="#e6edf3" text-anchor="middle" font-weight="700">4</text><text x="98" y="152" font-size="15" fill="#b9c5d2" text-anchor="middle">only her</text><text x="190" y="128" font-size="30" fill="#facc15" text-anchor="middle" font-weight="700">4</text><text x="190" y="152" font-size="15" fill="#facc15" text-anchor="middle">on both</text><text x="276" y="128" font-size="30" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><text x="276" y="152" font-size="15" fill="#b9c5d2" text-anchor="middle">only him</text><rect x="196" y="218" width="188" height="54" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="290" y="240" font-size="15" fill="#fb8b8b" text-anchor="middle">nobody wrote:</text><text x="290" y="261" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">about 2</text><text x="14" y="240" font-size="15" fill="#e6edf3" text-anchor="start">estimate:</text><text x="14" y="262" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">8 × 6 ÷ 4 = 12</text></svg>
```

The method has a known weakness, and it points to the dangerous side. Lionel Briand and colleagues compared the estimates with the true number of defects in real inspections: the models tend to **underestimate**, and with fewer than four people none is accurate enough [@briand2000, p. 1 and 3]. The reason is understandable. Dependencies that come to mind readily appear on both lists and make the overlap look large. The difficult ones appear on neither. Read the result as a floor: "**at least** a couple are missing".

::: experimento Half an hour with your team
Choose a piece of work that starts this month. Ask four people from different areas to write, for 10 minutes and in silence, everything it needs that is outside the team's hands. Put the lists together. Note three numbers: how many dependencies each person wrote, how many different ones there are in total and how many were written by one person only. If more than half were written by one person only, the list is far from complete. Keep the sheet and, at the end of the work, count the ones nobody wrote. That last number is what improves the next workshop.
:::

## Meet first, ask first or do both
The situation in the first pass offered three routes. With the sums in hand, we can compare two of them and find a fourth. Suppose there is a chance $p$ that the environment needs the access and nobody has said so. If it does, the deadline goes from 19 to 24. Bringing the three departments together in 2 days' time reveals the problem and, with chance $q$, also solves it, because IT agrees to prepare the environment without the access.

| Route | Mean deadline | With $p = 0.5$ and $q = 0.8$ |
|---|---|---|
| Ask today and wait | $19 + 5p$ | 21.5 |
| Meet first, ask later | $21 + 5p(1-q)$ | 21.5 |
| Ask today **and** meet in 2 days | $19 + 5p(1-q)$ | 19.5 |

Meeting before asking pays off when $5pq > 2$, that is, when $pq > 0.4$. In the example it is a tie. The third route never loses to the other two, whatever $p$ and $q$ may be, because it doesn't put the conversation and the request in a queue. The only price is sending a request that may need correcting, and that price is almost always low.

Look also at what happens with $q = 0$: the meeting reveals the problem and nobody changes anything. The deadline is the same as if there had been no meeting. **Discovering a dependency doesn't shorten the route. What shortens it is the decision that the discovery makes possible.**

# linhas
## When an order exists, and how to find it on a wall
Line 6 of the sheet adds up the requests in a queue. Line 2 says that the work comes after the three things. Behind both there is a question: can we put all the cards in a sequence in which nobody comes before what they need? The answer is an old, short theorem.

::: teorema An order exists if, and only if, there is no loop
A finite set of items with dependencies can be put in a sequence, each item after those it needs, exactly when there is no path of arrows that leaves an item and comes back to it.
:::

::: demonstracao
**If there is a loop, there is no order.** In a loop, each item has to come before the next. Following the arrows, the first would have to come before itself.

**If there is no loop, there is an order.** First, some item waits for nobody. If all of them waited for somebody, we could start from one item and walk backwards, from wait to wait, without stopping. As the items are finite, one of them would come up again, and the stretch between the two visits would be a loop. Take out the item that waits for nobody and put it at the front of the line. What is left still has no loop, and the argument repeats until everything is used up.
:::

The second half of the proof is a method. On the wall, it becomes a game:

1. Take the card that waits for nobody and put it on the table, in first place.
2. Rub out the arrows that left it.
3. Repeat. If the cards run out, the table shows a possible order.
4. If cards are left and none of them is free, there is a loop among them. Pick one and walk backwards until you repeat.

The game settles in minutes what a task list never reports. And the order you find is hardly ever the only one. When two cards are free at the same time, they can run together. Counting how many become free in each round shows how much of the work can be done in parallel.

## Who holds up the most and who should be asked first
The challenge in the first pass asks you to count how many items wait for each one, directly or indirectly. That number has a name: it is the size of the set of items that can be **reached** from it. It is a good measure of the damage, and an imperfect measure of urgency. Compare two invented requests:

| Request | Holds up | Takes | Used on day | Last day to ask |
|---|---|---|---|---|
| Badge design | 6 items | 2 days | 20 | 18 |
| Signature on the agreement | 1 item | 15 days | 18 | 3 |

The badge holds up six times as many items and can wait more than two weeks. The agreement holds up a single item, and it is already almost late. The two measures answer different questions:

- **How many it holds up** tells you with whom a good relationship is worth having, where to place a second person who knows how to do it, and what causes the most confusion if it changes.
- **The last day to ask** tells you what to do today.

At the council both pointed to the access, which is why the example didn't show the difference. The full calculation of the sequence that rules the date is in [aula:critico].

## An owner is whoever answers for the wait, and not whoever does the work
Line 5 says that nobody answered for the wording. The word "owner" hides two roles:

- **Whoever delivers**: Tais, from communications, who will write it.
- **Whoever looks after the wait**: someone on the team that needs it, in charge of knowing how it stands and of acting if the date passes.

When a card has only the first name, it falls into the situation the Microsoft survey found: those who need are waiting to be told, and those who owe are waiting to be asked. Two names, one on each side, solve it. How to give each decision a single responsible person is the subject of [aula:raciprojeto].

There is a simple sign that the owner really exists: they know they are one. James Herbsleb, of Carnegie Mellon University, sums up two decades of studies on work between sites by saying that the root of the problems was not knowing who knows what, who answers for what and who is doing what, together with the lack of informal conversation, the kind that reveals what people didn't even know they didn't know [@herbsleb2016, p. 3]. Items split between sites took about 2.5 times as long. But the route was indirect: what predicted the delay was the number of people involved, and work between sites involved more people [@herbsleb2016, p. 3-4]. One explanation the authors consider is that the item reaches the wrong person and has to be passed on. If you write "from that person" on the card after confirming it, you cut that journey out.

## Every wait has a rule for silence, written or not
What happens if the answer doesn't come? Hardly any plan says. Brazilian law does, and its answer helps you think about any organisation.

Law 9,784 of 1999 governs federal administrative procedure in Brazil. When an advisory body has to be heard, its opinion must come out within fifteen days, unless a special rule says otherwise or the need for more time is proven. And if it doesn't come? Article 42 separates two cases [@lei9784]:

| The opinion is required and... | If the time passes | Who answers for it |
|---|---|---|
| binding: the decision has to follow it | The process **stops** until it arrives | Whoever caused the delay |
| not binding: the decision may differ | The process **may go on** without it | Whoever failed to answer |

Article 43 deals with technical reports: if the body in charge misses the date, the report is requested from another with equivalent qualifications. In three sentences the law describes the three possible answers to silence: **stop, go on or change source**. And in none of them does silence come without a consequence for whoever kept silent.

There is a fourth, bolder answer: silence counts as a yes. Brazil's Economic Freedom Act of 2019 adopted tacit approval for certain requests about economic activity. Thiago Marrara, of the University of São Paulo, examines its requirements and its prohibitions, and recalls the other side: there are licences granted wrongly or only for show, for places with a fire risk or areas prone to disaster [@marrara2021, p. 229]. If silence approves, the mistake of whoever didn't look falls on whoever lives next door.

::: definicao The rule for silence, on the card
Write, with each request, what happens if the date passes: **we stop**, **we go on with this assumption**, **we ask someone else** or **we take it as approved**. The last only works when being wrong costs little and can be undone, and when whoever keeps silent was told that silence would count as a yes.
:::

For access to the register, which is health data, the rule can only be to stop. For the wording of the notice, it can be "we go on with the draft". This is a comparison of ideas, and not legal guidance: for a real case, consult your organisation's legal advisers. The same technique, applied to written decisions, is in [aula:assincrono].

Contract law even knows the loop. Article 476 of the Brazilian Civil Code says that, in a contract in which both sides have duties, neither can demand the other's part before doing its own [@cc2002]. It is fair, and it creates a perfect deadlock when both stand still, each pointing at what the other side owes. Careful contracts avoid this by writing down who starts. Your plan can do the same.

## Plan B is agreed with whoever will carry it out
The last column of the card says "if it doesn't come, we ask someone else". What is missing is to find out whether that someone else knows.

The council's test environment depends on Nelson. His queue moves slowly, and Bira, who wants to save the date, has an idea: "if it isn't out by Thursday, Celina from the maps team will set it up for us". He writes that in the plan and moves on. On Thursday, he rings Celina. She is finishing another delivery. Nelson, meanwhile, finds out from the plan that he is to be replaced.

Two capable people are annoyed for the same reason: **they were told afterwards**. Bira didn't mean to offend anyone. He thought that telling them earlier would put pressure on Nelson and bother Celina, over something that might never happen.

| Way out | In favour | Against |
|---|---|---|
| Wait for Nelson | No difficult conversation | The date now depends on a queue nobody controls |
| Switch to Celina now | The date is safer | Nelson loses the chance to answer, and the work leaves the person who knows the system |
| Keep Nelson, agree with Celina beforehand and set the day of the switch | Both possible answers already have a path | Celina sets aside hours she may not use |

Silvia chose the third and made two calls, in the order the author uses in practice: first the person who has the request, then the person who may take over.

*To Nelson:* "I know your queue is full. Can you do it by Thursday, or would you rather Celina set it up and you checked it? Either answer works for me. I only want to avoid finding out on Thursday."

*To Celina:* "I may need six hours of yours on Friday. I'll confirm by Thursday at noon. What would you have to put down? If it is something that can't wait, I'll look for another way out now."

One sentence opens a door for someone who is overloaded. The other asks the price before charging it. The card gained four fields: **who unblocks it, by when, what we do in the meantime, who takes over and has already said yes**. While it waits, the team tests the screens with made-up records, on a borrowed machine.

Your own generosity deserves some suspicion. Christopher Barnes and colleagues studied, in teams, what happens when somebody covers a colleague's share. It helps the person who receives it, at first. But those who cover start to neglect their own work, above all when the load had been evenly shared. And those who received a lot of cover did less in the following task [@barnes2008]. The article is called "Harmful help". We read the abstract, and we don't know whether the effect is the same between departments of a council. It is reason enough to give plan B an end: six hours, once, and the system goes back to Nelson.

**The price of the choice.** Nelson delivered on Thursday morning. Celina had turned down another request to keep those six hours free. Silvia rang to thank her, and told Celina's manager what the reserve had protected. Insurance that isn't used looks like waste to anyone who sees only the end of the story.

::: exercicio Two calls
A delivery of yours depends on a report from another department, and there is a second person who could write it. Write what you would say to each, in up to three sentences, and the four fields of the card. Then say in which case you would **not** have a stand-in.
:::
::: solucao
Silvia's words are a fair measure. Card: "Electrical report. Unblocks it: Otto, by the 8th. Meanwhile: we assemble whatever doesn't use power. Takes over: Rosa, who has agreed, if he can't do it by noon on the 8th." There is no stand-in when the act belongs to one person or one body by law, by contract or for safety, such as a compulsory opinion or access to health data. There, the way out is to take the request up or to move the date.

**Marking, from 0 to 5.** Speaks first to the person who has the request, and offers a dignified way out (1). Asks the stand-in what they would have to drop (1). The day of the switch is the same in both conversations (1). There is useful work during the wait (1). Recognises when a switch isn't allowed (1).
:::

**One step up.** A principal looks for the stand-in who appears in five plans at once without knowing it: five policies taken out on the same person are worth one. A director pays for the reserve in the open, with hours in the budget. When the reserve is a favour, whoever is kind finances everyone else's risk.

## Seven things you can do with a dependency
Discovery opens the choice. Managing is one of the options, and not always the best. The order of the list goes from the one that makes the problem disappear to the one that lives with it. The arrangement is the lesson's; several rows have their root in Malone and Crowston's table [@malone1994, p. 91].

| What to do | What it looks like at the council | What it costs |
|---|---|---|
| **Remove** | Open without checking the register, with people typing in their details | A poorer version; perhaps more typing mistakes |
| **Ask earlier** | Send all three requests today | A request that may need correcting |
| **Split** | Ask first for read-only access, which comes out faster | Two requests instead of one |
| **Assume** | Work with invented records | A day of swapping and the risk that the record is too clean |
| **Standardise** | An access form with everything the health department asks | Someone has to maintain it |
| **Agree a date and a rule for silence** | "By Thursday; if it doesn't come, we go on with the draft" | The difficult conversation happens now |
| **Track** | Ask every Tuesday | Time on both sides, every week |

Three of them deserve a comment. **Assume** is the one used most often without being said. Every team that "gets on with what it can" is assuming something about what hasn't arrived. The card improves when the assumption is written down, with the day it will be checked. **Standardise** pays off when the same request comes back: the first form costs an afternoon, and the next twenty save a round trip each. **Track** is the one that appears in the most meetings and the only one that changes nothing by itself. If a dependency has been tracked for a month, ask which of the other six has been tried.

## Twelve questions that make the hidden speak
"Can anyone see a dependency?" gets silence. Concrete questions get cards. These follow the families in Strode's thesis; the wording is the lesson's, and none has been tested as a research instrument.

| No. | Family | Question |
|---|---|---|
| 1 | Knowledge | Which word in this plan would two people explain differently? |
| 2 | Knowledge | Who has to say "it is good" at the end, and has that person already said what good is? |
| 3 | Knowledge | What can only one person here do, and when are they on holiday? |
| 4 | Knowledge | Has anyone tried this before? Where is the record? |
| 5 | Task | What has to be ready on the eve of the first day? And on the eve of the last? |
| 6 | Task | Which approval stands between "we have finished" and "people can use it"? |
| 7 | Task | Which step in the organisation has a calendar of its own, such as a monthly meeting or a payroll run? |
| 8 | Task | Who receives what we make, and what will they have to do next? |
| 9 | Resource | What do we use that another team uses too? |
| 10 | Resource | Which access, password, badge or key isn't yet in the hands of whoever will need it? |
| 11 | Resource | Which contract or licence runs out halfway through? |
| 12 | Resource | If the network goes down on opening day, who answers the phone? |

Question 5 yields more than the others. Thinking about the eve forces you to picture a scene, with a place, a time and people. Question 8 turns the arrow round: it finds who depends **on us** and doesn't know it yet. The department that will be surprised by our work is a hidden dependency from its own point of view.

## The wall ages quickly
A well-run workshop produces a list that is good **today**. Marcelo Cataldo and James Herbsleb measured, in two large projects, who needed to coordinate with whom each month, based on the parts of the system each person changed. In the first project, each engineer had on average 27.2 coordination needs a month, and 2.9 were new. In the second, 25.8, with 5.3 new [@cataldo2013, p. 353]. That is close to one in ten in one case and one in five in the other, every month.

And among the new ones that crossed the team's border, more than half were with someone the person had had no link with in the previous month: 52.6% and 56.7% [@cataldo2013, p. 354]. The list from the first week wouldn't have those names. These are two software projects, with an indirect measure, and your organisation will have other numbers. The shape of the result is what matters: the new dependency tends to come from where nobody was looking.

Hence a rhythm, proposed by this lesson. One workshop at the start, with everyone. Ten minutes a week with three questions: what do we now need that isn't on the wall? What is on the wall that we no longer need? Which date has changed? The second question is the most forgotten, and it is the one that stops the wall from turning into decoration.

## Smaller tasks, more arrows
A common piece of advice says to cut the work into small pieces. The Rio de Janeiro study shows a side effect. In the three cycles it examined there were 239 tasks and 257 dependencies: 96 for 100 tasks in the first, 77 for 69 in the second and 84 for 70 in the third [@simoes2019, p. 50-51]. The author observes that the smaller the tasks, the greater the tendency for links between them [@simoes2019, p. 53].

The possible maximum grows quickly. With $n$ items and no loop there is room for up to $n(n-1)/2$ arrows: 10 for 5 items, 45 for 10, 190 for 20. No real plan gets there, and the curve explains the feeling that chopped-up work "doesn't move". Cutting helps when the pieces become independent. When each piece needs the previous one, the cut has created a queue and made it look like progress. The test before splitting is: "could this piece be delivered if its neighbour were never finished?".

# quebre
## Breaking the loop means choosing what to trust without having it
Purchasing waits for legal, which waits for IT, which waits for purchasing. The theorem in the previous section says that no order exists. People who design complex products, such as cars and aircraft, live with loops like this and have given a name to what Silvia did. In a technique that draws dependencies in a matrix, the arrow you decide to ignore for now is called a **tear**. The tears you choose are exactly the assumptions that have to be made in order to start [@dsmweb].

That reading changes the question in the meeting. Instead of "whose fault is it?", ask "**which of these three answers can be assumed with the least harm?**". The technique's reference page admits that there is no optimal method for choosing, and suggests two criteria: tear as little as possible and keep the tear inside the smallest group of tasks [@dsmweb]. In a simple loop, one tear is enough. What remains is to know which.

| Who takes the step without waiting | What they assume | If it is wrong |
|---|---|---|
| IT describes | The function it needs, without knowing the brand | Adjusts one page; costs hours |
| Legal gives an opinion | That the description will follow a certain pattern | Redoes the opinion; may give one that doesn't stand |
| Purchasing buys | That the opinion will be favourable | Cancels the purchase; may be irregular |

IT was the right choice because its assumption is the cheapest to correct. Alphabetical order, goodwill and the rank of whoever is in the room don't enter the sum. Three precautions make the tear work: writing the assumption down, setting the day it will be checked and saying who pays for the correction.

```svg alt="Triangle between IT, legal and purchasing; the arrow from purchasing to IT is cut and has become a written assumption with a date" legenda="The solid arrows show the new order: who delivers to whom. The dashed arrow is the one that was cut. It hasn't disappeared: it has become an assumption with a date for checking."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="134" y="16" width="132" height="42" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="200" y="42" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">IT</text><rect x="256" y="150" width="132" height="42" rx="8" fill="#33202c" stroke="#f472b6" stroke-width="2"/><text x="322" y="176" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">legal</text><rect x="12" y="150" width="132" height="42" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="78" y="176" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">purchasing</text><path d="M236 62L310 142" stroke="#e6edf3" stroke-width="3" fill="none"/><path d="M312.7 144.9L298.7 140.1L309.0 130.6z" fill="#e6edf3"/><text x="284" y="96" font-size="15" fill="#e6edf3" text-anchor="start">description</text><path d="M252 171L154 171" stroke="#e6edf3" stroke-width="3" fill="none"/><path d="M150.0 171.0L163.0 164.0L163.0 178.0z" fill="#e6edf3"/><text x="203" y="160" font-size="15" fill="#e6edf3" text-anchor="middle">opinion</text><path d="M90 146L162 66" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 6" fill="none"/><path d="M164.7 63.0L161.2 77.4L150.8 68.0z" fill="#fb8b8b"/><path d="M104 88L146 124M146 88L104 124" stroke="#facc15" stroke-width="4" stroke-linecap="round"/><rect x="40" y="216" width="320" height="70" rx="8" fill="#2b2610" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="236" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">assumption:</text><text x="200" y="256" font-size="15" fill="#e6edf3" text-anchor="middle">“brand not known yet”</text><text x="200" y="276" font-size="15" fill="#b9c5d2" text-anchor="middle">check on the day of purchase</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M236 62L310 142L252 171L154 171"/></circle></svg>
```

Not every loop is a defect. Design and budget depend on each other in any house: the drawing needs the money, and the money needs the drawing. There the way forward is short rounds, in which each one improves the other. The difference between a conversation and a deadlock is in the movement. If each round brings new information, it is a conversation. If the three sentences are the same as last week's, it is a deadlock.

## "Under way" hid the loop for weeks
The report said "three departments under way, no delays". It didn't lie by its own rule: nobody had promised a date, so nobody was late. The defect is in the vocabulary. A board with "to do, under way, done" has no place for "waiting", and everything that waits is painted as work.

Add one state, with three compulsory pieces of information: **waiting for what, from whom, since when**. The third does the hardest work. "Waiting for legal" can be said for months without embarrassment. "Waiting for legal for 34 days" asks for a conversation. How to build the board is the subject of [aula:kanban].

## A national website whose owner had four answers
In October 2013 the United States government opened HealthCare.gov, the site where people would buy health insurance. On launch day and for some time afterwards, visitors found the site down or faulty. The health department's own inspectorate examined about 2.5 million documents and interviewed leaders, staff and contractors [@oig2016, p. 3]. The 2016 report can be read as a collection of cards that nobody wrote.

- **No owner.** When the interviewers asked who led the project, several people named posts that were vacant. When they asked which division led it, four different divisions came up [@oig2016, p. 10].
- **Knowledge that didn't arrive.** The companies started building while the agency was still making decisions about the rules. In late 2011 an official wrote that the team hadn't managed to show how important it was to settle the rules in time, so that the rest could be done [@oig2016, p. 15]. It is a perfect card: I need the rules, from whoever decides, before building. It arrived as a message and didn't change anyone's date.
- **A warning by the wrong route.** The main contractor warned in weekly reports, from February 2012, that the delay in the requirements was affecting the schedule. Later its managers said they should have gone to the leadership. They hadn't, out of respect for the chain of command [@oig2016, p. 19].
- **The test that depended on everything.** The full rehearsal, with the parts together, was never completed before the launch, because the pieces arrived too late. Test environments were missing too [@oig2016, p. 27].

The recovery worked on the same arrows. The report records that functions that depended on one another had no formal link before the launch, and that integrating them, with clear leadership, was central to the repair [@oig2016, p. 45]. The site improved a great deal in two months.

::: limite What this case allows us to conclude
It is a case study made after the outcome, by an oversight body, with chosen interviewees and documents found by keyword. The inspectorate itself records those limits [@oig2016, p. 3]. There were other causes at the same time: a court dispute over the law, changes of scope, faults in the software, a fixed date. The case shows **how** dependencies with no owner appear in a large project. It doesn't show how much of the failure came from them.
:::

## A university restaurant that missed its February date
The second case is smaller and closer to home. Between August 2021 and January 2022, Jardison Araújo followed one procurement at close range, for his master's degree at the University of Brasília: the kitchen staff for the restaurant at the Federal University of Acre. Classes would start in February. He measured the calendar days of each stage [@araujo2022, p. 79].

Three stages took almost everything: 49 days to put together the initial studies, 28 to collect prices and 55 on the draft contract. The others took a few days. In January the university gave up on that attempt, because there was no time left for the remaining phases, and renewed the previous contract [@araujo2022, p. 84].

Why 55 days on a draft, which consists of bringing together what was already written? According to the people doing the work, because the documents they received almost always had mistakes, and the file went back to the planning team for correction. It rarely arrived without a fault [@araujo2022, p. 84]. And the people writing the studies had never done it before: one came from teaching, another from nutrition.

Look at it with Malone and Crowston's three demands. The prerequisite was met: the document was delivered. So was the transfer: it arrived. What failed was **usability**. A schedule that only asks "delivered?" would show green, and the 55-day wait would look like slowness in the contracts department. The visible bottleneck was in one department, and the cause in the one before.

The hidden dependency was one of knowledge, the family Strode found most numerous: the team needed someone who had already written those documents, before starting to write them. Nobody put that on a card. It is a single case, and the intervention that the research designed with the teams was never evaluated, for lack of time.

## Ready to go home, waiting for a report
Medicine has measured this kind of wait for longer than project management has. A study in two teaching hospitals in Belo Horizonte, Brazil, examined 395 admissions and compared the day the person was already fit to leave with the day they left. In about 6 out of every 10, leaving was delayed, by a mean of 4.5 days in one hospital and 4.1 in the other [@silva2014].

The most common reason has the exact shape of a dependency: waiting for a test, or waiting for the report of a test already done. Discussing the case, the team's decision and the consultation with another specialty came next. The authors' conclusion is that the delays came mostly from the process, and that the teams and the management could improve them.

Two ideas are useful outside hospitals. The first is the way of measuring: record the day the work **could** have moved and the day it moved. The difference is the wait, separated from the effort, and no report of "hours worked" shows it. The second is that waiting for the test and waiting for the report are two queues, with different owners. Anyone who writes "waiting for test" for both doesn't know whom to talk to. And behind each of those days there is one person far from home and another without a bed: the wait is usually counted by those who organise the service, and paid for by those inside it.

## When the wait has a culprit, the wall lies
Federal roads in Brazil need a preliminary licence. Elivaldo de Santana, also at the University of Brasília, rebuilt the dates of eight cases concluded between 2009 and 2018. From opening the file to the licence, the mean was 1,227 days, with enormous variation [@santana2022, p. 52].

Who is late? The ready answer points to the environmental agency, and the dissertation shows that it did overrun in several stages: 116 days, on average, for a document that should come out in 60 [@santana2022, p. 52]. But the longest stage measured belongs to whoever wants to build, who took 536 days on average to prepare the impact study, within the two-year limit [@santana2022, p. 80]. And there are third parties. The heritage institute answered in 91 days, on average, when the rule gave 15. It looks like a culprit, until you read the reason in one of the cases: the form it was sent didn't contain the minimum needed for the analysis [@santana2022, p. 58-59].

Each party is right when it points at the next, and the loop closes. The lesson for the wall is practical. If a card serves to show who is in debt, people stop writing cards, or write cards that protect them. The Microsoft survey reminds us that behaviour that gets in the way is rarely ill will: it is usually a lack of capacity to respond [@begel2009]. Whoever takes a long time to answer almost always has six other people waiting. An honest card records the queue on both sides.

## Whoever is waited for gains power
There is a less innocent reason for a dependency to stay hidden: it serves someone. In the 1960s the French sociologist Michel Crozier suggested that power goes to whoever controls an uncertainty that affects others. A group at the University of Alberta turned the idea into a theory and tested it in small breweries and packaging factories. A department's power, for them, comes from the combination of three things: coping well with uncertainty, being hard to replace and being at the centre of what others need [@hickson1989].

Read the wall with that lens. The card that holds up the most also points to whoever has the most real power, at the top of the organisation chart or not. The only person who knows how to open access to the register didn't ask for that power. Even so, a standard form, a second trained person or automatic access reduce their importance, and they notice. Resistance that looks technical may be this.

Two attitudes help. The first is to say aloud what the person gains: fewer interruptions, holidays without a phone, time for the work that only they can do. The second is not to pretend that nothing changes. There is also abuse in the other direction, when the wall is drawn to prove that somebody can be dispensed with. If that is the use, people have good reasons to keep quiet, and the plan goes back to 12 days.

## The evidence links dependency to delay, and stops short of the cause
The most complete study we found is by Elvan Kula and colleagues, at the ING bank. First they asked: in the second round, 337 people from 241 teams rated 25 factors. Dependencies between tasks came second in perceived impact, behind the refinement of requirements [@kula2022, p. 3581]. Then they measured: in data from 185 teams, a model with 13 measures explained 67% of the variation in schedule deviation. The number of outgoing dependencies of each delivery was among the six most important, and more dependencies went with more delay [@kula2022, p. 3584].

Perception and records point the same way, which is rare and valuable. Four cautions:

1. **No proven cause.** The authors themselves write that they can't claim causal links [@kula2022, p. 3585]. Large deliveries have more dependencies and more delay, and size may lie behind part of the relationship, although the model includes it.
2. **Only the recorded ones.** The measure counts written dependencies. Hidden ones, which are the subject of this lesson, are left out by construction.
3. **One company.** A large bank, with agile teams in tribes.
4. **Fit to the data.** The 67% describes what has already happened. Predicting future deliveries is usually harder.

One detail of the same research supports Silvia's practice. The people who answered said that good refinement should reveal the dependencies before starting [@kula2022, p. 3582]. It is the opinion of those who do the work, and it agrees with the Rio de Janeiro dissertation and with the case in Acre.

## Does separating the teams put an end to dependencies?
::: debate Remove or coordinate
**On one side**, the tradition of modularity: cut the system and the organisation into parts that hardly touch, and coordination disappears. If a team can deliver alone, there is no card to write.

**On the other**, Cataldo and Herbsleb answer with data. Dividing into modules starts from a still picture of the work, and dependencies change. In their two projects, the fit between the division of teams and the real needs **fell** over time [@cataldo2013, p. 355]. When that fit existed, tasks moved faster, but the effect of each measure, taken alone, was small; people's experience weighed more [@cataldo2013, p. 352].

**Who is right?** Both, over different periods. For dependencies that repeat every month, it is worth changing the division. For those that come up once, changing the division costs more than a conversation. Separation is expensive to do and expensive to undo, and [aula:conway] deals with it.
:::

## When the card workshop isn't worth it
- **One person's work, over a few days, with everything in hand.** A mental list will do.
- **Exploration.** If nobody knows yet what will be done, the dependencies you write will belong to an imaginary project. Make a small version first and see what it asks for.
- **A dependency that repeats every week.** Writing the same card forty times is a symptom. Repair the relationship or the form.
- **Nobody with the power to decide.** A wall full of cards, with no one who can change a priority, teaches people that speaking up is useless. First secure the presence of whoever decides, even for half an hour.

# agora
## Exercises, from the notebook to the panel
::: exercicio 1. The last day to ask
A library opens a new room on day 30. It needs: the permit on day 28, which takes 20 days; the shelves on day 25, which take 12; the poster on day 29, which takes 4; and the book list on day 20, which takes 6. Today is day 10, and nothing has been requested. Put the requests in order and say which are already late.
:::
::: solucao
The last day to ask is the day the thing will be used minus the time it takes.

| Request | Sum | Last day |
|---|---|---|
| Permit | $28 - 20$ | 8 |
| Shelves | $25 - 12$ | 13 |
| Book list | $20 - 6$ | 14 |
| Poster | $29 - 4$ | 25 |

The permit should have gone out on day 8. Asking today, it arrives on day 30, which is $10 + 20 - 28 = 2$ days after the day it was needed. The shelves have 3 days to spare. The book list is the first to be used and the third to be requested: the order of use misleads. The next step isn't to rush the poster. It is to ask today, at the permit office, whether a partial review exists or whether the room can open in part.
:::

::: exercicio 2. How many are missing?
Two people list, separately, the dependencies of an event. Ana writes 10 and Davi, 9. Five appear on both. (a) How many different ones are there? (b) What is the estimate of the total? (c) Davi says afterwards that he had read Ana's list before writing his own. What happens to the estimate?
:::
::: solucao
(a) $10 + 9 - 5 = 14$. (b) $10 \times 9 / 5 = 18$; about 4 would be missing. (c) The sum assumes that the two nets were cast without any agreement. If Davi read Ana's list, he repeated items by copying, and $m$ came out larger than it would have been. With a larger $m$, the estimate falls. The true number is probably above 18, and the right reading is "more than 4 are missing, and we don't know how many". Redo it with a third person who hasn't seen either list.
:::

::: exercicio 3. Find the order or find the loop
An evening course needs: publicity, which waits for the timetable; the timetable, which waits for the room; the room, which waits for the number of people enrolled; enrolment, which waits for publicity; and the certificate, which waits for the timetable. Apply the card game. Is there an order? If not, propose the tear and defend your choice.
:::
::: solucao
No card is free, so there is a loop. Walking backwards: publicity waits for the timetable, which waits for the room, which waits for enrolment, which waits for publicity. The certificate isn't part of it; it hangs from the timetable.

Candidates for the tear: assume the number enrolled and book a room for 30; assume the timetable and announce "evenings, times to be confirmed"; announce without a timetable and collect interest. The first is usually the cheapest. If 45 come, you change rooms or open a second group, and only the course notices. In the second, a wrong timetable makes people drop out after they have made arrangements. The answer is judged by its justification: what is assumed, when it is checked and who pays for the correction.

The order after the tear: room, timetable, publicity and certificate, enrolment. The real number enrolled checks the assumption.
:::

::: exercicio 4. Four waits
A launch depends on four simultaneous answers, with no influence between them. The chances of each arriving on time are 90%, 90%, 80% and 60%. (a) What is the chance that all arrive? (b) You can raise one of them to 95%. Which do you choose? (c) One of the 90% ones can be removed, with a simpler version. Compare. (d) Show that the answer to (b) holds in general.
:::
::: solucao
(a) $0.9 \times 0.9 \times 0.8 \times 0.6 = 0.3888$, about 39%.

(b) Raising the 60% one to 95% gives $0.9 \times 0.9 \times 0.8 \times 0.95 = 0.6156$. Raising the 80% one gives $0.4617$. Raising one of the 90% ones gives $0.4104$. Choose the 60% one.

(c) Removing a 90% one is the same as raising it to 100%: $0.9 \times 0.8 \times 0.6 = 0.432$. That is less than improving the worst. Removing the 60% one would be the best option of all: $0.648$.

(d) Let $P$ be the product of all the chances. Replacing $p_i$ with $c$, where $c$ is larger than all of them, gives $P \cdot c / p_i$. As $P$ and $c$ don't depend on $i$, the largest result comes from the smallest $p_i$. The sum assumes that improving any of them costs the same. If raising the 60% one to 95% costs a month, and the 80% one a phone call, the comparison has to include the price.
:::

## A qualifying question with more than one defensible answer
::: exercicio 5. The school enrolment portal
A fictional education department will open an enrolment portal in 60 days. The date has been announced. The workshop produced 14 cards. You receive these facts, all invented:

- The list of places depends on 40 schools. So far, 25 have answered. Last year, the last 5 took 35 days.
- The legal department asks to see the final wording before approving it. Communications only writes the final wording after legal approval.
- The system that identifies families belongs to another body. The contact says: "it usually takes two weeks". The record of the last six requests shows 12, 15, 21, 30, 44 and 58 days.
- A coordinator tells you, in private, that the report to the head of department says "all on schedule" because nobody wanted to be the first to say otherwise.
- Three people listed dependencies separately: 9, 7 and 6 items; only 2 appear on all three lists.

Write one page for the head of department with: what is at risk, what to decide this week, what to assume and what isn't known. Say also what you would do with the coordinator's warning.
:::
::: solucao
**What the facts support.** Identification is the most dangerous dependency. The contact says 14 days, and only one of the six requests came in below that. Half are within 25.5 days, midway between 21 and 30, and one of the six almost used up the 60. Whoever quotes "two weeks" is repeating the best case. The schools come next: if the last ones repeat the 35 days, the list closes with 25 to spare, provided the reminders start today. The wording is a loop, and not a delay. The three lists overlap little, and there is a lot still to discover.

**Defensible decisions.**
1. *Ask for the identification today and prepare a route without it.* Families send in the document, and checking is done later. It costs manual work and protects the date. It is the most robust option.
2. *Open in waves.* On day 60, the schools that have already answered open. It is honest and creates inequality between neighbourhoods: say which are left for later and why.
3. *Change the date now.* Defensible if checking by hand is impossible at that volume. Changing with 60 days' notice costs far less than with 5.

**The tear.** Communications writes a complete text, marked as a draft. Legal gives its opinion on that. The assumption is that the changes will be of words, and not of rules; it is checked in a week.

**The warning.** Don't quote the coordinator or say that "someone mentioned it". Take the facts that stand without her, such as the six durations and the 15 schools, and propose that the report gain the state "waiting, for whom, since when". Treat the silence as information about the environment, and not as a fault in the people. The subject continues in [aula:segpsico].

**Marking criteria.** (i) Uses the six numbers instead of the contact's sentence: 20%. (ii) Recognises the loop and proposes a tear with an assumption, a date and someone responsible: 20%. (iii) Presents at least two options with what each one costs and to whom: 25%. (iv) Says what isn't known, including that the lists suggest dependencies still to be found: 15%. (v) Protects the source of the warning and deals with the cause: 20%. **Marks are lost** by choosing a date without stating the condition, by blaming the schools and by promising to track everything weekly without changing any decision.
:::

## The register that fits on one sheet
This is the model filled in for the vaccine case, on day one. Copy the columns and change the rest.

| I need | From whom / who looks after it | It will do if | Last day to ask | If it doesn't come |
|---|---|---|---|---|
| Access to the register | Health department / Silvia | I can save and delete a test booking | today | We stop: it is health data |
| Test environment | Nelson / Silvia | Three people can log in at the same time | today | We start on a borrowed machine |
| Wording of the notice | Tais / Silvia | Someone from a clinic reads and understands it | day 10 | We use the draft |
| Publication date | IT / Silvia | It is in their calendar | day 6 | We open the following week |

The row for the wording shows why the last day matters. On the sheet in the first pass, all three items blocked the start. Talking it over, the team noticed that the notice will only be read at the end of the work, and it stopped being a blocker. Asking for everything on day one is still a good starting rule, because it costs little and brings questions out early. The column of last days says what to do when you can't ask for everything.

The sheet works with four habits: one row per wait, one name on each side, the date written before the reminder and ten minutes a week. If it goes past twenty rows, the problem may not be one of record keeping. Look at how the work is divided.

## A small study you can do
**Question.** Does writing in silence before talking reveal more dependencies than starting with a conversation?

**Method.** Choose at least 12 similar pieces of work about to start, in different teams. Draw lots so that half use each format, with the same total time: 10 minutes of writing and 20 of conversation, or 30 of conversation with someone taking notes. Record the dependencies found. At the end of each piece of work, a person who doesn't know which format was used lists the ones that caused waiting.

**Main measure.** The share of the dependencies that caused waiting that were already on the day-one list. Counting only the length of the list would reward writing nonsense.

**Threats to validity.** Teams that know each other well find more in any format: note how long they have worked together. Whoever runs the session is rooting for one side: use a written script. With 12 pieces of work, only a large effect shows up; present the difference with its uncertainty and don't declare a winner from one case. A result with no difference is useful too: it would say that a well-run conversation does the job.

**Ethics.** Count waits, and not slow people. Agree with the teams beforehand who will see what, and delete the names when you finish.

# lembrar
## What is firm and what is a bet
| Statement | Standing |
|---|---|
| A possible order exists only when there is no loop | Proved in this lesson |
| Simultaneous, independent waits cost the longest of them, and not the sum | Proved, if each one lasts as expected |
| The mean of the longest wait exceeds the largest of the means | Proved, with or without influence between them |
| More recorded dependencies go with more delay | Measured in one large bank; no proof of cause |
| Most dependencies are about knowledge | Suggested by four projects, in a qualitative reading |
| People talk more about what everyone already knows | Meta-analysis of experiments; applied here by inference |
| Writing alone before meeting reveals more dependencies | Plausible; we found no direct test in this search |
| The card workshop shortens projects | A reasonable bet; we found no study comparing with and without |

The last row deserves honesty. The first pass shows a workshop that swaps 26 days for 19, in a case invented to teach the sum. The gain from asking in parallel is arithmetic. The gain from holding the workshop depends on there being something hidden and on someone changing a decision because of it.

## What is still open
::: aberto Which dependencies deserve attention
Kula and colleagues call for research on the types of dependency and on ways to make visible the ones that most affect the deadline [@kula2022, p. 3587]. Counting arrows treats them all as equal.
**How to investigate:** classify the dependencies of a set of deliveries by Strode's families and compare the delay of each family. **Threat:** whoever classifies after the outcome tends to see more dependency in what was late. Classify before, without knowing the result.
:::

::: aberto How to find the ones nobody declares
Choetkiertikul and colleagues inferred links by person, by part of the system and by similar text, and they recognise that the list doesn't exhaust the real dependencies [@choetkiertikul2015, p. 10]. **How to investigate:** compare the inferred links with those the team confirms in interviews. **Threat:** the team confirms what looks plausible. Mix false links into the list, without saying where, and count how many are accepted. **Ethics:** inferring who depends on whom from messages means watching people. Ask for consent and publish only the total.
:::

::: aberto How much of the list is missing
The estimate from two independent lists has been studied for defects in documents, and not for dependencies. The authors of that evaluation show that it underestimates, and more so with few people [@briand2000, p. 1]. **How to investigate:** apply it to twenty projects on day one and count, on the last day, how many dependencies appeared later. **Threat:** dependencies are born during the project, and the sum assumes a closed lake. Separate those that already existed on the day of the workshop.
:::

## What would change this lesson's conclusion
If a study that assigned teams by lot showed that those who hold the workshop deliver in the same time as those who don't, the recommendation would shrink to "ask early for what you already know". If it showed that most delays come from dependencies nobody could have foreseen, the effort should go into reacting quickly, and not into listing. And if the wall were used to punish, the effect could be worse than having no wall.

## Take this to work on Monday
One sentence for each moment:

- **When someone asks for a deadline:** "it is 12 days of work, counted from the day we have this, this and this".
- **When someone says they are waiting:** "for what, from whom, since when, and what do we do if it doesn't come?".
- **When three departments wait for one another:** "who can take a step by assuming something that is cheap to correct?".
- **When a dependency is discovered:** "thank you for telling us. What can we decide now that we couldn't yesterday?".

The fourth is the most important. The date was already that one. What the person brought was time to choose.
