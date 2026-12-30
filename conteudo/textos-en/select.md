# ideia
## A query is a function from tables to tables
The text above says that a query describes the result. That can be made exact. A SQL table accepts repeated rows, and the number of repeats matters: three identical sales are three sales. The mathematical object that stores elements and how many times each one appears is called a **multiset**, or bag.

::: definicao Table, filter and projection
A table $R$ assigns to each possible row $t$ a whole number $R(t) \ge 0$, the number of copies of $t$. Write $[p(t)]$ for 1 when the condition $p$ is true on row $t$ and 0 when it is not. Then:

$$ \text{filter:}\quad \sigma_p(R)(t) = R(t)\cdot[p(t)] $$
$$ \text{projection:}\quad \pi_A(R)(u) = \sum_{t\,:\,t.A = u} R(t) $$

The filter is `WHERE`: each copy stays or goes. The projection is `SELECT`: rows that become equal on the chosen columns $A$ add up their copies.
:::

This reading of tables as functions that count copies has been studied for very general algebras. It supports tools that prove two queries always give the same result [@chu2018, p. 1 to 3]. Guagliardo and Libkin wrote, with multisets and nulls, the formal semantics of the core of `SELECT`, `FROM`, `WHERE` and subqueries. They compared it with real databases on a large number of randomly generated queries, because the standard is written in natural language and can be read in different ways [@guagliardo2017, p. 27 and 28].

There is a vocabulary trap here. In relational algebra, **selection** is the row filter, in other words `WHERE`. The SQL word `SELECT` does the **projection**. People who read a theory book after learning SQL often trip over this.

## Set, multiset and list are three different answers
Ask the lesson's table "which years are the books from?" There are three defensible answers, and each is a different kind of object.

::: experimento Three objects for the same question
Count the rows of each result before you run it. The table has two books from 2015.
```sql rodar
CREATE TABLE books (title VARCHAR, year INTEGER, pages INTEGER);
INSERT INTO books VALUES
  ('Upriver', 2004, 310), ('Window garden', 2015, 120),
  ('Map of sound', 2021, 240), ('Market night', 2010, 180),
  ('The old bridge', 1998, 420), ('Clay house', 2015, 90);

SELECT count(*) AS with_repeats
FROM (SELECT year FROM books);
SELECT count(*) AS without_repeats
FROM (SELECT DISTINCT year FROM books);
SELECT year FROM books ORDER BY year DESC;
```
:::

| Object | Do repeats count? | Does position count? | How to ask for it in SQL |
|---|---|---|---|
| Set | no | no | `SELECT DISTINCT` |
| Multiset | yes | no | `SELECT` |
| List | yes | yes | `SELECT` with `ORDER BY` at the end |

The difference between the first two rows of the table decides sums and counts. The difference between the second and the third decides what `LIMIT` means. Almost every defect in this lesson comes from treating one of these objects as if it were another.

## Order left the model on purpose, and came back on request
In 1970, Codd listed three dependencies that the systems of the day imposed on programs. The first was **ordering dependence**: a program relied on the order in which rows were stored and was likely to fail when that order changed. He observed that the well-known systems did not separate the order of presentation from the stored order [@codd1970, p. 377 and 378]. His solution was radical. A relation is a set, and a set has no first row. In Codd's projection, repeats disappear too [@codd1970, p. 383].

SQL inherited half of this, and the history can be seen in the documents. In 1974, Chamberlin and Boyce presented the language, then called SEQUEL, with its `SELECT`, `FROM`, `WHERE` block [@chamberlin1974, p. 253 and 254]. Read the grammar at the end of the paper and two absences stand out:
- **There is no `ORDER BY`.** The language had no way to ask for an order [@chamberlin1974, p. 262 to 264].
- **Repeats disappeared by default.** They were kept only when the result went into a function such as the average [@chamberlin1974, p. 256].

Two years later, the paper on System R, the IBM prototype that ran the language, shows both decisions changed. `ORDER BY` came in as a new feature. Removing repeats was no longer automatic, and the reason was written down: it is expensive and not always necessary [@astrahan1976, p. 104]. The same text warns that, without `ORDER BY`, the result comes out in whatever order the chosen access path produces [@astrahan1976, p. 106].

So the behaviour you saw today, with 2015 twice in the list of years, is a performance choice from 1976 that became a world standard. It has an advantage that was not the original motive: a multiset preserves the distribution of the data, and calculations depend on it [@guagliardo2017, p. 27].

## The written order is not the order of meaning
The lesson has already warned that the reasoning starts at `FROM`. The PostgreSQL documentation describes the general processing along these lines: first the sources, then the filter, then the groups, then the output expressions, and finally sorting and limiting [@pgselect].

```svg alt="Five parts in the written order, SELECT, FROM, WHERE, ORDER BY and LIMIT, linked to the order of meaning, where FROM comes first and SELECT comes third" legenda="Follow the yellow line: the part written first is the third to make sense. The others keep their relative order."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="95" y="28" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">written order</text><text x="305" y="28" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">order of meaning</text><rect x="25" y="46" width="140" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="95" y="70" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">SELECT</text><rect x="25" y="95" width="140" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="95" y="119" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">FROM</text><rect x="25" y="144" width="140" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="95" y="168" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">WHERE</text><rect x="25" y="193" width="140" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="95" y="217" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">ORDER BY</text><rect x="25" y="242" width="140" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="95" y="266" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">LIMIT</text><rect x="235" y="46" width="140" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="305" y="70" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">1. FROM</text><rect x="235" y="95" width="140" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="305" y="119" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">2. WHERE</text><rect x="235" y="144" width="140" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="305" y="168" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">3. SELECT</text><rect x="235" y="193" width="140" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="305" y="217" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">4. ORDER BY</text><rect x="235" y="242" width="140" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="305" y="266" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">5. LIMIT</text><path d="M167 64L231 162" stroke="#facc15" stroke-width="2.5" fill="none"/><circle cx="231" cy="162" r="4" fill="#facc15"/><path d="M167 113L231 64" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="231" cy="64" r="4" fill="#a9b7c6"/><path d="M167 162L231 113" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="231" cy="113" r="4" fill="#a9b7c6"/><path d="M167 211L231 211" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="231" cy="211" r="4" fill="#a9b7c6"/><path d="M167 260L231 260" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="231" cy="260" r="4" fill="#a9b7c6"/></svg>
```

This explains behaviour that looks like a whim. An alias created in `SELECT` does not exist, in the standard, when `WHERE` is evaluated, because `WHERE` comes earlier in the order of meaning. By `ORDER BY` it does exist. DuckDB is more permissive and accepts the alias in `WHERE` too; in another database the same query may fail.

"Order of meaning" is not order of execution. The database may filter while it reads, read only some of the columns, or stop before the end. It only has to deliver what the order of meaning would deliver.

::: debate Is it worth mending the written order?
Shute and colleagues, at Google, call the order of the clauses rigid, arbitrary and far from the flow of the data. They propose keeping SQL and adding a way of writing in which each step comes after the previous one, starting from `FROM` [@shute2024, p. 4052 and 4054]. Neumann and Leis make a similar criticism and reach another conclusion: they propose a new language on the same multiset foundation [@neumann2024, p. 1]. Both groups agree that the semantics of SQL is good and that the syntax is the problem. They disagree on the remedy. One bets on the installed base; the other, on regularity.

Those who want change have a figure on their side: of 130,998 queries sent to a site used mostly by students, 38% gave an error, and 39.8% of those errors were syntax errors [@neumann2024, p. 1 and 2]. The figure shows that people get the writing wrong. It does not show that they would do better with the proposed syntax: in the two papers, we did not find a controlled experiment that compares the two.
:::

## What a query is not
- **It is not a program with steps.** Rewriting the query with its conditions in another order obliges the database to nothing. I return to this in the line-by-line part.
- **It is not a stored photograph.** It runs again each time you ask, and the result follows the table. What two people see at the same moment belongs to [aula:mvcc].
- **It is not a word search.** `title = 'Window'` compares the whole text, and does not find `Window garden`.

# imagine
## The desk gets the description right and hides the negotiation
The library scene gets two things right. You describe what you want and not the route. And the request has parts with different roles: which details, which books, in what order, how many.

It hides three things:
- **The person at the desk uses common sense; the database does not.** If two books tie for second place, the person asks, or hands you both. The database hands over one of them, without saying there was another.
- **The person knows the shelves; the database does sums.** It keeps statistics about the tables and estimates which route costs less. It can get this wrong, and the query is still right, only slow. That is the subject of [aula:indice].
- **At the desk, "book" has a single meaning.** In the table, a row may be a title, a copy or an edition. The query does not settle that doubt. The lesson [aula:grao] deals with it.

# preveja
## Getting the filter wrong is the mistake that lingers
If you predicted The old bridge, you applied the sort before the filter. Research on people learning SQL shows that describing the right rows really is the hard part.

Presler-Marshall, Heckman and Stolee gathered the wrong queries of computing students at a university in the United States, in two phases. Among the queries that ran but gave a wrong result, 72% had wrong conditions in `WHERE`, 1,234 cases. A missing or extra operator such as `DISTINCT` or `GROUP BY` came next, with 28.6% [@presler2021, table IV]. Among the errors of writing, 15.5% were quotes around text, the defect this lesson mends further on [@presler2021, table III].

Read these numbers with care. There were few people, with usable data from 12 in the first phase and 52 in the second, and each could get the same exercise wrong many times. The study describes that sample. It does not say how often professionals go wrong.

## A mistake that stays silent is worse than one that speaks
Put this lesson's two studies side by side. Neumann and Leis counted queries that the database refused. Presler-Marshall and colleagues also looked at the ones it accepted. The second class is the dangerous one: no message appears, and the number goes on into a report.

::: experimento Four predictions about the same six books
Write down your answer to each one before you open the output.
```sql rodar
CREATE TABLE books (title VARCHAR, year INTEGER, pages INTEGER);
INSERT INTO books VALUES
  ('Upriver', 2004, 310), ('Window garden', 2015, 120),
  ('Map of sound', 2021, 240), ('Market night', 2010, 180),
  ('The old bridge', 1998, 420), ('Clay house', 2015, 90);

-- 1. How many rows?
SELECT count(*) AS n1
FROM books WHERE year > 2010 OR pages > 300;
-- 2. And with AND?
SELECT count(*) AS n2
FROM books WHERE year > 2010 AND pages > 300;
-- 3. AND binds more tightly than OR: what comes out here?
SELECT count(*) AS n3 FROM books
WHERE year = 2004 OR year = 2015 AND pages > 100;
-- 4. Which text comes first?
SELECT x FROM (VALUES ('9'), ('10'), ('100')) AS t(x) ORDER BY x;
```
:::

The third one often misleads. `AND` is evaluated before `OR`, as multiplication comes before addition. The condition means "from 2004, or else from 2015 with more than 100 pages". Brackets cost two characters and spare the reader the doubt.

The fourth shows that order depends on the **type**. As text, `'10'` comes before `'9'`, because the comparison stops at the first character that differs. A number stored as text sorts wrongly without any message.

## Four beliefs and the rule each one ignores
| Belief | What holds | Rule ignored |
|---|---|---|
| `LIMIT 2` returns "the first two" | it returns any two, if there is no order | a multiset has no positions |
| `SELECT year` lists the years | it lists one year per book | projection adds up copies |
| the filter can use only the columns shown | it uses any column of the table | `WHERE` comes before `SELECT` in the order of meaning |
| the query worked in the test, so it is right | it agreed on one set of data | equivalence is about every possible table |

The last row deserves a theory, and it comes in the line-by-line part.

# rodar
## The first two do not require sorting everyone
The step-by-step view shows the table being sorted and then cut. For six books it makes no difference. For a billion rows, sorting everything to throw almost all of it away would be a waste. So many databases merge `ORDER BY` and `LIMIT` into a single operation, called **top-k**: keep the $k$ best seen so far.

The structure used is often a **heap**, which keeps the worst of the $k$ stored values close at hand. Each new row is compared with it. If it loses, it is dropped at once. If it wins, it takes that place. Carey and Kossmann described the method in 1998, with this tightening bound, and noted its practical limit: it works as long as the $k$ stored rows fit in memory [@carey1998, p. 159 and 160].

How many rows actually enter the heap? Far fewer than it seems.

::: teorema Entries into the heap
If $n$ rows with all values different arrive in a random order, with every order equally likely, the expected number of entries into a heap of size $k \le n$ is

$$ E(n, k) = k + \sum_{i=k+1}^{n} \frac{k}{i} = k\,(1 + H_n - H_k), \qquad H_m = \sum_{i=1}^{m} \frac{1}{i} $$
:::
::: demonstracao
The first $k$ rows always enter. Take row number $i > k$. It enters if, and only if, it is among the $k$ best of the first $i$. In a random order, its rank among those $i$ rows is equally likely to be anything from 1 to $i$. So the probability of being among the $k$ best is $k/i$. The expectation of a sum is the sum of the expectations, even when the events are not independent. Adding from $k+1$ to $n$ gives the formula.
:::

Since $H_n$ grows like the logarithm of $n$, multiplying the table by ten adds about $2.3\,k$ entries, and multiplies nothing. All $n$ rows still have to be read. What almost vanishes is the work of storing.

```svg alt="A slowly rising curve: 56 entries with a thousand rows, 102 with a hundred thousand and 125 with a million" legenda="On the bottom axis, each step multiplies the rows. The number of entries only grows by a little with each multiplication."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M52 24V206H384" stroke="#a9b7c6" stroke-width="2" fill="none"/><polyline points="52.0,192.8 60.2,189.2 68.5,185.5 76.8,181.8 85.0,178.1 93.2,174.3 101.5,170.5 109.8,166.8 118.0,163.0 126.2,159.2 134.5,155.4 142.8,151.6 151.0,147.8 159.2,144.1 167.5,140.3 175.8,136.5 184.0,132.7 192.2,128.9 200.5,125.1 208.8,121.3 217.0,117.5 225.2,113.7 233.5,109.9 241.8,106.1 250.0,102.3 258.2,98.5 266.5,94.7 274.8,90.9 283.0,87.1 291.2,83.3 299.5,79.5 307.8,75.7 316.0,71.9 324.2,68.1 332.5,64.3 340.8,60.5 349.0,56.7 357.2,52.9 365.5,49.1 373.8,45.3 382.0,41.5" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="184.0" cy="132.7" r="5" fill="#facc15"/><text x="184.0" y="120.7" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">56</text><circle cx="316.0" cy="71.9" r="5" fill="#facc15"/><text x="316.0" y="59.9" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">102</text><circle cx="382.0" cy="41.5" r="5" fill="#facc15"/><text x="382.0" y="29.5" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">125</text><text x="52.0" y="226" fill="#a9b7c6" font-size="15" text-anchor="middle">10</text><text x="184.0" y="226" fill="#a9b7c6" font-size="15" text-anchor="middle">1,000</text><text x="316.0" y="226" fill="#a9b7c6" font-size="15" text-anchor="middle">100,000</text><text x="382.0" y="226" fill="#a9b7c6" font-size="15" text-anchor="middle">1m</text><text x="60" y="20" fill="#a9b7c6" font-size="15" text-anchor="start">entries into the heap</text><text x="218" y="250" fill="#a9b7c6" font-size="15" text-anchor="middle">rows read (each step multiplies)</text></svg>
```

::: experimento The formula against a real heap
The program draws orders with a fixed seed and counts the entries. In the last two lines the order is not random: it is the best and the worst possible.
```python rodar
import heapq, random


def entries(values, k):
    heap, total = [], 0
    for v in values:
        if len(heap) < k:
            heapq.heappush(heap, v)
            total += 1
        elif v > heap[0]:
            heapq.heapreplace(heap, v)
            total += 1
    return total


def mean(n, k, times=20):
    added = 0
    for seed in range(times):
        r = random.Random(seed)
        added += entries((r.random() for _ in range(n)), k)
    return added / times


def formula(n, k):
    return k * (1 + sum(1 / i for i in range(k + 1, n + 1)))


for n, k in ((1_000, 10), (100_000, 10), (100_000, 1_000)):
    print(n, k, "measured", mean(n, k), "formula", round(formula(n, k), 1))
print("descending", entries(range(100_000, 0, -1), 10))
print("ascending", entries(range(100_000), 10))
```
:::

The last line is the warning. If the table is already in ascending order and you ask for the largest values, every new row beats all the earlier ones, and the heap is changed a hundred thousand times. The random order is a hypothesis of the theorem. In a table that grows by date, asking for "the most recent" falls exactly into the bad case, if the reading starts from the beginning.

## The worst of the stored values also saves reading
The heap's bound can do more than drop rows. Analytical databases store rows in blocks and note, for each block, the smallest and largest value of each column. If the largest value of a block already loses to the worst of the stored ones, no row in it matters. The whole block can be skipped, unopened.

::: experimento Skipping blocks depends on the order of the visit
There are eight made-up blocks of four books. The calculation is the same in both cases; only the starting block changes.
```python rodar
import heapq

blocks = [
    [90, 120, 95, 110],
    [180, 210, 150, 160],
    [240, 100, 130, 220],
    [310, 280, 300, 290],
    [420, 80, 85, 70],
    [200, 205, 190, 215],
    [60, 75, 65, 55],
    [330, 340, 170, 175],
]


def read(order, k):
    heap, opened = [], 0
    for b in order:
        if len(heap) == k and max(b) <= heap[0]:
            continue
        opened += 1
        for v in b:
            if len(heap) < k:
                heapq.heappush(heap, v)
            elif v > heap[0]:
                heapq.heapreplace(heap, v)
    return sorted(heap, reverse=True), opened


print("in stored order", read(blocks, 2))
best = sorted(blocks, key=max, reverse=True)
print("largest maximum first", read(best, 2))
```
:::

The result is the same, and the work falls from six blocks to two. The second case has a bonus: once one block is skipped, all the following ones are too, because the maximums only go down.

This has been measured in production. Zimmerer and colleagues describe the technique at Snowflake. In the scans where it applied, about 77% of the partitions were skipped on average, and starting with the largest maximums improved the pruning a good deal compared with a random order [@zimmerer2025, p. 8 and 9]. The study is by people who work or worked at the company, and it speaks of that platform.

## When the score combines several columns, you can still stop early
"The 10 books with the largest sum of rating and demand" has no ready-made column to sort by. Suppose there are two lists already sorted, one by rating and one by demand. Fagin, Lotem and Naor analysed a method that goes down both lists at the same time, looks up the full score of each item that appears, and knows when to stop [@fagin2002, p. 1 and 2].

::: teorema The threshold lets you stop without looking at the rest
Let the total score be a function that never falls when one of the scores rises. After going down to the same depth in every list, call $\tau$ the total score of an item that had the last value seen in each one. If there are already $k$ seen items with a total of at least $\tau$, the $k$ best among those seen are a correct answer.
:::
::: demonstracao
An item not yet seen in any list lies below the current point in all of them. So each of its scores is at most the last value seen in that list. Since the total does not fall when a score rises, its total is at most $\tau$. There are already $k$ items with at least that much, and no hidden item beats any of them.
:::

::: experimento Ten thousand items, few rows read
The scores are drawn with a fixed seed. In the second case, an item that does well in one list does badly in the other.
```python rodar
import random


def threshold(a, b, k):
    n = len(a)
    la = sorted(range(n), key=lambda i: -a[i])
    lb = sorted(range(n), key=lambda i: -b[i])
    total = {}
    for depth in range(n):
        for i in (la[depth], lb[depth]):
            total[i] = a[i] + b[i]
        tau = a[la[depth]] + b[lb[depth]]
        best = sorted(total.values(), reverse=True)[:k]
        if len(best) == k and best[-1] >= tau:
            break
    sums = (x + y for x, y in zip(a, b))
    right = sorted(sums, reverse=True)[:k]
    return depth + 1, best == right


def scores(n):
    r = random.Random(7)
    a = [r.random() for _ in range(n)]
    b = [r.random() for _ in range(n)]
    return a, b, [1 - x + r.random() / 100 for x in a]


a, b, opposite = scores(10_000)
print("unrelated scores", threshold(a, b, 10))
print("opposite scores", threshold(a, opposite, 10))
```
:::

The first number on each line is the depth reached, and `True` confirms that the answer is the same as with a full sort. With opposite scores almost nothing is saved: it has to go down to the middle. The authors prove that, in their cost model, no algorithm that is always right and only looks up items already found in the lists wins by more than a constant factor, on any database [@fagin2002, theorem 6.1]. In other words, in the second case the data are to blame, not the method.

## What people really ask for
The same paper on Snowflake classified the `SELECT` statements of three days in November 2024 across the platform, by the shape of the text [@zimmerer2025, table 1 and figure 6]:

| Shape of the query | Share of `SELECT` statements |
|---|---|
| `LIMIT` without `ORDER BY` | 2.60% |
| `ORDER BY` with `LIMIT` | 5.55% |

Among queries with a limit above zero, 97% ask for at most 10,000 rows.

The first line of the table is surprising after all this lesson has said against `LIMIT` without an order. The paper gives legitimate uses: looking at a sample of an unknown table, or a tool that adds a limit of its own accord. There is even `LIMIT 0`, used to find out the column names without fetching a single row [@zimmerer2025, p. 6]. The rule becomes more precise: `LIMIT` without an order is for **looking**, not for **answering**.

One more figure from the study is worth keeping. `WHERE` is where the savings live: in 36% of the queries with a filter, pruning by minimum and maximum removed around 90% of the partitions or more [@zimmerer2025, p. 5]. The lesson [aula:particao] shows how to organise files so that this happens.

## Pages that skip rows cost more and more
A site shows 20 books per page with `LIMIT 20 OFFSET 40`, that is, skip 40 and show 20. The PostgreSQL documentation warns that the skipped rows still have to be computed [@pglimit]. Page number $i$ requires producing $20\,i$ rows. Reading the first $P$ pages of size $k$ produces

$$ \sum_{i=1}^{P} k\,i = \frac{k\,P\,(P+1)}{2} $$

rows. With a thousand pages of 20, that is 10,010,000 rows produced to show 20,000. The growth is quadratic. There is a repair that also mends a defect in the result, and it is in the part on what breaks.

# linhas
## `SELECT`: when two clauses can swap places
The lesson's filter uses `year`, which does not appear in the result. If the projection came first, `year` would already be gone. In other cases the swap is possible, and the database uses it to carry less data.

::: teorema Filter and projection swap places
If the condition $p$ uses only columns of $A$, then $\sigma_p(\pi_A(R)) = \pi_A(\sigma_p(R))$ for every table $R$, repeats and all.
:::
::: demonstracao
Count the copies of a row $u$ on both sides. On the left, $[p(u)] \cdot \sum_{t.A=u} R(t)$. On the right, $\sum_{t.A=u} R(t)\cdot[p(t)]$. In every row $t$ with $t.A = u$, the condition $p$ looks only at the columns of $A$, so $[p(t)] = [p(u)]$. That factor comes out of the sum, and the two sides are equal.
:::

The proof is short because the definition by counting does the work. That is the advantage of treating a table as a function: a rewrite rule becomes an identity of sums and products. Chu and colleagues automated this kind of proof and verified 62 of 68 correct rewrite rules, taken from papers and from an open-source optimiser [@chu2018, p. 2].

With `LIMIT` the swap fails, and that defines what it is. Filtering the two longest is not the same as taking the two longest among the filtered.

```sql rodar
CREATE TABLE books (title VARCHAR, year INTEGER, pages INTEGER);
INSERT INTO books VALUES
  ('Upriver', 2004, 310), ('Window garden', 2015, 120),
  ('Map of sound', 2021, 240), ('Market night', 2010, 180),
  ('The old bridge', 1998, 420), ('Clay house', 2015, 90);

-- filter, then cut: the lesson's query
SELECT title FROM books WHERE year >= 2010
ORDER BY pages DESC LIMIT 2;

-- cut, then filter
SELECT count(*) AS left_over FROM
  (SELECT * FROM books ORDER BY pages DESC LIMIT 2)
WHERE year >= 2010;
```

The two longest books of the whole table are from 1998 and 2004. Neither passes the filter.

## `WHERE`: the order of the conditions belongs to the database, not to you
Anyone coming from a programming language reads `x > 0 AND 10 / x > 1` from left to right and concludes that the first condition protects the second. In SQL that guarantee does not exist. The PostgreSQL documentation says that the order of evaluation of the parts of an expression is not defined, and uses almost this example to warn of the danger. It recommends `CASE` when the order is essential or, better still, rewriting the calculation so that there is no division [@pgexpr].

The database reserves this freedom because it is worth a great deal. Imagine three conditions on photos of book covers: compare the year, look for a word in the title, and recognise a face in the picture. The last may cost a thousand times more than the first. Running it first would be a disaster, even if it was written first.

Suppose condition $i$ costs $c_i > 0$ per row and lets through a fraction $s_i$ of the rows, and that the fractions are independent. Evaluating in the order $1, 2, \dots, m$, stopping at the first that fails, costs on average, per row:

$$ C = c_1 + s_1 c_2 + s_1 s_2 c_3 + \dots + s_1 s_2 \cdots s_{m-1}\, c_m $$

::: teorema The best order comes from a single score per condition
The cost $C$ is lowest when the conditions are evaluated in ascending order of

$$ \text{score}_i = \frac{s_i - 1}{c_i} $$
:::
::: demonstracao
Take two neighbouring conditions, $i$ and then $j$, and call $F$ the fraction of rows that reaches them. The pair costs $F(c_i + s_i c_j)$. Swapped, it costs $F(c_j + s_j c_i)$. What comes before does not change. Nor does what comes after, because it receives the same fraction $F s_i s_j$. The order $i, j$ is better or equal when

$$ c_i + s_i c_j \le c_j + s_j c_i \iff c_j (s_i - 1) \le c_i (s_j - 1) \iff \frac{s_i - 1}{c_i} \le \frac{s_j - 1}{c_j} $$

where the last step divides by $c_i c_j > 0$. Now start from any order. While there are neighbours out of score order, swap them: no swap raises the cost, and after a finite number of them the list is sorted by score. So the order by score costs at most as much as the starting one, whatever it was.
:::

The result is due to Smith, in 1956, for the problem of ordering jobs on one machine. Hellerstein and Stonebraker brought it to query filters, under the name *rank*, and extended the idea to queries with joins [@hellerstein1993, p. 5]. The score says something that intuition gets wrong: the winner is neither the cheapest condition nor the one that removes most, but the one that removes most **per unit of cost**.

::: exemplo Three conditions and six orders
With made-up numbers: year costs 1 and lets through 0.5; title costs 20 and lets through 0.1; photo costs 1,000 and lets through 0.01. The scores are $-0.5$, $-0.045$ and $-0.00099$. The order year, title, photo costs $1 + 0.5 \cdot 20 + 0.05 \cdot 1000 = 61$ per row. The order photo, title, year costs $1000 + 0.01 \cdot 20 + 0.001 \cdot 1 = 1000.201$. The worst is more than 16 times the best, with the same result.
:::

The fragile assumption is independence. If every 2015 book has "garden" in its title, the second condition removes nothing after the first, and the score lies. Estimating a combination of conditions is a hard and old problem; the lesson [aula:indice] shows where it turns up in the plan.

## `ORDER BY`: a tie is an answer you did not give
Sorting compares rows by a key. Two rows with the same key are **equivalent** to it, and nothing was said about which comes first. The DuckDB documentation points out that its `ORDER BY` may not be stable, meaning that it may change the original order of tied rows [@duckorder].

::: teorema How many answers a `LIMIT` allows
Sort $n$ different rows by a key and keep the first $k \le n$. Let $c$ be the key at position $k$, $a$ the number of rows with a key strictly before $c$, and $m$ the number of rows with a key equal to $c$. Then the number of sets of rows that the query may return is exactly

$$ \binom{m}{k - a} $$

and the answer is unique if, and only if, $k - a = m$.
:::
::: demonstracao
The $a$ earlier rows take positions 1 to $a$ in any valid sort, and $a < k$, because position $k$ has key $c$. So all of them are included. Rows with a key after $c$ come after the $m$ tied ones, and $a + m \ge k$, so none of them is included. That leaves $k - a$ places for the $m$ tied rows. Any choice is possible, because every permutation of the tied rows is a valid sort. The number of choices is the binomial. Since $1 \le k - a \le m$, it equals 1 only when $k - a = m$.
:::

```svg alt="Six years in order; the LIMIT 4 cut falls between the two 2015 books" legenda="The green ones are included in every run. The cut goes through the yellow group: there is one place for two books that the sort sees as equal."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><rect x="22" y="70" width="52" height="62" rx="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="48" y="107" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">1998</text><rect x="82" y="70" width="52" height="62" rx="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="108" y="107" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2004</text><rect x="142" y="70" width="52" height="62" rx="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="168" y="107" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2010</text><rect x="202" y="70" width="52" height="62" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="228" y="107" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">2015</text><rect x="262" y="70" width="52" height="62" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="288" y="107" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">2015</text><rect x="322" y="70" width="52" height="62" rx="8" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="348" y="107" fill="#6b7785" font-size="16" text-anchor="middle" font-weight="700">2021</text><path d="M258 46V156" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><text x="258" y="36" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">LIMIT 4</text><path d="M22 150H190" stroke="#34d399" stroke-width="3"/><text x="106" y="172" fill="#34d399" font-size="15" text-anchor="middle">always included</text><path d="M202 164H314" stroke="#facc15" stroke-width="3"/><text x="258" y="186" fill="#facc15" font-size="15" text-anchor="middle">tie</text><text x="200" y="216" fill="#a9b7c6" font-size="15" text-anchor="middle">1 place for 2 books: 2 answers</text></svg>
```

The remedy comes out of the theorem. Add to the end of `ORDER BY` a column, or a group of columns, that never repeats. Then $m = 1$, and the answer is unique for any $k$. That is what the solution to the challenge did with the title, assuming no two titles are the same. The PostgreSQL documentation asks for the same thing: with `LIMIT`, use an ordering that fixes a unique sequence [@pglimit].

There is another honest way out, which is to return all the tied rows. The standard has `FETCH FIRST 4 ROWS WITH TIES`, accepted by PostgreSQL [@pgselect]. The DuckDB used in the lesson does not accept that wording, but the rank of each row solves it. The function `rank()` is explained in [aula:janela].

::: experimento Every possible answer of a cut
The program generates every valid sort of the lesson's years, takes the first four and counts the different sets. Then it compares with the formula.
```python rodar
from itertools import permutations
from math import comb

books = [
    ("Upriver", 2004),
    ("Window garden", 2015),
    ("Map of sound", 2021),
    ("Market night", 2010),
    ("The old bridge", 1998),
    ("Clay house", 2015),
]


def answers(k):
    seen = set()
    for p in permutations(books):
        years = [year for _, year in p]
        if years == sorted(years):
            seen.add(frozenset(title for title, _ in p[:k]))
    return len(seen)


def formula(k):
    years = sorted(year for _, year in books)
    c = years[k - 1]
    return comb(years.count(c), k - sum(y < c for y in years))


for k in range(1, 7):
    print(k, answers(k), formula(k))
```
:::

Only the cut at four is ambiguous. That is why this defect takes so long to appear: it depends on the value of $k$ and on the data of the day.

## An order with several columns becomes a comparison of bytes
`ORDER BY year DESC, title` asks for a comparison with different rules per column: direction, type, position of nulls. Evaluating those rules for every pair of rows is slow. Databases use an old trick, which Kuiper and Mühleisen trace back to System R: turn the whole key into a sequence of bytes whose order is the order requested [@kuiper2023, p. 7]. After that, comparing two rows means comparing bytes from left to right.

The trick has three pieces. The number is written with its most significant byte first. To reverse the direction, every bit is flipped. The text gets an end marker smaller than any letter, so that the shorter one comes first.

::: experimento One byte key instead of three rules
For text with accents, the key would store the weights of the collation. Here we use plain text.
```python rodar
books = [
    ("Upriver", 2004),
    ("Window garden", 2015),
    ("Map of sound", 2021),
    ("Market night", 2010),
    ("The old bridge", 1998),
    ("Clay house", 2015),
]


def key(title, year):
    number = year.to_bytes(4, "big")
    flipped = bytes(255 - b for b in number)
    return flipped + title.encode() + b"\x00"


by_bytes = sorted(books, key=lambda x: key(*x))
by_rules = sorted(books, key=lambda x: (-x[1], x[0]))
print(by_bytes == by_rules)
for title, year in by_bytes[:3]:
    print(key(title, year)[:8].hex(" "), year, title)
```
:::

In DuckDB this idea is part of a sorter that works with rows, although the database stores columns. In the authors' tests, sorting rows was almost always more efficient, even after paying for the conversion there and back [@kuiper2023, p. 1]. The tests used generated integers and a synthetic data set, and both authors work on DuckDB itself.

## The order of text depends on who reads it
For numbers, "smaller" has a single meaning. For text it does not. The most basic comparison looks at the numbers of the characters, and there every unaccented capital comes before every small letter, and accented letters come after both. The rule that says how to compare text is called a **collation**.

```sql rodar
CREATE TABLE words AS
  SELECT unnest(['éclair', 'Zebra', 'eagle', 'Élan', 'edge'])
  AS w;

SELECT string_agg(w, ' ' ORDER BY w) AS by_code FROM words;
SELECT string_agg(w, ' ' ORDER BY w COLLATE NOCASE.NOACCENT)
  AS no_accent
FROM words;
```

The first order is no use for a list of people. The Unicode technical standard on collation shows that there is not even one universal right order: in Swedish, `z` comes before `ö`; in German, `ö` comes before `z`. Within the same language, a dictionary and a phone book may disagree [@uts10, table 1].

This brings an operational risk. The database keeps indexes already sorted by a collation. If an update to the operating system or to a library changes the rule, the stored order stops being valid. That is why PostgreSQL records the version of the collation and warns when it changes, so that the objects that depend on it can be rebuilt [@pgcoll].

The same standard clears up a common confusion. Making the comparison never tie is one thing; making the sort stable is another. The first is a property of the comparison and the second, of the algorithm [@uts10, appendix A].

## Knowing whether two queries are equal goes from routine to impossible
You rewrote a query to make it clearer. Does it still say the same thing? "It gave the same result here" only proves that the two agree on **this** table. Two queries are **equivalent** when they agree on every possible table. How hard it is to decide depends on what the query may use.

::: lema Filters with constants have a complete and finite test
Consider conditions built with `AND`, `OR` and `NOT` from comparisons between an integer column and a constant, without nulls. For each column, put the constants used in order and choose test points: each constant, one integer from each non-empty gap between neighbouring constants, one smaller than all and one larger than all. Two conditions are equivalent if, and only if, they agree on every combination of those points.
:::
::: demonstracao
If they are equivalent, they agree in particular on the test points. For the converse, take any row. Replace the value of each column with the test point of the same region: the constant itself, if equal to it, or the representative of the gap. No comparison with a constant changes its result, because within a region the value is always on the same side of each constant. So each condition gives on the original row the same as on the replaced one. Since the two agree on the replaced row, they agree on the original.
:::

::: experimento Test a few rows and conclude about all of them
The first rewrite is right. The second is the classic stumble of distributing the `NOT` without changing the `OR`.
```python rodar
from itertools import product

original = lambda year, pag: year > 2010 or pag > 300
right = lambda year, pag: not (year <= 2010 and pag <= 300)
wrong = lambda year, pag: not (year <= 2010 or pag <= 300)

years, pages = (2009, 2010, 2011), (299, 300, 301)
for name, other in (("right", right), ("wrong", wrong)):
    failures = [(y, p) for y, p in product(years, pages) if original(y, p) != other(y, p)]
    print(name, len(failures), failures[:3])
```
:::

Nine rows prove the first equivalence for every book in the world. The price appears when there are more columns: with one constant in each of $d$ columns there are $3^d$ combinations. And the lemma stops holding if there are nulls, because the comparison gains a third answer. That is the subject of [aula:null].

When the query starts joining tables, the difficulty rises. Call **conjunctive** a query that uses only equalities linked by `AND`, joins and projection without repeats. The homomorphism theorem, by Chandra and Merlin, says that one such query is contained in another if, and only if, there is a way to map the variables of the second to those of the first that preserves the tables mentioned and the result. That gives an algorithm. But deciding the equivalence of two conjunctive queries is **NP-complete** in their size [@abiteboul1995, p. 115 to 120]. Nobody knows a fast method for every case.

With negation and all the resources of first-order logic, the problem has no solution at all.

::: teorema There is no general checker
No algorithm takes any two queries of the relational calculus and always decides correctly whether they are equivalent [@abiteboul1995, p. 125, corollary 6.3.2].
:::
::: demonstracao The reduction, assuming an earlier result
An earlier theorem in the same chapter, in the spirit of Trakhtenbrot's result for finite structures, states that no algorithm decides whether a query of the calculus returns some row on some finite table. Suppose there were an equivalence checker. Write the query $q_\emptyset$, which never returns anything, for example by asking for a column to be different from itself. Then $q$ returns no row on any table if, and only if, $q$ is equivalent to $q_\emptyset$. The checker would decide the impossible question. So it does not exist.
:::

The practical consequence is threefold. No optimiser always finds the best way to write any given query. No automatic marker can guarantee that your rewrite is right in every case. And tests with varied data are still needed: they find differences, though they do not prove there are none.

## Counting repeats reopens a thirty-year-old problem
Chandra and Merlin's result holds when repeats are discarded. SQL keeps them, and the difference changes the problem.

```sql rodar
CREATE TABLE books (title VARCHAR, year INTEGER);
INSERT INTO books VALUES
  ('Upriver', 2004), ('Window garden', 2015),
  ('Map of sound', 2021), ('Clay house', 2015);

SELECT 'direct' AS query, count(*) AS rows_out,
  count(DISTINCT title) AS titles
FROM books
UNION ALL
SELECT 'paired by year', count(*), count(DISTINCT a.title)
FROM books a JOIN books b ON a.year = b.year
ORDER BY query;
```

As sets of titles, the two queries say the same on any table without null years: every book pairs at least with itself. As multisets they do not: each of the two 2015 books appears twice. The lesson [aula:join] explains the arithmetic.

Now the general question. Given two conjunctive queries, does the first always return at most as many copies of each row as the second? With sets, we know how to decide. With multisets, **nobody knows whether an algorithm exists**. Marcinkowski and Orda recall that the question has been open for thirty years and prove that slightly more general versions of it are undecidable [@marcinkowski2025, p. 1 and 2]. From the other side, a preprint of December 2026 shows that the problem is NP-complete when the contained query has a restricted form, called hierarchical. When the restriction is on the containing query, it is equivalent to a question about inequalities in information theory, whose decidability is also unknown [@comer2026, p. 1 and 2].

It is worth pausing on this. The most common shape of query, with the most common rule about repeats, leads to a yes-or-no question that research cannot answer in general.

# quebre
## Tolerance over quotes turns an error into a wrong result
In DuckDB, a name in double quotes that does not exist causes an error, and that protects you. Not every database does so. SQLite accepts as text a double-quoted name that matches no column. Its own documentation calls this a misfeature, kept because many programs depend on it. It describes the consequence: a misspelt column name becomes text, instead of becoming an error [@sqlitequirks, section 8].

Think of `WHERE "yaer" >= 2010`, with two letters swapped. Under the tolerant rule, the condition compares the word `yaer` with a number, row after row, and the answer has nothing to do with the years. The error message that annoyed you was the good part.

## Skipping rows loses and repeats when the table changes
The arithmetic in the previous part showed that `OFFSET` becomes expensive. The more serious defect is another. The skip counts **positions**, and positions change when someone inserts or deletes a row between one page and the next. Winand describes the case and the repair: instead of saying how many rows to skip, say which was the last one you saw [@winand2014].

```svg alt="Three rows of letters: page 1 shows A, B and C; N enters at the start; page 2 shows C, D and E" legenda="The skip counts positions, and the arrival of N pushed them all along. C, already read, is now fourth and appears again."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="20" y="24" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Page 1: skip 0, show 3</text><rect x="20" y="34" width="44" height="40" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="42" y="60" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">A</text><rect x="72" y="34" width="44" height="40" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="94" y="60" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">B</text><rect x="124" y="34" width="44" height="40" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="146" y="60" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">C</text><rect x="176" y="34" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="198" y="60" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">D</text><rect x="228" y="34" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="250" y="60" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">E</text><rect x="280" y="34" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="302" y="60" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">F</text><text x="20" y="104" fill="#f472b6" font-size="15" text-anchor="start" font-weight="700">Row N arrives at the start</text><rect x="20" y="114" width="44" height="40" rx="7" fill="#17202c" stroke="#f472b6" stroke-width="3"/><text x="42" y="140" fill="#f472b6" font-size="17" text-anchor="middle" font-weight="700">N</text><rect x="72" y="114" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="94" y="140" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">A</text><rect x="124" y="114" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="146" y="140" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">B</text><rect x="176" y="114" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="198" y="140" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">C</text><rect x="228" y="114" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="250" y="140" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">D</text><rect x="280" y="114" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="302" y="140" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">E</text><rect x="332" y="114" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="354" y="140" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">F</text><text x="20" y="184" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Page 2: skip 3, show 3</text><rect x="20" y="194" width="44" height="40" rx="7" fill="#17202c" stroke="#f472b6" stroke-width="3"/><text x="42" y="220" fill="#f472b6" font-size="17" text-anchor="middle" font-weight="700">N</text><rect x="72" y="194" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="94" y="220" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">A</text><rect x="124" y="194" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="146" y="220" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">B</text><rect x="176" y="194" width="44" height="40" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="198" y="220" fill="#fb8b8b" font-size="17" text-anchor="middle" font-weight="700">C</text><rect x="228" y="194" width="44" height="40" rx="7" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="250" y="220" fill="#34d399" font-size="17" text-anchor="middle" font-weight="700">D</text><rect x="280" y="194" width="44" height="40" rx="7" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="302" y="220" fill="#34d399" font-size="17" text-anchor="middle" font-weight="700">E</text><rect x="332" y="194" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="354" y="220" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">F</text><path d="M198 238V252" stroke="#fb8b8b" stroke-width="3"/><text x="198" y="270" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">C appears again</text></svg>
```

::: experimento The same list, two ways to turn the page
Between page 1 and page 2, a new notice arrives at the top of the list.
```sql rodar
CREATE TABLE notices (id INTEGER, day INTEGER);
INSERT INTO notices VALUES (1, 10), (2, 11),
  (3, 11), (4, 12), (5, 13), (6, 13);

-- page 1: the three most recent
SELECT id, day FROM notices ORDER BY day DESC, id DESC LIMIT 3;

INSERT INTO notices VALUES (7, 14);

-- page 2, counting positions
SELECT id, day FROM notices ORDER BY day DESC, id DESC
LIMIT 3 OFFSET 3;

-- page 2, from the last one seen, which was (day 12, id 4)
SELECT id, day FROM notices WHERE (day, id) < (12, 4)
ORDER BY day DESC, id DESC LIMIT 3;
```
:::

The second page by position repeats notice 4. The other carries on from where it stopped. `(day, id) < (12, 4)` compares the day first and uses the `id` only to break ties, by the same logic as `ORDER BY`.

::: teorema Continuing from the last key neither loses nor repeats
Suppose each row has a unique sorting key that never changes. The reading always asks for the first $k$ rows with a key greater than the last one seen, until it gets fewer than $k$. Even if other rows are inserted or deleted along the way, every row that exists throughout the whole reading appears exactly once.
:::
::: demonstracao
Let $v_i$ be the largest key on page $i$ and $v_0$ a value smaller than every key. Page $i$ contains only keys greater than $v_{i-1}$ and at most equal to $v_i$. These ranges do not overlap, so no row appears twice.

Take a row present the whole time, with key $x$. If $x$ does not go beyond the final key, there is a single $i$ with $v_{i-1} < x \le v_i$. When page $i$ was computed, the row was in the table and satisfied the condition. The page brings the smallest keys after $v_{i-1}$, and it reached as far as $v_i \ge x$. So it included $x$. If $x$ goes beyond every key seen up to the last page but one, the last page, which came with fewer than $k$ rows, contains all that remained, this row among them.
:::

The hypotheses are the contract. If the key can change, for instance when sorting by "number of likes", a row can cross the boundary and be lost or repeated. Then the way forward is to read everything from the same version of the table, the subject of [aula:mvcc]. And the technique has a cost in use: you cannot jump straight to page 57.

## The first rows are not a sample
`LIMIT 1000` is a quick way to look at a table, and a poor way to estimate anything. The rows that arrive first are the ones closest to hand, often the oldest.

::: experimento Mean of the first rows against mean of a draw
The table has 100 thousand made-up measurements that grow over time. The third value draws 1% of the rows with a fixed seed and only says whether it came close to the right mean.
```sql rodar
CREATE TABLE measurements AS
  SELECT i, i / 1000 AS val FROM range(100000) t(i);

SELECT round(avg(val), 1) AS everything FROM measurements;
SELECT round(avg(val), 1) AS first_rows FROM
  (SELECT val FROM measurements ORDER BY i LIMIT 1000);
SELECT avg(val) BETWEEN 45 AND 55 AS draw_is_close FROM
  (SELECT val FROM measurements
   TABLESAMPLE bernoulli(1%) REPEATABLE (42));
```
:::

The standard has a request made for this, `TABLESAMPLE`. Note a detail that the PostgreSQL documentation points out: the draw happens **before** `WHERE` [@pgselect]. Drawing 1% and then filtering for a rare area may return zero rows.

## `SELECT *` ties the query to today
The asterisk asks for "whichever columns exist when this runs". While exploring, that is what you want. Inside a program, a new column changes the result without anyone touching the query, and a wide column can multiply the bytes read, because analytical databases store each column separately, as [aula:colunar] shows.

The habit is common. The SQLCheck tool, which looks for bad patterns in SQL, flagged 12,313 uses of the asterisk in public GitHub repositories [@dintyala2020, table 3]. That is a count of alerts, not of defects: the tool does not know whether a given use was a harmless exploration.

## Ties trouble even those who measure artificial intelligence
Systems that translate questions into SQL are assessed by comparing the result of the generated query with that of a reference query. Pourreza and Rafiei examined the references and found this lesson's defect: 16% of the development queries in two widely used data sets, Spider and BIRD, use `LIMIT 1` in a way that may hide a tie [@pourreza2023, table 1]. An answer that returns both tied rows is marked as wrong.

They rewrote the references to return all the tied rows and mended ambiguous grouping, which touched 16% to 20% of the queries. Compared with the originals, the corrected references themselves did not reach 100%: they stood at 92.3% on Spider and 96.87% on BIRD [@pourreza2023, table 2]. That is an artificial ceiling: a perfect system would lose points.

The larger problem came later. A 2026 audit found annotation errors in 52.8% of the examples in one part of BIRD and in 62.8% of the examples in one part of Spider 2.0. When 100 randomly drawn examples were corrected and 16 systems were assessed again, their ranking moved by up to nine places [@jin2026, p. 1 and 2]. The work is still a preprint, and the same team defined what counts as an error. The message holds even with that discount: saying whether a query answers the question is hard even for specialists.

::: limite From the laboratory to your database
On Spider 2.0, with large schemas and long company-style queries, the best system tested in the publication solved 21.3% of the tasks, against 91.2% on the original Spider [@lei2024, p. 1]. In Nascimento's dissertation, at PUC-Rio in Brazil, replacing the original schema with views that had clear names improved accuracy a good deal on a real database, measured on 100 questions [@nascimento2024, p. 67 to 71]. These numbers age fast, because the models change. What ages slowly is the cause: obscure names and ambiguous questions hinder people and machines alike.
:::

## When `ORDER BY` with `LIMIT` is the wrong question
Sorting requires every preference to fit in one queue. "I want a short and recent book" does not fit: a 90-page book from 2015 and a 240-page one from 2021 have no winner. Adding invented weights creates a queue, but hides the choice.

There is a line of research that puts preferences inside the query. Pereira, at the Federal University of Uberlândia in Brazil, implemented in the core of PostgreSQL an extension where you write conditional preferences, such as "if it is a novel, I prefer the short one", and the query returns the rows that no other row beats [@pereira2011, p. 15 and 17 of the PDF]. The idea did not enter the common use of SQL. It serves as a reminder: before `LIMIT 1`, ask whether there really is a first place.

## The director's list and the query's list
Changing one column in `ORDER BY` changes who comes first. Sometimes it also changes a promise that someone has already made. The water company, the people and the numbers in this scene are fictional.

Renato is the director of operations. At a residents' assembly he said that the three streets in the worst state would get new pipes, and that all three were in Vila Nova. On Monday he asked Jussara, who looks after the data: "pull me the list so I can attach it". She wrote two queries, because "worst state" fitted two columns.

```sql rodar
CREATE TABLE streets (street VARCHAR, district VARCHAR,
  complaints INTEGER, loss_m3 INTEGER);
INSERT INTO streets VALUES
  ('Acacia', 'Vila Nova', 41, 120), ('Elm', 'Vila Nova', 38, 95),
  ('Jasmine', 'Vila Nova', 35, 110), ('Quay', 'Porto Velho', 6, 640),
  ('Pottery', 'Porto Velho', 4, 580), ('Railway', 'Engenho', 9, 510),
  ('Lookout', 'Engenho', 12, 130);

SELECT street, district, complaints FROM streets
ORDER BY complaints DESC, street LIMIT 3;

SELECT street, district, loss_m3 FROM streets
ORDER BY loss_m3 DESC, street LIMIT 3;
```

The two lists have no street in common. The first confirms Renato. The second says his streets lose 325 cubic metres a week, and three others lose 1,730.

The poorest reading of this scene is "the boss was wrong, and the data proved it". Renato has listened to people who turn on the tap and get no water, and 41 complaints are real people. He also knows something the table does not say: Vila Nova has already agreed to close its streets for the works, and the other districts have not been consulted yet. Jussara, for her part, knows that complaints measure two things, the pipe and the habit of complaining. Vila Nova has an association and an app. In Porto Velho, the telephone at the service point has been broken since May. Four complaints there may mean "all is well" or "nobody answers".

### Three ways to deliver the answer
| Path | In favour | The price |
|---|---|---|
| Send only the list requested | it is what was asked for, and it arrives on time | Jussara knows something that changes the decision and has not said so |
| Show both at Thursday's meeting | everyone sees them at once | Renato finds out in public that he promised on half the story, and will defend the promise |
| Take both to him beforehand, with a proposal | he can change his mind without an audience | if he tells her to put the second list away, Jussara has a bigger problem |

She chose the third and asked for ten minutes. She began with what he had right: "By number of complaints, the three are in Vila Nova, as you said. By water lost, they are three others, and they lose five times as much. I need to know which of the two questions the attachment answers. If it helps, we could do Acacia now, because the promise was public, and swap the other two for Quay and Pottery".

Renato did not thank her. He asked why she had not said so before the assembly. It was a fair question, and so was the answer: nobody had asked for the list. In the end he accepted the swap and went back to Vila Nova to explain. Work on Quay would start a month later, waiting for the residents there, and two streets in Vila Nova would wait six. Jussara went along and heard the complaint from Jasmine, which had 35 complaints and a point. The best way out took works away from people who were counting on them.

And if he had said "send only the first"? Then the attachment would carry its true title: "three streets with the most complaints". Writing the criterion into the name of the list accuses nobody, and stops it from answering another question.

### What research helps us to see
Samir Passi and Steven Jackson spent six months with a company's data team. In one presentation, the data leadership asked whether the results matched the business people's intuition. They did, and that weighed more than the accuracy measure, mentioned once in an hour of meeting [@passi2018, p. 11]. For the authors, intuition works as a reality check and can also hide what nobody expected to find [@passi2018, p. 13]. Here it cuts both ways: Renato's caught the politics of the works; Jussara's caught the broken telephone.

And why would someone in charge take useful information badly? Nathanael Fast, Ethan Burris and Caroline Bartel compared managers. Those who felt less able to do what the post demands asked for less input. In an experiment, provoking that feeling led people to rate those who spoke up more harshly [@fast2014]. We read the abstract. The study compares groups, and does not entitle anyone to diagnose their own boss. What it suggests is some care over form: a list that arrives as "you were wrong" is a threat, and the same list with a way out attached gives people something to do. The fact stays whole in both.

::: exercicio The second list
A head teacher asked for "the five classes with the most absences", to call the families in. You saw that, as a **proportion** of pupils, they are five others, and that two on her list are there because the classes are large. Write what you would say before the meeting, in up to five sentences.
:::
::: solucao
One version: "Here are the five classes with the most absences in total. Two of them are the largest in the school, and as a proportion they are absent less than average. If the idea is to call families in, I suggest the list by proportion, which is attached, with the number of pupils alongside. Class 7B is on both, and I would start there. What have you seen in the others that the table doesn't show?"

**Marking, from 0 to 5.** Delivers what was asked for (1). States the difference with a fact, without adjectives (1). Links each list to the use it will have (1). Offers a next step she can accept now (1). Asks what she knows and the table does not (1). Swapping the list on your own account and mentioning it in a footnote loses two points: the choice was hers.
:::

**One step up.** A principal stops arguing about the list and argues about the rule: a criterion written before each round of works, with complaints and losses side by side, and the number of contact channels in each district. A director notices that Renato promised first and asked for the data afterwards. If that is always the order, the query can only confirm or annoy, and people who work with data soon learn which of the two is welcome.

# agora
## Exercises from the basics to qualifying level
The first three can be solved on paper. Try them before you open the solution.

::: exercicio Read in the order of meaning
On the lesson's table, say how many rows and how many columns come out of `SELECT year, pages FROM books WHERE title > 'N' ORDER BY pages LIMIT 10`. The titles are Upriver, Window garden, Map of sound, Market night, The old bridge and Clay house.
:::
::: solucao
First the filter. In alphabetical order, the titles after `N` pass: The old bridge, Upriver and Window garden. A title that began with `N`, such as `'North'`, would also pass, because `'North'` is greater than `'N'`: when one text is the beginning of another, the shorter comes first. That makes 3 rows. `LIMIT 10` adds nothing. Out come 3 rows and 2 columns, from 120 to 420 pages.
:::

::: exercicio Count the possible answers
A table of entries has the marks 9, 8, 8, 8, 7, 7, 5. How many different sets of rows can `ORDER BY mark DESC LIMIT k` return for $k = 1, 2, 3, 4, 5$? For which $k$ is the answer unique?
:::
::: solucao
Use $\binom{m}{k-a}$. For $k=1$: the key is 9, $a=0$, $m=1$, which gives 1. For $k=2$: the key is 8, $a=1$, $m=3$, which gives $\binom{3}{1}=3$. For $k=3$: $\binom{3}{2}=3$. For $k=4$: $\binom{3}{3}=1$. For $k=5$: the key is 7, $a=4$, $m=2$, which gives $\binom{2}{1}=2$. It is unique for $k=1$ and $k=4$, the cuts that fall between groups of marks.
:::

::: exercicio Order conditions by what they yield
Condition A costs 2 and lets through 0.9. Condition B costs 10 and lets through 0.2. Condition C costs 4 and lets through 0.5. They are independent. What is the best order, how much does it cost per row, and how much is lost by running the cheapest first and the others in their best order?
:::
::: solucao
The scores are $A = -0.1/2 = -0.05$, $B = -0.8/10 = -0.08$ and $C = -0.5/4 = -0.125$. From lowest to highest: C, B, A.

Cost of C, B, A: $4 + 0.5 \cdot 10 + 0.5 \cdot 0.2 \cdot 2 = 4 + 5 + 0.2 = 9.2$.

Cost of A, C, B: $2 + 0.9 \cdot 4 + 0.9 \cdot 0.5 \cdot 10 = 2 + 3.6 + 4.5 = 10.1$. The cheapest one, A, removes hardly any rows, and putting it first costs almost 10% more.
:::

::: exercicio Turn the page with mixed directions
A list uses `ORDER BY year DESC, title ASC`. The last row seen was `(2015, 'Clay house')`. Write the condition for the next page. Why is `(year, title) < (2015, 'Clay house')` wrong?
:::
::: solucao
Comparing pairs uses the same direction for both columns, and here the year goes down while the title goes up. Write it in full: either the year is smaller, or it is equal and the title comes later.
```sql rodar
CREATE TABLE books (title VARCHAR, year INTEGER);
INSERT INTO books VALUES
  ('Upriver', 2004), ('Window garden', 2015),
  ('Map of sound', 2021), ('Market night', 2010),
  ('The old bridge', 1998), ('Clay house', 2015);

SELECT title, year FROM books
WHERE year < 2015 OR (year = 2015 AND title > 'Clay house')
ORDER BY year DESC, title LIMIT 2;
```
The version with pairs would ask for titles **smaller** than Clay house in 2015 and would lose Window garden. The pair (year, title) has to be unique. If two books are equal on both, add an identifier.
:::

::: exercicio How many blocks to open
You want the 3 largest values. There are five blocks of 100 rows, with (minimum, maximum): (10, 50), (40, 90), (85, 99), (5, 30), (60, 88). All the values are different. Starting with the largest maximum, which blocks will certainly not be opened, without knowing anything else?
:::
::: solucao
Open (85, 99) first. It has 100 rows, all of them at least 85, so the worst of the three stored values is greater than 85. Blocks with a maximum of up to 85 are ruled out: (10, 50) and (5, 30). For (60, 88) and (40, 90) you cannot say: it depends on whether the third largest value of the first block is above 88 and above 90. In practice it almost always is, but "almost always" is no guarantee. Zimmerer and colleagues use this same reasoning, with the minimums of blocks that satisfy the filter entirely, to start with a bound before opening the first one [@zimmerer2025, p. 9].
:::

::: exercicio Qualifying level: split the top-k between machines
The rows are divided among $m$ machines, with all keys different. Write $\text{top}_k(X)$ for the $k$ best rows of $X$, or all of them if there are fewer than $k$. (a) Prove that $\text{top}_k(X \cup Y) = \text{top}_k(\text{top}_k(X) \cup \text{top}_k(Y))$ for $X$ and $Y$ with no rows in common. (b) How many rows travel to the machine that puts everything together? (c) Prove that no machine can safely send fewer than $k$ rows without knowing anything about the others. (d) Does the identity hold if there is a `WHERE` before the cut?
:::
::: solucao
**(a)** Let $r$ be a row of $\text{top}_k(X \cup Y)$, and suppose it comes from $X$. Fewer than $k$ rows of $X \cup Y$ beat it, so fewer than $k$ rows of $X$ beat it, and $r$ is in $\text{top}_k(X)$. The same goes for $Y$. So every row on the left side is in $Z = \text{top}_k(X) \cup \text{top}_k(Y)$. Since $Z$ is part of $X \cup Y$, the rows that beat $r$ in $Z$ are at most those that beat it in the whole, fewer than $k$, and $r$ is in $\text{top}_k(Z)$. This proves that the left is contained in the right. Both sides have the same size: if $|X \cup Y| \ge k$, then $|Z| \ge k$ and both have $k$ rows; if not, nothing was cut and both are the whole set. Contained and of the same size means equal.

**(b)** Repeating the identity, each machine sends at most $k$ rows: $m\,k$ in total, whatever the size of the table.

**(c)** Suppose a machine with at least $k$ rows sends only $k-1$. One of its $k$ best was left behind. If every row on the other machines is worse than its own, that row belongs to the answer and was lost. The machine has no way to rule this case out.

**(d)** It holds if each machine filters **before** its cut, because then $X$ and $Y$ are the parts already filtered. It does not hold if the filter comes afterwards: that is the swap which the line-by-line part showed to be false.
:::

## A research plan that fits in three weeks
**Question.** In an open-source project that uses SQL, how many queries with `LIMIT` have a unique answer?

1. Choose 3 to 5 projects with a published schema and extract the queries with `LIMIT`.
2. Classify each one: no `ORDER BY`; with an order that contains no declared unique key; with an order that contains one.
3. For the second group, use the theorem: with the project's own sample data, measure for how many values of $k$ the cut goes through a tie.
4. Separate them by purpose: sample, pagination, "the largest". Two people classify without seeing each other's answers, and you report the agreement.

**Threats to validity.** Open projects do not represent company systems. A uniqueness that exists in the business and was not declared in the schema will make the query look ambiguous. Sample data have fewer ties than real data, or more. State this next to the number.

# lembrar
## What is proved, what was measured and what is a choice
| Statement | Kind | Where it stops holding |
|---|---|---|
| Filter and projection swap when the filter uses only projected columns | proved in this lesson | with a `LIMIT` in between |
| A unique key at the end of `ORDER BY` fixes the answer | proved in this lesson | if the "unique key" is not really unique |
| The best order of conditions is that of the score $(s-1)/c$ | proved | conditions that depend on one another |
| The heap receives about $k \ln(n/k)$ new entries | proved | a table already sorted in the bad direction |
| There is no general equivalence checker | proved | filters with constants, which have a finite test |
| Skipping partitions in top-k saves about 77% | measured on one platform, in 2024 | data without useful grouping, other systems |
| 72% of wrong queries fail in `WHERE` | measured on a few dozen students | professionals, other exercises |
| Avoid `SELECT *` inside programs | recommendation | exploration |

## The database may promise more than the standard, and that is your decision
The rule of this lesson is not to rely on order without `ORDER BY`. It is the position of PostgreSQL, which warns that the real order depends on the plan and on the disk [@pgorder]. DuckDB, where the examples run, promises more. Its documentation lists the parts that preserve the original order, among them `WHERE` and `LIMIT` over a single table. It also says that joins and grouping do not, and that a setting turns the guarantee off [@duckorder].

::: debate Should you use a promise made by the product?
Those who write for a single database can use the promise and save time and memory. Those who need to change databases, or do not control the setting, should write the `ORDER BY`. Codd's argument against ordering dependence was exactly this: programs that take advantage of it fail when it has to change [@codd1970, p. 378]. This lesson's reading is that `ORDER BY` is cheap when the data are already in order, and that forgetting it is expensive when they no longer are. If you decide to use the promise, write next to the query that it depends on it.
:::

## Open problems and how to attack them
::: aberto When two different answers are both right
Assessing systems that generate SQL assumes one reference answer. Ties and ambiguous questions break that assumption, and the 2026 audit shows that the effect changes rankings [@pourreza2023; @jin2026].

**Question:** can we assess against the set of acceptable answers, and not against one? **Method:** for the queries with `LIMIT`, generate every answer the theorem allows and accept any of them. **Data:** the part of BIRD already corrected. **Threat:** this solves the tie, which is ambiguity in the query, and not ambiguity in the question. **What would change the conclusion:** if few systems gained points from the change, ties would be a small problem in practice.
:::

::: aberto Containment with repeats
Is there an algorithm that decides whether one conjunctive query is contained in another when repeats count? The question has been open for three decades [@marcinkowski2025; @comer2026].

**How it is investigated:** from two sides. From one, widening the classes that have an algorithm, such as the hierarchical one. From the other, gradually weakening the generalisations already proved undecidable. **Data:** none; the work is proof. **What one person can do in a month:** program the search for counterexamples in small tables and see for which pairs of queries it takes long to find one. **Limit:** not finding a counterexample proves nothing.
:::

::: aberto Stopping early when no block serves whole
Zimmerer and colleagues can stop early on a `LIMIT` with a filter when there is a block in which every row passes. When there is none, they say that considerable room for improvement remains [@zimmerer2025, p. 7].

**Question:** with small histograms per block, how many fewer blocks are opened? **Method:** simulate on public data with three levels of grouping. **Threat:** estimates assume independence between columns. **What would change the conclusion:** if the cost of maintaining the histograms on writes exceeded the reading saved.
:::

::: aberto Does the order of the clauses really hinder learners?
The proposals for new syntax rest on analysis of the language and on counts of errors [@shute2024; @neumann2024]. In this search, we did not find a controlled experiment that compares the two ways of writing with the same people and the same questions.

**Method:** randomly assign beginners to two groups, with the same content and only the syntax different. **Measure:** correctness of the result, and not only absence of writing errors, plus correctness a month later. **Threat:** anyone who has seen SQL carries the habit, and novelty may cheer one group on. **What would change the conclusion:** if `WHERE` errors stayed the same, syntax would explain little of the problem.
:::

## Where to take this
The next lesson, [aula:null], adds the third answer of a comparison and breaks the lemma of the finite test. In [aula:groupby], the question "what is a row of the result?" starts to apply to groups. [aula:join] uses the same counting of copies to predict the size of a join. When the query is right and slow, go to [aula:indice].
