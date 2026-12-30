# ideia
## A gap is a comparison with three parts, and the third tends to vanish
"Missing" is an incomplete word. Missing compared with what, and according to whom? A gap needs three things: a picture of today, a picture of the target and a rule saying which differences matter. The first two appear in the drawings. The third is almost never written down, and that is where the decision lives.

In enterprise architecture research, the usual definition stops at the first two. Philipp Diefenthaler and Bernhard Bauer describe gap analysis, also called delta analysis, as the comparison between two states of the architecture to make clear how they differ. The states need not be today and the final target: you can compare today with a planned state, or two planned states with each other [@diefenthaler2013, p. 212].

NIST, the standards institute of the United States, goes a step further when it deals with cyber security. Its guide asks for a **current profile**, assessed, and a **target profile**, desired. The differences become candidate improvements, and the action plan decides by considering mission, benefits, risks and resources [@nist2024, p. 2, 7]. Notice the word candidate. Between the difference and the building work there is a judgement, and the guide gives it a separate step.

::: definicao Gap, in this lesson
A difference between the current state and the target state which, by a written criterion, harms someone or breaks an obligation. A difference that fails the criterion is still a difference. It is not a gap until the criterion, the target or the evidence changes.
:::

The definition is this lesson's own. It changes the question in the meeting. Instead of "how many gaps do we have?", it becomes "by which rule does this count as a gap?". Anyone who rejects the rule argues about the rule, and not about the length of the list.

## The law already knew that silence can be an absence or an answer
Lawyers have argued about gaps for far longer than architects have. Their problem is similar: a case turns up, and the statute does not mention it. Is that a hole or a permission?

Brazilian law has a rule for the first situation. If the statute is silent, the judge decides by analogy, by custom and by the general principles of law [@lindb, art. 4]. To know whether there is an omission, though, you first need a theory of silence. Matheus Barbosa, in a dissertation at the Federal University of Goiás, studies **closure rules**, which say what holds when nothing was said. There are two classical ones: what is not forbidden is permitted, or what is not permitted is forbidden [@barbosa2023]. The same silence gives opposite results depending on the rule.

Juan Ruiz Manero, of the University of Alicante, starts from the model of Carlos Alchourrón and Eugenio Bulygin and reconstructs two concepts that ordinary vocabulary mixes up, the **normative gap** and the **axiological gap**. To do so, he separates the level of rules from the level of the principles beneath them [@manero2011]. The translation into architecture is this lesson's, and not the article's:

| Kind of absence | In law, in broad terms | In architecture |
|---|---|---|
| The answer is missing | The system does not say what to do with the case | The target does not say where a component of today goes |
| There is an answer, and it looks bad | The solution exists and ignores something that should weigh | The target says what to do, and the solution leaves someone behind |
| The silence is a choice | The author meant to leave it out | The component left the target on purpose, and someone signed |

The first row asks you to complete the target. The second asks you to **change** the target. The third asks you to record the choice. An empty cell in a matrix does not tell you which of the three happened. That is why the completed matrix, further on, forbids empty cells.

## The set arithmetic fits on two lines and hides a choice
Diefenthaler and Bauer formalise the comparison with sets: what exists only today and what exists only in the target [@diefenthaler2013, p. 216]. Call the set of today's elements $H$ and the set of the target's elements $T$.

$$ \text{leaves} = H \setminus T \qquad \text{arrives} = T \setminus H \qquad \text{stays} = H \cap T $$

```svg alt="Two crossing circles. Only in today: leaves, on purpose? In both: stays, says who? Only in the target: arrives, who runs it?" legenda="Read one region at a time. The comparison sorts the pieces; the question in grey is what the comparison cannot answer."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><circle cx="138" cy="146" r="108" fill="#16283d" fill-opacity="0.8" stroke="#6aaeff" stroke-width="2.5"/><circle cx="262" cy="146" r="108" fill="#12302a" fill-opacity="0.7" stroke="#34d399" stroke-width="2.5"/><text x="104" y="26" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">today</text><text x="296" y="26" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">target</text><text x="90" y="140" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">leaves</text><text x="90" y="162" font-size="15" text-anchor="middle" fill="#a9b7c6">on purpose?</text><text x="200" y="140" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">stays</text><text x="200" y="162" font-size="15" text-anchor="middle" fill="#a9b7c6">says who?</text><text x="312" y="140" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">arrives</text><text x="312" y="162" font-size="15" text-anchor="middle" fill="#a9b7c6">who runs it?</text><text x="200" y="282" font-size="15" text-anchor="middle" fill="#facc15">The sum finds the three regions.</text><text x="200" y="304" font-size="15" text-anchor="middle" fill="#facc15">The questions are work for people.</text></svg>
```

The sum does not go wrong. What goes wrong is the list that went into it. The authors' own example shows it: some business processes changed their names between the two models, and showed up as differences. The models had to be adjusted by hand and the comparison repeated before they disappeared [@diefenthaler2013, p. 216]. The machine compares labels. Saying that two labels speak of the same thing is work for people.

From this comes a result that everyone who presents a "number of gaps" should know.

::: teorema The gap count depends on the level of detail
Let $\pi$ be a function that groups each detailed element into a larger block. Say that a block differs when some element inside it differs. Then the number of differing blocks is less than or equal to the number of differing elements, and the ratio between the two can be as large as you like.
:::

::: demonstracao
Let $D$ be the set of differing elements. The differing blocks are those containing at least one element of $D$, that is, the image $\pi(D)$. The image of a finite set never has more elements than the set: $\lvert \pi(D) \rvert \le \lvert D \rvert$. For the second part, put $n$ differing elements in the same block. The ratio is $n$, and $n$ is free.
:::

The practical consequence: "we closed 60% of the gaps" means nothing without the level of detail. A team doubles the percentage by splitting the quick gaps into pieces. Nobody lied, and the number lost its meaning. Agree the level before counting, or do not count.

## The idea was born in several places, with the same bad habit
Enterprise architecture did not invent the comparison between what is and what ought to be. The same drawing appears in education, in health, in development economics and in security. In all of them the temptation is the same: to treat the **size** of the difference as its **priority**.

William Easterly told one of these stories. For more than forty years, economists working on developing countries calculated the investment required for a growth target, subtracted the available resources and called the rest a financing gap. Foreign aid often came in to fill the hole. He asked whether the model survived because it matched the forty years of accumulated data. The abstract answers in one word: no [@easterly1999].

The case teaches you where to look. The gap had been subtracted correctly. What failed was the theory linking filling the gap to getting the result. Every list of gaps carries a theory like that: "if we close this, the account opens in one day". Write the theory next to the gap. That is what will be tested, and not the subtraction.

## A rival theory: start from what exists, and not from what is missing
John McKnight and John Kretzmann, of Northwestern University, attacked the idea of the gap at its root. They were writing in 1990 about poor neighbourhoods in American cities, subjected to needs surveys. The result of each survey was a map of what was missing: reading, jobs, safety. For the authors, that map teaches people to see themselves as clients of services brought in from outside. Their proposal is another map, one of the capacities of local people, associations and institutions, as the starting point for rebuilding [@mcknight1990, p. 1-4].

The text is a manifesto with examples, and not a measured comparison of the two maps. Nor was it written about companies. The transfer is this lesson's, and it yields three questions a gap matrix does not ask:

- What already works here and could be used in place of the new part?
- Who already solves this on their own initiative, and with what result?
- Does the list describe a problem, or does it describe people as a problem?

At Alameda, the second question would lead to Rosa. She phones people who are waiting, though the process does not tell her to. A reading of absences sees "automatic notice does not exist". A reading of capacities sees someone who already knows what the person needs to hear, and who should write the text of the notice.

The two theories fit together poorly when mixed in no particular order. Doing the inventory of what exists first has one advantage: the matrix, further on, needs it anyway.

## What belongs to the neighbouring lessons
Reading the heat map and sharing out the money are in [aula:mapacap]. The destinations of each system are in [aula:racional]. What to do with a requirement that changes belongs to requirements, and the order of execution, to the opportunities and migration phases. Maturity scores, with what they prove and what they do not, have a lesson of their own in [aula:maturdados]. Three questions stay here: is this difference a gap? Is it worth closing? How will we know that it closed?

# imagine
## What the visit to the building site teaches and what it hides
**Where it is right.** The plan and the block are two pictures of the same place, and the comparison is honest. The question "which one could hurt someone?" is the rule that turns a difference into a gap.

**Where it misleads.** The plan of a building was approved and does not change while the work goes on. The target of an architecture does change. It is like visiting the site with a plan that someone redraws every week: some of today's differences will vanish on their own, and others will appear without anyone having made a mistake.

**What it hides.** In the story, one person walks round the block and sees everything. In an organisation, each person sees their own floor. The exit that opens inwards may have been known for years to whoever cleans the corridor and never have reached whoever holds the plan. A list of gaps is also a list of who was heard.

## The different tap that protects
There is a case the spot-the-difference puzzle does not foresee: the difference that is **better** than the plan. Suppose the make of the tap changed because the original leaked, and the fitter noticed. Going back to the plan would bring the leak back. Before closing a difference, ask why it exists. Sometimes the answer is carelessness. Sometimes it is a repair nobody recorded, and it is the target that is out of date.

# preveja
## The most visible difference wins votes before the evidence
On the prediction sheet, the two screens look like the clear choice. Anyone visiting the operation sees them. Nobody sees the nightly batch, because nothing happens while it waits. The prediction errs towards what shows, and the first pass gave the cost of that: 70 thousand for not one day less.

There is a second reason, less discussed. Whoever drew the target tends to have opinions about it. The single screen was designed by someone, and the difference from it hurts the designer most. Always ask who loses if the gap stays open. If the only answer is "the drawing", you have your answer.

## A big gap does not mean a big gain
The most expensive prediction error is one of order: starting with the biggest. Health economics had this quarrel in public. Since the early 1990s, countries have calculated the **burden of disease**: how much illness and death each disease causes. Those who defend the calculation expect it to point to where to act first. Those who criticise it reply that it lacks a basis for that, because the size of a problem has no relation to how much of it can be reduced [@baltussen2006]. Knowing that a disease weighs heavily does not tell you whether a treatment exists, what it costs or whom it reaches.

Rob Baltussen and Louis Niessen, who report this dispute, add a warning against the opposite solution. Ranking only by cost and effect misleads too. Reaching people in remote areas tends to cost more, and a single yardstick would leave them until last [@baltussen2006]. On Alameda's sheet, if the hardest applications come from people with no proof of address, putting theirs right will always lose to something cheaper. Ranking by gain is the beginning. Looking at who is left at the bottom of the list, quarter after quarter, is part of the sum.

::: exemplo Two gaps, and the smaller one comes first
An agency has 400 applications a month with an illegible document and 60 with a mismatched address. The first problem is almost seven times bigger. For the illegible ones, the only known remedy cuts the cases by 5%, for 100 thousand: 20 applications. For the address, a change to the form solves 80%, for 10 thousand: 48 applications. The figures are invented. Ranking by size tells you to spend ten times more to help fewer than half as many people.
:::

The rule that follows is short. **Rank by what the remedy delivers, and not by what the gap weighs.** A huge gap with no known remedy is a research topic, with a research budget.

## "Nobody waited" is an estimate too
The sheet says the screens delayed none of the 120 applications. The temptation is to predict zero for ever. With 120 cases and no delay, what can be said? If the true rate were $p$, the chance of seeing none would be $(1-p)^{120}$. The largest $p$ that still leaves that chance at 5% is

$$ p = 1 - 0.05^{1/120} \approx 2.5\% $$

In 10 thousand applications a year, that allows for nearly 250 delays. That is why Iara writes "watch", and not "does not exist". The sum assumes that the 120 were drawn at random and that one does not influence another. If the sample came from a single quiet week, the real limit is higher.

The same care applies to the notice: 30 in 120 is 25%, and with this sample the underlying value could lie between 17% and 33%. The gaps of the notice and the check have uncertain sizes. That of the batch, with 82 in 120, is still the biggest on any reading.

# rodar
## The same sheet gives different winners, depending on the unit
In the meeting, the yardstick was cost per delayed application: check 0.8 thousand, batch 1.1 thousand, notice 1.3 thousand. Rosa said that delays are not all equal. Let us take her sentence seriously and change the unit. The drawing of the waiting, in the first pass, gives the invented times: 14 hours in the batch, 6 in the second check, 8 for the notice.

| Remedy | Applications | Hours each | Hours in all | Cost (thousands) | Hours per thousand spent |
|---|---|---|---|---|---|
| Batch | 82 | 14 | 1,148 | 90 | 12.8 |
| Check | 19 | 6 | 114 | 15 | 7.6 |
| Notice | 30 | 8 | 240 | 40 | 6.0 |

Per application, the check comes first. Per hour of waiting, the batch moves comfortably ahead. The notice comes last in both, and Rosa thinks it is the cruellest, because the person believes they were turned down. All three statements are true. The unit is a decision about **what counts as harm**, and it needs to be made out loud, before the division.

## Relieved applications and freed applications are not the same count
One piece of information is missing from the sheet: which are the 19 applications of the check. For this part I add an invented fact: they are numbers 71 to 89. Twelve of them also waited for the batch and the notice. Now two gains can be told apart.

- An application is **relieved** if at least one of its causes is gone.
- An application is **freed** if all of its causes are gone.

| Proposal | Cost (thousands) | Sum of the lists | Relieved | Freed |
|---|---|---|---|---|
| Batch | 90 | 82 | 82 | 52 |
| Check and notice | 55 | 49 | 37 | 7 |
| Screens and check | 85 | 19 | 19 | 7 |
| Notice alone | 40 | 30 | 30 | 0 |
| Batch and check | 105 | 101 | 89 | 59 |
| Batch, check and notice | 145 | 131 | 89 | 89 |

```svg alt="Bars: the batch relieves 82 and frees 52; check and notice relieve 37 and free 7; the notice alone relieves 30 and frees none" legenda="Blue: lost at least one cause of delay. Green: lost all of them. Compare the fall from blue to green in each proposal: it is the part of the promise not yet kept."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">relieved</text><text x="150" y="24" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">freed</text><text x="14" y="60" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Batch, 90 thousand</text><rect x="14" y="70" width="312" height="20" rx="3" fill="#6aaeff"/><text x="333.59999999999997" y="86" font-size="15" text-anchor="start" fill="#6aaeff">82</text><rect x="14" y="94" width="198" height="20" rx="3" fill="#34d399"/><text x="219.6" y="110" font-size="15" text-anchor="start" fill="#34d399">52</text><text x="14" y="146" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Check and notice, 55 thousand</text><rect x="14" y="156" width="141" height="20" rx="3" fill="#6aaeff"/><text x="162.6" y="172" font-size="15" text-anchor="start" fill="#6aaeff">37</text><rect x="14" y="180" width="27" height="20" rx="3" fill="#34d399"/><text x="48.599999999999994" y="196" font-size="15" text-anchor="start" fill="#34d399">7</text><text x="14" y="232" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Notice alone, 40 thousand</text><rect x="14" y="242" width="114" height="20" rx="3" fill="#6aaeff"/><text x="136.0" y="258" font-size="15" text-anchor="start" fill="#6aaeff">30</text><rect x="14" y="266" width="3" height="20" rx="3" fill="#34d399"/><text x="25" y="282" font-size="15" text-anchor="start" fill="#34d399">0</text></svg>
```

The row for the notice is startling: 40 thousand, and not one application freed. All 30 that went without a notice also went through the batch. The notice only delivers the whole promise once the batch has gone. That does not make it useless: the person who is told stops phoning three times. It makes the sentence "the notice puts 30 accounts on time" wrong.

::: teorema Relieving yields less and less; freeing yields more and more
Let $C_i$ be the set of causes of application $i$ and $S$ the set of remedies carried out. Let $a(S)$ be the number of applications with $C_i \cap S \ne \emptyset$ and $l(S)$ the number with $C_i \subseteq S$. The gain from adding a remedy $j$ to a larger set is smaller or equal in $a$, and greater or equal in $l$.
:::

::: demonstracao
Take $S \subseteq R$ and a remedy $j$ outside $R$. In $a$, remedy $j$ adds the applications that have $j$ among their causes and no cause in $S$. Those with no cause in $R$ have none in $S$ either, so those added to $R$ are among those added to $S$. The gain does not grow.

In $l$, remedy $j$ adds the applications that have $j$ among their causes and all the others inside $S$. If the others are in $S$, they are in $R$. Those added to $S$ are among those added to $R$. The gain does not shrink.
:::

The theorem decides how to build packages. If the promise is kept bit by bit, as with hours saved, remove one cause at a time and stop when the gain falls. If the promise is all or nothing, such as "an account in one day", closing half the causes may yield almost nothing, and stopping midway is the worst place to be. Before cutting the second half of a package, see which of the two cases you are in.

## A target that moves charges rent on every remedy
The payback sum in the practical part assumes the saving lasts for ever. It lasts as long as the target lasts. If the bank replaces the account-opening system eight months from now, the remedy for the batch dies with it.

A small model helps. Suppose that, each month, the target has the same chance $h$ of changing enough to make the remedy useless. The remedy costs $c$ and saves $s$ for each month the target survives. The expected saving is the sum

$$ s(1-h) + s(1-h)^2 + \dots = s\,\frac{1-h}{h} $$

::: teorema How long the target has to last for the remedy to pay
In this model, the remedy pays for itself on average exactly when the expected life of the target, $1/h$, is greater than or equal to the payback period $c/s$ plus one month.
:::

::: demonstracao
The condition is $s(1-h)/h \ge c$. Divide by $s$: $1/h - 1 \ge c/s$. Add 1 to both sides: $1/h \ge c/s + 1$.
:::

With the lesson's figures: the check pays back in 3 months and needs a target that lasts 4. The batch asks for 8.5. The notice asks for 11. If the work takes six months before it yields anything, the demand rises, because the target may change before the opening night: about 8, 13 and 16 months.

| Remedy | Payback (months) | Minimum target life, ready now | Minimum life, with 6 months of work |
|---|---|---|---|
| Check | 3 | 4.0 | 7.8 |
| Batch | 7.5 | 8.5 | 13.1 |
| Notice | 10 | 11.0 | 15.8 |

::: limite What the model leaves out
The chance of change is not the same every month: contracts expire on known dates. The saving rarely vanishes all at once. And the sum uses an average: a bank that loses 90 thousand in a bad year finds no comfort in the average. Use the result to ask a question, "would anyone here bet that this target lasts 13 months?", and not to give the answer.
:::

## Closing gaps every month while the list does not shrink
Many teams close gaps without a pause and see the list stay the same size. They tend to conclude that they work too little. There is another explanation. Suppose the target gains 3 new demands a quarter and the team closes a quarter of what is open.

$$ g_{t+1} = g_t + 3 - \tfrac{1}{4} g_t $$

Starting from 4 gaps, the list goes to 6.0, then 7.5, 8.6, 9.5, and approaches 12. Starting from 20, it falls to 18.0, 16.5, 15.4, and approaches the same 12.

```svg alt="Two curves, one falling from 20 and one rising from 4, come close to the same line at 12" legenda="Vertical axis: open gaps. Both teams close the same fraction and receive the same number. The one that starts well gets worse and the one that starts badly gets better, with nobody working differently."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M40 30V250H372" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M40 130H372" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><path d="M40 50.0L67 70.0L94 85.0L121 96.2L148 104.7L175 111.0L202 115.8L229 119.3L256 122.0L283 124.0L310 125.5L337 126.6L364 127.5" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="40" cy="50.0" r="4" fill="#fb8b8b"/><circle cx="67" cy="70.0" r="4" fill="#fb8b8b"/><circle cx="94" cy="85.0" r="4" fill="#fb8b8b"/><circle cx="121" cy="96.2" r="4" fill="#fb8b8b"/><circle cx="148" cy="104.7" r="4" fill="#fb8b8b"/><circle cx="175" cy="111.0" r="4" fill="#fb8b8b"/><circle cx="202" cy="115.8" r="4" fill="#fb8b8b"/><circle cx="229" cy="119.3" r="4" fill="#fb8b8b"/><circle cx="256" cy="122.0" r="4" fill="#fb8b8b"/><circle cx="283" cy="124.0" r="4" fill="#fb8b8b"/><circle cx="310" cy="125.5" r="4" fill="#fb8b8b"/><circle cx="337" cy="126.6" r="4" fill="#fb8b8b"/><circle cx="364" cy="127.5" r="4" fill="#fb8b8b"/><path d="M40 210.0L67 190.0L94 175.0L121 163.8L148 155.3L175 149.0L202 144.2L229 140.7L256 138.0L283 136.0L310 134.5L337 133.4L364 132.5" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="40" cy="210.0" r="4" fill="#6aaeff"/><circle cx="67" cy="190.0" r="4" fill="#6aaeff"/><circle cx="94" cy="175.0" r="4" fill="#6aaeff"/><circle cx="121" cy="163.8" r="4" fill="#6aaeff"/><circle cx="148" cy="155.3" r="4" fill="#6aaeff"/><circle cx="175" cy="149.0" r="4" fill="#6aaeff"/><circle cx="202" cy="144.2" r="4" fill="#6aaeff"/><circle cx="229" cy="140.7" r="4" fill="#6aaeff"/><circle cx="256" cy="138.0" r="4" fill="#6aaeff"/><circle cx="283" cy="136.0" r="4" fill="#6aaeff"/><circle cx="310" cy="134.5" r="4" fill="#6aaeff"/><circle cx="337" cy="133.4" r="4" fill="#6aaeff"/><circle cx="364" cy="132.5" r="4" fill="#6aaeff"/><text x="60" y="46" font-size="15" text-anchor="start" fill="#fb8b8b">starts at 20</text><text x="60" y="236" font-size="15" text-anchor="start" fill="#6aaeff">starts at 4</text><text x="368" y="154" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">where it returns: 12</text><text x="32" y="215" font-size="15" text-anchor="end" fill="#a9b7c6">4</text><text x="32" y="135" font-size="15" text-anchor="end" fill="#a9b7c6">12</text><text x="32" y="55" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><text x="206" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">quarters</text></svg>
```

::: teorema The list has a size it returns to
If $v$ gaps arrive per period and the team closes a fraction $k$ of the open ones, with $0 < k \le 1$, the list converges to $v/k$, wherever it starts.
:::

::: demonstracao
Call $g^* = v/k$. Subtract $g^*$ from both sides of $g_{t+1} = g_t + v - k g_t$. Since $v = k g^*$, what remains is $g_{t+1} - g^* = (1-k)(g_t - g^*)$. The distance to $g^*$ is multiplied by $1-k$, which lies between 0 and 1, in each period. It tends to zero.
:::

To go from 12 down to 6, the team has two routes: close twice the fraction or let in half as many. The second is a conversation about the target, and costs less building work. A stable list proves neither laziness nor success. Ask how many came in and how many went out.

# linhas
## The completed matrix: every part of today needs a destination
The most useful comparison does not start from a list of faults. It starts from **all** the parts of today and asks, one by one, where they will end up. The idea, common in architecture practice and taught with TOGAF, is to put today's parts in the rows, the target's parts in the columns, and to add a place for what leaves and one for what is new. The official chapter requires registration and was not read for this lesson: the matrix below is ours, with the Alameda case and invented figures.

The columns of the target are: app channel (C), single review (R), immediate handover (P), single check (V), account creation (B) and automatic notice (N).

| Part of today | Goes to | Situation | Who confirmed |
|---|---|---|---|
| App channel | C | stays the same | Rosa |
| Review screen 1 | R | merges with 2 | Denise |
| Review screen 2 | R | merges with 1 | Denise |
| Nightly batch | P | is replaced | Caio |
| Check by registration | V | merges with risk | two teams, still to sign |
| Check by risk | V | merges with registration | two teams, still to sign |
| Account creation | B | stays the same | Caio |
| Phone call to the person | N | is replaced | Rosa |
| Weekly report of refusals | **?** | no destination | nobody |
| (does not exist today) | trail of notices sent | is new | Iara |

The ninth row is the reason the matrix exists. The report of refusals was not on the list of gaps because nobody complained about it. Nor was it in the target, because whoever drew the target did not know about it. Iara asked, and the answer came from the ombudsman's office: they use it to answer complaints from people who were turned down.

::: definicao Omission and withdrawal
A **withdrawal** is a part that left the target by decision, with a name and a reason. An **omission** is a part that was left out because nobody remembered it. In the drawing of the target, the two look the same: they do not appear. Only the matrix, read from today, tells one from the other.
:::

The rule that prevents the mistake: **no row of today is left without a destination, and "leaves" is a destination that requires a signature**. An honest question mark is worth more than a blank space.

## The conversation that swaps the question mark for a destination
The question mark in the matrix only goes away with a conversation. This one took ten minutes, and the useful part lies in Iara's questions.

**Iara:** "I found a weekly report of refusals. Who receives it?"
**Caio:** "Nobody. It comes out of the batch, and the batch is going."
**Iara:** "Does the system send it to any address?"
**Caio:** "To a mailbox at the ombudsman's office. It must be an old one."
**Iara, by phone, to the ombudsman's office:** "Do you use it? What for?"
**Ombudsman's office:** "Every Monday. It is how we explain the refusal to whoever complains."
**Iara:** "If it stops, what do you do on the following Monday?"

The last question is the one that decides. "Do you use it?" invites a polite yes. "What do you do on the following Monday?" asks for a fact. The office replied that it would open the applications one by one, by hand. The part gained a destination: the report will come out of the new single check, and enters its cost.

Notice what changed in the decision. Putting the check right cost 15 thousand and was the cheap one on the list. With the report, it became dearer. The gap did not grow. It was the picture of today that was incomplete.

## Ready for what? The readiness matrix, with the reason in the cell
Closing the gap of the single check demands something the sheet did not show: reading the person's registration in seven different places. Pilar, the product director, has already told the board about the project. "May I say we are nearly there?" she asks. Iara asks for three days.

She comes back with a matrix. Each row is a source of data, and the last four columns are conditions for starting: known technology, access to test, authorised use and an owner in the business. The cell holds the situation **and the short reason**. "I do not know" is a valid answer, and it shows. The letters say where the statement came from: **C**, confirmed in a document or by whoever looks after it; **D**, deduced by Iara. The case is fictional.

| Source | Situation | Technology | Test | Use of personal data | Owner |
|---|---|---|---|---|---|
| Branch register | can start in test | yes (C) | yes (C) | yes (C) | Rosa (C) |
| App register | can start in test | yes (C) | yes (C) | yes (C) | Rosa (C) |
| Addresses | blocked | yes (D) | requested, no date (C) | no: nobody to authorise it (C) | I do not know |
| Declared income | blocked | yes (C) | yes (C) | no: nobody to authorise it (C) | I do not know |
| Customer service | blocked | yes (C) | yes (C) | no: nobody to authorise it (C) | I do not know |
| Supplier's list | blocked | yes (D) | no: the contract does not allow copying (C) | yes (C) | Denise (C) |
| Signatures | in progress | I do not know | no: still to be requested (C) | yes (C) | Denise (C) |

Underneath, a line that is almost always missing: "**I could not open** the supplier's contract. What is here came from Denise, on 4 May".

Two out of seven can start, and only in test. None is ready for production. That is the news Pilar did not want.

There is a known proposal for grading how ready data is. Neil Lawrence borrowed NASA's technology readiness scale and suggested three bands for data: it can be accessed, it can be trusted, it serves this question. The lowest step is **hearsay** data: somebody said that it exists, and nobody has checked [@lawrence2017, p. 2-4]. The text is a proposal, and not a measurement showing that projects with the scale run less late. It also recalls that the same data may be ready for one question and not for another [@lawrence2017, p. 4]. That is why Iara's matrix carries at the top the words "ready for the single check".

### The first question is the one that frees the most
Iara came out of the survey with fourteen doubts, in the order they had turned up. Ten were small and quick: the size of a field, the format of a date. She could have answered them all by Thursday and still had two sources ready.

She put them in order by what each one **blocks**, and set beside it the role that can close it.

| Order | Question | What it holds up | Who can answer |
|---|---|---|---|
| 1 | Who is the owner, in the business, of addresses, income and customer service? | three sources, and the authorisation for each | Pilar |
| 2 | Can the supplier's contract allow copying? | one source, with the longest wait | legal, with Denise |
| 3 | When will test access to the addresses come through? | one source, after question 1 | Caio |
| 4 | What technology are the signatures in? | one source | Caio |
| 5 to 14 | formats and sizes | nothing, for now | the team, during the work |

**One appointment** answers three question marks and puts someone in a position to authorise. With it, income and customer service can start, and the total goes from two to four. The last ten questions, together, move none. Question 2 sets off the same day, because it frees little and takes long: the order is by blockage, and the waiting time says what cannot wait its turn.

The temptation to clear the list through the short questions was measured in another trade. Across 2.4 million radiology readings, putting the quickest scans first lowered productivity [@ibanez2018]. We read the abstract. There each scan is independent, and here one answer unlocks others, which makes the order matter even more. That last part is the lesson's reasoning.

### To appoint someone is to give them work and power
In the room, Pilar's first reaction was: "make Caio the owner and be done with it". Caio looks after the three systems, and he went quiet. He knew what was coming: deciding who may see a person's income, with no authority over it, and answering when it went wrong.

Their interests were not the same. Pilar needs a date for the board. Caio does not want to become the owner for having been nearby. The credit manager, who uses income every day, preferred not to be mentioned, because an owner can be held to account. And Iara has a true matrix that makes the director look too far ahead of the facts.

| What to take to Pilar | For | Against |
|---|---|---|
| the two sources that are ready, with a "nearly there" | she leaves content | within a month, the difference appears in front of the board |
| postpone everything until all seven are ready | no promise is broken | two teams stop without needing to |
| the whole matrix, and the three questions that free the most | she can act today | the project no longer looks advanced, and the appointment will bother someone |

Iara chose the third and told Pilar **the day before**, alone, so that the meeting would not be the moment of surprise. She said: "two out of seven can start. One decision of yours takes it to four. I need a name for each source, someone who is able to say no". Pilar talked to the credit manager before announcing it, and agreed to take a weekly report off her in exchange. Caio went on being responsible for the systems, and only for them.

What was lost was the impression that the project was already moving. The manager's neutrality was lost as well: she will now have to turn down requests from colleagues. What was gained has a shelf life: the matrix carries a date, and the next version starts with what has **changed** since the last.

::: exercicio Put them in order
A dashboard depends on five sources. The doubts: (a) does the date come with a slash or a hyphen? holds up nothing; (b) who authorises the use of health data? holds up four sources; (c) will the supplier accept a new clause? holds up one source, and legal asks for six weeks; (d) what is the test environment called? holds up two sources, and Caio knows. What do you do today, in this order, and what do you say to the person who promised the dashboard a month from now?
:::
::: solucao
Today, the three that hold something up go out together, to different people: (b) first, because it holds up four; (c), because it is the longest; (d), which costs one message. (a) waits for the work itself. To the person who promised: "with the authorisation, four sources can move this month. The fifth depends on a contract that takes six weeks, so it does not fit the date. Would you rather launch with four or move the date?".

**Marking, from 0 to 5.** Puts (b) at the top for what it holds up, and not for being the hardest (1). Sets (c) off the same day, because of the time (1). Does not start with (a) (1). Gives the bad news with a number and a choice (2). Promising five sources "if all goes well" scores zero on the last item.
:::

**One step up.** A principal keeps the matrices of several projects and looks for the column that fails in all of them. If it is always the owner's, the problem does not belong to this project. It is one of governance, and lives in [aula:donosdados3]. A director reads the same sheet and notices that the most expensive row had been waiting for her for weeks, and nobody had told her.

## When one part becomes two, or two become one
Diefenthaler and Bauer, drawing on Stephan Aier and Bettina Gleichauf, of the University of St. Gallen, separate six relationships between what exists and what succeeds it [@diefenthaler2013, p. 213, 216-217]. The question for each, in the third column, is added by this lesson.

| Relationship | At Alameda | The question it calls for |
|---|---|---|
| One to one | Phone call becomes automatic notice | What did the person do in the call that the notice does not? |
| Many to one | Two checks become one | Which rule holds when they disagreed? |
| One to many | No case | Who answers for the whole after the split? |
| Many to many | No case | Can it be broken into smaller cases? |
| No successor | Report of refusals | Was it on purpose? Who uses it? |
| No predecessor | Trail of notices | Who will run something nobody has ever run? |

The authors use these relationships to suggest, by rules, how the interfaces of the target should look. They warn that the person may accept or overrule each suggestion, and that for what has no predecessor no suggestion is possible [@diefenthaler2013, p. 217]. The article demonstrates the technique on an example; it does not measure whether the suggestions improve decisions.

The cost of the complete comparison is documented too. Matthias Postina and colleagues proposed measuring the distance between the current and the ideal landscape with a set of metrics and returning a list of actions for planning [@postina2009]. A later work by the same group, cited by Diefenthaler and Bauer, admits that the data for comparing an entire landscape, down to the level of operations, are overwhelming [@diefenthaler2013, p. 213]. Compare in full the stretch that the promise crosses. For the rest, compare by sample or do not compare.

## Closing a whole gap is seldom the best purchase
Closing sounds like a switch. In practice, almost every gap closes in slices, and each slice has its own price. Suppose Caio comes back with three ways of tackling the batch. The figures are invented.

| Slice | Extra cost (thousands) | Fewer applications waiting | Cost per application (thousands) |
|---|---|---|---|
| Run the batch at midday too | 12 | 38 | 0.3 |
| Run it every hour | 23 | 32 | 0.7 |
| Hand over at once, with no batch | 55 | 12 | 4.6 |

The three add up to the 90 thousand and the 82 applications on the sheet. The average of 1.1 thousand per application hid a final slice four times dearer than the average. The rule economics offers for this case is old and intuitive: compare the **next** slice of each gap with the next slice of the others, and not the totals. With 100 thousand, the first two slices of the batch (35), the check (15) and the notice (40) fit together, with 10 to spare.

The drawing becomes less handsome. There is an hourly batch where the target said "at once". If the promise is one day, an hour of waiting does not break it, and the last slice becomes a candidate for "accept". If the promise were five minutes, the last slice would be the only one that matters. The value of each slice depends on the promise, and not on the distance to the target.

::: limite When it cannot be sliced
Some gaps have only one slice. Half a digital signature is worth nothing, and replacing half a system may cost more than replacing all of it, because the two then have to live together. Ask about the slices before concluding that there are none: whoever proposes the whole job does not always mention them.
:::

## The five destinations of a difference
The meeting in the first pass used three: leave as it is, watch and invest. Two are missing, and the most forgotten is the last.

1. **Close.** The remedy costs less than waiting, or an obligation demands it.
2. **Compensate.** The difference stays, and something else covers its risk.
3. **Watch.** The effect is small or unknown, and there is a signal and a date for returning.
4. **Accept.** The effect is known, and someone with authority signs that they will live with it.
5. **Change the target.** The difference showed that the target is wrong.

The second has a good public example in Brazil. The guide to the Privacy and Information Security Programme, which steers federal bodies, asks that only software supported by its supplier be used. And it foresees the difference: if an unsupported program is necessary for the mission, the body documents an exception, with the compensating controls and the acceptance of the remaining risk. Without that document, the program counts as unauthorised [@ppsi2026, p. 26].

Read what the rule does. It does not pretend that the old software has support, nor does it order everything replaced tomorrow. It turns a hidden gap into a **signed** gap. The distance to the target is the same. What changed was the responsibility.

The fifth destination asks for humility from whoever drew the target. If three teams, for different reasons, work round the same part of the target, the evidence is against the part. A gap measures the distance between two points, and does not tell you which of the two is in the wrong place.

## The decision sheet, completed
The matrix finds the differences. The sheet decides. This is the one for the nightly batch.

| Field | Nightly batch |
|---|---|
| Difference, without the solution | The application waits up to 14 hours to reach analysis |
| Who is harmed | 82 of 120 applications; 30 of them also get no notice |
| How we know | Sample of 120, taken in March; interval from 60% to 77% |
| External obligation? | None found; confirm with the legal team |
| Cost of closing | 90 thousand |
| Cost of waiting | 12 thousand a month, estimated by Caio |
| Life the target must have | 8.5 months, or 13 if the work takes six |
| The theory | "Without the batch, the 52 applications that were waiting only for it open in one day" |
| Depends on | Nothing earlier; the notice depends on it |
| Destination | Close |
| How we will know it closed | New sample of 120, with fewer than 12 waiting for the night |
| Who checks | Rosa, who did not build the solution |
| If it goes wrong | Return to the batch in one night; it stays ready for 60 days |

Three fields do the heavy work. **The difference without the solution** stops the tool coming in by the back door. **The theory** is what will be tested. **Who checks** cannot be who built.

The obligation field deserves caution. A legal requirement does not enter the division of cost by benefit: it limits the set of choices. Whether there is an obligation is for a qualified person to say, from legal or compliance, and not for architecture.

## The closing test has a margin of error too
The sheet promises a new sample of 120, with fewer than 12 applications waiting for the night. It looks rigorous. See what the test does according to the true rate after the work. The chance of passing is the chance of finding 11 or fewer in 120, by the binomial distribution.

| True rate of waiting | Chance of passing the test |
|---|---|
| 5% | 98% |
| 8% | 75% |
| 10% | 46% |
| 12% | 21% |
| 15% | 4% |

If the work left 8% waiting, a huge improvement on the earlier 68%, the test still fails it one time in four. If it left 12%, it passes one time in five. The threshold of 12 sits too close to what the work can deliver.

There are two repairs. One is to enlarge the sample. The other is to separate two questions: "did it improve a lot?", which 120 cases answer with room to spare, and "did it get below 10%?", which needs more cases. Agree beforehand which of them releases the next round of money. After the result, everyone prefers the question that the number happened to answer.

## Choosing on a short budget is the knapsack problem, with a trap
With 100 thousand and several gaps, the decision looks like the classic problem of filling a knapsack: maximise the value without going over the limit. Andrew Fielder and colleagues used this formulation to choose security controls, compared it with a game theory model and with a hybrid of the two, and tested it in a case study based on British government recommendations for small and medium-sized firms [@fielder2016].

The ordinary knapsack adds up the values of the items. The table of freed applications showed that gaps do not add up: the notice frees zero applications on its own and 18 after the batch. With few gaps, the way out is to list **packages** instead of items and assess each package whole. With four remedies there are 16 packages; with ten, 1,024. Before you reach ten, cut the ones nobody will defend in writing.

The rule "greatest benefit per pound first" also fails when the parts cannot be divided. With 100 thousand, it would choose the check (15), then try the batch (90), and it would not fit. It would end with check and notice: 7 applications freed. Spending 90 on the batch frees 52. The rule is good for starting the conversation and bad for ending it.

# quebre
## The pandemic tested a gap assessment in more than ninety countries
A gap assessment seldom sits an external exam. This one did. Since 2016, the WHO, the United Nations health agency, has supported a joint evaluation that examines each country's capacity to prevent, detect and respond to health threats. In 2019, an independent group published an index in the same spirit, the Global Health Security one. The scores pointed to gaps. In early 2020 came covid-19.

| Study | What it compared | What it found |
|---|---|---|
| Haider and colleagues [@haider2020] | Index and evaluation scores with the time to detect the first case and with deaths per million, up to July 2020 | The two scores agree with each other (r = 0.82) and predict little of the outcome |
| Jain and colleagues [@jain2022] | Joint evaluation and deaths, in 91 countries, adjusted for age, income and other factors | A higher score goes with fewer deaths from known communicable diseases; for covid, the relationship does not appear at 6 and 12 months |
| Lee and colleagues [@lee2024] | Joint evaluation and outcomes, in 96 countries | Limited ability to predict covid; a favourable association with other infections |
| Rose and colleagues [@rose2021] | Index and excess deaths in the first 500 days | Social cohesion, polarisation and perceived corruption, which were outside the index, were associated with the outcome |

The first reading is that the evaluations are useless. It goes beyond the data. Jain's study suggests another: the tool suits what it knew, smaller outbreaks of known diseases, better than a pandemic of a new agent [@jain2022]. A list of gaps is made by looking at yesterday's problem.

Rose's work adds a point that holds for any company: part of what decided the outcome was not a capacity gap. It was trust between people, something nobody had put in the matrix. It is right to say who is writing: the team includes people from the organisations that created the index. That does not invalidate the study, which points to a flaw in its own instrument, and it helps to explain why the conclusion is to improve the index, and not to abandon it.

::: limite What these studies do not allow you to say
They compare countries, and not people. Death counts vary in quality, and countries that test more record more. The joint evaluation was not made for comparing countries, as the authors themselves recall [@haider2020; @jain2022]. The high agreement between the two scores is the safest lesson: **two assessors who agree may be looking together at the wrong place**.
:::

## Twelve hundred systems and a half-defined target
Enterprise architecture has a large case of its own. A statute obliges the United States Department of Defense to maintain the architecture of its business systems and a **transition plan**, with what leaves, what stays, the milestones, the measures and the money. Congress's auditors checked the version of December 2012 [@gao2013, p. 20-24].

The plan brought together more than 1,200 systems. The year before there were 269: the statute had widened what had to go in. It gave termination dates for 110 legacy systems. Ten of those dates would already have passed before the start of fiscal year 2014, and the department itself admitted that not all were accurate. Missing were milestones for all the systems of the target, performance measures per system, the money each one needed, the list of legacy systems that would stay and the plan for adapting them. There was a list of target systems, which did not say which served each activity. The department had only spelled out what counted as the target environment in April 2013, after the plan [@gao2013, p. 16-24].

Read the last sentence again. The plan for the crossing was published before the destination had been described in detail. You can list what is old in those conditions. You cannot say which gap each system closes.

There was also an internal assessment to find **gaps in the transition plan** [@gao2013, p. 23]. The technique was applied to the document, and that is useful. It does not tell you whether the systems improved. Keep the distinction: there is a gap in the operation and there is a gap in the paper that describes the operation. The second is cheaper to close and appears more often in reports.

The case is that of an enormous organisation, with a legal requirement that an ordinary company does not have, and the audit looked at whether the plan complied with the statute. What carries over is modest: when the list grows from 269 to 1,200 and the people who look after it do not, the quality of each row falls. [aula:antiea] tells what came next and what it cost.

## Verified compliance and outcome go together less than expected
Hospitals offer another test. In the United States, most pay an organisation to check whether they meet a set of standards. The rest are inspected by the state. Miranda Lam and colleagues compared 4,400 hospitals and 4.2 million admissions of people aged 65 or over [@lam2018].

Thirty-day mortality, for the medical conditions studied, was 10.2% in accredited hospitals and 10.6% in those inspected by the state, a difference that did not pass the threshold the authors had set beforehand. For surgery, 2.4% in both groups. Medical readmissions were slightly lower in accredited hospitals: 22.4% against 23.2% [@lam2018]. The study is observational, and the hospitals in the two groups differ in size and type.

In information security, Corey Angst and colleagues followed more than 5 thousand American hospitals between 2005 and 2013, with 938 breaches. They separate **symbolic** from **substantive** adoption. Where adoption was symbolic, investment in security yielded less. When security truly entered the routine, there were fewer breaches, and that took time [@angst2017].

The consequence for your sheet is direct. "Control installed" closes the gap on paper. "Control used in the routine" closes the gap. The closing criterion has to measure the second.

## Showing the gap helps, a little, and how you show it counts
There is a field where the question "does showing the gap change the work?" was answered with randomised trials: audit with feedback, in health care. The Cochrane review brought together 292 studies. In 177 of them, the median improvement was 2.7 percentage points in the desired practice; the weighted mean was 6.2 points, with an interval from 4.1 to 8.2 [@ivers2025]. [aula:medirea] deals with what this says about dashboards. For anyone analysing gaps, the conditions are what matters.

The effect tended to be larger when practice started out worse, when the comparison was with the best or with a benchmark, when a trusted person led the work and when the feedback came with a specific action plan. The number of indicators showed no significant effect [@ivers2025]. That is the opposite of the common gap report, which shows them all, compares with an ideal and leaves the plan for later.

## Subtracting scores amplifies the noise
A lot of analysis turns into a spreadsheet with three columns: today's score, target score, difference. Organisational psychology used the same sum for decades and learned to distrust it. Jeffrey Edwards gathered the problems. When the two measures move together, the difference is usually less reliable than either. The difference also hides which part explains the outcome [@edwards2001, p. 266-267].

::: teorema The difference between two similar scores is almost all noise
Suppose two scores with the same variance, reliabilities $r_x$ and $r_y$, correlation $r$ between them and independent errors. The reliability of the difference is

$$ r_D = \frac{r_x + r_y - 2r}{2(1 - r)} $$
:::

::: demonstracao
Fix the variance of each score at 1. The variance of the difference is $1 + 1 - 2r = 2(1-r)$. Reliability $r_x$ means that the error part of the first score is $1 - r_x$, and that of the second, $1 - r_y$. With independent errors, the error of the difference is the sum, $2 - r_x - r_y$. Reliability is the part that is not error:

$$ r_D = 1 - \frac{2 - r_x - r_y}{2(1-r)} = \frac{r_x + r_y - 2r}{2(1-r)} $$
:::

With scores of reliability 0.8 and a correlation of 0.6, the difference has reliability 0.5. Half of the variation in the "gap" column is error. With excellent scores, of 0.9, and a correlation of 0.8, the result is the same 0.5. And asking the person to report the difference directly does not solve it: across 13 aspects of work studied, the reported difference was explained by the two scores to the extent of 28%, at the median [@edwards2001, p. 268-269].

Edwards also tells a case that serves as a warning. Studies used to find that satisfaction depended on the difference between what was expected and what was lived. When the two parts were analysed separately, satisfaction followed the experience, regardless of the expectation [@edwards2001, p. 267]. In plain terms: perhaps the person suffers because the wait is four days, and not because the board promised one.

The practical advice: show both columns, and not only the difference. A gap of 2 between 1 and 3 is not the same thing as one of 2 between 3 and 5.

## The largest gaps turn up in the smallest places
When the same assessment is made in many branches, schools or teams, there is a mistake that does not depend on the quality of the scores. Thomas Kane and Douglas Staiger studied systems that held American schools to account for results. The median elementary school had only 69 children per grade. With so few people, the average swings a great deal from one year to the next, and rewards and sanctions at the extremes fell mainly on small schools [@kane2002].

Take that to the bank. A branch with 20 applications a month and one with 2,000 have the same true rate of delay, 25%. In the large one, the observed rate hardly leaves 23% to 27%. In the small one, it often ranges from 6% to 44%. In the ranking of gaps, the small one appears now as the worst of all, now as an example. A project is sent there, the rate goes back to around 25%, and the project takes the credit.

Before funding the largest gap on a list of places, look at how many cases there are in each. If the extremes are nearly all small, you are looking at luck. Pool several months, or compare groups of similar size.

## Counting closed gaps rewards closing the small ones
Suppose five controls, with a target of 4. Today's scores are 3, 3, 3, 1 and 1. There is money to climb three steps. You can complete the three that stand at 3, or take one of those at 1 up to 4.

The economics of poverty faced this sum. Counting people below the line ignores how far below they are. Adding up the distances corrects that, and adding up the squares gives more weight to the larger distances [@haughton2009, p. 71-72]. Let us borrow the three measures.

| Measure | Today | Complete the three that score 3 | Take one from 1 to 4 |
|---|---|---|---|
| How many gaps are open | 5 | 2 | 4 |
| Sum of the distances | 9 | 6 | 6 |
| Sum of the squares | 21 | 18 | 12 |

The first row elects the middle option. The last elects the one on the right. If a control at 1 is an open door, the plain count is rewarding whoever painted three walls.

This is not hypothetical. When schools in Chicago began to answer for the number of pupils above a cut-off, scores rose in the middle of the distribution. Those furthest from the cut-off did not improve in mathematics or in reading [@neal2007]. Jennifer Booher-Jennings observed the mechanism in a school in Texas: resources diverted to those on the verge of passing [@booher2005]. A dashboard of "gaps closed" creates the same verge.

## Brazil's National Education Plan: the distance measured in two ways
Brazil carried out one of the most public gap analyses there are. The 2014 statute set twenty targets for ten years. Inep, the official institute for educational studies, followed 53 indicators and published two averages: the **level of attainment**, 76.6%, and the **level of execution**, 63.7%, the latter calculated for 42 indicators [@inep2024].

Attainment asks what part of the target has already been reached. Execution asks what part of the **task** has been done since the start. Take day nurseries. In 2016, 31.8% of children up to 3 years old attended. In 2024, 41.2%. The target was 50% [@queiroz2025]. The sums below are this lesson's and use 2016 as the start.

$$ \text{attainment} = \frac{41.2}{50} \approx 82\% \qquad \text{execution} = \frac{41.2 - 31.8}{50 - 31.8} \approx 52\% $$

```svg alt="Two bars for day nurseries. Attainment of 82 per cent, measured from zero to the target of 50. Execution of 52 per cent, measured from 31.8 to the target" legenda="Both bars stop at the same point, 41.2%. What changes is where the ruler begins."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">attainment: counts from zero</text><rect x="20" y="40" width="340" height="30" rx="4" fill="#17202c" stroke="#94a3b8"/><rect x="20" y="40" width="280" height="30" rx="4" fill="#6aaeff"/><text x="140" y="61" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">82%</text><text x="20" y="110" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">execution: counts from the start</text><rect x="236" y="122" width="124" height="30" rx="4" fill="#17202c" stroke="#94a3b8"/><rect x="236" y="122" width="64" height="30" rx="4" fill="#34d399"/><text x="268.2" y="143" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">52%</text><path d="M20 170H360" stroke="#94a3b8" stroke-width="2"/><path d="M20 164v12" stroke="#94a3b8" stroke-width="2"/><text x="20.0" y="194" font-size="15" text-anchor="start" fill="#a9b7c6">0%</text><path d="M236 164v12" stroke="#94a3b8" stroke-width="2"/><text x="242.24" y="194" font-size="15" text-anchor="end" fill="#a9b7c6">31.8% (2016)</text><path d="M360 164v12" stroke="#94a3b8" stroke-width="2"/><text x="360.0" y="194" font-size="15" text-anchor="end" fill="#a9b7c6">target: 50%</text><path d="M300 158v18" stroke="#facc15" stroke-width="3"/><text x="300.16" y="218" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">41.2% (2024)</text></svg>
```

::: teorema Attainment always looks better
If the start is $b$, the current value is $x$ and the target is $m$, with $0 < b < x < m$, then attainment $x/m$ is greater than execution $(x-b)/(m-b)$.
:::

::: demonstracao
Subtract the two fractions over the common denominator $m(m-b)$. The numerator is $x(m-b) - m(x-b) = bm - bx = b(m-x)$. Since $b > 0$, $m > x$ and $m > b$, the difference is positive.
:::

Those who want applause show attainment. Those who want to know whether the pace is enough show execution. An honest team shows both, with the starting date.

The balance teaches three more things. First: according to the National Campaign for the Right to Education, only four of the twenty targets were met, and even so researchers interviewed by *Pesquisa FAPESP* argue that ambitious targets gave direction to the effort [@queiroz2025]. An unmet target and a useless target are different things. Second: part of the progress in day nurseries came from there being fewer children, and not more places [@queiroz2025]. The gap shrank partly because the denominator did. Third: Brazil's Federal Court of Accounts pointed to targets with no defined owner, targets with the same purpose and targets that are hard to measure [@tcu2024].

The average also hid people. Among white students aged 15 to 17, 82.3% were attending or had completed upper secondary school in 2023. Among Black students, 73.4%. The distance between the two groups, however, fell from 16.1 points in 2012 to 8.9 [@inep2024]. These are two gaps: the country's distance to the target and the distance between people inside the country. Closing the first does not close the second.

There is one line where the choice of measure changes the whole conversation. The target asked that 95% of the children and young people aged 4 to 17 entitled to special education should study in ordinary classes. The percentage went from 37% in 2013 to 41.8% in 2024 [@queiroz2025]. Attainment is 44%. Execution, by this lesson's sum, is 8%: in eleven years, less than a tenth of the way. This is a right, and not an optional improvement. So the division of cost per person, useful for screens and batches, cannot decide on its own whether it will be closed. It can help to decide how.

The new plan, enacted in April 2026, requires the balance to carry the justification for what was not met and for the changes of course [@lei15388]. It is the decision sheet in the form of a statute. Whether it will work, nobody knows yet.

## When the list improves because those who answered changed
The federal privacy and security programme follows, every six months, scores reported by about 250 bodies. A dissertation at the University of Brasília, written by the person who runs the programme, gives the figures for three cycles, here on a scale from 0 to 100 [@ferreira2025, p. 100-105].

| | Cycle 1 | Cycle 2 | Cycle 3 |
|---|---|---|---|
| Bodies that answered | 229 | 198 | 237 |
| Security, average | 34.1 | 33.3 | 41.2 |
| Privacy, average | 30.5 | 29.9 | 35.8 |

The scores fall a little and then rise. Did the bodies get worse and recover? They may have. It may also be that the 31 bodies missing from the second cycle had better scores than the average, or that the second answer was more honest than the first. The table does not separate these stories. To separate them, you would have to compare **the same bodies** on the three dates.

The same data show another trap: a single target for very different houses. In security, the regulatory agencies averaged 60.3 and the institutes 34.5 [@ferreira2025, p. 106-107]. Read as a gap, the difference says the institutes are behind. Read calmly, it asks whether a small institute needs the same controls as an agency, and who would pay for them. Part of the distance is work still to be done. Part may be a badly adjusted target. [aula:tailoring] deals with that second part.

In November 2025, the government announced an average rise of 28% in maturity since 2023, based on self-assessment [@agenciappsi2025]. The number may be right. Faced with an announcement like that, ask three questions: are they the same respondents, who checked the answers and how many fewer incidents were there.

## The gap that vanishes because the target gave way
There remains the cheapest way to close a gap: lower the target. Psychology measured this in athletes over a season. Most began with goals above their previous best, that is, they **created** a gap. When the distance grew large and was put down to causes beyond their control, or appeared late in the season, the goal came down [@williams2000].

Yaman Barlas and Hakan Yasarcan modelled the process in organisations, with the pursued goal eroding in the face of poor performance that persists [@barlas2006]. And Henrich Greve showed, in radio stations, that falling below the desired level alters the chance of making risky changes [@greve1998]. The gap moves people. Sometimes it moves the work, sometimes the risk, sometimes the yardstick.

Lowering the target may be sensible: it is the fifth destination. The fault is lowering it without saying so. Protection costs one line: keep the old target beside the new one, with a date, a reason and a name.

## Who is left out of the matrix
A comparison between two drawings sees only what someone drew. The work people do to make up for a bad system appears in neither: the private spreadsheet, the phone call Rosa makes on her own initiative, the shift that stays later. When the gap "closes", that work may increase without anyone noticing.

The greatest risk falls on those with no voice in the room. At Alameda, the ombudsman's office would lose the report of refusals, and the people who were turned down would lose the answer. Before signing the sheet, read each row with one question: **who will work more, or be heard less, if this closes the way it is written?**

# agora
## A two-week route for your list
1. **Day 1. Write the rule.** One sentence: "a difference counts as a gap when...". Read it aloud to whoever approves the money and to whoever serves the public.
2. **Day 2. Choose the stretch.** Only the path the promise crosses. Note the level of detail and do not change it until the end.
3. **Days 3 and 4. List today's parts.** With those who use them, and not only with those who designed them. Ask: "what do you do when the system does not help?".
4. **Day 5. Give each part a destination.** No blank rows. A question mark is allowed.
5. **Days 6 and 7. Look for who is harmed.** A sample of cases is worth more than an afternoon of scores from 1 to 5.
6. **Day 8. Separate the obligations.** With legal or compliance at the table.
7. **Day 9. Build packages.** Look at the table of freed and relieved. Ask which causes travel together.
8. **Day 10. Decide and sign.** One of the five destinations for each row, with who checks and when.

Do not use the route for a one-off repair. If a screen is broken, mend the screen. Comparing two whole states is costly and only pays when more than one choice is competing for the same money.

## Six questions for anyone who brings a list of gaps
- Which rule turned these differences into gaps?
- Has the level of detail changed since the last count?
- Which parts of today have no destination, and who confirmed that they may go?
- What has to be true for closing this gap to produce the outcome?
- How much longer will this target last?
- Which gap did you decide **not** to close, and who signed?

The last is the most revealing. A list on which everything will be closed has not been through any decision.

## How to say that someone's favourite gap will stay open
Denise still wants the screens merged. The decision against her is technical, and the conversation is not. Three moves help.

**Start with what she saw.** "You are right: there are two screens, and the target asks for one." Denying the difference makes the person come back with more proof of it.

**Show the rule, and not the score.** "This quarter the rule is time. In 120 applications, none waited because of the screens." The rule holds for every row, including that of the person speaking.

**Say what would bring the row back.** "If the next sample shows an application held up there, or if training new people takes more than two days, it moves up." A refusal with a condition is different from a no.

And listen to the reply. Denise may tell you that the two screens oblige whoever types to check the same number twice, and that this is tiring. Waiting is not the only possible harm. If the rule only sees time, perhaps the rule needs a second line.

## Exercises
::: exercicio 1. Difference, gap or solution in disguise?
Classify each sentence: (a) "We are missing an integration platform." (b) "Today the registration is typed twice; in the target, once." (c) "In 40 of 200 cases, the address typed the second time came out different, and the letter was returned."
:::

::: solucao
(a) is a solution in disguise: it does not say what goes wrong. (b) is a difference: nobody has yet said who loses by it. (c) is a gap, provided the written rule counts a returned letter as harm. Rewriting (a) may lead to (c), and (c) admits answers that are not a platform, such as no longer typing it again.
:::

::: exercicio 2. Life of the target
Three remedies cost 60, 24 and 100 thousand and save 6, 4 and 20 thousand a month. The supplier has warned that the current system will be replaced in about 8 months. By the lesson's model, which pay for themselves on average?
:::

::: solucao
The paybacks are 10, 6 and 5 months. The minimum lives are 11, 7 and 6. With an expected life of 8 months, the second and the third pass. The first does not. If the replacement has a fixed date, the constant-chance model is a poor one: add up the months that really remain. With exactly 8 months, the second saves 32 against 24 and the third 160 against 100; the first, 48 against 60. The conclusion is the same, with another justification.
:::

::: exercicio 3. The list that does not shrink
A team receives 6 new gaps a quarter and closes 30% of the open ones. Where does the list go? What changes if the team manages to halve the arrivals? And if the team loses half its people and starts closing 15%?
:::

::: solucao
It goes to $6/0.30 = 20$. With arrivals of 3, it goes to 10. With closures of 15%, it goes to 40. A team moving from 40 towards 20 is improving even with 30 open. The picture of one day does not show the direction.
:::

::: exercicio 4. Attainment and execution
An indicator started at 60, stands at 72, and the target is 90. Calculate the two levels. A director announces "80% of the target reached". What do you add?
:::

::: solucao
Attainment is $72/90 = 80\%$. Execution is $(72-60)/(90-60) = 40\%$. The announcement is right and incomplete. Add: "we have covered 40% of the way, in so much time; at the same pace, one and a half times that is still to come".
:::

::: exercicio 5. Prove it
Show that, if all the causes of delay are disjoint, that is, no application has two causes, the numbers of relieved and freed applications are equal for any set of remedies.
:::

::: solucao
If each affected application has a single cause, $C_i = \{c_i\}$. Then $C_i \cap S \ne \emptyset$ means $c_i \in S$, and $C_i \subseteq S$ means $c_i \in S$. The two conditions are the same, and the counts coincide. In that case, and only in that kind of case, adding up the lists is safe.
:::

::: exercicio 6. Noise
Today's and the target's scores have reliability 0.7 and correlation 0.5. What is the reliability of the difference? What would you do with a list ordered by it?
:::

::: solucao
$r_D = (1.4 - 1.0)/(2 \times 0.5) = 0.4$. More than half of the variation is error. The order between neighbouring gaps means nothing. Treat the list as groups, "large" and "small", and spend the effort on measuring better those that lie near the cut-off.
:::

## A qualifying question: three reports on the same office
A fictional office that handles disputed purchases studied 200 cases. The director wants to spend up to 120 thousand this half-year. You receive three reports.

- **Operations report.** Cause A (document requested by letter) delayed cases 1 to 90; cause B (two levels of approval) delayed cases 61 to 120; cause C (system down) delayed cases 111 to 140. Remedies cost 120, 80 and 30 thousand. The report recommends A, "which benefits 90 people".
- **Maturity report.** The office scores 3 on documents, 2 on approval and 1 on systems, with a target of 4 on everything. It recommends C, "the largest gap".
- **Legal report.** The double approval exists because of an internal policy from 2019. The external rule requires that there be a control, and does not say it must be two people. The system is due to be replaced in 10 months.

What do you recommend? Write the decision, what it leaves open and what would change your mind.

::: solucao
**The sums.** One hundred and forty cases have at least one cause. A case is freed when all of its causes go. Remedying A alone frees cases 1 to 60. Remedying B and C frees those without A, cases 91 to 140.

| Proposal | Cost (thousands) | Freed | Relieved |
|---|---|---|---|
| A | 120 | 60 | 90 |
| B and C | 110 | 50 | 80 |
| B | 80 | 20 | 60 |
| C | 30 | 20 | 30 |

**Defensible answer 1: A.** It frees the most cases for the money. It must admit that it uses everything and that 30 cases remain stuck in the double approval.

**Defensible answer 2: B and C, with A redesigned.** It frees 50, costs 10 less and tackles an internal rule that may be revised by agreement, perhaps for much less than 80. It must deal with the replacement of the system: does C pay back in 10 months? If not, it is throwaway work.

**Defensible answer 3: a short round first.** Ask why B costs 80 if the barrier is a policy. If the change is a signed text, B falls close to zero, and A and B can then be afforded together: they free cases 1 to 110, which is 110.

**Marking criteria.** (1) Did not add up lists or accept "benefits 90" without looking at cases 61 to 90. (2) Did not use the maturity score as a priority, and said what use it has. (3) Separated external requirement from internal policy, and named who confirms. (4) Dealt with the life of the target in cause C. (5) Said what stays open and who signs. (6) Said what evidence would reverse the decision. An answer that picks A, B or C and meets all six is worth more than one that "gets it right" without showing what it refused.
:::

## A research project that fits in one semester
**Question.** Does showing the two scores, today's and the target's, instead of the difference, change the priority people give to gaps?

**Method.** An experiment with 80 to 120 people who work in technology or operations. All receive the same twelve fictional gaps. At random, half see only the difference, and half see the two scores. Each person shares out 100 points.

**Data.** The distance between each person's allocation and the reference one, defined before collection from known gain and cost.

**Threats to validity.** Fictional gaps have no boss and no history. Those who sign up may already like the subject. The reference allocation is a choice by the researcher and must be published beforehand. Register the analysis plan before collecting.

# lembrar
## What is firm and what is a bet
| Claim | Strength | Why |
|---|---|---|
| The gap count depends on the level of detail | High | Proved in this lesson |
| Adding up lists of people harmed overstates when they overlap | High | Proved; the case in the first pass is an example |
| The size of a gap is not its priority | High as an argument | A long debate in health economics, reported in [@baltussen2006] |
| The difference between correlated scores is noisy | High | Proved under independent errors; treated in [@edwards2001] |
| Capacity evaluations predict new crises poorly | Medium | Four studies across countries, all observational |
| Showing the gap improves practice a little | Medium to high, in health care | A review of randomised trials [@ivers2025]; in architecture, we found no equivalent |
| Architecture gap analysis improves decisions | Unknown | In this search we did not find a study comparing with and without |

The last row calls for honesty in the room. The architecture articles we read or consulted describe how to do the analysis [@diefenthaler2013; @postina2009]. None measures whether those who do it decide better than those who do not.

## Three open discussions
**Does there have to be a target?** One line of work starts from the target and comes down to the plan. Another starts from the next problem and lets the target take shape. In favour of the first: without a target, two teams mend in opposite directions. In favour of the second: a distant target ages before it is reached, and the model of the target's life shows what that costs. The two agree on a point that is rarely stated: the stretch that will be built now needs a firm target. The rest can stay as a sketch.

**Should the yardstick reward the depths or the quantity?** Counting closed gaps moves many people and forgets the worst cases. Giving weight to the square protects the worst and may paralyse, because they are the most expensive. There is no neutral measure. There is the duty to say which was used.

**Should the assessor be an insider?** Insiders know where the forgotten parts are. Outsiders have nothing to defend. The data of the federal programme come from self-assessment [@agenciappsi2025], and the hospital data compare two kinds of outside visitor, without a group that nobody visited [@lam2018]. The arrangement this lesson defends is modest: insiders list, and someone who did not build it checks a sample.

## Open questions and how to investigate them
- **How many omissions does a complete matrix find that an ordinary list does not?** Apply both to the same case, with teams drawn at random, and count parts without a destination. Threat: the second team hears about the first one's result.
- **How long does an architecture target last?** Gather dated versions of targets and measure the time to the first change that makes a piece of work useless. Threat: those who keep versions are more organised, and may change less.
- **Are gaps accepted in writing ever reviewed?** Follow those whose date has passed. Threat: the file shows what was signed, and not what was forgotten.

## What would make this lesson change its advice
A trial in which teams with a list ordered by size delivered more than teams with a list ordered by gain. Or a long series in which organisations with a target fixed for five years outdid those that revise. We looked and found neither. If you find one, the order of the sections in this lesson ought to change.

## Take this to Monday
1. Write the rule before the list.
2. Give every part of today a destination, including the ones nobody mentions.
3. Count people freed, and not the sum of the lists.
4. Ask how long the target will last.
5. Keep the gap you chose not to close, with a name and a date. It is the proof that there was a decision.
