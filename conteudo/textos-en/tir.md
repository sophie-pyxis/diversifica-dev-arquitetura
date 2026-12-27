# ideia
## IRR is the interest the project pays on what is still inside it
"The rate that brings NPV to zero" is a correct definition, and a silent one. It does not say what the rate measures. There is a second way to define it, equivalent, that explains almost every mistake in this lesson.

::: definicao Internal rate of return
A project has flows $f_0, f_1, \dots, f_n$. A rate $\rho > -1$ is an internal rate of return if
$$ \sum_{t=0}^{n} \frac{f_t}{(1+\rho)^t} = 0 $$
Equivalently, define the balance $S_0 = -f_0$ and $S_t = S_{t-1}(1+\rho) - f_t$. Then $\rho$ is an IRR if and only if $S_n = 0$.
:::

::: demonstracao The two definitions coincide
Unrolling the recurrence, $S_n = -\sum_{t=0}^{n} f_t (1+\rho)^{n-t} = -(1+\rho)^n \sum_{t=0}^{n} f_t(1+\rho)^{-t}$. Since $(1+\rho)^n > 0$, the final balance is zero exactly when the NPV is zero.
:::

Read the balance as a loan account. You hand 1,000 to the project. Each year it owes you interest on what it has not yet returned, and what it pays reduces the debt. The IRR is the interest rate that makes this account close at zero on the last day. The table shows an ordinary project, with receipts of 600 and 550, and Folha Nova's sorting line.

The new balance is the old one plus interest, minus what the project paid.

| End of year | Ordinary project, at 10% | Folha Nova, at 10% | Folha Nova, at 20% |
|---|---|---|---|
| today | 1,000 | 1,000 | 1,000 |
| 1 | 1,000 + 100 − 600 = 500 | 1,000 + 100 − 2,300 = −1,200 | 1,000 + 200 − 2,300 = −1,100 |
| 2 | 500 + 50 − 550 = 0 | −1,200 − 120 + 1,320 = 0 | −1,100 − 220 + 1,320 = 0 |

In the ordinary project, the balance starts at 1,000, falls to 500 and reaches zero. The money is always *inside* the project, and 10% is its yield. Notice the base: 10% of 1,000 in the first year and 10% of **500** in the second. The IRR is not the yield on 1,000 for two years.

At Folha Nova, the balance goes **negative** in the middle. After the receipt of 2,300, you are the one holding the project's money, kept to pay for the dismantling. In year 1 you were an investor; in year 2, a debtor. A single rate is playing two opposite roles: a yield, which you want high, and the cost of a loan, which you want low. That is why "is the IRR higher than required?" loses its meaning.

```svg alt="Two bar charts of the balance, at a rate of 10%. Ordinary project: 1,000, 500 and 0. Folha Nova: 1,000, minus 1,200 and 0" legenda="One rate, two roles. Each bar is the balance at the end of the year, at 10%. Green: the project owes you. Red: you are holding money that will have to go back to the project. In the ordinary project the colour never changes, and the IRR is a yield. At Folha Nova it changes, and the same rate becomes a cost."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="96" y="22" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">ordinary project</text><path d="M8 120H184" stroke="#a9b7c6" stroke-width="2"/><rect x="18" y="57" width="40" height="63" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="38" y="49" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1,000</text><text x="38" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">start</text><rect x="76" y="88.5" width="40" height="31.5" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="96" y="80.5" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">500</text><text x="96" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">year 1</text><text x="154" y="112" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">0</text><text x="154" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">year 2</text><text x="300" y="22" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Folha Nova</text><path d="M212 120H388" stroke="#a9b7c6" stroke-width="2"/><rect x="222" y="57" width="40" height="63" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="242" y="49" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1,000</text><text x="242" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">start</text><rect x="280" y="120" width="40" height="75.6" rx="4" fill="#40202a" stroke="#fb8b8b" stroke-width="2" /><text x="300" y="213.6" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">−1,200</text><text x="300" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">year 1</text><text x="358" y="112" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">0</text><text x="358" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">year 2</text><rect x="24" y="254" width="14" height="12" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="44" y="265" font-size="15" fill="#e6edf3" text-anchor="start">project owes you</text><rect x="212" y="254" width="14" height="12" rx="4" fill="#40202a" stroke="#fb8b8b" stroke-width="2" /><text x="232" y="265" font-size="15" fill="#e6edf3" text-anchor="start">you owe</text></svg>
```

## Three authors, three rates with the same nickname
The idea has more than one parent, and they did not say the same thing.

**Irving Fisher**, in 1930, dealt with the rate that equalises the present value of *two alternatives*. He called it the rate of return over cost. His question was comparative: how much does it earn to swap one use of the land for another [@fisher1930]?

**John Maynard Keynes**, in 1936, defined the marginal efficiency of capital as the rate that equates the present value of an asset's expected returns with the price of producing it. He claimed that his definition was identical to Fisher's [@keynes1936].

**Simon Keane**, in his 1975 thesis, disagrees that they are identical. Keynes's rate looks inside one project; Fisher's compares two [@keane1975, p. 11].

The difference looks like a historian's detail and is the key to the part "Your turn" of this lesson. The IRR of each project, 50% and 30%, is Keynes's. The IRR of the *extra* money, 27.8%, is Fisher's. The first cannot choose between two projects; the second can.

## You may already have signed a contract with an IRR in it
In Brazil, every loan to a person or a small business must state its **total effective cost**, known as CET. It is an internal rate of return, seen from the side of the person who pays. National Monetary Council Resolution 4,881, from 2020, equates the amount released, net of fees charged up front, with the payments discounted by calendar days over 365, with fees, taxes and insurance included [@cmn4881, arts. 3 and 4]:
$$ \sum_{j=1}^{N} \frac{FC_j}{(1+\mathrm{CET})^{(d_j-d_0)/365}} - FC_0 = 0 $$

Here is an invented case: 10 thousand in twelve payments, with interest of 2% a month, a fee of 350 and insurance of 25 a month.

Take it in parts. The payment that clears 10 thousand in twelve months, at 2% a month, is 945.60. With insurance, 970.60. Because of the fee, the person does not receive 10 thousand: they receive 10,000 − 350 = 9,650. The money is released on 15 January, and the payments fall due on the 15th of each month, starting in February.

What is missing is the rate at which the twelve payments, brought back to the day of release, add up to 9,650. The first waits 31 days: at 43.13% a year, it is worth 970.60 ÷ 1.4313 raised to 31/365, which gives 941.5. The others wait longer. The spreadsheet does this sum for each payment, and you try the rate.

| Rate tried, per year | Sum of the payments, on the day of release | What to conclude |
|---|---|---|
| 26.82%, the advertised 2% a month | 10,270 | above 9,650: the rate is higher |
| 40% | 9,759 | still above |
| 45% | 9,587 | below: the rate is lower |
| 43.13% | 9,650 | we have found the effective cost |

The advertisement says 2% a month, or 26.8% a year. The effective cost is 43.1%. Here the IRR shines, and it is worth understanding why: the outstanding balance has the same sign from start to finish, there is only one solution, and the offers being compared usually have the same amount and length. **The conditions that make the IRR reliable are those of an ordinary loan.** The rest of the lesson shows what happens when they are missing.

## Every IRR has a period and a currency, and hardly ever says so
An IRR is per month, per quarter or per year, depending on the gap between the flows. Multiplying by twelve does not convert it: 2% a month is $1.02^{12} - 1 = 26.8\%$ a year, not 24%. The rule on CET closes this gap by requiring a yearly rate and time in days. A project slide has no such rule, so ask.

Inflation creates a second ambiguity. If the flows are at today's prices, the IRR is real. If they include price rises, it is nominal.

::: teorema Real IRR and nominal IRR
Let $\pi > -1$ be constant annual inflation, $f_t$ the flow at today's prices and $F_t = f_t(1+\pi)^t$ the same flow at the prices of its time. If $\rho$ is an IRR of $f$, then $(1+\rho)(1+\pi) - 1$ is an IRR of $F$.
:::

::: demonstracao
$\displaystyle\sum_t \frac{F_t}{[(1+\rho)(1+\pi)]^t} = \sum_t \frac{f_t(1+\pi)^t}{(1+\rho)^t(1+\pi)^t} = \sum_t \frac{f_t}{(1+\rho)^t} = 0.$
:::

With inflation of 4.5%, a real IRR of 8% is the same thing as a nominal one of 12.9%. In a meeting, "8%" seems to fail against a nominal requirement of 11%, and the project passes comfortably. The opposite also happens, and more often: the nominal IRR, being larger, is the one that goes on the slide.

## Neighbours with similar names
**Required rate**, or hurdle rate: it comes from outside the project. It is the ruler, the subject of [aula:vpl].

**Modified IRR**: the IRR of a flow you altered before calculating. It is in "Line by line".

**Return on investment**: gain divided by cost, without dates. It is in [aula:payback].

**Growth rate of an investment**: it matches the IRR only when nothing goes in or out along the way.

# imagine
The ball at the window is right to show that two answers can be correct at once. Nobody got the sum wrong; it was the question "at what moment?" that assumed there was only one.

It misleads in three ways. First, the ball's two moments are equally real, and one of the rates may have no useful reading. A thesis from PUC-Rio analyses an oil field with an abandonment cost at the end and finds two rates: 18.4% and **minus** 20.6% a year [@sampaio2014, p. 129]. The second solves the equation and helps nobody decide.

Second, the ball always passes the window if it goes high enough. A project may have no IRR at all. A service that charges in advance and never needs investment has only receipts, and no rate brings a sum of positive numbers to zero.

Third, the picture suggests that the problem is the curve of the ball. The most expensive mistake in practice happens with well-behaved flows, with a single IRR, when someone compares two percentages of different sizes. In that case there is no curve to warn you.

# preveja
## Counting the signs warns you, but raises the alarm too often
The rule people are taught is to count the changes of sign in the flow. Descartes's rule guarantees that the number of IRRs above −100% is no greater than the number of changes. Two changes, at most two rates. Many people read "at most" as "probably", and then discard the IRR for no reason.

There is a better test, also done in your head: add up the flows without discounting.

::: teorema Two changes and a positive sum
If $f_0 < 0$, the flow changes sign once or twice and the plain sum $\sum f_t$ is positive, then there is exactly **one** positive IRR.
:::

::: demonstracao
Write $x = 1/(1+\rho)$ and $P(x) = \sum f_t x^t$. Positive rates correspond to $0 < x < 1$. At the ends, $P(0) = f_0 < 0$ and $P(1) = \sum f_t > 0$. A polynomial that starts negative and ends positive crosses zero an odd number of times in the interval, counting repetitions. By Descartes's rule, there are at most two positive roots. Odd and at most two: exactly one.
:::

The result is attributed to William Jean, from 1968, in a review by Magni [@magni2016, p. 6]. Apply it to Folha Nova: $-1{,}000 + 2{,}300 - 1{,}320 = -20$. The sum is **negative**, and the test gives no guarantee. If dismantling cost 1,250 instead of 1,320, the sum would be 50 and there would be a single positive IRR, despite the two changes of sign.

Keep the short version: **two changes with a positive sum are no cause for worry. Two changes with a negative sum call for the whole curve.**

## The test for flows with many changes: add as you go
Projects with refurbishments along the way change sign several times. There is a test that covers most of them.

::: teorema Norstrøm
Let $X_t = f_0 + f_1 + \dots + f_t$ be the cumulative flow, with $X_0 < 0$ and $X_n > 0$. If the sequence $X_0, \dots, X_n$ changes sign only once, there is a single positive IRR $\rho$, and $\mathrm{NPV}(r) > 0$ if and only if $r < \rho$, for $r > 0$.
:::

::: demonstracao
With $x = 1/(1+r)$ and $0<x<1$, sum by parts:
$$ \sum_{t=0}^{n} f_t x^t = (1-x)\sum_{t=0}^{n-1} X_t x^t + X_n x^n = (1-x)\sum_{t=0}^{\infty} X_t x^t $$
where $X_t = X_n$ for $t > n$. The sign of the NPV is the sign of the series. Let $m$ be the first index from which $X_t \ge 0$, and divide the series by $x^m > 0$:
$$ g(x) = \sum_{t<m} X_t\,x^{-(m-t)} + \sum_{t\ge m} X_t\,x^{t-m} $$
In the first sum, $X_t \le 0$ and $x^{-(m-t)}$ falls as $x$ grows, so each term grows or stays the same. In the second, $X_t \ge 0$ and each term also grows or stays the same. Since $X_0 < 0$ and $X_n > 0$, $g$ is strictly increasing. As $x \to 0$, $g \to -\infty$; as $x \to 1$, $g \to +\infty$. Hence there is a single zero $x^*$, and $g > 0$ for $x > x^*$, that is, for $r < \rho = 1/x^* - 1$.
:::

The result is Carl Norstrøm's, from 1972, in the same review [@magni2016, p. 6]; the proof is the lesson's own. An example: the flow −100, 50, −20, 90, 40 changes sign three times. The cumulative flow is −100, −50, −70, 20, 60, which changes once. There is one positive IRR, 19.6%, and you can compare it with the required rate without fear.

## A percentage persuades more than the same fact in absolute numbers
Why does 50% of 10 thousand look better than 30% of 100 thousand? We did not find, in this search, a published and open experiment comparing IRR and NPV with managers making the decision. Medicine has the twin case, and it is well studied.

A medicine that reduces the risk of a heart attack from 2% to 1% can be described in two ways. "It halves the risk" is the relative reduction. "It prevents one heart attack for every hundred people treated" is the absolute one. Both sentences tell the truth. A Cochrane systematic review, led by Elie Akl, gathered 35 studies with health professionals and consumers. The relative format was not better *understood* than the absolute one. But the effect looked **larger** and the message was more **persuasive**, with a standardised difference of 0.66 and a 95% interval from 0.51 to 0.81 [@akl2011].

The parallel is ours: IRR is to NPV as the relative reduction is to the absolute one. The first two hide the base; the last two show it. The same review teaches caution. None of the studies involved policy makers, and evidence was still missing on changes in *behaviour*, as opposed to impressions [@akl2011]. What you can take into the room is the practice medicine adopted to protect itself: **show both numbers together, with the base beside them.**

## How often the problem really appears
For this lesson, we drew projects with six years of life and a final cost that goes from zero to 80% of everything received. We then counted how many rates bring the NPV to zero between 0% and 200%.

Before the draw, see what the final cost does to a single project. It costs 1,000 and earns 300 a year for five years, 1,500 in all. The final cost arrives in year 6. The table gives the NPV.

| Final cost | NPV at 0% | At 5% | At 10% | At 15% | At 20% | Rates that bring it to zero |
|---|---|---|---|---|---|---|
| none | 500 | 299 | 137 | 6 | −103 | one, a little above 15% |
| 300, or 20% of receipts | 200 | 75 | −32 | −124 | −203 | one, between 5% and 10% |
| 600, or 40% of receipts | −100 | −149 | −201 | −254 | −304 | none |

The whole curve falls. It crosses zero once or already starts below it. To cross twice, it would have to start negative, rise and fall again, as at Folha Nova.

Now the draws: a thousand projects for each final cost, with five receipts of between 100 and 500 each.

| Final cost, as a share of receipts | No rate | One rate | Two rates |
|---|---|---|---|
| 0% | 2.5% | 97.5% | 0% |
| 20% | 19.2% | 80.8% | 0% |
| 40% | 74.8% | 25.2% | 0% |
| 60% | 100% | 0% | 0% |
| 80% | 100% | 0% | 0% |

None of the five thousand has two. The projects go from "one rate" to "no rate" as the final cost grows, without stopping in between. The design of the draws affects the result: receipts spread out, a fixed initial cost, a single cost at the end. But it agrees with what Moshe Ben-Horin and Yoram Kroll concluded by another route. For them, multiple IRRs are rare and require unrealistic swings in the flow, which may explain why practice lives well with the IRR [@benhorin2012].

The counterpoint is in the PUC-Rio thesis: in oil, the abandonment cost can be enormous, and two rates appear [@sampaio2014, p. 129]. **The risk belongs to the sector, not to the mathematics.** Mining, energy, landfill, contracts with exit fees and migrations with an expensive switch-off deserve the whole curve. A software subscription with a set-up cost, hardly ever.

## The technology case where both rates appear: paying to bring something forward
There is a common exception, and it does not look like one. A migration will save 100 in year 2. Someone proposes paying 21 today, for extra staff, so that the saving arrives in year 1.

The saving does not grow; it changes date. The flow of the *decision to bring it forward* is the difference between the two plans: −21 today, +100 in year 1 and −100 in year 2. There are two changes of sign, and the sum is −21. The sum test has already switched the light on.

Solving $-21 + 100x - 100x^2 = 0$ gives $x = 0.7$ and $x = 0.3$, that is, IRRs of **42.9%** and **233.3%**. The spreadsheet shows the first. Against a requirement of 12%, 42.9% looks excellent.

The NPV at 12% is $-21 + 89.3 - 79.7 = -11.4$. The proposal destroys value. The sum makes sense without a formula: receiving 100 a year earlier, when money earns 12%, is worth about 10, not 21. Bringing it forward would only pay off if money earned more than 42.9% a year. **Here the IRR reads backwards**: it is the rate *above which* it is worth doing.

Every proposal of the kind "spend more to receive earlier" has this shape. Any value it brings *beyond* the earlier date, such as leaving a risk behind or arriving before a competitor, needs its own number in the flow. That is the subject of [aula:atrasocusto].

# rodar
## The spreadsheet returns one of the answers and does not say there was another
There is no general formula for the IRR of a long project. The spreadsheet searches: it starts from a guess, works out the NPV and the slope of the curve, walks towards zero and repeats. Excel's function runs a search of this kind. Its documentation says that it starts from the guess, uses 10% when nobody gives one, tries 20 times and returns an error if it does not reach a stable answer [@exceltir].

Follow the search at Folha Nova, starting from 0%. The NPV there is −20, and the curve rises by 3.4 for each point on the rate. To reach zero at that pace, 20 ÷ 3.4 = 5.9 points are missing. A search of this kind walks to 5.9%, measures again and repeats, until the step is tiny.

| Guess | First steps of the search | IRR on the screen |
|---|---|---|
| 0% | 5.9%, 8.9%, 9.9%, 10.0% | 10% |
| 10% | already at zero | 10% |
| 14% | −1.2%, 5.2%, 8.6%, 9.8%, 10.0% | 10% |
| 16% | 25.9%, 21.3%, 20.1%, 20.0% | 20% |
| 30% | 22.6%, 20.4%, 20.0% | 20% |

Look at the guesses of 14% and 16%. They are neighbours, and they end at different answers. Near the top the curve is almost flat, and a step taken there goes a long way.

With a guess below the top of the curve, out comes 10%. Above it, 20%. The screen shows a number with decimal places, and no warning. Two people with the same spreadsheet and different guesses take different IRRs to the same meeting.

Three habits solve this:

1. Put the NPV at five rates beside the IRR, from zero to twice the required one.
2. Calculate the IRR with two guesses far apart. If it changes, there is more than one.
3. If you get an error, do not change the guess until it "works". There may be no IRR, and the error is the information.

## Why the higher rate loses: the curve of each project
Two projects cost 1,000. Fast returns 700, 500 and 100. Slow returns 100, 400 and 1,000. The IRRs are 19.1% and 17.1%. Fast looks better.

| Required rate | NPV of Fast | NPV of Slow | Best |
|---|---|---|---|
| 0% | 300.0 | 500.0 | Slow |
| 5% | 206.6 | 321.9 | Slow |
| 10% | 124.7 | 172.8 | Slow |
| 12% | 94.8 | 119.9 | Slow |
| 15% | 52.5 | 46.9 | Fast |
| 20% | −11.6 | −60.2 | neither |

The curves cross at 14.4%. Below that, Slow is worth more; above it, Fast. This crossing rate is Fisher's, and you find it as the IRR of the difference between the two flows: 0, −600, −100, 900.

```svg alt="NPV curves of two projects by rate. Slow starts at 500 and Fast at 300; they cross at 14.4%; Slow reaches zero at 17.1% and Fast at 19.1%" legenda="The best project changes at the crossing, not where each curve touches zero. NPV is up and down; the required rate is across. Left of 14.4%, Slow is worth more; right of it, Fast is. The IRRs, where the curves cross the zero line, do not show this."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><path d="M56 30V226" stroke="#a9b7c6" stroke-width="2"/><path d="M56 196.0H380" stroke="#a9b7c6" stroke-width="2"/><path d="M272.4 177.3V226" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 5"/><path d="M56.0 41.0L59.0 43.4L62.0 45.8L65.0 48.2L68.0 50.5L71.0 52.9L74.0 55.2L77.0 57.5L80.0 59.8L83.0 62.0L86.0 64.3L89.0 66.5L92.0 68.8L95.0 71.0L98.0 73.2L101.0 75.3L104.0 77.5L107.0 79.6L110.0 81.8L113.0 83.9L116.0 86.0L119.0 88.0L122.0 90.1L125.0 92.2L128.0 94.2L131.0 96.2L134.0 98.2L137.0 100.2L140.0 102.2L143.0 104.2L146.0 106.1L149.0 108.1L152.0 110.0L155.0 111.9L158.0 113.8L161.0 115.7L164.0 117.5L167.0 119.4L170.0 121.2L173.0 123.1L176.0 124.9L179.0 126.7L182.0 128.5L185.0 130.3L188.0 132.1L191.0 133.8L194.0 135.6L197.0 137.3L200.0 139.0L203.0 140.7L206.0 142.4L209.0 144.1L212.0 145.8L215.0 147.5L218.0 149.1L221.0 150.8L224.0 152.4L227.0 154.0L230.0 155.6L233.0 157.2L236.0 158.8L239.0 160.4L242.0 162.0L245.0 163.5L248.0 165.1L251.0 166.6L254.0 168.1L257.0 169.7L260.0 171.2L263.0 172.7L266.0 174.2L269.0 175.6L272.0 177.1L275.0 178.6L278.0 180.0L281.0 181.5L284.0 182.9L287.0 184.3L290.0 185.7L293.0 187.1L296.0 188.5L299.0 189.9L302.0 191.3L305.0 192.7L308.0 194.0L311.0 195.4L314.0 196.7L317.0 198.0L320.0 199.4L323.0 200.7L326.0 202.0L329.0 203.3L332.0 204.6L335.0 205.9L338.0 207.2L341.0 208.4L344.0 209.7L347.0 210.9L350.0 212.2L353.0 213.4L356.0 214.7L359.0 215.9L362.0 217.1L365.0 218.3L368.0 219.5L371.0 220.7L374.0 221.9L377.0 223.1" fill="none" stroke="#6aaeff" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" /><path d="M56.0 103.0L59.0 104.2L62.0 105.5L65.0 106.7L68.0 107.9L71.0 109.1L74.0 110.3L77.0 111.5L80.0 112.7L83.0 113.9L86.0 115.1L89.0 116.2L92.0 117.4L95.0 118.6L98.0 119.7L101.0 120.8L104.0 122.0L107.0 123.1L110.0 124.2L113.0 125.4L116.0 126.5L119.0 127.6L122.0 128.7L125.0 129.8L128.0 130.9L131.0 132.0L134.0 133.0L137.0 134.1L140.0 135.2L143.0 136.2L146.0 137.3L149.0 138.4L152.0 139.4L155.0 140.4L158.0 141.5L161.0 142.5L164.0 143.5L167.0 144.6L170.0 145.6L173.0 146.6L176.0 147.6L179.0 148.6L182.0 149.6L185.0 150.6L188.0 151.5L191.0 152.5L194.0 153.5L197.0 154.5L200.0 155.4L203.0 156.4L206.0 157.3L209.0 158.3L212.0 159.2L215.0 160.2L218.0 161.1L221.0 162.0L224.0 163.0L227.0 163.9L230.0 164.8L233.0 165.7L236.0 166.6L239.0 167.5L242.0 168.4L245.0 169.3L248.0 170.2L251.0 171.1L254.0 172.0L257.0 172.9L260.0 173.7L263.0 174.6L266.0 175.5L269.0 176.3L272.0 177.2L275.0 178.0L278.0 178.9L281.0 179.7L284.0 180.6L287.0 181.4L290.0 182.2L293.0 183.1L296.0 183.9L299.0 184.7L302.0 185.5L305.0 186.3L308.0 187.1L311.0 187.9L314.0 188.7L317.0 189.5L320.0 190.3L323.0 191.1L326.0 191.9L329.0 192.7L332.0 193.5L335.0 194.3L338.0 195.0L341.0 195.8L344.0 196.6L347.0 197.3L350.0 198.1L353.0 198.8L356.0 199.6L359.0 200.3L362.0 201.1L365.0 201.8L368.0 202.6L371.0 203.3L374.0 204.0L377.0 204.8" fill="none" stroke="#facc15" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" /><circle cx="272.4" cy="177.3" r="7" fill="#e6edf3"/><text x="120" y="54" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">Slow</text><text x="64" y="164" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">Fast</text><text x="276.36" y="126" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">14.4%</text><text x="56" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="131" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">5%</text><text x="206" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">10%</text><text x="281" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">15%</text><text x="356" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">20%</text><text x="214" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">required rate</text><text x="50" y="46" font-size="15" fill="#a9b7c6" text-anchor="end">500</text><text x="50" y="123.5" font-size="15" fill="#a9b7c6" text-anchor="end">250</text><text x="50" y="201" font-size="15" fill="#a9b7c6" text-anchor="end">0</text></svg>
```

The initial cost is the same, so this is not the usual question of size. What changes is *how much money stays inside and for how long*. Fast returns 700 in the first year and from then on earns on very little. Slow keeps almost everything invested for three years. The IRR measures the quality of each pound inside the project; NPV measures quality times quantity.

::: teorema When the IRR ranks correctly
Let $A$ and $B$ be two projects and $d = f^A - f^B$ the difference. Suppose that $d$ has a single rate $\phi > 0$ that brings its NPV to zero and that $\mathrm{NPV}_d(r)>0$ for $r<\phi$. Then $A$ is better than $B$ if and only if the required rate is lower than $\phi$.
:::

::: demonstracao
NPV is linear in the flows: $\mathrm{NPV}_A(r) - \mathrm{NPV}_B(r) = \mathrm{NPV}_d(r)$. By assumption, this difference is positive exactly when $r < \phi$.
:::

The theorem does not mention the IRR of $A$ or of $B$. **The individual rates do not hold enough information to decide between the two**, and no rule made only from them can always be right. Only the rate of the difference decides, and to calculate it you need the flows in your hand. Anyone who has them can calculate the NPV directly.

## Debt raises the IRR without improving the project
There are two IRRs in the same venture. The **project's** looks at all the money invested. The **shareholders'** looks only at the part that came out of their own pockets, after the debt has been paid. Sales pitches tend to bring the second, which is higher.

::: teorema Leverage over one period
A project costs 1, earns $\rho$ and is financed with a fraction $d$ of debt at interest $i$ and $1-d$ of equity. The return on equity is
$$ \rho_e = \rho + \frac{d}{1-d}\,(\rho - i) $$
:::

::: demonstracao
At the end, the project delivers $1+\rho$ and the debt takes $d(1+i)$. What is left is $1 + \rho - d - di$ for those who put in $1-d$. Then
$$ \rho_e = \frac{1+\rho-d-di}{1-d} - 1 = \frac{\rho - di}{1-d} = \rho + \frac{d(\rho - i)}{1-d} $$
:::

A project costs 100 and returns 112 in one year on average: 119 if it goes well, 105 if it goes badly, with equal chances. Interest is 10%.

| Debt | Shareholders' average IRR | If it goes well | If it goes badly |
|---|---|---|---|
| 0 | 12% | 19% | 5% |
| 70 | 16.7% | 40% | −6.7% |
| 90 | 30% | 100% | −40% |

The first column of results is the one that appears in the sales material. The other two tell you the price: debt stretches both the good and the bad. If 12% is the fair requirement for the project's risk, its NPV is zero in all three rows. **The IRR went from 12% to 30% and no value was created.** Anyone who compares the 30% with a requirement of 12% has used the wrong ruler: the risk of the equity has gone up, and the requirement should go up with it.

There are exceptions, and they have names. Debt can create value through the tax it saves, or through interest below the market rate. Both are calculated in money, as [aula:vpl] shows. When you hear a high IRR, ask: "is it the project's or the shareholders', and with how much debt?"

## The promised IRR holds only for those who stay to the end
Someone who buys a fixed-rate government bond sees a rate on the screen. It is an IRR. Suppose a bond pays 1,000 in three years and is bought at 12% a year, for 711.8. If you wait the three years, you receive exactly 12% a year.

Now suppose you need to sell after one year. The price will be whatever the market accepts on that day for a two-year bond.

| Market rate after one year | Selling price | What you earned in the year |
|---|---|---|
| 9% | 841.7 | 18.2% |
| 12% | 797.2 | 12.0% |
| 15% | 756.1 | 6.2% |

The bond is the same, the contracted IRR is the same, and the result ranged from 6% to 18%. The IRR describes the whole plan. It does not say what happens to those who leave halfway.

Technology projects are interrupted all the time. A five-year IRR, for a system the company usually replaces after three, is a promise about a future that hardly ever arrives. Work out the IRR, or better, the NPV, assuming an exit in each year as well.

## The average of the IRRs is not the IRR of the average
A project costing 100 has two equally likely futures. In the good one, it returns 150 in one year: an IRR of 50%. In the bad one, it returns 104 after four years: an IRR of 1%. Someone takes the average and writes "expected IRR of 25.5%".

The average of the flows is something else: −100, 75, 0, 0 and 52. Its IRR is **12.0%**. And, against a requirement of 15%, the NPV is −5.1: the project destroys value on average.

The difference is not rounding. Averaging rates gives the same weight to money that stayed invested for one year and money that stayed for four. NPV does not have this defect, because it is linear: the average of the NPVs, 30.4 and −40.5, gives the same −5.1 as the average flow. In a simulation with many scenarios there is a worse problem. Some scenarios have no IRR, and the spreadsheet discards them without telling you. They tend to be the worst ones.

**In simulations, collect NPVs.** If someone asks for an IRR, calculate a single one, that of the average flow, and say that is what it is.

## Bundling projects hides the bad one
The percentage has another weakness: it accepts mixtures. Suppose two one-year projects, each costing 100, with a required rate of 10%. The first returns 160 and the second 105.

| Proposal | IRR | NPV at 10% |
|---|---|---|
| good project | 60% | 45.5 |
| bad project | 5% | −4.5 |
| both in one package | 32.5% | 40.9 |

The package has an excellent IRR, more than three times the requirement, and contains a project that destroys 4.5. The package's NPV is positive too, so nobody notices by looking only at the total. The difference is that NPVs add up: $45.45 - 4.55 = 40.9$. Anyone who receives the sum in parts sees the bad part. With the IRR there is no way to separate them: 60% and 5% cannot be added or divided to give 32.5% without knowing the sizes.

Faced with a package, ask what happens to the NPV if each part is removed.

# linhas
## Why the search works in ordinary projects
The spreadsheet looks for the IRR by trial. For the ordinary project, you can prove that the search gets it right, and know where to start from.

::: teorema Newton in a conventional project
Suppose $f_0 < 0$, $f_t \ge 0$ for $t \ge 1$, at least one of them positive, and an IRR $\rho > 0$. The method that starts at $r_0 = 0$ and repeats $r_{j+1} = r_j - \mathrm{NPV}(r_j)/\mathrm{NPV}'(r_j)$ always climbs and converges to $\rho$.
:::

::: demonstracao
For $r > -1$, $\mathrm{NPV}'(r) = -\sum t f_t (1+r)^{-t-1} < 0$ and $\mathrm{NPV}''(r) = \sum t(t+1) f_t (1+r)^{-t-2} > 0$. The curve falls and is convex, so it lies above any line tangent to it.

If $r_j < \rho$, the NPV is positive and the step goes to the right: $r_{j+1} > r_j$. The tangent reaches zero at $r_{j+1}$, and the curve lies above it, hence $\mathrm{NPV}(r_{j+1}) \ge 0$ and $r_{j+1} \le \rho$. The sequence grows and never passes $\rho$, so it converges to some $L \le \rho$. In the limit the step tends to zero, which requires $\mathrm{NPV}(L) = 0$. The IRR is unique, and $L = \rho$.
:::

Put a payment at the end and the proof breaks: the curve is no longer convex, nor does it always fall. That is what you saw at Folha Nova, where the answer depended on which side of the top the guess landed. Trust in the tool comes from the shape of the flow, not from the tool.

## The reinvestment myth, taken apart
You will hear this sentence: "the IRR assumes that receipts are reinvested at the IRR itself, and NPV assumes that they are reinvested at the discount rate". It is in books, teaching websites and theses. The PUC-Rio thesis cited above presents it as the main origin of the conflicts between the two methods [@sampaio2014, p. 24]. Carlo Alberto Magni and John Martin call it a fallacy, and say that theory had settled it long ago [@magnimartin2017, p. 1].

Who is right? Go back to the balance. When the project pays 600 in year 1, that money reduces the debt and **leaves the account**. No line follows what you did with it. You can save it, pay it out to shareholders or lose it in the street: the project's IRR will be the same, because it measures the yield on what stayed, not on what left.

::: demonstracao Neither NPV nor IRR needs reinvestment
Suppose there is credit at the rate $r$. On day zero, take out a loan of $V = \sum_{t\ge1} f_t(1+r)^{-t}$ and use each receipt $f_t$ from the project to pay the loan. It is paid off exactly in year $n$. The result is $V + f_0 = \mathrm{NPV}$ today and zero on every other date. There is no receipt left to reinvest, and the gain is the NPV.

For the IRR of a flow with $f_0<0$ and the others positive, NPV falls as $r$ rises. So $\rho > r$ if and only if $\mathrm{NPV}(r) > 0$, a condition we have now obtained without any reinvestment. The argument is Magni and Martin's [@magnimartin2017, p. 1-2].
:::

Where did the confusion come from? In the 1950s, authors proposed to *assume* a reinvestment so that the two methods would give the same order. It was a **sufficient** condition to resolve the conflict. Over time, it came to be told as an assumption **hidden** in the formulas [@magnimartin2017, p. 3-4]. The authors returned to the subject in 2025, because the sentence is still going round [@magnimartin2025].

::: debate Keane's counterexample
Two projects cost 100 and only one can be done. $A$ returns 144 in year 2. $B$ returns 100 in year 1 and 30 in year 2. The IRRs are 20% and 24%; the NPVs at 10% are 19 and 16.

The usual defence of $B$ says: "what if the 100 from year 1 could earn 24% in another project, $C$?". Then $B$ ends with $124 + 30 = 154$, more than $A$'s 144. Keane replies: if $C$ is independent, whoever chose $A$ can also do $C$, borrowing 100 at 10%. They end with $144 + 124 - 110 = 158$. $A$ is still better [@keane1975, p. 50-52].

Where the money goes matters only if $C$ depends on $B$ existing. In that case $C$ is part of $B$ and must go into its flows.
:::

Keane's answer has a condition: being able to borrow 100 at 10%. When credit has run out, money that comes back early is worth more, and what will be done with it begins to count. Keane himself treats this case separately and concludes that the IRR still does not serve. What changes is the rate used in the NPV, or else the comparison becomes one between whole investment programmes [@keane1975, p. 57-59].

So what do you say the next time you hear the sentence? "The conflict comes from the size and duration of the capital invested, not from a reinvestment. If our cash is limited, let us write down what we would do with the money that comes back."

## Modified IRR answers another question
Modified IRR carries the receipts to the final year at a rate $z$, brings the payments back to today at a rate $k$ and calculates the yield between the two totals:
$$ \mathrm{MIRR} = \left(\frac{\sum_{f_t>0} f_t(1+z)^{n-t}}{\sum_{f_t<0} \lvert f_t\rvert (1+k)^{-t}}\right)^{1/n} - 1 $$

It always exists when there are payments and receipts, and it is unique. With both rates equal to the required one, it agrees with NPV.

::: teorema MIRR and NPV accept the same projects
If $z = k$, then $\mathrm{MIRR} > k$ if and only if $\mathrm{NPV}(k) > 0$.
:::

::: demonstracao
Let $P$ be the present value of the receipts and $G$ that of the payments, both at the rate $k$. The numerator is $P(1+k)^n$ and the denominator is $G$. Then $1+\mathrm{MIRR} = (1+k)(P/G)^{1/n}$, which exceeds $1+k$ if and only if $P > G$, that is, $\mathrm{NPV}(k) = P - G > 0$.
:::

At Folha Nova, at 12%, the MIRR is 12.03%. A little above 12%, as the NPV of 1.3 already said. A single answer, and the problem seems solved.

The price is in the expression $(P/G)^{1/n}$. The MIRR is the value per pound spent, **diluted by the number of years**. Projects of different lengths cannot be compared with it. And size is still left out: 15% on 10 thousand still loses to 13% on a million.

There is a second price. If $z$ is chosen separately, it decides. In the thesis's oil field, with a required rate of 13%, the MIRR goes from 11.7% to 15.1% as the assumed reinvestment goes from 10% to 15% [@sampaio2014, p. 131]. The same field, with the same barrels, is turned down or approved by an assumption about *other* projects. Magni and Martin sum it up well: it is the IRR of a portfolio that includes the project, not the project's own [@magnimartin2017, p. 4].

In Brazil it is little used. Among 51 listed companies, 12% said they use the MIRR always or often, against 61% for the IRR [@souza2016, p. 527].

::: debate Two currents that hardly talk to each other
The thesis by Antonio Carlos Sampaio Filho separates authors into two groups. For the first, NPV is the correct method, and the IRR is problematic and should be abandoned or used only in specific cases. The second, which he calls the investment current, wants to take into account what will be done with the money that comes back and accepts different rates for investing, financing and discounting [@sampaio2014, p. 53]. The thesis follows the second group. Keane, Magni and Martin deny its starting point.

The disagreement is less about mathematics and more about the **world** each one has in mind. In the first, there is a capital market that takes and supplies money at a rate, and where the surplus goes does not matter. In the second, the company lives off its own cash, and what comes back early decides what it can do next.

Both descriptions fit real companies. A company with an open credit line is close to the first world. A small technology firm, with no collateral to offer, is in the second. The mistake both currents condemn is the same: hiding the assumption inside a percentage. If reinvestment matters, write its plan into the flow, with a date and an amount.
:::

## The average rate: choose the capital, and the rate appears
Magni proposed another way out. The trouble with the IRR is that it does not only measure the rate: it *invents* the capital invested in each year, through the balance. What if the capital came from outside, for example from the balance sheet?

::: teorema Average internal rate
Choose any sequence of capitals $c_0 = -f_0, c_1, \dots, c_{n-1}$, with $c_n = 0$. The income of each year is $i_t = f_t + c_t - c_{t-1}$. With $v = 1/(1+k)$, define
$$ C = \sum_{t=1}^{n} c_{t-1}v^{t-1}, \qquad \bar\imath = \frac{1}{C}\sum_{t=1}^{n} i_t\,v^{t-1} $$
If $C \ne 0$, then $\mathrm{NPV}(k) = v\,C\,(\bar\imath - k)$.
:::

::: demonstracao
Since $f_t = i_t + c_{t-1} - c_t$ for $t \ge 1$ and $f_0 = -c_0$,
$$ \mathrm{NPV}(k) = \sum_{t=1}^{n} v^t(i_t + c_{t-1}) - \sum_{t=0}^{n-1} v^t c_t = \sum_{t=1}^{n}\left[v^t i_t + v^t c_{t-1} - v^{t-1}c_{t-1}\right] $$
Use $v^{t-1} = (1+k)v^t$. The bracket becomes $v^t(i_t - k\,c_{t-1})$. Therefore
$$ \mathrm{NPV}(k) = v\left(\sum_{t=1}^{n} v^{t-1} i_t - k\sum_{t=1}^{n} v^{t-1}c_{t-1}\right) = v\,(\bar\imath\, C - k\,C) $$
:::

The formula separates what the IRR mixes: **value = size × (yield − requirement)**. $C$ is the size, and $\bar\imath - k$ is the quality. An example with Folha Nova at 12% shows the strange part.

| Capital assumed in year 1 | Size $C$ | Average rate | NPV |
|---|---|---|---|
| −1,200 | −71.4 | 10.0% | 1.3 |
| −1,100 | 17.9 | 20.0% | 1.3 |
| 0 | 1,000.0 | 12.1% | 1.3 |
| 500 | 1,446.4 | 12.1% | 1.3 |

The first two rows are the two IRRs, 10% and 20%. With 10%, the size is negative: on the whole you borrowed, and paying 10% when money costs 12% is good. With 20%, you invested, and receiving 20% when 12% is required is also good. **The two rates say the same thing**, as long as you know whether they speak of an investment or of a loan. This is the reading that Gordon Hazen proposed in 2003, and that appears in this lesson's review [@hazen2003].

The table also shows the limit. The same sequence of flows accepts infinitely many average rates, one for each story about the capital. Magni recognises this and draws a strong conclusion: flows alone do not determine a rate of return; it exists only after someone says how much capital was invested [@magni2016, p. 2-3].

## How to use an IRR when there are two
The average rate theorem gives a practical use to any root, even when there are several. Take as capital the very balance it creates.

::: teorema Reading any IRR
Let $\rho$ be an IRR and $S_t$ the balance it generates. Define $C_\rho = \sum_{t=1}^{n} S_{t-1}(1+k)^{-(t-1)}$. Then
$$ \mathrm{NPV}(k) = \frac{C_\rho\,(\rho - k)}{1+k} $$
:::

::: demonstracao
Take $c_t = S_t$ in the previous theorem. By the definition of the balance, $S_t = S_{t-1}(1+\rho) - f_t$, so $i_t = f_t + S_t - S_{t-1} = \rho\,S_{t-1}$. The yield is $\rho$ in every year, and the average rate is $\rho$ itself.
:::

The procedure fits in three lines. Choose one of the IRRs, whichever you like. Calculate $C_\rho$. If it is positive, you are investing, and want $\rho > k$. If it is negative, you are borrowing, and want $\rho < k$. Any root leads to the same decision, because the NPV on the left-hand side does not depend on which one was chosen.

The theorem also shows why the argument over "which of the two is the true one?" has no answer. Both are, with different capitals. And it shows the cost of the route: to use the IRR safely, you had to calculate a present value. Anyone who already has it can stop there.

## The proof that there is no perfect repair
So many patches suggest that the right one is still missing. In 2024, Mikhail Sokolov showed that it is not. He lists properties that any measure of profitability should have and proves that, apart from the NPV criterion, every measure of this kind is undefined for some projects. You cannot extend the IRR to all projects without breaking a reasonable property. The same holds for payback and for the profitability index [@sokolov2024, p. 1-2].

The article also brings the best defence of the IRR that we have read. Each measure serves when one specific uncertainty dominates. If what is unknown is the **discount rate**, the IRR is the one to choose, because it says how far the rate can rise before the project stops being worthwhile. If what is unknown is the **duration**, discounted payback answers better. If it is the **scale of the receipts**, the profitability index [@sokolov2024, p. 3].

This gives the IRR a decent role in a study: not as the project's mark, but as its safety margin. "The project creates value at any rate up to 17%" is a sentence that is correct, useful and that nobody confuses with profit.

## What criticism of the IRR tends to hide
It is fair to turn the lens around. NPV wins the comparisons in this lesson because it receives one more piece of information: the required rate. If that is wrong, NPV errs with the same firmness. The IRR does not ask for it, and so it is the only part of the analysis that two people who disagree about the rate can calculate and get the same.

There is a public use for this quality. Many countries cap the interest on loans, and the cap applies to the effective rate, with fees included. To know whether a contract is legal, the authority has to calculate the IRR of its flows [@sokolov2024, p. 1]. Nobody asks the borrower what her discount rate is. The internal measure is the right one because the question is about the contract, not about who signs it.

A division of labour sums up the two sections. **To describe a flow, the IRR. To choose between flows, NPV.** Almost every mistake in this lesson belongs to someone who used the first to do the second's job.

## When the required rate changes along the way
The IRR is a single number. The cost of money is not. A project costs 100 and returns 60 in each of two years. The IRR is 13.1%. Suppose that money costs 8% in the first year and 18% in the second. The NPV is
$$ -100 + \frac{60}{1.08} + \frac{60}{1.08\times 1.18} = 2.6 $$
Now reverse the order, 18% first and 8% afterwards: the NPV is −2.1. The project is the same, the IRR is the same and the average of the rates is the same. The decision changed, and the IRR has no way to warn you, because there is no single rate to compare it with.

In countries where the base rate moves a lot within a few years, this case is no curiosity. With different rates by year, use NPV with each period's own discount.

# quebre
## The road that earned twice what it cost
When an IRR ends up in a public contract, the mistakes in this lesson grow to the size of a country. In Brazil's first federal toll road concessions, in the 1990s, the government modelled the maximum toll from an IRR. Minoru Ito, in a dissertation at FGV, compared those rates with the cost of capital the operators really had, measured afterwards from their accounts [@ito2015, p. 95-97].

| Round | IRR used in the project | Cost of capital measured later | Difference |
|---|---|---|---|
| first, 6 concessions | 17.8% | 9.2% | 8.6 points |
| second, 8 concessions | 8.8% | 6.5% | 2.4 points |

The rates are real, per year, and are averages. In the first round, the highest reached 24.0% and the lowest was 13.0%.

```svg alt="Bars in pairs. First round: IRR of 17.8% and cost of capital of 9.2%. Second round: 8.8% and 6.5%" legenda="The gap between the promised rate and the cost of money shrank from one round to the next. Real yearly rates, averaged over the concessions in each round. Data from Ito, pages 95 and 97; the drawing is the lesson's own."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M20 196H384" stroke="#a9b7c6" stroke-width="2"/><rect x="52" y="53.68" width="48" height="142.32" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><text x="76" y="45.68" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">17.8%</text><rect x="110" y="122.72" width="48" height="73.28" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="134" y="114.72" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">9.2%</text><text x="105" y="217" font-size="15" fill="#a9b7c6" text-anchor="middle">first round</text><rect x="236" y="125.36" width="48" height="70.64" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><text x="260" y="117.36" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">8.8%</text><rect x="294" y="144.32" width="48" height="51.68" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="318" y="136.32" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">6.5%</text><text x="289" y="217" font-size="15" fill="#a9b7c6" text-anchor="middle">second round</text><rect x="40" y="232" width="14" height="12" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><text x="60" y="243" font-size="15" fill="#e6edf3" text-anchor="start">IRR used in the project</text><rect x="40" y="254" width="14" height="12" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="60" y="265" font-size="15" fill="#e6edf3" text-anchor="start">cost of capital measured later</text></svg>
```

What do 8.6 points do to the toll? A sum of our own, much simplified: for every 100 invested at the start, with equal revenue for 25 years, an IRR of 17.8% needs 18.1 a year. At 9.2%, it would need 10.3. **The net toll is about 75% higher.** A real concession has works spread over time, growing traffic and taxes, so the exact number would be different. The direction would not.

Ito concludes that the rates of the first round allowed extraordinary gains and a social cost for those who used the road, and that the regulator learned in the following rounds [@ito2015, p. 96, 104]. Two cautions. The cost of capital "measured later" is also an estimate, with betas and country risk chosen by the author. And those who invested in the 1990s did not know that the country would become more stable: part of the difference may be the fair price of a risk that did not materialise. The study does not separate the two.

## The rate that does not age
There is a second chapter. The contract promises to keep the economic balance, and for years this was read as keeping the **original IRR**. If the government asked for new works more than ten years later, they were paid at the rate agreed at the beginning.

Think about what that means. The IRR is a property of a set of flows on the day it was drawn up. Using it to pay for a new investment claims that the cost of money never changes. Those who pay the toll finance the difference.

The way out was to separate the accounts. In 2011, the regulator began to calculate the **marginal cash flow**: only the costs and revenues of the new event, following a ruling by the federal audit court [@fgv2019, p. 52]. In this lesson's language, the IRR of the package was replaced by the analysis of the extra money. It is the reasoning of the part "Your turn", written into a rule.

::: debate Can you touch the IRR of a signed contract?
**For.** The audit court, TCU, went as far as stating that returns between 16% and 24% came from parameters that were already unrealistic, and that revising the toll while keeping the same rate *perpetuated* the imbalance [@fgv2019, p. 67].

**Against.** The jurist Fernando Vernalha Guimarães replies that the IRR belongs to the whole project and to the date of the auction. Only at the end do you know what it was. Changing it along the way would punish those who accepted a risk that turned out well, and would make future contracts dearer, because nobody would trust the agreed rate [@fgv2019, p. 70].

The two arguments are compatible with the marginal cash flow: the old rate holds for what was auctioned, and the new one for what was added. What cannot be defended is using the old rate for the new works. The rule in a specific contract is a matter for specialist lawyers.
:::

The case applies to any long technology contract. A supplier who proposes "keeping the original margin" in every amendment is using an old IRR to price new work.

## A low rate has victims too
The story does not end with "the rate was high, they lowered it, all was well". In the third round, from 2013, the IRR used in the modelling fell to 7.3%, averaged over six contracts [@ito2015, p. 95]. Those who used the road would pay less. What happened to the works?

Henrique Carvalho de Souza gathers the data in a 2024 dissertation at FGV, from an audit by TCU. Of the 1,439 km of dual carriageway expected by 2016 and 2017, 447 were built, or **31%** [@hsouza2024, p. 39-41]. Of the eight contracts in the round, five asked to hand the road back and one was terminated [@hsouza2024, p. 48-49].

| Round | Average IRR in the modelling | What was seen later |
|---|---|---|
| first | 17.8% | return far above the cost of capital |
| second | 8.8% | return close to the cost of capital; 2 of 8 asked to hand back |
| third | 7.3% | 31% of the widening done on time; 5 of 8 asked to hand back |

It is tempting to conclude that 7.3% was too little. The data does not allow it. The operators point to the recession, falling traffic, a change in financing and dearer materials [@hsouza2024, p. 49]. Those who won the auction also offered a toll *below* the ceiling, and accepted an IRR of their own that does not appear in these numbers. The second round, with a similar rate, fell behind on its works in the same way: 32% of the widening [@hsouza2024, p. 39].

What the case shows with confidence is more useful. **A project's IRR is not a forecast, and fixing it does not fix the result.** It depends on traffic, costs and dates that have not happened yet. When one of them fails, the handsome rate in the spreadsheet becomes stalled works, and those waiting on the single carriageway do not appear in any of the columns.

## The fund whose rate never changes
Funds that buy companies often publish their IRR since inception. Ludovic Phalippou, from Oxford, points out something curious in the public reports of one of the largest managers, KKR. The gross IRR was 26.3% in 2007. In 2019, after twelve years and many new funds, it was 25.6% [@phalippou2020, p. 19].

The explanation is in the arithmetic. Old, fast gains dominate the equation, because whatever comes later is divided by high powers of $1+\rho$. An invented example: a fund turns 100 into 250 in three years, an IRR of 35.7%. Ten years after the start, a second fund of the same size turns 100 into 130 in five years, 5.4% a year. The joint IRR is **34.1%**. Half of the money earned little, and the number hardly moved. Even with a second fund three times larger, it stays at 29.8%.

Phalippou calculates that funds in the sector have returned, since 2006, close to what share indices returned [@phalippou2020, p. 1]. The article records replies from the industry in an appendix and is the work of a well-known critic, who declares that he receives no money from the companies cited. The argument about the IRR does not depend on that dispute: you can check it with a pencil.

## Delaying the money improves the mark
A fund can use a short-term loan to pay for the purchase and only later ask investors for the money. Nothing changes in the company bought. Compare the two ways, with invented amounts.

The purchase costs 100 and is sold for 180 at the end of year 5.

**Without the credit line**, the investor pays 100 today. In five years, 100 becomes 180. The rate that does this is the fifth root of 1.80, minus 1: 12.5% a year.

**With the line**, the bank pays the 100 and charges 6% a year. Two years later, the investor settles 100 × 1.06 × 1.06 = 112.4. For the investor, 112.4 becomes 180 in three years. The rate is the cube root of 180 ÷ 112.36, minus 1: 17.0% a year.

| | Without the line | With the line |
|---|---|---|
| the investor pays | 100, today | 112.4, at the end of year 2 |
| receives at the end of year 5 | 180 | 180 |
| gain in money | 80 | 67.6 |
| multiple, received over paid | 1.80 | 1.60 |
| IRR | 12.5% | 17.0% |

The investor earns **less** with the credit line, because someone paid the interest: 67.6 instead of 80. The IRR rises from 12.5% to 17.0%, because their clock started two years later.

James Albertus and Matthew Denes measured the effect in North American funds started between 2005 and 2017. Of the 740 funds in the sample, 364 used these lines. In those that did, the yearly IRR rises by 1.9 percentage points, and the multiple, which divides the total received by the total paid, *falls* by 0.02 [@albertus2025, p. 3, 13-14]. Use grows when the manager is raising the next fund and when it approaches the rate above which it receives a bonus [@albertus2025, p. 4-6]. It is an observational study, and the authors also find an innocent reason: asking for money less often makes administration simpler.

The lesson outside that market: **when the IRR becomes a target, there is a cheap way to improve it, which is to move the dates.** Pay the supplier later, bring a receipt forward, start counting after the pilot. Always ask for the IRR together with the gain in money. When the two move in opposite directions, it is the gain that is telling the truth. The general phenomenon is in [aula:goodhart].

## Who pays when the rate misleads
Much of the money in these funds comes from pension funds. Phalippou describes a transfer from hundreds of millions of pension scheme members to a few thousand people in the sector, and points to the IRR as one of the reasons why it goes unnoticed [@phalippou2020, p. 4].

One of the large managers cited, Blackstone, replied in writing, and the author published the reply in the same article. It disputes the calculations, claims to have delivered results far above the stock market to millions of pensioners and recalls that professional investors look at several indicators, not only the IRR since inception [@phalippou2020, p. 32-34]. Read both sides knowing that each has something to gain: one sells funds; the other has built a reputation as a critic.

What remains does not depend on who is right about returns. A measure that is hard to challenge protects whoever chose it. The pensioner will not ask for the flows with their dates. In a company, her place is taken by those who use the system, by the team that will inherit the maintenance and by the department that was not invited to the meeting. **Choosing the measure is an act of power**, and showing the flows along with the rate is the cheapest way to share it.

## When the IRR helps you decide better
It would be convenient to end by saying "never use the IRR". There is a serious argument the other way. Elazar Berkovitch and Ronen Israel studied, with a model, companies in which the manager knows more than head office and has interests of their own. Under those conditions, demanding the highest reported NPV leads to bad choices, and criteria such as the IRR and the profitability index may win [@berkovitch2004].

The intuition we draw from the result, and it is ours: the IRR has a defect, disregarding size. If the person proposing has the opposite defect, liking size too much, the two partly cancel out. A crooked ruler can correct a crooked hand.

This helps to explain why the IRR has survived decades of finance lectures. In surveys it ties with NPV: 75.7% against 74.9% among finance directors in North America [@graham2001, p. 197], 60.2% against 62.8% in Brazil [@benetti2022, p. 7]. Those who use both are not necessarily confused.

## A tight budget: ranking by percentage fails too
Common advice says that NPV serves when there is money for everything, and that, with a limited budget, you should rank projects by IRR and go down the list until the money runs out. It sounds reasonable: more return per pound. Look at a one-year case, with a requirement of 10% and a budget of 100.

| Project | Cost | NPV | NPV per pound | IRR |
|---|---|---|---|---|
| S | 10 | 8 | 0.80 | 98% |
| Q | 50 | 20 | 0.40 | 54% |
| R | 50 | 18 | 0.36 | 50% |
| P | 100 | 30 | 0.30 | 43% |

Going down by IRR, S and Q go in. That leaves 40, and R does not fit. The value created is 28. The best choice is Q with R, which uses the whole budget and creates 38. The ranked list left out more than a quarter of the value, and the project with the highest IRR is not in the solution.

The problem is that of filling a rucksack with whole objects. Ranking by unit value only guarantees the best result if projects can be cut into pieces. With few projects, list the combinations that fit and add up the NPVs. With many, there are optimisation programs that do this, and the subject continues in [aula:portfolio].

Before optimising, ask why the budget is 100. If a project that creates value is left out, the limit has a cost, and it can be stated in money: here, with 110, S, Q and R would fit, and the value would go from 38 to 46. **Ten more in the budget creates eight of value.** That is better information for the board than any ranking.

## The pilot with a spectacular IRR
A pilot costs 10 and saves 15 a year for three years. An IRR of 139%. The full version costs 300 and saves 140 a year. An IRR of 19%. Someone concludes that the pilot was a success and that "scale ruined the project".

At 12%, the pilot is worth 26.0 and the full version 36.3. The full version creates more value. The pilot's IRR is high because the denominator is tiny, and tiny bases produce enormous percentages in either direction. If the pilot had cost 12 instead of 10, the IRR would fall to close to 112%, because of a difference that fits within the error of a timesheet.

There is a second reason to be suspicious. A pilot often uses servers, licences and people already paid for by another department. The cost did not vanish; it went to another line. Before comparing the rates, put those costs back.

## Where the IRR should not go

| Situation | Why it fails | Use |
|---|---|---|
| choosing one among several | ignores size and duration | NPV, or the IRR of the difference |
| negative plain sum with two changes of sign | there may be two rates or none | NPV curve |
| no initial investment | no rate brings receipts alone to zero | NPV |
| different rates by year | there is no single ruler to compare with | NPV with each period's discount |
| legal obligation | the flows are only costs | lowest present value of the costs |
| assessing people and departments | teaches them to choose small, short projects | value created, with context |

The last row deserves extra care. A department judged by its average IRR turns down a 20% project because its average is 30%, even with a requirement of 10%. The department's number improves, and the organisation is poorer. Those who follow the rule did nothing wrong; those who wrote it did.

# agora
## Exercises, from warm-up to qualifying exam

::: exercicio 1. The balance year by year
A project costs 1,000 and returns 400, 400 and 400. The IRR is 9.7%. Set out the balance and say how much it earned, in money, in each year.
:::

::: solucao
| Year | Opening balance | Yield at 9.7% | Received | Closing balance |
|---|---|---|---|---|
| 1 | 1,000.0 | 97.0 | 400 | 697.0 |
| 2 | 697.0 | 67.6 | 400 | 364.6 |
| 3 | 364.6 | 35.4 | 400 | 0.0 |

The total yield is 200, which is the plain gain. It shrinks because the money inside the project shrinks. Anyone who says "it earns 97 a year" has confused the rate with an investment that returns nothing until the end.
:::

::: exercicio 2. Do you need the curve?
Classify each flow: is a single positive IRR guaranteed, or do you need to see the curve? (a) −500, 300, 300, −50. (b) −500, 900, −420. (c) −100, 50, −20, 90, 40. (d) 200, 150, 100.
:::

::: solucao
(a) Two changes, sum of 50, positive: a single one is guaranteed.

(b) Two changes, sum of −20: look at the curve. The equation $-500 + 900x - 420x^2 = 0$ has discriminant $810{,}000 - 840{,}000 < 0$. There is no IRR at all, and the NPV is negative at any rate.

(c) Three changes, and the cumulative flow changes once: a single one is guaranteed, by Norstrøm's theorem.

(d) No change: there is no IRR. The NPV is positive at any rate.
:::

::: exercicio 3. The difference decides
Go back to Fast (−1,000, 700, 500, 100) and Slow (−1,000, 100, 400, 1,000). The required rate is 12%, but finance warns that it may reach 16% next year. What do you recommend?
:::

::: solucao
The crossing is at 14.4%. At 12%, Slow is worth 25.2 more. At 16%, Fast moves ahead. The decision depends on whether the rate passes 14.4%, and that is a question finance can discuss.

A good recommendation says both things: "I choose Slow at 12%; the choice is reversed above 14.4%". Anyone who recommends Fast because 19.1% is higher than 17.1% reaches an answer that holds only in a scenario that is not today's, for a reason that holds in none.
:::

::: exercicio 4. The package
A department presents three initiatives together, with an IRR of 28% against a requirement of 12%. Write the three questions you would ask before approving.
:::

::: solucao
1. What is the NPV of each one separately? One of them may be negative and travelling hidden.
2. Does any of them depend on another? If the second exists only because of the first, they are assessed together, and this needs to be written down.
3. What is the NPV of the package without the worst one? If it rises, the worst one leaves.

Asking for the IRR of each one helps less: you cannot tell how much value each percentage represents without the sizes.
:::

::: exercicio 5. A short proof
Show that, if all the flows of a project are multiplied by a positive number $\lambda$, the IRR does not change and the NPV is multiplied by $\lambda$. What does this say about comparing projects by IRR?
:::

::: solucao
$\sum \lambda f_t(1+r)^{-t} = \lambda \sum f_t(1+r)^{-t}$. The NPV is multiplied by $\lambda$. Since $\lambda > 0$, the sum on the left is zero exactly when the one on the right is zero, so the rates that bring them to zero are the same.

One market stall and a chain of a thousand identical stalls have the same IRR. Any rule that looks only at the IRR is forced to be indifferent between the two, although one is worth a thousand times the other. The blindness to size belongs to the definition, and no way of calculating it is a cure.
:::

::: exercicio 6. The debt that improves the picture
A one-year project costs 1,000 and returns 1,090. The requirement for this risk is 11%. Someone proposes financing 80% at interest of 7% and presents a shareholders' IRR of 17%. Check the sum and say whether the project should be approved.
:::

::: solucao
The sum is right: $\rho_e = 9\% + \frac{0.8}{0.2}(9\% - 7\%) = 17\%$.

The comparison is wrong. The 17% belongs to capital that has become much riskier, and the 11% is the requirement for the project without debt. On the project's ruler, the IRR is 9%, lower than 11%, and the NPV is $1{,}090/1.11 - 1{,}000 = -18.0$. The project destroys value.

One good question is left: why would someone lend at 7% to a project whose risk calls for 11%? Either there is a guarantee that is not in the sum, and it has a cost, or the loan is subsidised, and then the value of the subsidy is worked out separately.
:::

::: exercicio 7. Real against nominal
A project has an IRR of 9% with flows at today's prices. The requirement is 12% nominal, and expected inflation is 4%. Does it pass?
:::

::: solucao
The nominal IRR is $1.09 \times 1.04 - 1 = 13.4\%$, above 12%. It passes, if the project's prices keep up with inflation. On the other ruler, the real requirement is $1.12/1.04 - 1 = 7.7\%$, lower than 9%. The two comparisons agree. The one that does not hold is 9% against 12%.
:::

::: exercicio 8. Is it worth paying to bring it forward?
A team can spend 30 more today so that a single receipt of 200 arrives in year 2 instead of year 3. The requirement is 15%. Work out the NPV of bringing it forward and the most that should be paid. Without calculating the IRR, say whether it would be a good adviser here.
:::

::: solucao
The flow of the decision is −30 today, +200 in year 2 and −200 in year 3. The NPV is $-30 + 151.2 - 131.5 = -10.3$. The most to pay is 19.7: the value of receiving 200 a year earlier, at 15%, seen from today.

The IRR would be a bad adviser. The flow changes sign twice and the plain sum is −30. There may be two rates, or none. If the team believes that arriving earlier brings *more* than 200, for example because a competitor is close, that gain is the real argument and needs a number.
:::

## A case with more than one defensible answer

::: exercicio 9. The Vale do Sol clinics
The chain of clinics is fictional and the amounts, in thousands of pounds, were invented. It needs to replace its patient record system and can do only one of the two projects.

| Year | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| **Essential** | −800 | 300 | 400 | 400 | 300 | 0 |
| **Complete** | −2,000 | 500 | 800 | 1,000 | 900 | −300 |

The spending in year 5 of Complete is moving the data out, required by the contract. This is what is known:

- Finance uses 10%, "which may fall to 8% with the new financing".
- Complete's supplier stresses the larger total gain. Essential's stresses the IRR of 26.6% against 16.5%.
- The chain has 2,000 available, and there is no other project in the queue.
- In the last change of system, the first year's gains came in at half.
- The nursing team says that Essential does not cover two tasks that are done on paper today. Nobody has put this into money.

Make a recommendation, with numbers.
:::

::: solucao
**The first tests.** Complete changes sign twice, and the plain sum is 900, positive. Its positive IRR is unique. The argument about size invalidates the comparison of 26.6% with 16.5%.

**The NPV.**

| Rate | Essential | Complete | Best |
|---|---|---|---|
| 8% | 358.8 | 400.0 | Complete |
| 10% | 308.7 | 295.5 | Essential |
| 12% | 262.1 | 197.7 | Essential |

**The extra money.** The difference between the two, −1,200, 200, 400, 600, 600 and −300, has an IRR of 9.5%. The extra 1,200 earns a little less than 10% and a little more than 8%. The decision is on the fence.

**The track record.** With half of the year 1 gains, at 10%, Essential falls to 172.4 and Complete to 68.2. Essential stands up better. At 8%, they are at 219.9 and 168.5: the order is reversed as well.

Defensible answers:

1. **Essential.** It ties or wins at 10%, stands up better to delay and leaves 1,200 free. You need to say what will be done about the two tasks on paper.
2. **Complete**, if the financing at 8% has been *signed* and if the value of the two tasks is estimated and comes to more than the loss. You need to show the sum.
3. **Wait for a short, fixed period** to measure the time spent on the paper tasks, if that can be done in weeks. The difference between the two is small, and the missing information is cheap.

Not defensible: choosing by IRR; choosing by the gain without discounting; or using 8% because it is the rate that approves Complete.

**How to mark it.** Two points for each item: checks that the IRR is unique; compares by NPV or by the difference; notices that the choice flips between 8% and 10%; tests the track record; treats what the nursing team said as missing data, not as an opinion. Two points are lost for saying that the IRR "is wrong": it is right, and it answers another question.
:::

## To use on Monday: six questions for an IRR
When someone shows a percentage on a slide, follow the order. Stop at the first bad answer.

1. **Show me the flows with their dates.** Without them, there is nothing to discuss.
2. **What is the sum without discounting, and how many times does the sign change?** Two changes with a negative sum call for the whole curve.
3. **How much is this worth in money, at our rate?** NPV beside the percentage, always.
4. **Is this a choice between alternatives?** Then I want the IRR of the difference, or both NPVs.
5. **Have the dates changed since the last version?** If the IRR rose and the gain in money fell, someone moved the clock.
6. **Is it real or nominal, the project's or the shareholders'?** Without this, you cannot choose the ruler.

A ready-made sentence, to use without embarrassing anyone: "The percentage helps us see the margin. To choose, shall we put the value in money beside it?"

This lesson teaches the reasoning. It does not recommend investments, and decisions about investing your own money call for a qualified professional.

## A small piece of research you can do
**Question.** Does seeing the IRR before the NPV change the choice between two projects of different sizes?

**Method.** An experiment with 80 to 120 people who approve budgets, or postgraduate students. All of them receive the same five pairs of projects. By random draw, one group sees the IRR first, another sees the NPV first and the third sees both side by side. The measure is how many times they choose the project with the higher NPV. Ask for a sentence of justification too.

**Analysis.** Compare the proportion of right answers between the groups, with a confidence interval. Register the plan before collecting the data.

**Threats to validity.** Cases on paper have no boss and no bonus. Those who studied finance recognise the trick; ask about training and analyse them separately. Five pairs cover few shapes of flow.

**What the result would change.** If showing the two side by side solves it, the correction belongs to the form, not to training.

# lembrar
## Where the discussion is open

::: aberto Why does the IRR survive?
Some see ignorance, some see a correction for a taste for large projects [@berkovitch2004], and some see a proper answer to doubt about the rate [@sokolov2024, p. 3]. Surveys of use do not settle it, because they ask *whether* the IRR is used, not *what for*. **How to investigate:** read minutes and approval forms and record at what point each measure appears and which one is cited when the two disagree. **Threat:** documents record the justification, which may have come after the decision.
:::

::: aberto What rate should a thirty-year contract have?
A fixed rate gives security to those who invest and may cost users dearly. A floating rate does the opposite. Barbosa, Guerra and Sampaio discuss flexible forms for concessions [@fgv2019, p. 72]. **How to investigate:** compare contracts with and without an adjustment of the rate, by number of bids, toll and works delivered. **Threat:** flexible contracts were born in another era, with other interest rates. **What would change the conclusion:** auctions with a flexible rate that attract as many bids as fixed-rate ones, in the same period.
:::

::: aberto Is the problem of multiple IRRs rare in technology?
Ben-Horin and Kroll say that it is rare in general [@benhorin2012]. Our simulation agrees, with invented flows. We did not find, in this search, a count in real technology projects, where switching off and leaving a contract weigh heavily. **How to investigate:** gather approved flows from one organisation, include the exit costs and apply the two tests in this lesson. **Threat:** the exit cost is often missing from the files, and it is what creates the problem.
:::

## What would make this lesson change its mind
**"Decide by NPV."** Sokolov's theorem and Berkovitch and Israel's model show two worlds in which another measure is preferable: when the rate is the great doubt, and when those who report the flows have an interest. If your company lives in the second world, fixing the incentive comes before discussing the formula.

**"Funds' IRRs mislead."** The study by Albertus and Denes measures one form of distortion, in North American funds. Other markets and other periods may be different.

**"The rate of the first concessions was too high."** It depends on what the risk of investing in a road for 25 years was worth in 1995. Measured afterwards, every risk that did not happen looks expensive.

## If you keep three sentences
1. The IRR is the yield on the money **that is still inside**. It knows neither the size nor where the money that left has gone.
2. To choose between two, look at the NPV or at the IRR **of the difference**.
3. When the IRR rises and the gain in money falls, believe the money.

The percentage comes back in the next lesson, without dates. In [aula:payback] you will see what is lost when the sum forgets time altogether.
