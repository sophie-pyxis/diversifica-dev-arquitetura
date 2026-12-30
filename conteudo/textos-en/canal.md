# ideia
## Queue and topic are two extremes of the same rule
The short lesson separates queue from topic with one question: do the readers do the same work? That question has a more general form, which covers both and whatever lies between them.

::: definicao Subscriber group
A channel has a set of **groups** $G$. Each group has one or more members. The delivery rule is: every message goes to **each** group, and inside the group it goes to **one** member.
:::

**With a single group**, full of members, you have a queue: each message, one worker. With several groups of one member each, you have a topic: each message, one copy per interested party. With several groups of several members, you have the most common case in companies: stock with three copies of the program, invoicing with two, and both receiving every order.

If $m$ messages arrive and nothing fails, there are $m \cdot |G|$ deliveries. The number of members doesn't appear in the sum. Adding a worker to a group divides the work; creating another group multiplies the deliveries. They are two different dials, and the mistake in the short lesson was turning one while believing it was the other.

This rule is written into a standard. MQTT 5.0, an OASIS standard widely used in devices, defines two kinds of subscription. In the ordinary kind, each client receives its own copy, and the text warns that it cannot be used to share load. In the **shared** kind, the message goes to only one of the sessions that share it, and the name of the group is part of the subscription [@mqtt5, section 4.8]. In Kafka, each partition of a topic is read by exactly one consumer in each group at any time [@kafka44, section The Consumer].

```svg alt="A topic at the top sends an arrow to three groups. The stock group has three members and only one receives. The invoice group has two members and only one receives. The audit group has one member, which receives" legenda="Count the bright arrows. Each group receives message p1 once. Inside the group, a single member keeps it. More members don't create more copies."
<svg viewBox="0 0 400 270"><rect width="400" height="270" rx="12" fill="#0f1419"/>
<rect x="130" y="14" width="140" height="38" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="39" font-size="16" fill="#e6edf3" text-anchor="middle">topic: p1</text>
<path d="M170 54 L74 92 M200 54 V92 M230 54 L326 92" stroke="#facc15" stroke-width="3" fill="none"/>
<rect x="14" y="94" width="118" height="160" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="73" y="116" font-size="15" fill="#6aaeff" text-anchor="middle">stock</text>
<rect x="142" y="94" width="118" height="160" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="201" y="116" font-size="15" fill="#34d399" text-anchor="middle">invoice</text>
<rect x="270" y="94" width="118" height="160" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="329" y="116" font-size="15" fill="#f472b6" text-anchor="middle">audit</text>
<rect x="26" y="128" width="94" height="32" rx="6" fill="#facc15"/><text x="73" y="149" font-size="15" fill="#0f1419" text-anchor="middle">1 has p1</text>
<rect x="26" y="168" width="94" height="32" rx="6" fill="#0f1419" stroke="#a9b7c6"/><text x="73" y="189" font-size="15" fill="#a9b7c6" text-anchor="middle">2 free</text>
<rect x="26" y="208" width="94" height="32" rx="6" fill="#0f1419" stroke="#a9b7c6"/><text x="73" y="229" font-size="15" fill="#a9b7c6" text-anchor="middle">3 free</text>
<rect x="154" y="128" width="94" height="32" rx="6" fill="#0f1419" stroke="#a9b7c6"/><text x="201" y="149" font-size="15" fill="#a9b7c6" text-anchor="middle">1 free</text>
<rect x="154" y="168" width="94" height="32" rx="6" fill="#facc15"/><text x="201" y="189" font-size="15" fill="#0f1419" text-anchor="middle">2 has p1</text>
<rect x="282" y="128" width="94" height="32" rx="6" fill="#facc15"/><text x="329" y="149" font-size="15" fill="#0f1419" text-anchor="middle">1 has p1</text></svg>
```

## Decoupling has three parts, and a queue delivers two and a half
Eugster and colleagues looked for what the many forms of publish and subscribe have in common. They arrived at three separations [@eugster2003, p. 115-116]:

- **In space.** The publisher holds no reference to the subscribers and doesn't know how many there are, and the reverse is also true.
- **In time.** The two sides don't need to be active at the same moment.
- **In synchronisation.** The publisher isn't blocked, and the subscriber can be notified while doing something else.

Their comparison contains a detail that nearly always gets lost. A queue separates in space and in time. In synchronisation, it separates only the producer's side: the consumer pulls the message and waits for it [@eugster2003, p. 120-121]. Many current products notify the consumer instead of waiting to be asked, and the line between the two has become less sharp. The 2003 table describes the systems of its day. The question behind it is still a good one: **who stands idle, and waiting for what?**

There is a fourth bond that none of the three separations cuts: meaning. If stock reads `quantity` as boxes and the shop publishes units, the two are decoupled in space, time and synchronisation, and wrong together.

## Three ways of saying what interests you
To subscribe is to declare an interest. The literature distinguishes how that declaration is made [@eugster2003, p. 120-123].

| Form | The person subscribes to | Who classifies | Limit |
|---|---|---|---|
| By topic | A name, such as `orders` | The publisher, beforehand | Fixed classification; a fine-grained interest demands many topics |
| By content | A condition, such as `amount > 500` | The channel, for every message | Filtering costs the channel work |
| By type | A structure, such as `OrderPaid` | The type system | The sides have to share the types |

The router in the short lesson is the second form made by hand: the condition lives in the router, not in the subscription. The work of Carzaniga and colleagues on the SIENA service described the tension between the two: giving subscribers the most expressive language without sacrificing the scale of delivery [@carzaniga2001, p. 333-334].

## A history in three turns
Queues grew up in products that offered guarantees of transaction, timing and order. Topics are related to group communication: subscribing to a topic is like joining a group that receives the same news [@eugster2003, p. 119-121]. The two meet in products called message-oriented middleware. One Brazilian example is Hermes, described by Calabria in a master's dissertation at the Federal University of Pernambuco. The abstract lists what was asked of such systems in 2004: volume, concurrency, delivery guarantees, fault tolerance, load balancing [@calabria2004].

The next turn was to keep the message after it has been read. In a log that only grows, reading doesn't erase: each group stores the position where it stopped. Kafka's documentation explains the gain: the state of a consumer in a partition becomes a number [@kafka44, section The Consumer]. Dobbelaere and Esmaili compare the two models in detail: in RabbitMQ, the routing decision happens in the broker, and the message ends up in queues; in Kafka, it goes into a log on disk that many consumers read by position [@dobbelaere2017, p. 1].

# imagine
## The butcher's ticket hides the customer who comes back
The analogy is right about the essential point: one ticket, one serving; one announcement, everyone hears. It misleads in two places.

At the butcher's, if the assistant faints with ticket 32 in her hand, everybody sees. In a queue, the system notices only that nobody confirmed, waits for a time limit and calls 32 again. If the assistant was only slow, two pieces of meat get cut.

And the loudspeaker stores nothing. Whoever came into the shop after the announcement didn't hear it. A topic may be like that, or it may keep messages for those who were away. Eugster and colleagues note that centralised systems tend to store messages, and that distributed ones, where the producer sends directly to everyone, generally don't [@eugster2003, p. 127]. Always ask: does a subscriber that was down for an hour receive what it missed?

# preveja
## The intuition that "the queue keeps the order" fails with two readers
The queue delivers in order. People conclude that the work finishes in order. Between delivery and completion there is processing time, and it varies.

Suppose there are two workers. One takes `p1`; the other takes `p2` after a time $d$. Working times are independent and follow the exponential distribution with mean 1, an assumption that keeps the arithmetic short. The chance that `p2` finishes first is

$$ \Pr[S_1 > S_2 + d] = \int_0^\infty e^{-s} \, e^{-(s+d)} \, ds = \frac{e^{-d}}{2} $$

If the two start together, the order is reversed half the time. If `p2` starts one average working time later, it is still reversed in 18% of cases.

```python rodar
import math
import random


def reversed_share(d, n=40_000, seed=7):
    r = random.Random(seed)
    return sum(r.expovariate(1) > r.expovariate(1) + d for _ in range(n)) / n


for d in (0, 1, 3):
    print(f"delay {d}: formula {math.exp(-d) / 2:.3f}, simulation {reversed_share(d):.2f}")
```

Notice that no failure was needed. Reversal is the normal behaviour of a queue with two readers. The MQTT standard acknowledges this: the ordered-topic guarantee, which the server must give by default, holds for **non-shared** subscriptions [@mqtt5, section 4.6].

## The intuition that "more readers will fix it" fails for another reason
When a consumer falls behind, the reflex is to add copies. In a partitioned topic, a partition is read by one member of the group at a time. With six partitions, the seventh member stands idle. And if all the backlog is in one partition, not even the second one helps. The next part shows the sum that decides.

# rodar
## Joining the queues shortens the wait; separating them preserves order
You have four workers. You can put them all on the same queue, or give each one its own queue and spread the messages between them. The load per worker is the same in both cases. The wait is not.

The reason is short to state: with separate queues, one may have people waiting while the worker of another is free. With a single queue, that doesn't happen. Smith and Whitt showed in 1981 that telephone engineers accepted this intuition, often believing the proof to be trivial or already published, and that this was not so for the two basic problems. They proved it for simple models of blocking and of delay [@smith1981].

For random arrivals and exponential working times, Erlang's formula gives the average wait. Here $c$ is the number of workers, $a$ is the total load offered, measured in busy workers, and $\rho = a/c$:

$$ C(c, a) = \frac{\dfrac{a^c}{c!\,(1-\rho)}}{\displaystyle\sum_{k=0}^{c-1} \frac{a^k}{k!} + \frac{a^c}{c!\,(1-\rho)}} \qquad W_q = \frac{C(c,a)}{c\,(1-\rho)} $$

$C$ is the chance of arriving and having to wait. $W_q$ is the average wait, measured in average working times.

```python rodar
from math import factorial


def wait(c, rho):
    a = c * rho
    top = a**c / factorial(c) / (1 - rho)
    chance = top / (sum(a**k / factorial(k) for k in range(c)) + top)
    return chance / (c * (1 - rho))


for c in (1, 2, 4, 8):
    print(f"{c} on one queue: {wait(c, 0.8):.2f} | {c} separate queues: {wait(1, 0.8):.2f}")
```

At 80% occupancy, four workers on a single queue make a message wait 0.75 of a working time. With four queues, it waits 4. Five times longer, with the same people. The result depends on the assumptions: random arrivals and an even spread between the queues. If the spread is uneven, separation does worse still.

So why would anyone separate? For order. If all the messages of one customer go to the same queue, with one reader, they finish in order. Kafka's partition is this trade turned into a dial: more partitions, more parallelism; inside each one, order; between them, no promise [@dobbelaere2017, p. 7]. The price of order per key is part of the wait that a single queue would save.

## Prefetching undoes the single queue without telling you
The sum above assumes that each worker takes one message at a time. In practice, the channel sends several ahead, so as not to pay a trip across the network per message. In RabbitMQ, this number is called *prefetch*: the most unacknowledged deliveries a consuming channel may hold. The documentation warns that raising it improves the rate of delivery and also increases what has been delivered and not yet processed [@rabbitconfirms].

Prefetched messages have left the common queue. They are in one worker's private queue. If each takes 50 ms and the prefetch is 100, the last one waits about five seconds behind the others, even if the colleague alongside is free. With a large prefetch, the single queue behaves like separate queues, and you pay the wait without gaining the order.

```python rodar
def finish(prefetch, jobs, workers=2):
    free = [0] * workers
    for i in range(0, len(jobs), prefetch):
        who = free.index(min(free))
        free[who] += sum(jobs[i : i + prefetch])
    return max(free)


jobs = [900, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50]
for prefetch in (1, 3, 6):
    print(f"prefetch {prefetch}: finishes at {finish(prefetch, jobs)} ms")
```

The first message is slow, and those reserved with it are stuck. This is a simplification: a real prefetch refills with every acknowledgement, and here it goes in blocks. The effect points the same way. Short, similar jobs call for a larger prefetch. Long or irregular jobs call for a small one, sometimes of one.

## The big customer sets the ceiling
When order is per key, the messages of one key can't be divided. This gives a limit that no extra machine overcomes.

::: teorema Ceiling on parallelism per key
Suppose each message has a key, messages with the same key are processed one at a time, and all have the same cost. If the most frequent key has a fraction $p_{\max}$ of the messages, then, with any number of workers, the gain over a single worker is at most $1 / p_{\max}$.
:::

::: demonstracao
Let $N$ be the number of messages and $s$ the cost of each. One worker takes $Ns$. The most frequent key has $N p_{\max}$ messages, processed in sequence, which takes at least $N p_{\max} s$. The whole job doesn't finish before that. The gain is at most $Ns / (N p_{\max} s) = 1/p_{\max}$.
:::

**If one customer accounts for 25% of the orders**, the gain stops at four times. With 6 partitions or with 60. The theorem recalls Amdahl's law, with the big key in the role of the part that can't be divided. It also points to the way out: choose a finer key. Perhaps order needs to hold per order number, not per customer.

The problem of uneven distribution is real and recent. The common strategy gives each consumer the same **number** of partitions. If partitions receive at different rates, that doesn't divide the work. Worse: adding a consumer may raise the load of the busiest one, because it changes who is grouped with whom.

```python rodar
rates = [9, 1, 8, 1, 7, 1, 6, 1]


def by_number(k):
    load = [0] * k
    for i, rate in enumerate(rates):
        load[i % k] += rate
    return max(load)


def by_rate(k):
    load = [0] * k
    for rate in sorted(rates, reverse=True):
        load[load.index(min(load))] += rate
    return max(load)


for k in range(3, 9):
    print(f"{k} consumers: the busiest takes {by_number(k):>2} by number, {by_rate(k):>2} by rate")
```

From five to six consumers, splitting by number gets **worse**, from 10 to 15. Splitting by rate hands the heaviest partition first to the consumer with most to spare. With four consumers it already reaches the floor, which is the partition with rate 9: no split goes below that, because a partition has one reader.

Landau and colleagues dealt with the case in which rates change over time. It is a problem of packing items of variable size, with a second cost: while a partition moves to another consumer, nobody reads it, and its backlog grows with the rate [@landau2024, p. 4-5]. In their scenario, with 32 partitions, the proposal used 15 consumers on average and had a 90th percentile of latency of 4.52 s. Splitting by number, with the same 15, had 217 s, and enlarging the group didn't reliably improve matters [@landau2024, p. 11-12].

Read these numbers with care. The paper's abstract doesn't mention that the latencies come out of a **calculation model** fed with generated rates, with a 5 s pause per move; the full text does [@landau2024, p. 10-11]. The part measured in production was the system's reaction time. The direction is the same as in the program above: counting partitions is not counting work.

## Two choices are worth almost as much as knowing everything
Between the single queue and separate queues there is a cheap middle way. The sender draws **two** queues at random and puts the message in the shorter one.

Mitzenmacher studied this model with random arrivals and exponential times of mean 1, at load $\lambda < 1$ per server. As the number of servers grows, the expected time in the system with $d \ge 2$ choices is bounded by

$$ T_d = \sum_{i=1}^{\infty} \lambda^{\frac{d^i - d}{d - 1}} \qquad \text{against} \qquad T_1 = \frac{1}{1 - \lambda} $$

with an error that vanishes as servers are added [@mitzenmacher2001, p. 1094-1095]. The exponent grows exponentially, and the sum is soon over.

```python rodar
def time_in_system(load, d, terms=12):
    if d == 1:
        return 1 / (1 - load)
    return sum(load ** ((d**i - d) // (d - 1)) for i in range(1, terms))


for load in (0.5, 0.9, 0.99):
    print(
        f"load {load:.0%}: "
        + ", ".join(f"{d} choice(s) {time_in_system(load, d):.2f}" for d in (1, 2, 3))
    )
```

At 99% load, the second choice brings the time down from 100 to 5.4. The third hardly helps. The result compares queues drawn **at random** with queues chosen between two. The single queue is still the best case; the gain here is not needing a central point that knows them all.

Can this be used with keys? Not directly: if the same key may go to two queues, its order is lost. Nasir and colleagues accepted that loss where order doesn't matter. Each key has two fixed homes, and each message goes to the emptier one at that moment. The state of the key is split in two, and an aggregator joins the pieces [@nasir2015, p. 2, 4].

```python rodar
import random


def spread(two_homes, workers=10, n=50_000):
    r = random.Random(5)
    homes = [r.sample(range(workers), 2) for _ in range(1000)]
    weights = [1 / (k + 1) for k in range(1000)]
    load = [0] * workers
    for key in r.choices(range(1000), weights, k=n):
        a, b = homes[key]
        load[b if two_homes and load[b] < load[a] else a] += 1
    return max(load) / (n / workers)


print(f"one home per key: the busiest takes {spread(False):.2f} times the average")
print(f"two homes per key: {spread(True):.2f} times the average")
```

The keys follow an uneven popularity, with the most common in 13% of the messages. In a real streaming system, the authors report up to 60% more throughput and up to 45% less latency than splitting by key [@nasir2015, p. 1-2]. The rule to take away: if the operation is a count or a sum, a key may have two homes, and the lesson [aula:tradutor] shows how to join the pieces. If the operation depends on order, one home only, and the ceiling of the big key remains.

# linhas
## A router divides the world, and you can check it
A content-based router is a list of rules. Each rule $R_i$ is the set of messages it accepts. For every message to have exactly one destination, the sets must meet two conditions:

$$ \bigcup_i R_i = M \quad \text{(nothing left out)} \qquad R_i \cap R_j = \varnothing \ \text{ for } i \neq j \quad \text{(nothing goes to two places)} $$

Failing the first gives a message with no route. Failing the second depends on the implementation: if the rules are tested in order, the first one wins, and the order of the file becomes a hidden business rule; if all are tested, the message goes out twice.

When the fields have few values, you can check every combination before releasing the router.

```python rodar
from itertools import product

rules = {
    "sending": lambda kind, country, urgent: kind == "digital",
    "packing": lambda kind, country, urgent: kind == "printed" and country == "BR",
    "express": lambda kind, country, urgent: kind == "printed" and urgent,
}


def check():
    for case in product(["digital", "printed"], ["BR", "PT"], [False, True]):
        accept = [name for name, rule in rules.items() if rule(*case)]
        if len(accept) != 1:
            print(case, "->", accept or "NO ROUTE")


check()
```

Two failures in eight cases, in a router with three rules that seemed reasonable. The urgent printed book in Brazil falls under two rules. The printed book for Portugal, not urgent, falls under none. The short lesson's `no route` channel collects the second case in production. The check finds it earlier.

With numeric fields, you test the boundaries: 499, 500 and 501 for a rule at 500. With free text, there is no complete list, and the fallback rule is compulsory.

## Filtering for millions of subscribers is a data structure problem
The direct way to find who wants a message is to test every subscription. The cost grows with their number. Aguilera and colleagues proved in 1999 that, for conditions reducible to conjunctions of elementary tests, the expected time can grow more slowly than linearly with the number of subscriptions, using linear space [@aguilera1999]. The idea is to arrange the tests so that similar subscriptions share questions. Fabret and colleagues went by way of engineering: combining data structures and careful use of fast memory, they reported 600 events per second with 6 million subscriptions in a typical workload [@fabret2001].

Kulik, in a doctorate at MIT, attacked the same point from another side: working out the relations between topics beforehand and handing the result to the routers in the network. The abstract reports that the processing speed surpassed that of a state-of-the-art content-based system, and describes this preparation as what sets the system apart [@kulik2004].

The three works disagree on where to put the effort, and each has its condition. If subscriptions change little and messages arrive in volume, preparing beforehand pays. If subscriptions change all the time, the preparation goes stale. In a company with twenty subscribers, none of this matters: test all twenty. The lesson for your design is another: **filtering in the channel saves network and spends the channel's processor; filtering at the subscriber does the opposite**. Choose the place where you have capacity to spare.

## One subscription can make another unnecessary
With several servers there is a second problem: how far does a subscription have to travel? SIENA answers with a relation between filters.

::: definicao Covering
Filter $f_1$ **covers** $f_2$ when every message accepted by $f_2$ is also accepted by $f_1$ [@carzaniga2001, p. 343].
:::

::: teorema Pruning subscriptions
A server has already forwarded filter $f_1$ to a neighbour. If $f_1$ covers $f_2$, forwarding $f_2$ to the same neighbour doesn't change the messages it sends back.
:::

::: demonstracao
The neighbour sends back every message accepted by some filter it received. With $f_1$ and $f_2$, it sends those accepted by $f_1$ or by $f_2$. As those accepted by $f_2$ are among those accepted by $f_1$, the union is the set for $f_1$. The server on this side receives everything it needs and applies $f_2$ locally for its own subscriber.
:::

**`amount > 0` covers `amount > 500`.** If a branch already subscribes to the first, the second needn't leave the building. SIENA uses this to prune the paths along which subscriptions spread [@carzaniga2001, p. 351]. The way back is delicate: when the wide filter is cancelled, the narrow ones it had made unnecessary have to be forwarded. Whoever stores only "what I have already sent" loses subscribers on cancellation.

The same study simulated ways of connecting the servers. The central server was expensive in nearly every scenario. The hierarchy did well with few producers and few subscribers, and lost its advantage as they grew, because every notification climbs to the root, whether or not anyone on the other side is interested. The network between peers, with subscription forwarding, was the most predictable [@carzaniga2001, p. 369-371]. These are simulations from 2001, for networks the size of the internet. The reasoning serves a company with branches: avoid making every message pass through head office.

## How many topics to create: counting what is thrown away
A single topic, `events`, is quick to find and expensive to read. One topic for each combination of fields is cheap to read and impossible to administer. Between the two there is a sum. Eugster and colleagues describe the choice: without a content filter, the subscriber discards what it doesn't want, or the topics have to be split [@eugster2003, p. 123].

Let $s_j$ be the fraction of the topic's messages that interest subscriber $j$. Of everything the channel delivers to it, $1 - s_j$ is waste. For $m$ messages and $k$ subscribers, the useless deliveries are

$$ D = m \sum_{j=1}^{k} (1 - s_j) $$

If ten systems subscribe to `events` and each uses 10% of it, there are 9 useless deliveries per message published. Splitting into ten topics brings the waste to zero and creates ten items with an owner, a schema, a retention period and permissions. Three questions help you stop in the middle:

1. **Does whoever reads one also read the other?** If so, join them. The order between them is also preserved.
2. **Do they need order between them?** `OrderCreated` and `OrderCancelled` for the same order do. In separate topics, the cancellation may be read first.
3. **Do they have the same owner and the same permissions?** One event with a tax number among public events forces the whole topic to follow the stricter rule.

The second question usually beats the others. Splitting by event type looks tidy and destroys the only order the channel was giving you.

## Changing the number of partitions shuffles the keys
The key chooses the partition through a sum such as `hash(key) % partitions`. The remainder changes when the divisor changes. From 6 to 8 partitions, how many keys stay where they were?

::: teorema Keys that stay
If the value $h$ of each key is uniform and you go from $P$ to $Q$ partitions, with $P < Q$, the fraction of keys that keep their partition is $P / \text{lcm}(P, Q)$.
:::

::: demonstracao
A key stays if $h \bmod P = h \bmod Q$. Call this common value $r$: $r < P$, and both $P$ and $Q$ divide $h - r$. So the least common multiple $L$ divides $h - r$, and $h \bmod L = r < P$, since $r < P \le L$. The converse is direct: if $h \bmod L = r < P$, both remainders are $r$. Of the $L$ possible remainders, $P$ will do.
:::

```python rodar
import zlib
from math import lcm


def stay(p, q, n=20_000):
    values = [zlib.crc32(f"customer-{i}".encode()) for i in range(n)]
    return sum(v % p == v % q for v in values) / n


for p, q in ((6, 8), (6, 12), (6, 7)):
    print(f"from {p} to {q}: theory {p / lcm(p, q):.0%}, measured {stay(p, q):.0%}")
```

From 6 to 8, three in every four customers change partition. The customer's old messages stay in the old partition, and the new ones go to another, read by another member. During the transition, that customer's order isn't guaranteed. Doubling loses less, half of them, and still loses. The remedy is to drain before changing, or to create a new topic and migrate. The lesson [aula:shard] shows schemes that move fewer keys.

## Order in the channel or order in the data
In 1993, Cheriton and Skeen criticised systems that offered causal or total order in the communication layer. They listed four limits, and each has an equivalent in today's queues [@cheriton1993, p. 46-48].

1. **The channel doesn't see everything.** A factory receives "start lot A" and soon afterwards "stop lot A". The two requests go through different servers, which use the same database. The database put the requests in order; the channel doesn't know that, and may deliver "stop" before "start". The database is a hidden channel.
2. **The channel orders messages, not groups.** A change that takes three messages needs a lock or a transaction. Once those exist, the channel's order is no longer needed.
3. **The channel doesn't know the rule.** Business constraints tend to be stronger than "arrived earlier".
4. **The channel charges everyone.** It delays messages that only *might* depend on one another.

Their remedy for the factory is a version number in the lot's record. With it, the receiver sorts things out alone, and the channel's order becomes dispensable [@cheriton1993, p. 47]. It is an application of the end-to-end principle, from Saltzer, Reed and Clark. On acknowledgement, they say what every team that runs queues ends up learning: knowing that the message arrived matters little; what the application wants to know is whether the destination **acted**. And even a network that removes duplicates doesn't help if the application itself sends the request again, because to the network they are two different messages [@saltzer1984, p. 5-6].

The 1993 paper started a well-known dispute, and the opposite position is also right. When all the facts about a key go through the same channel, order per partition is cheap and saves code in every consumer. The practical rule joins the two: use the channel's order to reduce the number of cases, and the version in the data to guarantee correctness.

## A guarantee is a sentence with assumptions
"At least once" and "in order" mean something only with the rest of the sentence. The table completes some promises with what they assume.

| Promise | Holds while | Stops holding when |
|---|---|---|
| Once, in the sender's order [@oki1993, p. 61] | Nobody crashes and the network isn't partitioned for long | There is a crash: it becomes at most once |
| In order within the partition [@dobbelaere2017, p. 11] | The producer has a single request outstanding at a time | Several are outstanding and one fails and is repeated |
| The broker confirmed [@dobbelaere2017, p. 10-11] | The confirmation waits for the write or the replicas | A setting confirms earlier, and the machine loses power |
| In order within the topic [@mqtt5, section 4.6] | The subscription isn't shared | The group has two members |

The two middle rows describe the versions studied in 2017. Products change their defaults, and idempotent producers relax the second one. The form of the question doesn't change: **always ask for the second and third columns**.

One case is surprising. In the RabbitMQ of that study, a message that matches no queue is also **confirmed**: the broker verified that it has no destination and considered the job done [@dobbelaere2017, p. 10]. The producer gets a green light for a message nobody will read. The short lesson's `no route` exists for this, and the product offers an equivalent diversion, which has to be configured.

# quebre
## The wrong group is a fault with no error message
In the short lesson, stock and invoicing read the same queue and each lost half. In production, the road to this fault is short: someone copies the configuration file from stock to create invoicing and forgets to change the name of the group. Nothing fails. The backlog even **shrinks**, because there are more readers.

Three signs help you find it.

1. **The backlog falls when a new system joins.** Independent systems shouldn't relieve one another.
2. **The count doesn't match.** With $m$ messages published, each group must confirm $m$ distinct messages. Compare per day and per group.
3. **The gap has a pattern.** The lost orders all come from certain partitions.

The second check fits in a query. It compares what each system **should** have with what it has, so it doesn't depend on the channel being right.

```sql rodar
create table orders as select * from (values ('p1'), ('p2'), ('p3'), ('p4')) t(id);
create table effect as select * from (values
  ('stock', 'p1'), ('stock', 'p3'), ('invoice', 'p2'), ('invoice', 'p4'), ('invoice', 'p4')) t(system, id);
create table expected as select * from (values ('stock'), ('invoice')) t(system);

select e.system,
       count(distinct p.id) as published,
       count(distinct f.id) as applied,
       count(f.id) - count(distinct f.id) as repeated
from expected e cross join orders p
left join effect f on f.system = e.system and f.id = p.id
group by e.system order by e.system;
```

The list of expected systems comes from outside, from a register. If it came from the effects table itself, a system that received nothing would vanish from the report.

## Copying to several queues by hand opens a failure window
Without a topic, a team may write the copying itself: for each interested party, send to its queue. If the program crashes after the first queue and before the second, stock has gone down and invoicing will never know. Repeating everything repairs invoicing and doubles stock.

With a topic, the shop makes **one** write, and the channel looks after the copies. The window hasn't vanished from the world: it has moved inside the channel, which was built to resume where it stopped. The other window remains, between the shop's database and the topic, the subject of the lesson [aula:duplaescrita].

The router has a similar window. It reads from one channel, writes to another and acknowledges the first. If it acknowledges before writing, a crash loses the message. If it writes before acknowledging, a crash repeats it. Choose to repeat, and make the destination cope.

## Decoupling in time has an expiry date
"The subscriber can be down" is true until retention runs out. Let $R$ be how long the channel keeps messages, $\lambda$ the arrival rate and $\mu > \lambda$ the rate at which the subscriber processes. If it stops for a time $T$, it comes back with a backlog of $\lambda T$ messages and needs

$$ T_{\text{recover}} = \frac{\lambda T}{\mu - \lambda} $$

to catch up with the present. The danger is in the denominator. With $\mu$ 10% above $\lambda$, a stoppage over a 48-hour weekend takes 480 hours, 20 days, to recover. During that period, the oldest message still unread is about $T$ old and getting younger; so the loss happens if $T > R$, and not because recovery is slow. What slow recovery takes away is slack: during those 20 days, a second stoppage adds its backlog to the first.

So size two things. Retention, by the longest stoppage you accept, with a margin. And spare capacity, by the recovery time the business can bear. Wendt, in a master's dissertation at Unisinos, in southern Brazil, studied raising and lowering the broker's capacity in the cloud automatically. The abstract reports a reduction of up to 81.2% in the time to handle a workload and throughput rising from 54.95 to 235.29 messages per second in one of the environments [@wendt2017]. That is another piece of the problem: it widens the channel, not the slow consumer.

## The topic that became a database, a contract and a bus
Three uses wear away the separation that the topic promised.

- **The publisher that looks back.** The shop publishes the order and waits for a reply event from stock before showing the screen. Coupling in time has returned, now harder to see. If you need the answer, call.
- **The field only one subscriber uses.** Invoicing asks for a new field, and the shop puts it in everyone's event. Later nobody knows who depends on it. Laigner and colleagues found recurring doubts about modelling events and about payloads that are too large [@laigner2024, p. 27, 30].
- **The router with a database lookup.** The route now depends on the state of the database at the moment the message went by. The same message, reprocessed tomorrow, goes somewhere else. The router has stopped being a function of the message, and reprocessing has stopped being reliable.

## The subscriber nobody invited
A topic frees whoever publishes from knowing who reads. The obligation to those people doesn't go away with it. Start with the exercise, before the story. The scene is composite and fictional, with invented figures.

A city's weather service publishes `rain_reading`: 48 rain gauges, one message a minute each. That is 69,120 messages a day. Celina, who looks after the topic, has been told to cut costs, and one reading every ten minutes would bring it all down to 6,912. The register shows five subscribers. A count of the groups that read shows nine.

::: exercicio Write to people you don't know
Write the notice of change that Celina sends to the five on the register and posts on the city council's noticeboard for the four unknown ones. Up to six sentences.
:::
::: solucao
One version: "From 3 May, `rain_reading` will go from one reading a minute to one every ten minutes, to reduce costs. If you use the daily average, you shouldn't notice. If you decide something **while** it is raining, you may be harmed, and you are the person I most need to find. Four programs read the topic without being on the register, and there is no problem in coming forward now. Reply by 12 April saying what your program decides and how many minutes it can bear to wait. If this would hurt someone, the change waits."

**Marking, from 0 to 5.** Says what changes, when and why (1). Describes the use that will be harmed, so that the person recognises themselves (2). Takes away the fear of whoever isn't on the register (1). Asks for a fact that changes the decision, with a date (1). "Please check for impacts" scores zero: it hands over the work and helps nobody find out whether it concerns them.
:::

### Who replied
Ismael, from the transport department, wrote back the same day. His program reads six gauges near three underpasses. If the rain gets heavy, it sends the school minibuses another way. The water there rises in about eight minutes. With one reading every ten, the warning may arrive after the water.

Why had he never registered? Because he tried. The form asked for three signatures, and the last one took six weeks. Term started in two. He had a credential from another project, the topic was open, and the program worked. After that, coming forward meant confessing.

Lourival, who runs the platform, created the form for a good reason: a year earlier, a topic with residents' addresses had been read by someone who shouldn't have. He applied the same rule to everything, from rain to identity numbers. None of the three acted badly. The result was a decision about children resting on a subscriber that officially didn't exist.

### Why those who consume are slow to speak
Cleidson de Souza and colleagues followed, for 11 weeks, a software project with 57 people in five teams. The interfaces between the teams did what is expected of them: each one worked without waiting for the other. The side effect was losing sight of the other. Some people published an interface without knowing who consumed it, and some changes never reached those who depended on them. And some consumers avoided asking, so as not to seem to be applying pressure [@desouza2004, p. 2-3 and 5-6 of the PDF].

It was one company, with calls between programs, and not topics. In a topic, this lesson supposes that the effect is stronger, because anonymity is the feature itself. The study didn't measure that.

### Three routes, and what each takes from someone
- **Switch it off for an hour and see who complains.** It finds everyone fast. Here, it might find a minibus in the water. It only serves where the gap hurts nobody.
- **Keep everything by the minute.** Nobody is hurt, and Celina explains on her own why she didn't cut the cost.
- **Six gauges by the minute and 42 every ten.** That is 14,688 messages a day, 79% fewer, and not 90%. Celina falls short of the target and has two rhythms to maintain.

They choose the third. The register changes with it. For topics without personal data, it becomes a record of three lines, with no approval: who reads, what it decides, whom to call. In return, only those on the register are guaranteed 30 days' notice. Lourival loses the gate that protected him, and asks, with reason, who will answer if a topic is classified wrongly. The answer is written down: whoever publishes it. That is one more task for Celina, who had started the week wanting to cut one.

**One step up.** Every month, a principal compares the list on the register with the groups that really read, and treats the difference as a measure of the **register**, and not of other people's discipline. A director notices that she asked two people, in different months, for a cost cut and for access control, and asked neither what the other rule would do. Ismael went round a process that she had approved.

## What product comparisons measure
Dobbelaere and Esmaili published one of the best-known comparisons between Kafka and RabbitMQ. The paper shows good practice: it defines criteria first, separates reasoning from measurement, and warns that its decision table oversimplifies the problem [@dobbelaere2017, p. 23]. One lesson outlives the numbers. In the Kafka they tested, throughput rose with the partitions up to a point and then fell; on that server, the peak was close to 200 [@dobbelaere2017, p. 17]. Everything ran on a single machine, for 60 seconds per test [@dobbelaere2017, p. 13]. The peak will be different on yours, and there is one. It also shows the limit of the genre. It is from 2017, and both products have changed. In that portrait, one consumer per partition was the rule in Kafka. The current documentation includes share groups: several consumers read the same partition, each record is acknowledged on its own and attempts are counted [@kafka44, section The Share Consumer]. The difference "Kafka is a log, RabbitMQ is a queue" has grown weaker. Decide by the semantics you need, and check the documentation of the version you will use.

# agora
## From the group to the ceiling
::: exercicio How many deliveries?
A topic receives 1,000 orders. Stock has 3 copies in one group, invoicing has 2 in another and audit has 1. How many deliveries happen, without failures? And if invoicing goes up to 5 copies?
:::
::: solucao
There are three groups, so 3,000 deliveries. With 5 copies of invoicing, there are still 3,000. The number of members doesn't enter the sum. What changes is how many orders each copy of invoicing receives: from 500 to 200, on average.
:::

::: exercicio Queue, topic or call?
Choose for each case: (a) producing thumbnails of uploaded photos; (b) announcing that a customer has changed address; (c) confirming there is a balance before opening the turnstile.
:::
::: solucao
(a) Queue: the copies of the generator are interchangeable. (b) Topic: billing, delivery and customer records do different things with the same fact. (c) Direct call: the person is standing at the turnstile, and the answer decides the next step.
:::

::: exercicio The seventh consumer
A topic has 6 partitions and a group with 6 consumers, all falling further behind. Someone suggests going up to 12 consumers. What happens? And with 12 partitions and 12 consumers, where 30% of the messages come from a single customer and order is per customer?
:::
::: solucao
With 6 partitions, six of the twelve stand idle, because each partition has one reader per group. The backlog doesn't change. With 12 and 12, the ceiling is $1/0.30 \approx 3.3$ times the throughput of one consumer, because of the big customer. The other partitions recover, and that customer's doesn't. Before adding partitions, measure the backlog of each one. If it is a single one, the way forward is a finer key, or cheaper processing.

Remember too that going from 6 to 12 partitions keeps half the keys in place. The other half loses its guarantee of order during the transition.
:::

::: exercicio Who covers whom?
A branch subscribes to: (a) `amount > 100`; (b) `amount > 500 and country = BR`; (c) `country = BR`; (d) `amount > 50`. Which filters have to go to head office? What happens when (d) is cancelled?
:::
::: solucao
(d) covers (a), because whatever is above 100 is above 50. (d) also covers (b), which demands more than 500. (c) covers (b) by another route. (c) and (d) don't cover each other: an order of 10 in Brazil fits only (c), and one of 80 in Portugal fits only (d). So (c) and (d) go.

When (d) is cancelled, (a) loses what made it unnecessary and has to be forwarded. (b) is still covered by (c). A server that doesn't store **why** it stopped forwarding (a) forgets it, and the branch stops receiving orders above 100 from outside Brazil. No error appears.
:::

::: exercicio Repair the router
Repair the three rules checked earlier in this lesson so that each combination has exactly one route. The urgent printed book must go to `express` in any country.
:::
::: solucao
Write the rules without depending on their order: `sending` accepts `digital`; `express` accepts `printed` and urgent; `packing` accepts `printed`, not urgent and `BR`; `export` is missing, for `printed`, not urgent and outside `BR`. The four are disjoint: the first differs from the others by kind, the second from the last two by urgency, and the last two by country. And they cover everything, because the three fields exhaust the cases. The `export` route was not a technical detail: someone from the business has to say what to do with those orders. The program found a question, and not only a fault.
:::

::: exercicio What does order cost?
This one would fit in a qualifying examination. Messages arrive at random, with $c$ workers and exponential times of mean 1, at occupancy $\rho$. (a) Show that, with $c = 2$, the wait on the single queue is $\rho^2 / (1 - \rho^2)$. (b) Compare with two separate queues, each with half the arrivals. (c) What happens to the ratio between the two when $\rho \to 1$? Interpret it.
:::
::: solucao
**(a)** With $c = 2$, $a = 2\rho$. The top term is $\dfrac{(2\rho)^2}{2(1-\rho)} = \dfrac{2\rho^2}{1-\rho}$. The denominator is $1 + 2\rho + \dfrac{2\rho^2}{1-\rho} = \dfrac{(1+2\rho)(1-\rho) + 2\rho^2}{1-\rho} = \dfrac{1+\rho}{1-\rho}$. So $C = \dfrac{2\rho^2}{1+\rho}$ and
$$ W_q = \frac{C}{2(1-\rho)} = \frac{\rho^2}{(1+\rho)(1-\rho)} = \frac{\rho^2}{1-\rho^2} $$

**(b)** Each separate queue has one worker at occupancy $\rho$, and the wait is $\rho/(1-\rho)$. Check with $\rho = 0.8$: 1.78 against 4.00, the program's numbers.

**(c)** The ratio is
$$ \frac{\rho/(1-\rho)}{\rho^2/(1-\rho^2)} = \frac{1+\rho}{\rho} \longrightarrow 2 $$
Close to saturation, splitting in two doubles the wait. At low load, the ratio grows without limit, but both waits are tiny, and the absolute difference doesn't matter. The price of order per key, in time, weighs only when the system is busy. That is also when nobody wants to revisit the design.
:::

## A small research plan
**Question.** In a set of real topics, how much of the ceiling on parallelism is lost to uneven keys?

**Data.** A public record of events with author and time, such as the open history of a large code repository. Treat the author as the key. **Method.** For each hour, work out $p_{\max}$ and the ceiling $1/p_{\max}$. Then spread the keys over 6, 12 and 24 partitions and measure the load of the fullest. **Expected result.** A curve that stops rising at some number of partitions. **Threats.** Automated authors concentrate events and may not exist in your domain; show the results with and without them. All messages were treated as having the same cost.

# lembrar
## The two dials, and what each one charges
Think of the channel as two dials. The number of **groups** says how many different jobs exist. The number of **members** says how many hands each job has. The first costs deliveries. The second costs order, or else it is held by the ceiling of the key.

```svg alt="Bar chart of the average wait at 80 per cent occupancy: separate queues wait 4 working times; a single queue with 2 workers waits 1.78; with 4, 0.75; with 8, 0.29" legenda="Shorter bars are better. Occupancy is the same in all of them: 80%. Whoever wants order per key stays on the top bar; whoever accepts any order moves down."
<svg viewBox="0 0 400 230"><rect width="400" height="230" rx="12" fill="#0f1419"/>
<text x="16" y="26" font-size="15" fill="#a9b7c6">Average wait, in working times</text>
<text x="16" y="62" font-size="15" fill="#e6edf3">separate</text><rect x="120" y="46" width="220" height="24" rx="4" fill="#fb8b8b"/><text x="348" y="63" font-size="15" fill="#fb8b8b">4.00</text>
<text x="16" y="104" font-size="15" fill="#e6edf3">shared by 2</text><rect x="120" y="88" width="98" height="24" rx="4" fill="#6aaeff"/><text x="226" y="105" font-size="15" fill="#6aaeff">1.78</text>
<text x="16" y="146" font-size="15" fill="#e6edf3">shared by 4</text><rect x="120" y="130" width="41" height="24" rx="4" fill="#6aaeff"/><text x="169" y="147" font-size="15" fill="#6aaeff">0.75</text>
<text x="16" y="188" font-size="15" fill="#e6edf3">shared by 8</text><rect x="120" y="172" width="16" height="24" rx="4" fill="#6aaeff"/><text x="144" y="189" font-size="15" fill="#6aaeff">0.29</text>
<path d="M120 38 V206" stroke="#a9b7c6" stroke-width="2"/></svg>
```

## The debate that changed shape
::: debate Where should the intelligence live?
Carzaniga and colleagues put selection and delivery in the infrastructure, so that it could serve very different applications [@carzaniga2001]. Cheriton and Skeen argued that ordering in communication solves the problem in the wrong place [@cheriton1993]. Kafka stood close to the second side: the channel stores and delivers by position, and the reader decides the rest. RabbitMQ kept routing in the broker [@dobbelaere2017, p. 1]. Share groups now bring to Kafka a little of the per-message memory it had removed from the broker [@kafka44, section The Share Consumer]. The lesson's reading: the pendulum doesn't point to a winner. It shows that the cost of remembering each message pays for long, independent tasks, and doesn't pay for large, ordered flows.
:::

## Open problems
::: aberto Order per key with shared work
The ordinary group gives order and ties a partition to one reader. The share group divides the partition and acknowledges record by record. The two homes of Nasir and colleagues balance the load and lose the order [@nasir2015, p. 4]. **Question:** how much is gained by a scheme that locks only the key being processed and frees the others? **How to investigate:** simulate the three modes with keys of uneven popularity and measure waiting, the memory needed to remember locked keys and the number of reversals. **Threat:** exponential times hide messages that take a hundred times longer; repeat with heavy-tailed times. **What would change the conclusion:** if the table of locked keys costs as much as per-message state, the advantage disappears.
:::

::: aberto Adjusting consumers without stopping the reading
Landau and colleagues show that the two objectives compete: in the scenario with most variation, their proposal cut the cost of moving by 23% at the price of 8.8% more consumers [@landau2024, p. 14]. **Question:** which rule decides when the move is worth the pause? **Method:** replay recorded workloads with and without demand forecasting. **Threat:** recorded workloads don't react to slowness; real customers try again and change the load themselves.
:::

::: aberto Noticing the subscriber that is missing
If the publisher doesn't know who subscribes, nobody in the channel knows that a subscriber **should** exist. Laigner and colleagues report how hard it is to observe disruptions in the flow of events between services [@laigner2024, p. 32]. **Question:** can we infer, from history, which effects should follow each event, and raise an alert when one is missing? **Data:** traces with pairs of event and effect. **Threat:** rare effects look like missing ones. **What would change the conclusion:** a compulsory register of subscribers, with an owner, might solve the same problem with no inference at all.
:::
