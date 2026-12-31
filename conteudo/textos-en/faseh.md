# ideia
## An adjustment changes the piece; a new cycle changes what was assumed
The first pass gave two questions: does the design cope? Does the promise change? They work because they point at different things. The first looks inwards, at the pieces and what they assume. The second looks outwards, at whoever received the promise.

What remains is to say what "cope" means. Every approved design carries assumptions that nobody repeats aloud. Alameda's assumed that a supplier would send a proof of identity, that one person analyses twenty cases a day and that requests arrive during office hours. While the assumptions hold, you work on the pieces. When one falls, working on the pieces is mending the answer to a question that has changed.

::: definicao Adjustment and new cycle, in this lesson
An **adjustment** is a change that keeps standing every assumption written in the approved design and every promise made on the strength of it. A **new cycle** is the work of revising an assumption or a promise, with the size of the part that depended on it. Between the two there is a zone of doubt, and it is settled by a short investigation, and not by a vote.
:::

The definition is the lesson's own. Notice what it does not say. It does not speak of cost, or quantity of code, or urgency. Replacing every server may be an adjustment. Changing one line that decides who is refused may call for a cycle.

TOGAF closes its method with a phase devoted to following the architecture after delivery and deciding when to start again. Its text asks for registration with The Open Group. We tried to open it on 29 December 2026 and landed on the sign-in screen. We did not read it, and nothing here summarises it. From the public page we know the structure of the standard and the date of its latest corrigendum [@c220]. The lesson answers the question of the phase with research and cases that are open.

## The danger lives in the change that looks small
In 1990 Rebecca Henderson and Kim Clark studied makers of the equipment that prints circuits on chips. Leading firms were falling to changes that looked modest. The explanation was to separate two things that are usually both called "change": replacing a **piece** and replacing the **link** between the pieces. An innovation that keeps the pieces and changes how they fit together destroys the knowledge the firm has about the whole. And it is hard to notice, because that knowledge is embedded in how the house is organised and exchanges information [@henderson1990].

Translate that to Alameda. Replacing the identity supplier with another that delivers the same proof, at the same moment, is replacing the piece. Accepting a supplier that delivers the proof **two minutes later** looks the same in the meeting. Only now the opening ends before the proof arrives. The order between the parts has changed. Whoever looks at the list of pieces sees no difference.

That gives a better question than "how much has changed?": **who talks to whom, when and with which data: has any of that changed?**

## Every system in use changes, and every changed system grows complicated
In the 1970s Meir Lehman observed large programs over many versions. He classified them by their relation to the world in which they run, and concluded that some are never finished: use changes the environment, the environment demands change, and maintenance does not end [@lehman1980]. His generalisations became known as the laws of software evolution.

"Law" is a strong word. A systematic review in 2013 followed four decades of studies and found frequent controversy about their validity; the last revision of the laws themselves was already some fifteen years old [@herraiz2013]. What can be carried away safely is more modest. A system in use is under pressure to change, and whoever plans as if delivery were the end plans wrongly.

## Changing bit by bit or in leaps: two schools
One school says that organisations change in **leaps**. Connie Gersick compared theories from six fields, from human development to biological evolution, and found the same pattern: long periods in which a deep structure allows only small adaptations, interrupted by short revolutions [@gersick1991]. In technology, Rajiv Sabherwal and colleagues followed three organisations and saw something similar between strategy and systems. The useful detail is the reason for the calm: sometimes all is well, and sometimes **those in charge do not notice that things are going badly**. The revolutions needed a combination of strong triggers, and the organisations hesitated [@sabherwal2001].

The other school answers that the best ones change **all the time**. Shona Brown and Kathleen Eisenhardt compared six computer firms. The successful ones combined a few clear rules with a great deal of conversation, ran cheap experiments about the future and moved from one project to the next at a **set pace** [@brown1997]. Karl Weick and Robert Quinn organised the debate: episodic change and continuous change start from different ideas about inertia, and call for different kinds of help [@weick1999].

Both fit in the same house, and this reading is the lesson's own. The adjustment is continuous change. The new cycle is the episode. The expensive mistake is to use one in place of the other: to treat as an episode what was routine, or to treat as routine, adjustment after adjustment, what already called for an episode.

## A plan can be born knowing which reactions it will have
People who design against floods cannot wait a hundred years to know whether they got it right. Marjolijn Haasnoot and colleagues, in the Netherlands, joined two methods into one. The plan defines a vision, commits to short-term actions and writes down what will be watched. For each sign there is a critical value, and each value has a prepared reaction [@haasnoot2013, p. 486-487].

The list of reactions is what interests us, because there are four, and not two.

| Planned reaction | What it does to the plan | At Alameda |
|---|---|---|
| Defend | Nothing changes in the plan; what it promised is protected | Temporary extra hands in the manual review |
| Correct | The plan is adjusted | New wording on the screen, which reduces unreadable photos |
| Seize | The plan is adjusted to gain something that has turned up | The supplier starts sending the proof in seconds; a wait is removed |
| Reassess | The assumptions have fallen; back to analysis | The proof has ceased to exist |

The first pass put the first three together under the name "adjustment". It is worth separating them, because **defending** solves nothing and is sometimes the right thing to do today. Davi needs extra hands in week 4, before anybody knows the cause. Mistaking the extra hands for the solution is the start of many years of extra hands.

The same authors call **tipping point** the condition in which an action no longer meets the objective, and observe that the exact date matters less than having the right order of magnitude [@haasnoot2013, p. 487].

## Each reaction has a different owner
A good part of the quarrels of week 4 is not about the diagnosis. It is about who may act without asking. The four reactions help to share it out. The table is the lesson's proposal.

| Reaction | Who decides | Typical time | What it has to record |
|---|---|---|---|
| Defend | Whoever operates | The same day | What was reinforced, and until when |
| Correct | The system's team | Days | What changed, and the distance from what was approved |
| Seize | The team, with whoever looks after the product | Weeks | The gain expected, to be checked later |
| Reassess | Whoever answers for the promise, with architecture | A month or more | The assumption that fell and the size of the cycle |

Two consequences. Davi does not need permission to defend himself, and whoever makes him wait for a committee has mistaken the first row for the fourth. And the team cannot, alone, treat the fall of an assumption as a correction, even if it knows how to code it in a day. The size of the work and the size of the decision are separate things.

The record in the first row deserves care. A defence with no date becomes the normal way of working. Six months later nobody remembers that the extra hands were temporary, and the dashboard says all is well, because three people are holding it up.

## What stays with the neighbouring lessons
The trigger written inside a single decision, with its anatomy, belongs to [aula:adrvivo]. How to plan returns *during* the design is in [aula:iteracao], and when to stop going round, in [aula:togaf]. The rule for moving a migration wave forward, with the statistics of looking several times, belongs to [aula:gateonda]. Checking the build belongs to the previous lesson, [aula:faseg]. Who may decide is in [aula:alcada], and how to lead people through the change, in [aula:mudar]. Here there is one question: **does what is live still answer what was assumed, and, if not, how big is the turn?**

# imagine
## The tile can be seen; the beam, only by whoever climbs up
**Where the roof is right.** The symptom is the same in both cases: water on the floor. Whoever decides by the size of the puddle gets it wrong. The decision comes from climbing up and looking at what holds the roof.

**Where it misleads.** A beam rots by itself, slowly, and a carpenter recognises rotten wood. A system's assumption can fall overnight, by the decision of somebody who has never heard of your roof, such as a supplier that changed its product. And nobody is born knowing how to recognise a rotten assumption. It has to have been written down.

**What it hides.** At the community centre, the people who get wet are the ones who decide on the repair. At the bank, whoever waits three days for the account takes no part in the meeting. Delay has a cost that does not show to those who delay, and that is why the limit has to be agreed beforehand, with somebody who speaks for whoever is under the drip.

# preveja
## We react to the signal and forget where it comes from
Caio saw 16% and wanted to stop everything. Marta asked for calm. Psychology has a name for what separates the two. Cade Massey and George Wu ran experiments in which people saw a sequence of signals and said whether they thought the world behind them had changed. The pattern was stable: we react mainly to the **signal** and only then to the **system** that produces it [@massey2005].

This produces two opposite errors, and each has its place.

- In a **stable environment with a noisy signal**, we react **too much**. The weekly rate of a small channel wobbles, and each wobble becomes a meeting.
- In an **unstable environment with a precise signal**, we react **too little**. The supplier said in writing that it was going to stop, and nobody acted.

Alameda managed both at once. It took fright at 16%, which was weak as a signal, and ignored the e-mail, which was strong.

One would expect experience to correct this. Ye Li, Massey and Wu tested that in a 2025 study, with each participant doing 20 rounds in the same environment. The pattern shrank little. There was improvement in some conditions with a clear signal, and none in others [@li2025, abstract]. They point out that in the laboratory the feedback was immediate and sharp. In life it is usually late and ambiguous. And they mention a way out: rules agreed beforehand, which limit the freedom of whoever decides, to avoid chasing noise [@li2025, section 6.1].

It is an argument in favour of Alameda's sheet that does not depend on discipline or character. **The rule written beforehand makes up for an error that practice does not correct.** These are experiments with urns and probabilities, and the step to architecture meetings is the lesson's inference.

## Eight small steps look like eight small steps
The second mistake of prediction is to add badly. Each change was assessed, each moved the response time by 3%, and each time somebody rightly said that 3% is nothing.

```svg alt="Eight growing bars, from 3% to 27%. In each one, only the yellow tip, about 3%, belongs to that change" legenda="Whoever looks at the yellow tip always sees 3%. Whoever looks at the whole bar sees 27%."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Eight changes of 3%</text><path d="M40 206H384" stroke="#a9b7c6" stroke-width="1.5"/><rect x="46" y="190.4" width="30" height="15.6" rx="4" fill="#6aaeff"/><rect x="46" y="190.4" width="30" height="15.6" rx="3" fill="#facc15"/><text x="61" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="61" y="183.4" font-size="15" text-anchor="middle" fill="#e6edf3">3%</text><rect x="88" y="174.3" width="30" height="31.7" rx="4" fill="#6aaeff"/><rect x="88" y="174.3" width="30" height="16.1" rx="3" fill="#facc15"/><text x="103" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><rect x="130" y="157.8" width="30" height="48.2" rx="4" fill="#6aaeff"/><rect x="130" y="157.8" width="30" height="16.6" rx="3" fill="#facc15"/><text x="145" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><rect x="172" y="140.7" width="30" height="65.3" rx="4" fill="#6aaeff"/><rect x="172" y="140.7" width="30" height="17.0" rx="3" fill="#facc15"/><text x="187" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="187" y="133.7" font-size="15" text-anchor="middle" fill="#e6edf3">13%</text><rect x="214" y="123.2" width="30" height="82.8" rx="4" fill="#6aaeff"/><rect x="214" y="123.2" width="30" height="17.6" rx="3" fill="#facc15"/><text x="229" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><rect x="256" y="105.1" width="30" height="100.9" rx="4" fill="#6aaeff"/><rect x="256" y="105.1" width="30" height="18.1" rx="3" fill="#facc15"/><text x="271" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><rect x="298" y="86.5" width="30" height="119.5" rx="4" fill="#6aaeff"/><rect x="298" y="86.5" width="30" height="18.6" rx="3" fill="#facc15"/><text x="313" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><rect x="340" y="67.3" width="30" height="138.7" rx="4" fill="#6aaeff"/><rect x="340" y="67.3" width="30" height="19.2" rx="3" fill="#facc15"/><text x="355" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><text x="355" y="60.3" font-size="15" text-anchor="middle" fill="#e6edf3">27%</text><text x="44" y="60" font-size="15" text-anchor="start" fill="#facc15">yellow: this change</text><text x="44" y="82" font-size="15" text-anchor="start" fill="#6aaeff">blue: since approval</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">change number</text></svg>
```

After eight, the time has grown by 27%, because $1.03^8 \approx 1.267$. Nobody approved 27%. The question "has it changed much since last time?" got the answer "no" eight times, and all eight were right.

The American agency that regulates medical devices knows this path well. When a manufacturer modifies a device that has already been cleared, it has to decide whether the change calls for a new submission. The guidance is to compare the modified device with **what was last cleared**, and not with the previous version. If the accumulated effect passes the limit, the new submission is due, even if no step on its own called for it [@fda2017a, p. 10].

For architecture, the translation is one more line on the sheet: beside "change since the previous version", a column "**distance from the approved design**".

## Under threat, the first idea is usually to touch the thermometer
In the first pass, Caio admitted that he was going to change the alarm limit. It is not dishonesty. When a number is uncomfortable there are three things to touch, which are the system, the promise and the limit, and the last is the cheapest and the nearest to hand. Changing the limit can be right. The part "Line by line" gives the condition: the limit changes **when the cause is known**, and with the same ceremony with which it was created.

# rodar
## What "two weeks running" buys and what it costs
Alameda's rule is to open a review when the rate passes 15% for two weeks running. It looks like common sense. We can say exactly what it does.

Let $p$ be the chance that any given week passes the limit. Waiting for $k$ weeks in a row, the average time to the alarm is

$$ T_1 = \frac{1}{p}, \qquad T_2 = \frac{1+p}{p^2}, \qquad T_3 = \frac{1+p+p^2}{p^3} $$

If all is well and the rate wobbles by chance, $p$ is small, and we want $T$ large: it is the time between false alarms. If something has broken, $p$ is large, and we want $T$ small: it is the delay until we notice. Suppose, with invented numbers, 5% in a good week and 70% after the defect.

| Rule | Between false alarms | Delay after the defect |
|---|---|---|
| One week | 20 weeks | 1.4 weeks |
| Two running | 420 weeks | 3.5 weeks |
| Three running | 8,420 weeks | 6.4 weeks |

```svg alt="Three rows. One week: false alarm every 20 weeks, delay of 1.4. Two: every 8 years, 3.5. Three: every 160 years, 6.4" legenda="Going from one to two buys a great deal of quiet for two weeks of delay. From two to three, it buys quiet nobody will use."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Quiet bought, delay paid</text><text x="130" y="56" font-size="15" text-anchor="middle" fill="#34d399">false alarm every</text><text x="316" y="56" font-size="15" text-anchor="middle" fill="#fb8b8b">delay</text><text x="20" y="96" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">1</text><rect x="50" y="74" width="160" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="130" y="96" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">20 weeks</text><rect x="240" y="80" width="20" height="22" rx="5" fill="#fb8b8b"/><text x="268" y="96" font-size="15" text-anchor="start" fill="#e6edf3">1.4</text><text x="20" y="146" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">2</text><rect x="50" y="124" width="160" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="130" y="146" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">8 years</text><rect x="240" y="130" width="49" height="22" rx="5" fill="#fb8b8b"/><text x="297" y="146" font-size="15" text-anchor="start" fill="#e6edf3">3.5</text><text x="20" y="196" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">3</text><rect x="50" y="174" width="160" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="130" y="196" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">160 years</text><rect x="240" y="180" width="90" height="22" rx="5" fill="#fb8b8b"/><text x="338" y="196" font-size="15" text-anchor="start" fill="#e6edf3">6.4</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#facc15">consecutive weeks required (yellow)</text></svg>
```

Going from one to two weeks multiplies the quiet by 21 and costs two weeks of delay. It is an excellent purchase. Going from two to three swaps one false alarm every eight years for one every 160, and costs three more weeks. Nobody needs that much quiet.

The sum assumes independent weeks. If a month-long campaign pulls four weeks up, "two running" protects far less than the table says.

::: demonstracao Where the second formula comes from
Call $T_2$ the average wait starting from zero, and $S$ the average wait when the previous week has already passed the limit. Starting from zero, one week is spent; with chance $p$ we go to $S$, and with $1-p$ we go back to zero: $T_2 = 1 + pS + (1-p)T_2$. From $S$, one week is spent; with chance $p$ it is over, and with $1-p$ we go back to zero: $S = 1 + (1-p)T_2$.

Substituting, $T_2 = 1 + p + p(1-p)T_2 + (1-p)T_2 = 1 + p + (1-p^2)\,T_2$. So $p^2\,T_2 = 1 + p$, and $T_2 = (1+p)/p^2$.
:::

## The same limit is harsh on a small group and blind with a large one
The partner channel has 40 requests a week; the app, 400. Both are healthy, with 10% going to manual review. How often does each pass 15% by pure chance?

| Requests in the week | Passes 15% with no defect (rate 10%) | Passes 15% with a defect (rate 19%) |
|---|---|---|
| 40 | 10% of weeks | 66% of weeks |
| 120 | 3% | 84% |
| 400 | under 0.1% | 98% |

The number 15% does not mean the same thing in the three rows. In the group of 40, one bad week in ten is luck. In the group of 400, one week above the limit is already almost proof, and waiting for the second is losing time.

A practical rule, the lesson's own: **choose the limit by the size of the group, or the number of weeks by the size of the group**. A single limit for every channel will bother the small one for nothing or leave the large one to suffer. The values come from the binomial distribution, with independent requests.

## Five weeks as seen by somebody who accumulates suspicion
Counting weeks in a row throws information away: 12% after 16% resets everything, as if the second week had not existed. There are two ways of accumulating.

The first is **adding up the excesses**. The technique is called the cumulative sum, it is used in factories, and the NIST handbook recommends it when the shift to be found is small [@nistcusum]. Choose a reference between normal and bad, here 12.5%, add what goes beyond it and never let the sum turn negative. The alarm rings at 8.

| Week | Rate | Beyond 12.5 by | Sum | Alarm? |
|---|---|---|---|---|
| 1 | 10% | −2.5 | 0 | No |
| 2 | 16% | +3.5 | 3.5 | No |
| 3 | 12% | −0.5 | 3.0 | No |
| 4 | 18% | +5.5 | 8.5 | **Yes** |
| 5 | 19% | +6.5 | 15.0 | Yes |

The sum remembers. It rings in week 4, one before the agreed rule, without having rung in week 2.

The second is **updating a chance**. Suppose that each week there is a 2% chance of something breaking. A week above the limit happens 10% of the time when all is well and 70% when it is not. By Bayes' rule, the chance that there is already a defect follows this path: 0.7% → 16% → 7% → 40% → **83%**.

In week 2, at 16%, there were five chances in six that it was nothing. Caio would have been wrong to stop everything. In week 4, at 40%, it was already worth looking.

## When 40% is already reason to open
"Worth looking" has a sum too. Opening the review for nothing costs hours from six people; say 60 thousand reais. Failing to open it when the defect exists costs one more week of slow review and waiting customers; say 90 thousand. Opening pays when the chance of a defect passes

$$ \frac{60}{60 + 90} = 40\% $$

If waiting costs 240 thousand, the threshold falls to 20%, and week 4 passes with room to spare. If it costs 20 thousand, it rises to 75%, and it pays to wait for week 5. **The alarm limit is a price, and not a property of the system.** When somebody asks to change it, the good question is "which of the two costs has changed?".

This settles the exception that the first pass left in the air. A security failure does not wait for the second week because the cost of waiting is far greater than that of looking for nothing. It is the same rule, with other numbers.

## Two days of investigation are worth more than they look
Between "adjustment" and "new cycle" lies the zone of doubt. The temptation is to vote. See what a short investigation buys.

Alameda thinks there is a 40% chance that an assumption has fallen. If it treats as an adjustment what called for a cycle, it loses 300 thousand in weeks of workarounds. If it opens a cycle when an adjustment was enough, it loses 200 thousand. These are invented numbers.

- Adjusting without looking: $0.4 \times 300 = 120$ thousand of expected loss.
- Opening the cycle without looking: $0.6 \times 200 = 120$ thousand.

A tie. It is the situation in which the meeting lasts three hours, because both sides are right. It is also the one in which **information is worth most**.

Suppose that following ten requests from beginning to end, for two days, costs 10 thousand and gives the right answer 85% of the time, in both directions.

$$ 0.4 \times 0.15 \times 300 + 0.6 \times 0.15 \times 200 + 10 = 18 + 18 + 10 = 46 $$

From 120 to 46. The investigation saves 74 thousand, with its own 10 already counted. If the doubt were small, with a 5% chance that the assumption had fallen, adjusting without looking would cost 15 thousand, and the investigation would not pay. **Investigate when the room is divided, and decide when it is not.** The custom is the opposite: people argue over the tie and investigate the obvious.

## When to open a cycle: too early and too late both have a price
Now the larger size. A new cycle is expensive in itself: stopping people, reopening decisions, migrating. And putting it off costs too, because the old design charges a little more each week in workarounds and rework.

Suppose that the cycle costs 480 thousand and that the cost of living with the old design grows by 10 thousand a week, every week. Repeating cycles every $t$ weeks, the average weekly cost is

$$ C(t) = \frac{480}{t} + \frac{10\,t}{2} $$

The minimum is at $t^* = \sqrt{2 \times 480 / 10} \approx 9.8$ weeks, with a cost of 98 thousand a week.

```svg alt="Two curves with the minimum at the ideal time. The straight-cost one is symmetrical; the accelerating one climbs much faster to the right" legenda="Around the best point, both are flat. Late, with the cost speeding up, the curve leaves the drawing."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Extra cost, early or late</text><path d="M40 206H390" stroke="#a9b7c6" stroke-width="1.5"/><path d="M210 60V206" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 5"/><polyline points="130.0,82.2 137.6,116.2 144.7,139.6 151.2,156.5 157.3,169.0 163.1,178.5 168.7,185.8 173.9,191.3 179.0,195.6 183.9,198.9 188.6,201.4 193.1,203.2 197.5,204.5 201.8,205.4 205.9,205.9 210.0,206.0 214.0,205.9 217.8,205.5 221.6,204.9 225.3,204.2 228.9,203.2 232.4,202.2 235.9,201.0 239.3,199.7 242.7,198.3 246.0,196.8 249.2,195.3 252.4,193.6 255.5,191.9 258.6,190.1 261.7,188.3 264.7,186.4 267.6,184.5 270.5,182.6 273.4,180.5 276.3,178.5 279.1,176.4 281.9,174.3 284.6,172.2 287.3,170.0 290.0,167.8 292.7,165.6 295.3,163.3 297.9,161.1 300.4,158.8 303.0,156.5 305.5,154.2 308.0,151.8 310.5,149.5 312.9,147.1 315.3,144.8 317.7,142.4 320.1,140.0 322.5,137.5 324.8,135.1 327.1,132.7 329.4,130.2 331.7,127.8 334.0,125.3 336.2,122.8 338.4,120.3 340.7,117.8 342.8,115.3 345.0,112.8 347.2,110.3 349.3,107.8 351.5,105.3 353.6,102.7 355.7,100.2 357.8,97.6 359.8,95.1 361.9,92.5 363.9,90.0 366.0,87.4 368.0,84.8 370.0,82.3" fill="none" stroke="#6aaeff" stroke-width="3.5"/><polyline points="144.7,102.0 151.2,126.8 157.3,145.6 163.1,160.2 168.7,171.6 173.9,180.6 179.0,187.7 183.9,193.3 188.6,197.6 193.1,200.9 197.5,203.2 201.8,204.8 205.9,205.7 210.0,206.0 214.0,205.7 217.8,205.0 221.6,203.7 225.3,202.1 228.9,200.0 232.4,197.6 235.9,194.9 239.3,191.8 242.7,188.3 246.0,184.6 249.2,180.6 252.4,176.3 255.5,171.7 258.6,166.9 261.7,161.8 264.7,156.5 267.6,150.9 270.5,145.0 273.4,139.0 276.3,132.7 279.1,126.1 281.9,119.4 284.6,112.4 287.3,105.2 290.0,97.8 292.7,90.1 295.3,82.3 297.9,74.2" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><text x="163.1" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">½×</text><text x="210.0" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">1×</text><text x="276.3" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">2×</text><text x="370.0" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">4×</text><text x="388" y="150" font-size="15" text-anchor="end" fill="#6aaeff">straight</text><text x="290" y="54" font-size="15" text-anchor="end" fill="#fb8b8b">speeding up</text><text x="200" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">time waited, against the best</text></svg>
```

Being wrong by a factor of two, in either direction, costs the same **25%** extra. That is a relief: there is no need to hit the exact week. Around the minimum the curve is flat, and arguing over nine or eleven weeks is wasting an afternoon.

But that symmetry depends on the cost growing in a straight line. If it speeds up, because each workaround demands another workaround, the curve bends. With a cost that grows with the square of time, reopening at half the ideal interval costs 42% more, and reopening at double costs 67%. At four times the interval, it costs **5.5 times** the ideal.

The rule that follows has two parts:

1. **If you do not know whether the cost speeds up, err on the early side.** Excess of zeal has a gentler price than delay.
2. **Find out whether it speeds up.** Note each month the hours spent on workarounds. Three months with the same increase make a straight line. Three months with a growing *increase* make a curve.

::: limite What this sum hides
The numbers are invented, and nobody repeats cycles at equal intervals. The model treats the cost of the cycle as fixed, but it too rises with waiting, because more things hang from the old design. That reinforces the conclusion. It also ignores that opening a cycle early may teach little: perhaps the assumption will hold again the following week.
:::

## A cycle in slices buys the right to stop
Once the cycle is open, there remains the choice between doing it whole and doing it in pieces. The sum below uses invented numbers.

The identity cycle costs 300 thousand. If the new way of checking works with customers, it avoids 600 thousand in losses. The team believes in that with a 60% chance.

- **Whole.** You always spend 300, and gain 600 in 60% of cases: $0.6 \times 600 - 300 = 60$ thousand.
- **In slices.** The first costs 80, goes to a small group and shows whether the idea works. The total rises to 320, because dividing has a cost. If it does not work, you stop there: $0.6 \times (600 - 320) - 0.4 \times 80 = 168 - 32 = 136$ thousand.

Slices cost more when all goes well and are worth more than double on average, because failure comes out at 80 instead of 300. The gain comes entirely from one decision: **stopping**. If the organisation never stops, the first slice is only the start of a dearer cycle. That is why the slice needs a criterion written beforehand, and [aula:gateonda] shows how to write it.

The choice of the first slice counts too. It should test the most doubtful assumption, and not the most comfortable part. At Alameda, the doubt is whether customers can take the photo of the document. Starting with the administration screen would be spending 80 thousand without learning anything.

## The limit has to ring before the point of no return
There is one last clock mistake. A limit may be right and ring late, because the reaction takes time.

If the rate worsens by 0.6 points a week, the promise breaks at 25% and replacing the supplier takes 12 weeks, an alarm at 25% rings when there are already 12 weeks of broken promise ahead. It should ring at $25 - 0.6 \times 12 = 17.8\%$. If it worsens by 0.9 a week, at 14.2%.

Write the two numbers apart: the **point of no return**, where the promise breaks, and the **starting point**, where there is still time. The distance between them is the speed of worsening times the reaction time. What sheets usually lack is the reaction time. Ask whoever will carry it out, and not whoever wrote the plan.

# linhas
## A well-written threshold has eight fields
The first line of Alameda's sheet said: "two weeks running above 15% open a review". It is a good sentence, and it still leaves several questions unanswered. Here is the complete version.

| Field | At Alameda | What happens if it is missing |
|---|---|---|
| Measure | Requests sent to manual review ÷ requests received in the week | Each dashboard divides by a different number |
| Group | App and partner, separately | The small channel vanishes in the average |
| Limit and window | App: 13% in one week. Partner: 20% in one, or 15% in two | The small one goes off for nothing |
| Assumption it watches | "The supplier sends the proof with every request" | The alarm rings and nobody knows where to look |
| First action | Follow ten requests from beginning to end, in two days | A meeting is arranged |
| Who opens it | Marta, without asking permission | People wait for somebody to come back |
| Point of no return | 25%: the one-day promise no longer fits | You find out it was too late |
| Validity of the limit itself | Review in June, or if volume doubles | The limit ages in silence |

The fourth field turns a number into an architecture tool. An operations dashboard watches **symptoms**. The architecture sheet watches **assumptions**. There is often a more direct way of looking at the assumption than waiting for the symptom. Counting how many requests arrived without the supplier's proof would have shown the problem in the first hour, and not in the fifth week.

## The sheet that São Paulo began to use after 2014
The clearest example of a threshold written beforehand that we found in Brazil is in a set of reservoirs. The Cantareira System supplies about half of the population of the São Paulo metropolitan region. After the crisis of 2014 and 2015, the water agencies published a joint rule: the volume stored defines the **tier**, and the tier defines how much the utility may withdraw the following month [@ana2025out].

What the notices and bulletins show:

| Date of measurement | Useful volume | Tier the following month | Authorised withdrawal |
|---|---|---|---|
| 30 September 2025 | 28.31% | 4, Restriction | up to 23 m³/s, instead of 27 |
| 31 December 2025 | 20.18% | 4, Restriction | up to 23 m³/s |
| 30 November 2026 | 60.78% | 1, Normal | up to 33 m³/s |

```svg alt="Line falling from 52.7% in May to 23.3% in October and 20.18% in December, above a dashed limit at 20%" legenda="Below 30% the system entered Restriction. In December it was 0.18 points short of the next tier, and the rule was applied as written."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Cantareira, 2025: volume at month end</text><path d="M40 148.0H392" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="44" y="142.0" font-size="15" text-anchor="start" fill="#facc15">30%</text><path d="M40 184.0H392" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="44" y="178.0" font-size="15" text-anchor="start" fill="#fb8b8b">20%</text><polyline points="56,66.3 102,85.6 148,107.6 194,131.5 240,154.1 286,172.0 332,180.4 378,183.4" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle cx="56" cy="66.3" r="5" fill="#6aaeff"/><text x="56" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">May</text><circle cx="102" cy="85.6" r="5" fill="#6aaeff"/><text x="102" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">Jun</text><circle cx="148" cy="107.6" r="5" fill="#6aaeff"/><text x="148" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">Jul</text><circle cx="194" cy="131.5" r="5" fill="#6aaeff"/><text x="194" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">Aug</text><circle cx="240" cy="154.1" r="5" fill="#6aaeff"/><text x="240" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">Sep</text><circle cx="286" cy="172.0" r="5" fill="#6aaeff"/><text x="286" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">Oct</text><circle cx="332" cy="180.4" r="5" fill="#6aaeff"/><text x="332" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">Nov</text><circle cx="378" cy="183.4" r="5" fill="#6aaeff"/><text x="378" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">Dec</text><text x="66" y="62" font-size="15" text-anchor="start" fill="#e6edf3">52.7%</text><text x="388" y="166" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">20.18%</text><text x="388" y="206" font-size="15" text-anchor="end" fill="#fb8b8b">one tier down</text></svg>
```

The sources are the agency's documents [@ana2025out; @ana2025mensal; @ana2026jan; @ana2026dez]. Four qualities of this sheet serve any system.

**It has a date for looking.** What counts is the volume on the last day of the month. Nobody argues over whether today counts.

**The number brings the action with it.** Tier 4 means 23. It does not mean "monitor closely".

**It withstands the borderline case.** In December 2025, 0.18 points separated Restriction from the next, harsher tier. The notice wrote the number and applied the rule. That is the moment when an organisation finds out whether it has a rule or a suggestion.

**It shows the speed.** From May to October 2025 the useful volume fell from 52.70% to 23.33%, almost 6 points a month [@ana2025mensal]. Whoever reads that knows how many months are left, and not only where things stand.

We do not judge whether the values of the tiers are the best. The agencies themselves say they are adequate. What can be learned here is the form.

In Ceará, Luiz Martins de Araújo Júnior proposed in his thesis a similar design for urban droughts, with states running from normal to emergency. He calls **trigger** the threshold that sets off the action, and ties each state to a type of measure and a level of planning [@araujo2018, p. 88]. The difference that matters: he joins measurement and **forecast**. Tomorrow's state, and not only today's, can set off the preparation.

## Five changes, one table
The table below takes the decision of the first pass to less tidy cases. The cases are invented.

| Change | Did any assumption fall? | Does any promise change? | Distance from the approved | Path |
|---|---|---|---|---|
| Replacing the library that draws the screen | No | No | None | Adjustment |
| The supplier now answers in 2 minutes, and not in 2 seconds | Yes: "the proof arrives before the end" | Perhaps | The order of the steps changed | Investigate for two days; probably a small cycle |
| Eighth adjustment to the decision engine in a year | None on its own | No | 27% slower than approved | Stop and compare with what was approved |
| A new law requires every refusal to be explained | Yes: "the rule need not be kept" | Yes, there is a new one | A piece of data that did not exist | Cycle, the size of the credit decision |
| The number of requests doubled | It depends: was the capacity written down? | No | None in the design | Adjustment, if there was written slack |

The last row teaches something about the previous phase. If the design said "up to 800 requests a day", the answer would come without a meeting. **A good part of the difficulty of deciding later comes from what was not written before.**

The second row shows the zone of doubt. The American medical device agency's guidance on software changes gives a criterion that can be borrowed. You begin by assessing whether the change *could* significantly affect safety or effectiveness. If the initial answer is no, routine tests confirm it. And **if the tests bring something unexpected, the decision goes back to the table** [@fda2017b, p. 6-7]. The surprise is the signal.

The same guide reminds us that improving counts too. A change made in order to raise safety a great deal takes the long path, because the significant effect may be positive or negative [@fda2017b, p. 5-6]. Teams usually skip the review precisely in the changes that "only improve things". Both guides predate that agency's new quality rule, in force since February 2026, and deal with medical devices. We use the form of the reasoning.

## The size of the cycle comes from what depended on the assumption
Once it is decided that it is a cycle, how big should it be? The answer is not "the size of the fright". It is to follow the assumption.

1. **Write the assumption that fell.** "Every request arrives with the supplier's proof of identity."
2. **List who was leaning on it.** The automatic approval rule; the one-day deadline; the text the customer reads; the calculation of how many people Davi needs.
3. **For each item, ask whether it has another support.** The screen text does not depend on the proof: it stays out. The deadline does: it goes in.
4. **Write what may not be changed.** The screen, the customer record, the account in the core system. This list protects the cycle from turning into a refurbishment.
5. **Write when it ends.** "When 95% of requests have a proof accepted without manual review, or in six weeks, with a decision on whether to continue."

The fourth step is the most forgotten. An open cycle attracts old wishes, and each arrives with a good reason. Without the list, in three weeks the identity cycle will be redesigning the customer record.

## The charter of the identity cycle, filled in
With the five steps answered, the charter fits in half a page. The data is invented.

- **Assumption that fell.** Every request arrives with the supplier's proof of identity. Since week 2, some arrive without it.
- **Promise kept.** An account in one working day.
- **What goes in.** Automatic approval rule; contract with the supplier; text of the photo screen; calculation of the review team.
- **What stays out.** Customer record, account in the core system, the partner's app, design of the screens.
- **First slice.** Two hundred requests with a second form of proof, in ten working days. It continues if at least 80% are accepted without manual review.
- **Defence meanwhile.** Three extra people in the review, until 6 February.
- **End.** 95% of requests with a proof accepted without manual review, or six weeks, with a decision on whether to continue.
- **Who switches off the old path.** Nádia, on the day the end criterion is met.
- **What would close it earlier.** The supplier sending the proof again, by contract and in writing.
- **Who talks to the customers already waiting.** Rosa, by the end of the week.

The two lines people usually skip are "what stays out" and "who switches off". The first keeps the cycle at the size that was approved. The second avoids having two paths for ever.

## The supplier's e-mail should have had an address
The strongest signal in the case was not on the dashboard. It was in an inbox. The supplier said it was going to stop sending the proof, and the notice found nobody. It is worth asking what was missing, because it is missing in many places.

**A destination was missing.** The contract asked for written notice and did not say to whom. One line solves it: an address that more than one person reads, with an acknowledgement within two days.

**The link was missing.** Whoever opened the e-mail saw "change in the validation service" and had no way of knowing that a public promise depended on it. The list of assumptions, with the supplier's name beside it, makes the search possible.

**The time was missing.** Replacing a supplier takes 12 weeks in the sum of the previous part, "Watch it unfold". A contract that allows 30 days' notice guarantees eight weeks of broken promise. The reaction time should have entered the negotiation. [aula:clausulas] deals with how to ask for it.

A dashboard never replaces the news that arrives in writing, and the reverse holds too. The difference is that almost every organisation has somebody who looks after the dashboard, and almost none has somebody who looks after the news.

## The rule that teaches people not to call it a cycle
The table of four reactions, in the "Idea" part, has a defect that shows only when real people use it. Read the middle column again. The one who **corrects** is the team. The one who **reassesses** is somebody else. For the team, saying "the assumption has fallen" is the same as saying "take this out of my hands".

Look at Nádia's record, at Banco Alameda, a year after the supplier case. The assumption is a different one now: one person analyses twenty cases a day.

| Month | Average per person | What Nádia wrote |
|---|---|---|
| March | 17 | Correction: screen rearranged |
| May | 15 | Correction: new filter |
| July | 14 | Correction: training |
| September | 13 | Correction: keyboard shortcuts |

Four corrections in seven months, and the average only went down. Iara, the architect, asks why nobody opened a cycle. Nádia answers without raising her voice: "Because the last time I said an assumption had fallen, you set up a charter, a committee and a first slice. I heard about the meetings from other people's calendars. My team found the problem and became a visitor."

### A real bank had seen this already
Gerry McNamara, Henry Moon and Philip Bromiley examined commercial lending decisions. The bank had a defence against people who persist with a bad loan: more monitoring, and a change of the person responsible. The defence worked, and persistence fell. It also produced something nobody wanted. Some people **resisted downgrading the risk** of a borrower, because the downgrade was what brought the intervention, and stayed committed to that borrower [@mcnamara2002]. We read the abstract, and the step from credit to architecture is the lesson's.

Notice how alike the two cases are. The rule is sensible. The signal depends on someone who loses something by switching it on. So the signal is late, and the dashboard shows "being corrected".

### What is right in each chair
Nádia knows the system better than any committee, and four honest adjustments are not bad faith. Davi, who covers the queue with overtime, wants somebody to decide something this month. Iara created the division of owners to protect the customer: a team shouldn't review alone the promise it broke itself. Marta follows the number, and the number has been asking for a two-day investigation since May.

Iara had two ways out to hand. She could take the power to classify away from Nádia, with an automatic rule: three corrections in a row on the same assumption open a cycle. She could leave everything with the team, and accept that it judges its own design. The first catches the case and confirms the fear. The second ends the fear and the protection with it.

She used the first and changed what comes after. Three corrections in a row open an **investigation**, with no blame and no permission needed. And the cycle's charter gained a line: *whoever raised it chooses the place they take.* Nádia may lead the first slice, take part or step out. The decision about the promise stays with whoever answers for it.

**The price.** Nádia chose to lead, and now somebody attached to the old design is at the centre of the review. So Marta took over writing the stopping criteria, which Nádia found uncomfortable. The rule of three will also go off for small things, and each time costs somebody two days.

::: exercicio Who loses by switching on the light
Think of a warning that arrives late in your organisation. Write who gives it, what that person loses on the day they give it, and a change in the rule that reduces the loss without letting them judge alone.
:::
::: solucao
An example: project leads are slow to declare "red". They lose their autonomy the same day, because red brings a weekly meeting with three directors. The change: the first week of red brings help chosen by whoever raised it, and the meeting starts only in the second, with that person chairing. Another department judges whether the project is back to green.

**Marking, from 0 to 5.** Names a concrete loss, with a date (1). Explains the delay by that loss, without talking of cowardice or carelessness (1). The change reduces the loss of whoever warns (1). Keeps the final judgement with somebody else (1). Says how the new rule could be abused (1).
:::

**One step up.** A principal tests every alarm rule with one question: what happens, on the same day, to the person who sounds it? A director needs to hear what he himself celebrates. Alameda's opened the year praising "the departments that sort things out without noise" and, in the supplier's cycle, thanked the committee and forgot the team that had followed the ten requests. He taught both halves of the lesson. To undo it, he can begin at the next open meeting, with the name of whoever warned first.

## The quarterly review fits in half an hour and on one page
Thresholds look after what somebody imagined. A scheduled review looks after the rest. The model below is the lesson's own, filled in with invented data.

**Banco Alameda, account opening. March review.** Present: Iara, Marta, Davi, Rosa (customer service), Nádia.

| Assumption of the design | How we know | Does it hold? | How long since we looked |
|---|---|---|---|
| The supplier sends the proof with every request | 2 requests without proof in 1,900 | Yes | 1 month |
| One person analyses 20 cases a day | Average of 17, with a queue on Mondays | In doubt | 6 months |
| The customer opens the account alone | Rosa: "half of them ring to ask about the photo" | **No** | We had never looked |
| The partner uses the same rule as we do | Nobody could answer | Not known | Never |

- **Distance from the approved:** four adjustments since October; total time 9% longer.
- **Open exceptions:** two, none expired.
- **Decisions:** correct the photo text (adjustment, Nádia, 15 April). Follow five of the partner's requests (investigation, Marta, two days). The rest stays as it is.
- **What we did not look at today:** cost per account opened.
- **Next:** June, or earlier if a threshold rings.

The most important row came from Rosa, who answers the phone. No dashboard had the information. The last assumption shows the value of writing "nobody could answer" instead of skipping the row.

How many assumptions to list? Those which, if they fell, would change a promise. In a system like Alameda's there are usually five to ten. The complete list would have hundreds, and nobody would read it.

## Closing with the right to reopen
Law has faced this lesson's question for centuries. A court decision has to be final, or nobody can rest. And there are situations that continue over time, such as maintenance payments, in which the facts change afterwards. Brazil's Code of Civil Procedure forbids deciding the same question again and opens an exception: in a relation that continues over time, if there has been a change in the state **of fact or of law**, the party may ask for a review [@cpc2015, art. 505, I].

The door has two keys and one bolt. The keys are "the fact changed" and "the rule changed". The bolt is that "I did not like the decision" and "I am in charge now" do not open it. An architecture gains from the same sentence at the end of every large decision: *this decision reopens only if one of these facts changes*. [aula:adrvivo] tells the legal history of the idea and teaches you to write the sentence.

## The limit expires too
The last field of the form asks for an expiry date for the limit itself. That is not excess of zeal.

Cantareira already had written limits before the crisis. Risk-aversion curves said how much could be withdrawn according to the volume, built with a historical drought as reference. At the end of 2013, read by one criterion, they still allowed up to 36 m³/s to be withdrawn. With the following summer's rain far below anything known, the rule stopped being of use, and on 5 March 2014 the managing bodies began to set withdrawals case by case [@ana2015, p. 46].

The limit was not badly calculated for the world in which it was born. The world left the range in which it held. So, beside the limit, write **what range of situations it came from**: "calibrated with weeks of 100 to 600 requests". If the week brings 1,500, the limit is no longer talking to you.

# quebre
## A reset that cost three billion and needed another
The radio network that police, fire and ambulance services use in Great Britain is called Airwave. In 2015 the government contracted a new network, ESN, to replace it, with mobile data and a lower cost. The National Audit Office published successive reports, and they let us see almost all of this lesson's errors in sequence.

**The signal arrived and did not open the question.** In 2016 the auditors warned that the risks were being underrated [@nao2019, p. 6]. In 2017 the ministry realised that the plan could not be achieved. An independent review found five causes, and two of them are about design: the suppliers were using different versions of the technical standard, and there was no agreement on who answered for integration [@nao2019, p. 7].

**The new cycle was opened with two options.** In September 2018 came the "reset": delivery in stages, renegotiated contracts, a new date. The ministry considered resetting or cancelling, and **did not evaluate other alternatives**, because they would have required extending the old network even further [@nao2019, p. 8].

**Delay had a price per day.** The ministry itself estimated that the old network cost 1.7 million pounds a day, and that the new one, once complete, would cost 0.7 [@nao2019, p. 8]. The difference is 1 million a day, or 365 million per year of delay. The forecast cost rose by 3.1 billion, or 49%.

```svg alt="Three bars: 1.4 billion for keeping the old network, 1.2 for the rest of the programme and 0.5 for more contingency" legenda="Almost half of the increase paid for waiting, and not for building. Forecast of 2019, from the National Audit Office report."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Where the extra 3.1 billion went</text><text x="24" y="62" font-size="15" text-anchor="start" fill="#e6edf3">keeping the old network</text><rect x="24" y="70" width="294" height="22" rx="5" fill="#fb8b8b"/><text x="328" y="87" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">1.4</text><text x="24" y="114" font-size="15" text-anchor="start" fill="#e6edf3">the rest of the programme</text><rect x="24" y="122" width="252" height="22" rx="5" fill="#6aaeff"/><text x="286" y="139" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">1.2</text><text x="24" y="166" font-size="15" text-anchor="start" fill="#e6edf3">more contingency</text><rect x="24" y="174" width="105" height="22" rx="5" fill="#c084fc"/><text x="139" y="191" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">0.5</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">billions of pounds, 2015 to 2037</text></svg>
```

**The reset did not reach the cause.** In 2023 the auditors wrote that the 2018 reset, made to address technology and commercial problems, did not work. The government had already spent about 2 billion on the new network [@nao2023, p. 10]. The central supplier left, and the ministry will not use the software it had delivered [@nao2023, p. 6]. Since 2016 the auditors had pointed to a risk in that supplier: it had bought the old network [@nao2023, p. 5], and could gain from the new one being late [@nao2019, p. 12].

**The original promise weakened meanwhile.** Many of those who would use the network had already bought mobile data elsewhere. The auditors recommended completing the review of objectives and assumptions, and asking whether the network was still the right thing to do [@nao2023, p. 10-11].

In March 2026 the ministry reported that there have been new contracts since late 2024, that the old network was extended until December 2029 and that full voice service will be ready by March 2028. The latest external review gave an amber rating [@esmcp2026]. That is the word of those who run the programme.

Three lessons, in this lesson's reading. The 2018 cycle changed the **pace** of delivery and left almost intact the **assumptions** about who integrates and who gains from what. Starting again with two options is choosing the one that was left. And a long cycle has to recheck the promise, because the world solves part of the problem on its own. The story of the dependence between the pieces of this network is in [aula:portfolio].

## The red dashboard that moved nobody
In January 2023 a failure in an old system stopped the airspace of the United States. The aviation agency then did what is recommended: it assessed its 138 air traffic control systems. The result was harsh. **51 were unsustainable**, 37% of the total, and another 54 potentially unsustainable [@gao2024, highlights].

The assessment was meant to guide the investments. The watchdog of Congress went to check. Among the systems that were most critical and in the worst state, 17 were of most concern. None had a modernisation due in less than six years, some would take 10 to 13, and four had no investment at all [@gao2024, highlights].

And the new cycle was slow to begin even once opened. The investments examined took on average **4 years and 7 months** to set their baseline, that is, to say how much they would cost, when they would end and what they would deliver [@gao2024, highlights].

It was the opposite of Cantareira. There was a measure, a grade from A to E, colours and a report. The second half of the threshold was missing: **grade A means what, by when, done by whom?** A dashboard with no action tied to it produces a dangerous feeling, that the problem is being looked after because it is being measured.

The transport department agreed with six of the seven recommendations and, in part, with the other. This report is from September 2024, and we did not check what changed afterwards.

## Cantareira, before: the deficit that looked temporary
The previous part showed today's rule. It is worth seeing what came before it, because it is the cleanest case of **reacting too little**.

Three researchers from the universities Unesp and USP analysed the daily data. Rainfall had been below average since mid-2013. The 30-day moving average shows more water going out than coming in, without interruption, from May 2013 to February 2015, including the months in which the system had always filled. In January 2014, 15.7 m³/s came in and 34.3 went out. The reduction in withdrawals began in March, at a pace that was not enough [@coutinho2015, p. 15].

Their model brings the most uncomfortable part. With the reservoir low, the soil around it dries and absorbs a larger share of the rain. The system can get stuck at the low level, and **coming back demands much more than would have been needed to avoid falling** [@coutinho2015, p. 4, 13]. The way back is not the way there.

It is a preprint, with a model kept simple on purpose, and the authors themselves say that the capacity of signs of this kind to *predict* the turn has yet to be established [@coutinho2015, p. 14]. The lesson for systems is by analogy, made here. A team that loses two people to overload works harder, and loses the third. The workaround that breeds a workaround, the queue that breeds complaints that breed a queue: when the effect feeds the cause, the time to act is before it seems necessary.

## Opening the cycle and stopping half-way
Antonio Martini, Jan Bosch and Michel Chaudron studied seven sites of five large software companies, to understand how architectural debt builds up. People described an almost cyclical pattern. Debt grows with little watching until the day when adding anything becomes so slow that the only way out is a large refactoring, or rebuilding the platform. They call that day the **crisis point** [@martini2015, p. 246].

One case followed closely tells the rest. A central component, with three years of use, concentrated the defects. It was decided to redo it, in about six months, in a parallel copy. Along the way new requests arrived. Some of the programs moved to the new copy; the others stayed with the old one, because the move lost priority every time. In the end the company was maintaining **both** [@martini2015, p. 247-248].

The half-finished cycle created a debt that had not existed. That is what the people interviewed said in general: an incomplete refactoring does not halve the debt, it adds another [@martini2015, p. 245].

The study's recommendation is **partial and frequent** refactoring: removing everything is impossible, because part of the debt keeps coming in, and removing nothing brings the crisis forward [@martini2015, p. 247]. The article's graphs are qualitative, drawn with the people interviewed, with no exact measurement. It matches this lesson's sum: the curve is flat near the best point, and treacherous far from it.

For Alameda there is a short rule: **do not open a cycle without writing who switches off the old path, and when.**

## The review that ended in "carry on"
The Thames estuary has a plan against floods that runs to the end of the century and is reviewed every five years. [aula:adrvivo] tells how it was made. In August 2026 the fifteen-year review came out, and it shows a result that almost never becomes news [@te2100rev].

Sea level in the estuary had been rising by 3.65 mm a year, over the period from 1990 to 2018, below what the plan assumed. In the new measurement, from 1993 to 2024, it is **4.10 mm a year**, and that now matches the projection used. Fixed defences in the required condition fell from 97.5% to 96.4%. The conclusion was to keep the planned interventions, with more frequent checks at some points.

A hurried reader would say that nothing happened. Three things did. An assumption was checked and **confirmed**, which is worth as much as bringing it down. A secondary sign gained prominence: tide forecasts are out by 30 to 40 centimetres, and the target for 2030 is 20; without that, the deadlines for upgrading the defences do not stand. And the review said what it did **not** look at: it concentrated on the most critical indicators and left the others for the next full review.

A review that ends in "carry on" has to leave the same trace as one that ends in "change". Otherwise, at the next fright, nobody will know that it has already been looked at.

## Changing hurts too, and the clock starts again
If erring on the early side is better, why not start again all the time? Because each restart has a cost that does not go into the spreadsheet.

Terry Amburgey, Dawn Kelly and William Barnett followed 1,011 Finnish newspapers over 193 years. An organisational change at once raised the risk of the organisation closing, and that effect declined with time. It also raised the chance of **another change of the same type**, soon afterwards [@amburgey1993]. Newspapers are not banks, and closing is not the only possible harm. The finding explains a familiar feeling: whoever has recently reorganised is more fragile, and keener to reorganise again.

Hence a caution from this lesson. After a cycle, agree on a period in which only what passes the point of no return goes off. And distrust the second cycle opened straight afterwards for the same reason. It usually says that the first did not reach the cause.

## The signs the design gives before the dashboard
The operations number is the last to move. Before it there are signs that can be read.

**The reviewers' conversation.** Ruiyin Li, Peng Liang and Paris Avgeriou read code review comments in four open projects. Of 21,583 comments with the words searched for, 606 spoke of a violation of the architecture. The most common expressions were "inconsistent" and "violate", and in 90% of cases the response was to refactor or remove the code [@li2023, p. 1]. When the word appears often about the **same rule**, the message may be about the rule.

**Files that always change together.** A 2024 thesis from the Federal University of Ceará, by Armando Sousa, combines the history of changes with other measures to find architectural debt and pick out the files that generate repeated, growing effort [@sousa2024, abstract].

**Exceptions that keep being renewed.** The previous lesson showed the sum. Five identical requests point to an assumption that has fallen.

**The parallel spreadsheet.** When a department creates its own, the design has stopped answering some question. Go and read its columns before you ban it.

## Who loses when the decision is bad
**Whoever waits.** On both sides of the error, the bill reaches first those who are outside the room: the customer without an account, the firefighter with the old radio, the family that depends on the tap.

**Whoever holds it up.** Davi absorbed five weeks. The commonest adjustment of all is the invisible one, made with overtime, and it hides the signal. Always ask how many extra hours the number cost.

**Whoever warned.** The supplier sent the e-mail. Perhaps somebody at the bank read it and did not know whom to take it to. A threshold with no path for informal news hears only what was foreseen.

**Whoever comes later.** A cycle opened out of vanity, to leave a mark, uses up the money of the person who will have a real reason the following year.

## When not to call this a phase at all
Do not open an architecture review for what can be undone the same day, for maintenance that already has a process or for what is purely operational, such as an on-call rota. Do not create a threshold for an assumption on which nobody depends. And do not write a limit without an action merely to fill in the sheet. Three thresholds that somebody obeys are better than thirty that decorate.

# agora
## For Monday: three assumptions and one phone call
1. **Choose a system of yours that is live.** One.
2. **Write three assumptions which, if they fell, would break the promise.** Begin the sentences with "This only works while...".
3. **Beside each, write how you would come to know of the fall.** If the answer is "from the complaint", you have found the first threshold to create.
4. **For the most fragile, fill in the eight fields of the form.** Spend most of the time on the first action and on who opens it.
5. **Separate the point of no return from the starting point.** Ask whoever would carry it out how long it takes.
6. **Ring whoever answers the phone.** One question: "what do people ask for that the system does not do?". Write the answer without correcting it.

Leave the sheet where the team can see it and set the date of the first review. It takes less than an hour.

## The conversation in which the size is decided
The dialogue is fictional and takes place in the fifth week.

- **Caio:** Almost twenty per cent. Let us redo the whole account opening. It is old anyway.
- **Iara:** Which assumption fell?
- **Caio:** All of them. Look at the number.
- **Nádia:** I followed ten requests. In all ten, the supplier's proof is missing. The rest moved along.
- **Iara:** Then one fell. Who was leaning on it?
- **Nádia:** The automatic approval and the deadline. The screen, no. The customer record, no.
- **Caio:** But since we are going to touch it...
- **Iara:** Write your list. It is a good one, and it does not belong to this cycle.
- **Davi:** And my team, until then?
- **Iara:** Extra hands for six weeks. That is defence, and not repair. In the sixth week, solution or no solution, we sit down.
- **Marta:** Who switches off the old path?
- **Nádia:** I do. On the day 95% go through the new one.

"Since we are going to touch it" is the most expensive phrase in engineering. Iara did not fight it. She gave Caio's idea a place, and it was not that one.

## Exercises
::: exercicio 1. Adjustment, investigation or cycle
Classify and justify in one sentence. (a) The site's security certificate expires and is renewed. (b) The partner bank says it will send the files at midnight, and not at 18:00; the day's closing runs at 20:00. (c) The review team asks for a new column on its screen.
:::

::: solucao
(a) Adjustment, and a routine one: no assumption or promise changes. (b) A small cycle, or a one-day investigation to confirm: the assumption "the file arrives before the closing" has fallen. The order changed, and the pieces are the same. (c) It depends on the question the column answers. If it is for comfort, an adjustment. If the team needs the column because the automatic rule has stopped getting it right, the column is a symptom. Ask "what do you do today without it?".
:::

::: exercicio 2. Three alarm rules
A service passes the limit in 10% of good weeks and in 80% of bad ones. (a) Work out the average time between false alarms and the delay for the rules of one, two and three weeks. (b) Each false alarm costs 20 thousand, and each week of delay, 50 thousand. A real defect appears, on average, once every 100 weeks. Which rule costs least per period of 100 weeks?
:::

::: solucao
(a) False: $1/0.1 = 10$; $1.1/0.01 = 110$; $1.11/0.001 = 1{,}110$ weeks. Delay: $1/0.8 = 1.25$; $1.8/0.64 \approx 2.81$; $2.44/0.512 \approx 4.77$ weeks.

(b) In 100 weeks, counting false alarms in all of them, as an approximation:

- One week: $10 \times 20 + 1.25 \times 50 = 200 + 62.5 = 262.5$ thousand.
- Two: $0.91 \times 20 + 2.81 \times 50 \approx 18.2 + 140.6 = 158.8$ thousand.
- Three: $0.09 \times 20 + 4.77 \times 50 \approx 1.8 + 238.3 = 240.1$ thousand.

Two weeks win. If each week of delay cost 200 thousand, the one-week rule would win: $200 + 250 = 450$ against $18 + 563 = 581$. The good rule changes with the price of waiting.
:::

::: exercicio 3. The accumulated change
A screen approved at 2 seconds went through changes of +4%, +2%, −3%, +5%, +4% and +3%. (a) What is the time now? (b) The agreed limit is 15% above the approved value. Has it been passed? (c) Somebody proposes treating the current value as the new "approved" one. On what condition do you accept?
:::

::: solucao
(a) $1.04 \times 1.02 \times 0.97 \times 1.05 \times 1.04 \times 1.03 \approx 1.157$, or 2.31 seconds. (b) Yes, by a little: 15.7%. (c) If whoever approved the first value approves the new one, knowing that it is 15.7%, with the promise to the customer rechecked and the reason written down. Changing the reference is legitimate. Changing it in silence erases the only column that showed the drift.
:::

::: exercicio 4. Where the curve bends
The cost of living with a design grows as $b\,t^2$ per week, and a cycle costs $K$. (a) Show that the average weekly cost is $C(t) = K/t + b\,t^2/3$. (b) Find the best point. (c) Show that reopening at $m$ times the best point multiplies the cost by $\frac{2}{3m} + \frac{m^2}{3}$, and work it out for $m = 1/2$ and $m = 2$.
:::

::: solucao
(a) In a cycle of length $t$, the spending is $K$ plus $\int_0^t b\,u^2\,du = b\,t^3/3$. Dividing by $t$ gives the formula.

(b) $C'(t) = -K/t^2 + 2bt/3 = 0$ gives $t^{*3} = 3K/(2b)$. As $C'' > 0$ for $t > 0$, it is a minimum.

(c) At the best point, $K = 2b\,t^{*3}/3$. So $C(t^*) = \frac{2b t^{*2}}{3} + \frac{b t^{*2}}{3} = b\,t^{*2}$. At $m\,t^*$: $C = \frac{2b t^{*2}}{3m} + \frac{b m^2 t^{*2}}{3}$. The ratio is $\frac{2}{3m} + \frac{m^2}{3}$. For $m = 1/2$: $1.333 + 0.083 \approx 1.42$. For $m = 2$: $0.333 + 1.333 \approx 1.67$. The error on the late side costs more, and the difference grows with $m$, because the second term is quadratic.
:::

::: exercicio 5. The dashboard with three colours
Your organisation has 30 indicators in green, amber and red. Write the procedure, in up to six lines, for finding out in one week which of them are real thresholds.
:::

::: solucao
For each indicator, three questions to whoever maintains it. (1) When was the last time it turned red? (2) What was done, by whom, in how many days? (3) Which assumption does it watch? Those that answer all three are thresholds. Those that have never turned red have a slack limit or measure what does not fail. Those that turned red with nothing done are the air traffic control case: tie an action to them, or delete them. Count how many are left. A number between three and eight should not alarm anybody.
:::

## A qualifying question: the cycle nobody asked for
::: exercicio 6. The Serra Alta Cooperative
The credit cooperative Serra Alta, fictional, has 60 thousand members. Two years ago it approved a design for loans: an answer in four hours, a decision by automatic rule and human review of up to 15% of cases. You receive five facts.

1. Human review was at 14%, 15%, 14%, 16%, 15% and 16% in the last six weeks.
2. The agreed threshold is "three weeks running above 17%". It was changed eight months ago; before that it was 15%. The recorded reason is "operational adjustment".
3. The average response time is 3 hours and 10 minutes. For rural members, 12% of the total, it is 9 hours.
4. Nine adjustments to the rule since approval. Nobody has compared the whole with the original design.
5. The director wants to open a full cycle, with a new system she saw at an event. The money exists this year only.

What do you recommend, at what size, and what do you say to the director? There is more than one defensible answer.
:::

::: solucao
**One defensible answer.** No alarm rang, and there is reason to act. The threshold was loosened with no recorded cause: by the old one there would be isolated crossings at 16%, pressed against the limit. The average of 3 hours hides a group at 9, which is a broken promise for about 7 thousand people. Nine adjustments with no comparison are possible drift.

I recommend a two-week investigation with three tasks: follow ten rural requests from beginning to end; compare the current rule with the approved one; ask whoever changed the threshold what was going on. Meanwhile, defence: a separate queue for rural requests, with a dedicated person.

What is likely is a small cycle, in the part of the decision that assumed something rural areas do not have, such as digital proof of income. To the director: "This year's money buys the investigation and the rural cycle, and there is some left. The new system may be the answer. Today nobody can say which question it would answer. In two weeks I will bring you the question."

**Another defensible answer** opens the rural cycle at once, without investigating, because 9 hours against 4 is evidence enough and each week costs those who wait. It becomes strong if it says which assumption it believes has fallen and how it will find out, within a few days, whether it was wrong.

**Marking criteria.** High weight: seeing the group hidden in the average; noticing the threshold changed without cause; not confusing "no alarm" with "nothing to do"; sizing by the assumption. Medium weight: proposing immediate defence; treating money with a date as pressure, and not as an argument; giving the director a path instead of a "no". Marks are lost by whoever recommends the new system because of the money, whoever recommends waiting for the alarm and whoever treats the rural members as a footnote.
:::

## A research project that fits in one term
**Question.** Do teams with thresholds written beforehand react earlier, without reacting more often for nothing?

**Design.** A simulation exercise with 20 teams of three people. All receive 30 weeks of numbers from a fictional service, one at a time, and decide whether to open a review. Half write the eight-field form beforehand; the other half receive the same information without the form. In half of the series there is a defect in a week drawn by lot; in the other half, none.

**Measure.** Weeks between the defect and the review; reviews opened with no defect; and how many teams with the form changed it along the way.

**Threats to validity.** Nobody suffers from the error in a simulation: pay for getting it right, or use cases with people described in them. Whoever writes the form thinks longer about the problem: give the other group a task of the same length. Students are not teams with a history: repeat it with five real teams and report them separately.

**What would already be a contribution.** Showing the size of the two errors in the same measure. Almost every case report counts only the delay.

# lembrar
## What is firm, what was measured and what is a choice
**It is arithmetic.** The quiet and the delay of each alarm rule; the growth of small changes in sequence; the curve that is flat around the best point and steep far from it, when the cost speeds up. The numbers that go in may be wrong; the shapes are not.

**It was measured, with limits.** In the laboratory, people react too much to a noisy signal in a stable environment and too little to a clear signal in an unstable one, and practice corrects little. In seven sites of five companies, architectural refactoring came after the crisis. In almost two centuries of Finnish newspapers, changing raised the risk of closing for a while.

**It is documented by auditors.** A reset that did not reach the cause, in Great Britain. An assessment with no action tied to it, in the United States. A rule of tiers applied at the borderline, in São Paulo.

**It is this lesson's judgement.** Using the assumption as the ruler between adjustment and cycle, the eight fields of the form and the five steps of sizing.

## React to the signal or mark it in the calendar?
There are good arguments on both sides.

**The signal** spends effort only when something changes. It is the position of the first pass: review when the threshold rings. The defect is known. A threshold sees only what somebody imagined. The assumption that the customer opens the account alone had no threshold at all.

**The calendar** looks even without a reason, and so finds what nobody imagined. Brown and Eisenhardt saw successful firms change at a set pace, and not only in reaction [@brown1997]. The defect is known too: the review with nothing on its agenda becomes a habit.

The Thames plan uses both. It has indicators and it has a date. The lesson's suggestion is the same, with different weights: thresholds for the few assumptions that break promises, and half an hour a quarter for what was left out of them. If in four quarters the half-hour finds nothing, space it out.

## Should architecture do without cycles?
A strong current in software engineering answers yes: with small deliveries and continuous checking, architecture evolves without episodes. In a good part of cases it is right, and the sum of the flat curve favours it, because many small corrections keep the system near the best point.

The limit lies in the assumptions that cross borders. A contract, a law, a supplier, a public promise: none of them changes bit by bit at the team's decision. There the episode goes on existing, whether we like it or not. What can be chosen is its size.

## Open questions, and how to attack each
**How long do organisations take between the signal and the reaction?** Method: in public audit reports, date the first written warning and the first decision. Data: plentiful and free, in several countries. Threat: only what went wrong becomes a report, and the typical interval will be shorter than the one found.

**Does the cost of putting off really speed up?** Studies of debt describe the acceleration on the basis of interviews. Method: hours of workaround per month in ten or so systems, for two years. Threat: whoever records workaround hours is already paying attention, and that changes the result.

**Does forecasting improve the threshold, or decorate it?** In the case of urban droughts, the proposal joins measurement and forecast [@araujo2018]. In systems, we did not find a published comparison between thresholds on today's value and on the forecast value. Method: apply both to old series with known defects. Threat: choosing the series after seeing the result.

## What would make this lesson change its advice
If an experiment showed that teams without a written threshold react as early as the others, the form would be one more piece of paper. If the data showed that the cost of putting off grows in a straight line in most systems, the recommendation to err on the early side would lose its base. And if well-documented cases showed full restarts frequently beating small cycles, the rule of minimum size would have to be revised.

## To take away
- An adjustment keeps the assumptions standing. A new cycle revises one that fell, with the size of what depended on it.
- Compare with what was approved, and not with yesterday.
- A threshold with no action, owner and date is a coloured ornament.
- The limit is a price. Ask what it costs to look for nothing and what it costs to wait.
- Separate the point of no return from the starting point; the distance is the reaction time.
- Extra hands are defence. Give them an end date.
- Before opening the new, write who switches off the old.
