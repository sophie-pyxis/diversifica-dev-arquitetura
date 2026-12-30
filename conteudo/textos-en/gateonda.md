# ideia
## The budget says how much; the criterion says whether you know enough yet
In the first pass, the question was whether the sum fitted. There were 400 failures left, the wave needed 500, and it waited. One question is still missing, and it goes with that one: **where did the 500 come from, and how far can you trust it?** The error budget, explained in [aula:slo], says how much failure was agreed with the people who use the service. It does not say whether what was measured up to yesterday is enough to forecast next week. That second job belongs to the go-ahead criterion.

Three things tend to turn up in the meeting under the same name. Pulling them apart saves half the arguments.

| Object | Question it answers | When it is consulted | Example from the migration |
|---|---|---|---|
| Budget | How much harm do we accept in the period? | Before everything else, calmly | 700 failures a month |
| Go-ahead criterion | Does what we know allow us to raise the exposure? | At the agreed hour, at the end of the wave | The forecast for the next wave, in the reasonable worst case, fits in what is left |
| Stopping rule | Is there a sign of harm that cannot wait for the agreed hour? | All the time, during the wave | The new system fails far more than the old one, or a payment has gone out twice |

::: definicao Go-ahead criterion, in this lesson
A go-ahead criterion is a rule written before the wave, with five parts: the **measure** and the population it is taken in; the **limit**; the **hour**, or the number of requests, at which you look; what to do when the measure **does not exist or is not conclusive**; and **who** decides, including who may grant an exception. If one of the five is missing, the rule can still be bent on the day without anyone noticing.
:::

The definition is this lesson's own. The third part, the hour, is the one most often missing from the documents teams write, and a good share of this lesson shows what happens without it. The fourth is what the first pass called "I don't know has the same effect as no".

## Five neighbours the room mixes up
The go-ahead criterion lives among similar terms. The mix-up is costly when someone brings one of them to the meeting in place of another.

- **The service target** covers every request, all year, with or without a migration. The criterion looks at the group that changed. A service within its target can contain a group that is suffering.
- **The customer contract** says what happens to the money when the promise fails. Anyone who waits for the contract to be broken before stopping the wave is using the penalty notice as a brake. The difference between the acronyms is in [aula:slxkpi].
- **The project's acceptance criterion** asks whether the delivery does what was requested. It is answered once, with tests. The go-ahead one is answered at every wave, with real people.
- **The progress indicator** counts how many accounts have moved. It goes up in every wave, including the ones that should have stopped. See [aula:medirmig].
- **The schedule milestone** is a date. A date says when the meeting takes place, and never what it should decide. [aula:marcos] deals with that.

The test for telling them apart is short. Ask the document: "what result would make you say no?" The go-ahead criterion answers with a number. The other five answer something else.

## Two histories that met
**The first is the history of running services.** The chapter in Google's reliability book that presents the error budget starts from a conflict: those who develop are judged on speed, those who operate are judged on stability, and the balance between them ends up depending on each side's skill at negotiation. The proposed way out was a measure agreed by both and taken by a neutral third party, the monitoring system. While there is budget, releases go out [@roth2016]. Notice what they wanted to take out of the room: politics. The number was invented so that the decision would be the same whoever sat in the chair.

**The second is the statistics of people who cannot wait for the end.** In 1945 Abraham Wald published the test that decides, at each new observation, whether it is time to stop [@wald1945]. Medicine had the same problem with a different weight: a clinical trial takes in patients gradually, and carrying on with a worse treatment out of respect for the plan is unacceptable. In 1969 Armitage, McPherson and Rowe showed with numbers that repeating an ordinary test while the data arrive raises the chance of a false alarm [@armitage1969]. In 1977 Stuart Pocock proposed looking at an agreed number of moments, with the ruler adjusted for it, because a fixed size was not ethically justified and a test after every patient was almost always impracticable [@pocock1977]. Peter O'Brien and Thomas Fleming offered another way of sharing out the looks two years later [@obrien1979].

The two histories crossed when internet companies began to release versions in stages. Netflix reports that teams were repeating a test made for single use, several times per experiment, in an attempt to find defects early. That habit is what led the company to invest in sequential tests [@lindon2022, p. 2]. A bank's migration in waves is a close relative: growing groups, data that arrive gradually and someone in a hurry.

## Writing it first protects against a known opponent: ourselves, on Friday
Why not choose what is best in each meeting, with all the day's information? It sounds smarter than obeying an old sheet of paper. Economics has a surprising answer. In 1977 Finn Kydland and Edward Prescott showed that choosing the best action at each moment can lead to a worse result than following a rule, even with the right aims and the right forecast, because other people act on what they expect you to do [@kydland1977].

Translate that to the migration. If the technical team knows that the reserve always goes up when things get tight, finding the defect stops being urgent. If the board knows that the deadline always gives way, it promises dates without asking. Each concession is reasonable on its own. Taken together, they teach everyone that the criterion is decoration. That reading is this lesson's: the paper is about economic policy.

Organisational psychology describes the other side of the problem, the difficulty of stopping something in which you have already invested. Mark Keil, Joan Mann and Arun Rai asked systems audit and control professionals about projects that had persisted in a bad course and projects that had not. They estimated that 30% to 40% of systems projects show some degree of that persistence, with worse results in performance, schedule and cost [@keil2000]. These are the perceptions of people who audited, gathered after the fact, and the proportion is good as an order of magnitude. In Brazil, Nelson Monteiro repeated an experiment on the subject at the Federal University of Minas Gerais, to compare with Singapore, the Netherlands and Finland. The effect of money already spent on the perception of risk did not seem to depend on the culture of those countries [@monteiro2014]. Persistence itself belongs to [aula:matar]; here one consequence matters. **The meeting about the third wave takes place when the money already spent is at its highest.** It is the worst time to invent the limit.

## What stays in the neighbouring lessons
Who goes into each wave, and why, is chosen in [aula:coorte]. The mechanism that diverts a share of the requests is in [aula:canario]. The way back, with the data the new system has written, is in [aula:corte]. Comparing without affecting anyone, including the sum for how many clean comparisons are enough, is in [aula:sombra]. Checking the balances belongs to [aula:reconciliar]. The days on which no wave goes up, even with everything green, are in [aula:diascriticos]. This lesson looks after the gap between measuring and deciding.

# imagine
## You can see the bottle; you have to estimate the error rate
**Where the trail gets it right.** The sum is done at the start, the reserve for the way back does not count for the climb, and each stretch has a forecast cost. Anyone who disagrees has to disagree with the number, and not with the group's mood.

**Where it misleads.** The bottle is transparent: the guide can see how much is left, and the stretch on the map has a known length. In the migration, the "length" of the next stretch was estimated from a short piece already walked. If the first hundred metres were in the shade, the forecast for the rest comes out optimistic. An experienced guide does not say "we need two more cups". She says "between one and a half and three, and I am planning for three".

**What it hides.** On the trail, the people who drink the water are the ones who decide to climb. In the migration, the people who decide are in a room, and the ones who cannot pay the rent are somewhere else. The comparison makes the risk look shared, and it is not. That is why the criterion needs a line saying **who suffers** each failure spent, and someone in the meeting who knows those people. In the first pass, that person was Rosa.

# preveja
## The forecast of 500 is a number between 314 and 686
The meeting's sheet says "5 more failures in every 10 thousand". Whoever reads it predicts 500 for the 50% wave and argues about whether 500 fits in 400. Before that, look at how much was known when that 5 was measured.

Suppose the old system fails on 2 in every 10 thousand requests and the new one on 7, and that the 5% wave gave 100 thousand requests to each side of the comparison. These numbers are invented, like those on the sheet. The expected counts are 70 failures in the new system and 20 in the old. Counts like these swing even when nothing changes: an expected count of 70 varies, most of the time, by about 8 either way, which is the square root of 70. The uncertainty of the **difference** combines both:

$$ 50 \pm 1.96\sqrt{70+20} = 50 \pm 18.6 $$

The true difference could be anywhere from 31 to 69 failures in 100 thousand requests. Carried over to 1 million requests, the forecast for the 50% wave runs from **314 to 686**. The limit of 400 is inside the range. With what the first wave taught, the honest answer would be "we do not know whether it fits".

The 25% wave changed that. With 500 thousand requests on each side, the expected failures are 350 and 100, and the range shrinks to between 208 and 292. In the 50% wave, that becomes **417 to 583**. Now even the optimistic end is over 400. The decision to wait, which in the first pass seemed to come from a multiplication, only became firm after the second wave.

```svg alt="Two horizontal bars. After the 5% wave the forecast runs from 314 to 686 and crosses the line of 400 left. After the 25% wave it runs from 417 to 583, all to the right of the line" legenda="The forecast is the same 500 in both. Only the second bar allows a firm answer: even its good end is over the 400 that are left."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Forecast for the 50% wave</text><text x="200" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">extra failures</text><path d="M172.0 62V202" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="180.0" y="78" font-size="15" text-anchor="start" fill="#facc15">400 left</text><text x="388" y="102" font-size="15" text-anchor="end" fill="#6aaeff">after the 5% wave</text><rect x="115.2" y="112" width="245.6" height="20" rx="6" fill="#6aaeff" opacity=".85"/><circle cx="238.0" cy="122" r="6" fill="#fff" stroke="#14181d" stroke-width="2"/><text x="115.2" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">314</text><text x="360.8" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">686</text><text x="388" y="170" font-size="15" text-anchor="end" fill="#f472b6">after the 25% wave</text><rect x="183.2" y="180" width="109.6" height="20" rx="6" fill="#f472b6" opacity=".85"/><circle cx="238.0" cy="190" r="6" fill="#fff" stroke="#14181d" stroke-width="2"/><text x="183.2" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">417</text><text x="292.8" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">583</text><text x="200" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">White dot: the 500 on the sheet</text></svg>
```

::: limite What the sum assumes
It treats requests as independent and the rate as constant. Real failures come in blocks: a part that is down for ten minutes brings down hundreds of requests at once. When that happens, the real range is wider than the calculated one. The "Break it on purpose" section returns to this.
:::

## "Forty per cent fits" looks prudent and is worth a coin toss
One of the ways out in the first pass was a 40% wave, with 400 failures forecast for a balance of 400. It follows the rule to the letter. The forecast of 400 is the **centre** of the range. If the estimate is not skewed, there is about a one in two chance that the spend goes over the balance.

Anyone who uses the top end of the range arrives at a different size. With 5.83 more failures per 10 thousand, 400 fits in 686 thousand requests, or 34% of the wave's traffic. The difference between 40% and 34% looks small. It is the difference between a gamble and a margin.

The rule that follows is short: **compare the balance with the bad end of the range, and not with the middle.** It has a good side effect. When the team measures little, the range is wide, the bad end is high and the wave allowed is small. Measuring better starts to buy speed.

## The hunch that looking more often can only help
Almost everyone predicts that watching the dashboard every hour is safer than looking once at the end. For **stopping**, there is some truth in it. For **going ahead**, the intuition turns upside down. If the rule is "go ahead when the dashboard turns green", every look is another chance for luck to paint a bad system green. The next section measures how large that is, and the result tends to alarm people.

Research suggests that the habit is common. Ramesh Johari and colleagues worked with a commercial platform for experiments and describe the usual practice: people follow the result and stop when it pleases them, because waiting is expensive. According to them, that behaviour can entirely destroy confidence in the result [@johari2022, p. 2-3].

## The other hunch: failures are spread evenly
Seven hundred failures a month sounds like seven hundred separate pieces of bad luck. They seldom are. If the defect shows only in old joint accounts, the failures repeat in the same people, who try three times and fail three times. Two waves with the same total may have hit 700 people once or 100 people seven times. The budget is the same. The second wave lost the trust of a hundred customers.

So the criterion should carry two numbers: failures, and **people with two failures or more**. The logic is that of the percentile, in [aula:percentil]: the average hides whoever is in the tail.

# rodar
## Stopping and going ahead are two questions, with opposite errors
Denise's meeting took a **go-ahead** decision. During the wave, the people on call take another one, whether to **stop**. Both look at the same numbers, and the expensive error in one is the cheap error in the other.

| | False alarm | False silence |
|---|---|---|
| When stopping | The system was fine and the wave was interrupted. It costs an afternoon | The system was bad and nobody stopped. It costs people their service |
| When going ahead | The system was fine and the wave waited. It costs a week of running both | The system was bad and the wave went up. It costs two or four times as many people affected |

The practical consequence is that one ruler does not serve both. When stopping, it is worth accepting more false alarms. When going ahead, the burden of proof changes sides: **it is the new system that has to show it is within the limit.** Not having found a difference is not the same as having shown that it is small. Anyone who confuses the two goes ahead on the silence of a short measurement.

Uber describes a scheme with this separation. The stages run from 1% to 5%, 20%, 50% and 100%. One algorithm watches the indicators all the time and warns when they get worse, and another decides when there is enough data to go up. The control group is the same size as the new group in each intermediate stage, so that mixing stages of different sizes does not distort the comparison [@zhao2018, p. 3-4]. Keep that detail. In the 5% wave, the new system is compared with 5% of the old one, over the same period, and not with the whole 95% or with last week. Google's workbook explains why: time is one of the largest sources of change in the metrics, and comparing before with after puts a working day beside a weekend [@canario2018].

## Waiting for green: one chance in a thousand becomes one in three
Now for the sum I promised. The new system has a defect: it fails on 7 in every 10 thousand, against 2 for the old one. The criterion accepts at most 2 more failures per 10 thousand. The defect has 5. The right answer is "do not go ahead".

There are 4 thousand requests an hour on each side, for 24 hours. One team looks once, at the agreed hour. The other leaves the dashboard open and goes ahead as soon as it turns green. The program repeats the situation a thousand times.

```python rodar
from random import Random

HOUR = 4000  # requests an hour on each side
NEW, OLD = 7e-4, 2e-4
LIMIT = 2e-4  # accepted excess


def wave(luck, hours):
    new = old = 0
    went_green = False
    for h in range(1, hours + 1):
        new += luck.binomialvariate(HOUR, NEW)
        old += luck.binomialvariate(HOUR, OLD)
        excess = (new - old) / (h * HOUR)
        green = excess <= LIMIT
        went_green = went_green or green
    return went_green, green


def repeat(times, hours):
    luck = Random(7)
    r = [wave(luck, hours) for _ in range(times)]
    return [sum(c) / times for c in zip(*r)]


some, final = repeat(1000, 24)
print(f"green at some point in the 24 hours: {some:.0%}")
print(f"green at the agreed hour, the 24th: {final:.1%}")
```

The team with the agreed hour is hardly ever wrong. The team with the open dashboard approves the defective system about a third of the time. The system is the same, and so are the requests. The difference lies in **who chose the hour to look**: the calendar or the result.

The damage is concentrated at the start. In the first hour fewer than 3 failures are expected in the new system, and a lucky draw is enough to paint the dashboard green. In a larger simulation, with 200 thousand repetitions, the first hour alone accounts for 21 of the 34 percentage points. If the team may look only from the sixth hour onwards, wrongful approval falls to 8%. From the twelfth, to 2%. The minimum number of requests, which the first pass asked for in the conditions of validity, is the cheapest defence there is against this mistake.

## Watching in order to stop: the chance of a false alarm rises too
On the other side is the team that tests every hour whether the new system is worse than the old, with the usual ruler: a 5% chance of accusing an innocent system. That promise holds for **one** test. Repeated, it falls apart.

```python rodar
from math import sqrt
from random import Random


def accuses(luck, looks, cut):
    total = 0
    for k in range(1, looks + 1):
        total += luck.gauss(0, 1)
        if abs(total) / sqrt(k) > cut:
            return True
    return False


def rate(looks, cut, times=4000):
    luck = Random(11)
    n = sum(accuses(luck, looks, cut) for _ in range(times))
    return n / times


for looks in (1, 5, 20):
    print(looks, "looks, cut-off 1.96:", f"{rate(looks, 1.96):.0%}")
print("5 looks, cut-off 2.413:", f"{rate(5, 2.413):.0%}")
```

With twenty looks, a system identical to the old one is accused one time in four. The exact values, which I worked out by numerical integration for a measure with a normal distribution, are in the figure. This is the phenomenon that Armitage and colleagues described in 1969 [@armitage1969].

```svg alt="Bars rising from 5% with one look to 8%, 14%, 19%, 25%, 32% and 37% with 100 looks, against a dashed line at 5%" legenda="Chance of accusing a system identical to the old one, with the usual two-sided 5% test repeated at equal intervals. Calculated for this lesson."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">False alarms, by number of looks</text><path d="M30 208.0H388" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><text x="34" y="64" font-size="15" text-anchor="start" fill="#34d399">promised: 5%</text><path d="M140 59H162" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><rect x="38" y="208.0" width="34" height="22.0" rx="4" fill="#fb8b8b"/><text x="55" y="202.0" font-size="15" text-anchor="middle" fill="#e6edf3">5%</text><text x="55" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><rect x="89" y="193.5" width="34" height="36.5" rx="4" fill="#fb8b8b"/><text x="106" y="187.5" font-size="15" text-anchor="middle" fill="#e6edf3">8%</text><text x="106" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><rect x="140" y="167.5" width="34" height="62.5" rx="4" fill="#fb8b8b"/><text x="157" y="161.5" font-size="15" text-anchor="middle" fill="#e6edf3">14%</text><text x="157" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><rect x="191" y="145.1" width="34" height="84.9" rx="4" fill="#fb8b8b"/><text x="208" y="139.1" font-size="15" text-anchor="middle" fill="#e6edf3">19%</text><text x="208" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><rect x="242" y="120.9" width="34" height="109.1" rx="4" fill="#fb8b8b"/><text x="259" y="114.9" font-size="15" text-anchor="middle" fill="#e6edf3">25%</text><text x="259" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><rect x="293" y="89.2" width="34" height="140.8" rx="4" fill="#fb8b8b"/><text x="310" y="83.2" font-size="15" text-anchor="middle" fill="#e6edf3">32%</text><text x="310" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">50</text><rect x="344" y="65.4" width="34" height="164.6" rx="4" fill="#fb8b8b"/><text x="361" y="59.4" font-size="15" text-anchor="middle" fill="#e6edf3">37%</text><text x="361" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">times the same test was run</text></svg>
```

A false alarm looks like an error on the safe side. By the third false one, though, the team stops believing the fourth. Netflix's paper defends the guarantee for that reason: too many alarms call for human intervention, slow down delivery and make the test unreliable [@lindon2022, p. 2].

## Three ways of paying for the looks
There is a fair price for looking more than once. It can be paid in three ways.

**Agree the number of looks and raise the ruler.** With five planned looks, asking for a difference of 2.41 deviations, instead of 1.96, restores the original 5%. This is the design associated with Pocock. The program above confirms it in its last line.

**Agree the number of looks and raise the ruler only at the start.** The design associated with O'Brien and Fleming demands a great deal in the first looks and almost nothing extra in the last. The table shows both, worked out for this lesson for five equal looks and 5% overall.

| Look | Constant ruler (Pocock) | Falling ruler (O'Brien and Fleming) |
|---|---|---|
| 1st | 2.41 | 4.56 |
| 2nd | 2.41 | 3.23 |
| 3rd | 2.41 | 2.63 |
| 4th | 2.41 | 2.28 |
| 5th | 2.41 | 2.04 |

The second column has a neat practical meaning: at the start, only a disaster stops the wave; at the end, the decision is practically that of the single test. For the people on call in a migration, it matches reality. In the first hour, nobody should interrupt anything over a modest difference, and everybody should interrupt over a huge one.

**Agree no number at all and use a measure that can stand being looked at all the time.** This is the sequential test proper, and it fits inside a bet.

## Each failure is a coin, and the test is a bet against innocence
Suppose the same number of requests on each side. If both systems fail equally, each new failure is as likely to fall on one side as on the other, like a fair coin. If the new one fails 7 times for every 2 of the old, the coin is loaded: it lands on the new system 7 times out of 9.

Open an account with 1 pound and bet that the coin is loaded. At each failure in the **new** system, the balance is multiplied by $2 \times 7/9 \approx 1.56$. At each failure in the **old** one, by $2 \times 2/9 \approx 0.44$. If the coin is fair, the game is fair: on average the balance does not grow, because $\tfrac12 \times 1.56 + \tfrac12 \times 0.44 = 1$. Getting rich in a fair game is rare. If the balance has reached 20, either something has happened that occurs one time in twenty at most, or the coin is not fair. Aaditya Ramdas and colleagues organise a whole branch of statistics around this image of the gambler against the hypothesis [@ramdas2023, p. 1-3].

::: teorema In a fair game, looking all the time gives no advantage (finite case of Ville's inequality)
Let $M_0 = 1$ and $M_n \ge 0$ be the balance after $n$ fair bets, that is, with $E[M_{n+1} \mid \text{past}] = M_n$. For every $\alpha$ between 0 and 1 and every $n$, the chance that the balance reaches $1/\alpha$ at **some** moment up to $n$ is at most $\alpha$.
:::

::: demonstracao
Agree to stop betting the first time the balance reaches $1/\alpha$, and call that moment $\tau$, or $n$ if it is never reached. The game with this agreement is still fair, because the decision to stop uses only what has already been seen: until you stop, the next bet has a mean equal to the current balance, and after you stop the balance stays as it is. Repeating the argument step by step, $E[M_\tau] = M_0 = 1$.

Split the cases. If the balance reached $1/\alpha$, then $M_\tau \ge 1/\alpha$. If it did not, $M_\tau \ge 0$. So $1 = E[M_\tau] \ge \frac{1}{\alpha} \Pr[\text{reached by } n]$, and the chance is at most $\alpha$. As the limit does not depend on $n$, it still holds however long the wait.
:::

The result is Jean Ville's, from 1939, and is stated in the paper cited [@ramdas2023, p. 6]. The proof was written for this lesson. What it buys is exactly what was missing: **you can look at every failure, stop whenever you like, and the chance of accusing an innocent system is still at most 5%.** No table, no agreed number of looks.

Is there another way, with no fair game inside? Aaditya Ramdas, Johannes Ruf, Martin Larsson and Wouter Koolen showed that there is not, in a precise sense: every method that stays valid at any stopping time, and that cannot be improved, uses such a game inside [@admissivel2022, p. 1]. If a supplier promises a dashboard that can be looked at as often as you like, the right question is: what is the bet?

```python rodar
from random import Random

P1 = 7 / 9  # defect: 7 new failures to 2 old
TARGET = 20  # 1 divided by 5%


def bet(luck, chance_new, failures):
    balance = 1.0
    for n in range(1, failures + 1):
        fell_on_new = luck.random() < chance_new
        balance *= 2 * P1 if fell_on_new else 2 * (1 - P1)
        if balance >= TARGET:
            return n
    return None


def summary(chance_new, failures, times=1000):
    luck = Random(5)
    ends = [bet(luck, chance_new, failures) for _ in range(times)]
    when = [n for n in ends if n is not None]
    return len(when) / times, sum(when) / len(when)


alarms, _ = summary(1 / 2, 100)
found, mean = summary(P1, 400)
print(f"identical systems that set off the alarm: {alarms:.1%}")
print(f"defects found: {found:.0%}")
print(f"failures until the alarm, on average: {mean:.0f}")
```

The identical systems set off the alarm less than 5% of the time, even with a hundred looks each. The defect was found every time, at around 20 failures counting both sides. A sum on paper gives a similar value: the logarithm of 20 divided by the average gain in the logarithm of the balance per failure, $3.00 / 0.163 \approx 18$. The simulated average is slightly higher because the balance usually jumps past the target instead of landing on it.

## How much of the reserve the sequential test gives back
Translate that into budget. Twenty failures, in the proportion of 7 to 2, are about 16 in the new system and 4 in the old. The excess caused by the migration up to the alarm was about **11 failures**. The 5% wave, run to the end as planned, would spend 50. In the 39 left over there are 39 people who managed to pay.

Netflix published a case on a larger scale. A version that delayed the start of videos was detected in about 65 seconds of canary, with the ruler at 1% [@lindon2022, p. 7]. Their traffic is not that of a medium-sized bank. The shape of the argument holds at any size, though: watching with a guarantee shortens the exposure when the defect is large and does not rush anyone when it is small.

::: limite What the coin does not see
The bet above looks for a defect of a chosen size, 7 to 2. A smaller defect takes longer, and one that generates no recorded failure, such as a value rounded wrongly, never appears. It also assumes equal and simultaneous traffic on both sides. If the new system receives more of the difficult requests, the coin is crooked from birth. There are versions that do not require you to choose the size of the defect, with ranges of uncertainty valid for all the looks at once. The price is a wider range than the usual one [@howard2021, p. 2].
:::

## The 25% wave, run again with both rules
Go back to the case from the first pass and see what changes when both rules are on the sheet. The story is fictional.

**Monday, 9am.** The 25% wave starts. The sheet says: stop by sequential test with a balance of 100, watched all the time; go-ahead decided on Tuesday of the following week, at 10am. Caio asks to look at the excess at the end of the day. "You can look in order to stop," Denise answers. "To go ahead, only on Tuesday."

**Monday, 10am.** The measured excess is zero. Caio proposes bringing the meeting forward. The sheet answers for Denise: a minimum of 400 thousand requests per side. There are not even 5 thousand yet.

**Monday, 9pm.** The balance of the bet reaches 100. The new system is worse than the old, with less than a 1% chance of a false alarm. Here the sheet makes a choice that many teams forget to write down: the defect is **known** and fits in the reserve. The alarm opens the diagnosis, tells Rosa and Olavo, and does not bring down the wave, because the stopping rule on spend has not been reached. If the defect were new, the wave would go back.

**Tuesday, 10am.** All the numbers are on the table. The range of the excess runs from 4.2 to 5.8 per 10 thousand. In the 50% wave, that is 417 to 583 failures, for a balance of 400. The meeting lasts twelve minutes. There is nothing to argue about in the wave, and there is time left for what matters: who looks for the defect, and until when.

Compare it with the first version, in which the sum was done on the spot, in someone's head, with the director in the room. The decision was the same. What changed was how much it depended on Denise's courage.

## "Sequential" has two meanings
A warning about the name, because it misleads people looking for further reading. "Sequential" does not always mean "over time". At the Federal University of Uberlândia, in Brazil, Jhonatta Assunção applied a sequential likelihood ratio test to find out whether points in a survey network, of the kind that watches over a structure, had moved. There the sequence is one of hypotheses: the method compares "nothing moved" with several alternatives about which points moved, and controls the false alarm among them [@assuncao2024]. It is the problem of looking at many measures, and not that of looking many times. The next section deals with it.

# linhas
## Line 1: the reserve is a share, and someone loses the rest
"The migration's reserve this month: 700 failures." The whole budget belongs to the service and to the people who use it. When the migration takes a slice, other changes go without: the fix the cards team wanted to publish, the test of the new limit, the supplier's surprise. So the reserve has to be approved by those who lose it, and not by those who gain.

Google's material on the budget policy asks for three signatures before it counts: from whoever looks after the product, from whoever develops and from whoever operates. If one of the three will not accept keeping to it, the recommendation is to revise the measure and the target until all of them do [@thurgood2018]. That is the clever detail. A refusal to sign is information about the target, and it arrives before the crisis.

Three ways of dividing it appear in companies, and each one fails in its own way.

- **A fixed slice per month**, as in the lesson. Predictable. It invites people to spend on the last day whatever is left, because the balance vanishes at the turn of the month.
- **A slice for the whole migration**, with a total for the year. It lets you save for the 100% wave. It invites people to leave the worst until last, when there is nowhere left to draw from.
- **Whatever the service has left over.** It looks generous. In a bad month, the migration stops through someone else's fault, and in a good month it gets used to slack it will not always have.

My suggestion is the second with a monthly ceiling, and the choice matters less than its date: before the first wave.

## Lines 2 and 4: the size of the wave decides what it can prove
"Each wave lasts for 2 million requests." "First wave: 5%, which is 100 thousand." A small wave protects people. It also sees little. The two are the same number, seen from two sides.

How many requests does it take to **show** that the new system's excess of failures is below a limit $L$? Suppose the new system is in fact equal to the old one, with rate $p$. We want a 5% chance of approving a system that is at the limit and an 80% chance of approving the good one. The usual sum gives, for each side:

$$ n \approx \frac{(1.645 + 0.842)^2 \times 2p}{L^2} $$

With $p$ equal to 2 in 10 thousand:

| Accepted limit of excess | Requests on each side | Which Banco Alameda wave reaches it |
|---|---|---|
| 4 in 10 thousand | 15 thousand | The 5% one, with room to spare |
| 2 in 10 thousand | 62 thousand | The 5% one |
| 1 in 10 thousand | 247 thousand | The 25% one |
| 0.5 in 10 thousand | 989 thousand | The 50% one, at a stretch |

The limit is squared in the denominator. **Halving the accepted excess quadruples the proof you need.** A 5% wave finds a disaster in minutes and cannot show that the new system is as good as the old one to within 1 in 10 thousand. Anyone who writes that limit for the first wave has written a criterion that will never be met honestly. Either the team will wait for ever or, more likely, it will declare met something it did not measure.

The way out that large companies adopt is to **change the question from wave to wave**. In Microsoft's guide, the first rings, of a few hundred or a few thousand people, look for deteriorations above about 10%, and the last ones, with hundreds of thousands or millions, look for much smaller effects [@xia2019, p. 5-6]. The first wave's criterion should say "no disaster, and the way back works". The second's, "the excess is smaller than this much". Demanding the same sentence of both is unfair to the first and slack with the second.

The other axis is time. In Office, 35% of the rollouts in the internal rings showed a change in some guardrail indicator. In 79% of those, the sign appeared in the first three days; in the others, it emerged only in the seven-day measurement. By the group's calculation, stretching to fourteen would add 3% [@xia2019, p. 8-9]. These are office products, measured by the people who sell them. The shape of the curve, with a lot early and a tail afterwards, is what is worth looking for in your own history. In a bank there is a tail that Office does not have: the month-end close.

## Lines 3 and 5: the rate is an average, and the harm comes in blocks
"The new system fails on 5 more in every 10 thousand requests." Multiplying up for the next wave assumes that this dripping continues. Compare it with another way of failing.

In the 50% wave, the new system receives 1 million requests in, say, a week. That is about 100 a minute. A stumble that brings everything down for **four minutes** spends the 400 failures that were left. Ten minutes spend more than 900, over the reserve for an entire month. The dripping would take more than five days to do what the outage does in four minutes.

So the criterion needs two sums, and not one:

$$ \text{forecast spend} = \underbrace{N\,w\,\delta}_{\text{dripping}} + \underbrace{q \times r_w \times (t_{\text{notice}} + t_{\text{return}})}_{\text{an outage}} $$

$N$ is the total number of requests in the wave, $w$ the share that goes to the new system, $\delta$ the excess of failures per request, $q$ how many outages you allow for, $r_w$ how many requests a minute the new system receives, and the two times are the time to notice and the time to go back. The formula is this lesson's own. It shows where engineering effort pays: **cutting the return time from ten minutes to two is worth more, in this wave, than cutting the defect in half.** And it shows why the fourth criterion in the exercise, the rehearsed way back, is not bureaucracy. Without it, $t_{\text{return}}$ is a guess inside the sum.

The second term asks for an alert that measures the **speed** of the spend, and not the total. With a target of 99.9% over 30 days, a service that fails ten times more than allowed uses up the budget in three days; if everything fails, in 43 minutes [@alertas2018]. The design of those alerts belongs to [aula:slo].

## Line 6: one rule to start, another to stop
"A wave starts only if the forecast fits in what is left." That is a **starting** rule. On its own, it lets the wave run to the end even if reality contradicts the forecast on the second day. The stopping rule completes the pair. A good combination for Banco Alameda, with invented numbers:

1. Start if the bad end of the range, plus a five-minute outage, fits in the balance.
2. Stop at once if the sequential test accuses the new system, if the measured spend passes half the balance before the wave is halfway through, or if **one** double payment appears.
3. Go ahead only at the agreed hour, with every measure taken.

Google's example policy brings a piece that many home-made rules lack: it says what **is still allowed** during the halt. Once the budget for the previous four weeks is exceeded, all changes stop except the most serious fixes and security ones [@politica2018]. Without that line, the first emergency discredits the rule.

## What waiting a little longer is worth
Every wait has a cost: two systems running, a divided team, an old defect that lives on. A mature criterion also says when to **stop measuring** and decide. Decision theory gives a short sum for that.

Call $b$ the chance, after everything that has been seen, that the new system is over the limit. Going ahead when it is bad costs $C_{\text{bad}}$. Waiting when it is good costs $C_{\text{wait}}$. Going ahead is worth it when

$$ b \times C_{\text{bad}} < (1-b) \times C_{\text{wait}} \quad\Longleftrightarrow\quad b < \frac{C_{\text{wait}}}{C_{\text{wait}} + C_{\text{bad}}} $$

If going ahead wrongly costs nine times a week of waiting, go ahead with $b$ below 10%. If it costs forty-nine times, with $b$ below 2%. The 5% wave and the 100% wave have the same cost of waiting and very different costs of error. **The certainty you demand should rise with the wave.** A single confidence limit, copied from one wave to the next, is too demanding at the start and too slack at the end.

The same sum shows when more data do not help. If no possible result from next week would take $b$ to the other side of the limit, measuring for another week is delay dressed up as rigour. Before asking for more time, answer in writing: "what result would make me change my mind?" If there is no answer, the decision has already been taken, and the honest thing is to announce it.

## Requiring all of them asks for no discount; any one alarm does
The exercise in the first pass had four criteria, and an attentive reader may ask: if looking five times inflates the error, does looking at four measures not inflate it too? The answer depends on the question, and the asymmetry is one of the most useful ideas in this lesson.

::: teorema Passing all of them keeps the risk; triggering on any one raises it
Each criterion $i$ has a test that wrongly approves, when measure $i$ is outside its limit, with a chance of at most $\alpha$.

1. If the wave goes ahead only when **all** the tests approve, the chance of going ahead with at least one measure outside its limit is at most $\alpha$, however many criteria there are and whatever the dependence between them.
2. If the wave stops when **any** of $m$ alarms goes off, each with a chance $\alpha$ of a false alarm, the chance of a false alarm can reach $m\alpha$, and equals $1-(1-\alpha)^m$ if they are independent.
:::

::: demonstracao
For the first item, let $j$ be a measure that is outside its limit. Going ahead requires all of them to approve, including test $j$. The event "all approve" is contained in the event "test $j$ approves", which has a chance of at most $\alpha$. The chance of an event is no greater than that of the event containing it.

For the second, "some alarm goes off" is the union of the individual ones, and the chance of a union is at most the sum of the chances, $m\alpha$. With independence, none goes off with chance $(1-\alpha)^m$, and the complement is the value stated.
:::

In 1982 Roger Berger proved a general version of the first item for product inspection: accepting only when each parameter passes its own test keeps the risk agreed with the buyer [@berger1982]. The price appears on the other side: each added criterion is one more chance for a **good** system to be held back.

The second item explains useless dashboards. With twelve indicators and 5% on each, a healthy system sets off some alarm 46% of the time. Google recommends no more than about a dozen metrics in a canary, chosen for their link with what the person notices [@canario2018]. My reading of the sum is stricter: for **stopping**, three or four are enough to begin with, and the ruler for each has to be higher. For **going ahead**, the list can be longer, as long as someone has enough data for each item.

```svg alt="Three ranges against a dashed limit: one entirely below it, advance; one that crosses it, wait and measure; one entirely above it, do not advance" legenda="The white dot is the centre of each measurement. In the middle row the centre is close to the limit and proves nothing: what counts is the bad end."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Where the range is decides</text><path d="M150 46V214" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="150" y="234" font-size="15" text-anchor="middle" fill="#facc15">limit</text><rect x="40" y="63" width="84" height="18" rx="6" fill="#34d399"/><circle cx="82" cy="72" r="5" fill="#fff" stroke="#14181d" stroke-width="2"/><text x="392" y="77" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">goes ahead</text><rect x="96" y="109" width="118" height="18" rx="6" fill="#6aaeff"/><circle cx="155" cy="118" r="5" fill="#fff" stroke="#14181d" stroke-width="2"/><text x="392" y="123" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">waits, measures</text><rect x="176" y="155" width="86" height="18" rx="6" fill="#fb8b8b"/><circle cx="219" cy="164" r="5" fill="#fff" stroke="#14181d" stroke-width="2"/><text x="392" y="169" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">does not go</text><path d="M24 200H280" stroke="#a9b7c6" stroke-width="2"/><path d="M288 200l-11 -6v12z" fill="#a9b7c6"/><text x="286" y="222" font-size="15" text-anchor="end" fill="#a9b7c6">more failures</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M24 200H276"/></circle></svg>
```

## The sheet, filled in beforehand
This is the criterion for Banco Alameda's 50% wave, written two weeks before. A fictional case, with invented numbers.

| Item | Limit | Where and when it is measured | If the measure is missing |
|---|---|---|---|
| Excess of failures | Bad end of the range up to 4 in 10 thousand | New system against an equal group on the old one, same week, Tuesday at 10am, at least 400 thousand requests per side | No go-ahead |
| People with 2 failures or more | Up to 30 | Same period | No go-ahead |
| Accounts reconciled | No difference without a known cause | Check on Monday night | No go-ahead |
| Double payment | Zero | Continuous | No go-ahead, and stop if one appears |
| Way back rehearsed | Up to 5 minutes, timed | Rehearsal in the last 15 days, with the current version | No go-ahead |
| Customer service | No new subject among the ten most frequent | Rosa's report, Tuesday at 9am | Decided with Rosa in the room |
| Balance after the wave | At least 100 failures in the worst case | Denise's sum | No go-ahead |

**Decides:** Denise, who answers for the service. **Recommends:** Caio. **Is heard first:** Rosa. **May grant an exception:** only Olavo's board, in writing, with an expiry date and a copy to the risk department. **This sheet changes:** only between waves, never during one, and the change applies to the wave **after** the next.

The last sentence deserves an explanation. If a change to the limit applies to the next wave already, whoever proposes it knows whom it benefits. With a wave in between, the proposal has to stand up as a rule. It is the same idea as a law that does not apply to what has already happened.

## Who decides: separate those who measure, recommend and sign
Medicine has spent decades thinking about who may look at the data halfway through. A British group reviewed studies, interviewed experienced committee members and examined difficult cases. It proposed that each monitoring committee should have a written **charter**, with its organisation and roles set out beforehand, so that the work is systematic and transparent [@grant2005]. The translation to a wave is direct: the charter is the sheet above, and the committee is three or four people, and not twenty.

One part of that tradition does not travel. In a clinical trial, those who run the study usually do not see the interim results. In the bank, the team has to see them in order to fix things. What can be separated is something else.

- **Whoever measures** should not be judged on the date. In Google's text, the measuring is done by a neutral third party, the monitoring system [@roth2016]. The system is neutral; whoever chooses what it measures is not always so.
- **Whoever recommends** knows the defect and has the right to say "I don't know".
- **Whoever signs** answers for the service after the wave, and not only for the project. If the person who approves leaves the stage the next day, the signature costs little.
- **Whoever breaks a tie** is written down. In Google's example policy, a disagreement about the sum or about the action goes to the chief technology officer [@politica2018]. The post matters less than having one, only one, and known beforehand.

One last party is often forgotten: the program. A good share of the comparison can be automatic, and it spares the team from doing statistics in the small hours. Automation decides well what is repeated. A migration has half a dozen waves, each one different. In it, the machine calculates and the person signs.

## What to say when the criterion gets in the way
The criterion is tested in a conversation, and not in a spreadsheet. These are lines for the moment when someone more senior asks to go up. They are this lesson's suggestions, in the order in which they tend to be needed.

- **"It is a difference of a hundred failures."** Answer: "At best it is 17 and at worst it is 183, and the worst is what I have to guarantee. Let me show you what would shrink the range."
- **"The trend is improving."** Answer: "It may be. What would we measure on Thursday to confirm it, and what will we do if it is not confirmed?"
- **"Our competitor has already done it."** Answer: "What was their limit, and who measured it?" Almost always nobody knows, and the conversation comes home.
- **"I will take the risk."** Answer: "Then let us write it down: which risk, for how long, and who tells people if it happens. I will bring the exception form in ten minutes." That sentence turns pressure into a decision. Sometimes the person signs, and that is their right. Often, on seeing it in writing, they ask for a date for the diagnosis, as Olavo did.
- **"You are against the project."** Answer: "I am the one who proposed the waves. I want to reach the 100% one, and the way there goes through finding this."

Notice what none of them does: question the competence of the person asking. The criterion exists so that the disagreement is with the sheet.

## The correction was right, and it arrived the day before
The sentences above work against visible pressure. There is a harder case: the measure really **was** wrong, the person who found out is honest, and the repair lets the wave through.

A fictional fishing cooperative is replacing its early-morning auction with a new system. For the second wave, the sheet says: advance if up to 0.8% of the lots are disputed. The meeting is on Thursday. On Wednesday, at 4 pm, the count closes at 99 disputes in 9,000 lots: **1.1%**. It does not pass.

Quirina, who does the measuring, does not believe the number and goes to read all 99, one by one. Thirty-six are repeats: the same buyer, the same lot, seconds later. Without them, there are 63, or **0.7%**. It passes.

### What each person stood to lose
**Quirina** found a real defect in the count. Keeping quiet would be hiding a fact. Speaking looked like a trick, and she knew it: the correction came eighteen hours before the meeting, and in the direction her boss wanted.

**Leandro**, who heads the project, promised the wave before Holy Week, the best week for sales. Forty boats still auction on paper and wait in the queue with their fish on ice. For them, caution spoils goods too.

**Dona Isolda**, who represents the buyers, signed the 0.8% in January. She does not argue about statistics. She wants to know whether the rule she signed is still the rule.

### The question Quirina asked herself
If the count had given 0.7% at the first attempt, would she have read the disputes one by one? She would not. The answer does not make her dishonest. Peter Ditto and David Lopez showed, in three experiments, that people examine less critically the information that confirms what they prefer, and need less of it to reach a conclusion [@ditto1992]. The bad result gets an audit. The good one gets a handshake.

The remedy is to audit both. Quirina applied the same cleaning to the first wave, which had passed without anyone looking.

| | Repeats | Disputes | Lots | Signed rate | Clean rate |
|---|---|---|---|---|---|
| Wave 1 | 2 | 24 | 3,000 | 0.8% | 0.73% |
| Wave 2 | 36 | 99 | 9,000 | 1.1% | 0.7% |

The clean rate hardly moved, and that favours advancing. The column of repeats tells another story. They went from 2 in 24 to 36 in 99. Per thousand lots, they multiplied by six. **Why does anyone press twice?** Because the screen did not answer. In the second wave, the confirmation was slow, and buyers tried again. The dirt in the measure was the trail of a defect.

### Three answers, and the fish waiting
Leandro wanted to use the clean rate: it is the true one, and the sheet was mistaken. Isolda wanted the rate she had signed, without discussion. Both had a good argument. If the rule changes whenever someone finds a fair reason the day before, it protects nobody, because fair reasons always turn up. And if it never changes, the cooperative ends up obeying a counting error.

The way out used the sentence already on the bank's sheet, some lines above: a change applies to the wave **after** the next one. Quirina brought both numbers, with the date on which each was made. By the signed rule, Thursday's wave does not advance. From the following one, repeats leave the rate and get **a line of their own, with a limit of their own**. The slow confirmation goes into today's queue of repairs; without it nobody presses twice, and even the old rule measures properly again.

The cost is no figure of speech. The forty boats spend Holy Week on paper, and Leandro rings the skippers one by one. If it were the old system about to fall, and not a date, the path would be the one in the next section: a signed exception.

::: exercicio A rule for correcting the ruler
Write the clause that the cooperative's sheet lacked: how to correct a measure found to be wrong. Up to five lines. It has to serve for a correction that helps the wave to pass and for one that hinders it.
:::
::: solucao
One version: "Whoever finds an error in the measure reports it the same day, whether or not the wave passes. The correction is applied to every wave already measured, and the sheet shows the old number and the new one side by side. It takes effect from the wave after the next. Whatever the correction takes out of the count gets a line of its own. If the wrong measure was hiding harm to someone, the wave stops now, and this wait does not apply."

**Marking, from 0 to 5.** Works in both directions (1). Reapplies to the past (1). Shows both numbers (1). Defines when it takes effect, without favouring the current wave (1). Treats what was removed as information, or opens the door for hidden harm (1). "Corrections will be assessed case by case" is worth zero: that is what they already had.
:::

Medicine knows the opposite vice, that of correcting in silence. Ben Goldacre and colleagues compared 67 clinical trials from five leading journals with what each had registered beforehand. In 58 there was a discrepancy that called for a correction letter, and each article carried, on average, 5.4 outcomes that it did not declare to be new [@goldacre2019]. The study does not say that every change is bad. What it looks for is the **undeclared** change. We read the abstract of this study and of the previous one; neither is about waves.

**One step up.** A principal reads first what was taken out of the count. And she asks how many of last year's corrections helped a wave to pass and how many hindered; if all of them helped, the problem lies in who goes looking, and when. The cooperative's director announced the Holy Week date at the general meeting in December, a month before any criterion existed. From then on, the team had a reason to audit only the bad number. It was she who chose, without knowing it, what would be examined.

## The exception exists, has an owner and leaves a trail
A rule with no way out will be disobeyed in secret. The old system may be about to stop, and waiting may be more dangerous than going up. A legitimate exception needs four things: whoever asks for it signs; the reason is a **greater risk**, and not a date; it covers one wave and has an expiry; and someone outside the project gets to know.

In Brazil, banks have a legal reason for that trail. Resolution 4,557 of the National Monetary Council requires the risk management structure to have effective processes for tracking and promptly reporting exceptions to policies and limits; controls to identify **beforehand** the risks of significant changes in systems; and documented roles, including those of service providers [@cmn4557, art. 7]. I read the text on 29 December 2026. The rule does not mention waves or error budgets, and applying it to this sheet is this lesson's reading. Check with your compliance department.

The best health check for the criterion is to count exceptions. None in two years may be a sign of a slack limit, or of exceptions nobody recorded. One per wave means the criterion has become a form.

# quebre
## Queensland, 2009: the criterion changed in the middle of the test, and the project passed
The first pass showed a dashboard that approved by dilution. The cases in this section are of another kind. The measure was right, the criterion existed, and something happened to it on the way.

The public health service of Queensland, in Australia, paid about 78 thousand people with a system from 1997, no longer supported by its maker. The replacement went live in March 2010, on the seventh date set. Three months later there were still people not being paid, people being paid wrongly and former employees being paid. There had been 35 thousand payment problems found up to that point [@charette2010].

Defects were classed in four grades. Grade 1 prevented use, 2 was serious, 3 minor and 4 cosmetic. The magazine of the engineering institute IEEE reproduces the state auditor's report on a meeting of 9 July 2009, in the middle of the third round of user testing. The project board did two things on the same day:

1. It revised the **definition** of the grades. Several grade 2 defects became grade 3.
2. It changed the **exit criterion** for the next round: no grade 1 defects, and a management plan for those of grades 2, 3 and 4.

The board thought that several of the grade 2 defects had an acceptable workaround and would not cause wrong payments. The audit concluded that the changes had a significant effect in allowing the project to pass the criterion [@charette2010].

Notice that nobody hid anything. There was a meeting, a record and a justification. The criterion was "met". What was lost was its function: it was there to say no, and the people who would have heard the no were the ones who rewrote it. Compare it with the sheet in the previous section and mark what would have held the change back: it could not have applied to the round under way or to the next one, and whoever approved it would not have been the project itself.

The decision had a serious reason, and the story is unfair without it. The old system was threatening to fail, and according to the same text there was a fear that carrying on with it was riskier than fixing the new one live. That is a greater risk, and not a date: a legitimate request for an exception. The honest way out would have been to write "the criterion was **not** met, and we are going anyway, for this reason, with this protection". The contractor, for its part, maintained that the project had been an outstanding success [@charette2010]. Each side had its own ruler.

::: limite What I could not read
The auditor's report and that of the 2013 commission of inquiry did not open while this lesson was being prepared. What is here comes from a 2010 article that quotes the former. The final figures for cost and for people affected are larger than those of that moment, and I do not repeat them because I have not read the source.
:::

## TSB, 2018: fifteen principles, and three that did not count
The British bank's case is told in [aula:bigbang], from the side of the switch in a single weekend, and in [aula:bancocanais], from the side of the people who rang. What matters here is the paperwork that authorised the weekend. There was plenty of it.

In 2016 TSB built an assurance matrix, with questions and evidence, to inform the decision to go or not to go. The final dossier had 972 pages [@fca2022, p. 48-50]. The revised plan carried fifteen guiding principles. The regulator tells what happened to three of them [@fca2022, p. 43 and 51-53]:

- **Principle 3**, few parallel workstreams. Load tests ran alongside other workstreams until April.
- **Principle 4**, one clean data migration cycle once user tests were stable. It did not take place.
- **Principle 10**, a regression testing phase of its own. Time ran out, and similar activities were spread across other workstreams.

On 10 April, eleven days before the switch, the board received a summary of how far the programme had kept to its own principles. None of the declarations of readiness was complete. According to the regulator, the board did not specifically challenge the deviations or what the incomplete declarations meant [@fca2022, p. 51]. At the meeting that took the decision, eight "must-have" functions still had to pass the test or be given a workaround [@fca2022, p. 52].

Three lessons fit on any team's sheet.

**A criterion without a consequence is a description.** The principles were measured, and the failure to keep to them was reported frankly. But none of them said "without this, we do not go". The document informed, and did not prevent.

**A criterion that arrives on the day of the decision no longer decides.** If the last declaration is ready hours before, nobody has time to act on a bad answer. Set a closing date for the measures **before** the date of the meeting, and agree that a late measure counts as absent.

**A letter of intent is not a measure.** The supplier confirmed readiness in writing. The regulator observes that the letters were partly promises about the future, almost all of them with caveats and open tasks [@fca2022, p. 8]. On Banco Alameda's sheet, "it will be ready" goes in the "not measured" column.

The document comes from a regulator that was imposing a fine, with the bank in a settlement. Its tone is one of failure. The facts about dates and documents deserve more confidence than the judgements about what the board should have asked.

## CrowdStrike, 2024: there was no criterion because there was no stage
On 19 July 2024, a security company sent computers running Windows a content update with two new detection rules, and they crashed. The analysis published by the company itself lists six findings. The sixth is the one that matters to us: this kind of file should have had **staged deployment**, with time to wait and collect measurements between one ring and the next. The correction created the rings [@crowdstrike2024, p. 2 and 6].

The update was treated as content, and not as a new program, and followed a path of its own. The equivalent in a migration is everywhere: the table of fees loaded outside the wave, the permission widened for everyone, the key that changes the routing. Ask in the meeting: **which of this week's changes do not go through the criterion, and who decided that they would not?**

## Stopping early out of enthusiasm misleads too
The three cases are of people who went ahead with nothing to show. There is a mirror-image mistake, that of people who saw an excellent result and ended the measurement.

Dirk Bassler and colleagues gathered 91 clinical trials stopped early for benefit and 424 trials on the same 63 questions that had not been stopped. In the stopped ones, the relative risk was on average 0.71 of that found in the complete ones: the treatment looked much better than it was. In 62% of the questions, the complete trials taken together showed no significant benefit. The difference did not depend on there being a statistical stopping rule, and it was large mainly in stopped trials with fewer than 500 events [@bassler2010].

Read the last sentence slowly, because it limits everything this lesson has said about sequential tests. **The rule controls the chance of a false alarm. It does not correct the exaggeration of someone who stops at the peak.** If you end the measurement at the moment when the difference looks best, the difference you keep is larger than the true one. For the migration, that has a concrete consequence. When the test goes off with 16 failures against 4, use it to **stop**, and do not use the ratio of 4 to 1 to forecast the spend of the next wave. The forecast needs the complete measurement.

## A faultless sum about the wrong world
Even with a criterion, an hour and an owner, four silent assumptions can give way.

**Requests are not independent.** The same person makes twenty requests, and the same part brings down two hundred. Uber tested its rule on a week of real data, checking every hour, and saw the false alarm rate inflate when requests were treated as independent. It fixed this by estimating the variation from groups of users [@zhao2018, p. 4-5]. If your team cannot do that, count **people** and **episodes** instead of requests.

**The people in the wave are not the next ones.** Microsoft's guide warns that the audience of a ring tends not to represent the general public [@xia2019, p. 4]. The first to go in the bank's first wave are often employees. Employees do not forget their password, do not have a joint account from 1994, and are forgiving. The choice belongs to [aula:coorte]; the criterion's part is to write the sentence "this measure holds for this audience".

**The calendar is not the same.** A wave measured from Tuesday to Thursday has not seen payday. See [aula:diascriticos].

**The system being watched is not the only one that fails.** The new system shares database, network and queues with the old. If the new one overloads a common part, **both** get worse together, and the comparison says that everything is equal. For this reason Google recommends also using an absolute measure, and not only the difference [@canario2018].

## The error budget, seen from outside
**Almost nobody has measured whether it works.** The largest survey I found was done by an interested supplier: 572 professionals, in 2020. Only 46% said they used service targets. Among those who do, 90% say they take some action when the target is missed [@mccoy2020, p. 26]. The survey does not ask whether a release was in fact held back. I looked for a study comparing migrations with and without a written criterion and did not find one in this search.

**The written rule softens where it touches the product.** GitLab publishes its own handbook. One passage says that, once the budget is spent, work on new features stops until reliability returns. The procedure, on the same page, is another: a group that goes over for three months in a row is put on the agenda of a meeting [@gitlab2026]. This is not hypocrisy. It is what happens when a principle meets dozens of teams. Schlumberger, in the report cited above, describes the hard way: once the budget is spent, only fixes for 30 days [@mccoy2020, p. 70]. Choose knowing that both exist, and write down what you will **really** do.

**The budget treats people as instalments.** Seven hundred permitted failures are seven hundred times that someone will be without the service, by our decision. The language of spending helps you to decide, and it numbs. Two antidotes fit on the sheet: the line for people with repeated failures, and the line that lists what does **not** go into any budget. A double payment, one person's data shown to another and a benefit not paid are examples. For those, the limit is zero, and the answer is to stop.

**The people in the wave were not asked.** In a clinical trial, those who take part know and consent. In a staged release, a person finds out that they were in the first wave when the payment fails. The two situations are different, and the comparison is not an accusation: changing systems is maintenance of a contracted service, and staying on the old one is risky too. Even so, three gestures are cheap. Tell people what will change and in which week. Give them a route to customer service that knows about the wave. And do not put in the first waves those who lose most from a failure, such as people who receive benefits and have no other account. The criterion protects people on average. These gestures protect each one.

**The target becomes the aim.** If the bonus depends on moving waves forward, the classification of what counts as a "failure" will shift, as in Queensland. The mechanism is in [aula:goodhart].

## When not to use a numerical criterion
- **When the wave is too small to measure.** With twenty customers, there is no rate. Ring all twenty.
- **When the change has no way back.** A budget assumes you can stop. After the point of no return, the decision is a different one, and it is in [aula:corte].
- **When the harm is rare and enormous.** The absence of a one in a million event, in 100 thousand requests, says nothing. There, proof, review and shadow running are what count.
- **When nobody is going to obey it.** If the date is untouchable, say so, and spend the energy on reducing the size of the wave and the return time. A criterion for show is worse than none, because it gives people outside a safety that does not exist.

# agora
## Exercises, from multiplication to proof
::: exercicio 1. The wave that fits in the worst case
After the 25% wave, the team fixed part of the defect and repeated the measurement for 500 thousand requests on each side: 200 failures in the new system and 100 in the old. There are 400 failures left in the month. Using the bad end of the range, can the 50% wave, with 1 million requests, go up? And does a total outage of three minutes fit as well?
:::

::: solucao
The difference is 100, with an uncertainty of $1.96\sqrt{200+100} \approx 34$. The range runs from 66 to 134 in 500 thousand. For 1 million, from 132 to 268. The bad end, 268, fits in 400 and leaves 132.

A three-minute outage, at about 100 requests a minute, spends 300. The total, 568, does not fit. On the dripping alone the wave goes up; allowing for one outage, it does not. The complete answer asks about the return time. If the rehearsed way back takes one minute, the outage costs about 100, and the total, 368, fits.
:::

::: exercicio 2. The dashboard that turned green at 11am
A colleague writes: "At 11am the excess was 1.8 per 10 thousand, below the limit of 2. We went ahead." The wave had started at 9am, with 4 thousand requests an hour on each side. Which three questions do you ask before celebrating?
:::

::: solucao
**Was the hour agreed?** If 11am was chosen because it had turned green, the result is worth almost nothing.

**How many requests?** There were 8 thousand on each side. An excess of 1.8 per 10 thousand is a difference of one or two failures. The table in the "Line by line" section asks for about 62 thousand per side to support the limit of 2.

**How many times was the dashboard looked at, and what did it show before?** If at 9.30, 10 and 10.30 it was red, the whole story is "three reds and one green", and only the last was told.
:::

::: exercicio 3. Twelve alarms
A dashboard has twelve indicators, each with a 5% false alarm per wave. (a) What is the chance that a healthy system sets off at least one, if they are independent? (b) What ruler would each one need for the total to be 5%? (c) If the same twelve are used as go-ahead criteria, all compulsory, is a correction needed?
:::

::: solucao
(a) $1 - 0.95^{12} \approx 46\%$. (b) Dividing by twelve, 0.42% on each; the limit on the sum guarantees at most 5%, with or without independence. (c) No, for the error of going ahead wrongly: by the theorem in the "Line by line" section, the risk stays at 5%. But correct your expectations. If each test approves a good system with an 80% chance and they are independent, all twelve together approve with $0.8^{12} \approx 7\%$. The good system hardly ever passes. Either you measure far more, or you cut the list.
:::

::: exercicio 4. The bet with another ruler
In the bet in the "Watch it unfold" section, the team wants at most a 1% false alarm. (a) What balance sets off the alarm? (b) How many failures, on average, are needed to accuse the defect of 7 to 2? (c) What happens if the real defect is 3 to 2 and the team goes on betting on 7 to 2?
:::

::: solucao
(a) $1/0.01 = 100$. (b) By the sum on paper, $\ln 100 / 0.163 \approx 28$ failures. Five times more protection costs about ten more failures, and not five times as many: the price grows with the logarithm.

(c) With 3 to 2, the failure falls on the new system with chance 0.6. The average gain in the logarithm per failure is $0.6 \ln 1.556 + 0.4 \ln 0.444 = 0.265 - 0.324 = -0.059$. It is negative: the balance tends to fall, and the real defect is hardly ever accused. A bet that is too aggressive loses money even with a loaded coin. The guarantee against a false alarm still holds, and the ability to find the defect vanishes. That is why mixtures of several bets are used.
:::

::: exercicio 5. More looks never reduce the chance of an undeserved green
Let $V_k$ be the event "the dashboard is green at look $k$". Show that the chance of green at some point in the $K$ looks does not fall when $K$ grows, and that it is at least the largest of the individual chances. Say what this implies for the sentence "let us look more often, to be safe".
:::

::: solucao
The event "green in some of the $K$" is $A_K = V_1 \cup \dots \cup V_K$. As $A_K \subseteq A_{K+1}$, the chance of $A_{K+1}$ is greater than or equal to that of $A_K$. As each $V_k \subseteq A_K$, the chance of $A_K$ is greater than or equal to that of each $V_k$, including the largest of them.

For **going ahead**, adding looks at which green authorises the rise can only increase the risk. "To be safe" is right when the look can only **stop** the wave, and wrong when it can **release** it. The sentence has to say what the look is for.
:::

## A qualifying case: the sheet for the 50% wave
::: exercicio 6. A case for a qualifying examination
**The facts.** The credit union Serra Clara, which is fictional, has 310 thousand members and is migrating current accounts in four waves. The criterion for the third, from 20% to 50%, was signed in March. It is 14 October, and the meeting is tomorrow.

1. Limit: excess of failures up to 3 in 10 thousand. Measured today: 2.1, with a range of 0.9 to 3.3.
2. The agreed hour was yesterday at 6pm. Yesterday at 6pm the measure was 2.9, with a range of 1.5 to 4.3. The team asked for "one more day for the data to settle".
3. Accounts reconciled: 11 differences with no known cause, adding up to 84 reais, all in the accounts of rural members.
4. The way back was rehearsed in July, in 6 minutes. The limit is 5. There have been three versions since.
5. The contract for the old system ends on 30 November. Extending it costs 190 thousand a month.
6. The call centre recorded 40 calls about "a receipt that will not open", a subject that did not exist before. The dashboard shows no failure.
7. In August, the limit on the excess was changed from 2 to 3. The minutes say: "agreed with operations".
8. The head of technology asks for a one-page recommendation. The president has already told the board that the wave goes up tomorrow.

**The question.** Go ahead, wait, or something else? Write the recommendation and say what would change it.
:::

::: solucao
There is no single answer. There are answers that ignore facts.

**What the facts support.** By the signed criterion, the wave does **not** go ahead. At the agreed hour, the bad end was 4.3, over 3. Today it is still over, at 3.3. The way back misses its limit and was rehearsed on another version. There are differences with no cause.

**What the facts do not support.** That "2.1 is below 3, so it passed". The centre was never the criterion or, if it was, the sheet should have said so. The extra day has a flaw too: it was requested after seeing the result. If yesterday had given 2.1, nobody would have asked for another day.

**What is hidden.** Fact 3 looks small: 84 reais. The eleven accounts have something in common, the rural members, so they are a defect, and not noise. In a 50% wave, the group grows. Fact 6 shows a failure that the dashboard does not count: the person paid and cannot prove it. Fact 7 is a change of limit without a written reason, in the middle of the programme, and tomorrow's go-ahead is up for discussion only because of it.

**One defensible answer.** Stay at 20%. Investigate the eleven accounts and the receipt, with a name and a date. Rehearse the way back with the current version this week. Measure again in seven days, at a fixed hour, with the limit of 3 and the bad-end rule in writing. Ask now for a one-month extension: 190 thousand buys the possibility of saying no in November. Tell the president **today**, with a sentence he can take to the board.

**Another defensible answer.** Go ahead to 30%, and not to 50%, with a signed exception, excluding the rural members, if the way back is rehearsed tomorrow morning in 5 minutes or less. It protects the calendar and teaches something. It requires someone with authority to sign the exception, and a written reason that is not the date.

**An answer that does not pass.** "Go ahead, because the trend is downwards." Two measurements do not make a trend, and the two ranges overlap.

**Marking criteria.** Did it use the bad end of the range? Notice that the hour was changed after the result? Treat the eleven accounts as a pattern? See the defect that the dashboard does not measure? Find August's change of limit and ask for the reason? Put a price on the wait? Think about who tells the president, and when? Say what would change the recommendation? Anyone who answered "no go-ahead, the criterion was not met" and stopped there got the sum right and left the head of technology with no way forward.
:::

## A research project that fits in one semester
**Question.** Does writing the hour to look into the criterion change the decision of whoever assesses a wave?

**Design.** An experiment by questionnaire. Each participant receives the same sequence of six dashboards, one an hour, from a system with a known defect. Half receive a criterion with an hour and a minimum of requests; the other half, the same limit without an hour. They are asked at what moment they would go ahead. Allocation to the groups is random, and the analysis plan is registered beforehand.

**Who.** Professionals who have already approved releases, recruited in operations and development communities. To detect a difference from 35% to 15% in wrongful approval, with an 80% chance, about 73 people per group are needed.

**Measure.** The proportion of wrongful approvals and the hour chosen. One open question: "what made you decide?"

**Threats.** A questionnaire's dashboard has no director waiting, and the pressure is part of the phenomenon. Volunteers may like statistics more than most. A second round can add the pressure: "the date has been promised".

**What to publish.** The dashboards, the replies without identification and the program that generated the data. A result with no difference is also of interest: it would say that the problem lies elsewhere.

## For Monday: the sheet in forty minutes
1. **Ten minutes.** Take your team's next staged release. Write down the five parts of the criterion: measure, limit, hour, what to do without a measure, who decides. Leave blank whatever nobody knows.
2. **Ten minutes.** Replace the centre with the bad end. If there is no range, work one out with the square root of the sum of the two counts, times two.
3. **Five minutes.** Add an outage: requests per minute, times the time to notice and go back.
4. **Five minutes.** Ask the people who serve customers what has come up that is new.
5. **Ten minutes.** Read the sheet aloud to whoever will want to go ahead. Ask: "if this comes out, will you accept waiting?" If the answer is no, you have found the real criterion, and it is better to find that out today.

# lembrar
## What is firm and what is a bet
**It is firm**, because it has been proved: repeating a single-use test inflates the false alarm; in a fair game, looking all the time gives no advantage; requiring every criterion to pass keeps the risk of going ahead wrongly; halving the accepted excess quadruples the requests needed. The sums have assumptions, and the main one is that requests are independent.

**It is documented**, in cases read for this lesson: an exit criterion was rewritten during the tests, and the project passed; a board was told that principles had not been kept to and carried on; an update went to everyone without stages. These are three stories of failure, chosen because someone investigated them. They do not measure how often this happens.

**It is a bet**, mine included: that separating those who measure from those who sign improves the decision in a migration; that one wave of distance for changing the rule is the right distance; that the line for people with repeated failures changes what the board chooses.

## Is looking all the time a sin?
::: debate Three answers, and where each one is right
**Those who control the frequency of errors** say yes, if the ruler is not adjusted. The 5% guarantee is about the procedure, and the procedure includes the wish to stop. Johari and colleagues built a measure that gives back the freedom to look without losing the guarantee [@johari2022, p. 3-4].

**Those who use Bayesian statistics** answer that what matters is the evidence on the table, and not the intention of whoever collected it. Alex Deng and colleagues, from Microsoft, prove that the ratio between the hypotheses keeps its meaning even when stopping at any time, as long as the stopping rule is a proper one, and point out bad uses in which it is not [@deng2016, p. 1 and 6].

**Rianne de Heide and Peter Grünwald** examined that defence and set a condition: it is solid when the initial belief reflects what is known. With default initial beliefs, chosen for convenience, which are the ones most used in practice, the protection can fail, from hardly at all to a good deal [@deheide2021, p. 1-2].

For the wave's meeting room, my reading is that all three agree on what matters most. None of them authorises "go ahead in the first hour that the dashboard turns green". All of them ask for the stopping rule to be written first. The dispute is left for cases in which the sums disagree, and a migration with six waves seldom gets as far as that refinement.
:::

## Open problems
**How much does the wait imposed by the criterion cost?** We measure well the failures caused by going ahead, and badly the loss from waiting. **How to investigate:** follow migration programmes and record, at each wait, days, money and defects of the old system in the period. **Data:** minutes and incident records. **Threat:** programmes that waited too long may have been cancelled and be missing from the sample.

**Which criteria are in fact obeyed?** We have descriptions of what companies write. What is missing is comparing the text with the decision. **How to investigate:** ask public organisations, under freedom of information law, for the signed criteria and the minutes of the releases of large systems, and class each decision as complied, granted an exception or rewrote. **Threat:** those who keep no record look obedient.

**How do you add up evidence from different waves?** The 5% wave and the 25% wave measure different audiences, and sometimes different versions. Adding the counts is tempting and may be wrong. Presenting the sequential test as a bet points to a way, because the balances of successive games can be multiplied. It remains to be shown that this helps in real migrations, with defects fixed along the way.

## What would make this lesson change its advice
If a study with a sound comparison showed that teams without a written criterion, but able to go back in seconds, cause the same harm and finish sooner, the advice would change from "write the criterion" to "shorten the way back". It is plausible. When going back costs almost nothing, being wrong costs little too, and the sheet weighs more than the risk. Hardly any data migration is in that situation. Many screen releases are.

## If you keep five sentences
- The budget says how much harm fits. The criterion says whether you already know enough.
- Compare the balance with the bad end of the forecast.
- To stop, look all the time. To go ahead, look at the appointed hour.
- A rule that changes during the wave is not a rule.
- If someone overrides it, let it be in writing, with a name, a reason and an expiry date.
