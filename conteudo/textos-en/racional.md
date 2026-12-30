# ideia
## Rationalising means deciding each system's future, not counting how many there are
The first pass gave four futures to five systems. What is still missing is a definition that survives a board in a hurry, because the word rationalise is used in at least two senses.

To an auditor, rationalising applications means adjusting the whole set to gain efficiency, reduce complexity and duplication and lower the cost of ownership. The audit office of the United States Congress, the GAO, uses that description and lists five routes: retire what is old and worth little, modernise what is old and worth a lot, remove duplicates, standardise the technology and consolidate [@gao2016, p. 4]. To whoever presents the slide, rationalising means bringing a number down: from 120 systems to 80.

The two senses look the same until the day they collide. Folding three small systems into a large one lowers the count by two and may raise the cost, because the large one now has to change with three times the care. Splitting one system in two raises the count and may take an enormous risk out of the way.

::: definicao Application rationalisation, in this lesson
Given a portfolio of systems, choose a future for each one, with an owner, a date and a condition for review, so that the **set** meets the same obligations and delivers the same value, or more, with less cost that actually leaves the budget or with less risk. The number of systems is a consequence. When it becomes the target, the definition no longer holds.
:::

The word **set** is the demanding part. A single system almost never explains its own bill: it shares a server, a team, a contract and data with its neighbours. The section on how it runs shows, with numbers, that the sum of the best individual decisions can be a poor collective one.

## Four futures come down to three questions about what remains
Manuals offer lists of four, five, six and seven futures. The March 2026 guide from the United States Department of Defense uses six: retain, rehost, re-platform, refactor, replace and retire [@dow2026, p. 14]. Memorising lists is of little help. What separates one future from another is what happens to three things: the **function** the system performs, the **data** it holds and the **piece** that is running.

| Future | The function | The data | The piece |
|---|---|---|---|
| Keep | Continues | Stay | Continues, with no new project |
| Invest | Grows | Grow | Continues and changes |
| Migrate | Continues | Move somewhere else | Ends |
| Retire | Ends | Go to an archive or are deleted | Ends |

Read the table by its last column. Migrating and retiring end the same way, with a piece switched off. The difference is in the first column: whoever migrates promises that someone will still be able to do what they did before. Many projects that claim to retire a system are, without noticing, migrating a function that nobody listed.

Now read the data column. No row says "vanish". Data with nowhere to go is the most common loose end and the most serious, and it comes back in the section on what goes wrong.

## The idea of two axes was born elsewhere and kept changing subject
Setting value against technical health recalls the portfolio matrices that management uses for products and business units. The history of those matrices, and the risk of taking a colour for a measurement, is in [aula:mapacap]. What matters here is the version for systems, which arrived by three roads.

The first is **software maintenance**. In the 1990s, researchers began to treat the old system as a decision problem, with methods for choosing between keeping, renovating and replacing. The second is the **application portfolio**. The work of Fabriek, Brinkkemper and van Dullemen, cited in the first pass, was already warning in 2007 that rationalising brings no automatic return. The third is **government**. In 2012 the United States created an annual review of common technology in federal agencies and went on to recommend rationalisation as a way to save [@gao2016, p. 3-4].

The third road explains the cost-cutting accent the word carries. It is worth asking, before you begin, which road brought your own board here.

## Retirement has a theory of its own, and it is young
For decades, research on information systems studied how organisations adopt technology. The ending received little attention. Brent Furneaux and Michael Wade made that observation in 2011 and proposed treating **discontinuance** as a subject in its own right [@furneaux2011].

Their study interviewed managers and then surveyed senior technology decision makers in organisations in the United States and Canada. Three factors were linked to a stronger intention to replace: the system cannot do what is asked of it, support is running out, and it is loosely integrated with the others. The third is the most instructive. Loose integration makes leaving possible. The reverse also holds as a reading: the most entangled system is the one that stays, whether or not it has value.

One result runs against intuition. Money already invested did **not** appear to reduce the intention to replace to any significant degree, although both the theory and the interviews suggested that it would [@furneaux2011]. Six years later, the same authors returned to the subject with 112 managers, in the study cited in the first pass, and found investment working by another route: it raises the perceived **risk** of replacing, and the risk holds the decision back. The two findings fit together. Nobody says aloud "we have already spent a lot". They say "it is risky to touch it".

::: limite What is measured when intention is measured
Both studies ask whether the person **intends** to replace. Between the intention and the pulled plug there is an entire project. Of the studies we found, only one follows the process to the end, and with four companies. It appears further on.
:::

## Neighbours that answer a different question
Five words turn up in the same meeting and call for different decisions.

| Word | Question | Where it fails on its own |
|---|---|---|
| Rationalise | What future should each system have? | Becomes a list with no execution |
| Consolidate | Can we join the ones that do the same thing? | Assumes they really do the same thing |
| Modernise | How do we change the technology of what stays? | Modernises what should end |
| Retire | How do we switch off without leaving anyone stranded? | Starts with the least trouble, not with what matters |
| Cut costs | How much stops leaving the budget? | Swaps expense for risk without saying so |

The first contains the others. Good rationalisation may end with not one system fewer, if it finds that all five are needed and that the money was missing in one of them. A board that will not accept that result has asked for a cut, and it is more honest to call it one.

## Duplication can be waste, and it can be safety
The GAO's list of routes includes "remove duplicates" with no caveat. A tradition has distrusted that item since 1969, when the political scientist Martin Landau published an article on duplication and overlap in public administration [@landau1969]. We had access only to the record of the work, so the argument that follows is this lesson's, and the sum is familiar to any reliability engineer.

If a system fails on 1% of days and a second, independent one does too, both are down together on $0.01 \times 0.01 = 0.0001$ of days, or one day in ten thousand. The duplication bought a hundred times more safety. The decisive word is **independent**. Two systems on the same server, with the same supplier and the same team, go down together, and then the second licence buys nothing.

That gives you a question for every pair of similar systems: **what has to break for both to stop on the same day?** If the answer is "almost anything", the duplication is waste. If the answer is "only a disaster", someone is already paying for a contingency plan and may not know it.

# imagine
## Where the garage helps and what it hides
**Where it works.** The rusty bicycle and the rent are separate bills. Removing one does not touch the other, and that is how the server behaves with its share of the cost.

**Where it misleads.** Four bicycles do not depend on one another. Systems do. The comparison would be more faithful if the good bicycle were using, without anyone knowing, the chain from the rusty one.

**What it hides.** "Nobody remembers whose it is" looks like an answer and is an open question. Someone may be travelling. It may belong to the neighbour who uses your garage once a year, at Christmas. Nor does the story say who carried out the inspection. If it was the person who wants the space, the rust looks worse.

# preveja
## Taking away is a solution people think of less
Ask for ideas to improve a portfolio of systems and count how many begin by adding: an integration, a dashboard, a platform. Gabrielle Adams and colleagues studied this tendency in eight experiments with objects, texts and situations. People look first for what to add and miss improvements that would come from removing. They noticed the option to subtract more often when the task reminded them of it, when they had more than one chance and when their minds were less busy [@adams2021].

The study was not about systems. The application here is the lesson's own, and it suggests an inexpensive gesture: in the scoring workshop, write "what could we stop doing?" on the board **before** the round opens. The rule in the first pass does this by giving the ending a place in the list of futures.

## Those who look after a system are wrong about its use as well
The riskiest prediction in this lesson is "nobody uses this". A team from the Technical University of Munich checked predictions of that kind at the reinsurer Munich Re. The system under study calculated damage, was 8 years old and served about 150 experts in more than ten countries [@juergens2011, p. 5].

Three people who worked on it said, separately, how often each feature was used. They gave the same answer for 8 of 76 features. The agreement index that discounts chance was 0.21, and rose to 0.59 when the answers were grouped into four wide bands [@juergens2011, p. 6].

Then came five months of measurement. Of the 53 features that could be tracked, 15 were never used, or 28%. Real use was far from the forecast for 43% of features in the case of the product manager, 40% for the in-house developer and 55% for the external one [@juergens2011, p. 7].

The most instructive detail is in a small table. Of the 15 idle features, 5 surprised all three people and another 6 surprised at least one. For only 4 did all three already expect an interval longer than the study [@juergens2011, p. 7-8]. Ask, and measure **too**: both sources are wrong, and they are wrong in different places.

::: limite One system only
This is one company, one system and three people. The 28% is not a rate for the industry. What travels is the shape of the error: experienced people disagree about facts that could be measured.
:::

## "Unused" does not mean "unnecessary"
The same team went back to the system for a longer period. Over two years of observation, 25% of the program's methods were never executed [@eder2012, p. 6]. It looks like an invitation to reach for the scissors.

So they asked why. In a sample of 27 cases of idle code that had nevertheless received maintenance, 9 were in fact unnecessary and another 4 had already been deleted or moved [@eder2012, p. 6]. The rest had reasons, and part of the idle code handles errors: it exists for the day something fails [@eder2012, p. 7]. In some cases the investigation uncovered a bug. The function was idle because nobody had wired it properly to the screen.

Bring that to the portfolio. A silent system may be rubbish, may be a fire extinguisher and may be a door that has jammed. The silence is the same in all three. The future is not.

## The number of systems is a poor predictor of cost
Another common forecast: fewer systems, less expense, in the same proportion. Pouya Aleatrati Khosroshahi, Jannis Beese and Stephan Aier analysed data on 3,656 applications at a global car manufacturer. What was associated with operating cost and with the number of incidents were characteristics of each application: how many interfaces it supports, how many processes, how much business data it uses and how many people it serves. The strength of the association varied with the type of application [@khosroshahi2016].

This is correlation, in a single company. Even so, it changes the question. Retiring ten isolated systems barely moves the bill if the cost lives in the connections of three others. Before promising a percentage, look at the connections.

## Costs rise fast and come down slowly
The waterfall in the first pass showed 300 turning into 90. People who study costs know this behaviour at the scale of whole firms. Otávio Ribeiro de Medeiros, Patrícia de Souza Costa and César Augusto Tibúrcio Silva, of the University of Brasília, examined 198 Brazilian firms with data from 1986 to 2002. When revenue rose by 1%, selling, general and administrative costs rose by 0.549%. When revenue fell by 1%, they fell by 0.30% [@medeiros2005, p. 53].

The pattern repeats what Anderson, Banker and Janakiraman had seen in firms in the United States. In Brazil there was one uncomfortable difference: the asymmetry did not shrink over longer periods [@medeiros2005, p. 53-54].

```svg alt="Bars: when revenue rises 1%, cost rises 0.55%; when revenue falls 1%, cost falls only 0.30%" legenda="Green is revenue and yellow is selling, general and administrative cost, in 198 Brazilian firms. Compare the two yellow bars: the way down is little more than half the way up."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="200" y="30" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Up together, down apart</text><path d="M30 160H370" stroke="#94a3b8" stroke-width="2"/><rect x="60" y="60" width="70" height="100" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="95" y="52" font-size="15" text-anchor="middle" fill="#34d399">+1%</text><rect x="140" y="105" width="70" height="55" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="175" y="97" font-size="15" text-anchor="middle" fill="#facc15">+0.55%</text><rect x="240" y="160" width="70" height="100" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="275" y="280" font-size="15" text-anchor="middle" fill="#34d399">-1%</text><rect x="320" y="160" width="60" height="30" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="348" y="210" font-size="15" text-anchor="middle" fill="#facc15">-0.30%</text><text x="95" y="182" font-size="15" text-anchor="middle" fill="#a9b7c6">revenue</text><text x="175" y="182" font-size="15" text-anchor="middle" fill="#a9b7c6">cost</text><text x="275" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">revenue</text><text x="350" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">cost</text></svg>
```

The study measures revenue and cost, not the retirement of systems. The bridge is this lesson's, and the mechanism is the same: contracts, teams and buildings were set up to grow, and nobody dismantles them on the day the reason disappears. Whoever promises a saving has to say **who** will cancel **which** payment, and **when**.

# rodar
## Sixty days of silence say little about a yearly use
Banco Alameda will watch the old report for 60 days, and insists that the period include the year-end close. Why insist? You can measure what any 60 days would miss.

Imagine someone who uses the system from time to time, every $T$ days. You do not know where in the cycle this person is today. If the observation window lasts $w$ days, the chance of the use falling inside it is

$$ p(w) = \min\left(1, \frac{w}{T}\right) $$

The table gives that chance for three cycles. Each cell is the wait divided by the cycle, capped at 100%.

| Who uses it | Cycle | 30 days | 60 days | 90 days | 365 days |
|---|---|---|---|---|---|
| Once a month | 30 days | 100% | 100% | 100% | 100% |
| Once a quarter | 91 days | 33% | 66% | 99% | 100% |
| Once a year | 365 days | 8% | 16% | 25% | 100% |

The second sum starts with a hunch: a 30% chance that there is a yearly use nobody mentioned. After each window with no sign, the hunch is corrected by Bayes' rule, which says how far an observation should shift a belief. Silence has two explanations: the use exists and was missed, or the use does not exist. The new hunch is the share of the first explanation in the total of the two.

| Days of silence | Chance of missing a yearly use | Exists and was missed | Does not exist | Corrected hunch |
|---|---|---|---|---|
| 60 | 83.6% | 30% of 83.6% = 25.1% | 70% | 25.1 ÷ 95.1 = 26% |
| 180 | 50.7% | 30% of 50.7% = 15.2% | 70% | 15.2 ÷ 85.2 = 18% |
| 365 | 0% | 0% | 70% | 0 ÷ 70 = 0% |

Redo the first row on paper, with your own hunch in place of the 30%.

Sixty days teach almost nothing about someone who turns up once a year: the hunch starts at 30% and reaches 26%. The window works well for monthly use and misses a third of the quarterly ones.

```svg alt="Two twelve-month calendars. The window starting in March misses the January use; the one across December and January catches it" legenda="The letters are the months. Both blue windows last 60 days. The top one is nowhere near the yellow dot; the bottom one meets it. When the calendar gives clues, the date is worth more than the length."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Same length, different date</text><text x="20" y="60" font-size="15" text-anchor="start" fill="#a9b7c6">60 days starting in March</text><path d="M20 96H380" stroke="#64748b" stroke-width="3"/><rect x="79" y="76" width="59" height="40" rx="5" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><text x="35" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><text x="65" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">F</text><text x="95" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">M</text><text x="125" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><text x="155" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">M</text><text x="185" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><text x="215" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><text x="245" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><text x="275" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">S</text><text x="305" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><text x="335" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">N</text><text x="365" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">D</text><circle cx="34" cy="96" r="9" fill="#facc15"/><text x="250" y="86" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">saw nobody</text><text x="20" y="156" font-size="15" text-anchor="start" fill="#a9b7c6">60 days across the turn of the year</text><path d="M20 192H380" stroke="#64748b" stroke-width="3"/><rect x="350" y="172" width="30" height="40" rx="5" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><rect x="20" y="172" width="30" height="40" rx="5" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><text x="35" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><text x="65" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">F</text><text x="95" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">M</text><text x="125" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><text x="155" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">M</text><text x="185" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><text x="215" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><text x="245" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><text x="275" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">S</text><text x="305" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><text x="335" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">N</text><text x="365" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">D</text><circle cx="34" cy="192" r="9" fill="#facc15"/><text x="190" y="182" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">saw the yearly use</text><circle cx="34" cy="262" r="8" fill="#facc15"/><text x="50" y="267" font-size="15" text-anchor="start" fill="#e6edf3">yearly use, in January</text><rect x="230" y="252" width="22" height="18" rx="3" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><text x="260" y="267" font-size="15" text-anchor="start" fill="#e6edf3">watching</text></svg>
```

There is a way out that does not mean waiting a whole year: choosing **when** to watch. The formula assumes that the date of the rare use is unknown. In a bank, many of them are not. The year-end close, tax returns, audits and campaigns have a place in the calendar. Sixty days that include December and January are worth far more than sixty days starting in March. The formula does not know that, and you do.

## Waiting half the time is usually the worst choice
Watching costs money: while the system stays up, the licence of £90 thousand a year is still being paid, £7.5 thousand a month. Switching off too early costs money too, if someone is left without what they need. How many days is it worth waiting?

Let $c$ be the cost per day of waiting, $q$ the chance that the rare use exists and $D$ the harm if it is cut without warning. For $w$ up to $T$, the expected cost is

$$ C(w) = c\,w + q\left(1 - \frac{w}{T}\right) D $$

::: teorema With an unknown cycle position, the best wait is none or all of it
If the rare use happens once every $T$ days, on an unknown and uniform date, the cost $C(w)$ over the interval $[0, T]$ has its minimum at $w = 0$ when $qD < cT$ and at $w = T$ when $qD > cT$.
:::

::: demonstracao
Rewrite the cost by gathering the terms in $w$:

$$ C(w) = qD + \left(c - \frac{qD}{T}\right) w $$

This is a straight line. If the slope $c - qD/T$ is positive, the lowest value is at the left end, $w = 0$. If it is negative, it is at the right end, $w = T$. The slope is positive exactly when $qD < cT$. If it is zero, every wait ties. Waiting longer than $T$ only adds cost, because the chance of missing the use is already zero.
:::

Put in the report's numbers. The licence costs $c = 7.5/30 = 0.25$ thousand a day, the hunch is $q = 0.30$ and the cycle is $T = 365$. The switch comes at $D = cT/q = 91.25/0.30 \approx 304$ thousand. The table compares three waits, in thousands of pounds.

| Harm $D$ | Switch off now | Wait 60 days | Wait 365 days | Cheapest |
|---|---|---|---|---|
| 50 | 15.00 | 27.53 | 91.25 | Switch off now |
| 304 | 91.20 | 91.21 | 91.25 | Switch off now, by a whisker |
| 305 | 91.50 | 91.46 | 91.25 | Wait the year, by a whisker |
| 1,000 | 300.00 | 265.68 | 91.25 | Wait the year |

To check the middle column with a harm of 50: the wait costs $60 \times 0.25 = 15$; the use is missed with chance $0.30 \times 0.836 = 0.251$, which times 50 gives 12.53; the total is 27.53.

The switch happens at around £304 thousand. With less harm, switch off now and deal with the complaint. With more, wait for the full cycle. The middle course of 60 days, which sounds prudent in any meeting, loses in both cases: it pays part of the wait and barely reduces the risk.

::: limite Where the straight line stops holding
The theorem uses a single cycle, a date with no clue at all and a fixed harm. With several rare uses on different cycles, the curve gains bends, and an intermediate wait may win. With clues from the calendar, it may too. And the 30% probability is a hunch: repeat the sum with 10% and with 50% before deciding. The value of the result lies in the question it forces, "what is the harm?", and not in the £304 thousand.
:::

The cheaper path is usually to change $D$ rather than $w$. If the report can be back up within an hour, the harm of cutting by mistake shrinks, and the long wait loses its purpose. **Making the switch-off reversible is worth more than watching for a long time.** The section on the six gates uses this.

## Cost allocation helps to split the bill and hinders the choice
Now the server. Alameda pays for two servers, S1 at £360 thousand a year and S2 at £60 thousand. S1 houses the old report, room booking and a label program; split three ways, it gives the £120 thousand that the slide charged to the report. S2 houses a portal and a queue. A server stops being paid for only when **all** its tenants leave.

Retiring each system has a net cost per year, already combining what is spent on leaving, the value people lose and the licence that ends. The report's is negative: removing it already pays. The numbers are invented and in thousands of pounds a year. The first table holds the data. The second compares three ways of deciding.

| System | Server | Net cost of retiring | Share by allocation | Saving according to the allocation |
|---|---|---|---|---|
| Report | S1 | −40 | 120 | 120 + 40 = 160 |
| Room booking | S1 | 25 | 120 | 120 − 25 = 95 |
| Labels | S1 | 30 | 120 | 120 − 30 = 90 |
| Portal | S2 | 15 | 30 | 30 − 15 = 15 |
| Queue | S2 | 70 | 30 | 30 − 70 = −40 |

| Way of deciding | Who leaves | Promised | What happens | Delivered |
|---|---|---|---|---|
| One by one | Report | 160 | No server is switched off | 0 + 40 = 40 |
| By allocation | Report, Room booking, Labels and Portal | 360 | Only S1 is switched off | 360 − 30 = 330 |
| Together | Report, Room booking and Labels | 345 | S1 is switched off | 360 − 15 = 345 |

In each row, what is delivered is the price of the servers switched off minus the sum of the net costs of whoever left. By allocation, that sum is −40 + 25 + 30 + 15 = 30. Emptying S2 as well would make the result worse by 25, because it frees 60 and costs 15 + 70 = 85.

Three methods, three lists. Looking **one by one** retires only the report and leaves the whole server running. The **allocation** splits the price of the server equally among its tenants and treats each share as a saving: it says to retire the portal too, promises 360 and delivers 330, because the queue stays and S2 is not switched off. Choosing **together** empties S1, leaves S2 alone and delivers the 345 it promised.

```svg alt="Two servers. On S1, report, room booking and labels leave and it is switched off. On S2, the portal leaves, the queue stays and the server keeps running" legenda="Each frame is a server with its yearly price in thousands. Dashed means it has left. On the left all three have gone and the bill ends. On the right one tenant remains and the bill stays whole."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">The server leaves with its last tenant</text><rect x="12" y="44" width="182" height="204" rx="12" fill="#111a24" stroke="#34d399" stroke-width="2" stroke-dasharray="7 5"/><text x="103" y="70" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">S1: 360 thousand</text><rect x="26" y="84" width="154" height="32" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><text x="103" y="105" font-size="15" text-anchor="middle" fill="#a9b7c6">Report ✕</text><rect x="26" y="124" width="154" height="32" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><text x="103" y="145" font-size="15" text-anchor="middle" fill="#a9b7c6">Room booking ✕</text><rect x="26" y="164" width="154" height="32" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><text x="103" y="185" font-size="15" text-anchor="middle" fill="#a9b7c6">Labels ✕</text><text x="103" y="236" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">switched off</text><rect x="206" y="44" width="182" height="204" rx="12" fill="#111a24" stroke="#fb8b8b" stroke-width="2"/><text x="297" y="70" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">S2: 60 thousand</text><rect x="220" y="84" width="154" height="32" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><text x="297" y="105" font-size="15" text-anchor="middle" fill="#a9b7c6">Portal ✕</text><rect x="220" y="124" width="154" height="32" rx="7" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="297" y="145" font-size="15" text-anchor="middle" fill="#e6edf3">Queue</text><text x="297" y="236" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">still running</text><text x="200" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">Half-emptying S2 saves nothing.</text></svg>
```

Look at the portal. On the spreadsheet, it "costs" £30 thousand of server. In reality, removing only the portal costs £15 thousand and saves nothing. The allocation is not wrong as a way of sharing a common expense. It answers "how much falls to each?". Rationalisation asks "what changes if this one leaves?", and for that the allocation is no use.

## Why systems are worth more together than apart
What happened there has a name in operational research. In 1970, Rhys and Balinski studied, in independent papers, which links to open between freight terminals when each terminal has a fixed cost and serves several links. One link alone may not pay for its two terminals, and several together do. This is the problem of **shared fixed costs** [@hochbaum2004, p. 709]. Ours is the same one read backwards: instead of opening terminals, we close servers.

Let $S$ be the set of retired systems, $c_i$ the net cost of retiring $i$, $A_j$ the tenants of resource $j$ and $v_j$ what is no longer paid for it. The gain is

$$ g(S) = \sum_{j\,:\,A_j \subseteq S} v_j \;-\; \sum_{i \in S} c_i $$

::: teorema Each departure makes the next one easier
If $S \subseteq R$ and system $i$ is not in $R$, then retiring $i$ after $R$ yields at least as much as retiring it after $S$:

$$ g(R \cup \{i\}) - g(R) \;\ge\; g(S \cup \{i\}) - g(S) $$
:::

::: demonstracao
The cost $c_i$ appears equally on both sides. Compare the resources released. Adding $i$ to $S$ releases resource $j$ when $i \in A_j$ and all the other tenants of $j$ are already in $S$. Since $S \subseteq R$, those others are also in $R$, and $j$ had not yet been released by $R$, because $i \notin R$. So every resource that $i$ releases after $S$ it also releases after $R$. Since each $v_j \ge 0$, the sum on the left is greater or equal.
:::

This property, supermodularity, has two practical consequences. The first is a warning: **assessing one by one always underestimates the set**, and never the opposite. A team that tests each system in isolation and concludes "nothing is worth switching off" may have gone wrong because of the method. The second is good news. The number of possible groups doubles with each system, and with 100 of them no computer tests them all. Even so, the problem has a fast solution: it turns into finding a minimum cut in a network, which can be solved in reasonable time [@hochbaum2004, p. 710]. Many people assume it would be intractable, because it resembles the knapsack problem, which is.

::: limite What breaks the fast solution
The solution rests on two assumptions. Exit costs add up, with no discount for doing things together, and there is no budget ceiling. With a limit on money or people, the knapsack returns, and the difficulty with it. For the five systems here there are $2^5 = 32$ groups, and you can check them on paper. For a dozen there are 4,096, and a spreadsheet tests them all with no theory at all.
:::

# linhas
## Every score has to say which fact would bring it down
The table in the first pass has three columns: value, health and obligation. The scores came out of a workshop. What a sceptical person can demand of them is an anchor: a fact that anyone could check and that would make the score change.

| Column | Score 1 | Score 3 | Score 5 | Fact that brings it down |
|---|---|---|---|---|
| Value | Nobody notices its absence over a full cycle | A task is delayed and has an alternative | The bank stops serving someone that same day | Usage log and one working day without the system |
| Health | No support, and only one person can work on it | Support with a known end date | A small change reaches production in the same week | Contract, date of the last change, time to fix the last failure |
| Obligation | No rule cited | Internal practice asks for it, with no rule | A rule, contract or court case, with article and period | The text of the rule |

The third column deserves a change. In the first pass it was yes or no. Fill it in with **which** rule and **until when**. "Mandatory" with no article is the most common way of saving a favourite system.

Since scores and averages have traps of their own, the full discussion is in [aula:mapacap]. Only one matters here: the rule is a step. Suppose each score for value and for health could be one point higher or lower, with a 20% chance either way, and that the errors are independent. Account opening, the report and the contracts keep their future in every case. The fee calculation would move to "invest" with a 20% chance, and so would room booking. The chance of the whole list coming out the same is $0.8 \times 0.8 = 0.64$. In more than a third of workshops, at least one future would be different. The two cases on the edge are the ones that call for a second conversation.

## Those who really decide use less method than they admit
A Finnish team interviewed 29 people who decide, or advise those who decide, on renovating and replacing systems. They came from 8 organisations, with an average of 8 years' experience of such decisions [@saarelainen2006, p. 3]. Twelve admitted straight away to using intuition. Further into the conversation, 20 of the 29 made it clear. Nobody could describe a formal method. The nearest they came was estimating cost, working out a return or scoring the options [@saarelainen2006, p. 7].

The authors do not condemn intuition. They condemn hiding it. Someone who finds a justification after having decided prevents the group from learning from the mistake [@saarelainen2006, p. 8]. The study is small, from one country and from the early 2000s, and the text itself warns that it may not hold elsewhere.

The practical consequence is to write down, before the workshop, each person's hunch about the futures. If nobody has changed their mind about anything after the scoring, either the team already knew everything or the scores were adjusted to arrive where it wanted. Both possibilities deserve a conversation.

## The criterion comes before the list
Banco Alameda is going to retire the server that feeds its internal reports. It holds 740 tables. Nádia's team followed the code of the reports and arrived at 96. Then it counted a quarter's reads and arrived at 41. All 41 were among the 96.

That fit says something useful, and less than it seems. No table read during the quarter escaped the tracing of the code. If the 41 were a random sample of the tables in use, zero misses in 41 would still allow the tracing to lose up to 7% of them, with 95% confidence. And the sample is not random: yearly reads are missing, and so are queries made by hand outside the quarter. How to cross lists that do **not** fit is in [aula:setecaminhos].

Of the 96, eight had no source anywhere. They were calculated inside the server itself, for the year-end close, which is why they sat idle during the quarter. Taking them would mean copying the result of a sum without taking the sum. They left the list of tables and joined the list of **calculations to redo**, with the owner of each rule. That left 88.

So far it is method. The dispute began with the size of the list. Breno, from finance, wanted the 41: "Nobody reads the rest, it has been measured". Celina, from the controller's office, wanted the 88, plus a few she remembered from other years. Both were right about what they were defending. Breno answers for a saving already promised to the board. Celina answers for a balance sheet that, if a number is missing in January, goes out with her signature. Each went to see Nádia privately, and each left believing that she agreed.

Nádia is the principal. She manages neither of them, and her position is worth something only as long as both sides accept the same ruler. Neutrality, in the author's practice, which is experience and not research, is not a matter of having no opinion. It is having the criterion **written beforehand** and equal for everyone.

An experiment shows the risk of the opposite, on another subject. Eric Uhlmann and Geoffrey Cohen asked people to assess applications for police chief. When the criterion was defined after seeing the person, the men doing the assessing favoured the male candidate, and the criterion adjusted itself to what he had. In the third study, with 117 people approached at a beach and a fair, some of them stated beforehand what mattered for the job. In that group, the difference disappeared [@uhlmann2005, p. 477-479]. The study is about discrimination, a far more serious harm than a list of tables, and the numbers are small. The mechanism is what serves us: **whoever writes the ruler after seeing the result tends to draw it around what they already wanted**, and comes away convinced of having been objective. In the first study, those who adjusted the criterion most were also those most confident of their own objectivity [@uhlmann2005, p. 479].

That goes for Breno, for Celina and for Nádia.

She stopped the list for two days and brought to the table, first, a sheet without a single table name on it.

| Rule | Who decides |
|---|---|
| Read during the quarter: it goes | Nobody needs to decide |
| Cited in the code and not read: it goes, with a date to leave in 14 months if still idle | The owner of the report |
| Outside both lists: it does not go; it comes back in three working days if somebody needs it | Nádia's team |
| Exception to any line above | Breno and Celina, together, in writing |
| Deadlock between the two | The director who sponsors the project, within five days |

The right-hand column is the **decision authority**, and it is what takes the weight off the private conversation. Nádia did not get the power to decide for anyone. She got the duty to say what each option costs. The fourth line puts both sides on the same signature, and the fifth prevents silence from becoming a veto.

Breno and Celina argued over the second rule for an hour. Fourteen months seemed long to him and short to her, who recalled a report requested every two years. It stayed at 14, with a short list of long-cycle exceptions, signed by her. Only then was the list of tables opened. Of the 88, all 88 went. Breno lost the immediate saving, and the sheet says how much: the cost of keeping 47 idle tables for a little over a year. In exchange, he gained an exit date that needs no new argument.

Two costs stayed with Nádia. The project lost two days in a tight week, and she heard from Breno that "architecture has invented one more process". Part of the criticism was fair: for twelve tables, that sheet would be too much. And a criterion written beforehand may be wrong. When it is, you change the ruler **for the next round**, with a date and a reason, and not in the middle of the list because of one line.

One last conversation remained, the one in the corridor. Nádia wrote the same message to both: "I spoke to each of you separately, and I realise I may have given the impression of agreeing with both. My position is on the attached sheet. If I am wrong on any line, tell me on it, so that the other can see".

::: exercicio An invitation from one side only
Breno writes: "I am going to settle the list with the director on Thursday. Want to come? Celina complicates everything". Answer in up to four lines and say what you do before Thursday.
:::

::: solucao
"Thank you for the invitation. The list goes through a rule you both agreed, so I would rather the conversation with the director had both of you in it. If Celina cannot make Thursday, I will bring her position in writing, read by her beforehand. The cost of keeping the 47 tables goes on the first page: it is your argument, and it is a good one."

**Before Thursday.** Tell the person you report to that the meeting exists. Talk to Celina about the list, and not about Breno's sentence. Put both options on the same sheet, with the price of each.

**Criteria.** Did you decline the side without declining the person? Did you carry Breno's argument with the same force he would give it? Did you leave the sentence about Celina where it was? Accepting the invitation may be right, if there is a technical reason, as long as both know. Anyone who went to the meeting "to help calm things down" and did not tell Celina lost their neutrality on the way.
:::

A director reads the scene from the beginning. The saving was promised to the board before anyone counted the tables, and Breno spent months defending a number he had not chosen. The ruler settles the dispute over this list. The next one is avoided with a question asked earlier, in the room where promises are made: "based on what measurement?".

## Three banks, three ways of ordering the queue
For a master's degree at Boğaziçi University, H. Emre Hayretci followed the migration of old systems at three large retail banks in Turkey between 2014 and 2020. There were 19 individual meetings, 8 of them with top management, and more than 260 hours of workshops [@hayretci2021, p. 17].

The size of the portfolios already teaches something. Bank A had 305 core databases; B, 3; C, 9. On the other hand, C had 8,800 screens, and the other two fewer than 1,700 each [@hayretci2021, p. 25]. Anyone comparing the three by number of systems, or of screens, or of databases, would arrive at three different rankings.

Each ordered the queue in its own way. A analysed project by project, from the bottom up. B asked for scores from those who looked after each domain. C built a formula with value, feasibility, dependencies and life stage [@hayretci2021, p. 31 and 39]. All three ended up in the same place on one point: none managed to stick to the original plan, because priorities shifted along the way [@hayretci2021, p. 40].

One detail serves as a warning. Two of the three measured progress without linking it to the bank's objectives. Those who measure only technology struggle to keep the board's support; those who measure only business find quality problems late [@hayretci2021, p. 32-34]. The author does not say which bank did better, and the thesis has no data for that.

## The obligation has an article, a period and an end
The contract archive was left standing by obligation. It is worth opening the box, because three different rules tend to hide in that word.

**Keep for a minimum time.** Circular 3,978 of the Central Bank of Brazil, on preventing money laundering, requires information collected to know customers to be kept for at least ten years. The count starts on the first day of the year after the relationship ends [@circ3978]. Look carefully at the starting date. For someone who is still a customer, the period has not even begun.

**Delete when the reason ends.** Brazil's General Data Protection Law, the LGPD, points the other way. Once processing ends, personal data must be deleted, with exceptions. The first exception is compliance with a legal or regulatory obligation [@lgpd]. Keeping everything for ever, "to be safe", breaks the law as surely as deleting too soon.

**Be able to read it.** A file that nobody can open has not been kept. The obligation falls on the **information**, and hardly ever on the program that produced it.

The third rule opens a door that the first pass left ajar. The contract system is there because the documents have to exist, legible and findable. If they move to an archive that does the same job, with proof, the obligation no longer protects the system. "Keep because of an obligation" is a provisional future that depends on comparing two prices: that of keeping the piece and that of moving the documents.

::: exemplo The cost of keeping, with invented numbers
The contract system costs £80 thousand a year. Moving the documents to an archive costs £150 thousand once, and the archive costs £15 thousand a year. The difference is £65 thousand a year, and the move pays for itself in $150/65 \approx 2.3$ years. If 9 years of retention remain, moving is worth it. If 2 remain, wait for them to end. The period that decides is in the rule, not in the score.
:::

The three rules apply to a Brazilian bank and were read on 26 December 2026. Other periods run at the same time: tax, employment, consumer protection, ongoing litigation. The legal department closes that list, not the architecture team.

## From a name on the list to the plug: six gates
A switch-off fails when it is treated as a day. It is a path, and the idea that organises it comes from the sum about waiting: **keep the way back cheap for as long as possible**. The six gates are this lesson's proposal, put together from the practices cited in each.

1. **Freeze.** No new uses. A warning does not settle it: the experience reported at Google is that a warning with no deadline slightly reduces new uses and rarely makes anyone leave [@wright2020].
2. **Find the users.** Access logs, accounts that still receive the file, interviews. Karper and colleagues show why one source is not enough: in an energy company, people agreed strongly when judging the list of requirements for the new system (0.90 and 0.94 on an index that goes up to 1) and weakly when saying what the old one already did (0.45) [@karper2026, p. 8].
3. **Give the function and the data somewhere to go.** One line for each use found: where it moves to, or who accepted losing it.
4. **Switch off briefly, on purpose.** An hour, then a day, then a week, with a published date. At Google, these planned outages often reveal dependencies nobody knew about [@wright2020].
5. **Switch off with a way back.** Access ends, and the system is kept for a full cycle. The licence can already be cancelled if the contract allows reinstallation.
6. **Erase.** Data deleted or archived with proof, contract ended, catalogue entry with a date. There is no return from here.

```svg alt="Six numbered stages from top to bottom: freeze, find the users, rehome, pause briefly, switch off with a way back, and erase" legenda="Work down the numbers. In the first three, users notice no difference. In the fourth and fifth they do, and you can still go back. The sixth is final and deserves a separate signature."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Six gates, and only the last is final</text><rect x="50" y="42" width="200" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="150" y="66" font-size="15" text-anchor="middle" fill="#e6edf3">freeze</text><circle cx="28" cy="60" r="14" fill="#34d399"/><text x="28" y="66" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">1</text><path d="M150 78V88" stroke="#94a3b8" stroke-width="2.5"/><rect x="50" y="88" width="200" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="150" y="112" font-size="15" text-anchor="middle" fill="#e6edf3">find the users</text><circle cx="28" cy="106" r="14" fill="#34d399"/><text x="28" y="112" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">2</text><path d="M150 124V134" stroke="#94a3b8" stroke-width="2.5"/><rect x="50" y="134" width="200" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="150" y="158" font-size="15" text-anchor="middle" fill="#e6edf3">rehome</text><circle cx="28" cy="152" r="14" fill="#34d399"/><text x="28" y="158" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">3</text><path d="M150 170V180" stroke="#94a3b8" stroke-width="2.5"/><rect x="50" y="180" width="200" height="36" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="150" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">pause briefly</text><circle cx="28" cy="198" r="14" fill="#facc15"/><text x="28" y="204" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">4</text><path d="M150 216V226" stroke="#94a3b8" stroke-width="2.5"/><rect x="50" y="226" width="200" height="36" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="150" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">off, with a way back</text><circle cx="28" cy="244" r="14" fill="#facc15"/><text x="28" y="250" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">5</text><path d="M150 262V272" stroke="#94a3b8" stroke-width="2.5"/><rect x="50" y="272" width="200" height="36" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="150" y="296" font-size="15" text-anchor="middle" fill="#e6edf3">erase</text><circle cx="28" cy="290" r="14" fill="#fb8b8b"/><text x="28" y="296" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">6</text><path d="M262 42h8V170h-8" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="280" y="102.0" font-size="15" text-anchor="start" fill="#34d399">nothing changes</text><text x="280" y="120.0" font-size="15" text-anchor="start" fill="#34d399">for users</text><path d="M262 180h8V262h-8" fill="none" stroke="#facc15" stroke-width="2.5"/><text x="280" y="217.0" font-size="15" text-anchor="start" fill="#facc15">people notice,</text><text x="280" y="235.0" font-size="15" text-anchor="start" fill="#facc15">still reversible</text><path d="M262 272h8V308h-8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="280" y="295.0" font-size="15" text-anchor="start" fill="#fb8b8b">no way back</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M58 48V302"/></circle></svg>
```

The fourth gate needs care. A deliberate outage in a system that someone uses to call for help hurts the person in order to teach the team. Only what has been through gates 2 and 3 may enter it, and with someone on call.

## Sometimes you have to strengthen what is going to end
Someone who wants to switch a system off tends to cut everything at once: training, improvements, staff. Mehrizi, Modol and Nezhad followed the process in four software companies and found a contrary pattern. The end rarely comes from weakening every support of the system. Often some have to be **reinforced for a time**, to avoid a premature end and to allow the others to be withdrawn [@mehrizi2019].

An example of this lesson's own: to migrate the fee calculation, Alameda needs someone who understands the rules of the old system. If the person who does is reassigned in the first month, the migration will copy behaviour without knowing why. Paying better, documenting more and fixing a bug in the condemned system look like waste on the spreadsheet and are what makes the ending possible.

The table below separates what to cut from what to protect in each phase. It is the lesson's reading, not a result of the study.

| Support of the old system | Cut early | Protect until gate 5 |
|---|---|---|
| New users | Yes | |
| New features | Yes, except legal requirements | |
| Security fixes | | Yes |
| Those who know the rules | | Yes, with recognition and a leaving date |
| Documentation | | Yes, and add to it |
| Operating budget | | Yes; cutting earlier becomes pressure to erase too soon |

## Whoever pays for leaving is almost never the one who keeps the saving
Go back to server S1. To empty it, the owner of room booking spends £25 thousand a year on inconvenience and adaptation, and the owner of the labels, £30 thousand. The £360 thousand goes back to the infrastructure budget. Seen from inside each area, both departures are a loss. The best plan from the section on how it runs does not happen, and nobody had to be stubborn for that.

There is a second knot. Even if the saving were shared, each area gains only if **the others leave too**. Suppose infrastructure promises £40 thousand to each one, paid on the day the server is switched off. The owner of room booking reasons like this:

| What the others do | If she leaves | If she stays |
|---|---|---|
| All leave | $40 - 25 = 15$ | 0 |
| Someone stays | $-25$ | 0 |

Leaving is the best answer if she trusts the others. Staying is the best answer if she does not. Both situations hold themselves in place: when everyone stays, nobody gains by leaving alone. Game theory calls this a **coordination problem**. The remedy is not to convince each one that the plan is good. They already agree. The remedy is to reduce the risk of going first.

Three ways to do that, from the cheapest to the dearest:

1. **A commitment with a single date.** Everyone signs on the same day, and the plan starts only when the last one signs. Whoever signs first runs no risk.
2. **Pay for leaving when they leave.** The money comes from a common fund as each area does its part, not on the day of the server. The risk moves to whoever coordinates.
3. **A team that does the move for the others.** This is the choice described at Google for compulsory switch-offs: a specialised team takes the users away, because demanding the work without providing people is seen as an order with no resources [@wright2020].

The money for this exists. The joint departure frees £360 thousand and costs the two areas 25 plus 30. Any split that returns to each at least what it spends leaves everyone the same or better off, with some to spare. The fund is rarely created because the saving appears in the budget of someone who did none of the work. Agree that rule with finance before you discuss scores.

## When two companies join, the list of systems is read as a list of people
Banco Alameda has bought Financeira Ipê. On the first Monday, Nádia, the principal, opens the spreadsheet of duplicated systems. There are two current accounts, two fee calculations, two customer registers. She talks about parts. Across the table, the 25 people in Ipê's technology team read something else: *if Alameda's fee calculation stays, so does the manager who looks after it*.

Both readings are right. An old system lives in the heads of those who maintain it. Choosing the part also chooses who knows, who teaches and who now has to ask. Whoever presents the list as a technical matter is not lying, and loses the room all the same.

| Who | What they want | The fear they rarely say |
|---|---|---|
| Ivo, Alameda's technology director | One bank, with one cost | Paying for two teams for years and hearing that "the purchase did not pay" |
| Lorena, Ipê's technology director | That her team's good work survives | Reporting to someone who was her peer, or not even that |
| Jonas, who maintains Ipê's fees | To know whether he has a future there | Being the last to understand that he has none |
| Nádia, who recommends | A choice by criterion | Lending her name to a decision already taken |

Jonas's calculation is the healthiest on the list: a score of 4, against Alameda's 2. And he is the only one who knows it. He had an offer from outside on Friday.

**What is known about people who were bought.** Using United States census records, J. Daniel Kim compared people who arrived at a company because it had bought theirs with similar people the same company hired in the same year. In the first year, 34% of the former left and 12% of the latter [@kim2020, p. 21]. His explanation is the lack of choice: whoever is hired decided to go; whoever is bought woke up somewhere else. Among the people bought, those who earned more left more, though only after two years [@kim2020, p. 24]. These are young technology firms, from 1990 to 2011. Applying the rate to Ipê is an exercise, and not a forecast: of 25 people, 34% is eight or nine; 12% is three.

**And what points the other way.** In Brazil, Thaís Guelfi compared the work values of 535 people at a bank after an acquisition. Those who came from the bank that was bought and those already at the buyer did not differ significantly. She reads this as a sign of an integration well done [@guelfi2014]. There is another possible reading, which is this lesson's: the survey heard those who **stayed**. Those who did not recognise themselves there may already have left. We read the abstract.

**How much to join?** Julia Bodner and Laurence Capron reviewed the research on what happens after a purchase. The central dilemma has two sides. Integrating allows coordination, through shared systems and departments. Integrating also takes autonomy from the company that was bought, with possible harm to innovation, motivation and people staying [@bodner2018, p. 5]. No single degree is right for every area.

| Path for Ipê | What is gained | What is lost |
|---|---|---|
| Absorb everything in six months | One cost, one rule, one answer for the directors | The chance to learn what Ipê did better, and a good share of those who knew |
| Leave it separate | People and pace preserved | The promised saving, and two numbers for the same customer |
| Separate the decisions: first the people, then the systems, area by area | Whoever chooses the part already knows who will look after it | Two months with no saving at all, and Ivo explaining that |

Nádia recommends the third, with three dates on the same page. **Within 30 days**, each person at Ipê knows whom they report to and until when their job is guaranteed, or hears honestly that there is no answer yet and on what day there will be. **Within 60**, the destinations of the systems come out, with the criterion written first and people from both houses assessing both lists. **Within 90**, the first migration begins. By the criterion, the calculation that stays may be Ipê's. If the company that was bought wins on no row at all, the spreadsheet is measuring who ordered it filled in.

The price is real. For two months, the bank pays for both servers. And Ivo will have to tell a manager at Alameda that hers is the system that goes. Kim offers modest comfort to those who buy a second time: earlier experience went together with losing fewer people in the cases where the two firms matched badly [@kim2020, p. 26].

::: exemplo Three scenes the course has already shown, now with two companies
**Two equal registers may be one.** In [aula:fonteverdade], the relationship score matched in two systems because one copied the other. Between Alameda and Ipê it is the reverse: "active customer" has the same name and two different sums. It is the conversation about three definitions in [aula:projeto4], with the difference that one side now thinks it lost the war before speaking.

**The date people read in a schedule.** In [aula:doislagos], the old lake had a day to end, and those who looked after it deserved to know before reading it. Here, 25 people look for their own name in every file that leaks.

**The box that leaves the drawing.** Nilo, in [aula:umponto], accepted staying out of the figure because someone talked to him the day before. Lorena can also accept losing a row. What she does not accept is finding out in the meeting.
:::

### What the law has already decided for you
Two rules come before any architectural opinion. The texts were read on 30 December 2026, and applying them to the case is work for the legal team.

**The contracts continue.** Under Brazilian labour law, changing the ownership or the legal structure of a company does not affect employment contracts or rights already acquired, and the successor answers for the labour obligations, including old ones [@clt1943, art. 10, 448 and 448-A]. "From now on you follow our rule" may be false.

**Before approval, you are still competitors.** Certain purchases must go through Cade, the Brazilian competition authority, depending on the groups' turnover. In those cases, completing the deal before the decision is forbidden, and competitive conditions must be kept until then, on pain of nullity and a fine [@lei12529, art. 88, § 3 and 4]. The authority's guide lists what calls for care: prices, main customers, plans and also **employees' salaries**. It suggests aggregated data and a separate team, bound to secrecy, for whatever does need to be seen [@cade2015, p. 7, 8, 11]. The spreadsheet Nádia would love to fill in October can perhaps be opened only in March.

## Separating is integrating too, the other way round
Two years later, Alameda decides to sell its insurance area. The question is reversed: what does that area use today without knowing it belongs to others? Access, payroll, the customer register, the supplier contract, the person who answers at 10 pm. All of it sat in the "already exists" column. Now it has a price and a deadline.

Kevin Corley and Dennis Gioia followed a successful unit that became an independent company. What they found at the centre of the change was a shared ambiguity about **who we are now**, along with the feeling of too much change at once [@corley2004]. It is one case, and we read the abstract. It warns that the independence party and the loss of the name happen in the same week, to the same people.

Three questions serve companies, and also two areas of the same house about to be joined or divided.

1. **What does each side use from the other without paying?** Turn the answer into a transition service, with a price, someone responsible and an end date. Without a date, the separation lasts for ever.
2. **Who serves both sides and will have to choose one?** Talk to that person before drawing the box.
3. **Which conversation will end up far away?** Every division moves someone apart. [aula:gestor] has the table, and [aula:conway], the effect on systems.

**One step up.** A principal makes sure that the criterion for the parts is the same for both houses. A director reads the scene by the clock: the saving was promised to the board with a date, and nobody promised a date for the people. She puts both on the same sheet and accepts being held to the second. The announcement to those who change teams, the manager whose post disappears and the farewell are in [aula:mudar].

## Where to start when there is only one team
Once the futures are decided, the order is missing. Suppose three switch-offs that the same team does one at a time, with the numbers of the case at the end of this lesson: Collections takes 2 months and frees £150 thousand a year; Fees, 4 months and £180 thousand; Accounts, 8 months and £250 thousand. The temptation is to begin with the biggest.

While a project waits in the queue, the bank goes on paying for it. The avoidable expense of an order is the sum, for each system, of the month in which it finishes times the monthly amount it would free.

| Order | Finish in months | Paid while waiting |
|---|---|---|
| Accounts, Fees, Collections | 8, 12, 14 | £522 thousand |
| Collections, Fees, Accounts | 2, 6, 14 | £407 thousand |

The second order costs £115 thousand less, for the same work. The rule behind it is to divide the saving by the time and start with the highest ratio: £75 thousand per month of work for Collections, 45 for Fees and 31 for Accounts.

::: demonstracao Why the ratio decides
Take two neighbouring projects in the queue, X and Y, with durations $d_X$ and $d_Y$ and monthly savings $e_X$ and $e_Y$. Swapping the two does not change when any other finishes. With X first, Y waits an extra $d_X$, and that costs $e_Y d_X$. With Y first, X waits an extra $d_Y$, and that costs $e_X d_Y$. X should come first when $e_Y d_X < e_X d_Y$, that is, when $e_X/d_X > e_Y/d_Y$. Any queue out of this order has two neighbours the wrong way round, and fixing them lowers the cost. So the queue sorted by the ratio is the best.
:::

The rule assumes that nothing prevents the swap. Something almost always does. Collections in the case can stop only after February. Contracts have dates. A system does not leave before those that consume it. Use the ratio to draw up the first draft and then let the calendar correct it. If the correction changes everything, the calendar is your real constraint, and the value score matters less than it seemed.

# quebre
## The slide gets the sum, the date and the owner of the saving wrong
The waterfall in the first pass showed one mistake: treating an allocated cost as cash. There are two more, and they survive even when the sum is right.

The **date**. An annual licence paid in January returns nothing to someone who switches the system off in March. The date that rules is the contract renewal, minus the notice period. The 2026 guide from the American Department of Defense records as a lesson that transitions go better when they coincide with decision points that already exist, such as contract renewals [@dow2026, p. 7].

The **owner**. Freed hours do not turn into money by themselves. Either someone redirects those hours to a piece of work with a name, or they evaporate in meetings. The same list of lessons notes that areas are more willing to retire systems when they can see where the saving goes [@dow2026, p. 7].

| Line of the saving | Becomes cash when | Who signs |
|---|---|---|
| Licence | The contract is not renewed | Procurement |
| Share of the server | The whole server is switched off or made smaller | Infrastructure |
| Team hours | A planned hire is cancelled, or never | The team's manager |
| Supplier support | An amendment reduces the scope | Procurement and legal |
| Risk avoided | Never; it is a real gain of another kind | Risk department |

The last line protects the honesty of the sum. Reducing the chance of a serious failure has value, sometimes more than everything above it. Add it up in another column, under another name.

## Ten years, three reports and the inventory once again
The United States Department of Defense is the longest public case we found.

**2016.** The GAO examined 24 federal agencies. Four fully met all four practices of a good application inventory, and Defense was one of them. It then looked closely at how six agencies rationalised. At Defense, about 1,200 systems did not go through the central review. There was a plan to reduce financial systems from 327 to 120 by 2019 [@gao2016, p. 14].

**2022.** A new report. The department was still on the first of the six steps recommended by the government. A working group created for this was disbanded two months after receiving its formal charter, because the leadership preferred a broader approach [@gao2022, p. 29]. It was not settled who answered for success, nor what measure would show it [@gao2022, p. 30].

**2026.** Version 1.0 of a rationalisation guide appears. Among the lessons learned, one says that incomplete inventories undermine execution, and another that the work is permanent, not a project with an end [@dow2026, p. 7].

We did not find, in this search, a public account of what became of the plan to reach 120. The lesson is not that those people did poor work. The department had money, orders from above, external audit and a good inventory. What it lacked was an owner with the power to decide between areas, and each change of leadership reset the clock. A portfolio of 40 systems can have the same problem in miniature.

## Assessing everything costs money too, and the other side is partly right
The GAO recommended collecting the cost, health and value of every application. Two departments replied with an objection that deserves to be taken seriously. Defense said that the cost of gathering and maintaining more data, in greater detail, might outweigh the benefit [@gao2016, p. 14]. Homeland Security said it was not clear that the effort would pay for itself [@gao2016, p. 16].

The report itself gives ammunition to both sides. There are large examples: 202 million dollars accumulated by 2015 from reorganising user support [@gao2016, p. 16]. Note that what was merged there was a **service**, not a list of programs. And there are modest ones: a science agency's change of e-mail avoided 60 thousand dollars in 2014 [@gao2016, p. 20].

This lesson's answer is to assess in two passes. In the first, half an hour per system and three questions: how much cash it costs a year, when the contract ends, who would miss it. Only those with a lot of money, a lot of risk or a lot of doubt go on to the full assessment. The worst possible waste is spending more on assessing a system than the system costs.

## The worthless paper that came to be worth everything
This case is about people who lost rights, and technology has a small and serious part in it.

Between 1948 and 1973, many people from Commonwealth countries moved to the United Kingdom. A 1971 Act gave those already living there the right to remain. Many were never given a document, and the Home Office kept no record confirming each person's status [@nao2018, p. 5].

In June 2009, the UK Border Agency approved the disposal of millions of paper records. Among them were old landing slips. The justification cited the duty not to keep personal data longer than necessary, and the agency judged that the slips had limited value. The destruction came later [@channel42018].

From 2014, new laws began to require proof of status to open a bank account, get a driving licence and receive benefits [@nao2018, p. 5]. The slip that had hardly any use became, for some people, the only record of their date of arrival. Two lawyers interviewed by the press said that it would not be enough on its own and would help a great deal alongside other evidence. One of them estimated that the number of people for whom the slip would change the outcome was very low, and not zero [@channel42018].

```svg alt="Timeline: the record's value is low in 2009, when disposal is approved, and jumps in 2014, when the law starts asking for proof" legenda="An illustration with no measured scale. The yellow line is the record's value to the people who needed it. It rises because of a rule that came after the decision to dispose of it."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">The slip did not change. The rule did.</text><path d="M40 60V200H384" fill="none" stroke="#64748b" stroke-width="2"/><path d="M40 176H244V84H376" fill="none" stroke="#facc15" stroke-width="4"/><path d="M130 60V200" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 5"/><path d="M244 60V200" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="5 5"/><text x="130" y="222" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">2009</text><text x="130" y="242" font-size="15" text-anchor="middle" fill="#fb8b8b">disposal approved</text><text x="262" y="222" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">2014</text><text x="262" y="242" font-size="15" text-anchor="middle" fill="#6aaeff">law asks for proof</text><text x="310" y="74" font-size="15" text-anchor="middle" fill="#facc15">high value</text><text x="70" y="166" font-size="15" text-anchor="middle" fill="#facc15">value</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#e6edf3">A value score is one day's snapshot.</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M40 176H244V84H376"/></circle></svg>
```

The greater harm came from the policy that demanded proof from people who had never been given a document, not from the disposal. For this lesson, though, there are three points about the "value" column.

1. **A value score is a snapshot.** It was reasonable in 2009 by the rules of 2009. The value of a record depends on questions that have yet to be asked.
2. **Whoever gives the score is not whoever needs the paper.** To the agency, the slip was a box in a basement. To the person, it was their history. Nobody from that second end was in the room.
3. **Both obligations were real.** Keeping things for ever also violates rights. The way out is not "never delete". It is to ask, beforehand, who else can prove the same fact, and to tell those who depend on it.

## Rare use has an owner, and sometimes it is always the same group
In the Chrome browser, a feature may be a candidate for removal when it appears in fewer than 0.03% of page loads [@mirian2019, p. 4]. It is a clear, public criterion and far better than opinion. The authors of the research themselves show the hole in it. In one case, use across all platforms combined was well below the limit. Looking only at Android phones, it was 0.23%, more than seven times the limit [@mirian2019, p. 7].

The average hid a group. In a bank's portfolio, the group may be the country branch with a poor connection, people who use a screen reader, the older customer who trusts only a printed statement, the client paid by court order. A system with 0.5% of the use may be 100% of someone's service.

::: exemplo One more question at gate 2
Next to "how many use it", write "**who** uses it and what that person does if this ends". If the answer is "goes to the branch", ask how far away the branch is. Disability and consumer law may have something to say about the alternative on offer, and that reading belongs to the legal department.
:::

## Going back is part of the method
In 2017, Chrome began to stop videos from playing sound by themselves. The target was noisy advertising. Games made for the web depended on the same feature and broke. The effect was so large that the team postponed the change to a later version [@mirian2019, p. 3].

Read the episode without irony. This was a team with measurement on a world scale, a written rule, public notice and people dedicated to the subject. Even so, a group of legitimate uses appeared only when the thing stopped. The difference between a scare and a disaster was being able to postpone.

The research examined 117 removals and sorted them by reason: security, a standard that changed, a feature that never became standard, inconsistent behaviour, tidying up [@mirian2019, p. 4]. The authors argue that different reasons deserve different limits. A security flaw justifies cutting with more people complaining; a tidy-up does not. Take the idea to each system's sheet: write down the **reason for the ending** and let it define how much inconvenience is acceptable and how much notice people deserve.

## In three Brazilian banks, cutting costs was the weakest result
A bank merger is rationalisation with a deadline and an audience: two portfolios become one. Marcel Ginotti Pires and Reynaldo Cavalheiro Marcondes studied three of the country's largest acquirers, with interviews with 6 executives and 72 questionnaires from professionals who took part in the integrations [@pires2017, p. 171]. Where the buyer imposed its own systems, those of the acquired bank were discontinued.

People reported gains in efficiency and capacity. The reduction of technology costs received one of the lowest ratings, and the authors record their surprise, because it contradicts the literature. On the negative side there are two losses: hardly any record was kept of what had been learnt, and professionals with great knowledge of the systems left [@pires2017, p. 177].

Read it with the limits in view. These are the opinions of those who did the work, the sample is small, and the share explained by the model was 0.235, a moderate value [@pires2017, p. 173]. Even so, the message is useful to anyone about to promise the board 30%: in Brazil, people who went through this in three large banks saw efficiency and capacity before they saw money.

## Counting closed addresses does not say whether the service improved
In 2019, a decree created the Brazilian federal government's single portal. Agencies had until 31 December 2020 to move the content of their sites and to switch off the old addresses or redirect them [@decreto9756]. The state technology company announced an expected saving of about 100 million reais a year from having a single site [@serpro2019]. The official page gave a planned investment of about 43 million to the end of 2020 [@govbr].

The rule was right on a point that many companies forget: **switch off or redirect**. Someone who had kept the old address did not have to knock on a closed door. It was also right to turn off the tap, because registering a new address came to depend on authorisation.

What is missing is what came after. We did not find, in this search, an independent evaluation comparing the expected 100 million with measured spending, nor one that says whether people became able to find what they were looking for. The forecast may have come true. A reader today has no way of knowing, and that is the defect your switch-off sheet can avoid with one line: "check the saving on such a date".

## Medicine finds it hard to stop too, and has tested remedies
Doctors know the problem of abandoning a practice that does not help, such as prescribing antibiotics for a virus. A 2025 review gathered 140 randomised trials, carried out in primary care, that tested ways of reducing this kind of care [@raudasoja2025].

Teaching professionals **and** showing each one their own figures reduced low-value care, with an odds ratio of 0.73 and a 95% interval between 0.63 and 0.84. The authors have moderate confidence in that result. Each measure alone may have a smaller effect, with low confidence. Only 17 of the 140 studies checked whether necessary care had fallen as well, and in 16 of them it had not [@raudasoja2025].

What can be brought across, with the caveat that a portfolio of systems is not a surgery: **a general warning yields little, and a person's own figures, returned to whoever decides, yield more.** Send each area the cost, the use and the renewal date of its own systems, every quarter. And check the side effect, because hardly anyone does: has something necessary stopped being done?

## Money already spent weighs on us, though less than people say
"We have invested 20 million in this" is the sentence most often used to save a system. The money has already gone and will not come back with any of the choices. The decision ought to look from here onwards.

The effect exists and has been measured many times. One team repeated, with 821 people, three studies from a classic paper of 2001. The effect of money spent appeared, smaller than in the original. So did that of **time** spent, which the original had not found [@petrov2023]. These are imagined scenarios in a questionnaire, a long way from a real committee.

Be careful with the convenient accusation. An area that defends its system may be stuck in the past or may know of a risk you have not seen. The managers in the study by Furneaux and Wade cited in the first pass spoke of risk. Treat it as information first. Ask: "if this system were offered today, for the cost still to be paid, would you accept it?". The question takes the past off the table without calling anyone stubborn.

## A target for quantity teaches people to hide
Tell an organisation that 30% of its systems have to go and watch what happens to the count.

| Manoeuvre | What appears | What happened |
|---|---|---|
| Merging names | Three systems become "modules" of one | Nothing was switched off |
| Changing lists | The system becomes a "spreadsheet" or an "automation" | It left the catalogue and lost its security review |
| Picking the light ones | Twenty switch-offs in a quarter | The three that cost money carry on |
| Switching off with nowhere to go | The target is met in December | In March, someone redoes the work by hand |

The table is this lesson's, based on familiar practice and not on a study. The second item is the dangerous one, because the target worsens the very thing the catalogue protected. How to build and maintain that catalogue is the subject of [aula:catalogos].

If the board wants a number, offer three that hold up better: money that left the budget and was checked by finance, unsupported systems that still hold sensitive data, and average time to change a business rule. All three get worse when someone pretends.

## When it is better to leave things alone
The United Kingdom estimated that 28% of central government departments' systems were legacy in 2024, up from 26% a year earlier. Most public bodies had no complete register of the risk [@dsit2025]. In the United States, of the ten critical systems named in 2019 as most in need of modernisation, three were finished by February 2025. In a new list of 11, only 3 had a plan that said in full what to do with the old system [@gao2025].

These numbers tend to be read as a lack of courage. They also show that replacement is hard and that starting without finishing is a common condition. Paying for both systems for years can be worse than paying for the old one.

Leave it alone when the piece is isolated, cheap and supported, and nobody needs to change it. Google's chapter on the subject says clearly that age, by itself, does not justify retirement [@wright2020]. Leave it alone too when there are not enough people to reach the last gate. An organisation can bear a limited number of switch-offs at the same time, the same chapter reminds us, like a city that cannot resurface every road in the same month.

::: debate Is having fewer systems a good objective?
**In favour:** each system fewer reduces attack surface, contracts, knowledge to maintain and connections to test. A plain target moves people who would never read a report.

**Against:** the count ignores size, connections and function. The car manufacturer's data suggest that cost follows interfaces, processes and people served. And independent duplication buys safety.

**When each side is right:** with many small, isolated systems and no owners, each ending is almost pure gain, and counting helps. When cost is concentrated in a few highly connected systems, the target for quantity distracts. Find out which situation you are in before choosing the measure: sort the systems by cash spent and see how many make up 80%.
:::

# agora
## A switch-off sheet that someone else can check
The list of futures fits in a spreadsheet. Each system that is going to end needs a sheet of its own. This is the one for the old report, filled in. The case and the numbers are fictional.

| Field | Old report |
|---|---|
| Future | Retire |
| Function it performs | List of dormant customers, used by the collections area until 2024 |
| Who uses it today | No access in 60 days. Yearly cycle not yet seen: the January close is still to come |
| What each person does next | Collections has used the new query since 2024; the controller's office confirms in January |
| Data | Five years of lists. Archive those of customers in litigation; delete the rest |
| Rule that requires it | None for the report. The source records have their own retention |
| Leaves the budget | £90 thousand a year, from 1 March, if notice is given by 1 December |
| Does not leave the budget | £120 thousand of server; £90 thousand of hours, which move to the fees project |
| Way back | Copy of the server for 12 months; back within 4 hours |
| Current gate | 4: one-day outage booked for 14 January |
| Answers for the ending | A named person in the collections area |
| Check the saving on | 30 April, with finance |

Three lines hardly ever appear in the spreadsheets that circulate: **what each person does next**, **way back** and **check the saving on**. The first protects people, the second protects the decision and the third protects the next rationalisation, which will win approval sooner if this one has proof.

## Exercises, from recognition to proof
::: exercicio 1. Five systems in a school network
Give each a provisional future and write down the fact still needed to confirm it: (a) electronic report cards, used by every family, with support ending in 8 months; (b) a mimeograph register, with no access for 3 years; (c) a school-meals allergy list, made by a nutritionist in a personal database; (d) a new and stable enrolment system, opened once a year; (e) school records of pupils from the 1990s, slow and consulted twice a month.
:::

::: solucao
(a) Migrate. You need to know how long the replacement takes: if it is more than 8 months, the first step is to negotiate an extension of support. (b) Retire. You need to confirm that the assets team does not use it as a register of property. (c) Migrate urgently. The value is very high, because it protects children, and the health is the worst possible: one file and one person. No list of "systems" would have shown it. (d) Keep. Rare use is what you would expect, and 60 days of watching would condemn it if they began in May. (e) The obligation is to the **records**, not to the program. You need to compare the price of keeping it with that of moving the documents to a legible archive.
:::

::: exercicio 2. The size of the window
A system has two possible rare uses, independent, each once a year on an unknown date. You watch for 90 days. What is the chance of both existing and of your seeing neither? And if one of them is quarterly, on a 91-day cycle, and the window is 45 days, what is the chance of seeing it?
:::

::: solucao
For each yearly use, the chance of missing it is $1 - 90/365 \approx 0.753$. Both are missed with $0.753^2 \approx 0.57$. More than half the time, ninety days of silence live alongside two people who are going to complain. For the quarterly one, $45/91 \approx 0.49$: almost heads or tails. The sum assumes independence. If both uses belong to the same close, they appear or disappear together, and the chance of missing both rises to 0.75.
:::

::: exercicio 3. The date that is worth money
A system's licence costs £120 thousand a year and renews itself on 1 March unless notice is given 90 days in advance. The team switched the system off on 15 January and celebrated. How much was saved that year?
:::

::: solucao
Nothing. Notice should have been given by 1 December. The contract renewed for another twelve months, and the bank will pay £120 thousand for a program that is switched off. It is still worth reading the contract: some allow you to reduce the quantity or swap it for another product. The lesson is about order: checking the contract calendar comes **before** the scoring workshop, because it tells you which decisions have a deadline and which can wait.
:::

::: exercicio 4. Two servers and a bridge
Server X costs 90 a year and houses A, B and C. Server Y costs 40 and houses C and D. The net costs of retiring are: A 20, B 50, C 30, D 5. Work out the gain of {A, B, C}, of {C, D} and of {A, B, C, D}. What would the team for server X conclude if it worked alone?
:::

::: solucao
{A, B, C}: $90 - 100 = -10$. {C, D}: $40 - 35 = 5$. All four: $130 - 105 = 25$. The X team, alone, would conclude that it is not worth it. The Y team would be happy with 5. Only someone looking at both sees 25, because C sits on both servers and its exit cost is paid once. That is a concrete argument for having someone who looks at the whole portfolio. Notice too that the result depends on C. If removing C costs 56 instead of 30, all four together give $-1$, and the recommendation changes.
:::

::: exercicio 5. The union of two good answers
Suppose $S$ and $R$ are both sets with the maximum gain $M$. Show that retiring every system in $S \cup R$ also gives gain $M$. What does this say to a board divided between the two proposals?
:::

::: solucao
Begin by showing that $g(S \cup R) + g(S \cap R) \ge g(S) + g(R)$. Take the systems in $S$ that are not in $R$ and add them one at a time. Starting from $S \cap R$, you arrive at $S$, with a total change of $g(S) - g(S \cap R)$. Starting from $R$, you arrive at $S \cup R$, with a change of $g(S \cup R) - g(R)$. At each step, the set you add to in the second sequence contains the one in the first. By the theorem in the section on how it runs, each addition yields at least as much there. Adding up the steps, $g(S \cup R) - g(R) \ge g(S) - g(S \cap R)$.

Now use $g(S) = g(R) = M$. The right-hand side is $2M$. No set exceeds $M$, so the sum on the left reaches $2M$ only if $g(S \cup R) = M$ and $g(S \cap R) = M$.

For the board: if both proposals really are optimal, there is no need to choose. Doing both is as good. So is doing only what they have in common, and that is a sensible place to start, because nobody disagrees.
:::

::: exercicio 6. "It is mandatory"
A manager says her system cannot go on the list because the regulator requires it. Write three questions that respect the possibility that she is right.
:::

::: solucao
"Which rule and which article? I want to put it on the sheet so that nobody asks again." "Does the rule call for this program, for these data or for this result?" "Until what date does it apply to the data we already have?" The first may end the conversation in the manager's favour. The second usually shows that the obligation is to the information. The third turns "for ever" into a period. Avoid "are you sure?", which calls for a defence and brings no fact.
:::

## A qualifying case: 30% by December
::: exercicio 7. The combined portfolio
Banco Alameda has bought Financeira Ipê, a finance company. Both are fictional, and the amounts are in thousands of pounds a year. On 1 October, the board asks for "30% of systems switched off by 31 December". There are eight on the list.

| System | Cost on the spreadsheet | Leaves the budget if it ends | Renews in | People a month | Value | Health |
|---|---|---|---|---|---|---|
| Accounts, Alameda | 900 | 300 | June | 2,100 | 5 | 4 |
| Accounts, Ipê | 400 | 250 | February | 340 | 4 | 2 |
| Fees, Alameda | 500 | 120 | no contract | 60 | 4 | 2 |
| Fees, Ipê | 300 | 180 | September | 25 | 3 | 4 |
| Collections, Ipê | 200 | 150 | January | 0 in 60 days | 1 | 1 |
| Contracts, Ipê | 80 | 60 | December | 3 | 1 | 2 |
| Room booking, Alameda | 40 | 10 | no contract | 400 | 2 | 4 |
| Braille statement, Ipê | 30 | 30 | March | 11 | 1 | 3 |

The project office proposes switching off Collections, Contracts and the Braille statement: "three systems, 37.5% of the list, a saving of 310". A lawyer mentions that she uses Collections every February, for a class action. The person who maintains Fees at Ipê has received an offer from another company. The chief executive has already announced the percentage to staff.

Write the reply to the board in no more than two pages. Deal with: (1) what is wrong with the proposal, with numbers; (2) what each proposed switch-off would cause; (3) your plan, with dates and money; (4) what to say about the 30%.
:::

::: solucao One defensible answer, with comments
**(1) Numbers.** Three out of eight is 37.5%, and the figure of 310 adds up the spreadsheet. What leaves the budget is $150 + 60 + 30 = 240$. Even that is not assured: Contracts renews in December, and the notice period may already have passed.

**(2) Effects.** Collections has no access in 60 days and a certain use in February. This is the window from the lesson. Switching it off in December leaves the lawyer without evidence in a case. Contracts has a retention period that has not even begun for active customers; the program can go once the documents are somewhere else, legible. The Braille statement serves 11 people, and the score of 1 measured quantity. For them, the value is 5. The function has to exist in the bank that remains, and the legal department should say what the law requires.

**(3) Plan.** The money is in the duplicated pairs. Migrating Ipê's accounts to Alameda's frees 250. Keeping only one fee calculation frees 180 or 120. Ipê's has health 4 and only one person who knows it; Alameda's has health 2 and more people. Decide within 60 days, with a calculation test on both. This week, talk to the person who may leave: recognition, a date and someone paired with them to learn.

Dates: in October, notify the supplier of Ipê's accounts system and ask for a six-month extension, because migrating 340 users by February is a gamble. In March, after the lawyer has finished with it, a test outage of Collections. If it renews for a year in January, negotiate a short renewal. In June, the Braille statement produced by Alameda, with the 11 people testing it beforehand. By October of the following year, Ipê's Accounts, one of the fee calculations and Collections come to an end. What leaves the budget, per year, is $250 + 180 + 150 = 580$ if Ipê's calculation is the one that ends, or 520 if it is Alameda's. That is more than twice the 240, with the same number of switch-offs.

**(4) The 30%.** Three out of eight is the same 37.5%, ten months later. Offer the board a sentence it can say without contradicting itself: "in December, the three futures are decided, with a date and an owner; the money leaves in 2027". Show the price of haste: a February without evidence in the class action and eleven people without a statement.

**Another answer also holds up.** Switch off Room booking and the Braille statement in December with a replacement ready, to meet part of the announcement, and protect the chief executive's credibility. It costs little money and may buy patience for the expensive pairs. It is defensible only if the replacement for the statement really exists on the day of the cut.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Money | Accepts 310 | Reaches 240 and separates the allocation | Shows 580 against 240 and ties each amount to a date |
| Rare use | "Nobody uses it" | Mentions February | Relates it to the size of the window and changes the date |
| People | Do not appear | Mentions the 11 and the lawyer | Questions how the value score was made and looks after the person who may leave |
| Decision | Meets or refuses the 30% | Proposes the duplicated pairs | Gives the board an honourable way out and an alternative with its price |

## The criterion, the panel and the owner of the system that loses
::: exercicio 8. Four votes against one
Ivo puts together the group that will choose the fee calculation: four people from Alameda, and Jonas. Vilma, who has looked after Alameda's calculation for nine years, is one of the four. Facts: health 2 at Alameda and 4 at Ipê; three people know Alameda's, and only Jonas knows the other; Alameda's serves 60 people a month, and Ipê's, 25. Ivo writes: "they are five technical people, they will sort it out". Write: (a) your reply to Ivo, in up to six lines; (b) the criterion, in up to five lines, to circulate before any score; (c) what you say to Vilma if her system loses.
:::

::: solucao A defensible answer, with comments
**(a)** "The group has four votes on one side and one on the other, and two people assessing their own work. If Alameda wins, Ipê will not believe it, even if the choice is right. I propose two people from each house and one from outside, from finance. Vilma and Jonas explain the systems, answer questions and give no score. It costs a week."

**(b)** *1. Does the calculation get the same hundred cases right, chosen by both houses? If it fails, it goes. 2. How much does it cost to change a rule, in days, measured on the last real change? 3. How many people will be able to maintain it in six months, with training? 4. How much stops leaving the bank when the other one ends? 5. Tie: the one that makes fewer customers change stays.* The size of each house does not come in. The third line weighs against Ipê's, and it is honest that it should.

**(c)** "Ipê's calculation won on lines 1 and 2. Yours held the bank up for nine years, and that goes into the report in writing. You are not on the list of cuts for this migration: Ivo confirmed it today. I need you to find the rules nobody documented, and I want you to choose what you do next." Say the third sentence only if Ivo really has confirmed it.

**What is lost.** A week, and some of Ivo's goodwill, since he will hear that his group was lopsided. If the two calculations tie on being costly and slow, the week will have bought only trust.

**Also defensible:** keeping the five people, with scores given separately and published with the reason. **Not defensible:** choosing Ipê's "to send a signal": it is the same mistake, with the sympathy on the other side.

**Marking criteria (10 points).** Shows the conflict of interest without accusing anyone (3). The criterion can be checked by someone who was not there (3). Treats the risk of a single person as a fact, and not as a convenient argument (2). Gives Vilma the truth, the reason and a confirmed place (2).
:::

## A research project that fits in a term
**Question.** For each size of observation window, how many systems declared unused come back into use within a year?

**Method.** A retrospective study with access logs. Choose an organisation that keeps at least two years of log-in records for its systems; universities and public bodies are good candidates. For each system and each day of the first year, simulate windows of 30, 60, 90, 180 and 365 days. Mark when the window comes out empty and check whether there was use in the following 365 days.

**Data.** Date of access and system identifier. There is no need to know who had access. Aggregate by day before receiving the file, so that you do not process personal data needlessly.

**Analysis.** False alarm rate by window size and by starting month, with an interval obtained by resampling systems, not days, because days of the same system resemble one another. Compare it with this lesson's formula $1 - w/T$.

**Threats to validity.** Robots and automated tests count as use; separate them. Systems reached through a file or through another system do not appear in the log-in record. And whatever has already been switched off has vanished from the sample: the study sees only survivors.

# lembrar
## What is firm, what is reasonable and what nobody has measured
**Firm, because it is a sum or a proof.** An allocated cost is not a saving. The best joint choice can be invisible to someone who assesses one by one. Sixty days do not see a yearly use on an unknown date.

**Measured, with limits.** Experienced people are wrong about the use of their own systems, in one careful case study. Costs fall less than they rise, in 198 Brazilian firms. Operating cost follows interfaces and uses, in one car manufacturer. Showing people their own figures helps to abandon practices, in medicine.

**The opinion of those who do it.** The six gates, the two passes of assessment and the table of what to cut and protect are this lesson's proposals, supported by accounts and not by comparison.

**With no measurement that we have found.** How much an organisation saves, after a year, with a rationalisation programme, compared with a similar one that did not have one. Every saving figure we found was declared by someone with an interest in the result, and the GAO warns that the examples in its report are the agencies' own estimates.

## The underlying discussion: portfolio or garden?
The word **portfolio** comes from finance and brings an assumption: the items can be bought and sold almost without friction, and what matters is the set of risk and return. Those who think this way look for the ideal composition and reach it by large movements.

Those who maintain systems tend to speak another language. The items grow over one another, leaving is expensive and alters the neighbour, and the care never ends. The study by Mehrizi and colleagues is closer to that image: ending is a process that goes back and forth, and sometimes strengthens what is about to end [@mehrizi2019]. The theorems in this lesson stand in the middle. They treat the portfolio as a set, and what they show is precisely that the items are not independent.

The choice of image changes the budget. Someone who sees a portfolio funds a project with an end. Someone who sees a garden funds a routine. The American guide of 2026, after ten years of attempts, writes that rationalising is a permanent discipline [@dow2026, p. 7]. A small organisation can have both: a clear-out with a starting date and one day a quarter for the rest of its life.

## Three open questions and how to investigate each
::: aberto How much of the promised saving reaches the budget?
**Why it is open:** Pires and Marcondes suggest measuring the financial return of systems integration as a next step, because it is hard to obtain from technical areas [@pires2017, p. 178].
**Method:** follow a sample of switch-offs from approval and compare the promise with payments that really ended 12 and 24 months later.
**Data:** approval sheet, contracts, payments and staffing.
**Threat:** those who open their books tend to be those who did well. Ask for the complete list of approvals before choosing the cases.
**What would change the conclusion:** if the ratio of delivered to promised stays close to 1 even when costs are shared, the central warning of this lesson is overstated.
:::

::: aberto Does evidence from the system improve the decision, or only confidence in it?
**Why it is open:** Karper and colleagues conclude that talking to people is necessary and not sufficient, and call for practices that combine accounts with evidence taken from the system [@karper2026, p. 9].
**Method:** two teams assess the same portfolio, one with interviews only and the other with interviews and usage logs. A year later, count the switch-offs that had to be reversed.
**Threat:** wrong switch-offs are rare, and a single company does not give enough cases. Several will have to be brought together.
**What would change the conclusion:** if the regret rate is the same, the expensive collection of logs needs another justification.
:::

::: aberto Who goes without when a little-used service ends?
**Why it is open:** the criteria we read measure volume. The Chrome study shows a case in which the average hid an entire platform [@mirian2019, p. 7]. We did not find work that follows people after the switch-off.
**Method:** before closing little-used digital public services, invite those who use them and interview the same people three and nine months later.
**Ethics:** consent, accessible language and results returned to participants. Those who lost the service cannot be only a source of data.
**What would change the conclusion:** if most people find an equivalent alternative on their own, gate 3 can be lighter for similar services.
:::

## What would make this lesson change its advice
Three findings would be enough. A study with a comparison showing that targets for quantity reduce verified spending as much as cash targets do would bring down the table of manoeuvres. A series of switch-offs in which 60-day windows cause almost no regret would say that yearly uses are rarer than the 30% hunch. And cost data showing that server spending falls little by little, system by system, as with pay-per-use cloud billing, would weaken the argument about the set: there the allocation comes close to cash.

That last one is already partly true. When each system pays for what it consumes, switching one off frees its consumption in the same month. The shared server leaves the story and leaves relatives behind: the licence sold in bands, the team, the minimum contract with the provider. Look for what is still shared, because that is where the spreadsheet misleads.

## Take this with you on Monday
1. Ask finance for the list of technology contracts with the renewal date and the notice period. Mark those that end within six months.
2. Sort the systems by the money that **leaves the budget** if they end. Deal first with those that make up 80%.
3. For each candidate for ending, ask who uses it once a year and in which month.
4. Draw who shares a server, licence or team with whom. Decide by group, not by row.
5. Give each ending an owner, a way back and a date to check the saving.

**When not to use it.** With a dozen systems that everyone knows, an afternoon's conversation settles it. When the decision to cut has already been taken, rationalisation becomes cover: say what is being cut and what is lost. And when the problem is a single system, large and ailing, look after that one; the portfolio can wait.

The decision taken here will have to be told to people who want to know different things. That is the subject of [aula:visoes].
