# ideia
## Splitting is two decisions, and only one of them can change often
The short part spoke of one rule. Look closely and there are two functions in a row. The first takes the key to a piece. The second takes the piece to a machine.

::: definicao Horizontal partitioning
Let $K$ be the set of keys, $P$ the set of pieces and $M_v$ the set of machines in version $v$ of the system. A partitioning is a pair of functions:

$$ p : K \to P \qquad\qquad d_v : P \to M_v $$

The owner of key $k$ in version $v$ is $d_v(p(k))$. The index $v$ appears only in the second function: $p$ stays fixed, and growing means replacing $d_v$ with $d_{v+1}$.
:::

The remainder rule, `point(account) % machines`, fuses the two functions into one. The number of machines takes part in the sum that defines the piece, so changing the fleet changes the very definition of a piece. That fusion is what costs so much, and not the `%` operator: this lesson's decision also uses a remainder, but by 256, a number that never changes.

The Dynamo team at Amazon reached the same conclusion through operations. In the first version, each machine drew random positions on a ring, and those positions settled both where the pieces began and who owned them. The authors name the tie between partitioning and placement as the root problem: machines could not be added without disturbing the partitioning. In a busy shopping season, bringing in one machine took almost a day, because the previous owner had to scan its disk to separate what was leaving [@decandia2007, section 6.2]. The final version cuts the space into equal, fixed pieces and hands the pieces out. A piece becomes a file that is transferred whole.

The same object goes by different names, and recognising it helps you read any manual:

| System | Name of the piece | How it is defined | Who keeps the second function |
|---|---|---|---|
| Bigtable | *tablet* | contiguous range of keys, in alphabetical order | three-level metadata table [@chang2006, section 5.1] |
| Spanner | *directory* | neighbouring keys with the same prefix | consensus groups; it is the unit that moves [@corbett2012, section 2.2] |
| Redis Cluster | *hash slot* | CRC16 of the key, remainder by 16,384 | every server, spread by gossip between them [@redis2026] |
| DynamoDB | partition | range of the partition key's hash | metadata service, consulted by the routers [@elhemali2022, section 3] |
| Slicer (Google) | *slice* | range of a 63-bit hash | central service, with a copy in the clients [@adya2016, section 2] |

## Three classic cuts, and the question each one answers well
DeWitt and Gray organised the subject in 1992, when explaining why parallel databases on independent machines had worked out. They separate three cuts: round robin, hash and range [@dewitt1992, section 2.3]. Each favours one kind of question.

| Cut | Question that becomes cheap | Question that becomes costly | Typical risk |
|---|---|---|---|
| Round robin | read everything in parallel | find an item by its value | no locality |
| Hash | find an item by its exact key | a range ("March to May") | neighbours scattered |
| Range | ranges and ordered scans | none in particular | imbalance when values cluster |

Their text brings a vocabulary this lesson uses to the end. Three threats stop twice the machines from giving twice the result: the cost of starting up, interference and **skew**. With skew, the work ends when the slowest part ends, and so the variation between parts matters more than their average [@dewitt1992, section 2].

::: definicao Imbalance
With load $L_m$ on machine $m$ and $N$ machines, the imbalance is the ratio between the fullest and the average:

$$ \beta = \frac{\max_m L_m}{\frac{1}{N}\sum_m L_m} $$

If each machine can take $C$ requests per second, the whole fleet can take $NC/\beta$. A $\beta$ of 2 throws away half the money.
:::

Almost twenty years later, Curino and colleagues changed the question. In systems of short transactions, spreading well solves nothing if every transaction touches two machines. Schism represents each row of the database as a point, links two points when a transaction uses both, and looks for the cut that crosses the fewest links while keeping the sides balanced [@curino2010, section 4]. For DeWitt and Gray, a good cut is one that balances. For Curino, it is one that separates as little as possible of what travels together. Both are right, under different loads: an analytical query wants many machines working on the same question, and a payment wants only one.

Ivens Porto's master's dissertation, at the Federal University of Uberlândia in Brazil, looks at it from the architecture side. It describes sharding as a pattern, with forces, structure and consequences, and tells **horizontal** splitting, where each part has the same tables with different rows, from **vertical** splitting, where each part looks after one function of the system [@porto2009, p. 61-63]. His recommendation is to try the vertical one first, as the more direct to conceive, and to split horizontally whatever proves to be a bottleneck [@porto2009, p. 69]. That is design advice, backed by a laboratory study, and not a field measurement.

## What "consistent" means in consistent hashing
The word misleads. Consistent hashing has nothing to do with the data consistency of the replica and CAP lessons. Karger and colleagues, in 1997, were thinking of web caches: each browser knew a slightly different set of servers, and with a remainder rule each would look for the same page in a different place. The function is consistent in the sense that **different views of the fleet nearly always agree** [@karger1997, section 4].

The paper defines four properties. In words:

- **Balance**: in a fixed view, each machine receives a similar fraction of the keys.
- **Monotonicity**: when a machine joins, a key may go from an old one to the new one, and never from one old one to another.
- **Spread**: across many different views, the same key is assigned to few machines.
- **Load**: across many views, the same machine receives few distinct keys.

Lamping and Veach, at Google, made an observation in 2014 that saves a lot of confusion. The last two only matter when clients disagree about the fleet. In a database, the fleet is controlled information, and the death of a server does not erase its piece, which lives on in the replicas. Two demands remain: balance and monotonicity [@lamping2014, p. 3]. This lesson's decision, 256 slices and a table, meets both with no ring at all.

The 1997 paper itself proves that the idea is larger than the ring. Every monotone function is equivalent to giving each key a preference list of all the machines and choosing the first one available, and every such list yields a monotone function [@karger1997, theorem 4.3]. The ring is an economical way of storing those lists.

## Neighbours that sharding is confused with
**Replication** copies the same data to survive failures and serve reads. Sharding puts different data in different places to fit more writes. Large systems do both: they split, and they replicate each piece. The replica and quorum lessons look after the second part.

**Table partitioning** inside one server separates, say, one file per month. It helps to delete the past and to read less, and it adds no machine. The manual for Citus, which shards PostgreSQL databases, treats the two as parts that combine: sharding across machines by entity and local partitioning by time [@citus2026].

**Network partition**, the P in CAP, is a communication failure. Only the name is shared.

# imagine
## What the cabinet shows and what it hides
The scene gets the main thing right: the old rule worked, and the cost only appeared on the day the fleet changed. It is also right about the scale of the move, a handful from each cabinet.

It misleads on three points. The office closes the room to rearrange the folders; a bank moves data while people are writing to it, and that is where the difficulty lives, as you will see below. Folders weigh about the same; accounts do not, and a single account can outweigh a whole cabinet. And anyone looking for a folder can see the new cabinet in the room. A program that kept the old list in memory goes on opening the wrong cabinet until someone tells it.

# preveja
## When the remainder rule moves almost everything, and when it moves the minimum
The most common wrong prediction is 200, because it seems fair that only the new machine's share should move. The exact sum fits in a few lines.

::: teorema Cost of change under the remainder rule
If the key's point is uniform and the fleet goes from $N$ to $M$ machines, the fraction of keys that change place under the remainder rule is

$$ 1 - \frac{\min(N, M)}{\mathrm{lcm}(N, M)} $$
:::

::: demonstracao
Let $L = \mathrm{lcm}(N, M)$, the least common multiple. The pair of remainders $(x \bmod N,\; x \bmod M)$ repeats every $L$ numbers, so we look at $x$ from $0$ to $L - 1$, all equally likely. The key stays when both remainders are the same value $s$. That $s$ is smaller than $N$ and smaller than $M$. If $x$ leaves remainder $s$ by $N$ and by $M$, then $x - s$ is a multiple of both, hence a multiple of $L$; since $x$ lies between $0$ and $L-1$, only $x = s$ is left. So there is exactly one $x$ for each $s$ from $0$ to $\min(N, M) - 1$. That makes $\min(N, M)$ cases out of $L$ that stay, and the others move.
:::

From 4 to 5, the lcm is 20 and 4 in 20 stay: 80% move, against the 791 in 1,000 the program measured. The table shows what the formula says for other kinds of growth:

| From | To | Remainder moves | Least possible |
|---|---|---|---|
| 4 | 5 | 80% | 20% |
| 4 | 6 | 66.7% | 33.3% |
| 10 | 12 | 83.3% | 16.7% |
| 100 | 101 | 99% | 1% |
| 4 | 8 | 50% | 50% |

The last row surprises anyone who has memorised "remainder is bad". When the fleet **doubles**, or grows by a whole multiple, the remainder rule moves exactly the minimum: each old machine splits in two and half of it leaves. That is why so many teams go "from 4 to 8" and not "from 4 to 5". The price of that way out is buying capacity in steps that double.

Silva, in a master's dissertation at the Federal University of Minas Gerais, measured the difference by simulation, with 15,000 keys and networks of 10 to 100 nodes. The traditional functions spread the keys more evenly than consistent hashing with one point per node. When a node arrived, though, the remainder rule moved close to everything, and consistent hashing far less [@silva2006, p. 22-24]. The two results together are the trade in miniature: evenness at rest against stability under change.

## The mistake specialists made: spread keys are not spread load
A second prediction fails more often in production: "if the hash spreads the keys, the load spreads too". It confuses the number of keys with the number of requests.

The best-documented case is DynamoDB. The first version divided the purchased throughput into equal parts among the partitions. A table with 6,000 write units and 8 partitions gave 750 to each. The 2022 paper says the rule rested on two assumptions, uniform access to keys and the idea that splitting a piece by size also splits its use in half, and that real loads contradicted both [@elhemali2022, section 4]. Customers were refused while the table was far from its total limit. Many reacted by buying more than they needed. Worse: a hot partition that was split because it had grown ended up with less throughput available for the same hot spot.

The original Dynamo had already put the assumption in writing: the design counted on there being enough popular keys for chance to spread them. Measurement in production showed the limit of that. With a 15% tolerance around the average, about 10% of the machines were out of balance at busy times, and about 20% at quiet times, when fewer popular keys were active [@decandia2007, section 6.2].

## How far 216 could vary
The lesson's ring moved 216 accounts, and not 200. It is worth predicting whether that is bad luck or a defect. Two sources of chance add up: the size of the share that fell to the new machine and the draw of accounts within it. The next part derives the first. With 5 machines and 100 points each, the new one's share has mean 0.2 and a standard deviation of 0.0179, that is, 17.9 accounts in a thousand. Drawing a thousand accounts adds $\sqrt{1000 \times 0.2 \times 0.8} \approx 12.6$. Added as squares, they give a standard deviation of about 22 accounts. The 216 is less than one deviation from the mean: an ordinary result. With another hash function, 180 or 235 would be ordinary too.

# rodar
## No rule moves less than the new machine's share
Before comparing rules, it helps to know the floor.

::: teorema Floor on movement
If data is split equally over $N$ machines and must end up split equally over $M > N$, at least the fraction $(M - N)/M$ of the data has to change place.
:::

::: demonstracao
At the end, the $M - N$ new machines together hold $(M - N)/M$ of the data. At the start they held nothing. Everything in them came from somewhere else.
:::

The argument is short and has a large consequence: whoever promises to grow "without moving data" has given up balance, or has separated storage from processing. The second way out exists. Albatross, by Das and colleagues, assumes data in shared storage and moves only the cache and the state of active transactions between servers, with an unavailability window as low as 300 milliseconds in the authors' tests [@das2011, p. 494]. The theorem's floor holds for systems in which each machine owns its own disk.

## Why the ring needs so many points
The comment on line 8 says that with a single point the pieces would be uneven. You can work out by how much.

::: teorema Unevenness on the ring
With $N$ machines and $V$ random points for each, the fraction of the ring that falls to one machine has mean $1/N$ and coefficient of variation (standard deviation divided by the mean)

$$ c = \sqrt{\frac{N - 1}{NV + 1}} \approx \frac{1}{\sqrt{V}} $$
:::

::: demonstracao
There are $n = NV$ uniform points on a ring of length 1. They cut it into $n$ arcs $S_1, \dots, S_n$ that add up to 1. It is a classic result that these arcs follow the Dirichlet distribution with all parameters equal to 1, which gives

$$ E[S_i^2] = \frac{2}{n(n+1)} \qquad E[S_i S_j] = \frac{1}{n(n+1)} \quad (i \neq j) $$

The machine gets the sum $T$ of $V$ arcs, with mean $V/n = 1/N$. So $E[T^2]$ has $V$ terms of the first kind and $V(V-1)$ of the second:

$$ \mathrm{Var}(T) = \frac{2V + V(V-1)}{n(n+1)} - \frac{V^2}{n^2} = \frac{V(n - V)}{n^2(n+1)} $$

Divide by the mean squared, $V^2/n^2$, and $\frac{n - V}{V(n+1)}$ is left. With $n = NV$, that is $\frac{N-1}{NV+1}$. The root gives $c$.
:::

The formula agrees with a published number. Lamping and Veach report that Karger's experiments used a thousand points per machine and reached a standard deviation of 3.2% [@lamping2014, p. 2]; $1/\sqrt{1000}$ is 3.16%. The program below checks the sum over repeated draws, with 4 machines:

```python rodar
from bisect import bisect
from hashlib import sha256
from math import sqrt


def point(text):
    return int.from_bytes(sha256(text.encode()).digest()[:8]) / 2**64


def ring_shares(machines, points, trial):
    ring = sorted((point(f"{trial}/{m}-{v}"), m) for m in range(machines) for v in range(points))
    share, previous = [0.0] * machines, ring[-1][0] - 1
    for place, m in ring:
        share[m] += place - previous
        previous = place
    return share


def measure():
    print("points  predicted  measured  fullest machine")
    for points in (1, 10, 100, 1000):
        shares = []
        for trial in range(200 if points < 1000 else 20):
            shares.append(ring_shares(4, points, trial))
        spread = sqrt(sum((p * 4 - 1) ** 2 for r in shares for p in r) / (4 * len(shares)))
        worst = sum(max(r) * 4 for r in shares) / len(shares)
        print(f"{points:>6}  {sqrt(3 / (4 * points + 1)):>9.3f}  {spread:>8.3f}  {worst:>6.2f}")


measure()
```

```svg alt="Bars with the load of the fullest machine relative to the average: 2.08 with 1 point, 1.35 with 10, 1.10 with 100 and 1.03 with 1,000" legenda="The fullest machine, relative to the average, over 4 machines. Each bar multiplies the points by ten; the gain shrinks at each step, because the error falls only with the root."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M60 200H385" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M60 120H385" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="384" y="112" font-size="15" fill="#34d399" text-anchor="end">average = 1</text><rect x="70" y="33.6" width="50" height="166.4" rx="4" fill="#fb8b8b"/><text x="95" y="27.6" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2.08</text><text x="95" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="150" y="92" width="50" height="108" rx="4" fill="#facc15"/><text x="175" y="192" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">1.35</text><text x="175" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">10</text><rect x="230" y="112" width="50" height="88" rx="4" fill="#6aaeff"/><text x="255" y="192" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">1.10</text><text x="255" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">100</text><rect x="310" y="117.6" width="50" height="82.4" rx="4" fill="#6aaeff"/><text x="335" y="192" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">1.03</text><text x="335" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">1,000</text><text x="222" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">points per machine on the ring</text></svg>
```

The last column is the one that hurts the budget. With one point per machine, the fullest receives on average twice its fair share. To halve the error you need four times the points, and each point takes up memory in every client.

The error also gets worse as the fleet grows, because the worst of many machines is worse than the worst of a few. With a single point, the expected maximum load grows in proportion to the logarithm of the number of machines [@mirrokni2018, section 1.1]. Sherman, in the MIT master's thesis that turned the 1997 theory into a working cache system, explains the copies by the same route: smaller and more numerous arcs add up to more similar totals [@sherman1999, p. 20-24].

## Fixed slices: the same move, with no draw
The lesson's decision replaces the ring with 256 slices and a table. The program grows from 4 to 8 machines, one at a time, always taking a slice from the machine that has the most:

```python rodar
from collections import Counter
from hashlib import sha256


def point(text):
    return int(sha256(text.encode()).hexdigest(), 16)


SLICES = 256
accounts = list(map("c{}".format, range(100_000)))


def move(table, machines):
    table, target = dict(table), SLICES // machines
    owners = Counter(table.values())
    new = machines - 1
    while owners[new] < target:
        full = max(range(new), key=lambda m: (owners[m], -m))
        slot = min(f for f, m in table.items() if m == full)
        table[slot] = new
        owners[full] -= 1
        owners[new] += 1
    return table


def measure():
    slice_of = {c: point(c) % SLICES for c in accounts}
    table = {f: f % 4 for f in range(SLICES)}
    for machines in (5, 6, 7, 8):
        after = move(table, machines)
        moved = sum(table[f] != after[f] for f in range(SLICES))
        changed = sum(table[f] != after[f] for f in slice_of.values())
        remainder = sum(point(c) % (machines - 1) != point(c) % machines for c in accounts)
        load = Counter(after[f] for f in slice_of.values())
        worst = max(load.values()) * machines / len(accounts)
        print(
            f"{machines - 1} to {machines}: {moved} slices, {changed / 1000:.1f}% of accounts, "
            f"remainder would move {remainder / 1000:.1f}%, fullest {worst:.3f}"
        )
        table = after


measure()
```

Three things show up. Movement stays glued to the floor. The difference that remains between machines, around 2%, comes from how accounts fall into slices and from rounding: 256 does not divide by 5. And the remainder rule, measured alongside, would move more than 80% at every step.

::: teorema Rounding of slices
With $F$ slices of equal weight on $N \le F$ machines, handed out as equally as possible, $\beta \le 1 + N/F$.
:::

::: demonstracao
The fullest machine has $\lceil F/N \rceil$ slices, which is less than $F/N + 1$. Divide by the average $F/N$, and the result is less than $1 + N/F$.
:::

From this comes a rule for choosing with two sides. To keep rounding imbalance below $\varepsilon$ in the largest fleet you foresee, use $F \ge N_{\max}/\varepsilon$. For one slice to fit in a copy window $J$ at a speed $w$, with $D$ of data, use $F \ge D/(wJ)$. The larger of the two wins. An example with invented numbers: 40 machines on the horizon and 5% of slack ask for 800 slices; 20 TB copied at 50 MB/s in 10-minute windows ask for $20 \times 10^{12} / (50 \times 10^6 \times 600) \approx 667$. The next power of two is 1,024.

There is a limit on the other side as well. Each slice costs metadata, open files, maintenance tasks and, in replicated systems, combinations of machines that the part on failures discusses. Redis Cluster fixed 16,384 slots and suggests at most about a thousand nodes [@redis2026], a ratio of 16 to 1, with rounding of up to 6%. Slicer keeps between 50 and 150 pieces per task and warns that the numbers came from watching applications, with no rigorous study of sensitivity [@adya2016, section 4.4.1].

Choosing a number with many divisors helps in small fleets. Porto shows the case of 10 pieces on 3 computers, where one gets 4 and the others 3, that is, 33% more. With 12 pieces, 2, 3, 4 and 6 computers come out exact [@porto2009, p. 69-70].

## How long it takes, and why capacity arrives late
Buying the machine gives you no capacity. Capacity appears as the data arrives. Rebecca Taft, in her MIT doctorate, modelled that delay to decide in advance when to grow [@taft2017, p. 87-93]. Let $D$ be the time to copy the whole database with a single stream. Between $B$ and $A$ machines, with $A > B$ and one stream per machine, the number of parallel copies is limited by the smaller side, and the time for the move is

$$ T(B, A) = \frac{D}{\min(B,\, A - B)} \left(1 - \frac{B}{A}\right) $$

When a share $f$ of the move has already happened, the old machines are still the fullest, and the whole fleet is worth as much as

$$ \mathrm{ef}(f) = \frac{1}{\frac{1}{B} - f\left(\frac{1}{B} - \frac{1}{A}\right)} $$

balanced machines. With 4 TB at 50 MB/s, $D$ is 22.2 hours. The sums, done by this lesson with the thesis's formulas:

| Move | Parallel copies | Data that moves | Time | Worth halfway |
|---|---|---|---|---|
| 4 to 5 | 1 | 20% | 4.4 h | 4.44 machines |
| 4 to 6 | 2 | 33.3% | 3.7 h | 4.80 machines |
| 4 to 8 | 4 | 50% | 2.8 h | 5.33 machines |

```svg alt="Two curves of useful capacity during the copy: from 4 to 5 it rises almost in a straight line; from 4 to 8 it stands at 5.3 halfway and only reaches 8 at the end" legenda="How many balanced machines the fleet is worth while it copies. The dashed lines are the machines already running. The gap between the dashed line and the curve is what you pay for and do not use yet."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M60 20V215H375" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><text x="50" y="201" font-size="15" fill="#a9b7c6" text-anchor="end">4</text><text x="50" y="163" font-size="15" fill="#a9b7c6" text-anchor="end">5</text><text x="50" y="125" font-size="15" fill="#a9b7c6" text-anchor="end">6</text><text x="50" y="87" font-size="15" fill="#a9b7c6" text-anchor="end">7</text><text x="50" y="49" font-size="15" fill="#a9b7c6" text-anchor="end">8</text><path d="M60 44H360" fill="none" stroke="#facc15" stroke-width="1.5" stroke-dasharray="5 5"/><path d="M60 158H360" fill="none" stroke="#6aaeff" stroke-width="1.5" stroke-dasharray="5 5"/><path d="M60 196.0 L75 192.1 L90 188.0 L105 183.7 L120 179.1 L135 174.3 L150 169.2 L165 163.8 L180 158.0 L195 151.9 L210 145.3 L225 138.3 L240 130.9 L255 122.8 L270 114.2 L285 104.8 L300 94.7 L315 83.7 L330 71.6 L345 58.5 L360 44.0" fill="none" stroke="#facc15" stroke-width="3"/><path d="M60 196.0 L75 194.5 L90 192.9 L105 191.3 L120 189.7 L135 188.0 L150 186.3 L165 184.6 L180 182.8 L195 181.0 L210 179.1 L225 177.2 L240 175.3 L255 173.3 L270 171.3 L285 169.2 L300 167.0 L315 164.9 L330 162.6 L345 160.3 L360 158.0" fill="none" stroke="#6aaeff" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="-0s" repeatCount="indefinite" path="M60 196.0 L75 192.1 L90 188.0 L105 183.7 L120 179.1 L135 174.3 L150 169.2 L165 163.8 L180 158.0 L195 151.9 L210 145.3 L225 138.3 L240 130.9 L255 122.8 L270 114.2 L285 104.8 L300 94.7 L315 83.7 L330 71.6 L345 58.5 L360 44.0"/></circle><text x="72" y="64" font-size="15" fill="#facc15" text-anchor="start">8 running and paid for</text><text x="72" y="151" font-size="15" fill="#6aaeff" text-anchor="start">5 running</text><text x="60" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="210" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><text x="360" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="215" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">share of the move already copied</text></svg>
```

Doubling the fleet finishes sooner than adding one machine, although it moves more data, because more pairs copy at the same time. And halfway through, the fleet of 8 is worth only 5.3. Whoever waits for the 90% alarm before starting goes through the worst phase with a full system, and pays for the copy on top. The thesis reports exactly that in the system that reacted to load: performance got worse during the move, because the move only began under pressure [@taft2017, p. 27].

The model has a condition written by its author: it holds for uniform load across keys, and adapting it to very hot keys was left as future work [@taft2017, p. 93]. The data that tested it came from a Brazilian retailer, B2W. There, the keys of shopping baskets are random and the hash masks the rest: over 30 partitions and 24 hours, the most accessed one was 10.15% above average [@taft2017, p. 103]. A bank with the accounts of giant retailers does not inherit that number.

# linhas
## What `bisect` does and what it costs to search the ring
Line 11 searches a sorted list. With $NV$ points, binary search needs about $\log_2(NV)$ comparisons: 500 points ask for 9. Karger and colleagues show how to reach constant average time by cutting the ring into equal intervals with a small search inside each [@karger1997, section 4.3]. In practice, the cost that weighs is memory, because the list lives in every client and has to be the same in all of them.

That memory motivated a family of algorithms. All of them guarantee monotonicity; they differ in what they charge for it.

| Rule | Memory | Time per lookup | Can any machine leave? | Worst over average, with many keys |
|---|---|---|---|---|
| Ring with $V$ points | $NV$ | $\log(NV)$ | yes | falls with $1/\sqrt{V}$ |
| Highest weight (*rendezvous*) | $N$ | $N$ | yes | close to 1 |
| Jump | none | $\log N$ | only the last | close to 1 |
| Multi-probe | $N$ | $1 + 1/\varepsilon$ probes | yes | $1 + \varepsilon$ |
| Slices and a table | $F$ | constant | yes, and as you choose | up to $1 + N/F$ |

The rows for ring, highest weight and jump sum up the comparison by Appleton and O'Reilly, who propose the fourth: keep one point per machine and draw several points per *key*, taking the closest. With 21 probes, the worst machine is about 5% above average [@appleton2015, p. 2-5]. The last row is this lesson's own sum.

Two of those rules fit in a few lines. The **highest weight** rule works out a number for each pair of key and machine, and keeps the machine with the highest number. The **jump** rule simulates the growth of the fleet, from 1 onwards, and works out directly at which sizes the key would change place; the multiplier comes from the paper [@lamping2014, p. 2-5].

```python rodar
from collections import Counter
from hashlib import sha256


def number(text):
    return int.from_bytes(sha256(text.encode()).digest()[:8])


def preference(key, machines):
    return max(machines, key=lambda m: number(f"{m}|{key}"))


def jump(key, count):
    k, current, next_one = number(key), -1, 0
    while next_one < count:
        current = next_one
        k = (k * 2862933555777941757 + 1) % 2**64
        next_one = int((current + 1) * (2**31 / ((k >> 33) + 1)))
    return current


def measure():
    accounts = [f"c{i}" for i in range(20_000)]
    rules = {"preference": lambda c, n: preference(c, range(n)), "jump": jump}
    for name, rule in rules.items():
        before = {c: rule(c, 4) for c in accounts}
        after = {c: rule(c, 5) for c in accounts}
        moved = [c for c in accounts if before[c] != after[c]]
        between_old = sum(after[c] != 4 for c in moved)
        worst = max(Counter(after.values()).values()) * 5 / len(accounts)
        print(
            f"{name}: {len(moved) / len(accounts):.1%} move, {between_old} between old ones, fullest {worst:.3f}"
        )

    fallen = [c for c in accounts if preference(c, range(4)) == 1]
    new_homes = Counter(preference(c, [0, 2, 3]) for c in fallen)
    print("without machine 1, its keys go to", dict(sorted(new_homes.items())))


measure()
```

The result "0 between old ones" is monotonicity observed. The last line shows a virtue of the highest weight rule: when a machine goes down, its keys are shared out among all the others. On a ring with one point per machine, they would all go to the neighbour.

Jump does not know how to lose a machine from the middle, only the last one. Coluzzi and colleagues consider this impractical in production and propose MementoHash, which adds to jump a memory of only the machines that have gone down [@coluzzi2024, section 2]. Lamping and Veach had already answered from another side: in a database, the machine that dies is replaced by a replica with the same number, and only capacity changes alter the count [@lamping2014, p. 3]. The two groups describe different systems. If losing a node redistributes keys, as in a cache, Coluzzi's criticism holds. If losing a node promotes a replica, Lamping's point holds.

## A lid on each machine
None of the rules above promises a ceiling. Mirrokni, Thorup and Zadimoghaddam add one: each machine accepts at most $\lceil c \cdot m/n \rceil$ keys, for $m$ keys, $n$ machines and a $c > 1$ chosen by the operator. A key that finds its machine full goes on round the ring to the next one with room.

The result that makes the idea useful is about movement. With $c = 1 + \varepsilon$ and $\varepsilon \le 1$, each arrival or departure displaces on average at most a multiple of $1/\varepsilon^2$ of the least possible, and for large $c$ the excess fades away [@mirrokni2018, theorems 2 and 3]. The parameter becomes a dial with two sides: a tighter lid balances better and moves more. The authors report that a video company adopted $c = 1.25$ [@mirrokni2018, section 1].

The lid counts keys, and not requests. For requests, the same idea needs to know each machine's load at that moment, and it only works when any machine can serve the key. A cache can. The owner of an account's balance cannot divert the debit to its neighbour.

## Moving a slice while people write to it
The table settles *which* slice goes where. The *how* is still missing. During the copy, clients go on writing, and the routers do not receive the new table at the same instant. The program simulates 100 writes to a slice that is moving, with two routers, the second one late:

```python rodar
def move(protocol):
    old, new, log = {}, {}, []
    owner, old_accepts = {"router 1": "old", "router 2": "old"}, True
    copied, accepted = 0, {}
    for step in range(100):
        if step == 20:
            new.update(old)
            copied = len(log)
        if step == 40 and protocol != "copy and switch":
            new.update(log[copied:])
            copied = len(log)
        if step == 50:
            if protocol == "copy, log and fence":
                old_accepts = False
                new.update(log[copied:])
            owner["router 1"] = "new"
        if step == 60:
            owner["router 2"] = "new"
        router = f"router {step % 2 + 1}"
        if owner[router] == "old" and not old_accepts:
            owner[router] = "new"
        if owner[router] == "old":
            old[step] = step
            log.append((step, step))
        else:
            new[step] = step
        accepted[step] = step
    return len(accepted), len(accepted.keys() - new.keys())


for protocol in ("copy and switch", "copy and log", "copy, log and fence"):
    accepted, lost = move(protocol)
    print(f"{protocol}: {accepted} writes accepted, {lost} vanished")
```

The first protocol copies and switches. It loses the 30 writes made between the copy and the switch, plus 5 from the late router. The second follows the log of changes and stops following too soon: it loses 10 from the gap and the same 5. The third loses nothing, and the difference lies in a **fence**: the old owner stops accepting writes before the new one starts.

```svg alt="Timeline with two lanes. The old machine accepts writes up to the fence and then refuses. The new one receives the copy, then the log, and only accepts writes after the switch. Between fence and switch there is a short pause" legenda="Read from left to right. Writes are accepted in only one lane at a time; the price is the short pause between fence and switch, while the end of the log is applied."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="12" y="64" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Old</text><text x="12" y="134" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">New</text><rect x="76" y="40" width="204" height="40" rx="6" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="178" y="65" font-size="15" fill="#e6edf3" text-anchor="middle">accepts writes</text><rect x="280" y="40" width="34" height="40" fill="#3a2020" stroke="#fb8b8b" stroke-width="2"/><rect x="314" y="40" width="76" height="40" rx="6" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="352" y="65" font-size="15" fill="#e6edf3" text-anchor="middle">refuses</text><rect x="110" y="110" width="84" height="40" rx="6" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="152" y="135" font-size="15" fill="#e6edf3" text-anchor="middle">copy</text><rect x="194" y="110" width="120" height="40" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="254" y="135" font-size="15" fill="#e6edf3" text-anchor="middle">log</text><rect x="314" y="110" width="76" height="40" rx="6" fill="#12332a" stroke="#34d399" stroke-width="2"/><text x="352" y="135" font-size="15" fill="#e6edf3" text-anchor="middle">accepts</text><path d="M280 24V166" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><path d="M314 24V166" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><text x="276" y="184" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">fence</text><text x="318" y="184" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">switch</text><text x="297" y="18" font-size="15" fill="#facc15" text-anchor="middle">short pause</text><path d="M76 206H390" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><text x="76" y="228" font-size="15" fill="#a9b7c6" text-anchor="start">start</text><text x="390" y="228" font-size="15" fill="#a9b7c6" text-anchor="end">time</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="-0s" repeatCount="indefinite" path="M76 206H390"/></circle></svg>
```

::: teorema Move with no loss
Suppose that every write accepted by the old owner enters its log in order; that the fence makes the old owner refuse everything from a point $x$ in the log onwards; that the new owner accepts writes only after applying the copy and the whole log up to $x$; and that the new owner applies each log item with a single effect. Then no accepted write is lost, and at no moment do both accept.
:::

::: demonstracao
Take an accepted write. If the old owner accepted it, it is in the log at a position up to $x$, because after $x$ the old owner refuses. The new owner applied the log up to $x$ before opening, so it contains the write. If the new owner accepted it, it is there. As for exclusivity: the new owner opens only after knowing $x$, and $x$ exists only once the old owner has closed.
:::

The proof shows where real systems break. Each assumption is a piece of engineering. The log is the database's write-ahead record. The fence has to hold even if the old owner is slow or cut off, and that is the subject of the distributed lock lesson, with the number that grows at each change. A single effect asks for writes that carry an identifier.

Four systems, four ways of paying for the pause:

- **Redis Cluster** moves key by key. While the slot is moving, the old owner answers for what it still has and returns a redirection valid only for that question (`ASK`) when the key has gone. Once the move is over, the redirection becomes permanent (`MOVED`) and the client updates its table. The documentation warns that huge keys are a problem, because the key is locked while it travels [@redis2026].
- **Spanner** copies in the background, with no transaction, and uses a transaction only for the small remainder and for switching the metadata [@corbett2012, section 2.2].
- **Vitess** copies, follows the log, offers a comparison of the data between source and target, switches traffic while holding queries for an instant, and lets you **switch back** as long as the operation has not been completed [@vitess2026].
- **Slicer**, in single-owner mode, takes offline only the slices that change. Without that care, the authors estimate that the whole application would stop for seconds at each change of table: the median time to recall the permissions was 2.6 seconds [@adya2016, section 4.5].

Squall, by Elmore and colleagues, takes the move inside the database: the paper's abstract reports reconfiguration with no downtime, with transactions that cross partitions and replicated data, and little effect on latency [@elmore2015].

## How to know the copy is equal
The proof assumes that the log was applied properly. In production, you check that before the switch. Sampling rows gives a sense of safety that the sums do not support. If a single row in $n$ is wrong, a sample of $a$ rows finds it with probability $a/n$. The program compares sampling with a digest of the whole slice:

```python rodar
from hashlib import sha256


def digest(rows):
    total = 0
    for key, value in rows:
        total += int.from_bytes(sha256(f"{key}|{value}".encode()).digest()[:16])
    return total % 2**128


def compare():
    old = [(f"c{i}", i * 7 % 1000) for i in range(50_000)]
    new = old[25_000:] + old[:25_000]
    print("same rows, another order:", digest(old) == digest(new))
    new[123] = (new[123][0], new[123][1] + 1)
    print("one row changed:", digest(old) == digest(new))
    for sample in (100, 1_000, 10_000):
        print(f"sample of {sample}: finds the row {sample / len(old):.1%} of the time")


compare()
```

The digest adds up a number derived from each row. Addition does not depend on order, so the two machines can scan in whatever order suits them and exchange only the total. A sample of 20% lets the defect through four times in five; the digest reports it every time, barring a coincidence among $2^{128}$ values. It defends against accidents, and not against someone who crafts rows to fool the sum.

There is a subtlety about time. Both ends have to be digested **at the same point in the log**, or a write in transit looks like an error. The natural moment is right after the fence, but then the scan would lengthen the pause. The way out is to digest smaller pieces during the copy, record the point in the log at which each digest was taken and repeat only those that differ. When there is a difference, the switch does not happen. Write that rule down before the day of the move, because on the day there will be pressure to go ahead.

## And if the first function has to change
Everything so far assumed that the sharding key stays the same. Changing the *key*, from branch to account, for instance, is another project. Every old piece contributes to every new piece, and no slice can be copied as a file.

The route is to build a second partitioning beside the first, fed by the log, check it, switch the reads, switch the writes and only then delete the old one. While the work lasts, you pay for storage twice and every write is done twice. MongoDB has offered the change as a product operation since version 5.0, along with a cheaper alternative that only **adds** fields at the end of the key, to break up values that have grown large [@mongodb2026]. The second option suggests some care in design: a key that starts with the right field can be refined later; one that starts with the wrong field has to be redone.

## Where the table lives, and what happens when it is stale
The table is small and is read on every request. Asking a central server for it each time would make it the bottleneck, a risk Porto had noted in 2009, with the advice to keep it in a cache [@porto2009, p. 62 and 67]. All the systems mentioned do so, and the consequence cannot be avoided: **someone will always have the old table**. In Slicer, 95% of new tables reached subscribers in under 1.7 seconds, and 99.9% in under 9 [@adya2016, section 5.1]. Nine seconds is an eternity for whoever is writing balances.

The usual solution has two parts. The client may be wrong, and the server may not accept the mistake: each request carries the table's version, and whoever is no longer the owner refuses and gives the new version. That way a stale table costs a round trip, and never a wrong piece of data. Bigtable has the client store the position of each piece and climb the metadata hierarchy when it finds that the position no longer holds [@chang2006, section 5.1].

There is a second separation worth copying. In Slicer, whoever works out the table stays off the path of requests. If that calculator stops, requests go on with the last table, and what is lost is the ability to rebalance [@adya2016, sections 4.3 and 5.2.2]. For Banco Alameda, that becomes a requirement you can test: switch the table service off for an hour and no payment may fail.

# quebre
## Dates, sequences and clocks: keys that travel together
The short example splits by day with the remainder rule. In databases that cut by range, the failure is the same with another mechanism: a key that only grows always falls into the last piece. The MongoDB manual lists three properties to examine in a candidate key, and warns that none of them guarantees a good distribution on its own [@mongodb2026]:

- **cardinality**: how many distinct values exist. It limits the number of possible pieces;
- **frequency**: how often each value repeats. A dominant value fills one piece;
- **monotonic growth**: whether new values are always larger than old ones.

Automatic splitting does not mend the third. DynamoDB splits a hot piece at the point that balances the accesses it has observed, and the paper is frank about when that does not help: a single item with heavy access and a range read in sequence. The system detects both cases and gives up splitting [@elhemali2022, section 4.4].

The Citus manual calls it the most common mistake, in time series, to use the timestamp itself as the distribution key. Hashing the timestamp solves writing and spoils reading, because the questions are about intervals [@citus2026]. The usual way out is a key in two parts: the entity decides the machine, and time gives the order inside it.

## The ceiling of a hot key
The lesson's challenge showed a shop with 40% of the payments. The general case is a one-line theorem with unpleasant consequences.

::: teorema Ceiling of the indivisible key
If the most requested key receives the fraction $q$ of the load and each key lives on a single machine, then $\beta \ge \max(1, Nq)$, and the fleet is never worth more than $1/q$ machines, however large $N$ is.
:::

::: demonstracao
The machine that owns that key carries at least $q$ of the total. The average is $1/N$ of the total. The ratio of the two is at least $Nq$, and no fullest machine is below the average. The yield is $N/\beta \le N/(Nq) = 1/q$.
:::

It has the same shape as Amdahl's law, with the hot key in the role of the part that cannot be divided. What is still missing is how large $q$ is in practice. A common model is Zipf's law: the key in position $i$ receives load proportional to $1/i^s$. With a million keys:

```python rodar
def h(s, keys):
    return sum(i**-s for i in range(1, keys + 1))


KEYS = 1_000_000
print("s     hottest key  ceiling of useful machines")
for s in (0.8, 1.0, 1.2, 1.5):
    top = 1 / h(s, KEYS)
    print(f"{s:<4}  {top:>11.1%}  {1 / top:>12.1f}")
```

With $s = 1.2$, the sixth machine no longer helps. And such values do occur: in 153 cache clusters at Twitter, most loads followed a Zipf law with an exponent above 1 [@yang2020, p. 197]. The E-Store paper cites the New York stock exchange, where 40% to 60% of the volume was concentrated in 40 of about 4,000 stocks [@taft2014, p. 245]. Caches and exchanges are not bank accounts, and this lesson knows of no public measurement equivalent for accounts. Measure your own.

The cure for an indivisible key is to stop treating it as indivisible. With a suffix, the write load is shared out, and reads start to query the pieces. The DynamoDB documentation describes the random variant and the calculated one, in which the suffix comes from an attribute of the item, so that a specific item can be found without reading every piece [@dynamodb2026].

There is a detail the lesson's challenge hides. If the pieces go to machines by hash, they collide. With 4 pieces on 4 machines, the chance of landing in 4 different places is $4!/4^4$, under 10%. The program repeats the challenge with 2,000 shop names, comparing a draw with taking turns:

```python rodar
from hashlib import sha256
from collections import Counter


def point(text):
    return int(sha256(text.encode()).hexdigest(), 16)


MACHINES, SHOP, OTHERS = 4, 400, 600


def measure():
    for pieces in (1, 2, 4, 8, 16, 64):
        drawn = []
        for shop in range(2000):
            load = Counter(point(f"shop{shop}-{p}") % MACHINES for p in range(pieces))
            drawn.append(max(load.values()) / pieces * SHOP + OTHERS / MACHINES)
        in_turn = -(-pieces // MACHINES) / pieces * SHOP + OTHERS / MACHINES
        print(
            f"{pieces:>2} pieces: drawn {sum(drawn) / len(drawn):.0f}, in turn {in_turn:.0f}, "
            f"reads query {min(pieces, MACHINES)}"
        )


measure()
```

The figure in the short part was a lucky draw: what you should expect from 4 drawn pieces is close to 364, and taking turns gives 250. **Place** the pieces of a hot key on purpose, an advantage of having a table. That is also the conclusion of E-Store, which works on two levels: a few hot keys are placed one by one, and the rest goes in large blocks. Under heavy skew, the authors measured up to 4 times more throughput than without rebalancing, on five machines and with laboratory loads [@taft2014, sections 1 and 6].

Two other cures change the problem. For **reads**, a small cache: Liu and colleagues cite the result that holding on the order of the $n \log n$ hottest items balances $n$ servers, whatever the distribution, provided the cache can take all that load [@liu2019, section 1]. For **counts and sums**, give each key two possible machines and pick the less full one at each message. Mitzenmacher's thesis shows why the second option changes the result so much: with $n$ balls in $n$ bins, the worst bin falls from the order of $\log n / \log\log n$ to $\log\log n$ [@mitzenmacher1996, abstract]. Nasir and colleagues took this to streams with repeated keys, with up to 60% more throughput in a real system; in exchange, each key's total sits in two places and has to be added up [@nasir2015, p. 1-2].

## The big customer fills the machine, and the small one doesn't complain
The theorem says that the hot key holds back the fleet. It leaves out who **lives with it**. The company, the people and the numbers in this scene are fictional.

A service looks after 640 firms that manage blocks of flats: bills, the front desk, booking the function room. The data is divided by firm, across eight machines. Cedro Grande has 900 buildings and 31% of the load. The hash put it together with 79 others, nearly all with three or four buildings. Those 79 add up to 8.5% of the load. Their machine carries 39.5% of the total, more than three times the average.

On the 5th of the month, Cedro issues its bills. In the building run by Celeste, who manages four blocks with her daughter, the front-desk screen takes 14 seconds to say whether the courier may go up. The porter gives up and writes it in a notebook.

### What reaches the meeting
Rogério looks after the Cedro account. Ivana coordinates support. Naldo maintains the databases. On the table is a chart of the quarter's tickets: Cedro, 41; the other 79 together, 6.

Rogério asks for priority for Cedro, and has grounds. It pays 22% of the revenue, which includes Naldo's team, and the contract he signed says "no limit on issuing". Naldo wants to touch one thing at a time. Ivana feels that something is missing from the chart and can't prove it.

What was missing sat in another spreadsheet, the one for cancellations:

| | Customers | Left in the quarter |
|---|---|---|
| Cedro's neighbours | 79 | 11 (14%) |
| Those living on the other machines | 560 | 22 (4%) |

If the neighbours left at the same rate as the rest, there would be three. Celeste didn't open a ticket that quarter. She asked for an export of her data.

### Complaining also belongs to those who feel heard
Albert Hirschman named the two reactions of people who receive a worse service: to **leave** or to **speak**. Joshua Gans, Avi Goldfarb and Mara Lederman went and counted the speaking. They put together two years of public messages to seven airlines in the United States and each day's flight delays. More delay brought more messages, above all at the airports where the airline was dominant [@gans2017, p. 3 of the manuscript]. And it replied more to those who were worth more to it: people from those places, or who mentioned the loyalty programme [@gans2017, p. 4 of the manuscript].

The authors' explanation is an unwritten agreement: those who expect to be attended to speak up, and those who don't go away. They mark the part about replies as more speculative, because they saw only the public ones [@gans2017, p. 4 of the manuscript]. These are passengers on a social network, and not firms with a contract. Notice the other side as well: speaking **went up** when the service got worse, so a ticket does carry information.

For Ivana's table, one question is left. Cedro has a person whose job is to open tickets, and has always had an answer. Celeste opened one, the year before, and it was closed for lack of a reply. The chart measures the problem together with each customer's hope.

### Three repairs and what each one hides
**Give Cedro a machine of its own.** It is the idea everyone brings, for £6,900 a month. It saves the neighbours. Cedro, though, would have 31% of the load on one of nine machines, 2.8 times the average, and would still be slow on the 5th.

**Put a limit on Cedro.** It is ready in a day, and protects everyone except Cedro: the bills would take 3 hours to go out, instead of 1h10. It goes against Rogério's word.

**Divide Cedro by building.** That gives 900 small keys in place of one enormous one, and the load spreads out. It costs five weeks of work. The consolidated report, which Cedro's management opens every morning, starts querying all eight machines, going from 3 to 11 seconds.

They chose the third, with the second as a bridge for the five weeks. Rogério rang Cedro **before** the limit went in: "On the 5th the bills will take three hours. I promised no limit, and today that slows you down and slows down whoever shares the machine with you. In five weeks, the limit goes. The morning report will get slower, and I want to agree that with you now." Cedro asked for a month's discount, and got it. Celeste received no phone call at all until Ivana asked who was going to ring her.

::: exercicio Speak for those who didn't open a ticket
A course platform divides its data by school. The largest network opened 30 tickets about slowness on exam day. The 50 small schools on the same machine opened two. The meeting will decide what to repair first. Write what you would say, in up to six sentences.
:::
::: solucao
One version: "The larger network is suffering, and its problem is real. Before we rank by the count, I want to remind us that it has a team for opening tickets, and the small schools don't. I measured response time per school: on exam day, those 50 wait 12 seconds, against 1 on the other machines. So the symptom is the same, and so is the cause. I propose dividing the larger network by campus, which solves both sides, and telling those 50 that we know. If only one thing fits this week, I'm asking for the temporary limit, and I'll help to explain it to the network."

**Marking, from 0 to 5.** Acknowledges the big customer's problem (1). Explains why the two counts can't be compared (1). Brings a measurement that doesn't depend on anyone complaining (2). Proposes something and says what it costs or who explains it (1). Turning the big customer into a villain loses a point: it pays for a service and gets the same delay.
:::

**One step up.** A principal adds to the dashboard the response time **per customer**, with the worst on top, and the list of who lives with whom. A director divides revenue by load. Cedro pays 22% and uses 31%; the 79 pay 9% and use 8.5%. The small ones were helping to pay for the slowness that drove them out. The price list, which charges per firm and not by use, had been approved by her.

## The question that does not bring the key
A query without the sharding key goes to every machine. Let $f$ be the fraction of such queries, and suppose each machine spends on one of them the same as it would on an ordinary query. Each machine receives $(1-f)/N$ of the normal load and the whole of the wide queries. Throughput, in units of one machine, is

$$ X(N) = \frac{N}{1 + f(N - 1)} \qquad \lim_{N \to \infty} X(N) = \frac{1}{f} $$

```svg alt="Three curves on a logarithmic scale: with no wide queries throughput grows with the machines; with 1% it stops near 100; with 10% it stops near 10" legenda="Each curve is a fraction of queries without the key. The scales multiply by ten at each mark. The curve that flattens shows machines you bought that yield nothing."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><path d="M60 15V210H385" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><text x="50" y="215" font-size="15" fill="#a9b7c6" text-anchor="end">1</text><text x="60" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="50" y="153" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><text x="165" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="50" y="91" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><text x="270" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">100</text><text x="50" y="29" font-size="15" fill="#a9b7c6" text-anchor="end">1,000</text><text x="375" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">1,000</text><path d="M60 210.0 L69 204.8 L78 199.7 L86 194.5 L95 189.3 L104 184.2 L112 179.0 L121 173.8 L130 168.7 L139 163.5 L148 158.3 L156 153.2 L165 148.0 L174 142.8 L182 137.7 L191 132.5 L200 127.3 L209 122.2 L218 117.0 L226 111.8 L235 106.7 L244 101.5 L252 96.3 L261 91.2 L270 86.0 L279 80.8 L288 75.7 L296 70.5 L305 65.3 L314 60.2 L322 55.0 L331 49.8 L340 44.7 L349 39.5 L358 34.3 L366 29.2 L375 24.0" fill="none" stroke="#34d399" stroke-width="3"/><path d="M60 210.0 L69 204.9 L78 199.8 L86 194.7 L95 189.6 L104 184.6 L112 179.6 L121 174.6 L130 169.6 L139 164.7 L148 159.9 L156 155.1 L165 150.3 L174 145.7 L182 141.1 L191 136.7 L200 132.4 L209 128.2 L218 124.2 L226 120.4 L235 116.7 L244 113.3 L252 110.2 L261 107.2 L270 104.5 L279 102.1 L288 99.9 L296 97.9 L305 96.2 L314 94.7 L322 93.3 L331 92.2 L340 91.2 L349 90.4 L358 89.7 L366 89.1 L375 88.5" fill="none" stroke="#facc15" stroke-width="3"/><path d="M60 210.0 L69 205.4 L78 200.9 L86 196.5 L95 192.3 L104 188.2 L112 184.3 L121 180.5 L130 177.0 L139 173.7 L148 170.7 L156 167.9 L165 165.3 L174 163.0 L182 160.9 L191 159.0 L200 157.4 L209 156.0 L218 154.7 L226 153.7 L235 152.8 L244 152.0 L252 151.3 L261 150.8 L270 150.3 L279 149.9 L288 149.6 L296 149.3 L305 149.1 L314 148.9 L322 148.8 L331 148.6 L340 148.5 L349 148.4 L358 148.4 L366 148.3 L375 148.2" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="-0s" repeatCount="indefinite" path="M60 210.0 L69 204.9 L78 199.8 L86 194.7 L95 189.6 L104 184.6 L112 179.6 L121 174.6 L130 169.6 L139 164.7 L148 159.9 L156 155.1 L165 150.3 L174 145.7 L182 141.1 L191 136.7 L200 132.4 L209 128.2 L218 124.2 L226 120.4 L235 116.7 L244 113.3 L252 110.2 L261 107.2 L270 104.5 L279 102.1 L288 99.9 L296 97.9 L305 96.2 L314 94.7 L322 93.3 L331 92.2 L340 91.2 L349 90.4 L358 89.7 L366 89.1 L375 88.5"/></circle><text x="215" y="66" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">none</text><text x="372" y="78" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">1%</text><text x="372" y="140" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">10%</text><text x="222" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">machines</text><text x="70" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">throughput, in useful machines</text></svg>
```

One per cent of wide queries limits the fleet to 100 useful machines, and with 100 machines it is worth 50. The model is pessimistic when the wide query becomes cheaper on each part, because it reads less data, and optimistic because it ignores the tail: the answer waits for the slowest part, the subject of the tail lesson.

A secondary index is the same problem under another name. If each machine indexes only what it holds, writing is cheap and a search through the index goes to all of them. If the index has its own sharding, the search goes to one, and each write starts to touch two machines. There is no free third option: you choose who pays, reads or writes.

## Transactions that cross parts: three teams, three verdicts
A transfer between accounts placed by hash on $N$ machines crosses parts with probability $1 - 1/N$: half of them with 2 machines, 94% with 16. How much does that cost?

::: debate How heavy is a distributed transaction
**Curino and colleagues** measured, in MySQL, on up to five servers, transactions that read two rows. Done on two machines instead of one, throughput fell to about half and latency doubled, from 3.5 to 6.7 milliseconds [@curino2010, section 3].

**Serafini and colleagues** cite a study in which throughput fell by half with only 10% of distributed transactions [@serafini2016, p. 445].

**Corbett and colleagues**, of Spanner, disagree with the practical conclusion. They would rather offer the transaction and let each application team deal with overuse, instead of forcing everyone to code around its absence. They measured two-phase commit with up to 50 participants with no significant worsening, at about 43 milliseconds on average [@corbett2012, sections 2.3 and 5.1].
:::

The numbers do not contradict one another. If a wide transaction costs $c$ times a local one, relative throughput with a fraction $f$ of them is $1/(1 + (c-1)f)$. Curino's experiment gives $c \approx 2$. To lose half with $f = 0.1$ you need $c = 11$. The difference lies in the architecture: databases that run one transaction at a time in each part stand **idle** waiting for the other end, while MySQL serves other clients. That explanation is this lesson's reading. Spanner pays in latency, tens of milliseconds, which does not bring throughput down if the transactions do not compete for the same rows.

The useful question for Banco Alameda, then, is not "are distributed transactions expensive?". It is "how many will we have, on which engine, and for how long do they hold the most contested account?". The saga and dual-write lessons deal with those who decide to avoid them.

## More pieces, more combinations that lose data
Small pieces spread over the whole fleet balance the load and speed up recovery, because many machines help to rebuild the one that went down. There is a hidden bill. With 3 copies per piece, data is lost when the three machines of *some* piece go down. The more pieces in different trios, the more fatal trios. Cidon and colleagues give a name to each of those sets, *copyset*, and work out that on 5,000 machines with random placement a power cut that kills 1% of them loses some data 99.99% of the time. With the permitted trios restricted, 0.15% [@cidon2013, p. 37-40]. At Banco Alameda's scale:

```python rodar
from itertools import combinations
from random import Random

MACHINES, SLICES, COPIES = 12, 256, 3


def measure():
    trios = list(combinations(range(MACHINES), COPIES))
    draw = Random(14)
    spread = [tuple(sorted(draw.sample(range(MACHINES), COPIES))) for _ in range(SLICES)]
    groups = [(g, g + 1, g + 2) for g in range(0, MACHINES, 3)]
    grouped = [groups[f % len(groups)] for f in range(SLICES)]

    for name, places in (("spread", spread), ("grouped", grouped)):
        losses = [sum(set(t) == set(l) for l in places) for t in trios]
        fatal = sum(p > 0 for p in losses)
        average = sum(losses) / len(trios)
        print(
            f"{name}: {fatal} of {len(trios)} fatal trios ({fatal / len(trios):.1%}), "
            f"average loss {average:.2f} slice, worst case {max(losses)}"
        )


measure()
```

```svg alt="On the left, trios of machines linked in a criss-cross; on the right, three closed groups of three" legenda="Each line links the three machines that hold the copies of a piece. The drawing shows 9 machines; the numbers come from the simulation with 12. On the right there are few lines, hence few fatal trios."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="100" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Spread</text><path d="M50 58 L100 108 L150 158" fill="none" stroke="#facc15" stroke-width="3"/><path d="M100 58 L150 58 L100 158" fill="none" stroke="#f472b6" stroke-width="3"/><path d="M50 108 L150 108 L50 158" fill="none" stroke="#34d399" stroke-width="3"/><path d="M50 58 L150 58 L150 108" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="50" cy="58" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="50" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><circle cx="100" cy="58" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="100" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><circle cx="150" cy="58" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="150" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><circle cx="50" cy="108" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="50" y="113" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><circle cx="100" cy="108" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="100" y="113" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><circle cx="150" cy="108" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="150" y="113" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><circle cx="50" cy="158" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="50" y="163" font-size="15" fill="#e6edf3" text-anchor="middle">7</text><circle cx="100" cy="158" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="100" y="163" font-size="15" fill="#e6edf3" text-anchor="middle">8</text><circle cx="150" cy="158" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="150" y="163" font-size="15" fill="#e6edf3" text-anchor="middle">9</text><text x="300" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Grouped</text><path d="M250 58 L300 58 L350 58" fill="none" stroke="#facc15" stroke-width="3"/><path d="M250 108 L300 108 L350 108" fill="none" stroke="#f472b6" stroke-width="3"/><path d="M250 158 L300 158 L350 158" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="250" cy="58" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="250" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><circle cx="300" cy="58" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><circle cx="350" cy="58" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="350" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><circle cx="250" cy="108" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="250" y="113" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><circle cx="300" cy="108" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="113" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><circle cx="350" cy="108" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="350" y="113" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><circle cx="250" cy="158" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="250" y="163" font-size="15" fill="#e6edf3" text-anchor="middle">7</text><circle cx="300" cy="158" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="163" font-size="15" fill="#e6edf3" text-anchor="middle">8</text><circle cx="350" cy="158" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="350" y="163" font-size="15" fill="#e6edf3" text-anchor="middle">9</text><text x="100" y="206" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">143 of 220 trios</text><text x="300" y="206" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">4 of 220 trios</text><text x="200" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">trios whose joint failure loses data</text></svg>
```

The average loss is identical. What changes is the shape of the risk: frequent and small, or rare and enormous. Grouping has a price too, because only two machines help to recover the third. The Cassandra documentation does the same sum for the points on its ring: more points per machine mean more neighbours and a greater chance of an outage. The old default of 256 was dropped in favour of a smaller number with calculated placement [@cassandra2026].

The same combinatorics can work in your favour. When the danger is a customer that brings down whoever serves it, giving each customer its own combination of servers limits the damage: with 8 servers in pairs there are 28 combinations, against 4 fixed groups [@aws2019]. Notice the difference in aim. For durable data, few combinations. To isolate customers in services that any server can provide, many.

## A case of two years
Google's advertising system kept its data in MySQL, sharded by hand by customer. The database held tens of terabytes. The Spanner paper says that the last resharding took more than two years of intense work, with dozens of teams, and that afterwards the team began to contain growth by putting data elsewhere, which broke transactions and queries [@corbett2012, section 5.4]. The figure is reported by the authors of the system that replaced it, so read it with due discount. Even so, it illustrates what this lesson argues: the bill for resharding is paid by whoever did not plan for it, and it grows with the number of programs that know how the data is split.

## Beware of the numbers in this literature
Three threats to validity come back in almost every paper.

**Laboratory loads.** Many results use YCSB, a load generator. Cao and colleagues compared that generator with real records from Facebook and saw large differences: real hot keys sit close to one another, and the generator scatters them, to the point of causing at least 500% more bytes read from disk than the real load [@cao2020, section 1]. A sharding method assessed only there may fail precisely on locality.

**Authors assess their own system.** Taft, Curino, Serafini, Adya and Elhemali measure what they built. Clay announces up to 15 times more throughput; the sensitivity table in the same paper shows 0.9 times, that is, no advantage, when there are no hot keys, a situation in which the authors say it should not be triggered [@serafini2016, p. 455-456]. The gain belongs to the right remedy for the right illness.

**The average hides the worst moment.** Dynamo looked better balanced at busy times and worse at quiet ones. Whoever measures a single hour concludes whatever that hour shows.

# agora
## Before the exercises: compare keys with your own data
The choice of key tends to be discussed from memory, in a meeting. It fits in one query. The table below is invented, with 100,000 payments over 25 days, 40 branches and a shop with 4% of the total. The query tests five candidate keys over 256 slices and 16 machines:

```sql rodar
create table payments as
select i as id,
       case when i % 25 = 0 then 'shop' else 'c' || (i * 7919 % 5000) end as account,
       'br' || (i * 31 % 40) as branch,
       case when i % 50 = 0 then 'refunded' else 'paid' end as status,
       date '2026-12-01' + cast(i // 4000 as integer) as day
from range(100000) t(i);

with candidates as (
  unpivot (select cast(id as varchar) as id, account, branch, status, cast(day as varchar) as day from payments)
  on id, account, branch, status, day into name key_name value val
),
weights as (
  select key_name, val, count(*) as n,
         cast('0x' || substr(md5(val), 1, 8) as ubigint) % 256 % 16 as machine
  from candidates group by all
),
loads as (select key_name, machine, sum(n) as load from weights group by all)
select key_name,
       (select count(*) from weights p where p.key_name = c.key_name) as distinct_values,
       (select round(100 * max(n) / 100000, 1) from weights p where p.key_name = c.key_name) as largest_pct,
       count(*) as machines_used,
       round(max(load) / (100000 / 16), 2) as worst_over_mean
from loads c group by key_name order by worst_over_mean, key_name;
```

Read the three middle columns as the three properties from the previous part. `status` has two values and uses two machines. `branch` and `day` have dozens of values and leave the worst machine with twice the average or more, because a few values do not fill 16 machines evenly. `account` suffers from the shop. `id` balances almost perfectly, and would be a poor choice: no question the bank asks starts with it, and a statement would query all 16.

The query cannot see two things, and both are decisive: which transactions touch more than one value of the key, and which questions arrive without it. For that you need the query log, which Schism uses as input [@curino2010, section 2].

## Exercises
::: exercicio Remainder in two kinds of growth
A system uses the remainder rule with 6 machines. The team hesitates between going to 9 and going to 12. What fraction moves in each case? How much of that is unavoidable?
:::
::: solucao
For 9, the lcm of 6 and 9 is 18, and 6 in 18 stay. 66.7% move, and the floor is $(9-6)/9 = 33.3\%$. For 12, the lcm is 12, 6 in 12 stay, 50% move and the floor is also 50%. The fleet of 12 moves less data in total than the fleet of 9, with no waste. If 12 machines are too expensive, the right argument is to change the rule, and not to accept the 66.7%.
:::

::: exercicio Size the slices and the move
There are 30 TB, a copy speed of 100 MB/s per pair of machines, a 15-minute window per slice, a fleet of at most 60 and a rounding slack of 5%. How many slices? With 12 machines today, compare going to 13, 18 and 24.
:::
::: solucao
```python rodar
DATA, SPEED, WINDOW = 30e12, 100e6, 15 * 60
LARGEST_FLEET, SLACK = 60, 0.05
print("slices from rounding:", round(LARGEST_FLEET / SLACK))
print("slices from the copy window:", round(DATA / (SPEED * WINDOW)))
whole = DATA / SPEED / 3600
for before, after in ((12, 13), (12, 18), (12, 24)):
    hours = whole / min(before, after - before) * (1 - before / after)
    halfway = 1 / (1 / before - 0.5 * (1 / before - 1 / after))
    print(f"{before} to {after}: {hours:.1f} h, worth {halfway:.1f} halfway")
```
Rounding rules: 1,200 slices or more. A fleet of 60 divides 1,200 exactly, and so do 12, 15, 20, 24, 30 and 40, which makes the number better than the nearest power of two. Adding a single machine is the slowest move, because only one pair copies at a time. The model assumes uniform load and ignores the network limit of the new machine.
:::

::: exercicio Two ceilings in the same system
The most requested account has 3% of the load. Queries without the key are 2% of the total. The fleet has 50 machines. Which of the two limits bites first? What would you mend first?
:::
::: solucao
The key's ceiling is $1/0.03 \approx 33$ useful machines. The wide queries' ceiling, with 50 machines, is $50/(1 + 0.02 \times 49) \approx 25$. The queries bite first. Cutting them to 0.2%, with a copy organised for that use, takes the second number to $50/(1 + 0.002 \times 49) \approx 45.5$, and then the hot key takes over, with 33. Splitting the account before dealing with the queries would change nothing you could see. The two ceilings are separate upper limits; together, the system yields less than the smaller of them.
:::

::: exercicio Find the hot keys without counting them all
Counting requests per key takes one counter per account. With only $k$ counters, do this: a key already counted adds 1; if there is room, a new key enters with 1; with no room, it takes the place of the smallest and carries on its count, adding 1. Prove that the error of each estimate is at most $m/k$ after $m$ requests, and that every key with more than $m/k$ requests is on the list.
:::
::: solucao
Each request adds exactly 1 to the total of the counters, so they sum to $m$. There are $k$ counters, hence the smallest never exceeds $m/k$. A key that enters inherits at most that smallest value, and all the excess in its estimate comes from there: the overestimate is at most $m/k$.

The second part remains. First, the estimate for a key on the list is never less than its true number. When it is evicted, its counter was the smallest; the smallest value on the list never decreases; and when the key returns, it inherits at least that value. So what it had already accumulated is covered. For the same reason, a key off the list has a true number of at most the current smallest value, which is at most $m/k$. A key with more than that cannot be off the list.

```python rodar
from collections import Counter
from random import Random


def hottest(stream, slots):
    counts = {}
    for key in stream:
        if key in counts or len(counts) < slots:
            counts[key] = counts.get(key, 0) + 1
        else:
            smallest = min(counts, key=lambda c: (counts[c], c))
            counts[key] = counts.pop(smallest) + 1
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))


def measure():
    keys = [f"c{i}" for i in range(20_000)]
    weights = [1 / (i + 1) for i in range(20_000)]
    stream = Random(14).choices(keys, weights, k=50_000)
    actual = Counter(stream)
    print("largest error allowed:", len(stream) // 100)
    for key, estimate in hottest(stream, 100)[:4]:
        print(key, "estimated", estimate, "actual", actual[key])


measure()
```
A hundred counters found the four hottest accounts among 20,000, with exact counts in this draw. The guarantee is much weaker than the result: an error of up to 500. Taft's thesis suggests algorithms of this family to make E-Store's monitor cheaper [@taft2017, p. 120].
:::

::: exercicio Swap one machine for another (qualifying-exam level)
A rule gives each key a uniformly random order of all possible machines and picks the first that is in the fleet. Prove that, on going from fleet $A$ to fleet $B$, the expected fraction of keys that do **not** move is $\lvert A \cap B \rvert / \lvert A \cup B \rvert$. Use it to assess swapping 1 machine out of 10. Is the rule optimal?
:::
::: solucao
Look at the first machine $u$ in the key's order that belongs to $A \cup B$. By symmetry, $u$ is uniform over $A \cup B$. If $u \in A \cap B$, it comes first in the order in both fleets, and the key does not move. If $u$ is only in $A$, the key lived on $u$, which does not exist in $B$: it moves. If $u$ is only in $B$, the key goes to $u$, where it could not have been: it moves. So the chance of staying is exactly the chance of $u$ falling in the intersection. The statement is theorem 4.4 of Karger and colleagues [@karger1997, theorem 4.4]; the proof above is this lesson's.

When you swap 1 of 10, the intersection has 9 machines and the union 11. So 9/11 stay, and 18.2% move.

```python rodar
from hashlib import sha256


def number(text):
    return int.from_bytes(sha256(text.encode()).digest()[:8])


def preference(key, machines):
    return max(machines, key=lambda m: number(f"{m}|{key}"))


def measure():
    accounts = [f"c{i}" for i in range(20_000)]
    before, after = list(range(10)), list(range(1, 11))
    moved = sum(preference(c, before) != preference(c, after) for c in accounts)
    print(f"measured {moved / len(accounts):.1%}, theorem {1 - 9 / 11:.1%}, table {1 / 10:.1%}")


measure()
```
The floor is 10%, because the new machine must receive a tenth of the data. The rule moves almost twice that: the keys of the one that left scatter over all the others, and the one that joined takes a little from each. Monotonicity guarantees minimum movement when you only add **or** only remove. In a replacement, the table wins: you copy from the one leaving to the one joining. On a ring, you get the same by giving the substitute the old one's name, which is Lamping and Veach's argument about replicas.
:::

::: exercicio Design the move under failure
Slice 37 goes from machine B to E. Write down what happens if E goes down (a) during the copy, (b) between the fence and the switch, (c) right after the switch. Say what the system does and what the client sees.
:::
::: solucao
(a) Nothing changes for the client. The copy is discarded and starts again on another machine. The table still points to B.

(b) This is the delicate case. B already refuses and E has not opened. The slice has no owner, and whoever writes gets a refusal with a request to try again. Since the switch was not recorded, the coordinator can undo the fence, with a version number **higher** than the previous one, and give ownership back to B. Undoing it with the old number would let a delayed order make E open later.

(c) E is the recorded owner and may already have accepted writes that B does not have. Going back to B would lose those writes. There are only two ways out: a replica of E takes over, or you wait for E to return. That is why each new slice needs its replicas ready **before** the switch, and why the way back that tools such as Vitess offer depends on copying new writes in the opposite direction as well. Write this third case into the plan; it is the one that tends to be missing.
:::

## A research plan that fits in six weeks
**Question.** Does the sharding key that balances today's load remain the best one after months of use?

**Data.** The query log of a system of yours, with keys replaced by codes, for at least eight weeks. Without access to one, public cache records, such as those Yang and colleagues released [@yang2020], serve for the part on concentration, and not for the part on transactions.

**Method.** Choose 3 to 5 candidate keys by looking only at the first week. For each following week, work out the imbalance $\beta$, the fraction of transactions that cross parts and the fraction of queries without the key. Compare the ranking of the candidates between weeks.

**Analysis.** Declare beforehand which difference would change the decision, for example, a $\beta$ 20% larger. Treat the week as the unit: requests within the same week resemble one another, and counting each as an independent observation produces false certainty.

**Threats.** One company does not represent the others. Eight weeks miss the end of the year. And whoever wrote the queries already knew the current database, which favours the key in use.

**A useful result even if it is negative.** If the ranking does not change, you have evidence for choosing with one week of data.

# lembrar
## Ring or table: who defends what, and under which condition
::: debate A calculated rule against a stored table
**For the rule.** Karger and colleagues start from clients that disagree about the fleet, with nobody at the centre [@karger1997]. Coluzzi and colleagues show that the memory and time these rules need are now almost nothing [@coluzzi2024]. DynamoDB itself uses a hash ring among the servers that control throughput, whose state is temporary and can be rebuilt [@elhemali2022, section 4.2].

**For the table.** Dynamo replaced random positions with fixed pieces [@decandia2007, section 6.2]. Slicer ran for 18 months with load-aware consistent hashing and dropped it: when it relieved a machine, the load removed fell in random places, and not on the cold machine [@adya2016, sections 4.4.4 and 4.5].

**This lesson's answer.** The rule wins when losing your place costs little, as with caches and counters, or when no coordination is possible. The table wins when the data lives in the place and someone needs to *choose* what goes where. The deciding argument is control, and not the amount of data moved, which is almost the same in both.
:::

Slicer also leaves a measure of what it is worth to look at the load instead of trusting the draw: compared with a static split simulated on the same requests, the fullest task of the median service carried 63% less load [@adya2016, section 5.1.2]. The comparison is against a model, and the authors own the system.

## What is still open
::: aberto Rules with no centre when machines disagree about failures
**Where it comes from.** Coluzzi and colleagues leave as future work keeping full consistency when nodes do not agree on the *order* of removals, and combining the method with bounded loads [@coluzzi2024, section 10].
**How to investigate.** Model clients that receive the same removals in different orders and measure the spread of each key. A model checker finds the smallest counterexample.
**Threat.** In systems with a table service, disagreement lasts seconds; the question only matters where that service does not exist.
:::

::: aberto Predicting the move when load is concentrated
**Where it comes from.** Taft's thesis points to joining prediction and the handling of hot keys as the next step, because the formulas for time and capacity assume uniform load [@taft2017, p. 119]. In 2022, DynamoDB still reported loads that automatic splitting does not solve, such as a single heavily requested item [@elhemali2022, section 4.4].
**How to investigate.** In the formula for useful capacity, replace the fraction of data with the fraction of *load* and choose the order of slices that lowers the maximum as soon as possible. Compare with a random order on real records.
**Threat.** Yesterday's hot key may cool down during the copy, and the plan may chase the past.
:::

::: aberto A sharding layer that serves almost everyone
**Where it comes from.** Lee and colleagues studied hundreds of sharded applications at Facebook and asked why generic layers were not adopted. The abstract points to two main barriers: applications spread around the world, and availability during *planned* events, such as upgrades, which happen about a thousand times more often than failures. Their system served about 54% of the company's sharded applications [@lee2021].
**How to investigate.** Repeat the classification in another company: for each sharded application, record the reason for not using the shared layer.
**Threat.** A company with a single internal platform does not represent those who build with products from the market.
:::

The choice of key has also become a machine learning problem. Hilprecht and colleagues train an agent that proposes partitionings for analytical databases in the cloud and, according to the abstract, outperform earlier automated methods [@hilprecht2020]. The declared reach is the analytical load. In payments, the decision includes transactions between accounts and business rules that do not show up in response time.

## What would make this lesson change its answer
The decision for 256 slices by account rests on four facts about Banco Alameda. If one of them changes, the answer changes:

- **the account stops being the unit of transactions**. If most operations come to involve groups of accounts, the key should be the group;
- **the largest account passes $1/N$ of the load**. The ceiling theorem says it has to be split before the next machine;
- **storage sits outside the machines**. Changing the owner becomes handing over a permission, and the floor on copied data no longer applies;
- **one larger machine will do for another two years**. Taft's thesis lists as an open question when growing upwards beats growing sideways, and suggests that loads with many transactions across parts tend to favour the larger machine [@taft2017, p. 122].

Sharding is one of the most expensive decisions to undo in a data system. The good news is that the expensive part to undo is the first function, the one that takes the key to the piece. Choose that one with care, with many pieces and with your own numbers. The second was made to change every week.
