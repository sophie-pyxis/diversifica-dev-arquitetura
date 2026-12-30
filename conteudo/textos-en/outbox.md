# ideia
## Four promises, and only four
The name *outbox* comes from the out-tray on office desks. The pattern can be described by what it promises, and the list is shorter than people usually say.

::: definicao Transactional outbox
A service saves, in the same transaction as the fact, a row describing the notice. A separate **relay** reads those rows and delivers them to a channel. The design is correct when four properties hold:

1. **No invention.** If a notice reaches the channel, the matching fact was committed.
2. **No forgetting.** If the fact was committed and the relay goes back to work, the notice ends up reaching the channel.
3. **Identity.** Every copy of the same notice carries the same number.
4. **Declared order.** The design says for which notices the order is kept, and under what condition.
:::

**What was left out** matters as much as what is in. There is no promise of a deadline, of a single delivery, or that the consumer did anything useful. The first two properties are of different kinds. "No invention" is a *safety* property: if it is broken, you can point at the instant. "No forgetting" is about *progress*: at any instant, a missing notice may still arrive. So the first is tested with examples, and the second needs a clock. An outbox with rows pending for three hours has broken nothing on paper. In practice it is broken, and only someone measuring the age of the oldest row finds out.

## A database idea that changed address
The pattern became known with microservices, but the idea is older. In December 1995, Jim Gray wrote a note called "queues are databases". The argument: a queue needs durability, recovery, security and queries, and a database already has all of that, so the queue should be built on top of it. He also listed what databases would need to improve. Taking from the queue under full isolation forces one removal at a time, and the way out is a lock that *skips* busy records and takes the first free one [@gray1995, p. 6]. Keep that sentence in mind, because it returns as a PostgreSQL command further on.

In 2007, Pat Helland arrived from another side. If each part of the system has its own transaction, messages between parts will be repeated, and the receiver has to remember what it has already processed. He suggests keeping that memory per partner, in something he calls an *activity* [@helland2007, p. 135]. It is the consumer's side, which the name outbox leaves hidden.

Chris Richardson gave the whole the form taught today, with a name, forces, benefits and issues [@richardson]. And Kleppmann, Beresford and Svingen proposed the most radical version: instead of saving to the database and deriving the notice, write *first* to a log and derive the database from it [@kleppmann2019, p. 45].

| Author | Where the fact is born | Who derives from whom |
|---|---|---|
| Gray, 1995 | in the database, which is also the queue | nobody: it is a single system |
| Helland, 2007 | in the entity that decides | each partner keeps what it has received |
| Richardson | in the service's database | the queue derives from the database |
| Kleppmann and others, 2019 | in the log | the database and the rest derive from the log |

The choice has a practical consequence. In Richardson's version, the service reads what it has saved a moment ago, because the database is its own. In the log version, the service's own database may lag behind. The outbox is popular because it changes little of what the team already knows how to do.

## Neighbours that look the same
**Change data capture (CDC)** reads the database log and publishes every change to a table. It is a way of *transporting*. The outbox is a way of *writing*. The two combine, and the part "Line by line" shows how.

**Event sourcing** keeps the events as the main state. In the outbox, the row is a notice about the state and can be deleted once delivered.

**An audit table** also receives one row per fact, in the same transaction. It is there to be read by people, years later. Using one in the role of the other brings conflict: the audit can't be cleared, and the outbox has to be.

**A trigger that notes changes.** The database can copy each change into a table of changes, without the application taking part. Kleppmann describes it as a way of doing change data capture, fragile and heavy, and prefers reading the log, which also suffers when the shape of the tables changes [@kleppmann2017, p. 455]. The resulting table looks like an outbox, and the difference, in this lesson's reading, is what each one knows. The trigger never forgets a path in the code, and sees only columns. The application knows it was a refund, and may forget to say so.

# imagine
The out-tray gets the single gesture right: registering and leaving the letter there is one movement. It is also right about the messenger who doesn't know whether she has delivered and, when in doubt, delivers again.

It hides the order. In a real tray, the letter underneath arrived earlier. In a database with several writes at once, a letter with a lower number may *appear* in the tray after another with a higher number, because the person who wrote it was slow to let go. The messenger who notes "I have taken everything up to number 2" will never come back for number 1.

And it hides the size. A full tray can be seen from across the room. A table with two million pending rows looks the same as an empty one to anyone who doesn't ask.

# preveja
## Why so many people answer "one"
The answer "one message" is natural, because the relay *worked*: it ran twice and, the second time, it finished. What the guess overlooks is that the relay also performs a dual write. It publishes to one system and marks in another. The problem from the previous lesson hasn't gone; it has moved, and in its new place one of its two faults is tolerable.

The program examines every combination of crashes for the two possible orders. Each attempt may crash before the first step or between the two, and the last one finishes.

```python rodar
from itertools import product


def deliveries(order, crashes):
    published, marked = 0, False
    for crash in crashes:
        if marked:
            break
        for done, step in enumerate(order):
            if crash == done:
                break
            if step == "publish":
                published += 1
            else:
                marked = True
    return published


for order in [("publish", "mark"), ("mark", "publish")]:
    print(" and then ".join(order))
    for most in range(4):
        seen = set()
        for crashes in product([0, 1], repeat=most):
            seen.add(deliveries(order, [*crashes, None]))
        print(f"  up to {most} crashes: possible deliveries {sorted(seen)}")
```

Read the two halves as two contracts. Publishing before marking never gives zero and has no ceiling: each crash may add a copy. Marking before publishing never goes above one and may give zero. No line appears in which 1 is the only possible result, except when there is no crash.

Notice the "no ceiling". Whoever designs the consumer to withstand *one* repeat has built something that fails on the third delivery. Recognising a repeat has to be a property of the consumer, not a count.

## The guess of those who already know the pattern
There is a second, subtler mistake: "if I mark a whole batch at once, repeats are rare". Rare, yes; small, no. Batch marking saves transactions, and the price of a crash is repeating everything that went out since the last mark. The example carries six payments in batches of four and crashes after publishing three.

```python rodar
import sqlite3

database = sqlite3.connect(":memory:")
database.executescript("""
create table payments (id text primary key, amount integer);
create table outbox (n integer primary key, account text, fact text, sent integer default 0);
create index pending on outbox (n) where sent = 0;
""")


def pay(id, account, amount):
    with database:
        database.execute("insert into payments values (?, ?)", (id, amount))
        database.execute(
            "insert into outbox (account, fact) values (?, ?)", (account, f"{id} paid")
        )


def carry(batch, crash_after=None):
    rows = database.execute(
        "select n, account, fact from outbox where sent = 0 order by n limit ?", (batch,)
    ).fetchall()
    for done, row in enumerate(rows):
        if done == crash_after:
            return
        queue.append(row)
    with database:
        database.executemany("update outbox set sent = 1 where n = ?", [(n,) for n, _, _ in rows])


queue = []
for i in range(1, 7):
    pay(f"p{i}", f"c{i % 2}", 100)
carry(4, crash_after=3)
carry(4)
carry(4)
numbers = [n for n, _, _ in queue]
print("Numbers in the queue:", numbers)
print("Repeated:", len(numbers) - len(set(numbers)), "Missing:", 6 - len(set(numbers)))
```

Three repeated, none lost. With a batch of 500, a crash at the worst point repeats 500. Wormhole, the Facebook system that published changes read from the database logs, made the same choice at large scale: each consumer's position was saved every 30 seconds, which cost a tiny fraction of the traffic, and on recovery the messages after the last saved position could arrive again [@sharma2015, p. 356]. Repeating a lot, once in a while, was judged better than taking notes all the time.

# rodar
## How long the notice waits
Delay is the pattern's most visible price. With a periodic read every $T$ seconds, a fact committed at any instant waits for the next read. If the instant has no relation to the relay's clock, the wait is uniform between 0 and $T$. The mean is $T/2$ and the worst case is $T$, plus the time to publish.

Reducing $T$ costs reads, and many of them find nothing. With independent arrivals at a rate $\lambda$, the chance of an empty cycle is $e^{-\lambda T}$. The program compares cycles under a light load, 2 facts per second.

```python rodar
import random


def simulate():
    draw = random.Random(5)
    print("cycle  mean   p99      reads/day   empty")
    for cycle in [0.1, 0.5, 1.0, 5.0]:
        t, waits, useful = 0.0, [], set()
        while t < 20_000:
            t += draw.expovariate(2)
            turn = int(t / cycle) + 1
            waits.append(turn * cycle - t)
            useful.add(turn)
        waits.sort()
        passes = int(20_000 / cycle)
        print(
            f"{cycle:4.1f}  {sum(waits) / len(waits):5.2f}  {waits[int(len(waits) * 0.99)]:4.2f}"
            f"  {86_400 / cycle:12,.0f}  {1 - len(useful) / passes:6.1%}"
        )


simulate()
```

With a 0.1 second cycle, more than eight in every ten reads are useless. With a 5 second cycle, none is, and the notice waits 2.5 seconds on average. The authors of Wormhole described this dilemma to justify reading the log: a long interval delivers stale data, a short one disturbs the database's main workload [@sharma2015, p. 351].

A middle way takes advantage of an asymmetry. The short cycle is useless only when there is nothing to carry. So the relay can sleep little after finding rows and sleep longer after each empty read, up to a ceiling. Many databases also offer a "something new" signal that wakes the relay. The signal may be lost, so the periodic read stays underneath, further apart. The signal improves the delay; the table guarantees the delivery.

## When the queue comes back
The outbox decouples the service from the queue: the queue goes down, and payments carry on. That moves the problem to the moment of return. If the queue was away for $D$ seconds, with arrivals at $\lambda$, then $\lambda D$ rows pile up. If the relay carries up to $\mu$ rows per second, and new ones keep arriving, the surplus that eats into the backlog is $\mu - \lambda$:

$$ t_{\text{clear}} = \frac{\lambda D}{\mu - \lambda} $$

```python rodar
ARRIVE = 40
for capacity in [50, 100, 200, 400]:
    outage = 30 * 60
    backlog = ARRIVE * outage
    recovery = backlog / (capacity - ARRIVE)
    print(f"{capacity:3}/s: {backlog:,} rows waiting, {recovery / 60:5.1f} min to clear")
```

The outage lasted 30 minutes in every case. A relay sized with 25% to spare takes two hours to get back to normal. With five times the load, 7.5 minutes. The spare capacity doesn't show on any ordinary day's chart, which is why it is often cut.

```svg alt="Chart of pending rows over time. The backlog climbs to 72 thousand during the 30 minute outage. Then it falls: at 200 per second it clears in 7.5 minutes; at 100 per second, in 20 minutes; at 50 per second it is still high at the end of the chart" legenda="The climb is the same for all. The descent depends only on the relay's spare capacity. The dashed line, at 50 per second, takes two hours and leaves the chart."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M40 30V200H385" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="40" y="200" width="150" height="8" fill="#fb8b8b"/><text x="115" y="226" font-size="15" fill="#fb8b8b" text-anchor="middle">queue down: 30 min</text><path d="M40 200L190 60" fill="none" stroke="#e6edf3" stroke-width="3"/><path d="M190 60L227.5 200" fill="none" stroke="#34d399" stroke-width="3"/><path d="M190 60L290 200" fill="none" stroke="#facc15" stroke-width="3"/><path d="M190 60L380 104.300" fill="none" stroke="#f472b6" stroke-width="3" stroke-dasharray="7 5"/><circle cx="190" cy="60" r="5" fill="#e6edf3"/><text x="182" y="50" font-size="15" fill="#e6edf3" text-anchor="end">72,000 rows</text><text x="383" y="62" font-size="15" fill="#f472b6" text-anchor="end">50/s: 120 min</text><text x="268" y="150" font-size="15" fill="#facc15">100/s: 20 min</text><text x="216" y="246" font-size="15" fill="#34d399">200/s: 7.5 min</text><path d="M227 206V230" stroke="#34d399" stroke-width="1.5"/></svg>
```

There is a second effect on return. The consumers receive in minutes what they would have received in half an hour. If they are slower than the relay, the backlog only changes tables. And if they take so long that the queue gives up waiting and delivers again, the work *grows* at the very moment capacity is short. Bronson and colleagues call it a metastable failure when the initial cause goes away and the system stays stuck, fed by an effect such as this; the way out usually means reducing the load or changing the retry policy [@bronson2021]. A speed limit in the relay, adjustable in operation, is cheap to build beforehand and hard to improvise in the middle of the trouble.

## What to measure
Two measurements say almost everything, and neither is "the relay is up". The **pending count** shows the size of the problem. The **age of the oldest row** shows whether there is one. The table below is a snapshot at 9:10.

```sql rodar
create table outbox (n integer, account varchar, fact varchar, created timestamp, sent timestamp);
insert into outbox values
  (1, 'c1', 'paid',     '2026-12-26 09:00:00', '2026-12-26 09:00:01'),
  (2, 'c2', 'paid',     '2026-12-26 09:00:03', '2026-12-26 09:00:04'),
  (3, 'c1', 'refund',  '2026-12-26 09:00:05', null),
  (4, 'c3', 'paid',     '2026-12-26 09:07:00', null),
  (5, 'c2', 'paid',     '2026-12-26 09:09:58', null);
select count(*) as pending,
       date_diff('second', min(created), timestamp '2026-12-26 09:10:00') as age_of_oldest_s,
       count(distinct account) as accounts_waiting
from outbox where sent is null;
```

Three pending looks like little. The oldest is almost ten minutes old, in a design that promises one second. And they are three different accounts, which rules out a single faulty account. The process may well have been running, with no error in the log, stuck on a row it can't publish.

## What happened in production
Public measurements of this pattern are rare. One of them is in a bachelor's thesis from Tallinn University of Technology, from 2023, carried out on an online casino platform. Stanislav Matšel chose the outbox read from the PostgreSQL log, with Debezium and Kafka, and followed nine days of operation. The final count in the table, 12,088,969 rows, matched the count of published records. The average was 14.52 records per second, with peaks of 45 [@matsel2023, p. 34-36].

The value of the thesis also lies in the problems it reports. The connector advanced its position only when something changed in the table it followed. With activity in other tables on the same server, the database kept its log without limit. The remedy was a heartbeat table, updated every minute. And the outbox table grew for ever, until it gained a routine that keeps one week [@matsel2023, p. 29-30].

::: limite What that number proves
Equal counts show that there was no *net* loss in the period. They don't show the absence of repeats that cancel out, don't measure end-to-end delay and don't include, in the account given, a provoked crash. It is one case, in one company, told by the person who built the solution. It works as proof of feasibility and as a list of precautions. It doesn't support the claim that the pattern "loses no messages" in general; what supports that is the transaction argument.
:::

# linhas
## Why "exactly once" doesn't fit in the relay
The simulation suggested that neither order always gives 1. We still have to show that no other trick inside the relay does.

::: teorema The relay's limit
A relay reads the database, publishes to a channel and writes to the database. Publishing and writing are separate steps. It may crash at any point and, on returning, knows only the content of the database. Then no deterministic relay guarantees exactly one publication of each notice in every execution.
:::

::: demonstracao
Suppose there is one. Consider the execution with no crashes for a single notice. It contains exactly one publication. Compare two histories:

- In $H_1$, the relay crashes immediately before publishing.
- In $H_2$, it crashes immediately after publishing.

The only step separating the two is the publication, which doesn't change the database. So the database has the same content in $H_1$ and in $H_2$. On returning, with no further crashes, the relay does the same thing in both, because it is deterministic and knows only the database. Let $k$ be the number of publications it makes after returning. The total is $k$ in $H_1$ and $k + 1$ in $H_2$. The two can't both be 1.
:::

```svg alt="Two timelines. In history 1 the crash comes before publishing. In history 2 the crash comes after publishing. At the end of both, the database shows the same pending row, and the returning relay has no way of knowing which history it is in" legenda="Read each line from left to right. The channel ended up different, but the relay sees only the box on the right, which is the same in both histories."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="14" y="30" font-size="16" fill="#e6edf3" font-weight="700">History 1</text><path d="M14 74H236" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="30" cy="74" r="7" fill="#6aaeff"/><text x="30" y="102" font-size="15" fill="#a9b7c6" text-anchor="middle">reads</text><path d="M91 63L113 85M113 63L91 85" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><text x="102" y="52" font-size="15" fill="#fb8b8b" text-anchor="middle">crash</text><circle cx="180" cy="74" r="7" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 3"/><text x="180" y="102" font-size="15" fill="#a9b7c6" text-anchor="middle">not published</text><text x="14" y="148" font-size="16" fill="#e6edf3" font-weight="700">History 2</text><path d="M14 192H236" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="30" cy="192" r="7" fill="#6aaeff"/><text x="30" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">reads</text><circle cx="110" cy="192" r="7" fill="#34d399"/><text x="110" y="220" font-size="15" fill="#34d399" text-anchor="middle">published</text><path d="M174 181L196 203M196 181L174 203" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><text x="185" y="170" font-size="15" fill="#fb8b8b" text-anchor="middle">crash</text><rect x="252" y="42" width="134" height="64" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="319" y="69" font-size="15" fill="#e6edf3" text-anchor="middle">database: row 1</text><text x="319" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">pending</text><rect x="252" y="160" width="134" height="64" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="319" y="187" font-size="15" fill="#e6edf3" text-anchor="middle">database: row 1</text><text x="319" y="209" font-size="15" fill="#e6edf3" text-anchor="middle">pending</text><text x="319" y="140" font-size="20" fill="#facc15" text-anchor="middle" font-weight="700">the same</text></svg>
```

**Where the proof leaves doors open.** It uses three hypotheses, and each points to a way through. If the channel *answers* whether it already holds notice number 1, the returning relay knows more than the database. If the channel *discards* copies with the same number, the second publication has no effect. If the receiver discards them, likewise. All three ways use the same part: the identity of the notice. The theorem doesn't say that a single effect is impossible. It says that it can't be obtained *only* in the relay.

## The consumer, seen along every path
The lesson's repair saves the number and the points in the same transaction. Is the "same transaction" really necessary? Instead of trusting examples, we can list every state of the whole system: fact, mark, messages in transit, the consumer's memory and the effect, with up to two crashes, in the relay or between the consumer's writes.

```python rodar
from collections import deque


def neighbours(e, consumer):
    fact, mark, channel, noted, effect, crashes = e
    if not fact:
        yield (1, mark, channel, noted, effect, crashes)
    if fact and not mark and channel < 2:
        yield (fact, 1, channel + 1, noted, effect, crashes)
        if crashes:
            yield (fact, 0, channel + 1, noted, effect, crashes - 1)
    if channel and consumer == "no memory":
        yield (fact, mark, channel - 1, noted, effect + 1, crashes)
    if channel and consumer != "no memory":
        if noted:
            yield (fact, mark, channel - 1, noted, effect, crashes)
        else:
            yield (fact, mark, channel - 1, 1, effect + 1, crashes)
    if channel and consumer == "separate memory" and not noted and crashes:
        yield (fact, mark, channel, 1, effect, crashes - 1)


def walk():
    for consumer in ["no memory", "separate memory", "memory together"]:
        start = (0, 0, 0, 0, 0, 2)
        seen, queue = {start}, deque([start])
        endings = set()
        while queue:
            e = queue.popleft()
            following = list(neighbours(e, consumer))
            if e[1] and not e[2]:
                endings.add(e[4])
            for v in following:
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
        print(f"{consumer:16} {len(seen):3} states, effects at the end: {sorted(endings)}")


walk()
```

The consumer with no memory applies the effect up to three times. The one that saves the number in one transaction and the effect in another may end with *zero*: it crashed after noting "seen" and, when the message came back, threw it away. Only the memory saved together with the effect always ends at 1.

The middle case deserves a name of its own in your team, because it passes almost every test. It swaps repetition, which is visible, for a silent loss. It is the dual write from the previous lesson, now on the receiver's side. The table of seen numbers is usually called an **inbox**, by symmetry.

This kind of examination, in which the program visits every reachable state, is called **model checking**. It proves the property *for the model*, with two crashes and one notice. It doesn't prove it for your code. The gap between the two is where the remaining defects live: a forgotten `commit`, a library that acknowledges receipt too early.

## The order the number promises and doesn't keep
The lesson's challenge shows the cursor losing notice 1. Now we can measure it. The simulation draws 20 thousand transactions, at 40 per second. Almost all are short, with a mean of 20 ms; one in a hundred takes 2 seconds. The relay reads every second.

```python rodar
import random

draw = random.Random(3)


def draw_all():
    clock, rows = 0.0, []
    for number in range(1, 20_001):
        clock += draw.expovariate(40)
        lasts = draw.expovariate(50) if draw.random() < 0.99 else 2.0
        rows.append((number, clock, clock + lasts))
    return rows


transactions = draw_all()


def read(safe_limit):
    cursor, sent, total = 0, set(), 0.0
    reading = 1.0
    pending = list(transactions)
    while pending:
        ceiling = float("inf")
        if safe_limit:
            for n, begins, ends in pending:
                if begins > reading:
                    break
                if ends > reading:
                    ceiling = n
                    break
        ready = [t for t in pending if t[2] <= reading and t[0] < ceiling]
        for n, begins, ends in ready:
            if n > cursor:
                sent.add(n)
                total += reading - ends
        if ready:
            cursor = max(cursor, max(n for n, _, _ in ready))
        pending = [t for t in pending if t[2] > reading or t[0] >= ceiling]
        reading += 1.0
    return len(transactions) - len(sent), total / len(sent)


for name, safe in [("cursor by highest number", False), ("cursor with safe limit", True)]:
    lost, wait = read(safe)
    print(f"{name}: {lost} lost, average wait {wait:.2f} s")
```

The naive cursor lost 291 notices in 20 thousand, about 1.5%. They are mostly the long transactions: they got their number early and appeared only when the cursor had already gone past. No error, no line in the log. The PostgreSQL manual warns why the number can't be used as a clock: it is handed out outside the transaction's control, isn't given back if the transaction is undone, and may leave gaps [@pgsequence]. So a relay that sees 1, 3 and 4 doesn't know whether 2 was abandoned or is still on its way.

The second line shows a repair. Before reading, the relay finds out which open transaction is the oldest, and reads only what comes before it. Everything below that limit has finished, committed or undone, and nothing else can appear there. The loss goes away. The average wait more than doubles, because one long transaction holds back *all* the notices that came after it. A twenty-minute report on the same database, if it opens a writing transaction, holds back twenty minutes of notices.

In PostgreSQL, the limit comes ready made. The fragment below is for reading and wasn't run here; the column `xid` keeps the number of the transaction that inserted the row.

```sql
create table outbox (
  n       bigint generated always as identity primary key,
  xid     xid8 not null default pg_current_xact_id(),
  account text not null,
  fact    jsonb not null
);

select n, account, fact
from outbox
where xid < pg_snapshot_xmin(pg_current_snapshot())
  and (xid, n) > (:last_xid, :last_n)
order by xid, n
limit 500;
```

The functions are documented: one returns the current transaction's number, and the other, the oldest transaction still active in the snapshot [@pginfo].

## A trap inside the repair
This cursor loses no notices. Does it respect the order of facts for a single account? Intuition says yes: the account is locked by whoever changes it, so its notices come out in line. The model below follows two transactions that touch account 7. Transaction 5 started earlier, did something else and then *waited* for the account, which was held by transaction 7. Number 7 committed first. Transaction 6 has nothing to do with the case and takes its time.

```python rodar
events = {"a": {"account": 7, "number": 1, "xid": 7}, "b": {"account": 7, "number": 2, "xid": 5}}
moments = [
    ("a committed, b and 6 open", ["a"], {5, 6}),
    ("b committed, 6 open", ["a", "b"], {6}),
    ("all committed", ["a", "b"], set()),
]
by_xid, by_mark = [], []
for name, visible, open_ones in moments:
    floor = min(open_ones, default=8)
    new = [e for e in visible if events[e]["xid"] < floor and e not in by_xid]
    by_xid += sorted(new, key=lambda e: events[e]["number"])
    new = [e for e in visible if e not in by_mark]
    by_mark += sorted(new, key=lambda e: events[e]["number"])
    print(f"{name:28} by xid {by_xid}  by mark {by_mark}")
```

Fact `a` happened before `b`, because `b` could write only after `a` released the account. Even so, reading by transaction number, `b` goes out first. Transaction 5 is *older* than 7, but committed later. While 6 is open, the limit lets 5 through and holds 7 back.

The right-hand column, with a sent mark and order by `n`, gets it right. When `b` is visible, so is `a`, because `a` committed before `b` had even inserted. And `a` received a lower `n`, as long as the number is requested *after* locking the account. This analysis is the lesson's own, made on the model above, and not taken from one of the works cited. It leads to three rules:

- If order per account matters, lock the account before inserting into the outbox.
- With a sent mark and a single relay, order by `n`.
- With a cursor by transaction, carry the account's version in the notice and let the consumer put things in order.

## Two relays at the same time
A single relay is a single point of failure. Two of them, reading the same table, publish everything twice, unless they share out the rows. PostgreSQL offers the lock that Gray asked for in 1995: when reading in order to change, the command can skip the rows that somebody else has locked. The manual is clear about the nature of the feature: it gives an *inconsistent* view of the data, unsuitable for general use, and is there for several consumers of a table that works as a queue [@pgselect].

```sql
begin;
select n, account, fact from outbox
where sent = 0
order by n
limit 100
for update skip locked;
-- publish, wait for the channel to confirm, and mark
commit;
```

This fragment is also for reading only. The price of inconsistency shows up in the order. Relay A locks notice 1 for account 7. Relay B skips 1, takes 2 for the same account and publishes first. The usual way out is to divide by *account*, not by row: each relay looks after a fixed set of accounts, for example by the remainder of dividing a number computed from the account. Order then holds within the account, which is where the business needs it. Debezium's router follows the same logic at the destination: it uses the aggregate's identifier as the message key, to keep order within the partition [@debezium].

Two books put the weight in different places. When he describes the pattern, Khononov deals with not losing the notice, and says nothing about order [@khononov2021, p. 145-147]. Kleppmann treats the two demands together: whoever maintains derived data usually depends on the order of the changes, and many queues lose it when they redeliver what wasn't confirmed [@kleppmann2017, p. 507]. If your consumer maintains a copy, follow the second.

## Reading the log instead of the table
The database already keeps a list of everything that was committed: the transaction log. Reading from it solves both the repeated query and the cursor problem at once, because transactions appear in the order in which they committed. The CDC lesson explains the mechanism. Two consequences for the outbox matter here.

The first is that delivery is still at least once. The reading position is saved from time to time, and after a crash PostgreSQL may go back to an earlier position and send recent changes again. The manual leaves the client the task of dealing with the repetition [@pgdecoding]. The relay theorem still holds; what changed is where the mark is kept.

The second is that the log is tied to the reader. While the reader doesn't advance, the database keeps everything it hasn't read, even if it has been switched off for days, and that takes up disk [@pgdecoding]. With reading by query, a stopped relay makes the outbox table grow. With reading from the log, a stopped relay may fill the disk of the *payments* database. The alarm on the reader stops being an integration detail and starts to protect the main system.

There is even an outbox with no table. PostgreSQL lets you write a message straight to the log, as part of the current transaction, to be read by whoever follows the log [@pgadmin]:

```sql
begin;
insert into payments values ('p1', 250);
select pg_logical_emit_message(true, 'outbox', '{"id": "p1", "fact": "paid"}');
commit;
```

The first argument asks for the message to belong to the transaction; with `false`, it would go out even if the transaction were undone, and the false notice would be back. The gain is having no table to clean. The price is having no table to *query*: the question "what is pending?" no longer has an answer in SQL.

## When the transaction covers only one document
There are databases in which atomicity reaches one document and stops there. Khononov keeps the pending notices inside the aggregate's own record, saved together with the state [@khononov2021, p. 146]. The "no invention" property still stands. The costs that follow are the lesson's. The document grows until it is cleaned. Marking as sent competes for the record with whoever is doing business. And finding the pending ones requires an index that crosses all the documents. In exchange, the order within the aggregate comes ready-made: it is the position in the list.

# quebre
## What each author means by "exactly once"
The points programme went wrong by trusting in a single delivery. Plenty of documentation promises something by that name, and so does research. Who is right?

::: debate Delivery, processing or effect
**In general, it can't be done.** Burckhardt and colleagues, who described the Netherite workflow engine, say that the guarantee of processing each message exactly once can't be implemented in general. On recovering from a crash, part of the progress is lost, some code runs again, and it may repeat an irrevocable effect on an external service [@burckhardt2021, p. 5]. They propose a guarantee with another name, in which re-execution discards the *internal* effects that depended on the lost attempt.

**It can, within a boundary.** Zhang and colleagues announce exactly-once semantics in Beldi, for serverless functions. They do it by recording each operation in a log in the database, with a step number. The measured cost was 2.4 to 3.3 times the median response time at saturation, and under 2 times at low load [@zhang2020, p. 1188]. Kraft and colleagues announce the same in Apiary, by saving the function's output in the same transaction as the data. And they state the condition: deterministic functions, and every external call idempotent [@kraft2022, p. 3].

**It depends on where the result lives.** The Kafka manual recommends reading the fine print of anyone who promises exactly once. It upholds the guarantee when reading from and writing to Kafka's own topics. For other destinations, it suggests keeping the reading position in the same place as the result [@kafkadesign].
:::

**All three say the same thing** with different emphases. The single effect exists *inside* the reach of a transaction that covers both the memory and the effect. Outside it, the destination's cooperation is compulsory. Apiary's rule for external calls is the fine print the Kafka manual tells you to look for. When somebody says "exactly once", ask: *once what, and up to where?*

## The consumer's memory runs out too
Keeping every number for ever fits in nobody's budget. So teams keep them for a period. See how much room it takes, at 40 notices per second and 16-byte numbers, not counting the index or the row header.

```python rodar
ARRIVE = 40
print("keep for      numbers in the table  numbers only (16 bytes)")
for name, seconds in [
    ("1 hour", 3_600),
    ("1 day", 86_400),
    ("7 days", 604_800),
    ("30 days", 2_592_000),
]:
    rows = ARRIVE * seconds
    print(f"{name:12}  {rows:17,}   {rows * 16 / 1e6:12,.0f} MB")
```

The period creates a new hypothesis: no copy arrives after it. That is false in at least three common situations. The relay is stopped for days and comes back. Somebody reprocesses an old period on purpose. A database is restored from a backup, and the sent marks go back in time. The period has to be *longer than the latest possible copy*, including those that people cause, and whoever runs the system needs to know what it is.

## A version instead of a list: smaller, and different
An alternative keeps one row per account: the highest version applied so far. It doesn't grow with time. But it isn't equivalent. Compare the two with limit notices that arrive out of order and with one repeat.

```python rodar
queue = [(1, 100), (3, 80), (2, 90), (3, 80)]
seen, by_ids = set(), []
highest, by_version = 0, []
for version, limit in queue:
    if version not in seen:
        seen.add(version)
        by_ids.append(limit)
    if version > highest:
        highest = version
        by_version.append(limit)
print("By set of numbers: ", by_ids, "ends at", by_ids[-1])
print("By highest version:", by_version, "ends at", by_version[-1])
```

The list of numbers applied the three distinct notices and ended at the *old* limit, because 2 arrived after 3. The version discarded 2 and ended up right. For notices that carry the **whole state** ("the limit is now 80"), the version is better: smaller, and indifferent to order. For notices that carry a **change** ("add 10 points"), it is wrong, because it discards for ever a sum that was only late. The form of the notice decides the form of the memory. Saltzer, Reed and Clark gave an example of the same family in 1984: a repository in which each write carries the object's identifier and its version doesn't need the network to remove copies, because the data itself reveals them [@saltzer1984].

## Repeating isn't redoing the same
A consumer may be careful and still go wrong if the second execution *decides differently* from the first. Imagine a consumer that reads the notice, looks up the day's bonus table and calls the gift service with the prize it worked out. It crashes after the call. Next day, the repeat looks up another table, works out another prize and sends it under another number. The gift service sees two legitimate requests. Burckhardt and colleagues point out this limit: idempotency doesn't hide the failure when reprocessing produces different effects, because both remain [@burckhardt2021, p. 5].

The remedy is to decide once. The consumer saves the decision, with the number it will use in the call, and only then calls. In other words: the consumer has an outbox too.

## The copy born before the outbox
The four promises begin when the fact is saved. Imagine that Lia taps "pay", the signal drops, and the screen shows an error. The server did save the payment. Lia taps again, and a second one is born, with another number. The outbox delivers both, and the careful consumer accepts both, because they are different notices. No part failed.

This is the end-to-end argument applied to data: network, transaction and stream processor only remove repeats along their own stretch. Kleppmann concludes that the identifier has to be born with whoever makes the request and travel the whole way, until a uniqueness rule in the database refuses the second [@kleppmann2017, p. 517-519]. The consequence for the outbox is the lesson's: derive the notice's number from the *request's* number, not from a counter on the server. How to receive that number is in [aula:idem].

## The table that never stops changing
A healthy outbox has few pending rows and a great deal of turnover. That is an odd use for a relational database. In PostgreSQL, changing or deleting a row leaves a dead version behind, which a clean-up collects later. The manual warns that the ordinary clean-up may not be satisfactory when there are many dead versions because of mass updates or deletions, and that shrinking the file means rewriting the table [@pgvacuum]. Each notice marked as sent and later deleted produces two of those versions.

Three choices reduce the friction. A partial index, covering only the pending rows, keeps small the structure the relay queries. The batch example in the part "Predict" uses one. Splitting the table by day lets you drop a whole day without deleting row by row. And reading from the log removes the need for the mark, so the table only receives insertions. In any case, deleting straight after publishing destroys the best evidence you would have in an incident, and the Tallinn thesis preferred to keep one week for that reason [@matsel2023, p. 30].

## The database goes back in time, and the number repeats
This defect appears only after a disaster, when nobody has the calm to investigate it. The service's database is restored from a backup made minutes earlier. The outbox table goes back too, along with the counter for the numbers. The next fact receives a number that *has already been used* and that the consumers have already seen.

Something similar has happened with no restore at all. In an incident at GitHub, a MySQL copy that was behind was promoted to leader, and its counter handed out again keys that the old leader had already used. The same keys served as references in a Redis store, and private data appeared to the wrong people [@kleppmann2017, p. 157-158]. A change of leader can turn back time too.

```python rodar
import sqlite3


def open_copy(backup_copy=None):
    database = sqlite3.connect(":memory:")
    if backup_copy:
        backup_copy.backup(database)
    else:
        database.execute("create table outbox (n integer primary key, epoch text, fact text)")
    return database


def save(database, epoch, fact):
    with database:
        database.execute("insert into outbox (epoch, fact) values (?, ?)", (epoch, fact))


def consume(rows, key):
    seen, applied = set(), []
    for row in rows:
        if key(row) not in seen:
            seen.add(key(row))
            applied.append(row[2])
    return applied


database = open_copy()
save(database, "e1", "p1 paid")
backup_copy = open_copy(database)
save(database, "e1", "p2 paid")
channel = database.execute("select * from outbox").fetchall()

restored = open_copy(backup_copy)
save(restored, "e2", "p3 paid")
channel += restored.execute("select * from outbox").fetchall()

print("Channel:", channel)
print("Number only:     ", consume(channel, lambda x: x[0]))
print("Epoch and number:", consume(channel, lambda x: (x[1], x[0])))
```

Payment `p3` is true, it was published, and the careful consumer threw it away as a repeat of `p2`. The memory that protected against copies became the cause of the loss. The identity property was broken in the opposite direction to the usual one: two *different* notices with the same number.

There are two ways out. One is to use a large random identifier, which doesn't depend on the counter. The other is the one in the example: an **epoch**, changed by whoever restores, is part of the identity. The first avoids having to remember something on the worst day; the second keeps the number short and in order. In both cases a problem remains that no identifier solves. The notice for `p2` has already gone out, and the restored database doesn't know that payment. The channel now knows more than the source of truth, and only a comparison by key, in both directions, shows it. The analysis and the example are the lesson's own.

## Four design faults the pattern doesn't prevent
**The notice that shows the inside of the table.** If the content of the notice is the database row turned into text, other teams come to depend on your columns. The notice is a contract, with a name, a version and chosen fields.

**The notice that only points.** "Something changed in account 7, come and see" looks economical. By the time the consumer looks, the account has changed again, and the state in between is lost. Sometimes that is what you want; it has to be a decision.

**One row that blocks all.** A notice too big for the queue always fails. If the relay insists on it to keep the order, everything stops. If it skips it, the order breaks. There is no general answer: either that account's order is worth the stoppage, or the notice goes to the queue of failed messages, which has its own lesson.

**The team that forgets to write the row.** The pattern guarantees that the *saved* notice goes out. If one path in the code changes the payment and doesn't insert into the outbox, nobody notices. Richardson records this risk among the drawbacks [@richardson]. Bringing the change and the notice together in a single function, and checking the two tables by key, works better than reminding people.

# agora
## Exercises with solutions

::: exercicio Read the contract
Say which of the definition's four properties each situation breaks. (a) The relay generates a new number on each attempt. (b) The notice is inserted in a transaction opened right after the payment's `commit`. (c) The relay deletes the row before the channel confirms. (d) A routine reprocesses notices for a payment that was refunded.

::: solucao
(a) Identity. The copies can no longer be recognised, and the consumer's care loses its effect.

(b) No forgetting. There are two commits, and a crash between them loses the notice. It is the dual write from the previous lesson with tables in place of the queue.

(c) No forgetting. It is marking before publishing, under another name.

(d) None. The payment happened, and the notice is true. The refund is another fact, with another notice. If the consumer gets confused, the problem is in the order or in the meaning, not in the pattern.
:::
:::

::: exercicio Size it
A service commits 120 facts per second at peak. The team accepts that a 10 minute queue outage be absorbed in at most 15 minutes after the return. How many rows per second does the relay need to carry? With a 1 second cycle, what is the smallest batch size?

::: solucao
The backlog is $120 \times 600 = 72{,}000$ rows. To clear it in 900 seconds, $\mu - 120 = 72{,}000 / 900 = 80$, so $\mu = 200$ rows per second. With one cycle per second, the batch needs at least 200 rows, *and* publishing the batch has to fit within the second. If publishing 200 messages takes 1.5 seconds, the real cycle is 1.5 seconds and capacity falls to about 133 per second. The recovery would then take $72{,}000 / 13.3$, about 90 minutes. Measure publishing with the real channel before trusting the sum.
:::
:::

::: exercicio Choose the memory
For each notice, choose between a list of numbers and the highest version per account, and justify it. (a) "Customer 9's address is now X". (b) "Credit 30 pounds to account 7". (c) "Order 5 changed from paid to sent".

::: solucao
(a) Highest version. The notice carries the whole state, and a late one can be discarded.

(b) List of numbers. Every credit counts, in any order. Discarding a late one would be losing money.

(c) It depends. If the consumer only shows the current situation, highest version. If it reacts to *each* change, for example by messaging the customer on dispatch, it needs them all: a list of numbers, and perhaps waiting for the missing version. The same message calls for different memories in different consumers. So the memory belongs to whoever consumes.
:::
:::

::: exercicio Two crashes and a batch
A relay reads batches of $B$ notices, publishes them one by one and marks the whole batch at the end. It suffers $k$ crashes before managing to mark the first batch. What is the largest number of messages the channel receives for that batch? What changes if it marks each notice right after publishing it?

::: solucao
In the worst case, each attempt that crashed published all $B$ notices and crashed before marking. That makes $kB$ messages, plus the $B$ of the attempt that finished: $(k + 1)B$ in total, of which $kB$ are repeats.

Marking one by one, a crash can repeat only the notice that was between publishing and marking. The maximum becomes $B + k$. The price is one transaction per notice instead of one per batch. A middle way is to mark every $m$ notices: up to $km$ repeats, with $B/m$ transactions. The choice of $m$ trades constant work for rare repetition, as Wormhole did with time.
:::
:::

::: exercicio Qualifying exam: order per account with a sent mark
Consider a single relay, which in sequence: reads the committed rows with `sent = 0`, in order of `n`, up to a limit $B$; publishes in that order; marks. Every transaction that changes an account locks the account before requesting the number `n` and releases it only on finishing. Prove that, with no crashes, the notices of one account are published in the order in which the transactions committed. Then say what happens to the proof when there are crashes, and when there are two relays.

::: solucao
Let $a$ and $b$ be two notices of the same account, with the transaction of $a$ committed before that of $b$. Both lock the account, so that of $b$ obtained the lock only after that of $a$ finished. As `n` is requested with the lock in hand, $n_a < n_b$. And at the instant when $b$ becomes visible, $a$ is already visible.

Consider the read in which $b$ first appears in a batch. In that read, $a$ is visible. There are two cases. If $a$ has been marked, it was published earlier. If not, $a$ satisfies the same filter and has a lower $n$. A batch made of the lowest values of $n$ that contains $b$ also contains every pending row with a lower $n$, so it contains $a$, and publishes it before $b$.

With crashes, the channel may receive $a, b, a, b$: repeating the batch starts again from $a$. The *first* appearance of each notice is still in order, and that is what the proof guarantees. The consumer has to discard the second $a$, and with a memory by number or by version it does.

With two relays, the sentence "if $a$ hasn't been marked, it is in my batch" no longer holds: $a$ may be in the other relay's batch, locked and not yet published. The proof holds again if all the notices of an account belong to the same relay. Notice what the proof *used*: the lock on the account. If one path in the code inserts into the outbox without locking the account, it falls at the first paragraph.
:::
:::

## A research plan that fits in one semester
**Question.** How much do periodic reading and log reading differ in delay and in cost to the database, in normal running and on return from an outage?

**Method.** One database and one queue in containers, on your machine. The same load, with random arrivals and a fixed seed. Three relays: fixed cycle, adaptive cycle, log reading. Three scenarios: steady load, a long transaction in parallel, and the queue down for 10 minutes. Each combination repeated at least ten times, in random order.

**Measure.** Delay from the `commit` to the channel, with median and 99th percentile; database reads and writes per notice; time to clear; largest size of the retained log; repeats per provoked crash.

**Threats.** A single machine hides the network and makes the processes compete for the same disk. Default settings favour whoever was tuned for them. The result holds for the load tested, and comparing the *shapes* of the curves carries over better than the figures.

# lembrar
## What is still being debated
**Should the pattern exist?** The outbox is code that every team rewrites. In 2021, Laigner and colleagues concluded that viable and efficient abstractions for queuing with a transactional guarantee are missing in microservices, and pointed to one cause: databases that offer a built-in queue force clients to use the same instance [@laigner2021, p. 3356]. It is Gray's old dilemma in different clothes. Either the queue lives in the database, and everyone depends on it, or it lives outside, and somebody writes the relay.

One line of research wants to move the transaction boundary into the platform. At MIT, Ophelia Zhu evaluated DARQ in 2024, in which consuming messages, changing the state and sending new messages form a single atomic step. In that abstraction, loss, repetition and discarding copies stop being the application's concern [@zhu2024, p. 17]. It would be the outbox and the inbox built in. The author herself lists what is missing: the version for comparison wasn't completed and failure recovery wasn't implemented, so performance during a crash wasn't measured [@zhu2024, p. 43-44]. For a technique whose reason to exist is failure, that is the measurement that decides.

::: aberto Proving the order with relays that change in number
Dividing accounts among relays keeps the order while the division doesn't change. When a relay joins or leaves, an account changes owner, and for an instant both may hold its notices. The Debezium manual treats the aggregate's key as the part that keeps order at the destination [@debezium], but the change of owner at the *source* is up to whoever writes the relay. The question: what is the smallest handover protocol that keeps order per account without stopping the others? The natural method is to model the handover and check every state, as we did with the consumer, and then inject handovers into an implementation. The threat is the size of the model: few relays and few notices may hide a defect that appears only with three owners in sequence.
:::

::: aberto Measuring the repetition that really arrives
The consumer's memory period depends on the latest copy, and I found no public measurement of that distribution in real systems. The question: in a year of operation, how many copies arrive, how late, and how many come from crashes, from human reprocessing or from restoration? The data exists in any consumer that records discarded copies with the time. The threat is rarity: the delays that matter are the extremes, and a year may contain only one. If the tail is short, small periods are justified; if it is dominated by human action, the period is a matter of process, not of engineering.
:::

## Adopting it in a system that is already live
People seldom start from scratch. The common case is a service that already performs a dual write and has to leave it behind without stopping. The order of the steps matters, and it runs from the consumer to the producer.

1. **First, the consumers learn to recognise repeats.** There will be copies during the change. Doing this beforehand is safe, because an idempotent consumer also works with single delivery.
2. **The notice gains a stable number**, still on the old path. If the old path and the new one give different numbers to the same fact, the consumer doesn't recognise the copy. The number has to come from the fact, for example from the payment's identifier joined to the type of notice.
3. **The service starts saving the outbox row**, in the transaction, with nobody publishing it. For a few days, compare the table with what went out along the old path. The differences found are the measure, real at last, of what the dual write was losing.
4. **The relay is switched on, with both paths active.** Everything arrives twice, on purpose, and step 1 absorbs it.
5. **The old path is switched off.** The way back is to switch it on again.

The third step is the one teams skip, and it is the only one that produces evidence. It answers, with the system's own data, the question the previous lesson left without a public figure: how many notices are lost. The sequence is a proposal of this lesson, built from the properties in the definition.

### The third step produces a number nobody asked for
There is a human reason for skipping the third step: it counts how much the system was failing **before**. The scene is composite and fictional, with invented figures.

A bus company sells card top-ups by phone. Benedito's team runs the comparison for ten days. There are 52,400 top-ups, and 47 had no notice: the money left, and the reader on the bus never knew. The service has been live for 425 days. If the proportion was always the same, close to 2,000 top-ups were lost, somewhere between 1,500 and 2,700 given the uncertainty of the count. At £10 each, that is about £20,000 paid for journeys that didn't exist.

Benedito shows the number to Samira, who runs customer service. She goes quiet and opens another spreadsheet. In those 425 days there were 212 complaints of "I topped up and it never arrived". Her team closed 188 of them with the standard text: "please check that the card number was typed correctly". Samira did what her screen allowed. It showed the payment, and it didn't show the missing notice.

### Three reasonable answers
Otávio, the manager, has promised the new version for Monday. The options are on the table, and none of them comes from bad faith.

- **Switch it on and carry on.** "We've repaired it. Why alarm people?" The date stands. The people who lost a top-up still don't know, and Samira still has 188 wrong answers signed by her team.
- **Investigate everything first.** Six weeks to find case after case. The number comes out exact. Until then, those who know about the fault watch customer service repeat the standard text every day.
- **Tell people now, with what is known.** The standard text goes today. Refunds start with the 47, who have names. The older ones are traced next. The date slips by two weeks.

Benedito chooses the third, and the price is his. The first internal headline about the work he did well will be the fault that the work revealed. Someone will say "so it was your fault", and in part it was: the dual write came from that team, two years earlier, in the hurry of that moment.

### What is known about owning up
Peter Kim and colleagues asked business students to assess a candidate for an accounting post who had been accused of filling in a tax return wrongly. The fault was the same for everyone. The explanation changed: for some, lack of knowledge; for others, intent. When it looked like a lack of competence, **an apology** repaired more trust than a denial. When it looked like a lack of integrity, the reverse happened [@kim2004; @duggan2004].

This doesn't recommend denial. In the same work, trust was repaired only when what came to light later matched the answer given before [@duggan2004]. These are recorded scenes, with students, and a hiring decision. We read the abstract and the account from the university of one of the authors. The next inference is this lesson's: a forgotten window between two systems is a failure of competence, and you own up to it. Silence from someone who **already knows** moves the fault elsewhere. On the day the number leaks, the question will stop being "how did this fail?" and become "how long have you known?".

**One step up.** Before the comparison is switched on, a principal adds a line to the plan: "who receives this number, and within how many hours". Once it exists, the conversation starts off crooked. A director looks at the 188 answers. Customer service was measured by how long it took to close a complaint, and the systems board by being up. Both targets were green. Together they rewarded whoever was quickest to say that the mistake was the passenger's, and it was the board that chose them.

::: exercicio Tell them before they find out
Write Benedito's message to Otávio and Samira, in up to seven sentences, on the day the number appears.
:::
::: solucao
One version: "We compared ten days of top-ups: in 47 out of 52,400, the passenger paid and the credit didn't reach the bus. The fault is in our program and has been there since the service began. If the proportion was the same, that is about 2,000 cases in 425 days; that total is an estimate, and the 47 are certain. Samira, please stop the standard text today, because it says the mistake was the person's. Tomorrow at 10 am I'll hand over the 47 cards for refunds, and on Friday I'll say how we'll find the older ones. Otávio, I recommend putting the switch back by two weeks to do this. The change that led to this comparison also stops it happening again."

**Marking, from 0 to 5.** Says whose fault it is in the first half of the message (1). Separates what was counted from what was estimated (1). Asks for the one action that can't wait, with the reason (1). Gives a date for the people who lost out, and not only for the system (1). Leaves the good news until last, and keeps it short (1). Telling passengers in public, and what the law requires to be paid back, go through the board and the legal team: the message asks for that decision, and doesn't take it.
:::

## What to take to an architecture review
The outbox swaps a fault nobody sees for three costs that show: delay, repetition and a table to look after. The swap is good when the fact has value and the destination tolerates waiting. Before approving, ask for five answers in writing. Who inserts the row, and how do we make sure no path forgets it? What is the largest acceptable age for the oldest row, and who is told? How much spare capacity does the relay have on return from an outage? For which notices does order matter, and which lock upholds it? How long does the consumer remember, and what is the latest copy it may receive?

And a sixth, which decides whether the pattern is needed: can the notice be *computed* from the state? If a consumer can ask "what has changed since yesterday?" and that serves the business, a daily read is less work to run than any relay.
