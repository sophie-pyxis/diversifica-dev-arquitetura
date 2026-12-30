# ideia
## An estimate is a small model with a declared error
A back-of-the-envelope sum looks like a shortcut for people with no time. The literature treats it as something else: an explicit model with few variables, in which every number can be challenged. Praveen Paritosh's thesis, defended at Northwestern in 2007, splits the process into two parts that usually get mixed up: building the model (which quantities are multiplied or added) and finding a value for each quantity [@paritosh2007, p. 28]. The arithmetic comes last and is the least interesting part.

That split changes how you discuss an estimate in a meeting. When someone says "that sounds like a lot", the useful question is: do you disagree with the model or with a value? Is a term missing, or are the 2,000 bytes wrong?

::: definicao Order-of-magnitude estimate
Let $X$ be an unknown, positive quantity. An estimate is a pair $(m, f)$ with $m > 0$ and $f > 1$, read as "I believe, with 90% confidence, that $X$ lies between $m/f$ and $m \cdot f$". The number $m$ is the central value and $f$ is the **error factor**. Saying that $X$ has been estimated "to within an order of magnitude" corresponds to $f = 10$.
:::

The definition uses a factor, not a sum, for a practical reason. The error people make tends to be proportional: someone guessing the size of a record is out "by half" or "by double", rarely "by 300 bytes whatever the size". On a logarithmic scale the factor becomes a distance: $m/f$ and $m \cdot f$ are equally far from $m$.

$$ \left| \ln X - \ln m \right| \le \ln f $$

The definition belongs to this lesson. It joins two ideas that exist separately: the 90% interval from research on judgement and the scale of ratios used in physical estimates.

## Authors disagree about how much precision to ask for
The phrase "order of magnitude" is used with different degrees of strictness, and it helps to know whom you are talking to.

| Source | What counts as a good answer |
|---|---|
| Canadian school competition used by Paritosh | getting the exponent of 10 right, with partial marks for coming close [@paritosh2007, p. 109] |
| Paritosh, on the physics and geology columns | landing within a factor of 2, finer than an order of magnitude [@paritosh2007, p. 28] |
| Google's reliability workbook | showing sound assumptions and reasoning; the final value matters less [@google2018] |
| International guide to metrology | giving the value with its standard uncertainty, the latter to at most two digits in most cases [@jcgm2008, 7.2.6] |

All four are right in different settings. The exponent tells you whether a problem exists. The factor of 2 lets you choose between products. The reasoning lets a team review the design together. The formal uncertainty is for a number that will be used by someone who took no part in the sum. The mistake in method is to mix them: working out an exponent in your head and then buying disks as if it were a measurement.

## From Fermi to the rules of thumb of databases
The name most often tied to this kind of question is that of the physicist Enrico Fermi, and the example repeated most is how many piano tuners there are in Chicago. A Brazilian dissertation from 2023, at the Universidade Regional de Blumenau, redoes the sum step by step and arrives at 225 tuners; the source it uses reports about 290 [@santosjunior2023, p. 23-24]. The error factor is $290/225 \approx 1.3$, reached with six rough assumptions. Keep that case in mind: later the lesson explains why six bad guesses can give a good product, and when that stops happening.

In computing, the tradition took another shape. Instead of solving each question from scratch, database researchers published **rules of thumb**: stable ratios between capacity, speed and price. Jim Gray and Prashant Shenoy's report, from 2000, numbers more than twenty of them and warns in its introduction that many are folklore and need to be re-evaluated constantly [@gray2000, p. 1]. A much-quoted talk by Jeff Dean, an engineer at Google, played the same part for distributed systems: a table of latencies, from reading the processor cache to a trip across the world, followed by short sums to compare designs before writing code [@dean].

The two traditions complete each other. Fermi's teaches you to break things down. Gray's and Dean's supply the numbers that go into the pieces, and remind you that the numbers age.

## Seven ways to reach a number nobody gave you
Breaking the question down is the advice; what is missing is *how*. Paritosh proposes seven routes, which he calls heuristics [@paritosh2007, p. 1]. The right-hand column is this lesson's translation to systems, with invented numbers.

| Route | The question it asks | Example in systems |
|---|---|---|
| Parts | what pieces is this made of? | record = fields + index + page header |
| Analogy | what have I measured that looks like this? | the invoice service writes 1,800 bytes per item |
| Class | what value holds for the whole kind? | a text log usually takes more room than a binary one |
| Density | what is the rate per unit? | 0.3 receipts per customer per day |
| Domain laws | which formula links the quantities? | bandwidth = rate × size × 8 |
| Balance | does what comes in equal what goes out? | written per day = deleted per day, once past the retention period |
| Scale-up | what does a smaller case say about the larger one? | a table with 1 million rows takes 4 GB |

The list helps when you are stuck. If the parts don't tell you the size of the record, try analogy; if no service looks similar, try scaling up. It also helps you check: two different routes to the same number are better than the same route walked twice.

## What an order-of-magnitude estimate is not
Three neighbours are mistaken for it.

- **A forecast** says what will happen to demand. The estimate says what follows *if* demand is that. Redoing the multiplication doesn't correct an error in the forecast.
- **Capacity measurement** observes a system that exists. The estimate is for before it exists, or for finding out which measurement is worth making.
- **Effort estimation**, in days or points, deals with human work, with commitment and negotiation in the middle. Level 18 takes care of it.

# imagine
## The pot gets the decision right and hides the shape of the error
The cook chooses between two pots. The picture gets the essential point right: the quality of the sum is judged by the decision it supports. With the school pot at 40 kilos, being anywhere between 22 and 28 changes nothing.

The picture misleads in one respect. The rice is a product of two factors, people and handfuls, and the cook knows both well. A system usually has four to eight factors, and some have never been seen by the person estimating. The error in each multiplies with the errors in the others. It also hides time: the rice is gone by the end of lunch, while the receipt is kept for five years and adds to tomorrow's.

# preveja
## Intuition fails more on the interval than on the value
When the lesson asks which resource needs the most attention, many people answer "requests per second". I know of no study that has measured that specific mistake, so treat the sentence as the lesson's own observation. What research has measured well is another mistake, one that also catches experienced people: **giving an interval that is too narrow**.

Craig McKenzie, Michael Liersch and Ilan Yaniv asked 43 information technology professionals and 92 students for 90% confidence intervals. The questions were about the IT industry and about the students' own university, so each group was expert in one subject and new to the other. The intervals should have contained the true value 90% of the time. They did so 41% of the time for questions about percentages and 39% for questions about quantities [@mckenzie2008, p. 184].

The result about experts is the most useful one for people who design systems. They came closer to the right value, but they also gave narrower intervals, and one effect cancelled the other in the hit rate [@mckenzie2008, p. 179]. Experience improved the centre and did not improve the honesty of the range. The study has clear limits: general knowledge questions about an industry, volunteer participants and a single group of professionals. It did not measure capacity estimates.

::: exemplo How far to widen an interval that hits 40%
Suppose your errors, on a logarithmic scale, follow a normal curve centred on the right value. You declare a factor $f = 2$ with 90% confidence, but you are right 40% of the time. The 90% interval of a normal curve extends to 1.645 standard deviations, and the 40% one to 0.524. So your true deviation is $1.645 / 0.524 \approx 3.14$ times what you imagined. The honest factor is $2^{3.14} \approx 8.8$.

"Out by double at most" becomes, at that hit rate, "out by almost nine times". The sum is the lesson's own and depends on assuming normality; the 40% rate is about what the study observed.
:::

## Breaking it down helps when the direct answer is very uncertain
Splitting the question into parts is the universal advice, and it too has been tested. Donald MacGregor and J. Scott Armstrong ran experiments with 280 people and compared the direct guess with a multiplication of parts. Decomposition improved accuracy when the quantity was extreme and very uncertain. In other cases it often made things worse [@macgregor1994].

The explanation fits in one inequality, proved in the section on the lines of code. For now, the consequence: if you already know by measurement that a receipt has 2,000 bytes, don't split it into fields to "estimate better". You would be swapping one known quantity for several unknown ones.

## Familiarity with the unit decides the size of the error
Paritosh reports an experiment from Benjamin Linder's thesis with final-year mechanical engineering students. Asked to estimate the dimensions of an aluminium bar, everyone got the order of magnitude right. Asked to estimate the energy stored in a 9-volt battery, more than 90% got the order of magnitude wrong, and the answers were spread over nine orders, even with the most extreme values left out [@paritosh2007, p. 138].

The same people, the same training, opposite results. Length is something you see every day; energy in joules is not. For people who design software the translation is direct: you have a feel for how many people use the service, and probably none for how many bytes a record takes up with its indexes. **Distrust first the quantity you have never seen on a dashboard.**

## Language models repeat the same habit
Many people now ask a language model to do the sum. In 2021, a group at the Allen Institute gathered a thousand real Fermi problems and showed that the models of the day, even after being tuned for the task, were out by two orders of magnitude on average [@kalyan2021]. Models have improved a great deal since then on the central value. On the interval, a 2025 study found a pattern much like the human one: intervals declared at 99% confidence contained the answer about 65% of the time, on average [@epstein2025, p. 1]. The test used small models and competition questions whose answer is an exponent. You can't extend the figure to every model, but you can take a rule of use from it: ask for the assumptions and work out the range yourself.

# rodar
## The error of a product grows with the root of the sum of squares
The lesson's program multiplies single values. What happens when each factor is a range? There is a closed answer, and it is the most valuable tool in this lesson.

::: teorema Error factor of a product
Let $X_1, \dots, X_n$ be positive, independent quantities, where $\ln X_i$ follows a normal distribution with median $\ln m_i$, and where the 90% interval of $X_i$ is $[m_i / f_i,\; m_i f_i]$. Then $P = X_1 X_2 \cdots X_n$ has median $m = m_1 \cdots m_n$ and a 90% interval equal to $[m/F,\; mF]$, with
$$ \ln F = \sqrt{(\ln f_1)^2 + \cdots + (\ln f_n)^2} $$
:::
::: demonstracao
The logarithm of the product is the sum $\ln P = \sum \ln X_i$. A sum of independent normals is normal, with mean equal to the sum of the means, $\sum \ln m_i = \ln m$, and variance equal to the sum of the variances. Let $z = 1.645$ be the point that leaves 5% in each tail of the standard normal. The 90% interval of $\ln X_i$ has half-width $z s_i = \ln f_i$, so $s_i = \ln f_i / z$. The variance of $\ln P$ is $\sum (\ln f_i)^2 / z^2$, and the half-width of its 90% interval is $z$ times the root of that, namely $\sqrt{\sum (\ln f_i)^2} = \ln F$. Because the exponential is increasing, the limits of $\ln P$ become the limits of $P$. The median also passes through the exponential without changing position. $\blacksquare$
:::

The international guide to uncertainty reaches the same sum of squares by another path, with relative variances and a first-order approximation, and notes that the logarithm makes the relation exactly linear [@jcgm2008, 5.1.6]. The version with normals in the logarithm holds for large factors, which is our case.

The consequence is a surprise. Four factors, each up to 2 times out, don't give an error of 16. They give $2^{\sqrt{4}} = 4$. Some errors go up, others go down, and part of them cancels. That is why the piano tuner sum worked.

## Redo the bank's sum with ranges
The ranges below are invented for the lesson, like the rest of the case. Two new quantities come in: the copy factor, which in practice is a little over 3, and the slack that every database takes up beyond the data.

```python rodar
from math import exp, log
from random import Random

ranges = {
    "per day": (6e6, 11e6),
    "bytes": (1_000, 6_000),
    "copies": (3.0, 3.6),
    "slack": (1.1, 2.0),
}
Z = 1.645
rng = Random(7)


def draw(low, high):
    centre = (log(low) + log(high)) / 2
    deviation = (log(high) - log(low)) / (2 * Z)
    return exp(rng.gauss(centre, deviation))


def simulate(times):
    totals = []
    for _ in range(times):
        product = 5 * 365 / 1e12
        for low, high in ranges.values():
            product *= draw(low, high)
        totals.append(product)
    return sorted(totals)


totals = simulate(100_000)
print(f"median {totals[50_000]:.0f} TB")
print(f"90% between {totals[5_000]:.0f} and {totals[95_000]:.0f} TB")

squares = {n: (log(b / a) / 2) ** 2 for n, (a, b) in ranges.items()}
print(f"factor from the formula: {exp(sum(squares.values()) ** 0.5):.2f}")
for name, q in squares.items():
    print(f"{name}: {q / sum(squares.values()):.0%} of the uncertainty")
```

The formula predicts a median of 177 TB and a factor of 2.71, that is, from 65 to 479 TB. The random draws repeat that with small sampling differences.

Three readings come out of this.

1. **The central value doubled** compared with the 87.6 TB of the first sum. Part comes from the centre of the size range, which is 2,449 and not 2,000. The rest comes from the extras the short sum left out. A single value, multiplied correctly, is still wrong if a factor is missing.
2. **Multiplying all the worst cases overstates it.** The product of the minimums gives 36 TB and that of the maximums gives 867 TB. That interval covers much more than 90%, because it needs everything to go wrong at the same time.
3. **The size of the record accounts for 81% of the uncertainty.** If you have one hour to improve the estimate, spend it measuring bytes. Refining the number of copies, which accounts for less than 1%, changes nothing.

## Two independent estimates are worth more than one refined one
Suppose someone loads a sample into a test database and measures 3,000 bytes per receipt, indexes and slack included. Multiplied by 14.6 billion receipts and 3 copies, that gives 131 TB, with an error factor the person puts at 1.5. You already had 177 TB with a factor of 2.71. Which should you use?

::: teorema Combining estimates
Let $(m_1, f_1)$ and $(m_2, f_2)$ be two estimates of the same quantity, with errors in the logarithm that are independent, normal and centred on zero. Among the weighted averages of the logarithms, the one with the smallest variance uses weights proportional to $1/(\ln f_i)^2$, and its error factor $F$ satisfies
$$ \frac{1}{(\ln F)^2} = \frac{1}{(\ln f_1)^2} + \frac{1}{(\ln f_2)^2} $$
:::
::: demonstracao
Let $v_i$ be the variance of the error in $\ln m_i$, proportional to $(\ln f_i)^2$. The average with weights $w$ and $1-w$ has variance $V(w) = w^2 v_1 + (1-w)^2 v_2$. Its derivative is $2 w v_1 - 2(1-w) v_2$, which is zero at $w = v_2/(v_1+v_2)$, that is, $w$ proportional to $1/v_1$. The second derivative, $2(v_1+v_2)$, is positive, so this is a minimum. Substituting, $V = v_1 v_2 / (v_1 + v_2)$, or $1/V = 1/v_1 + 1/v_2$. $\blacksquare$
:::

Here the combination gives 137 TB with a factor of 1.46. The better estimate weighs six times more, and the worse one still helps a little.

Before combining, check whether the two contradict each other. The distance between them is $\ln(177/131) \approx 0.30$. If both are honest, it should fall within $\sqrt{(\ln 2.71)^2 + (\ln 1.5)^2} \approx 1.08$ 90% of the time. They agree. If the difference went beyond that, averaging would be the mistake: there would be a forgotten factor or a swapped unit on one side, and the discrepancy would be the most valuable information in the meeting.

## The peak depends on the size of the window
The lesson multiplies the average by 5 and moves on. Where does a number like that come from? The peak is not a property of the service alone: it belongs to the service **and to the window you measure in**.

The experiment creates a day with an invented usage curve, weaker overnight and stronger at midday, and scatters the requests at random within each hour. Then it measures the largest value per second, per minute and per hour, always divided by the average.

```python rodar
from random import Random

curve = [1, 1, 1, 1, 1, 2, 4, 6, 8, 9, 10, 11, 12, 11, 10, 9, 9, 10, 10, 8, 6, 4, 3, 2]
rng = Random(11)


def simulate_day(average):
    seconds = [0] * 86_400
    for hour, weight in enumerate(curve):
        for _ in range(round(average * 86_400 * weight / sum(curve))):
            seconds[hour * 3600 + rng.randrange(3600)] += 1
    return seconds


def peak(day, window):
    return max(sum(day[i : i + window]) for i in range(0, 86_400, window)) / window


for average in (1, 10):
    day = simulate_day(average)
    for name, window in (("second", 1), ("minute", 60), ("hour", 3600)):
        print(
            f"average {average:>2}/s, peak per {name}: {peak(day, window) / average:.1f} times the average"
        )
```

With the same curve, the service with 1 request per second peaks at 9 times the average when you look second by second and at 1.9 when you look hour by hour. The service ten times larger peaks at 3.6 per second. The busy hour is the same in both; what changes is the noise. When arrivals are independent, the standard deviation of the count in a window that expects $\mu$ requests is $\sqrt{\mu}$, and the relative deviation is $1/\sqrt{\mu}$. At 463 per second it is close to 5%. At 5 per second, close to 45%.

```svg alt="Bars with the peak divided by the average in three windows. For an average of 1 request per second: 9.0 per second, 2.5 per minute and 1.9 per hour. For an average of 10: 3.6, 2.1 and 1.9." legenda="Read from left to right, from the short window to the long one. The blue bars are the small service and the yellow ones the service ten times larger. In the one-hour window the two are level: what remains is the curve of the day."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M30 200H385" stroke="#94a3b8" stroke-width="2" fill="none"/><rect x="45" y="47" width="40" height="153" rx="3" fill="#6aaeff"/><rect x="90" y="139" width="40" height="61" rx="3" fill="#facc15"/><rect x="165" y="157" width="40" height="43" rx="3" fill="#6aaeff"/><rect x="210" y="164" width="40" height="36" rx="3" fill="#facc15"/><rect x="285" y="168" width="40" height="32" rx="3" fill="#6aaeff"/><rect x="330" y="168" width="40" height="32" rx="3" fill="#facc15"/><g font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="65" y="40">9.0</text><text x="110" y="132">3.6</text><text x="185" y="150">2.5</text><text x="230" y="157">2.1</text><text x="305" y="161">1.9</text><text x="350" y="161">1.9</text></g><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="87" y="222">second</text><text x="207" y="222">minute</text><text x="327" y="222">hour</text></g><rect x="165" y="16" width="14" height="14" fill="#6aaeff"/><text x="185" y="29" font-size="15" fill="#e6edf3">average 1 per second</text><rect x="165" y="40" width="14" height="14" fill="#facc15"/><text x="185" y="53" font-size="15" fill="#e6edf3">average 10 per second</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">peak divided by average</text></svg>
```

The draws assume independent requests, and real life is worse. In a study of 153 cache server clusters at Twitter, the rate followed the rhythm of the day, but sudden spikes were also very common, caused by client retries, outside events, scans and periodic tasks [@yang2020, p. 194]. On the other hand, the rhythm of the day can be gentler than you imagine: on Azure's functions platform, about half of the calls formed a constant base with no daily variation [@shahrad2020, p. 208].

The working rule I take from this: declare the peak together with its window. "Five times the average, per second" is an assumption someone can check. "A peak of five times" is not.

## Times in a line add up; times in parallel follow the slowest
The same technique compares designs by response time, with different arithmetic. Dean uses the example of a results page with 30 thumbnails, generated from 256 KB images kept on disk. Each read costs 10 ms to position the disk, plus the transfer at 30 MB/s [@dean].

- **Reading one after another:** $30 \times 10 + 30 \times 256/30 \approx 560$ ms.
- **Reading all at once, on different disks:** $10 + 256/30 \approx 18$ ms.

The thirtyfold difference appeared before there was a single line of code. The slide itself warns that the second sum ignores variation and that the real value would be closer to 30 to 60 ms. The reason is the subject of the lesson on the tail: in parallel, the slowest of the thirty reads is in charge. Notice too what the sum did not need: no product, no brand, no version.

# linhas
## Line 6: 86,400 is almost 100,000
A day has 86,400 seconds. Swapping that for 100,000 helps you divide in your head and puts the rate 13.6% too low. Inside an estimate with a factor of 2.7, that error disappears. Google's workbook makes the opposite choice: it keeps $8.64 \times 10^4$ and writes everything in scientific notation, so that the units show in the sum and don't get lost [@google2018]. Both choices can be defended. What can't: rounding three factors in the same direction and calling the result conservative without saying so.

## Line 8: disk is a rate times a time
Line 8 multiplies five numbers. Grouped, they tell a shorter story:

$$ D = \underbrace{\lambda}_{\text{arrivals}} \times \underbrace{R}_{\text{time kept}} \times \underbrace{b\,c}_{\text{bytes per item}} $$

The product $\lambda R$ is the number of receipts kept at the same time: $8 \text{ million} \times \text{1,825} = 14.6$ billion. It is an arrival rate multiplied by the time each item stays. The next lesson names that relation, Little's law, and shows that it holds for open connections in the same way as for stored files.

Two consequences follow that the multiplication hides. First: with constant arrivals, the disk **stops growing** after five years, when what expires equals what comes in. Anyone who plans "17.5 TB a year for ever" has forgotten the deletion. Second: if deletion doesn't truly happen, $R$ is infinite and there is no steady state. The routine that deletes is part of the estimate.

## The limiting resource comes from a ratio, and the volume drops out of it
The lesson concludes that disk drives the design and requests don't. That argument can be made stronger. A disk offers two things in one package: space and operations per second. Which runs out first?

::: teorema Access density
Consider a data set with average arrivals $\lambda$, peak $p$, $c$ copies, $b$ bytes per item, retention $R$ and one disk operation per copy written. The operations per second needed for each byte stored are
$$ \frac{\lambda\, p\, c}{\lambda\, R\, b\, c} = \frac{p}{R\, b} $$
If the disk offers $q$ operations per second per byte, the set is limited by **space** when $p/(Rb) < q$ and by **access** when $p/(Rb) > q$.
:::
::: demonstracao
The number of disks required by access is $\lambda p c$ divided by the operations of one disk. The number required by space is $\lambda R b c$ divided by the capacity of one disk. The ratio of the two is $\frac{p}{Rb} \cdot \frac{1}{q}$, where $q$ is the ratio between the disk's operations and its capacity. It is greater than 1 exactly when $p/(Rb) > q$. $\blacksquare$
:::

The volume $\lambda$ and the number of copies $c$ **disappear**. A bank ten times larger needs ten times more disks, but the limiting resource is the same. What decides is the peak, the retention and the size of the item.

Apply it to the case. The team that built Facebook's warm storage counted on 80 operations per second from a 4 TB disk, to keep latency low, or 20 per terabyte [@muralidhar2014, p. 385]. Google's chapter uses 200 operations for a disk that is also 4 TB, or 50 per terabyte [@google2018]. The five-year archive asks for

$$ \frac{5}{(\text{1,825} \times \text{86,400}) \times (2 \times 10^{-9}\ \text{TB})} \approx 15.9 \text{ operations per second per TB} $$

Space is the limit, as the lesson says. By the more cautious number the margin is narrow: 15.9 against 20. Now look at what the architecture decision did. It separated the last 90 days. In that piece the retention falls to 90 days and the density rises to **322 operations per second per TB**, sixteen times what that hard disk delivers. The recent tier is limited by access. It asks for SSD, or for batched writes, even though it holds only 4.3 TB.

```svg alt="Ruler on a logarithmic scale of operations per second per terabyte, from 1 to 1,000. The 5-year archive is at 16, the limit of a hard disk at 20 and the 90-day tier at 322." legenda="Each larger mark is worth ten times the one before. To the left of the dashed line, space runs out first. To the right, operations do. Separating the 90 days took the recent data to the other side."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><rect x="30" y="60" width="150" height="90" fill="#16273d"/><rect x="180" y="60" width="195" height="90" fill="#3a1f2b"/><path d="M30 150H375" stroke="#94a3b8" stroke-width="2"/><path d="M30 145V157M145 145V157M260 145V157M375 145V157" stroke="#94a3b8" stroke-width="2"/><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="34" y="175">1</text><text x="145" y="175">10</text><text x="260" y="175">100</text><text x="368" y="175">1,000</text></g><path d="M180 40V150" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="180" y="30" font-size="15" fill="#facc15" text-anchor="middle">hard disk: 20</text><circle cx="168" cy="150" r="8" fill="#6aaeff"/><circle cx="318" cy="150" r="8" fill="#f472b6"/><text x="160" y="132" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">5 years: 16</text><text x="318" y="132" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">90 days: 322</text><text x="40" y="82" font-size="15" fill="#6aaeff">short of space</text><text x="278" y="82" font-size="15" fill="#f472b6" text-anchor="middle">short of operations</text><text x="200" y="208" font-size="15" fill="#a9b7c6" text-anchor="middle">operations per second per TB stored</text></svg>
```

The theorem simplifies: it counts one operation per write, ignores reads and assumes disks of the same kind. Indexes raise the operations; batches lower them. Google's chapter shows both sides: 500 thousand records per second would require 2,500 disks to keep up with the writes alone, and grouping them ten by ten would still leave a few hundred [@google2018]. There one day's volume is about 100 TB and access is the limit. Here the volume is similar and space is the limit. The size in terabytes, on its own, doesn't tell you which of the two cases is yours.

## Line 5: three copies rarely cost three times
Line 5 assumes that each byte takes up three. It is the most common starting point, and it errs in both directions.

Upwards: Facebook's photo system kept three copies on disks that already had their own redundancy of 1.2, for an effective factor of $3 \times 1.2 = 3.6$ [@muralidhar2014, p. 388]. Downwards: instead of copying, you can store check fragments that allow what was lost to be rebuilt. The same system lowered the factor to 2.8 and then 2.1 for rarely used data [@muralidhar2014, p. 383]. In Azure's storage, a code of this kind reached 1.33 with calculated durability higher than that of three copies [@huang2012].

The price is paid when reading for recovery. With copies, a lost piece is read whole from somewhere else. With codes, several pieces must be read to remake one. That is why the technique appears in cold data. The lesson's decision to move what is older than 90 days opens that door: with a factor of 1.33 instead of 3, the 83.2 TB of old data would fall to about 37 TB.

## How much to buy is not the same as how much to expect
Suppose the median is 177 TB with a factor of 2.71. Buying 177 TB means running out of space in half of the scenarios. How much to order depends on what it costs to be wrong in each direction.

::: teorema The quantity that minimises expected cost
Let $X$ be the need, with continuous distribution $G$. Each unit short costs $u$, and each unit left over costs $o$. The quantity $Q$ that minimises expected cost satisfies $G(Q) = \dfrac{u}{u + o}$.
:::
::: demonstracao
The expected cost is $C(Q) = u\, E[(X-Q)^+] + o\, E[(Q-X)^+]$. Raising $Q$ slightly reduces the shortage in the scenarios where $X > Q$ and increases the surplus in the scenarios where $X \le Q$, so $C'(Q) = -u\,(1 - G(Q)) + o\, G(Q) = (u+o)\,G(Q) - u$. The derivative is increasing in $Q$, because $G$ is increasing, so the point where it is zero is the minimum. $\blacksquare$
:::

The problem comes from inventory theory and was treated by Arrow, Harris and Marschak, among others [@arrow1951]. If running short costs four times what a surplus costs, order the point that covers 80% of the scenarios: 295 TB. If it costs nine times, the 90% point: 385 TB. If you can buy more in an afternoon, as in many cloud services, running short costs little and the first order shrinks. The same estimate leads to different purchases, and the difference lies in the cost of being wrong, not in the sum.

## The number given at the hearing lost its range on the way
So far, the range has travelled with the sum. Outside the room where people estimate, it tends to fall off, and nobody has to lie for that to happen. The scene is composite and fictional, with made-up numbers.

A public archive is going to digitise nineteenth-century newspapers. At the hearing that decides the money, a member of the assembly asks how much space this takes. Berenice, the engineer, answers off the top of her head: "it's 900,000 pages, some 45 megabytes each, two copies. About 80 terabytes". Ariovaldo, who runs the archive, repeats into the microphone: "80 terabytes". Isaura, who puts the budget together, has a field in her spreadsheet that takes a single number. She types 80. At £1,500 per terabyte, that is £120,000.

In one week, the guess became funding, and the funding became a target. The "about" stayed in the room.

Berenice redoes the sum with ranges: from 800,000 to 1.05 million pages, from 25 to 100 MB per page. The median comes to 92 TB, with a factor of 2.03, that is, from 45 to 186. The chance that 80 will not be enough is 62%. Her sum at the hearing was inside the range. The trouble is that nobody heard there was one.

### What each of them had at stake
Ariovaldo waited four years for that hearing. An answer such as "between 45 and 186" could sound unprepared, and the money would go to another project. He simplified to protect the archive.

Isaura accounts for every line. An interval doesn't fit in her system, and asking for more in October counts against the whole department. She needs a figure that won't come back.

Berenice wanted to help, and answering on the spot looked like helping. Now she is afraid of correcting her own boss. She also knows that, if she keeps quiet, November's sentence will be "engineering got it wrong".

### The "roughly" that turns into a commitment
Patrícia Matsubara and colleagues followed time estimates in five companies, four of them Brazilian, with 38 days of observation and interviews with 12 people. One leader said that if he tells the customer "around fifteen days", the customer hears fifteen. Another noticed that round numbers raise the suspicion of hidden slack, and so he turns 15 into 17 [@matsubara2021, p. 5]. The same study shows a way out: one leader started to set out the items in the estimate, and the customer became more willing to accept the deadlines.

There is a warning in the same text. The search for a "defensible" number also pushed the estimators towards more optimistic values [@matsubara2021, p. 4 and 5]. These are accounts from a few teams, about time and not about disk. The bridge is this lesson's: **a number travels better when it takes its parts along, and the weak part has to go with a name.**

### Three ways to put it right
| Path | Gains | Costs |
|---|---|---|
| Stay at 80 and ask for more if it runs out | nobody takes anything back now | a 62% chance of running out, halfway through the scanning |
| Ask for 186, the top of the range | near certainty that it fits | £279,000, more than double, and Isaura's trust in the next request |
| Measure 200 pages before signing | a narrower range | two days, fragile volumes handled one more time, and a correction in public |

They choose the third. The sample gives 68 MB per page, with an error factor of 1.2, because the oldest sheets are larger than anyone thought. The new sum is 125 TB, from 99 to 156. Berenice recommends 140, which covers 80% of the scenarios: £210,000.

The price shows up at the next meeting. Ariovaldo has to say "the number I gave was low" to the people who had already praised him in public. Two rare titles will not be digitised this year, so that the increase fits. And the sample could have confirmed the 80: in that case, the two days would have looked wasted.

Isaura changes something too. Her spreadsheet gets two columns next to the value: "where it came from" and "what would change it". The field still takes a single number. Now it points to the sum.

::: exercicio Correct the number that is already out
Your director repeated an estimate of yours in public, without the range, and the number is already in a document. You have found out that it is probably low. Write the message to her, in up to six sentences.
:::
::: solucao
One version: "Ariovaldo, the 80 TB came from a sum I did on the spot, and I didn't say there was a range. I have redone it with care: the likely figure is 92, and it may go from 45 to 186. What weighs most is the size of the old pages, which we have never measured. I suggest measuring 200 pages by Thursday, before Isaura closes the figure. If you prefer to keep 80, the chance of running out of space is about 60%. Shall I write the correction with you?"

**Marking, from 0 to 5.** Owns up to their part, without accusing whoever repeated it (1). Gives the range and says which part weighs most (2). Proposes a cheap step, dated before the decision (1). Says what happens if nothing changes (1). Hiding the correction in an attachment loses a mark.
:::

**One step up.** A principal never lets a number go without its pair: "about 80, and it may double; what decides is the size of the page". If there is only time for one part, she says the second. A director recognises her own hand in the scene. She was the one who asked "how much?" in front of everybody, praised the quick answer and never asked "from how much to how much?". As long as the short answer is the one that gets rewarded, the range will go on staying in the room.

## The factor that is in none of the lines
A database doesn't take up the size of the data. Engineers at Facebook report that the pages of B-trees, the structure used by most transactional databases, were between half and two-thirds full in their production systems, which by itself means taking up more than 1.5 times the data [@dong2017, p. 3]. In structures that store records in levels, with each level ten times larger than the one before, the theoretical worst case for expired data not yet deleted is about 1.11 [@dong2017, p. 3].

That was the reason for including "slack" between 1.1 and 2.0 in the experiment. The right number depends on the product, the load and the compression, and only a test table with similar data will answer.

## Line 9: bandwidth has copies too, and repairs
The 7.4 Mbit/s is what arrives from customers. More than that moves around inside the system. If the machine that receives sends two copies to its neighbours, that is another 14.8 Mbit/s at peak. Still small.

The number that line 9 leaves out is the one for the bad day. **How long does it take to move everything?** One copy of the full data is 29.2 TB. On a 1 Gbit/s link used in full, the transfer takes 2.7 days. The same sum for the recent 90 days, 1.44 TB, gives 3.2 hours. Size enters the design through three doors: the price of the disk, the access density and the time to restore. The third is often the one that persuades whoever approves the project.

## The name of the variable warns the person; the type warns the machine
Andrew Kennedy's thesis, submitted at Cambridge in 1995, opens with a comparison: dimensions are to science what types are to programming [@kennedy1996, p. 1]. Languages treat `15` and `100` as pure numbers. Kennedy built a type system in which adding metres to seconds is rejected before the program runs, and proved that an accepted program makes no dimension error while running.

The thesis distinguishes two concepts that this lesson needs to keep apart. A **dimension** is the class of everything measured in the same way: length, time, quantity of information. A **unit** is the ruler chosen within the class. Megabyte and megabit have the *same dimension*. A checker that looked only at dimensions would accept the comparison that broke the lesson's link. Protection comes from keeping everything in a single unit and converting on the way in:

```python rodar falha
class Bits:
    """A quantity of information, always kept in bits."""

    def __init__(self, bits):
        self.bits = bits

    @classmethod
    def from_bytes(cls, n):
        return cls(n * 8)

    def __le__(self, other):
        if not isinstance(other, Bits):
            raise TypeError("compare Bits with Bits, never with a bare number")
        return self.bits <= other.bits


use = Bits.from_bytes(50 * 300_000)
print("fits" if use <= Bits(100_000_000) else "doesn't fit")
print("fits" if use <= 100 else "doesn't fit")
```

The first comparison gives the right answer. The second, with the bare `100`, stops the program instead of lying.

## When breaking it down improves the estimate
::: teorema Condition for decomposing
Under the assumptions of the error factor theorem, replacing a direct guess with factor $f_0$ by a product of $n$ parts with factors $f_1, \dots, f_n$ reduces the error factor if, and only if,
$$ (\ln f_1)^2 + \cdots + (\ln f_n)^2 < (\ln f_0)^2 $$
:::
::: demonstracao
By the earlier theorem, the product has $\ln F = \sqrt{\sum (\ln f_i)^2}$. Since $\ln F$ and $\ln f_0$ are positive and squaring is increasing on the positives, $F < f_0$ is equivalent to the inequality. $\blacksquare$
:::

With $f_0 = 10$ for the direct guess and four parts with a factor of 2, the sum is $4 \times 0.48 = 1.92$, less than $5.30$: decomposing pays. With $f_0 = 2$ and the same four parts, the sum is greater than $0.48$ and decomposition makes everything worse. This is the quantitative form of what MacGregor and Armstrong observed: it helps with what is extreme and uncertain, and hinders with what is already known [@macgregor1994]. The link between the theorem and the experiment is this lesson's interpretation.

# quebre
## A spacecraft lost to a factor of 4.45
The lesson's mistake, comparing megabytes with megabits, has a famous relative. In September 1999 NASA lost the Mars Climate Orbiter. The investigation board named the root cause: a program on the ground delivered the thrusters' impulse in pound-force seconds, and the navigation program read the file as if it were in newton seconds. The effect of the thrusters was underestimated by a factor of 4.45 [@mco1999, p. 16].

Two details are worth more than the anecdote. The first: there was an interface document that required the metric unit, and it was not followed [@mco1999, p. 16]. Writing the unit in a document doesn't protect you; checking it at the point of exchange does. The second: the board also listed contributing causes, beyond the root one [@mco1999, p. 6]. A factor of 4.45 is large enough to be noticed by someone who compares the estimate with the observation. An independent order-of-magnitude sum is good for that: it is a detector of unit errors.

## Prefixes that look the same
The difference between TB and TiB grows with every step: 2.4% at kilo, 4.9% at mega, 7.4% at giga, 10.0% at tera and 12.6% at peta. The binary prefixes were standardised in December 1998 so that kibi, mebi and gibi would leave the decimal prefixes in peace [@nist]. Next to an error factor of 2.7, ten per cent is noise. On an invoice, or on a disk that has to hold it all, it is not. **The unit is the part of the estimate that has no right to an error.**

## Multiplying single values can invent certainty
Anders Sandberg, Eric Drexler and Toby Ord analysed the Drake equation, which multiplies seven factors to estimate how many civilisations there are in the galaxy. Their argument applies to any product of guesses: using a single value for each factor amounts to declaring complete certainty about all of them [@sandberg2018, p. 3].

The article's teaching example fits in a few lines. There are nine factors, each anywhere between 0 and 0.2. With the mean value of each, 0.1, the product is one in a billion. In a galaxy of 100 billion stars, 100 with life would be expected, and the chance of none would be practically zero.

```python rodar
from math import exp, prod
from random import Random

STARS = 1e11


def chance_of_empty(rounds):
    rng = Random(1)
    total = 0.0
    for _ in range(rounds):
        chance = prod(rng.uniform(0, 0.2) for _ in range(9))
        total += exp(-STARS * chance)
    return total / rounds


print(f"single value: chance of an empty galaxy = {exp(-STARS * 0.1**9):.1e}")
print(f"with the whole range: {chance_of_empty(200_000):.0%}")
```

The authors report 21.45% [@sandberg2018, p. 4], and the simulation above reaches 21%. The mean of the product is the same in both cases. What changed was the question: "how much do we expect?" has one answer, and "what is the chance of falling below a limit?" has another. Capacity decisions are almost always of the second kind.

## Independence is the most fragile assumption
The error factor theorem assumes independent errors. If all your guesses came from the same optimistic person, or from the same sales presentation, they are wrong together. With $n$ factors of equal error $f$ and correlation $\rho$ between each pair, the variance of the sum gains the cross terms and

$$ \ln F = \ln f \cdot \sqrt{n\,(1 + (n-1)\rho)} $$

| Correlation between the errors | Total factor with 4 parts of factor 2 |
|---|---|
| 0 | 4.0 |
| 0.2 | 5.8 |
| 0.5 | 9.0 |
| 1 | 16.0 |

At correlation 1 the product of the worst cases comes back. The remedy is not statistical: it is to get each number from a different source. Volume from the business, size from a sample, retention from the legal team, copies from the service contract.

## The median misleads people who need a sum
In Facebook's graph database, the values in one of the data sets had a mean of about 1 KB and a median of about 235 bytes [@cao2020, p. 215]. Anyone who opened "a typical record" and multiplied by the total would get the disk wrong by more than four times. To add up bytes, the right number is the **mean**, even if no record looks like it. To size the response time of an ordinary request, the median tells you more. At Twitter, the mean value size per cluster ran from 10 bytes to 10 KB, with a median close to 230 bytes, and it changed over the day [@yang2020, p. 197].

The same Facebook study carries a warning for people who trust synthetic tests: a well-known load generator, tuned to have the same number of queries, the same average size and the same popularity, still produced disk statistics quite different from the real ones [@cao2020, p. 218]. Getting the averages of the input right doesn't guarantee getting the consumed resource right.

## Rules of thumb have a use-by date
In 1987 Jim Gray and Franco Putzolu calculated that it was worth keeping in memory a 1 KB disk page that was read again every five minutes. The sum balances the price of memory against the price of an access, and larger pages shorten the period. Repeated with the prices and disks of each era, it changed a great deal.

| Year of the prices | Break-even point between memory and hard disk, 4 KB pages |
|---|---|
| 1987 | 100 seconds |
| 1997 | 9 minutes |
| 2007 | 1.5 hours |
| 2018 | 4 hours |

The values come from the 2019 review, which also found five minutes between memory and SSD [@appuswamy2019, p. 116-117]. The **formula** has lasted thirty years; the **number** that gave the rule its name has not. Dean's latency table meets the same fate: it lists 10 milliseconds to position a disk and 150 milliseconds to go from California to the Netherlands and back [@dean]. The second number is tied to the speed of light and the path of the cables. The first doesn't describe an SSD. When you use a table like that, ask of each line whether it is physics or price.

## The right sum for the wrong question
Frank McSherry, Michael Isard and Derek Murray compared distributed processing systems with a careful single-threaded program on a laptop. Many of the published systems did not beat the laptop in **any** configuration tested, for the problems on which they had been evaluated [@mcsherry2015, p. 1]. The study is from 2015, covers only graph processing and doesn't condemn distributed systems in general. The lesson for estimating is about order: before asking how many machines the design needs, work out what one well-used machine can do. Google's method starts there, with the single-machine version, before distributing [@google2018].

::: limite Where the back-of-the-envelope sum stops holding
It describes averages and totals. It doesn't describe queues close to saturation, where doubling the load multiplies the wait; it doesn't describe interference between tenants; it doesn't describe the tail of response times. The next three lessons deal with those. Nor does it help when both sides of the decision fall within the range: in that case, the estimate's correct answer is "measure".
:::

# agora
## A ruler for deciding whether the estimate is already good enough
The short solution looks at three scenarios and asks whether the decision changes. You can say with what confidence.

::: teorema Margin of the decision
Let $X$ have median $m$ and error factor $f$ at 90%, normal in the logarithm, and let $T$ be a limit that separates two decisions. Then
$$ \Pr[X > T] = 1 - \Phi\!\left( 1.645 \cdot \frac{\ln (T/m)}{\ln f} \right) $$
where $\Phi$ is the cumulative distribution of the standard normal.
:::
::: demonstracao
The standard deviation of $\ln X$ is $s = \ln f / 1.645$. The event $X > T$ is equivalent to $\ln X > \ln T$, that is, $(\ln X - \ln m)/s > \ln(T/m)/s$. The left-hand side is a standard normal, and the right-hand side is the expression inside $\Phi$. $\blacksquare$
:::

The reading is a ratio between two distances: how far the limit is from your guess, divided by how badly you guess. If the limit is more than a factor $f$ away, less than 5% of the chance remains that the decision is wrong. If it is close, no arithmetic will settle it.

::: exercicio Warm-up
A service receives 40 million messages a day, of 500 bytes each, and keeps two copies for one year. Work out the average per second, in your head and exactly, and the disk.
:::
::: solucao
In your head: $4 \times 10^7 / 10^5 = 400$ per second. With 86,400 seconds it is 463, and the shortcut was 13.6% too low. The disk is $4 \times 10^7 \times 365 \times 500 \times 2 = 1.46 \times 10^{13}$ bytes, or 14.6 TB. The database slack is missing: say that this is a floor.
:::

::: exercicio Unit
The supplier sells volumes of 1 TiB. How many are needed for 87.6 TB? What mistake does someone who answers 88 make?
:::
::: solucao
$87.6 \times 10^{12} / 2^{40} = 79.7$, so 80 volumes. Whoever answers 88 treated TiB as TB and would order 10% too many. The opposite mistake, ordering 80 volumes of 1 TB, would leave 7.6 TB with nowhere to go.
:::

::: exercicio Growth and deletion
The number of receipts grows 20% a year, in yearly steps, starting from 8 million a day. Retention is five years. How much disk is there at the end of the fifth year? And at the end of the tenth?
:::
::: solucao
The first year writes $8 \times 10^6 \times 365 \times \text{2,000} \times 3 = 17.52$ TB. Five years add up to $17.52 \times (1 + 1.2 + 1.2^2 + 1.2^3 + 1.2^4)$. The sum is $(1.2^5 - 1)/0.2 = 7.44$, and the total is 130 TB, against 87.6 with no growth. At the end of the tenth year, with deletion working, years 6 to 10 remain, each $1.2^5 = 2.49$ times larger than its earlier counterpart: 324 TB. With growth, retention doesn't stabilise the disk; it makes the disk grow at the pace of demand.
:::

::: exercicio Is it worth measuring?
Use the estimate with ranges: a median of 177 TB and a factor of 2.71. The budget covers 250 TB. What is the chance of going over? Then a sample of real receipts shows a mean of 1,200 bytes, with an error factor of 1.1. What is the new chance?
:::
::: solucao
```python rodar
from math import exp, log
from statistics import NormalDist

Z = 1.645
normal = NormalDist()


def chance_of_passing(limit, median, factor):
    return 1 - normal.cdf(Z * log(limit / median) / log(factor))


print(f"before: {chance_of_passing(250, 177, 2.71):.0%}")

rest = sum((log(b / a) / 2) ** 2 for a, b in ((6e6, 11e6), (3.0, 3.6), (1.1, 2.0)))
factor = exp((rest + log(1.1) ** 2) ** 0.5)
median = 177 * 1_200 / 2_449
print(f"after: median {median:.0f} TB, factor {factor:.2f}")
print(f"chance of passing 250 TB: {chance_of_passing(250, median, factor):.3%}")
```
The chance falls from 28% to far less than 1%. An afternoon spent measuring sizes turned a bet into a decision. Notice that the measurement did not remove the uncertainty: the factor is still 1.56. It removed the part that mattered for *this* limit.
:::

::: exercicio Changing the limiting resource
In the 90-day tier, the access density is 322 operations per second per TB. (a) With the disk of 20 operations per TB, what retention would put the tier at break-even? (b) Keeping the 90 days, how many writes must be gathered into each operation for the same disk to do? (c) What does option (b) cost?
:::
::: solucao
(a) At break-even, $p/(Rb) = q$, so $R = p/(bq) = 5 / (2 \times 10^{-9} \times 20) = 1.25 \times 10^8$ seconds, or 1,447 days, almost four years. The "hot" tier would no longer be hot. (b) Gathering $k$ writes divides the operations by $k$: $322/k \le 20$ gives $k \ge 16.1$, or 17. (c) Gathering writes means waiting to write. At 463 per second, 17 records arrive in 37 milliseconds at peak, and in 184 milliseconds on average. Whoever confirms to the customer before writing the batch accepts losing the batch in a crash; whoever confirms afterwards accepts the wait. Transactional databases tackle the same cost by first writing a sequential log of the changes, which trades scattered writes for writes in a line [@gray2000, p. 2].
:::

::: exercicio Qualifying level
A team presents the interval formed by the product of the minimums and the product of the maximums of $n$ factors, each with a 90% interval and the same factor $f$, and says it has "90% confidence". Assuming normality in the logarithm and correlation $\rho \ge 0$ between each pair, derive the true coverage. Evaluate it for $n = 4$ with $\rho = 0$ and $\rho = 0.5$, and say in which case the team is right.
:::
::: solucao
Let $s = \ln f / z$ be the deviation of each logarithm, with $z = 1.645$. The half-width of the interval presented, in logarithms, is $n \ln f = n z s$. The standard deviation of the sum is $s\sqrt{n + n(n-1)\rho} = s\sqrt{n(1+(n-1)\rho)}$. The half-width measured in standard deviations is
$$ k = \frac{n z}{\sqrt{n(1+(n-1)\rho)}} = z \sqrt{\frac{n}{1+(n-1)\rho}} $$
and the coverage is $2\Phi(k) - 1$. With $n=4$ and $\rho = 0$, $k = 3.29$ and the coverage is 99.9%. With $\rho = 0.5$, $k = 2.08$ and the coverage is 96.2%. Since $\rho \le 1$ implies $1 + (n-1)\rho \le n$, we have $k \ge z$: the coverage never falls below 90%, and equality occurs only with $\rho = 1$. The team is right only if all the errors move together. In the other cases the interval is safe and too wide, and may lead to buying what isn't needed. The conclusion depends on each 90% interval being honest. If the individual intervals hit 40%, the safety disappears.
:::

## A research plan that fits in one quarter
**Question.** Do the 90% ranges a team declares for capacity contain the measured value 90% of the time? And does the rate improve if people spread probability over every possible value, instead of giving two extremes?

**Basis.** Uriel Haran, Don Moore and Carey Morewedge showed, in three experiments, that forcing people to consider the whole range of outcomes reduces overprecision [@haran2010]. The first used temperature forecasts by 103 Pittsburgh residents [@haran2010, p. 469]. I found no test of the technique on system capacity, which doesn't prove that nobody has tried.

**Method.** Choose 40 quantities your dashboard can answer: rows per day, bytes per row, peak per minute, index size. Before looking, each participant answers half in the two-extremes format and half in the spread format, with a random draw deciding which goes where. Compare the hit rates by participant.

**Analysis.** With 40 answers and a true hit rate of 90%, the standard error of the rate is $\sqrt{0.9 \times 0.1 / 40} \approx 4.7$ points. That is too little to tell 90% from 85%, and enough to tell 90% from 50%.

**Threats.** Quantities from the same system are correlated, so 40 questions are worth less than 40 independent observations. Participants may already have seen the dashboard. And the team that agrees to be measured may not represent the others.

# lembrar
## What is settled and what is argued over
It is proved, under explicit assumptions, that independent errors add in squares and that positive correlation makes the result worse. It has been measured many times that people give intervals that are too narrow, even in their own field. What remains under discussion is what to do about it at work.

::: debate A single value or a distribution?
Google's chapter works with single values, rounds up on purpose and argues that clear assumptions matter more than the result [@google2018]. Sandberg and colleagues argue that the single value hides ignorance and can reverse the conclusion [@sandberg2018, p. 3].

I read the two as answers to different questions. When the decision limit is far away, the slack absorbs the uncertainty, and the distribution only adds work. When the question is the chance of ending up on one side of a limit, or when some factor spans several orders of magnitude, the single value misleads. The margin theorem gives the criterion: compare $\ln(T/m)$ with $\ln f$ before choosing the method.
:::

::: debate Rule of thumb or first principles?
Gray and Shenoy published numbered rules because designing for the future needs trends, and asked for constant revision [@gray2000, p. 1]. Appuswamy and colleagues showed that revising means redoing the formula with new prices, not correcting the old number [@appuswamy2019]. Paritosh maintains that seven ways of breaking down and transferring knowledge cover 94% of the transformations in the solutions to 44 physics problems from one book [@paritosh2007, p. 50]. His evidence comes from a single book and a single author, and he did the classifying himself.

There is agreement behind the difference: a ratio with units survives time, and a bare number doesn't.
:::

## Open problems
::: aberto A five-minute rule for the cloud
In the cloud, the price depends on the volume, on how often and in what size you read, on the ratio of reads to writes, on how long you keep the data and on the provider. The authors of the 2019 review say that working out the break-even point in that setting is complicated, and leave it as future work [@appuswamy2019, p. 120]. *How to investigate:* write the monthly cost per object as a function of age and read rate, using one provider's public price list on a fixed date; find the age at which each tier becomes worthwhile; repeat with three price dates. *Threat to validity:* negotiated discounts change the answer and aren't public. *What would change the conclusion:* a stable break-even point across providers and dates would suggest that a rule exists; scattered points would suggest that only the formula does.
:::

::: aberto Calibrating people who estimate with a model's help
The 2025 study corrects language models' intervals with a set of questions already answered, which restores the promised coverage when the new questions resemble the old ones [@epstein2025, p. 2]. A company's capacity estimates don't resemble competition questions. *How to investigate:* gather a set of estimates from finished projects with the value measured later, calibrate on half and test on the other half, splitting by system. *Threat to validity:* cancelled projects have no measured value, and they may be the very ones that were furthest out.
:::

## What to take to a review panel
State the model before the numbers. Give each one a unit. Report the peak with its window. Show the range, and say which factor accounts for most of it. Name the limiting resource and what would make another resource the limit. End with the decision limit and the distance to it. If someone challenges a number, redo the sum aloud with that person's number: when the decision holds, that persuades more than defending your own value.
