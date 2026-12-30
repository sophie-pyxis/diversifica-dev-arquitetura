# ideia
## A corner of the map that was empty
The first pass said that DuckDB runs inside your program. The two words that define it are worth separating, because they answer different questions.

- **Embedded** says *where* the database runs: it is a library loaded by the program, in the same process. There is no server to install, start or protect, and nothing crosses the network.
- **Analytical** says *what* it was made for: reading many rows of a few columns and summarising them. The lesson [aula:oltp] covers this difference in workload.

Each half already existed. SQLite is embedded and was made to operate: to write and fetch a few rows at a time. Warehouses are analytical and run on a server. Raasveldt and Mühleisen drew this map in 2019 and showed that one cell was missing [@raasveldt2019, p. 1].

```svg alt="A four-cell grid. Inside the program: SQLite to operate and DuckDB, highlighted, to analyse. On a separate server: PostgreSQL to operate and a warehouse to analyse" legenda="The rows say where the database runs; the columns, which workload it was made for. The yellow cell is the one that was empty in 2019."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="160" y="26" fill="#a9b7c6" font-size="16" text-anchor="middle">operate</text><text x="315" y="26" fill="#a9b7c6" font-size="16" text-anchor="middle">analyse</text><text x="8" y="92" fill="#a9b7c6" font-size="15" text-anchor="start">inside the</text><text x="8" y="110" fill="#a9b7c6" font-size="15" text-anchor="start">program</text><text x="8" y="192" fill="#a9b7c6" font-size="15" text-anchor="start">separate</text><text x="8" y="210" fill="#a9b7c6" font-size="15" text-anchor="start">server</text><rect x="88" y="42" width="146" height="92" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="242" y="42" width="150" height="92" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3.5"/><rect x="88" y="144" width="146" height="92" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="242" y="144" width="150" height="92" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="161" y="94" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">SQLite</text><text x="317" y="94" fill="#facc15" font-size="19" text-anchor="middle" font-weight="700">DuckDB</text><text x="161" y="196" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">PostgreSQL</text><text x="317" y="186" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">server</text><text x="317" y="206" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">warehouse</text></svg>
```

::: definicao Embedded analytical database
A system that (1) runs in the process of the program that uses it, with no server; (2) offers SQL with transactions; and (3) stores and processes data by column and in batches, for queries that go through many rows.
:::

The definition is this lesson's own. It condenses the authors' four requirements: efficient analysis without giving up on writes; fast exchange of tables with the program; stability; and being able to go into any environment [@raasveldt2019, p. 2].

The third requirement deserves a pause. A server that crashes brings down the server. An embedded database that crashes brings down **your program**. That is why the authors forbid DuckDB things that are common in other systems, such as ending the process or changing the working directory [@raasveldt2019, p. 2].

### Where it came from
DuckDB was born at a public research institute, CWI, in Amsterdam. The same group had adapted a server database, MonetDB, to run embedded. The adaptation had thousands of users and showed the limits of reusing a system that assumed it owned the machine [@raasveldt2019, p. 1 and 2]. Mark Raasveldt's PhD thesis tells the whole story. It compares three ways of connecting analysis and databases: a connection to a server, code inside the database, and the database inside the program. DuckDB is the closing chapter [@raasveldt2020tese].

The authors are candid about novelty: no component is revolutionary on its own; the merit lies in combining known methods for a use nobody was serving [@raasveldt2019, p. 2].

### The problem behind it all
Why did data scientists avoid databases? The group's diagnosis is that they were rebuilding one in pieces: loose files in folders, scripts to tie them together, no transactions, everything loaded into memory [@raasveldt2020cidr, p. 1].

One cause was measured. In 2017 the same authors asked eight database set-ups for a whole table, with client and server on the same machine. Sending the equivalent CSV down a plain channel took 10.25 seconds. The databases took from 101 to 686 seconds, almost all of it spent converting and transferring the result [@raasveldt2017, p. 1024, table 1]. The bottleneck wasn't the query. It was the way out. A database in the same process doesn't need that door.

## Three ideas that arrive together and aren't the same
People who know DuckDB from querying a file tend to roll three things into one.

| Idea | What it says | Does it exist without the others? |
|---|---|---|
| Embedded engine | the database is a library | yes: SQLite |
| Query in place (*in situ*) | the file is read where it is, with no loading first | yes: external tables in server databases |
| Open format | many programs read the same file | yes: a Parquet file read by pandas |

The second idea is older than DuckDB. In 2011, Idreos and colleagues started from scientists' complaints: why wait hours for a load to find out whether the data is of any interest? [@idreos2011, p. 58]. They noted that Oracle and MySQL already read external files, but reinterpreted the text on every query and offered no indexes or other optimisations over them [@idreos2011, p. 57]. Their proposal was a system that would load, by itself, only the parts being queried.

DuckDB took a more modest path. It reads the file again on every query and leaves the decision to store with you. That decision has a sum behind it, which we will do in "Run it and watch".

## Reading a CSV undoes a piece of writing nobody documented
CSV looks like a format. The most cited standard, RFC 4180, opens by saying something else: it is informational, doesn't define an internet standard, and records that no formal specification exists, which leaves room for many interpretations [@rfc4180, section 2].

Van den Burg, Nazábal and Sutton gave the problem a mathematical shape. Someone had a table $T$. A function $g$ turned each value into text. Another function, $f_\theta$, joined the texts into a file $x$, using a **dialect** $\theta$: the delimiter, the quote character and the escape character. Reading means going back:

$$ T = h^{-1}\bigl(g^{-1}(f_\theta^{-1}(x))\bigr) $$

The $h^{-1}$ on the outside locates the table within the file: it removes titles, comments and total rows [@burg2019, p. 6 and 7 of the open version].

::: definicao Reading CSV as an inverse problem
Given only the file $x$, find the dialect $\theta$, the types $g^{-1}$ and the region of the table $h^{-1}$ that produced it.
:::

The problem is inverse because the answer isn't in the file. Two different tables can produce the same text: was `0042` a code or a number? Is `03/04/2026` in March or April? No reader, however good, recovers information that the writing erased. What it does is bet well. Parquet doesn't have this problem because the writer stores $\theta$ and $g$ inside the file. The lesson [aula:colunar] takes that format apart.

## Neighbours DuckDB is mistaken for
| Neighbour | How it is alike | How it differs |
|---|---|---|
| SQLite | embedded, a single file | made for short transactions, stores by row |
| pandas | analyses in the same process | works step by step, with the table in memory: [aula:pandas] |
| PostgreSQL | the same style of SQL | a server, with many people writing at once |
| Cloud warehouse | analytical workload, SQL | a service with accounts, permissions and separate scaling |

A word of caution about "server". For years, "DuckDB has no server" was a sentence with no footnote. There is now an extension, Quack, that puts a DuckDB process behind a network protocol [@duckconcorrencia]. The use in this lesson is still the embedded one. When you read a comparison, check which mode and which version it is about.

# imagine
## The magnifying glass gets the lightness right and hides four things
The scene gets the main point right: the file stays put, and the answer comes without setting up a storeroom. It misleads in four places.

**The magnifying glass looks at everything again.** You remember the receipts you have read. The engine, in principle, doesn't: the next query rereads and reinterprets the CSV. One question is cheap; a hundred identical questions pay for a hundred readings.

**The magnifying glass guesses.** Before the sum, something decided that `3.5` is a number and that the first line is a header. That decision uses a sample of the box, not the whole box. Most of the accidents in this lesson start there.

**The box can change while you look.** If another program rewrites the file halfway through the query, no DuckDB transaction protects you: the file doesn't belong to it. The lessons [aula:mvcc] and [aula:tabelaaberta] show two ways of solving this.

**There is only one table to work on.** The magnifying glass is in your hand, on your machine. The thesis that presented DuckDB admits that an embedded database shares one drawback with loose files: it wasn't designed for several people, on several machines, working together. In that case it recommends the server [@raasveldt2020tese, p. 133].

# preveja
## The reader's guess follows rules you can predict
Before you look at a single line of the result, answer five questions:
1. What is the delimiter, and does it appear inside any value?
2. Is the first line a header? What in the line says so?
3. Which columns look like numbers and aren't?
4. Which dates have a day below 13?
5. What was written when a value was missing?

::: experimento A common file in Brazil and in much of Europe
The delimiter is a semicolon, and the decimal mark is a comma. Predict the type of each column and the date in the first row.
```sql rodar
COPY (SELECT unnest(['code;price;day',
                     '01310100;1,50;03/04/2026',
                     '69005070;12,00;05/04/2026']) AS line)
  TO 'delivery.csv' (HEADER false, QUOTE '', DELIM '\t');

SELECT code, price, day FROM 'delivery.csv';
SELECT typeof(code) AS code_type, typeof(price) AS price_type,
       typeof(day) AS day_type
FROM 'delivery.csv' LIMIT 1;

SELECT typeof(price) AS type, sum(price) AS total
FROM read_csv('delivery.csv', decimal_separator = ',')
GROUP BY type;
```
:::

The reader got the delimiter right and made three choices worth checking.

- **The code became text.** One of the values starts with a zero, and a leading zero would be lost in a number. It is a good choice.
- **The price became text.** `1,50` isn't a number to a reader that expects a point. `decimal_separator` solves it. A direct sum would give the error in the "Break it on purpose" part.
- **The date became 3 April.** The file doesn't say whether `03/04` is 3 April or 4 March. The documentation publishes the order of preference: when in doubt, day before month [@duckdeteccao]. For a British or Brazilian file, that is right. For one from the United States, it would give a date that is wrong, valid and silent.

The date shows a useful pattern: a single day above 12 in the column would settle the doubt. A file with only the first ten days of the month never settles it.

## Two files that mislead with no error at all
::: experimento Title, total and no header
The first file has two title lines and a total row. The second has no header. Predict the sum of the kilos and how many people appear.
```sql rodar
COPY (SELECT unnest(['Market sales', 'Created on 02/01/2026',
                     '', 'shop,kilos', 'North,5', 'South,7',
                     'Total,12']) AS line)
  TO 'report.csv' (HEADER false, QUOTE '', DELIM '\t');
COPY (SELECT unnest(['Ana,Leeds', 'Rui,Cardiff',
                     'Lia,Derry']) AS line)
  TO 'people.csv' (HEADER false, QUOTE '', DELIM '\t');

SELECT sum(kilos) AS kilos FROM 'report.csv';
SELECT * FROM 'people.csv';
```
:::

The sum came to 24, twice the truth. The reader skipped the title by itself, which is a kind service, and treated `Total` as one more shop. In the second file, Ana became a column name. The documentation warns about it: if every column is text, there is no way to tell the header apart, and the system assumes there is one [@duckdeteccao].

Neither case produced a message. The defence is the same: state `header = false` or the column names, and check the row count against a number that came from outside the file.

## What is known about how often this happens
Three surveys give an order of magnitude.

| Study | Material | Finding |
|---|---|---|
| Döhmen, master's dissertation | 14,844 files from the UK data portal | a reader that follows the RFC to the letter failed on about a quarter [@doehmen2016, p. 77] |
| Van den Burg and colleagues | over 18,000 files from GitHub and the same portal | 39 different dialects [@burg2019, p. 2 of the open version] |
| Vitagliano and colleagues | 3,712 public files | one in four isn't separated by commas [@vitagliano2023, p. 1872] |

These are public files, mostly in English. In Brazil, a dissertation from the Federal University of Campina Grande assessed the portals of federal universities and found CSV to be the predominant format [@pereira2023, abstract]. It classified the format, not the quality of each file. In this search we didn't find a Brazilian survey of dialects, decimal commas or encodings. If your organisation has a thousand files in a folder, you can do the first one; the "Now it's your turn" part has the plan.

We also didn't find a study that asks people to predict the type the reader will choose. What exists is about programs failing, not about intuition.

# rodar
## How many queries pay for the conversion
The query in the lesson read the CSV and then converted it. Was it worth it? That depends on how many times you are going to ask.

Call $L$ the cost of reading and interpreting the whole CSV, $C$ the cost of writing the Parquet file and $p$ the cost of a query on Parquet. For $n$ queries:

$$ \text{CSV}: \; nL \qquad\qquad \text{convert}: \; L + C + np $$

The conversion also has to read the CSV once, which is why $L$ appears on both sides. Converting pays off when

$$ n > \frac{L + C}{L - p} $$

If $p$ and $C$ are small next to $L$, the threshold sits a little above 1: by the second query the conversion has paid for itself. If the query uses every column and almost every row, $p$ gets close to $L$, and the threshold grows.

::: experimento How much each query needs to read
Counting seconds gives a different number on each machine. Counting bytes doesn't. There are 400,000 made-up rows and four columns; the query uses two.
```sql rodar
SET threads = 1;
COPY (SELECT i AS id, i % 7 AS shop,
             (i * 7919) % 100003 AS amount,
             'note ' || (i * 31 % 9973) AS remark
      FROM range(400000) AS r(i)) TO 'v.csv';
COPY (SELECT * FROM 'v.csv') TO 'v.parquet';

SELECT round(size / 1e6, 1) AS csv_mb FROM read_blob('v.csv');
SELECT round(sum(total_compressed_size) / 1e6, 1) AS parquet_mb,
       round(sum(total_compressed_size)
             FILTER (WHERE path_in_schema IN ('shop', 'amount'))
             / 1e6, 1) AS two_columns_mb
FROM parquet_metadata('v.parquet');

SELECT count(*) AS different FROM (
  SELECT shop, sum(amount) FROM 'v.csv' GROUP BY shop
  EXCEPT
  SELECT shop, sum(amount) FROM 'v.parquet' GROUP BY shop);
```
:::

The CSV is 9.8 MB, and every query goes through all 9.8. The Parquet file is 4.5 MB, and the query needs 1.9. The answers are the same: zero different rows. That equality test is part of the conversion, not a luxury.

The volume read is only one share of the cost. There is also the interpreting: finding each comma and turning `50234` into a number. Mühlbauer and colleagues argue that, with fast memory and networks, the bottleneck in loading CSV stops being the disk and becomes this work by the processor [@muehlbauer2013, p. 1702].

### What about loading it into a table?
There is a third path: `CREATE TABLE t AS SELECT * FROM 'v.parquet'`. The documentation measured the queries of a well-known test, TPC-H, at about 30 GB. On Parquet they were from 1.1 to 4.1 times slower than on DuckDB's own format, with a median of 2.8 [@duckformatos]. The reason given is that the native format keeps statistics that help to choose the join order. It is the maker's own measurement, on one workload; treat it as an indication.

| Situation | Path |
|---|---|
| one question and that's it | query the file |
| many questions, many programs reading | convert to Parquet |
| many joins, a single program | load into a table |

## Why the engine works in batches of 2,048
The `sum(kilos)` in the lesson looks like a loop adding one number at a time. The classic way of building databases did almost that: each operator asked the previous one for *one row*. The trouble is what surrounds the sum. A function call costs dozens of processor cycles; adding two numbers costs less than a handful.

Boncz, Zukowski and Nes measured the waste in 2005. On the same machine and the same query, the MySQL of the day took 26.6 seconds, a program written by hand took 0.22, and the engine they were proposing, 0.50 [@boncz2005, p. 4, table 1].

Their proposal, which DuckDB adopts, is to pass **vectors**: small pieces of a column.

```svg alt="Three bands: twelve small separate squares, three medium blocks and a single long block" legenda="Each rectangle is one function call. The vector pays for few calls and still fits in the processor's fast memory."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="14" y="32" fill="#fb8b8b" font-size="17" text-anchor="start" font-weight="700">One row</text><text x="386" y="32" fill="#a9b7c6" font-size="15" text-anchor="end">lots of talk</text><rect x="14" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="45" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="76" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="107" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="138" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="169" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="200" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="231" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="262" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="293" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="324" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="355" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="14" y="88" fill="#e6edf3" font-size="15" text-anchor="start">one call for each value</text><text x="14" y="120" fill="#34d399" font-size="17" text-anchor="start" font-weight="700">One vector</text><text x="386" y="120" fill="#a9b7c6" font-size="15" text-anchor="end">fits in the cache</text><rect x="14" y="134" width="112" height="24" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="140" y="134" width="112" height="24" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="266" y="134" width="112" height="24" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="14" y="176" fill="#e6edf3" font-size="15" text-anchor="start">one call for 2,048 values</text><text x="14" y="208" fill="#6aaeff" font-size="17" text-anchor="start" font-weight="700">The whole column</text><text x="386" y="208" fill="#a9b7c6" font-size="15" text-anchor="end">little talk</text><rect x="14" y="222" width="372" height="24" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="14" y="264" fill="#e6edf3" font-size="15" text-anchor="start">one call, and the result goes to RAM</text></svg>
```

A small model explains the shape of the curve. Let $o$ be the fixed cost of a call, $u$ the useful work per value, $v$ the batch size and $m(v)$ the penalty for fetching data from outside the cache, the processor's small, fast memory:

$$ c(v) = \frac{o}{v} + u + m(v), \qquad m(v) = 0 \text{ while the batch fits in the cache} $$

The first term falls as $v$ grows. The last one appears when $v$ outgrows the cache. The optimum is in the middle, and it is a wide valley.

::: experimento The valley of the batch
The costs are made up: 20 cycles per call, 2 per value and a penalty of 6 outside the cache. What matters is the shape.
```python rodar
def cost(n, v, fixed=20, useful=2, cache=8192, penalty=6):
    calls = -(-n // v)
    per_value = useful + (penalty if v > cache else 0)
    return (calls * fixed + n * per_value) / n


n = 1_048_576
for v in (1, 16, 128, 1024, 2048, 8192, 65536, n):
    print(f"batch {v:>8}: {cost(n, v):6.2f} cycles per value")
```
:::

The model reproduces the shape of what was measured. In TPC-H query 1, any vector between 128 and 8,000 values worked well, with the best near a thousand; above that, the data no longer fitted in the cache and the time went up again [@boncz2005, p. 11]. Żukowski's thesis develops the analysis and states the rule from both sides: vectors as large as possible to dilute the calls, and small enough to fit in the cache [@zukowski2009, p. 74]. DuckDB uses 2,048 values by default [@duckvetor]; in 2019 it used 1,024 [@raasveldt2019, p. 3].

::: debate Vectors or generated code?
There is another way out of row-at-a-time: generate, for each query, a made-to-measure program and compile it. Kersten and colleagues built both ways in the same test system, with the same algorithms. The result surprised them: for analysis, performance is similar. Compiled code wins on heavy arithmetic; vectors win when the time goes into waiting for memory, as in large joins [@kersten2018, p. 2220]. DuckDB chose vectors for a different reason: an embedded compiler would be a huge dependency for a library that has to run anywhere [@raasveldt2019, p. 3]. The decision was about portability, not speed.
:::

## Using every core without agreeing in advance
The `GROUP BY` in the lesson runs in an instant with three rows. With a hundred million, DuckDB splits the work between the cores. The idea comes from Leis and colleagues: instead of cutting the table into equal parts at the start, the workers take small **morsels** from a queue and come back for more [@leis2014, p. 744]. Whoever gets a hard morsel takes fewer of them, and nobody sits waiting. They found a good balance with about 100,000 rows per morsel [@leis2014, p. 746].

In DuckDB the morsel is the **row group**, 122,880 rows by default, and the consequence is practical: to keep $k$ cores busy, the query has to read at least $k$ groups [@duckajuste]. A Parquet file with a single group, however large, is read by a single core [@duckformatos]. A table of 50,000 rows doesn't get faster with 16 cores.

# linhas
## Line 2: choosing the delimiter means scoring each guess
A file in place of a table sets off three decisions, in this order: dialect, types and header [@duckdeteccao]. The first has a method you can redo by hand.

DuckDB tries to read the sample with each candidate delimiter (comma, vertical bar, semicolon and tab) and keeps the one that gives the same number of columns on every row and, among those, the one that gives the most columns [@duckdeteccao].

Van den Burg and colleagues use the same intuition with a score. For a dialect $\theta$, the reading produces $K$ distinct row shapes. Shape $k$ has $L_k$ cells and appears $N_k$ times. The shape score and the final score are [@burg2019, p. 7 to 9 of the open version]:

$$ P(\theta) = \frac{1}{K} \sum_{k=1}^{K} N_k \, \frac{L_k - 1}{L_k}, \qquad Q(\theta) = P(\theta) \cdot T(\theta) $$

$T$ is the fraction of cells that look like a known type: a number, a date, an empty cell. Each piece of the formula punishes one mistake. Dividing by $K$ punishes rows of varying sizes. The factor $(L_k - 1)/L_k$ is zero when there is only one column, that is, when the delimiter didn't even appear. $T$ breaks the tie when two delimiters give equally regular tables.

::: experimento Redo the example in the paper
The five lines are the example in the authors' figure 2, with a decimal comma and a semicolon as delimiter. The three dialects tested are comma, semicolon, and semicolon with quotes. The type recogniser is a short version of our own.
```python rodar
import re

lines = [
    "7,5; Mon, Jan 12;6,40",
    "100; Fri, Mar 21;8,23",
    "8,2; Thu, Sep 17;2,71",
    "538,0;;7,26",
    '"N/A"; Wed, Oct 4;6,93',
]
known = re.compile(r"\d+([.,]\d+)?|N/A|")


def score(delimiter, quote):
    table = [
        [c.strip().strip(quote) if quote else c.strip() for c in x.split(delimiter)] for x in lines
    ]
    widths = [len(x) for x in table]
    shapes = set(widths)
    shape = sum(widths.count(k) * (k - 1) / k for k in shapes)
    shape /= len(shapes)
    cells = [c for x in table for c in x]
    kind = sum(bool(known.fullmatch(c)) for c in cells)
    kind /= len(cells)
    return shape, kind, shape * kind


for delimiter, quote in ((",", ""), (";", ""), (";", '"')):
    f, t, q = score(delimiter, quote)
    print(f"{delimiter} {quote or '-'}  {f:.4f} {t:.4f} {q:.4f}")
```
:::

The three final scores are the published ones: 0.8235, 2.2222 and 2.4444 [@burg2019, p. 9 of the open version]. The last difference comes from one cell: `N/A` is a known type, and `"N/A"`, with the quotes, isn't.

How good is the method? On the GitHub test set it got 93.76% of the dialects right; the detector in Python's standard library, 85.66%. On the British portal, 99.68% against 90.84% [@burg2019, p. 14 of the open version]. Those are hits on the *dialect*. Types and headers weren't part of that count.

## Line 2 again: the sample decides the type, and the rest obeys
After the dialect comes the type. DuckDB examines 20,480 rows by default. In an ordinary file it takes stretches from different places; in a compressed one it can look only at the beginning [@duckdeteccao]. For each column it rules out the types that fail and keeps the preferred one among those left.

The honest question is: what is the chance that the sample misses the value that would change the decision?

::: teorema The chance of missing the rare values
A file has $N$ rows, of which $k$ are odd. A sample of $s$ rows is drawn without repetition. The probability that it contains no odd row is

$$ \Pr[\text{none}] = \prod_{i=0}^{k-1} \frac{N - s - i}{N - i} \;\le\; \left(1 - \frac{s}{N}\right)^{k} $$
:::

::: demonstracao
Switch the point of view: fix the sample and hand out the $k$ odd rows, one at a time, among the positions in the file. The first lands outside the sample with probability $(N-s)/N$. Given that the first $i$ landed outside, $N - i$ free positions remain, of which $N - s - i$ are outside. Multiplying gives the product. For the bound, each factor is

$$ \frac{N - s - i}{N - i} = 1 - \frac{s}{N - i} \;\le\; 1 - \frac{s}{N}, $$

because $N - i \le N$. There are $k$ factors.
:::

With a million rows and the default sample, one odd row slips through 98% of the time, ten slip through 81% of the time and fifty, 36%. It takes 145 odd rows for the chance of seeing at least one to reach 95%. Exercise 4 redoes the sum.

The assumption of a random draw is generous. DuckDB reads contiguous stretches, and defects in files tend to come together: a week with a broken device, a month from another system. Clustered values slip through more often than the theorem says.

### When the sample gets it wrong, there isn't always a message
The "Break it on purpose" part showed an error that speaks up. It appeared only because `n/a` doesn't convert to a number. What happens when the rare value **does convert**?

::: experimento The rare value that changes without a word
There are 200,000 four-digit codes. One row has `3.6` and another has `0042`. Nothing was configured: this is the default reading. Predict the type and the two smallest values.
```sql rodar
COPY (SELECT CASE WHEN i = 150000 THEN '3.6'
                  WHEN i = 199999 THEN '0042'
                  ELSE (1000 + i % 9000)::VARCHAR END AS code
      FROM range(200000) AS r(i)) TO 'codes.csv' (QUOTE '');

SELECT typeof(code) AS type, count(*) AS row_count
FROM 'codes.csv' GROUP BY type;

SELECT code FROM 'codes.csv' ORDER BY code LIMIT 2;

SELECT code, typeof(code) AS type
FROM read_csv('codes.csv', all_varchar = true)
WHERE length(code) <> 4 OR code LIKE '0%'
ORDER BY code;
```
:::

The column became `BIGINT`, a whole number. The `3.6` became 4, and the `0042` became 42. There was no error, no warning and no lost row. Only the last query, which reads everything as text, shows what was in the file. This is a result of ours, measured on version 2.0.1; another version may behave differently, and that is why the test is worth more than the sentence.

```svg alt="A bar stands for the file. Four green stretches were read in the sample and a yellow line, holding 3.6, fell outside them. The column becomes BIGINT and 3.6 becomes 4" legenda="Read from top to bottom. The green stretches decide the type; the yellow line, which nobody looked at, is converted to it."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="14" y="26" fill="#a9b7c6" font-size="16" text-anchor="start">200,000 rows in the file</text><rect x="14" y="40" width="372" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="30" y="42" width="26" height="36" fill="#34d399" opacity=".55"/><rect x="120" y="42" width="26" height="36" fill="#34d399" opacity=".55"/><rect x="215" y="42" width="26" height="36" fill="#34d399" opacity=".55"/><rect x="300" y="42" width="26" height="36" fill="#34d399" opacity=".55"/><path d="M178 34V86" stroke="#facc15" stroke-width="5"/><text x="178" y="108" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">3.6</text><text x="14" y="108" fill="#34d399" font-size="15" text-anchor="start">read in the sample</text><path d="M200 122V150" stroke="#a9b7c6" stroke-width="2.5"/><path d="M193 148h14l-7 12z" fill="#a9b7c6"/><rect x="60" y="166" width="280" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="190" fill="#e6edf3" font-size="16" text-anchor="middle">whole numbers only: BIGINT</text><path d="M200 204V226" stroke="#a9b7c6" stroke-width="2.5"/><path d="M193 224h14l-7 12z" fill="#a9b7c6"/><rect x="60" y="242" width="280" height="36" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="266" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">3.6 becomes 4, no warning</text></svg>
```

Compare this with the start of this lesson's prediction part. Had `0042` been in the sample, the column would have become text, like the code there. The same value, in the same file, is preserved or destroyed depending on where it sits.

Three defences, from strongest to weakest:
1. **State the schema** with `columns` or `types`. The guess no longer exists. A decimal value in a column declared `DECIMAL` is kept; so is a code declared `VARCHAR`.
2. **Sample everything** with `sample_size = -1`. It costs one more reading and solves both cases above.
3. **Read as text and convert later**, with `all_varchar = true` and `TRY_CAST`, counting how many conversions failed.

The general lesson agrees with Vitagliano and colleagues. Testing 16 systems with 2,289 files damaged on purpose, they saw that the most tolerant ones load almost everything and hardly ever say what they changed, and they recommend that systems warn people [@vitagliano2023, p. 1879]. DuckDB wasn't among those tested.

## Line 3: grouping more than fits in memory
`GROUP BY` has to see the last row before it returns the first: the next row may belong to a group that already exists. Operators like this are called **blocking**, and joins, sorts and windows are blocking too [@duckajuste]. With few groups, the auxiliary table is small. With one group per customer, it can be larger than the memory.

The classic way out is to separate before grouping.

```svg alt="The input, with rows of four colours, is split into four parts, one per colour. Only one part at a time takes up memory" legenda="From left to right: split by key, store on disk, group one part at a time. The colours are ranges of the hash value."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><rect x="10" y="60" width="86" height="140" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="53" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">input</text><rect x="22" y="70" width="62" height="10" fill="#6aaeff"/><rect x="22" y="85" width="62" height="10" fill="#34d399"/><rect x="22" y="100" width="62" height="10" fill="#f472b6"/><rect x="22" y="115" width="62" height="10" fill="#facc15"/><rect x="22" y="130" width="62" height="10" fill="#6aaeff"/><rect x="22" y="145" width="62" height="10" fill="#34d399"/><rect x="22" y="160" width="62" height="10" fill="#f472b6"/><rect x="22" y="175" width="62" height="10" fill="#facc15"/><text x="200" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">parts on disk</text><text x="334" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">memory</text><rect x="154" y="60" width="92" height="30" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><path d="M98 130L150 75" stroke="#a9b7c6" stroke-width="1.8"/><rect x="164" y="67" width="30" height="16" fill="#6aaeff"/><rect x="200" y="67" width="30" height="16" fill="#6aaeff"/><rect x="154" y="97" width="92" height="30" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><path d="M98 130L150 112" stroke="#a9b7c6" stroke-width="1.8"/><rect x="164" y="104" width="30" height="16" fill="#34d399"/><rect x="200" y="104" width="30" height="16" fill="#34d399"/><rect x="154" y="134" width="92" height="30" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2"/><path d="M98 130L150 149" stroke="#a9b7c6" stroke-width="1.8"/><rect x="164" y="141" width="30" height="16" fill="#f472b6"/><rect x="200" y="141" width="30" height="16" fill="#f472b6"/><rect x="154" y="171" width="92" height="30" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><path d="M98 130L150 186" stroke="#a9b7c6" stroke-width="1.8"/><rect x="164" y="178" width="30" height="16" fill="#facc15"/><rect x="200" y="178" width="30" height="16" fill="#facc15"/><rect x="290" y="97" width="92" height="66" rx="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><rect x="304" y="122" width="64" height="16" fill="#34d399"/><path d="M248 112L284 126" stroke="#34d399" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M98 130L150 112L200 112L284 126"/></circle><text x="200" y="230" fill="#a9b7c6" font-size="15" text-anchor="middle">each key always lands in the same part</text><text x="334" y="186" fill="#34d399" font-size="15" text-anchor="middle">one at a time</text></svg>
```

::: teorema Two passes handle about M² pages
The memory holds $M$ pages. A first pass separates the rows into parts by a hash function of the key and writes each part to disk; the second groups one part at a time. If the parts come out the same size, the method handles an input whose distinct groups take up to $M(M-1)$ pages.
:::

::: demonstracao
In the first pass, one page receives the input and each part needs at least one output page. At most $M - 1$ parts fit. Rows with the same key have the same hash value and land in the same part, so no group is split and each part can be grouped by itself. In the second pass, the groups of one part have to fit in $M$ pages. With $M - 1$ equal parts, the total is $M(M-1)$.
:::

The number is larger than it looks. With 1 GB of memory and pages of 256 kB, $M = 4{,}096$, and $M(M-1)$ pages are about 4 TB of groups. Kuiper, Boncz and Mühleisen cite the square-of-memory limit for hybrid methods and note that it is enough for many uses [@kuiper2024, p. 2]. The fragile assumption is "parts of the same size": the hash function separates different keys, but it doesn't split a single key.

::: experimento With and without somewhere to spill
There are three million groups and 30 MB of memory. The first run forbids the disk; the second allows it.
```python rodar
import duckdb

query = """SELECT count(*) FROM (
  SELECT i, count(*) FROM range(3000000) AS r(i) GROUP BY i)"""

for folder in ("", "spill"):
    db = duckdb.connect()
    db.execute("SET threads = 1")
    db.execute("SET memory_limit = '30MB'")
    db.execute(f"SET temp_directory = '{folder}'")
    try:
        print(repr(folder), db.execute(query).fetchone()[0])
    except duckdb.OutOfMemoryException:
        print(repr(folder), "out of memory")
```
:::

The same request fails or finishes depending on whether there is a folder for the overflow. The second case is slower, and the research question was *how much* slower. Many systems switch algorithm when memory runs out and fall off a cliff: one more row multiplies the time. The DuckDB group brought the memory for data and for intermediate results under a single manager, which sends to disk only what didn't fit [@kuiper2024, p. 1 to 3]. On a machine with 32 GB, with input equivalent to 97 GB of CSV, it was the only one of the four systems to complete every query in the heavier version of the test [@kuiper2024, p. 8 and 12].

Read the rest of their table too. With small inputs, two of the other systems were faster on average. At the largest size, ClickHouse took between a third and a half of DuckDB's time on three groupings and aborted another eight [@kuiper2024, p. 11, table III]. The paper shows robustness, not top speed. The documentation still warns that a query with several blocking operators may run out of memory [@duckajuste].

## Lines 8 and 9: the engine reads only what the question uses
The last query in the lesson counts rows and looks at one column. DuckDB pushes two pieces of information down into the reading: **which columns** (projection) and **which rows** (filter).

::: experimento What the plan tells the scan to read
The program prints, from the execution plan, only the lines of the scan step.
```python rodar
import duckdb

db = duckdb.connect()
db.execute("""COPY (SELECT i AS id, i % 7 AS shop,
  i % 90 AS amount FROM range(9000) AS r(i)) TO 'v.parquet'""")


def scan(sql):
    plan = db.execute("EXPLAIN " + sql).fetchone()[1]
    inside = False
    for line in plan.splitlines():
        inside = inside or "Scan" in line
        text = line.strip("│╭╰─╮╯ ")
        field = text.partition(":")[0]
        if inside and field in ("Projections", "Filters"):
            print("  ", text)


for sql in (
    "SELECT id, shop FROM 'v.parquet'",
    "SELECT sum(amount) FROM 'v.parquet' WHERE shop = 3",
    "SELECT count(*) FROM 'v.parquet'",
):
    print(sql)
    scan(sql)
```
:::

The second query uses `shop` only to filter. The scan receives the filter and returns only `amount`. The third asks for no column at all: the number of rows is written in the Parquet file itself. The lesson [aula:indice] teaches you to read the whole plan, and [aula:colunar] shows how the minimum and maximum of each group let the engine skip pieces of the file.

Keep the sentence "it reads only what the question uses". It is the reason DuckDB is fast. In the next part it will also be the reason two queries on the same file disagree about how many rows it has.

# quebre
## Skipping bad rows changes the count depending on the question
Faced with a damaged file, the tempting way out is `ignore_errors = true`: throw away whatever can't be read. See what it does to a plain question: how many rows are there?

::: experimento One file, two counts
There are 3,000 rows, and one of them has `n/a` as its weight. The first three queries count rows. The last one shows what was rejected.
```sql rodar
COPY (SELECT i AS id, CASE WHEN i = 2501 THEN 'n/a'
                      ELSE (i % 7)::VARCHAR END AS weight
      FROM range(1, 3001) AS r(i)) TO 'weights.csv';

SELECT count(*) AS row_count
FROM read_csv('weights.csv', types = {'weight': 'BIGINT'},
              ignore_errors = true);

SELECT count(*) AS row_count, sum(weight) AS total
FROM read_csv('weights.csv', types = {'weight': 'BIGINT'},
              ignore_errors = true);

SELECT count(*) AS row_count, sum(weight) AS total
FROM read_csv('weights.csv', types = {'weight': 'BIGINT'},
              store_rejects = true);
SELECT line, column_name, csv_line FROM reject_errors;
```
:::

The first query answered 3,000 and the second, 2,999. Both used the same options. The difference is that only the second read the `weight` column; without reading the column, the conversion doesn't happen, and the row has no defect. The documentation describes this effect of projection [@duckdefeitos].

The possible damage is subtle. A test that checks only `count(*)` passes the file. The report, which sums the weight, loses a row. The two disagree, and each looks right on its own.

Prefer `store_rejects = true`. The result is the same, and the rejected rows are kept in a table, with the line number and the original text. It makes room for the missing rule: *accept up to so many rejections; above that, stop*. The lesson [aula:gate] discusses when to stop.

::: exemplo A published case
Van den Burg and colleagues examined a research parser that had reported high accuracy on 15,000 files. On several of them, the parser finished without an error and quietly dropped rows [@burg2019, p. 5 of the open version]. The accuracy measured "managed to read it", not "read what was there". When you assess any load, ask which of the two was measured.
:::

## Many files, one schema: the first one rules
The challenge in the lesson joined files with `*`. It worked because they were alike. When the source gains a column, what happens?

::: experimento The month the new column vanished
The second file has its columns in another order and one extra. Predict the columns in each result.
```sql rodar
COPY (SELECT 'North' AS shop, 5 AS kilos) TO 'month_1.csv';
COPY (SELECT 7 AS kilos, 'South' AS shop, 'hills' AS origin)
  TO 'month_2.csv';

SELECT * FROM 'month_*.csv' ORDER BY shop;

SELECT * FROM read_csv('month_*.csv', union_by_name = true)
ORDER BY shop;
```
:::

In the default reading, the `origin` column vanished without a warning. DuckDB uses the schema of the first file and matches the columns of the others by name; whatever the first one doesn't have is dropped [@duckesquemas]. With `union_by_name = true` the column appears, and the old month gets `NULL`.

Notice what "the first" means: the alphabetical order of the names. Adding a file called `month_0.csv` can change the columns of the whole result. That is one reason to treat the schema as an agreement, not a discovery: see [aula:evolucao] and [aula:contrato].

## Reading any file is a power SQL has gained
In a server database, whoever writes SQL reaches the tables their permissions allow. In DuckDB, they reach **the files your program can reach**. The documentation asks people to treat SQL the way they treat code in Python or bash, and points out that it can list folders, read files and access the network [@duckseguranca].

A dashboard that accepts a typed filter and pastes it into the query no longer has only the old injection problem. An attacker can ask for `FROM read_text('/path/to/the/password')`.

::: experimento Close the door before you accept questions
Both options are applied after the data is ready. The second stops anyone undoing the first.
```sql rodar falha
COPY (SELECT 'salt' AS product, 2 AS price) TO 'secret.csv';
SET enable_external_access = false;
SET lock_configuration = true;
SELECT * FROM 'secret.csv';
```
:::

The documentation itself limits the promise: these options are one more layer, and don't replace isolating the process in a container or under a user with no privileges [@duckseguranca]. Never paste a user's text into SQL. Use parameters for values and a closed list for file names.

Loose files also carry a risk with no attack at all: the copy. A CSV with personal data on five analysts' machines is five processing activities, with five retention periods. The lesson [aula:lgpd] covers this.

## Five minutes on a laptop, three weeks in the queue
The same power that worries those who look after security is what lets someone answer a question before lunch. A network of museums lived through both sides in one week. The network, the people and the numbers in this scene are fictional.

Ícaro plans school visits and needed to know on which day the museum fills up. He asked Marlene's team, who look after the official database with two other people. The answer: three weeks. A colleague at the door passed him the CSV from the turnstiles. In five minutes, on his own laptop, Ícaro had the count, and sent it to the directors: 1,240 entries on Tuesday. The official dashboard said 1,180.

```sql rodar
COPY (SELECT i AS entry,
             CASE WHEN i <= 60 THEN 'staff'
                  ELSE 'public' END AS badge
      FROM range(1, 1241) AS r(i)) TO 'turnstile.csv';

SELECT count(*) AS all_entries,
       count(*) FILTER (WHERE badge = 'public') AS public
FROM 'turnstile.csv';
```

Both numbers come out of the same file. Sixty entries were people who work there. Marlene knew that rule, and it was written neither in the file nor on the dashboard. DuckDB added up correctly what it was given.

The directors asked which of the two counted, and the conversation turned sour. Marlene said that "anyone with a file thinks they're an analyst". Ícaro said that she "sits on the data". Look again with the simplest explanation. Marlene serves eleven departments, and the year before a provisional number ended up in the newspaper with her name on it. Ícaro had a coach for forty children to book by Friday. Each called the other's lack of time a fault of character.

The third person was missing. Túlio, who looks after data protection, asked what else was in the CSV. It had the names of people who bought online. It was on Ícaro's laptop, in the colleague's email and in the drafts folder. Nobody had meant any harm, and that does not make the problem smaller. Túlio did not argue about counting: he asked for the copies to be deleted that day and recorded what had happened, as his job requires.

### Neither ban it nor pretend not to have seen
| Path | In favour | The price |
|---|---|---|
| Ban queries outside the official database | a single source, and personal data protected | eleven departments go back to the queue, and some of them carry on in hiding |
| Let everyone keep their own file | quick answers | three counts per meeting and visitors' names on several laptops |
| Marlene's team publishes a Parquet file every night, without names, with the `badge` column explained; whatever comes out of it is marked "draft" until one of them checks it | the quick question moves, and the rule travels with the data | two hours a week from people who already have no time, and Ícaro loses the detail by person |

They chose the third. To find the two hours, the directors took away from the team a monthly report nobody had opened since March. Without that trade, the agreement would be one more request on top of Marlene, and would last a month. Ícaro redid the sum, corrected the email he had sent and wrote underneath where the file came from and the rule about staff. A difference of 60 entries did not change the busiest day. He said that too, because it was what the directors needed to know.

The word "draft" has a limit. It protects the number for as long as people read it. If the directors decide on drafts every week, the check has become decoration, and it is time to revisit the agreement.

### People who analyse depend on people who keep
Sean Kandel and colleagues interviewed 35 analysts from 25 organisations. For 17, finding the right data took a great deal of time, and they ended up asking colleagues, because the documentation was stale or missing. In some places someone had to grant permission, and at times that person had already left [@kandel2012, p. 2921]. Twelve depended on the IT team to write the query and hand them the file [@kandel2012, p. 2919]. And what people shared least were the programs with which each one processed the data [@kandel2012, p. 2920].

The scene has all of this: the queue, the knowledge that lives in one person and the sum nobody else sees. The study is from 2012, and most of the people interviewed were based in Northern California. It describes a pattern, and does not measure how many organisations have it. Nor does it prove that publishing files solves the problem. That bet belongs to the scene.

::: exercicio Two numbers in the same meeting
You analysed a CSV on your computer and found 860 appointments in May. The clinic's official dashboard says 790, and the person responsible for it is in the meeting. The manager asks: "which one is right?". Write what you answer on the spot, in up to four sentences, and what you do before the end of the day.
:::
::: solucao
On the spot: "I don't know yet. Mine comes from the reception file, with every row for May; the official one may have a rule I don't know about, such as leaving out follow-up visits. I suggest using 790 today, and Cleide and I will bring the difference, explained, by 10 am tomorrow. Cleide, do you know of any case the dashboard leaves out?"

Before the end of the day: compare the two lists by identifier, find the 70, write the rule next to the number and delete the local copy if it holds patient data.

**Marking, from 0 to 5.** Admits not knowing, without backing down or attacking (1). Says where your own number comes from (1). Chooses one to use now, with a reason and a deadline (1). Treats the person responsible as someone who may know the rule (1). Takes care of the personal data on your machine (1).
:::

**One step up.** A principal designs the paved path: one place to read from, without personal data, with the rule written down, so that the quick way is also the right way. A director reads the three-week queue as the main piece of news. If eleven departments depend on three people, the loose files are the symptom, and banning them only hides how many are waiting.

## Two processes, one database file
If you store tables in a `.db` file, only one process at a time can open it for writing.

::: experimento Whoever got there first
The program opens the database and, without closing it, starts a second program that tries the same.
```python rodar
import subprocess
import sys

import duckdb

owner = duckdb.connect("shop.db")
owner.execute("CREATE TABLE sale AS SELECT 1 AS id")

other = """
import duckdb
try:
    duckdb.connect("shop.db")
    print("got in")
except duckdb.IOException as error:
    print("refused:", str(error)[:37])
"""


def attempt():
    r = subprocess.run([sys.executable, "-c", other], capture_output=True, text=True)
    print(r.stdout.strip())


attempt()
owner.close()
attempt()
```
:::

The full rule has three parts. Within one process, several threads can write, and the second to touch the same row gets a conflict error. Several processes can open the file if all of them are read-only. For writes from several processes, the documentation points to the Quack protocol or the DuckLake format [@duckconcorrencia].

The typical mistake is the forgotten notebook: one left open holds the file, and the overnight job fails. The message talks about a lock, and the cause is a browser tab.

## A sum of decimals depends on the order, and the order isn't guaranteed
::: experimento The same three numbers, two sums
```sql rodar
SELECT sum(x) AS first_order
FROM (VALUES (1e16), (1.0), (-1e16)) AS t(x);
SELECT sum(x) AS second_order
FROM (VALUES (1e16), (-1e16), (1.0)) AS t(x);

SELECT sum(0.1) = 100000 AS with_decimal,
       sum(0.1::DOUBLE) = 100000 AS with_double
FROM range(1000000);
```
:::

`DOUBLE` keeps about 16 digits. Adding 1 to ten quadrillion doesn't change the stored number, and the 1 is lost or not depending on the order. With several cores, the order of the terms varies from one run to the next, and the documentation lists this variation among the expected behaviours [@duckvariacao].

For money, use `DECIMAL`, as in the `with_decimal` column. For measurements, compare with a tolerance, not with equality.

## How a speed comparison misleads
"DuckDB is X times faster than Y" is a common sentence. Before you repeat it, meet an experiment about experiments, written in part by DuckDB's creators. They measured the same query and concluded that MariaDB was slower than PostgreSQL, which was slower than SQLite, which was slower than MariaDB. The contradiction had an undisclosed cause: in one of the MariaDB measurements, the columns were `DOUBLE` instead of `DECIMAL`, which the rules of the test allow [@raasveldt2018, p. 3].

Their list of pitfalls makes a reading guide [@raasveldt2018, p. 3 to 5]:

| Question | Why it matters |
|---|---|
| Do both do the same work? | a made-to-measure program beats a full database because it checks nothing |
| Were both well configured? | authors know their own system better |
| First run or repeated? | the operating system keeps the file in memory |
| Was the preparation counted? | converting and indexing cost time too |
| Were the answers compared? | a wrong program can be very fast |

There is also the comparison that is missing. McSherry, Isard and Murray compared distributed graph systems, with times published at prestigious conferences, with a single-threaded program on a laptop. Several systems, with 128 cores, lost [@mcsherry2015, p. 2 and 3]. They gave the measure a name: **COST**, the configuration from which the big system beats a competent program on a single core.

::: limite How far the single-machine argument goes
The study by McSherry and colleagues is about graphs that fit on a 2014 laptop, and the authors admit that the comparison isn't perfect and that a distributed system can offer other things, such as availability and integration [@mcsherry2015, p. 1 and 5]. It doesn't prove that clusters are useless. It proves that scaling well and being fast are different claims, and that the second needs a baseline.
:::

## Even the engine gets it wrong
In 2020, Rigger and Su tested databases with an elegant idea. For any condition $p$, each row falls into exactly one of three cases: $p$ is true, is false or is null. So the three queries together must return the whole table. If they don't, the database is wrong, and you never needed to know the right answer.

::: experimento A test that doesn't know the answer
```sql rodar
CREATE TABLE t AS
SELECT CASE WHEN i % 5 <> 0 THEN i % 7 END AS x
FROM range(1000) AS r(i);

SELECT count(*) AS all_rows,
       count(*) FILTER (WHERE x > 3) AS true_rows,
       count(*) FILTER (WHERE NOT x > 3) AS false_rows,
       count(*) FILTER (WHERE (x > 3) IS NULL) AS null_rows
FROM t;
```
:::

343 + 457 + 200 = 1,000. With this method and thousands of queries generated by a program, the authors found 72 defects in DuckDB, 29 of which made a query return a wrong result. All 72 had been fixed by the time the paper came out [@rigger2020, p. 17 and 18 of the open version]. The number speaks of a young system, one year into public life, and of a team that responded fast; it doesn't estimate how many defects remain today. The method works for you too: add up the parts and compare them with the whole after any filter that matters. The lesson [aula:null] explains the third part.

# agora
## Exercises, from basic to qualifying level
::: exercicio A file with four traps
A file, `month.txt`, has a comment line, a vertical bar as delimiter, a decimal comma and `-` for a missing value. Read it without leaving anything to guesswork. Show the total, the number of rows and the number of values.
:::
::: solucao
```sql rodar
COPY (SELECT unnest(['# exported', 'shop|amount', 'North|1,5',
                     'South|-', 'East|2,5']) AS line)
  TO 'month.txt' (HEADER false, QUOTE '', DELIM '\t');

SELECT count(*) AS row_count, count(amount) AS with_amount,
       sum(amount) AS total
FROM read_csv('month.txt', delim = '|', header = true, skip = 1,
              nullstr = '-', decimal_separator = ',',
              columns = {'shop': 'VARCHAR',
                         'amount': 'DECIMAL(9,2)'});
```
Three rows, two values, total 4.00. With `columns` stated, an unexpected text becomes an error instead of changing the column's type. Showing both counts tells the reader that one shop didn't report.
:::

::: exercicio Is it worth converting?
Reading the CSV costs 40 seconds. Writing the Parquet file costs 15. A query on Parquet costs 2. From how many queries does the conversion pay off? And if the query uses almost everything and costs 30?
:::
::: solucao
$n > (40 + 15)/(40 - 2) = 1.45$: it pays off from 2 queries. In the second case, $n > 55/10 = 5.5$: from 6. The gain comes from the difference between reading everything and reading what you need; when that shrinks, the conversion takes longer to pay for itself. The sum ignores another advantage, which doesn't depend on $n$: the types are recorded, and nobody has to guess again.
:::

::: exercicio How many defects the sample lets through
A file has a million rows and the sample, 20,480. Check the theorem's formula against combinatorics in a small case. Then find how many odd rows it takes for the sample to see at least one 95% of the time.
:::
::: solucao
```python rodar
from math import comb


def missed(n, s, k):
    p = 1.0
    for i in range(k):
        p *= (n - s - i) / (n - i)
    return p


exact = comb(47, 10) / comb(50, 10)
assert abs(missed(50, 10, 3) - exact) < 1e-12
n, s = 1_000_000, 20_480
for k in (1, 10, 50, 145):
    bound = (1 - s / n) ** k
    print(k, round(missed(n, s, k), 3), round(bound, 3))
k = 1
while missed(n, s, k) > 0.05:
    k += 1
print("for 95%:", k)
```
The `assert` compares the product with $\binom{47}{10}/\binom{50}{10}$ in a file of 50 rows. The last column is the bound in the theorem, almost equal to the exact value because $k$ is small next to $N$. It takes 145 odd rows in a million, or 0.0145%. With fewer than that, the type may well be decided without them.
:::

::: exercicio The score of a delimiter that doesn't appear
In the formula for $P(\theta)$, show that a delimiter absent from the file scores zero. Then explain what that causes in a legitimate single-column CSV.
:::
::: solucao
If the delimiter doesn't appear, every row has one cell: $K = 1$ and $L_1 = 1$. So $P = N_1 \cdot (1-1)/1 = 0$. In a single-column file, *all* the absent delimiters tie at zero, and any one that happens to appear inside a text wins. The authors handle the case by replacing $L_k - 1$ with a small constant when it is zero, $10^{-3}$, chosen by experience [@burg2019, p. 9 of the open version]. In practice: for a single-column file, state the delimiter.
:::

::: exercicio When the second machine helps
A machine with $c$ cores processes $r$ GB per second per core. A cluster has $k$ equal machines, makes use of a fraction $e$ of the capacity, because of data exchange, and spends $a$ seconds starting up. Find the size $W$ from which the cluster wins. Use $a = 10$, $r = 0.5$, $c = 8$, $k = 10$ and $e = 0.6$, made-up numbers.
:::
::: solucao
One machine takes $W/(rc)$. The cluster takes $a + W/(rcke)$. The cluster wins when

$$ \frac{W}{rc}\left(1 - \frac{1}{ke}\right) > a \iff W > \frac{a\,r\,c\,k\,e}{ke - 1} $$

With the numbers, $ke = 6$ and $W > 10 \cdot 4 \cdot 6/5 = 48$ GB. Below that, ten machines lose to one. If $ke \le 1$, the cluster never wins: it is the case of unbounded COST described by McSherry and colleagues [@mcsherry2015, p. 1]. The model assumes that the work fits on the single machine, with or without spilling to disk, and ignores availability, isolation and who else uses the data.
:::

::: exercicio Qualifying level: a reader that knows when it doesn't know
Today the reader returns one type per column. Design one that also returns a degree of certainty and guarantees: "with probability of at least $1 - \delta$, less than a fraction $\varepsilon$ of the rows contradicts this type". How many rows must be sampled? Does the guarantee hold for DuckDB as it samples today?
:::
::: solucao
Suppose a fraction $\varepsilon$ or more of the rows contradicts the type. With a uniform draw, the theorem gives the chance of seeing none: at most $(1 - \varepsilon)^s$. To prove it, swap the roles of sample and odd rows: each row drawn misses the odd ones with probability of at most $1 - \varepsilon$. Since $(1-\varepsilon)^s \le e^{-\varepsilon s}$, it is enough to require

$$ s \ge \frac{1}{\varepsilon} \ln \frac{1}{\delta} $$

With $\varepsilon = 0.001$ and $\delta = 0.01$, that is 4,606 rows, *whatever the size of the file*. With today's 20,480 and $\delta = 0.01$, the guarantee reaches $\varepsilon \approx 0.00022$, or 225 rows in a million.

The guarantee doesn't hold for DuckDB as it stands. It requires rows drawn independently, and DuckDB reads contiguous stretches. With stretches, neighbouring rows bring repeated information, and the effective sample size can come close to the number of stretches. A good answer measures the correlation between neighbouring rows in real files and proposes drawing more, smaller stretches, discussing the cost of jumping around in a text with no index: landing in the middle of the file, the reader has to find where a row starts, and a line break inside quotes can fool it.

An excellent answer notes what the guarantee doesn't cover. It limits the *number* of contradicted rows, not the *damage*. One `3.6` in a million rows is within the limit and was still changed in silence. The design conclusion is to separate two roles: the sample proposes the type, and the full reading checks it, counting every conversion that loses information.
:::

## A four-week research plan
**Question.** What fraction of Brazil's public CSV files is read wrongly, with no message, by a reader with default options?

1. **Week 1, sample.** Choose three open data portals. List every CSV and draw 100 from each, with a recorded seed. Keep the date and the cryptographic hash of each file.
2. **Week 2, truth.** For each file, two people write down, without conferring: encoding, delimiter, decimal mark, header row, total rows and the type of each column. Measure agreement before discussing the differences.
3. **Week 3, reading.** Read with the default options of two programs, at fixed versions. Classify each column: right, text out of excess caution, changed without warning, refused with an error.
4. **Week 4, analysis.** Report the fraction in each class with a confidence interval, by portal. Publish the annotations.

**Threats.** Files from the same body look alike: 100 files from one portal are worth less than 100 independent ones, and the analysis has to group by body. Annotators can be swayed by what the program showed; that is why annotation comes first. And the result holds for the versions tested.

# lembrar
## What is proved, what was measured and what is a choice
| Claim | What kind it is | Holds when |
|---|---|---|
| The sample misses $k$ rare rows with a chance of up to $(1 - s/N)^k$ | proved | uniform draw; with contiguous stretches it can be worse |
| Two passes group up to $M(M-1)$ pages | proved | parts of the same size |
| Vectors and compiled code perform alike in analysis | measured | one test system, TPC-H queries [@kersten2018] |
| The rare value is rounded without a warning | measured in this lesson | DuckDB 2.0.1, default options |
| Querying Parquet is 1.1 to 4.1 times slower than the table | measured by the maker | TPC-H, one scale [@duckformatos] |
| "Use DuckDB up to so many GB" | opinion | depends on the query, the memory and who else uses it |

## When the answer is another tool
| Sign | Path |
|---|---|
| many programs write at the same time | a transactional database on a server |
| different people need different permissions by row or column | a platform with central access control |
| the data changes while it is being read | a table with transactions over files: [aula:tabelaaberta] |
| the transformation is step by step in Python | [aula:pandas], with DuckDB for the heavy stages |
| the query doesn't finish on one machine, even with disk | a distributed engine |

The last row is rarer than it seems. In the Amazon Redshift fleet, a service sold for large volumes, the median query time is 100 milliseconds, most tables have fewer than a million rows and 98% have fewer than a billion [@vanrenen2024, p. 3699 and 3701]. The same study describes an enormous tail: a few tables with trillions of rows and queries that take days. Both halves of the sentence matter. The authors work at the company or have worked there, and the data comes from people who had already chosen a warehouse.

One detail of the study speaks to this lesson. Among the external files Redshift reads, CSV and JSON appear more often than Parquet. The authors put it down to ease of use [@vanrenen2024, p. 3703]. CSV isn't a leftover from the past that is about to disappear.

## Open problems
::: aberto A reader that says what it changed
Vitagliano and colleagues ask systems to warn when they load an inconsistent file and to report their confidence in the chosen type [@vitagliano2023, p. 1878 and 1879]. *How to investigate:* implement a full check of conversions that lose information and measure the extra time. *Data:* the public files in their benchmark. *Threat:* manufactured defects don't have the same distribution as real ones; the paper itself repeats the measurement on 100 real files and gets lower scores [@vitagliano2023, p. 1880]. *What would change the conclusion:* a cost high enough that nobody would switch the option on.
:::

::: aberto Sharing the machine with the program
DuckDB accepts fixed limits on memory and cores. Its authors wanted more: an engine that would notice the squeeze on the program next door and trade memory for processor time during the query [@raasveldt2020cidr, p. 4 and 5]. *How to investigate:* run a dashboard and a heavy query in the same process and measure the dashboard's delay with fixed and adaptive limits. *Threat:* the result depends on the usage pattern of the program next door, which is usually made up.
:::

::: aberto Part here, part in the cloud
MotherDuck, a company that offers DuckDB as a service, describes split queries: each operator runs close to its data, on the laptop or in the cloud, and the authors list research questions this opens [@atwal2024, p. 1]. *How to investigate:* compare three plans (all local, all remote, split) while varying the network and the size of the local side. *Threat:* those who publish sell the service; an independent study is the contribution we didn't find in this search.
:::

## How to carry on
Three readings, in this order. The four-page paper by Raasveldt and Mühleisen shows a design justified by requirements, not by novelty [@raasveldt2019]. The one by Raasveldt, Holanda, Gubner and Mühleisen teaches you to distrust performance charts, theirs included [@raasveldt2018]. The one by Boncz, Zukowski and Nes shows how one careful measurement, on a single query, changed the design of a generation of databases [@boncz2005].

Before you move on, run a test on a CSV from your own work. Read it twice: once with the default options and once with `all_varchar = true`. Compare the row count and the smallest and largest value of each column. If the two readings tell the same story, you have a small proof. If they don't, you have found the defect before it reached a dashboard.
