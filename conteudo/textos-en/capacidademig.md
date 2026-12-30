# ideia
## A new customer has arrived, and nobody invited it
A haulier prepares its database for Christmas, for a promotion, for the arrival of a big customer. It does the sums, reserves machines, arranges on-call cover. Then a migration begins and it does none of that, because the migration "is internal".

For the database, there is no such thing as internal load. The copy of the history reads the same disk as parcel tracking. Change capture takes up the same network. The reconciliation runs the heaviest queries of the day. If Vento Leste took on a customer who alone asks for what the copy asks for, there would be a meeting. **Treat the migration as that customer**: with an expected volume, a contracted limit, set hours, and someone who answers for it.

::: definicao Load and slack of the migration, in this lesson
The **load of the migration** is everything the change asks of the systems in use that would not exist without it: the copy, the capture, the reconciliation, the shadow, the new indexes, the extra replicas. The **slack** of a resource, at an instant, is what is left between what people are using and the highest use at which the promise made to them still holds.
:::

Notice what slack is **not**. It is not what remains before the machine stops. Sean Barker and colleagues, who gave this measure the name of migration slack, define it from a limit lower than capacity: the highest use at which the response time agreement still holds [@barker2012, p. 435]. Between that limit and the stop lies a band in which nothing falls over and everyone waits. That is where badly planned migrations live.

And slack is **per resource**. A processor with 40% free and a disk with 5% free means 5% of slack. Barker and colleagues point to this difficulty: finding which resource rules, measuring it and predicting how it reacts is hard. Their way out was to measure no resource at all, and to look at how long the customer waits [@barker2012, p. 436]. Keep that idea; it is the centre of this lesson.

## Four answers to "when may background work proceed?"
The question is older than migrations. Backup, antivirus, disk reorganisation: all are jobs nobody is waiting for that delay those who are waiting. Over three decades, four families of answer appeared.

| Family | How it decides | Where it fails |
|---|---|---|
| **Timetable** | Runs in the small hours | A service that never sleeps; an unusual night |
| **Priority** | Proceeds only when there is nobody else | A request that arrives in the middle of a batch waits |
| **Feedback** | Measures those who wait and adjusts the pace | It measures the wrong thing, or reacts late |
| **Prediction** | Knows the curve of the day and picks the time | The day that does not follow the curve |

**Timetable.** Chenyang Lu, Guillermo Alvarez and John Wilkes were already calling it an old approach in 2002, because businesses that serve the whole world have no night [@lu2002, p. 221].

**Priority.** Lars Eggert and Joseph Touch saw that giving way is not enough: in many systems, background work cut the performance of those in front by 50% or more. They proposed leaving the resource **idle on purpose** for a short interval after each request, so as not to start a batch moments before the next customer [@eggert2005]. Ningfang Mi and colleagues studied when that wait pays off: when idle intervals vary a lot in length [@mi2009]. We read the abstracts of both works.

**Feedback.** In 1999 John Douceur and William Bolosky, at Microsoft, made background work watch **its own progress**: if it is moving slowly, someone must be competing for the machine, so it stops. A program that added 90% to its neighbour's time came to add 7% to 12% [@douceur1999, p. 247]. In 2002 Aqueduct, by Lu and colleagues, turned the ear around: it measures the response time **of the applications** and regulates the speed of the move by it [@lu2002, p. 220]. In 2004 IBM described a similar control for the administrative tasks of the DB2 database, with a rule any manager understands: at most so many per cent of slowdown [@parekh2004]. In 2012 came Slacker, by Barker, for moving whole databases.

**Prediction.** If the curve of the day repeats, you can act ahead of it. We will come back to this with data from a Brazilian retailer and with two studies done in Brazil.

The four do not compete. A careful migration uses prediction to build the calendar, the timetable for the dangerous steps, and feedback all the time.

## What to promise, and to whom, while the works last
Defining a service's promise is in [aula:slo], and giving each acronym a decision, in [aula:slxkpi]. Linking accumulated failure to the decision to go on to the next wave is in [aula:gateonda]. Here comes what the migration adds to the promise: **three choices that normal service did not force you to make**.

**The measure.** Aqueduct promises that the average, over the whole period, stays within the contract. It kept the promise: 9.1 milliseconds for a contract of 10. And in the same test, 17% of the one-minute windows went over the limit [@lu2002, p. 226]. Both sentences are true. Whoever used the service in one of those windows did not live through the average. Promise a percentile in a short window, and write the window down.

**The comparison.** "No worse" needs a reference measured **before** the works begin, on the same day of the week and at the same hour. Once the copy has started, the service without a copy no longer exists for comparison.

**The owner of the slowdown.** If response time breaks its limit at 10 am, was it the migration or was it the customers? Those who cannot separate the two will argue instead of acting. So all the migration's load has to go out under its own name: its own database user, its own label, its own chart.

A promise for the period of the works, written with the three choices:

**"From Monday to Sunday, in each 5-minute window, 95% of tracking queries respond within 300 ms. That is the usual promise. While the copy lasts, the increase it causes stays within 30 ms, measured against the average of the previous four weeks at the same hour. If it goes over that in two windows in a row, the copy stops by itself."**

## What stays in the neighbouring lessons
Copying without losing changes, and knowing whether the copy catches up with the source, is in [aula:migrarbanco]. Why the percentile matters, in [aula:percentil], and how the tail forms, in [aula:cauda]. How a queue grows and how the excess is refused, in [aula:pressao]. Why a service stays on the floor after the cause has passed, in [aula:cascata]. The calendar of forbidden days, in [aula:diascriticos]. Here we keep the calculation that joins it all: how much the works ask for, how much fits, and at what pace.

# imagine
## What the health centre's reception shows and what it hides
**Where it is right.** One team, two jobs, and one of them has nobody waiting. Whoever scans records with the room empty delays no one. The rule "full room, no records" is a brake that listens to people, not to the clock.

**Where it misleads.** The receptionist drops a record halfway and serves whoever has arrived. A database does not always drop things. If the copy asked for a million rows in a single command, or is holding a lock, the person waits for the command to finish. The size of the record decides how long people wait, and the next part proves it.

**What it hides.** The health centre has more than a reception. Scanning also uses the printer, the network and the patience of whoever files. The queue may grow at the pharmacy, which nobody was watching. And some people can come only at the empty hour: the nurse leaving a shift, the driver who works nights. For them, the good hour for the works is the only hour they have.

# preveja
## What does it cost to ask for a little more speed?
The Slacker team ran a test that every migration team should see before it discusses a deadline. A 1 GB database, with customers using it. With no copy, each transaction took 79 milliseconds on average. Then they copied the database at a fixed speed, and measured again.

| Speed of the copy | Average transaction time | Length of the test |
|---|---|---|
| No copy | 79 ms | |
| 4 MB per second | 153 ms | 281 s |
| 8 MB per second | 410 ms | 164 s |
| 12 MB per second | 720 ms | 130 s |
| 16 MB per second | ? | 95 s |

Write down your guess for the last row. People who continue the sequence by eye tend to say something between 1,000 and 1,500.

It was **20,254 milliseconds** [@barker2012, p. 436-437]. Twenty seconds per transaction. Beyond a certain point, transactions arrived faster than the database served them, and the queue grew until the copy ended.

```svg alt="Five bars on a multiplicative scale: 79, 153, 410, 720 and 20,254 milliseconds, for no copy, 4, 8, 12 and 16 megabytes per second" legenda="Each step on the scale is worth ten times the one before. From the fourth to the fifth bar, the speed of the copy rose by a third and the waiting time became 28 times longer. Data from Barker and colleagues; drawing by this lesson."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M66 206.0H388" stroke="#22303d" stroke-width="1.5"/><text x="60" y="211" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><path d="M66 156.0H388" stroke="#22303d" stroke-width="1.5"/><text x="60" y="161" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><path d="M66 106.0H388" stroke="#22303d" stroke-width="1.5"/><text x="60" y="111" font-size="15" fill="#a9b7c6" text-anchor="end">1,000</text><path d="M66 56.0H388" stroke="#22303d" stroke-width="1.5"/><text x="60" y="61" font-size="15" fill="#a9b7c6" text-anchor="end">10,000</text><rect x="78" y="161.1" width="44" height="44.9" rx="4" fill="#6aaeff"/><text x="100" y="154.119" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">79</text><text x="100" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><rect x="141" y="146.8" width="44" height="59.2" rx="4" fill="#facc15"/><text x="163" y="139.765" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">153</text><text x="163" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="204" y="125.4" width="44" height="80.6" rx="4" fill="#facc15"/><text x="226" y="118.361" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">410</text><text x="226" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><rect x="267" y="113.1" width="44" height="92.9" rx="4" fill="#facc15"/><text x="289" y="106.133" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">720</text><text x="289" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><rect x="330" y="40.7" width="44" height="165.3" rx="4" fill="#f472b6"/><text x="352" y="33.6745" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">20,254</text><text x="352" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">16</text><text x="227" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">speed of the copy, in MB per second</text><text x="66" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">ms per transaction</text></svg>
```

Three readings. The first: **the price of haste is not a straight line.** Going from 4 to 8 saved two minutes and added 257 ms. Going from 12 to 16 saved 35 seconds and added almost twenty seconds.

The second: the breaking point was not written anywhere. It appeared only because someone raised the speed on purpose, with a test database. In another configuration, the same team found the break near 25 MB per second [@barker2012, p. 440]. The limit belongs to the **combination** of load and machine, not to the tool.

The third is a matter of honesty. The best-known queue formula, with a wait proportional to $1/(1-\rho)$, does not pass through those five points: if 4 MB per second almost doubles the time, it would predict the stop before 9. Real databases have fast memory, disk and several requests at once. The formula teaches the **shape** of the curve. The number comes from the test.

## Four bets made in meetings
| The bet | What happens |
|---|---|
| "It does no harm in the small hours." | It harms fewer people. Those who are there wait for the whole batch, as in the daytime. |
| "It only reads." | Reading also takes up disk, and pushes out of memory the data customers were using. |
| "If there is a problem, we stop." | Stopping the copy does not always bring the service back. And someone has to know how to stop it. |
| "The test passed with half the machines, so with all of them there is plenty." | A British bank thought so in 2018. The story comes later. |

# rodar
## What the works ask for, piece by piece
Before any formula, a list. Each piece of the migration weighs in a different place, and almost all of them weigh in more than one.

| Piece | Where it weighs | What it depends on |
|---|---|---|
| Copy of the history | Disk and memory at the source; writes at the target | Volume and chosen speed |
| Change capture | Reading the log; network | What **customers** write |
| Double writing | The time of each request | What customers write |
| Shadow traffic | Every service behind the new one | What customers ask for |
| Reconciliation | Disk and processor, on both sides | Volume and frequency |
| Indexes at the target | Processor and disk of the target | Volume |
| Extra replica | Network; log retained at the source | What customers write |

The right-hand column separates two kinds. The pieces that depend on **volume** you can speed up and brake. Those that depend on **customers** follow the traffic: at the peak, they are at their peak too. Capture weighs more at 10 am than at 2 am, and there is no button for that.

One consequence tends to surprise: the piece you can stop is the less dangerous one. The other has to **fit at the peak**, added to it, before the migration begins. The documentation of the AWS migration service gives an example of hidden multiplication: each task reads the transaction log on its own, and splitting the work into many tasks can weigh on the source [@awsdms]. Eight tasks "to go faster" are eight readers.

Write the sum for each resource, at the worst hour:
$$ U = C\,(1+k) + F + V $$
where $C$ is what customers use, $k$ is the addition per request from the pieces that follow them, $F$ is what has a brake and $V$ is what runs at a set time. In the lesson's short exercise, $C=500$, $k=0.16$ and $V=120$ at the peak: 700. Taking $V$ out of the peak saved the plan because $V$ was the only term that could be moved.

## The batch charges half its length, to anyone, at any hour
The rule "the copy proceeds only when nobody is waiting" looks harmless. It has an exact price, and the price does not depend on the hour.

The model: one attendant. People arrive at random and are served in order. When there is nobody, she copies a batch; when it ends, she looks at the queue; if it is empty, she copies another. A batch once started goes to the end. Yonatan Levy and Uri Yechiali studied this arrangement in 1975, under the name of a queue with vacations: the attendant who leaves for other work when she becomes free [@levy1975].

::: teorema The wait gains half a batch
People arrive at random, at a constant rate, and serving each one takes $S$. The attendant is busy with people for a fraction $\rho<1$ of the time. Each copy batch lasts $L$. In steady state, the average wait is
$$ E(W) = \underbrace{\frac{\rho}{1-\rho}\cdot\frac{E(S^2)}{2\,E(S)}}_{\text{the usual queue}} \;+\; \underbrace{\frac{E(L^2)}{2\,E(L)}}_{\text{the works}} $$
If all batches last the same time $L$, the second term is $L/2$.
:::

::: demonstracao
Someone who arrives at random sees the system as it is on average over time. With chance $\rho$ they find the attendant with a person; on average $\frac{E(S^2)}{2E(S)}$ is left to finish. With chance $1-\rho$ she is in a batch, because she is never idle; on average $\frac{E(L^2)}{2E(L)}$ is left to finish. On top of that, whoever arrives waits for the $E(N)$ people in the queue ahead of them to be served, each taking $E(S)$ on average. So
$$ E(W) = E(N)\,E(S) + \rho\,\frac{E(S^2)}{2E(S)} + (1-\rho)\,\frac{E(L^2)}{2E(L)}. $$
By Little's law, from [aula:little], $E(N)=\lambda E(W)$, where $\lambda$ is the arrival rate, and $\lambda E(S)=\rho$. Then $E(N)E(S)=\rho E(W)$. Move that term to the left-hand side and divide by $1-\rho$. The first term keeps the $1-\rho$ underneath; in the second, it cancels.
:::

The calculation for "the usual queue" is in [aula:monolito], under another name. The interesting part is the second term: the $1-\rho$ **has gone**. In the small hours, with the room empty, the works add the same wait as at noon. The reason is that with fewer people there are more batches under way, and whoever arrives almost always meets one.

The program simulates 30 thousand requests of 10 ms each, with batches of 20 and 200 ms, and compares them with the formula.

```python rodar
import random


def waits(use, batch, requests=30_000):
    """One attendant. With no queue, she copies a batch."""
    luck = random.Random(7)
    clock, free, found = 0.0, 0.0, []
    for _ in range(requests):
        clock += luck.expovariate(use / 10)
        while batch and free < clock:
            free += batch
        start = max(clock, free)
        found.append(start - clock)
        free = start + luck.expovariate(1 / 10)
    found.sort()
    return sum(found) / requests, found[int(0.99 * requests)]


print("use  batch  average  formula    p99   (ms)")
for use in (0.3, 0.7):
    for batch in (0, 20, 200):
        average, p99 = waits(use, batch)
        formula = 10 * use / (1 - use) + batch / 2
        print(f"{use:.0%}{batch:>7}{average:>9.0f}", end="")
        print(f"{formula:>9.0f}{p99:>7.0f}")
```

Compare the 30% rows. With 200 ms batches, the average wait went from 4 to 104. Someone who measures processor use at night and concludes "70% is free" is right about the machine and wrong about the wait. Notice too that the copy moved as much with batches of 20: the attendant works all the time in both cases.

```svg alt="Timeline of one attendant. At the top, long batches: a person arrives halfway and waits for the batch to end. At the bottom, short batches: the person waits for a small piece" legenda="The yellow blocks are copy batches; the blue ones, people being served. The person arrives at the same instant on both lines. The pink band is how long they wait. The total copied is almost the same."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="20" y="34" font-size="15" fill="#e6edf3" text-anchor="start">long batches</text><rect x="20" y="46" width="117" height="30" rx="3" fill="#facc15"/><rect x="140" y="46" width="117" height="30" rx="3" fill="#facc15"/><rect x="170" y="82" width="90" height="10" fill="#f472b6"/><rect x="260" y="46" width="42" height="30" rx="3" fill="#6aaeff"/><text x="20" y="140" font-size="15" fill="#e6edf3" text-anchor="start">short batches</text><rect x="20" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="41" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="62" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="83" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="104" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="125" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="146" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="167" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="170" y="188" width="18" height="10" fill="#f472b6"/><rect x="188" y="152" width="42" height="30" rx="3" fill="#6aaeff"/><rect x="233" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="254" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="275" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="296" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="317" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="338" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="359" y="152" width="18" height="30" rx="3" fill="#facc15"/><path d="M170 26V200" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 5"/><text x="178" y="30" font-size="15" fill="#e6edf3" text-anchor="start">a person arrives</text><text x="178" y="112" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">long wait</text><text x="192" y="214" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">short wait</text><rect x="20" y="232" width="16" height="14" rx="3" fill="#facc15"/><text x="42" y="245" font-size="15" fill="#a9b7c6" text-anchor="start">copy</text><rect x="120" y="232" width="16" height="14" rx="3" fill="#6aaeff"/><text x="142" y="245" font-size="15" fill="#a9b7c6" text-anchor="start">person served</text></svg>
```

So the batch should be as small as possible? Almost. Each batch has a fixed cost: opening the transaction, finding the starting point, confirming, recording where it stopped. With a fixed cost of 5 ms:

| Useful work per batch | Efficiency | Wait added by the works |
|---|---|---|
| 5 ms | 50% | 5 ms |
| 15 ms | 75% | 10 ms |
| 45 ms | 90% | 25 ms |
| 95 ms | 95% | 50 ms |
| 495 ms | 99% | 250 ms |

Each halving of the waste **doubles** people's wait. Between 90% and 99% efficiency, the copy gets 10% faster and the wait gets ten times longer. Few trades in engineering are that bad. Choose the largest batch that fits in the promise, and stop there.

::: limite What one attendant does not teach about a database
A database serves many requests at once, and a batch takes up part of it, not all of it. The $L/2$ term is the worst case, that of a resource that does only one thing at a time: a mechanical disk, a lock, a partition of an in-memory database. With several attendants, whoever arrives may find another one free, and the addition is smaller. The direction of the effect remains, and its size is for you to measure.
:::

A stronger form of priority **interrupts** the batch when someone arrives. It removes the term, if the work can be cut without loss. In a database, cutting a command halfway undoes what it did. Short batches are the interruption available to those who cannot interrupt.

## A brake that listens to people
Choosing a small batch limits the damage of each step. It remains to decide how many steps per minute. Aqueduct does it with one line of arithmetic, every minute [@lu2002, p. 222-223]:
$$ r_{\text{next}} = r_{\text{current}} + K\,(\text{target} - \text{measured time}) $$
Time below the target: accelerate. Above it: brake. The further away, the bigger the adjustment. The number $K$ is how hard the foot presses.

It looks as if any $K$ will do. It will not.

::: teorema When the brake settles and when it swings
Suppose that each extra unit in the pace of the copy raises response time by $G$, and that nothing else changes. With the rule above, the distance to the target is multiplied by $1-KG$ at each step. It tends to zero if and only if $0<KG<2$. If $KG\le1$, the time approaches the target from one side only. If $1<KG<2$, it overshoots the target and comes back, by less each time.
:::

::: demonstracao
Let $e$ be the distance, target minus measured time. The pace changes by $Ke$, and so the time changes by $GKe$. The new distance is $e - GKe = (1-KG)\,e$. After $n$ steps it is $(1-KG)^n$ times the first one, and that tends to zero if and only if $|1-KG|<1$, that is, $0<KG<2$. The sign of $1-KG$ decides whether it changes side at each step.
:::

The condition is in the article, and its numbers can be checked. In the test with a mail server, the team measured $G=1.41$ and chose $K=0.36$: the factor is $1-0.51=0.49$. In the synthetic load, $1.12 \times 1.09$ gives a factor of $-0.22$, which goes back and forth and dies out fast [@lu2002, p. 225 and 228]. The program uses the $G$ and the target of the mail test, 8 ms, and a starting point of 3 ms, assumed for the lesson.

```python rodar
def brake(gain, steps=10):
    """Target 8. With no copy, 3; each unit adds 1.41."""
    pace, history = 0.0, []
    for _ in range(steps):
        time = 3 + 1.41 * pace
        history.append(time)
        pace = max(0, pace + gain * (8 - time))
    return history


print("response time at each minute, in ms")
for gain in (0.1, 0.36, 1.2, 1.6):
    line = " ".join(f"{t:5.1f}" for t in brake(gain))
    print(f"K = {gain:<5}{line}")
```

With 0.1, the brake is timid: ten minutes later there is still slack left. With 0.36, it gets close in four. With 1.2, the first reaction goes far past the target and the service sways. With 1.6, it never settles: one minute the copy runs too fast, the next it stops, for ever. From the outside this looks like an "unstable" database, and the team looks for the defect in the database.

```svg alt="Three curves of response time over ten minutes. The green one rises to the target of 8 and stays. The yellow one overshoots and swings less and less. The pink one jumps between 3 and 14 without stopping" legenda="The dashed line is the target. Green: K of 0.36. Yellow: K of 1.2. Pink: K of 1.6. The same rule, with three foot pressures."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M50 208H384" stroke="#a9b7c6" stroke-width="2"/><text x="44" y="167" font-size="15" fill="#a9b7c6" text-anchor="end">4</text><text x="44" y="121" font-size="15" fill="#a9b7c6" text-anchor="end">8</text><text x="44" y="75" font-size="15" fill="#a9b7c6" text-anchor="end">12</text><path d="M50 116H384" stroke="#e6edf3" stroke-width="2" stroke-dasharray="7 6"/><path d="M56 173.5L91 43.8L126 173.5L161 43.8L196 173.5L231 43.8L266 173.5L301 43.8L336 173.5L371 43.8" fill="none" stroke="#f472b6" stroke-width="2.5" stroke-linejoin="round"/><path d="M56 173.5L91 76.2L126 143.5L161 96.9L196 129.2L231 106.9L266 122.3L301 111.6L336 119.0L371 113.9" fill="none" stroke="#facc15" stroke-width="3" stroke-linejoin="round"/><path d="M56 173.5L91 144.3L126 129.9L161 122.9L196 119.4L231 117.7L266 116.8L301 116.4L336 116.2L371 116.1" fill="none" stroke="#34d399" stroke-width="4" stroke-linejoin="round"/><text x="50" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">ms</text><text x="92" y="24" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">K = 0.36</text><text x="190" y="24" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">K = 1.2</text><text x="286" y="24" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">K = 1.6</text><text x="56" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="161" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="266" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="371" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="216" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">minutes</text></svg>
```

## The brake tested at night is a different brake in the morning
Now join the two calculations, and a danger appears that this lesson deduces and that the articles treat in passing. $G$ **is not constant**. Near the limit, each extra unit costs far more time. In the simplest queue, time in the system is proportional to $1/(1-\rho)$, and its sensitivity to use is $1/(1-\rho)^2$. At 50% use, that is 4. At 90%, it is 100: **twenty-five times more**.

A team tunes $K$ at two in the morning, with $KG=0.5$, and everything is smooth. At ten, the same $K$ meets a $G$ several times larger, and $KG$ goes past 2. The brake that protected now shakes the service, at the worst hour. The Aqueduct team saw that each load needed its own $K$ and proposed adjusting it automatically, as future work [@lu2002, p. 223 and 229].

Three defences, from the cheapest to the dearest. **Go up slowly and come down fast**: raise the pace in small fixed steps and halve it at the first bad sign, as the network does in [aula:pressao]. **Tune $K$ at the peak**, accepting that the copy will speed up slowly at night. **Have a fixed ceiling** above the control, to limit the damage of a mistaken controller.

Slacker shows why the effort is worth it. In the middle of a copy, the team raised the arrival of requests by 40%. With a fixed speed, response time shot up. With the control, the copy slowed down and the time came back close to the target. At other moments, it stopped altogether [@barker2012, p. 441].

## Where the brake should put its ear
| What it measures | For | Against |
|---|---|---|
| Customers' response time | It is the promise itself | Requires measuring from outside; can worsen for another reason |
| Replica lag | Shows up early | Sees only what is written |
| Connections or requests under way | Every database reports it | The right limit changes with the load |
| The copy's own progress | Needs no access to anything else | Works only if both suffer together |

The last row is Douceur and Bolosky's idea, with the condition they wrote themselves: the contention has to hurt both sides in a similar way [@douceur1999, p. 248]. If the copy harms customers and goes on at speed, it notices nothing. The authors list another risk that holds for any brake: if the work is suspended **while holding a lock**, whoever needs it waits for a job that is not moving [@douceur1999, p. 249]. The brake may act only between batches.

gh-ost, GitHub's tool for changing MySQL tables, combines several signals: replica lag, server metrics, a query you write, a network address, a file created by hand. If **one** of them asks for a pause, the copy stops, and no other can overrule the request [@ghost]. It is a good design rule: stopping is anyone's decision, going on is everyone's.

And there is a trap in the reference. Network protocols made for background traffic measure how much the wait has grown compared with the **shortest** time ever seen. The LEDBAT standard describes what happens to a latecomer: it measures the path when it is already full, takes that as normal, and pushes the queue even higher [@rfc6817, section 4.4]. A migration brake switched on during a bad day learns the bad day as its reference. Measure the reference beforehand, and write the number in by hand.

# linhas
## Line 1: where the 800 comes from
"The database can take 1,000. The agreed ceiling is 800." Both numbers need an origin. The first comes from a test. The second, from a decision.

Rebecca Taft and colleagues, at MIT and partners, describe a way of finding both. Raise the load on one server until the response time promise breaks; that is the saturation point. Mark 80% of it as the **maximum** you accept. Mark 65% as the everyday target, so that normal variation does not touch the maximum. In the database they studied, saturation was at 438 transactions per second, the maximum came to 350 and the target to 285 [@taft2018, p. 207 and 213]. The 80% and the 65% are their choices, not laws.

The test that finds the first number is often misleading. If the tool waits for the answer before sending the next request, it slows down along with the database and never sees it in trouble. Bianca Schroeder, Adam Wierman and Mor Harchol-Balter showed that, with the same load, the average time in that arrangement can be ten times shorter than in the one where people arrive without asking whether there is room [@schroeder2006, p. 240]. Tracking customers do not wait for one another. Nor can the test. The Slacker team replaced its load generator for this reason [@barker2012, p. 439].

The second number has one more enemy: the machine that fails. If there are $N$ equal servers and you need to survive the loss of one, those that remain receive its share. For nobody to go over the maximum $u$ after the failure, use before it has to stay at $u\,(N-1)/N$.

| Servers | Highest use before the failure, with $u=80\%$ |
|---|---|
| 2 | 40% |
| 3 | 53% |
| 4 | 60% |
| 6 | 67% |
| 10 | 72% |

With two servers, 45% use looks like waste and is already too much. A migration often "fits" because someone counted the spare machine as slack. It is not slack. It is a promise made to someone else.

## Line 2: the sentence that settles the argument before the argument
"The copy uses only what is left up to the ceiling." That sentence has a proof in its favour: among all the ways of respecting the ceiling, always using all the slack is the one that finishes first.

::: teorema Using all the slack finishes earliest
The customers' load is $c(t)$, and the ceiling is $H$. A copy plan chooses at each instant a pace $r(t)$ between zero and the slack $s(t)=\max(0, H-c(t))$. There are $B$ units left. No plan finishes before the instant $T$ at which the slack accumulated since the start reaches $B$, and the plan $r=s$ finishes exactly at $T$.
:::

::: demonstracao
Up to any instant $t<T$, a plan has copied $\int_0^t r \le \int_0^t s < B$, so it has not finished. The plan $r=s$ has copied $\int_0^T s = B$ at $T$.
:::

The proof is short, and what it forbids is useful. **There is no clever schedule** that shortens the deadline without raising the ceiling, reducing the volume or enlarging the machine. When someone asks you to "optimise" the plan, show the calculation: there are only three levers, and each has an owner. Reducing the volume is the most forgotten. Migrating thirteen months of deliveries instead of ten years, and the rest later, without hurry, cuts the $B$ that matters.

In practice nobody uses the whole slack, because the brake reacts late. Count on a fraction of it, measured on the first night.

## Lines 3 to 6: the curve of the day, and how fragile it is
The lesson's four periods are a summary. A real curve has 24 points a day. That of B2W, the Brazilian retailer studied by Taft, looks like a wave: the peak is about ten times the trough [@taft2018, p. 205]. The curve below is invented, with a peak of 88 and a trough of 11, as a percentage of capacity.

```svg alt="Curve of customers' load over 24 hours, with a trough at 4 am and a peak at 6 pm. A dashed line marks the ceiling of 80. The area between the curve and the ceiling is large at night and vanishes in the late afternoon" legenda="Blue: customers. Dashed: the ceiling. The yellow area is everything the copy can use in a day. More than 80% of it lies between 10 pm and 7 am. Where the curve goes over the ceiling there is no slack, and there was already a problem before the migration."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><path d="M50.0 66.0H395.6L395.6 153.5L381.2 136.0L366.8 115.0L352.4 90.5L338.0 69.5L323.6 66.0L309.2 66.0L294.8 66.0L280.4 66.0L266.0 69.5L251.6 73.0L237.2 76.5L222.8 73.0L208.4 66.0L194.0 69.5L179.6 80.0L165.2 101.0L150.8 132.5L136.4 162.2L122.0 181.5L107.6 186.8L93.2 185.0L78.8 178.0L64.4 167.5L50.0 153.5Z" fill="#facc15" opacity=".35"/><path d="M50 206H396" stroke="#a9b7c6" stroke-width="2"/><path d="M50.0 153.5L64.4 167.5L78.8 178.0L93.2 185.0L107.6 186.8L122.0 181.5L136.4 162.2L150.8 132.5L165.2 101.0L179.6 80.0L194.0 69.5L208.4 66.0L222.8 73.0L237.2 76.5L251.6 73.0L266.0 69.5L280.4 66.0L294.8 59.0L309.2 52.0L323.6 55.5L338.0 69.5L352.4 90.5L366.8 115.0L381.2 136.0L395.6 153.5" fill="none" stroke="#6aaeff" stroke-width="4" stroke-linejoin="round"/><path d="M50 66.0H396" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="8 6"/><text x="44" y="71" font-size="15" fill="#f472b6" text-anchor="end" font-weight="700">80</text><text x="44" y="211" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="56" y="56" font-size="15" fill="#f472b6" text-anchor="start">ceiling</text><text x="118" y="115" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">slack</text><text x="290" y="136" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">customers</text><text x="50" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">00:00</text><text x="136.4" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">06:00</text><text x="222.8" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">12:00</text><text x="309.2" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">18:00</text><text x="376" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">24:00</text></svg>
```

Slack disappears quickly when customers grow, and faster than they do. With load $c$ and ceiling $H$, a 10% rise in customers takes $0.1\,c/(H-c)$ off the slack:

| Customers' use, with an 80% ceiling | 10% more customers takes off the slack |
|---|---|
| 50% | 17% |
| 60% | 30% |
| 70% | 70% |

It is the same lever felt by anyone living to the limit of their wages. **A copy plan made in March, to run in November, is not the same plan.** Redraw the curve on the eve.

The program does two calculations with the invented curve: the direct one, and another in which life happens. In it, each day has slightly different traffic, with a standard deviation of 10%, and on 15% of days nothing is copied, because of an alarm, maintenance or a public holiday. Both values are assumed.

```python rodar
import random

customers = [
    30,
    22,
    16,
    12,
    11,
    14,
    25,
    42,
    60,
    72,
    78,
    80,
    76,
    74,
    76,
    78,
    80,
    84,
    88,
    86,
    78,
    66,
    52,
    40,
]


def one_day(ceiling, factor):
    return sum(max(0, ceiling - factor * c) for c in customers)


def dates(work, ceiling, times=2000):
    luck, found = random.Random(5), []
    for _ in range(times):
        left, day = work, 0
        while left > 0:
            day += 1
            if luck.random() >= 0.15:
                left -= one_day(ceiling, luck.gauss(1, 0.1))
        found.append(day)
    found.sort()
    return [found[int(p * times)] for p in (0.5, 0.8, 0.95)]


print("slack on a normal day:", one_day(80, 1))
print("with 10% more customers:", round(one_day(80, 1.1)))
print("direct sum:", round(5000 / one_day(80, 1), 1), "days")
print("50%, 80% and 95% of the time:", dates(5000, 80))
```

The direct calculation promises 8.4 days, which someone rounds up to 9. Half the time, the work takes up to 10. To meet the date 95% of the time, promise 13. The difference is not padding: it is the price of not running customers over on bad days. The method for forecasting from history is in [aula:previsao], and the way to give the date as a range, in [aula:faixa].

Swap the numbers for your own. The program accepts any list of 24 values, and the part that changes the result most tends to be the 0.15, which nobody measures.

## Line 5: the copy at zero, and the database over the ceiling
At 10 am customers use 900, with a ceiling of 800. The copy stops. The lesson's short comment warns that this is a separate alarm. It changes the whole plan.

The pieces that follow customers do not stop with the copy. If capture costs 16% per request, at 10 am it asks for 144, and the total goes to 1,044. The database has gone over its limit **with the copy switched off**. A migration that brakes only what can be braked breaks the limit all the same.

The right order, then, is: first add up the pieces without a brake at the worst hour; if they do not fit, raise capacity or lighten the service **before** switching on the capture; only then plan the copy.

## Wait until it is full, or act before?
The brake answers the question "how do we avoid making it worse". There is another: **at what time should we start?** Taft's research compared answers with B2W's real load, replayed in a laboratory. The job was to redistribute data between servers, which is a migration in miniature. The table counts the seconds in which the percentile went over 500 ms, in a 7.2-hour trial [@taft2018, p. 214-215].

| Strategy | Servers, on average | Bad seconds at p95 | Bad seconds at p99 |
|---|---|---|---|
| 10 fixed servers | 10 | 13 | 25 |
| 4 fixed servers | 4 | 157 | 249 |
| Grow when it fills up | 4.02 | 220 | 327 |
| Grow before it fills up | 5.05 | 37 | 92 |

The third row is the one to show in a meeting. Reacting to the squeeze was **worse than doing nothing**: the data move began when the system was already full, and added load to load. Predicting and acting before cut 72% of the bad seconds, with one more server on average.

It is the strongest argument we know for migrating early. Whoever waits for the old database to become unbearable will copy it at the worst hour of its life.

Two Brazilian studies came close to the same idea. Leonardo Moreira, in a PhD thesis at the Federal University of Ceará, predicted the load of cloud databases ten minutes ahead. In the trial, the move began before the violation and took 217 seconds, against 254 in the version that reacted [@moreira2014, p. 93-95]. The thesis also shows the other side: at a second moment, the predictive version left one customer at 0.521 seconds, over the half-second limit, because it kept them on a shared machine, and the reactive one, which had bought a machine for them alone, stayed at 0.401 [@moreira2014, p. 96]. Predicting saved machines and spent a little of the promise.

Artur Baruchi, Edson Midorikawa and Liria Sato, of the University of São Paulo, with Marco Netto, of IBM, looked for cycles in the use of virtual machines and postponed each move to the trough of the cycle. Migration time fell by up to 74% in the test programs and up to 67% in real applications. The time **out of service** did not improve, and on some machines it was longer [@baruchi2016, p. 19-21]. Choosing the hour helps the copy. It does not help the final swap, which obeys other causes.

::: limite What these trials allow you to conclude
They are laboratories: a research database held in memory, with 1.1 GB of data and time sped up tenfold, in Taft's case; databases of up to 500 MB, in Moreira's; four virtual machines, in Baruchi's. The comparisons between strategies, in the same trial, are what counts. The values do not carry over to your database.
:::

## When running is the kindest thing
So far, going slowly has always looked better. The same article by Taft brings the counterexample. On one September day, load jumped without warning. If the data were moved at the careful pace, there would be 143 bad seconds at p99. Moved **eight times faster**, 51. The average at the beginning was worse, and the crisis ended sooner [@taft2018, p. 215].

Compare that with Slacker's numbers. Multiply what each speed added to response time by the length of the test:

| Speed | Average slowdown | Length | Slowdown × length |
|---|---|---|---|
| 4 MB/s | 74 ms | 281 s | 21 thousand |
| 8 MB/s | 331 ms | 164 s | 54 thousand |
| 12 MB/s | 641 ms | 130 s | 83 thousand |
| 16 MB/s | 20,175 ms | 95 s | 1.9 million |

The multiplication is this lesson's own. With requests arriving at a constant rate, it is proportional to the total waiting people suffered because of the copy. There, each burst of haste cost more than it saved.

The difference between the two cases gives the rule. In Slacker, without the copy, **nobody was suffering**: each second of works brought only cost, and the best thing was to spread it thin. At B2W, during the surge, people were already suffering **for lack** of the move, and each minute of delay had a price. Ask which one is yours. "Is the old database failing every afternoon?" is a different project, with a different pace. What each day of waiting is worth, in general, is in [aula:atrasocusto].

## The target has to fit too, and on the first day it is cold
The whole lesson has looked at the source, because that is where people are. On the day of the swap, they arrive at the target.

The old database has years of use. The most requested data is already in memory, and almost nothing goes to disk. The new one has received a load in key order, which looks nothing like what customers ask for. It has the same machine and a different capacity.

The calculation is short. If a fraction $h$ of the reads is answered from memory, the disk receives $1-h$. In the old one, with $h=95\%$, that is 5 disk reads in every 100. In the new one, with $h=50\%$ in the first hour, it is 50. **The same traffic weighs ten times more on the disk.** A machine "equal to the old one" may not survive the first morning and be more than enough the following week.

Four measures, from the cheapest to the dearest:

1. Swap at the trough of the curve, so that the warming up happens with few people.
2. Send the new one a growing share of the reads before the swap. The shadow does this for free, as long as it uses real requests, and the care needed with multiplication is in [aula:sombra].
3. Warm it on purpose, by rereading the most used tables and indexes.
4. Start with a bigger machine and a **date to shrink it**.

The fourth is often left without its date. Write it in the same document in which you asked for the machine.

The end of the project brings back another forgotten capacity: the way back. If the plan says "if it goes wrong, we return to the old one", the old one needs to be able to take everybody on that day. A week later, it too has gone cold. If someone has already shrunk it to save money, the way back exists on paper. When to keep that path and when to close it is in [aula:corte].

## How much such a change slows things down, when it is done well
It remains to calibrate hope. Google published what happened to people during 19 schema changes in its advertising database, with about 1,500 servers, over ten weeks. The reorganisations ran in the background, in pieces that could be resumed [@rae2013, p. 1055-1056].

| | Outside the changes | During | Difference |
|---|---|---|---|
| Read, median | 2.84 ms | 2.94 ms | +3.5% |
| Read, p99 | 170 ms | 178 ms | +4.5% |
| Write, median | 107 ms | 179 ms | +67% |
| Write, p99 | 966 ms | 1,077 ms | +11.5% |

Anyone looking only at reads would say "imperceptible". Anyone looking only at p99 would say "11%". The **ordinary** write became two thirds slower. The habit of watching the tail, so useful at other times, would here hide the largest effect. During a migration, separate reads from writes and look at the median **and** the tail.

And notice who published it. It is one of the most experienced teams in the world, with its own tool. If your plan promises "zero impact", it promises more than that group measured.

# quebre
## The note for the on-call team contains one true sentence
"We tested at 2 am and there was no problem." The lesson's defect is a fixed pace chosen at the empty hour. In the cases in this part, the copy was going well, or was no longer the subject. What was missing was a look at something else: the capacity that vanishes, the resource without a chart, the job nobody recognises, the test that answered another question.

## GitHub, 27 November 2021: the last step takes capacity away
Schema changes at GitHub were routine and took weeks. That Saturday, one of them was at the end: all that was left was to rename the new table to put it in place. It is a step that takes moments.

A large part of the read replicas locked up on that step and went into recovery. The healthy ones received the requests of those that had left, and there were not enough replicas. The team put into production every internal replica that was well, the ones used for backup and analysis. It was not enough. Replicas came back, took the load and fell over again. The way out was to **take all the traffic away** from the broken ones, accepting less service, until they finished processing the swap. It took 2 hours and 50 minutes. Writes went on, and nothing was corrupted [@github2021].

Three lessons, in this lesson's reading.

**Load did not rise; capacity fell.** All the planning of the copy's pace was irrelevant at that hour. With $N$ replicas used at a fraction $u$, if $k$ leave, the others go to $uN/(N-k)$. With ten replicas at 60%, losing three takes you to 86%; losing four, to 100%. The plan's calculation needs a line for this: "how many replicas can lock up **at the same time** in the final step?". If the answer is "all of them, because all of them run the same command", the ceiling is a different one.

**The risk was at the end, when attention runs out.** Weeks of copying without a scare train the team to relax. The step that swaps the tables deserves full on-call cover, at the time of lowest use, with someone watching the replicas one by one.

**The spare already had an owner.** The internal replicas helped, and left backup and analysis without machines. The measures announced afterwards were two: splitting the database so that a change can be rehearsed on one piece only, and increasing the spare capacity of each cluster [@github2021].

## PostHog, November 2025: the resource that had no chart
PostHog, a product analytics company, kept data about people in one enormous table. PostgreSQL puts large values in a separate table and gives each one a number taken from a **finite** set, of about 4 billion. When free numbers become rare, the database has to search for a long time before each write. Reading per write went from 10 kB to 15 MB. Writes became a hundred times slower, and customers' events were delayed by between ten minutes and two days [@posthog2025].

Processor, memory, disk, locks: the usual dashboards did not point to the cause. It took about a day and a half to find it.

The repair was a migration, done with the service live and the house on fire: a new table, triggers to keep both the same, a copy of the history, reading from the new one with a fallback to the old. It worked, with no data lost. And it teaches three things about capacity.

**Slack belongs to the tightest resource, and the tightest one may have no name.** The team announced new measurements: reading per write, size of the side table, the engine's own limits. Make that list before you migrate. Which finite counters exist? Connections, identifiers, open files, log positions.

**Catching up is a peak too.** With the cause solved, the system swallowed the days of backlog at once. The queue kept the last four hours of data on disk, and those four hours became far denser than normal. The disk reached 85%, and the team paused the intake so as not to lose it [@posthog2025]. Every pause in a migration gives the work back later, with interest. Size the restart, not only the pause.

**The copy had no dashboard.** The initial load program had to be redone in another tool in the middle of the incident, so that someone could see it. A copy without visible progress, without a pause and without a restart is not ready for use, even if it copies correctly.

## Honeycomb, August 2022: nobody recognised their own copy
Honeycomb sells monitoring. When a customer creates a new measure, the system rereads the past to work it out, in a load of up to 60 days. One of those measures never returned a valid value. The system kept no result and concluded that the load had not been done yet. Every minute, a check launched it again, for **days** [@honeycomb2022].

The load consumed the capacity that alert queries also used. The team suspected another cause, which was real and small, and spent hours on it. The person who found it was an engineer from outside the on-call team, who started again from scratch. The worst lasted four hours; the investigation, nine. The author of the account says that, strictly speaking, there was no bug at all: each part did what it should [@honeycomb2022].

The incident fits any migration. The copy that fails at the end and starts again by itself. The reconciliation scheduled twice. The job from a cancelled project that nobody switched off. Four protections:

1. Every background job has a name, an owner and an end date, visible in one place.
2. Its load appears **separately** on each resource's chart, so that the question "who is using it?" takes seconds.
3. A job that has restarted more than a few times stops and calls someone.
4. There is a button that switches them all off, and it was used this month.

## Half the capacity, a whole conclusion: TSB, 2018
The British bank TSB moved millions of customers to another platform in one weekend, and the digital channels failed. The full story is in [aula:bigbang]. Here we care about **one test**.

The plan was to load-test the channels on both data centres at the same time, as they would work afterwards. The test would take down for a few hours services that were already live, such as cash machines. On 28 February the team had decided to do it that way. It then accepted a counter-proposal: to use only one of the centres. The reasoning is in the regulator's report: if it passes with half the capacity, it will pass comfortably with double [@fca2022, p. 63-64].

The arithmetic is right and the conclusion is wrong. The test answered "can one centre take the volume?". The question was "do the two work together?". The defect lay **between** the two: the customer came in through one centre and the next request landed on the other, which did not know them [@fca2022, p. 61]. No amount of load on one centre alone would show that. According to the regulator, the full test would probably have shown it, and the decision was taken informally, without a record and without the risk of **not** testing being written down [@fca2022, p. 65].

The case's second lesson about capacity is a human one. The bank increased its telephone service to withstand up to 50% more calls. On the first working day, 69 thousand arrived by 2 pm, and a configuration fault left about a quarter of the lines available [@fca2022, p. 15]. **The telephone is part of the migration's capacity.** Benedita knew that before Norma did.

## The brake comes on, and the service does not come back
The sentence "if there is a problem, we stop the copy" assumes that the damage ends with its cause. Not always. When answers are slow, programs and people repeat the request. The repeats keep the database full after the copy has stopped.

Lexiang Huang and colleagues analysed published incidents of this shape. A trigger raises load **or lowers capacity**, and an effect that sustains itself prevents the return. Refusing part of the requests was the remedy in more than 55% of the cases [@huang2022, p. 76-77]. A migration can supply both triggers: the copy adds, the final swap subtracts. The mechanism is in [aula:cascata].

So the plan for stopping needs a second step. "Stop the copy. If response time has not come back in five minutes, limit the repeats and refuse whatever is least urgent, in this order." Write the order in daylight, with the people who serve customers in the room.

## The brake that never comes off
The opposite defect does not appear in incident reports, because it brings nothing down. The target was set so low that the copy spends the day stopped. The dashboard has shown 61% for two weeks. Nobody is called, because nothing is wrong.

A stopped copy costs too. gh-ost warns that, during the pause, it stops reading the change log and needs to resume from where it stopped; if the database deletes that log first, the return becomes impossible. And after a long pause, catching up with the changes can take days [@ghost].

Give the brake a deadline. "If progress stays below a third of the forecast for three days, the plan goes back to the table." Going back to the table has four options: another hour, less volume, more machine, or accepting a little more waiting, in public.

## "Anyone may stop it", and nobody did
Between the brake that does not bring the service back and the one that never comes off, there is a third: the one within reach, in working order, that the person does not pull. The case is fictional. A toll-road company is copying its register of vehicle tags to a new database, from 11 pm to 6 am. It will take twelve nights. The first line of the on-call guide says: "anyone may stop the copy, at any time, without asking".

On the fifth night, at 5.10 am, Ezequiel was alone on call. The time to recognise a tag and raise the barrier went up by 2.2 seconds. The alarm did not ring, because the limit was 3. He saw the curve, opened the guide, read the first line and decided to wait. The copy would end at 6 am in any case.

Two seconds sound like little. Work it out for one lane at harvest time.

| | Before | With the copy |
|---|---|---|
| Time per lorry | 12 s | 14.2 s |
| How many get through per hour | 300 | 254 |
| How many arrive per hour | 264 | 264 |

At 12 seconds, the lane copes. At 14.2, more arrive than leave, and the queue grows by ten lorries an hour. Over 22 lanes and 50 minutes, that was about **190 lorries** standing on the road, in the dark. Belmira, who supervises the toll plaza, rang the control room three times. The control room did not know there was a copy.

### Why he waited
At 8 am, Tibério asked, without shouting: "why didn't you stop it?". Tibério leads the migration. Ezequiel answered: "I thought it would pass". It was true, and it was not everything.

In January, a colleague had stopped the copy on a similar night. It was a false alarm. Nobody told her off. The next day, however, she explained what she had done in three meetings, to six people, and heard a tired remark from Tibério: "what a pity, we were at 94%". Ezequiel was in the room. That was where he learned the price of using the first line of the guide.

On Tibério's side, the sentence was no threat. He had promised the end of the copy for that Friday and had been sleeping badly for two weeks. He did not even remember saying it.

And there was a design problem, which neither of them had created on purpose. The only option in the guide was to **stop**. Stopping meant losing the night, resuming by hand and giving explanations. Between "all is well" and "I brought the migration down", there was nothing.

### What research says about granting authority
Jop Havinga, Kym Bancroft and Andrew Rae closely followed crews at a water company and observed how they decided to interrupt a job. They interrupted often, usually by handing the task to another crew. The decision came without trouble when it could be seen as **the best way to finish the job**. The study casts doubt on the idea that the best support is assertiveness training or an "authority to stop" policy, and suggests offering other ways to complete the work, which the crew itself can arrange [@havinga2021]. It is a single company, in field work, and we read the abstract. The sentence in the guide was exactly a policy of authority.

Tibério began by changing the options. The on-call team got three commands: **slow**, which takes the copy down to a quarter of its pace and asks for no explanation; **pause**, which resumes by itself at 11 pm; and **stop everything**, which calls someone. "Slow" is a way of carrying on.

Then came the expensive choice. The lorries start before 5 am every day, and not only on that one. Always stopping at 4.45 am takes an hour and a quarter off each night, and the twelve nights become **fifteen**. The alternative was to trust the new command and keep the deadline. Belmira asked for the first. The commercial directors expected the second, because the discount for fleet owners depended on the new database. Tibério chose the fifteen nights and announced the same day that Friday no longer held. The campaign went out without the discount. He also gave Belmira's plaza the on-call number, which should have been there since the first night.

::: exercicio The morning after a false alarm
On the ninth night, Ezequiel uses "pause" at 3 am. In the morning, it turns out that the slowness came from a report, and not from the copy. An hour and three quarters of progress was lost; the fifteen nights had a little over two hours to spare. Write the message Tibério sends to the group, in up to five sentences.
:::
::: solucao
One version: "At 3 am, Ezequiel paused the copy because the barriers had become slow. The cause was something else, a 3 am report, which will be moved to another time today. With the information he had, pausing was right, and I want the next person to do the same. The pause used up nearly all the slack in the plan; the date stays as it is, and the next loss will move it. Belmira, did the plaza feel anything between 2.30 and 3 am?"

**Marking, from 0 to 5.** Tells the fact before the judgement (1). Judges by the information available at the time, and not by the outcome (1). Says what changes in the system, with a date (1). Says frankly what the pause cost, without lamenting (1). Looks for the people at the sharp end (1). "Well done for being proactive, but let us be more careful" is worth zero: the second half erases the first, and the group hears only the second.
:::

**One step up.** A principal is wary of a button that has never been used, and asks what happened to the last person who pressed it. The company's director followed the works through a single number, the percentage copied, every morning at 9 am. She never asked anyone to ignore the queues. Her dashboard did. If "time at the barrier, 5 am" had stood beside the 94%, Tibério's tired sentence might have been a different one, and Ezequiel would have learned something else.

## Thirty seconds at a standstill do not last thirty seconds
Some steps do not use up the machine: they **lock**. Creating an index in the ordinary way, in PostgreSQL, prevents writes to the table until the end. There is a way that does not, with more total work and more time, and the manual itself warns that the extra processor and disk load can slow other operations [@pgindice].

During the lock, people go on arriving. After it, the database serves those who waited **and** those who arrive. It is the same calculation as the copy that has to catch up with the source, proved in [aula:migrarbanco], now with people in place of changes. With arrivals $w$ and capacity $a$, a lock of $D$ seconds causes trouble for $aD/(a-w)$ seconds.

| Customers per second, with a capacity of 1,000 | A 30 s lock causes trouble for | People who waited |
|---|---|---|
| 200 | 38 s | 7,500 |
| 500 | 60 s | 30 thousand |
| 800 | 150 s | 120 thousand |

The same lock reaches sixteen times more people with 800 requests per second than with 200. So the steps that lock deserve the trough of the curve **even when** the copy has a brake. And they deserve the rule in the lesson's decision: a short maximum wait, give up, try again. Giving up ten times at 3 am is an entry in the log. Insisting once at 10 am is an afternoon on the telephone.

## The small hours are somebody's hours too
The plan sends the works to the time of least traffic. Least is not zero. Someone tracking a parcel at 3 am is often a driver, a porter, a nurse, a person who works at night. For them the service is worse **every time they use it**, for weeks.

A promise written as a percentage of the total does not see this. If the night has 3% of the requests, it can fail entirely and the month still closes at 97%. Measure the promise by time band, and look at the worst one. Tell those who use it at night, instead of publishing that "there will be no significant impact".

The other side of the small hours is those who work in them. The automatic brake exists also so that nobody has to watch a chart at four in the morning. Works of thirteen nights with a human vigil are not a capacity plan: they are a plan for exhaustion, and the hardest decision tends to fall on the last night.

## When this much care is too much
**Little volume.** If the whole copy fits in ten minutes of slack, a small batch, a fixed pause and someone watching will do.

**A service that can stop.** A system closed on Sundays accepts a copy without a brake, with the reconciliation done on quiet data. Ask before you assume it cannot.

**A read copy available.** If there is a replica that serves nobody, copy from it. The care moves elsewhere: the replica lags, and the log at the source piles up.

**A machine you can rent for a week.** Doubling the database for seven days can cost less than the time of whoever would build a controller. Do the sum with people's hours in it.

# agora
## The capacity plan for the works, filled in
One page, from Vento Leste, with invented numbers. Each row has an origin, and the origin is what gets discussed in the meeting.

| Field | Value | Where it came from |
|---|---|---|
| Promise | 95% of tracking queries within 300 ms, in 5-minute windows | The usual one |
| Slowdown allowed by the works | 30 ms over the average of the previous four weeks, at the same hour | Decided by customer service and the business |
| Saturation of the database | 1,000 operations per second | Load test with open arrivals, on 12 March |
| Ceiling | 800 | 80% of saturation |
| Customers at the peak | 900, at 10 am | Four weeks of measurement |
| Pieces without a brake at the peak | Capture, 16% per request | A one-hour trial |
| Piece with a brake | Copy, in 45 ms batches | Trial with 15, 45 and 95 ms |
| Piece with a set time | Reconciliation, at 3 am | Outside the peak |
| Volume | 1,500 units, the last 13 months | The rest goes later, with no customer date |
| Forecast | 3 nights half the time, 5 in 95% | Simulation, with lost nights |
| Final step | Table swap; at most 2 replicas at the same time | Lesson from the GitHub case |
| Who stops it | Anyone on call, with the command on the first line of the guide | Tested on 14 March |
| If it stops and does not come back | Limit repeats; refuse reports; then, history | Order written with Benedita |
| Telephone | Two extra people on the first three mornings | Requested by customer service |

The table already carries the bad news. At 10 am, customers alone go over the ceiling, and capture adds more. By what the previous part showed, **these works cannot switch the capture on as things stand**. The first line of the real plan is: enlarge the database, or lighten the peak, before starting. A good plan is one in which this shows up on paper, and not on Tuesday.

## Three trials before the first night
**The limit.** In a copy of the environment, raise the load with open arrivals until the promise breaks. Note the point. Repeat with the capture switched on.

**The batch.** With customer load similar to the real one, run the copy with three batch sizes. Look at people's p95 and at progress. Choose the largest batch that does not show in the first.

**The button.** In production, with the copy moving slowly, ask someone who took no part in the project to stop it, with only the guide. Time it. Then make the copy resume and check whether it went on from where it was.

The third looks the least technical. It is the one that fails most.

## Exercises
::: exercicio 1. The slack that was not there
A database with two equal servers works at 45% on each. The highest acceptable use is 80%. The team works out 35 points of slack on each server for the copy. What is wrong, and what is the slack?
:::
::: solucao
If one server fails, the other receives 90%, over the maximum. The limit before the failure is $80\% \times 1/2 = 40\%$. Current use is already 5 points over it: there is no slack, and there is a problem that predates the migration. Three ways out: a third server, whose limit per server becomes 53% and whose use falls to 30%, with 23 points of slack; accepting in writing that, during the works, the failure of one server brings the service down; or a copy that stops by itself, at once, when a server fails. The third works only if customers' use, without the copy, fits in one server, and here it does not.
:::

::: exercicio 2. The size of the batch
Each batch has a fixed cost of 8 ms. The promise lets the works add at most 20 ms to the average wait. In the one-attendant model, what is the largest batch, and what is its efficiency? The manager asks for 95% efficiency. What does that cost people?
:::
::: solucao
The works add half the length of the batch. For 20 ms, the batch lasts 40 ms, with $40-8=32$ of useful work: an efficiency of 80%.

For 95%, the fixed cost is 5% of the length: $8/0.05 = 160$ ms. The wait added goes to 80 ms, four times what is allowed. The copy would be $95/80 = 1.19$ times faster. Show the two fractions together: 19% faster, 300% more waiting.
:::

::: exercicio 3. The brake that swings
You measure that each extra batch per minute adds 0.8 ms to response time, at night. $K$ is at 1.0. (a) Is the brake stable? (b) At 10 am, the same change adds 3 ms. And now? (c) What $K$ serves both hours without swinging in either, and what is lost?
:::
::: solucao
(a) $KG = 0.8$: stable, without overshooting. (b) $KG = 3$: outside the range. The factor is $-2$, and each step doubles the distance. In practice, the copy goes to zero, comes back far too high, goes to zero again. (c) For $KG\le1$ at 10 am, $K \le 1/3$. At night, $KG = 0.27$, and the distance to the target falls by 27% per step: it takes 8 steps to reach 10% of the initial distance, because $0.73^{7} = 0.11$ and $0.73^{8}=0.08$. A little slack is lost at each change of load. It is cheap insurance.
:::

::: exercicio 4. Proof: no plan with the same ceiling delivers earlier on average
Customers' load is uncertain. Show that, whatever curve happens, the plan "use all the slack" finishes on the same day as or before any other that respects the ceiling. Conclude about the average date. Then say why this does **not** prove that it is the best plan.
:::
::: solucao
Fix any curve. The theorem from the previous part holds for it: the plan that uses all the slack finishes at $T$, and no other finishes before $T$. This holds for **each** possible curve. The average of numbers that are all less than or equal is less than or equal, so the average date is no later either, and the same goes for the 95th percentile.

It does not prove that it is the best because the only measure used was the date. Copying right up to the ceiling all the time leaves the service with no room for a jump shorter than the brake's reaction. Two plans that respect the ceiling can expose people to different risks. The theorem gives the price of caution, in days; it does not say whether it is worth paying.
:::

::: exercicio 5. Read the B2W table
In the table of the four strategies, "grow when it fills up" used 4.02 servers on average and had more bad seconds than four fixed ones. (a) How is that possible, if it had at least the same machines? (b) Ten fixed servers had fewer bad seconds than "grow before". Why would anyone still choose the second? (c) What would you need to know to use this result in your company?
:::
::: solucao
(a) Moving the data uses capacity. The move began with the system full, and added load when there was no slack. The same average number of machines does not mean the same capacity at the moment that matters.

(b) For cost: half the machines on average, 5.05 against 10. And the article records that ten would not be enough on a day such as Black Friday. The choice depends on the price of a bad second.

(c) Whether your curve repeats as theirs does; whether moving data weighs as much as in the database used, which lives in memory; how long a move takes at your volume; and how many times a year the day departs from the curve. The absolute numbers do not transfer, because the trial ran ten times faster than real time.
:::

::: exercicio 6. The nine o'clock lock
One step holds a lock for 20 seconds. 600 requests arrive per second, and the database serves 1,000. How long does the trouble last and how many people wait? Customers' programs give up after 5 seconds and try again, up to three times. What changes?
:::
::: solucao
Without repeats, the trouble lasts $20 \times 1{,}000/(1{,}000-600) = 50$ seconds, and $600 \times 50 = 30$ thousand requests wait.

With repeats, each person who arrived at the start of the lock can generate up to four requests before the end, and the database may still be holding the ones they abandoned. If on average there are 2.5 requests per person during the lock, the queue at the end has $600 \times 20 \times 2.5 = 30$ thousand instead of 12 thousand. Emptying it at 400 per second takes 75 seconds instead of 30, and only if the repeats stop. If they go on, arrivals go over 1,000 and the queue never ends. The 2.5 is assumed. The lesson is that the calculation without repeats is the **best** case.
:::

## A case with more than one defensible answer
::: exercicio 7. Qualifying question: school enrolment in Pedra Branca
The municipal school network of Pedra Branca is fictional. The enrolment database has to leave a server whose support contract ends on **31 January**. Enrolment for the next year opens on **5 January**, at 8 am, and is the peak of the year. Today is 1 December. What is known:

- Outside the enrolment period, customers use 30% of the database by day and 5% at night. At last year's enrolment peak they used 92%, for three mornings.
- The copy of the history, in a trial at 2 am, would take 9 nights. The trial did not measure people's response time.
- Change capture adds 12% to what customers use.
- The supplier agrees to extend support for 60 days, at double the monthly price.
- The education department wants "everything new when enrolment opens", and has already said so in an interview.
- The team has two people, and one of them goes on holiday on 20 December.
- The nightly backup uses 40% of the database, from 1 am to 4 am. It does not appear in the trial, which was done on a night when it failed.

Write the recommendation, in up to one page, with the plan, what can go wrong and what to tell the education department.
:::
::: solucao A defensible answer, with comments
**The fact that changes the calculation.** The trial was done without the backup. With it, the night has three hours with less slack, and the 9 nights do not hold. If the ceiling is 80%, from 1 am to 4 am the slack falls from 75 to 35 points. The first step is to repeat the trial on a normal night, measuring people's p95.

**The peak cannot carry two systems at once.** With 92% at the peak, capture adds 11 points and takes it to 103%. So 5 January cannot arrive **in the middle** of the migration. There are two clean plans: finish everything before, with room to spare, or do not switch on the capture until enrolment is over.

**Plan A, finish before.** Repeat the trial by 5 December. Copy from the 8th to the 19th, while both people are there. Swap on a weekend in December. The target goes through its first week cold and with one person only, and the peak is its first real test. It works only if the target passes an enrolment load test **before** the swap.

**Plan B, extend.** Pay for 60 days of support. Go through enrolment on the known database, without capture. Migrate in February, with both people, a low curve and time to rehearse. The cost is known and has a ceiling.

**The choice.** I defend B, with a criterion for changing my mind: if by 12 December the new trial fits in seven nights **and** the target withstands 120% of last year's peak, A comes back. The reason is asymmetry: B's mistake costs an amount written in the contract; A's mistake costs families without enrolment on the morning when they all try.

**To the education department:** "The new portal can open for enrolment. The database behind it changes in February. Extending costs X and protects the three most important mornings of the year." The sentence given in the interview stays true, if the portal can be separated from the database. That has to be checked before it is written.

**Another defensible answer** is A, for someone who has the target's test ready and considers that an old server at 92% is a risk too. It needs to say what happens if, on 20 December, the copy is at 80%.

**Marking criteria.** The backup identified as the trial's flaw (2 points). The calculation of capture at the peak (2). No proposal crosses the peak with the capture on (2). A criterion and a date for changing plans (1). Holidays and team size treated as capacity (1). An honest message to the education department (1). The target tested, and not only the source (1). Points are lost by anyone who uses the 9 nights without a caveat.
:::

## A small piece of research that fits in one semester
**Question.** In public accounts of incidents linked to data changes, was what failed the load added or the capacity taken away?

**Method.** Gather 30 to 50 accounts published by the companies themselves, from 2018 onwards, in which a migration, an initial load or a schema change appears in the sequence of events. For each one, record: the resource that ran short, whether it had a chart, at which step it happened (copy, restart, final swap, return), whether stopping the copy solved it, and how long it took to find the cause. Two people classify separately.

**Data.** Public texts only, with the date of access.

**Threats to validity.** The companies that publish are few and alike. Accounts of success do not get in, so the study describes **how** things fail, not **how much** they fail. The account was written by someone with an interest in looking competent. And the word "migration" may not be in the text; search by the names of the steps as well.

**What would already be worth the work.** A list of the resources that ran short without having a chart, with the frequency of each.

# lembrar
## What is firm and what is a bet
**Proved here, under written assumptions.** A batch that cannot be interrupted adds half its length to the average wait, at any hour. The rule of the brake settles only with $0<KG<2$. Using all the slack up to the ceiling is the fastest plan among those that respect it.

**Measured, in a laboratory or in a single service.** The curve that explodes beyond a point, in Slacker. Reacting late worse than not reacting, with B2W's load. The ordinary write 67% slower during Google's changes. They are specific systems; take the shape, not the number.

**Told by those who lived it.** GitHub, PostHog, Honeycomb. Texts written by the company itself, with no external review.

**Choice.** The 80% ceiling, the 65% target, the 15% of lost nights. They are reasonable starting points, and your own measurement is worth more.

## Promise ahead or react in the moment?
::: debate Two schools for the same database
**Feedback.** There is no need to know which resource rules, nor to predict the day. Look at those who wait, and adjust. It is the position of Slacker and Aqueduct, and it works in a database that nobody understands in full [@barker2012, p. 436; @lu2002, p. 220].

**Prediction.** Reacting means admitting that someone has already waited. If the day repeats, you can act ahead of it, and being late to act costs more than the extra machine [@taft2018, p. 206].

**What separates them.** The first is wrong when the reaction is slower than the surge, or when the signal lies. The second, on the day that does not resemble the others. P-Store's own authors defend both together, with manual adjustment for known dates [@taft2018, p. 206]. For a migration, the division this lesson recommends: prediction builds the calendar and forbids dates; feedback rules the minute.
:::

## Open problems
::: aberto A brake that tunes itself and is not fooled
**State.** Aqueduct left self-tuning as future work in 2002, together with a control that would limit both the average and the fraction of bad windows [@lu2002, p. 229]. Slacker tuned its parameters by hand, ten years later, and points to adaptive control as the way forward [@barker2012, p. 442]. In this search we did not find a general-purpose migration tool that documents such tuning.

**How to investigate.** In a test database, compare three brakes (fixed, with constant $K$, with adjusted $K$) under the same curve of a day. **Measure:** the fraction of bad windows and the hours of copying. **Threat:** a laboratory curve is more regular than a service's.
:::

::: aberto Predicting the effect of copying before you copy
**State.** Finding which resource limits, and how it responds to the added load, is described as hard by Slacker's authors, who preferred not to try [@barker2012, p. 436]. The PostHog case shows a limit that was not even being measured.

**How to investigate.** Gather trials in which the speed of the copy and the response time are known, in several databases, and test whether a few measurements made at low load predict the breaking point. **What would change the conclusion:** a method that hit the point with an error of 10% would make the limit trial unnecessary.
:::

## What would make this lesson change its advice
If databases came to isolate background load properly, per resource and with a guarantee, the brake on the outside would lose its reason to exist. If studies with many companies showed that the final step causes few incidents, the emphasis on it would be an exaggeration of three famous cases. And if doubling the machine for a week became almost free, most of these calculations would serve only for the final swap.

## Seven questions for Monday
1. Which resource runs out first when load rises? Who tested it, and on what day?
2. How much do the pieces **without a brake** add at the worst hour?
3. How long does the largest batch of our copy last?
4. Who can stop the copy, and in how many seconds did they stop it, in a test?
5. How many replicas can lock up at the same time in the final step?
6. Which date did we promise: the one for half the time or the one for 95% of the time?
7. Who uses the service at three in the morning, and who will tell that person?

## If you keep four sentences
The migration is a new and enormous customer. Give it a limit, set hours and a name.

Whoever arrives waits for half the batch, even at night. A small batch is a kindness.

The brake listens to people, not to the clock. And it is tuned for the worst hour.

The final step does not add load: it takes capacity away. Keep your best attention for it.
