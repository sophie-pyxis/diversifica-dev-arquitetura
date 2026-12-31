# ideia
## An interaction mode is a promise about how to talk
Saying that two teams "work together" describes very different things. They may spend the morning at the same whiteboard. They may never have spoken and depend on each other a thousand times a day, through a service. They may have a teaching relationship. Naming the mode lets both sides expect the same thing.

::: definicao The three modes
Take a relationship between two teams with a purpose. It is in **collaboration** when both work together, for a defined period, to find out something neither knows alone. It is in **service** (*X-as-a-Service*) when one offers and the other uses, with little conversation and a clear boundary. It is in **facilitation** when one helps the other to overcome an obstacle or to learn, and then leaves. The mode says who does the work, how much conversation to expect and what ends the relationship.
:::

The first part of the definition follows what the authors of Team Topologies publish: collaborating is close, with a lot of exchange and a high cost; serving has little interaction and a low cost; facilitating is temporary and focused [@keyconcepts]. The last sentence is the lesson's own. It adds what is most often missing in practice, the ending.

The mode belongs to the **relationship**, not to the team. The same Maps team can serve Permits in the morning and collaborate with Works in the afternoon. It also belongs to a **subject**: Maps and Works can collaborate on sloping ground and, at the same time, have a service relationship for flat ground. Which types of team exist, and how much each can carry, is the subject of [aula:topologies].

## The question is older than software
People who study organisations have long asked why some dependencies are settled by a written rule and others need people in the same room. One influential formulation came from Van de Ven, Delbecq and Koenig in 1976, and research on software teams still uses it. It separates three ways of coordinating: **impersonal**, through plans, rules and documents; **personal**, from one person to another; and **group**, through meetings. And it ties the choice to three conditions: the uncertainty of the task, interdependence and the size of the unit. When uncertainty grows, rules give way to direct conversation and meetings, as Dingsøyr, Moe and Seim report it [@dingsoyr2018].

Put the three modes beside that list. Service is impersonal coordination: the contract speaks in place of people. Collaboration is group coordination. Facilitation has no exact match, because its aim is different: to change what the learning team knows, so that it needs less coordination afterwards. The correspondence is this lesson's reading.

The consequence is useful. If the 1976 theory is right, **the right mode depends on uncertainty**, and uncertainty changes over time. A fixed mode will be wrong at some point.

## What is missing between the two teams decides the mode
Paul Carlile studied how people from different fields exchange knowledge in the early stages of developing a vehicle. He describes three boundaries, each more complex than the last, and a process for each [@carlile2004]. The explanation of each term below is the lesson's:

- At the **syntactic** boundary, knowledge only has to be **transferred**. The words already mean the same to both sides.
- At the **semantic** one, it has to be **translated**. The same word has different meanings.
- At the **pragmatic** one, it has to be **transformed**. Interests are at stake, and accepting the other's knowledge forces someone to change their own work.

```svg alt="Three numbered bands. A format is missing, and a contract will do. A meaning is missing, and someone has to teach and ask. An agreement is missing, and people have to create together" legenda="Read from top to bottom. At each step the conversation costs more, and what worked on the step above is no longer enough."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><rect x="10" y="14" width="380" height="64" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><circle cx="42" cy="46" r="20" fill="#6aaeff"/><text x="42" y="52" font-size="18" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><text x="76" y="41" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">A format is missing</text><text x="76" y="64" font-size="15" fill="#a9b7c6" text-anchor="start">transfer: a contract will do</text><rect x="10" y="90" width="380" height="64" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><circle cx="42" cy="122" r="20" fill="#facc15"/><text x="42" y="128" font-size="18" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><text x="76" y="117" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">A meaning is missing</text><text x="76" y="140" font-size="15" fill="#a9b7c6" text-anchor="start">translate: teach and ask</text><rect x="10" y="166" width="380" height="64" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="2"/><circle cx="42" cy="198" r="20" fill="#f472b6"/><text x="42" y="204" font-size="18" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><text x="76" y="193" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">An agreement is missing</text><text x="76" y="216" font-size="15" fill="#a9b7c6" text-anchor="start">transform: create together</text></svg>
```

This gives a better test than "we need to align". Ask what is missing.

| What you hear | What is missing | Likely mode |
|---|---|---|
| "I need the plot number in the right format" | A format | Service |
| "They call a plot what we call a parcel" | A shared meaning | Facilitation, or a short collaboration |
| "If their rule changes, we redo six months of work" | An agreement that affects both | Collaboration |
| "We know what to do, but we have never done it" | Practice | Facilitation |

The link between Carlile's boundaries and the three modes is ours. His article came before Team Topologies, and we read only its abstract. The point we carry over is a cautious one: using a contract to settle a clash of interests is like sending a form to an argument.

## A service costs little where the boundary is thin
Why can a service last for years with hardly any conversation? Carliss Baldwin offers an explanation from economics. Picture an organisation's work as a network of tasks linked by transfers of material, energy and information. In some places the network is dense: everything depends on everything. In others little passes, and it is well defined. Baldwin calls these **thin crossing points** and notes that they coincide with module boundaries [@baldwin2007, p. 155].

Turning a transfer into a formal exchange takes three kinds of work: **defining** what passes, **counting** and **compensating** [@baldwin2007, p. 164]. At a thin point, this is cheap. In the middle of the tangle, it costs more than it is worth. Her conclusion is that dense regions should sit in transaction-free zones, where people work without charging for every favour [@baldwin2007, p. 155].

Translated to teams: collaboration is the transaction-free zone, and service is the transaction at the thin point. "Let us become a service" works only if the boundary has already thinned. While it is still thick, a queue forms in which each request needs three meetings to be understood. It has the name of a service, the cost of a collaboration and the deadline of neither.

::: exemplo Defining, counting and compensating the drawing of a plot
**Defining:** the address and the title number go in; the outline comes out with half-metre accuracy. **Counting:** requests a week and response time. **Compensating:** between teams in the same council there is no price, but there is something in return: Works gives two weeks' notice when a project is going to ask for more than twenty plots. If Maps cannot write the first line, it is not yet time to serve.
:::

## A Brazilian thesis came close to the same map by another road
The Team Topologies vocabulary is not the only one. In 2022 Leonardo Leite defended at the University of São Paulo a theory built from interviews with 37 professionals, on how development and infrastructure teams divide themselves. He found four structures [@leite2022, pp. 27 and 43-44]. Two matter here, because they describe interactions:

- **Collaborating departments**: the two groups work closely, with open conversation and shared tasks.
- **API-mediated departments**: the infrastructure team offers a platform, and the other uses it alone.

They are cousins of collaboration and service. The difference lies in what each author wanted. The book proposes a path. The thesis asks what happens to people in each situation. In its sample, the four cases that had fully adopted the platform all had high delivery performance. Among the ten in collaboration, three did [@leite2022, pp. 51 and 57]. In the interviews, open-ended collaboration came with two recurring complaints: overloaded infrastructure people and blurred responsibilities, where nobody knows what to expect from the other [@leite2022, p. 76].

Do not read this as proof that serving is better. The cases are few, chosen for variety, and none of the organisations with a platform had fewer than 200 people [@leite2022, p. 57]. Larger and more mature companies may have both a platform and good performance. What the thesis adds to our subject is a portrait of the cost of a collaboration nobody ended: tiredness, and doubt about who does what.

## Three neighbours that get confused with the modes
**Consultancy is not facilitation.** A consultant may solve the problem and leave with the knowledge. A facilitator measures success by what the other does afterwards.

**A ticket queue is not a service.** If each use requires someone on the other side to read, interpret and reply, there is a person in the way, and their wait is yours. A service in the Team Topologies sense is used with minimal interaction [@keyconcepts].

**Frequent meetings are not collaboration.** Two teams that meet every Tuesday to swap news are informing each other. Collaborating means producing something together, with a result neither would reach alone.

# imagine
## The jigsaw has a picture on the box, and work does not
The three images get the ending of each mode right. The table is cleared when the picture appears, the water keeps running, the teacher lets go of the hand. They also hide important things.

**With a jigsaw, you can see how much is left.** In a collaboration between teams, the picture does not come on the box. It is possible to work for weeks and discover that the pieces came from two puzzles. That is why the end date needs to come with an exit question, as we will see.

**Tap water has people behind it.** The peace of whoever turns the tap is the work of whoever wakes up when the pump fails. A good service makes that work vanish from the sight of those who use it, and often from the sight of those who approve the budget too.

**The swimming teacher can already swim, and the pupil wants to learn.** Between teams, not always. Sometimes the teacher knows only their own pool. Sometimes the person who ought to learn was signed up by somebody else.

# preveja
## We think the will is missing, and it is nearly always the grounding
A team does not take up the practice another team taught. The first explanation to appear is motivation: "they do not want to change". Gabriel Szulanski tested this intuition in a 1996 study that became a reference. He gathered 271 questionnaires on 122 transfers of best practice inside eight companies, hearing those who taught, those who received and a third party [@szulanski1996, pp. 27 and 32].

The three barriers that weighed most were about knowledge. First, the recipient's lack of **absorptive capacity**: without a minimum grounding, people neither recognise the value of what they hear nor manage to apply it. Then **causal ambiguity**: nobody can say why the practice works. Last, an **arduous relationship** between the two sides. The recipient's lack of motivation weighed far less: 0.18, against 0.53 for absorption [@szulanski1996, pp. 35-36].

::: limite The real size of the sample
The weights come from a technique that needs complete answers, and only 87 of the 271 observations entered the main calculation. The author repeated the analysis with 142 and the order of the first three held; he also warned that only those are stable [@szulanski1996, p. 36]. The companies volunteered and were told to prefer transfers in which there had been difficulty [@szulanski1996, p. 32], so the study describes well what gets stuck, and not how often it gets stuck. Everything was measured by opinion.
:::

For your plan, the consequence is concrete. Before you schedule a facilitation, ask what the team can already do alone. If the answer is "hardly any of this", a four-week deadline is a wish.

## A document saves time, and a conversation improves quality
Another common prediction: a good document replaces the conversation. Martine Haas and Morten Hansen examined 182 sales teams in a consulting firm that were preparing proposals for clients. Using ready-made documents **saved time** and did not improve quality. Receiving advice from experienced colleagues **improved quality** and did not save time. The two forms of knowledge did different jobs [@haas2007, p. 1133].

And there was a hidden cost. A document that needed a lot of rework cancelled the saving: the gain from document quality and the loss from rework were almost the same size, 0.36 and −0.40 [@haas2007, p. 1148]. The data come from one company, measured at a single moment and through the teams' perceptions.

The translation to modes is ours. Service is the organised form of the document: excellent for going faster at something already understood. If your trouble is quality in a new problem, a better portal will not solve it.

## Those who offer tend to think it goes better than those who use
Ask both sides of a relationship whether it works. The reasonable prediction is that the answers will be similar, because the facts are the same. In a dissertation at the Technical University of Munich, Niklas Reiter asked a question of this kind about enterprise architecture work in four German companies. On the recommendation index, which runs from −100 to 100, the architects themselves gave 91. The teams that received the support gave −29 [@reiter2019, p. 141].

There are 21 people, and the exact number is worth little. The distance, however, is large enough to change a decision. One modest explanation is that those who offer see the effort, and those who use see the result. Another is that the two are assessing different relationships: one thinks it is facilitating, and the other wanted a service. That is why the review of a card starts with those who use, and those who offer speak afterwards.

## We think relationships end by themselves
Marthe Berntzen and colleagues followed for a year and a half a Norwegian software programme in public transport. They held 37 interviews and observed 118 meetings. Among the events they mapped, they counted what happened to the forms of coordination between teams: meetings, roles and tools [@berntzen2023, pp. 1 and 27].

```svg alt="Thirteen coordination forms created, four adjusted and two ended in a year and a half" legenda="Each block is a meeting, a role or a tool. For every one that ended, more than six were born."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><text x="14" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">coordination forms in a year and a half</text><text x="14" y="70" font-size="15" fill="#e6edf3" text-anchor="start">created</text><rect x="112" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="131" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="150" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="169" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="188" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="207" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="226" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="245" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="264" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="283" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="302" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="321" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="340" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="373" y="71" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">13</text><text x="14" y="126" font-size="15" fill="#e6edf3" text-anchor="start">adjusted</text><rect x="112" y="106" width="14" height="28" rx="3" fill="#facc15" stroke="none" stroke-width="0"/><rect x="131" y="106" width="14" height="28" rx="3" fill="#facc15" stroke="none" stroke-width="0"/><rect x="150" y="106" width="14" height="28" rx="3" fill="#facc15" stroke="none" stroke-width="0"/><rect x="169" y="106" width="14" height="28" rx="3" fill="#facc15" stroke="none" stroke-width="0"/><text x="202" y="127" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">4</text><text x="14" y="182" font-size="15" fill="#e6edf3" text-anchor="start">ended</text><rect x="112" y="162" width="14" height="28" rx="3" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="131" y="162" width="14" height="28" rx="3" fill="#fb8b8b" stroke="none" stroke-width="0"/><text x="164" y="183" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">2</text></svg>
```

Thirteen were created, four adjusted and two ended. The authors explain the build-up by the growth of the programme, which kept gaining clients and teams [@berntzen2023, p. 27]. They also cite the opposite path: in another programme, which moved to autonomous teams, the forms of coordination fell from 27 to 14 [@berntzen2023, p. 27].

The study speaks of mechanisms, not of the three modes, and it is a single case. The clue is useful all the same. Creating a meeting has an owner, a reason and applause. Ending one has none of the three, unless somebody set the date on the day it was born.

## The middle of the deadline is worth more than the end
If a group has six weeks for a piece of work, intuition pictures steady progress. Connie Gersick observed eight real groups, with deadlines from seven days to six months. Each set out from an idea fixed in the very first meeting and followed it, without great changes, until the **exact midpoint** of its time. There a turn came: the group dropped the old approach, looked for help outside and put together the plan that would carry it to the end [@gersick1988, pp. 16-17].

Her reading is that the midpoint works like an alarm clock: it makes people notice that time is limited [@gersick1988, p. 34]. The article presents itself as generating hypotheses, with a single person analysing the data [@gersick1988, p. 36]. Thirty-six years later, Fisher, Jang and Hackman published an experiment in which they tampered with the clock in the room, making it run faster or slower. Groups that changed phase too early or too late did worse than those that changed near the middle. Those that did well stopped for a moment to talk about how they were using their time [@fisher2024].

```svg alt="Timeline of the collaboration between Works and Maps: start in week 14, review in week 17, end in week 20" legenda="The review falls halfway through. There is still time to change course, and something has been learned."
<svg viewBox="0 0 400 196" font-family="system-ui"><rect width="400" height="196" fill="#0f1419"/><path d="M30 96H370" stroke="#a9b7c6" stroke-width="6" stroke-linecap="round"/><circle cx="30" cy="96" r="13" fill="#6aaeff"/><text x="12" y="60" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">week 14</text><text x="12" y="138" font-size="15" fill="#e6edf3" text-anchor="start">start</text><circle cx="200" cy="96" r="13" fill="#facc15"/><text x="200" y="60" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">week 17</text><text x="200" y="138" font-size="15" fill="#e6edf3" text-anchor="middle">review</text><circle cx="370" cy="96" r="13" fill="#f472b6"/><text x="388" y="60" font-size="16" fill="#f472b6" text-anchor="end" font-weight="700">week 20</text><text x="388" y="138" font-size="15" fill="#e6edf3" text-anchor="end">end</text><text x="200" y="176" font-size="15" fill="#a9b7c6" text-anchor="middle">halfway, the plan can still change</text><circle class="pulso" r="6" fill="#ffffff"><animateMotion dur="5s" repeatCount="indefinite" path="M30 96H370"/></circle></svg>
```

Hence the line on the card that says "a 15-minute review in week 17". The collaboration runs from week 14 to week 20, and 17 is halfway. A collaboration with no end date has no middle, and so it has no alarm clock.

# rodar
## The moment to change mode shows in the pace of changes
The short part compared costs when you already know what to build. The interesting case is the earlier one: the contract is still changing. Switching too early means redoing the service with every discovery. Switching too late pays for meetings that no longer teach anything. There is a point in between, and it can be observed.

Call $c$ the weekly hours of collaborating, $m$ those of maintaining the service, $K$ those of building it and $r$ the hours needed to accommodate **one** change to the contract once it is live. Let $\lambda(t)$ be the expected number of changes a week, which falls as the teams learn. If the switch happens in week $s$, the cost up to the horizon $H$ is

$$ T(s) = c\,s + K + m\,(H-s) + r\int_{s}^{H}\lambda(t)\,dt $$

::: teorema The pace rule
If $\lambda$ is continuous and decreasing and if $\lambda(0) > (c-m)/r > \lambda(H)$, there is a single best moment $s^{*}$, and at it
$$ \lambda(s^{*}) = \frac{c-m}{r} $$
The building cost $K$ does not change the moment. It only decides whether switching is worth it.
:::

::: demonstracao Differentiate and look at the sign
The derivative is $T'(s) = c - m - r\,\lambda(s)$, because the derivative of the integral with respect to its lower limit is $-\lambda(s)$. Since $\lambda$ decreases, $T'$ increases. At $s=0$ it is negative, by the first inequality; at $s=H$ it is positive, by the second. A continuous, increasing function that goes from negative to positive is zero at a single point, $s^{*}$. Before it the cost falls, after it the cost rises, so it is the minimum. $K$ disappears on differentiating. Switching pays if $T(s^{*}) < c\,H$, the cost of collaborating to the end, and only in that comparison does $K$ count. $\blacksquare$
:::

The sum is the lesson's own. The reasoning of waiting while information still has value is well known in economics. What it adds is a sign that teams can **count**: how many times, in the last fortnight, the agreed definition had to change.

With 20 hours of collaboration, 1 of maintenance and 40 hours per change, the cut-off is $19/40 = 0.475$ a week. Almost one change every two weeks. Suppose that the pace starts at two changes a week and halves every so many weeks, the "half-life" of the discovery. The horizon is one year, 52 weeks, and building costs 120 hours.

With a half-life of four weeks, you can find the answer without a formula: the pace is 2 at the start, 1 in week 4 and 0.5 in week 8, already close to the cut-off. The table gives three speeds, comparing one switch with another in whole weeks.

| Half-life of the discovery | Best week to switch | Changes a week at that moment | Hours in the year, switching there | Hours in the year, serving now |
|---|---|---|---|---|
| 2 weeks | 4 | 0.50 | 306 | 403 |
| 4 weeks | 8 | 0.50 | 439 | 634 |
| 8 weeks | 17 | 0.46 | 696 | 1,085 |

Never switching costs $20 \cdot 52 = 1{,}040$ hours, in any of the three rows.

```svg alt="Blue curve falling from two changes a week to almost zero over twenty weeks. It crosses the red cut-off line, at 0.475, near week 8, marked switch here" legenda="Follow the blue curve. Above the red line, collaborating costs less than reworking. Below it, serving costs less."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="14" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">contract changes a week</text><path d="M46 34V196H392" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M46 158.0H390" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 6"/><polyline points="46.0,36.0 63.0,61.5 80.0,82.9 97.0,100.9 114.0,116.0 131.0,128.7 148.0,139.4 165.0,148.4 182.0,156.0 199.0,162.4 216.0,167.7 233.0,172.2 250.0,176.0 267.0,179.2 284.0,181.9 301.0,184.1 318.0,186.0 335.0,187.6 352.0,188.9 369.0,190.1 386.0,191.0" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M187.0 158.0V196" stroke="#facc15" stroke-width="2.5"/><circle cx="187.0" cy="158.0" r="7" fill="#facc15"/><text x="384" y="146.0" font-size="15" fill="#fb8b8b" text-anchor="end">cut-off: 0.475</text><text x="112" y="86" font-size="15" fill="#6aaeff" text-anchor="start">the contract settles</text><text x="46" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">0</text><text x="114" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><text x="182" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">8</text><text x="250" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">12</text><text x="318" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">16</text><text x="386" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">20</text><text x="179.03199999999998" y="186" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">switch here</text><text x="218" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">weeks of collaboration</text></svg>
```

Redo the middle row. Switching in week 8, collaborating costs $8 \cdot 20 = 160$ hours, building costs 120, maintaining for 44 weeks costs 44, and 2.9 changes are still expected at 40 hours each, close to 115. The total is 439.

Compare the rows. When discovery is quick, with a half-life of two weeks, it is best to switch in week 4. When it is slow, with eight, it is best to wait until week 17. In all three cases the pace at the right moment is nearly the same, close to half a change a week. The date moves a great deal, and the sign hardly moves. That is why the card in the short part carries both: a date so that nobody forgets, and a condition to decide by.

Look at the last column of the table too, in the bottom row. With slow discovery, serving **now** costs 1,085 hours, more than collaborating for the whole year, 1,040. Publishing too early can be worse than never publishing.

::: limite Where the sum misleads
The numbers are invented, and three things were left out. The service may serve a third team, which greatly raises the value of switching. A change after going live may cost 4 or 400 hours, depending on who already relies on it. And, if nobody records the changes, the pace falls only on paper.
:::

## Two quiet weeks do not yet prove that the contract has settled
The pace rule asks you to count changes, and small counts mislead. Suppose the true pace is still the cut-off, 0.475 a week, and that changes arrive at random, without one setting off another. The chance of going $w$ weeks without any is $e^{-0.475\,w}$, by the Poisson model, the most used for rare and independent events.

| Weeks without a change | Chance of seeing this even at the cut-off pace |
|---|---|
| 2 | 39% |
| 4 | 15% |
| 6 | 6% |

Two silent weeks, then, often happen by luck. For silence to be a strong sign, with less than a 5% chance of being luck, a little over six weeks would be needed. Hardly anyone can wait that long, and nobody needs to. The decision to change mode is reversible, so it is worth acting on a weaker sign and **keeping the count afterwards**: if the service is born and the changes come back, the relationship goes back to collaborating.

The model has a known gap. Contract changes come in groups, because one discovery pulls another. With grouped events, silence misleads even more. One defence is to look at the reason as well as the number: if the last change came from a case that had never appeared before, there are still cases to appear. Another is to provoke the contract: before publishing it, both teams spend a morning trying to break it with last year's strangest requests.

## Teaching has a time to stop too, and it depends on the grounding
In facilitation, the benefit comes later. Suppose that each week of teaching costs 10 hours across both teams, and that mastering the practice is worth 12 hours a week for the rest of the year. Skill grows fast at first and slowly afterwards. The speed depends on what the team already knew and on whose hands are doing the work. Call that speed $a$: after $s$ weeks of practice, the skill is $1 - e^{-a\,s}$. With $a = 0.25$ and ten weeks, that is $1 - e^{-2.5}$, or 92%.

The table compares every possible week to stop within a year and shows the one that leaves most hours gained, once the teaching hours are taken off.

| Team | How much it learns a week | Best week to stop | Skill at that point | Balance in the year |
|---|---|---|---|---|
| Has the basics | 0.25 | 10 | 92% | 444 hours |
| No basics | 0.08 | 16 | 72% | 240 hours |
| Only watches | 0.02 | 6 | 11% | 7 hours |

Three portraits. The team that **has the basics** stops in week 10, already with 92% of the skill, and the year closes with room to spare. The team with **no basics** needs 16 weeks, reaches 72% and gains little more than half as much: Szulanski's missing absorption has turned into hours. The third team only **watches**: the facilitator solves, and the team looks on. The model says to stop in week 6 with almost nothing learned and almost nothing gained.

The third case is the most common when people are in a hurry. Each delivery looks like a success, because the problem was solved. The skill has not moved from one team to the other.

Notice as well that the best moment to stop comes **before** knowing everything. The 8% the first team still lacks costs more in teaching than it is worth. The end of a good facilitation leaves the feeling that it could have gone on.

## How many relationships fit into a week
Collaborating costs time on both sides, and a team has the same hours for all its relationships. If $n$ teams need to understand one another in pairs, there are $n(n-1)/2$ pairs. With four teams there are 6; with eight, 28; with twelve, 66. Doubling the teams more than quadruples the possible conversations.

That is why the useful limit is on **how many collaborations at a time** a team accepts. If each asks for ten hours a week from two people, three collaborations take thirty hours, and a team of five has lost almost a whole person to conversations that looked reasonable one by one. The general subject of work in progress is in [aula:wip]. Here the lesson's rule of thumb is one collaboration at a time, two in a declared case, and the third starts only when one ends.

## A service with people in the middle gets slow before it gets full
It remains to look at the most common case of a service that is not one: the request sent to a queue and answered by a person. Suppose that requests arrive at no fixed time and that each answer takes sometimes more, sometimes less time, on average $1/\mu$. If $\lambda$ requests arrive a day, the load is $\rho = \lambda/\mu$. In the best known queue model, with one person serving and exponential arrival and answering times, the average wait before being served is

$$ W_q = \frac{\rho}{1-\rho}\cdot\frac{1}{\mu} $$

With half the time taken up, a request waits the equivalent of one whole answer. At 80%, four. At 95%, nineteen. The Maps team may answer each request in half an hour and still deliver after more than a working day, with nobody standing idle.

The formula comes from queueing theory, and the subject belongs to [aula:little]. What matters here is what it says about the modes. An automatic service takes the person out of the way of the ordinary request, and that person's load no longer shows in the wait of those who use it. A service by queue keeps the dependence and hides the conversation. That is why the question "how many requests needed a person?" tells a true service from a collaboration carried out in writing, in slow motion.

# linhas
## The relationship card, field by field
The card Maps and Works wrote has five lines. Each answers a question that, left unanswered, becomes a conflict later.

| Field | Question it answers | Weak answer | Answer that works |
|---|---|---|---|
| Mode | What conversation will we have? | "Partnership" | Collaboration |
| What for | What does neither of us know today? | "Align expectations" | How to draw a plot on sloping ground |
| Who and how much | What does this cost a week? | "Whoever is free" | Two people on each side, ten hours in all |
| End | When do we stop, and what would make us stop sooner? | "When it is finished" | Week 20, or three plots in a row without changing the rule |
| Exit | What exists afterwards? | "We carry on together" | Maps offers the drawing as a service |

The **End** line deserves time. It has a date and a condition, and they do different jobs. The condition says when the discovery is over. The date makes sure someone asks. A condition alone allows endless postponement; a date alone forces a stop in the middle of something good. This is the pace rule in team language: three plots without changing the rule is a way of measuring that the contract has settled.

The **Exit** line is the one most often missing. A collaboration can end in four ways, and all are legitimate:

1. **It becomes a service**, because the contract is stable and more people want to use it.
2. **It becomes knowledge**, because one side has learned and carries on alone.
3. **It becomes a single team**, because the exchange never thinned. The boundary was in the wrong place, and the discussion continues in [aula:conway].
4. **It ends**, because the subject turned out not to be worth it. That is a result, and not a failure.

## A service contract also says what it does not do
When the exit is a service, the relationship comes to live in a document. A good contract fits on one page.

::: exemplo Contract for the plot drawing service, version 1 (fictional)
**What it does.** Takes an address and a title number. Returns the outline of the plot with half-metre accuracy.

**What it does not do.** Sloping areas steeper than 30%. For those, open a conversation.

**Promise.** Nine out of ten requests answered within a minute, from 7 am to 7 pm.

**Change.** A new field may appear without notice. A field that goes is announced eight weeks ahead.

**When something fails.** Incident channel, answer within thirty minutes during those hours.

**Who looks after it.** The Maps team. Reviewed every quarter with those who use it.
:::

The second line is the most valuable. A service without a written limit invites everyone to bring the odd case, and each odd case is a collaboration in disguise. The line sends the case to the right mode. The fifth line recognises something field research has found: even with an automatic platform, teams talk in order to solve incidents, ask for new things and clear up doubts. Leonardo Leite observed this in his thesis at the University of São Paulo and concluded that decoupling the teams does not mean an absence of collaboration [@leite2022, p. 56]. How to write the promise in numbers is in [aula:slo].

The contract describes the service. Skelton and Pais extend the idea to the whole team and call the result a team API: what it owns, how it announces a change, where to ask a question, how it prefers to work, what it is working on now and what comes next [@skelton2019, ch. 3]. The plot service has documentation. Does the Maps team? One page will do, and the test is cheap: Zuleica asks Works to use the page for a week without ringing anyone in Maps. Each call that happens all the same is a missing line. It is a proposal by the authors of the book, not a measured result.

## The law has already seen that the contract explains only part
The word contract comes from law, and law has a surprise about it. In 1963 Stewart Macaulay went to ask companies how they really used contracts. He found people who described well **what** would be delivered and planned little for what to do if something went wrong. He also found that companies seldom turned to the law to adjust the relationship or settle disputes [@macaulay1963].

One scene in the study is almost that of our Maps and Works. The buyer sends the order with its own rules printed on the back. The seller accepts on its own form, with other rules on the back. Nobody reads the backs. Both file the paper and believe they have agreed on everything. Ten of the twelve purchasing agents interviewed said this was frequent [@macaulay1963, p. 7 of the reprint]. Law teachers call the situation the battle of the forms.

The study is old, from one state in the United States, and centred on manufacturing. It does not say that contracts are useless. It points out that they work by leaning on something unwritten: the interest in going on doing business and the habit of telephoning before fighting.

Macaulay also offers a scale that helps to review any card. Each subject in an agreement can be at one of four degrees of planning [@macaulay1963, p. 4 of the reprint]:

| Degree | How it appears between Maps and Works |
|---|---|
| Agreed explicitly | The response time is written down |
| Understood by both, without being written | Nobody asks for a drawing on the eve of a holiday |
| Each supposes one thing, and has not said so | Maps thinks slopes are out; Works thinks they are in |
| Nobody has thought about it | What happens if the person who knows goes on leave |

The third degree is the dangerous one, because it looks like the second. To find it, ask each team to write alone the answer to three questions: what is out, what happens when it is late and who tells whom. Compare the sheets.

For services between teams, two precautions follow. The first is to read the back together, that is, what the service does not do and what happens when it fails. That is where disagreement lives, because the front always looks good. The second is not to trade the relationship for a document. A perfect contract between teams that have never spoken breaks at the first case it did not foresee.

## Facilitating well means withdrawing help at the right pace
Education has studied for decades what teams call facilitation. The term used is **scaffolding**, the support put up around a building and taken down once it stands. Janneke van de Pol, Monique Volman and Jos Beishuizen reviewed ten years of this research and found three features common to the various definitions [@vandepol2010, pp. 274-275]:

- **Contingency.** The help adapts to what the person knows now. That is why it starts with a diagnosis.
- **Fading.** The support decreases over time, at the learner's pace.
- **Transfer of responsibility.** In the end, the learner answers for the task.

The authors warn that an isolated technique, such as demonstrating or asking questions, becomes scaffolding only when all three are present. The few studies of effectiveness suggest that it works, and the field's main obstacle is measurement [@vandepol2010, p. 271]. The research is about students in classrooms. Using it for teams is an analogy, and a more precise one than "let us give them some training".

The plan below applies the three ideas. It is the lesson's suggestion, for the case of Accessibility and Works.

| Weeks | Who does it | Who helps | How to know you can move on |
|---|---|---|---|
| 1 | Works reviews a project alone | Accessibility only observes | The diagnosis exists: three mistakes that recur |
| 2 and 3 | Accessibility and Works review together | They take turns holding the pen | Works explains the reason for each correction |
| 4 and 5 | Works reviews | Accessibility comments afterwards | Fewer than two comments per project |
| 6 | Works reviews and teaches another team | Accessibility only answers questions | Two weeks without a new question |

The first row tends to cause surprise: starting by letting people get it wrong. Without it, the facilitator teaches what they like teaching.

## The person on loan whom nobody returned
The collaboration between Works and Maps ended in week 20, as the card said it would. The contract came out, and the service for slopes is live. One thing remains that the card hadn't foreseen: **Ciro**.

He belongs to Maps and spent six weeks in the Works room. In week 26, he is still there. Davi, from Works, explains that it is "because of a few last cases". Zuleica, who leads Maps, raises tickets for her own member of staff.

Somebody asked Ciro. His answer is the best description of the problem:

"In Works, I sort out a slope and see the school standing. In Maps, I go back to the queue of flat plots. Davi calls me 'our Ciro'. Zuleica calls me 'the Ciro who is with Works'. On Tuesdays I have both team meetings. My appraisal is Zuleica's, and she doesn't see what I do; the one who sees it is Davi, who doesn't appraise me. If I say I want to go back, Works thinks I've deserted. If I say I want to stay, Maps thinks I've already gone."

### Everybody has a good reason not to speak
Davi gained an excellent person without asking for a post, and the school on the hill opens in August. Zuleica has four people for the work of five. She said nothing because "Ciro was happy", and because asking for him back seems petty between colleagues in the same city council. Nádia, who coordinates the teams, took the relationship off the register when the mode ended, and the person came off with it. No board shows Ciro.

Research looks at people who live on the boundary. Andreas Richter and colleagues studied 53 work groups in five health care organisations. When the people who acted as bridges identified strongly with their own group **and** with the whole organisation, relations between the groups were more productive; the first tie without the second didn't have the same effect [@richter2006]. Jennifer Marrone, Paul Tesluk and Jay Carson found the other side: crossing boundaries increased role overload for the **person** who crossed. At the level of the team, where many people shared that task, overload was lower [@marrone2007].

We read the abstracts. The groups aren't technology teams, and these are associations. Together, they suggest two things for the card: a bridge needs a reason larger than either bank, and a bridge made of one person gets tired.

### Who decides about Ciro?
Davi and Zuleica can settle it between them, and will probably settle it in silence, again. Ciro can choose alone, and his choice will look like a betrayal of one of the two. Management can send him back tomorrow, and the school loses a month.

Nádia called the three together for half an hour and put the question in the right order. First, the work: what does Works still need from Ciro? Seven cases, until 15 August. Then, the bill: Maps has been 40 hours a week short for six weeks. Only then, the person: "Ciro, what do you want to do after August? You don't have to answer here."

They agreed three lines. Ciro stays until 15 August, and that date is on the register. On Fridays, someone from Works solves a slope case with him alongside, so that the room no longer needs a Ciro. By then, Davi writes the part of the appraisal that only he saw.

**The price.** Works paid with half a day a week of an engineer. Zuleica discovered that part of Maps's queue existed because she had avoided a conversation. And Ciro answered two days later that he would like to move to Works. It became a transfer request, with a post and rules, and Maps may lose him for good. That was what Zuleica feared when she decided not to ask.

::: exercicio Return, transfer or renew
Someone from your team has been on loan for four months, with no date. Write the message to the other team's manager, in up to five sentences, and the question you ask the person, in private. Neither may sound like calling in a debt.
:::
::: solucao
To the manager: "Inara is good for your team, and I left the date blank in March. That one is mine. Today our queue has 60 requests, and half of them were hers. What do you still need from her, with a name and a deadline? I suggest we fix a date by Friday and choose who will learn what she does." To Inara: "You don't have to pick a side for my sake. What do you want to be doing a year from now, and what has the loan given you that doesn't exist here?"

**Marking, from 0 to 5.** Starts with the work still to be done, and not with who owns the person (1). Admits their own part in the silence (1). Shows the cost with a number (1). Asks the person in private, without demanding loyalty (1). Settles a date and who learns the work (1).
:::

**One step up.** A principal adds a line to the collaboration card: "who goes back, when, and who appraises them meanwhile". A director looks at what made the loan so comfortable. Asking for a post at the council takes five months and three signatures. Asking for "Ciro for a few weeks" takes a phone call. While the honest path is the most expensive one, departments will hire through the corridor, and the most generous people will be the currency.

## Ending is a handover, and handovers have a technique
At the last meeting of a collaboration, someone says "so that's that", and the knowledge leaves with the people. Hospitals face this moment every day, when one shift hands its patients over to the next, and they have studied how to do it better.

The I-PASS programme organises the handover into five parts: severity of the case, patient summary, list of actions, what may happen and what to do if it does, and the **synthesis by the receiver**, who repeats in their own words what they understood. In a study with 32 hospitals, with training and eighteen months of support, handover-related adverse events reported by residents fell by 47%. The presence of all five parts in spoken handovers rose from 20% to 66% [@starmer2022].

::: limite Why to read this with care
The design compares before and after, with no hospitals drawn at random to stay out, and the events were reported by the same people who did the handovers. Some of the authors have consulted for a company that sells the method, and the article declares it. Nor is a medical shift a software project. What carries over well is the structure.
:::

The version for teams, with the same five questions, fits on half a page:

| In the hospital | At the end of a collaboration |
|---|---|
| Severity | What breaks if this stops tomorrow? |
| Summary | What did we find out, and what did we try that did not work? |
| Actions | What is still to be done, with a name and a date? |
| If it happens | What sign would tell us the contract has to change again? |
| Synthesis by the receiver | The other team explains, without reading, how it will use it |

The last row is the one teams skip. Asking "is that clear?" produces a yes. Asking the other team to explain produces the doubt nobody had noticed. The second row has a rare part: what did **not** work. Without it, the next team tries it again.

## Paulo Freire had already asked the uncomfortable question
There is a Brazilian tradition that looks at facilitation from the side of those who receive it. In 1968, exiled in Chile, the educator Paulo Freire wrote *Extensão ou comunicação?* (Extension or communication?) about the work of agronomists with peasant farmers in the land reform. Thelmely Torres-Rego, who analyses the work, shows the centre of the argument. The word *extension* supposes that someone extends their knowledge to those who lack it. For Freire, this idea carries transmission, donation and cultural invasion, and treats the other as an object. True educational work is **communication**: both sides lean over the same problem, and both leave knowing more [@torresrego2022, pp. 87-88]. We read the analysis, and not the book.

The parallel with technology teams has limits. A product team is not a farming community, and the power at stake is different. The question, however, travels well. Much facilitation arrives with the practice ready, the dashboard ready and the adoption target ready. Those who receive it know the floods in the neighbourhood, the resident without a postcode, the reason for the workaround everybody wants to remove.

Szulanski and Freire disagree in a helpful way. For Szulanski, transfer gets stuck because the recipient lacks grounding. For Freire, the very idea of transferring is born crooked, because it erases what the other knows. If the practice is well defined and the problem is the same in both places, Szulanski's question is the better one. If the recipient's context changes the practice, Freire's avoids an expensive mistake: teaching to perfection the solution to a different problem. One test serves both: in week 3, what has Accessibility learned from Works? If the answer is "nothing", the facilitation has become a delivery.

## The objection from game theory: announcing the end can cool cooperation
This lesson insists on setting the end. There is a serious argument against it. If both sides know when the relationship finishes, why make an effort in the last week? And, knowing the other will not make an effort in the last one, why make it in the one before?

::: teorema With a known end, cooperation unravels from back to front
Two teams repeat the same situation $N$ times. Each time, saving effort pays more to whoever saves it, whatever the other chooses. If both are rational, know that the other is, and know $N$, nobody cooperates in any round.
:::

::: demonstracao From the last round to the first
In round $N$ there is no future to reward anything, and saving effort pays more. Both save it. In round $N-1$, what will happen in $N$ is already settled and does not depend on what is done now. So the choice reduces to that of the round on its own, and again both save effort. The same argument holds for $N-2$, and so on back to the first. $\blacksquare$
:::

This is the **backward induction** argument, classic in the repeated prisoner's dilemma. Matthew Embrey, Guillaume Fréchette and Sevgi Yuksel gathered the earlier experiments and ran a new one to see whether people act like this. The picture is in between. At first many people cooperate, and they cooperate more when the horizon is long and when cooperating is worth a lot. With experience, people learn to cooperate **until near the end** and to stop a little earlier each time. The unravelling exists and is usually slow [@embrey2017].

The theory also shows the way out. If the relationship may go on, with chance $\delta$ of another round, cooperating holds when the future weighs enough. Call $R$ the gain per round when both cooperate, $D$ that of whoever takes advantage once and $P$ the gain after trust is gone, with $D > R > P$. Always cooperating yields $R/(1-\delta)$. Betraying yields $D + \delta P/(1-\delta)$. The first option wins when

$$ \delta \ge \frac{D-R}{D-P} $$

With $R=3$, $D=5$ and $P=1$, invented numbers, the cut-off is 0.5. Now read the terms as teams. The end of **one** collaboration is not the end of the relationship. Maps and Works remain in the same council, and there will be another subject. What cools cooperation is an end with no afterwards. That is why the card has an exit line beside the end line: it keeps the future in the conversation.

The objection leaves two practical recommendations. Put the tasks that need the most effort from both sides before the halfway point, and keep the end for the handover. And be wary of collaborations between groups that will never meet again, such as an outside consultancy in the last week of its contract. There the date alone works against you.

## The passages between modes, including the ones back
Texts on the subject tend to draw a single path: collaborate, then serve. In practice, the way back matters as much as the way there.

| From | To | The sign | The risk of ignoring it |
|---|---|---|---|
| Collaboration | Service | The contract changed less than the cut-off in the last fortnight | A meeting that no longer teaches anything |
| Service | Collaboration | Requests outside the contract exceed one in five, for a month | A queue of exceptions treated as a queue of requests |
| Service | Facilitation | The doubts are always the same three | A support desk that answers for ever |
| Facilitation | None | Two weeks without a new question | Help that becomes dependence |
| Collaboration | A single team | Two renewals for the same reason | Two teams paying for a wrong boundary |

The numbers in the table are the lesson's starting points, and not measurements from a study. Replace them with your own after watching for a quarter.

For the first row of the table, the book gives a short criterion: collaborating is expensive, and collaboration that continues has to justify itself by what it discovers, the capability it builds or the gap it covers [@skelton2019, ch. 8]. Take that to the calendar. For each weekly meeting between two teams, ask: what are we still discovering here?

Going back from service to collaboration meets resistance, because it looks like a step backwards. A model by Sendil Ethiraj and Daniel Levinthal helps to defend it. They simulated the adaptation of systems divided into parts. Dividing too little makes the search slow and may lock the system into a poor solution. Dividing **too much** is worse: the parts ignore the links that still exist, change in cycles and stop improving [@ethiraj2004]. It is a simulation, and other results in the same article change when whole parts can be swapped. Even so, the message fits what teams live through: a contract published over a link nobody has understood hides the problem instead of solving it.

# quebre
## A ready service that hardly anyone managed to use
The British government offers a documented case, with figures from an independent auditor. The central digital service, GDS, created **Verify**: a single way for people to prove who they are in order to use public services online. It was the perfect design of a service in this lesson's sense. One team builds, everyone uses, nobody repeats the work.

In 2014 the expectation was to have more than a hundred departmental services connected by 2016. In October 2016 the forecast fell to 43 by April 2018. In February 2017 there were **12**, and nine of them kept another way in open [@nao2017, p. 42].

What went wrong? The National Audit Office lists causes that speak of a boundary. People were not always able to register. Even with a valid registration, some departments could not match the identity they received with their old records. The contract delivered a verified identity, and what the departments needed was to recognise a person who was already in their systems. They ended up paying for new data-matching software, and GDS did not track how many identities were accepted on the other side [@nao2017, p. 43].

The auditor's main lesson fits our vocabulary. GDS could have done more at the start to understand how existing services identified their customers and held their data [@nao2017, p. 45]. Collaboration before the service was missing. The boundary looked thin from the centre, and was thick from the departments.

::: limite What this case does not prove
One case does not show that central services fail. The same report mentions smaller GDS platforms, such as the one for sending messages, and the auditor concentrated on Verify because of its size and risk. There were also causes unrelated to interaction, such as the general delay in digital services and the price incentives. And the report is from 2017: it describes that moment, and not what came later.
:::

## Those who talk little find quickly and move slowly
The best evidence we found on distance between teams and delivery time comes from research on networks. Morten Hansen studied 120 new-product projects in 41 divisions of a large electronics company. He measured how close the relations between divisions were and how long each project took to reach the market [@hansen1999, p. 82].

The result has two halves. **Weak** ties, with rare contact, helped to find useful knowledge elsewhere. When that knowledge was not very complex, projects moved faster. When it was highly complex, weak ties slowed them down, because transferring something hard to write down called for closeness [@hansen1999, p. 82].

Read it again with the three modes in hand. For what is plain and documented, keeping a distance is an advantage: it saves the time of cultivating relations. For what is complex, distance charges in months. The study does not speak of modes, and the bridge is ours. It offers what the book does not have: a measure of time and a condition that reverses the sign.

The caution is the author's own. The effect was measured on development time, and may be different for cost or for product quality [@hansen1999, p. 106]. It is a single company, in the 1990s.

## The book proposes, and research has not yet tested it
Team Topologies is the origin of the three names. The book is by two experienced consultants, gathers company cases and proposes a vocabulary. What is known about how effective it is?

A research group from Brazil and Spain published in 2023 a paper presented as the test of a theory about DevOps team structures, with a positive result: of the 34 hypotheses generated, 11 were examined in depth. Read the method with care. The data for the confirmation came from chapters of the Team Topologies book itself and from an interview with Manuel Pais, one of the book's authors, who also signs the paper [@alves2023, pp. 1 and 13-14]. It is a useful exercise in consistency between two theories. It is not an observation of teams.

From the same paper comes, on the other hand, a valuable remark from Pais: to imagine that everybody should collaborate with everybody is naive, because collaborating is expensive, reduces the teams' capacity and works as an investment, which needs participants, a reason and a measurable aim [@alves2023, pp. 21-22].

Leite's thesis marks the difference carefully. The book says how things **should** be; his research summarises how they **are**. In the 37 interviews, mostly with people on teams in Brazil, teams that gave technical support to others did exist. What did not appear was the deadline for leaving, which Skelton and Pais recommend [@leite2022, p. 63]. The set end that this lesson defends is therefore a recommendation with good reasons, and not a portrait of what companies do.

A review published in 2026 looked at the neighbouring field, platform engineering. It gathered 88 sources and counted fewer than a dozen peer-reviewed papers, in reputable venues, that deal with the subject directly. The rest comes from foundations, vendors and market surveys [@anjum2026]. The review has a single author, who worked at a company, as the paper itself declares, and it acknowledges vendor bias in the sources.

## Twelve teams that stopped meeting because they already knew one another
A software programme for a public body, called Omega in the research, ran from 2008 to 2012 and at its peak had 12 teams in parallel, with 175 people. Dingsøyr, Moe and Seim reconstructed what happened to its coordination [@dingsoyr2018].

At the start there were forums and scheduled meetings of every kind: gatherings of leads, lunchtime seminars, technical discussions. The main gain, people say, was finding out **who knows what**. After that, several meetings were no longer needed. Anyone who needed something went straight to the person, or gathered three colleagues at the board. The authors read the scheduled meetings as a condition for the spontaneous conversations that came later.

The case corrects a possible exaggeration in this lesson. The early collaboration bought something that appears in no contract: relationships. If someone had banned the meetings for lack of a "product", the programme would have lost its map of people. At the same time, it confirms the main idea: the meetings ended once they had done their job.

Context matters. Everyone shared an open space, and the data were collected after the end, with group interviews about a programme chosen because it was considered successful [@dingsoyr2018]. In remote teams, the passage from the meeting to the corridor conversation does not happen by itself.

## A Brazilian case in which the roles vanished and came back
Brasil Participativo is the federal government platform on which anyone can propose and vote on public policies. It was developed jointly by a laboratory at the University of Brasília and the Office of the President. Bruna Pinos de Oliveira, who took part in the project, studied three phases of it in a 2026 dissertation [@oliveira2026].

In the first phase, in 2023, the team was small and was finding out what the platform could do. There was one workflow and one map of roles for everybody. In the second, the project grew, and those agreements were no longer applied or became incomplete: each group came to have its own board and its own plan. In the third, from 2025, the workflow and the map were redone, a single board came to hold the tasks of every team, and planning was joint again [@oliveira2026, pp. 52-56].

One person on the project says that communication used to run directly through a messaging app, and that with the integrated board everything was in sync [@oliveira2026, p. 54]. In the same phase a team with an enabling role appeared: technical writing, which documented the platform and helped federal bodies to create their own processes. The repeated request became teaching, and other teams were free for what only they could do.

::: limite What this case allows us to say
The author assessed her own project, although she took each result to groups of participants, who corrected several of her classifications for the worse. Many things changed at once between the phases, including size and purpose. The study does not use the three modes. The reading that discovery, growth without agreement and the return of agreement tell the story of a mode that changed without notice is ours.
:::

## Does the platform help the person and hinder delivery?
The 2024 DORA survey asked about internal platforms, the most common form of service between software teams. Those who used one had individual productivity 8% higher and team performance 10% higher. In the same data, delivery throughput was 8% **lower** and the stability of changes, 14% **lower** [@dora2024, p. 49].

Two results touch our subject. Where people could do their tasks without depending on an enabling team, productivity was 5% higher [@dora2024, p. 51]. And where they were **required** to use only the platform for everything, throughput fell by 6% [@dora2024, p. 53]. A service used without a conversation helps. A service that forbids the conversation and the alternative does not.

The authors themselves offer more than one explanation and do not choose. One of them reverses the arrow: teams with a lot of instability and burnout may create platforms precisely to try to get out of that situation [@dora2024, p. 54]. It is a questionnaire answered by professionals at a single moment, and 89% said they used some platform, broadly defined [@dora2024, p. 50]. Treat the percentages as a clue to direction.

## What each mode does badly when it succeeds
The most discussed risks are those of failure. The least discussed come from success.

**A successful service can leave its users without knowledge.** Leite recorded, in three or more interviews each time, that the platform became magic to developers: too much trust, blame on the platform for any error and difficulty in solving what belonged to their own program. He also recorded that people ended up with knowledge closely tied to that company, which is bad for them, and not for the company [@leite2022, p. 78]. The strategy found was to decide, case by case, how much of the inner workings to show.

**A successful collaboration creates two irreplaceable people.** The new knowledge lives in the pair that made the discovery. When it breaks up without a record, the second team that needs it starts from zero.

**A successful facilitation disappears from the reports.** The result shows up in the other team's figures. In appraisals based on delivery, the person who teaches is left with an empty list. If the organisation wants facilitation, it has to count it by what the helped team started doing, and recognise the name of whoever helped.

## Who loses from the choice of mode
Choosing the mode also hands out cost and power, and the distribution is rarely discussed.

"You are a service now" can be a polite way of transferring work without transferring people. The team that serves comes to answer for availability, doubts and old versions, for an indefinite time. If building was budgeted and maintenance was not, the bill arrives as on-call nights.

"Let us collaborate" can be imposed by whoever is stronger. If one side sets every agenda and the other redoes the work after each meeting, the right name is an order.

"Let us facilitate" can sound like a diagnosis of incapacity. Inês Goldberg, in a 2025 dissertation with a review of 106 articles and 21 interviews with project managers in Brazil, found, among the elements linked to knowledge transfer, being able to speak openly and to ask for help [@goldberg2025]. Where asking for help counts against a person, no teaching plan works. We read the abstract of the work.

One practical way of keeping the balance is to ask both sides, separately, at the halfway review: who is paying more for this relationship, and was that agreed?

# agora
## On Monday: one hour for the map of relationships
This plan fits into an hour, with one person from each team.

1. **Ten minutes, separately.** Each team lists whom it relates to and writes, for each relationship, the mode, the reason and the end. Without agreeing beforehand.
2. **Ten minutes, putting them together.** Lay the lists side by side. Mark the relationships only one side listed and those with different modes. They are the first to talk about.
3. **Fifteen minutes, on the collaborations.** For each one: how many times did the agreed definition change in the last two weeks? If nobody knows, start noting it today.
4. **Fifteen minutes, on the services.** How many of last month's requests needed a conversation? If it was more than one in five, the contract has a hole.
5. **Ten minutes, for the cards.** Write the card for the two most expensive relationships. The others wait until next week.

Doing step 1 separately matters. If the teams write together from the start, the difference in mode vanishes from the sheet and carries on in the routine.

**When not to use the three names.** Two teams that sit side by side and settle things in five minutes need no card. In a crisis, first the incident is solved; the mode is written down afterwards. And if the trouble is that one team has work for twice as many people, no mode fixes that: the conversation is about capacity.

## The fifteen-minute conversation when the modes do not match
Step 2 nearly always finds a relationship in which each side wrote a different mode. The temptation is to argue about who is right. Both are, each with their own sheet. This script helps to get out of the deadlock, and the lines are examples.

1. **Read aloud what each side wrote**, without comment. "We wrote service, with a queue and five days." "We wrote collaboration, every Tuesday."
2. **Each side says what it expected and did not get.** "We expected one of you in the room." "We expected complete requests in the queue." The difference stops being one of character.
3. **Ask what is missing.** A format, a meaning, an agreement or practice? If the two sides give different answers, keep the more expensive one: treating a doubt about meaning as if it were about format costs more than the reverse.
4. **Choose the mode for the next thirty days**, and only for those. A short period lowers the fear of getting it wrong.
5. **Say aloud who pays.** "That is ten hours a week, six of ours and four of yours." If the sum does not work for one side, the next meeting is with whoever decides priorities.

Avoid two common endings: "let us see how it goes", which hands the relationship back to habit, and the mode chosen by the most senior person in the room, which the teams will follow on the sheet and work around during the week.

## A completed register of relationships
The register below is Santa Aurora's, after the conversation in week 14. It fits on one screen, and only one person needs to keep it. The data are fictional.

| Relationship and subject | Mode | Weekly cost | Decision date | What decides | Planned exit |
|---|---|---|---|---|---|
| Permits and Maps, flat plot | Expired collaboration | 20 h | Week 15 | Has the contract changed in the last month? | Drawing service |
| Works and Maps, sloping plot | Collaboration | 10 h | Week 20, review in week 17 | Three plots without changing the rule | Service, version 2 |
| Permits and Cloud, hosting | Service | 1 h | End of the quarter | Requests outside the contract | Carries on |
| Works and Accessibility, projects | Facilitation | 8 h | Week 17 | Fewer than two comments per project | Works carries on alone |

Read the table by the cost column. Maps spends part of thirty hours a week on two collaborations, which explains why the team looks slow at everything else. The **decision date** column exists even for the service, which does not end: on that date the contract is reviewed. And notice what the register does not have: a colour, a score or a percentage of health. Anyone who wants to know how a relationship is going asks the two teams.

The register ages too. If for two quarters in a row nobody takes a decision by looking at it, close it. It is a relationship like the others.

## Exercises

::: exercicio 1. Give it a name
Say the most likely mode and what is missing between the teams: (a) Finance asks the Data team every week for the same list, with different filters; (b) App and Security do not yet know how to authenticate people who have no mobile phone of their own; (c) a new team needs to write tests and never has; (d) two teams disagree about who should keep the resident's address.
:::

::: solucao
(a) Service: a format is missing, with the filters as part of the request. (b) Collaboration: nobody knows the answer. (c) Facilitation: practice is missing. (d) None of the three solves it alone. Interests are at stake, Carlile's pragmatic boundary. A short collaboration can draw up the options, and the decision needs someone with authority over both; see [aula:board].
:::

::: exercicio 2. Your team's cut-off
Collaborating costs 12 hours a week, maintaining the service will cost 2, and each change to the contract after going live costs 25 hours. What is the cut-off? In the last four weeks the definition changed 3, 2, 2 and 1 times. Is it time to switch?
:::

::: solucao
Cut-off: $(12-2)/25 = 0.4$ changes a week. The observed pace fell from 3 to 1, and is still above the cut-off. Not yet. If it goes on falling, a fortnight with at most one change will give 0.5 a week, close to the limit, and that will be the moment to draft the contract. Four numbers are few for estimating a pace, so agree a date as well, to decide with whatever you have.
:::

::: exercicio 3. And if the repair were cheap?
In the previous exercise, the team finds a way of changing the contract that takes 5 hours instead of 25. What happens to the cut-off? What does that say about technique and organisation?
:::

::: solucao
The cut-off rises to $10/5 = 2$ a week. The current pace, 1, is already below it, and serving now is better. A technical improvement, such as accepting two versions of the contract at the same time, changed the right moment for an organisational decision. Those who hold the two conversations in separate rooms lose that option.
:::

::: exercicio 4. The third user
Maps built the service for Permits, with 120 hours of building and 1 hour a week. The collaboration with Permits used to cost 4 hours a week. In week 10, Works starts using the service too, and the collaboration with Works used to cost 6 hours. In which week does the service pay for itself? Compare with the situation without Works.
:::

::: solucao
Without Works, the saving is 3 hours a week, and the service breaks even in week 40. With Works, up to week 10 the accumulated saving is 30. There are 90 to go. From then on the saving is $3 + 6 = 9$ a week, assuming that maintenance does not grow: another 10 weeks. It breaks even in week 20. The second user cut the time in half. The assumption about maintenance is the most fragile: each new user brings doubts and requests.
:::

::: exercicio 5. Prove the rule in reverse
Suppose the pace of changes **increases** over time, because the environment is becoming more unstable. Is the point where $\lambda(s) = (c-m)/r$ still the best moment to switch?
:::

::: solucao
No. With $\lambda$ increasing, $T'(s) = c - m - r\lambda(s)$ is decreasing: it starts positive and becomes negative. The point where it is zero is a **maximum** of cost, the worst moment. The minimum sits at one of the ends: switch now or never. Compare $T(0)$ with $c\,H$. The lesson: before applying the rule, check that the discovery really is converging. If changes are growing, the trouble is the environment or the boundary, and waiting does not help.
:::

::: exercicio 6. The weight of what comes after
In the repeated game of the "Line by line" part, with $R=3$, $D=5$ and $P=1$, cooperating holds when $\delta \ge 0.5$. (a) What happens to the cut-off if taking advantage of the other yields 9 instead of 5? (b) An outside consultancy is in the last week of a contract with no renewal. What value of $\delta$ describes the case, and what would you change? (c) Why does the same argument weigh less between two teams in the same company?
:::

::: solucao
(a) The cut-off rises to $(9-3)/(9-1) = 0.75$: a greater temptation demands a likelier future. (b) $\delta$ near zero, below any cut-off. Two changes help: paying part of the fee after the handover, once the receiving team can explain and use the work alone, or bringing the handover forward, while there is still work to do together. (c) Because the relationship continues on other subjects, reputation travels and there is a shared management. The $\delta$ that counts is that of the whole life together, and not that of one collaboration. The caveat: in companies with high staff turnover, it falls too.
:::

::: exercicio 7. A qualifying question
Jacarandá Hospital, fictional, created a Data team that serves eight clinical and administrative teams. Data for one half-year, invented: 420 requests; 95 outside the contract; median response time of 2 days inside the contract and 19 outside it. The intensive care team says that "the service does not work" and accounts for 60 of the 95 requests outside the contract. The Data team says that "intensive care does not read the documentation". One person from intensive care spent four weeks with Data in March; that month, requests outside the contract from intensive care fell from 12 to 3, and were back to 11 in May. Management wants to force everyone to use only the portal. Write a recommendation of up to two pages, with what the data support, what is still unknown and how you would find out.
:::

::: solucao
**More than one answer can be defended.** What is assessed is the reasoning.

*What the data show.* 23% of the requests are outside the contract (95 of 420), and 63% of those come from a single team. Without intensive care, there would be 35 requests outside the contract. The portal serves seven teams well. The overall average would hide that.

*What the March visit suggests.* The fall lasted while the person was there. Two readings: there was learning that they could not carry to the rest of intensive care, or there was someone making the requests from inside, without their being counted. The first calls for facilitation with more people; the second, for a collaboration to change the contract. The number does not separate the two.

*Defensible recommendation A.* Open a six-week collaboration between Data and intensive care on the requests outside the contract, with a review in the third, and two possible exits: a new contract for critical beds, or a data team inside intensive care. Keep the service for the rest.

*Defensible recommendation B.* First classify the 60 requests by type, in one week. If three types cover the majority, change the contract straight away, without a long collaboration.

*What does not hold up.* Forcing the use of the portal. The DORA survey linked exclusivity to lower throughput, and here the obligation would only take the 95 requests out of the count: they would turn into spreadsheets and telephone calls. In intensive care, that is a risk to patients.

*To find out more.* Ask two people to classify the 60 requests separately. Ask the person who went back what they stopped being able to do. See whether the time outside the contract changed in March.

*Marking criteria (10 points).* Isolate the effect of intensive care (2). Give both readings of March (2). Link the mode to what is missing between the teams (2). Set an end and an exit (1). Reject the obligation with an argument, and not only with a citation (1). Say which data would change the recommendation (1). Recognise the cost to intensive care and to Data (1).
:::

## A research project that fits into one semester
**Question.** Do relationships with a set end finish more often, and finish better, than relationships without one?

**Method.** In an organisation with at least twenty collaborations under way, draw half at random to receive the card with an end, a condition and a halfway review. The other half carries on as it is and receives the card later. Follow them for sixteen weeks.

**Data.** How many ended or changed mode by a recorded decision; weekly hours declared by both sides; contract changes per fortnight; and, eight weeks after the end, whether what was discovered is still in use, and by whom.

**Threats to validity.** Teams talk, and the card spreads to those who were not drawn. The answer about hours changes because someone asked. Ending is not the same as ending well, and that is why the last piece of data is indispensable. Twenty relationships show only large differences: treat it as a pilot study and say so in the title.

# lembrar
## What is firm and what is a bet
| Claim | Support | How far to trust it |
|---|---|---|
| When uncertainty grows, rules give way to conversation | Classic research on organisations, taken up again in software | Good, in general |
| Transferring a practice gets stuck more for lack of grounding than of will | One study with eight companies that chose difficult cases | Medium |
| Documents save time and advice improves quality | 182 teams in one consulting firm | Medium, in one industry |
| Distance between teams speeds up what is not complex and slows down what is | 120 projects in one electronics company, in the 1990s | Medium, about time |
| Forms of coordination build up | One long case, and another in the opposite direction | A clue |
| Groups change course halfway to the deadline | Eight groups, and a recent experiment that supports it in part | Medium |
| The three modes improve delivery | The authors' experience and accounts | Open |

The last row is no reason to drop the vocabulary. It solves a real problem, which is two people using the same word for different things. It is a reason not to promise results.

::: debate Does every collaboration really have to end?
**Yes**, say the authors of Team Topologies: collaborating is working together for a defined period, to discover new things [@keyconcepts]. Manuel Pais treats collaboration as an investment, with a measurable aim [@alves2023, pp. 21-22].

**Not always**, Baldwin's theory answers. There are regions where exchanges are dense and complex, and there it is best not to create a boundary [@baldwin2007, p. 155]. A permanent, intense collaboration can be healthy, as long as it is recognised for what it is: a single team with two names.

**It depends on who is telling**, Leite's work suggests. He found technical support teams without a deadline, in real organisations [@leite2022, p. 63]. They may be forgotten relationships. They may be specialist consultations that nobody can bring in-house, such as one accessibility audit a year.

This lesson's position: every collaboration needs a **decision date**. The decision may be to carry on. What it cannot be is something that happens without anyone having chosen it.
:::

## Open problems
::: aberto What is left after the person who taught has gone?
In 2026 Ehikioya Obode and colleagues interviewed sixteen people who work as agile coaches, to understand how they prepare continuity after they leave. Three fronts emerged: embedding practices, passing on ownership and adjusting the culture. The authors themselves warn that the model describes what these people think and intend, and not what happened in the organisations [@obode2026]. Six years earlier, a Norwegian study with nineteen coaches already showed work spread over motivation, strategy, knowledge and structure, without describing the aftermath [@stray2020]. **What is missing** is going back to the teams six and twelve months later. **Method:** choose an observable practice, such as tests written per delivery, and compare the teams' paths before, during and after. **Threat:** those who agree to be visited a year later tend to be those for whom it worked.
:::

::: aberto Can the pace of discovery be measured without asking?
This lesson's rule depends on counting contract changes. Version records, messages and requests could give that count by themselves. **Question:** does the pace of changes in the files at the boundary between two teams predict rework after it becomes a service? **Data:** the history of open repositories with two identifiable groups. **Threat:** a file that hardly changes may be stable or abandoned. **What would change this lesson's conclusion:** if rework depended almost entirely on the number of users, the rule should swap pace for the number of people who depend on it.
:::

::: aberto How do the modes change when one side is an AI agent?
An agent answers at any hour, without a queue, and can make a poorly documented service look good. It can also answer with confidence about a contract that has already changed. In this search we found no study comparing the three modes with and without agents between teams. **A question that fits a master's degree:** when doubts come to be answered by an agent, does the team that offers the service stop knowing where the contract is confusing? **Data:** questions put to the agent and contract changes, before and after. The DORA survey gives a reason to worry: not collecting feedback from those who use the platform had a negative effect [@dora2024, p. 51].
:::

## Take this to the next conversation between teams
**Which mode is this, in your head and in mine?** Write it down separately before answering.

**What do we still not know?** If the list is empty, the collaboration is over and nobody said so.

**Who goes on carrying this when the meeting ends?** That person's name needs to appear in the contract, in the budget and in the thanks.
