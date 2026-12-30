# ideia
## Grouping changes the question each row answers
Before `GROUP BY`, a row is a delivery. Afterwards, it is an area. The operation has two parts, and keeping them apart helps to predict everything that follows: first **divide** the rows, then **summarise** each part.

::: definicao Grouping
Let $R$ be a table and $A$ one or more columns. Two rows fall in the same group when they have the same values in $A$, and here two nulls count as equal. A summary $f$ receives the multiset of values of a group and returns a single value. The result has one row per group:

$$ \gamma_{A,f}(R) = \{\, (a,\; f(\text{values of the rows with } A = a)) \;:\; a \text{ appears in } R \,\} $$
:::

Since the groups divide the table with nothing left over and nothing repeated, three checks come for free:
- the number of rows in the result, without `HAVING`, is the number of different values of $A$, counting null as one of them;
- the sum of the groups' `count(*)` is the number of rows in the table;
- the sum of the groups' sums is the overall sum.

In the lesson's table: 3 groups, $3 + 2 + 1 = 6$ deliveries, $15 + 12 + 3 = 30$ kg. With `HAVING`, Hill leaves and the accounts stop balancing. That is why it is worth running the version without `HAVING` before trusting the other.

## `GROUP BY` was born with the language; `HAVING` came later
The 1974 paper that introduced SQL already has `GROUP BY`. The authors say that this way of gathering rows turned up often in people's questions, and so it was given its own wording. The rule behind this lesson's error is already there too: a column outside the grouping may appear only inside a summary [@chamberlin1974, p. 258].

The difference is the filter. In their example, the condition on the count came in a `WHERE` written **after** the `GROUP BY`. In 1976, the grammar of System R already separates the two, under the name `HAVING` [@astrahan1976, p. 131]. Shute and colleagues see a patch in this: the same operation, filtering, was given different words according to the moment it happens [@shute2024, p. 4052]. The criticism helps learning. `WHERE` and `HAVING` are the same gesture on different tables: one of deliveries, the other of areas.

## Three families of summary, and the family decides what can be reused
You have the sum for each day and want the month's: add up the sums. You have the median for each day and want the month's: there is no way. Gray and colleagues organised this difference into three families [@gray1997, p. 13 of the open version].

::: definicao Distributive, algebraic and holistic summaries
Split the data into any pieces.
- **Distributive:** the summary of the whole comes from the summaries of the pieces. `sum`, `min`, `max` and `count`, where the counts are added up.
- **Algebraic:** it comes from a fixed quantity of numbers stored per piece. `avg` needs two, the sum and the count.
- **Holistic:** no fixed quantity of numbers per piece is enough in general. `median` and `count(DISTINCT ...)`.
:::

```svg alt="Three bands. In the distributive one, sums 15 and 20 become 35. In the algebraic one, pairs of sum and count become 35 divided by 4. In the holistic one, 3 people and 1 person do not say how many there are in all" legenda="In each band, the blue boxes are what each file stored. On the right, what can be obtained by combining only those."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="10" y="14" width="380" height="84" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="24" y="40" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">Distributive</text><text x="376" y="40" fill="#a9b7c6" font-size="15" text-anchor="end">sum, min, max</text><rect x="24" y="54" width="106" height="32" rx="7" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="77" y="76" fill="#e6edf3" font-size="15" text-anchor="middle">sum 15</text><rect x="142" y="54" width="106" height="32" rx="7" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="195" y="76" fill="#e6edf3" font-size="15" text-anchor="middle">sum 20</text><path d="M254 70H278" stroke="#a9b7c6" stroke-width="2.5"/><path d="M276 64l10 6-10 6z" fill="#a9b7c6"/><text x="334" y="76" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">sum 35</text><rect x="10" y="110" width="380" height="84" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="24" y="136" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">Algebraic</text><text x="376" y="136" fill="#a9b7c6" font-size="15" text-anchor="end">avg</text><rect x="24" y="150" width="106" height="32" rx="7" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="77" y="172" fill="#e6edf3" font-size="15" text-anchor="middle">15 and 3</text><rect x="142" y="150" width="106" height="32" rx="7" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="195" y="172" fill="#e6edf3" font-size="15" text-anchor="middle">20 and 1</text><path d="M254 166H278" stroke="#a9b7c6" stroke-width="2.5"/><path d="M276 160l10 6-10 6z" fill="#a9b7c6"/><text x="334" y="172" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">35 / 4</text><rect x="10" y="206" width="380" height="84" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="24" y="232" fill="#fb8b8b" font-size="16" text-anchor="start" font-weight="700">Holistic</text><text x="376" y="232" fill="#a9b7c6" font-size="15" text-anchor="end">median, distinct</text><rect x="24" y="246" width="106" height="32" rx="7" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="77" y="268" fill="#e6edf3" font-size="15" text-anchor="middle">3 people</text><rect x="142" y="246" width="106" height="32" rx="7" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="195" y="268" fill="#e6edf3" font-size="15" text-anchor="middle">1 person</text><path d="M254 262H278" stroke="#a9b7c6" stroke-width="2.5"/><path d="M276 256l10 6-10 6z" fill="#a9b7c6"/><text x="334" y="268" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">no way</text></svg>
```

The mean is the treacherous case. It **looks** distributive, and many spreadsheets take the mean of the means. What can be combined are the sum and the count. Whoever stores only the mean has thrown away half of what was needed.

::: experimento What can be combined and what cannot
The deliveries of one week are in two files. The last column of each row uses only the files' summaries.
```sql rodar
CREATE TABLE d (file INTEGER, donor VARCHAR, kg INTEGER);
INSERT INTO d VALUES (1, 'Ana', 10), (1, 'Bia', 2),
  (1, 'Caio', 3), (2, 'Ana', 20);

WITH p AS (SELECT file, sum(kg) AS s, count(*) AS n,
                  avg(kg) AS mean,
                  count(DISTINCT donor) AS people
           FROM d GROUP BY file)
SELECT 'sum' AS summary, (SELECT sum(kg) FROM d) AS correct,
       sum(s) AS combined FROM p
UNION ALL SELECT 'mean of means', (SELECT avg(kg) FROM d),
  avg(mean) FROM p
UNION ALL SELECT 'sum / count', (SELECT avg(kg) FROM d),
  sum(s) / sum(n) FROM p
UNION ALL SELECT 'people',
  (SELECT count(DISTINCT donor) FROM d), sum(people) FROM p;
```
:::

The mean of the means gives 12.5 when the true one is 8.75. Ana was counted twice in the total number of people. Both calculations run without complaint.

## Neighbours of grouping
| Neighbour | How it differs |
|---|---|
| Summary without `GROUP BY` | the whole table is a single group, and one row always comes out, even when the table is empty |
| `DISTINCT` | it divides and does not summarise: it is a `GROUP BY` without functions |
| Window function | it summarises and does **not** gather: each row is still there, with the total beside it; see [aula:janela] |
| `ORDER BY` | it puts equal rows side by side and gathers nothing |
| Cross table | it is grouping by two columns, with one of them turned sideways |

The first row hides a case that breaks programs. On an empty table, `SELECT count(*), sum(kg)` returns one row, with zero and null. With `GROUP BY area`, the same query returns no rows: without data, there are no areas. The DuckDB documentation records that only `count` gives zero for an empty group; the others give null [@duckagg].

# imagine
## The crates get the sorting right and hide what is lost
The scene with the crates gets the central point right: after sorting, the question is about the crate. It is also right about the bag without a weight, which counts as a bag and does not enter the sum.

It hides three things:
- **The crate keeps the bags; the query result does not.** After the summary, the deliveries are no longer there. Whoever receives only the totals cannot redo the calculation another way.
- **There is a crate only for those who sent a bag.** An area without any delivery does not appear with a zero. It does not appear.
- **The crates are not the same size.** Comparing the mean of a crate with 3 bags and that of one with 3,000 treats as equal two measurements of very different reliability.

Each of these points returns further on as a real mistake.

# preveja
## The `GROUP BY` message is among the most common
If your prediction was 1 or 2, you counted groups or people. That is the right doubt to have: `count` changes its meaning according to what is inside the brackets.

Neumann and Leis gathered queries sent to a site used mostly by students. Of the 50,683 that gave an error, 9% stopped at the message that the column must appear in the `GROUP BY`. It was the third most frequent. Another 1.9% put the summary in a forbidden place, such as `WHERE` [@neumann2024, table 1 and p. 3]. The figures come from people revising for an exam in 2019, and they show only errors the database refuses. Those it accepts, such as the mean of the means, are left out.

There is a second kind of surprise. In the survey by Toussaint and colleagues on nulls, grouping by a column with nulls produced by an outer join was the point of greatest disagreement: 63.2% would prefer another result [@toussaint2022, p. 2621]. SQL gathers all the nulls into one group, although it says that `NULL = NULL` is not true. The lesson [aula:null] explains the four rules.

::: experimento Five counts over the same six deliveries
Write down five numbers before you run it.
```sql rodar
CREATE TABLE donations (area VARCHAR, donor VARCHAR, kg INTEGER);
INSERT INTO donations VALUES
  ('Centre', 'Ana', 10), ('Centre', 'Bia', NULL),
  ('Centre', 'Ana', 5),
  ('Lake', 'Caio', 8), ('Lake', 'Davi', 4), ('Hill', 'Eva', 3);

SELECT count(*) AS rows_in, count(kg) AS weighed,
       count(DISTINCT donor) AS people,
       count(DISTINCT area) AS areas,
       count(kg > 5) AS trap
FROM donations;
```
:::

The last column catches many people. `kg > 5` is true, false or null, and `count` counts everything that is not null, the false ones included. To count the bags above 5 kg, write `count(*) FILTER (WHERE kg > 5)`.

## Four bets that run and go wrong
| Bet | What happens | Rule |
|---|---|---|
| the mean of the means is the mean | only when the groups have the same size, or by coincidence | `avg` is algebraic, not distributive |
| adding up the distinct counts gives the total of distinct | it counts twice whoever appears in two groups | `count(DISTINCT)` is holistic |
| an area without deliveries appears with 0 | it does not appear | a group exists only if it has a row |
| `HAVING` and `WHERE` are interchangeable | only for conditions on the grouping columns | one filters rows, the other filters groups |

# rodar
## The database does not sort rows into crates: it keeps a scoreboard
The word "group" suggests gathering equal rows and only then adding up. In practice, the most used method reads each row once and updates a scoreboard: a **hash table**, in which each group key leads straight to its running total. For `sum` and `count`, the scoreboard stores two numbers per group. The rows go by and are forgotten.

The consequence is a plain cost model: the work grows with the number of **rows**, and the memory grows with the number of **groups**. Grouping a billion sales by state fits in a few kilobytes. Grouping by sale number requires storing a billion entries.

The alternative is to sort by the key. With the rows in order, the groups arrive whole, one after another, and only the current group has to be remembered. Do, Graefe and Naughton sum up the choice: hashing is ideal when the result fits in memory; sorting pays off when input and output are both large and the order will be used again. They propose a sort-based algorithm which they state is never worse than the two traditional ones, in use at Google [@do2020, p. 1].

## When memory runs out, some databases fall off a cliff
If the groups do not fit, the database has to use the disk. Kuiper, Boncz and Mühleisen show that many analytical systems abort the query or switch to a much slower method, and one extra row may make the difference. Their work, in DuckDB, makes performance worsen gradually, with the same algorithm inside and outside memory [@kuiper2024, p. 1 and 2]. Kuiper's thesis, from 2026, extends the idea to sorting and joins [@kuiper2026].

The lesson for anyone who writes queries comes before the database: count the groups. `SELECT count(DISTINCT key)` tells you the size of the scoreboard. If it is almost equal to the number of rows, the grouping is not summarising anything, and perhaps the question is wrong.

## Summarising in parts: how much is saved before travelling
With several machines, or several cores, each makes a partial scoreboard of its piece, and the scoreboards are combined. This is where Gray's families turn into money: distributive and algebraic summaries let you send the scoreboard instead of the rows.

::: teorema Rows left after the partial summary
If each of the $m$ rows on a machine has a key drawn uniformly from $G$ groups, independently, the expected number of rows in the partial scoreboard is

$$ G\left(1 - \left(1 - \frac{1}{G}\right)^{m}\right) $$
:::
::: demonstracao
A given group does **not** appear in any of the $m$ rows with probability $(1 - 1/G)^m$. It appears with the complementary probability. The number of groups that appear is the sum, over the $G$ groups, of indicators that are 1 with that probability. The expectation of the sum is the sum of the expectations.
:::

::: experimento When it is worth summarising first
One machine with 100 thousand rows, for four numbers of groups. The last column says what share of the rows still has to travel.
```python rodar
import random


def partial(m, groups, seed=1):
    r = random.Random(seed)
    return len({r.randrange(groups) for _ in range(m)})


def formula(m, g):
    return g * (1 - (1 - 1 / g) ** m)


m = 100_000
for g in (27, 5_000, 100_000, 10_000_000):
    n = partial(m, g)
    print(f"{g:>10} groups: measured {n:>6}", f"formula {formula(m, g):>9.1f} travel {n / m:.2%}")
```
:::

```svg alt="Bars for four numbers of groups: with 27 groups 0.03 per cent of the rows travel; with 5,000, 5; with 100,000, 63; with 10 million, 99.5" legenda="Each bar starts from the same 100,000 rows. Blue is what is left to send after the partial scoreboard: the saving vanishes when there are as many groups as rows."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="112" y="62" fill="#e6edf3" font-size="15" text-anchor="end">27</text><rect x="122" y="44" width="190" height="26" rx="5" fill="#17202c" stroke="#33445a"/><rect x="122" y="44" width="2" height="26" rx="4" fill="#6aaeff"/><text x="320" y="62" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">0.03%</text><text x="112" y="104" fill="#e6edf3" font-size="15" text-anchor="end">5,000</text><rect x="122" y="86" width="190" height="26" rx="5" fill="#17202c" stroke="#33445a"/><rect x="122" y="86" width="9" height="26" rx="4" fill="#6aaeff"/><text x="320" y="104" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">5%</text><text x="112" y="146" fill="#e6edf3" font-size="15" text-anchor="end">100,000</text><rect x="122" y="128" width="190" height="26" rx="5" fill="#17202c" stroke="#33445a"/><rect x="122" y="128" width="120" height="26" rx="4" fill="#6aaeff"/><text x="320" y="146" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">63%</text><text x="112" y="188" fill="#e6edf3" font-size="15" text-anchor="end">10 million</text><rect x="122" y="170" width="190" height="26" rx="5" fill="#17202c" stroke="#33445a"/><rect x="122" y="170" width="189" height="26" rx="4" fill="#6aaeff"/><text x="320" y="188" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">99.5%</text><text x="112" y="28" fill="#a9b7c6" font-size="15" text-anchor="end">groups</text><text x="217" y="28" fill="#a9b7c6" font-size="15" text-anchor="middle">rows that still travel</text></svg>
```

With 27 groups, 27 rows travel instead of 100 thousand. With ten million, almost everything travels, and the partial scoreboard only cost work. The hypothesis of a uniform draw is pessimistic in one sense: if a few keys concentrate the rows, the partial summary saves more.

What systems do today is divide the keys between the cores, after a partial summary. Xue and Marcus questioned the custom in 2025. With a single table, shared by all the cores and designed only for grouping, they matched or beat the dominant method in most tests. The exception was the case of many groups with a few heavily repeated keys and many cores [@xue2025, p. 1 and 9]. The authors themselves warn that they do not show a winner. The data were synthetic.

# linhas
## Line 1: when a loose column is allowed
The database refused `donor` because the Centre group has two names. What if the column always had a single value per group? The idea has a name: $B$ **functionally depends** on $A$ when two rows with the same $A$ always have the same $B$. The order number determines the order date.

::: teorema A column without a summary is well defined only with dependence
The value of $B$ in the result of `GROUP BY A` is unique, in every group, if, and only if, $B$ functionally depends on $A$ in the table.
:::
::: demonstracao
A group is the set of rows with a given value of $A$. If $B$ depends on $A$, all of them have the same $B$, and there is a single value. If it does not, there are two rows with the same $A$ and different values of $B$. They are in the same group, which then has at least two candidates.
:::

Each database deals with this in its own way:
- PostgreSQL accepts the loose column when the group is the table's primary key, because then the schema guarantees the dependence [@pggroup, section 7.2.3].
- SQLite does not check and shows the value from an arbitrarily chosen row, with a special case for `min` and `max` [@sqlitequirks, section 6].
- DuckDB refuses, as you saw.

If you want **some** name, whichever it is, say so with `any_value(donor)`. If you want the name of whoever gave the largest bag, use `arg_max(donor, kg)`. Both forms tell the reader what you intended.

```sql rodar
CREATE TABLE donations (area VARCHAR, donor VARCHAR, kg INTEGER);
INSERT INTO donations VALUES
  ('Centre', 'Ana', 10), ('Centre', 'Bia', NULL),
  ('Centre', 'Ana', 5),
  ('Lake', 'Caio', 8), ('Lake', 'Davi', 4), ('Hill', 'Eva', 3);

SELECT area, arg_max(donor, kg) AS largest_bag_from,
       max(kg) AS kg
FROM donations GROUP BY area ORDER BY area;
```

## Line 3: why counting different values is expensive
`count(*)` needs one number per group. `count(DISTINCT donor)` needs to remember everyone who has gone by. This is not a lack of cleverness in the database.

::: teorema Counting distinct values exactly requires proportional memory
Take a program without randomness that reads a sequence once, with values from a set of $n$ possible ones, and is always right about how many different values it saw. It needs at least $n$ bits of memory.
:::
::: demonstracao
There are $2^n$ subsets of the $n$ values. Suppose the memory has fewer than $n$ bits, and therefore fewer than $2^n$ states. Then two different subsets, $S$ and $T$, read one element at a time, leave the program in the same state. Since the answer comes from the state, it is equal for both, and $|S| = |T|$. Being different and of the same size, there is an $x$ in $S$ that is not in $T$. Make the program read $x$ next, in both cases. It starts from the same state, reads the same value and ends in the same state, with the same answer. But the right answers are $|S|$ and $|T| + 1$, which are different. The program is wrong in one of the cases.
:::

Alon, Matias and Szegedy proved something stronger: even a reasonable approximation requires proportional memory if the program cannot use randomness. With randomness **and** approximation together, the memory falls to the order of the logarithm of $n$ [@alon1999, p. 15 and 16 of the open version]. Both concessions are needed.

The idea that exploits this fits in one sentence. Pass each value through a function that scatters it between 0 and 1 as if at random; repeats land on the same point. The more different values, the closer to zero the smallest of them lies.

::: lema The smallest of n random points
If $n$ points are drawn uniformly between 0 and 1, independently, the smallest has mean $1/(n+1)$.
:::
::: demonstracao
The smallest is above $x$ when all are, which has probability $(1-x)^n$. The mean of a non-negative quantity is the integral of the probability that it exceeds $x$: $\int_0^1 (1-x)^n\,dx = 1/(n+1)$.
:::

A single point varies too much. Keeping the $k$ smallest, the position of the largest of them gives a steadier estimate: $(k-1)/x_{(k)}$.

::: experimento Estimate 50 thousand with few stored numbers
There are 200 thousand rows with 50 thousand different values. The program uses only the $k$ smallest points.
```python rodar
import hashlib
import heapq


def point(value):
    b = hashlib.sha256(str(value).encode()).digest()[:8]
    return int.from_bytes(b, "big") / 2**64


def estimate(values, k):
    smallest = heapq.nsmallest(k, {point(v) for v in values})
    return round((k - 1) / smallest[-1])


for k in (16, 256, 1024):
    e = estimate((i % 50_000 for i in range(200_000)), k)
    print(f"k = {k:>4}: {e} ({e / 50_000 - 1:+.1%})")
```
The set inside `estimate` stores everything, to keep the code short. A real version keeps only the $k$ smallest as it reads.
:::

A single run does not show the precision. The typical error of this method is close to $1/\sqrt{k}$ [@heule2013, p. 1]: 25% for 16 points, 6% for 256 and 3% for 1,024. The result with 16 was luck, and the one with 256 was a little worse than typical. A more economical method, HyperLogLog, works with patterns of bits instead of the smallest point. Its typical error is about $1.04/\sqrt{m}$ with $m$ registers, and 1.5 kB already give around 2% for more than a billion values [@flajolet2007, p. 127]. And it solves the problem of the families: two HyperLogLog records are combined by taking the maximum, position by position. The **approximation** of the distinct count is reusable, although the exact count is not.

### Dividing twice avoids storing sets
Inside the database, counting distinct values per group is often rewritten as two groupings: one that removes repeats and another that counts.

```sql rodar
CREATE TABLE donations (area VARCHAR, donor VARCHAR);
INSERT INTO donations VALUES ('Centre', 'Ana'), ('Centre', 'Bia'),
  ('Centre', 'Ana'), ('Lake', 'Caio'), ('Lake', 'Davi');

SELECT area, count(DISTINCT donor) AS direct
FROM donations GROUP BY area ORDER BY area;

SELECT area, count(donor) AS in_two_stages
FROM (SELECT area, donor FROM donations GROUP BY area, donor)
GROUP BY area ORDER BY area;
```

The two forms coincide because the first grouping leaves each pair of area and person only once. The second stage counts with `count(donor)`, and not with `count(*)`, so that a null donor stays out, as in `count(DISTINCT)`. The rewrite divides well between machines: equal pairs go to the same place, and the final stage is distributive. The memory does not vanish, it changes shape: now there are many small groups, which can go to disk.

## Line 4: the sum may change with the order of the rows
For integers, adding in any order gives the same. For floating-point numbers it does not, because each addition is rounded.

```sql rodar
SELECT sum(x) AS one_order
FROM (VALUES (1, 1e16::DOUBLE), (2, 1.0), (3, -1e16)) AS t(i, x);

SELECT sum(x) AS another_order
FROM (VALUES (1, 1e16::DOUBLE), (2, -1e16), (3, 1.0)) AS t(i, x);
```

The same three numbers, two totals. With several cores, the order of the additions may change between runs. Müller and colleagues show the case in a well-known database, in which changing a column unrelated to the sum altered the result, and recall that a `HAVING` with a threshold may then include or exclude a group for no visible reason. Their solution guarantees the same total, bit by bit, at a cost of 2.7% of the whole query in the tests, although the grouping on its own becomes about twice as slow [@muller2018, p. 1 and 2].

For money, the way out is another: use `DECIMAL`, which adds whole pennies. Floating point suits measurements, in which the last digit had no meaning anyway.

## Deleting a row separates the sum from the maximum
Storing ready-made summaries and updating them is cheaper than recalculating everything. For rows that **arrive**, `sum`, `count` and `max` are alike: compare with what is stored and adjust. For rows that **leave**, they are not.

::: teorema The stored maximum does not survive a deletion
There is a way to update the `sum` and `count` of a group after a deletion knowing only the stored summary and the deleted value. For `max`, there is none.
:::
::: demonstracao
If the summary is $(s, n)$ and a non-null value $v$ leaves, the new summary is $(s - v, n - 1)$. For `max`, take the groups $\{5, 9\}$ and $\{7, 9\}$. Both store 9. Delete the 9 from both. The right answers are 5 and 7, but whoever knows only "the maximum was 9" and "a 9 left" sees the same situation in both cases, and can give only one answer.
:::

Gray and colleagues already described `max` in this way: painless to query and insert, and holistic to delete [@gray1997, p. 15 of the open version]. The class of a summary depends on the operation, and not only on the function. Anyone who receives corrections and cancellations, as in [aula:cdc], needs to think about this before storing a "highest value of the month". Floating point gets in the way even of the sum: subtracting what was added does not always return to the number from before.

## Lines 5 to 7: what `WHERE` can do in place of `HAVING`
`WHERE` drops rows before the scoreboard is built. `HAVING` drops groups when the scoreboard is ready. When both are possible, the first saves work.

::: teorema A condition on the key can move down
If the condition $p$ uses only the grouping columns $A$, filtering the groups by $p$ afterwards gives the same as filtering the rows by $p$ beforehand.
:::
::: demonstracao
All the rows of a group have the same value of $A$. So $p$ gives the same result on all of them and on the group's row. Filtering beforehand keeps the whole group, when $p$ is true, or removes it whole. The groups that are kept have exactly the same rows, and therefore the same summaries.
:::

With `sum(kg) > 5` there is no way to move down: no row on its own knows the area's sum. And the pair `WHERE kg > 5` and `HAVING sum(kg) > 5` answers two questions. The first throws away small bags; the second, areas with little weight. In Lake, the bags of 8 and 4 add up to 12. With the `WHERE`, only the one of 8 would be left.

## When the mean of the means is right
Now the size of the error can be stated exactly.

::: teorema Mean of the means and overall mean
Let there be $K$ groups, with $n_g$ values and mean $m_g$ each. Write $\bar{n}$ and $\bar{m}$ for the plain means of the $n_g$ and of the $m_g$. Then

$$ \underbrace{\frac{\sum_g n_g m_g}{\sum_g n_g}}_{\text{overall mean}} = \bar{m} + \frac{\operatorname{Cov}(n, m)}{\bar{n}} $$

with the covariance calculated across the $K$ groups, dividing by $K$.
:::
::: demonstracao
Divide numerator and denominator by $K$. The denominator becomes $\bar{n}$. The numerator becomes the mean of the products $n_g m_g$, which is $\bar{n}\,\bar{m} + \operatorname{Cov}(n, m)$, by the definition of covariance. Dividing by $\bar{n}$ gives the result.
:::

The two means coincide when the size of the group is unrelated to its mean. Equal sizes are one case. If the larger areas donate lighter bags, the mean of the means is too high. It is the same calculation as the bias of what is missing, in [aula:null], with the size of the group in the role of presence.

Neither of the two is "the wrong one" by nature. "How much does a bag weigh, on average?" asks for the overall mean. "What is an area like, on average?" asks for the mean of the means, and there Hill is worth as much as Centre. The mistake is to answer one with the other.

## What grouping cannot reach
With grouping and arithmetic, SQL answers things that pure relational algebra cannot, such as "which areas have more deliveries than the average". Even so, some questions stay out of reach. "From which stations can you get to Central, with any number of changes?" is one of them. Libkin gathered the results on this limit: under natural assumptions, no added summary function and no added arithmetic solves reachability questions like this one. And, relaxing the assumptions a little, proving the limit becomes as hard as old open questions in computational complexity [@libkin2001, p. 1]. That is why SQL was given the recursive query, which is not the subject of this lesson.

## The group that does not exist
If nobody delivered anything in the Harbour area, it is not in the result. A chart made from it makes the area disappear, instead of showing zero. The repair is to start from the complete list of areas and join the deliveries to it.

```sql rodar
CREATE TABLE areas (name VARCHAR);
INSERT INTO areas VALUES ('Lake'), ('Harbour');
CREATE TABLE donations (area VARCHAR, kg INTEGER);
INSERT INTO donations VALUES ('Lake', 8), ('Lake', 4);

SELECT a.name, count(d.area) AS deliveries,
       count(*) AS mistake, coalesce(sum(d.kg), 0) AS kg
FROM areas a LEFT JOIN donations d ON d.area = a.name
GROUP BY a.name ORDER BY a.name;
```

The `mistake` column shows the final precaution: the join creates an empty row for Harbour, and `count(*)` counts it as a delivery. Count a column of the deliveries table. Here `coalesce` is honest, because an absence of deliveries really does mean zero kilos delivered. The same goes for days without sales in a series by date: start from a calendar.

# quebre
## The right summary of the wrong table
The message about `donor` is the good kind of error: it stops the query. The worst comes earlier. If a join duplicated the deliveries, `GROUP BY` adds up the copies without knowing. That defect has a lesson of its own, [aula:joindup]. The defence from here is the check on the accounts: compare the overall sum with that of the original table.

Another common mistake is adding what does not add. Monday's stock balance plus Tuesday's is nothing. Simon and colleagues give the example of population: you can add cities within the same year, and you cannot add years of the same city. Rates, such as unemployment, do not add up in any direction. They call this mismatch between the measure and the grouping column a problem of **summarisability**, and propose that tools detect it with properties declared per column [@simon2021, p. 1 to 3]. Until yours does, write next to each measure in which directions it can be added. The lesson [aula:fato] classifies measures by this criterion.

## Three departments count "active members" and all three are right
A summary can be correct, over the correct table, and still start a quarrel. What sets it off is the word that names the column. The chain of gyms, the people and the numbers in this scene are fictional.

Leandro, who runs the chain, asked in a meeting: "how many active members do we have?". Quitéria, from marketing, said 9,400. Abel, from finance, 7,100. Noêmia, who organises the classes, 5,200. There was a silence, and then each explained why the others' number was wrong.

The extract below has eight members and the same shape. Bento trains at two branches.

```sql rodar
CREATE TABLE members (name VARCHAR, paid_this_month BOOLEAN);
INSERT INTO members VALUES ('Alba', true), ('Bento', true),
  ('Cira', true), ('Dario', true), ('Elza', true),
  ('Fabio', false), ('Gal', false), ('Hugo', false);
CREATE TABLE visits (name VARCHAR, branch VARCHAR);
INSERT INTO visits VALUES ('Alba', 'North'), ('Alba', 'North'),
  ('Bento', 'North'), ('Bento', 'South'), ('Fabio', 'South');

SELECT count(*) AS enrolled,
       count(*) FILTER (WHERE paid_this_month) AS paying,
       (SELECT count(DISTINCT name) FROM visits) AS attending
FROM members;

SELECT branch, count(DISTINCT name) AS attending
FROM visits GROUP BY branch ORDER BY branch;
```

They are 8, 5 and 3. And a fourth number is waiting its turn: add up the branches and attending becomes 4, because Bento counts in each one.

Notice that the groups do not even fit inside one another. Fabio trains and has not paid. Dario pays and does not turn up. No query decides which of them is "active", because the answer depends on what will be done with it. Quitéria needs to know whom to write to. Abel, how much comes in. Noêmia, how many treadmills and how many instructors at seven in the evening: on 9,400 she would hire people for empty rooms.

There is also what was left unsaid. Quitéria's annual target is "9,500 active". Abel has already presented 7,100 to the bank that lent money for the new branch. Changing the definition touches one person's bonus and another's word. That does not contaminate the discussion. It is part of it, and needs to be on the table.

### The word came off the dashboard
Benedita, who maintains the dashboard, brought three paths.

| Path | In favour | What is lost |
|---|---|---|
| Choose one of the three and call it "active" | a single number, handy to repeat | two departments start working out their own on the side, telling nobody |
| Leave all three, each in its own report | nobody quarrels | Leandro hears three answers again in March |
| Three columns with three names, and "active" ceases to exist | each number says what it counts | the historical series breaks, and Quitéria's target has to be rewritten |

The third won: **enrolled**, **paying**, **attending**. Under each name, one sentence with the rule and the name of the person who answers for it. Leandro chose which of the three opens the meeting. He chose attending, because people who disappear tend to cancel, and that is a bet of his, not a fact in the table.

The bill came to Quitéria, and Benedita did not pretend otherwise. The target was converted with the same yardstick applied to the previous year, with both versions side by side for three months. Even so, she began the quarter explaining why her number had "fallen" from 9,400 to 5,200 without a single member leaving. The dashboard carried that sentence at the top.

### To count is to decide who gets in
Aryn Martin and Michael Lynch studied counting in different places: chromosomes in the laboratory, people in a crowd, votes in an election. They show that counting looks elementary and becomes hard in the particular case, because before the number somebody judges **what counts as a case**, and that judgement can be disputed [@martin2009]. We read the abstract. In a query, `WHERE` and `DISTINCT` are where that judgement lives.

In companies it tends to stay hidden. Sean Kandel and colleagues interviewed 35 analysts, and 17 complained of reports that did not document their assumptions. There were some who made up their own definition when a concept came without one. One said that his boss looked at the charts without reading the fine print [@kandel2012, p. 2923]. The study is from 2012 and describes what people reported. It supports Benedita's choice on one point: the rule went into the name of the column, and not into the asterisk.

The opposite can also be defended. Three numbers are tiring, and a small chain may live well with one. Publishing a single definition, with an owner, is the subject of [aula:semantica]. The test is the use: if the three departments make different decisions, a single word will hide two of them.

::: exercicio One word, two owners
In a bookshop, the stockroom says there are 12,000 "available" books, and sales says 10,900. The stockroom counts what is in the building. Sales takes off what is reserved. The website needs to show one number. Write the proposal you would take to both departments, in up to eight lines.
:::
::: solucao
One version: "Both numbers are right and answer different questions. I propose two names: **in the building** (12,000, the stockroom's rule) and **for sale** (10,900, the sales rule, which is the first minus reservations). The website shows **for sale**, because that is what a person can buy. The stocktake uses **in the building**. The word 'available' leaves both screens on 1 March. The price: the old stockroom report changes its name, and its readers must be told first. The difference of 1,100 becomes a daily check: if it does not equal the reservations, someone investigates."

**Marking, from 0 to 5.** Gives each rule a name, without calling either wrong (1). Chooses the website's number by its use (1). Writes each rule in a sentence both departments would sign (1). Says what the change costs and to whom (1). Turns the difference into a check (1).
:::

**One step up.** A principal looks for other places where the word decides money: in the contract with the bank, "active" still had no definition. A director remembers that the question came from the director's chair. "How many active?" asked for a number. "How many might cancel this month?" would have asked for a decision, and would have reached the right column without a meeting.

## The total may say the opposite of every part
A cooperative compares on-time deliveries by bicycle and by motorbike. The numbers are made up.

::: experimento The motorbike wins in both zones and loses in the total
```sql rodar
CREATE TABLE deliveries (vehicle VARCHAR, zone VARCHAR,
  total INTEGER, on_time INTEGER);
INSERT INTO deliveries VALUES
  ('bicycle', 'centre', 100, 90), ('bicycle', 'hills', 20, 6),
  ('motorbike', 'centre', 20, 19),
  ('motorbike', 'hills', 100, 40);

SELECT zone, vehicle,
       round(100 * sum(on_time) / sum(total)) AS pct
FROM deliveries GROUP BY zone, vehicle ORDER BY zone, vehicle;

SELECT vehicle, round(100 * sum(on_time) / sum(total)) AS pct
FROM deliveries GROUP BY vehicle ORDER BY vehicle;
```
:::

This is **Simpson's paradox**. Nothing is wrong with the arithmetic. The motorbike makes almost all the deliveries in the hills, which are hard, and the total mixes performance with place.

```svg alt="Bars of on-time deliveries. In the centre, bicycle 90 and motorbike 95; in the hills, 30 and 40; in total, bicycle 80 and motorbike 49" legenda="To the left of the dashed line, the motorbike wins in both zones. To the right, in the total, it loses: most of its deliveries are in the hills."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M48 230.0H390" stroke="#33445a" stroke-width="1.5"/><text x="42" y="235.0" fill="#a9b7c6" font-size="15" text-anchor="end">0</text><path d="M48 140.0H390" stroke="#33445a" stroke-width="1.5"/><text x="42" y="145.0" fill="#a9b7c6" font-size="15" text-anchor="end">50</text><path d="M48 50.0H390" stroke="#33445a" stroke-width="1.5"/><text x="42" y="55.0" fill="#a9b7c6" font-size="15" text-anchor="end">100</text><rect x="66" y="68.0" width="36" height="162" rx="4" fill="#6aaeff"/><text x="84" y="61.0" fill="#6aaeff" font-size="16" text-anchor="middle">90</text><rect x="108" y="59.0" width="36" height="171" rx="4" fill="#facc15"/><text x="126" y="52.0" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">95</text><text x="105" y="252" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">centre</text><rect x="178" y="176.0" width="36" height="54" rx="4" fill="#6aaeff"/><text x="196" y="169.0" fill="#6aaeff" font-size="16" text-anchor="middle">30</text><rect x="220" y="158.0" width="36" height="72" rx="4" fill="#facc15"/><text x="238" y="151.0" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">40</text><text x="217" y="252" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">hills</text><rect x="290" y="86.0" width="36" height="144" rx="4" fill="#6aaeff"/><text x="308" y="79.0" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">80</text><rect x="332" y="141.8" width="36" height="88" rx="4" fill="#facc15"/><text x="350" y="134.8" fill="#facc15" font-size="16" text-anchor="middle">49</text><text x="329" y="252" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">total</text><path d="M280 40V256" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 5"/><rect x="96" y="268" width="14" height="14" rx="3" fill="#6aaeff"/><text x="116" y="281" fill="#6aaeff" font-size="15" text-anchor="start">bicycle</text><rect x="226" y="268" width="14" height="14" rx="3" fill="#facc15"/><text x="246" y="281" fill="#facc15" font-size="15" text-anchor="start">motorbike</text><text x="20" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">% on time</text></svg>
```

::: teorema The difference between two totals has two parts
Let there be two groups, 0 and 1. In zone $z$, group $t$ has rate $r_t(z)$ and the share $w_t(z)$ of its deliveries, with $\sum_z w_t(z) = 1$. The difference between the totals is

$$ \sum_z w_0(z)\,[r_1(z) - r_0(z)] \;+\; \sum_z [w_1(z) - w_0(z)]\,r_1(z) $$

The first part is performance, zone by zone. The second is composition.
:::
::: demonstracao
Open both sums: $\sum w_0 r_1 - \sum w_0 r_0 + \sum w_1 r_1 - \sum w_0 r_1$. The first and the last term cancel out. What is left is $\sum w_1 r_1 - \sum w_0 r_0$, which is the difference between the totals.
:::

With the bicycle as group 0 and the motorbike as group 1, performance gives $+5.8$ points in favour of the motorbike, and composition gives $-36.7$. The sum is $-30.8$, the bicycle's advantage in the total. The paradox is the second part beating the first.

To compare the vehicles as if they did the same work, give both the **same weights**. Here, those of the whole operation: half of the deliveries in each zone.

```sql rodar
CREATE TABLE deliveries (vehicle VARCHAR, zone VARCHAR,
  total INTEGER, on_time INTEGER);
INSERT INTO deliveries VALUES
  ('bicycle', 'centre', 100, 90), ('bicycle', 'hills', 20, 6),
  ('motorbike', 'centre', 20, 19),
  ('motorbike', 'hills', 100, 40);

WITH weight AS (SELECT zone, sum(total) AS w
                FROM deliveries GROUP BY zone),
     rate AS (SELECT vehicle, zone, sum(on_time) / sum(total) AS r
              FROM deliveries GROUP BY vehicle, zone)
SELECT vehicle,
       round(100 * sum(r * w) / sum(w), 1) AS pct_same_weight
FROM rate JOIN weight USING (zone)
GROUP BY vehicle ORDER BY vehicle;
```

Now the motorbike shows 67.5% and the bicycle, 60%. The number depends on the weights chosen: say which they were. And, if a vehicle never went to one of the zones, its rate there is missing, and no weighting invents it.

Salimi, Gehrke and Suciu show the phenomenon in real flight data: at four airports, the airline with fewer delays in the total had **more** delays at each of them. Their tool looks for columns that explain the difference and rewrites the query to compare like with like [@salimi2018, p. 2 to 4]. The classic case is that of admissions at Berkeley, in 1973. The total showed men being admitted more often. The same tool finds the explanation, that women applied more to departments with lower acceptance rates, and an association in the opposite direction after separating. The authors warn that data are missing, such as each person's qualifications, to conclude anything about the cause [@salimi2018, p. 30].

::: debate So should we always separate by more columns?
No, and here the query alone does not decide. Separating by zone is right if the zone came **before** the choice of vehicle: the hills are hard for anyone. It would be wrong if the column were an **effect** of the choice. If the motorbike damages packaging, separating by "damaged packaging" would hide part of what it causes.

Salimi and colleagues put this in terms of cause: a grouping measures association, and whoever decides wants the effect [@salimi2018, p. 3]. Yang and colleagues attack another side: in data with many columns there are too many paradoxes, and in some real data sets between 20% and 48% are repeats of one another [@yang2025, p. 2]. Looking for every reversal without a hypothesis produces a list, and not an answer. The choice of columns depends on knowing the process, and that is not in the table.
:::

## What holds for groups may not hold for people
Suppose the areas with more elderly people donate more. That does not say that elderly people donate more: it may be their neighbours. Drawing conclusions about people from group means is called the **ecological fallacy**. The classic warning is Robinson's, in 1950. Commenting on the reprint of that paper, Wakefield is direct: aggregated data estimate individual associations only in very rare situations, and on their own they do not even let you know whether there is bias. The way out is to add some individual data [@wakefield2009].

For anyone who designs data, this is an argument for keeping the fine grain. The summary cannot be undone.

## The extremes of the ranking belong to the small groups
Sort schools, shops or areas by a mean and look at the top. There are often small groups there. Look at the bottom of the list: there too.

::: experimento Everyone equal, and there are still champions
There are 2,000 simulated groups. In all of them, the true chance is 50%. Only the size changes: 5, 50 or 500 people.
```python rodar
import random
from collections import Counter


def ranking(how_many=2_000, seed=5):
    r = random.Random(seed)
    groups = []
    for _ in range(how_many):
        n = r.choice([5, 50, 500])
        yes = sum(r.random() < 0.5 for _ in range(n))
        groups.append((yes / n, n))
    groups.sort()
    return groups


g = ranking()
print("all     ", sorted(Counter(n for _, n in g).items()))
print("worst 20", Counter(n for _, n in g[:20]))
print("best 20 ", Counter(n for _, n in g[-20:]))
```
:::

The first twenty and the last twenty are all groups of 5. The cause is the arithmetic of variation: the mean of $n$ independent values, with deviation $\sigma$, varies with deviation $\sigma/\sqrt{n}$. Groups a hundred times smaller swing ten times more. Show the size next to the mean, always. And do not replace this with a silent `HAVING count(*) >= 30`: say how many groups were left out.

## Small groups also reveal people
"Mean salary by department and post" looks anonymous until a department has one person. Hiding the small groups helps and does not solve it, because two totals can be subtracted.

```sql rodar
CREATE TABLE payroll
  (person VARCHAR, department VARCHAR, salary INTEGER);
INSERT INTO payroll VALUES
  ('Ana', 'shop', 3000), ('Bia', 'shop', 3200),
  ('Caio', 'shop', 2900), ('Davi', 'shop', 3100),
  ('Eva', 'till', 5200);

SELECT department, count(*) AS n, sum(salary) AS total
FROM payroll GROUP BY department HAVING count(*) >= 3;

SELECT count(*) AS n, sum(salary) AS total FROM payroll;
```

The `till` department was hidden. The overall total, published alongside, gives it away: $17{,}400 - 12{,}200 = 5{,}200$, Eva's salary.

At scale, the attack is real. The United States census simulated the reconstruction of its 2010 records from the tables already published and obtained, in more than 65% of census blocks, a perfect copy of the data that generated the tables [@abowd2023, p. 8]. The authors work at the bureau itself and defend the change of method that followed. Protecting tables properly requires thinking about the **set** of what is published, and not about each query. The lesson [aula:lgpd] deals with what Brazilian law requires.

# agora
## Exercises from the basics to qualifying level
::: exercicio Check the accounts
A table has 1,200 sales in 8 shops. The `shop` column is null in 15 of them. (a) How many rows does `GROUP BY shop` return? (b) What is the sum of the `count(*)`? (c) And the sum of the `count(shop)`?
:::
::: solucao
(a) 9: the eight shops and the group of nulls. (b) 1,200, because the groups divide the table. (c) 1,185: in the group of nulls, `count(shop)` gives zero.
:::

::: exercicio Which summaries to store
You will store one summary per day and, later, calculate values per month. Say what to store for: total, mean, largest value, standard deviation, median, different customers.
:::
::: solucao
Total: the sum. Mean: sum and count. Largest: the day's maximum. Standard deviation: count, sum and sum of the squares, because the variance is the mean of the squares minus the square of the mean. It is algebraic, with three numbers. Median: no fixed quantity will do; store the values, a histogram, or accept an approximation. Different customers: the list of the day's customers, or a record such as HyperLogLog's, which is combined by the maximum.
:::

::: exercicio Mend a mean of means
Three classes have 10, 20 and 70 people, with mean marks 9, 8 and 6. Calculate the mean of the means and the overall mean, and check the theorem with the covariance.
:::
::: solucao
Mean of the means: $23/3 \approx 7.667$. Overall mean: $(90 + 160 + 420)/100 = 6.7$. Mean size: $100/3$. Mean of the products: $670/3$. Covariance: $670/3 - (100/3)(23/3) = (2010 - 2300)/9 \approx -32.22$. Divided by the mean size: $-32.22/33.33 \approx -0.967$. And $7.667 - 0.967 = 6.7$. The negative covariance says that larger classes have lower marks.
:::

::: exercicio Subtotals in a single query
Using the lesson's donations, show the weight per area and the overall total in the same result, and keep the total row from being confused with a null area.
:::
::: solucao
`GROUPING SETS` calculates several groupings at once. The total row brings a null in the area column, which is confused with a missing area. The function `grouping` tells the two apart. Gray and colleagues already foresaw the confusion and proposed this function [@gray1997, p. 11 of the open version].
```sql rodar
CREATE TABLE donations (area VARCHAR, kg INTEGER);
INSERT INTO donations
VALUES ('Centre', 15), ('Lake', 12), (NULL, 3);

SELECT CASE WHEN grouping(area) = 1 THEN 'TOTAL'
            ELSE coalesce(area, '(no area)') END AS line,
       sum(kg) AS kg
FROM donations
GROUP BY GROUPING SETS ((area), ())
ORDER BY grouping(area), line;
```
:::

::: exercicio Separate performance from composition
Shop A sold to 60% of its 100 morning visitors and to 20% of its 300 evening ones. Shop B, to 50% of its 300 morning visitors and to 10% of its 100 evening ones. Calculate the totals and the two parts, with B as group 0 and A as group 1.
:::
::: solucao
A: $(60 + 60)/400 = 30\%$. B: $(150 + 10)/400 = 40\%$. Difference: $-10$ points. B's weights: 0.75 and 0.25. Performance: $0.75 \cdot 0.10 + 0.25 \cdot 0.10 = +10$ points. Composition: $(0.25 - 0.75) \cdot 0.60 + (0.75 - 0.25) \cdot 0.20 = -0.30 + 0.10 = -20$ points. Sum: $-10$. Shop A converts better in both shifts and receives more people in the hard shift.
:::

::: exercicio Qualifying level: the median does not fit in a few numbers
Prove that `median` is holistic. Precisely: there is no program without randomness that summarises each piece in a message of at most $b$ bits, with $b$ fixed, and then calculates the exact median of the union of two pieces from the two messages alone. Hint: use pieces of odd size $2k+1$ with different integer values, and choose the second piece to "point" at a position in the first.
:::
::: solucao
Fix $k$ and consider the subsets $S$ of $\{1, \dots, N\}$ with $2k+1$ elements. Suppose two of them, $S \ne T$, produce the same message. Sort both. There is a position $j$ at which the elements differ: $s_j \ne t_j$.

Build the second piece $Q$ so that the median of the union with $S$ is $s_j$. Put in $Q$ copies of a value smaller than all, 0, and of a value larger than all, $N+1$. The union with $a$ zeros and $c$ values $N+1$ has $2k+1+a+c$ elements, and the element at position $a + j$ is $s_j$. It is the central position when $a + j = (2k + 2 + a + c)/2$, that is, $c = a + 2j - 2k - 2$. Choose $a = 2k+2$, and then $c = 2j \ge 0$. The total, $2k+1+a+c$, is odd, as it must be.

With the same $Q$, the median of the union with $T$ is $t_j$. The messages of $S$ and $T$ are equal, and that of $Q$ is the same. The program gives the same answer in both cases, but $s_j \ne t_j$. Contradiction. So different subsets need different messages, and the number of messages is at least $\binom{N}{2k+1}$. With $N$ large, this exceeds $2^b$ for any fixed $b$.
:::

## A research plan that fits in a month
**Question.** In the public dashboards of a government or an organisation, how often does the conclusion of the total reverse when separated by a reasonable column?

1. Choose twenty published comparisons between two groups, with open data.
2. **Before** looking at the data, write down for each the columns that come before the comparison and make sense as controls. Record the list with a date.
3. Calculate the two parts of the theorem for each column.
4. Count reversals and also large changes without a reversal. Report every comparison, including those with no change.

**Threats to validity.** Twenty dashboards chosen by you do not represent the rest. Testing many columns finds reversals by chance; the prior list reduces this. Small groups swing: publish the sizes.

# lembrar
## What is proved, what was measured and what is a choice
| Statement | Kind | Where it stops holding |
|---|---|---|
| The groups' `count(*)` add up to the total number of rows | proved | with `HAVING`, or with subtotals in the same result |
| Exact distinct counts require proportional memory | proved in this lesson | if you accept randomness and approximation together |
| The mean of the means is off by $\operatorname{Cov}(n,m)/\bar{n}$ | proved in this lesson | never; it is zero when size and mean are unrelated |
| A condition on the key can go to `WHERE` | proved in this lesson | a condition on a summary |
| A shared table matches a partitioned one | measured with synthetic data | many keys with some heavily repeated |
| Published tables allow records to be reconstructed | measured by the United States census | small, isolated publications, to a different degree |
| Show the size of the group next to the mean | recommendation | no case that we know of |

## Two discussions that continue
::: debate Exact or approximate?
A dashboard with "1,204,331 visitors" inspires confidence. With HyperLogLog, the number would have a typical error of around 2% and could be combined by day, week or region. Heule, Nunkesser and Hall report that, at Google, some of the distinct-count queries did not even finish for lack of memory, and that the approximate versions were implemented in one of the systems with improvements for small counts [@heule2013, p. 1 and 9].

This lesson's criterion: if someone is going to **pay** or **be charged** by the number, exact. If it will **decide on a trend**, approximate and with the error written alongside. The worst is the approximate one that presents itself as exact.
:::

::: debate Who should prevent the wrong sum?
Simon and colleagues want the tool to know that rates do not add up [@simon2021]. That requires someone to declare the properties of each column. Another answer is to take the calculation out of the hands of whoever queries and to publish ready-made measures, with a name and a formula, as in [aula:camadasemantica]. The first protects free queries and costs annotation. The second costs governance and protects only what was foreseen. This lesson's reading is that both depend on the same work: writing down what the measure means.
:::

## Open problems and how to attack them
::: aberto Warning of the paradox at query time
Simon and colleagues leave causal interpretation out of their method, and mention Simpson's paradox among the prospects for future work [@simon2021, p. 57]. Salimi and colleagues do treat it, with independence tests that require assumptions [@salimi2018, p. 4].

**Question:** does a warning that "the conclusion changes when separated by zone" improve decisions or only confuse? **Method:** the same analysis with and without the warning, for people in the field randomly assigned to two groups. **Measure:** the right decision, in cases with an answer known by construction. **Threat:** too many warnings are ignored, and the laboratory does not show that fatigue. **What would change the conclusion:** if people separated by any column suggested, including those that are an effect.
:::

::: aberto Choosing the algorithm without knowing how many groups there are
The number of groups decides between hashing, sorting, a shared table or a partitioned one, and the estimate often fails. Do and colleagues answer with a single algorithm [@do2020]; Xue and Marcus, with recommendations for each situation [@xue2025, p. 9].

**A viable method:** with a set of real queries or of a public benchmark, record the estimated and the true number of groups, and calculate how much would be lost with each fixed choice. **Threat:** times depend on the machine; count rows moved too. **What would change the conclusion:** if one fixed choice lost little in almost everything, adapting would not be worth the effort.
:::

::: aberto Asking in plain language and getting the right grouping
Translating "mean per area" into SQL requires finding the summary, the key and the group filter. Novello built, at PUC-Rio in Brazil, a module to add aggregations to systems that did not handle them, and lists difficulties such as ambiguity, time scales and summaries within summaries [@novello2021, p. 6]. Pourreza and Rafiei found that the reference queries themselves often go wrong in `GROUP BY` [@pourreza2023, p. 8 of the PDF].

**Question:** should the system return, together with the number, the sentence "each row is an area"? **Method:** measure whether the sentence helps people notice wrong answers. **Threat:** if the system itself gets the sentence wrong, it gives false confidence. **What would change the conclusion:** if people did not read the sentence.
:::

## Where to take this
The question "what is a row?" becomes a method in [aula:grao]. [aula:join] and [aula:joindup] show how a join changes the count before you group. When you need the total without losing the rows, go to [aula:janela]. And to publish a number with an owner and a formula, [aula:semantica].
