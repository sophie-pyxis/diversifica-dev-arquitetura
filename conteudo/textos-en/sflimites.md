# ideia
## The ceiling protects others from you, and not you from others
The first pass showed a counter that reaches 100 and brings the transaction down. It is worth asking what that counter promises, and to whom. The answer tends to surprise the people who pay for the licence: it promises nothing to the one who receives it.

::: definicao Ceiling per transaction
A **transaction** is a sequence of operations $o_1, \dots, o_m$ that finishes whole or is undone whole. Each operation adds to a spend, and the spend is a vector: queries, rows read, writes, rows written, processor, memory. Let $u_i$ be the total after $o_i$ and $L$ the vector of ceilings. The transaction is **admitted** if, for every $i$ and every resource $r$, $u_i[r] \le L[r]$. At the first $i$ where a resource goes over, the platform raises an exception that the program cannot handle, and everything is undone.
:::

The rule and the reason are in the Apex guide: the platform is divided among many companies, and the limit exists so that runaway code does not take everyone's resources for itself [@apexguia68, p. 353]. Notice the part of the definition that misleads most often. The ceiling holds for **each resource separately**. Spare memory does not buy a query. A transaction that used 1% of everything and 101 queries dies all the same.

Now the other side. The official summary of limits warns, on its first page, that the published numbers are no promise that the resource will be available up to that point: load and performance problems can stop you from getting there [@limites2026, p. 1]. Ten seconds of processor are the most you may use, and not ten seconds guaranteed.

## Three ways to divide a machine, and what each one guarantees
The difference between a ceiling and a guarantee has been studied by people who build shared databases. Vivek Narasayya and colleagues, at Microsoft Research, start from a plain observation: whoever rents a slice of a server wants to know what they will **receive**, and a maximum does not answer that. If everyone may use up to half and there are four on the machine, the half does not exist [@narasayya2013, section 1].

| Rule | What it says | What it guarantees you | What it guarantees the neighbours |
|---|---|---|---|
| Ceiling | "you never go above X" | nothing | that you do not take it all |
| Proportion | "you get your share of what there is" | depends on how many are active | the same |
| Reservation | "you can always count on X" | X, if the provider delivers | whatever the reservation leaves |

They measured the three situations. One customer ran a sales workload that depends on the processor, and three others joined the same machine one by one. With half the processor **reserved**, it received 49% on average. With only a **ceiling** of half for each, it received 23%. With no rule at all, 27%. Throughput fell by about 40% in the last two cases compared with the first. With 24 neighbours, the version with a reservation delivered six times as much work [@narasayya2013, section 4.3]. This is a prototype measured by its own authors, on one machine, with test workloads. The direction of the result matters more than its size: **a ceiling on its own isolates badly**.

That does not mean Salesforce works badly. The ceiling per transaction is the part of the protection that you can see. What the platform does inside to share out the processor among companies is not in the guides we read, and this lesson claims nothing about it. The practical reading is a different one: timing a process on a quiet Wednesday does not tell you how long it will take on Friday. The ceiling you can calculate. The wait, you can only measure.

[aula:sforg] shows how the data of many companies live in the same tables. Here the subject is machine time.

## The question a beginner does not ask: whose counter is this?
The counter belongs to the **transaction**. Everything that the save sets off adds up in the same place: the trigger you wrote, the Flow a colleague drew, the write that one trigger makes to another object and that fires a third. [aula:sfflow] covers the order in which these pieces run. The guide places Flows in the same save sequence, before the commit [@apexguia68, p. 281], and the execution log reports how many queries each one spent [@apexguia68, p. 697]. To the counter, the order does not matter. The sum does.

There is one important exception, and it has contractual consequences. **Certified** packages, sold in Salesforce's shop after a security review, get most of the counters to themselves: 100 queries for the package, on top of the 100 for your code. The total across all packages is capped at eleven times the ceiling of one, or 1,100 queries [@apexguia68, p. 356]. A package that is not certified spends yours.

| Counter | Who shares it |
|---|---|
| Queries, writes, rows written | your code and the Flows; a certified package has its own |
| Memory, processor, total duration | **everyone**, certified packages included [@apexguia68, p. 357] |
| Asynchronous executions per day | the whole organisation |

The second row knocks down a common belief in purchasing meetings: "the package is certified, so it does not weigh on our limit". It weighs on memory and on processor, which are precisely the ceilings left over once you have fixed the queries.

## Batching does not erase the work; it changes the counter where it shows up
"Working by batch" sounds like saving. In part it is. But it helps to separate what disappears from what moves.

::: definicao Batched form of a query
Let $q(k)$ be a query that takes a key and returns rows. Its **batched form** $q_b(K)$ takes a set of keys and returns pairs $(k, \text{row})$, one for each row of $q(k)$, with $k \in K$. The key comes back with the answer, so that each order can find its own. A key with no answer must come back too, marked as empty.
:::

The definition follows the thesis of Ravindra Guravannavar, defended in 2009 at the Indian Institute of Technology Bombay, which studied how to turn a program that queries once per row into one that queries only once, automatically [@guravannavar2009, p. 78]. The two demands at the end look like a mathematician's detail and are the source of two real defects. Those who forget to bring the key back cannot return the answer to the right order. Those who forget the empty key discover, with the customer who is not on file, that the dictionary has no such entry.

Now compare the two programs of the first pass, with 200 orders from 150 customers:

| Resource | One per order | One per batch |
|---|---|---|
| Queries | 200 | 1 |
| Rows read | 200 | 150 |
| Memory held at the same time | 1 customer | 150 customers |
| Processor used by your code | no lookup | building the set and the dictionary |

The trips really do disappear. The rows fall only by the repeats that the set removed. Memory goes **up**. The guide shows the same trade in another shape: reading in blocks inside a loop lowers the risk of running out of memory and can use more processor, with more writes [@apexguia68, p. 178]. No form wins on every counter. Batching is the right choice when the tightest ceiling is the one on trips, which is nearly always true in a trigger.

## The defect has three names in three communities
People who work with Salesforce talk about **bulkifying**. People who use libraries that hide the database behind objects talk about the **N+1** problem: one query to bring the list and one more for each item. The research of Tse-Hsun Chen and colleagues calls it **one-by-one processing** and treats it as a case of a more general pattern, that of making many trips with little cargo on each [@chen2014, section 2.2].

It is the same mistake with different consequences, and the difference teaches something. In an ordinary system, the one-by-one program gets **slow**, and slowness is negotiable: someone complains, someone postpones. In Salesforce it **stops**, at record 101, with none saved. The ceiling turns a performance problem into a correctness problem. That is unpleasant on the eve of planting season. It is also the reason this defect gets found: in other systems it can go on charging its toll for years without anyone seeing it.

# imagine
## What the basement archive gets right, and the three things it hides
The comparison in the first pass is right about the essential: what gets counted is the trip down, and a long list is worth one trip. It fails at three points, and each one matches a mistake that appears after people learn to batch.

**Boxes weigh something.** In the story's archive, bringing a hundred and fifty boxes at once looks free. On the platform, the boxes stay piled on the counter while you work: that is memory, with a ceiling of 10 MB in the synchronous mode of version 68.0 [@apexguia68, p. 354]. And there is a second limit, on the boxes taken out in total: 50,000 rows per transaction.

**You are not alone on that visit.** In the story, each person has their own trips. In the real system, whoever comes in with you, on the same save, shares the same ones. If a colleague has already spent 83, there are 17 left, and nobody told you.

**Some boxes change while you read.** Whoever asks for the whole list in the morning works from a photograph. If your own work alters what is in the boxes, or if someone else touches them, the photograph gets old. The section that splits a loop into three returns to this with a case in which the batched version promises fifteen seedlings when there were ten.

# preveja
## Intuition expects a ramp and gets a step
Almost everything we learn about load comes as a ramp: with twice as many people, the queue takes twice as long. Someone who tests with 10 orders and measures half a second predicts five seconds for 100. The ceiling does not work that way. The program in the first pass behaves in the same way with 1, with 50 and with 100. With 101, it delivers zero. No measurement made at 100 warns you about 101, unless you measure the right thing: the **counter**, and not the time.

Research on other systems found the same blind spot. Junwen Yang and colleagues studied 12 open applications written in Rails, with about 200 real performance problems. They note that defects tied to data are hard to see in internal tests, because they depend on a volume that exists only after the system is in use [@yang2018, section 1]. Chen and colleagues reached a finding that offers some comfort: in the systems they measured, a **medium** database already pointed to the same serious problems as a large one, in the same order of importance, with few swaps [@chen2014, section 4].

Putting the two together with the size of the group in Salesforce, this lesson draws a rule. You do not need a million records to find this defect. You need **one full group**: 200. To find what happens between groups, 201 or more.

## The same trigger gets through one door and dies at another
Here is a case that trips up even people who know the numbers. The trigger makes one query per record. It receives the same orders by four paths.

```python rodar
PATHS = [
    ("one order saved on screen", 1, 100, False),
    ("450 in one Apex statement", 450, 100, False),
    ("200 through the REST API", 200, 100, False),
    ("450 through the Bulk API", 450, 200, True),
]


def outcome(records, limit, resets, per_record):
    spent = 0
    for start in range(0, records, 200):
        group = min(200, records - start)
        spent = 0 if resets else spent
        spent += per_record * group
        if spent > limit:
            return f"stops at query {limit + 1}"
    return "passes"


for name, records, limit, resets in PATHS:
    one = outcome(records, limit, resets, 1)
    two = outcome(records, limit, resets, 2)
    print(f"{name}\n   1 per record: {one}")
    print(f"   2 per record: {two}")
```

The third and fourth paths disagree, and the reason lies in two separate sentences of the guide. The first says that, in a load through Bulk API, the counters **start again** with each group of 200 records [@apexguia68, p. 271]. The second says that, in such a load, the **higher** of the synchronous and asynchronous ceilings applies [@apexguia68, p. 354]. For queries, the higher one is 200. A group of 200 with one query per record spends exactly 200 and gets through, with no slack at all.

The result is a trap with a date on it. The team loads the history through Bulk API, sees everything green and concludes that the trigger can take volume. Months later someone connects an integration that sends 200 at a time through the REST API, and query 101 appears. Or someone adds a second query per record, and the nightly load, which had always worked, stops.

::: limite What this imitation assumes
The program counts queries and nothing else. It assumes a trigger alone on the object, full groups and the rules of version 68.0, read on 30 December 2026. The other ceilings still apply. We did not test this in a real organisation: the conclusion comes from reading the two rules together, and the way to confirm it is a test in your own rehearsal organisation.
:::

The lesson about method serves any limit. "Does it work at volume?" has no answer. "Does it work with 200 records, by this path, with these automations switched on?" does.

# rodar
## A real database counting the trips
So far the counter has been a variable added up by hand. The program below uses a real database, SQLite, which comes with Python, and asks it to report each command it receives. The list has 200 orders from 40 customers, with two awkward cases at the end: an order with no customer and an order with a customer who does not exist.

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("create table customer (id primary key, region)")
regions = [(i, "North" if i % 2 else "South") for i in range(40)]
db.executemany("insert into customer values (?, ?)", regions)
counter = []
db.set_trace_callback(counter.append)

orders = [(n, n % 40) for n in range(198)]
orders += [(198, None), (199, 777)]


def one_by_one(orders):
    output = {}
    for order, customer in orders:
        sql = "select region from customer where id = ?"
        row = db.execute(sql, (customer,)).fetchone()
        output[order] = row[0] if row else None
    return output


def by_batch(orders):
    ids = sorted({c for _, c in orders if c is not None})
    marks = ",".join("?" * len(ids))
    sql = f"select id, region from customer where id in ({marks})"
    region = dict(db.execute(sql, ids))
    return {order: region.get(c) for order, c in orders}


answers = []
for method in (one_by_one, by_batch):
    counter.clear()
    answers.append(method(orders))
    print(method.__name__, "| queries:", len(counter))
print("same answer:", answers[0] == answers[1])
print("no customer:", answers[1][198])
print("not on file:", answers[1][199])
```

That is 200 queries against 1, with the same answer. The two awkward cases explain the shape of the second program. The order with no customer stays out of the set, because an empty key in the list would only take up room. The customer who does not exist does not come back from the database, and `get` returns `None` instead of failing. With square brackets in place of `get`, the batched version would break on an order that the slow version handled. **Fixing the performance and changing the behaviour without noticing** is the risk of every rewrite, and the line that compares the two answers is the cheapest test against it.

SQLite lives in the same process as the program. Here the trip costs almost nothing, which is why the program shows the count and not the time. What it does not reproduce is the network, each person's permissions and the queue at a shared database.

## From how many records batching pays off
Outside a place with ceilings, the question is one of cost. Let $r$ be the time of one trip to the database, $q$ the database's work per key and $s$ the extra work of building the batch and taking it apart. For $n$ keys:

$$ T_{\text{one by one}}(n) = n\,(r + q) \qquad\qquad T_{\text{batch}}(n) = r + s + n\,q $$

The two are equal at

$$ n^{*} = 1 + \frac{s}{r} $$

Read the fraction. If building the batch costs the same as one trip, it pays from two records. If the database is next door and the trip is almost free, $n^{*}$ grows, and one by one can win on small lists. The model belongs to this lesson and assumes that the database does the same work per key in both cases.

Experiments show both regimes. Guravannavar rewrote a program that inserted forms one by one. With 100 thousand repetitions, the time fell from 77 to 18 seconds. With ten, the batched version was slightly **slower**, because of the work of building the supporting tables, and the advantage appeared only from about a thousand [@guravannavar2009, p. 117]. These were real programs, adapted, with synthetic data, on a computer from 2009. The number one thousand does not travel anywhere; the existence of the crossing does.

Five years later, he and colleagues compared two ways out: batching the queries or sending them all without waiting for one another. With 40 thousand repetitions, batching cut the total time by about 75%, and sending in parallel, with 12 threads, by about 50% [@ramachandra2014, section 6.3]. Batching charges a price that the average hides: the **first** answer comes out only when the whole batch is done. For someone watching a screen and waiting for the first row, the parallel way can look faster even when it takes longer overall.

Inside a trigger that second way out does not exist, because a trigger returns nothing before the end. At the edge of the system it does, and the choice returns in [aula:sfapis].

::: exemplo What it is worth in practice, in one measured case
Yang and colleagues fixed a page that made 51 queries to list 50 items. With a batched fetch instead, the whole page went from 1.10 to 0.34 seconds [@yang2018, section 5.1]. In Chen's small example, with 300 companies, fixing the one-by-one pattern gained 17% [@chen2014, section 2.2]. The gain depends on how much of the total time was travel.
:::

# linhas
## When it is safe to split the loop in three
The recipe says "gather the keys, query once, hand out". Why does it give the same answer? It does not always. The condition is worth writing down, because it separates a correct rewrite from a new defect.

The original loop does three things for each order $p$ in the group: it prepares the key ($A_p$), queries ($x_p = q(k_p)$) and uses the answer ($B_p$). The batched version does all the $A$, then one query with all the keys, then all the $B$.

::: teorema Splitting the loop
Suppose that:
1. no preparation $A_p$ uses anything produced by $B_{p'}$ or by $x_{p'}$ of an earlier order;
2. nothing the loop writes changes the rows that $q$ reads;
3. what each $B_p$ needs from $A_p$ is kept per order, and the $B$ run in the original order.

Then the batched version ends with the same result as the original.
:::
::: demonstracao
The original run is $A_1\,q_1\,B_1\,A_2\,q_2\,B_2 \cdots A_n\,q_n\,B_n$. We want to reach $A_1 \cdots A_n\, q_1 \cdots q_n\, B_1 \cdots B_n$ by swapping neighbours without changing the result.

By assumption 1, $A_i$ reads nothing written by $B_j$ or by $q_j$ with $j < i$. By assumption 3, what $A_i$ writes goes into a space of its own, and so does not wipe out what $B_j$ still has to read. Therefore $A_i$ can move ahead of $q_j$ and of $B_j$, one at a time. After these swaps, the sequence is $A_1 \cdots A_n\,q_1 B_1\,q_2 B_2 \cdots q_n B_n$.

By assumption 2, $B_j$ does not change the rows that $q_i$ reads, and so $q_i$ returns the same value before or after $B_j$. Each $q_i$ moves ahead of the $B_j$ with $j < i$. Now the queries are together and all of them read the same state of the database. By the definition of the batched form, $q_b(\{k_1, \dots, k_n\})$ contains exactly the pairs $(k_i, q(k_i))$. Looking up $k_i$ in that set gives $x_i$. The $B$ have not changed order among themselves. The final result is the same.
:::

Guravannavar's thesis has the general version, with rules for nested loops, conditions and the reordering of statements, and a proof of each. The deciding condition is the same: there must be no value born in one turn of the loop and used in a later turn, before the point of the cut [@guravannavar2009, p. 91-92]. The proof above belongs to this lesson, for the case of a trigger.

## The counterexample that promises fifteen seedlings out of ten
Break assumption 2 and the batch goes wrong in silence. The nursery has 10 ipe seedlings. Three orders arrive in the same file, for 6, 6 and 3. The trigger queries the balance, accepts or refuses, and takes the stock down.

```python rodar
STOCK = {"ipe": 10}
orders = [("P1", "ipe", 6), ("P2", "ipe", 6), ("P3", "ipe", 3)]


def one_by_one(orders):
    db, accepted = dict(STOCK), []
    for order, plant, wanted in orders:
        if db[plant] >= wanted:
            db[plant] -= wanted
            accepted.append(order)
    return accepted, db["ipe"]


def naive_batch(orders):
    db = dict(STOCK)
    snapshot = {plant: db[plant] for _, plant, _ in orders}
    accepted = [p for p in orders if snapshot[p[1]] >= p[2]]
    for _, plant, wanted in accepted:
        db[plant] -= wanted
    return [p[0] for p in accepted], db["ipe"]


def batch_balance(orders):
    db = dict(STOCK)
    balance, accepted = {m: db[m] for _, m, _ in orders}, []
    for order, plant, wanted in orders:
        if balance[plant] >= wanted:
            balance[plant] -= wanted
            accepted.append(order)
    db.update(balance)
    return accepted, db["ipe"]


for method in (one_by_one, naive_batch, batch_balance):
    accepted, left = method(orders)
    print(f"{method.__name__:15} accepts {accepted}, left {left}")
```

The one-by-one version refuses the second order, because it reads the balance that the first one left. The naive batch takes a photograph, compares all three with the balance of 10 and accepts all three. The stock ends at minus five. No exception, no ceiling broken: the rewrite made to fit the limit started promising seedlings that do not exist.

```svg alt="On the left, all three orders see a balance of 10 and are accepted; on the right, the second sees 4 and is refused, and the third sees 4 and is accepted" legenda="Read from top to bottom. On the left, everyone looks at the same old picture. On the right, each order sees what the previous one left."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="16" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Ten seedlings, three orders in one batch</text><text x="100" y="54" fill="#fb8b8b" font-size="15" text-anchor="middle">Snapshot</text><text x="300" y="54" fill="#34d399" font-size="15" text-anchor="middle">Balance in memory</text><path d="M200 42V226" stroke="#a9b7c6"/><rect x="16" y="68" width="168" height="32" rx="3" fill="#17202c" stroke="#fb8b8b"/><text x="26" y="89" fill="#e6edf3" font-size="15" text-anchor="start">wants 6</text><text x="174" y="89" fill="#fb8b8b" font-size="15" text-anchor="end">sees 10 ✓</text><rect x="216" y="68" width="168" height="32" rx="3" fill="#17202c" stroke="#34d399"/><text x="226" y="89" fill="#e6edf3" font-size="15" text-anchor="start">wants 6</text><text x="374" y="89" fill="#34d399" font-size="15" text-anchor="end">sees 10 ✓</text><rect x="16" y="110" width="168" height="32" rx="3" fill="#17202c" stroke="#fb8b8b"/><text x="26" y="131" fill="#e6edf3" font-size="15" text-anchor="start">wants 6</text><text x="174" y="131" fill="#fb8b8b" font-size="15" text-anchor="end">sees 10 ✓</text><rect x="216" y="110" width="168" height="32" rx="3" fill="#17202c" stroke="#a9b7c6"/><text x="226" y="131" fill="#e6edf3" font-size="15" text-anchor="start">wants 6</text><text x="374" y="131" fill="#a9b7c6" font-size="15" text-anchor="end">sees 4 ✗</text><rect x="16" y="152" width="168" height="32" rx="3" fill="#17202c" stroke="#fb8b8b"/><text x="26" y="173" fill="#e6edf3" font-size="15" text-anchor="start">wants 3</text><text x="174" y="173" fill="#fb8b8b" font-size="15" text-anchor="end">sees 10 ✓</text><rect x="216" y="152" width="168" height="32" rx="3" fill="#17202c" stroke="#34d399"/><text x="226" y="173" fill="#e6edf3" font-size="15" text-anchor="start">wants 3</text><text x="374" y="173" fill="#34d399" font-size="15" text-anchor="end">sees 4 ✓</text><text x="100" y="218" fill="#fb8b8b" font-size="15" text-anchor="middle">promised 15 of 10</text><text x="300" y="218" fill="#34d399" font-size="15" text-anchor="middle">promised 9 of 10</text></svg>
```

The third version fixes it without going back to the trips. It queries once and **carries the balance in memory** from one order to the next. The value that used to cross the turns of the loop through the database now crosses through a variable. To find this case in a review, ask the code one question: *does any line in this loop read what an earlier turn wrote?* Stock, sequential numbering, credit limits and "is this the customer's first order?" tend to answer yes.

### And if the earlier turn belongs to someone else
The balance in memory settles the dispute **inside** the group. Between two saves at the same time, each has its own photograph. The platform offers a query that locks the rows it reads until the end of the transaction, with the expression `FOR UPDATE`; whoever arrives later waits up to 10 seconds and, if the lock is not released, gets an error [@apexguia68, p. 171]. The price is the queue: a batch that locks 200 balances holds up everyone selling those seedlings. Always locking in the same order stops two batches from waiting for each other, and the engine itself already sorts by identifier when it edits several records of the same type [@apexguia68, p. 172].

## Which ceiling runs out first
After batching, the question changes. It is no longer "how many queries per order?" but "how many orders fit into **one** transaction?". An Apex statement that saves $N$ records calls the trigger $\lceil N/200 \rceil$ times, and the groups share the counters. If each group spends $a$ queries and $d$ writes, if each order creates $e$ extra rows and $c$ milliseconds of processor, then:

$$ N_{\max} = \min\left( 200\left\lfloor \frac{100}{a} \right\rfloor,\; 200\left\lfloor \frac{149}{d} \right\rfloor,\; \left\lfloor \frac{10{,}000}{1+e} \right\rfloor,\; \left\lfloor \frac{10{,}000}{c} \right\rfloor \right) $$

The 149 leaves out the write that started everything. The sum treats each resource as a chain of its own and returns the one that breaks first.

```python rodar
def maximum(queries, writes, extra_rows, ms):
    limits = {
        "queries": 200 * (100 // queries),
        "writes": 200 * (149 // writes),
        "rows written": 10_000 // (1 + extra_rows),
        "processor": 10_000 // ms,
    }
    name = min(limits, key=limits.get)
    return limits[name], name


cases = {
    "one slip per order": (1, 1, 1, 1),
    "six queries per group": (6, 1, 1, 1),
    "three slips per order": (1, 3, 3, 1),
    "costly rule, 5 ms per order": (1, 1, 1, 5),
}
for name, spent in cases.items():
    orders, culprit = maximum(*spent)
    print(f"{name:28} {orders:>5} orders, stopped by {culprit}")
```

```svg alt="Bars with how many orders each limit allows: queries 20,000, writes 29,800, rows written 5,000 and processor 10,000" legenda="Each bar says how many orders would fit if that were the only limit. The shortest, rows written, is the one that counts. The case has one query and one write per group, one slip and 1 ms per order."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="16" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">The smallest number decides</text><text x="16" y="61" fill="#a9b7c6" font-size="15" text-anchor="start">Queries</text><rect x="144" y="44" width="128" height="24" rx="3" fill="#6aaeff" stroke="none"/><text x="280" y="61" fill="#e6edf3" font-size="15" text-anchor="start">20,000</text><text x="16" y="99" fill="#a9b7c6" font-size="15" text-anchor="start">DML writes</text><rect x="144" y="82" width="190" height="24" rx="3" fill="#6aaeff" stroke="none"/><text x="326" y="99" fill="#0f1419" font-size="15" text-anchor="end">29,800</text><text x="16" y="137" fill="#a9b7c6" font-size="15" text-anchor="start">Rows written</text><rect x="144" y="120" width="32" height="24" rx="3" fill="#fb8b8b" stroke="none"/><text x="184" y="137" fill="#e6edf3" font-size="15" text-anchor="start">5,000</text><text x="16" y="175" fill="#a9b7c6" font-size="15" text-anchor="start">Processor</text><rect x="144" y="158" width="64" height="24" rx="3" fill="#6aaeff" stroke="none"/><text x="216" y="175" fill="#e6edf3" font-size="15" text-anchor="start">10,000</text><text x="16" y="218" fill="#fb8b8b" font-size="15" text-anchor="start">Only the shortest bar responds to improvement.</text></svg>
```

The well-written trigger in the first line takes 5,000 orders per transaction, and what stops it is the **rows written**. Turning three queries into one would change nothing there. In the second line, the cut is in the queries, and one automation fewer per group gains hundreds of orders. This is the logic of [aula:restricao]: only the tightest point responds to improvement. Whoever fixes the counter that already had slack does real work and gains nothing.

The model assumes that spending adds up in a straight line and leaves memory out, because memory depends on the size of each record. The cost $c$ has to be measured in your own organisation, with the methods of the `Limits` class, which return the spend so far and the ceiling [@apexguia68, p. 356].

## The counter goes back to zero; the program's memory does not
A common defence against a trigger that calls itself in circles is a flag: a static variable that says "I have already run". It looks harmless. The guide records a detail that makes it dangerous: when one statement fires the trigger several times, in groups, **static variables stay the same between the groups** [@apexguia68, p. 70]. In Bulk API the same happens, even when the counters start again [@apexguia68, p. 71].

```python rodar
def save(orders, trigger):
    memory = {"already_ran": False, "seen": set()}
    done = []
    for start in range(0, len(orders), 200):
        trigger(orders[start : start + 200], memory, done)
    return len(done)


def with_flag(group, memory, done):
    if memory["already_ran"]:
        return
    memory["already_ran"] = True
    done.extend(group)


def with_set(group, memory, done):
    new = [p for p in group if p not in memory["seen"]]
    memory["seen"].update(new)
    done.extend(new)


for quantity in (1, 200, 450):
    orders = list(range(quantity))
    a = save(orders, with_flag)
    b = save(orders, with_set)
    print(f"{quantity} orders: flag {a}, set {b}")
```

With 1 and with 200 orders, the flag works. With 450, the 250 in the later groups meet "already ran" and go through without a picking slip. Nobody gets an error. The fix swaps the question "has this trigger already run?" for "has **this record** already been handled?", keeping identifiers in a set.

This is the second time that the case of 200 passes and the case of 201 fails. A test with a full group finds the query in the loop. Only a test with **more than one group** finds the flag.

### The attempts you did not ask for
There is one more way for the trigger to run again. When the write accepts partial success and some records fail, the engine sets aside those with errors and tries again with the rest, up to three times. With each attempt the counters go back to the start, and the triggers fire again on whatever remains [@apexguia68, p. 168]. The database keeps the result of the attempt that counts. What has left the database does not come back: a notice already delivered to another system would stay delivered. That is why an outside effect should leave after the commit, the subject of [aula:outbox].

## The single query also needs a path to the rows
Swapping 200 queries for one does not help if that one has to sweep the whole table. On large objects, a trigger's query has to be **selective**: filter by an indexed field and be left with a small part of the rows. As good practice, the guide uses less than 10% of the total. Indexes come ready made on identifiers, the name, the owner, fields that point to another record, creation and change dates, and fields marked as external key or unique [@apexguia68, p. 178-179].

The filter in the pattern "gather the identifiers and search with `IN`" falls into the best case: the identifier has an index, and 200 keys are few. The trap appears the other way round, when someone "batches" by swapping the `IN` for a loose filter, of the kind "all open orders". One query, inside the ceiling on queries, and 50 thousand rows on the bill. Negative filters, such as "different from", generally do not use the index [@apexguia68, p. 179]. [aula:indice] explains why.

# quebre
## On Tuesday, freight was the last one in
Umbuzeiro had already rewritten the region trigger. One Tuesday, Iara, hired two months earlier, released the freight calculation. On Wednesday, the first large file of the planting season stopped at query 101. At 9.12 the message in the channel said: "freight brought the orders down". Iara rolled her release back, the file went in, and for everyone else the investigation ended there.

She asked for fifteen minutes and the execution log of a group of 200. This is what it said:

| Automation | Whose it is | Queries in the group |
|---|---|---|
| Lorry region | Breno, in-house | 38 |
| Salesperson's commission | Rute, from the consultancy | 45 |
| Freight by municipality | Iara, in-house | 22 |
| **Total** | | **105** |

None of the three queries once per order. Breno's makes one per municipality present in the group, Rute's one per salesperson and band. They are half-finished rewrites, and with small groups they did not show. All of them were accepted in testing. Who caused the failure?

### A sum for blame
The channel's answer was "whoever arrived last". There is a way to examine that rule. In 1954 Lloyd Shapley and Martin Shubik proposed an index to measure power in committees: imagine every order in which the people could vote and count in how many of them each one casts the vote that carries the motion [@shapley1954]. Swap "carries the motion" for "breaks the ceiling" and the index measures in how many orders of arrival each automation would be the last straw.

```python rodar
from itertools import permutations

LIMIT = 100


def who_breaks(spending):
    times = dict.fromkeys(spending, 0)
    orders = list(permutations(spending))
    for order in orders:
        total = 0
        for name in order:
            total += spending[name]
            if total > LIMIT:
                times[name] += 1
                break
    return {n: f"{v} of {len(orders)}" for n, v in times.items()}


three = {"region": 38, "commission": 45, "freight": 22}
print("total", sum(three.values()), who_breaks(three))
four = three | {"gift": 4}
print("total", sum(four.values()), who_breaks(four))
for name, spent in three.items():
    others = sum(three.values()) - spent
    print(f"{name}: fits if it spends up to {LIMIT - others}")
```

```svg alt="Three stacked bars with 38, 45 and 22 queries in different orders; in all three only the last piece crosses the line at 100" legenda="Each bar is one order of release. See which piece crosses the dashed line: change the order and the accused changes, while the total stays at 105."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="16" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">The same total, three last straws</text><rect x="16" y="62" width="123" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="78" y="82" fill="#0f1419" font-size="15" text-anchor="middle">region 38</text><rect x="141" y="62" width="146" height="30" rx="3" fill="#c084fc" stroke="none"/><text x="215" y="82" fill="#0f1419" font-size="15" text-anchor="middle">commission 45</text><rect x="290" y="62" width="71" height="30" rx="3" fill="#facc15" stroke="none"/><text x="325" y="82" fill="#0f1419" font-size="15" text-anchor="middle">22</text><rect x="16" y="124" width="123" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="78" y="144" fill="#0f1419" font-size="15" text-anchor="middle">region 38</text><rect x="141" y="124" width="71" height="30" rx="3" fill="#facc15" stroke="none"/><text x="177" y="144" fill="#0f1419" font-size="15" text-anchor="middle">22</text><rect x="214" y="124" width="146" height="30" rx="3" fill="#c084fc" stroke="none"/><text x="287" y="144" fill="#0f1419" font-size="15" text-anchor="middle">commission 45</text><rect x="16" y="186" width="146" height="30" rx="3" fill="#c084fc" stroke="none"/><text x="89" y="206" fill="#0f1419" font-size="15" text-anchor="middle">commission 45</text><rect x="164" y="186" width="71" height="30" rx="3" fill="#facc15" stroke="none"/><text x="200" y="206" fill="#0f1419" font-size="15" text-anchor="middle">22</text><rect x="237" y="186" width="123" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="299" y="206" fill="#0f1419" font-size="15" text-anchor="middle">region 38</text><path d="M346 46V226" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><text x="340" y="50" fill="#fb8b8b" font-size="15" text-anchor="end">limit 100</text><text x="16" y="112" fill="#a9b7c6" font-size="15" text-anchor="start">freight last</text><text x="16" y="174" fill="#a9b7c6" font-size="15" text-anchor="start">commission last</text><text x="16" y="236" fill="#a9b7c6" font-size="15" text-anchor="start">region last</text><text x="16" y="266" fill="#e6edf3" font-size="15" text-anchor="start">Whoever arrives last crosses the line.</text></svg>
```

Two in six for each. Freight spends half of what commission spends and has the same index, because no pair goes above 100: the three are **equally necessary** for the failure. If Rute had released on Tuesday, the channel would have said "commission brought the orders down". The second line of the output adds a gift automation with 4 queries and an index of zero: it spends, and in no order does it change the outcome.

The index does not close the conversation, and using it as a verdict would be a mistake. It answers "who could have been the last straw". By **spend**, the answer would be another: commission uses 43% of the total. And the question that matters for Friday is a third one, in the last three lines of the output: region would fit again at 33, commission at 40, freight at 17. Any one of the three would solve it alone. Cause, size and repair have different owners, and the word "culprit" lumps the three together.

### What each one was defending
Breno knew that his part was half done. He had raised it in March and nobody set time aside. Keeping quiet on Wednesday was a choice between looking careless and looking like someone settling a score. Rute has a contract until the end of the month, with deliveries accepted and signed. Admitting that commission is heavy could reopen the delivery, without pay. Her silence is that of someone protecting an agreement, and not of someone hiding a crime. Nildo, in sales, promised the planting file to forty customers; to him, taking freight out was the right decision, and that morning it was. Iara arrived recently and found out that releasing on a Tuesday is a risk the others had not run.

Research on how we hand out blame helps to foresee that Wednesday. Tobias Gerstenberg and David Lagnado showed 41 people teams of three athletes who performed in sequence. The last one received **less** blame when the result was already settled before her turn, and what she did still counted. In a second experiment, with 78 people, the athletes did not know their teammates' scores. There the discount practically vanished [@gerstenberg2012, p. 731-735]. People were also judging by what each one **could know**.

It is an invented game, with students and internet participants, and not a software team. This lesson takes a modest hypothesis from it: faced with "freight brought it down", the fact that most changes the judgement may not be the sum of 105. It is this one: *Iara had no way of seeing that 83 were already spent*. No screen showed it. She released blind, and so did the others.

### What she wrote
The answer the channel expected was "it wasn't me". She wrote another:

"The file is in, and freight is out until Friday. I measured a group of 200: region 38, commission 45, freight 22. That makes 105, and the ceiling is 100. None of the three goes over alone, and no pair does. Whoever released last would have fallen, and any one of us can solve it. Breno, region drops to 1 query with half a day's work, right? If so, we are back to 68 without touching commission. Rute, commission stays accepted as it is; I want to agree with you and Nildo how it goes into the next contract."

Notice what the message does. It puts the number before the defence. It says "none alone" instead of "not me". For the first repair it chooses **whoever can do it soonest**, and not whoever spends most. And it takes the consultancy off the defensive, separating what was accepted from what comes next.

The choice has a price, and it should be said out loud. Freight, which spent the least, is three days late. The company pays for half a day of Breno's time to make room for work it bought from outside. Rute, owner of the largest slice, does nothing this week. There was another reasonable way out: demand the commission fix now, on the grounds that "the contract assumes it works at volume". It would be fairer by the measure of spend. It would cost a debate over a clause with the planting file at a standstill, and the clause about volume did not exist. A third came up as a joke and deserves a serious answer: buy a certified package for freight, which would have its own 100 queries. It works, and it turns a problem of living together into a monthly fee, without touching processor and memory, which are still shared.

### The rule that was born on Friday
On Friday, the four of them agreed three lines. Each automation on the order has a **quota of 10 queries per group of 200**. A test saves 200 orders with everything switched on, publishes what each part spent and fails above 60. Whoever wants more asks, and whoever gives some up writes down how much.

A resource shared by the people who depend on it has a literature of its own. Elinor Ostrom gathered principles found in groups that look after pastures, waters and forests over a long time. Michael Cox and colleagues checked those principles against 91 studies. The one that came out best supported was this: whoever watches the use belongs to the group or answers to it. In 38 cases, the presence of that condition and success went together in about twelve cases for each one that went against it [@cox2010, table 3]. Rules fitted to the place also had strong support. The authors coded accounts that already existed, and published success may be more common than published failure.

Carrying this from a pasture to a trigger is this lesson's analogy, and not a result of the study. The useful parallel is small and concrete. The test that prints 38, 45 and 22 is the watcher, and it belongs to the four of them. If the same report reached the board with names in red, it would become something else, and the next measurement would be hidden.

::: exercicio Who repairs first
In another organisation, three automations on the same save spend 60, 45 and 20 queries in a group of 200. The one with 60 belongs to the finance team, all on holiday until Monday. The one with 45 is yours. The one with 20 was released today by a colleague. The load is tomorrow at 8 a.m.

Write the message to the group, in up to eight sentences. First, work out in how many of the six orders each automation would be the last straw.
:::
::: solucao
The total is 125. The pairs add up to 105, 80 and 65. The only pair that already breaks the ceiling is the 60 with the 45. Count order by order:

- 60, 45, 20 and 60, 20, 45: the last straw is the 45.
- 45, 60, 20 and 45, 20, 60: the last straw is the 60.
- 20, 60, 45: the 45. And 20, 45, 60: the 60.

That gives 3 for the 60, 3 for the 45 and **zero** for today's. Taking out the colleague's release would leave 105, and the load would fall in the same way. The person who is present and can act is you: bringing yours down from 45 to 20 or less leaves the total at 100, with no slack; getting to 1 is better.

**Marking, from 0 to 5.** The sum shows that rolling back today's release does not solve it (2). The message says so without irony towards whoever made the accusation (1). You take on the repair with a set time and a test of 200 before the load (1). Finance gets the number and a request for Monday, without being treated as guilty in its absence (1).
:::

**One step up.** A principal reads 105 and asks why three capable people delivered half-finished rewrites: none of them had a place to see the sum. The real repair is the report, and not the region. A director finds her own name in the story. She was the one who approved the consultancy's contract by **accepted delivery**, without a line about volume, and she was the one who did not give Breno the half day he asked for in March. Wednesday morning cost more than that half day.

## Batching too much also seizes up
People who have been hurt by the ceiling on queries tend to fetch everything at once. Yang and colleagues describe the opposite defect in an open online shop: to show 405 products, the early fetch brought 13,811 variants and 276,220 option values, and the page froze. The fix was to **postpone** part of the fetch [@yang2018, section 5.1].

In Salesforce, the equivalent is the single query that carries long fields and children of children "to be on the safe side". Each type of child fetched along with the parent counts as one more query, in a counter of its own set at three times the main ceiling, and the children's rows go into the total of 50,000 [@apexguia68, p. 355]. The guide also warns that memory and processor mix: with a lot of memory in use, the platform spends more processor checking it [@apexguia68, p. 356].

The synchronous memory ceiling went from 6 to 10 MB in Winter '27, and the asynchronous one from 12 to 25 [@winter27]. The announcement itself suggests revisiting code that split the work only to fit the old number. It is a good moment to remember that a memorised limit has an expiry date.

## More batches in parallel, more people at the same door
Writing a record also locks records tied to it [@apexguia68, p. 171]. In a large load, this means that two batches with orders from the **same customer** can compete for that customer's record. The Bulk API guide describes the case and recommends organising the file so that records of the same parent sit in the same batch. When the lock is not released within a few seconds, the record is marked as failed, and has to be sent again [@bulk68, p. 91].

How much difference does the order of the file make? The program draws 5,000 orders from 400 customers and cuts them into ten batches of 500.

```python rodar
import random


def draw(how_many, customers):
    random.seed(7)
    return [(n, random.randrange(customers)) for n in range(how_many)]


def contested(queue, size=500):
    batches = {}
    for position, (_, customer) in enumerate(queue):
        batches.setdefault(customer, set()).add(position // size)
    return sum(len(where) > 1 for where in batches.values())


orders = draw(5_000, 400)
by_arrival = contested(orders)
by_customer = contested(sorted(orders, key=lambda p: p[1]))
print("customers in more than one batch, by arrival:", by_arrival)
print("customers in more than one batch, sorted:", by_customer)
```

In order of arrival, **all** 400 customers appear in more than one batch. Sorted by customer, only 8 do, those that sit at the join between two batches, and there are no more than 9 joins. Nothing changed in the trigger or in the volume. The program counts possible disputes, and not real waits: it does not know at what moment each batch runs.

Serial mode, one batch at a time, also avoids the dispute and takes longer. Sorting first is the cheapest way out, and it is seldom tried, because the error that appears talks about a lock and nobody connects a lock with the order of rows in a file.

## "Make it asynchronous" changes the counter, and sometimes the size of the bill
Asynchronous execution gives 200 queries, 60 seconds of processor and 25 MB. Doubling the ceiling and keeping one query per record only postpones the stop. And it opens another account, which belongs to the whole organisation: 250,000 asynchronous executions in 24 hours, or 200 per licence, whichever is greater [@apexguia68, p. 357].

| 30,000 orders at night | Executions | Share of the 250,000 |
|---|---|---|
| One task per order | 30,000 | 12% |
| One task per group of 200 | 150 | 0.06% |

The same confusion as before, one floor up: work per record instead of per group, in a different counter. Salesforce offers a beta feature with some slack for this daily limit, with slower processing above the ceiling [@apexguia68, p. 362]. A beta is not a foundation for a production design.

Asynchronous is a good choice for other reasons: the work is truly heavy even after batching, it calls an outside system, or it need not be ready when the screen responds. The price is an interval in which the order exists without its complement, and someone has to say what the screen shows in the meantime.

## The advertised gain is that of the best case
Chen's article carries "up to 98%" improvement in its abstract. The number is true, and it is the maximum among all the tests and both patterns studied. The average was 35%. For one-by-one processing, in an open shopping system, the improvement was significant in 4 of 9 test suites, and lay between 20% and 32%; in the other five the time was already short and there was nothing to gain. In a large company's system, it was 69% [@chen2014, section 4]. The authors themselves conclude that **not every case deserves a fix**, and the thesis that grew out of the work spends pages on how to rank those that do [@chen2016, chapter 5].

Translate that to your side. An automatic analysis report will point out dozens of queries inside loops. Those in triggers on objects that take bulk loads can stop the company. The one that runs once a month, with three records, on an administration screen, can stay. Treating both with the same urgency uses up the patience of whoever has to approve the next one.

# agora
## Exercises, from the counter to qualification
::: exercicio 1. Read the log
A group of 200 orders spent 7 queries, 3 writes, 640 rows written and 900 ms of processor, with its share of saving the orders already counted. An Apex statement will save 3,000 orders of the same kind. Does it go through? Which counter is closest to the ceiling?
:::
::: solucao
There are 15 groups. Queries: 105, above 100. **It does not go through.** Writes: 45. Rows: 9,600, below 10,000 by a little. Processor: 13,500 ms, above 10,000. Two ceilings are broken, and the first to fall is the processor: 10,000 ÷ 900 gives 11 full groups, against 14 for the queries. The largest statement that fits has 11 groups, or 2,200 orders.

Whoever answered only "queries" found the most famous defect, and not the one that stops the load.
:::

::: exercicio 2. Find the earlier turn
Say, for each trigger, whether you can query once at the start. If not, say what to carry in memory.
1. Fill in the order's carrier from the customer's state.
2. Mark "first purchase" when the customer has no orders.
3. Number the day's orders: 1, 2, 3.
4. Refuse the order when the customer's open total goes above the credit limit.
:::
::: solucao
1. You can. The trigger changes neither the customer's state nor the table of carriers.
2. Not directly. Two orders from the same new customer in the same group would both be "first purchase". Carry a set of the customers who have already received the mark in this group.
3. Not directly. Query the last number once and add in memory. Between two saves at the same time, you need to lock the counter's row, or accept gaps by using the platform's automatic numbering.
4. Not directly. Query the open total per customer and add each accepted order. Decide too what to do about sequence: the largest order first or the one that arrived first? It is a business rule, and the batch forces you to write it down.
:::

::: exercicio 3. All equally necessary
Prove: if the sum of $n$ automations goes above the ceiling, and the sum of any $n-1$ of them does not, then the index of each one is $1/n$, whatever it spends.
:::
::: solucao
Fix an order of arrival. Before the last one, the running total is that of $n-1$ automations or fewer. As spending is not negative, it does not exceed the sum of some set of $n-1$, which fits under the ceiling. So nobody breaks it before the last position. With the last one, the sum is the total, which goes over. Therefore the last straw is always whoever arrives last. Each automation is the last in $(n-1)!$ of the $n!$ orders, a fraction $1/n$. The size of the spend did not enter the argument.

What this means for the conversation: in that case, "whoever arrived last" measures the release calendar, and nothing about the automations.
:::

::: exercicio 4. The smallest number of transactions
With the model in the section "Which ceiling runs out first", $a = 2$, $d = 2$, $e = 3$ and $c = 1$, how many transactions are needed for 30,000 orders? And if a colleague brings $a$ down to 1?
:::
::: solucao
Queries: $200 \times 50 = 10{,}000$. Writes: $200 \times 74 = 14{,}800$. Rows: $10{,}000 \div 4 = 2{,}500$. Processor: 10,000. The minimum is 2,500, which makes **12 transactions**. Bringing $a$ down to 1 takes the ceiling on queries to 20,000 orders and changes nothing: still 12. To change it, you have to write fewer rows per order.
:::

## A case with more than one defensible answer
::: exercicio Qualification: the load on the eve
Mandacaru, a fictional cooperative, will load 30,000 orders on a Sunday night, 20 days from now. You receive four documents:

- **The consultancy's report:** "the trigger spends 1 query; approved". The attached test saves one order.
- **An execution log** of a group of 200 created by someone in-house: 101 queries, transaction undone.
- **A message from the loader's supplier:** "use Bulk API, the limits start again every 200, and the problem goes away".
- **A request from finance:** commission can come out on Monday at noon, "if that helps".

Rewriting takes 5 days of the consultancy, £4,000. The loader is already paid for. Write a one-page recommendation: what to do, what to confirm first, what to say to the consultancy and on what condition you would change your mind.
:::
::: solucao
**The documents do not contradict one another.** The report is right for one order and did not test what matters. The log shows that there is a query inside a loop, on a synchronous path. The supplier's sentence is half true: in Bulk API the counter starts again and the ceiling is 200, and one query per order would fit **with no slack**. The log has 101 because it stopped there, and not because the spend is 101. Nobody yet knows what the total would be with 200 orders. That is the missing fact.

**First step, in one day.** Run the group of 200 through Bulk API in the rehearsal environment, with every automation switched on, and read the spend.

**Answer A, rewrite.** Twenty days hold five of work and one repeat. It removes the cause, and serves the screen, the integration and the load. It is this lesson's recommendation if the measured spend goes above about 100, because any new automation would bring the load down.

**Answer B, load through Bulk API now and move commission to Monday.** Defensible if the measurement shows real slack once commission comes out, if the load happens only once and if the rewrite is **booked**, with an owner and a date. Without the date, it is answer A postponed to the day of the accident.

**What does not hold up:** accepting B on the supplier's message alone, or dismissing the report as bad faith.

**To the consultancy:** "the test with one order passed, and here is the one with 200. Let us agree that acceptance includes 200 and 201 records. What does it cost to include that in this delivery?". The cooperative also signed an acceptance with no volume in it, and the sentence recognises that.

**I would change my mind** if the measurement showed that the tight ceiling is the processor or the rows: batching queries would not help, and the way would be to split the load into more transactions.

**Criteria, from 0 to 10.** Sees that 101 is where it stopped, and not the spend (2). Uses both Bulk API rules, the restart and the higher ceiling (2). Asks for the measurement before deciding (1). Chooses with a condition and a price (2). Sets an owner and a date for what is provisional (1). The conversation with the consultancy changes the acceptance criterion without accusing (1). Says what would change the decision (1).
:::

## A piece of research that fits into one term
**Question.** In open Apex projects, how many triggers have a query or a write inside a loop, and how often do the tests that come with them save more than one record?

**Method.** Draw a sample of public repositories with Salesforce metadata, with the inclusion rule written beforehand. An analyser walks the code's tree and marks queries reachable from a loop, including through calls to other methods. For the tests, extract the size of the list being saved. Two people check a sample of 100 marks by hand and measure their agreement.

**What to expect.** If this lesson's hypothesis is right, projects with the defect will have single-record tests more often than projects without it.

**Threats.** Open Apex code has many course examples and few company systems. A query in a loop that never receives more than three records is not a defect. An association between small tests and defects does not show that one causes the other: both can come from haste.

**Cost.** One person, one term, no paid organisation. Reading the code respects each project's licence.

# lembrar
## What is firm, what is reasonable and what is a bet
**Firm.** The numbers and the rules of the counter, with a date: the Apex guide in version 68.0, updated on 23 October 2026 and read on 30 December 2026. The proof of the loop split, within the three assumptions. The sums in the programs, which you can repeat.

**Reasonable, with a known limit.** That a medium-volume test finds the serious problems: this comes from three Java systems. That batching speeds things up: this comes from programs rewritten by the people who proposed the technique, on machines from another era. That a ceiling isolates worse than a reservation: this comes from one prototype, measured by its authors.

**A bet by this lesson.** That showing the group what each automation spends reduces the hunt for someone to blame. The study of responsibility is a laboratory one, and the study of shared resources is about pastures and water. Neither observed a software team.

How far we read. The work by Shapley and Shubik was read only in its abstract; the definition of the index is rebuilt in the program. We looked for independent research on the Apex limits themselves and did not find any in this search. What is public comes from the provider or from people who sell services around it.

## Where the discussion is open
**Can this be fixed without people?** The 2009 thesis already rewrote loops with proved rules, and stopped where a value passes from one turn to another. In 2026, researchers at Salesforce itself published a system that asks a language model for changes and keeps only those that pass the tests, including a check of Apex limits. The full version produced on average 19.5 valid programs in 20 attempts, against 7.9 for the starting version [@borra2026, section 4]. The article is a preprint, written by employees of the provider. For Apex, the score is an index that the system itself calculates, and not fewer queries in a real organisation.

What this lesson adds comes from the stock of ipe. The naive version would pass any test that did not contain two orders for the same plant. An automatic fixer is as good as the tests that judge it, and the missing test tends to be the one for the case nobody imagined.

**Ceiling or reservation?** A company that pays for thousands of licences may prefer a guarantee to a limit. A reservation means measuring and accounting for each promise, and gets expensive when what was reserved goes unused. Narasayya's proposal makes measurement part of the contract: without it, whoever rents does not know whether they received little or asked for little [@narasayya2013, section 1]. For Apex, what is missing is a study that measures, over weeks, how much the time of one and the same transaction varies in different organisations. The threat is clear: only the provider can see the neighbours.

**Whose quota is it inside the company?** The platform divides by transaction, the company organises by team, and the two maps do not match. Giving quotas to each automation works for as long as someone checks them. We did not find a study that compares quotas, central review and an open report. It could be done with three teams, two quarters and a count of stoppages, with the caveat that whoever agrees to take part already cares about the subject.

## What would make this lesson change its mind
A version of Apex in which the platform itself batched a query in a loop would remove half of what has been said, and the other half would remain: rows, memory, processor and the dependence between turns do not depend on who does the batching. A test in a real organisation that showed Bulk API stopping at 100 queries would correct the table of the four paths.

## For Monday
1. Choose the busiest object. List **everything** that runs when it is saved, with a name beside each item.
2. Save 1, 200 and 201 records in the rehearsal environment, with everything switched on. Note queries, rows, processor and how many records came out **complete**.
3. Work out the largest statement that fits and which ceiling decides it.
4. For each loop you batch, answer in writing: does any turn read what the previous one wrote?
5. Show the table to the group before you show it to whoever is in charge.
6. Write "200 and 201 records" into the next acceptance criterion, including your own.

Step 5 costs the most. The table that helps a team divide 100 queries is the same one that serves to point at someone, and the difference lies in who receives it first.
