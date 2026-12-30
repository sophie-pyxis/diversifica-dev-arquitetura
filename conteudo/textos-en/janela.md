# ideia
## A window is a function of three choices: partition, order and frame
The lesson showed the effect. What is missing is a definition that lets you predict any case, including the surprising ones. It has three ingredients, and each answers a different question.

- **Partition**: which rows can see each other? `PARTITION BY` splits the table into groups that exchange no information.
- **Order**: who comes before whom within the group? `ORDER BY` inside `OVER` creates a sequence.
- **Frame**: which stretch of that sequence goes into the calculation for the current row? This is the clause that starts with `ROWS`, `RANGE` or `GROUPS`.

::: definicao Window operator
Take a table $r$, with repeats allowed, partition attributes $P$, an ordering list $O$, a frame rule $w$ and a function $f$. The operator splits $r$ into partitions $P_1, \dots, P_m$, one per distinct value of $P$. It sorts each $P_j$ by $O$ and gets a sequence $S_j$ of length $n_j$. For each position $i$ of $S_j$, the rule $w$ picks a set of positions $w_i(S_j)$. The row at position $i$ comes out once, with one more column: the value of $f$ over the rows of $S_j$ at positions $w_i(S_j)$.
:::

The definition follows Lindner, Naumann and Lerner, who divide the operator into six phases: partition, sort, frame, aggregate, emit and collect [@lindner2026, p. 3 of the open version]. Two consequences follow without any arithmetic.

**The row count does not change.** Each input row belongs to one partition, holds one position and is emitted once. Six go in, six come out. That is the answer to this lesson's prediction, now with the reason.

**The result has no order.** The collecting phase returns a table, and a table promises no order. The `ORDER BY` inside `OVER` orders the calculation; the one at the end of the query orders the screen. The DuckDB documentation gives the same warning [@duckdbjanela].

### Why a new operator was needed
A central rule of SQL is that the order of rows between operators is undefined. It gives the database freedom and makes questions about the neighbouring row hard to write [@leis2015, p. 1059]. Before windows, a running total needed a subquery for every row. The same authors note that `GROUP BY` does not solve this, because each row defines its own window [@leis2015, p. 1058].

Window functions entered the standard as an optional amendment to SQL:1999 and were fully incorporated in SQL:2003. Oracle offered them in 1999, DB2 in 2000, SQL Server in 2005 and PostgreSQL in 2009 [@leis2015, p. 1067]. SQL:2011 added, among other things, the frame measured in groups, which comes up next [@zemke2012, p. 73].

## Every window can be written as a join of the table with itself
Bača sums up the place of windows well: they do not extend what SQL can express; they make it easier to write and to read [@baca2024, p. 2162]. The translation is worth seeing, because it works as an executable definition: when you doubt a result, rewrite it and compare.

For the default frame, the running total of a row $a$ is the sum of the rows $b$ in the same partition that do not come after it in the order:

$$ s(a) = \sum_{b \,:\, b.P = a.P \;\wedge\; b.O \le a.O} b.v $$

::: experimento The window and the subquery give the same number
There are 500 made-up rows, with 7 partitions and many ties in the order. The query works out the running total both ways and counts the rows on which they agree.
```sql rodar
CREATE TABLE t AS
  SELECT i AS id, i % 7 AS p, (i * i) % 11 AS o, i % 13 AS v
  FROM range(500) AS r(i);

WITH windowed AS (
  SELECT id, sum(v) OVER (PARTITION BY p ORDER BY o) AS s FROM t
), subquery AS (
  SELECT a.id, (SELECT sum(b.v) FROM t AS b
                WHERE b.p = a.p AND b.o <= a.o) AS s
  FROM t AS a
)
SELECT count(*) AS total_rows,
  count(*) FILTER (WHERE windowed.s = subquery.s) AS equal_rows
FROM windowed JOIN subquery USING (id);
```
:::

The sign is $\le$, not $<$, and the comparison uses the ordering value, not the position. That is why all tied rows receive the same sum, which already includes the rows they tie with. The jump in the running total, mentioned in the closing part of the lesson, is written into that inequality.

The translation has a condition. The partition puts nulls together in one group, while `b.p = a.p` is never true for two nulls. With nulls in $P$, the subquery version needs `IS NOT DISTINCT FROM` [@baca2024, p. 2167; @lindner2026, p. 2 of the open version]. The lesson [aula:null] explains that difference in behaviour.

## Three rulers measure the same frame
"The current row and the one before" sounds like a single sentence. SQL allows three readings of it.

| Mode | What it counts | Requires | Risk |
|---|---|---|---|
| `ROWS` | rows | nothing | with ties, the result depends on physical order |
| `RANGE` | distance in the ordering value | a single column that supports addition and subtraction | gathers more rows than you imagined |
| `GROUPS` | groups of tied rows | nothing | one "group" may hold many rows |

Zemke, who took part in drafting the standard, describes the trade: `RANGE` accepts only one ordering key and needs a type with addition and subtraction; `ROWS` accepts any key, but may cut through a group of tied rows, and then the result is no longer determined; `GROUPS` accepts any key and stays determined [@zemke2012, p. 73].

::: experimento The same sentence in three modes
Days 1, 2 and 4 have sales, day 2 has two of them, and day 3 is not in the table. All three columns ask for "one before up to the current". Predict the last row before you run it.
```sql rodar
CREATE TABLE sales (day INTEGER, amount INTEGER);
INSERT INTO sales VALUES (1, 10), (2, 20), (2, 30), (4, 5);

SELECT day, amount,
  sum(amount) OVER (ORDER BY day, amount
    ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) AS by_rows,
  sum(amount) OVER (ORDER BY day
    RANGE BETWEEN 1 PRECEDING AND CURRENT ROW) AS by_range,
  sum(amount) OVER (ORDER BY day
    GROUPS BETWEEN 1 PRECEDING AND CURRENT ROW) AS by_groups
FROM sales
ORDER BY day, amount;
```
:::

On the row for day 4, each ruler tells its own story. `ROWS` adds the row behind: 30 + 5 = 35. `RANGE` looks for days 3 to 4, and day 3 does not exist: 5. `GROUPS` goes back one day that is *present* in the table, the whole of day 2: 20 + 30 + 5 = 55.

```svg alt="Four sales in boxes: day 1 with 10, day 2 with 20, day 2 with 30 and day 4 with 5, repeated in three strips. In ROWS the frame covers 30 and 5. In RANGE it covers only 5. In GROUPS it covers 20, 30 and 5" legenda="The current row is the one for day 4. The yellow frame shows who enters the sum in each mode: one row back, one day back or one group back."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><g font-size="15" text-anchor="middle" fill="#a9b7c6"><text x="140" y="24">day 1</text><text x="210" y="24">day 2</text><text x="280" y="24">day 2</text><text x="350" y="24">day 4</text></g><g font-size="16" font-weight="700" fill="#6aaeff"><text x="12" y="69">ROWS</text><text x="12" y="147">RANGE</text><text x="12" y="225">GROUPS</text></g><g fill="#17202c" stroke="#6aaeff" stroke-width="1.5"><rect x="112" y="44" width="56" height="38" rx="5"/><rect x="182" y="44" width="56" height="38" rx="5"/><rect x="252" y="44" width="56" height="38" rx="5"/><rect x="322" y="44" width="56" height="38" rx="5"/><rect x="112" y="122" width="56" height="38" rx="5"/><rect x="182" y="122" width="56" height="38" rx="5"/><rect x="252" y="122" width="56" height="38" rx="5"/><rect x="322" y="122" width="56" height="38" rx="5"/><rect x="112" y="200" width="56" height="38" rx="5"/><rect x="182" y="200" width="56" height="38" rx="5"/><rect x="252" y="200" width="56" height="38" rx="5"/><rect x="322" y="200" width="56" height="38" rx="5"/></g><g font-size="17" text-anchor="middle" fill="#e6edf3"><text x="140" y="69">10</text><text x="210" y="69">20</text><text x="280" y="69">30</text><text x="350" y="69">5</text><text x="140" y="147">10</text><text x="210" y="147">20</text><text x="280" y="147">30</text><text x="350" y="147">5</text><text x="140" y="225">10</text><text x="210" y="225">20</text><text x="280" y="225">30</text><text x="350" y="225">5</text></g><g fill="none" stroke="#facc15" stroke-width="3.5"><rect x="245" y="37" width="140" height="52" rx="9"/><rect x="315" y="115" width="70" height="52" rx="9"/><rect x="175" y="193" width="210" height="52" rx="9"/></g><g font-size="15" fill="#facc15" text-anchor="end"><text x="384" y="107">sum 35</text><text x="384" y="185">sum 5</text><text x="384" y="262">sum 55</text></g></svg>
```

### The frame you did not write
When there is an `ORDER BY` and no frame, the rule is `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`: from the start of the partition to the last row tied with the current one. Without `ORDER BY`, all rows are tied with each other, and the frame is the whole partition. The PostgreSQL, SQLite and DuckDB documentation all say the same [@pgexpressoes; @sqlitejanela; @duckdbjanela].

The confusion between `RANGE` and `ROWS` reaches even the peer-reviewed literature. The paper by Leis and colleagues describes the default as `RANGE` [@leis2015, p. 1060]; Bača's says the implicit definition is `ROWS` [@baca2024, p. 2164]. The three sets of documentation above side with the first, and so does the experiment with 500 rows: with `ROWS`, tied rows would have different sums, and the comparison with $\le$ would fail. The slip does not change the conclusions of the second paper. It shows why it pays to write the frame out in full whenever the order may tie.

## Not every function looks at the frame
One division explains several surprises. Some functions work on the whole **partition** and ignore the frame; others see only the **frame**.

| Sees the partition | Sees the frame |
|---|---|
| `row_number`, `rank`, `dense_rank`, `ntile` | `sum`, `avg`, `count`, `min`, `max` |
| `percent_rank`, `cume_dist` | `first_value`, `last_value`, `nth_value` |
| `lag`, `lead` | |

The table holds for the standard, as described by Leis and colleagues [@leis2015, p. 1060]. DuckDB goes further and accepts an `ORDER BY` within the arguments of these functions, in which case they do respect the frame [@duckdbjanela]. It is an extension: a query that uses it does not run on another database.

Why does the restriction exist? Vogelsgesang, Neumann, Leis and Kemper argue that it is an artificial limit, probably kept because parallel algorithms better than quadratic were lacking, and they propose removing it [@vogelsgesang2022]. We come back to this in the final debate.

## Neighbours the window is confused with
| Neighbour | How it differs | Mistake it leads to |
|---|---|---|
| `GROUP BY` | returns one row per group; the window returns them all | expecting a summary and receiving millions of rows |
| Join with the summary | same answer when the frame is the whole partition; reads the table twice | adding up the total column again and multiplying money |
| Streaming window | in data that never stops arriving, a "window" is a span of time that groups events | thinking that `OVER` closes a window and discards the rest |
| `LIMIT` | cuts the final result; knows nothing about groups | asking for the top 3 of each shop and getting 3 in total |

The third row deserves attention, because the word is the same. In a batch query, each row has its own frame. In a stream, the window is a container with a beginning and an end, and the hard question is when to close it. The lessons [aula:tempo] and [aula:marca] deal with that. The algorithms, however, are close relatives, and we shall borrow some of them.

The second row hides an expensive mistake. A query that shows each sale next to the shop's total repeats that total on every row. Anyone who adds the column up again counts the total as many times as there are sales. It is the fault from the lesson [aula:joindup] in different clothes.

# imagine
## The queue gets the neighbourhood right and hides the work
The lesson's queue gets the essentials right: nobody leaves their place, and each person receives a number worked out from the neighbours. It is also right that there must be an order for "who is in front" to make sense.

It misleads on four points.

**The queue was already formed.** In life, people arrived one after another. In the database, the rows are scattered, and someone has to form the queue before any arithmetic. That step, sorting, is usually the most expensive one, as the measurements in the next part show.

**Two people do not stand in the same place.** In a table, they do: two sales on the same day are tied. What does "who came before" mean for one of them? The answer depends on the frame mode, and the queue has no way of showing it.

**There is only one queue.** With `PARTITION BY` there are many queues at once, one per shop or per person. That is what allows the work to be shared among several processors. When there is no partition, the single queue gets in the way.

**Looking back is natural; so is looking ahead.** The window may include people who have not even been served yet. For a report on last month, that does no harm. For a forecast, it is unintentional cheating, which we discuss in the part where we break things.

# preveja
## A checklist of five questions predicts the result
Before running a window, answer in this order:
1. How many rows reach the window step? Count after `WHERE`, `GROUP BY` and `HAVING`. Those are the ones that come out.
2. Who can see whom? Write down one partition value and list its rows.
3. Does the order tie? If so, which rows tie with each other?
4. What is the frame of the first row, of one in the middle and of the last? The ends are where intuition fails.
5. Does the function look at the frame or at the partition? And what does it do with nulls?

The first question depends on the logical order of the clauses. Windows are calculated after grouping and `HAVING`, and before `DISTINCT` and the final sort [@leis2015, p. 1059].

::: experimento Where the window enters the query
These are four questions about the same table of five rows. Predict the `overall` column of the first, the row count of the second and third, and the `n` column of the fourth.
```sql rodar
CREATE TABLE f (shop VARCHAR, amount INTEGER);
INSERT INTO f VALUES ('a', 1), ('a', 2), ('b', 5),
  ('c', 4), ('c', 4);

SELECT shop, sum(amount) AS total,
       sum(sum(amount)) OVER () AS overall,
       rank() OVER (ORDER BY sum(amount) DESC) AS place
FROM f GROUP BY shop HAVING sum(amount) > 3
ORDER BY place;

SELECT DISTINCT shop,
  row_number() OVER (ORDER BY shop, amount) AS n
FROM f ORDER BY n;

SELECT DISTINCT shop, dense_rank() OVER (ORDER BY shop) AS n
FROM f ORDER BY n;

SELECT shop, count(*) OVER () AS n FROM f ORDER BY shop LIMIT 2;
```
:::

1. `overall` is 13, not 16. Shop `a` sells 3, `HAVING` removes it, and the window only adds up what is left. The expression `sum(sum(amount)) OVER ()` looks odd and is legitimate: the inner sum belongs to the group, and the outer one to the window over the groups.
2. `DISTINCT` removes nothing: the numbering makes every row unique before it acts. 5 come out.
3. With `dense_rank`, rows from the same shop receive the same number, and 3 come out.
4. `n` is 5 on both rows. `LIMIT` cuts afterwards. It is a way of showing one page of results and the total at once, at the cost of calculating everything.

## The last value is the most predictable mistake
Ask for `last_value(v) OVER (ORDER BY v)` expecting the largest value. You get each row's own value. The default frame ends at the current row, so the "last row of the frame" is the current one or a row tied with it. The PostgreSQL documentation warns that the default frame tends to give unhelpful results for `last_value` and sometimes for `nth_value` [@pgjanela].

::: experimento Nulls, ties and the last value
The table has five rows, a null in row 2 and a tie at position 3. Predict the four calculated columns.
```sql rodar
CREATE TABLE n (i INTEGER, v INTEGER);
INSERT INTO n VALUES (1, 5), (2, NULL), (3, 7), (3, 1), (4, 2);

SELECT i, v,
  count(*) OVER (ORDER BY i) AS row_count,
  count(v) OVER (ORDER BY i) AS value_count,
  last_value(v) OVER (ORDER BY i, v) AS default_last,
  last_value(v) OVER (ORDER BY i, v
    ROWS BETWEEN UNBOUNDED PRECEDING
             AND UNBOUNDED FOLLOWING) AS real_last
FROM n
ORDER BY i, v;
```
:::

`row_count` jumps from 2 to 4, because the two rows at position 3 enter together. `value_count` stands still on the null row: `count(v)` does not count absence. And only the last column answers the original question.

Take care with nulls and averages. In a three-row moving average with one null, `avg` divides by 2, not by 3. That may be right or wrong, depending on what the null means: "we did not measure" or "it was zero". The database does not know. Show a `count(v)` with the same frame alongside, and readers will know how many values the average was made from.

## What is known, and what is not, about who gets it wrong
There are good studies of join and grouping errors among students; the lesson [aula:join] discusses two of them. On windows, we did not find in this search a study with participants that measures how often frame errors happen. What exists is indirect evidence.

The first piece is use. Bača counted the queries published on Stack Overflow and saw the share that uses windows grow year after year since 2008; numbering and aggregates are the majority [@baca2024, p. 2162 and 2164]. A question on a forum shows interest and also difficulty, and the count does not separate the two.

The second is production. In 667 million queries sent to Snowflake by dashboard tools over two weeks, 11% used windows [@szlang2025, p. 5126 and 5128]. That is a specific population, the queries generated by those tools, and not SQL in general.

The third is the warnings in the documentation about `last_value` and about ties. They exist because somebody tripped, but they do not say how many people trip. The list of errors in this lesson therefore comes from the semantics and from the experience of people who write manuals. It is not a measured classification.
# rodar
## Almost all the time goes on forming the queue
The query in the lesson has a function that seems to do the calculation and an `OVER` that looks like a detail. The cost is in the detail.

Leis and colleagues measured a `rank` query over 10 million rows, on an in-memory research database with 12 threads. With 100 partitions, splitting took 32 ms, sorting 184 ms and working out the position 6 ms [@leis2015, p. 1065, table 2]. Sorting accounts for 83% of the total, and the function you wrote for less than 3%.

The model fits on one line. For $n$ rows in $m$ partitions of similar size:

$$ T(n, m) \approx \underbrace{c_1\, n}_{\text{split}} + \underbrace{c_2\, n \log_2 \frac{n}{m}}_{\text{sort}} + \underbrace{c_3\, n \cdot g}_{\text{calculate}} $$

The factor $g$ is the function's work per row: constant for `rank` and `lag`, and highly variable for framed aggregates, as we are about to see. Three readings of the model:
- More partitions make sorting cheaper, because each queue is shorter.
- Without `PARTITION BY`, $m = 1$: the whole table is sorted.
- A window without `ORDER BY`, such as `sum(v) OVER (PARTITION BY p)`, does not need the middle term. It can be solved with a hash table.

The window is also a **blocking operator**: it has to receive all of its input before returning the first row, which makes it one of the operators that use the most memory [@duckdbjanela]. A `LIMIT 10` at the end does not avoid the work.

## Adding up again on every row costs a square
That leaves the factor $g$. For an aggregate with a frame of $f$ rows, there are four strategies, and they differ by orders of magnitude.

1. **From scratch.** For each row, walk through the frame and add up. That is $f - 1$ additions per row.
2. **Accumulate and undo.** Add whoever enters and subtract whoever leaves. That is at most two operations per row, but you must know how to undo.
3. **Two stacks.** Reuse partial sums without ever undoing. It works for the maximum, which cannot be undone.
4. **Segment tree.** Keep the sum of blocks of 2, 4, 8 rows and combine a few blocks to cover the frame.

::: experimento Counting combinations instead of seconds
The program counts how many times two values are combined, for 4,096 rows and four frame sizes. Counting steps gives the same number on any machine. Before running it, try to estimate the `scratch` column for the frame of 256.
```python rodar
def naive(v, f):
    return sum(min(i + 1, f) - 1 for i in range(len(v)))


def with_undo(v, f):
    steps, total, out = 0, 0, []
    for i, x in enumerate(v):
        total, steps = total + x, steps + 1
        if i >= f:
            total, steps = total - v[i - f], steps + 1
        out.append(total)
    return steps, out


def flip(back, join):
    steps, front = 0, []
    while back:
        y = back.pop()[0]
        if front:
            steps += 1
            front.append((y, join(y, front[-1][1])))
        else:
            front.append((y, y))
    return steps, front


def two_stacks(v, f, join):
    steps, front, back, out = 0, [], [], []
    for i, x in enumerate(v):
        if i >= f:
            if not front:
                cost, front = flip(back, join)
                steps += cost
            front.pop()
        if back:
            steps += 1
            back.append((x, join(back[-1][1], x)))
        else:
            back.append((x, x))
        r = back[-1][1]
        if front:
            steps, r = steps + 1, join(front[-1][1], r)
        out.append(r)
    return steps, out


def tree(v, f, join):
    n, steps = len(v), len(v) - 1
    t = [None] * n + list(v)
    for i in range(n - 1, 0, -1):
        t[i] = join(t[2 * i], t[2 * i + 1])
    out = []
    for i in range(n):
        a, b = max(0, i - f + 1) + n, i + 1 + n
        nodes = []
        while a < b:
            if a % 2:
                nodes, a = nodes + [t[a]], a + 1
            if b % 2:
                nodes, b = nodes + [t[b - 1]], b - 1
            a, b = a // 2, b // 2
        r = nodes[0]
        for node in nodes[1:]:
            r, steps = join(r, node), steps + 1
        out.append(r)
    return steps, out


def add(a, b):
    return a + b


def data(n):
    return [(7 * i * i + 3) % 101 for i in range(n)]


v = data(4096)
print("  frame   scratch    undo  stacks    tree")
for f in (2, 16, 256, 4096):
    s1, r1 = with_undo(v, f)
    s2, r2 = two_stacks(v, f, add)
    s3, r3 = tree(v, f, add)
    assert r1 == r2 == r3
    print(f"{f:7} {naive(v, f):9} {s1:7} {s2:7} {s3:7}")
s2, r2 = two_stacks(v, 256, max)
s3, r3 = tree(v, 256, max)
print("maximum with a frame of 256:", s2, s3, r2 == r3)
```
:::

Read the table by column. `scratch` grows with the frame up to 8.4 million; that is the square, since $4096 \cdot 4095 / 2 = 8{,}386{,}560$. `undo` and `stacks` stay below three steps per row at any size. `tree` pays more, up to about eight per row, and is not the best on any row of this table.

So why would anyone use the tree? Because here the frame moves forward and never back. When the bounds change a lot from one row to the next, as in `ROWS BETWEEN x PRECEDING AND y FOLLOWING` with `x` and `y` coming from columns, subtracting and adding becomes quadratic again, and the two stacks do not apply. The tree keeps to $O(\log n)$ per row in every case [@leis2015, p. 1064, table 1].

There is a limit in the other direction too. For frames of fewer than 10 rows, the method from scratch did very well in the measurements by Leis and colleagues, and the tree was slightly behind because of the cost of building it [@leis2015, p. 1066]. The two-week moving average in the lesson needs nothing sophisticated.

### What each database does
The details change by version, and the documentation is the place to check. PostgreSQL uses the second strategy when the aggregate offers an inverse function; without one, it recalculates from scratch whenever the start of the frame moves, in time proportional to the number of rows times the average frame length [@pgmovel]. SQLite asks for the same inverse function from anyone who creates a window aggregate [@sqlitejanela]. DuckDB's operator follows the design by Leis and colleagues and uses a segment tree to share work between overlapping frames [@lindner2026, p. 8 of the open version].

## Two windows can cost a single sort
The query in the lesson has two windows with the same partition and the same order, and a third that differs. How many sorts are needed? That question was where research on optimising windows began.

Cao, Chan, Li and Tan observed that a table already sorted can serve several windows. If the rows are in (shop, day) order, then the window "by shop, in day order" can be calculated in one pass, and so can the window "by shop, unordered" [@cao2012, p. 1246, theorem 1]. In general, a sort serves a window when it *starts* with the partition columns, in any arrangement, followed by the ordering columns.

::: experimento The smallest number of sorts for four windows
The program tries every set of sorts and returns the smallest one that serves all four windows. Window `d` has no partition and orders by shop and day.
```python rodar
from itertools import combinations, permutations

windows = {
    "a": (("shop",), ("day",)),
    "b": (("shop", "product"), ("day",)),
    "c": (("shop",), ()),
    "d": ((), ("shop", "day")),
}


def keys(name):
    part, order = windows[name]
    return {p + order for p in permutations(part)}


def serves(sorting, name):
    return any(sorting[: len(k)] == k for k in keys(name))


def smallest_plan():
    every = sorted(set().union(*(keys(w) for w in windows)))
    for n in range(1, len(windows) + 1):
        for choice in combinations(every, n):
            cover = {s: [w for w in windows if serves(s, w)] for s in choice}
            if set(sum(cover.values(), [])) == set(windows):
                return cover


for sorting, names in smallest_plan().items():
    print(" > ".join(sorting), "serves:", ", ".join(names))
```
:::

Two sorts serve four windows. The program tries everything, which is only viable with a few windows. The full problem, which also chooses *how* to reorder between one window and the next, is NP-hard: the authors prove it by reduction from the travelling salesman and propose a heuristic [@cao2012, p. 1248, theorem 3].

For whoever writes the query, the lesson is cheap. Use the `WINDOW` clause to name a window and reuse it: it reads better, and the DuckDB documentation says the functions then share the same data layout [@duckdbjanela]. And be suspicious of a window whose order is *almost* the same as another's, such as `ORDER BY day` and `ORDER BY day DESC`. The difference is often an oversight, and it may cost an extra sort.

# linhas
## The order between filter and window changes the number
The part where we break things shows that `WHERE` does not accept a window function. There is a quieter mistake, with no message: an ordinary filter in the wrong place.

::: experimento Three positions for the same filter
We want each month of 2025 from March onwards, next to the average for the **year**. Predict which of the three queries is wrong.
```sql rodar
CREATE TABLE m (year INTEGER, month INTEGER, price INTEGER);
INSERT INTO m VALUES
  (2024, 1, 10), (2024, 7, 20),
  (2025, 1, 30), (2025, 3, 60), (2025, 9, 90);

SELECT * FROM (
  SELECT *, avg(price) OVER (PARTITION BY year) AS mean FROM m)
WHERE year = 2025 AND month >= 3 ORDER BY month;

SELECT *, avg(price) OVER (PARTITION BY year) AS mean
FROM m
WHERE year = 2025 AND month >= 3 ORDER BY month;

SELECT * FROM (
  SELECT *, avg(price) OVER (PARTITION BY year) AS mean
  FROM m WHERE year = 2025)
WHERE month >= 3 ORDER BY month;
```
:::

The second is wrong: the average goes from 60 to 75, because January left before the calculation. The third filters the year inside and the month outside, and is right. Why may the year filter go in and the month filter not?

::: teorema Partition integrity
Let $W$ be a window with partition $P$ and let $\sigma_c$ be a filter on columns of the original table. If, in every partition, the condition $c$ holds for all rows or for none, then filtering before or after the window gives the same result: $\sigma_c(W(r)) = W(\sigma_c(r))$.
:::

::: demonstracao
Take a partition $P_j$ of $r$. There are two cases. If $c$ is false on every row of $P_j$, on the left those rows are calculated and then discarded, and on the right they never enter: on both sides, $P_j$ contributes nothing. If $c$ is true on all of them, $P_j$ reaches the window on the right intact. The operator treats each partition without looking at the others, so the sequence $S_j$, the frames and the values are the same on both sides, and on the left the filter keeps every row. Bringing the partitions together, the results coincide. When the order has ties, the equality holds for each choice of tie-break, made the same way on both sides. $\blacksquare$
:::

The idea of allowing only what keeps or removes whole partitions comes from Lindner, Naumann and Lerner, who call it partition integrity [@lindner2026, p. 4 and 6 of the open version]. `year = 2025` depends on the partition column and meets the condition. `month >= 3` cuts through the partition.

The same paper takes a step further. If the filter is `date >= '2025-03-10'` and the partition is the year, the database cannot push the filter down, but it can push a weaker one, `year >= 2025`, and apply the original at the end [@lindner2026, p. 6-7 of the open version]. That is what the third query does by hand. If your database does not do it by itself, you now know how to write it, and the plan shows whether it did.

## Every position is a count
The ranking functions look like a collection to memorise. All of them are counts of rows that come before, with three answers to ties. For row $i$, in a partition of $n$ rows:

| Function | Counts | Formula |
|---|---|---|
| `row_number` | rows before, with ties settled somehow | $1 + a_i$ |
| `rank` | rows strictly before | $1 + m_i$ |
| `dense_rank` | distinct values strictly before | $1 + d_i$ |
| `percent_rank` | `rank` taken to a scale from 0 to 1 | $m_i / (n - 1)$ |
| `cume_dist` | rows before or tied | $e_i / n$ |

Two identities come for free. Since each row is smaller than, equal to or greater than the current one, the strictly greater ones number $n - e_i$. So the position in descending order comes out of the ascending order:

$$ \mathrm{rank}_{\downarrow}(i) = n - n \cdot \mathrm{cume\_dist}_{\uparrow}(i) + 1 $$

And `cume_dist` is the empirical distribution function from statistics: the fraction of the data up to that value. The smallest value with a `cume_dist` of at least 0.5 is the lower median. A window does in one pass what a statistics book presents as a chart.

::: experimento Tied marks and four groups
Eight marks, with ties. The last column splits the class into four groups with `ntile(4)`. Look for two people with the same mark in different groups.
```sql rodar
CREATE TABLE marks (name VARCHAR, mark INTEGER);
INSERT INTO marks VALUES ('Ari', 9), ('Bia', 8), ('Caio', 8),
  ('Dora', 8), ('Eli', 6), ('Fábio', 6), ('Gil', 4), ('Hana', 2);

SELECT name, mark,
  rank() OVER (ORDER BY mark DESC) AS place,
  (8 - 8 * cume_dist() OVER (ORDER BY mark) + 1)::INTEGER
    AS by_identity,
  dense_rank() OVER (ORDER BY mark DESC) AS dense,
  round(percent_rank() OVER (ORDER BY mark DESC), 2) AS relative,
  ntile(4) OVER (ORDER BY mark DESC, name) AS bucket
FROM marks
ORDER BY mark DESC, name;
```
:::

Bia and Caio both have a mark of 8 and fall into different groups, because `ntile` promises groups of similar size and does not promise to treat equals alike. If the group decides a grant, a bonus or a credit limit, that is an injustice created by the alphabetical tie-break. In such cases, define the groups by ranges of value or by `cume_dist`, where tied rows always stay together.

## Inside the tree: a few blocks cover any frame
The experiment counted the steps. It remains to prove that the number of blocks is always small.

::: teorema Covering by blocks
Take a sequence of $n = 2^h$ values, with $h \ge 1$, and a tree in which each node at level $k$ holds the aggregate of a block of $2^k$ neighbouring values, starting at a multiple of $2^k$. Every interval of positions can be written as a union of at most $2h$ separate blocks.
:::

::: demonstracao
Work from the bottom up with an interval $[a, b)$ of blocks at level $k$, starting at $k = 0$. If $a$ is odd, block $a$ is the right child of its parent, and the parent starts outside the interval. Use block $a$ and move on to $a + 1$. If $b$ is odd, block $b - 1$ is a left child whose sibling is outside; use it and step back to $b - 1$. Now $a$ and $b$ are even, and what is left is an exact union of blocks at level $k + 1$, the interval $[a/2, b/2)$. Repeat until the interval is empty.

Each level contributes at most two blocks. It remains to count the levels. At level $h$ there is a single block, the root, and it is only used when the interval is the whole sequence; in that case no lower level used any blocks, and the total is 1. In the other cases, the blocks come from levels 0 to $h - 1$, and the total is at most $2h$. $\blacksquare$
:::

```svg alt="Segment tree over eight values: 5, 7, 3, 10, 6, 2, 8 and 4. The blocks of two add up to 12, 13, 8 and 12; the blocks of four to 25 and 20; the root to 45. For the frame from the second to the seventh position, the 7, the block 13, the block 8 and the 8 are highlighted" legenda="The frame runs from the second to the seventh position. Four blocks highlighted in yellow cover it: 7 + 13 + 8 + 8 = 36. The six values do not need to be added one by one."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><g stroke="#64748b" stroke-width="2"><path d="M200 42L108 86M200 42L292 86M108 106L62 150M108 106L154 150M292 106L246 150M292 106L338 150M62 170L39 208M62 170L85 208M154 170L131 208M154 170L177 208M246 170L223 208M246 170L269 208M338 170L315 208M338 170L361 208"/></g><g fill="#17202c" stroke="#6aaeff" stroke-width="1.5"><rect x="176" y="18" width="48" height="28" rx="5"/><rect x="84" y="82" width="48" height="28" rx="5"/><rect x="268" y="82" width="48" height="28" rx="5"/><rect x="40" y="146" width="44" height="28" rx="5"/><rect x="316" y="146" width="44" height="28" rx="5"/><rect x="21" y="206" width="36" height="28" rx="5"/><rect x="113" y="206" width="36" height="28" rx="5"/><rect x="159" y="206" width="36" height="28" rx="5"/><rect x="205" y="206" width="36" height="28" rx="5"/><rect x="251" y="206" width="36" height="28" rx="5"/><rect x="343" y="206" width="36" height="28" rx="5"/></g><g fill="#3b3413" stroke="#facc15" stroke-width="3"><rect x="67" y="206" width="36" height="28" rx="5"/><rect x="132" y="146" width="44" height="28" rx="5"/><rect x="224" y="146" width="44" height="28" rx="5"/><rect x="297" y="206" width="36" height="28" rx="5"/></g><g font-size="16" fill="#e6edf3" text-anchor="middle"><text x="200" y="38">45</text><text x="108" y="102">25</text><text x="292" y="102">20</text><text x="62" y="166">12</text><text x="154" y="166">13</text><text x="246" y="166">8</text><text x="338" y="166">12</text><text x="39" y="226">5</text><text x="85" y="226">7</text><text x="131" y="226">3</text><text x="177" y="226">10</text><text x="223" y="226">6</text><text x="269" y="226">2</text><text x="315" y="226">8</text><text x="361" y="226">4</text></g><path d="M67 246H333" stroke="#facc15" stroke-width="4" stroke-linecap="round"/></svg>
```

The proof used a single property of the aggregate: joining neighbouring blocks in order gives the result for the whole stretch. That is **associativity**. Sum, count, minimum and maximum have it. The average does not have it directly, but the pair (sum, count) does, and the division is left to the end.

In practice, the tree does not use blocks of 2. With blocks of 16, the extra memory measured fell from 50% to 3.3% of the size of the data, and that was the authors' recommended choice [@leis2015, p. 1067].

## Two stacks give the moving maximum without ever undoing
The maximum cannot be undone. If the largest value leaves the frame, no subtraction reveals the second largest. Tangwongsan and colleagues classify aggregates by this property: sum, count, mean and standard deviation are **invertible**; maximum, minimum and several approximate summaries are not [@tangwongsan2020, p. 1, table 1].

The two-stack trick treats the frame as a queue. Arrivals go onto the back stack. Departures leave from the front stack. Each item keeps, along with its value, the aggregate of everything below it in its own stack. The aggregate of the frame is the combination of the two tops. When the front stack runs out, the back one is flipped onto it, all at once.

```svg alt="Two stacks lying side by side. The front one holds 6, 2 and 5 with maxima 6, 5 and 5. The back one holds 3 and 4 with maxima 3 and 4. The tops, 6 and 4, combine into the maximum 6" legenda="The frame is 6, 2, 5, 3, 4. Below each value is the maximum from there to the base of the stack, in the centre. The larger of the two tops, 6 and 4, is the answer: 6."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="110" y="28" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">front stack</text><text x="290" y="28" fill="#c084fc" font-size="16" text-anchor="middle" font-weight="700">back stack</text><g fill="#17202c" stroke-width="2"><g stroke="#34d399"><rect x="24" y="48" width="54" height="70" rx="6"/><rect x="82" y="48" width="54" height="70" rx="6"/><rect x="140" y="48" width="54" height="70" rx="6"/></g><g stroke="#c084fc"><rect x="206" y="48" width="54" height="70" rx="6"/><rect x="264" y="48" width="54" height="70" rx="6"/></g></g><path d="M200 42V126" stroke="#a9b7c6" stroke-width="3"/><g font-size="19" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="51" y="74">6</text><text x="109" y="74">2</text><text x="167" y="74">5</text><text x="233" y="74">3</text><text x="291" y="74">4</text></g><g font-size="15" fill="#facc15" text-anchor="middle"><text x="51" y="106">max 6</text><text x="109" y="106">max 5</text><text x="167" y="106">max 5</text><text x="233" y="106">max 3</text><text x="291" y="106">max 4</text></g><path d="M51 122V170H170M291 122V170H230" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="160" y="152" width="80" height="36" rx="8" fill="#3b3413" stroke="#facc15" stroke-width="2.5"/><text x="200" y="176" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">max 6</text><text x="24" y="218" fill="#a9b7c6" font-size="15">leaves here</text><text x="376" y="218" fill="#a9b7c6" font-size="15" text-anchor="end">enters here</text></svg>
```

::: teorema Cost of the two stacks
Over a sequence of $n$ rows with a frame that only moves forward, the two-stack method makes at most $3n$ combinations, whatever the size of the frame.
:::

::: demonstracao
Charge each combination to a row. On entering the back stack, the row is combined at most once, with the top. When the stack is flipped, it is combined at most once more, on reaching the front one. That happens to it only once in its life, because from the front it can only leave. And each row's answer needs at most one combination, between the two tops. That is up to three per row, and $3n$ in total. $\blacksquare$
:::

Check it in the experiment: for the frame of 256 there were 11,730 combinations, below $3 \cdot 4096 = 12{,}288$. The cost is low *on average*. A single row may pay for the whole flip. In a report, nobody notices. In a system that answers event by event, it is a spike in waiting time, and it was to remove it that the same authors created a variant with constant cost in the worst case [@tangwongsan2020, p. 1-2].

## Undoing a sum of decimals can destroy the result
Adding and subtracting is the cheapest strategy for sums, and it has a trap. Floating-point numbers hold a fixed number of digits. Adding an enormous value wipes out the small ones, and subtracting the enormous one later does not bring them back.

::: experimento A giant value passes through the frame
The frame has two rows. A value of $10^{16}$ enters and, two rows later, leaves. Predict what is left in each method.
```python rodar
def with_undo(v, f):
    total, out = 0, []
    for i, x in enumerate(v):
        total += x
        if i >= f:
            total -= v[i - f]
        out.append(total)
    return out


def from_scratch(v, f):
    out = []
    for i in range(len(v)):
        out.append(sum(v[max(0, i - f + 1) : i + 1]))
    return out


reals = [0.1, 1e16, 0.1, 0.1, 0.1]
print("with undo:   ", with_undo(reals, 2))
print("from scratch:", from_scratch(reals, 2))
pence = [10, 10**18, 10, 10, 10]
same = with_undo(pence, 2) == from_scratch(pence, 2)
print("integers equal?", same)
```
:::

The giant has gone, and the sum with undo stays at zero for ever. The error does not correct itself. The PostgreSQL documentation gives an example of the same kind and, for that reason, advises against the inverse function for floating-point sums [@pgmovel]. With integers, the arithmetic is exact.

There are two practical consequences. Money goes into an integer number of pence or into `DECIMAL`, not into floating point. And when decimals must be added in sequence, there is Kahan's compensated sum, which keeps the error from each step and gives it back in the next; Goldberg shows that it cuts the disturbance on each term from something proportional to $n$ to about two rounding units [@goldberg1991, theorem 8]. It improves the sum; it does not make every subtraction safe.

## When the queue does not fit in memory, sorting goes back and forth to disk
The model in the part where we run the query assumed that everything fits in memory. When it does not, the database sorts pieces, writes them out and then merges them. With $B$ blocks of data, $M$ blocks of memory and merges of $F$ pieces at a time, Cao and colleagues estimate the disk cost of the full sort like this [@cao2012, p. 1247]:

$$ 2B \left( \left\lceil \log_F \frac{B}{2M} \right\rceil + 1 \right) $$

The logarithm moves in jumps. On a 14.3 GB table with 72 million rows, the number of merge passes fell from 6 to 1 when memory went from 10 to 150 MB [@cao2012, p. 1252]. A little more memory may change nothing, or cut out a whole pass.

The authors propose splitting the rows first by hashing the partition and sorting each bucket on its own. The time stays almost steady with little memory, and loses slightly when memory is plentiful, because splitting costs at least one trip to disk [@cao2012, p. 1252]. There is a third situation, the best of all. If the table already arrives grouped by the partition, one group is sorted at a time, and the cost falls from $n \log n$ to $n \log (n/k)$, with $k$ groups [@cao2012, p. 1248]. It is a concrete reason to store the data already arranged by the column the windows use, the subject of the lesson [aula:particao].

The numbers are from 2012, on a machine with 4 GB of memory and a magnetic disk. The shape of the curve is still useful; the times are not.

## Aggregates that cannot be summarised need another kind of memory
Sum and maximum fit into one number per block. Median, mode and distinct counts do not: no summary of fixed size lets you combine two blocks exactly. Wesley and Xu, like the literature on data cubes, call them **holistic** [@wesley2016, p. 1222-1223]. The lesson [aula:groupby] deals with that classification in grouping; what matters here is what changes when the frame moves.

Their idea is to carry the state of one frame over to the next. To count distinct values, keep a table of "value, how many times": whoever enters adds one, whoever leaves subtracts one, and the answer is the number of values with a positive count. The gain reported over starting from scratch is, in general, about 10 times [@wesley2016, p. 1221].

There is a subtlety that only shows up with real data. When the count of a value reaches zero, should the entry be deleted or its place kept? It depends on the relationship between the value and the order. Delivery cities over a year keep coming back: keep them. Dispatch dates over a year never come back: delete them, or the table grows without end [@wesley2016, p. 1224-1225]. The right algorithm depends on a correlation that the text of the query does not show. It is one more case in which the database has to watch the data while it works.

## The top three of each group do not require sorting everything
"The three largest in each shop" is one of the most common questions asked with a window. Written with `row_number` and a filter, the query sorts every row and throws almost all of them away. That can be avoided.

::: lema Safe pruning
Fix a partition and an integer $k$. If, while reading the rows in any order, $k$ rows that come before $x$ in the window order have already been seen, then the `row_number` of $x$ will be greater than $k$, and $x$ can be discarded.
:::

::: demonstracao
The number of $x$ is 1 plus the count of rows in the partition that come before it. The rows still to be read can only increase that count. If there are already $k$, the final number is at least $k + 1$. And discarding $x$ does not alter who passes: the $k$ rows that precede it are still there, or were discarded because there were another $k$ before them. $\blacksquare$
:::

A **heap** holding the best $k$ rows seen so far applies the lemma with one test per row.

::: experimento How many rows ever enter the heap
The values are shuffled by a fixed rule. The program compares the approximate cost of sorting with that of keeping the three largest.
```python rodar
import heapq
from math import ceil, log2


def sort_comparisons(n):
    return n * ceil(log2(n))


def prune(values, k):
    heap, entries = [], 0
    for v in values:
        if len(heap) < k:
            heapq.heappush(heap, v)
            entries += 1
        elif v > heap[0]:
            heapq.heapreplace(heap, v)
            entries += 1
    return sorted(heap, reverse=True), entries


def shuffled(n):
    return [(i * 7919) % 10007 for i in range(n)]


for n in (100, 1000, 10000):
    v = shuffled(n)
    best, entries = prune(v, 3)
    assert best == sorted(v, reverse=True)[:3]
    print(
        f"{n:6} rows: sorting ~{sort_comparisons(n):7}  pruning: {n - 3} tests, {entries} entries"
    )
```
:::

Out of 10 thousand rows, 22 enter the heap. The work falls from $n \log n$ to close to $n$.

Lindner, Naumann and Lerner put this pruning inside DuckDB's window operator. The largest gain was 9 times, with 100 million rows and 10 partitions. With tiny partitions, maintaining the heaps costs more than it saves, and the version without a brake exceeded three times the original time; so the final version estimates the number of partitions during execution and switches pruning off when it does not pay [@lindner2026, p. 9-10 of the open version]. They also name the property that authorises the cut: a filter that, once false in the window order, stays false to the end of the partition. `rank() <= 3` has that property; so does a running total of non-negative values below a ceiling [@lindner2026, p. 7-8 of the open version].

With `rank` there is a detail: all rows tied at position 3 pass, and the heap has to keep the ties.

## Without a partition, the single queue has to be broken up another way
With many partitions, each processor looks after a few. Without `PARTITION BY`, or with one giant partition, that division is not enough. Leis and colleagues created data in which half the rows were in one partition, a quarter in another, and so on. Dividing by partition only, the speed-up was 1.9 times; dividing inside the large ones as well, 5.9 times, on a machine with 6 cores [@leis2015, p. 1066].

Dividing the inside of a running total looks impossible, since each value depends on the one before. Associativity comes to the rescue again. Cut the queue into blocks, add up each block in parallel, accumulate the block totals and, finally, go through each block in parallel starting from the total of the earlier ones:

$$ s_i = \underbrace{\sum_{b < B(i)} T_b}_{\text{earlier blocks}} \;+\; \underbrace{\sum_{j \in B(i),\ j \le i} v_j}_{\text{within the block}} $$

Everything is read twice, and almost everything can be done at the same time. In 2013 Oracle described a solution in the same spirit for many machines: calculate the window in pieces and put them together in a second stage. The company reports gains of up to 20 times in its own tests, on queries it chose [@bellamkonda2013, p. 1106 and 1112].

## Islands and sessions: two recipes that follow from the definition
A run of consecutive days of attendance is an **island**; the space between two of them is a gap. Finding islands without a window is laborious. With `row_number`, there is an equality that does the work.

::: lema The offset marks the island
Let $d_1 < d_2 < \dots < d_n$ be whole-numbered days, without repeats. Then $d_i - i$ never decreases as $i$ grows, and two days have the same value of $d_i - i$ exactly when no day is missing between them.
:::

::: demonstracao
The difference between two neighbours is $(d_{i+1} - (i+1)) - (d_i - i) = d_{i+1} - d_i - 1$. As the days are whole and increasing, it is 0 if the days are consecutive and positive if there is a gap. Adding along a stretch, the value at $j$ equals the value at $i$ if and only if all the terms between them are zero, that is, if no day is missing. $\blacksquare$
:::

::: experimento Consecutive days and visits of up to 30 minutes
The first query uses the lemma. The second divides clicks into sessions: a new session starts when more than 30 minutes go by without a click.
```sql rodar
CREATE TABLE attendance (person VARCHAR, day INTEGER);
INSERT INTO attendance VALUES
  ('Nara', 1), ('Nara', 2), ('Nara', 3),
  ('Nara', 6), ('Nara', 7), ('Teo', 2), ('Teo', 4), ('Teo', 5);

WITH marked AS (
  SELECT *, day - row_number()
    OVER (PARTITION BY person ORDER BY day) AS island
  FROM attendance
)
SELECT person, min(day) AS first_day, max(day) AS last_day,
       count(*) AS days
FROM marked GROUP BY person, island ORDER BY person, first_day;

CREATE TABLE clicks (who VARCHAR, minute INTEGER);
INSERT INTO clicks VALUES ('Iara', 0), ('Iara', 5), ('Iara', 20),
  ('Iara', 60), ('Iara', 62), ('Bento', 10), ('Bento', 45);

WITH starts AS (
  SELECT *, CASE WHEN minute - lag(minute) OVER w <= 30
                 THEN 0 ELSE 1 END AS is_new
  FROM clicks WINDOW w AS (PARTITION BY who ORDER BY minute)
), sessions AS (
  SELECT *, sum(is_new) OVER (PARTITION BY who
                              ORDER BY minute) AS session
  FROM starts
)
SELECT who, session, count(*) AS clicks,
       max(minute) - min(minute) AS duration
FROM sessions GROUP BY who, session ORDER BY who, session;
```
:::

```svg alt="Chart with the row number across and the day up. Days 1, 2 and 3 lie on one diagonal; days 6 and 7 lie on another, two days higher" legenda="Consecutive days go up one per row and stay on the same diagonal. A gap pushes the following ones onto another diagonal. The value of day minus row says which: 0 for Nara's first island, 2 for the second."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M62 20V222H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><g font-size="15" fill="#a9b7c6"><g text-anchor="end"><text x="54" y="203">1</text><text x="54" y="175">2</text><text x="54" y="147">3</text><text x="54" y="119">4</text><text x="54" y="91">5</text><text x="54" y="63">6</text><text x="54" y="35">7</text></g><g text-anchor="middle"><text x="100" y="242">1</text><text x="160" y="242">2</text><text x="220" y="242">3</text><text x="280" y="242">4</text><text x="340" y="242">5</text><text x="220" y="263">row number</text></g><text x="70" y="22">day</text></g><path d="M85 205L235 135" stroke="#34d399" stroke-width="26" stroke-linecap="round" opacity=".28"/><path d="M266 65L354 24" stroke="#f472b6" stroke-width="26" stroke-linecap="round" opacity=".28"/><g fill="#34d399"><circle cx="100" cy="198" r="8"/><circle cx="160" cy="170" r="8"/><circle cx="220" cy="142" r="8"/></g><g fill="#f472b6"><rect x="272" y="50" width="16" height="16"/><rect x="332" y="22" width="16" height="16"/></g><text x="200" y="196" fill="#34d399" font-size="16" font-weight="700">day - row = 0</text><text x="130" y="60" fill="#f472b6" font-size="16" font-weight="700">day - row = 2</text></svg>
```

The pattern in the second query is worth keeping: mark the start of each stretch with 1, and add up the marks. The running total becomes the number of the stretch. Each person's first row has nothing before it, `lag` returns null, the comparison is not true, and the `ELSE` marks it as a start. Here the null helped, but on purpose, and that deserves a comment in real code. When the pattern has several stages, such as "three falls and a rise", the lesson [aula:cep] shows dedicated tools.
# quebre
## Six faults that raise no message
The error in the lesson, a window inside `WHERE`, is the kindest one: the database refuses. The following return a table that looks right.

| Fault | What you see | Defence |
|---|---|---|
| No tie-break in `row_number` | the chosen row changes between runs | add a unique column to the order |
| Default frame with ties | the running total jumps | write `ROWS` and break the ties, or accept `RANGE` on purpose |
| `ROWS` with missing days | "7 days" covers three weeks | use `RANGE` with an interval, or fill in the calendar |
| Filter before the window | average or total worked out over part of the group | filter outside, except on the partition column |
| Repeated total added up again | value multiplied by the number of rows | aggregate first, or never add up the total column |
| Window that looks into the future | a forecast that is too good in testing | end the frame at `1 PRECEDING` |

### A tie without a tie-break is a lottery
`row_number() OVER (PARTITION BY shop ORDER BY day)` with two sales on the same day has two correct answers. The database picks one, and the choice may change with the number of processors, the version or the order of writing. In Bača's terms, when partition and order together do not identify a row, `row_number` is not deterministic; if they do, `row_number`, `rank` and `dense_rank` give the same result [@baca2024, p. 2166].

This fault is especially harmful in loads that run again. A step that removes duplicates with `row_number() = 1` may keep one version of the record today and another tomorrow, with no change at the source. The lesson [aula:incremental] uses that technique; its order has to end in a unique column.

### Three rows are not three days
::: experimento The rain that did not fall together
The rain gauge has no readings from 4 to 7 March. Both columns want "rain over three days".
```sql rodar
CREATE TABLE readings (day DATE, rain INTEGER);
INSERT INTO readings VALUES
  ('2026-03-01', 10), ('2026-03-02', 0), ('2026-03-03', 20),
  ('2026-03-08', 30), ('2026-03-09', 0);

SELECT day::VARCHAR AS day, rain,
  sum(rain) OVER (ORDER BY day
    ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS three_rows,
  sum(rain) OVER (ORDER BY day
    RANGE BETWEEN INTERVAL 2 DAYS PRECEDING
              AND CURRENT ROW) AS three_days
FROM readings
ORDER BY day;
```
:::

On the 8th, the first column says 50 mm and the second, 30. If a flood alert goes off above 40, the first raises a false alarm. And the second is not the whole truth either: it adds up what was measured, and the 6th and 7th were not. A third column, with `count(*)` over the same frame, shows that the sum for the 8th comes from a single reading. The number and its coverage go together.

### The window that knows the future
Forecasting models use windows to create columns, such as the average of recent months. An `OVER ()` or a frame that includes the current row puts part of the answer into the model's input.

::: experimento Three averages, only one honest for forecasting
We want to forecast each month's value from what was known **before** it. Month 4 had a spike.
```sql rodar
CREATE TABLE s (month INTEGER, v INTEGER);
INSERT INTO s VALUES (1, 10), (2, 12), (3, 11), (4, 40);

SELECT month, v,
  avg(v) OVER () AS everything,
  avg(v) OVER (ORDER BY month) AS so_far,
  avg(v) OVER (ORDER BY month
    ROWS BETWEEN UNBOUNDED PRECEDING
             AND 1 PRECEDING) AS past_only
FROM s
ORDER BY month;
```
:::

`everything` already knows about the spike in month 1. `so_far` knows about the spike in month 4 itself. The last is the only one that could have been calculated in time, and in the first month it is null, which is honest too: there was no past.

The thesis by Discola Junior, at the Federal University of São Carlos in Brazil, on forecasting solar flares, shows the full discipline. Each example has three separate stretches: the **current window**, with the input data; the **jump**, the interval between the last data and the period being forecast; and the **future window**, which supplies the answer [@discola2019, p. 102]. The jump is the one teams tend to forget. If yesterday's data is only ready tomorrow, the frame cannot end at `1 PRECEDING`: it has to end earlier.

## `PARTITION BY` chooses who competes with whom
The defects above belong to the query. This one lives in the choice of partition, and the query is right in both cases. The chain of pharmacies, the people and the numbers in this scene are fictional.

Raul, the commercial director, wants a ranking of the shops by daily sales per assistant, in pounds, printed on the wall of each one. Yara, who looks after the data, wrote his column and added another:

```sql rodar
CREATE TABLE shops (shop VARCHAR, size VARCHAR, sales INTEGER);
INSERT INTO shops VALUES ('Central', 'large', 900),
  ('Station', 'large', 840), ('Mall', 'large', 780),
  ('Village', 'small', 610), ('Hill', 'small', 570),
  ('Bridge', 'small', 520);

SELECT shop, size, sales,
  rank() OVER (ORDER BY sales DESC) AS overall,
  rank() OVER (PARTITION BY size ORDER BY sales DESC) AS in_size
FROM shops ORDER BY overall;
```

Sidnei manages Village. In the `overall` column he is fourth, and has never done better in two years. In `in_size` he is first. Perla manages Mall: third of six in one column, **last in her group** in the other. Both do the same work in both tables. What changed is whom they are compared with.

Sidnei asked for the partition: his shop has no car park and no cosmetics counter, and so an assistant sells less. Perla was against it: "so Village sells 610 and is the champion, and I sell 780 and I'm the worst?". Raul dislikes two columns because he wants a message that can be read from across the room, and because he suspects, with some reason, that every shop will ask for a partition it can win. By district, by age of the building, by number of shop windows: with six partitions of one shop, there are six champions.

### The criterion has to exist before the result
Yara offered Raul a question to settle the partition: **what can the manager not change, that moves the number?** Size passes. So does the district, perhaps, and it has yet to be measured. The window display does not pass, because it is the manager's own work.

| Path | In favour | What is lost |
|---|---|---|
| The overall column alone, on the wall | one message, one first place | the three small shops learn that there is nothing to be done |
| By size alone, on the wall | compares like with like | it hides that the chain sells more in the large ones, and someone becomes last of three |
| Each manager receives their position within size and the distance to the shop above; Raul sees everything | the information reaches the person who can act | there is no celebration on the wall, and people who like a contest lose the game |

The third won, with size defined by floor area and written down before the month was run. Raul gave way reluctantly. The team at Central, who used to celebrate first place in the staff room, complained about the loss, and it was a real one. Yara also showed him something the ranking hid: the gap between Village and Hill is £40 per assistant, smaller than Village's own variation from one week to the next. The position changes, and the shop has not. The reason is in [aula:groupby], in the part about the extremes of a ranking.

### Does showing the position help? It depends on who is looking
Two studies in real companies point in opposite directions.

Jordi Blanes i Vidal and Mareike Nossol followed a firm that paid by output and, at a certain point, began to tell each person their position in pay and productivity. Productivity rose, and the rise lasted [@blanes2011]. We read the abstract.

Oriana Bandiera, Iwan Barankay and Imran Rasul worked with fruit pickers in the United Kingdom, in teams of five. When the company began to display each team's daily result, average productivity **fell** by 14%, and the fall was in the teams at the bottom [@bandiera2013, p. 5 and 7 of the PDF]. The ranking changed whom people wanted to work with: they swapped friends for people of the same ability, and the help between friends was lost. A cash prize, added to the ranking, raised productivity, and only in the teams at the top.

The designs differ. In the first, each person was told their own position. In the second, a chart was in everyone's sight, and the group was remade every week. The second did not draw lots between groups. Neither is about pharmacies. What supports Yara's choice is the lesson they share: to publish a position is to act on the work, and not a neutral way of showing a column. When the row in the ranking is a person, there is also the law. A case decided in Brazil is in [aula:goodhart].

::: exercicio The last row
A language school wants to publish its twelve teachers in order of the average mark given by students. One of them teaches only beginners at six in the morning. The coordinator has asked for the query today. Say which partition and which extra column you would use, and write what you would tell her in up to four sentences.
:::
::: solucao
Partition by level and time of day, if there are at least a few classes in each cell; with one teacher per cell the position means nothing, and it is better not to number them. The extra column is `count(*)` of answers in the same partition.

One version: "The query will be ready today. I suggest sending each teacher her mark, the number of answers and the average for the same level and time of day, without publishing the list. The six morning classes have 9 answers on average, and at that size two opinions move three positions. If the idea is to find who needs support, start with me on the four whose marks fell two terms running."

**Marking, from 0 to 5.** The partition uses something the teacher does not control (1). Recognises when the group is too small to number (1). Shows the size next to the mark (1). Proposes a destination other than the wall, with a reason (1). Meets what the coordinator needs, instead of only refusing (1).
:::

**One step up.** A principal requires every published position to carry the partition in its title, "3rd of 3 among the large ones", and the partition rule to be written before the month. A director asks what will be done with the last row. If the answer is "help", there is no need for a wall. If it is "hold to account", the first thing to find out is whether the manager is able to change the number.

## When the window is the wrong plan
The window became the default recommendation, and for good reasons. In 2003, a team at IBM presented a rewrite that swaps certain correlated subqueries for window aggregation, to remove repeated reads of the same table [@zuzarte2003]. For two decades, the literature moved in that direction.

Bača argued for the opposite route in 2024. When an outer filter lets few rows through, calculating the window for the whole table is a waste. A join of the table with itself can fetch only what is needed through an index. In his tests, on four databases, the join was in some cases more than ten times faster [@baca2024, p. 2173].

The same paper shows the price. One of the forms of join hit the five-minute limit in 77% of the tests on PostgreSQL, while the query with a window never reached it [@baca2024, p. 2170, table 2]. The window is *robust*: rarely the best, rarely a disaster. The join is *risky*: excellent or terrible, depending on the filter and the index.

The tests have limits that the author states: synthetic data, one or ten million rows, everything in memory and no nulls. The absence of nulls is no small matter.

::: experimento The rewrite that loses rows with nulls
Both queries ask for "the row with the smallest `t` in each `p`", treating null as the smallest. One uses a window; the other joins with each group's minimum.
```sql rodar
CREATE TABLE z (p INTEGER, t INTEGER, x VARCHAR);
INSERT INTO z VALUES (1, 5, 'a'), (1, 5, 'b'), (1, 9, 'c'),
  (2, NULL, 'd'), (2, 3, 'e'), (NULL, 1, 'f');

SELECT p, t, x FROM (
  SELECT *, rank() OVER (PARTITION BY p
                         ORDER BY t NULLS FIRST) AS r
  FROM z)
WHERE r = 1 ORDER BY x;

SELECT z.p, z.t, z.x
FROM z JOIN (SELECT p, min(t) AS t FROM z GROUP BY p) AS m
  ON z.p = m.p AND z.t = m.t
ORDER BY x;
```
:::

The join swaps `d` for `e`, because `min` ignores null, and loses `f`, because `NULL = NULL` is not true. Anyone rewriting for performance has to prove that the columns hold no nulls, or handle both cases.

## What the measurements do not prove
::: limite Read the gains with the size of the sample
The speed-ups in this lesson come from a few systems, almost always with synthetic data and queries written to show the effect. Leis and colleagues tried to use a standard benchmark and gave up, because joins dominated the time and the windows were too simple [@leis2015, p. 1065]. That tells you something about your own case too: in a query with large joins, improving the window may change nothing you can notice.

The 40.7 times in the 2026 paper belong to a frame of a single row, which the optimiser replaces with the column itself. The authors say that a person would not write such a query, but that a program may [@lindner2026, p. 1 and 9 of the open version]. It is not the gain to expect from a moving average.

How much does this weigh in the world? In the records of two large SAP customers, queries with windows accounted for up to 9.5% of total execution time [@lindner2026, p. 1 of the open version]. That is two customers, chosen by the people who ran the study. On Snowflake, windows appear in 11% of dashboard queries, and are 0.6% of the operators executed [@szlang2025, p. 5128, tables 1 and 2]. The two percentages do not contradict each other: the first counts queries, and the second counts parts inside them.
:::

# agora
## Exercises from the basics to qualifying level
Try each one before opening the solution. The answers were checked by running them wherever there is a number.

::: exercicio Frames by hand
A partition has, in order, days 1, 1, 2, 5 and values 4, 6, 10, 3. Without running it, give the result of `sum(amount)` with `ORDER BY day` for: (a) the default frame; (b) `RANGE BETWEEN 1 PRECEDING AND 1 FOLLOWING`; (c) `GROUPS BETWEEN 1 PRECEDING AND 1 FOLLOWING`.
:::
::: solucao
(a) The two day-1 rows are tied: 10, 10. Then 20 and 23.
(b) Day 1 sees days 0 to 2: 4 + 6 + 10 = 20, on both rows. Day 2 sees 1 to 3: 20. Day 5 sees 4 to 6: 3.
(c) The day-1 group sees itself and day 2's: 20, on both rows. Day 2 sees every group: 23. Day 5 sees day 2's and itself: 13.
```sql rodar
SELECT day, amount,
  sum(amount) OVER (ORDER BY day) AS a,
  sum(amount) OVER (ORDER BY day
    RANGE BETWEEN 1 PRECEDING AND 1 FOLLOWING) AS b,
  sum(amount) OVER (ORDER BY day
    GROUPS BETWEEN 1 PRECEDING AND 1 FOLLOWING) AS c
FROM (VALUES (1, 4), (1, 6), (2, 10), (5, 3)) AS t(day, amount)
ORDER BY day, amount;
```
:::

::: exercicio Shares that add up to 100%
A cooperative wants each product with its percentage of the shop's total, only for products that sell more than 10. The percentage is over **all** of the shop's products. Where does the filter go? And what test proves it is right?
:::
::: solucao
The filter uses the amount, which varies within the partition. By the integrity theorem, it cannot go in before the window. Work out the percentage inside and filter outside. The test: without the outer filter, each shop's percentages add up to 100. With the filter in the wrong place, it is the rows *shown* that would add up to 100, a neat and false number.
```sql rodar
CREATE TABLE v (shop VARCHAR, product VARCHAR, total INTEGER);
INSERT INTO v VALUES
  ('north', 'honey', 50), ('north', 'cheese', 40),
  ('north', 'bread', 10), ('south', 'honey', 30),
  ('south', 'tea', 90);

WITH p AS (
  SELECT *, 100.0 * total
              / sum(total) OVER (PARTITION BY shop) AS pct
  FROM v
)
SELECT shop, product, round(pct, 1) AS pct,
       round((SELECT sum(q.pct) FROM p AS q
              WHERE q.shop = p.shop), 1) AS shop_sum
FROM p WHERE total > 10
ORDER BY shop, product;
```
:::

::: exercicio Which window needs a sort?
For each expression, say whether the database has to sort and why: (a) `sum(v) OVER ()`; (b) `sum(v) OVER (PARTITION BY p)`; (c) `rank() OVER (PARTITION BY p ORDER BY v)`; (d) `sum(v) OVER (ORDER BY d ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING)`.
:::
::: solucao
(a) No. It is one total, attached to every row. (b) No. One total per group, with a hash table, and then one lookup per row. Lindner and colleagues record this swap as replacing the window with a grouping and a join, worthwhile or not depending on the number of partitions [@lindner2026, p. 5 of the open version]. (c) Yes: the answer is the position itself. (d) It should not need to: the frame is the whole partition, and the sum does not depend on the order. The `ORDER BY` is there without a purpose. If your database sorts anyway, only the plan will tell.
:::

::: exercicio Counting distinct values in a moving frame
We want, for each visit, how many **different** people appeared in the last 20 visits. Counting distinct values is not an aggregate that combines by blocks: 3 people in one block and 4 in another may give from 4 to 7. Prove that the problem turns into an ordinary count and write the query using `lag`.
:::
::: solucao
Let $a(j)$ be the position of the previous visit by the same person as visit $j$, or $-\infty$ if there is none. Claim: the number of different people in $[l, r]$ is the count of positions $j$ in $[l, r]$ with $a(j) < l$.

Proof. Each person present in the interval has a *first* visit within it, and only one. A visit $j$ in the interval is its person's first there if and only if that person's previous visit is outside, that is, $a(j) < l$. Counting first visits is counting people. $\blacksquare$

The query works out $a(j)$ with `lag` and counts with a join. The second part checks it against the moving `count(DISTINCT ...)`, which DuckDB offers.
```sql rodar
CREATE TABLE visits AS
  SELECT i AS n, (i * i * i + i // 7) % 23 AS person
  FROM range(1, 201) AS r(i);

WITH a AS (
  SELECT n, person, coalesce(lag(n) OVER (
      PARTITION BY person ORDER BY n), -100) AS prev
  FROM visits
), firsts AS (
  SELECT x.n, count(*) AS d
  FROM a AS x JOIN a AS y
    ON y.n BETWEEN x.n - 19 AND x.n AND y.prev < x.n - 19
  GROUP BY x.n
), direct AS (
  SELECT n, count(DISTINCT person) OVER (ORDER BY n
    ROWS BETWEEN 19 PRECEDING AND CURRENT ROW) AS d
  FROM visits
)
SELECT count(*) AS total_rows,
       count(*) FILTER (WHERE p.d = q.d) AS equal_rows,
       min(p.d) AS smallest, max(p.d) AS largest
FROM firsts AS p JOIN direct AS q USING (n);
```
The join makes up to 20 comparisons per row. A better algorithm sees each visit as a point $(j, a(j))$ and each frame as a question, "how many points with $l \le j \le r$ and $a(j) < l$", which a tree with sorted lists answers in polylogarithmic time. Another way out, by Wesley and Xu, keeps a table with the count of each value and updates it when the frame moves [@wesley2016, p. 1224].
:::

::: exercicio Reusing the minimum of a smaller window
A dashboard shows the minimum every 20, 30 and 40 minutes. When can the 40-minute minimum be assembled from the 20-minute one? And the 30-minute one? Does this hold for the sum? And for the median?
:::
::: solucao
The 40-minute block is the union of two 20-minute blocks, with nothing left over and no overlap: the 40-minute minimum is the smaller of the two minima, and the same holds for the sum. The 30-minute one is not a union of 20-minute blocks with the same cuts. But all three can be assembled from 10-minute blocks, which nobody asked for. Wu, Bernstein, Raizman and Pavlopoulou call such auxiliary windows factor windows, choose which to create by cost and report up to 16.8 times more throughput [@wu2020, p. 1]. For the minimum, blocks may even overlap, since counting a value twice does not change the smallest; for the sum, they may not. The median is not assembled from medians: 1, 2, 9 and 3, 4, 5 have medians 2 and 4, and the median of all six is 3.5, but 2, 2, 2 and 4, 4, 90 also have medians 2 and 4, and that of the six is 3.
:::

::: exercicio Qualifying level: numbering is as hard as sorting
Consider algorithms that learn about the column `v` only by comparing two values. (1) Prove that calculating `row_number() OVER (ORDER BY v)` for $n$ distinct values requires, in the worst case, at least $\log_2 (n!)$ comparisons. (2) Conclude that no pruning improves the order of magnitude when every row is requested. (3) Explain why this does not contradict the pruning for "the top three".
:::
::: solucao
(1) A comparison algorithm is a decision tree: each node asks "$v_i < v_j$?", and each leaf gives an answer. The answer is the list of positions, that is, a permutation of $1, \dots, n$. For each permutation there is an input that has it as the correct answer: use the numbers themselves. So there are at least $n!$ leaves with different answers. A binary tree of height $h$ has at most $2^h$ leaves, so $2^h \ge n!$ and $h \ge \log_2(n!)$.

(2) Half the factors of $n!$ are greater than or equal to $n/2$, so $\log_2(n!) \ge \frac{n}{2}\log_2\frac{n}{2}$, which grows like $n \log n$. Merge sort makes $O(n \log n)$ comparisons. Full numbering is pinned between the two.

(3) In the filtered question, the answer is not a permutation. It is a set of 3 rows with their order, and there are $n(n-1)(n-2) < n^3$ possibilities. The same argument only requires about $3 \log_2 n$ comparisons. Another argument gives the right floor: every row outside the three has to lose at least one comparison, otherwise there is no way to discard it, and that already costs $n - 3$. Pruning with a heap makes one comparison for each row discarded at once, plus the few entries into the heap. The lower bound changes because the *question* changed. The filter on the position is information the optimiser can use, and that is the opening the 2026 paper exploits.

The bound also depends on the model. With small integers, radix sort does not compare values with each other and escapes it.
:::

## A research plan that fits into four weeks
**Question.** In a real set of your team's queries, how many windows with an `ORDER BY` have a possible tie and an implicit frame?

**Why it matters.** We did not find a published measurement of how often this fault occurs. A number, even a local one, is already new.

**Method.**
1. Week 1: gather the version-controlled queries of one project. Extract each `OVER` with an SQL parser, not with a text search. Record partition, order, frame and function.
2. Week 2: for each window, test on the data whether partition plus order identify the row. A query with `GROUP BY` and `HAVING count(*) > 1` answers that.
3. Week 3: where a tie is possible, run the original version and one with `ROWS` and a tie-break. Count the rows whose value differs.
4. Week 4: show the cases to the people who wrote them and ask which result they wanted, without first saying which is which.

**Threats.** One team does not represent the others. A tie that is absent today may appear tomorrow. And a query corrected before it reached the repository does not show up, which leads to an undercount.

**What would change the conclusion.** If almost all the authors want the result in which ties are added together, the default frame is right for them, and the advice in this lesson should be softer.

# lembrar
## What is proved, what was measured and what is a choice
- **Proved here:** the window preserves the row count; filters that respect whole partitions may go in first; any frame is covered by a few blocks; the moving maximum costs up to three combinations per row; numbering everything is as hard as sorting.
- **Proved by others:** finding the cheapest plan for a set of windows is NP-hard [@cao2012, p. 1248].
- **Measured:** sorting dominates the time; pruning by partition helps a great deal with large partitions and gets in the way with tiny ones. This holds for the systems and data tested.
- **A choice of the standard:** the implicit frame with `RANGE`; null as one more value in the partition.
- **This lesson's opinion:** always write out the frame and the tie-break. It costs one line and removes two classes of fault.

::: debate Window or join: who decides?
**For the window.** One pass, predictable time, short text. The line that runs from IBM's rewrite in 2003 to the pruning of 2026 improves the operator and keeps the query as the person wrote it [@zuzarte2003; @lindner2026].

**For the join.** With a selective filter and an index, reading everything is a waste, and the window operator has no way of avoiding that by itself [@baca2024, p. 2162].

**Where they agree.** The decision should belong to the optimiser, by cost. Bača tested the idea by letting the database itself estimate both plans and choose the smaller, and saved at least a third of the total time on average [@baca2024, p. 2173]. Lindner and colleagues propose the reverse for some of the rules: apply without costing the ones that never make things worse, and save the comparison for the rest [@lindner2026, p. 4 of the open version].

**This lesson's reading.** Write with a window, for clarity. Look at the plan when the query filters a few rows out of a large table. That is when the rewrite may pay off, and when an index makes a difference. How to read that plan is the subject of the next lesson, [aula:indice].
:::

## Open problems and how to attack them
::: aberto A frame for any function
The standard does not allow a frame on the median, the distinct count or the position. Vogelsgesang and colleagues propose lifting the ban and present algorithms for all the functions of SQL:2011, with the exception of `dense_rank` [@vogelsgesang2022].

Theory suggests that cost is not the obstacle. Gfeller and Sanders calculate $k$ interval medians of a list of $n$ items in time $O(n \log k + k \log n)$ [@gfeller2009, p. 1]. With one frame per row, $k = n$, and the total is $O(n \log n)$: the same order as the sort the window already pays for. That calculation is this lesson's inference, and the constants may change the picture. For the mode, the most frequent value, the situation looks worse: the structures by Krizanc, Morin and Smid trade nearly quadratic space for a fast answer [@krizanc2003, p. 1-2].

**How to investigate.** Implement the moving median by three methods on an open database and measure it with fixed and highly variable frames. **Threat:** data that is already nearly sorted favours methods that reuse the previous frame. **What would change the conclusion:** a method whose cost stayed within twice that of the sort in every case would remove the performance argument against changing the standard.
:::

::: aberto Which algebraic rules are still missing?
The table of equivalences from 2026 has 14 rules. The authors say they do not claim to be complete and expect to find many more of the kind that removes redundant columns [@lindner2026, p. 4 of the open version]. Pruning inside the sort was built for ranking functions; extending it to running totals with a ceiling is presented as possible, at a higher cost [@lindner2026, p. 8 of the open version].

**How to investigate.** Generate random queries with windows, apply a candidate rule and compare the results on small tables, with nulls and ties. Running them refutes, but does not prove; whatever survives deserves a proof. **Threat:** the generator may never produce the case that breaks the rule.
:::

::: aberto Keeping windows up to date when a row changes
Inserting a sale in the middle of the history alters every running total after it. Recalculating everything is expensive. DBSP, a theory of incremental maintenance, covers queries with `OVER` through a window operator on timestamped data, with bounded memory when the clock only moves forward [@budiu2023, p. 1611]. For associative aggregates, a tree updates a value in logarithmic time and also serves out-of-order data [@tangwongsan2015, p. 702]. Traub's thesis organises the field by the features of the workload: type of window, measure, function and order of arrival; no earlier technique covered them all [@traub2019, p. 104-105].

**What remains hard** is the *output*. Even if the calculation is fast, a running total over a million rows has a million answers to correct when the first one changes. That is a consequence of the definition, not of the algorithm. **How to investigate.** Measure, in a real case, how many published rows change per correction, and compare that with storing totals by block and adding up on read. The lesson [aula:microbatch] discusses the practical version of this trade.
:::

## How to keep studying
Read in this order: section 2 of Leis and colleagues, three pages that explain the semantics better than many manuals; the table of equivalences by Lindner and colleagues, trying to prove two of the lines yourself; the paper by Tangwongsan and colleagues on the two stacks, with pencil and paper; and Bača's, as an exercise in critical reading, looking for where the experiments favour the thesis.

Then go back to the chart in this lesson, in which Raí overtakes Lia in the third week. You can now say what it took to draw it: two partitions, one order without ties, one growing frame and six rows that were still six.
