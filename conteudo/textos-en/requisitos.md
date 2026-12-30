# ideia
## The written sentence is the smallest part of a requirement
"The account is opened in one working day." In the first pass, that sentence was given a number, R1, and a few links. Now look at what changes when Helena asks to count from the first submission. The sentence stays identical. What changed was the meaning of "one day", and with it the work of two teams and the figure leadership publishes.

A requirement, then, has more parts than its text. In this lesson it is a set of five, and change can come in through any of them.

::: definicao Living requirement
A requirement is made of a **statement** (what must be true), a **criterion** (how it is checked), a **dated version** (since when this has been the meaning), an **authority** (who may change it) and its **links** (what was built and tested because of it). It is alive for as long as somebody answers for the five parts.
:::

The definition is the lesson's own. It serves to find what is missing. R2, "the rule used is recorded", had a statement and a link to a design. It lacked a criterion, which is why nobody noticed the missing test: no sentence said how it is checked.

With the five parts in view, "the requirement changed" stops being a single piece of news.

| what changed | example at Alameda | who needs to know first |
|---|---|---|
| statement | one working day becomes two | whoever made the promise and whoever receives it |
| criterion | counting starts at the first submission | whoever measures and whoever publishes |
| authority | the rule now belongs to risk | whoever used to approve it |
| link | the clock became a separate service | whoever tests |
| situation | R1 no longer holds | everyone still building because of it |

The second row is the most treacherous. It does not alter a word of the text, and it changes every figure that comes out of it.

## What TOGAF puts at the centre of the cycle
In the drawing of the ADM, requirements management sits in the middle, linked to every phase. The standard's public part on concepts describes it in one line: it handles the architecture requirements throughout the whole cycle [@togaf10, section 3.4]. The detailed steps are in another volume, which was not read for this lesson.

There is a second mention, more useful than it looks. Among the drawers of the architecture repository there is one for requirements alone, with the view of those that were **authorised** and agreed with the architecture forum [@togaf10, section 3.11]. The adjective carries a political idea: a request and a requirement are different things, and what separates them is an authorisation.

From that comes a sequence of situations, put together by the lesson:

1. **Request.** Somebody wants something. It does not bind anyone yet.
2. **Authorised.** Whoever has the authority said yes, with a criterion for checking.
3. **Being changed.** A new version is under analysis. The old one still holds.
4. **Met.** There is proof, and somebody signed.
5. **Withdrawn.** It no longer holds, with a date and a reason.

Helena's sentence in the corridor is a request. If someone on the team hears it and starts to alter the clock, the bank will have a requirement nobody authorised. If Iara treats it as corridor noise, she will have lost a legitimate request from the person who sponsors the work. The number, the date and the situation exist so that neither of those things happens in silence.

## Goal, requirement and decision get mixed up even in expert hands
Wilco Engelsman and Roel Wieringa tested a language that linked business goals to parts of the architecture. In the first case, the architects of an organisation of 3,000 people made good use of the ideas of stakeholder, goal and decomposition. Not of requirement. They wrote down as requirements things that were goals, such as improving the use of marketing techniques [@engelsman2012, p. 314]. The pair ended up removing the distinction from the language: a requirement became a goal **assigned to a part** of the architecture [@engelsman2012, p. 316].

These are two cases, and one of the authors had created the language being assessed. Even so, the solution is a good one to use in a meeting. Faced with a sentence on the list, ask: *which part answers for this?*

- "Open accounts faster" points to no part. It is a goal.
- "The clock counts from the first submission" points to a part and can be checked. It is a requirement.
- "We will use the central bank's calendar to know what a working day is" is a decision. It meets the requirement and could be different. Its place is a record, as in [aula:adr].

Mixing the three makes change dearer. If the choice of calendar is written as a requirement, changing it will need the sponsor's signature. If the promise to the customer is written as a technical decision, the team will feel free to alter it.

## A requirement is also a place of power
A whole tradition in the field treats requirements as something to **discover**: they are out there, and the work is to ask well. Another tradition has long disagreed. In 1998, Stephen Andriole wrote that managing requirements is a political process, and not a technical one. It serves to control expectations and to spread or concentrate the blame for whatever goes wrong [@andriole1998]. It is an opinion piece of three pages, and only its abstract was read here.

Alastair Milne and Neil Maiden gave the idea a shape. For them, power is a relationship, and not a possession. It works in three ways: winning an open dispute, deciding **what gets on the agenda** and shaping what people think it normal to want [@milne2011]. The second way has a well-known origin. In 1962, Peter Bachrach and Morton Baratz showed that anyone who studies only the decisions taken fails to see those that were kept from appearing. Creating or reinforcing barriers so that a conflict does not come into public view is also an exercise of power [@bachrach1962, section III].

Apply the three to Iara's sheet.

| way | how it appears in requirements | sign on the sheet |
|---|---|---|
| winning the dispute | two areas want opposite things, and one gets its way | a new version with a signature |
| controlling the agenda | one area's request "has not been analysed yet" for four months | stalled requests, with no answer and no owner |
| shaping what is normal | nobody asks how long the person waits while gathering documents | none. The subject does not appear |

The third row is the hardest, because a sheet only shows what somebody wrote. In the first pass, the wait before the complete request lasted three days, and no requirement mentioned it. Nobody hid it on purpose. The way of measuring had come ready-made, and whoever measures from the complete request does not see what happens before it.

Milne and Maiden add a discomfort for anyone who does architecture: the person who analyses requirements tends to imagine herself neutral, outside the dispute. She answers to somebody, and the size of her work was set by somebody [@milne2011]. Iara was hired by Helena's area. When she says "it is only an impact analysis", operations hears "Helena's area is measuring our work". The sheet does not settle this. What helps is to make the rule visible: every request gets the same analysis, including those of whoever pays the architect's salary.

## What belongs to the neighbouring lessons
- **The link between task, code and test.** The fine path, from the need to the line of code, belongs to [aula:rastrearmudanca]. The studies on how much traceability helps are there too. Here the subject is the requirement that changes and who decides about it.
- **Writing a good criterion.** Scenarios with numbers are in [aula:atributos].
- **The first promise.** How to negotiate scope and clock before signing belongs to [aula:fasea].
- **Checking what was built.** Verification and acceptance with evidence belong to [aula:faseg].
- **Deciding between an adjustment and a new cycle.** That is the question in [aula:faseh]. Many changes of requirement set it off.
- **Keeping the versions and finding the one that held on the day.** That is the theme of the next lesson, [aula:repositorio].

# imagine
## What the door teaches and what it hides
The joiner is right to follow the path. The new measurement comes in at one end, and drawing, cut and trial are reviewed in order. She is right too in her doubt about the hinge: she can only answer if she wrote down where each part came from.

The image hides three things.

**The moment.** Before the cut, changing from 80 to 90 costs a pencil line. Afterwards, it costs a sheet of wood. There is a day like that in the life of a requirement, and it is hardly ever announced. It is worth asking out loud: *from when does this stop being pencil?*

**Who rang.** The joiner deals with one person. At the bank, whoever rings to change the measurement may not be the one who lives in the house, nor the one who pays, nor the one who will go through the door in a wheelchair. All three have reason to call, and only one can authorise.

**The version of the measurement.** If the customer rings and the apprentice writes 90 on a slip of paper, the slip with 80 stays on the bench. Both are true, each on its own day. The door comes out wrong when two hands work from different slips, and nobody got the sum wrong. That is the failure the first pass showed with the channel and the dashboard.

# preveja
## "How much do requirements change?" has three right answers
The question on the sheet was about four items. Before it comes another, which turns up at the start of every project: how much is this going to change? Two detailed studies answer, and at first sight they contradict each other.

Nurie Nurmuliani, Didar Zowghi and a colleague followed one release of a product for 16 months. There were 78 change requests, of which 42 altered requirements. The average rate was 6%, which the team thought tolerable, with a peak of 16.85% in May, when the reviews of the text were finishing [@nurmuliani2004, p. 32-33].

Sharon McGee and Des Greer followed a system for a public body, also for 16 months. They recorded 282 changes to 240 requirements. **Only 40 requirements reached the end without any** [@mcgee2012, p. 142, 146]. Work on the changes came to 2,405.5 days, out of a total of 4,222: 57%.

Six per cent in one, 83% in the other. The projects are different, and so is the sum. The first divides the changes in a period by all the requirements in that period and takes an average. The second looks at the whole project and asks how many requirements were touched at least once.

::: exemplo One project, three measures
Twenty requirements, ten months. One of them changes every month, and the other 19 stay still. The monthly average is 1 in 20, or 5%. Over the whole project there were 10 changes for 20 requirements, 50%. And 1 requirement in 20 was touched, 5% again, for a different reason. Now suppose each change falls on a different requirement. The first two measures do not move. The third goes to 50%.
:::

The third measure separates two situations that call for opposite reactions. Ten changes in the same place say that **that** promise was never understood, and the way out is to stop and talk. Ten scattered changes say that the whole subject is still being learned, and the way out is to deliver in smaller pieces. Whoever takes only "we had ten changes" to leadership hides the difference.

## Where change costs most, and who asks for it
Intuition tends to blame the customer who cannot decide. The data of McGee and Greer show a less comfortable picture. They separated the changes by origin.

| origin | changes | days of work, in total | median cost |
|---|---|---|---|
| the organisation changed | 27 | 702 | the highest |
| the vision of the product changed | 24 | 436 | the second |
| the requirement was badly specified | 182 | 1,156.5 | lower |
| the technical solution changed | 36 | 81 | the lowest |

The totals come from the authors' table [@mcgee2012, p. 143, 145]. Read with care: the changes that came from the organisation were few, dear and valuable. Those born of specification were many, cheap one by one, and added up to nearly half the days. Half of all the changes had very low value for the customer [@mcgee2012, p. 144].

One figure alters the conversation about blame. When a change involved a single group, the median cost was 2 days. With two groups, 4. With three or more, 10 [@mcgee2012, p. 145]. The study does not prove that the extra people cause the cost; large changes naturally draw more people in. It is a warning all the same: **the number of signatures needed is already a rough estimate of the size.**

And one more prediction that fails. Ask a team which requirements will change most, and it will point to the complicated ones and the new ones. In that project, complexity and novelty predicted nothing consistently. What went with change was **dependency**, meaning how many others the requirement was linked to, with a correlation of 0.587 [@mcgee2012, p. 147]. It is one project, measured by those who worked on it. The clue agrees with Iara's sheet: requirements with more links deserve more care before signing, because they will change more and drag more along.

## Crossing it off the list does not take it out of the mind
Helena cancels a requirement. Somebody writes "do not do" beside it and leaves the row on the sheet, as a memory aid. It looks harmless.

Lucas Gren and Richard Berntsson Svensson set up six experiments on this. One group estimated four requirements. Another estimated five. The third received the same five, with a note that the last one should **not** be done. The third group had the same work as the first. Among the classes of students, the average of the first was 4.4 weeks, that of the second 5.9 and that of the third 9.4 [@gren2021, p. 19-20]. The cancelled requirement weighed more than a real one.

With experienced people the effect appeared and was smaller. The authors sum it up: the excess was around twice the proportion of obsolete items, with a wide margin of uncertainty [@gren2021, p. 1]. [aula:impactoesforco] uses the same study to talk about scores.

The result seems to contradict the advice of the first pass, to keep version 1. It does not, but it forces us to be more precise. The old version has to exist, and it has to be **somewhere else** when estimating. Whoever works out the impact receives the list of what holds. Whoever investigates the past opens the history.

# rodar
## What impact analysis can see
Iara follows the links with her finger: R1, then D1 and D2, then T1 and T2. Write that as a rule. Call the **reach** of a requirement everything you get to by walking along the links, one step after another.

::: definicao Reach and omission
The **recorded reach** of a requirement is the set of items you get to along the links on the sheet. The **real reach** is the set of items that need review when it changes. An **omission** is an item in the real reach that is not in the recorded one.
:::

::: teorema One lost link hides everything that came after it
Suppose each item has only one path to the requirement. If the link that leads to an item was not recorded, that item and everything that depends on it vanish from the recorded reach.
:::

::: demonstracao
An item is in the recorded reach when there is a fully recorded path from the requirement to it. If the path is unique and one of its links is missing, no complete path exists for whatever comes after that link. So none of those items is reached.
:::

The practical consequence lies in the order in which a sheet is checked. The link from R1 to D1 holds up two items, D1 and T1. The link from D1 to T1 holds up one. **Start checking from the links closest to the requirement.** A mistake there costs more.

What does a little carelessness cost? Suppose each link was recorded with the same chance, with none influencing another. D1 is found with chance $p$, and T1 only with $p \times p$, because it depends on both. Adding the two branches, the expected number of items found is $2p + 2p^2$, and the chance of finding all four is $p^4$.

| links recorded | items found, out of 4 | chance of finding all |
|---|---|---|
| 100% | 4.0 | 100% |
| 95% | 3.7 | 81% |
| 90% | 3.4 | 66% |
| 80% | 2.9 | 41% |

A sheet with 90% of its links right looks excellent. In one change out of three, it leaves something behind. The model is optimistic on one point: in real life the failures come together, because the same rushed week produces several. It is pessimistic on another: somebody may remember what the sheet forgot. [aula:rastrearmudanca] works it out for a long chain.

```svg alt="R1 at the top linked to D1 and then T1; the link from R1 to D2 is dashed in red, and D2 and T2 appear faded" legenda="One unrecorded link, close to the requirement, hides two items. The link from D2 to T2 is correct and helps nobody."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M110 66L110.0 89.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M110 98L105.0 89.0L115.0 89.0z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M110 66L110 98"/></circle><path d="M110 146L110.0 169.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M110 178L105.0 169.0L115.0 169.0z" fill="#a9bdd3"/><path d="M290 66L290.0 89.0" stroke="#fb8b8b" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><path d="M290 98L285.0 89.0L295.0 89.0z" fill="#fb8b8b"/><path d="M290 146L290.0 169.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M290 178L285.0 169.0L295.0 169.0z" fill="#a9bdd3"/><rect x="40" y="18" width="320" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200.0" y="47.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">R1, version 1</text><rect x="40" y="98" width="140" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="110.0" y="127.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">D1 clock</text><rect x="220" y="98" width="140" height="48" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><text x="290.0" y="127.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">D2 status</text><rect x="40" y="178" width="140" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="110.0" y="207.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">T1 holiday</text><rect x="220" y="178" width="140" height="48" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><text x="290.0" y="207.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">T2 delay</text><text x="302" y="88" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">missing</text><text x="110" y="254" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">show in the analysis</text><text x="290" y="254" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">both vanish</text></svg>
```

## Change does not stop where the sheet ends
The sheet shows the links between a requirement and the parts. The links between requirements are missing. Changing R1 to count from the first submission touches a service agreement that assumes one day, another area's dashboard and perhaps R2, because the recorded rule now has to include the date of the first submission.

Engineering has measured this contagion on a large scale. Monica Giffin and colleagues examined 41,500 change requests made over eight years of designing a sensor system. Only 48.2% of the proposed requests were in fact carried out. The areas of the system had different temperaments: some absorbed changes, others **multiplied** them. The peak of activity came late, driven by rework discovered during integration and testing [@giffin2009].

Only the abstract was read, and it is one project. It brings two ready questions for the sheet. The first: which part of ours multiplies? At Alameda, the candidate is the clock, because customer service, dashboard, notices and reports all count from it. The second: how many of our requests were **not** done? If more than half the requests in a real project die on the way, a sheet on which every request was accepted tells an incomplete story. The refused ones are somewhere, perhaps in the memory of whoever heard the no.

## During the changeover, the published figure measures the changeover
Go back to the mistake of the first pass: the channel on version 2 and the dashboard on version 1. Now suppose nobody made a mistake. The bank changed the definition bit by bit, one branch at a time, as usually happens. The dashboard shows the average of them all.

Under version 1, the average time is 1 day. Under version 2, it starts at 4. While the changeover advances, the team also improves the service for real, helping people to complete the request. The figures are invented.

| month | requests already counted under version 2 | real time under version 2 | figure on the dashboard |
|---|---|---|---|
| March | 0% | 4.0 | 1.0 |
| April | 25% | 3.7 | 1.7 |
| May | 60% | 3.3 | 2.4 |
| June | 100% | 3.0 | 3.0 |

People's wait fell by a whole day. The dashboard tripled. Anyone who looks only at the last column will demand explanations from the team that has done good work.

The sum on each row is a blend: in May, $0.40 \times 1 + 0.60 \times 3.3 = 2.38$. The blend depends on two things, the service and the fraction already changed. With a single figure, they cannot be separated.

```svg alt="Two lines from March to June: the real wait falls from 4 to 3 days; the dashboard figure rises from 1 to 3. They meet in June" legenda="Invented figures. While the definition is changed bit by bit, the dashed line rises because of the change, and the solid one falls because of the work."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M44 40V220H380" fill="none" stroke="#64748b" stroke-width="1.5"/><text x="34" y="183" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><path d="M44 178H380" stroke="#334155" stroke-width="1"/><text x="34" y="141" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><path d="M44 136H380" stroke="#334155" stroke-width="1"/><text x="34" y="99" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><path d="M44 94H380" stroke="#334155" stroke-width="1"/><text x="34" y="57" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><path d="M44 52H380" stroke="#334155" stroke-width="1"/><path d="M70 52 L160 65 L250 81 L340 94" fill="none" stroke="#34d399" stroke-width="3.5"/><circle cx="70" cy="52" r="5" fill="#34d399"/><circle cx="160" cy="65" r="5" fill="#34d399"/><circle cx="250" cy="81" r="5" fill="#34d399"/><circle cx="340" cy="94" r="5" fill="#34d399"/><path d="M70 178 L160 149 L250 119 L340 94" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="8 5"/><circle cx="70" cy="178" r="5" fill="#facc15"/><circle cx="160" cy="149" r="5" fill="#facc15"/><circle cx="250" cy="119" r="5" fill="#facc15"/><circle cx="340" cy="94" r="5" fill="#facc15"/><text x="70" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">Mar</text><text x="160" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">Apr</text><text x="250" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">May</text><text x="340" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">Jun</text><text x="72" y="36" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">real wait, in days</text><text x="116" y="196" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">figure on the dashboard</text></svg>
```

There are two honest ways out. **Change everything on one date**, and draw a line on the chart on that day. Or **publish both series** for the length of the changeover, each with its version in the title. The second costs more and allows the past to be worked out again: if the old requests keep the date of the first submission, you can tell what version 2 would have been in March. Without that data there is no old series to compare with, and the bank has to say so.

The problem is not one for beginners. In clinical trials, the rule of the study changes midway and has to be approved again in each place. Kenneth Getz and colleagues gathered data on 950 protocols and 2,188 changes. Between the first and the last approval of the same change, the sites worked with **different versions for 215 days**, on average, with a median of 140 [@getz2023, p. 11]. These are companies whose living is following a protocol. On average, not even they change everything on the same day.

## The request nobody makes because asking costs
Now imagine that the clock was built by a contracted company. Changing R1 is worth 100 to the bank, in some unit of money. The work costs the company 40. The joint gain is 60, and the change ought to happen.

Before the signature, three companies would compete for the service, and the price would settle near 40. Afterwards, only one can do it. The price will be decided in conversation, somewhere between 40 and 100. Up to here, it is a quarrel about who keeps the gain. The friction is missing: legal opinions, meetings, a contract amendment, weeks of waiting. Call that cost, added up over both sides, $k$.

::: lema Friction kills small, good changes
Let $v$ be the value of the change, $c$ the cost of making it and $k$ the cost of agreeing on it. If both parties accept only what does not leave them worse off, the change happens when $v \ge c + k$. Every change with a value between $c$ and $c + k$ would create wealth and does not happen.
:::

::: demonstracao
What there is to share is $v - c - k$. If that is negative, any price leaves at least one of the parties worse off than if nothing had changed, and that party refuses. If it is zero or positive, there is a price that suits both. Between $c$ and $c+k$, the gain before friction, $v - c$, is positive, and after it, negative.
:::

With $c = 40$ and $k = 25$, an improvement worth 60 stays out. Nobody turned it down in a meeting. It never even became a request, because whoever imagined it already knew it was not worth the trouble. Added up, those absences appear in no report.

Friction has been measured on roads. Patrick Bajari, Stephanie Houghton and Steven Tadelis studied paving contracts that had to be renegotiated after they were signed. The cost of adaptation came to between **7.5% and 14% of the winning bid**, well above the profit margin attributed to private information and market power [@bajari2014]. It is an estimate from a model, for one type of work, and only the abstract was read. It suggests where to look: many people negotiate hard over the price of what is in the contract and forget to negotiate **how the contract is changed**.

Inside a company there is a $k$ as well. It is paid in forms, committees and small humiliations. When an area stops asking, the peace may be no more than that.

From this comes a choice that looks legal and is architectural. In a model of building contracts, Bajari and Tadelis showed that the buyer pays to detail the design and chooses between two good things: giving the supplier an incentive to save, or spending less on renegotiation later. Their conclusion is that **the more complex the project, the more a cost-plus contract gains over a fixed price** [@bajari2001]. Only the abstract was read. The translation to requirements is ours: a fixed price assumes a fixed requirement. To contract at a fixed price something nobody can describe is to buy a dispute for six months from now.

## Analyse one request at a time, or gather several?
Every impact analysis has an opening cost: gathering people, remembering where everything is, opening the sheet. If requests arrive one by one, the team lives with interruption. If they wait for the quarterly meeting, they go stale.

Suppose 4 requests a month. Opening a round costs 6 hours, however many requests there are. Each stalled request costs 3 hours a month, in work done on something that is going to change. With a round every $T$ months, a request waits $T/2$ on average. The monthly cost is $6/T + 4 \times 3 \times T/2$.

| one round every | opening, in hours a month | waiting, in hours a month | total |
|---|---|---|---|
| week (0.25 month) | 24 | 1.5 | 25.5 |
| fortnight (0.5) | 12 | 3 | 15 |
| month (1) | 6 | 6 | 12 |
| two months (2) | 3 | 12 | 15 |
| quarter (3) | 2 | 18 | 20 |

The lowest point is the month, where the two portions are equal. It is the same square-root sum as in [aula:adrvivo], and the curve is wide at the bottom: a fortnight and two months tie. The figures are invented. What can be used is the method, and a shortcut: **if waiting costs much more than opening, you are gathering too many.** Requests that touch something about to be cut leave the queue and are looked at that day.

## Who loses and who gains when a clock changes
The same request, seen by four people. The case is fictional.

- **Helena, sponsor.** She wants to show the whole wait, because she receives the complaints. If the figure gets worse in the quarter of her appraisal, she will have to explain.
- **Nádia, team.** She would approve the idea in another month. The bill arrives with the team committed until June.
- **Rita, risk.** She prefers any clock, as long as there is one. Two figures for the same deadline are the first thing an audit finds.
- **Osvaldo, operations.** His area's bonus depends on the measured time. Under version 2, the target comes to include days when the request is in the customer's hands.

Nobody lied, and nobody is a villain. In the meeting, Osvaldo will say that "version 2 is technically risky". He may well believe it. If Iara answers with technical arguments, she will win the argument and lose the change, because the real objection is still without a name.

The way out is to write the consequence into the analysis itself: "the operations target uses this clock; changing the clock without changing the target charges the area for a wait it does not control". The sentence accuses nobody. It brings a legitimate interest to the table, in the same size of lettering as the technical items. The decision now has two parts, the clock and the target, and both have an owner.

# linhas
## Six lines, read by the person who will sign
The first pass commented on the sheet line by line, thinking of whoever builds. Read it again with the eyes of whoever signs the acceptance.

**"R1, an account in one working day: led to designs D1, clock, and D2, status."** The version is missing. "R1" alone is an address that points to different things depending on the day. "R1, version 1, since 10 January" points to one. A requirement's number is never reused, not even when it dies: a new R1 with another meaning would make every old document lie.

**"R2, the rule used is recorded: led to design D3, archive."** The verb "is recorded" hides three questions. For how long? Who can read it? What is it meant to prove? Without them, D3 may meet the text and be of no use. A requirement with no criterion passes any check.

**"D1, clock: checked by test T1, a request made on a bank holiday."** A test covers a piece. T1 proves the bank holiday. It does not prove the weekend, the turn of the year or a request made at 11.59 pm. The link "checked by" ought to say which part of the requirement was covered.

**"D2, status: checked by test T2, a confirmation that arrives late."** This is the line Nádia used to defend the sheet. Read backwards, it says what is lost when a test is cut. In a tight week, somebody will propose the cut. The answer comes in one sentence, without drama: "this is the only one that proves the deadline when the confirmation is late".

**"D3, archive: no test noted."** There are two readings: nobody tested, or somebody tested and did not note it. The sheet cannot tell them apart. Treat both as an absence until the result turns up. And write down who will go after it.

**"Acceptance: signed with the results of T1 and T2."** The signature covers what is on the sheet. An honest form would be: "I accept R1, version 1, with proofs T1 and T2. **R2 has no proof.** Deadline for the test: the 20th, with Nádia. Who carries the risk until then: Rita." Acceptance with a reservation is a better document than a clean acceptance that hides a hole.

## What kind of change is this?
In Nurmuliani's study, of the 42 requests that touched requirements, 37 did one thing only: 21 added, 8 removed and 8 reworded [@nurmuliani2004, p. 34-35]. The other 5 were mixed. Most of the rewording served to clarify the text, without changing the meaning.

A clarification and a change of meaning arrive looking the same: somebody edited the sentence. The treatment has to differ.

| type | question that identifies it | what happens to the version | who decides |
|---|---|---|---|
| clarification | does everyone who complied still comply? | the same, with a dated note | whoever looks after the list |
| change of criterion | does the same case now give another figure? | new | the requirement's authority, with whoever publishes the figure |
| addition | is there a case that was not dealt with before? | new requirement, with its own number | whoever authorises scope and budget |
| withdrawal | does somebody stop receiving something? | closed, with a reason | whoever authorised its entry |

Test the first question on Helena's request. The person who waited from 1 to 5 was served in 1 day. Under the new rule, it took 4 and missed the deadline. A case that complied no longer does. **It is a change of criterion, even if the text stays the same.**

The fourth row is often skipped. Removing looks like less work and has two hidden costs. Somebody was counting on it, and nobody asked. And the parts built to meet it are still there, being maintained because of a requirement that died. Every withdrawal calls for the same question with a finger on the sheet: what came out of here, and what do we do with it?

## The change form, with what haste tends to skip
Nurmuliani's group also looked at the company's process. The forms had repeated failings: the reason for the change was missing, the impact analysis was incomplete, and the work was controlled by hand [@nurmuliani2004, p. 31-32]. They are exactly the fields nobody asks for at the moment of the request.

Iara's form, filled in:

| field | content |
|---|---|
| request | count R1 from the first submission. Helena, 3 April |
| reason | complaints about the wait before the complete request: 41 in March |
| type | change of criterion |
| changes | D1, D2, T1, T2, the text in the app, leadership's dashboard |
| does not change | R2, D3 |
| we do not know | whether the agreement with the partner uses the same clock. Bento checks by the 7th |
| effort | 8 to 13 days of work, with the May holidays in the middle |
| affected and not in the room | operations, whose target uses this deadline; the partner |
| options | count from the first submission; publish both figures; help before submission |
| if nothing is done | the promise stays true and the complaints keep coming |
| decides | Helena, having heard operations and risk, by the 10th |

Three rows do the political work of the sheet. **"We do not know"** keeps a lack of information from passing for a lack of impact. **"Affected and not in the room"** is the antidote to the second way of power, that of keeping the subject off the agenda. **"If nothing is done"** forces a comparison with the present, and not with an ideal world. The figures are invented.

## Who asks, who assesses, who decides, who signs
Four verbs, and the temptation is to give all four to the same person.

- **Asking** is for anybody. A process in which only managers may ask receives the managers' problems.
- **Assessing** is for whoever knows the part. The assessor says how much it costs and what breaks. Not whether it is worth it.
- **Deciding** is for whoever answers for the result and holds the budget. One person, with a name.
- **Signing the acceptance** is for whoever will live with what was delivered.

The main care is to separate the first from the third. When Helena asks and decides, the analysis becomes a formality. That does not disqualify her: she may have the authority for both. It only requires the record to show that operations and risk were heard **before**, and what they said. The full design of who may decide what is in [aula:alcada], and that of the forum, in [aula:board].

```svg alt="Four boxes in sequence: ask, anybody; assess, who knows the part; decide, one named person; sign, who will live with it. A dashed red line joins ask and decide" legenda="Read from top to bottom. The red line marks the pair that does most harm when one person holds both. If one does, the record shows who was heard first."
<svg viewBox="0 0 400 308" font-family="system-ui"><rect width="400" height="308" fill="#0f1419"/><rect x="20" y="16" width="110" height="46" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="75.0" y="44.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">ask</text><text x="146" y="45" font-size="15" text-anchor="start" fill="#e6edf3">anybody</text><path d="M75 62L75.0 73.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M75 82L70.0 73.0L80.0 73.0z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M75 62L75 82"/></circle><rect x="20" y="82" width="110" height="46" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="75.0" y="110.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">assess</text><text x="146" y="111" font-size="15" text-anchor="start" fill="#e6edf3">who knows the part</text><path d="M75 128L75.0 139.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M75 148L70.0 139.0L80.0 139.0z" fill="#a9bdd3"/><rect x="20" y="148" width="110" height="46" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="75.0" y="176.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">decide</text><text x="146" y="177" font-size="15" text-anchor="start" fill="#e6edf3">one named person</text><path d="M75 194L75.0 205.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M75 214L70.0 205.0L80.0 205.0z" fill="#a9bdd3"/><rect x="20" y="214" width="110" height="46" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="75.0" y="242.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">sign</text><text x="146" y="243" font-size="15" text-anchor="start" fill="#e6edf3">who will live with it</text><path d="M330 39H372V171H330" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="292" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">asking and deciding: avoid the same hand</text></svg>
```

Notice who controls the queue. The person who organises the forum's agenda decides, without a vote, which requests grow old. A plain defence against this discreet power is to publish the queue with three columns: request, days waiting, next date. The same deadline for an answer applies to leadership's request and to customer service's.

## When the requirement is in a public contract
In Brazil, the procurement act deals with changing requirements with a clarity that many companies lack. It separates who changes and why.

The administration may alter the contract **on its own** when it modifies the design or the specifications to suit the purpose better, or when it changes the quantity [@lei14133, art. 124, I]. The contractor is obliged to accept additions and cuts of up to **25%** of the updated initial value. In refurbishing a building or equipment, the limit for additions goes up to 50% [@lei14133, art. 125]. And there is a border no percentage allows anyone to cross: the alteration may not **transform the object** of the contract into something else [@lei14133, art. 126].

Three ideas are useful outside the public sector.

1. **A ceiling agreed beforehand.** Up to 25%, the conversation is about how. Above that, about whether.
2. **A limit of nature, on top of the limit of size.** Changing the colour of the door and changing the door for a window may cost the same. The second is another project.
3. **The cause matters.** When the change comes from a design failure in building and engineering work, the act orders technical responsibility to be investigated [@lei14133, art. 124, § 1]. A company can copy the question without copying the tone: did this change come from the world, or from our failure to ask?

The third idea carries a risk. If every change caused by a failure turns into proceedings against somebody, people will start to record them all as "new need". In the data of McGee and Greer, there were cases where customer and supplier did not agree on what was an opportunity and what was a defect, and the group recorded "undefined" [@mcgee2012, p. 144]. It is worth keeping that option on the form. An honest word of doubt tells more than a category chosen to protect somebody.

The text of the act was read on 30 December 2026. How to apply it to a real contract is a matter for the legal department.

## When the requirement's owner is outside the house
R2 came from a risk rule. Suppose it had come from a regulation. The sheet changes at three points.

**The authority now sits outside.** Nobody at the bank can alter R2, not even Helena. What the house decides is the **interpretation**: what "is recorded" means here, for how long and with what proof. Write the two things on separate rows: the text of the regulation with the date it was read, and the house's reading with the name of whoever made it. When somebody says "the regulation does not allow it", it will be possible to ask which of the two rows does not.

**The interpretation has a version of its own.** The regulation may stay the same, and the house may come to read it differently, because there was an inspection or a legal opinion. It is a change of criterion like any other. Anyone who looks only for alterations in the official gazette does not see it.

**Withdrawal changes meaning.** A requirement of the house leaves when it stops being worth it. One that came from a regulation leaves only when the regulation falls or the activity ends.

The separation protects against a common use of the word "mandatory". Control areas sometimes present their own preference as a legal demand, without noticing that they added the two together. The question "is this part in the regulation, or is it our reading?" is respectful and gives the choice back to the table. Linking regulation, control and proof is the subject of [aula:controleevidencia].

## The day the pencil becomes a cut
Every requirement has a point after which changing it becomes much dearer. Find it with one question per link: *what has already been done because of this item that cannot be undone?*

| link | reversible until | after that |
|---|---|---|
| R1 → text in the app | publication | needs a new version and a notice |
| R1 → leadership's dashboard | the first report sent | two figures in somebody's hands |
| R1 → operations target | the start of the quarter | changes the rule with the game under way |
| R1 → agreement with the partner | the signature | becomes a contract amendment |

The requirement's point of no return is the **first** in the middle column, on the calendar. After it, the change is still possible, only with outsiders involved. Write that date beside R1. It turns "let us know if you want to change" into "until 28 April, changing costs two days; after that, it costs a contract amendment". Whoever receives the second sentence is able to choose.

# quebre
## An 8.6 billion programme that could not show what each part was for
The department that looks after veterans in the United States is replacing a financial system more than 30 years old. The programme's estimated cost reached 8.6 billion dollars in 2024, some 942 million above the previous year's. The control body of Congress, the GAO, examined how the programme handled requirements and published the result in February 2025 [@gao2025].

Of the eight practices assessed, five were met in full or in large part. Refining requirements and testing during construction were going well. The three left halfway are those of this lesson: making sure the requirement is complete and can be verified, keeping the links, and balancing the needs of those who use the system.

The detail teaches more than the score. The programme **had** traceability matrices. What was missing was regularity: the links between story lists, backlogs and matrices appeared in some places and not in others. The programme **had** definitions of "done". They did not appear consistently in the lists. The officials said they were used even when they were not written down, and presented no document showing it.

The consequence the auditors point to is direct: unable to link a story to the requirement above it, the programme cannot show that it is meeting what it promised to those who oversee it. It is the R2 of Iara's sheet, on another scale. The work may be right. Nobody can show it.

As for the cause, the officials cited budget constraints. The argument deserves respect and a question. Keeping links costs. In a programme this size, what does it cost not to know whether a part is still needed? The report does not measure it. Nor does it say the programme will fail: the independent review of 2024 showed 93% of the findings resolved, against 27% in 2020. It is a portrait with good parts and one specific failing, written by people whose job is to find failings.

## A hundred and fifty-one buildings, and almost all of them changed
Henrique Santos surveyed all the buildings that a Brazilian municipal agency completed between 2009 and 2014. There were 151. The time was altered by a contract amendment in 96% of them, and the price in 72%. The average increase in price was 16%. In time, 109%: on average, the works took more than twice as long as planned [@santos2015, p. 98-99].

He interviewed those who designed, those who supervised and those who built. The causes of cost named most often were services missing from the budget and underestimated quantities. A change of scope or design during the work came fifth [@santos2015, p. 126-127]. Most of what gets called "change", there, was something that **was already necessary** and had not been written.

Two remarks by the professionals help to understand why. Choosing designs by the lowest price kept the better offices away. And the time between the end of the design and the start of the work aged the paper: the place changed, and the drawing did not [@santos2015, p. 105].

Bring that into a bank. A requirement approved in January and built in September is not the same requirement, even if nobody touched it. Put a row on the form: *approved how many days ago, and what has changed around it since?*

The dissertation deals with one agency, and the causes come from the opinion of thirty people who took part in the works. [aula:atraso] uses the same study to talk about deadlines.

```svg alt="Bars: 96% of the works had an amendment to time and 72% to price; the average increase was 109% in time and 16% in price" legenda="151 buildings by a municipal agency, completed from 2009 to 2014. Almost all changed, and time changed far more than money."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">works with an amendment</text><text x="20" y="60" font-size="15" text-anchor="start" fill="#e6edf3">to time</text><rect x="100" y="42" width="230" height="24" rx="4" fill="#1f2a36"/><rect x="100" y="42" width="221" height="24" rx="4" fill="#facc15"/><text x="338" y="60" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">96%</text><text x="20" y="96" font-size="15" text-anchor="start" fill="#e6edf3">to price</text><rect x="100" y="78" width="230" height="24" rx="4" fill="#1f2a36"/><rect x="100" y="78" width="166" height="24" rx="4" fill="#6aaeff"/><text x="338" y="96" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">72%</text><text x="20" y="146" font-size="15" text-anchor="start" fill="#a9b7c6">average increase over plan</text><text x="20" y="178" font-size="15" text-anchor="start" fill="#e6edf3">in time</text><rect x="100" y="160" width="218" height="24" rx="4" fill="#facc15"/><text x="326.0" y="178" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">+109%</text><text x="20" y="214" font-size="15" text-anchor="start" fill="#e6edf3">in price</text><rect x="100" y="196" width="32" height="24" rx="4" fill="#6aaeff"/><text x="140.0" y="214" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">+16%</text></svg>
```

## Those who checked were never told
Elizabeth Bjarnason and a research group interviewed 30 professionals from six companies to understand why requirements and tests drift apart. The commonest case has three acts. A change is agreed. The testers are not called in. The text is not updated. The result is two mistakes at once: the new part goes untested, and the old rule is still demanded of people who already did it right [@bjarnason2013, p. 2].

One person from testing described what happens when the link wears out: the requirement cannot be found, and at some point the team starts guessing [@bjarnason2013, p. 17]. Another recalled that a tool does not solve it alone, because somebody has to be responsible for checking the links when something changes [@bjarnason2013, p. 16]. The page numbers are those of the open version.

A second group, in Finland, listened to fifteen people from one company about the effect of change on architecture. The causes included distortion: information passed through several areas between the customer and the team, and lost a little at each handover [@dasanayake2019, p. 10]. A plan made for the quarter held for about two weeks [@dasanayake2019, p. 11]. And somebody summed up what gets lost in the record: they do not document the why, they document the what [@dasanayake2019, p. 12].

Put the two studies together and a pattern appears. Change travels well **downwards**, from whoever decides to whoever builds, because there is an interest in its happening. It travels badly **sideways**, to whoever tests, answers customers and publishes figures. These are 45 interviews in seven companies, almost all in northern Europe. They serve to explain a mechanism, and not to say how often it occurs.

## "Unavoidable" is a comfortable word
In clinical trials, companies classified their own protocol changes. In 2015, 45% were judged avoidable. In 2022, 23% [@getz2023, p. 11]. Over the same period, the share of protocols with at least one change rose from 57% to 76%, and the average per protocol went from 2.1 to 3.3 [@getz2023, p. 9].

One reading: the world became harder. There was a pandemic, and requests from regulators and changes of strategy lead the causes in 2022. Another reading: whoever judges whether the change was avoidable is whoever caused it. The data do not let us choose. They do allow a precaution for your form: **the "avoidable?" column has to be filled in by somebody from outside the request**, or else it should not exist. "Change of strategy", looked at closely, sometimes means "we decided before we knew".

## The meeting about the clock
Back to Alameda, at a bad moment. In the room are Helena, Osvaldo, from operations, Nádia, Rita and Iara. Helena opens: "the decision has been taken, we are here to look at the schedule". Osvaldo answers that version 2 is risky and asks for a technical study. Nádia says it cannot be done with five people. Rita asks what deadline is in the contract with the customer. Nobody answers.

It is worth separating three things that arrived mixed up.

**What each one is protecting.** Helena, the promise she made in public to look at the whole wait. Osvaldo, the bonus of forty people who work with him. Nádia, her word given to two other projects. Rita, the chance of defending a single figure. All four interests are legitimate. The simplest explanation for Osvaldo's "technical risk" is not bad faith. Saying "this touches our bonus" sounds ugly in a room like that, and he looked for a word that would sound well.

**Who set the agenda.** "The decision has been taken" is a use of the second way of power. It takes the question of *whether* off the table and leaves the question of *when*. Helena may well have the authority. If she does, saying so frankly is better than pretending to consult. People who discover halfway through a conversation that their opinion did not count learn not to give one.

**What Iara is there.** She prepared the analysis, knows everybody's interest and was hired by Helena's area. Milne and Maiden would say that her neutrality is a fiction useful to somebody [@milne2011].

Two courses are reasonable.

*Speak in the room.* Iara says: "there is a point that is not technical, and it is on the form. The operations target uses this clock. Changing one without the other charges the area for a wait it does not control. I propose deciding both things together." The gain is that the real subject gets on the agenda in neutral wording. The price is that Osvaldo may feel exposed in front of Helena, and Helena may feel that her own architect contradicted her in public.

*Speak beforehand, with each one.* She talks to Osvaldo the day before, asks how the target is calculated and agrees with him who will raise the point. Then she tells Helena the point will come up. The gain is that nobody is surprised, and the proposal can come from the person who holds the interest. The price is time and a risk: decisions stitched together in private conversations may leave out Nádia and Rita, who will learn only the result.

The lesson prefers the second, on one condition: **whatever was agreed beforehand is said out loud in the meeting and written on the form.** Talking beforehand is care. Deciding beforehand and acting it out afterwards is something else, and the absent notice.

There is a third course as well, often seen: Iara notices everything, says nothing, and in the corridor remarks that "Osvaldo's objection is political". That one is cheap on the day. It costs the trust of both sides, because the sentence reaches his ears before the week is out.

*One step up.* A director would read the same scene as a failure of design, and not of people. One area's target is tied to a clock that another area can change. While that is so, every improvement to the measure will look like an attack. Her job is not to referee this meeting. It is to separate whoever defines the measure from whoever is paid by it.

## The sponsor left, and the requirement was orphaned
Six months later, Helena moves to another company. R1, version 2, is live. The new director, Lívia, sees the 3-day deadline in a report and asks: "why did we promise this?". Nobody in the room took part in the choice.

An orphaned requirement behaves in a familiar way. Nobody defends it, because nobody asked for it. Nobody withdraws it, because it might matter. Each area begins to use it in its own favour. Osvaldo remembers that he was against it. Nádia remembers the work it gave. The story starts to be retold by those who stayed.

This is where the field for the reason shows its use. If the form says "complaints about the wait before the complete request: 41 in March", Lívia can ask the right question: *how many are there now?* If it says "requested by leadership", all that is left is to guess.

There is a choice to make in the new director's first days, and both answers have a price.

*Take her the list and ask her to confirm each requirement.* She becomes a true owner, with the right to change. The price is to open, all at once, every quarrel that had been closed. Whoever lost a dispute with Helena will try again.

*Announce that everything continues until further notice.* The work does not stop. The price is that she inherits promises she did not make, and the first to fail will be discovered in public.

The lesson suggests a middle way with a criterion: take her the **three requirements she will have to defend out loud** in the next ninety days, with reason, cost and who was left unhappy. The rest continue, with the date on which they will be looked at. Whoever was left unhappy goes on the list because Lívia will hear about it anyway, and it is better that she hears it with context.

*One step up.* For whoever runs the organisation, the authority over a requirement should belong to a **post**, and the reason, to a paper that anyone can read. When the promise depends on the person, a change of leadership becomes an architecture risk. It is worth putting that line in the handover, beside the budget.

## Drawing power in a document is another decision
If politics matters, why not map it? A group at the University of Hertfordshire proposed marking power relations on the requirements diagrams themselves, with small mood symbols, so that any newcomer would know who influences whom [@siadati2017, p. 3]. It is a short proposal, with no test with teams.

The intention is good, and the risk is great. A diagram circulates. The note "this manager follows what that analyst says" becomes, in another hand, a humiliation or a weapon. And it freezes an impression: the relationship changes, and the drawing does not.

The lesson's rule has two parts. **Record interests and consequences, in words the person would sign.** "The operations target depends on this deadline" passes the test. **Do not record judgements about people.** "Osvaldo resists change" does not. What Iara thinks about influence can guide her conversations and goes into no file. How to prepare that reasoning is in [aula:stake].

## Who pays for other people's change
- **Whoever already complied.** The team that delivered under version 1 sees its work become "wrong" without having gone wrong. Write on the form that the earlier work was right for the version in force.
- **Whoever answers customers.** The app says one thing, the customer read another last week, and the person on the phone needs both versions at the tip of the tongue.
- **Whoever keeps the links.** It is work nobody sees when it is well done. If it is not in somebody's workload, it becomes a favour, and favours run out.
- **Whoever asked and got no answer.** A "no" with a reason closes the matter. Silence teaches people not to ask. The next important piece of information from that person may never arrive.
- **The customer between two versions.** Somebody applied in March and received the account in April. Which clock holds for them? The form has to answer. As a rule, the version of the day the promise was made.

## When not to set any of this up
A small team that talks every day with the people who use the system does not need five situations and a form with eleven fields. A list with date, owner and version will do.

Nor is it worth setting up the sheet to impress an audit. A link nobody consults ages like any paper, and the research on traceability, gathered in [aula:rastrearmudanca], shows gains in real tasks, not in the existence of the matrix.

And there is the case where care becomes a brake. If recording a change takes longer than making it, people will make it without recording. The result is the worst of both worlds: an expensive process and a sheet that lies. The sign is not hard to measure. Ask the team how many of last week's changes are not on the sheet. If the answer comes with a smile, simplify before you demand.

::: limite What this part supports
The studies show that requirements change a great deal, that the change reaches testers badly and that agreeing on changes is expensive in contracts. None compares, by random allocation, organisations that use and do not use a form like Iara's. The American programme and the Brazilian agency are cases. The link between the three forms of power and the requirements sheet is the lesson's reading, resting on authors who proposed the idea and did not test it.
:::

# agora
## For Monday: a sheet in an hour
Do it with work already under way. Twenty minutes alone and forty with two other people.

1. **Choose three requirements.** One that holds up the main promise, one that comes from a regulation and the one that has changed most so far.
2. **Write the five parts of each.** Statement, criterion, dated version, authority, links. Leave a dash where you do not know.
3. **Follow the links with your finger**, starting with those closest to the requirement. Mark where the path stops.
4. **Take the dashes to those who build and those who test.** Ask: "does this exist and is not noted, or does it not exist?".
5. **Find the day of the cut.** For each one, the first thing that can no longer be undone.
6. **Ask who publishes a figure based on it.** It is the link most often missing.
7. **Stop.** Three well-linked requirements are worth more than thirty half done.

An hour later, you have three things: a missing proof, a date nobody knew and the name of somebody who ought to have been told. If you have none of the three, your team already does this well, and the sheet can stay small.

## What to say when they ask for "only a small adjustment"
**In the corridor.** "Noted. I need a day to see what this reaches. If it is urgent, tell me what happens if it waits until Thursday."

**When the person insists it is small.** "It may be. What I do not know yet is whether another area's dashboard uses this figure. Would you like me to check first, or do you take it that it does not?"

**When the decision arrives ready-made.** "I understand it is decided, and that the decision is yours. I will record it that way, with what changes for operations. Would you like to talk to them before the record goes out?"

**To say no.** "It does not go into this version. The reason is the partner's date. It comes back in July, and the analysis is already done. If something changes before then, bring me the new fact."

**For someone caught by surprise.** "You are right, and the mistake was in our process: the change did not reach you. Version 1 held when you delivered, and that is written down. What is missing now is this."

None of these sentences argues about intentions. All of them say what is known, what is missing and by when.

## The queue of requests on one page
The plainest defence against a hidden agenda is a queue everybody can see. Alameda's, fictional, on 15 April:

| request | from whom | days in the queue | situation | next date |
|---|---|---|---|---|
| count from the first submission | sponsor | 12 | decided: version 2, on 1 June, with the operations target revised | 1 June |
| notify when a document is missing | customer service | 41 | not analysed | none |
| also record who consulted the rule | risk | 9 | under analysis | 22 April |
| withdraw the notice by post | technology | 20 | refused: 310 customers still depend on it. Look again in October | October |

Read the column of days together with the second. The sponsor's request was settled in 12 days. Customer service's has been waiting for 41 and has not even been analysed. There may be a good reason. It may be that nobody noticed that those higher up are heard sooner. The table does not accuse. It makes the question appear every week, on the same row, until somebody answers.

And there is an irony only the queue shows. The stalled request, from Ana in customer service, attacks the same wait that Helena wants to measure. **One changes the figure, the other shortens the real queue.** Seen side by side, the two ought to be decided together.

Three rules keep the page alive. Every row has a next date, the refused ones included. A refusal has a reason the person can contest. And the queue is read out loud by somebody who asked for nothing that week.

## Acceptance with a reservation, filled in
**Acceptance of R1 and R2, Banco Alameda, 10 April 2026** (fictional)

- **Accepted:** R1, version 1, deadline counted from the complete request. Proofs: T1, bank holiday; T2, late confirmation. Both ran on 7 April, on the version that will go live.
- **Not covered by the proofs:** weekends and the turn of the year.
- **Accepted with a reservation:** R2. The design exists and there is no test. Nádia delivers it by 20 April. Until then, ten cases a week are checked by hand, with Bento.
- **Who carries the risk of the reservation:** Rita. She may suspend it if the check finds a case with no record.
- **Under analysis, outside this acceptance:** the request to count from the first submission, made on 3 April.
- **Signed by:** Helena, for the sponsor; Osvaldo, for those who will operate it.

The last item deserves a line of explanation. Whoever operates signs because they will live with what was delivered. An acceptance by the sponsor alone leaves out the person who gets up when it fails.

## Exercises
::: exercicio Basic: request, goal, requirement or decision
Classify. (a) "We want to be the fastest bank in town." (b) "The app shows the state of the request within one minute of the change." (c) "We will keep the states in a table." (d) "Ana, from customer service, suggested sending a message when a document is missing."
:::
::: solucao
(a) A goal. No part answers for it alone, and "fastest" needs a comparison. (b) A requirement: it points to a part and can be checked. It remains to say in what conditions the minute holds. (c) A decision. It meets the requirement and could be different. (d) A request. It has an author and no authorisation yet. The answer people most often miss is (d), because the idea is good. A good idea without authorisation is still a request, and Ana deserves an answer with a date.
:::

::: exercicio Basic: what change is this?
For each case, give the type and say whether the version changes. (1) "Working day" gets a note: "according to the central bank's calendar, as was already done". (2) Requests made after 10 pm now count from the following day. (3) The requirement for a notice by post goes. (4) Accounts for minors, not accepted before, now are.
:::
::: solucao
(1) A clarification, if "as was already done" is true. Confirm with two real cases before keeping the version. (2) A change of criterion: an 11 pm request that failed may now comply. New version. (3) A withdrawal. Ask who still receives a letter: perhaps the person without a mobile phone. (4) An addition, with a requirement of its own, because it brings rules R1 did not have, such as a guardian's signature. Writing the fourth as "R1, version 3" would hide a whole project inside a number.
:::

::: exercicio Intermediate: three measures for the same story
A project had 25 requirements over five months. The changes per month were 2, 5, 3, 1 and 4. In all, 6 different requirements were touched, and one of them alone took 8 of the changes. (1) Work out the average monthly rate, the changes per requirement and the share of requirements touched. (2) Which of the three would you take to leadership, and with what sentence?
:::
::: solucao
Total: $2+5+3+1+4 = 15$. Average monthly rate: $15 / 5 / 25 = 12\%$. Changes per requirement over the project: $15 / 25 = 60\%$. Requirements touched: $6 / 25 = 24\%$. The champion requirement concentrates $8/15$, or 53% of the changes.

The useful sentence joins the third measure to the concentration: "three in every four requirements stayed still; over half the changes came from a single one, and the cause is that two areas have not yet agreed on what it means". The other two are true and lead to the wrong conclusion that the whole project is unstable.
:::

::: exercicio Advanced: the 36 requests, with the world moving
In the first pass's exercise, 36 requests needed a new check, and the team did 6 a day over 5 working days. (1) The team says it does "between 5 and 7". Does any of those rates finish in 5 days? (2) While it works, other requests reach 30 days: 2 per working day. In how many days does the queue end at a rate of 6? (3) What changes in the proposal you take to whoever decides?
:::
::: solucao
(1) No. At the best rate, $5 \times 7 = 35$, and one is missing. At the worst, $5 \times 5 = 25$, and 11 are missing. The argument about the exact rate can end: across the whole range, the deadline is not met.

(2) The queue falls by $6 - 2 = 4$ a day. That is $36 / 4 = 9$ working days. Checking: over 9 days, 18 come in, and $36 + 18 = 54 = 9 \times 6$.

(3) The kind of request changes. "One more day" does not solve it. From now on there is permanent work of 2 a day, a third of the team's extra capacity. The question for whoever decides is no longer "may we be late?" but "who takes on this load every month?". The option of applying the rule only to new requests still belongs to whoever answers for the policy, and it is worth asking whether it is allowed before offering it.
:::

::: exercicio Qualifying: lunch at eleven
**The case, fictional.** A cooperative delivers meals to 24 schools in a town, under contract with the town council. Requirement R7 says: "the meal arrives by 11.30". You have recently taken over the coordination and you receive:

1. The recording of an event, in May. The council's secretary for education says: "from June, the food arrives at eleven".
2. An email from the council, dated 2 June: "please adjust the time as agreed". It does not say with whom.
3. The cooperative's dashboard: 94% of June's deliveries on time. The council's dashboard: 71%.
4. A quotation: arriving at 11.00 at every school calls for two more vehicles and raises the contract by 18%.
5. A message from a cook: "they are saying we will have to start at five. Is it true?".
6. A survey of the head teachers: at 6 schools there is a class that has lunch at 11.10, and there 11.30 is late. The other 18 said the present time suits them.
7. The contract: alterations in writing, signed by the contract manager, who is not the secretary.

The council wants an answer in two days. Write one page: what holds today, what you propose, whom you talk to first and what you ask for.
:::
::: solucao
**What holds today.** R7, version 1, 11.30. The secretary's words are a request, made by somebody important and without the authority the contract demands. The email assumes an agreement nobody has found. Saying so calls for tact: "we have not found the record; can you help us look for it?" works better than "there is no agreement".

**The two dashboards.** They are probably measuring different versions. If the council already counts to 11.00, 71% and 94% may both be right. It is a hypothesis, and one phone call checks it: "what time does your dashboard use?". Until it is checked, accuse nobody and accept no penalty over the 71%.

**What to propose.** The real problem is at 6 schools. A version 2 of R7 could say: "by 11.00 at the schools on list A; by 11.30 at the others". The cost has to be worked out again for 6 schools, and should come well below the 18%. It is a better proposal than the two on the table, "all" and "none", and it came from information the head teachers had and nobody had asked for.

**Whom to talk to first.** The cooks, the same day. The message shows that the change is already going round the cooperative without having been decided. "There is no decision. There is a request under analysis. If it affects your hours, we will talk before we answer the council." Working hours have rules, and the area that looks after them has to take part.

**The legal limit.** If the council wants to make the change on its own, 18% falls within the act's ceiling of 25% [@lei14133, art. 125]. The ceiling does not do away with the written act, with a justification. Confirm with the legal department, without using the law as a threat.

**What to ask for in two days.** From the contract manager: which clock the dashboard uses and whether there is a formal request. From the secretary, through her: whether serving the 6 schools settles what worried him.

**Two conclusions can be defended.** Proposing version 2 for the 6 schools; or keeping R7 and asking for formal steps before any proposal, if the relationship with the council already has a history of verbal promises charged for later. The second protects more and solves less. What does not stand up: starting at 11.00 in June because of the speech, or answering with the clause alone.

**Marking, from 0 to 10.** Two points for separating a request from an authorised requirement. Two for the hypothesis of two versions in the dashboards, stated as a hypothesis. Two for finding the 6 schools. Two for talking to the cooks before answering. One for the correct use of the law. One for the tone with the secretary. Points are lost by anyone who treats the public words as bad faith: he may have listened to a head teacher and promised with good will.
:::

## A piece of research that fits in a semester
**Question.** When a requirement changes, how long does the change take to reach those who test and those who publish figures?

**Method.** In one organisation, take the last 40 authorised changes. For each, record four dates: authorisation, first mention in the work of those who build, first mention in a test and first update of a dashboard or public text. Interview six people about the slowest cases.

**Data.** The median of each delay and the share of changes that **never** reached each destination. The hypothesis, drawn from this lesson's studies: downwards it arrives in days; sideways, in weeks.

**Threats.** A written mention is not knowledge: somebody may have been told over coffee. Changes nobody recorded are left out, and they are the most interesting. Forty cases give an idea of the order of magnitude, and not of a fine percentage. Agree beforehand with the organisation that the study is not for appraising people.

**What would change practice.** If almost all the delay is at one destination, the remedy is a name on the list of notices, and not a tool.

# lembrar
## What is firm and what is a bet
| statement | what it rests on |
|---|---|
| One lost link hides everything that depends on it | the lesson's proof, for links with no alternative path |
| Requirements change a great deal, and the measure chosen changes the story | two detailed case studies, with different sums |
| Agreeing on a contracted change is expensive | an estimate from a model of road works |
| A cancelled requirement that stays visible distorts estimates | six experiments, smaller effect with professionals |
| Unstable requirements go together with delay | a survey by questionnaire, with 52 answers |
| The five-part sheet improves decisions | the lesson's bet, consistent with the rest and untested |

## Freeze, or let it change?
::: debate Two answers to the same table
**Freeze.** Didar Zowghi and Nurie Nurmuliani asked Australian companies about recent projects. The more unstable the requirements, the lower the chance of finishing on time, with a correlation of −0.41, and within budget, −0.31 [@zowghi2003, p. 8]. The lesson looks clear: close the list early.

**Let it change.** McGee and Greer saw that the dearest changes, those coming from the organisation and from the vision of the product, were also those of highest value to the customer [@mcgee2012, p. 144]. Banning them would deliver on time something nobody wanted any longer.

**In what conditions each is right.** The two studies measure different things. The first counts time and budget, and whoever freezes does well on that ruler by definition. These are 52 answers given from memory by people in senior posts, and the association does not say what causes what: a badly run project produces delay and change at the same time. The second looks at value, in a single project. The useful question lies in between: *which changes do we want to arrive early?* Those of specification, more than half of which appeared only in the acceptance test [@mcgee2012, p. 145], were largely avoidable. Those of the organisation would have come anyway.
:::

The same Australian survey brings a pair of results worth keeping. Projects where customer and team talked more often had more stable requirements. Projects with **more user representatives** had more unstable requirements [@zowghi2003, p. 8-9]. Talk more with a few people, or listen to many now and then? The authors leave the question open. From this lesson's point of view, the second group's instability may be information: more voices bring conflicts that already existed.

## Can a machine follow the links?
In 2025 and 2026, tools with language models appeared that receive a change request and point to the requirements affected. On a set of industrial data the system did not know, one of them found 85.7% of those affected and asked the person to review only 3% of the list. With documents from the domain at hand, it reached 95.8% [@etezadi2026, p. 1]. Another, from the same group with people from the car industry, found 87.1% on average, with 76.3% of those it pointed to being right [@drils2026, p. 1].

The figures are encouraging and call for two reservations. Finding 86 in every 100 leaves 14 behind, and whoever trusts the list does not look for them. The second goes deeper. These tools look for links **between texts**. Osvaldo's target was in no text on the sheet. What the machine does well is the first paragraph of the analysis; the field "affected and not in the room" is still yours.

One honest use: ask the machine for its list **after** making your own, compare the two and investigate the differences. Anyone who reads the machine's first tends to complete it instead of thinking.

## Open problems
::: aberto What is it worth to record refused requests?
**Question.** In the project of Giffin and colleagues, more than half the proposed requests were not carried out [@giffin2009]. Do organisations that keep the refusal with its reason receive fewer repeated requests? We found no study that answers this.
**How to investigate.** Compare, within one company, repeated requests before and after publishing the refusals. **Threat.** Publishing refusals may discourage good requests. Both effects have to be counted. **What would change the conclusion:** a fall in the number of requests from those with least power: transparency would have turned into intimidation.
:::

::: aberto Can we measure what never became a request?
**Question.** The lemma in "Watch it unfold" says that friction removes good changes before they are spoken. How many? Milne and Maiden note that power and politics tend to stay hidden, and that interviews and documents may not reach them [@milne2011].
**How to investigate.** Follow an area for a few weeks and note the "it would be good if" said in conversation. Then see how many became a request. **Threat.** The observer's presence changes the conversation, and recording people's complaints calls for consent and anonymity. **What would change the conclusion:** finding the same rate of silence in areas with a light process and with a heavy one.
:::

::: aberto Do the three forms of power really show on the sheets?
**Question.** The political reading of requirements was proposed more than twenty years ago and still rests on few cases, as its own authors acknowledge [@milne2011]. Is it possible to see, in the data of a queue of requests, who controls the agenda?
**How to investigate.** Measure the time to the first answer by area of origin, comparing requests of similar size. **Threat.** Powerful areas may ask better, with more data, and be served for that reason. **What would change the conclusion:** the time to an answer not varying with the area: power, in that house, would be somewhere else.
:::

## What to take away
A requirement is a sentence with a date, an owner, a proof and consequences. The sentence is the part everybody reads. The others decide whether the change will be a ten-minute conversation or a three-month quarrel.

Take three habits. **Check the links starting from the requirement, because that is where a hole hides most.** **Change the definition on a set day, or publish both versions by name.** **Write down who is affected and not in the room.**

And remember the scene in the corridor. "It is only a matter of changing where the deadline starts counting, isn't it?" Iara asked for ten minutes. In them she found four items, a test that did not exist and a target nobody had mentioned. **The worth of the sheet lay in giving her the right to ask for ten minutes.**
