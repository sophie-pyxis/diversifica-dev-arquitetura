# ideia
## A replica holds an opening stretch of the log
A database that replicates by log turns every change into a numbered line in a **log of changes**. The leader writes the line, commits the transaction and sends the line to the copies. Each copy reads the log in the same order and redoes the changes. If a copy has applied lines 1 to 57 of a log that already has 60, its state is exactly the state the leader had right after line 57.

That property has a name and a definition. Helt and others call it monotonic prefix consistency: what the copy shows always corresponds to a contiguous stretch from the start of the log, and the stretches it shows only ever grow [@helt2022]. That is what the word **prefix** means: a piece that starts at the beginning and has no holes.

::: definicao Asynchronous replica, lag of a write and age of the copy
Number the transactions in the order in which the leader committed them. Transaction $i$ commits at instant $c_i$ and becomes visible on the copy at instant $v_i \ge c_i$, with $v_1 \le v_2 \le \dots$ because the order is kept.
- The **lag of write** $i$ is $v_i - c_i$.
- The **age of the copy** at instant $t$, written $A(t)$, is $t - c_m$, where $m$ is the oldest transaction already committed and not yet visible on the copy. If none is missing, $A(t) = 0$.
- The copy has **staleness bounded** by $L$ when every read made on it at $t$ sees every transaction committed up to $t - L$.
:::

**The first two measures** seem to be about different things: one follows the write, the other looks at the copy. Each controls the other, and that lets you measure one and promise the other.

::: lema Bounding the lag of every write bounds the age of the copy
If $v_i - c_i \le L$ for every transaction, then $A(t) \le L$ at every instant. If there is a transaction with $v_i - c_i > L$, then there are instants at which $A(t) > L$.
:::
::: demonstracao
First part. Let $m$ be the oldest transaction missing at instant $t$. Since it isn't visible, $v_m > t$. By hypothesis, $c_m \ge v_m - L > t - L$, so $A(t) = t - c_m < L$.

Second part. Take $t$ between $c_i + L$ and $v_i$. Transaction $i$ is missing from the copy, and the oldest one missing is no later than it: $c_m \le c_i$. Then $A(t) = t - c_m \ge t - c_i > L$.
:::

**What the bound doesn't promise.** The lemma says that nothing older than $L$ seconds is missing. It doesn't say that the read brings the newest value, nor that people will see their own write if they made it less than $L$ seconds ago. That second promise is the subject of the lesson on reading what I have written.

```svg alt="The leader's log with lines 53 to 60 and, below, the copy with lines 53 to 57 applied and lines 58, 59 and 60 dashed, yet to arrive" legenda="Each square is a change and each colour is an account. The copy always stops at a clean cut, with no holes. Only the accounts in lines 58 to 60 can give a stale read."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="20" y="34" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">leader: lines 53 to 60</text><text x="20" y="134" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">copy</text><rect x="20" y="46" width="39" height="42" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="39.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">53</text><rect x="20" y="146" width="39" height="42" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="39.5" y="173" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">53</text><rect x="65" y="46" width="39" height="42" rx="4" fill="#34d399" stroke="none" stroke-width="2" /><text x="84.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">54</text><rect x="65" y="146" width="39" height="42" rx="4" fill="#34d399" stroke="none" stroke-width="2" /><text x="84.5" y="173" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">54</text><rect x="110" y="46" width="39" height="42" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="129.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">55</text><rect x="110" y="146" width="39" height="42" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="129.5" y="173" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">55</text><rect x="155" y="46" width="39" height="42" rx="4" fill="#c084fc" stroke="none" stroke-width="2" /><text x="174.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">56</text><rect x="155" y="146" width="39" height="42" rx="4" fill="#c084fc" stroke="none" stroke-width="2" /><text x="174.5" y="173" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">56</text><rect x="200" y="46" width="39" height="42" rx="4" fill="#34d399" stroke="none" stroke-width="2" /><text x="219.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">57</text><rect x="200" y="146" width="39" height="42" rx="4" fill="#34d399" stroke="none" stroke-width="2" /><text x="219.5" y="173" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">57</text><rect x="245" y="46" width="39" height="42" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="264.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">58</text><rect x="245" y="146" width="39" height="42" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="264.5" y="173" font-size="16" fill="#fb8b8b" text-anchor="middle">58</text><rect x="290" y="46" width="39" height="42" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="309.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">59</text><rect x="290" y="146" width="39" height="42" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="309.5" y="173" font-size="16" fill="#fb8b8b" text-anchor="middle">59</text><rect x="335" y="46" width="39" height="42" rx="4" fill="#34d399" stroke="none" stroke-width="2" /><text x="354.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">60</text><rect x="335" y="146" width="39" height="42" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="354.5" y="173" font-size="16" fill="#fb8b8b" text-anchor="middle">60</text><path d="M242 98V206" stroke="#facc15" stroke-width="2.5"/><text x="130" y="214" font-size="15" fill="#34d399" text-anchor="middle">a state that existed</text><text x="312" y="214" font-size="15" fill="#fb8b8b" text-anchor="middle">still missing</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M264 92V142"/></circle></svg>
```

## A lagging copy gives the right answer most of the time
The model has a consequence that goes against intuition. A read of Rui's account on a lagging copy is stale only if **Rui's account** appears in the missing stretch. The rest of the database may have changed a thousand times, and the answer is still correct.

So three questions have to be kept apart: how far behind the copy is, how likely a read is to be stale, and what a stale read costs on that screen. The first belongs to the copy. The second depends on writes and reads meeting on the same key. The third belongs to the business. A dashboard that shows only the first doesn't answer the other two.

The second question has been measured on a large scale. For 12 days in August 2015, Lu and others recorded every request made to one in every million objects of Facebook's social graph, more than 2.7 billion requests. Only 0.00039% of vertex reads and 0.00070% of edge reads gave a result that a linearisable system would not have given [@lu2015, p. 7-8]. **Linearisable** means that every read sees the last write already confirmed, as if there were a single copy. The authors put the low rate down to two causes: writes are rare, one in every 450 operations on vertices, and requests cluster in the same place [@lu2015, p. 8].

The same study shows the other side. The "like" edge type, written often and read often, accounted on its own for about 60% of the edge anomalies [@lu2015, p. 9]. The average of a whole system hides the key where the problem lives.

## Where the idea came from: who writes and when it spreads
In 1996 Gray, Helland, O'Neil and Shasha proposed a way of comparing copying schemes, with two questions: does the change reach the copies **inside** the transaction or **after** it? And who may write: one owner or any node [@gray1996, p. 175]?

| | One owner writes | Any node writes |
|---|---|---|
| Spreads inside the transaction | identical copies; the write waits for them | identical copies; conflicts become waits and deadlocks |
| Spreads afterwards | **the replica in this lesson**: a leader and copies that arrive late | copies diverge and someone has to reconcile them |

The warning that gives the paper its title falls on the right-hand column: with ten times the nodes and traffic, the model predicts a thousand times the deadlocks or reconciliations [@gray1996, p. 174]. With one owner per object, conflicts between writes are settled at the owner, and the price left to pay is the stale read. So the choice made in this lesson is already a trade: it accepts stale reads in order not to have conflicting writes.

The paper also gives a capacity limit that many teams discover late. If every node stores everything, every node redoes every write. Two servers that each originate 1 write transaction per second need four units of work between them, not two [@gray1996, p. 176]. A replica multiplies reads; it doesn't multiply writes.

## What each author calls stale
The word "lag" hides at least five measures, and swapping one for another produces false agreement in meetings.

| Authors | How they measure | What it is good for | What it misses |
|---|---|---|---|
| Röhm and others, 2002 | ratio between the time of the last write applied and that of the leader's last write, from 0 to 1 [@rohm2002, p. 3] | letting each query ask for a minimum freshness | which keys changed |
| Yu and Vahdat, 2000 | three axes: numerical error, order error and age [@yu2000, p. 1] | bounding "how much" and not only "when" | needs the application to declare the weight of each write |
| Bailis and others, 2012 | chance of reading the latest version $t$ seconds after the write, or one of the last $k$ [@bailis2012, p. 777-780] | predicting and comparing configurations | failures, which the model left out |
| Helt and others, 2022 | time between a transaction appearing on the leader and on the copy [@helt2022, p. 3] | proving whether or not a method keeps up with the leader | delivery, which the authors assume is prompt |
| Lyerly and others, 2025 | every read sees what was written 2 seconds ago or more [@lyerly2025, p. 189] | promising something to developers | the person's own write within the 2 seconds |

The program works out several of these measures for the same copy at the same instant. The data are invented.

```python rodar
writes = [("ana", 0.0), ("rui", 2.0), ("ana", 3.0), ("bia", 7.0), ("rui", 7.5), ("ana", 8.0)]
applied = 3
now = 10.0

missing = writes[applied:]
last_on_copy = writes[applied - 1][1]
last_on_leader = writes[-1][1]
print("position:", len(missing), "writes to apply")
print("age of the last one applied:", now - last_on_copy, "s")
print("wait of the oldest one missing:", now - missing[0][1], "s")
print("freshness index:", round(last_on_copy / last_on_leader, 3))
for account in ("ana", "rui", "bia", "leo"):
    print(account, "versions behind:", sum(1 for name, time in missing if name == account))
```

The copy is 3 writes behind. The last one it applied is 7 seconds old. The oldest one missing has been waiting for 3 seconds: this is the age $A(t)$ in the definition. The freshness index gives 0.375. And for Leo's account the lag is zero by any measure, because nobody touched it.

The difference between 7 and 3 matters. Between seconds 3 and 7 nobody wrote anything, so the copy owed nothing. Measuring the time of the last write applied confuses a **quiet leader** with a **stopped copy**, a mistake that comes back in the line-by-line part.

## What resembles a replica and needs different reasoning
- **Cache.** It stores answers, and only those someone asked for. The replica receives every change, asked for or not. In a cache each item has its own age, and two items read together may come from different times. On a prefix replica, everything read in the same snapshot comes from the same time.
- **Backup.** It is there to go back in time. The replica repeats the leader's mistake seconds later: if someone drops the table, the copy drops it too. The GitLab case, in the part that breaks on purpose, shows what happens when both fail together.
- **Quorum copy.** The read asks several copies and compares versions. That is the subject of the lesson on quorum and consensus.
- **Read model.** It lags too, but it stores the data in another shape, made for one screen.

Sousa, in a doctoral thesis defended at the Federal University of Ceará, in Brazil, proposes a mixed arrangement for cloud databases: a small group of copies updated inside the transaction and a read group updated afterwards, with one queue per copy. When a query arrives that touches data with a pending change, the copy applies the queue before answering [@sousa2013, p. 77-79]. The thesis shows that "synchronous or asynchronous" isn't a property of the whole system. It is a decision per copy and, as you will see, it can be made per transaction.

# imagine
## Where the restaurant board helps and where it misleads
The board gets the essential point right: it shows a state the kitchen really had, and whoever reads it gets no warning that it has gone out of date.

It misleads on three points. The first is content. Whoever rewrites the board copies only the current dish, and a change that lasted five minutes may never appear. A log-based replica applies **every** change, in order. That is what lets it take the leader's place, and that is what makes it lag when there are many changes.

The second is pace. In the story, the delay comes from someone being slow to walk past the door. In a database it is born in three places: the journey over the network, the queue of changes waiting to be applied and the competition with the queries the copy itself serves. The queue is the one that grows without a ceiling.

The third is the number of boards. With one, you see the past, but in order. With two boards updated at different times, you may read the new dish on one and the old dish on the other. That is Davi's case in the part that breaks on purpose.

# preveja
## Five predictions that tend to fail
Anyone who designs a screen on top of a replica makes predictions, nearly always without noticing. These five turn up in incidents and in published measurements.

**"The average lag is small, so all is well."** Meta's replication service delivered 99.993% of changes within 2 seconds, and even so the team built another system for the tail alone. Product teams asked what the **maximum** lag between regions was, and the honest answer ran from milliseconds to hours [@lyerly2025, p. 187-197]. One developer went as far as writing a loop that polled the database for up to 40 minutes waiting for a piece of data [@lyerly2025, p. 188].

**"The chance of reading the new value rises gradually."** In 2010, Wada and others wrote a value every 3 seconds to a cloud service, SimpleDB, and read it 50 times a second for 11 days. The chance of reading the new value stayed near 33% from the instant of the write until 450 milliseconds, and then it jumped: at 507 milliseconds it was already 98% [@wada2011, p. 135-136]. A plateau and a step, with no slope. The authors imagine three copies, one immediate and two that hold the change for half a second, and they label that explanation as conjecture [@wada2011, p. 140].

**"Whoever has seen the new value doesn't go back to the old one."** In the same experiment, among pairs of consecutive reads inside that window, 23.36% saw the new value and then the old one. The second read was practically independent of the first [@wada2011, p. 136].

**"More copies make reads fresher."** It depends on which sum you do. For a read sent to a copy at random, more copies make the moment right after the write worse: in one of the configurations modelled by Bailis and others, the chance of reading the new value at the moment of commit falls from 57.5% with 2 copies to 21.1% with 10 [@bailis2012, p. 784]. But when a copy lags because it is serving too many reads, adding copies lowers the load on each and lets it catch up with the leader. That is what GitHub did in 2018 to get out of an outage [@github2018]. Both statements are true because the lags have different causes.

**"Two million lines are missing and we apply a thousand a second: half an hour and it's done."** The sum forgets the changes that keep arriving. GitHub published an estimate of two hours by straight-line extrapolation, and the recovery of the copies followed another, slower curve, because Europe and the United States woke up and writes went up [@github2018]. The next part does this sum in full.

::: debate Are stale reads rare or common?
Two studies seem to contradict each other. Lu and others found one anomaly in hundreds of thousands of reads [@lu2015]. Yang and others measured, on an Alibaba trading workload in which half the requests are reads, that about 98% of the reads on the copy were stale [@yang2023, p. 3763].

The questions are different. The first counts reads of **any** object in a social network, with one write in every 450 operations and caches that already protect whoever wrote. The second uses a workload in which half the requests alter data and the reads fall on what has recently changed. A percentage of stale reads quoted without the share of writes and the relationship between writers and readers tells you nothing about your own system.
:::

# rodar
## Why the lag isn't a fixed number
The program in this part used a fixed 3 seconds. In production, lag is the sum of two terms that behave in opposite ways:
$$ v_i - c_i = \underbrace{D_i}_{\text{delivery}} + \underbrace{Q_i}_{\text{queue and apply}} $$
Delivery $D_i$ has a physical floor and varies little. The queue $Q_i$ is zero nearly always and enormous now and then. The three models below deal with one regime each: normal load, a peak and heavily contended accounts.

## Under normal load, spare capacity decides the tail
Suppose changes reach the copy at random, at an average rate $\lambda$, and the copy applies one at a time, at an average rate $\mu > \lambda$. With Poisson arrivals and exponential apply times, the total time a change spends on the copy, waiting plus being applied, follows an exponential distribution with parameter $\mu - \lambda$ [@adan2015, p. 33-34]:
$$ \Pr[Q > t] = e^{-(\mu - \lambda)\,t} $$
The 99th percentile, the value that only 1% of changes exceed, comes from setting the right-hand side to 0.01:
$$ t_{99} = \frac{\ln 100}{\mu - \lambda} $$
What sits underneath is the **spare capacity** $\mu - \lambda$, and not the rate $\mu$. Going from 90% to 95% load halves the spare capacity and doubles the tail, with nothing having broken. The program compares the formula with a simulation of 400 thousand changes per line.

```python rodar
import math
import random


def simulate(load, mu=1000.0, changes=400_000):
    wait, lags = 0.0, []
    for _ in range(changes):
        service = random.expovariate(mu)
        lags.append(wait + service)
        wait = max(0.0, wait + service - random.expovariate(load * mu))
    return sorted(lags)[int(0.99 * changes)]


random.seed(14)
for load in (0.5, 0.8, 0.9, 0.95):
    formula = math.log(100) / (1000.0 * (1 - load))
    print(
        f"load {load:.0%}: p99 by formula {formula * 1000:5.1f} ms, simulated {simulate(load) * 1000:5.0f} ms"
    )
```

The values are small because the rate chosen is high, a thousand a second. The shape is what counts: the same team that sees 9 milliseconds at half capacity sees ten times that at 95%.

::: limite What this model leaves out
Real arrivals come in bursts, one change may be a load of a million rows, and applying several in parallel alters the sum. All of these fatten or thin the tail. Use the formula to understand why spare capacity is in charge. To promise a number, measure.
:::

## At a peak, lag is still getting worse after the load has dropped
Now the arrival rate exceeds capacity for a time $T$. Chance matters less, and a fluid model applies: the queue fills at the difference between the rates and empties at the difference between the rates.

Let $\lambda_1 > \mu$ be the peak rate, $\lambda_0 < \mu$ the normal rate, and let the peak run from 0 to $T$. The longest queue comes at the end of the peak:
$$ B_{\max} = (\lambda_1 - \mu)\,T $$
After the peak it falls at rate $\mu - \lambda_0$, and the copy only catches up at
$$ t_{\text{end}} = T + \frac{(\lambda_1 - \mu)\,T}{\mu - \lambda_0} $$

Lag in **time** tells another story. By instant $t$ the copy has applied $\mu t$ changes. The change it is applying arrived at instant $\mu t / \lambda_1$, for as long as changes from the peak remain. The lag is the difference:
$$ t - \frac{\mu t}{\lambda_1} = t\left(1 - \frac{\mu}{\lambda_1}\right) $$
This expression **grows** with $t$ and goes on growing after $T$, until the last change from the peak is applied, at $t^{*} = \lambda_1 T / \mu$. There the lag is at its worst:
$$ t^{*} - T = T\left(\frac{\lambda_1}{\mu} - 1\right) $$

::: exemplo An hour of peak at Banco Alameda, with invented numbers
The copy applies 1,000 changes a second. From 12:00 to 13:00, 1,500 a second arrive. The longest queue, at 13:00, is $500 \times 3600 = 1.8$ million changes. The lag at 13:00 is 20 minutes. The chart of writes returns to normal, the team relaxes, and at 13:30 the lag reaches 30 minutes, the worst of the day.
:::

```python rodar
capacity = 1000
peak, peak_minutes = 1500, 60


def queue_and_lag(normal):
    arrived, applied, minute = [0], 0, 0
    worst_queue, worst_lag = (0, 0), (0, 0)
    while True:
        minute += 1
        rate = peak if minute <= peak_minutes else normal
        arrived.append(arrived[-1] + rate * 60)
        applied = min(arrived[-1], applied + capacity * 60)
        origin = next(m for m, total in enumerate(arrived) if total >= applied)
        worst_queue = max(worst_queue, (arrived[-1] - applied, minute))
        worst_lag = max(worst_lag, (minute - origin, minute))
        if applied == arrived[-1]:
            return worst_queue, worst_lag, minute


for normal in (600, 800, 900, 950):
    queue, lag, end = queue_and_lag(normal)
    print(
        f"normal {normal}/s: queue {queue[0]:,} at min {queue[1]}; "
        f"lag {lag[0]} min at min {lag[1]}; caught up at min {end}"
    )
```

The table holds three lessons. The longest queue and the worst lag come at different moments, so a dashboard that shows only the queue announces improvement while the screens get worse. The worst lag doesn't depend on the normal rate. And the end depends on it a great deal: at 600 a second the copy catches up at minute 135; at 950, at minute 660, eleven hours after the start. Going from 80% to 95% normal load multiplies the recovery time by four.

```svg alt="Chart from 0 to 210 minutes: the queue rises until minute 60 and falls to zero at 210; the lag in time rises until minute 90 and only then falls" legenda="Solid line, the queue. Dashed line, the lag people feel. Between minutes 60 and 90 the queue is already shrinking and the lag still grows. Each curve has its own scale."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M40 30V220H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="40" y="40" width="97.14285714285714" height="180" rx="0" fill="#22303f" stroke="none" stroke-width="2" /><text x="88.57142857142857" y="56" font-size="15" fill="#a9b7c6" text-anchor="middle">peak</text><path d="M40.0 220L137.1 60L380.0 220" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M40.0 220L185.7 120.8L380.0 220" fill="none" stroke="#facc15" stroke-width="4" stroke-dasharray="9 5"/><text x="146.85714285714286" y="62" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">queue</text><text x="146.85714285714286" y="192.8" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">lag in time</text><text x="44" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="137.14285714285714" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">60</text><text x="185.71428571428572" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">90</text><text x="380.0" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">210</text><text x="212" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">minutes</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M40.0 220L185.7 120.8L380.0 220"/></circle></svg>
```

The pattern is well known in production. On one shard of Meta's database, the daily insert load exceeded what the copy could apply, the lag reached more than two hours and took another two to return to zero [@helt2022, p. 12].

## On contended accounts, the system average says nothing
The second question from the first part remains: given a lag, how likely is a read to be stale? Suppose account $x$ receives writes at random, at a rate $w_x$, and the copy is $L$ seconds behind. The read is stale when there has been at least one write to $x$ in the last $L$ seconds. In a Poisson process, the chance of there being none is $e^{-w_x L}$, so
$$ \Pr[\text{stale}] = 1 - e^{-w_x L} $$
For an idle account the chance is zero. For an account with many writes a second it approaches 1, however small $L$ is. The system average depends on how the reads are spread. If people read exactly what has changed, the average goes up.

The program assumes 100 thousand accounts with uneven activity: the second gets half of what the first gets, the third gets a third, and so on. There are 500 writes a second in total and 2 seconds of lag. The numbers are invented.

```python rodar
import math


def chances(accounts=100_000, writes=500, lag=2.0):
    weight = [1 / (i + 1) for i in range(accounts)]
    total = sum(weight)
    weight = [w / total for w in weight]
    stale = [1 - math.exp(-writes * w * lag) for w in weight]
    evenly = sum(stale) / accounts
    by_activity = sum(s * w for s, w in zip(stale, weight))
    return stale[0], stale[999], evenly, by_activity


first, thousandth, evenly, by_activity = chances()
print(f"busiest account: {first:.1%}")
print(f"account ranked 1,000: {thousandth:.2%}")
print(f"read of an account drawn evenly: {evenly:.2%}")
print(f"read that follows the activity: {by_activity:.1%}")
```

The same lag and the same database give 0.62% or 46.1%, depending on who reads. The first sum fits an audit that goes through every account. The second resembles an app, where people open an account because something has happened in it. It explains, in miniature, the distance between the two studies in the previous part.

::: experimento Measure your own case in an afternoon
1. Choose a screen and record, for an hour, the key and the instant of each read and each write. Scrambled keys, no personal data.
2. For a lag $L$ of 0.1, 1 and 10 seconds, count the reads with a write to the same key in the preceding $L$ seconds.
3. Set apart the reads in which the write was the person's own. Those are the ones that produce complaints.
The result is a curve of stale reads against lag, and it tells you which bound is worth buying. Threat to validity: an hour on a Tuesday doesn't represent payday.
:::

## The person who reads the old data may be the one who gets blamed
The program showed that everything depends on who is reading. That has a human consequence: stale reads don't spread evenly, and they fall on whoever has **only now** done something. The water company, the people and the numbers in this scene are fictional.

Osvaldo arrives at 10:31 to cut off the water at a house. The tablet says: "account overdue". Nilce shows him on her phone the receipt from 10:12. He checks again, and the screen repeats the answer, with a line underneath: "queried at 10:31". On the form, the option closest to what is happening is "customer claims to have paid". He ticks it, says sorry and cuts the supply. The word "claims" stays on her file.

The tablet reads from a copy, which that morning was 25 minutes behind the leader. All he knew was the world as of 10:06. The time on the screen was the time of the **question**, and nobody there could tell that it wasn't the time of the **data**.

### 0.02% on the dashboard, 4% at the door
Tainá looks after the databases and had a calm dashboard: 1.9 million reads a day on the copies, 380 of them stale, 0.02%. But a disconnection notice makes people pay. Of 480 daily visits, 96 are to people who paid in the previous two hours. With 25 minutes of lag, $96 \times 25/120 = 20$ of those homes show up as debtors. That is 4% of the visits, in the very place where the mistake dries up a family's tap.

Everyone had a reason. Gervásio, in collections, wrote the rule "the system is right" because one in every nine receipts shown at the door was fake. Tainá kept the rule "no new screen reads from the leader", because it spends the day at 82% of capacity. Osvaldo had already been given a warning for putting off a disconnection. And Nilce had paid.

### Was it obedience to the computer?
It looks like a case of blind trust in the machine. Saar Alon-Barkat and Madalina Busuioc tested that idea in three experiments in the Netherlands, the last with 1,345 civil servants. Each person received a score, given by an algorithm or by experts, that contradicted other information in plain view. The great majority **went against the score**, and the algorithm's was followed no more than the human one [@alonbarkat2022, p. 7 and 11 of the PDF].

The second experiment carries a different warning: the advice weighed more when it matched a stereotype about the person being judged. The third, run soon after a scandal over families accused of fraud, didn't repeat that [@alonbarkat2022, p. 1 and 11 of the PDF]. These are questionnaire decisions, about whether to renew an invented teacher's contract, with no boss and no target.

The difference helps to read the scene. Osvaldo **didn't believe** the screen. He had no button, and no authority, to act on what he saw. Training him to "question the system" would demand from him a courage that the rule punishes. And the research leaves Gervásio a question to measure: in which neighbourhoods is the receipt accepted with a smile, and in which does it become "claims"?

### The technical fix solves 20 out of 36
Tainá proposed an exception: the query at the door reads from the leader. That is 480 reads a day, which don't move the 82%. The rule against new screens had been written for millions of them.

But the crews are shown 36 receipts a day. Reading from the leader gets 20 right. Another 12 are payments the bank hasn't reported yet, and for those the leader is behind too: it is a copy of what happened at the bank. Four are fake.

So a second part went in. With a receipt, the disconnection waits 24 hours. That costs four new visits a day, £152. Cutting off the 32 homes that had paid cost £2,432 a day, between the visit and the reconnection, without counting the day with no water. Gervásio accepted with a fair condition: a review in 60 days, because word of the wait will get around, and fake receipts may increase.

The screen changed in two lines. "Data up to 10:06" took the place of "queried at 10:31". And "customer claims" became "receipt from 10:12, later than the system's data". Tainá also asked for someone to reread the old files and ring the families. It was the most expensive part, in hours and in embarrassment.

::: exercicio The screen and the sentence
At a gym, the turnstile refuses entry: "membership fee overdue". The member says she paid ten minutes ago. The turnstile reads from a copy, which today is 15 minutes behind. Write the text on the screen and what the person at reception says, in up to four sentences.
:::
::: solucao
One version. Screen: "I haven't found December's payment. My data runs up to 18:05." Reception: "The system is about 15 minutes behind, so your payment may not have reached us here. Do go in; I'll check at seven. If it hasn't turned up, I'll send you a message and we'll look at it together."

**Marking, from 0 to 5.** The screen says how far the data goes, and not the time of the query (2). The words put the doubt on the system, and not on the person (1). Whoever is at reception has authority to act (1). It says what happens if the payment doesn't appear, with no threat (1). "The system says you haven't paid" scores zero for the whole question, even when said kindly.
:::

**One step up.** A principal adds two columns to the inventory of screens: who suffers if the data is old, and whether that person has a way to contest it. A director looks for her own signature in the scene. The target she approved counts disconnections per day, and the reconnection comes out of another department's budget. Osvaldo met the target at 10:35. The mistake would only ever appear on the neighbour's spreadsheet.

# linhas
## A change makes four stops on its way
In the program, `time + lag <= now` packs into one sum a journey with several stages. In PostgreSQL a change goes through these: the leader writes the line to its own disk; the copy receives the line and writes it to the operating system; the copy forces the line to disk; the copy **applies** the line, and only then can a query see it. The documentation gives each stretch a name and a measure [@pgmedida].

```svg alt="A line with four stops, leader, written, flushed and applied, and three measures that start at the leader and end at each of the other stops" legenda="The three measures start at the same point and stop in different places. Only the last one is about stale reads."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><path d="M50 62H350" stroke="#a9b7c6" stroke-width="3"/><circle cx="50" cy="62" r="13" fill="#6aaeff"/><text x="50" y="34" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">leader</text><circle cx="150" cy="62" r="13" fill="#a9b7c6"/><text x="150" y="34" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">written</text><circle cx="250" cy="62" r="13" fill="#34d399"/><text x="250" y="34" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">flushed</text><circle cx="350" cy="62" r="13" fill="#facc15"/><text x="350" y="34" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">applied</text><path d="M50 99V113M50 106H150M150 99V113" stroke="#a9b7c6" stroke-width="3" fill="none"/><text x="56" y="126" font-size="15" fill="#a9b7c6" text-anchor="start">write_lag: network</text><path d="M50 143V157M50 150H250M250 143V157" stroke="#34d399" stroke-width="3" fill="none"/><text x="56" y="170" font-size="15" fill="#34d399" text-anchor="start">flush_lag: the change is safe</text><path d="M50 187V201M50 194H350M350 187V201" stroke="#facc15" stroke-width="3" fill="none"/><text x="56" y="214" font-size="15" fill="#facc15" text-anchor="start">replay_lag: queries can see it</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M50 62H350"/></circle></svg>
```

| Column in `pg_stat_replication` | From the write on the leader to the notice that the copy has... | Question it answers |
|---|---|---|
| `write_lag` | written it, without forcing the disk | is the network slow? |
| `flush_lag` | stored it on disk | if the leader vanishes now, does the copy have this change? |
| `replay_lag` | applied it | can a query on the copy see this change yet? |

Separating the stops changes the diagnosis. If `write_lag` is low and `replay_lag` keeps growing, the network is fine and the copy can't apply fast enough. The documentation itself suggests that reading: a large gap between what was received and what was applied shows that changes arrive faster than they are replayed [@pgreplica].

## Waiting for the copy may not put an end to stale reads
The four stops explain an expensive mistake. The team turns on **synchronous replication** and concludes that the copy is now always current. In PostgreSQL the wait has levels, and the default level of synchronous replication waits for the change to reach the copy's disk, not its queries [@pgreplica].

| `synchronous_commit` | The commit waits for | Protects against loss | The copy already shows the change |
|---|---|---|---|
| `local` | the leader's disk | no | no |
| `remote_write` | the copy to write, without forcing the disk | in part | no |
| `on` | the copy's disk | yes | **not necessarily** |
| `remote_apply` | the copy to apply | yes | yes, on the synchronous copies |

Durability and visibility are separate purchases. The `on` level pays for at least one network round trip per write [@pgreplica] and still allows the next read on the copy to be stale. The `remote_apply` level settles the read, only on the copies that take part in the wait, and puts the most variable term of all in the path of every write: the apply queue.

The level can be chosen per transaction [@pgreplica]. A large transfer can wait for the copy, and the record of a click need not.

One borderline case deserves a note. If the leader goes down while a transaction is waiting for the copy, on its return it marks the transaction as committed, with no certainty that the copy received it [@pgreplica]. "Synchronous" describes what happens before the person is told of success. It doesn't describe what is on each disk in the middle of an outage.

## Why a copy falls behind even on an identical machine
A copy does less work than the leader: it doesn't interpret the command or choose an execution plan. It looks as if it should always keep up. But the leader runs many transactions **at the same time**, and the copy has to reach the same result in the same order. If the way of guaranteeing the order takes away parallelism, the copy loses.

Cecchet, Candea and Ailamaki reported this in 2008, from installations at customers: hours of downtime when switching leader, because the leader worked in parallel and the copy applied the remainder serially. The usual way out was to slow the leader down [@cecchet2008, p. 3]. Helt and others turned the report into a theorem.

Consider a transaction that inserts a comment and adds 1 to the video's counter. On the leader, each insert runs freely, and only the addition to the counter waits its turn. On the copy, a common method compares whole transactions: if two of them touch the same row, it applies one **after** the other, including the part that had no conflict.

```svg alt="Three timelines: on the leader the inserts run together and the additions queue; on the copy by transaction everything queues; on the copy by row the inserts overlap and only the additions wait" legenda="Each colour is a transaction and yellow is the contended row. By transaction, the copy also queues what had no conflict, and the excess piles up."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="14" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">leader</text><rect x="14" y="34" width="60" height="16" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><rect x="74" y="34" width="30" height="16" rx="3" fill="#facc15" stroke="#6aaeff" stroke-width="2" /><rect x="14" y="54" width="60" height="16" rx="3" fill="#34d399" stroke="none" stroke-width="2" /><rect x="104" y="54" width="30" height="16" rx="3" fill="#facc15" stroke="#34d399" stroke-width="2" /><rect x="14" y="74" width="60" height="16" rx="3" fill="#c084fc" stroke="none" stroke-width="2" /><rect x="134" y="74" width="30" height="16" rx="3" fill="#facc15" stroke="#c084fc" stroke-width="2" /><text x="14" y="122" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">copy, by transaction</text><rect x="74" y="132" width="42" height="18" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><rect x="116" y="132" width="21" height="18" rx="3" fill="#facc15" stroke="#6aaeff" stroke-width="2" /><rect x="140" y="132" width="42" height="18" rx="3" fill="#34d399" stroke="none" stroke-width="2" /><rect x="182" y="132" width="21" height="18" rx="3" fill="#facc15" stroke="#34d399" stroke-width="2" /><rect x="206" y="132" width="42" height="18" rx="3" fill="#c084fc" stroke="none" stroke-width="2" /><rect x="248" y="132" width="21" height="18" rx="3" fill="#facc15" stroke="#c084fc" stroke-width="2" /><text x="14" y="180" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">copy, by row</text><rect x="104" y="190" width="21" height="16" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><rect x="125" y="190" width="21" height="16" rx="3" fill="#facc15" stroke="#6aaeff" stroke-width="2" /><rect x="134" y="210" width="21" height="16" rx="3" fill="#34d399" stroke="none" stroke-width="2" /><rect x="155" y="210" width="21" height="16" rx="3" fill="#facc15" stroke="#34d399" stroke-width="2" /><rect x="164" y="230" width="21" height="16" rx="3" fill="#c084fc" stroke="none" stroke-width="2" /><rect x="185" y="230" width="21" height="16" rx="3" fill="#facc15" stroke="#c084fc" stroke-width="2" /><rect x="214" y="40" width="20" height="14" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="240" y="52" font-size="15" fill="#e6edf3" text-anchor="start">insert a comment</text><rect x="214" y="64" width="20" height="14" rx="3" fill="#facc15" stroke="none" stroke-width="2" /><text x="240" y="76" font-size="15" fill="#e6edf3" text-anchor="start">add to the counter</text><path d="M14 262H386" stroke="#a9b7c6" stroke-width="2"/><path d="M388 262l-9-5v10z" fill="#a9b7c6"/><text x="200" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle">time</text><path d="M272 128V156" stroke="#fb8b8b" stroke-width="3"/><text x="282" y="147" font-size="15" fill="#fb8b8b" text-anchor="start">falls behind</text></svg>
```

::: teorema Applying by transaction doesn't bound the lag
Adapted from Helt and others [@helt2022, p. 4]. On the leader, each operation takes $e$, and a new transaction commits every $e$. Each transaction makes $n$ writes, of which $n-1$ go to rows of its own and the last to a row shared by all. On the copy, each operation takes $d \le e$, each transaction is applied by a single worker, and transactions with a row in common are applied one after the other. If $n\,d > e$, then for any $L$ there is a transaction with lag greater than $L$.
:::
::: demonstracao
Count the transactions from $i = 0$. On the leader, transaction $i$ commits at $c_i = c_0 + i\,e$. All of them share a row, so the copy applies them serially and each takes $n\,d$. Transaction $i$ finishes on the copy at least $n\,d$ after the previous one:
$$ v_i \ge v_{i-1} + n\,d $$
The first starts only after it has committed, so $v_0 \ge c_0 + n\,d$. Repeating the inequality, $v_i \ge c_0 + (i+1)\,n\,d$. The lag is
$$ v_i - c_i \ge (i+1)\,n\,d - i\,e = i\,(n\,d - e) + n\,d $$
Since $n\,d - e > 0$, the right-hand side grows with $i$ without a ceiling. Given $L$, any $i > L / (n\,d - e)$ will do.
:::

**The condition is modest.** With a copy twice as fast per operation, three writes per transaction already break the bound. What counts isn't the speed of each operation but how many the leader can overlap and the copy can't.

The way out is to apply **by row**: only writes to the same row respect an order among themselves.

::: teorema Applying by row bounds the lag, if a worker is free
Suppose the leader holds a row's lock for at least $e$ on each write and releases it only at commit, the copy applies a write in $d \le e$, a worker is always free, and changes reach the copy within $D$ of commit, always with the same delivery time. Then every write is applied within $D + d$ of being committed.
:::
::: demonstracao
By induction on the writes to one row. The first arrives at $c_1 + D$, finds a free worker and finishes at $c_1 + D + d$. Suppose write $k$ finished by $c_k + D + d$. Write $k+1$ to the same row only got the lock on the leader after $c_k$ and held it for at least $e$, so $c_{k+1} \ge c_k + e \ge c_k + d$. It reaches the copy at $c_{k+1} + D$, by which time the previous one has finished, since $c_k + D + d \le c_{k+1} + D$. It starts on arrival and finishes at $c_{k+1} + D + d$. Writes to different rows don't wait for each other.
:::

**This second proof** is the lesson's own and uses generous hypotheses. The paper proves something more general: no correct method can impose fewer constraints than row order, so the leader's parallelism is always within the copy's reach [@helt2022, p. 6]. The program simulates both methods with $n = 8$ and $d = e/2$.

```python rodar
def lag(transactions, n, e, d, by_row):
    copy_done, hot_done = 0.0, 0.0
    for i in range(transactions):
        on_leader = (n + i) * e
        if by_row:
            hot_done = max(hot_done, on_leader) + d
            copy_done = max(on_leader + d, hot_done)
        else:
            copy_done = max(copy_done, on_leader) + n * d
        last = copy_done - on_leader
    return last


for total in (100, 1_000, 10_000):
    t = lag(total, n=8, e=1.0, d=0.5, by_row=False)
    r = lag(total, n=8, e=1.0, d=0.5, by_row=True)
    print(f"{total:6} transactions: by transaction {t:8.1f}, by row {r:.1f}")
```

Applying by transaction, the lag grows by 3 units per transaction, exactly $n\,d - e = 8 \times 0.5 - 1$. Applying by row, it stays at half a unit for ever.

Applying by row creates a new problem: part-way through, the copy may have the counter raised and the comment still missing, a state the leader never had. That is why the method separates **applying** from **showing**. Queries read a snapshot closed at one point in the log, and a new snapshot is published only when every line up to the next point has been applied [@helt2022, p. 6-7]. Visibility moves in steps, and the size of the step counts towards the lag. In the authors' tests, with snapshots every 10 milliseconds, the median lag was 87 milliseconds with no readers and 160 with 16 clients reading non-stop, with a maximum below 300 [@helt2022, p. 9].

## Long reads and replay compete for the same copy
A reporting query on the copy needs certain old versions of the rows to stay where they are. The log arriving from the leader may order them to be removed. On the leader, whoever cleans up waits; on the copy there is no choice, because the clean-up has already happened. Two ways out remain: postpone the apply, and the lag grows for everyone, or cancel the query. PostgreSQL lets the team say how long it will tolerate, with `max_standby_streaming_delay` [@pgstandby].

The design consequence is direct. One copy can't serve well both the dashboard that needs fresh data and the forty-minute report. The documentation recommends a short wait on the copy that exists to take the leader's place, and a long one, even infinite, on the copy that exists for lengthy queries [@pgstandby]. They are two copies with different contracts.

## Who pays for the wait: the write, the read or nobody
Every way of hiding lag moves a wait from one place to another. Yang and others name two. In **commit-wait**, the write finishes only when the copies have applied it. In **read-wait**, the copy asks the leader how far it has got and holds the answer until it gets there [@yang2023, p. 3755].

A sum shows the difference. Suppose $N$ copies with independent, exponential lags of mean $m$. Waiting for **all** of them costs, on average, the largest of the $N$ lags:
$$ E[\max] = m\left(1 + \tfrac{1}{2} + \dots + \tfrac{1}{N}\right) $$
Waiting for **the first** costs the smallest, $m/N$. With three copies and a mean of 10 milliseconds, that is 18.3 against 3.3. With ten copies, 29.3 against 1. Waiting for the first protects against loss if the leader vanishes, and says nothing about reads on the other nine. This sum is the lesson's own, and the derivation is in exercise 5.

With read-wait, only readers pay, and only when the copy really is behind. In return, each read puts a question to the leader. Yang and others measured the effect: with that design, going from 1 to 8 copies raised throughput by only 21.05%, because the questions swamped the leader [@yang2023, p. 3764]. Their proposal holds two ideas that are useful beyond the product. One answer from the leader serves every read that reached the copy **before** the question was sent. And the copy needs to wait only if the missing change is in the table or page that the query touches [@yang2023, p. 3757-3758]. It is the distinction between the copy's lag and the key's lag, put to work.

Some designs arrange the copies in a line. In **chain replication**, by van Renesse and Schneider, the write enters at the first, passes along one by one, and the last answers both writes and reads. Since everything the last one knows has already passed through all of them, the read is always current [@renesse2004, p. 93]. The price is that only one machine answers reads for each object, and the write travels the whole chain. Scale comes from spreading different objects over different chains.

## Measuring lag without being fooled by silence
The intuitive way to measure is to ask the copy for the time of the last transaction applied and subtract it from now. In PostgreSQL that time comes from `pg_last_xact_replay_timestamp()`, and it is the instant at which the transaction was committed **on the leader** [@pgfuncoes]. If nobody writes anything in the small hours, the difference grows by itself, and the alarm rings with the copy in perfect order. The definition part already showed this, with 7 seconds against 3.

The remedy is the **heartbeat**: the leader writes a line with the time at fixed intervals, whether or not there is activity. Meta writes one every 500 milliseconds into the replication stream itself [@lyerly2025, p. 189].

::: teorema What the heartbeat guarantees
The leader writes a heartbeat with its own time every $h$ seconds, in the same sequence as the transactions, and its clock doesn't go backwards. The copy applies in order. If the last heartbeat visible on the copy carries time $s$, and the reader's clock differs from the leader's by at most $\varepsilon$, then the age of the copy at instant $t$ is at most $(t - s) + \varepsilon$. If each change takes at most $D$ to become visible, the measured value never exceeds $D + h + \varepsilon$.
:::
::: demonstracao
The copy has applied the heartbeat written at $s$ and applies in order, so it has applied everything committed before $s$. The oldest transaction missing has $c_m \ge s$ on the leader's clock. The true age is $t' - c_m \le t' - s$, where $t'$ is the current instant on the leader's clock. Since $t' \le t + \varepsilon$, the age is at most $t - s + \varepsilon$.

For the second part, at instant $t'$ every heartbeat written up to $t' - D$ is visible. The most recent of them was written after $t' - D - h$. So $s > t' - D - h$, and the measured value $t - s$ is less than $D + h + (t - t') \le D + h + \varepsilon$.
:::

**The first half** guarantees that the heartbeat never hides lag. The second says how far it can exaggerate: one heartbeat a second is no use for watching a bound of half a second. The example has one copy up to date and another stopped, in a database with no payments for five minutes.

```sql rodar
create table log (second double, kind varchar);
insert into log values (0, 'payment');
insert into log select i * 0.5, 'pulse' from range(1, 601) t(i);

create table copy_state (name varchar, applied_up_to double);
insert into copy_state values ('A, up to date', 299.6), ('B, stopped', 0.2);

select name,
       300 - max(second) filter (where kind = 'payment') as by_last_payment,
       300 - max(second) as by_pulse
from copy_state join log on second <= applied_up_to
group by name order by name;
```

By the last payment, the two copies look the same, at 300 seconds. By the heartbeat, one is half a second away and the other five minutes.

One last caution on reading it: `replay_lag` describes **recent** changes, and the documentation warns that it doesn't predict how long the copy will take to catch up with the leader [@pgmedida]. To predict, use the peak calculation, with the rate that is still arriving.

# quebre
## Davi is one case of a larger class
Each replica in the example answered with a valid prefix. The error came from the composition: two correct reads, on different copies, formed an impossible story. Prefix consistency holds **within** a copy. Across copies it needs the session to carry something or to stay tied to one of them, and Helt and others leave that point outside the scope of the method they propose [@helt2022, p. 3]. The lesson on reading what I have written goes into it in depth. What matters here are the failures in which the whole system goes down.

## GitLab, 2017: the copy that stopped keeping up
On 31 January 2017 GitLab.com had a leader and one copy, used only to take over in case of failure. A rise in load made the copy lag. The leader removed stretches of the log that the copy hadn't yet received, and replication stopped for good. The way out was to rebuild the copy. During that operation, close to midnight, someone on the team deleted the data directory on the wrong server: the leader [@gitlab2017].

The backups didn't help. The daily routine had been failing in silence because of a mismatch in tool versions, and the error notices sent by email were being rejected. The service came back after about 18 hours, from a disk snapshot taken six hours earlier for another purpose. The report estimates at least 5,000 projects, 5,000 comments and 700 accounts lost [@gitlab2017].

It is tempting to remember only the wrong command. The technical sequence teaches more:
1. Lag has a **point of no return**. While the leader keeps the missing stretch, the copy catches up. When it deletes it, the copy ceases to exist as a copy.
2. The distance between the lag and the point of no return is a measure that can be watched. The report mentions no alarm on it.
3. Repairing a copy is a risky operation carried out under pressure, at the worst moment.

PostgreSQL has a safeguard for the first point, replication slots: the leader doesn't delete what the copy hasn't received. The documentation warns of the price: a copy that is switched off makes the leader keep log until the disk fills up, and that is why there is a configurable ceiling [@pgreplica]. The choice is between losing the copy and putting the leader at risk. There is no third option, and it is wise to decide beforehand.

## GitHub, 2018: 43 seconds of network, 24 hours of repair
On 21 October 2018, maintenance work cut the link between two points of GitHub's network on the East Coast for 43 seconds. An automatic system elected new leaders on the West Coast. The old leaders held a few seconds of writes that hadn't reached the other side, and the new ones began taking writes of their own. Neither side contained the other [@github2018].

From then on lag governed the recovery. The service was degraded for 24 hours and 11 minutes. After the leaders returned to the East Coast, dozens of copies were hours behind, and each request had a good chance of landing on one of them. As peak time approached, the lag began to increase. What solved it was adding copies to share the reads and leave each machine with enough breath to apply [@github2018].

One of the busiest clusters had 954 writes that hadn't reached the other side [@github2018]. The figure gives the risk a scale: the loss when the leader changes is, on average, the write rate times the lag at that instant. PostgreSQL's documentation says the same in words: the amount lost is proportional to the delay at the time of failover [@pgreplica].

## The router that brings the leader down
The decision recorded in this lesson sends the read to the leader when the copy is behind. On a normal day it is the right choice. On a bad day it ties two problems into one. The copy lags because it is overloaded. The router removes it. The others receive more reads and lag as well. In the end the leader receives everything, exactly when it is busiest.

The program does this sum with invented numbers: each machine can take 1,000 units of work a second, applying the writes costs 400 on **each** machine and there are 2,200 of reads to share out.

```python rodar
CAPACITY, WRITES, READS = 1000, 400, 2200


def run(copies, removal_cap):
    active = copies
    for step in range(1, 5):
        per_copy = READS / active + WRITES if active else 0
        on_leader = WRITES + (0 if active else READS)
        print(
            f"  step {step}: active copies {active}, at {per_copy / CAPACITY:.0%}, "
            f"leader at {on_leader / CAPACITY:.0%}"
        )
        if active == 0 or per_copy <= CAPACITY:
            return
        active = max(active - 1, copies - removal_cap)


print("4 copies:")
run(4, 4)
print("3 copies, remove every lagging copy:")
run(3, 3)
```

With four copies, each works at 95% and nobody notices anything. The loss of a single machine takes the others to 113%, and the rule "remove every lagging copy" turns the absence of one into the absence of all. The leader ends up at 260% of its capacity.

```svg alt="Load bars: 95% with four copies, 113% with three, 150% with two, 260% with one and 260% on the leader alone, with a line marking 100%" legenda="From top to bottom, the load on each machine after each removal. The line is capacity. The rule that protects from stale reads leads to the last step."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="120" y="46" font-size="15" fill="#e6edf3" text-anchor="end">4 copies</text><rect x="128" y="28" width="91.19999999999999" height="26" rx="3" fill="#34d399" stroke="none" stroke-width="2" /><text x="136" y="47" font-size="16" fill="#14181d" text-anchor="start" font-weight="700">95%</text><path class="move" d="M20 50v16l-5-6m5 6l5-6" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="120" y="86" font-size="15" fill="#e6edf3" text-anchor="end">3 copies</text><rect x="128" y="68" width="108.47999999999999" height="26" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2" /><text x="136" y="87" font-size="16" fill="#14181d" text-anchor="start" font-weight="700">113%</text><path class="move" d="M20 90v16l-5-6m5 6l5-6" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="120" y="126" font-size="15" fill="#e6edf3" text-anchor="end">2 copies</text><rect x="128" y="108" width="144.0" height="26" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2" /><text x="136" y="127" font-size="16" fill="#14181d" text-anchor="start" font-weight="700">150%</text><path class="move" d="M20 130v16l-5-6m5 6l5-6" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="120" y="166" font-size="15" fill="#e6edf3" text-anchor="end">1 copy</text><rect x="128" y="148" width="249.60000000000002" height="26" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2" /><text x="136" y="167" font-size="16" fill="#14181d" text-anchor="start" font-weight="700">260%</text><path class="move" d="M20 170v16l-5-6m5 6l5-6" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="120" y="206" font-size="15" fill="#e6edf3" text-anchor="end">leader alone</text><rect x="128" y="188" width="249.60000000000002" height="26" rx="3" fill="#facc15" stroke="none" stroke-width="2" /><text x="136" y="207" font-size="16" fill="#14181d" text-anchor="start" font-weight="700">260%</text><path d="M224 16V228" stroke="#e6edf3" stroke-width="2.5" stroke-dasharray="6 5"/><text x="224" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">capacity of one machine</text></svg>
```

The trap is that the system had the capacity to run slightly worse, with slightly older reads, and the rule didn't allow it. The authors of Skybridge describe the defence they use: a limit on diverted reads. Above it, the cache answers with what it has and raises an alarm. Whoever can't accept old data asks for the opposite mode, in which the read fails instead of misleading [@lyerly2025, p. 196]. The same paper reports a state that the service couldn't leave without intervention: costlier queries took resources away from replication, which produced more costly queries. The remedy was to give replication priority inside the machine [@lyerly2025, p. 197].

For Banco Alameda, this adds two rules to the decision: never remove more than a fixed fraction of the copies, and reserve a quota on the leader for diverted reads. Payment authorisation uses the quota. The statement waits or shows the time of the data.

## What is fragile in the studies cited
- **Bailis and others (2012).** The model assumes independent times between copies and leaves failures out, and the production distributions were fitted from summaries, not from raw data [@bailis2012, p. 783-785]. Validation was done on three machines. The order of magnitude helps; the second decimal place doesn't.
- **Wada and others (2011).** The authors themselves ask whether anyone can rely on the result and reply that the provider can change everything without notice [@wada2011, p. 141]. They saw no stale reads in Amazon S3, whose documentation at the time promised only eventual consistency for overwrites [@wada2011, p. 137]. Today the documentation promises strong reads after a write [@s3docs]. A measurement in the cloud has an expiry date.
- **Lu and others (2015).** The rates are a lower bound: when in doubt about clocks, the method refrains from accusing [@lu2015, p. 9]. The company studied itself, and the workload is that of a social network.
- **Yang and others (2023), Verbitski and others (2017).** Those who measure are those who sell. In the first, the competitors appear without names. In the second, the lag of the Aurora copy rises from 2.62 to 5.38 milliseconds between 1,000 and 10,000 writes a second, while MySQL's reaches 300 seconds [@verbitski2017, p. 1048]. The comparison is real, and it also picks an opponent that applied changes serially.
- **Helt and others (2022).** The theorem holds for a leader that uses two-phase locking, and the authors warn that the proof that the design keeps up with the leader doesn't extend to any specific implementation [@helt2022, p. 6].

The direction of the results survives these criticisms. The numbers don't. Take the reasoning with you and measure again.

## What the strong alternative costs
The reply "then use synchronous replication with consensus" also has a price measured in Brazil. Ferreira, in a master's dissertation at the Federal University of São Carlos, put a consensus protocol in front of Redis and compared it with native replication: performance fell by a factor of 8.4 to 12.4 [@ferreira2023]. The scope is limited: the test workload had no mix of reads, and the dissertation itself calls for tests closer to real traffic [@ferreira2023, p. 70]. Diana, in a master's dissertation at the University of São Paulo, compared, over wide-area networks, eventual consistency with timeline consistency, in which a master orders the writes, and observed similar performance when accesses have high locality [@diana2013].

Read together, the two works say where the bill comes from. Ordering writes at a nearby owner costs little. Making every write wait for an agreement between machines costs a lot.

# agora
## Exercises, from the counter to the examination board
Try each one before opening the solution. The numbers are invented.

::: exercicio Who can answer
The leader is at line 60 of the log. Copy A has applied up to 60, B up to 57 and C up to 41. Bia's account changed in lines 30 and 58. Caio's, only in 44. Leo's, in 12. Which copies answer correctly for each account? And for a report that adds up the three accounts at the same instant?
:::
::: solucao
Bia: only A, because line 58 is missing from B and from C. Caio: A and B, since line 44 is missing only from C. Leo: all three. A report that needs the **current** total can come only from A. If it accepts the total at a past instant, any of them will do, because each copy shows a state that existed in full. What won't do is adding Bia read on A to Caio read on C: that sum may never have existed.
:::

::: exercicio How many copies to buy
Each machine can take 1,000 units of work a second and the team doesn't go above 70% load. Applying the writes costs 250 units a second on each copy. There are 5,000 reads a second, of 1 unit each, all on the copies. How many copies are needed? And if operations must carry on with one copy out? What happens if the writes double?
:::
::: solucao
Each copy has $700 - 250 = 450$ units for reads. That is $5000 / 450 = 11.1$, so 12 copies, and 13 to tolerate the loss of one. With twice the writes, applying costs 500, 200 are left and 25 copies are needed, 26 with a spare. The reads didn't change and the bill doubled. It is the limit of Gray and others [@gray1996, p. 176] in the form of a budget: each new copy redoes every write. When applying takes up nearly everything, the way out is to divide the data, the subject of another lesson.
:::

::: exercicio The note to customer service
A 30-minute peak brings 2,500 changes a second to a copy that applies 2,000. Then the rate returns to 1,200. Work out the longest queue, the worst lag, when it happens and when the copy catches up. Write the sentence you would send to customer service at minute 30.
:::
::: solucao
Longest queue: $500 \times 1800 = 900$ thousand changes, at minute 30. Worst lag: $30 \times (2500/2000 - 1) = 7.5$ minutes, at minute $30 \times 2500/2000 = 37.5$. Caught up: $30 + 900\,000 / 800 / 60 = 48.75$ minutes.

An honest sentence: "Statements may show data up to 8 minutes old. This will get slightly worse over the next few minutes and should return to normal in about 20 minutes, if activity doesn't rise again. Payments aren't affected." The condition about activity is part of the estimate. It is what was missing from GitHub's public one [@github2018].
:::

::: exercicio Wait for all or wait for one
Prove that the largest of $N$ independent, exponential lags of mean $m$ has mean $m\,(1 + 1/2 + \dots + 1/N)$. Then compare: commit-wait pays this on every write. With read-wait, a fraction $p$ of the reads finds the copy behind and waits $m$ on average. With $R$ reads per write, for which $p$ do the two cost the same total time?
:::
::: solucao
Put the lags in order. The smallest of $N$ exponentials of rate $1/m$ is exponential with rate $N/m$, so its mean is $m/N$. The exponential has no memory: once the first has passed, the remaining $N-1$ start again from zero, and the next takes $m/(N-1)$ on average. Repeating to the last one and adding up gives $m/N + m/(N-1) + \dots + m/1$, which is the result.

A read that finds the copy behind also waits $m$ on average, by the same lack of memory. The cost per write is $R\,p\,m$. The two are level at $p = (1 + 1/2 + \dots + 1/N) / R$. With 3 copies and 20 reads per write, $p = 9.2\%$. Below that, waiting on the read costs less time in total.

```python rodar
m = 10.0
for copies in (2, 3, 5, 10):
    every = m * sum(1 / k for k in range(1, copies + 1))
    first = m / copies
    print(f"{copies:2} copies: wait for all {every:4.1f} ms, for the first {first:4.1f} ms")
print(
    "break-even with 3 copies and 20 reads per write:", f"{sum(1 / k for k in (1, 2, 3)) / 20:.1%}"
)
```

The sum adds up different people's time as if it were worth the same. If the writer is a cashier with a queue in front and the reader is a report, the break-even decides nothing. It also ignores the question each read puts to the leader, the bottleneck Yang and others measured [@yang2023, p. 3764].
:::

::: exercicio A heartbeat for a 2-second bound
The bank promises statements no more than 2 seconds old. In normal operation a change takes at most 0.3 seconds to become visible, and the clocks differ by up to 50 milliseconds. How often can the heartbeat be written so that the dashboard doesn't accuse a healthy copy? Which measured value should take a copy out of rotation?
:::
::: solucao
A healthy copy measures at most $D + h + \varepsilon = 0.35 + h$. The true age can exceed the measured value by up to $\varepsilon$, so the copy should leave when the measurement passes $2 - 0.05 = 1.95$. To avoid false alarms, $0.35 + h \le 1.95$, or $h \le 1.6$ seconds. Choose far less, such as 0.5: the measured value stays closer to the true age, and losing one heartbeat doesn't become an alarm. Meta also brings the bound forward, by 50 milliseconds, on account of the clocks [@lyerly2025, p. 196].
:::

::: exercicio Merging changes to the same row
Go back to the theorem on applying by transaction. A single worker applies everything, with $n\,d > e$, and so the lag grows without a ceiling. Someone proposes: the copy waits for $b$ transactions, applies all their own writes and writes the shared row **once**, with the final value. (a) For which $n$, $d$ and $e$ is there a $b$ that bounds the lag? (b) With $n = 3$, $d = 0.4$ and $e = 1$, which $b$ gives the smallest worst-case lag? (c) Which guarantee is kept and what is lost?
:::
::: solucao
(a) A batch arrives every $b\,e$ and costs $b\,(n-1)\,d + d$. The queue of batches doesn't grow when the cost doesn't exceed the interval:
$$ b\,(n-1)\,d + d \le b\,e \iff b\,\bigl(e - (n-1)\,d\bigr) \ge d $$
If $(n-1)\,d < e$, any $b \ge d / (e - (n-1)d)$ will do. If $(n-1)\,d \ge e$, no batch helps, because the transactions' own writes already fill the worker completely. Merging changes removes the cost of the shared row and nothing else.

(b) The condition gives $b \ge 0.4 / 0.2 = 2$. When the batch fits in the interval, the first transaction in it waits $(b-1)\,e$ for the batch to close, plus its cost:
$$ (b-1) + 0.8\,b + 0.4 = 1.8\,b - 0.6 $$
The smallest value allowed is $b = 2$, with a lag of 3. It sits exactly on the limit, with the worker at 100%, and any fluctuation makes the queue grow. With $b = 3$ the worst lag is 4.8 and there is a margin of 0.2 per batch. In production, 3 or 4 is the prudent choice.

```python rodar
def worst_lag(b, n=3, e=1.0, d=0.4, transactions=30_000):
    free, worst = 0.0, 0.0
    for batch in range(transactions // b):
        first, last = batch * b * e, (batch * b + b - 1) * e
        free = max(free, last) + b * (n - 1) * d + d
        worst = max(worst, free - first)
    return worst


for b in (1, 2, 3, 4, 8):
    print(f"batch of {b}: worst lag {worst_lag(b):,.1f}")
```

(c) The copy still shows prefixes, provided it publishes only at the end of each batch. The intermediate states are lost: nobody will see the counter pass through each value on the copy. For a screen, it makes no difference. For a consumer that reacts to **each** change, such as an audit trail, it is a loss of information. Meta used a similar idea on the writing side, merging the updates to the comment counter, before replacing the apply method [@helt2022, p. 12].
:::

::: exercicio Five questions for a brochure
A supplier states: "our replicas have 5 milliseconds of lag". Write five questions that decide whether the figure is any use for the balance screen.
:::
::: solucao
1. Is it the mean, the 99th percentile or the maximum? The tail is what produces complaints.
2. Measured between which stops: arrival, disk or visible to queries?
3. At what write rate, and how many transactions were contending for the same row?
4. With how many reads on the copy at the same time, and with any long query?
5. What happens to the read when the bound is broken: does it wait, fail, divert or answer with old data and no warning?
A sixth, if there is time: who measured it?
:::

## A research plan that fits into three weeks
**Question.** In a PostgreSQL with one copy, how much of the replay lag comes from contended rows and how much from long queries on the copy?

**Design.** Two containers on the same machine, with no real data. Four scenarios: contended rows or not, long query on the copy or not. The same write rate in all, below capacity. Ten ten-minute runs per scenario, in random order, with the first two minutes discarded.

**Measure.** A heartbeat every 100 milliseconds and the 99th percentile of age per run. The unit of analysis is the run, not the second: measurements close in time resemble each other, and treating them as independent invents precision.

**Analysis.** The difference between scenarios with a confidence interval by resampling the runs, and the interaction between the two factors.

**Threats.** On one machine, leader and copy compete for processor and disk, so the experiment exaggerates the effect. Delivery takes almost no time, and the result speaks of the queue and not of the network. PostgreSQL's physical replay is neither of the methods in the theorem, and so what is tested is competition for resources.

**What would change the conclusion.** If the effect of the long query disappears when `max_standby_streaming_delay` is changed, the cause is the clean-up conflict, and not competition for the processor.

# lembrar
## Today's debate: are stale reads a solved problem?
There are three published positions, and each is right within a set of conditions.

**A short lag is good enough, and it should be predicted.** Bailis and others show that, in common configurations, reads become current within tens of milliseconds with high probability. They propose treating this as a forecast, with a percentile, next to latency [@bailis2012, p. 776-777]. It holds for data where a stale read costs little and failures are rare, because the model leaves them out.

**A forecast is no comfort to those in the tail, and the bound has to be guaranteed.** Lyerly and others start from a system that already delivered 99.993% within 2 seconds and build a parallel path carrying only the metadata of the writes. With it, a read that can't be proved fresh is redone, and the rate goes to 99.99998% for those who accept that a read may fail [@lyerly2025, p. 197-198]. It holds when many teams program on top of the same data and each exception turns into workaround code.

**Stale reads can be abolished.** Yang and others argue that, with a fast network and fine tracking of what has changed, the copy always reads the current value at almost the cost of reading the old one [@yang2023, p. 3754]. It holds inside a data centre, with one leader and a network with direct memory access. They themselves attribute most of the gain to the two software controls, and only 4% to 6% of throughput to delivery over the fast network [@yang2023, p. 3763-3764].

This synthesis is the lesson's own: the three positions disagree less about facts than about **who has to know about the lag**. In the first, the operations team. In the second, the platform. In the third, nobody. Between distant regions the third isn't available, because someone will have to wait for the journey.

## Which bound each screen deserves
Terry used a baseball game to show that different people, reading the same score, need different guarantees. The umpire who decides whether the game is over needs the current value. The radio reporter needs a score that did exist and that doesn't go backwards. The sportswriter who files after dinner accepts data up to an hour old, knowing that the game ended longer ago than that [@terry2013, p. 7-10]. The table applies the method to Banco Alameda. The classification is the lesson's own.

| Read | What a stale answer causes | Minimum guarantee | Where to read |
|---|---|---|---|
| Authorise a payment | money that doesn't exist | current value | leader, with a reserved quota |
| Statement, right after paying | the person pays again | their own write | a copy that already has it, or the leader |
| Statement, at another time | puzzlement | time bound, with the time on the screen | copy |
| Day's total on a dashboard | a decision on an old number | prefix and a bound in minutes | copy |
| Yesterday's accounting close | a permanent error | a bound shorter than the time since the close | copy, checking the bound |
| Count used to suggest a feature | nothing | none | any copy |

The accounting row is the sportswriter's: the read is correct on a lagging copy **if** someone checks that the lag is shorter than the time since the end of the day. Without the check, it is usually correct, which is quite another thing.

## What research still treats as open
::: aberto Proving that an implementation keeps up with the leader
Helt and others prove that applying by row loses no parallelism, and state that they don't prove a lag bound for any specific implementation. They leave for later the extension of the model to leaders that use optimistic control [@helt2022, p. 4-6].

**How to investigate.** Specify the scheduler and the publishing of snapshots, with explicit hypotheses about workers and disk, and search for adverse workloads with an automatic generator.

**Data.** Real write logs, without contents.

**Threat.** The generator finds only the workloads it knows how to describe.

**What would change the conclusion.** A realistic workload in which applying by row loses to the leader because of the scheduler, and not because of locks.
:::
::: aberto How far the bound between continents can be tightened
Skybridge replicates 99% of its windows in about 700 milliseconds, and the authors see room for bounds below 2 seconds. At the same time, they say that at this scale the difference between clocks already shows in the result [@lyerly2025, p. 198-199].

**How to investigate.** Vary the bound promised and measure reads redone, reads refused and response time, with clocks of different precision.

**Threat.** Only one company has that scale, and the result may not hold at smaller ones.

**What would change the conclusion.** If the rate of redone reads grows slowly as the bound tightens, the 2-second limit is a product choice, and not an engineering one.
:::
::: aberto Measuring the inconsistency you have bought
Ferreira measures how much performance strong consistency costs and points to the missing half: injecting failures and counting the inconsistencies that the cheap alternative really produces [@ferreira2023, p. 70]. Sousa leaves as future work the combination of several consistency levels with copies that come and go with the load [@sousa2013, p. 102].

**How to investigate.** Inject network cuts and leader changes into two arrangements, under the same load, and count lost writes and stale reads per thousand operations, next to the cost.

**Threat.** The type and frequency of the failures injected decide the result. They have to be justified with incident records.

**What would change the conclusion.** If the losses concentrate on the leader change, the right investment is in a controlled switch, and not in waiting for the copy on every write.
:::

## What to take to the next decision
State the lag with three facts: the percentile you promise, the stop on the path where you measured it and what happens to the read when the bound is broken. Watch the spare capacity, because it changes before the tail does. Watch the distance to the point of no return, because after it there is no copy. And choose each screen's bound by the cost of a stale answer on that screen, not by the database average.
