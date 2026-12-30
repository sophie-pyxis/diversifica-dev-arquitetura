# ideia
## The Manifesto is a dated text, written to unite people who disagreed
Between 11 and 13 February 2001, seventeen people met at a ski resort in Utah. They came from methods that competed with each other: Extreme Programming, Scrum, DSDM, Crystal, Adaptive Software Development, Feature-Driven Development. What they shared was a refusal of heavyweight, document-driven processes. The story is told by Jim Highsmith, one of those present, in the account published on the Manifesto's own site [@historiaagil].

Three details of that account change how you read the page.

- **The name was a choice of image.** Throughout 2000 people spoke of "light" methods. One of the guests complained that he did not want to be called a lightweight. "Agile" won as the label of a group, not as the conclusion of a study.
- **The agreement surprised those who signed it.** Representatives of different methods arrived at a shared text, and one of them said he was surprised by it. The lesson's reading: it was possible because the practices stayed out. The silence on meetings, roles and boards is the price of the agreement.
- **The group defended itself against the caricature as early as 2001.** The account says the movement is not against method, modelling, documentation or planning. It is against diagrams filed away that nobody opens and against plans that pretend there is no turbulence.

Keep the consequence in mind: the Manifesto is a **statement of values by a professional group**. It has the authority of a charter of principles. It does not have that of a standard, because no institution enforces it, nor that of a scientific result, because it reports no measurement.

::: definicao Statement of preference
A sentence of the form "we value A over B" says three things at once: that A has value, that B has value, and that, **when the two compete for the same resource**, the choice leans towards A. Without competition, the sentence does not tell you to choose.
:::

This definition is the lesson's, drawn from the caveat that closes the Manifesto: there is value in the items on the right, and more value in those on the left [@historiaagil]. It already undoes the most common mistake. "Working software over comprehensive documentation" does not answer the question "should I document?". It answers another: "I have one day; do I finish the function the clinic is waiting for, or write page 40 of the manual?".

## "Over" can mean three things, and each leads to a different decision
The text does not say **how much** more. Whoever applies it has to pick a reading, and usually does so without noticing. Decision theory helps to separate the three.

Call $a$ how much an option delivers on the left side and $b$ how much it delivers on the right side.

1. **Lexicographic reading.** Compare $a$ first; $b$ only breaks ties. Any gain in software, however small, beats any loss in documentation.
2. **Weighted reading.** The value is $V = w\,a + (1-w)\,b$, with $w > 1/2$. A large loss in $b$ can outweigh a small gain in $a$.
3. **Reading with a floor.** Require $b \ge b_{\min}$ and, once the floor is respected, maximise $a$. The floor comes from outside: law, contract, the safety of the people who use the product.

::: exemplo Three readings, two decisions
The clinic has one day of work. Option X: finish the rebooking screen ($a = 6$) and record nothing about prescriptions ($b = 0$). Option Y: finish half of the screen ($a = 4$) and record the decisions about prescriptions ($b = 8$). The scores are invented.

Under the lexicographic reading, X wins, because 6 is greater than 4. Under the weighted reading with $w = 0.7$, X is worth $0.7 \cdot 6 + 0.3 \cdot 0 = 4.2$ and Y is worth $0.7 \cdot 4 + 0.3 \cdot 8 = 5.2$: Y wins. Under the reading with a floor, if the clinic has a duty to record prescriptions, X is not even in the running.
:::

Redo the sum for another weight. The two options tie when $6w = 4w + 8(1-w)$, that is, $w = 0.8$. Above 0.8, X wins; below it, Y. The argument "are we agile or not?" becomes "how much record are we willing to lose to gain a piece of screen?". That question has an answer.

Many people read the Manifesto as a fourth thing: "A **instead of** B". There is a measured hint of this. In 2025 Matton and colleagues created a questionnaire that asks, separately, how far a person agrees with each side of the four sentences. Among 113 IT professionals, mostly from Belgium, agreement with the left side and with the right side had a negative correlation of $-0.62$ [@matton2025, p. 5]. The authors expected that sign and treat it as proof that the scale works. The lesson's reading goes beyond the study: if both sides have value, a person could agree strongly with both, and hardly anyone does. The sample is small, comes from one country, and the questionnaire is new.

## The idea is decades older than the name
Anyone who presents iteration as a novelty of 2001 is wrong by more than forty years. Larman and Basili pieced this history together in 2003, from documents and testimony [@larman2003]:

- In the 1930s, Walter Shewhart proposed short cycles of planning, doing, studying and acting to improve quality (the subject of [aula:pdca]).
- In the early 1960s, the software for NASA's Project Mercury was built in half-day iterations, with tests written before each small increment.
- In 1972, an IBM team built the command system of the first Trident submarine, with more than a million lines, in four iterations of about six months. Delay would have cost US\$100,000 a day.
- In the 1970s, the US Navy's LAMPS system came out in 45 one-month deliveries.
- Between 1977 and 1980, the main software of the space shuttle came out in 17 iterations over 31 months, because the requirements were changing along the way.

```svg alt="Vertical timeline with five milestones: Shewhart in the 1930s, Project Mercury in the 1960s, the Trident submarine in 1972, the space shuttle from 1977 and the Agile Manifesto in 2001" legenda="Read from top to bottom. The first four milestones already worked in cycles. The yellow point gave a name and political strength to a practice that had existed for decades. Dates from Larman and Basili (2003); decades are rounded."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M92 30V300" stroke="#475569" stroke-width="4" stroke-linecap="round"/><circle cx="92" cy="38" r="9" fill="#6aaeff"/><text x="76" y="44" font-size="16" fill="#6aaeff" text-anchor="end" font-weight="700">1930</text><text x="114" y="38" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Shewhart</text><text x="114" y="58" font-size="15" fill="#a9b7c6" text-anchor="start">cycles of testing and learning</text><circle cx="92" cy="100" r="9" fill="#34d399"/><text x="76" y="106" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">1960</text><text x="114" y="100" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Project Mercury</text><text x="114" y="120" font-size="15" fill="#a9b7c6" text-anchor="start">half-day iterations</text><circle cx="92" cy="162" r="9" fill="#34d399"/><text x="76" y="168" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">1972</text><text x="114" y="162" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Trident submarine</text><text x="114" y="182" font-size="15" fill="#a9b7c6" text-anchor="start">four six-month cycles</text><circle cx="92" cy="224" r="9" fill="#34d399"/><text x="76" y="230" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">1977</text><text x="114" y="224" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Space shuttle</text><text x="114" y="244" font-size="15" fill="#a9b7c6" text-anchor="start">17 cycles in 31 months</text><circle cx="92" cy="286" r="9" fill="#facc15"/><text x="76" y="292" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">2001</text><text x="114" y="286" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Agile Manifesto</text><text x="114" y="306" font-size="15" fill="#a9b7c6" text-anchor="start">the name and the coalition</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M92 38V286"/></circle></svg>
```

The most ironic chapter is that of the waterfall model. Winston Royce's 1970 article is cited as its origin. Larman and Basili show that Royce recommended **doing it twice**: a pilot first, and the delivered version as the second, whenever the project had new elements [@larman2003, p. 48]. The sequential drawing survived; the caveat was lost. The Manifesto met the same fate with the sign reversed: the frame with four sentences survived, and the caveat about the right side was lost.

In Brazil, the arrival was almost simultaneous. Melo and co-authors report that the first initiatives, in São Paulo, Rio de Janeiro and Curitiba, appeared around 2001, with university courses on Extreme Programming in the same year and a conference in 2002 [@melo2013, p. 2-3]. In a 2024 thesis at the University of São Paulo, Ronaldo Nagai reviewed the literature and argues that agile thinking has changed little from foundations that came well before it, tied to lean manufacturing, and that those foundations are rediscovered and sold in cycles [@nagai2024].

So what did 2001 add? In the lesson's reading, two things: a **name** that made it possible to gather scattered practices, and a **coalition** strong enough to contest the idea of how people should work. Both are social contributions, not technical ones. That helps to explain why agile spread so fast and why it empties out at the same speed.

## Four research groups define agility in four ways
When someone says "we want to be agile", it is worth asking which definition is in use, because each one measures something else.

**Agility as a capability.** In 2009 Kieran Conboy criticised the studies of the time for lack of clarity and theoretical grounding, and for ignoring what manufacturing and management already knew about the subject [@conboy2009]. The definition he proposed, quoted by Melo and co-authors, speaks of creating change, embracing it and **learning from it**, while contributing to the value the customer perceives in economy, quality and simplicity [@melo2013, p. 2]. Notice what is missing: no practice appears. And notice what is there: a team that responds quickly to a request and learns nothing from it meets only half of the definition.

**Agility as perception.** Kuhrmann and colleagues analysed 556 responses to an international survey and treated the degree of agility as what participants perceive in each discipline of the project. Fewer than 15% worked in a purely traditional or purely agile way. Practices weighed more than the adopted method, and no method or practice guaranteed or prevented agility [@kuhrmann2022, p. 1].

**Agility as agreement.** Matton's study separates agreeing with the values from agreeing with the principles. The two measures travel together only in part: the agreement coefficient between the scales was 0.54, and the distance grew among the most enthusiastic people [@matton2025, p. 6]. Saying yes to "customer collaboration" costs little. Saying yes to talking with the customer every day costs your diary.

**Agility as an idea that travels.** Ann Fugl-Meyer spent months inside the Danish tax administration, with 38 interviews and close to 250 hours of observation, for her 2023 thesis. She treats agile as an idea that is **translated** in each place, and that changes the place while being changed by it. Close to the team, roles and ceremonies were copied almost unaltered. The further from the team, the more the idea was adjusted [@fuglmeyer2023, p. 281].

| Definition | Question it asks | What it does not see |
|---|---|---|
| Capability (Conboy) | What did we learn, and what did we change because of it? | How to measure "learning" without relying on opinion |
| Perception (Kuhrmann) | How agile does each activity seem to those who do it? | Whether the perception matches what reaches the user |
| Agreement (Matton) | Does the person endorse the values and the principles? | What they do on Monday |
| Translation (Fugl-Meyer) | What did the idea become here, and who gained power with it? | Whether the result for users got better |

The definitions do not contradict each other: they look at different layers. The mistake lies in measuring one and concluding about another, as the clinic did when it counted rituals and drew a conclusion about agility.

## A rival theory: there is no best way, there is a way that fits
So far agile has appeared as a capability any organisation should want. **Contingency theory**, from organisation studies, disagrees with the premise. In 1961 Burns and Stalker described two types of structure. The mechanistic one has specialised tasks, authority at the centre and standardised rules. The organic one has teams of several functions, scattered decisions and few controls. Neither is superior: the first fits a stable environment, the second an unstable one.

We reached that work through a Brazilian dissertation that uses it well. Camila Franzolin studied a large electronic payments company. In 2010 card brand exclusivity ended in Brazil, competition came in, and a stable environment became unstable. The author reads the adoption of agile as an attempt to leave a mechanistic structure for an organic one, provoked by that outside change [@franzolin2019, p. 119]. Notice what the theory does: it explains why the same company could do without agile in 2005 and need it in 2015, without anyone having become more or less enlightened.

The disagreement has practical consequences.

| Question | Those who see agile as an ideal | Those who see agile as a fit |
|---|---|---|
| The payroll team is "not very agile". So what? | It lacks maturity | Perhaps nothing: the rule changes once a year |
| Two methods in one company? | Incomplete transition | Normal situation |
| What should be measured first? | Adherence to practices | How fast the surroundings change |

The model in the section on cycles, further on, is a numerical version of the contingent position: with no loss of validity, the long cycle wins. Contingency has its critics too. It can become an excuse ("we are different here"), and it assumes someone can read the environment correctly before choosing the structure. Use it as an opening question: **what, in our surroundings, changes faster than we can decide?** If nothing does, agile will have to justify itself on other grounds.

## Five neighbours the Manifesto is confused with
- **Scrum.** A framework with roles, events and rules, older than the Manifesto. Sprint and daily meeting come from it, and [aula:scrum] deals with the subject.
- **Speed.** The text speaks of frequent delivery and of a sustainable pace. Delivering the wrong thing faster meets none of the principles.
- **Absence of a plan.** One of the right-hand items is "following a plan", and it has value. In a survey of about a thousand projects, those using agile methods planned up front as much as the others did [@serradorresumo].
- **Continuous delivery and DevOps.** These are technical capabilities that make frequent delivery cheap. A team can have them and never talk to the people who use the product.
- **"Agile mindset".** A later expression, with no stable definition. When it turns up in a performance review, ask what observable behaviour is being requested.

# imagine
## The allotment is right about the lost reason and misleads in three ways
The allotment analogy shows well what happens when the rule outlives the reason. It also simplifies, and each simplification hides a real team problem.

**Soil answers at once; use does not.** A finger in the soil tells you in a second whether it is damp. A team often waits weeks to find out whether a function helped anyone. Without that answer, the fixed timetable may be the best choice available: a cadence is a cheap way to make sure somebody will look. A ritual is faulty when nobody looks, not because it has a set time.

**On the allotment, the person who waters is the person who decides.** At work, someone often knows that the eight o'clock watering is useless and has no authority to change it. Telling that person to "be more agile" hands the individual a problem that belongs to whoever made the rule.

**The plant does not dispute what good watering means.** Directors, team, pet owners and clinical lead may disagree about what counts as value. The Manifesto puts the customer at the centre and says little about those who are neither customer nor team: the receptionist who answers the phone when the app fails, for instance.

Use the analogy to open the conversation. To decide, go back to the questions: what do we expect to learn from this practice, who will look, and who can change course?

# preveja
## Predicting agility from a list of practices is the best documented mistake
The intuitive prediction is: more agile practices, more agility, better results. Three studies with different designs show where it fails.

Kuhrmann and colleagues crossed 60 methods and practices with 11 project disciplines, which gives 660 combinations. In 146 there was a significant change in the perceived degree of agility [@kuhrmann2022, p. 2]. Put another way, in 514 combinations, or 78%, using the practice did not shift the perception detectably. The list of practices tells you something, and it tells you little.

Hanslo and Tanner, in 2026, asked 208 professionals, more than half of them in African organisations, about 18 factors and three success criteria. The **level of agile use** had no statistically significant relationship with success. These did: team effectiveness, project management and governance [@hanslo2026, p. 7-9]. It is a survey of perceptions with a convenience sample, and lack of significance does not prove lack of effect. But it removes the support for the rule "the more agile, the better".

The third is older and more instructive. MacCormack, Verganti and Iansiti studied 29 internet software projects from 17 companies, with quality rated by 14 independent experts [@maccormack2001]. In the [article that sums up the study](https://sloanreview.mit.edu/article/productdevelopment-practices-that-work-how-internet-companies-build-software), two results appear side by side. Putting a version with few functions into customers' hands early explained more than a third of the variation in quality. The **number** of beta versions had no relationship with quality. What mattered was the intensity of the work with those who tested.

There is the difference between value and ritual, measured: the first early conversation makes a difference; repeating the ceremony, on its own, does not.

## Zero changes in a month is weak evidence against a practice
The short part sent the report and the minutes to a conversation, not to the bin. There is a statistical reason for that care.

Suppose a practice changes an important decision $\lambda$ times a month on average, and that those occasions turn up independently. Under the Poisson model, the chance of going $t$ months with none is

$$ P(0 \text{ in } t) = e^{-\lambda t} $$

Take a practice that earns its keep through a rare event: a security review that catches a serious problem every three months. Then $\lambda = 1/3$, and the chance of an empty month is $e^{-1/3} \approx 0.72$. In almost three out of four months, the clinic's notes would report "no decision changed", and the practice would be working.

How long should you wait? For the absence to be surprising, with a chance below 5%, you need $e^{-\lambda t} \le 0.05$, which gives $t \ge \ln 20 / \lambda \approx 3/\lambda$. In the example, nine months.

| The practice changes a decision every | Chance of an empty month | Empty months before suspicion (5%) |
|---|---|---|
| 1 week ($\lambda \approx 4.3$) | 1% | less than 1 |
| 1 month ($\lambda = 1$) | 37% | 3 |
| 3 months ($\lambda = 1/3$) | 72% | 9 |
| 1 year ($\lambda = 1/12$) | 92% | 36 |

A working rule follows. For practices that **promise** a frequent effect, such as the daily meeting, one empty month is already a strong signal. For practices that exist for a rare event, such as an incident drill, an access review or a record required by law, a monthly count is the wrong instrument. Judge them by the harm they prevent and how likely it is. The model assumes independent occasions and a constant rate; in real life they come in clusters, which calls for even more patience.

## People who predict well ask about the mechanism
Nagai's thesis tested an idea close to this lesson. With a structural equation model, he concludes that **understanding the foundations** of agility is associated with success in projects, and that piling up experience and training is not, by itself, what makes the difference [@nagai2024]. We read the abstract of the thesis, not the full text, so we do not discuss the sample or the size of the effect.

In practice, swap the question "do you hold retrospectives?" for "what would have to be true for the retrospective to help, and is it true here?". The second question exposes the mechanism: people can speak without fear, someone has the authority to change things, there is time left to test the change. If a link is missing, you can predict the failure before you book the meeting.

# rodar
## A small model: decisions go stale, and each cycle has a cost
Why would delivering in small steps help? The poster answer is "because the world changes". It is incomplete: if change alone counted, the best cycle would be the shortest possible. There is an opposing force, the fixed cost of each lap: planning, integrating, testing, releasing, getting people together.

Build the model with three quantities:

- $c$, the length of the cycle in weeks, that is, the time between deciding something and seeing it in use;
- $\delta$, the rate at which decisions lose validity per week (a request that no longer makes sense, a rule that changed);
- $h$, the fixed cost of each cycle, in weeks of work.

The fraction of time that becomes useful work is the product of two parts: what is left after the fixed cost, and what is still valid when it arrives.

$$ U(c) = \left(1 - \frac{h}{c}\right) e^{-\delta c}, \qquad c > h $$

::: teorema The best cycle is finite when validity is lost
With $h > 0$ and $\delta > 0$, the function $U$ has a single maximum on $c > h$, at the point

$$ c^{*} = \frac{h + \sqrt{h^{2} + 4h/\delta}}{2} $$

With $\delta = 0$, $U$ always grows with $c$: the best choice is one single cycle.
:::

::: demonstracao
Since $U > 0$ for $c > h$, maximising $U$ is the same as maximising $\ln U = \ln(1 - h/c) - \delta c$. The derivative is

$$ \frac{d \ln U}{dc} = \frac{h}{c(c-h)} - \delta $$

The first term decreases from $+\infty$ (near $c = h$) to 0. So, for $\delta > 0$, the derivative vanishes exactly once, going from positive to negative: that is the maximum. Setting it to zero gives $c^2 - hc - h/\delta = 0$, whose positive root is the formula in the statement. For $\delta = 0$ the derivative is always positive, and $U$ has no finite maximum.
:::

The table below gives the useful fraction for four cycles and four loss rates, with half a week of cost per cycle. The values are invented to show the shape of the curve.

| Weekly loss | 2-week cycle | 4 weeks | 13 weeks | 52 weeks | Best cycle |
|---|---|---|---|---|---|
| 0% | 75% | 88% | 96% | 99% | one only |
| 2% | 72% | 81% | 74% | 35% | 5.3 weeks |
| 5% | 68% | 72% | 50% | 7% | 3.4 weeks |
| 10% | 61% | 59% | 26% | 1% | 2.5 weeks |

Redo one cell on paper, the 4-week cycle with a 2% loss. After the fixed cost, $1 - 0.5/4 = 0.875$ is left. Of what arrives, $e^{-0.02 \times 4} = 0.923$ is still valid. The product is 0.81, or 81%. The best cycle for that row is $(0.5 + \sqrt{0.25 + 100})/2 = 5.3$ weeks. In a spreadsheet, replace the fixed cost with your team's and see where the best cycle moves.

Now read the table row by row. With no loss of validity, the one-year cycle wins: 99% against 88% for the four-week cycle. With a 5% weekly loss, the one-year cycle delivers 7% of work that is still valid, and the four-week cycle, 72%. With 10%, the two-week cycle overtakes the four-week one.

```svg alt="Chart with three curves of useful work by cycle length. With no loss, the curve climbs to nearly 100%. With a 2% weekly loss it peaks near 5 weeks and falls to 35% at 52. With 10% it peaks at 2.5 weeks and falls to nearly zero" legenda="Follow each curve from left to right. The dots mark the best cycle. The faster decisions lose validity, the shorter the best cycle and the dearer the mistake on the long side. Values from the model, with a fixed cost of half a week."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M56 30V226H390" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M56 36H390" stroke="#334155" stroke-width="1" stroke-dasharray="3 5"/><text x="50" y="41" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><path d="M56 131H390" stroke="#334155" stroke-width="1" stroke-dasharray="3 5"/><text x="50" y="136" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="138" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">13</text><text x="220" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">26</text><text x="302" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">39</text><text x="384" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">52</text><polyline points="59.8,194.3 61.0,154.8 62.3,131.0 63.6,115.2 64.8,103.9 66.1,95.4 67.3,88.8 68.6,83.5 69.9,79.2 71.1,75.6 72.4,72.5 73.6,69.9 74.9,67.7 78.0,63.1 81.2,59.8 84.3,57.1 87.5,55.0 90.7,53.3 93.8,51.8 96.9,50.6 100.1,49.6 103.2,48.7 106.4,47.9 109.5,47.2 112.7,46.6 115.8,46.0 119.0,45.5 122.1,45.0 125.3,44.6 128.4,44.3 131.6,43.9 134.8,43.6 137.9,43.3 141.1,43.0 144.2,42.8 147.3,42.6 150.5,42.3 153.6,42.1 156.8,41.9 159.9,41.8 163.1,41.6 166.2,41.4 169.4,41.3 172.6,41.1 175.7,41.0 178.8,40.9 182.0,40.8 185.2,40.6 188.3,40.5 191.4,40.4 194.6,40.3 197.8,40.2 200.9,40.1 204.0,40.0 207.2,40.0 210.3,39.9 213.5,39.8 216.7,39.7 219.8,39.7 222.9,39.6 226.1,39.5 229.2,39.5 232.4,39.4 235.5,39.3 238.7,39.3 241.8,39.2 245.0,39.2 248.2,39.1 251.3,39.1 254.4,39.0 257.6,39.0 260.8,38.9 263.9,38.9 267.0,38.8 270.2,38.8 273.4,38.8 276.5,38.7 279.6,38.7 282.8,38.6 285.9,38.6 289.1,38.6 292.2,38.5 295.4,38.5 298.5,38.5 301.7,38.4 304.9,38.4 308.0,38.4 311.1,38.3 314.3,38.3 317.4,38.3 320.6,38.3 323.8,38.2 326.9,38.2 330.1,38.2 333.2,38.2 336.3,38.1 339.5,38.1 342.6,38.1 345.8,38.1 348.9,38.0 352.1,38.0 355.2,38.0 358.4,38.0 361.6,38.0 364.7,37.9 367.8,37.9 371.0,37.9 374.1,37.9 377.3,37.9 380.4,37.8 383.6,37.8" fill="none" stroke="#34d399" stroke-width="3"/><polyline points="59.8,194.7 61.0,155.9 62.3,132.9 63.6,117.8 64.8,107.2 66.1,99.5 67.3,93.6 68.6,89.1 69.9,85.5 71.1,82.6 72.4,80.3 73.6,78.4 74.9,76.9 78.0,74.2 81.2,72.5 84.3,71.6 87.5,71.3 90.7,71.3 93.8,71.5 96.9,72.0 100.1,72.6 103.2,73.4 106.4,74.2 109.5,75.1 112.7,76.1 115.8,77.1 119.0,78.2 122.1,79.3 125.3,80.5 128.4,81.6 131.6,82.8 134.8,83.9 137.9,85.1 141.1,86.3 144.2,87.5 147.3,88.7 150.5,89.9 153.6,91.1 156.8,92.3 159.9,93.5 163.1,94.7 166.2,95.9 169.4,97.1 172.6,98.3 175.7,99.5 178.8,100.7 182.0,101.8 185.2,103.0 188.3,104.1 191.4,105.3 194.6,106.4 197.8,107.5 200.9,108.7 204.0,109.8 207.2,110.9 210.3,112.0 213.5,113.1 216.7,114.1 219.8,115.2 222.9,116.3 226.1,117.3 229.2,118.4 232.4,119.4 235.5,120.4 238.7,121.5 241.8,122.5 245.0,123.5 248.2,124.5 251.3,125.4 254.4,126.4 257.6,127.4 260.8,128.3 263.9,129.3 267.0,130.2 270.2,131.2 273.4,132.1 276.5,133.0 279.6,133.9 282.8,134.8 285.9,135.7 289.1,136.6 292.2,137.4 295.4,138.3 298.5,139.2 301.7,140.0 304.9,140.9 308.0,141.7 311.1,142.5 314.3,143.3 317.4,144.1 320.6,145.0 323.8,145.7 326.9,146.5 330.1,147.3 333.2,148.1 336.3,148.9 339.5,149.6 342.6,150.4 345.8,151.1 348.9,151.8 352.1,152.6 355.2,153.3 358.4,154.0 361.6,154.7 364.7,155.4 367.8,156.1 371.0,156.8 374.1,157.5 377.3,158.2 380.4,158.8 383.6,159.5" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="9 5"/><polyline points="59.8,196.2 61.0,160.2 62.3,140.0 63.6,127.7 64.8,119.8 66.1,114.7 67.3,111.4 68.6,109.3 69.9,108.2 71.1,107.7 72.4,107.7 73.6,108.0 74.9,108.7 78.0,111.2 81.2,114.6 84.3,118.3 87.5,122.3 90.7,126.3 93.8,130.4 96.9,134.4 100.1,138.4 103.2,142.2 106.4,146.0 109.5,149.6 112.7,153.0 115.8,156.4 119.0,159.6 122.1,162.7 125.3,165.6 128.4,168.5 131.6,171.2 134.8,173.7 137.9,176.2 141.1,178.6 144.2,180.8 147.3,183.0 150.5,185.0 153.6,187.0 156.8,188.8 159.9,190.6 163.1,192.3 166.2,193.9 169.4,195.5 172.6,196.9 175.7,198.3 178.8,199.7 182.0,200.9 185.2,202.1 188.3,203.3 191.4,204.4 194.6,205.4 197.8,206.4 200.9,207.4 204.0,208.3 207.2,209.1 210.3,209.9 213.5,210.7 216.7,211.5 219.8,212.2 222.9,212.8 226.1,213.5 229.2,214.1 232.4,214.7 235.5,215.2 238.7,215.7 241.8,216.2 245.0,216.7 248.2,217.1 251.3,217.6 254.4,218.0 257.6,218.4 260.8,218.7 263.9,219.1 267.0,219.4 270.2,219.8 273.4,220.1 276.5,220.3 279.6,220.6 282.8,220.9 285.9,221.1 289.1,221.4 292.2,221.6 295.4,221.8 298.5,222.0 301.7,222.2 304.9,222.4 308.0,222.6 311.1,222.7 314.3,222.9 317.4,223.0 320.6,223.2 323.8,223.3 326.9,223.5 330.1,223.6 333.2,223.7 336.3,223.8 339.5,223.9 342.6,224.0 345.8,224.1 348.9,224.2 352.1,224.3 355.2,224.4 358.4,224.5 361.6,224.5 364.7,224.6 367.8,224.7 371.0,224.7 374.1,224.8 377.3,224.9 380.4,224.9 383.6,225.0" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="3 5"/><circle cx="89.1" cy="71.2" r="6" fill="#facc15"/><circle cx="71.8" cy="107.6" r="6" fill="#fb8b8b"/><text x="250" y="58" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">no loss</text><text x="218" y="94" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">loses 2% a week</text><text x="172" y="176" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">loses 10% a week</text><text x="222" y="274" font-size="15" fill="#a9b7c6" text-anchor="middle">cycle length, in weeks</text><text x="56" y="18" font-size="15" fill="#a9b7c6" text-anchor="start">work still useful</text></svg>
```

## What the model teaches about when not to iterate
**The turning point comes early.** At what loss rate does the 4-week cycle tie with the 52-week one? Setting $U(4)$ equal to $U(52)$ gives $\delta = \ln(0.9904/0.875)/48 \approx 0.26\%$ a week, about 13% a year. A project in which more than an eighth of the decisions lose validity in twelve months already gains from short cycles, if that is the cost per cycle.

**The fixed cost is a lever.** If the team cuts $h$ from half a week to a tenth, with $\delta = 5\%$, the best cycle falls from 3.4 to 1.5 weeks, and the useful fraction rises from 72% to 87%. Automating tests and releases serves the value "responding to change" by an economic route: it makes changing your mind cheap. That is why the ninth principle, on technical excellence, is not an afterthought.

**Different rates live in the same product.** At the clinic, the booking screen changes with what pet owners like; the vaccination record follows a stable rule. A single cycle for both is a mistake made by those who want uniformity. What is dear to undo calls for another kind of care, the subject of [aula:emergente].

::: limite What was left out
The model assumes that every decision loses validity at the same rate, that nothing is learnt inside the cycle and that delivery into use reveals the error. It ignores irreversibility, dependencies between parts and people tired of starting again. Use it to discuss order of magnitude and direction. Do not use it to "calculate the ideal sprint" of a real team.
:::

## In the laboratory, iterating helped, and the conditions matter
The model is a deduction. Is there experimental evidence that an iterative flow produces better work? Kagan, Jost, Schiffels and Lieberum ran a series of experiments with 638 participants at a German university. In a task inspired by crosswords, some people finished one component and then the other; others could switch between them [@kagan2026, p. 9-11].

Those who worked iteratively performed between 14 and 28 percentage points better in the regressions with controls. The explanation the authors support is interesting: switching between parts stops a person from polishing the first good idea for ever. And the effect appeared even when the time spent on each part was equal, so it was not a matter of managing the clock better.

The boundary conditions are worth more than the headline [@kagan2026, p. 26-27]:

- the advantage was large at the start and shrank, or reversed, in the second half of the time;
- when the result was the sum of the parts, rather than the weakest part, the two modes tied;
- in "smooth" problems, where improving little by little leads to the optimum, there was no difference;
- people who started with the simpler part, in sequence, tied as well.

Translated to work, with the caution due when moving from a twelve-minute game to a project of months: iterating pays more when the problem is new, when the product is worth as much as its worst part and when there is a risk of falling in love with the first solution. A repeated service on a known path gains little. The study is of individuals, with students, and is a preprint; the authors themselves say that the tasks are a slice of real innovation.

::: experimento Measure how well your decisions keep
Take 20 items the team decided to do three months ago. For each one, answer: knowing what we know today, would we decide the same? If 5 out of 20 changed in 13 weeks, the estimated weekly loss is $\delta = -\ln(15/20)/13 \approx 2.2\%$. Also note the fixed cost of a delivery, in days. Compare your cycle with $c^{*}$ and treat the difference as a question, because twenty items give a rough estimate.
:::

# linhas
## The four values, read as hypotheses
A value cannot be proved. But each sentence of the Manifesto carries a bet about how work behaves, and bets can be examined. For each one, look at the mechanism, the evidence and the point at which it fails.

### Individuals and interactions over processes and tools
**The bet:** in uncertain work, conversation settles what the procedure did not foresee.

**The evidence:** the systematic review by Dybå and Dingsøyr, which started from 1996 works and kept 36, concludes that the strongest and most relevant support for practice comes from the few studies of mature teams, and points to human factors: individual autonomy balanced with team autonomy and corporate responsibility, trust, interpersonal skills [@dyba2008, p. 852].

**Where it fails:** process also protects people. A written on-call rule stops the rota from always falling on whoever cannot say no. Treating every process as bureaucracy tends to favour those who already have a voice in the room.

### Working software over comprehensive documentation
**The bet:** only use shows whether we understood the problem; signed-off paper gives false certainty.

**The evidence:** MacCormack's study points that way, with the early version in customers' hands explaining a large part of the final quality [@maccormack2001].

**Where it fails:** working software measures the past. Those who will maintain, audit or operate it need a record. And there are facts the program does not show: why an alternative was turned down, which risk was accepted and by whom. The adjective in the sentence, "comprehensive", matters: the target is volume without a reader.

### Customer collaboration over contract negotiation
**The bet:** nobody specifies well, in advance, what they have not yet seen.

**The evidence:** customers reported satisfaction with the opportunities to give feedback and to change. But the role of a full-time customer on site proved stressful and unsustainable for long periods [@dyba2008, p. 850]. Collaboration has a cost that falls on one person, and it hardly ever appears in the budget.

**Where it fails:** when interests genuinely diverge. A contract is what is left when goodwill runs out. Between companies, and in the public sector, the sentence has to become a clause: how work is accepted, how it changes, how you leave. See [aula:clausulas].

### Why no contract manages to be complete
Economics has a whole theory about the Manifesto's third sentence, awarded a prize in 2016. Oliver Hart started from an observation: the parties can almost never write down, in advance, what to do in every future situation. Contracts are **incomplete**. What can be written is something else: **who has the right to decide** when the unforeseen turns up [@nobel2016]. Whoever holds that right has the upper hand in the next negotiation, and so invests more.

Read the Manifesto through that lens. The sentence no longer sets goodwill against paper. It says: in work of discovery, the list of deliverables is the part of the contract that ages first. So spend the ink on the decision rule: who reorders the list, who accepts, how it ends, who owns the software.

Bengt Holmström, who shared the prize, adds a warning. When a person has several tasks and pay depends only on the one that is simple to measure, they abandon the others [@nobel2016]. A contract that pays per point delivered buys points, and the quality nobody measures drains away. With a sprint paid by the calendar the reverse happens: measurement vanishes, and trust is all that remains.

| Contract | What happens to the unforeseen | Main risk |
|---|---|---|
| Fixed scope and price | Amendment, dispute | Delivering what was agreed, already useless |
| Payment by time or per sprint | The client redirects | Paying for presence |
| Payment by result in use | The contractor decides how | The result depends on things it does not control |
| Short, with a cheap exit | One party leaves | Losing knowledge at every change |

No row is "the agile contract". The last one carries an idea the others hide: the right to leave without ruin works as an instrument of collaboration. Those who can walk away get heard. The choice is one of design, with legal support, and [aula:saida] deals with the subject.

### Responding to change over following a plan
**The bet:** the cost of change can be kept low throughout the project.

**The evidence:** an old engineering belief says that fixing late costs far more. Menzies and colleagues tested that idea in 171 projects from 2006 to 2014 and found no support for it: the effort to resolve a problem in a later phase was not consistently or substantially greater [@menzies2016, p. 1]. That favours the bet. But read the warning the authors place at the start: all the projects used one disciplined process, created by the institution where two of them worked; the projects were small to medium, with a median of 46 days; and what was measured was defects before delivery [@menzies2016, p. 3; @menzies2016, p. 10].

**Where it fails:** in decisions that create dependants. A defect in a screen is cheap to fix; a data format that forty systems already read is not. "The cost of change is low" is a property you build into some parts of the system, not a general truth.

## The twelve principles form five families, and some of them quarrel
The Manifesto's second page holds twelve principles. The table groups them and proposes, for each family, a question that is answered with a fact. The grouping and the questions are the lesson's; the numbering follows the order of the original text.

| Family | Principles | Checkable question |
|---|---|---|
| Value early and always | 1, 3, 7 | On what date did something new reach its users, and who confirmed that it helped? |
| Change is welcome | 2, 10 | What did we stop doing this month because we learnt something? |
| People who talk and trust | 4, 5, 6, 11 | Which decision did the team take alone? Which had to go up, and why? |
| Pace and technique | 8, 9 | Could we keep up this week for a year? What became harder to change? |
| Learning about ourselves | 12 | Which agreement changed after our last conversation about how we work? |

The principles are not a frictionless package. Three tensions appear in almost every team:

- **Change at any time (2) against a sustainable pace (8).** Welcoming a late request is an advantage for whoever asks. If nothing leaves the list when something comes in, the advantage is paid for in overtime. The way out is the tenth principle, the one about work not done: every arrival asks for a departure.
- **Frequent delivery (3) against technical excellence (9).** In the model of the previous part the two reinforce each other, because good technique lowers the cost of the cycle. In the short run they compete for the same hours. Without an agreed share for technique, delivery wins and the cost of the cycle rises in silence.
- **A team that organises itself (11) against a sponsor who demands a date.** Autonomy over the *how* does not, on its own, include autonomy over the *what* and the *when*. Saying "you are self-organising" to people handed a closed deadline and scope names a freedom that does not exist.

The sixth principle deserves a historical note. It points to face-to-face conversation as the most effective way of passing information to the team. In 2001 the usual alternative was the document or the telephone. Today whole teams are spread across time zones. The lesson's reading is to keep the reason, which is the richness of the exchange and the immediate answer, without turning physical presence into proof of commitment. People who care for someone, live far away or concentrate better in silence are not less agile. [aula:assincrono] shows how to decide without a meeting.

## The eighth principle has the most uncomfortable evidence
The principle of sustainable pace says that sponsors, developers and users should be able to keep up the pace indefinitely. It is usually read as kindness. Research on deadline pressure suggests it is a choice between two outcomes.

Kuutila and colleagues examined 5,414 sources and kept 102 papers on time pressure in software. Most of the higher-quality studies report both things together: productivity **rises** and quality **falls** [@kuutila2020, p. 1]. That is why pressure renews itself. Whoever applies it sees the gain this week. The cost appears months later, in another indicator and, often, in another team.

The effect on people follows the same pattern of short and long run. There are reports of more motivation at first, and of stress, unhappiness and burnout when the pressure goes on [@kuutila2020, p. 31]. The same review finds studies in which agile methods reduced overtime and helped people deal with stress, with short cycles in place of one large final deadline [@kuutila2020, p. 30; @kuutila2020, p. 51]. That supports the reading that the short cycle protects when it relieves the big deadline, and hurts when it is added to it.

A question to take to the leadership: **when we last squeezed the deadline, did we measure quality three months later?** Hardly anyone does. Without that measurement, the organisation sees only the good half of the effect and learns the wrong lesson.

## Reading the original text is part of the method
A good test that a team is discussing the Manifesto, and not its reputation, is the ability to answer three questions with the page open:

1. Which sentence in the text supports this practice? If none does, the practice may be useful all the same, but the argument "because it is agile" falls.
2. What is valuable on the right side, here, this month?
3. Which principle does this practice **harm**? Every practice costs one of them something.

# quebre
## The ritual survives because it earns legitimacy
Why does an organisation keep meetings that change nothing? The most influential answer comes from sociology and is older than agile software. In 1977 John Meyer and Brian Rowan argued that organisations also adopt structures because they are seen as the right way to work. Those structures act as myths: they bring legitimacy, resources and stability, whether or not they help the activity. To keep the legitimacy without disturbing the work, the structure is **decoupled** from what gets done, and inspection gives way to confidence and good faith [@meyer1977].

Boxenbaum and Jonsson, reviewing forty years of this line of work, draw a corollary that serves as a test: those who decouple avoid being examined closely, or try to control the examination [@boxenbaum2017, p. 8]. Translate that to the team: if the question "what changed because of this?" causes irritation, that is a hint that the practice is there to be seen.

```svg alt="Two boxes separated by a broken link. Above, what is shown: daily meeting, board and a score of 100%. Below, what happens: 75 days with nothing new in use" legenda="Compare the upper box with the lower one. The broken link is decoupling: the visible structure and the work stay apart as long as nobody compares them. Asking what changed because of each practice mends the link."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="14" y="14" width="372" height="100" rx="12" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="200" y="40" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">What is shown</text><rect x="28" y="54" width="108" height="44" rx="8" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="82" y="82" font-size="15" fill="#e6edf3" text-anchor="middle">daily</text><rect x="146" y="54" width="108" height="44" rx="8" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="200" y="82" font-size="15" fill="#e6edf3" text-anchor="middle">board</text><rect x="264" y="54" width="108" height="44" rx="8" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="318" y="82" font-size="15" fill="#e6edf3" text-anchor="middle">score 100%</text><path d="M200 114V134M200 156V176" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M186 140l28 10M186 150l28 -10" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><text x="228" y="150" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">nobody compares</text><rect x="14" y="176" width="372" height="100" rx="12" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="200" y="202" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">What happens</text><text x="200" y="232" font-size="16" fill="#e6edf3" text-anchor="middle">75 days with nothing new in use</text><text x="200" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">people booking visits noticed nothing</text></svg>
```

Three pressures push towards copying, according to the same tradition. Applied to agile, in the lesson's reading: the **coercive** one, when head office or the tender demands it; the **mimetic** one, when people copy the admired company because nobody is sure what works; the **normative** one, when the profession's training and certificates teach one way as the correct one. None of them asks whether the clinic's problem calls for that practice.

Fugl-Meyer's thesis shows the phenomenon from the inside and corrects a simplification. In the Danish tax administration, agile was defended as a necessary path to becoming a legitimate technology organisation. So there was a myth. But there was also real change: teams that organise themselves, another way of delivering, and a redistribution of power in which IT professionals gained ground over managers and tax specialists [@fuglmeyer2023, p. 283-284]. "It is only theatre" and "it is pure improvement" fail in the same way, because both excuse you from looking at who now decides what.

## A rival explanation: the ritual sticks because it makes the group exist
The explanation by legitimacy looks outwards: the practice pleases those who watch. Social psychology offers another, which looks inwards. Lucas Gren reviewed common agile practices in the light of two old theories: **social identity**, in which part of who we are comes from the groups we belong to, and **socialisation**, which describes how someone enters a group, is accepted and changes role within it [@gren2020, p. 2-3].

On that route, the daily meeting in front of the board does something a count of decisions does not capture. Bringing people from different areas into the same frequent gathering would reduce the rivalry between "us" and "them" and help to form a shared idea of the work [@gren2020, p. 4]. The author warns that this has yet to be tested in software teams: it is a proposal, with support from other fields.

The two explanations predict different things, and they can be told apart.

| If the ritual exists for... | When nobody outside is watching | When the team's people change |
|---|---|---|
| Legitimacy | The practice slackens | Stays the same, because it is required |
| Belonging | The practice goes on | Matters more for a while |

The consequence for the clinic is one of care. Before cutting a practice that "changes nothing", ask whether it is the only moment when the newcomer is seen. If it is, the cut saves hours and charges in isolation, and nobody will connect the two. The function can be kept in another form: a coffee with no agenda costs less than a status meeting and admits what it is.

## Medicine has already tested the difference between having the list and using the list
In 2009, a study in eight hospitals in eight cities, from Seattle to Ifakara, introduced a 19-item list for the team to check during surgery. Death within thirty days fell from 1.5% to 0.8%, and complications from 11% to 7% [@haynes2009]. Few interventions so cheap have shown so much. Health systems the world over began to require the list.

The Canadian province of Ontario adopted it across its network. Urbach and colleagues compared the three months before and the three after, in 101 hospitals, with more than 200,000 procedures. Death went from 0.71% to 0.65%, and complications from 3.86% to 3.82%. Neither difference was statistically significant [@urbach2014].

The same list, two results. The possible explanations are the same ones that fit agile:

- **Those who adopt by choice are different.** The eight hospitals took part in a programme, with support and attention. Ontario made it general.
- **The starting point matters.** Where 1.5% died, there was more to gain than where 0.71% did.
- **Ticking is not checking.** The Ontario study asked hospitals when the list was adopted, and did not observe how it was used in each theatre. The team may have ticked the items without talking.
- **The first study may have exaggerated.** Comparing before and after, with no control group, lets in any other improvement of the period. That applies to the second one too.

The parallel with software is the lesson's. It helps for one reason: in surgery, the outcome is counted by outsiders and nobody argues about what dying is. Even so, it took a whole network to find out that requiring the practice does not reproduce the effect. In software, where the outcome is reported by the adopters, the doubt should be greater.

The list did not become useless. Its own aim, according to the 2009 study, was to improve communication in the team. You can oblige people to fill in the paper. You cannot oblige them to have the conversation.

## The agility score fails in three ways at once
The clinic's 100% gathers three defects worth separating, because each has its own remedy.

1. **It measures presence, not effect.** The remedy is to look at what reached the user.
2. **It adds up things that do not offset each other.** Having a board does not make up for not delivering. An average hides the component that stands at zero, and the product is worth what its worst part is worth.
3. **It becomes a target.** As soon as the score decides a bonus, keeping the ritual is cheaper than solving the problem. That is the theme of [aula:goodhart].

Five-level agile maturity models suffer from all three. They help when they serve as a script for a conversation inside the team. They do harm when they compare teams or justify a purchase.

## "Agile works" is a claim with less support than it seems
Look for the basis of the sentence and you will find very different rungs.

| Study | Design and sample | What it lets you say | What it does not |
|---|---|---|---|
| Dybå and Dingsøyr (2008) | Review of 33 primary studies up to 2005 | There are reports of gains in satisfaction and adaptation | The strength of evidence was graded **very low** |
| Serrador and Pinto (2015) | Questionnaire, 1,002 projects | More agile use goes with more reported success | Cause: respondents described projects they already knew had gone well or badly |
| Kuhrmann and others (2022) | Questionnaire, 556 responses | Practices weigh more than the method's label | Effect on results: it measured perceived agility |
| Hanslo and Tanner (2026) | Questionnaire, 208 people | Team, management and governance are associated with success | That the level of agile does not matter in another context |
| Kagan and others (2026) | Experiments, 638 participants | Switching caused improvement in certain tasks | How large it is in a project with people, deadlines and politics |

The first case deserves a full reading. Of the 33 studies, 25 did not have a recruitment strategy suited to their aim, and 23 made no comparison with another group. The three that saw a productivity gain for agile did not secure an unbiased comparison either [@dyba2008, p. 850-851]. It is an old review, dominated by Extreme Programming, and research has improved since.

The second shows a subtle threat. The people invited described one more successful project and one less successful one [@serradorresumo]. Those who remember a success tend to remember it as flexible and collaborative. The memory of the result tints the memory of the method.

## Two numbers that move together may never touch
There is an even plainer explanation for the correlation between agile and success: a third thing pulls both. Organisations with experienced people, sponsorship and little artificial hurry adopt agile with less trouble **and** deliver better, with any method.

Picture that world in numbers. Agile, here, causes nothing: both it and success depend on a common base that nobody measured.

| Part of the score | Weight in the agile score | Weight in the success score |
|---|---|---|
| Common base (experience, sponsorship) | 0.6 | 0.6 |
| Own part, unconnected with the other | 0.8 | 0.8 |

The sum fits in three lines. Suppose that the base and the own parts vary with no connection between them, all with variance 1.

1. The variance of each score is $0.6^2 + 0.8^2 = 0.36 + 0.64 = 1$.
2. The two scores share only the base. The covariance between them is $0.6 \times 0.6 = 0.36$.
3. With variance 1 on both sides, the correlation is the covariance itself: **0.36**.

Now compare only projects with the same base. What is left in each score is its own part, and neither knows about the other: the correlation is **zero**. A draw of 20,000 invented projects, made for this lesson, gave 0.36 for all of them and 0.01 for those with nearly the same base.

The correlation of 0.36 comes out of a world in which adopting agile does not change the result of a single project. When we compare projects with a similar base, it disappears. A questionnaire that does not measure the base will see the 0.36 and write that agile improves projects.

That does not prove the real effect is zero. It proves that correlation data cannot tell the two worlds apart. To separate them you would need to compare similar projects, follow the same teams before and after, or draw lots for who changes first.

## A public case in which the name did not help
In 2010 the British Department for Work and Pensions began Universal Credit, which would merge several social benefits into one. The traditional method would have put the launch in April 2015. The Department wanted October 2013 and chose an agile approach, the first time for a programme of that size. The National Audit Office examined the programme in 2013 [@nao2013, p. 7-8; @nao2013, p. 30-31].

What the audit recorded:

- difficulty in fitting agile into existing contracts, governance and assurance;
- the absence, throughout the programme, of a detailed view of how the service would work, despite repeated warnings;
- **no adequate measures of progress**;
- a fortress mentality in the team and a culture of reporting only good news;
- £34 million of IT assets written off, 17% of the total.

Both supporters and critics of agile use this case, and both read half of it. The method was chosen to fit a date whose origin the Department could not explain, and the Cabinet Office took the view that, before the 2013 reset, agile had **never** been appropriately adopted there [@nao2013, p. 31]. Go back to the principles. The seventh speaks of working software as the measure of progress, and there was no measure. The fifth speaks of trust, and only good news circulated.

The case does not prove that agile fails, nor that it would have worked had it been "real". That second argument is a trap: if every failure is explained by a lack of purity, no evidence could ever count against the method. What the case shows is more modest and more useful. Changing the vocabulary without touching contract, deadline, measurement and the freedom to give bad news leaves the risk where it was, with the added drawback that it is harder to see.

## A second case, told as a victory, also has two sides
The FBI had been trying to replace its investigation system since the early 2000s. The first attempt was abandoned. The second, Sentinel, began in 2006, ran late and grew dearer. In 2010 the bureau took management and much of the development away from the contractor, and adopted a 48-week agile plan [@charette2010]. The system came into use in July 2012. It is one of the most repeated examples of agile working in government.

The auditors tell a richer story. In week 44 of the 48 planned, half of the planned functions were ready, and the plan grew to 68 weeks [@charette2012]. So the system arrived with a delay that the short cycles made **visible** early, not on the promised date. Seeing the delay before the end already has value: it leaves time to decide.

Two years after the launch, the inspectorate asked the users [@oig2014]:

- most said the system had improved the bureau's work as a whole and the sharing of information;
- most special agents said it **reduced** their daily productivity, because of the time spent indexing documents;
- only 42% of those who used the search often found what they needed;
- the budget went from 451 to 551.4 million dollars, adding operation, maintenance and new functions.

Compare it with Universal Credit. In both, the word "agile" appears in the middle of a programme in trouble. In one, contracts and controls stayed as they were. In the other, the bureau changed who decided: it brought development in house. That is a difference in **decision rights**, not in ceremony, and it matches the economic reading of the incomplete contract. Two cases do not prove that explanation, and there are many other differences between them.

The detail about indexing deserves to be remembered. Someone checked, every two weeks, that the function was finished. Apparently nobody measured how heavy it was for the people doing the investigating. An accepted function and a function that helps are different things, even in a project that came off.

## Who pays when the practice becomes control
The Manifesto speaks of environment and trust. Research on work asks whether the promise is kept, and for whom.

Hodgson and Briand followed a team in a Canadian game studio, with interviews and observation. The title of the article already carries the diagnosis, speaking of illusions of autonomy: the agile team's freedom is examined within financial and organisational power relations it does not control [@hodgson2013]. Visibility is the delicate point. A board that shows the work to those who do it helps them coordinate. The same board, read by those who appraise, becomes hour-by-hour surveillance.

On the other side, Pfeiffer, Sauer and Ritter studied cases of software development and concluded that agile methods **can** protect against stress and self-exploitation. The safe space, they say, is fragile and needs the organisation's backing [@pfeiffer2019]. Meier and colleagues, with surveys from 2014 and 2016, saw that stress remained common in agile teams, above all among people with less experience, and that avoiding it was associated with collaborative and technical practices together [@meier2018].

The three studies do not clash. The effect on people depends on who can say no. An honest check fits into three questions:

- When a new request arrives in mid-cycle, does something leave? Who decides what?
- Are the team's data used to compare people?
- Has anyone ever stopped a practice because it did harm, and what happened to that person?

## When agility arrives by memo
A fictional lift maintenance company has 14 technology teams. In March, all of them received this message:

*"From 30 June, all 14 teams will work in an agile way. Daily meeting at 9.30, two-week sprints, a board on the single template. Otávio, from transformation, will monitor adoption. There will be no exceptions."*

Rosana's team builds the system that sends engineers to buildings. For three years, at 6.40, she and two colleagues have spent ten minutes talking to those about to go out. That is where they learn that an address is cut off on the screen, or that a part has a new code. At 9.30 the engineers are inside a lift shaft. The memo created a daily meeting and, without knowing it, abolished the one that worked.

Rosana replies the same afternoon: "this is theatre". It is worth pausing before agreeing with her entirely.

**Celina**, the director who signed it, was embarrassed in December. Three teams said all was well until the day before, and the board heard about the delay from a customer. She wants to see all 14 in the same way. **Otávio** has watched "everyone does it their own way" become an excuse for nobody to show anything, and his contract will be judged on adoption. **Edmar**, the newest developer on Rosana's team, does not think the memo is theatre. With it, there would be a list in plain view. Today the order of the work lives in Rosana's head, and he discovers the priorities by getting them wrong. People who defend the team's way are sometimes defending their own place in it too.

The answer that reached Celina was written by Noa, the area's principal. She had two reasonable paths to hand. The first was to comply and repair later: the order spares small teams years of argument, and a common base helps anyone who moves between them. The second was to ask for each team to choose: it preserves what works, and leaves Edmar without the list and Celina without an answer. Noa separated what the memo had mixed together:

- **The same for all, with no exception.** A visible list of work, in order. Every fortnight, something in use shown to those who use it. A delay reported on the day it is known.
- **Up to each team, in writing.** Which meetings it holds, at what time and with whom. One line says what each of them allows to change.
- **A date to review.** In 90 days, compare warnings of delay and new things in use. Nobody counts meetings.

The price showed up quickly. Celina lost the sentence "100% of teams are agile", which was already in the draft of her presentation to the board. Five teams asked for arrangements of their own, and two were told no: one wanted to show its work once every six months. And Rosana had to write the list, in order, where Edmar could see it. That was the part she liked least.

**What research says about ordering it.** Riemenschneider, Hardgrave and Davis asked 128 software developers in a large organisation whether they meant to follow the methodology it had deployed. The company's order carried weight. So did perceived usefulness, compatibility with how they worked, and the opinion of colleagues and supervisors [@riemenschneider2002]. In another field article, the same names found the four factors again, and the order had the **weakest** direct influence of them. Their conclusion is that a mandate does not guarantee continued use [@hardgrave2003].

That does not license the sentence "orders do not work". This one worked, in part. We read both abstracts; the studies measure stated intention, predate the spread of agile and each come from a single organisation, perhaps the same one. What they support is more modest: if the practice neither seems useful nor fits the day, the memo buys attendance and little beyond it. That is why Noa's question to the 14 teams was "what does this get in the way of that works today?", and not "do you agree?".

::: exercicio The reply to the memo
Your team has received a similar order, and one of the practices it demands puts an end to something that works. Write the reply to whoever signed it, in up to eight sentences. Then write one sentence on what you, personally, lose if the order stands.
:::
::: solucao
One version: "Celina, seeing delays early is a good aim, and we support it. At 9.30 the engineers are on a job; our conversation with them is at 6.40 and changed 11 items on the list last quarter. We propose to keep that time. We will adopt the ordered list and the fortnightly demonstration from Monday. If within 90 days you hear about one of our delays from somebody else, we move to the single model without argument. Could you reply by Friday?" And the personal sentence: "I lose the freedom to change the order of the work without explaining".

**Marking, from 0 to 5.** Recognises the real problem of whoever gave the order (1). Shows with a fact what the current practice changes (1). Accepts some part that costs its own team something (1). Offers a criterion that could prove the other side right (1). The personal sentence names a genuine loss, and not a virtue in disguise (1).
:::

**One step up.** A principal translates the order into two or three non-negotiable results and takes the translation to whoever signed it, before 14 teams invent 14 kinds of obedience. A director recognises the memo's route. In December, three teams hid a delay because the last person to report one had been called into her office. Her answer was to demand meetings, and no meeting repairs what happens to the person who speaks up. The agreement on what counts as finished, which also changes meaning when it comes from above, is in [aula:dod].

## In Brazil, the data speak of expectations, culture and contracts
The most cited national survey is that of Melo and co-authors, with 471 responses gathered in 2011. The main reason for adopting agile was to increase productivity, marked as very important or more by 91%. The initiative came above all from teams and technical leads, not from top management [@melo2013, p. 12-13]. It is a convenience sample, gathered from the community's mailing lists and events, which tends to hear those who already like the subject. And the declared reason contrasts with the 2001 text, which speaks of value to the customer and of simplicity, not of producing more.

Fourteen years later, José Renato Carpi's master's dissertation at Unicamp consulted experienced professionals to rank the challenges of agile culture in Brazilian organisations. The largest was organisational culture itself; the smallest, project execution. The author's interpretation is that companies believe they already know how to execute [@carpi2025]. Isaque Vacari's dissertation, at PUCRS, interviewed four teams in two public bodies and concluded that adoption is possible, with barriers such as the habit of detailing everything at the start and lack of experience [@vacari2015].

A case from the financial sector completes the picture. In the payments company studied by Franzolin, the largest barriers were bureaucratic culture, lack of customer participation and a controlling management style [@franzolin2019, p. 6]. The detail of the second is instructive. One of the interviewees was himself or herself the internal customer, and put the low participation down to lack of time. Interested departments failed to send a representative [@franzolin2019, p. 111]. The value "customer collaboration" failed because of diaries, not convictions: nobody had released anybody's hours.

The same research helps to undo a prejudice. There was a belief in the company that hiring young people would solve it. But half or more of the respondents between 20 and 40 also reported difficulty with agile, and the author concludes that age does not guarantee mastery [@franzolin2019, p. 114]. There are few respondents, in one company. It serves as a warning against a shortcut, not as a statistic.

In the public sector, the value "collaboration over contract" meets the law. Brazil's federal audit court, the Tribunal de Contas da União (TCU), surveyed the risks of contracting with agile methods and concluded that adoption is **viable**. The risks listed include an adaptation that distorts the essence of the method, demands for unnecessary artefacts, repeated payment for the same function, no delivery into production for real use, and payment not based on results [@tcu2013]. It is a list of rituals without value, written by an audit body.

The rule that followed went further. Portaria SGD/MGI No. 750, of 2023, an order of the Brazilian digital government office, applies to federal bodies in the Executive's IT system. Its art. 4 asks that contracts for software development be guided, **preferably**, by agile methodology. Art. 5 admits, among the forms of payment, a fixed amount per sprint carried out, tied to minimum service levels [@portaria750].

Notice the tension. Paying per sprint buys capacity and makes management lighter, and it pays by the calendar. What stops the sprint from becoming a paid ritual is the service level: if it measures documents delivered, the contract buys theatre; if it measures functions in use, with quality, it buys results. We read the body of the order in a legal repository, without the annexes, and did not check later amendments beyond those it shows. Before contracting, consult the version in force and your legal team.

# agora
## For Monday: one page that separates value from ritual
Before the exercises, the instrument. It fits on one sheet and replaces the agility score. Fill it in with the team, one row per practice. The first three are filled in with the clinic's case.

| Practice | Which value it serves | What it promises | Sign that it delivered | How often | Who can change it | Decision and date |
|---|---|---|---|---|---|---|
| Weekly report | None we know of | Informed directors | Someone decided something with it | Weekly | Team and directors | Becomes one line; review in 30 days |
| Minutes | Required record | Proof of the decision on prescriptions | We found the record when asked | Rare | Clinical lead | Keep only that part |
| Talk with pet owners | Collaboration | Correct course early | An item joined or left the list | Weekly | Team | Keep |

The **how often** column comes from the Poisson sum: it stops you from condemning in a month what exists for the rare event. The **who can change it** column comes from the studies on control: if the answer is "nobody here", the problem lies outside the team, and the sheet should go to whoever has the authority.

**When not to use it.** If the team has recently been through redundancies or punishment, the sheet will be read as a list of cuts. Take care of that first ([aula:segpsico]). If a law requires the practice, the question becomes how to comply with less waste, and interpreting the law belongs to the legal team.

## Four objections that will come up, and what to answer
**"If I drop the report, I lose control."** Ask which decision the report fed in the last three months. If there was one, keep the information that supported it and cut the rest. If there was none, the control was already gone. Offer something better in return: seeing the function in use, every two weeks.

**"Our sector is regulated, we cannot be agile here."** The rule says what must be recorded and for how long. It rarely says in what order to work. Take the list of mandatory records to the legal team, include them in the definition of being done, and carry on with short cycles. The reading with a floor, from the first part, was made for this case.

**"We tried it already, and it did not work."** This is the most valuable objection. Ask what was changed besides the meetings: who decided, how payment worked, what was measured. If the answer is "nothing", the attempt tested the ritual. If the answer is concrete, you have gained the diagnosis you were missing.

**"Then give me a date."** Give a range, with what it assumes, and say on which day the range will get narrower. The Manifesto places responding to change above the plan; it does not tell you to hide the plan. Those who refuse to talk about dates in the name of agile confirm the prejudice of whoever asked. The lessons on [aula:faixa] and [aula:previsao] show how to do the sum.

In all of them, the shape of the answer is the same. Acknowledge what the person is protecting, because it is almost always something on the right-hand side, and it has value. Then show a cheaper way of protecting the same thing.

## Exercises
::: exercicio 1. Basic: find the value
For each sentence, say which value of the Manifesto it invokes and whether it uses it well: (a) "we are agile, so we do not write down the reasons for decisions"; (b) "we showed the screen to three receptionists before finishing it"; (c) "the contract fixes scope, deadline and price, and we respond to change".
:::
::: solucao
(a) It invokes software over documentation, and uses it badly: it reads "over" as "instead of". The reason for a decision is the short record the software does not show. (b) It invokes collaboration and working software, and uses them well, provided something can change after the conversation. (c) It invokes responding to change, and the promise is empty: with all three sides closed, every change will be paid for in quality or overtime. One of the three has to stay open.
:::
::: exercicio 2. Intermediate: the weight that decides
Two options for next week, scored from 0 to 10 for value to the user ($a$) and safety of the record ($b$): P = (8, 2) and Q = (5, 6). For which left-side weights $w$ does P win? What changes if the clinic requires $b \ge 4$?
:::
::: solucao
P wins when $8w + 2(1-w) > 5w + 6(1-w)$, that is, $6w + 2 > 6 - w$, so $w > 4/7 \approx 0.57$. Anyone who clearly values the left side picks P. With the floor, P leaves the contest whatever the weight, and Q is the answer. The useful discussion is about the floor: does it come from a real obligation or from a fear nobody has examined?
:::
::: exercicio 3. Intermediate: how long to wait
An access review finds a serious problem every six months, on average. The directors want to cut it because it went four months without finding anything. What is the chance of that happening with the review working? What information is missing for a decision?
:::
::: solucao
$\lambda = 1/6$ a month and $t = 4$, so $e^{-4/6} \approx 0.51$. It is like tossing heads. The silence says almost nothing. What is missing is the cost of the review, the expected harm of a problem left unfound and the chance that another control would catch it. If the average harm is £60,000 and the review costs £4,000 a month, it pays for itself on average: it prevents $60/6 = 10$ thousand a month and costs 4 thousand. The figures are invented.
:::
::: exercicio 4. Advanced: the right cycle for two parts
At the clinic, the booking screen loses 8% of its decisions a week and the vaccination module loses 0.5%. The fixed cost per cycle is 0.5 of a week. Work out $c^{*}$ for each. The team proposes a single four-week cycle. How much useful fraction does each part lose?
:::
::: solucao
For the screen, $c^{*} = (0.5 + \sqrt{0.25 + 2/0.08})/2 \approx 2.76$ weeks, with a useful fraction of 65.7%. At four weeks it falls to 63.5%. For vaccinations, $c^{*} = (0.5 + \sqrt{0.25 + 2/0.005})/2 \approx 10.25$ weeks, with 90.4%; at four weeks, 85.8%.

The loss from the single cycle is about 2 points in one case and nearly 5 in the other. The curve is flat near the maximum, so missing the cycle by a little costs little. The gain from one calendar, with less coordination, may make up for it. The dear mistake lies at the extremes: a one-year cycle for the screen would leave less than 2% of work still valid.
:::
::: exercicio 5. Advanced: criticise the study
A consultancy publishes: "we heard 1,200 managers; companies with high agile maturity are 60% more successful". List four reasons not to conclude that agile caused the success, and design the comparison you would ask for.
:::
::: solucao
(1) The same person reported maturity and success, and a general impression contaminates both answers. (2) A third thing, such as sponsorship or experience, may pull both. (3) Those who failed and gave up on agile may not have answered at all. (4) The publisher sells the solution, and defined "maturity" itself. It also fails to say what "60% more" is: a difference in points or a ratio, and on what base.

The better comparison: choose twenty similar teams, measure beforehand the time between decision and use and the satisfaction of users, reported **by the users**; draw lots for ten to change now and ten to change in six months; compare the two curves. That is a stepped-wedge design. It remains imperfect, because the teams talk to each other.
:::

::: exercicio 6. Advanced: what Ontario lets you conclude
In the Ontario study, the odds ratio for death after the list was 0.91, with a 95% interval from 0.80 to 1.03. (a) Is the sentence "the list does not work" correct? (b) Supposing the true value were 0.91, how many fewer deaths would there be in 100,000 operations, with an initial risk of 0.71%? (c) Translate the situation to a study of agile.
:::
::: solucao
(a) No. The interval includes 1, so the data are compatible with no effect, and it also includes a 20% fall and a 3% rise. The correct sentence is "no effect was demonstrated, and an effect as large as that of 2009, close to half, lies outside the interval". (b) With so small a risk, the odds ratio is almost equal to the risk ratio: $0.71\% \cdot 0.91 \approx 0.65\%$. That is about 64 fewer deaths in 100,000. A "non-significant" effect can matter a great deal, if it is real. (c) A questionnaire that finds no relationship between agile and success does not prove there is none either. Look at the interval: does it exclude the effect the supplier promises? If it does, you can already decide, even without knowing the exact value.
:::

::: exercicio 7. Qualifying level: the council that wants to be agile
**The case, fictional.** The health department of a medium-sized city has an appointment app built by a contractor. The contract pays a fixed amount per two-week sprint. Last year's data:

- 24 sprints paid, all with minutes, demonstration and approved report;
- 3 versions reached the health centres, in April, May and November;
- the department staff's satisfaction score for the contractor: 9.1 out of 10;
- at reception desks, 41% of appointments are still booked on paper, against 44% the year before;
- the contractor says the department's acceptance testing takes 11 weeks; the department says it receives faulty versions;
- internal audit praised the documentation and recommended renewal.

The head of department asks: "should we renew, change contractor or give up on agile?". Write an opinion of up to two pages. State what the data support, what they do not, your recommendation and what would change your mind.
:::
::: solucao
**What the data support.** There is decoupling: 24 cycles of ceremony and 3 of use. Payment is tied to the calendar, and the calendar was kept. The change in the result that matters, from 44% to 41%, is small, and without knowing the year-to-year variation or whether more centres joined, it cannot be attributed to the app.

**What they do not support.** That the contractor is poor: 11 weeks of acceptance testing would explain a long gap on their own. That the department is to blame: faulty versions would explain the delay too. Both accounts may be true and feed each other: slow acceptance piles up changes, larger versions bring more faults, and more faults slow acceptance further. The 9.1 score measures the relationship with the department's staff, not the service to the reception desk. The audit's praise vouches for documents.

**One defensible recommendation.** Extend for a short period, with three changes: (1) a service level tied to use, such as the number of centres running the new version within three weeks of its being ready; (2) one person from a health centre with released hours to take part in acceptance; (3) measure, for three months, the time in each stage between ready and in use, to find where the queue is. The legal team says whether the current contract allows the service level to change or whether a new procurement is needed.

**Another equally defensible one.** Do not renew, and tender again, if the contract cannot change or if there is already a formal record of recurring faults. The cost is a transition of months with paper still alive at the reception desks.

**What would change the recommendation.** If the measurement shows that eight of the eleven weeks are spent waiting for a signature, the problem belongs to the department, and changing contractor will not solve it. If it shows rework from faults in every version, the contractor is not delivering what was paid for.

**How to mark it.** Two points for separating ritual from use with the case's numbers; two for refusing to assign blame on the available data; two for proposing a measure that tells the hypotheses apart; two for treating contract, audit and reception as legitimate interests; one for stating the cost of the chosen option; one for saying what would change your mind. Anyone who answers "give up on agile" or "it was not real agile" without dealing with acceptance testing loses the first six.
:::

## A research project that fits in one term
**Question.** In teams that review their practices with the sheet above, does the gap between deliveries into use shrink more than in those that do not?

**Method.** An interrupted time series with a comparison group, in 8 to 12 teams of one organisation. Half use the sheet in the first quarter; the rest, in the second. Lots decide who starts.

**Data.** Dates of entry into use, taken from the release log and not from interviews. Add the count of practices changed and one anonymous monthly question on workload.

**Threats to validity.** The teams talk, and the second group gets ahead of itself. The period includes holidays and year-end closing. Delivering more often can be achieved by slicing the same work, so also record whether anyone used it. With ten teams, only a large effect will be detectable: work out the power beforehand and publish the result even if it is null.

**Ethics.** No comparison between people. Teams receive their own data first and may leave.

# lembrar
## What is in dispute today
::: debate Does the Manifesto need rewriting?
Twenty-five years on, some people propose replacements. Britto and colleagues, from Ericsson, published in 2026 a manifesto for large-scale development with artificial intelligence. It copies even the form, with five sentences of the type "A over B": shared context and living knowledge over meetings and static documents, human intent and AI execution over manual handoffs between roles, and so on [@britto2026, p. 1].

The text is a proposal by practitioners, not a result. It has the merit of showing that the reason of 2001 still holds when the tool changes, and the risk of repeating the story: an attractive form that spreads before anyone measures. Read it with this lesson's grid: what bet does each sentence make, through which mechanism, and what would count against it?

On the other side are those who think the text was never the problem. Nagai's thesis proposes going back to the foundations and criticises the indiscriminate use of agile as a remedy for any project ailment [@nagai2024].
:::

::: debate Is agile a method, a mindset or a project of power?
Kuhrmann and colleagues conclude that agility cannot be defined at the process level alone [@kuhrmann2022]. Fugl-Meyer accepts that it is a method and a mindset and adds a third term: it is also a set of managerial beliefs that rearranges who is in charge, and for that reason it is not innocent [@fuglmeyer2023, p. 285]. The positions lead to different questions at adoption time. The first asks which practices help us. The second also asks who loses ground, and whether that person was heard.
:::

## Three open problems, and how to investigate them
::: aberto Is there a causal effect of agile on results, and how large is it?
Dybå and Dingsøyr's review asked for better studies in 2008. Hanslo and Tanner, in 2026, still suggest replication with a larger sample, more evenly spread across regions [@hanslo2026, p. 9].

*How to attack it:* a stepped introduction across teams, with an outcome measure that does not come from the adopters. *Threat:* agile is not a single treatment, and each team makes its own. Perhaps the right question is about one component at a time, as the experiment on switching did [@kagan2026].
:::
::: aberto Does agreeing with the value predict doing it?
Matton and colleagues say the scales have yet to be linked to external criteria, such as performance and team effectiveness, and validated in other countries [@matton2025, p. 7].

*How to attack it:* apply the two scales in Brazilian teams and observe, for three months, the decisions on record. *Threat:* answering the questionnaire already changes behaviour, and translating the sentences alters what they ask.
:::
::: aberto How do you contract for value without buying ritual?
The TCU's survey named the risks in 2013, and the 2023 order opened up payment per sprint with service levels [@tcu2013; @portaria750]. In this search we found no evaluation comparing the forms of payment by what reached the users.

*How to attack it:* the contracts and work orders are public. The gap between versions in use can be compared by type of payment. *Threat:* more capable bodies may choose certain forms, and the common base confounds the comparison again.
:::

## What would make this lesson change its conclusion
The lesson holds that a practice has to show which value it serves. Three findings would force it to retreat:

1. A study with random assignment showing gains in teams that adopt the whole package without discussing reasons. The discussion, then, would be dispensable.
2. Evidence that fixed cadence, alone, improves results even when nothing seems to change. There is a partial sign of this from the laboratory, covered in [aula:scrum].
3. Data showing that asking "what changed?" makes teams drop practices that protect against rare events. The question would cause the harm the Poisson table tries to prevent.

Until then, the short version serves. The Manifesto is a charter of preferences, written by one group, at one time. It helps you choose when two good things compete for the same hour. The rest is the team's work: pick the practice, say what you expect from it, and look.
