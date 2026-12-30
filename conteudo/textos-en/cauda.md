# ideia
## The tail is the upper part of the distribution, and the screen meets it through the maximum

The text above speaks of "slow" and "fast". To calculate with care, we have to replace the two words with a distribution. Call $X$ the response time of a call and $F(x) = \Pr[X \le x]$ the share of calls that finish within $x$ milliseconds.

::: definicao Quantile, tail and fan-out
The **quantile** of order $p$ is the smallest time that covers a share $p$ of the calls: $x_p = \inf\{x : F(x) \ge p\}$. The p99 is $x_{0.99}$. The **tail** above $x$ is the share that goes past that time: $\bar F(x) = 1 - F(x)$. A request **fans out** with width $n$ when it fires $n$ calls and finishes only when all of them finish. Its time is $M_n = \max(X_1, \dots, X_n)$.
:::

**That last line holds the whole lesson.** Whoever waits for everyone doesn't get a typical call: they get the worst of $n$. So the useful question about a service that others call isn't "what is its average time?". It is "how often does it miss the deadline, and how many times per request does someone depend on it?".

If the calls share one distribution and are independent, the maximum stays below $x$ when all of them stay below $x$. The chances multiply:

$$ \Pr[M_n \le x] = F(x)^n \qquad \Pr[M_n > x] = 1 - F(x)^n $$

The lesson's program calculates the second expression with $F(x) = 0.99$.

## The name dates from 2013, but measuring the tail came earlier

In 2007 the team behind Dynamo, Amazon's key-value store, explained why it didn't write targets with the mean or the median. A customer with a long purchase history needs more work from the system, and a target on the mean would hide that very customer. Internal targets were measured at the 99.9th percentile, and the paper records an economic limit: going beyond it would cost too much for the gain [@decandia2007, p. 207]. In the same paper, the 99.9th percentiles of reads and writes sit about ten times above the means [@decandia2007, p. 214].

That work treats the tail as a question of **who** suffers. In 2013 Jeffrey Dean and Luiz André Barroso added the question of **how many** suffer, and gave the problem its name [@dean2013]. Their argument is a parallel with fault tolerance. Nobody builds a data centre on the assumption that no disk will break: you build a reliable whole out of parts that fail. In the same way, removing all variation in time isn't feasible at large scale, and what remains is to build a predictable whole out of unpredictable parts.

Two figures in the article show the size of the effect. The first is hypothetical: with one slow response in every 10,000 and 2,000 servers per request, almost one request in five is slow [@dean2013, p. 76]. The lesson's formula agrees: $1 - 0.9999^{2000} = 18.1\%$. The second was measured in a real Google service, seen from the root of the call tree:

| What finished | p50 | p95 | p99 |
|---|---|---|---|
| One leaf at random | 1 ms | 5 ms | 10 ms |
| 95% of the leaves | 12 ms | 32 ms | 70 ms |
| All the leaves | 40 ms | 87 ms | 140 ms |

Compare the first and last rows [@dean2013, p. 77]. The p99 of a leaf is 10 ms, and half of the complete requests take 40 ms or more. Nobody looking at one leaf's dashboard would foresee that. Compare the last two rows as well: waiting for the final 5% accounts for half of the p99 of the complete request.

## Fan-out exists outside the examples, and its size has been measured

You might think that 40 or 100 calls is a classroom exaggeration. A 2023 study of Meta's microservices measured the traces of three families of requests. In the family that builds pages, the median depth is 4 levels and the median width is 472 calls on a single level. At the 99th percentile the depth rises only to 6, while the width goes past 7,000 [@huye2023, p. 9]. The trees are shallow and wide, and the authors link part of this to the way data is split: fetching a collection of items means asking many parts.

Two cautions prevent a hasty reading. The width adds up every call on the level, and not all of them run at the same time or are mandatory. And the other two families in the study have a median width of 1 and of 3. Wide fan-out is real, but your system may not have it. **Count before you tune.**

## Five groups look at the same tail and point to different causes

Authors who agree about the formula disagree about where the slowness comes from. That matters because each origin calls for its own cure.

| Who | Where the tail comes from | What they suggest |
|---|---|---|
| Dean and Barroso (2013) | Interference: shared machines, background tasks, garbage collection, queues, energy | Live with it and mask it, using replicas |
| Li and others (2014) | Part is unavoidable, because of the queue; the excess comes from the operating system and configuration | Compare with the queue's ideal and remove the excess |
| Primorac and others (2021) | The sum of the query's work and the machine's hiccup | Mask only the hiccup, and only with spare capacity |
| Gardner (2017) | The product of task size and server slowdown | Copy only to an idle server |
| Wodislawski and Morrison (2026) | The code itself, on rare paths | Measure and repair the slow requests |

Li and colleagues start from queueing theory and calculate the best possible tail for a server. Even when the work has a fixed duration, requests that arrive in bursts form a queue, and the queue creates a tail [@li2014, p. 2]. They then measure three real servers and look for the difference. In Memcached on four cores, at 80% utilisation, the p99.9 fell from 14 ms to 32 µs once they corrected scheduling, interrupts and power saving [@li2014, p. 2]. It is an awkward result for the idea that the tail is a fact of nature: in that case, almost all of it was configuration.

Primorac, Argyraki and Bugnion write service time as $S = P + J$. $P$ depends on the query and repeats in any replica. $J$ depends on the state of the machine at that instant [@primorac2021, p. 375]. Gardner, in her doctoral thesis, uses a product, $X \cdot S$, in which $X$ is the task's own size and $S$ is the server's slowdown [@gardner2017, p. 110]. In essence the two forms say the same thing: **a big task is big in every replica**. Sending a copy helps only against the other term.

Wodislawski and Morrison, in a manuscript from October 2026, point out that many services have dispersed times even with the machine under control, and that it is then worth searching the code for the path that only slow requests take. Across five services from a test suite, they report p99 latency between 21% and 5 times better in the cases they tuned [@wodislawski2026, p. 1]. It is a recent text, with no peer review that this lesson knows of.

The five don't cancel each other out. A route that combines them, and it is this lesson's reading, asks three questions in order. Does the tail show up in **one** replica at a time or in all of them together? Does the same request, repeated, stay slow? Does the queue explain what is left?

## Four neighbours the tail gets confused with

**A high mean.** A service can have an excellent mean and a bad tail. In Dean and Barroso's example, a typical call takes 10 ms and 1 in 100 takes 1 second. The mean is close to 20 ms, and no real request takes 20 ms.

**A slow component.** If one of the 40 services is always slow, the screen is always slow, and the trace shows the culprit. The amplified tail is different: everyone meets the target, and the culprit changes with each request. Hunting for "the slow service" in that case leads to an investigation with no end.

**Calls in series.** When one call waits for the previous one, the times **add up**. In a fan-out they compete, and the **largest** wins. Both situations get worse with numbers, but through different sums, which the "Run" part separates.

**Availability.** The formula $0.99^{40}$ is the same as for 40 mandatory dependencies that are up 99% of the time. The likeness is genuine: to the screen, a response that arrives after the deadline is worth the same as one that never arrived. The difference lies in the cure, because a late response can still be used.

# imagine
## The coach gets the rule right and hides three details

The day trip gets the main thing right: the last person sets the departure, and the cause changes with every trip. It misleads in three places.

The first is independence. If it rains, ten people are late together. The coach leaves late **once**, not ten times. Delays with a common cause concentrate the damage in fewer trips than multiplication predicts. The "Lines" part proves this.

The second is that the person on the coach has no copy. A service usually has replicas, and that is what lets you ask two machines for the same information. It would be like being able to invite two people for the same seat and take whoever turns up first.

The third is the driver. The driver can leave at 8 with whoever is there. The analogy makes waiting look compulsory, when on most screens it is a design choice.

# preveja
## Intuition sticks to the number it was given

If you answered "1%" or "about 10%" to the lesson's question, you are in good company. In a classic text from 1974, Amos Tversky and Daniel Kahneman describe bets with coloured marbles. Drawing a red marble seven times in a row, from a bag that is 90% red, has a 48% chance. Drawing a red one at least once in seven tries, from a bag that is 10% red, has a 52% chance. Most people preferred to bet on the first case rather than on a plain 50% event, and preferred the plain event to the second case. In both comparisons they chose the less likely option [@tversky1974, p. 1129].

The authors sum it up like this: people overestimate the chance that **everything** goes right and underestimate the chance that **something** goes wrong. Their explanation is anchoring: the person starts from the number on offer, 90% or 10%, and adjusts too little. In our question, the 1% is the anchor. The article itself applies the idea to complex systems, where the chance of failure of each part is small and that of the whole is underestimated [@tversky1974, p. 1129].

The experiment used bets, not latency dashboards. That the same bias appears in software teams is a reasonable assumption of this lesson, and not a result of that study.

## A sum you can do in your head, and how far it holds

The cheapest correction is to multiply: $n$ calls with a chance $p$ of being slow give close to $np$. That is a ceiling, and it holds even without independence, because the chance of a union never exceeds the sum of the chances. With independence there is a nearby floor too:

$$ np - \binom{n}{2}p^2 \;\le\; 1-(1-p)^n \;\le\; np $$

| Calls, with $p = 1\%$ | $np$ | Exact value |
|---|---|---|
| 10 | 10% | 9.6% |
| 40 | 40% | 33.1% |
| 100 | 100% | 63.4% |

While $np$ stays below 10%, the multiplication is off by less than half a point. When $np$ gets close to 1 it loses its meaning, and the good approximation becomes $1 - e^{-np}$: with $np = 1$, it gives 63.2%. That is why the case of 100 calls stops at around 63%, and not at 100%.

Another common mistake runs the other way: "each service has to be a little better". For the screen with 40 calls to be fast 99% of the time, each call has to be fast $0.99^{1/40} = 99.975\%$ of the time. The tolerance falls from 1 in 100 to 1 in 4,000. Whoever reads "99%" and "99.975%" sees a small difference. Whoever reads "1 in 100" and "1 in 4,000" sees the size of the request.

# rodar
## The screen's p99 is a much higher quantile of each service

The formula for the maximum can be read backwards. If $\Pr[M_n \le x] = F(x)^n$, the quantile $p$ of the screen is the point where $F(x)^n = p$. So:

$$ x_p(M_n) = x_{p^{1/n}}(X) $$

In words: **the screen's p99 is the p99.975 of each service, when there are 40 of them**. The screen doesn't invent slowness. It brings into daily life a piece of the distribution that the service's dashboard doesn't show.

| Calls | The screen's p99 reads this quantile of the service | That is, 1 in |
|---|---|---|
| 1 | 99% | 100 |
| 10 | 99.8995% | 995 |
| 40 | 99.9749% | 3,980 |
| 100 | 99.98995% | 9,950 |
| 1,000 | 99.998995% | 99,500 |

The practical consequence is strong. With 100 calls, the service's p99 tells you **almost nothing** about the screen's p99. What decides is what happens once in every ten thousand. If your measurement system stores up to the p99, it can't answer the question.

## The shape of the tail decides what growth costs

Two services with the same p99 can behave in opposite ways as the fan-out grows. The experiment below compares three shapes, all with a p99 of 10 ms, and calculates the screen's p99 with the formula above. Nothing is drawn at random.

::: experimento Three services with the same p99
```python rodar
from math import log


def exponential(q):
    return 2.17 * -log(1 - q)


def pareto(q):
    return 1.0 * (1 - q) ** (-1 / 2)


def two_modes(q):
    return 1000.0 if q > 0.99 else 10.0


shapes = {"exponential": exponential, "pareto": pareto, "two modes": two_modes}
print("n      ", *(f"{name:>12}" for name in shapes))
for n in (1, 10, 100, 1000):
    q = 0.99 ** (1 / n)
    print(f"{n:<7}", *(f"{f(q):>12.1f}" for f in shapes.values()))
```
Each column is a service and each row is a fan-out width. Read from top to bottom.
:::

**In the exponential**, multiplying the fan-out by 10 **adds** 5 ms. In the Pareto with exponent 2, multiplying by 10 **multiplies** the time by 3.16, the square root of 10. In the two-mode shape, which is the lesson's, everything jumps from 10 to 1,000 ms as soon as there is a fan-out, and then gets no worse: the tail has a ceiling.

```svg alt="Chart with the number of calls on a times-ten scale on the bottom axis and the screen's p99 on a times-ten scale on the left; the two-mode line jumps to 1,000 ms and stays flat, the Pareto line climbs as a ramp to 315 ms and the exponential line hardly climbs, from 10 to 25 ms" legenda="Three services with the same p99 of 10 ms. Both axes grow ten times at each mark. The shape of the tail, and not the service's p99, decides the price of a wider fan-out."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M60 30V215H385" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M60 145H385M60 75H385" stroke="#334155" stroke-width="1" fill="none"/><path d="M75 215L165 75H345" fill="none" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="9 5"/><path d="M75 215L165 180L255 145L345 110" fill="none" stroke="#facc15" stroke-width="4"/><path d="M75 215L165 202.7L255 193.9L345 187.1" fill="none" stroke="#34d399" stroke-width="4" stroke-dasharray="3 5"/><text x="52" y="220" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><text x="52" y="150" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><text x="52" y="80" font-size="15" fill="#a9b7c6" text-anchor="end">1,000</text><text x="75" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="165" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="255" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">100</text><text x="345" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">1,000</text><text x="222" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">parallel calls</text><text x="62" y="22" font-size="15" fill="#a9b7c6">screen p99, in ms</text><text x="262" y="64" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">two modes</text><text x="292" y="112" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">Pareto</text><text x="318" y="178" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">exponential</text></svg>
```

The design reading is direct. Faced with a two-mode tail, it is worth hunting the cause of the second mode or masking it, because cutting the fan-out from 100 to 50 changes almost nothing. Faced with a Pareto tail, cutting the fan-out pays well. Faced with an exponential one, fan-out is cheap, and the effort earns more elsewhere.

## Google's figures show a tail that gets thicker

The 2013 table allows a check that the article doesn't make. The sum below is this lesson's, and it assumes independent leaves and the same width $n$ in every request.

Half of the complete requests finish within 40 ms: $F(40)^n = 0.5$. And 99% finish within 140 ms: $F(140)^n = 0.99$. Take logarithms, divide, and the width $n$ disappears:

$$ \frac{\ln F(40)}{\ln F(140)} = \frac{\ln 0.5}{\ln 0.99} \approx 69 $$

For small tails, $-\ln F(x) \approx \bar F(x)$. So going past 40 ms is about 69 times more common than going past 140 ms. If the tail were exponential over that stretch, its time constant would be $100/\ln 69 \approx 23.6$ ms. But between a leaf's p95 and p99, 5 and 10 ms, the constant would be $5/\ln 5 \approx 3.1$ ms.

The tail decays almost eight times more slowly far out than close in. No single exponential describes both regions. This fits the mixture the article describes in words: a normal regime and rare interference. And it teaches a rule of measurement: **don't extend upwards a curve fitted at the p95**.

## Waiting for almost everyone changes the class of the sum

If the screen can appear with up to $m$ responses missing, it is only slow when $m+1$ calls or more are late. The number of slow calls follows the binomial distribution:

$$ \Pr[\text{slow screen}] = 1 - \sum_{i=0}^{m} \binom{n}{i} p^i (1-p)^{n-i} $$

| Responses that may be missing | 40 calls | 100 calls |
|---|---|---|
| none | 33.1% | 63.4% |
| 1 | 6.1% | 26.4% |
| 2 | 0.7% | 7.9% |
| 3 | under 0.1% | 1.8% |

Tolerating **two** absences in 40 takes the screen from 33.1% to 0.7% slow, without touching any service. To reach the same result while waiting for everyone, each service would have to cut its slowness from 1 in 100 to about 1 in 5,300. This is the basis of what Dean and Barroso call a good-enough response: in Google's search systems, once a sufficient share of the leaves has answered, the result goes out, with care taken to keep incomplete cases rare [@dean2013, p. 79].

The same mechanism explains why writing to a majority usually has a better tail than reading from everyone. If three replicas receive the write and two confirmations close the request, it is only slow when two or more are slow: $3p^2(1-p) + p^3$. With $p = 1\%$, that gives 0.03%. Dean and Barroso note that quorum algorithms tolerate the tail by construction, because they wait for part of three to five replicas [@dean2013, p. 80]. Quorum belongs to another lesson at this level; what matters here is that "wait for 2 of 3" and "wait for 3 of 3" sit on opposite sides of the same formula.

The sum has a hidden condition: the absences have to be **interchangeable**. In a search, any leaf may be missing. On Banco Alameda's screen, a missing balance and a missing advert aren't the same thing. That is why the lesson's decision separates one mandatory item from the rest, instead of accepting "any 38 of 40".

## In series, times add up and percentiles don't

A call that depends on the previous one forms a chain. The chain's mean is the sum of the means, always. The chain's p99 is **not** the sum of the p99s, and it can miss in either direction.

::: experimento Two services in series
```python rodar
from itertools import product


def quantile(dist, q):
    total = 0.0
    for value, chance in sorted(dist.items()):
        total += chance
        if total >= q - 1e-12:
            return value


def add(a, b):
    total = {}
    for (x, p), (y, q) in product(a.items(), b.items()):
        total[x + y] = total.get(x + y, 0) + p * q
    return total


for chance in (0.009, 0.004):
    step = {10: 1 - chance, 500: chance}
    two = add(step, step)
    print(
        f"slow {chance:.1%} of the time: p99 of one = {quantile(step, 0.99)} ms, p99 of two in series = {quantile(two, 0.99)} ms"
    )
```
The distribution is exact. Each step takes 10 ms, or 500 ms when it hiccups.
:::

**With a hiccup 0.9% of the time**, each step has a p99 of 10 ms, and the two together have a p99 of 510 ms. The sum of the p99s would give 20. The reason is the same as in the fan-out: two chances of a hiccup go past 1%. With a hiccup 0.4% of the time, the sum is right. The difference between the two cases **doesn't show** in the p99 of each step.

In a real system, fan-outs and chains combine into trees. The time of the request is that of the **critical path**, the longest sequence of dependent calls. The CRISP team, at Uber, calculates that path for each request and only then aggregates millions of them, because the path changes from one request to the next [@zhang2022, p. 656]. In one of the cases reported, a call absent from the path in the p50 traces took 47% of the time in the p95 traces [@zhang2022, p. 663]. Whoever looks at the typical trace doesn't see what makes the tail.

## Each technique moves one letter of the formula

With what we have derived, the well-known techniques stop being a list to memorise. Each one changes a term.

| Technique | What it changes | What it charges |
|---|---|---|
| Prepared summary, fewer calls | Lowers $n$ | Data with some delay |
| Partial response with a deadline | Swaps $m = 0$ for $m > 0$ | An incomplete screen and a completeness target |
| Fixing the origin of the hiccup | Lowers $p$ | An investigation in each service |
| Hedged request | Swaps $p$ for $p \cdot p$ in the independent part | Extra calls, and an operation that can repeat |
| Tied requests | The same, with the copy already in the other machine's queue | Servers that notify each other and cancel |
| Synchronising background tasks | Raises the common part and lowers the individual one | Everyone hiccups together, briefly |

Tied requests deserve an explanation. The client sends to two machines right at the start, and each copy knows about the other. When one starts to run, it tells the other to give up. The gain is that there is no deadline to wait for before reacting. In the BigTable read test, the p99 fell 37% on an almost idle group of machines, with less than 1% of extra disk use [@dean2013, p. 78]. The technique only makes sense when the wait is in the **queue**. If the slowness appears during execution, both copies have already made up their minds and the message doesn't help.

The last row of the table is surprising too. It doesn't reduce anybody's work: it changes the **correlation**. The next part shows the sum.

# linhas
## Why the maximum grows slowly or quickly: two derivations

The table in the "Run" part showed the exponential adding and the Pareto multiplying. Now comes the reason.

::: teorema Growth of the maximum
Let $X_1, \dots, X_n$ be independent, with the same distribution.
(a) If $\Pr[X > x] = e^{-\mu x}$, then $E[M_n] = \frac{1}{\mu}\left(1 + \frac12 + \dots + \frac1n\right)$, which grows like $\frac{\ln n}{\mu}$.
(b) If $\Pr[X > x] = (x_0/x)^{\alpha}$ for $x \ge x_0$, then $\Pr[M_n \le n^{1/\alpha} x_0\, y] \to e^{-y^{-\alpha}}$ for every $y > 0$: the maximum grows like $n^{1/\alpha}$.
:::

::: demonstracao
**(a)** Picture the $n$ calls running at the same time. The first to finish is the minimum of $n$ exponentials, which is also exponential, with rate $n\mu$, and takes $\frac{1}{n\mu}$ on average. The exponential has no memory: the $n-1$ that remain behave as if they were starting now. The next one finishes after $\frac{1}{(n-1)\mu}$ on average, and so on, down to the last, which takes $\frac{1}{\mu}$ on its own. The sum of these waits is $\frac1\mu \sum_{i=1}^n \frac1i$. The sum of the reciprocals grows like $\ln n$.

**(b)** For large $n$, $n^{1/\alpha} y \ge 1$, and the tail at the point $x = n^{1/\alpha} x_0 y$ is $(n^{1/\alpha} y)^{-\alpha} = y^{-\alpha}/n$. So $\Pr[M_n \le x] = \left(1 - \frac{y^{-\alpha}}{n}\right)^n$, which tends to $e^{-y^{-\alpha}}$ by the limit that defines the exponential.
:::

**The proof of (a) carries a useful picture.** With 100 exponential calls, the average wait is 5.19 times that of one. Of those 5.19 units, the **last** call accounts for a whole 1, and the last two for 1.5. It is the theoretical version of what Google's table showed with the final 5%.

The two limits aren't a collection of isolated cases. Fisher and Tippett showed, in 1928, that the limiting distribution of the largest value of a big sample has to satisfy an equation that greatly restricts its form [@fisher1928]. That explains why it is worth sorting tails into families instead of memorising curves.

## If the slowness has a common cause, the independent sum is a ceiling

The lesson warns that the sum assumes independence. It remains to say **which way** it errs. The answer depends on how the dependence arises.

Suppose there is a shared condition $Z$: the time of day, the load on the database, the state of the network. Given the condition, each call is slow with chance $Q = q(Z)$, with no influence from the others. On average, $E[Q] = p$: each service's dashboard still shows 1%.

::: teorema Common cause
In this model, $\;p \;\le\; \Pr[M_n \text{ slow}] \;\le\; 1 - (1-p)^n$.
:::

::: demonstracao
Given the condition, the chance that all are fast is $(1-Q)^n$. Taking the average, $\Pr[\text{all fast}] = E[(1-Q)^n]$. The function $t \mapsto t^n$ is convex on $[0,1]$. By Jensen's inequality, the average of the function is greater than or equal to the function of the average: $E[(1-Q)^n] \ge (1 - E[Q])^n = (1-p)^n$. That gives the ceiling. The floor holds because, if the first call is slow, the screen is slow.
:::

**The experiment splits the same 1% between a common cause**, which hits everyone at once, and a cause of each call's own.

::: experimento The same 1%, three origins
```python rodar
from random import Random

draw = Random(11)


def screen(n, common, own):
    if draw.random() < common:
        return True
    return any(draw.random() < own for _ in range(n))


n, screens = 40, 20000
for share in (0.0, 0.5, 0.9):
    common = 0.01 * share
    own = (0.01 - common) / (1 - common)
    slow = sum(screen(n, common, own) for _ in range(screens)) / screens
    formula = 1 - (1 - common) * (1 - own) ** n
    print(f"common cause {share:.0%}: simulated {slow:.1%}, formula {formula:.1%}")
```
The formula column uses the exact expression of the two-cause model. In all three cases, each service on its own is slow 1% of the time.
:::

**The screen goes from 33% to 5% slow without any service dashboard changing.** This is why a team can calculate 33% and measure 12%: the sum isn't wrong, the assumption is.

There is a case where the sum errs the other way. Imagine 100 servers that do maintenance in rotation, one at a time, without a pause. Each is busy 1% of the time, and there is **always** one busy. A screen that needs all 100 is slow 100% of the time, not 63%. Here the dependence is negative: one server's slowness guarantees that the others are fast. The only general limit is the sum, $\min(1, np)$. From this comes a recommendation by Dean and Barroso that looks wrong at first sight: in wide fan-outs it pays to **synchronise** machine maintenance, so that all of them hiccup in the same brief moment and spoil few requests [@dean2013, p. 76].

```svg alt="Two timelines with four servers each. On the left the maintenance windows are spread out and eight out of eight screens meet one. On the right the windows happen together and only two of the eight screens are hit" legenda="Each row is a server, and the pink block is its maintenance. The total work is the same in both panels. Spread out, maintenance hits every column of screens; together, it hits two in eight."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="105" y="26" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">in rotation</text><text x="295" y="26" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">synchronised</text><g fill="#17202c" stroke="#334155" stroke-width="1.5"><rect x="25" y="44" width="160" height="26"/><rect x="25" y="76" width="160" height="26"/><rect x="25" y="108" width="160" height="26"/><rect x="25" y="140" width="160" height="26"/><rect x="215" y="44" width="160" height="26"/><rect x="215" y="76" width="160" height="26"/><rect x="215" y="108" width="160" height="26"/><rect x="215" y="140" width="160" height="26"/></g><g fill="#f472b6"><rect x="25" y="46" width="40" height="22"/><rect x="65" y="78" width="40" height="22"/><rect x="105" y="110" width="40" height="22"/><rect x="145" y="142" width="40" height="22"/><rect x="255" y="46" width="40" height="22"/><rect x="255" y="78" width="40" height="22"/><rect x="255" y="110" width="40" height="22"/><rect x="255" y="142" width="40" height="22"/></g><g fill="#fb8b8b"><path d="M29 178h12v12h-12zM49 178h12v12h-12zM69 178h12v12h-12zM89 178h12v12h-12zM109 178h12v12h-12zM129 178h12v12h-12zM149 178h12v12h-12zM169 178h12v12h-12zM259 178h12v12h-12zM279 178h12v12h-12z"/></g><g fill="#34d399"><circle cx="225" cy="184" r="6"/><circle cx="245" cy="184" r="6"/><circle cx="305" cy="184" r="6"/><circle cx="325" cy="184" r="6"/><circle cx="345" cy="184" r="6"/><circle cx="365" cy="184" r="6"/></g><text x="105" y="214" font-size="16" fill="#e6edf3" text-anchor="middle">8 of 8 screens slow</text><text x="295" y="214" font-size="16" fill="#e6edf3" text-anchor="middle">2 of 8 screens slow</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">time, from left to right</text></svg>
```

## Which service to improve first when they aren't alike

In real systems, each call $i$ has its own chance $p_i$ of being late. With independence, the screen is fast with chance $R = \prod (1-p_i)$. How much does $R$ improve if one service improves a little? Differentiate:

$$ -\frac{\partial R}{\partial p_i} = \prod_{j \ne i}(1-p_j) = \frac{R}{1-p_i} $$

With small chances, this value is almost the same for all of them. Removing one percentage point of lateness from **any** service is worth almost the same to the screen. That goes against a common impulse, which is to treat the service that matters most to the business as the one that matters most to the tail. The priority becomes the price: where does it cost least to remove a point?

There are two practical limits. A service can't improve by more than its own $p_i$. If 39 services are late 0.1% of the time and one is late 5%, the screen is late 8.6% of the time. Bringing that one to zero gives 3.8%, and bringing **ten** of the others to zero gives only 7.7%. And a service called several times by the same screen counts several times: with $k$ calls, the chance enters as $(1-p_i)^k$, and the derivative is multiplied by almost $k$. Look first for whatever is called in a loop.

## The same tail weighs more on those who need more calls
The previous section chooses which service to improve from the screen's point of view. What is missing is to ask **whose** screen it is. A fan-out that grows with a person's life spreads slowness unevenly, even when each service treats everybody the same. The scene is composite and fictional, with made-up numbers.

A city's schools have opened enrolment online. The page makes 12 calls per child, all of them required, and each takes over 10 seconds 1% of the time. When that happens, many people start the form again. In the first week, 20,000 families came in.

| Children in the family | Families | Calls | Chance of a slow screen | Families with a slow screen |
|---|---|---|---|---|
| 1 | 14,000 | 12 | 11.4% | 1,591 |
| 2 | 4,000 | 24 | 21.4% | 857 |
| 3 | 1,400 | 36 | 30.4% | 425 |
| 4 | 600 | 48 | 38.3% | 230 |

The sum assumes independence, as at the start of the lesson. Overall, 15.5% of the screens were slow.

### Three people, three true numbers
Rosália, who is responsible for the product, reports to the city: "84.5% of screens are fast". It is true, and the contract asks for 80%.

Silas heads the places service, called on every screen. His p99 is on target. He has already spent two weekends investigating "the slowness of places" and found no defect, because there isn't one. When he hears the word enrolment, he prepares his defence.

Severina works in the office of a school on the outskirts. She has no number, she has a queue at the counter: mothers and grandmothers with three or four children, a borrowed phone, on their third attempt. She sent a message: "it doesn't work here". They answered that the dashboard was green.

### Those who complain aren't a sample of those who wait
Rosália does what looks fair: she opens the complaints. There are 96 from families with one child and 5 from families with four. She concludes that the problem is with small families. Divide by what each group went through: 6% of the one-child families that got a slow screen complained, and 2% of those with four. People with four children went to the counter, or gave up for that day.

This isn't only the scene's. Zhi Liu, Uma Bhandaram and Nikhil Garg studied more than 100,000 reports from residents to New York's parks department. They used repeated reports of the same problem to estimate the delay in reporting. Similar problems were reported at quite different rates depending on the neighbourhood, with differences of up to three times, and the rate rose with income and education [@liu2023, p. 1 and 3]. These are fallen trees, not screens, and the correlation doesn't tell us the cause. This lesson's reading is short: **complaints measure slowness multiplied by how able people are to complain.**

And there is an honest counterweight. Half of the slow screens, 1,591 out of 3,103, really do belong to families with one child. Looking only at large families would also leave many people waiting.

### Three repairs, and who pays for each
| Repair | Slow screens | Who pays |
|---|---|---|
| Reduce slowness in each service | depends on how much each can manage | every team, including those already on target |
| Show the page without the list of places | the wait goes away | the family, who choose a school without knowing if there is room |
| One call per family, not per child | 11.4% for every size | Silas's team, for six weeks |

The third takes slow screens from 3,103 to 2,272 and ends the inequality between families. Silas's team has no defect at all, and is the one that will do the work. The search for places on a map, which it promised the schools for March, moves to April.

Rosália takes the proposal and changes her opening sentence. Instead of "your service is slow", she says: "your service is on target. It is our page that calls it four times for the same family, and only you can change that". Silas asks for two things: that she announces the delay to the map, with the reason, and that the dashboard starts to show slowness by number of children. Meanwhile, Severina gets a phone line to book assisted enrolment. It is a patch, it costs people's hours, and it serves those who are in the queue today.

::: exercicio Show whom the average hides
Your product's dashboard is on target, and someone who serves the public says that "it doesn't work". Write the message to the person responsible for the product, in up to six sentences, proposing what to measure.
:::
::: solucao
One version: "Rosália, the 84.5% is right, and Severina's message may be right too. The page makes 12 calls per child, so the chance of slowness goes from 11% with one child to 38% with four. The complaints don't show it, because people with more children complain less often for each slow screen. I propose splitting the dashboard by number of children this week. If the difference doesn't show up, my explanation is wrong, and I'll go to the school to see what happens. If it does, the repair is ours, not the places team's."

**Marking, from 0 to 5.** Doesn't deny the existing number (1). Links slowness to a feature of use, with a sum (2). Says what would knock the explanation down (1). Doesn't accuse the team that is on target (1). Using the family as a moving story, without proposing a measure, loses a mark.
:::

**One step up.** For every dashboard, a principal asks "who makes more calls than average?", because that person lives in the tail. A director sees that she accepted a single target in the contract and, with it, agreed that one screen in five may fail without anybody having to say whose. Rosália's green and Severina's queue came from the same signature.

## What a hedged request is worth, with the formula and with dependence

In a hedged request, the copy goes out after a delay $d$. If $X$ and $Y$ are the times of the two replicas, the perceived time is $T = \min(X, d + Y)$. With independent replicas and the same tail $\bar F$:

$$ \Pr[T > t] = \begin{cases} \bar F(t) & t < d \\ \bar F(t)\,\bar F(t-d) & t \ge d \end{cases} \qquad \text{extra calls per call} = \bar F(d) $$

The first line says that nothing changes before $d$. The second says that, to go past $t$, **both** have to fail. The operator chooses the cost: setting $d$ at the p95 limits the extra calls to 5%, which is Dean and Barroso's suggestion [@dean2013, p. 77].

The formula lets us check the lesson's challenge. There, the screen is slow when it goes past 1,000 ms, which takes two hiccups: $0.01 \times 0.01 = 0.0001$ per call. Over 40 calls, $1 - 0.9999^{40} = 0.40\%$. The program showed 0.2%. There is no contradiction: in 2,000 screens we expect 8 slow ones, and 4 came out. A result of 4 or fewer happens in 10% of simulations. **The better the cure, the more samples you need to measure it.** The real reduction is from 33.1% to 0.40%, close to 83 times, and not the 160 times the simulation suggests.

In a Pareto tail, the product $\bar F(t)\bar F(t-d)$ behaves like $t^{-2\alpha}$ for large $t$. The exponent doubles, and growth with the fan-out goes from $n^{1/\alpha}$ to $n^{1/(2\alpha)}$. In the Pareto column of the "Run" part, multiplying the fan-out by 10 would cost 1.78 times instead of 3.16. Hedging doesn't only lower the curve: it changes its slope.

Now go back to the common cause. If the condition $Z$ hits both replicas, the chance that both fail is no longer $p^2$:

$$ E[Q^2] = p^2 + \operatorname{Var}(Q) $$

The variance term is the part of the slowness that the copy does **not** reach. The table applies the two-cause model to screens of 40 calls:

| Share of the 1% that is common | No hedge | With hedge | Gain |
|---|---|---|---|
| 0% | 33.1% | 0.40% | 83 times |
| 50% | 18.7% | 0.60% | 31 times |
| 90% | 4.8% | 0.90% | 5 times |
| 100% | 1.0% | 1.0% | none |

The hedge column never drops below the common share. Before building the hedge, it is worth measuring that share, and exercise 4 shows how.

## When the copy stops helping: the one-third limit

So far the copy has cost the rest of the system nothing. It does cost something. Each copy occupies a machine and lengthens the queue for other requests. Vulimiri and colleagues analysed the extreme case, in which **every** request is sent twice and none is cancelled, and defined the threshold load: the highest utilisation below which duplicating always reduces the mean [@vulimiri2013].

::: teorema One-third limit (Vulimiri and others)
In servers with Poisson arrivals, exponential service and replicas treated as independent, duplicating every request reduces the mean time if, and only if, the original load $\rho$ is below $1/3$.
:::

::: demonstracao
Take the mean service time as the unit. Without copies, each server is an M/M/1 queue with load $\rho$, and the response time is exponential with rate $1-\rho$. The mean is $\frac{1}{1-\rho}$. With copies, the load doubles and each server responds at rate $1 - 2\rho$. The request keeps the smaller of two responses, which is exponential with rate $2(1-2\rho)$. Duplicating wins when $2(1-2\rho) > 1-\rho$, that is, when $\rho < \frac13$.
:::

**The proof hands us one detail for free.** Both times are exponential, so comparing the rates holds for **every percentile**, not only for the mean. In this model, the load at which the copy starts to hurt the p99 is also one third.

With other distributions, the authors have strong evidence, but no general proof, that the limit lies between 25% and 50% of load, and approaches 50% when service time varies a lot [@vulimiri2013]. The 50% ceiling is immediate: above it, doubling the load goes past 100%. The experiment repeats the idea with a service like Primorac's: exponential work plus a rare, long hiccup.

::: experimento The copy helps until the queue sends its bill
```python rodar
from random import Random


def simulate(load, copies, requests=60000, servers=20):
    draw = Random(5)
    free = [0.0] * servers
    now, times = 0.0, []
    for _ in range(requests):
        now += draw.expovariate(load * servers)
        ends = []
        for s in draw.sample(range(servers), copies):
            hiccup = 14.0 if draw.random() < 0.01 else 0.0
            service = draw.expovariate(1 / 0.86) + hiccup
            free[s] = max(now, free[s]) + service
            ends.append(free[s] - now)
        times.append(min(ends))
    times.sort()
    return sum(times) / requests, times[int(0.99 * requests)]


print("load    mean 1 / 2 copies     p99 1 / 2 copies")
for load in (0.1, 0.2, 0.3, 0.4, 0.45):
    (m1, p1), (m2, p2) = simulate(load, 1), simulate(load, 2)
    print(f"{load:.2f}    {m1:6.2f} / {m2:6.2f}      {p1:6.1f} / {p2:6.1f}")
```
Twenty servers, a mean service of 1 unit of time, a hiccup of 14 units 1% of the time. Copies aren't cancelled. The numbers come from a simulation with one seed, and the decimals change with another.
:::

**At 10% load**, the copy cuts the p99 from 14.2 to 3.0. At 40%, it **raises** it from 16.0 to 22.6. The same code, in the same system, is medicine in the small hours and poison at peak time.

## Three theories of the copy, and the condition under which each holds

The theorists reached answers that look opposed. The difference lies in the hypotheses.

| Study | The hypothesis that decides | Conclusion |
|---|---|---|
| Shah, Lee and Ramchandran (2013) | Independent times across replicas; instant removal of the copy | With memoryless service, sending to all is optimal at any load; with a light tail and high load, the optimum is not to copy |
| Joshi, Soljanin and Wornell (2017) | Independent times; cost counted in machine time | The shape of the tail decides: if log-convex, copying cuts time and cost; if log-concave, it cuts time only at low load |
| Gardner (2017) | The size of the task is the same in every replica | A little copying helps; too much leads the system to instability |

In the first study, the same advantage disappears when removing the copy takes time and the load is high [@shah2013, p. 2]. In the second, log-convex means, in practical terms, that a call that has already taken long tends to take longer still, and so starting again on another machine pays off [@joshi2017, p. 5]. Joshi's thesis already carried the surprising claim: there are regimes in which the copy also reduces the load on the queues [@joshi2016].

Gardner attacks the hypothesis of the other two. With independent times, a huge task may become tiny by luck in some replica, which doesn't happen with real work [@gardner2017, p. 110]. When the size is the same in all of them, the mean time first falls and then explodes as copies increase. Poloczek and Ciucu reach a similar warning by another road: one more replica can stabilise an overloaded system, and another can bring it down again [@poloczek2016, p. 1].

Gardner's way out is a dispatch rule: poll a few replicas, copy only to those that are **idle** and, if none is, send once. She proves that this rule doesn't push the system into overload [@gardner2017, p. 111]. The rule of Primorac and colleagues, published four years later, follows the same principle with a central queue for each part of the data [@primorac2021, p. 380].

## Predicting the tail with two numbers

Measuring a service's p99.9998 takes millions of samples. An alternative route fits a curve to what is cheap to measure. For very busy servers, Nguyen and colleagues propose the form $F(x) = (1 - e^{-\mu x})^{\alpha}$, whose parameters come from the **mean** and the **variance** of the time of one task. For a fan-out of $N$ equal, independent parts, the screen inherits the same form, with $\alpha$ multiplied by $N$:

$$ x_p = -\frac{1}{\mu}\,\ln\!\left(1 - p^{1/(N\alpha)}\right) $$

In simulations at 90% load and with up to 1,000 parts, the error at the p99 stayed within 10% [@nguyen2016, p. 4]. At 80%, it reached 20% in the cases without tail cutting. The text presents itself as work in progress, and the theoretical justification is the heavy-traffic approximation, which only holds with a long queue.

Notice the tension with the section on Google's figures. The formula assumes that a smooth curve joins the middle to the tip. When the tail comes from rare hiccups, and not from the queue, the mean and variance can't see the tip. The prediction serves to plan capacity in a full system. It doesn't serve to promise a p99.9 in a system with room to spare.

# quebre
## The average of percentiles isn't a percentile of anything

The short part warns that the average of the p99s isn't the p99 of the screen. The mistake also appears far from screens, on the dashboard of a single service. Two replicas report their p99 every minute, and the dashboard shows their average.

::: experimento Two replicas, one dashboard
```python rodar
from random import Random

draw = Random(3)


def p99(values):
    return sorted(values)[int(0.99 * len(values))]


def measure(count, mean):
    return [draw.expovariate(1 / mean) for _ in range(count)]


fast, slow = measure(90000, 10), measure(10000, 100)
print(f"p99 of each replica: {p99(fast):.0f} ms and {p99(slow):.0f} ms")
print(f"average of the two p99s: {(p99(fast) + p99(slow)) / 2:.0f} ms")
print(f"average weighted by traffic: {0.9 * p99(fast) + 0.1 * p99(slow):.0f} ms")
print(f"p99 of all the requests together: {p99(fast + slow):.0f} ms")
```
Nine out of every ten requests go to the fast replica.
:::

**The plain average errs upwards and the weighted one errs far downwards.** No correction of the weights solves it, because two percentiles don't hold the information needed to find the third. You have to combine the **distributions**.

Storing every measurement is expensive. The way out is summaries that can be combined, called *sketches*. Masson, Rim and Lee show why the type of error in the summary matters. A summary with an error of half a point in **rank** may return, in place of the p99, any value between the p98.5 and the p99.5. In the 2 million response times they analyse, that runs from 2 to 20 seconds. DDSketch, which they propose, bounds the error relative to the **value**, and two summaries added together have the same guarantee as one [@masson2019, p. 2]. The authors work at a company that sells monitoring and use the method themselves, which is worth knowing when you read the comparisons. The guarantee is proved in the paper and doesn't depend on that.

The idea fits in a few lines. For each measurement, the experiment stores only the number of a bucket, and the buckets grow by a fixed ratio. Adding two summaries means adding counters. It is a reduced version, written for this lesson from the paper's description, without the memory limit of the original.

::: experimento Adding summaries instead of averaging
```python rodar
from collections import Counter
from math import ceil, log
from random import Random

alpha = 0.02
base = (1 + alpha) / (1 - alpha)


def summary(values):
    return Counter(ceil(log(v, base)) for v in values)


def quantile(counts, q):
    rank, seen = q * (sum(counts.values()) - 1), 0
    for bucket in sorted(counts):
        seen += counts[bucket]
        if seen > rank:
            return 2 * base**bucket / (base + 1)


def measure(draw, count, mean):
    return [draw.expovariate(1 / mean) for _ in range(count)]


draw = Random(3)
fast, slow = measure(draw, 90000, 10), measure(draw, 10000, 100)
together = summary(fast) + summary(slow)
exact = sorted(fast + slow)[int(0.99 * 99999)]
print(f"exact p99: {exact:.1f} ms")
print(f"p99 from the added summaries: {quantile(together, 0.99):.1f} ms")
print(f"stored: {len(together)} counters in place of 100000 measurements")
```
These are the same two replicas as in the previous experiment. The error allowed is 2% of the value.
:::

**The summary is off by 0.7%**, within the 2% promised. The weighted average of the p99s was off by 61%.

When you choose a metrics tool, the concrete question is: "when the dashboard combines ten machines or ten minutes, does it add histograms or average percentiles?".

## A meter that waits along with everyone doesn't see the queue

Many load tests work like this: send a request, wait for the response, send the next. When the server freezes, the meter freezes with it and stops sending the very requests that would have suffered.

::: experimento A two-second freeze, two meters
```python rodar
def p99(values):
    return sorted(values)[int(0.99 * len(values))]


def serve(arrivals):
    free, times = 0, []
    for arrival in arrivals:
        start = max(arrival, free)
        if 30000 <= start < 32000:
            start = 32000
        free = start + 1
        times.append(free - arrival)
    return times


def closed(total):
    free, times = 0, []
    while free < total:
        sent = free + 9
        start = 32000 if 30000 <= sent < 32000 else sent
        free = start + 1
        times.append(free - sent)
    return times


open_loop = serve(range(0, 60000, 10))
one_at_a_time = closed(60000)
for name, times in (("one at a time", one_at_a_time), ("fixed arrivals", open_loop)):
    slow = sum(t > 100 for t in times)
    print(f"{name}: {len(times)} measurements, {slow} above 100 ms, p99 = {p99(times)} ms")
```
The service takes 1 ms and freezes for 2 seconds in the middle of a minute. Both meters send about 100 requests a second while all is well.
:::

**The same server**, with the same freeze, has a p99 of 1 ms on one meter and 1,470 ms on the other. The first recorded **one** slow response. The second recorded 212.

Schroeder, Wierman and Harchol-Balter studied the difference between the two models in web servers, a database, an auction site and supercomputing. In a **closed** system, a new request is only born when another finishes. In an **open** one, requests arrive without looking back. At the same load, the mean time in the open model can exceed that of the closed one by ten times or more. Variation in task size weighs heavily in the open model and little in the closed one. They also note that many load generators don't say which model they use [@schroeder2006, p. 2]. Internet clients usually sit between the two.

The practical rule is to measure from the instant when the request **should** have gone out, not from when it did.

## Too few samples turn the p99.9 into a lottery

A test with 1,000 requests has a 37% chance of containing **none** of the requests slower than the true p99.9, because $0.999^{1000} = 0.368$. The number the report shows in that case is optimistic, and nobody notices.

| Measurements | How many we expect beyond the p99.9 | Typical variation |
|---|---|---|
| 1,000 | 1 | plus or minus 1 |
| 10,000 | 10 | plus or minus 3 |
| 100,000 | 100 | plus or minus 10 |

We can say more than "few samples are bad". Sort the $N$ measurements. The number of measurements below the true quantile $x_q$ follows a binomial with parameters $N$ and $q$, **whatever** the distribution of the times. Choose two positions that leave a 2.5% chance on each side, and the range between them covers $x_q$ in at least 95% of tests:

| Measurements | Quantile | 95% range, in sorted positions |
|---|---|---|
| 1,000 | p99 | from the 983rd to the 997th |
| 10,000 | p99 | from the 9,880th to the 9,920th |
| 10,000 | p99.9 | from the 9,983rd to the 9,997th |
| 1,000 | p99.9 | from the 997th to beyond the last |

To use it, read the two times in those positions and publish both. The last row is a warning: with 1,000 measurements there is **no** 95% upper limit for the p99.9. No formula creates the missing information. The calculation assumes independent measurements, and the reason why that is optimistic appears shortly.

Put this together with the table in the "Run" part. The p99 of the 40-call screen depends on the p99.975 of each service. To expect ten measurements beyond that point, you need 40 thousand per service, collected under similar conditions. A two-minute test before a release doesn't provide that.

Nor is one more measurement of a p99.9 an **independent** measurement. Hiccups come in bursts: two hundred slow requests from the same freeze count as a single event. Ten thousand samples from ten minutes say less about the tail than ten thousand spread over a week.

## The famous cure doesn't repeat under any condition

::: debate Does the hedged request work?
**Dean and Barroso (2013)** report a test at Google: reading a thousand keys on a hundred servers, with a copy after 10 ms, cut the p99.9 from 1,800 to 74 ms, with 2% more requests [@dean2013, p. 77].

**Primorac, Argyraki and Bugnion (2021)** simulated the same policy with a delay the authors tuned with care. It came out ahead between about 10% and 45% utilisation, and the system collapsed near 60%. Above that utilisation, not even an ideal policy that could guess the future would beat, by a relevant margin, good load balancing with no copies [@primorac2021, p. 378].

**Fireman (2021)**, in a thesis defended at the Federal University of Campina Grande, in Brazil, simulated the effect of garbage collection. When it hit 0.18% of requests, hedging removed the problem. When it hit 1.8%, hedging didn't prevent the deterioration, of 2.33 times, while the proposed technique, which takes the replica out of the queue during collection, did [@fireman2021, p. 59].
:::

**All three results may be true at once**, because three conditions change. **Utilisation**: Dean and Barroso don't state it for that test. The **rarity** of the hiccup: the copy assumes that the second replica is well. **Cancellation**: Dean and Barroso cancel the leftover copy, and Fireman decided not to, judging that it is rarely viable with the tools he examined [@fireman2021, p. 55]. In Primorac's simulations, cost-free cancellation hardly helped [@primorac2021, p. 382]. In other words, there is disagreement even about which of the details matters.

Each study has its limit. The first is a company's account, without a description that allows it to be repeated. The second uses 5 parts with 2 replicas in the real test, and the larger scale is simulated. The third compares the techniques in simulation, with parameters measured in a single service.

A different answer to the same problem is to choose the **first** replica better. C3, evaluated with the Cassandra database, ranks replicas by the feedback it receives from them and controls the sending rate. The authors report up to a 3-times improvement at the p99.9 [@suresh2015, p. 513], and warn that copying requests on top of a poor choice of replica spends capacity for little gain.

## The copy can sustain its own outage

Hedging reacts to slowness by sending more work. If the slowness **comes from** too much work, a loop forms. Bronson and colleagues describe this family of outages, called metastable: a passing trigger pushes the system, and an effect the system itself produces keeps it down after the trigger has gone. Their example is the retry [@bronson2021, p. 2]. Hedging has the same ingredient, the amplification of work. The lesson on cascading failure deals with the subject.

So a responsible hedge has a **budget**: for example, at most 5% extra calls over the total, counted in a short window. When the budget runs out, it switches itself off. A fixed delay doesn't do that. If everything gets slow, every request goes past the delay, and extra calls leap from 5% to 100%.

::: experimento One short jolt, three budgets
```python rodar
from heapq import heappop, heappush
from random import Random


def simulate(budget, requests=30000, servers=20, load=0.6):
    draw = Random(9)
    free, times = [0.0] * servers, [0.0] * requests
    events, copies, credit = [], 0, 0.0
    now = 0.0
    for i in range(requests):
        now += draw.expovariate(load * servers)
        heappush(events, (now, 0, i, now))
    while events:
        instant, copy, i, arrival = heappop(events)
        if copy:
            if credit < 1:
                continue
            credit -= 1
            copies += 1
        else:
            credit = min(credit + budget, 20)
        s = draw.randrange(servers)
        slowdown = 4 if 10000 <= i < 11000 else 1
        free[s] = max(instant, free[s]) + slowdown * draw.expovariate(1)
        time = free[s] - arrival
        times[i] = min(times[i], time) if copy else time
        if not copy and time > 8:
            heappush(events, (arrival + 8, 1, i, arrival))
    before, after = sorted(times[5000:10000]), sorted(times[20000:])
    return copies / requests, before[4950], after[9900]


print("budget     copies   p99 before   p99 long after")
for name, budget in (("none", 0), ("5%", 0.05), ("no limit", 1)):
    copies, before, after = simulate(budget)
    print(f"{name:<10} {copies:6.1%} {before:10.1f} {after:12.1f}")
```
Twenty servers at 60% utilisation. Between requests 10,000 and 11,000 the service becomes 4 times slower and then returns to normal. The copy goes out after 8 units of time and isn't cancelled. The last column measures requests 20,000 to 30,000, long after the return.
:::

**Before the jolt**, copying without a limit looked excellent: a p99 of 10.9 against 11.7 with no copies. After it, the p99 stays at 632.7, although the service has been back to normal for thousands of requests. The queue makes requests slow, slowness generates copies, and the copies keep the queue alive. With a 5% budget, the system recovers. **A test run on a calm day approves both versions.**

Internet standards carry this caution in writing. The algorithm browsers use to try connections over more than one address, in RFC 8305, is a hedged request: it recommends waiting 250 ms before the second attempt. And it **forbids** waiting less than 10 ms, to avoid congestion collapse [@rfc8305, section 5].

As for repeating without harm, RFC 9110 defines an idempotent method as one where several identical requests have the same intended effect as one. PUT, DELETE and the safe methods are; POST isn't on the list [@rfc9110, section 9.2.2]. The definition speaks of the intent on the server. A GET that triggers a heavy report is safe for the data and expensive for the machine.

## What the 63% doesn't claim

::: limite Validity of the independence formula
The formula $1-(1-p)^n$ requires the calls to be simultaneous, mandatory, identically distributed and independent. In the systems studied, each requirement fails to some degree. Treat the result as a **ceiling under a common cause**, and never as a prediction. Measure the screen.
:::

**If the measured value sits far below the ceiling**, there is a shared cause to look for. If it sits above, suspect maintenance in rotation, calls that weren't in the sum or slowness in the screen itself.

# agora
## Five exercises, from direct calculation to a qualifying question

::: exercicio The sum forwards and backwards
A page makes 25 mandatory calls in parallel, independent, each within the deadline 99.5% of the time. (a) What share of pages misses the deadline? (b) What share would each service have to meet for 99% of pages to be on time?
:::

::: solucao
(a) $1 - 0.995^{25} = 11.8\%$. The multiplication in your head gives $25 \times 0.5\% = 12.5\%$, a nearby ceiling.

(b) $0.99^{1/25} = 99.96\%$. Each service would have to go from 1 failure in 200 to 1 in about 2,500.
:::

::: exercicio Mandatory and optional
A screen has 3 mandatory calls, each ready within 200 ms 99.9% of the time, and 20 optional ones, ready within 200 ms 98% of the time. The screen appears at 200 ms with whatever has arrived, as long as the mandatory ones are there. (a) What share of the time does it appear on time? (b) What share of the time does it appear on time and **complete**? (c) What would you show the business?
:::

::: solucao
(a) The optional ones don't hold the screen back: $0.999^3 = 99.70\%$.

(b) All of them have to arrive: $0.999^3 \times 0.98^{20} = 0.9970 \times 0.6676 = 66.6\%$.

(c) Both numbers. A third of the screens go out with some empty space. The time target was met by moving the problem to completeness, and that trade is a business decision. The second number needs a target and a dashboard of its own. Without them, an optional call that stays broken for weeks doesn't show up anywhere.
:::

::: exercicio Finding the common cause from two numbers
Banco Alameda measures 1% slowness in each of 40 services and 12% on the screens that wait for all 40. (a) How many independent calls would give 12%? (b) In the two-cause model of the "Lines" part, what chance does the common cause have? (c) If the common cause hits the replicas too, how far could hedging bring the 12% down?
:::

::: solucao
(a) Solve $1 - 0.99^{m} = 0.12$: $m = \ln 0.88 / \ln 0.99 = 12.7$. The 40 calls behave like 13.

(b) Let $c$ be the chance of the common cause and $r = (0.01 - c)/(1-c)$ each call's own chance. Solve $1 - (1-c)(1-r)^{40} = 0.12$. The numerical solution is $c \approx 0.70\%$ and $r \approx 0.30\%$. About 70% of the slowness each dashboard shows comes from something shared.

(c) With hedging, the individual part becomes $r^2$: $1 - (1-c)(1-r^2)^{40} \approx 0.74\%$. Almost everything left is the common cause. Tackling the shared cause first, with no hedging at all, would take the screen to $1 - (1-r)^{40} \approx 11.4\%$. The two measures have very different effects here: the common cause weighs little on the screen, because it spoils few requests at a time, and weighs a lot on each service's dashboard.

The model has two causes because we chose it so. Two measured numbers don't prove it is the right one. To test it, split the screens by minute and see whether the slow calls cluster.
:::

::: exercicio A time budget without assuming independence
A chain has two steps in series with times $A$ and $B$. Let $a$ and $b$ be the p99.5 of each. Prove that the p99 of the sum is at most $a + b$, whatever the dependence between the steps. Generalise to $k$ steps.
:::

::: solucao
If $A + B > a + b$, then $A > a$ or $B > b$, because they can't both be below at the same time. By the sum of the chances, $\Pr[A + B > a + b] \le \Pr[A > a] + \Pr[B > b] \le 0.005 + 0.005 = 0.01$. So $\Pr[A+B \le a+b] \ge 0.99$, and the smallest time that covers 99% is at most $a+b$.

For $k$ steps, share out the tolerance: $\varepsilon_1 + \dots + \varepsilon_k = 0.01$. The sum of the $1-\varepsilon_i$ quantiles bounds the p99 of the chain. The argument used no independence at any step. Compare it with the experiment in the "Run" part: with a hiccup 0.9% of the time, the p99.5 of each step is already 500 ms, and the limit of 1,000 ms is true, though loose next to the 510.

The same idea serves the fan-out: if each call $i$ meets the deadline with tolerance $\varepsilon_i$, the screen meets it with a tolerance of at most $\sum \varepsilon_i$. It is a safe way to divide a target between teams without arguing about correlation.
:::

::: exercicio When the work is the same in both replicas
Let $S_i = P + J_i$ be the time in replica $i$, with $P$ common to both replicas and $J_1, J_2$ independent of each other and of $P$, with tail $\bar G$. A request goes to both replicas at the same time, with no queue. (a) Write $\Pr[\min(S_1,S_2) > t]$. (b) Show that it is never smaller than $\Pr[S_1 > t]^2$. (c) Suppose $J$ is 0 or $h$, with chance $\epsilon$ of being $h$. For which values of $t$ does the copy hardly help? (d) What does this say about measuring before copying?
:::

::: solucao
(a) Given $P$, the replicas are independent. So $\Pr[\min > t] = E\left[\bar G(t - P)^2\right]$, with $\bar G(u) = 1$ for $u < 0$.

(b) By Jensen's inequality with the square, $E[\bar G(t-P)^2] \ge \left(E[\bar G(t-P)]\right)^2 = \Pr[S_1>t]^2$. Equality requires $\bar G(t-P)$ not to vary with $P$. Treating the replicas as independent, therefore, **promises too much**.

(c) $\bar G(t-P)$ is 1 if $P > t$, $\epsilon$ if $t-h < P \le t$ and 0 if $P \le t-h$. So, with two copies, the tail is $\Pr[P>t] + \epsilon^2 \Pr[t-h < P \le t]$, and with one it is $\Pr[P>t] + \epsilon \Pr[t-h<P\le t]$. The copy only reduces the second term. It hardly helps when $\Pr[P > t]$ dominates, that is, when the requests above $t$ are laborious by nature.

(d) Repeat the same slow requests, off peak, several times. Primorac and colleagues did this with 10,000 queries, a thousand times each, and used the smallest time as an estimate of $P$ [@primorac2021, p. 382]. If the slow requests stay slow, the cure is in the query, the index or the size of the response. If they become fast, there is a hiccup to mask.
:::

## A research plan that fits in two weeks

**Question.** In your system, how much of the slowness of calls is shared?

**Data.** Traces of a screen or routine with at least 10 parallel calls, over a week. For each call, store the instant when it was due to go out, the duration, the service and the machine. Don't store content or anything that identifies people.

**Method.** First, fix a slowness limit before looking at the results. Calculate each service's slow share and the independent sum with different shares, $1 - \prod (1-p_i)$. Compare it with the measured share of slow screens. Then shuffle: for each service, swap durations at random between screens of the **same hour** and recalculate the share a thousand times. The shuffle preserves the load of the hour and breaks the link inside each screen. If the measured value falls outside the shuffled range, there is dependence inside the screen that the hour doesn't explain.

**Threats.** Traces are usually sampled, and some policies prefer to keep the slow ones. Cancelled calls vanish from the data. Clocks on different machines disagree, so use durations measured by the caller. One week may not contain the end of the month.

**Deliverable.** A figure with the measured value and the shuffled range by hour, and a recommendation: tackle the common cause, cut the waits or test hedging.

# lembrar
## The order of the measures follows the strength of the evidence

With the sums and the studies side by side, the interview answer gains a justification. The order is this lesson's reading.

1. **Wait for less.** Make optional whatever can be missing. The effect is arithmetic and depends on neither replicas nor spare capacity.
2. **Find the origin.** Repeat the slow requests and look for a common cause. The study by Li and colleagues shows that configuration can account for most of the tail [@li2014].
3. **Take the hiccup out of the way.** Synchronise background tasks, or take the replica out of the queue while it does maintenance, as Fireman proposes [@fireman2021].
4. **Choose the replica better.** It avoids extra work.
5. **Copy with a budget.** Only for an operation that can repeat, with spare capacity and an automatic switch-off.

```svg alt="Decision flow in three questions: can the response be missing, leads to making it optional; does the same request stay slow when repeated, leads to repairing the query; do the replicas get slow together, leads to treating the common cause; if no answer is yes, use hedging with a budget" legenda="Read from top to bottom. Each yes leads to a cure that tackles the origin. Hedging is for those who answered no to all three questions."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><g fill="#17202c" stroke="#6aaeff" stroke-width="2"><rect x="14" y="16" width="190" height="52" rx="9"/><rect x="14" y="96" width="190" height="52" rx="9"/><rect x="14" y="176" width="190" height="52" rx="9"/></g><g fill="#12261f" stroke="#34d399" stroke-width="2"><rect x="262" y="16" width="126" height="52" rx="9"/><rect x="262" y="96" width="126" height="52" rx="9"/><rect x="262" y="176" width="126" height="52" rx="9"/></g><rect x="14" y="258" width="374" height="52" rx="9" fill="#2a2410" stroke="#facc15" stroke-width="2"/><g fill="none" stroke="#a9b7c6" stroke-width="2.5"><path d="M204 42H252M204 122H252M204 202H252M109 68V88M109 148V168M109 228V250"/></g><g fill="#a9b7c6"><path d="M262 42l-11-6v12zM262 122l-11-6v12zM262 202l-11-6v12zM109 96l-6-11h12zM109 176l-6-11h12zM109 258l-6-11h12z"/></g><g font-size="16" fill="#e6edf3" text-anchor="middle"><text x="109" y="38">Can the response</text><text x="109" y="58">be missing?</text><text x="109" y="118">Repeated, does it</text><text x="109" y="138">stay slow?</text><text x="109" y="198">Do replicas get</text><text x="109" y="218">slow together?</text><text x="325" y="38">Make it</text><text x="325" y="58">optional</text><text x="325" y="118">Repair</text><text x="325" y="138">the query</text><text x="325" y="198">Treat the</text><text x="325" y="218">shared cause</text></g><g font-size="15" fill="#34d399" text-anchor="middle"><text x="231" y="34">yes</text><text x="231" y="114">yes</text><text x="231" y="194">yes</text></g><g font-size="15" fill="#facc15"><text x="118" y="87">no</text><text x="118" y="167">no</text><text x="118" y="247">no</text></g><text x="201" y="290" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">Hedge, with a budget of calls</text></svg>
```

## What is still being discussed

::: aberto Copying without a central queue and at high load
Above about 60% utilisation, Primorac and colleagues see no relevant gain in any copying policy, in the scenario they simulated. They leave to future work the combination of cancellation with hiccup prediction, because cancelling the wrong copy is expensive [@primorac2021, p. 381 and 384].
**How to investigate.** Question: does predicting the hiccup from operating system signals move the point where copying stops paying? Method: repeat the simulation with a predictor of varying accuracy and, after that, a test on real machines. Threat: the simulated hiccup has a single duration, and the real one doesn't. It would change the conclusion: a gain above 20% at the p99 with 70% utilisation.
:::

::: aberto Finding in the code the cause of a one-in-a-thousand event
An ordinary profiler looks for what takes the most time overall, and the path that appears in only one request in a thousand stays invisible. PonyTail records the paths of each request and compares the slow ones with the rest. The price is a mean service time between 9% and 24% higher, which the authors themselves consider too much for continuous use across a whole data centre [@wodislawski2026, p. 2].
**How to investigate.** Question: how much of the recording can be switched on only when a request is already late, without losing the cause? Method: compare the full diagnosis with the partial one in the same services. Threat: five services from a test suite don't represent yours. Inho Cho's thesis, at MIT, deals with the same search through a tool that points out, at low overhead, the functions that cause the tail [@cho2023].
:::

::: aberto Which fan-outs really exist?
Many techniques are evaluated on small test systems. Huye and colleagues show that Meta's real requests vary in the number of children, in the set of children and in concurrency, even when they start from the same point, and argue that test beds should include that variation [@huye2023, p. 12].
**How to investigate.** Question: does the ranking of the techniques change when the fan-out is no longer fixed? Method: generate requests with the measured width distribution and repeat the comparison. Data: distributions published by more than one company. Threat: the study covers one company and three families of requests, with incomplete traces.
:::

## The tail is also a choice about cost

There is one cure that almost always works: leave the machines idle. With low utilisation, the queue vanishes and the copy becomes cheap. Amy Ousterhout's thesis, at MIT, names the conflict: applications ask for latency in the order of microseconds, whoever runs the data centre asks for high use of the machines, and the systems of the day didn't deliver both together. The system she presents redistributes cores between applications every few microseconds to reduce that trade-off [@ousterhout2019].

For whoever decides the architecture, the final question isn't technical. How much is the difference between the p99 and the p99.9 of this screen worth, in money and in trust? The Dynamo team answered with a cost-benefit analysis and stopped at the p99.9 [@decandia2007, p. 207]. Your answer may stop earlier. What doesn't stand up is promising the p99 of the screen without having counted the calls.

