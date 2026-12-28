# ideia
## A provision changes the date of a loss, and not its size
The first pass followed Lia up three steps. What changes from one step to the next is the **moment** at which the bank admits the loss. If Lia stops paying and the bank recovers 300 reais, the loss will be 700 under any accounting rule in the world. The rules disagree about when those 700 appear in the results: bit by bit and beforehand, or all at once and afterwards. The Federal Reserve says so in plain words when explaining the American standard: it does not alter the total losses that will be recognised, and it does alter how early [@loudis2021].

That sounds like little. The date matters because decisions are taken along the way. Between January and May, Banco Alameda can pay out profits, pay bonuses, lend more to seamstresses and tell the market that all is well. If the probable loss is missing from the accounts, every one of those decisions uses a number that is too high.

::: definicao Expected credit loss
It is the average of the possible losses, weighted by the chance of each and brought to today's value. A loss is the difference between what the contract promised and what the bank expects to receive. That is why there is a loss even when everything is expected to be paid, if it will be late: money later is worth less. This is how the Brazilian version of the international standard, CPC 48, defines the term [@cpc48].
:::

The same standard warns that the 12-month expected loss is often misunderstood. It is not the money that will be missing over the next 12 months, nor the loss on the customers the bank thinks will stop. It is the **whole-life** loss caused by defaults that begin in the next 12 months, multiplied by the chance of their beginning [@cpc48]. On Lia's sheet, the 60% lost in January includes everything the bank would fail to receive afterwards, however many years collection might take.

## A provision is not money put aside
The word "reserve" misleads almost everyone, and the roof analogy helps it along. When Edna records a provision of 18 reais, no banknote goes into a safe. Two entries are made: an expense of 18 in the results, and a reduction of 18 in the value at which the loan appears on the balance sheet. Lia's loan, which was carried at 1,000, is now carried at 982.

The consequence is practical. A provision pays no bills. A bank can have a huge provision and no cash. The defence against running out of cash is a different one, covered in [aula:liquidez]. What the provision does is prevent the bank from treating as profit, and paying out, money that probably will not come. It protects against optimism, and not against a run on the tills.

## How the world came to wait for losses to happen, and then changed its mind
Until 2017, the international standard worked with **incurred loss**: the bank recognised a loss only after an event that proved it, such as a long delay. The rule had a good intention. It took away managers' freedom to fatten provisions in good years, use them in bad ones, and present profits that were always smooth.

Kees Camfferman, a historian of accounting, went to the documents of 1998 to 2003, when the rule was born. According to the paper's abstract, it was not yet common then to see a clear choice between "incurred" and "expected". The two words became opposing banners later, and the confusion of the time complicated the debate [@camfferman2015]. It is a useful reminder: the story that accountants "did not think about the future" was told after the crisis, by people who already knew the ending.

The crisis of 2007 to 2009 showed the other side. American banks reached it with small provisions, raised them in the middle of the recession, and the peak came around 2010, with the recession over [@loudis2021]. "Too little, too late" became the official summary of the problem. The response was two standards:

- **IFRS 9**, international, issued in 2014 and effective since 2018, with three stages [@iasb2024, p. 6];
- **CECL**, American, effective for the largest banks since January 2020, with no stages: the whole-life loss goes in on day one [@loudis2021].

Brazil took a third road. From 2000, Resolução 2.682 required each loan to be placed in one of nine grades, from AA to H, with percentages from 0% to 100%. Days overdue set the best grade that could still be used, and the bank also had to consider the customer's situation [@cmn2682]. It was a mixed model: half arrears rule, half judgement. Resolução CMN 4.966, of 2021, replaced that system from January 2025 and brought the country closer to IFRS 9 [@cmn4966].

## Spain tried a third idea, and it was measured
Between "wait for it to happen" and "predict what is coming" there is another way: put aside a fixed amount in good years, predicting nothing, and release it in bad ones. Spain did that from 2000, with **dynamic provisioning**. Every year the bank recognised a long-run average loss, whether or not there were defaults. When the crisis arrived in 2008, those who had gathered more used more.

Gabriel Jiménez, Steven Ongena, José-Luis Peydró and Jesús Saurina followed company by company in the Spanish credit register. In good years the rule made no difference to companies, which switched banks without trouble. In the crisis it made a great deal. One extra percentage point of accumulated provision went with credit about 10 points higher, with more employment, and with a 1-point greater likelihood of the company surviving, in the 2015 working paper [@jimenez2017, p. 6]. The published version revised the numbers without changing the direction.

The case has two sides. Dynamic provisioning smoothed lending. It did not prevent the Spanish banking crisis, because what had been put aside was small beside what was lost on property. And it bothered accountants: recognising a loss tied to no loan takes away the balance sheet's job of describing the loans. The international standard refused that road and chose prediction. It was left with a problem Spain did not have, which is that predictions all get worse at the same time.

## Four systems, one customer
It is worth seeing the difference on the same loan of 1,000 reais, with no collateral. The figures in the row "own model" are the invented ones from the sheet. The others come from the rules.

| System | Up to date | 45 days | 95 days |
|---|---|---|---|
| Resolução 2.682, floor by arrears | 0 to 5 | 30 | 300 |
| Own model, three stages | 18 | 108 | 700 |
| Simplified floor, smaller banks | 19 | 150 | 534 |
| Floor for all, once in default | none | none | 500 |

The first row assumes grade AA or A when up to date. The third and fourth use portfolio C5, unsecured personal lending, from Resolução BCB 352 [@bcb352]. Three things stand out. The old system barely reacted at 45 days. The bank's own model is the one that depends most on the bank's opinion. And Brazil kept a **floor**, which the international standard does not have: however good the argument, personal lending more than 90 days overdue cannot carry a provision below half.

## What the change improved, with evidence
A rule that asks for predictions arouses suspicion, and rightly so. What the research found in its favour deserves recording. Germán López-Espinosa, Gaizka Ormazabal and Yuki Sakasai studied important banks from 74 countries. According to the abstract, expected-loss provisions predict a bank's future risk **better** than incurred-loss provisions. The market reacted to the information: announcements of a larger impact on adoption came with falls in share prices. And the advantage comes precisely from the new part, the provision on loans that have not yet stopped paying [@lopez2021].

The finding fits the role of stage 2. When it works, it is the only line on the balance sheet that speaks of what has not yet happened. The part "Break it on purpose" examines how often it works.

## Who the balance sheet is written for
Behind the technical discussion there is a dispute about the reader. The **accountant** writes for investors, who want to know what the bank is worth today. The number should be neutral: erring upwards is as bad as erring downwards. The **supervisor** looks after depositors, and prefers that any error should be on the side of prudence.

Both read the same provision. Novotny-Farkas examined this cohabitation in Europe and left a warning for each side. The supervisor helps by demanding criteria and consistency. If it intervenes too much, it puts a prudential bias into the accounts and spoils the information for investors. And he recalls that, in countries where the old rule already gave freedom to look ahead, that freedom was not always used to report expected losses: it served to build reserves [@novotny2016].

Brazil settled the matter by stacking the two wishes. The bank's estimate speaks to the investor. The floor speaks to the supervisor. The higher one applies. It works, and it has a reading cost: when the provision equals the floor, the reader does not know whether the bank agrees with it or was forced. That is why the rule requires the part above the floor to be recorded separately [@bcb352]. It is a short line, at the end of a long note, and perhaps the most informative one in the accounts.

## Five neighbours that answer other questions
| Concept | Question | Where to study it |
|---|---|---|
| Expected loss | How much does this loan lose, on average? | [aula:bancocredito] |
| Provision | How much of that is already in the results? | this lesson |
| Capital | What if the year is much worse than average? | [aula:bancocapital] |
| Price | How much to charge so that the average pays off? | [aula:bancocredito] |
| Non-performing ratio | How much has stalled for over 90 days? | [aula:bancocredito] |

The costliest confusion is between the first two rows and the last. The non-performing ratio looks back and counts. The provision looks ahead and estimates. A bank may have a stable ratio and rising provisions, because it has noticed something. That is exactly what they are for.

# imagine
## What the roof shows and what it hides
**Where it works.** The roof is the same, and what is known about it has changed. The stain brought nothing down. It made the family look further: from next year to every repair that may follow. That is the move from stage 1 to stage 2, in which the question covers a longer stretch.

**Where it misleads, first.** The family puts real money aside. The bank records an expense. If the comparison were exact, the family would write in a notebook "this house is worth less than I used to say" and would stop promising the party it was going to pay for with the difference.

**Where it misleads, next.** A roof does not know it has been classified. Lia knows, or feels it. In stage 2 the bank may cut her limit, refuse to renew or ring to offer help. Each of those changes the chance that she will pay. The classification moves the thing being classified.

**What it hides.** The family that owns the house sees the stain and decides alone. In the bank, the one who sees the stain is Tobias, the one who works it out is Nadir, the one who records it is Edna, and the ones who would like it to be small are the directors, at the end of the quarter. The story of a provision is also the story of a message that has to cross four desks without shrinking.

# preveja
## The jump from 18 to 108 is the sum of two jumps
People who miss the prediction on the sheet usually answer 18 or 700: "she hasn't stopped paying yet" or "it's gone". The 108 surprises because it looks too large for 45 days. Taking the number apart removes the surprise.

Suppose that the loan lasts three years with an unchanged balance, and that in January the chance of default was 3% in each year. Looking at all three years, the combined chance would be 8.7%, and the loss, 52 reais. In March, with the delay and the lost customer, the chances become 9%, 6% and 4%. Together they come to 17.9%, and the loss to 107. The sheet rounded.

| Step | Provision | What changed |
|---|---|---|
| January, one year ahead | 18 | |
| The same risk, whole life | 52 | The **horizon** of the question: 34 more |
| The new risk, whole life | 107 | The **risk**: 55 more |

More than a third of the jump comes from nothing Lia did. It comes from the rule, which switches the horizon when risk goes up. That step has a name in the literature, the cliff effect, and returns in the part "Break it on purpose".

## The average of the scenarios is not the average scenario
The second prediction that fails happens in the committee room. The standard asks for a probability-weighted amount that considers more than one possible outcome [@cpc48]. The temptation is to work out the loss in the central scenario and call it expected. The program compares the two, with invented figures.

```python rodar
scenarios = [("good", 0.3, 0.02, 0.50), ("central", 0.5, 0.03, 0.60), ("bad", 0.2, 0.09, 0.75)]
total = 0.0
for name, weight, chance, share in scenarios:
    loss = 1000 * chance * share
    total += weight * loss
    print(f"{name:8} loss {loss:5.1f} adds {weight * loss:5.1f}")
print(f"central scenario alone: {1000 * 0.03 * 0.6:.1f}")
print(f"mean of the three:      {total:.1f}")
```

The central scenario gives 18. The mean of the three gives 25.5, or 42% more. Nobody exaggerated. The loss grows more in the bad scenario than it shrinks in the good one, because chance and share lost get worse together. When the loss is a curve that accelerates, the average of the losses lies above the loss at the average.

::: teorema Jensen's inequality, in lending
If the loss $L(z)$ is a convex function of the state of the economy $z$, then $\mathbb{E}[L(z)] \ge L(\mathbb{E}[z])$.
:::

::: demonstracao
Let $m = \mathbb{E}[z]$. A convex function lies above any supporting line: there is a slope $b$ such that $L(z) \ge L(m) + b\,(z - m)$ for every $z$. Take the average of both sides. The last term vanishes, because $\mathbb{E}[z - m] = 0$. What remains is $\mathbb{E}[L(z)] \ge L(m)$.
:::

The European Central Bank found this error dressed as a sophisticated model. Some banks summed up new risks, such as energy or a trade war, in an adjustment to future GDP. The supervisor criticised the shortcut: GDP may not even fall, and certain exporters go under all the same. Treating everyone by the average ignores the curve and **understates** the loss [@ecb2024, p. 9 and 11].

## The old yardstick stays in the head
There is a third prediction, this one about people. When the rule changes, does judgement change with it? José Alves Dantas, Matheus Soares and Denis Simões compared 41 Brazilian banks that published accounts under both standards, from 2009 to 2020. The expected loss under IFRS 9 was supposed to be above the provision under the Brazilian rule. It was, and by a difference with no statistical significance. The authors suggest an **anchoring effect**: when estimating freely, banks stopped near the number Resolução 2.682 already gave [@dantas2023].

Anchoring is an old acquaintance of psychology: the first number seen pulls the ones that follow. The study did not observe anyone deciding, so the explanation is the authors' reading, and another is possible: the old rule may already have been a good estimate. For anyone arriving in 2026, the test costs little and almost nobody runs it. Ask for the model's estimate before showing last quarter's figure.

::: experimento Measure the anchor in your team
Prepare the file of a fictional customer. Give half the people the sentence "last quarter, the provision was 40", and the other half "it was 160". Ask each one, in silence, for today's provision. Compare the averages of the two groups. If they are far apart, the opening sentence is doing the work of the file. With ten people the result is good for a conversation, and not for a conclusion.
:::

# rodar
## The full sum, year by year
Lia's sheet multiplied three numbers. For a contract of several years, the multiplication repeats each year, with one precaution: only someone who did not stop in the first year can stop in the second.

Call $h_k$ the chance of default in year $k$, for those who got that far. The chance of getting there is the product of the years without trouble, $S_{k-1} = (1-h_1)(1-h_2)\cdots(1-h_{k-1})$. Let $\lambda_k$ be the share lost, $E_k$ the amount owed and $j$ the effective interest rate of the contract. Then:

$$ \text{ECL}_{\text{life}} = \sum_{k=1}^{n} \frac{S_{k-1}\; h_k\; \lambda_k\; E_k}{(1+j)^k} \qquad\qquad \text{ECL}_{12\text{m}} = \frac{h_1\, \lambda_1\, E_1}{1+j} $$

The second formula is the first term of the first. The standard requires discounting at the contract's own effective rate [@cpc48].

```python rodar
def loss(chances, share, balances, interest):
    alive, rows = 1.0, []
    for year, (h, owed) in enumerate(zip(chances, balances), 1):
        falls = alive * h
        value = falls * share * owed / (1 + interest) ** year
        rows.append((year, alive, falls, value))
        alive -= falls
    return rows


before, after = [0.03, 0.03, 0.03], [0.09, 0.06, 0.04]
equal, instalments = [1000] * 3, [1000, 667, 333]
cases = [
    ("same as the 1,000 on the sheet", equal, 0.0),
    ("with instalments and 20% interest", instalments, 0.2),
]
for name, balances, interest in cases:
    a = [x[3] for x in loss(before, 0.6, balances, interest)]
    d = [x[3] for x in loss(after, 0.6, balances, interest)]
    print(name)
    print(f"  12 months, old risk:   {a[0]:6.1f}")
    print(f"  whole life, old risk:  {sum(a):6.1f}")
    print(f"  whole life, new risk:  {sum(d):6.1f}")
```

The first block repeats the sheet. The second brings in the real world: Lia pays instalments, and the balance falls from 1,000 to 667 and 333. The whole-life loss, with the new risk, drops from 107 to 64. The sheet was right in its reasoning and high in its number, because it assumed an unchanged balance and no interest.

::: teorema Moving to stage 2 never lowers the provision, if risk does not fall
With the same chances, losses and balances, $\text{ECL}_{\text{life}} \ge \text{ECL}_{12\text{m}}$. The difference is zero when the contract ends within 12 months.
:::

::: demonstracao
Every term in the sum is greater than or equal to zero, because chances, losses, balances and discount factors are not negative. The sum of all of them is therefore greater than or equal to the first. If $n = 1$, the sum has only the first term, and the two coincide.
:::

The second sentence has a practical use. For revolving cards and six-month working capital, moving from stage 1 to stage 2 hardly changes the sum, except through the risk. For a thirty-year home loan, the change of horizon can multiply the provision. The cliff grows with the term.

```svg alt="Pairs of bars: 1-year loan, 18 and 18; 3-year loan, 18 and 52; 10-year loan, 18 and 158" legenda="Provision for 1,000 reais. The gap between the bars is the jump that a change of stage causes with no change in risk."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">The same risk, different terms</text><text x="200" y="48" font-size="15" text-anchor="middle" fill="#a9b7c6">3% a year, 60% lost, balance unchanged</text><path d="M40 232H380" stroke="#64748b" stroke-width="2"/><rect x="62" y="215.4" width="34" height="16.6" rx="3" fill="#34d399"/><text x="79" y="208.44" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">18</text><rect x="102" y="215.4" width="34" height="16.6" rx="3" fill="#facc15"/><text x="119" y="208.44" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">18</text><text x="99" y="252" font-size="15" text-anchor="middle" fill="#e6edf3">1 year</text><rect x="174" y="215.4" width="34" height="16.6" rx="3" fill="#34d399"/><text x="191" y="208.44" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">18</text><rect x="214" y="183.8" width="34" height="48.2" rx="3" fill="#facc15"/><text x="231" y="176.79549599999996" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">52</text><text x="211" y="252" font-size="15" text-anchor="middle" fill="#e6edf3">3 years</text><rect x="286" y="215.4" width="34" height="16.6" rx="3" fill="#34d399"/><text x="303" y="208.44" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">18</text><rect x="326" y="87.1" width="34" height="144.9" rx="3" fill="#facc15"/><text x="343" y="80.05811804600029" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">158</text><text x="323" y="252" font-size="15" text-anchor="middle" fill="#e6edf3">10 years</text><text x="200" y="276" font-size="15" text-anchor="middle" fill="#34d399">green: 12 months</text><text x="200" y="296" font-size="15" text-anchor="middle" fill="#facc15">yellow: whole life</text></svg>
```

## The same Lia under three policies
Put side by side what Edna would record in each month, with the figures from the sheet.

| Expense for the month | January | February | March | May | Total |
|---|---|---|---|---|---|
| Only after the event | 0 | 0 | 0 | 700 | 700 |
| Three stages, waiting for arrears | 18 | 0 | 90 | 592 | 700 |
| Three stages, with the call heard | 18 | 90 | 0 | 592 | 700 |

All three add up to 700. The difference between the second and the third is one month, and looks tiny. But the table assumes that Lia will stop paying whatever happens. The value of knowing in February lies in changing the last column, and not in bringing the middle one forward.

If a payment break offered in time works, the row becomes 18 in January, 54 in February, with the chance at 12%, and then **income**: the provision comes back when she resumes payments and the risk falls. The reversal enters the results as a gain. Anyone who reads only the profit thinks the bank was lucky in August. It was informed in February.

A caution about the sum. The payment-break row describes a case that went well. In a group of customers like her, some stop paying in spite of the help, and their expense arrives later. The policy is judged by the average of the group, against a similar group that did not receive the offer.

## The change counts more than the level
Now for the point that confuses people most. Stage 2 asks whether risk has **increased since the loan was granted**, and not whether it is high.

::: exemplo Ana and Beto
Ana received her loan with a default chance of 0.5% a year. Today her chance is 2%. Beto received his at 6%, and is still at 6%. The figures are invented.

Ana is in stage 2: her risk has quadrupled. Beto is in stage 1: his is the same. The **less** risky customer gets the harsher sum.
:::

It looks unfair, and it has logic. Beto's rate was already worked out for 6%. Every month he pays interest that covers that risk, and nothing new has happened. Ana's rate was worked out for 0.5%. Her interest does not cover 2%, and the difference is an economic loss that arose after the contract. The standard compares today's risk with the risk at the start, over the whole expected term, and makes clear that the criterion is the change in the chance, and not in the amount of the loss [@cpc48].

The price of this logic is a heavy data requirement. The bank must keep the chance estimated **on the day the loan was granted**, with the model of the time, for the entire life of the contract. Anyone who did not keep it will have to rebuild it, and rebuilding is an estimate on top of an estimate. Edward Gaffney and Fergal McCann, of the Central Bank of Ireland, had to do exactly that for 90% of the country's mortgage market. They counted a significant increase when the current chance was over three times the original, when there were 31 to 90 days of arrears, or when the contract had been restructured [@gaffney2019, p. 2-3].

## Who decides what is "significant"?
The international standard gives no number. The Brazilian one gives triggers by arrears and a minimum list of what to consider: internal and external indicators, business conditions, restructuring of other debts, and arrears [@cmn4966]. The rest is up to the bank. Arno Botha and colleagues, in South Africa, call the definition inherently ambiguous and show what it hides. With real mortgage data, they built 27 different definitions, varying three choices: how many days overdue, how long the delay must persist, and how far ahead to predict. The most widely used method, comparing the current chance with an arbitrary limit, was worse as an early warning than their best alternative [@botha2025].

The result comes from one set of data and one country. The question it leaves serves anywhere: **how many of the people who stopped paying had been through stage 2 first, and with how many months of warning?** An alarm that goes off together with the fire is a doorbell.

## A table of moves does the sum for the whole portfolio
A bank does not work out Lia's chances on her own. It watches thousands of contracts and counts, each year, how many leave one stage and reach another. Suppose these yearly moves, which are invented:

| From \ To | Stage 1 | Stage 2 | Stage 3 |
|---|---|---|---|
| Stage 1 | 90% | 7% | 3% |
| Stage 2 | 20% | 62% | 18% |

Start with 1,000 contracts in stage 1. After a year, 30 are in stage 3. In the second, 27 more arrive from stage 1 and almost 13 from stage 2: 70 in total. In the third, 113. The chance of default over three years is 11.3%, and not 3 times 3%, which would give 9%.

The difference comes from those who passed through stage 2. A contract that is up to date today may get worse first and stop afterwards. A model that looks only at the direct move from 1 to 3 loses that path. This is also why the whole-life loss is not one year's loss multiplied by the term.

The table has a weakness that the figures hide: it was counted in years that have already gone. If 2027 is different, the moves change. Adjusting them to the expected economy is the part of the work where the standard asks most and the data help least. Robson Simões, in a dissertation at Fundação Getulio Vargas, related Brazilian household default to GDP, inflation, unemployment and interest rates, and pointed to GDP as the most significant factor [@simoes2022]. The period runs from January 2019 to January 2022: three years, with a pandemic in the middle and public support. That is too little to separate the effect of GDP from the effect of the support, and it is the sample size many banks have.

## How to know whether the prediction was right
A year has gone by. The model predicted that 30 in every 1,000 stage 1 contracts would stop paying, and 41 did. Was the model wrong?

If each contract had a fate of its own, the number of defaults would vary with a standard deviation of $\sqrt{1{,}000 \times 0.03 \times 0.97} \approx 5.4$. The chance of seeing more than 40 would be 3%. It would look like an error. But fates are linked by the economy, as [aula:bancocredito] shows. With the link used there, of 0.15, ninety per cent of years fall between 3 and 89 defaults. The 41 proves nothing.

| Assumption | Range for 90% of years | Is 41 surprising? |
|---|---|---|
| Separate fates | 21 to 39 | Yes |
| Weak link, of 0.05 | 11 to 60 | No |
| Link of 0.15 | 3 to 89 | No |

This brings bad news for whoever validates models. **A single year hardly ever fails a prediction.** Anyone who wants to defend a bad model always has the economy to blame. So does anyone who wants to condemn a good one.

The way out is to test other things. The **order**: were the contracts the model called worst really the ones that stopped most? Order depends little on the year. The **side of the error**: over eight quarters, was the prediction below what happened in seven? If the model were neutral, landing on that side seven or eight times out of eight would be rare, with a chance of 3.5%. And the **surprise by group**: did the 11 extra defaults come scattered, or from a single town? Scattered suggests the economy. Concentrated suggests a badly made group.

## The way back has a rule of its own
The staircase also goes down, and more slowly. A person does not leave stage 3 because they paid one instalment. Resolução 4.966 requires four conditions: nothing overdue; payments on time for long enough to show improvement; other obligations met; and evidence that the rest will be paid without turning to the collateral [@cmn4966]. Whoever leaves stage 3 enters stage 2, and returns to stage 1 only if risk falls to its starting level.

The asymmetry is deliberate. If going in and coming out were alike, a well-timed restructuring would clean the balance sheet on the last day of the quarter. The cost falls on those who have really recovered and stay marked for months. The rule does not say how many: the bank sets the number and documents it. Tobias ought to be able to answer Lia when she asks "what do I have to do for this to end?".

## The sheet that can redo any month
The last question in the first pass asked for the data behind a provisioning engine. Here is the smallest version of one row, for one contract on one date. The fields are this lesson's proposal.

| Field | Lia's example | Without it, what cannot be answered |
|---|---|---|
| Reference date and calculation date | 31 March, worked out on 2 April | What was known that day? |
| Single customer | 0412 | Did her other contracts change? |
| Chance when granted, with version | 3%, model 7 | Risk went up compared with what? |
| Current chance, by year | 9%, 6%, 4%, model 9 | Where does the 108 come from? |
| Reason for the stage | loss of customer, 10 February | Was it arrears or information? |
| Share lost and origin | 60%, group G4 | Was collateral included? |
| Scenarios and weights | 30, 50, 20 | Did the average count the bad one? |
| Manual adjustment, author and expiry | none | Who touched it, and until when does it apply? |

There is a single quality test: delete the result, run it again with the stored data, and compare. If it does not give 108, March's provision is a memory, and not a calculation. The link between this and capital and risk aggregation is in [aula:capitalarq].

# linhas
## Resolução 4.966 read in the order in which Lia went through it
The text below was read on 28 December 2026, already with the amendments of Resolução CMN 5.346, of November. The articles follow the path of the contract, and not the order of the rule [@cmn4966].

**Before anything else, the provision is born with the loan (article 46).** It is created at initial recognition, as an expense. The most profitable day for the sales team, the day the loan is granted, begins with a negative entry.

**January: stage 1 (articles 37 and 47).** This is for contracts that are not problem assets and whose risk has not increased significantly. The provision uses the chance of becoming a problem asset within 12 months, or within the term of the contract if that is shorter.

**February: the call (articles 38 and 39).** Article 38 requires the bank to consider changes in business conditions, current **or expected**, that could reduce the ability to pay. Article 39 requires the stage to be reviewed whenever new facts indicate a significant change. Lia losing her largest customer fits both. The note in Tobias's drawer left the bank short of its own rules, twenty days before the arrears gave it away.

**March: 45 days (article 38, paragraphs 7 to 9).** After 30 days overdue, the increase in risk is presumed, whatever else is true. With consistent, verifiable evidence, the bank may use up to 60. If it notices that risk rises before 30, it must use fewer. The door opens both ways.

**May: 95 days (articles 3 and 47).** The loan is a problem asset, and the provision treats default as certain. The chance goes to 100%, and what remains is to estimate the recovery, with the costs and time of collection (article 40).

**Afterwards: the write-off (article 49).** When recovering the amount is no longer likely, the loan leaves the balance sheet and stays under control for at least five years. The effect of this on the non-performing ratio is in [aula:bancocredito].

## The customer-wide rule has an exception the size of retail lending
Rita's challenge applies paragraph 5 of article 37: if one contract goes to stage 3, all of that person's contracts go with it, in the accounts for the same month. Paragraph 6 opens a narrow exception, for contracts that carry much lower risk by their nature or purpose.

There is another door, a good deal wider, six articles later. Article 42 allows retail loans that are managed in bulk to be treated together, in **homogeneous risk groups**. And article 43 says that the customer-wide rule of article 37 **does not apply** to those groups [@cmn4966]. Cards and personal loans are the classic example of retail. So can Rita be left with a provision of 158 reais, and not 840?

She can be left with something between the two. The same article 42 requires the group to take into account the risk and the stage of the person's other contracts. A bank that puts Rita in the group of those who are up to date **and** have a card 95 days overdue, and measures how many in that group stop paying, reaches a chance far above 3%. If 40 in every 100 people like that stop paying the second contract, its provision will be $1{,}000 \times 40\% \times 60\% = 240$ reais, and the total 380. The 40% is invented.

The three answers show that the information is the same and the route changes. Whoever takes the entire person to stage 3 uses a rule. Whoever works by group uses an estimate, and must prove that the group is homogeneous. Only one exit is closed: ignoring the card. For all three, the system has to know that both contracts are Rita's.

The Basel Committee makes the same division. For companies, a problem on one contract counts for the customer as a whole. For retail, it may count for the contract alone, provided the state of the others is considered [@bcbs2017, p. 6-7].

## The Brazilian floor came from the tax code
Resolução BCB 352 sets minimum provisions for loans more than 90 days overdue, in five portfolios. C1, backed by property, starts at 5.5% and rises 4.5 points a month. C5, unsecured personal lending, starts at 50% and rises 3.4 points [@bcb352]. Where did such precise numbers come from?

The proposal behind the rule tells us. Law 14,467, of 2022, set how much of a credit loss a bank may deduct from taxable profit: a factor "A" on entering default and a factor "B" for each month. The Central Bank adopted levels that converge with those in the law, to bring the accounts closer to the tax return and reduce the gap that creates tax credits on banks' balance sheets [@bcb2023; @lei14467]. The figures in the law are those in the annex: 0.055 and 0.045 for the first portfolio, 0.50 and 0.034 for the fifth.

```svg alt="Three lines of minimum provision by months in default: the 1999 one reaches 100 per cent in month 3; personal loans go from 50 to 100 in month 15; property-backed from 5.5 to 100 in month 21" legenda="Minimum provision, as % of the debt, under the rules cited in the text. The 1999 rule is simplified to months."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">The floor climbs more slowly than the old one</text><path d="M52 44V206H384" fill="none" stroke="#64748b" stroke-width="2"/><path d="M52.0 128.5L67.2 123.2L82.4 118.0L97.6 112.7L112.8 107.4L128.0 102.1L143.2 96.9L158.4 91.6L173.6 86.3L188.8 81.1L204.0 75.8L219.2 70.5L234.4 65.3L249.6 60.0L264.8 54.7L280.0 51.0L295.2 51.0L310.4 51.0L325.6 51.0L340.8 51.0L356.0 51.0L371.2 51.0" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><path d="M52.0 197.5L67.2 190.5L82.4 183.5L97.6 176.6L112.8 169.6L128.0 162.6L143.2 155.6L158.4 148.7L173.6 141.7L188.8 134.7L204.0 127.7L219.2 120.8L234.4 113.8L249.6 106.8L264.8 99.8L280.0 92.8L295.2 85.9L310.4 78.9L325.6 71.9L340.8 64.9L356.0 58.0L371.2 51.0" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-dasharray="9 5"/><path d="M52.0 159.5L67.2 128.5L82.4 97.5L97.6 51.0L371.2 51.0" fill="none" stroke="#a9b7c6" stroke-width="3.5" stroke-dasharray="3 5"/><text x="46" y="56.0" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="46" y="133.5" font-size="15" text-anchor="end" fill="#fb8b8b">50%</text><text x="130" y="42.0" font-size="15" text-anchor="start" fill="#a9b7c6">1999 rule</text><text x="112" y="130.05" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">personal</text><text x="228" y="171.9" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">property-backed</text><text x="52" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="280.0" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="371.2" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">21</text><text x="200" y="248" font-size="15" text-anchor="middle" fill="#e6edf3">months since passing 90 days</text></svg>
```

That changes what can be concluded from the floor. It is a prudential minimum with a fiscal calibration. The text of the rule repeats that the bank remains responsible for covering the **whole** expected loss, even above the floor. A bank that provisions exactly the floor in every band is saying that its losses coincide, month by month, with a tax table. That is possible, and deserves a question.

The Central Bank noticed another effect: compared with the 1999 rule, the provision on a loan already in default now rises more slowly. Before, it reached 100% three months after entering default. Now, in C5, it may take fifteen, and in C1, twenty-one [@rpm2025, p. 64]. The new system is faster before 90 days and slower afterwards.

## Smaller banks use another yardstick
The three stages do not apply to everyone. Institutions in segments S4 and S5, the smallest, must use a **simplified method**, unless the Central Bank authorises the full one. It has no stages: the percentages in annex I are joined by an additional provision by band of arrears, which starts at 1.9% for personal loans that are up to date and reaches 38% between 61 and 90 days [@bcb352]. Cooperatives tied to larger systems have a rule of their own.

Anyone designing software for this market needs to ask which segment before drawing the engine. And anyone comparing banks needs to know that a "jump in provisions" may mean a change of yardstick, and not a deterioration in customers.

## Eleven principles, and what each desk does with them
The accounting standard says what to work out. In 2015 the Basel Committee published eleven principles on **how a bank should organise itself** to work it out well [@bcbs2015, p. 1]. Translated for the desks at Alameda, the ones that matter most are these.

| Principle | Who answers | The question it asks |
|---|---|---|
| Responsibility of the board | Directors | Can you explain the number without reading it? |
| Documented method | Nadir, risk | Would someone else reach the same amount? |
| Groups with similar risk | Nadir, risk | What do these contracts have in common? |
| Validation of the model | Someone who did not build it | When it is wrong, on which side? |
| Experienced judgement | Committee | What do you know that the model does not? |
| Common data for risk and accounts | Technology | Is the risk figure the same as the accounting one? |
| Transparency | Edna, accounting | Does the reader understand what changed? |

The sixth creates the most technology projects. If the risk team uses one database to decide on loans and accounting uses another to set provisions, one day the two will disagree about the same customer, and the supervisor will ask which is right. The Brazilian rule adds a useful separation: chance and recovery must be estimated **one at a time**, as percentages, and not as a single loss figure [@bcb352]. With both in view, you can see whether one error was offset by another.

## The limit nobody used also has a provision
Rita has a card with a limit of 5,000 reais and uses 200. How much can the bank lose? The rule requires it to count also what she **has not spent yet**: the base of the sum includes the present value of the estimated use of credit commitments. For contracts in stage 1, the estimate looks at 12 months. For the others, at the expected term [@cmn4966].

Suppose that customers like her, by the time they stop paying, have used half of the free limit. The exposure is $200 + 50\% \times 4{,}800 = 2{,}600$. With a 3% chance and a 60% loss, the provision is 46.80 reais, and not 3.60. The figures are invented. Thirteen times more, for money she may never touch.

The sum explains a behaviour that puzzles customers: the bank that cuts the limit of people who do not use it. An idle limit costs provision and capital. It also explains a project risk. The card system usually keeps the balance, and the limit lives in another database, sometimes in another company. If the load of limits fails one night, the provision falls, the results improve, and nobody complains about good news. A control that fires only for bad numbers lets that error through.

## Davi's contract and the rate that erases the loss
Davi restructured with a discount, and the first pass took him to stage 3. The other half is missing: at what amount does the new contract enter the balance sheet? Article 22 answers: at the present value of the agreed payments, discounted at the **original** rate [@cmn4966].

::: exemplo The same promise, two rates
Davi owed 1,000 reais at 40% a year. The bank agreed to receive 1,050 in one payment, a year from now. The figures are invented.

At the original rate: $1{,}050 / 1.40 = 750$. The bank recognises a loss of 250 today.

At the renegotiated rate, of 5%: $1{,}050 / 1.05 = 1{,}000$. A loss of zero.
:::

The two sums use the same promise and the same person. The second does not show the concession, because it measures the discount with the ruler that the discount itself created. And the second is **allowed for now**. Article 71-A permitted the renegotiated rate until the end of 2026. Resolução CMN 5.346, of 19 November 2026, extended the period to 31 December 2027. Anyone using the option must have, by 30 June 2027, a plan approved by the board for giving it up [@cmn4966].

The period has a practical reason, because recalculating millions of contracts at the original rate takes data that many systems have lost. While it lasts, the question for any Brazilian balance sheet is: "do you use the original or the renegotiated rate in restructurings, and what would the difference be?".

## Day one makes a loss, even when the deal is fair
Now a theoretical criticism, with the sum. In [aula:bancocredito] we saw the break-even rate. For a cost of 12%, a chance of 3% and a loss of 60%, it is 14.2%. A loan of 1,000 at that rate is fair: the extra interest pays, on average, for the defaults. It is worth 1,000.

On the same day, the standard requires an expected loss of 18 to be recorded, before discounting. The balance sheet now says 982. The bank did a fair deal and began with a loss. The 18 were already in the price, and are now in the provision as well. The loss was counted twice on day one, and will be given back over the life of the contract as the higher interest comes in.

::: debate Is counting the loss on day one prudence or a mistake?
**It is a mistake:** two equal banks, one growing and one not, will show different results although neither did a worse deal. The growing one looks less profitable than it is. The accounts punish new lending, and punish riskier lending more, even at the right price.

**It is prudence:** the promise of future interest is uncertain, and the chance of default already exists. A bank that grows fast with risky loans is exactly the one you want to slow down. And judging whether the price was right is hard: euphoric banks also believe they charged enough.

**Where each one is right:** the criticism is correct for a contract at a fair price. The defence is correct for a system in which prices err in the same direction in every bank at the same time. Stage 1, with its 12 months, is a settlement between the two positions: part of it is counted. The American standard chose to count the whole life, and the day-one error becomes larger.
:::

How far that settlement goes has a consequence measured in a model. Jorge Abad, Daisuke Ikeda and Javier Suarez simulated a European bank that decides how much to lend under each rule. Compared with incurred loss, average lending falls by 0.9% under IFRS 9 and by 13.5% under the American rule [@abad2025, p. 4]. It is a calibrated model, and not an observation. The difference in size between the two numbers comes almost entirely from the decision about day one.

## What is a call in February worth?
Go back to the decision about Lia's call. Theory lets you put a price on it. Recognising in February costs 90 reais of expense a month earlier. What is gained?

Suppose that, by knowing early, the bank offers a three-month payment break, and that this reduces the total chance of default from 18% to 12%. The expected loss falls from 108 to 72: 36 reais per customer. If the call costs 5 reais of Tobias's time and 10 of analysis, it is worth it even if only half the offers work. The figures are invented, and the reasoning is the value of information: a piece of data is worth what it changes in the decision.

The reverse also follows from the sum. If the bank receives the news, changes the stage and **does nothing different** with the customer, the information is worth zero to Lia and costs 90 in the quarter. That is why many branches keep papers in drawers. The person who tells the truth delivers a cost, and whoever would collect the gain is another department, in another month.

# quebre
## Half the defaults were still in stage 1 six months before
Davi's case showed a rule that looked at the wrong field. The next study shows the same defect on a continental scale.

Markus Behn and Cyril Couaillier, of the European Central Bank, used the European register of company loans, with about 62 million observations between 2018 and 2022. Some banks used IFRS 9, and others the old national rules. Many companies had loans at both kinds of bank. That makes it possible to compare the provision that two banks make **for the same company, in the same quarter** [@behn2023, p. 11-19].

The new standard made a difference: provisions 0.34 of a percentage point higher for the same company. And then came the surprise. Looking at the companies that ended up defaulting:

- two quarters before default, about 50% of the loans were still in stage 1;
- one quarter before, about 35%;
- those in stage 1 on the eve carried a provision of 1.9%; those in stage 2, 9.2%.

The bulk of the provision went on appearing on the day of default, almost as under the old rule. Stage 2, designed to be the middle step, was empty for many of those who most needed it.

```svg alt="Two bars: six months before default, about 50 per cent in stage 1; three months before, about 35 per cent. Provision of 1.9 per cent in stage 1 and 9.2 in stage 2" legenda="Loans to euro area companies, 2018 to 2022, approximate values from the study by Behn and Couaillier."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Where the loans that defaulted had been</text><text x="20" y="62" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">6 months before</text><rect x="20" y="70" width="180.0" height="34" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="200.0" y="70" width="180.0" height="34" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="110.0" y="92" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">50% stage 1</text><text x="290.0" y="92" font-size="15" text-anchor="middle" fill="#facc15">already out of it</text><text x="20" y="136" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">3 months before</text><rect x="20" y="144" width="126.0" height="34" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="146.0" y="144" width="234.0" height="34" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="83.0" y="166" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">35% stage 1</text><text x="263.0" y="166" font-size="15" text-anchor="middle" fill="#facc15">already out of it</text><text x="200" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">provision on the eve of default</text><text x="110" y="232" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">stage 1: 1.9%</text><text x="290" y="232" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">stage 2: 9.2%</text></svg>
```

Zoltán Novotny-Farkas had written in 2016, before the standard applied, that bank managers might be tempted to **delay** the move to stage 2 to avoid the jump, and that losses would once again be recognised too little and too late [@novotny2016, p. 26-27]. The 2023 data are compatible with the warning. They are also compatible with an explanation without malice: predicting a company's default six months ahead is hard. The two authors leave both readings open and show a fact that leans towards the first.

## Part of the jump is arithmetic, and no model removes it
Before condemning the models, do a sum that the debate usually skips. Imagine a **perfect** model: the chance it gives each group is exactly the one that comes true. How much of the loss would already be provisioned on the eve of default?

::: teorema The limit of the warning
If a group has a default chance $p$ over the horizon of the provision and a share lost $\lambda$, a perfect model holds, for each member who ends up defaulting, a provision of $p\lambda$ before and $\lambda$ afterwards. The part brought forward is $p$.
:::

::: demonstracao
Before default, the model does not tell who will stop from who will not: if it did, they would be two groups. Everyone receives the same provision per real, $p\lambda$. On default the chance goes to 1 and the provision to $\lambda$. The ratio between the two is $p$.
:::

Lia had 108 reais before and 700 afterwards, with losses of 60% and 70%. Even with the best analysis in the world, more than four fifths of the expense would arrive in May. Looking only at those who defaulted and complaining that the provision was low is looking at the winning ticket and complaining about the price of the raffle.

The theorem changes how the European study is read, and this reading is the lesson's. The jump on the day of default is not, by itself, a sign of failure. The signs of failure are in two other numbers: the half that did not pass through stage 2, because there the model did not separate those who were worse off, and the difference in provision between two banks for the **same** company, because there the true chance is only one.

The right measure is of the group. Of every 100 reais provisioned for stage 2, how many were used? If the average chance was 18% and 18 in every 100 stopped, the model was right, although it was wrong 100 times: 82 people had too much provision and 18 had too little.

## Those with less headroom admit less loss
Here is the fact. Banks with less capital headroom provision **less**, for the same company and in the same quarter. One standard deviation less of headroom, about 5.3 points, goes with 0.41 of a point less provision. After a default, banks with more headroom raise provisions about 4 points more than the others, and the difference appears above all in those using IFRS 9 [@behn2023, p. 16 and 21].

The authors call the strategy provisioning as much as you can afford. The mechanism is human. A provision reduces profit, profit feeds capital, and capital has a legal minimum. Whoever is close to the minimum has the strongest motive to be optimistic and the least right to be. There are two ways to hide it: leave the contract in stage 1, or take it to stage 2 with a small loss. The study found both.

The final version of the work came out in a journal in 2026, with a title that sums up the finding: weak capital, weak provisions. We read the working paper of January 2023, and the numbers may have changed.

::: limite What this study does not let you say
These are loans to companies, and not to people. The period includes the pandemic, with public guarantees and postponed instalments, which disturb any thermometer. And banks that use IFRS 9 are larger than the others. The authors repeated the sums with matched samples and without the critical quarters, and the general picture held.
:::

## The manual adjustment is where profit talks to loss
Models know nothing of pandemics, war or floods. The standard lets a bank add an **adjustment** to the model's result, provided it has grounds. In Europe, those adjustments account for about a quarter of the provision on loans that are up to date or in stage 2. They were expected to shrink after the pandemic, and did not [@ecb2024, p. 4].

The European supervisor ran an elegant test with data from 51 banks. It separated the provision that came out of the model from the part that came from the adjustment, and compared each with profit before provisions. The model's part had no relation to profit. The adjustment's part did: in banks with more profit, more adjustment [@ecb2024, p. 6-7]. If the adjustment measured only risk, why would it know how much the bank had earned?

The document does not condemn adjustments. It says that ignoring a new risk is the worst option, and that forcing it into a model with no data is worse than adjusting from outside. What it demands is method, and it points to a common contradiction: banks that consider a risk serious enough to raise the provision and move no contract to stage 2 because of it [@ecb2024, p. 14]. In plain English: "we are worried about seamstresses, and no seamstress in particular worries us".

Three questions separate the honest adjustment from the one that manages results, and they are this lesson's suggestion. Did whoever proposed it know the quarter's profit? Does the adjustment have an end date and a condition for leaving? Has it ever been used to lower the provision, or only to raise it?

## Does the new rule cushion the crisis or push it?
If the provision looks ahead, it rises when the news gets worse, and that happens at the very time when the bank needs to lend. This is the charge of **procyclicality**: the rule would speed up the fall. The studies disagree, and the disagreement teaches.

| Study | How it was done | Result |
|---|---|---|
| Krüger, Rösch and Scheule (2018) | Applied the rules to American bonds from 1991 to 2013 | The new rules reduce capital, and more so in recessions [@kruger2018] |
| Buesa, Población and Tarancón (2019) | Italian mortgages from 2006 to 2018 | IFRS 9 moves less with the cycle than the old rule, and more than the American one [@buesa2019] |
| Gaffney and McCann (2019) | Irish mortgages, with the rule applied backwards | Stage 2 would go from 5% to 50% between 2008 and 2012 [@gaffney2019, p. 22] |
| Abad, Ikeda and Suarez (2025) | Model of a bank that reacts | The gap in lending between expansion and crisis goes from 6.9% to 7.4% [@abad2025, p. 4] |

Part of the disagreement is about definition. Buesa and co-authors measure how closely the expense follows defaults. Krüger and co-authors measure what is left of capital. Abad and co-authors let the bank **change its behaviour**, and the others keep it still. Part is about the rule: the American one recognises everything at the start, so the expense grows when lending grows, in good years. In Abad's model, however, it is the one that widens the cycle most, because it makes new lending more expensive at the moment of crisis.

And there was a real test. The American rule began in January 2020, three months before the pandemic. Banks that adopted it raised provisions by 76% in the first half of the year, against 32% for those still using the old one. The Federal Reserve note found limited evidence that this reduced lending [@loudis2021]. That was no ordinary half-year: the government covered much of the lost income and relaxed the capital rule. The test took place, and with a safety net.

The Basel Committee, according to Abad and co-authors, considered in 2021 that it was too early for a verdict [@abad2025, p. 3]. This lesson's reading is that the question "is it procyclical?" is badly put. The answer depends on how much capital the bank has to spare on the day the news gets worse. With headroom, an early provision is a warning. Without it, it is a push.

## In Brazil, the studies measure similar things and conclude different ones
The larger Brazilian banks have published accounts under IFRS for years, and that produced research before Resolução 4.966 applied.

Flávio Rocha, at Fundação Getulio Vargas, examined 26 publications from 2018, by 14 international and 6 Brazilian banks. In Brazil, the move to expected loss raised provisions by 15% on average, and the resulting level was equivalent to that of the local rule [@rocha2020]. Ana Criscuolo, at the University of São Paulo, compared Brazilian, European and Asian institutions. After the change, the international provision of Brazilian banks was **above** the local one [@criscuolo2022]. Dantas and colleagues, with 41 banks and twelve years, found the same direction and no statistical significance [@dantas2023].

"Equivalent", "above" and "above, but you cannot be sure" describe almost the same number with different samples. With six banks, a large difference may not show. With 41, dominated in value by five, the plain average tells one story and the weighted one another. Of all three we read the abstracts, which do not allow a decision.

Manuela Boscia's dissertation, at the University of Brasília, brings the European counterpart. With 99 banks from 18 countries, between 2015 and 2019, adoption reduced capital buffers by a statistically significant amount, and banks using the standardised approach to risk felt it more and for longer [@boscia2021]. The author's reading is that provisions had been lacking before. A bank that loses headroom by recognising the truth did not become weaker that day. It found out that it already was.

The first Brazilian test of the new rule, with banks in 2025 and 2026, is still being written. In the official picture of October 2026, the provisions held in the system came to 0.98 of the loss estimated by the Central Bank, and ranged from 0.85 in a group of smaller private banks to 1.15 in digital institutions, which carry the riskiest products [@ref2026, p. 34].

## A homogeneous group can be a neighbourhood
To handle contracts in bulk, the rule requires groups with similar characteristics and mentions, among the possible aspects, economic sector and **geographical location** [@cmn4966]. Technically that makes sense: a town that depends on one factory shares a risk. The effect deserves care.

Suppose Nadir groups the seamstresses of one neighbourhood on the edge of the city. The group's chance is higher, the provision rises, credit for the neighbourhood becomes more expensive, and the next seamstress pays for neighbours she has never met. Nobody wrote "do not lend there". The map came out of the statistics. The history of credit has a chapter on refusing entire neighbourhoods, told in [aula:bancocredito], and the road back to it can be travelled with good intentions and an automatic grouping.

There is also the opposite technical error. The rule requires each group to have enough contracts to measure and forbids too much concentration. If the group is large and mixed, the risk of some is diluted in the others, and the higher chance of one neighbourhood that was hit vanishes into the average of the state. The European supervisor criticises exactly that erasure when it speaks of new risks [@ecb2024, p. 11].

Two tests fit into an afternoon. Replace the variable "neighbourhood" with income and type of work: if the prediction hardly gets worse, the neighbourhood was not needed. And list the groups whose provision rose most, with the question: "who lives here?".

## When the flood comes, the rule asks for an exception
In May 2024, the state of Rio Grande do Sul was under water. Banks postponed instalments for shops and families that had lost everything. Under the rule due to start in January, any restructuring because the customer got worse is a sign of a problem asset. The result: helping would take the contract to stage 3 and multiply the provision. The rule punished the bank that helped.

The National Monetary Council opened an exception. Restructurings made between 1 May and 31 December 2024, because of the climate events in the state, do not count as a sign. It left out contracts that were already problem assets and those of people who could not pay even on the new terms. The bank must keep the analysis for five years [@cmn4966].

The exception is sensible, and has the same form as India's permission of 2008, told in [aula:bancocredito]: ease the classification so as not to punish those who help. There, the permission lasted for years and became a shelter for insolvent companies. Here, the text has an end date, a place, a reason, exclusions and evidence. Those are five locks that turn an exception into a temporary rule. Whether they worked, only data from 2025 onwards will tell, and we found no published assessment in this search.

The episode shows a limit of the three-stage model. It supposes that a loan getting worse is information about the person. In a disaster, it is information about the rain.

## Not every serious risk fits in three years of data
The heat that changes the harvest, the flood, and the law that makes carbon expensive have something in common: they are not in the records. The European supervisor went back to the same banks a year later and saw the share that considered climate risk in provisions go from 16% to 55%. A third still considered nothing [@ecb2024, p. 11 and 20].

The number measures how many banks do **some** sum, and not whether the sum is any good. Here the theory of expected loss reaches its limit. An expected loss is an average over possible futures with known chances. For the climate of 2045, nobody has the chances. A one-year farm loan can be provisioned. Twenty years of finance for a warehouse, in an area that floods, puts a measured number and a guess into the same total.

The honest way out is to separate the two in the minutes. "Thirty million come from the model. Twelve come from a flood scenario that we chose, with this source and this assumed chance." Anyone who disagrees will know what they are disagreeing with.

## Who pays the bill for prudence
The review of the international standard, completed in 2024, declared that it is working as intended. In the list of findings from the academic research it examined, three go against that tone: more room to manage earnings, higher audit fees, and some evidence of **less lending to small and medium-sized companies** [@iasb2024, p. 21].

The third deserves a face. A large company has audited accounts, an analyst and a rating. A change in its risk is noticed and measured. Lia has a sewing machine and a notebook. The model puts her in a group, and the group carries the uncertainty of all seamstresses. If a whole-life provision makes credit more expensive for people who are hard to measure, it becomes more expensive for those with less paperwork, and not necessarily more risk.

There is a second cost, which this lesson points out without having found a study that measures it. If telling the bank leads to stage 2, and stage 2 leads to a cut in the limit, Lia's best strategy is **not to ring**. The rule that rewards early information may teach the customer to hide it. The way out depends on a promise the bank can keep: whoever warns early gets a proposal, and not a cut. The provision rises all the same. What changes is what happens in the next phone call.

# agora
## Exercises, from the step to the committee

::: exercicio 1. Which stage, and why?
Classify and give the reason: (a) a new contract, with no arrears; (b) 35 days overdue, through a direct debit error, already corrected; (c) up to date, but the company asked for court-supervised reorganisation yesterday; (d) left stage 3 last week; (e) up to date, with a default chance that went from 1% to 5%.
:::

::: solucao
(a) Stage 1. (b) Stage 2, by the 30-day presumption. The international standard mentions administrative oversight as an example in which the presumption can be set aside, with evidence; the Brazilian one accepts up to 60 days, also with consistent evidence. If the arrears have been paid, the monthly review settles the case. (c) Stage 3: the request for reorganisation is a sign of a problem asset, with no need for arrears. (d) Stage 2. (e) Stage 2: the risk is five times what it was when the loan was granted.
:::

::: exercicio 2. The size of the cliff
Two contracts of 1,000 reais have a chance of 2% a year and a loss of 50%, with an unchanged balance and no discounting. One lasts 1 year, and the other 5. Both move to stage 2 for a reason that does not alter the chance. How much does each provision change?
:::

::: solucao
For the 1-year contract, nothing: 10 reais before and after. For the 5-year one, the accumulated chance is $1 - 0.98^5 = 9.61\%$, and the provision goes from 10 to 48 reais. The same stamp multiplies one almost by five and does not touch the other.

The lesson for design: a report that shows only "contracts in stage 2" adds up things that cannot be compared. Show the remaining term as well.
:::

::: exercicio 3. The rate that hides
A shop owed 50,000 reais at 30% a year. The bank accepts 54,000 in one year. Work out the loss recognised today at the original rate and at the renegotiated one. Until when is the second sum allowed in Brazil, and what must the bank have?
:::

::: solucao
At the original rate: $54{,}000 / 1.30 = 41{,}538$; a loss of 8,462. The renegotiated rate is $54{,}000/50{,}000 - 1 = 8\%$, and the present value is 50,000: a loss of zero.

Resolução CMN 5.346, of 2026, allows the second until 31 December 2027. A bank that uses it needs, by 30 June 2027, a plan for adopting the original method, submitted to internal audit and approved by the board or the executive management. Anyone reading the accounts should ask which of the two was used.
:::

::: exercicio 4. Proof
Show that, if the yearly chance $h$ is constant, the balance too, and there is no discounting, the whole-life loss grows with the term $n$ more and more slowly and never exceeds $\lambda E$. What does this say about a thirty-year loan?
:::

::: solucao
The accumulated chance is $1 - (1-h)^n$, because the terms $S_{k-1}h = (1-h)^{k-1}h$ form a geometric sum. The loss is $\lambda E\,[1-(1-h)^n]$. The increase in year $n$ is $\lambda E\, h (1-h)^{n-1}$: positive and smaller each time. As $n$ grows, $(1-h)^n \to 0$, and the loss approaches $\lambda E$ without passing it. $\blacksquare$

With $h = 2\%$, thirty years give a 45% accumulated chance. The result looks absurd for a home loan, and points to the assumptions that do not hold: the chance is not constant, the balance falls, and the collateral makes $\lambda$ shrink. The three effects work together to keep the actual loss far below.
:::

::: exercicio 5. The quarter's adjustment
Alameda's model asks for a provision of 420 million. The committee adds 60 "for uncertainty". The next quarter profit falls, the model asks for 450, and the committee removes the 60 "because uncertainty has diminished". Unemployment rose in the period. Write three questions for the minutes and say what each answer would change.
:::

::: solucao
"What uncertainty was it, in which portfolio, and which number measures it?" If the answer is "general", the adjustment never had an object and cannot be assessed. "What condition, written when it was created, allowed it to be removed?" If there was none, the removal is a new decision and needs a defence of its own. "What was the forecast profit before and after the removal?" If the 60 bring the result close to the target, the coincidence should be in the minutes.

No answer proves bad faith. All three force a separation between loss and profit, which is what the European supervisor found mixed together.
:::

::: exercicio 6. Seven times on the same side
In eight quarters, Alameda's provision was below the loss that came later in seven. The risk team says that "the economy surprised us". (a) If the model were neutral and the quarters independent, what would be the chance of seven or eight errors on the low side? (b) Are the quarters independent? (c) What do you ask for?
:::

::: solucao
(a) $(8 + 1)/2^8 = 9/256 = 3.5\%$. (b) No. A crisis lasts several quarters, and a single shock can produce four errors in a row. The true chance is higher than 3.5%, and we do not know by how much. (c) Ask for the same count in a period without a crisis and in another portfolio. Ask too for the economic forecast used in each quarter: if it was optimistic seven times, the bias lives there, and not in the credit model.

The weak answer uses the 3.5% as proof. The good one uses it as a reason to investigate.
:::

## A qualifying case: the stage 2 that shrank
::: exercicio 7. Thursday's committee
You advise the risk committee of Banco Alameda, which is fictional. The figures are invented. The papers say:

- Stage 2 fell from 11% to 7% of the portfolio in two quarters.
- Management proposes to announce a "structural improvement in credit quality".
- In the same period, the criterion for significant increase changed: the current chance must now exceed three times the original, and no longer two.
- Of the contracts that defaulted in the last quarter, 52% were in stage 1 three months earlier. A year ago, it was 38%.
- The inflow into more than 90 days overdue rose by 9%.
- Capital headroom is 0.6 of a point above the minimum the board accepts.
- Payment of the annual bonus depends on this quarter's profit.
- The risk team maintains that the old criterion "raised too many false alarms": 80% of those who went to stage 2 came back without defaulting.

In two pages, cover: (1) what explains the fall; (2) whether the new criterion is defensible; (3) how much too low the provision may be, and how to estimate it; (4) what to recommend; (5) what to tell the market.
:::

::: solucao A defensible answer, with comments
**(1) The fall.** The criterion became stricter, and stage 2 shrank by definition. The two thermometers that do not depend on the criterion got worse: the inflow at 90 days and the share of defaults that came without warning. The hypothesis of improvement has no support in the data.

**(2) The criterion.** The false-alarm argument is serious. With 80% coming back, the bank provisions the whole life of many people who will pay. Yet "coming back" does not prove that the alarm was false: the person may have been at risk and escaped, perhaps with the bank's own help. The switch reduced false alarms and increased defaults without warning, from 38% to 52%. It is a choice between two errors, and someone has to say how much each one costs. The larger problem is the timing: a new criterion, with thin headroom and a bonus at stake, calls for stronger proof than usual.

**(3) The estimate.** Run the old criterion on today's data. The difference between the two provisions is the effect of the switch. Suppose a portfolio of 60 billion, 4 points less in stage 2, and an average provision of 9% in stage 2 against 1.2% in stage 1: $60 \times 4\% \times 7.8\% \approx 0.19$ billion, or 187 million. It is a ceiling, because part of the fall may be genuine.

**(4) Recommendation.** Announce no improvement. Keep the old criterion in the accounts until someone outside the department validates the new one, with at least a year of data. Report both versions to the board. Put this quarter's bonus out of the provision's reach, for example by measuring it under the old criterion. **Price:** a larger provision now and a difficult conversation about capital. **Review:** in two quarters, or earlier, if defaults without warning go above 55%.

**(5) To the market.** "We have changed the criterion for an increase in risk. Under the previous criterion, stage 2 would be about so many per cent." It is the sentence management least wants to write, and the one that protects whoever signs it.

**Another answer also stands up:** adopt the new criterion now, with a manual adjustment equal to the difference, which disappears as validation progresses. It keeps the provision and accepts the model. It is more elegant and more fragile, because adjustments have a habit of shrinking in bad quarters.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Cause of the fall | Accepts the improvement | Points to the criterion | Uses the two independent thermometers |
| New criterion | "It is wrong" | Sees the two kinds of error | Discusses what "coming back" proves and the timing |
| Estimate | Does none | Does a sum | Declares assumptions and says it is a ceiling |
| Incentives | Does not see them | Mentions bonus or capital | Redesigns the bonus |
| Communication | Silence | "We changed the criterion" | Gives the number under the old criterion |

## A research project that fits in a term
**Question.** In Brazilian banks, how much of stage 2 comes from arrears, and how much from information that arrived before the arrears?

**Method.** A study of the notes to the accounts for 2025 and 2026 of twelve to twenty banks. For each, record the declared criterion, the part of stage 2 less than 30 days overdue, and the share of defaults that passed through it. Interview six to eight people in risk and branches about the path information takes.

**Data.** Public accounts, and interviews with consent, identifying neither bank nor customer.

**Analysis.** Rank the banks by the proportion of stage 2 without arrears. Compare with the declared criterion. The interesting question is about those that claim to use information and show only arrears.

**Threats to validity.** Disclosure varies, and those who publish more may be those who do it better. The second year of the rule is still a time of adaptation. Interviewees describe the procedure, and not what happens on Friday afternoon: ask for examples.

**What would change the conclusion.** If the proportion without arrears is high and so are defaults without warning, the bank uses a lot of information, and the wrong information.

# lembrar
## What is in dispute
**Predicting or describing.** Incurred loss described facts and arrived late. Expected loss arrives early and depends on the opinion of whoever predicts. The official reviews say the exchange was worth it [@iasb2024, p. 4]. The loan data say that a good part of recognition still arrives on the day of default [@behn2023, p. 17-18]. Both sentences are true: it improved, and by less than the picture of three steps promises.

**Rule or judgement.** Brazil stayed halfway, with the bank's own model and a floor. The floor limits optimism, and comparison becomes more honest. In exchange, it becomes an anchor: the bank can stop there and call it an estimate. The study of the old rule suggests that this risk has already come true once [@dantas2023].

**One horizon or two.** The United States counts the whole life from the start and does without the question of what is "significant". It pays with larger provisions and, in the model by Abad and co-authors, with less lending. The world of IFRS 9 keeps the cliff, and pays with the temptation to push nobody over it.

## Three open questions and how to investigate each one
::: aberto Do early provisions reduce lending in a crisis?
**Why it is open:** studies with serious designs reach opposite signs, and the Basel Committee's survey considered it too early to conclude [@abad2025, p. 3 and 6].
**Method:** compare, in the next downturn, companies that owe money to banks with and without capital headroom, under the same rule.
**Data:** a credit register, with the stage of each contract.
**Threat:** governments rescue lending precisely in crises, and the rescue hides the effect.
**What would change the conclusion:** if only banks without headroom cut lending, the remedy is capital, and not accounting.
:::

::: aberto How can "significant increase" be defined without an arbitrary number?
**Why it is open:** Botha and colleagues show that the usual definition is ambiguous and loses as an early warning, with data on one type of contract in one country [@botha2025].
**Method:** repeat the 27 definitions on cards, working capital and payroll loans.
**Data:** a monthly history of Brazilian contracts for at least five years.
**Threat:** the 2025 change of rule alters the behaviour of those who restructure.
**What would change the conclusion:** if the best definition varies greatly by product, a single criterion per bank is a design error.
:::

::: aberto Does telling the bank help or harm the person who tells?
**Why it is open:** the review of the standard records some evidence of less lending to smaller companies, and does not say what happens to those who report a difficulty [@iasb2024, p. 21].
**Method:** follow customers who gave notice before falling behind, and similar customers who did not.
**Data:** a record of contacts linked to the contract, with the proposal received and the result after twelve months.
**Threat:** those who give notice differ from those who do not, and may be better organised.
**What would change the conclusion:** if those who give notice lose their limit and receive no proposal, the system teaches silence.
:::

## The same number told to three people
Lia's provision has to be explained to different people, and each bad explanation does some damage. These are models, to be adapted.

**To the directors, in three sentences.** "The provision on this contract went from 18 to 108. A third of the rise comes from the rule, which now looks at the entire term, and the rest from the loss of her main customer. There is a proposal for a payment break that cuts the expected loss to about 72, and we need to decide by Friday."

**To Tobias, at the branch.** "What you wrote down in February was worth a decision, and we had nowhere to receive it. Now there is a field, and a person who answers within two days. Giving notice does not count against your portfolio."

**To Lia.** "You told us early, and that opened up options. We can give you three months before payments resume. The instalment becomes this, and the total becomes this. If things get worse again, ring us before the due date." She does not need to know which stage she is in. She needs to know how much she will pay, until when, and what happens if she cannot.

The third version is the one that changes the loss most. It is also the only one that usually has no owner in the provisioning engine project.

## Take this into Monday
For the next presentation on provisions, seven questions:

1. How much of the change comes from the horizon, how much from risk, and how much from the criterion?
2. Of the quarter's defaults, how many were in stage 1 three months earlier?
3. Which manual adjustments exist, who asked for them, and when do they end?
4. Is the average of the scenarios above the central scenario? If not, why?
5. In restructurings, was the rate used the original or the renegotiated one?
6. Can we redo the provision for any month of last year?
7. What happens to a customer who tells us they are going to struggle?

The second costs one database query and says more about the model than the validation report. The seventh has no number, and is the only one Lia would ask.

**When not to use this.** A shop that sells on credit to thirty regulars needs no stages. A list with name, amount and what is known about each one reaches the same decision. Ordinary companies have, in the standard itself, a simplified route for trade receivables. And this lesson explains the logic of the rule as of 28 December 2026. It does not replace reading the rule in force, or the decision of whoever signs the accounts.
