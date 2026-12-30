# ideia
## A cascade spreads in space; a metastable failure persists in time
The name "cascading failure" covers two phenomena that tend to come together and call for different remedies. In the first, the fall of one part throws load onto the others, which fall next. In the second, the system stays stuck in a bad state even after the cause has gone.

::: definicao Cascade and metastability
**Cascading failure:** the failure of one component raises the probability that the others fail, through redistribution of load or through dependency.

**Metastable failure:** a temporary trigger takes the system to a state of little useful work, and a **sustaining effect** keeps it there after the trigger is gone [@bronson2021].
:::

| | The trigger goes and the system returns | The trigger goes and the system does not return |
|---|---|---|
| **One part affected** | Passing slowness | One service stuck in retries |
| **Several parts affected** | Falls in series, with a natural return | The worst combination: widespread and persistent |

The short lesson showed the multiplication of calls, an engine common to both. Here we ask something more demanding: **under what conditions** the multiplication traps the system, and under what conditions it is only a scare.

## The loop can raise the load or shrink the capacity
Retrying is the most common case, not the only one. Huang and others separate two ways of amplifying: more work arriving, or less capacity to do it [@huang2022, p. 78]. The examples come from Bronson and others and from Huang and others.

| Loop | What it changes | Why it sustains itself |
|---|---|---|
| Request retries | Raises the load | The deadline expires, the client retries, the queue grows |
| Empty cache | Raises the load on the database | The slow database misses the deadline, and the cache is never filled |
| Expensive error handling | Raises the cost of each request | Recording the failure spends the resource that is short |
| Garbage collection | Reduces the capacity | The queue takes up memory, the clean-up takes processor time, the queue grows |

The cache deserves a sum, because there the trap is invisible on a good day. If a fraction $h$ of the reads is served by the cache and the database can take $M$ a second, the whole advertises $M/(1-h)$. Without the cache, $M$ is left. With $h=0.9$ and $M=300$, that is 3,000 advertised and 300 guaranteed. Bronson and others call the second number the **hidden capacity**: the load up to which the system recovers by itself [@bronson2021, pp. 223, 226]. Improving the cache from 90% to 95% doubles the advertised capacity and does not move the hidden one.

## The same disease was discovered several times
The telephone network met it first. A call blocked on the direct route tried an alternative one, which uses two links instead of one. Gibbens, Hunt and Kelly credit Nakagome and Mori, in 1973, with the first observation that this creates two stable regimes for the same demand. In the example they simulated, allowing the alternative **raises** the loss of calls from 5% to 12% [@gibbens1990, pp. 113-120]. The remedy has been known since then too: reserve part of the capacity for first attempts.

The internet met it next. In 1984, John Nagle described congestion collapse: the delay exceeds the retransmission interval, computers resend packets that were not lost, and the network fills with copies [@nagle1984]. Two years later it happened. Between two sites in Berkeley some 370 metres apart, throughput fell from 32,000 to 40 bits per second, according to Jacobson and Karels [@jacobson1988, p. 1].

Cloud services met it again. In 2021, Bronson and others gathered cases lived through in operation under a single name and a single structure. Their contribution was to move the blame: the root cause is the loop that sustains the bad state, not the trigger, because many different triggers lead to the same place [@bronson2021, p. 224].

::: debate What exactly a metastable failure is
- **Bronson and others (2021)** define it by the cycle: stable, vulnerable, stuck. The vulnerable state is healthy and efficient, and many systems live in it on purpose [@bronson2021].
- **Huang and others (2022)** add that the trigger can raise the load or reduce the capacity, that the amplification can also act on either side, and that vulnerability comes in degrees [@huang2022].
- **Alvaro and others (2025)** look for a mathematical definition. There is metastability when the system has sets of states that it takes very long to leave, compared with the time it takes to enter them. They note that this is not the same as instability: a queue that is stable in the classical sense can be metastable [@alvaro2025].
- **Farahbakhsh and others (2026)** regard the earlier versions as descriptions of symptoms. For them, the cause is a composition: components that stabilise on their own and destabilise each other in a cycle when joined, with a scheduler that favours the bad interactions. They report a case in which the symptom is not even overload, but a number of active servers that oscillates without end [@farahbakhsh2026].

To run a service today, the first definition guides action. To predict, the third lets you calculate. To design, the fourth tells you where to look: at the interface between two well-behaved parts.
:::

# imagine
## What the avenue hides
The traffic jam shows the main point well: each person's sensible reaction makes the whole worse. Three differences matter.

- Drivers can see the traffic and decide not to leave home. A program that retries cannot see the queue on the other side.
- A stuck car takes up one place. A retried request takes up **several**: the old copies stay in the queue when the new one joins.
- On the avenue, whoever waits gets through in the end. In a service with a deadline, whoever waits too long is served for nothing, because they have already left.

The third difference is what makes possible a system that is 100% busy and 0% useful.

# preveja
## The multiplication stays invisible until almost everything fails
With 3 attempts in 3 layers, the worst case is 27 calls. The question that decides whether anyone notices the risk is another: how many are there on an ordinary day?

::: teorema Several layers are worth one
Suppose that each call to the database fails with probability $f<1$, independently, and that each of $L$ layers makes up to $n$ attempts. The expected number of calls to the database per tap is
$$ A = \frac{1 - f^{\,n^L}}{1 - f} $$
exactly that of a single layer with $n^L$ attempts.
:::

::: demonstracao
Let $f_0=f$ and let $f_j$ be the probability that layer $j$ uses up its attempts. Since they are independent, $f_j = f_{j-1}^{\,n}$. Layer $j$ makes attempt $k+1$ if the previous $k$ failed, so on average it calls the layer below $1 + f_{j-1} + \dots + f_{j-1}^{\,n-1} = (1-f_{j-1}^{\,n})/(1-f_{j-1}) = (1-f_j)/(1-f_{j-1})$ times. The total is the product over the $L$ layers:
$$ A = \frac{1-f_1}{1-f_0}\cdot\frac{1-f_2}{1-f_1}\cdots\frac{1-f_L}{1-f_{L-1}} = \frac{1-f_L}{1-f_0} $$
The middle terms cancel, and $f_L = f^{\,n^L}$. ∎
:::

```python rodar
def calls_per_tap(f, attempts, layers):
    total, failure = 1.0, f
    for _ in range(layers):
        total *= sum(failure**k for k in range(attempts))
        failure = failure**attempts
    return total


for f in (0.01, 0.10, 0.50, 0.90, 0.99, 1.00):
    print(f"failure {f:.2f}: {calls_per_tap(f, 3, 3):5.2f} calls per tap")
```

With 10% of failures, already a bad day, the database receives 11% more, whether the system has one layer or three. No dashboard shows the difference between a safe configuration and one that reaches 27. When $f$ goes from 0.5 to 1, the number leaps from 2 to 27. Independence is also a kind assumption: in an outage the failures come together, and the real case sits close to the last line.

## Experienced people do not predict it either
Bronson and others say that none of the cases in their paper was identified before it happened, although all of them look clear afterwards, and that some came back many times, over months or years, before the final fix [@bronson2021, p. 222]. One of them resisted explanation for more than two years, and the fix was a single line.

Three errors of prediction appear in the sources:

1. **Looking for the culprit in the trigger.** Undoing the change that started it all looks like the repair. If the loop already sustains itself, undoing is necessary and insufficient.
2. **Expecting proportion.** If the service went down at 11,000 requests a second, it seems natural that it should return at 9,000. Google's reliability book explains why it does not: with only 10% of the servers healthy, you would have to go down to about 1,000 [@ulrich2016].
3. **Taking retries for a symptom.** In the middle of the incident, the graph of retries climbs, and the team reads it as a consequence of the outage. It can also be what keeps it going [@ulrich2016].

# rodar
## A small model shows when the system has two destinations
Let us join attempts, waste and capacity in one equation. The model belongs to this lesson, but its results match published numbers, as you will see below.

- $\lambda$ new requests arrive per second. The service can do $\mu$ complete services per second.
- Each request tries up to $n$ times. An attempt fails with probability $f$, which depends on how full the service is.
- An attempt that fails still spends a fraction $c$ of a service. If the service works to the end for whoever has given up, $c=1$. If it refuses early and cheaply, $c$ is close to zero.

Successes per second are $\lambda(1-f^n)$. Attempts are $\lambda(1-f^n)/(1-f)$, of which a fraction $f$ fails. The work asked of the service is:

$$ T(f) = \lambda\, g(f), \qquad g(f) = (1-f^n)\left(1 + \frac{c\,f}{1-f}\right) $$

With $f=0$, $g=1$: only the useful work. As $f$ approaches 1, $g$ tends to $nc$: all the attempts, none useful. When the work asked for exceeds the capacity, more deadlines expire and $f$ rises. When there is spare capacity, $f$ falls.

::: teorema Two destinations for the same load
In the model above, with $\lambda < \mu$: (1) the healthy regime, $f=0$, is stable; (2) if $n c \lambda > \mu$, the collapsed regime, $f=1$, is **also** stable, and between the two there is a tipping point; (3) if $\lambda \max_f g(f) < \mu$, the only destination is the healthy one, whatever the trigger.
:::

::: demonstracao
The function $T$ is continuous, with $T(0)=\lambda$ and limit $nc\lambda$ at $f=1$. (1) Since $T(0)=\lambda<\mu$, near zero there is spare capacity and $f$ falls to 0. (2) If $nc\lambda>\mu$, near 1 capacity is short and $f$ rises to 1. By the intermediate value theorem there is some $f_v$ between 0 and 1 with $T(f_v)=\mu$. (3) In this case $T(f)<\mu$ for every $f$, so $f$ falls from any point. ∎
:::

```svg alt="Chart of the work asked for against the fraction of attempts that fail, with three attempts and sixty per cent load: the curve starts at 0.6, crosses the capacity line when 46 per cent fail and reaches 1.8; to the left of the crossing an arrow points to recovery, to the right an arrow points to collapse" legenda="Work asked for, with 60% load, 3 attempts and total waste. To the left of the yellow dot the system heals by itself. To the right, the same load takes it to collapse."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M60 24V220H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M60 130H380" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M60 166L92 160L124 153L156 144.9L188 135.8L220 125.5L252 114.2L284 101.7L316 88.2L348 73.7L380 58" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="206" cy="130" r="8" fill="#facc15"/><text x="70" y="120" font-size="15" fill="#34d399">capacity</text><text x="290" y="54" font-size="15" fill="#6aaeff" text-anchor="middle">work asked for</text><path d="M180 190H100" stroke="#34d399" stroke-width="3"/><path d="M96 190L108 183V197Z" fill="#34d399"/><text x="138" y="212" font-size="15" fill="#34d399" text-anchor="middle">heals by itself</text><path d="M232 190H336" stroke="#fb8b8b" stroke-width="3"/><path d="M342 190L330 183V197Z" fill="#fb8b8b"/><text x="288" y="212" font-size="15" fill="#fb8b8b" text-anchor="middle">collapses</text><path d="M206 138V220" stroke="#facc15" stroke-width="1.5" stroke-dasharray="4 4"/><text x="60" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">0%</text><text x="206" y="242" font-size="15" fill="#facc15" text-anchor="middle">46%</text><text x="368" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">100%</text><text x="220" y="266" font-size="15" fill="#a9b7c6" text-anchor="middle">attempts that fail</text></svg>
```

The theorem names three bands of load. With total waste ($c=1$), $g$ grows from 1 to $n$, and the dangerous band starts at $\mu/n$. With one retry ($n=2$), it starts at half the capacity. This is the example of Bronson and others: a database that can take 300 queries a second is only safe below 150 [@bronson2021, p. 222]. The result also coincides with the bound of Huang and others, who divide the normal capacity by the maximum amplification [@huang2022, p. 79].

The table shows what the model adds to those results: the weight of **waste**. It gives the load from which a trigger can trap the system.

| Cost of a failure ($c$) | 2 attempts | 3 attempts | 4 attempts |
|---|---|---|---|
| 1 (works to the end) | 50% | 33% | 25% |
| 0.5 | 89% | 67% | 50% |
| 0.3 | 97% | 88% | 77% |
| 0.1 (refuses early) | 99.7% | 98% | 96% |

With three attempts, refusing cheaply takes the limit from 33% to 98% of the capacity, without removing a single retry. Attempts and waste multiply each other, and attacking either one works. How to drop with judgement is the subject of the lesson on shedding and degrading.

## The simulation finds the same limits
The equation ignores queues and deadlines. The simulation below includes them: service in order of arrival, 100 a second, a deadline of 2 seconds and a 30-second trigger with four times the load. Each number is the share of new requests served in time in the last of the 15 minutes, long after the trigger.

::: experimento Look for the tipping point
Before running it, use the theorem: with 2 attempts the risk starts at 50% of the capacity; with 3, at 33%.

```python rodar
from collections import deque

DEADLINE, CAPACITY = 20, 10


def simulate(
    load, attempts, policy="queue", budget=None, backoff=0, steps=9000, spike=4, duration=300
):
    queue, events, done = deque(), {}, set()
    balance, rest, following, good = 0.0, 0.0, 0, 0
    for t in range(steps):
        rest += load * CAPACITY * (spike if 100 <= t < 100 + duration else 1)
        new, rest = int(rest + 1e-9), rest - int(rest + 1e-9)
        sends = [(following + i, 1) for i in range(new)]
        following += new
        if budget is not None:
            balance = min(balance + new * budget, 10)
        for kind, request, k in events.pop(t, []):
            if kind == "send":
                sends.append((request, k))
            elif request not in done and k < attempts:
                if budget is not None:
                    if balance < 1:
                        continue
                    balance -= 1
                wait = backoff * 2 ** (k - 1)
                if wait:
                    events.setdefault(t + wait, []).append(("send", request, k + 1))
                else:
                    sends.append((request, k + 1))
        for request, k in sends:
            queue.append((t, request))
            events.setdefault(t + DEADLINE, []).append(("deadline", request, k))
        free = CAPACITY
        while free and queue:
            arrival, request = queue.pop() if policy == "stack" else queue.popleft()
            in_time = t - arrival < DEADLINE
            if policy == "drop" and not in_time:
                continue
            free -= 1
            if in_time and request not in done:
                done.add(request)
                good += t >= steps - 600
    return good / 60 / (load * 100)


print("load    1 att.   2 att.   3 att.")
for load in (0.30, 0.35, 0.45, 0.50, 0.60, 0.80):
    print(f" {load:.0%} ", *(f"{simulate(load, n):7.0%}" for n in (1, 2, 3)))
print("with 3 attempts and 80% load:")
print(f"  drop what expired     {simulate(0.8, 3, policy='drop'):.0%}")
print(f"  serve the newest      {simulate(0.8, 3, policy='stack'):.0%}")
print(f"  10% budget            {simulate(0.8, 3, budget=0.1):.0%}")
print(f"  back-off of 1 and 2 s {simulate(0.8, 3, backoff=10):.0%}")
print(f"  back-off, 1 and 2 min {simulate(0.8, 3, backoff=600):.0%}")
print("shortest spike that traps the system, with 3 attempts and 80% load:")
for spike in (2, 3, 4):
    d = next(d for d in range(1, 60) if simulate(0.8, 3, steps=4000, spike=spike, duration=d) < 0.5)
    print(f"  {spike} times the load for {d / 10:.1f} s; predicted {2 / (spike * 0.8 - 1):.1f} s")
```
:::

The tipping appears where the sum predicted: between 30% and 35% with three attempts, and at 50% with two. Without retries, the system returns at every load tested. Notice the shape of the table too: there is no 60% or 80% success. Either the system returns whole, or it stays at zero.

The first three policies save the same system at 80% load. The last two do not, and that contradicts a piece of advice repeated very often. The explanation is in the next part. The numbers hold for this model, with clients who never stop arriving and a service that always costs the same. A real system has variation, and the boundary becomes blurred.

## How long a spike is enough to tip
Being in the vulnerable band condemns nobody. It takes a strong enough trigger. How strong?

The system tips when the wait in the queue exceeds the deadline, because from then on everything served has already expired. With service in order of arrival, this happens when the queue holds $\mu\tau$ requests. During a spike that multiplies the load by $a$, the queue grows by $a\lambda-\mu$ a second. The critical time is:

$$ t_c = \frac{\mu\,\tau}{a\lambda - \mu} $$

The estimate ignores the retries made during the spike itself, which only start after the first deadline expires. The last lines of the output compare the sum with the simulation: at 80% load, a spike of four times the load has to last about **one second**. One of twice the load, a little over three.

Three practical consequences follow from the formula. A longer deadline gives more time, because $\tau$ is on top, although it holds resources. Spare capacity counts twice, because it reduces $a\lambda-\mu$ and keeps the vulnerable band away. And an autoscaler that takes two minutes to create machines arrives late: the tipping happens within seconds.

# linhas
## Waiting longer between attempts does not reduce how many there are
Exponential back-off is the first advice in almost every guide. It is worth understanding what it does and what it does not.

::: teorema Back-off does not change the average load in a long failure
Suppose that new requests arrive at a rate $\lambda$, that every attempt fails and that each request makes $n$ attempts, separated by any waits, adding up to at most $S$. Once $S$ seconds have passed since the start of the failure, the average rate of attempts is $n\lambda$, whatever the waits.
:::

::: demonstracao
Count the attempts in an interval of length $W$, later than $S$. Each request that arrived between $S$ seconds before the start and $S$ seconds before the end of the interval contributes at most $n$ attempts. Requests that arrive inside the interval, up to $S$ seconds before its end, contribute exactly $n$ each. The total lies between $n\lambda(W-S)$ and $n\lambda(W+S)$. Dividing by $W$ and letting $W$ grow, both bounds tend to $n\lambda$. ∎
:::

Back-off **postpones** the attempts. While they are postponed the load is lower, and that relief may be enough for the queue to empty. Then the postponed attempts arrive. With this lesson's program, 3 attempts, 50% load and waits of 5 and 10 minutes, the system is back by the end of 33 simulated minutes. At 80% load, not even that works.

::: debate Does exponential back-off cure a retry storm?
**Yes,** say Farahbakhsh and others: in their model, replacing fixed-interval retries with exponential back-off eliminates the failure [@farahbakhsh2026, pp. 3-4]. **No,** say Habibi and others: in experiments with a replicated database, back-off alone was not enough [@habibi2023]. Tavori and others also consider it inadequate when the overload lasts, because it only spreads the retries over time [@tavori2025].

The two conclusions fit together once the models are compared. This comparison belongs to the lesson. In the first, each request retries indefinitely with growing waits, and a late acknowledgement still settles the request. The rate of retries per request falls close to zero, and late work is not wasted. In the second, there are few attempts and a short deadline: the total per request is fixed, and a late reply is no use. That is the case of our theorem. Before trusting back-off, ask whether a late reply still has value for whoever asked.
:::

Randomness in the wait solves another problem: it stops everyone from retrying at the same instant. It does not reduce the total either. There is also a theoretical result that recommends modesty. Since 1987, Aldous has conjectured that no back-off protocol is stable for a shared channel in which each message arrives at a new sender, however small the arrival rate. Goldberg and Lapinskas proved the conjecture for almost all of these protocols, and the general case remains open [@goldberg2022]. A server is not a channel: it serves one request when two arrive, whereas on the channel both are lost. The result does not transfer directly. But it shows that "everybody uses back-off" is not a proof of stability.

## A budget limits the worst case by construction
The limit on attempts per request controls $n$. The budget controls the sum, and for that reason withstands a long failure.

::: teorema Bound of the budget
A client has a balance that starts with at most $B$ tokens, earns $r$ tokens per new request, never exceeds $B$ and spends one token per retry. In any interval with $N$ new requests, the client makes at most $(1+r)N + B$ attempts. If $L$ layers in sequence use the same rule, the long-run amplification is at most $(1+r)^L$.
:::

::: demonstracao
In the interval, the balance starts with up to $B$ and receives up to $rN$. Each retry spends one token and the balance does not go negative, so there are at most $B + rN$ retries, plus $N$ first attempts. For $L$ layers, apply the bound from the top down: the new requests of one layer are the attempts of the one above. The terms with $B$ are constant and vanish on average as $N$ grows. ∎
:::

With $r=10\%$ and three layers, the worst case falls from 27 to $1.1^3 \approx 1.33$. Google's book has the same 10% per client, with growth of 1.1 in one layer, and combines it with a maximum of three attempts per request and with the rule of retrying only in the layer immediately above the one that refused [@cuervo2016].

The proof exposes two cautions that the number 10% hides:

- **The initial balance is multiplied by the number of clients.** With 10,000 processes and $B=10$, there are 100,000 free retries at the start of the outage. If the processes restart together, they get a new balance together.
- **The budget is local.** Each client sees its own failure rate. Nobody sees the sum.

Brooker defends this solution at Amazon and prefers the token balance to the circuit breaker, because the breaker introduces a second mode of operation, hard to test and able to delay recovery [@brooker2019]. The next lesson examines the breaker with the attention it deserves.

## Three careful teams produce twenty-seven calls
The budget and the rule of retrying in a single layer settle the sum. What is left is to decide **which** layer, and there the sum turns into a conversation: whoever gives up their own retries is exposed first. The scene is composite and fictional, with made-up numbers.

At an airport, a bag's tag goes through three systems in a line. The airline's app is Januário's. The terminal's tag service is Florinda's. The gateway that talks to baggage sorting is Edmundo's. Each makes up to 3 attempts. One Thursday, sorting stopped for 4 minutes and stayed down for 50. At the worst moment, each tap by a passenger became 27 calls.

At Monday's meeting, the three show their own configuration. All three are right, seen from close up.

### Why nobody wants to go first
**Januário** answers for the app's rating. There are 40,000 tags a day, and the network between the phone and the terminal fails on 0.5% of them. Without retries, 200 people a day would see an error and have to tap again, some with a child in their arms and a queue behind them.

**Florinda** was called to account last year because her service "brought boarding down". The retries went in the following week. Taking them out looks like undoing the lesson, and with her signature on it.

**Edmundo** is at the end of the line and receives everything. He asks the others to stop, and the others hear someone asking for his problem to be solved with their errors.

By the sum, there is plenty to spare. If an attempt fails 2% of the time on an ordinary day, 3 attempts in **one** place let through 8 in every million. The other 24 are no use on a good day, and on a bad day they are the damage. Even so, for each team alone, taking theirs out is a risk with a name on it, and keeping them is a risk with no owner.

### Does talking change the sum?
This shape, in which each person's careful choice makes everyone worse off, has been studied for decades under the name of social dilemma. Daniel Balliet put together 45 measurements from experiments in which people could or couldn't talk before deciding. Talking raised cooperation a good deal. The effect was large face to face (1.21) and much smaller through written messages (0.46) [@balliet2009].

We read the abstract. These are dilemmas set up for research, not teams who answer to a manager afterwards. Talking doesn't oblige anyone to comply, either. What we can use is the order: **first the conversation, with all three in the same room, and then the document.** Edmundo had been doing the opposite. He had sent three long messages, with correct charts.

### The agreement, and who is left with the loss
| Who retries | Worst case per tap | Who is exposed |
|---|---|---|
| All three, 3 times (today) | 27 | the passengers of every airline, for nearly an hour |
| Only the app, 3 times | 3 | sorting, if many phones retry together |
| Only the tag service, 3 times, with a 10% budget | 3, and 1.1 in a long failure | Januário: 200 people a day tap again |

The three choose the last row, because Florinda is right above whoever refuses and can see every airline. The loss falls on Januário, and the meeting says so out loud. That is why the agreement has something in return. His screen now says "the tag wasn't printed, tap again" instead of "unexpected error". The figure of 200 goes on the dashboard of **all three**. And, if it passes 400 a day for a week, the rule is reviewed, without him having to ask.

Florinda wants one assurance: that the next incident won't be pinned on whoever took retries out because the group agreed to. The minutes carry three signatures. Edmundo accepts a cost he wasn't expecting: refusing early and answering clearly, instead of letting the request expire in the queue. That is three weeks' work for the team that had arrived as the victim.

The agreement is fragile at one point. If a fourth airline arrives with its own retries, nobody there will notice. They add a test, every month, that takes down a pretend sorting system and counts the calls.

::: exercicio Ask someone to give up their own defence
You need another team to remove its retries. For them, ordinary days get a little worse, and the gain shows up on a bad day that may never come. Write the opening of the conversation, in up to six sentences.
:::
::: solucao
One version: "Januário, your three attempts make sense on their own, and so do mine. Together with Florinda's, they become 27 on the day sorting stops. I propose that only one layer retries, and that it isn't yours. That costs you some 200 people a day tapping again, and I want that number on my dashboard too. On my side, I'll start refusing early, with an answer your app can explain. What else would break for you that I'm not seeing?"

**Marking, from 0 to 5.** Recognises that the other person's defence is reasonable (1). Shows the joint effect, with a number (1). States the price that falls on them, without leaving them to find out (1). Brings what you will change too (1). Asks something that may alter the proposal (1).
:::

**One step up.** A principal multiplies the attempts of every layer and takes the people, not the chart, into the same room. A director notices what each area reaps: she holds each manager to account for the error of **their** stage, and so each defended themselves with what was at hand. The 27 calls are the exact product of what she asked for. The number missing from all three appraisals is the same one: how many bags left with a tag.

## A queue that fits the deadline never works for someone who has left
The simulation showed that dropping what has expired saves the system. There is a way to get almost the same effect without checking the clock of each request.

::: lema Queue bounded by the deadline
A service works in order of arrival, finishes $\mu$ requests a second at a constant pace, and refuses whoever arrives when there are already $Q$ requests in the system. If $Q \le \mu\tau$, every accepted request finishes within $\tau$ seconds.
:::

::: demonstracao
Whoever is accepted finds at most $Q-1$ requests ahead. Counting its own, there are at most $Q$ services, which take at most $Q/\mu \le \tau$. ∎
:::

Apply it to the example of Isaacs and others: a capacity of 10 a second and a deadline of 5 seconds, so $\mu\tau=50$. With a queue of up to 150, the system they simulate stays stuck after a spike. With a queue of up to 35, it returns [@isaacs2025, pp. 174-176]. A larger queue looks more generous and is what allows the collapse: it accepts requests that will only be served once nobody wants them.

The lemma assumes a constant pace. If the service becomes slower under load, $\mu$ falls precisely when it matters, and the bound has to be worked out with the bad capacity. Making the producer slow down is the subject of the lesson on back pressure.

## The deadline has to travel with the request
Each layer that invents its own deadline may work for a request that has already been abandoned. Google's book gives a case with numbers: A calls B with 10 seconds; B takes 8 to start and calls C with a fixed 20 seconds; C takes the request off the queue after 5 and believes it has 15 left, when the original client gave up 3 seconds ago [@ulrich2016]. With the deadline propagated, C would know that 2 were left and would drop it.

In the vocabulary of the model, propagating the deadline reduces $c$. The bottom layer, usually the most expensive, is the one that gains most.

## When a server falls, the sum is a division
The other mechanism, propagation, also fits in one line.

::: teorema Serial fall of identical servers
A service has $N$ identical servers, a total load split evenly and utilisation $\rho$ on each. A server falls when it receives more than its capacity. If $m$ fall at the start, the rest hold when $m \le N(1-\rho)$. If $m > N(1-\rho)$, all of them fall.
:::

::: demonstracao
The total load, in units of one server, is $\rho N$. With $k$ alive, each receives $\rho N/k$. If $N-m \ge \rho N$, each receives at most 1 and nothing changes. Otherwise some server falls, $k$ goes down, and the load per server rises. The condition for stopping, $k \ge \rho N$, was already false and moves further away with each fall. The process ends at zero. ∎
:::

```python rodar
def cascade(servers, utilisation, lost):
    load = servers * utilisation
    alive = servers - lost
    while alive and load / alive > 1:
        alive -= 1
    return alive


for utilisation in (0.70, 0.80, 0.90, 0.95):
    print(
        f"utilisation {utilisation:.0%}:",
        *(f"lose {m} -> {cascade(10, utilisation, m)} alive;" for m in (1, 2, 3)),
    )
```

The theorem also explains why the return is hard. To switch back on, you need $\rho N$ servers ready **at the same time**. If they return one by one, the first receives the load of all and falls. Hence the recipe of admitting a small fraction of the traffic, waiting for most of them to be healthy and increasing little by little [@ulrich2016].

A health check that is too strict speeds this process up. If a server slowed by overload is taken out of the balancer, $k$ goes down by the system's own decision. Google's book recommends separating two questions: "does the process respond?", which matters to whoever restarts machines, and "can it serve this kind of request now?", which matters to whoever distributes traffic. In an incident, switching the first one off for a while may be what lets the system settle [@ulrich2016].

## The return is a spike too
When the service comes back on, all the clients reconnect. If there are $K$ clients, each with one reconnection request, and the spare capacity is $\mu-\lambda$ a second, spreading the reconnections evenly over a window $W$ avoids a new queue only if:

$$ \frac{K}{W} \le \mu - \lambda \quad\Longrightarrow\quad W \ge \frac{K}{\mu-\lambda} $$

With 50,000 clients and spare capacity of 200 a second (invented numbers), the minimum window is 250 seconds. A random wait between 0 and 30 seconds looks prudent in the client's code and packs in eight times more than fits. The size of the window depends on how many clients exist, a number the client does not know. The service does, and it can state it in the refusal. Google Cloud's report of June 2025 describes this second wave: the original defect had already been worked around, and the simultaneous return of the tasks overloaded the database [@gcp2025].

## Uneven networks fall in a different way
Physics studied the same question in uneven networks. In the model of Motter and Lai, each node has a capacity proportional to its initial load, and when a node falls the paths are redistributed. A global cascade happens when the load is very uneven and the lost node is one of the most loaded [@motter2002]. Buldyrev and others show that two networks that depend on each other are more fragile than either alone: two random interlinked networks break up completely with an average number of links per node below 2.445, against 1 in an isolated network [@buldyrev2010]. These are models of connectivity and shortest paths, not of services with deadlines and retries. What we can use is the question: which of your services depend on each other, in a circle, in order to come back?

# quebre
## The short example heals by itself, and that is information
In the short lesson's code nobody retries. By the theorem, with $n=1$ there is no second regime, and the system has to return. Run for longer, it does: the excess left 1,000 requests in the queue, the spare capacity is 10 a second, and useful replies only reappear at second 78, when the wait falls to two seconds.

```svg alt="Chart of useful replies per second over a hundred seconds: 100 a second until second 4, zero from second 4 to 77 and a climb back between seconds 78 and 87" legenda="Useful replies per second in the short example, without retries. The red band is the excess, which lasts 5 seconds. The zero lasts over a minute, and then the service returns unaided."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><rect x="50" y="30" width="16" height="150" fill="#fb8b8b" opacity=".45"/><path d="M50 26V180H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M50 60H62.8V178H296L329 60H336L342 72H380" fill="none" stroke="#34d399" stroke-width="4"/><text x="44" y="65" font-size="15" fill="#e6edf3" text-anchor="end">100</text><text x="44" y="184" font-size="15" fill="#e6edf3" text-anchor="end">0</text><text x="72" y="44" font-size="15" fill="#fb8b8b">excess</text><text x="180" y="166" font-size="16" fill="#facc15" text-anchor="middle">no useful reply</text><text x="50" y="202" font-size="15" fill="#e6edf3" text-anchor="middle">0 s</text><text x="296" y="202" font-size="15" fill="#e6edf3" text-anchor="middle">78 s</text><text x="370" y="202" font-size="15" fill="#e6edf3" text-anchor="middle">100 s</text><text x="210" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">time since the excess began</text></svg>
```

The distinction changes the decision during the incident. A queue that is draining calls for patience or for clearing out. A loop that sustains itself calls for shedding load or changing the policy, because waiting does not solve it. To tell them apart, work out the spare capacity: if the total work arriving, **counting the retries**, is below the capacity, the queue drains in the time given by queue divided by spare capacity. If it is above, it never drains.

## Four incidents, the same pattern
The reports below were published by the companies themselves. The reading into trigger, sustaining effect and exit belongs to this lesson.

| Incident | Trigger | What sustained it | What took it out of the state |
|---|---|---|---|
| DynamoDB, September 2015 [@aws2015] | A brief network interruption | Servers asked for partition lists that had grown; the reply missed the deadline, and they asked again | Pausing the requests to the metadata service in order to add capacity |
| AWS internal network, December 2021 [@aws2021] | An automatic capacity increase caused a surge of connections | Delays produced more connections and retries | Moving DNS traffic away, isolating the largest sources, disabling heavy services and adding network |
| Google Cloud, June 2025 [@gcp2025] | An empty field brought down the control service in every region | On the way back, the tasks restarted together and overloaded the database they depended on; randomised back-off was missing | Limiting the creation of tasks; up to 2 h 40 min in the largest region |
| EC2, October 2025 [@aws2025] | The failure of DynamoDB, on which a manager of servers depended | There were so many leases to renew that they expired before finishing, and went back to the queue | Limiting intake and restarting machines selectively, which emptied the queues |

Three details are worth more than the summary. In 2015, the team could not **add capacity** because the request to do so went through the overloaded service. In 2021, the congestion affected monitoring as well, and the operators worked from logs. In 2025, the company reports that there was no established recovery procedure for that situation. The way out depends on parts that the cascade also hits, and has to be designed beforehand.

## What the largest survey allows us to say
Huang and others read hundreds of public reports. Among the cases they identified as metastable, retries sustained more than half, about 45% of the triggers came from engineering errors (configuration, new code, latent defect), and direct load shedding was used in more than 55% of the recoveries. At AWS, at least 4 of 15 major outages in a decade would have this cause [@huang2022, pp. 73-76].

::: limite How to read these numbers
- The source is voluntary reports. Companies that do not publish are left out, and so are small incidents.
- The classification uses the authors' judgement, and they mark the cases in which information was missing. The count varies within the paper itself: the abstract speaks of 22 failures, and section 2 of 21.
- Percentages over about 20 cases change a lot with one more case. They say that retries are common as a sustaining effect, not that they account for half the outages in the world.
:::

## Cutting by half can cost more than cutting everything
Faced with a stuck queue, the human reaction is to cut a little, so as to harm fewer people. The model shows when this turns out dearer.

::: teorema When the cut has to be deep
There are $Q$ requests in the queue, $\Lambda$ attempts arrive per second, retries included, and the capacity is $\mu$. The fraction $s$ of arrivals is refused until the queue empties. If $\Lambda>\mu$, the queue only empties with $s\Lambda > \Lambda-\mu$, and the total of refusals until then **falls** as $s$ rises.
:::

::: demonstracao
Let $x=s\Lambda$ be the refusal rate and $e=\Lambda-\mu>0$ the excess. The queue falls by $x-e$ a second, which requires $x>e$, and the time to empty is $Q/(x-e)$. The refusals add up to $R(x) = Qx/(x-e)$. The derivative is $R'(x) = -Qe/(x-e)^2 < 0$. So refusing more per second results in fewer refusals overall. ∎
:::

An example: $Q=60000$, $\Lambda=550$, $\mu=500$. Refusing 100 a second, the queue takes 20 minutes and there are 120,000 refusals. Refusing 550, it takes 2 minutes and there are 66,000. The partial cut refuses almost twice as many.

The theorem leaves out three things that favour the smaller cut: warming up caches and connections after a total cut, the fact that refused people come back, and the difference in importance between requests. It also assumes that serving the old queue is worthwhile. If it has already expired, it is better to delete it, and the draining time disappears. When $\Lambda<\mu$, the result is reversed: with no cut at all the queue drains, and every cut is an extra refusal.

## What to measure in order to see the loop
The usual dashboards show requests per second and errors. Neither separates new work from repeated work. Four measures do, and the list belongs to this lesson, supported by the sources indicated.

| Measure | What it reveals | Danger sign |
|---|---|---|
| Attempts divided by new requests | The current amplification | It rises and does not come down after the trigger |
| Replies within the deadline divided by services done | The waste | It falls while the processor is busy |
| **Smallest** queue wait in a window | Whether the queue ever emptied | The minimum stays high for the whole window |
| Current load divided by the safe load $\mu/(nc)$ | The distance from the vulnerable band | Greater than 1 on an ordinary day |

The third comes from Bronson and others, who find it effective for separating a spike from persistent overload: a large queue that reached zero at some point is only a spike [@bronson2021, p. 224]. The fourth is the only one that warns you **before** the incident.

## Ordinary load tests hide the problem
Schroeder, Wierman and Harchol-Balter separate two kinds of load generator. In the **closed** one, a fixed number of users only sends the next request after receiving the previous one. In the **open** one, requests arrive without waiting for anybody. For the same load, the mean response time of the open one can be ten times larger or more [@schroeder2006, p. 2].

The consequence for this lesson is direct. With 200 closed users, there are never more than 200 requests in progress, so the queue does not grow without limit and the storm does not appear. The test passes, and production, where new people keep arriving, goes down. To look for metastability, use an open load, apply a trigger, **remove it** and keep measuring. What you observe is the return, not the peak.

Even so, a test at a smaller scale guarantees nothing. The strength of the loop depends on constants that change with size, and Bronson and others warn that a small test gives little confidence [@bronson2021, p. 224].

## Every remedy has a dose and a side effect
- **Serving the newest first** saved the simulation. The price is unfairness: whoever arrived at the worst moment may never be served. It suits screens, not a queue of payments.
- **Giving priority to first attempts** is what telephony already did and what Bronson and Farahbakhsh recommend. It requires the request to say honestly that it is a retry, and every resource to respect the priority. Bronson and others tell of a system with sophisticated priorities that went down all the same, with amplification of more than 100 times [@bronson2021, p. 224].
- **Suppressing retries when the overload lasts** is RetryGuard's proposal. In its tests with insufficient capacity, AWS policies made from 0.52 to 2.09 retries per request and the rejection rate stayed around 19% in all of them, with or without retries [@tavori2025, p. 2]. In that condition, the retries bought nothing. The work is still a preprint, evaluated by its own authors.
- **Configuring once and forgetting** is the habit that Sedghpour's thesis, at Umeå University, advises against: fixed settings for retries and breakers do not keep up with changing load, and he proposes controllers that adjust them automatically [@sedghpour2023]. The solution raises another question, because a controller is also a feedback loop.

Brazilian research shows why it is risky to generalise. Costa and others, at the University of Fortaleza, conclude that retrying can reduce contention for external resources more than the circuit breaker does [@costa2022]. Aderaldo and Mendonça tested more than 100 configurations and saw that increasing the waits or the number of attempts reduces response time and increases execution time, with a stronger effect the higher the failure rate [@aderaldo2023]. These are controlled experiments with failures at a set rate. The abstracts do not mention collapse through saturation, so they do not contradict what we have seen: they deal with another region of the map, the one where retrying helps.

# agora
## Exercises
::: exercicio Count what the dashboard shows
A service has 2 layers with up to 4 attempts each. Work out the calls per tap with 5% of failures and with 100%.
:::
::: solucao
By the layers theorem, $n^L = 16$. With $f=0.05$, $A=(1-0.05^{16})/0.95 \approx 1.053$. With $f=1$ it is 16. On an ordinary day the excess is 5%, the same as with a single layer.
:::

::: exercicio Find the safe load
The service can take 1,200 requests a second. Each request makes up to 3 attempts, and the service works to the end even for those who gave up. Today 700 arrive. Is it in the vulnerable band? And if the waste falls to 0.3?
:::
::: solucao
With $c=1$ and $n=3$, the safe band goes up to $1200/3 = 400$. At 700, it is vulnerable: a strong enough trigger can trap it. With $c=0.3$, the limit rises to about 88%, or some 1,050 a second, and 700 is on the safe side. The limit is the model's. Use it to know which side to look at, and confirm with a test that removes the trigger.
:::

::: exercicio Draining or stuck
There are 60,000 requests in the queue. The capacity is 500 a second. 300 new ones arrive per second, and retries add another 150. How long does it take to empty? And if the retries are 250?
:::
::: solucao
In the first case the spare capacity is $500-450=50$, and the queue takes $60000/50 = 1200$ seconds, 20 minutes. In the second, 550 arrive for a capacity of 500, and the queue grows. Here you have to shed load, prevent retries or clear the queue. In both, if the clients' deadline is a few seconds, clearing the queue helps, because almost everything in it has already expired.
:::

::: exercicio A budget with many clients
There are 5,000 client processes, each with a maximum balance of 20 retries and earnings of 10%. The service receives 2,000 new requests a second. How many retries can there be in the first minute of a total outage? And in each minute after that?
:::
::: solucao
In the first minute, up to $5000\times 20 = 100000$ from the balance, plus 10% of $2000\times 60 = 120000$, which gives 12,000. The total is up to 112,000, almost as many as the new requests. The load almost doubles. After that, at most 12,000 a minute, 10%. The budget limits a long failure, but the start depends on the balance. With a maximum balance of 2, the first minute would have up to 22,000.
:::

::: exercicio Try back-off where it works
With this lesson's program, compare `simulate(0.5, 3, backoff=3000, steps=20000)` and `simulate(0.8, 3, backoff=3000, steps=20000)`. Explain the difference using the back-off theorem.
:::
::: solucao
At 50% load the result is 100%, and at 80% it is 0%. Waits of 5 and 10 minutes postpone the attempts. While they are postponed, only the new requests arrive, plus part of the retries. At 50% load the spare capacity is large, and the queue empties before the postponed retries pile up. Without a queue, new requests get through at the first attempt, and the loop comes undone. At 80% the spare capacity is too small, and the rate reaches $3\times 0.8 = 2.4$ times the capacity.
:::

::: exercicio Qualifying level: priority for first attempts
In the lesson's model, suppose that the service always serves first attempts before retries and completes them within the deadline whenever there is capacity for them. Show that, with $\lambda<\mu$, there is no collapsed regime, whatever $n$ is. Then say which practical assumption holds up the proof and how it fails.
:::
::: solucao
First attempts arrive at the rate $\lambda<\mu$ and never wait for retries. From their point of view, the service is a queue without retries, with spare capacity $\mu-\lambda>0$. Any build-up of first attempts left by the trigger is finite and drains. From then on, every first attempt finishes within the deadline, so no new request produces a retry. The pending retries are finite in number, at most $n-1$ per old request, and the spare capacity consumes them or they expire. The state with $f=1$ would require first attempts failing for ever, which we have ruled out. So it is not a regime.

The assumption is that the priority holds in **every** resource the request uses and that no first attempt waits for old work in progress. It fails when reading from the network, memory or connections are spent before the priority is consulted, when the client does not mark the retry, or when first attempts alone exceed $\mu$, as in the loss of a cache.
:::

## A research plan for a few weeks
**Question.** Does the boundary predicted by $\mu/(n c)$ appear in a real service, and how far does it move when the service time varies?

**Method.** Set up a local service with a fixed number of workers and a random service time, with a seed. Use an open load generator, with configurable deadline and retries. For each combination of load and attempts, warm up, apply a trigger of fixed duration, remove it and observe for at least ten times the duration of the trigger. Repeat each point with several seeds. Measure $c$ separately, from the time spent on expired requests.

**Data.** A map of load by attempts, with the fraction of runs that returned and the time to return.

**Threats to validity.** Generator and service on the same machine compete for the processor. "It did not return" depends on how long you waited. A fixed service time produces a boundary that is too sharp. What would change the conclusion: persistent collapse at loads well below $\mu/(nc)$, a sign of a loop the model does not include, such as memory or garbage collection.

# lembrar
## What nobody yet knows how to do well
::: aberto Predict beforehand, instead of explaining afterwards
**Situation.** Bronson and others left systematic prevention as an open problem in 2021 [@bronson2021]. In 2025, Isaacs and others write that the gains in recognising and reproducing these failures have not yet reached prediction. They propose a chain of tools, from mathematics to the real test, and say that fitting the abstract model to data is work in progress [@isaacs2025, pp. 172, 177].

**How to investigate.** *Question:* does a model fitted with data from normal days get right which side of the boundary the service is on? *Method:* fit with half the data, predict, and test with triggers in an isolated environment. *Data:* hits and misses per configuration. *Threat:* normal days do not show the cost of a failure, which is precisely $c$. *What would change the conclusion:* erring often on the optimistic side.
:::

::: aberto Loops that do not look like overload
**Situation.** Farahbakhsh and others describe oscillation without the usual symptoms and propose proving that the system stabilises from any state left by a shock. They themselves leave open whether every self-stabilising system can be described by the functions they use, and treat the method as a first step [@farahbakhsh2026, pp. 2, 5]. The work is a preprint.

**How to investigate.** *Question:* how many pairs of common components (balancer and health check, autoscaler and retries) have actions that destabilise one another? *Method:* list, for each pair, what each one writes and the other reads, and simulate a shock. *Data:* pairs with a cycle, and which of them produce a persistent failure. *Threat:* the list depends on who reads the code. *What would change the conclusion:* frequent cycles that hardly ever cause failure, which would make the criterion of little practical use.
:::

::: aberto How much to cut, and for how long
**Situation.** Shedding load is the most used way out, and Huang and others note that, without understanding the loop, it is hard to know how much to cut, which prolongs recovery [@huang2022, p. 80]. Alvaro and others calculate return times in models of a server with a queue and retries, including with intake throttling [@alvaro2025].

**How to investigate.** *Question:* which sequence of cuts minimises the requests lost until full return? *Method:* compare a total and short cut, a partial and long cut, and a gradual increase, in this lesson's simulator and then in a local service. *Data:* requests lost and time to return. *Threat:* the simulator has no cold cache or connections to rebuild, which penalise the total cut. *What would change the conclusion:* the cost of warming up exceeding the gain of emptying the queue in one go.
:::

## Vulnerable does not mean badly designed
The most uncomfortable conclusion of this lesson is economic. With three attempts and total waste, safe operation uses a third of the capacity, and the other two thirds look like idle money. Bronson and others acknowledge that many systems run in the vulnerable band for efficiency, and point to a perverse incentive: optimisations that only hold in the common case, such as a better cache, free up machines and **widen** the distance between the normal load and what the system can bear without them [@bronson2021, pp. 222-225].

Admission control at each stage was already Matt Welsh's thesis in 2002: a well-conditioned service keeps up its performance and refuses the excess, instead of accepting everything and getting worse for everyone [@welsh2002]. The mature choice is not "never be vulnerable". It is to know that you are, to have measured the limit, to have reduced $n$ and $c$ where it costs little, and to have rehearsed the way out. Carlos Aderaldo's thesis, from 2025, is about the measuring: according to its abstract, the space of configurations grows exponentially with services, workloads and failures, and for that reason needs automated evaluation [@aderaldo2025].

## What to take to your next decision
1. Multiply the attempts of all the layers and divide the capacity by the result. Compare it with today's load.
2. Reduce waste before buying machines: refuse early, propagate the deadline, limit the queue to capacity times deadline.
3. Prefer a budget to back-off when the risk is a long failure. Use both when you can.
4. During the incident, separate "the queue is draining" from "the loop sustains itself" by working out the spare capacity.
5. Rehearse the return: how to cut intake, how to increase it little by little, and whether those tools work while the system is down.
