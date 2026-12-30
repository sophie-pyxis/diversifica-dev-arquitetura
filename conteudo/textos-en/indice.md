# ideia
## An index is a sorted copy that trades writing for reading
The lesson showed the plan changing from `SCAN` to `SEARCH`. It remains to say what the index is, how much it saves and when the database is right to ignore it.

::: definicao Secondary index
Given a table and a list of columns $c_1, \dots, c_m$, a sorted index is an auxiliary structure with one entry per row. Each entry holds the values of those columns and the address of the row. The entries are kept in the order of the values: first by $c_1$, then by $c_2$, and so on. The database keeps it in step with the table on every write.
:::

Three parts of the definition deserve attention.

**It is redundant.** Everything in the index is also in the table. Deleting an ordinary index loses no data, only time. The exception is an index that enforces a rule, such as one for unique values: without it, the rule is gone.

**It is sorted, and the order is the service.** Finding a value, walking through a range and returning rows already in order are the same benefit seen from three sides.

**It is maintained.** Each insertion, deletion or change to the indexed columns alters the table *and* the index. Readers gain and writers pay.

### Access path: the term that organises the subject
The 1979 paper by Selinger and colleagues uses **access path** for each way of reaching the rows of a table: a scan of every page or a read through one of the indexes. The System R optimiser predicts the cost of each path and keeps the smallest. The formula fits on one line [@selinger1979, p. 25]:

$$ \text{cost} = \text{pages read} + W \cdot \text{rows delivered} $$

The first term measures the disk. The second approximates the processor. $W$ sets the weight between the two. Today's optimisers have longer formulas of the same shape. Remember the unit: **pages**, not rows. Almost every surprise in this lesson comes from there.

A **page** is the block the database reads and writes in one go, usually a few thousand bytes, holding tens or hundreds of rows. Asking for one row costs one page.

## The B-tree was born for a slow disk and stayed
Bayer and McCreight proposed the B-tree while working at Boeing's laboratories, and the paper came out in 1972 [@comer1979, p. 123; @bayer1972]. Seven years later, Comer was already describing it as the de facto standard for organising files [@comer1979, p. 121]. Nobody knows for certain what the "B" means: the authors never explained it, and Comer lists guesses such as balanced, broad and Boeing [@comer1979, p. 123].

The idea is a search tree with many children per node, in which each node fills one page. Reading a node costs one trip to disk and discards almost everything else at once. In a tree of order $d$, every node except the root has from $d$ to $2d$ keys, so it is at least half full; and all the leaves are at the same depth [@comer1979, p. 124].

The variant databases use is the **B+ tree**: all the keys are in the leaves, and the floors above are a map for reaching them. The leaves are linked in sequence, which makes it cheap to read a range [@comer1979, p. 129]. When someone says "index" and nothing else, this is almost always what they mean. Graefe's survey, from 2011, gathers the many techniques added over forty years, from transactions to maintenance operations [@graefe2011].

## Different authors, different definitions
What is an index, after all? The answer has changed, and each version lights up one side.

| Who | The index is | What that view allows |
|---|---|---|
| Selinger and colleagues, 1979 | an access path with a predicted cost | comparing it with the scan and choosing |
| Athanassoulis and colleagues, 2016 | a trade between reading, writing and taking up space | understanding why there is no best one |
| Kraska and colleagues, 2018 | a model that predicts the position of a key | replacing the tree with a learned function |
| Dittrich, Nix and Schön, 2020 | a combination of parts, not a single thing | generating structures automatically |

The third view starts from a remark that is short to state: in a sorted list, predicting the position of a key is the same as knowing the fraction of keys smaller than it, that is, the cumulative distribution of the data [@kraska2018, p. 5 of the open version]. The fourth is a provocation: the authors argue that "inventing an index" is a misleading concept, because almost all of them are assemblies of the same parts [@dittrich2020, p. 1 of the open version]. We come back to both at the end.

## Neighbours the index is confused with
| Neighbour | How it differs | Mistake it leads to |
|---|---|---|
| Primary key | is a rule; many databases create an index to enforce it | thinking that a foreign key also gets an index by itself |
| Partition | divides the table itself into pieces; creates no sorted copy | partitioning by a column with millions of values |
| Cache | keeps answers already calculated; the index keeps routes | expecting the index to speed up the second run and not the first |
| Columnar format | changes how the table is stored, to read few columns of many rows | indexing every column of a report that adds up the whole table |

The second and fourth rows are the subject of the lessons [aula:particao] and [aula:colunar]. What matters here is the border: an index serves whoever wants **few rows**.

# imagine
## The book gets the search right and hides the page count
The index of the book gets three things right: it is a copy, it is sorted and it only helps those who search by what it sorts. It also gets the maintenance cost right, if lightly.

It misleads on four points.

**In the book, each recipe is one page.** In the database, a page holds a hundred rows. If the fifty "dessert" recipes are scattered, following the index forces you to open almost fifty pages. If the book is already divided into chapters, the fifty sit together in a dozen. The index is the same; the price is not.

**In the book, leafing through is as slow as jumping.** On a computer, reading consecutive pages is usually much cheaper per page than jumping between them. That is why "read everything" can win even while reading more.

**The book's index has one floor.** With a billion recipes, the index itself would have millions of pages, and you would need an index of the index. That is what the tree does.

**The book does not change.** A new recipe in the database may land in the middle of a full leaf of the index, which then has to be divided. The writer's work is invisible in the metaphor.

# preveja
## Experienced people get the choice wrong too
Predicting whether an index will help is hard even for those who do it for a living, and there are measurements.

The Azure SQL team compared indexes that already existed in customers' databases, assumed to be human work, with those suggested by two automatic tools. The test removed five of the twenty most useful indexes in each database and let each competitor propose up to five. Averaged over the databases, the processor saving was about 82% with the fuller tool, 72% with the leaner one and 35% with the users' indexes [@das2019, p. 9-10].

Read the number with care. The "human" choice was inferred, not observed: the authors assume that the most used indexes were put there to improve performance. The five removed were drawn at random from the twenty, not chosen by someone allowed only five. And the measuring was done by those who offer the tool.

Machines get it wrong too. In the same service, about 11% of the automatic changes were undone because measurement afterwards showed a worse result. Part of that came from writes that became more expensive. Another part came from reads for which the optimiser estimated a plan to be better, and it was worse in practice [@das2019, p. 10]. If a service that tunes millions of databases is wrong one time in nine, nobody should create an index in production without measuring afterwards.

## Four intuitions that fail
**"The filter returns only 1% of the rows, so the index helps."** It depends on how many pages that 1% touches. The next part shows a case in which 1% of the rows forces you to read 63% of the pages.

**"The index exists, so it will be used."** The database may ignore it because the condition does not match the order, because the filter is not selective, because the table is small or because the statistics are old.

**"Two single indexes are worth one composite."** An index on `cuisine` and another on `minutes` can be combined, with extra work. An index on `(cuisine, minutes)` goes straight to the stretch. They are not equivalent.

**"The composite index serves any of its columns."** It serves well those who start from the left. The line-by-line part proves why.

## Before running it, read the condition as the database does
System R already separated the predicates that can be evaluated along with the read, of the form "column, comparison, value", from those that cannot. The authors called them search arguments [@selinger1979, p. 25]. The word *sargable* survives in the jargon. The useful question is: **is the column alone on one side of the comparison, and does the index start with it?**

::: experimento Nine conditions, nine plans
The table has one index on `(cuisine, minutes, dish)` and another on `(dish)`. Before running it, mark which of the nine queries will go through the whole table.
```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE r (id INTEGER, dish TEXT, cuisine TEXT, minutes INTEGER)")
db.execute("CREATE INDEX i ON r (cuisine, minutes, dish)")
db.execute("CREATE INDEX p ON r (dish)")


def plan(rest):
    lines = db.execute("EXPLAIN QUERY PLAN SELECT " + rest)
    return " + ".join(line[3] for line in lines)


for rest in (
    "id FROM r WHERE cuisine = 'x' AND minutes < 20",
    "id FROM r WHERE cuisine > 'x' AND minutes = 20",
    "dish FROM r WHERE cuisine = 'x' AND minutes < 20",
    "id FROM r WHERE cuisine = 'x' ORDER BY minutes",
    "id FROM r WHERE cuisine = 'x' ORDER BY dish",
    "id FROM r WHERE dish GLOB 'pu*'",
    "id FROM r WHERE dish GLOB '*ng'",
    "id FROM r WHERE dish || '' = 'pudding'",
    "id FROM r WHERE dish = 'pudding' OR cuisine = 'x'",
):
    print(rest)
    print("   ", plan(rest))
```
:::

Only two scan: the one that looks for the end of the word and the one that wraps the column in an expression. The others teach finer points:
- In the second, the plan shows only `cuisine>?`. The equality on `minutes` was left out of the search: it will be checked row by row.
- In the third, `COVERING INDEX` appears. Everything the query asks for is in the index, and the table is not visited.
- In the fourth there is no sort, because the index already delivers the minutes in order within the cuisine. In the fifth there is one, and it appears as `USE TEMP B-TREE`.
- `GLOB 'pu*'` becomes a range: from `pu` up to but not including `pv`. The start of the word is sorted; the end is not.
- The `OR` uses two indexes and brings the answers together.

The exact text changes between versions of SQLite, and the documentation warns that no program should depend on it [@sqliteplanos]. Read the idea, not the punctuation.
# rodar
## Three pages to find one row among a million
The gain in searching comes from very slow growth. Each floor of the tree multiplies the reach by the number of children.

::: experimento Tree height against reading everything
The program works out how many pages each path reads to find one row. The table holds 100 rows per page. The branch columns vary how many keys fit in a node. Before running it, estimate the last row.
```python rodar
def height(n, leaf, branch):
    levels, pages = 1, -(-n // leaf)
    while pages > 1:
        pages, levels = -(-pages // branch), levels + 1
    return levels


print("       rows     scan   binary branch 100 branch 400")
for n in (10**3, 10**6, 10**9):
    scan = -(-n // 100)
    binary = height(n, 1, 2)
    print(f"{n:11} {scan:8} {binary:8} {height(n, 100, 100):10} {height(n, 400, 400):10}")
```
:::

With a billion rows, the scan reads ten million pages, and the tree with 400 branches reads four. The binary tree needs 31, one key at a time: that is why the B-tree exists. Add one read to fetch the row from the table. In practice, the upper floors stay in memory, and the disk is only visited near the leaf.

Multiplying the table by a thousand adds one or two floors. That is why a good index ages well, and a scan does not.

## One per cent of the rows can require 63% of the pages
Now the other side. The index gives the list of addresses; the rows still have to be fetched. If they are scattered, almost every one is on a different page.

::: teorema Pages touched by scattered rows
If $k$ rows are drawn independently and uniformly among the $m$ pages of a table, the expected number of different pages they occupy is

$$ E[X] = m \left( 1 - \left( 1 - \frac{1}{m} \right)^{k} \right) \approx m \left( 1 - e^{-k/m} \right) $$
:::

::: demonstracao
For each page $j$, let $X_j = 1$ if it holds any of the $k$ rows, and 0 if not. The chance that one row does not fall on $j$ is $1 - 1/m$. By independence, the chance that none does is $(1 - 1/m)^k$, and so $E[X_j] = 1 - (1 - 1/m)^k$. The total is $X = \sum_j X_j$, and the expectation of a sum is the sum of the expectations, even if the $X_j$ depend on one another. The approximation uses $(1 - 1/m)^m \approx e^{-1}$ for large $m$. $\blacksquare$
:::

The formula is attributed to Cárdenas and was analysed by Yao in 1977 [@yao1977]. It assumes drawing with replacement. A real table does not repeat rows, and the exact value is slightly higher; the difference is small when each page holds many rows.

::: experimento Rows together, rows scattered and the formula
The table has 100 thousand rows on a thousand pages. The program picks $k$ neighbouring rows and $k$ drawn at random, with a fixed seed, and counts the pages. Predict the row for 1,000, which is 1% of the table.
```python rodar
from random import Random

ROWS, PAGES = 100_000, 1_000
draw = Random(7)


def pages(rows):
    return len({row // 100 for row in rows})


def formula(k):
    return PAGES * (1 - (1 - 1 / PAGES) ** k)


print("  rows together  scattered  formula")
for k in (10, 100, 500, 1_000, 5_000, 20_000):
    together = pages(range(40_000, 40_000 + k))
    scattered = pages(draw.sample(range(ROWS), k))
    print(f"{k:6} {together:8} {scattered:10} {formula(k):8.0f}")
```
:::

The same thousand rows cost 10 pages when they are neighbours and 630 when they are scattered. The filter is the same, the index is the same, the result is the same. What changes is the **correlation** between the order of the index and the physical order of the table.

```svg alt="Chart of the share of pages read against the percentage of rows requested, from 0 to 3%. The curve for scattered rows climbs fast: 63% of the pages with 1% of the rows and 95% with 3%. The one for rows together stays almost on the floor" legenda="With 100 rows per page, 1% of scattered rows already touches 63% of the pages. The line at the bottom shows the same rows when they are neighbours."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><g stroke="#2b3644" stroke-width="1.5"><path d="M60 115H374M60 30H374"/></g><path d="M60 22V200H374" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M60 200L85.8 162.4L111.7 133.2L163.3 92.6L215 67.9L266.7 53L318.3 43.9L370 38.5" fill="none" stroke="#fb8b8b" stroke-width="4" stroke-linejoin="round"/><path d="M60 200L370 195" stroke="#34d399" stroke-width="4"/><path d="M163.3 92.6V200" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><circle cx="163.3" cy="92.6" r="6" fill="#facc15"/><g font-size="15" fill="#a9b7c6"><text x="52" y="36" text-anchor="end">100%</text><text x="52" y="120" text-anchor="end">50%</text><text x="52" y="205" text-anchor="end">0</text><g text-anchor="middle"><text x="163" y="221">1%</text><text x="267" y="221">2%</text><text x="366" y="221">3%</text><text x="215" y="248">rows requested</text></g><text x="68" y="18">pages read</text></g><text x="176" y="112" fill="#facc15" font-size="16" font-weight="700">63%</text><text x="250" y="84" fill="#fb8b8b" font-size="16" font-weight="700">scattered</text><text x="290" y="184" fill="#34d399" font-size="16" font-weight="700">together</text></svg>
```

When the table is stored in the order of the index, Selinger and colleagues say the index is **clustered**. The System R cost model already had different formulas for the two cases: data pages for the clustered one, and up to one page per row for the other [@selinger1979, p. 25 and 27, table 2].

## The tipping point comes from the formula, not from a rule of thumb
Rules circulate such as "use an index if the filter returns less than 10% of the rows". The model shows why they cannot be right in general.

Let $\rho$ be the price of a stray page divided by that of a page read in sequence. Ignore the processor and the descent through the tree. The index pays off while $\rho \cdot m(1 - e^{-k/m}) < m$. Solving for $k$:

$$ \frac{k}{m} < -\ln\left(1 - \frac{1}{\rho}\right) $$

The left-hand side is the number of rows requested *per page of the table*. To turn it into a percentage, divide by the rows that fit on a page:

| $\rho$ | rows per page of the table | tipping point with 100 rows per page | tipping point with 10 rows per page |
|---|---|---|---|
| 4 | 0.29 | 0.29% | 2.9% |
| 2 | 0.69 | 0.69% | 6.9% |
| 1.1 | 2.40 | 2.4% | 24% |

PostgreSQL uses 4 as the default for this relative price. The documentation explains that the true cost of a random access is much higher on mechanical disks, and that the value is low because it assumes many of the pages are in memory. It recommends lowering it if the data fits in memory [@pgcustos]. So the same query has different right answers on different machines.

One variable is missing that hardly anyone considers: how many queries run at the same time. Kester, Athanassoulis and Idreos show that, in in-memory analytical systems, the choice also depends on concurrency, as well as on the filter and the machine, and that both paths remain useful [@kester2017].

The table is a model, with the rows scattered at random. In your table, correlation may shift the tipping point ten or a hundred times. That is why the database keeps statistics, and why the plan is the judge.

### Databases have a middle way
Between the index and the scan there is the read by **bitmap**. The database walks through the index, gathers the addresses, sorts them by physical position and only then reads the pages, each of them once. This is PostgreSQL's `Bitmap Heap Scan` [@pgexplain]. It does not reduce the number of pages in the formula, but it swaps random jumps for a read that moves forward. The price is losing the order of the index.

Another line of research tries not to have to choose. Smooth Scan starts as an index read and gradually turns into a scan as it finds more rows than expected, without depending on good statistics [@borovica2015]. The idea answers a real problem, that of a plan fixed too early because of a wrong estimate, which the lesson [aula:join] discusses in detail.

## Writing costs pages too, and batching changes the sum
An index on a random key, such as a randomly drawn identifier, receives each insertion in any leaf at all. How many pages are written per row inserted? It is the same theorem, seen from the other side.

::: experimento A batch dilutes the writing of the index
The index has 10 thousand leaves and receives 200 thousand insertions. The program counts how many different leaves are written per insertion, depending on the size of the batch gathered before writing.
```python rodar
from random import Random

LEAVES, INSERTIONS = 10_000, 200_000


def writes(batch):
    draw, total = Random(3), 0
    for _ in range(INSERTIONS // batch):
        total += len({draw.randrange(LEAVES) for _ in range(batch)})
    return total / INSERTIONS


for batch in (1, 100, 10_000, 200_000):
    print(f"batch of {batch:7}: {writes(batch):.2f} pages written per insertion")
```
:::

Up to a batch of 100, nothing is gained: the rows fall into different leaves. The gain appears when the batch is comparable in size to the number of leaves. With 200 thousand at once, each leaf receives twenty rows per write.

That observation underpins the **LSM tree** (*log-structured merge-tree*), by O'Neil and colleagues. Insertions gather in a tree in memory, and a continuous process merges them, in order, with the larger tree on disk. The paper points to two gains: reading several consecutive pages costs less per page, and several entries reach each leaf together [@oneil1996, p. 13 of the open version]. The cost shows up in reading, which now has to look in more than one place. The authors themselves recommend the structure for workloads with more insertions than searches [@oneil1996, p. 1 of the open version].

# linhas
## Why four pages are enough for a million keys
The height experiment assumed full pages. The B-tree's guarantee is stronger: it holds in the worst case.

::: teorema Maximum height of the B-tree
In a B-tree of order $d \ge 2$ with $n \ge 1$ keys and leaves at depth $h$ (root at depth 0), $h \le \log_d \frac{n+1}{2}$.
:::

::: demonstracao
Count the minimum number of keys. The root has at least one and, if it is not a leaf, two children. Every other internal node has at least $d + 1 > d$ children. So at depth $i \ge 1$ there are at least $2 d^{\,i-1}$ nodes, each with at least $d$ keys. Adding up,

$$ n \ge 1 + d \sum_{i=1}^{h} 2 d^{\,i-1} = 1 + 2d \, \frac{d^h - 1}{d - 1} \ge 1 + 2(d^h - 1) = 2 d^h - 1 $$

The last inequality uses $d/(d-1) \ge 1$. Solving for $h$ gives the result. $\blacksquare$
:::

The count follows Comer's, who gives the same example: order 50 and a million keys need at most 4 accesses [@comer1979, p. 127]. Check it: $\log_{50}(500{,}000.5) \approx 3.35$, so $h = 3$, and the path from root to leaf has 4 nodes.

Can we do better? Not if the method only compares keys.

::: teorema No search by comparison reads much less
Consider an algorithm that locates a key among $n$ sorted keys, reads pages with up to $B$ keys and only obtains information by comparing the key it seeks with those it has read. In the worst case, it reads at least $\log_{B+1}(n+1)$ pages.
:::

::: demonstracao
The key sought may be in any of the $n + 1$ intervals between neighbouring keys, counting the ends. Comparing with the $B$ keys on a page divides the intervals still possible into at most $B + 1$ groups. An adversary always answers so as to keep the largest group, which has at least $1/(B+1)$ of the candidates. After $t$ pages, at least $(n+1)/(B+1)^t$ candidates remain. The algorithm can only answer when one remains, and that requires $(B+1)^t \ge n + 1$. $\blacksquare$
:::

The two theorems meet: the B-tree spends, at most, a constant factor above the minimum. That explains why, in fifty years, it has been adjusted a great deal and replaced very little. To escape the bound you have to leave its assumptions: calculate the position instead of comparing, as the hash table and the learned index do, or accept approximate answers.

### Fill up, split, fill up again
When a full leaf receives one more key, it splits in two, and the middle key moves up to the parent. If the parent is full as well, the split carries on upwards. The tree only grows in height when the root splits [@comer1979, p. 126]. That is why all the leaves are on the same level.

::: experimento The order of arrival decides how much space is wasted
The program inserts 20 thousand keys into leaves with 100 places, splitting them down the middle when they fill up. Once in ascending order; once shuffled. Which of the two leaves the leaves fuller?
```python rodar
from bisect import bisect_right, insort
from random import Random


def occupancy(keys, room):
    leaves, starts, splits = [[]], [float("-inf")], 0
    for key in keys:
        f = bisect_right(starts, key) - 1
        insort(leaves[f], key)
        if len(leaves[f]) > room:
            middle = len(leaves[f]) // 2
            new = leaves[f][middle:]
            leaves[f] = leaves[f][:middle]
            leaves.insert(f + 1, new)
            starts.insert(f + 1, new[0])
            splits += 1
    full = len(keys) / (len(leaves) * room)
    return splits, round(100 * full)


ascending = list(range(20_000))
shuffled = ascending[:]
Random(1).shuffle(shuffled)
for name, keys in (("ascending", ascending), ("shuffled", shuffled)):
    splits, full = occupancy(keys, 100)
    print(f"{name}: {splits} splits, leaves {full}% full")
```
:::

Ascending order is the worst for this naive tree: each leaf splits and the left half never receives anything again. It stays half empty for ever. Databases usually treat this case separately, splitting unevenly when the insertion is at the right-hand end.

The lesson is not "use random keys". With ascending keys, the insertions all fall into the last leaf, which is in memory, and writing is cheap. With random keys, occupancy is better and each write visits a distant leaf. Space and writing pull in opposite directions, once again.

## The composite index only helps when the rows form a contiguous stretch
The "from left to right" rule is usually taught as a commandment. It is a theorem about dictionary order.

::: teorema Contiguous stretch
Take an index on $(c_1, \dots, c_m)$. If a filter fixes $c_1 = v_1, \dots, c_j = v_j$ and, optionally, limits $c_{j+1}$ to an interval, then the entries that satisfy it occupy consecutive positions in the index.
:::

::: demonstracao
Take two entries $x$ and $z$ that satisfy the filter and an entry $y$ between them: $x \le y \le z$ in dictionary order. As $x$ and $z$ have the same first $j$ values, so does $y$: at the first column where it differed, $y$ would be smaller than $x$ or greater than $z$. With the first $j$ equal, the comparison is then decided by column $j+1$, and so $x_{j+1} \le y_{j+1} \le z_{j+1}$. An interval that contains the ends contains the value in the middle. So $y$ satisfies the filter. $\blacksquare$
:::

The converse shows the limit. An interval on $c_1$ with an equality on $c_2$ does not form a stretch: between `(brazil, 20)` and `(china, 20)` lies `(brazil, 90)`, which does not qualify. The database reads the whole stretch of the interval and discards what does not match. The PostgreSQL documentation says the same in the form of a rule: equalities on the leading columns and inequalities on the first column without an equality limit the stretch that is read; the remaining conditions are checked inside the index, without necessarily shortening the stretch [@pgcolunas].

```svg alt="Twelve entries of an index by cuisine and minutes, in four cuisines with 10, 20 and 90 minutes. On the left, the filter cuisine equal to b and minutes up to 20 marks two neighbouring entries. On the right, the filter minutes equal to 20 marks four separate entries" legenda="The same index, two filters. On the left, the entries requested form a stretch, and the search stops at its end. On the right, they are scattered, and the order does not help."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="105" y="24" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">cuisine b, up to 20</text><text x="295" y="24" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">minutes = 20</text><g fill="#17202c" stroke="#3b4a5c" stroke-width="1.5"><rect x="45" y="36" width="120" height="250" rx="6"/><rect x="235" y="36" width="120" height="250" rx="6"/></g><g fill="#34d399" opacity=".38"><rect x="47" y="101" width="116" height="40" rx="4"/></g><g fill="#fb8b8b" opacity=".38"><rect x="237" y="59" width="116" height="20" rx="4"/><rect x="237" y="121" width="116" height="20" rx="4"/><rect x="237" y="183" width="116" height="20" rx="4"/><rect x="237" y="245" width="116" height="20" rx="4"/></g><g font-size="15" fill="#e6edf3" text-anchor="middle"><g><text x="105" y="54">a 10</text><text x="105" y="75">a 20</text><text x="105" y="95">a 90</text><text x="105" y="116">b 10</text><text x="105" y="137">b 20</text><text x="105" y="157">b 90</text><text x="105" y="178">c 10</text><text x="105" y="199">c 20</text><text x="105" y="219">c 90</text><text x="105" y="240">d 10</text><text x="105" y="261">d 20</text><text x="105" y="281">d 90</text></g><g><text x="295" y="54">a 10</text><text x="295" y="75">a 20</text><text x="295" y="95">a 90</text><text x="295" y="116">b 10</text><text x="295" y="137">b 20</text><text x="295" y="157">b 90</text><text x="295" y="178">c 10</text><text x="295" y="199">c 20</text><text x="295" y="219">c 90</text><text x="295" y="240">d 10</text><text x="295" y="261">d 20</text><text x="295" y="281">d 90</text></g></g></svg>
```

A checklist for the order of the columns follows: first those compared by equality, then the one with the interval or the ordering, and finally those that only need to be present to avoid visiting the table. It is a starting point, not a law. If two queries compete for the same index, how often each one runs carries weight.

### When the database skips the first column
The challenge in the lesson showed that the filter on minutes alone does a `SCAN`. The drawing suggests a way out: if there are few cuisines, you can run one search in each. This is the **skip scan**.

::: experimento Statistics unlock the skip
There are 8 thousand recipes in 4 cuisines. The program asks for the plan before and after `ANALYZE`, the command that measures the data. The query and the index are the same.
```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE r (id INTEGER, cuisine TEXT, minutes INTEGER)")


def rows(how_many):
    for n in range(how_many):
        yield n, "abcd"[n % 4], n * 7 % 1000


db.executemany("INSERT INTO r VALUES (?, ?, ?)", rows(8000))
db.execute("CREATE INDEX i ON r (cuisine, minutes)")
question = "EXPLAIN QUERY PLAN SELECT id FROM r WHERE minutes = 20"
print(db.execute(question).fetchone()[3])
db.execute("ANALYZE")
print(db.execute(question).fetchone()[3])
```
:::

`ANY(cuisine)` means one search per existing cuisine. Without measuring, SQLite assumes ten repeats per value of the first column; the skip only starts to pay off near 18, and so it is never used in a database that has not been analysed [@sqliteotimizador]. Recent PostgreSQL has the same optimisation, and the documentation gives the same criterion: few distinct values in the missing column [@pgcolunas].

Remember what happened here: **nobody touched the query or the index, and the plan changed.** A plan is a decision made with the information available. When it surprises you, ask first what the database knew.

## What the database assumes when it does not know
To compare paths, the optimiser has to estimate how many rows the filter returns. With statistics, it uses the number of distinct values. Without them, it uses constants. System R's became famous: 1/10 for an equality and 1/3 for an open comparison. Of the second, the authors write that the number has no special meaning, other than being less selective than the guess for equality and smaller than a half [@selinger1979, p. 26].

Today's databases keep histograms and lists of frequent values, and still get it wrong, especially with columns that depend on each other. The lesson [aula:join] shows how those errors multiply. For choosing an index, the consequence is direct: in `EXPLAIN ANALYZE`, compare the **estimated** and the **actual** rows of each node. If they differ by ten times or more, the problem may not be a missing index.

## Reading only the index, and why it does not always work
An index that contains every column of the query makes the visit to the table unnecessary. By the theorem on pages, that removes the most expensive part. The SQLite documentation estimates that the query may run up to twice as fast, because two searches become one [@sqliteotimizador]; with many scattered rows, the model here suggests larger gains.

PostgreSQL has a further condition. The index does not know whether a row is visible to your transaction. That information lives in the table, and an auxiliary map says which pages hold only rows visible to everyone. Where the map gives no guarantee, the table is visited all the same. That is why the index-only read pays off in tables that change little [@pgsoindice]. The next lesson, [aula:mvcc], explains where this question of visibility comes from.

The same text recommends caution when adding extra columns to the index: they fatten it, and a larger index has more pages to read and to maintain.

## Not every index is a tree
The B-tree serves equality, ranges and order. Other questions call for other structures. The table sums up PostgreSQL's types [@pgtipos].

| Type | Good for | Not for |
|---|---|---|
| B-tree | `=`, `<`, `BETWEEN`, sorting, the start of a text | the end or middle of a text |
| Hash | `=` only | ranges and sorting |
| GIN (inverted) | lists, the words of a text | sorting |
| GiST and SP-GiST | shapes, maps, nearest neighbour | depends on the class chosen |
| BRIN (block ranges) | columns that follow the physical order, such as arrival date | shuffled columns |

The last is the most curious, because it takes up almost no space: it stores the smallest and largest value of each group of pages. It does not say where the row is. It says where it is **not**.

::: experimento The block summary depends on physical order
There are 100 thousand values in 100 blocks. We look for the range from 42,000 to 42,999 and count the blocks that cannot be ruled out.
```python rodar
from random import Random


def ranges(values, per_block):
    blocks = [values[i : i + per_block] for i in range(0, len(values), per_block)]
    return [(min(b), max(b)) for b in blocks]


def to_read(summary, low, high):
    return sum(1 for smallest, largest in summary if largest >= low and smallest <= high)


in_order = list(range(100_000))


def delay(values):
    draw = Random(2)
    return [v + draw.randrange(500) for v in values]


mixed = in_order[:]
Random(5).shuffle(mixed)
for name, values in (
    ("in order", in_order),
    ("nearly in order", delay(in_order)),
    ("mixed", mixed),
):
    blocks = to_read(ranges(values, 1000), 42_000, 42_999)
    print(f"{name:15}: read {blocks} of 100 blocks")
```
:::

A hundred pairs of numbers do the work of a hundred thousand entries when the data arrived in order, and do nothing when it is mixed. The same idea reappears in analytical files, which store minimums and maximums per block. It is why sorting a file before writing it may be worth more than creating an index.

## An index that learns the position of the keys
If the keys are 1000, 1003, 1006 and so on, nobody needs a tree: the position is $(key - 1000)/3$. In 2018 Kraska and colleagues proposed taking this to real data: learn a function that predicts the position and correct the error with a short search [@kraska2018, p. 1-2 of the open version]. Ferragina and Vinciguerra gave the idea a form with a guarantee, using pieces of straight line with a chosen maximum error [@ferragina2019, p. 1 and 5 of the open version].

::: lema How many lines are needed, at most
Take $n$ sorted, distinct keys and an allowed error $\varepsilon \ge 1$, a whole number. There are at most $\lceil n / (2\varepsilon + 1) \rceil$ lines, each covering a run of consecutive keys, that predict every position with an error of at most $\varepsilon$.
:::

::: demonstracao
Divide the keys into runs of $2\varepsilon + 1$ consecutive ones; the last may be shorter. In each run, use the horizontal line at the middle position. The positions in the run are at most $\varepsilon$ away from it. $\blacksquare$
:::

The horizontal line is the worst possible solution, and it already serves as a ceiling. With a free slope, the number is usually much smaller.

::: experimento Lines in place of leaves
The program covers 20 thousand keys with lines, greedily: it stretches each one until the error passes the limit. The check at the end redoes every prediction. Compare with the 200 leaves of a tree with 100 keys per leaf.
```python rodar
from random import Random


def segments(keys, error):
    parts, i = [], 0
    while i < len(keys):
        x0, j = keys[i], i + 1
        low, high = 0.0, float("inf")
        while j < len(keys):
            dx, dy = keys[j] - x0, j - i
            b = max(low, (dy - error) / dx)
            a = min(high, (dy + error) / dx)
            if b > a:
                break
            low, high, j = b, a, j + 1
        middle = 0.0 if j == i + 1 else (low + high) / 2
        parts.append((x0, i, middle))
        i = j
    return parts


def worst_error(keys, parts):
    worst, s = 0, 0
    for position, key in enumerate(keys):
        while s + 1 < len(parts) and parts[s + 1][0] <= key:
            s += 1
        x0, start, slope = parts[s]
        predicted = start + slope * (key - x0)
        worst = max(worst, abs(predicted - position))
    return worst


def measure(name, keys):
    for error in (8, 64):
        parts = segments(keys, error)
        assert worst_error(keys, parts) <= error + 1e-6
        print(f"{name}, error up to {error}: {len(parts)} lines")


def squares(n):
    return [i * i for i in range(n)]


def drawn(n):
    return sorted(Random(4).sample(range(10**9), n))


measure("regular", range(1000, 61_000, 3))
measure("squares", squares(20_000))
measure("drawn", drawn(20_000))
```
:::

```svg alt="Chart with keys across and positions up. The points climb in irregular steps, a line passes among them, and a pale band around the line contains all the points. A mark shows the key sought and the small stretch of the band where it may be" legenda="The line predicts the position. The band is the guaranteed error. The search only needs to look at the yellow piece, not the whole list."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M50 20V215H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M60 182L374 34V72L60 220Z" fill="#6aaeff" opacity=".18"/><path d="M60 201L374 53" stroke="#6aaeff" stroke-width="3"/><g fill="#e6edf3"><circle cx="70" cy="204" r="4.5"/><circle cx="92" cy="192" r="4.5"/><circle cx="104" cy="180" r="4.5"/><circle cx="118" cy="168" r="4.5"/><circle cx="150" cy="156" r="4.5"/><circle cx="184" cy="144" r="4.5"/><circle cx="212" cy="132" r="4.5"/><circle cx="228" cy="120" r="4.5"/><circle cx="246" cy="108" r="4.5"/><circle cx="262" cy="96" r="4.5"/><circle cx="296" cy="84" r="4.5"/><circle cx="330" cy="72" r="4.5"/><circle cx="358" cy="60" r="4.5"/></g><path d="M246 215V131" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><path d="M246 94.3V132.3" stroke="#facc15" stroke-width="7" stroke-linecap="round"/><g font-size="15"><text x="246" y="234" fill="#facc15" text-anchor="middle">key sought</text><text x="60" y="28" fill="#a9b7c6">position</text><text x="380" y="252" fill="#a9b7c6" text-anchor="end">keys</text><text x="290" y="150" fill="#6aaeff" font-weight="700">line and error</text></g></svg>
```

The regular keys need a single line. The drawn ones, which look like the worst case, also compress a great deal, because a uniform draw is regular when seen from afar. What gets in the way is an abrupt change in density. The limits of this promise are left for the next part.

## The index that forms while the queries arrive
Creating an index requires knowing in advance what will be asked and having idle time to build it. **Database cracking** does without both: each query reorganises only the piece it touched, and the column becomes sorted where there is interest [@schuhknecht2013, p. 97].

::: experimento Each question makes the next one cheaper
The column has 100 thousand shuffled values. Each query asks for a range of 1% and separates the values at both ends of the range. The program counts how many values it visited. How much should the thousandth cost?
```python rodar
from random import Random


def crack(column, cuts, value):
    before = max((c for c in cuts if c <= value), default=None)
    after = min((c for c in cuts if c > value), default=None)
    if before == value:
        return 0
    i = cuts[before] if before is not None else 0
    j = cuts[after] if after is not None else len(column)
    piece = column[i:j]
    smaller = [x for x in piece if x < value]
    column[i:j] = smaller + [x for x in piece if x >= value]
    cuts[value] = i + len(smaller)
    return j - i


def query(column, cuts, low, high):
    visited = crack(column, cuts, low) + crack(column, cuts, high)
    return visited, column[cuts[low] : cuts[high]]


def run(n, queries):
    draw, cuts = Random(9), {}
    column = list(range(n))
    draw.shuffle(column)
    costs = []
    for _ in range(queries):
        low = draw.randrange(n - n // 100)
        high = low + n // 100
        visited, found = query(column, cuts, low, high)
        assert sorted(found) == list(range(low, high))
        costs.append(visited)
    return costs


costs = run(100_000, 1000)
for i in (1, 2, 10, 100, 1000):
    print(f"query {i:4}: {costs[i - 1]:6} values visited")
print("average of the last 100:", sum(costs[-100:]) // 100)
```
:::

The first query costs more than a scan; the thousandth, almost nothing. It is an index without `CREATE INDEX`.

An independent study repeated the main works in this line and confirmed the results, which is rare enough to deserve a note. It also found the limits. Random queries, like the ones here, are the best case; requests in sequence make the method reread large stretches. And sorting everything at once, with a good algorithm, pays off before a thousand queries [@schuhknecht2013, p. 107-108]. At the Federal University of Paraná, in Brazil, Nerone extended the idea to filters on several columns, where the number of possible indexes grows even more, and reports total time better than or comparable to that of the adaptive alternatives tested [@nerone2018].
# quebre
## Seven common faults, and the sign of each
The example in the lesson, a function on the column, is one case from a family. The sign is almost always in the plan.

| Fault | Sign | Way out |
|---|---|---|
| Function or arithmetic on the column | a scan, with the filter applied row by row | an index on the expression, or move the arithmetic to the other side |
| Different types in the comparison | a scan, sometimes on one database only | compare with the column's type |
| Text searched from the middle | a scan | an inverted index or full-text search |
| Wrong order of columns | the plan uses only the start of the condition | equalities first |
| Old statistics | estimated rows very far from the actual ones | measure again (`ANALYZE`) |
| Filter that is not selective | the database ignores the index, rightly | accept the scan or cover the query |
| Repeated index | none: reads are still fine | list and remove |

The last is the most treacherous, because nothing gets slow when reading. The bill comes with each write, in space and in the time of backups.

::: experimento Finding indexes that are surplus
By the theorem on the contiguous stretch, an index on `(customer)` does nothing that `(customer, day)` does not, unless it enforces a rule. The program asks the database itself which columns each index has.
```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE orders (id INTEGER, customer INTEGER, day TEXT,
                     status TEXT);
CREATE INDEX i1 ON orders (customer);
CREATE INDEX i2 ON orders (customer, day);
CREATE INDEX i3 ON orders (day);
CREATE UNIQUE INDEX i4 ON orders (id);
CREATE INDEX i5 ON orders (id, status);
""")


def indexes(table):
    found = {}
    for _, name, unique, *_ in db.execute(f"PRAGMA index_list({table})"):
        columns = db.execute(f"PRAGMA index_info({name})")
        found[name] = ([c[2] for c in columns], bool(unique))
    return found


found = indexes("orders")
for a, (short, unique) in sorted(found.items()):
    for b, (long, _) in sorted(found.items()):
        if a != b and long[: len(short)] == short:
            note = "but it is unique" if unique else "surplus"
            print(f"{a} {short} fits in {b} {long}: {note}")
```
:::

The SQLite documentation makes the same recommendation: a schema should not have two indexes in which one is a prefix of the other [@sqlitebusca]. There is an exception of size: if the long index is much wider, the short one may still be cheaper to walk through in full. Measure before removing.

The problem is common. In Azure SQL, in October 2018, the automatic service had about 250 thousand open recommendations to create indexes and 3.4 million to remove them [@das2019, p. 10]. The authors report many databases with duplicate indexes, with identical columns in the same order [@das2019, p. 8].

### Removing breaks things too
"Nobody uses it, so delete it" looks safe and is not. The same paper lists three traps. A monthly report may depend on the index and not show up in the week measured. A query may mention the index by name, and then it stops working. And among duplicates it does not always make no difference which one stays [@das2019, p. 8]. Before removing, cover a full business cycle, including the closing of the accounts, and keep the command that recreates the index.

## The index that helps the auditors and slows the barrier
Creating and removing indexes has one more difficulty, and it shows in no plan: those who gain from the read are hardly ever those who pay for the write. The toll road company, the people and the numbers in this scene are fictional.

Olga coordinates the audit. Three times a day her team looks for wrongly charged passages, and each search scans the table for 40 minutes. She asked for three indexes: by day, by plaza and by status. Ramiro looks after the barriers. At peak, 40 cars a second go through, and each passage must be written before the barrier lifts. Today that takes 180 milliseconds in the ordinary worst case. From 250 on, the car brakes, and the queue begins.

Benício administers the database. He measured on a copy, under peak load: with the three indexes, 290 milliseconds. Ramiro said no. Olga replied that the "no" costs three people two hours a day, and that the errors she finds are money returned to drivers. Both were right, and the meeting had turned into a tug of war over the word "index".

Benício changed the question. Instead of "yes or no?", he asked to see **the queries**. There were three, and two of them always named the plaza or the status.

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE passage (id INTEGER, plaza INTEGER, day TEXT,
                      status TEXT, amount INTEGER);
CREATE INDEX plaza_day ON passage (plaza, day);
CREATE INDEX disputed ON passage (day)
  WHERE status = 'disputed';
""")
for condition in (
    "plaza = 3 AND day = '2026-12-01'",
    "status = 'disputed' AND day = '2026-12-01'",
    "day = '2026-12-01'",
):
    rows = db.execute("EXPLAIN QUERY PLAN SELECT id, amount FROM passage WHERE " + condition)
    seeks = "SEARCH" in rows.fetchone()[3]
    print("seeks " if seeks else "scans ", condition)

for name, per_car in [("today", 2), ("three more", 5), ("one and a partial", 3 + 0.004)]:
    print(f"{name:<18}{40 * per_car:4.0f} leaves a second")
```

The second part is a rough sum: one leaf per index for each passage, with two indexes already there and 4 disputed in every thousand. The partial index weighs next to nothing, because almost no passage enters it. With that pair, the measurement on the copy was 215 milliseconds.

### The agreement has an end date
| Path | Who gains | Who pays |
|---|---|---|
| All three indexes | the auditors, in all three searches | the people queuing at the toll |
| None | the barriers | three people, two hours a day, and drivers charged wrongly |
| The composite and the partial | the auditors, in two of the three | the barriers, 35 milliseconds; and Olga, whose third search stays the same |
| A copy for the auditors alone | both departments | the budget, and someone to maintain the copy |

The third path won, with a sheet of one page. It says what each index is for, who asked for it, the limit of 250 milliseconds at which Benício removes it without a meeting, the command that recreates it and the review date: 60 days, so as to catch two month ends. Without the sheet, in a year nobody would know why that index exists, and it would join the ones "left over".

Olga lost the search by day across every plaza, which still takes 40 minutes. She moved it to five in the morning. Ramiro gave up part of the slack he was keeping for the holidays, and said so out loud. Benício kept an expensive promise: to look at the measurement every week. The copy was not refused. It comes back to the table if the review shows that both loads keep growing, the subject of [aula:oltp].

### Who does the work and who gets the benefit
In 1994, Jonathan Grudin listed eight reasons why software made for groups fails. The first on the list is this mismatch: the program asks for extra work from people who see no gain in it for themselves [@grudin1994, p. 97]. He was talking about diaries and meeting systems, and the step to indexes is ours. What carries over is the prediction: those who only pay will resist, and the resistance is neither backwardness nor ill will.

Two caveats. Ramiro's side has a hidden gain too: a wrong charge the auditors find early is one argument fewer at the booth. And measuring beforehand does not guarantee what comes after. In the Azure service you saw in "Predict", one in nine automatic changes was undone for making worse what it was meant to improve [@das2019, p. 10]. That is why the agreement has a limit and a date, and not only the signature of both departments.

::: exercicio The request lands on your desk
The marketing team at an online shop asks for an index on the orders table, for a list that runs once a week and takes 25 minutes. The payments team writes to that table all day. Write the reply to marketing in up to six sentences. You have not measured anything yet.
:::
::: solucao
One version: "Hi, Tomé. Before we create the index, send me the query and the time by which the list has to be ready. Every new index is written on every order, so the one who pays for it is the checkout. For something weekly, running it at 4 am may solve it, at no cost to anyone. If it doesn't, I'll measure the effect on payments on a copy and bring the number to both of you. I'll answer by Thursday."

**Marking, from 0 to 5.** Asks for the query instead of debating the index (1). Says who pays for the write (1). Offers a cheaper way out, linked to how often it is used (1). Promises to measure before deciding, without announcing the result (1). Brings the other team into the conversation and gives a date (1).
:::

**One step up.** A principal creates the missing rule: an index on a hot table goes in with an owner, a limit and a date, and the budget of 250 milliseconds is public, so that each department knows how much of the slack it is spending. A director notices that the auditors were only heard when they asked for something that threatened the barrier. If finding wrong charges matters, she pays for the copy, instead of leaving two managers to share out 70 milliseconds.

## The case in which the partial index vanishes from the plan
Many tables have a small, hot slice: open orders, pending tasks. A **partial index** stores only that slice and becomes tiny.

::: experimento The query has to prove that it fits the index
The index stores only the open orders. Predict the plan for the three filters.
```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE orders (id INTEGER, status TEXT, day TEXT)")
db.execute("CREATE INDEX open_ones ON orders (day) WHERE status = 'open'")
for condition in (
    "status = 'open' AND day = '2026-12-26'",
    "day = '2026-12-26'",
    "status = 'paid' AND day = '2026-12-26'",
):
    plan = db.execute("EXPLAIN QUERY PLAN SELECT id FROM orders WHERE " + condition)
    print(condition, "->", plan.fetchone()[3])
```
:::

In the second case the index cannot be used: the orders already paid would be missing. The database only chooses it when the query's filter *implies* the index's. Anyone who removes the condition `status = 'open'` because it seems superfluous brings down performance without getting the result wrong.

## You cannot optimise all three sides at once
Athanassoulis and colleagues proposed a way of thinking about indexes through three overheads: read, update and memory. The **RUM conjecture** says that an access method that bounds two of them imposes a floor on the third [@athanassoulis2016, p. 463].

```svg alt="Triangle with the corners read little, write little and take little space. Near read little are the B-tree and the hash table. Near write little is the LSM tree. Near take little space are the block summary and the table without an index" legenda="Each structure chooses a place in the triangle. Moving towards one corner takes you away from another. The positions are illustrative, and tuning moves each point."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M200 44L58 236H342Z" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5" stroke-linejoin="round"/><g font-size="16" font-weight="700" text-anchor="middle"><text x="200" y="30" fill="#6aaeff">read little</text><text x="70" y="262" fill="#f472b6">write little</text><text x="326" y="262" fill="#34d399">little space</text></g><g font-size="15" fill="#e6edf3"><circle cx="186" cy="110" r="6" fill="#6aaeff"/><text x="200" y="115">hash</text><circle cx="172" cy="142" r="6" fill="#6aaeff"/><text x="186" y="147">B-tree</text><circle cx="112" cy="196" r="6" fill="#f472b6"/><text x="126" y="201">LSM</text><circle cx="232" cy="184" r="6" fill="#34d399"/><text x="246" y="189">BRIN</text><circle cx="254" cy="218" r="6" fill="#34d399"/><text x="190" y="223" text-anchor="start">scan</text></g></svg>
```

The authors show what happens at each extreme with a minimal case, a list of integers. Reading at ideal cost requires an enormous, almost empty array. Writing at ideal cost requires only appending to the end, and then reading gets worse without limit. Taking the minimum space forces you to scan [@athanassoulis2016, p. 463].

Note the word *conjecture*. The extremes were argued with examples; the general statement was not proved in the paper. It is useful as a question to put to anyone selling a new structure: "and which of the three got worse?".

## Learned indexes: what the independent tests found
The 2018 paper reported, in work its own authors call exploratory, up to 70% more speed than B-trees tuned for cache memory, with an order of magnitude less memory [@kraska2018, p. 1 of the open version]. What was left after testing?

**In memory and with reads only, the advantage was confirmed.** Marcus and colleagues compared three learned indexes with well-tuned competitors on four real datasets: the learned ones offered the best combinations of speed and size. They also corrected an explanation. The original paper attributed the gain to fewer branch mispredictions; the tests pointed to cache misses as the factor that explains most [@marcus2020, p. 1-2 and 13 of the open version]. One of the authors, Kraska, also signed the 2018 proposal. That does not invalidate the test, which is open, but it should be said.

**With writes, a second generation emerged.** ALEX leaves empty spaces and adapts the nodes; its authors report up to 4.1 times the speed of the B+ tree in mixed workloads, without losing in any of those tested [@ding2019, p. 1 of the open version].

**On disk, the picture was reversed.** Lan, Bao, Culpepper and Borovica-Gajic took four updatable learned indexes to disk. Each won on some workload, but none was competitive with the B+ tree across them all, and the tree had steadier latency [@lan2023, p. 139:2 and 139:20].

**Against an adversary, there is a loss.** Bachfischer and colleagues inserted keys chosen to spoil the fit and measured a drop of up to 20% [@bachfischer2022, p. 1 of the open version]. The B-tree has a worst-case guarantee, which the theorem on height proves; the learned line depends on the data.

::: limite What these numbers do not say
"Faster in memory, sorted list, integer keys, reads only" is a narrow case. Operational databases have text, writes, disk and transactions. Anyone who reads "a learned index beats the B-tree" should ask under which of those conditions. The dissertation by Silva, at the Pontifical Catholic University of Rio Grande do Sul in Brazil, starts from this gap: it notes that most of them index integers and proposes handling composite keys [@silva2024].
:::

# agora
## Exercises from the basics to qualifying level
::: exercicio A stretch or not
The index is `(city, district, price)`. For each filter, say which part limits the stretch that is read: (a) `city = 'X' AND price < 100`; (b) `city = 'X' AND district = 'Y' AND price < 100`; (c) `district = 'Y'`; (d) `city > 'M' AND district = 'Y'`; (e) `city = 'X' ORDER BY district, price`.
:::
::: solucao
(a) Only `city`. The price is checked entry by entry, because `district` sits in the middle without a fixed value. (b) All three. This is the form in the theorem: two equalities and an interval. (c) None, unless the database skips by city, which pays off with few cities. (d) Only `city > 'M'`. (e) `city`, and the ordering comes free, because within the city the entries are already in order of district and price.
:::

::: exercicio Is it worth it?
A table has 2 million rows, 50 per page. The filter returns 0.5% of them, scattered at random. A stray page costs 4 times a page in sequence. Index or scan? And if the filter returns 1%?
:::
::: solucao
There are $m = 40{,}000$ pages. With $k = 10{,}000$ rows, $k/m = 0.25$, and the index touches $40{,}000(1 - e^{-0.25}) \approx 8{,}848$ pages, which cost 35,392 against 40,000. It wins narrowly. With $k = 20{,}000$, there are 15,739 pages, at a cost of 62,955: scanning is better. The tipping point is at 0.58%.
```python rodar
from math import exp, log


def pages(rows, per_page, fraction):
    m = rows / per_page
    return m, m * (1 - exp(-rows * fraction / m))


for fraction in (0.005, 0.01):
    m, read = pages(2_000_000, 50, fraction)
    print(f"{fraction:.1%}: {read:.0f} pages, cost {4 * read:.0f} against {m:.0f}")
print(f"tipping point: {-log(1 - 1 / 4) / 50:.2%}")
```
A difference of 13%, like the one in the first case, is within the model's error. In that zone, either plan will do, and the thing to fear is a bad estimate.
:::

::: exercicio A wide key charges in floors
An index page has 8,192 bytes, and each entry takes the key plus 8 bytes of address. Compare the height for a billion rows with an 8-byte key (an integer) and a 64-byte key (a text), with full pages. Where else does the wide key weigh?
:::
::: solucao
$8192/16 = 512$ entries fit in the first case and $\lfloor 8192/72 \rfloor = 113$ in the second. The heights are $\lceil \log_{512} 10^9 \rceil = \lceil 3.32 \rceil = 4$ and $\lceil \log_{113} 10^9 \rceil = \lceil 4.38 \rceil = 5$. One extra floor is a small nuisance. What weighs is the size: the leaves take up 4.5 times more, compete for memory and make each range read longer. Some databases shorten the keys on the upper floors, which only need to separate neighbours; Comer already described that technique [@comer1979, p. 130].
:::

::: exercicio Choosing indexes with limited space
There is room for 4 units. In case 1, a wide index takes 3 and saves 60; two others take 2 and save 45 each. In case 2, a mini one takes 1 and saves 25, and a big one takes 4 and saves 90. Show that neither "largest gain first" nor "largest gain per unit of space first" gets both right.
:::
::: solucao
```python rodar
from itertools import combinations


def value(choice, indexes):
    return sum(indexes[i][1] for i in choice)


def space(choice, indexes):
    return sum(indexes[i][0] for i in choice)


def greedy(indexes, limit, score):
    choice = []
    for i in sorted(indexes, key=score, reverse=True):
        if space(choice + [i], indexes) <= limit:
            choice.append(i)
    return choice


def best(indexes, limit):
    every = [
        c
        for n in range(len(indexes) + 1)
        for c in combinations(indexes, n)
        if space(c, indexes) <= limit
    ]
    return max(every, key=lambda c: value(c, indexes))


cases = {
    "case 1": {"wide": (3, 60), "a": (2, 45), "b": (2, 45)},
    "case 2": {"mini": (1, 25), "big": (4, 90)},
}
for name, ind in cases.items():
    by_gain = greedy(ind, 4, lambda i: ind[i][1])
    by_ratio = greedy(ind, 4, lambda i: ind[i][1] / ind[i][0])
    optimum = best(ind, 4)
    print(
        name,
        "gain:",
        value(by_gain, ind),
        "| ratio:",
        value(by_ratio, ind),
        "| best:",
        value(optimum, ind),
    )
```
The first criterion loses case 1, and the second, case 2. And the real problem is harder: here the gains add up, whereas the value of a real index depends on which others exist [@kossmann2020, p. 2382].
:::

::: exercicio Qualifying level: choosing indexes is NP-hard
Consider the problem: given a table, a set of filter queries, a number $k$ and a cost $C$, is there a set of up to $k$ indexes with which the total cost of the queries is at most $C$? Prove that it is NP-hard, even with composite indexes allowed.
:::
::: solucao
Reduction from set cover: given a universe $U$, sets $S_1, \dots, S_r$ and a number $k$, are there $k$ sets whose union is $U$? That is a classic NP-complete problem. Assume that every $u$ belongs to some $S_i$; otherwise the answer is "no" at once.

**Construction.** Create a table with columns $c_1, \dots, c_r$, all without repeated values. For each $u \in U$, create a query with equalities on all the columns $c_i$ such that $u \in S_i$, joined by `AND`. A query costs 1 if there is an index whose first column appears in it, since the value is unique and the search reaches one row. Otherwise it costs $N > 1$, the scan. Ask whether up to $k$ indexes bring the total cost to at most $C = |U|$.

**One direction.** If $S_{i_1}, \dots, S_{i_k}$ cover $U$, create indexes on $c_{i_1}, \dots, c_{i_k}$. Every query $u$ has a set that covers it, hence an index whose column appears in it, and costs 1. The total is $|U|$.

**The other.** If the total is at most $|U|$, every query costs 1, and each contains the first column of some index. Take the sets corresponding to the first columns: there are at most $k$, and each $u$ belongs to one of them. The later columns of a composite index do not help, because the theorem on the stretch only limits the search when the first column is fixed.

The construction is polynomial. $\blacksquare$

The model ignores writes and the skip scan. The latter does no harm: with unique values, skipping through each value costs as much as scanning. The result has been known since the 1980s, and recent literature cites it as the reason for using heuristics [@kossmann2020, p. 2385; @yadav2026, p. 1 of the open version].
:::

## A research plan that fits into four weeks
**Question.** In a real workload, how often is the plan the optimiser chooses more than twice as slow as the better plan between index and scan?

**Method.**
1. Week 1: restore an anonymised copy of a database on a test machine. Select 50 queries with plain filters, among those that consume most.
2. Week 2: for each one, record estimated rows, actual rows and pages read in the chosen plan.
3. Week 3: force the alternative plan and measure again, with cold and warm memory, five times each, in random order.
4. Week 4: relate the distance from the best to the estimation error and to the correlation between the column and the physical order.

**Threats.** A restored copy has rows better arranged than the original, which favours the index. Warm memory hides the cost of a page. Fifty queries from one system do not represent others.

**What would change the conclusion.** If the distance has no relation to the estimation error, the problem lies in the model's prices, such as that of the stray page, and the remedy is to calibrate, not to measure more.

# lembrar
## What is proved, what was measured and what is a choice
- **Proved here:** the height of the B-tree grows like a logarithm, in the worst case; no search by comparison reads much less; filters form a contiguous stretch with equalities on the left and one interval at the end; choosing indexes is NP-hard.
- **Proved under an assumption:** the formula for pages, with rows at random. Real data has correlation.
- **Measured:** learned indexes win in memory and lose on disk, under the conditions tested; automatic tools get much right and are wrong in about one change in nine.
- **Conjecture:** the trade between reading, writing and taking up space.
- **Choice:** the price of a stray page that your database uses.

::: debate Who should choose the indexes?
**A person.** They know that the annual report exists, that the table is about to double and that the early-morning load must not be late. The measured workload tells none of that.

**A tool that asks the optimiser.** Since 1997, the AutoAdmin proposal has been to simulate indexes that do not exist, ask the optimiser for the cost of each query and look for the best combination [@chaudhuri1997, p. 146 and 152]. In Brazil, Salles took the idea to PostgreSQL in 2004, with an agent that creates and drops indexes by itself; his conclusion is that the approach pays off more the longer the workload stays stable [@salles2004, p. 105]. Kossmann and colleagues compared eight algorithms and found no winner: the best choice depends on the workload, the space and the time available [@kossmann2020, p. 2393].

**A language model.** Researchers at Microsoft tested the idea on SQL Server in 2026. With five attempts per query, the model's best suggestion beat the traditional tool's by at least 20% in time in 31% of the cases. The problem is the variation between attempts: the worst were far inferior, and the authors advise against adopting the suggestions without validation [@wang2026, p. 1-2 of the open version].

**Where they agree.** Every serious proposal ends in measuring afterwards. Microsoft's service compares before and after and undoes the change [@das2019, p. 10]. Meta's promises not to let things get worse, and to do so it tests in an environment close to production and keeps watching [@yadav2026, p. 1 and 11 of the open version].

**This lesson's reading.** The tool generates candidates, the person brings the context, and the measurement decides. Anyone with only one of the three is guessing.
:::

## Open problems and how to attack them
::: aberto Optimising with the wrong cost
Almost all the tools trust the estimated cost, and it is wrong at times. In his thesis at the Pontifical Catholic University of Paraná, in Brazil, Pedrozo showed that PostgreSQL's cost model did not distinguish well between mechanical and solid-state disks in a mixed environment, and proposed changing it from the inside [@pedrozo2019, p. xviii]. One finding in the same thesis deserves attention: on the mechanical disk, with the full workload, none of the three tools compared, his own included, brought an advantage [@pedrozo2019, p. 99].

**How to investigate.** Measure the relative price of a stray page on three machines and see how many plans change when the measured value is used. **Threat:** the system's memory hides the disk. **What would change the conclusion:** if few plans change, the error that matters is in the row counts, not in the price.
:::

::: aberto A learned index to replace the tree on disk
Lan and colleagues end with the question open and four design principles: a lower tree, lighter maintenance operations, more efficient scans and a better layout on disk [@lan2023, p. 139:1 and 139:20].

**How to investigate.** Use the study's open data and code and add text and composite keys. **Threat:** comparing with a badly tuned B-tree, a mistake Marcus and colleagues point out in earlier work [@marcus2020, p. 1 of the open version].
:::

::: aberto Validating without disturbing production
Creating an index in order to test it takes up space and locks resources. The authors of the study on language models point to more efficient and less disruptive validation as a direction for research [@wang2026, p. 2 of the open version]. Fast branches of the database are one route.

**How to investigate.** Compare the decision made on a sample of 10% of the data with that for the whole table. The theorem on pages helps predict where the sample misleads: the fraction of pages touched depends on rows per page, not on the size of the table, but height and memory change. **Threat:** the sample destroys the physical correlation.
:::

::: aberto Proving or refuting the RUM conjecture
The statement depends on defining precisely the three overheads and what counts as "bounding". **How to investigate.** Fix a page model, prove the floor for one family of structures and look for a counterexample among those that use computation instead of space, which the authors themselves mention as a way of easing the trade [@athanassoulis2016, p. 462].
:::

## How to keep studying
Start with Comer: seventeen pages from 1979 that explain the B-tree better than most later texts. Then read section 4 of Selinger and colleagues and recognise in it the `EXPLAIN` you used today. Go on to the Azure paper, which shows what happens when theory meets millions of databases. Finish with the study by Lan and colleagues, a good model of how to test a promise.

And go back to the cookbook. You already know why the index leads straight to the pudding. Now you also know why, to add up the minutes of every recipe, the best plan is to read the book from the first page to the last.
