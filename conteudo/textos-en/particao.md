# ideia
## Partitioning means choosing what each file promises
Whoever queries a large table wants to read as little as possible. The engine can only skip a file when it knows, without opening it, that nothing inside matters. A partition is the oldest way to give that certainty: every file under `day=2/` promises to hold day 2 only.

::: definicao Partitioning and pruning
Let $T$ be a set of rows. A **partitioning** is a family of files $\{F_1, \dots, F_n\}$ with no repeated row and no lost row:

$$ T = F_1 \cup \dots \cup F_n, \qquad F_i \cap F_j = \emptyset \ \text{ if } i \ne j $$

Each file carries a **summary** $r(F_i)$, a statement that is true of all its rows. Given a query with filter $q$, **pruning** discards $F_i$ when $r(F_i)$ proves that no row satisfies $q$.
:::

The definition separates two things that the folder mixes. The first is **where each row lives**. The second is **what is known about each file**. In a folder partition, the summary is the folder name: "every row has `day` equal to 2". In a Parquet footer, the summary is "every value of `day` lies between 2 and 5". Both can be used to prune. The second needs no folder at all.

A pruning mistake may only happen in one direction. The summary may be vague and make the engine open a useless file. It may never be false, because then a row would vanish from the answer. The Snowflake team describes its own pruning in those terms: false positives are accepted, false negatives are forbidden [@zimmerer2025, section 2.1].

## Three old ideas that came together
The partition we see in data lakes today has three origins, each with a different goal.

**Spreading work and data.** In distributed databases, splitting a table served to place each piece near its users. Cristina Ciferri's thesis, at the Federal University of Pernambuco in Brazil, took the idea to data warehouses: it proposes five algorithms that receive the dimensions chosen for the split and divide, by the same criterion, the detailed data and every summary computed from them [@ciferri2002, p. 1]. The case study is birth records from the city of Belo Horizonte. Each health district keeps its own part, and people working there go from the total to the detail without leaving their piece [@ciferri2002, p. 241]. The question guiding the split is "who will ask what, and where".

**Keeping a summary per block.** In 1998 Guido Moerkotte proposed storing the minimum, maximum, sum and count of each block of rows in separate files. With 4 KB blocks and a 4-byte date, each summary takes one thousandth of the table [@moerkotte1998, p. 478]. He sorts blocks into three groups: those that qualify as a whole, those discarded as a whole, and the **ambivalent** ones, which must be opened. The gain comes from having few ambivalent blocks.

**Turning a value into a folder name.** Hive, created at Facebook, kept each partition in a subdirectory with the value in the path, such as `ds=20090101/ctry=US` [@thusoo2009, p. 1626]. It was a practical choice: the file system already knew how to list folders, and the engine gained pruning without reading any file. This is the format that `write_to_dataset` writes in the lesson.

Moerkotte also named the reason why fact tables prune well by date even when nobody asked for it. Rows reach the warehouse soon after the event, so arrival order and date move together. He calls this diagonal data distribution [@moerkotte1998, p. 479]. Almost thirty years later, the Databricks documentation uses the same phenomenon as an argument for **not** partitioning: unpartitioned tables are already clustered by ingestion order [@databrickspart2026].

## One word, four decisions
Four decisions tend to share the name partition. They have different costs and different owners.

| Decision | What changes | Who can see it |
|---|---|---|
| Folder partition | each value of the column becomes a separate set of files | whoever writes, whoever reads and, in Hive, whoever writes the query |
| Clustering | the order of rows across files | the engine, through the summaries |
| Splitting across machines | which server owns each piece | the whole system; see the lesson [aula:shard] |
| Topic partition | which queue receives each message | producers and consumers; see the lesson [aula:chave] |

This lesson covers the first two. The difference between them is the kind of promise. The folder makes an **exact** promise, and so it constrains: one file cannot mix two days. Clustering makes an **approximate** promise: neighbouring values stay close, and a file may mix two days if that gives it a good size. The folder fixes the boundary and lets the size vary. Clustering fixes the size and lets the boundary vary. Almost everything below follows from that trade.

## Partitioning helps with more than reading
If skipping files were the only benefit, the folder would have few defenders. It also solves three operational problems.

- **Discarding the past.** Deleting a whole month means removing from the table a set of files that holds that month only. No row is rewritten.
- **Reprocessing a period.** When Tuesday's load went wrong, replacing Tuesday's partition is a file swap with a clear limit. The lesson [aula:backfill] relies on this property.
- **Separating writers.** Two programs that change different partitions touch disjoint sets of files, which reduces conflicts in tables with a log. The word is "reduces". The team running AutoComp at LinkedIn saw compactions on distinct partitions of the same Iceberg table conflict, in version 1.2.0 [@gruenheid2025, section 4.4].

So the design question has two parts. Which filter do the queries use? And which unit does the operation need to swap, delete or redo? If both answers are "the day", a partition by day pays twice.

# imagine
## Where the drawer teaches and where it misleads
The drawer scene gets two things right: opening always costs the same, and the label lets you leave a drawer shut. It misleads in three.

A person opens one drawer at a time. A query engine opens hundreds at once, so the total time is not the sum of the openings. What adds up is the work: each opening still takes a place in the queue, a paid request and an entry in the plan.

Whoever opens the May drawer takes out every May essay. A Parquet reader takes only the requested columns, in pieces. A large file does not force you to read the whole file. That is why "large file" and "large read" are separate decisions.

And the drawer hides the best alternative in the lesson. Picture a single steel cabinet with the essays in date order and a sheet on the front saying "3 to 9 May, position 40". Nobody needs one drawer per day to find May. The sheet is the summary, and the order is what makes the summary useful.

# preveja
## Intuition counts bytes; the system charges per file
The most common wrong answer is "the same space", because the data is the same. The experiment shows how much the packaging weighs as the rows per file vary.

```python rodar
from pathlib import Path
import pyarrow as pa
import pyarrow.parquet as pq


def bytes_per_row(rows):
    columns = {"day": [1] * rows, "passenger": range(rows)}
    pq.write_table(pa.table(columns), "one.parquet")
    return Path("one.parquet").stat().st_size / rows


for rows in (1, 100, 10_000, 1_000_000):
    print(f"{rows:>9} rows: {bytes_per_row(rows):7.1f} bytes each")
```

With one row, it takes 789 bytes to store two numbers. With a hundred rows, 13 bytes per row. After ten thousand, the packaging fades from the sum and only compression keeps improving. The shape of the curve is $c(n) = e/n + d$, where $e$ is the fixed packaging and $d$ the cost of the data. While $e/n$ dominates, doubling the file almost halves the cost. After that, doubling changes next to nothing. The same shape appears in reading time, in the next part.

## How much a real filter tends to skip
There is a second prediction error, made by experienced people: assuming that real queries read a good part of the table, as they do in standard benchmarks.

Zimmerer and colleagues measured the load of all Snowflake customers over some days of November 2024. Across the platform, 99.4% of the blocks were skipped. On TPC-H, a widely used benchmark, with the table already clustered by date, the mean was 28.7% and the median per query was 8.3% [@zimmerer2025, sections 1 and 8.3]. Their conclusion is that the benchmark hides how much pruning matters.

The 99.4% figure calls for two careful readings. It is a platform total, and in that total huge tables weigh far more than small ones. It does not mean that the typical query skips that much. The distribution per query tells another story: among queries with a filter, 36% pruned about 90% of the blocks or more, and around 27% pruned **nothing** [@zimmerer2025, section 3.3]. The authors give two possible causes for that group: either every block held rows that qualified, or the data was scattered and the ranges were too wide. The second cause is the subject of this lesson.

The other caution concerns the origin. The authors worked at the company, with data only the company has. Nobody outside can repeat the measurement.

## The table that needed no partition
One question comes before all others: is your table large? A 2024 study of the Amazon Redshift fleet counted the rows in customers' tables. Most have fewer than a million rows, and 98% have fewer than a billion [@vanrenen2024, section 5.2].

A million rows of 50 bytes each, compressed, make 50 MB. That is **one** file of modest size. Splitting that table by day over three years creates more than a thousand files of 50 KB. In most cases, the right prediction is that partitioning will not help at all, and this lesson's decision starts there. The 50-byte sum is an example made for the lesson, not a figure from the study.

# rodar
## The size at which waiting equals data
Every request to remote storage has a fixed wait and a time that grows with size. Durner, Leis and Neumann, of the Technical University of Munich, measured both parts on Amazon S3 and proposed a model with a median of about 30 ms of waiting and 20 ms per MiB [@durner2023, section 2.8].

::: teorema Break-even size
If a request of size $s$ takes $a + b s$, the fraction of time that brings data is

$$ u(s) = \frac{b s}{a + b s} = \frac{s}{s + s^*}, \qquad s^* = \frac{a}{b} $$

To waste at most a fraction $\varepsilon$ of the time on waiting, you need $s \ge s^* \, \frac{1 - \varepsilon}{\varepsilon}$.
:::

::: demonstracao
Dividing numerator and denominator by $b$ gives the first equality. The waste is $1 - u(s) = \frac{s^*}{s + s^*}$. Requiring $\frac{s^*}{s + s^*} \le \varepsilon$ is the same as $s^* \le \varepsilon s + \varepsilon s^*$, that is, $s \ge s^* (1 - \varepsilon) / \varepsilon$.
:::

```python rodar
WAIT = 30  # ms until the first byte
PER_MIB = 20  # ms for each MiB
point = WAIT / PER_MIB
print(f"break-even size: {point} MiB")
for mib in (0.1, 1, 2, 8, 16, 128):
    useful = mib / (mib + point)
    print(f"{mib:>5} MiB: {useful:4.0%} of the time brings data")
```

```svg alt="Bars showing the useful share of read time by size: 6% at 100 KB, 40% at 1 MiB, 57% at 2 MiB, 84% at 8 MiB, 91% at 16 MiB and 99% at 128 MiB" legenda="Fuller bars are better. The largest gain comes before 8 MiB; beyond 16 MiB, growing brings little. Model with a 30 ms wait and 20 ms per MiB."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><text x="16" y="24" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Share of time that brings data</text><text x="84" y="60" fill="#a9b7c6" font-size="15" text-anchor="end">100 KB</text><rect x="94" y="44" width="230" height="21" rx="3" fill="#3a2226" stroke="#fb8b8b"/><rect x="94" y="44" width="14" height="21" rx="3" fill="#34d399"/><text x="334" y="60" fill="#34d399" font-size="15" text-anchor="start">6%</text><text x="84" y="92" fill="#a9b7c6" font-size="15" text-anchor="end">1 MiB</text><rect x="94" y="76" width="230" height="21" rx="3" fill="#3a2226" stroke="#fb8b8b"/><rect x="94" y="76" width="92" height="21" rx="3" fill="#34d399"/><text x="334" y="92" fill="#34d399" font-size="15" text-anchor="start">40%</text><text x="84" y="124" fill="#a9b7c6" font-size="15" text-anchor="end">2 MiB</text><rect x="94" y="108" width="230" height="21" rx="3" fill="#3a2226" stroke="#fb8b8b"/><rect x="94" y="108" width="131" height="21" rx="3" fill="#34d399"/><text x="334" y="124" fill="#34d399" font-size="15" text-anchor="start">57%</text><text x="84" y="156" fill="#a9b7c6" font-size="15" text-anchor="end">8 MiB</text><rect x="94" y="140" width="230" height="21" rx="3" fill="#3a2226" stroke="#fb8b8b"/><rect x="94" y="140" width="194" height="21" rx="3" fill="#34d399"/><text x="334" y="156" fill="#34d399" font-size="15" text-anchor="start">84%</text><text x="84" y="188" fill="#a9b7c6" font-size="15" text-anchor="end">16 MiB</text><rect x="94" y="172" width="230" height="21" rx="3" fill="#3a2226" stroke="#fb8b8b"/><rect x="94" y="172" width="210" height="21" rx="3" fill="#34d399"/><text x="334" y="188" fill="#34d399" font-size="15" text-anchor="start">91%</text><text x="84" y="220" fill="#a9b7c6" font-size="15" text-anchor="end">128 MiB</text><rect x="94" y="204" width="230" height="21" rx="3" fill="#3a2226" stroke="#fb8b8b"/><rect x="94" y="204" width="227" height="21" rx="3" fill="#34d399"/><text x="334" y="220" fill="#34d399" font-size="15" text-anchor="start">99%</text><rect x="94" y="246" width="14" height="14" fill="#34d399"/><text x="114" y="258" fill="#34d399" font-size="15" text-anchor="start">brings data</text><rect x="224" y="246" width="14" height="14" fill="#3a2226" stroke="#fb8b8b"/><text x="244" y="258" fill="#fb8b8b" font-size="15" text-anchor="start">only waits</text></svg>
```

The break-even point is 1.5 MiB. A 100 KB file spends 94% of the time waiting. From 8 MiB upwards, waiting weighs less than a fifth. The authors reach the same region by another route: they add the price of the request to the price of the machine standing by, and conclude that requests of 8 to 16 MiB give the best balance of cost and throughput [@durner2023, section 2.5].

## A 16 MiB request does not mean a 16 MiB file
A frequent confusion lives here, and it explains why the recommendations seem to disagree. Look at the numbers from each source.

| Source | Number | What the number refers to |
|---|---|---|
| Durner and colleagues, S3 | 8 to 16 MiB | **request**, which may be a slice of a file [@durner2023, section 2.5] |
| Snowflake | 50 to 500 MB, before compression | table block [@zimmerer2025, section 2] |
| LinkedIn, Iceberg on HDFS | 512 MB | target file of compaction [@gruenheid2025, section 2] |
| Delta Lake on Databricks, in 2020 | 1 GB | target file of `OPTIMIZE` [@armbrust2020, p. 3418] |
| Databricks, in December 2026 | at least 1 GB | **partition**, which may have several files [@databrickspart2026] |

None contradicts another. The reader asks for slices: a 1 GB file is read in dozens of parallel 16 MiB requests. The request size settles the network wait. The file size settles another bill, that of the **metadata**: how many names, summaries and tasks the plan has to carry.

Use this to revisit the example in the short part: 23,040 writes a day, at 2 MB each, add up to 46,080 MB. Compacting into 128 MB files goes from 23,040 to 360 files, 64 times fewer. But whoever reads the whole day in 16 MB requests makes 2,880 of them, 8 times fewer, and not 64. The advertised gain depends on which of the two costs was dominant. If the query spent its time planning, the factor is close to 64. If it spent it reading, it is close to 8. The sizes in this sum are invented.

## Where small files are born: in the parallel write
A folder per day creates one folder per day. What surprises people is the number of files **inside** it. A parallel write divides the rows among several writers, and each writer opens its own file in every folder it meets.

::: teorema Files in a parallel write
If $n$ rows are shared equally among $W$ writers, and each row falls into one of $P$ folders with equal chance and independently, the expected number of files is

$$ E = W P \left( 1 - \left( 1 - \tfrac{1}{P} \right)^{n/W} \right) $$
:::

::: demonstracao
A file exists for the pair (writer, folder) when at least one of the writer's $n/W$ rows falls into the folder. The chance that none does is $(1 - 1/P)^{n/W}$. There are $W P$ pairs, and the expectation of a sum is the sum of the expectations, even if the pairs depend on one another.
:::

```python rodar
import random


def expected(writers, folders, rows):
    empty = (1 - 1 / folders) ** (rows / writers)
    return writers * folders * (1 - empty)


def counted(writers, folders, rows, rng):
    pairs = {(n % writers, rng.randrange(folders)) for n in range(rows)}
    return len(pairs)


rng = random.Random(8)
for folders in (4, 30, 365, 10_000):
    p = expected(50, folders, 100_000)
    c = counted(50, folders, 100_000, rng)
    print(f"{folders:>6} folders: expected {p:7.0f}, counted {c:6}")
```

The formula has two regimes. With few folders, every writer meets all of them, and the result is $W P$: 50 writers and 365 days already give 18 thousand files for a hundred thousand rows. With many folders, almost every row falls alone, and the result approaches $n$, one file per row. In the case of ten thousand folders, that is ninety thousand files for a hundred thousand rows.

The fix is to redistribute the rows by the partition column **before** writing, so that each folder has a single writer. The number falls to about $P$. In exchange, the data crosses the network once, and the fullest folder becomes the slowest writer. The LinkedIn paper reports that most small files were born this way, in users' programs that nobody had tuned, and not in the central load: before any compaction, 83% of the files in the system were smaller than 128 MB [@gruenheid2025, sections 2 and 7].

# linhas
## The path of a file that will not be read
Between the query and the data there is a staircase. Each step discards more and costs more to consult.

| Step | What is known there | Price of looking |
|---|---|---|
| Folder name | exact value of the partition column | listing folders, or reading the log |
| Summary in the log or manifest | minimum and maximum of each column, per file | reading a few metadata files |
| Parquet footer | minimum and maximum per row group | one or two requests **per file** |
| Page index | minimum and maximum per page | one more request per file |
| Data | the rows | reading and decompressing |

The third step is deceptive. It looks cheap because the footer is small, but you have to visit every file. The authors of Delta Lake report that, on cloud storage, checking the footers can take longer than the query itself [@armbrust2020, p. 3411]. That is why open tables copy the summaries into the log, the subject of [aula:tabelaaberta]: the second step exists so that you do not need the third.

## Pruning logic has three answers
Comparing a range with a filter does not give yes or no. It gives "none", "perhaps some" and "every row qualifies".

```python rodar
NO, MAYBE, ALL = 0, 1, 2


def above(summary, cut):
    lowest, highest = summary
    if highest <= cut:
        return NO
    return ALL if lowest > cut else MAYBE


def both(a, b):
    return min(a, b)


def either(a, b):
    return max(a, b)


files = {
    "A": {"day": (1, 3), "fare": (4, 8)},
    "B": {"day": (3, 9), "fare": (6, 7)},
    "C": {"day": (8, 9), "fare": (6, 9)},
}
for name, r in files.items():
    day, fare = above(r["day"], 3), above(r["fare"], 5)
    words = ("skip", "open", "all match")
    print(f"{name}: AND {words[both(day, fare)]}, OR {words[either(day, fare)]}")
```

::: teorema Range pruning never loses a row
If each elementary comparison returns "skip" only when no row of the file satisfies it, and "all match" only when every row does, then the minimum (for AND) and the maximum (for OR) keep that property in any filter built from AND and OR.
:::

::: demonstracao
By induction on the size of the filter. Elementary comparisons hold by assumption. Take $p \wedge q$. The minimum is "skip" when at least one side is "skip"; no row satisfies that side, so none satisfies both. The minimum is "all match" only when both sides are, and then every row satisfies both. For $p \vee q$, the maximum is "skip" only when both sides are "skip", and no row satisfies either. It is "all match" when one side is, and every row satisfies that side.
:::

The theorem guarantees that nothing is lost. It does not guarantee that everything useless is discarded. In file B, if one row has day 9 and fare 6 and the others have day 3, the answer "open" is right. In another file, with two "perhaps" joined by AND, it may be that no row satisfies both at once, and the file will be opened for nothing. The summary keeps each column alone and does not know how they combine.

The "all match" answer has a use of its own. Moerkotte already used it in 1998 to answer counts without opening the block [@moerkotte1998, p. 479]. Snowflake uses it for queries with `LIMIT`: if one block matches as a whole and has enough rows, no other needs to be opened. The trick is to run the pruning twice, the second time with the filter negated. Whatever the negation discards completely is what matches completely [@zimmerer2025, section 4.2].

## A summary without order is almost useless
Having a minimum and a maximum in every file guarantees nothing. If the rows are shuffled, each file holds a little of everything.

::: teorema Chance of skipping a shuffled file
Consider $m$ independent values from one continuous distribution, and a target $c$ with a fraction $\theta$ of the values below it. The file can be skipped by the filter "equal to $c$" with probability

$$ \theta^m + (1 - \theta)^m $$
:::

::: demonstracao
The file is skipped when $c$ lies outside the range, that is, when all values are below $c$ (chance $\theta^m$) or all are above it (chance $(1-\theta)^m$). The two cases cannot happen together.
:::

With $\theta = 0.5$ and a thousand rows per file, the chance is $2 \cdot 0.5^{1000}$, zero for any practical purpose. Only very extreme values escape. The experiment checks both ends.

```python rodar
import random


def skipped(values, per_file, target):
    blocks = [values[i : i + per_file] for i in range(0, len(values), per_file)]
    out = [b for b in blocks if target < min(b) or target > max(b)]
    return len(out), len(blocks)


def draw(count, rng):
    return [rng.random() for _ in range(count)]


values = draw(100_000, random.Random(8))
for name, data in (
    ("in arrival order", values),
    ("after sorting", sorted(values)),
):
    for target in (0.5, 0.001):
        out, total = skipped(data, 1000, target)
        print(f"{name}, target {target}: skips {out} of {total}")
print(f"expected for 0.001: {100 * 0.999**1000:.0f} of 100")
```

The difference between skipping 0 and skipping 99 files did not come from more metadata. It came from sorting. This is the likely mechanism behind part of those 27% of queries that pruned nothing, and it explains why the first question about a slow query is "in what order were these rows written?".

## Two columns: what no layout can achieve
If sorting by day helps the filter on day, why not help the filter on shop as well? Because there is a limit, and it holds for folders, sorting, curves and any learned method.

::: teorema Floor for two filters
A table has one row for each pair $(x, y)$, with $x$ and $y$ in $\{1, \dots, L\}$. The $L^2$ rows are in $n$ files of $m$ rows each, with $nm = L^2$. For **any** layout, and even with perfect metadata, the mean number of files opened over the filters "$x$ equal to a value" and "$y$ equal to a value" is at least $\sqrt{n}$.
:::

::: demonstracao
Let $a_i$ be the number of distinct values of $x$ in file $i$ and $b_i$ that of $y$. The rows of the file are distinct pairs, so $a_i b_i \ge m$, and by the inequality of means $a_i + b_i \ge 2\sqrt{a_i b_i} \ge 2 \sqrt{m}$.

Add up the files opened over all $2L$ filters. File $i$ is opened by exactly $a_i + b_i$ of them. The total is at least $2 n \sqrt{m}$, and the mean is at least

$$ \frac{2 n \sqrt{m}}{2L} = \frac{n \sqrt{m}}{\sqrt{n m}} = \sqrt{n} $$
:::

The floor is reached when each file is a square of side $\sqrt{m}$. The interleaved curve, known as *Z-order*, does this: it interleaves the bits of the two columns and sorts by the resulting number.

```python rodar
SIDE, PER_FILE = 64, 64


def interleave(x, y):
    return sum((x >> b & 1) << 2 * b + 1 | (y >> b & 1) << 2 * b for b in range(6))


def mean_touched(order, query):
    points = sorted(
        ((x, y) for x in range(SIDE) for y in range(SIDE)),
        key=order,
    )
    touched = {}
    for position, point in enumerate(points):
        file = position // PER_FILE
        touched.setdefault(query(point), set()).add(file)
    return sum(map(len, touched.values())) / len(touched)


orders = {
    "by x only": lambda p: p,
    "interleaved": lambda p: interleave(*p),
}
for name, order in orders.items():
    fx = mean_touched(order, lambda p: p[0])
    fy = mean_touched(order, lambda p: p[1])
    print(f"{name}: filter on x {fx:.0f}, on y {fy:.0f}, mean {(fx + fy) / 2}")
```

```svg alt="Two eight by eight grids with 16 files each. On the left the files are thin vertical strips and the requested row crosses eight. On the right they are squares and the row crosses four" legenda="Each outline is a file holding four table rows. The yellow band is the filter on y. The square is the shape that is crossed least from both sides. A smaller example than the code, with 16 files."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="100" y="24" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Sort by x only</text><text x="300" y="24" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Interleaved curve</text><rect x="24" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="43" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="62" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="81" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="100" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="119" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="138" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="157" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="24" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="43" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="62" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="81" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="100" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="119" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="138" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="157" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="24" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="43" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="62" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="81" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="100" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="119" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="138" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="157" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="24" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="43" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="62" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="81" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="100" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="119" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="138" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="157" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="24" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="43" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="62" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="81" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="100" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="119" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="138" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="157" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="24" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="43" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="62" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="81" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="100" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="119" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="138" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="157" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="24" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="43" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="62" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="81" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="100" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="119" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="138" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="157" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="24" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="43" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="62" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="81" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="100" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="119" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="138" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="157" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><path d="M24 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M43 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M62 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M81 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M100 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M119 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M138 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M157 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M176 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M24 38h152M24 190h152" stroke="#6aaeff" stroke-width="2"/><rect x="224" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="243" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="262" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="281" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="300" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="319" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="338" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="357" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="224" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="243" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="262" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="281" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="300" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="319" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="338" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="357" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="224" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="243" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="262" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="281" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="300" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="319" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="338" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="357" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="224" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="243" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="262" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="281" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="300" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="319" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="338" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="357" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="224" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="243" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="262" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="281" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="300" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="319" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="338" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="357" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="224" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="243" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="262" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="281" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="300" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="319" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="338" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="357" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="224" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="243" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="262" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="281" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="300" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="319" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="338" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="357" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="224" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="243" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="262" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="281" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="300" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="319" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="338" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="357" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><path d="M24 114h152" stroke="#6aaeff" stroke-width="2"/><path d="M224 38v152M224 38h152" stroke="#34d399" stroke-width="2"/><path d="M262 38v152M224 76h152" stroke="#34d399" stroke-width="2"/><path d="M300 38v152M224 114h152" stroke="#34d399" stroke-width="2"/><path d="M338 38v152M224 152h152" stroke="#34d399" stroke-width="2"/><path d="M376 38v152M224 190h152" stroke="#34d399" stroke-width="2"/><text x="100" y="214" fill="#6aaeff" font-size="15" text-anchor="middle">16 thin files</text><text x="100" y="236" fill="#facc15" font-size="15" text-anchor="middle">filter on y opens 8</text><text x="300" y="214" fill="#34d399" font-size="15" text-anchor="middle">16 square files</text><text x="300" y="236" fill="#facc15" font-size="15" text-anchor="middle">filter on y opens 4</text></svg>
```

With 64 files, sorting by $x$ alone gives 1 and 64, mean 32.5. The curve gives 8 and 8, and the floor is $\sqrt{64} = 8$. Notice the price: the filter on $x$ became eight times more expensive. The curve does not improve everything. It trades the optimum of one question for the acceptable of two, and pays off only when both are asked.

The same sum with $d$ columns gives a floor of $n^{1 - 1/d}$. The qualifying exercise asks for the proof. The numbers show why products limit the count of clustering columns:

| Columns | Files opened, out of 1,024 | Share of the table |
|---|---|---|
| 1 | 1 | 0.1% |
| 2 | 32 | 3% |
| 3 | 102 | 10% |
| 4 | 181 | 18% |
| 6 | 323 | 31% |

The floor assumes independent columns, where every combination exists. Correlated columns, such as order date and delivery date, escape it: sorting by one almost sorts the other.

The Databricks documentation describes the same effect without the formula. It accepts up to four clustering keys, warns that in tables under 10 TB four keys can do worse than two when the filter uses only one, and says the difference fades as the table grows [@databrickscluster2026]. The floor explains the end of that sentence: the **share** of the table that is read is $n^{-1/d}$, which shrinks as there are more files.

## Someone pays for the layout, and it tends to be whoever nobody heard
The floor says that two independent questions can't both be cheap. It doesn't say **which** of them should pay. That part is decided by people, sometimes without anyone noticing that they decided. The scene is composite and fictional, with made-up numbers.

A parcel carrier keeps its parcels in 1,024 files, clustered by **customer**. There are two uses. Every day at 6 am, Graziela, a director, opens the report for the largest customer. And the depots ask, 1,500 times a day, "what is coming to me?", which filters by **destination depot**. Customers send parcels everywhere, and the two columns are almost independent.

This lesson's model gives the sum. Suppose one 16 MiB request per file, 0.35 seconds each, with 8 requests at a time.

| Layout | The director's report | One depot search | Depots' wait per day | Files per day |
|---|---|---|---|---|
| By customer (today) | 0.35 s | 44.8 s | 18 h 40 min | 1,536,001 |
| Curve over both | 1.4 s | 1.4 s | 35 min | 48,032 |
| By depot | 44.8 s | 0.35 s | 8 min 45 s | 2,524 |

### How it came to this without a villain
Moacir, who looks after the table, inherited the layout. The note from two years ago says: "customer first, the director opens it at 6 am". He has thought about changing it and gave up. "I won't be the one who makes Graziela's report slow."

Ondina coordinates the depots and has sent three messages: "the system is slow". With no number and no example, they went to the general queue. From her side, the answer sounds like neglect. From the side of whoever receives it, the message looks like twenty others.

And Graziela knows nothing about it. Nobody has asked her whether 45 seconds at 6 am would be a problem. The layout protects a wish she **never said** she had.

James Detert and Amy Edmondson studied these unwritten rules about when it is risky to speak to those in charge. They help to explain silence at work beyond what other factors already explained [@detert2011]. We read the abstract. It allows us to take Moacir's fear seriously, and doesn't say how often that fear is well founded.

### Adding everything up isn't neutral either
The table seems to close the case: 1,500 searches against one. Be careful. Kunjir and colleagues studied a nearby problem, sharing a fast memory between teams, and open the paper with an invented example in which the losers are senior management. Choosing by the total leaves out the reports of those in charge, and goes on doing so when they are given a weight 50% higher [@kunjir2015, p. 1 and 2]. In the tests with mixed workloads, the policy that looked only at the total delivered a lot and had a very low fairness index, and the ones that sought a balance struck a much better trade-off. With a single type of workload, they delivered nearly as much as it did [@kunjir2015, p. 11]. The workloads are generated by a program, and memory is not a file.

The lesson serves both sides. The criterion "whoever is in charge comes first" hides the depots' cost. The criterion "the largest total" would hide for ever anyone who asks seldom and needs it badly, such as the person who investigates a fraud once a month. Write the criterion down before looking at who gains from it.

### The conversation nobody had
Moacir takes the table to Graziela, with a recommendation: cluster by depot, and have the 6 am report ready at 5.30 in a small table. She answers: "at 6 I want the right number. It can be the 5.30 one, if that is written on it. But in a meeting with a customer, I open another one on the spot".

The last sentence changes the proposal. Outside the prepared report, opening any other customer will cost 44.8 seconds. Moacir says so there and then, not afterwards. Graziela accepts, with one condition: a review in three months, with a count of how many times she had to wait. The small table gets an owner, who is him, and one more load to watch in the small hours.

::: exercicio Ask the person in charge
A layout that costs many people dearly exists because of one important person, and you suspect she doesn't know. Write the message to her, in up to five sentences.
:::
::: solucao
One version: "Graziela, your 6 am report opens in under a second because the table was organised around it. The effect is that each depot search takes 45 seconds, 1,500 times a day. I recommend turning it round: the searches fall to under a second, and your report arrives ready, with the 5.30 numbers. What gets worse for you: opening another customer on the spot will take some 45 seconds. Does that get in the way of any situation I don't know about?"

**Marking, from 0 to 5.** Shows both sides with a number (1). Recommends, instead of only reporting (1). Says what gets worse for her, without hiding it at the end (2). Asks a question whose answer could change the plan (1). Accusing her ("because of you") or apologising for asking loses a mark.
:::

**One step up.** In every partition key, a principal looks for the phrase "because so-and-so uses it", and goes to check with so-and-so. A director learns something less comfortable: the higher the post, the more people organise their work around what they imagine you want. It is worth asking, once a quarter, "what is harder for you because of me?".

## Which curve, and with what weights
The interleaved curve is the most used in products, and it is not the best in every case. A classic measure is the number of contiguous runs into which the curve breaks a requested area. For a long time the Hilbert curve was the reference on this measure. Xu, Nguyen and Tirthapura proved in 2018 that it can be far from optimal: in two dimensions, for square areas, the gap can grow with $\sqrt{N}$, where $N$ is the number of cells. They propose another curve, which stays close to the optimum for squares of any size [@xu2018, section I].

Before changing curves because of that result, look at what it measures. The number of runs matters when each run costs a jump on disk. In 1 GB files on object storage, the cost lies in opening one more file, and neighbouring runs fall in the same one. Carrying the theorem over to the data lake is a hypothesis to test, and that reading belongs to this lesson.

Another line of work changes the weights. The usual curve gives the same number of bits to each column. Gao, Ding, Sudhir and Madden let the number of bits vary and learn it from the queries; they report up to 1.6 times less time and up to 2 times fewer rows read than with equal weights [@gao2024]. In our example, giving all bits to $x$ is plain sorting, and giving half to each is the curve. The weights travel the road between the two.

## Finding the best split is hard in the mathematical sense
What if, instead of choosing a column, the system looked at last month's queries and searched for the split that skips the most? Liwen Sun, in his Berkeley thesis, stated the problem this way: given the rows and a list of queries, divide into blocks of equal size to maximise the total of skipped rows. He proved that the problem is NP-hard [@sun2017, section 3.4.2]. No algorithm is known that guarantees the best answer in reasonable time for large tables, and most of the field believes none exists.

The practical route is heuristics. His comparison, on TPC-H with 80 test queries, is the most instructive we read for this lesson, because it includes what a team would do by hand [@sun2017, section 3.7.3]:

| Layout | Partitions or blocks | Rows read |
|---|---|---|
| One partition per date | about 2,300 | 25.5% |
| Month, region, segment and quantity, chosen by hand | about 9,000 | 19.2% |
| Month and, within it, blocks guided by the queries | about 8,000 | 3.9% |
| What the queries needed in fact | | 0.7% |

Quadrupling the partitions by hand saved six points. Using almost the same number of blocks, with boundaries chosen by the queries, saved more than twenty.

Yang and colleagues attacked the same problem with a tree: each node cuts the data by a filter that appears in the queries, and each leaf becomes a block with a minimum size. One version picks the cut with the largest immediate gain. Another learns by trial and reward. On two real error logs from a company, partitioning by arrival date, the scheme used in production, read 100% of the rows. The greedy tree read 3.1% and 1.7%, and the learned one 0.4% and 0.2% [@yang2020, table 2]. The date pruned nothing because the queries did not filter usefully by date. The wrong column, however well partitioned, is worth no column.

## The pruning that only exists once the query has started
Some filters were never written by anyone. A query joins the trips table with the bus routes table and asks only for routes in the north zone. The trips table has no "zone" column, so no summary helps at planning time. During execution, however, the engine first reads the small table, finds that the requested routes are 12, 15 and 40, and only then looks at the summaries of the large one. Files that cannot hold 12, 15 or 40 are skipped.

At Snowflake, among the queries where this pruning acted, half removed 72% or more of the blocks on the large side, and about 13% removed all of them [@zimmerer2025, section 6.3]. For table design the consequence is direct: the most used **join** key competes with the date as the sorting column, even if it never appears in a `WHERE`. Looking only at written filters leads you to the wrong column.

# quebre
## The filter exists and pruning does not happen
A partition only helps when the engine can link the filter to the promise. Four queries on the same table, split into 365 days:

```python rodar
import re
import duckdb

duckdb.sql("""
    COPY (SELECT i % 365 AS day, i AS trip, i % 24 AS hour
          FROM range(3650) t(i))
    TO 'lake' (FORMAT parquet, PARTITION_BY (day))""")


def files_read(predicate):
    plan = duckdb.sql(f"""EXPLAIN SELECT count(trip)
        FROM read_parquet('lake/*/*.parquet',
             hive_partitioning=true)
        WHERE {predicate}""").fetchall()[0][1]
    found = re.search(r"(\d+)/(\d+)", plan)
    return found.group() if found else "all"


for predicate in (
    "day = 40",
    "day BETWEEN 40 AND 46",
    "hour = 7",
    "trip = 40",
):
    print(f"{predicate}: opens {files_read(predicate)}")
```

The first two use the folder column. The last two do not mention it. The last one is the most treacherous: trip 40 can only be in day 40, and whoever knows the load knows that. The engine does not, because nobody told it that `day` was computed from `trip`. "All" here means that all 365 files must be visited, at least in the footer.

The real case is the date. The table is partitioned by `day`, the query filters by `moment >= '2026-05-02 10:00'`, and everything is read. In Hive-style tables, the solution was to ask people to write both filters. The Iceberg specification attacks the cause: the table stores the **transform** ("day is the date of `moment`"), and the reader derives the partition filter from the column filter. Whoever queries need not know how the table was partitioned [@iceberg2026, section Partitioning].

## The mean hides the tail
"At least 1 GB per partition" tends to be checked with one division. Real data rarely divides evenly. Suppose 2,000 GB partitioned by city, where the second largest has half of the first, the third has a third, and so on.

```python rodar
def sizes(total_gb, values):
    total = sum(1 / k for k in range(1, values + 1))
    return [total_gb / total / k for k in range(1, values + 1)]


for cities in (50, 200, 1000):
    gb = sizes(2000, cities)
    mean = sum(gb) / cities
    small = sum(1 for g in gb if g < 1)
    print(f"{cities:>4} cities: mean {mean:5.1f} GB, largest {gb[0]:.0f} GB, below 1 GB: {small}")
```

With a thousand cities the mean is 2 GB and passes the rule. Even so, 733 of the thousand partitions fall below 1 GB, and the largest has 267 GB. The ten largest hold 39% of the data, and the 267 smallest add up to 4%. The rule applied to the mean approved a design in which three folders out of four are small and one is too large for a single task. Always check the distribution: median, smallest, largest and the share of data in small folders. The one-over-rank assumption is a choice made for this lesson to imitate common concentrations, and your table will have another shape.

## The cost that does not show in the query
Too many files also weigh on whoever keeps the names. In HDFS, a single server holds every name in memory. In 2011 Shvachko recorded the case of a Yahoo cluster with 70 million files and 80 million blocks using 50 GB of memory on that server [@shvachko2011, p. 8]. That is about 330 bytes per object, whether it holds 1 KB or 128 MB. The text already observed that the average file size was **falling** year after year, as more varied uses arrived.

Object storage has no such single server, and the problem moves. S3 advertises at least 3,500 writes and 11,000 reads per second for each partitioned prefix, and raises the capacity gradually [@s3perf2026]. A query that opens a hundred thousand files under one prefix takes at least nine seconds to issue the requests, if that is the ceiling. In an open table, the names go to the log and start to weigh on planning.

## Compaction does not cross boundaries
When the folder is small, compaction does not rescue the design. It joins files of the same partition and stops at the boundary [@databrickspart2026]. A table partitioned by day and shop, with 219 thousand folders of a few megabytes, still has 219 thousand files in the best case. The AutoComp team found the same thing by getting a forecast wrong: in one reported case the file reduction was overestimated by 28%, and one of the causes named is that the estimator counts small files over the whole table without allowing for the boundaries [@gruenheid2025, section 7].

Changing the folder column means rewriting the table. In Iceberg, the specification allows the partition scheme to change without a rewrite: old files keep the old scheme, new ones use the new, and planning treats each group with its own [@iceberg2026, section Partition Evolution]. The cost does not vanish. As long as the old files exist, queries over them prune by the old rule.

## Order ages with every load
Sorting settles the day of the sort. The next load brings rows with every value again.

::: teorema Overlapping layers
If each of $k$ loads is sorted internally, and all cover the same range of values, an equality filter opens at least one file for each load that holds the value. The number of opened files grows like $k$, even if each load is perfectly sorted.
:::

::: demonstracao
A value present in the load belongs to some row, and that row is in a file whose range contains it, so the file cannot be skipped. Different loads have different files, so the counts add up.
:::

```python rodar
import random


def opened(files, target):
    return sum(1 for f in files if f[0] <= target <= f[-1])


def slice_up(rows, size=1000):
    rows = sorted(rows)
    return [rows[i : i + size] for i in range(0, len(rows), size)]


def compare(days, rng, target=0.42):
    loads = [[rng.random() for _ in range(10_000)] for _ in range(days)]
    layers = [f for load in loads for f in slice_up(load)]
    whole = slice_up([v for load in loads for v in load])
    return opened(layers, target), len(layers), opened(whole, target)


for days in (1, 7, 30):
    before, total, after = compare(days, random.Random(8))
    print(f"{days:>2} loads: opens {before} of {total}; ", end="")
    print(f"with everything re-sorted, opens {after}")
```

After thirty loads the filter opens thirty files where one would be enough. A partition by **arrival date** does not suffer from this, because each load falls into a new folder and never overlaps the others. That is the advantage of splitting by the column that grows with time. For any other column the order must be redone from time to time, and redoing means rewriting. The cost of that upkeep is the subject of [aula:viagem].

## How to read the numbers in this literature
Four cautions apply to almost every chart of "data skipped".

**A skipped block is not saved time.** In Sun's thesis, reading fell five times against the best hand-made layout, and the time with data on disk, between three and four [@sun2017, section 3.7.3]. There is always work that pruning does not touch, such as joins and grouping.

**The past must resemble the future.** Query-guided methods train on one period and are judged on another like it. Yang and colleagues declare this assumption in the problem statement: the next rows follow the distribution of the current ones [@yang2020, section 2.1]. Tsunami, by Ding and colleagues, was designed because its predecessor lost performance with correlated columns and with queries concentrated in one region, situations the authors consider common [@ding2020, section 1].

**Whoever measures often sells.** Snowflake, Databricks and LinkedIn report on their own systems. That does not invalidate the number, and it asks you to repeat the measurement on your own load.

**The opponent matters.** A gain of 1,000 times against "no partition" may be 3 times against a table sorted by date. Always look for the comparison with the effortless layout.

# agora
## Before partitioning, measure the table you have
Every decision in this lesson fits in a list of files with folder and size. Open tables keep that list in the log. Here it is invented: 40 folders, of which one has 900 MB files and the others have tiny ones.

```sql rodar
create table files as
  select range as file, range % 40 as folder,
         case when range % 40 = 0 then 900
              else 3 + range % 5 end as mb
  from range(400);
select count(distinct folder) as folders,
       count(*) as files,
       round(median(mb), 1) as median_mb,
       round(100.0 * count(*) filter (mb < 128) / count(*))
         as pct_small,
       round(100.0 * sum(mb) filter (mb < 128) / sum(mb))
         as pct_of_data
from files;
```

The last two columns must be read together. Almost all the files are small (98%), and they hold only 18% of the data. If the most common query reads the large folder, compacting the others does not speed it up. If it scans everything, there are 390 openings for less than a fifth of the content.

The decision script, in order:

1. How many GB is the whole table? Below 1 TB, the Databricks recommendation is not to partition [@databrickspart2026].
2. Which column appears in the filter of most queries, counted in the history and not from someone's memory?
3. How many values does it have, and how does the data divide among them? Look at the median and the tail.
4. Does the operation need to delete or redo whole blocks by that same column?
5. If the answer to 2 or 3 is poor, sort or cluster instead of partitioning.

## Exercises
::: exercicio How much waiting you pay for
A table has 10,000 files of 0.5 MiB. Use the model of 30 ms of waiting and 20 ms per MiB. Compute the total work to read everything, before and after joining into files read in 16 MiB requests. Then say how much the clock time falls with 100 requests in parallel.
:::
::: solucao
Before: $10{,}000 \times (30 + 0.5 \times 20) = 400{,}000$ ms, or 400 s of work. There are 5,000 MiB in total. After: $5{,}000/16 = 312.5$, that is, 313 requests, with $312.5 \times 30 + 5{,}000 \times 20 \approx 109.4$ s. The work falls 3.7 times. With 100 requests in parallel, if nothing else limits, it falls from about 4 s to about 1.1 s. Parallelism divides both sides by 100 and does not change the ratio. It only hides the waste from whoever watches the clock, and the bill still shows 10,000 requests instead of 313.
:::

::: exercicio Explosion on write
A program with 200 writers writes 2 million rows per load into a table partitioned by day and shop. Each load touches 3 days and 300 shops. Estimate the files created per load and propose two changes.
:::
::: solucao
There are $P = 900$ folders and $n/W = 10{,}000$ rows per writer. The chance that a writer misses a folder is $(1 - 1/900)^{10000} \approx e^{-11.1} \approx 0.000015$. The expected number is practically $200 \times 900 = 180{,}000$ files, with 11 rows each. First change: redistribute by day and shop before writing, which leads to about 900 files. Second: remove the shop from the partition and sort by it within the day, which allows 3 folders with a few files each. The second settles the cause, because 2,200 rows per folder is still very little.
:::

::: exercicio The best number of folders
A query always reads one whole folder. Planning costs $\alpha$ per existing folder, and reading costs $\beta$ per GB. The table has $V$ GB, shared equally among $P$ folders. Find the $P$ that minimises the cost and say what happens to the size of the best folder as the table grows.
:::
::: solucao
The cost is $T(P) = \alpha P + \beta V / P$. The derivative is $\alpha - \beta V / P^2$, which is zero at $P^* = \sqrt{\beta V / \alpha}$. The second derivative, $2 \beta V / P^3$, is positive, so it is a minimum. The ideal folder has $V / P^* = \sqrt{\alpha V / \beta}$ GB. It **grows** with the square root of the table size: four times the data calls for twice the folders, each twice the size.

```python rodar
from math import sqrt


def cost(folders, gb, per_folder_ms, per_gb_ms):
    return folders * per_folder_ms + gb / folders * per_gb_ms


GB, FOLDER, READ = 2000, 2, 400
best = sqrt(GB * READ / FOLDER)
print(f"best number of folders: {best:.0f}")
for folders in (24, 365, 632, 5000, 100_000):
    seconds = cost(folders, GB, FOLDER, READ) / 1000
    print(f"{folders:>7} folders: {seconds:6.1f} s, {GB / folders:7.2f} GB per folder")
```

The minimum is wide. With 365 folders instead of 632, the query takes 2.9 s instead of 2.5 s. Missing by a lot is what costs: 24 folders give 33 s, and a hundred thousand give 200 s. The parameters are invented. The shape of the curve is what you take away.
:::

```svg alt="U-shaped curve: 33 seconds with 24 folders, a minimum of 2.5 seconds with 632 and 200 seconds with one hundred thousand" legenda="Read from left to right. On the left each folder is too large to read; on the right there are too many folders to plan. Logarithmic axes, invented figures."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="16" y="24" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Too few and too many folders both cost</text><path d="M50 40v170h335" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M65 97L72 103L78 110L85 116L92 123L99 129L106 135L113 142L119 148L126 154L133 160L140 165L147 170L154 175L160 179L167 182L174 183L181 184L188 184L195 182L201 179L208 175L215 171L222 166L229 160L236 154L242 148L249 142L256 136L263 130L270 123L277 117L283 110L290 104L297 97L304 91L311 84L318 78L324 71L331 65L338 58L345 52L352 45L359 39" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="65" cy="97" r="6" fill="#facc15"/><text x="76.77732182035169" y="100.76671299981442" fill="#facc15" font-size="15" text-anchor="start">24 folders: 33 s</text><circle cx="181" cy="184" r="6" fill="#facc15"/><text x="181.2588004191556" y="170.15897222157656" fill="#facc15" font-size="15" text-anchor="middle">632: 2.5 s</text><circle cx="362" cy="36" r="6" fill="#facc15"/><text x="349.59999999999997" y="40.11830536652519" fill="#facc15" font-size="15" text-anchor="end">100,000: 200 s</text><text x="385" y="232" fill="#a9b7c6" font-size="15" text-anchor="end">more folders →</text><text x="56" y="54" fill="#a9b7c6" font-size="15" text-anchor="start">more time ↑</text></svg>
```

::: exercicio A filter that prunes little
A column has 40% null values, scattered at random, and the query filters `column = 7`. The files have a thousand rows and are sorted by that column, with nulls at the end. How many files are opened? And if the file summary does not record that it holds only nulls?
:::
::: solucao
With the sort, the 60% of present values are in order and only the files whose range contains 7 are opened, one or a few. The final 40% hold only nulls, and such a file has no minimum and no maximum. If the summary carries the null count and the row count, the engine sees that they are equal and skips. If it does not, the missing summary must be read as "perhaps", and **40% of the files are opened** to find nothing. The general rule comes from the definition: without a true statement that excludes the file, it is opened.
:::

::: exercicio The floor in d columns (qualifying level)
A table has one row for each point of $\{1, \dots, L\}^d$, in $n$ files of $m$ rows, with $nm = L^d$. Prove that, in any layout, the mean number of files opened over all equality filters on one column is at least $n^{1 - 1/d}$. Say when equality holds.
:::
::: solucao
Let $a_{ij}$ be the number of distinct values of column $j$ in file $i$. The rows of the file fit in the product of the sets of values, so $\prod_j a_{ij} \ge m$. By the inequality between arithmetic and geometric means,

$$ \sum_{j=1}^{d} a_{ij} \ge d \left( \prod_j a_{ij} \right)^{1/d} \ge d \, m^{1/d} $$

There are $dL$ filters. File $i$ is opened by $\sum_j a_{ij}$ of them, so the sum of openings is at least $n d m^{1/d}$. With $L = (nm)^{1/d}$, the mean is at least

$$ \frac{n \, d \, m^{1/d}}{d \, (nm)^{1/d}} = n^{1 - 1/d} $$

Both inequalities become equalities when each file is a complete product ($\prod_j a_{ij} = m$) with equal sides ($a_{ij} = m^{1/d}$). That requires $m^{1/d}$ to be a whole number that divides $L$. The interleaved curve meets the conditions when $L = 2^k$ and $m = 2^{dr}$.
:::

::: exercicio Why the best split is NP-hard (qualifying level)
Split $N$ rows into two blocks of size $N/2$ to maximise the sum, over the queries, of the skipped rows. Reduce to this the problem of cutting a hypergraph into two equal halves crossing as few edges as possible, which is NP-hard. The reduction is due to Sun [@sun2017, section 3.4.2]; write your own proof.
:::
::: solucao
Given the hypergraph with $N$ vertices and edges $e_1, \dots, e_k$, create one row per vertex and one query per edge. Query $j$ selects the rows of the vertices in $e_j$. A block is skipped by query $j$ when it holds no vertex of $e_j$.

Fix a division into halves. If $e_j$ fits entirely on one side, the other block is skipped, and the query skips $N/2$ rows. If $e_j$ crosses the cut, no block is skipped. With $c$ crossed edges, the total skipped is $\frac{N}{2}(k - c)$. As $N$ and $k$ are fixed, maximising skipped rows is the same as minimising $c$. The construction is polynomial. An efficient algorithm for splitting tables would solve the hypergraph problem.
:::

## A research plan that fits in six weeks
**Question.** In a real load, how much of the lost pruning comes from lack of order, and how much from queries that do need many rows?

**Why it matters.** Zimmerer and colleagues saw about 27% of queries with a filter and no pruning, and list the two causes without separating them [@zimmerer2025, section 3.3]. Only the first can be fixed.

**Method.** Take a public set of taxi or bus trips and a query history from your team, with no personal data. For each query compute three numbers: files opened in the current layout, files with at least one qualifying row, and the floor $\lceil k/m \rceil$, where $k$ is the number of qualifying rows. The distance between the first and the second is imprecise summaries. Between the second and the third, it is lack of order.

**Threats to validity.** A single data set; queries from a few people; correlated columns, which favour any order. Report per query, not by the mean of the total, and publish the code of the computation.

# lembrar
## Folder or clustering: who defends what
::: debate Fixed boundary against fixed size
**For clustering.** The Databricks documentation, updated in December 2026, recommends clustering for all managed tables and says that most tables under 100 TB need no partitioning [@databrickspart2026]. The argument is the one in this lesson: the fixed boundary creates small folders, and changing the column costs a rewrite.

**For partitioning.** The strongest learned layouts do not abandon it. Sun partitions by month and only then divides within the month, so that each month can be inserted, removed and reorganised on its own [@sun2017, section 3.6]. At LinkedIn, the central load keeps partitions by hour and then by day, with files close to 512 MB, and the small file problem lies in the derived tables [@gruenheid2025, section 2].

**Under which condition each side is right.** The partition wins when the boundary is also a unit of operation, the column has few values, and each value brings a lot of data. Clustering wins when the filter is the only reason, the sizes are uneven, or nobody yet knows how the table will be queried. That last situation is the one of almost every new table.
:::

Notice what unites both sides. Nobody defends partitioning by a column with one value per row, and nobody gives up the per-file summaries.

## What is still open
::: aberto Reorganising with more than one objective
Compaction joins small files. Clustering improves pruning. Both operations rewrite data and compete for the same budget. The AutoComp paper chooses what to compact by a weighted sum of gain and cost, and records as future work treating the objectives without melting them into one number and including clustering in the decision [@gruenheid2025, section 8].

**How to investigate.** Question: with a fixed rewrite budget, when does clustering pay more than compaction? Method: simulate a growing table, with a public query history, and compare policies at the same number of GB rewritten. Threat to validity: the result depends on how fast the queries change, so vary that speed on purpose.
:::

::: aberto Benchmarks that look like real life
TPC-H underestimates pruning, and those who measure real loads are those who can see them. Zimmerer and colleagues ask for benchmarks with more selective filters, joins with small sides and queries with `LIMIT` [@zimmerer2025, section 8.3]. The Redshift fleet study reaches similar criticisms from other data: sizes with a long tail and high query repetition, which the benchmarks lack [@vanrenen2024, sections 4 and 5].

**How to investigate.** Question: which minimal properties must a query generator copy so that the ranking of two layouts is the same as in the real environment? Data: published fleet statistics. Threat: a generator tuned to one company may reproduce its habits.
:::

::: aberto When to learn the layout again
Query-guided methods assume that the future repeats the past. Yang and colleagues say that, in general, no splitting function has a guarantee for data that has not arrived [@yang2020, section 2.1]. A well-founded rule is missing for deciding when the layout has aged enough to pay for a rewrite.

**How to investigate.** Treat it as a sequential decision problem: each day, keep or rewrite. Compare the policy with that of someone who knows the whole future, and measure the ratio of the costs in the worst case.
:::

## What would change this lesson's answer
The recommendation "start without a partition" rests on three facts that may change. The first is having per-file summaries outside the file. If you keep loose Parquet, with no log, the folder is again the only cheap step, and partitioning early makes more sense. The second is the wait per request: if it falls from 30 ms to 1 ms, the break-even size falls from 1.5 MiB to about 50 KiB, and small files stop being frightening on read, although they still weigh on the metadata. The third is the minimum size each platform recommends, a product number, which has changed before and will change again.

What does not depend on a version is the floor. With two independent questions, someone pays $\sqrt{n}$. Designing the layout means choosing who.
