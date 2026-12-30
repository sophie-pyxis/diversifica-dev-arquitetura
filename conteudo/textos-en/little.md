# ideia
## The law compares three averages taken from different places
The formula $L = \lambda W$ has three letters and three distinct ways of taking an average. Almost all the confusion about it lives there.

::: definicao The three quantities
Consider a system with a clear boundary: a pool of connections, a service, a disk. Observe it from 0 to $T$. Let $N(t)$ be the number of items inside the boundary at moment $t$, and let $W_k$ be the time item $k$ spends inside it.

- $L$ is the average **over time** of $N(t)$: the area under the curve of $N$, divided by $T$.
- $\lambda$ is the number of arrivals divided by $T$.
- $W$ is the average **across items** of the $W_k$: each item counts once, whether it stayed for a short or a long time.
:::

Someone who looks at a dashboard every ten seconds measures $L$. Someone who adds up the duration of each request and divides by the count measures $W$. They are looking at the same drawing from different directions, and the law says the two views have to agree. John Little gave the reason in one sentence, fifty years after the original article: whoever is in the queue, and so gets counted, is at the same time accumulating minutes of waiting [@little2011, p. 538].

## The first famous proof had a flaw
The relation was used in operational research before anyone proved it in general. The physicist Philip Morse noticed that a general proof was missing; his student John Little published one in 1961 [@little1961]. The article became one of the most cited in the field and gave the law its name.

Ward Whitt's 1991 review tells a less familiar part. The 1961 proof had a serious flaw, pointed out by Shelby Brumelle: it required the process seen by customers and the process seen by the clock to be stationary at the same time, which in general doesn't happen. According to Whitt, the first correct proof was William Jewell's, based on the moments when the system empties [@whitt1991, p. 249]. Shaler Stidham then removed nearly all the probability from the argument: in 1974 he published a proof about a single observed path, with the optimistic title of a "last word" [@stidham1974]. Little himself records that it was not the last [@little2011, p. 541].

The history matters because of what it shows. The statement survived the failure of its proof, and the version that remained needs **fewer** assumptions than the first. It is the one you will prove further on.

## What each proof asks for and what each one delivers
Saying that "the law always holds" hides a useful disagreement. The 1961 article assumes that the number of items, the stays and the gaps between arrivals form strictly stationary processes, with finite means, and that the sequence of gaps is ergodic: one long observation reveals the true average [@little1961, p. 384]. It is five pages long, and the author himself warns that stationarity is probably not the weakest requirement possible [@little1961, p. 387].

| Route | What it assumes | What it delivers |
|---|---|---|
| Little, 1961 | stationary processes, finite means, ergodic arrivals | equality of the averages, with the flaw that Brumelle corrected |
| Jewell | the system empties from time to time | equality of the averages, without requiring stationarity |
| Stidham, along one path | the limits of arrivals and average stay exist and are finite | the limit of the occupancy exists, and the equality holds |
| Franken, stationary | the sequence of arrivals and stays is stationary | builds the occupancy process and equates the *expected values* |
| Measured in a window | nothing beyond the full record of the window | exact equality, with nothing said about the future |

The first four rows follow Whitt's review [@whitt1991, p. 240-249]; the last follows Little's discussion [@little2011, p. 537-539]. The specialists don't tell the story in the same way. Whitt speaks of a serious flaw. Ronald Wolff and Yi-Ching Yao, more than twenty years later, treat the 1961 version "as perfected by Brumelle" as a legitimate third family, a hybrid of the other two, and say it is less work to prove than the stationary one, which delivers more in return [@wolff2013, p. 267-268].

For someone running a service, the difference is concrete. The path-by-path proof is about *your* record, bad weeks included. The stationary proof is about the expected value of a model, and it is the one you need in order to claim something about capacity that doesn't exist yet.

## Law or tautology?
Little and Stephen Graves answer the provocation directly: the formula is a theorem, therefore a tautology, and it makes no sense to collect data on the factory floor to test it. The law of gravitation needs measurement on both sides; this one doesn't [@little2008, p. 85].

The consequence is practical. If your three numbers don't add up, the law hasn't been refuted. Either the assumptions don't hold or some measurement is wrong. And when they do add up, you have discovered nothing about the system except that the instruments agree. Keep that in mind for the section in which studies of teams and hospitals use the formula as an explanation.

## The same relation in three accents
| Field | Usual form | What people tend to control |
|---|---|---|
| Queueing theory | $L = \lambda W$ | arrivals, taken as given |
| Operations and factories | throughput = work in progress ÷ cycle time | the work in progress [@little2011, p. 545] |
| Computer performance | $N = X R$ | the throughput $X$, measured at the exits [@denning1978, p. 236] |

The change of letters hides a change of viewpoint. In a queue, $\lambda$ is what the world sends. In a factory, throughput is what the system delivers. In a steady state the two are equal. Outside it they part ways, and the difference is the queue that grows.

The law also exists far from servers. In networks, the amount of data in transit is the bandwidth times the delay; when that product goes beyond 64 KiB, the original window field in TCP can't cope, and an extension to the standard was needed to use the whole link [@rfc7323]. In supercomputing, the concurrency you need is the memory bandwidth times its latency, a form that David Bailey credits to Burton Smith and derives from Little's law [@bailey1997, p. 2].

## What it doesn't say
- **It doesn't say who causes whom.** With $L = 45$, you don't know whether arrivals went up, time went up or someone capped the queue. The law is an equality between measurements, like the one that links area, base and height.
- **It says nothing about the peak.** It relates averages. The size of the connection pool is a decision about variation, and variation needs another theory.
- **It isn't a law of queues.** The 2011 article points out that it holds in a wine cellar, where nothing is served [@little2011, p. 539]. In the lesson [aula:ordemgrandeza] it appeared in an archive of receipts: arrivals per day times days kept.

# imagine
## The museum gets the mechanism right and hides the cause
The picture gets the central point right: keeping people longer fills the rooms as much as selling more tickets does. It is also right to put the boundary at the door, where you can count.

It misleads in two places. In the museum, the visit doesn't get slower because there are more people; in the database, it does. Occupancy raises the time, and time raises the occupancy. And the museum closes at night and starts the day empty. A service that never empties holds items that came in before you started measuring, and they show up in the sum.

# preveja
## The common mistake is multiplying by a time that isn't the law's
The lesson's question has three answers, and 45 comes out of a simple proportion. I found no study measuring how people get this prediction wrong, so the three stumbles below are the lesson's own observation, each tied to a property that can be proved.

**Using the median instead of the mean.** The dashboard shows p50, which is the median. If 80% of the queries take 100 ms and 20% take 1,065 ms, the median is 100 ms and the mean is 293 ms. At 50 per second, the median predicts 5 connections and reality uses 14.65. The law asks for the mean, because the area under the curve is a sum.

**Counting only the processing time.** If the boundary is the connection pool, $W$ is the time with the connection in hand. If the boundary includes those waiting for a connection, $W$ includes the wait, and so does $L$. Both uses are valid. Mixing the $L$ of one with the $W$ of the other isn't.

**Reversing the cause.** "If I double the connections, I double the throughput" reads the law as $\lambda = L/W$ and assumes $W$ stays put. When the bottleneck is the database, doubling $L$ doubles $W$ and the throughput doesn't change. The equality holds the whole time; it was the prediction that was wrong.

## Who controls the arrivals changes the answer
In the lesson, arrivals don't depend on slowness: 50 per second, whatever happens. That is an **open system**. In a **closed system** there is a fixed number of users, and each one makes the next request only after receiving the reply. If everything gets three times slower, the users ask for less, and the occupancy doesn't triple.

Bianca Schroeder, Adam Wierman and Mor Harchol-Balter showed that the two models, with the same load and the same work per request, can give response times that differ by orders of magnitude [@schroeder2006a, section 4.1]. The practical detail is uncomfortable: they classified dozens of well-known load generators, and many are closed [@schroeder2006a, table 1]. A test with 100 virtual users answers a different question from the one the internet asks.

# rodar
## Over an interval that starts and ends empty, the law is a sum of areas
::: teorema Little's law on an interval empty at both ends
If the system is empty at 0 and at $T$, and $n$ items went through it, then $L = \lambda W$ exactly.
:::
::: demonstracao
Draw each item as a bar of height 1 running from arrival to departure. At a moment $t$, the number of bars cut by a vertical line is $N(t)$. So the total area is $\int_0^T N(t)\,dt$. Adding item by item, the same area is $\sum_{k=1}^{n} W_k$. Then
$$ L = \frac{1}{T} \int_0^T N(t)\,dt = \frac{1}{T} \sum_{k=1}^{n} W_k = \frac{n}{T} \cdot \frac{1}{n} \sum_{k=1}^{n} W_k = \lambda W \qquad \blacksquare $$
:::

Little presents this version in 2011 and insists on two consequences [@little2011, p. 538]. Arrivals can vary as they please over the day. And the order of service doesn't matter: by arrival, in reverse or by priority, the sum of the bars is the same.

## In any other window, an edge term is left over
A service that never closes never offers an empty interval. What changes?

::: teorema Little's law with edges
In a window $[0, T]$, let $\lambda$ and $W$ be calculated from the items that **arrive** in the window. Let $E$ be the sum of the times, inside the window, of the items already there at 0. Let $S$ be the sum of the times, after $T$, of the items that arrived in the window. Then
$$ L = \lambda W + \frac{E - S}{T} $$
:::
::: demonstracao
The area under $N$ inside the window has two parts. The items already there contribute $E$. Each item arriving in the window contributes $W_k$ minus the stretch of its bar that goes past $T$; added up, $\sum W_k - S$. So $\int_0^T N\,dt = \sum W_k + E - S$. Divide by $T$ and use $\sum W_k = \lambda T \cdot W$. $\blacksquare$
:::

```svg alt="Seven horizontal bars, one per request, and a window between two vertical lines. Two bars were already open before the window and two go past its end." legenda="Each bar is a request, from arrival to departure. The blue ones fit in the window. The pink ones were already open and add to the occupancy without counting as arrivals. The dashed yellow stretch falls after the window: it enters the average time and not the occupancy."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="100" y="36" width="200" height="176" fill="#17202c"/><path d="M100 28V218M300 28V218" stroke="#a9b7c6" stroke-width="2"/><g stroke-width="12"><path d="M50 52H100" stroke="#5b3a4a"/><path d="M100 52H150" stroke="#f472b6"/><path d="M70 76H100" stroke="#5b3a4a"/><path d="M100 76H190" stroke="#f472b6"/><path d="M118 100H200M150 124H238M190 148H272" stroke="#6aaeff"/><path d="M232 172H300M262 196H300" stroke="#6aaeff"/><path d="M302 172H340M302 196H372" stroke="#facc15" stroke-dasharray="7 4"/></g><g font-size="15" fill="#e6edf3" text-anchor="middle"><text x="100" y="20">0</text><text x="300" y="20">T</text><text x="200" y="238">measured window</text></g><text x="20" y="104" font-size="15" fill="#f472b6">arrived</text><text x="20" y="122" font-size="15" fill="#f472b6">before (E)</text><text x="312" y="134" font-size="15" fill="#facc15">leave</text><text x="312" y="152" font-size="15" fill="#facc15">after (S)</text></svg>
```

The edge term is divided by $T$ and vanishes in long windows, as long as the durations don't grow with them. In short windows it can dominate.

## Where the lesson's 0.9 difference comes from
The lesson predicts 43.9 and measures 44.8 with the slow database. The short text says the difference comes from the measurement. Now you can account for every piece.

```python rodar
from random import Random

A, B = 5000, 20000
T = B - A


def measure():
    rng = Random(4)
    requests = [(i * 20, rng.randrange(100, 500) * 3) for i in range(1000)]
    predicted = sum(d for _, d in requests) / len(requests) / 20
    arrivals = sum(d for c, d in requests if A <= c < B) / T
    entering = sum(min(c + d, B) - A for c, d in requests if c < A < c + d) / T
    leaving = sum(c + d - B for c, d in requests if A <= c < B < c + d) / T
    area = sum(max(0, min(c + d, B) - max(c, A)) for c, d in requests) / T
    snapshots = [sum(c <= t < c + d for c, d in requests) for t in range(A, B, 10)]
    return predicted, arrivals, entering, leaving, area, sum(snapshots) / len(snapshots)


predicted, arrivals, entering, leaving, area, sampled = measure()
print(f"rate x average time of all      {predicted:.2f}")
print(f"rate x time of those arriving   {arrivals:.2f}")
print(f"plus those already there        {entering:+.2f}")
print(f"minus what runs past the end    {-leaving:+.2f}")
print(f"exact occupancy, from the area  {area:.2f}")
print(f"occupancy from 10 ms samples    {sampled:.2f}")
```

There are three causes. The queries that arrived in the window were, by chance, longer than the overall average (43.94 to 44.31). The edges added 0.28. And looking every 10 ms rounds each duration up: a query of 301 ms appears in 31 snapshots, as if it lasted 310. That adds the last 0.23. No part of the difference is an error in the law. All three are errors of **measurement**, and in production all three exist.

## The same problem has been a controversy among specialists
The rounding of snapshots every 10 ms looks like a programmer's detail. In discrete-time systems, where everything happens at counted moments, it produced claims in the literature that Little's law fails under certain scheduling rules. Muhammad El-Taha re-examined the subject in 2025 and concluded that the law holds in every case, provided occupancy and stay are measured at the *same* observation moments. When the true stay is mixed with an occupancy seen under another convention, an error of up to one unit of time per item appears [@eltaha2025, p. 20-21].

That is the lesson's case. The duration comes from the clock in milliseconds, and the occupancy comes from a 10 ms grid. Measure the duration on the same grid, counting how many snapshots each query appears in, and the 0.23 share vanishes. The edges are still there.

## The law as a lie detector on published data
An identity is useful for checking instruments. Denning and Buzen already listed this use in 1978: if the measurements don't obey the identity, there is an error in the data, in the way of measuring or in an assumption [@denning1978, p. 229]. Neil Gunther and Mohit Chawla published measurements of a Java application server in the cloud, in intervals of 300 seconds: throughput, average response time and number of simultaneous requests. The text states that the product of the first two matches the third [@gunther2018, p. 2]. You can redo it with the ten rows of table 2 [@gunther2018, p. 3].

```sql rodar
create table measured (throughput double, time_s double, simultaneous double);
insert into measured values
  (502.171674, 0.336740, 170.266663), (494.403035, 0.355975, 175.375000),
  (509.541751, 0.360924, 188.866669), (507.089094, 0.367479, 188.437500),
  (532.803039, 0.362905, 191.466660), (528.587722, 0.366283, 201.187500),
  (533.439054, 0.378207, 202.600006), (531.708059, 0.392556, 208.187500),
  (532.693783, 0.379749, 203.266663), (519.748550, 0.381078, 200.937500);
select round(throughput * time_s, 1) as from_the_law,
       round(simultaneous, 1) as in_the_table,
       round(100 * (throughput * time_s / simultaneous - 1), 1) as difference_pct
from measured;
```

Nine of the ten differences are below 3%, and the largest reaches 3.8%. For production data that is good agreement; it isn't the identity the article describes. The text doesn't explain the deviation, and the causes from the previous experiment are natural candidates. If one of your dashboards shows a 30% difference, the first suspect should be the boundary: the rate counts one thing and the time measures another.

## You can estimate the time without timing anyone
Counting arrivals and looking at the occupancy costs little. Timing each request costs more, and in an old system may be impossible. The law lets you swap one for the other: $W \approx L/\lambda$. What is missing is how confident to be.

Kim and Whitt suggest splitting the period into blocks, working out the ratio in each block and treating the results as a sample [@kim2013, p. 1031]. The program simulates one hour of queries, 80% fast and 20% slow, in 20 blocks of 3 minutes.

```python rodar
from random import Random

BLOCKS, LENGTH = 20, 180


def observe():
    rng = Random(1)
    end = BLOCKS * LENGTH
    area, arrivals, durations = [0.0] * BLOCKS, [0] * BLOCKS, []
    now = -5.0
    while (now := now + rng.expovariate(50)) < end:
        duration = 0.1 if rng.random() < 0.8 else 1.065
        if now >= 0:
            arrivals[int(now // LENGTH)] += 1
            durations.append(duration)
        start, leave = max(now, 0.0), min(now + duration, end)
        while start < leave:
            block = int(start // LENGTH)
            cut = min(leave, (block + 1) * LENGTH)
            area[block] += cut - start
            start = cut
    return [1000 * a / c for a, c in zip(area, arrivals)], 1000 * sum(durations) / len(durations)


blocks, timed = observe()
centre = sum(blocks) / BLOCKS
deviation = (sum((x - centre) ** 2 for x in blocks) / (BLOCKS - 1)) ** 0.5
print(f"without a stopwatch: {centre:.1f} ms, plus or minus {2.093 * deviation / BLOCKS**0.5:.1f}")
print(f"with a stopwatch: {timed:.1f} ms")
```

The number 2.093 is the point of Student's t distribution for 95% confidence with 20 blocks. The interval contains the timed value, and its width is a little over 1% of the average time. This works because the 180-second block is much longer than the longest query, about one second, and the effect of the edges almost vanishes. With 2-second blocks it would come back.

## A short window is wrong even when the average is right
The previous experiment worked because the blocks were long. How long do they need to be? Kim and Whitt measured this in a bank's call centre, with an average stay of about 3.4 minutes, comparing the timed value with the one calculated as $L/\lambda$. The average relative difference was 20.3% in 3-minute windows, 5.6% in 30-minute windows and 0.5% in 300-minute windows [@kim2013, p. 1037-1038].

The program below repeats the comparison in a clean model: Poisson arrivals at that call centre's rate, exponential stays and no queue.

```python rodar
from random import Random

RATE, STAY = 9.33, 3.38
rng = Random(5)


def one_window(minutes):
    area = total = 0.0
    arrived, mark = 0, rng.expovariate(RATE * STAY)
    while mark < 1:
        area += min(rng.expovariate(1 / STAY), minutes)
        mark += rng.expovariate(RATE * STAY)
    now = rng.expovariate(RATE)
    while now < minutes:
        duration = rng.expovariate(1 / STAY)
        arrived, total = arrived + 1, total + duration
        area += min(duration, minutes - now)
        now += rng.expovariate(RATE)
    return area / arrived, total / arrived


def average_error(minutes, times):
    pairs = [one_window(minutes) for _ in range(times)]
    return sum(abs(a - b) / a for a, b in pairs) / times


for minutes, times in ((3, 2000), (30, 2000), (300, 200)):
    print(f"window of {minutes:>3} min: {average_error(minutes, times):.1%} difference")
```

In the 3-minute window, the model gives practically the published number. In the longer ones it gives less, and there is a probable reason, which is our own reading: the real data have hours in which arrivals rise and fall, and the model doesn't. When arrivals are growing, those who leave after the end weigh more than those who were there at the start, and the error gains a direction.

The rule to take away: the window has to be much longer than the stay. The edge error falls in proportion to $1/T$. If the window doubles, the error halves.

## Adjusting the definitions closes the sum and spoils the time
There is a way to remove the edge by decree: count whoever was already there as an arrival and measure only the time inside the window. Kim and Whitt show the price. In the stable part of the day, with 20 blocks, the adjusted rate was 11.16 per minute against 9.44, and the adjusted stay was 2.86 minutes against 3.38: errors of 18% and 15% that cancel in the product [@kim2013, p. 1038]. Each person who crosses the boundary between two blocks becomes two short arrivals.

The same study shows why the choice of period matters. Over the whole day, the average stay was estimated at 4.18 minutes, plus or minus 0.56. Between 10:00 and 16:00, at 3.39, plus or minus 0.15 [@kim2013, p. 1035]. The wide interval is a warning: it gives away that the day isn't a single regime.

::: limite What this method assumes
The blocks need to be almost independent and their averages close to normally distributed, and the authors recommend checking that by simulating a similar model [@kim2013, p. 1038]. In their test, with 1,000 repetitions, the coverage of the 95% interval stayed between 94% and 96% when there was slack in the staffing, and fell to about 91% with little slack and 20 blocks [@kim2013, p. 1037]. Near saturation, one block's queue spills into the next.
:::

# linhas
## Line 6: what "steady state" means, and what the proof requires
Line 6 throws away the first five seconds. The version of the law with limits says what you gain from long windows.

::: teorema Little's law along one path
Let $A_1 \le A_2 \le \cdots$ be the sequence of arrivals, with $n/A_n \to \lambda$ and $0 < \lambda < \infty$. If the average $\frac{1}{n}\sum_{k \le n} W_k$ tends to $W < \infty$, then $\frac{1}{T}\int_0^T N(t)\,dt$ tends to $\lambda W$.
:::
::: demonstracao
Let $a(T)$ be the number of arrivals up to $T$. Since $n / A_n \to \lambda$, also $a(T)/T \to \lambda$.

*Upper bound.* Up to $T$, each item that arrived has accumulated at most $W_k$. So $\int_0^T N \le \sum_{k \le a(T)} W_k$. Dividing by $T$, the right-hand side is $\frac{a(T)}{T} \cdot \frac{1}{a(T)}\sum_{k \le a(T)} W_k \to \lambda W$.

*A single item carries no weight.* Let $M_n$ be the average of the first $n$ values of $W_k$. Then $W_n/n = M_n - \frac{n-1}{n} M_{n-1} \to W - W = 0$. Since $A_n / n \to 1/\lambda > 0$, it follows that $W_n / A_n \to 0$.

*Lower bound.* Fix $\varepsilon > 0$. There is an $m$ such that $W_k \le \varepsilon A_k$ for every $k \ge m$. For those items, the departure is at most $(1+\varepsilon)A_k$. So every item with $k \ge m$ that arrived by $T/(1+\varepsilon)$ has left by $T$, and its whole bar is in the area:
$$ \int_0^T N \;\ge\; \sum_{k=m}^{a(T/(1+\varepsilon))} W_k $$
Dividing by $T$ and letting $T \to \infty$, the right-hand side tends to $\frac{\lambda W}{1+\varepsilon}$, because the $m-1$ missing terms add up to a constant. Since $\varepsilon$ is arbitrary, the lower limit is $\lambda W$, and the two limits coincide. $\blacksquare$
:::

The result, in this path-by-path form, is credited to Stidham; Whitt's review gives the version with the equivalent conditions [@whitt1991, p. 240]. The proof above was written for this lesson.

Read the assumptions for what is missing from them. There is no distribution, independence, number of servers or order of service. There is only the existence of two finite averages. That is why the answer to the lesson's interview question has three items and none of them mentions randomness.

## Line 7: counting people is the special case of adding up costs
Line 7 adds 1 for each open query. What if each one added the megabytes it takes up?

::: teorema The general relation
Suppose item $k$ generates a cost $f_k(t) \ge 0$ per unit of time while it is in the system, and none outside it. Let $G_k = \int f_k(t)\,dt$ be the item's total cost, with average $G$. On an interval with the system empty at both ends, the average over time $H$ of the total cost per moment satisfies $H = \lambda G$.
:::
::: demonstracao
The cost at moment $t$ is $\sum_k f_k(t)$. Integrating from 0 to $T$ and swapping the finite sum with the integral, $\int_0^T \sum_k f_k = \sum_k G_k$. Dividing by $T$, $H = \frac{n}{T} \cdot \frac{1}{n}\sum G_k = \lambda G$. $\blacksquare$
:::

With $f_k = 1$, the cost of each item is its time, and $L = \lambda W$ comes back. Whitt argues that this is the fundamental relation, and that Little's law is the special case [@whitt1991, p. 236].

The swap pays off in design. If each query holds 8 MB for its 293 ms, $G = 2.34$ MB·s and the average memory in use is $50 \times 2.34 = 117$ MB. If it holds 2 MB for 280 ms and 200 MB for the last 13 ms, $G = 0.56 + 2.6 = 3.16$, and the average rises to 158 MB, although almost all of the time is light. The sum per item locates the cost that the occupancy dashboard hides.

## A snapshot of the system shows whoever takes longest
You log in to the slow database, ask for the list of open queries, and almost all of them are heavy. The natural conclusion is that the database receives only heavy queries. The relation $H = \lambda G$ shows the mistake.

::: teorema The time of those who are seen
On an interval with the system empty at both ends, pick a moment at random, weighted by the number of items present, and an item at random among them. The average total stay of the chosen item is
$$ \frac{\sum_k W_k^2}{\sum_k W_k} = \frac{E[W^2]}{E[W]} = E[W]\,(1 + c^2) $$
where $c$ is the standard deviation of $W$ divided by its mean.
:::
::: demonstracao
Give each item the cost $f_k(t) = W_k$ while it is inside. The item's total cost is $G_k = W_k^2$, and $H = \lambda E[W^2]$ is the average over time of the sum of the stays of those present. The average number present is $L = \lambda E[W]$. The ratio is the average per item present. The last equality uses $E[W^2] = E[W]^2 + \operatorname{Var}[W]$. $\blacksquare$
:::

With 80% of the queries at 100 ms and 20% at 1,065 ms, the mean is 293 ms, and the typical query in the snapshot lasts 802 ms. The slow ones are 20% of what arrives and 73% of what you see. Neither number is wrong. One answers "what do customers ask for?", the other answers "what is holding the connections?". To choose what to optimise, use the second; to talk about the customer's experience, the first.

```svg alt="Two strips of equal width. Among the queries that arrive, 80% are fast and 20% slow. Among those found open at one moment, 27% are fast and 73% slow." legenda="The top strip counts those who arrive; the bottom one, those you find when you look at the database. The colour is the same class in both. What changes between them is how long each query takes."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="20" y="34" font-size="16" fill="#e6edf3" font-weight="700">those who arrive</text><rect x="20" y="46" width="288" height="36" rx="3" fill="#6aaeff"/><rect x="308" y="46" width="72" height="36" rx="3" fill="#f472b6"/><text x="164" y="70" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">fast 80%</text><text x="344" y="70" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">20%</text><text x="20" y="114" font-size="16" fill="#e6edf3" font-weight="700">those in the snapshot</text><rect x="20" y="126" width="98" height="36" rx="3" fill="#6aaeff"/><rect x="118" y="126" width="262" height="36" rx="3" fill="#f472b6"/><text x="69" y="150" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">27%</text><text x="249" y="150" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">slow 73%</text><text x="20" y="194" font-size="15" fill="#a9b7c6">fast: 100 ms</text><text x="380" y="194" font-size="15" fill="#a9b7c6" text-anchor="end">slow: 1,065 ms</text></svg>
```

The effect shows up in measured operations. Alfonso de Miguel-Arribas and Yamir Moreno studied one month of records from a warehouse in Spain and observed that, at any given moment, old pallets are over-represented among those present. Their average age didn't settle at a fixed value: it rose over the weekend and fell when dispatching resumed [@miguel2026, p. 8]. It is one warehouse, one operator and one month, as they stress, and the text is still a preprint.

## Line 11: why 45, and not 15 plus something
The program multiplies all the times by 3 and keeps the arrivals. That is a choice of model. In a real database, the time depends on the occupancy itself. A small model shows what changes: suppose each simultaneous query adds a fraction $\alpha$ to the base time $w_0$,

$$ W = w_0 (1 + \alpha L) \quad \Rightarrow \quad L = \frac{\lambda w_0}{1 - \alpha \lambda w_0} $$

The second equality comes from substituting $W$ into $L = \lambda W$ and isolating $L$. With $\lambda w_0 = 14.65$:

| $\alpha$ | Average occupancy |
|---|---|
| 0 | 14.7 |
| 2% | 20.7 |
| 4% | 35.4 |
| 5% | 54.8 |
| 6% | 121 |
| 6.9% or more | there is no equilibrium |

From 4% to 6% interference, the occupancy more than triples. The model is invented and too linear, but the shape has support. Little describes a commercial server in which large queues slow the rate of service, which lengthens the queues, in a feedback that hastens failure [@little2011, p. 545]. **The law holds in every row of the table.** It doesn't warn you that the equilibrium is about to end.

## When arrivals depend on departures
The table above assumed constant arrivals. In a closed system, occupancy feeds back into arrivals, and the sum changes in nature. Take the smallest case: $n$ users, one server with exponential service time of mean $S$, and exponential pauses of mean $Z$ between one request and the next.

::: lema Whoever arrives sees a system with one person fewer
In the closed system with $n$ users, the distribution of the server's occupancy as seen by an arriving request is the distribution over time of the same system with $n - 1$ users.
:::
::: demonstracao
With $k$ requests at the server, there are $n-k$ users pausing, and the arrival rate is $(n-k)/Z$. The departure rate is $1/S$ when $k \ge 1$. Equating the flows between $k-1$ and $k$, the fraction of time with $k$ requests is
$$ p_n(k) = C_n \, \frac{n!}{(n-k)!} \left(\frac{S}{Z}\right)^k $$
with $C_n$ chosen so that the sum is 1. The fraction of *arrivals* that find $k$ requests is proportional to $p_n(k)$ times the arrival rate in that state, $(n-k)/Z$. The product is proportional to $\frac{n!}{(n-k-1)!}(S/Z)^k = n \cdot \frac{(n-1)!}{(n-1-k)!}(S/Z)^k$, which is proportional to $p_{n-1}(k)$. Two distributions that are proportional are equal. $\blacksquare$
:::

Join the lemma to Little's law and everything can be worked out one user at a time. Whoever arrives waits for those already there and is then served: $R_n = S(1 + L_{n-1})$. The law on the whole cycle gives $X_n = n/(R_n + Z)$. The law on the server alone gives $L_n = X_n R_n$. Start with $L_0 = 0$.

```python rodar
SERVICE, PAUSE = 0.012, 1.0


def closed(users):
    occupancy = 0.0
    for n in range(1, users + 1):
        response = SERVICE * (1 + occupancy)
        throughput = n / (response + PAUSE)
        occupancy = throughput * response
    return throughput, response


for users in (10, 50, 85, 100, 200):
    throughput, response = closed(users)
    opened = SERVICE / (1 - throughput * SERVICE)
    compared = f"{opened * 1000:7.0f} ms" if opened < 60 else "no practical limit"
    print(
        f"{users:>3} users: {throughput:4.1f}/s, {throughput * SERVICE:5.1%} in use, "
        f"closed {response * 1000:5.0f} ms, open {compared}"
    )
```

The last column is the time of an open system with the *same* throughput. Up to 58% in use, there is almost no difference. At 99%, the closed one answers in 210 ms and the open one takes more than a second. The number of users acts as a hidden queue limit: there are never more than $n$ requests waiting.

Schroeder and colleagues turned this into a principle. For the same load, the mean time in a closed system is much lower, because the fixed number of users limits the queue; and raising that number brings the two models together slowly, with a visible difference even at a thousand users when demand is highly variable [@schroeder2006a, section 5.1]. Whoever sizes a system from the closed test's curve underestimates what the internet will ask for.

Denning and Buzen built the general theory of these networks without mentioning probability: they require flow balance and that the speed of each resource depend only on its own queue [@denning1978, p. 227]. Those are assumptions you can check in the record. The lemma above was proved for one server and exponential times; don't use it as a general theorem.

## Moving the boundary produces other laws
The law doesn't say where the boundary should go. Each choice gives a useful relation, and the three below appear under these names in Denning and Buzen [@denning1978, p. 235-237].

- **Boundary around a single processor, without the queue.** Inside it there is 0 or 1 request, and the average over time is the fraction busy, $U$. The time inside is the service time, $S$. So $U = \lambda S$: this is the utilisation law. With 50 per second and 5 ms of processor, 25% in use.
- **Boundary around a resource visited several times.** If each request makes $V$ disk reads, the disk receives $\lambda V$ per second. This is the forced flow law.
- **Boundary around everything.** The total occupancy is the sum of the parts, $L = \sum_i L_i$. Dividing by $\lambda$, the total time is the sum of the times per visit multiplied by the visits: $W = \sum_i V_i W_i$.

Together they limit what a load test can show. Let $D_i = V_i S_i$ be the service a request demands from resource $i$, $D$ their sum and $D_{max}$ the largest. With $n$ users who think for a time $Z$, throughput obeys

$$ X \le \min\left( \frac{1}{D_{max}},\; \frac{n}{D + Z} \right) $$

The first limit comes from $U = X D_{max} \le 1$. The second comes from the law applied to the cycle, $n = X(W + Z)$, with $W \ge D$. Suppose 5 ms of processor and 4 reads of 3 ms per request, with a pause of 1 second. Then $D = 17$ ms, $D_{max} = 12$ ms, and the two limits cross at $n = 1.017 / 0.012 \approx 85$ users. A test with 50 virtual users never goes above 49 requests per second, however good or bad the database is, while the disk could take 83. **The test measured itself.**

## From the average to the limit: how much occupancy swings
The lesson's decision is "30, twice the 15". Is double a good guess or a waste? To answer, you have to assume something about the arrivals, which the law never asked for.

::: teorema Occupancy with unlimited slots
If arrivals form a Poisson process of rate $\lambda$, the times are independent with mean $W$ and nobody waits for a slot, then, in steady state, $N$ follows a Poisson distribution with mean $\lambda W$, whatever the distribution of the times.
:::
::: demonstracao
Look at the system at a moment $t$, having run for ever. An item that arrived a time $u$ ago is still there with probability $p(u) = \Pr[W_k > u]$, independently of the others. Sorting the points of a Poisson process with independent coins, even with a varying bias, leaves another Poisson process. The number that remained is Poisson, with mean $\int_0^\infty \lambda\, p(u)\,du = \lambda E[W_k] = \lambda W$. $\blacksquare$
:::

The variance of a Poisson equals its mean. The standard deviation is $\sqrt{14.65} \approx 3.8$, and 30 is four deviations away. The chance of needing more than 30 is about 0.013%, while the chance of needing more than 15 is 40%.

This argument produces a famous rule: reserve $s = a + \beta\sqrt{a}$ slots for an average load $a = \lambda W$, with $\beta$ between 1 and 3 depending on how careful you are. The review by Johan van Leeuwaarden, Britt Mathijsen and Bert Zwart shows why the headroom grows with the root, and not in proportion to the load: natural fluctuations are of that size [@vanleeuwaarden2019, p. 3]. With $a = 15$ and $\beta = 3$, the headroom is 78%. With $a = \text{1,500}$, it is 8%. **"Twice the average" is prudent in a small service and very expensive in a large one.**

That also counts against splitting. Six services with an average of 15 each, kept apart, ask for $6 \times (15 + 3\sqrt{15}) \approx 160$ connections. Together, with an average of 90, they would ask for $90 + 3\sqrt{90} \approx 118$. The lesson's decision pays 180 for isolation: one slow service doesn't bring down the other five. It is a reasonable price, and now it has a number.

## With limited slots, waiting appears sooner than you imagine
When there are $s$ connections and whoever finds none free waits, the classic formula is Erlang's. It assumes Poisson arrivals and exponentially distributed times. The lesson's solution used almost regular arrivals, so the comparison is instructive.

```python rodar
def chance_of_waiting(slots, load):
    """Erlang's C formula, through the recurrence for the B formula."""
    blocking = 1.0
    for k in range(1, slots + 1):
        blocking = load * blocking / (k + load * blocking)
    return blocking / (1 - load / slots * (1 - blocking))


time_ms = 293
load = 50 * time_ms / 1000
print(f"average load: {load:.2f} connections")
for slots in (15, 16, 18, 20, 23, 30):
    p = chance_of_waiting(slots, load)
    wait = p * time_ms / (slots - load)
    print(f"{slots} slots: {load / slots:.0%} in use, {p:7.2%} wait, average of {wait:6.1f} ms")
```

With 16 connections, the lesson's simulation measured a 10 ms wait. With Poisson arrivals and exponential times it is 140 ms: fourteen times more, with the same average arrivals and duration. The last sentence of the short explanation ("arrivals less regular than these would need more headroom") gains a size. With 23, about 3% of the queries wait. Between 23 and 30, what you buy is peace of mind for days outside the model.

```svg alt="Bars with the share of queries that wait for a connection: 90% with 15, 65% with 16, 31% with 18, 13% with 20, 3% with 23 and almost none with 30." legenda="Little's law gives the position of the dashed line, 14.65. The height of the bars comes from Erlang's formula. The first slots beyond the average buy a great deal; the last ones, almost nothing."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M30 200H385" stroke="#94a3b8" stroke-width="2"/><path d="M42 40V206" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="36" y="28" font-size="15" fill="#facc15">average: 14.65</text><g fill="#6aaeff"><rect x="56" y="56" width="40" height="144" rx="3"/><rect x="112" y="97" width="40" height="103" rx="3"/><rect x="168" y="150" width="40" height="50" rx="3"/><rect x="224" y="179" width="40" height="21" rx="3"/><rect x="280" y="195" width="40" height="5" rx="2"/><rect x="336" y="199" width="40" height="1"/></g><g font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="76" y="50">90%</text><text x="132" y="91">65%</text><text x="188" y="144">31%</text><text x="244" y="173">13%</text><text x="300" y="189">3%</text><text x="356" y="189">0%</text></g><g font-size="16" fill="#e6edf3" text-anchor="middle"><text x="76" y="220">15</text><text x="132" y="220">16</text><text x="188" y="220">18</text><text x="244" y="220">20</text><text x="300" y="220">23</text><text x="356" y="220">30</text></g><text x="206" y="243" font-size="15" fill="#a9b7c6" text-anchor="middle">connections, and the share that waits</text></svg>
```

Frederico Alves's dissertation, at the Brazilian university UFMG, deals with a situation this model ignores: servers of different speeds. There, using the traditional formula with the average of the speeds is usually further out than the approximation he proposes [@alves2007]. That is the case of a connection pool pointing at one fast replica and one slow one.

## The deadline limits the occupancy, and the slot limit caps the throughput
The lesson's decision has two numbers besides the 30 connections: a wait of up to 200 ms and refusal after that. The law says what each one buys.

::: teorema A deadline as a ceiling on occupancy
If no item stays longer than $\tau$ inside the boundary, then $N(t)$ never exceeds the number of arrivals in the last $\tau$, and $L \le \lambda \tau$.
:::
::: demonstracao
Whoever is inside at $t$ arrived after $t - \tau$, or they would already have left; that gives the first statement. The second follows from $W \le \tau$ in $L = \lambda W$. $\blacksquare$
:::

Put the boundary around the waiting queue. With 50 arrivals per second and 200 ms, the queue holds at most 10 requests on average, whatever state the database is in. Without a deadline, it has no ceiling.

Now put the boundary around the connections. With the database 3 times slower, $W = 0.879$ s and $L \le 30$. The throughput served is $\lambda' = L/W \le 30/0.879 \approx 34$ per second. Of the 50 that arrive, at least 16 per second will be refused, close to a third. The price the lesson describes as "some queries" is that large, worked out before the incident. If the customers try again, arrivals go up, and the subject becomes that of the lesson [aula:cascata].

## When the queue tells the story of the percentiles
The average doesn't answer the customer who waited too long. There is a version of the law that links the **distributions** of $N$ and $W$. R. Haji and Gordon Newell obtained it in 1971, under assumptions that Little calls quite restrictive [@little2011, p. 542]. Julian Keilson and Les Servi explored the Poisson case [@whitt1991, p. 264]; Dimitris Bertsimas and Daisuke Nakazato treated more general cases and uses in computation [@bertsimas1995].

::: teorema Distributional law, Poisson arrivals
Suppose Poisson arrivals of rate $\lambda$, departures one at a time and in order of arrival, and that each item's time $W$ doesn't depend on the arrivals after it. In steady state, the number $N$ in the system has the distribution of the number of arrivals during a time $W$: given $W = w$, it is a Poisson with mean $\lambda w$.
:::
::: demonstracao
When an item leaves, those left behind are exactly those who arrived during its stay, because departures follow the order of arrival. Since $W$ doesn't depend on later arrivals, that number is, given $W=w$, a Poisson with mean $\lambda w$. This describes the occupancy *left behind by whoever departs*. It remains to move to an arbitrary moment. The occupancy changes one at a time, so every step up from $k$ to $k+1$ is followed, sooner or later, by a step down from $k+1$ to $k$; in steady state the two frequencies are equal, and arrivals find $k$ as often as departures leave $k$. And, with Poisson arrivals, whoever arrives sees the average over time. The three distributions coincide. $\blacksquare$
:::

The outline follows Whitt's [@whitt1991, p. 265]. The ordinary law comes back when you take the mean: $E[N] = \lambda E[W]$. The second moment is new. For a Poisson with mean $\lambda w$, $E[N(N-1)] = \lambda^2 w^2$, so

$$ E[N(N-1)] = \lambda^2 E[W^2] \qquad \text{and} \qquad \operatorname{Var}[N] = \lambda^2 \operatorname{Var}[W] + \lambda E[W] $$

A queue counter, with no stopwatch at all, gives the standard deviation of the wait. And it gives approximate percentiles. There are $k$ or more arrivals during $W$ exactly when the $k$-th arrival comes before $W$ ends, and that arrival happens close to $k/\lambda$, with relative deviation $1/\sqrt{k}$. So the 95th percentile of the wait is close to the 95th percentile of the queue divided by $\lambda$, and the approximation improves as the queue gets longer.

The experiment uses a queue with one server at 80% use. Three quarters of the requests take half a second, and a quarter take two and a half. It compares order of arrival with reverse order, in which the last to arrive is served first.

```python rodar
from collections import Counter, deque
from random import Random

RATE = 0.8


def simulate(take, customers=100_000):
    rng = Random(2)
    arrivals, now = [], 0.0
    for _ in range(customers):
        now += rng.expovariate(RATE)
        arrivals.append(now)
    services = [0.5 if rng.random() < 0.75 else 2.5 for _ in arrivals]
    queue, waits, events, following, clock = deque(), [], [], 0, 0.0
    while following < customers or queue:
        if not queue:
            clock = max(clock, arrivals[following])
        while following < customers and arrivals[following] <= clock:
            queue.append(following)
            following += 1
        who = take(queue)
        waits.append(clock - arrivals[who])
        events += [(arrivals[who], 1), (clock, -1)]
        clock += services[who]
    return sorted(waits), sorted(events)


def from_the_queue(events):
    time_with, inside, before = Counter(), 0, 0.0
    for moment, step in events:
        time_with[inside] += moment - before
        inside, before = inside + step, moment
    mean = sum(n * t for n, t in time_with.items()) / before / RATE
    second = sum(n * (n - 1) * t for n, t in time_with.items()) / before / RATE**2
    accumulated, p95 = 0.0, 0
    while accumulated + time_with[p95] < 0.95 * before:
        accumulated += time_with[p95]
        p95 += 1
    return mean, (second - mean**2) ** 0.5, p95 / RATE


def show(name, take):
    waits, events = simulate(take)
    mean = sum(waits) / len(waits)
    deviation = (sum((x - mean) ** 2 for x in waits) / len(waits)) ** 0.5
    p95 = waits[int(0.95 * len(waits))]
    print(f"{name}, by the clock:   mean {mean:.1f} s, deviation {deviation:.1f}, p95 {p95:.1f}")
    print(
        "{}, from the queue: mean {:.1f} s, deviation {:.1f}, p95 {:.1f}".format(
            name, *from_the_queue(events)
        )
    )


show("arrival order", deque.popleft)
show("reverse order", deque.pop)
```

In order of arrival, the queue delivers the mean, the deviation and the percentile. In reverse order, the **same** queue, with the same mean wait, hides a deviation almost three times larger and a 95th percentile well above the calculated one. The ordinary law passed in both cases. The distributional one demands the order.

In a connection pool, departures don't follow arrivals, because a short query overtakes a long one. Apply the distributional version to the waiting queue *in front of* the pool, which is usually served in order. Since the total wait of a request that splits into several depends on the slowest, the next step belongs to [aula:cauda].

# quebre
## The wrong boundary: the mistake that gets through code review
The lesson's mistake, milliseconds in place of seconds, comes out a thousand times too large and someone notices. The expensive mistake is the one that comes out 2 times too large.

- The rate comes from the load balancer, which also counts requests answered by the cache. The time comes from the database. The product is the occupancy of nothing.
- The time comes from **completed** requests. The ones that got stuck ten minutes ago haven't completed, don't enter the average and are holding connections.
- Some of the arrivals are refused. The rate that gets in is $\lambda(1 - \beta)$, where $\beta$ is the fraction refused. Whitt uses the law in exactly this way: any three of the quantities (arrivals, refusals, time and occupancy) determine the fourth [@whitt1991, p. 248].

**Before multiplying, write the boundary in one sentence**, and check that all three numbers were measured on it.

## The boundary also decides who gets the blame
Swapping the boundary without noticing is a mistake in the sum. Choosing the boundary that favours your own team is something else, and it nearly always happens with no ill will. The scene is composite and fictional, with made-up numbers.

A farm insurer receives 60 hail claims a day. Hermínia, the director, set the target: an assessor's report within 5 days. Leônidas, who heads the assessors, shows 4.0 days, with a green board. Cremilda, who looks after the farmers, shows something else: from the phone call to the money, 15 days. In the meeting, each thinks the other is making it up.

Ask for the occupancies and the law settles the fight over numbers in a minute.

| Stretch | Who looks after it | Claims sitting there | Mean time |
|---|---|---|---|
| From the phone call to the complete file | nobody in particular | 300 | 5 days |
| From the complete file to the report | Leônidas | 240 | 4 days |
| From the report to the payment | finance | 360 | 6 days |
| From the phone call to the payment | Hermínia, on paper | 900 | 15 days |

Both were right, each within their own boundary. **And Leônidas's boundary starts when the last document arrives.** Is a photo missing? The claim goes back to the farmer, and the days it spends going back count for nobody.

### Why the boundary ended up there
Leônidas didn't choose it to protect himself. He inherited the board, and the rule has its logic: an assessor can't set out without the location of the field. He is afraid of answering for a wait he doesn't control, with 11 people for 60 claims a day.

Cremilda hears what the board doesn't show. Damião, who lost his maize, is calling for the third time: the window for replanting closes in nine days. She has stopped quoting the target on the phone, because it sounds like mockery.

Hermínia wanted speed for the farmer. She wrote "report" because that was the date the system already kept. Her sentence became everybody's boundary.

### What happened when the clock counted for a rating
Gwyn Bevan and Richard Hamblin studied English ambulance services, judged by one target: to reach 75% of the most serious calls within 8 minutes. The rule said the clock started once the details of the call had been taken down. In practice, there was troubling variation in how times were recorded. The decision on which calls were serious was left to each service, and the proportion varied fivefold between them [@bevan2008, section 3.4].

A fresh analysis found times "corrected" by hand in around a third of the services. In the service where the practice was discovered, the main cause given was a culture in which staff felt under pressure to record the right answer. But the same paper contradicts anyone who concludes that targets are useless. The strongest corrections would explain 6% at most, and the improvement reached 20% [@bevan2008, section 3.5]. The number improved, and a good part of the improvement was real. These are ambulances with a public rating, not insurance. The question that carries over is a modest one: **when does the clock start, who decides that, and what happens before it?**

### The choice, and who loses by it
Cremilda asks for a single target, from the phone call to the payment. Leônidas answers that he will be punished for finance's delay. Both are right again. A target on the total alone leaves three teams pointing at one another. Three separate targets repeat what already exists.

Hermínia decides on a board with the total on top and the three occupancies underneath, adding up to 900, with no gap between them. The stretch with no owner becomes Cremilda's, with one more person, taken from Leônidas's team. A claim sent back for a missing document goes on counting its days. For three months, the total won't enter anybody's appraisal.

The cost is visible. Leônidas loses an assessor and the green board, and the report goes up to 4.4 days in the first month. Cremilda now answers for a wait she used only to denounce. Hermínia will have to show the board of directors 15 days where she used to show 4. For the farmer, nothing gets better yet: what has changed is that people now know where he is waiting.

::: exercicio Challenge the boundary, not the person
A team presents an excellent mean time, and the people you serve wait three times as long. Write what you would say in the meeting, in up to five sentences.
:::
::: solucao
One version: "Leônidas, your 4 days are right, and I can check them against the 240 claims that are with you. The farmer counts from the phone call, and on that count there are 900 open claims, which gives 15 days. There are 300 sitting there before they reach you and 360 afterwards. I propose showing the three stretches together, adding up to the total, and deciding who looks after the first. What would your team need so that this board didn't turn into blame for other people's waits?"

**Marking, from 0 to 5.** Recognises that the other person's number is right within its boundary (1). States both boundaries with a start and an end (1). Shows that the parts add up to the total, using the occupancies (1). Points to the stretch with no owner (1). Asks about the risk for whoever will be measured (1).
:::

**One step up.** For every mean time, a principal asks for the sentence "from when to when", and adds up the parts before discussing blame. A director notices that the boundary came from her own pen: she wrote into the target the date that took least work to extract, rewarded green for months, and only heard about the 300 claims in the middle because somebody insisted. What she measures with a rating shrinks until it fits the rating.

## Counting at the door gives another number
A 2023 dissertation from UFMG contains an honest case of a kind rarely published. Caio Moreira wrote a queue simulator and compared the result with Little's law. With four servers and Poisson arrivals, everything matched. With one server and more regular arrivals, the numbers stopped agreeing [@moreira2023, p. 18-19].

The law hadn't failed. The program counted how many were in the system **at the moment of each arrival**, and the law is about the average over time. The two counts coincide when arrivals are Poisson, a property known by the acronym PASTA (Poisson arrivals see time averages). The author identifies the cause in the text itself [@moreira2023, p. 19]. The experiment below redoes the comparison with his parameters.

```python rodar
from collections import deque
from random import Random


def simulate(draw_gap, how_many=200_000):
    rng = Random(3)
    now = free = area = seen = 0.0
    inside = deque()
    for _ in range(how_many):
        now += draw_gap(rng)
        while inside and inside[0] <= now:
            inside.popleft()
        seen += len(inside)
        free = max(now, free) + rng.expovariate(4)
        area += free - now
        inside.append(free)
    return seen / how_many, area / free


cases = {
    "regular": lambda r: r.gammavariate(2, 1 / 3),
    "Poisson": lambda r: r.expovariate(1.5),
}
for name, gap in cases.items():
    at_the_door, over_time = simulate(gap)
    print(f"{name} arrivals: at the door {at_the_door:.2f}, over time {over_time:.2f}")
```

For the regular case there is an exact sum. Whoever arrives finds on average $\sigma/(1-\sigma)$ people, where $\sigma$ solves $\sigma = \left(\frac{3}{3 + 4(1-\sigma)}\right)^2$. The solution is $\sigma = 1/4$: substitute it and the right-hand side gives $(3/6)^2$. At the door, $1/3$; over time, $\rho/(1-\sigma) = 0.375/0.75 = 1/2$. The 50% difference is real and doesn't go away with more samples.

The production version of this mistake is recording "connections in use" inside the code that asks for a connection. The graph looks like an occupancy. It is the occupancy seen by whoever arrives. If arrivals come in bursts, it overstates; if they are regular, it understates.

## A system that is full for ever and has no average time
The path-by-path proof assumed that the average of the stays converges. If it doesn't converge, what is left? Wolff and Yao give a short example [@wolff2013, p. 270]. One item arrives per minute. Almost all leave at once. Those arriving at minutes 1, 2, 4, 8, 16 and so on stay until the next one on the list arrives.

```python rodar
def average_up_to(n):
    total, long_one = 0, 1
    for minute in range(1, n + 1):
        if minute == long_one:
            total += long_one
            long_one *= 2
    return total / n


for n in (1023, 1024, 1535, 2047, 2048, 3071, 4095):
    print(f"average of the first {n} stays: {average_up_to(n):.2f}")
```

There is always exactly one item inside: $L = 1$, and the rate is 1 per minute. The average of the stays swings between 1 and 2 for ever. There is no $W$ to put into the formula. The authors even build a case in which $L$ is 2 and the average of the stays grows without limit [@wolff2013, p. 271]. The law is a one-way street: a finite average time guarantees a finite occupancy, and the converse is false.

This sounds exotic until you look for its equivalent. A connection the program forgets to return has a stay without end. While it is open, it doesn't appear in the average duration, which counts only those that have finished. The dashboard shows a normal average time, a normal rate and an occupancy that goes up one step per lapse. **When the occupancy rises and the other two don't, look for what hasn't finished yet.**

## Constant stock can mislead too
Little and Graves tell a similar story about a shop that keeps 100 dolls. It sells two a week and restocks at once. The sum gives a stay of 50 weeks. But dolls with a mauve hat hardly sell, about one every two years, and one restock in ten comes with that hat. Stock stays at 100, sales stay at two, and the shop slowly fills with dolls nobody wants. During that transition, the 50 weeks describe nothing [@little2008, p. 94-95].

Constant occupancy and constant throughput aren't enough as signs of a steady state. The average **age** of what is inside must not be growing either. Swap dolls for stalled tasks on a board, messages that always fail in a queue or abandoned sessions, and the check is the same: follow the age of the oldest item. Messages that fail have a lesson of their own, [aula:dlq].

## The peak of the occupancy can come hours after the peak of the arrivals
Multiplying the busy-hour rate by the average time looks prudent. It works only when the length of stay is short compared with the variation of the day. Ward Whitt and Xiaopei Zhang studied an Israeli emergency department, where stays last hours and the week repeats itself. The periodic version of the law says that the occupancy now adds up the arrivals of each past moment, each weighted by the chance of still being there [@whitt2019, p. 267]:

$$ L(t) = \int_0^\infty \lambda(t - s)\, \Pr[W > s]\, ds $$

```python rodar
from math import exp

curve = [1, 1, 1, 1, 1, 2, 4, 6, 8, 9, 10, 11, 12, 11, 10, 9, 9, 10, 10, 8, 6, 4, 3, 2]
AVERAGE = 1  # arrivals per minute


def rate(minute):
    return AVERAGE * 24 * curve[minute % 1440 // 60] / sum(curve)


def occupancy(stay):
    weights = [exp(-(j + 0.5) / stay) for j in range(12 * stay)]
    return [sum(rate(m - j) * p for j, p in enumerate(weights)) for m in range(1440)]


for stay in (3, 240):
    day = occupancy(stay)
    largest = max(day)
    when = day.index(largest)
    naive = AVERAGE * 24 * max(curve) / sum(curve) * stay
    print(
        f"stay of {stay} min: peak of {largest:.1f} at "
        f"{when // 60:02d}:{when % 60:02d}; highest rate x time = {naive:.1f}"
    )
```

With a stay of 3 minutes, multiplying the peak rate by the time gets it right. With 4 hours, the same sum promises 464 and the real peak is 366, almost seven hours after the peak in arrivals. Batch jobs, long sessions, persistent connections and applications under review look like the second case.

```svg alt="Two curves over 24 hours. Arrivals reach their maximum at midday. Occupancy, with a stay of four hours, rises more slowly and reaches its maximum near 19:00." legenda="Each curve is on its own scale, to compare the shape. The blue line is arrivals, peaking at midday. The dashed pink one is occupancy, peaking near 19:00. Scaling on arrivals would switch machines off at the hour when most people are inside."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M40 190H385" stroke="#94a3b8" stroke-width="2"/><polyline points="45,179 59,179 73,179 88,179 102,179 116,168 130,147 144,125 159,103 173,92 187,82 201,71 215,60 230,71 244,82 258,92 272,92 286,82 301,82 315,103 329,125 343,147 357,158 372,168" fill="none" stroke="#6aaeff" stroke-width="3"/><polyline points="45,122 59,134 73,143 88,151 102,156 116,159 130,157 144,149 159,136 173,122 187,108 201,94 215,80 230,70 244,65 258,64 272,64 286,63 301,61 315,63 329,70 343,81 357,95 372,109" fill="none" stroke="#f472b6" stroke-width="3" stroke-dasharray="8 4"/><path d="M215 60V190M308 61V190" stroke="#a9b7c6" stroke-width="1" stroke-dasharray="3 5"/><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="52" y="212">00:00</text><text x="215" y="212">12:00</text><text x="308" y="212">19:00</text></g><text x="120" y="40" font-size="16" fill="#6aaeff" font-weight="700">arrivals</text><text x="280" y="40" font-size="16" fill="#f472b6" font-weight="700">occupancy</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">time of day</text></svg>
```

## More slots can lower the throughput
Matt Welsh's thesis, from Berkeley, measures a small server that opens one thread per request. Throughput rises up to about 8 threads and falls a long way after that, while response time grows without bound [@welsh2002, p. 18]. The equipment is a server with four 500 MHz processors, and the number 8 won't do for yours. The shape of the curve is what matters: the law still holds at every point, with $L$ and $W$ growing together and $\lambda$ shrinking.

For databases, Schroeder and colleagues limited the number of simultaneous transactions from outside and looked for the smallest limit that did no harm. In every experiment, fewer than 20 were enough for near-optimal throughput and mean time, with a hundred clients or more [@schroeder2006b, section 4]. What influenced the limit most was the number of physical resources used in parallel and the **variability** of the transactions' demands, not the average [@schroeder2006b, abstract].

Recent work reaches a similar conclusion for microservices: the best size for thread and connection pools changes with the response deadline and with the hardware, and allocating too many also hurts. In the authors' example, going from 2 to 4 cores moved the best thread pool from 10 to 30 [@liu2023, p. 44]. That isn't proportional, and the load of a normal day put into the formula wouldn't give that number.

## A pool of six connections against two hundred
The most direct study of pool sizes we found is by Qingyang Wang and colleagues, from 2011. They measured a layered web application, with a web server, application servers, a query distributor and databases, and varied one size at a time. They counted only the replies inside the deadline.

| Set-up | What varied | Published result |
|---|---|---|
| 2 application servers, 2 databases | threads: 6 against 20 | 20 deliver about 40% more, with 6,000 users [@wang2011, p. 5] |
| 4 application servers, 4 databases | database connections: 6 against 200 | **6** deliver about 34% more, with 7,800 users [@wang2011, p. 6] |

In the first set-up, there were too few threads to keep the processor busy. In the second, there were too many connections: each one created a thread in the distributor, and the Java machine's memory clean-up began to compete for the processor that decided the performance [@wang2011, p. 6]. The same small configuration loses in one set-up and wins in the other. Copying the number from one service to another is betting on which of the two is yours.

The method they propose uses Little's law, with a care that the sum in your head doesn't have. First, they raise the load until they find the point at which the critical resource saturates. Then they apply $L = XR$ with the throughput and time **measured at that point**, and use the result as the size. In the set-up with 4 databases, the distributor processed 2,728 queries per second at 8.2 ms each: 22.4 in progress [@wang2011, p. 11]. The law didn't predict the saturation point. It converted a measurement into a limit.

Compare that with the lesson's decision. The 15 connections came from the load of a normal day, and 30 is headroom above them. Wang's method would give something else: how many simultaneous queries the *database* can make use of before they only get in each other's way. The two numbers answer different questions, "how many do I need?" and "how many does it help to have?". If the second is smaller than the first, no pool size will solve it.

The study has limits that the authors and its age make clear: a single test program, simulated users who wait for the reply (a closed system), equipment from 2011 and logging switched on, which cost 10% to 20% of the throughput [@wang2011, p. 10].

## Outside computing: hospitals
An emergency department has arrivals, stays and occupancy, and the law has become a staffing tool. Little describes the work of Mark Harris in a company that runs hundreds of them: the law gives the minimum number of doctors, and the rule of thumb adds 10% to 20%, because variation charges its price near the limit [@little2011, p. 546]. He also describes William Lovejoy and Jeffrey Desmond's study of patients under observation, who spent 1.14 days on average in expensive beds. The analysis pointed to a unit of 14 beds, with an estimated annual return of 5.8 million dollars [@little2011, p. 547]. It is one hospital's estimate, made before building, and not a result measured afterwards.

The case in which the short sum failed is more instructive. In 2020, Quentin Leclerc and colleagues compared predicted with actual occupancy by covid-19 patients in English hospitals. Using one average stay per type of bed **underestimated** the occupancy. Separating the patients' pathways (ward, ward and then critical care, and others) raised the predicted peak by about 17% for ward beds and 18% for critical care, closer to what was observed in one London hospital [@leclerc2021]. The same method, with national averages, did not reproduce the country's occupancy, and the authors point to stays that differ between regions.

The lesson for capacity has two parts, and the reading is this lesson's own. A single average mixes populations with different pathways, and treats someone who goes from the ward to critical care and back as if they used one type of bed. And the epidemic wasn't a steady state: on the way up, occupancy depends on past arrivals, as in the periodic equation above, and not on one rate times one time.

## Outside computing: warehouses and factories
In the Spanish warehouse, the authors used the law as a ruler. For each pallet, they compared the length of stay with what the number of arrivals during the stay would lead you to expect. Most fell close to the predicted line. A separate group, in almost every flow, was well above it: pallets that arrived before the weekend and left on Monday [@miguel2026, p. 9]. The delay came not from too much load but from the calendar. More people won't solve it; changing Friday's cut-off rule will.

In production, the formula appears as cycle time equals work in progress divided by throughput, and the temptation is to read it as a recipe: cut the work in progress and the time falls. Little and Graves recall what has to be true. What goes in must come out, nothing may be lost, and the age of what is inside must be neither growing nor shrinking [@little2008, p. 93-94]. And the condition that matters most to the manager is missing: the throughput has to stay the same after the cut. The law doesn't promise that.

## Outside computing: software teams
The lessons [aula:kanban] and [aula:littleproc] deal with the use on the board. What matters here is the quality of the evidence.

- **A favourable case.** In a health software unit at Siemens, 85% of stories finished within 71 days before the change, and within 43 days in the first release with a limit on work in progress [@vacanti2014, p. 8]. The authors took part in the change, there was no comparison group, and other practices changed at the same time.
- **A larger study with a mixed result.** Dag Sjøberg analysed more than 8 thousand items from five teams over four years. Less work in progress came with shorter lead times, as expected. But more work in progress came with **more** productivity, against what is usually argued [@sjoberg2018].
- **A mistake of vocabulary.** A Finnish dissertation from 2015 defines cycle time as the time between starting and finishing an item, and then writes that the total time is the quantity in progress multiplied by the cycle time [@leskinen2015, p. 29]. With that definition, the formula isn't Little's law. It is only if "cycle time" means the gap between two deliveries, which is $1/\lambda$. Both senses circulate in the management literature, and swapping one for the other multiplies the lead time by the number of items.

The correlation between work in progress and lead time deserves extra care. If the throughput varies little, $W = L/\lambda$ **forces** the two to move together. Finding the correlation confirms the arithmetic, and not that limiting work *causes* shorter lead times. The question with empirical content is the other one: what happens to the throughput? Sjøberg's result is interesting at that very point, and asks to be repeated in other companies.

::: limite What the law guarantees and what it leaves open
It guarantees the equality between three averages measured on the same boundary, up to the edges. It leaves open whether an equilibrium exists, how much the occupancy swings, how time reacts to occupancy and which of the three quantities changed first. Any sizing exercise has to answer those four questions with measurement or with an additional model.
:::

# agora
## Reading an incident with three numbers
Before the exercises, a use that fits into an on-call shift. Ask for the three measurements, on the same boundary, before and during the problem.

| Arrivals | Occupancy | Time | Likely reading | Next question |
|---|---|---|---|---|
| up | up equally | steady | more demand, and the system is coping | how far does the headroom go? |
| steady | up | up equally | something got slow, with no new customers | which dependency got worse? |
| up | up more | up | occupancy is feeding the slowness | which resource is saturated? |
| down, measured at the exit | steady at the ceiling | up | the slot limit held | how many are being refused? |
| steady | up | steady | the measurements don't add up | who used another boundary, or forgot the stuck requests? |

The last row is the most valuable. The three quantities can't do that together over a long period, so one of the instruments is wrong. The table is this lesson's reading and shows where to start, without proving the cause.

## From a sum in your head to a proof
::: exercicio Warm-up
A service receives 1,200 requests a minute and each takes 250 ms on average. How many are in progress? The dashboard shows 9. What do you check first?
:::
::: solucao
That is 20 per second, and $20 \times 0.25 = 5$. The dashboard shows almost double. Check whether the time includes waiting for a connection, whether failed requests enter the average and whether the dashboard number is an average over time or a reading taken on arrival.
:::

::: exercicio Data in transit
A 1 Gbit/s link joins two data centres with a round trip of 80 ms. How many bytes must be in transit to use the whole link? With a window of 64 KiB, what is the maximum throughput?
:::
::: solucao
By the law, $L = 10^9 \times 0.08 = 8 \times 10^7$ bits, or 10 MB. With 64 KiB in transit, $\lambda = L/W = \text{65,536} \times 8 / 0.08 \approx 6.6$ Mbit/s, less than 1% of the link. This is the limit that prompted the extension to the standard [@rfc7323].
:::

::: exercicio Two classes of query
Of the 50 queries per second, 40 take 100 ms and 10 take 1,065 ms. How many connections does each class use on average? If you reserve a separate pool for the slow ones, what size does the rule $a + 3\sqrt{a}$ give each?
:::
::: solucao
The fast ones use $40 \times 0.1 = 4$; the slow ones, $10 \times 1.065 = 10.65$. The sum is 14.65, the same as the sum with the 293 ms average: the law holds class by class [@little2011, p. 539]. The slow ones are 20% of the arrivals and 73% of the occupancy. With the rule, $4 + 3 \times 2 = 10$ and $10.65 + 3 \times 3.26 \approx 21$. That is 31 in total, against 27 in a single pool. Four more connections buy the guarantee that the slow ones don't block the fast ones.
:::

::: exercicio The test that misleads
A load test uses 50 virtual users. Each waits for the reply, thinks for 1 second and asks again. The response time is 250 ms. (a) What is the throughput? (b) The database gets worse and the response goes to 2 seconds. What does the test show? (c) What would happen in production, with constant arrivals equal to those in (a)?
:::
::: solucao
(a) Apply the law to the whole cycle, with the 50 users inside the boundary: $50 = X (0.25 + 1)$, so $X = 40$ per second. This is the interactive response time formula [@denning1978, p. 237]. (b) $X = 50/3 \approx 16.7$ per second, with 33 requests in progress. The test relieves the database when it gets worse. (c) With a constant 40 per second there would be $40 \times 2 = 80$ in progress, and the time would probably get worse still. The test understated the occupancy by more than two times.
:::

::: exercicio Choosing the limit
Use Erlang's C formula to find the smallest pool in which fewer than 5% of the queries wait, with the normal database and with the database 3 times slower. Compare with the lesson's limit of 30.
:::
::: solucao
```python rodar
def chance_of_waiting(slots, load):
    blocking = 1.0
    for k in range(1, slots + 1):
        blocking = load * blocking / (k + load * blocking)
    return blocking / (1 - load / slots * (1 - blocking))


def smallest_pool(load, tolerance):
    slots = int(load) + 1
    while chance_of_waiting(slots, load) >= tolerance:
        slots += 1
    return slots


for name, load in (("normal", 14.65), ("slow", 43.95)):
    slots = smallest_pool(load, 0.05)
    headroom = (slots - load) / load**0.5
    print(f"{name} database: {slots} connections,", end=" ")
    print(f"headroom of {headroom:.1f} roots of the load")
```
The limit of 30 covers the normal day with room to spare. With the slow database, the load of 43.95 is above 30, and no short wait solves it: the queue would grow without end. That is why the lesson's decision includes refusing. The limit wasn't made to serve the bad day, but to stop it spreading. Notice that the headroom in roots of the load is similar in the two cases, which is what the square-root rule promises.
:::

::: exercicio Qualifying level
Arrivals happen exactly every $h$ units of time, and the lengths of stay are independent, with the same distribution and unlimited slots. (a) Write the mean and the variance of $N$ at one moment. (b) Prove that the variance is smaller than in the Poisson case with the same mean. (c) Evaluate it for the lesson: $h = 20$ ms and times uniform between 100 and 500 ms.
:::
::: solucao
(a) Observe a moment at which the arrivals happened $u, u+h, u+2h, \dots$ ago. Arrival $j$ is still present with probability $p_j = \Pr[W > u + jh]$, independently. So $N$ is a sum of independent variables that are 0 or 1, with $E[N] = \sum p_j$ and $\operatorname{Var}[N] = \sum p_j (1 - p_j)$. (b) In the Poisson case the variance equals the mean, $\sum p_j$. Since $p_j(1-p_j) = p_j - p_j^2$, the difference is $\sum p_j^2$, positive whenever some arrival can be present. (c) Approximate the sum by the integral: $\frac{1}{h}\int_0^\infty p(1-p)\,du$. Up to 100 ms, $p = 1$ and the term is zero. From 100 to 500, $p$ falls linearly from 1 to 0, and $\int p(1-p) = 400/6$ ms. The variance is $400/(6 \times 20) \approx 3.3$, against 14.65 in the Poisson case. The standard deviation falls from 3.8 to 1.8. That is why the lesson's simulation, with metronome arrivals, works well with 20 connections and makes 30 look excessive. On the internet, arrivals don't follow a metronome.
:::

::: exercicio The snapshot
Half of the requests last 50 ms and half last 950 ms. (a) What is the average duration? (b) You list the requests in progress at several random moments. What is the average duration of the ones you see, and what fraction are slow? (c) Someone proposes halving the fast ones, because "they are half of the traffic". How much does the occupancy fall?
:::
::: solucao
(a) 500 ms. (b) $E[W^2]/E[W] = (0.5 \times 50^2 + 0.5 \times 950^2)/500 = 905$ ms, and the slow ones are $0.5 \times 950 / 500 = 95\%$ of those seen. (c) The mean falls from 500 to 487.5 ms, and the occupancy falls 2.5%. The same effort on the slow ones would bring it down 47.5%.
:::

::: exercicio Memory per request in a language model
A request with $s$ input tokens and $o$ output tokens takes up memory that grows at every step. With the input read in chunks of $\hat s$, the sum of the memory over the request's life, in units per step, is $g(s,o) = \frac{1}{2}\left[(1 + s/\hat s)\,s + 2os + (1+o)\,o\right]$ [@nie2026, p. 5]. Compare a request with 1,000 in and 500 out with the reverse, for $\hat s = 512$. What changes in the rate the machine can sustain?
:::
::: solucao
In the first case, $g \approx \frac{1}{2}(2{,}953 + 1{,}000{,}000 + 250{,}500) = 626{,}727$. In the second, $g \approx \frac{1}{2}(988 + 1{,}000{,}000 + 1{,}001{,}000) = 1{,}000{,}994$. Both have 1,500 tokens, and the second takes up 60% more memory over time. The limiting rate is the memory divided by $g$ and by the time of each step, so it falls 37% if the step time doesn't change. Counting tokens, or counting simultaneous requests, doesn't see that difference. It is $H = \lambda G$ with a cost that grows while the item waits.
:::

::: exercicio Deviation without a stopwatch
A queue served in order of arrival receives 5 requests per second, Poisson. Random samples give a mean of 10 in the queue and a variance of 60. Work out the mean and the standard deviation of the wait. What does a variance of 60 tell you that a variance of 10 wouldn't?
:::
::: solucao
The mean is $10/5 = 2$ s. From $\operatorname{Var}[N] = \lambda^2 \operatorname{Var}[W] + \lambda E[W]$ we get $\operatorname{Var}[W] = (60 - 10)/25 = 2$, and the deviation is 1.4 s. If the variance were 10, equal to the mean, the wait wouldn't vary: everyone would wait 2 seconds. The excess of the queue's variance over its mean measures the inequality between customers. A variance *smaller* than the mean would be a sign that some assumption had failed, usually that of Poisson arrivals.
:::

## A research plan that fits in one quarter
**Question.** Can you estimate a service's average response time from the arrival counter and the occupancy alone, without tracing requests? With what error?

**Basis.** Song-Hee Kim and Ward Whitt treat the three averages of a finite interval as estimates with uncertainty, recommend confidence intervals from blocks of time and show how to correct the bias of the edges, with data from an American bank's call centre [@kim2013, p. 1030]. They use 20 blocks in a part of the day when arrivals are almost constant [@kim2013, p. 1035].

**Method.** Choose a service with full tracing, which will supply the right answer. Record the occupancy every second and the arrival counter. In stretches of one hour, split into 20 blocks of 3 minutes, work out $L/\lambda$ in each and build the interval. Compare with the average measured by the tracing.

**What to record.** The relative error per stretch, the coverage of the intervals and the effect of the sampling period: redo it with 1, 10 and 60 seconds.

**Threats.** Neighbouring blocks are correlated if the stay is long compared with them. Requests that never finish distort the tracing, and not the occupancy. One service doesn't represent the others.

# lembrar
## Three discussions that go on
::: debate Change the definition or accept the edge?
The law is exact on an arbitrary interval only if the definitions are adjusted. Little, in 2011, also counts as an "arrival" whoever was already there at the start, and measures only the time inside the window [@little2011, p. 539]. Denning and Buzen, in 1978, argued for a whole theory of measures like that, in which every assumption can be checked in the observed period itself [@denning1978, p. 227]. Kim and Whitt prefer to keep the usual definitions and treat the edge as a bias to correct: changing the definition guarantees the equality and harms the interpretation [@kim2013, p. 1031].

Each side is right for one use. To check whether instruments agree, exact equality is the right tool. To infer the average time users feel, or to predict next week, the adjusted definition answers another question. Whitt had already said so in 1991: the measurement version doesn't explain how the averages of the period relate to the long-run limits [@whitt1991, p. 250].
:::

::: debate Limit from outside or let the database decide?
Schroeder and colleagues show that a low external limit preserves throughput and gives control over the order of service [@schroeder2006b]. The same article records the cost: holding transactions outside can let one long one block several short ones, which matters when demand is highly variable. With little variation, limits of around 4 were enough for the mean time; with a lot, it took 8 to 15 [@schroeder2006b, section 4]. A single number of connections, copied between services, ignores the very variable that weighs most.
:::

::: debate What do language model batch figures allow you to conclude?
The article on the vLLM system reports the average number of requests processed together, with a model of 13 billion parameters and 2 requests per second: 7.0 for the competitor that reserves memory for the worst case, 13.6 for the ideal competitor that knows the size of the output, and 30.4 for vLLM [@kwon2023, p. 10]. The authors' explanation is that earlier systems made use of only 20.4% to 38.2% of the memory they reserved [@kwon2023, p. 2].

It is tempting to divide by 2 and conclude that each request spends 15 seconds running in vLLM and 3.5 in the competitor. The sum holds only if both systems *deliver* 2 per second and the boundary is the same. If the competitor is saturated, it delivers less than it receives, and the queue growing outside doesn't appear in the batch. A larger batch doesn't mean a slower request: it means that those who used to wait outside are now inside. The article gives the time per token in another figure, and that is the one that decides. This reading is the lesson's own.
:::

## Open problems
::: aberto Memory that grows while the request waits
Serving a language model takes up GPU memory that increases with every word generated. Counting simultaneous requests isn't enough; you have to add up memory over time, as in $H = \lambda G$. Chengyi Nie, Nian Si and Zijie Zhou define for each request the sum of the memory used throughout its life, and show that the system becomes overloaded when the rate passes the available memory divided by that average sum, measured in time [@nie2026, p. 5]. The link to $H = \lambda G$ is this lesson's reading. With inputs and outputs of similar size, the sum predicted 3.26 requests per second on one GPU, and the measurement gave 3.39; with long-context questions, 0.56 against 0.61 [@nie2026, p. 7]. They report deviations of up to 10% and leave open the architectures that separate the reading and generating phases on different machines [@nie2026, p. 9]. Jim Dai and colleagues show another effect: a cap on requests per batch changes the shape of the stable region, and policies that never leave the machine idle can fail [@dai2025, p. 3]. *How to investigate:* measure the memory per request over time on a server of your own, work out $G$ and compare the rate at which the queue starts to grow with the predicted rate. *Threat to validity:* reuse of memory between requests breaks the sum per item.
:::

::: aberto Adjusting the limit while the system changes
The 2006 article already called the choice of limit an open problem in system design in general [@schroeder2006b, abstract]. In 2023, Jianshu Liu and colleagues still show that the optimal value changes with the deadline and the load, and propose adjusting it in real time [@liu2023, p. 43-44]. *How to investigate:* in a test service, vary the limit slowly, record throughput, time and occupancy, and use the law to reject points at which the three measurements don't add up. *Threat to validity:* the adjustment itself disturbs the system, and two services adjusting at the same time can swing together. *What would change the conclusion:* if a fixed limit, chosen with square-root headroom, comes within a few per cent of the optimum under real loads, automatic control doesn't pay for its complexity.
:::

## What to take to an interview
State the boundary before the formula. Give the three averages with units. Say that the law asks for no distribution, and that for this very reason it doesn't report the peak. Propose headroom based on the root of the load and explain that it assumes independent arrivals. End with the question that separates those who memorised it from those who understood it: *what happens to the time when the occupancy rises?* If the answer is "nothing", the sum in your head will do. If it is "it grows", measure the curve before choosing the limit.
