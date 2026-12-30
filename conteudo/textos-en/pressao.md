# ideia
## The consumer produces empty places
The best definition of backpressure is old and fits in a symmetry. In his lecture notes on cooperating processes, Dijkstra links a producer and a consumer through a space with $N$ places and observes that the two roles are the same: the consumer consumes items and **produces empty places**; the producer consumes empty places and produces items. One semaphore counts items, another counts vacancies, and each side waits when its counter reaches zero [@dijkstra123, section 4.3].

::: definicao Backpressure
A data path has backpressure when a lack of capacity at one point reduces, within a bounded time, the intake rate of the points before it, without discarding accepted work and without any queue growing without limit.
:::

The definition makes three demands, and each rules out an imitation. **Reduces the intake**: an alarm on a dashboard isn't backpressure. **Within a bounded time**: a warning that takes ten minutes lets in ten minutes of excess. **Without discarding what was accepted**: this separates backpressure from shedding, the subject of the lesson [aula:descarte]. When the pressure reaches the edge of the system and meets someone you can't slow down, the two meet: a 429 refusal is shedding for whoever receives it, and backpressure for whoever knows how to obey.

## Three ways for the warning to travel back
| Form | How it works | Where it appears |
|---|---|---|
| Blocking | The writer stops until there is a vacancy | `await queue.put`, writing to a file or socket |
| Credit | The receiver says how much it accepts; the sender counts down | HTTP/2, Reactive Streams |
| Indirect signal | The sender infers the squeeze from loss or delay | TCP |

In HTTP/2, the window is a credit in bytes, starts at 65,535 for each stream and for the connection, and the receiver renews it with a dedicated message. One detail of the standard changes designs: the control holds between the two ends of **one hop**, not from the client to the last service [@rfc9113, section 5.2.1]. If there is a proxy in the middle, the warning only reaches the origin if the proxy passes it on.

Reactive Streams puts the credit in items: the receiver asks for $n$ elements, and the initiative's text says what it is for, to allow the queues between threads to be bounded. And it adds a condition: the warning itself must not block, or the benefit of working asynchronously is lost [@reactivestreams].

QUIC, the basis of HTTP/3, changed one detail that teaches a lot. In HTTP/2, the receiver sends **increments** to the window. In QUIC, it sends the **total** it accepts since the start, and a value smaller than one already announced has no effect [@rfc9000, section 4.1]. The consequence is our reading: a repeated or out-of-order message doesn't spoil the sum. If you design a credit between services of your own, where messages get repeated, send the total, not the difference.

## Flow control and congestion control
They are two problems with the same face.

- **Flow control** protects the receiver. The limit has an owner, who can say how much fits.
- **Congestion control** protects what lies in the middle, shared among strangers. Nobody knows how much fits, and the capacity changes.

Jacobson describes the second starting from a disaster. In October 1986, throughput between two sites 400 yards apart fell from 32 thousand bits per second to 40 [@jacobson1988, p. 1]. The principle he proposes is **conservation**: in equilibrium, a new packet only enters when an old one leaves [@jacobson1988, p. 2]. Read the sentence again with "task" instead of "packet" and you have the work-in-progress limit of any system.

The distinction decides the design. Between your import and your database, use credit or blocking. Between a thousand clients you don't know and your API, nobody has the number, and the client has to search for the pace.

One last confusing term: *backpressure routing*, common in network research, is a method that chooses where and what to send from the differences between queues. It is a relative, used for instance in Wu's thesis on overloaded networks [@wu2024], and is not the subject of this lesson.

# imagine
## The draining rack is a good model, with one gap
The rack gets Dijkstra's symmetry right: each plate Rute takes **is** the permission for Caio to wash another. Nobody needs to count aloud.

It hides distance. Caio sees the rack at the very moment it fills. In a system, the warning travels, and while it travels more plates leave the sink. Those plates in the air need somewhere to land. It is this slack, and not the average number of plates, that sets the minimum size of a distant rack.

And it hides the visitor. If a guest brings plates without looking at the rack, stopping Caio doesn't help. Backpressure only reaches those who listen.

# preveja
## Intuition asks for a larger queue
We found no measurement of how people get this subject wrong. The mistake that the sums refute most strongly is this one: "we lose requests because the queue is small; make the queue larger".

::: teorema No queue fixes a constant excess
If $\lambda$ items arrive per second on average, at most $\mu$ leave and $\lambda>\mu$, then the fraction lost, with any finite queue, is at least $1-\mu/\lambda$ in the long run.
:::

::: demonstracao
What is accepted either leaves or is in the queue. In a time $t$, at most $\mu t$ leave, and the queue holds at most $K$. So the accepted items are at most $\mu t+K$. About $\lambda t$ arrived. The accepted fraction doesn't exceed $(\mu t+K)/(\lambda t)$, which tends to $\mu/\lambda$ as $t$ grows. The size $K$ vanishes from the sum.
:::

In the lesson, with 120 against 100, the minimum loss is one sixth. The queue of a million only postpones the bill.

The second wrong guess is about the way back. A 10-minute stop in a service that receives 100 a second and copes with 120 doesn't take 10 minutes to absorb. 60,000 items pile up, and the spare capacity is 20 a second: **50 minutes**. In general, a stop of length $D$ takes $D\rho/(1-\rho)$ to disappear, with $\rho=\lambda/\mu$. At 95% utilisation, nineteen times the length of the stop.

# rodar
## A long queue can take useful work to nothing
The short program shows the wait growing. What it doesn't ask is what happens when whoever asked **gives up**. Here 120 arrive per second, the service handles 100, and each person waits at most 1 second. Those who gave up stay in the queue, because the server doesn't know.

```python rodar
from collections import deque


def useful_per_second(limit, newest_first=False, patience=100):
    queue, useful = deque(), 0
    for step in range(6000):
        for _ in range(2 if step % 5 == 0 else 1):
            if len(queue) < limit:
                queue.append(step)
        arrived = queue.pop() if newest_first else queue.popleft()
        useful += step - arrived < patience
    return useful / 60


for limit in (50, 80, 200, 10_000):
    print(f"limit {limit:>6}: {useful_per_second(limit):5.1f} replies in time per second")
print(f"no limit, newest first: {useful_per_second(10_000, True):5.1f}")
```

Each step is worth 10 ms. With a limit of 50 or 80, all 100 requests handled per second are useful. With a limit of **200**, the result is almost the same as the queue without a limit: 10 in 100. The server works all the time, and nine in ten replies reach someone who has already left.

```svg alt="Four bars of replies in time per second. Limits of 50 and 80 give 100. Limits of 200 and 10 thousand give 10." legenda="Bars: replies in time per second, out of a possible 100. The dashed line separates the queues that fit within a 1-second wait from those that don't."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M20 200H380" stroke="#a9b7c6" stroke-width="2"/><rect x="34" y="50" width="62" height="150" fill="#34d399"/><rect x="118" y="50" width="62" height="150" fill="#34d399"/><rect x="220" y="185" width="62" height="15" fill="#fb8b8b"/><rect x="304" y="185" width="62" height="15" fill="#fb8b8b"/><path d="M200 24V200" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><g font-size="16" text-anchor="middle" font-weight="700"><text x="65" y="42" fill="#34d399">100</text><text x="149" y="42" fill="#34d399">100</text><text x="251" y="176" fill="#fb8b8b">10</text><text x="335" y="176" fill="#fb8b8b">10</text></g><g font-size="15" text-anchor="middle" fill="#e6edf3"><text x="65" y="221">50</text><text x="149" y="221">80</text><text x="251" y="221">200</text><text x="335" y="221">10,000</text></g><text x="200" y="243" font-size="15" fill="#a9b7c6" text-anchor="middle">places in the queue</text><text x="292" y="60" font-size="15" fill="#facc15" text-anchor="middle">wait longer</text><text x="292" y="80" font-size="15" fill="#facc15" text-anchor="middle">than patience</text></svg>
```

This refines the rule in the short part. The size of the queue is the throughput times the acceptable wait, and the acceptable wait has to be **shorter than the deadline of whoever asked**. With a patience of 2 seconds, 200 places will do. With 1 second, 200 places are a silent disaster, because the dashboard shows 100 requests handled per second and no errors.

The last line of the program shows another way out: serve the newest first. Whoever has only now arrived is still waiting. The price is cruel and clear: the oldest are never served. It suits a screen, not ledger entries.

## What variation charges
So far everything arrived at a steady pace. With random arrivals, a queue loses items even with capacity to spare. The most widely used model, Poisson arrivals, one server with exponential time and at most $K$ items in the system, gives the loss

$$ P_K = \frac{(1-\rho)\,\rho^K}{1-\rho^{K+1}} \quad (\rho\ne1), \qquad P_K=\frac{1}{K+1} \quad (\rho=1) $$

```python rodar
def bounded_queue(use, places):
    weights = [use**n for n in range(places + 1)]
    chance = [p / sum(weights) for p in weights]
    inside = sum(n * c for n, c in enumerate(chance))
    loss = chance[-1]
    return loss, inside / (use * (1 - loss))


print("use    places    loss   time in the system (in service times)")
for use in (0.8, 0.95, 1.2):
    for places in (10, 50, 200):
        loss, time = bounded_queue(use, places)
        print(f"{use:<7}{places:>6}{loss:>8.1%}{time:>10.1f}")
```

Compare the blocks. At 80% utilisation, going from 10 to 50 places removes a 2.3% loss and costs almost no time: the queue is doing what it is good at, absorbing variation. At 120%, going from 50 to 200 places doesn't change the loss, 16.7%, which is the theorem's limit, and quadruples the time. **The same decision is excellent in one case and useless in the other.** Before you touch the size, find out whether the excess is temporary.

# linhas
## How much has to fit on the way
In line 4 of the program, the producer knows at once how many places there are. With distance, the credit takes time to return. Let $W$ be the window, the number of items that may be on the way without confirmation, and $R$ the round-trip time.

::: teorema Throughput with a window
If the sender may only have $W$ unconfirmed items, each confirmation returns at least $R$ after sending and the consumer processes at most $\mu$ per second, throughput doesn't exceed $\min(\mu,\ W/R)$.
:::

::: demonstracao
The limit $\mu$ is the consumer's capacity. For the other, apply Little's law to the set of unconfirmed items: there are at most $W$ of them, and each stays at least $R$ in that set. Throughput is the average number of items divided by the time they stay, at most $W/R$.
:::

The smallest window that wastes no capacity is $\mu R$, the product of throughput and delay. With HTTP/2's initial window, 65,535 bytes, and a 100 ms round trip, each stream is stuck at 655 thousand bytes per second, about 5.2 megabits, however fast the network. The standard itself warns that a window smaller than that product limits throughput [@rfc9113, section 5.2.3].

Hence a tension that never goes away. A small window wastes capacity when the path is long. A large window is a queue: everything beyond $\mu R$ doesn't raise throughput and only waits.

## Credit limits the queue; a rate limits only the intake
There are two ways to say "go slower": "have at most $W$ items open" or "send at most $r$ per second". They look equivalent on the day they are configured.

::: teorema What each limit guarantees
With a credit $W$, the consumer's queue never exceeds $W$, whatever its speed. With a rate $r$, if the consumer drops to $\mu'<r$, the queue grows by $r-\mu'$ per second for as long as the drop lasts.
:::

::: demonstracao
In the first case, every item in the queue is open, because it only stops being so when it is consumed, and at most $W$ are open. In the second, each second $r$ enter and at most $\mu'$ leave, and nothing in the rule looks at the difference.
:::

A rate protects against a greedy client and is useful for charging and sharing. Credit protects against a sick consumer. A limit of 100 a second, calibrated with a healthy database, becomes a queue without a limit on the day the database does 60. Many interfaces need both.

Parks arrives at credit by another path, without mentioning networks. To bound each channel of a program, he adds a return channel with $b$ tokens. The producer spends one token per item; the consumer gives one back. The sum of items and tokens is constant, so the channel never exceeds $b$, in any execution order [@parks1995, p. 45-46]. It is this lesson's draining rack, with a proof. He also compares the two possible engines: producing as soon as there is data, or only when someone asks. **Neither**, by itself, guarantees bounded memory in every program where it is possible [@parks1995, p. 33-34 and 42-43]. "Our system is pulled by the consumer" doesn't end the conversation.

## The history of the rule that shrank
Routers have lived this tension at scale. The rule of thumb was to give each output a queue worth one full delay, $R\times C$. Appenzeller, Keslassy and McKeown showed, with theory, simulation and real routers, that with $n$ long mixed flows $R C/\sqrt{n}$ is enough. With 10 thousand flows, you can cut 99% of the memory with a negligible loss of utilisation [@appenzeller2004, p. 1]. The reason is statistical: the flows don't swing in step, and the variations cancel out.

Spang, Arslan and McKeown returned to the rule in 2021, because the algorithm it was made for is no longer the default. For a single flow, buffers can be 60% to 75% smaller with the newer algorithms. The square root of $n$ holds under more conditions than was known, and **fails** under others, such as flows that are unfair to one another [@spang2021, p. 1].

The lesson for people who write services isn't the number. It is that the right queue depends on how many producers exist, how independent they are and which algorithm they use to react. A size copied from another system brings those three assumptions hidden inside it.

## Measuring the queue by time, and by the minimum
A queue that is full for an instant is healthy. A queue that never empties is a problem. How do you tell them apart? CoDel, described in RFC 8289, answers with two choices [@rfc8289].

**Measure the time spent inside, not the size.** Two hundred items are 2 seconds at 100 a second and 20 seconds at 10 a second. Time already has throughput built in and stays right when throughput changes.

**Look at the minimum, not the mean.** A burst that dissolves at every round trip gives a high mean and a minimum close to zero: some item went through without waiting, so the queue emptied. If the shortest time inside over a 100 ms interval stays above 5 ms, there is a **standing** queue, and only then does discarding begin. The standard is experimental and was designed for packets on the internet; its appendix reports the adaptation made at Google for servers in data centres, with the interval adjusted to the measured delay.

The idea carries over to any work queue. Amazon's text on queue backlogs measures the age of messages, and not only their number [@awsqueue2019]. Flink, for stream processing, has a mechanism that works out how much data to leave in flight so that the time to consume it is the configured one [@flinkbuf]. Three different communities arrive at the same unit: seconds.

## What CoDel assumes, and who criticises it
CoDel discards calmly on purpose. The first discard waits for the interval $I$ of 100 ms, and the following ones come every $I/\sqrt{n}$, where $n$ is the count [@rfc8289, section 5]. This assumes that each discard is **heard**: the sender slows down, and a few warnings are enough. If nobody hears, the sum changes.

To reach a discard rate of $E$ per second you need $\sqrt{n}/I=E$, and the time to get there is about $2I\sqrt{n}=2I^2E$. With an excess of 20 a second, it is less than half a second. With 1,000 a second from clients that don't slow down, it is **20 seconds**, and in that time some 10,000 items pile up. The sum is ours, with a continuous flow, and it says where not to use the pure rule: at the door of a service whose clients retry instead of slowing down. There, refuse everything past its deadline, all at once.

The published criticisms come from three sides.

- **Very short requests.** Cho and co-authors put CoDel in a server of 10-microsecond calls. With demand above capacity, goodput fell, because processing and refusing were already expensive [@cho2020, p. 301].
- **Tasks with several calls.** In WeChat's tests, with one call per task CoDel tied with its rivals; with two, it fell well behind, because it refuses without knowing which task a call belongs to [@zhou2018, p. 11]. The lesson [aula:descarte] deals with that.
- **Sudden changes.** Kumari and co-authors, in simulation and on a campus network in India, compared two methods with one queue per flow, one of them based on CoDel. The other adapted faster to changes, and both were stable in steady state. They leave open whether the 5 ms target and the discard rhythm suit the TCP most used today [@kumari2025, p. 1 and 6].

None of them argues for going back to the long unmanaged queue. Santos, in a thesis at the Federal University of Paraná on live video, simulated several methods: the queue that only discards when full had the worst result on every video, and stopped playing them when there were 12 sources of background traffic [@santos2022, p. 81]. The thesis proposes methods of its own, which come out ahead in its tests.

Brazilian research has explored the same question from the side of control. Lima, in a thesis at Unicamp, treats TCP with active queue management as a system with feedback and designs optimal controllers to decide when to mark or drop packets [@lima2005].

## When nobody knows the capacity
Clients that don't know one another have to find the pace by trial. TCP's rule is to add a little when things go well and to **multiply** by a fraction when they go badly. Jacobson justifies the multiplicative decrease because, under congestion, queues grow exponentially, and the braking has to be at least as fast. For the increase, he says frankly that he states the rule without justifying it [@jacobson1988, p. 9-10]. Chiu and Jain analysed this family of rules in a 1989 paper [@chiu1989], of which we could reach only the record. The proof below is ours and covers the cleanest case.

::: teorema Adding and multiplying brings them together; adding and subtracting doesn't
Two clients with rates $x$ and $y$ receive the same signal at the same time. Without congestion, each adds $a>0$. With congestion, each multiplies by $d$, with $0<d<1$. If there is congestion whenever $x+y>C$, the difference between them tends to zero. If the decrease is to subtract a constant, the difference never changes, as long as neither rate reaches zero.
:::

::: demonstracao
Adding $a$ to both doesn't alter $x-y$. Multiplying both by $d$ multiplies $x-y$ by $d$. After $m$ decreases, the difference is $d^m$ times the initial one. The number of decreases grows without limit, because between two decreases the sum $x+y$ rises $2a$ per step and eventually exceeds $C$. Since $d<1$, $d^m\to0$. In the other case, both operations add the same constant to the two rates and preserve the difference.
:::

```python rodar
def two_clients(decrease, steps=400):
    x, y = 80.0, 10.0
    for _ in range(steps):
        x, y = decrease(x, y) if x + y > 100 else (x + 1, y + 1)
    return f"{x:.0f} and {y:.0f}"


print("start: 80 and 10")
print("decrease by half:", two_clients(lambda x, y: (x / 2, y / 2)))
print("decrease by one: ", two_clients(lambda x, y: (x - 1, y - 1)))
```

The experiment shows fairness and its price. The two become equal, and spend part of the time below capacity: the sum goes from 100 to 50 and climbs again. In real life, the signals arrive neither together nor with the same delay, and whoever is further away takes longer to climb. The proof doesn't cover that.

One piece of it can be covered. Keep the common signal and let each climb at its own step.

::: teorema The split follows the climbing step
If one client adds $a$ and the other adds $b$ per step, and both multiply by $d<1$ at the same congestion, then the ratio between their rates tends to $a/b$.
:::

::: demonstracao
Consider $z=bx-ay$. While climbing, $z$ changes by $ba-ab=0$. At a decrease, $z$ is multiplied by $d$. Since the decreases never stop happening, $z\to0$, that is, $bx\approx ay$. Between two decreases the rates don't come near zero, so the ratio $x/y$ tends to $a/b$.
:::

Classic TCP adds one packet to the window per round trip $R$. In terms of rate, which is the window divided by $R$, that gives a step of $1/R^2$ per second. Two clients at 20 and 100 ms from the server would share the capacity in the proportion 25 to 1. The number holds under the assumption of a common signal, which a real network doesn't meet; the direction of the effect is what you take to a design. **Fairness by trial is fairness among those at the same distance.**

Jacobson himself promised no more. He writes that the algorithms at the ends keep the capacity from being exceeded but can't ensure a fair split, and that only at the point where the flows meet is there enough information for that [@jacobson1988, p. 11]. What he measured without the control gives the scale of the problem: four conversations that should have had 6 thousand bytes a second each got 8, 5, 5 and 0.5, and the rest of the capacity vanished in repetitions [@jacobson1988, p. 13]. For a public API, the translation is: ask clients for manners with the 429, and **enforce** the split in the server, with a quota per client.

## Several queues and a single arm
When one consumer serves several queues, backpressure leaves a question: which one to serve now? Tassiulas and Ephremides dealt with the general case in 1992, in radio networks [@tassiulas1992]; we read the paper's record and Neely's lecture notes, which present the method and its analysis [@neely2011]. The idea fits in a small case.

There are two queues and one service per instant. Each queue can only be served when its destination is available, half the time, at random. In each of them 0.36 items arrive per instant.

```python rodar
import random


def left_over(rule, instants=200_000):
    draw, queues = random.Random(5), [0, 0]
    for _ in range(instants):
        free = [draw.random() < 0.5, draw.random() < 0.5]
        can = [i for i in (0, 1) if free[i] and queues[i]]
        if can:
            queues[rule(can, queues)] -= 1
        for i in (0, 1):
            queues[i] += draw.random() < 0.36
    return queues


print("the first has preference:", left_over(lambda can, queues: can[0]))
print(
    "the longest that can move:", left_over(lambda can, queues: max(can, key=lambda i: queues[i]))
)
```

With a fixed preference, the second queue is only served in $0.5\times(1-0.36)=0.32$ of the instants, fewer than the 0.36 that arrive, and it grows for ever. Serving the longest among those that can move, both stay small. No new capacity came in.

::: teorema The longest first bears everything that can be borne
At each instant, one of $n$ available destinations can be served. Suppose there is some rule, even one that knows all the rates and doesn't look at the queues, that serves each queue $i$ with frequency of at least $\lambda_i+\varepsilon$. Then serving the longest among those available keeps the mean sum of the queues at no more than $n/\varepsilon$, without knowing any rate.
:::

::: demonstracao
Let $L=\tfrac12\sum Q_i^2$. In one instant $A_i$ enter and up to $S_i$ leave, each 0 or 1. From $(\max(q-s,0)+a)^2\le q^2+s^2+a^2+2q(a-s)$ it follows that, on average, $L$ increases by at most $n+\sum Q_i(\lambda_i-\mathrm{E}[S_i])$.

The longest-first rule makes $\sum Q_iS_i$ as large as possible at each instant. So that value is at least the other rule's, on average $\sum Q_i(\lambda_i+\varepsilon)$. The mean increase of $L$ is therefore at most $n-\varepsilon\sum Q_i$. Add over $T$ instants starting from empty queues. Since $L$ is never negative, the mean of $\sum Q_i$ doesn't exceed $n/\varepsilon$.
:::

Neely follows this argument up to whole networks, where the weight of each link is the **difference** between the queue here and the one there: don't send to someone fuller than you [@neely2011, p. 3-5]. And he points out the price: under light load there is no pressure, and a lone item may wander without arriving [@neely2011, p. 4]. The guarantee is of stability, not of speed. Huang and co-authors show that serving the last to arrive greatly reduces the delay of almost all items, at the cost of a small fraction that stays behind [@huanglifo2010]. It is the same exchange as in the simulation at the start of this lesson.

For a consumer with one queue per customer, the rule is tempting and has a defect of incentives, which is our observation: whoever fills their queue more gets served more. Between parts of the same system, use the longest. Between customers, use a rota or a quota.

## Bounded queues in a circle can lock up
Putting a limit on every queue always seems prudent. On a straight line of stages, it is, and an exercise in this lesson proves it. In a circle, it creates a new defect.

::: teorema The conversation that locks up
A client sends $n$ requests and only then reads the replies. The server reads a request, writes a reply and repeats. The request queue and the reply queue have $b$ places each. The client locks up if, and only if, $n>2b+1$.
:::

::: demonstracao
While the client is sending, nobody reads replies. The server manages to write $b$ replies, reads one more request and stops with it in hand. The request queue holds another $b$. So, before the first read, at most $b+1+b$ requests leave the client. If $n>2b+1$, it is stuck on the next send, waiting for a vacancy that depends on the server, which depends on the client reading. Nobody moves. If $n\le 2b+1$, every send finishes, the client starts reading, and each read frees the server.
:::

```python rodar
import asyncio


async def conversation(places, read_together, total=10):
    requests, replies = asyncio.Queue(places), asyncio.Queue(places)

    async def server():
        for _ in range(total):
            await replies.put(await requests.get())

    async def send():
        for number in range(total):
            await requests.put(number)

    async def read():
        return [await replies.get() for _ in range(total)]

    async def client():
        if read_together:
            return (await asyncio.gather(send(), read()))[1]
        await send()
        return await read()

    task = asyncio.create_task(server())
    try:
        return f"{len(await asyncio.wait_for(client(), 0.3))} replies"
    except asyncio.TimeoutError:
        task.cancel()
        return "locked up"


async def main():
    for places, together in ((4, False), (5, False), (1, True)):
        mode = "reads while sending" if together else "sends everything, then reads"
        print(f"{places} places, {mode}: {await conversation(places, together)}")


asyncio.run(main())
```

With 4 places, 9 requests fit, and the tenth locks up. With 5, 11 fit. Fixing it by size is fragile: one day 12 requests arrive. The real fix is to change the order, reading while sending, and it works even with 1 place.

## It doesn't even need a circle
A detour that meets again locks up in the same way. This example follows one by Parks [@parks1995, p. 48-49]. One stage separates numbers into multiples of $n$ and the rest. Another joins the two branches in increasing order, and for that it needs to see the next one of **each** branch. There is no way back anywhere in the drawing.

```python rodar
from collections import deque


def locks_up(n, places, target=200):
    multiples, rest = deque(), deque()
    upcoming, a, b, done = 0, None, None, 0
    while done < target:
        moved = False
        branch = multiples if upcoming % n == 0 else rest
        if len(branch) < places:
            branch.append(upcoming)
            upcoming, moved = upcoming + 1, True
        if a is None and multiples:
            a, moved = multiples.popleft(), True
        if b is None and rest:
            b, moved = rest.popleft(), True
        if a is not None and b is not None:
            a, b = (None, b) if a < b else (a, None)
            done, moved = done + 1, True
        if not moved:
            return True
    return False


for n in (5, 10, 50):
    print(
        f"multiples of {n}: smallest queue that doesn't lock up = {next(k for k in range(1, 100) if not locks_up(n, k))}"
    )
```

The join waits for the next multiple, which is behind numbers that don't fit in the other branch. The smallest queue is $n-2$, and it depends on the **data**, not on speed. It is the shape of an order that splits into "ordinary items" and "items with a tax invoice" and joins at the end. It works for months and stops on the day a hundred ordinary items arrive in a row.

In general process networks, the question becomes much harder. Parks, in his thesis at Berkeley, deals with programs made of processes linked by channels, and calls **artificial deadlock** the halt caused by the limit, which wouldn't exist with infinite space. Knowing beforehand whether any such program runs forever in bounded memory is **undecidable**: no algorithm answers for all of them in finite time. His way out is practical: start with small limits and, if an artificial deadlock appears, enlarge the smallest of the full channels and carry on [@parks1995, p. 32, 47 and 49].

# quebre
## The slow item that stops all the others
Backpressure has a side effect with a name of its own, **head-of-line blocking**. If items for several destinations share a queue and one destination is slow, its item reaches the front and holds up whatever is behind, even if the others' destination is free.

::: teorema The slow destination rules them all
A single queue delivers items in order, and a fraction $f$ of them goes to a destination that accepts at most $\mu_A$ per second. The total throughput of the queue doesn't exceed $\mu_A/f$.
:::

::: demonstracao
In order, one in every $1/f$ items delivered, on average, belongs to the slow destination. If the total throughput were $X>\mu_A/f$, it would receive $fX>\mu_A$ per second, more than it accepts.
:::

With 10% of the items for a destination that handles 5 a second, the whole queue does at most **50 a second**, even if the other 90% could run at thousands.

```svg alt="Above, a single queue in which a red item for a slow destination is at the front and four green items wait behind it, although the green destination is free. Below, two separate queues: the green ones move and only the red ones wait." legenda="The red item goes to the slow destination. Compare where the green ones are stopped."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="20" y="28" font-size="16" fill="#e6edf3" font-weight="700">one queue for all</text><rect x="20" y="42" width="216" height="46" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><g fill="#34d399"><rect x="28" y="50" width="34" height="30" rx="5"/><rect x="70" y="50" width="34" height="30" rx="5"/><rect x="112" y="50" width="34" height="30" rx="5"/><rect x="154" y="50" width="34" height="30" rx="5"/></g><rect x="196" y="50" width="34" height="30" rx="5" fill="#fb8b8b"/><path d="M206 58l14 14m0-14l-14 14" stroke="#14181d" stroke-width="3"/><path d="M238 58L286 48M238 72L286 92" stroke="#a9b7c6" stroke-width="2.5"/><rect x="288" y="32" width="98" height="30" rx="6" fill="none" stroke="#34d399" stroke-width="2"/><text x="337" y="53" font-size="15" fill="#34d399" text-anchor="middle">free, idle</text><rect x="288" y="76" width="98" height="30" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="337" y="97" font-size="15" fill="#fb8b8b" text-anchor="middle">slow</text><path d="M20 128H380" stroke="#32404f" stroke-width="2"/><text x="20" y="156" font-size="16" fill="#e6edf3" font-weight="700">one queue per destination</text><rect x="20" y="168" width="216" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g fill="#34d399"><rect x="112" y="174" width="34" height="26" rx="5"/><rect x="154" y="174" width="34" height="26" rx="5"/><rect x="196" y="174" width="34" height="26" rx="5"/></g><path d="M238 187H280" stroke="#34d399" stroke-width="3"/><path d="M286 187l-10-6v12z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M238 187H282"/></circle><rect x="288" y="172" width="98" height="30" rx="6" fill="none" stroke="#34d399" stroke-width="2"/><text x="337" y="193" font-size="15" fill="#34d399" text-anchor="middle">working</text><rect x="20" y="216" width="216" height="38" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><g fill="#fb8b8b"><rect x="154" y="222" width="34" height="26" rx="5"/><rect x="196" y="222" width="34" height="26" rx="5"/></g><path d="M238 235H286" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 5"/><rect x="288" y="220" width="98" height="30" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="337" y="241" font-size="15" fill="#fb8b8b" text-anchor="middle">slow</text></svg>
```

Goyal and co-authors describe the case in data centre networks. Ethernet's pause signal stops the whole link, including traffic that would go to free ports, and the pause can spread backwards and widen the damage. Their proposal is to apply backpressure per flow at each hop. In simulation, the tail latency of short flows was 2.3 to 60 times lower than that of the end-to-end schemes in use [@goyal2022, PDF p. 2 and 4]. It is a simulation result, by the authors, with a prototype that shows it is feasible on the hardware.

The translation to services is direct: **backpressure should have the same grain as the failure.** One queue per destination, per shard or per customer. Amazon's text tells of the same problem with customers who share a queue: slowing the intake by its size punishes the innocent [@awsqueue2019].

## The same blocking, three versions of HTTP
The history of the web's protocol is a pursuit of this blocking, which moves to another floor at each fix.

**HTTP/1.1.** A connection transfers one reply at a time. The slow one holds up the others [@sander2022].

**HTTP/2.** Several streams share a connection, each with its own window. The blocking leaves the application and goes down: TCP delivers bytes in order and doesn't know there are streams. One lost packet stops **all** of them, even those that had nothing in it [@sander2022].

**HTTP/3.** QUIC knows the streams, and a loss only blocks those that had data in that packet. The standard adds the caveat: if a packet carries data from several streams, they all wait, so it is better to mix few [@rfc9000, section 13].

The blocking isn't over. The **connection's** window is still shared: a stream nobody reads can spend it and stop the others. And a new deadlock appeared. The compressed headers of one stream may depend on instructions that travel on another. If the receiver withholds credit while waiting for them, and they are waiting for credit, nobody moves. The standard devotes a section to avoiding this: don't start writing an instruction without credit for the whole of it [@rfc9204, section 2.1.3]. It is the conversation theorem, in production.

And the gain? Sander and colleagues replayed 35 sites in a laboratory. With random loss and little bandwidth, sending in parallel reduced the blocking and improved some sites, above all the larger ones. With losses in bursts, the advantage vanished, and with plenty of bandwidth and little loss there was hardly any difference [@sander2022]. Removing a blockage only speeds up whoever was stopped by it.

## All the numbers equal: the invisible bottleneck
In a stream processing system, backpressure works so well that it hides the culprit. Go back to the short challenge: read does 200, validate 150 and write 100. Once the queues fill, the dashboard shows 100, 100 and 100. Whoever tries to scale by the observed throughput sees no difference between the stages.

Kalavri and co-authors propose separating two rates. The **observed** one divides the items by clock time. The **true** one divides by **useful** time, leaving out the wait for input or for room at the output [@kalavri2018, p. 787]. In the example, read works half the time: 100 items in half a useful second give 200. The bottleneck is the stage whose true rate equals the observed one, busy all the time. With that, their system found the right configuration in one step, against six steps and more than thirty minutes for a method guided by backpressure [@kalavri2018, p. 783-784].

An independent evaluation, in 2024, agrees with the criticism and tempers the enthusiasm. Siachamis and co-authors observe that, when backpressure appears, the system is already ill. And they add that Kalavri's method ignores the backlog created by the change of size itself, which raises latency. In some scenarios, a generic method, with nothing about streams in it, did better [@siachamis2024, PDF p. 11].

There is also an effect on recovery from failure. Flink saves its state with markers that travel in the same queue as the data. Under strong backpressure they take long to get through, and the safety copy is late precisely when it is needed most. The documented ways out are to reduce the data in flight or to let the marker overtake them, saving them as well, which costs more writing [@flinkcheck]. The long queue, once again, shows up far from where it was created.

## The pressure that gets lost on the way
A single link without a limit makes the warning disappear. The places where it usually gets lost are discreet:

- a function that creates one task per item, without counting how many are open;
- a logging library with unlimited memory;
- a proxy that reads everything from the fast service and stores it while the slow client downloads;
- the client that, on receiving a 429, puts the request in a list in its own memory.

In all of them, the queue exists. It only lacks a name, a limit and a chart. There is a single review question: "if the output stops now, where does the work pile up, and what happens when that place fills?"

## The limit one team imposes on another
Many of the pressures that get lost on the way weren't forgotten. Someone was given a limit they didn't understand and found a way round it. The scene is composite and fictional, with made-up numbers.

An animation studio has 96 machines that compute the frames of the film, 12 minutes per frame, 480 frames an hour. Eliseu looks after them. Every day at 6 pm, the lighting team, led by Ulisses, sends 2,000 frames at once. That is a queue of 4 hours 10 minutes. Whoever arrives later waits all of it, and whoever arrives later is nearly always the compositing team, led by Leocádia, who needs 40 frames to finish a scene.

One Monday, Eliseu sets a limit: at most 100 open frames per team. He sends a notice with the number and the date. It is credit, the right technique from this lesson.

By Thursday, the machines' memory is in great shape and the mood is terrible. The lighting team has written a program that keeps 1,900 frames in a spreadsheet and replaces the ones that finish. The queue still exists. **It now lives where Eliseu can't see it, with no graph and no owner.** And Leocádia has heard that "infrastructure won't let people work".

### What each of them knew, and didn't say
**Ulisses** has a delivery on Friday. Sending everything at 6 isn't greed: the scene is only ready at 6. He noticed that the work had started to finish later and concluded that he had been punished.

**Eliseu** had been getting Leocádia's complaints for weeks, and she had asked him not to say whose they were. So he wrote "for capacity reasons", which explains nothing. Ulisses read it as distrust.

**Leocádia** didn't want a fight with the team that hands her her raw material. She only heard about the limit in the corridor.

And the number had a real mistake in it. Between one frame finishing and the next one arriving from the spreadsheet, 3 minutes go by. The round trip takes 15, not 12. By the window theorem, 100 open frames yield 400 an hour, not 480. At night, with the machines free, Ulisses's batch takes 5 hours instead of 4 h 10. **He had been losing 50 minutes a day, and nobody could say why.**

### The hidden cost of limiting someone
Armin Falk and Michael Kosfeld ran a game with 804 students. One person could demand a minimum effort from the other, or leave it up to them. Most of those who received the demand made less effort than they would have without it, and many read it as a sign of distrust [@falk2006, p. 4, 5 and 10]. That seems to prove Ulisses right.

Another team repeated the game four times, with 476 people. The hidden cost showed up again, but in general it wasn't large enough to cancel the gain from control [@ziegelmeyer2012]. We read the abstract of this one. These are games between strangers, and a ceiling on machines is not a floor on effort. The lesson we can draw is a modest one: the limit tends to be worth it, **and it charges a fee in goodwill that you should budget for.**

### Renegotiating the number with those who live inside it
| Path | Gains | Loses |
|---|---|---|
| Remove the limit | Ulisses finishes at 10.10 pm | Leocádia goes back to waiting 4 hours for 40 frames |
| Keep it and ban the spreadsheet | the rule stands | the next spreadsheet will be better hidden |
| 120 open, with a 10% lane for requests of up to 50 frames | the machines stay full, and compositing gets through | the large batch loses up to 48 frames an hour when the lane is in use |

Eliseu calls the two of them in, with Leocádia's permission to say where the request came from. He shows how long she waited before the rule. Ulisses, who had never seen that number, changes his tone and shows the 50 minutes. The limit goes to 120, which is throughput times round trip, and the lane comes in. The spreadsheet goes, because the machines' queue now accepts the whole list and shows how many frames are waiting, by team.

The price: on a busy night, Ulisses's batch finishes about half an hour later than it would alone. He accepts, with a clause for delivery week: the lane can be suspended, and the one who suspends it is Leocádia. Eliseu now has a 15-minute meeting a month about the number. He would rather not.

::: exercicio Impose a limit on a team that isn't yours
You need to limit what another team sends to your system. Write the notice, in up to six sentences, so that they don't have to hide the queue from you.
:::
::: solucao
One version: "Ulisses, from Monday week, each team will have up to 120 open frames at a time. The reason is that the 2,000 at 6 pm make compositing wait four hours for 40 frames. The number comes from this sum: 480 an hour, with a 15-minute round trip. You can send the whole list at once; it stays in our queue, and you can see your position. I reckon your batch will finish up to half an hour later on a busy night. Does that break any delivery? If it does, I want to change the number before Monday."

**Marking, from 0 to 5.** Says whom the limit protects, with that person's permission (1). Shows where the number comes from (1). Says what the other side will lose (1). Gives a visible place to what doesn't fit (1). Opens a date to challenge it before it takes effect (1).
:::

**One step up.** A principal is wary of a limit nobody challenges: either it is slack, or there is already a spreadsheet. A director looks at the calendar. She was the one who set the lighting and compositing deliveries for the same Friday, with the same 96 machines, and let two teams find that out from each other. Eliseu's limit is the priority decision she didn't take.

## When backpressure is the wrong answer
People who write about the subject tend to treat it as a virtue. Two authors show the other side.

**Welsh**, in the thesis that proposed explicit queues between stages, warns that blocking the writer until there is a vacancy may be undesirable: requests pile up in the earlier stages, possibly for a long time, and use memory [@welsh2002, p. 147]. Backpressure **moves** the wait, it doesn't remove it. If there is a person on the other side, that person waits all the same.

**Amazon** reports that it doesn't use it everywhere. In processing the shop's orders, it prefers to accept them even with a backlog, and serve the most urgent first [@awsqueue2019]. It makes economic sense: a refused order is a lost sale, and the customer doesn't need the reply within a second.

| If the sender... | and the work... | then |
|---|---|---|
| is yours and can wait | loses no value by waiting | block or use credit |
| is external and obeys | loses value quickly | refuse, with a time to return |
| can't stop | can't be lost | write to disk, with an alarm on age |
| can't stop | can be summarised | keep the last value or a sample |
| is a person buying | is worth more than haste | accept, tell them and prioritise |

The fourth and fifth rows are the reason there is no single rule. The table is the lesson's.

## The test that hides the queue
A load generator that waits for the reply before sending the next request receives the backpressure and **slows down**. The chart shows good latency, because the tester stopped pushing at the bad moment. Karimov and co-authors point out this defect in earlier comparisons of stream processing systems: measuring time from entry into the system doesn't see the effect of backpressure. They separate the generator from the system under test, measure from the moment the event was born and define **sustainable throughput**, the highest the system bears without the delay growing endlessly [@karimov2018, p. 2-3].

The rule holds for your API test. Set the time at which each request **should** leave, and count latency from there.

# agora
## Exercises
::: exercicio The size of an API's queue
A service does 250 a second. The client gives up at 800 ms, and handling plus the network take 200 ms. What is the largest queue limit that still avoids useless work? What changes if throughput falls to 50 a second because of the database?
:::
::: solucao
That leaves 600 ms of queue: $250\times0.6=150$ places, as a ceiling; use fewer, to have room to spare. At 50 a second, the same 150 places are 3 seconds of waiting, and almost everything served has already been abandoned. That is why a limit in **time** is more robust: refuse or discard whatever has spent more than 600 ms in the queue, whatever the throughput.
:::

::: exercicio Burst or excess
300 arrive per second for 4 seconds and then 60 per second. The service does 100. What queue absorbs the burst without loss? How long does it take to empty? How long does the last one in the burst wait?
:::
::: solucao
$(300-100)\times4=800$ items pile up. It empties at $100-60=40$ a second: 20 seconds. The last one in the burst waits $800/100=8$ seconds. The queue of 800 avoids the loss and is only a good idea if 8 seconds are acceptable. If they aren't, losing part of the burst is the honest answer.
:::

::: exercicio The window on another continent
An import sends 1 MB blocks and waits for the confirmation of each before the next. The round trip is 180 ms, and the database accepts 50 MB a second. What is the throughput? How many unconfirmed blocks use the whole capacity?
:::
::: solucao
With a window of 1, at most $1/0.18=5.6$ MB a second, 11% of the capacity. The window needs $50\times0.18=9$ blocks. With 9 or 10, throughput reaches the database's limit. With 100, throughput is the same, and some 91 MB sit in the database's queue.
:::

::: exercicio Loss at 100% utilisation
In the model with one server and at most $K$ items, with $\rho=1$, how many places give a 1% loss? What is the mean time in the system, in service times? What does that say about planning for 100% utilisation?
:::
::: solucao
$P_K=1/(K+1)=0.01$ gives $K=99$. All states are equally likely, so the mean in the system is $K/2=49.5$. The accepted throughput is $K/(K+1)=0.99$ of the capacity. By Little's law, the time is $49.5/0.99=50$ service times. Planning for 100% utilisation costs fifty times the time of one service to lose 1%. At 80% utilisation, 10 places already give a 2.3% loss and a time of 3.8.
:::

::: exercicio Qualifying level: a whole chain
A chain of $m$ stages in line, with queues of limits $b_1,\dots,b_{m-1}$ between them. Each stage only starts an item if there is a vacancy in the next queue, and the last can always deliver. (a) Prove that it never locks up, for any $b_i\ge1$. (b) Give a bound for the total number of items inside the system. (c) Show where the proof fails if the last stage can return items to the first.
:::
::: solucao
(a) Suppose all the stages are stopped with work still to do, and consider the last stage that has an item waiting in its input queue. If it is stage $m$, it can deliver, so it isn't stopped. If it is stage $i<m$, all the queues after it are empty, by the choice of $i$. So there is a vacancy in the next queue, because $b_i\ge1$, and it can start. Either way there is a contradiction. If no queue has items, it only remains for the first to read the input, and there is a vacancy.

(b) Inside there are at most $\sum b_i$ items in the queues and one in each stage: $\sum_{i=1}^{m-1} b_i+m$. The bound doesn't depend on the input, and it is what guarantees fixed memory.

(c) The proof uses "the last can always deliver". With returns, the last stage's delivery depends on a vacancy in the first queue, which may be full precisely because the last isn't moving. There is no longer a "last" with a free exit, and the argument loses its starting point. The usual ways out: a separate queue for returns, with reserved capacity, or a limit on the number of laps of each item.
:::

::: exercicio Finding the bottleneck on a dashboard full of backpressure
A line has four stages, each with one instance. All show 60 items a second. The useful time of each, over one minute, was: read 12 s, validate 45 s, enrich 60 s, write 20 s. Which is the bottleneck? How many instances does each stage need for 240 a second?
:::
::: solucao
Each stage handled 3,600 items in the minute. The true rates are: read $3{,}600/12=300$, validate $3{,}600/45=80$, enrich $3{,}600/60=60$ and write $3{,}600/20=180$ a second. The bottleneck is **enrich**, the only stage with no slack.

For 240 a second: read 1, validate $240/80=3$, enrich $240/60=4$ and write $240/180$, which rounds up to 2. If you increased only enrich, the line would stop at 80, and validate would look like the new culprit. The sum assumes that two instances do twice as much, which a shared database disproves.
:::

::: exercicio Qualifying level: three clients and two steps
Three clients add 1, 2 and 5 per step and divide by 2 when the sum exceeds 160. (a) What split do they tend to? (b) A fourth client arrives and never slows down: it stays fixed at 40. What happens to the three? (c) What does that say about trusting only the client?
:::
::: solucao
(a) By the split theorem, applied to each pair, in the proportion 1, 2 and 5. At the peak, the sum is 160, and the rates are 20, 40 and 100.

(b) The sum of the three can now only go up to 120. The proportion doesn't change, because the argument of $z=bx-ay$ doesn't depend on the value at which the signal appears. At the peak they have 15, 30 and 75. The fourth kept its whole 40, and the loss was shared among those who obey.

(c) Whoever doesn't slow down is rewarded. Control at the ends assumes good faith. That is why the meeting point has to measure per client and limit those who don't react.
:::

## A small research plan
**Question.** In an ordinary HTTP service, where does backpressure get lost?

**Method.** Set up three services in line on your machine and make the last ten times slower for two minutes. Measure memory, open connections and the age of the oldest item in each. Repeat with a client that downloads slowly, instead of the slow last service.

**Measures.** Which grows first, how long the brake takes to reach the start of the line and how long everything takes to return to normal. Compare the return with $D\rho/(1-\rho)$.

**Threats.** The operating system has its own queues in the sockets, invisible to the program; record their size. A generator that waits for replies hides the effect; use fixed sending times.

**Extension.** Redo it with the queue between services replaced by asynchronous queues inside the service. Brilhante did this in a master's dissertation at the Federal University of Paraíba, with a generator of videos in Brazilian sign language. With failures injected into any component, the original version failed 58% to 71% of requests, and the one with queues and 8 workers 4.9% in the worst scenario [@brilhante2018, p. 89]. When the failure fell on the only component without a copy, the advantage shrank a great deal: 32% to 55% errors [@brilhante2018, p. 90]. The queue keeps the work while someone comes back; it doesn't replace whoever has no substitute. The text mentions no limit for those queues, and measuring what changes with one is your contribution.

# lembrar
## What is being debated
::: debate Should the brake act at each hop or only at the ends?
**At the ends.** The internet's tradition lets the network keep little and puts the intelligence in the sender. Jacobson's TCP needs only the signal every network already gives, loss [@jacobson1988, p. 9].

**At each hop.** Goyal and co-authors state that end-to-end control has reached its practical limit in data centres, because the network has become too fast: when the warning arrives, the damage is done [@goyal2022, PDF p. 2].

**What decides** is the ratio between the length of the work and the delay of the warning. If a whole transfer ends before the warning returns, only the neighbouring hop can react. In services with long requests, the ends work. The synthesis is the lesson's.
:::

## Open problems
::: aberto Which queue to give the new algorithms
**Question.** Spang and co-authors show situations in which the square root of $n$ rule doesn't hold, and recall that little has been written about how the rules change with the algorithms in use today [@spang2021, p. 1]. What happens when different algorithms share the same queue?

**How to investigate.** Emulate a link with mixed flows, vary their proportions and the size of the queue, and measure utilisation, delay and the split between flows.

**Threat.** The emulator has queues of its own. **What would change the conclusion:** if the real mix is dominated by a single algorithm, its rule is enough.
:::

::: aberto Scaling before the pressure appears
**Question.** Siachamis and co-authors conclude that the scaling methods they evaluated don't account for the backlog generated by the change itself and cope badly with highly variable loads [@siachamis2024]. Can you decide by the age of the oldest item and by the predicted way back, $D\rho/(1-\rho)$, instead of waiting for backpressure?

**How to investigate.** A simulated line of three stages, with the cost of restarting included. Compare three signals: backpressure, the true rate, and the true rate with the backlog. Measure the maximum age and the instances used.

**Threat.** Real restart time varies a lot with the state stored. **What would change the conclusion:** if it dominates everything, restarting less is worth more than deciding better.
:::

::: aberto Fairness with bounded queues
**Question.** Wu shows that policies that balance overload with unbounded buffers may fail when buffers are bounded, and proposes a combination that reaches the best balance in the thesis's model [@wu2024]. Does the result hold in chains of services, where one item generates several others?

**How to investigate.** Start with three services and two clients in simulation, with a request that fans out. Measure the lowest throughput among the clients.

**Threat.** The study's model treats traffic as a fluid, without indivisible items, and large requests may break the conclusion.
:::

## To take away
1. Give every queue a limit, an owner and a chart of the **age** of its oldest item.
2. Choose the limit in time, shorter than the patience of whoever asked.
3. Before enlarging a queue, ask whether the excess is temporary. If it isn't, the size doesn't change the loss.
4. Separate queues by destination or customer, at the same grain at which slowness appears.
5. Look for circles, and for detours that meet again, among bounded queues, and break the dependency, not the limit.
6. Work out the way back before the next stop: $D\rho/(1-\rho)$.
