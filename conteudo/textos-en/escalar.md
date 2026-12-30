# ideia
## A system is a list of resources, and the ceiling is the smallest quotient

The short part works out two ceilings and keeps the smaller. The general form serves any number of resources.

::: definicao Demand, capacity and bottleneck
The **demand** $D_i$ on a resource $i$ is the time one request occupies it, adding up every visit. The resource has $m_i$ equal units, such as cores, disks or connections. The highest throughput it allows is $m_i / D_i$. The **bottleneck** is the resource with the smallest value, and the system's throughput obeys $X \le \min_i \dfrac{m_i}{D_i}$.
:::

**With this formula**, the two ways to scale become two operations. Scaling **up** swaps the unit for a faster one: $D_i$ falls. Scaling **out** adds units: $m_i$ rises. In a throughput sum both have the same effect. They part ways at four points the sum doesn't show: the time of each request, the cost of coordinating the units, the price, and what happens when a unit breaks. The rest of this lesson deals with those four points.

The definition also explains the case of Banco Alameda. For the application, $m = 4$ cores per machine and $D = 12$ ms. For the database, $m = 1$ and $D = 2$ ms. Buying machines changes an $m$ that no longer appears in the minimum.

## In 1990 the word "scalable" still had no accepted definition

In 1990 Mark Hill tried to define scalability rigorously and concluded that he couldn't. The first attempt, requiring full efficiency for every algorithm and every size, excludes any machine. The second, comparing with a theoretical machine, depends on the machine chosen. He ended with a challenge to the community: define the word rigorously or stop using it to describe systems [@hill1990, p. 20].

Others answered with more modest definitions, and each one measures one thing.

| Who | What it measures | The question it answers |
|---|---|---|
| DeWitt and Gray (1992), speedup | The same work, a system $N$ times bigger | Do I finish the same task in $1/N$ of the time? |
| DeWitt and Gray (1992), scaleup | Work and system both $N$ times bigger | Do I serve $N$ times more in the same time? |
| Gunther (2008), relative capacity | Throughput with $p$ units divided by throughput with one | How much does the next unit yield? |
| Herbst, Kounev and Reussner (2013), elasticity | How closely the resource on offer follows demand over time | Do I grow **and shrink** at the right moment? |

Telling the first two rows apart avoids a common argument [@dewitt1992, p. 4]. A report that takes an hour asks for speedup. A till with twice the customers asks for scaleup. Many small, independent transactions scale out well. A single large task soon meets the part that can't be split.

Hill also left a piece of practical advice that is still useful. In his view, whoever designs an architecture should think about a range of ten to twenty times the current size, and whoever implements it, two to four times. There is no reason why the best design for an enormous size should be the best for yours [@hill1990, p. 20].

## Four confusions that turn out expensive

**Scalable and fast.** A system can double its throughput each time it doubles its machines and still lose to a well-written program on a single computer. The "Break it" part shows measured cases.

**Scalable and elastic.** Scalability doesn't speak of time: it says that, with more resource, the system copes. Elasticity asks how quickly and how precisely the resource follows demand, and it has scalability as a precondition [@herbst2013]. The NIST definition of cloud treats rapid elasticity as an essential characteristic, **outward and inward** [@nist800145]. Whoever only grows pays for the peak all month.

**More machines and more availability.** Four machines where three are enough for the load survive the loss of one. Four machines where all four are needed break more often than one does. The number doesn't protect you: the spare does.

**One machine and a system without coordination.** A 48-core machine is also a set of processors exchanging messages, through memory. The problems of scaling out appear inside it. That is why the laws in the "Lines" part serve cores and servers alike.

# imagine
## What the pizzeria teaches and what it hides

The pizzeria gets the main thing right: the money went to the visible resource, and the limit was in another. It hides three things.

If the owner hires a second person for the dough, the two will compete for the same worktop and the same flour. With five people, they spend part of their time saying "excuse me". The analogy shows the bottleneck, but not the cost of **coordinating**.

It also hides that the bottleneck **moves**. With two people on the dough, the limit may pass to delivery. Each right purchase creates the next limit.

And it hides the cheapest alternative, which is to change the recipe: dough prepared in the morning. No oven and no new hire, only less work on the tight resource at peak time.

# preveja
## Intuition extends the straight line

From one machine to two, throughput went from 333 to 500. Many people expect it to grow at least a little from 4 to 8. The guess extends a straight line from the first points, and the first points of a scaling curve are always the ones that look most like a line. Exercise 3 measures the effect: up to four machines, a curve with coordination and one without it differ by 2%.

## Even specialists get the name of the bottleneck wrong

The most instructive case comes from data analytics. In 2015 Kay Ousterhout and colleagues examined three ideas accepted in the field: that the network limits, that the disk limits, and that late tasks weigh a lot. They recorded how long each Spark task spent **stopped**, waiting for each resource, and recalculated the duration as if that resource were infinitely fast.

Removing the wait for the network would shorten jobs by at most 2%, at the median. Removing the wait for the disk, by at most 19%. The processor was the limit more often [@ousterhout2015, p. 293]. The authors warn that they measured few workloads, on groups of 5 to 20 machines, and that the result doesn't represent every case. What transfers is the **method**: ask how much the total would improve if a resource were infinite. If the answer is 2%, the purchase is turned down.

The same question fits in one line for Banco Alameda. With an infinite processor, throughput stays at 500. With an infinite database, it goes to 1,333 with four machines. The sum names the bottleneck without relying on opinion.

## The purchase has been announced, and the bottleneck belongs to someone else
The infinite-resource question says in one line what the limit is. It doesn't say how to tell that to someone who has already promised something else. The scene is composite and fictional, with made-up numbers.

A cinema chain sells tickets online. On the last big opening night, sales froze for 50 minutes. Evaristo, the commercial director, announced to the owners of the venues: "for the next one, on 14 May, we are going from 4 servers to 10". The audience applauded. The contract costs £37,800 a month.

Lindalva, the engineer who will install the machines, does the sum first. Each sale takes 40 ms of processor, and each server has 8 cores: today that is 800 sales per second, and with 10 servers it would be 2,000. After the application, every sale goes through the seat map, which writes one seat at a time in 2.5 ms: **400 per second**. With 4 servers or with 10, 400 come out.

The seat map belongs to Dagmar's team.

### Why nobody said so earlier
Lindalva takes the sum to her own manager and hears: "the money has been approved, install them". There are reasons behind the sentence.

Evaristo gave his word in public, in front of people who lost money on opening night. A server is something you can show. "Changing the seat map" won't appear in any photo, and going back on it looks like weakness.

Dagmar asked for two people in March to rework the seat map, and the request was turned down. Now somebody wants to write in a document that "the bottleneck is her team". She reads the sentence as a verdict. She has four people and an audit under way.

Notice what technical language does without meaning to. **"Bottleneck" names a resource, and those who hear it tend to understand a person.** Lindalva changes the title of the document from "The bottleneck is the seat map" to "How many sales per second fit on opening night, and what changes that number".

### Why the announced solution is nearly always a purchase
Fillon and colleagues repeated experiments in which people propose improvements, with 477 French adults. They gave 1,155 ideas for adding something and 297 for taking something away. When the instruction reminded them that taking away was also possible, more people had at least one idea of that kind [@fillon2025, p. 1].

These are laboratory tasks, with no budget and no audience, and the study doesn't say that taking away is better. Often the right thing is to buy. For this lesson, it suggests a cheap question, asked **before** the announcement: "what could we stop doing?". In the seat map, there was something. Each sale wrote the seat twice, once when choosing and once when paying. Joining the two brings the time down to 1.25 ms, and the limit goes up to 800.

### Three paths to the 14th
| Path | Sales per second | What is lost |
|---|---|---|
| Install the 6 servers, as announced | 400 | £37,800 a month, and Evaristo's word once more, on opening night |
| Cancel everything and only rework the seat map | 800, with no slack at all | if a server goes down, it drops to 600; and Evaristo takes it back alone |
| Rework the seat map and install 1 server | 800, even with one server down | five weeks of Dagmar's team, and the audit slips |

Lindalva recommends the third and takes Dagmar with her to the meeting, having agreed that Dagmar is the one who explains the seat map. The promise changes shape. Instead of "10 servers", Evaristo starts to say "twice as many sales per second". It is what the venue owners wanted from the start, and it can be measured before the date.

The price is written down. One of the two people Dagmar asked for in March arrives now, paid for with part of what was not spent. The audit gets three more weeks, and somebody has to ask the auditors for that. And if opening night goes over 800 per second, there will be a queue all the same. Lindalva says so in the meeting, not on the 15th.

::: exercicio Challenge a purchase that has been announced
Your director has announced a purchase that, by your sum, doesn't increase throughput. The limiting resource belongs to another team. Write what you would say to him, in up to six sentences, before talking to anyone else.
:::
::: solucao
One version: "Evaristo, what you promised the venues was that opening night won't freeze, and I want that to happen. By today's measurement, 4 servers can take 800 sales per second, and writing the seats can take 400. With 10 servers, 400 still come out. We can double that number by changing how seats are written, in five weeks, with Dagmar's team, who asked for people to do this in March. Can I show you the test tomorrow, in 15 minutes? If it gives more than 400, I was wrong and I'll install all six."

**Marking, from 0 to 5.** Starts from the purpose of the promise, not from the mistake (1). Gives both limits with a number (1). Doesn't turn the other team into the culprit (1). Offers a test that can prove you wrong, with a date (1). Brings a path he can announce (1).
:::

**One step up.** A principal talks to the owner of the resource **before** writing its name in a document. A director reads the scene backwards: in March, the company refused two people for the seat map, and in April it found £37,800 a month for servers. Whoever approved both taught the teams that a request for people is turned down and a request for machines is applauded.

# rodar
## Near the limit, the change isn't a step

The lesson's sum cuts throughput off at 500 and says nothing about response time. A slightly fuller model shows both. Imagine that each person makes a request, gets the response, thinks for 1 second and asks again. The program adds one person at a time and works out how long each waits at each resource. At each step it uses the rule that whoever arrives at a queue finds, on average, the queue that would exist with one person fewer. The rule holds for a fixed number of customers and service with exponential duration. The model also assumes that each core has its own queue.

::: experimento Throughput and response with two, four and eight machines
```python rodar
def throughput(machines, people, think=1000, database=2):
    queues = [12 / (4 * machines)] * (4 * machines) + [database]
    busy = [0.0] * len(queues)
    for n in range(1, people + 1):
        times = [d * (1 + q) for d, q in zip(queues, busy)]
        per_ms = n / (think + sum(times))
        busy = [per_ms * t for t in times]
    return per_ms * 1000, sum(times)


print("people  machines  requests/s  response in ms")
for people in (100, 400, 800):
    for machines in (2, 4, 8):
        x, r = throughput(machines, people)
        print(f"{people:6} {machines:9} {x:11.0f} {r:15.0f}")
```
The demands are the lesson's: 12 ms of processor and 2 ms of database per request.
:::

**With 100 people**, nothing limits, and the three set-ups are equivalent. With 800, the database rules, and the three are equal again, now with a 600 ms wait. The middle is the interesting stretch. With 400 people, going from 2 to 8 machines hardly changes throughput, from 386 to 391, but it cuts the response from 37 to 23 ms.

This corrects a hasty reading of the lesson. Extra machines **don't raise the ceiling**, but they can shorten the processor queue before the ceiling arrives. Whoever measures only throughput concludes that the purchase was useless. Whoever measures only response at average load concludes that it solved the problem. Both will be surprised on the peak day.

The model also gives a pocket sum. With no waiting at all, a request takes $D = 14$ ms and the person thinks for $Z = 1{,}000$ ms. Throughput can't exceed $N/(D+Z)$, with $N$ people, or 500. The two lines cross at $N^* = 500 \times 1.014 = 507$ people. Below that, the system has room. Above it, each new person only lengthens the queue.

```svg alt="Chart of throughput against number of people: a sloping line of spare capacity and a horizontal line at 500 for the database cross at 507 people; the model's curve follows the first, bends near the crossing and approaches the second" legenda="The dashed lines are the two ceilings. The blue curve is the model's throughput with four machines. The knee, at 507 people, separates the region short of people from the region short of database."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M50 24V210H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M50 210L262 42" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5" fill="none"/><path d="M50 60H384" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5" fill="none"/><path d="M50.0 210.0L87.3 180.5L124.7 151.0L162.0 121.8L180.7 107.3L199.3 93.0L210.6 84.6L221.8 76.6L233.0 69.2L239.3 65.6L247.9 62.1L259.1 60.2L274.0 60.0L292.7 60.0L311.4 60.0L348.7 60.0L382.3 60.0" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="239" cy="60" r="6" fill="#f472b6"/><path d="M239 66V210" stroke="#f472b6" stroke-width="1.5" stroke-dasharray="3 4"/><text x="239" y="229" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">507</text><text x="330" y="50" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">database: 500/s</text><text x="112" y="126" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">room</text><text x="312" y="100" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">model</text><text x="217" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">people using it at the same time</text><text x="58" y="22" font-size="15" fill="#a9b7c6">requests per second</text></svg>
```

## With the same total capacity, one big unit responds better

Eight cores of speed 1 or one of speed 8? The throughput ceiling is the same. The response time isn't.

::: teorema One fast against many slow
Consider Poisson arrivals with rate $\lambda$ and exponential service. A server of rate $m\mu$ has a mean response time less than or equal to that of $m$ servers of rate $\mu$ with a single queue, for every $\lambda < m\mu$.
:::

::: demonstracao
In both systems, the number of requests present goes up by one at rate $\lambda$. With $n$ requests, it goes down at rate $m\mu$ in the single server and at rate $\min(n, m)\mu$ in the group, which is never greater. At equilibrium, the ratio between the chances of having $n$ and $n-1$ requests is $\lambda$ divided by the downward rate at $n$. That ratio is greater or equal in the group for every $n$. So the group's distribution puts more weight on large numbers, and the mean number of requests in it is greater or equal. By Little's law, the mean time is that number divided by $\lambda$, which is the same in both.
:::

**The cause is visible in the proof.** When there are fewer than $m$ requests, the group leaves servers idle, and the single server puts all its strength into whoever is there. The table takes as its unit the service time of one slow server, with $m = 8$:

| Utilisation | One server 8 times faster | Eight slow, single queue | Eight slow, separate queues |
|---|---|---|---|
| 30% | 0.18 | 1.00 | 1.43 |
| 50% | 0.25 | 1.01 | 2.00 |
| 80% | 0.63 | 1.29 | 5.00 |
| 95% | 2.50 | 3.11 | 20.00 |

The last column carries the most practical lesson. Splitting requests at random between eight separate queues costs **eight times** the time of the single server, at any utilisation. Much of what is lost by scaling out doesn't come from having many machines. It comes from having many queues.

The theorem has limits. It assumes that a machine eight times faster for **one** request exists. Today, a bigger machine usually means more cores, not much faster cores. In that case, scaling up is the middle column: a single queue, with shared memory. It is still far better than the last.

## When the tight resource is a single item

The sum $m_i/D_i$ assumes that work spreads evenly among the $m_i$ units. If a fraction $s$ of requests goes to the same item, and an item lives in a single part, its part receives at least $s$ of the total. Throughput is limited to $1/(s D)$, **however many parts there are**. With 10% of requests on one very busy account, more than ten parts don't help the writes.

The DynamoDB team reports this case in production: tables whose contracted capacity was enough in total, and requests were refused all the same, because traffic concentrated on a few items. Another effect came from splitting itself. When a table that had grown in size was split, each part had less throughput, and the application got worse [@elhemali2022, section 4]. Choosing the key to split by belongs to the lesson on splitting the data.

## Read replicas obey Amdahl's law

A common answer for a database at its limit is to add replicas. What does that yield? Suppose a fraction $w$ of requests writes, and that each write has to be applied in **every** replica. Reads are shared between $n$. If each machine can take $c$ operations a second and the total throughput is $X$, each one does $wX + (1-w)X/n$. Setting that equal to $c$:

$$ X = \frac{c}{w + \frac{1-w}{n}} $$

It is the formula of the lesson's challenge, with the fraction of writes in place of coordination. With 5% writes, the ceiling is 20 times the throughput of one machine. With 30%, it is 3.3 times, and four replicas already deliver 2.1. With 100%, no replica helps, and all that is left is to reduce, to move to a bigger machine or to split the data.

The sum assumes that a read and a write cost the same and ignores the messages between machines. It makes clear what to ask before buying replicas: **what is the share of writes at peak?** The price in stale reads is left to the lesson on replicas and lag.

Banco Alameda's decision tackles the other term. Each write has a fixed cost $F$, such as confirming on disk, and a variable cost $v$ per record. Grouping $b$ records into one confirmation, the demand per record is $D(b) = F/b + v$. Going from 2 to 1 ms with $b = 2$ only happens if almost all of it is fixed cost. The team has to measure $F$ and $v$ separately before promising double. And grouping records from **different** requests makes the first wait for the second: you gain throughput and pay in response time. The lesson avoids that price because it groups two writes of the same payment.

# linhas
## Amdahl: the part that can't be split rules in the end

The lesson's challenge uses $1/(\sigma + (1-\sigma)/p)$. The letter $\sigma$ is the fraction of work that can't be split, and $p$ is the number of units. Multiply top and bottom by $p$ and the formula takes a shape that helps to compare it with the ones that follow:

$$ C(p) = \frac{p}{1 + \sigma (p-1)} $$

The denominator is the penalty. Each extra unit adds $\sigma$ to the penalty. As $p$ grows, $C(p)$ approaches $1/\sigma$.

The 1967 paper doesn't contain the equation. According to Hill and Marty, Amdahl argued in words, with limits, and his conclusion favoured a single, faster processor [@hill2008, p. 34]. The law was born, then, as an argument for scaling **up**.

## Gustafson: if the problem grows as well, the sum changes

In 1988 John Gustafson reported gains of 1,016 to 1,021 times with 1,024 processors, in three applications with a serial fraction of 0.4% to 0.8%. Amdahl's sum, with 0.4% and 1,024 processors, would give 201. His explanation: nobody uses a thousand processors to solve the same small problem. The size grows until it fills the time available, and almost only the parallel part grows [@gustafson1988, p. 532]. The formula becomes:

$$ G(p) = \sigma' + (1-\sigma')\,p $$

With 5% and 64 machines, Amdahl gives 15.4 and Gustafson gives 60.9. It looks like a contradiction, and it isn't one.

::: teorema The two laws are the same
If $\sigma'$ is the serial fraction measured **on the parallel system**, and $\sigma$ is the serial fraction of the same work measured **on one unit**, then $\sigma = \dfrac{\sigma'}{\sigma' + (1-\sigma')p}$ and $C(p) = G(p)$.
:::

::: demonstracao
Take the duration on the parallel system as 1: $\sigma'$ in the serial part and $1-\sigma'$ in the parallel one. On a single unit, the parallel part would take $p$ times longer, and the total would be $T = \sigma' + (1-\sigma')p$, which is $G(p)$. The serial fraction measured there is $\sigma = \sigma'/T$. Then $1 + \sigma(p-1) = \frac{T + \sigma'(p-1)}{T} = \frac{\sigma' + p - \sigma' p + \sigma' p - \sigma'}{T} = \frac{p}{T}$. So $C(p) = p \cdot T/p = T = G(p)$.
:::

**In the example**, the 5% measured with 64 machines is the same as 0.08% measured on one. **The laws don't disagree about the sum. They disagree about what stays fixed when the machine grows.** To decide which to use, ask: does the person want the same answer sooner, or a bigger answer in the same time? A balance screen is the first case. Training a model is usually the second.

A master's dissertation from the Federal University of Rio Grande do Norte, in Brazil, criticises both for treating the parallel fraction as fixed or linear and for ignoring the cost of parallelising. The model it proposes lets that fraction vary with the size of the problem and the number of cores, and it estimated the gain better in ten applications, on two servers [@oliveira2019].

## Gunther: when the conversation grows, throughput falls

Amdahl predicts that the gain levels off. Real systems sometimes get **worse**. The universal scalability law adds a term:

$$ C(p) = \frac{p}{1 + \sigma (p-1) + \kappa\, p (p-1)} $$

The term with $\sigma$ stands for **contention**, the queue for something shared. The term with $\kappa$ stands for **conversation**, the cost of keeping copies of data coherent between units. There are $p(p-1)$ ordered pairs of units, which is why the term grows with the square. With $\kappa = 0$, Amdahl's law returns [@gunther2008, p. 3].

::: teorema The point where more becomes less (Gunther)
If $0 \le \sigma < 1$ and $\kappa > 0$, $C(p)$ grows up to $p^* = \sqrt{(1-\sigma)/\kappa}$ and falls afterwards.
:::

::: demonstracao
Write $C = p/Q$, with $Q(p) = 1 - \sigma + (\sigma - \kappa)p + \kappa p^2$. The sign of the derivative is that of $Q - pQ'$. Since $pQ' = (\sigma-\kappa)p + 2\kappa p^2$, what remains is $Q - pQ' = 1 - \sigma - \kappa p^2$. That expression is positive before $p^*$, zero at $p^*$ and negative afterwards.
:::

**The peak comes early.** With $\sigma = 5\%$ and $\kappa = 0.2\%$, it sits at 22 units and the highest gain is 7.4 times. Amdahl, with the same 5%, promised 20. A conversation of two thousandths per pair consumed almost two thirds of the ceiling.

```svg alt="Three gain curves by number of machines up to 64: Gustafson's rises almost straight and leaves the frame, Amdahl's rises and flattens near 15, and Gunther's reaches 7.4 at 22 machines and then falls to 5.2" legenda="All three use a 5% serial part. Gustafson enlarges the problem, Amdahl keeps the problem fixed and Gunther adds the cost of conversation. The pink dot marks the number of machines beyond which buying makes things worse."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M46 24V220H386" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M50 210L144.9 24" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="8 5"/><path d="M50.0 210.0L55.3 200.0L60.7 191.0L66.0 182.7L76.7 168.2L87.3 155.8L103.3 140.3L119.3 127.7L140.7 114.0L162.0 103.0L194.0 89.9L226.0 79.9L258.0 71.8L300.7 63.4L343.3 56.7L386.0 51.4" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M50.0 210.0L55.3 200.1L60.7 191.3L66.0 183.5L76.7 170.6L87.3 160.8L103.3 150.7L119.3 144.5L140.7 140.6L162.0 139.6L194.0 141.2L226.0 144.6L258.0 148.5L300.7 153.8L343.3 158.8L386.0 163.4" fill="none" stroke="#facc15" stroke-width="4"/><circle cx="162" cy="139.6" r="6" fill="#f472b6"/><path d="M162 147V220" stroke="#f472b6" stroke-width="1.5" stroke-dasharray="3 4"/><text x="162" y="238" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">22</text><text x="386" y="238" font-size="15" fill="#a9b7c6" text-anchor="end">64</text><text x="50" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="146" y="42" font-size="16" fill="#34d399" font-weight="700">Gustafson</text><text x="282" y="50" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">Amdahl</text><text x="300" y="138" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">Gunther</text><text x="216" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">number of machines</text><text x="54" y="20" font-size="15" fill="#a9b7c6">gain</text></svg>
```

Gunther also shows that the formula is the bound of a well-known queue: $p$ machines that stop at the same time and wait for a single repairer, whose pace depends on how many are stopped [@gunther2008]. That gives the parameters a physical meaning. The strongest part of the paper, that this form would be enough for **all** practical cases, is the author's claim. The next part shows a drop more abrupt than this smooth curve.

DeWitt and Gray reach the same warning with a smaller sum. If each new processor makes all the others 1% slower, the highest gain is 37, and a system of a thousand processors yields 4% of a single one [@dewitt1992, p. 5]. You can redo it: the gain is $p \times 0.99^{p-1}$, which reaches 36.97 near $p = 100$ and falls to 0.04 at $p = 1{,}000$.

## Neither only up nor only out

Hill and Marty asked a similar question about a chip. With a budget of $n$ units of area, is it better to have many small cores or a few big ones? They assume that a core made with $r$ units yields $\sqrt r$: four times the cost, twice the speed. With a parallel fraction $f$:

$$ S(r) = \left( \frac{1-f}{\sqrt r} + \frac{f\, r}{\sqrt r\; n} \right)^{-1} $$

I redid the sum for $n = 256$. The middle column is the best choice:

| Parallel part | Only small ones ($r = 1$) | Best size | One giant ($r = 256$) |
|---|---|---|---|
| 50% | 2.0 | 16.0, with $r = 256$ | 16.0 |
| 90% | 9.7 | 26.7, with $r \approx 28$ | 16.0 |
| 97.5% | 34.7 | 51.2, with $r \approx 7$ | 16.0 |
| 99.9% | 204.0 | 204.0, with $r = 1$ | 16.0 |

The model is about chips, and the square root is an assumption of theirs. Using it for servers is an analogy made by this lesson. Even so, the shape of the result transfers: **between the extremes there is usually a medium-sized machine that beats both**. Where it sits depends on how much of the work can be split. The question "up or out?" becomes "what size, and how many?".

## Finding the parameters from measurements

Both parameters come out of a regression. Rearranging, $\frac{p}{C(p)} - 1 = \sigma(p-1) + \kappa\,p(p-1)$, which is linear in $\sigma$ and $\kappa$. The program fits four invented measurements and repeats the fit with the last one 3% lower and 3% higher.

::: experimento The same system, with a 3% error in one measurement
```python rodar
from math import sqrt


def fit(measured):
    base = measured[1]
    a = b = c = u = v = 0.0
    for p, x in measured.items():
        if p == 1:
            continue
        y = p * base / x - 1
        f, g = p - 1, p * (p - 1)
        a, b, c = a + f * f, b + f * g, c + g * g
        u, v = u + f * y, v + g * y
    det = a * c - b * b
    return (u * c - v * b) / det, (a * v - b * u) / det


def predict(base, contention, conversation, p):
    return base * p / (1 + contention * (p - 1) + conversation * p * (p - 1))


for last in (5470, 5300, 5640):
    measured = {1: 1000, 2: 1905, 4: 3413, 8: last}
    contention, conversation = fit(measured)
    peak = sqrt((1 - contention) / conversation)
    p32 = predict(1000, contention, conversation, 32)
    print(
        f"with 8 = {last}: contention {contention:.3f}, conversation {conversation:.4f}, peak at {peak:.0f} machines, 32 machines give {p32:.0f}"
    )
```
Measurements in requests per second, with 1, 2, 4 and 8 machines. The numbers are invented for the lesson.
:::

**A 3% error in a load test** catches nobody's eye. Here it moves the peak from 16 to 34 machines, and the prediction for 32 machines from 5,227 to 9,213. The curve fits what was measured well and says almost nothing about what lies far away. Use the fit to say that contention or conversation **exists**, and to choose the next test. Don't use it to buy 32 machines on the strength of measurements with 8.

# quebre
## The collapse can be sudden, and the cause can be tiny

Gunther's curve comes down calmly. In 2012 Boyd-Wickizer and colleagues showed drops that don't. On a 48-core server running Linux, a program did well with 25 cores and collapsed with 30. The cause was a type of lock in which, at each release, every waiting core rereads the same point in memory. The cost of passing the turn grows with the number waiting, which lengthens the queue, which raises the cost [@boyd2012, p. 1].

The most awkward figure is the size of the cause. In a mail server, the lock took 0.8% of the time of an operation [@boyd2012, p. 4]. With that fraction, Amdahl predicts a gain of 34.9 times on 48 cores. What was measured was collapse. The law didn't fail: it assumes that the serial part has a fixed duration, and there the duration grew with the queue. **Measuring the serial fraction with one user doesn't predict behaviour with forty.**

The cure was to swap the lock for one where each core waits at its own point in memory. The authors acknowledge the objection that a better lock only postpones the problem, and answer that postponing has value, because you can't remove every point of contention at once.

Two years earlier, the same group had analysed seven programs on 48 cores. Six met bottlenecks inside the operating system, and fixing one usually revealed another. In the end, each program's limit sat somewhere different: a shared directory, the network card, memory, a lock in the database itself [@boyd2010, p. 13]. There is no "typical bottleneck". There is the bottleneck of that workload, on that machine, in that month.

## Scaling well can be a sign of waste

The short part mentions the COST metric, by McSherry, Isard and Murray: how many cores a system needs to beat a good single-threaded program. The numbers explain why it caused discomfort.

| Task on a graph with 1.5 billion links | Cores | Time |
|---|---|---|
| Order of importance, Spark | 128 | 857 s |
| Order of importance, GraphLab | 128 | 249 s |
| Order of importance, one thread | 1 | 300 s |
| Connected groups, GraphLab | 128 | 242 s |
| Connected groups, one thread, same method | 1 | 153 s |
| Connected groups, one thread, better method | 1 | 15 s |

The times are those published for the distributed systems and those the authors measured on a 2014 laptop [@mcsherry2015, p. 2 to 4]. The last row matters most. The method in the other rows splits well **because** it does too much work. The better method hardly splits, and wins by ten times or more.

The paper opens with a trick worth keeping. The authors remove some waste from a system. It becomes faster in every set-up, and the scaling chart gets **worse**, because the waste was the part that split well. A chart of gains without the absolute time beside it, therefore, doesn't tell you whether the system is good.

The criticism has a limit, and the authors write it down themselves. The comparison isn't always fair, and a distributed system may offer availability, security and integration that a lone program doesn't [@mcsherry2015, p. 5]. There is also data that doesn't fit on one machine. The metric doesn't say "don't distribute". It says "show the comparison".

## The studies that compare the two forms don't agree

::: debate One big machine or several ordinary ones?
**Appuswamy and colleagues (2013)** compared, on 11 analytics jobs, a 32-core server with a group of 8 machines adding up to 32 cores. The server won in 9 and came within 11% in the other two. Against 16 machines, it won on performance per dollar in all of them [@appuswamy2013, p. 2].

**Michael and colleagues (2007)**, in an interactive search system, found the opposite: a better ratio of price to performance by scaling out. I know the result through the description by Appuswamy and colleagues, which points out the differences: another type of workload and other equipment [@appuswamy2013, p. 11].

**DeWitt and Gray (1992)** argued, for parallel databases, for machines that share nothing, because that minimises interference [@dewitt1992, p. 6].
:::

**What separates the results** is the workload and the period. The 2013 study only holds after some tuning: the original Hadoop did badly on a single machine, and the authors modified it. Their thesis rests on a fact about size. Among 174,000 jobs on a group of machines at Microsoft, the median read less than 14 GB [@appuswamy2013, p. 2]. The turning point appears in the paper itself. With 100 GB in one of the tests, the server started to run short of memory, and the 16 machines reached 88% of its performance per dollar [@appuswamy2013, p. 11].

Data from 2024 strengthens the question about size. In the Amazon Redshift fleet, the median query lasts about 100 ms, and the p99.9 is 2,030 times larger [@vanrenen2024, p. 3699]. Most queries fit in few resources, and a small tail demands a lot. In the same study, in half of the clusters, 80% of queries are exact repeats of earlier ones [@vanrenen2024, p. 3695]. Before discussing up or out, there is work that didn't need doing. It is the option chosen in the lesson's decision.

## State is what prevents the copy, and the interface decides how much

The lesson's faulty program keeps the session in one machine's memory. The fix takes the session to a common place. That solves correctness and creates a dependency: the common place joins the list of resources, with its own $m_i/D_i$.

Can we know **before programming** which operations will need to talk? Austin Clements's thesis, at MIT, answers with a rule. If two operations can swap order without anyone noticing through the interface, there is an implementation of them in which no core writes to data the other uses, and that type of implementation scales [@clements2014, p. 13]. Creating two files with different names in the same folder seems to require a queue, because there is only one folder. But the order can't be noticed, so there is a way to do it without a queue [@clements2014, p. 14].

The rule becomes a design tool. Compare two requirements for the payment receipt:

- "The number is sequential, with no gaps." Two payments can't swap order: whoever came first gets the smaller number. Everyone passes through a single point.
- "The number is unique." The order can't be noticed. Each machine can have its own range.

The difference lies in one word of the requirement, and no machine makes up for it. When a regulation demands a sequence, comply and treat the counter as a limited resource. When nobody can say why the sequence exists, ask. The rule was formalised for cores in one computer. Taking it to networked services is an extension made by this lesson, consistent with the idea but not proved in the thesis.

## Capacity that arrives late doesn't serve the peak

Scaling out automatically assumes that the new machine arrives in time. Suppose a capacity $\mu_1$, an arrival rate $\lambda > \mu_1$ and new machines after $L$ seconds, which take capacity to $\mu_2 > \lambda$. The queue grows to $(\lambda - \mu_1)L$ and then drains at the pace $\mu_2 - \lambda$. The total bad time is:

$$ L + \frac{(\lambda-\mu_1)\,L}{\mu_2 - \lambda} = L\,\frac{\mu_2 - \mu_1}{\mu_2 - \lambda} $$

::: experimento The same purchase, three delays
```python rodar
def queue_on_the_rise(delay, before=500, after=1000, arrivals=900):
    queue, worst, bad_seconds = 0, 0, 0
    for second in range(3600):
        capacity = before if second < delay else after
        queue = max(0, queue + arrivals - capacity)
        wait = queue / capacity
        worst = max(worst, wait)
        bad_seconds += wait > 1
    return worst, bad_seconds / 60


for delay in (30, 180, 600):
    worst, bad = queue_on_the_rise(delay)
    print(
        f"new machines in {delay:3} s: worst wait {worst:3.0f} s, wait above 1 s for {bad:4.1f} minutes"
    )
```
Arrivals jump to 900 requests a second at instant zero. The model assumes that nobody gives up or tries again.
:::

**With these numbers, each second of delay costs five** bad seconds, because the slack after the purchase is small. Doubling the slack helps as much as arriving sooner.

The real delay depends on details nobody puts in the architecture drawing. Katharine Paulo, in a master's dissertation at the Federal University of Sergipe, in Brazil, measured and modelled the creation of containers. With little bandwidth and no image stored on the machine, the size of the image weighed heavily. In the model, a 54 MB image could take 150 seconds to be ready with certainty, and about 5 seconds when it was already on the machine [@paulo2021, p. 51 and 52]. The study used a bandwidth of 5 MB/s, and your numbers will be different.

Paulo Moura, in a doctoral thesis at the University of São Paulo, deals with the other side of the problem. Rules such as "above 70% utilisation, add a machine" may need several cycles to catch up with a peak. He proposes measuring the system's scaling curve beforehand and using it to request the necessary quantity in one go. In his comparison, performance improved more than cost rose [@moura2017].

And remember the bottleneck. Autoscaling Banco Alameda's application, with the database at 500, buys machines throughout the peak without serving a single extra request. It also opens more connections to the database. **Every automatic rule needs a ceiling tied to the resource that limits.**

::: limite Validity of this lesson's sums
The models assume a stable load, similar requests and equal units. They don't describe background tasks, garbage collection, neighbours on the same physical machine or a change of profile after a release. Treat each number as a dated hypothesis, and measure again when the product changes.
:::

# agora
## Five exercises, from a plain ceiling to a qualifying question

::: exercicio Naming the bottleneck
A request uses 20 ms of processor, 2.5 ms of one disk and 0.4 MB of network. There are 8 cores, 1 disk and a network of 200 MB a second. (a) What is the bottleneck, and the highest throughput? (b) The team can double one resource. Which one, and how much does it gain? (c) What changes if a cache avoids 60% of disk accesses?
:::

::: solucao
(a) Processor: $8/0.020 = 400$ a second. Disk: $1/0.0025 = 400$. Network: $200/0.4 = 500$. There are two bottlenecks tied at 400.

(b) Doubling only one gains nothing, because the other stays at 400. It is a balanced system, and in one of those isolated improvements look useless in the test.

(c) The average demand on the disk falls to $0.4 \times 2.5 = 1$ ms, and its ceiling rises to 1,000. The bottleneck becomes the processor alone. Now doubling the cores takes us to 500, and the network is what limits. The cache didn't raise throughput on its own. It made the next purchase useful.
:::

::: exercicio Reading the curve from a table
A test measured gains of 1.90 with 2 machines, 3.41 with 4, 5.47 with 8 and 7.17 with 16. (a) For each point, work out the serial fraction Amdahl would require, $\sigma = \frac{p/C - 1}{p-1}$. (b) What does the trend say? (c) Would you buy 32?
:::

::: solucao
(a) With 2: 5.3%. With 4: 5.8%. With 8: 6.6%. With 16: 8.2%.

(b) If there were only a fixed serial part, the value would be constant. It **grows**, a sign of a cost that rises with the number of machines. Gunther's law explains it: there, the apparent fraction is $\sigma + \kappa p$. The points come from $\sigma = 5\%$ and $\kappa = 0.2\%$, with rounding.

(c) Not without another test. With these parameters, the peak sits at 22 machines, and 32 would yield 7.06, less than the current 16. The good decision is to measure with 24 and look for where the conversation comes from.

A note on method: with 2 and 4 machines, Amdahl's curve with 5% would give 1.90 and 3.48. The difference from the measured value at 4 is 2%, smaller than the usual error of a test. The conversation only shows once the room is already full.
:::

::: exercicio Availability of the two forms
Each machine is up 99.5% of the time, with independent failures. The load needs three small machines or one big one. Work out the availability with (a) one big, (b) three small, (c) four small. (d) All three options share a single database, with 99.9%. What changes?
:::

::: solucao
(a) 99.5%.

(b) All three have to be up: $0.995^3 = 98.51\%$. Worse than one.

(c) At least three of four: $0.995^4 + 4 \times 0.995^3 \times 0.005 = 99.985\%$.

(d) Multiply by 0.999: 99.40%, 98.41% and 99.885%. In option (c), the database now accounts for almost all the downtime. Independence is the weakest hypothesis: a faulty release brings down all four together, and no number of machines protects against that.
:::

::: exercicio Cost per request
A machine costs $c$ an hour and yields $X_1$ requests a second. With $p$ machines, throughput follows Gunther's law. (a) Write the cost per request relative to that of one machine. (b) Is there a number of machines that minimises it? (c) If a machine of throughput $kX_1$ costs $k^{a} c$, with $a > 1$, when is it cheaper than $p$ small ones with the same throughput?
:::

::: solucao
(a) The cost is $pc$ and the throughput is $X_1 C(p)$. The ratio is $p/C(p) = 1 + \sigma(p-1) + \kappa p(p-1)$.

(b) That expression only grows with $p$. The lowest cost per request always comes with **one** machine. Scaling out with coordination buys throughput and availability, and pays in efficiency. Whoever promises savings has to show where they come from: the price of the small machine, or switching off what is spare.

(c) Both deliver the same throughput if $C(p) = k$. The big one wins when $k^{a} < p$, that is, when $a < \ln p / \ln k$, with $k = C(p)$. With $\sigma = 5\%$, $\kappa = 0.2\%$ and $p = 8$, $k = 5.47$ and the limit is $a < \ln 8/\ln 5.47 = 1.22$. The decision depends on how price grows with size, which you read in the supplier's table, and on how much your system coordinates, which you can only measure.
:::

::: exercicio When the serial part depends on who is waiting
An operation takes time 1 outside a lock and $s$ inside it. Passing the lock on costs $h\,w$, where $w$ is the number of cores waiting. (a) With the lock always busy and $p$ cores in total, where $w \approx p - 1 - X$, with $X$ the throughput, write the throughput. (b) Show that, for large $p$, it falls like $1/p$. (c) Compare with Amdahl and with Gunther. (d) Where does the transition sit?
:::

::: solucao
(a) With the lock always busy, one operation leaves every $s + h w$. So $X = \frac{1}{s + h w}$. On average there are $X \cdot 1$ cores in the outside part, by Little's law, one inside the lock and the rest waiting: $w = p - 1 - X$.

(b) As $p$ grows, $X$ stays bounded, $w \approx p$, and $X \approx \frac{1}{s + hp}$, which falls like $\frac{1}{hp}$.

(c) Amdahl levels off at $1/s$. In Gunther, $C(p) \approx \frac{1}{\kappa p}$ for large $p$: the same form of decline, with $\kappa$ in place of $h$. The model shows **where** a quadratic term can come from: each unit pays for the presence of the others.

(d) The transition happens when the lock becomes always busy. Without waiting, its utilisation is close to $\frac{ps}{1+s}$, which reaches 1 at $p \approx (1+s)/s$. Before that, $w$ is almost zero and the cost $h$ is invisible. After it, $w$ grows and feeds the queue. That is why a test with few cores gives no warning. The model by Boyd-Wickizer and colleagues treats the case with a full Markov chain and reproduces the sudden onset of the drop [@boyd2012, p. 2].
:::

## A research plan that fits in three weeks

**Question.** What is your system's next bottleneck once the current one is solved?

**Data.** A test environment with the same version of the code, fictional data of a similar size and a load generator in which requests arrive without waiting for the previous response.

**Method.** Measure the demand on each resource per request at low load and work out the ceilings. Write down the predicted throughput and the name of the bottleneck **before** the test. Raise the load in steps until throughput stops growing. Then simulate an infinite resource: replace the database with a fixed response and repeat. The new ceiling is that of the second bottleneck. Do three runs per point, in random order.

**Threats.** The load generator may be the bottleneck. Fictional data usually fits in memory, and real data doesn't. The demand measured at low load changes when there is contention, as the "Break it" part showed.

**Deliverable.** A table with resource, demand, predicted ceiling and measured ceiling, and the list of the next two purchases or rewrites, with the gain expected from each.

# lembrar
## An order of decision that stands up to questions

The staircase in the short part has four steps. With what we have seen, each one gains an exit condition. The order is this lesson's reading.

| Step | Stay on it while | Move on when |
|---|---|---|
| Measure | Nobody can say what would happen with each resource infinite | The bottleneck has a name and a number |
| Reduce | There is repeated work, a poor method or an order nobody asked for | What is left is necessary work |
| Bigger machine | There is a size for sale at an acceptable price, and a replica for the failure | The next size doesn't cover the expected range of growth |
| Split | The load divides by a key with no dominant item | It is never the last: the split has to be measured too |

Two sentences help in a meeting. "What is the absolute time with one machine?" forces the comparison into the open. "What limits after that?" forces a look at the next step.

There is a reason other than throughput that can reverse the order. If losing a single machine isn't acceptable, you need two even at 5% utilisation. In that case the second one exists for availability, and the extra throughput is a side effect. Write that in the decision, so that nobody switches it off to save money.

## What is still being discussed

::: aberto Choosing number and size at the same time
Cloud services usually offer two knobs, one for the number of machines and another for their size. A 2025 manuscript proposes treating them together, on a plane, and moving along the diagonal as well. In their simulation, over 50 steps, the diagonal policy missed the target in 3, against 32 for the one that only adds machines and 21 for the one that only increases size. The authors say that the evaluation is analytical and that calibration with real databases is still to be done [@abdullah2025, p. 1].
**How to investigate.** Question: does the advantage survive the real cost of moving data? Method: repeat the policy on an open distributed database, with a recorded load. Threat: invented cost surfaces favour whoever was tuned on them. It would change the conclusion: the diagonal losing to the vertical when redistribution takes longer than a decision cycle.
:::

::: aberto Tests that look like the real load
Van Renen and colleagues show that the standard tests for analytical databases differ from real use in repetition, writes, variation over time and tail, and they published statistics from 400 instances to support better tests [@vanrenen2024, p. 3694].
**How to investigate.** Question: does the ranking of two architectures change when the test uses that distribution? Method: generate load with the published statistics and compare one big machine with a group. Threat: the statistics carry neither the text of the queries nor the data, and they come from a single supplier.
:::

::: aberto Predicting scale without measuring far out
The experiment in the "Lines" part showed how fragile the prediction is. Victor Oliveira's dissertation points out that models usually assume a fixed parallel fraction [@oliveira2019], and Paulo Moura's thesis shows practical value in measuring the curve of each system [@moura2017].
**How to investigate.** Question: how many points, and at which sizes, would be enough to predict the peak with an error below 20%? Method: measure a complete curve on a system you control, hide the high points and test each model. Data: three systems of different kinds. Threat: a collapse like the one caused by locks doesn't show at any low point, and no smooth model predicts it.
:::

## What would change this lesson

The recommendation to reduce, then scale up and only then split depends on three facts that change over time. The first is the size of the biggest machine for sale relative to your problem. The second is the price per unit at the large sizes. The third is the cost of running a split system, which falls when a managed service takes that part over.

In 1967 the argument favoured the single processor. In 1992 it favoured many machines with nothing shared. In 2013 and 2015 two studies showed that a good share of jobs fitted on one again. None of them was wrong for its workload and its period. Keep the method, which is to name the resource, work out the ceiling and measure. The answer has a use-by date.

