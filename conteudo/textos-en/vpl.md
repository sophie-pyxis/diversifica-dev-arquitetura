# ideia
## NPV is a price comparison, not a profit forecast
The short version tells you how to do the sum. What remains is what the number means, because that is where discussions go astray.

::: definicao Net present value
A project delivers the expected flows $F_0, F_1, \dots, F_n$, each with a date. Let $r$ be the return that the owners of the money could get, over the same period, from another investment of **equal risk**. Net present value is
$$ \mathrm{NPV}(r) = \sum_{t=0}^{n} \frac{F_t}{(1+r)^t} $$
The rate $r$ is called the opportunity cost of capital.
:::

The important phrase is "of equal risk". NPV compares two ways of getting the same receipts. One is to do the project, paying $F_0$. The other is to buy a portfolio in the market that delivers the same amounts on the same dates, with the same risk. The price of that portfolio is the sum of the discounted receipts. If the project costs less than the portfolio, some value is left over, and that is the NPV. Carlo Alberto Magni and John Martin use this argument to show that accepting or rejecting depends only on the difference between the cost of the project and the price of the equivalent portfolio, and not on what will later be done with the money received [@magnimartin2017, p. 2].

Three consequences follow, and the spreadsheet does not write them down.

**NPV has a unit.** It is in today's money. That is why the NPVs of independent projects can be added together, which is not true of percentages.

**An NPV of zero is a good result.** Whoever provided the money received everything they required. In a highly competitive market, ordinary projects should end up close to that. A huge NPV calls for an explanation: what do you have that others do not? If there is no answer, the mistake is usually in the flows.

**The flows are expected values, not targets.** They are the weighted average of the scenarios, bad ones included. Discounting the sales team's target at the right rate gives a wrong number that looks right.

## Before the company, the sum served forests, mines and life annuities
Discounting was not born in a business school. The sociologist Liliana Doganova traces a longer path. Italian merchants in the 14th century gave a reduction to those who paid before the due date. In the 17th century, people calculated the present value of life annuities. Only in the 19th century did the idea begin to value things that were not money: coal mines in the north of England, American railways and German forests, with Martin Faustmann, in 1849 [@doganova2013].

Fisher gave the sum a general theory at the start of the 20th century. Companies took another fifty years or so to adopt it, pushed by a book by Joel Dean, from 1951, by consultancies and by governments that wanted more investment [@doganova2013].

Why does this matter to a technology team? Because history shows a choice where today we see something self-evident. Valuing a forest by its present value means looking at it as a sequence of timber receipts. What does not become a receipt drops out of the sum, such as the water, the shade and the people who live there. Doganova draws attention to this point of view: what counts, in the method, is the future, and a future that weighs less the further away it is [@doganova2013]. When someone says that NPV is neutral, it is worth asking what it failed to see.

## Fisher separated two questions that people mix up
The rule has an author and a date that explain a lot. In *The Theory of Interest*, from 1930, Irving Fisher imagines the owner of a piece of land that could be a farm, a forest or a mine. The mine pays a lot at first and runs out in ten years. The forest takes time to pay and then pays for ever. The farm pays the same every year [@fisher1930].

| Use | Year 1 | Year 2 | Year 3 | Year 5 | Year 10 | Year 11 onwards |
|---|---|---|---|---|---|---|
| farm | 450 | 450 | 450 | 450 | 450 | 450 |
| forest | 0 | 0 | 300 | 500 | 500 | 500 |
| mine | 2,000 | 1,800 | 1,600 | 1,200 | 200 | 0 |

At 5% interest, the mine is worth most. At 4%, the forest wins by a little. We redid the sum for the rates in between and a third band appeared, between 4.2% and 4.9%, where the farm is best. The land is the same in all three cases. The drawing shows the three curves.

```svg alt="Three curves of the present value of the land, in thousands, by rate. The forest is highest up to 4.2%, the farm between 4.2% and 4.9% and the mine above 4.9%" legenda="The best use of the land changes with the rate. Present value in thousands is up and down; the interest rate is across. The background shows which use wins in each band. The green curve, the forest, falls fastest because its money comes later. Values recalculated from Fisher's numbers."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="63.5" y="36" width="90" height="180" rx="0" fill="#173a30" stroke="none" stroke-width="2" /><rect x="153.5" y="36" width="115.5" height="180" rx="0" fill="#16283d" stroke="none" stroke-width="2" /><rect x="269" y="36" width="102" height="180" rx="0" fill="#3a3216" stroke="none" stroke-width="2" /><path d="M83.0 37.2L86.0 40.5L89.0 43.7L92.0 46.9L95.0 50.1L98.0 53.3L101.0 56.4L104.0 59.5L107.0 62.5L110.0 65.5L113.0 68.5L116.0 71.5L119.0 74.4L122.0 77.3L125.0 80.1L128.0 83.0L131.0 85.8L134.0 88.6L137.0 91.3L140.0 94.0L143.0 96.7L146.0 99.4L149.0 102.1L152.0 104.7L155.0 107.3L158.0 109.8L161.0 112.4L164.0 114.9L167.0 117.4L170.0 119.9L173.0 122.3L176.0 124.7L179.0 127.1L182.0 129.5L185.0 131.9L188.0 134.2L191.0 136.5L194.0 138.8L197.0 141.1L200.0 143.3L203.0 145.6L206.0 147.8L209.0 150.0L212.0 152.2L215.0 154.3L218.0 156.5L221.0 158.6L224.0 160.7L227.0 162.7L230.0 164.8L233.0 166.9L236.0 168.9L239.0 170.9L242.0 172.9L245.0 174.9L248.0 176.8L251.0 178.8L254.0 180.7L257.0 182.6L260.0 184.5L263.0 186.4L266.0 188.2L269.0 190.1L272.0 191.9L275.0 193.7L278.0 195.5L281.0 197.3L284.0 199.1L287.0 200.8L290.0 202.6L293.0 204.3L296.0 206.0L299.0 207.7L302.0 209.4L305.0 211.1L308.0 212.8L311.0 214.4" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" /><path d="M77.0 37.7L80.0 40.7L83.0 43.7L86.0 46.7L89.0 49.6L92.0 52.6L95.0 55.4L98.0 58.3L101.0 61.1L104.0 63.9L107.0 66.7L110.0 69.4L113.0 72.1L116.0 74.8L119.0 77.4L122.0 80.0L125.0 82.6L128.0 85.2L131.0 87.8L134.0 90.3L137.0 92.8L140.0 95.2L143.0 97.7L146.0 100.1L149.0 102.5L152.0 104.9L155.0 107.2L158.0 109.6L161.0 111.9L164.0 114.1L167.0 116.4L170.0 118.6L173.0 120.9L176.0 123.1L179.0 125.3L182.0 127.4L185.0 129.6L188.0 131.7L191.0 133.8L194.0 135.9L197.0 137.9L200.0 140.0L203.0 142.0L206.0 144.0L209.0 146.0L212.0 148.0L215.0 149.9L218.0 151.9L221.0 153.8L224.0 155.7L227.0 157.6L230.0 159.5L233.0 161.3L236.0 163.1L239.0 165.0L242.0 166.8L245.0 168.6L248.0 170.4L251.0 172.1L254.0 173.9L257.0 175.6L260.0 177.3L263.0 179.0L266.0 180.7L269.0 182.4L272.0 184.1L275.0 185.7L278.0 187.4L281.0 189.0L284.0 190.6L287.0 192.2L290.0 193.8L293.0 195.4L296.0 196.9L299.0 198.5L302.0 200.0L305.0 201.6L308.0 203.1L311.0 204.6L314.0 206.1L317.0 207.5L320.0 209.0L323.0 210.5L326.0 211.9L329.0 213.4L332.0 214.8" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" /><path d="M56.0 161.1L59.0 161.4L62.0 161.8L65.0 162.1L68.0 162.4L71.0 162.7L74.0 163.0L77.0 163.3L80.0 163.7L83.0 164.0L86.0 164.3L89.0 164.6L92.0 164.9L95.0 165.2L98.0 165.5L101.0 165.9L104.0 166.2L107.0 166.5L110.0 166.8L113.0 167.1L116.0 167.4L119.0 167.7L122.0 168.0L125.0 168.3L128.0 168.6L131.0 169.0L134.0 169.3L137.0 169.6L140.0 169.9L143.0 170.2L146.0 170.5L149.0 170.8L152.0 171.1L155.0 171.4L158.0 171.7L161.0 172.0L164.0 172.3L167.0 172.6L170.0 172.9L173.0 173.2L176.0 173.5L179.0 173.8L182.0 174.1L185.0 174.4L188.0 174.7L191.0 175.0L194.0 175.3L197.0 175.6L200.0 175.9L203.0 176.2L206.0 176.5L209.0 176.8L212.0 177.1L215.0 177.4L218.0 177.7L221.0 178.0L224.0 178.3L227.0 178.6L230.0 178.9L233.0 179.2L236.0 179.5L239.0 179.8L242.0 180.1L245.0 180.4L248.0 180.7L251.0 181.0L254.0 181.3L257.0 181.6L260.0 181.9L263.0 182.2L266.0 182.5L269.0 182.7L272.0 183.0L275.0 183.3L278.0 183.6L281.0 183.9L284.0 184.2L287.0 184.5L290.0 184.8L293.0 185.1L296.0 185.4L299.0 185.6L302.0 185.9L305.0 186.2L308.0 186.5L311.0 186.8L314.0 187.1L317.0 187.4L320.0 187.7L323.0 187.9L326.0 188.2L329.0 188.5L332.0 188.8L335.0 189.1L338.0 189.4L341.0 189.7L344.0 189.9L347.0 190.2L350.0 190.5L353.0 190.8L356.0 191.1L359.0 191.3L362.0 191.6L365.0 191.9L368.0 192.2L371.0 192.5" fill="none" stroke="#facc15" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" /><path d="M56 36V216H372" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="131" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">4%</text><text x="206" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">4.5%</text><text x="281" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">5%</text><text x="356" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">5.5%</text><text x="214" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">interest rate</text><text x="108.5" y="24" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">forest</text><text x="210.5" y="24" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">farm</text><text x="321.5" y="24" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">mine</text><text x="50" y="194" font-size="15" fill="#a9b7c6" text-anchor="end">9</text><text x="50" y="149" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><text x="50" y="104" font-size="15" fill="#a9b7c6" text-anchor="end">11</text><text x="50" y="59" font-size="15" fill="#a9b7c6" text-anchor="end">12</text></svg>
```

Now for the part that changed finance. What if the owner of the land needs a similar income every year? Should she choose the farm, which is steady? Fisher says no. She chooses the mine, which is worth more, and lends out the surplus of the early years to receive it later. The use of the land is chosen by present value; the shape of the income is adjusted afterwards, by lending or borrowing [@fisher1930].

::: teorema Fisher separation
Suppose that the flows are known and that there is a market where anyone can lend and borrow at the same rate $r$, without limit or cost. Then the project with the highest present value is the one preferred by **everyone**, whether they are patient or in a hurry.
:::

::: demonstracao
Let $V$ be the present value of a project and $c_0, \dots, c_n$ a person's consumption over time. With free credit at the rate $r$, she can finance exactly those consumption plans for which
$$ \sum_{t=0}^{n} \frac{c_t}{(1+r)^t} \le V $$
If two projects have values $V_A > V_B$, every plan that fits in $B$ fits in $A$, and with $A$ there is still $V_A - V_B > 0$ left to consume today. Anyone who prefers more to less is better off with $A$. A taste for spending early or late decides *which* plan she picks within the limit, not which limit she prefers.
:::

This separation is what allows a company with thousands of shareholders to decide without asking each one whether they are in a hurry. Its violation explains many arguments. A small firm that pays 30% a year to the bank and earns 10% on its deposits does not live in the world of the theorem. For that firm, a project that returns the money early is worth more than NPV suggests, and this is not financial ignorance.

## The same word, rate, with five owners
When someone asks "what is the rate?", the answer depends on who is asking. These are five different ideas, and swapping one for another can change the sign of the decision.

| Who uses it | What the rate stands for | Where it appears |
|---|---|---|
| corporate finance | the return on an alternative of equal risk | choosing projects |
| management | a prudent floor, set by experience | quick screening of proposals |
| infrastructure regulator | a fair return on capital in a sector | tariffs and auctions |
| government | how society trades consumption today for consumption later | public policy |
| accounting | the market's current view of time and of the asset's risk | impairment test |

Magni argues that the second row is a different thing, and not a clumsy version of the first. The hurdle rate that companies use is often an aspiration level, in the sense of bounded rationality: the manager does not compare with an existing alternative, but with the minimum she considers satisfactory [@magni2007, p. 4]. The first row tries to find the maximum; the second tries to avoid regret. Both use the same formula, which is why they get confused.

The last row has the force of a standard for Brazilian companies. Pronouncement CPC 01, the local counterpart of IAS 36 on assets that have lost value, requires a **pre-tax** rate that reflects the time value of money and the risks of the asset not yet considered in the flows [@cpc01, item 55]. Taking that rate and applying it to after-tax flows, such as those in a business case, means using somebody else's rate.

## Neighbours that look like discounting and are not
**Inflation.** Discounting is not a price correction. Even with no inflation at all, tomorrow's money would be worth less than today's, because there is something to do with it in the meantime.

**The chance of failure.** "The project may fail, so I will use 25%" mixes two things. The chance of failure goes into the expected flow. The rate looks after the risk that investors cannot dilute with other investments. The part "Line by line" separates the two.

**Cost of delay.** Discounting measures what time does to the same amount. Cost of delay, the subject of [aula:atrasocusto], measures the value that never exists because the solution arrived late.

**Total cost.** NPV uses the flows the team has gathered. If operations or the end of the contract were left out, it will be precise and wrong. The full list is the subject of [aula:tco].

# imagine
The loan to a friend gets the essential point right: to know what her promise is worth, you look at what you would do with the money. The answer depends on your bank, not on affection.

It misleads in two places. The first is risk. The friend may not pay, and the savings account will. Comparing them at the same rate treats a promise and a near certainty as equals. A fair comparison would need another loan to a similar person.

The second is the size of the portfolio. You lend once, to one person, and a default takes everything. A company runs many projects, and the people who invest in it own parts of many companies. One project's bad luck is offset by another's good luck. The risk that remains is only the kind that hits everyone at once, such as a recession. That is why a company's rate can be lower than one person's caution would suggest.

The picture also hides who chooses the rate and what they gain from it. In the loan, the person who calculates and the person who takes the risk are the same. In a company, the department asking for the money prefers a low rate, and the one that answers for the cash prefers a high one. The sum is the same; the interests are not.

# preveja
## Intuition discounts in a straight line, and the sum discounts in a curve
Ask a room what a payment of 100 in ten years' time is worth today, at a rate of 10%. Many people multiply 10 by 10% and conclude that it is worth nothing. It is worth 38.6. Because the division repeats, each year takes 10% off what is *left*, not off the starting amount.

| Rate | 1 year | 3 years | 5 years | 10 years | 20 years | 30 years |
|---|---|---|---|---|---|---|
| 5% | 0.952 | 0.864 | 0.784 | 0.614 | 0.377 | 0.231 |
| 10% | 0.909 | 0.751 | 0.621 | 0.386 | 0.149 | 0.057 |
| 15% | 0.870 | 0.658 | 0.497 | 0.247 | 0.061 | 0.015 |

Read the table downwards. Over one year, tripling the rate from 5% to 15% takes off 9% of the value. Over thirty years, it takes off 93%. **The rate hardly matters in short projects and decides long ones on its own.** This tells you where to spend your energy: for a two-year system, discuss the flows; for a bridge, discuss the rate.

## People do not discount the way the formula does
Jonathan Cohen and colleagues reviewed decades of experiments in which someone chooses between less money soon and more money later. The most repeated pattern is decreasing impatience: the return required per year falls as the horizon grows [@cohen2020, p. 38]. Someone who asks for a lot to wait one month asks for proportionally little to wait for the tenth year. A constant rate does not describe that.

Before concluding that "people are irrational", look at the caveat in the same work. The experiments measure choices about *payments*, and what matters is consumption. The person may have debts, a bill to pay or doubts about whether the researcher will come back with the money. The choices are driven in part by factors that are not a preference about time [@cohen2020, p. 1].

For a budget meeting, the consequence is practical. Two people who disagree on "is it worth waiting?" may hold the same opinion of the project and face different cash pressures. Ask about the pressure before you discuss the rate.

## Almost everyone says they use it; how they use it is another story
John Graham and Campbell Harvey asked 392 finance directors, in 1999, which techniques they use. NPV is used always or almost always by 74.9%, and the internal rate by 75.7%. Large firms use NPV far more often than small ones [@graham2001, p. 197]. In Brazil, two surveys tell a similar story.

| Study | When | Who answered | NPV | IRR | Payback |
|---|---|---|---|---|---|
| Graham and Harvey | 1999 | 392 companies in North America | 74.9% | 75.7% | 56.7% |
| Benetti, Terra and Decourt | 2005 | 160 Brazilian companies, many of them unlisted | 62.8% | 60.2% | 53.5% |
| De Souza and Lunkes | 2013 and 2014 | 51 companies listed in Brazil | 64.7% | 60.8% | 70.6% |

The figures are for those who ticked "always or almost always" [@graham2001, p. 197; @benetti2022, p. 7] or "always or often" [@souza2016, p. 527]. Three cautions before you quote them in a presentation:

- **Few companies answered.** About 9% of those approached in the first two surveys [@benetti2022, p. 3], and 51 out of 463 in the third [@souza2016, p. 525]. Those who answer may be those who use the technique.
- **They are declarations.** The authors themselves warn that there is no way to check whether practice matches the answer [@graham2001, p. 197].
- **The dates are old.** The Brazilian article from 2022 analyses questionnaires from 2005 [@benetti2022, p. 3]. The year of publication misleads anyone who does not read the method.

The survey of listed companies also asked where the rate comes from. About 63% use the weighted average cost of capital, 15.5% admit to using an arbitrary rate and 4% use the Selic, Brazil's base interest rate [@souza2016, p. 528]. The last answer deserves attention, because it is a common temptation in a country with high interest rates.

The Selic pays those who lend to the government for a short time, with almost no risk of default. Using it for a technology project claims that the project is as safe as that loan. It works as a **floor**: a risky project that earns less than the base rate, on the same nominal basis, loses to doing nothing. Clearing the floor does not approve the project.

The same survey shows what is missing on the other side. Scenario analysis is used always or often by 69% of the companies. Monte Carlo simulation, which draws thousands of combinations, is rare: 63% use it rarely or never [@souza2016, p. 528]. There is plenty of discussion about the rate and little about the spread of the flows.

A systematic review from the Federal University of Santa Catarina, which started from 4,833 articles found and filtered them down, fits with this caution. Research is not conclusive about which technique is the most used. And of the 27 papers in which the techniques were examined, 15 only described the choices, without giving the reasons for them [@michelon2020, p. 3-4, 9].

# rodar
## One point on the rate weighs little; one year of delay weighs a lot
The meeting in the first part varied only the rate. In a real case, everything varies. The table changes one thing at a time, always starting from Aurora's proposal at 10%.

| What changes | Receipts, in today's money | Cost | NPV | Difference |
|---|---|---|---|---|
| nothing, this is the proposal | 181.8 + 165.3 + 150.3 = 497.4 | 500 | −2.6 | |
| rate of 11% | 180.2 + 162.3 + 146.2 = 488.7 | 500 | −11.3 | −8.7 |
| receipts 10% lower | 497.4 × 0.9 = 447.6 | 500 | −52.4 | −49.8 |
| initial cost 10% higher | 497.4 | 550 | −52.6 | −50.0 |
| receipts one year later | 165.3 + 150.3 + 136.6 = 452.2 | 500 | −47.8 | −45.2 |

Two short sums say what is missing for the NPV to reach zero. The cost would have to equal the receipts: 497.4. Or each receipt would have to grow in the proportion that is missing: 200 × 500 ÷ 497.4 = 201.1 a year.

Compare the lines. One more point on the rate costs 8.7. Receipts 10% lower cost 49.8. A year of delay costs 45.2. **In this three-year project, the team gains more from discussing adoption and timing than from discussing the rate.** The two short sums say what is missing for approval: 2.6 less in cost, or 1.1 more a year. This is the switching value, and in a meeting it is worth more than the NPV alone, because it turns "it does not pass" into a question someone can answer.

## Why the effect of the rate grows with time
You can predict the effect of the rate without redoing everything. The secret is an average of dates.

::: teorema Duration and sensitivity to the rate
Let $B(r) = \sum_{t=1}^{n} F_t (1+r)^{-t}$ be the present value of the receipts, all positive. Define duration as the average date of receipt, weighted by the present value of each instalment:
$$ D = \frac{1}{B}\sum_{t=1}^{n} t \cdot \frac{F_t}{(1+r)^t} $$
Then
$$ \frac{dB}{dr} = -\frac{D}{1+r}\,B $$
:::

::: demonstracao
Differentiate each instalment with respect to $r$:
$$ \frac{d}{dr}\,F_t(1+r)^{-t} = -t\,F_t(1+r)^{-t-1} = -\frac{1}{1+r}\cdot t\,\frac{F_t}{(1+r)^t} $$
Add over $t$. The sum on the right is $D \cdot B$, by the definition of $D$. The result is $dB/dr = -\frac{D\,B}{1+r}$.
:::

At Aurora, the receipts are worth $B = 497.4$ and the average date is $D = 1.94$ years. One point on the rate changes the value by about $1.94/1.10 \times 497.4 \times 0.01 = 8.8$. The table shows 8.7. The small difference is there because the curve is not a straight line.

The formula answers a frequent question: "the rate went up by two points, do I need to redo the study?". Multiply the duration by the change. With a duration of 2 years, the value of the receipts falls by close to 4%. With a duration of 12 years, it falls by more than 20%. The first study may survive; the second will not.

## The average of the scenarios is not the average scenario
If NPV is a sum, its expectation is the sum of the expectations. So you could swap each uncertainty for its average and do a single sum. That holds when the flow grows in a straight line with the uncertainty. Hardly any system behaves like that.

::: exemplo A counter with a ceiling
A service handles at most 100 requests a day. Demand may be 60, 100 or 140, with equal chances. Average demand is 100, and the spreadsheet built on the average predicts 100 requests handled. The true average is $(60 + 100 + 100)/3 = 86.7$. Weak days hurt and strong days do not make up for them, because there is a ceiling.
:::

The effect has an old name, Jensen's inequality, and a predictable direction. Where there is a **ceiling** (capacity, budget, the number of people available to train), the sum based on averages promises too much. Where there is a **floor** or a choice (being able to stop, or to expand only if it works), it promises too little, because it ignores the value of reacting. The second case is the territory of options, in [aula:opcoes].

The working rule: calculate the NPV in each scenario and then take the weighted average of the NPVs. Never the other way round.

## The best on the list disappoints, even when everyone did the sum right
Imagine that each department presents an honest NPV: sometimes above the true value, sometimes below, with no bias. The board chooses the highest. James Smith and Robert Winkler showed that, even so, you should expect the chosen one to deliver less than it promised. They called this the optimiser's curse [@smith2006].

The cause is selection. The highest number on the list tends to belong to a good project **and** to an upward error. Those that erred downwards were discarded. The experiment below uses invented projects, with a true NPV of around 20, and gives each estimate an unbiased error.

Start with three invented projects that you can work out on paper. The error is how far the estimate strayed, and the three errors add up to zero.

| Project | True NPV | Error in the estimate | Estimated NPV |
|---|---|---|---|
| A | 40 | −30 | 10 |
| B | 20 | +40 | 60 |
| C | 0 | −10 | −10 |

The board chooses B, because 60 is the highest. It receives 20. The best project was A, which erred downwards and was discarded. Nobody did anything wrong.

A single list could be bad luck. So, for this lesson, we drew twenty thousand lists of each size. The true NPV varies around 20, with a typical deviation of 30, and the error has a typical deviation of 40. The table gives the average for the chosen project.

| Projects on the list | Promised by the chosen one | Delivered by it | Corrected estimate |
|---|---|---|---|
| 1 | 20 | 20 | 20 |
| 3 | 62 | 35 | 35 |
| 10 | 97 | 47 | 48 |
| 30 | 122 | 57 | 57 |

With a single project, promised and delivered match. With ten, the board approves 97 and receives 47. Nobody lied, nobody got the sum wrong, and half of the promised value does not exist.

The last column shows the correction, which the authors handle with Bayesian methods [@smith2006]. Pull each estimate towards the historical average of similar projects. How far you pull depends on how much you trust the estimate:
$$ \text{corrected} = m + \frac{\sigma_p^2}{\sigma_p^2 + \sigma_e^2}\,(\text{estimated} - m) $$
where $m$ is the average of the projects already delivered, $\sigma_p$ is how much projects truly differ and $\sigma_e$ is the typical size of the estimation error. In the draw, $30^2/(30^2+40^2) = 900/2500 = 0.36$: little more than a third of the excitement survives. Project B, estimated at 60, would be corrected to $20 + 0.36 \times 40 = 34.4$.

```svg alt="Bars in pairs. With 1 project, 20 and 20. With 3, 62 and 35. With 10, 97 and 47. With 30, 122 and 57" legenda="The more projects compete, the greater the disappointment with the winner. Yellow is the estimated NPV of the chosen project; green is the true one, averaged over 20 thousand draws. The estimates have no bias: the gap comes from choosing."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><rect x="34" y="10" width="16" height="14" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><text x="56" y="23" font-size="15" fill="#e6edf3" text-anchor="start">promised NPV</text><rect x="200" y="10" width="16" height="14" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="222" y="23" font-size="15" fill="#e6edf3" text-anchor="start">delivered NPV</text><rect x="36" y="181" width="32" height="25" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><rect x="72" y="181" width="32" height="25" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="52" y="175" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">20</text><text x="88" y="175" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">20</text><text x="70" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="124" y="128.5" width="32" height="77.5" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><rect x="160" y="162.25" width="32" height="43.75" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="140" y="122.5" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">62</text><text x="176" y="156.25" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">35</text><text x="158" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="212" y="84.75" width="32" height="121.25" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><rect x="248" y="147.25" width="32" height="58.75" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="228" y="78.75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">97</text><text x="264" y="141.25" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">47</text><text x="246" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><rect x="300" y="53.5" width="32" height="152.5" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><rect x="336" y="134.75" width="32" height="71.25" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="316" y="47.5" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">122</text><text x="352" y="128.75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">57</text><text x="334" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">30</text><path d="M24 206H384" stroke="#a9b7c6" stroke-width="2"/><text x="204" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">projects competing for the money</text></svg>
```

There is a consequence for governance. **The more proposals compete for the money, the larger the discount the winner deserves.** And there is a condition: the correction only works if someone kept a record of what past projects delivered. Without that record, $m$ and $\sigma_e$ are opinions. How to set out these scenarios in a document is in [aula:caso].

# linhas
## The right flow is the difference between two worlds
Before discounting, you need to know what goes on the list. The criterion fits in one sentence: **only what changes because of the decision goes in.** Imagine the company with the project and the company without it, and subtract one from the other, year by year.

| Item | Does it go in? | Why |
|---|---|---|
| the 80 thousand already spent on the study | no | it was spent in both worlds |
| the share of rent that allocation puts on the project | no, if the rent does not change | it splits a cost that already existed |
| two analysts who would leave other work | yes | the other work stops being done |
| sales that the new channel takes from the old one | yes, with a negative sign | part of the revenue only moved |
| a decline that would happen without the project | yes | "without the project" is not always "everything the same" |
| accounting profit, depreciation | not directly | they are not cash; they go in through the tax they change |

The fifth row is the most forgotten. A company whose system is losing customers compares the project with today's situation and finds a small gain. The right comparison is with the future *without* the new system, which is worse than today. The opposite mistake also exists: exaggerating the disaster of doing nothing so that any project looks good. That is why the world without the project needs its own numbers and someone to challenge them.

The first row is hard for human reasons. Money already spent does not come back under either choice, and carrying on with a bad project "so as not to lose the investment" loses more. NPV only looks ahead. Anyone who wants to settle accounts with the past can do so in another meeting.

## Where the rate that finance hands over comes from
In most large companies, the rate is the weighted average cost of capital, known as WACC. The name is scarier than the idea: it is the average of what shareholders and lenders require, each weighted by their share.

$$ \mathrm{WACC} = \frac{E}{D+E}\,K_e + \frac{D}{D+E}\,K_d\,(1-T) $$

$E$ is the shareholders' money and $D$ the lenders', at market values. $K_e$ and $K_d$ are the returns each group requires. $T$ is the tax rate on profit. The odd part is the $(1-T)$. It has a reason, which a one-period sum shows.

::: demonstracao Why tax appears only on the debt
A project is worth $V = D + E$ today and generates $X$ a year from now, net of the tax it would pay **if it had no debt**. Interest is deductible: the company pays $T K_d D$ less tax. The money to share out is $X + T K_d D$. Lenders and shareholders need to receive
$$ D(1+K_d) + E(1+K_e) = X + T K_d D $$
Move the last term to the left:
$$ D\bigl(1+K_d(1-T)\bigr) + E(1+K_e) = X $$
Divide and multiply the left-hand side by $V$:
$$ V\left(1 + \frac{D}{V}K_d(1-T) + \frac{E}{V}K_e\right) = X \quad\Longrightarrow\quad V = \frac{X}{1+\mathrm{WACC}} $$
:::

The proof teaches you to avoid one mistake. The benefit of interest **is already in the rate**. If the flows also deduct interest, or add the tax it saves, the same advantage goes in twice. A project flow discounted at WACC has no line for interest.

An example with invented numbers: 40% debt at 12%, 60% equity at 18%, tax of 34%. The WACC is $0.4 \times 0.66 \times 12 + 0.6 \times 18 = 13.97\%$ a year, in nominal terms.

## The cost of equity is the estimated part
Interest on a loan is in the contract. The return that shareholders require is written nowhere: it is inferred. The most used method is the CAPM, which adds to a risk-free rate a premium proportional to beta, the measure of how much the business swings with the market.

In a country with a small and concentrated stock market, local data helps little. The Brazilian finance ministry's document for federal concessions, from 2018, lists the reasons and adopts an adapted version, with the United States market as the base and country risk added on top [@stn2018, p. 8-9]:
$$ K_e = R_f + \beta\,(R_m - R'_f) + R_p $$

The document is worth reading even if you will never see a concession, because it does in public what most companies do in silence. It offers two lessons.

**The rate is an estimate with an error.** The team does not calculate one number: it draws 30 thousand combinations of the most uncertain parameters and obtains a distribution [@stn2018, p. 30]. It then chooses a point on it. The suggested default is the 69th percentile, the mean plus half a standard deviation, and not the middle [@stn2018, p. 33].

**The choice of point is a decision about who loses.** A rate that is too low may leave the auction empty and delay the works. A rate that is too high makes the toll dearer or reduces what the state receives. The text says that it prefers to err on the high side because it considers the first social cost greater [@stn2018, p. 33]. You may disagree. The point is that the preference is written down, with a reason, and can therefore be challenged.

The discussion is still alive. In 2026, Brazil's land transport agency published an analysis to revise the rate for toll roads. The proposed changes include replacing a single day's share price with the median for the year, handling the dependence between the values drawn, and linking each risk class to a point on the distribution, from the middle up to about the 80th percentile [@antt2026, p. 3-7, 13]. If a regulator with a dedicated team is still revising its method, a spreadsheet with "10%" and no author deserves a question.

## One rate for everything approves the wrong projects
The company average suits projects that carry the company's risk. Using it for everything creates a bias with a known direction.

::: teorema The single rate errs in both directions
Suppose that a project's required return is $k(\beta) = R_f + \beta P$, with $P > 0$, and that the company always uses $k(\bar\beta)$. For one-period projects with expected return $\mu$:
- if $\beta > \bar\beta$, every project with $k(\bar\beta) < \mu < k(\beta)$ is accepted and destroys value;
- if $\beta < \bar\beta$, every project with $k(\beta) < \mu < k(\bar\beta)$ is turned down and would create value.
:::

::: demonstracao
A one-period project that costs 1 and returns $1+\mu$ has a true NPV of $\frac{1+\mu}{1+k(\beta)} - 1$, positive if and only if $\mu > k(\beta)$. The company calculates $\frac{1+\mu}{1+k(\bar\beta)} - 1$ and accepts if $\mu > k(\bar\beta)$. Since $P > 0$, the function $k$ increases with $\beta$. If $\beta > \bar\beta$, then $k(\beta) > k(\bar\beta)$, and in the interval between the two the company accepts with a negative true NPV. The other case is the same with the signs reversed.
:::

```svg alt="A sloping line of the required return by risk and a horizontal line for the single rate. Left of the crossing, a triangle of good projects turned down; right of it, one of bad projects accepted" legenda="One rate is right at one point and wrong on both sides. The green line is the return each level of risk calls for; the dashed yellow one is the company-wide rate. The blue triangle holds good projects that are turned down. The red one holds bad projects that are accepted."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><path d="M50 166L210 112L50 112Z" fill="#16283d"/><path d="M210 112L370 58L370 112Z" fill="#40202a"/><path d="M50.0 166.0L370.0 58.0" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" /><path d="M50.0 112.0L370.0 112.0" fill="none" stroke="#facc15" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 5"/><path d="M50 30V220H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="210" cy="112" r="6" fill="#e6edf3"/><text x="58" y="104" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">single rate</text><text x="300" y="42" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">required return</text><text x="64" y="186" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">turned down</text><text x="364" y="130" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">accepted</text><text x="364" y="148" font-size="15" fill="#fb8b8b" text-anchor="end">and destroy value</text><text x="64" y="204" font-size="15" fill="#6aaeff" text-anchor="start">and would create value</text><text x="210" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">project risk (beta)</text><text x="56" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">expected return</text></svg>
```

Notice what the theorem says about the company's behaviour over time. Risky areas find the rate a low bar and grow. Steady areas, such as infrastructure and maintenance, never seem to earn enough. Nobody decided to change the company's profile, and it changes.

Philipp Krüger, Augustin Landier and David Thesmar looked for this effect in data. In divisions of United States conglomerates, they found that divisions riskier than the core business invest more than would be expected. In acquisitions, they estimated the average loss at 0.7% of the buyer's market value, close to 7% of the value of the deal [@kruger2015, p. 3-4]. It is an observational study: the authors did not see the spreadsheets, and other differences between divisions may explain part of the result. They test several of those explanations, and the relationship holds up.

How many companies do this? Faced with a hypothetical project abroad, 58.8% of the directors surveyed by Graham and Harvey said that they always or almost always use the rate for the whole company [@graham2001, p. 205]. Among the Brazilians, 61.6% [@benetti2022, p. 9]. The question allowed more than one option, and half also said that they use a rate matched to the project's risk.

In technology, the typical case is applying the same rate to replacing a server, which is almost a certain expense, and to launching a new product. Two or three risk bands, set by finance and published before the projects, solve most of the problem.

## A whole thesis against the risk premium
Not everyone accepts the premium. Simon Keane defended a doctoral thesis in Glasgow, in 1975, that proposes something radical: discounting any project at the yield on government bonds, regardless of its risk, of how it is financed or of dividend policy [@keane1975, p. iv]. The argument is that a person with well spread investments would not have enough theoretical or empirical grounds to require more than that.

Most of the field took another path, and the CAPM became standard in companies and regulators. Even so, the thesis asks a question that is still good. Keane attributes part of companies' resistance to discounting to the complexity and subjectivity of the rules for working out the rate [@keane1975, p. iv]. Half a century later, the rate is still the most debated and least verifiable number in the spreadsheet.

There is a practical use for this dispute. Calculate the NPV at finance's rate **and** at the rate of a government bond of similar length. If the project fails both, the discussion about risk is pointless: it loses even to lending to the government. If it passes the second and fails the first, the decision depends entirely on the risk premium, and that is what the conversation should be about.

## Adding a premium to the rate assumes that risk grows at compound interest
Common practice deals with risk by adding points: 6% without risk, 12% with it. It looks neutral. The table shows what that addition claims without telling you.

Compare what a receipt of 100 a year from now is worth today. Guaranteed, 100 ÷ 1.06 = 94.3. Uncertain, 100 ÷ 1.12 = 89.3. Anyone using 12% is saying that the uncertain 100 is worth as much as a guaranteed 100 × 1.06 ÷ 1.12 = 94.6. For each further year, multiply again by 1.06 ÷ 1.12.

| Year of the receipt | Implied weight | Cut for risk |
|---|---|---|
| 1 | 0.946 | 5.4% |
| 2 | 0.896 | 10.4% |
| 3 | 0.848 | 15.2% |
| 5 | 0.759 | 24.1% |
| 10 | 0.577 | 42.3% |
| 20 | 0.332 | 66.8% |

The second table tests the same idea on a project with a cost at the end: it pays 1,000 today, receives 2,300 in year 1 and pays 1,320 in year 2 to dismantle everything.

| Rate | The 2,300, today | The 1,320, today | NPV |
|---|---|---|---|
| 9% | 2,110.09 | 1,111.02 | −0.93 |
| 11% | 2,072.07 | 1,071.34 | 0.73 |
| 15% | 2,000.00 | 998.11 | 1.89 |

The **implied weight** is the certainty equivalent: what fraction of an uncertain amount you would accept in exchange for a guaranteed amount on the same date. It comes from equating the two ways of discounting:
$$ \frac{\alpha_t\,F_t}{(1+R_f)^t} = \frac{F_t}{(1+k)^t} \quad\Longrightarrow\quad \alpha_t = \left(\frac{1+R_f}{1+k}\right)^t $$

With these numbers, a receipt in year 1 loses 5% because of risk. One in year 20 loses 67%. The constant rate assumes that uncertainty builds up year after year. That fits a revenue that depends on the market. It does not fit a system whose great risk is the rollout: once the first year has passed, either it works and the savings are stable, or it does not. In that case it is more honest to put probabilities on the flows and use an ordinary rate.

The second table is stranger. The dismantling project **improves** when the rate rises from 9% to 11%. William Beedles showed this effect in 1978, with an example of similar proportions. If the uncertain flow is a *cost* far ahead, raising the rate "because of the risk" shrinks the cost on paper. The project looks better for being riskier [@beedles1978, p. 174]. His conclusion is not to adjust the rate when there are negative flows in the future [@beedles1978, p. 175].

The practical rule that follows: **an uncertain future cost is handled in the flow, with a larger amount, and never with a larger rate.** This applies to switching off a system, ending a contract, moving to another supplier and restoring a site.

## A cheap loan has its own value and does not improve the project
A frequent case in Brazil: a development bank offers credit below the market rate for innovation, and someone recalculates the project at the rate of the loan. The NPV goes up, and the project seems to have improved. The system is the same, with the same users and the same risks. What has appeared is a second deal, and it has a value of its own.

::: exemplo What the bank's discount is worth
Suppose 1,000 is lent for four years, with interest of 8% paid every year and the principal at the end. The company would pay 14% in the market for the same length and risk. The payments, discounted at 14%, are worth
$$ \sum_{t=1}^{4}\frac{80}{1.14^t} + \frac{1{,}000}{1.14^4} = 825.2 $$
The company receives 1,000 and takes on a debt worth 825.2. The loan, on its own, is worth 174.8, before tax.
:::

The clean way to present this is in two lines: **the NPV of the project, at the rate for its risk, plus the value of the financing.** Finance calls this separation adjusted present value.

It prevents two mistakes. If the project has an NPV of −100, the total is 74.8, and the temptation is to approve. First ask whether the credit exists only for *this* project. If it could finance another one, the 174.8 does not belong here, and turning it down is still right. And if the credit comes with conditions, such as hiring targets or reporting duties, the cost of meeting them goes into the loan's own sum.

## Real with real, nominal with nominal
The part "Break it on purpose" shows the mistake. Here is why the two right paths give the same number.

::: teorema The two rulers agree
Let $\pi$ be annual inflation, $\rho$ the real rate and $i$ the nominal rate, with $1+i = (1+\rho)(1+\pi)$. If $f_t$ is the flow in today's money and $F_t = f_t(1+\pi)^t$ is the same flow in the money of its time, then
$$ \sum_t \frac{F_t}{(1+i)^t} = \sum_t \frac{f_t}{(1+\rho)^t} $$
:::

::: demonstracao
Substitute: $\dfrac{F_t}{(1+i)^t} = \dfrac{f_t(1+\pi)^t}{(1+\rho)^t(1+\pi)^t} = \dfrac{f_t}{(1+\rho)^t}$. It holds for each $t$, and therefore for the sum.
:::

In the lesson's case, a real rate of 5% and inflation of 4% give $1.05 \times 1.04 - 1 = 9.2\%$. Adding would give 9%. The difference looks tiny and moves the NPV from 4.5 to 6.3. The UK government's guide says in so many words not to add the two rates [@greenbook2026desconto, item 3.12]. CPC 01 requires the same consistency from Brazilian companies: if the rate includes inflation, the flows are nominal; if it does not, they are real [@cpc01, item 40].

The theorem has a hidden condition: all prices rise with the same inflation. Three exceptions appear in almost every technology case.

| Item | What happens to it | Take care |
|---|---|---|
| contract in dollars | follows the exchange rate, not local inflation | forecast the exchange rate, and discount in one currency only |
| salaries | may rise faster than inflation | use their own growth, even in real terms |
| depreciation deduction | stays fixed in the money of its time | discount at the **nominal** rate |

The last row is surprising. The tax you avoid through depreciation is not indexed. A deduction that saves 34 a year for three years is worth 87.6 today with a real rate of 8% and no inflation. With inflation of 10% and the same real rate, it is worth 73.0. Inflation erodes a benefit that a spreadsheet in real terms would show intact. The rules for depreciation are in [aula:depreciar]; the tax rate and what is deductible in your case are matters for the tax team.

## The date within the year counts too
The formula assumes that everything falls on the last day of the year. Subscriptions, staff savings and fares arrive every month. If Aurora's receipts are spread over the year, a common approximation is to date them in the middle:
$$ -500 + \frac{200}{1.1^{0.5}} + \frac{200}{1.1^{1.5}} + \frac{200}{1.1^{2.5}} = 21.6 $$
The project turned down by 2.6 would pass comfortably. Neither convention is the truth; the monthly flow is. What cannot happen is one project using one convention and its rival using the other.

There is also a trap in the tool. Excel's NPV function assumes that the **first value** in the list happens one period from now. Its own documentation warns that the initial spending must stay out of the arguments and be added afterwards [@excelvpl]. Anyone who puts everything inside divides the whole result by $1+r$. The sign does not change, so nobody notices: Aurora would show −2.4 instead of −2.6. The amount is wrong in every project, and so is the portfolio total.

## The value that lives after the last year of the spreadsheet
A digital product does not die in year 5 because the spreadsheet has ended. It is common to add a **terminal value**, which sums up everything that comes after. The most used formula assumes constant growth.

::: teorema Perpetuity with growth
If the first flow is $F$, one year from now, and each one grows by $g$ a year, with $g < r$, then
$$ V = \sum_{t=1}^{\infty} \frac{F(1+g)^{t-1}}{(1+r)^t} = \frac{F}{r-g} $$
:::

::: demonstracao
It is a geometric series with first term $\frac{F}{1+r}$ and ratio $q = \frac{1+g}{1+r}$. Since $g<r$, we have $0<q<1$ and the sum is
$$ \frac{F/(1+r)}{1-q} = \frac{F/(1+r)}{(r-g)/(1+r)} = \frac{F}{r-g} $$
If $g \ge r$, the sum does not converge and the formula does not hold. A company that grew faster than the discount rate for ever would end up larger than the economy.
:::

The formula is short and dangerous. With a flow of 100, a rate of 12% and growth of 3%, the value is 1,111. Only 380 comes from the first five years. **Two thirds of the value sits in the stretch that nobody forecast.** And it is sensitive: one point less on the rate, or one more on growth, takes the total to 1,250. One point the other way takes it to 1,000.

The denominator explains it. What matters is the difference $r - g$, which here is 9 points. An error of one point in nine changes the result by 11% to 13%.

For internal systems, "for ever" hardly ever stands up. There are three honest ways out:

1. **Stop the sum** at the end of the likely useful life and write the date.
2. **Use negative growth.** With $g = -10\%$, the value falls to 455, and two thirds of it is already in the first five years. It is a good picture of an ageing system.
3. **Show the parts separately.** "An NPV of 300, of which 420 comes after year 5" is a sentence that changes the meeting.

## Different lives call for the cost per year
Two pieces of equipment do the same job. The first costs 90, uses 20 a year and lasts three years. The second costs 130, uses 20 a year and lasts five. The rate is 10%. In present value, the first costs 139.7 and the second 205.8. The first looks better. The comparison is lopsided: it buys three years of service, and the other buys five.

The correction turns each present value into an equal yearly instalment, the **equivalent annuity**. The factor that does this is the sum of the discounts:
$$ a(r,n) = \sum_{t=1}^{n}\frac{1}{(1+r)^t} = \frac{1-(1+r)^{-n}}{r} $$

| Equipment | Present value of the cost | Factor $a(10\%, n)$ | Cost per year |
|---|---|---|---|
| three years | 139.7 | 2.487 | 56.2 |
| five years | 205.8 | 3.791 | 54.3 |

The second is cheaper per year of service. Repeating each one until fifteen years are complete leads to the same order: 427.4 against 413.0.

The sum assumes that you really will repeat the purchase on the same terms. If the price of the equipment is falling fast, or if the service may end in two years, the short life gains a value that the annuity does not show: being able to change your mind.

# quebre
## The rate that nobody updates
In theory, the discount rate follows the cost of money. Niels Gormsen and Kilian Huber gathered what companies said about their rates in conference calls with investors. The relationship they found is much weaker than theory assumes. Changes in the cost of capital take many years to reach the rate used for projects, and the gap between the two affects investment [@gormsen2025].

Another study measured the gap. Ravi Jagannathan, David Matsa, Iwan Meier and Vefa Tarhan sent a questionnaire to thousands of finance directors in the United States, received 127 replies and linked each one to the company's public data. The average cost of capital was close to 8%. The average rate used to approve projects was 15% [@jagannathan2016; @kellogg2017].

Why almost double? There are three explanations on the table, and they call for opposite actions.

| Explanation | Argument | If it is true, what to do |
|---|---|---|
| people are scarce, not money | those who report organisational limits use a larger premium; so do those with the most cash | treat the team's capacity as the scarce resource, openly |
| it is a prudent rule | a high floor replaces sums that nobody can do | keep it, and test it from time to time |
| it is inertia | the rate was set in another era and nobody revised it | give the rate an expiry date |

The first comes from the study by Jagannathan and colleagues itself. They also found that companies ask for more return when the risk is theirs alone, although theory says that diversified shareholders should not mind. One reading is that the person who minds is the manager, whose career is not diversified [@kellogg2017]. The second is Magni's position, supported by results in which high hurdle rules come close to the optimal decision when there is an option to wait [@magni2007, p. 5]. The third fits the slowness that Gormsen and Huber document.

Both sides may be right in different companies. There is a cheap test: ask when the rate was set, by whom, and what would make it change. If nobody knows, it is inertia. A separate analysis of the value of waiting is in [aula:opcoes].

## Counting the same risk twice
Pessimism enters the spreadsheet through three doors: conservative flows, a rate with an extra premium and a final margin "to be safe". When each department tightens a little, a good project dies without anyone having decided to kill it.

Accounting has already met this problem and wrote down the rule. The rate must not reflect risks for which the flows have already been adjusted, so that the effect of the assumptions is not counted twice [@cpc01, item A15]. The UK government chose a side: uncertainty goes into expected costs and benefits, and the rate stays the same for all projects [@greenbook2026desconto, item 3.4].

A three-line table in the study solves it. For each large risk, say where it went in: the flow, the rate or nowhere. Two "yes" answers on the same line are an error.

## The opposite mistake: the expected flow that is not expected
Ignored risks are more common than doubled ones. In technology, there is evidence that the size of the problem is underestimated by construction. Bent Flyvbjerg and colleagues analysed the actual and estimated cost of 4,677 technology projects, part of a base of 5,392, from companies and from the United States government. Overruns do not follow a normal curve. They have a long tail: many projects with small overruns and a few with enormous ones [@flyvbjerg2022, p. 607, 615].

The estimated exponent for the tail is 2.3 [@flyvbjerg2022, p. 620]. This has a hard mathematical meaning: the average exists, but the variance is not finite. In meeting language, the average of your last ten projects says little, because a single future case may be larger than all of them put together. The authors found no difference between types of project or between the public sector and companies in the sample [@flyvbjerg2022, p. 622].

Two caveats. Of the 367 companies approached, 29 agreed to provide data [@flyvbjerg2022, p. 615], and only those that recorded both estimate and outcome were included. The most disorganised may be worse. And the projects ended between 2002 and 2014.

What does this change in the NPV? The initial cost should not be the one in the proposal. It should be the average that includes the tail. If 9 projects in 10 cost what was planned and 1 costs three times as much, the expected cost is 20% higher than the "normal" one, and Aurora goes from −2.6 to −102.6. The UK guide tells you to make this adjustment explicitly, under the name of optimism bias, increasing costs and durations and reducing benefits before discounting [@greenbook2026].

## The same bridge, in London and in Brasília
Public projects show how the rate carries a political choice. Since the 2026 review, the UK government uses 3% a year in real terms for the first thirty years [@greenbook2026desconto, item 2.15]. The Brazilian reference for infrastructure, published in 2020 by the Ministry of the Economy, is 8.5% in real terms [@sdi2020, p. 16].

A benefit of 100 a year for thirty years is worth 1,960 today at the first rate and 1,075 at the second. The same bridge, with the same users, is worth little more than half.

The countries do not disagree only on a number. They answer different questions.

| | United Kingdom | Brazil, 2020 note |
|---|---|---|
| Question | how does society trade consumption today for consumption later? | what return is lost by taking this money from another use? |
| Sum | time preference, plus income growth, plus a risk premium | weighted average of the return on savings, on private investment and on foreign money |
| What weighs most | expected growth and aversion to inequality between generations | company profitability, with a weight between 74% and 97% |
| Range tested | 3% set by triangulation | from 5.7% to 11.4% depending on the scenario |

The sums are open in both documents [@greenbook2026desconto, items 2.3 to 2.15; @sdi2020, p. 7, 15-16]. In the British one, $0.50 + 1.25 \times 1.50 - 0.50 = 1.875\%$; rounded to 2% in the light of other evidence, and with a risk premium of 1% added, it gives 3%. In the Brazilian one, the return on private investment is measured by the accounting return on capital of a sample of companies between 2010 and 2019, averaging 9% [@sdi2020, p. 10-12]. The critical reading is this lesson's, not the document's. Anyone who wants to challenge the 8.5% should start there: ten yearly observations from a decade that included a recession support almost the whole result.

A third Brazilian document shows how fragile a single rate is. The federal audit court, TCU, examined the rate for railways and concluded that the method did not tell projects apart by risk. Extending a contract already in operation received the same rate as new works. Revising it every three years could also leave the figure out of date by the time of the auction [@tcu2022]. It is the single-rate theorem on a national scale.

## The court that swapped a percentage for a present value
A bank worker was disabled by a repetitive strain injury and won, in Brazil's labour courts, the right to a monthly pension. The Civil Code lets the victim ask for everything at once. But someone who receives early receives less. How much less? The regional court cut 50%.

In January 2022, the First Panel of the Superior Labour Court, TST, changed the criterion. It ordered the present value of the future payments to be calculated from three inputs: the last salary, the months remaining according to the official mortality table and interest of 0.5% a month [@tst2022]. The reporting judge criticised the percentage set by discretion: each judge would have their own, with no legal or scientific basis [@conjur2022].

We redid the sum to see what cut the formula produces. With $n$ months and a monthly rate $i$, the lump sum is worth $\frac{1-(1+i)^{-n}}{i}$ monthly payments, against $n$ in the plain sum.

| Time remaining | Plain sum, in monthly payments | Present value | Implied cut |
|---|---|---|---|
| 5 years | 60 | 51.7 | 14% |
| 10 years | 120 | 90.1 | 25% |
| 20 years | 240 | 139.6 | 42% |
| 30 years | 360 | 166.8 | 54% |
| 40 years | 480 | 181.7 | 62% |

**No fixed percentage suits everyone.** A cut of 30% matches the formula for someone with close to 13 years ahead. Applied to a person with 5 years, it takes twice what the sum would take. Applied to one with 30, it takes far less. The single percentage looks equal for all and weighs more on those with less time, who are usually the older victims.

The formula also carries a choice. Interest of 0.5% a month is 6.2% a year. If the monthly pension would have been indexed, this is a **real** rate, and a rather high one for someone who has to invest the money without risk. A lower rate would increase the compensation. The ruling does not discuss this in the passage we read, and the remark is ours. Other panels of the court still use percentages, so a real person's case needs a specialist lawyer.

Notice the likeness to a company. "Here we take 20% off anything in the future" is the judge's percentage. Present value does not remove the choice. It concentrates it in one visible number that someone can challenge.

## Discounting health: years of life shrink too
Discounting has entered health care. When Brazil decides whether its public health system will offer a medicine, the federal guideline asks for a rate of 5% a year, as a rule for costs *and* effects. Mariana Fachi and colleagues read 87 reports by the commission in charge, from 2023 and 2024. Only 54 applied the discount, and 53 of those used the 5% [@fachi2025].

At 5%, a year of life gained twenty years from now weighs 0.38 of a year gained today. A vaccine that prevents a cancer three decades from now enters the comparison with less than a quarter of its effect. A medicine that acts this month enters whole. **The same formula that organises the comparison pushes the choice from preventing to treating.**

There is a defence. If costs were discounted and effects were not, postponing any programme would always make it more attractive, and nobody would ever start. That is why many countries discount both. The dispute is about the rate, and the recommended practice is to show the result at several. In the study cited, 30 reports did not say whether they ran that test. In the 14 where the result could be extracted, changing the rate did not change how the treatment was classified [@fachi2025]. It is a conference abstract, without the details of each case.

The lesson for a business case is modest and useful: when the project prevents something, show the effect **without discounting** as well, in its own units. How many incidents, how many hours of waiting, how many people.

## Over a long horizon, uncertainty about the rate changes the rate itself
Suppose nobody knows whether the right rate for the distant future is 2% or 8%. Instinct says to use the average, 5%. Instinct is wrong, and the error grows with time.

::: teorema The equivalent rate stays below the average and falls
Let $r$ be a constant, unknown rate with more than one possible value. Define $R(t)$ as the certain rate that gives the same average discount factor: $e^{-R(t)\,t} = \mathbb{E}\!\left[e^{-r t}\right]$. Then $R(t) < \mathbb{E}[r]$ for every $t > 0$, $R(t)$ is decreasing and, as $t \to \infty$, $R(t)$ tends to the lowest possible value of $r$.
:::

::: demonstracao
The function $x \mapsto e^{-xt}$ is strictly convex. By Jensen's inequality, $\mathbb{E}[e^{-rt}] > e^{-\mathbb{E}[r]t}$, and therefore $R(t) < \mathbb{E}[r]$.

For the decrease, take $0 < s < t$ and the positive quantity $Z = e^{-rs}$. The function $z \mapsto z^{t/s}$ is strictly convex, since $t/s > 1$. Then $\mathbb{E}[Z^{t/s}] > \mathbb{E}[Z]^{t/s}$, that is, $\mathbb{E}[e^{-rt}] > \mathbb{E}[e^{-rs}]^{t/s}$. Take the logarithm and divide by $-t$: $R(t) < R(s)$.

For the limit, with a finite number of values and the lowest of them $r_{\min}$, of probability $p$, we have $p\,e^{-r_{\min}t} \le \mathbb{E}[e^{-rt}] \le e^{-r_{\min}t}$. Hence $r_{\min} \le R(t) \le r_{\min} - \frac{\ln p}{t}$, and the last term goes to zero.
:::

Work out year 10 by hand. If the rate is 2%, one pound from year 10 is worth 0.8203 today. If it is 8%, it is worth 0.4632. With equal chances, the average is (0.8203 + 0.4632) ÷ 2 = 0.6418. The single rate that gives the same value over ten years is 4.54%, not 5%.

| Year | Value of 1 pound, at 2% | At 8% | Average of the two | Equivalent rate | Value at a fixed 5% |
|---|---|---|---|---|---|
| 1 | 0.9804 | 0.9259 | 0.9532 | 4.91% | 0.9524 |
| 10 | 0.8203 | 0.4632 | 0.6418 | 4.54% | 0.6139 |
| 30 | 0.5521 | 0.0994 | 0.3257 | 3.81% | 0.2314 |
| 50 | 0.3715 | 0.0213 | 0.1964 | 3.31% | 0.0872 |
| 100 | 0.1380 | 0.0005 | 0.0692 | 2.71% | 0.0076 |
| 200 | 0.0191 | 0.0000 | 0.0095 | 2.35% | 0.0001 |

```svg alt="Curve of the equivalent rate falling from 4.9% in year 1 to 4.54% in year 10, 3.31% in year 50, 2.71% in year 100 and 2.35% in year 200, approaching 2%" legenda="The equivalent rate starts near the average and falls towards the lowest one. The example gives equal chances to 2% and 8%. Each green dot comes from the table above."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><path d="M50.0 65.0L370.0 65.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="7 5"/><path d="M50.0 203.0L370.0 203.0" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="7 5"/><path d="M51.6 68.9L53.2 70.9L54.8 72.9L56.4 74.8L58.0 76.8L59.6 78.7L61.2 80.7L62.8 82.6L64.4 84.5L66.0 86.4L67.6 88.3L69.2 90.1L70.8 92.0L72.4 93.8L74.0 95.6L75.6 97.4L77.2 99.1L78.8 100.9L80.4 102.6L82.0 104.3L83.6 105.9L85.2 107.6L86.8 109.2L88.4 110.8L90.0 112.4L91.6 113.9L93.2 115.4L94.8 116.9L96.4 118.3L98.0 119.7L99.6 121.1L101.2 122.5L102.8 123.9L104.4 125.2L106.0 126.5L107.6 127.7L109.2 129.0L110.8 130.2L112.4 131.4L114.0 132.5L115.6 133.7L117.2 134.8L118.8 135.9L120.4 136.9L122.0 138.0L123.6 139.0L125.2 140.0L126.8 140.9L128.4 141.9L130.0 142.8L131.6 143.7L133.2 144.6L134.8 145.5L136.4 146.3L138.0 147.1L139.6 147.9L141.2 148.7L142.8 149.5L144.4 150.3L146.0 151.0L147.6 151.7L149.2 152.4L150.8 153.1L152.4 153.8L154.0 154.5L155.6 155.1L157.2 155.7L158.8 156.3L160.4 156.9L162.0 157.5L163.6 158.1L165.2 158.7L166.8 159.2L168.4 159.8L170.0 160.3L171.6 160.8L173.2 161.3L174.8 161.8L176.4 162.3L178.0 162.8L179.6 163.2L181.2 163.7L182.8 164.1L184.4 164.6L186.0 165.0L187.6 165.4L189.2 165.8L190.8 166.2L192.4 166.6L194.0 167.0L195.6 167.4L197.2 167.8L198.8 168.1L200.4 168.5L202.0 168.9L203.6 169.2L205.2 169.5L206.8 169.9L208.4 170.2L210.0 170.5L211.6 170.8L213.2 171.1L214.8 171.4L216.4 171.7L218.0 172.0L219.6 172.3L221.2 172.6L222.8 172.9L224.4 173.2L226.0 173.4L227.6 173.7L229.2 173.9L230.8 174.2L232.4 174.4L234.0 174.7L235.6 174.9L237.2 175.2L238.8 175.4L240.4 175.6L242.0 175.9L243.6 176.1L245.2 176.3L246.8 176.5L248.4 176.7L250.0 176.9L251.6 177.1L253.2 177.3L254.8 177.5L256.4 177.7L258.0 177.9L259.6 178.1L261.2 178.3L262.8 178.5L264.4 178.7L266.0 178.9L267.6 179.0L269.2 179.2L270.8 179.4L272.4 179.6L274.0 179.7L275.6 179.9L277.2 180.1L278.8 180.2L280.4 180.4L282.0 180.5L283.6 180.7L285.2 180.8L286.8 181.0L288.4 181.1L290.0 181.3L291.6 181.4L293.2 181.6L294.8 181.7L296.4 181.8L298.0 182.0L299.6 182.1L301.2 182.2L302.8 182.4L304.4 182.5L306.0 182.6L307.6 182.8L309.2 182.9L310.8 183.0L312.4 183.1L314.0 183.3L315.6 183.4L317.2 183.5L318.8 183.6L320.4 183.7L322.0 183.8L323.6 183.9L325.2 184.1L326.8 184.2L328.4 184.3L330.0 184.4L331.6 184.5L333.2 184.6L334.8 184.7L336.4 184.8L338.0 184.9L339.6 185.0L341.2 185.1L342.8 185.2L344.4 185.3L346.0 185.4L347.6 185.5L349.2 185.6L350.8 185.7L352.4 185.8L354.0 185.9L355.6 185.9L357.2 186.0L358.8 186.1L360.4 186.2L362.0 186.3L363.6 186.4L365.2 186.5L366.8 186.5L368.4 186.6L370.0 186.7" fill="none" stroke="#facc15" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" /><path d="M50 34V226H374" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="66" cy="86.4" r="5" fill="#34d399"/><circle cx="130" cy="142.8" r="5" fill="#34d399"/><circle cx="210" cy="170.5" r="5" fill="#34d399"/><circle cx="370" cy="186.7" r="5" fill="#34d399"/><text x="76" y="84.387" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">4.54%</text><text x="138" y="134.809" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">3.31%</text><text x="214" y="160.52" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">2.71%</text><text x="370" y="174.711" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">2.35%</text><text x="50" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="130" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">50</text><text x="210" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">100</text><text x="290" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">150</text><text x="370" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">200</text><text x="368" y="56" font-size="15" fill="#a9b7c6" text-anchor="end">average of the rates: 5%</text><text x="60" y="195" font-size="15" fill="#6aaeff" text-anchor="start">lowest possible rate: 2%</text><text x="212" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">years until the money arrives</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M51.6 68.9L53.2 70.9L54.8 72.9L56.4 74.8L58.0 76.8L59.6 78.7L61.2 80.7L62.8 82.6L64.4 84.5L66.0 86.4L67.6 88.3L69.2 90.1L70.8 92.0L72.4 93.8L74.0 95.6L75.6 97.4L77.2 99.1L78.8 100.9L80.4 102.6L82.0 104.3L83.6 105.9L85.2 107.6L86.8 109.2L88.4 110.8L90.0 112.4L91.6 113.9L93.2 115.4L94.8 116.9L96.4 118.3L98.0 119.7L99.6 121.1L101.2 122.5L102.8 123.9L104.4 125.2L106.0 126.5L107.6 127.7L109.2 129.0L110.8 130.2L112.4 131.4L114.0 132.5L115.6 133.7L117.2 134.8L118.8 135.9L120.4 136.9L122.0 138.0L123.6 139.0L125.2 140.0L126.8 140.9L128.4 141.9L130.0 142.8L131.6 143.7L133.2 144.6L134.8 145.5L136.4 146.3L138.0 147.1L139.6 147.9L141.2 148.7L142.8 149.5L144.4 150.3L146.0 151.0L147.6 151.7L149.2 152.4L150.8 153.1L152.4 153.8L154.0 154.5L155.6 155.1L157.2 155.7L158.8 156.3L160.4 156.9L162.0 157.5L163.6 158.1L165.2 158.7L166.8 159.2L168.4 159.8L170.0 160.3L171.6 160.8L173.2 161.3L174.8 161.8L176.4 162.3L178.0 162.8L179.6 163.2L181.2 163.7L182.8 164.1L184.4 164.6L186.0 165.0L187.6 165.4L189.2 165.8L190.8 166.2L192.4 166.6L194.0 167.0L195.6 167.4L197.2 167.8L198.8 168.1L200.4 168.5L202.0 168.9L203.6 169.2L205.2 169.5L206.8 169.9L208.4 170.2L210.0 170.5L211.6 170.8L213.2 171.1L214.8 171.4L216.4 171.7L218.0 172.0L219.6 172.3L221.2 172.6L222.8 172.9L224.4 173.2L226.0 173.4L227.6 173.7L229.2 173.9L230.8 174.2L232.4 174.4L234.0 174.7L235.6 174.9L237.2 175.2L238.8 175.4L240.4 175.6L242.0 175.9L243.6 176.1L245.2 176.3L246.8 176.5L248.4 176.7L250.0 176.9L251.6 177.1L253.2 177.3L254.8 177.5L256.4 177.7L258.0 177.9L259.6 178.1L261.2 178.3L262.8 178.5L264.4 178.7L266.0 178.9L267.6 179.0L269.2 179.2L270.8 179.4L272.4 179.6L274.0 179.7L275.6 179.9L277.2 180.1L278.8 180.2L280.4 180.4L282.0 180.5L283.6 180.7L285.2 180.8L286.8 181.0L288.4 181.1L290.0 181.3L291.6 181.4L293.2 181.6L294.8 181.7L296.4 181.8L298.0 182.0L299.6 182.1L301.2 182.2L302.8 182.4L304.4 182.5L306.0 182.6L307.6 182.8L309.2 182.9L310.8 183.0L312.4 183.1L314.0 183.3L315.6 183.4L317.2 183.5L318.8 183.6L320.4 183.7L322.0 183.8L323.6 183.9L325.2 184.1L326.8 184.2L328.4 184.3L330.0 184.4L331.6 184.5L333.2 184.6L334.8 184.7L336.4 184.8L338.0 184.9L339.6 185.0L341.2 185.1L342.8 185.2L344.4 185.3L346.0 185.4L347.6 185.5L349.2 185.6L350.8 185.7L352.4 185.8L354.0 185.9L355.6 185.9L357.2 186.0L358.8 186.1L360.4 186.2L362.0 186.3L363.6 186.4L365.2 186.5L366.8 186.5L368.4 186.6L370.0 186.7"/></circle></svg>
```

Over ten years there is almost no difference. Over a hundred, using a fixed 5% gives a value nine times smaller than the honest average. The reason is intuitive once seen: in the high-rate scenarios the distant future is worth close to zero, and what is left in the average are the low-rate scenarios.

The argument is Martin Weitzman's, and thirteen economists, among them Kenneth Arrow and Weitzman himself, examined it at length. They concluded that the reasons for a rate that falls over time are strong, on one condition: the uncertainty about the rate must *persist* through time. If each year were a new and independent draw, the equivalent rate would stay constant [@arrow2014, p. 147, 157]. The United Kingdom applies the idea: 3% up to year 30, 2.5% from 31 to 75 and 2.25% after that [@greenbook2026desconto, item 3.8].

There is a cost. If the table is not updated, a project approved today may be turned down ten years from now although nothing has changed, because the distant year has come closer and now uses the high rate [@arrow2014, p. 160].

For a five-year system, forget all of this. It is another matter in infrastructure, climate, pensions and keeping data for decades.

## What the formula does not ask: who is at each date
Discounting at 8.5% makes a harm of 1,000 sixty years from now weigh 7 today. The sum is right. The question is whether it is the sum you wanted to do. Between a person and herself next year, the rate stands for a preference. Between one generation and another, it stands for a decision taken by people who will not pay.

Economists themselves are divided. Many of the thirteen authors cited agree with Frank Ramsey, for whom it is ethically indefensible to give less weight to someone's wellbeing because they were born later. Others recall that this is a personal belief, and that society may think differently [@arrow2014, p. 152].

A 2026 dissertation from the University of Brasília, by Fabiana Gomes de Campos, tests a way in between: one rate for ordinary flows and another, lower, for environmental goods. In the case study of a railway between Açailândia and Vila do Conde, the NPV of 5.76 billion reais at 8.5% for everything rises to 5.97 billion when environmental benefits use 2% [@campos2026, p. 78]. The difference is 3.6%. The project would pass anyway, and the author says so: the point is to represent value better, not to rescue a project [@campos2026, p. 79]. The UK government rejects this path and prefers to correct the future *price* of the environmental good, keeping the rate [@greenbook2026desconto, item 3.3]. The two methods may reach the same place; the second makes the assumption more visible.

Inside a company, the same question is smaller and still there. A project that saves money today and leaves a fragile system for the team of 2032 has a high NPV. The people who will work there in 2032 are not in the meeting.

## The right criterion, with people around it
Suppose that everyone in the company can calculate an NPV. Will it choose the projects with the highest NPV? Elazar Berkovitch and Ronen Israel gave an article a provocative title: why the NPV criterion does not maximise NPV. The argument is about information and self-interest. The person proposing knows the project better than the person approving, and may prefer projects larger than the ideal, because commanding more money brings prestige. Under those conditions, the authors show with a model, approving by reported NPV leads to inefficient choices, and other criteria may do better [@berkovitch2004].

It is a theoretical result, not a measure of how often this happens. But it describes something you will recognise: the rate is public, so the adjustment moves to the flows. If the rule is "it passes with a positive NPV at 14%", many projects appear with an NPV a little above zero at 14%.

Three defences cost little:

- **Separate those who estimate from those who gain from approval.** Ask someone outside the department to redo the three largest flows without seeing the originals.
- **Look at the distribution, not the single case.** Plot the NPVs approved in the last year. A pile-up right above zero is a sign, though not proof, that the numbers were fitted to the ruler.
- **Check afterwards.** A review one year after delivery changes what is promised in the next request. It only works if it admits error without punishment. Punishing people for a wrong estimate teaches them to promise little and hide a lot.

The last condition also matters for fairness. Projects from less powerful departments are often questioned more strictly than the board's own. One list of questions for everyone, filled in before the discussion, reduces that difference.

## When NPV is not the tool
- **The law requires it.** There is no "do not comply" version with an NPV. Compare the present value of the *costs* of the ways to comply and choose the lowest.
- **The value lies in learning.** A pilot may have a negative NPV and be excellent, because it buys the right to decide better. See [aula:opcoes].
- **The budget is fixed and the projects are many.** Individual NPV stops deciding, and the question becomes which combination fits. See [aula:portfolio].
- **The benefits have no honest price.** People's safety, reputation, access. Forcing a value in money gives false precision. Show the NPV of what can be measured and, beside it, what was left out, in its own units.

# agora
## Exercises, from warm-up to qualifying exam

::: exercicio 1. A sum by hand
A library buys a self-service system for 300 and saves 120 a year for three years. The rate is 8%. Work out the NPV and the lowest yearly saving that justifies the purchase.
:::

::: solucao
The instalments are worth 111.1, 102.9 and 95.3. The total is 309.3 and the NPV is 9.3.

The minimum saving is proportional: $120 \times 300 / 309.3 = 116.4$ a year. The margin is 3%. If the estimate of the saving has an error of 10% either way, the positive NPV does not say much.
:::

::: exercicio 2. The contract with no indexation
A service brings in 100 a year for four years under a contract with **no indexation**. It costs 320 today. The required real rate is 6% and expected inflation is 5%. A colleague discounted at 6% and got 26.5. Was she right?
:::

::: solucao
No. The amount of 100 is fixed in the money of its time, and is therefore nominal. The nominal rate is $1.06 \times 1.05 - 1 = 11.3\%$. The NPV is −11.7.

By the other path, convert each 100 into today's money, $100/1.05^t$, and discount at 6%. The result is the same, −11.7. The 26.5 would hold only if the contract were indexed to inflation every year. **Indexation is worth 38.2 here.** That is a useful number to take into the negotiation.
:::

::: exercicio 3. Two departments, one rate
A company uses 12% for everything. New business carries a risk that would call for 16%, and infrastructure 9%. Each brings a one-year project that costs 1,000. The first returns 1,140 and the second 1,100. What does the company decide, and what should it decide?
:::

::: solucao
| Project | NPV at 12% | Decision | NPV at its own rate | It should |
|---|---|---|---|---|
| new business | 17.9 | approves | −17.2 | turn it down |
| infrastructure | −17.9 | turns down | 9.2 | approve |

Both decisions are reversed. The cost of the error is $17.2 + 9.2 = 26.4$, in two small projects. There is also an argument on the other side: with rates by department, each one starts fighting for its own rate. That is why the band must be set by someone who is not asking for the money, and before the projects.
:::

::: exercicio 4. The cost that improves the project
A new system requires, at the end, switching off the old one for an uncertain amount, 1,320 on average. Someone proposes "using a higher rate, because this cost is risky". Explain the mistake and propose the right adjustment.
:::

::: solucao
A higher rate divides the future cost by a larger number. The cost becomes smaller on paper, and the project improves for being more uncertain. It is Beedles's paradox [@beedles1978, p. 174].

The right adjustment acts on the flow. If there is a 30% chance that the switch-off will cost 2,000 instead of 1,028, the average is already 1,320. Someone averse to risk uses an amount *above* 1,320, for example what a firm would charge to take on the job at a fixed price, and discounts it at the rate with no added premium.
:::

::: exercicio 5. Prove the switching point
A project costs $C$ and generates receipts with present value $B$, all proportional to an adoption factor $a$, with $a = 1$ in the plan. Show that the NPV is zero at $a^* = C/B$ and that the same project can bear a cost overrun of $B/C - 1$. Apply this to Aurora.
:::

::: solucao
With adoption $a$, the NPV is $aB - C$, which is zero at $a^* = C/B$. With cost $(1+e)C$, the NPV is $B - (1+e)C$, which is zero at $e^* = B/C - 1$. So $1 + e^* = 1/a^*$: the two margins are the same information.

At Aurora, $a^* = 500/497.4 = 1.005$. The project needs 100.5% of the planned adoption, and the cost margin is −0.5%. A project that only works with adoption above plan has failed before any discussion about the rate.
:::

::: exercicio 6. How much of the value comes after the end
A fictional start-up presents a flow of 100 in year 1, growth of 4% for ever and a rate of 12%. The value is 1,250. An investor asks to redo it assuming that growth lasts only five years and that the flow then shrinks by 10% a year. What is it worth now?
:::

::: solucao
The first five flows are 100, 104, 108.2, 112.5 and 117.0. Discounted at 12%, they add up to 387.0.

The flow in year 6 is $117.0 \times 0.9 = 105.3$. Seen from year 5, the rest is worth $105.3/(0.12+0.10) = 478.6$. Brought back to today, $478.6/1.12^5 = 271.6$.

The total is 658.6, or 47% less. The company is the same in the five years that anyone can discuss. The whole difference lies in one sentence about what happens afterwards.
:::

::: exercicio 7. Two settlements for the same person
A person would receive 3,000 a month. The company offers a lump sum with "the standard 30% cut". Compare it with the present value at 0.5% a month for someone with 5, 12 and 30 years ahead. Who loses with the standard cut? (Fictional amounts; this is not a legal calculation.)
:::

::: solucao
| Time | Plain sum | With a 30% cut | Present value |
|---|---|---|---|
| 5 years | 180,000 | 126,000 | 155,177 |
| 12 years | 432,000 | 302,400 | 307,424 |
| 30 years | 1,080,000 | 756,000 | 500,375 |

With 5 years, the person loses 29 thousand. With 12, the two almost match. With 30, the standard cut pays 256 thousand more than the formula. A company that does the sum knows when to offer the percentage and when to ask for the formula. Someone who does not do it accepts whatever comes. The gap in information settles the agreement before the law does.
:::

## A case with more than one defensible answer

::: exercicio 8. The Serra Alta co-operative's platform
The co-operative is fictional and the amounts, in thousands of pounds, were invented. The team proposes an ordering platform that costs 2,400 today and brings gains of 500, 900, 1,100, 1,100 and 900 in years 1 to 5, **at today's prices**. This is what is on the table:

- Finance gives a nominal rate of 14% and expected inflation of 4.5%.
- The team worked out the NPV at 14% on the amounts at today's prices and got 592.
- A consultancy used 9% on the same amounts and got 1,030.
- Operations warns that nobody included 150 a year, at today's prices, to run the platform.
- In the co-operative's last six projects, the final cost was on average 30% higher than approved. There are only six.
- The sales director says that adoption in the first year was optimistic, without saying by how much.

Write the recommendation on one page. Say which number is yours, what would make it change and what condition you would impose.
:::

::: solucao
**First, the rulers.** The team discounted real amounts at a nominal rate, which punishes the project. The real rate is $1.14/1.045 - 1 = 9.1\%$. The consultancy came close to the right ruler, with some rounding. The consistent NPV of the plan is 1,021.

**Next, what was missing.** With operations included, the gains fall to 350, 750, 950, 950 and 750, and the NPV falls to 439.

**Finally, the track record.** With cost 15% higher, the NPV is 79. With 30%, it is −281. The switching point is close to 18%.

| Scenario, with operations included | NPV |
|---|---|
| cost as approved | 439 |
| cost 15% higher | 79 |
| cost 30% higher | −281 |

There are at least three defensible answers:

1. **Turn it down as it stands.** The track record is the best evidence available, and with it the project destroys value.
2. **Approve a first stage** that costs little and answers the doubts about cost and adoption, with a written stopping rule. You need to show that the stage really does inform.
3. **Approve with a fixed price.** If the supplier takes on the overrun above 15%, the risk that sinks the project changes hands. You need to check that the supplier is able to pay.

What is *not* defensible: choosing between 592 and 1,030 because one is more pleasing, averaging the two, or ignoring the six projects because they are few. Six observations are weak, and the alternative is none.

**How to mark it.** Two points for each item: identifies the mix of real and nominal and corrects it; includes operations; uses the track record and states that the sample is small; works out the switching value; recommends with a condition that can be checked and a date. Two points are lost for presenting an NPV with no range.
:::

## To use on Monday: the rate card
Copy it and fill it in for your next study. It fits on half a page, and each line answers one failure from this lesson.

| Question | Example filled in (fictional) | Failure it prevents |
|---|---|---|
| What is the rate and who set it? | 14% a year, finance | rate chosen by the project |
| On what date? When does it expire? | March; valid until next March | rate that nobody updates |
| Real or nominal? Before or after tax? | nominal, after tax | swapped rulers |
| What kind of risk is it for? | internal systems we already know | one rate for everything |
| Where did each large risk go in? | adoption: flow; exchange rate: flow; market: rate | double counting |
| Are the flows a target or an average? | average of three scenarios, weighted | optimism |
| What value of each assumption brings the NPV to zero? | adoption at 87%; cost 18% higher | NPV with no range |
| What was left out, and in what unit? | the public's waiting time, in minutes | false precision |

If the company has nobody in finance, start by asking the person who does the accounts what the most expensive loan the company has today costs. A project that earns less than that loses to paying off the debt. This lesson teaches the reasoning and does not replace advice from a qualified professional on your case.

## A small piece of research you can do
**Question.** In one organisation, does the approved NPV of projects come true? Is the gap larger when there was more competition for the money?

**Method.** Gather 20 to 40 projects that ended at least a year ago. For each one, record the NPV on the day of approval, the number of proposals in the same round, the final cost and the best current estimate of the gains. Recalculate the NPV at the original rate, to isolate the error in the flows.

**Analysis.** Compare the average gap with zero and with what the optimiser's curse predicts for that number of proposals. Show every point on a chart, because the average misleads when there is a long tail.

**Threats to validity.** Cancelled projects vanish from the files, and they are the worst ones. The gains are estimated by those who promised them. The proposals turned down have no outcome to compare. Twenty cases cannot measure a tail.

**Care.** The study is about the estimating process, not about people. Agree this in writing before you ask for the data, or nobody will hand over an honest number again.

# lembrar
## Where the discussion is open

::: aberto Why do companies require twice the cost of capital?
The data from Jagannathan and colleagues points to a shortage of people and attention [@jagannathan2016]. That from Gormsen and Huber shows rates that move slowly, and links the gap to market power and risk [@gormsen2025]. The explanations do not exclude each other. **How to investigate:** follow the same company before and after a squeeze on staff that has nothing to do with interest rates, such as a legal change in the sector. **Threat:** those who lose people also change projects. **What would change the conclusion:** rates that fall when there is spare capacity, with no change in the cost of money.
:::

::: aberto A single rate for a whole government?
The United Kingdom recognises that different projects would, in theory, have different risk premiums, and still requires a single one [@greenbook2026desconto, item 3.6]. Brazil's audit court criticised the lack of distinction in railways [@tcu2022]. One side protects against a rate made to measure; the other against systematic error. **How to investigate:** recalculate a portfolio of public projects already appraised with both methods and count how many decisions are reversed. **Threat:** the flows on file may have been built to suit the rate of the time.
:::

::: aberto What do Brazilian companies do today?
The two national surveys we read use data from 2005 and from 2013 and 2014. We did not find, in this search, a more recent repetition with a similar sample. The questionnaire by Benetti, Terra and Decourt is translated and validated, and the authors opened their data [@benetti2022, p. 2-3]. **How to investigate:** repeat it with medium-sized companies, which are the majority and answer less. **Threat:** those who answer a survey about NPV tend to use NPV.
:::

## What would make this lesson change its mind
Three statements here are more fragile than they look.

**"The single rate distorts investment."** The best evidence is observational, from one country and from conglomerates. A company that began using risk-based rates in some divisions, chosen at random, would give a cleaner answer. We do not know of such an experiment.

**"The tail of technology projects is so long that the variance does not exist."** This depends on fitting a curve to the extreme cases, which are few. The study itself shows that the exponent changes with the point at which you start counting the tail [@flyvbjerg2022, p. 620].

**"NPV is the right ruler."** It is, when there is an alternative of similar risk and credit in both directions. John Graham reports that, in practice, finance directors trust their own projections for only the next two years, on average, and that this pushes them towards short projects [@graham2022]. If the year 5 flow is a hunch, a rigorous rate decorates a guess. The honest response is to shorten the commitment, not to add decimal places.

## If you keep three questions
1. **What kind of number is this?** Real or nominal, target or average, before or after tax.
2. **Who chose the rate, and when?** If it was the person asking for the money, or if nobody remembers, the sum has not started yet.
3. **What has to be true for this to come to zero?** The answer is what the team should go and check.

The rate that brings the NPV to zero seems to answer the third question on its own. In [aula:tir] you will see when it answers and when it misleads.
