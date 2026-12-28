# ideia
## Three measures, and only one says whether it paid off
A commitment has five parts: the **quantity** promised, the **discount**, the **term**, the **scope** (which usage counts towards the promise) and the **way of paying**. People who negotiate talk about the discount. People who regret it nearly always regret the scope or the term.

::: definicao Usage commitment, for this lesson
Let $x_t$ be the usage in period $t$, at a full price of 1 per unit, and $q$ the quantity promised, at discount $d$. The cost of $T$ periods is
$$ C(q) = \sum_{t=1}^{T}\Big[(1-d)\,q + (x_t - q)^+\Big] $$
where $(x_t-q)^+$ is whatever went over the promise, or zero. The first term is paid with or without usage. That is what makes it a commitment.
:::

Three measures come out of this formula. **Coverage** $K$ is the share of the usage that got the discount. **Utilisation** $U$ is the share of the promise that did work. The **effective savings rate** $E$ is how far the bill fell from full price. The FinOps Foundation's documentation uses the third to judge the whole strategy, and warns that it falls both with idle promises and with uncovered usage [@fofcompromisso]. A short sum links the three.

::: teorema The saving is a product
$$ E = K\left(1 - \frac{1-d}{U}\right) $$
So there is a saving if, and only if, $U > 1-d$.
:::

::: demonstracao
Let $M = \sum_t \min(x_t,q)$ be the usage served by the promise and $X = \sum_t x_t$ the total usage. Then $K = M/X$ and $U = M/(qT)$, and the excess is $X - M$.
The cost is $C = (1-d)qT + X - M$. Divide by $X$ and replace $qT$ with $M/U$: $C/X = (1-d)K/U + 1 - K$.
Since $E = 1 - C/X$, what remains is $E = K - (1-d)K/U$, which is the formula. The sign is that of the bracket, because $K$ is not negative.
:::

Put the radio's numbers in:

| Promise | Coverage | Utilisation | Effective saving |
|---|---|---|---|
| 4 servers | 62.7% | 100% | 18.8% |
| 5 servers | 72.5% | 92.5% | 17.6% |
| 6 servers | 80.4% | 85.4% | 14.5% |
| 8 servers | 92.2% | 73.4% | 4.3% |
| 10 servers | 100% | 63.75% | −9.8% |

Coverage rises from row to row and the saving falls. A dashboard that shows only the first column applauds the worst contract. Utilisation on its own misleads from the other side: promising a single server gives 100% utilisation and a saving of 4.7%. **Always ask for the third column.**

## One word covers three different contracts
"Commitment" names things that tie you down in different ways. What changes is the question "what exactly did I promise?".

| Family | What is promised | What can still change | What ties you down |
|---|---|---|---|
| by resource | a quantity of a given machine, in a given region | the program running on it | the technical choice |
| by spend in each hour | an amount of money per hour | the machine and, in some plans, the region and the service | spending that much every hour |
| by total spend | an amount over years, across the whole cloud | nearly everything inside the house | staying with that supplier |

Google Cloud describes the first two as resource-based or spend-based commitments, for one or three years [@gcpcuds]. AWS sells the second under the name Savings Plans, and offers a larger discount on the plan that fixes the machine family and the region: up to 72%, against up to 66% on the more flexible one [@awsspfaq]. The pattern repeats across the market: **the narrower the promise, the larger the discount**. These ceilings were read on 28 December 2026. "Up to" is the part that matters, because every machine and every term has its own number.

The third family is the negotiated agreement. The UK competition authority defines it as a promise of minimum spend over a period of years in return for a percentage discount [@cma2025final, p. 564]. It and the other two add up: one company may have an annual agreement and, inside it, hourly plans.

Two details of the hourly plan bring down many spreadsheets. What is left over in one hour **does not carry over to the next**, and the promise is counted at the discounted price, not at full price [@awsspregra]. To cover a usage of 10 at full price, with a 30% discount, you promise 7. Anyone who promises 10 buys 43% more than they meant to.

## It is not a booking, a forecast or a budget
**A capacity reservation** guarantees that a machine will be there when you ask. A discount does not. AWS states outright that Savings Plans do not reserve capacity [@awsspfaq]. If you need both things, you contract both.

**A forecast** says what you think you will use, and can change every week. A commitment is what you pay if the forecast fails. Forecasting well is the lesson [aula:preverc].

**A budget** is a ceiling the company sets for itself. A commitment is a **floor** it gives to someone else. Signing a floor equal to the ceiling removes all the room for manoeuvre in the year.

**Paying upfront** changes when the money leaves, not how much was promised. The two decisions are sold together and should be taken apart.

## The idea came from gas, electricity and trains
Contracts in which you pay even if you do not collect have an old name: *take or pay*. They spread through natural gas, where someone has to drill a well and lay a pipeline before selling the first cubic metre.

In 1985, Scott Masten and Keith Crocker proposed a reading that still organises the debate. The minimum obligation gives the right incentive to perform, and there is an optimal percentage for it, which depends on the features of the deal. They were arguing against the common view that the clause was only a by-product of prices controlled by the government. Control, they say, distorts the clause upwards: it appears *larger* than the optimum [@masten1985].

The question this leaves for the cloud is direct: which of the supplier's costs does your promise cover? With the pipeline, the answer is visible. In the cloud, the machine you hand back can be rented to someone else within minutes. When a good is so readily reused, the explanation through specific investment weakens and others gain weight. They come in the next section.

In Brazil, a law dissertation from PUC-Rio examined the clause in energy contracts and concluded that it is a **price clause**: a way of sharing risk, not a penalty [@macedo2022]. The difference has practical effects. A penalty is argued about as excessive punishment; a price is argued about as imbalance in the contract, and only when something extraordinary happens. Whoever drafts a cloud contract should ask their lawyers which of the two drawers the text falls into. This lesson is no substitute for that advice.

Anyone who runs a large building in Brazil already lives with the same design. On a high-voltage electricity bill, the distributor charges the **higher** of the contracted demand and the measured demand [@ren1000, art. 294]. Paying for power you did not use is routine for schools, hospitals and factories. I come back to that contract in "Line by line", because it has one extra piece that teaches a great deal.

## Why the supplier wants your promise
The usual sentence is "because that way they can plan". It deserves a closer look.

**Planning.** Researchers linked to Microsoft looked at billed usage in one large provider's data centres and found almost flat demand: average variation near 2%, and the largest below 6% [@kilcioglu2017, p. 89]. Many unsteady customers, added together, become steady. The provider already has much of the predictability with no contract at all. The study is from 2017, covers one provider, and the recent rush for artificial intelligence accelerators may have changed the picture. Even so, it weakens planning as the only explanation.

**Different prices for different people.** The UK authority treats the conditional discount as a form of price discrimination: those who accept the condition pay less, those who do not pay more [@cma2025final, p. 565]. Customers with steady usage and time to negotiate identify themselves, by signing.

**Making life hard for the rival.** This is the subtlest argument, and the sum is in "Break it on purpose". A discount on the whole spend charges anyone who wants to leave for the part that could not leave, too.

The three explanations live together. What changes between them is your power at the table. If the promise is worth something to the supplier because it makes switching harder, then your freedom to switch has a price, and you can charge for it.

# imagine
## The pass has been studied, with names and turnstiles
The person who buys the pass and stays at home is not an invention. In three gyms in the United States, two economists matched the contracts of 7,752 people with the turnstile, day by day, for three years. Those who chose a monthly fee above 70 dollars went, on average, 4.3 times a month. That came to more than 17 dollars a visit, when there was a ten-visit pass at 10 each [@dellavigna2006, p. 694]. Eight in ten of those people would have been better off paying by the visit [@dellavigna2006, p. 695].

The article's preferred explanation is too much confidence in who we will be tomorrow. People promise according to the usage they *intend* to have. A team that signs three years of cloud on the strength of the growth in the strategic plan is doing the same thing, with more zeros.

## Even the railway pass became a theorem
The German railway sells a card, the Bahncard, that gives a discount on every journey for a year. Deciding when to buy it, without knowing how many journeys will come, gave its name to a problem studied in computer science. Buying reservations in the cloud is a version of it, with many machines at once [@wang2013, p. 3]. The answer, which comes in "Line by line", is for people who have no forecast at all.

## What the bus hides
**The pass belongs to one person; the promise belongs to the company.** If you stay at home, nobody uses your seat. In the cloud, the hour one team leaves free can serve another. That is why buying together changes the sum.

**The bus is the same all year.** The machine you promised gets old. A new one may do the same work in fewer hours, and the promise goes on counting the old hours.

**The pass has one price.** In the cloud, the term, the rigidity and the way of paying have separate prices, and you choose on each one.

**Nobody rearranges their life to use up the pass.** Companies do. Close to the end of an annual agreement, the question appears: "what else could we spend this on?". It is the sign that the promise has started to decide in place of the people who made it.

# preveja
## The average pulls the hand that decides
Many people answer 6, and if you did, you are in good company. The radio's problem has a name: it is the **newsvendor** problem, about someone who decides before dawn how many papers to buy without knowing how many will sell. Maurice Schweitzer and Gérard Cachon had 34 MBA students play it for thirty rounds. The distribution of demand was known, with a mean of 150. There was no surprise to guess at.

| Situation | Best order | People's average order |
|---|---|---|
| high margin, running short hurts more | 225 | 177 |
| low margin, having too many hurts more | 75 | 134 |

Both errors go the same way: towards the middle [@schweitzer2000, p. 411-412]. Neither repetition nor teaching fixed it. The second experiment used 44 students who had already studied this very problem the year before [@schweitzer2000], and the abstract records that feedback and training did not remove the error. A meta-analysis of 24 papers confirmed the pull to the centre as a very stable phenomenon. What it disputes is the idea that the error is always larger on one of the sides, because that depends on how the game is set up [@zhang2019].

Promising usage at a small discount is the second row of the table: having too much hurts more than running short. The prediction, then, is that people promise **too much** and call the result balance. With a large discount, above 50%, the situation becomes the first row, and the same instinct leads them to promise too little. Carrying the finding from a laboratory to a purchasing meeting is this lesson's inference.

## Liking a fixed bill pushes too
There is a second force. Anja Lambrecht and Bernd Skiera compared the tariff people chose with the one that would have been cheaper, in three sets of data. The preference for the dearer flat rate was more common and more persistent than the opposite error. Three causes found support [@lambrecht2006, p. 212]:

- **insurance**: paying to avoid a shock;
- **the taxi meter**: the pleasure of use falls when you watch the counter run;
- **overestimation**: thinking you will use more than you do.

The first two are not foolish. A co-operative that has to approve its budget at a general meeting may well pay a little more for a bill that does not move. The mistake is to pay for this insurance without knowing you bought any. Ask: *how much extra a year are we willing to pay for a fixed amount?* If nobody names a figure, it was not insurance, it was habit.

The same study carries a warning about the other side of the table: the preference for the flat rate did not noticeably increase the number of customers who left, so it brings the supplier profit in the short and the long run. Customers who overpay by the unit end up leaving. The market will not correct the first error for you.

## And most people may be erring on the low side
The two findings suggest too much commitment. Data from a monitoring company show the other side. Among its customers, 67% of organisations used some commitment discount, against 72% the year before, and only 29% covered more than half of the spend that would qualify [@datadog2024]. The source sells cost tooling and the sample is its own customers, so read it as a hint.

How do these fit together? One possible reading, which is this lesson's: the error upwards happens **inside the purchase**, when someone has already decided to buy and is choosing how much. The error downwards happens **before it**, when the decision has no owner and full price wins by default. The remedy for one makes the other worse. Coverage targets cure the omission and encourage the excess.

| Common prediction | What the sum says |
|---|---|
| "the middle is prudent" | the middle is a bigger purchase than the floor |
| "a bigger discount is a better deal" | only if the last unit works more than $1-d$ of the time |
| "no promise, no risk" | the risk becomes a certainty: full price every day |
| "three years is always too risky" | it depends on the chance that the usage ends, and that can be worked out |

The last row surprises quite a few people. The next part does the sum.

# rodar
## The sum works lying on its side
The meeting compared three totals. There is a route that shows why the winner wins, and it fits on squared paper. Instead of looking moment by moment, look **server by server**. The first is idle only if nobody uses anything. The tenth works only at the peak.

```svg alt="Ten rows, one per server, and eight columns, one per time of day. Servers 1 to 4 work at every time, 100%. The fifth works 62.5% of the time, the sixth 50%, the seventh and eighth 37.5%, the ninth and tenth 25%. A yellow line separates the fourth from the fifth" legenda="Read by row, not by column. Each row is a server. A solid square worked, a dashed one stood idle. With a 30% discount, only the rows above 70% fall below the yellow line."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="150" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">times of day</text><text x="352" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">working</text><text x="28" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><rect x="46" y="32" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="76" y="32" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="106" y="32" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="136" y="32" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="166" y="32" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="196" y="32" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="226" y="32" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="256" y="32" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><text x="352" y="47" font-size="15" text-anchor="middle" fill="#e6edf3">25%</text><text x="28" y="70" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><rect x="46" y="55" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="76" y="55" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="106" y="55" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="136" y="55" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="166" y="55" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="196" y="55" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="226" y="55" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="256" y="55" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><text x="352" y="70" font-size="15" text-anchor="middle" fill="#e6edf3">25%</text><text x="28" y="93" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><rect x="46" y="78" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="76" y="78" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="106" y="78" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="136" y="78" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="166" y="78" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="196" y="78" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="226" y="78" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="256" y="78" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><text x="352" y="93" font-size="15" text-anchor="middle" fill="#e6edf3">37.5%</text><text x="28" y="116" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><rect x="46" y="101" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="76" y="101" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="106" y="101" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="136" y="101" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="166" y="101" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="196" y="101" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="226" y="101" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="256" y="101" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><text x="352" y="116" font-size="15" text-anchor="middle" fill="#e6edf3">37.5%</text><text x="28" y="139" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><rect x="46" y="124" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="76" y="124" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="106" y="124" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="136" y="124" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="166" y="124" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="196" y="124" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="226" y="124" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="256" y="124" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><text x="352" y="139" font-size="15" text-anchor="middle" fill="#e6edf3">50%</text><text x="28" y="162" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><rect x="46" y="147" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="76" y="147" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="106" y="147" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="136" y="147" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="166" y="147" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="196" y="147" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="226" y="147" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="256" y="147" width="26" height="18" rx="3" fill="#6aaeff"/><text x="352" y="162" font-size="15" text-anchor="middle" fill="#e6edf3">62.5%</text><text x="28" y="185" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><rect x="46" y="170" width="26" height="18" rx="3" fill="#34d399"/><rect x="76" y="170" width="26" height="18" rx="3" fill="#34d399"/><rect x="106" y="170" width="26" height="18" rx="3" fill="#34d399"/><rect x="136" y="170" width="26" height="18" rx="3" fill="#34d399"/><rect x="166" y="170" width="26" height="18" rx="3" fill="#34d399"/><rect x="196" y="170" width="26" height="18" rx="3" fill="#34d399"/><rect x="226" y="170" width="26" height="18" rx="3" fill="#34d399"/><rect x="256" y="170" width="26" height="18" rx="3" fill="#34d399"/><text x="352" y="185" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><text x="28" y="208" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><rect x="46" y="193" width="26" height="18" rx="3" fill="#34d399"/><rect x="76" y="193" width="26" height="18" rx="3" fill="#34d399"/><rect x="106" y="193" width="26" height="18" rx="3" fill="#34d399"/><rect x="136" y="193" width="26" height="18" rx="3" fill="#34d399"/><rect x="166" y="193" width="26" height="18" rx="3" fill="#34d399"/><rect x="196" y="193" width="26" height="18" rx="3" fill="#34d399"/><rect x="226" y="193" width="26" height="18" rx="3" fill="#34d399"/><rect x="256" y="193" width="26" height="18" rx="3" fill="#34d399"/><text x="352" y="208" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><text x="28" y="231" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><rect x="46" y="216" width="26" height="18" rx="3" fill="#34d399"/><rect x="76" y="216" width="26" height="18" rx="3" fill="#34d399"/><rect x="106" y="216" width="26" height="18" rx="3" fill="#34d399"/><rect x="136" y="216" width="26" height="18" rx="3" fill="#34d399"/><rect x="166" y="216" width="26" height="18" rx="3" fill="#34d399"/><rect x="196" y="216" width="26" height="18" rx="3" fill="#34d399"/><rect x="226" y="216" width="26" height="18" rx="3" fill="#34d399"/><rect x="256" y="216" width="26" height="18" rx="3" fill="#34d399"/><text x="352" y="231" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><text x="28" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><rect x="46" y="239" width="26" height="18" rx="3" fill="#34d399"/><rect x="76" y="239" width="26" height="18" rx="3" fill="#34d399"/><rect x="106" y="239" width="26" height="18" rx="3" fill="#34d399"/><rect x="136" y="239" width="26" height="18" rx="3" fill="#34d399"/><rect x="166" y="239" width="26" height="18" rx="3" fill="#34d399"/><rect x="196" y="239" width="26" height="18" rx="3" fill="#34d399"/><rect x="226" y="239" width="26" height="18" rx="3" fill="#34d399"/><rect x="256" y="239" width="26" height="18" rx="3" fill="#34d399"/><text x="352" y="254" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><path d="M14 168.5H388" stroke="#facc15" stroke-width="3"/><text x="200" y="284" font-size="15" text-anchor="middle" fill="#facc15">below the yellow line, committing pays</text></svg>
```

Each row is an independent purchase. Promising the fifth server costs $0.7 \times 8 = 5.6$ a day. Without the promise it would cost 5, because it works at five moments. The promise loses by 0.6. The sixth loses by 1.6 and the tenth by 3.6. The first four gain 2.4 each, and $4 \times 2.4 = 9.6$ is exactly the difference between 51 and 41.4.

The rule is the lesson's own, now with the reason in plain sight: **a row pays when it works more than $1-d$ of the time**. Add up only the rows that pay and you have the best contract. Nobody needs to test ten totals.

```svg alt="Two curves of daily cost against the number of servers committed. With a 30% discount the cost starts at 51, falls to 41.4 at four servers and rises to 56 at ten. With 45% it falls to 36 at five servers and rises to 44" legenda="Look for the bottom of each curve. The left side falls in a straight line, the right side rises slowly at first. Being one server out costs little; committing to the peak wipes out the 30% discount."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M56 205H372" stroke="#2b3a4a" stroke-width="1.5"/><text x="48" y="209.8" font-size="15" text-anchor="end" fill="#a9b7c6">36</text><path d="M56 129H372" stroke="#2b3a4a" stroke-width="1.5"/><text x="48" y="133.8" font-size="15" text-anchor="end" fill="#a9b7c6">46</text><path d="M56 53H372" stroke="#2b3a4a" stroke-width="1.5"/><text x="48" y="57.80000000000001" font-size="15" text-anchor="end" fill="#a9b7c6">56</text><path d="M56 91H372" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 5"/><text x="210" y="82.80000000000001" font-size="15" text-anchor="middle" fill="#a9b7c6">no commitment: 51</text><path d="M56 90.8L87 109.0L118 127.3L149 145.5L180 163.8L211 159.2L242 147.0L273 127.3L304 107.5L335 80.2L366 52.8" fill="none" stroke="#facc15" stroke-width="3.5"/><path d="M56 90.8L87 118.2L118 145.5L149 172.9L180 200.2L211 204.8L242 201.8L273 191.1L304 180.5L335 162.2L366 144.0" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="8 5"/><circle cx="180" cy="163.8" r="7" fill="#facc15"/><text x="180" y="149.76000000000002" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">4</text><circle cx="211" cy="204.8" r="7" fill="#34d399"/><text x="211" y="190.8" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">5</text><text x="366" y="106.0" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">30%</text><text x="366" y="185.04" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">45%</text><text x="56" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="118" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="180" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="242" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="304" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><text x="366" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="214" y="266" font-size="15" text-anchor="middle" fill="#a9b7c6">servers committed</text></svg>
```

The shape of the curve carries two lessons the table hides. The bottom is shallow: at 30%, promising 5 instead of 4 costs 0.6 a day. A small mistake hardly shows. And the two sides are unequal: on the right, the curve climbs faster and faster. The precision worth buying is the kind that avoids the big mistake.

## People who plan power stations have drawn this for half a century
The sideways drawing was not born in the cloud. People who plan a country's generating plant solve the same problem under the name of **screening curves**, a method published in 1969. You sort the year's demand, cut it into slices of 1 MW and ask, for each slice, how many hours it will be used. The slice that is always on goes to the station that is dear to build and cheap to run. The one that runs for a few hours goes to the station that is cheap to build and dear to run [@batlle2013, p. 2].

Swap station for contract. The three-year promise is the baseload station: very dear when idle, cheap in continuous use. Full price is the peaking station. The one-year promise sits in the middle. A good mix uses all three, each at its own height.

The analogy also brings a warning, because the power sector reached the limits of the method before we did. The classic version assumes that only *how many* hours a slice works matters, not *when*. With wind and sun varying, stations began to start and stop more often, and that cycling costs money. Batlle and Rodilla had to add the cost of the cycles to the sum [@batlle2013, p. 1]. In the cloud, the equivalent is the work of adapting a system so that it can grow and shrink. If a team spends a month making the peak slice switch off at night, that month belongs in the comparison. The last-unit rule does not see it.

## Time is a row too
Now turn the paper round. A column is a month, and the question is how long the server will go on being needed. The discounts below are the ones a 2025 study collected from AWS price lists for common machine families: 28% for one year and 52% for three [@stokely2025, p. 4]. They are a reference for the sum, not today's price.

| | One year | Three years |
|---|---|---|
| share of full price | 72% | 48% |
| total promised, in months of full price | 8.64 | 17.28 |
| the promise pays for itself after | 8.6 months of use | 17.3 months of use |

Look at the third row. The three-year promise needs **less than a year and a half** of continuous use to break even with full price. The name frightens more than the sum does.

The right comparison, though, is not with full price. It is with the best alternative, which includes buying one year at a time and stopping when the usage ends.

| The server is needed for | Single years | Three years | Winner |
|---|---|---|---|
| 12 months | 8.64 | 17.28 | single years |
| 18 months | 14.64 | 17.28 | single years |
| 24 months | 17.28 | 17.28 | a tie |
| 30 months | 23.28 | 17.28 | three years |
| 36 months | 25.92 | 17.28 | three years |

The tie falls at two round years, because two years at 72% cost the same as three at 48%. **With these discounts, the question for whoever looks after the system is: will this still be here in 24 months?** It is easier to answer than "how much will we use in three years?".

## Four futures, four strategies
The radio's case had a single future. Let us put four on the table: usage stays at 100; it falls to 60 after a year, because a new machine does more; it falls to 40 after six months; or it ends after a year. And four strategies: promise nothing; each year promise 80% of what is in use; build a **ladder** of four steps of 20, one a quarter, renewing only what fits; or promise 80 for three years. The program really runs and you can change the numbers. The usage and the futures are made up.

```python rodar
FULL, ONE_YEAR, THREE_YEARS = 1.00, 0.72, 0.48


def cost(usage, deals):
    total = 0
    for month, x in enumerate(usage):
        live = [d for d in deals if d[0] <= month < d[1]]
        committed = sum(d[2] for d in live)
        total += sum(d[2] * d[3] for d in live)
        total += max(0, x - committed) * FULL
    return round(total)


def yearly(usage):
    # each year commits to 80% of the usage seen that day
    dates = (0, 12, 24)
    return [(m, m + 12, 0.8 * usage[m], ONE_YEAR) for m in dates]


def ladder(usage):
    # four steps of 20, one a quarter; each renews only if
    # the total committed fits within 80% of that day's usage
    deals = []
    for step in range(4):
        month = 3 * step
        while month < 36:
            live = [d for d in deals if d[0] <= month < d[1]]
            held = sum(d[2] for d in live)
            fits = held + 20 <= 0.8 * usage[month]
            if fits:
                deals.append((month, month + 12, 20, ONE_YEAR))
            month += 12 if fits else 3
    return deals


futures = {
    "steady": [100] * 36,
    "falls to 60": [100] * 12 + [60] * 24,
    "falls to 40": [100] * 6 + [40] * 30,
    "ends": [100] * 12 + [0] * 24,
}
print(f"{'future':<13}{'none':>6}{'yearly':>7}{'ladder':>8}{'3 years':>8}")
for name, usage in futures.items():
    row = [
        cost(usage, []),
        cost(usage, yearly(usage)),
        cost(usage, ladder(usage)),
        cost(usage, [(0, 36, 80, THREE_YEARS)]),
    ]
    print(f"{name:<13}{row[0]:>6}{row[1]:>7}{row[2]:>8}{row[3]:>8}")
```

Read down the columns. Three years is the cheapest in three of the four futures, including two in which usage plunges. A 52% discount pays for a lot of slack: in the second future, 20 units stand idle for 24 months and it still wins. In the last one it is the worst of all, worse than having promised nothing.

The ladder, praised in almost every presentation, wins no row. It comes close to the best in one case, and loses to doing nothing when everything ends, because three of its four steps were bought during the year. It is dear at the start, when most of the usage is still at full price. What it buys is something else: every three months there is a day on which you can stop.

```svg alt="At the top, one twelve-month bar with a single expiry, in month 12. Below, four bars that start in months 0, 3, 6 and 9 and expire in months 12, 15, 18 and 21, with a dashed renewal" legenda="Each yellow mark is a day on which you can change your mind. The single purchase has one. The ladder has one a quarter, and pays for it by being uncovered at the start."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">a single purchase</text><rect x="44" y="36" width="163" height="34" rx="5" fill="#fb8b8b"/><path d="M207 30V76" stroke="#facc15" stroke-width="4"/><text x="217.2" y="58" font-size="15" text-anchor="start" fill="#facc15">all decided here</text><text x="200" y="108" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">a ladder of four steps</text><rect x="44.0" y="120" width="160.2" height="19" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="208.7" y="120" width="160.2" height="19" rx="4" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><path d="M207 116V143" stroke="#facc15" stroke-width="4"/><rect x="84.8" y="146" width="160.2" height="19" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="249.5" y="146" width="119.4" height="19" rx="4" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><path d="M248 142V169" stroke="#facc15" stroke-width="4"/><rect x="125.6" y="172" width="160.2" height="19" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="290.3" y="172" width="78.6" height="19" rx="4" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><path d="M289 168V195" stroke="#facc15" stroke-width="4"/><rect x="166.4" y="198" width="160.2" height="19" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="331.1" y="198" width="37.8" height="19" rx="4" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><path d="M330 194V221" stroke="#facc15" stroke-width="4"/><text x="44.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="84.8" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="125.6" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="166.39999999999998" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="207.2" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="248.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="288.79999999999995" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">18</text><text x="329.59999999999997" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">21</text><text x="370.4" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">month</text></svg>
```

## Regret helps when there are no probabilities
We still have to decide without knowing which future is coming. An old criterion is **regret**: in each future, how much more did your choice cost than the best choice for that future?

| Future | None | Yearly | Ladder | Three years |
|---|---|---|---|---|
| steady | 1,498 | 692 | 792 | 0 |
| falls to 60 | 1,018 | 427 | 617 | 0 |
| falls to 40 | 298 | 54 | 29 | 0 |
| ends | 269 | 0 | 360 | 691 |
| **worst case** | **1,498** | **692** | **792** | **691** |

Yearly and three years tie in the worst case. Someone who cannot put any number on the futures gets no answer here, and that is information: the decision depends on the **chance that the usage ends**. The turning point can be found. If only the first and last futures existed, three years would win while the chance $p$ of ending satisfied $691\,p < 692\,(1-p)$, that is, below 50%. If the other possible future were the fall to 60, the sum would be $691\,p < 427\,(1-p)$, and the limit would drop to 38%.

Take the question to the meeting in that form. "Do you think there is more than a one in three chance that we switch this off within a year?" gets an answer. "Is three years risky?" gets an opinion.

::: limite What the program leaves out
Full price stays the same for three years, when there is usually a new machine and a new price list. The promise holds for any machine, which is true only of the flexible plans, with a smaller discount. Nobody reuses the slack. Tomorrow's money is worth the same as today's. The first two simplifications favour the long term; the third works against it.
:::

## Paying upfront is a loan, and it has a rate
The supplier usually gives a slightly larger discount to those who pay everything at the start. Accepting it means lending them money. Compare the rate with your company's own.

Twelve monthly instalments of 1, brought back to today at 15% interest a year, are worth 11.13. Paying upfront only breaks even if the upfront price is 7.2% below the sum of the instalments. At 10% interest the cut-off is 5%; at 20%, 9.3%. In the 2020 study of AWS, the one-year plan paid upfront had a 40% discount, and the version with nothing upfront had 3 to 4 points less [@ambati2020, p. 2]. Paying 60 instead of 63 or 64 is paying 4.7% to 6.3% less. It is worth it for someone who can borrow at 10%, and not for someone who borrows at 15%. In a country with high interest rates, such as Brazil, paying early seldom pays off. The technique for bringing amounts back to today is in [aula:vpl].

There is a second cost, which does not show in the rate. Money that has left does not come back if the usage ends, and it is harder to renegotiate with someone who has already been paid.

# linhas
## Lines 1 and 3: proving the rule when the future is uncertain
The rule "more than $1-d$ of the time" was shown with eight known moments. It also holds when usage is uncertain, and the proof is the same idea as the rows of the drawing.

::: teorema The last-unit rule
Let $x_t \ge 0$ be the usage in period $t$, a random whole number, and let $q$ be a whole number. Define $\phi_k = \frac{1}{T}\sum_{t}\Pr(x_t \ge k)$, the expected fraction of the term in which unit $k$ works. The expected cost is lowest when all units with $\phi_k > 1-d$ are promised, and none with $\phi_k < 1-d$.
:::

::: demonstracao
Any whole number $x$ is the sum of the steps it reaches: $x = \sum_{k\ge1}\mathbf{1}[x \ge k]$. In the same way, $(x-q)^+ = \sum_{k>q}\mathbf{1}[x\ge k]$, because only the steps above $q$ count.
Take the expectation of the cost and swap the order of the sums, which is allowed because the terms are not negative:
$$ \mathbb{E}\,C(q) = \sum_{k=1}^{q}(1-d)\,T \;+\; \sum_{k>q} T\,\phi_k $$
Each unit $k$ appears in only one of the sums. Promised, it costs $(1-d)T$; at full price, it costs $T\phi_k$. The lowest cost takes the smaller term for each $k$.
It remains to see that this choice has the form "all up to $q$". Since $x_t \ge k+1$ implies $x_t \ge k$, the sequence $\phi_k$ never grows. If unit $k$ pays, all the ones before it pay.
:::

Three consequences come free with the formula.

**Doubt goes into the same sum as the timetable.** A server that works 100% of the time, but has a 40% chance of being switched off in the fifth month, has $\phi = 0.6 + 0.4\times 5/12 = 0.77$. Against a 30% discount, it still pays. There is no need to add a "safety margin" on top.

**The order of events does not matter to the total.** The idle fraction may come from the small hours or from the end of the contract. The money is the same; the conversation you have to reduce it is a different one.

**Correlation between hours does not change the expected optimum.** It changes the size of the shock. Two companies with the same $\phi_k$ have the same best $q$, and one of them may spend a whole year with the promise idle. Anyone who cannot bear the shock promises less, and should call that a preference for lower risk.

With continuous usage, the condition becomes $\Pr(x > q) = 1-d$: the fraction of time in which usage goes over the promise should equal the promise's relative price. It is the newsvendor's critical point in other clothes. A Snowflake study writes the same problem as the area above and below a horizontal line, with different weights, and finds the minimum by computer [@stokely2025, p. 4].

## A term for each slice
The last-unit rule chooses *how much*. We still have to choose *for how long*, and that answer also goes slice by slice. For each one, ask whoever looks after the system for the chance that it will still be in use a year from now, and two years from now. Suppose, to keep it simple, that usage only ends on the anniversary of the contract, and that on the anniversary you know.

Let $s_1$ be the chance that the slice survives the first year and $s_2$ the chance that it survives the second. Buying one year at a time costs, in months of full price, $8.64\,(1 + s_1 + s_2)$ at a 28% discount. Three years at once cost 17.28 at 52%. The long term wins when

$$ s_1 + s_2 > \frac{17.28}{8.64} - 1 = 1 $$

The rule fits in your memory: **add the two chances; if they pass 1, three years**. With other discounts, redo the division and replace the 1.

| Slice | Still here after 1 year | Still here after 2 years | Sum | Term |
|---|---|---|---|---|
| central database | 95% | 90% | 1.85 | three years |
| servers of the current site | 80% | 40% | 1.20 | three years |
| the new project's environment | 60% | 30% | 0.90 | one year |
| end-of-month peak | works 20% of the time | | | none |

The chances are made up. The second case deserves a pause: there is a 60% chance that the site will not exist in the third year, and still the long term wins on average. It wins narrowly: $8.64 \times 2.2 = 19.0$ against 17.28. A chance of 55% instead of the 80%, and the sum falls to 0.95. When the sum lies between 0.8 and 1.2, the estimate is too fragile to decide on its own, and the tie can be broken by cash, by public contract rules or by how tired the team is.

The last row is a reminder of the order. A slice has to pass the usage cut-off first, and only then the term one. No term rescues a machine that works 20% of the hours.

## A rival rule: waiting is worth money too
The last-unit rule says "promise if the expected gain is positive". The theory of irreversible decisions disagrees with the word "if". Robert McDonald and Daniel Siegel studied when to make an investment that cannot be undone, with uncertain gain and cost. The rule "invest if the benefit exceeds the cost" ignores the value of waiting to know more. In their simulations, with reasonable parameters, it can be best to wait until the benefit is **twice** the cost [@mcdonald1982].

Who is right? Both, in situations you can tell apart.

| | The last-unit rule is enough | Waiting has value |
|---|---|---|
| information arrives | nothing new will come in time | a decision or a measurement has a date |
| waiting costs | each month at full price loses a lot | a few months at full price |
| the contract | ends soon | ties you for years |

The cloud has one feature on the side of haste: waiting costs the lost discount every month. Wait a month at 28% and you pay 0.28 more per unit. Suppose an architecture decision is due in three months, and there is a 30% chance that it removes the usage there and then. Promising a year today costs 8.64 in any case. Waiting costs 3 and, with a 70% chance, another 8.64 for the following twelve months. To compare equal periods, count the first twelve months and give them nine twelfths of the second promise: $3 + 0.7 \times 6.48 = 7.54$. Waiting wins by 1.10.

Lower the chance of removal to 10% and the sum turns: $3 + 0.9 \times 6.48 = 8.83$, against 8.64. The turning point is at 13%. **Waiting is justified when there is a date on which you will learn something that could change the answer.** "Let's wait and see" with no date is not an option, it is full price by default. The general reasoning is in [aula:opcoes].

## Line 3: why the purchase belongs to everyone
The lesson [aula:finops] explains why usage is decided in the teams and the discount is bought at the centre, and rests the second half on volume. Here is the proof.

::: teorema Joining up never costs more
Two teams use $a_t$ and $b_t$ and would promise, separately, $q_a$ and $q_b$. A single promise of $q_a+q_b$, at the same discount, serves both at a lower or equal cost.
:::

::: demonstracao
The promised part costs the same: $(1-d)(q_a+q_b)$. In the excess, $a_t - q_a \le (a_t-q_a)^+$ and the same for $b$. Add them: $a_t+b_t-q_a-q_b \le (a_t-q_a)^+ + (b_t-q_b)^+$. The right-hand side is not negative, so it is also at least the positive part of the left. This holds at each $t$, and therefore in the sum.
:::

The difference appears when one team is slack at the hour the other is stretched. One team uses 10 machines in the four daytime moments, and another uses 10 in the four at night. Alone, each machine works 50% of the time, nothing pays at 30%, and the bill is 80. Together, they use 10 all the time, promise 10 and pay 56. **The 30% discount existed for the company and for neither of the teams.**

The theorem has a footnote. It speaks of the total, and says nothing about who keeps the gain. If the saving lands on the bill of the team that happened to be using the covered machine, the others feel robbed. How to share it is the subject of [aula:showback]. On AWS, the plan first serves the account that bought it, and what is left goes to the others according to the sharing preference that was set [@awsspregra].

## Line 3 again: the discount is not one number
In spend-based plans, each type of usage has its own discount. The AWS documentation explains the order: the promise is spent first on the usage with the **highest** percentage saving, then on the next one [@awsspregra]. For the customer, that is the best possible order in each hour. It has a consequence sellers tend to leave out: **each extra dollar promised earns less than the one before**.

Take the documentation's own example, with hypothetical rates [@awsspregra]:

| Slice, in order | Full price per hour | Saving | Promise that covers it |
|---|---|---|---|
| r5 machines | 4.00 | 30% | 2.80 |
| Fargate | 22.40 | 25% | 16.80 |
| m5 machine with Windows | 10.00 | 18% | 8.20 |
| Lambda, duration | 22.50 | 15% | 19.13 |

The first slice pays if it is used in more than 70% of the hours. The last demands more than 85%. The theorem still holds, slice by slice, with the $d$ of each one. The weighted average of the discounts, which is what the sales proposal shows, is no use for deciding the size of the purchase. What decides is the **last** slice.

## Line 4: the electricity contract that charges on both sides
"Anything above it pays full price." In the cloud, going over is dear to the extent of the lost discount. In electricity demand, going over is punished. The Brazilian regulator's rule charges the higher of contracted and measured demand [@ren1000, art. 294]. If the consumer goes above 105% of the contract, they also pay the excess times **twice** the tariff [@ren1000, art. 301].

What is the best promise there? Leave the 5% tolerance aside for a moment. With a tariff of 1, the cost of a month is $\max(x,q) + 2(x-q)^+$. Raising $q$ by one unit costs 1 in the months when usage was below, and saves 2 in the months when it went over. At the optimum, the two sides are equal:

$$ \Pr(x<q) = 2\,\Pr(x>q) \quad\Longrightarrow\quad \Pr(x>q) = \tfrac{1}{3} $$

The result goes against the instinct of anyone who runs a building. **Without the tolerance, usage should go over the contract in about four months a year.** Someone who never goes over is contracting too much. The tolerance moves the number. With twelve months of demand from 300 to 410, rising in tens, the best promise becomes 381: three months lie above it, and only one pays the excess charge. The year costs 4,687, against 4,920 for someone who contracts the peak of 410. The numbers are made up; the rule was read in the consolidated text on 28 December 2026.

Brazilian universities have studied this adjustment for years. A dissertation from UFRN looked for the best demand for the central campus with a genetic algorithm and checked the result by testing every possibility [@azevedo2019]. The exhaustive test is the part you can copy today: with one or two numbers to choose, a spreadsheet goes through them all. Save the sophisticated method for when there are many slices and terms.

Now compare it with the cloud. With a 28% discount, usage should go over the promise 72% of the time. In the electricity contract, 33%. Both are "commit and pay the difference", and the right point comes from two numbers: what it costs to have too much and what it costs to run short. **Copying another company's coverage percentage is copying the answer to another contract.**

## Line 5: deciding with no forecast at all
Yara says "you cover 100% of your usage", and the radio had a year of records to answer with. What about someone who has only now started? Computer science has studied this question for decades under the name of ski rental: hire every day or buy the pair, without knowing how many days of snow will come. A rule is measured by its worst case: how many times more it can cost than the decision of someone who knew the future.

::: teorema The best guarantee without a forecast
A machine will be needed for an unknown time $L \le T$. Full price is 1 a month, and the $T$-month promise costs $B = (1-d)T$, with no return. Among rules that do not draw lots, the best possible guarantee is $\min\{2,\ 1/(1-d)\}$ times the ideal cost. If $d \le 50\%$, the rule that achieves it is "never promise". If $d \ge 50\%$, it is "pay full price until you have spent $B$, and then promise".
:::

::: demonstracao
Knowing $L$, the best cost is $\min(L,B)$.
**Never promising** costs $L$. The ratio only passes 1 when $L > B$, and the worst case is $L = T$: $T/B = 1/(1-d)$.
**Waiting and promising** costs $L$ if $L \le B$, which is the ideal. If $L > B$, it costs $B + B$, against an ideal of $B$: ratio 2.
**Nothing does better.** A rule that does not draw lots either never promises, and has ratio $1/(1-d)$ in the worst case, or promises at some moment $s$. In that case, imagine that the usage ends straight afterwards. The rule paid $s+B$, and the ideal was $\min(s,B)$. As $s$ and $B$ are both at least that minimum, the ratio is at least 2.
:::

Wang, Li and Liang solved the hard version, with many machines, contracts that expire and a discount $\alpha$ on each hour used after the entry fee. The waiting rule guarantees $2-\alpha$ times the ideal, and a version that draws lots guarantees $e/(e-1+\alpha)$; they prove that there is no better guarantee in that model [@wang2013, p. 2]. In a contract where the promise pays for everything, $\alpha = 0$: twice, or 1.58 with a draw.

This lesson's theorem adds a caution about today's prices. The famous result is useful when the promise is very cheap next to continuous use. With a 28% discount for one year, **never promising** costs at most 39% more than the ideal, and the waiting rule can cost twice as much. At 52% for three years, the two guarantees almost meet: 2.08 and 2. The practical reading: **a shallow discount is worth having only with a forecast. Without one, full price is the defensible choice for longer than the dashboards suggest.**

The guarantee looks at the worst case, and life tends to be kinder. Recent research tries to join the two worlds: use the forecast when it is good and keep a ceiling on the loss when it fails. A 2024 paper did this for the railway card, with the guarantee written as a function of the forecast's error [@zhao2024].

You can copy the good part of the idea with no algorithm. For a new system, put in the diary the date by which full price will have paid for the promise. When it comes, you will have months of records and a concrete question: does this go on? The value of the wait lies in the information it brings.

## The public contract has one more line
The model for buying cloud in Brazilian federal bodies defines **reserved resources** as those with a consumption plan for a period and a discount, paid in advance or by the month. Item 26.4 tells those who supervise the contract to ensure that the reservation period **does not go beyond the life of the contract** [@portaria5950].

The rule keeps the body from owing money to an intermediary with whom it no longer has a relationship. It also has a price. A contract in its second year, with one year ahead, cannot buy three years, even if the usage is certain. The reading is this lesson's: the date of the tender decides part of the discount, and it is worth putting the reservation into the planning, before the call for bids. This is the text as published in the official gazette. Check for amendments with the procurement team.

# quebre
## Two real contracts, and what set them apart
People who get a cloud commitment wrong seldom publish the mistake. In this search we did not find a company that disclosed how much it paid for cloud spend promised and not made. We found two contracts of the same design, told in reports to investors.

**A promise below the pace.** In April 2021, Pinterest committed to buying at least 3.25 billion dollars from AWS by April 2029, and to paying the difference if it did not get there. In September 2022, 2,513 million were still to go [@pinterest2022]. Two years later, 1,279.1 million [@pinterest2024].

Do the sum the report does not do. In 24 months the company worked off 1,233.9 million, or 51 a month. From there to the end it needed 1,279.1 over 55 months, or 23 a month. The promise asked for **less than half** the pace the company already had. The risk of excess was small from early on. In June 2026, long before the end date, came a new commitment, of 4 billion by 2031 [@pinterest2026].

The case is an example of slack. It does not prove that the contract was good: the discount is not public, and nobody outside knows whether a lower floor would have won the same price. Nor do we know how much the new agreement weighed in the choice to stay put.

**A promise that stayed when the business left.** The Canadian company Tucows resold mobile telephony and had a minimum volume contracted with a network operator. In 2020 it sold most of that service's customers. The contract with the operator stayed, and the small group that was left does not generate the volume to meet it. The company recorded 0.3 million dollars in penalties in 2023 [@tucows2023] and 1.3 million in 2024, and warned that it expected more until the contract ended [@tucows2024]. In the 2023 report, it says it managed only to defer part of the rise in the penalties, not to reduce them [@tucows2023].

This is telephony, not cloud, and the mechanism is identical. Usage did not fall because of a bad traffic forecast. It fell because the **company changed shape**. No hourly usage history would have warned anyone. The question that catches this case belongs to the board: *is a sale, a merger, a closure or a change of strategy possible within the term?* Whoever buys the commitment is often the last to know.

## The tool looks backwards, and the machine moves forwards
Every automatic recommendation is born from past usage. The Snowflake study shows what it fails to see, with three years of data from a large platform that runs on three clouds [@stokely2025]:

- demand for the pool of machines shown grew 58% a year, and even so **fell in 37% of the weeks** [@stokely2025, p. 5];
- in the two weeks of Christmas and New Year, usage was on average 8% lower than in the two before [@stokely2025, p. 5];
- a change of machine generation cut the median query time by between 20% and 50%, depending on the supplier [@stokely2025, p. 3].

The third item is the most treacherous, because it is good news. If the new machine does the work in 30% less time, you need about 30% fewer hours of it. A promise of quantity, made for the old machine, becomes excess on the day of the improvement. The same goes for a program that got faster. **Promising usage is betting that nobody in engineering will do a good job on that piece.** Ask them first.

The article deals with this by forecasting several windows ahead and taking the **lowest** level recommended among them, since the promise can grow and cannot shrink [@stokely2025, p. 6]. The rule fits on one sheet: work out the floor for the week, the quarter and the year, with the known changes, and promise the lowest of the three.

The authors work at the company that uses the method, and the total gain is not given in money. What they did publish openly is the dataset, and that allows checking.

## The ladder earns little in the example of those who recommend it
Buying in instalments with staggered end dates is the most repeated advice. The same study defends it and measured the gain over four weeks at the end of a year: 1.1%, in the best case, with perfect end dates [@stokely2025, p. 7]. In our simulation, the ladder lost to the single three-year purchase in every future except the one that ends.

This does not knock it down. It says what it is for. The ladder is **insurance**: it swaps a little saving for an exit date every quarter. It is worth more when the future is cloudy and the company is growing, and may be worth nothing for a floor nobody means to switch off. The advice also depends on who is buying. A team of three with twelve small contracts forgets a renewal, and a forgotten renewal costs more than 1.1%.

## There is a way out, with small print
"If it goes wrong, we'll sell it" or "we'll send it back". Check, at the source, what that means today. Read on 28 December 2026:

| Way out | Official rule | What gets in the way |
|---|---|---|
| return an AWS plan | within 7 days, in the same month, for promises of up to 100 dollars an hour [@awsspdevolve] | buying on the 30th leaves a day or two |
| the same, for AWS Brazil accounts | a plan paid upfront, in full or in part, **cannot** be returned [@awsspdevolve] | the general rule that circulates in presentations does not apply here |
| cancel an Azure reservation | up to 50,000 dollars cancelled in 12 months; no fee today, and the page warns that there may be one of 12% [@azuredevolve] | the ceiling is for the whole billing account |
| resell an AWS reservation | a 12% fee on the upfront price, a 30-day hold, a bank account in the United States [@awsrevenda] | you have to find a buyer |

There is a measurement for the last row. Three researchers followed that resale market for almost two years. The type of machine most often listed in the largest region stayed **more than four months** on sale [@ambati2020, p. 5]. It was a model from an earlier generation: people sell what has aged, and buyers want the new one. The same reason that makes you want to leave makes the buyer not want to come in. The data are from 2018 to 2020.

Treat the return as a fix for a typing mistake, and never as an exit strategy.

## A floor in another currency
A promise in dollars, paid by an organisation that earns in reais, hides a second bet. Usage can stay exactly on forecast and the floor can rise. Suppose a promise of 100,000 dollars a year, with an exchange rate of 5 at signing and 6 in the second year. The floor goes from 500,000 to 600,000 reais, with not one more machine. The numbers are made up.

Without a promise, the rise comes too, but there is a response: switch off, reduce, change. With a promise, the tied part rises in full. **The commitment takes away your answer to the exchange rate, at the very moment you would need it.** Three questions help: in which currency is the promise written, in which currency is the bill paid, and who in the company looks after the currency risk of the other purchases. If that person exists, they should see this contract. Formal treatment of this risk calls for a finance professional.

## What Brazilian law offers those who regret it
Little, and it is as well to know beforehand. The Civil Code lets a party ask to end a continuing contract when performance becomes excessively burdensome, with extreme advantage for the other side, because of an **extraordinary and unforeseeable** event [@codigocivil, art. 478]. The party asked can avoid the ending by offering fairer conditions [@codigocivil, art. 479]. A judge may also correct the amount, for an unforeseeable reason [@codigocivil, art. 317].

Read the requirement from the point of view of whoever signed. Usage fell because engineering improved the program, or because the product did not sell. None of that looks extraordinary, and the clause exists precisely to say who keeps that risk. The PUC-Rio dissertation accepts the theory in such contracts and asks for a case-by-case analysis [@macedo2022]. There is also the question of which law governs the contract, because many name that of another country.

The same code forbids, as a rule, agreeing payment in a foreign currency, with exceptions in special legislation [@codigocivil, art. 318]. Whether the bill comes from abroad or from a Brazilian company changes the treatment. These are questions for the lawyers **before** signing. We read the 2002 text on the website of the Chamber of Deputies; check the wording in force. This is not legal advice.

## When the target is coverage
Suppose the quarter's dashboard demands 80% coverage. The radio's team gets there by promising 6, and the bill rises from 41.4 to 43.6. Target met, money lost. It is the mechanism of [aula:goodhart], and here it can be measured to the penny.

The FinOps Foundation's public copy, from April 2024, carries reference numbers: keep utilisation around 80% on resource-based promises, and look for purchases that pay for themselves within nine months [@fofcompromisso]. Test both with this lesson's formula.

**Utilisation around 80%.** With a 28% discount, there is a saving only above 72%. A promise used 80% earns $1 - 0.72/0.8 = 10\%$ of what it covers, instead of 28%. At 52%, the same utilisation earns 40%. The number is weak in one case and acceptable in the other. And it applies to the whole promise: the last unit may be losing money while the average looks good.

**Nine months.** In a one-year contract, paying for itself in nine months means $12(1-d) \le 9$, or $d \ge 25\%$. In a three-year one it means $d \ge 75\%$, above the highest ceiling AWS advertises for compute. Read to the letter, the rule forbids every three-year contract. It is a filter against risk, and whoever adopts it should know that they have decided so.

Neither target has a study behind it on the page. Use the three measures together, slice by slice, and put the effective saving in the target.

## A mistake of method that inflates the saving
A dissertation from the Federal University of Juiz de Fora proposed choosing the university's contracted electricity demand with forecasting and optimisation. The text concludes that it would be possible to save 150,962 reais, or 4.7% of the annual bill [@teixeira2017, p. 47]. The work is careful to show its numbers, and that is what makes it possible to find the problem.

The cost of the proposed contract was worked out on **forecast** demand, and compared with the **real** bill. Part of the "saving" is the forecast having come in below what happened. The page itself carries the missing test: with real demand, and the best possible contract for it, the saving would be 44,178 reais, or 1.4%. That second number includes a technical restriction on going over, and the forecast version with the same restriction promised 109,367, or 3.4% [@teixeira2017, p. 47]. In the fair comparison, the promise was two and a half times the ceiling.

The mistake lives in almost every commitment spreadsheet. "We will save 30%" usually multiplies the discount by the usage *forecast*. Demand the sum in three columns: forecast cost, cost with the usage that happened, and the best possible cost with the usage that happened. The distance between the second and the third is what the forecast got wrong.

## The discount that weighs on those who want to leave
The UK competition authority spent almost two years looking at total-spend agreements. Among Azure's customers in the UK, 5% to 10% of those spending less than 1 million dollars had an agreement, and 90% to 100% of those spending more than 20 million [@cma2025final, p. 466]. Among the large ones, it is the rule.

The argument against them fits in an example from the report. A customer has 1,000 units it cannot take away from the supplier and 30 it could move to another. The agreement gives 2% on everything if it reaches 1,030. If it takes the 30 away, it loses the discount on the 1,000 as well. The rival has to cover that loss alone: $0.02 \times 1{,}030 / 30$, or a **69% discount**. If the customer had 100 stuck units instead of 1,000, it would be 9% [@cma2025final, p. 570].

```svg alt="Two bars. In the upper one, 1,000 units are stuck with the supplier and 30 are up for grabs: the rival needs a 69% discount. In the lower one, 100 are stuck and the same 30 are up for grabs: the rival needs 9%" legenda="The yellow slice is the same size in both bars. The 2% discount on everything weighs according to the blue, and it is the rival who has to match it. Numerical example from the UK competition authority."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="20" y="32" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">1,000 stuck</text><rect x="20" y="40" width="300" height="36" rx="4" fill="#6aaeff"/><rect x="324" y="40" width="9" height="36" rx="2" fill="#facc15"/><text x="20" y="100" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">the rival must offer 69%</text><text x="20" y="142" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">100 stuck</text><rect x="20" y="150" width="30" height="36" rx="4" fill="#6aaeff"/><rect x="54" y="150" width="9" height="36" rx="2" fill="#facc15"/><text x="20" y="210" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">the rival must offer 9%</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#facc15">yellow: 30 units up for grabs</text></svg>
```

The final conclusion surprises anyone who stops at the example. The authority decided that the agreements, **as applied today**, do not harm competition, because its quantitative analysis indicated that rivals can still compete. And it left a warning: the picture changes if the stuck part grows or if the discounts are strengthened [@cma2025final, p. 564]. Several of the numbers that support the conclusion are blanked out in the public version.

For you, the sum serves another purpose. It measures your **exit price** before you sign. Add up what cannot be moved, what can, and work out what discount the second supplier would have to offer. If it passes 30%, the competition for your next system is already over. What to do about the dependence itself is the subject of [aula:lockin].

## Once you sign, the price changes its nature
With the floor promised, the idle hour costs nothing extra. This creates one good effect and one bad one.

The good one: work that can wait fits into the valley for free. At Snowflake, the best level left about 4.3% of the promised capacity unused, concentrated at weekends, and an internal survey found close to 5% of the load that could be pushed into those hours [@stokely2025, p. 7-8].

The bad one: "it's already paid for" becomes an argument against any improvement. Switching off a useless system does not lower this month's bill, and the savings dashboard shows zero. The improvement is still worth making, for two reasons: it frees the promise for other usage, which will stop paying full price, and it shrinks the **next** purchase. The order between reducing and promising is the lesson [aula:otimizar].

## Who loses
**Whoever inherits the contract.** Three years outlast many people's time in post. The one who signs shows the saving in the first quarter; the one who comes after explains the excess. Record internally who decided, with what information and what would change it.

**The team that wanted to change.** With the floor signed, a redesign proposal has to compete against "free" machines. The saving on the purchase comes out of someone's budget for innovation, and that line does not appear.

**Whoever cannot reach the discount.** A conditional price charges more to those who cannot commit: the social project with yearly funding, the new company, the public laboratory with a twelve-month grant. The list price these people pay is, in part, what makes the others' discount possible. Saying how much would need data that suppliers do not publish.

## What the evidence supports
| Claim | What there is | Confidence |
|---|---|---|
| the last-unit rule is optimal | proof, given the assumptions | high |
| buying together costs less or the same | proof | high |
| people pull the decision towards the average | experiments and a meta-analysis, in the laboratory | high in the laboratory, medium in the cloud |
| a ladder saves money | one four-week case, told by the company | low as a saving, reasonable as insurance |
| leftovers can be resold | measurement from 2018 to 2020, at one supplier | medium, and out of date |
| high coverage shows maturity | we found no study linking the two | none |

# agora
## One page to take to the meeting
Fill this in before you talk to the supplier. The example is the radio's.

| Field | Filled in | Who answers |
|---|---|---|
| fraction of the time the last unit works | server 4: 100%; server 5: 62.5% | whoever has the hourly usage record |
| cut-off, $1-d$ | 70% | the proposal |
| technical change known within the term | change of system under study, no date | whoever plans the system |
| business change possible within the term | none until the licence is renewed | coordination |
| chance that the usage ends before half the term | one in ten | the two people above, separately |
| best alternative | renew year by year, not full price | treasury |
| expected effective saving | 18.8% | this lesson's sum |
| who is told of a fall and of the end date | Moacir, 90 days before | coordination |
| what would make us not renew | utilisation below 90% for a month | everyone |

Two instructions. Ask people for the chance that the usage ends **separately**, in writing, before the meeting; once the first one speaks, the others adjust. And write down the best alternative. Comparing with full price makes any contract look good.

**When not to use it.** If the eligible spend is less than the cost of two meetings a year, buy an evident floor for one year and move on. If a cut in usage is under way, finish the cut first. If the system is new, wait for the records.

## Seven questions for the supplier
1. Is the discount on quantity, on spend per hour or on total spend? What counts towards it?
2. Does what is left over in an hour, a month or a year carry over to the next period?
3. What is the discount on the **last** slice I am buying, not the average one?
4. If you launch a cheaper machine, does the promise apply to it?
5. What happens if we sell this part of the company, or if we are bought?
6. On what conditions can I return, transfer or reduce it, and does that hold for accounts in my country?
7. Is there a notice before the end date, and what happens if nobody answers: does it renew or go back to full price?

The fifth is the one from the telephony case. A spoken answer is no use. Ask for the clause.

## The conversation in which the number changes hands
An invented dialogue, in a fictional credit union.

**Supplier:** "Your report shows 58% coverage. The market works at 80."
**Iara, infrastructure:** "What is the usage of the last slice we'd need to reach 80?"
**Supplier:** "I would have to look."
**Iara:** "I looked. It works 55% of the hours. At a 28% discount, I lose 17% on every unit of that slice. In three years, at 52%, it gains."
**Benedito, finance:** "Three years I won't sign. In March the board decides whether we merge with the credit union next door."
**Iara:** "Then the floor for one year, and the upper slice waits for March."

The technical figure showed that the slice would pay. The business fact, which only Benedito had, changed the answer. Neither was on the dashboard. Iara's sum: the slice earns 0.55 and costs 0.72, so it loses 0.17 per unit promised.

## Exercises, from basic to qualifying
::: exercicio 1. Which contract is better?
Both have a 30% discount. Contract A has 70% coverage and 95% utilisation. Contract B has 90% coverage and 78% utilisation. Work out the effective saving of each.
:::
::: solucao
A: $0.70 \times (1 - 0.70/0.95) = 18.4\%$. B: $0.90 \times (1-0.70/0.78) = 9.2\%$.
B covers more and saves half as much. A coverage dashboard would choose B.
:::

::: exercicio 2. The machine that may leave
A machine will be used all year with a 60% chance. With a 40% chance, it will be switched off at the end of the fifth month. Is it worth promising it for a year at a 28% discount? And at 20%?
:::
::: solucao
The expected fraction is $0.6 + 0.4 \times 5/12 = 0.767$. At 28% the cut-off is 72%, and the promise pays. At 20% the cut-off is 80%, and it does not.
The result holds for the average. In four cases out of ten the company regrets it. If this happens only once and the amount is large, preferring not to suffer the shock is legitimate, and should be said out loud.
:::

::: exercicio 3. Against whom are you comparing?
A server will last 36 months with a 40% chance, or 12 months with a 60% chance. Discounts of 28% for one year and 52% for three. At the end of the first year, you will know which case it is. Compare full price, three years and one year at a time.
:::
::: solucao
Full price: $0.4\times36 + 0.6\times12 = 21.6$ months.
Three years: 17.28, always. By the last-unit rule, $\phi = 0.4 + 0.6/3 = 60\%$, above the cut-off of 48%: it pays **against full price**.
One year at a time: $0.4 \times 25.92 + 0.6 \times 8.64 = 15.55$. It is the smallest.
The rule compares promising with not promising. It does not see the third choice, which is to decide again with more information. The value of that wait, 1.73 months here, is what [aula:opcoes] calls an option.
:::

::: exercicio 4. Prove it
Show that, if the discount rises from $d$ to $d' > d$ with the same usage, the best level of promise never falls. Then show with an example that it can stay the same.
:::
::: solucao
The set of units that pay is $\{k : \phi_k > 1-d\}$. Since $1-d' < 1-d$, every unit that passed the old cut-off passes the new one. The set grows or stays the same, and the best $q$ is its size.
Example: at the radio, going from 30% to 35% moves the cut-off from 70% to 65%. The fifth server works 62.5% and stays out. Only from a 37.5% discount does it stop losing money.
The consequence at the table: a slightly larger discount may change nothing in your purchase, and still lower the price of what you would buy anyway. Negotiate before you decide the quantity.
:::

::: exercicio 5. Qualifying exam: the Buriti chain of pharmacies
The data are fictional and contradict each other on purpose. Usage, in units of full price per hour, repeats every week: 620 in 60 business hours, 480 in 60 weekday night hours, 360 in the 48 weekend hours. The dashboard recommends promising 480, because the average is 496. The discount is 28% for one year and 52% for three. Engineering sees an even chance of finishing, in the eighth month, a change that cuts all usage by 35%. Finance wants three years, "for predictability". A director says, in a corridor conversation, that there are talks to sell the chain, and the buyer uses another cloud. Write the recommendation on one page.
:::
::: solucao
**The level, first.** The slice up to 360 works 100% of the hours. The one from 360 to 480 works $120/168 = 71.4\%$. The one from 480 to 620, 35.7%. At 28%, the cut-off is 72%: the middle slice loses, by very little (395.6 against 394.9 per hour). The dashboard used the average and came close by luck. At 52%, the cut-off is 48%, and it would pass if nothing changed. With an even chance of the change, the fraction falls to $(71.4\% + 71.4\%\times 8/36)/2 = 43.7\%$: it stays out as well. The level to discuss is 360, or less.

**Three futures.** Average cost per hour over 36 months, with the sale happening at the end of the first year:

| Strategy | Nothing changes | Change in the eighth month | Sale at 12 months |
|---|---|---|---|
| A: 360 for three years | 308.5 | 214.9 | 218.0 |
| B: 360 for one year, then review | 394.9 | 289.4 | 131.6 |
| C: 234 for three years and 126 for one | 338.8 | 233.2 | 187.8 |
| nothing | 495.7 | 360.8 | 165.2 |

The number 234 is the floor after the change, $360 \times 0.65$. Worst regret: A, 86.4; B, 86.4; C, 56.2.

**Defensible answer A.** If the board denies the sale, three years on 360 wins in the two futures that remain, even with the change. Engineering's fear does not justify the short term, because the discount pays for the slack.

**Defensible answer B.** If the sale is likely, one year. The limit: against the future in which nothing changes, B wins when the chance of a sale passes 50%.

**Defensible answer C.** If nobody can say, C limits the damage. Its price is being 30.2 above the best when nothing changes.

**What decides.** One question to the chief executive: "is any corporate transaction possible within 12 months?". Corridor talk does not go into the document as fact. It goes in as a question, asked by someone entitled to ask it, because it may be confidential.

| Criterion | Points |
|---|---|
| calculates by slice, and refuses the average | 2 |
| separates the one-year cut-off from the three-year one | 1 |
| puts the technical change inside the expected fraction | 2 |
| compares with renewing year by year, not only with full price | 2 |
| treats the sale as uncertainty with a question and an owner, without exposing the rumour | 2 |
| says what would change their mind | 1 |

An answer with any of the three conclusions can earn full marks. Marks are lost by confusing "predictability" with saving: the long contract fixes the floor, and whatever goes over it still varies.
:::

## A research project that fits in a semester
**Question.** How much does a plain buying rule lose against the best possible purchase, with the future known?

**Data.** The public dataset of normalised machine demand released with the Snowflake study, with about three years by the hour [@stokely2025]. It needs access to no company.

**Method.** Walk through the series in time, without looking ahead. Each month, apply five rules: the floor of the last four weeks; the average; the last-unit rule on the last three months; the lowest level among several forecasts; never promise. Measure the cost with the usage that happened and divide it by the best cost with the future known. Repeat for discounts from 20% to 60%.

**A hypothesis that can fail.** That the recent floor, the most naive rule, stays within 5% of the most elaborate one at most discounts. The shallow bottom of the curve suggests so.

**Threats to validity.** It is one company, growing 58% a year, which forgives anyone who promises too much. Repeat it with the series reversed in time, as a test of shrinkage. The demand is the sum of thousands of customers and is smoother than that of an ordinary company. And the rules were proposed after seeing the article: choose them in writing before opening the data.

# lembrar
## The debate: is buying a discount FinOps, or the path of least effort?
::: debate In favour of starting with the commitment
It asks nobody to change any program. One person, with one report, lowers the bill in a week. Refusing that while waiting for the perfect architecture is paying full price on principle. Microsoft's page says something close: with steady usage, taking too long to decide is losing money [@mstaxas].
:::

::: debate Against
The discount rewards the usage that exists, including usage that should not. It hides the problem for one or three years and drains the motive to act. And the gain comes from a price the supplier chose, in a market the UK authority considers not to be working well [@cma2025resumo].
:::

This lesson's position: the two sides describe different slices. The floor that survives any improvement should be covered today. Everything above it deserves the question "why do we use this?" first. Someone who measures the fraction of each slice can do both things in the same month.

## What is not yet known
::: aberto Who pays for other people's discounts?
**Why it is open.** The UK authority concluded that the agreements do not harm competition in their current form, and warned that this may change [@cma2025final, p. 564]. The effect on the list price of those who do not sign is not measured there.
**How to investigate.** Compare how the list price and the effective price move by size of customer, with invoice data gathered by a consortium of buyers.
**Threat.** Those who hand over their invoices are those who look after them well.
**What would change the conclusion.** A list price that falls along with the negotiated one weakens the idea that some pay for others.
:::

::: aberto Does a good forecast change the decision, or only the number?
**Why it is open.** Algorithms with forecasts have a guarantee written as a function of the forecast's error [@zhao2024], and were tested on simulated journeys or public series, far from a purchasing committee.
**How to investigate.** For two years, keep the tool's recommendation, the decision taken and the reason for the difference.
**Threat.** People start to justify themselves better because they know they are being recorded.
**What would change the conclusion.** If people correct the tool for the worse, give it the first word. If they correct it for the better, find out what information they have and put it in the model.
:::

::: aberto Does the newsvendor bias appear in the cloud?
**Why it is open.** The pull towards the average is stable in the laboratory [@zhang2019]. In this search we found no test with people who really buy commitments.
**How to investigate.** Show the same usage curve to professionals, drawing lots for whether the discount is 28% or 52%, and measure the distance to the optimum.
**Threat.** With none of their own money at stake, people answer what sounds prudent.
**What would change the conclusion.** If professionals get both cases right, over-commitment has another cause, such as the coverage target.
:::

## Four ideas to take away
**The last unit decides.** Ask what fraction of the time *it* works and compare that with $1-d$. Average, peak and coverage answer other questions.

**The right comparison is with the second-best option.** Against full price, almost every contract wins. Against "one year now and decide again", the three-year one needs the usage to last more than two, at the discounts used here.

**The missing question is almost never technical.** The most instructive case in this lesson came from a company that sold the business and kept the contract.

**A long term buys discount; a ladder buys an exit.** Choose which of the two you want, say it out loud and write down who will be told ninety days before the end.
