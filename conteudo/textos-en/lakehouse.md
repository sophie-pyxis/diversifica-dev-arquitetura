# ideia
## The name joins two houses, and authors disagree about the walls
The word joins *lake*, for the lake of files, and *warehouse*, for the data warehouse. Knowing where it came from does not say what has to be inside. Three definitions show the size of the disagreement.

| Who defines it | What it demands | What it leaves open |
|---|---|---|
| Armbrust and colleagues [@armbrust2021, p. 3] | cheap storage, directly accessible, plus the functions of an analytical database: transactions, versions, auditing, indexes, optimisation | which of those functions are compulsory |
| Schneider and colleagues [@schneider2023, p. 49] | **one** platform, with the same type of storage and the same format, for reports, machine learning and streams | performance and cost, on purpose |
| Authors gathered by Schneider and colleagues [@schneider2023, p. 47] | for some, a lake and a warehouse linked by a shared layer; for others, cloud warehouses that read files are lakehouses already | almost everything |

Schneider and colleagues criticise the first for being too broad: depending on the reading, even an ordinary database that reads external files would fit [@schneider2023, p. 48]. By their definition, the most common arrangement, a lake that feeds a warehouse, is **not** a lakehouse. The Armbrust paper, for its part, was written by people from the company that sells the concept, and says that the warehouse as we know it will wane [@armbrust2021, p. 1]. It is a thesis, defended with good arguments and with the interest declared in the signature.

Arguing over the label yields little in a decision. This lesson swaps the name for three questions.

::: definicao Three promises inside "one copy"
1. **One place.** Do all the programs read the same files?
2. **One moment.** Does someone who reads several tables get them all at the same instant?
3. **One meaning.** Does the same question, asked by two programs, get the same answer?
:::

The first pass dealt with the first promise and warned, in the challenge, that the third could fail. The lakehouse delivers one place. The moment and the meaning have to be built. Almost every disappointment with the concept comes from buying the first and assuming the others.

```svg alt="Three designs: a warehouse serving reports; a lake feeding a warehouse and models; open tables serving reports and models" legenda="Count how many boxes hold the same data. In the middle design, reports and models read different places. In the bottom one, they read the same place."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="12" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">1. One costly machine</text><text x="12" y="102" fill="#a9b7c6" font-size="15" text-anchor="start">2. Two storeys</text><text x="12" y="196" fill="#a9b7c6" font-size="15" text-anchor="start">3. One storey, two uses</text><rect x="12" y="32" width="104" height="32" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="64.0" y="53" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">warehouse</text><path d="M116 48L284 48" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.0s" repeatCount="indefinite" path="M116 48L284 48"/></circle><rect x="284" y="32" width="104" height="32" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="336.0" y="53" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">reports</text><rect x="12" y="110" width="104" height="32" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="64.0" y="131" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">lake</text><path d="M116 126L148 126" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.0s" repeatCount="indefinite" path="M116 126L148 126"/></circle><rect x="148" y="110" width="104" height="32" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200.0" y="131" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">warehouse</text><path d="M252 126L284 126" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M252 126L284 126"/></circle><rect x="284" y="110" width="104" height="32" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="336.0" y="131" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">reports</text><path d="M64 142L284 162" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M64 142L284 162"/></circle><rect x="284" y="146" width="104" height="32" rx="5" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="336.0" y="167" fill="#f472b6" font-size="15" text-anchor="middle" font-weight="700">models</text><rect x="12" y="204" width="180" height="40" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="102" y="229" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">open tables</text><path d="M192 216L284 212" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.0s" repeatCount="indefinite" path="M192 216L284 212"/></circle><rect x="284" y="196" width="104" height="32" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="336.0" y="217" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">reports</text><path d="M192 232L284 248" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M192 232L284 248"/></circle><rect x="284" y="234" width="104" height="32" rx="5" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="336.0" y="255" fill="#f472b6" font-size="15" text-anchor="middle" font-weight="700">models</text></svg>
```

## An idea that went through three generations
Armbrust and colleagues tell the story in stages. First, data left the operational systems straight for the warehouse, which put disk and processing together in one costly machine. Then came the lake: files in an open format, cheap, with images and sound, and with no management. A small part was copied to a warehouse, and the two-storey design became the most common [@armbrust2021, p. 1-2]. The third stage would be to remove the upper storey.

The case against two storeys has four complaints: keeping the two the same takes work, the warehouse goes stale, machine learning programs read poorly from a warehouse, and the disk is paid for twice [@armbrust2021, p. 1-2]. Notice that three of the four are about the **copy**, and one about the format.

The other side of the story has also been written. Youssef Gahi read 64 sources on data lakes and gathered almost five hundred notes from fifteen years of projects, largely in Morocco and West Africa. He concluded that the causes of failure are far more organisational than technical, and that the new technology has advanced while the rest has hardly moved [@gahi2026, p. 1]. It is a preliminary text, by a single author, who uses his own experience as a source. It serves as a warning: **moving the files elsewhere does not name an owner, define a word or teach anybody.**

## What belongs to the neighbouring lessons
- How a log gives transactions to a table: [aula:tabelaaberta]. How long the old version lasts: [aula:viagem].
- Whether to separate analysis from operations, and by which path: [aula:oltp] and [aula:htap].
- The money side of a lakehouse: [aula:numlake]. Governance with many departments: [aula:sdlake].
- Who defines each metric: [aula:semantica]. The layers of cleaning: [aula:medallion].

# imagine
## The museum gained one piece and lost three kinds of slack
The analogy gets the main point right: restoration done on the piece shows for everyone, and the label comes with it. It hides three things.

**Each visitor brings their own glasses.** The piece is one, and the exhibition and the researchers look at it under different lights. Two engines that read the same file also have rules of their own. The next part shows what that does to a number.

**The piece stays in a single position.** With two, the replica could be cut in half to show the inside. With one, the researchers want it side on, and the exhibition, face on. In a table, the position is the order of the files, and [aula:particao] proves that two independent questions cannot both be cheap.

**The replica had a keeper.** Whoever looked after the gallery decided what to show, when, and with what explanation. Joining the collections retires that role. The museum tends to announce the saving in space and forget to speak to the keeper.

# preveja
## The same table answers in two ways
Two programs read **the same Delta table**, at the same version. One is DuckDB. The other is DataFusion, which comes inside the `deltalake` package. The table has three sales, and one has no amount. The text of the question is identical. Place your bet: how many of the four answers agree?

```python rodar
import duckdb
import pyarrow as pa
from deltalake import DeltaTable, QueryBuilder, write_deltalake

data = pa.table({"id": [1, 2, 3], "amount": [10, 5, None]})
write_deltalake("lake/sales", data)
table = DeltaTable("lake/sales")
sales = table.to_pyarrow_table(engine="datafusion")
other = QueryBuilder().register("sales", table)

questions = {
    "half of 7": "SELECT 7 / 2 AS r",
    "2.5 as an integer": "SELECT CAST(2.5 AS INT) AS r",
    "the largest sale": "SELECT id AS r FROM sales ORDER BY amount DESC LIMIT 1",
    "average amount": "SELECT avg(amount) AS r FROM sales",
}
print("question            DuckDB  DataFusion")
for name, sql in questions.items():
    a = duckdb.sql(sql).fetchall()[0][0]
    b = pa.table(other.execute(sql).read_all())["r"][0].as_py()
    print(f"{name:<18}{str(a):>8}{str(b):>12}")
```

One. Neither of them made a mistake. Half of 7 is 3.5 for an engine that divides whole numbers into decimals, and 3 for one that does not. The number 2.5 becomes 3 or 2, depending on whether you round or cut. And the "largest sale" changes hands, because in descending order one puts the missing amount last, and the other puts it first.

The third case is the one that hurts. It does not look like a detail of rounding. It is a name at the top of a list.

Armbrust and colleagues point to subtle differences between engines as a fault of the two-storey design [@armbrust2021, p. 1]. The argument holds **inside** the lakehouse too. Opening the table to several engines is its great advantage, and it is what brings the difference in rules back. The first promise, one place, has been kept. The third, one meaning, has not.

The repair fits in a few rules: write `CAST` and `NULLS LAST` out in full, do the official sum in one engine only and publish the **result** as a table. Where the definition lives is the subject of [aula:semantica]. And put these four questions into a test, to run in every engine that anyone wants to connect.

## How often is yesterday's copy right?
The first pass showed a copy that had stopped in time. Those who defend the copy answer: "it almost always comes to the same thing". How almost?

::: teorema Chance of the copy being up to date
The source changes at random, $\lambda$ times a day on average. The copy is rebuilt every $T$ days, in an instant. Someone who looks at the copy at any given moment finds it equal to the source with probability
$$ \frac{1 - e^{-\lambda T}}{\lambda T} $$
:::
::: demonstracao
The age $a$ of the copy, at any given moment, is uniform between 0 and $T$. It is up to date if nothing changed during that age, which has probability $e^{-\lambda a}$. The average is $\frac{1}{T}\int_0^T e^{-\lambda a}\,da$, which gives the result.
:::

```python rodar
import math
import random


def up_to_date(changes_day, wait_days):
    x = changes_day * wait_days
    return (1 - math.exp(-x)) / x


def simulate(changes_day, wait_days, rng, times=20_000):
    same = 0
    for _ in range(times):
        age = rng.random() * wait_days
        same += rng.expovariate(changes_day) > age
    return same / times


print("changes/day  load      up to date    simulated")
for changes, wait, name in (
    (0.1, 1, "daily"),
    (1, 1, "daily"),
    (10, 1, "daily"),
    (10, 1 / 24, "hourly"),
):
    s = simulate(changes, wait, random.Random(5))
    print(f"{changes:>12}  {name:<9}{up_to_date(changes, wait):>13.0%}{s:>10.0%}")
```

If the table changes once every ten days, the daily load serves almost always. If it changes once a day, more than a third of the reads find something stale. With ten changes a day, nine reads in ten do.

Two practical readings. A report that joins ten tables adds up the $\lambda$ of all of them, and goes stale ten times faster than each one suggests. And the formula counts **any** change: a penny and a million weigh the same. Before condemning the copy, ask how many changes would alter somebody's decision.

# rodar
## The second copy still pays when the open engine is dearer and heavily used
"A single copy" always looks cheaper. The sum has two sides. The copy costs disk and loading. The single copy costs care for the files and, perhaps, dearer queries, if the engine over open files spends more than a warehouse tuned to its own format.

::: teorema The break-even factor
Let $Q$ be the monthly spending on queries in the warehouse, $D$ the disk for the copy, $L$ the cost of loading it and $C$ the care of the open files. In the open format, the same queries cost $f$ times more. The single copy comes out cheaper if, and only if,
$$ f < f^* = 1 + \frac{D + L - C}{Q} $$
:::
::: demonstracao
With the copy, you pay $Q + D + L$. With the single one, $fQ + C$. The second is smaller when $fQ < Q + D + L - C$. Divide by $Q$, which is positive.
:::

The figures are invented, in thousands of pounds a month.

```python rodar
DISK, LOAD, CARE = 2, 9, 4


def break_even(queries):
    return 1 + (DISK + LOAD - CARE) / queries


print("  queries  break  factor  with copy  single")
for queries in (5, 20, 60):
    for factor in (1.1, 1.7):
        copy = queries + DISK + LOAD
        single = queries * factor + CARE
        print(f"{queries:>9}{break_even(queries):>8.2f}{factor:>7}{copy:>11}{single:>8.1f}")
```

```svg alt="A falling curve: with little spent on queries the single copy wins even with a much dearer engine; with a lot spent, the tolerance almost vanishes" legenda="Below the curve, switching the copy off is cheaper. The two points are cases from the table above. The more a table is queried, the smaller the margin."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><path d="M73 39L75 55L77 69L79 80L81 90L83 98L85 105L87 111L89 117L91 121L93 126L95 130L97 133L99 136L101 139L104 142L106 144L108 147L110 149L112 151L114 153L116 154L118 156L120 158L122 159L124 160L126 162L128 163L130 164L132 165L134 166L136 167L139 168L141 169L143 169L145 170L147 171L149 172L151 172L153 173L155 174L157 174L159 175L161 175L163 176L165 176L167 177L170 177L172 178L174 178L176 179L178 179L180 180L182 180L184 180L186 181L188 181L190 181L192 182L194 182L196 182L198 183L200 183L202 183L205 184L207 184L209 184L211 184L213 185L215 185L217 185L219 185L221 186L223 186L225 186L227 186L229 186L231 187L233 187L236 187L238 187L240 187L242 188L244 188L246 188L248 188L250 188L252 189L254 189L256 189L258 189L260 189L262 189L264 189L266 190L268 190L271 190L273 190L275 190L277 190L279 190L281 190L283 191L285 191L287 191L289 191L291 191L293 191L295 191L297 191L299 192L302 192L304 192L306 192L308 192L310 192L312 192L314 192L316 192L318 192L320 192L322 193L324 193L326 193L328 193L330 193L332 193L334 193L337 193L339 193L341 193L343 193L345 193L347 194L349 194L351 194L353 194L355 194L357 194L359 194L361 194L363 194L365 194L368 194L370 194L372 194L374 194L376 194L378 195L380 195L382 195L384 195L384 204L54 204L54 39Z" fill="#34d399" opacity=".18"/><path d="M54 20V204H388" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M73 39L75 55L77 69L79 80L81 90L83 98L85 105L87 111L89 117L91 121L93 126L95 130L97 133L99 136L101 139L104 142L106 144L108 147L110 149L112 151L114 153L116 154L118 156L120 158L122 159L124 160L126 162L128 163L130 164L132 165L134 166L136 167L139 168L141 169L143 169L145 170L147 171L149 172L151 172L153 173L155 174L157 174L159 175L161 175L163 176L165 176L167 177L170 177L172 178L174 178L176 179L178 179L180 180L182 180L184 180L186 181L188 181L190 181L192 182L194 182L196 182L198 183L200 183L202 183L205 184L207 184L209 184L211 184L213 185L215 185L217 185L219 185L221 186L223 186L225 186L227 186L229 186L231 187L233 187L236 187L238 187L240 187L242 188L244 188L246 188L248 188L250 188L252 189L254 189L256 189L258 189L260 189L262 189L264 189L266 190L268 190L271 190L273 190L275 190L277 190L279 190L281 190L283 191L285 191L287 191L289 191L291 191L293 191L295 191L297 191L299 192L302 192L304 192L306 192L308 192L310 192L312 192L314 192L316 192L318 192L320 192L322 193L324 193L326 193L328 193L330 193L332 193L334 193L337 193L339 193L341 193L343 193L345 193L347 194L349 194L351 194L353 194L355 194L357 194L359 194L361 194L363 194L365 194L368 194L370 194L372 194L374 194L376 194L378 195L380 195L382 195L384 195" stroke="#facc15" stroke-width="4" fill="none"/><text x="230" y="90" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">keep the copy</text><text x="54" y="226" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">switch the copy off</text><circle cx="75" cy="130" r="7" fill="#34d399"/><circle cx="302" cy="130" r="7" fill="#6aaeff"/><text x="388" y="226" fill="#a9b7c6" font-size="15" text-anchor="end">spending on queries</text><text x="62" y="18" fill="#a9b7c6" font-size="15" text-anchor="start">how much more the open engine costs</text><text x="48" y="209" fill="#a9b7c6" font-size="15" text-anchor="end">1</text><text x="48" y="102.75" fill="#a9b7c6" font-size="15" text-anchor="end">2</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M73 39L75 55L77 69L79 80L81 90L83 98L85 105L87 111L89 117L91 121L93 126L95 130L97 133L99 136L101 139L104 142L106 144L108 147L110 149L112 151L114 153L116 154L118 156L120 158L122 159L124 160L126 162L128 163L130 164L132 165L134 166L136 167L139 168L141 169L143 169L145 170L147 171L149 172L151 172L153 173L155 174L157 174L159 175L161 175L163 176L165 176L167 177L170 177L172 178L174 178L176 179L178 179L180 180L182 180L184 180L186 181L188 181L190 181L192 182L194 182L196 182L198 183L200 183L202 183L205 184L207 184L209 184L211 184L213 185L215 185L217 185L219 185L221 186L223 186L225 186L227 186L229 186L231 187L233 187L236 187L238 187L240 187L242 188L244 188L246 188L248 188L250 188L252 189L254 189L256 189L258 189L260 189L262 189L264 189L266 190L268 190L271 190L273 190L275 190L277 190L279 190L281 190L283 191L285 191L287 191L289 191L291 191L293 191L295 191L297 191L299 192L302 192L304 192L306 192L308 192L310 192L312 192L314 192L316 192L318 192L320 192L322 193L324 193L326 193L328 193L330 193L332 193L334 193L337 193L339 193L341 193L343 193L345 193L347 194L349 194L351 194L353 194L355 194L357 194L359 194L361 194L363 194L365 194L368 194L370 194L372 194L374 194L376 194L378 195L380 195L382 195L384 195"/></circle></svg>
```

With few queries, the single copy wins even with an engine that costs 1.7 times more: there is no use that pays for the load. With many, a difference above 12% already justifies the copy. The result goes against what meetings assume. **The table that gains most from a single copy is the one rarely queried**, and that is where a migration ought to start. Almost all of them start with the most famous one.

The formula leaves out the cost of two numbers that disagree, because nobody knows how to put it in pounds. It also assumes that the copy meets the need. If a program requires images, or data from five minutes ago, the sum does not matter: the copy will not do.

## One copy, many machines: the contention moves elsewhere
The lesson [aula:oltp] left a loose end: with storage and processing apart, one copy serves several groups of machines. One port's report no longer steals processor time from the forecasting model. This is a real advantage of the design, and it holds for cloud warehouses that separate the two, with an open format or not.

What is still shared is whatever everybody touches: the order of the files, the bandwidth of the storage and, for those who write, **the end of the log's queue**.

::: teorema A table confirms one change at a time
Confirming takes $c$ seconds, and only one program wins each version. So the table takes at most $1/c$ commits per second, with any number of machines. If $n$ programs try together and the losers try again, it takes $\frac{n(n+1)}{2}$ attempts until all have got through.
:::
::: demonstracao
Each version is born from one commit, and the next can only start from it once it exists. At least $c$ seconds pass between two versions. In the first round $n$ try and one gets through, in the second, $n - 1$, and so on down to 1. The sum is $n + (n-1) + \dots + 1$.
:::

With $c = 0.2$ seconds, an invented value:

```python rodar
def rounds(programs):
    attempts = 0
    waiting = programs
    while waiting:
        attempts += waiting  # all try, one succeeds
        waiting -= 1
    return attempts


print(" programs    attempts   last one waits")
for n in (1, 5, 20, 100):
    print(f"{n:>9}{rounds(n):>12}{n * 0.2:>13.1f} s")
```

A hundred programs writing at the same time make 5,050 attempts, and buying machines does not help. Armbrust and colleagues acknowledge the limit: a log in object storage inherits its latency, and that holds down the number of transactions per second [@armbrust2021, p. 4]. For those who only add rows, trying again costs little, because the data has already been written. For those who change rows, it may cost the whole job. The repair is one of design: fewer programs writing to each table, with larger batches.

## Who measured the factor, and with what interest
Your company's $f$ is not in any paper. What exists helps you to know the range, and to be wary.

| Study | What it compared | What it found | Caution |
|---|---|---|---|
| Armbrust and colleagues, 2021 [@armbrust2021, p. 5] | the company's own engine over Parquet against four cloud warehouses, on TPC-DS | about 3,300 s, against 2,996 to 37,283 s; the cost was the lowest | the authors sell the engine, and the warehouses appear without names |
| Tan and colleagues, 2019 [@tan2019, p. 2181] | six systems in the cloud, with TPC-H | keeping data in objects costs ten times less, with a minimal time penalty, depending on the system | versions from 2018; the cloud provider donated the credits |
| Jain and colleagues, 2023 [@jain2023, p. 2] | the three open formats, on the same engine | a 1.7 times difference on average, and up to 10 times in single queries | part of the team is from the company behind one of the formats |

The third row deserves attention: **within** the open world, the choice of format already moves the factor as much as changing sides does. The second brings a detail from Tan and colleagues that common tests hide. In a heavy join, one of the warehouses was ten times faster with one person, and became 300% slower with three at once, while its rival lost 20% [@tan2019, p. 2176]. Tests with one query at a time do not tell you what happens at nine in the morning.

To measure your $f$, choose the twenty queries that add up to most of the spending, run them on both sides with the real number of people and compare the **bill**, as well as the clock.

# linhas
## Line 8: the warehouse had a guarantee that the single copy loses
Line 8 copied a table into a database. A database does more than store tables: it changes **several** in one transaction, and a reader sees all the changes or none. One log per table promises that for one. Jain and colleagues compared the three open formats and found the same limit in all of them: transactions within a table, not across tables [@jain2023, p. 2].

The example is a monthly close. The commission is 10% of the sale, and the two live in different tables. A correction has to change both.

::: teorema Two separate commits always leave a gap
Tables A and B have independent logs, and a change that involves both is written with one commit in each. A reader opens the newest version of each table and has no other information. Then there are moments when a read shows the change in one and not in the other, whatever the order of the commits.
:::
::: demonstracao
The two commits are distinct actions in distinct places, and one happens first: say that A changes at instant $a$ and B at $b$, with $a < b$. A read made entirely between $a$ and $b$ opens the new A and the old B. Swapping the order swaps the roles. If the writing program crashes in the middle, the interval does not end.
:::

Getting out of this means denying an assumption. The cheapest way is to give the reader one more piece of information: a **manifest**, that is, a third table that says which versions belong together.

```python rodar
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake


def write(name, amount):
    data = pa.table({"amount": [amount]})
    write_deltalake(f"lake/{name}", data, mode="overwrite")


def read(name, version=None):
    table = DeltaTable(f"lake/{name}", version=version)
    return table.to_pyarrow_table(engine="datafusion")


def total(name, version=None):
    return read(name, version)["amount"][0].as_py()


def publish():
    versions = {name: [DeltaTable(f"lake/{name}").version()] for name in ("sales", "commission")}
    write_deltalake("lake/manifest", pa.table(versions), mode="overwrite")


def show(moment):
    manifest = read("manifest").to_pylist()[0]
    directly = [total(name) for name in manifest]
    listed = [total(name, v) for name, v in manifest.items()]
    print(f"{moment:<10} directly {directly}  by manifest {listed}")


write("sales", 1000)
write("commission", 100)
publish()
show("before")
write("sales", 1200)
show("midway")
write("commission", 120)
show("almost")
publish()
show("after")
```

```svg alt="Timeline: sales changes first, commission next and the manifest last; the red band between the two changes is the gap" legenda="A read is a vertical cut. Inside the red band, it mixes new and old. The manifest changes only after both have changed."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="150" y="34" width="110" height="126" fill="#fb8b8b" opacity=".18"/><text x="205" y="26" fill="#fb8b8b" font-size="15" text-anchor="middle">the gap</text><text x="12" y="63" fill="#6aaeff" font-size="15" text-anchor="start" font-weight="700">sales</text><rect x="104" y="44" width="44" height="26" rx="5" fill="none" stroke="#6aaeff" stroke-width="2"/><rect x="150" y="44" width="238" height="26" rx="5" fill="#6aaeff" opacity=".85"/><text x="12" y="105" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">commission</text><rect x="104" y="86" width="154" height="26" rx="5" fill="none" stroke="#34d399" stroke-width="2"/><rect x="260" y="86" width="128" height="26" rx="5" fill="#34d399" opacity=".85"/><text x="12" y="147" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">manifest</text><rect x="104" y="128" width="214" height="26" rx="5" fill="none" stroke="#facc15" stroke-width="2"/><rect x="320" y="128" width="68" height="26" rx="5" fill="#facc15" opacity=".85"/><rect x="12" y="176" width="16" height="14" rx="3" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="34" y="189" fill="#a9b7c6" font-size="15" text-anchor="start">old</text><rect x="120" y="176" width="16" height="14" rx="3" fill="#a9b7c6"/><text x="142" y="189" fill="#a9b7c6" font-size="15" text-anchor="start">new</text><text x="12" y="216" fill="#fb8b8b" font-size="15" text-anchor="start">Directly: new from one, old from the other.</text><text x="12" y="238" fill="#facc15" font-size="15" text-anchor="start">By the manifest: the old pair, until publishing.</text><g><path class="move" d="M0 34V160" stroke="#e6edf3" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="205 0;110 0;380 0;205 0" dur="9s" repeatCount="indefinite"/></path></g></svg>
```

In the left-hand column, the "midway" line shows 1,200 in sales with 100 in commission, a pair that was never true. By the manifest, that never appears at any moment. The "almost" line shows the price: everything has been written, and whoever uses the manifest still sees the previous close until somebody publishes.

::: teorema The manifest closes the gap
The writer only writes the manifest after writing all the tables it names, with the versions that were written. The reader opens the manifest once and reads each table at the version stated. If those versions still exist, every read shows a close that was published in full.
:::
::: demonstracao
The manifest is a single table, so replacing it is a single commit: a read gets the old one or the new one, never a mixture. The versions it names already existed when it was written, and a written version does not change. So the read sees exactly the set that was published.
:::

Both conditions have an owner. "If those versions still exist" is the clean-up period, and [aula:viagem] shows who shortens it without knowing. "The reader opens the manifest" is an agreement between people: anyone who queries the table directly goes back to the gap. And one precaution is missing: if two programs publish at the same time, each may name the old version of the other's table. The manifest's commit has to refuse anyone who started from an outdated manifest, as the log does for one table.

## Four places where the guarantee can live
| Where | How it closes the gap | What it costs |
|---|---|---|
| A single table | puts together what changes together | a wide table, with mixed grains; see [aula:grao] |
| A manifest of versions | one commit that points to the others | discipline from readers |
| The catalogue | every commit goes through it | whoever does not go through the catalogue is left out |
| A database for the metadata | the lists of files become rows in a database with transactions | the database grows with columns times files |

The third already exists as a product. The Databricks documentation, read on 30 December 2026, describes transactions with several statements and several tables. You can only write to managed tables with catalogue commits switched on, and direct access by file path fails inside the transaction [@databrickstx]. That is the logic of the theorem: the guarantee holds for those who come through the door.

One detail in the text calls for a question to support. It says that the snapshot of each table is taken at the **first access** to that table [@databrickstx]. Taken literally, two tables read ten minutes apart may come from two moments. We did not find on the page a promise of a single instant for all of them, and we did not test the product.

The fourth option has numbers. Oh and colleagues measured one of these systems, DuckLake, with a hundred thousand files in a table: 0.15 GB of metadata with ten columns, and 109 GB with ten thousand, almost all of it in statistics [@oh2026, p. 2]. Their proposal divides the work: the database keeps what needs transactions, and the files keep the statistics. Götz and colleagues go the opposite way and put the coordination in the files themselves, with no external service, at a measured cost of 2.5% on TPC-DS reads and 2% on writes in another test [@gotz2025, p. 2]. They argue that depending on a single service may bring back the lock-in that the open format promised to avoid [@gotz2025, p. 2]. These are two prototypes, measured by their authors.

## Opening the format means publishing the inside of the design
In the warehouse, nobody sees the files. The supplier can change the compression or the order of the columns overnight, and the queries do not notice. That separation between what you ask for and how it is stored is called **data independence**, and it is one of the ideas on which relational databases were founded.

The lakehouse gives up part of it, and the people who proposed it say so plainly: the format on disk becomes part of the system's public interface [@armbrust2021, p. 3, 5]. The consequence shows on the day a new feature is switched on. If the table starts to use a kind of file that one of the readers does not understand, that reader breaks or, worse, reads wrongly. The table's owner needs to know **which engines read it, and in which version**. In the warehouse, that list did not have to exist.

Something else is gained. The same file serves an engine that has not been invented yet, and changing supplier no longer starts with an export. How much that is worth is a sum for [aula:lockin]. The price is that an internal improvement has become a change that needs notice.

## Whoever reads the file does not go through the rule
A payroll has three people. The database offers a view: only the deck area, with no salary. The open table's file is right beside it.

```python rodar
import duckdb
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

payroll = pa.table(
    {
        "person": ["Ari", "Bia", "Cora"],
        "area": ["deck", "deck", "engine"],
        "salary": [3100, 3400, 4200],
    }
)
write_deltalake("lake/payroll", payroll)
everyone = DeltaTable("lake/payroll").to_pyarrow_table(engine="datafusion")

database = duckdb.connect()
database.sql("""
    CREATE TABLE payroll AS SELECT * FROM everyone;
    CREATE VIEW payroll_deck AS
        SELECT person, area FROM payroll WHERE area = 'deck'""")
print(
    "through the view:",
    database.sql("FROM payroll_deck").fetchall(),
)

path = DeltaTable("lake/payroll").file_uris()[0]
rows = duckdb.sql(f"SELECT person, salary FROM '{path}'")
print("through the file:", sorted(rows.fetchall()))
```

The view protects against those who come in through it. The file knows nothing about views. Anyone with permission to read the folder reads all three salaries.

This is not a fault in the format. It follows from the rule living in one engine, and the data outside it. The way out is that nobody gets access to the folder: the catalogue checks the request and lends a short-lived key, as [aula:sdlake] describes. An honest limit remains. A rule by row or by column needs **somebody** to filter before handing over. If an engine reads the whole file to filter afterwards, you are trusting it. Make a list of the engines you trust, and keep whatever is most sensitive in a table that has already been filtered.

# quebre
## The single copy that changed who looked first
The case is from the 1970s and could be from yesterday. Lynne Markus reconstructed, from interviews and documents, the arrival of a financial system at a large chemical manufacturer, which she calls GTC [@markus1980, p. 11-12].

Before, the accountants in each division kept the entries as they liked and sent **summaries** to central accounting. That gave them time to explain a strange number before anyone outside saw it. With the new system, all the entries went into a single base, under the control of the centre. The divisions went on typing, and the centre could look at the detail whenever it wanted [@markus1980, p. 13-14].

The centre was satisfied, and surprised at the "troublemakers". One of the divisions kept its old books for two years, at twice the work. When the two did not match, it said that its own were right. The double bookkeeping only ended when somebody carried the ledgers away [@markus1980, p. 15-16]. Technical repairs came, and the resistance went on [@markus1980, p. 30]. And one detail explains a great deal: the team that designed the system had only people from the centre and from data processing [@markus1980, p. 39].

Markus's reading is that this was not fear of technology, nor a bad program. The design **transferred** power from one group to another, and the reaction of each could be predicted from that. It is one case, told by the person proposing the theory. The bridge to the lakehouse is this lesson's: *one copy* is not a neutral phrase. It answers "who can look before I explain?", and hardly anyone says so out loud.

The counterweight matters. From the point of view of the whole company, the centre may well have needed that detail. Losing some slack is not the same as being wronged. What was missing was telling the division what it would lose, and what it would get in return.

## "A single copy by December"
The ferry company, the people and the figures in this scene are fictional.

Travessia Ilha Grande do Norte carries cars and people between six ports. Dirce has looked after the warehouse for eleven years. Every month she closes revenue, commission and the transfers to the ports, three tables that have to match to the penny, and signs the close for the auditors. Caetano arrived a year ago to predict queues. He uses the sales, the engine sensors and the images from the cameras in the car park, and receives the sales in an exported file, a day late.

Iracema, the director of operations, came back from a conference and announced to the six ports: "By December we will have a single copy of the data".

Caetano was delighted: "At last we get rid of the export". Dirce replied at the next meeting with three questions. Who guarantees that the three tables of the close change together? Who hides the crew's salaries from people who read the files? And who answers at six in the morning on the 1st of the month?

Caetano heard someone defending her own territory. Dirce heard someone who had never closed a month. **Both were partly right and in a great hurry.** The three questions were technical and correct; you have seen two of them break. And there was something more, which Dirce told only one colleague, in the corridor: "If every port looks at the sales straight away, they will ring me for an explanation before I know the answer". It is the slack of the GTC accountants, under another name. It is also a reasonable request.

### What each path charges
| Path | Who gains | What is lost |
|---|---|---|
| Migrate everything by December | Iracema keeps her announcement | Dirce redoes in four months what took eleven years; the first wrong close lands in her lap |
| Leave it as it is, with the copy | Dirce, and the auditors | Caetano predicts today's queue with yesterday's sales; the images stay outside |
| Sales and sensors in open tables now, read by both; the close stays in the warehouse until it passes three tests | Caetano, now; Dirce keeps what she signs | two systems for nine months, at £18 thousand a month, and a director who has to take back her words in public |

They took the third. The sales moved to an open table, which the warehouse also reads. The nightly copy ended. The three tests were written by Dirce, not by Caetano: three closes in a row with the manifest of versions matching the warehouse to the penny; an attempt to read salaries from outside, made by another team and refused; and a signed on-call rota.

Dirce also gained a rule that nobody had thought of offering. The day's sales appear to the ports with the label **"being checked"** until ten o'clock. Anyone who feels like ringing before then already knows the answer. Caetano accepted something in exchange: the sales table has an agreed format, and he does not create columns in it without notice.

The price showed up in April. The second trial close differed by £0.37, and it turned out that the two engines rounded the commission in different ways. The nine months became eleven: another £36 thousand. Iracema asked whether they could not "let 37 pence go". Dirce showed her signature on the audit sheet. They could not.

### What research says about getting to one copy
Queiroz, Tallon and Coltman heard from 400 organisations in Europe and the United States about the search for a single source of truth. Those that drew most value from it tended to have, together, an infrastructure that adapts and a culture of sharing data, and they reported fewer obstacles, such as conflicting standards. The laggards **also** reported few obstacles, which the authors call a paradox [@queiroz2024]. We read the abstract.

It is a questionnaire, at a single moment: it does not show whether the culture brought the single copy or the other way round. The paradox allows a reading, which is ours: those who have not started have not met the arguments. An empty list of obstacles, in August, told Iracema that nobody had looked.

::: exercicio The exit tests
You are the person in the middle: you own neither the warehouse nor the model. The director asks you to write, in up to ten lines, the conditions for switching off the second copy of the stock data of a chain of bookshops. The owner of the warehouse fears being left without a role; the website team wants the data at once.
:::
::: solucao
One version: "We switch off the stock copy when these four conditions hold. **Number:** for 30 days in a row, the count per shop is equal on both sides at 7 a.m.; Ulisses, from the warehouse, does the check. **Door:** an attempt to read the cost price without permission is refused, tested by someone outside both teams. **On call:** there is a name and a telephone number for Saturday nights. **Way back:** the copy stays idle, not deleted, for 60 days. Until then, we pay for both. The website reads the new table from the 1st, with a notice that the number is provisional. Ulisses takes on the rules of the table, with hours set aside for it; I will confirm that with him and with the board before publishing. If the first condition is not met within four months, I bring the decision back, with the option of keeping the copy."

**Marking, from 0 to 5.** Conditions that an outsider can check (2). Someone who knows the old system sets or checks at least one (1). Says what happens to that person's role, without promising on their behalf (1). Has a way back and a date for review, including the possibility of not switching off (1). "When it is stable" is not a condition and scores nothing.
:::

**One step up.** A specialist takes Dirce's three questions to the first meeting, before anyone has to ask them on the defensive. A principal notices that the phrase "one copy" joined three promises, and asks for a date for each. A director looks at her own announcement. Iracema gave the ports a deadline before asking the person who closes the month, and so turned the right question into an obstacle to something she had already promised. The retraction she made, in two sentences, was what allowed Dirce to help without losing.

## When to stay with the warehouse
The short part warns that migrating without a new use is a cost. It can be put more exactly. Stay with the warehouse if every use is SQL, if your $f$ is above break-even and if nobody has asked, with a name and a date, to read from another engine. Stay with it too if the team has nobody to look after files: compacting, cleaning up and watching the periods becomes the house's own work.

Go to the open table when there is data that the warehouse does not store well. In his master's dissertation at the Universidade Federal do Maranhão, in Brazil, Juan Ibanez built a lakehouse to bring together wind and tide measurements from different instruments. He records what remained manual: mapping the attributes of each source and defining the business rules [@ibanez2026, p. 134]. The open format took in the files. The meaning, the third promise, was still work for people.

## What these numbers do not guarantee
**The theorems assume a tidy world.** Changes at random, an instantaneous load, queries that all cost the same factor. Your table changes more on Mondays.

**Those who write about lakehouses tend to sell one.** Of the performance studies cited, only the one by Tan and colleagues has no author from a supplier of the open systems. It received credits from the cloud where it measured and thanks the teams of three of the systems tested.

**Products change fast.** The guarantee across tables was absent in 2023 [@jain2023, p. 2] and now appears, with conditions, in the 2026 documentation. Read the page again before repeating the sentence.

# agora
## Exercises, from the counter to the examining board
::: exercicio Which promise failed?
Say which of the three promises, place, moment or meaning, failed in each case: (a) the dashboard and the analysis notebook read the same table, and the average differs because one of them counts the blanks; (b) the report shows a delivery whose order does not appear yet; (c) the pricing team works from a file exported on Friday.
:::
::: solucao
(a) Meaning. The place is one, and the rule is not. Repair: publish the average ready-made, or write the rule down and test it in both engines.
(b) Moment. These are two tables at versions that do not belong together. Repair: a manifest of versions, or a transaction through the catalogue.
(c) Place. There is a second copy. Before banning the export, find out what the table does not offer them. There is nearly always a reason.
:::

::: exercicio How much the copy lies
A price table changes 4 times a day on average. (a) With a daily load, in what share of the reads is the copy up to date? (b) How often do you have to load to reach 90%? (c) Only 5% of the changes are larger than a penny. What changes in the sum if only those matter?
:::
::: solucao
(a) $\lambda T = 4$: $(1 - e^{-4})/4 \approx 0.245$. One read in four.

(b) You need $(1 - e^{-x})/x = 0.9$. For small $x$, the expression is about $1 - x/2 + x^2/6$. With $x = 0.2$ it gives 0.906, and with $x = 0.215$, 0.900. So $T = 0.215/4 \approx 0.054$ of a day, or 77 minutes.

(c) The rate that matters falls to $0.2$ a day. The daily load now serves in $(1 - e^{-0.2})/0.2 \approx 90.6\%$ of the reads. The same copy went from terrible to good, and nothing in it changed: the question did.
:::

::: exercicio Should this table migrate?
Three tables are in both places. The disk and loading for the copy cost £3 thousand a month for each. Looking after the open table costs £1 thousand. Spending on queries is £2 thousand for *maintenance*, £10 thousand for *sales* and £50 thousand for *prices*. Your test measured $f = 1.25$. Which copy should be switched off first? What value of $f$ would make it worth switching off all three?
:::
::: solucao
Break-even is $f^* = 1 + 2/Q$. *Maintenance*: 2.00. *Sales*: 1.20. *Prices*: 1.04. With $f = 1.25$, only *maintenance* gains from the single copy. *Sales* loses narrowly: $12.5 + 1 = 13.5$ against 13. A small improvement in the layout of the files would flip the sign, and the £500 difference may be worth the end of a disagreement.

For all three, $f$ has to be below 1.04. That means asking the open engine to match the warehouse on the heaviest workload. There is a common middle way: keep the open table as the source and leave *prices* in the warehouse as a **declared copy**, with an owner, a time and a check.
:::

::: exercicio Repair the manifest
A program publishes the close in this order: it writes the new manifest, naming the versions that the tables **will** have, and then writes the tables. (a) What breaks? (b) Does the right order solve it if the tables are cleaned up with a one-hour period and a report takes two? (c) Two closes run at the same time, one correcting sales and the other, commission. Show how one wipes out the other's work with no error at all.
:::
::: solucao
(a) Between the manifest and the tables, readers look for versions that do not exist. If the program crashes, it stays that way for good. And the forecast may be wrong: another commit may take that number.

(b) No. The report opens the manifest, and the versions named may be replaced and deleted before the end. The period has to exceed the longest report **plus** the delay between replacing a table and publishing the new manifest, because the version named may already have gone out of force when the report starts.

(c) Both read the manifest with sales at version 5 and commission at 5. The first writes sales 6 and publishes (6, 5). The second writes commission 6 and publishes (5, 6), because it started from the old manifest. The correction to sales vanishes from the manifest. The repair: publish only if the manifest is still the one you read; if it is not, read again and rebuild the pair.
:::

::: exercicio Testing the door
Write the script for a test that shows whether the rule "nobody at the port sees salaries" holds for an open table read by three engines. Say who carries it out and what counts as a failure.
:::
::: solucao
With the account of a person at the port, created for the test: (1) query the view, which should answer without salaries; (2) query the table from each of the three engines, and the refusal should come in all three; (3) ask for the file by its address, and the refusal should come from the storage, not from the engine; (4) open an old version of the table; (5) look for salaries in derived tables and exports from the last month.

It is carried out by someone outside the team that wrote the rule. A failure is any salary seen, and also any step that nobody managed to carry out: "not tested" is written down as such. Step 4 often surprises people, because the column may have been removed from the current version and still be in yesterday's.
:::

::: exercicio Qualifying level: can you tell without a manifest?
A reader has neither manifest nor catalogue. They can read the logs of tables A and B, including the history, as many times as they like.
1. They read the version of A, then that of B, then that of A again, and A's has not changed. Prove that the pair (A, B) was in force together at some moment.
2. Does that guarantee that they do not see half a close?
3. Add one piece of information to each commit so that the reader can find out alone whether the pair is a complete close.
4. Compare your solution with the manifest: who works more, and what happens when the close comes to involve forty tables?
:::
::: solucao
**1.** Let $t_1 < t_2 < t_3$ be the instants of the three reads. Versions only move forward, so, if A's is the same at $t_1$ and $t_3$, it did not change in between. At instant $t_2$, the version read from B was in force, and so was A's.

**2.** No. The pair really was in force, and it may be exactly the gap between the two commits. Reading a state that existed is different from reading a state that somebody meant to publish.

**3.** Each commit of a close carries the same identifier and the list of the tables involved. The reader accepts the pair if the versions in force of A and B carry the same identifier, or if the difference is explained by commits with no identifier. If only one carries the new one, the reader goes back to the previous version of that table.

**4.** The work has moved to the reader, who has to open one log per table and perhaps step back. With forty tables that is forty logs at each read, and the chance of finding some close in progress grows with the number. The manifest costs one more read, whatever the number. In exchange, it demands a common point that every writer respects. It is the same division that separates the two prototypes cited in the lesson.

**Marking, from 0 to 10.** Item 1: 3 marks, one of them for using the fact that versions only move forward. Item 2: 2. Item 3: 3. Item 4: 2.
:::

## A research plan that fits in four weeks
**Question.** Do two engines that read your organisation's same tables give the same answers?

**Data.** The fifty most used queries, with no personal data, run in both engines over the **same version** of each table. Keep the text, the version, the two results and the type of each column.

**Method.** Classify each difference: division, rounding, blanks, order, date and time zone, text. Show ten differences to the people who use the numbers and ask whether they would change a decision. Then fix the most common class and measure again.

**Threats to validity.** The most used queries are the best looked after: draw some from the rare ones too. Whoever receives the list may think that people are being assessed; say from the start that it is the engines.

**What would change your mind.** If no difference would change a decision, the promise of meaning is kept in practice, and the effort should go into the moment.

# lembrar
## What is proved, what was measured and what is a choice
- **Proved, within the model.** Two separate commits always leave a gap. A manifest of versions closes it, if the versions last and readers go through it. There is a cost factor beyond which the second copy pays, and it falls when the table is heavily queried.
- **Seen in our program.** DuckDB 2.0.1 and the DataFusion inside `deltalake` 1.7.0 gave different answers to three of four identical questions about the same table. Whoever reads the file does not go through the view.
- **Measured by others, mostly by those who build.** Engines over open formats can compete with warehouses in tests of one query at a time. The choice of format moves the time almost as much as the change of architecture.
- **Choice.** Which promise to buy first, which copies to declare, who sets the exit test, and who sees the number before the explanation.

How far we read: of the 11 works in this lesson, one was read only in its abstract, and its note says so.

::: debate Will the warehouse disappear?
**It will wane**, wrote Armbrust and colleagues in 2021: almost all the data is already in the lakes, and the architecture would be less complicated with a single storey [@armbrust2021, p. 1, 7].

**It will converge**, suggests the reading of Schneider and colleagues: both sides give way. The warehouse that opens up loses independence, and the lake that gains transactions loses free access, because reading and writing start to follow a protocol [@schneider2023, p. 48]. The result also brings risks of its own, such as lock-in to a supplier [@schneider2023, p. 49].

**The question is in the wrong place**, Gahi would say: the debt is one of governance, and it runs through the generations of technology [@gahi2026, p. 1].

All three positions may be right at once. The first speaks of the disk, the second of the contract and the third of the people. When someone quotes one of them in a meeting, ask which of the three they are talking about.
:::

## Open problems
::: aberto A common moment without a common owner
Götz and colleagues put the coordination between tables inside the files, and Oh and colleagues put it in a separate database [@gotz2025, p. 2; @oh2026, p. 3]. **Question:** which of the two copes better with many closes at the same time, on tables that overlap? **Method:** the same workload on both prototypes, varying how many tables each change touches. **Threat:** each group measured its own, on different machines. **Would change the conclusion:** if real changes hardly ever touch more than three tables, a hand-made manifest solves most of it.
:::
::: aberto Measuring meaning
We did not find, in this search, a study that counts how often two engines disagree about the **same** open tables in real use. Our test has four questions chosen in order to disagree. **Question:** what is the rate in real queries? **Data:** the plan above, repeated in several organisations. **Threat:** those who agree to take part already suspect the problem. **Would change the conclusion:** a rate close to zero would weaken the third promise.
:::
::: aberto What happens to the person who looked after the copy
The studies we read measure time, cost and value to the organisation. None follows, after a migration, the people who maintained the old system. **Method:** interviews before, six months and eighteen months after, with those who stayed and those who left. **Threat:** those who left are hard to find and are the ones with most to say.
:::

## What to take into Monday
When someone says "a single copy", answer with three questions: **in one place, at one moment or with one meaning?** Ask for a date and a name for each. Then look for the least queried table that still has two copies, and start there.

To go on, read the paper by Armbrust and colleagues with a pencil, marking what is measurement and what is a bet, and then section 3 of Schneider and colleagues, which shows how the same word became five things. The lesson [aula:catalogo] goes on with the question that turns up the next day: where did this number come from?
