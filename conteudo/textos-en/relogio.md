# ideia
## Three questions live inside the word "when"
"When did this happen?" can mean three things. **What time was it?** That is a question about the world, and a real clock answers it, with some error. **What came first?** That is a question about order, and it may have no answer. **What could have influenced what?** That is a question about information, and messages answer it.

Systems with a single computer mix the three up without being punished, because one clock answers them all. With several machines they come apart. Nearly every defect in this lesson comes from answering the second or the third question with the tool for the first.

## "Happened before" was defined without any clock
In 1978, Leslie Lamport proposed defining the order of events by what can be observed inside the system [@lamport1978, pp. 558-559]. The definition has three rules.

::: definicao Happened before
The relation $\to$ is the smallest relation between events such that:

1. if $a$ and $b$ are on the same machine and $a$ comes before $b$, then $a \to b$;
2. if $a$ is the sending of a message and $b$ is its receipt, then $a \to b$;
3. if $a \to b$ and $b \to c$, then $a \to c$.

When neither $a \to b$ nor $b \to a$, the events are **simultaneous**, and we write $a \parallel b$.
:::

"Simultaneous" doesn't mean "at the same instant" here. It means that neither of the two could have influenced the other. Two simultaneous events may be an hour apart on the clock on the wall, if the machines didn't talk during that hour. The literature often calls them *concurrent*.

The relation is a *partial* order: some pairs can't be compared. Lamport insists that problems appear precisely because people forget this [@lamport1978, p. 558]. He also points out the kinship with special relativity, in which the order of two distant events may depend on who is watching. There is a difference: in physics, what counts is the signals that *could* have been sent, and here only those that were [@lamport1978, p. 559].

```svg alt="Three machines on horizontal lines. An event chosen in the middle has, on its left, a blue region with everything that may have influenced it, linked by messages, and on its right a green region with everything it may influence. Two grey events, outside both regions, are simultaneous with it, although one is further left and the other further right." legenda="Take the yellow event. Blue is its past and green is its future, following the arrows. The grey ones are simultaneous with the yellow one, even though they appear before or after it in the drawing."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M76 50H388M76 124H388M76 198H388" stroke="#475569" stroke-width="2"/><text x="10" y="55" font-size="15" fill="#e6edf3">shop</text><text x="10" y="129" font-size="15" fill="#e6edf3">till</text><text x="10" y="203" font-size="15" fill="#e6edf3">stock</text><path d="M100 50L180 114M130 198L206 134M226 124L300 60M226 124L330 188" stroke="#94a3b8" stroke-width="2.5" fill="none"/><path d="M183 117L171 114L178 105zM209 131L205 143L197 135zM303 57L299 69L291 61zM334 191L321 190L327 181z" fill="#94a3b8"/><circle cx="100" cy="50" r="13" fill="#6aaeff"/><circle cx="130" cy="198" r="13" fill="#6aaeff"/><circle cx="188" cy="124" r="11" fill="#6aaeff"/><circle cx="222" cy="124" r="15" fill="#facc15"/><circle cx="306" cy="50" r="13" fill="#34d399"/><circle cx="340" cy="198" r="13" fill="#34d399"/><circle cx="196" cy="50" r="13" fill="#64748b" stroke="#e6edf3" stroke-width="2" stroke-dasharray="4 3"/><circle cx="256" cy="198" r="13" fill="#64748b" stroke="#e6edf3" stroke-width="2" stroke-dasharray="4 3"/><text x="100" y="28" font-size="15" fill="#6aaeff" text-anchor="middle">past</text><text x="306" y="28" font-size="15" fill="#34d399" text-anchor="middle">future</text><text x="202" y="28" font-size="15" fill="#cbd5e1" text-anchor="middle">simultaneous</text><text x="256" y="234" font-size="15" fill="#cbd5e1" text-anchor="middle">simultaneous</text></svg>
```

## Each clock answers one question, and the price changes
Five families solve parts of the problem. The table shows what each stamp *guarantees*. Read the arrow $\Rightarrow$ as "then", and $\Leftrightarrow$ as "in both directions".

| Clock | Guarantee | What it doesn't say | Size |
|---|---|---|---|
| physical (NTP) | approximate time | nothing certain about order | one number |
| Lamport's logical clock | $a \to b \Rightarrow L(a) < L(b)$ | whether two events were simultaneous | one number |
| vector | $a \to b \Leftrightarrow V(a) < V(b)$ | what time it was | one number per machine |
| hybrid (HLC) | Lamport's, and close to the time | whether two events were simultaneous | two numbers |
| with an interval (TrueTime) | the real time is between two limits | nothing, if the limit is wrong | two numbers |

The first two guarantees are in [@lamport1978, p. 560]. The vector's was proved for vector time [@schwarz1994, theorem 3.3]. The hybrid clock's comes from [@kulkarni2014, theorems 1 and 2], and the interval's is the promise of Spanner's interface [@corbett2012, section 3].

## An idea with several parents
The 1978 paper thanks Paul Johnson and Robert Thomas for the idea of ordering operations with timestamps and for the notion of anomalous behaviour [@lamport1978, p. 565]. Their RFC 677 already said, in 1975, that there is no way to determine the sequence of events in a distributed system without a universal source of numbers, and that "most recent" can only be approximated [@johnson1975]. What Lamport added was to separate order from time, with a definition that needs no clock.

The vector appeared more than once too. In 1983, a group at UCLA used version vectors to detect file copies that had diverged in a divided network [@parker1983]. In 1988, Mattern argued that time in a distributed system shouldn't be a line but a partially ordered structure of vectors, because Lamport's number *loses information* when it queues up events that had no order [@mattern1989, introduction]. Fidge arrived at an equivalent construction in the same period [@kulkarni2014, section 1].

It is worth telling the two relatives apart, because confusing them creates defects. A vector *clock* stamps events, and each new event moves a counter forward. A *version* vector stamps the state of a piece of data, and tells you whether one copy includes another. The numbers look alike. The questions don't.

## The neighbours this idea is confused with
**Possible cause and cause.** $a \to b$ says that the information in $a$ *could* have reached $b$. If the machine read a message and ignored it, the relation holds all the same.

**A total order and the order.** Breaking ties between equal numbers by the name of the machine gives a single queue, the same for everyone. It is *one* queue compatible with the events, not the queue in which they happened. Lamport himself calls it somewhat arbitrary [@lamport1978, p. 564].

**Resolution and accuracy.** A timestamp with nine decimal places can be wrong at the second one. The places tell you how fine the dial is, not how right the hand is.

**Time of day and duration.** Measuring how long something took requires a clock that never goes backwards, called monotonic. The time of day may be corrected in the middle of the measurement, and the section on failure shows what happens then.

# imagine
## What the letters show and what they hide
The rule for the letters is Lamport's, neither more nor less: a number greater than that of any letter read or written. The analogy also gets a fine detail right: the date is still wrong, and that no longer matters to the conversation.

It hides three things. The first is the letter that was *not* exchanged. If Nina writes number 7 and Otto writes number 4 to someone else, the 4 didn't come before the 7. Numbers from two separate conversations can be compared, and the comparison means nothing.

The second is the telephone. If Nina rings Otto and tells him what she wrote, the influence travelled outside the letters, and no number recorded it. Lamport used almost this example: a person makes a request on one computer, telephones a friend in another city, and the friend's request comes out with a lower number [@lamport1978, p. 562].

The third is whoever hides in the post office. Those who number their letters trust that everyone follows the rule. A machine that sends the number one billion pushes everybody's counter up, for ever.

# preveja
## Five intuitions that production contradicts
**"Time doesn't go backwards."** At midnight UTC on 1 January 2017, an extra second was added to official time. In Cloudflare's DNS service, a difference between two times came out negative, and a program that had never expected this stopped on some machines. At the peak, about 0.2% of queries were affected [@grahamcumming2017]. The author of the account sums up the cause as the belief that time cannot go backwards.

**"The error is small, so it doesn't matter."** The error matters in relation to the distance between the events. An error of 10 ms is irrelevant between two requests a minute apart and decisive between two that are 2 ms apart. The next section puts numbers on this.

**"Synchronising once is enough."** An ordinary crystal gains or loses time without stopping. A team that measured servers found typical differences of 5 to 10 microseconds per second between pairs, with cases of 30 [@geng2018]. At 30 microseconds per second, two clocks set right at noon are 1 ms apart 33 seconds later, and 2.6 seconds apart the next day.

**"A lower number means earlier."** Lamport's stamp works in one direction only. The pair $(2,0)$ and $(0,1)$ in the challenge shows two events that never knew of each other and that get the numbers 2 and 1.

**"If the database uses NTP, order is guaranteed."** The RFC for NTP describes a protocol that estimates the offset and keeps track of a measure of the maximum error [@mills2010, section 4]. It never promises zero error. Anyone who receives only the time, without the limit on the error, has lost the information they needed.

::: exemplo A guess before the sum
Two servers have clocks with an error of up to 10 ms either way, and any error in that range is equally likely. An event happens on the first and, 5 ms later, another happens on the second. In how many cases out of a hundred do the timestamps come out swapped? Many people answer "a few". Write down your number.
:::
# rodar
## The chance of swapping the order depends on the distance between the events
Let $\Delta$ be the real interval between two events and $\varepsilon$ the maximum error of each clock. Suppose the errors are independent and uniform between $-\varepsilon$ and $\varepsilon$. The timestamps come out swapped when the first error exceeds the second by more than $\Delta$. In the square of side $2\varepsilon$ that holds the pairs of errors, that region is a triangle of side $2\varepsilon - \Delta$. The chance is the ratio of the areas:

$$ \Pr[\text{swapped}] = \frac{(2\varepsilon - \Delta)^2 / 2}{(2\varepsilon)^2} = \frac{1}{2}\left(1 - \frac{\Delta}{2\varepsilon}\right)^2, \qquad 0 \le \Delta \le 2\varepsilon $$

From $\Delta = 2\varepsilon$ onwards the chance is zero. That number, *twice the error*, comes back in the rest of the lesson.

```python rodar
import random


def swapped(distance, error, dice, times=200_000):
    """Fraction of times the second event gets an earlier time than the first."""
    bad = 0
    for _ in range(times):
        first = dice.uniform(-error, error)
        second = distance + dice.uniform(-error, error)
        bad += second < first
    return bad / times


dice = random.Random(14)
for distance in (0, 2, 5, 10, 15, 20):
    formula = max(0, 1 - distance / 20) ** 2 / 2
    print(
        f"{distance:2} ms apart: formula {formula:.3f}, simulation {swapped(distance, 10, dice):.3f}"
    )
```

At 5 ms apart, 28 pairs in a hundred come out swapped. That is the answer to the guess. With events right next to each other it is half: the clock becomes a coin toss.

The model is optimistic in one respect and pessimistic in another. It is pessimistic because real errors gather around zero. It is optimistic because a clock's error isn't drawn afresh for each event: it *persists*. If machine A is 8 ms fast, it will be fast for every event in the next minute, and the swaps will come in a run, always in favour of the same machine.

## How a computer sets its clock over the network, and where the sum fails
NTP estimates the difference between two clocks with four times. The client sends at $T_1$; the server receives at $T_2$ and responds at $T_3$, by its own clock; the client receives at $T_4$. The sums are:

$$ \theta = \frac{(T_2 - T_1) + (T_3 - T_4)}{2} \qquad\qquad \delta = (T_4 - T_1) - (T_3 - T_2) $$

$\theta$ is the estimated offset, and $\delta$ is the travel time, there and back. The estimate assumes that the way there and the way back take the same time.

::: teorema The error fits within half a round trip
If the clocks run at the same rate during the exchange, the true offset lies between $\theta - \delta/2$ and $\theta + \delta/2$. The result is in [@mills1991]; the proof that follows is this lesson's own.
:::

::: demonstracao
Let $x \ge 0$ be the time there, $y \ge 0$ the time back and $\theta^*$ the true offset. Then $T_2 - T_1 = x + \theta^*$ and $T_4 - T_3 = y - \theta^*$. Substituting, $\theta = \theta^* + (x - y)/2$ and $\delta = x + y$. Since $x$ and $y$ are not negative, $\lvert x - y \rvert \le x + y = \delta$. Hence $\lvert \theta - \theta^* \rvert \le \delta/2$. $\blacksquare$
:::

```svg alt="Two clocks as vertical lines. The message from client to server is long and slanted; the one back is short. The four times are marked. A bar below shows that the estimate assumes the middle of the trip and that the true value lies somewhere within half a trip on either side." legenda="The way there took longer than the way back, and the client can't know it. It assumes the middle and is wrong by half the difference. The green band is what it can guarantee."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="70" y="28" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">client</text><text x="300" y="28" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">server</text><path d="M70 40V214" stroke="#6aaeff" stroke-width="3"/><path d="M300 40V214" stroke="#facc15" stroke-width="3"/><path d="M70 54L292 146" stroke="#f472b6" stroke-width="3"/><path d="M299 149L286 149L290 139z" fill="#f472b6"/><path d="M300 168L78 194" stroke="#34d399" stroke-width="3"/><path d="M71 195L82 188L83 199z" fill="#34d399"/><circle cx="70" cy="54" r="6" fill="#e6edf3"/><circle cx="300" cy="150" r="6" fill="#e6edf3"/><circle cx="300" cy="168" r="6" fill="#e6edf3"/><circle cx="70" cy="195" r="6" fill="#e6edf3"/><text x="40" y="59" font-size="16" fill="#e6edf3" text-anchor="middle">T1</text><text x="330" y="150" font-size="16" fill="#e6edf3" text-anchor="middle">T2</text><text x="330" y="176" font-size="16" fill="#e6edf3" text-anchor="middle">T3</text><text x="40" y="200" font-size="16" fill="#e6edf3" text-anchor="middle">T4</text><text x="200" y="86" font-size="15" fill="#f472b6">slow there</text><text x="130" y="176" font-size="15" fill="#34d399">quick back</text><rect x="70" y="238" width="230" height="16" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><circle cx="185" cy="246" r="8" fill="#e6edf3"/><circle cx="116" cy="246" r="8" fill="#fb8b8b"/><text x="196" y="282" font-size="15" fill="#e6edf3" text-anchor="middle">estimate</text><text x="110" y="282" font-size="15" fill="#fb8b8b" text-anchor="middle">truth</text></svg>
```

In the program, the server is always 25 ms ahead and the whole trip always takes 40 ms or less. Only the split between there and back changes.

```python rodar
def exchange(offset, there, back, work=1):
    """Times in ms. The asker's clock shows real time; the other one is `offset` ahead."""
    t1 = 0
    t2 = there + offset
    t3 = t2 + work
    t4 = there + work + back
    estimate = ((t2 - t1) + (t3 - t4)) / 2
    trip = (t4 - t1) - (t3 - t2)
    return estimate, trip


for there, back in ((10, 10), (30, 10), (4, 36), (0, 40)):
    estimate, trip = exchange(25, there, back)
    print(
        f"there {there:2}, back {back:2}: estimated {estimate:4.0f}, error {estimate - 25:4.0f},",
        f"guarantee: between {estimate - trip / 2:.0f} and {estimate + trip / 2:.0f}",
    )
```

In the last three lines the whole trip is the same, and the error goes from $+10$ to $-20$. *Nothing in the four numbers lets you tell the cases apart.* The true value, 25, is inside the guarantee in all of them, and in the last line it sits right on the edge.

This has a consequence for security. The standard that authenticates NTP warns that an attacker on the path can delay one direction only, without touching the content, and that cryptography doesn't solve it. The damage is limited to half the round trip [@franke2020, section 8.6]. The theorem above is the reason for that limit.

## Measured errors vary more than a thousandfold
| Setting | Error or uncertainty | Source |
|---|---|---|
| NTP over the internet | tens of ms; 100 ms or more with asymmetric routes | [@kulkarni2014, section 1] |
| Facebook's web servers, 12 days in August | 35 ms at the 99.9th percentile | [@lu2015] |
| TrueTime in Spanner, 2012 | from 1 to 7 ms, 4 ms most of the time | [@corbett2012, section 3] |
| Huygens, on a testbed | tens of ns | [@geng2018] |
| Sundial, with injected faults | a bound of about 100 ns | [@li2020] |

The rows don't measure the same thing. Facebook's is an observed skew. TrueTime's is a *limit* that the system promises not to exceed. The last two come from controlled environments, reported by those who built the systems. Comparing one system's typical skew with another's limit is a common mistake in product presentations.

# linhas
## Why the rule of the greatest plus one works
The rule on line 6 of the program fits in one expression: the new number is the greater of your own and the received one, plus one. Proving that it works takes a few lines, and what it does *not* prove matters more.

::: teorema Clock condition (Lamport, 1978)
If each machine adds 1 for every event and, on receiving a message, starts from the greater of its own number and the received one, then $a \to b$ implies $L(a) < L(b)$ [@lamport1978, p. 560].
:::

::: demonstracao
Follow the three rules of the definition. (1) On the same machine, each event gets a number greater than the one before. (2) A receipt starts from a number greater than or equal to the one in the message and adds 1, so it exceeds the sender's. (3) If $L(a) < L(b)$ and $L(b) < L(c)$, then $L(a) < L(c)$. Since every relation $a \to b$ is built out of steps (1) and (2) chained by (3), the inequality always holds. $\blacksquare$
:::

The converse is false, and not through carelessness. If $L(a) < L(b)$ guaranteed $a \to b$, two simultaneous events would always have to receive the same number. Three events are enough to break that: if $a \to b$ and $c$ is simultaneous with both, $c$ would have the number of $a$ and the number of $b$, which differ. A single number can't hold an order with gaps in it.

## From the stamp to a single queue: knowing when it is safe to act
Lamport didn't stop at the stamp. He showed how several copies can run the same commands in the same order, without a boss [@lamport1978, pp. 561-562]. Each command carries the stamp and the name of the machine, which breaks ties. The difficulty lies elsewhere: when you see the command with stamp 5, how do you know that there isn't one with stamp 4 on its way?

::: teorema The waiting rule
Suppose that messages between each pair of machines arrive in the order they were sent and that every machine sends its commands to all the others. If a copy has already received, from each of the other machines, some message with a stamp greater than or equal to $T$, then no command from elsewhere with a stamp lower than $T$ is still to arrive.
:::

::: demonstracao
Suppose that a command with stamp $t < T$, from machine $j$, hasn't arrived yet. The copy has already received from $j$ a message with stamp $u \ge T > t$. On machine $j$ the stamps only grow, so the command was sent before the message with stamp $u$. Since messages from $j$ arrive in the order they were sent, it would have arrived first. Contradiction. $\blacksquare$
:::

The program delivers the same messages to three copies in different orders. Messages without a command only announce how far each machine has counted.

```python rodar
class Copy:
    def __init__(self, name, everyone):
        self.name, self.queue, self.heard, self.done = name, [], {n: 0 for n in everyone}, []

    def receive(self, stamp, sender, command=None):
        self.heard[sender] = stamp
        if command:
            self.queue.append((stamp, sender, command))

    def act(self):
        while self.queue:
            stamp, sender, command = min(self.queue)
            if any(heard < stamp for other, heard in self.heard.items() if other != sender):
                return
            self.queue.remove((stamp, sender, command))
            self.done.append(command)


everyone = ["A", "B", "C"]
messages = {
    "A": [(1, "reserve 5"), (4, None)],
    "B": [(2, "cancel"), (5, None)],
    "C": [(3, "reserve 2"), (6, None)],
}
arrivals = {"A": "ABCABC", "B": "CBACBA", "C": "BBAACC"}
for name, order in arrivals.items():
    copy, following = Copy(name, everyone), {n: 0 for n in everyone}
    for sender in order:
        stamp, command = messages[sender][following[sender]]
        following[sender] += 1
        copy.receive(stamp, sender, command)
        copy.act()
    print(
        "copy",
        name,
        "| arrived:",
        " ".join(order),
        "| ran:",
        copy.done,
        "| waiting:",
        len(copy.queue),
    )

quiet = Copy("A", everyone)
for sender, stamp, command in (("A", 1, "reserve 5"), ("B", 2, "cancel"), ("B", 5, None)):
    quiet.receive(stamp, sender, command)
    quiet.act()
print("C stays silent | ran:", quiet.done, "| waiting:", len(quiet.queue))
```

All three ran the same list. This is the seed of what is now called state machine replication.

The last line shows the price. With one machine silent, nobody runs anything, not even what has already arrived. The paper says so openly: the failure of one machine halts the system, and without physical time there is no way to tell a stopped machine from a slow one [@lamport1978, p. 562]. Replacing "I have heard from everyone" with "I have heard from the majority" is the step towards the protocols in the lesson on quorums and consensus.

## The vector keeps everything, and the proof shows why
Each machine $i$ keeps a vector $V$ with one counter per machine. For each event of its own, it adds 1 to $V[i]$. On receiving a message with vector $W$, it first replaces each position with the greater of $V$ and $W$ and then adds 1 to $V[i]$. We write $V \le W$ when no position of $V$ exceeds that of $W$, and $V < W$ when, in addition, the vectors are different.

::: teorema The vector characterises the relation
$a \to b$ if and only if $V(a) < V(b)$. The result is in [@mattern1989] and in [@schwarz1994, theorem 3.3]; the proof that follows is this lesson's own.
:::

::: demonstracao
The central point is the meaning of each position: $V(b)[i]$ is the *number of events of machine $i$ that $b$ has come to know about*, counting $b$ itself if it belongs to machine $i$. This holds at the start and both rules preserve it, because whoever knows a machine's fifth event knows the four before it.

**Forwards.** If $a \to b$, everything $a$ knows reached $b$. No position goes down, so $V(a) \le V(b)$. And $b$ knows at least one more event, itself, so the vectors are different.

**Backwards.** Suppose $V(a) < V(b)$, with $a$ being the $k$-th event of machine $i$. Then $V(a)[i] = k$, and $V(b)[i] \ge k$. Hence $b$ knows at least $k$ events of machine $i$, among them the $k$-th, which is $a$. Knowing $a$ means $a = b$ or $a \to b$. The vectors are different, so $a \to b$. $\blacksquare$
:::

The backwards half of the proof brings a shortcut: if you know which machine $a$ came from, a single position answers the question. This is lemma 3.4 in [@schwarz1994].

## No shorter vector works every time
One counter per machine is a burden when there are thousands of them. Can it be compressed? Charron-Bost dealt with the size of logical clocks in 1991 [@charronbost1991]. The result, as Schwarz and Mattern present it, is that for every $N$ there is an execution with $N$ machines in which no vector with fewer than $N$ real numbers characterises the relation [@schwarz1994, section 4.3].

The proof is a beautiful one and fits in an exercise, in the "your turn" section. What stays here is the consequence. Anyone who advertises complete causality with a stamp of fixed size is giving something up: either they accept errors, or they assume something about the system, such as synchronised clocks or few active machines. It is worth asking which.

## The hybrid clock: time and cause in 64 bits
Lamport's number doesn't talk to the calendar. "What did the stock look like at 10 o'clock?" has no answer in it. Kulkarni and colleagues joined the two worlds in 2014 [@kulkarni2014]. Each stamp has two parts. $l$ is the latest physical time anyone has heard of. $c$ is a counter that only comes into play when $l$ can't move forward.

::: experimento The co-operative's case with a hybrid clock
The stock machine is still 5 seconds slow. Compare the stamp with the real time, which only we know.

```python rodar
class Hybrid:
    def __init__(self, offset):
        self.offset, self.l, self.c = offset, 0, 0

    def stamp(self, real, received=(0, -1)):
        physical, before = real + self.offset, self.l
        lm, cm = received
        self.l = max(before, lm, physical)
        if self.l == before == lm:
            self.c = max(self.c, cm) + 1
        elif self.l == before:
            self.c += 1
        elif self.l == lm:
            self.c = cm + 1
        else:
            self.c = 0
        return self.l, self.c


shop, stock = Hybrid(0), Hybrid(-5)
order = shop.stamp(100)
picking = stock.stamp(102, order)
dispatch = stock.stamp(104)
checked = stock.stamp(109)
for event, real, stamp in (
    ("order", 100, order),
    ("picking", 102, picking),
    ("dispatch", 104, dispatch),
    ("checked", 109, checked),
):
    print(
        f"{event:10} real time {real}, stamp {stamp}, distance from real time {stamp[0] - real:+}"
    )
print("in order:", order < picking < dispatch < checked)
```
:::

The stock machine's clock showed 97 at the picking. The stamp came out as $(100, 1)$, because the order brought the news that 100 had already come. When the local clock went past 100, the stamp went back to following it, and the counter returned to zero.

::: teorema The hybrid stamp stays close to the time
If the physical clocks differ from each other by at most $\varepsilon$, then, for every event $f$, $0 \le l(f) - \mathrm{pt}(f) \le \varepsilon$, where $\mathrm{pt}(f)$ is the local physical time [@kulkarni2014, theorem 2 and corollary 1].
:::

::: demonstracao
The algorithm always takes a maximum that includes $\mathrm{pt}(f)$, so $l(f) \ge \mathrm{pt}(f)$. For the other side, $l(f)$ is the physical time of some event $g$ with $g = f$ or $g \to f$, because the maximum only copies times that arrived in messages. At the real instant when $g$ occurred, the clock of $f$ showed at least $\mathrm{pt}(g) - \varepsilon$, and since then it has only moved forward. Hence $\mathrm{pt}(f) \ge l(f) - \varepsilon$. $\blacksquare$
:::

The proof uses the fact that the local clock doesn't go backwards. The paper handles the opposite case with a limit: messages whose time is far ahead are ignored and logged for inspection [@kulkarni2014, section 4]. That is the defence against the machine that sends the number one billion.

In the authors' tests in a cloud, with up to 16 machines exchanging messages without a pause, the counter didn't go above 9 [@kulkarni2014, section 5.1]. That is why the two parts fit in 64 bits.

The hybrid inherits both of Lamport's limits: it doesn't reveal simultaneity, and it can't see the telephone call.

## Waiting for the doubt to pass
The telephone call can only be solved with good physical clocks and with the size of the doubt on display. That is the idea of TrueTime: the function that tells the time returns an interval that contains the real time [@corbett2012, section 3]. To record something, the database takes the *upper* limit of the interval as the timestamp and only shows the result once the *lower* limit has gone past the timestamp.

::: teorema The wait guarantees the order of the world
If the intervals always contain the real time, and transaction 2 starts after transaction 1 becomes visible, then the timestamp of 1 is lower than that of 2 [@corbett2012, section 4.1.2].
:::

::: demonstracao
Let $t_1$ be the real instant when 1 becomes visible and $s_1$ its timestamp. The waiting rule requires the lower limit to have gone past $s_1$, and the real time is never below the lower limit. Hence $s_1 < t_1$. Transaction 2 starts at $t_2 \ge t_1$ and takes the upper limit, which is never below the real time. Hence $s_2 \ge t_2$. Putting it together: $s_1 < t_1 \le t_2 \le s_2$. $\blacksquare$
:::

```svg alt="A line of real time. Transaction 1 takes the upper limit of the interval of doubt as its timestamp and stays hidden until the whole interval has gone past the timestamp. When it appears, transaction 2 starts and gets a timestamp further right." legenda="The yellow band is the clock's doubt. Timestamp s1 is its right edge. The transaction only appears when the left edge goes past s1; so everything that comes later gets a higher timestamp."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M14 206H388" stroke="#94a3b8" stroke-width="2"/><path d="M390 206L379 200L379 212z" fill="#94a3b8"/><text x="386" y="234" font-size="15" fill="#a9b7c6" text-anchor="end">real time</text><rect x="30" y="46" width="110" height="26" rx="6" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="85" y="64" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">doubt</text><rect x="146" y="92" width="110" height="26" rx="6" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="201" y="110" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">doubt</text><path d="M140 34V206" stroke="#6aaeff" stroke-width="3" stroke-dasharray="6 5"/><text x="140" y="26" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">timestamp s1</text><rect x="85" y="146" width="116" height="26" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="143" y="164" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">wait</text><rect x="203" y="146" width="96" height="26" rx="6" fill="#34d399"/><text x="251" y="164" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">1 appears</text><circle cx="330" cy="206" r="9" fill="#c084fc"/><text x="330" y="190" font-size="16" fill="#c084fc" text-anchor="middle" font-weight="700">s2</text><circle cx="140" cy="206" r="9" fill="#6aaeff"/></svg>
```

The program tests every possible pair of errors, with and without the wait. A tie counts as out of order.

```python rodar
from itertools import product


def inverted(error, waits):
    """Every possible pair of errors, in whole ms. The second starts right after the first appears."""
    bad, total = 0, 0
    for e1, e2 in product(range(-error, error + 1), repeat=2):
        start = 1000
        s1 = start + e1 + error
        appears = start
        if waits:
            while appears + e1 - error <= s1:
                appears += 1
        s2 = appears + e2 + error
        total += 1
        bad += s2 <= s1
    return bad, total, appears - start


for error in (1, 4, 7):
    for waits in (False, True):
        bad, total, delay = inverted(error, waits)
        print(
            f"error up to {error} ms, waits {waits}: {bad} of {total} pairs out of order, delay {delay} ms"
        )
```

The delay is twice the error, plus the millisecond needed to go past it. It is the same $2\varepsilon$ as in the chance of a swap. The wait buys order with latency, the trade from the previous lesson, and the price is in proportion to the quality of the clock. In Spanner it usually runs at the same time as the conversation between copies, so it weighs less than it seems [@corbett2012, section 4.2.1].

The whole proof rests on five words: "always contain the real time". If a clock strays outside the limit, nothing fails with a bang. The order merely stops being guaranteed.

## There is a floor for synchronisation
Can a better algorithm bring the doubt down to zero? Not if the network delay varies. The problem was studied by Lundelius and Lynch in 1984 [@lundelius1984]. The case of two machines shows the reason, and the technique of "shifting" executions reappears in proofs about the cost of consistency [@attiyawelch1994].

::: teorema Two machines can't agree better than half the uncertainty
Suppose clocks that keep perfect rate, with an unknown offset, and messages that take between $d-u$ and $d$. No algorithm guarantees that, at the end, the two adjusted clocks differ by less than $u/2$.
:::

::: demonstracao
Take execution A: messages from 1 to 2 take $d$, and those from 2 to 1 take $d-u$. Now bring all of machine 2's events forward by $u$ in real time, and have its clock show the same times as before at those events. In the resulting execution B, messages from 1 to 2 take $d-u$ and those from 2 to 1 take $d$, within what is allowed.

Each machine sees, on its own clock, exactly the same sequence in both executions. So it makes the same adjustment. But in B the clock of machine 2 is $u$ ahead of where it was in A at the same real instant. The difference between the adjusted clocks, which was $D$ in A, is $D + u$ in B. If both were smaller than $u/2$ in size, the distance between them would be less than $u$, and it is equal to $u$. $\blacksquare$
:::

This is the two-worlds argument from the previous lesson again. What limits synchronisation is the *uncertainty* of the delay, not the delay. A long, steady fibre synchronises better than a short, congested network. That is why the most precise systems record the time on the network card and throw away the measurements that were caught in a queue [@geng2018].
# quebre
## "Last write wins" loses data in silence
The defect in the lesson is a rule in many databases, not a beginner's slip. Cassandra's documentation explains that the original Dynamo used vectors to reconcile writes and that Cassandra adopted a more direct model: every change carries a timestamp, and the latest wins [@cassandra2026].

The rule has a real virtue: the copies always converge, because all of them choose the same winner. What it doesn't promise is that the winner is the last one. The formula for the chance of a swap says when this matters. If two corrections to the same data reach different machines less than $2\varepsilon$ apart, some of them are lost. If they arrive minutes apart and the clocks are synchronised, the risk vanishes, until the day a machine loses synchronisation.

Three questions help you decide whether you can live with it. Is the data replaced as a whole, like an address, or does it accumulate, like a balance? Does the person who loses a write find out? Does the timestamp come from the server or from the person's device, whose clock nobody watches?

## An identifier with the time inside orders almost everything
Many systems have replaced random identifiers with others that begin with the time, such as UUID version 7, from 2024: the first 48 bits are the milliseconds since 1970, and the rest is chance or a counter [@davis2024, section 5.7]. The advantage is concrete. Records created one after another sit together in the database index.

The mistake is to use that identifier to decide order. Between machines, it carries the clocks' error, with the same chance of a swap worked out earlier. Within one machine, the standard has to ask for care: whoever generates it should check that the new one is greater than the previous one, because the clock may go back and the counter may roll over [@davis2024, section 6.2].

Here is a rule of thumb from this lesson: *an identifier with the time inside is for storing together what was born together*. To say what came before, use the version of the data or the sequence of whoever records it.

## One extra second brought down a subtraction
In the Cloudflare case, the service measured how long each name server took, in order to prefer the fastest. The language in use didn't offer a monotonic clock at the time, and the measurement was the difference between two times of day. With the extra second, the difference turned negative. The value was stored, went into a weighted draw and reached a function that doesn't accept negative numbers [@grahamcumming2017].

The program below imitates the mechanism, with invented values. The second server responded in 30 ms, but the clock went back one second in the middle.

```python rodar
readings = [("server 1", 1000.000, 1000.030), ("server 2", 1000.990, 1000.020)]


def score(start, end):
    return 1 / (end - start)


for name, start, end in readings:
    print(name, "took", round(end - start, 3), "s, score", round(score(start, end), 1))
scores = {name: score(start, end) for name, start, end in readings}
print("sum of the weights:", round(sum(scores.values()), 1))
print("any negative weight:", min(scores.values()) < 0)
```

Notice where the defect shows up. The sum with the times didn't fail: it returned $-0.97$ and carried on. The error blew up far away, in a draw that has nothing to do with clocks. The company's first fix was to discard negative measurements. The fix at the root is to measure duration with a monotonic clock, such as `time.monotonic()` in Python.

## Smoothing out the extra second can go wrong too
One way out for the extra second is to spread it. Google recommends 24 hours, from noon to noon UTC, in which each second lasts slightly longer, a change of about 11.6 parts per million [@googlesmear]. No clock goes backwards.

The trouble is mixing. In June 2015, some of the public time servers smoothed the second out and others didn't. Machines with four sources, two of each kind, were left without a majority and couldn't decide what time it was [@reilly2019, section 3.2]. Each source, on its own, made sense. The same standard recommends using at least four independent sources and *watching* whether they agree.

The future of the extra second has been settled in broad terms. In 2022, the General Conference on Weights and Measures resolved that the tolerated difference between atomic time and the rotation of the Earth will increase by 2035, with a new limit that ensures the continuity of UTC for at least a century [@cgpm2022]. Systems written today still have to live with the current rule.

## The time is a target for attack as well
Malhotra and colleagues showed in 2016 that an attacker on the network could change the time of NTP clients without authentication, and that an attacker off the path could, under certain conditions, block synchronisation with very few packets [@malhotra2016]. The reason someone would want this is in the same paper: a computer taken back to the past accepts certificates that have since been revoked.

The response, in 2020, was NTS, which authenticates the time messages [@franke2020]. As we saw, it doesn't prevent deliberate delay. For an architect, the lesson is to put the time on the list of security dependencies. Session expiry, certificate validity, lock deadlines and audit timestamps all trust it.

## When the gap between two clocks becomes an accusation
Time is also used to point the finger. The train company, the people and the numbers in this scene are fictional.

Jurema has driven trains for eleven years. She received a letter: "departure without authorisation, according to the records". The attachment has two lines, in order of time.

| Time | Source | Fact |
|---|---|---|
| 07:42:10.3 | train computer | departure |
| 07:42:12.1 | control centre | authorisation 8817 issued |

She left 1.8 seconds before she was allowed to. She says she waited, as always.

Percival, in safety, signed the letter and is no persecutor. The year before there were three real departures without authorisation. If he closes a case like this without acting and there is an accident, his is the name on the file. Ilka put the report together. She was asked for "the events in order", and she sorted by the time column, which was the one there was.

### The record also testifies in her favour
Ilka went back to the data when she learned what the report had been used for. The train's clock is set in the depot, before dawn, and can be 3 seconds out. The centre's can be 0.2 out. With 3.2 seconds of combined doubt, a difference of 1.8 **doesn't say** which came first.

There was more to be learned. The centre sends messages, and the train notes when each one arrives. None arrives before it leaves. If the records say otherwise, the train's clock is behind by at least that much. The program uses five messages from that morning, in seconds after 7:42.

```python rodar
messages = [(3.0, 1.2), (12.1, 9.8), (21.4, 18.8), (30.9, 28.7), (44.0, 41.5)]

behind = max(sent - arrived for sent, arrived in messages)
departure, authorisation = 10.3, 12.1
print(f"train clock behind by at least {behind:.1f} s")
print(f"departure, at the earliest: {departure + behind:.1f} s")
print(f"authorisation: {authorisation:.1f} s")
print(f"margin: {departure + behind - authorisation:.1f} s")
```

The departure happened at least 0.8 seconds **after** the authorisation. The sum supposes that the clock's lag didn't change within that minute, which is reasonable for a crystal and needs to be written down. The second message on the list is 8817 itself. The train's computer noted its arrival at 07:42:09.8 and the departure at 07:42:10.3. On the clock that recorded both things, the order was right all along. Only mixing it with the other clock turned it round.

### A presumption that has already cost people dearly
Peter Ladkin, Bev Littlewood, Harold Thimbleby and Martyn Thomas examined a rule of the English courts: in the absence of evidence to the contrary, the computer is presumed to have been working. They consider it incompatible with what is known about software. One of the cases they tell is that of two nurses accused of falsifying notes, because these didn't match the system. The trial collapsed three years later, when a technician from the manufacturer admitted the cause of the discrepancy [@ladkin2020, p. 4].

The text is an argument by software specialists, about English law, and not a survey of how many records are wrong. It would also be a mistake to conclude the opposite, that records are worth nothing: it was with records that Ilka defended Jurema. What changes is the question. Instead of "what does the system say?", ask "which clock, with what error, compared with which?".

### Correct one case or open all fourteen
Percival could have withdrawn the letter quietly. Ilka brought the rest: in two years, 14 warnings had used the same report. In five, the difference was smaller than 3.2 seconds. In two, it was over 40, and no doubt about clocks explains those.

Reviewing the five had a price. The company would admit in writing that it had punished without proof. The two dangerous departures would be contested along with them, with the sentence "your clock is no good". The legal department came in before the first letter went out, because discipline at work has rules and channels of its own, and this lesson doesn't teach them.

They reopened the five. The report gained an uncertainty column and a third possible result, "order not determined". Percival lost something real: there will be cases where he is suspicious and can't act. In exchange, when the difference is 40 seconds, his word will carry more weight.

::: exercicio Write the line in the report
Tomé's badge opened the room at 22:04:31. The alarm recorded "door forced" at 22:04:29. These are two systems, each with an error of up to 2 seconds. Someone wrote: "Tomé forced the door and then used his badge". Rewrite it in up to four sentences.
:::
::: solucao
One version: "There are two records 2 seconds apart: the alarm at 22:04:29 and the badge at 22:04:31. The clocks may disagree by up to 4 seconds, so they can't determine the order. Nor do the records say who forced the door. To find out, we still need the corridor camera and a conversation with Tomé, who hasn't been heard yet."

**Marking, from 0 to 5.** Adds the two errors and compares them with the difference (2). Writes "not determined", without swapping it for "probably" (1). Separates what the record shows from who did it (1). Says what evidence would settle it, and includes hearing the person (1).
:::

**One step up.** A principal notices that the report was built to follow operations and turned into evidence without anyone changing its precision. She writes in the header what it is **not** for. A director looks at the request she made in January, "zero tolerance, answer within 48 hours". With that deadline, nobody had time to ask about the clock. The hurry was hers, and the letter went to Jurema.

## The wrong vector loses writes too
Swapping the time for counters doesn't close the subject. Preguiça and colleagues showed a defect in databases that keep one counter per *server* [@preguica2010, section 3.2]. Two people read the same data and write through the same server, without seeing each other. The server numbers the writes 1 and 2. By the vector's rule, 2 includes 1, and the first person loses what they wrote.

The fix separates two pieces of information that had been mixed together: *who I am*, a single dot, and *what I had already seen*, the context.

```python rodar
def per_server(writes):
    """Each write carries only server B's counter."""
    kept = []
    for value, context, number in writes:
        kept = [k for k in kept if k[1] > number]
        kept.append((value, number))
    return [value for value, _ in kept]


def with_dot(writes):
    """Each write carries its own number and, separately, what the client had already seen."""
    kept = []
    for value, context, number in writes:
        kept = [k for k in kept if k[1] not in context]
        kept.append((value, number))
    return [value for value, _ in kept]


simultaneous = [("Street A", set(), 1), ("Street B", set(), 2)]
correction = simultaneous + [("Street C", {1, 2}, 3)]
for name, writes in (
    ("two people who don't see each other", simultaneous),
    ("and someone corrects both", correction),
):
    print(name, "| counter only:", per_server(writes), "| with a dot:", with_dot(writes))
```

With the dot, both writes survive until someone sees them and corrects them. The size of the stamp grows with the number of copies of the data, not with the number of clients [@preguica2010]. The earlier solution, one counter per client, worked and grew too large. It is the same trade as in the section on the size of the vector, solved with a careful choice of *who* counts as a participant.

## Databases without a special clock pay in another way
CockroachDB keeps the same isolation guarantee without Google's equipment. When a read finds a value whose timestamp falls in the window of doubt, it doesn't know whether the value belongs to the past or to the future. So it restarts the transaction with a slightly higher timestamp. The authors sum up the difference: one always waits after writing, and the other sometimes repeats the read [@kimball2022].

The price that remains has a name in the company's own text, the *causal reverse*: two transactions with no data in common, one caused by the other outside the database, may receive inverted timestamps. It is Lamport's telephone call, 40 years later.

And there is a declared limit. The maximum offset tolerated is 500 ms by default, and a server that finds itself more than 80% of that limit away from at least half of the others shuts itself down [@cockroachfaq2026]. The same page describes a case where not even this protects you: a virtual machine that is suspended and moved wakes up with the old time and may, for a moment, serve stale data. A limit on the error is an assumption, and assumptions need alarms.

## A bad clock is rarer than a bad processor, and that doesn't end the conversation
Google's argument for trusting TrueTime is statistical: on its machines, faulty processors were six times more common than clocks outside the limit [@corbett2012, section 5.3]. It is a good reason not to lose sleep, and a reason that doesn't transfer. It holds for those machines, under that monitoring, where a computer with an odd frequency is taken out of service.

The same paper shows the uncertainty rising for an hour when two time servers were switched off for maintenance. Nothing went wrong. The database became *slower*, because it waited longer. That is the behaviour you want: when the clock gets worse, the system loses speed, not correctness.

On the other side, remember the size of the problem you are avoiding. In an eventually consistent system at Facebook, about 0.0004% of reads of vertices would have had a different response if the system were linearizable [@lu2015]. Four in a million. For a like, that is nothing. For a system with a billion reads a day it is four thousand a day, and the question goes back to the business.

::: debate Should causal order live in the network or in the application?
In the 1980s and 1990s, one line of research proposed that the messaging layer itself should deliver everything in causal or total order, so that applications wouldn't have to think about it.

**Cheriton and Skeen** disagreed in 1993, with four limitations [@cheriton1993, section 3]. The layer doesn't recognise causes that travel outside it, such as a shared database. It can't express that several messages form a group. It doesn't know the other ordering constraints the application has. And it charges a cost that a solution at the level of the data wouldn't. Their remedy is versions and timestamps on the *state* itself.

**This lesson's reading, not the authors':** the thirty years that followed proved both sides right in different places. Version numbers on a database row, as in the lesson's fix, are Cheriton and Skeen's proposal. And every queue with ordered partitions is a modest version of the other one. The decision "a sequence per account" combines the two: order guaranteed by the layer, inside a border chosen by the application.
:::
# agora
## Exercises, from the drawing to the proof
::: exercicio Who could have caused whom?
The shop records $a_1$, sends a message at $a_2$ and records $a_3$. The stock machine records $b_1$, receives the message at $b_2$ and records $b_3$. (a) Give the Lamport stamp and the vector (shop, stock) of each event. (b) List the simultaneous pairs. (c) Find a simultaneous pair with different Lamport stamps.
:::
::: solucao
(a) Shop: $a_1 = 1$, $a_2 = 2$, $a_3 = 3$; vectors $(1,0)$, $(2,0)$, $(3,0)$. Stock: $b_1 = 1$; $b_2 = \max(1, 2) + 1 = 3$; $b_3 = 4$; vectors $(0,1)$, $(2,2)$, $(2,3)$. (b) $a_1 \parallel b_1$, $a_2 \parallel b_1$, $a_3 \parallel b_1$, $a_3 \parallel b_2$ and $a_3 \parallel b_3$. (c) $a_3$ has 3 and $b_3$ has 4, and neither influenced the other. The pair $a_3$ and $b_2$ has the same number, 3. Equal stamps on different machines guarantee simultaneity; different stamps don't guarantee order.
:::

::: exercicio How often should you synchronise?
A clock drifts from the right time by up to 30 parts per million. Each synchronisation leaves an error of up to 2 ms. The system needs the error never to exceed 5 ms. (a) What is the longest interval between synchronisations? (b) And if you must survive three failures in a row? (c) What is the minimum distance between two events on different machines for the order of their timestamps to be reliable?
:::
::: solucao
(a) That leaves 3 ms for drift. At 30 microseconds per second, $3{,}000 / 30 = 100$ s. (b) With three failures in a row, four intervals go by without a correction: $100 / 4 = 25$ s. (c) Each clock is wrong by up to 5 ms, so the distance has to be at least $2 \times 5 = 10$ ms. Item (b) is what separates a design from a sum: Spanner uses the same kind of reasoning, with an assumed drift of 200 microseconds per second and a check every 30 s, which adds up to 6 ms and explains the uncertainty that climbs from 1 to 7 ms [@corbett2012, section 3].
:::

::: exercicio A snapshot that doesn't lie
Two accounts sit on different servers, with 100 and 50. P sends 30 to Q, and Q sends 10 to P. A report reads P's balance at one moment and Q's at another. Using vectors, say which combinations of readings form a *consistent* snapshot, in which no message was received without having been sent, and show what happens to the total.
:::
::: solucao
A snapshot is consistent when no machine knows more about the other than the other has done in the snapshot. In vectors: $V_Q[P] \le V_P[P]$ and $V_P[Q] \le V_Q[Q]$.

```python rodar
def build():
    """Two accounts on two servers. P sends 30 to Q; Q sends 10 to P."""
    p = [("start", (0, 0), 100), ("P sends 30", (1, 0), 70), ("P gets 10", (2, 2), 80)]
    q = [("start", (0, 0), 50), ("Q gets 30", (1, 1), 80), ("Q sends 10", (1, 2), 70)]
    return p, q


def analyse(p, q):
    for np, vp, balance_p in p:
        for nq, vq, balance_q in q:
            consistent = vq[0] <= vp[0] and vp[1] <= vq[1]
            on_its_way = (30 if vp[0] >= 1 and vq[1] < 1 else 0) + (
                10 if vq[1] >= 2 and vp[0] < 2 else 0
            )
            print(
                f"{np:12} + {nq:12} consistent: {consistent!s:5} accounts {balance_p + balance_q}, on its way {on_its_way}"
            )


analyse(*build())
```

In the five consistent snapshots, the accounts plus the money on its way always add up to 150. In the four inconsistent ones the sum is 160 or 180: money that never existed. A consistent snapshot may not have happened at any instant on the clock, and it is still useful, because it *could* have happened. Chandy and Lamport showed in 1985 how to take such a snapshot without stopping the system, in order to detect properties that, once true, stay true [@chandy1985].
:::

```svg alt="Two timelines, P and Q, with two messages. A green cut line crosses both without any message going back from the future to the past. A red cut line passes before the sending on P and after the receipt on Q, and the message of 30 appears as received without having been sent." legenda="To the left of each line is what the snapshot saw. The green one is possible: the 30 is on its way. The red one saw the 30 arrive without having left, and the total grows."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M40 70H388M40 170H388" stroke="#475569" stroke-width="3"/><text x="16" y="76" font-size="18" fill="#6aaeff" font-weight="700">P</text><text x="16" y="176" font-size="18" fill="#facc15" font-weight="700">Q</text><path d="M150 70L216 160" stroke="#94a3b8" stroke-width="3"/><path d="M220 166L209 159L218 152z" fill="#94a3b8"/><path d="M290 170L342 80" stroke="#94a3b8" stroke-width="3"/><path d="M346 74L345 87L335 81z" fill="#94a3b8"/><circle cx="150" cy="70" r="9" fill="#6aaeff"/><circle cx="350" cy="70" r="9" fill="#6aaeff"/><circle cx="222" cy="170" r="9" fill="#facc15"/><circle cx="290" cy="170" r="9" fill="#facc15"/><text x="196" y="112" font-size="16" fill="#e6edf3" font-weight="700">30</text><text x="326" y="134" font-size="16" fill="#e6edf3" font-weight="700">10</text><path d="M188 40V84L176 150V200" stroke="#34d399" stroke-width="4" fill="none"/><path d="M106 40V84L256 150V200" stroke="#fb8b8b" stroke-width="4" fill="none" stroke-dasharray="9 5"/><text x="222" y="32" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">possible: 150</text><text x="82" y="32" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">impossible</text><text x="150" y="226" font-size="15" fill="#34d399" text-anchor="middle">30 on its way</text><text x="296" y="226" font-size="15" fill="#fb8b8b" text-anchor="middle">30 twice: 180</text></svg>
```

::: exercicio The vector doesn't shrink
Prove that, for every $N \ge 2$, there is an execution with $N$ machines in which no scheme of vectors with $k < N$ real numbers, compared position by position, characterises the relation $\to$. Hint: each machine $i$ makes a send $a_i$ and then a receipt $b_i$, and $b_i$ receives from every machine except one.
:::
::: solucao
**Execution.** Number the machines from 0 to $N-1$, with the count wrapping round. Machine $i$ sends $a_i$ to all the others, except machine $i-1$. The event $b_i$ is its last receipt, after everything sent to it has arrived. Then $a_i \to b_j$ for every $i \ne j+1$, and $a_{j+1} \parallel b_j$.

**Each queue inverts one pair only.** Let $\prec$ be a queue of all the events that respects $\to$. Suppose it puts $b_j \prec a_{j+1}$ and also $b_k \prec a_{k+1}$, with $j \ne k$. Since $k+1 \ne j+1$, we have $a_{k+1} \to b_j$; in the same way, $a_{j+1} \to b_k$. Then $a_{k+1} \prec b_j \prec a_{j+1} \prec b_k \prec a_{k+1}$, a cycle. Contradiction.

**From vectors to queues.** Suppose vectors with $k$ positions such that $x \to y$ if and only if $V(x) < V(y)$. For each position $c$, order the events by the value of $V[c]$, breaking ties by a fixed queue that respects $\to$. If $x \to y$, then $V(x)[c] \le V(y)[c]$, and $x$ comes before $y$. So each position gives a queue that respects $\to$.

**Each pair needs a position.** Take $a_{j+1} \parallel b_j$. If $V(b_j)[c] < V(a_{j+1})[c]$ for some $c$, the queue of $c$ inverts this pair. If that happened for no $c$, we would have $V(a_{j+1}) \le V(b_j)$ and, since the events are simultaneous, $V(a_{j+1}) = V(b_j)$. Take $m \ne j$: $a_{j+1} \to b_m$, hence $V(b_j) = V(a_{j+1}) < V(b_m)$, which would force $b_j \to b_m$. That is false, because nothing is sent after $b_j$. So the position $c$ exists.

There are $N$ pairs, each needs a position, and each position serves at most one pair. Hence $k \ge N$. $\blacksquare$

The result is Charron-Bost's, as presented in [@schwarz1994, section 4.3]. The count in the second step can be checked by brute force:

```python rodar
from itertools import permutations


def study(n):
    """a[i] happens on i; b[j] receives from everyone except j+1."""
    before = {(("a", i), ("b", j)) for i in range(n) for j in range(n) if i != (j + 1) % n}
    loose = [(("b", j), ("a", (j + 1) % n)) for j in range(n)]
    events = [(letter, i) for letter in "ab" for i in range(n)]
    orders, most = 0, 0
    for order in permutations(events):
        place = {e: i for i, e in enumerate(order)}
        if all(place[x] < place[y] for x, y in before):
            orders += 1
            most = max(most, sum(place[x] < place[y] for x, y in loose))
    return orders, most


for n in (2, 3, 4):
    orders, most = study(n)
    print(
        f"{n} machines: {orders} possible orders; each inverts at most {most} of the {n} simultaneous pairs"
    )
```
:::

::: exercicio Choosing the right clock
For each need, choose the tool and say what happens when it fails. (a) Showing a customer the time of a payment. (b) Deciding whether a call went over 2 seconds. (c) Ordering the entries of an account. (d) Detecting that two people edited the same record without seeing each other. (e) Joining the logs of ten services to investigate an incident. (f) Ordering sales from different shops for a "first hundred customers" prize.
:::
::: solucao
(a) Time of day, in UTC, with synchronisation being watched; if it fails, the screen shows the wrong time and the order is still right. (b) A monotonic clock; the time of day may give a negative duration. (c) A sequence given by whoever records the account; with two recorders you need consensus. (d) A version or a vector with a dot; the time alone loses one of the edits in silence. (e) An identifier that travels with the messages, plus a hybrid stamp; by the time alone, effects appear before causes when the services respond faster than the clocks' error. (f) No local tool solves it. Either a single service numbers the sales, with a trip per sale, or the rules of the prize define the criterion, for instance the order of arrival at head office. The second way out is a legal one, and it tends to be the best: the question "who was first?" only has an answer once someone defines first *where*.
:::

## A research plan that fits in a term
**Question.** In the logs of a real system, how often does the order of the timestamps contradict the order of the messages?

**Method.** Use logs that have a call identifier, with sending and receipt recorded. For each message, work out receipt minus sending. Every negative value is a certain contradiction, because nothing arrives before it leaves. Separate them by pair of machines and by hour of the day.

**What you can conclude.** A negative value proves a clock error of at least that size. A positive value proves nothing: a delay of 5 ms can hide an error of 4. The measure is a *floor* for the problem.

**Threats.** Logs written in batches lose the time of the event. Machines that never talk to each other don't show up. And whoever records the time may do so before or after the real sending.

**Ethics.** Logs contain personal data. Work with replaced identifiers, only the fields you need, and with permission.

**Precedent.** Pedro Torres Júnior's dissertation, at the Federal University of Paraná in Brazil, crawled the worldwide network of NTP servers with a robot and found, with 2005 data, thousands of nodes in more than 150 countries and regions, with signs that some of the protocol's assumptions aren't always met in practice [@torres2007]. Twenty years later, repeating part of that portrait with Brazilian servers is an open and inexpensive question.

# lembrar
## What is being debated today
**Do better clocks retire logical clocks?** Precision has gone from milliseconds to tens or hundreds of nanoseconds in controlled environments [@geng2018; @li2020]. The authors of Sundial note that the gain shows up as shorter waits in databases such as Spanner. If the doubt becomes smaller than the time of the fastest message, the time starts to respect causes. Lamport already had this condition in 1978: the error between clocks has to be smaller than the shortest travel time, with some slack for drift [@lamport1978, p. 563].

What is missing is what happens on a bad day. Sundial itself starts from the observation that failures of temperature, links and equipment are common in large data centres and make the uncertainty of other solutions grow to tens or hundreds of microseconds [@li2020, section 1]. Graham attacks from another side: knowing the local crystal so well that losing synchronisation for a while stops being serious [@najafi2022]. The question has moved from "how precise?" to "how honest is the limit when something breaks?".

**Can you trade certainty for size?** The Bloom clock keeps a small stamp and accepts being wrong at times, saying that one event came before another when they were simultaneous. Misra and Kshemkalyani measured precision above 98% in client-server settings, meaning that nearly every "came before" was right. They also measured a setting with few causal relations in which it fell to 1.4%, and they proposed a hypothesis about which applications suit it [@misra2020]. An alternative from 2024 mixes the vector and the hybrid clock: Ishaan Lagwankar's master's thesis proposes stamps for *replaying* an execution while preserving the doubt between simultaneous events, in fewer than four integers for 64 processes, if the clocks are within 1 ms of each other [@lagwankar2024].

**Watching from outside has a limit.** A 2026 paper deals with shared memory, where the order of the clock and the flow of information also diverge. The authors prove that a monitor which only sees the start and the end of operations can't report every true precedence and no false one: it has to choose a side, according to where it places the measurement [@rodriguez2026]. It is a useful warning for anyone setting up distributed tracing: the position of the timestamp in the code decides which kind of error the dashboard will have.

## Open problems and how to attack them
::: aberto A limit on the error that you can trust
**Why it is open.** Spanner, Sundial and Graham depend on a declared limit and handle what makes it grow in different ways [@corbett2012; @li2020; @najafi2022]. The whole guarantee falls if the limit lies.

**Question.** How can a service detect, without special equipment, that the limit reported by the machine is wrong?

**Method.** Use the messages that already circulate: each pair of sending and receipt imposes an inequality between the clocks. Look for sets of inequalities with no solution, with injected faults to measure how many are noticed and how quickly.

**Threat.** You can only detect an error greater than the travel time. On fast networks that is excellent, and between continents it isn't much.
:::

::: aberto Compact causality with a known error
**Why it is open.** Charron-Bost's floor forbids a version that is both exact and small. The approximate versions do well under some patterns of communication and badly under others, and the authors suggest studying them in practical applications [@misra2020].

**Question.** In a real system of microservices, what error does the compact stamp make, and which errors *matter* to someone investigating an incident?

**Method.** Take real traces, work out the exact relation offline with vectors and compare it with the compact stamps.

**Threat.** Traces are usually sampled. A message missing from the sample looks like simultaneity.
:::

::: aberto Proving the order to someone who doesn't trust you
**Why it is open.** Arthur Callado's dissertation, from 2003, already pointed out that time records obtained through NTP were considered to have no legal value in several countries, including the Brazil of that time, for lack of guarantees [@callado2003]. The authentication of the messages has improved since then [@franke2020], and deliberate delay is still possible.

**Question.** Which combination of chained sequence, authenticated time and independent witnesses convinces an audit, and at what cost per record?

**Method.** Define what the attacker can do, including whoever administers the server, and assess designs against that list.

**Threat.** The legal rule changes by country and by sector. Confirm the current requirement with your legal team before you design; this lesson hasn't checked it.
:::

## What would make this lesson change its conclusion
The decision "a sequence per account, time for information only" depends on a single place recording each account. If two places need to record it, the decision falls, and the choice becomes one between consensus, vectors with a merge rule and clocks with a limit.

The preference for not breaking ties by the time depends on the size of $2\varepsilon$ next to the pace of the events. With a reliable limit of microseconds and events seconds apart, breaking ties by the time is defensible, as long as there is an alarm for when the limit is exceeded.

What doesn't change is the distinction from the beginning. *What time it was*, *what came first* and *what influenced what* are three questions. A design becomes clearer the moment someone writes, next to each timestamp, which of them it answers.
