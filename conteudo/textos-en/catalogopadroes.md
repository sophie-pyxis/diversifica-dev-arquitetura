# ideia
## Each protection is a function that wraps another
The short part says that order changes the result. You can say that with precision and draw consequences from it.

::: definicao Layer of protection
An operation $f$ is something you call that, after some time, returns an outcome: success, transient failure, permanent failure or refusal. A layer $L$ takes an operation and returns another, $L(f)$, with the same shape. A stack is the composition $L_1(L_2(\dots L_k(f)))$, in which $L_1$ is the outermost.
:::

Because every layer returns something of the same shape, any order **compiles and runs**. No tool complains about a badly built stack. And composition is not commutative: in general $L_1(L_2(f))$ and $L_2(L_1(f))$ are different operations. A mistake in the order is silent by construction.

To predict the effect of a swap, ask three things of each layer. What does it count? How long does it remember? Which outcome does it turn into another?

| Layer | What it counts | How long memory lasts | What it transforms |
|---|---|---|---|
| Limit on simultaneous calls | who is inside now | while the operation lasts | excess into refusal |
| Total deadline | time since the start | one request | delay into failure |
| Retry | failures of this request | one request | failure into another chance |
| Circuit breaker | recent failures | many requests | call into refusal |
| Time per call | time of this call | one call | delay into failure |

The second column holds the secret of this lesson. What a layer counts is whatever passes through it, and **what passes through it depends on who is inside**. A breaker's number 4 has no meaning on its own. It means four calls if the breaker is inside the retry, and four requests if it is outside.

## The libraries disagree with one another, and each has a reason
You might expect the right order to have been settled. Compare what four projects ship with, from the outside in:

| Project | Order | Consequence |
|---|---|---|
| .NET, standard handler | limit, total deadline, retry, breaker, time per attempt [@net2026] | the slot stays taken during the pauses |
| Resilience4j, by annotations | retry, breaker, rate limit, time limit, limit on simultaneous calls [@resilience4j2026] | no total deadline in the stack; the slot is taken only during the call |
| gRPC | call deadline, retry, with a brake per server [@grpc2026] | the brake limits retries, and not calls |
| Envoy | route timeout, retry, time per try [@envoytempo2026] | once the route timeout has passed, there is no further attempt |

Three of the four bring a time that covers all the attempts. In Resilience4j's annotation stack, you need to add it. .NET and Resilience4j also disagree about where the limit on simultaneous calls goes. The documentation for Polly, the library .NET uses underneath, treats both orders of timeout and retry as legitimate designs with different effects, and publishes a diagram for each [@polly2026]. That is this lesson's stance: the order is a decision, with a reasonable default to start from.

## One name, two things
"Circuit breaker" does not mean the same everywhere. In the pattern Microsoft describes, it is a machine with three states that counts failures and, past a limit, refuses for a while [@azure2026]. In Envoy, the feature with that name is a set of **limits**: maximum connections, pending requests, active requests and concurrent retries [@envoylimite2026]. That resembles the bulkhead from the circuit breaker lesson. There is no count of failures and no open state with a timer.

The confusion has a practical effect when you read research. When Saleh Sedghpour and colleagues measure the "circuit breaker" in a service mesh, they vary the maximum queue length, 1, 20 or 1,024 [@saleh2022, section 4.1.3]. The result holds for queue limits. It says nothing about the breaker that counts failures. Before combining patterns, write down what each name does in the product you use.

# imagine
## Where the clothes explain and where they get in the way
The scene is right that the same three garments, in another order, leave you cold. It is right about the question too: what is this layer covering?

It misleads on two points. Clothes do not remember yesterday, and the breaker does: it protects the next request with what it learnt from the previous ones. And an extra coat only adds weight. An extra layer of retries multiplies the calls that reach the other side, and it may be the very cause of the storm.

# preveja
## How many attempts fit in the deadline
The program showed two attempts where the configuration said three. The general sum helps you avoid the surprise.

::: teorema Attempts that fit
With total deadline $D$, time per call $T$ and a fixed pause $P$ between attempts, if you only start an attempt that fits whole, their number against a stuck dependency is at most

$$ k = \left\lfloor \frac{D + P}{T + P} \right\rfloor $$
:::

::: demonstracao
With $k$ attempts there are $k$ waits of length $T$ and $k - 1$ pauses. They fit when $kT + (k-1)P \le D$. Add $P$ to both sides, and $k(T + P) \le D + P$. The largest integer that satisfies this is the one in the statement.
:::

In the lesson, $(1000 + 100)/(300 + 100) = 2.75$, and therefore 2. The "3" in the configuration is never reached when the dependency hangs. It only applies when failures are fast.

The same happens with an industry default. The .NET handler comes with 30 seconds in total, 10 per attempt, three retries and an exponential pause starting at 2 seconds [@net2026]. On paper that is four possible calls. Without the random part of the pause, which the product turns on by default, the schedule against a stuck service is this:

```python rodar
def fit(deadline, call, pauses):
    now, rows = 0, []
    for n, pause in enumerate([0, *pauses], 1):
        start = now + pause
        if start >= deadline:
            rows.append((n, start, None))
            break
        now = min(start + call, deadline)
        rows.append((n, start, now - start))
    return rows


for n, start, length in fit(30, 10, [2, 4, 8]):
    if length is None:
        print(f"attempt {n}: would start at {start} s, after the deadline")
    else:
        print(f"attempt {n}: starts at {start} s and has {length} s")
```

```svg alt="A line from 0 to 30 seconds with three attempts: from 0 to 10, from 12 to 22 and from 26 to 30, the last one cut short; the fourth would start at 38" legenda="Schedule of the .NET default values against a stuck service, without the random part of the pauses. The third attempt has 4 of its 10 seconds. The fourth falls outside."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="20" y="26" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">total deadline: 30 s</text><path d="M20 40H380" fill="none" stroke="#34d399" stroke-width="4"/><rect x="20" y="66" width="120" height="46" rx="5" fill="#6aaeff"/><text x="80" y="95" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="164" y="66" width="120" height="46" rx="5" fill="#6aaeff"/><text x="224" y="95" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">2</text><rect x="332" y="66" width="48" height="46" rx="5" fill="#facc15"/><text x="356" y="95" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">3</text><path d="M140 89H164" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><text x="152" y="60" font-size="15" fill="#a9b7c6" text-anchor="middle">2 s</text><path d="M284 89H332" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><text x="308" y="60" font-size="15" fill="#a9b7c6" text-anchor="middle">4 s</text><path d="M380 32V130" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><path d="M20 136H392" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" begin="-0s" repeatCount="indefinite" path="M20 136H380"/></circle><text x="20" y="158" font-size="15" fill="#a9b7c6" text-anchor="middle">0 s</text><text x="140" y="158" font-size="15" fill="#a9b7c6" text-anchor="middle">10 s</text><text x="260" y="158" font-size="15" fill="#a9b7c6" text-anchor="middle">20 s</text><text x="380" y="158" font-size="15" fill="#a9b7c6" text-anchor="middle">30 s</text><text x="200" y="188" font-size="15" fill="#facc15" text-anchor="middle">the 3rd loses 6 of its 10 seconds</text><text x="200" y="212" font-size="15" fill="#fb8b8b" text-anchor="middle">the 4th would start at 38 s: it never runs</text></svg>
```

The fourth attempt does not exist in this scenario, and the third has less than half its time. That is no defect in the product: the total deadline is doing its job. The defect belongs to whoever reads "3 retries" and promises them to the business.

## The mistake of multiplying probabilities
Another common prediction: "each call fails 1% of the time, so three attempts fail one time in a million". The sum $0.01^3$ assumes that failures are independent.

Imagine two causes for the same 1%. In the first, each call fails by chance. Three attempts bring failure down to 0.0001%. In the second, the service is down 1% of the time. All three attempts fall in the same window, and failure stays at 1%. The dashboard shows the same number in both cases. Retries cure the first and, in the second, triple the load on something that is already down.

Amazon's documentation draws the same distinction in other words: retrying is a selfish act by the client, which spends more of the server to raise its own chance. It works when failures are rare or passing, and makes everything worse when the cause is overload [@aws2019]. Measure the dependence between failures before choosing the number: of the calls that failed, what fraction of immediate retries failed too? If it is close to 1%, retry. If it is close to 100%, the breaker is the one that does the work.

# rodar
## The 24 orders, one by one
Four layers can be stacked in 24 ways. Instead of arguing, you can test them all. The program below uses a pretend clock, in which waiting is adding. It puts each order through two dependencies: a **stuck** one, which never answers in time, and a **flickering** one, which answers in 50 milliseconds and fails 30% of the time. There are 60 requests in each case, one per second. Unlike the short example, here an attempt that does not fit starts and gets cut off, and the breaker lets one test through every 5 seconds.

```python rodar
from itertools import permutations
from random import Random


class CutOff(Exception):
    pass


class World:
    def __init__(self, dependency):
        self.now, self.limits, self.calls = 0, [], 0
        self.dependency, self.draw = dependency, Random(14)

    def spend(self, duration):
        end = self.now + duration
        cut = min(self.limits, default=end)
        self.now = min(end, cut)
        if cut < end:
            raise CutOff(cut)

    def call(self):
        self.calls += 1
        delay, result = self.dependency(self.draw)
        self.spend(delay)
        return result


def deadline(world, inner, duration):
    def layer():
        limit = world.now + duration
        world.limits.append(limit)
        try:
            return inner()
        except CutOff as cut:
            if cut.args[0] != limit:
                raise
            return "failure"
        finally:
            world.limits.remove(limit)

    return layer


def retry(world, inner):
    def layer():
        for n in range(3):
            if n:
                world.spend(100)
            result = inner()
            if result != "failure":
                break
        return result

    return layer


def breaker(world, inner):
    state = {"in_a_row": 0, "open_until": -1}

    def layer():
        if world.now < state["open_until"]:
            return "refused"
        try:
            result = inner()
        except CutOff:
            result = None
            raise
        finally:
            if result == "ok":
                state["in_a_row"] = 0
            else:
                state["in_a_row"] += 1
                if state["in_a_row"] >= 4:
                    state["open_until"] = world.now + 5000
        return result

    return layer


LAYERS = {
    "total": lambda m, d: deadline(m, d, 1000),
    "retry": retry,
    "breaker": breaker,
    "attempt": lambda m, d: deadline(m, d, 300),
}


def measure(order, dependency):
    world = World(dependency)
    stack = world.call
    for name in reversed(order):
        stack = LAYERS[name](world, stack)
    good = wait = 0
    for request in range(60):
        world.now = start = max(world.now, request * 1000)
        good += stack() == "ok"
        wait = max(wait, world.now - start)
    return world.calls, good, wait


def stuck(draw):
    return 30_000, "ok"


def flickering(draw):
    return 50, "failure" if draw.random() < 0.3 else "ok"


def compare():
    groups = {}
    for order in permutations(LAYERS):
        groups.setdefault((measure(order, stuck), measure(order, flickering)), []).append(order)
    print(len(groups), "behaviours in 24 orders")
    for (down, blink), orders in sorted(
        groups.items(), key=lambda g: (g[0][0][2], -g[0][1][1], g[0])
    ):
        print(
            f"stuck: {down[0]:>3} calls, waits {down[2]:>5} | flickering: {blink[1]:>2} good of 60 | {len(orders)} orders"
        )
        print("   ", " > ".join(orders[0]))


compare()
```

Twenty-four orders give five behaviours. What separates one from another is three questions of "who is outside whom":

1. **Is the time per call inside the retry?** If not, it becomes a 300-millisecond limit for the whole set. The wait falls, and so do the good requests, from 59 to 54 in 60: there is no time left to retry. That covers 12 orders, half of the total.
2. **Is the total deadline outside the retry?** If not, the person waits 1,100 and not 1,000. The difference is small with these numbers and grows with more attempts.
3. **Is the breaker inside the retry?** If not, the stuck dependency receives 39 calls instead of 13, three times as many.

Only two orders answer "yes" to all three. One of them is the lesson's. The other swaps the breaker and the time per call, with the same result in this trial. Further on there is a reason to prefer the time limit on the inside.

The trial has clear limits. There are no simultaneous requests, the dependency does not get worse under load, and there is a single random draw. It serves to compare orders, and not to predict your system.

## Who limits what: two sums about waiting
::: teorema Longest wait
Take an operation that may hang, with $n$ attempts, time per call $T$ inside them and pauses that add up to $B$. With no total deadline, the wait reaches $nT + B$. With a total deadline $D$ outside the retry, the wait is at most $D$. With the same $D$ inside the retry and outside the call, the wait can reach $n \min(D, T) + B$.
:::

::: demonstracao
Against a stuck dependency, each attempt lasts exactly the shortest limit that covers it. With only $T$ inside, there are $n$ portions of $T$ plus the pauses. A limit on the outside cuts the sum at $D$, whichever portion is in progress. A limit on the inside starts again at each attempt: it cuts each portion at $\min(D, T)$, does not see the pauses and does not see the other portions.
:::

The theorem explains why the two limits are not redundant. The outer one is a promise to whoever is waiting. The inner one frees a stuck call and gives the other layers something to work with: without it, the retry has nothing to repeat and the breaker has nothing to count.

## When cutting off and retrying really helps
The time per call is also a bet: the next attempt will be faster than the rest of this one. When is the bet worth it?

::: teorema Cutting off does not help when there is no memory
If response time follows the exponential distribution with mean $m$ and attempts are independent, cutting off at $T$ and starting again has the same mean $m$, for any $T$.
:::

::: demonstracao
Let $\lambda = 1/m$ and let $q = 1 - e^{-\lambda T}$ be the chance of an answer before $T$. Each attempt uses on average $E[\min(X, T)] = q/\lambda$, and the average number of attempts is $1/q$. The average total time is the product, $1/\lambda = m$.
:::

Now change the distribution. Say that 95% of answers take 50 milliseconds and 5% get stuck for 5 seconds, with invented numbers. The mean without a cut-off is 297.5. Cutting off at 100, each attempt uses on average $0.95 \times 50 + 0.05 \times 100 = 52.5$, and you need $1/0.95$ of them: 55.3 milliseconds. The cut-off pays because whatever has already taken long tends to take much longer.

Van Moorsel and Wolter study this problem in general, precisely for tasks in which the time remaining does not always shrink with the time already spent, and derive methods for finding the best moment to restart, assuming independent attempts [@moorsel2006]. That assumption is the weak point in our case. If the slowness comes from a queue, the new attempt joins the back of the same queue.

In practice, Amazon starts from the measured latency of the service being called: it chooses an acceptable rate of unfair cut-offs, such as 0.1%, and uses the matching percentile, in that case the 99.9th. The text warns where this fails: clients far away on the internet, and services whose high percentile sits almost on top of the median, where any small worsening becomes a wave of cut-offs [@aws2019].

## How much the load grows
With probability $p$ of failure per call, independent, and up to $n$ attempts, the average number of calls per request is

$$ A = 1 + p + p^2 + \dots + p^{n-1} = \frac{1 - p^n}{1 - p} $$

With small $p$, $A$ barely exceeds 1. When everything fails, $A = n$. The amplification appears **at the worst moment**, and vanishes from the dashboard on good days.

Across layers, the factors multiply. Google's reliability book works the sum for three layers with four attempts, 64 calls for one person's action [@srecascata2016]; Amazon's works it for five layers with three, 243 [@aws2019]. The cascade lesson shows what that causes. What matters here is the remedy that composes well.

::: teorema Retry budget
If each layer guarantees that its retries do not exceed a fraction $r$ of the requests it receives, the amplification across $k$ layers is at most $(1 + r)^k$, however bad the failure.
:::

::: demonstracao
A layer that receives $x$ requests issues at most $x + rx = (1 + r)x$ calls. The next one receives that as input. By induction, after $k$ layers there are at most $(1 + r)^k x$.
:::

With $r = 10\%$, three layers give at most 1.33, against 27 with three fixed attempts in each. Google uses both limits together: up to three attempts per request, and retries below 10% per client. The first protects against a stubborn request; the second, against general failure, and it cuts the growth from almost 3 times to 1.1 [@srecarga2016].

# linhas
## From the outside, the breaker sees another dependency
Line 6 asks the breaker inside the loop. It is worth working out what would change if it moved outside, with a breaker that opens on a failure **rate**, like those in libraries.

::: teorema Apparent threshold
Suppose independent failures with probability $p$ per call and up to $n$ attempts. A breaker inside the retry observes the rate $p$. A breaker outside observes $p^n$. With threshold $\theta$, the inner one tends to open when $p \ge \theta$, and the outer one only when $p \ge \theta^{1/n}$.
:::

::: demonstracao
On the inside, each call is an observation, and the rate is $p$. On the outside, the observation is the outcome of the request, which fails only if all $n$ attempts fail, with probability $p^n$. The condition $p^n \ge \theta$ is equivalent to $p \ge \theta^{1/n}$.
:::

```python rodar
def inside(p, attempts):
    return p


def outside(p, attempts):
    return p**attempts


print("failure per call  seen inside  seen outside")
for p in (0.05, 0.2, 0.5, 0.8, 0.95):
    print(f"{p:>16.0%}  {inside(p, 3):>12.1%}  {outside(p, 3):>12.1%}")
for threshold in (0.1, 0.5):
    print(
        f"threshold {threshold:.0%}: inside opens at {threshold:.0%}, outside opens at {threshold ** (1 / 3):.1%}"
    )
```

```svg alt="Graph of the failure rate the breaker sees: inside it is a straight line; outside it is a curve that stays near zero until halfway. The 50% line crosses the straight line at 50% and the curve at 79%" legenda="Bottom axis: real failure rate per call. Side axis: failure rate the breaker sees. The 50% threshold is the same; the point at which it is reached moves from 50% to 79%."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M60 20V215H380" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M60 120.0H375" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><path d="M60 215L370 25" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M60 215.0 L70 215.0 L81 214.9 L91 214.8 L101 214.5 L112 214.1 L122 213.5 L132 212.6 L143 211.4 L153 209.9 L163 208.0 L174 205.6 L184 202.8 L194 199.5 L205 195.7 L215 191.2 L225 186.2 L236 180.4 L246 174.0 L256 166.7 L267 158.7 L277 149.8 L287 140.1 L298 129.4 L308 117.7 L318 105.0 L329 91.3 L339 76.5 L349 60.5 L360 43.4 L370 25.0" fill="none" stroke="#f472b6" stroke-width="3"/><path d="M215.0 120.0V215" fill="none" stroke="#6aaeff" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M306 120.0V215" fill="none" stroke="#f472b6" stroke-width="1.5" stroke-dasharray="4 4"/><circle cx="215.0" cy="120.0" r="6" fill="#6aaeff"/><circle cx="306" cy="120.0" r="6" fill="#f472b6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="-0s" repeatCount="indefinite" path="M60 215.0 L70 215.0 L81 214.9 L91 214.8 L101 214.5 L112 214.1 L122 213.5 L132 212.6 L143 211.4 L153 209.9 L163 208.0 L174 205.6 L184 202.8 L194 199.5 L205 195.7 L215 191.2 L225 186.2 L236 180.4 L246 174.0 L256 166.7 L267 158.7 L277 149.8 L287 140.1 L298 129.4 L308 117.7 L318 105.0 L329 91.3 L339 76.5 L349 60.5 L360 43.4 L370 25.0"/></circle><text x="66" y="112" font-size="15" fill="#facc15" text-anchor="start">threshold 50%</text><text x="238" y="62" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">inside</text><text x="346" y="190" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">outside</text><text x="215" y="235" font-size="15" fill="#6aaeff" text-anchor="middle">50%</text><text x="306.047" y="235" font-size="15" fill="#f472b6" text-anchor="middle">79%</text><text x="60" y="235" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="370" y="235" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="215" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">real failure rate per call</text><text x="66" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">failure seen</text></svg>
```

With 20% of failures, the outer breaker sees less than 1% and stays calm. It is true that people are calm too: the retries hide the problem from them. But the dependency is receiving 24% more calls, and nobody notices.

## The debate about the order of the two
::: debate Breaker inside or outside the retry
**Inside.** Microsoft describes the combination as a retry that calls *through* the breaker, with one condition: the retry has to understand the circuit's refusal and stop [@azure2026]. The defaults of .NET and Resilience4j follow that order [@net2026; @resilience4j2026].

**Outside.** Gabriel Leite, in an undergraduate dissertation at the Federal University of Uberlândia, Brazil, in 2026, chooses the opposite and explains: if the breaker counted each attempt, it would open too soon on instabilities that a retry would solve [@leite2026, p. 33]. Only a failure that survives every attempt should count.

**Where each is right.** Leite's argument is the theorem above read as a virtue. If failures are passing and independent, the outer breaker ignores what the retries solve. If the dependency is overloaded, that same patience delivers three times the calls to something that needs a rest. The question that decides is: *whom does the breaker exist to protect?* To protect the dependency, inside. To inform whoever is waiting, outside.
:::

There is a side effect of the outer position that the dissertation itself records: the time the breaker measures comes to include the pauses between attempts. With a slowness criterion of 2 seconds, growing pauses could open the circuit on their own, and for that reason the author used a fixed pause [@leite2026, p. 36]. Whoever puts the breaker outside has to work out again both the failure threshold **and** the slowness threshold.

## Why the time per call is the innermost layer
The trial of the 24 orders gave the same result with the time per call right inside or right outside the breaker. In production, prefer it inside, for two reasons.

The first is what the breaker records. With the limit inside, a slow call reaches it as an ordinary failure, already classified. With the limit outside, the call is interrupted from the outside in, and the breaker receives a cancellation. The lesson's program counts a cancellation as a failure because it was written that way. A library may not count it, because a cancellation also happens when the person gives up, and giving up is no defect of the dependency. Check yours.

The second is the case with no time limit at all. A service that answers correctly after 3 seconds does not fail: it is only slow. In Leite's experiment, the configuration with retries alone performed the same as the unprotected system, because no call returned an error and the retry was never triggered [@leite2026, p. 43]. **Retry and breaker are blind to slowness until someone turns it into failure.** Resilience4j offers an alternative, counting calls slower than a given time; that is still a time limit.

Marco Silva, in a master's dissertation at the University of Minho in Portugal, surveyed the patterns mentioned in 14 sources on resilience in microservices. The circuit breaker appears in all of them; the timeout, in half [@silva2021, table 1]. It is a small count, about what people write and not about what they use. Even so, it suggests that the piece on which the others depend is the least remembered.

## The limit on simultaneous calls: who pays for the pause
The two default orders part ways on the limit on calls at the same time. .NET puts it outside everything; Resilience4j, right next to the call. Little's law says how much each choice costs: slots taken are the arrival rate times the time spent holding a slot. On the outside, that time includes the pauses; on the inside, only the calls.

```python rodar
ARRIVALS, ATTEMPTS, CALL, PAUSE = 50, 3, 0.3, 0.1
outside = ARRIVALS * (ATTEMPTS * CALL + (ATTEMPTS - 1) * PAUSE)
inside = ARRIVALS * ATTEMPTS * CALL
print("slots taken, limit outside:", round(outside))
print("slots taken, limit inside:", round(inside))
print("on a normal day, 50 ms call:", round(ARRIVALS * 0.05, 1))
```

With the dependency stuck, the difference is between 45 and 55 slots, and it grows with long pauses. The number to worry about is the third: on a normal day, 2 or 3 slots would do. A limit that is never reached in good times has to be sized for the bad day, with the bad day's timings.

The choice follows the usual question. On the outside, the limit protects **you**: not even the pauses can hold your resources beyond what was agreed. On the inside, it protects the **dependency**: it never sees more than so many calls together, whether they come from first attempts or from retries. If you fear both sides, you can use both, with different numbers.

## What happens to the stack when you have many copies
The breaker lives in the memory of each process. The .NET default opens at 10% of failures in a 30-second window, provided there are at least 100 calls in it [@net2026]. Suppose a service with 20 copies and 40 requests per second in total. Each copy makes 2 per second, 60 in the window. The minimum is never reached, and **the breaker never opens**, even with the dependency dead. The sum for your own case: the rate per copy has to exceed $100/30 \approx 3.3$ per second.

Marc Brooker, an engineer at AWS, compared the breaker and the token bucket in simulation, varying the number of clients for the same load. With many small clients, each one knows the real failure rate poorly. His breaker began to trip too early, and the bucket, which starts full, was slow to empty and came close to retrying every time [@brooker2022]. The program repeats the comparison with rules of its own: up to 4 calls per request; the bucket holds 10 tokens, spends 1 per retry and recovers 0.1 per success; the breaker only blocks the **retries**, when 10% of the last 50 calls have failed, with at least 10 observed.

```python rodar
from random import Random


def client(policy, failure, requests, draw):
    tokens, window, calls, good = 10.0, [], 0, 0
    for _ in range(requests):
        for attempt in range(4):
            if attempt and policy == "tokens":
                if tokens < 1:
                    break
                tokens -= 1
            if attempt and policy == "breaker":
                if len(window) >= 10 and sum(window) / len(window) >= 0.1:
                    break
            calls += 1
            bad = draw.random() < failure
            window = (window + [bad])[-50:]
            if not bad:
                good += 1
                tokens = min(10.0, tokens + 0.1)
                break
            if policy == "none":
                break
    return calls, good


def compare(total=20_000):
    print("clients  failure  policy    calls per request  success")
    for clients in (10, 1000):
        for failure in (0.05, 0.5, 1.0):
            for policy in ("none", "always", "tokens", "breaker"):
                draw = Random(14)
                parts = [client(policy, failure, total // clients, draw) for _ in range(clients)]
                calls, good = map(sum, zip(*parts))
                print(
                    f"{clients:>8}  {failure:>7.0%}  {policy:<9}  {calls / total:>19.2f}  {good / total:>7.1%}"
                )


compare()
```

The bucket repeats Brooker's result: with a thousand clients, the extra load under total failure rises from almost nothing to 50%, because there are a thousand full buckets. The breaker here erred the other way: it also retried too much, because each client has to gather 10 observations before deciding, and in a life of 20 requests that learning weighs. The shared lesson is that **the same configured number means different things depending on how many copies use it**. On-demand functions and short-lived containers are the extreme case.

## A refusal is an answer too, and the protocol has rules
Three details connect the layers, and each is often missing.

**The retry has to tell refusal from failure.** If an open circuit is treated as an ordinary failure, each request spends all the pauses to receive three immediate refusals. In the lesson, that would be 200 milliseconds of useless waiting per person.

**The server can tell you to stop.** In gRPC, the response can carry an order to wait an exact time or not to retry, and the client keeps a counter per server: each failure takes away 1, each success gives back a fraction, and below half the retries stop [@grpc2026]. It is a budget and a breaker for retries in one piece. In HTTP, that role belongs to the `Retry-After` header [@fielding2022, section 10.2.3].

**Whoever is in the middle has fewer rights.** The HTTP standard forbids an intermediary from retrying a non-idempotent request on its own, advises against the client doing so without a way of knowing that it is safe, and advises against automatically retrying an automatic retry that failed [@fielding2022, section 9.2.2]. The service mesh is an intermediary. The .NET handler retries all methods, `POST` included, until you switch that off [@net2026]. For the query to the credit agency, that is no problem. Copied to the debit, the same configuration charges twice.

## Pass on what is left of the deadline
The total deadline only keeps its promise if it reaches the layers below. Google's book recommends a single final time, set at the top and propagated: if the first service has 30 seconds and spends 7, the second receives 23 [@srecascata2016]. Without that, a service at the bottom goes on working for someone who has already given up.

Notice what changes in the stack. The time per call stops being a fixed number and becomes the smaller of two: the calibrated value and the time that remains. With 300 calibrated and 120 remaining, there are two honest choices. Try with 120, knowing that the chance is lower, or do not try and answer at once with the fallback. The lesson does the second, in the condition of the loop. What you should not do is try with 300.

## Where the fallback goes
The fallback, an old value with its date or a clear refusal, is a layer too: it turns failure into success. That transformation is dangerous for whoever is outside it, because it **erases the information that there was a failure**.

Suppose the fallback is inside the breaker. The dependency goes down, the fallback answers "ok" and the breaker sees 100% success. It never opens, and each request goes on spending the whole time limit before showing the old value. If the fallback is inside the retry, the first failure already becomes a success, and there is no second chance. In both cases, everything looks healthy on the dashboard.

```svg alt="Two stacks. On the left, the fallback covers the breaker, which sees the failure and opens. On the right, the breaker covers the fallback, sees success and does not open" legenda="The same two layers in swapped orders. On the right, the fallback turns the failure into success before the breaker can count it."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><text x="102" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Fallback outside</text><rect x="10" y="38" width="184" height="150" rx="10" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="102" y="60" font-size="15" fill="#e6edf3" text-anchor="middle">fallback</text><rect x="26" y="72" width="152" height="104" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="102" y="94" font-size="15" fill="#e6edf3" text-anchor="middle">breaker</text><rect x="44" y="108" width="116" height="54" rx="8" fill="#3a2020" stroke="#fb8b8b" stroke-width="2"/><text x="102" y="140" font-size="15" fill="#e6edf3" text-anchor="middle">call fails</text><text x="102" y="212" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">sees failure, opens</text><text x="298" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Fallback inside</text><rect x="206" y="38" width="184" height="150" rx="10" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="298" y="60" font-size="15" fill="#e6edf3" text-anchor="middle">breaker</text><rect x="222" y="72" width="152" height="104" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="298" y="94" font-size="15" fill="#e6edf3" text-anchor="middle">fallback</text><rect x="240" y="108" width="116" height="54" rx="8" fill="#3a2020" stroke="#fb8b8b" stroke-width="2"/><text x="298" y="140" font-size="15" fill="#e6edf3" text-anchor="middle">call fails</text><text x="298" y="212" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">sees "ok", stays shut</text></svg>
```

The rule follows directly from the definition of a layer: whoever needs to see the failure stays **inside** whoever hides it. The fallback goes outside everything. And it cannot depend on what went down. A fallback that queries the same database by another route is a fourth attempt in disguise.

One case remains, a refusal by the limit on simultaneous calls. With the fallback outside, whoever was refused receives it too. Decide whether that is what you want: for an offer, yes; for a credit approval, it may be better to say that the service is busy.

## What each layer should count out loud
A silent stack cannot be tuned. Each layer needs a counter of its own, because only that layer knows why it stepped in:

| Layer | Count | Sign of a wrong number |
|---|---|---|
| Limit on simultaneous calls | refusals and peak occupancy | refusals on a normal day: too small |
| Total deadline | requests cut off, and at which attempt | always cut at the same attempt: it does not fit |
| Retry | retries per request, and successes **on** the retry | many retries and few successes: only extra load |
| Circuit breaker | openings, and the outcome of the first test | opens and closes without stopping: open time too short |
| Time per call | cut-offs, and how many would have finished soon after | many almost ready: limit too tight |

The third counter settles the most common argument. If in a week the retries saved few requests and grew tenfold during an incident, they are a cost. Without that number, the conversation about "how many attempts" is a matter of taste. The question in the last counter means letting a few calls carry on after the cut-off, in a small sample, purely to measure.

# quebre
## High throughput with almost no result
The costliest mistake in this field is not in the stack. It is in the chart that assesses it. Go back to Leite's experiment, in the harshest scenario: 300 simultaneous users against a service that takes 3 seconds. The numbers come from table 6 of the dissertation [@leite2026, p. 43]; the last row is this lesson's sum, using the rounded rate it publishes.

| Measure | No protection | Retry only | Breaker only | Both |
|---|---|---|---|---|
| Requests per second | 38.80 | 38.82 | 1,707.07 | 1,820.10 |
| 95% finish within | 4.42 s | 4.43 s | 224 ms | 242 ms |
| Requests in total | 4,765 | 4,769 | 205,176 | 219,075 |
| Success rate | 100% | 100% | 0.01% | 0.01% |
| Requests served, approximate | 4,765 | 4,769 | 21 | 22 |

```svg alt="Two bars on a logarithmic scale for each configuration: with no protection, 4,765 requests and 4,765 served; with both patterns, 219,075 requests and about 22 served" legenda="Light bar: requests processed. Green bar: requests served. The scale is in powers of ten. The protection multiplied the requests and brought those served almost to zero."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="20" y="32" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">No protection</text><rect x="20" y="40" width="184" height="26" rx="4" fill="#94a3b8"/><text x="211.903" y="58" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">4,765</text><rect x="20" y="70" width="184" height="26" rx="4" fill="#34d399"/><text x="211.903" y="88" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">4,765</text><text x="20" y="132" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Retries and breaker</text><rect x="20" y="140" width="267" height="26" rx="4" fill="#94a3b8"/><text x="295.03" y="158" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">219,075</text><rect x="20" y="170" width="67" height="26" rx="4" fill="#34d399"/><text x="95.1211" y="188" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">~22</text><rect x="20" y="216" width="14" height="14" fill="#94a3b8"/><text x="40" y="228" font-size="15" fill="#a9b7c6" text-anchor="start">processed</text><rect x="160" y="216" width="14" height="14" fill="#34d399"/><text x="180" y="228" font-size="15" fill="#a9b7c6" text-anchor="start">served</text></svg>
```

Read by throughput and latency, the result is a victory of almost 50 times. Read by requests **served**, the stack traded slow, correct answers for instant refusals. Both readings are true, and the author reports the success rate openly. What you cannot do is quote only the first.

When is the trade worth it? When the threads set free serve **other** requests, which do not depend on the slow service, or when there is a useful fallback to show. The experiment had a single path and measured only that, so this gain does not appear in the data. There was also no time limit per call, and the breaker's slowness criterion was 2 seconds for a service that answered correctly in 3. Anyone willing to wait 4 seconds was better off without the stack.

The rule to keep: when you assess protection, always report three numbers together. How many were **served**, how many received the **fallback**, how many were **refused**. Throughput and latency without that split measure how fast the system says no.

## The layer nobody remembered
The lesson's decision says that only one layer retries. The hard part is knowing that this is true. The retry may be in the code, in the supplier's library, in the HTTP client, in the mesh proxy, in the load balancer and in the finger of the person who presses "refresh". Amazon says that the brake on retries has been built into its kit since 2016 [@aws2019], which is good, and means that retries are built in too.

A reliable inventory does not come from reading configuration. It comes from a trial: make the dependency fail on purpose, send **one** request and count the calls that arrive. If 9 arrive, there are two layers of three. The number is the truth, and the documentation is the hypothesis.

## What research has measured, and what it cannot tell you
There is less evidence than the popularity of the subject suggests, and part of it is contradictory.

::: debate Which pattern helps more
**Mendonça and colleagues**, from the University of Fortaleza in Brazil and partners, modelled retry and breaker as random processes in a model checker. Well configured, both reduced the time spent holding resources by a similar amount, and the worst setting of the breaker, with a long open time, was the one that delayed the work most [@mendonca2020, section IV.C].

**Costa and colleagues**, from the same group, went to the laboratory with Polly and Resilience4j. The abstract reports that the retry **can be more effective** than the breaker at reducing contention for resources, with a light to moderate impact on time [@costa2022].

**Saleh Sedghpour and colleagues** measured queue limits and retries in a mesh, with an application of several tiers. Limiting at the first tier saved work for the following ones. Adding retries increased response time, and varying the interval between them changed little [@saleh2022, sections 4.1 and 4.2].
:::

The three did not test the same thing. Mendonça and colleagues compare the patterns **separately**, with one client and one server, and write that the model ignores network failures and has not been validated by experiment. Saleh Sedghpour and colleagues test them combined, but what they call a breaker is a queue limit, and the dependency was at full capacity, and not broken. The conclusion about the interval between retries should not be carried over to a total outage, in which the interval decides how many clients come back together.

A systematic review from 2025 selected 26 studies out of 412 and sums up that context, and not mechanism, determines the gain [@mohammad2025, section 4]. The same paper brings a simulation of its own in which bounded retries with a breaker gave the best result, with 3% of errors against 17% without randomised pauses. It is 60 seconds of load, with no report of repeated runs or of the order of the stack. It is good as an illustration, and not as proof.

Carlos Aderaldo's thesis, at the same university in Fortaleza, faces the root of the problem. The parameters interact, and the number of configurations grows exponentially. The abstract describes tools to generate and run large sets of scenarios, and reports non-trivial trade-offs between performance and reliability [@aderaldo2025]. For a designer, the translation is: there is no ready-made table of values to copy.

## Retries are where the defects live
Stoica and colleagues studied 70 retry defects in open systems such as Kafka, HBase and Elasticsearch. The causes split almost evenly: whether to retry (36%), when and how many times (33%) and how to retry without corrupting state (31%) [@stoica2024, section 1]. Two cases speak to this lesson:

- a limit on attempts configured with a negative value became an infinite retry, because the code only stopped when the counter was **equal** to the limit;
- a counter was incremented in two places, and the system gave up at half the configured attempts [@stoica2024, section 2.3].

The authors also observe that almost half of the retries are not a loop. They are queues and state machines, which no stacking library wraps. And they warn that existing tests almost never exercise the retry: the transient error does not happen in the test [@stoica2024, sections 1 and 2.5]. The sample is of Java projects with defects already fixed, and they say it may not represent other systems.

## When the protection sustains the outage
Bronson and colleagues describe failures that continue after the cause has passed. In their example, a database can take 300 queries per second and receives 280. A 10-second interruption makes the lost queries come back with retries, demand goes to 560, and the database never climbs out of the hole, even with the network back to normal [@bronson2021, section 2.1]. The retry, put there to increase reliability, is what keeps the failure going.

Huang and colleagues looked for this pattern in public reports and analysed 22 incidents in 11 organisations. In at least 4 of the 15 largest incidents of a decade at AWS, this was the mechanism [@huang2022, abstract]. The authors themselves say that classifying the reports took judgement, because many give little detail.

For the stack, the consequence is a design question: *once the cause has passed, does the load return to normal on its own?* Retries without a budget answer no. The breaker answers "it depends": it brings relief, and many processes reopening at once can bring the dependency down again. The cascade lesson deals with the whole cycle.

# agora
## Exercises
::: exercicio How many fit
The total deadline is 2,000 milliseconds, a call has 400 and the fixed pause is 200. The configuration asks for 5 attempts. How many happen against a stuck service? And against one that fails in 20 milliseconds?
:::
::: solucao
Stuck: $(2000 + 200)/(400 + 200) = 3.67$, therefore 3. Failing fast, each round takes 220 milliseconds. The fifth attempt starts at $4 \times 220 = 880$ and fits with room to spare: all 5 happen. The same configured number is worth 3 or 5 depending on the kind of failure. Write both in the service's documentation.
:::

::: exercicio Translate the threshold
Inside the retry, the team opened the breaker at 40% of failures. The new platform only allows the breaker on the outside, with 3 attempts. Which threshold keeps the same behaviour, if failures are independent? What goes wrong if they are not?
:::
::: solucao
On the outside, the rate seen is $p^3$. With $p = 0.4$, that is $0.064$: a threshold of 6.4%. If failures come together, as in an outage, the rate seen from outside gets close to $p$ itself, and 6.4% opens much sooner than intended. The translated threshold only holds for the kind of failure that justified the translation. Measure first the chance of the retry failing when the first call failed, and use that number in place of independence: if it is $c$ at each retry, the outside rate is $p c^2$.
:::

::: exercicio Size the limit on simultaneous calls
80 queries arrive per second. The normal answer takes 60 milliseconds. The time per call is 250, with 2 attempts and a pause of 100. How many slots do the outside limit and the inside limit take, on a normal day and with the service stuck?
:::
::: solucao
On a normal day, $80 \times 0.06 = 4.8$ slots in both positions. Stuck, outside: $80 \times (2 \times 0.25 + 0.1) = 48$. Inside: $80 \times 0.5 = 40$. These are averages. Arrivals vary, and a limit equal to the average refuses part of the requests even in a normal situation. There is a business choice here too: with a limit of 20, the stuck dependency takes at most 20 slots and the excess receives the fallback at once, which may be exactly what you want.
:::

::: exercicio Add up the layers
The code has a retry budget of 10%. The supplier's kit makes up to 3 attempts. The mesh makes up to 2. What is the worst amplification? Which layer do you switch off first?
:::
::: solucao
The worst case is $1.1 \times 3 \times 2 = 6.6$ calls per request. The code's budget protects only against the code's own retries. Switch off the two lower ones and keep the one that has a budget and knows whether the operation can be repeated: back to 1.1. If the mesh is the only one that can retry on *another* copy of the service, the trade may be the reverse, with the budget configured there. What will not do is keeping all three.
:::

::: exercicio The bound of the token bucket (qualifying-exam level)
There are $M$ clients. Each has a bucket that starts with $B$ tokens, spends 1 per retry, gains $\rho$ per successful request and never exceeds $B$. In all, $N$ requests arrive. Prove a bound on the amplification and compare it with the simulation in the previous part. What does it say about on-demand functions?
:::
::: solucao
In one client, each retry spends a token. The tokens available over its life are the initial $B$ plus $\rho$ per success, and successes cannot exceed that client's requests $N_i$. The bucket's cap only discards tokens. So retries are at most $B + \rho N_i$. Adding up the $M$ clients, they are at most $MB + \rho N$. Calls are the requests plus the retries:

$$ A \le 1 + \rho + \frac{MB}{N} $$

When everything fails there is no success, the $\rho$ term vanishes, and the bound becomes $1 + MB/N$. In the simulation, $B = 10$ and $N = \text{20,000}$. With 10 clients, $1 + 100/\text{20,000} = 1.005$. With 1,000, $1 + \text{10,000}/\text{20,000} = 1.5$. Those are the measured values, 1.00 and 1.50: the bound is reached.

The term $MB/N$ is the inverse of how many requests each client makes, times $B$. A function that is born, makes one request and dies has $N/M = 1$, and the bound stops protecting. The ways out are to start with the bucket almost empty, which punishes the first transient failure, or to keep the bucket outside the process, which creates another dependency.
:::

::: exercicio Test the stack exhaustively
Choosing cases by hand leaves gaps. There are few possible outcomes per call and few calls per request. Write a test that goes through **every** script of three calls, with four outcomes each, and checks three rules: the wait never exceeds 1,000; nothing is retried after a permanent failure; the answer is "ok" only if the last call was "ok".
:::
::: solucao
```python rodar
from itertools import product

DELAY = {"ok": 50, "fast": 20, "stuck": 9_999, "permanent": 30}


def query(script, total=1000, call=300, pause=100):
    now, made = 0, []
    for outcome in script:
        if now + call > total:
            break
        made.append(outcome)
        now += min(DELAY[outcome], call)
        if outcome in ("ok", "permanent"):
            return outcome, made, now
        now += pause
    return "fallback", made, min(now, total)


def check():
    cases = worst = 0
    for script in product(DELAY, repeat=3):
        outcome, made, wait = query(script)
        assert wait <= 1000
        assert "permanent" not in made[:-1]
        assert outcome != "ok" or made[-1] == "ok"
        cases, worst = cases + 1, max(worst, wait)
    print(cases, "scripts, longest wait", worst)
    print(query(("stuck", "fast", "ok")))
    print(query(("stuck", "stuck", "ok")))


check()
```
There are 64 scripts, all checked in an instant. The last two lines show the deadline rule at work: in the second script the third call would have succeeded, and it is not made because it would not fit. Notice that the test does not say whether this is good. It says that this is what happens, and the conversation with the business starts from there.

Meiklejohn and colleagues take the idea to whole services: their tool starts from the tests that already exist, injects failures into each call between services and prunes repeated combinations so that the number does not explode [@meiklejohn2021]. In his thesis, he observes that he found no studies that injected failures to see what the application does with the breaker **open**, although opening means causing a failure on purpose [@meiklejohn2024, chapter 2]. Include that state in your test.
:::

## A research plan for one month
**Question.** In your system, are a dependency's failures independent or do they come together?

**Why it matters.** The number of attempts, the position of the breaker and the threshold all depend on it. It is the most used and least checked assumption in this lesson.

**Data.** Records of calls with retries: request identifier, attempt number, outcome, time. With no retries switched on, use consecutive calls from the same copy.

**Method.** Estimate $p$, the chance of the first call failing, and $c$, the chance of the second failing given that the first failed. Independence predicts $c \approx p$. Work both out by hour and by type of error.

**Analysis.** Decide beforehand what would change the design. A suggestion: with $c$ below 10%, keep the retries; above 50%, cut them to one and trust the breaker. The numbers are this lesson's, to start the conversation.

**Threats.** There is a second call only when the first failed and the deadline allowed it, which leaves out the worst moments. A long outage dominates the average; so work it out without the incidents as well. And retries change the very load you are measuring.

# lembrar
## Is the breaker really necessary?
::: debate Circuit breaker against token bucket
**For the breaker.** It stops calling. When the dependency is down, not even the first attempt goes out, and the person receives the fallback without waiting. Microsoft's documentation recommends it for failures that take long to pass, precisely in combination with retries for those that pass soon [@azure2026].

**Against.** Amazon's text says that it introduces behaviour in two modes, which is hard to test, and can lengthen recovery considerably. Their preference is to limit the **retries** with a token bucket and always let the first attempt through [@aws2019].

**The real difference.** The bucket protects the dependency from amplification, and the first call goes on working as a probe. The breaker also protects **the caller**, who does not get stuck waiting. If your wait is already bounded by short time limits and by a limit on simultaneous calls, the breaker adds little. If each stuck call is expensive and there is a good fallback, it adds a lot. The lesson's decision has a fallback ready, and keeps the breaker for that reason. Without one, the second option in the table, a time limit and a fallback answer, would be the first choice.
:::

## Five layers, a conference talk and a sentence better left unsaid
The debate above is about technique. This one starts when somebody suspects the motive of the person proposing. The company, the people and the numbers in this scene are fictional.

A lift maintenance company queries a supplier's parts catalogue 3,000 times a day. The query fails 15 times. Each time, somebody is standing in a machine room, waiting. Jandir proposes the full stack, with a service mesh, on all 14 of the company's dependencies. The document is good. On the last page, he mentions that a talk of his on the subject has been accepted at a conference, in October.

Rosângela, who leads the technical side, says in the meeting: "this solves your CV's problem, and not ours". The room goes silent. Nobody discusses the parts catalogue any further.

### What the sentence spoiled
It may even be true. And it does not help, for three reasons.

**It cannot be checked.** All Jandir can do is deny it, and denying seems to confirm it. **It does not assess the proposal.** A bad design from somebody with no interest in it is still bad, and the opposite holds too. **And it cuts both ways.** Three years ago, Rosângela brought in the message queue that only she can operate. The promotion came six months later. Nobody commented, and everybody in the room remembered.

Jandir has interests, like everyone there. He wants to learn something the market asks for. And the one asking is the company itself: the job advert open that very week required "experience with a service mesh", which it does not have.

Fritzsch and colleagues surveyed 591 people in the field and gave the phenomenon a name. Among those who apply for jobs, about 82% believed that using trending technology makes them more attractive. Among those who hire, close to 60% admitted that fashion influences their job adverts [@fritzsch2021, p. 5]. The same study goes against Rosângela's haste. When asked what weighs in the choice, people gave the highest score to the system's requirements, 3.54 out of 4. Trending technology came third of four factors, with 1.72. About 20% said they had at some point used something fashionable knowing that it was not right for the case [@fritzsch2021, p. 5]. These are answers from people who chose to reply, close to 90% of them in Germany, and the authors make no claim about cause [@fritzsch2021, p. 8]. One in five justifies **asking**. It does not justify asserting.

### The question that brought the meeting back
Fabíola, who looks after the field technicians, knows nothing about meshes. She asks: "of these 15 failures, how many does each layer solve?".

Jandir had the figure and had not shown it. Twelve of the 15 are passing failures: the second call gets an answer. The other three come together, when the supplier goes down.

| | What it solves | What now exists |
|---|---|---|
| Timeout, one retry and yesterday's catalogue with its date | the 12, and the three get a useful answer in most cases | three numbers to calibrate, in one place |
| The full stack on 14 dependencies | the same 15 | six numbers per dependency, 84 in all, and a mesh that takes two people three months to bring up |

The full stack has an argument that the table hides. If one of the other 13 dependencies hangs on a busy day, the concurrency limit contains the fall, and the small version does not. Jandir said so, and he was right. The trouble is that nobody had measured any of the 13.

### What was agreed
The small version goes into the catalogue query in two weeks. Jandir gets a month to measure the 13 dependencies, with a rule written beforehand: any that shows failures in a row or calls that hang receives a circuit breaker and a limit. The mesh is refused, with the trigger written down: five dependencies in that situation.

The choice has a price. He loses the project he wanted. The talk changes its title to "what we measured before saying no", and may bring fewer invitations. The company runs the risk of losing him, and knows it. Rosângela spoke to him in private the same day: "I judged your motive in public, and I should have asked about the numbers. I will say so at the next meeting". She did. And she asked that he be the second person to learn her queue.

::: exercicio Answer the proposal, and not the motive
A colleague proposes replacing a system that works with another that is in fashion. You suspect her interest in it. Write the comment you would leave on the document, in up to six sentences.
:::
::: solucao
One version: "The problem on page 1 is real: 15 queries a day fail. What I need, before I can decide, is how many of them each piece solves. I would rather begin with the version that has a timeout, a retry and yesterday's catalogue, which you describe on page 4. What would we lose with it? If the measurements show failures in a row on other dependencies, I will support the next step. And I want to understand what you would like to learn in this project, because there may be another way to fit it in."

**Marking, from 0 to 5.** Recognises the problem the proposal solves (1). Asks for a figure that would change your opinion (1). Offers an alternative and asks what it loses (1). Says on what condition you would support the whole proposal (1). Treats the wish to learn as a legitimate and separate subject, with no insinuation (1). Zero for anyone who writes "CV" in the document.
:::

**One step up.** A principal puts a fixed question in the proposal template: "who learns from this, and who will look after it two years from now?". Asked of everybody, herself included, the question stops accusing. A director reads the job advert and the proposal side by side. It was the company that told the market, and its own people, that a service mesh is worth a promotion. She also wonders when anybody there was last promoted for not building something.

## What is still open
::: aberto Protection against failures nobody foresaw
**Where it comes from.** Bronson and colleagues state that the known techniques were born after each incident, and that a systematic way of building systems that withstand **unknown** persistent failures remains open [@bronson2021, abstract].
**How to investigate.** For a complete stack in simulation, search automatically for the smallest shock that leads to a state with no recovery, varying order and parameters.
**Threat.** The simulator only finds loops that someone modelled.
:::

::: aberto Tuning parameters that interfere with one another
**Where it comes from.** Saleh Sedghpour's thesis describes a vicious circle, in which retries trip the limit and the refusal causes more retries, and proposes controllers that adjust both together, with gains measured on test applications [@saleh2023, p. 8 and 41]. Aderaldo's thesis shows the size of the space of configurations [@aderaldo2025].
**How to investigate.** Compare a controller with a **well-chosen** fixed configuration, and not with default values, under loads the controller has not seen.
**Threat.** Automatic tuning is one more feedback loop, and can oscillate with the others.
:::

::: aberto Retrying according to how important the request is
**Where it comes from.** Lavi and colleagues propose, in 2026, giving different attempt limits to each class of request, without measuring overload or coordinating services. They prove properties for networks of services and leave open, in the general case, whether the solution of the equations is unique [@lavi2026, section 1].
**How to investigate.** Apply the idea to the credit query, with payment in one class and offer simulation in another, and measure the requests served per class during an overload you provoke.
**Threat.** More attempts for the high class are more load. If almost everything is "important", the original problem comes back.
:::

## What would make this lesson change its answer
The recommended order, limit, total deadline, retry, breaker, time per call, depends on conditions that may not hold in your case:

- **failures are almost all passing and independent, and the dependency has room to spare**. The outer breaker becomes defensible, with the threshold worked out again;
- **there are thousands of short-lived clients**. No state held per process learns in time. Take the limit to an intermediary or to the server itself;
- **the operation cannot be repeated**. The retry layer goes, and what is left is the deadline, the limit and a query of the state, as in the lesson on the reply that never came;
- **there is no decent fallback**. The open breaker becomes a faster error. It may still be worth having, to protect the dependency, and it should be presented as such.

If you take one sentence with you, take this one: before you discuss numbers, write down what each layer counts, how long it remembers and what it returns. Half of the arguments about values end there.
