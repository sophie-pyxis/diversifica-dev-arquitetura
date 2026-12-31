# ideia
## The newest time in the table can hide a shop that has stopped
The short part measured freshness by the newest sale. It is a good first measure, and it has two holes that show up in the first week of use.

```sql rodar
WITH sales(shop, hour) AS (
  VALUES ('Centre', TIMESTAMP '2026-03-10 09:40'),
         ('Centre', TIMESTAMP '2026-03-10 09:52'),
         ('Porto', TIMESTAMP '2026-03-07 17:10'),
         ('Farol', TIMESTAMP '2026-03-10 09:31'),
         ('Farol', TIMESTAMP '2062-03-10 09:35')),
clock AS (SELECT TIMESTAMP '2026-03-10 10:00' AS moment)
SELECT coalesce(shop, 'all') AS shop,
       max(hour) AS newest,
       date_diff('minute', max(hour), any_value(moment))
         AS age_min,
       count(*) FILTER (WHERE hour > moment) AS in_future
FROM sales, clock
GROUP BY GROUPING SETS ((shop), ()) ORDER BY age_min DESC, 1;
```

Porto has sent nothing for almost three days. The total says everything is fine: the newest sale is from 2062. One mistyped date has made the table "fresh" for 36 years, and the alert will never ring again.

Without the 2062 mistake, the problem would remain. The maximum answers "did somebody send something lately?". It stays good as long as **one** shop is working.

::: definicao Age of the tip and age of the cut
Let $t$ be the moment when someone reads the table.
- The **age of the tip** is $t$ minus the time of the newest fact in it.
- The **cut** is the latest instant $c$ such that every fact that happened up to $c$ is already in the table. The **age of the cut** is $t - c$.
:::

The tip is never older than the cut, if the dates are true and there are recent facts. The tip serves to know whether something arrived. The cut serves for adding up. "How much did we sell up to nine o'clock?" only has an answer if the cut has passed nine. And the cut has a drawback: the table does not know it. Someone has to know which shops exist and when each one finished sending. An honest approximation is the **worst** age among the expected shops, with the list coming from outside.

```svg alt="Three shops on a timeline. Centre and Farol reach almost up to now; Porto stopped well before. The cut sits at the end of Porto, and the tip at the end of Centre" legenda="Add up only to the left of the green line. The yellow tip says that some shop has sent something; it does not say which one is missing."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="72" y="84" fill="#e6edf3" font-size="15" text-anchor="end">Centre</text><rect x="84" y="64" width="274" height="28" rx="4" fill="#6aaeff"/><text x="72" y="126" fill="#e6edf3" font-size="15" text-anchor="end">Porto</text><rect x="84" y="106" width="112" height="28" rx="4" fill="#f472b6"/><rect x="196" y="106" width="176" height="28" rx="4" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="72" y="168" fill="#e6edf3" font-size="15" text-anchor="end">Farol</text><rect x="84" y="148" width="258" height="28" rx="4" fill="#6aaeff"/><path d="M196 50V204" stroke="#34d399" stroke-width="2" fill="none"/><path d="M358 50V204" stroke="#facc15" stroke-width="2" fill="none"/><path d="M374 50V190" stroke="#a9b7c6" stroke-width="2" fill="none" stroke-dasharray="4 4"/><text x="374" y="42" fill="#a9b7c6" font-size="15" text-anchor="middle">now</text><text x="190" y="224" fill="#34d399" font-size="15" text-anchor="middle">cut: up to here, all have sent</text><text x="392" y="250" fill="#facc15" font-size="15" text-anchor="end">tip: the newest fact</text><text x="138" y="42" fill="#34d399" font-size="15" text-anchor="middle">fit for sums</text><text x="280" y="42" fill="#facc15" font-size="15" text-anchor="middle">fit for alarms</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M84 78H354"/></circle></svg>
```

Lukasz Golab and Theodore Johnson met this difference in warehouses that receive more than a hundred feeds from a telecommunications network. They give a name to the two edges of a table: the one that has or may have data, and the one that should no longer change, according to a stated expectation, such as "nothing arrives more than 15 minutes late" [@golab2011, p. 117-118]. And they show that the right edge depends on the question. An alarm for an overloaded machine can ring on the first record. A sum by window should wait for the second edge [@golab2011, p. 114].

Bouzeghoub was already noting, in 2004, that there are several definitions of freshness in the literature, depending on the application, and that joining data of different ages can bring problems of meaning [@bouzeghoub2004]. We read the abstract. The question "which definition?" comes before "which tool?".

## Three questions, and what each one does not see
The alerts in the short part are **necessary conditions**. If one fires, something deserves a look. If all three stay silent, little is known.

| Alert | Good at catching | Does not see |
|---|---|---|
| Freshness | a stopped load, a source switched off | one source among many; yesterday's file with today's date |
| Volume | a truncated file, a repeated load | half as much again on one side and half as much less on the other |
| Schema | a column that left or changed type | the same column with another meaning |

Their advantage is another one: they are cheap and do not require knowing the business. In a study with real data from Microsoft, the common faults of recurring loads include precisely schema changes, growing numbers of blanks and changes in quantity [@tu2023, p. 1]. What does require knowledge of the subject is in [aula:dimensoes].

## A freshness target can be written in three ways
Google's reliability handbook lists three common formats: a share of the data processed within a certain time; the oldest data no older than a certain age; the run finished successfully within a certain time [@sreworkbook, section Data freshness].

Read them as someone who knows the tip and the cut. The first allows for a tail. The second looks after what is waiting in the queue, and not what has already left. The third is the measure that the short part showed failing on its own. It is not useless: it answers "did the program run?". In "Predict" you will see a case in which that is the only question that can be answered quickly.

## What belongs to the neighbouring lessons
The difference between recent data and data **in time** is in [aula:metricadado]. The target with a tolerance is in [aula:slo]. Stopping the line when the alert rings is in [aula:gate] and [aula:disjuntordados]. What to do with a column that changed is in [aula:evolucao]. The lag of a stream of events is in [aula:lag], and when to close a window, in [aula:marca]. Here we look after the alarm: **what limit to set, and what does it let through?**

# imagine
## The bakery shelf, and who knows about Tuesdays
**Where it is right.** The ten-second look is cheap, comes before the door opens and does not replace the bite. Whoever looks does not need to know how to bake.

**Where it misleads.** The person at the bakery knows that on Tuesdays there is a street market, and that the day before a holiday the order doubles. The alert does not know. It compares today's shelf with the other Tuesdays and calls the market a fault. The human eye brings years of context that nobody wrote down, and a limit of three deviations brings none.

**What it hides.** If there are thirty loaves at seven in the morning, perhaps the oven has broken. Perhaps the neighbourhood has lost its bus route, and the baker, who noticed the slow week, baked less on purpose. In both cases the shelf looks the same. **Little bread is a fact about the shelf. The reason lives outside it.** The scene in "Break it on purpose" is about confusing the two.

# preveja
## "We load every four hours, so the data is at most four hours old"
A dairy collects records from its farms every 4 hours, and the collection takes 20 minutes. A transformation runs once a day, at midnight, for 40 minutes. The dashboard refreshes every hour, in 5 minutes. What is the worst age anyone will see on the screen? And if the collection moves to every hour?

```python rodar
def visible(now, stages):
    cut = now
    for interval, length in reversed(stages):
        cut = (cut - length) // interval * interval
    return cut


def worst(stages):
    return max(m - visible(m, stages) for m in range(2880, 5760))


today = [(240, 20), (1440, 40), (60, 5)]
plans = {
    "today": today,
    "collect every 1 h": [(60, 20)] + today[1:],
    "transform every 4 h": [today[0], (240, 40), today[2]],
}
for name, stages in plans.items():
    print(f"{name:25} worst age {worst(stages) / 60:.1f} h")
```

Twenty-nine hours. Four times as many collections took off three. Changing the stage in the middle took off twenty.

::: teorema The clocks of the stages add up
A chain has $n$ stages. Stage $i$ starts every $I_i$, takes $d_i$, and reads what the previous one has already published when it starts. The age of what appears at the end is less than
$$ \sum_{i=1}^{n} (I_i + d_i) $$
:::

::: demonstracao
Start from the end, at instant $t$. The last finished run of stage $n$ started after $t - d_n - I_n$: had it started earlier, the next run, $I_n$ later, would have finished as well. It read what stage $n - 1$ had published at that start. Repeat the argument from there. Each stage goes back less than $I_i + d_i$. After $n$ steps back, you reach the instant at which the first stage read the source.
:::

The sum gives 30 hours and 5 minutes. The program found a little less because the timetables fit together. Two consequences. If the 1,440 minutes in the middle do not change, no purchase at the front matters. And an alert limit smaller than that sum will ring with everything working. The way out that does not depend on hurrying is for the next stage to start **when the previous one finishes**, the subject of [aula:agendadado].

## "Thirty hours without a sale: it broke"
A neighbourhood cinema closes on Mondays. A diving equipment shop sells three items a day. In a busy source, silence gives the fault away quickly. In a quiet one, silence is normal.

You can work out how much silence is suspicious. Suppose facts arrive at random, on average $\lambda$ per hour. The chance of seeing none in $h$ hours is $e^{-\lambda h}$. For normal silence to go past the limit only once in a thousand, you need
$$ h = \frac{\ln 1000}{\lambda} \approx \frac{6.9}{\lambda} $$

| Source | Facts per hour | Limit on silence |
|---|---|---|
| Supermarket till | 60 | 7 minutes |
| Small chemist's | 2 | 3 and a half hours |
| Diving equipment | 0.125 | 55 hours |

The last row is bad, and no tuning improves it. With three sales a day, whoever looks only at sales takes more than two days to suspect anything, or accepts false alarms. **The limit is in the source, and not in the tool.**

The way out is to change witness. Watch two things, with two limits:

| Question | What to measure | Limit for the diving shop |
|---|---|---|
| Is the program alive? | time of the last run that finished well | short: one cycle and some slack |
| Is the world too quiet? | age of the newest sale | long: 55 hours of opening time |

The first is precisely the measure that the short part condemned when used on its own. Together with the second, it does what the sale cannot. One hole remains: the run that finishes well and reads an empty folder, every day. To close it, ask the source to send a **sign of life**, a test row with a time on it that travels the same road as the sales. [aula:replica] uses the same idea in databases.

The model assumes a steady pace, and shops keep hours. Count only the hours when the shop is open. On the cinema's Monday, the clock of silence stops.

# rodar
## Three deviations with four weeks are not three deviations
The challenge in the short part replaces the fixed band with "three standard deviations". The rule usually comes with a number: with bell-shaped data, a normal value goes past three deviations only once in 370. That holds when the mean and the deviation are **known**. You have four Tuesdays.

```python rodar
from random import Random
from statistics import mean, stdev

luck = Random(3)


def false_rate(weeks, times=6000):
    rings = 0
    for _ in range(times):
        past = [luck.gauss(200, 10) for _ in range(weeks)]
        today = luck.gauss(200, 10)
        rings += abs(today - mean(past)) > 3 * stdev(past)
    return rings / times


for weeks in (4, 8, 26):
    print(
        f"{weeks:3} weeks: {false_rate(weeks):.1%}",
        "false alarms",
    )
```

With four weeks, the alarm rings for nothing 7.6% of the time, twenty-eight times more than promised. With eight, 2.5%. Nothing was wrong in the data: it all came from the same draw.

::: teorema The right sum uses Student's distribution
If the $n$ past values and today's are independent, normal, with the same mean and the same deviation, then
$$ \frac{x - \bar{x}}{s\sqrt{1 + 1/n}} $$
follows the $t$ distribution with $n - 1$ degrees of freedom. The alarm at $k$ deviations rings for nothing when the absolute value of that ratio exceeds $k/\sqrt{1 + 1/n}$.
:::

::: demonstracao
The difference $x - \bar{x}$ is normal, with mean zero and variance $\sigma^2 + \sigma^2/n = \sigma^2(1 + 1/n)$. The deviation $s$ is independent of $\bar{x}$ and of $x$, and $(n-1)s^2/\sigma^2$ has a chi-squared distribution with $n - 1$ degrees. The ratio between a standard normal and the root of a chi-squared divided by its degrees is, by definition, the $t$.
:::

For $n = 4$, the exact sum gives 7.5%; for 8, 2.5%; for 26, 0.7%. The draw confirms it. Two errors are added together: the mean is a guess, and the deviation is a worse guess.

Quality engineering has known this for decades. Quesenberry worked out, in 1993, that a control chart of individual values needs about **300 values** to behave as if the limits were known [@quesenberry1993]. We read the abstract. In Brazil, Bruna de Oliveira's dissertation, at UFSCar, reaches a similar point for another type of chart: when the deviation is estimated, the false alarm rate itself becomes a random number, because it depends on the sample each person happened to get [@oliveira2020, p. 32]. Many large samples are needed for the chart to work well, and in many places that is not workable [@oliveira2020, p. 63].

Three hundred Tuesdays are almost six years. Nobody is going to wait. What can be done:

- **Start wide and tighten.** With four weeks, the limit that keeps the promise of one in 370 is ten deviations. Hardly anything reaches it, and that is worth knowing.
- **Borrow strength from similar tables.** Twenty shops of the same size say more about the variation than four Tuesdays from a single one.
- **State the age of the limit.** "Worked out from 8 weeks" next to the alert changes how the person receiving it reads it.

## A holiday in the past blinds the alarm
Now the opposite error. Among the eight Tuesdays there is a holiday, with 40 sales. Today 130 arrived, and something really did break.

```python rodar
from statistics import mean, median, stdev

clean = [200, 210, 190, 200, 205, 195, 198, 202]
with_holiday = clean[:-1] + [40]
for name, past in (
    ("clean", clean),
    ("with holiday", with_holiday),
):
    d = (130 - mean(past)) / stdev(past)
    centre = median(past)
    mad = median(abs(x - centre) for x in past)
    r = (130 - centre) / (1.4826 * mad)
    print(f"{name:12} mean, deviation: {d:6.1f}   median: {r:6.1f}")
```

With a clean past, 130 is 11.5 deviations away. With the holiday inside, it is 0.9 away: normal. A single odd day inflated the deviation and lowered the mean. The column on the right uses the **median**, and the median of the distances to it, and goes on shouting. The factor 1.4826 puts that measure on the scale of the standard deviation when the data is bell-shaped.

The median holds until almost half the values are odd. The price: it uses less of the information, and with a few equal data points the median distance may be zero, and the division breaks. The other way out is to mark the holiday in a calendar. It is the best one, and it needs someone to keep the calendar.

## How long the alarm takes to learn the misfortune
Bands worked out from the recent past have a bad habit. If the fall goes on, it becomes the past.

```python rodar
past = [655, 655, 655, 655]
for week in range(1, 6):
    average = sum(past[-4:]) / 4
    ratio = 412 / average
    status = "ALERT" if ratio < 0.7 else "normal"
    print(
        f"week {week}: expected {average:.0f},",
        f"ratio {ratio:.2f}, {status}",
    )
    past.append(412)
```

```svg alt="Five weeks. What arrives is always 412. The limit starts at 459, falls to 416, 373, 331 and 288, and passes under 412 in the third week" legenda="The data did not improve: the limit came down to it. Red is an alert, grey is silence."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="20" y="24" fill="#facc15" font-size="15" text-anchor="start">limit: 0.7 of expected</text><text x="380" y="24" fill="#6aaeff" font-size="15" text-anchor="end">arrived: 412</text><path d="M30 97H384" stroke="#6aaeff" stroke-width="2" fill="none"/><rect x="28" y="97" width="52" height="113" fill="#7f1d1d" opacity="0.75"/><text x="54" y="202" fill="#e6edf3" font-size="15" text-anchor="middle">alert</text><text x="54" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">1</text><rect x="102" y="97" width="52" height="113" fill="#7f1d1d" opacity="0.75"/><text x="128" y="202" fill="#e6edf3" font-size="15" text-anchor="middle">alert</text><text x="128" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">2</text><rect x="176" y="97" width="52" height="113" fill="#334155" opacity="0.75"/><text x="202" y="202" fill="#a9b7c6" font-size="15" text-anchor="middle">silent</text><text x="202" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">3</text><rect x="250" y="97" width="52" height="113" fill="#334155" opacity="0.75"/><text x="276" y="202" fill="#a9b7c6" font-size="15" text-anchor="middle">silent</text><text x="276" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">4</text><rect x="324" y="97" width="52" height="113" fill="#334155" opacity="0.75"/><text x="350" y="202" fill="#a9b7c6" font-size="15" text-anchor="middle">silent</text><text x="350" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">5</text><path d="M54 64L128 94L202 124L276 153L350 183" stroke="#facc15" stroke-width="2" fill="none"/><circle cx="54" cy="64" r="5" fill="#facc15"/><circle cx="128" cy="94" r="5" fill="#facc15"/><circle cx="202" cy="124" r="5" fill="#facc15"/><circle cx="276" cy="153" r="5" fill="#facc15"/><circle cx="350" cy="183" r="5" fill="#facc15"/><text x="200" y="256" fill="#a9b7c6" font-size="15" text-anchor="middle">week</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M54 64L128 94L202 124L276 153L350 183"/></circle></svg>
```

Two weeks of warning, and silence. From the third on, 412 is within what is expected, because what is expected has moved to 412. **Every alert that learns from the recent past has an expiry date.** If nobody acts by then, the fault becomes the definition of normal.

Three defences: freeze the band while the alert is open; compare with the same month of the previous year as well; and show the time since the first warning, and not only today's state. This program comes back in "Break it on purpose", with a name and an address.

## Where to spend fifteen loads an hour
You can run 15 loads an hour, shared among three tables that change at very different rates. Intuition says to load more often the one that changes most. Measure each table by the fraction of time in which the copy equals the source, one of the measures of freshness in Cho and Garcia-Molina's study of copies of web pages [@cho2003].

```python rodar
from math import exp


def freshness(changes, loads):
    r = changes / loads
    return (1 - exp(-r)) / r


change = {"openings": 24, "prices": 6, "addresses": 0.2}
total = 15
plans = {
    "equal": {t: total / 3 for t in change},
    "proportional": {t: total * m / sum(change.values()) for t, m in change.items()},
    "spare the busiest": {
        "openings": 3,
        "prices": 10,
        "addresses": 2,
    },
}
for name, plan in plans.items():
    f = [freshness(change[t], plan[t]) for t in change]
    print(
        f"{name:21}",
        *(f"{x:.0%}" for x in f),
        f"average {sum(f) / 3:.0%}",
    )
```

The proportional split was the **worst**. All of them end up at 43%. Splitting equally gives 59%.

::: teorema Sharing in proportion to the changes never beats sharing equally
Each table $i$ changes at random, $\lambda_i$ times an hour, and is copied at regular intervals, $f_i$ times an hour. The mean freshness of a table is $F(r) = (1 - e^{-r})/r$, with $r = \lambda_i/f_i$. With the same total number of copies, the average of $F$ under the proportional split is less than or equal to that of the equal split.
:::

::: demonstracao
Right after a copy, the chance that it is still equal after a time $u$ is $e^{-\lambda u}$. The mean over an interval of length $1/f$ is $f\int_0^{1/f} e^{-\lambda u}\,du = (1 - e^{-r})/r$.

Changing the variable, $F(r) = \int_0^1 e^{-rs}\,ds$. Each $e^{-rs}$ is convex in $r$, and the integral of convex functions is convex.

Under the proportional split, every table has the same $r$, which is the mean change divided by the mean number of copies, $\bar{\lambda}/\bar{f}$. The freshness of all of them is $F(\bar{\lambda}/\bar{f})$. Under the equal split, table $i$ has $r_i = \lambda_i/\bar{f}$, and the mean of these $r_i$ is the same $\bar{\lambda}/\bar{f}$. By Jensen's inequality, the mean of $F(r_i)$ is greater than or equal to $F$ of the mean.
:::

The reason fits in a sentence: the table that changes 24 times an hour will be stale almost always, and the copies spent on it are missed by the others. The third split takes copies away from the busiest one and reaches 61%.

::: limite Before you take loads away from the busiest table
The measure treats "equal" and "different" as all or nothing, and gives every table the same value. If the one with openings decides appointments and the one with addresses decides nothing, the average of the three is the wrong question. Another possible measure is the mean **delay**, which grows for as long as the copy does not come. Put in weights, or a maximum age per table, and do the sum again.
:::

# linhas
## Lines 3 to 5: subtracting hours calls for a single clock
"Now minus the time of the sale" looks like the quiet part. Two traps live in it.

The first is mixing time zones. If the shop records 9:40 in Brasília time and the server thinks in universal time, the sale seems to be three hours older. The whole table is late, every day, by the same amount. A **constant, round** delay is almost always a time zone.

The second appears once a year, where clocks change in summer. In Lisbon, in the early hours of 29 March 2026, the clock jumps from 1:00 to 2:00.

```python rodar
from datetime import datetime
from zoneinfo import ZoneInfo

lisbon, utc = ZoneInfo("Europe/Lisbon"), ZoneInfo("UTC")
sale = datetime(2026, 3, 29, 0, 30, tzinfo=lisbon)
now = datetime(2026, 3, 29, 3, 30, tzinfo=lisbon)
wall = now.replace(tzinfo=None) - sale.replace(tzinfo=None)
elapsed = now.astimezone(utc) - sale.astimezone(utc)
print("by the clock on the wall:", wall)
print("time that went by:", elapsed)
```

The wall says three hours, and two went by. With a limit of two and a half hours, the alert would ring for nothing that night. In autumn the opposite happens: the clock goes back, an hour repeats itself, and a real delay may slip through. Notice that both dates in the program **have a time zone**, and even so only the conversion to universal time gives the right answer.

The rule for storing instants is to use universal time. The rule for **scheduling** is another one: the load that has to be ready at people's eight o'clock should be set in their time zone. Otherwise, for half the year, the eight o'clock report arrives at nine.

## Line 4, once more: which column is the time of the fact?
Every sales table has more than one time. The short part warned you to use that of the fact. In practice, the handiest column is that of the load, and even the manuals use it. The dbt page on sources, read on 30 December 2026, gives as its example of a column for measuring freshness `_etl_loaded_at`, whose name says exactly that [@dbtorigens, section Source data freshness]. Whoever copies the example measures whether the load ran.

That may be what you want. But do not call it freshness of the data. One way not to fool yourself is to write the full name on the dashboard:

| Column | What its age means |
|---|---|
| time of the sale | how long ago the last fact we know of happened |
| time recorded at the source | how long ago the source noted something |
| time of the load | how long ago our program wrote |

The three differences between them locate the delay. Recent sale and old load: the problem is ours. Recent load and old sale: the problem is before us, or nobody bought anything.

## Lines 6 and 7: the same band is slack for one table and hysterical for another
The band from 0.7 to 1.3 suits a table with 200 rows. Will it suit one with ten? Suppose the facts arrive at random, with no fault at all, and count on how many days the ratio leaves the band.

```python rodar
from math import exp, lgamma, log


def outside(mean):
    inside = 0.0
    for k in range(round(mean * 2) + 40):
        if 0.7 * mean <= k <= 1.3 * mean:
            inside += exp(k * log(mean) - mean - lgamma(k + 1))
    return 1 - inside


for mean in (10, 50, 200, 1000):
    print(
        f"{mean:5} rows a day: {outside(mean):.2%}",
        "false alarms",
    )
```

```svg alt="Four tables. The normal swing goes from 0.05 to 1.95 with ten rows, from 0.58 to 1.42 with fifty, from 0.79 to 1.21 with two hundred, and hardly at all with ten thousand. The fixed band is the same in all of them" legenda="Where the bar leaves the green band, there are false alarms. Where it is a thin line in the middle, faults pass in silence."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><rect x="16" y="92" width="368" height="53" fill="#123a2e"/><path d="M16 118H384" stroke="#a9b7c6" stroke-width="2" fill="none" stroke-dasharray="4 4"/><rect x="52" y="35" width="28" height="167" rx="4" fill="#6aaeff"/><text x="66" y="228" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">10</text><rect x="142" y="81" width="28" height="75" rx="4" fill="#6aaeff"/><text x="156" y="228" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">50</text><rect x="232" y="99" width="28" height="37" rx="4" fill="#6aaeff"/><text x="246" y="228" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">200</text><rect x="322" y="115" width="28" height="5" rx="4" fill="#6aaeff"/><text x="336" y="228" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">10,000</text><text x="200" y="250" fill="#a9b7c6" font-size="15" text-anchor="middle">rows per day</text><text x="110" y="276" fill="#34d399" font-size="15" text-anchor="middle">■ the band from 0.7 to 1.3</text><text x="306" y="276" fill="#6aaeff" font-size="15" text-anchor="middle">■ chance, 3 deviations</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M66 39V197"/></circle></svg>
```

With ten rows a day, one normal day in every four fires the alert. With 200, hardly ever. The cause fits in one sum. In counts made at random, the deviation is the root of the mean, $\sqrt{\mu}$. Divided by the mean, it becomes $1/\sqrt{\mu}$: 32% for ten rows, 7% for two hundred, 1% for ten thousand. **The band in percentages needs to shrink as the table grows.** For the one with ten thousand, losing 20% of the rows is a disaster, and 0.8 is inside the band.

A band that follows the size is $\mu \pm 3\sqrt{\mu}$: from 1 to 19 for ten rows, and from 9,700 to 10,300 for ten thousand. Treat it as the **least** slack you can allow. Real sales vary more than pure chance, because it rains, there are promotions and wages arrive on a certain day. Tu and others looked at the problem from another side: for loads that vary a great deal, the row count is a poor watchman, and another measure of the same table serves better [@tu2023, p. 2].

For the small table, add days together. Ten rows a day are 70 a week, and a bad week shows more clearly than a bad Tuesday.

## Lines 8 and 12: comparing names is the beginning
The list of columns in alphabetical order catches the one that vanished and the one that arrived. The type is missing. And it remains to decide what counts as a change: a **new** column hardly ever breaks those who read by name, and a column that **leaves** almost always breaks someone. An alert that shouts equally in both cases teaches the team not to read. What to do in each case, and the change that no list of columns can see, are in [aula:evolucao].

One precaution belongs to the alarm alone. Keep the **agreed** list by hand, with a date and an author, and not yesterday's. Whoever compares with yesterday is warned once, on the day of the change. The next day, yesterday is already wrong, and the silence returns. It is the same bad habit as the band that learns.

## Lines 10 and 11: how many alarms your team can hear
Suppose 150 tables, with the three alerts, checked once a day. That is 450 checks. With 1% false alarms on each, that is 4.5 a day, with nothing broken.

Now suppose that on an ordinary day three checks have a real fault, and that the alerts catch two. There are 6.5 warnings, and two matter: **three in every ten**. Whoever receives that for a month learns that a warning is usually nothing, and is right.

To improve the proportion there are three levers, in order of cost. **Group**: if the source has stopped, send one warning with its 12 tables, and not 36. **Sharpen the question**: 0.2% false alarms instead of 1% brings it below one a day. **Watch less**: a table nobody uses does not need an alert. The team at Meta that abandoned its first warning system because of too many false alarms is in [aula:sdcontrato].

There is a common idea worth doubting: that people "get used to it" with time. Jessica Ancker and others followed 112 primary care clinicians, from 2010 to 2013, who received reminders in the electronic health record. Acceptance fell by 30% with each extra reminder in the same consultation, and by 10% when the share of repeated reminders rose by five points. **New** reminders, however, did not lose force as time went by [@ancker2017]. The article itself cites another study in which the response fell week by week. It is healthcare, in consultations, and not a data screen. The useful clue: **repetition and accumulation** tire people more than age does. One warning per problem, and not one per day.

# quebre
## Two routes, two delays, and nobody comparing
The monitor in the short part measured the time of the program. See what happens when nobody measures any time at the way out.

The New York Stock Exchange sent prices by two kinds of route. One was paid for, straight to customers. The other went to the public tape, which everyone reads. The rule forbids delivering to the customer first. In 2012, the regulator concluded that this had happened, at different times, between 2008 and 2011 [@sec2012, p. 3].

One of the causes was a fault in the program that fed the tape, visible when the volume rose. On 6 May 2010, a day when the market fell sharply, some of the servers were still running the faulty version. In two five-minute periods, the average delay on them was about 3.7 and 5.3 seconds. On the paid routes, less than 2 and 16 thousandths [@sec2012, p. 7].

Read it with the lesson's vocabulary. Freshness existed, in two places, with very different values. What was missing was **someone comparing**. The order says that neither the business units nor the compliance department systematically followed the speed of one route against the other. And the exit times of each message were recorded and, as a rule, deleted after three days, to free disk space. That made it hard to know when there had been a delay, and how long [@sec2012, p. 8].

::: limite What you should not conclude
The order itself states that these delays began after the fall and **did not cause it** [@sec2012, p. 7]. It is a settlement between the regulator and the exchange, and tells the case through the eyes of those who supervise. Only some periods were examined, because the records no longer existed.
:::

Two low-cost lessons. When the same data leaves by two doors, compare the doors. And keep the times of passage for longer than seems necessary: they are small, and they only become important afterwards.

## The odd value was the news
There is a famous story about data alerts: a satellite is said to have seen the hole in the ozone layer, and the program to have thrown the numbers away because they were too low. It circulates in books. It is worth checking with those who were there, remembering that those who were there have a side as well.

Bhartia and McPeters, of the NASA team, tell it like this. The program worked out ozone from known profiles, from 200 to 650 units. Whatever fell far outside that range could not be calculated reliably, and was **flagged**. When the data from the Antarctic spring of 1983 was processed, that caused a large rejection there. According to them, the team noticed the problem within hours and analysed it within days [@bhartia2018, p. 339].

The delay came from elsewhere. The processing was running almost nine months behind real time, and the October 1983 data was not processed until June 1984 [@bhartia2018, p. 336]. The ground station used for checking showed values that disagreed with the satellite, and that were later withdrawn [@bhartia2018, p. 337-338]. A British team published first, in May 1985.

Both versions teach the same thing, and the second teaches more. The range "from 200 to 650" was written with the world as it was known. **A range alert says that the value does not fit what we have seen so far. It does not say whether what is wrong is the value or what we have seen.** What saved the day was having people who looked at the rejections. How many rows did your rule flag yesterday, and who read them?

## The lunch that did not turn up
The network of public canteens of Porto Velame, the people and the numbers are fictional.

There are six sites, with lunch at a low price. Tainá looks after the data. When the count from a site leaves the band, the department's dashboard repeats the last accepted value, with an asterisk, until someone checks. The rule is hers, and it was born for a good reason: the year before, a truncated file had made the Cais site appear with zero lunches, and the news got about.

One Tuesday in May, Cais sent 412. The usual figure was 655. The ratio, 0.63, fired the volume alert. The dashboard showed 655*.

Tainá asked for the file again. It came back the same. She wrote to Dirce, who coordinates the site, and got one line: "The number is right. Come and see the door". With five other tickets open, Tainá noted "waiting" and moved on.

On the sixth day, the one who telephoned was Benício, an adviser at the department. The budget meeting would be in three days. "Leave it on hold. You don't publish a number under suspicion." There was nothing dirty in the request. Two years earlier, a false fall had cost two kitchen jobs, and nobody gave them back when the error was found.

Tainá went to the door on the eighth day. Since the beginning of the month, the entrance had been asking for a registration with proof of address. The order had come from the department itself. Dirce showed her the kitchen's notebook: the food prepared had fallen by the same proportion. Two witnesses that do not talk to each other, the turnstile and the pot, said 412.

**No data was missing. People were missing.** Someone who sleeps in the street or stays with friends has no proof of address.

```svg alt="The dashboard repeats 655 with an asterisk. The turnstile counts 412 and the kitchen fell by the same proportion. The alert says only that it is different" legenda="The turnstile and the kitchen do not copy each other. When both agree against the dashboard, look for what changed in the world."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="10" y="16" width="120" height="74" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2" opacity="1"/><text x="70" y="42" fill="#e6edf3" font-size="15" text-anchor="middle">the dashboard</text><text x="70" y="72" fill="#fb8b8b" font-size="20" text-anchor="middle" font-weight="700">655*</text><rect x="140" y="16" width="120" height="74" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="200" y="42" fill="#e6edf3" font-size="15" text-anchor="middle">the turnstile</text><text x="200" y="72" fill="#34d399" font-size="20" text-anchor="middle" font-weight="700">412</text><rect x="270" y="16" width="120" height="74" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="330" y="42" fill="#e6edf3" font-size="15" text-anchor="middle">the kitchen</text><text x="330" y="72" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">same fall</text><rect x="90" y="122" width="220" height="56" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" opacity="1"/><text x="200" y="145" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">the alert:</text><text x="200" y="167" fill="#e6edf3" font-size="15" text-anchor="middle">“it is different”</text><path d="M200 92V120" stroke="#a9b7c6" stroke-width="2" fill="none"/><rect x="20" y="208" width="150" height="40" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2" opacity="1"/><text x="95" y="234" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">fault?</text><rect x="230" y="208" width="150" height="40" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="305" y="234" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">change?</text><path d="M150 180L110 206" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M250 180L290 206" stroke="#a9b7c6" stroke-width="2" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M200 92V122V178L290 206"/></circle></svg>
```

By then, the dashboard had shown nine days of lunches that nobody ate: 243 a day, 2,187 in all. And the sum in the previous section was running against them. Since the band uses the last four Tuesdays, two weeks of accepted numbers would be enough for 412 to become the normal figure, and for the alert to fall silent with the door still closed.

### What each of them had to lose
**Dirce** was carrying out an order that she could see working badly, and had said so in a single line, by message. **Benício** wanted to protect the cooks from a mistaken cut. If the number was true, the cut became more likely, and he could not see how to tell both things in five minutes of a meeting. **Tainá** had a rule made for file errors, which was now hiding a decision by the department. Admitting that meant admitting that the dashboard had lied with an asterisk.

She wrote down three ways out:

| Way out | What it protects | What it costs |
|---|---|---|
| Keep 655* until after the meeting | The cooks, for three days | The department decides with a number that Tainá knows to be false |
| Publish 412, with no comment | The truth of the number | Whoever reads it concludes that the neighbourhood needs the service less |
| Publish 412, with the check and the change at the door on the same line | The number and the probable reason | It exposes the department's order in front of the person who signed it |

It was the third. The line said: "Cais: 412 a day since 5 May, against 655. Checked with the kitchen. The fall began on the day the proof of address came into force. We do not know how many people stopped coming because of it". Tainá sent it to Benício the day before, with a telephone call first. **Nobody should find out in public what you already knew in private.**

The price came. Benício went two weeks without answering her. The extension of the Cais kitchen, which was on the agenda, was postponed. The demand for proof of address was dropped in June, and in July the site was serving 590, and not 655: some of the people did not come back. And Tainá had to write, in the dashboard's history, that the nine days with an asterisk were wrong.

The rule changed in three places. The repeated value lasts **one day at most**; after that, the dashboard shows what arrived, marked "not checked". Every volume alert asks for a second count, one that does not come from the same system. And the message to the person in charge went from "problem with the file?" to "what changed there?".

### The question that assumes the answer
Look at Tainá's first request: "send the file again". It had already decided that the fault lay in the file. The alert says "it is different", and the mind completes it with "it is wrong". The satellite case has the same shape. There too a second measurement was needed, from another place, to decide between the instrument and the world, and it was the **lack** of one that cost months.

The opposite exists as well, and it is more common than the scene suggests. On most days, 63% of the rows really is a truncated file. The rule of holding the number back was not foolish: it had been written to avoid a repeat of the previous year's embarrassment. The mistake was having no deadline.

::: exercicio The message the day before
You look after the data for a network of nurseries. Attendance at one site fell from 90 to 58, and the alert held the number back. The head of the site confirms: the roadworks closed the bus stop. The network coordinator is presenting tomorrow and asks you "not to touch that now". Write the message to him, in up to seven sentences, and say what you publish.
:::

::: solucao
One version: "Rogério, attendance at the Jatobá site is 58, and not 90. I checked it against the meals list, which fell equally. The head links the fall to the closing of the bus stop, on the 3rd; it is the most likely explanation, and we have not proved it yet. I know the presentation is tomorrow, and that is why I am writing today. If the 90 appears, someone may conclude that the site is doing well, and the roadworks last another two months. I propose the line: 'Jatobá: 58, checked; bus stop closed since the 3rd'. I can be on the telephone at eight to help with the answer." What is published is 58, with the note.

**Marking, from 0 to 5.** Gives the right number in the first sentence (1). Shows the second witness (1). Separates what was checked from what is probable (1). Recognises his problem and warns him before the meeting (1). Publishes the number with the reason, without waiting for permission to correct something known to be false (1).
:::

**One step up.** A specialist designs the alert to ask "what changed?", and gives a deadline to every number held back. Whoever runs the place reads the episode in another way: the department took a decision at the door of a canteen and only learnt of the effect because a data analyst went there. Nobody had agreed which number to watch after the change. And Benício's fear had a cause that was not his own: there, a bad number tended to become a cut before it became a question. As long as that is so, there will always be someone asking for an asterisk.

## When not to alert
- **Nobody acts.** If the answer to the warning is "I'll look tomorrow", send a summary once a week.
- **The source is still being born.** In the first few weeks, record and do not warn. The past does not exist yet.
- **The day is known to be different.** A holiday, a stocktake, an announced strike. Mark it beforehand, with an end date, and with the name of whoever marked it.
- **The data is used once a month.** Check it the day before it is used.

# agora
## Three alerts for a table of your own, in an afternoon
1. **Who uses it, and when.** Write down the time at which old data gets in the way. The limit comes from there, and not from the load's clock.
2. **Add up the chain.** For each stage, the interval plus the duration. If the sum exceeds the limit in step 1, no alert will repair it: the chain has to change.
3. **List the expected sources.** By hand, with names. Measure the age of each one and show the worst.
4. **Choose the band by the size.** Start with $\mu \pm 3\sqrt{\mu}$ and widen it with what the history shows. Mark the holidays.
5. **Store the agreed schema**, with a date and an author.
6. **Write the message.** What changed, since when, who is affected, which second count to look at.
7. **Test the alarm.** Stop the load on purpose in a rehearsal environment. An alarm that has never rung has not been tested.

Step 6 takes longer than the others, and it is what people will read at six in the morning.

## Exercises, from the alert to the proof
::: exercicio 1. Which of the three rings?
Say which alert from the short part fires, if any: (a) the load runs and reads yesterday's file, with 200 rows; (b) today's file arrives twice; (c) the column `value` goes from pounds to pence; (d) one of the ten shops stops sending, and it makes 8% of the sales; (e) someone records a sale dated 2062.
:::

::: solucao
(a) Freshness, because the newest sale is yesterday's. (b) Volume, on the upper side: ratio 2. (c) None. The name and the type are the same, and so is the quantity. (d) None: the ratio is 0.92 and the other shops keep the tip new. Only the age by shop shows it. (e) None, and worse: the freshness alert is blind until 2062. Count the dates in the future.
:::

::: exercicio 2. The dashboard's promise
A collection runs every 30 minutes and takes 10. The clean-up runs every 60 and takes 15. The dashboard refreshes every 15 and takes 5. (a) What is the limit on the worst age? (b) The management asks for "one hour at most". Which single change helps most? (c) Is it enough?
:::

::: solucao
(a) $40 + 75 + 20 = 135$ minutes. (b) Changing the clean-up, which accounts for 75. If it runs every 15 minutes, with the same duration, its share falls to 30, and the sum to 90. (c) No. Chaining is missing: if the clean-up starts when the collection finishes, and the dashboard when the clean-up finishes, the intervals of 60 and 15 stop counting, and the sum becomes $30 + 10 + 15 + 5 = 60$. It reaches the limit with no slack at all. The honest answer to the management is "one hour when all goes well", or a more frequent collection.
:::

::: exercicio 3. The bookshop's silence
A bookshop open 10 hours a day sells, on average, 4 books an hour. (a) What limit on silence, in opening hours, rings for nothing once in a thousand? (b) On Mondays it sells 1 an hour. What happens to the limit in (a)? (c) The system went down at 11:00 on a Monday. Which signal would warn sooner?
:::

::: solucao
(a) $6.9/4 \approx 1.7$ hours. (b) On a normal Monday, the chance of 1.7 hours without a sale is $e^{-1.7} \approx 18\%$. The alert would ring for nothing several times that day. It needs a limit per day of the week: 6.9 hours on Mondays. (c) With a 6.9-hour wait, only near closing time. The last run that finished well, or a test row every 15 minutes, warns within half an hour.
:::

::: exercicio 4. The band that grows with the table
A table has 2,500 rows a day, and the variation is that of chance alone. (a) Which band covers three deviations? (b) How many rows can go missing without the 0.7 to 1.3 rule noticing? (c) Your history shows a deviation of 150, and not 50. Which band do you use, and what does that 150 tell you?
:::

::: solucao
(a) $\sqrt{2500} = 50$. From 2,350 to 2,650. (b) Up to 750. (c) From 2,050 to 2,950, by the history. A deviation three times that of chance says that there are causes inside it: day of the week, promotions, weather. Separate by day of the week and do it again. If the deviation falls to near 50, you have gained an alarm three times more sensitive without buying anything.
:::

::: exercicio 5. Prove it: a single live source hides them all
A table receives from $n$ sources, and each one stops with probability $p$ on a given day, unrelated to the others. The alert uses the newest sale in the whole table. (a) With what probability is some source stopped while the alert stays silent? (b) Work it out for $n = 20$ and $p = 0.01$. (c) What happens as $n$ grows?
:::

::: solucao
(a) The alert rings only if **all** of them stop, with probability $p^n$. At least one has stopped with probability $1 - (1-p)^n$. There is a stopped source and silence with probability $1 - (1-p)^n - p^n$.

(b) $1 - 0.99^{20} - 0.01^{20} \approx 18.2\%$. Almost one day in every five.

(c) The first term takes the chance to 1, and $p^n$ goes to zero. The more sources the table brings together, the more likely it is that one has stopped, and the less likely that the tip will tell. **Joining sources makes the tip alert worse in both directions.** If the stoppages come from a common cause, the sum changes, and the alert improves: in that case, all of them stop together.
:::

## A qualifying case: the hills and the siren
::: exercicio 6. Forty rain gauges
The fictional Civil Defence of Serra do Caju receives data from 40 rain gauges. If a great deal of rain falls in a short time, a siren warns two hillside districts. The decision needs data no more than **30 minutes** old. Made-up facts:

1. To save the battery, the gauge transmits only **when it rains**.
2. Transmission happens every 15 minutes and takes 2. The joining of the data runs every 30 and takes 3. The screen refreshes every 10 and takes 1.
3. The alert "gauge with no data for 24 hours" used to ring for 35 of the 40 on dry days. It was switched off in June.
4. Six gauges have sent nothing for 40 days. It is the dry season.
5. A resident, dona Lurdes, notes the rain in a measuring glass and telephones when it passes a certain line.
6. The coordinator wants to show the mayor one number: "98% of the gauges on the air".

Write an opinion of up to two pages: what is known about the six; whether the chain keeps to the 30 minutes; the alerts you would set; what to tell the mayor; and what you would do before the first rain.
:::

::: solucao A defensible answer, with comments
**The six.** Nothing is known. Silence means "it did not rain" or "it broke", and the gauge was designed so that the two look the same. The same goes for the other 34. The fault lies in the design of the device, and not in the 24-hour limit.

**The chain.** $17 + 33 + 11 = 61$ minutes in the worst case, twice what is allowed. The joining accounts for more than half. If it runs as soon as a transmission arrives, and the screen straight after, the sum falls to $15 + 2 + 3 + 1 = 21$. It fits, with nine minutes to spare.

**The alerts.** *Life:* each gauge sends one row a day, "here I am, zero rain, battery so much". A day without it calls for a visit. It costs a little battery, and it is the best money on the list. *In the rain:* if one gauge records heavy rain and both its neighbours are mute, warn. *Chain:* time of the last joining that finished well, with a limit of 10 minutes. No volume alert: in the dry season the count is zero, and in a storm it is enormous.

**The mayor.** "98% on the air" has no basis: nobody has measured it, and the alert that would have measured it was switched off. In its place: "we do not know how many of the 40 work. We are going to visit all of them by such a date, starting with those that serve the two districts with the siren". It is worse to hear, and it is what makes it possible to ask for the money.

**Before the rain.** Visit the six and the hillside ones, with water and a glass: pour, and see whether the screen changes, counting the minutes. Test the siren. And make an arrangement with dona Lurdes: she is a second witness, with a direct telephone line and someone on duty to answer. Recognise her work, and do not make her a district's only defence.

**A change of mind** would come if the daily row ran the battery down before the end of the season. Then it would be worth replacing the row with a round of visits, every month.

**Another answer that stands up:** until the gauges are checked, sound the siren on the weather forecast. There will be false alarms, and the opinion has to say how many are acceptable and who explains them to the districts.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Silence | Declares the six broken, or fine | Says that nobody knows | Shows that it applies to all 40 |
| Chain | Looks only at the 15 minutes | Adds up to 61 | Finds the stage and does the sum again |
| Alerts | Turns the 24-hour one back on | Asks for a sign of life | Compares neighbours during the rain |
| The number | Repeats 98% | Refuses | Writes the sentence that replaces it |
| People | Ignores dona Lurdes | Thanks her | Gives her a role with a limit |

## A study that fits in two months
**Question.** How many volume alerts are a fault in the data, and how many are a change in the world?

**Method.** Record every volume alert for eight weeks. For each one, look for a second count, from another system, and classify it: fault, real change, false alarm, no conclusion. Two people classify without talking to each other.

**Data.** The share of each kind, with an interval; the time until it was classified; and the first sentence written by whoever dealt with it.

**Threats.** Not all data has a second count, and those that do may be the best looked after. The classification may follow whatever is most convenient. Eight weeks do not see the year.

**What would change.** If hardly any turned out to be a real change, the rule of holding the number back for longer would gain strength.

# lembrar
## What is proof, what was measured and what is a choice
| Statement | What kind it is |
|---|---|
| In a chain, intervals and durations add up in the worst case | proved in this lesson |
| Three deviations with four weeks ring for nothing 7.5% of the time | proved for normal, independent data, and simulated |
| Sharing loads in proportion to the changes does not beat an equal split | proved, for the fraction of time up to date and equal weights |
| A control chart of individual values needs about 300 values | worked out by Quesenberry [@quesenberry1993] |
| Repeated and accumulated reminders are less often accepted | measured in 112 health professionals [@ancker2017] |
| The alert should ask "what changed?" | the lesson's choice |

**How far we read.** Of the 11 works in this lesson, three were read only in the abstract: Bouzeghoub, Cho and Garcia-Molina, and Quesenberry. The text says of them only what the abstract says. The sums that support the central arguments were done again here.

::: debate A limit written by hand or learnt?
**Learnt.** Tu and others program the limits from the history of each load and, on data from Microsoft, do better than the fixed settings of well-known tools, which let many faults through [@tu2023, p. 8-9]. It is the authors assessing their own method. With thousands of tables, nobody writes limits one by one.

**By hand.** The freshness limit comes from a decision, "at six the oven is lit", and no history knows it. And the learnt limit accepts a fall that lasts, as at Cais.

**The lesson's position.** Learn the volume band, with the past frozen while there is an open alert. Write the freshness limit and the schema by hand. The quantity is a habit of the source. The deadline and the format are an agreement between people.
:::

## Open questions
::: aberto A limit that can tell a fault from the world
The methods we read learn what is different, and not why. **How to investigate:** attach to each alert a second, cheap source, such as the till's sales or the kitchen's sheet, and measure how often the pair gets the cause right. **Threat:** the second source may copy the first, and agree because of that.
:::

::: aberto Which age to show to the reader?
Bouzeghoub pointed to open research problems in evaluating freshness as early as 2004 [@bouzeghoub2004]. One question is still on the table of anyone who builds dashboards: with ten sources of different ages, do you show the worst, the mean or all ten? **How to investigate:** the same decision, three screens drawn at random, and counting errors. **Threat:** in a test, people look at the label with more attention than on an ordinary Tuesday.
:::

::: aberto Do new alarms wear people out or not?
Ancker's study found no loss of force with time, and cites another that did [@ancker2017]. **How to investigate** it in data: follow new alerts for six months, counting how many are opened within an hour. **Threat:** the team improves the table, the alerts become rarer, and the response changes because of that.
:::

## What would make this lesson change its advice
- Sources that sent a sign of life by default: the silence alert would lose its reason to exist.
- Evidence that wide limits let through more harm than false alarms cause.
- A method that separated a fault from a real change without asking anyone.

## For Monday
1. Of all the sources of this table, which is the oldest right now?
2. Is there any date in the future?
3. What is the sum of the intervals and the durations, from the source to the screen?
4. If the number is on hold, since when, and who is waiting?
5. Who, outside the system, could say that the odd number is right?

The sentence to keep: the alarm knows that something is different. Whether it is wrong, someone has to go to the door and look.
