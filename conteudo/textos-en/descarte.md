# ideia
## Goodput is the measure that decides
A full service can be extremely busy and help nobody. That is why the conversation about shedding starts by separating two measures.

::: definicao Throughput and goodput
**Throughput** is how much work passes through the service per second. **Goodput** is the part that finishes correctly and within the deadline of whoever asked.
:::

Amazon's engineering library uses this distinction and describes the ideal test: as the offered load goes beyond capacity, goodput reaches a plateau and stays there, flat [@awsshed2019]. An unprotected service does the opposite. The wait goes past the client's deadline, the work is ready too late, and goodput falls while the processor stays at 100%.

::: definicao Shedding, degradation and admission control
**Admission control** is the decision, at the door, to accept a request or not. **Shedding** is saying no to part of the work to protect the rest. **Degradation** is saying yes with a cheaper result.
:::

The three attack different sides of the same inequality. Overload happens when demand times mean cost exceeds capacity: $\lambda\,\bar c > C$. Shedding lowers $\lambda$. Degrading lowers $\bar c$. Buying machines raises $C$. The list by Meza and co-authors, at Meta, adds a fourth, honest option, doing nothing, with a very high impact on people [@meza2023, p. 609].

## One idea with three origins
**Operating systems.** Mogul and Ramakrishnan showed a computer that, with too many network packets, spends all its time handling interrupts and finishes nothing. It isn't deadlocked, but its throughput goes to zero. They called it *receive livelock* [@mogul1996]. The machine's top-priority work, receiving, was the least useful to people.

**Web servers.** Welsh, in his doctoral thesis at Berkeley, put admission control on each internal queue of the server and turned it into a feedback loop: it measures the 90th percentile of response time and adjusts the intake to stay on target. In the hardest test, the load jumps from 3 to 1,000 clients. Without control, the wait grows without end. With control, there is a small rise and the wait settles [@welsh2002, p. 154-156].

**Automatic control.** Klein, Maggio, Årzén and Hernández-Rodriguez gave continuous degradation a name: *brownout*, the voltage drop that leaves a lamp dim instead of dark. A number between 0 and 1, the dimmer, says how often the optional part of the page is computed. A controller moves it to keep latency on target [@klein2014, PDF p. 1-2].

Notice that each origin chose a signal: cycles spent, a response time percentile, maximum latency. Choosing the signal is half the design, and it returns in the part on the lines.

Welsh adds a distinction from Brewer and Fox that organises the rest. The **harvest** is the share of the data that goes into the reply. The **yield** is the chance of there being a reply [@welsh2002, p. 45]. Shedding spends yield. Degrading spends harvest. On the morning of 11 September 2001, CNN replaced its front page with one that fitted in a single network packet: harvest close to zero to save the yield, and all of it done by hand [@welsh2002, p. 45]. The same passage recalls the limit: many services have no quality knob. "Lower-quality" email means nothing, and refusing is the lowest level it has left.

## Importance is not urgency, and neither of them is cost
Three properties of a request get mixed up in conversation.

| Property | Question | Example that separates them |
|---|---|---|
| Importance | What harm does it do not to serve it? | Paying salaries: high |
| Urgency | How soon does the reply lose its value? | A suggestion while the person types: tenths of a second |
| Cost | How much capacity does it consume? | A one-year report: high |

Google's chapter on overload insists on the first pair with this very example: search suggestions during typing can be shed freely and still demand very low latency. The same text uses four classes of importance and reports that they were enough for almost every service; the class travels with the request and is inherited by the calls it triggers [@forero2016]. WeChat does the same in another form: a table with a few dozen prioritised actions, and everything not in it falls into the lowest class [@zhou2018, p. 6].

The choice of default is a political decision in disguise. At Google, the default for production requests is the second highest class. At WeChat, it is the lowest. The first protects those who forgot to classify. The second makes each team justify its priority.

# imagine
## The building's generator hides three things
The analogy gets the essentials right: the list was made beforehand, and what goes dark was chosen. But the building simplifies what software complicates.

**In the building, switching off is free.** The dark swimming pool uses nothing. A refused request does: someone read the message, checked the identity and wrote the refusal. With enough refusals, refusing becomes the work.

**The pool doesn't insist.** People and programs that are refused try again.

**The staircase light doesn't depend on the party room.** In software, the payment may call a service that another team classed as optional. The list is only worth something if the priority goes with the request to the last service.

# preveja
## What tends to surprise people
We found no study of the guesses people make about the effect of shedding. These are surprises that the sums reveal.

**Shedding at random looks fair and can be disastrous.** If each task needs two calls to the same full service, and it refuses half at random, only a quarter of the tasks come out whole. The authors of WeChat's system call this **subsequent overload** and give this example [@zhou2018, p. 4].

**The median improves when the service gets worse.** With 60% of requests refused in a thousandth of a second, median response time looks wonderful. It is measuring refusals. Amazon warns against mixing the latency of refusals with that of served requests [@awsshed2019].

**Shedding can keep help from arriving.** If new machines come in when the processor passes 70% and shedding starts at the same 70%, the processor never passes it, and no machine comes in. The warning is from the same text [@awsshed2019]; the 70% is our example.

# rodar
## How much it costs to say no
The short program assumes that refusing is free. Let's charge for it. Serving costs 10 ms of processor, and the machine has 1,000 ms per second. Every refusal costs $r$.

::: teorema Refusals eat capacity
If serving costs $s$, refusing costs $r<s$, the capacity is $C$ and $\lambda$ requests arrive per second with $\lambda s>C$, the maximum goodput is $\max\{0,\ (C-r\lambda)/(s-r)\}$. It reaches zero when $\lambda = C/r$.
:::

::: demonstracao
If $g$ are served, $\lambda-g$ are refused, and the spending is $gs+(\lambda-g)r\le C$. Isolating, $g\le (C-r\lambda)/(s-r)$. When $r\lambda\ge C$, the refusals alone consume everything.
:::

```python rodar
def useful(arrive, serve=10, refuse=1, capacity=1000):
    if arrive * serve <= capacity:
        return arrive
    return max(0, (capacity - refuse * arrive) / (serve - refuse))


print("arrivals per second:     100   150   200   500  1000")
for refuse in (0.1, 1, 5):
    line = "".join(f"{useful(c, refuse=refuse):6.0f}" for c in (100, 150, 200, 500, 1000))
    print(f"a refusal costs {refuse:>3} ms: {line}")
```

The last line explains why refusing early matters so much. Whoever refuses after authenticating, reading the body and opening a transaction may spend half the full cost. At twice the load, goodput is zero: the service spends the whole second refusing with great care. Google's chapter reports that ending, an overloaded service with most of its processor spent on refusals [@forero2016].

## When the client holds back too
The way out is not to let the request arrive. In the scheme Google describes, each client keeps, for the last two minutes, how many requests it attempted and how many the service accepted. While attempts are fewer than $K$ times the accepted ones, everything goes through. Beyond that, the client refuses a share locally [@forero2016].

::: teorema A brake in the client creates a floor
If the clients, together, send only up to $K$ times what is accepted, then, for any large enough excess, the service in equilibrium serves $g = C/(s+(K-1)r)$, a value that doesn't depend on $\lambda$.
:::

::: demonstracao
In equilibrium $Kg$ requests arrive: $g$ are served and $(K-1)g$ refused. The spending is $gs+(K-1)gr=C$. Isolating $g$ gives the formula, with no $\lambda$.
:::

With $K=2$, there is one refusal for each request served, which is what Google's text reports [@forero2016]. With $s=10$ and $r=1$, goodput stays at 90.9 a second, with a thousand or a million attempts. Without the brake, a thousand attempts took it to zero. With $K=1.1$ the floor rises to 99, and the price is taking longer to notice that the service has improved, because hardly anyone knocks on the door.

```svg alt="Chart of goodput against arrivals, from 100 to 1000 a second. Without a brake in the client, the line falls straight from 100 to zero. With the brake, it falls to 91 and stays flat." legenda="Horizontal axis: requests arriving per second. Vertical: requests served. Compare the ends of the two lines."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M60 30V210H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M60 60H380" stroke="#32404f" stroke-width="1.5" stroke-dasharray="4 5"/><text x="50" y="65" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><text x="50" y="215" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><path d="M60 60L380 210" stroke="#fb8b8b" stroke-width="4"/><path d="M60 60L92 74H380" fill="none" stroke="#34d399" stroke-width="4"/><text x="376" y="98" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">with a brake: 91</text><text x="176" y="164" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">refusals only</text><text x="60" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">100</text><text x="380" y="234" font-size="15" fill="#a9b7c6" text-anchor="end">1,000 a second</text></svg>
```

## One task, several calls
Now the WeChat case. A task needs $m$ calls to the full service, and all of them must succeed. The service receives twice what it can bear.

```python rodar
def at_random(m, fit=100, gives_up=False):
    tasks = 2 * fit / m
    low, high = 0, 1
    for _ in range(60):
        passes = (low + high) / 2
        calls = tasks * (sum(passes**i for i in range(m)) if gives_up else m)
        low, high = (passes, high) if passes * calls < fit else (low, passes)
    return tasks * passes**m


for m in (1, 2, 3, 4):
    print(
        f"{m} calls: at random {at_random(m):5.1f}, giving up at the first no {at_random(m, gives_up=True):5.1f}, consistent {100 / m:5.1f}"
    )
```

With two calls, chance delivers 25 tasks where 50 would fit. That is the paper's example. If the task gives up at the first no, it leaves room for others, and the number improves to 38. **Consistent** means that whoever was accepted once is accepted the next times. The more calls, the wider the gap: with four, 3 against 25.

```svg alt="Two columns with four tasks of two calls each. In both, four of the eight calls get through. At random, only task 3 has both calls accepted. In the consistent one, tasks 1 and 3 have both accepted." legenda="Each row is a task with two calls. Both sides accept four calls out of eight; count how many rows are complete."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M200 14V246" stroke="#32404f" stroke-width="2"/><text x="100" y="30" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">at random</text><text x="18" y="70" font-size="15" fill="#a9b7c6">task 1</text><rect x="92" y="46" width="40" height="34" rx="6" fill="#34d399"/><path d="M103 64l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="142" y="46" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M154 55l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="18" y="114" font-size="15" fill="#a9b7c6">task 2</text><rect x="92" y="90" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M104 99l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="142" y="90" width="40" height="34" rx="6" fill="#34d399"/><path d="M153 108l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="18" y="158" font-size="15" fill="#a9b7c6">task 3</text><rect x="92" y="134" width="40" height="34" rx="6" fill="#34d399"/><path d="M103 152l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="142" y="134" width="40" height="34" rx="6" fill="#34d399"/><path d="M153 152l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="18" y="202" font-size="15" fill="#a9b7c6">task 4</text><rect x="92" y="178" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M104 187l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="142" y="178" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M154 187l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="100" y="244" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">1 complete task</text><text x="300" y="30" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">consistent</text><text x="218" y="70" font-size="15" fill="#a9b7c6">task 1</text><rect x="292" y="46" width="40" height="34" rx="6" fill="#34d399"/><path d="M303 64l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="342" y="46" width="40" height="34" rx="6" fill="#34d399"/><path d="M353 64l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="218" y="114" font-size="15" fill="#a9b7c6">task 2</text><rect x="292" y="90" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M304 99l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="342" y="90" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M354 99l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="218" y="158" font-size="15" fill="#a9b7c6">task 3</text><rect x="292" y="134" width="40" height="34" rx="6" fill="#34d399"/><path d="M303 152l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="342" y="134" width="40" height="34" rx="6" fill="#34d399"/><path d="M353 152l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="218" y="202" font-size="15" fill="#a9b7c6">task 4</text><rect x="292" y="178" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M304 187l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="342" y="178" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M354 187l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="300" y="244" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">2 complete tasks</text></svg>
```

Priority by class already helps, because the same task carries the same class. What is missing is a tie-break **inside** the class. WeChat uses a number computed from the person's identity: within the same hour, the same people get through in every service. The computation changes every hour, so that luck goes round [@zhou2018, p. 6].

In the authors' tests, with a single call, the methods compared tie. With two, their system's success rate was about 50% above CoDel and SEDA, two methods that look at the queue without knowing about the task [@zhou2018, p. 11]. The test was run by the people who built the system, with business priority held fixed to isolate the effect.

# linhas
## The right order divides value by cost
Line 5 of the program goes through the types by importance. That is optimal if they all cost the same. If they don't, the question becomes a knapsack problem.

::: teorema Optimal shedding with values and costs
Take types $i$ with demand $d_i$, value $v_i>0$ and cost $c_i>0$ per request, and capacity $C$. If fractions are allowed, the choice that maximises total value serves the types in decreasing order of $v_i/c_i$ until the capacity runs out.
:::

::: demonstracao
Suppose an optimal solution that serves some of $j$ and leaves demand of $i$ unserved, with $v_i/c_i>v_j/c_j$. Take from $j$ a small amount of work, $\varepsilon$ units of capacity. That loses $\varepsilon v_j/c_j$ of value. Give the same capacity to $i$ and gain $\varepsilon v_i/c_i$, which is more. The total went up without spending more, against the assumption. So, in an optimal solution, no type receives capacity while another with a higher ratio waits.
:::

The rule seems to settle everything, and it has two serious weaknesses.

**It demands a price on everything.** How many offers are worth one unpaid salary? If the answer is "no number of them", the value is infinite and the right order is **lexicographic**: first everything that is essential, whatever it costs. That is what the short program does. The choice between the two orders belongs to the business, and getting it wrong has consequences: an expensive essential class goes to the back of the queue if someone applies the division without thinking.

**It rewards whoever is cheap.** A cheap, high-volume type with modest value can occupy everything.

When cheap versions exist, the same idea holds for **increments**. First you buy the cheap version; then, if there is room, the difference up to the full one. This is optimal as long as each increment yields less per unit than the one before. The values below are invented.

```python rodar
steps = [
    ("pay", 60, 1.0, 10.0),
    ("cheap balance", 80, 0.25, 2.0),
    ("cheap offers", 90, 0.1, 0.2),
    ("full balance", 80, 0.75, 0.5),
    ("full offers", 90, 0.9, 0.3),
]
free, value = 100.0, 0.0
for name, demand, cost, gain in sorted(steps, key=lambda p: -p[3] / p[2]):
    amount = min(demand, free / cost)
    free -= amount * cost
    value += amount * gain
    print(f"{name:<14} yields {gain / cost:5.2f} per unit: {amount:5.1f} of {demand}")
print(f"value {value:.0f}; full pay and balance, with no cheap version: {60 * 10 + 40 * 2.5:.0f}")
```

Offers in the cheap version go ahead of the improvement to the balance. Nobody is left without a reply, and 14 people still receive the full balance. Degradation done well isn't a plan B: it changes the optimal order.

## Keeping a place for whoever hasn't arrived yet
The knapsack assumes you know the demand of the whole second. At the door, requests arrive one by one. Accepting an offer now may take the place of the payment that arrives in a moment. How many places should be left empty on purpose?

::: teorema Reservation by thresholds
A service has $c$ places and no queue. Type $j$ arrives as a Poisson process of rate $\lambda_j$ and is worth $v_j$ when accepted. Every type holds its place for an exponential time with the same mean $1/\mu$. The rule that maximises the mean value per second gives each type a threshold: accept type $j$ while fewer than $t_j$ places are occupied, with larger thresholds for more valuable types.
:::

::: demonstracao
Let $g$ be the highest mean value per second and $\Delta_n$ how much of the future is lost by going from $n$ to $n+1$ occupied places. It pays to accept type $j$ in state $n$ when $v_j>\Delta_n$. The optimality equation of this kind of problem says that, in each state, the gain from arrivals plus the relief from departures equals $g$:

$$ g = S(\Delta_n) + n\mu\,\Delta_{n-1}, \qquad S(x)=\sum_j \lambda_j\max(v_j-x,\,0) $$

The function $S$ falls when $x$ grows, as long as it is positive. In the empty state, $S(\Delta_0)=g\le\sum_j\lambda_jv_j=S(0)$, so $\Delta_0\ge0$. Suppose $\Delta_{n-1}\ge\Delta_{n-2}\ge0$. Then $n\mu\Delta_{n-1}\ge(n-1)\mu\Delta_{n-2}$, and the equation forces $S(\Delta_n)\le S(\Delta_{n-1})$, that is, $\Delta_n\ge\Delta_{n-1}$. The cost of occupying one more place grows with occupancy. So each type is accepted up to the point where $\Delta_n$ reaches $v_j$, and never again after it. Whoever is worth more goes further.
:::

The result has been known for decades in telephony as **trunk reservation**. Wu and Ayhan attribute the proof for several types, with no holding cost and no abandonment, to Lewis and co-authors [@wuayhan2025, p. 2]. The version above is the lesson's. The program looks for the best threshold by trial, with 40 places, a payment worth 10 and an offer worth 1.

```python rodar
def outcome(offer_limit, places=40, payment=20, offer=30):
    weight = [1.0]
    for n in range(places):
        enters = payment + (offer if n < offer_limit else 0)
        weight.append(weight[-1] * enters / (n + 1))
    chance = [p / sum(weight) for p in weight]
    accepts_payment = 1 - chance[places]
    accepts_offer = sum(chance[:offer_limit])
    value = payment * 10 * accepts_payment + offer * 1 * accepts_offer
    return value, 1 - accepts_payment, 1 - accepts_offer


best = max(range(41), key=lambda t: outcome(t)[0])
for name, limit in (("no reservation", 40), ("no offers", 0), ("best threshold", best)):
    value, refused_p, refused_o = outcome(limit)
    print(
        f"{name:<14} offers up to {limit:>2}: value {value:.0f}, refuses {refused_p:.1%} of payments and {refused_o:.0%} of offers"
    )
```

Reserving **five** places in 40 takes the refusal of payments from 25% to 1% and still accepts almost half the offers. The value goes from 173 to 212, and also beats a total ban on offers. It is priority at arrival, for those who can't expel whoever is already in. The lesson [aula:breaker] uses the same model to decide caps per dependency.

**Where the rule breaks.** Wu and Ayhan include what happens in any service with a deadline: whoever waits may give up, and giving up has a cost. The single threshold is no longer optimal. The optimal policy now has two thresholds per type, a minimum and a maximum, and in some of the cases tested the best single-threshold rule does badly [@wuayhan2025, p. 1, 4 and 8]. The intuition is ours: with a queue and abandonment, a fuller system empties faster, and the cost of occupying one more place no longer only grows. In the proof above, it is the term $n\mu\Delta_{n-1}$ that loses its shape.

## Whoever is at the bottom may never be served
Strict priority promises nothing to the end of the list. With 60 payments and 80 balances for 100 places, offers receive zero, today and at every peak. This is called **starvation**. Sometimes it is the intention. It becomes a defect when the low class has work that piles up and one day turns urgent, such as a report with a legal deadline.

Three answers, with different costs:

1. **A floor.** Reserve a fraction $\varphi$ for the low class. The essential one only loses if it needs more than $1-\varphi$ of the capacity. With 60 payments in 100 places, a floor of 10% costs them nothing.
2. **Adjustable strictness.** Teixeira, in a thesis at the University of São Paulo on web servers with classes, proposes a priority mechanism that adjusts how strict the order is according to the load, and concludes that admission control remains fundamental to stability [@teixeira2004].
3. **Consumption accounts.** Serve first whoever has received least work so far. This is the fair queueing family, which returns below with language models.

Within a single class, starvation has another name: bad luck. Compare two rules for a four-hour peak in which 30% of people are refused, out of a million. With one fixed draw per person, the same 300 thousand are left out for all four hours. With the draw repeated each hour, as at WeChat, those left out for all four hours are $0.3^4$, or 0.81%: 8,100 people. The mean number of refusals is identical. Breakwater, for its part, admits that it favours the clients it is already serving when there are fewer credits than clients [@cho2020, p. 311]. It is efficient, and it is the technical version of "whoever is in stays in".

## What priority guarantees to those at the top
Is the essential class protected even if the excess is tenfold? On one condition, yes.

::: teorema The top class's wait doesn't depend on the excess
In a server that serves one request at a time, without interrupting one that has started, with Poisson arrivals and exponential service of mean $s$ for all, the highest class, with rate $\lambda_1$ and $\lambda_1s<1$, waits on average at most $s/(1-\lambda_1s)$, however large the arrivals of the others.
:::

::: demonstracao
An arrival of the top class waits for two things: the end of the service in progress and the members of its class already in the queue. The service in progress, if any, still lasts $s$ on average, because the exponential has no memory. By Little's law there are on average $\lambda_1W_1$ members in the queue, and each costs $s$. So $W_1\le s+\lambda_1sW_1$, and isolating gives $W_1\le s/(1-\lambda_1s)$. Equality holds when the server never stops.
:::

With 60 payments a second at 10 ms each, that is a 25 ms mean wait, with 230 or with 2,300 requests at the door. The program checks it with a draw from a fixed seed.

```python rodar
import random
from collections import deque


def payment_wait(with_priority, requests=100_000):
    draw = random.Random(3)
    arrivals, clock = [], 0.0
    for _ in range(requests):
        clock += draw.expovariate(230)
        arrivals.append((clock, draw.random() < 60 / 230))
    top, others, now, total, counted, i = deque(), deque(), 0.0, 0.0, 0, 0
    while i < requests:
        while i < requests and arrivals[i][0] <= now:
            moment, payment = arrivals[i]
            (top if payment and with_priority else others).append((moment, payment))
            i += 1
        if not top and not others:
            now = arrivals[i][0]
            continue
        moment, payment = (top or others).popleft()
        if payment:
            total += now - moment
            counted += 1
        now += draw.expovariate(100)
    return 1000 * total / counted


print(f"with priority: {payment_wait(True):.0f} ms mean wait (formula: 25)")
print(f"single queue: {payment_wait(False) / 1000:.0f} s mean wait, and rising")
```

The condition $\lambda_1s<1$ is the whole policy in one symbol. If everything becomes essential, it is broken, and the guarantee is gone. And the proof assumes that the top class competes only for the server. If it also needs a database lock held by a low-priority request, it waits for that request.

## Which signal says it is full
Zhou and co-authors defend **mean time in the queue** against response time and against processor use. The argument is about cause. Response time includes the services you call: if one of them slows down, you look overloaded without being so. Time in the queue depends only on your own capacity to cope [@zhou2018, p. 5]. They measured it: with response time as the signal, shedding began at 630 requests a second; with time in the queue, only at 750 [@zhou2018, p. 10]. The difference is work refused for nothing. At WeChat, the limit is 20 ms in the queue, for a 500 ms deadline [@zhou2018, p. 5].

| Signal | For | Against |
|---|---|---|
| Processor use | Always available | High doesn't mean late; it doesn't see waits for disks or locks |
| Response time | It is what the person feels | It blames you for other people's slowness |
| Time in the queue | It measures your own excess | It needs a visible, measured queue; in asynchronous code it may be hidden |
| Requests in progress | Cheap to count | The right limit changes when the time of each request changes |

Google reports another choice, also local: the number of active threads compared with the processors available, smoothed over time to ignore short spikes [@forero2016]. The disagreement with WeChat is smaller than it looks. Both reject signals that depend on another service.

The first row of the table has a concrete reason: measuring capacity in requests per second misleads, because the cost of each request changes with time and with the version of the program. The same chapter recommends measuring in resources, and says the team learned this the hard way [@forero2016].

## Adjusting without oscillating
The admission limit has to move. WeChat's goes down fast and up slowly: with overload, the next window accepts 5% less than the current one accepted; without overload, the target rises by 1% of what arrived. The window is one second or 2,000 requests, whichever comes first [@zhou2018, p. 8]. The asymmetry is prudence: accepting too much costs more than refusing too much.

Brownout follows control theory. With cost $c_0$ for the mandatory part and $c_1$ for the optional one, the ideal dimmer in steady state would be

$$ \Theta = \min\left\{1,\ \max\left\{0,\ \frac{C/\lambda-c_0}{c_1}\right\}\right\} $$

Klein and co-authors don't use this sum, because $C$ and the costs change and aren't known. They model latency as proportional to the dimmer, with a factor estimated while the program runs, and prove that the controller converges for that model [@klein2014, PDF p. 3-4]. The change to the two test systems took fewer than 170 lines in each [@klein2014, PDF p. 5].

::: teorema How wrong the controller may be
In their model, the next latency is $\alpha\Theta$, and the controller corrects $\Theta$ by adding $(1-p)/\tilde\alpha$ times the distance to the target, with $0<p<1$ and $\tilde\alpha$ the estimate of $\alpha$. If $\alpha=\tilde\alpha\,\delta$, the latency converges to the target when $0<\delta<2/(1-p)$.
:::

::: demonstracao
Let $e_k$ be the distance to the target at step $k$. The correction changes the latency by $\alpha(1-p)e_k/\tilde\alpha=\delta(1-p)e_k$, towards the target. So $e_{k+1}=[1-\delta(1-p)]\,e_k$. The error vanishes when the factor in brackets lies between $-1$ and $1$, which is equivalent to $0<\delta<2/(1-p)$.
:::

The number $p$ buys safety with slowness. With $p=0.9$, the estimate may be 20 times wrong; with $p=0.5$, four times. The price showed in the test: when the number of users suddenly quadrupled, the fast controller took 22 seconds to adjust, and the cautious one 66 [@klein2014, PDF p. 5 and 8]. The tests ran on one machine, with simulated users and a revenue value assigned by assumption: 1 per page and another 0.5 for the recommendation.

Welsh's controller is a different animal. It adds to and multiplies the admission rate with parameters found by trial, and the author himself warns that there is no guarantee that they are the best [@welsh2002, p. 149-150]. At 62 times the capacity, it kept its 1-second target by refusing 70% to 80% of requests [@welsh2002, p. 152-157]. One has a proof about a simplified model. The other has a measurement with no proof. Neither has both.

The guarantee is the model's. A real system has a delay between moving the dimmer and seeing the effect, and several dimmers watching one another. Luz, in a master's dissertation at the University of São Paulo, attacks a point that common tests ignore: capacity measured under a constant load doesn't hold during a transition, when the effort required may exceed what was seen in steady state. The proposal is to measure the response to sudden changes and use that to set admission [@luz2014].

# quebre
## Making everything a priority
The most common way to lose shedding isn't technical. Each team has a sincere reason to be essential. The condition in the previous part gives an objective defence: the sum of essential demands at the peak must fit the capacity with room to spare. Google writes it as an obligation: services should have capacity for all the expected traffic of the two highest classes [@forero2016]. Whoever wants to join the top class pays the machine bill. The discussion moves from "who is important" to "who has reserved".

## Who the person behind the dropped request is
Whoever reserved gets in, and whoever has no means to pay for the reservation stays out. That rule works between teams in the same company. When the request comes from people outside it, someone has to say who "the low class" is while looking them in the face. The scene is composite and fictional, with made-up numbers.

A food bank takes orders online on Mondays at 8 am. There are 240 at once, and the system can only process 100 before the lorries leave with the fresh food. The rest wait until Tuesday, with whatever is left. Amaro, who looks after the system, applied this lesson's rule: value divided by cost. Each order costs nearly the same to process, so he sorted by **kilos**. The dashboard improved that same week.

There are 40 large organisations, averaging 700 kg, and 200 small ones, from 30 to 90 kg. The 40 large ones get in, and so do the 60 largest of the small: 32,860 kg, 82% of everything ordered. That leaves out 140 kitchens. Because the order depends on size, they are **always the same 140**.

One of them is Tomásia's, who makes lunch for 45 people in a church hall. She orders 38 kg. For seven Mondays she has been told "try again later", and for seven Mondays she has tried. The program calls her a "low-value request".

### Nobody decided this, and everybody helped
**Gildo**, in logistics, is measured by kilos delivered. Fresh food that doesn't go out spoils, and one full lorry to one place costs less than ten stops.

**Zoraide**, who visits the kitchens, knew. She said in a meeting that "the small ones are suffering", and the sentence never became a number. She also depends on Gildo for her own deliveries.

**Amaro** solved what he was asked to solve: keeping the system up. He had never heard Tomásia's name. When he does, his first reaction is to defend the sum, which is right. What he chose without noticing was the **value**, when he swapped "lunch" for "kilo".

### When those who receive help to write the rule
Min Kyung Lee and colleagues worked with a similar organisation, which takes food donations to charities. Twenty-three people, among them donors, volunteers, charities and staff, each built their own model of who should receive, and the models voted. Applied to five months of donations already made, the joint rule shared things out better than the manual work. The half of the charities that received least went from about 5% to about 20% of the donations. The distance travelled didn't increase [@lee2019, p. 10, 24 and 25].

The limit is a serious one. It was a test on the past, not a rule in use, and the people the charities serve didn't take part [@lee2019, p. 29]. The weight of the vote was also unequal, by the participants' own choice: 46% for the organisation and 24% for the charities [@lee2019, p. 16]. Taking part doesn't mean being in charge.

### Three rules, and what each one takes away
| Rule | Kilos on Monday | Who is left out |
|---|---|---|
| By kilo (today) | 32,860 | the same 140, every week |
| A draw among the small ones | 31,600 on average | 140 different ones; by bad luck, some 48 go four weeks without getting in |
| Whoever was left out goes first the following week | 31,600 on average | 140 a week, and none for more than four weeks |

The third costs 1,260 kg per Monday, nearly 4%. That is real food, and part of it may spoil. Gildo says so, and he is right to. It also means four more stops per route, with kitchens far from one another.

They choose the third, with three conditions. Gildo's target now has two lines, kilos and kitchens served in the month, because without that he would be punished for following the rule. The refusal now tells the truth: "there was no room today; your kitchen goes in next Monday". And the rule is shown to six kitchens before it takes effect, with Zoraide in the room. One of them points out what nobody had seen: a kitchen that only opens on Wednesdays can't receive on a Monday, and would lose its turn.

One question remains unanswered. A kitchen that makes 45 lunches and one that makes 20 are worth one place each. Someone will find that unfair, and will be partly right.

::: exercicio Give the lowest class a name
Your system drops one category of requests when it is full. Write to the person who decides, in up to six sentences, saying who those people are and what you propose.
:::
::: solucao
One version: "Gildo, on Mondays we refuse 140 kitchens, and under the current rule they are always the same ones, those that order less than 72 kg. One of them serves 45 lunches and has gone seven weeks without fresh food. The rule does what we asked for, which was more kilos. I propose that whoever was left out goes first the following week. That costs some 1,260 kg a week, about 4%, and more stops on your route. If your target doesn't change with it, I don't think it is fair to start."

**Marking, from 0 to 5.** Says who is refused, in words other than "low priority" (1). Shows whether they are always the same (1). Puts a number on the cost of the change (1). Recognises what the current rule protects (1). Deals with the target of whoever will carry it out (1). Exposing a person's name without having asked them loses a mark.
:::

**One step up.** Faced with any shedding order, a principal asks "who never gets through?", and wants the list before the chart. A director sees that the 82% she showed the donors last month was made of 140 absences. She was the one who asked for "more kilos with the same team". The system obeyed, and the only warning arrived as a feeling, in a meeting where she was asking for data.

## Classifying the person or classifying the session
Two pieces of work disagree on a choice that looks small. Mourão, in a master's dissertation at the University of São Paulo, proposed admission by **session**: a web server accepts a new session only when it estimates that it can carry it to the end, and her results indicate stability and better service to sessions [@mourao2006]. The reasoning is good: a purchase abandoned at the last step wastes all the previous ones.

WeChat tried priority by session and gave it up. People logged out and in again, received another draw, and sometimes got through. The trick became a habit and produced even more load [@zhou2018, p. 7].

Who is right? Both, under different conditions. The session works when creating another one costs something or doesn't change your luck. If a person can renew the session for free, what you prioritise has to be stable: the account, not the visit. And there is one point neither solves: with the account as the key, someone is unlucky for a whole hour.

A 2026 study of language models takes the session up again with a new argument. A conversation has many calls, and each one reuses the context stored from the previous ones. If refusal is drawn per call, the share that hits conversations already begun is $1-1/K$, with $K$ calls per conversation on average. In the authors' load, it was 77% to 84% of refusals [@dai2026, p. 3]. Worse: with 10 calls per conversation and a 10% refusal rate per call, only 35% of conversations finish whole. Refusing 10% **at the first call** and none afterwards, 90% do.

The same work compares refusing with leaving people waiting at the door. Waiting looks kind and prolongs the disaster. With their numbers, 0.16 conversations a second for 15 minutes, a capacity of 0.088 and then 0.06, 65 conversations are left at the door and take 39 minutes to drain; the sum is ours. They prove that the backlog grows with the length of the peak when you make people wait, and that it doesn't depend on it when you refuse at arrival [@dai2026, p. 4]. The exception is measured too: waiting wins for whoever accepts staying more than six minutes [@dai2026, p. 9]. The queue itself is the subject of the lesson [aula:pressao].

## The health check, one level down
The lesson's failure is to shed the check. The hurried fix creates the opposite: a check that always replies, even with the service unable to work. Separate two questions.

- **Am I alive?** Only the process replies. A no restarts the machine.
- **Should I receive traffic?** It may look at internal state. A no takes the machine out of load balancing.

The second can't be a no for being full when **all of them** are full. Taking out one of four machines at 112% drives the others to 150%. One defence is for the load balancer to ignore the check when too many machines fail at the same time. The lesson [aula:breaker] shows that limit in a real product.

## The degraded version nobody has tested
The cheap path runs a few times a year. That is where defects grow old. Meta's account is the most complete one we found, because it describes three years of operation and tests in production.

The system, called Defcon, gives each optional part a knob with a name, an owner and a level. Level 1 is for rare emergencies and aims at 20% savings; level 2 is for the loss of a region and aims at 10% [@meza2023, p. 613]. The knobs are really switched on in regular tests, including diverting the traffic of two regions at peak time [@meza2023, p. 618].

Two of their findings change how to think about degradation.

**The effect on people doesn't add up neatly.** One isolated knob reduced time spent in the app by 0.36%; the product's whole set of knobs, by 11% [@meza2023, p. 616]. And one number **went up**: without one part, people moved to another. Whoever tests one knob at a time underestimates the set.

**The savings appear far away.** Switching off parts of Facebook and Instagram reduced the load on the shared memory service, which had no knob at all [@meza2023, p. 616-617]. The same chain that spreads the overload spreads the relief.

The study has no comparison group with another company, comes from the people who built the system, and Meta's size makes cheap the tests that a medium-sized bank can't run. The method does transfer: a knob with a name, a level, an owner and a scheduled test.

The full text also shows what the abstract doesn't tell. The savings measured vary with the state of the caches: the same set of knobs saved less in the simulated outage, because the diverted traffic reached cold caches [@meza2023, p. 618]. And knobs **wear out**: the program changes, the savings vanish, and each team has to measure again at least every three months [@meza2023, p. 620].

## The missing test is the one at the turn
Almost every chart about shedding shows a steady state. The dangerous moment is the change. Cho and co-authors made 1,000 clients jump from half the capacity to 1.4 times it. WeChat's system and SEDA, good in steady state, **collapsed**: goodput close to zero, with recovery in half a second for the first and 1.6 seconds for the second. In that interval, the refusal itself took 220 ms to reach the client [@cho2020, p. 309]. The fast refusal had become one more late reply.

Read the result with two reservations. The implementations of the rivals are the authors' own, and the scale is microseconds. What is useful at any scale is the design of the test: jump, plateau, return, and measuring **the time until the refusal arrives**. Add a dependency that is down and one machine fewer, which is how overload tends to come. The lesson [aula:cascata] explains why the return may not happen by itself.

## Degrading without saying so is lying
A balance from a minute ago with the time on the screen is an honest service. The same balance with no warning is wrong information. Three questions separate one from the other:

1. Can the person tell that they received the cheap version?
2. Can an irreversible decision be taken with it?
3. If another program consumes the reply, can it tell?

The third is the most often forgotten. A list of offers that is empty because of degradation and a list that is empty because there are no offers look the same to the program that works out the month's commission. Put the mark in the reply, not only on the screen.

## What the person notices
Designs for degradation tend to assume that fast and incomplete pleases more than slow and complete. One experiment casts doubt on that. Guse and co-authors asked 28 people to pick 9 bicycles out of 27 images, on a page that was sometimes slow and sometimes had failures, and to give a mark from 0 to 6 [@guse2015, p. 2-5].

| Page | Mean mark | Task time |
|---|---|---|
| Complete, immediate | 5.5 | 7.6 s |
| Complete, in 8 s | 3.2 | 10.8 s |
| Without its visual style, immediate | 4.1 | 10.8 s |
| Three images only at 16 s | 2.2 and 2.3 | 19.5 and 20.4 s |
| Immediate, a third of the images replaced by text | 2.1 | 14.0 s |
| Immediate, all the images replaced by text | 1.2 | 17.1 s |

Read the two ends. The instant page with a third of its images missing received a mark statistically equal to the one that was 16 seconds late. And losing the style cost little, with the greatest disagreement between people. The difference lies in an idea from the study itself: the images were **needed for the task**; the style was not.

The rule that follows is the lesson's: degrade what takes no part in what the person came to do. For someone who came to check a balance, the offer disappears without harm. For someone who came to look for a loan, the offer is the task. The caveats are serious: one laboratory in Berlin, people aged 18 to 35, a single task, always solvable, and no warning that the page was in reduced mode. We didn't find, in this search, an experiment comparing telling people with not telling them.

At scale, Meta saw the same from another side: with the knobs on, the problem reports that people sent rose above normal [@meza2023, p. 616]. Degradation is noticed, even when the core works.

## The duty to tell
In payments, telling people isn't only a courtesy. In Brazil, the user experience manual of Pix, the central bank's instant payment scheme, in version 7.3, requires the error message to make evident that the transaction didn't happen and what the problem was. If the cause is processing, the participant being unavailable or a timeout, the person has to understand that the error belongs to the institution itself [@bcbux, p. 15]. Shedding that returns "try again later", without saying whether the money left, doesn't meet that.

The scheme's timing manual sets monthly availability targets by size: 99.5%, 99.0%, 98.5% and 95.0%. The index divides the hours of effective operation for the end user by the hours in the period, counts only the transactional service and includes the failures of the institution's partners [@bcbtempos, p. 18-20]. Two consequences, in our reading. Switching off offers doesn't touch the index; refusing Pix payments does. And 99.5% of a 30-day month leaves 3 hours and 36 minutes of slack. The text measures hours, and in the pages we read it doesn't say how to count a minute in which half the requests are refused. That question goes to the compliance team before the peak.

In the United Kingdom, the financial authority's rule is general: in an operational disruption, the firm must give stakeholders clear, timely and relevant communications, and choose the method with customers' vulnerabilities in mind [@fca2021, PDF p. 71]. This passage describes the texts consulted on 26 December 2026 and doesn't replace legal advice.

## When the request is for a language model
The principles hold, and three sums change.

**The cost varies dozens of times over and is only known at the end.** Yuan and co-authors measured a commercial service under low load and fitted the line 3.3 seconds plus 18.7 ms per generated word piece (*token*) [@yuan2026, p. 7]. A reply of 50 takes 4 seconds, and one of 2,800 almost a minute. That was only 18 requests, from one provider. The direction is what matters: limiting **requests** per minute doesn't limit work. For that reason Sheng and co-authors criticise the limit by count, which also leaves machines idle when there is slack. They count the work each client has received, with a larger weight for what is generated, serve first whoever has received least, and prove a ceiling on the difference between two clients with a queue [@sheng2024, p. 1-6]. It is fair queueing, in another currency.

**Refusing by size protects the short.** With a rough estimate of the length of the reply, Yuan and co-authors defer or refuse the long requests first and never the short ones [@yuan2026, p. 4]. The evaluation used a simulated provider. It is this lesson's knapsack, with equal value and estimated cost, and the same injustice: whoever needs a long reply pays for the others.

**Degrading may mean changing the model.** In Proteus, when demand rises, requests go to less accurate variants of the model, and return to the best ones when it falls. The authors report an accuracy drop up to 3 times smaller and 2 to 10 times fewer missed deadlines than the alternatives compared [@ahmad2024, p. 1]. They assume that every request prefers a worse reply on time [@ahmad2024, p. 2]. For recommending a film, that is reasonable. For explaining a contract to a customer, the worse reply looks the same as the good one, and the first question in the previous list, "can the person tell?", goes unanswered. Here refusing may be more honest than degrading.

## What the experiments say, and where they disagree
::: debate Shed or degrade first?
**Meza and co-authors** criticise shedding: it sacrifices availability and hits the experience broadly, while degradation keeps the core for everyone. In their table, shedding in the service has a medium impact, and degradation a low one [@meza2023, p. 609-610].

**Zhou and co-authors** work with shedding and defend it as neutral for each service: nobody needs to know the others' business, and the priority travels in the request [@zhou2018, p. 6].

**The difference lies in time and in who acts.** Meta's knobs are switched by operators, in minutes. WeChat's shedding adjusts every second, by itself. An overload that kills in ten seconds doesn't wait for a meeting. A mature design uses both: automatic shedding to survive the first minute, and degradation to get through the hour. That combination is this lesson's conclusion.
:::

Cho and co-authors, in Breakwater, cast doubt on shedding at arrival when requests are tiny, lasting microseconds: refusing costs almost the same as serving. The proposal is for the server to hand out credits, and for the client to send only when it holds one. They report 6.6% more goodput and a 99th percentile latency 1.9 times lower than WeChat's system, with demand at twice the capacity, on a synthetic load [@cho2020, p. 300]. It is our first theorem in practice: with $r$ close to $s$, the only cheap refusal is the one that never leaves the client. Cho's thesis, at MIT, brings together this system and a tool for finding the cause of tail latency [@cho2023].

For a bank with requests of tens of milliseconds, $r/s$ is small, and the complexity of credits probably doesn't pay off. The number that decides is the ratio, and it can be measured in an afternoon.

# agora
## Exercises
::: exercicio The expensive refusal
Serving costs 20 ms and refusing costs 4 ms of processor. The machine has 4 processors. What is the capacity? How many are served with 400 requests a second? At what arrival rate does goodput reach zero?
:::
::: solucao
$C=4{,}000$ ms per second, and the capacity is $4{,}000/20=200$ a second. With 400, $(4{,}000-4\times400)/(20-4)=2{,}400/16=150$. It reaches zero at $4{,}000/4=1{,}000$ a second. At twice the load, a quarter of the capacity has turned into refusals.
:::

::: exercicio Choosing K
With the same costs, compare the brake in the client with $K=2$ and with $K=1.2$. What do you lose with the smaller one?
:::
::: solucao
$g=C/(s+(K-1)r)$. With $K=2$: $4{,}000/24=166.7$. With $K=1.2$: $4{,}000/20.8=192.3$. The smaller one serves 15% more. What you lose is information: only one refusal for every five served reaches the service, so clients take longer to discover that the capacity is back.
:::

::: exercicio Two calls and a famous number
A task makes two calls to the same service, which receives enough tasks for twice its capacity if none gave up. Refusals are random and the task gives up at the first no. Find the chance that a call gets through and the fraction of tasks that finish.
:::
::: solucao
Let $C$ be the capacity in calls. $C$ tasks arrive per second. Each makes the first call and, if it gets through, the second: $C(1+q)$ calls. The service accepts $C$ of them, so $q\,C(1+q)=C$, or $q^2+q-1=0$. The positive root is $q=(\sqrt5-1)/2\approx0.618$, the inverse of the golden ratio. $q^2\approx38.2\%$ of the tasks finish, against 25% without giving up and 50% with consistent admission.
:::

::: exercicio The dimmer
The statement page costs 6 ms for the mandatory part and 14 ms for the recommendations. The machine has 1,000 ms per second. What fraction of pages can have recommendations with 40, 80 and 200 requests a second?
:::
::: solucao
$\Theta=(1000/\lambda-6)/14$. With 40: $(25-6)/14=1.36$, limited to 1, all of them. With 80: $(12.5-6)/14=46\%$. With 200: $(5-6)/14<0$, so zero, and not even the mandatory part fits: the capacity is $1000/6=167$. There degradation is over and shedding of 33 a second begins.
:::

::: exercicio Qualifying level: when the order of importance is optimal
Types $1,\dots,n$ are in order of importance, with finite values $v_1>v_2>\dots>v_n$ and costs $c_i$. (a) Give the exact condition for serving by importance to maximise value for **every** capacity and **every** demand. (b) Show that, if the values can be chosen, there is always a choice that makes the order of importance optimal. (c) What does this say about asking the business for "a value for each type"?
:::
::: solucao
(a) The condition is $v_1/c_1\ge v_2/c_2\ge\dots\ge v_n/c_n$. It is sufficient by the knapsack theorem. It is necessary: if $v_i/c_i<v_{i+1}/c_{i+1}$ for some $i$, take zero demand for the other types, high demand for these two and a capacity smaller than $i$ asks for. The order of importance spends everything on $i$ and yields $Cv_i/c_i$, less than $Cv_{i+1}/c_{i+1}$.

(b) Choose $v_n=1$ and, going backwards, $v_i > \max\{v_{i+1},\ v_{i+1}c_i/c_{i+1}\}$. The two orders now coincide.

(c) An ordered list and a table of values contain different information. The table says how much of one type makes up for another. If the business only knows the order, any table you invent embeds exchanges nobody approved. Use the lexicographic order and ask for values only within a single class.
:::

::: exercicio Qualifying level: reservation in a service with two places
A service has 2 places and no queue. Payments and offers each arrive at rate 1, with a mean service time of 1. A payment is worth 10 and an offer $v$. Compare "accept everything" with "accept an offer only when the service is empty". For which values of $v$ does the reservation pay off?
:::
::: solucao
**Accept everything.** The weights of states 0, 1 and 2 are $1$, $2$ and $2^2/2=2$; the sum is 5. The service is full $2/5$ of the time, so it accepts $3/5$ of each type. Value: $0.6\,(10+v)=6+0.6v$.

**Reserve.** In state 1 only payments enter, at rate 1. The weights are $1$, $2$ and $2\cdot1/2=1$; the sum is 4. A payment is accepted outside state 2, $3/4$ of the time. An offer, only in state 0, $1/4$. Value: $7.5+0.25v$.

The reservation pays off when $7.5+0.25v>6+0.6v$, or $v<1.5/0.35\approx4.29$. Even an offer worth 40% of a payment should be refused with one place free. The intuition "there is room, accept" fails because it ignores who is about to arrive.
:::

## A small research plan
**Question.** In an ordinary service, at what point on the path should the refusal happen?

**Method.** An HTTP service of your own, with four stages: accept the connection, authenticate, read and validate, query the database. Put the decision to refuse at each of them, one at a time. Apply from 50% to 500% of the capacity.

**Measures.** Processor cost per refusal at each point, goodput and the 99th percentile of served requests, with refusals in a separate series. Compare the measured goodput with $(C-r\lambda)/(s-r)$.

**Threats.** The load generator may saturate before the service. Run it on another machine and check the load it really offered. Refusing before authenticating means not knowing the class of the request: that is the conflict the study needs to show, not hide.

**What would be new.** A map of $r/s$ by stage in technologies used today, with open data and code. We didn't find one in the reading done for this lesson, which doesn't prove that none exists.

# lembrar
## What is being debated
::: debate Does a person decide, or does the system?
**A person.** In Defcon, people define and switch the knobs, and the authors present it as a choice: the judgement about what is essential isn't telemetry data [@meza2023, p. 608].

**The system.** Klein and co-authors consider it unworkable to switch optional code on and off by hand, because capacity varies faster than the operator [@klein2014, PDF p. 3].

**How to reconcile them.** What is optional is decided by people, beforehand. When to switch off can be automatic if the return is too, and if each change leaves a record. This is the lesson's interpretation.
:::

## Open problems
::: aberto Fairness during overload
**Question.** Who bears the shedding? By class, always the same uses. By a draw per person, someone for an hour. Wu, in a thesis at MIT, deals with fairness in overloaded networks and shows that policies that balance the excess with unbounded buffers may fail when buffers are bounded [@wu2024].

**How to investigate.** Simulate a peak day with different usage profiles and measure the distribution of refusals per person, not only the mean. Check whether those with a worse connection, who therefore retry more, are refused more often.

**Threat.** Real refusal data reveal people's behaviour; use synthetic or aggregated data. **What would change the conclusion:** if the hourly rotation already spreads refusals well over a month, the current policy is enough.
:::

::: aberto Several control loops at the same time
**Question.** Shedding, the dimmer, client retries and automatic scaling react to the same excess with different signals and rhythms. Amazon's warning about shedding that blinds automatic scaling is one case [@awsshed2019]. Is there an ordering of rhythms that guarantees stability?

**How to investigate.** Model each loop by its reaction time and simulate pairs. A hypothesis to test: the combination is stable when each loop is several times slower than the one before.

**Threat.** The result depends on the delay of the metrics, which varies by product. Measure your own.
:::

::: aberto Does telling people help or frighten?
**Question.** Does saying "we are in reduced mode" improve the person's assessment and decisions, or lower their confidence in a number that was right? The study by Guse and co-authors asks for work beyond the few conditions it tested, including tasks that become impossible [@guse2015, p. 6].

**How to investigate.** Two screens with a balance from a minute ago, one with the time and one without. The task: decide whether a payment fits. Measure correctness, time and stated confidence, with people of varied ages and familiarity.

**Threat.** In a laboratory nobody loses real money, and caution changes. **What would change the conclusion:** if the warning doesn't alter correctness, it is still owed for honesty and by regulation, but it doesn't count as protection.
:::

::: aberto Several layers, a single shedding decision
**Question.** Cho and co-authors leave open how to coordinate control between layers: when overload appears in the middle of the chain, the work of the earlier layers has already been spent [@cho2020, p. 311]. What minimum information has to travel up for the refusal to happen at the first door?

**How to investigate.** Three services in line, with the smallest capacity in the last, the middle and the first. Compare three warnings: none, a yes or no, and the priority threshold, as WeChat sends in its replies. Measure wasted work per finished task.

**Threat.** Real chains fan out, and the first door doesn't know where the request will go.
:::

## To take away
1. Measure $r/s$, the cost of refusing over the cost of serving. It tells you whether the refusal can live in the service or has to move to the client.
2. Check $\lambda_1s<1$ for the essential class at the worst peak, with room to spare.
3. Make the class travel with the request, and break ties with a stable key.
4. Separate on the charts: offered, served, refused by class, latency of served requests only.
5. Set one day a quarter to switch the degraded version on deliberately.
