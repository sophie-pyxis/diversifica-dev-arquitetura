# ideia
## The space in the name was a noticeboard, not the memory
In 1985, David Gelernter published a language called Linda. In it, two programs that cooperate do not exchange messages. One of them puts a record into the shared environment, and the record starts to exist on its own, with a name and independent of its creator, until some program decides to pick it up. Gelernter sums up the effect by saying that the language is distributed in space and distributed in time [@gelernter1985].

Think of a noticeboard at the race headquarters. Whoever pins up a note does not need to know who will read it. The reader may arrive tomorrow. The three original operations fit on the board: put up a note, read one without removing it, and take one. The last two receive a **template**, with some fields filled in and others blank, and return any note that matches. If nothing matches, whoever asked waits [@luiz2009, p. 57-58].

Later the idea became a product. The JavaSpaces specification, for the Java platform, has the same three operations under other names and promises something that matters to anyone selling places: **each entry can be taken at most once** [@javaspaces, section JS.1.1]. Two buyers who try to take the same note do not both leave with it. The project has been retired, and the text is still public.

The same specification makes a reservation that the name of the style hides. Such a space **is not a database**. It was made to solve coordination between programs, and searching accepts only an exact value or a free field [@javaspaces, section JS.1.3].

## From the noticeboard to the machine that keeps a slice
The style now called space-based was born when someone joined the noticeboard to another idea: putting the program **inside** the machine that keeps the data. The documentation of GigaSpaces, a company that sells this technology, defines it like this.

::: definicao Space-based architecture, according to GigaSpaces
The application is a set of **processing units**. Each unit keeps part of the data in memory and runs the services that react to what arrives at that part. The data is divided so that a service does not need to read or write in another part. For high availability, each primary part has one or more copies, which stay idle and take over only if the primary fails. You grow by adding parts [@gigasba].
:::

In the race, one unit would look after the 10 km and another the 5 km. An entry goes straight to the right unit, which decides alone. The database receives it later.

```svg alt="Three nodes. Each owns one race and keeps the copy of another. Requests reach the owner, and all three save to the database later" legenda="Solid border: the owner, which decides. Dashed border: the idle copy of another race. No node keeps the owner and the copy of the same race. The dashed line at the bottom is the save that comes after the answer."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">each request goes to the owner of its race</text><path d="M72 62V84" stroke="#6aaeff" stroke-width="2.5"/><path d="M72 92l-6 -10h12z" fill="#6aaeff"/><text x="72" y="54" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">10 km</text><rect x="12" y="94" width="120" height="138" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="72" y="116" font-size="15" fill="#a9b7c6" text-anchor="middle">node 1</text><rect x="20" y="126" width="104" height="46" rx="7" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="72" y="146" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">owner</text><text x="72" y="164" font-size="15" fill="#c9d5e2" text-anchor="middle">10 km</text><rect x="20" y="180" width="104" height="44" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="72" y="199" font-size="15" fill="#c9d5e2" text-anchor="middle">copy</text><text x="72" y="216" font-size="15" fill="#c9d5e2" text-anchor="middle">21 km</text><path d="M72 232V262" stroke="#a9bdd3" stroke-width="2" stroke-dasharray="5 4"/><path d="M200 62V84" stroke="#34d399" stroke-width="2.5"/><path d="M200 92l-6 -10h12z" fill="#34d399"/><text x="200" y="54" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5 km</text><rect x="140" y="94" width="120" height="138" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="200" y="116" font-size="15" fill="#a9b7c6" text-anchor="middle">node 2</text><rect x="148" y="126" width="104" height="46" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="146" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">owner</text><text x="200" y="164" font-size="15" fill="#c9d5e2" text-anchor="middle">5 km</text><rect x="148" y="180" width="104" height="44" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 4"/><text x="200" y="199" font-size="15" fill="#c9d5e2" text-anchor="middle">copy</text><text x="200" y="216" font-size="15" fill="#c9d5e2" text-anchor="middle">10 km</text><path d="M200 232V262" stroke="#a9bdd3" stroke-width="2" stroke-dasharray="5 4"/><path d="M328 62V84" stroke="#facc15" stroke-width="2.5"/><path d="M328 92l-6 -10h12z" fill="#facc15"/><text x="328" y="54" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">21 km</text><rect x="268" y="94" width="120" height="138" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="328" y="116" font-size="15" fill="#a9b7c6" text-anchor="middle">node 3</text><rect x="276" y="126" width="104" height="46" rx="7" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="328" y="146" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">owner</text><text x="328" y="164" font-size="15" fill="#c9d5e2" text-anchor="middle">21 km</text><rect x="276" y="180" width="104" height="44" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2" stroke-dasharray="6 4"/><text x="328" y="199" font-size="15" fill="#c9d5e2" text-anchor="middle">copy</text><text x="328" y="216" font-size="15" fill="#c9d5e2" text-anchor="middle">5 km</text><path d="M328 232V262" stroke="#a9bdd3" stroke-width="2" stroke-dasharray="5 4"/><path d="M72 262H328" stroke="#a9bdd3" stroke-width="2" stroke-dasharray="5 4"/><path d="M200 262V280" stroke="#a9bdd3" stroke-width="2" stroke-dasharray="5 4"/><path d="M200 290l-6 -10h12z" fill="#a9bdd3"/><text x="212" y="282" font-size="15" fill="#a9b7c6" text-anchor="start">later, in batches</text><rect x="120" y="292" width="160" height="36" rx="7" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="200" y="316" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">database</text></svg>
```

Compare this with the noticeboard. There, the strength lay in anonymity: anyone takes any note. Here, the strength lies in the **address**: each note has its own machine. The name stayed, and the principle was almost turned upside down. That reading is the lesson's. It explains why reading about tuple spaces helps so little when you have to operate a present-day data grid.

The noticeboard did not die for lack of merit. Vitaly Buravlev, Rocco De Nicola and Claudio Mezzina compared four implementations. In the GigaSpaces one, a read between machines cost from twenty to almost a hundred times the same read inside a single machine, depending on the test [@buravlev2016, p. 22]. Searching by template, with no address, pays for that journey many times over. In Brazil, the academic line went another way: Aldelir Fernando Luiz used the tuple space to coordinate servers that may lie [@luiz2009], and Rogério Rondini, to distribute the control of telephone sessions [@rondini2012].

## Why the idea came back in the 2000s
Keeping the database in memory had been studied since the 1980s. What changed was the price of memory and the size of the problem. In 2007, Stonebraker and colleagues issued a provocation: commercial databases were designed for machines with little memory, terminals and a person typing, and almost every transactional database of the time would already fit in the memory of a small group of machines [@stonebraker2007, p. 1150-1151].

They compared a prototype of their own with a commercial product on a standard sales test. The prototype did 70,416 transactions a second. The product, tuned for days by a professional, did 850: a ratio of **82** [@stonebraker2007, p. 1157].

Before you repeat that number, read the next sentence of the paper. The product spent two thirds of its time logging to disk, and the prototype logged nothing: it relied on copies on other machines. The comparison measures two different levels of guarantee. And the people who did the sum built the winning system. The paper shows how much durability cost, not that it was unnecessary.

GigaSpaces, Hazelcast and others took the reasoning to market without demanding a change of database: memory stays in front, and the old database behind. Israel Lacerra, in a dissertation at the University of São Paulo, built the distributed query module of Infinispan, a distributed cache system that also works as an in-memory database [@lacerra2012]. The phrase in his abstract describes the territory where the style lives: **between the cache and the database**. Almost all design confusion comes from not saying on which side you stand.

## Three decisions under one name
The style brings three choices together. Separating them avoids most of the fruitless arguments, because each can be adopted without the others.

1. **Hot data lives in memory.** Neither readers nor writers wait for the disk.
2. **The answer goes out before the save to the database.** The database becomes a destination, not a judge.
3. **Each item has an owner, and the code runs where the data is.** No journey is needed to decide.

The first buys speed. The second buys room at the peak and creates the loss window. The third buys growth and demands that the business fit into slices. The short part of the lesson deals with the first two in the rehearsal with one node, and with the third in the place sold twice.

| System | Memory | Answers before the disk | One owner per item |
|---|---|---|---|
| Cache beside the database | Yes | No, the write goes to the database | No |
| In-memory database with a log on disk | Yes | No | Depends on the product |
| Ordinary database with an asynchronous replica | In part | No, on the primary server | Yes, the primary |
| Grid with later saving | Yes | Yes | Yes |
| LMAX, seen further on | Yes | No, it logs the input first | Yes, a single machine |

## Four neighbours that get mistaken for it
**The cache.** At Facebook in 2013, Memcache kept query results in memory, and the authors wrote that it **is not the authoritative source** of the data, and so may discard what it keeps [@nishtala2013, p. 2 of the PDF]. In a space-based grid, discarding is losing. The lesson [aula:cache] deals with the first case. The question that separates them: if the memory vanished now, would the database know everything?

**The replica.** A read copy receives what the database has already confirmed. The copy on node 2, here, may be the **only** other place where the entry exists. The lesson [aula:replica] looks after the delay between copies.

**The queue.** It also absorbs the peak and also postpones the database. The difference is in the answer: with the queue, the person hears "received"; with memory, they hear "confirmed". The queue keeps requests. The memory keeps **decisions**.

**History as state.** Keeping each event and working the state out again, the subject of the lesson [aula:sourcing], is one way to make memory rebuildable. It goes well with the style and does not depend on it.

::: limite What we did not read
The book by Mark Richards and Neal Ford, which made the style popular in the present catalogue, is paid for. We saw only its public page, which does not describe the style. The definitions above come from the vendor and from specifications, and the vendor has an interest in telling the good side.
:::

# imagine
## What the cloakroom shows and what it hides
The slip of paper gets the main thing right. What is only on it is the size of the loss, and that size has a ceiling somebody chose: ten notes.

It hides four things.

**The slip fills up too.** If numbers arrive faster than the book can take them, the pile of slips grows, and the ceiling of ten no longer holds. The arithmetic comes later.

**Rain does not fall on one slip only.** Two attendants side by side, each with their own copy, get wet together. The second copy protects against one of them stumbling, not against the storm.

**Other people read the book.** Whoever consults the book at midday sees a cloakroom emptier than it is. Finance, the dashboard and the audit all work from the book.

**The person holds the ticket.** When the slip disappears, they can still show the ticket. In the system, the screen that says "confirmed" plays the same part, and that changes the obligation of whoever lost the note.

# preveja
## Three hunches that measurements correct
We found no experiment, in the searches for this lesson, on how people predict losses in this style. The three hunches below are frequent, and each has a measured answer.

**Hunch 1: "the database is slow because of the disk; in memory, everything flies".** Stavros Harizopoulos and colleagues removed, one by one, the parts of a database that already fitted entirely in memory. The total difference reached about 20 times. And there was no single culprit: the time was spread between logging to disk, locks, indexes and page management [@harizopoulos2008]. Putting the data in memory without changing the rest leaves almost all of that weight in place.

**Hunch 2: "with two copies, nothing is lost".** Daniel Ford and colleagues studied machine failures in dozens of Google clusters. About **37%** of the failures belonged to a burst of two or more, with at most two minutes between one and the next [@ford2010, p. 5 of the PDF]. The sum that multiplies small probabilities assumes failures that have nothing to do with one another. More than a third of them did.

**Hunch 3: "the batch is 30, so I lose 30".** You lose 29 at most, and fewer on average. If the crash may come after any entry with the same chance, the number pending is 0, 1, 2, up to 29, all equally likely. The average is 14.5. The worst case is for making promises. The average is for working out cost. Mixing them up leads you to set aside too few places or to spend too much.

The case in the rehearsal, with 20 lost, is neither bad luck nor good luck. It is an ordinary value between 0 and 29.

## The hunch that spoils the design
There is a fourth, more expensive one. A person hears "batched saves" and imagines that the loss window is the **size of the batch**. That holds only while the database keeps up with the arrivals. If it falls behind, batches wait in memory, and the window becomes the **queue of batches**. The next section works out both cases, and the second is what happens at the peak, exactly when the style was chosen.

# rodar
## What a batch is worth, in money
A larger batch saves writes and increases the loss. When two terms move in opposite directions, there is usually a point of least cost. Let us find it.

Let $N$ be the entries per year, $a$ the cost of one save, $f$ the crashes per year that wipe the memory, $p$ the cost of sorting out one lost entry and $b$ the batch.

::: teorema The batch of least cost
Suppose the crash comes after any one entry, with the same chance for each position within the batch, and that the database keeps up with the arrivals. The expected annual cost is
$$ C(b)=\frac{aN}{b}+f\,p\,\frac{b-1}{2}, $$
and the value that minimises it, treating $b$ as a continuous number, is $b^*=\sqrt{2aN/(fp)}$.
:::

::: demonstracao
There are $N/b$ saves a year, each at cost $a$. That gives the first term.

Right after an entry is confirmed, the number pending is one of the values $0,1,\dots,b-1$, all equally likely. The average is $(0+1+\dots+(b-1))/b=(b-1)/2$. With $f$ crashes and cost $p$ per lost entry, the second term follows.

The derivative is $C'(b)=-aN/b^2+fp/2$. It is zero when $b^2=2aN/(fp)$. Since $C''(b)=2aN/b^3>0$, the point is a minimum.
:::

Anyone who has studied stock control recognises the shape: it is the same sum as the order quantity, with the loss in place of the warehouse rent. The program uses invented numbers: three million entries a year, a tenth of a penny per save, two crashes a year and 50 pounds to sort out each lost entry.

```python rodar
from math import sqrt

year, write = 3_000_000, 0.001
crashes, lost = 2, 50.0


def cost(batch):
    saving = write * year / batch
    losing = crashes * lost * (batch - 1) / 2
    return saving, losing


print("batch  saving   losing    total (pounds a year)")
for batch in (1, 4, 8, 30, 300):
    s, p = cost(batch)
    print(f"{batch:5}{s:8.0f}{p:9.0f}{s + p:9.0f}")
best = sqrt(2 * write * year / (crashes * lost))
print("best batch by the formula:", round(best, 1))
```

The best batch is close to 8, not 30. Notice the **asymmetry**: going from 8 to 4 costs 175 pounds more a year; going from 8 to 30 costs 825. When the loss is expensive, erring on the low side is cheaper.

The square root teaches something too. If crashes become four times rarer, the ideal batch only doubles. And if you cannot estimate $p$, write the sum backwards: choosing 30 amounts to saying that sorting out a lost entry costs $2aN/(fb^2)=6{,}000/1{,}800\approx3.33$ pounds. Show that number to whoever answers the telephone and ask whether it is right.

## When the database can't keep up, the batch is no longer the limit
The theorem assumed that the database copes. That still has to be checked. Saving a batch costs a fixed part, which is opening and confirming the transaction, and a part per row. Suppose 25 milliseconds fixed and 5 per row, invented numbers that reproduce the lesson's test: with one row at a time, that is 30 milliseconds, or 2,000 a minute.

Entries arrive at 6,000 a minute for two minutes. After that, almost nothing.

```python rodar
ARRIVE, PEAK = 6000, 2


def per_minute(batch, fixed=25, per_row=5):
    return 60_000 * batch / (fixed + per_row * batch)


print("batch  database/min   in memory at end   empties in (min)")
for batch in (1, 3, 5, 8, 30, 300):
    saves = per_minute(batch)
    surplus = (ARRIVE - saves) * PEAK
    pending = max(batch - 1, surplus)
    delay = max(0, surplus / saves)
    print(f"{batch:5}{saves:14,.0f}{pending:19,.0f}", end="")
    print(f"{delay:19.1f}")
```

With a batch of 3, there are 3,000 entries only in memory at the end of the peak. The batch said the maximum would be 2. **The loss window is the larger of the batch and whatever the database has not yet swallowed.**

```svg alt="Lines of what is only in memory. With a batch of 1, it rises to 8,000 in two minutes and reaches zero at minute 6. With a batch of 3, it rises to 3,000. With a batch of 30, it stays close to zero" legenda="The height is what would be lost if the memory vanished at that instant. The small batch looks safer and, because it cannot keep up, leaves more people at risk for longer."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">entries only in memory</text><path d="M52 40V222H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="48" y="142.0" font-size="15" fill="#a9b7c6" text-anchor="end">4k</text><path d="M52 137.0H388" stroke="#334155"/><text x="48" y="57.0" font-size="15" fill="#a9b7c6" text-anchor="end">8k</text><path d="M52 52.0H388" stroke="#334155"/><text x="52" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="160" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="268" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="376" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="220" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">minutes since opening</text><path d="M160 40V222" stroke="#facc15" stroke-width="1.5" stroke-dasharray="4 4"/><text x="168" y="40" font-size="15" fill="#facc15" text-anchor="start">end of the peak</text><path d="M52 222L160 52.0L376 222" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M52 222L160 158.25L196.0 222" fill="none" stroke="#f472b6" stroke-width="3"/><path d="M52 220H376" stroke="#34d399" stroke-width="3"/><text x="251.8" y="112" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">batch of 1</text><text x="108.7" y="208" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">of 3</text><text x="216.7" y="208" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">batch of 30</text></svg>
```

The smallest safe choice comes from an inequality. The database saves $b$ rows in $F+rb$ and needs at least $\lambda$ per unit of time: $b/(F+rb)\ge\lambda$, which gives $b\ge\lambda F/(1-\lambda r)$. With $\lambda=0.1$ per millisecond, $F=25$ and $r=5$, that is 5. If $\lambda r\ge1$, **no batch solves it**: the per-row part alone already takes up the whole database.

Putting the two sums together, there is a floor and an optimum. The floor is 5, from capacity. The optimum is 8, from cost. The race's batch of 30 respects the floor with room to spare and pays for the room. It may be a good decision, as long as somebody knows it was taken.

## The clock the batch is missing
A batch that only counts has a flaw in quiet hours. If 29 entries arrive and then nobody, they stay in memory all night. Real products use two triggers, and whichever fires first counts. At GigaSpaces, the default values are 100 operations or 2,000 milliseconds [@gigamirror].

With count $b$ and time limit $T$, and arrivals at $\lambda$, the maximum at risk is close to the smaller of $b-1$ and $\lambda T$. At 100 entries a second, the count trigger fires every second. At one a second, the clock fires, and about two are at risk. The worst moment to crash is always the peak.

## The same batch, before the answer
So far, the batch came **after** the confirmation. What if it came before? The idea is an old one in databases and is called group commit: several requests that arrive almost together wait for the same trip to the disk and are confirmed together [@araujo2022, p. 56]. Nobody hears "confirmed" before being saved.

The batch does not even need a chosen size. While the database saves one group, the next forms by itself from whoever has arrived. If arrivals come at $\lambda$, the group at equilibrium $b$ is whoever arrives during one save: $b=\lambda(F+rb)$, or $b=\lambda F/(1-\lambda r)$. It is the same expression as the floor, now as a result, not as a choice.

The program uses the invented times from before, 25 milliseconds fixed and 5 per row, with random arrivals for two minutes.

```python rodar
import random


def simulate(per_minute, minutes=2, fixed=25, row=5):
    rng, arrivals, t = random.Random(3), [], 0.0
    while t < minutes * 60_000:
        t += rng.expovariate(per_minute / 60_000)
        arrivals.append(t)
    free, i, waits, batches = 0.0, 0, [], []
    while i < len(arrivals):
        start, end = max(free, arrivals[i]), i
        while end < len(arrivals) and arrivals[end] <= start:
            end += 1
        free = start + fixed + row * (end - i)
        waits += [free - a for a in arrivals[i:end]]
        batches.append(end - i)
        i = end
    waits.sort()
    return sum(batches) / len(batches), max(batches), waits


print("per minute   average batch   largest   half by  99% by (ms)")
for rate in (600, 3000, 6000, 9000):
    average, largest, w = simulate(rate)
    half, tail = w[len(w) // 2], w[len(w) * 99 // 100]
    print(f"{rate:10}{average:16.1f}{largest:10}", end="")
    print(f"{half:10.0f}{tail:13.0f}")
```

At the race's 6,000 a minute, the average group has 5 entries, half the people get their answer within 80 milliseconds, and 99% within 150. **No confirmed entry is ever only in memory.** The database that froze at 2,000 a minute serves three times as many, because what froze it was paying the fixed 25 milliseconds for every single entry.

That changes the lesson's conversation. In the decision table, the option "one write per entry" was rightly turned down. Group commit was not on the list. With these numbers, it does away with the second node, the loss window and the plan for the day both go down.

When does it stop working? When $\lambda r$ gets close to 1. At 9,000 a minute, 99% wait up to a third of a second; at 12,000, the per-row part takes up the whole database, and the queue grows without end. Nor does it work when the person cannot wait even 50 milliseconds, or when the database goes down and sales have to go on. Those are the cases in which space-based earns its place. **Compare it with the best version of the database, not the worst.**

## How much memory, and how many nodes
The capacity sum usually frightens people more than it should. Twelve thousand entries of 2 thousand bytes are 24 million bytes. With indexes and slack, five times that: 120 million. Two copies, 240 million. It fits in a telephone. **The style is rarely chosen for lack of space.** It is chosen for pace.

For pace, the rule is to size for the day when a node is missing. If the peak load is $\Lambda$ and a node comfortably serves $C$, the number is $\lceil\Lambda/C\rceil+1$. If two nodes share the load half and half and each works at 60%, the loss of one sends 120% to the other. The copy exists, the data is there, and the service goes down all the same. Having the copy protects the **data**; having the slack protects the **service**.

## Two copies, honestly measured
The second copy changes the event that causes the loss. Before, one node going down was enough. Now, both have to go down before a third copy is ready. What is that worth?

Call $p$ the chance of a node going down in one hour, and $\beta$ the fraction of failures that have a common cause and take both. The chance of losing both in the same hour is $\beta p+(1-\beta p)\,[(1-\beta)p]^2$. The program uses $p=0.001$ and shows the inverse, in hours.

```python rodar
def both(p, common):
    alone = p * (1 - common)
    return p * common + (1 - p * common) * alone**2


p = 0.001
print("crashes with a common cause   hours until both go down")
for common in (0, 0.01, 0.10, 0.37):
    print(f"{common:27.0%}{1 / both(p, common):27,.0f}")
```

With no common cause, it is one accident every 114 years. With 10% common cause, it is every 14 months. With the 37% that Google observed, every four months. **What rules the sum is the common cause, not the reliability of each machine.** Changing to machines ten times better helps ten times. Reducing $\beta$ from 10% to 1% helps almost as much, and may cost no more than a different power socket.

::: limite What the sum takes too literally
The 37% comes from one year of data on Google's storage, published in 2010, and counts any machines in the same cluster. Two machines deliberately placed in different buildings have a smaller $\beta$. The number is here to show the order of magnitude, not to predict your installation.
:::

The useful question for Tainá stops being "how many copies?" and becomes "what do the two have in common?". The same socket, the same rack, the same version of the system, the same person who restarts both. The last item on that list appears in one of the cases further on.

# linhas
## Who decides: the key chooses the owner
The first line of the sheet says that the node keeps and confirms. With several nodes, the question appears: **which** node? The common answer is a function of the item's key. In Hazelcast, for example, a calculation on the key gives the partition, and the partitions are spread over the members of the group, without one member keeping both the primary and the copy of the same one [@hzbackup]. Choosing the key and redistributing are the subject of the lesson [aula:shard].

What matters here is what you gain from having a single owner. Inside it, requests about the same item form a queue, and each one sees the result of the one before. No lock between machines is needed. Pat Helland gave this unit a name: the **entity** lives on one machine at a time, and the application can count on a transaction only inside it [@helland2007, p. 133-134].

The price appears when a request touches two owners. Do the sum. An ordinary request takes up one node for one unit of time. A request that touches two takes up both, for that unit plus the time $c$ of the conversation between them. If a fraction $m$ of the requests is of the second kind, $K$ nodes serve at most
$$ \frac{K}{(1-m)+2m(1+c)} $$
requests per unit of time. With a conversation ten times longer than the work, 1% of double requests takes away 17% of the capacity. With 10%, less than a third is left. The formula is the lesson's, and it is optimistic, because it assumes perfectly divided work.

That is why the style depends on a question about the **business**, asked before any tool: do the decisions fit inside one key? Michael Stonebraker and colleagues argued that many transactional systems are like that, tree-shaped, with everything hanging from a customer or an order [@stonebraker2007, p. 1153]. That is their experience of projects in large companies, not a survey. An entry in a race fits. "At most two races per person", with races on different nodes, does not.

## Why two copies can't decide alone
The lesson showed Bruna and Hamid with the same place. That was not carelessness by whoever programmed it. It is impossible to do otherwise, and the proof is short.

::: teorema Nobody sells the last place alone in two locations
Two nodes hold copies of the number of places. There is no rule that guarantees, at the same time: (1) each node answers without talking to the other; (2) whoever asks while a place is left, with nobody else asking, gets the place; (3) no more is ever sold than exists.
:::

::: demonstracao
Suppose such a rule exists and one place is left. Consider three situations.

In the first, only Bruna asks, at node 1. By condition 2, node 1 sells.

In the second, only Hamid asks, at node 2. By the same condition, node 2 sells.

In the third, both ask at the same time. By condition 1, node 1 answers without knowing about Hamid. Everything it sees is the same as in the first situation, and so it sells. Node 2 sees the same as in the second, and sells. That is two sales for one place, which contradicts condition 3.
:::

The proof is ours and deals with a particular case. Peter Bailis and colleagues proved the general version. A business rule can be kept without coordination **if and only if** merging two valid states, reached separately, always gives another valid state [@bailis2014, p. 5 of the extended version]. In their table, "the balance stays above a minimum" survives simultaneous additions and does **not** survive simultaneous withdrawals [@bailis2014, p. 7 of the extended version].

The theorem becomes a design filter. Go through the rules and ask whether merging two valid states can break each one.

| Rule in the race | Merging two valid states | Needs an owner? |
|---|---|---|
| Keep the name and the T-shirt size | Still valid | No |
| Count visits to the page | Still valid, if you add | No |
| Do not go over 12,000 entries | May go over | Yes |
| Unique bib number, chosen by the person | May repeat | Yes |
| Unique bib number, given by the system | Still valid, if each node has its own range | No |

The last row holds a lesson. The same need, a unique number, demands a conversation or does without one according to **who chooses the number**. Changing the rule may be cheaper than changing the machine.

## Quotas: talk beforehand, not on the spot
There is a way out between "one owner for everything" and "free copies". In 1986, Patrick O'Neil described a method in which the transaction sets aside part of the value and guarantees that it will be available, without stopping others from changing the rest [@oneil1986]. Applied to places, it becomes a **quota**: each node receives a piece of the stock and sells alone for as long as its own piece lasts.

::: teorema Quotas never oversell
There are $E$ places. Each node $i$ begins with $q_i$, and the sum of the $q_i$ is at most $E$. A node sells only if its quota is positive, and then lowers it by 1. To pass quota on, the giver **subtracts first** and only then sends; the receiver adds each transfer once only. Then the total sold never exceeds $E$, even if transfers are late or lost.
:::

::: demonstracao
Let $S$ be the sum of the quotas at the nodes, the places in transit and those already sold. At the start, $S\le E$. A sale takes 1 from the quota and adds 1 to those sold: $S$ doesn't change. When quota is given, what leaves the node is now in transit: no change. When it is received, it leaves transit and enters the quota: no change. A lost transfer only reduces what is in transit. No step increases $S$, and so $S\le E$ always. Those sold are one of the terms, all of them non-negative, and do not exceed $S$.
:::

The program compares three policies for 130 requests and 100 places on four nodes. More than half of the requests arrive at node 0. A "conversation" is a trip between nodes before answering.

```python rodar
import random


def requests(n=130):
    return random.Random(4).choices(range(4), [4, 2, 1, 1], k=n)


def copies(stock, exchange):
    seen, mine, sold = 0, [0] * 4, 0
    for i, node in enumerate(requests()):
        if i % exchange == 0:
            seen, mine = sold, [0] * 4
        if seen + mine[node] < stock:
            mine[node] += 1
            sold += 1
    return sold, 0


def owner(stock):
    items = requests()
    return min(stock, len(items)), sum(n != 0 for n in items)


def quotas(stock):
    quota, sold, trips = [stock // 4] * 4, 0, 0
    for node in requests():
        if quota[node] == 0 and sum(quota):
            rich = quota.index(max(quota))
            take = (quota[rich] + 1) // 2
            quota[rich] -= take
            quota[node] += take
            trips += 1
        if quota[node]:
            quota[node] -= 1
            sold += 1
    return sold, trips


for name, (s, t) in {
    "copies, exchange every 40": copies(100, 40),
    "copies, exchange every 15": copies(100, 15),
    "one owner": owner(100),
    "quotas": quotas(100),
}.items():
    print(f"{name:25} sold {s:3}   conversations {t:3}")
```

The free copies don't talk on the spot, and they oversell: 13 too many when they exchange news every 40 requests, 3 when they do so every 15. Exchanging faster shrinks the error and doesn't remove it. One owner gets it right and makes 54 trips. Quotas get it right with 8.

```svg alt="Four columns of places left: node 0 with zero, node 1 with 13, node 2 with 17 and node 3 with 20. An arrow takes places from node 3 to node 0" legenda="The green part is what each node can still sell without talking to anyone. There is a conversation only when a column empties. Illustrative numbers."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">100 places in four quotas</text><rect x="24" y="60" width="70" height="110" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><rect x="24" y="170.0" width="70" height="0.0" fill="#34d399"/><text x="59" y="190" font-size="15" fill="#a9b7c6" text-anchor="middle">node 0</text><text x="59" y="120" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">0</text><rect x="118" y="60" width="70" height="110" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><rect x="118" y="112.8" width="70" height="57.2" fill="#34d399"/><text x="153" y="190" font-size="15" fill="#a9b7c6" text-anchor="middle">node 1</text><text x="153" y="150" font-size="18" fill="#0f1419" text-anchor="middle" font-weight="700">13</text><rect x="212" y="60" width="70" height="110" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><rect x="212" y="95.19999999999999" width="70" height="74.80000000000001" fill="#34d399"/><text x="247" y="190" font-size="15" fill="#a9b7c6" text-anchor="middle">node 2</text><text x="247" y="150" font-size="18" fill="#0f1419" text-anchor="middle" font-weight="700">17</text><rect x="306" y="60" width="70" height="110" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><rect x="306" y="82.0" width="70" height="88.0" fill="#34d399"/><text x="341" y="190" font-size="15" fill="#a9b7c6" text-anchor="middle">node 3</text><text x="341" y="150" font-size="18" fill="#0f1419" text-anchor="middle" font-weight="700">20</text><path d="M341 54V44H59V52" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M59 60l-6 -10h12z" fill="#facc15"/><text x="200" y="216" font-size="15" fill="#facc15" text-anchor="middle">node 0 sold its share and asks for more</text><text x="200" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">node 3 subtracts 10 and only then sends</text></svg>
```

The quota has two costs. A lost message leaves places stuck: the system says "sold out" with a place to spare. It is an error on the safe side, and somebody has to check at the end of the day. And the trips gather at the end, when few places are left. **The last places always cost a conversation.** The earlier theorem says why.

## What "copied" means
The lesson's solution is to copy to the second node **before** answering. The order is everything.

| Order | What the person waits for | What a crash takes |
|---|---|---|
| Answer, then copy | Node 1 only | Whatever has not been copied yet |
| Copy, then answer | One trip to node 2 | Nothing, if node 2 takes over with everything |
| Save to disk, then answer | The disk | Nothing that was saved, if the disk survives |

Hazelcast documents the first two and adopts the second by default: one synchronous copy and no asynchronous one. Each copy costs the whole memory again [@hzbackup]. Redis as a cluster uses asynchronous copying, and its specification warns that there is always a window in which writes already confirmed may be lost [@rediscluster].

Redis has a command, `WAIT`, that waits for the write to reach a number of replicas. The documentation is clear: it does **not** make the system strongly consistent. Even when copied, the write may vanish if a replica that never received it is the one promoted [@rediswait].

The lesson holds for any product. Copying before answering is half of the guarantee. The other half is that **only one that has everything may take over**. When there is doubt about who is alive, that second part demands the agreement of a majority, the subject of the lesson [aula:quorum]. With two nodes, there is no majority: if one stops hearing the other, neither knows whether its neighbour has gone down or the network has split. Tainá needs a third opinion, even if it is a small machine that keeps no entries at all.

## Who declares the node dead
The copy takes over only after somebody decides that the owner has gone down. Nobody sees a crash. What you see is **silence**, and silence has other causes: the network choked, or the program stopped for a moment to clean up its own memory.

The time limit is a choice with two possible errors. A short one changes the owner without need, and the old one, still alive, may go on selling. A long one leaves the race with nobody to sell it. Hazelcast offers a detector that learns the rhythm of the signals. Its default values are a signal every 5 seconds and tolerance for pauses of up to 60, and the manual names memory cleaning as a reason for the margin [@hzsplit].

Put that into the race's sums. At 100 entries a second, a minute of waiting is 6,000 people looking at an error, half of all the places. **A crash that loses no entry can still ruin the opening.** If the peak lasts two minutes, the default limit was not designed for it. Shortening the limit calls for the other protection: the old owner has to be stopped from selling after it has been replaced. The way is to give each term of office a number, and to refuse, in the database and in the copy, any write with an old number. The lesson [aula:lockdist] shows that number at work.

## The button pressed twice
Go back to Caetano. The node confirms entry 73 and goes down before the answer reaches his phone. He sees an error and presses again. Node 2 has number 73 and receives a second request. Is that two entries?

From Caetano's side, "it didn't arrive" and "it arrived, and the answer was lost" are the same. No server design clears up that doubt on its own. The way out is for the request to carry **a number of its own**, created on the phone before the first press. The owner keeps the number together with the place. If it turns up again, the owner returns the same confirmation and doesn't use another place.

There is a detail that appears only in this style: that number has to be **copied together** with the entry, in the same step. If the entry reaches node 2 and the number doesn't, node 2 sells to the same person again. The data and the proof that it has already been dealt with form a single thing. Helland draws the same conclusion for any entity: whoever receives messages needs to remember those already dealt with [@helland2007, p. 135].

## The save that happens twice
The second line of the sheet looks harmless: every 30, the node saves to the database. Imagine that the database saved and the node went down before knowing. The new node tries again. Or that batch 3 arrived before batch 2.

The program delivers three batches out of order, with one repeated, and stores the result in two ways.

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("create table added(race, sold)")
db.execute("create table total(race, sold, version)")
db.execute("insert into added values ('10 km', 0)")
db.execute("insert into total values ('10 km', 0, 0)")

batches = [(1, 30, 30), (2, 30, 60), (3, 20, 80)]
arrival = [batches[0], batches[2], batches[1], batches[1]]
for version, new, total in arrival:
    db.execute("update added set sold = sold + ?", (new,))
    db.execute(
        "update total set sold=?, version=? where version < ?",
        (total, version, version),
    )
print("adding up:   ", *db.execute("select * from added"))
print("by the total:", *db.execute("select * from total"))
```

Adding the new ones gave 110 entries, with 80 people. Keeping the **total with its version** gave 80. The rule "I accept only a version higher than mine" makes the repetition harmless and settles the order. The lesson [aula:idem] deals with the general principle.

The documentation of Oracle's Coherence makes this a requirement: every operation must be repeatable with no extra effect. It lists other consequences of saving later [@coherence]:

- the transaction in memory ends before the transaction in the database, and so the database **can't refuse**; if it can, you have to plan how to undo;
- the order of the saves may change, and integrity constraints have to tolerate that;
- if another application writes to the same database, there is no way to guarantee the absence of conflict, and the case goes to an approximate rule or to a person.

Read the first item again. The person was told "confirmed", and an hour later the database refuses because the identity number is invalid. **Every check the database used to make has to move up into memory**, before the answer. It is work that nobody puts into the estimate.

In exchange there is a gain that is seldom remembered. If the same person changes their T-shirt size three times in the interval, only the last one goes to the database [@coherence]. For an audit, that gain is a loss: the two changes in the middle never existed. Whoever needs them saves events, not states.

## Getting up again: the sum that decides the on-call shift
After a total crash, the memory is empty. How long until it serves again? There are two terms: reading the last snapshot, and redoing what came after it.

$$ R=\frac{D}{v}+\frac{L}{u} $$

$D$ is the size of the data, $v$ the reading speed, $L$ what is in the log since the snapshot and $u$ the speed of redoing it. Frequent snapshots shrink $L$ and use up machine time every day.

Three published measurements show where the lever is.

| System | Data | Time | Per second | With how many machines |
|---|---|---|---|---|
| SiloR, 2014 | 43.2 GB | 106 s | 0.41 GB | 1 |
| RAMCloud, 2011 | 35 GB | 1.6 s | 21.9 GB | 60 |
| RAMCloud, per machine | | | 0.36 GB | 1 |

The times are the authors' [@zheng2014, p. 465; @ongaro2011, p. 29]; the divisions are ours. The two systems are very different, and the throughput **per machine** almost coincides. RAMCloud doesn't read faster. It scatters the copies over all the disks in the group and sets them all reading at the same time. That way it keeps **one** copy in memory, and the others on disk, where space costs less [@ongaro2011, p. 29]. It is a third way between double memory and a long wait, and it exists only with many machines. Two nodes have nowhere to scatter to.

The database laboratory at the Federal University of Ceará, in Brazil, attacked the same problem from another side. Arlino Magalhães de Araújo's thesis starts from an annoyance: the database serves again only when recovery **ends**. He proposes organising the log as an index, so that each item can be restored at the moment someone asks for it. In the prototype, built on Redis, the stop before serving again was 0.0079 seconds. Complete recovery, however, took **longer** than the traditional one [@araujo2022, p. 92-93]. Total time was traded for time to the first answer, and that is the one the person in the queue feels. The tests are the author's own, with a standard load program. A survey by the same group compares the recovery strategies of present-day products [@magalhaes2021].

The usual question remains: has anybody timed it? A recovery that has never been rehearsed takes an unknown time, not a short one.

## Where to put the copies, with many machines
With two nodes, there is only one choice. With hundreds, each block of data goes to three machines, and the habit is to draw them at random. Asaf Cidon and colleagues showed that drawing has a hidden flaw: with enough blocks, **any trio** of machines keeps all the copies of some block. If three go down together, something is almost certainly lost [@cidon2013, p. 37-38].

The alternative is to fix a few trios and make each block live entirely in one of them. The program counts, over nine machines, in how many of the triple failures something is lost.

```python rodar
import random
from itertools import combinations

nodes = range(9)
crashes = list(combinations(nodes, 3))


def risk(places):
    return sum(c in places for c in crashes) / len(crashes)


def draw(blocks):
    return {tuple(sorted(rng.sample(nodes, 3))) for _ in range(blocks)}


rng = random.Random(1)
print("trios that can go down together:", len(crashes))
for blocks in (10, 50, 200, 1000):
    used = draw(blocks)
    print(f"{blocks:5} blocks at random: {len(used):3} trios, loses something in {risk(used):.0%}")
fixed = {(0, 1, 2), (3, 4, 5), (6, 7, 8)}
print(f"fixed trios: {risk(fixed):.1%}")
```

```svg alt="Nine machines on each side. On the left, triangles join random trios and cross one another. On the right, three fixed groups of three machines" legenda="Each outline is a trio that keeps every copy of some block. Pick three machines to go down: on the left, they are likely to form one of the outlines; on the right, rarely."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="92" y="28" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">at random</text><text x="302" y="28" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">fixed trios</text><path d="M197 44V252" stroke="#475569"/><path d="M92 142L148 142L36 198Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M148 198L36 86L36 198Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M92 198L36 142L148 142Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M36 86L148 86L148 198Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M148 142L92 198L36 198Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M36 142L36 198L92 142Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M92 86L36 142L36 86Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M36 142L36 198L148 86Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M148 86L36 198L92 86Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><rect x="222" y="64" width="160" height="44" rx="20" fill="none" stroke="#6aaeff" stroke-width="2.5"/><rect x="222" y="120" width="160" height="44" rx="20" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="222" y="176" width="160" height="44" rx="20" fill="none" stroke="#34d399" stroke-width="2.5"/><circle cx="36" cy="86" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="36" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><circle cx="92" cy="86" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="92" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><circle cx="148" cy="86" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="148" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><circle cx="36" cy="142" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="36" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><circle cx="92" cy="142" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="92" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><circle cx="148" cy="142" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="148" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><circle cx="36" cy="198" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="36" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">7</text><circle cx="92" cy="198" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="92" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">8</text><circle cx="148" cy="198" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="148" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">9</text><circle cx="246" cy="86" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="246" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><circle cx="302" cy="86" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="302" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><circle cx="358" cy="86" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="358" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><circle cx="246" cy="142" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="246" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><circle cx="302" cy="142" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="302" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><circle cx="358" cy="142" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="358" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><circle cx="246" cy="198" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="246" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">7</text><circle cx="302" cy="198" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="302" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">8</text><circle cx="358" cy="198" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="358" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">9</text><text x="92" y="244" font-size="15" fill="#e6edf3" text-anchor="middle">many trios</text><text x="302" y="244" font-size="15" fill="#e6edf3" text-anchor="middle">only 3 trios in 84</text></svg>
```

With a thousand blocks drawn at random, every triple failure loses something. With fixed trios, 3 in 84. For a cluster of five thousand machines, the authors calculate that the chance of loss in a power cut goes from 99.99% to 0.15% [@cidon2013, p. 37].

There is no miracle: the **average** loss is the same. With fixed trios, when you do lose, you lose a third of everything the nine machines kept. The authors report that several operators prefer it that way, because each incident has a fixed cost of investigation that doesn't depend on its size [@cidon2013, p. 37]. Others would prefer the opposite. For the race, losing 20 entries every week or 4,000 once in a lifetime is a question for Ilse, and both answers can be defended.

# quebre
## A zero balance and a card charged again: Twilio, 2013
Twilio sells calls and messages, and kept its customers' balances in use in a Redis in memory, with one primary server and several replicas in different buildings. The company's public account tells what happened on 18 July 2013 [@twilio2013].

1. A network failure disconnected all the replicas from the primary, at the same time.
2. They all came back at the same time and asked for a full copy. The primary was overloaded.
3. The on-call team understood that it needed restarting, and restarted it.
4. It came up with a wrong configuration file, tried to recover from a log that didn't exist and **lost all the balances**. It also came up in read-only mode.
5. With a zero balance, each message sent triggered the automatic top-up on the card. The payment went through, and the balance couldn't be updated. The next message charged again.

The company reports that 1.4% of customers were affected. Recovery was possible because there was a second record, an independent one, in a relational database.

Three readings for the style, which are the lesson's. The replicas were in different buildings and went down **together**, because they depended on the same primary: the common cause was the design. The greater damage didn't come from the lost data, but from a program that treated **"I don't know" as "zero"**. And the database behind saved the company precisely because it didn't depend on the memory.

The correction they announced begins there: with no known balance, or unable to write, the system neither charges nor suspends. In the race, the equivalent sentence is "without knowing how many places are left, don't sell and don't say sold out".

## Copies in different racks went down together: GitHub, 2016
In January 2016, a brief power failure restarted slightly more than 25% of GitHub's servers. The service was out for two hours and six minutes [@github2016].

The members of each Redis cluster were in different racks, as the manual says. Even so, there were clusters in which **all** the members went down: the affected machines were of the same model, and a known defect of that model stopped them from seeing their own disks when they came back on. Nobody had listed "machine model" as a common cause.

The second surprise was in the code. The application couldn't **start** without Redis. The team reports that this dependency had crept in by accident. What was an accelerator had become a compulsory part. The company verified afterwards that no data had been lost.

One plain test would have shown both things: switch off the whole memory cluster, on a quiet day, and see what happens.

## When the network splits: Hazelcast and Redis under test
Kyle Kingsbury runs the Jepsen project, which cuts the network between machines on purpose and checks whether the system does what it promises. In 2017 he tested Hazelcast 3.8.3, on his own account and unpaid, with majority protection turned on wherever it existed [@jepsenhz].

- **Queue:** 2% of the confirmed messages vanished in a 20-minute test.
- **Lock:** several programs obtained the same lock at the same time.
- **Unique number generator:** slightly more than 10% of the numbers came out repeated in 30 seconds.
- **Map with a merging rule of its own:** 1,298 confirmed writes, none lost.

The last item confirms, by experiment, the theorem of Bailis and colleagues: the structure tested only grew, and merging two valid sets gives a valid set. The lesson [aula:crdt] deals with those structures.

In 2013 he had tested Redis with the watcher that switches servers automatically. Of 1,998 confirmed writes, 1,126 disappeared: **56%** [@jepsenredis]. Two primaries accepted writes at the same time, and those of one of them were thrown away.

::: limite What these tests don't say
They are tests of old versions, with provoked network cuts and shortened intervals. The percentage depends on how long the cut lasts, and it doesn't estimate what happens in a year of production. Kingsbury also says what the product is good for: keeping what can be rebuilt, and data whose loss weighs little. His criticism is of the names. A lock that doesn't lock shouldn't be called a lock.
:::

A larger study shows that this isn't about two unlucky products. Ahmed Alquraan and colleagues analysed 136 failures caused by network cuts in 25 systems, among them Redis, Hazelcast, Infinispan and Ignite. In 80% the effect was serious, and the most common was data loss, at 27%. In 90%, **no warning** reached the user [@alquraan2018, section 4.1]. The sample was built from important cases provoked by the network alone, so it doesn't say how often this happens. It says what it is like when it does: silent. Isolating a single machine was enough in 88% of the cases [@alquraan2018, p. 2 of the PDF], which fits into an afternoon's rehearsal.

What has changed? The documentation of version 5.5 describes a subsystem with majority agreement for counters, locks and semaphores. And it warns: unless its members are configured, those structures run in an **unsafe** mode, which is the default, and a confirmed addition may be lost [@hzcp]. Protection by minimum group size still exists, with a window of seconds or tens of seconds before the split is noticed [@hzsplit]. The solution exists, and it has to be turned on. Ask the vendor for the default value, not for the list of features.

## Growing in the middle of the peak: Brazil's largest online shop
"If we run short of capacity, we add another node." In a service with no memory of its own, that works within minutes. Here, the new node arrives **empty**, and the data has to travel to it, leaving machines that are already busy.

Rebecca Taft and colleagues measured the problem with data from B2W, which the paper presents as the largest online retailer in Brazil at the time. It was the records of shopping carts and of payment, in which the day's peak is about ten times the trough [@taft2018, p. 205 and 213]. Two people from the company sign the paper.

Their system forecasts the load and moves the data **beforehand**. Compared with one that reacts after the overload, it had 72% fewer violations of the delay limit. Compared with always keeping the capacity for the peak, it used half the servers [@taft2018, p. 205].

The detail that matters to anyone designing: moving half of a 1.1 GB database without disturbing the requests took 2,112 seconds, about 35 minutes, with one pair of sending and receiving processes [@taft2018, p. 214]. The bottleneck wasn't the network. It was not stealing processor time from the people who were buying.

Read it with three cautions. The cart has random keys and a well-spread load. Stock, which has unpredictable peaks, was left **out** of the study [@taft2018, p. 213]. And so were the copies, for the sake of simplicity [@taft2018, p. 206]. The race is the hard case: one event a year, no history, at an appointed hour. Its answer is older and cheaper: **add the nodes the day before**.

## The place everybody wants
Dividing by key helps only if the requests divide too. If one race concentrates a fraction $h$ of the requests and each node serves $C$, the total served doesn't exceed $C/h$, however many nodes there are. With $h=0.4$, the ceiling is two and a half nodes. The race's sixth node stands and watches.

At Facebook, a single key could account for 20% of one server's requests. The team judges that redistributing the keys of a failed server was risky for that reason: whoever inherited the hot key might go down too [@nishtala2013, p. 6 of the PDF]. For reading, the way out is to copy the hot key to several places. For a **decision**, it is the quota of the previous section: the 10 km race becomes four pieces of 2,500 places, each with its own owner.

## The database behind tells another story
During the peak there are two truths. The memory knows how many places have been sold. The database knows how many have been saved. Whoever reads the database reads the past, and is seldom told so.

Follow one afternoon at the race, with invented numbers. At 12.02 p.m., the sponsor's dashboard reads the database and shows 8,400 entries. The memory has 11,900. The sponsor buys advertising to "fill the remaining places". At 12.03, the race sells out. The advertisements arrive at 12.30 and take people to a closed page. No program failed.

The vendor warns of a more serious case. If the part that saves to the database stops, the changes pile up in a log in memory, which overflows to disk as it grows. There is a configurable limit of one million packets. On reaching it, there are two options: refuse new operations or **drop the oldest** [@gigamirror]. The first stops the sales. The second loses data in silence. The default is the first, and it is worth confirming the one in your installation.

Three cheap measures avoid both stories:

1. **Measure the delay in records and in seconds**, and show it beside any number that comes from the database.
2. **Check the totals** after the peak, by race and by time slot: sold in memory, saved in the database, payments received. They are three independent sources, and the third doesn't depend on your system.
3. **Nobody writes to the database from outside.** A correction made by hand during the peak will be run over by the next batch.

## The alternative almost nobody compares
Before distributing, it is worth asking how much a single machine can take. LMAX, a retail trading exchange, did the opposite of the style and reached the same speed. Martin Fowler described the system in 2011: all the business rules run in memory, on **a single thread**, with a stated capacity of 6 million orders a second [@fowler2011].

The secret of its durability is the order of the steps. Each request is logged to disk and sent to the copies **before** it is processed. The state can be rebuilt from the requests. There are two copies in the main building and one in another, all of them processing everything, and only one's answer is used. With each night's snapshot, a restart takes less than a minute.

There is no loss window like the race's, because what is saved is the input, in sequence, and not the result in a database. Writing in sequence is cheap even on a slow disk.

The numbers are the company's, told by a respected author who didn't measure them. The text itself says the choice makes sense when each request changes the situation of the next. That is the case for places in a race. Twelve thousand entries in two minutes are **a hundred a second**. One machine with a sequential log, and another ready to take over, handles that with a great deal to spare. The lesson chose two nodes with batches for the database, and this section suggests a fourth option that the decision table didn't list.

## When memory stops paying for itself
In 1987 Jim Gray and Gianfranco Putzolu asked the economic question: how often must a piece of data be used for memory to be worth it? The answer comes from setting the rent of memory equal to the price of fetching from disk. At the prices of the time, a record of a thousand bytes used more than once every five minutes deserved memory. The sum was redone in 1997, 2007 and 2019 [@zhang2025, p. 1].

In 2025, Tong Zhang and colleagues redid it again for artificial intelligence machines with very high-performance disks, and the limit fell from minutes to **a few seconds** [@zhang2025, p. 1]. Some of the authors work for companies that sell those disks and cards, and the equipment isn't that of an ordinary server. The direction deserves attention: when the disk becomes fast enough, the argument that everything has to live in memory falls away. What is left is the argument for the **single owner**, which doesn't depend on the price of memory.

## Overselling can also be a decision
So far, selling 103 places out of 100 has been treated as a defect. Airlines have done it on purpose for decades, and operations research studies how much. Marvin Rothstein recounts that they moved gradually from denial to disclosure, and that the matter was still poorly resolved for the public [@rothstein1985].

The reasoning is useful to the race, because some of those entered don't turn up at the start. Each one comes with chance $q$, regardless of the others. An occupied place is worth $v$. Refusing somebody at the start costs $c$.

::: teorema How long it pays to sell one more
With $n$ entries sold for $E$ places, selling one more improves the expected result as long as the chance that $E$ or more of those $n$ turn up is at most $v/(v+c)$.
:::

::: demonstracao
The new entry changes something only if the person comes, which has chance $q$. If fewer than $E$ of the others come, they fill a place that would be empty: a gain of $v$. If $E$ or more come, there is one more refusal: a cost of $c$. Let $P$ be the chance of the second case. The expected change is $q[(1-P)v-Pc]$, which isn't negative when $P\le v/(v+c)$. Since $P$ grows with $n$, past that point it never pays to start selling again.
:::

```python rodar
from math import comb


def full(sold, places, shows):
    return sum(
        comb(sold, k) * shows**k * (1 - shows) ** (sold - k) for k in range(places, sold + 1)
    )


def limit(places, shows, value, cost):
    n = places
    while full(n, places, shows) <= value / (value + cost):
        n += 1
    return n


print("cost of refusing / value of a place   sell (of 100)")
for cost in (1, 4, 20, 100):
    print(f"{cost:35}{limit(100, 0.9, 1, cost):16}")
```

With 10% of absences, selling 104 out of 100 pays even if a refusal costs a hundred times the value of the place. That changes the technical discussion. If the organisers **already** accept selling 104, the free copies' error of 3, with an exchange every 15 requests, fits within the margin, and the conversation between nodes is no longer needed.

The sum has a hole, and it is an ethical one. The $c$ is estimated by whoever refuses, not by the person who travelled to run and was left on the pavement. Nor are absences independent: a rainy day changes them all together. And there are places where the right number is zero: a hospital bed, a vaccine, the last bus of the night. The difference between an error and a policy is that the policy was **decided, written down and told** to whoever enters.

## The rehearsal the cases ask for
The cases above have something in common: the flaw was already there, and nobody had seen it. The script below fits into one day, with an invented load, a month before the opening. Each row comes from a case.

| Provoke | Observe | Where it came from |
|---|---|---|
| Switch off one node at the peak | Time until sales resume; places lost | The lesson's rehearsal |
| Switch off both | Time to read everything from the database; what the screen says | The lesson's rehearsal |
| Cut the network between the nodes, without switching any off | Do both go on selling? | Hazelcast and Redis |
| Switch everything back on at once | Does the request for a full copy bring down whoever is standing? | Twilio |
| Start the application without the memory | Does it start and warn, or hang? | GitHub |
| Stop the saves to the database for ten minutes | What piles up, and what happens at the limit | The vendor's documentation |

Note the time of each one and who had to act. If the same person appears in every row, they too are a common cause.

## The person is the one who finds out
The maximum loss of 29 entries was signed by Ilse. Caetano signed nothing. He saw "confirmed".

In Brazil, that screen carries weight. The Consumer Protection Code (Código de Defesa do Consumidor) says that sufficiently precise information about the service offered **binds** the supplier and forms part of the contract. If the supplier refuses to comply, the consumer chooses between demanding fulfilment, accepting an equivalent service or undoing the contract, with the return of what was paid, adjusted for inflation, and damages [@cdc, arts. 30 and 35]. The code speaks of offer, presentation and advertising. Whether the lost screen falls within that in a particular case is a question for a lawyer, not for the technology team.

The design can make life better for whoever loses out. Four precautions fit into the first version:

- the confirmation screen and e-mail carry a **code the organisers can check** without the database, signed by the system;
- the text tells the truth: "received" before the copy, "confirmed" after it;
- the organisers set aside places for the worst case and say how many;
- whoever lost their entry does **not** have to prove their honesty to be helped.

The last one is a choice about power. A system that loses the record and asks the person for proof passes on to them the cost of a decision they didn't take. Those with more time, more schooling and a phone that keeps screenshots defend themselves better. Those who entered on a borrowed phone don't.

## The loss was approved in money by people who do not receive it
"Maximum loss: 59 payments, or £236." The sentence was in the decision record for a city's on-street parking, signed by technology and by finance. It is everything this lesson asks for: a number, an owner and a date. And it went wrong. The city, the people and the numbers in this scene are fictional.

The driver pays £4 in the app, memory answers "paid", and the database receives batches of 60. One Tuesday, the node went down with 47 payments pending. The city's loss: £188. Over the next two hours, wardens walked the streets, checked the database and issued 40 fines of £200. Nine were for people who had paid.

Rosália, a courier, was one of the nine. She showed the screen that said "paid". The appeal form asked for proof **from the system**, the same one that had lost the record.

### The same batch, at each desk's price
Nilce handles the appeals. She was not in the meeting about the batch and learned of the failure from her queue. The sum she took to Josué, in technology, uses the formula for the cheapest batch, with 2.4 million payments a year, £0.002 per write and three failures.

To finance, a lost payment costs £4. To the city as a whole, one in five becomes a fine, with £200 for the driver and £45 of work on the appeal: $4 + 0.2 \times 245 = 53$ pounds.

| Batch | Cost per year, if each loss is worth £4 | If it is worth £53 |
|---|---|---|
| 60 (in use) | £434 | £4,771 |
| 28 | **£333** | £2,318 |
| 8 | £642 | **£1,157** |

Moving from 60 to 8 costs £520 more in writes, per year. The amount is small, and that is why the scene is uncomfortable: nobody chose to hurt Rosália in order to save £520. The question "what is a lost one worth?" was put to the people who answered for revenue.

None of the three was careless. Josué wrote the loss as a number, which few people do. Plínio, in finance, approved what was his to approve. And Nilce had not complained before because those appeals arrived mixed with the ones from people who really had not paid.

### Who carries the doubt
The smaller batch shrinks the problem and does not remove it: up to seven payments still vanish in each failure. What remains to be decided is whom to believe.

**Cancelling every fine in the failure window** protects the nine people and forgives the other 31. That is £6,200 per failure, in a city where some people pay every day. **Asking each person for proof** keeps the revenue and selects by patience: those with time appeal. Plínio defends the second, Nilce the first, and both have an argument about fairness.

Josué points out that one record does not depend on memory: the card operator's. Checked the next day, it finds seven of the nine. The other two had used credit stored in the app itself. The rule that came out: after each failure, the team checks with the operator **before** the fine is sent; for whatever is left, the word of the person who declares they paid is accepted. The price is one of Josué's mornings per failure, three more days for every fine in that window and a few false declarations that nobody will ever find. Plínio accepted with a limit: if they pass ten in a month, the rule comes back to the table.

::: exercicio Who was missing from the signatures
A hospital adopts memory with write-behind for inpatient meal orders. The record says: "maximum loss of 19 orders, £380". Write the message asking for a third signature, in up to six sentences.
:::
::: solucao
One version: "Before we release, the record is missing a line. The £380 is the cost of the food. If the lost order is for a restricted diet, the cost is different, and I do not know what it is. I would like nutrition to answer two things: what happens in the room when an order vanishes, and how long it takes someone to notice. If the answer changes the value per order, I will redo the batch sum. Until then, I suggest writing restricted diets to the database before answering, which slows those screens by about a tenth of a second."

**Marking, from 0 to 5.** Says whose cost is on the paper (1). Names who suffers the loss and did not sign (1). Asks a question whose answer can change the batch (2). Proposes a temporary protection, with its price (1). Marks are lost for treating the figure in pounds as bad faith.
:::

### What the research allows us to say
It is tempting to conclude that people take more risk when the risk belongs to others. The meta-analysis by Eleanor Batteux, Eamonn Ferguson and Richard Tunney, with 49 studies, found no difference overall. When the options were losses, participants were even **more** cautious on another person's behalf [@batteux2019].

The result removes the villain from the story and points somewhere else. In those studies, whoever decides knows there is another person at the far end. In the parking record she did not appear: there were "59 payments". That her absence from the paper explains the mistake is this lesson's inference, and not a finding of the study.

**One step up.** A principal adds a column to the record: "what it costs the person who loses, and who from that area signed". A director finds her own handwriting in the problem. She was the one who asked for decisions with one signature from technology and one from finance, to move quickly. They moved. The cost that belonged to neither ended up in Nilce's queue, with no number and no owner.

## When not to use it
Bringing the sums and the cases together, these questions come before the tool. The table is the lesson's.

| Question | If the answer is | Then |
|---|---|---|
| Has the present database been measured with the right index and group commit? | No | Measure first |
| Does the peak fit on one machine with a sequential log? | Yes | One machine and a reserve |
| Will people accept waiting in a visible queue? | Yes | A queue at the entrance |
| Do the decisions fit inside one key? | No | Another style |
| Does anybody sign for the maximum loss? | No | Save before answering |
| Has the team rehearsed bringing everything up from zero? | No | Rehearse before the day |

The style stands when the peak is short, the hot data is small, the decisions fit into slices and the loss has an owner. That is four conditions at the same time.

# agora
## Exercises with solutions

::: exercicio Warm-up: which trigger fires
A grid saves to the database every 100 operations or every 2 seconds, whichever comes first. How many operations may be at risk, in the worst case, with arrivals of 5, 50 and 500 a second? Suppose the database keeps up.
:::

::: solucao
In 2 seconds, 10, 100 and 1,000 arrive.

At 5 a second, the clock fires first, and up to **10** are at risk. At 50, the two fire together, and the maximum is **99 or 100**, depending on which one counts the last. At 500, the count fires every 0.2 seconds, and the maximum is **99**.

The risk in operations hardly goes beyond 100. The risk in **time** varies a great deal: up to 2 seconds of sales in the quiet hour, 0.2 at the peak. If the business speaks of "minutes of sales lost", the peak is the best moment to crash; if it speaks of people, it is the worst.
:::

::: exercicio The price hidden in a choice
A team chose a batch of 200. There are 10 million records a year, 0.002 pounds per save and three crashes a year that wipe the memory. What value does that choice give to each lost record? What would you do with the result?
:::

::: solucao
The optimal batch satisfies $b^2=2aN/(fp)$, from which $p=2aN/(fb^2)$. That is $2\times0.002\times10^7=40{,}000$, divided by $3\times40{,}000=120{,}000$: **33 pence**.

Whoever chose 200 acted as if sorting out a lost record cost 33 pence. For a sensor reading, that may even be too much. For a purchase order, it is absurd: a five-minute phone call already costs more. Take the number to the people who deal with customers and ask what it really costs. At 20 pounds, the optimum would be $\sqrt{40{,}000/60}\approx26$.
:::

::: exercicio Which rule needs an owner
A community library keeps in the memory of three nodes: (a) the total visits of the day; (b) at most three books per person; (c) each copy of a book is with one person only; (d) the list of titles people want; (e) the balance of fines, which accepts only payments. Which can be decided at any node? Choose the key for the others.
:::

::: solucao
**(a)** Any node. Each one counts its own, and the sum is valid.

**(b)** Needs an owner. Two nodes that each see two books on loan both accept one more, and the merge gives four. The key is the **person**.

**(c)** Needs an owner. It is the last place all over again. The key is the **copy of the book**.

**(d)** Any node, if the list only grows. If a title can be removed, two nodes may disagree about what left, and the merging rule has to be chosen. The lesson [aula:crdt] shows how.

**(e)** It depends on the rule. Adding payments in any order is safe. If there is "the balance can't go negative", two payments of the full amount, at different nodes, break the rule.

The conflict lies between (b) and (c): a loan touches the person **and** the copy, which have different owners. One way out is the quota: each person receives three tokens, kept at their node. Asking for a book uses up the token first and reserves the copy afterwards. If the copy has already gone, the token comes back. There may be a temporary refusal, and never four books.
:::

::: exercicio Proof: giving back without inventing
Add cancellation to the quota policy: whoever withdraws gives the place back to the node where they cancelled, which may not be the one that sold it. Prove that the total of active entries never exceeds $E$. Which assumption is indispensable?
:::

::: solucao
Let $S$ be the sum of the quotas, the places in transit and the **active** entries. A cancellation takes 1 from the active ones and adds 1 to the node's quota: $S$ doesn't change. The other steps have already been checked. So $S\le E$, and the active ones, which are a non-negative term, don't exceed $E$.

The indispensable assumption is that each entry is cancelled **once only**. If the person presses the button twice and two nodes accept, the active ones fall by 1 and the quotas rise by 2: $S$ grows, and the proof collapses. So the cancellation needs an owner, which is the entry. The sale did without a conversation, and the giving back brought it in again.
:::

::: exercicio When the node comes back
Three nodes share 9,000 requests a minute. Each can take 4,000. One goes down. What happens? And if there were four identical nodes? The failed node returns in two minutes, and has to receive back a third of the data from the other two. What care does that need?
:::

::: solucao
With three, each did 3,000, 75% of capacity. Without one, the two that remain receive 4,500 each, above 4,000. That leaves 1,000 requests a minute unserved, and the queue grows. The data is safe, and the service isn't.

With four, each did 2,250. Without one, it is 3,000 each: 75%. It works.

On the return, the two survivors are already above their limit, and sending data uses up their processor time. It is the Twilio case in miniature. The care needed is **not to give back at the peak**: the node comes back empty, stays out, and redistribution happens when the load falls. If it has to be sooner, limit the rate of sending, as the study with B2W's data did.
:::

::: exercicio Qualifying level: the vaccine and the queue
A fictional town is going to open bookings for a vaccine: 60,000 doses at 40 health centres. 50,000 people are expected to try in the first ten minutes, with 60% of the requests for five centres. The present database saves a transaction in 20 milliseconds fixed plus 2 per row. The law demands that no confirmed booking be lost. The town hall has two technology staff. A vendor offers an in-memory grid with three nodes, saving later every 5 seconds, and says that "the data is safe in three copies".

Make a recommendation. Show the sums, answer the vendor and say what would change your mind. Invented numbers.
:::

::: solucao
**Pace.** That is 50,000 in 600 seconds, 83 a second on average. The beginning is stronger: suppose three times that, **250 a second**, and write down that it is a supposition.

**The database as it is.** One transaction per request takes 22 milliseconds: 45 a second. It doesn't even handle the average.

**The database with group commit.** With $\lambda=0.25$ per millisecond, $\lambda r=0.5$, and the group at equilibrium is $0.25\times20/(1-0.5)=10$. Each group takes 40 milliseconds, and a person generally waits less than 100. The absolute limit is $\lambda r=1$, or 500 a second: twice the supposed peak. **It copes, and nothing confirmed is lost.**

**Answer to the vendor.** Three copies in memory protect against the loss of one machine. They don't protect against a power cut, a faulty update applied to all three, or a mistaken restart. Up to 5 seconds of bookings, 1,250 people at the peak, would exist only there. The requirement is "none", not "few". Ask: are the three in different buildings? Who can restart all three? What happens if the saves to the database stop?

**The key.** The dose belongs to a centre and a time. Five centres receive 60% of the requests, but the decision is per **time slot**, and there are many at each centre. The contention spreads out. A uniqueness constraint in the database settles the last slots.

**Recommendation.** The present database with group commit; reading of free slots from a cache, valid for a few seconds, with a notice that the slot may have gone; a visible queue at the entrance, in case the peak goes beyond the supposition. Two people can run that.

**What would change the choice.** A load test in which the time per row were 6 milliseconds, not 2: $\lambda r$ would go past 1. Or a requirement to go on booking with the database out of action.

**Who is left out.** Ten minutes in which everything sells out reward those who have fast internet and are free at that hour. Setting doses aside for the telephone and the counter is a public health decision. No architecture replaces it, and the technical team is the first to see that it is missing.

**How to mark it.** Sums for the two ways of saving: 3 points. Seeing that the requirement rules out answering before saving: 3. Questions to the vendor about common cause: 2. A condition that would reverse the choice: 1. Who is left out: 1. A solution with an in-memory grid also gets full marks if it saves durably to disk before answering and shows who runs it.
:::

## A decision record, filled in
The race's case, with what this lesson has added. Copy the form and change the content.

- **Decision.** Two nodes in memory, with a copy before the answer; database every 30 entries or 2 seconds.
- **What was compared.** One save per entry, a queue at the entrance, group commit before the answer. The last won on the sums and was turned down only because the organisers demand to go on selling with the database out of action for up to ten minutes.
- **Maximum loss.** 29 entries with the database up to date. With the database stopped for ten minutes, everything that came in during that time. Approved by Ilse, as a number, with a date.
- **What the two nodes have in common.** Nothing in power or rack. The same version of the system and the same person on call. The second was accepted; the first changes: one node is updated a day after the other.
- **Owner of the place.** The race. The 10 km is divided into four quotas.
- **With no known balance.** The system doesn't sell and doesn't say "sold out". It says "we are checking".
- **Rehearsal.** Six provoked failures, a month before. Times noted.
- **When to review.** If the new database saves 12,000 rows a minute, or if the demand to sell with the database stopped falls away.

## A small research plan
**Question.** In systems that answer before saving to the database, does the maximum loss the team declares match the one measured in a crash provoked at the peak?

**Method.** Invite ten to fifteen teams. Each writes down, beforehand, the maximum loss and the return time it expects. Then, in a test environment, a known and numbered load is applied, and the nodes are switched off at three random moments. Count the missing numbers.

**Data.** The difference between declared and measured, in records and in seconds, and the explanation the team gives afterwards.

**Threats to validity.** Those who agree to take part tend to trust their own system. The test load doesn't imitate the real one. And the team may adjust everything the day before; so record the configuration before the invitation.

**What would change practice.** If the measured loss goes beyond the declared one in a good share of the cases, the maximum loss figure should always come with the date of the last rehearsal, or not be accepted.

# lembrar
## What is under debate
**A log on disk or a copy on another machine?** In 2007 Stonebraker and colleagues argued that, with copies, the permanent log on disk is no longer needed and only gets in the way [@stonebraker2007, p. 1152-1153]. Wenting Zheng and colleagues replied in practice in 2014: even replicated databases have to write to disk to survive **correlated** failures. Their system logged everything and delivered 8.76 million transactions a second, against 10.83 with no log at all [@zheng2014, p. 465 and 472]. That is 19% less, not 82 times. The second result uses fast disks in parallel, which the first didn't have. With present equipment, this lesson's position is that giving up the disk demands a measured justification.

**Log what was asked or what resulted?** Nirmesh Malviya and colleagues showed that logging only the command yields 1.5 times more transactions than logging the changes in detail, and that the return after a crash is slower, because everything has to be executed again [@malviya2014]. They argue that, with copies covering the absence, the speed of the return matters less. The group in Ceará disagrees with the weight given to that: copies fail too, and they are expensive [@araujo2022, p. 21]. Both positions depend on how much you trust the independence of the copies.

**Distribute, or make the most of one machine?** The LMAX case and the grids answer the same peak with opposite designs. We found no independent comparison of the two on the same problem, in the searches for this lesson, with the cost of operation alongside.

## Open problems
**Dividing quotas well.** Bailis and colleagues point to adapting O'Neil's method of setting aside as a promising direction for work [@bailis2014, p. 12 of the extended version]. How much to give each node, and when to ask for it back, depends on forecasting the demand at each. *How to investigate:* use real records of ticket sales, compare equal, proportional and forecast division, and count trips and stuck places. *Threat:* sales records don't show who gave up in the queue.

**Choosing the length of the silence.** The detector has to tell the slow machine from the dead one, and the cost of each error changes during the day. At the peak, a minute's stop costs thousands of people; in the small hours, almost nothing. *How to investigate:* record the signals of a real cluster for a month, replay them in simulation with several limits and add up the cost of unnecessary changes and of delays. *Threat:* a quiet month doesn't contain the long pause that matters.

**Growing when the peak gives no warning.** The study with B2W left stock out because its load is irregular, and suggests that other models might suit it [@taft2018, p. 213]. *How to investigate:* compare keeping fixed slack, forecasting and dividing only the hot key, with the same irregular load. *Threat:* a load generated by a program reproduces the irregularity you imagined.

**Finding the common cause before the crash.** The 2013 and 2016 cases had copies well separated by the known criterion and together by one that nobody listed. *How to investigate:* gather public accounts of failures that took out every copy and classify what the copies had in common. *Threat:* only what became visible gets published, and the cause told is the one the company chose to tell.

## What would change this lesson's conclusion
The lesson treats space-based as the answer to a narrow situation: a short peak, small hot data, decisions that fit into one key and a loss that somebody signs for. And it suggests comparing it first with group commit and with a single machine.

Three findings would weigh against it. Measurements from production showing that ordinary teams run these grids with fewer incidents than they run a well-tuned database. A way of storing data as fast as memory and as durable as disk, which would erase the loss window and the dilemma. Or a cheap way to guarantee independence between copies, which would turn the 37% into a memory.

Until then, the interview question still belongs to the business, and has two parts. **How much are you willing to lose?** And: **who tells the person?**
