# ideia
## The word “emergent” was borrowed, and part of it was left behind
The Agile Manifesto says that the best architectures emerge from self-organising teams. The sentence joins two ideas that science has learnt to keep apart.

The first is **emergence**. The philosopher George Henry Lewes used the term in 1875 for certain products of a chemical reaction in which the action of each part cannot be seen in the result [@dewolf2005, p. 2]. More than a century later, Tom De Wolf and Tom Holvoet, of the University of Leuven, gathered what several fields understand by the word. A system shows emergence when something **coherent** appears in the whole, coming from the interactions between the parts, and that something is new in relation to each part [@dewolf2005, p. 3]. A flock of birds is the usual example.

The second is **self-organisation**: a process in which the system gains and keeps structure without outside control [@dewolf2005, p. 7]. The authors insist that one can exist without the other.

Go back to the Manifesto's sentence with that distinction in hand. “Teams that organise themselves” is self-organisation. “Architectures that emerge” is emergence. The second does not come free with the first. A team may organise itself very well and produce, together with nine others equally well organised, a whole with no coherence at all. For there to be a flock, the birds have to **interact**: each adjusts its flight to that of its neighbours. De Wolf and Holvoet are direct on this point: parts that only work in parallel are not enough [@dewolf2005, p. 4].

::: definicao Three fates of a decision, in this lesson
**Intentional:** somebody chooses before use, listening to those who will be affected, and records it.

**Emergent:** the choice waits on purpose. There is an agreed signal that triggers it, and people who exchange information until it comes.

**Abandoned:** nobody chose, and nobody knows that they did not. The result appears all the same, only without coherence and without an owner.
:::

Most quarrels about “emergent or intentional” confuse the second with the third. Those who defend emergence describe the second. Those who attack it have usually lived through the third.

## Intention and result are two different questions
Management had the same discussion in the 1980s, about strategy. Henry Mintzberg and James Waters proposed treating **deliberate** and **emergent** strategy as the two ends of a continuum. Real strategies sit in between, and they named eight types found in research. One of them is the umbrella strategy; another, the process strategy; another, the imposed one [@mintzberg1985].

The use of this for people who design systems lies in separating two moments. What was **intended** is one thing. What **happened** is another. Crossing the two questions gives four cases. The grid belongs to this lesson and takes its inspiration from that vocabulary.

```svg alt="Grid with two columns and two rows. Intended and happened: intention fulfilled. Intended and did not happen: intention lost. Not intended and happened: pattern that emerged. Not intended and did not happen: still open" legenda="Read the row first and then the column. The usual conversation only sees green and yellow. The other two cells explain most of the shocks."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="152" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">it happened</text><text x="312" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">it did not</text><text x="24" y="98" font-size="15" text-anchor="middle" fill="#a9b7c6" transform="rotate(-90 24 98)">intended</text><text x="24" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6" transform="rotate(-90 24 218)">not intended</text><rect x="76" y="42" width="152" height="108" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="152" y="76" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">intention</text><text x="152" y="97" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">fulfilled</text><text x="152" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">as agreed</text><rect x="236" y="42" width="152" height="108" rx="9" fill="#3a1a20" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="312" y="76" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">intention</text><text x="312" y="97" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">lost</text><text x="312" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">only on paper</text><rect x="76" y="162" width="152" height="108" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="152" y="196" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">pattern that</text><text x="152" y="217" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">emerged</text><text x="152" y="248" font-size="15" text-anchor="middle" fill="#e6edf3">nobody chose it</text><rect x="236" y="162" width="152" height="108" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="3 5"/><text x="312" y="196" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">still</text><text x="312" y="217" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">open</text><text x="312" y="248" font-size="15" text-anchor="middle" fill="#e6edf3">needs a date</text></svg>
```

The most surprising corner is the one at the top right: **intention lost**. The library network decided the format of the copy number, wrote a page about it, and a year later three branches use another. The decision was intentional on paper. What exists is something else. Further on, a Brazilian case spanning a quarter of a century shows this corner on a national scale.

So “we decided early” describes only half the work. The other half is whatever keeps the decision in force.

## The quarrel was born of a curve somebody wanted to flatten
In 1992, Ward Cunningham described how his team built a system for managing securities portfolios. The product grew little by little from a working prototype, and mature parts were rewritten many times. He compared complete design done beforehand to payment up front and in full. Incremental growth would be like buying on credit: it helps, as long as the debt is soon repaid with a rewrite [@cunningham1992]. The text tends to be remembered only for the debt, the subject of [aula:divida]. It is also an early defence of letting design grow.

Extreme Programming took the idea to its limit. Martin Fowler, who was sympathetic to it, wrote in 2000, and revised in 2004, a text that both sides ought to read in full. He begins by admitting that evolutionary design, as most people practise it, is a disaster: a pile of decisions taken on the spur of the moment, each leaving the system stiffer [@fowler2004]. The argument against evolution was a curve: the later the change, the more it costs. If the curve is steep, evolving is impossible.

Extreme Programming's bet was to **flatten the curve**. Automated tests, continuous integration and refactoring make late change cheaper. Once change is cheap, deciding later becomes sensible. Fowler repeats what almost nobody repeated afterwards: those who exploit the flattened curve without the practices that flatten it get burned [@fowler2004]. The rule of not building what is not yet needed is only good **under that condition**.

In the same text he leaves a doubt that is still alive: can everything be added later? He names translation into other languages as a candidate exception, and acknowledges that there was very little data on the matter [@fowler2004].

When data did appear, it contradicted the curve itself. Tim Menzies and colleagues examined 171 projects from 2006 to 2014 and found no sign that resolving an issue in a later phase took consistently or substantially more effort than resolving it soon [@menzies2016, p. 1]. Every project followed the same disciplined process, created by the institution two of the authors work for [@menzies2016, p. 3], and what was measured was the repair of defects, which [aula:decisao] examines. The study knocks down “every delay costs more”. It does not measure the replacement of a choice that other areas have copied. What remains to be explained, then, is why some choices get dearer and others do not.

## What hardens a choice is who has come to lean on it
Why does the copy number go from 2 to 40 days while the button colour stays put? The clock is the same for both.

The most general answer we know of comes from developmental biology. William Wimsatt and Jeffrey Schank study structures that grow on top of one another, as an embryo does. Imagine a map of arrows: each part points to those that depend on it. The **generative entrenchment** of a part is the size of everything downstream of it, directly or indirectly [@wimsatt2004, p. 2]. The larger that number, the greater the chance that something breaks if the part changes, and the more the part tends to be conserved through evolution [@wimsatt2004, p. 3].

Three consequences are useful in a project.

1. **Time is not the cause.** An old choice that nothing depends on is still soft. A choice from yesterday, copied today by five systems, has already hardened.
2. **What comes first tends to harden more**, because other things have more time to lean on it. The authors treat this as a tendency, and mention exceptions studied in amphibians and sea urchins [@wimsatt2004, p. 4].
3. **The structure can be acted upon.** Separating into modules, duplicating or adding redundancy reduces dependence and, with it, entrenchment [@wimsatt2004, p. 4].

The step from embryos to systems is an analogy made by this lesson. It helps because it swaps a question nobody can answer (“how much will it cost in six months?”) for one that can be answered by looking (“who depends on this, and who depends on those who depend?”).

## Four confusions that cost meetings
**Emergent and evolutionary.** An account from the University of São Paulo about a web hosting company records the difference, attributed to Neal Ford. Relying on emergence for what will be hard to change is risky. That does not oblige anybody to build everything at the start: it is possible to decide early and **implement little by little** [@dediana2010, p. 4]. Deciding and building are separate acts.

**Postponing and omitting.** Those who postpone know what they are waiting for. Those who omit find out later. The test is to ask for the list of open decisions. If it does not exist, nobody is postponing anything.

**Emergent and reversible.** A decision taken today may be cheap to undo. One postponed for months may be born irreversible. They are different questions; the second belongs to [aula:reversivel].

**Emergent and undocumented.** A decision that waited deserves the same record as one that did not, plus one more line: what was learnt during the wait.

How much design to do in total before starting is the question of [aula:arqagil]. What counts as an architectural decision is in [aula:decisao]. This lesson deals with **when** each choice should be made, one by one, and with what happens to those nobody made.

# imagine
## The pipe, the hook and the empty conduit the story forgot
**Where it gets things right.** The pipe became expensive because the tiles came to lean on it. The hook stayed cheap because nothing leans on a hook. The image shows the right cause.

**Where it misleads.** It offers two options, now or later. Anyone who has had building work done knows a third: running an **empty conduit** inside the wall before the tiles go up. Nobody knows yet which wire will go there. The conduit costs next to nothing today and saves a great deal of breaking. A master's thesis at MIT measured this kind of solution in buildings, and the figures are in the “Line by line” part.

**What it hides.** The kitchen has one owner. She feels the price of each choice, and nobody in the flat next door suffers if the sink moves. In an organisation, whoever chooses is rarely the one who breaks the wall later. When somebody says “we will look at that further down the line”, ask: further down the line, **who** will look?

# preveja
## We count months, and ought to count dependents
Faced with the library's four choices, people commonly predict by technical appearance. Where data lives looks like a serious subject; the number stuck on the label looks like paperwork. Yet the number is the most expensive of the four.

The mistake has a recurring shape. We look at the **size** of the choice, which can be seen, and not at what lies downstream, which cannot. The copy number is a line of text. Downstream of it are the label, the kiosk, the late fees, the letter and the annual report.

One question corrects much of this: “if I change this on Friday, who rings me on Monday?”. Count the calls, including those from people you do not know.

## Does ignoring the difficulty help or hinder? The dispute has data
There is an intelligent defence of not thinking too much beforehand. The economist Albert Hirschman followed eleven development projects and described the **hiding hand**: if planners knew the difficulties, they would not start; since they do not know, they start, and creativity turns up to solve what comes. Ignorance would do good.

Bent Flyvbjerg and Cass Sunstein put the idea to the test with 2,062 large projects in 104 countries, almost all of them infrastructure [@flyvbjerg2016, p. 6]. If Hirschman were right in general, benefits ought to exceed the forecast by more than costs did. The opposite happened. In the subset of 327 projects with both figures, the actual cost was on average 1.53 times the forecast, and the benefit 0.89 [@flyvbjerg2016, p. 7]. The bad version of the hiding hand appeared about 3.5 times more often than the good one [@flyvbjerg2016, p. 8].

::: limite What this test measures and what it does not
The benefit was approximated by that of the first year of use, and the cost by construction. These are bridges, railways and dams, where almost nothing can be taken back. An application that is corrected every week lives in another world. The study knocks down “not planning usually works out” for large, irreversible works, which is the part of our list that is decided early. About the button colour it says nothing.
:::

## The fear of getting stuck can be wrong too
The opposite mistake exists: treating every choice as a pipe in the wall. The most repeated story is that of the QWERTY keyboard, said to have won by arriving first even though it was worse.

Tanjim Hossain and John Morgan took the story to the laboratory. Eighty students chose, in repeated rounds, between two platforms. In many of the matches, the worse one began alone in the market. In sixty matches, none ended up stuck on the worse one [@hossain2009, p. 2, 11]. They also recall that the very inferiority of QWERTY is disputed [@hossain2009, p. 2].

Does that mean nobody gets stuck? Notice what the laboratory removed from the scene. People changed platform at no cost, in groups of four, seeing the result of each round. No label had to be stuck on again. This lesson's reading is that the study separates two causes that tend to be mixed: **collective habit, on its own, holds little; what holds is whatever has been stored, copied and glued on.** It is one more reason to count dependents.

## Not deciding looks more innocent than it is
Why does an abandoned decision bother people so little while it is happening? Psychology has a candidate: **omission bias**, the tendency to judge harm that came from not acting less severely than the same harm coming from an action.

Siu Kit Yeung, Tijen Yay and Gilad Feldman gathered 21 samples in a preregistered meta-analysis. The average effect was moderate, 0.45 of a standard deviation, with a wide 95% interval, from 0.14 to 0.77. It was stronger when people judged morality and blame than when they chose. The tests for publication bias gave mixed answers, and there were signs that the role of the person acting matters [@yeung2022].

Bring that to the meeting. If Jandira chooses the number format and gets it wrong, the mistake carries her name. If nobody chooses and the branches diverge, it was “the situation”. Anyone thinking of their own career has a reason to prefer the second way out, even when the first would be better for the libraries. The application to architectural decisions is this lesson's own; the studies use other stories.

The antidote is to name the omission too. “Today we decide **not** to agree the format. Who signs?” The sentence usually produces a decision in ten minutes.

## “We are going to need that” is a forecast, and it often fails
Fowler does a sum worth keeping. Building something now for a future use has four costs: that of building it, if the use never comes; that of delaying something more useful; that of carrying the extra weight every day; and that of repairing it, if the use arrives in a different shape [@fowleryagni]. He cites a survey at Microsoft in which only a third of features improved the measure they were meant to improve [@fowleryagni]. We read that figure in his text, and not in the original study.

A caution: the argument is about **building** early. Deciding the format of a number early costs a conversation. “We are not going to need it” is excellent against a bookings module nobody asked for, and dreadful against the question “how are we going to identify each book?”, because that need has already arrived.

# rodar
## Waiting only pays while somebody is learning
The short rule says to wait when the choice does not get dearer. It does not say **until when**. A small model answers, and the result surprises those who associate waiting with prudence.

Let $p$ be the chance of being wrong if the decision is taken today, and $R$ the days to redo it if it goes wrong. While people wait, somebody is held up: $w$ days of work lost per day of waiting. And people learn: the chance of being wrong falls with time, at rate $\lambda$. Deciding on day $t$, the total bill is

$$ C(t) = p\,R\,e^{-\lambda t} + w\,t $$

The first term is the expected error, which falls. The second is the wait, which rises.

::: teorema The best day to decide
If $\lambda p R \le w$, the best day is today. If $\lambda p R > w$, the best day is
$$ t^{*} = \frac{1}{\lambda}\,\ln\frac{\lambda p R}{w}. $$
:::

::: demonstracao
The derivative is $C'(t) = -\lambda p R\, e^{-\lambda t} + w$. The second derivative, $\lambda^2 p R\, e^{-\lambda t}$, is positive; so $C'$ only increases. If $C'(0) = w - \lambda p R \ge 0$, the bill rises from the start, and the minimum is at $t = 0$. If $C'(0) < 0$, the bill falls, stops and then rises. The point at which it stops solves $e^{-\lambda t} = w/(\lambda p R)$, which gives the formula.
:::

Look at the condition. What decides whether waiting is worthwhile is not $pR$, the size of the possible error. It is $\lambda p R$, the error **times the speed of learning**. With $\lambda = 0$, nobody is finding anything out, and the best day is today, however great the doubt. **Uncertainty does not justify waiting. Learning does.**

```svg alt="Chart of cost by day of waiting for the shelf map. The expected error falls, waiting rises, and the total has its lowest point around day 22" legenda="The blue line falls because the team is learning. The red one rises because people are held up. The yellow one is the total: its bottom is wide, and missing the date by a week costs little."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M44 26V206H392" fill="none" stroke="#64748b" stroke-width="2"/><path d="M44.0 44.0L58.4 73.1L72.8 97.0L87.2 116.6L101.6 132.6L116.0 145.8L130.4 156.6L144.8 165.5L159.2 172.8L173.6 178.7L188.0 183.6L202.4 187.7L216.8 191.0L231.2 193.7L245.6 195.9L260.0 197.7L274.4 199.2L288.8 200.4L303.2 201.4L317.6 202.2L332.0 202.9L346.4 203.5L360.8 203.9L375.2 204.3L389.6 204.6" fill="none" stroke="#6aaeff" stroke-width="3" stroke-dasharray="8 5"/><path d="M44.0 206.0L58.4 202.2L72.8 198.4L87.2 194.7L101.6 190.9L116.0 187.1L130.4 183.3L144.8 179.5L159.2 175.8L173.6 172.0L188.0 168.2L202.4 164.4L216.8 160.6L231.2 156.9L245.6 153.1L260.0 149.3L274.4 145.5L288.8 141.7L303.2 138.0L317.6 134.2L332.0 130.4L346.4 126.6L360.8 122.8L375.2 119.1L389.6 115.3" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="2 5"/><path d="M44.0 44.0L58.4 69.3L72.8 89.4L87.2 105.2L101.6 117.5L116.0 126.9L130.4 133.9L144.8 139.0L159.2 142.5L173.6 144.7L188.0 145.8L202.4 146.1L216.8 145.6L231.2 144.5L245.6 143.0L260.0 141.0L274.4 138.7L288.8 136.2L303.2 133.4L317.6 130.4L332.0 127.3L346.4 124.1L360.8 120.8L375.2 117.4L389.6 113.9" fill="none" stroke="#facc15" stroke-width="4"/><path d="M202.4 146.07909579865589V206" stroke="#34d399" stroke-width="2"/><circle cx="202.4" cy="146.1" r="6" fill="#34d399"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M44.0 44.0L58.4 69.3L72.8 89.4L87.2 105.2L101.6 117.5L116.0 126.9L130.4 133.9L144.8 139.0L159.2 142.5L173.6 144.7L188.0 145.8L202.4 146.1L216.8 145.6L231.2 144.5L245.6 143.0L260.0 141.0L274.4 138.7L288.8 136.2L303.2 133.4L317.6 130.4L332.0 127.3L346.4 124.1L360.8 120.8L375.2 117.4L389.6 113.9"/></circle><text x="54" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">days of work</text><text x="390" y="106" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">total</text><text x="100" y="94" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">expected error</text><text x="390" y="164" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">waiting</text><text x="202.4" y="226" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">day 22</text><text x="390" y="226" font-size="15" text-anchor="end" fill="#a9b7c6">day of the decision</text><text x="44.0" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text></svg>
```

Apply the formula to the shelf map and to the copy number, both from this lesson's challenge. One figure is missing: in how many days the chance of being wrong halves. Call it the **half-life** of the error. The rate comes from it: $\lambda = \ln 2 / \text{half-life}$, and $\ln 2$ is about 0.693.

One sum in full, for the shelf map:

1. **The rate.** With a half-life of 7 days, $\lambda = 0.693 \div 7 = 0.099$ per day.
2. **What the first day of waiting gains.** The expected error is 0.5 × 12 = 6 days, and 0.099 × 6 = 0.594 of a day.
3. **What it loses.** Two days of people held up over a month come to about 0.07 per day. Since 0.594 is more than 0.07, waiting pays.
4. **Until when.** 0.594 ÷ 0.07 = 8.49. The natural logarithm of 8.49 is 2.14, and 2.14 ÷ 0.099 = 21.6. The best day is day 22.

| Case | $pR$, in days | Half-life, in days | $\lambda p R$ | $w$ | When to decide |
|---|---|---|---|---|---|
| Copy number | 4 | 7 | 0.396 | 0.50 | Today |
| Shelf map | 6 | 7 | 0.594 | 0.07 | Day 22 |
| Map, learning slowly | 6 | 90 | 0.046 | 0.07 | Today |
| Map, twice the hold-up | 6 | 7 | 0.594 | 0.14 | Day 15 |

Read each row by comparing the fourth column with the fifth. If what the first day gains is no more than what it loses, the answer is today. Work out the last row again in a spreadsheet or on a calculator: only the division changes, 0.594 ÷ 0.14.

The first map waits about three weeks. With slow learning, the answer changes to “today”: the doubt is the same, but waiting no longer buys information. Doubling the number of people held up brings the decision forward by a week.

::: limite What the model assumes
It assumes that the error is discovered and redone once, that learning goes at a constant pace and that redoing costs the same on any day. If, during the wait, other things come to lean on a provisional arrangement, $R$ grows and the date moves back. Where money is invested and prices fluctuate, the reasoning has a fuller version, real options, in [aula:opcoes]. The numbers are invented. The lesson that survives a change of numbers is the condition $\lambda p R > w$, and not the date.
:::

## Three questions the formula puts on the table
The meeting does not need the formula. It needs the three questions the formula forces people to ask.

1. **What will we know in a month that we do not know today?** If the answer is vague, $\lambda$ is zero. Decide.
2. **Who makes that discovery, and by doing what?** Learning does not happen by the passage of time. A visit to the desk, a trial with twenty books, a conversation with the most distant library: the wait needs work inside it.
3. **Who is held up in the meantime?** Ask the people, and not the schedule. Those who are held up have often already invented a way round without telling anybody.

There is a way to escape the trade between being wrong and waiting: raise $\lambda$. A two-day trial that brings what a month of waiting would bring changes the whole sum. That is why the best answer to “do we decide or do we wait?” is usually “what can we test by Thursday?”.

## Medicine tested a wait with a prescription
There is a field in which “decide now”, “wait with a signal” and “do not act” have been compared in randomised trials. Faced with a sore throat or a cough, the doctor may prescribe the antibiotic for immediate use, may not prescribe it, or may hand over the prescription with an instruction: only have it filled if there is no improvement after at least 48 hours.

The 2023 Cochrane review brought together 12 studies, with 3,968 people. Among those given it for immediate use, 93% took the medicine; among those given the delayed prescription, 30%. Complications did not differ, and satisfaction was similar: 91% and 86%. There was a price: sore throats and earaches improved a little more with immediate use [@spurling2023].

The conduct in the middle has the shape of the card this lesson proposes for a decision that waits: the alternative ready in hand, a time limit, a signal the person can recognise and somebody authorised to act when it appears.

And there is a surprise. The review concludes that not prescribing, with advice to return if the symptoms do not pass, uses even less antibiotic, 13% against 27%, with similar clinical outcomes. Satisfaction was slightly lower, 82% against 87%, a difference the authors treat as small [@spurling2023]. In both cases there was advice on when to act; what changed was whether the alternative was ready in hand. **Having everything prepared left people slightly more satisfied and led more of them to use what they did not need.** It is worth remembering that before spending weeks preparing an alternative that perhaps nobody will use. The trials did not test the absence of a signal; that it is indispensable is this lesson's argument.

The reading for project decisions belongs to this lesson. It does not say that waiting is better in architecture, and nothing here is health advice: that is a conversation with whoever looks after you.

## If each branch decides alone, coincidence is rare
The network's third option was to let everything emerge. What that produces when nobody talks can be worked out.

There are six libraries and, let us say, three reasonable formats for the copy number. If each one chooses at random, the chance that all six coincide is

$$ 3 \times \left(\tfrac{1}{3}\right)^{6} = \tfrac{1}{243} \approx 0.4\% $$

and the average number of formats in use is $3\,(1 - (2/3)^6) \approx 2.7$.

Somebody will say that libraries do not choose at random, since there is an obvious format. Suppose, then, that each one has an 80% chance of choosing the obvious one. The probability that all get it right together is $0.8^6 \approx 26\%$. With 95% in each branch, it rises to 74%. With thirteen teams and the same 95%, it goes back to 51%.

**Individual good sense does not produce collective agreement in large groups.** That is not a flaw in the people. It is multiplication. What changes the result is interaction, the same thing De Wolf and Holvoet ask for before speaking of emergence: seeing what the neighbour chose before choosing.

That is why emergence works well inside a team that talks every day and fails between teams that see each other once a month. The case of the thirteen teams is in the part about what goes wrong.

## Count what is downstream
The first pass asked the team to estimate days six months from now. Estimates like that are often far out. Counting dependents errs less, because it is a list that can be checked.

The table lists what leans on each of the network's choices and follows the dependencies to the end, as in the definition of generative entrenchment. The path is in brackets.

| Choice | Leans on it directly | Arrives by way of another | Direct | In all |
|---|---|---|---|---|
| Copy number | label, kiosk, late fees | letter and report (through late fees) | 3 | 5 |
| Personal data | register, late fees, report | mobile app (through the register) and letter (through late fees) | 3 | 5 |
| Late fee rule | letter | nothing | 1 | 1 |
| Button colour | nothing | nothing | 0 | 0 |

The report appears twice on the path from personal data: directly and through late fees. Count it once.

The copy number has three dependents in plain sight and five in all. The difference between the two numbers is the part meetings forget: the letter and the report depend on the copy number **by way of** the late fees.

```svg alt="Map of arrows: the copy number points to label, kiosk and late fees; late fees point to letter and report; the button colour points to nothing" legenda="Follow the arrows from each box at the top. There are five items downstream of the copy number. No arrow leaves the button colour."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><path d="M120 58L54 104" stroke="#a9b7c6" stroke-width="2.5"/><path d="M54 112l-6 -10h12z" fill="#a9b7c6"/><path d="M130 58L150 104" stroke="#a9b7c6" stroke-width="2.5"/><path d="M150 112l-6 -10h12z" fill="#a9b7c6"/><path d="M140 58L246 104" stroke="#a9b7c6" stroke-width="2.5"/><path d="M246 112l-6 -10h12z" fill="#a9b7c6"/><path d="M236 148L196 194" stroke="#a9b7c6" stroke-width="2.5"/><path d="M196 202l-6 -10h12z" fill="#a9b7c6"/><path d="M256 148L302 194" stroke="#a9b7c6" stroke-width="2.5"/><path d="M302 202l-6 -10h12z" fill="#a9b7c6"/><rect x="54" y="22" width="152" height="36" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="130.0" y="45" font-size="15" text-anchor="middle" fill="#e6edf3">copy number</text><rect x="244" y="22" width="144" height="36" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="316.0" y="45" font-size="15" text-anchor="middle" fill="#e6edf3">button colour</text><rect x="10" y="112" width="88" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="54.0" y="135" font-size="15" text-anchor="middle" fill="#e6edf3">label</text><rect x="110" y="112" width="80" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="150.0" y="135" font-size="15" text-anchor="middle" fill="#e6edf3">kiosk</text><rect x="202" y="112" width="92" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="248.0" y="135" font-size="15" text-anchor="middle" fill="#e6edf3">late fees</text><rect x="150" y="202" width="88" height="36" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="194.0" y="225" font-size="15" text-anchor="middle" fill="#e6edf3">letter</text><rect x="256" y="202" width="92" height="36" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="302.0" y="225" font-size="15" text-anchor="middle" fill="#e6edf3">report</text><text x="316" y="80" font-size="15" text-anchor="middle" fill="#a9b7c6">none downstream</text><text x="12" y="226" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">5 downstream</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M140 58L246 112L302 202"/></circle></svg>
```

Do it on paper. Write the choice in the middle, draw an arrow to each thing that stores or copies it, and repeat from each one. Fifteen minutes. Two marks deserve another colour: what leaves the organisation (a printed letter, a file sent to the council) and what involves people's data. Those are the dependents you cannot change on your own.

::: experimento Measure your own prediction
Choose five decisions in your system. Before drawing, write down how many dependents you imagine for each. Draw with two people from different areas. Compare. Keep the sheet and repeat in six months. With five decisions, the result proves nothing about teams in general; it shows which kinds of dependent **you** tend to forget.
:::

# linhas
## The last responsible moment has a definition, and hardly anyone uses it
Defenders of emergence like the phrase “decide at the last responsible moment”. It has become a licence to put things off. The oldest text we found with the definition is by Glenn Ballard, a researcher in lean construction, in 2000. He says he heard the expression at a workshop in London in 1998 and does not know its origin [@ballard2000, p. 6].

His definition is precise. The last responsible moment is the point at which **not deciding eliminates an alternative**. And, to know when it arrives, one must know how long each alternative takes to bring about. Ballard notes that this knowledge tends to be partial or missing [@ballard2000, p. 6]. He also suggests adding some slack, because lead times vary [@ballard2000, p. 7].

Put that into the case. The network opens on day 120. The numbers are invented, and the slack is 10 days.

| Alternative for marking the books | Days to be ready | Last day to choose |
|---|---|---|
| Radio label | 90 | 20 |
| Printed barcode | 45 | 65 |
| Handwritten number | 10 | 100 |

The sum is 120 minus the lead time minus 10. The result changes the way of speaking: **there is no single last moment for the decision; there is one for each alternative.** Whoever reaches day 30 saying “we are still assessing all three” has already lost the first and has not noticed. This reading, alternative by alternative, is this lesson's, drawn from his definition.

```svg alt="Timeline from day 0 to 120 with three bars: the radio label ends on day 20, the barcode on day 65 and the handwritten number on day 100" legenda="Each bar ends on the last day when that alternative can still be chosen. Anyone who waits until day 30 decides between two, not three."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="16" y="56" font-size="15" text-anchor="start" fill="#e6edf3">radio label</text><rect x="16" y="62" width="61" height="16" rx="4" fill="#fb8b8b"/><text x="388" y="56" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">until day 20</text><text x="16" y="112" font-size="15" text-anchor="start" fill="#e6edf3">printed barcode</text><rect x="16" y="118" width="198" height="16" rx="4" fill="#facc15"/><text x="388" y="112" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">until day 65</text><text x="16" y="168" font-size="15" text-anchor="start" fill="#e6edf3">handwritten number</text><rect x="16" y="174" width="305" height="16" rx="4" fill="#34d399"/><text x="388" y="168" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">until day 100</text><path d="M107.5 32v9" stroke="#e6edf3" stroke-width="3"/><path d="M107.5 60v22" stroke="#e6edf3" stroke-width="3"/><path d="M107.5 116v22" stroke="#e6edf3" stroke-width="3"/><path d="M107.5 172v30" stroke="#e6edf3" stroke-width="3"/><path d="M16 202H388" stroke="#64748b" stroke-width="2"/><path d="M382 196V208" stroke="#e6edf3" stroke-width="3"/><text x="115.5" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">day 30: two left</text><text x="16" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="388" y="224" font-size="15" text-anchor="end" fill="#a9b7c6">opens on 120</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M16 202H382"/></circle></svg>
```

A cheap habit follows. Every decision that waits carries beside it the live alternatives and the day on which each one dies. If the team cannot fill in the lead time column, it is in no position to postpone responsibly: the first task is to find those lead times out.

## Between deciding and waiting, it is possible to narrow
The same literature brings a third course. Instead of choosing a point, the team carries a **set** of possible solutions and narrows it as it learns. Researchers who studied Toyota gave this a name, set-based design, and Ballard summarises what they defend: map the space of alternatives, integrate by intersection and prove that something is feasible before committing [@ballard2000, p. 7-8].

He also tells the opposite story. In one building case, architecture, structure, fabrication and air conditioning kept swapping values for the holes in a beam. Each sent a closed number, the next one altered it, and the cycle only ended when the erection contractor had the beam made on its own initiative, and the group did not accept it. Nobody had told anyone else the **range** they could accept [@ballard2000, p. 4-5].

The text has a São Paulo chapter. A group of design firms in the city was about to try out, on supermarkets, the exchange of incomplete information: each stage would begin as soon as there was enough data. They expected to go from more than 90 days of design to 46, and from 12 coordination meetings to 4 [@ballard2000, p. 9]. These are **expectations**, written before the trial. The text does not give the result, and we did not find a later account in this search.

## Saying “it is provisional” tells people almost nothing
While a decision waits, other people need to work. What do you tell them?

Christian Terwiesch, Christoph Loch and Arnoud De Meyer studied the exchange of preliminary information at a German car maker and proposed separating two qualities [@terwiesch2002]. **Precision** says how exact the information is. **Stability** says how likely it is to change. According to the article's abstract, rework caused by preliminary information took up as much as half of engineering capacity.

The two are independent, and so four different notices are possible:

| | Will change little | May change a lot |
|---|---|---|
| **Exact** | “The number has 8 digits.” | “Today it is 8 digits; head office is still discussing it.” |
| **As a range** | “It will have between 6 and 10 digits, and that is firm.” | “Somewhere between 6 and 20, perhaps with letters.” |

The authors recommend working with ranges when there is no ambiguity in the work that follows and when waiting or keeping alternatives alive is cheap. They recommend sending a value and redoing later when stopping is expensive and redoing is cheap [@terwiesch2002].

At the library, the kiosk team can work with the firm range “between 6 and 10 digits”: it reserves space for ten. With the exact and unstable value, it builds for eight and builds again. **A firm range is often worth more to those who wait than an exact number that is going to change.** Saying only “it is provisional” leaves the person not knowing which of the four cells they are in.

## Translating the mismatch solves today and may set the defect in stone
The first pass's fix was to teach the system to accept `LIB-7` and `7`. The internet lived through that choice on a world scale, and the assessment has been written.

An old piece of advice about protocols said to be strict in what one sends and tolerant in what one receives. In 2023, the board that oversees the architecture of the internet published a revision, RFC 9413. It recognises that tolerance helped at the beginning, when getting the network running mattered more than perfecting the text [@rfc9413, section 2.1]. And it describes the price. The receiver starts accepting the variation. The sender is told nothing. The defect spreads, becomes a de facto standard, and whoever arrives later is obliged to imitate it [@rfc9413, section 4.1].

The document observes that there are **two stable points** [@rfc9413, section 4.2]. If almost everybody demands the right format, whoever arrives with the wrong one fails early and corrects it. If almost everybody tolerates, whoever arrives has to tolerate too. The middle does not last. That explains why “letting it emerge” may end so well or so badly with the same people: it depends on which side the group slid towards first.

The recommendation fits the library line by line. Tell whoever sent the odd format, instead of fixing it in silence. If the translation is unavoidable, write down the desired form and the plan for removing the patch [@rfc9413, section 5]. A translation with an end date is a decision that waits. A translation without one is the decision, taken by the kiosk.

## The empty conduit: paying little today so as not to break things later
Michael Keymer, in a master's thesis at MIT supervised by Sarah Slaughter, gathered 37 design solutions that leave a building ready to change and estimated the cost and saving of each [@keymer2000, p. 77-88]. It is the measured version of the conduit inside the wall.

The first result goes against a common fear. Preparing for change made the building dearer by 0.2% at the median. The average was 1.6%, and there was one case of 22.4% [@keymer2000, p. 82].

The second separates the good solutions from the expensive ones. For each, he divided what is saved in **one** change by the extra spent on construction. The spare empty conduit gave back 48 times its cost. The raised floor, 1.2 times. Five solutions fell below 1: they only pay for themselves after several changes, or never [@keymer2000, p. 86-87].

That gives a rule the number itself supplies. If the solution gives back $B$ times its cost in one change, and the chance of that change happening is $q$, preparing pays off on average when

$$ q \cdot B > 1, \quad \text{that is,} \quad q > \frac{1}{B}. $$

| Solution | $B$ | Minimum chance of the change happening |
|---|---|---|
| Spare empty conduit | 48 | 2.1% |
| Spare fibre lines | 13 | 7.7% |
| Surface raceway | 2.9 | 34% |
| Raised floor | 1.2 | 83% |

The right-hand column is this lesson's sum. It says that running the empty conduit is hardly ever a mistake, and that the raised floor is only justified by near certainty. In systems, empty conduits are things like a version field in an exchanged file, an identifier that carries no meaning, a single point through which every reading of the copy number passes. They cost hours. The raised floor is the configurable rules engine for late fees that nobody asked for.

::: limite Whose numbers these are
The 37 solutions were chosen because they were known and in use, not by drawing lots. The costs are estimates based on one building in Cambridge, Massachusetts, with no discounting over time, and assume that the change happens once throughout the building [@keymer2000, p. 62, 85]. The author notes that the structure, the slowest part, is the one that most limits the others [@keymer2000, p. 81]. The step to software is an analogy.
:::

The care that separates an empty conduit from excess fits in one sentence: the conduit **does nothing** until it is used. If what you left ready already needs maintenance, testing and explanation, it is a raised floor.

## When the law picks the moment
There are decisions nobody may leave to emerge, because a rule fixes the moment. Brazil's General Data Protection Law orders security measures to protect personal data and adds that they must be observed **from the design stage** of the product or service through to its delivery [@lgpd, art. 46, § 2]. In the network's table, where personal data lives is not on the early list only because it costs 30 days later. It is there because the law puts the question at the beginning. The sum of what it costs to change need not even be done.

Another law shows an intentional decision taken late, by an entire country. Since January 2023, the number of the CPF, the Brazilian taxpayer register, has been the single and sufficient number for identifying a person in public service databases [@lei14534, art. 1]. Before looking at the four choices, then, a team that serves the public sector asks: has any of them already been decided outside this room? What changes for data processing is in [aula:lgpd]; the legal reading of your case belongs to somebody qualified to give it.

## A 1997 veto separated what to decide from what to leave open
The best Brazilian example for this lesson sits in a veto message.

In April 1997, Congress passed a bill creating a single identity number for each person. The bill also fixed the **make-up** of the number: two letters for the state, three letters for the municipality and eight digits. The president signed the creation of the number into law and vetoed the make-up [@veto9454]. The reasons fit into two sentences, and could have come out of an architecture meeting. Technology and processes change fast, and whatever was written into law could not be adjusted. And fixing the digits ahead of time would prevent the use of **other identifiers the government already had** [@veto9454].

The decision was split in two. The principle, one number for each person, became intentional. The form was left to emerge. It was an empty conduit.

Twenty-six years later, the conduit was used. The 2023 law added a paragraph to the same article of 1997: for the single number, the CPF number is adopted [@lei9454, art. 1, § 2]. The CPF has eleven digits and no letters [@pinto2019, p. 35]. With the original make-up in force, that way out would have required undoing what the law had fixed.

It would be a happy ending were it not for the other half. The 1997 law gave 180 days for the regulations and 360 for implementation to start [@lei9454, art. 5]. Between the principle and the form, twenty-six years went by, and in that interval the health service created its own number, with the story that the next part tells.

The case teaches both sides at once. **Leaving the form open preserved the best alternative. Leaving it open without a signal that worked cost a generation.** A written deadline was not enough. The reading belongs to this lesson: the two texts show what was decided and when, and not why it took so long.

## The card for a decision that waits
The first pass asks for a list with the signal that triggers each decision. This is a filled-in model. It fits on half a page, and each field exists for a reason seen above.

| Field | Filled-in example |
|---|---|
| Open question | How do we work out the late fee? |
| Who is downstream | The reminder letter; nobody else, for now |
| Live alternatives and the last day of each | Flat fee (day 100); daily fee (day 100); no fee (day 110) |
| What we will learn, with whom, by when | Meeting of the six libraries, day 40; late return data from two branches, day 30 |
| Signal that triggers it | The minutes of the meeting, or day 90, whichever comes first |
| What holds in the meantime | No fees. This is firm until day 90 |
| Empty conduit left in place | The amount lives in a setting, read in one place only |
| Who looks after it | Jandira, branch coordination |

Two fields make the difference between emerging and abandoning. **What holds in the meantime** stops each branch from inventing its own provisional rule. The **backstop date**, tucked inside the signal, guarantees that the decision happens even if the meeting is cancelled. People and numbers are fictional.

## The network's whole list, on one page
Applied to the network's choices, the questions in this part give a table that fits on the wall. The last two rows turned up during the conversation, and that is common: counting dependents brings out decisions nobody had listed.

| Choice | Downstream | Does a rule fix the moment? | What is learnt by waiting | Course |
|---|---|---|---|---|
| Copy number | 5, one of them on paper | no | almost nothing | decide today, with all six branches |
| Where personal data lives | 5, people's data | yes, from the design stage | nothing that changes the duty | decide today |
| Late fee rule | 1 | no | where the libraries stand | wait, with a card |
| Button colour | 0 | no | what users like | whoever makes the screen chooses |
| Kiosk brand | 0 now, many after purchase | public purchasing has its own rules | performance in two branches | wait, with a last day per supplier |
| What to do with no connection | everything recorded at the desk | no | how each branch copes today | test this week |

The kiosk row shows a frequent situation: today nothing depends on the brand, and the day after the purchase everything does. The cost does not grow little by little; it jumps. For choices like that, the question “how much will it cost in six months?” misleads, and the question “**what event changes the price?**” hits the mark. Signing, printing, publishing, migrating and teaching are the most common jumps.

The last row is the one the case of the Brazilian health card teaches us not to forget. It is not a choice between handsome alternatives. It is the condition for the others to hold in the most difficult place.

# quebre
## Does architecture really emerge? It depends, and the list of “it depends” is long
Lianping Chen and Muhammad Ali Babar took the question to 102 people with experience of agile and of architecture. The claim under test was the strongest one: refactoring little by little, always, would bring about a satisfactory architecture. The result, according to the abstract, is that this depends on the context, and they list twenty factors that help or hinder [@chenbabar2014]. It is a study of perception: it shows what practitioners report, and does not measure architectures.

Believers in emergence tend to rest it on tests written before the software itself, which would “make the good design appear”. Here too the evidence is less generous than the reputation.

| Work | What it gathered | What it says about design |
|---|---|---|
| Mäkinen and Münch (2014) | 19 publications with data | Fewer defects; cohesion and coupling hardly change, and complexity may fall a little [@makinen2014, p. 13] |
| Ghafari and others (2020) | reviews and primary studies from a decade | Contradictory results; five kinds of difference between the studies explain why [@ghafari2020, p. 1] |
| Aniche and Gerosa (2015) | 25 people from 6 Brazilian companies | The practice does not drive design on its own; it gives room to think, occasions to refactor and quick feedback [@aniche2015] |

The third work, done in Brazil, is the one that best explains the other two. The test does not design. It **alerts** whoever designs. With nobody paying attention to the alert, nothing emerges. Fowler said the same in another way: evolutionary design needs a will that makes it converge, and that will lives in people [@fowler2004].

## The projects that evolved best invested more in architecture
If “emerging” and “planning” were opposites, those who release early would invest little in architecture. Alan MacCormack and colleagues looked at 29 projects from 17 companies making software for the internet, at the end of the 1990s. A panel of 14 experts scored the quality of the products.

Two things went along with high quality. One was putting a version with few features into customers' hands early: this single factor accompanied more than a third of the variation in quality. The other was a **high investment in architecture** [@maccormack2001]. The two together, in the same good projects.

The authors' explanation dissolves the paradox. To change late, the product has to be modular and accept additions, and that demands explicit choices at the start. **Intentional architecture is what allows the rest to be emergent.** The team behind Microsoft's browser said that the best thing about version 3 was having divided the product into components at the outset; from then on, the design of the external parts was only frozen a week before release [@maccormack2001].

::: limite Twenty-nine projects from a world that has gone
It is an association, in a small sample, from one industry and one period. Better teams may invest in architecture **and** release early because they are better. The investment was reported by the companies. The study does not say how much is enough.
:::

## Thirteen organised teams and no whole
An account published by researchers at the University of São Paulo shows emergence stopping at the edge of the team. The company was Locaweb, a web host, with about a hundred people developing software. After adopting agile, the teams improved a great deal on the inside. Each looked after its own system from beginning to end.

The whole still had no owner. The systems talked to each other, and there was no agreement about how. One team adopted a web standard; another created its own protocol. Whoever needed to talk to both implemented both [@dediana2010, p. 3]. The text sums it up in a sentence that holds for any network: the simplest solution for one team often imposed complexity on the others [@dediana2010, p. 3]. With thirteen teams, informal conversation no longer reached everybody.

The answer was not a return to the complete plan. A group made up of people from the teams themselves began to agree **only the borders**: what should be done, without saying how. What each system was like inside stayed with each team [@dediana2010, p. 4, 6]. How that group organised itself is the subject of the next lesson, [aula:arqpapeis].

Read it with the right filter. The first author led the group he describes, the account covers less than a year, and there is no before-and-after measurement [@dediana2010, p. 3, 10]. It documents the problem well. On the size of the gain, we only have the opinion of the person who ran it.

## Deciding early did not hold Brazil's health card number in place
This lesson's central case has a number, many branches and a decision taken at the right time. Even so, it went wrong for years.

The National Health Card of the SUS, Brazil's public health system, had been planned since 1996 and began as a pilot in 1999, in 44 municipalities [@cunha2002, p. 870-871]. Rosani Evangelista da Cunha, of the Ministry of Health, listed in 2002 the questions that guided the main decisions. The first was how to identify each person **uniquely**. The answer was written down too: a national number, linked to the municipality of residence, printed on the card [@cunha2002, p. 871]. It was textbook intentional architecture.

Seventeen years later, Eviston Borges Pinto examined the database in a specialisation dissertation at the Federal University of Minas Gerais. In February 2019 there were 299.5 million records. Leaving out deaths, there were 78.4 million more than the estimated population of the country, about 26% of the database [@pinto2019, p. 35-36].

What happened between the decision and the database? The first versions of the registration system worked in a decentralised way and offline. A person seen in another town was registered again, because the clinic had no way of knowing that they already existed [@pinto2019, p. 17]. The single number depended on a lookup that the system could not make. **The decision was right on paper, and the mechanism that would make it hold did not exist at the desk.** It is the corner of intention lost.

```svg alt="Bars in millions. Population in 2018: 208. Records of living people in 2019: 287. Records in July 2025: 340. In September 2025: 287. Target for April 2026: 229" legenda="Compare each bar with the blue line, which is the 2018 population. The counts come from different sources and criteria: read the order of magnitude."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="388" y="22" font-size="15" text-anchor="end" fill="#a9b7c6">million</text><text x="12" y="40" font-size="15" text-anchor="start" fill="#e6edf3">population, 2018</text><rect x="12" y="48" width="204" height="16" rx="4" fill="#6aaeff"/><text x="223.84" y="62" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">208</text><text x="12" y="86" font-size="15" text-anchor="start" fill="#e6edf3">records of the living, 2019</text><rect x="12" y="94" width="281" height="16" rx="4" fill="#fb8b8b"/><text x="301.26" y="108" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">287</text><text x="12" y="132" font-size="15" text-anchor="start" fill="#e6edf3">records, July 2025</text><rect x="12" y="140" width="333" height="16" rx="4" fill="#fb8b8b"/><text x="353.2" y="154" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">340</text><text x="12" y="178" font-size="15" text-anchor="start" fill="#e6edf3">records, September 2025</text><rect x="12" y="186" width="281" height="16" rx="4" fill="#facc15"/><text x="301.26" y="200" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">287</text><text x="12" y="224" font-size="15" text-anchor="start" fill="#e6edf3">target, April 2026</text><rect x="12" y="232" width="224" height="16" rx="4" fill="#0f1419" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><text x="244.42" y="246" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">229</text><path d="M216 44V252" stroke="#6aaeff" stroke-width="1.5" stroke-dasharray="4 5"/></svg>
```

The next part of the story is about fixing things later. Around 2014, a new version brought in a specialised tool for merging duplicate records. The dissertation concludes two things at once. The disorderly growth stopped. And the old stock stayed: the tool, as configured, could not deal with the records created by the earlier versions [@pinto2019, p. 38]. The duplicates seem to be concentrated among those with no CPF; the author presents this as an inference [@pinto2019, p. 37].

In September 2025, the Ministry of Health announced the CPF as the user's identifier. The database had 340 million records in July and fell to 286.8 million; the forecast was to deactivate 111 million by April 2026 [@agenciagov2025], coming close to the 228.9 million active CPFs [@conasems2025]. The deadline for adapting the systems ran until December 2026 [@agenciagov2025]. We did not find, in this search, a published account of the outcome.

Four lessons, and the last one tends to be forgotten.

1. **An intentional decision has two parts**: the rule and whatever makes it hold in the weakest place in the network. Ask how it works with no internet, on a Friday, with a queue.
2. **Fixing the way in is different from fixing the stock.** They are two projects, with different prices.
3. **The cost lands outside the system.** A duplicate record is a vaccination history split in two. The person being cared for is the one who finds out.
4. **The new identifier excludes people too.** Foreign nationals, Indigenous people and riverside communities without a CPF are still identified by the health register, and there is a temporary record for anyone seen without the number, as in emergencies [@agenciagov2025]. A single identifier that everybody has except some people needs to say, on the same day, what happens to those people.

::: limite What the sources do not allow us to claim
The 2002 text is by somebody from the Ministry itself, and the 2025 figures come from official communication. The difference between records and population **estimates** duplicates; it does not count them one by one. And we do not know how much of the problem would have come about even with a perfect connection, because lost documents and names spelt in two ways also create duplicates.
:::

## Doing it before or fixing it later: a neighbourhood answers
What does it cost to arrive late with the foundations? In software there are hardly ever two equal systems of which one received the foundations before and the other after. In cities, something close to that existed.

In the 1970s and 1980s, Tanzania and the World Bank laid streets and water mains in 24 neighbourhoods. In 12, the infrastructure came first, on empty land, and people built their own houses afterwards. In the other 12, it came later, in neighbourhoods that already existed. The direct cost per square metre, in the first round, was almost the same: 2.20 and 2.37 dollars [@michaels2021, p. 6].

Guy Michaels and colleagues went to see the result more than thirty years later. The neighbourhoods that received the foundations **first** had larger houses, a more regular layout and better access to roads and water than nearby areas that had also been empty at the start. Those that received them **later** looked like their untreated neighbours, and were at times worse; the infrastructure had probably deteriorated [@michaels2021, p. 3-4]. In the first group, the estimated gain in land value, in Dar es Salaam, was at least 75 dollars per square metre, against a cost of at most 13 [@michaels2021, p. 4].

In São Paulo, the question was asked from the side of the bill. Alex Abiko and colleagues, of the University of São Paulo, compared the cost of upgrading favelas that were already occupied, in the Guarapiranga programme, with that of laying networks in a formal subdivision. Bringing the infrastructure later cost **two to three times** more per family [@abiko2007, section 5.2]. And it varied a great deal: from about 7,000 to 46,000 reais per family, depending on the place [@abiko2007, section 5.2]. Those who arrive later pay more and also know less about how much they will pay. The authors warn that the sums do not cover exactly the same things, because upgrading a favela includes rehousing people and shoring up hillsides. The reasonable conclusion is not that the families should have waited for the council: they needed somewhere to live.

The most useful detail lies in the division of labour. The government did not build the houses. It set out streets, plots and water, and stopped. **Little that was intentional, in the right place, and much that was emergent around it.** The authors' explanation is that good foundations encourage each family to invest, and that investment helps to keep the foundations in good order.

::: limite Three brakes before putting this into a presentation
**Cause.** The comparison for the new neighbourhoods uses nearby areas that were also empty, and is careful. The one for neighbourhoods already occupied is descriptive, and the authors themselves ask for caution [@michaels2021, p. 4].

**Who was left out.** The programme gave preference to poor people, though not to the poorest, and over time residents with more schooling moved in [@michaels2021, p. 4, 8]. Good foundations also raise prices and push people out.

**Distance.** A neighbourhood is not a system. What carries over is the question about the order, and not the number.
:::

## Sometimes the real decision happens before the meeting
There is a fifth case that the grid of intention and result does not show: the decision that has already been taken, with everybody pretending it is open.

Chantal Cantarelli and colleagues studied two large Dutch railways. In one of them, the freight line between the port of Rotterdam and Germany, Parliament approved the project in 1994 [@cantarelli2010, p. 10]. Yet the line had entered the plans in 1990 as **the** solution, was the subject of an agreement with the neighbouring country and was never seriously compared with other ways out, such as expanding river transport [@cantarelli2010, p. 10-11]. The authors separate the **formal** decision to build from the **real** one, taken well before, with costs still poorly known. They give four signs that this is happening: attachment to what has already been spent, a need to justify oneself, commitment that only grows, and alternatives that close [@cantarelli2010, p. 8]. These are two cases chosen for being large and well documented; they show how the locking happens, and not how often.

The miniature version exists in every project. The minutes say “assess the supplier by day 60”. On day 12, somebody connected the system to the supplier for a demonstration; by day 30, three screens depended on it. The decision emerged, and the meeting on day 60 is theatre.

Two defences. Count what is downstream **of the provisional option**, and not only of the final one: it hardens in the same way. And ask aloud, at the first meeting, “if we chose the other one today, what would we have to undo?”. If the answer is already long, the time to decide was earlier.

## What grows when nobody is looking
An abandoned decision does not stand still. Antonio Martini, Jan Bosch and Michel Chaudron followed seven units of five large companies to understand how the distance between the desired architecture and the real one builds up. Part of it grows all the time, for reasons nobody fully controls: the business changes, teams work in parallel, technology ages [@martini2015, p. 245-246]. The companies acted when the crisis arrived, with everything stopped for a major overhaul. The study suggests that partial, frequent overhauls put off the crisis; removing everything is not realistic [@martini2015, p. 246-247]. The curves in the article are drawings of what people reported, and not measurements, as the authors point out.

João Arthur Brunet Monteiro measured. In the doctoral thesis he defended at the Federal University of Campina Grande, he took a snapshot every two weeks, for nine months, of four open-source projects, and counted violations of the documented architectural rules [@monteiro2014, p. 32-34]. There were cleaning periods, nearly always concentrated. Even so, the balance tended to grow when it was not faced [@monteiro2014, p. 36-38]. And what was fixed came back: among corrected violations, 11% to 23% reappeared in three of the projects. In the fourth it was 94%, because of a change undone in the middle of the period [@monteiro2014, p. 43].

Together, the two works describe what “letting it emerge” produces without care: neither immediate chaos nor good shape. A small, constant balance that only shows once it is large. A rule that checks itself with every change is the subject of [aula:fitness].

## Now architecture can emerge in forty seconds
Assistants that write code have changed the speed of the problem. Phongsakon Mark Konrad and colleagues, of the University of Southern Denmark, asked an agent for three versions of the same chat service, changing only the wording of the request. The first came out with 141 lines and 2 files. The third, with 827 lines, 6 files and a database nobody had asked for by name [@konrad2026, p. 2-3].

The authors present the case as an illustration, and not as an experiment, and the work is a position paper. The observation matters all the same: structure, database and form of integration were chosen in a single gesture, in seconds, with no record. It is the abandoned decision on an industrial scale.

The remedy uses what this lesson has already put together. Before asking the tool to build, write the intentional choices into the request: the format of the identifier, where personal data lives, what may not be created without asking. Then ask for the list of what the agent decided alone and count what is downstream of each item. Whatever has dependents goes to the table. The rest may emerge.

## Counting dependents misleads too, in four ways
This lesson's method has holes of its own, and it is as well to know them before somebody uses them against you.

**The invisible dependent.** Only what is seen gets counted. The spreadsheet somebody put together for the board's report appears in no drawing. Look for who **would complain**, and not only for what is connected.

**Everyone counts as one.** In the count, the reminder letter and the accessibility report weigh the same. A single dependent may be a person who loses a service. Before comparing numbers, ask whether any of the items changes somebody's life; that one does not go into the sum, it goes to the front.

**The count becomes a target.** If decisions with more than five dependents require a long meeting, they will begin to have four. Use the number to start the conversation, and not to be excused from it.

**The drawing ages.** A choice with zero dependents in March may have twelve in June. The count holds on the date it was made. Do it again after one of the jumps: signing, printing, publishing, migrating, teaching.

There is also a deeper objection. Entrenchment is not always bad. What many people use is often there because it works, and the difficulty of changing it protects people from reforms on a whim. Wimsatt and Schank describe the mechanism without calling it a defect: it is how evolution conserves what holds up the rest [@wimsatt2004, p. 3]. Counting dependents says what it costs to change. It does not say that things should be kept from putting down roots.

## “Emergent” is also a way of owning up to nothing
Both words have a political use, and whoever coordinates needs to hear both.

“It will emerge” may mean “I do not want to put my name to this”. The decision vanishes from the minutes and reappears as a fact, taken by the person who had least power to refuse it: the one on call who needed a format at three in the morning. When it goes wrong, the blame is theirs.

“This is intentional” may mean “I have already decided for you”. A choice that was not even getting dearer takes on a technical air. The smaller libraries discover the late fee rule ready-made, with the argument that architecture has to be settled early.

A Brazilian study suggests that the gap between the two is common. Researchers at the Pontifical Catholic University of Paraná interviewed 14 architecture professionals at a financial institution that works with agile at scale. They found very different practices and no formal process for looking after architectural debt [@silveira2025]. We read the abstract. These are perceptions from a single institution, and from a single role.

The question that protects both sides is the same: “**who loses if this choice is wrong, and was that person heard?**”. It works against those who postpone so as not to answer and against those who decide so as not to ask.

::: debate So who is right?
**In favour of emergence:** little is known at the start; forecasts of use fail; what was not built does not have to be maintained; and the practices that make change cheaper exist.

**In favour of intention:** groups that do not talk do not converge; foundations that arrive late yield less; what was copied outside does not come back; and at times the law fixes the moment.

**Where each is right:** inside a team that talks every day, with few dependents, emergence wins. Between teams, with stored data, outsiders or a rule in the middle, intention wins. The mistake on both sides is to choose **one** mode for the whole system. The unit is the decision, one by one.
:::

## Four dates in the life of a decision nobody wanted to sign
A fictional cold storage company keeps fish, ice cream and livestock vaccine. Each pallet carries a label with the batch code. Follow the story by the calendar.

**4 May.** Two large customers ask for different code formats. Duílio, the commercial director, has already said yes to both. Saulo, the principal architect, sees the clash and writes in the minutes: “the batch format will emerge from use”. He has a handsome argument about learning before deciding. He also has a reason he did not write down: choosing one format means contradicting Duílio in front of the board.

**19 May, 2.40 a.m.** Sixty pallets arrive with no code the system will accept. Wanda, the night supervisor, rings two numbers and nobody answers. Fish does not wait on the dock. She adds “-B” to the end of the code and sends them in. It works.

**30 June.** There are 4,100 pallets with “-B”. Billing reads the hyphen as an error, and three customers are charged twice.

**2 July.** At the meeting, somebody asks who authorised the “-B”. They look at the night rota.

Wanda took the decision that four better-paid people had avoided. She could not put it off, and so hers is the only name in the story. That is the detail to keep: **the choice the minutes call emergent travels downwards until it meets someone who cannot wait.**

Nobody there wished Wanda ill. Duílio was fighting to keep a contract that pays for two warehouses, and never knew that “each with their own code” had a cost. The operations director, Graça, read “will emerge” and assumed there was a plan. Saulo meant to talk to Duílio the following week, and the following week brought another fire.

Mary Steffel, Elanor Williams and Jaclyn Perrmann-Graham studied the act of passing a choice along. In a series of experiments, people delegated more when the choice affected somebody else, and above all when every option was poor. Avoiding blame explained part of it. The other part was not wanting to feel responsible for someone's bad outcome, even with nobody knowing whose choice it was [@steffel2016]. An option that is bad for one of the customers is exactly what lay on Saulo's desk.

The study also goes against our story. The participants avoided passing the decision to those **below** them, because the blame would come back. Saulo did not delegate to Wanda, and would swear so in all sincerity. He delegated to nobody, and the night shift did the rest. Omission reaches the people whom delegation would spare. That comparison is this lesson's. Of the study, we read the press release from the first author's university, and not the article, which did not open; the situations were imagined ones, such as booking a hotel.

**What Saulo could have done on 4 May.** Decide himself and announce it: settled in a day, and he then discovers that he had no mandate to overrule sales. Take the clash to the two directors, with a date: it exposes Duílio, costs a relationship that took years, and the decision may be slow. Declare the wait, with a rule for the small hours: nobody loses face, and what remains is a stopgap that puts down roots.

**What he did on 2 July.** He spoke before the question reached Wanda. “The '-B' was the right answer to a question I left open in May. I knew about the clash between the two formats and wrote 'will emerge' so as not to bring the matter to this table. The mistake is mine, and so is the repair.” Then he asked Graça and Duílio, the two of them together, for a decision by Friday: one internal company code, with each customer's code in a field beside it.

It cost him. Duílio heard in public what he should have heard in May, in private, and spent a month replying to Saulo by email with others copied in. Relabelling the 4,100 pallets took nine nights. And one of the customers, who had the promise in writing, was given a discount.

**One step up.** A principal has a test for her own “let's wait”: if the missing conversation were a pleasant one, would I have had it already? If the answer is yes, this is not architecture, it is fear, and fear calls for help, and not for a principle. A director in Graça's place goes deeper. Two incompatible yeses left the company because Duílio's commission counts signed contracts, and nobody obliges him to ask operations. Was I the one who approved that formula? Then the “-B” carries my signature too.

::: exercicio Find the subject of the sentence
Look in your project's minutes for a sentence about a choice with nobody in it: “will emerge”, “to be defined”, “we'll see later”. Rewrite it with who decides, by when, what applies meanwhile and **who will run into it first, and at what time of day**. Add one line you would not put in the minutes: the reason why nobody had written it like that.
:::
::: solucao
An example: “Graça and Duílio choose the batch format by 11 May. Until then, customer A's code applies to everyone, and customer B gets a temporary number from the list on the dock. The first to run into this is the night shift, at 2 a.m.; the number to ring is Saulo's.” And the line kept out of the minutes: “nobody wanted to tell sales that the two yeses do not fit together”.

**Marking, from 0 to 5.** Gives a name with authority, and not “the team” (1). Has a date (1). Has a temporary rule that the person at the sharp end can apply alone (1). Names who runs into it first, and gives them someone to ring (1). The private line is honest and does not turn into an accusation (1).
:::

# agora
## Exercises, from recognition to decision

::: exercicio 1. Three fates
Classify each situation as intentional, emergent or abandoned, and say what it would take to change class. (a) The choir agreed that the solo voice will be chosen after the third rehearsal, by vote. (b) Each health centre stores the date in one format, and nobody knows since when. (c) The co-operative settled a product code with its five branches before opening the online shop.
:::

::: solucao
(a) Emergent: there is a signal (the third rehearsal), a way of deciding and learning in between. (b) Abandoned: there is a result, with no choice and no owner. To become emergent it needs the list of alternatives, somebody to look after it, a signal and a rule that holds in the meantime. (c) Intentional: a choice made before use, with those who will be affected. What is missing is to check that it **works** in every branch, so that it does not become intention lost.
:::

::: exercicio 2. The day each alternative dies
A science fair opens on day 60. The invitation may be in braille and ink (30 days to be ready), printed only (12 days) or by message (2 days). The agreed slack is 5 days. On day 28, the committee says it is “still looking at the three options”. What has it lost, and since when?
:::

::: solucao
Last days: 60 − 30 − 5 = 25; 60 − 12 − 5 = 43; 60 − 2 − 5 = 53. On day 28, the braille invitation has already gone, three days ago. Nobody decided to exclude people who read braille, and the calendar decided. The alternative that serves the fewest people is often the one with the longest lead time. That is why it should be looked at first.
:::

::: exercicio 3. Wait or decide
A team estimates a 40% chance of choosing the wrong map, 20 days to redo it and 0.5 days of work held up per day of waiting. With the visits already booked, the chance of being wrong halves every 10 days. What is the best day? What changes if the visits are cancelled?
:::

::: solucao
$\lambda = \ln 2/10 \approx 0.0693$. So $\lambda p R = 0.0693 \times 0.4 \times 20 \approx 0.555$, greater than 0.5. The best day is $t^* = \ln(0.555/0.5)/0.0693 \approx 1.5$. In practice, wait only for the first visit. With no visits, $\lambda = 0$ and the best day is today.

Notice how sensitive the answer is: the wait pays for itself by very little. When $\lambda p R$ and $w$ are close, do not fight over the date. Decide, and watch for the sign of an error.
:::

::: exercicio 4. Empty conduit or raised floor?
A school is building an enrolment system. There are two proposals for being prepared. A: store the language of the message in a field, today always “Portuguese”; it costs 2 hours and would save 60 if a second language comes. B: build an editor for discount rules; it costs 200 hours and would save 90 with each change of rule. Management thinks there is a 15% chance of a second language, and the rules have changed once in six years. What should be done?
:::

::: solucao
In A, $B = 60/2 = 30$, and the minimum chance is 1/30, about 3.3%. At 15%, it pays off. In B, $B = 90/200 = 0.45$: at least three changes would be needed to pay for it, which would take nearly eighteen years at the past rate, without counting maintenance of the editor. Do A, turn down B, and leave the discount rule written in one place in the system. Management's word on the 15% is a guess; the decision holds down to nearly 3%, and so the guess may be rough.
:::

::: exercicio 5. A short proof
Show that, if two alternatives have the same cost of error and the same wait, the one with faster learning never has a greater total cost, whatever day is chosen. Then say whether it should always be decided sooner.
:::

::: solucao
Let $\lambda_1 < \lambda_2$. For every $t \ge 0$, $e^{-\lambda_2 t} \le e^{-\lambda_1 t}$, and so $C_2(t) \le C_1(t)$. In particular, the minimum of $C_2$ does not exceed the minimum of $C_1$.

The best day, however, does not always move in the same direction. With $pR = 6$ and $w = 0.07$: for a half-life of 90 days, the best date is today; for 7 days, it is day 22; for 1 day, $\lambda = 0.693$ and $t^* = \ln(59.4)/0.693 \approx 5.9$. Learning too slowly says decide now. Learning at a middling pace says wait. Learning very fast says wait a little.
:::

## A qualifying question: nine nurseries and one enrolment
::: exercicio 6. The single register
A fictional association brings together nine community nurseries. Today each has its own waiting list, on paper or in a spreadsheet. The council is going to pay for a single register and requires it to open in 150 days. The facts:

- A supplier assures them that the child's identifier “can be left for later, the system generates a code”. It estimates 5 days to change that in six months.
- The coordinator of the most distant nursery says that, in hers, 12 in every 100 children still have no CPF, many of them from families recently arrived from other countries. The average across the nine is 3 in 100.
- Allergy records exist in three formats. One cook says she has already rung another nursery to make sense of a form.
- The queue rule is disputed. Three nurseries give priority to those who live nearby; four, to families in which every adult works; two could not explain. The council says that “the rule can emerge from use”.
- The messaging application the supplier prefers takes 100 days to contract. The alternative, phone calls and paper, takes 10.

Write, in up to two pages: (1) what to decide now, what to leave waiting and with what signal; (2) what to do with the 5-day estimate; (3) the answer to the council's sentence; (4) what may go wrong even if everything is decided at the right time.
:::

::: solucao One defensible answer, with comments
**(1) Now, now, with a date and with a date.** *Identifier:* decide now. A code of the register's own, with no meaning, and the CPF as a piece of data that may be missing. The CPF as the only key would leave out 12 in every 100 children at one nursery. *Allergies:* decide now on the minimum set of fields, with the cooks and a health professional; the risk here is a child's safety, and no sum in days represents it. *Queue:* wait, with a date. The nine nurseries simulate the three rules with the current lists and decide by day 60, with the decision minuted. *Messages:* with 10 days of slack, the last day for the application is 150 − 100 − 10 = 40. Until then, a trial with one nursery. If there is no answer by day 40, open with calls and paper, and the application comes in later.

**(2) The estimate.** Five days is the cost of changing **the program**. Ask for the list of what will be downstream in six months: printed forms, files at the council, the nurseries' notebooks. The supplier did not lie; it counted only what belongs to it. It is worth asking in writing who pays for the rest.

**(3) The council.** A queue rule decides who is left without a place. If it “emerges from use”, the person who creates it will be the one answering the phone, with no mandate and with the family on the line. The queue may be decided **after learning**, and may not be decided by omission. It is also wise to ask the council's legal department which criteria the rules already fix.

**(4) What may still fail.** The most distant nursery may lose its connection and register children again, as with the health card. The test is to run a whole day offline and merge afterwards. And the chosen rule may be good on average and bad for recently arrived families; ask for the result of the simulation separately for each nursery.

**Another answer that stands up:** open the register with enrolment and allergies only, keeping the nine queues for another half-year. It costs a smaller promise to the council and buys learning about the most disputed rule. It is preferable if the simulation by day 60 does not fit into the nurseries' routine.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| When to decide | “Everything now” or “everything later” | Separates the five choices | Works out day 40 and says what holds if nobody decides |
| Estimate | Accepts or discounts the 5 days | Asks what was left out | Lists the dependents and who pays for each |
| People | Uses the 3% average | Mentions the nursery with 12% | Designs the path for those with no CPF from day one |
| Execution | Stops at the decision | Plans a trial | Checks the mechanism in the weakest place |

## A research project that fits into a semester
**Question.** In open-source projects, does the number of dependents of a decision on the day it is taken predict the effort of changing it better than the age of the decision?

**Method.** Retrospective study. Choose 10 projects that keep decision records in files. Select decisions that were later replaced. For each, count the files and packages that depended on it on the date of the decision and on the eve of the change, and measure the size of the change that replaced it.

**Analysis.** Compare two predictions, by age and by dependents, on decisions that were not used to fit the model. Register the plan before looking at the data.

**Threats to validity.** Only decisions that changed get in: those that were too expensive never appear in the sample, and that **hides** the effect being sought. Compare with a sample of those that did not change. Dependents outside the repository stay invisible. And the size of a change in lines is a poor approximation of effort.

**What would bring this lesson down.** If age predicts as well as dependents, the part about what lies downstream loses force, and counting months becomes enough again.

# lembrar
## What is firm, what is measured and what is opinion
**It is a sum.** Waiting only pays when learning goes faster than losing. Groups that choose without seeing one another rarely coincide. Both claims follow from the premises written down, and fall if the premises fall.

**It is measured, with limits.** Neighbourhoods whose foundations came before the houses turned out better than neighbours without them [@michaels2021]. Preparing buildings to change cost little, at the median of the solutions studied [@keymer2000]. Large works that underestimate the difficulty tend to end badly [@flyvbjerg2016]. Architectural violations come back after being corrected [@monteiro2014].

**It is reported by practitioners.** Emergence depends on the context [@chenbabar2014]. Among many teams, agreeing the borders helped [@dediana2010].

**It is this lesson's reading.** The transfer from embryos, buildings and neighbourhoods to systems; the grid of intention and result; the last day per alternative.

## The debate that has moved
For twenty years, the question was whether design can be born of refactoring. Fowler already thought, in 2004, that the balance point between planning and refactoring was not yet known [@fowler2004]. That is still the case: we did not find, in this search, a study that says where it lies.

The current discussion has another centre. Tools generate a whole structure in seconds, and the text by Konrad and colleagues points to the gap between the speed of creating and that of reviewing [@konrad2026, p. 4]. If changing what is inside the system becomes very cheap, the curve flattens again, and more things could emerge. Yet the price of what is **outside** it has not fallen: the label stuck on, the letter sent, the habit of the person at the desk. This lesson's bet is that the border between early and late will move away from the language and the framework and settle on identifiers, people's data and contracts. It is a forecast, and may be wrong.

## Three open questions, and how to investigate each
::: aberto How much do a team's practices flatten the curve?
**Why it is open:** the defence of emergence depends on making late change cheaper, and research on the main practice of that kind is still contradictory [@ghafari2020].

**Method:** follow for two years teams that adopt testing and continuous integration at different moments, comparing each with itself.

**Data:** the effort of changes of the same type, classified blind by number of dependents.

**Threat:** those who adopt are often those who were going to improve anyway.

**What would change the conclusion:** if effort falls only for changes with no outside dependents, emergence gains a limited territory, and not a general one.
:::

::: aberto Does a firm range help more than a provisional value?
**Why it is open:** the frame of precision and stability came from a car maker [@terwiesch2002], and we found no measured application in software.

**Method:** an experiment with pairs who build from a specification that changes halfway. Half receive an exact value marked as provisional; half, a range marked as firm.

**Data:** rework, total time and what each pair believed could change.

**Threat:** short tasks do not reproduce the pressure of a real deadline.

**What would change the conclusion:** if pairs treat the range as exact, the problem is one of communication, and not of form.
:::

::: aberto Who decides when nobody decides?
**Why it is open:** the studies we read describe accumulation and violations, and little about **who** actually makes the choice when it is omitted.

**Method:** interviews and diaries in three organisations, starting from ownerless decisions and tracing them back to the person who took them in practice.

**Data:** position, shift, type of contract and the consequence that person suffered.

**Threat:** participants may fear reprisal; protect their identity and give them the results first.

**What would change the conclusion:** if omission falls equally on every position, this lesson's critique of power is exaggerated.
:::

## Take this into Monday
Pick the next decision somebody called “we will look at it later”. Twenty minutes, with those who are downstream in the room.

1. **Who stores or copies this?** Follow the arrows to the end. Colour in what leaves the organisation.
2. **Has any rule already picked the moment?**
3. **What will we know in a month, and who is finding out?** With no name and no task, decide today.
4. **Which alternatives are alive, and on what day does each one die?**
5. **What holds in the meantime, and until when is that firm?**
6. **Is there a cheap empty conduit?** If it takes work to maintain, it is not an empty conduit.
7. **How does the decision work in the weakest place in the network?** Test there first.

**When not to use it.** In a prototype that will be thrown away, the list gets in the way: let it emerge, and really throw it away. In a small team, with one system and no outside dependents, daily conversation solves almost everything. And when the choice has already been made by somebody with the power to make it, do not stage a wait: say that it is decided, record the reason and what would lead to a review.

## What would make this lesson change its advice
If comparable studies show that groups of many teams converge on their own as often as groups that agree their borders, the defence of intention loses its best reason. If the cost of changing identifiers and stored data falls as the cost of changing code has fallen, the list of what is decided early shrinks. Until then, the short rule still stands, with an addition: **decide early on what many people are going to store, make sure the decision works at the desk, and let the rest wait with a date, an owner and work to do.**
