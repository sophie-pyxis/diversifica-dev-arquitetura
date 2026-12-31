# ideia
## The data is neither batch nor stream; it is the program that is one or the other
Sales from a fair that is already over have an end. Sales from a shop that is open do not. Akidau and colleagues propose different words for this: a **bounded** and an **unbounded** set. And they reserve *batch* and *streaming* for the way of running. The reason is practical: data with no end has been processed by rounds of batches for as long as it has existed, and a good streaming engine processes data with an end [@akidau2015, p. 1794].

::: definicao Three ways of cutting time
- **Batch:** the program wakes up, reads a closed set, writes and finishes. The next round is another run.
- **Short batches:** the program stays on and repeats the cycle at intervals of seconds or minutes. Each cycle is still a closed set.
- **Continuous streaming:** the program stays on and treats each record as it arrives, without waiting for the end of a set.
:::

Akidau and colleagues go further: well-made engines of all three kinds can give the same degree of correctness. What is left to choose is delay and cost [@akidau2015, p. 1793]. Keep that sentence for the meeting in which someone defends streaming "because it is more accurate".

## This lesson's question is more than a hundred years old
In February 1913, a factory magazine published a short article with a direct title: how many parts to make at once. Ford Harris saw two opposing forces. Setting up the machine costs the same for ten parts or for a thousand, and that calls for large batches. A part standing idle is money standing idle, and that calls for small batches. He showed how to find the size in between; we read the abstract of the reprint [@harris1990].

Replace "setting up the machine" with "starting the cluster, opening connections and publishing the table". Replace "idle part" with "sale nobody can see yet". It is the same sum, and "Watch it run" works it out.

## The wall between short batches and streaming is getting thinner
In 2013, Zaharia and colleagues proposed treating a stream as a series of small, deterministic batches. The argument was not only speed. If each piece is a repeatable calculation, a machine that goes down recovers by having pieces redone in parallel on the others. The price was a delay of half a second to two seconds, and they left out, on purpose, uses that need less than a few hundred milliseconds [@zaharia2013, p. 2 of the PDF].

In December 2026, the documentation of Spark 4.3 brings both things into the same program. The default mode is still short batches. A second mode, created in version 4.1, processes record by record under the same code, and in 4.3 it began to accept the first operations with state, such as sums by group [@sparktempo]. The choice is turning into a parameter. The sum that decides it is still yours.

## Neighbours that live in other lessons
- **What each step of speed is worth**, compared with the one before: [aula:quasereal].
- **When to close a period if data may still arrive**: [aula:marca] and [aula:tempo].
- **One program or two, for the present and the past**: [aula:kappa].
- **Starting by the clock or by the arrival of data**: [aula:agendadado].
- **Fetching only what changed**: the next lesson, [aula:incremental]. A batch can read everything or only what is new, and that is a different decision.

# imagine
## The sink gets the trade right and hides three sums
The washing-up shows the essential well: letting it pile up saves trips, and the one who pays is the glass that waits. Three things are left out.

**Hot water.** Heating the water costs the same for one glass or for thirty. It is this fixed cost that makes piling up worthwhile. If the water already runs hot, piling up loses almost all its appeal.

**The pile has a limit.** One night without washing fits into the next day. Three nights without washing do not fit into one. A batch that fails pushes work onto the next, and there may come a point at which the sink never empties again.

**Does anyone need the glass?** If the house is asleep, washing straight away helps nobody. The value of hurrying lies with whoever uses it, and not with whoever washes.

# preveja
## "The average delay is three and a half minutes, so nobody waits long"
A batch every 5 minutes, which takes 1 minute to run, has an average delay of 3.5. One every 15 has 8.5. It looks as if both meet a limit of 10 minutes.

::: experimento The average meets the deadline, and the people do not
Events arrive at any point of the interval with the same chance. Place a bet: with a 15-minute batch, what share goes over 10?
```python rodar
def past_deadline(interval, deadline, run=1):
    share = 1 - (deadline - run) / interval
    return max(0.0, min(1.0, share))


print("interval | average delay | goes over 10 min")
for i in (5, 9, 15, 60):
    average, late = i / 2 + 1, past_deadline(i, 10)
    print(f"{i:8} | {average:13.1f} | {late:16.0%}")
```
:::

Forty per cent. The event that arrives right after the cut waits the whole interval plus the processing. Anyone who promises "within 10 minutes" needs to look at the worst case, $I + p$, and not at the average, $I/2 + p$.

## "The more I update, the fresher it stays"
False when the updates compete for a queue. A sensor sends readings; a program treats one at a time. If the sensor sends too many, the screen shows readings that are right and old, because each one waited for those before it.

Kaul, Yates and Gruteser gave a name to what matters here: the **age of information**, the time since the birth of the newest data you hold. They showed that there is a sending rate that minimises it, and that it is neither the one that uses the machine to the full nor the one that gives the shortest wait in the queue; we read the abstract [@kaul2012]. For the queue studied most, with arrivals and service at random, the best is to keep the machine busy 53% of the time [@yates2020, p. 7].

::: experimento The screen gets older when you send more
A reading takes 1 second on average to be treated. The right-hand column is the published formula. On which line is the age lowest?
```python rodar
import random


def average_age(rate, updates=20_000):
    draw = random.Random(11)
    arrived = free = area = 0.0
    previous = seen = start = None
    for _ in range(updates):
        arrived += draw.expovariate(rate)
        free = max(free, arrived) + draw.expovariate(1)
        if previous is None:
            start = free
        else:
            a, b = seen - previous, free - previous
            area += (b * b - a * a) / 2
        previous, seen = arrived, free
    return area / (seen - start)


print("busy | measured age | formula")
for r in (0.2, 0.4, 0.53, 0.7, 0.9):
    formula = 1 + 1 / r + r * r / (1 - r)
    print(f"{r:4} | {average_age(r):12.1f} | {formula:7.1f}")
```
:::

With the machine 90% busy, the screen is almost three times older than at 53%. The way out is not always a bigger machine. If only the last value matters, as with a thermometer, discard the ones left behind. If each one matters, as with a payment, you cannot discard, and the queue is the price.

## "Streaming has no delay"
It has, and it varies with the load. Karimov and colleagues measured three engines with the same care and defined a **sustainable** throughput, the one at which the queue does not grow. Close to it, the short-batch engine had a higher and much steadier average delay. The other two swung more [@karimov2018, p. 6 of the arXiv version]. These are versions from 2018, and the position of each has changed. The way of asking is still good: what is the delay in the worst minute, with the load of the peak day?

# rodar
## The age of the data has the shape of a saw
Look at a screen fed by batches. Right after a batch, it shows data that is $p$ minutes old, the length of the processing. From then on, it ages one minute per minute, until the next batch arrives.

::: teorema Average age and maximum age of a batch
Batches start every $I$ minutes; each one reads everything that exists at that instant and publishes $p$ minutes later, with $p \le I$. The age of what the screen shows goes from $p$ to $I + p$, and its average over time is $I/2 + p$. The average delay of the events, if they arrive uniformly, is the same number.
:::
::: demonstracao
The batch that started at $t$ is published at $t + p$, when its newest data has age $p$. The next is published at $t + I + p$. In that stretch of length $I$, the age grows in a straight line from $p$ to $I + p$, and the average of a straight line is the average of its start and end: $(p + I + p)/2 = I/2 + p$.

An event that arrives $u$ minutes after a cut waits $I - u$ until the next one, plus $p$. With $u$ uniform between 0 and $I$, the average of $I - u$ is $I/2$.
:::

```svg alt="Sawtooth chart: the age rises in a straight line and drops at each published batch; the average lies in the middle" legenda="Follow the dot. The age never falls below the length of the run. A promise to someone should look at the peak, and not at the dashed line."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M44 30V186H384" stroke="#64748b" stroke-width="2" fill="none"/><path d="M44 164L124 76L124 164L204 76L204 164L284 76L284 164L364 76" stroke="#6aaeff" stroke-width="3" fill="none"/><path d="M44 120H376" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><rect x="144" y="110" width="62" height="20" fill="#0f1419"/><text x="175" y="125" font-size="15" fill="#facc15" text-anchor="middle">average</text><text x="376" y="66" font-size="15" fill="#fb8b8b" text-anchor="end">worst: interval + run</text><text x="130" y="182" font-size="15" fill="#34d399">batch published</text><text x="214" y="212" font-size="15" fill="#a9b7c6" text-anchor="middle">time of day</text><text x="10" y="20" font-size="15" fill="#a9b7c6">age of what the screen shows</text><text x="214" y="234" font-size="15" fill="#e6edf3" text-anchor="middle">each batch drops the age; time raises it</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M44 164L124 76L124 164L204 76L204 164L284 76L284 164L364 76"/></circle></svg>
```

The lesson's numbers come from there. The hourly batch, with 5 minutes of processing, gives $30 + 5 = 35$. The 5-minute one, with 1.5, gives $2.5 + 1.5 = 4$.

## The best interval comes out of a square root
The lesson compared three ready-made options. You can ask in another way: if the interval can be anything, which is the best?

::: teorema The interval that costs least
In a period of $M$ minutes, each run costs $K$, and each minute of average delay costs $V$ over the whole period. The cost that depends on the interval is
$$ C(I) = K\,\frac{M}{I} + V\,\frac{I}{2} $$
It is lowest at $I^* = \sqrt{2KM/V}$, and there the two terms are equal. Using an interval $k$ times larger or smaller than the best multiplies this cost by $\frac{1}{2}\left(k + \frac{1}{k}\right)$.
:::
::: demonstracao
Call the two terms $a$ and $b$. Their product, $a \cdot b = KMV/2$, does not depend on $I$. Since $(\sqrt a - \sqrt b)^2 \ge 0$, we have $a + b \ge 2\sqrt{ab}$, with equality only when $a = b$. Solving $KM/I = VI/2$ gives $I^*$.

With $I = kI^*$, the first term is divided by $k$ and the second is multiplied by $k$. Both were worth $C^*/2$, and the sum is $\frac{C^*}{2}\left(\frac1k + k\right)$.
:::

::: experimento Between the one-hour batch and the five-minute one there was another
The lesson's two batch options cost 2,400 and 5,000 in machine time per month, with 720 and 8,640 runs. Two equations give a fixed cost of 2,163.60 and about 33 pence per run. The program uses that and assumes 1.5 minutes of processing in every case.
```python rodar
from math import sqrt

MONTH = 30 * 24 * 60  # minutes in 30 days
FIXED, RUN = 2163.6, 0.3283  # taken from the lesson's two batches


def total(interval, minute, processing=1.5):
    machine = FIXED + RUN * MONTH / interval
    loss = 30 * minute * (interval / 2 + processing)
    return machine + loss


def best(minute):
    return sqrt(2 * RUN * MONTH / (30 * minute))


print("use   | interval | cost  | double | half")
for use, minute in (("stock", 10), ("fraud", 300)):
    i = best(minute)
    a, b, c = (total(k * i, minute) for k in (1, 2, 0.5))
    print(f"{use:5} | {i:4.1f} min |", f"{a:5.0f} | {b:6.0f} | {c:5.0f}")
```
:::

```svg alt="Three cost curves against the interval: runs fall, waiting rises, and the sum has a wide bottom near 10 minutes" legenda="Stock, with the lesson's made-up numbers, without the fixed cost. The bottom of the curve is wide: from 5 to 20 minutes, the cost changes little."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M44 24V200H384" stroke="#64748b" stroke-width="2" fill="none"/><path d="M44 73L55 87L66 99L78 110L89 119L100 128L111 136L122 143L134 149L145 154L156 159L167 164L178 167L190 171L201 174L212 177L223 179L234 182L246 183L257 185L268 187L279 188L290 190L301 191L313 192L324 193L335 193L346 194L357 195L369 195L380 196" stroke="#6aaeff" stroke-width="2" fill="none" stroke-dasharray="6 5"/><path d="M44 195L55 194L66 193L78 192L89 192L100 191L111 189L122 188L134 187L145 185L156 183L167 181L178 179L190 177L201 174L212 171L223 167L234 163L246 159L257 154L268 148L279 142L290 135L301 127L313 119L324 109L335 98L346 86L357 72L369 56L380 39" stroke="#f472b6" stroke-width="2" fill="none" stroke-dasharray="2 5"/><path d="M44 68L55 81L66 92L78 102L89 111L100 119L111 125L122 131L134 135L145 139L156 142L167 145L178 147L190 147L201 148L212 147L223 146L234 145L246 142L257 139L268 135L279 130L290 125L301 118L313 110L324 101L335 91L346 80L357 66L369 52L380 35" stroke="#facc15" stroke-width="4" fill="none" /><circle cx="200" cy="148" r="7" fill="#34d399"/><text x="200" y="132" font-size="15" fill="#34d399" text-anchor="middle">10 min</text><text x="60" y="176" font-size="15" fill="#f472b6">waiting</text><text x="380" y="178" font-size="15" fill="#6aaeff" text-anchor="end">runs</text><text x="92" y="44" font-size="15" fill="#facc15">sum</text><path d="M135 200v6" stroke="#64748b" stroke-width="2"/><text x="135" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><path d="M271 200v6" stroke="#64748b" stroke-width="2"/><text x="271" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><path d="M380 200v6" stroke="#64748b" stroke-width="2"/><text x="380" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">60</text><text x="214" y="243" font-size="15" fill="#a9b7c6" text-anchor="middle">interval, in minutes</text></svg>
```

For stock, a batch every 10 minutes would cost about 5,530, less than the 6,200 of the 5-minute one. The lesson was not wrong: it chose well among the options on the table. The sum shows that one was missing from the table. For fraud, the best batch would cost some 31,600, and streaming still wins, with 27,000.

The theorem's last sentence is the most useful at work. **Getting the interval wrong by a factor of two raises by 25% the part of the cost that depends on it.** And, since there is a root, getting the value of the minute wrong by a factor of four shifts the interval by only two. You do not need to know whether the minute is worth 8 or 12 pounds. You need to know whether it is worth 10 or 300.

::: limite What the root does not know
It assumes that the minute is always worth the same, that each run costs the same and that the run fits inside the interval. If the part proportional to the changes is large, there is a minimum interval that no money gets past without more machine; its formula is in [aula:htap]. A very short interval also creates small files, which send their bill later: [aula:arquivosfluxo].
:::

# linhas
## Line 5: the minute is rarely always worth the same
Line 5 multiplies the average delay by the value of the minute. That only works if ten minutes of delay cost ten times as much as one. In many uses, the loss has another shape:

| Shape | Example | What to measure |
|---|---|---|
| Straight line | a stopped product that loses sales little by little | average delay |
| Step | a van that leaves at 12:10, with or without the information | share that arrives after the deadline |
| Falls to zero | a scam in which the money leaves in 8 minutes | share that arrives before the deadline |
| Nothing | a report read tomorrow at 9:00 | whether it arrived by 9:00 |

With a step, two systems with the same average can be worth very different things, as the experiment with the deadline showed. And there is a consequence that saves money: past the deadline, improving the delay is worth nothing. Bringing down from 40 to 20 minutes a warning that needed to arrive within 8 is spending in order to go on losing.

To find the shape, do not ask "how often do you want it?". Everybody answers "right away". Ask three things: **what do you do when the number changes? Until what time can you still do it? What happens if you do not?** If the first has no answer, the minute is worth zero, however much the person likes the screen.

## Line 1: where the difference in price comes from
In the lesson, streaming costs 18,000 and the hourly batch 2,400. The numbers are made up; the causes are real. Streaming pays for an idle machine, because it needs room for the peak at any minute. It pays for keeping state and for saving its place. And it pays for people: something that never stops also fails at three in the morning. The batch pays for the set-up at each run and for nothing between them.

From that comes a rule of thumb of this lesson, which you can check against the invoice: if the batch keeps the machine busy for more than half of the interval, the set-up no longer weighs so much, and it is worth comparing with staying on. The exact point depends on the price of each mode.

## There is a batch hidden inside the stream
A program that never stops also needs to save its place. If it goes down, it redoes everything that came after the last saved point. How often should it save? Saving too often steals working time. Saving too rarely increases what has to be redone. It is the trade at the sink, again.

John Young dealt with this case in 1974, for long programs that could fail halfway through; we read the abstract [@young1974]. The form is the same as in the previous theorem. If saving costs $g$ seconds and crashes occur at random, every $Q$ seconds on average, the share of time lost is close to $g/T + T/(2Q)$, and the best interval lies at $T^* = \sqrt{2gQ}$. The sum is approximate, and it holds when $g$ is much smaller than $T$, and $T$ much smaller than $Q$.

::: experimento Save every how many minutes?
Saving takes 2 seconds, and the program goes down every 6 hours on average. Compare the simulation with the formula.
```python rodar
import random


def time_lost(interval, save=2, between_crashes=6 * 3600):
    draw = random.Random(4)
    useful = lost = 0.0
    crash = draw.expovariate(1 / between_crashes)
    for _ in range(60_000):
        if crash > interval + save:
            crash -= interval + save
            useful += interval
            lost += save
        else:
            lost += crash
            crash = draw.expovariate(1 / between_crashes)
    return lost / (useful + lost)


print("saves every | lost  | formula")
for minutes in (1, 5, 30):
    t = minutes * 60
    formula = 2 / t + t / 2 / (6 * 3600)
    print(f"{minutes:7} min | {time_lost(t):5.1%} |", f"{formula:7.1%}")
print("best:", round((2 * 2 * 6 * 3600) ** 0.5 / 60, 1), "min")
```
:::

The Spark documentation describes the same trade for the mode that treats record by record: the number you give the trigger, 5 minutes if nobody changes it, says how often it saves, and not how long the answer takes [@sparktempo]. One line of research attacks the cost of saving instead of the interval. Carbone and colleagues proposed taking the snapshot of the state without stopping the calculation, and measured little effect on total time even with snapshots every few seconds [@carbone2015, p. 1 and 7]. With a smaller $g$, the root shrinks, and saving more often becomes worthwhile.

## Cutting time can change the answer
There is a question that comes before cost. If the day is cut into pieces and the results are joined, does the same number come out?

For sums, it does. For the median, it does not. For "the longest time the kitchen went without serving anyone", it depends on whether the program keeps the ends.

::: experimento The wait that crosses the cut
Each number is a minute: 1 if someone was served, 0 if not. The day's longest dry spell lasts 6 minutes. What does someone see who works in batches of 4 and keeps the largest?
```python rodar
def longest_gap(minutes):
    longest = current = 0
    for served in minutes:
        current = 0 if served else current + 1
        longest = max(longest, current)
    return longest


def summary(minutes):
    n = len(minutes)
    marks = [i for i, served in enumerate(minutes) if served]
    if not marks:
        return n, n, n, n
    return n, marks[0], n - 1 - marks[-1], longest_gap(minutes)


def join(a, b):
    n = a[0] + b[0]
    start = a[1] if a[1] < a[0] else a[0] + b[1]
    end = b[2] if b[2] < b[0] else b[0] + a[2]
    return n, start, end, max(a[3], b[3], a[2] + b[1])


day = [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0]
batches = [day[i : i + 4] for i in range(0, 16, 4)]
print("whole day:", longest_gap(day))
print("largest among batches:", max(map(longest_gap, batches)))
total = summary(batches[0])
for batch in batches[1:]:
    total = join(total, summary(batch))
print("with the ends kept:", total[3])
```
:::

The hurried calculation says 4. The right version keeps, for each batch, its size, the dry spell at the start, the one at the end and the longest inside. With those four numbers, joining two batches gives exactly the summary of the large batch. We checked it on 20 thousand random days, cut at random points.

::: teorema When pieces can be joined
Let $f$ be a calculation on lists of events. There is a rule $\oplus$ with $f(x \mathbin{+\!\!+} y) = f(x) \oplus f(y)$ for all lists $x$ and $y$ if, and only if, swapping a piece for another with the same result never changes the result of the whole: $f(x) = f(x')$ and $f(y) = f(y')$ imply $f(x \mathbin{+\!\!+} y) = f(x' \mathbin{+\!\!+} y')$.
:::
::: demonstracao
**One way.** If the rule exists, $f(x \mathbin{+\!\!+} y) = f(x) \oplus f(y) = f(x') \oplus f(y') = f(x' \mathbin{+\!\!+} y')$.

**The other way.** Define $u \oplus v$ like this: choose any lists $x$ and $y$ with $f(x) = u$ and $f(y) = v$, and set $u \oplus v = f(x \mathbin{+\!\!+} y)$. The condition guarantees that the choice of lists does not matter, and the equality asked for holds by construction.
:::

The sign $\mathbin{+\!\!+}$ means "one list after the other". The theorem gives a test that fits on a napkin. The batches $[1, 2, 3]$ and $[0, 2, 9]$ both have a median of 2. Add $[5, 6]$ to each: the medians of the whole are 3 and 5. So no rule can build the day's median from the medians of the batches.

The test also shows the cure, which is **keeping more per batch**: the sum and the count for the average, the ends for the dry spell, an approximate summary for the median. Gibbons proves a more surprising result, known as the third theorem: if a calculation can be done walking from left to right and also from right to left, then there is a rule for joining any pieces at all [@gibbons1996, p. 660]. He also gives an example with no cheap repair: the length of the longest sorted opening stretch cannot be obtained from the results of the two pieces [@gibbons1996, p. 657].

The consequence for the lesson's choice: if the calculation can be joined, moving from a daily batch to a 10-minute one means changing a number in the schedule. If it cannot, it means rewriting the program. Find that out before promising a date.

# quebre
## The batch that had not finished before the next one began
The lesson shows the mistake of looking only at the machine. Batch has a way of breaking that is its own, and it takes time to show: late work that is added to today's work.

In June 2012, a British banking group updated the program that orders the overnight batches, the ones that post the day's transactions to the accounts. The first full night brought slowness and failures. The team undid the update. Nobody knew that the new version was not compatible with the previous one, and going back made some of the jobs vanish from the queue. They began to reload them by hand [@fca2014, p. 8].

Then came the part that matters to this lesson. On the 21st, the batches of one of the banks were more than a day behind. The next day's batch began before the current one had finished. There were files and jobs from several days in the same system, and they interfered with one another [@fca2014, p. 8]. At least 6.5 million of the group's customers were affected. Most of the systems of two of the banks came back on 26 June, and those of the third on 10 July [@fca2014, p. 9]. The document is the decision of the regulator, which imposed a fine, and it gives the regulator's version.

::: teorema How long it takes to catch up
A process that has been stopped for $H$ hours starts working again. In normal operation, it uses a fraction $\rho < 1$ of its capacity. Working without a break, it clears the delay in $H\,\rho/(1 - \rho)$ hours.
:::
::: demonstracao
Measure work in hours of capacity. While stopped, it built up $H\rho$. After that, each hour $\rho$ comes in and $1$ goes out, so the backlog falls by $1 - \rho$ per hour.
:::

A routine that uses 6 of the 8 hours of the night has $\rho = 0.75$. If it loses one night, it needs to recover 6 hours with 2 spare per night: three nights. With 7 of the 8, it takes seven. The theorem holds equally for streaming, and with a human difference. In streaming, the delay grows in plain sight. In batch, the first night looks like an incident that is over.

Three defences, in order of price: prevent two runs of the same load from running together; write the batch so that the day is a **parameter**, and not "today", so that each late day has its own place, as [aula:backfill] teaches; and rehearse the way back, and not only the way there.

## There are cases in which batch is better by design
So far, batch has been the cheap way. Budish, Cramton and Shim defend something stronger: on stock exchanges, treating orders one by one, in order of arrival, would create a problem that batch solves.

The argument, in brief. Two securities that follow the same index move together at any time of day. On the scale of thousandths of a second, one moves before the other. Whoever gets there first buys at the old price. The prize does not go away with competition: the length of these opportunities fell from 97 to 7 thousandths between 2005 and 2011, and the gain per opportunity stayed almost the same [@budish2015, p. 5 of the 2013 version]. Everyone spends in order to run, and long-term investors pay for the race in worse prices.

The proposal is to gather orders in short intervals, such as one second, and settle all those in the interval at the same price. A thousandth of an advantage stops being decisive, and the contest goes back to being about price [@budish2015, p. 2 and 6 of the 2013 version]. It is a proposal with a model and data, and not a measurement of exchanges that changed.

What an ordinary system can take from this: order of arrival only deserves respect when it means something. Places in a nursery, tickets in heavy demand, sharing out deliveries among drivers: serving one by one rewards the fastest connection. Gathering for a few minutes and deciding together can be fairer and cheaper too. The list of cases is this lesson's.

## Who is looking at the kitchen at 11:20
The Panela Cheia network, with nine low-cost lunch kitchens, is fictional, and so are the people and the figures.

On Monday, Marlene took the third call before midday. She runs the kitchen in Vila Nova. "It's red here, Marlene. Zero meals. What happened?" Nothing had happened. Vila Nova opens at 11:30, and it was 11:20. She rang off, and the rice had caught on the bottom of the pan.

The caller was Everaldo, the network's coordinator. Since the start of the month, he had had a screen on his wall that counted each meal in the second it was served. He had asked for it for a reason nobody in the network had forgotten. In March, 140 people went without lunch at the Porto kitchen, and he found out at five in the afternoon, from a journalist.

Wesley built the screen. It was his first continuous stream, it worked from day one, and he presented it at a technology meet-up in the city.

```svg alt="Timeline from 11:00 to 13:00 with 31 calls; only four, between 11:52 and 12:04, changed anything" legenda="Each stroke is one call from two weeks, placed at its time of day. Compare the green band, where the decision is possible, with the rest. Made-up data."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><path d="M30 110H370" stroke="#64748b" stroke-width="3"/><path d="M30 104v12" stroke="#64748b" stroke-width="2"/><text x="30" y="136" font-size="15" fill="#a9b7c6" text-anchor="middle">11:00</text><path d="M200 104v12" stroke="#64748b" stroke-width="2"/><text x="200" y="136" font-size="15" fill="#a9b7c6" text-anchor="middle">12:00</text><path d="M370 104v12" stroke="#64748b" stroke-width="2"/><text x="370" y="136" font-size="15" fill="#a9b7c6" text-anchor="middle">13:00</text><rect x="158" y="92" width="71" height="36" fill="#34d399" opacity="0.28"/><path d="M38 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M50 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M61 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M70 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M81 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M87 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M95 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M106 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M118 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M126 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M138 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M146 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M155 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M177 60V104" stroke="#facc15" stroke-width="4"/><path d="M186 60V104" stroke="#facc15" stroke-width="4"/><path d="M194 60V104" stroke="#facc15" stroke-width="4"/><path d="M211 60V104" stroke="#facc15" stroke-width="4"/><path d="M231 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M240 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M254 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M265 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M274 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M285 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M294 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M305 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M316 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M325 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M336 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M344 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M353 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M364 74V104" stroke="#fb8b8b" stroke-width="2"/><text x="30" y="40" font-size="15" fill="#fb8b8b">27 calls with no effect</text><text x="370" y="40" font-size="15" fill="#facc15" text-anchor="end">4 moved the van</text><text x="193" y="162" font-size="15" fill="#34d399" text-anchor="middle">11:45 to 12:10: still time</text><path d="M172 176v18M228 176v18" stroke="#6aaeff" stroke-width="4"/><text x="200" y="214" font-size="15" fill="#6aaeff" text-anchor="middle">two snapshots: 11:50 and 12:10</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" repeatCount="indefinite" path="M158 110H228"/></circle></svg>
```

### Thirty-one calls
Marlene did not ask for the screen to be switched off. She asked Wesley for the coordination office's phone records. In two weeks, Everaldo had rung the kitchens 31 times between 11:00 and 13:00. Wesley sat down with the head cooks and marked what each call had changed. Twenty-seven changed nothing. Four led to an action, and all four were the same: sending the van with food from one kitchen to another.

The van takes 25 minutes. Whoever decides after 12:10 saves nobody's lunch. And, before 11:45, there is no telling yet where food will run short. The minute was worth a great deal, for 25 minutes a day, for **one** decision. In the other hours, it was worth zero.

### What each of them was defending
**Everaldo** did not want to watch over anyone. He wanted never again to find out from a journalist. There is research in his favour. Pierce, Snow and McAfee studied 392 restaurants that began to use a system for monitoring theft. Theft fell, productivity rose, and the change came more from the behaviour of those already working there than from dismissals; we read the abstract [@pierce2015].

**Marlene** was not asking for secrecy either. She was asking them to stop calling people with a pan on the stove. Research on interruption goes part of the way with her. In a Dutch financial company, four teams, 73 people, began to look at email at three times of day, and three teams, 39 people, carried on as before. The first reported fewer interruptions and, right at the end, less exhaustion. The effect was gone in two weeks [@wijngaards2022]. Another group measured 40 professionals with sensors and found no sign that looking at email in batches reduces stress [@mark2016, p. 1]. The Dutch study brings a clue for this scene: gathering messages helped above all those who believed no immediate reply was expected.

These are studies of theft and of email. None is about kitchens with a screen on the boss's wall. The bridge is ours. When being seen improves the work, and when it makes it worse, is the subject of the experiment told in [aula:grao].

**Wesley** had an interest, and he was the one who said so: "if the conclusion is batch, my project turns into two lines in a schedule. Be wary of what I recommend".

### Two snapshots and an alarm
The proposal came out of the count of the calls, and not out of splitting the difference between the two:

- at **11:50** and at **12:10**, a snapshot of the nine kitchens, with meals served and portions left, goes to the head cooks and to the van driver, who are the ones who act;
- between the two, a single alarm, if any open kitchen has fewer than 60 portions and a queue;
- Everaldo receives the day's close at 15:00, and the alarm at the same instant as the others;
- the screen on the wall goes.

Marlene gained the silence and took on a new duty: reporting the portions left at 11:45, at the busiest time of the day. She complained, and with reason. Everaldo lost the screen, and in the second week that hurt. A gas leak closed the Ladeira kitchen at 12:20, ten minutes after the last snapshot. He heard of it from a neighbour, with the city secretary at his side. He rang Wesley wanting the screen back.

Wesley showed him that the screen would not have told him either: it counted meals, and "no meals at 12:25" looks like a kitchen that finished early. What was missing was a closing notice, given by a person. They made a button. They did not go back to the screen, and they agreed to review it in three months, with the count of the calls in hand.

::: exercicio Answer the request for real time
The director of a chain of clinics writes: "I want to see the waiting queue at every site in real time, on my phone". The receptions already know their own queues. Write the reply, in up to six sentences.
:::
::: solucao
One version: "I can do it, and I would like to settle the shape with you first. When the queue at a site goes above normal, what would you do from your phone, and until what time does that still help? If it is moving someone from another site, I suggest an alert when the wait passes 40 minutes, sent at the same time to you and to the two coordinators who can move people. If it is keeping an eye on things, a summary at 12:00 and at 18:00 shows it better than the number of the second. What I would avoid is a live screen for management only, because it generates calls to people who are attending to patients. Could we try the alert for a month and count how many times it changed something?"

**Marking, 0 to 5.** Asks what action changes and until when (2). Takes the information to those who act, and not only to the person who asked (1). Offers something concrete, without refusing the request (1). Proposes measuring whether it was useful (1). Take off a point if the reply begins with the cost of the machine: the director may be able to pay, and the question is another.
:::

**One step up.** A specialist works out the cost of the minute. A principal asks **whose** minute it is, because the answer says where the information should go. Whoever is in charge recognises where the request came from. Everaldo wanted the screen because he had been the last to know. The secretary demanded an instant answer from him, and he passed the demand on, in real time, to nine people with a pan on the stove.

# agora
## Exercises, from the sink to the qualifying exam
::: exercicio Worst case and average
A batch runs every 20 minutes and takes 4. What are the average and the maximum age of the screen? What share of events appears within 15 minutes?
:::
::: solucao
Average: $20/2 + 4 = 14$. Maximum: 24. Those that wait up to 11 minutes for the next cut appear within 15: $11/20 = 55\%$. The average of 14 inside a limit of 15 hides the fact that 45% go over it.
:::

::: exercicio The best interval
Each run costs £0.80. A minute of average delay costs £6 a day. Find the best interval, in a day of 1,440 minutes. The boss prefers 30 minutes, "a round number". How much more does that cost?
:::
::: solucao
$I^* = \sqrt{2 \cdot 0.80 \cdot 1440/6} = \sqrt{384} \approx 19.6$ minutes. The part that depends on the interval costs $2\sqrt{0.80 \cdot 1440 \cdot 6/2} \approx 117.60$ a day. With 30 minutes, $k = 30/19.6 \approx 1.53$, and the factor is $(1.53 + 0.653)/2 \approx 1.09$: about 9% more, some £11 a day. Accept the 30 minutes and spend the discussion on something else.
:::

::: exercicio Does it join or not?
Say whether the day's result can be worked out from the results of the batches, and, if it cannot, what else to keep: (a) largest sale; (b) number of different customers; (c) second-largest sale; (d) change between the first and the last reading.
:::
::: solucao
(a) It can: the largest of the largest. (b) Not from the count: the same person may be in two batches. Keep the set, or an approximate summary of it. (c) Not from the second alone. Keep the two largest of each batch. (d) Not from the change within each batch, because the jump between the last reading of one and the first of the other is missing. Keep the first and the last.
:::

::: exercicio The night that did not fit
An overnight routine uses 5 of the 6 hours available. It failed on Monday, Tuesday and Wednesday, and was repaired on Thursday afternoon. When is it up to date? The system's owner proposes running the four days in parallel on Thursday night. What do you ask?
:::
::: solucao
Backlog: 15 hours. Spare time per night: 1 hour. That is 15 nights, by the formula $3 \cdot 6 \cdot \frac{5/6}{1/6} = 90$ hours of window, or 15 nights of 6 hours.

On running in parallel: can the machine take four at once, or does the routine use the whole machine? Is the day a parameter, or does the program read "today"? Does Tuesday depend on Monday's result, as with a balance? If it does, parallel is wrong, and not only slow. A common way out is to ask for the weekend window and run the days in order.
:::

::: exercicio Qualifying level: choosing under doubt
You have only two options. A 10-minute batch: it costs 4,000 a month. Streaming: 16,000. The loss depends on a scam in which the money leaves in $T$ minutes, and each scam caught in time avoids a loss of 500. There are 60 scams a month. The batch takes 1 minute to run, and streaming gives its warning in about 1 minute. Nobody knows $T$: security says "some 5 minutes", and customer service "more than 15".
1. Write the total cost of each option as a function of $T$.
2. For which values of $T$ does each one win?
3. What would you do before choosing?
4. And what if the scammer knows the interval?
:::
::: solucao
**1.** The batch catches in time the share $q(T) = \min\left(1, \max\left(0, \frac{T - 1}{10}\right)\right)$. The cost is $4{,}000 + 30{,}000\,(1 - q)$. Streaming catches all those with $T > 1$, and costs 16,000.

**2.** The batch wins when $30{,}000\,(1 - q) < 12{,}000$, that is, $q > 0.6$, or $T > 7$. With $T = 5$, the batch costs 22,000 and loses. With $T = 15$, it costs 4,000 and wins comfortably. Below 1 minute, neither catches anything, and streaming spends 16,000 to lose the same.

**3.** Measure $T$ in past cases: the time of the scam and the time the money left. There are 60 a month, so an afternoon of work settles it. That measurement is worth a lot, because the two opinions fall on opposite sides of 7. If $T$ varies a great deal between cases, use the whole distribution, and not the average: what matters is the average of $q(T)$.

**4.** If the scammer knows that the cut falls on the round minutes, they start right after it, and $q$ becomes 0 for $T < 11$. A random interval brings the formula back, approximately. Streaming does not have this problem. It is an argument in its favour that does not show in the average cost.

**Marking, 0 to 10.** Writes $q(T)$ with both limits (3). Finds the 7 (2). Proposes measuring $T$ before buying, and explains why the measurement decides (2). Uses the distribution, and not the average (1). Deals with the adversary (2). Whoever chooses streaming "to be safe", without looking at the case $T < 1$, gets at most 5.
:::

## A research plan that fits in a month
**Question.** What share of the updates of your most frequent dashboard changes any decision?

**Data.** Choose a dashboard that is updated every few minutes. For four weeks, record the actions taken because of it: time, person, what was done. Record also how many times it was opened.

**Method.** Work out the age of the data at the moment of each action. Ask the person whether they would have acted the same with data from an hour earlier. Compare the current interval with the slowest one that would keep the same actions.

**Threats to validity.** People who know about the research begin to justify the dashboard. Rare, valuable actions may not occur in four weeks: look for last year's in the team's memory. And the answer "I would have acted the same" is an opinion.

**What would change the conclusion.** A single rare action that pays for the whole year. For that reason, count value, and not only the number of actions.

# lembrar
## What is proof, what is measurement and what is choice
| Claim | What kind it is |
|---|---|
| The average age is half an interval plus the processing | proved, with regular batches |
| The best interval grows with the root of the price of a run | proved, with a minute of constant value |
| Getting the interval wrong by a factor of two costs 25% of the variable part | proved, under the same conditions |
| Only a calculation in which swapping equal pieces leaves the whole unchanged can be joined | proved |
| Sending more updates can make the screen older | proved and simulated, for a queue with random arrivals |
| A late batch interfered with the next and affected millions of accounts | documented by a regulator |
| What the minute is worth, and whose it is | choice, with those who act in the room |

**How far we read.** Of the 16 works in this lesson, five were read only in the abstract: the one by Harris, the one by Young, the one by Kaul and colleagues, the one by Pierce and colleagues and the one by Mark and colleagues. The one by Budish and colleagues was read in the preliminary version of 2013, which proposes intervals of one second; the abstract of the published version speaks of a tenth of a second.

::: debate Batch by default or streaming by default?
**Batch by default**, argues this lesson: it costs less, it is more direct to redo, and most decisions do not change in minutes.

**Streaming by default**, say those who build the engines. Akidau and colleagues propose always working as if the data were never complete, because that is what happens in practice, and treating delay and cost as settings of the same program [@akidau2015, p. 1792 and 1793]. With a single program, going from daily to continuous needs no rewriting.

The two positions meet in one piece of advice: **write the calculation so that it can be joined from pieces, and let the interval be a parameter.** Run it in batches for as long as batches are enough. The choice stops being a marriage.
:::

## Open problems
::: aberto Choosing the interval while the load changes
The best interval changes through the day, and almost everyone sets it once. Lília Sampaio, in her doctorate at the Federal University of Campina Grande, dealt with part of the problem using control theory: a controller watches the throughput of a short-batch system and adjusts the machines, with one version that weighs performance and cost together. She concludes that combining the two aims was better than having two separate controllers, and that choosing the weight of each is still an important part of the decision [@sampaio2022, p. 109 to 111]. **Question:** what if the setting is the interval, and not the number of machines? **Threat:** she tested with tasks of similar size, in one application only.
:::
::: aberto Measuring the value of a minute
In this search we did not find a study that measures, in companies, how many decisions change with newer data. **Method:** the one-month plan above, with a random draw: half of the teams receive the dashboard an hour late, and know it. **Threat:** people who know about the delay change their behaviour. **Would change the conclusion:** if decisions get much worse with an hour, batch by default loses its support.
:::

## For Monday
Choose the most frequent update your team maintains. Write down the name of the person who acts on it, the action and until what time it is still useful. If one of the three is missing, propose a longer interval for a month and see who complains. If nobody does, you have found money.

The next lesson, [aula:incremental], deals with what the batch reads: everything again, or only what changed.
