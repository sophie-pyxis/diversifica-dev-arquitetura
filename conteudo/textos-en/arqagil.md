# ideia
## This lesson's question has three parts: how much, how far ahead and who is looking
The first pass showed the short step. What is missing is what changes when it does not fit. “Architecture in agile” bundles three questions that meetings tend to mix.

1. **What has to be decided early?** It depends on how much it costs to change later. That is the subject of [aula:emergente] and [aula:decisao].
2. **How much foundation work should you do before the next delivery, and how far ahead?** That is the heart of this lesson.
3. **Who looks at the whole, and how does that work appear beside the rest?** We touch here on what affects the rhythm. The roles are in [aula:arqpapeis], and coordinating many teams is in [aula:escalaagil].

::: definicao Preparation horizon
The **preparation horizon** is the time between starting work on a foundation part and the date when the delivery needs it. A part is a **foundation part** when the people who use the service did not ask for it and more than one delivery depends on it, or when it holds up a requirement of the whole, such as security or response time. A delivery is **ready to start** when none of the parts it needs is missing.
:::

The definition is this lesson's own. It separates two things that the word “anticipate” hides. **Looking** far is cheap: a conversation about the next six months costs an afternoon. **Building** far is expensive, because the delivery may change or vanish. A team can look a year ahead and build two weeks ahead. Many of the quarrels between architecture and agility end when two people realise that one was talking about looking and the other about building.

## The Manifesto left the question open, and each tradition answered in its own way
The 2001 principles say that the best architectures emerge from teams that organise themselves. They do not say how much to prepare, or when; the reading of the text is in [aula:agil]. The answers came from practice and took names that now circulate without an author.

| Name | What it is | What it leaves unanswered |
|---|---|---|
| System metaphor | A shared story that explains how the parts work | What to do when the metaphor fails |
| Spike | A short, timeboxed investigation of something unknown; what it builds usually goes in the bin | What to decide when time runs out |
| Iteration zero | A period of preparation before the first delivery | When it ends |
| Walking skeleton | The first version that connects every part, with very little function | How much detail to put in each part |
| Risk-driven design | List the risks, treat them in order, stop when they are acceptable | What is acceptable, and to whom |

The list summarises the review Michael Waterman made in his thesis. He notes that these proposals give little guidance on which decisions to take first [@waterman2014, p. 2 and 43-44]. The system metaphor itself, which was in the first edition of Kent Beck's book on extreme programming, left the second without a replacement [@waterman2014, p. 43].

The name most used in large companies is the **architectural runway**. Dean Leffingwell described it in 2007 as the infrastructure, existing or planned, that is enough to take in the current and anticipated requirements without too much rework [@diana2010, p. 9]. The image is a good one: the aircraft needs a runway before it lands, and the runway is built while others are flying. The sentence keeps an ambiguity. “Anticipated” until when? With six weeks, it is the short step. With three years, it is the whole project done beforehand, under a new name.

## Three theories that never mention software explain the tension
**Learn or make use.** In 1991 James March described organisations that divide their resources between exploring new possibilities and exploiting old certainties. The central argument is that exploiting pays sooner and more surely, and so tends to grow until it smothers exploration. Good in the short run, self-destructive in the long one [@march1991]. In terms of the garden: whoever only extends the bed that did well never finds out that the soil next to it is better. Carrying this over to software foundations is this lesson's step.

**By the root or by the branch.** In 1959 Charles Lindblom compared two ways of deciding public policy. In the first, a person lists every value, every option and every consequence, and picks the best. In the second, they compare a few options close to what exists, choose values and means at the same time and expect to repeat the process for ever. He states that, for complex problems, the first is impossible [@lindblom1959]. The sentence lifts the blame from those who cannot plan everything. It also takes away the alibi: deciding in small steps is a method, with comparison and review, and not the absence of a decision.

**Getting started or staying able to change.** Ole Hanseth and Kalle Lyytinen studied large information infrastructures, with the internet as their case. They separate two problems that push against each other. The **bootstrap** problem: the foundation must be useful to the very first people, or nobody joins. The **adaptability** problem: it must bear uses that nobody foresaw. The solution to one gets in the way of the other. Their advice is to begin simple and useful, and to keep adaptability in parts that can be exchanged [@hanseth2010].

The third theory is the one that helps most here. “The whole foundation first” solves adaptability and loses the start. “No foundation” solves the start and loses adaptability. The council's short step is a bet that you can look after both at different moments.

## Six forces push the horizon, and none of them is size
The most complete study we found on the question is Waterman's. He talked to 44 people from 36 organisations and built a theory from what they said, using grounded theory: the theory comes out of the data, instead of being tested on it [@waterman2014, p. iii]. The result has six forces [@waterman2014, p. 105-106].

| Force | Pushes preparation towards | Question for your team |
|---|---|---|
| Unstable requirements | less, and later | Will what we know today still hold in three months? |
| Technical risk | more, and earlier | What have we never done before? |
| Early value | less | Who loses if the first delivery takes long? |
| Team culture | less, if there is trust | Does a conversation settle it, or do we need paper? |
| Agile customer | less, if they take part | Does the person who decides answer in a day or in a month? |
| Experience | less, if they have done the same before | Who here has seen this go wrong? |

Notice what is missing: **size**. Almost every author puts it on the list. Waterman disagrees. In the interviews, small systems asked for a lot of preparation because they were complicated, and large regular systems asked for little. What weighs is complexity, and size is often used as a stand-in for it [@waterman2014, p. 130 and 249-251]. The likely reason is that lines can be counted, and complication cannot.

::: limite What the theory does not promise
The sample came from people within the researcher's reach, with interviews only, and nobody was at the start of a project. He warns himself that the theory describes the context studied, and that embedded or enterprise systems may have other forces [@waterman2014, p. 279-280]. It organises the conversation. It does not work out the number.
:::

## Neighbours that get confused with this lesson
**Foundation and platform.** The foundation exists because a delivery needs it. The platform exists as a product, with people who use it and may refuse it. When the foundation gains users in other teams, its nature has changed; see [aula:plataformatime].

**A postponed foundation and debt.** Leaving payment for later, because the fee has not been voted on yet, is not debt: nothing is wrong with what was delivered. Building three registers is debt, because each change costs more. The difference is in [aula:divida].

**Looking ahead and approving beforehand.** A committee that examines each design also happens before construction. It answers “may we?”, and preparation answers “what is missing?”. A team with slow approval and no preparation has the worst of both.

# imagine
## What the pipe teaches and what it leaves out
**Where it is right.** The pipe goes in first because later you would have to dig underneath the plants. That is the right reason to act early: the cost of touching it later. And the garden can grow without the pipe growing with it.

**Where it misleads.** A buried pipe stays the same for thirty years. A software foundation changes every week, and those who plant and those who dig are the same people. Besides, water suits any vegetable. Few foundations are that neutral: a register designed for residents gets in the way on the day companies may request pruning too.

**What it hides.** Somebody chose where the pipe runs. The bed that ended up far from it will be watered by bucket, and the story does not say whose bed that is. Every foundation favours some deliveries and makes others dearer. The part on what goes wrong asks again who was left far from the water, and tells the story of neighbourhoods where the question of the pipe was measured forty years on.

# preveja
## We ask for a number, and the number that exists answers another question
Whoever hears “enough” asks: how many per cent? There is a famous answer. Barry Boehm, Ricardo Valerdi and Eric Honour analysed 161 projects in a cost database. They compared those that did the minimum of architecture and risk treatment with those that did a thorough job. With the other factors discounted, the cost difference was 18% in small projects and 92% in very large ones [@boehm2008].

The same model produced a curve with a point of lowest cost. For a system of a hundred thousand lines, it sits near 20% of the effort; for one of ten million, near 40% [@waterman2014, p. 252]. Many presentations stop at those two numbers. Waterman shows why they do not answer an agile team's question [@waterman2014, p. 253-256].

- The projects in the database were not agile, and the model assumes that all the architecture is done first.
- The axis is size, and what weighed in the interviews was complexity.
- The curve looks for the **lowest cost**. Many teams look for the **earliest value** and accept paying more later, on purpose.
- Those who use ready-made parts flatten the curve: little is left to design.

The third point brings down the automatic reading. A new company that spends 5% on preparation may be far from the lowest cost and right. It is buying time with future money. The mistake would be to do so without knowing.

**A third study shrinks the number further.** Eric Honour, one of the authors of the first, interviewed 51 engineering programmes, most of them in aerospace, and measured how much each spent on every activity. The best results in cost and time appeared with 15% to 20% of the spending on **all** of systems engineering, from requirements to tests. The architecture share, on its own, was close to 2.5% [@honour2010, p. 8 and 15-17]. The 20% and the 40% in the previous paragraph joined architecture and risk treatment. Those who quote them as “design time” are adding the land to the price of the house.

The same work brings a surprise that hardly anyone repeats: more engineering did not come with better **technical quality** in the product [@honour2010, p. 10]. And three warnings: the organisations volunteered to take part, no project used agile methods and correlation does not show cause [@honour2010, p. 16-17].

There is a second number in circulation, and it is more useful. In 2002 Boehm suggested that, when requirements change by more than 1% a month, the full design up front stops paying off. Waterman reads it as the point that triggers the strategy of responding to change [@waterman2014, p. 249]. One per cent sounds small. Over a year it comes to about 11% of the requirements replaced, if the rate is constant. With 200 requirements, that is 23 that changed since somebody signed the design. Count the ones in your last project before you accept that “our requirements are stable here”.

## Those who do everything first are not always afraid of risk
If a team designs everything before starting, the natural prediction is that the system is risky. The interviews showed something else. The full design up front appeared mainly because of the **customer**: somebody who demands the total cost before approving, a tender process, a person with no time to answer along the way [@waterman2014, p. 190-191]. Technical risk came second.

The consequence is practical and a little uncomfortable. Telling the team “you design too much” changes nothing if the cause is in the contract. One of the teams interviewed said that it showed the customer a process in stages and worked in another way inside [@waterman2014, p. 193]. That works until the day somebody has to explain a change.

## Architects think they help more than the team thinks
The last prediction is about us. Ömer Uludağ and colleagues interviewed people from five German companies and asked, from 0 to 10, how far each would recommend the work of enterprise architects to an agile team. The sum takes the share that gave 9 or 10 and subtracts the share that gave 0 to 6 [@uludag2019, p. 7].

| Who answered | People | Result |
|---|---|---|
| Management | 4 | 100 |
| Architecture | 13 | 77 |
| Agile teams | 8 | −38 |

```svg alt="Bars: managers 100, architects 77, agile teams minus 38" legenda="A bar to the right means more people would recommend; to the left, more would not. Data from the study cited above."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M150 30V180" stroke="#a9b7c6" stroke-width="2"/><rect x="150" y="36" width="220.00000000000003" height="32" rx="5" fill="#6aaeff"/><text x="140" y="58" font-size="15" fill="#e6edf3" text-anchor="end">Managers</text><text x="362.0" y="58" font-size="15" fill="#0f1419" text-anchor="end" font-weight="700">100</text><rect x="150" y="84" width="169.4" height="32" rx="5" fill="#c084fc"/><text x="140" y="106" font-size="15" fill="#e6edf3" text-anchor="end">Architects</text><text x="311.4" y="106" font-size="15" fill="#0f1419" text-anchor="end" font-weight="700">77</text><rect x="66.39999999999999" y="132" width="83.60000000000001" height="32" rx="5" fill="#fb8b8b"/><text x="160" y="154" font-size="15" fill="#e6edf3" text-anchor="start">Agile teams</text><text x="74.39999999999999" y="154" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">−38</text><text x="200" y="212" font-size="15" fill="#e6edf3" text-anchor="middle">Those who build the base like it more.</text><text x="200" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">25 people in five German companies.</text></svg>
```

The teams complained of models that were too abstract, of delay and of not being called in to design what they would have to build. One of them summed up that the teams are not asked [@uludag2019, p. 5-7]. These are 25 answers, and each group's weigh a great deal: one more satisfied person would move the teams' number by more than ten points. What does not depend on precision is the direction. The person who builds the foundation is the worst judge of whether it helped. Ask those who used it.

## The dependency board shows a small part of the dependencies
“We have already mapped the dependencies.” The sentence closes many planning meetings. Siddharth Bajpai, in an MIT dissertation, tested what it is worth in the data area of a telecommunications company, with 12 teams that planned five cycles ahead together. The board on the wall showed **32** dependencies. He interviewed the people responsible for the product and looked at each team's plans, one by one. He found **304** relationships: information somebody needed to receive, work done jointly, feedback expected [@bajpai2020, p. 22-26].

The two counts follow different rules, and part of the distance comes from there. What is left is still enormous. And one detail matters to this lesson: of the relationships that crossed cycles, most came from the cycle **immediately before**. Only 19 skipped more than one [@bajpai2020, p. 27]. In that place, preparing one cycle ahead covered almost everything. It is the first evidence we found for the exact number in the advice, in a single company and in a plan, not in a result.

The same work tested what best predicts who will need whom. Looking at the design of the system got a part right: 17% of what it predicted happened. Looking at the cycle that had finished got 51% right [@bajpai2020, p. 29]. To build the next window, begin by asking who waited for whom in the sprint that ended.

# rodar
## How early to start is a sum of two regrets
In the council's case, each part was ready in one sprint. In real life, the duration varies. The register may come out in one sprint, or run into an authorisation and take four. If the team starts late, the delivery waits. If it starts too early, the part stands idle and ages.

Call $h$ the preparation horizon, in sprints, and $T$ the uncertain duration of the part. Each sprint of delay in the delivery costs $a$. Each sprint that the finished part stands idle costs $b$. The expected cost is:

$$ C(h) = a \cdot E[\max(0, T - h)] + b \cdot E[\max(0, h - T)] $$

::: teorema The best horizon
For $a > 0$, $b > 0$ and durations in whole sprints, the lowest $C(h)$ occurs at the smallest $h$ for which
$$ \Pr[T \le h] \ge \frac{a}{a + b} $$
:::

::: demonstracao
Compare $h$ with $h + 1$. If the part takes longer than $h$, starting one sprint earlier avoids one sprint of delay: it saves $a$. If it takes $h$ or less, the extra sprint only adds idle time: it costs $b$. So
$$ C(h+1) - C(h) = -a \cdot \Pr[T > h] + b \cdot \Pr[T \le h] = (a + b)\Pr[T \le h] - a $$
The difference is negative while $\Pr[T \le h] < a/(a+b)$ and stops being so from the first $h$ that reaches that ratio. Since $\Pr[T \le h]$ never falls as $h$ grows, the difference does not become negative again. The minimum is there.
:::

It is the classic problem of the person who buys newspapers to resell without knowing how many they will sell, applied to time. The rule has a plain reading. If a delay costs five times the idle part, $a/(a+b) = 5/6$: start early enough to get it right five times out of six. Planning by the **most common** duration is something else: in the example below it is one sprint, and planning by it delays half of the deliveries.

## When the delivery may vanish, the best horizon shrinks
The fee that may be cancelled is still missing. Suppose that, in each sprint, there is a chance that the delivery disappears and takes with it the part built for it. The longer the horizon, the more sprints the part is exposed. The numbers are invented: delay costs 10, an idle part costs 2, a part thrown away costs 12.

The duration of the part is uncertain too. Of every hundred similar parts, 50 take one sprint, 30 take two, 15 take three and 5 take four.

Work out one of the costs on paper, to see where each number comes from: a horizon of two sprints, with a 5% chance that the delivery vanishes in each sprint.

1. **Delay.** A part that takes three sprints is one late, and one that takes four is two late: 0.15 × 1 + 0.05 × 2 = 0.25 of a sprint. At 10 each, 2.5.
2. **Idle part.** A part that takes one sprint stands idle for another: 0.50 × 1 = 0.50 of a sprint. At 2 each, 1.0.
3. **Lost part.** The chance that the delivery survives both sprints is 0.95 × 0.95 = 0.9025. It vanishes in 9.75% of cases: 0.0975 × 12 = 1.2.

The total is 2.5 + 1.0 + 1.2 = 4.7. The table gives the same sum for horizons of 0 to 5 sprints. In bold, the lowest cost in each column.

| Horizon, in sprints | Certain delivery | Vanishes 5% per sprint | Vanishes 20% per sprint |
|---|---|---|---|
| 0 | 17.5 | 17.5 | 17.5 |
| 1 | 7.5 | 8.1 | 9.9 |
| 2 | 3.5 | **4.7** | **7.8** |
| 3 | **3.1** | 4.8 | 9.0 |
| 4 | 4.5 | 6.7 | 11.6 |
| 5 | 6.5 | 9.2 | 14.6 |

Read each column from top to bottom: the cost falls, stops and rises again. Three things appear.

**Zero is always bad.** Not looking ahead costs 17.5, more than twice the best in any column. It is the team that discovers the missing part halfway through the sprint.

**Uncertainty shortens.** With no risk of vanishing, the best is three sprints. With 5% per sprint, it becomes two. Unstable requirements push towards later, as in the table of the six forces, and now you can see why.

**Close to the best, being wrong costs little.** With 5% per sprint, choosing three instead of two costs 0.1. Spending a whole afternoon on whether the horizon is two or three sprints uses more than the difference. What deserves discussion is whether it is zero, two or six.

```svg alt="Two cost curves over horizons from 0 to 5 sprints. With a certain delivery the lowest cost is at 3; with a 20 per cent chance of vanishing, at 2" legenda="The green line assumes the delivery is certain; the dashed one, that it may vanish with a 20% chance per sprint. The circle marks the lowest cost of each. Invented numbers."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M50 30V220H380" fill="none" stroke="#64748b" stroke-width="2"/><path d="M50 170H376" stroke="#263241" stroke-width="1"/><text x="42" y="175" font-size="15" fill="#a9b7c6" text-anchor="end">5</text><path d="M50 120H376" stroke="#263241" stroke-width="1"/><text x="42" y="125" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><path d="M50 70H376" stroke="#263241" stroke-width="1"/><text x="42" y="75" font-size="15" fill="#a9b7c6" text-anchor="end">15</text><path d="M60 45 L120 145 L180 185 L240 189 L300 175 L360 155" fill="none" stroke="#34d399" stroke-width="3.5"/><circle cx="240" cy="189" r="8" fill="#0f1419" stroke="#34d399" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M60 45 L120 145 L180 185 L240 189 L300 175 L360 155"/></circle><path d="M60 45 L120 121 L180 142 L240 130 L300 104 L360 74" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="8 5"/><circle cx="180" cy="142" r="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="3"/><text x="60" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="120" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="180" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="240" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="300" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="360" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="215" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">horizon, in sprints</text><text x="372" y="56.0" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">20% per sprint</text><text x="372" y="200.0" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">certain delivery</text><text x="96" y="40.0" font-size="15" fill="#e6edf3" text-anchor="start">no look ahead</text><text x="200" y="296" font-size="15" fill="#e6edf3" text-anchor="middle">Zero is bad in both cases.</text><text x="200" y="318" font-size="15" fill="#a9b7c6" text-anchor="middle">Uncertainty pulls the best point closer.</text></svg>
```

::: limite What the sum hides
It assumes that the part is the same whenever you start. In truth, those who start earlier know less and build worse. It also assumes that the costs are known, and that one part does not depend on another. Use it to compare horizons and to make the team say what each delay costs. Do not use it to promise a date.
:::

## Delivering early is an architectural instrument
One of Waterman's interviewees told the case that best illustrates this sum. The team built for nine months with a certain design. When the time came to go live, the security department refused: the house policy required another. Changing was too expensive. They bought a piece of equipment to work around the problem, which took more than eight weeks [@waterman2014, p. 187].

What was missing? He answered it himself: more analysis up front would not have helped, and more **communication** up front would have. And he added the reasoning that matters here. If they had put something live in eight weeks, the refusal would have appeared then, and throwing eight weeks away would have been better than the workaround [@waterman2014, p. 187-188].

He calls the moment when redoing starts to cost more than working around the point of no return. You can draw it with his numbers:

| When the refusal appears | Redo | Work around | The cheaper way out |
|---|---|---|---|
| Week 4 | 4 weeks | 8 weeks | Redo |
| Week 8 | 8 weeks | 8 weeks | A tie: the point of no return |
| Week 39 | 39 weeks | 8 weeks | Work around, and live with the workaround |

The table assumes that redoing costs the time already spent, which is a simplification. It shows why the first small delivery is part of the design. Putting the skeleton live, even with no function at all, asks “does anyone forbid this?” while the answer is still cheap. No diagram would have asked the security department.

## Setting time aside for the foundation without setting people apart
The council's decision reserves part of each sprint for the foundation. How much? Another short sum helps. Suppose the next six deliveries need, adding up every part, 24 days of foundation, and that the team has 80 working days per two-week sprint. If the six deliveries take four sprints, the foundation asks for 24 of the 320 days: 7.5%.

The number comes from the deliveries, and not from a copied percentage. Fixed percentages fail in both directions. There is time to spare when no part is needed, and somebody invents one. There is too little when the part is large, and it runs late in silence. If the team wants a stable number for the sake of discipline, review it every month against the sum of the parts that the horizon shows.

# linhas
## Construction had already named the short step
The council's agreement fits on one line: prepare, one sprint before, only the part that is missing. Civil engineering turned that line into a method, and studied it for decades.

Glenn Ballard defended his thesis on the **Last Planner** at the University of Birmingham in 2000. The name refers to the last person who plans before somebody puts their hands to the work, usually a foreman or forewoman. The central idea reverses the custom. The master plan says what **should** be done. Between it and the week's work there is a window of **3 to 12 weeks**, in which each task is examined with one question: what is missing for it to be something we **can** do? [@ballard2000, p. 3-6].

The window has rules [@ballard2000, p. 3-7 to 3-10]:

- On entering it, a large task is split into tasks the size of a week.
- Each one goes through a **constraints analysis**: contract, design, materials, earlier work, space, equipment, people, authorisation.
- It moves forward a week only if the constraint can be removed in time. If it cannot, it goes back.
- At the end of the window sits a small stock of released work, about two weeks' worth, from which the weekly plan is drawn.

The size of the window depends on the project, on how reliable the planning is and on the time it takes to get information, materials and people [@ballard2000, p. 3-6]. It is the $T$ of the previous part, described by somebody who put up buildings.

| Constraint on site | Constraint in a software delivery |
|---|---|
| Approved design | The format agreed with whoever will call the service |
| Materials on site | The data, with permission to use it |
| Earlier work | The foundation part |
| Council permit | Security, privacy, legal |
| Space and equipment | A test environment, access, a licence |
| Crew | Somebody who has done something similar, or time to learn |

The translation is this lesson's. It reveals that **the foundation part is one constraint of six**. Teams that look only at the architecture release the register in time and stop at the privacy authorisation.

```svg alt="Four boxes in sequence: entered, missing, remove and released; below, six possible constraints, from the foundation part to authorisation" legenda="Each delivery moves from left to right, one box a week. Only those with nothing missing reach the last one. Adapted by this lesson from Ballard's idea."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#a9b7c6" text-anchor="start">a few weeks from now</text><text x="384" y="28" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">this week</text><rect x="16" y="44" width="80" height="64" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="56" y="70" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Entered</text><text x="56" y="92" font-size="15" fill="#b9c5d2" text-anchor="middle">split it</text><rect x="112" y="44" width="80" height="64" rx="8" fill="#2f2545" stroke="#c084fc" stroke-width="2"/><text x="152" y="70" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Missing?</text><text x="152" y="92" font-size="15" fill="#b9c5d2" text-anchor="middle">list it</text><rect x="208" y="44" width="80" height="64" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="248" y="70" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Remove</text><text x="248" y="92" font-size="15" fill="#b9c5d2" text-anchor="middle">who?</text><rect x="304" y="44" width="80" height="64" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="344" y="70" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Released</text><text x="344" y="92" font-size="15" fill="#b9c5d2" text-anchor="middle">build it</text><path d="M96 76H108" stroke="#a9b7c6" stroke-width="2.5"/><path d="M111 76l-7 -5v10z" fill="#a9b7c6"/><path d="M192 76H204" stroke="#a9b7c6" stroke-width="2.5"/><path d="M207 76l-7 -5v10z" fill="#a9b7c6"/><path d="M288 76H300" stroke="#a9b7c6" stroke-width="2.5"/><path d="M303 76l-7 -5v10z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M16 122H384"/></circle><path d="M16 122H384" stroke="#475569" stroke-width="2"/><text x="16" y="152" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">What may be missing</text><rect x="16" y="164" width="180" height="28" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="106" y="184" font-size="15" fill="#e6edf3" text-anchor="middle">agreed format</text><rect x="204" y="164" width="180" height="28" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="294" y="184" font-size="15" fill="#e6edf3" text-anchor="middle">data, permission</text><rect x="16" y="200" width="180" height="28" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="106" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">foundation part</text><rect x="204" y="200" width="180" height="28" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="294" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">authorisation</text><rect x="16" y="236" width="180" height="28" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="106" y="256" font-size="15" fill="#e6edf3" text-anchor="middle">environment, access</text><rect x="204" y="236" width="180" height="28" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="294" y="256" font-size="15" fill="#e6edf3" text-anchor="middle">people who know</text><text x="200" y="298" font-size="15" fill="#e6edf3" text-anchor="middle">With nobody to remove it, it moves back.</text><text x="200" y="320" font-size="15" fill="#a9b7c6" text-anchor="middle">The foundation part is one constraint of six.</text></svg>
```

## What the building site measured and what it could not prove
The method has an indicator of its own: the share of the tasks promised for the week that were completed. Ballard reports that going above 70% was rare. In the last three cases of the thesis, the averages were 76%, 85% and close to 100%, the last with few companies involved, which may have helped [@ballard2000, p. 10-2 and 10-3]. For the **design** phase, the one closest to software, the answer stayed open: the project studied was interrupted. The author argues that to design is to create, and that tasks can therefore only be detailed close to the time of doing them [@ballard2000, p. 10-1 and 10-3].

Promising and delivering is good. Does it improve cost and time? Camile Moura and Carlos Formoso, at the Federal University of Rio Grande do Sul, went after the numbers of Brazilian companies. In 51 measurements from 10 sites of one company, the indicator explained only 8% of the variation in cost deviation. Their conclusion is careful: there are signs of a positive effect, the results are not very conclusive and other factors were left out [@moura2009, p. 65 and 72].

Daniela Viana, at the same university, looked inside the meetings. She followed two companies experienced in the method and mapped how commitments begin, who really takes part in the decision and how they are looked after to the end [@viana2011]. Her lens suits software: the window works when somebody **commits** to removing the constraint, with a name and a date. A list of impediments with no owner is a wish list.

::: exemplo The council's window, on Monday
| Delivery | In how many sprints | What is missing | Who removes it, by when | Does it move? |
|---|---|---|---|---|
| See it on a map | 1 | Finished map; a test address | Ivo, Friday | Yes |
| Pay the fee | 2 | The council vote; a bank account | Samuel asks on Wednesday | No: back one sprint |
| Notify by message | 3 | Authorisation to keep phone numbers | Lia, in two weeks | Yes, with care |

Twenty minutes a week. Nothing was built in that conversation. It decides what **can** be built. People and dates are fictional.
:::

## “Stuck in the legal office for three weeks”
The “send a message” card is red on the team's board. Underneath, in large letters: *stuck in the legal office for three weeks*. The board was projected at the meeting of the head of public works. Elvira, the council's solicitor, was in the room on another matter, and read it.

She said nothing there. In the corridor, she asked Lia: “three weeks? I received this the week before last”.

The two of them went to rebuild the story, day by day:

| days | what happened | who had it |
|---|---|---|
| 1 to 8 | Lia mentioned over coffee that she would need the authorisation; the written request went out on day 8 | the team: 8 days |
| 9 and 10 | Elvira read it and sent back two questions: who will see the phone number, and for how long? | the legal office: 2 days |
| 11 to 17 | the questions sat in the inbox of Samuel, who thought that Lia had seen them | the team: 7 days |
| 18 to 21 | Elvira has the answer, and 40 other cases on her desk | the legal office: 4 days |

That is 15 days with the team and 6 with her. The card told another story. Nobody had lied: the team was counting from when it first **thought** of the matter, and the phrase “stuck in” has room for only one name.

### What each side was protecting
The team is explaining why it isn't delivering, and points to what it doesn't control. Samuel is embarrassed about the inbox and will own up late. Elvira signs with her own name an opinion about residents' phone numbers. If they leak, the inquiry is hers. When a request arrives incomplete and in a hurry, taking time is the only defence she has.

This lesson's window asks for a person and a date for each constraint. It lacks a precaution that Ballard didn't need to write: **a constraint that is a person reads the board**.

Jody Gittell and colleagues studied hip and knee operations in nine hospitals, with 338 care providers and 878 patients. They measured co-ordination between departments by two things together: the communication, frequent, timely and aimed at solving problems; and the relationship, with shared goals, knowledge of each other's work and respect. Where both were stronger, the quality that patients reported was better, and the hospital stay was shorter [@gittell2000]. We read the abstract. It is a snapshot of one moment, and better hospitals may have both for other reasons. A town council isn't an operating theatre. What remains is a clue that respect counts towards the deadline, and not only towards the mood.

### Changing the column, and not only the tone
Lia could apologise and take the card down. The relationship improves for a week, and the next sprint repeats the phrase. She could, with the table in hand, take the 6 days to the head of public works and ask for priority. It works once.

She changes the column. In place of “stuck in”, the board now has three fields: *what is missing*, *whose court the ball is in* and *since when*. The clock restarts each time it changes hands. The card now says: “missing: a decision on how long to keep the phone number; with the legal office; for 4 days”. And Elvira receives an invitation that fits into her life: twenty minutes every fortnight, to see what is coming three sprints ahead.

She accepts, on one condition. “Bring me the question, and not the form. Half of what you ask for I could answer on the spot.”

**The price of the choice.** The message feature slipped one more sprint. The new board shows the team's own days in public, and in the first week almost everything was with the team. Samuel didn't enjoy seeing his name there. There is also a limit. With an honest clock, one day “with the legal office for 30 days” may appear. Then the matter really does go up, with the table, and Elvira knows about it before anyone else.

::: exercicio Rewrite the card
“Map: blocked by IT for 2 months, we have chased several times.” You find out that the request was made by phone two months ago, and in writing nine days ago. Write the new card, with the three fields, and the message to IT, in up to four sentences.
:::
::: solucao
Card: “missing: access to the test server; with IT; for 9 days”. Message: “Our board said that you had been blocking us for two months. The written request is nine days old, and I've corrected it. We need read access to the test server, for three people, by the end of the month. Is there any information you're missing in order to decide?”

**Marking, from 0 to 5.** The clock counts from when the other department could act (1). The field says what is missing, and not who is in the way (1). The message corrects the mistake before asking (1). The request carries scope and date (1). Ends with something the other department can answer in a minute (1).
:::

**One step up.** A principal reads “blocked by” as a fact about the board, and asks how many days ago the ball changed hands. The director, here the head of public works, has a larger share. Every Monday she opened the meeting with “who is holding us up?”. A team that hears that question ten times builds a board that answers it. When she began to ask “which ball is lying still, and what does it need to move?”, the red lost its owner and gained a next step.

## Five strategies, and two that cannot live together
Faced with the six forces, Waterman's teams responded with a combination of five strategies [@waterman2014, p. 106-108].

1. **Respond to change.** A simple design, proof in code, good practice, postponed decisions and open options. It is the base for the others.
2. **Address risk.** More work up front, to reduce what may go wrong. It pulls against the first, because it brings decisions forward.
3. **Emergent architecture.** Only the minimum up front. It needs the first to work very well and the risk to be low.
4. **The full design up front.** Almost always because of the customer. It cannot live with the third.
5. **Use ready-made parts and templates.** It combines with all of them. It reduces design and risk, as long as the part fits without being forced.

The fifth deserves more attention than it gets. One team worked only with known components and said that it had nothing to discuss: the problem had been solved a thousand times. It managed to plan two weeks ahead [@waterman2014, p. 181-182]. The other side appears too. One team chose a tool that did not suit its case and spent a good part of its time fighting it. Replacing it would already mean redoing everything [@waterman2014, p. 178-179 and 188]. The ready-made part shortens the horizon **if** somebody checked beforehand that it fits. That check is the spike in the opening table.

## A short horizon is bought with practices that make change cheaper
In 2000 Martin Fowler answered those who said that extreme programming had killed design. His argument has a part that is often forgotten. Designing little by little **does not work** when changing becomes ever more expensive. It starts to work only with practices that flatten that curve: automated tests, continuous integration and refactoring. The advice not to build what is not needed yet holds with them, and only with them [@fowler2000]. Fowler adds an honest confession: where the balance point lies between planning and evolving, he could not say.

The sum of two regrets shows the mechanism. The practices do not change the cost of waiting. They lower the cost of getting the part wrong, and so allow you to begin with a smaller version and correct it. Without them, a team that shortens the horizon because it read that this is agile is borrowing money without knowing it.

| Before shortening the horizon, check | If the answer is no |
|---|---|
| Does a change in the foundation run a set of tests in minutes? | Begin with the tests, and only then shorten |
| Can you put the foundation live without arranging it with anyone? | Authorisation is your permanent constraint |
| Do two or more people know how to change it? | The horizon depends on one person's diary |
| Have we replaced a foundation part this year? | You do not know what it costs to replace one |

The last question is a cheap exercise. Replace a small part on purpose. The time it takes is the best data the team will have about itself.

## The minimum that almost every team decides first
Even the most emergent teams decided two things before the first line: the set of technologies and the broadest design of the parts. Changing that later throws away almost all the work [@waterman2014, p. 184]. Often the decision is not even noticed, because it comes from experience or from a house rule. Write it down anyway: an invisible decision cannot be questioned by a newcomer. The format is in [aula:adr].

Besides those two, teams needed to know three things to begin [@waterman2014, p. 183-187]:

- **The problem**, in a page or less.
- **The requirements of the whole.** One of the cases fitted in a sentence: the operation took up to two minutes and had to take less than a second.
- **Other people's constraints.** It is the one that was missing in the nine-month case.

The list gives a test for iteration zero. It ends when the team can answer all five lines and has a skeleton that runs. If it went beyond that, it became a project.

## A short list of rules, written when somebody needs it
The council keeps “a short list of rules that apply to all of them”. How does that list grow without becoming a book that nobody reads? Two public cases give different answers.

The first is Brazilian. Mauricio De Diana, Fabio Kon and Marco Gerosa, at the University of São Paulo, reported on the architecture group at Locaweb, a hosting company with about a hundred people developing in 13 teams. Each team owned its systems and chose the simplest road for itself. The result was complicated for the others: each pair of systems talked in its own way [@diana2010, p. 2-3]. The group brought together experienced people from every team, with about 10% of the time of each, and a lead who facilitates and does not decide [@diana2010, p. 3 and 8].

What they did with rules:

- A standard says **what** has to happen between two systems, and never how to do it inside.
- Adoption is the mark given to the standard. If teams do not follow it, the group concludes that it failed to create something of value.
- Every quarter, a few goals with one theme. At the end, those that deal with quality go into a manifesto. The document grows together with what is already real [@diana2010, p. 6].

The second case is Norwegian. The programme called Omega in the studies had 12 teams and 175 people, from 2008 to 2012, with a final budget of about 140 million euros [@dingsoyr2018, p. 11-12]. Many architectural guidelines were born on request: one team needed something, the architects got together, and the next team found the rule ready. One of them defended the method with the sentence this lesson would repeat. The review at the end of the programme recorded the price: some rules arrived **too late**, such as the one on error handling, and the number of them confused newcomers [@dingsoyr2018, p. 20].

Together, the cases give a criterion. A rule about something local can wait for the request. A rule that, if missing, will be invented in 12 ways has to come before the second team. Error handling, identifying people, dates and money are usually in that group.

## The price of the short step is living in three times
In the Norwegian programme, preparing was not a phase at the start. Each release went through analysis, solution description, construction and approval, and several ran at once. A team was always **approving** the previous release, **building** the current one and **analysing** the next. There was constant pressure to have the solution descriptions ready before the team needed them [@dingsoyr2018, p. 14]. The short horizon worked, and it never ended.

```svg alt="Three deliveries in staggered rows, each with look, build and prove. A vertical line marks today and crosses the three verbs" legenda="Each row is a delivery. Follow the yellow line from top to bottom: the team proves the first, builds the second and looks at the third, all on the same day."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M243 36V232" stroke="#facc15" stroke-width="3"/><text x="243" y="28" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">today</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.5s" repeatCount="indefinite" path="M243 36V232"/></circle><text x="12" y="78" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Delivery 1</text><rect x="100" y="48" width="54" height="46" rx="8" fill="#2f2545" stroke="#c084fc" stroke-width="2"/><text x="127" y="77" font-size="15" fill="#e6edf3" text-anchor="middle">look</text><rect x="158" y="48" width="54" height="46" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="185" y="77" font-size="15" fill="#e6edf3" text-anchor="middle">build</text><rect x="216" y="48" width="54" height="46" rx="8" fill="#173a30" stroke="#facc15" stroke-width="2"/><text x="243" y="77" font-size="15" fill="#e6edf3" text-anchor="middle">prove</text><text x="12" y="140" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Delivery 2</text><rect x="158" y="110" width="54" height="46" rx="8" fill="#2f2545" stroke="#c084fc" stroke-width="2"/><text x="185" y="139" font-size="15" fill="#e6edf3" text-anchor="middle">look</text><rect x="216" y="110" width="54" height="46" rx="8" fill="#1b2f4a" stroke="#facc15" stroke-width="2"/><text x="243" y="139" font-size="15" fill="#e6edf3" text-anchor="middle">build</text><rect x="274" y="110" width="54" height="46" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="301" y="139" font-size="15" fill="#e6edf3" text-anchor="middle">prove</text><text x="12" y="202" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Delivery 3</text><rect x="216" y="172" width="54" height="46" rx="8" fill="#2f2545" stroke="#facc15" stroke-width="2"/><text x="243" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">look</text><rect x="274" y="172" width="54" height="46" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="301" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">build</text><rect x="332" y="172" width="54" height="46" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="359" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">prove</text><text x="200" y="262" font-size="15" fill="#e6edf3" text-anchor="middle">Today the same team is in all three times.</text><text x="200" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle">Preparing is not a phase: it never ends.</text></svg>
```

That cost did not enter the sum in the previous part, and it is a human one. Three times in your head are three sets of details. The programme answered with roles: in each team, one person spent half the time on technical design and half on construction, and another split the time between analysis and construction [@dingsoyr2018, p. 13]. The half-and-half arrangement avoids two ills. Those who only design lose touch with what hurts. Those who only build never look up.

For a team of eight, the translation is modest. One person per sprint looks after the window, in rotation, with a few protected hours. Rotation teaches everybody to look ahead and stops the task from becoming somebody's punishment.

### Lia's sprint, from the first day to the last
It remains to see how this work fits into a solution architect's diary. Lia, at the council, works alongside the pruning team. The map sprint has ten working days, and she has not created a single meeting. The shape of the days is this lesson's model, drawn from the author's practice.

| Day | The team | Lia | What stays |
|---|---|---|---|
| 1 | Plans the map delivery | Listens and asks one question: “which of these parts touches another area?” | A constraint with a name and a date |
| 2 and 3 | Starts building | Sits with Ivo for an hour, and they draw the point with no address together | A photo of the board |
| 4 | Builds | Spends the morning in the street with Nilza's crew | A case nobody had: the tree between two squares |
| 5 | Decides how to store the point | Helps to write the record, in ten lines. The team signs it | The reason, for six months from now |
| 6 and 7 | Builds and tests | Looks two sprints ahead with Samuel and sends off the request for authorisation | Other people's queue starts to move |
| 8 | Joins the parts | Asks Ivo what turned out different from what was agreed | A correction to the drawing |
| 9 | Shows the map | Watches and writes down only what surprised her | An assumption knocked down |
| 10 | Talks about the sprint | Asks which part held someone up and which part nobody used | The horizon for the next one |

On day 5, Ivo turns up with a doubt. “Do you approve this new field?”

“Will anyone outside the team read that field?”, asks Lia.

“No.”

“Then it is yours. On day 8 you can tell me whether it worked.”

The small decision did not wait for her, and the short record keeps the reason. Which decisions stay with the team and which go up is in the levels of [aula:adr].

Day 8 is the first to be cut in a rush, and the one that teaches most. Rahul Premraj and colleagues looked, in a case with agile methods, at the tasks that came back to the architects, and wanted to know why they existed. Many could have been avoided, with better conversation between the architect and everyone else and small adjustments to the process [@premraj2011]. We read the abstract, which gives no figures. Lia's question on day 8 is a cheap way of finding those returns before they become tasks.

With five teams, the table fits nobody. Lia would have to choose: days 1 and 8 with everyone, and days 2 to 4 only with the team that is touching something shared. Writing that choice down spares the other four from finding out alone that they are without her.

## In what order to make the parts
When there is more than one part to prepare, the order matters. Three rules settle most cases, in this sequence.

1. **Dependency.** What is a prerequisite comes first. The access log needs identification.
2. **Other people's deadlines.** Between two independent parts, start with the one that waits for outsiders: authorisation, contract, purchase. You cannot speed up somebody else's queue.
3. **Information.** Between two that depend only on the team, take first the one that may prove the plan wrong. A three-day spike that brings down a choice is worth more than a finished part built on top of it.

The second rule is the most forgotten, because asking for authorisation does not look like work. Sending a message today costs ten minutes, and the queue starts moving today.

## Where foundation work appears
The first pass said: in the same backlog, linked to the delivery that needs it. Locaweb's experience explains why that is not yet enough. Those responsible for the product saw value in architecture and, when the choice was theirs alone, took that work out to make room for new features. The group responded by becoming a stakeholder like any other, with quarterly goals [@diana2010, p. 6].

The card below does the same on a smaller scale. It brings the language of whoever sets priorities into the conversation.

| Field | Filled-in example |
|---|---|
| Part | A single register of residents |
| Delivery that needs it | Request pruning, sprint 1 |
| Who else will use it | The map and the fee, if the fee is approved |
| What happens without it | Three registers, and people report a new phone number three times |
| Smallest version that serves | Name and phone number, with room for more |
| Left out on purpose | Companies, identity document, photograph |
| When it loses its point | If the city adopts the state register |
| Size | 3 days |
| Who checks whether it served | The map team, in the first week of use |

Two rows avoid the most common mistakes. **Left out on purpose** stops the part from putting on weight with the argument “while we're at it”. **Who checks** gives the assessment back to those who use it, for the reason that Uludağ's table showed.

## Who decides may change with the part
Waterman found four arrangements: the whole team by consensus; the team with one person who breaks the tie; the team that designs and somebody outside who approves; and the decision taken outside [@waterman2014, p. 110-111]. None is the right one. Consensus works in small, experienced teams. Outside approval makes sense when the system is part of a larger one. The fourth usually comes with a customer who is not very agile.

The study from Germany adds what teams ask for: to take part in the intended design, and not only to receive it [@uludag2019, p. 5]. The rule this lesson takes from both: **whoever will build on top of the part takes part in the conversation about the part**. The rest belongs to [aula:quemdecide] and [aula:arqpapeis].

# quebre
## “Emerging” became an excuse in teams that were afraid to design
The three registers in the first pass are an invented case. The fear that produces them is documented. A technical lead interviewed by Waterman worked in a company with many teams building systems for the web. For him, the fear of designing up front had become a **dogma**. The price was the wrong tool, which we have already met: time spent on it, and not on the business [@waterman2014, p. 178-179].

Another team ran short experiments and chose its technology **before** measuring performance. A year or two later, it was replaced. The person said that today they would measure first [@waterman2014, p. 179]. Notice: that team did not skip the investigation. It investigated, and left out the question that would decide.

The two stories correct a naive reading of the short step. Looking one sprint ahead works when the risks fall inside that sprint. A risk that only appears under load, with real data or with another department's signature does not announce itself. That is why the window asks for two looks: a short one, to release work, and a long, cheap one, to hunt for surprises.

## A contract in slices does not protect those who cannot check the slice
The United Kingdom decided to create dashboards where each person would see all of their pensions. The programme needed a central digital architecture, to which the country's pension funds would have to connect. The National Audit Office, which scrutinises public spending, investigated the delays and published its report in 2024.

In part, the plan looked exemplary. The body responsible adopted an agile approach and commissioned the architecture through **separate statements of work**, to build it in cycles [@nao2024, p. 18 and 29]. What failed was the other end. The acceptance criteria in those statements were not strong enough to protect the programme from poor or incomplete delivery. Parts of the architecture arrived below standard. Components were missing to meet the government's own rules on security and data protection, and the supplier was able to introduce a component quite different from what had been specified [@nao2024, p. 29 and 31].

In November 2022 a formal assessment concluded that the service did not meet 7 of the 14 standards required. The following month, the body responsible gave notice that the timetable was no longer viable [@nao2024, p. 10 and 29], and in March 2023 the government announced a reset. The internal review pointed out that the technical complexity and the people needed had been underestimated from the outset [@nao2024, p. 30].

It would be unfair to write “agile failed” or “architecture was missing”. Both were there. What was missing was somebody, on the commissioning side, able to say whether each slice of the foundation **served**. The report also mentions the difficulty of hiring and keeping specialists, and complex governance. None of those causes alone explains the result, and the document warns that it did not assess value for money.

::: exemplo The acceptance criterion for a foundation part
Weak: “identity module delivered and documented”.

Strong: “two different deliveries use the module in a live environment; the security department went through the list of controls and signed; somebody who does not work for the supplier managed to change a rule in one day; response time at a thousand accesses a minute stays below one second”. The numbers are invented.

The second text can only be written by somebody who knows what the foundation has to hold up. If nobody on your side can write it, that is the first constraint to remove, before you sign.
:::

## The same body says where agile helps and where it makes things worse
Two years earlier, the National Audit Office had gathered its lessons in a guide for audit committees. One of them touches the heart of this lesson. Agile methods can **exacerbate** problems when complexity has not been understood, and iterating does not solve things when the architectural foundations are complex, incomplete or missing [@nao2022, p. 8].

The guide does not condemn the method. It says that it has worked best in smaller systems, when every party accepts that the complexity of the old systems does **not** need to be solved there. The example is the employment support during the pandemic, put together in haste by the British tax authority. The parliamentary committee praised the speed, and recalled that the level of fraud and error would only be known later [@nao2022, p. 8].

The pair of cases teaches more than either alone. In the emergency support, the value of arriving early was enormous, and the risk was accepted with open eyes. In the pensions dashboards, many institutions would depend on the same foundation, with sensitive data, and arriving a year earlier was worth less than arriving right. The forces were different, and the horizon should have been too.

## The foundation nobody used
The mirror image of the three registers is the runway with no aircraft. It is hard to document, because nobody publishes the report “we spent a year building something that did not serve”. You can recognise it by its signs. The part has an owner and no customer. The justification says “we will need it”, with no date. The team that built it is the only one that knows how to use it. The first real delivery asks for changes in what was “ready”.

There is an economic reason for it. Those who build the foundation are praised because it exists. Those who should use it pay the cost of adapting. The sum in the previous part shows the same thing in numbers: an idle part costs little per sprint, and that little appears in no report. One question a month settles almost everything: “which part did we build more than three sprints ago that nobody has used?”.

Waterman reaches the opposite side by another road. A design that serves only the present may turn out **more expensive** overall than one that foresees the future, and the team needs to know that when choosing [@waterman2014, p. 277]. There is no free option. There is choosing which mistake you would rather make, and leaving that in writing.

## The evidence in favour is old, coherent and indirect
Three results support the idea that investing in architecture and working in cycles go together. It is worth knowing what each can bear.

| Study | What it found | What it does not allow you to say |
|---|---|---|
| MacCormack, Verganti and Iansiti (2001): 29 internet software projects | More investment in architecture, earlier feedback from the market and experience from past generations went with better-performing projects [@maccormack2001] | That architecture caused the result; better companies may invest more |
| Honour (2010): 51 engineering programmes | More systems engineering, up to 15% to 20% of spending, went with better cost and time [@honour2010, p. 17] | That it holds for agile teams: none of the programmes was one |
| Boehm, Valerdi and Honour (2008): 161 projects | The minimum of architecture work turned out more expensive, and much more so in large systems [@boehm2008] | How much to do in an agile project |

The first deserves emphasis. Architecture appears there in **two** roles: improving the product and keeping the process flexible, so that new information can still come in late. It is the empirical version of the garden pipe. The right foundation does not replace discovery, it makes it cheap.

The overall picture is less comfortable. In software, we found in this search no study that compared, under controlled conditions, teams with different preparation horizons. The advice “one sprint ahead” is a heuristic with good theory and good cases. It is not a measured result.

## In cities, somebody measured the pipe that goes in first
There is one place where the garden's question was measured rigorously, forty years on. In the 1970s and 1980s, a programme funded by the World Bank and the government of Tanzania opened neighbourhoods on empty land, at the edge of seven cities. The public authority marked out the plots and put in the basics: roads and piped water. The houses were up to the people, each at their own pace. Elsewhere, the same programme took similar infrastructure to neighbourhoods that **had already been built**. Projects of this kind existed in several countries, Brazil among them [@michaels2021, p. 2-3 and 6].

Guy Michaels and colleagues compared the neighbourhoods that received the foundation first with nearby areas, also empty at the time, that received nothing. They used the border between the two as an experiment: on either side of the line, the land was the same. By the 2010s, the neighbourhoods with a foundation had larger, more regular houses of better quality, and better access to roads and water. The estimated gain in land value, in the largest city, was at least 75 to 100 dollars per square metre, against a cost of at most 8 to 13 [@michaels2021, p. 1 and 3-4].

The result that teaches most is the other one. In the neighbourhoods that received the same infrastructure **after** they were built, housing quality ended up similar to the surroundings, or worse, and the infrastructure itself seems to have deteriorated. The authors ask for caution with this part, because there is no clean comparison group there [@michaels2021, p. 4].

What can be carried over to software, with care:

- **A little foundation, in the right place, draws in the rest.** Nobody built the houses for people. The foundation arranged what one person alone could not arrange: where the road goes.
- **Repairing later cost about the same and yielded less.** It is what happens with the single register installed on top of three that already have owners.
- **The foundation lasted where people invested on top of it.** A foundation part with no use decays.

And what cannot be carried over. A road is not code: it changes over decades, and not weeks. It was certain that people would live there. The foundation also favoured those who had more: by 2012, the planned neighbourhoods attracted residents with more schooling [@michaels2021, p. 4]. Planning ahead decided, in part, who would stay.

## Who loses with a badly shared foundation
**Those who maintain it.** The foundation part does not appear in the demonstration at the end of the sprint. Those who look after it hear “and you, what did you deliver?”. If the board does not show that the map only exists because the register exists, the person most needed looks the least productive.

**Those who arrive later.** A new team inherits rules it did not help to write. In the Norwegian programme, the number of them made life hard for newcomers [@dingsoyr2018, p. 20]. Each rule has to say why it exists and how to propose replacing it.

**Those who did not fit the design.** The register with name and phone number left out people with no phone. The foundation turns an afternoon's choice into a closed door for every later delivery. That is why the card asks for “left out on purpose”. When the list has people in it, and not only functions, the hurry needs a better justification.

**The one who decides alone.** An architect who looks ahead for five teams becomes the bottleneck she wanted to avoid. Among the German teams, lack of time and of contact appeared on both sides of the conversation [@uludag2019, p. 6-7]. Locaweb's group is one way out, with a cost of its own: people lived with the clash of diaries between the team and the group, and the team usually won [@diana2010, p. 10].

## In Brazil, part of the horizon is written into law
The “agile customer” force has a chapter of its own in public procurement. Law 14,133, of 2021, requires a **preliminary technical study** in the first stage of planning a contract. It describes the public interest and the best solution, and serves as the basis for the terms of reference [@lei14133, art. 6, XX]. In federal technology contracts, Normative Instruction SGD/ME 94, of 2022, has the technical member of the team specify, where applicable, the technology architecture requirements [@in94].

Read in a hurry, the two rules seem to order you to design everything first. What they ask is that the **need** and the requirements of the whole be known. It is almost the five-line list of the previous part. The detail of each part can be born during the contract, if the contract says how each part will be accepted. The British dashboards show what happens when that last sentence is weak. This is a technical reading. Your own organisation's contract is a matter for the legal department and for whoever answers for the procurement.

Brazilian research on the software side is still small. A recent dissertation at the Federal University of Amazonas, by Leonardo Barreto, compared ways of documenting architecture in agile settings. It found no significant difference in correctness between two of them. It found that some views help at the start and others only later, and that having one person in the team look after the document avoids upsetting the rhythm [@barreto2024]. It is the preparation horizon applied to drawings: first the context, then the inner parts.

## When the short step is the wrong choice
- **The part takes longer than the horizon.** Certification, buying equipment, a contract with a bank. Start when the lead time says so, even if the delivery is far away.
- **The mistake kills or ruins.** In a medical device, proof comes before use. The short cycle is still useful, inside a test environment.
- **Many depend on the same border.** When dozens of institutions are going to connect, the first public version of the format is already a commitment.
- **The order is fixed by law.** With no surprise to wait for, preparing earlier costs less. It is the review condition the first pass already recorded.
- **The system will last a month.** Then not even the foundation pays off.

# agora
## For Monday: one hour with the next window
Bring together whoever looks after the product, whoever builds and whoever looks at the whole. Take the list of the next deliveries and an empty board with four columns: delivery, in how many sprints, what is missing, who removes it.

1. **Ten minutes: look far.** What is coming in the next six months, aloud and with no detail? Write down only the possible surprises: law, contract, another department, volume.
2. **Twenty minutes: look close.** For the deliveries of the next two or three sprints, fill in “what is missing” with the six constraints: format, data, foundation part, authorisation, environment, people.
3. **Ten minutes: commit.** Each constraint gets a person and a date. Without both, the delivery goes back a sprint.
4. **Ten minutes: cut.** Which planned part has no delivery asking for it in the next sprints? Take it off the list and write the signal that brings it back.
5. **Ten minutes: look back.** Which finished part has nobody used? Which delivery waited for a part? The first answer shortens the horizon. The second lengthens it.

The fifth step is what keeps the method honest. It is an adjustment by evidence: nobody has to get the horizon right first time.

## Two numbers that say whether the horizon is right
Follow them for six sprints. Do not use them as targets, and do not compare teams: the number changes with the kind of work.

| Measure | How to count | What to do |
|---|---|---|
| Deliveries that waited for a part | How many started without something they needed, out of all deliveries | If it is more than one in five, look further |
| Sprints on the shelf | How many sprints each part was ready before its first use | If the middle one is above three, look closer |

The limits are this lesson's suggestion, and not a research result. They come from the sum of two regrets, with delay costing five times the shelf.

## Four sentences that will come up, and what to ask back
**“We can't start without knowing everything.”** Ask: what, exactly, would change in the first month if we knew? If nothing, start. If something, that is the first constraint to remove.

**“Architecture emerges, it doesn't need a meeting.”** Ask: who noticed the second register? Emerging needs somebody looking. If there is a name, the meeting may indeed be unnecessary.

**“Let's make it generic, because one day we'll need it.”** Ask: which delivery, in which sprint? If there is none, write the signal and go on with the smaller version.

**“The customer wants the full design.”** Ask what they need to decide with the design. It is almost always price, deadline or confidence. Sometimes a live skeleton and a cost range answer better.

## Exercises
::: exercicio 1. Foundation, platform or debt?
A school is building an app for families. Classify each item as a foundation part, a platform, debt or plain delivery work: (a) identifying who is responsible for which child, used by reports, trip permissions and menus; (b) the colour of the menu button; (c) a messaging service that three other schools have started using, with requests of their own; (d) the report that stores the mark in two places; (e) a log of access to the children's data.
:::

::: solucao
(a) Foundation: three deliveries depend on it. (b) Delivery work. (c) Platform: it gained outside users, with a will of their own, and needs somebody to look after it as a product. (d) Debt: each change to the mark now costs two. (e) Foundation by requirement of the whole: no family asked for it, and protecting children's data asks for care from the start.

Item (c) changes its answer over time. While it served only the app, it was a foundation.
:::

::: exercicio 2. The best horizon
A part takes 1 sprint with chance 0.4; 2 with 0.3; 3 with 0.2; 4 with 0.1. Each sprint of delay costs 6 thousand and each sprint on the shelf costs 2 thousand. The delivery is certain. (a) What is the best horizon? (b) The manager says the average is two sprints and orders a start two sprints ahead. How much more does that cost? (c) What changes if delay costs 18 thousand?
:::

::: solucao
(a) The ratio is $6/(6+2) = 0.75$. The cumulative chances are 0.4; 0.7; 0.9; 1. The first value to reach 0.75 is 0.9: **three** sprints.

(b) With $h = 2$: expected delay $0.2 \times 1 + 0.1 \times 2 = 0.4$, shelf $0.4 \times 1 = 0.4$. Cost: $6 \times 0.4 + 2 \times 0.4 = 3.2$ thousand. With $h = 3$: delay $0.1$, shelf $0.4 \times 2 + 0.3 \times 1 = 1.1$. Cost: $0.6 + 2.2 = 2.8$ thousand. The difference is 400 per part. Small, as the curve predicted.

(c) The ratio goes to $18/20 = 0.9$. The cumulative chance at three sprints is exactly 0.9, and three is still an answer; four ties. A delay three times as expensive hardly moved the horizon.
:::

::: exercicio 3. The point of no return
A team discovers in week 14 that the foundation it chose does not meet a rule. Redoing costs what has been spent so far, minus 4 weeks that can be reused. Working around costs 6 weeks now and half a week per month while the system lives. (a) Compare the two ways out for a system that will live one more year and for one that will live three. (b) In which week would the two tie, in the one-year case? (c) What would make the team find out earlier?
:::

::: solucao
(a) Redoing: $14 - 4 = 10$ weeks. Working around for a year: $6 + 12 \times 0.5 = 12$ weeks. For three years: $6 + 36 \times 0.5 = 24$. Redoing wins in both cases, and by a wide margin in the second.

(b) Redoing costs the week $s$ minus 4. The tie is $s - 4 = 12$, that is, week 16. The team was two weeks from the point of no return.

(c) Putting the skeleton in the final environment right at the start, and asking the other departments what they forbid. The real case in this lesson showed that the question was missing, and not the analysis.
:::

::: exercicio 4. The rule nobody follows
An architecture group published 40 rules. After six months, 9 are followed by every team, 6 by some and 25 by none. The leadership proposes an automatic check that blocks delivery by anyone who does not comply. What do you do before answering?
:::

::: solucao
Read the 25. In Locaweb's experience, a rule that is not adopted is a sign that it had no value, and the group takes the blame. An honest sorting makes three piles.

Those that **nobody needed**: out. Those that **nobody knew about**: move to the place where the team works, with an example that runs. Those that are an **obligation**, by law or security, and were ignored: these deserve the automatic check, with a warning first and help to comply.

Blocking all 25 at once would teach teams to go around. And the most useful question is about the 9: what do they have that the others lack? They were usually born from a request. How to turn a rule into a test is in [aula:fitness].
:::

::: exercicio 5. What the road proves about the register
A director read the Tanzania study and concludes: “it is proven that infrastructure up front returns almost ten times its cost; let us build the complete platform before the first delivery”. Point out three steps where the reasoning fails and write the sentence that the study allows.
:::

::: solucao
**First:** the foundation studied was **minimal**, plots, roads and water. Building the houses was the other option, the expensive one, and was not the one tested. The complete platform looks more like the houses. **Second:** demand was certain, because the city was growing. His is not, and so the chance of the delivery vanishing enters the sum. **Third:** the return measured was land value over decades, in one place, with a comparison between neighbours. It is not a rate you can transport.

The sentence allowed: “There is one well measured case, outside software, in which a small foundation put in first yielded more than the same foundation put in later. It gives us a reason to do early the little that organises the rest, and none to do everything early.”
:::

::: exercicio 6. Read the board
Over eight sprints a team noted: 12 deliveries, 5 started without a part they needed. Of the 7 parts built, the times on the shelf were 0, 0, 0, 1, 1, 6 and 7 sprints. The team concludes: “the horizon is fine; the average time on the shelf is 2.1 sprints”. Do you agree?
:::

::: solucao
No. The average hides two opposite problems. Five parts were used almost at once, and 5 of 12 deliveries, 42%, waited: for ordinary work, the horizon is **short**. Two parts stood for 6 and 7 sprints: somebody is building too far ahead, probably with no delivery asking for it.

The middle one is 1 sprint and does not tell the story either. Ask about the two parts at the end of the list: who requested them? And about the five waits: which constraint was missing, the foundation part or another? If three of the five were authorisations, the problem is not one of architecture.
:::

## A qualifying case: the health record the whole city will use
::: exercicio 7. Six months, twelve health centres and an election
The city of Pedra Clara is fictional, and so are the numbers. It wants a health record shared by 12 health centres. Today 5 use an old system, 4 use spreadsheets and 3 use paper. The health secretary wants to show something in use in **six months**; the election is in nine.

**What is on the table.**
- The team has 8 people. One has done integration in health before.
- The consultancy proposes four months of complete architecture and then construction. It quotes that “large projects need 40% architecture”.
- The team lead proposes starting on Monday with appointment booking, “and the architecture emerges”.
- Identifying people is a real problem: 11% of the entries in the old system look duplicated.
- The legal office warns that health data is sensitive and that it has not yet analysed sharing between centres. Its typical time is ten weeks.
- The state government promises a single identifier “next year”. The promise has already been postponed once.
- Two nurses at a centre that uses paper say that the internet drops three times a week.
- The contract with the company that hosts the old system ends in seven months.

Write the recommendation, in no more than two pages: (1) the foundation parts and the horizon of each; (2) the first delivery and where; (3) the reply to the consultancy and to the lead; (4) what to do with the state's promise; (5) what to tell the secretary; (6) when your recommendation stops being valid.
:::

::: solucao A defensible answer, with comments
**(1) Parts and horizons.** Identifying people: starts now. Everything depends on it, and 11% duplicates is a risk for those being treated. Authorisation to share: starts **today**, because it takes ten weeks and does not depend on the team. It is the constraint with the longest lead time, and it is not even technical. Working without internet: a one-week spike before choosing any technology, because the answer changes the broad design. Access log: together with identification. Reports, laboratory integration, the full model of a health record: wait for a delivery that asks for them.

**(2) First delivery.** Booking and identification in **two** very different centres: one from the old system and one of those that use paper and lose the connection. Two force the foundation to be shared. Twelve would delay it. No clinical data passes between centres until the legal office answers. Time: ten to twelve weeks.

**(3) The two proposals.** To the consultancy: the 40% comes from a model for systems of ten million lines, with projects that were not agile. Besides, four months of design would not discover that the internet drops. Take from them what the team lacks: experience in identification and in health standards. To the lead: starting with booking is good. Starting **without** deciding identification would create twelve registers, and joining health registers later is dangerous.

**(4) The state.** Do not wait and do not ignore it. Use an identifier of your own, with a separate place to keep the state's when it exists. The cost is one field and one matching rule. The signal to act: publication of the regulation, and not the announcement.

**(5) To the secretary.** “In six months, four centres with booking and identification working, and a dated plan for the others. The shared record depends on the legal office, and the question was asked today. To promise twelve centres would be to promise what we do not know.” The election is a fact and enters the conversation without irony. What cannot happen is for it to decide the safety of those being treated. The contract that ends in seven months asks for a separate decision: negotiating a short extension **now** costs less than discovering the date in the week it expires.

**(6) Validity.** Review if the spike shows that centres must work without a connection for more than a day; if the legal office refuses the sharing; if the state publishes the regulation; if duplicates go above 11% in the centres that use paper.

**Another answer holds up:** spend six weeks on identification and offline working, with no visible delivery, and only then open two centres. It is safer, and it costs the political support of somebody who needs to show something. It is preferable if the rate of duplicates comes with cases of patients being mixed up.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Horizon | One for everything | One per part | One per part, with the longest lead time identified and started |
| Constraints | Only technical ones | Includes the legal office | Includes connection, contract and people, with who removes them |
| First delivery | One convenient centre, or all twelve | Two centres | Two centres chosen because they differ, with the reason |
| Use of evidence | Repeats the 40% | Refuses the 40% | Explains where it came from and what it does not measure |
| People | “Users” | Mentions the nurses | Their warning changes the design |
| Honesty | Promises everything | Says what is not known | Says what is not known and when it will be |

## A research project that fits in a semester
**Question.** In teams that work in cycles, how long do foundation parts stand ready before their first use, and which constraints delay deliveries most?

**Method.** A multiple-case study, with repository analysis and interviews. Choose 6 to 10 teams from at least two organisations, one of them public. For each foundation part in the last twelve months, record the date it was ready and the date another delivery first used it.

**Data.** Repository, task board and a 40-minute interview with those who build and those who set priorities. Two people classify the parts separately, with an index of agreement.

**Analysis.** The distribution of times per team, with no overall average. A table of constraints. A comparison between parts born from a request and parts born from a forecast.

**Threats to validity.** What counts as a foundation part depends on who classifies. The first use may be artificial, to justify the part. Teams that agree to take part tend to be the best organised.

**Ethics.** Do not compare teams by name, and give the result back to them before publishing.

# lembrar
## What is firm and what is a bet
| Statement | Strength | Where it comes from |
|---|---|---|
| Little preparation raises the risk; a lot delays the value | A theory built on 44 interviews | [@waterman2014] |
| Treating risk early is cheaper, above all in large systems | A model with 161 projects, which were not agile | [@boehm2008] |
| Investing in architecture goes with flexible projects that do well | An association in 29 projects | [@maccormack2001] |
| A window with constraints analysis raises the share of promises kept | Cases in construction, by the author of the method | [@ballard2000] |
| Keeping the weekly promise improves cost and time | Weak signs in Brazilian data | [@moura2009] |
| The best horizon grows with the cost of delay and shrinks with the uncertainty of the delivery | Can be shown, given the assumptions | A sum from this lesson |
| Putting in the basics before people build yielded more than putting them in later | A border comparison in seven cities; another world, carried over by analogy | [@michaels2021] |
| Almost everything one team waits for from another comes from the previous cycle | One plan, in one company | [@bajpai2020] |
| One sprint ahead is the best horizon | A heuristic with no controlled comparison that we found | Practice |

## The debate that continues: is the foundation a part or an ability
::: debate Prepare the right part, or prepare the team to replace the part
**Prepare the part.** Certain things have no cheap repair. Anyone who has joined two patient registers knows. The work of architecture is to find those things and do them in time.

**Prepare the team.** Nobody gets them all right. What gives safety is being able to change: tests, small deliveries, parts that can be exchanged. This is Fowler's line [@fowler2000]. With that, hardly any part has to come long before.

**Where each is right.** The second side changes the first one's sum: whoever can redo in a week can look closer. It does not cancel it, because some changes involve outsiders, stored data and public promises. Hanseth and Lyytinen would say both are right, at different times: useful and simple at the start, exchangeable parts for the rest [@hanseth2010].
:::

**The machine that designs.** Language models write a foundation part in minutes. If building has become cheap, is it still worth looking ahead? A 2025 review from the University of Twente gathered 33 studies on generative artificial intelligence and architecture in agile settings. The most consistent support is for generating options, drafting artefacts and looking up knowledge. The risks include answers that are wrong for the context, which create rework, and people making less effort because the tool is there [@kooy2025, p. 1]. The authors warn that many of the studies are conceptual or exploratory [@kooy2025, p. 12].

This lesson's reading: the cost that falls is that of **building**. The cost of getting authorisation, agreeing a format with another department and finding out that the health centre's internet drops stays the same. The constraints that are not code start to rule the horizon. And three registers built in minutes are still three registers.

## Three open problems, and how to investigate them
::: aberto Which horizon works best, and for whom?
**Why it is open:** Waterman suggests studies with more specific cases and contexts [@waterman2014, p. 281], and we found no controlled comparison.
**Method:** a field experiment in an organisation with many teams: for three months, half use the weekly window with constraints analysis, with the order of entry drawn at random.
**Data:** deliveries that waited, sprints on the shelf, time to first use.
**Threat:** the weekly conversation may help by itself, whatever the horizon. A group with a meeting and no constraints analysis separates the effects.
**What would change the conclusion:** if the two groups with a meeting tie, the value is in talking, and not in the window.
:::

::: aberto Complexity or size?
**Why it is open:** Boehm's model uses size; Waterman's interviews point to complexity [@waterman2014, p. 249-254].
**Method:** gather projects with both kinds of data, measuring complexity by the dependencies between parts and by the number of departments that have to authorise.
**Data:** foundation effort and rework, taken from the repository, and not from memory.
**Threat:** large systems also tend to be complex, and separating the two takes many cases.
**What would change the conclusion:** if size alone predicts rework, the simple rule wins, and the theory loses a force.
:::

::: aberto What happens to those who maintain the foundation?
**Why it is open:** the cases we read describe the clash of diaries and the overload [@diana2010, p. 10; @uludag2019, p. 6-7], without following the people.
**Method:** repeated interviews over a year with those who build and those who use the foundation.
**Data:** recognition, promotion, leaving the team, hours outside work, always with consent.
**Threat:** those who have already left are not in the sample, and they are the ones with most to say.
**What would change the conclusion:** if rotation eases the load without making the foundation worse, the single fixed owner loses its defence.
:::

## What would make this lesson change its advice
Three findings would change the text. A study with comparable teams in which preparing everything first gave better results in an unstable setting **as well**. A measurement showing that foundation parts are hardly ever what causes delay, and that the focus should be elsewhere. Or a reliable way of replacing any part at any time, at no cost to those already using it.

## Take this to the next conversation
1. Are we talking about looking far or about building far?
2. What is missing for the next delivery, including what is not code?
3. Which part takes longer than our horizon, and has it started?
4. Which finished part has nobody used?
5. Who was left out of this foundation, and did we choose that or did it only happen?

The last question is the one that appears least in architecture meetings, and the one that most people outside the room would like to hear.
