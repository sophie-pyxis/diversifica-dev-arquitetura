# ideia
## A circuit breaker is a failure detector with a veto
A one-sentence definition hides decisions that change the behaviour. It is worth writing the whole thing down.

::: definicao Circuit breaker for calls
A circuit breaker is a program that sits between a caller and the service it calls and keeps, for each value of a **key**, a state in {closed, open, half-open}. Five choices fix it: the function that works out the key of each call (service, host, method, customer); which results count as failures; the rule that looks at recent results and decides to open; the time $W$ it stays open; and how many test calls go through, and how many must succeed, before it closes.
:::

Montesi and Weber describe the same parts: counters for faults and timeouts, a threshold, a move to half-open after some time or through a regular ping, and a limited number of tests [@montesi2016, p. 2]. The key hardly ever appears in short definitions, yet it is the source of the best documented incidents on the subject, as the part on failures will show.

In theoretical terms, the opening rule is a **failure detector**. Chandra and Toueg described such detectors by two properties: completeness, which is about suspecting those that really stopped, and accuracy, which is about not suspecting those that are well. They allow detectors that make infinitely many mistakes, and ask which mistakes still let consensus be solved [@chandra1996, p. 1]. The breaker inherits the same dilemma: with no known limit on delay, 300 ms of silence may be a crash or slowness. The link to breakers is this lesson's reading, not the paper's, and there is one important difference. A failure detector informs. A breaker **acts**: its suspicion cuts the traffic. So a false alarm here is already a failure for whoever was refused.

## Two different benefits, for different people
When the circuit opens, two things happen, and they are worth separating.

- **The caller is spared.** Threads, connections and memory are no longer tied up waiting for a reply that will not come.
- **The service being called gets relief.** The sick service receives less work while it tries to recover.

Montesi and Weber mention both [@montesi2016, p. 2]. But they call for different designs. The first exists even with a single client. The second depends on how many clients have a breaker: if one in ten does, the sick service still gets 90% of the load. Anyone who justifies a breaker by the relief on the other side has to show that they control the clients. In this lesson's case, Banco Alameda controls the payment, so the strong argument is the first one.

## Where it lives changes what it knows
The same paper compares three places [@montesi2016, p. 2-3].

| Place | What you gain | What you lose |
|---|---|---|
| In the client | With the circuit open, no message reaches the service | Each client knows only its own calls, and you have to trust its code |
| In the service | It sees all the clients together and doesn't depend on their goodwill | It spends resources receiving and refusing, at the very moment it is unwell |
| In a proxy | No code changes on either side | One more point everything passes through, and a possible bottleneck |

The version inside the service is, in practice, load shedding, the subject of the next lesson. Meiklejohn separates the two by place: the breaker sits at the call site, shedding sits in the service being called, and they complement each other because the breaker may be slow to fire, or because several well-behaved clients together may still exceed the capacity [@meiklejohn2024, PDF p. 30].

## The same name covers two machines
Here lies a confusion that costs a lot in meetings. In Envoy, a widely used network proxy, "circuit breaking" is a set of **concurrency limits**: maximum connections, pending requests, active requests and active retries for a group of hosts [@envoycb]. There is no failure count and no half-open state. By this lesson's definition, that is a bulkhead.

What resembles the three-state breaker appears in Envoy under another name, outlier detection: a host with many 5xx errors in a row, or with a success rate far from its neighbours, is taken out of load balancing for a while and then returns [@envoyod]. And the key there is the **host**, not the service.

The practical consequence: "we already have circuit breakers in the service mesh" may mean that there is a cap on connections and nothing else. Ask what is counted, by which key, and what happens past the limit.

## A bulkhead is a concurrency limit with an address
::: definicao Bulkhead
A bulkhead reserves or limits the amount of a resource (threads, connections, memory, machines) that one group of work may occupy at the same time, so that exhaustion in one group doesn't reach the others.
:::

The breaker reacts to **past results**. The bulkhead reacts to **present occupancy**. This difference explains why neither replaces the other: the bulkhead acts before the first failure exists, and the breaker acts when it no longer makes sense even to try.

The documentation of Hystrix, Netflix's library, shows the two fitted together. Each dependency has its own set of threads, and a call goes through two questions in order: is the circuit open? Is there a free thread? If either answer is bad, the call goes to the fallback [@hystrix]. The same text separates two kinds of bulkhead. With dedicated threads, the caller can walk away. With a counter (a semaphore) the cost is lower, but a stuck call stays stuck until the network deadline [@hystrix].

| Mechanism | Question it answers | Signal | What it doesn't solve |
|---|---|---|---|
| Timeout | How long do I wait for this call? | Clock | Repeating the same wait |
| Breaker | Is it worth trying now? | Recent failures | The period before it opens |
| Bulkhead | How much of my resource can this occupy? | Current occupancy | The wait of whoever got in |
| Shedding | Do I accept more work? | My own load | The illness of the other service |

# imagine
## Where the fuse box helps and where it misleads
The breaker on the wall gets three things right: it acts by itself, cuts quickly and splits the house into circuits. It misleads on three others, and each one matches a real design mistake.

**The one on the wall protects the wire; the one in the program protects whoever is waiting.** High current is the cause of the damage. A network failure is a symptom, and the program's breaker interprets it through statistics. It can be wrong in both directions.

**The one on the wall waits for a person; the one in the program switches itself back on.** That is convenient and dangerous. The automatic test uses somebody's real request as a guinea pig. If the test is a payment, the guinea pig is a customer.

**In the fuse box, each circuit has its own wire.** In the program, the separation is a choice of key that nobody sees. A breaker called "points" may be switching off three different operations, only one of which is broken.

# preveja
## Three guesses that usually fail
We found no study that measures how often people who design breakers predict them wrongly. What follows are three sums that go against the common guess, and that you can redo.

**"Three failures in a row are rare."** It depends on volume. If each call fails with probability $p$, independently of the others, the average number of calls until $k$ failures in a row is

$$ E_k = \frac{1-p^k}{p^k(1-p)} $$

The proof is in the part on the lines. With 1% failures and $k=3$, that is 1,010,100 calls. At a hundred a second, it is less than three hours. A healthy service with 1% errors opens this breaker about eight times a day. With 5% failures, it opens every 84 seconds.

**"Three failures cost three calls."** In the lesson's program, a failure is counted in the second when the call leaves. That is a simplification. In real life, a timeout is only known when the deadline passes, and until then other calls keep going in. At a hundred calls a second, with a 300 ms deadline and $k=3$, about 32 calls go in before the circuit opens, not three.

**"When the service comes back, everything comes back."** The circuit only finds out at the next test. In the lesson's simulation, the service came back at second 9 and the client only knew at second 12. With a fixed open period $W$ and a recovery at any moment within it, the average extra wait is $W/2$, and the worst is $W$.

# rodar
## How many calls go in before the circuit opens
The short program shows the state machine. This one shows what it can't prevent. Calls arrive at a steady rate at a service that has stopped replying, and each one holds a connection until the deadline.

```python rodar
def before_opening(per_second, deadline_ms, in_a_row):
    gap = 1000 / per_second
    opens_at = (in_a_row - 1) * gap + deadline_ms
    entries = [n * gap for n in range(100_000) if n * gap < opens_at]
    peak = max(sum(1 for e in entries if e <= t < e + deadline_ms) for t in entries)
    return len(entries), peak


for per_second in (1, 10, 100, 400):
    for deadline in (300, 3000):
        go_in, peak = before_opening(per_second, deadline, 3)
        print(
            f"{per_second:>3}/s, deadline {deadline} ms: {go_in} go in, peak of {peak} connections held"
        )
```

The peak is Little's law: arrivals times time inside. With $\lambda$ calls a second and a deadline $T$, up to $\lambda T$ are held, and no choice of $k$ changes that, because the first failure is only seen after $T$.

::: teorema The breaker arrives after the first deadline
If a service stops replying at time zero, calls arrive at a constant rate $\lambda$ and the only sign of failure is the deadline $T$, then any breaker based on those results lets the occupancy reach about $\lambda T$ before it opens.
:::

::: demonstracao
Before $T$, no call made after the stop has finished. The breaker has received no new result and, since it depends only on results, it stays in the state it was in, closed. In that interval $\lambda T$ calls go in and none comes out. So the occupancy at $T$ is $\lambda T$, up to rounding.
:::

The result says how the parts divide the work. The size of the initial damage is set by the deadline and the bulkhead. The breaker decides what happens afterwards. With 100 calls a second and 3 reserved connections, the bulkhead fills in 30 ms. The first deadline only passes at 300.

## Under partial overload, a breaker throws capacity away
Now the service has not gone down. It copes with 100 a second and receives 150. One call in three fails. The breaker opens at 30% failures in a second and waits 5.

```python rodar
import random


def served(clients, seconds=600, arrive=150, fit=100, pause=5):
    draw = random.Random(7)
    back = [0] * clients
    total = 0
    for now in range(seconds):
        active = [c for c in range(clients) if now >= back[c]]
        sent = arrive / clients * len(active)
        success = min(1, fit / sent) if sent else 1
        total += sent * success
        for c in active:
            each = round(arrive / clients)
            failures = sum(draw.random() > success for _ in range(each))
            if failures / each >= 0.3:
                back[c] = now + 1 + pause
    return total / seconds


for clients in (1, 10, 50):
    print(
        f"{clients:>2} independent breakers: {served(clients):.0f} a second out of a possible 100"
    )
print("limit of 100 a second at the door: 100")
```

With a single breaker, the service works for one second and rests for five. The ideal average would be 100 divided by 6, about 17; the random draw sometimes holds off the opening, and the result rises to 19. Several independent breakers fall out of step and waste less, but none comes close to the rate limit.

The model is generous to the service: it assumes that 100 are served even when 150 arrive. If overload brought its throughput down, as the cascading failure lesson shows, the breaker's relief would be worth more. The remaining lesson is about fit: **a breaker is a switch, and partial overload calls for a regulator.** It suits "there is no point in trying". For "send less", use a concurrency or rate limit.

This reading agrees with a real experiment. Sedghpour, Klein and Tordsson worked with Istio's "circuit breaking", which limits requests, in a range of overload scenarios. The static configuration had 63% availability and more than 5% of requests timing out. A controller that kept adjusting the limit had 70% availability and held tail latency below its target 98% of the time [@sedghpour2021]. We read the abstract of this work, not the details of the environment.

## Three ways to share the same 40 connections
The payment service has 40 connections. Payments occupy 20 of them on average. Points occupy 3 on a normal day and try to occupy 60 when the reply goes from 30 to 600 ms. The program works out the chance that a call arrives and finds no room, with the formula that the next part proves.

```python rodar
from math import factorial


def no_room(connections, points_cap, payment, points):
    weight = lambda a, b: payment**a / factorial(a) * points**b / factorial(b)
    states = [(a, b) for b in range(points_cap + 1) for a in range(connections - b + 1)]
    total = sum(weight(a, b) for a, b in states)
    full = sum(weight(a, b) for a, b in states if a + b == connections)
    at_cap = sum(weight(a, b) for a, b in states if a + b == connections or b == points_cap)
    return full / total, at_cap / total


for day, points in (("normal", 3), ("slow", 60)):
    shared = no_room(40, 40, 20, points)[0]
    wall = no_room(30, 0, 20, points)[0]
    cap = no_room(40, 10, 20, points)[0]
    print(
        f"{day}: payment finds no room: all shared {shared:.2%}, wall 30/10 {wall:.2%}, cap of 10 {cap:.2%}"
    )
```

With everything shared, slow points take the place of half the payments. The fixed wall solves that, and charges for it on good days: 0.85% against 0.04%. The **cap** is better than the wall for payments on both days. Points never go beyond 10, and payments can use whatever is left of the 40.

```svg alt="Three rows of forty connections on a slow day. When shared, points take most of them. With a wall, thirty belong only to payments and ten only to points. With a cap, points stop at ten and payments may use every connection that is free." legenda="Each band is the same 40 connections on a slow day. Compare what payments can reach: the green arrow shows how far they get."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="20" y="30" font-size="16" fill="#e6edf3" font-weight="700">all shared</text><text x="380" y="30" font-size="16" fill="#fb8b8b" text-anchor="end">51% find no room</text><rect x="20" y="40" width="270" height="30" fill="#fb8b8b"/><rect x="290" y="40" width="90" height="30" fill="#34d399"/><text x="155" y="61" font-size="15" fill="#14181d" text-anchor="middle">points take nearly all</text><text x="20" y="116" font-size="16" fill="#e6edf3" font-weight="700">wall 30/10</text><text x="380" y="116" font-size="16" fill="#facc15" text-anchor="end">0.85% always</text><rect x="20" y="126" width="90" height="30" fill="#fb8b8b"/><rect x="114" y="126" width="266" height="30" fill="#34d399"/><path d="M112 120V162" stroke="#e6edf3" stroke-width="4"/><text x="65" y="147" font-size="15" fill="#14181d" text-anchor="middle">points</text><text x="247" y="147" font-size="15" fill="#14181d" text-anchor="middle">payments</text><text x="20" y="202" font-size="16" fill="#e6edf3" font-weight="700">cap of 10</text><text x="380" y="202" font-size="16" fill="#34d399" text-anchor="end">0.04% or 0.79%</text><rect x="20" y="212" width="90" height="30" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><rect x="112" y="212" width="268" height="30" fill="#34d399"/><text x="65" y="233" font-size="15" fill="#fb8b8b" text-anchor="middle">up to 10</text><text x="247" y="233" font-size="15" fill="#14181d" text-anchor="middle">payments</text><path d="M380 260H34" stroke="#34d399" stroke-width="3"/><path d="M24 260l12-6v12z" fill="#34d399"/><text x="200" y="281" font-size="15" fill="#a9b7c6" text-anchor="middle">payments reach all 40 if there is room</text></svg>
```

# linhas
## Inside the count of failures in a row
::: teorema Wait until k failures in a row
If calls fail independently with probability $p$, with $0<p<1$, the average number of calls until the first run of $k$ failures is $E_k = (1-p^k)/(p^k(1-p))$.
:::

::: demonstracao
Let $E_j$ be the average until the first run of $j$ failures, with $E_0=0$. To reach $j$ you must first reach $j-1$, which costs $E_{j-1}$ on average. Then you make one more call. With probability $p$ it fails and the run is complete. With probability $1-p$ it succeeds, the count goes back to zero and everything starts again, at an average cost of $E_j$. So

$$ E_j = E_{j-1} + 1 + (1-p)E_j \quad\Longrightarrow\quad E_j = \frac{E_{j-1}+1}{p} $$

Unrolling from $E_0=0$ gives $E_k = p^{-1}+p^{-2}+\dots+p^{-k}$. That is the sum of a geometric progression, equal to $(1-p^k)/(p^k(1-p))$.
:::

| Failure rate | $k=3$ | $k=5$ | $k=10$ |
|---|---|---|---|
| 1% | 1,010,100 | 10.1 billion | practically never |
| 5% | 8,420 | 3.37 million | 10.8 trillion |
| 10% | 1,110 | 111,110 | 11.1 billion |
| 30% | 51.5 | 586.5 | 241,928 |
| 50% | 14 | 62 | 2,046 |

The table shows both defects of the criterion. With a small $k$ and high volume, it opens by chance. With a large $k$, it is blind to partial failure: a service that fails 30% of the time, awful for the customer, takes 241,928 calls on average to gather ten failures in a row.

Independence is the weak point of the sum. Real failures come in clusters, and clusters shorten the wait. Read the table as the case most favourable to a healthy service, not as a forecast.

## The window with a proportion, and why it needs a minimum
The alternative is to look at the last $n$ calls and open when the proportion of failures reaches $\theta$. Resilience4j keeps the last $n$ in a circular array, or adds them up by second when the window is in time. In both cases it only works out the proportion after a minimum number of calls [@resilience4j]. Hystrix does the same: minimum volume first, percentage second [@hystrix].

The minimum exists because of the statistics of small samples. For a full window with independent failures, the chance of opening is the tail of the binomial distribution:

$$ \Pr[X \ge \lceil \theta n\rceil] = \sum_{i=\lceil \theta n\rceil}^{n} \binom{n}{i} p^i (1-p)^{n-i} $$

```python rodar
from math import comb, ceil


def opens(n, p, proportion=0.5):
    minimum = ceil(n * proportion)
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(minimum, n + 1))


print("window     5% fail     20% fail     40% fail     60% fail")
for n in (5, 10, 20, 50, 100):
    print(f"{n:>6}" + "".join(f"{opens(n, p):>13.6f}" for p in (0.05, 0.2, 0.4, 0.6)))
```

Read it by column. With 20% failures, a window of 5 opens in 5.8% of evaluations, and one of 50 practically never does. With 60%, the window of 100 opens in 98% of cases and the window of 5 in 68%. A larger window separates the two worlds better. The price is the time to fill it.

Two caveats. The sum is for **one** window; since the window slides, it is evaluated at every call, and neighbouring evaluations are almost the same. The chance of a false alarm over a day is higher than in the table, and lower than the table times the number of calls. And a 50% threshold deliberately ignores a service that fails 40% of the time. If 40% is unacceptable to the business, the threshold is wrong, whatever the window.

## A hundred instances are a hundred breakers
The counter usually lives in the memory of each instance. With $N$ instances sharing $\lambda$ calls a second and a minimum of $m$ calls, each one needs $mN/\lambda$ seconds to have an opinion. With 100 instances, 50 calls a second and a minimum of 20, that is **40 seconds**. The breaker exists in the configuration and, in practice, does not exist in a short outage.

The count of lost calls multiplies too. With failures in a row, each instance has to see its own $k$ failures, and the total that goes in before all of them open is close to $Nk + \lambda T$.

Sharing the state between instances shortens detection. Meiklejohn cites a proposal that spreads breaker state across the group with a gossip protocol [@meiklejohn2024, PDF p. 34]. The price is another distributed system, with its own delay and failures, and a greater chance that a local mistake switches everybody off. Bronson and co-authors give a general warning that fits here: decisions made by each client are worse than global ones, but the communication needed for global information can be a new way for a failure to sustain itself [@bronson2021, PDF p. 4].

## How long to stay open: doubling comes with a guarantee
A short pause tests too much. A long one refuses after recovery. A common compromise is to double the pause at each failed test: $W_0, 2W_0, 4W_0$ and so on.

::: teorema The cost of a doubling pause
Suppose the service comes back $D$ seconds after the first opening and that tests are instantaneous. With pauses $W_0, 2W_0, 4W_0,\dots$, the needless refusal after recovery is less than $D+W_0$, and the number of tests is less than $2+\log_2(1+D/W_0)$.
:::

::: demonstracao
Test number $n$ happens at time $S_n = W_0(2^n-1)$. Let $n$ be the first with $S_n\ge D$. If $n=1$, the extra refusal is $W_0-D\le W_0$, and there was one test. If $n>1$, then $S_{n-1}<D$. Since $S_n = 2S_{n-1}+W_0$, we get $S_n < 2D+W_0$, and the extra refusal $S_n-D$ is less than $D+W_0$. From $S_{n-1}<D$ comes $2^{n-1}<1+D/W_0$, that is, $n<1+\log_2(1+D/W_0)$, which is within the bound.
:::

In words: doubling never makes the outage look more than twice as long as it was, apart from one initial pause, and it tests only a few times. With $W_0=5$ s and a 5-minute outage, the tests fall at 5, 15, 35, 75, 155 and 315 s: six tests and 15 s of extra refusal. A fixed 5 s pause would make sixty. The worst case appears when recovery comes right after a test. For an outage of 156 s, the next test is at 315, with 159 s of refusal for no reason. That is why people put a ceiling on the pause: with a ceiling $M$, the extra refusal never exceeds $M$.

Mendonça, Aderaldo, Cámara and Garlan compared the static pause and the growing one by another route. They modelled one client and one service as Markov chains and used a probabilistic model checker. The longest pause (40 time units, against a mean response time of 5) had by far the worst effect on total time and only a small gain in the time the client holds resources. The best configurations were those with the shortest pause [@mendonca2020, PDF p. 9-10].

## Bulkheads have a formula that was born in telephony
The model is a telephone exchange: calls arrive at random, $\lambda$ a second on average, each holds one of $c$ connections for a mean time $1/\mu$, and whoever arrives when all are busy is refused. This is a bulkhead without a queue. The load is $a=\lambda/\mu$, the average occupancy there would be with no limit.

::: teorema Erlang's B formula
With Poisson arrivals and independent exponential durations, the fraction of calls refused is

$$ B(c,a) = \frac{a^c/c!}{\sum_{n=0}^{c} a^n/n!} $$
:::

::: demonstracao
Let $\pi_n$ be the fraction of time with $n$ connections busy. In equilibrium, moves from $n$ to $n+1$ match the moves back: $\lambda\pi_n=(n+1)\mu\pi_{n+1}$. So $\pi_{n+1}=\pi_n\,a/(n+1)$ and $\pi_n=\pi_0\,a^n/n!$. The $\pi_n$ add up to 1, which fixes $\pi_0$. Since Poisson arrivals don't depend on the state, the fraction that finds the system full is the fraction of time it is full, $\pi_c$.
:::

Three consequences for design.

**The total of slow time matters, not its nature.** If two kinds of call, with loads $a_1$ and $a_2$ and different mean times, share the same connections, the weight of state $(n_1,n_2)$ is $a_1^{n_1}a_2^{n_2}/(n_1!\,n_2!)$. Check it with the same balance, one class at a time. Adding up the states with the same total, the binomial theorem gives back $B(c,a_1+a_2)$. Both kinds have the **same** chance of refusal. That is why, in the shared pool, payments suffer exactly what points suffer: 51%.

**Sharing is efficient.** At 80% load per connection, $B(10,8)$ is 12.2%, $B(20,16)$ is 6.4%, $B(40,32)$ is 2.7% and $B(100,80)$ is 0.4%. Each wall you put up walks backwards along that list. Isolation carries this cost even when nothing fails.

**A deadline is a bulkhead size.** During an outage, the duration of each call becomes the deadline $T$, and the load becomes $\lambda T$. Cutting the points deadline from 600 to 300 ms takes the load from 60 to 30. In the shared pool of 40 connections, refusals fall from 51% to 25%. It helps, and it doesn't solve the problem.

## A cap protects as well as a wall
The previous part showed this in one example. It always holds.

::: teorema Cap against wall
Take $c$ connections, a critical class with load $a_1$ and a risky class with load $a_2$ limited to at most $k<c$ connections. If the critical class may use any free connection, its refusals are at most $B(c-k,a_1)$, the refusals it would have with $c-k$ connections of its own. This holds for any $a_2$, however large.
:::

::: demonstracao
First, $B(c,a)$ falls when $c$ grows. The formula gives $B(c,a)=aB(c-1,a)/(c+aB(c-1,a))$. That is less than $B(c-1,a)$ when $a(1-B(c-1,a))<c$. The left side is the mean occupancy with $c-1$ connections, which never exceeds $c-1$.

Now write $S_m=\sum_{i=0}^{m}a_1^i/i!$. The states with $j$ connections in the risky class have total weight $w_j=(a_2^j/j!)\,S_{c-j}$, for $j$ from 0 to $k$. The critical class is refused when $n_1=c-j$, and that fraction within each group is $B(c-j,a_1)$. Its refusal rate is therefore

$$ \frac{\sum_{j=0}^{k} w_j\,B(c-j,a_1)}{\sum_{j=0}^{k} w_j} $$

a weighted average of values that never exceed $B(c-k,a_1)$, because $c-j\ge c-k$.
:::

The same argument, seen from the other side, shows who pays. The risky class, with $n_1$ connections taken by the critical one, has $\min(k,c-n_1)$ available, never more than $k$. So its refusals are equal to or higher than with the wall. In the example, on a normal day, they go from 0.08% to 0.12%. That is a good deal when the classes differ in importance, and a bad one when both are critical.

The proof covers refusals, not time. If the shared resource is the processor, an accepted call from the risky class still slows the others down. And it assumes that the cap is respected, which the client library may fail to do.

## Shuffling the parts: when there are many customers
When the threat is a customer and not a dependency, you can divide machines. With 8 machines in 4 fixed pairs, one bad customer brings down its pair and a quarter of the customers. The AWS text on *shuffle sharding* proposes giving each customer a combination of 2 out of 8. There are 28 combinations, and only those with exactly the same one suffer a total loss [@aws2019b]. Drawing at random, another customer has the same two with chance 1/28 (3.6%), one in common with 12/28 (42.9%) and none with 15/28 (53.6%).

The middle number is the one usually left out of the conversation: four in ten neighbours lose **one** of their two machines. The scheme only works if the customer tries the other one, and if the one that is left can carry double the load. In Route 53, according to the same text, there are 2,048 virtual servers and 4 per domain, which gives about 730 billion combinations [@aws2019b]. We redid the sum: 730,862,190,080.

# quebre
## The breaker that brought down what was working
The most instructive study on the subject is about when breakers make things worse. Meiklejohn and four co-authors, in work done with DoorDash, classified open-source implementations and described what they saw on a platform with more than 500 services [@meiklejohn2022, p. 1-5].

The central case is a **key that is too coarse**. The orders service calls the payments one to create, change and cancel. A defect breaks the cancellation of a single type of order. The failures go into the shared counter, the circuit opens, and with it stops the cancellation of every type, or even the creation of orders, which was perfectly fine. The authors say the example is inspired by a real defect, in which one type of order brought down cancellation for all of them [@meiklejohn2022, p. 10].

They use the word **sensitivity** for the way breaker state is partitioned: by service, by method, by the path of the call or by its arguments. And they show a software engineering trap. The good practice of gathering repeated calls into a helper function, with the breaker annotated on it, mixes all the uses into a single counter. A programmer tidies the code and makes fault tolerance worse without seeing anything in the review [@meiklejohn2022, p. 6-10].

```svg alt="On the left, create, change and cancel go through a single breaker, open because of cancel, and all three stop. On the right, each operation has its own breaker and only cancel is open." legenda="The defect is only in cancel. Compare how many operations stop on each side."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="100" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">a single key</text><text x="300" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">one per operation</text><path d="M200 14V236" stroke="#32404f" stroke-width="2"/><g font-size="15" text-anchor="middle"><rect x="12" y="50" width="72" height="34" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="48" y="72" fill="#e6edf3">create</text><rect x="12" y="108" width="72" height="34" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="48" y="130" fill="#e6edf3">change</text><rect x="12" y="166" width="72" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="48" y="188" fill="#e6edf3">cancel</text><path d="M86 67L128 117M86 125H128M86 183L128 133" stroke="#fb8b8b" stroke-width="2.5"/><rect x="130" y="104" width="60" height="42" rx="8" fill="#fb8b8b"/><text x="160" y="130" fill="#14181d" font-weight="700">open</text><text x="100" y="230" fill="#fb8b8b">3 operations stopped</text><rect x="212" y="50" width="72" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="248" y="72" fill="#e6edf3">create</text><rect x="212" y="108" width="72" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="248" y="130" fill="#e6edf3">change</text><rect x="212" y="166" width="72" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="248" y="188" fill="#e6edf3">cancel</text><path d="M286 67H310M286 125H310" stroke="#34d399" stroke-width="2.5"/><path d="M286 183H310" stroke="#fb8b8b" stroke-width="2.5"/><rect x="312" y="50" width="76" height="34" rx="8" fill="#34d399"/><text x="350" y="72" fill="#14181d">closed</text><rect x="312" y="108" width="76" height="34" rx="8" fill="#34d399"/><text x="350" y="130" fill="#14181d">closed</text><rect x="312" y="166" width="76" height="34" rx="8" fill="#fb8b8b"/><text x="350" y="188" fill="#14181d" font-weight="700">open</text><text x="300" y="230" fill="#34d399">1 operation stopped</text></g></svg>
```

Two other accounts in the same paper deserve a place in a test list [@meiklejohn2022, p. 13-14].

- **Somebody outside opened a circuit inside.** Requests from outside the platform produced errors that counted against an internal call. The circuit opened and stopped the other users. It belongs to the same family as the "insufficient balance" in the short challenge, only now it could be an attack.
- **The circuit opened against a service that had received nothing.** Several calls went out in parallel. One failed, the language cancelled its siblings by raising an exception, and each sibling's breaker counted the cancellation as a failure of its own service.

The outcome is in Meiklejohn's thesis, which calls the company Foodly: after incidents with exactly this shape, it decided that breakers would no longer be applied universally across its services [@meiklejohn2024, PDF p. 172]. It is the account of one organisation, told by the person who proposed the solution. It doesn't measure how many outages the breakers prevented before that.

## Whoever installed the breaker cut off another area's service
A coarse key is a design flaw. It is also a decision about other people's work, taken in a file those people have never seen. The scene is composite and fictional, with made-up numbers.

A hotel chain has a booking system, run by Nivaldo's team, and a guest requests service, run by Cléber's: a parking space, a late arrival, an accessible room. The first calls the second, with a breaker whose key is "guest requests", all together.

One Friday, the car park's number plate reader fails. That is 12 calls a minute out of a total of 30, or 40% errors, and the circuit opens at 30%. It stays open from 7.10 pm to 7.52 pm. In that time, 1,260 calls are refused. Of those, 504 were going to the broken car park. The other **756 were going to something that worked**, and among them were nine requests for an accessible room.

Abigail uses a wheelchair and made one of the nine. The screen said "request sent", because Nivaldo's team thought it better not to alarm the guest. She arrived at 11 pm, and the room had a step into the bathroom.

### Two fair complaints
**Cléber** found out from the front desk. "My service was up. You switched me off, nobody told me, and I was the one who apologised to the guest." He wants the breaker gone today.

**Nivaldo** remembers last summer. Cléber's service went slow, held on to the booking connections and stopped room sales for three hours. "I was the one who answered for that. Without the breaker, your next slowdown is mine again."

Neither of them made anything up. One defends those who have already booked, and the other, those who still want to. The mistake they share is in a line nobody discussed: the key.

### What a needless cut teaches
Stephen Dixon, Christopher Wickens and Jason McCarley had 32 students watch over a system with the help of an imperfect alarm, while they did another task. The alarm that went off for nothing hurt performance more than the one that let faults through. It also affected both forms of trust: acting when it sounds and staying calm when it is silent [@dixon2007].

We read the abstract. These are students in a simulator, and there the person decided whether to obey. The breaker doesn't ask. This lesson's reading is that it carries one more cost: the false cut falls on a team that didn't choose the alarm. Cléber asks for its removal after **one** case, and he isn't exaggerating. But granting the request brings last summer back.

### Splitting the key has a price too
| Path | Gains | Loses |
|---|---|---|
| Take the breaker out | no false cuts | protection for bookings in the next slowdown |
| Leave it as it is and tell Cléber when it opens | he knows at once | 756 needless refusals, now with a notice |
| One key per operation, with a connection cap for the whole | the car park goes down alone | a slow reaction where volume is low |

The third looks like the clear winner until you do the sum. The breaker needs 20 calls to have an opinion. The car park gathers 20 in 1 minute 40 seconds. The accessible room, with nine requests in 42 minutes, would take **an hour and a half**. For it, the breaker doesn't exist.

So the two of them change the question. An accessible room can have neither a breaker nor a false "request sent". If the call fails, the request goes on a list, and the front desk phones to confirm within 15 minutes. The car park gets its own key. The connection cap, common to all of them, protects bookings while each circuit makes up its mind.

The cost looks like this. The front desk gains a task it never asked for, and its manager has to accept it. Nivaldo loses the freedom to change thresholds alone: the key and the threshold of each operation now carry Cléber's name next to his. Cléber loses the argument that the problem is always someone else's, because he will have to say, operation by operation, what may be refused. And the message on the screen becomes "not confirmed yet", which brings phone calls.

::: exercicio Give notice before you cut
Your team is going to put a breaker in front of another area's service. Write the message to the person who looks after it, in up to six sentences, before switching it on.
:::
::: solucao
One version: "Cléber, I want to protect bookings when your service goes slow, and that means refusing calls to you. I have in mind one circuit for each operation, and never a single one for everything. I need you to tell me which requests can't be refused and what to do with them if the service goes down. When a circuit opens, your team gets the notice in the same minute, with the operation and the reason. Let's open each one on purpose on Tuesday at 10, so that you can see what the guest sees. If anything there doesn't work for you, we don't switch it on."

**Marking, from 0 to 5.** Says clearly that it will refuse the other team's work (1). Asks what can't be refused (1). Names the key in the words of the business (1). Agrees the notice and the test, with a date (1). Leaves the other side able to change or postpone the decision (1).
:::

**One step up.** A principal reads every breaker as an agreement between two teams and looks for the second signature. A director asks why the screen lied to Abigail. She holds bookings to a completion rate, and "request sent" raises that rate. Nobody showed her how many requests had been sent nowhere, and she hadn't asked either.

## The dependency that is ill only for you
Huang and co-authors, with incidents from Azure, named a kind of failure that defeats breaker logic: **grey failure**. They define it by a difference in observation: at least one application sees the system as unhealthy, while the system's own observer sees it as healthy [@huang2017, p. 3].

The breaker helps here, because it observes from the user's position. But the same definition shows two limits.

**The test may look in the wrong place.** If recovery is decided by a health route that replies without touching the database, the circuit closes with the service still ill, opens again, and keeps going back and forth. Envoy documents the case: when the active check passes and real traffic fails, the host returns to load balancing too early, and there is an option to switch that behaviour off [@envoyod].

**Removing the sick may make the others ill.** The paper tells of a degraded server that was restarted, came back, received writes and went down again, until it was taken out. The lost capacity squeezed the healthy servers and ended in a cascading failure [@huang2017, p. 2]. That is why Envoy has a maximum percentage of ejected hosts: past the limit, the bad host **stays** [@envoyod]. It looks wrong and is right. If most of them seem ill, the load or the observer is the more likely problem.

## A system with two modes is harder to test
The strongest objection comes from Amazon's engineering library. The company's text on timeouts and retries acknowledges the use of breakers and points to the cost: they introduce modal behaviour that is difficult to test, and can add considerably to recovery time. The choice it reports is to limit retries with a local token bucket [@aws2019a].

The disagreement with those who recommend breakers by default has a concrete explanation. The token bucket limits the **extra load** of the retries and lets the first attempt of each request through. It never refuses a request that would have worked. The breaker refuses the first attempt too, which only pays off when that attempt is expensive for the caller. So:

| Situation | Who is right |
|---|---|
| Asynchronous call, cheap connection, the problem is a retry storm | Amazon's text: limit the retries |
| A thread held per call, a long deadline you don't control, a fallback ready | Those who defend the breaker |
| Mandatory dependency with no alternative | Neither brings the reply back; the breaker only makes the error fast |

This table is the lesson's interpretation, not a measured result.

Bronson and co-authors add a reason in favour. In metastable failures, the system stays down after the original cause has gone, because a loop holds it there; blocking all requests with a breaker is on the list of ways out they mention, next to shedding load and limiting retries [@bronson2021, PDF p. 4]. In a later survey of public incidents, retry policy was the most common sustaining mechanism, in more than half of the cases studied [@huanglx2022, PDF p. 4]. The cascading failure lesson deals with that loop.

## What the experiments show, and how much they weigh
| Study | Method | Result | Why be cautious |
|---|---|---|---|
| Mendonça and others (2020) | Model checking, 1 client and 1 service | Well-tuned retry and breaker greatly reduce the holding of resources, with a moderate increase in time | The authors warn: no network failures and no empirical validation |
| Costa and others (2022) | Experiment with the Polly (C#) and Resilience4j (Java) libraries | Retry can be more effective than the breaker at reducing contention for external resources | We read only the abstract |
| Sedghpour and others (2021) | Istio on Kubernetes, overload | An adaptive limit beats the static one | "Circuit breaker" there is a request limit; we read only the abstract |
| Meiklejohn and others (2022) | Mapping of libraries and case studies | A coarse key reduces reliability | One company, cases simplified by the authors |

The sources are [@mendonca2020, PDF p. 10; @costa2022; @sedghpour2021; @meiklejohn2022]. The result of Costa and colleagues surprises anyone who has only read pattern catalogues. A possible reason, which is ours: with a single client and a growing wait between attempts, the retry itself already stops knocking on the door. The breaker wins when **many independent requests** share the knowledge that the door is shut.

A recent systematic review started from 412 records, kept 26 studies and concluded that over-tight breaker thresholds reduce throughput, and that isolation limits the reach of a failure but lowers resource utilisation [@mohammad2025, p. 3]. It is a single-author text on arXiv, and twenty-six studies with different methods and metrics are too few to recommend numbers. None of the works we read supports "50% in 10 seconds" as a universal value. Such numbers are a library's starting point.

## When the bulkhead itself fails
- **The thread that won't die.** Hystrix warns that, in Java, the timeout gives control back to the caller, but the thread may stay stuck if the network library ignores the interruption. The bulkhead fills with work already abandoned [@hystrix]. The deadline has to exist inside the network client as well.
- **The forgotten shared resource.** Separate connections over the same processor, the same memory or the same database. The wall exists on one floor and is missing on the next.
- **The embrace between pools.** Google's SRE book describes two services that call each other using the same set of threads that serves requests: each waits for a place in the other, and the saturation spreads [@ulrich2016]. Separate those who receive from those who wait.
- **The refusal counted as a failure.** Hystrix reports to the breaker successes, failures, timeouts and also **rejections** for lack of a thread [@hystrix]. So a local peak, with a healthy dependency, can open the circuit. Decide on purpose whether the bulkhead's refusal counts.

# agora
## Exercises
::: exercicio False alarms a day
A healthy service fails in 10% of calls, independently. The breaker opens at 3 failures in a row. There are 20 calls a second. How often does it open by chance? What changes with 5 failures in a row?
:::
::: solucao
For $p=0.1$ and $k=3$, $E_3=1{,}110$ calls, or 55.5 seconds. With $k=5$, it is 111,110 calls, or 5,555 seconds: about an hour and a half. Neither is acceptable for a service in its normal state. The defect is the criterion: with 10% failures expected, use a proportion in a window.
:::

::: exercicio Size of the bulkhead
A dependency receives 50 calls a second and replies in 80 ms. The deadline is 400 ms. What is the smallest number of connections that refuses at most 1% on a normal day? How much does it refuse if the dependency hangs?
:::
::: solucao
The normal load is $50\times0.08=4$. Working out the formula: $B(8,4)=3.04\%$, $B(9,4)=1.33\%$ and $B(10,4)=0.53\%$. That makes **10** connections, not 4: the average ignores bursts. When it hangs, the load becomes $50\times0.4=20$, and $B(10,20)$ is 53.8%. That refusal is the bulkhead doing its job: the damage stopped at 10 connections, when the dependency wanted 20.
:::

::: exercicio Availability with a fallback
Points work 99.5% of the time. When they fail, the payment goes ahead and records the points in a queue that works 99% of the time. What is the availability of the whole if failures are independent? And if, at the moments when points go down, the queue only works 60% of the time, because it shares the same network?
:::
::: solucao
Independent: $1-0.005\times0.01=99.995\%$. With the dependence: $1-0.005\times0.40=99.8\%$. What matters is the chance that the fallback works **given that** the main path has failed. The unavailable time is forty times longer, with the same drawing on the board. That is why the Hystrix documentation asks for a fallback without a network dependency whenever possible [@hystrix].
:::

::: exercicio The right key
A document service keeps its files in 16 shards. Shard 7 goes down. Calls are spread evenly, and the breaker opens at 50% failures. Compare one key per service with one key per shard. Then change the threshold to 5%.
:::
::: solucao
Per service, shard 7 accounts for 1/16 of the calls, 6.25% failures. With a 50% threshold, the breaker **never opens**, and each call to shard 7 waits for the whole deadline. With a 5% threshold, it opens, and brings down the 15 healthy shards. No threshold works with the wrong key. With a key per shard, shard 7 has 100% failures and opens alone. The price: each counter receives 1/16 of the traffic and takes 16 times longer to fill the minimum sample. The Azure documentation gives the same warning about sharded data [@azurecb].
:::

::: exercicio Qualifying level: the limit of the cap
In the theorem on the cap against the wall, show that, when the risky load $a_2$ grows without limit, the refusals of the critical class tend exactly to $B(c-k,a_1)$. Conclude what the cap guarantees and what it doesn't.
:::
::: solucao
The refusal rate is $\sum_j w_jB(c-j,a_1)/\sum_j w_j$, with $w_j=(a_2^j/j!)S_{c-j}$ and $j$ from 0 to $k$. Divide numerator and denominator by $a_2^k$. Every term with $j<k$ is multiplied by $a_2^{j-k}$, which tends to zero. The terms $j=k$ remain, and the quotient tends to $B(c-k,a_1)$.

The limit is never exceeded and is reached in the worst case. At the worst moment, the cap is equivalent to the wall. At any better moment, it gives the spare room back to the critical class. What it doesn't guarantee is tolerance to **two** bad classes at once. With caps $k_1$ and $k_2$ on two risky classes, the same proof gives $B(c-k_1-k_2,a_1)$. Ten dependencies with a cap of 10 on 40 connections protect nobody.
:::

## A research plan that fits in a month
**Question.** For a dependency that fails partially, which criterion loses fewer good requests: failures in a row, a proportion in a window, or a retry limit without a breaker?

**Method.** Two services on your machine, a load generator with random arrivals and an injector that controls the failure rate (0, 5, 20, 40 and 100%) and its concentration in time (isolated failures or bursts with the same average). For each combination, thirty runs with recorded seeds.

**Measures.** Good requests refused, seconds of held connection, time to react and time to return. Record all four: a criterion may win on one and lose on another.

**Threats.** A single client hides the effect of many instances. A generator that waits for the reply before sending the next call reduces the load during the outage itself, and that favours whoever has no protection. So do parameters chosen after seeing the result: fix them beforehand.

**Extension.** The models of Mendonça and colleagues are published for the PRISM model checker [@mendonca2020, PDF p. 10]. Comparing their prediction with your measurement would address the limitation the authors themselves state.

# lembrar
## What is still debated
::: debate Should a breaker be the default on every call?
**Yes, say the defenders of the service mesh.** The argument is forgetfulness. If you depend on each team remembering to install one, some call will be left unprotected. Envoy presents it as an advantage to enforce limits in the network, without changing each application [@envoycb].

**No, reply Meiklejohn and colleagues.** What is transparent is also invisible. Automatic protection doesn't know which part of the call defines the failure, and the team doesn't even notice that a code change has switched the key [@meiklejohn2022, p. 6-7].

**A possible synthesis.** Concurrency limits and deadlines can be a default, because they rarely refuse a request that would have worked on a normal day. A breaker that counts failures calls for a considered key and a tested fallback, and so should be a deliberate choice. This synthesis is the lesson's.
:::

## Open problems
::: aberto How much a fine key delays the reaction
**Question.** Partitioning the state by method, host or customer avoids switching off what works, but each counter gets less data. Where is the balance? Meiklejohn and co-authors list this among the unanswered challenges [@meiklejohn2022, p. 14].

**How to investigate.** A model with a key in levels: the fine counter uses information from the coarse one while it has little data, as in a weighted average. Compare it with fixed keys on incident records or injected failures.

**Threat.** Public records almost never carry the calls one by one. **What would change the conclusion:** if real failures are nearly always of the whole service, a fine key only brings delay.
:::

::: aberto Tuning itself without oscillating
**Question.** Aderaldo shows in his thesis that the space of configurations grows exponentially with services, loads and failures, and that some parameters are far more sensitive than others [@aderaldo2025]. Can the system find the numbers and stay stable when several adjust at the same time?

**How to investigate.** One controller per service, in a chain of three or more, with a varying load. Measure whether one's decisions become a disturbance for the next.

**Threat.** The controller is tuned on the same load it is evaluated on. Keep the two apart.
:::

::: aberto Holding back only the retries
**Question.** RetryGuard, proposed in 2025, suppresses retries and lets new requests through, and its authors contrast that with the breaker, which cuts both [@tavori2025, p. 2]. Under what conditions is that enough?

**How to investigate.** Separate two causes of an outage: too much load and a defect. With too much load, holding back retries gives capacity back. With a defect, the first attempt is lost too, and whoever holds a thread keeps suffering.

**What would change the conclusion.** If almost all long outages are sustained by retries, the breaker loses a good part of its justification.
:::

## To decide on Monday
1. Write the key of each breaker in one sentence: "switches off this operation, of this service, for these customers". If the sentence is frightening, the key is too coarse.
2. Compare $mN/\lambda$ with the length of the outages that worry you. If it is larger, the breaker is decoration; keep the deadline and the bulkhead.
3. Size the bulkhead with the normal load and the B formula, and check how much it holds during an outage, $\lambda T$.
4. Prefer a cap to a wall when only one of the sides is critical.
5. Force each circuit to open in a scheduled test, and see what the person receives. A circuit that has never opened is a promise nobody has checked.
