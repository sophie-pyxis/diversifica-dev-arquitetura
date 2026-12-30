# ideia
## Two divisions of the same table tell opposite stories
The sensor in the first pass gave 24 false alarms. The supplier writes in the leaflet: "only 2.4% false alarms". The caretaker who climbs the stairs says: "eight in every ten alerts are false". Both read the same matrix, and neither got the sum wrong.

$24/990 = 2.4\%$ answers: of the **dry** days, on how many did the sensor beep? $24/30 = 80\%$ answers: of the **alerts**, how many were false? Both sentences use the words "false alarm". What changes is the number underneath.

::: definicao The confusion matrix and its four readings
For $n$ cases with truth $y$ and alert $a$, both yes or no, let $TP$ be the count with $y$ and $a$ both yes, $FN$ with $y$ yes and $a$ no, $FP$ with $y$ no and $a$ yes, and $TN$ with both no.

Dividing along the **rows**, what happened:

- recall: $TP/(TP+FN)$;
- false alarm rate: $FP/(FP+TN)$.

Dividing down the **columns**, what the sensor said:

- precision: $TP/(TP+FP)$;
- false share of the alerts: $FP/(TP+FP)$, which is one minus precision.
:::

People who design the sensor tend to think in rows. People who receive the alert live in the columns. Takaya Saito and Marc Rehmsmeier dealt with this mistake when comparing charts: with rare cases, the intuitive reading of the false alarm rate is wrong, and a chart that looks excellent can hide the fact that almost every alert is false [@saito2015, p. 1]. When you hear a percentage about alerts, the question is always "per cent **of what**?".

## The matrix has two free numbers, and every metric chooses how to join them
David Hand, Peter Christen and Nishadi Kirielle make a remark that puts the subject in order. There are four counts. The total and the number of true cases are known when the test begins. That leaves **two** free numbers: how many of the true ones were found and how many of the others set off the alarm [@hand2020, p. 2]. A single score has to merge the two, and to merge is to decide how much one is worth against the other.

Anyone who presents "F1 went up" has made that choice. Usually without knowing it.

The choice is seldom visible even in research. Juri Opitz read 42 papers describing text classification competitions from five recent years. In 73.8% there was no argument for the metric, or only an "as is standard". Only 10.9% gave a sensible reason [@opitz2024, p. 9]. And the metric can change who comes first.

## The two errors reach different people
The lesson calls the errors "wasted visit" and "missed leak". Write down who feels each one.

| when | who feels it first | who gets to know |
|---|---|---|
| false alarm | the caretaker, at three in the morning | the caretaker |
| missed leak | the neighbour below | the whole building, days later |
| correct alert | whoever lives above, and is woken up | almost nobody |
| correct silence | nobody | nobody |

The last column matters as much as the middle one. A missed leak becomes a topic for the residents' meeting. A false alarm becomes tiredness, and tiredness has no minutes. **The error nobody records seems not to exist when the threshold is decided.**

Two neighbours stay outside. How a number becomes an alert, and which cut-off is cheapest, is in [aula:limiar]. Why precision collapses when the case is rare, and how people get that sum wrong, is in [aula:taxabase]. What stays here is the table, its uncertainty and the list of who pays.

# imagine
## The neighbour's ceiling falls once; the stairs are climbed every week
The sensor image is right to keep the two stories apart. It suggests an order of gravity: a fallen ceiling is worse than a flight of stairs. That is true for **one** event of each.

The sensor produces many. In a thousand days there were 24 climbs and 4 ceilings. Whoever compares "a ceiling against a flight of stairs" is comparing events. Whoever decides the threshold compares **bills**: how many times, for whom, and with how much rest in between.

The image also hides a question. How do we know there were ten leaks? Because the water appeared. A drip behind the wardrobe, which the sensor did not catch and nobody saw, is not in the matrix. The part "Break it on purpose" returns to it.

# preveja
## "Six out of ten is 60%"
It is, for those ten. What recall will the sensor have over the next thousand days? Many people answer "about 60%, give or take 5 points". The range compatible with six out of ten runs from **31% to 83%**. The same result could have come from a sensor that misses two thirds of the leaks or from one that misses one in six.

The thousand days do not help. Recall uses only the days with water, and there are ten of them. To bring the margin down to 10 points on each side would take about 92 leaks, or 9,200 days of this building: 25 years. **The sample size is the number underneath the division, not the number of rows in the file.**

## "The new sensor is better: 8 against 6"
The neighbour below prefers the new sensor, and may be right. The data say little. If both were switched on over the same days, and the new one caught the old one's six plus two more, only two leaks separate the sensors. If they were equally good, each of those two cases would be a coin toss. The chance of both falling on the same side, whichever it is, is $2 \times (1/2)^2 = 50\%$. The result is as surprising as heads.

## "With 97% accuracy, the model is almost ready"
The first pass showed that never alerting is right 99% of the time. The mistake has a real version. Mayra Campos, in a dissertation at the University of Brasília, trained 52 models to separate two kinds of request sent to the government of Brazil's Federal District. The rare kind was 4.73% of the data [@campos2026, p. 38]. Three rows of her table tell the story:

| model | overall accuracy | recall on the rare kind | precision on the rare kind |
|---|---|---|---|
| detector trained on the common kind | 89.23% | 3.17% | 2.74% |
| detector trained on the rare kind | 37.88% | 94.05% | 7.26% |
| fine-tuned language model | 97.32% | 75.76% | 73.08% |

The first is right almost nine times in ten and practically never finds what was being sought. The second finds almost everything and floods the queue: of every hundred alerts, 93 are mistaken [@campos2026, p. 51]. The author included the false share of the alerts among her measures for a reason that is not statistical: there are few civil servants to redo the classification [@campos2026, p. 49]. **She chose the metric by looking at who works after the model.** It is the example to follow.

# rodar
## The range beside the number
The program works out two ranges for the sensor's counts. The naive formula is the most widely taught: the value, plus or minus 1.96 times $\sqrt{p(1-p)/n}$. The other is Edwin Wilson's, from 1927 [@wilson1927].

```python rodar
from math import sqrt


def naive(k, n, z=1.96):
    p = k / n
    slack = z * sqrt(p * (1 - p) / n)
    return p - slack, p + slack


def wilson(k, n, z=1.96):
    p, base = k / n, 1 + z * z / n
    middle = (p + z * z / (2 * n)) / base
    inside = p * (1 - p) / n + z * z / (4 * n * n)
    slack = z * sqrt(inside) / base
    return max(0, middle - slack), middle + slack


counts = {
    "recall": (6, 10),
    "precision": (6, 30),
    "false alarm": (24, 990),
    "no errors in 10": (0, 10),
}
for name, (k, n) in counts.items():
    a, b = naive(k, n)
    c, d = wilson(k, n)
    print(f"{name} {k}/{n}")
    print(f"  naive formula: {a:.1%} to {b:.1%}")
    print(f"  Wilson:        {c:.1%} to {d:.1%}")
```

Look at the last row. Zero errors in ten, and the naive formula returns a range of zero width: absolute certainty from ten observations. Wilson says "up to 27.8%".

```svg alt="Three Wilson ranges: recall from 31% to 83%, precision from 10% to 37%, and zero errors in ten, from 0% to 28%" legenda="The dot is what was counted; the bar runs from the lowest to the highest compatible rate. In the last one the dot sits at zero, and the bar does not."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="16" y="24" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Few cases, wide ranges</text><path d="M20 40V226" stroke="#2a3139" stroke-width="1.5"/><text x="20" y="246" font-size="15" fill="#a9b7c6" text-anchor="start">0%</text><path d="M190 40V226" stroke="#2a3139" stroke-width="1.5"/><text x="190" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><path d="M360 40V226" stroke="#2a3139" stroke-width="1.5"/><text x="360" y="246" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="20" y="70" font-size="15" fill="#e6edf3" text-anchor="start">recall: 6 of 10 leaks</text><path d="M126.42 88H302.88M126.42 80v16M302.88 80v16" stroke="#6aaeff" stroke-width="4" fill="none"/><circle cx="224" cy="88" r="7" fill="#6aaeff"/><text x="312.88" y="94" font-size="15" fill="#6aaeff" text-anchor="start">up to 83%</text><text x="20" y="132" font-size="15" fill="#e6edf3" text-anchor="start">precision: 6 of 30 alerts</text><path d="M52.3 150H146.82M52.3 142v16M146.82 142v16" stroke="#facc15" stroke-width="4" fill="none"/><circle cx="88" cy="150" r="7" fill="#facc15"/><text x="156.82" y="156" font-size="15" fill="#facc15" text-anchor="start">up to 37%</text><text x="20" y="194" font-size="15" fill="#e6edf3" text-anchor="start">misses: 0 of 10, had it been so</text><path d="M20 212H114.52M20 204v16M114.52 204v16" stroke="#fb8b8b" stroke-width="4" fill="none"/><circle cx="20" cy="212" r="7" fill="#fb8b8b"/><text x="124.52" y="218" font-size="15" fill="#fb8b8b" text-anchor="start">up to 28%</text></svg>
```

The difference comes from changing the question. The naive formula uses the standard error of the **observed** value. Wilson asks which true rates would make the observation ordinary.

::: teorema Wilson's range
Let $\hat p = k/n$ and $z > 0$. The set of rates $p$ that satisfy $\lvert \hat p - p \rvert \le z\sqrt{p(1-p)/n}$ is the interval
$$ \frac{\hat p + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}} $$
:::
::: demonstracao
Both sides of the condition are non-negative. Square them and collect the terms in $p$:
$$ \Big(1 + \frac{z^2}{n}\Big)p^2 - \Big(2\hat p + \frac{z^2}{n}\Big)p + \hat p^2 \le 0 $$
It is a parabola that opens upwards, and the inequality holds between the roots. The square of half the root term is
$$ \Big(\hat p + \frac{z^2}{2n}\Big)^2 - \Big(1 + \frac{z^2}{n}\Big)\hat p^2 = z^2\Big(\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}\Big) $$
Dividing by $1 + z^2/n$ gives the two roots in the statement.
:::

Notice the middle. It is not $\hat p$: it is pulled towards 50%, as if someone had added about two imaginary hits and two imaginary errors. With a large $n$, the pull disappears.

## How often does the range contain the truth?
"95%" is a promise about the method: in 95 of every 100 uses, the range contains the true rate. It can be checked with no random draw. For a real rate $p$ and ten cases, there are only eleven possible results. Add up the chances of those in which the range contains $p$.

```python rodar
from math import comb, sqrt


def interval(k, n, kind, z=1.96):
    p = k / n
    if kind == "naive":
        slack = z * sqrt(p * (1 - p) / n)
        return p - slack, p + slack
    base = 1 + z * z / n
    middle = (p + z * z / (2 * n)) / base
    inside = p * (1 - p) / n + z * z / (4 * n * n)
    slack = z * sqrt(inside) / base
    return middle - slack, middle + slack


def how_many_contain(p, n, kind):
    """Exact chance that the interval contains the true rate p."""
    total = 0
    for k in range(n + 1):
        a, b = interval(k, n, kind)
        if a <= p <= b:
            total += comb(n, k) * p**k * (1 - p) ** (n - k)
    return total


print("true rate     naive   Wilson    (n = 10)")
for p in (0.5, 0.8, 0.9, 0.95):
    i = how_many_contain(p, 10, "naive")
    w = how_many_contain(p, 10, "Wilson")
    print(f"{p:9.0%}{i:10.1%}{w:9.1%}")
```

With a real rate of 95%, the naive formula keeps its promise **40%** of the time. That is the most common situation when a good system is assessed on few cases. Lawrence Brown, Tony Cai and Anirban DasGupta showed that this behaviour is erratic and more persistent than people imagine, and that textbook rules about when the formula is safe mislead. For small $n$ they recommend Wilson's range or another with similar performance [@brown2001].

Wilson does not deliver exactly 95% either: in the table, it varies from 91.4% to 97.9%. With whole-number counts, no plain method hits the mark every time.

## How many cases to say "less than 5%"
One special case decides many meetings: there were no errors at all.

::: teorema Zero errors is not an error of zero
If zero errors were seen in $n$ independent cases, the upper limit of Wilson's range is $z^2/(n + z^2)$. For it to be at most $u$, you need $n \ge z^2(1-u)/u$.
:::
::: demonstracao
With $\hat p = 0$, the expression becomes $\big(\frac{z^2}{2n} \pm \frac{z^2}{2n}\big)/\big(1 + \frac{z^2}{n}\big)$. The larger value is $\frac{z^2/n}{1 + z^2/n} = \frac{z^2}{n+z^2}$. Requiring $z^2 \le u(n + z^2)$ gives $n \ge z^2(1-u)/u$.
:::

With $z = 1.96$ and $u = 5\%$, that is **73 cases without a single error**. Another sum arrives at 59: the one that solves $0.95^n \le 0.05$. Both are right. The second puts all the doubt on one side, and the first splits it between two. Choose one before you count, and write down which.

Ten leaks with no miss do not entitle you to "the sensor misses no leaks". They entitle you to "it misses fewer than 28%, by this criterion".

::: limite Three things the range does not cover
It measures only the chance of the draw. **Cases that travel together**: if the ten leaks came from one old pipe, they are almost a single case, and the real range is wider; Miller found margins up to three times larger in evaluations with grouped questions [@miller2024, p. 4]. **Wrong truth**: if someone wrote "dry" where there was water, the range surrounds the wrong number; that is the subject of [aula:golden]. **Change**: the range speaks of the period measured, not of next winter.
:::

## The same sensor in another building
Recall and the false alarm rate describe the sensor. Precision describes the sensor **in this building**. If $\pi$ is the share of days with water, precision is

$$ \frac{\pi s}{\pi s + (1-\pi) f} $$

with recall $s = 0.6$ and false alarm rate $f = 24/990$. Change only $\pi$:

| building | days with water | precision |
|---|---|---|
| new | 0.2% | 5% |
| the one in the lesson | 1% | 20% |
| old, with iron pipes | 5% | 57% |

The leaflet that says "57% of alerts are real" was measured somewhere. Ask where. And be wary of $s$ too: it can change from one building to another, because old pipes leak in a different way. That story is in [aula:taxabase].

# linhas
## Line 5 depends on a writing convention
The program writes `confusion_matrix(real, alert)`. In the scikit-learn documentation, the rows are the truth and the columns the prediction [@sklearn2026]. Other works do the opposite. Charles Elkan, in the paper that put cost-sensitive learning in order, puts the prediction in the rows [@elkan2001, p. 1]. So do Hand and colleagues [@hand2020, p. 1].

Copying a matrix from a paper into a spreadsheet without looking at the header swaps precision and recall, as in the first pass's mistake. The habit that prevents it is cheap: write "happened" and "the sensor said" on the edges, and check that the "happened" row adds up to the ten leaks.

## Lines 6 and 7, seen by whoever adjusts the sensor
The sensor measures damp and gives a mark from 1 to 5. The cut-off is the lowest mark that makes it beep. Suppose these results over the same thousand days. The numbers are invented, cut-off 3 is the lesson's sensor, and cut-off 2 is the "new sensor" from the challenge.

| cut-off | missed | false | precision | recall | accuracy | F1 | the building's bill |
|---|---|---|---|---|---|---|---|
| 5 | 7 | 2 | 60% | 30% | 99.1% | 0.40 | £14,160 |
| 4 | 5 | 9 | 36% | 50% | 98.6% | 0.42 | £10,720 |
| 3 | 4 | 24 | 20% | 60% | 97.2% | 0.30 | £9,920 |
| 2 | 2 | 90 | 8% | 80% | 90.8% | 0.15 | £11,200 |
| 1 | 0 | 400 | 2% | 100% | 60.0% | 0.05 | £32,000 |

Each column elects a different winner. Accuracy and precision choose cut-off 5. F1 chooses 4. Recall chooses 1. The building's bill, at £2,000 per miss and £80 per visit, chooses 3. **Nobody measured badly. Each column answers a question.**

One thing does not depend on opinion. Raising the cut-off never reduces the misses nor increases the false alarms, because every day with a mark of 5 also passes cut-off 4. The two columns move in opposite directions. Anyone who promises to improve both by moving the cut-off is mistaken; that takes another sensor.

## Choosing F1 is choosing a price
F1 is the harmonic mean of precision and recall, $F = 2TP/(2TP + FP + FN)$. It looks neutral, because it does not mention money. The price is inside.

::: teorema What F1 agrees to pay
A system has $T$ hits, $N$ alerts in total and $P$ true cases. Suppose lowering the cut-off adds $a$ hits and $b$ false alarms. F1 improves exactly when
$$ \frac{a}{a+b} > \frac{F}{2} $$
The bill in money, with harm $D$ per missed case and $C$ per false alarm, improves exactly when
$$ \frac{a}{a+b} > \frac{C}{C+D} $$
:::
::: demonstracao
As $TP + FP = N$ and $TP + FN = P$, we have $F = 2T/(N+P)$. The new value is $2(T+a)/(N+a+b+P)$. It is larger than the old one when $(T+a)(N+P) > T(N+P+a+b)$, that is, $a(N+P) > T(a+b)$, or $a/(a+b) > T/(N+P) = F/2$.

In the bill in money, the change avoids $aD$ and adds $bC$. It pays off when $aD > bC$. Add $aC$ to both sides: $a(C+D) > C(a+b)$.
:::

Zachary Lipton, Charles Elkan and Balakrishnan Narayanaswamy proved the continuous version: with trustworthy probabilities, the cut-off that maximises F1 is half the maximum F1. They note the difference that matters here: with costs, the limit depends only on the harms; with F1, it depends on the **system's own performance** [@lipton2014, p. 7-8].

Apply it to the building. Going from cut-off 4 to 3 adds 1 find and 15 visits: $1/16 = 6.3\%$. F1 demands more than $0.417/2 = 20.8\%$ and refuses. Money demands more than $80/2080 = 3.8\%$ and accepts. Going down to 2 adds 2 finds and 66 visits: $2/68 = 2.9\%$. Money refuses too.

Translate the 20.8% into a price: whoever maximises F1 in this building acts as if a missed leak were worth less than four wasted visits. The building said it is worth 25. The metric decided for it, in silence, by a factor of more than six.

::: debate F1, the Matthews correlation or neither?
Davide Chicco and Giuseppe Jurman defend the Matthews correlation, which is high only when all four counts do well; we read this position through Gabriel Ferreira's dissertation, because the paper did not open [@ferreira2022, ch. 3]. Hand and colleagues dislike the harmonic mean, which cannot be read as a probability, and propose $F/(2-F)$: of the cases that were true **or** were alerted, the share that was right [@hand2020, p. 3]. In the building, with cut-off 3, that is 6 in 34. Ferreira simulated twelve measures, on two kinds of model and several degrees of rarity, and concluded that the recommendation changes with the degree, and that using one measure alone can bias the choice [@ferreira2022, p. 59].

In our example, the Matthews correlation would choose cut-off 5. All three positions discuss the best way to summarise **without** knowing the harms. When you can ask someone about the harm, ask.
:::

## The bill in money has a range too
The table says that cut-off 3 beats 4 by £800. Look at where that win comes from. The two cut-offs disagree only on the days marked 3: in a thousand days, 16, of which 1 was a leak and 15 were dry. Cut-off 3 pays off if that band brings more than $15 \times 80/2000 = 0.6$ of a leak per thousand days.

It brought 1. Wilson's range for 1 in 1,000 runs from 0.2 to 5.6 per thousand. It contains 0.6. **The data prefer cut-off 3 and cannot rule out 4.** The same holds for cut-off 2, which would need 2.6 more leaks per thousand days and brought 2, with a range from 0.5 to 7.3.

Comparing cut-offs through the part where they disagree shows how far the decision depends on a single day. Three attitudes are honest in the face of that: decide on the best guess and set a date to review it; pool the data from several similar buildings; or say that, when in doubt, the building prefers to err on the side of whoever loses the ceiling. The third is a choice of values, and it may be right. What it cannot be is presented as the result of the calculation.

## Each person has their own ideal cut-off
The column "the building's bill" adds the harms as if they came out of the same pocket. Separate them. Of the £2,000 of a missed leak, the insurer pays £1,200 and the neighbour below £800. Of the £80 of a wasted visit, £30 is the building's, and £50 is the caretaker's night, which today is **not paid**. The supplier spends £15 on the complaint call for each false alarm, outside this bill. And it pays nothing for a missed leak.

```python rodar
# cut-off: (missed leaks, false alarms) in 1,000 days
cuts = {5: (7, 2), 4: (5, 9), 3: (4, 24), 2: (2, 90), 1: (0, 400)}
# who pays: (per missed leak, per false alarm), in pounds
pays = {
    "neighbour below": (800, 0),
    "insurer": (1200, 0),
    "caretaker": (0, 50),
    "building": (0, 30),
    "supplier": (0, 15),
}


def best_cut(missed, false):
    bill = {c: fn * missed + fp * false for c, (fn, fp) in cuts.items()}
    return min(bill, key=bill.get)


for who, (missed, false) in pays.items():
    print(f"{who:16} prefers cut-off {best_cut(missed, false)}")
print("the building's bill prefers", best_cut(2000, 80))
print("with a £375 penalty per miss:", best_cut(375, 15))
```

```svg alt="A line with cut-offs from 5 to 1. Caretaker, building and supplier want 5; neighbour and insurer want 1; cut-off 3 has the lowest total" legenda="On the left, those who feel only the false alarm. On the right, those who feel only the loss. The green circle is the cut-off nobody would ask for alone."
<svg viewBox="0 0 400 218" font-family="system-ui"><rect width="400" height="218" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Each one pulls the cut-off their way</text><path d="M34 128H366" stroke="#a9b7c6" stroke-width="4"/><circle cx="360" cy="128" r="17" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="360" y="134" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><circle cx="280" cy="128" r="17" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="280" y="134" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><circle cx="200" cy="128" r="17" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="200" y="134" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><circle cx="120" cy="128" r="17" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="120" y="134" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">4</text><circle cx="40" cy="128" r="17" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="40" y="134" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">5</text><text x="24" y="54" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">want cut-off 5</text><text x="24" y="75" font-size="15" fill="#e6edf3" text-anchor="start">caretaker, building</text><text x="24" y="96" font-size="15" fill="#e6edf3" text-anchor="start">and supplier</text><text x="376" y="54" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">want cut-off 1</text><text x="376" y="75" font-size="15" fill="#e6edf3" text-anchor="end">neighbour and insurer</text><text x="200" y="172" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">cut-off 3: lowest combined bill</text><text x="24" y="204" font-size="15" fill="#a9b7c6" text-anchor="start">beeps less</text><text x="376" y="204" font-size="15" fill="#a9b7c6" text-anchor="end">beeps more</text></svg>
```

Nobody prefers cut-off 3, which is the best for them all taken together. Those who feel only the loss want the sensor to beep at everything. Those who feel only the alarm want silence. There is no bad faith anywhere. **The threshold is a decision about who carries the weight**, and whoever controls the button decides for everyone.

There is a way out that does not depend on goodwill. If the supplier pays £375 per missed leak, its preference becomes cut-off 3. The figure comes from the ratio between the harms: $15 \times 2000/80 = 375$. Multiplying both costs by the same number changes no decision, as Elkan observes for any cost matrix [@elkan2001, p. 1-2]. The penalty does not need to be the size of the ceiling. It needs the right **proportion**.

## Who moved the cut-off?
In March, the supplier to the Jequitibá building sent an email: "we have updated the system and reduced false alarms by 62%". It is true: from 24 to 9. The cut-off went from 3 to 4, remotely. The email said nothing about misses. Two months later, water came through Yara's ceiling, on the third floor.

At the meeting, Yara says: "you switched off the alarm so that nobody would have any work". Edmilson, the caretaker, replies: "you are not the one climbing stairs at three in the morning". Nair, who chairs the residents' association, only learnt about the cut-off there. Otto, from the supplier's support desk, is on the phone.

What each one is defending, put generously:

- **Yara** lost her bedroom for three weeks. She is right about something nobody has confirmed: the change trades stairs for ceilings.
- **Edmilson** climbed 24 times for nothing in under three years, unpaid for the night and with nobody recording it. When the alarms fell, he slept. He was not the one who changed anything.
- **Otto** handled false alarm complaints every week. About missed leaks, none arrived: people who lose a ceiling complain to the association. From what he could see, cut-off 4 was an improvement.
- **Nair** answers for the building and for the monthly charge. She found out in public that a decision of hers had been taken by someone else.

Notice what the data **do not** say. Four misses before, five after, out of ten: the difference is one case, and each range is enormous. Nobody can prove that Yara's ceiling fell because of the cut-off without looking at that day's mark. What can be stated is the direction: raising the cut-off can only keep or increase the misses.

| way out | what it gains | what is lost |
|---|---|---|
| back to cut-off 3 today, and that is that | the lowest bill for the building | Edmilson pays with his nights again, and the matter returns in six months |
| stay at cut-off 4 | silence, and a contented supplier | the next ceiling, of someone who was not consulted |
| back to 3 and change who pays | the decision now has an owner | the charge goes up, and the meeting may refuse |

The third has four parts. The caretaker's night is paid from now on; for 24 climbs, that is £1,200 in a thousand days. The **total bill does not change**: the money leaves his night and enters everyone's charge. The alert goes first to the flat above, and the caretaker climbs if nobody replies within ten minutes. The cut-off changes only with written notice of both counts, misses and false alarms, and with Nair's yes. And the penalty per miss goes into the contract.

**The price.** Nair has to ask for more money and explain why, to people who have never climbed those stairs or lost a ceiling. Ten minutes of waiting are ten minutes of water. And if the meeting says no, the honest choice is to write in the minutes who was left with the cost. On what the law requires for night work, the person to ask is whoever handles the payroll, not this lesson.

### What research says about that room
**The threshold reveals a weight.** Andrew Vickers and Elena Elkin start from this to assess models in health care: the chance at which someone would accept treatment tells how that person weighs one harm against the other [@vickers2006]. If each person in the room has a weight, asking a technician for "the right cut-off" is asking her to arbitrate in secret.

**False alarms change those who hear them, sometimes.** James Bliss, Richard Gilson and John Deaton gave 138 students a demanding task, with alarms that were true 25%, 50% or 75% of the time. About 90% of them responded in the same proportion in which the alarm tended to be right [@bliss1995]. If that held for stairs, a sensor with 20% precision would teach someone to climb one time in five.

Christopher Wickens and colleagues looked for the same effect in air traffic controllers on duty, with 495 real alerts, 45% of them false. They did not find it. Where there were more false alerts, more alerts went unanswered, and nothing suggested that those were the true ones [@wickens2009]. They are professionals with the radar in front of them, who can check the alert with their own eyes. The caretaker has only the beep. The comparison is this lesson's: **false alarms teach people to ignore mainly when they have no other way of checking.**

::: exercicio Nair's first words
Write what Nair says after the two sentences, in up to five sentences. She has to answer Yara, Edmilson and Otto without picking a culprit.
:::
::: solucao
One version: "Yara, the cut-off changed in March, I did not know, and I should have known; the responsibility for deciding that is mine. Edmilson, you climbed 24 times for nothing without being paid, and that got past me too. Otto, I need the sensor's mark on the day of the water and both counts, misses and false alarms, at cut-offs 3 and 4. Until the residents' meeting, we go back to cut-off 3, and Edmilson's nights are paid from now on. I will bring the three options with the cost of each, and who pays it, in writing."

**Marking, from 0 to 5.** Owns her part without punishing herself (1). Treats the caretaker's night as a cost, with a number (1). Asks for the missing data, both counts, and not for an opinion (1). Says what holds until the decision (1). Does not promise that cut-off 3 would have saved the ceiling (1). If she cannot authorise the payment alone, the honest sentence is "I will ask for authorisation today".
:::

**One step up.** A principal looks, in every system that alerts, for who can move the cut-off and whether that person feels both errors. A director at the supplier would look inwards: she measures the support desk by the number of complaints, and only one of the two errors complains to support. Otto did what her dashboard asked for. While the dashboard stays like that, the next update will also "reduce alarms".

# quebre
## The box in the matrix that nobody visited
Swapping the arguments leaves a clue: 24 misses where there were only ten. There is a defect with no clue.

When the sensor beeps, someone goes up and finds out the truth. When it stays quiet, nobody goes up. The 4 misses are known only **because the ceiling fell**. The 966 "dry" days are, for the most part, days nobody checked.

Suppose Nair has 100 quiet days checked, drawn at random, with a wall meter, and one slow leak is found. One in a hundred, applied to 970 quiet days, gives 9.7 leaks, not 4. Estimated recall falls from 60% to $6/(6 + 9.7) = 38\%$.

```svg alt="A thousand days split into 30 alerts, all visited, and 970 silences, hardly any visited; only 4 misses are known" legenda="The dashed box is the part nobody checked. Rates that use it are assumptions until someone visits a sample."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The matrix knows only what someone checked</text><rect x="130" y="38" width="140" height="36" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="62" font-size="15" fill="#e6edf3" text-anchor="middle">1,000 days</text><path d="M160 74L96 98M240 74L300 98" stroke="#a9b7c6" stroke-width="2"/><rect x="12" y="98" width="170" height="62" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="97" y="123" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">30 alerts</text><text x="97" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">all visited</text><rect x="196" y="98" width="192" height="62" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><text x="292" y="123" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">970 silences</text><text x="292" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">hardly any visited</text><text x="97" y="190" font-size="15" fill="#facc15" text-anchor="middle">6 with water</text><text x="97" y="211" font-size="15" fill="#facc15" text-anchor="middle">24 dry</text><text x="292" y="190" font-size="15" fill="#fb8b8b" text-anchor="middle">4 known: a ceiling fell</text><text x="292" y="211" font-size="15" fill="#fb8b8b" text-anchor="middle">and the others?</text></svg>
```

And the uncertainty is larger still. One in a hundred has a Wilson range from 0.2% to 5.5%. That gives between 2 and 53 silent leaks, and a recall between 10% and 77%. The sample did not settle the doubt. It showed how big it is.

Colin Begg and Robert Greenes described the problem for medical tests in 1983: assessing only those whose result was confirmed can distort the rates badly, and correcting it requires an assumption about **how** cases were chosen for confirmation [@begg1983]. It holds for fraud, where only what was flagged is investigated; for hiring, where only the performance of those who got in is known; and for urgent messages, where the missed one appears only if someone complains.

The practical rule: **every system that alerts needs a budget for looking at the silence.** Each month, draw a few cases in which it said nothing. Without that, the recall in the report is an optimistic ceiling.

## A small error in the truth spoils the rare row
The "happened" column is also filled in by someone. Suppose that, on 1% of the dry days, whoever took the notes mistook condensation for a leak. One per cent sounds small. It is 9.9 days, almost as many as the ten true leaks.

The sensor is the same as before. It beeps on those false days with the same chance as on other dry days, 2.4%. Measured recall becomes $(6 + 0.24)/(10 + 9.9) = 31\%$. The report says the sensor is half as good as it was, and what got worse was the pen.

::: teorema A wrong label weighs according to rarity
Let $\pi$ be the frequency of the case, $s$ the recall and $f$ the false alarm rate. If a fraction $e$ of the negatives is recorded as positive, unrelated to the alert, the measured recall is
$$ \frac{\pi s + (1-\pi) e f}{\pi + (1-\pi) e} $$
:::
::: demonstracao
Among the cases recorded as positive there are two groups: the true ones, in proportion $\pi$, alerted with chance $s$; and the swapped ones, in proportion $(1-\pi)e$, alerted with chance $f$. Measured recall is the alerted share of that total.
:::

It is an average of $s$ and $f$, and the weight of $f$ grows when $\pi$ is small. That is why the same careless note is harmless in a balanced problem and devastating in a rare case. Before blaming the sensor, reread **all** the positives: they are few, and they are the ones that decide.

## A city pays for the alarm without an owner
In Chicago, sensors on lamp posts warn the police when they hear what sounds like a gunshot. The city's oversight office examined 50,176 alerts confirmed by the company, from January 2020 to May 2021. In 9.1% of them, the police response found evidence of a gun-related crime [@oig2021, p. 3].

Read it with this lesson's care. **The denominator:** 16.6% of the alerts had no outcome recorded. Counting only those recorded, it is 10.9% [@oig2021, p. 14]. **The truth:** "found no evidence" is not the same as "there was no shot"; someone may have fired and left. The 9.1% is the **confirmed** share, and the real precision lies somewhere above it. **The empty box:** the report has no way of saying how many shots the system did not hear.

And who pays? The office read 72 records of stops connected with the subject. In 10, officers cited the frequency of alerts in the area as one of the reasons for the stop or for how they acted, rather than a specific alert [@oig2021, p. 19]. An isolated false alarm costs a journey. Added up and unchecked, the alarms become **a feature of the neighbourhood**, and those who live there carry the cost. The records are few, chosen by keyword, and the report does not generalise from them. Even so, they show a path that no matrix records: the error that feeds the next decision.

## A city moves the cut-off in the open
London's firefighters had Edmilson's problem on a larger scale. From April 2022 to March 2023, they went to 47,000 false alarms. Of the calls from automatic alarms, 98% were false on arrival, and about half of one per cent ended up recorded as a fire [@lfb2024doc, p. 3 of the file]. The cost was not only time: between April 2022 and October 2023, their vehicles were involved in 127 collisions on the way to these calls [@lfb2024doc, p. 5 of the file].

Since 29 October 2024, during the day, they no longer go to automatic alarms in most commercial buildings unless a person calls to confirm [@lfb2024]. It is a change of cut-off: a second signal is required.

What makes the case useful is the manner:

- **The cut-off is not the same for everyone.** Homes, schools, hospitals and care homes are still always attended, and at night every building is [@lfb2024]. Where the loss falls on people who are asleep or cannot get out, more false alarms are accepted.
- **There was a consultation.** There were 261 responses. Half said they had no concerns, and almost a third said they had [@lfb2024doc, p. 4 of the file].
- **The objection was written down.** Someone in the brigade replied that, at most of the alarms they attend, the staff in the building cannot deal with the situation on their own. The official answer was that training is the duty of whoever runs the building [@lfb2024doc, p. 39 of the file].

Both sentences may be true. The cost changed hands: it left the firefighter and went to the reception desk. Whoever approved it said so in public, with a number, exemptions and someone responsible. **It does not remove a possible injustice. It allows it to be discussed.** The document was written by those proposing the change, and in this search we did not find an independent assessment of the result.

## Three matrices that mislead with no error in the sums
- **The average of different groups.** One cut-off, two buildings: in the new one, almost every alert is false; in the old one, many leaks get through. The combined matrix looks reasonable, and neither building is well served. Make one per group. What to do when the groups are groups of people is in [aula:justica].
- **The class that vanishes.** With five categories, the matrix has 25 boxes. The average over all cases is dominated by the common category; the average by category gives the rare one the same weight. Opitz shows that the very name "macro F1" covers different formulas, and that one team has already been harmed by using the other one [@opitz2024, p. 9]. Write the formula. Better still: show the matrix, and read the boxes off the diagonal, which tell you **which** category is taken for which.
- **The set balanced on purpose.** For training, someone built it half leak and half dry. On it, the sensor's precision would be $0.6/(0.6 + 0.024) = 96\%$. In the building, it is 20%. A balanced set serves to estimate recall. Precision has to return to the proportions of real use, through the formula in "Watch it run".

# agora
## Exercises, from the table to the proof
::: exercicio 1. Per cent of what?
A filter read 5,000 messages. 200 were scams. It flagged 260 messages, and 150 were scams. (a) Build the matrix. (b) Work out recall, precision, false alarm rate and the false share of the alerts. (c) Write one sentence for the people who handle the queue and another for the people who receive messages.
:::
::: solucao
(a) $TP = 150$, $FN = 50$, $FP = 110$, $TN = 4{,}690$. (b) Recall $150/200 = 75\%$; precision $150/260 = 58\%$; false alarm rate $110/4{,}800 = 2.3\%$; false share of the alerts $110/260 = 42\%$. (c) For the queue: "of every ten messages you open, about four are not scams". For those who receive messages: "one in four scams still reaches you; stay wary". The 2.3% rate appears in neither, because it answers nobody's question there.
:::

::: exercicio 2. The supplier's promise
The contract promises "90% recall". In the first quarter, the system found 11 of 14 cases, 79%. (a) Was the promise broken? (b) And if it had found 110 of 140? (c) What would you write in the contract instead of that sentence?
:::
::: solucao
(a) Wilson's range for 11 in 14 runs from about 52% to 92%. It contains 90%: the data do not prove the breach, nor do they rule it out. (b) For 110 in 140, it runs from 71% to 85%. It sits wholly below 90%. (c) Something that can be verified: "each half-year, cases are drawn until 100 true ones are gathered; if the upper limit of the 95% range is below 90%, the penalty applies". And whoever draws the sample cannot be whoever sells.
:::

::: exercicio 3. The cut-off each one wants
In the building from "Line by line", the insurer offers to pay for the caretaker's nights if the cut-off moves to 2. (a) How much does it save in a thousand days, compared with cut-off 3? (b) How much does it pay for the nights? (c) Is the deal in its interest? And in the building's?
:::
::: solucao
(a) Misses fall from 4 to 2, and it saves £1,200 twice, or £2,400. (b) There are 90 wasted visits at £50: £4,500. (c) For the insurer, no: it spends £4,500 to save £2,400. It could offer up to £2,400. The building would see its £30 per visit go from £720 to £2,700. The neighbour would save £1,600. Adding it all up, cut-off 2 costs £1,280 more than 3. No redistribution makes a cut-off that worsens the total advantageous for everyone.
:::

::: exercicio 4. Proof: two numbers do not fix precision without the third
Show that, for any recall $s$ and false alarm rate $f$, both between 0 and 1 with the ends excluded, precision can take **any** value between 0 and 1, depending on the frequency $\pi$.
:::
::: solucao
Write precision as a ratio of correct to false alerts: $\frac{q}{1-q} = \frac{\pi}{1-\pi}\cdot\frac{s}{f}$. Fix a target $q$ between 0 and 1. As $s/f$ is positive, the equation asks for $\frac{\pi}{1-\pi} = \frac{q}{1-q}\cdot\frac{f}{s}$, a positive number. The function $\pi/(1-\pi)$ grows from 0 to infinity as $\pi$ goes from 0 to 1, and so exactly one $\pi$ will do. Consequence: a leaflet with recall and false alarm rate, and without the frequency in your own case, says **nothing** about how many alerts will be true.
:::

::: exercicio 5. When silence is cheap to check
You can visit 60 quiet days drawn at random. You find no leak. (a) What is the upper limit, by Wilson? (b) What does it say about recall, with 6 leaks found and 970 quiet days? (c) Your conclusion for the meeting, in one sentence.
:::
::: solucao
(a) $3.84/(60 + 3.84) = 6\%$. (b) Up to $0.06 \times 970 \approx 58$ silent leaks would be compatible, and recall could be as low as $6/64 = 9\%$. (c) "We checked 60 days and found nothing, which is a good sign; it is too little to claim that the sensor catches almost everything, and with 300 visits we could say much more." The sum uses only the draw; the 4 ceilings that fell already guarantee that the number is not zero.
:::

## A qualifying case
::: exercicio Three proposals for the same queue
A delivery cooperative uses a "suspicious address" alert, which holds the parcel until someone phones. One month's data, 20,000 parcels:

- 400 alerts; 60 were truly wrong addresses;
- 25 parcels with no alert came back because of a wrong address;
- a parcel held for nothing is one day late; one that comes back costs £45 and three days;
- each call takes 6 minutes, and two people make them all;
- a third of the alerts come from a neighbourhood with streets that have no signs, where 8% of the deliveries go;
- proposal A raises the cut-off: 150 alerts, 40 correct. Proposal B lowers it: 1,100 alerts, 75 correct. Proposal C keeps the cut-off and sends an automatic message before the call;
- the director wants "the highest F1".

Write the recommendation on one page. Say what the data do not allow you to claim.
:::
::: solucao
**The sums.** Today: 60 correct, 340 false, 25 missed; recall of $60/85 = 71\%$, with a range from 60% to 79%; precision of 15%; $F1 = 0.25$. In A: 110 false, 45 missed, $F1 = 0.34$. In B: 1,025 false, 10 missed, $F1 = 0.13$. F1 chooses A.

**What F1 hides.** Compare today with A. Each extra return that today's cut-off avoids costs $230/20 = 11.5$ late parcels and more than an hour of calls. A return costs £45 and three days. By that sum, A is better, and F1 got it right for a reason it does not know. If a return cost £300, it would choose A all the same, and could be wrong. In B, there are 70 more hours of calls to avoid 15 returns, or £675: hard to defend.

**What is still unknown.** The 25 missed are the ones that **came back**. A parcel handed to the wrong neighbour and never returned does not appear. A random check of deliveries without an alert would say how many there are. Did the counts for A and B come from the same parcels or from another month? If from another, the comparison mixes the two things.

**The neighbourhood.** A third of the alerts in 8% of the deliveries gives an alert rate more than four times the average. There may be more real errors there, or the system may treat "street without a sign" as suspicious. A matrix for that neighbourhood alone answers it. If precision there is lower, its residents wait longer because of a defect in the city's records.

**Defensible recommendation:** A, with a monthly random check of deliveries without an alert, to find out what was lost. Another, also defensible: C for a month, with today's cut-off, because the message makes a false alarm cheaper and that changes the sum; measure how many people reply in each neighbourhood.

**To the director.** "F1 points to proposal A, and acts as if a missed parcel were worth about five false alarms. How much is it worth to us? With your answer, the sum chooses, and it stays valid if the price of a return changes."

**Criteria, from 0 to 10.** Builds the three matrices without error (2). Gives the range for recall (1). Translates F1 into a price, or says that it hides one (2). Sees that the known misses are only the ones that came back (2). Opens up the neighbourhood's matrix and says who waits (2). Answers the director with a question she can answer (1).
:::

## A study that fits in one semester
**Question.** Does the same matrix lead to different decisions depending on the sentence used for "false alarm"?

**Method.** Randomly assign 120 people to three groups. All see the same sensor. The first group reads "2.4% false alarms"; the second, "8 in every 10 alerts are false"; the third, the matrix with its four counts. Ask whether they would install the sensor and how many wasted visits they expect in a thousand days. Register the questions before you begin.

**Threat to validity.** Imagining a sensor is not climbing the stairs. Repeat it with a group that handles alerts at work. And 40 people per group can only reveal large differences: work out beforehand the smallest one you would be able to see.

# lembrar
## What is firm and what is not
| statement | strength | why |
|---|---|---|
| raising the cut-off never reduces the misses | proved | the alerts at the high cut-off are contained in those at the low one |
| the naive formula fails with few cases | proved | the exact sum is in this lesson |
| every single score has a price built in | proved for F1 and cost | the two inequalities have the same form |
| many false alarms make people ignore the true one | it depends | seen with students in a laboratory; not seen in air traffic controllers |
| without looking at the silence, recall misleads | high | described since 1983; the size changes in each case |

## Three open questions
::: aberto When do false alarms teach people to ignore?
Bliss and Wickens reached opposite answers in different situations. This lesson's hypothesis is that being able to check by other means matters. **How to investigate:** in one service, give half of the people, chosen at random, a quick way of checking, and compare the responses to true alerts. **Threat:** true alerts are rare, and the study may end with a dozen.
:::
::: aberto How do you add up harms to different people?
Money adds a ceiling to a bad night's sleep and gives a number. The sum accepts that one person always loses, provided another gains more. In this search we did not find an accepted rule for choosing the threshold when those who pay and those who decide are different. **How to investigate:** compare thresholds chosen by a group that includes everyone affected with those chosen only by the operators. **Threat:** the people who agree to take part tend to be those who already had a voice.
:::
::: aberto How many silences should be checked each month?
Checking the silence costs money, and the information fades with time. **How to investigate:** simulate, with your own rates, how much the range for recall shrinks per visit. **Threat:** the sum assumes a random draw, and a visit arranged with whoever is at home is not a random draw.
:::

## What would make this lesson change its advice
- Evidence that trained groups read precision and recall without confusing the denominators. Sentences with whole counts would no longer be so necessary.
- An independent assessment in London showing more harm in commercial buildings after the change. The example would remain good on transparency and poor on results, and both teach.

## For Monday
1. Take an alert that you receive. Write its four counts. If one is missing, find out which.
2. Put the range next to each rate, and the number underneath the division next to the range.
3. List who pays for each error. Mark those who are not in the room.
4. Find out who can move the cut-off, and whether they have to tell anyone.
5. Ask when someone last looked at a case in which the system stayed quiet.
6. Replace "2% false alarms" with "of every ten alerts, so many are false".

When not to use it: if each case is unique and the harm cannot be repaired, the matrix describes the past and does not authorise the next decision. There, the conversation is about not automating. The readiness list for a whole workflow is in [aula:projeto12].
