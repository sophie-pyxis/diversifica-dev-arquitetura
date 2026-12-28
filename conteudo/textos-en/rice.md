# ideia
## The original example ends with the least proven idea in first place
RICE was born at Intercom, a customer service software company. Sean McBride published the formula in January 2018, with four factors, two ready-made scales and three example projects [@mcbride2018]. The projects deserve a sum that the page does not do.

| Project | Reach | Impact | Confidence | Effort | Score |
|---|---|---|---|---|---|
| 1 | 450 | 3 | 100% | 2 | 675 |
| 2 | 2,000 | 1 | 80% | 4 | 400 |
| 3 | 800 | 2 | 50% | 1 | **800** |

The score column is ours; the other numbers are from the page. Project 1 has a measured reach, research on impact and an estimate from engineering. Project 3 was given 50% because, to paraphrase the source, reach and impact may be lower and effort may be higher. **Project 3 wins.** The factor created to curb enthusiasm without evidence did not stop the least proven idea from leading the very example that introduces it.

```svg alt="Three bars in order: project 3 with a score of 800 and 50% confidence; project 1 with 675 and 100%; project 2 with 400 and 80%" legenda="The three projects on the page that introduced RICE, with scores worked out by this lesson. The idea with the least evidence comes first."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="20" y="54" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">project 3</text><rect x="110" y="34" width="216.0" height="30" rx="5" fill="#fb8b8b" stroke="none" stroke-width="2" opacity="1"/><text x="118" y="55" font-size="16" text-anchor="start" fill="#0f1419" font-weight="700">800</text><text x="334.0" y="55" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">50%</text><text x="20" y="116" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">project 1</text><rect x="110" y="96" width="182.25" height="30" rx="5" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="118" y="117" font-size="16" text-anchor="start" fill="#0f1419" font-weight="700">675</text><text x="300.25" y="117" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">100%</text><text x="20" y="178" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">project 2</text><rect x="110" y="158" width="108.0" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="2" opacity="1"/><text x="118" y="179" font-size="16" text-anchor="start" fill="#0f1419" font-weight="700">400</text><text x="226.0" y="179" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">80%</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">in the bar, the score; beside it, confidence</text></svg>
```

This is not a mistake in the source, and it may even be the right choice. Project 3 is cheap, and one month of work buys the answer. But it shows how much a single number leaves unsaid. Anybody who receives "800, 675, 400" has no way of knowing that first place is a bet and second place close to a certainty.

## What the score measures, when it measures anything
McBride says what the sum represents: total impact per time worked [@mcbride2018]. The phrase has an exact meaning, as long as two conditions hold.

::: definicao The score as an estimate of a ratio
Let $G$ be the sum of the effects of an idea on all the people reached in a period, and $E$ the work required. The **true value** of the idea is $V = G/E$, unknown. The **score** is a guess at $V$. The **range** describes what is still considered possible for $V$. The **chance of a swap** between two ideas is the probability that the one with the lower score has the higher true value.
:::

The first condition is that impact is the **average among the people reached**. The sum of individual effects always equals the number of people times the average effect. If the impact written down is that of the keenest customer, the multiplication loses its meaning. Celina noticed this in the meeting: "impact 1 for whom?".

The second is that the impact scale is proportional, so that 2 stands for twice the effect of 1. The scale runs from 0.25 to 3, and nothing on the sheet guarantees that proportion. We will come back to this.

## Confidence has three readings, and each is a different sum
The C in the acronym looks like the clearest factor and is the most ambiguous. The sources do not agree on what it is.

1. **Strength of evidence.** For McBride, it is how much support the estimates have, in three steps: 100%, 80% and 50% [@mcbride2018]. Atlassian's guide follows the same line and warns that the numbers express confidence and **are not exact probabilities** [@atlassian2026].
2. **Chance of success.** Many people read 50% as "half the time it does not work". That is the natural reading of a percentage, and in that case multiplying gives the expected value.
3. **A brake on one's own excitement.** The guess is pulled down because guesses that look too good are usually exaggerated. This is a respectable statistical idea, with its own formula, proved further on.

The scale also changes from author to author. On Itamar Gilad's meter, which uses ICE with scores from 0 to 10, the team's own opinion added to that of the bosses and to market fashion is worth **0.1 out of 10** [@gilad2026]. On Intercom's scale, the lowest named step is 50%, and below it there is only a warning about a risky bet. Between 0.01 and 0.50 there is a fifty-fold distance for the same lack of evidence.

Asking the team "what does our 50% mean?" usually yields more than a whole round of scoring.

## Does a one-off guess have a probability?
Behind the three readings lies a question that is a century old. In 1921, the economist Frank Knight separated **risk** from **uncertainty**. With risk, the chance is known, by calculation or by counting similar cases. With uncertainty, there is no valid basis for grouping cases: each business decision is too much of a one-off. What we have there is an **estimate**, a judgement that may be wrong without our knowing by how much [@knight1921, ch. 7 and 8].

Taken literally, this would bring down column C. A new idea has never been done, and "50%" counts nothing. But Knight himself opens two doors. The first: faced with an isolated case, whoever decides acts as if their confidence were a fraction of successes, and in practice it makes no difference whether the number was measurable. The second is the one that matters to a team. The worth of an estimate can be determined in only one way, by **tabulating cases**, which turns judgement into statistics. Between life insurance and the unique decision there is every degree in between.

Our reading for RICE: the 50% of somebody who has never checked anything is uncertainty dressed as a percentage. The 50% of somebody with forty deliveries on record, half of them successful at that step, is risk. The formula is the same, and what changed was the notebook. The decision analysis school, that of Smith and Winkler, disagrees with Knight on one point: for them, every belief can be treated as a probability and corrected with experience. In a team's daily life, both schools ask for the same thing: **write it down and check it**.

## ICE is a relative, and has two sums under one name
ICE uses impact, confidence and ease. It is credited to Sean Ellis, for ordering growth experiments [@gilad2026]. Two differences matter.

**Reach is missing.** Impact has to include how many people are affected. Anybody who forgets this compares a strong effect on a few with a weak one on many without noticing.

**Two formulas are in use.** Gilad multiplies the three values. Other teams take the average. The two can reverse the order:

| Idea | Impact | Confidence | Ease | Average | Product |
|---|---|---|---|---|---|
| Menu shortcut | 9 | 2 | 9 | **6.7** | 162 |
| Better search | 6 | 6 | 6 | 6.0 | **216** |

In the average, a 9 makes up for a 2. In the product, one low value brings everything down. These are two opinions about what to do with a weak point, and the choice is usually made by whoever built the spreadsheet, without notice.

## The oldest relative looks after lives
Dividing effect by cost in order to choose on a tight budget is much older than software. Health economics has done it for decades under the name of **cost-effectiveness analysis**: how much each year of life gained costs, adjusted for quality. The comparison helps because that field has already run into the problems RICE meets today: how to treat uncertainty, what to do about minorities, when to set the ratio aside.

In Brazil, the commission that recommends technologies to the public health system (SUS) discussed a reference value for that ratio in 2022. The members present agreed, all of them, on a sentence that fits any prioritisation spreadsheet: the ratio should exist as a parameter, and **should not be isolated** from the other factors [@conitec2022, p. 7]. We will return to that document when the question is who loses from the score.

The family has other members in this course. The two-question matrix is in [aula:impactoesforco], division by the cost of waiting in [aula:wsjf], the test of order with close scores in [aula:wsjfconta] and the choice between methods in [aula:metodosprio]. This lesson looks after one thing only: the uncertainty the score hides and what to do about it.

# imagine
## What the fog teaches and what it hides
The image gets the main thing right: 47 minutes and "between half an hour and two hours" may come from the same guide, with the same knowledge. The second sentence says more. It is also right about something that goes unnoticed: the guide **knew** about the fog. She did not lie. She answered the question she was asked.

The image misleads in three ways. **The fog on the hill is the same for every path.** Between two ideas, one may be under a clear sky and the other in the dark. **The guide's error goes both ways.** The errors of people who propose an idea lean to one side: reach and impact tend to come out high, and effort low. **The top exists.** An idea may have no top at all, because its true effect may be zero.

That third point is the one that most changes the sums in this lesson. Widening the range around 47 minutes never includes the possibility that the hill is not there.

# preveja
## Experts are almost never right about which idea will work
A chain of gyms in the United States tested 54 incentive programmes at the same time, with more than 61,000 people. Afterwards, the researchers asked for predictions from three groups that did not know the result: 301 people from an internet panel, 156 public health professors and 90 professionals from behavioural science companies.

The correlation between the predicted and the observed effect was **0.02**. Professors and professionals, taken separately, had slightly negative correlations, without significance. The predictions were also, on average, **9.1 times** too optimistic [@milkman2021, p. 7]. The error in size is less troubling than the error in order. If every score were nine times too high, the queue would still be right. With a correlation near zero, the queue is a draw with decimal places.

::: limite How far this applies to a product
The programmes were similar to one another, and telling siblings apart is harder than telling a good idea from an absurd one. The audience is that of a chain of gyms, and the predictions were made by people who did not work there. The study measures the prediction of small effects on a behaviour that is hard to change.
:::

## Most ideas do not improve what they promised to improve
Ron Kohavi and Roger Longbotham sum up years of controlled experiments at Microsoft: only **one third** of the ideas tested improved the measure they were meant to improve. In products that are already finely tuned, such as the search engine, the proportion is lower [@kohavi2023, p. 3]. All those ideas had passed somebody who believed in them.

The consequence for the spreadsheet is direct. Anybody who writes "impact 1, medium" for ten ideas is saying that all ten work. The history of this kind of product says that six or seven of them will give zero or make things worse. The most likely number for the impact of a new idea is, in many cases, **zero**, which does not exist on the scale.

## Experience helps when it is experience of the result
Stefano DellaVigna and Elizabeth Linos compared predictions with 126 experiments. In the tests run by two government teams in the United States, the average effect was 1.4 percentage points. The people who answered the survey predicted, at the median, 4 points. Those who had never run a field experiment predicted 5. Those who worked in such teams, and saw the results arrive, predicted **1.95** [@dellavigna2020, p. 20].

The most useful detail comes next. The same teams, so good at predicting their own results, guessed too low for the results published in journals. Each group generalises from what it usually sees [@dellavigna2020, p. 20-21].

This suggests what to train. Years of career do not improve the guess. Seeing the guess **confronted with the result**, many times, does. A team that never goes back to check the impact it predicted has ten years of service and none of experience in predicting.

## Reach is a guess as well, and tends to come out high
Reach looks like the objective factor, because it comes from a dashboard. That holds for people who already pass through the screen. For something new, it is a demand forecast, and there are data on that from a sector that measures well: transport. Bent Flyvbjerg, Mette Skamris Holm and Søren Buhl gathered 210 public works from 14 countries, Brazil among them. In nine out of ten rail projects, the passenger forecast was higher than actual use, with an average excess of **106%**. On roads, half the projects were wrong by more than 20%, in both directions. In thirty years, accuracy did not improve [@flyvbjerg2005, p. 3].

The contrast between rail and road matters. The same profession, with similar methods, errs to one side in one case and to neither in the other. The authors link part of the difference to incentives: people who need the works to be approved forecast many passengers. Ask of each reach on the sheet: **did whoever gave this number need it to be large?**

Effort has the same problem, with the sign reversed, and the ranges experts give are usually too narrow for the confidence they state [@jorgensen2004]. How to build an honest range is the subject of [aula:faixa].

# rodar
## Ranges that overlap do not prove a tie
In the Good Earth meeting, the two bars overlapped almost entirely, and Tomé wrote "a tie, for now". It was a good sentence for stopping the meeting. As a conclusion, it needs one more sum.

The ends of the bar join the worst of everything with the worst of everything. For the alert's score to fall to 80, reach, impact **and** effort all have to be as wrong as possible, all against it, at the same time. That is possible and very rare. The useful question is another: in how many of the possible worlds is the alert worth more than the group order?

```svg alt="Alert: extremes from 80 to 1,280 and 90% between 210 and 643. Group order: extremes from 33 to 600 and 90% between 103 and 328. Dots at 360 and 300" legenda="The solid part shows where the score falls in 90% of draws, with confidence as a discount. The extremes need everything to go wrong, or right, at the same time."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><path d="M30 24V176" stroke="#334155" stroke-width="1.5"/><text x="30.0" y="196" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><path d="M138 24V176" stroke="#334155" stroke-width="1.5"/><text x="137.69230769230768" y="196" font-size="15" text-anchor="middle" fill="#a9b7c6">400</text><path d="M245 24V176" stroke="#334155" stroke-width="1.5"/><text x="245.3846153846154" y="196" font-size="15" text-anchor="middle" fill="#a9b7c6">800</text><path d="M353 24V176" stroke="#334155" stroke-width="1.5"/><text x="353.0769230769231" y="196" font-size="15" text-anchor="middle" fill="#a9b7c6">1,200</text><text x="55.53846153846154" y="40" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">alert</text><rect x="51.53846153846154" y="48" width="323.0769230769231" height="26" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2" opacity="1"/><rect x="86.53846153846155" y="52" width="116.57692307692307" height="18" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" opacity="1"/><circle cx="126.9" cy="61" r="6" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="42.88461538461539" y="114" font-size="16" text-anchor="start" fill="#f472b6" font-weight="700">group order</text><rect x="38.88461538461539" y="122" width="152.65384615384616" height="26" rx="4" fill="#3d2738" stroke="#f472b6" stroke-width="2" opacity="1"/><rect x="57.730769230769226" y="126" width="60.57692307692308" height="18" rx="3" fill="#f472b6" stroke="none" stroke-width="2" opacity="1"/><circle cx="110.8" cy="135" r="6" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="200" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">solid: 90% of worlds · outline: the extremes</text></svg>
```

The program draws twenty thousand worlds. In each one it takes a value from every range the team wrote down, more often near the likely one, and compares the two ideas. It does the sum three times, once for each reading of confidence. The draws assume that the factors err independently.

```python rodar
import random

ALERT = {
    "r": (600, 900, 1200),
    "i": (0.5, 1, 2),
    "e": (1.5, 2, 3),
}
GROUP = {"r": (200, 300, 400), "i": (1, 3, 3), "e": (1, 1.5, 3)}


def draw(span):
    low, likely, high = span
    return random.triangular(low, high, likely)


def raw(idea):
    r, i, e = (draw(idea[k]) for k in "rie")
    return r * i / e


def chances(times=20_000):
    tally = {
        "fixed discount": [0, 0],
        "no confidence": [0, 0],
        "chance of working": [0, 0],
    }
    for _ in range(times):
        a, g = raw(ALERT), raw(GROUP)
        ok_a, ok_g = random.random() < 0.8, random.random() < 0.5
        pairs = [(a * 0.8, g * 0.5), (a, g), (a * ok_a, g * ok_g)]
        for name, (x, y) in zip(tally, pairs):
            tally[name][0] += x > y
            tally[name][1] += y > x
    return {n: (a / times, g / times) for n, (a, g) in tally.items()}


random.seed(20)
print(f"{'reading of confidence':<22} alert  group     tie")
for name, (a, g) in chances().items():
    print(f"{name:<22}{a:>6.0%}{g:>7.0%}{abs(1 - a - g):>8.0%}")
```

```svg alt="Three bars. With a fixed discount, alert 92% and group 8%. Without confidence, 66% and 34%. As a chance of working, 67%, 23% and 10% in which neither works" legenda="In how many worlds each idea wins. The ranges are the same in all three bars; only the meaning of the word confidence changes."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="20" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">fixed discount</text><rect x="20" y="36" width="328.2" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="2" opacity="1"/><text x="184.1" y="57" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">alert 92%</text><rect x="351.2" y="36" width="25.8" height="30" rx="5" fill="#f472b6" stroke="none" stroke-width="2" opacity="1"/><text x="364.09999999999997" y="57" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">8%</text><text x="20" y="94" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">no confidence</text><rect x="20" y="102" width="234.6" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="2" opacity="1"/><text x="137.3" y="123" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">alert 66%</text><rect x="257.6" y="102" width="119.4" height="30" rx="5" fill="#f472b6" stroke="none" stroke-width="2" opacity="1"/><text x="317.3" y="123" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">group 34%</text><text x="20" y="160" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">chance of working</text><rect x="20" y="168" width="238.20000000000002" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="2" opacity="1"/><text x="139.10000000000002" y="189" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">alert 67%</text><rect x="261.20000000000005" y="168" width="79.8" height="30" rx="5" fill="#f472b6" stroke="none" stroke-width="2" opacity="1"/><text x="301.1" y="189" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">23%</text><rect x="344.00000000000006" y="168" width="33.0" height="30" rx="5" fill="#94a3b8" stroke="none" stroke-width="2" opacity="1"/><text x="360.50000000000006" y="189" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">10%</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">blue: alert · pink: group · grey: neither</text></svg>
```

First surprise: with confidence treated as a **fixed discount**, which is what the spreadsheet does, the alert wins in 92% of worlds. The bars overlapped, and even so there was no tie at all. Second surprise: the advantage comes almost entirely from confidence. Without it, the chance falls to 66%. Third: if confidence is read as the **chance that the idea works**, the alert has 67%, the group order 23%, and in 10% of worlds neither is any use.

The same sheet, with the same numbers, supports both "almost certain" and "two in three". The difference lies in a word nobody defined. This is hidden uncertainty in the strong sense: it is not in the width of the ranges but **in the meaning of a column**.

And which sentence should Tomé take away? "The alert is the favourite, by about two to one, because we have more evidence for it and not because its score is higher." It is weaker than the trophy and stronger than the tie.

## Multiplying ranges on a scale that adds
You can do a good part of this without a computer. The secret is to swap "plus or minus" for "times or divided by".

Say that each factor is right to within a multiplier. "The effort may be one and a half times larger or smaller" becomes the multiplier 1.5. Write $f_j$ for the multiplier of factor $j$, so that the truth lies between the guess divided by $f_j$ and the guess times $f_j$ in 90% of cases.

::: teorema The multiplier of the score
If the logarithms of the errors are independent and normal, the score has, with the same 90% chance, the multiplier

$$ F = \exp\left(\sqrt{(\ln f_1)^2 + (\ln f_2)^2 + \dots + (\ln f_n)^2}\right) $$

and $F$ is smaller than the product $f_1 f_2 \cdots f_n$ whenever more than one factor is uncertain.
:::

::: demonstracao
The logarithm of the score is $\ln r + \ln i + \ln c - \ln e$. Subtracting a symmetric error is equivalent to adding it, so the error of the score, in logarithms, is a sum of independent errors. The variance of the sum is the sum of the variances. For a normal curve, the 90% half-interval is 1.645 times the standard deviation, and so $\ln f_j = 1.645\,\sigma_j$. Hence $(\ln F)^2 = 1.645^2 \sum \sigma_j^2 = \sum (\ln f_j)^2$. Since all the $\ln f_j$ are positive, $\left(\sum \ln f_j\right)^2 = \sum (\ln f_j)^2 + \text{positive terms}$, and the root of the sum of squares is smaller than the sum. Take exponentials. ∎
:::

Suppose reach has a multiplier of 1.25, impact 2 and effort 1.5. The score has a multiplier of $F \approx 2.3$. Working with the extremes would give 3.75. **With those errors, a score of 300 means "between 130 and 690".**

The sum also shows where to look. Each factor's share of the uncertainty is the square of its logarithm. In the example, impact accounts for 69% of the total, effort for 24% and reach for 7%. Arguing about whether it is 900 or 950 people is working on the 7%.

## How many times larger does a score need to be?
With the multiplier in hand, the chance that the higher score belongs to the better idea depends only on the **ratio** between the scores. If both have the same multiplier $F$ and independent errors:

$$ \Pr(\text{right order}) = \Phi\left(\frac{1.645 \cdot \ln(\text{ratio})}{\sqrt{2} \cdot \ln F}\right) $$

where $\Phi$ is the function that gives the cumulative area of the normal curve.

| Ratio between the scores | $F = 1.5$ | $F = 2$ | $F = 2.3$ | $F = 3$ |
|---|---|---|---|---|
| 1.2 | 70% | 62% | 60% | 58% |
| 1.5 | 88% | 75% | 71% | 67% |
| 2 | 98% | 88% | 83% | 77% |
| 3 | almost 100% | 97% | 94% | 88% |
| 5 | almost 100% | almost 100% | 99% | 96% |

360 against 300 is a ratio of 1.2. With the multiplier in the example, the order is right 60% of the time, little better than a coin. To reach 80%, one score has to be 1.8 times the other. For 95%, 3.3 times.

A rule of thumb follows, which is this lesson's and depends on the assumptions above: **below double, the score does not order; above triple, it probably does**. A list of twenty ideas almost never has twenty positions. It has three or four groups.

Three warnings about the table. It assumes that the guesses lean to neither side, and the previous section showed that they do. If everybody exaggerates in the same proportion, the order does not change; if each proposer exaggerates their own project, it does. It assumes independence, and two ideas that depend on the same payment system are wrong together, which makes the **comparison** firmer. And it leaves out the possibility that the effect is zero.

## Errors that travel together help you compare and hinder you in promising
Independence is the most fragile assumption in the sums above. The same people estimate both ideas, with the same optimism, on the same system. If $\rho$ is the correlation between the errors of the two scores, in logarithms, the variance of the difference goes from $2\sigma^2$ to $2\sigma^2(1 - \rho)$. With $F = 2.3$ and a ratio of 1.5 between the scores:

| Correlation between the errors | Chance that the order is right |
|---|---|
| −0.5: one rises when the other falls | 68% |
| 0: independent | 71% |
| 0.5: partly wrong together | 79% |
| 0.8: almost the same error | 90% |

A shared error vanishes in the comparison. If all the efforts come out at half their real size, the order survives. That is why it makes sense for the **same person** to estimate the same factor for every idea: their bias cancels out. And that is why it does damage when each proposer estimates their own idea: the biases differ and nothing cancels.

For promising, the effect is the opposite. A common error is not diluted in the whole: if the reach of everything is inflated, the entire quarter yields less, and adding up ten ideas protects nobody. The same sheet can order well and promise badly.

## The "likely" effort is not the average effort
Rui said: a month and a half, if everything co-operates; three, if it does not; one, in the best case. The likely value is 1.5. The average of the three values is 1.8, because there is more room for things to go wrong than to go right. Dividing by the likely value inflates the score.

The effect has two layers. The first is the asymmetry: with the likely value, the group order is divided by 1.5, and with the average, by 1.8. The second is that the average of a ratio is not the ratio of the averages. For a positive, uncertain number, the average of $1/E$ is always greater than or equal to $1/\mathbb{E}[E]$, by the convexity of the function $1/x$. The two layers pull in opposite directions. In the draw with Rui's ranges, the average of $1/E$ was 0.575, against 0.667 using the likely value and 0.545 using the inverse of the average.

For the spreadsheet, the repair is modest: write effort with its three points and use the **average**, not the likely value. Those who want rigour use the draw. Those who do not are left with an error of 5% instead of 16%.

::: experimento Find your team's multiplier
Take ten deliveries from the last year with predicted and actual effort. For each one, divide the larger number by the smaller. Put the ten ratios in order. The ninth is a rough estimate of the 90% multiplier for your effort. Do the same with reach. For impact you will probably not have the actual value, and that absence is the most important finding of the exercise.
:::

# linhas
## Multiplying by confidence has a justification, and it charges a price
Why should an uncertain guess be reduced, and not only surrounded by a range? Statistics has an answer. It begins with a modest assumption: before looking at your idea, you already know something about ideas in general.

::: teorema The shrunken guess
Let $v$ be the value of an idea, drawn from a population of ideas with mean $\mu$ and variance $\tau^2$. Let $x = v + \varepsilon$ be the guess, with an error of mean zero, variance $\sigma^2$ and independent of $v$. Among all linear corrections of the guess, the one with the smallest mean squared error is

$$ \hat{v} = w\,x + (1 - w)\,\mu, \qquad w = \frac{\tau^2}{\tau^2 + \sigma^2} $$
:::

::: demonstracao
Write the correction as $a + b\,x$. The mean squared error is $\mathbb{E}[(v - a - b x)^2]$. For fixed $b$, the best $a$ makes the error average zero: $a = \mu - b\mu$, because $v$ and $x$ have the same mean $\mu$. Substituting, what remains is to minimise $\mathrm{Var}(v - b x) = \tau^2 - 2b\,\mathrm{Cov}(v, x) + b^2\,\mathrm{Var}(x)$. Since the error is independent of $v$, $\mathrm{Cov}(v, x) = \tau^2$ and $\mathrm{Var}(x) = \tau^2 + \sigma^2$. The derivative in $b$ is zero at $b = \tau^2/(\tau^2 + \sigma^2) = w$. The second derivative is positive, so it is a minimum. ∎
:::

Now compare with RICE. Confidence $C$ multiplies the guess: $\hat{v} = C\,x$. It is the theorem with $w = C$ and $\mu = 0$. **The spreadsheet assumes that the typical idea is worth nothing** and that the guess should be pulled towards zero. Given a success rate of one third, the assumption is more sensible than it looks.

The theorem also gives the scale a meaning. Solve $w = C$ for the size of the error:

| Confidence | Error of the guess relative to the variation between ideas |
|---|---|
| 100% | none |
| 80% | half |
| 50% | equal |
| 20% | double |

Saying "50%" is stating that the guess is as wrong as ideas differ from one another. For many teams that is still optimism.

The price appears when you look at what the factor does **not** do. It reduces the score and widens nothing. An idea at 50% and another at 100% may end with the same score of 300, the first of which could be 0 or 600 and the second almost certainly 300. If you can choose only one, the difference between them is the whole decision. That is why the range has to walk beside the score, not inside it.

## Shrinking everyone equally punishes rare ideas
The theorem used linear corrections, and those are the best possible when everything has the shape of the normal curve. Eduardo Azevedo and colleagues show that the shape of the population matters a great deal. In search engines and social networks there are signs that a few ideas account for much of the gain: the distribution has **fat tails**. In that case, the best rule shrinks small results hard and hardly touches very large ones, because an enormous result is more likely to be real than lucky [@azevedo2019, p. 44].

They are talking about results **measured** in experiments, not guesses on a spreadsheet. The transfer calls for care: an enormous guess does not have the same credibility as an enormous measurement. What survives is a warning about the portfolio. A queue ordered by score with a fixed discount favours small, familiar improvements and pushes to the end whatever nobody knows how to assess. If your product's gains come from a few large ideas, that queue is a machine for not finding them.

The remedy is not to raise the confidence of the bold idea. It is to give it **another queue**, with a budget for testing, where the question is not "how much does it yield?" but "how much does it cost to find out?".

## Choosing the highest score guarantees disappointment
Suppose your team does not exaggerate. On average, its guesses are right. Even so, the chosen idea will yield less than promised, because of the choosing. James Smith and Robert Winkler named the effect the **curse of the optimiser** [@smith2006].

::: teorema The champion score promises too much
Let $v_1, \dots, v_n$ be the true values and $x_1, \dots, x_n$ the guesses, with $\mathbb{E}[x_j \mid v] = v_j$ for every $j$. If $k$ is the idea with the highest guess, then $\mathbb{E}[x_k] \ge \mathbb{E}[v_k]$.
:::

::: demonstracao
Fix the true values $v$ and call $m$ the idea with the highest true value. Since $k$ has the highest guess, $x_k \ge x_m$ always. Taking averages, $\mathbb{E}[x_k \mid v] \ge \mathbb{E}[x_m \mid v] = v_m$. Since $m$ has the highest value, $v_m \ge v_k$, whatever $k$ is, and therefore $v_m \ge \mathbb{E}[v_k \mid v]$. Putting the two together, $\mathbb{E}[x_k \mid v] \ge \mathbb{E}[v_k \mid v]$. Averaging over $v$ finishes the proof. ∎
:::

The theorem belongs to the authors cited; this short proof is the lesson's. The longer the list, the larger the effect. In the program, the values of the ideas and the errors of the guesses have the same spread, which is the 50% case in the table above.

```python rodar
import random


def choose(ideas, noise, times=4000):
    promised = delivered = best = 0
    for _ in range(times):
        value = [random.gauss(0, 1) for _ in range(ideas)]
        score = [v + random.gauss(0, noise) for v in value]
        k = score.index(max(score))
        promised += score[k]
        delivered += value[k]
        best += max(value)
    return [x / times for x in (promised, delivered, best)]


random.seed(11)
print(" ideas   promised  delivered   best possible")
for n in (2, 5, 10, 30):
    p, d, b = choose(n, 1)
    print(f"{n:>6}{p:>11.1f}{d:>11.1f}{b:>16.1f}")
```

```svg alt="Bars in pairs. With 2 ideas it promises 0.8 and delivers 0.4; with 5, 1.6 and 0.8; with 10, 2.2 and 1.1; with 30, 2.9 and 1.4" legenda="The idea with the highest score yields half of what it promised, and the gap grows with the list. Nobody exaggerated: the effect comes from choosing."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M40 190H384" stroke="#334155" stroke-width="2"/><rect x="52" y="151.6" width="30" height="38.400000000000006" rx="3" fill="#facc15" stroke="none" stroke-width="2" opacity="1"/><text x="67" y="145.6" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">0.8</text><rect x="86" y="170.8" width="30" height="19.200000000000003" rx="3" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="101" y="164.8" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0.4</text><text x="84" y="210" font-size="15" text-anchor="middle" fill="#e6edf3">2</text><rect x="136" y="113.19999999999999" width="30" height="76.80000000000001" rx="3" fill="#facc15" stroke="none" stroke-width="2" opacity="1"/><text x="151" y="107.19999999999999" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">1.6</text><rect x="170" y="151.6" width="30" height="38.400000000000006" rx="3" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="185" y="145.6" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0.8</text><text x="168" y="210" font-size="15" text-anchor="middle" fill="#e6edf3">5</text><rect x="220" y="84.39999999999999" width="30" height="105.60000000000001" rx="3" fill="#facc15" stroke="none" stroke-width="2" opacity="1"/><text x="235" y="78.39999999999999" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2.2</text><rect x="254" y="137.2" width="30" height="52.800000000000004" rx="3" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="269" y="131.2" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">1.1</text><text x="252" y="210" font-size="15" text-anchor="middle" fill="#e6edf3">10</text><rect x="304" y="50.80000000000001" width="30" height="139.2" rx="3" fill="#facc15" stroke="none" stroke-width="2" opacity="1"/><text x="319" y="44.80000000000001" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2.9</text><rect x="338" y="122.80000000000001" width="30" height="67.19999999999999" rx="3" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="353" y="116.80000000000001" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">1.4</text><text x="336" y="210" font-size="15" text-anchor="middle" fill="#e6edf3">30</text><text x="210" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">ideas on the list</text><text x="48" y="28" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">promised</text><text x="48" y="50" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">delivered</text></svg>
```

With ten ideas, the champion promises 2.2 and delivers 1.1. The best idea on the list was worth 1.5. Choosing by score is good, far better than drawing lots, which would deliver zero on average. What is wrong is the **promise**. Notice that what is delivered is half of what was promised in every row: it is the 50% shrinkage, and in this case RICE's confidence would make the exact correction.

Two practical consequences. Do not take the winner's score to the budget: take the shrunken score. And do not blame the team when the winner yields less. If it happens in every round, with honest effort, it is arithmetic. How the same mechanism affects time estimates in tenders is the subject of [aula:estimativa].

## The doubt that moves the score most may not move the choice
The challenge in the short lesson asked you to vary one factor of the group order at a time, and effort was the one that shifted the score most. It is a good first step, with a limit worth knowing. Studying a doubt has value only if the answer can **change the decision**.

The measure of this is the **value of information**: how much the expected result improves if you know the answer before choosing. Health economics uses the factor-by-factor version to decide which research to fund, and Anna Heath and colleagues review the methods of calculation [@heath2015]. The general sum for "is it worth investigating?" is in [aula:cone]; here the point is to compare factors.

The program uses the reading of confidence as a chance of working. For each doubt, it separates the worlds by the answer, chooses the best idea in each group and compares that with choosing once.

```python rodar
import random

SPANS = {
    "reach of the alert": (600, 900, 1200),
    "impact of the alert": (0.5, 1, 2),
    "effort of the alert": (1.5, 2, 3),
    "reach of the group": (200, 300, 400),
    "impact of the group": (1, 3, 3),
    "effort of the group": (1, 1.5, 3),
}
ODDS = {"does the alert work?": 0.8, "does the group work?": 0.5}


def world():
    m = {n: random.triangular(b, a, p) for n, (b, p, a) in SPANS.items()}
    m |= {n: random.random() < c for n, c in ODDS.items()}
    a = m["reach of the alert"] * m["impact of the alert"]
    g = m["reach of the group"] * m["impact of the group"]
    a *= m["does the alert work?"] / m["effort of the alert"]
    g *= m["does the group work?"] / m["effort of the group"]
    return m, a, g


def draw(times):
    return [world() for _ in range(times)]


def gain(worlds, name, parts=20):
    queue = sorted(worlds, key=lambda x: x[0][name])
    cuts = [round(k * len(queue) / parts) for k in range(parts + 1)]
    if name in ODDS:
        zeros = sum(not x[0][name] for x in queue)
        cuts = [0, zeros, len(queue)]
    total = 0
    for i, f in zip(cuts, cuts[1:]):
        block = queue[i:f]
        total += max(sum(x[k] for x in block) for k in (1, 2))
    fixed = max(sum(x[k] for x in queue) for k in (1, 2))
    return (total - fixed) / len(queue)


random.seed(8)
worlds = draw(40_000)
print("value of knowing, in points per person-month")
for name in [*SPANS, *ODDS]:
    print(f"  {name:<22}{abs(round(gain(worlds, name))):>5}")
```

Knowing the effort of the group order, the doubt that moved the score most, is worth **zero**: whatever the answer, the alert stays ahead on average. The same goes for the other five factors. What has value is knowing **whether the alert works**, that is, the uncomfortable question about the favourite.

The number can be checked by hand. The alert, if it works, is worth 494 on average; with an 80% chance, 396. The group order is worth 201. Knowing beforehand: in 80% of cases the alert works and you collect 494; in the other 20%, you switch to the group order and collect 201. That gives 436, or 40 more.

The intuition behind it fits in one sentence. **Test first whatever, if false, would make you change your mind.** It is almost always an assumption about the leader, and the team almost always prefers to study the runner-up, because nobody likes to put the favourite at risk.

There is a hidden condition: the zeros depend on the ranges written down. If Rui discovered that the group order takes two weeks, and not a month, outside the range, the sum would change. The value of information protects you against what you know you do not know, not against ranges that are too narrow.

## Whoever chooses the scale chooses the winner
The impact scale is a sequence of words with numbers beside them: massive 3, high 2, medium 1, low 0.5, minimal 0.25. The words have an order. The numbers claim more: that massive is worth three mediums and twelve minimals. Where does the twelve come from?

If nobody has measured, the numbers are **labels in order**, and multiplying labels in order has no guaranteed meaning. Michael Krisper collects twenty-four problems of this kind in risk matrices, among them the squeezing of very different ranges into the same step and the loss of the original uncertainty [@krisper2021, p. 1].

One line of text is enough to reverse a decision. Idea X reaches 100 people with massive impact. Idea Y reaches 350 with medium impact. Same effort, same confidence. With massive equal to 3, Y wins by 350 to 300. Had the team agreed that massive was worth 5, X would win by 500 to 350. No idea changed.

::: exemplo The anchored scale
Swap the word for an observable fact. For Good Earth, "impact" could be **hours saved per person in the quarter**: minimal, 15 minutes; medium, 1 hour; massive, 3 hours or one load of coffee rescued. Now 3 is three times 1 because three hours are three times one. Anybody who disagrees can measure. And an idea that saves the harvest of a few people appears as what it is: an effect off the scale, which deserves to be discussed separately.
:::

Each step on the scale multiplies the score by 1.5 or by 2. Two people who disagree by one step produce scores that differ by up to double, and we have seen that below double the score does not order. **One step of disagreement is a tie.**

## The GUT matrix has the same problem, with fewer steps
In Brazil, the most common multiplication of scores may be another one. In Ais's survey, the GUT matrix was mentioned nine times, against one for RICE [@ais2025, p. 72]. It gives 1 to 5 for severity (*gravidade*), urgency and tendency to get worse, and multiplies the three.

Count what comes out of the multiplication. There are $5^3 = 125$ possible combinations of scores, and they produce only **30 different values**. The value 20, for example, comes from nine combinations, such as (5, 4, 1), (5, 1, 4) and (2, 2, 5). The first is a very severe, urgent problem that is not getting worse. The third is a mild, unhurried problem that is growing fast. The spreadsheet declares them equal.

Nor are the values spread evenly. Between 100 and 125 there is nothing, although a single step separates (5, 5, 4) from (5, 5, 5). Between 1 and 6 there are six values in a row. A difference of 25 points at the top of the scale is worth the same step as one of 1 point at the bottom.

The defence is the same as for RICE: look at the three numbers before the product, use the product to form groups and treat as a tie whatever is one step apart. If one of the three scores is 5, discuss the idea even if the product is low.

## Putting several people's guesses together
Three people estimate impact: 1, 2 and 8. Which number goes on the sheet? The average is 3.7, pulled up by the 8. The middle one is 2. The geometric mean, which is the cube root of the product, is 2.5.

Since the score is a product, errors behave proportionally, and it makes sense to treat "half" and "double" as errors of the same size. The **geometric mean** does that. The ordinary average treats 8 as much further from 2 than 1 is, when in proportion they are four times and twice away. The choice is ours, for consistency with the sum of multipliers, and does not come from a study comparing them in this use.

More important than the formula is **what you do with the 8**. Before melting it into the others, ask what the person knows. In the Good Earth case, the 8 would be Celina thinking of people who dry coffee outdoors. Her value is not noise: it is information about a group. The right way out is to split the reach into two audiences, with different impacts, and add up:

| Audience | Reach | Impact | Product |
|---|---|---|---|
| Dries outdoors | 200 | 3 | 600 |
| Has a greenhouse | 700 | 0.5 | 350 |
| Total | 900 | average of 1.06 | 950 |

The average impact came out almost equal to the 1 Tomé had used. The score did not change, and the **idea** did: the alert should be built first for the two hundred people who dry coffee outdoors, in language meant for them. The split yielded more than any average. The numbers are invented.

## The sheet that shows what it knows
The table below is the usual spreadsheet with five more columns. The numbers are Good Earth's, invented.

| Field | Rain alert | Group order |
|---|---|---|
| Reach, people per quarter | 600 to 1,200, likely 900 | 200 to 400, likely 300 |
| Where it came from | September usage dashboard | Conversation with three farms |
| Impact, with its unit | Average among those reached: 0.5 to 2 | 1 to 3 |
| Who may disagree | Celina: depends on greenhouses | Celina |
| Effort, person-months | 1.5 to 3 | 1 to 3, if payment co-operates |
| Chance of working | 80%: a similar alert is already used over the radio | 50%: nobody has tested it |
| Likely score | 360 | 300 |
| 90% range | 210 to 640 | 100 to 330 |
| If this is false, I change my mind | "People read the alert in time" | "The payment system allows splitting" |
| What does not fit in the score | Rain in two months | Nothing recorded |

The 90% range was obtained by drawing, with confidence as a fixed discount. The last two rows are the ones that most often change a decision, and neither is a number.

# quebre
## We did not find anyone who has tested RICE
It would be natural to open this part with the result of the experiment that compared teams with and without RICE. We did not find it. The search in article databases, Brazilian theses and repositories brought company guides and no controlled evaluation of the method. That does not prove that none exists.

What does exist helps to measure the distance between talk and use. In a 2025 dissertation at the Federal University of Technology – Paraná, Renato Ais asked 57 software professionals which techniques they used to prioritise. MoSCoW appeared 23 times. RICE, WSJF and Kano appeared **once each**. Nine people said they used no technique at all [@ais2025, p. 72-73]. The sample is small and was not drawn at random, so the number does not hold for the country. It holds as a brake: the fame of an acronym in product writing says little about people's desks.

Without a direct evaluation, what remains is to examine the pieces. That is what we have done so far and what follows.

## Treating uncertainty changes the plan, at least on the computer
Olawole Oni, in a doctoral thesis at University College London, asked whether considering uncertainty leads to better release plans than ignoring it. He compared five methods on 32 problems, taken from eight work lists. The method that uses ranges for effort and value produced better sets of plans than the two single-number methods in 96% and 97% of the 960 runs. The combined measure of quality was 17% and 18% higher, varying from 3% to 42% between problems [@oni2020, p. 93, 99].

Read it with the right question: **better according to whom?** The plans were assessed by the winning method's own model of uncertainty. Four of the eight lists were synthetic, with effort and value drawn at random. The author warns that the results may not extend beyond the 32 problems [@oni2020, p. 106]. The thesis shows that, **if** the ranges describe the world, ignoring them is costly. It does not test whether real people produce ranges that describe the world.

## The number written down loses force once the work begins
Richard Berntsson Svensson and Richard Torkar examined what actually weighed in 32,139 decisions about 11,110 requirements, in a project already finished. Before iteration planning, a high business value influenced the decision. **Afterwards, it no longer did.** The number of key customers who had asked for something had no effect at any stage [@svensson2021, p. 1].

It is one project in one company, and the study is observational. The picture, however, is familiar. The score decides who enters the conversation, and from then on what rules is the dependency, the person available and whatever is already half done. If it is like that in your team, spending three rounds refining the score means polishing the part that weighs least.

## The idea that spent six months at the end of the queue
In 2012, somebody who worked on Bing, Microsoft's search engine, suggested changing how advertisement headlines were shown: joining the first line of the text to the title. It was one among hundreds of suggestions. **It was given low priority and sat for more than six months**, until a developer decided to try it, because the code was short. A few hours after the test began, an alert warned that revenue was too high to be true. It was true: 12% more, at the time over 100 million dollars a year in the United States, with no significant harm to the measures of user experience. The test was repeated several times [@kohavi2020, p. 3].

The case is told by the person who ran the experimentation platform, and it serves his thesis. The authors themselves warn that something of that size happens once every few years, in more than ten thousand experiments a year [@kohavi2020, p. 5]. It is not, therefore, an argument for building every idea at the end of the queue.

What it shows, in our reading, is **which column failed**. The effort was tiny, and the reach of a search engine is known. The mistake was in the impact, and a low confidence score would have pushed the idea even further down. As the account has it, nobody thought it would be big. The uncertainty that cost most was written down nowhere, because nobody felt it.

Two rules follow. Ideas with a large reach and an effort of a few days deserve a test **even with a low impact on the sheet**, because impact is the factor people get most wrong. And the queue needs a valve: a small part of the capacity that anybody can use to try something the score turned down.

## Two errors, and the spreadsheet records only one
Choosing by score can go wrong in two ways: **doing what does not pay** and **turning down what would have paid**. The first error leaves a trail. There is code, cost, a screen nobody opens. The second leaves nothing. The rejected idea is never measured, and the team never finds out.

That difference distorts learning. People who review only what they delivered conclude, rightly, that they exaggerate impact, and start cutting more. Nobody presents the bill for unfair rejections. Over time, the bar rises on one side only.

To see the second error you have to **build on purpose** some ideas with low scores, chosen by lot and small. The cost shows, and the benefit is knowing what your bar is worth. Without this, the sentence "our prioritisation works" means that the things that were done were done.

## The first number spoken aloud pulls the others
A project arrives in the spreadsheet with "impact 3" already filled in by whoever proposed it. The group discusses it and settles on 2. It looks like an agreement. Martin Shepperd, Carolyn Mair and Magne Jørgensen measured this kind of pull with 410 software professionals. A high or low starting value, unrelated to the case, shifted estimates a great deal: the size of the effect was 1.19 in standard deviations. A workshop on biases reduced it to 0.72, **without removing it** [@shepperd2018, p. 1].

Two precautions cost little. Each person writes their guesses **alone, before** seeing the others'. And the spreadsheet arrives at the meeting empty. The divergence between separate guesses is free information: it is the first version of the range. When the average replaces the list of guesses, that information goes in the bin.

## Confidence becomes a bargaining chip
Imagine that the score decides the budget. Proposers discover within two rounds that reach and effort are checked and that confidence is not. From then on, 80% becomes the polite minimum, and 50% comes to mean "I do not like this idea".

The more general phenomenon, in which a measure loses its worth once it becomes a target, is in [aula:goodhart]. RICE's particular detail is that the factor most exposed to manipulation is precisely the one that should record the honesty of the rest. Two defences help. **Tie each step to evidence**: 80% requires a prototype used by outsiders; 100% requires a measured effect. That is what Gilad's meter does, with a list of types of evidence [@gilad2026]. And **leave confidence to somebody else**, who neither proposed the idea nor will build it.

## The score adds up people, and the sum hides who is left out
Reach times impact gives each person the same weight. That is a moral position, and an old one: the total matters, and the distribution does not. Health economics adopted it for convenience and has begun to revise it. Richard Cookson and colleagues describe two paths for those who use cost-effectiveness: showing **who gains and who loses**, and showing **how much of the total is given up** for a fairer distribution. They insist that the analysis informs the decision and does not take it [@cookson2017, p. 206-207].

The product spreadsheet has the problem in an acute form. An improvement for people who use a screen reader has a small reach by definition. In a list ordered by score, it loses to the change of button colour **for ever**, quarter after quarter, without anybody having decided to exclude anyone.

For websites kept by companies with a head office or representation in Brazil, accessibility is a legal obligation [@lbi2015, art. 63]. The item leaves the queue and joins the list of what will be done. The law settles that case, and the wider question remains: what about the minorities the law does not name?

The Brazilian health document cited at the start shows one possible design. The reference is one GDP per head for each adjusted year of life. In situations written down in advance, such as a disease that affects children, a severe disease, a rare disease and a disease of poor populations with few alternatives, paying **up to three times more** is acceptable [@conitec2022, p. 11-14]. There is criticism of that rule, and it deals with lives, not screens. What can be borrowed is the form: the exception was defined **before** the case arrived, with a reason and a limit, and in plain view.

Write your own: "improvements that remove a barrier to use count for three times their reach". The number is a value judgement. So was raw reach.

## The score forgets what does not yield
McBride closes the page with the warning that the score is not a hard rule, and cites dependencies and features without which certain customers do not buy [@mcbride2018]. Atlassian lists accessibility, deadlines and compulsory work among what may weigh more than the score, and notes that small ideas with high scores can crowd out reliability work [@atlassian2026].

The second warning deserves an explanation. The score divides by effort, and the minimum effort is a floor of half a month. Tiny ideas have a tiny denominator and rise. A team that only serves the top of the list can spend a year delivering half-month things, each of them justified, while the database ages. Every decision was the best one, and the whole was poor. The way out is to reserve capacity by **type of work** before ordering within each type; the possible divisions are in [aula:investir].

## Dividing by effort is best only when the work can be sliced
Ordering by "gain per month of work" has a mathematical guarantee, and it comes with a condition: that you can do **a piece** of an idea and collect the matching piece of the gain. In that case, filling the capacity from the highest ratio down is the best plan. Half a ramp, however, helps nobody.

With whole ideas, the order can fail. The capacity is 5 person-months. Idea P yields 300 and costs 2, a ratio of 150. Ideas Q and R yield 350 each and cost 2.5, a ratio of 140. By score, P goes in first, then Q fits, and half a month is left over: a gain of 650. The best plan is Q and R, with 700, and it **leaves out the first on the list**.

The loss here was 7%, smaller than the error in any factor. That is why the question seldom deserves an algorithm. It deserves a look at the end: with the capacity almost full, compare the plan from the list with two or three plans that make better use of what is left. Treating the whole set, with dependencies, is in [aula:portfolio].

::: debate Is it worth scoring guesses?
**Yes, because the alternative is worse.** This is McBride's argument: choosing an impact number looks unscientific, and what exists in its place is a tangle of gut feelings [@mcbride2018]. The score forces people to talk about reach and effort, and exposes the pet idea of whoever is in charge.

**No, because numbers lend certainty to what has none.** This is Krisper's criticism of ordered scales: better to describe ranges and probabilities than to multiply steps [@krisper2021, p. 1]. If experts' predictions hardly correlate with the result, as in the gyms [@milkman2021], the score puts noise in order.

**It depends on what is done with it.** As a coarse filter, in which threefold differences rule and 20% ones are ignored, the score works with large errors. As an order of execution, line by line, it does not.

This lesson's position is the third, with an addition: the best product of a round of RICE is the list of disagreements. If the meeting ended with scores and without a new question, it failed.
:::

## A cheap test is worth more than a decimal place
The parts above may give the impression that the remedy for uncertainty is better modelling. Most of the time, the remedy is to **ask the world**. Kohavi and Longbotham maintain that we are poor at assessing ideas, and that this is the greatest reason for testing [@kohavi2023, p. 3-4]. Milkman and colleagues draw the same lesson from the gyms: if predicting is so hard, test many ideas at once [@milkman2021, p. 7-8].

Gilad's example, invented by him, shows the dynamics. A chatbot, loved by everyone, rises and falls on the list as estimates, a survey and interviews come in. In the test with 200 customers, 167 turn the feature on, and two weeks later 24 are left [@gilad2026]. No spreadsheet sum would have brought up the 24.

There is a catch for those who do not have millions of users. Good Earth reaches 900 people, and a controlled experiment with that audience sees only large effects. In that case, the cheap test takes another form: doing the alert **by hand** for two weeks, with one person sending messages to thirty farms, and counting how many changed what they were going to do. It is small, without random assignment and biased. Even so, it answers the question the program pointed to as the one that was worth something: does the alert work?

# agora
## Exercises, from the sum to the decision
::: exercicio 1. The score and the unit
A school is assessing three ideas. **Meeting reminder:** reaches 240 families a month, impact 0.5, confidence 80%, effort 1 person-month. **Audio newsletter:** reaches 90 families every two months, impact 2, confidence 50%, effort 1.5. **Digital noticeboard:** reaches 1,200 families a year, impact 0.25, confidence 100%, effort 0.5. Put everything into two-month periods and calculate the scores. What has to be true for the conversion to be valid?
:::

::: solucao
Per two months: reminder, 480; newsletter, 90; noticeboard, 200. The scores: $480 \times 0.5 \times 0.8 / 1 = 192$; $90 \times 2 \times 0.5 / 1.5 = 60$; $200 \times 0.25 \times 1 / 0.5 = 100$.

The conversion assumes that each month brings different families. If they are the same 240 every month, the two-month reach is still 240, and the reminder's score falls to 96, below the noticeboard. The question to ask is whether the column counts **people** or **occasions**. Both work, as long as impact is measured in the same way: per person or per occasion.
:::

::: exercicio 2. The multiplier of a score
Reach has a multiplier of 1.5, impact 2 and effort 1.5. Two ideas have scores of 640 and 360. Calculate $F$ and the chance that the order is right, with independent errors.
:::

::: solucao
$\ln 1.5 = 0.405$ and $\ln 2 = 0.693$. The sum of squares is $0.164 + 0.480 + 0.164 = 0.809$, with a root of 0.900. So $F = e^{0.900} \approx 2.46$.

The ratio is 1.78, with a logarithm of 0.575. The chance is $\Phi(1.645 \times 0.575 / (1.414 \times 0.900)) = \Phi(0.744) \approx 0.77$. Close to three in four. It will do for choosing if the choice can be undone, and it is little for a three-year contract.
:::

::: exercicio 3. Two formulas for ICE
Build two ideas with scores from 1 to 10 in which the average prefers one and the product prefers the other. Then prove that, if two ideas have the same average, the product prefers the one whose values are closer together, in the case of two factors.
:::

::: solucao
One example: (10, 1, 10) has an average of 7 and a product of 100; (6, 6, 6) has an average of 6 and a product of 216.

For the proof, let the factors be $a$ and $b$ with $a + b = 2m$ fixed. Write $a = m + d$ and $b = m - d$. The product is $m^2 - d^2$, highest when $d = 0$ and lower the further apart the two are. ∎ The product punishes imbalance, and the average does not see it. If a factor close to zero should kill the idea, such as no confidence or no reach, the product is consistent with that.
:::

::: exercicio 4. The curse with real data
Your team recorded, for 24 deliveries, the predicted score and the result measured in the same unit. The average of the scores was 100 and that of the results, 60. Among the six deliveries with the highest scores, the predicted average was 180 and the actual one, 80. What is general exaggeration, what is the curse of choosing, and what correction would you apply to a new score of 200?
:::

::: solucao
General exaggeration appears in the whole set, with no choosing: 60 for every 100 predicted. Applied to the top six, it would give $180 \times 0.6 = 108$. The actual figure was 80. The difference of 28 is what is left for the choosing: the six are at the top partly because their guesses erred upwards.

A linear correction passes through the two known points: a score of 100 corresponds to 60, and a score of 180, to 80. The slope is $20/80 = 0.25$. For 200: $60 + 0.25 \times 100 = 85$. It is the shrinkage theorem with $w = 0.25$ and without pulling towards zero. These are 24 points and a line drawn from two averages: use it as an order of magnitude and redo it when there are more deliveries. A better sum fits the line to all 24.
:::

::: exercicio 5. Where to spend the week of study
Idea A is worth 200 if it works and zero if it does not, with a 50% chance. Idea B is worth 80 for certain. Only one fits. (a) Which do you choose without more information? (b) How much is it worth to know whether A works? (c) A test costs 25 and is always right: does it pay? (d) And if the test is right 80% of the time, in both directions?
:::

::: solucao
(a) A, with an expected value of 100 against 80.

(b) Knowing: half the time A works and yields 200; the other half you switch to B and collect 80. The average is 140. The value of information is 40.

(c) Yes, 15 is left over. The value comes entirely from the half in which you **give up** on A.

(d) The test says "works" half the time. When it does, the chance that A works is 0.8, and A is worth 160. When it says "does not work", the chance is 0.2, A is worth 40, and you choose B, 80. The average is $0.5 \times 160 + 0.5 \times 80 = 120$. The test is worth 20 and costs 25: **it does not pay**. A slightly worse test wiped out half the value. The quality of the test enters the sum as much as its price does.
:::

## A qualifying case: four ideas for the bus
::: exercicio 6. The Linha Viva spreadsheet
The case is fictional, with invented numbers. The Linha Viva app gives bus times. The team has **8 person-months** this quarter. The spreadsheet arrived like this:

| Idea | Reach per quarter | Impact | Confidence | Effort | Score |
|---|---|---|---|---|---|
| Dark theme | 30,000 | 0.25 | 100% | 1 | 7,500 |
| Crowding alert | 25,000 | 1 | 80% | 4 | 5,000 |
| Paying in the app | 20,000 | 1 | 50% | 8 | 1,250 |
| Accessible route | 1,200 | 3 | 80% | 3 | 960 |

Four pieces of information arrive afterwards.

1. In the last 12 deliveries, actual reach was, at the median, 40% of what was predicted, ranging from 10% to 120%. Actual effort was, at the median, 1.6 times the prediction.
2. The legal analyst points out that the app's website is subject to the accessibility obligation, and that there is an open formal complaint.
3. The engineer says that 8 person-months for payment is "if the bank grants access in the first month". The bank has not answered yet.
4. The crowding alert depends on data that the bus company supplies for 30% of the lines.

Say what to do with the 8 person-months. Show what each piece of information changes in the spreadsheet, what it does not change, and what would have to be true for your decision to be wrong.
:::

::: solucao A defensible answer, with comments
**Decision: accessible route (3), dark theme (1) and a test of the crowding alert on the lines that already have the data (up to 2). A reserve of 2 for overruns.**

**The obligation leaves the queue.** The accessible route is last by score, and the score is not the right question. There is a legal requirement and an open complaint. Ask the legal department for the deadline and the exact scope of the obligation, because what the law covers may differ from the accessible route as the team designed it.

**The history changes the promise, not the order.** If every idea delivers 40% of its reach with 1.6 times the effort, all the scores are multiplied by $0.4/1.6 = 0.25$. The order stays the same, and the commitment to the board falls to a quarter. What threatens the order is the **variation**, from 10% to 120%: a large multiplier. Between the dark theme and the crowding alert, the ratio is 1.5, and below double the score does not order.

**The overrun changes what fits.** At 1.6 times, 3 + 1 become 6.4 person-months. That leaves 1.6 for the test, and not 4 for the whole alert. A decision that used all 8 at the predicted value would overrun half the time, or more.

**The company's data bring down the alert's reach.** With 30% of the lines, 25,000 becomes close to 7,500, if the lines are similar, and the score falls to 1,500. The 80% confidence had no way of warning about this. The test answers whether the alert changes the behaviour of people who see it, and that is an argument for requesting the data for the other lines.

**Payment is waiting for an answer, not for a score.** The doubt is a yes or no, and the bank is the one who settles it. The next step is an email with a deadline. Putting in 8 person-months now is betting the quarter on a condition nobody controls.

**A defensible alternative:** the accessible route and the crowding alert on the lines with data, without the dark theme, to keep the team on two fronts. **A weak answer:** following the spreadsheet from top to bottom, or recalculating the four scores to two decimal places and stopping there.

**What would show that the decision is wrong.** The legal obligation already being met in another way; the bank confirming access this week; the dark theme reducing complaints about reading, which would take it out of the minimal impact class.
:::

| Marking criterion | Weight |
|---|---|
| Takes the obligation out of the contest and asks for confirmation of what it covers | 25% |
| Uses the history for promise and capacity, and sees that it does not reorder | 25% |
| Corrects the alert's reach and proposes a test instead of all or nothing | 20% |
| Separates a doubt to be studied from a doubt to be asked about | 15% |
| Says what would show that the decision is wrong | 15% |

## A research project that fits into one semester
**Question.** Does asking for a range and a source for each factor change the order of the ideas and improve the prediction, compared with asking for one number?

**Why it matters.** We did not find a controlled evaluation of RICE. The question is small enough for a class or a company to answer.

**Method.** Gather 20 features already launched by one product, with usage and effort known and kept secret. Participants randomly assigned to two groups score the same 20, with the same description sheet. One group uses the ordinary spreadsheet. The other fills in low, likely and high, with the origin of each value.

**Measures.** The main one is the rank correlation between the score and the actual value, per participant. The second is the proportion of actual values that fall within the ranges. The third is the time spent, because a small improvement for twice the time may not be worth it.

**Threats to validity.** There are results only for what was launched, and the rejected ideas were left out; people who know the product may remember the result; and "actual value" measured by usage is not the same as benefit. **Size.** With twenty ideas, each person's correlation is very unstable. What gives the study its strength is the number of participants: calculate it beforehand, with a pilot of ten.

**What each result would mean.** If the ranges do not improve the order, they may still improve the decision, by showing ties. If the correlation is near zero in both groups, the problem lies in the guesses, and no spreadsheet solves it.

# lembrar
## What is in dispute today
**Should confidence go into the score or stay beside it?** Inside, it works as shrinkage, and the theorem in this lesson shows when that is right. Beside it, it preserves the difference between a sure idea and a bet with the same score. The practice sources put it inside. Our suggestion is to use both: shrink in order to promise, and show the range in order to choose.

**Shrink everything or protect the extremes?** If gains come from many similar improvements, a strong discount is good. If they come from a few enormous ideas, it eliminates them. Azevedo and colleagues suggest that finding out which case the company is in should be one of the first questions [@azevedo2019, p. 45]. Most teams have never kept the data that would answer it.

**Is it worth predicting, if you can test?** The answer depends on the price of the test. Those with millions of visits test almost everything. Those who serve nine hundred people need to predict more, and predict better.

## Three open questions and how to investigate each one
::: aberto Do priority scores predict the value delivered?
We did not find a study that followed RICE scores through to the result.

**Method.** For a year, a company keeps every score on the day it was given, including those of rejected ideas, and measures the result of what was delivered with a criterion set beforehand. **Analysis.** Rank correlation, calibration of confidence and the part of the prediction that comes from each factor. **Threat.** There are results only for what was done, and what was done had a high score. Reserve a tenth of the capacity for ideas drawn from the list: it is the only way to know how the others stood.
:::

::: aberto Does stated confidence mean anything?
If 80% and 50% carry information, the ideas at 80% should be right more often.

**Method.** Separate past deliveries by confidence step and compare the distance between predicted and actual at each step. Forty deliveries already show whether the pattern exists. **An uncomfortable and likely result.** The steps cannot be told apart. **What to do then.** Replace the percentage with a list of evidence and measure again. **Threat.** High-confidence ideas may also be the smallest and the most like what already exists.
:::

::: aberto How much does the queue change when equity enters the sum?
Health economics has methods for showing who gains from each option [@cookson2017]. In digital products we did not find a published application.

**Method.** Redo the prioritisation of a past quarter in three ways: raw reach, reach weighted for people who are prevented from using the service today, and exceptions written in advance. Compare the queues and show them to the people affected. **Threat.** The weight may become decoration if whoever sets it is the same group as always. The question "who set the weight?" is part of the result.
:::

## What would make this lesson change its mind
If a serious follow-up showed that scores order delivered value well, with differences of 20% telling ideas apart, the rule about doubling would fall, and the score would deserve more respect than it gets here. If teams that record ranges made worse or much slower decisions than others, the recommendation to show uncertainty would have to be rethought. And if the confidence steps turned out to be calibrated without any list of evidence, the criticism of column C would lose its force.

## A fifty-minute round
The script gathers this lesson's defences into a meeting of ordinary length. It works for up to eight ideas and up to six people.

**The day before.** Each person receives the sheet for each idea, with reach already filled in from data and the source beside it. They write, alone, impact with its unit and effort at three points. Whoever proposed an idea does not score its confidence.

**Minutes 0 to 5.** Read aloud what column C means and what is not up for a vote: law, contract, safety.

**Minutes 5 to 25.** Show the guesses side by side, without names. Talk only about the lines where the largest is more than double the smallest. The question is "what do you know that I do not?". If the divergence comes from different audiences, split the line.

**Minutes 25 to 35.** Calculate scores and ranges. Form groups with the doubling criterion. There are usually three.

**Minutes 35 to 45.** In the top group, each idea receives a sentence: "we would give it up if we discovered that...". Choose the cheapest test for the favourite.

**Minutes 45 to 50.** Write down the decision, the reason that is not the score and the date for checking. Keep the spreadsheet.

The script is the lesson's proposal, assembled from pieces the studies support, and has not been evaluated as a whole. The part with the best support is that of the guesses written separately. If time runs short, cut the calculation before you cut the conversation about the divergences.

## Take this into Monday
1. **Define column C in one sentence**, written at the top of the spreadsheet: evidence, chance or brake. All three are acceptable; the mixture is not.
2. **Ask for the guesses separately**, before the meeting, and show the three values: lowest, middle and highest.
3. **Group instead of ordering.** Scores less than twice apart go into the same group. Within the group, decide by deadline, dependency or how readily the choice can be undone.
4. **Write down the assumption that would make you give up on the favourite** and look for the cheapest test of it.
5. **Keep the spreadsheet**, dated. Six months from now, fill in the column of what happened. It is that column, not the formula, that improves the next one.

The first line takes five minutes and the fifth takes six months. If only one fits, do the fifth.

## When not to use it
Do not use it for what is compulsory by law, by contract or for safety: that gets done. Do not use it to compare things of different natures, such as a bug fix and a product bet. Do not use it when there are two ideas and a twenty-minute conversation settles the matter. Do not use it when waiting is costly and unequal, in which case the question is the one in [aula:atrasocusto]. And do not use it to end a quarrel between departments: whoever loses will argue about the numbers, because the score has given them a place to hide the disagreement.
