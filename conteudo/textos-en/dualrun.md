# ideia
## Three reasons to keep two systems, and each one ends in its own way
"We'll run both for six months" sounds like a plan. What it leaves out is why. There are three different reasons to leave the old system on, and they call for different evidence, dates and budgets.

The first is to **compare**. Both systems get the same work and someone checks whether the answers match. The second is to **split**. Part of the work already lives in the new one, part still lives in the old one, and the two parts have to talk. The third is to **keep**. The new one does everything, and the old one waits, as a way back or as an archive for look-ups.

| Reason | What you buy | What ends it | What usually goes wrong |
|---|---|---|---|
| Compare | Proof that the new one calculates correctly | The last difference explained | Comparing with no list of what is still to be seen |
| Split | A change in smaller pieces | The last wave leaving | One wave without a date holds all the others |
| Keep | A quick way back or access to the history | The end of the right or duty to keep it | Nobody remembers to close it |

A real project mixes all three. Stefan Strobl, in a doctoral thesis at the Vienna University of Technology, describes the replacement of the central system of a European airport, on which 26 other systems depended. An outage of more than an hour would close one of the two runways; four hours would close the airport [@strobl2019, p. 55]. The team moved functions a few at a time, compared the answers from both sides and kept an immediate way back to the old one at every moment. Strobl calls that way back an insurance policy and records the premium: the overhead was substantial, and the extra complexity of testing alone he describes as enormous [@strobl2019, p. 56].

::: definicao Dual run, in this lesson
The period in which two systems meet the same business need and both generate cost. It starts when the new one begins to charge and ends when the old one **stops charging**, not when people stop using it. The **cost of the dual run** is everything spent in that period that would not be spent if the change happened in an instant.
:::

The definition has a practical consequence. A system that nobody has opened for three months, with a live contract, is still in the dual run. The invoice does not know it has been abandoned.

## Two schools have argued about the overlap since the 1990s
Changing a little at a time has a name and an opponent. Michael Brodie and Michael Stonebraker proposed an incremental method, with eleven steps, to escape what they called "Cold Turkey": replacing everything in a single cut. To do it they built pieces that sit in the middle and translate requests and data between old and new, the gateways [@strobl2019, p. 17-18]. This is the school of the **accepted overlap**: it agrees to pay for both systems, and for one more piece, to shrink the size of each risk.

Bing Wu and colleagues replied with the "Butterfly" method, which tries **not to have** both in production. The old one stays live on its own. Its data are frozen and copied; whatever changes during the copy goes into a temporary store, which is frozen and copied in turn, and so on, until the last piece is small enough for a quick cut. It does without the gateways and spares people from using two systems [@strobl2019, p. 19].

Who is right? Strobl reads both and challenges both. In the first, the authors themselves admit there is no general solution for keeping the data equal on both sides. In the second, the final cut still happens all at once, with many of the risks it wanted to avoid, and the pieces that work the magic are very hard to build [@strobl2019, p. 18 and 20].

The disagreement is economic, although it was written as a technical one. The first school spends more **during** in order to spend less **if it goes wrong**. The second does the opposite. The choice depends on what an error costs and on how long the doubt takes to end. The rest of this lesson puts numbers on those two things.

Manoel Mendonça, in a master's dissertation at the Federal University of Pernambuco, adds a difference that changes who pays. When both run together, there are two arrangements. In the first, people move between screens depending on where the information is. In the second, they stay on the old one until the end, and every change has to be carried across again [@mendonca2009, p. 8]. The first charges those who serve customers. The second charges those who develop.

And there is the overlap nobody chose. Halil Kaplan, in a master's dissertation at the Middle East Technical University in Ankara, describes how it is born when a company buys a packaged product that does not fit: the adaptation takes longer than expected, the work carries on in the old system, and the organisation ends up maintaining both for a long time that was in no plan [@kaplan2010, p. 29].

## Hospitals have the same sum, under another name
British public health talks about double-running costs: the cost of opening a new service while the old one goes on treating people. The Health Foundation and the King's Fund, two independent bodies that study the health system, dealt with it in 2015 when they costed a fund for changing the model of care. They examined six earlier transformations and drew one lesson from the closure of the psychiatric hospitals: you have to fund the time in which the new is set up and the old shrinks little by little [@health2015, p. 17].

The report also makes a remark that holds for any investment committee. It is **particularly difficult** to raise money for the passage from one model to another, and the authors say they are not sure why [@health2015, p. 6]. One hypothesis, which is this lesson's: the new building has a photograph, the old service has defenders, and the crossing has no owner.

They separate three factors that decide the size of the bill: what the new one costs to set up, how long demand takes to leave the old one, and how much the new one really saves [@health2015, p. 34]. Swap "demand" for "policies" and you are back at the Farol insurance company. The second factor is the one technology spreadsheets tend to forget: switching the new one on does not empty the old one.

## What goes into the sum and what stays out
The rule comes from [aula:vpl]: only what changes because of the decision goes in. For the dual run it cuts both ways.

**In**, and often missing: running the new one before it replaces anything; the piece that keeps the data equal; testing done twice; the hours of whoever types everything twice; the extended contract; the people who know the old one and have to stay; every change of rule made in two places.

**Not in**, as a cost of the dual run: the old one's bill for the months in which it would be on anyway, and running the new one after the shutdown. Those are real costs of the systems, and they are already in [aula:tco].

Five neighbouring lessons look after parts of this subject. How to divert one journey at a time is in [aula:strangler]. How to compare answers without affecting customers, in [aula:sombra]. When spending comes back, in general, in [aula:payback]. The price of each month of waiting for any project, in [aula:atrasocusto]. The value of keeping an exit open, in [aula:opcoes]. What stays here is what none of them answers: what the middle of the road costs, and who ends it.

# imagine
## What the two rents show and what they hide
**Where it works.** Two rents cost more than either of them, and relief only comes when the key goes back. An empty flat charges the same as a full one. So does an almost empty system.

**Where it misleads.** The household decides alone, moves once and knows everything it owns. In a company there are boxes nobody can put a name to. A yearly report, a look-up by the legal team, a file sent to a partner: each of them may be discovered after the move. And the key is not in one person's hand. Those who pay the rent, those who still sleep there and those who signed the lease are often three different areas.

**What it hides.** Someone carries the boxes at night, after work. The analogy talks about the rent money and keeps quiet about the tiredness. In the system, it is the operations people, who check two screens and answer the telephone at the same time. That cost almost never reaches the slide, because it does not come with an invoice.

# preveja
## Six plus eight makes fourteen, and the answer was twenty-three
Paulo's mistake is a very natural one. He treated the overlap as a **delay**: the saving starts six months later, so the return comes six months later. He forgot that, in those months, the debt grows. The overlap postpones the start and increases what has to be recovered, at the same time.

You can say exactly how much each month delays the return. Call the old system's monthly cost $o$, the new one's $n$, the migration spending $K$ and the months with both switched on $T$. The fraction saved is $s = (o-n)/o$.

::: teorema Each month together delays the return by 1/s months
If $n < o$ and the costs are constant, the spending comes back at the instant
$$ V(T) = T + \frac{K + nT}{o-n} \qquad\text{and}\qquad V(T+1) - V(T) = \frac{o}{o-n} = \frac{1}{s} $$
:::

::: demonstracao
Compare with the world in which nothing changes and you pay $o$ a month. Up to month $T$, the plan has spent an extra $K$ and, each month, an extra $n$. The debt in month $T$ is $K+nT$. From then on, each month gives back $o-n$. It takes $(K+nT)/(o-n)$ months, counted from $T$. One more month in $T$ adds $1$ to the first term and $n/(o-n)$ to the second. The sum is $1 + \frac{n}{o-n} = \frac{o}{o-n}$.
:::

At Farol, $s = 40\%$, and each month together delays the return by 2.5. With six, $V = 22.5$; with nine, $V = 30$. As the books close at the end of the month, the first pass rounded them to 23 and 30.

The result has a surprising reading. **The smaller the saving, the dearer the overlap.**

| The new one saves | Each month together delays the return by |
|---|---|
| 60% | 1.7 months |
| 40% | 2.5 months |
| 20% | 5 months |
| 10% | 10 months |

A project that promises a 10% saving and plans a year of overlap has started out ten years in debt. It may be worth doing for safety, for a legal deadline or because nobody is left to maintain the old one. For the saving, it is not.

## Forecasting the saving is more common than measuring it
The United States government has a fund for modernising old systems. The audit office of Congress, the GAO, published in July 2026 what had happened to the money. Of the 68 projects, 24 promised savings: about 1.06 billion dollars. By June 2025, **13.5 million** had appeared, in 11 projects. The other 13 had not begun to save [@gao2026, p. 10 and 13].

That is 1.3% of the promise. The number deserves a fair reading. The GAO itself says it is not unexpected: almost all of the saving was planned for 2027 or later [@gao2026, p. 14]. It is this lesson's drawing on a national scale. The spending comes first, and the saving lives on the far side of the crossing.

What is worrying is the six projects that had finished and could already be held to their promise. Two had met the target or were on track. Four had not and were not [@gao2026, p. 14]. Six projects do not make a statistic. They do make a good question for the next committee: "of ours that have finished, how many saved what they promised?".

## Running both feels safer, and it also manufactures defects
Intuition says that two systems protect more than one. They protect against one kind of failure, the new one calculating wrongly with nobody noticing. In exchange, they create another kind that did not exist: the two disagreeing.

Strobl gathers signs of this. In a large migration published by another team, the surprise did not come from translating the code, where everyone expected the problem. It came from the complexity of the bridges that kept both sides running in parallel [@strobl2019, p. 93]. In an insurance organisation he followed, one of the old systems went on accepting entries while the new one was already in force. The master data ended up living in three places. Daily lists of errors kept a whole team busy, from technology and from the business, for **months**, until the old one became a receiver only [@strobl2019, p. 101].

Keep hold of the difference between two designs. If only one side writes and the other receives, a divergence is a lag, and it sorts itself out. If both write, a divergence is a conflict, and someone has to decide who is right, record by record. The overlap in which **both accept entries** is the dearest of all, and it is often approved without anyone naming it. The question that exposes it fits on one line: "for each piece of data, who is in charge today?".

## What makes someone want to replace, and what makes them give up
Brent Furneaux and Michael Wade asked technology leaders what makes them want to replace a system. In the 2011 study, with organisations in the United States and Canada, what counted was the system's shortcomings, the lack of support and the lack of integration with other systems. The money already invested, contrary to what theory and the interviews suggested, did **not** reduce the wish to replace to any important degree [@furneaux2011].

In 2017 the same authors looked at what gets in the way. In 112 responses, the perceived risk of the replacement lowered the intention. And past investment and complexity raised that perceived risk [@furneaux2017].

The two results seem to quarrel, and they fit together. Past spending does not hold the decision back directly. It holds it back from inside the fear: the more has been built on top of the old one, the more frightening it looks to leave. For whoever presents the plan, the lesson is clear. Showing that the old one is expensive answers an objection few people have. **Showing how to go back answers the one they do have.** The dual run is the most common answer, which is why its price needs to be on the same sheet.

There is a serious limit: both studies measure stated intention, by questionnaire. They do not follow whether anyone replaced anything, or how long it took. We read the abstracts, not the articles.

# rodar
## One more month costs the whole of the old system
At the meeting, Caetano counted 60 a month for the overlap: it is what the new one charges while both run. The decision Farol recorded says something else, that each month **beyond** the plan costs 100. Both sums are right, and the difference between them confuses a lot of people.

::: teorema The price of postponing the shutdown by one month is the old system's monthly bill
Fix a horizon of $H$ months, with $T \le H$. Total spending is
$$ G(T) = K + nH + oT $$
So $G(T+1) - G(T) = o$. The new system's monthly cost does not enter the difference.
:::

::: demonstracao
The new one charges for all $H$ months, with or without an overlap: $nH$. The old one charges only for the $T$ months of the overlap: $oT$. The migration costs $K$ once. Add the three terms. When $T$ becomes $T+1$, only the second one changes, and it grows by $o$.
:::

Compare with what you would otherwise have. Someone looking at **before** the change sees 160 in place of 100 and counts 60 more. Someone looking at **after** the shutdown sees 160 in place of 60 and counts 100 more. The first comparison is for explaining the whole programme. The second is for deciding **today** whether the old one stays another month, because today's alternative is switching it off.

A warning for negotiations follows. Squeezing the new system's supplier does not make the overlap cheaper. What does is reducing what the old one charges: dropping modules, lowering the level of support, moving to look-ups only. At Farol, look-up mode brought 100 down to 30, and each month of doubt became 70% cheaper. It also bought less: with no new policies calculated, there was nothing to compare.

```svg alt="Three balance curves. With no overlap the lowest point is 300 and the return to zero is month 7.5. With 6 months, 660 and month 22.5. With 9 months, 840 and month 30" legenda="Each line falls while both systems charge and rises after the shutdown. The lower dot is the greatest exposure; the upper one, the return. The overlap makes both worse at once. Amounts in thousands."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><path d="M40 78H386" stroke="#a9b7c6" stroke-width="2"/><text x="34" y="83.0" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><path d="M40.0 129.0L40.0 129.0L160.0 44.0" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linejoin="round"/><circle cx="112.0" cy="78.0" r="5" fill="#34d399"/><circle cx="40.0" cy="129.0" r="5" fill="#34d399"/><path d="M40.0 129.0L97.6 190.2L304.0 44.0" fill="none" stroke="#facc15" stroke-width="3.5" stroke-linejoin="round"/><circle cx="256.0" cy="78.0" r="5" fill="#facc15"/><circle cx="97.6" cy="190.2" r="5" fill="#facc15"/><path d="M40.0 129.0L126.4 220.8L376.0 44.0" fill="none" stroke="#f472b6" stroke-width="3.5" stroke-linejoin="round"/><circle cx="328.0" cy="78.0" r="5" fill="#f472b6"/><circle cx="126.4" cy="220.8" r="5" fill="#f472b6"/><text x="98.0" y="66.0" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">7.5</text><text x="240.0" y="66.0" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">22.5</text><text x="318.0" y="66.0" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">30</text><text x="34.0" y="149.0" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">300</text><text x="87.6" y="198.20000000000002" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">660</text><text x="130.39999999999998" y="242.8" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">840</text><text x="386" y="250" font-size="15" fill="#a9b7c6" text-anchor="end">months after the new one starts</text><text x="386" y="196" font-size="15" fill="#a9b7c6" text-anchor="end">still to be recovered</text></svg>
```

## When to stop comparing
"Keep both until you are certain" is not a rule, because certainty does not arrive. Reliability engineering has studied a sibling problem since the late 1970s: when to stop testing a program and release it. Amrit Goel and Kazu Okumoto were the first to treat it as a trade-off between two costs, that of testing more and that of failing while people use it [@nagaraju2020, p. 1]. The idea fits the dual run, with three ingredients.

**How many differences still exist**, $a$. **How fast the comparison finds them**: each month, a fraction of those that remain, at pace $b$. **How much more it costs to find one after the shutdown**, $d$: redoing policies, handling complaints, paying fines, looking for the cause with nothing to compare against.

::: teorema The stopping rule
If by month $t$ the comparison has found, on average, $a(1-e^{-bt})$ differences, if each one found after the shutdown costs $d$ more and if each month with the old system costs $o$, the best moment to switch off is
$$ T^{*} = \frac{1}{b}\,\ln\frac{a\,b\,d}{o} $$
when $abd > o$. If $abd \le o$, comparing does not pay for itself even at the first instant.
:::

::: demonstracao
The part of the cost that depends on $T$ is $C(T) = oT + d\,a\,e^{-bT}$: the old one switched on, plus the differences left over. The derivative is $C'(T) = o - abd\,e^{-bT}$. It increases with $T$, so $C$ is convex and has a single minimum. Setting it to zero, $e^{-bT} = o/(abd)$, and the logarithm gives $T^{*}$. If $abd \le o$, the derivative starts at zero or above, and the minimum is at $T=0$.
:::

The meaning is more useful than the formula. **Stop in the month when the expected discoveries are worth less than the old system's bill.** Take Farol, with invented numbers: 40 hidden differences, 60 thousand more for each one that escapes and a pace of 0.35 a month.

```python rodar
from math import exp

HIDDEN = 40  # differences at the start
PACE = 0.35  # fraction found per month
ESCAPE = 60  # extra cost if it gets past shutdown
OLD = 100  # monthly bill for the old system


def left(month):
    return HIDDEN * exp(-PACE * month)


for month in range(1, 9):
    found = left(month - 1) - left(month)
    worth = found * ESCAPE
    decision = "keep" if worth > OLD else "shut down"
    print(f"month {month}: finds {found:4.1f}, avoids {worth:3.0f} -> {decision}")

print(f"hidden at the end of month 6: {left(6):.1f}")
```

The sixth month still pays for itself, narrowly. The seventh does not. The formula gives $T^{*} = 6.1$. Notice the last line: at the best moment to switch off, almost five differences are still there that nobody has seen. **The best shutdown date is a date with live errors.** Anyone who promises to switch off with zero errors has promised never to switch off, or will not tell you what they found.

The rule also shows what moves the date, and by how much.

| If this changes | The date goes from 6.1 to |
|---|---|
| An escaped error costs 200 instead of 60 | 9.5 months |
| There are 10 differences, not 40 | 2.1 months |
| The old one charges 50 instead of 100 | 8.1 months |
| The comparison finds them at twice the speed | 4.0 months |

The last line stands out. Comparing faster shortens the overlap **without** giving up safety. It is the only item in the table that the team controls on its own.

::: limite What the rule does not know
Nobody knows $a$ before starting. Vidhyashree Nagaraju and Lance Fiondella criticise exactly this: many of these models work out the best date from the complete data, when it is too late to go back in time. Re-estimating period by period, they concluded that releasing the first time the model says "you may" tends to turn out worse than waiting for it to repeat the recommendation over several observations in a row [@nagaraju2020, p. 1].

Translated for the meeting, it is modest: do not switch off in the first good month. Agree beforehand how many months in a row below the limit are enough. The model also assumes that all the differences weigh the same and are equally likely to show up. The section on January, below, shows why the second assumption is dangerous.
:::

## The deepest point of the curve is the one the cash feels
The date of the return matters to whoever justifies the project. Whoever looks after the cash watches another point on the same curve: the deepest. At Farol, it falls in the month of the shutdown and is worth $K + nT$. With no overlap, 300. With six months, 660. With nine, 840.

Two companies with the same plan may need different answers. One can carry 840 and buy more comparison. Another has 700 available this year, and for that one nine months are not expensive: they are impossible. The cash limit gives a longest duration, $T \le (C-K)/n$, where $C$ is what the company can leave tied up. With 700, that is $400/60 = 6.7$ months.

When that longest duration is shorter than the one the stopping rule asks for, there is a real conflict, and neither sum resolves it. Three ways out remain: compare faster, replace a smaller part at a time, or not start yet. The fourth way out, approving it anyway and seeing what happens, is the one that produces the cases in the section on what goes wrong.

## The error that only shows up in January
An insurer calculates policies every day. Once a month, it closes the books. Once a year, it adjusts prices, files returns and renews in bulk. Six months of comparison may see 180 ordinary days, six closes and **no** yearly adjustment at all.

Calendar time and coverage are different things. If an event happens once a year, on a date you did not choose, a window of $T$ months contains it with chance $T/12$. Six months is heads or tails. The expensive remedy is a year of overlap. The cheap remedy is **bringing the event inside the window**: running last year's adjustment in both systems.

Two works show this being done. At the state treasury of Pernambuco, in Brazil, the replacement of the system that controls goods in transit set an acceptance criterion with history in it: taxpayers' statements had to come out the same in both systems for at least the last **24 months** already closed [@mendonca2009, p. 83]. Two years of closes were compared without waiting two years.

At Strobl's airport, the feed of flight data was diverted to a test copy of the new system, and the result was compared with the old one's. It amounted to running **800 new test cases a day**. The greatest gain came from the rare cases, such as the aircraft that takes off and returns to the airport it left; some of them had never occurred to the business analysts [@strobl2019, p. 65-66].

The rule that stays: **buy coverage, not months.** Before asking "how long together?", list the events the new one has to live through. For each, write whether you will wait for it, replay a past one or accept the risk. The technique of replaying traffic and comparing is in [aula:sombra].

## The old one is wrong too
Twelve differences in every thousand policies. The sentence suggests twelve errors in the new system. The comparison does not say that. It says the two disagree.

There are four explanations for each difference, and only one of them calls for a fix in the new system:

1. The new one is wrong.
2. The old one is wrong, perhaps for years.
3. Both are right, and the rule changed on purpose.
4. They received different data, and the fault lies in the piece that synchronises them.

The fourth is the most unfair on the team, because it is a failure that exists only **because of** the overlap. The third complicates things as well. At the airport, the new system started recording the returning aircraft as a new flight, which was more correct. The comparison could no longer match the two sides, and the system about to be retired had to undergo its largest functional change in years [@strobl2019, p. 82].

There is a worse case: both are wrong **in the same way**. John Knight and Nancy Leveson tested a similar hope in 1986. Twenty-seven versions of a program, made separately from the same specification, went through a million tests. They were very reliable, and even so the failures in which two or more versions went wrong together were far more numerous than independence would suggest [@knight1986]. A new system is often written while looking at the old one. When a rule is misunderstood, the misunderstanding passes from one to the other, and the comparison celebrates.

That is why the list of differences needs four columns, and why the phrase "zero differences" calls for a question: **who checked some cases by hand, without looking at either of them?**

# linhas
## Farol's sheet, with the lines nobody brought
Farol's plan had five lines. A sheet that survives questions has more, and the best way to find out which is to walk through an ordinary day of operations with the people who work there. This version is filled in with invented amounts, in thousands of pounds, for six months.

| Line | Who pays | Amount | Where it came from |
|---|---|---|---|
| Running the new one before the shutdown | Technology | 360 | contract, 60 × 6 |
| Piece that keeps the data equal | Technology | 90 | two people's estimate |
| Checking and explaining differences | Operations | 72 | 2 people, half their time |
| Changes of rule made twice | Technology | 40 | 4 changes planned |
| Keeping those who know the old one | People | 30 | bonus until the shutdown |
| Closing the contract and storing the history | Legal, Technology | 25 | quotation requested |
| **Total** | | **617** | |

The first pass had 360. With the other lines, the debt in month 6 goes from 660 to 917, and the return from month 23 to month 29. None of the new lines is exotic. They were all in the project; they were missing from the sheet.

Two columns do the heavy work. **"Who pays"** shows that the overlap spreads cost across areas that were not at the meeting. **"Where it came from"** separates a contract from a guess.

The people line is the most underestimated, and one study measured by how much. Caroline Clarke and colleagues costed the reorganisation of specialist surgery for four types of cancer in part of London, over four years. The total was 7.2 million pounds. The team first tried to count hours from the minutes of meetings and saw that this was not enough, because the central people worked a great deal outside them [@clarke2021]. In the article's table of adjusted amounts, the time of 19 key people cost 837 thousand pounds, and that of the meetings, 178 thousand: **4.7 times more outside the room than in it** (the division is this lesson's). It is a single case, in a public health system, with shares of time estimated in conversation. Use it as a warning, not as a multiplier.

## Removing ninety per cent does not remove ninety per cent of the bill
Farol's plan speaks of three waves. It is tempting to imagine the old system's bill coming down with each one. It almost never does.

Split the old system's cost in two. One part depends on how much work it does: processing, storage, support hours. The other exists as long as the system does: minimum licence, machine, on-call cover, security, audit, the person who knows how to restart it. Call the fixed fraction $f$.

::: teorema The last piece carries the fixed cost
After moving a fraction $x < 1$ of the work, the old one still costs $o\,(1 - (1-f)\,x)$. The saving obtained is $(1-f)\,x\,o$. The last piece, however small, releases at least $f\,o$ in one go.
:::

::: demonstracao
The fixed part is worth $fo$ and does not change while the system exists. The variable part is worth $(1-f)o$ and falls in proportion to the work moved: $(1-f)(1-x)o$ is left. The sum is $o\,(f + (1-f)(1-x)) = o\,(1-(1-f)x)$. At $x=1$ the system is switched off and the cost becomes zero. An instant earlier, as $x$ approaches $1$, it is still worth $fo$. That is the drop.
:::

Suppose 70 of the old system's 100 are fixed. With 90% of the policies moved, it still costs $100 \times (1 - 0.3 \times 0.9) = 73$. Adding the new one's 60, Farol pays 133 a month with nine tenths of the work done. The last tenth is worth more than the nine before it.

```svg alt="Blue line falls from 100 to 70 as the work moved goes from zero to almost 100%, then drops from 70 to zero at shutdown. A dashed line shows the straight fall people usually picture" legenda="The solid line is what the old system charges when 70% of its cost is fixed. The dashed one is what the progress dashboard makes you picture. Almost all of the saving is in the vertical drop at the end."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M50 204H372" stroke="#a9b7c6" stroke-width="2"/><path d="M50 54L350 99" stroke="#6aaeff" stroke-width="4" fill="none"/><path d="M350 99V204" stroke="#facc15" stroke-width="3" stroke-dasharray="6 6"/><path d="M50 54L350 204" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 6" fill="none"/><circle cx="350" cy="99" r="6" fill="#6aaeff"/><circle cx="350" cy="204" r="6" fill="#facc15"/><text x="42" y="59.0" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><text x="362" y="104.0" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">70</text><text x="362" y="196" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">0</text><text x="200" y="53.0" font-size="15" fill="#6aaeff" text-anchor="middle">what the old one charges</text><text x="120" y="176" font-size="15" fill="#a9b7c6" text-anchor="middle">what people picture</text><text x="338" y="150" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">shutdown</text><text x="50" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="350" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="200" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">work moved</text></svg>
```

This changes how you order the waves. If almost everything were variable, it would make sense to move the largest wave first, to save early. When almost everything is fixed, starting with the largest saves little, and the order is free to follow another criterion: **start with the wave that teaches most**, while mistakes are cheap. And treat the smallest wave as what it is, the owner of the whole saving.

It also changes the progress dashboard. "87% migrated" is true and says nothing about money. Ask for another sentence: "three consumers left before we can switch off; the hardest is the legal team's yearly report".

## Three reliable waves, one unreliable set
The shutdown date is the date of the **last** wave. If each of the three has an 80% chance of being on time, and none depends on another, the chance of all three being on time is $0.8^3 = 51\%$. A team can be right to say that each wave is under control, and management can be right to doubt the final date.

With waves that slip together, because they use the same people, the sum changes. The mechanism is in [aula:dependencia], and the effect of joining paths, in [aula:pert]. For the cost sheet, the consequence is direct: use the likely date of the **set**, and write what each month after it costs.

## The contract turns a month into a year
The exercise in the first pass showed the step: leaving in month 13 costs a whole year. What is missing is the most common question in real life. The notice deadline arrives before you know whether you will make it in time. What do you do?

Suppose Farol has to tell the supplier in month 9 whether it is renewing for another 12 months. The plan is to switch off in month 12, and the team rates the chances of delay like this:

| Delay after month 12 | Chance |
|---|---|
| none | 50% |
| 1 month | 20% |
| 3 months | 15% |
| 6 months | 10% |
| 12 months | 5% |

The average delay is $0.2 + 0.45 + 0.6 + 0.6 = 1.85$ months. Renewing costs 1,200, delay or no delay. The other way out is to negotiate **now** the right to continue month by month, at a higher price: 150 instead of 100. The average cost is $1.85 \times 150 = 278$.

::: teorema How much a single month is worth paying for
Let $D$ be the delay, 12 months at most, and $m$ the price of a single month. On average, paying by the month beats the yearly renewal when $m\,\mathrm{E}[D] < 12\,o$, that is, when $m/o < 12/\mathrm{E}[D]$.
:::

The proof is the comparison of the two averages itself. What surprises is the size of the margin. With an average delay of 1.85, it is worth paying up to $12/1.85 = 6.5$ times the normal price for a single month. Teams turn that contract down because it looks like daylight robbery, and sign the renewal because it looks like a discount.

Two precautions. The average hides the worst case: with a 12-month delay, paying by the month costs 1,800 and loses. Anyone who cannot take that shock can negotiate a cap. And the price of the single month is negotiated **before** notice is given, while the supplier still thinks you may renew. Afterwards, you need them and they know it. In [aula:tco], the section on renewal shows why the competitors have already left by then. Deadlines, penalties and automatic renewal are reading for the legal team, with the contract in hand.

## "Switched off" has five steps, and the bill only stops at the last
One team says it has switched the system off. Another still gets the invoice. Both may be telling the truth, because the word covers different stages.

```svg alt="Five steps going down: no new entries, no processing, no look-ups, no contract, no data. Beside them, the bar of remaining cost shrinks to zero" legenda="Go down the stairs. The bar shows, not to exact scale, what the system still costs at each step. Stopping on the second step and saying it is off leaves more than half of the bill."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="14" y="22" width="152" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="90" y="43" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">no new entries</text><rect x="272" y="28" width="106" height="20" rx="4" fill="#3b3213" stroke="#facc15" stroke-width="2"/><rect x="36" y="64" width="152" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="112" y="85" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">no processing</text><rect x="272" y="70" width="69" height="20" rx="4" fill="#3b3213" stroke="#facc15" stroke-width="2"/><rect x="58" y="106" width="152" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="134" y="127" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">no look-ups</text><rect x="272" y="112" width="39" height="20" rx="4" fill="#3b3213" stroke="#facc15" stroke-width="2"/><rect x="80" y="148" width="152" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="156" y="169" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">no contract</text><rect x="272" y="154" width="9" height="20" rx="4" fill="#3b3213" stroke="#facc15" stroke-width="2"/><rect x="102" y="190" width="152" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="178" y="211" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">no data</text><text x="272" y="211" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">zero</text><text x="272" y="250" font-size="15" fill="#facc15" text-anchor="start">what it still costs</text><text x="14" y="250" font-size="15" fill="#6aaeff" text-anchor="start">step</text></svg>
```

| Step | What changed | What it still costs |
|---|---|---|
| No new entries | Nobody records anything in it | Almost everything |
| No processing | It only answers look-ups | Machine, licence, on-call cover |
| No look-ups | The history has been taken elsewhere | Contract, security, audit |
| No contract | Supplier notified, account closed | Storing the history |
| No data | Disposal done and recorded | Nothing |

Each step has its own owner, evidence and date. The fifth may take years, because of a duty to keep records, and there is no harm in that: a stored archive costs little. The harm is stopping at the second and celebrating.

Mendonça's dissertation shows the fourth step running the project. The contracted team had an agreement until June 2008, with no budget foreseen for renewal [@mendonca2009, p. 84]. The migration planned for eight months took eighteen [@mendonca2009, p. 101]. There, those who knew how to work on the old one had a leaving date, and the system did not.

## The way back expires too
"Keeping the old one so that we can go back" is the reason most often given and least often checked. The way back is not a property of the old system. It is a property of the **data**. On the day of the change, both know the same things. A week later, the new one has policies, addresses and payments the old one has never seen. Going back means losing that week or typing it in again.

At the university Strobl studied, nobody had built a way back. After a few days or weeks with everyone using the new one, returning was impossible in practice, with the old one intact [@strobl2019, p. 78]. At the airport, the way back existed because the new one also wrote to the old one at every change. That is why it cost what it cost.

You can put a price on it. Let $p$ be the chance of needing to go back in the next month, $L$ the loss if there is no way back and $q$ the fraction of that loss the way back still avoids. It is worth keeping the old one in reserve for another month while $p\,q\,L > o$. All three fall over time: $p$, because serious failures show up early; $q$, because the data drift apart. With $o = 100$, $L = 4,000$ and $p = 5\%$, the reserve pays for itself while $q$ is above 50%. Without writing back, $q$ can drop below that in a few weeks.

So the reserve has two honest versions: **short**, of days or a few weeks, or **live**, with the new one feeding the old one and someone rehearsing the return. The common version, an old system standing still and paid for over six months "to be on the safe side", is neither. Ask for the date of the last rehearsal of the return. If there was none, what you are paying for is an archive, and an archive has an archive's price.

## The old system's people do three jobs
The sheet has a line for keeping those who know the old system. The amount is small, and the risk behind it is large.

At the same university, much of the old system's team was trained in the new technology and put on the project. It went on, at the same time, maintaining the old one and being the source of answers about it. Three jobs: developing, maintaining, explaining. Only one person withstood it. The others left the organisation little by little, and the knowledge went with them. At the airport, those who maintained the old one joined the project as internal consultants, with time to explain what each rule did and why it was there [@strobl2019, p. 100].

The comparison involves two projects that differ in many other ways, and it does not prove that the arrangement made the outcome. It does suggest three questions for the sheet. Does whoever knows the old one have **one** written role in the overlap, or three unwritten ones? What happens to that person on the day after the shutdown, and do they already know? Who else can answer the questions if they fall ill in March?

The second question is the one most put off. Asking someone to help bring their own work to an end, without saying what comes next, is unfair. It is also an efficient way of losing the only person who knew how to do it well.

## Past spending has no vote
In month 6, someone will say: "we have already spent 660, we can't stop". Or the opposite: "we have already spent 660, cut it now". Both sentences use a number that no decision changes. What is at stake is the next month: 100 to go on comparing, against the value of what can still be found.

The accounting argument tends to turn up as well: "the old system has not been fully depreciated". What remains on the balance sheet is not money about to go out, and switching off does not make it go out again. There may be an effect on the year's result, and the financial controller needs to know the date early, because the asset's estimated useful life changes. The treatment is in [aula:depreciar].

# quebre
## The business case that forgot the old system
In 2014, the British interior ministry began replacing two systems used at the border. One, created in 1995, warns staff when someone arriving appears on a watchlist. The other analyses the data that carriers send before the journey. The replacement was due to finish in March 2019.

The business case of October 2014 estimated 189 million pounds to build the new systems. And, according to the British audit office, **it contained no information** on the cost of running the new ones or on that of continuing to run the old ones. In the following years, the revisions treated the subject in different ways; some left the old ones out entirely [@nao2020, p. 22].

In March 2019, only one of the three planned systems was working. The programme was replanned for 2022. The bill for the crossing appeared: **145 million** to keep the old ones from 2019-20 to 2021-22. After subtracting what was not spent, the delay cost 173 million, on the ministry's own estimate [@nao2020, p. 29].

```svg alt="Bars for the yearly cost of the old systems from 2014-15 to 2029-30: 77 in the first year, about 45 near 2019, 145 in total over the three years of delay and 143 in total over the eight years after, ending at 13 a year" legenda="Each bar is one year. Blue: up to the original date. Yellow: the three years of delay, 145 in total. Purple: after the new end date, 143 in total, because one of the old systems stays. Drawn for this lesson from figure 9 of the audit."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M24 200H384" stroke="#a9b7c6" stroke-width="2"/><rect x="28.0" y="65.2" width="17" height="134.8" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="50.2" y="98.5" width="17" height="101.5" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="72.4" y="124.8" width="17" height="75.2" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="94.6" y="126.5" width="17" height="73.5" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="116.8" y="128.2" width="17" height="71.8" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="139.0" y="121.2" width="17" height="78.8" rx="2" fill="#3b3213" stroke="#facc15" stroke-width="2"/><rect x="161.2" y="109.0" width="17" height="91.0" rx="2" fill="#3b3213" stroke="#facc15" stroke-width="2"/><rect x="183.4" y="116.0" width="17" height="84.0" rx="2" fill="#3b3213" stroke="#facc15" stroke-width="2"/><rect x="205.6" y="117.8" width="17" height="82.2" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><rect x="227.8" y="168.5" width="17" height="31.5" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><rect x="250.0" y="177.2" width="17" height="22.8" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><rect x="272.2" y="177.2" width="17" height="22.8" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><rect x="294.4" y="177.2" width="17" height="22.8" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><rect x="316.6" y="177.2" width="17" height="22.8" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><rect x="338.8" y="177.2" width="17" height="22.8" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><rect x="361.0" y="177.2" width="17" height="22.8" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="36.5" y="58" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">77</text><text x="324.59999999999997" y="168" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">13</text><text x="80" y="222" font-size="15" fill="#6aaeff" text-anchor="middle">planned</text><text x="172" y="222" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">145</text><text x="294" y="222" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">143</text><text x="80" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">to 2019</text><text x="172" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">delay</text><text x="294" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">after the end</text><text x="384" y="26" font-size="15" fill="#a9b7c6" text-anchor="end">Old systems: £ million a year</text></svg>
```

Add up the whole figure, from 2014-15 to 2029-30. Building the new ones: 311 million. Running them: 153. Keeping the old ones: **549**, more than half of the total [@nao2020, p. 33]. The line missing from the business case was the largest of all.

Look at the right-hand side of the chart as well. After 2022, one of the old systems is still there, at 13 million a year, because the piece that would replace it went to another programme. That is 143 million forecast between 2022-23 and 2029-30, almost the same as the 153 for the new ones [@nao2020, p. 32]. A programme can finish on its revised date and leave the dual run switched on, under another name in the organisation chart.

A fair reading includes the number that defends the programme. The ministry estimated that stopping everything in 2019 and staying with the old ones would come to 1,150 million over the same period, against 1,013 [@nao2020, p. 32]. Even late and badly counted, the replacement still looked better than giving up. The audit office warns that it did not verify those data. The mistake of 2014 was not replacing. It was approving without knowing the price.

## The plan that only showed what was going to be born
The border case forgot the old system in the spreadsheet. It is common to forget it in the schedule too. In the insurance project, the plan of nine releases listed only functions of the **new** system. It did not say what changed in the systems around it. The example Strobl gives is the shutdown: if a release made part of the old one unnecessary, nobody would see it in that plan [@strobl2019, p. 35].

The effect is predictable. What is not in the plan has no effort estimated, has no owner and is never late, because it was never promised. The shutdown disappears without anyone cancelling it.

The repair costs one column. Beside "what goes live", write **"what goes dark"**. A release that removes nothing from the old one can be excellent. Three releases in a row with that column empty say that the project has changed subject: it has stopped being a replacement and become a construction.

There is a political reason for the column to be missing. Projects approved on the promise of a better system sell functions, and switching off is not a function. The two projects of Strobl's that suffered most had been presented that way. The one that went best was presented, from the first day, as a migration, with a rule of adding nothing that was not unavoidable [@strobl2019, p. 101]. Giving the project its right name is already part of the sum.

## The 46% saving that became 12% because one stayed
The same ministry had another project: one new system in place of two, used by the police. One has held criminal records since 1974. The other gathers intelligence. Switching both off would bring, on the 2016 forecast, a saving of 46% a year.

The project ran late, the money ran short, and in 2020 one of the two left the scope. It stays switched on. The new sum: 30 million a year, in place of 34. The saving fell to **12%** [@nao2021, p. 26].

The theorem of the last piece is all here. The team did not end up with half of the benefit for delivering half of the work. It ended up with a quarter. Put the 12% into the formula from the section on forecasting: at that rate, each extra month of overlap delays the return by more than eight.

And some people pay without having decided. The programme recovers about 97% of its cost from the police and other users. As the upkeep of the old systems goes into the same charge, every delay shows up directly in police budgets [@nao2021, p. 26]. Those who run the project and those who fund the overlap are different groups. The first feels the deadline. The second feels the invoice.

## The crossing ate the saving
In the GAO report, the largest of the completed projects that expected to save was the move off a mainframe at the United States housing department. It promised 48.16 million dollars. The yearly cost **did fall** after the migration. Even so, in March 2026, the officials said that there had not been and would not be any saving against the starting point: the move to the cloud cost more, and the transition costs grew as well [@gao2026, p. 15].

Both statements are true at once. "The new one is cheaper" and "the replacement did not save" do not contradict each other. The first looks at the month after the shutdown. The second adds up the journey. When someone gives you only the first, ask for the second.

The report does not separate how much of that cost was overlap and how much was construction. It is the most common gap in this lesson's sources: almost nobody publishes the line.

## The last mile has no audience
Why does the end take so long? Strobl followed the replacement of a university's system and saw the answer from the inside. The project had one great milestone: putting live, at the start of the academic year, the part that replaced the heart of the old one. It worked. The team proved what it had to prove.

That was when the shutdown stalled. The milestone took management's attention away with it. The releases that followed changed subject almost immediately: instead of replacing what was left of the old one, they delivered new functions. The benefits everyone sees, such as the better screen, had already arrived. What was missing, the lower running cost, only comes when the system is **completely** switched off, and it matters to those who speak most quietly in the meeting. Strobl calls this stretch the last mile and compares what is left to embers after a fire, which can flare up again where nobody expects [@strobl2019, p. 77].

Notice that nobody did anything wrong. Each decision to put a new function first was reasonable in that week. Added together, they make a system that does not die. It is the same pattern as a queue in which the urgent always goes ahead, with one aggravation: here, the item left behind charges rent.

::: exemplo Three sentences that announce an endless overlap
**"We'll switch that off later."** The name and the month are missing.

**"Only two people use it."** Then two people cost the entire monthly bill. It is worth going to talk to them.

**"Leave it on, it's only for look-ups."** It may be a good decision. It becomes a problem when it has no price, no end date and nobody responsible for the renewal.
:::

## How Brazil switched off an import declaration
A federal system has recorded Brazil's imports since 1997 [@fazcomex2026]. Replacing it with a single declaration, in a new portal, brought this lesson's problem on a national scale: companies, customs brokers, the federal tax authority and more than a dozen agencies that have to authorise products. Cutting everything in one day would stop ports.

The government published a **shutdown** schedule, not only a launch schedule. The official document, read on 28 December 2026, lists ten dates, from 17 November 2025 to 10 December 2026. Each one says which operations can no longer use the old route, by type of customs regime, by means of transport and by agency. Nine carry the mark "already switched off" [@siscomex2026].

Three choices are worth copying.

**The unit of the wave is the operation, not the screen.** An importer finds out whether *their* operation has changed. A plan stated in system modules would serve only those who program.

**The exceptions are written down.** The document has a column of cases in which the new one cannot yet be used, with 17 items on the first dates: road transport, special cargo, operations covered by court proceedings. They shrink from one date to the next. It is the list of consumers still to be switched off, in plain sight.

**The last line is a broom.** On 10 December come the difficult cases and, at the end, "all other operations" not yet switched off. What is left has a date even without having a name.

The schedule moved as well. Bulk cargo, planned for 31 August, was postponed to 11 October, to give those involved time to adapt [@fazcomex2026]. One wave slipped and the others went on. That is what waves are for.

What we do not know: what it cost to keep both, for the government and for companies. We did not find that amount published. Nor do we know whether every operation left on the last date; the document we read did not yet carry that confirmation.

## The old system stays while it is optional
The United Kingdom made a similar change at customs. The old system was more than 30 years old. In 2018, the audit office recorded the plan to run both in parallel, so as to leave nobody without a route, and a fear held by the department itself: with the old door open, some companies would choose to stay with it for longer than necessary, and that would delay the end [@nao2018, p. 19].

The plan had the new one fully operational in January 2019. The old one was fully decommissioned in **December 2024**. The department defends the overlap: it let each company plan the move at its own pace and reduced disruption to trade. It acknowledges, at the same time, that costs rose, among other reasons because of the extra support for those who were migrating [@hmrc2025].

It would be unfair to put all six years down to the open door. Along the way came the exit from the European Union, a pandemic and changes of scope. What the case shows is the mechanism, described before it happened: **for the user, changing costs today and staying costs nothing.** Someone else pays for the overlap. As long as that holds, the date is a suggestion. Notices help; what decides is the door closing for one group at a time, as in the Brazilian schedule.

## A whole country in a dual run, with the date in the Constitution
An overlap that touches almost every company in Brazil began in 2026, and it is not about software. Constitutional Amendment 132 replaces taxes on consumption with a new design, and keeps the old and the new together for seven years [@ec132, arts. 125 to 129 of the transitional provisions].

```svg alt="Bars from 2026 to 2033 with the share kept of the ICMS and ISS rates: ten tenths until 2028, then nine, eight, seven and six, ending in 2033. Below, the phases test, first wave, split and cut" legenda="Read it as a migration plan: test in 2026, remove a part in 2027, split from 2029 to 2032 and cut in 2033. The names of the phases are this lesson's; the proportions are in Amendment 132."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M20 176H384" stroke="#a9b7c6" stroke-width="2"/><rect x="24" y="66" width="36" height="110" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="42" y="58" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">10/10</text><text x="42" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’26</text><rect x="69" y="66" width="36" height="110" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="87" y="58" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">10/10</text><text x="87" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’27</text><rect x="114" y="66" width="36" height="110" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="132" y="58" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">10/10</text><text x="132" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’28</text><rect x="159" y="77" width="36" height="99" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="177" y="69" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">9/10</text><text x="177" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’29</text><rect x="204" y="88" width="36" height="88" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="222" y="80" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">8/10</text><text x="222" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’30</text><rect x="249" y="99" width="36" height="77" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="267" y="91" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">7/10</text><text x="267" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’31</text><rect x="294" y="110" width="36" height="66" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="312" y="102" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">6/10</text><text x="312" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’32</text><text x="357" y="168" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">end</text><text x="357" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’33</text><path d="M24 208H60" stroke="#facc15" stroke-width="5" stroke-linecap="round"/><text x="42.0" y="230" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">test</text><path d="M69 208H150" stroke="#f472b6" stroke-width="5" stroke-linecap="round"/><text x="109.5" y="230" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">1st wave</text><path d="M159 208H330" stroke="#c084fc" stroke-width="5" stroke-linecap="round"/><text x="244.5" y="230" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">split</text><path d="M339 208H375" stroke="#34d399" stroke-width="5" stroke-linecap="round"/><text x="357.0" y="230" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">cut</text><text x="200" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">ICMS and ISS: share of the rate kept</text></svg>
```

The text can be read as a migration plan. In **2026**, the new taxes are charged at test rates, 0.9% and 0.1%, and the amount is offset against the old ones: that is the comparing stage. In **2027**, part of the old ones ends: that is the first wave. From **2029 to 2032**, the state and municipal taxes, ICMS and ISS, fall to nine, eight, seven and six tenths of their rates: that is the splitting stage. In **2033** they are abolished [@ec132].

Two things set this plan apart from Farol's. The final date does not depend on someone remembering: it is in the Constitution, and postponing it takes another amendment. And the cost of running both worlds falls on those who did not design the transition. Every company that sells has to calculate, declare and keep evidence under both regimes for years. We looked for an independent study measuring that cost and did not find one in this search; the figures in circulation come from consultancies and software vendors. If your company is making this crossing, it deserves a sheet of its own, drawn up with whoever looks after the accounts. This lesson explains the design, not your tax obligations.

## When the old one is a person being cared for
The word "legacy" makes it tempting to forget that someone depends on it. The closure of the psychiatric hospitals in the United Kingdom gives the weight back.

The transition is, overall, considered a success. It emptied institutions where about 100 thousand people had lived [@health2015, p. 3]. But three spreadsheet forecasts failed. The impetus came from the 1960s, and closures only began in the 1980s. The money from selling the buildings rarely arrived on time. And, overall, there was **no reduction in spending**, because better care in the community often cost more. Later analyses also pointed to effects nobody wanted, among them higher mortality in some groups [@health2015, p. 10].

The same report simulated the sum for future changes. In the central scenario, double running would cost 2.5 billion pounds a year for four years and be recovered in 13. In the best, in four years. In the worst, **never** [@health2015, p. 36]. The authors call the simulation highly speculative. And they say that not even the worst case closes the discussion: the change may be worth it for the quality.

The case teaches two things that serve technology. A replacement can be right and not save money; if so, say it on the first page and do not promise the saving. And closing early to meet the spreadsheet moves the cost to those with the quietest voice.

## The cost that has no invoice
Those who work in both worlds pay in attention. Lacey Colligan and colleagues followed 74 paediatric nurses while their hospital left a mixed arrangement, part electronic and part paper, for a single electronic record. Mental workload rose markedly in the first and fifth shifts after the change and then eased, at a different rate for each person. The group recommends support for longer for those who need it, in place of the same training for everyone [@colligan2015]. The study measures the arrival of the new system, not the overlap itself. Even so, it brings a useful fact for the plan: the worst week is the first, and in it you cannot ask the same people to check differences too.

And the old one comes back under the door. Jason Saleem and colleagues interviewed 20 people in a United States veterans' hospital with a **fully** implemented electronic record. They found eleven categories of paper use, for reasons such as efficiency, memory, trust and security. In some cases the paper helped. In others it opened gaps in the record and paths to error [@saleem2009]. A system that has been switched off can live on in spreadsheets and notebooks. Before calling that resistance, ask what the paper does that the new one does not. Of these two studies, we read only the abstract.

## To end it, sometimes you have to strengthen it
The most common advice for killing a system is to let it wither: cut the budget, take people away, stop fixing it. Mohammad Mehrizi, Joan Rodon Modol and Milad Zafar Nezhad studied four software companies that retired their own products, with 49 interviews and documents, and found a less obvious path [@mehrizi2019, p. 146-147].

In the smallest, with about ten clients, withering worked. In the other three, with many clients or many parts tied to one another, there was a phase in which the old one received **more** investment. It was improved so that it would hold until the new one was ready. And there was another, of handover, in which the most experienced people had to learn **more** about it, to build the bridge for the data. Without that, the client went back to the old product [@mehrizi2019, p. 155].

::: debate Does cutting the old one bring the end closer?
**It brings it closer.** With no budget, nobody builds anything more on top of it, and the pressure to leave grows. Strobl observes that many retirements begin this way, with no explicit decision: the budget is cut or people are moved elsewhere [@strobl2019, p. 5].

**It delays it or breaks it.** Mehrizi and colleagues describe as premature the abandonment made while commitments and dependencies remain. Those who knew the system leave, and they are the people who know how to get the data out of it [@mehrizi2019, p. 155].

**Where each side is right.** Count dependencies. With few, withering is cheap. With many, cut what **enlarges** the old one, such as new functions and new clients, and protect what **empties** it: those who know it, those who extract from it, those who fix whatever blocks the exit. Both fit in the same budget, on separate lines.
:::

They are four companies in the same market, seen from the side of those who sell the software. The authors warn that the side of those who use it may work differently [@mehrizi2019, p. 162].

## When a dual run is the wrong choice
**When the two cannot coexist.** If a number can be issued by only one system, or a balance cannot exist in two places, the overlap creates the error it was meant to avoid. Prefer to freeze, copy and cut.

**When you can replay the past.** If the comparison can be made with data from closed months, much of the overlap is unnecessary.

**When the old one is the risk.** A system with no support and a known security flaw charges a price that is not in the monthly bill. In January 2021, a data loss hit 112,697 person records in the British police system that was waiting to be replaced, and the ageing technology made recovery harder [@nao2021, p. 8].

**When nobody will look at the differences.** Comparing with nobody to analyse it means paying for two systems to produce a list no one reads.

# agora
## The shutdown sheet, on one page
This sheet fits any replacement plan. It is filled in with the Farol case, in month 6. The amounts are invented, in thousands of pounds.

| Field | Answer |
|---|---|
| Why are both switched on? | To compare calculations. Not a way back, not an archive. |
| What is still to be seen? | Cause of 12 differences in 1,000; yearly adjustment |
| How can we see it without waiting? | Run last year's adjustment in both, by the 20th |
| Who still uses the old one? | Legal look-ups; the regulator's report |
| What does each extra month cost? | 100, and the return moves 2.5 months |
| Rule for switching off | Two closes in a row with no difference above 5 pounds |
| Date | 31 August; if it fails, 30 September in look-up mode |
| Who signs | Iolanda, for operations; Renata, for management |
| Notice to the supplier | By 31 May, with an option to pay by the month |
| Last step planned | No contract on 30 September; data kept until the legal deadline |

Two lines tend to be blank on the first attempt: "what is still to be seen" and "rule for switching off". If they are, the overlap does not have a reason yet. It has a habit.

## One hour to get started, on Monday
1. **Ten minutes.** Ask finance for the list of contracts for systems that were "replaced" in the last two years. Mark those that still get an invoice.
2. **Ten minutes.** Choose one. Write down on which of the five steps it stopped.
3. **Twenty minutes.** Find out who logged in to it last month. Talk to one of those people: "what do you do here that you can't do in the other one?".
4. **Ten minutes.** Write the price of each month, with the theorem's rule: it is the old system's bill, all of it.
5. **Ten minutes.** Propose a date and a name. Send it to whoever pays, with a copy to whoever uses it.

Before switching off for lack of use, let a month-end go by and ask about the year-end. Nobody having logged in last month does not mean that nobody will need it in January.

## A conversation with someone who does not want to leave
The last person to use the old one usually gets three emails threatening to cut them off. A twenty-minute conversation gets further. Here is a script, with fictional people: Davi looks after the replacement, and Célia, from the legal team, still opens the system every week.

**Davi:** "Célia, I saw that you use the old one on Thursdays. Could I sit with you and see what you do there?"

**Célia:** "I look up closed policies. The judge asks for the version that was in force on the day of the accident. The new one only shows the latest."

**Davi:** "So what's missing is seeing the policy as it stood on a given date. How many times a month?"

**Célia:** "About twelve. And I can't get the date wrong."

**Davi:** "Today those twelve look-ups cost a hundred thousand a month, because the whole system stays up for them. If I move the history with its dates to a separate look-up, and you check twenty cases that have already been decided, does that do it?"

**Célia:** "If all twenty match, yes. But I want the old one on until I finish checking."

**Davi:** "Agreed. Twenty cases, by the 15th. When it's done, you sign the exit."

What made the conversation move: he asked before he announced, discovered a need the project had not seen, stated the price without accusing anyone and left the acceptance test with her. Célia was not resisting. She was meeting a court deadline with the tool that worked.

## If you are the whole team
In a small business, the overlap is a spreadsheet and an app, or two card machines. The same rules hold, on a smaller scale. Choose **one** date on which the old notebook stops taking entries. Before it, redo the last closed month in the new one and compare the total. Put the day for cancelling the old subscription in the calendar, with a reminder a week earlier. And write on a piece of paper where the history has been stored. That is four lines, and the third is the one most people forget.

## Exercises
::: exercicio 1. The month of the return
A booking system costs 80 a month. The new one costs 50. The migration costs 240. The plan has 4 months with both. In which month does the spending come back? And with 5?
:::
::: solucao
The saving is 30. The debt in month 4 is $240 + 4 \times 50 = 440$. That is $440/30 = 14.7$ months, and the return falls at the instant $18.7$, in other words in month 19. With 5 months, $240+250=490$, another $16.3$: instant $21.3$, month 22. The difference between the instants is $80/30 = 2.67$, as the theorem says.
:::

::: exercicio 2. Two ways of saving
In the previous case, the new system's supplier offers 10% off during the overlap. The old one's offers 10% off for the same period. Which is worth more? And if the only question is "do we stay another month"?
:::
::: solucao
Over 4 months, the new one's discount is worth $4 \times 5 = 20$, and the old one's, $4 \times 8 = 32$. The old one is larger, so the discount on it is worth more. For "another month", the new one's discount is irrelevant, because it will be paid for with or without the overlap: the price of the month is the old system's bill, 80 without the discount and 72 with it.
:::

::: exercicio 3. The derivative by hand
In the stopping rule's model, a consultant says that if the old one is **twice** as expensive, the overlap should be cut in **half**. Is that right?
:::
::: solucao
No. $T^{*} = \frac{1}{b}\ln\frac{abd}{o}$. Doubling $o$ **subtracts** $\frac{\ln 2}{b}$ from the date, whatever it is. At Farol, that is $0.69/0.35 = 2$ months: from 6.1 to 4.1. The relation is with the logarithm, which is why costs have to change a lot to move the date a little. The pace $b$ divides everything and moves it a lot. It is one more reason to invest in comparing quickly.
:::

::: exercicio 4. The order of the waves
The old one costs 100, with a fixed fraction $f$. There are two waves: one carries 80% of the work, the other 20%. Each takes 4 months. Work out how much is saved on the old one during months 5 to 8 in each order, with $f=0.2$ and with $f=0.8$.
:::
::: solucao
In months 5 to 8, only the first wave has left. The monthly saving is $(1-f)\times x \times 100$.

With $f = 0.2$: larger first saves 64 a month, 256 over four months; smaller first, 16 a month, 64 in total. The difference is 192.

With $f = 0.8$: 16 a month against 4. That is 64 and 16, and the difference falls to 48.

When almost everything is fixed, the order is worth little money. If the small wave teaches you to do the large one without error, 48 is a low price.
:::

::: exercicio 5. The single month
With the chances of delay in the contract table, what is the highest monthly price that still beats the yearly renewal of 1,200, on average? Management will not accept spending more than 1,500 in any case. What changes?
:::
::: solucao
On average: $1,200/1.85 = 649$ a month. With the worst-case restriction, 12 single months have to cost at most 1,500, and the price falls to 125. They are different questions: the first assumes that the company can take the bad luck. A third way out answers both: single months at 150 with a cap of 1,500 in the contract. Ask for the cap before discussing the price.
:::

::: exercicio 6. Read the border table
Use the published totals: build 311, run the new ones 153, keep the old ones 549, stop everything 1,150. (a) What fraction of total spending is the old systems? (b) How much does the programme save against stopping? (c) Give two reasons to distrust item (b).
:::
::: solucao
(a) The total is $311+153+549 = 1,013$, and $549/1,013 = 54\%$. (b) $1,150 - 1,013 = 137$ million, over 16 years. (c) The stopping scenario assumes that spending on the old ones would go back to its 2014-15 level, almost double what was being spent; if it stayed at 50 a year, the advantage would vanish. And the data are the ministry's own estimates, which the audit office says it did not verify. There is a third: none of the amounts is discounted, and the saving lives in the final years.
:::

::: exercicio 7. Prove that look-up mode has a limit
The full old system costs $o$. In look-up mode it costs $c < o$, but the comparison finds differences at a lower pace, $b_c < b$. Show under what condition it is worth moving to look-up mode at the instant $T$, if the comparison is still expected to find something of value.
:::
::: solucao
At the instant $T$, $r = a e^{-bT}$ differences remain. Over a small interval, full mode yields $r\,b\,d - o$ and look-up mode, $r\,b_c\,d - c$. Look-up is better when
$$ r\,d\,(b - b_c) < o - c $$
The left-hand side falls over time, because $r$ falls. So there is at most one change, and always in the same direction: full first, then look-up. That confirms the order of the steps. If $b_c = 0$, look-up mode is only justified by another reason, such as answering people who ask for history, because it finds nothing.
:::

## A case with more than one defensible answer
::: exercicio 8. Qualifying question: the patient record at the Ipê Network
The Ipê Network has nine clinics and is fictional. It has replaced its electronic patient record and is in month 10 of an overlap planned for 6. Six clinics use only the new one. Three still record in both.

**The facts.** The old one costs 90 thousand a month, and the supplier says the price does not change with the number of clinics. The new one costs 70. The old one's contract renews for 12 months in 25 days. In the comparison, 3 in every 1,000 prescriptions differ. Almost all are children's doses, and all are in the three remaining clinics. The cause is unknown. The nursing staff at those clinics type everything twice and put it at 80 minutes a shift.

**The people.** The finance director wants to switch off now: "six clinics have already proved it". The nursing coordinator wants to switch off now too, for another reason: "we are going to make mistakes from tiredness". The doctor responsible for paediatrics refuses. The old system's supplier offers look-up mode for 25 thousand, with no minimum term, and single full months at 160 thousand.

Write the recommendation in up to one page, with the decision, the date, the cost and what would make you change your mind.
:::
::: solucao
**What the data say.** The argument "six clinics proved it" is weak: the differences are where the children are, and the six may see few of them. It is a sample that does not contain the hard case. The cost is entirely fixed, so six clinics leaving has saved nothing: the old one still charges 90. The project's saving is 20 in 90, or 22%, and each month together delays the return by 4.5. It no longer justifies the replacement on its own. The renewal would cost $12 \times 90 = 1,080$ thousand.

**One defensible answer.** Do not renew. Buy a single full month, 160 thousand, for the three clinics alone. In that month, replay last year's children's prescriptions in both systems, with nobody typing twice, and with pharmacy and paediatrics classifying each difference. Meanwhile, a second person checks every child's dose by hand. If the cause is found and fixed, move to look-up mode at 25. Likely cost: 160 plus three months at 25, or 235 thousand, against 1,080.

**Another defensible answer.** Move the three clinics to look-up mode now, with a human check of every child's dose, and look for the cause in the history. It costs less and ends the double typing tomorrow. It depends on the cause being in past prescriptions. If it is in the calculation of new doses, look-up mode will not show it.

**Answers that do not pass.** Switching everything off with an unknown cause in children's doses: one month's saving does not pay for the possible harm, and the decision moves the risk to someone who is not at the meeting. Renewing for 12 months "to be safe": it buys time without saying what will be looked at. Keeping the double typing "for a few more weeks": it uses carers' tiredness as a testing tool.

**Marking criteria.** Did it use the right month's cost (the old system's, or the single month that replaces it)? Did it see that the sample of six clinics does not answer the doubt? Did it treat the 80 minutes as a cost and as a risk? Did it separate comparing from keeping? Did it give a date, a name and a stopping rule? Did it say what would change the decision? A recommendation to postpone can also earn full marks if it answers all six.
:::

## A research project that fits in a semester
**Question.** How long passes between the last relevant use of a replaced system and its last invoice, and what explains the difference?

**Method.** A multiple case study in one organisation or in public bodies with open contracts. Choose 8 to 12 systems replaced in the last five years. For each, collect four dates: the new one going live, the last record in the old one, the last access and the last payment. Interview those who paid, those who used it and those who decided.

**Data.** Contracts and amendments, access logs, minutes. In the Brazilian public sector, part of this can be requested under the access to information law.

**Threats to validity.** Systems that were never switched off have to be included, or the study will see only the successes. Access dates may include robots. Those who decided tend to remember better reasons than the ones they had at the time; compare with the minutes.

**What would already be a contribution.** A table with the four dates for ten systems. We did not find one published.

# lembrar
## What is firm and what is a bet
**Firm**, because it is arithmetic: each month together delays the return by $1/s$ months; the extra month costs the whole of the old system; the fixed part only leaves at the end.

**Reasonable**, because independent cases point the same way: the overlap is left out of the business case, the end takes longer than the beginning and those who pay are not always those who decide.

**A bet**, because nobody has measured it well: what the right duration is, whether an overlap reduces failures enough to pay for itself and what the best way of ending it is.

## What is still being argued about
::: debate Does saying the date in public help?
**It helps.** With no date, staying costs the user nothing. The Brazilian import schedule and the tax amendment have in common a date everyone knows and that is hard to change in silence.

**It hinders.** A fixed date pushes the team to switch off with a difference still open. Deadline pressure appears in a good share of the failures told in [aula:atrasocusto] and [aula:dod].

**A middle way.** Publish the date **and** the rule that postpones it, before you need it. "31 August, if there are two clean closes." Then postponing becomes the application of a rule, not somebody's defeat.
:::

Medicine studies the ending of practices more rigorously than technology does. A 2025 review gathered 140 randomised trials that tried to reduce low-value care in general practice. Teaching professionals **and** showing each of them their own numbers reduced use, with moderate certainty: an odds ratio of 0.73, with an interval from 0.63 to 0.84. Each measure alone had a smaller and less certain effect [@raudasoja2025]. Ceasing to prescribe is not switching off a server. The hint, which is this lesson's inference, is there to be tested: announcing that the system will end may work less well than showing each area how much it, in particular, is still keeping it switched on.

## Open problems, and how to investigate them
::: aberto What is the right duration?
**Question.** Do projects with a longer overlap have fewer failures after the shutdown, compared with similar projects? **Method.** A register of projects with planned duration, actual duration, differences found each month and incidents in the six months that follow. **Threat.** Risky projects overlap for longer **and** fail more, which would make the overlap look guilty. The risk has to be recorded before the decision. **What would change the conclusion:** discovery curves that do not fall over time, because this lesson's stopping rule depends on that fall.
:::

::: aberto Why won't the last piece leave?
**Question.** Is the end delayed by technical difficulty, by lack of priority or because someone prefers it to stay? The subject is moving: Magne Jørgensen published in 2026 a text whose title asks why decommissioning legacy systems is so hard [@jorgensen2026]. We could not open it and do not know what it concludes. **Method.** Follow shutdowns in progress, with a monthly interview about what blocked the next step. **Threat.** Asking every month is already a form of pressure, and may speed up what you want to measure.
:::

::: aberto What does it cost those who use it?
**Question.** How many hours and how many errors do double typing and moving between screens add? **Method.** Measure before, during and after, with a mental workload scale and a count of rework, as in the paediatrics study, extended until the shutdown. **Threat.** The arrival of the new one and the overlap happen together; separating them calls for areas that came in at different times.
:::

## What would make this lesson change its mind
A set of projects in which the overlap was short by decision, not by luck, with the same number of failures as the long ones. That would say we compare too much. Or the opposite: a record of quick cuts that caused large, rare harm, outside what the average shows. The stopping rule uses an average value. When the worst case is a person without medicine or without wages, the average should not decide on its own, and [aula:risco] shows what to use instead.

## If you keep four sentences
1. **The extra month costs the whole of the old system.** Negotiate with that supplier.
2. **The saving lives in the last piece.** Migrated is not switched off.
3. **Buy coverage, not months.** Replay last January.
4. **A dual run has a reason, a price, a stopping rule, a date and a name.** If one is missing, it has already begun to turn permanent.
