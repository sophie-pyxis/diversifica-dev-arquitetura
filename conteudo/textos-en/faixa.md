# ideia
## A range is a claim about a series of promises
The co-operative was wrong five times in ten. Look only at the fridge, which fitted its range, and ask whether that quote was right. The question has no answer. A 90% range can fail and still be good, because it promised to fail one time in ten. It can succeed and be bad, if it only got lucky.

Magne Jørgensen, Karl Halvor Teigen and Kjetil Moløkken, of the Simula laboratory and the University of Oslo, start from this point. A single estimate can be compared with the outcome. A single range has nothing to be compared with: only over a long run can the share of hits be set beside the stated confidence [@jorgensen2004, p. 3].

::: definicao Prediction range, coverage and calibration
A **prediction range** with confidence $1-\alpha$ is a pair of numbers, minimum $L$ and maximum $U$, stated before the outcome $X$, with the claim that $\Pr(L \le X \le U) = 1-\alpha$. For 90% confidence, $\alpha = 0.10$.

The **observed coverage** is the share of outcomes that fell inside the ranges checked so far. A forecaster is **calibrated** when, over many forecasts, observed coverage stays close to the confidence they stated.
:::

Two consequences change Monday's work. First, the unit of assessment is a person's or a team's **collection** of ranges, and never one range. Holding someone to account for a single miss is a mistake in statistics before it is a mistake in manners. Second, without a record made beforehand, the words "90%" can be neither true nor false. They are decoration.

## Calibration alone is not enough, and a joke proves it
Picture a crafty forecaster. In nine of every ten quotes she writes "0 to 1,000 days". In the tenth she writes "3 to 4 minutes". She is right nine times in ten, perfectly calibrated, and helps nobody.

That is why the literature judges two qualities at once. Tilmann Gneiting and Adrian Raftery, of the University of Washington, use a score that charges for coverage and also for width, and rewards those who manage to be narrow without lying [@gneiting2007, p. 370]. The Simula group says the same for software: of two people with the same hit rate, the one who gives narrower ranges knows more or makes better use of what they know [@jorgensen2004, p. 4].

```svg alt="A grid of four boxes. Bottom axis: wide or narrow range. Side axis: keeps its word or not. The good box is narrow and keeps its word" legenda="Find the co-operative: bottom right. Widening moves it up and to the left. Only learning about the work leads to the green box."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="70" y="20" width="150" height="110" rx="10" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><rect x="236" y="20" width="150" height="110" rx="10" fill="#12302a" stroke="#34d399" stroke-width="3"/><rect x="70" y="146" width="150" height="110" rx="10" fill="#1b2028" stroke="#94a3b8" stroke-width="2"/><rect x="236" y="146" width="150" height="110" rx="10" fill="#3a1d22" stroke="#fb8b8b" stroke-width="2"/><g font-size="15" text-anchor="middle" fill="#e6edf3"><text x="145" y="60" font-weight="700">honest</text><text x="145" y="84">"0 to 1,000</text><text x="145" y="104">days"</text><text x="311" y="60" font-weight="700" fill="#34d399">useful</text><text x="311" y="84">the forecasters</text><text x="311" y="104">in Denver</text><text x="145" y="196" font-weight="700">lost</text><text x="145" y="220">wide and wrong</text><text x="311" y="186" font-weight="700" fill="#fb8b8b">confident</text><text x="311" y="210">"90%", and only</text><text x="311" y="230">5 in 10 fit</text></g><path d="M250 162L216 126" fill="none" stroke="#facc15" stroke-width="3"/><path d="M206 115l16 6l-10 9z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M250 162L216 126"/></circle><g font-size="15" fill="#a9b7c6"><text x="145" y="280" text-anchor="middle">wide range</text><text x="311" y="280" text-anchor="middle">narrow range</text><text x="34" y="72" text-anchor="middle">keeps</text><text x="34" y="92" text-anchor="middle">its word</text><text x="34" y="200" text-anchor="middle">does</text><text x="34" y="220" text-anchor="middle">not</text></g><text x="200" y="314" font-size="15" text-anchor="middle" fill="#facc15">widening mends the word, not the knowledge</text></svg>
```

## Overconfidence is three things, and a range shows one
"You are all too confident" is a vague sentence. Don Moore and Paul Healy read the literature and separated three phenomena that had been given one name [@moore2008, p. 502]:

- **Overestimating** your own performance: thinking you got eight right when you got five.
- **Placing yourself above** others: thinking you are among the best.
- **Excessive precision**: being too sure of the value. The range comes out narrow.

The three do not travel together. On hard tasks, people overestimate their own result and at the same time judge themselves worse than others. On undemanding ones, the reverse happens. Excessive precision was the most persistent of the three [@moore2008, p. 502]. Denis Hilton and colleagues came close to this by another route: measures of positive illusions about oneself, such as the tendency to feel above average, did not correlate with how narrow a person's ranges were [@hilton2011].

The consequence is practical and kind. A range that is too narrow does not prove arrogance. A modest person, who speaks softly and thinks herself worse than her colleagues, may give ranges as narrow as those of someone who boasts. A sermon on humility will not solve the problem.

## Six neighbours that look like a range
The same notation, "6 to 17", appears with six meanings. Mixing them up starts many endless arguments.

| Name | What it claims | What it does not claim |
|---|---|---|
| Prediction range | Where the **next** outcome should fall | Where the average is |
| Confidence interval | How precisely an **average** or other parameter is known | Where the next case falls |
| Observed minimum and maximum | What has already happened | What can still happen |
| Contract tolerance | How late you can be without a penalty | How often the deadline is met |
| Service level expectation | A period and the chance of meeting it, from the record | A guarantee for one item |
| Buffer | Time set aside to protect a date | The uncertainty of each task |

The second row is the costliest mix-up. With a thousand past repairs, the average is known very precisely, perhaps "9.4 days, give or take 0.2". The next repair may still take 5 or 20. Anyone who presents the interval for the average as if it were the range for the next case is handing over a certainty they do not have, with correct arithmetic.

The fifth row is the Kanban version. The guide asks for exactly two parts, an elapsed time and a probability, preferably based on history; with no history, it accepts a best guess until there is data [@kanban2025]. How to draw that number from the past by sampling is the subject of [aula:previsao]. The sixth belongs to [aula:buffer].

## Three traditions ask different things of a forecaster
The idea of checking the probabilities people state was not born in project management. Three traditions built it, and they still disagree.

**Meteorology** wanted to know whether weather forecasters could state honest numbers. In 1974 Allan Murphy and Robert Winkler published the Denver experiment, in which four experienced forecasters gave ranges for maximum and minimum temperature [@murphy1974]. The test is the one in this lesson: count.

**Decision psychology** found the opposite in classrooms. In the classic study by Marc Alpert and Howard Raiffa, as reported by Yaniv and Foster, students gave 98% ranges. They should have missed 2% and missed 42% [@yaniv1997, p. 21-22]. From there came the picture of a very stubborn human flaw.

The third tradition asks **for whom** the estimate is made. Ilan Yaniv and Dean Foster proposed judging a range as part of a conversation. Listeners want accuracy and they want information, and the two compete. "Inflation will be 2% to 20%" has an excellent chance of being right and is no use for choosing a mortgage [@yaniv1997, p. 22]. On this reading, the narrow range is a concession to the listener, and not an error of arithmetic.

People in the first tradition train and measure. People in the second correct the person. People in the third change the question and what happens after the answer. The section on what goes wrong shows the evidence each of them has.

# imagine
## What the baker's oven teaches and what it hides
**Where it is right.** Her sentence has all three parts: range, chance and condition. And anyone walking past at 6.20 can check the chance.

**Where it misleads.** Bread repeats every day, in the same oven, with the same recipe. Projects do not. The weather forecaster also lives in the world of bread: many similar forecasts and an answer the next day. A team that delivers three systems a year gathers thirty cases in ten years, and by the end of the decade the team, the technology and the clients are different. The baker learns to be calibrated almost without trying. People who run projects have to build the calendar on purpose.

**What it hides.** The condition "if the flour arrives the day before" looks like an honest detail. Suppose the flour arrives on time only 60% of the days. The sentence is still true and the driver is let down on nearly half of them. The chance of the condition itself has to be visible. The part on how it works inside does that sum.

# preveja
## Almost everyone predicts that "90%" will widen the range
Before seeing the count, people tend to bet on 7 hits: "90% must be an exaggeration, but not by much". Research suggests a deeper reason for the surprise. The percentage requested hardly enters the mental sum.

In study C by the Simula group, 105 computing students estimated the effort for the same program. One group had to give a 50% range, another 75%, another 90%, another 99%. The width should have grown a lot. If the error followed the normal curve and a width of 0.8 were right for 50%, the 90% range would need 2.0 and the 99% one, 3.1. The medians observed were 0.8, 0.7, 0.7 and 0.7 [@jorgensen2004, p. 13].

::: limite What this study does not prove
They were students on an introductory course, each person saw only one confidence level, and nobody wrote the program. The article itself warns that the same person would probably widen the range if given the two requests side by side [@jorgensen2004, p. 14]. Ferdinand Langnickel and Stefan Zeisberger report, in another setting, that felt confidence did not change either when the requested level changed [@langnickel2016].
:::

If this holds for your team, asking for "99% instead of 90%" does not buy safety. It buys a bigger number in the sentence.

## "Probably by Friday" is a range with no number
Many teams flee the percentage with a word: probable, almost certain, unlikely. The word sounds humbler. It only hides the disagreement.

José Emerson Firmino, in a dissertation for the joint programme of UnB, UFPB and UFRN, in Brazil, asked 48 independent auditors what percentage matches certain terms in Brazilian accounting standards. These are people whose job is to apply those words. For **probable**, the mean was 73%, and answers ran from 0 to 100. For **remote**, the mean was 19%, and answers ran from 0 to 90 [@firmino2011, p. 36-37]. Some extremes may be mistakes in filling in the form, as the author himself suggests. Even without them, two auditors can read the same sentence and decide to record, or not to record, the same amount.

The UN climate panel tried to solve this with a dictionary. In its guide for report authors, "likely" means a 66% to 100% chance, and the text recommends giving the numerical range when there is enough information [@ipcc2010, p. 3]. David Budescu and colleagues tested how the words are read, with samples from 24 countries and 17 languages. People pulled the terms towards 50%, more than the authors intended, and the pattern was repeated across the languages tested [@budescu2014].

The rule that remains is short: **word and number, in the same sentence**. "Probable, 8 in 10" gives the person the tone and the size. The word alone leaves them free to hear what they already wanted.

## More experience should improve the range, and it improves something else
The second common prediction is "ask the most technical person". In study B, twenty professionals at a Norwegian company estimated a finished project that had taken about 2,400 hours. Only 2 of the 20 ranges of 90% included that value. Both came from managers of client relations. No developer, no project manager and no designer got it right [@jorgensen2004, p. 11].

The authors' reading: people who know the details build a list of activities, and the list forgets what nobody knew. People who do not know them compare the whole with other projects. It is the difference between looking inwards and looking outwards, developed in [aula:atraso]. One project proves no rule, and the study says so. It is reason enough to doubt the sentence "she knows the code, so her range is good".

In Brazil the picture is not uniform. Caio Ferreira, in a dissertation at the University of São Paulo, ran three experiments with finance professionals and found more overconfidence among the more experienced; adding information raised confidence without improving accuracy [@ferreira2001, p. 88]. Thais Crabbi, Clésia Pereira and César Tibúrcio Silva gave general knowledge questions to 270 students and 154 professionals. They found the bias in both groups, with averages that varied by field and degree, and warn that some averages were pulled by a single category [@crabbi2019, p. 183-186]. Both were convenience samples, and neither is about deadlines. They let us say that the phenomenon appears here, and not who has more of it.

## The people who receive the range also predict badly
The client makes a forecast of her own: how much the workshop's word is worth. Teigen and Jørgensen ran five experiments on this. Faced with 90% ranges given by other people, participants trusted them far less than the number said, sometimes 50% or less [@teigen2005]. Iolanda, when she answers "so I will count on 15", is in good company.

The listener's discount sets a trap. If everyone discounts, those who start telling the truth are discounted too. A workshop that corrects its range without **showing the record** loses twice: it alarms people with a bigger number and still earns no credit. That is why the lesson's sentence ends with "that is how it went in 9 of the last 10 repairs". The count is what gives the client a reason to stop discounting.

# rodar
## How many hits are enough to doubt the "90%"
The co-operative counted 5 in 10. Could it be bad luck? If each range really had a 90% chance, and one repair did not influence another, the number of hits would follow the binomial distribution. The chance of 5 hits or fewer is:

$$ \Pr(K \le 5) = \sum_{k=0}^{5} \binom{10}{k}\, 0.9^{k}\, 0.1^{10-k} \approx 0.0016 $$

About one in 600. Ten cases were enough because the error was enormous. Smaller errors hide better.

```python rodar
from math import comb


def up_to(k, n, p):
    """chance of k hits or fewer in n ranges"""
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1))


print("5 or fewer in 10, if it were 90%:", round(up_to(5, 10, 0.9), 4))
print()
print("cases  alarm at  false alarm  spots 80%  spots 50%")
for n in (10, 20, 30, 50):
    cut = max(k for k in range(n) if up_to(k, n, 0.9) <= 0.05)
    print(
        f"{n:5}  {cut:5} or -  "
        f"{up_to(cut, n, 0.9):10.1%}  "
        f"{up_to(cut, n, 0.8):9.0%}  "
        f"{up_to(cut, n, 0.5):9.0%}"
    )
```

The table answers the question of anyone who wants to start: "how many cases do I need?". The "alarm at" column says at how many hits the 90% promise becomes hard to sustain, accepting up to 5% of false alarms. With 10 cases, only 6 hits or fewer sound the alarm. Someone who is really right half the time is found out in 83% of checks. Someone who is right 80% of the time nearly always gets through: they are caught in 12%. Even with 50 cases, the difference between 90% and 80% shows up in little more than half the attempts.

The honest reading has two ends. **A gross error shows early**, and it is the error research usually finds. **A fine difference cannot be measured in an ordinary team**, and anyone who claims "our calibration rose from 82% to 88% this quarter" is reading noise.

## How much a count of ten cases knows
There is another way to say this. After counting the hits, which true chances remain plausible? The table uses the exact Clopper and Pearson interval, with 95% confidence, worked out for this lesson.

| Count | Share | Chances still plausible |
|---|---|---|
| 5 in 10 | 50% | 19% to 81% |
| 9 in 10 | 90% | 56% to 99.7% |
| 18 in 20 | 90% | 68% to 99% |
| 45 in 50 | 90% | 78% to 97% |
| 90 in 100 | 90% | 82% to 95% |

```svg alt="Five horizontal bars. The one for 5 in 10 runs from 19 to 81; those for 90 per cent shrink from 56-99.7 with ten cases to 82-95 with a hundred" legenda="The dot is the share counted; the bar is what may still be true. Compare the lower four: the share is the same, 90%, and only the number of cases shortens the bar."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><g stroke="#2b3746" stroke-width="1.5"><path d="M110 30V240M170 30V240M230 30V240M290 30V240M350 30V240"/></g><g stroke-width="10" stroke-linecap="round"><path d="M141 50H319" stroke="#fb8b8b"/><path d="M252 95H374" stroke="#6aaeff"/><path d="M290 140H371" stroke="#6aaeff"/><path d="M320 185H365" stroke="#6aaeff"/><path d="M332 230H360" stroke="#34d399"/></g><g fill="#e6edf3" stroke="#0f1419" stroke-width="2"><circle cx="230" cy="50" r="8"/><circle cx="350" cy="95" r="8"/><circle cx="350" cy="140" r="8"/><circle cx="350" cy="185" r="8"/><circle cx="350" cy="230" r="8"/></g><g font-size="15" fill="#e6edf3"><text x="12" y="55">5 in 10</text><text x="12" y="100">9 in 10</text><text x="12" y="145">18 in 20</text><text x="12" y="190">45 in 50</text><text x="12" y="235">90 in 100</text></g><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="110" y="264">10%</text><text x="230" y="264">50%</text><text x="350" y="264">90%</text></g><text x="200" y="290" font-size="15" text-anchor="middle" fill="#facc15">more cases, shorter bar</text></svg>
```

Notice an irony. The claim "we are right 9 times in 10" needs a range too, and with ten cases it is a wide one. That is why the raw count, with the number of cases in view, is more honest than the percentage: "9 of the last 10" already shows how much is known.

## The factor 1.71 covers the past; the future asks for one step more
The co-operative chose 1.71 because it was the eighth smallest overrun out of ten. In the record, 8 in 10 would have fitted. And the **next** repair? Intuition says 80%. The right answer is a little lower.

::: teorema The chance that the next one fits
Let $R_1, \dots, R_n$ be the ratios between the time taken and the maximum promised, in $n$ past cases, and $R_{n+1}$ that of the next. Suppose the $n+1$ values are exchangeable, meaning no order of arrival is more likely than another, and that there are no ties. If $R_{(k)}$ is the $k$-th smallest value of the past, then $\Pr(R_{n+1} \le R_{(k)}) = \dfrac{k}{n+1}$.
:::

::: demonstracao
Put the $n+1$ values in order, including the future one. As no order is more likely than another, the position of $R_{n+1}$ in that queue has the same chance, $1/(n+1)$, of being any from $1$ to $n+1$.

The next value falls below $R_{(k)}$ exactly when its position in the full queue is $1, 2, \dots$ or $k$. Indeed, if it is in position $j \le k$, there are $j-1 \le k-1$ past values below it, so the $k$-th of the past is above. If it is in position $j > k$, there are already at least $k$ past values below it. That makes $k$ favourable positions out of $n+1$.
:::

With $n=10$ and $k=8$, the chance is $8/11 \approx 73\%$. For the next one to fit with at least 80%, we need $k/11 \ge 0.8$, that is, $k=9$: the factor 1.75, from the iron, with a chance of 82%. For 90%, we need the largest of all, 1.80, and the chance is 91%. With fewer than nine cases, no past value guarantees 90%.

For Iolanda's oven, moving from 1.71 to 1.75 takes the maximum from 17 to 17.5 days. The practical difference is half a day. The difference in meaning is larger: the lesson's sentence, "would have covered 8 of the last 10", describes the record and is correct. "Will cover 8 of the next 10" would be another claim, and would need the next factor up.

This reasoning has a name in current statistics. **Conformal prediction** uses the same count of positions, with the same correction from $n$ to $n+1$, to give ranges to machine learning models without assuming any curve [@angelopoulos2021, p. 4-5]. The workshop, with pencil and paper, does the ten-case version.

::: limite What "exchangeable" demands
The guarantee holds on average across similar repairs. It does not hold if the workshop changed supplier in August, if the next repair is of a kind never seen before, or if difficult cases are now turned away. Angelopoulos and Bates call this guarantee **marginal**: it holds overall, and not for each group [@angelopoulos2021, p. 4].
:::

## Eighty per cent overall can be forty for someone
The word "marginal" hides a possible injustice. Suppose 100 repairs, with invented numbers: 70 on ordinary appliances, where the range is right 95% of the time, and 30 on old ones, where it is right 45% of the time.

$$ 0.70 \times 0.95 + 0.30 \times 0.45 = 0.665 + 0.135 = 0.80 $$

The sheet on the wall says "80%, as promised". People with an old fridge, usually those with less money to replace it, get a promise that fails more than half the time. The correction is cheap: separate the count by type when there are enough cases, and write "for appliances of this type" on the quote.

## The score that rewards the truth
What remains is to join coverage and width in one number. The interval score, which Gneiting and Raftery trace to work by Dunsmore and by Winkler around 1970, does that [@gneiting2007, p. 370]. Lower is better:

$$ S_\alpha(L,U;x) = (U-L) + \frac{2}{\alpha}\,\max(L-x,\,0) + \frac{2}{\alpha}\,\max(x-U,\,0) $$

The first term charges for width. The others charge for the miss, in days, at a high price. For 90% confidence, $\alpha = 0.1$ and each day outside costs 20 points. For 50%, it costs 4. The more confidence you declare, the more you pay for being wrong.

::: teorema Lying in the range worsens the expected score
Suppose you believe that $X$ has a continuous distribution $F$, with a finite mean. The expected score $E[S_\alpha(L,U;X)]$ is smallest when $F(L)=\alpha/2$ and $F(U)=1-\alpha/2$.
:::

::: demonstracao
Write $g(U) = U + \frac{2}{\alpha} E[\max(X-U,0)]$. The function $\max(x-U,0)$ is convex in $U$, expectation preserves convexity and so does adding $U$, so $g$ is convex. Its derivative is $g'(U) = 1 - \frac{2}{\alpha}\Pr(X>U)$. It is zero when $\Pr(X>U)=\alpha/2$, that is, $F(U)=1-\alpha/2$. By convexity, that point is a minimum.

For $L$, the term is $h(L) = -L + \frac{2}{\alpha}E[\max(L-X,0)]$, also convex, with derivative $-1+\frac{2}{\alpha}F(L)$, which vanishes at $F(L)=\alpha/2$. The two terms are separate, and the point found satisfies $L<U$ because $\alpha/2 < 1-\alpha/2$. So it minimises the sum.
:::

A rule with this property is called **proper**: the best strategy is to say what you believe [@gneiting2007, p. 359]. Compare it with the rules companies use without writing them down. "Praise whoever gave the smallest range" has lying low as its best strategy. "Punish every miss" has "0 to 1,000 days" as its best strategy. Only a rule that charges for both leaves room for the truth.

Apply it to the ten repairs, with the maximum multiplied by several factors. The 1.71 of the first pass is 12 ÷ 7, the television, rounded; the program uses the exact fraction.

```python rodar
cases = [
    (5, 8, 7),
    (3, 5, 9),
    (10, 14, 13),
    (4, 6, 6),
    (2, 4, 7),
    (8, 12, 15),
    (6, 9, 8),
    (5, 7, 12),
    (3, 6, 5),
    (7, 10, 14),
]


def score(l, u, x, alpha=0.1):
    outside = max(l - x, 0) + max(x - u, 0)
    return (u - l) + 2 / alpha * outside


print("factor    width     hits  score (90%)")
for f in (1, 14 / 10, 12 / 7, 9 / 5, 2.5):
    ranges = [(l, u * f, x) for l, u, x in cases]
    width = sum(u - l for l, u, x in ranges) / 10
    inside = sum(l <= x <= u + 1e-9 for l, u, x in ranges)
    mean = sum(score(*c) for c in ranges) / 10
    print(f"{f:6.2f}  {width:7.1f}  {inside:7}  {mean:10.1f}")
print('"0 to 40 days" for all: score 40.0')
```

The original ranges score 40.8, slightly worse than telling everyone "0 to 40 days". It is a harsh and informative result: the precision the workshop offered was so false that it was worth less than an almost empty sentence. The factor 1.8 is the best on the list. Widening to 2.5 makes things worse again, because the extra width buys no new hit.

::: experimento Try it with your team over a month
Choose tasks that finish within two weeks. Before starting each one, write down minimum, maximum and 80% confidence. At the end, note the outcome without discussing blame. With ten cases, count the hits and work out the score with $\alpha=0.2$. Then change **one** thing, for example asking about the ends before the likely value, and repeat with another ten. Comparing 10 with 10 only shows large differences, as the alarm table warned. Use it to decide what to try next.
:::

# linhas
## The full sentence has seven fields, and each one closes a gap
"6 to 17 days, 80%" still leaves questions. Calendar days or working days? Counted from when? Ready in the workshop or at the client's home? A range can only be checked if two people, reading the sentence months later, mark "inside" or "outside" in the same way. It is the problem of [aula:operacional], applied to the future.

| Field | Question | For Iolanda's oven |
|---|---|---|
| Event | What counts as the end? | Oven tested and ready at the counter |
| Start | Counted from when? | From the day she approved the quote |
| Unit | What is a day? | Calendar days |
| Range | Between which values? | 6 to 17, with a likely value near 8 |
| Chance and basis | How often, and counted where? | A maximum like this covered 8 of the last 10 repairs |
| Condition, with its own chance | What does it depend on, and does that usually happen? | Part by Tuesday; it came on time in 6 of the last 10 orders |
| Notice | When and how does the other person find out? | A message on Wednesday, even if all is well |

The sixth field is the one most often missing, and the handiest for hiding risk. The order figures are invented. The next section shows the damage.

## The chance of the condition multiplies yours
Suppose the workshop meets 90% of deadlines when the part arrives, and 20% when it does not. The sentence "90% if the part arrives by Tuesday" is true. The client, though, lives in a world where the part sometimes does not arrive. By the law of total probability:

$$ \Pr(\text{on time}) = 0.9 \times 0.6 + 0.2 \times 0.4 = 0.54 + 0.08 = 0.62 $$

The 90% in the sentence became 62% in her life. If the part arrived 95% of the time, the sum would give 86.5% and the condition would be almost a detail. So there is a test for deciding what to write:

- A condition that is **almost always** met: write it in ordinary type, at the end.
- A condition that fails **now and then**: write it with its own frequency, and also give the chance without the condition.
- A condition that fails **a lot**: it is not a condition, it is the main part of the risk. Put it inside the range.

A list of conditions that never fails to protect the person promising is a warning sign. Each item moves a risk to whoever receives the sentence. That can be fair, if the client controls the item (approving the quote, granting access). It is unfair when she neither controls it nor hears about it.

## "Give me one number" is a fair request, and the answer depends on cost
Many good people treat a request for one number as ignorance. It is usually necessary: the bus leaves at a set time, the contract carries a date. The useful question is **which** point of the range to hand over. The answer is not in the range. It is in what happens when you miss on each side.

::: teorema The right number is a quantile
Suppose each spare day costs $c_s$ and each late day costs $c_a$, both positive, and that $X$ has a continuous distribution $F$. The deadline $q$ that makes the expected cost smallest satisfies
$$ F(q) = \frac{c_a}{c_a + c_s} $$
:::

::: demonstracao
The expected cost is $C(q) = c_s E[\max(q-X,0)] + c_a E[\max(X-q,0)]$. Both terms are convex in $q$, so $C$ is convex. The derivative of the first is $c_s F(q)$ and that of the second is $-c_a(1-F(q))$. Setting the sum to zero, $c_s F(q) = c_a - c_a F(q)$, and so $F(q)=c_a/(c_a+c_s)$.
:::

Use the ten durations from the part on mixing up two counts: 6, 7, 8, 9, 10, 11, 12, 14, 18 and 25 days. With ten separate values instead of a curve, the minimum can be a whole stretch.

| Situation | Cost of a spare day | Cost of a late day | Share to cover | Cheapest deadline |
|---|---|---|---|---|
| Adding into an internal budget | 1 | 1 | 50% | 10 to 11 days |
| Restaurant with no spare oven | 1 | 4 | 80% | 14 to 18 days |
| Party with a fixed date | 1 | 9 | 90% | 18 to 25 days |
| Workshop pays dearly to store the finished item | 3 | 1 | 25% | about 8 days |

The same workshop, with the same information, gives four honest numbers. The clash between "you are stalling" and "you are optimists" is often an argument about costs nobody said out loud. Ask first: **what happens if it is ready three days early? And three days late?**

```svg alt="Two lopsided V-shaped cost curves. When lateness costs four times more, the lowest point moves to the right, from near 10 to near 14 days" legenda="Each line is the average cost of promising that deadline, with the lesson's ten durations. Find the lowest point of each. The information about the repairs is the same; only the price of lateness changed."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><path d="M50 20V240H390" fill="none" stroke="#64748b" stroke-width="2"/><path d="M90 65L107 90L124 110L141 125L158 135L192 145L260 145L294 135L379 110" fill="none" stroke="#fb8b8b" stroke-width="4"/><path d="M90 194L107 198L124 200L141 200L158 198L192 190L260 166L294 150L379 110" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="132" cy="200" r="8" fill="#6aaeff" stroke="#e6edf3" stroke-width="2"/><circle cx="192" cy="145" r="8" fill="#fb8b8b" stroke="#e6edf3" stroke-width="2"/><path d="M132 208V240M192 153V240" stroke="#facc15" stroke-width="2" stroke-dasharray="4 5"/><g font-size="15" fill="#e6edf3"><text x="112" y="50" fill="#fb8b8b" font-weight="700">late costs 4, spare costs 1</text><text x="208" y="214" fill="#6aaeff" font-weight="700">both cost 1</text></g><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="90" y="262">8</text><text x="132" y="262" fill="#facc15">10.5</text><text x="192" y="262" fill="#facc15">14</text><text x="260" y="262">18</text><text x="379" y="262">25</text><text x="220" y="286">promised deadline, in days</text></g><text x="44" y="16" font-size="15" fill="#a9b7c6">average cost</text></svg>
```

There is an ethical warning inside the formula. **Whose** costs are they? A workshop that counts only its own costs tends to promise early, because lateness hurts the client. The theorem does not correct this. It makes you write $c_a$ down and, once it is written, someone asks who pays it.

## How you ask changes the range you hear
The usual question is "what are the minimum and maximum, with 90% certainty?". It is also the one that yields the worst ranges. There are tested alternatives.

**Spread the chance over every possibility.** Uriel Haran, Don Moore and Carey Morewedge showed the whole scale, cut into slices, and asked for the chance of each slice, adding up to 100%. Then they worked out the 90% range. In the first experiment, with 103 people predicting the temperature in Pittsburgh a month ahead, the range asked for directly was right 74% of the time and the constructed one 88%. In the second, with 116 people, the difference was 29% against 74% [@haran2010, p. 470-471]. The gain came from more inclusive ranges, and not from a better centre.

**Ask about each end separately.** Instead of a pair, two questions: "what period has only a 5% chance of being beaten?" and "what period has only a 5% chance of being exceeded?". The gain reported by Soll and Klayman was modest, according to Haran and colleagues, and in their own experiment the two ends were right the same 74% of the time as the direct range [@haran2010, p. 468-470].

**Fix the range and ask for the chance.** The Simula group reports an experiment of its own in which replacing "give the 90% range" with "what is the chance of falling between half and double?" removed the overconfidence [@jorgensen2004, p. 17]. The article presents this as a path to test in real settings, and not as a finished recipe.

A fifteen-minute script, put together for this lesson from those pieces:

1. Start with the worst end. "Tell me how this repair could take 20 days." Write the stories down before mentioning a number.
2. Draw the whole scale in slices: up to 5, 6 to 8, 9 to 12, 13 to 17, 18 to 25, more than 25.
3. Each person spreads 20 beans over the slices, in silence. Each bean is worth 5%.
4. Show them together. Ask anyone who left the last slice empty: "has it never happened, not even once?".
5. Only then read off the range: remove beans from the ends until what is left is the chance you want to state.
6. Compare with the record. If the record disagrees, whoever wants to keep the narrower range writes down why.

Step 6 reverses the burden. History wins by default, and the exception needs an argument.

::: limite Where the slices method has a border
The experiments by Haran and colleagues used temperature, a quantity everyone knows and which does not react to the forecast. Deadlines react: the promised date changes the work. The design of the slices matters too. With twice as many slices, the observed hit rate was lower, although the difference did not pass the study's statistical test ($p = 0.08$) [@haran2010, p. 471]. In this search we did not find a test of the method with software deadlines in real projects.
:::

## Not every chance has the same basis
Two people say "80%". One counted twenty cases. The other had a feeling. The percentage is identical and its worth is not. The climate panel's guide uses **two** scales for this reason: one for the chance of the event and another for confidence in the statement itself, which depends on the amount and quality of evidence and on how far the sources agree [@ipcc2010, p. 1-3]. A plan can do the same, with a short label.

| Where the chance came from | How to say it | What to do next |
|---|---|---|
| Your own record, similar work | "9 of the last 10 repairs of this type" | Check the next one |
| Another organisation's record | "In similar workshops, 9 in 10; not yet in ours" | Start your own record |
| Several people, separately | "Three of us spread the beans; it came to about 80%" | Keep the ranges and count later |
| One person, off the top of her head | "Zuleide's guess, with no count" | Do not sign a contract on it |
| Nobody knows | "No basis for a chance" | Spend two days finding out |

The last row is the hardest to write and the cheapest of all. A number invented to fill the field goes into the spreadsheet, loses its label and, three meetings later, is quoted as data. The label must stay **stuck** to the number, in the same cell. It is the version, for deadlines, of the care that [aula:risco] asks for with probabilities.

The table also settles a frequent quarrel. People who distrust ranges say "the percentage gives a guess an air of science". They are right about the fourth row and wrong about the first. The remedy is to show which row you are on, instead of banning the number or pretending it came from on high.

## Combining several people's ranges means pushing the ends out
Four people give four ranges. Averaging the ends looks fair. Saemi Park and David Budescu reanalysed two data sets and tested several recipes. The average hardly improves the hit rate. When all the ranges are narrow and circle the wrong place, the average is narrow and circles the wrong place.

The recipe that best balanced hits and width was the **quartiles**: the first quartile of the minimums and the third quartile of the maximums [@park2015, p. 130 and 134]. In shop-counter English: put the maximums in order and choose a high one, without taking the highest. Using the smallest minimum and the largest maximum overshoots and yields ranges that are too wide.

The authors add the caveat that prevents mechanical use: the advantage appeared in data with a great deal of overconfidence. With people who are already almost calibrated, the picture changes [@park2015, p. 140]. The right order, then, is to count first and choose the recipe later.

And there is a social cost. If the team talks before writing, the ranges come out alike, and combining four copies adds no information. In Simula's study B, the teams that discussed were right 40% of the time, against 10% for people alone, because discussion raised the likely value, and not because it widened the range [@jorgensen2004, p. 11]. Writing alone and talking afterwards makes use of both.

## Ten 90% ranges do not add up to one 90% range
One caution remains for anyone with several tasks. The plan has ten tasks, each with its own 90% maximum. Does adding the ten maximums give the 90% maximum of the whole?

It depends on what links the tasks. If they do not influence each other, it is rare for all of them to go badly together, and the sum of the maximums exaggerates. If a common cause hits them all, such as the absence of the same person, they go badly at the same time, and the sum of the maximums comes close to the truth. The sum for tasks in sequence is in [aula:pert], and where to keep the difference is in [aula:buffer].

For **checking**, the link between tasks misleads in another way. If the ten ranges came from the same week, the same project and the same person who was off ill, you do not have ten cases. You have one case counted ten times. The chance of 0.0016 in the previous part assumes repairs that do not influence each other. With a common cause, five misses in ten are far less surprising. So the checking sheet should gather work from different months and clients, and any cause that repeats goes in a column of its own.

## A range has a use-by date
A range describes what was known on the day it was stated. The 6 to 17 day repair, on the tenth day, without the part, is no longer a range of 6 to 17. Think about what the record says now: of the repairs that reached the tenth day unfinished, how many were done by day 17?

Use the lesson's ten durations. At the start, 9 in 10 finish by day 18. After ten days unfinished, the durations 11, 12, 14, 18 and 25 remain. Of those five, four finish by day 18: the chance has fallen from 90% to 80%. After fourteen days, 18 and 25 remain: it has fallen to 50%. Nobody worked badly in the meantime. **Time that has passed without an ending is already information**, and it nearly always points the same way.

Hence the "notice" field in the sentence. Set the date for revising the range **before** you need it, at some point between the likely value and the maximum. The conversation on day ten, with options in hand, is a different conversation from the one on day 17. How to hold it is the subject of [aula:renegociar].

## What Brazilian law asks of a quote
The co-operative's case is a consumer relationship, and there the range meets the law. Brazil's Consumer Protection Code obliges anyone who provides a service to hand over a prior quote with the price of labour and materials, the payment terms and **the start and end dates** (art. 40). The quoted price is valid for ten days, unless agreed otherwise (§ 1), and an approved quote binds both sides and changes only by negotiation (§ 2). Among the abusive practices is failing to set a deadline for meeting the obligation (art. 39, XII, added by Law 9.008/1995) [@cdc1990].

The prudent reading, which is this lesson's and not a court's: the range informs, and the law also wants an end date. Both fit on the same sheet. "Finished by the 17th; usually ready around the 8th" gives the date that binds and the information that helps. A range used to dodge the end date walks away from the law. For real contracts, consult a lawyer; sector rules and court decisions change the case.

## Denver: what a range that deserves the name looks like
It is worth seeing the thing work. In Murphy and Winkler's experiment, two weather service forecasters gave, each time, a 50% range and a 75% range. They did not say "50%" off the top of their heads. They answered five questions about even bets: first the temperature at which they would bet equally on above and below, then the middle of each half, and so on [@murphy1974, p. 12-13].

There were 132 forecasts. The 50% ranges contained the temperature 45.5% of the time, and the 75% ones, 73.5%. And they were useful: the average 50% range was 6.2 degrees Fahrenheit wide, against 14.8 for the range taken only from the month's history [@murphy1974, p. 23 and 26]. Knowing what is in the sky today cut the width to less than half, without breaking the promise.

| Ingredient in Denver | Does your team have it? |
|---|---|
| The question is always the same | Rarely; each project is measured its own way |
| An answer within a day | Months later, when the assumption has been forgotten |
| An outcome nobody disputes | "Done" is usually negotiated |
| A forecast that does not change the weather | The promised date changes the work |
| No prize for sounding sure | There is one, and it is big |

These are two forecasters, in one city, in the early 1970s: not a portrait of the profession. The value of the case lies in proving that calibration is possible for ordinary people with preparation, and in showing what it feeds on. A team cannot get all five ingredients for a one-year project. It can for the two-week tasks inside it.

## The sheet that holds up your word
This is the filled-in model the co-operative could pin to the wall. The data are the lesson's, plus two new invented rows.

| No. | Item | Stated on | Min. | Max. | Chance | Took | Inside? | Took ÷ max. |
|---|---|---|---|---|---|---|---|---|
| 8 | Television | 03/11 | 5 | 7 | 90% | 12 | no | 1.71 |
| 9 | Blender | 05/11 | 3 | 6 | 90% | 5 | yes | 0.83 |
| 10 | Sewing machine | 09/11 | 7 | 10 | 90% | 14 | no | 1.40 |
| 11 | Oven | 24/11 | 6 | 17 | 80% | 10 | yes | 0.59 |
| 12 | Food mixer | 27/11 | 3 | 9 | 80% | 9 | yes | 1.00 |

Four rules keep the sheet alive. The row is written **beforehand** and never erased. Nobody's name appears beside a miss; what is judged is the house rule. Cancelled and abandoned jobs go in too, marked as such, because making them vanish improves the sum without improving the work. And there is a date for rereading: every ten new rows, work out the factor again from the twenty most recent.

# quebre
## The most awkward finding is that almost nobody has the record
The mixed-up counts of the first pass assume ten durations written down somewhere. The Simula group went looking for projects whose ranges could be checked. They examined more than 100 projects in 6 organisations. About 30% used ranges for each activity. Only **3** had recorded the actual effort with the same breakdown as the estimate, and even in those some data had to be merged and split [@jorgensen2004, p. 7].

In those three, the range meant "very unlikely to be outside". The hit rates were 33%, 44% and 21%, over 49 activities. To include about 90% of outcomes, one of the projects would have needed ranges with an average width of 3.0 times the likely value; the ones it gave had 0.35 [@jorgensen2004, p. 7-8].

Three projects are too few to say "the industry is right a third of the time". What holds is the link between the two numbers. Those who do not record do not find out, and those who do not find out do not change. The calm of someone who has never been checked looks, from outside, much like the calm of someone who is right.

Outside software the pattern repeats with a far larger sample. Itzhak Ben-David, John Graham and Campbell Harvey asked finance chiefs for 80% ranges for stock market returns, over ten years. That makes more than 13,300 distributions. The outcome fell inside 36% of the time [@bendavid2010].

## Medicine found the same error where it hurts most
Nicholas Christakis and Elizabeth Lamont followed 468 patients at the end of life, in five Chicago services. At referral, 343 doctors said how long each person would still live. The actual median was 24 days. Only 20% of forecasts came within a third of the actual time; 63% were optimistic and 17% pessimistic. On the average of the ratios, the forecast was 5.3 times the time lived [@christakis2000].

Three details are useful to anyone who estimates deadlines. The error had a **side**. Those in the most experienced quarter erred less, which goes against the reading that experience never helps. And the longer the relationship between doctor and patient, the **greater** the chance of error [@christakis2000]. Being fond of someone, or of a project, seems to get in the way of the sum. That last sentence is this lesson's reading; the study shows the association, and not the cause.

The authors treat the consequence seriously: an overoptimistic forecast can delay the care the person needed [@christakis2000]. Change the scale and the lesson remains. A wrong range is no spreadsheet slip for the person who booked the party, the operation or the house move on top of it. The study measured single values, and not ranges, in one country and in the 1990s.

## Putting history on the table moved the wrong end
The co-operative solved everything by multiplying by the record. One experiment shows why it did well to **multiply**, instead of only "remembering the past when estimating".

Jørgensen and Moløkken divided 19 teams from a Norwegian company at random. All estimated the same web system. Nine of them, before giving minimum and maximum, filled in a table with the errors of similar projects in their own company. The minimum moved: it rose, on average, from 71% to 88% of the likely value. The maximum did **not**: 150% in the teams without history, 146% in those that had written it down minutes earlier. Six of the nine ended up far from the maximum their own history called for [@jorgensenmolokken2004, p. 6-8].

Read that again, because it is strange. People wrote in their own hand that many projects ran past double. Then they stated a maximum of 125%. The authors suggest three reasons: fear of looking incompetent, the belief that "we are better than average" and difficulty in turning a table into a limit [@jorgensenmolokken2004, p. 9].

The sample is small, the estimate took little more than an hour and nobody carried out the project. Even so, the finding guides the design of the process: moving from history to maximum should be **a sum done by rule**, with someone charged with asking for the reason behind each departure. That is step 6 of the script.

## Quick feedback, on its own, did not teach either
The remedy everyone prescribes is feedback: estimate, see the result, improve. Tanja Gruschke and Magne Jørgensen tested it. Five students did 14 to 18 tasks each, and ten professionals did 5, with the result shown after each one. Most began too confident and stayed that way [@gruschke2007, p. 1].

Among the students, over the first five tasks, the narrowest range was right 16% of the time with 50% confidence; over the last five, 8% with 43% [@gruschke2007, p. 9]. The interviews tell the rest. A five-minute overrun was counted as a hit. An enormous overrun was "a special case" [@gruschke2007, p. 14]. It is the same gesture as removing the bad cases from the history, done silently and in real time.

Those who improved had an explicit strategy: compare the hit rate so far with the stated confidence and adjust. The authors treat this as an important condition, and not a sufficient one [@gruschke2007, p. 1]. That is fifteen people. The direction agrees with a much larger study in another field: in a geopolitical forecasting tournament with thousands of answers, under an hour of training in probabilistic reasoning improved accuracy by 6% to 11% over the untrained group, across four years [@chang2016]. A taught rule plus checked practice worked. Practice without a rule did not.

## The market buys the wrong range, with its eyes open
If ranges that are too narrow do so much harm, why do they survive? Because they are rewarded.

In study D, 37 professionals from a Norwegian organisation, all with some management experience, compared two fictional people. Both stated 90% and gave the same likely value. One gave narrow ranges and was right 3 times in 5. The other gave wide ranges and was right 4 times in 5. The outcomes were in the table, in plain view. **Thirty-five of the 37** preferred the first [@jorgensen2004, p. 14-16]. One interviewee explained their own behaviour: a very wide range would be read as a total lack of competence.

Years later, 236 professionals from Poland, Romania and Ukraine saw four estimates of the same project. The table sums up the answers [@jorgensen2015, p. 7-9].

| Who said it | Most competent | Least competent |
|---|---|---|
| "1,020 hours" | 6% | 31% |
| "1,000 hours" | 11% | 13% |
| "between 900 and 1,100" | 74% | 1% |
| "between 500 and 1,500" | 9% | 55% |

Half were told that the project took 800 hours; the other half, 1,200. Both values lie **outside** the narrow range and inside the wide one. Even so, 69% and 55% named the narrow one as the most accurate [@jorgensen2015, p. 9].

There is good news hidden there. The moderate range beat the round number and beat the falsely precise number. People want a range. They reject the one that looks like giving up. This agrees with Yaniv and Foster's experiment on the number of UN member countries: the right answer was 159, and 90% preferred "140 to 150", which misses, to "50 to 300", which hits [@yaniv1997, p. 22].

## Four explanations for the same error, and what each tells you to do
The fact, ranges that are too narrow, is well established. The cause is not. The four candidates below do not exclude one another, but they call for different remedies.

| Explanation | Who defends it | What it predicts | Remedy |
|---|---|---|---|
| Naive sample | Juslin, Winman and Hansson | People describe well the few cases they recalled and take them for the whole world [@juslin2007] | Bring in more cases, from outside memory |
| Conversation | Yaniv and Foster | Similar widths, whatever confidence is requested, because the aim is to inform [@yaniv1997, p. 30-31] | Separate the range for deciding from the range for talking |
| Incentive | Jørgensen, Teigen and Moløkken | Worse ranges where there is an audience and a prize for looking able [@jorgensen2004, p. 18-19] | Reward the checked collection |
| Measurement | Langnickel and Zeisberger | Part of the "excess" comes from the task: people do not believe the 90% they were asked to write [@langnickel2016] | Ask how much confidence they have in the range they gave |

The fourth deserves attention from anyone fond of pointing out other people's flaws. If I ask for a 90% range and you give me the one that feels natural, I write "90%" and count 45%. If I had asked, perhaps you would have said "about 60%". The error is still there, and it shrinks. With the alternative measure, the authors found moderate and consistent overconfidence, weakly related to the traditional measure [@langnickel2016]. We read only the abstract of that article.

A cheap test for your team: at the next estimate, ask for the range without mentioning a percentage. Then ask "out of ten jobs like this, how many would fall in there?". If the answer is 6, the team knew. The problem was in the form.

## NASA wrote "70%" into policy, and it is still hard to say whether it worked
Since 2009 NASA has required large projects to be budgeted at **70% joint confidence** in cost and schedule: the chance of meeting both at once, worked out by simulation. The project receives money for the 50% level, and the difference is kept by the mission directorate [@nasaoig2015, p. 4-6]. It is the most serious version we found of the baker's sentence, with billions of dollars beside it.

**The result as told by the audit.** In 2015 the agency's inspector general examined the 22 projects with the analysis done. Ten had launched. Four cost less than planned, one came in on the figure and five went over; two of those by more than 10%. In the decade before the rule, 85% of projects had overrun, by 53% on average [@nasaoig2015, p. 9-10].

**What the sum allows.** Five in ten within cost, for a promise of at least 70%. If the promise were exact, five hits or fewer would appear 15% of the time. It is not possible to convict the rule or to acquit it. The audit itself asks for caution: the sample is small, the first projects were generally smaller, and three of the forecasts were made at the restart of projects that had already burst their original plan [@nasaoig2015, p. 9 and 11].

**What came later.** In 2020 the congressional audit office reported cost growth of about 31% across the portfolio and an average launch delay of 12 months, in the third year running of worsening cost [@gao2020, p. ii]. In 2026 the same office reported that a single spacecraft, Orion, accounted for almost 75% of the current portfolio's cumulative overrun [@gao2026]. A portfolio figure can be dominated by one case, and a count of hits does not see the size of the miss. That is one more reason to use the score, which charges for the days outside, together with the count.

**What the audit saw inside** matters more than the scoreboard:

- Some projects chose the figure they wanted first and adjusted the confidence to fit it [@nasaoig2015, p. 13]. The sum became a rubber stamp.
- Outside risks were left outside. One satellite, OCO-2, depended on a rocket that had already failed with its predecessor. The risk did not enter the model, the rocket failed on another mission, and the cost rose from US\$ 350 million to US\$ 468 million, with two years of planned delay [@nasaoig2015, p. 17].
- Teams underestimated their own chance of error and reported fewer risks than there were [@nasaoig2015, p. 16].

**And a case where the method learned.** The ICESat-2 satellite estimated in 2012 a launch in February 2017 with 70% confidence. A year later it was already planning for July 2017. The team replaced the uncertainties based on opinion with others based on the project's own past performance. The new sum, from 2014, gave August 2018; when the article was written, launch was set for 15 September 2018 [@krygiel2018, p. 1]. The story is told by someone who works on the project, and one hit does not prove the method. The order of events is the workshop's: check, correct with the record, promise again.

## Brazil's inflation fan has been through this check
The Central Bank of Brazil has published a fan for more than twenty years: the inflation projection with bands of probability around it. It is an institution that signs ranges in public, and that lets anyone check them. Two pieces of research did.

Malte Knüppel and Guido Schultefrankenfeld, of the German central bank, compared four central banks. For Brazil's, they found ranges that were too confident at every horizon except one quarter ahead, where they were too wide. Only that deviation, at one quarter, was statistically significant [@knuppel2018, p. 17]. And the bank's ranges were more accurate than those of a plain comparison model at every horizon [@knuppel2018, p. 22].

Felipe Musa, in a dissertation at PUC-Rio, used the data from 1999 to 2024. He found that calibration worsens as the horizon grows, and is rejected at horizons of six and eight quarters [@musa2025, p. 24-25].

The two conclusions seem to say the same thing, and there is a difference the workshop will recognise. In Musa's work, actual inflation often falls in the **upper** part of the fan. That is an error of centre: the range is in the wrong place. Widening would fix the count and leave the error. In the co-operative too: five misses, all upwards. If the range were only narrow, the misses would split between the two sides; five out of five on the same upper side would happen by chance 3% of the time. **Before you widen, look at which side you miss on.** Misses on both sides call for width. Misses on one side only call for moving the centre, and the cause is usually something the plan always forgets.

Checking a central bank is not accusing it. An institution that publishes the range and the outcome agrees to be corrected. Most plans that circulate in companies do not run that risk.

## "If I show doubt, I lose trust": what was measured
This is the argument heard most often against ranges. Anne Marthe van der Bles and colleagues, at Cambridge, ran five experiments, one of them on the BBC news site, with 5,780 people in all. They showed facts with and without uncertainty, in numbers or in words. People noticed the doubt. Trust in the number fell a little, and the fall came mainly from the verbal form, such as "it could be somewhat higher or lower" [@vanderbles2020].

In the first experiment, with 1,122 people, the version in words cut trust by about one point on a seven-point scale; the version with a numerical range showed no significant difference from the number alone [@vanderbles2020]. The remedy for the fear of looking unsure is to be **more** precise about the doubt, and not less.

Two caveats. The study deals with facts about the present, such as the number of unemployed people, and not with promises. And nobody there had money on the outcome. Compare it with study D, where managers punished the wide range. What changes between the two is the listener's role: a news reader wants to know; someone who is hiring also wants to choose whoever looks able.

## The manager who deleted the range out of kindness
Marilda coordinates film restoration in the archive of a public broadcaster, fictional. Tomorrow she will ask the committee for the July place in the laboratory queue. Her slide says: "9 to 15 weeks; that is how it went in 16 of the last 20 restorations". At seven in the evening her manager, Tarsila, sends the file back with a change. Now it reads: "12 weeks".

The note that came with it is affectionate: "I took the range out. I don't want them to see you as unsure. They like people who know".

Tarsila isn't hiding anything out of malice. Three years ago she saw a colleague interrupted for saying "it depends", and that colleague was never given a large project again. She is protecting someone she likes. The committee has its reasons too: it must fit five requests into one laboratory, and a date sits better in a calendar than a range does.

Marilda goes back to the list of 20 restorations. Nine finished in 12 weeks or less. The protected slide would fail in 11 cases out of 20, with her name at the bottom. **The protection took the doubt off the slide and left it with Marilda.**

### Before she replies, what is known
Tarsila's fear is partly true. Celia Gaertig and Joseph Simmons ran eleven studies with 4,806 participants. Confident advisers were rated better than those who said they weren't sure. Yet doubt in the form of a range, a numerical chance or "more likely than" was **not** rejected, and in a direct choice between two advisers people preferred the one who brought uncertain advice [@gaertig2018]. Later, in twelve studies with 17,615 people, adding a range to a best guess left the advice followed as much or more in nearly all of them [@gaertig2023].

This can be used, within a limit. I read both abstracts. The guesses were about matches, preferences and public figures, and nobody there was competing with a colleague for a laboratory. Study D, in which managers punished the wide range, still stands. What these papers separate is useful all the same: hesitating with your voice brings the speaker down; stating the range firmly, on the whole, doesn't.

### Three possible answers to a favour
Accepting the 12 weeks keeps the peace with Tarsila and passes a bad promise along. Putting the range back without warning, in the meeting, humiliates someone who wanted to help. The third answer needs a phone call at eight in the evening.

"Tarsila, thank you for thinking of me. If I say 12, I'm wrong 11 times in 20, and then they will find me unsure with good reason. Can I keep the range and change the way I say it? The first sentence would be: 'I'm asking for July. The film comes out in 9 to 15 weeks, and at the end of the fourth I'll tell you which half we are in'."

Tarsila thinks, and adds something good: "Say too what the laboratory does if you finish in 9". The two of them rehearse aloud. The words "I think" go. The 15 stays. The order of a short answer, with the date first, is in [aula:piramide].

**The price of the choice.** One committee member wrote down the 15 and gave July to a smaller restoration. Marilda's went to August. She doesn't know whether the 12 would have won the place; it probably would. Tarsila had to explain, at the managers' meeting, why her department now "talks in ranges".

::: exercicio A well-meant edit
Someone who likes you has removed the uncertainty from your text before a presentation. Write the message you send them, in up to four sentences, and the opening of your talk, with the request, the range and the date on which the range will shrink.
:::
::: solucao
Message: "Thank you for looking after this. The single number is right in 9 cases out of 20, and I'm the one who will answer for it. I suggest we keep the range and take out the hesitant words. Could you listen to the opening with me for five minutes?". Opening: "I'm asking for two people in March. The work takes 6 to 10 weeks, as in 8 of the last 10. On the 20th I'll come back with the range cut in half".

**Marking, from 0 to 5.** Acknowledges the intention without irony (1). Shows, with a count, what the edit would cause (1). Offers a way out that answers their fear (1). The request comes before the range (1). There is a day for the range to change, tied to something that will be found out (1).
:::

**One step up.** A principal agrees the form with the committee before anyone needs courage: every request brings a range, a count and a review date, and so nobody looks like the only one in doubt. A director asks where Tarsila got her fear. The interruption three years ago happened in one of the director's meetings, and nobody corrected it. A ten-second gesture is still editing slides at night, in departments she doesn't know.

## After the fact, the edge matters more than the chance
Teigen, Erik Løhre and Sigrid Hohle showed another quirk of people who judge. A forecast given as a range is treated as a box. Everything that falls inside, even at the edge, is seen as a similar hit. What falls slightly outside is a miss, even when it was explained that the edge was arbitrary and matched, for example, 50% of cases [@teigen2018, p. 318-319].

For the person promising, the consequence is direct: the client will keep the 17 and forget the 80%. Choose the maximum knowing that it will be read as a promise. And say out loud, on the day, the sentence almost nobody says: "in two of every ten cases it runs over, and if so I will tell you on Wednesday".

## When the range becomes a shield
Every good tool for honesty can be used for the opposite.

**The range that moves risk.** "2 to 14 months, subject to assumptions" protects the writer. The person who receives it cannot hire, move house or plan a treatment. The test: can whoever received the sentence decide something they could not decide before?

**Calibration that becomes a mark on people.** As soon as the hit rate enters individual appraisal, the best move is to choose predictable tasks, push the minimum down and the maximum up, or stretch the work until it fits the range. The record stops measuring the world. New and difficult work is refused by those who most needed to learn from it.

**The range that only goes down.** The manager receives "10 to 18 weeks" and takes "10 weeks" to the board. That is no calibration error. It is swapping an estimate for a target, the subject of [aula:estimativa]. The defence is to hand over the range in writing, with both ends on the same line, and ask for the line to travel whole.

**The person who pays for candour.** In a team, the first to say "my range is wide" may lose the interesting task. If the studies of preference are right, the loss is real. Asking for individual courage is unfair. The change has to come from those who choose: ask for the collection before comparing people, and do not reward the smallest range.

# agora
## Exercises with solutions
::: exercicio 1. Check a promise
One team stated 80% confidence in 20 ranges and was right 14 times. Another stated 90% on the same 20 and was also right 14 times. Which promise has become hard to sustain?
:::
::: solucao
If the chance were 80%, 14 hits or fewer in 20 would appear about 20% of the time. That is compatible with the promise. If it were 90%, they would appear 1.1% of the time. The second has become hard to sustain. The two teams worked equally well. The difference lies in the word each one used. Note too what you **cannot** conclude: that the first is calibrated. With 14 in 20, true chances from about 50% to 85% remain plausible.
:::

::: exercicio 2. Take a condition apart
"We deliver in 30 days, with 95% certainty, if the client answers questions within two days." Over the last year, the client answered within two days on 40% of orders. When they were late, delivery in 30 days happened in 25% of cases. What chance will the client live with? What would you write?
:::
::: solucao
$0.95 \times 0.40 + 0.25 \times 0.60 = 0.38 + 0.15 = 0.53$. Little more than half.

A better sentence: "At last year's pace, about half of orders go out in 30 days. When answers arrive within two days, nearly all do. Can we name one person on each side for this?". The condition stopped being a clause and became a conversation about what most changes the outcome.
:::

::: exercicio 3. Choose the point in the range
A clinic is going to replace its booking system. Each spare day costs R\$ 200 in rent for the old system. Each late day costs R\$ 1,800 in rebooked appointments. The team has a reliable distribution of durations. Which quantile should it promise? What changes if the cost of lateness falls on patients and the clinic does not count it?
:::
::: solucao
$1800/(1800+200) = 0.90$. Promise the date that covers 90% of cases.

If the clinic counts only what leaves its own till, say R\$ 200 per late day, the formula returns 50%. The calculation is still correct and the decision gets worse for whoever depends on the appointment. The answer has to say whose costs went in, and who was not in the room.
:::

::: exercicio 4. Prove that the count alone can be fooled
Show that, for any confidence $1-\alpha$ with $\alpha$ rational, there is a strategy that does not look at the work and reaches exactly the promised coverage. Then explain why the interval score is not fooled by it.
:::
::: solucao
Write $\alpha = a/b$ with integers $0<a<b$. In each block of $b$ forecasts, give the range $[0, M]$ in $b-a$ of them, with $M$ larger than any possible duration, and in $a$ of them a range that cannot be right, such as $[-2,-1]$. Coverage is $(b-a)/b = 1-\alpha$ in each block, whatever the work.

The average score charges $M$ of width in $b-a$ cases. In the other $a$, it charges the width 1 plus $\frac{2}{\alpha}(x+1)$. The average is $(1-\alpha)M + \alpha + 2(\bar x+1)$, where $\bar x$ is the mean duration of those cases. It grows without limit with $M$. The range that minimises the expected score uses the quantiles of the distribution, by the theorem in the previous part, and has a finite score that does not depend on $M$. Coverage is a constraint. Without a measure of width, it cannot tell knowing from pretending.
:::

::: exercicio 5. Find the cause from the side of the miss
One team has 12 ranges. Eight were right, two fell below the minimum and two above the maximum. Another has 12 ranges, eight hits and four misses above the maximum. What adjustment would you propose to each?
:::
::: solucao
The first misses on both sides: the range is narrow, and the centre looks reasonable. Multiply the distance between the likely value and each end by a factor taken from the record. The second misses only upwards. If the sides were equal, four out of four on the upper side would happen 6% of the time. It is a hint, and not proof. Investigate what is always missing from the plan before widening, and adjust the maximum and the likely value first. Lowering the minimum would not help at all: no case came near it.
:::

::: exercicio 6. Redo the range halfway through
The last twenty supplier registrations took, in days: 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 6, 6, 7, 8, 9, 12, 15, 20, 28 and 40. The team promised "up to 12 days, 8 in 10". The registration for Horta do Vale is on its ninth day. What does the team tell the supplier today? And on the thirteenth?
:::
::: solucao
At the start, 16 of the 20 finished within 12 days: 80%, as promised. On the ninth day unfinished, the durations above 9 remain: 12, 15, 20, 28 and 40. Only one in five ends by day 12. The honest sentence has changed: "most likely it will run past day 12; half the cases that got this far were done by day 20". The middle value of the five is 20.

On the thirteenth day, 15, 20, 28 and 40 remain. With four cases any percentage is fragile, and it is better to read out the list. The exercise shows a common pattern in durations with a long tail: the longer you have waited, the longer there is still to go. It also shows why the notice should go out on the ninth day, and not on the twelfth.
:::

## A qualifying case: two teams and one tender
::: exercicio The case
The Culture Department of the fictional town of Boa Vereda is going to commission ten library refurbishments in sequence. Two teams handed in their history of ten similar jobs, with 90% ranges stated beforehand. All the numbers are invented.

| Blue team: range and outcome | Green team: range and outcome |
|---|---|
| 8 to 12, took 11 | 4 to 24, took 11 |
| 5 to 7, took 7 | 2 to 16, took 7 |
| 10 to 14, took 19 | 5 to 30, took 19 |
| 3 to 5, took 4 | 1 to 12, took 4 |
| 12 to 16, took 16 | 6 to 34, took 16 |
| 6 to 9, took 14 | 3 to 20, took 14 |
| 4 to 6, took 6 | 2 to 14, took 6 |
| 9 to 12, took 12 | 4 to 26, took 12 |
| 7 to 10, took 17 | 3 to 22, took 17 |
| 5 to 8, took 8 | 2 to 18, took 8 |

The actual weeks are the same, job by job. The head of the department says: "Green got everything right, hire them". The finance director says: "Blue works with half the slack, hire them". The libraries coordinator points out that each week behind closed doors leaves two hundred children without the place where they spend their afternoons.

Make a recommendation in no more than two pages. Say what sums you did, what they do not answer, what you would ask the teams and what clause you would put in the contract.
:::

::: solucao A defensible answer, with comments
**The sums.** Blue was right 7 times in 10, with an average width of 3 weeks. Green was right 10 in 10, with an average width of 18.4. With $\alpha = 0.1$, Blue's average score is 37.0 and Green's is 18.4: Green wins. With $\alpha=0.5$, Blue scores 9.8 and Green 18.4: Blue wins. **The winner changes with the price of a miss**, and that price is the department's decision, and not a fact about the teams.

**What is hidden.** The jobs took the same time. Nothing in these data says that one team refurbishes faster. Only the way of promising is being compared. A candidate who recommends Blue "because it is faster" has misread the table.

**The most interesting signal** is in Blue's outcomes: five of the ten finished exactly at the maximum. Two stories fit. The maximum became a target and the work stretched to meet it, or quality was cut in the last week to fit. Both tell you to ask, and neither comes out of the table.

**A way out.** Correct Blue with its own record. The ninth smallest value of "took ÷ maximum" is 1.56. With the maximum multiplied by it, 9 in 10 would fit, the average width would go to 8.5 weeks and the score with $\alpha=0.1$ would fall to 9.9, better than both originals. That figure is optimistic, because the factor was chosen by looking at the same ten cases. Redoing the sum with each case left out of its own factor, with the eighth of nine values, the score rises to 18.6 and the hits stay at 8: a tie with Green. Ten cases will not support more than that.

**The clause.** An end date per library at the quantile chosen by the department, compulsory notice when half the period has passed, a temporary place for the children paid for by whoever is late, and an open record of the ten jobs to work out the factor again after the third.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Use of measures | Counts hits only | Counts hits and width | Shows that the choice of $\alpha$ changes the winner |
| Reading of the data | Confuses range with speed | Notices that durations are equal | Sees the five cases at the maximum and states rival hypotheses |
| Uncertainty | Treats ten cases as proof | Says they are few | Measures the optimism of the fit with cases left out |
| Who pays | Cost of the works only | Mentions the children | Puts their cost in the sum or in the contract |

## A research project that fits in one semester
**Question.** Does asking for the chance by slices of the scale improve the coverage of deadline ranges for real software tasks, compared with asking for minimum and maximum?

**Method.** Two or three teams. For each task of up to two weeks, a draw decides which form the person uses. The draw is by task, within each person, so that each one is compared with themselves. The analysis and the definition of "done" are registered beforehand.

**Data.** An 80% range, the outcome, the size and type of task, the person (in code). Measures: hits, and the interval score divided by the likely value, so that large tasks do not dominate. With 200 tasks split in half, a difference from 50% to 70% hits has a good chance of showing; one of 5 points does not.

**Threats to validity.** People who use both forms learn from one and carry it to the other; Haran and colleagues saw this effect pass from the slices method to the ordinary range [@haran2010, p. 467]. A person may stretch the task until it fits. Cancelled tasks have to be counted. And the presence of the research already changes behaviour.

**Ethics.** Voluntary participation, individual results seen only by the person concerned, nothing used in performance appraisal. Without those guarantees, the data are no good either.

# lembrar
## What is in dispute
**Can calibration be trained?** Simula's experiment with professionals says feedback alone does not solve it [@gruschke2007]. The forecasting tournament says an hour of training helped for years [@chang2016]. Both can be true, because they differ in the rule taught, in the number of forecasts and in the subject. What is missing is the study that crosses the two: short training, in software teams, with outcomes followed for a year.

**Is the flaw in the person or in the question?** Those who measure with the 90% range find a great deal of excess. Those who ask for confidence afterwards find a moderate one [@langnickel2016]. The dispute matters because the first reading calls for training, and the second for a new form.

**Is a narrow range a failing or a courtesy?** For classic psychology, it is an error. For Yaniv and Foster, it is a sensible answer to a listener who wants information [@yaniv1997, p. 30]. One possible synthesis, which is this lesson's: the narrow range is reasonable in conversation and dangerous in a contract. The error lies in carrying the first into the second without checking.

## Questions still without a good answer
::: aberto How do we judge few forecasts of different things?
An architect gives four large ranges a year, and none resembles another. The count needs dozens of cases. **How to investigate:** pool ranges from many people in a shared record and model each person as a departure from the group. **Data:** forecasts registered beforehand, from several organisations. **Threat:** those who agree to record differ from those who refuse.
:::

::: aberto Do ranges given by a machine help or hinder the person deciding?
Language models also give ranges that are too narrow; [aula:ordemgrandeza] has the numbers. A correction by conformal prediction restored coverage in a test [@epstein2025, p. 1]. On the side of the person deciding, a randomised trial found more correct answers when people were given sets of answers with guaranteed coverage than with sets of fixed size [@cresswell2024, p. 1]. Those were classification tasks, and not deadlines. **How to investigate:** repeat it with deadlines, also measuring whether people go on estimating for themselves.
:::

::: aberto Does a checked range change who is chosen?
The studies of preference show a single screen, with fictional people. Jørgensen warns that the effect may change when the chooser knows the context and the person [@jorgensen2015, p. 8]. **How to investigate:** in real procurement, draw lots on whether the panel sees the record of hits beside the bid. **Threat:** suppliers start choosing what they record.
:::

## What would make this lesson change its mind
Three findings would carry weight. A large study, in real projects, in which ranges stated at 90% contained close to 90% of outcomes: correcting with the record would become overkill. A field experiment in which showing the count of hits reduced the client's trust: the recommended sentence would have to change. And proof that teams that record ranges start stretching the work to the maximum: the record would have a cost this lesson has not counted.

## For Monday
1. Take the last ten promises with a date. Count how many held. Do not explain any of them yet.
2. Look at which side the misses fell on. One side only means investigating what the plan forgets.
3. Write the next sentence with all seven fields, including the chance of the condition.
4. Ask whoever will receive it: "which costs more, three days to spare or three days late?".
5. Give the raw count, with the number of cases, in place of the percentage.
6. Put the day for checking in the calendar. Without that date, the five steps above last a week.

## When not to use a range
There are times when a range gets in the way. If the decision is the same for any plausible value, a round number will do. If the job fits in a day, do it. If the date is fixed, such as an election, the useful question is what fits by then, and the uncertainty moves to the scope. And if nobody has any basis, not even a similar one, the honest answer is "I do not know yet; after two weeks of investigation I will give you a range", which is the subject of [aula:cone].
