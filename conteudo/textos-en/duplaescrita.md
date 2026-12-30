# ideia
## A definition that lets us prove something
The sentence "there is an instant between the two steps" already holds the problem. What is missing is a precise account of what a step is and what a separate system is, because the proof comes from there.

::: definicao Dual write
A program performs a **dual write** when it needs two resources, A and B, to record the same fact, each resource commits its own write alone, and no mechanism covers both commits. The joint state is a pair $(a, b)$, with $a, b \in \{0, 1\}$, where 1 means "this resource has recorded the fact". The states $(0, 0)$ and $(1, 1)$ are **concordant**. The states $(1, 0)$ and $(0, 1)$ are **divergent**.
:::

**The reach of the commit decides.** What makes two resources separate is neither the machine they run on nor who made them. Two tables in the same database, written in the same transaction, are one resource. Two tables in the same database, written in two transactions, are two resources, and the whole problem returns. The useful question in a code review is: *which instruction commits, and what does it reach?*

Notice too that the definition says nothing about queues. The second resource may be a cache, a search index, another database, a file, the email service or another team's API. Kleppmann, Beresford and Svingen start from exactly that list: search indexes, data warehouses, stream processing and caches hold copies or views of data that lives elsewhere, so a change in one has to reach the other [@kleppmann2019, p. 44].

## The name is recent, the problem is almost fifty years old
In 1978, Jim Gray described a case that anyone who works with payments will recognise. A computer in Tokyo has to debit an account, and a terminal in Füssen, Germany, has to open the drawer with the money. If only one of those things happens, somebody is out of pocket [@gray1978, p. 466]. He presents the case right after the story of two generals who win only if they attack together, and who can talk only through messengers who may be captured. The story is there to show that two-phase commit solves a problem worth solving.

The same situation has been given different names, depending on who was looking:

| Who | What they call it | What it brings out |
|---|---|---|
| Gray, 1978 | commit among participants | all commit or all undo |
| Halpern and Moses, 1990 | coordinated attack | what each side can *know* about the other |
| Helland, 2007 | disjoint transaction scopes | an application that grows can't assume transactions between parts |
| Kleppmann and others, 2019 | heterogeneous transaction | systems from different makers, with no shared protocol |
| Laigner and others, 2021 | queuing without a transactional guarantee | real code that saves and then publishes |

The difference between them is more than vocabulary. Gray assumes that the participants agree to cooperate in a protocol [@gray1978, p. 466]. Helland starts from the opposite assumption: in a system that has to grow, two pieces of data that may end up on different machines live in disjoint transaction scopes, and business logic must be written with that in mind [@helland2007]. He warns that his premises are asserted from experience, without formal justification. Reading the two as rivals misses the point: they answer different questions. Gray says how to get atomicity when everyone cooperates. Helland says how to live when there is no cooperation. A dual write is what remains when a team behaves as if it were in Gray's world and is actually in Helland's.

## Four neighbours it gets confused with
**Lost update.** Two people read the same balance and the second save wipes out the first. The problem sits in *one* resource, with two concurrent writers. In a dual write there is *one* writer and two resources. Both faults can appear together, and the second half of the lesson's challenge shows how.

**Replication.** There are several copies here too, but the copy is not the program's responsibility. The database writes in one place, records the order and passes it on. The delay exists; permanent divergence is not part of the design.

**Saga.** A saga coordinates several business steps, each with its own transaction, and defines how to go back. It *needs* each step to save and announce without a dual write. It is a customer of the solution, not the solution.

**Eventual consistency.** This is the most expensive confusion. Eventual consistency promises that copies converge once writes stop. A dual write promises nothing: after a crash in the window, no process knows there is something to correct, and the difference lasts for ever. Saying "this is eventual" is true only if you can point at *the mechanism* that brings about convergence. Without the mechanism, the right word is divergent.

**Lag and corruption.** Kleppmann untangles the confusion with two names. *Timeliness* is seeing the recent state: when it is missing, waiting and reading again fixes it. *Integrity* is having no lost or contradictory data: when it is missing, waiting changes nothing, and someone has to check and repair. In his view, in most applications the second matters far more [@kleppmann2017, p. 524-525]. The order that the kitchen has yet to read is late. The one that nobody will ever read is lost, and in the notebook the two look the same. Only a deadline separates them, and choosing it is part of the design. The order of importance has an exception, and this one is the lesson's: a notice to block a stolen card that arrives intact, an hour later, was of no use at all.

# imagine
The bakery gets three things right. The notebook and the kitchen are two places with lives of their own. The interruption can fall exactly between the two gestures. And nobody notices at the time, because each side, seen alone, is coherent.

It misleads in one. In the bakery, the person comes back from the phone and *may remember*. Their memory survived the interruption. A process that crashed loses all its memory, including the memory of owing somebody something. For a more faithful picture, swap the person: whoever comes back from the phone is someone else, on their first day at work, who knows only what is written in the notebook. Now the solution shows itself. The notebook needs a column "kitchen told", and the order has to be born with that column blank, on the same line, in the same gesture.

The analogy also hides the scale. A bakery forgets one cake a month. A service that confirms forty transfers per second repeats the gesture more than a billion times a year, and at that volume the unlikely becomes routine. The part "See it run" does that sum.

# preveja
## Three wrong guesses, and why they are reasonable
I found no study that measured how developers predict the outcome of this exact case. What exists is indirect evidence, and it points to three guesses.

**"If it went wrong, an error would show."** This is the guess behind "database 0 and queue 0". The person imagines that a failure undoes what came before. That is true inside a transaction, and only there. In 2021, Laigner and colleagues showed a piece of open-source code that saves an insurance quote to the database, publishes to the queue straight afterwards and, if publishing fails, writes a line to the log and carries on. They identified the pattern in four of the nine microservice applications they analysed [@laigner2021, p. 3356]. There the error *does* show. It changes nothing.

**"A crash is too rare to matter."** The guess mixes up the chance of a crash in one request with the number of requests. It also forgets that a process crash isn't the only way to be left in the middle: a queue that is down produces the same state, far more often.

**"I tested it and it worked."** The usual test follows the happy path. Yuan and colleagues studied 198 failures reported by users in five distributed systems (Cassandra, HBase, HDFS, MapReduce and Redis). Among the 48 catastrophic ones, 92% came from incorrect handling of errors the program itself had already signalled, and in 25% the handler ignored the error [@yuan2014, p. 256]. Those are infrastructure systems, mostly written in Java, not business services, so the figure can't be carried over to yours. The mechanism can: error-handling code is the least exercised, and that is where the dual write lives.

## How to predict correctly
There is a method that needs no intuition. Write down, in order, the steps that commit something. Cut the list after each one. For every cut, note what each resource knows. The program below does this for three scripts.

```python rodar
from itertools import product

scripts = {
    "database, then queue": ["database", "queue"],
    "queue, then database": ["queue", "database"],
    "one transaction": ["database+queue"],
}
for name, steps in scripts.items():
    endings = set()
    for how_many in range(len(steps) + 1):
        done = "+".join(steps[:how_many])
        endings.add((int("database" in done), int("queue" in done)))
    bad = sorted(f for f in endings if f[0] != f[1])
    print(f"{name}: may stop at {sorted(endings)}")
    print(f"    divergent: {bad}")
```

The first two scripts have the same fault with opposite signs. The third has no possible cut in the middle, because it has only one step. It is the only line with no divergent state, and no ordering of separate steps gets there. The part "Line by line" proves that this isn't bad luck in these three examples.

# rodar
## How many notices are lost: the arithmetic of the window
The lesson's simulation puts the crash in a fixed place. In production it falls at any instant. How many requests does it catch in the middle?

Call $\lambda$ the rate of facts per second and $w$ the time between the two commits. On average there are $\lambda w$ requests inside the window at any instant. This is Little's law, which has its own lesson at this level, applied to a stretch of code. A crash that arrives at an instant unrelated to the requests loses, on average, that number of notices. With $q$ crashes a year:

$$ \text{lost to service crashes} = \lambda \cdot w \cdot q $$

A crash here means anything that kills the process without letting it finish: running out of memory, a machine being taken away, and also a deployment that doesn't wait for requests in progress. So $q$ is usually higher than the team imagines.

There is a second source. If the queue is down for a fraction $u$ of the time and the code carries on when publishing fails, every fact committed in that period is lost:

$$ \text{lost to the queue being down} = \lambda \cdot u \cdot T $$

where $T$ is the number of seconds in the year. Compare the two with figures invented for this lesson: 40 facts per second, a 5 ms window, 20 crashes per day across all copies of the service, and a queue that is available 99.95% of the time.

```python rodar
PER_SECOND = 40
WINDOW = 0.005
CRASHES_PER_DAY = 20
QUEUE_DOWN = 0.0005
SECONDS_IN_YEAR = 365 * 86_400

facts = PER_SECOND * SECONDS_IN_YEAR
in_between = PER_SECOND * WINDOW
by_crash = in_between * CRASHES_PER_DAY * 365
by_queue = facts * QUEUE_DOWN
print(f"Facts in the year: {facts:,}")
print(f"Requests inside the window, on average: {in_between:.2f}")
print(f"Notices lost to service crashes: {by_crash:,.0f}")
print(f"Notices lost to the queue being down: {by_queue:,.0f}")
print(f"Ratio: {by_queue / by_crash:.0f}")
```

The second source is hundreds of times larger than the first. That changes the priority. Teams debating the millisecond window often have, in the same file, an `except` that logs the error and continues. That is the first thing to mend. It has a price, though: if the service now refuses the request when the queue doesn't answer, the service's availability becomes the product of the two. With the database at 99.99% and the queue at 99.95%, and assuming independent failures, the pair comes to about 99.94%, which means close to 5.3 hours a year instead of 0.9. The dual write charges on both sides: either it loses notices, or it lends the queue's downtime to the service.

```svg alt="Two bars. The bar for losses from service crashes is a thin sliver, 1,460 notices a year. The bar for losses while the queue is down fills the whole width, 630,720." legenda="Bars on the same scale, with the invented figures from the sum above. The famous window is the thin bar. The swallowed error is the wide one."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="20" y="34" font-size="16" fill="#e6edf3" font-weight="700">Notices lost in a year</text><text x="20" y="68" font-size="15" fill="#a9b7c6">Service crash in the window</text><rect x="20" y="78" width="2" height="34" fill="#facc15"/><text x="32" y="101" font-size="17" fill="#facc15" font-weight="700">1,460</text><text x="20" y="146" font-size="15" fill="#a9b7c6">Queue down and error ignored</text><rect x="20" y="156" width="360" height="34" fill="#3f2226" stroke="#fb8b8b" stroke-width="2"/><text x="32" y="179" font-size="17" fill="#fb8b8b" font-weight="700">630,720</text></svg>
```

## The formula agrees with the simulation
A short formula deserves suspicion. The next program draws arrivals at a rate of 40 per second and 20 thousand crashes at independent instants, and counts how many requests were between the first and second write when the crash came.

```python rodar
import random


def simulate():
    draw = random.Random(7)
    RATE, WINDOW, HOURS = 40, 0.005, 10
    end = HOURS * 3600
    crashes = sorted(draw.uniform(0, end) for _ in range(20_000))
    lost, i, t = 0, 0, 0.0
    while t < end:
        t += draw.expovariate(RATE)
        while i < len(crashes) and crashes[i] < t:
            i += 1
        if i < len(crashes) and crashes[i] < t + WINDOW:
            lost += 1
    print(f"Measured: {lost / len(crashes):.3f} notices lost per crash")
    print(f"Formula:  {RATE * WINDOW:.3f}")


simulate()
```

The difference is noise from the draw. Read also what the result does *not* say. An average of 0.2 per crash doesn't mean that every crash loses a fifth of a notice: most lose nothing and some lose one or more. That is the worst profile for whoever investigates, because about four in every five crashes leave no trace, and the fifth looks like an isolated case.

::: limite What the model assumes
Arrivals are independent of each other and crashes are independent of arrivals. In practice they come together: a load peak raises $\lambda$, raises $w$ (the queue answers more slowly) and raises the chance of a crash. When all three rise at once, a sum based on averages falls below what happens. Use it as a floor, not as a forecast.
:::

## With no crash at all: the race between two orders
The lesson's challenge shows two copies that end up different. We can work out how often that happens.

Two writes to the same record leave with a gap $g$ between them. Each goes to both copies, and the travel time to each copy is random. Assume independent journeys, exponentially distributed with mean $1/\mu$. At one copy, the order is swapped when the first write takes more than $g$ longer than the second. Because the exponential has no memory, given that the first is still travelling at instant $g$, its remaining time has the same distribution as the second's time, and each has half the chance of arriving last:

$$ p = \Pr[X_1 > g + X_2] = \Pr[X_1 > g] \cdot \tfrac{1}{2} = \tfrac{1}{2} e^{-\mu g} $$

The copies diverge when exactly one of the two swaps the order:

$$ \Pr[\text{diverge}] = 2p(1 - p) $$

```python rodar
import math
import random


def simulate():
    draw = random.Random(11)
    ROUNDS = 60_000
    print("gap        swap(formula)  diverge(formula)  diverge(measured)")
    for gap in [0.0, 0.5, 1.0, 2.0, 4.0]:
        swap = math.exp(-gap) / 2
        formula = 2 * swap * (1 - swap)
        diverge = 0
        for _ in range(ROUNDS):
            last = []
            for copy in range(2):
                first = draw.expovariate(1)
                second = gap + draw.expovariate(1)
                last.append(first > second)
            diverge += last[0] != last[1]
        print(f"{gap:9.1f}  {swap:13.3f}  {formula:16.3f}  {diverge / ROUNDS:17.3f}")


simulate()
```

The gap is measured in average journeys. Simultaneous writes diverge half the time. With a gap equal to one average journey, it is still 30%. Only after about four average journeys does the chance fall below 2%. Two quick clicks on the same button, or an automatic retry that leaves before the first attempt finishes, sit on the high part of the curve.

```svg alt="A curve that starts at 50 per cent with zero gap, passes 30 per cent at one average journey, 13 per cent at two and comes close to 2 per cent at four" legenda="Horizontal axis: time between the two writes, in average journeys. Vertical axis: chance that the copies end up different. No crash is needed to be on this curve."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M60 30V200H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="52" y="56" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="52" y="205" font-size="15" fill="#a9b7c6" text-anchor="end">0%</text><polyline points="60,50 99,73 138,110 176,141 215,162 293,185 370,195" fill="none" stroke="#f472b6" stroke-width="3"/><circle cx="60" cy="50" r="5" fill="#facc15"/><circle cx="138" cy="110" r="5" fill="#facc15"/><circle cx="215" cy="162" r="5" fill="#facc15"/><circle cx="370" cy="195" r="5" fill="#facc15"/><text x="72" y="44" font-size="15" fill="#e6edf3">together: 50%</text><text x="150" y="106" font-size="15" fill="#e6edf3">one journey: 30%</text><text x="224" y="152" font-size="15" fill="#e6edf3">two: 13%</text><text x="375" y="180" font-size="15" fill="#e6edf3" text-anchor="end">four: 2%</text><text x="60" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="138" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="215" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="293" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="370" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="215" y="243" font-size="15" fill="#a9b7c6" text-anchor="middle">gap, in average journeys</text></svg>
```

Compare the two sources of divergence. The crash depends on how often the service goes down. The race depends on how often two clients touch the same record. A service that never crashes is still exposed to the second, and retries make it *worse*, because they add late writes.

Mending one doesn't mend the other. Suppose the team guarantees that no write is lost, by insisting until it succeeds. The two clients still have nobody to say which came first, and each copy decides alone. Kleppmann treats the cases separately: the race is a concurrency problem, and the partial failure is one of fault tolerance [@kleppmann2017, p. 453]. The remedy for the race is to have **a single place that decides the order**, followed by the others. Whether it is the database's log or an event log matters less than there being only one [@kleppmann2017, p. 491]. When you assess a solution, ask two questions: does it stop losing? And does it put things in order?

## The commonest case has a cache in the middle
Database plus cache is the dual write that most people maintain without noticing. The usual protocol has two parts. A reader who misses the cache fetches from the database and stores the value. A writer saves to the database and *deletes* the cache entry. It looks safe, because deleting twice does no harm. The program tries every possible order of one read and one write. A **token**, in the second protocol, is a number the cache hands to whoever goes to fetch the value, and it stops being valid if the entry is deleted along the way.

```python rodar
from itertools import combinations


def orders(a, b):
    total = len(a) + len(b)
    for places in combinations(range(total), len(a)):
        ia, ib = iter(a), iter(b)
        yield [next(ia) if i in places else next(ib) for i in range(total)]


def run(steps):
    database, cache, read = 1, None, None
    token, my_token = 0, None
    for p in steps:
        if p == "read database":
            read, my_token = database, token
        elif p == "write database":
            database = 2
        elif p == "delete cache":
            cache, token = None, token + 1
        elif p == "fill cache":
            cache = read
        elif p == "fill if token holds" and token == my_token:
            cache = read
    return cache in (None, database)


write = ["write database", "delete cache"]
for last in ["fill cache", "fill if token holds"]:
    cases = list(orders(["read database", last], write))
    bad = [c for c in cases if not run(c)]
    print(f"{last}: {len(bad)} of {len(cases)} orders leave a stale value")
    for c in bad:
        print("   ", " > ".join(c))
```

One order in six leaves the stale value in the cache, and it stays there until it expires or until the next write. Notice that it requires the read to take longer than the whole write. That is rare in a test and common under load. The Facebook team described this case in 2013 and named it the *stale set*; their solution is the token, which they call a *lease* [@nishtala2013, p. 388]. The token turns the cache into the place that decides the order, the same idea as the version in the lesson's challenge.

The article describes another decision, less often remembered and closer to this lesson. Invalidations between groups of servers don't come from the web server. The list of keys to delete travels inside the SQL statement itself, and a separate process reads the database log and sends the invalidations. The authors explain why: when the web server sends invalidations on its own, there is little to be done if a configuration error misroutes them. With the keys stored in the log, the process sends them again [@nishtala2013, p. 390]. They swapped a dual write for one write and one derivation.

# linhas
## Every path goes through the middle
The argument that no ordering solves this fits in one paragraph, and holds for any program in any language.

::: teorema The intermediate state
Take two separate resources, where each atomic step changes at most one of them. Every program that takes the pair from $(0, 0)$ to $(1, 1)$ has at least one point where a crash leaves the pair in a divergent state.
:::

::: demonstracao
Let $s = a + b$. At the start, $s = 0$. At the end, $s = 2$. Since each step changes at most one of the resources, each step changes $s$ by at most 1. A sequence of whole numbers going from 0 to 2 in jumps of at most 1 passes through 1. At the instant when $s = 1$, the pair is $(1, 0)$ or $(0, 1)$, both divergent. A crash right after that step leaves that pair saved. Retries, waits and checks add steps to the sequence, but don't change the size of the jump. If the program fires both writes in parallel, one bad execution is enough: nothing stops one from committing before the other, and in that execution the argument is the same.
:::

**A modest theorem, with a proof of this lesson's own.** Its value lies in showing *where* to act. The hypothesis that makes everything happen is "each step changes at most one resource". There are only three ways out:

1. Deny the hypothesis by creating a step that changes both. That means putting both records in the same database, in the same transaction.
2. Deny the hypothesis with help, by getting both resources to accept a protocol that commits them together. That is two-phase commit.
3. Accept the state in the middle, and make sure somebody *knows* about it and completes it. That means writing the intention in a durable place.

```svg alt="A square with four states. At the bottom left nobody knows, at the top right both know. Paths along the edges go through the red corners, database only or queue only. The dashed diagonal is the transaction that changes both at once" legenda="Each ordinary step walks along one edge of the square. Along the edges, every path to the green corner goes through a red one. Only the diagonal avoids it, and it needs a step that reaches both."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M110 210V96M150 240H246M150 60H246M290 210V96" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M110 88l-6 11h12zM254 240l-11-6v12zM254 60l-11-6v12zM290 88l-6 11h12z" fill="#a9b7c6"/><path d="M152 214L248 88" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M152 214L248 88"/></circle><rect x="40" y="212" width="110" height="56" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="95" y="236" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">neither</text><text x="95" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">(0, 0)</text><rect x="40" y="32" width="110" height="56" rx="9" fill="#3f2226" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="95" y="56" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">queue only</text><text x="95" y="76" font-size="15" fill="#fb8b8b" text-anchor="middle">(0, 1) false</text><rect x="256" y="212" width="124" height="56" rx="9" fill="#3f2226" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="318" y="236" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">database only</text><text x="318" y="256" font-size="15" fill="#fb8b8b" text-anchor="middle">(1, 0) silent</text><rect x="256" y="32" width="124" height="56" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="318" y="56" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">both</text><text x="318" y="76" font-size="15" fill="#34d399" text-anchor="middle">(1, 1)</text></svg>
```

## What the returning process is able to know
The theorem says the crash leaves the middle. We still need to see why a restart doesn't mend it alone. A process that comes back decides on what is saved, and on that only. In the lesson's program, the database holds the transfer and nothing else. So the database has exactly the same content in two histories:

- The crash came after the `commit` and before publishing. The pair is $(1, 0)$.
- The crash came after publishing. The pair is $(1, 1)$.

Whoever comes back reads the database and sees the same thing in both. Any rule it follows gives the same answer in both: always publish, and then it repeats in the second history, or never publish, and then it loses in the first. Asking the queue would help, if it allowed a query on whether a message has already gone in. Usually it doesn't offer that query, and even when it does, the answer may go stale between the question and the action.

This argument, in which two histories look the same to whoever decides, is called **indistinguishability**. It is the central tool of impossibility proofs in distributed systems. Here it yields a recipe: for the histories to stop looking the same, the *intention to announce* has to be saved, and saved together with the fact. If it goes in another transaction, a crash between the two recreates the problem one floor up. The next lesson starts from there.

## The two generals: why more messages don't help
A natural objection is that the systems could talk more: one confirms it received, the other confirms the confirmation. In 1978, Gray used the story of the generals to show that this doesn't work when the protocol has a maximum number of messages [@gray1978, p. 465-466].

::: teorema Two generals
Two processes exchange only messages that may be lost. If neither acts without receiving any message, then there is no protocol, with a fixed maximum number of messages, in which both act in some execution and in which it never happens that only one acts.
:::

::: demonstracao
Suppose there is one. Among all the executions in which both act, choose one with the smallest number $n$ of delivered messages. If $n = 0$, both acted without receiving anything, which contradicts the hypothesis. So $n \ge 1$, and there is a last delivered message, from a process P to a process Q. Consider the execution identical to this one, except that the last message is lost. P notices no difference, because nothing else reached it after sending. So P acts. Since it never happens that only one acts, Q acts too. We have an execution in which both act with $n - 1$ delivered messages, which contradicts the choice of $n$.
:::

**The general form.** Halpern and Moses took the argument further. To act together, it isn't enough that each knows the plan. Each must know that the other knows, and know that the other knows that they know, and so on without end. They call this **common knowledge** and prove that, in a system where communication isn't guaranteed, no exchange of messages creates it: after the conversation, the only common knowledge is what would have been so without it [@halpern1990, Theorem 5]. The result still holds if messages always arrive, but with no upper limit on the delay [@halpern1990, Theorem 7].

::: limite What these theorems don't forbid
They forbid *simultaneous and guaranteed* action. They don't forbid agreeing later. Gray himself notes that, once the demand for a fixed maximum length is dropped, there is a solution, and it is two-phase commit, which sometimes needs an arbitrary number of messages [@gray1978, p. 466]. Translated to the database and the queue: there is no design in which both know the fact at the same instant, with certainty. There is a design in which the second one ends up knowing. Whoever turns down the dual write is choosing the latter.
:::

## Two-phase commit, seen from the inside
If both sides cooperate, the classic way out is to vote before committing. A part called the **coordinator** asks each participant to prepare. Whoever answers "yes" promises to be able to commit and can no longer give up alone. If all say yes, the coordinator saves the decision and announces it.

The price is in the word "promises". Between the yes and the decision, the participant can neither commit nor undo. Dale Skeen turned this observation into a theorem. For each local state, he defines the **concurrency set**: the states the others may be in while I am in this one. And he calls a state *committable* when being in it implies that everyone has voted yes. The result: a protocol doesn't block if, and only if, no state has both a commit and an abort in its concurrency set, and no non-committable state has a commit in its own [@skeen1981, Theorem 1].

This can be computed. The program walks through all the global states of one coordinator and two participants. The letters are: `q` start, `w` voted yes and waiting, `p` prepared to commit, `c` committed, `a` aborted.

```python rodar
from collections import deque


def neighbours(state, three_phases):
    coord, *parts = state
    middle = "p" if three_phases else "c"
    if coord == "q":
        yield ("w", *parts)
    if coord == "w" and all(p == "w" for p in parts):
        yield (middle, *parts)
    if coord == "w":
        yield ("a", *parts)
    if coord == "p" and all(p == "p" for p in parts):
        yield ("c", *parts)
    for i, p in enumerate(parts):
        new = []
        if p == "q" and coord == "w":
            new = ["w", "a"]
        elif p == "w" and coord in ("a", "p", "c"):
            new = [coord]
        elif p == "p" and coord == "c":
            new = ["c"]
        for n in new:
            yield (coord, *parts[:i], n, *parts[i + 1 :])


def walk():
    for name, three in [("two phases", False), ("three phases", True)]:
        start = ("q", "q", "q")
        seen, queue = {start}, deque([start])
        while queue:
            for v in neighbours(queue.popleft(), three):
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
        print(f"{name}: {len(seen)} global states")
        for mine in ["w", "p"]:
            others = {o for e in seen if e[1] == mine for o in (e[0], e[2])}
            if others:
                print(f"  I am in {mine}, the others may be in {sorted(others)}")


walk()
```

In two phases, whoever is in `w` may have neighbours in `a` and in `c`. If all the others vanish, that participant has no way to decide: committing may contradict an abort, aborting may contradict a commit. It waits, holding its locks. With the extra phase, the set for `w` loses the `c`, and the set for `p` loses the `a`. The ambiguity goes, and whoever is left can finish.

The correction has limits. Skeen's model assumes that we know when a participant has crashed. In a network that delays messages without limit, slow and dead look the same, and Fischer, Lynch and Paterson proved that no deterministic protocol guarantees a decision in that setting with a single possible crash; they cite transaction commit as one form of the problem [@fischer1985]. Gray and Lamport later showed that two-phase commit is the special case, with no tolerance for a failed coordinator, of a protocol based on Paxos, with several acceptors in place of the single coordinator [@gray2006]. Blocking, then, isn't a fault of whoever wrote the code. It is what you pay for having only one place that knows the decision. The lesson on quorum and consensus deals with the rest.

The subject reached Brazilian research early. A 1992 master's dissertation at the University of São Paulo compared the two-phase and three-phase protocols using automata and specified a protocol for a local network; the abstract reports that the three-phase version proved more robust in the face of certain kinds of failure [@santos1992].

## Why almost nobody does this between a database and a queue
There is a standard for letting different products take part in the same commit: the XA specification, published by the X/Open consortium in 1991. It describes how a transaction manager asks each resource to prepare and commit. And it already foresees the awkward part: a prepared resource may take a **heuristic decision**, that is, commit or undo on its own to release what is locked, and that may leave the data inconsistent [@xopenxa, section 2.3.3]. The standard admits, in writing, that the promise may be broken in the name of operations.

The PostgreSQL manual gives today's version of the same warning. The command that prepares a transaction exists for external managers, not for applications. A prepared and forgotten transaction holds locks, gets in the way of the database's housekeeping and, in extreme cases, may lead it to shut down to protect itself [@pgprepare]. Restarting the server doesn't help: a correct database keeps those locks when it comes back, and someone has to decide the outcome by hand [@kleppmann2017, p. 363].

In practice, what do the studies find?

::: debate Is the distributed transaction dead?
**We didn't find it.** Laigner and colleagues examined nine open-source microservice applications and ten articles chosen from three hundred, and found no evidence of two-phase commit in any. In the survey of practitioners, only 11 answers ticked it, 6.79% of the total. Their explanation is the lack of usable abstractions and the fact that databases and queues don't speak the same protocol [@laigner2021, p. 3352 and 3356].

**It has birth defects between different products.** Kleppmann, Beresford and Svingen separate two cases. Among nodes of the *same* distributed database, some implementations have succeeded. Between different products, transactions can only use what all of them share, and the set is poor: blocking when the application fails during the prepare phase, no deadlock detection, and many systems that don't take part at all [@kleppmann2019, p. 45 and 47].

In his 2017 book, Kleppmann already said which route he prefers between different products: an event log with consumers that tolerate repeats. He presents this as an opinion. He admits that a better protocol may be possible, doubts that it would be adopted soon and recognises what the log doesn't give on its own, such as reading what you have only now written [@kleppmann2017, p. 492 and 502]. The proposal below, six years younger, can be read as an answer to that doubt. The connection is the lesson's.

**You can have a transaction without preparing.** In 2023, Kraft and colleagues proposed Epoxy, which uses a transactional database as coordinator and keeps versions of the records in the others. The others then only have to write durably, without knowing how to prepare. The measured cost was under 10% on read-mostly microservice workloads and 72% on write-heavy ones, and there is a strong condition: every access to the tables involved must go through Epoxy [@kraft2023, p. 2742-2743].
:::

**The three positions are compatible**, and the condition attached to each helps you decide. Inside a single distributed product, use its transaction. Between products you control entirely, a layer such as Epoxy is a research option worth watching. Between a database and a queue that other teams also use, the exclusivity condition fails, and what remains is to write in one place only.

## The detail that makes the way out possible
There is a reason why the pair of database and queue is more tractable than two bank accounts, and it is seldom stated. Two-phase commit exists because any participant may vote *no*: the destination account may be closed, the stock may have run out. James Cowling, in his thesis at MIT, isolated the case where this doesn't happen. He calls a transaction **independent** when all participants reach the same decision on their own, and observes that, if all are certain to commit, neither voting nor locks are needed; what remains is to make sure that all carry out their part in the same order [@cowling2012, p. 25].

A queue has no opinion about the transfer. It may be down, full or slow, but it has no *business rule* for refusing "t1 was paid". Passing failures are overcome by persistence. So once the fact is decided in the database, publishing needs no vote, only somebody who persists, and an order. This reading is the lesson's, not the thesis's, which deals with data repositories. It also marks the border: if the second resource *can* refuse on a rule (the card may decline the charge), announcing later isn't enough, and you need a saga, with a way back.

# quebre
## Publishing inside the transaction looks like a solution, and isn't one
Besides swapping the order, there is a third attempt that is very common: calling the queue *before* the `commit`, with the transaction still open. The reasoning is seductive. If publishing fails, the exception undoes the database. Try the four cases.

```python rodar
from itertools import product

for publish_ok, commit_ok in product([True, False], repeat=2):
    queue, database = [], []
    try:
        draft = ["t1"]
        if not publish_ok:
            raise ConnectionError("queue is down")
        queue.append("t1")
        if not commit_ok:
            raise RuntimeError("the commit failed")
        database += draft
    except (ConnectionError, RuntimeError) as error:
        reason = str(error)
    else:
        reason = "no error"
    print(f"database {len(database)}, queue {len(queue)}: {reason}")
```

Three cases end well. The second doesn't: the queue accepted the notice and the database commit failed afterwards. The notice is false and has already gone out. A `commit` may fail because of a constraint checked only at the end, a conflict between transactions, a lack of space, or a dropped connection. The open transaction covers the database. It doesn't reach the queue, even when the call is written *inside* the block. The indentation of the code fools the eye.

This version does two more kinds of harm. A fast consumer may receive the notice and query the database *before* the commit, and find no transfer. And the transaction stays open while the network answers, holding locks for a time that depends on another system.

## Other ways out that only move the problem
**The "after commit" hook.** Many frameworks offer a function that runs when the transaction commits. It removes the false notice, and that is good. The lost notice remains: the function lives in the memory of the process that may crash.

**Undoing when publishing fails.** Deleting the transfer if the queue refuses is a third write. By the intermediate state theorem, the crash may fall between the second and the third. Worse: somebody may already have read the transfer you are about to delete.

**Trying ten times.** It covers a slow queue. It doesn't cover a crash of the service, because the count of attempts also lives in memory. And when the reply is lost, each attempt may create a copy of the notice.

**A nightly job that corrects things.** It is a good safety net, discussed below. As the *only* mechanism, it turns a delay of milliseconds into one of up to a day, and it has to tell what is missing from what is still on its way.

## Comparing totals hides what you are looking for
The usual way to detect divergence is to compare sums. In this example there are five identifiers, and only `t3` matches without reservation. See what each query says.

```sql rodar
create table transfers (id varchar, amount integer, made_at timestamp);
create table notices (id varchar, amount integer);
insert into transfers values
  ('t1', 250, '2026-12-26 09:00:00'), ('t2', 300, '2026-12-26 09:01:00'),
  ('t3', 120, '2026-12-26 09:02:00'), ('t4', 500, '2026-12-26 09:09:58');
insert into notices values ('t1', 250), ('t3', 120), ('t9', 300), ('t1', 250);
select sum(amount) as database_total, (select sum(amount) from (select distinct * from notices)) as notices_total
from transfers where made_at < timestamp '2026-12-26 09:09:00';
select coalesce(t.id, a.id) as id,
       case when t.id is null then 'notice without fact'
            when a.id is null and t.made_at < timestamp '2026-12-26 09:09:00' then 'fact without notice'
            when a.id is null then 'still within the limit'
            when a.times > 1 then 'repeated notice'
            else 'matches' end as status
from transfers t
full join (select id, count(*) as times from notices group by id) a on a.id = t.id
order by id;
```

The totals agree: 670 and 670. A 300 fact without a notice was offset by a 300 notice without a fact. The second query, made key by key, finds both errors and also separates two other situations that aren't errors. The repeated notice is expected in almost every messaging system. The recent record is still within the time limit.

That limit deserves attention. Without it, every record in transit becomes a false alarm, and the team learns to ignore the alarm. With a limit that is too long, the error takes a while to show. A defensible starting point is the largest delay seen in normal running, with some slack, reviewed when volume changes. The next level has a whole lesson on daily reconciliation; here the design lesson is what matters: *compare by key, in both directions, with a time limit*.

## Each area had proof that the fault was the other's
A dual write usually joins two areas, and each of them sees one side only. When the sides disagree, the technical difference turns into an argument about who works badly. The scene is composite and fictional, with invented figures.

A nature park sells places on a trail through its website. The program saves the sale in the booking office database and then notifies the list at the gate. On Saturday there are 812 valid sales and 806 names at the gate. Eleven people arrive with no name on the list, the queue stops, and the first walk sets off 14 minutes late.

On Monday the director of the park, Ofélia, asks for explanations. Nestor, from the gate, says: "the booking office forgets to send them". Quitéria, from the booking office, replies: "every sale is here, with its payment. It's the gate that doesn't refresh the list". Both show their screens. Both screens are right about their own side.

Tarsila, who looks after the program, compares by key, in both directions:

| What turned up | How many | What had happened |
|---|---|---|
| A paid sale, with no name on the list | 9 | the notice of the sale was lost |
| A name on the list, with no valid sale | 3 | the notice of the **cancellation** was lost |
| A person with neither name nor sale | 2 | a place on another date |

The difference everyone was arguing about was 6. There were 12 errors. Three people got their money back and came in all the same, and nobody had complained about that.

### Two notebooks in a drawer
Tarsila asks how long this has been going on. Nestor opens a notebook with 37 names he has let in over the past five months, against the park's rule, because the person showed a receipt. Quitéria has a spreadsheet with 31 sales she had to check again. Neither knew about the other's record. Together they were the check the system lacked, done by hand and hidden.

Hiding them made sense. The notebook proved that Nestor broke the rule. The spreadsheet proved that Quitéria spent hours on something that "didn't happen". He is judged by the length of the queue. She is judged by requests for refunds. Each of them protected the visitors in their own way and, without meaning to, protected the fault as well.

### Why the blame goes to whoever is nearby
Nelson Repenning and John Sterman studied why process improvement fails in companies. One part of their explanation is useful here. People tend to look for a cause close to its effect, in time and in space. Whoever sees the defect leave someone's hands concludes that the failing is that person's, while the true cause may be far away and slow to show [@repenning2001, p. 76]. They also describe how the wrong conclusion confirms itself: managers push harder, the result improves for a while, and the improvement seems to prove that effort was missing [@repenning2001, p. 77].

The article deals with factories and product development, through cases and models, and not with programs that write to two places. The bridge is this lesson's. And there is a limit in the other direction: sometimes a person really does forget. Comparing by key helps with that too, because it separates forgetting, which has a name and a time, from the window, which has nobody inside it.

### The right repair doesn't end the conversation
| Route | Gains | Costs |
|---|---|---|
| Repair the program and say nothing | two weeks of work and no embarrassment | both stay convinced that it was the other's fault, and the notebooks go on |
| Compare by key 30 minutes before opening, on the three busy days | the cases show before the gate opens | three hours a week, adding up two people, and each area sees the other's errors |
| Give the gate the power to accept a receipt | nobody is sent home | someone gets in on a cancelled booking, and the park bears that loss |

Tarsila recommends the second route from the very next Saturday, and the third as a written rule for whatever slips through. The program changes later, with what the next lesson teaches. The price falls mostly on Nestor. The decision he used to take alone, kindly, becomes a procedure, and he stops being the one who sorts things out. It is worth telling him so, and asking what the notebook knows that the new rule doesn't know yet.

::: exercicio Open the second meeting
You have the table by key. The two areas arrive ready to defend themselves. Write your opening words, in up to six sentences.
:::
::: solucao
One version: "On Saturday there were 12 mismatches: 9 sales that didn't reach the gate and 3 cancellations that didn't either. All of them have the same cause, and it is in the program: it writes in one place, notifies the other, and sometimes stops halfway. Both screens were right. What I don't know yet is how often this happened before, and I think you have notes that would help. Whatever is in them will be used to find the fault. Ofélia, can you confirm that nobody will be called to account for letting in someone who had paid?"

**Marking, from 0 to 5.** Shows the errors in both directions, with figures (1). States the cause without swapping one culprit for another, "IT" included (1). Recognises that each area was right about what it saw (1). Asks for the notes and says what they are for (1). Promises only the protection that someone with the power to give it has confirmed (1). Anyone who reveals Nestor's notebook in front of the director without having spoken to him first loses a point.
:::

**One step up.** A principal who hears two areas with opposite proofs suspects that both proofs are good, and looks for the instant between them. The director has something less comfortable to see. For five months she asked each area to explain its own side, separately. She received two defences, and taught both of them to hide the notebook.

## Sampling hides it too
Another practice is to check a sample. Suppose you check 10 thousand records at random and find no difference. What can you claim? If a fraction $p$ is wrong, the chance of seeing no error in $n$ independent draws is $(1 - p)^n$. The largest $p$ compatible with that silence, at 95% confidence, is the one that makes this chance equal to 5%.

```python rodar
FACTS = 1_261_440_000
SAMPLE = 10_000

ceiling = 1 - 0.05 ** (1 / SAMPLE)
print(f"Clean sample: up to {ceiling:.4%} may be wrong")
print(f"Over a year, that still allows {ceiling * FACTS:,.0f} lost notices")
for name, lost in [("crash in the window", 1_460), ("queue down", 630_720)]:
    find = 1 - (1 - lost / FACTS) ** SAMPLE
    print(f"Chance that the sample shows at least one case of {name}: {find:.1%}")
```

Ten thousand clean records still leave room for hundreds of thousands of lost notices a year. And the sample hardly ever sees the loss from crashes, which is of the order of one in a million. It is useful for finding the frequent error, such as the `except` that swallows the failure. For the rare error, the comparison has to be complete.

## The commit itself may not be what it seems
The whole lesson treats the database `commit` as a fact: it was confirmed, so it is saved. Rebello and colleagues tested that assumption in 2020. They provoked failures in the call that tells the operating system to take data to disk, on three Linux file systems and five programs, among them PostgreSQL and SQLite. None of the handling strategies they found was sufficient, and in some cases data was lost or corrupted [@rebello2020]. These are failures injected in a laboratory, in versions of the time, so the study shows that it *can* happen, not how often.

The consequence for the dual write is a kind of divergence that no application code avoids: the queue knows a fact that the database has forgotten. That strengthens the case for checking in both directions. And it shows that "the database is the source of truth" is an architecture decision, held up by copies and checks, rather than a physical property.

## Testing the window instead of waiting for it
A crash in the middle seldom shows up by luck, but always shows up by method. The idea is to number the points between the steps and run the operation once for each point, crashing there. When a run finishes without crashing, every point has been visited. The crash is an exception that the operation's code doesn't catch, because a dead process runs no error handling.

```python rodar
import sqlite3


class Crash(BaseException):
    pass


class World:
    def __init__(self, crash_at):
        self.database = sqlite3.connect(":memory:")
        self.database.execute("create table facts (id text)")
        self.database.execute("create table notices (id text)")
        self.queue, self.steps, self.crash_at = [], 0, crash_at

    def point(self):
        if self.steps == self.crash_at:
            raise Crash
        self.steps += 1


def dual(m):
    m.point()
    with m.database:
        m.database.execute("insert into facts values ('t1')")
    m.point()
    m.queue.append("t1")
    m.point()


def single(m):
    m.point()
    with m.database:
        m.database.execute("insert into facts values ('t1')")
        m.point()
        m.database.execute("insert into notices values ('t1')")
    m.point()


def agrees(m):
    facts = m.database.execute("select count(*) from facts").fetchone()[0]
    notices = m.database.execute("select count(*) from notices").fetchone()[0]
    return facts == notices + len(m.queue)


def test(operation):
    bad, point = [], 0
    while True:
        m = World(point)
        try:
            operation(m)
        except Crash:
            bad += [] if agrees(m) else [point]
            point += 1
        else:
            return point, bad


for operation in (dual, single):
    points, bad = test(operation)
    print(f"{operation.__name__}: {points} crash points, fails at {bad}")
```

The test finds the window on the first pass and says where it is. It also shows that the single-transaction version passes at every point, including the one *between* the two insertions, where the database undoes the first.

It is worth noting what makes this cheap. Yuan and colleagues saw that 98% of the failures they studied show up with at most three nodes [@yuan2014, p. 253]. Anyone wanting to reproduce a defect of this kind seldom needs a large environment; they need to choose the point. The test has two blind spots. It crashes only where somebody has put a point, so a new write without one escapes. And it simulates the crash of the process, not of the machine, where the disk may lie as well.

## A dual write on purpose
There is one legitimate, temporary use: changing databases without stopping the service. During the change, the system writes to the old one and to the new one. What makes it acceptable is a set of conditions that the accidental dual write never has. One of the sides is declared the true one, and reads come from it. A failure on the other side loses nothing, because the difference is looked for by key and corrected from the true side. There is an end date. If any of the three is missing, the migration has become the system's permanent state. The next level deals with the method.

## What the evidence doesn't let us say
It pays to separate what is proved from what was observed.

- **Proved:** with separate writes there is a crash point that diverges. That doesn't depend on any study.
- **Observed in code:** the pattern appears in open-source applications. The sample of Laigner and colleagues has nine projects, chosen from a little over twenty popular ones. It shows that the pattern exists in code that many people read. It doesn't measure how frequent it is in company systems.
- **Reported by practitioners:** in the same study, 14.70% of the answers about difficulties asked for stronger guarantees across different databases, and one person described the practice as trial and error [@laigner2021, p. 3357]. That is the opinion of people who answered an online questionnaire.
- **Not found:** a public measurement of how many notices are lost to dual writes in production. The sums in this lesson use invented figures, and the proportion between the two sources of loss changes with them.

There is a parallel that helps with calibration. Bailis and colleagues analysed 67 Ruby on Rails applications and saw that integrity rules checked in the application were used more than 37 times as often as transactions. Up to 86.9% of those uses were safe even with concurrency; the remainder could corrupt data [@bailis2015]. The lesson applies here. Guaranteeing consistency in the application isn't always wrong. The hard part is knowing which side of the line each case falls on, and that means writing down the invariant, not only the code.

# agora
## Exercises with solutions

::: exercicio Recognise
Say whether there is a dual write, and which divergent state is possible, in each case. (a) A service inserts an order and an audit row in the same transaction of the same database. (b) A service saves a photo to file storage and then its address to the database. (c) A service inserts the order, commits, and opens another transaction in the same database to reduce the stock. (d) A service reads from the database and writes to the cache.

::: solucao
(a) No. One commit reaches both rows.

(b) Yes. There may be a photo with no record or, in the opposite order, a record that points at nothing. Here the order *matters*, because the two states have different costs: an orphan photo takes up space and can be collected later, while a broken address is seen by the customer. Saving the photo first and sweeping up the orphans is a legitimate choice, because the sweep is the mechanism that completes the middle.

(c) Yes. It is the same database with two commits. The possible state is an order with no stock reduction.

(d) Yes, in the sense of the race: the cache may hold a value that has already been replaced. A crash in the middle does no harm, because an empty cache is a correct state. The asymmetry between "empty" and "wrong" is what makes a cache more forgiving.
:::
:::

::: exercicio Work it out
A service commits 12 facts per second, has a 20 ms window and suffers 8 crashes a day. The queue fails 0.1% of the time and the error is ignored. Estimate the losses over 30 days from both sources. The team has time for only one repair this month. Which one?

::: solucao
There are on average $12 \times 0.02 = 0.24$ requests in the window. Over 30 days there are $8 \times 30 = 240$ crashes, so about $57.6$ lost notices. Through the queue, there are $12 \times 86{,}400 \times 30 = 31{,}104{,}000$ facts, and 0.1% of that is $31{,}104$.

The first repair is to stop ignoring the error. But there is a choice hidden in it: refusing the request when the queue fails brings down the service's availability. Saving the intention in the database solves both sources at once, so it is usually better to spend the month on that than on error handling that will be thrown away.
:::
:::

::: exercicio Three copies
Two writes leave 3 ms apart. Journeys are exponential, with a mean of 2 ms, and independent. What is the chance that two copies diverge? And that three copies aren't all the same?

::: solucao
The gap is worth 1.5 average journeys. Each copy swaps the order with probability $p = \tfrac{1}{2} e^{-1.5}$. Three copies agree if all swap or none swaps: $p^3 + (1-p)^3$.

```python rodar
import math

gap, mean = 3.0, 2.0
p = math.exp(-gap / mean) / 2
print(f"One copy swaps the order: {p:.3f}")
print(f"Two copies diverge:       {2 * p * (1 - p):.3f}")
print(f"Three copies disagree:    {1 - p**3 - (1 - p) ** 3:.3f}")
```

Adding copies raises the chance that some copy disagrees. The order has to be decided once, before it spreads.
:::
:::

::: exercicio Generalise the theorem
A program has to record the same fact in $n$ separate resources. Each step changes at most one. Prove that there are at least $n - 1$ points where a crash leaves the resources in disagreement. What does that say about "we are only adding one more destination"?

::: solucao
Let $s$ be the number of resources that already know the fact. It starts at 0, ends at $n$ and changes by at most 1 per step. So $s$ passes through every value in between, $1, 2, \dots, n-1$, at different instants. At each of them, at least one resource knows and at least one doesn't. That makes at least $n - 1$ points.

Each new destination adds at least one bad point. And the possible divergent *states* grow faster: any combination other than "all" or "none" counts, which gives $2^n - 2$. With three destinations there are 6; with five, 30. Publishing once to a place the others read from keeps the service's number of writes at one.
:::
:::

::: exercicio Qualifying exam: every joint decision has a moment of doubt
Two participants, P and Q, run a commit protocol. Each may give up alone before voting. At the end of a run with no failures, both commit. Suppose somebody wants a protocol **with no state of doubt**: at any point, if both crash at the same time, each can decide on returning by looking only at its own disk, and the decisions agree. Prove that such a protocol doesn't exist. Explain the link with the intermediate state theorem.

::: solucao
For each saved local state, call $d$ the decision the participant would take on returning alone: 0 to abort, 1 to commit. By hypothesis, $d$ is defined in every state.

Consider the failure-free run as a sequence of global states $G_0, G_1, \dots, G_m$, in which each step changes the disk of only one participant. In $G_0$ nothing has happened, and each must abort: if P committed alone from the initial state, it would contradict the run in which Q gives up before voting. So $d_P + d_Q = 0$ in $G_0$. In $G_m$ both have committed, and the sum is 2.

Each step changes one participant's disk, so it changes the sum by at most 1. Then the sum is 1 in some $G_k$. If both crash there and return in isolation, one commits and the other aborts. Contradiction.

It is the same proof as the intermediate state theorem, with "the decision I would take" in place of "what is saved". The way out is the same too: give up a hypothesis. Two-phase commit gives up "$d$ is defined in every state". It accepts a third value, *I don't know, I must ask*, and that is what we see as blocking.
:::
:::

## A research plan that fits in one semester
**Question.** How often do open-source projects that use a database and a queue commit to the database and publish afterwards, without recording the intention?

**Method.** Choose one language and two messaging libraries. Build the list of projects by a criterion written before looking at the code, for example recent activity and more than one service. Use static analysis to find functions in which a transaction commit is followed by a publication. Classify a sample by hand, with two independent people, and report the agreement between them.

**Measure.** The share of projects with at least one case; the share in which a publishing failure is ignored; the share with an outbox table or log capture.

**Threats.** Open-source projects don't represent company systems. The analyser misses cases where the framework publishes implicitly. And a case it finds may be acceptable: clearing a short-lived cache isn't the same as announcing a payment. So the manual classification has to record *what is lost* if the notice doesn't go out.

# lembrar
## What is still being debated
**Is it worth hiding the problem from the programmer?** One school wants the platform to offer the guarantee ready made. Epoxy is an example from the database side. Rodrigo Laigner's thesis, defended in Copenhagen in 2025, takes the same road for event-driven applications, and describes the starting point: popular platforms repeat the delivery until it succeeds, without guaranteeing single processing, and leave the coherence of the state to the developer [@laigner2025, p. 20]. The other school, Helland's, holds that business logic should deal openly with repeated messages and uncertainty, because only it knows the meaning [@helland2007]. My understanding, and this is a reading of the lesson's own, is that the two live together: the platform takes care of *delivering*, and the business takes care of what it *means* to arrive twice or late.

::: aberto Measuring the cost of correctness with failures switched on
Laigner and colleagues observe that two well-known performance benchmarks for microservices, DeathStarBench and TrainTicket, neither require atomicity nor consider the order and delivery guarantees of events, and they propose one that includes them [@laigner2025om]. The question that remains useful: how much does each level of guarantee cost *during and after a failure*, and not only in normal running? A viable experiment is to run the same load with a dual write, with an outbox table and with a transactional layer, bring processes down at random instants and measure divergence by key, delay and throughput. The main threat is the choice of crash instants: if they don't cover the window, the dual write will look correct. What would change the conclusion is a guarantee so cheap that the dual write had no defence left, even for disposable data.
:::

::: aberto Transactions between products without exclusivity
Epoxy requires every access to the tables to go through it [@kraft2023, p. 2748]. In companies, several teams access the same queue. Is it possible to give a partial, useful guarantee when only some take part? Investigating this first calls for a definition: which anomalies an outside participant may see, and which it may cause. The data would be the count of those anomalies as a function of the share of outside accesses. A proof that any share, however small, destroys the guarantee would close the question.
:::

## What to take to an architecture review
Four questions cover most cases. Which instruction commits each write, and what does it reach? If the process dies between the two, *who* will know, and by reading what? If the second write fails, does the code stop, retry or carry on? Can two writes to the same record arrive in different orders, and who decides which one counts?

If the answer to the second question is "nobody", there is a dual write with no mechanism for convergence. Sometimes that is acceptable, and then the acceptance should be in writing, with the name of whoever accepted it and what is lost. Saltzer, Reed and Clark gave the general criterion in 1984: certain functions can be complete only with the knowledge of those at the ends, and a lower layer may help with performance but can't replace them [@saltzer1984]. A reliable queue is a help. Knowing whether the fact and the notice agree is work for the ends.
