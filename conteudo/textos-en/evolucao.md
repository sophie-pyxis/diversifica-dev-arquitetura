# ideia
## Safe for whom?
The first pass classified the change: new column, different type, missing key. The other half is missing. A change is safe or dangerous **for somebody who reads**. The same removed column brings down one report and goes unnoticed by another.

::: definicao A change that is safe for a reader
A reader $L$ uses a set of columns $U$. A schema change from $S$ to $S'$ is **safe for $L$** when three conditions hold for every column in $U$:

1. it is still in $S'$, and the reader finds it;
2. every value of the old type has exactly one counterpart in the new type, with no loss;
3. the value still means the same thing.

The change is safe for the table when it is safe for all its readers.
:::

A program can check the first two conditions. No program can check the third on its own, and the part "Break it on purpose" proves why. Remember the order: the condition that costs most when it fails is the one no alarm rings for.

There are two directions to check. Martin Kleppmann separates **backward compatibility**, where new code reads old data, from **forward compatibility**, where old code reads new data [@kleppmann2017, p. 112]. Anyone receiving loads needs both. Tomorrow's load will be read by a report written last year. Tomorrow's report will read last year's load.

## The data from five years ago is still there
A team replaces a program in minutes. The record written five years ago stays in the old format until somebody rewrites it, and Kleppmann sums this up by saying that data outlives code [@kleppmann2017, p. 130]. That is why "we updated the system" never closes the matter for a table. Open a file from the first year and you find the schema of the first year.

Hence the word **evolution**, and not "replacement". Several schemas live together in the same table, and somebody has to say how each one translates into today's.

## A question from 2001 that is still on the table
In 2001, at the Federal University of Paraná, in Brazil, Gilmar Kavalco studied how to keep a data warehouse up to date when the source systems change. His example is the one in this lesson: the customer record gains an email address, and every integration process has to be reviewed [@kavalco2001, p. 3 and 4]. His proposal was to send the change **as data**. Each record said whether an attribute had been added, changed or removed, and a process turned it into a command for the target database [@kavalco2001, p. 21].

The dissertation tested the idea in a prototype that imitated a banking environment. It also noted what was missing: the file description used at the time did not validate data **types** well, and this was left for future work [@kavalco2001, p. 62]. That is Tuesday's load in the first pass.

A Greek group tackled the next step, the response. Hecataeus, presented in 2010, draws tables, views and queries as a graph, simulates the change before it is made, and lets a person write rules that regulate the effect: a default behaviour for everything and annotations for the exceptions [@papastefanatos2010]. We read the abstract. The structure is the one we recommend: **one default and a few written exceptions**, in place of a new decision every night.

## Where the translation lives
Accepting a change leaves a question open: who translates the old into the new, and when? Michiel Overeem and colleagues interviewed 25 people who maintain systems in which the record of events should never be rewritten. They found five tactics [@overeem2021, p. 14 and 15].

| Tactic | What it does | How many of the 25 use it | What it charges |
|---|---|---|---|
| Weak schema | the reader tolerates extra or missing fields | 11 | tolerance spreads through the program |
| Translation on read | a function converts the old before handing it over | 12 | the functions pile up and reading slows down |
| Copy and transform | writes a whole copy in the new format | 14 | slow on a large table |
| Rewrite in place | alters what was already stored | 5 | the original is lost, with a risk of damaging data |
| Explicit versions | each format has a name | 2 | the program knows them all |

The columns summarise table 7 of the article. Many people use more than one, which is why the total exceeds 25. The authors themselves warn that the number of interviews does not allow anyone to say which is best [@overeem2021, p. 16].

For those who receive loads from outside, we draw one rule from this, and it belongs to this lesson: keep what arrived **as it arrived**, and translate in one place only, on the way into the clean table. If the translation is wrong, the original lets you redo it. [aula:medallion] shows these layers, and [aula:backfill] shows how to run again without duplicating.

## Neighbours that share the subject
- [aula:expandir] looks from the side of the team that **controls** the table and wants to change it without stopping. Here the change arrives finished, made by another team.
- [aula:schemareg] rejects the change **before** publication, in a shared registry.
- [aula:contrato] writes down what was agreed. [aula:confirmarorigem] deals with the conversation that comes first.
- [aula:gate] chooses the response when the schema is right and the **value** is wrong.
- [aula:tabelaaberta] explains the log that makes it possible to add a column without touching the files.

# imagine
## The tray gets the gesture right and hides the clock
The dance school office is right to separate three destinations. The analogy hides three things.

**A paper form shows that it is odd.** "Last year" in place of a date leaps off the page. In a table, the number 45 looks the same in pounds, in pence and as a percentage.

**In the office, the tray sits on the desk.** Somebody sees it when they sit down. An isolation area is a folder on a server. It takes up no space on anybody's desk, and the pile grows without casting a shadow.

**The tray looks like a neutral place.** It is not. While the form waits, the person is not enrolled. Isolating protects the table and postpones somebody. The scene in the part "Break it on purpose" shows whom.

# preveja
## "An extra column breaks nobody"
The prediction is right for anyone who asks for columns by name. There is a common way of not asking: copying everything with `SELECT *`. A chain of second-hand clothes shops receives the day's sales. The source began to send the same three columns in a different order.

::: experimento The same copy, by position and by name
```sql rodar
create table sales (item int, paid int, owed int);
create table arrived (item int, owed int, paid int);
insert into arrived values (1, 0, 80), (2, 80, 0);

insert into sales select * from arrived;
select 'by position' as copy, * from sales order by item;
```
```sql rodar
create table sales (item int, paid int, owed int);
create table arrived (item int, owed int, paid int);
insert into arrived values (1, 0, 80), (2, 80, 0);

insert into sales by name select * from arrived;
select 'by name' as copy, * from sales order by item;
```
:::

The first copy swapped those who paid with those who owe. The types match, the row count matches, and so does the sum of the two columns together. None of the usual checks notices. DuckDB's `BY NAME` solves it here. Where it does not exist, write the list of columns on both sides of the `INSERT`.

## "If it were wrong, there would be an error"
The second prediction is about the tool. The short part showed the `deltalake` package refusing an unknown column. It is tempting to conclude that it refuses anything odd. Before you run this, place a bet: of the six loads below, how many get in with the default mode? And with `merge`?

::: experimento Six loads, two modes
```python rodar
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

arrivals = {
    "new voucher": {
        "id": [2],
        "amount": [45],
        "voucher": ["CHEERS"],
    },
    "no id": {"amount": [45]},
    'text "45"': {"id": [2], "amount": ["45"]},
    'text "45.90"': {"id": [2], "amount": ["45.90"]},
    "decimal 45.0": {"id": [2], "amount": [45.0]},
    "true": {"id": [2], "amount": [True]},
}


def attempt(place, data, how):
    base = pa.table({"id": [1], "amount": [30]})
    write_deltalake(place, base)
    extra = {"schema_mode": how} if how else {}
    try:
        arrived = pa.table(data)
        write_deltalake(place, arrived, mode="append", **extra)
    except Exception:
        return "refused"
    table = DeltaTable(place).to_pyarrow_table(engine="datafusion")
    new = [x for x in table.to_pylist() if x["id"] != 1][0]
    return "stored id={id} amount={amount}".format(**new)


def show():
    for n, (name, data) in enumerate(arrivals.items()):
        print(name)
        print("   default:", attempt(f"lake/a{n}", data, None))
        print("   merge:  ", attempt(f"lake/b{n}", data, "merge"))


show()
```
:::

Three results deserve a pause.

**The load without an `id` got in with `merge`.** It was Wednesday's, the one our function rejects. To the package, `merge` means "fill what is missing with nulls", and it filled the key. The mode that solves the new column switches off, in the same stroke, the protection against the column that vanished.

**The text `"45"` got in with both modes.** The package converted it to a number without a word. The text `"45.90"` was refused. Notice the danger: the column had already become text in both cases. What decided the response was that day's **value**. The source can change the type on Monday and the load may fail only on Thursday, at the first value with pence.

**True became 1.** A column that said "how much" now says "yes", and the sum still works.

We ran this with version 1.7.0 of the package, on 30 December 2026. Another version or another engine may respond differently. The lesson that stays: **the check is yours**. Compare the schemas before you call the write, as in the first pass's prediction, and treat the tool's refusal as a second barrier.

## Which change to expect
Eric Breck and colleagues, at Google, looked at 30 days of more than 700 data pipelines that feed models. They counted in what share of them each alert fired, and how often the problem was then fixed [@breck2019, p. 9].

| What changed | Pipelines where it fired | Fixed |
|---|---|---|
| new column, not in the schema | 10% | 65% |
| schema column that was missing | 6% | 53% |
| incorrect data type | under 1% | 100% |

The new column is the most common, and about a third of them nobody fixed. The wrong type hardly ever happens, and everybody runs to fix it. These are pipelines in one company, counted by the people who built the tool. [aula:cincofitness] discusses why to keep a check that hardly ever fires.

Another study seems to say the opposite. Harald Foidl and colleagues analysed by hand 100 data problems in open projects, and in 33% of them the cause was the type [@foidl2024, p. 23]. The two fit together. One counts **alerts** in finished, monitored pipelines. The other counts **reported defects** in the code of people who are still building. Before you copy a percentage into your list of priorities, ask what was counted.

# rodar
## When rejecting everything brought down the neighbours
The choice between accepting, isolating and rejecting looks like a spreadsheet matter. The internet has already been through it, with consequences. Routers exchange routes in messages of a protocol called BGP. The original rule was severe: if a message arrives with a malformed attribute, end the whole session with whoever sent it.

RFC 7606, from 2015, explains why the rule was changed. Ending the session also threw away the **valid** routes that came through the same connection. And there was something worse. A router could pass on, without checking, an attribute it did not recognise. The defect blew up only far away, at a router that did recognise it, and the session that was ended was not even with the culprit [@rfc7606, section 1].

The document lists four responses, from strongest to weakest, and says which to use in each case [@rfc7606, sections 2 and 3].

| Response in RFC 7606 | What happens | Relative in this lesson |
|---|---|---|
| end the session | nothing else gets through | reject the whole source |
| disable one family of routes | only that group stops | stop one table |
| treat as withdrawn | the routes in that message leave | isolate the load |
| discard the attribute | the rest of the message goes on | accept and notify |

The third column is ours. Three decisions made there are useful here.

- **Discarding has a condition.** It is allowed only when the attribute does not affect the choice or the installation of a route. In our terms: ignore a column when nobody uses it to decide.
- **With several defects in the same message, the strongest response applies** [@rfc7606, section 3, item h].
- **Whoever isolates must keep the evidence.** The router must log the whole malformed message, and somebody should investigate the cause [@rfc7606, section 6].

The same section admits the price. Treating as withdrawn can leave routing **inconsistent** inside the network, because some received the route and others did not [@rfc7606, section 6]. Isolating a load does this to your numbers: thirteen shops go into the total, and the fourteenth waits.

## Each reader's response
The function in the first pass looks at the whole table. The definition in this lesson looks at who reads. The program below works out both. When a column goes from `int32` to `int64`, it notifies instead of isolating, because no value is lost.

::: experimento One change, three answers
```python rodar
width = {"int32": 1, "int64": 2}
order = ["accept", "notify", "isolate", "reject"]


def grade(field, before, after, pk):
    if field not in after:
        return "reject" if field == pk else "isolate"
    if field not in before:
        return "notify"
    a, d = before[field], after[field]
    if a == d:
        return "accept"
    widened = width.get(a, 9) < width.get(d, 0)
    return "notify" if widened else "isolate"


def respond(before, after, pk, used=None):
    fields = set(before) | set(after)
    if used is not None:
        fields &= used | {pk}
    grades = [grade(c, before, after, pk) for c in fields]
    return max(grades, key=order.index)


before = {"id": "int32", "amount": "int32", "district": "text"}
after = {"id": "int64", "amount": "int32", "voucher": "text"}
readers = {"till": {"amount"}, "deliveries": {"district"}}

print("whole table:", respond(before, after, "id"))
for name, used in readers.items():
    print(name + ":", respond(before, after, "id", used))
```
:::

The source widened `id`, created `voucher` and removed `district`. For the whole table, the answer is to isolate. For the till's dashboard, which uses only `amount` and the key, a notice is enough. The one that needs to stop is the deliveries dashboard.

This opens a way out that the single rule hides: store the load for those who do not use `district`, and hold back only what feeds deliveries. The way out has a price. You have to know **which columns each reader uses**, and that list ages. [aula:catalogo] shows how to extract it from real queries. If you do not have the list, the honest answer is the one for the whole table.

## A week of testing does not guarantee the schema
Many teams write the agreement by looking at a few days of data. "The column has only numbers, so it is a number." Suppose one row in a thousand brings a letter, and rows are independent. The chance of **not** seeing the letter in $m$ rows is $(1-q)^m$, with $q = 0.001$.

::: experimento The rare case the test did not see
```python rodar
from math import ceil, log

q = 1 / 1000
per_day = 200
for days in (1, 3, 7, 15):
    clean = (1 - q) ** (per_day * days)
    print(f"{days:2} days of testing: case missed {clean:.0%}")
rows = ceil(log(0.05) / log(1 - q))
print("to see it with 95% chance:", rows, "rows")
```
:::

With 200 rows a day, a clean week happens a quarter of the time, even with the defect there. And the sum is optimistic. Rare cases come in groups: the shop that opens only in December, the contract signed at the end of the year. The sample tells you what **has already appeared**. Only the source knows what may appear.

# linhas
## Lines 9 to 13: the most serious wins, in any order
The function tests for a missing field before a different type. What if a load brings both problems? The answer comes from the first question that says "yes". It is worth checking that this is not luck.

::: teorema The strongest response does not depend on the order
Give each elementary change a grade on a totally ordered scale: accept < notify < isolate < reject. Define the response to the load as the **highest** grade among its changes. Then the result is the same in any order of examination, examining a change twice alters nothing, and adding a reader or a change never softens the response.
:::
::: demonstracao
The maximum of two grades is commutative, associative and satisfies $\max(x, x) = x$. Applied repeatedly to a list, it returns the largest element, whatever the order and the repetition. When an element $y$ is added, the new result is $\max(m, y) \ge m$, where $m$ was the previous one.

The function in the first pass computes this maximum because it asks from the highest grade to the lowest and stops at the first "yes". If somebody swaps the two `if` lines, a load with no `id` and a changed type becomes isolated, and the theorem no longer holds for the code.
:::

RFC 7606 wrote the same rule in one line [@rfc7606, section 3, item h]. When your list of checks goes past three, prefer the `max` in the previous program to a sequence of `if` lines. The order of the `if` lines is a rule nobody sees.

Isolating is the third grade of four for a reason. Rejecting erases your chance to examine. Accepting erases the chance to go back. Isolating keeps both, and that is why it serves as the default for what nobody foresaw.

## Line 4: when one type fits in another
"Widening is safe" holds for some pairs of types. The test is the second condition of the definition: two different values can never become the same one.

::: teorema An integer that fits in a floating-point number
A binary floating-point format with $p$ bits of precision represents every integer from $-2^p$ to $2^p$, and does not represent $2^p + 1$. Hence all signed integers of $b$ bits fit in it if, and only if, $b - 1 \le p$.
:::
::: demonstracao
An integer $n$ with $0 < n < 2^p$ is written with at most $p$ binary digits, and fits in the precision. The number $2^p$ itself is a power of two, and fits with one digit. The sign takes a separate bit.

The number $2^p + 1$ is odd and needs $p + 1$ digits, from its first 1 to its last. It does not fit in $p$, and becomes a neighbour.

Integers of $b$ bits run from $-2^{b-1}$ to $2^{b-1} - 1$. If $b - 1 \le p$, all of them are in the safe range. If $b - 1 \ge p + 1$, then $2^{b-1} - 1 \ge 2^{p+1} - 1 \ge 2^p + 1$, and the number that does not fit is among them.
:::

32-bit floating point has $p = 24$, and 64-bit has $p = 53$. So `int32` fits in `double`. It does not fit in `float`. And `int64` fits in neither.

::: experimento The first integer to be lost
```python rodar
import struct


def fits(number, layout):
    packed = struct.pack(layout, float(number))
    return int(struct.unpack(layout, packed)[0]) == number


def first_lost(layout, bits):
    limit = 2**bits
    assert all(fits(n, layout) for n in range(limit - 999, limit + 1))
    return next(n for n in range(limit, limit + 9) if not fits(n, layout))


print("32-bit float loses", first_lost("f", 24))
print("64-bit float loses", first_lost("d", 53))
account = 9007199254740993
print("account", account, "becomes", int(float(account)))
```
:::

The program checks the thousand integers before each limit; the guarantee for all of them comes from the proof. The last line is the one that hurts. A 16-digit account number changed owner, with no error on the screen.

```svg alt="Four types linked by arrows. int32 fits in int64 and in double; float fits in double. int32 to float and int64 to double lose values" legenda="An integer fits when its bits, without the sign, do not exceed the precision of the target. Solid arrow: no value is lost. Dashed line with an X: two integers can turn into the same one."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="20" y="40" width="130" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85.0" y="61" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">int32</text><text x="85.0" y="81" fill="#a9b7c6" font-size="15" text-anchor="middle">31 bits</text><rect x="20" y="190" width="130" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85.0" y="211" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">int64</text><text x="85.0" y="231" fill="#a9b7c6" font-size="15" text-anchor="middle">63 bits</text><rect x="250" y="40" width="130" height="50" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="315.0" y="61" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">float</text><text x="315.0" y="81" fill="#a9b7c6" font-size="15" text-anchor="middle">24 bits</text><rect x="250" y="190" width="130" height="50" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="315.0" y="211" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">double</text><text x="315.0" y="231" fill="#a9b7c6" font-size="15" text-anchor="middle">53 bits</text><g fill="none" stroke-width="3"><path d="M85 92v90M79 173l6 9 6-9" stroke="#34d399"/><path d="M315 92v90M309 173l6 9 6-9" stroke="#34d399"/><path d="M152 78L244 200M243 188l1 12-12-3" stroke="#34d399"/></g><g fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 6"><path d="M152 62h92"/><path d="M152 215h92"/></g><g stroke="#fb8b8b" stroke-width="4"><path d="M190 54l16 16M206 54l-16 16M190 207l16 16M206 207l-16 16"/></g><text x="198" y="38" fill="#fb8b8b" font-size="15" text-anchor="middle">loses</text><text x="198" y="246" fill="#fb8b8b" font-size="15" text-anchor="middle">loses</text><text x="76" y="142" fill="#34d399" font-size="15" text-anchor="end">fits</text><text x="326" y="142" fill="#34d399" font-size="15" text-anchor="start">fits</text><text x="214" y="130" fill="#34d399" font-size="15" text-anchor="start">fits</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M152 78L244 200"/></circle></svg>
```

The specifications do not agree on what to let through.

| Change | Avro 1.12 | Iceberg | Delta |
|---|---|---|---|
| `int` to `long` | allows | allows | allows |
| `int` to `float` | allows, **with loss** | no | no |
| `int` to `double` | allows | no | allows |
| `long` to `double` | allows, **with loss** | no | no |
| `float` to `double` | allows | allows | allows |
| number to text | no | no | no |

The rules come from Avro's schema resolution [@avrospec, section Schema Resolution], Iceberg's schema evolution [@icebergspec, section Schema Evolution] and the Delta protocol's type widening [@deltaprotocolo, section Type Widening], read on 30 December 2026. The "with loss" marks are a conclusion from the theorem. Avro says the reader **may** receive the promoted value. It is up to you to know whether it survives.

Iceberg also keeps a subtlety that shows how much care is needed. It forbids promoting the type of a column used to partition the table when the promotion would change the result of the partitioning. The number 34 and the text "34" fall into different buckets [@icebergspec, section Schema Evolution]. The column would be right, and the search would look in the wrong bucket.

## Line 9 again: by name, by position or by number
The challenge in the first pass stopped at a suspicion: `amount` vanished, `total` appeared, ask the source. The reason is that a name does two jobs. It **identifies** the column and **describes** it to people. When the description improves, the identity is lost.

The mirror problem is worse. The chain of shops had a `note` column, with a remark about the garment. It was deleted. Months later, another team created a `note` column, with the customer's rating. They are two columns with one name.

::: experimento The old remark returns as a rating
```python rodar
import duckdb
import pyarrow as pa
import pyarrow.parquet as pq


def save(path, columns):
    fields, values = [], []
    for number, name, kind, data in columns:
        mark = {"PARQUET:field_id": str(number)}
        fields.append(pa.field(name, kind, metadata=mark))
        values.append(pa.array(data, kind))
    table = pa.table(values, schema=pa.schema(fields))
    pq.write_table(table, path)


whole, text = pa.int64(), pa.string()
save(
    "1.parquet",
    [
        (1, "item", whole, [1, 2]),
        (2, "note", text, ["torn", "ok"]),
    ],
)
save("2.parquet", [(1, "item", whole, [3])])
save(
    "3.parquet",
    [(1, "item", whole, [4]), (3, "note", text, ["9.5"])],
)

files = "['1.parquet', '2.parquet', '3.parquet']"
by_name = f"read_parquet({files}, union_by_name = true)"
by_number = f"""read_parquet({files}, schema = MAP {{
    1: {{name: 'item', type: 'BIGINT', default_value: NULL}},
    3: {{name: 'note', type: 'VARCHAR', default_value: NULL}}
}})"""
for title, source in (("name", by_name), ("number", by_number)):
    rows = duckdb.sql(f"from {source} order by item").fetchall()
    print("by", title, rows)
```
:::

Read by name, "torn" comes back to life as the rating of item 1. Read by number, the old files answer empty, which is the truth: nobody had rated those garments. The files are identical in both cases. What changed is what the reader uses to match columns.

```svg alt="Three files: in January the note column is number 2; in May there is no note; in August note is number 3. By name, the read brings back torn; by number, it brings empty" legenda="Two columns had the same name at different times. Read the two bands below: by name, January's remark comes back as if it were a rating; by number, it does not."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="72" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">January</text><path d="M14 34h96l20 20v56H14z" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="70" y="66" fill="#f472b6" font-size="15" text-anchor="middle" font-weight="700">no. 2 · note</text><text x="70" y="94" fill="#e6edf3" font-size="15" text-anchor="middle">torn</text><text x="200" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">May</text><path d="M142 34h96l20 20v56H142z" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="198" y="66" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">no note</text><text x="328" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">August</text><path d="M270 34h96l20 20v56H270z" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="326" y="66" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">no. 3 · note</text><text x="326" y="94" fill="#e6edf3" font-size="15" text-anchor="middle">9.5</text><rect x="14" y="134" width="372" height="62" rx="8" fill="#17202c"/><text x="24" y="158" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">reading by name</text><text x="72" y="184" fill="#fb8b8b" font-size="15" text-anchor="middle">torn ✗</text><text x="200" y="184" fill="#a9b7c6" font-size="15" text-anchor="middle">empty</text><text x="328" y="184" fill="#34d399" font-size="15" text-anchor="middle">9.5 ✓</text><rect x="14" y="212" width="372" height="62" rx="8" fill="#17202c"/><text x="24" y="236" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">reading by no. 3</text><text x="72" y="262" fill="#34d399" font-size="15" text-anchor="middle">empty ✓</text><text x="200" y="262" fill="#34d399" font-size="15" text-anchor="middle">empty ✓</text><text x="328" y="262" fill="#34d399" font-size="15" text-anchor="middle">9.5 ✓</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.8s" repeatCount="indefinite" path="M328 112V252"/></circle></svg>
```

::: teorema Reading by number survives a new name, a new order and a reappearance
Suppose each column receives, at birth, a number never used before, and each file stores the number of each column. Reading column $i$ in a file returns exactly what was written as column $i$, or empty if the file does not have it, after any sequence of renames, reorderings, removals and additions.
:::
::: demonstracao
Renaming and reordering change the name and the place in the table's schema. They do not alter the number or the files. Removing takes the number out of the schema and does not return it to the list of free ones. Adding uses a new number, different from all that have ever existed, and therefore different from all that are in the files. So, in each file, the number $i$ appears only if it was written for column $i$.
:::

The phrase "never used before" carries the proof. Iceberg selects columns in data files by number, and requires a rename to change the name and keep the number [@icebergspec, sections Schema Evolution and Column Projection]. Delta has a similar mode, column mapping: each column gets a number and a fixed physical name, separate from the name people see [@deltaprotocolo, section Column Mapping]. It is a feature that has to be switched on for the table. Without it, matching is by name.

The number does not solve everything. Someone who deletes `amount` and creates `total` with the same meaning, instead of **renaming**, gets a new column that is empty in the past. The format records the intention of whoever gave the command. If the change comes from outside, in a file, nobody gave any command, and the question to the source is still needed.

## What `merge` really writes
The new column seems to appear in the whole table. No old file was touched. You can see this in the log.

::: experimento Two versions, one old file intact
```python rodar
import json
import pyarrow as pa
from deltalake import write_deltalake

old = pa.table({"id": [1], "amount": [30]})
new = pa.table({"id": [2], "amount": [45], "voucher": ["CHEERS"]})
write_deltalake("lake", old)
write_deltalake("lake", new, mode="append", schema_mode="merge")

for version in (0, 1):
    print("version", version)
    with open(f"lake/_delta_log/{version:020}.json") as log:
        for line in log:
            action, body = next(iter(json.loads(line).items()))
            if action == "metaData":
                fields = json.loads(body["schemaString"])["fields"]
                print("  schema:", [c["name"] for c in fields])
            elif action in ("add", "remove"):
                print("  file:", action)
```
:::

The second version has a new schema and **one** added file. There is no `remove`. The reader fills in the empty values on the old rows, at reading time. This explains why adding is cheap for a table of any size. It also explains why the empty value is ambiguous: "there was no voucher" and "the column did not exist yet" arrive looking the same. If the difference matters, record the date the column was born. Iceberg offers another way out, an initial value fixed when the field is added and that cannot change afterwards [@icebergspec, section Schema Evolution].

# quebre
## The change no check can see
The first pass ended with a strong statement: a change of meaning escapes any schema check. More can be proved. It also escapes a check that reads **every value**.

::: teorema The same bytes, two meanings
No program that receives only the files, today's and all the earlier ones, can always decide whether the unit of a column has changed.
:::
::: demonstracao
Imagine two worlds. In both, 100 days of values near 4,500 arrive and, on day 101, values near 45. In the first world, the source moved from pence to pounds, and the garments cost the same. In the second, the unit is the same, and the shop held a clearance at 45 pence.

The files are identical byte for byte. The program receives the same input and gives the same answer in both. In one of them, it is wrong.
:::

The program can **suspect**, and it should: a hundredfold jump in one day deserves isolation. What it cannot do is conclude. The missing information has to come from outside the file, and there are three routes: the unit in the column name, such as `amount_pence`; a control total worked out by the sender; or a person who answers for the column.

## The new column may be the one that should not arrive
"Accept and notify" protects today's readers. It does not protect the people inside the data. Suppose Monday's new column is called `customer_tax_id`. Under the first pass's rule, it gets in, is copied to the clean table, goes to the test copy and to the file the advertising agency receives. The notice arrives afterwards.

Brazil's data protection law, the LGPD, limits processing to the minimum necessary for the purpose [@lgpd, art. 6, III]. A column nobody asked for has no declared purpose. A practice of the author's helps: **the field gets in by name**. The list says what goes through, and not what stays out. An unknown column does not bring down the load, and it does not travel either.

| | Stores the agreed columns | What it does with the unknown one |
|---|---|---|
| accept everything | yes | copies name and values |
| reject everything | no | stops the day |
| **get in by name** | yes | records name, type and day, **without the values**, and notifies |

The third row refines the "accept and notify" response. The price is losing the past: if in March somebody decides that `voucher` matters, January's values will exist only if the source still has them. In a source that holds no personal data, copying everything into the raw layer may be the better choice. Whether there is a legal basis to keep it is for the person responsible for data protection to decide, and not for this lesson. [aula:lgpd] deals with that.

## Twenty-three mornings with the same notice
The subject of this message did not change between 3 and 25 November. It arrived at 6:10am, every day, for 31 people.

*[data] 1 load isolated. See tray.*

Volta e Meia is a chain of 14 second-hand clothes shops. People leave clothes on consignment and receive a share when the garment sells. The chain, the people and the numbers are made up.

On the 25th, the chain paid the month's consignments. On the 26th, Iolanda rang the shop in Santa Rosa. She had sold eleven garments and received nothing. The assistant looked at the screen and said everything was fine in the system. By midday, nine more people had called.

**What was in the tray.** The `payout` column held a number, 50, which meant 50%. On 3 November, the till program began to accept another kind of agreement, and the column became text: `"50%"` or `"£30"`. Santa Rosa was the pilot shop. The rule saw the changed type and isolated that shop's load, as it should. It isolated it again the next day, and on the other twenty-one. Left out were 290 sales by 41 people, with £6,970 to pay. The chain's total fell by 5.9%.

### Four people who did their part
- **Lívia** wrote the rule. She saw the notice on the 3rd and assumed it was the turn of Bento, with whom she shares the tray. The number management follows is "errors in the sales table", and it stood at zero.
- **Bento** saw the notice on the 4th. As it had already rung the day before, he supposed Lívia was dealing with it.
- **Caetano** looks after the till program. He **did tell people**. The release note has 22 lines, and the 14th says "payout field accepts a fixed amount". To him, the field belongs to the screen.
- **Eunice** pays the consignments. She noticed that the month was 6% weaker and put it down to the rain.

None of them could see the whole scene. The notice said there was **one load**. Had it said "Santa Rosa has had no payouts for 9 days; 17 people will not be paid on the 25th", any of the 31 would have got up from their chair.

```svg alt="Above, 23 identical notices, from 3 to 25 November. Below, bars that grow every day up to £6,970" legenda="The notice is always the same size; what it should show keeps growing. The bars assume the same amount per day, as an illustration."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="20" y="28" fill="#a9b7c6" font-size="15" text-anchor="start">the notice, the same every day</text><rect x="20.0" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="35.8" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="51.6" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="67.4" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="83.2" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="99.0" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="114.8" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="130.6" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="146.4" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="162.2" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="178.0" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="193.8" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="209.6" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="225.4" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="241.2" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="257.0" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="272.8" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="288.6" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="304.4" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="320.2" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="336.0" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="351.8" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="367.6" y="42" width="12" height="16" rx="2" fill="#facc15"/><text x="20" y="80" fill="#a9b7c6" font-size="15" text-anchor="start">3 Nov</text><text x="380" y="80" fill="#a9b7c6" font-size="15" text-anchor="end">25 Nov</text><text x="20" y="116" fill="#a9b7c6" font-size="15" text-anchor="start">money waiting in the tray</text><rect x="20.0" y="225.8" width="12" height="10.2" fill="#fb8b8b"/><rect x="35.8" y="221.7" width="12" height="14.3" fill="#fb8b8b"/><rect x="51.6" y="217.5" width="12" height="18.5" fill="#fb8b8b"/><rect x="67.4" y="213.3" width="12" height="22.7" fill="#fb8b8b"/><rect x="83.2" y="209.1" width="12" height="26.9" fill="#fb8b8b"/><rect x="99.0" y="205.0" width="12" height="31.0" fill="#fb8b8b"/><rect x="114.8" y="200.8" width="12" height="35.2" fill="#fb8b8b"/><rect x="130.6" y="196.6" width="12" height="39.4" fill="#fb8b8b"/><rect x="146.4" y="192.4" width="12" height="43.6" fill="#fb8b8b"/><rect x="162.2" y="188.3" width="12" height="47.7" fill="#fb8b8b"/><rect x="178.0" y="184.1" width="12" height="51.9" fill="#fb8b8b"/><rect x="193.8" y="179.9" width="12" height="56.1" fill="#fb8b8b"/><rect x="209.6" y="175.7" width="12" height="60.3" fill="#fb8b8b"/><rect x="225.4" y="171.6" width="12" height="64.4" fill="#fb8b8b"/><rect x="241.2" y="167.4" width="12" height="68.6" fill="#fb8b8b"/><rect x="257.0" y="163.2" width="12" height="72.8" fill="#fb8b8b"/><rect x="272.8" y="159.0" width="12" height="77.0" fill="#fb8b8b"/><rect x="288.6" y="154.9" width="12" height="81.1" fill="#fb8b8b"/><rect x="304.4" y="150.7" width="12" height="85.3" fill="#fb8b8b"/><rect x="320.2" y="146.5" width="12" height="89.5" fill="#fb8b8b"/><rect x="336.0" y="142.3" width="12" height="93.7" fill="#fb8b8b"/><rect x="351.8" y="138.2" width="12" height="97.8" fill="#fb8b8b"/><rect x="367.6" y="134.0" width="12" height="102.0" fill="#fb8b8b"/><path d="M16 238h368" stroke="#a9b7c6" stroke-width="2"/><text x="20" y="260" fill="#fb8b8b" font-size="15" text-anchor="start">£303</text><text x="380" y="260" fill="#fb8b8b" font-size="15" text-anchor="end">£6,970</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M26 50H374"/></circle></svg>
```

### The quick way out paid the wrong amount
At 2pm, Caetano offers a repair. "Strip the symbol and convert. In ten minutes everybody is paid." There are 283 rows with `"50%"`, and they would come out right. The other seven say `"£30"`. Without the symbol they become 30, and the payment would read them as 30%. Those seven garments added up to £1,400. The chain would pay £420 where it owed £210, and nobody would notice, because the mistake favours the person being paid.

It is the case of the text `"45"` that got in quietly in the experiment with six loads. The conversion works, and the meaning stayed behind with the symbol.

### What they chose, and who paid
There were three routes on the table.

**Open the door.** Convert what can be converted and carry on. Santa Rosa is paid today, and the next unexpected format gets in with no questions asked.

**Lock the chain.** If any load has been isolated for more than a day, no shop is published. Nobody ignores the tray any more. Thirteen shops and hundreds of people wait for a defect that is not theirs.

**Give the tray a deadline and a name.** Eunice pays Santa Rosa by hand, from the shop's receipts. The rule gains a maximum age of one working day; beyond that, the payment list does not close, and the phone that rings is Lívia's or Bento's, in alternate weeks. And six columns that decide money gain an agreement: Caetano asks before he changes them. In all the others, he remains free.

They took the third. Eunice lost two days to receipts. Lívia had to write, in the monthly report, that the error-free table was hiding 23 days of absence. Caetano held back the new agreement in the other thirteen shops for two weeks, and the feature missed part of December's trade. He said he was paying for other people's tray. He was partly right.

The second route would be better if the sums were not separated by shop, because then an incomplete total would mislead everybody. And the first works when the conversion was agreed with the person who created the format, and tested with the seven hard cases.

### What research helps us see
Christopher Bogart and colleagues compared open source software communities and what each expects of someone who breaks compatibility. The conclusion of the abstract, which is what we read, describes the scene: different norms **shift the cost** of the change among the parties [@bogart2021]. At Volta e Meia, the unwritten norm was "the source changes, the readers cope". The cost moved from desk to desk until it stopped at somebody who had no desk there: Iolanda.

And the 31 recipients? The experiment told in [aula:assincrono] suggests that each person answers less when they see many others on the list. There is research that goes against the usual pessimism about groups. Richard Philpot and colleagues analysed 219 public conflicts filmed in three countries. In 90.9% of them, **somebody** intervened, and the chance of help rose with the number of people present [@philpot2020, p. 10 and 13 of the manuscript]. Both can be true: each person helps less, and the group helps more.

Why did nobody help here? The bridge is ours, and not the study's. In a street conflict, people nearby **see** somebody in danger. The 6:10am notice showed nobody. Before you conclude that a team does not care, ask whether the notice let them see the person.

::: exercicio Rewrite the notice
Write the 6:10am message for 5 November, in up to four lines. Say who receives it as well. You have access to the isolated sales and to the payment calendar.
:::
::: solucao
One version, sent to Lívia, copied to Bento and Eunice: *"Santa Rosa has been out of the sales table for 2 days. The payout field arrived as text (`"50%"`, `"£30"`). If we do not sort this out by the 24th, people who sold there will not be paid on the 25th. Lívia, it is your week: talk today to Caetano, who changed the field in the release of the 3rd. If there is no answer by 10am tomorrow, I block the payment list and tell Eunice."*

**Marking, 0 to 5.** Says who goes without what, and when (2). Gives the change observed, with an example of the value (1). Has one name, and not a group (1). Says what happens by itself if nobody acts (1). Lose a point for "Caetano broke the load": he changed a field that nobody had told him was used for payment.
:::

**One step up.** A specialist asks, of every design with isolation, three things: who opens the tray, how soon, and who is waiting inside it. The person who runs the chain looks at their own dashboard. They asked for "zero errors in the table" and got exactly that. The rule took the error out of the table and put it where management was not looking. The missing indicator is the age of the oldest isolated load, with the name of the shop.

## Where the three responses do not reach
- **The change that travels with the right one.** The source gives notice, the new field gets in, the type matches, and the process behind it has changed. Only conversation reaches that.
- **The sum of small changes.** Each one is accepted. After twenty, the table has 60 columns, half of them empty. Review the whole schema once a year.
- **The reader nobody knows.** The definition speaks of "all its readers". A spreadsheet connected to the table in 2023 reads it too.

::: limite What we did not find
In this search we found no study that compares teams that accept, isolate or reject changes and measures the damage of each choice. What we present about responding by kind of change is documented practice, an internet standard and the theorems in this lesson. The frequency of changes comes from one company.
:::

# agora
## Exercises, from the counter to the qualifying exam
::: exercicio 1. Safe for whom?
A swimming school receives a spreadsheet of students with `student_id`, `name`, `class` and `birth_date`. The source replaces `birth_date` (a date) with `age` (a number). Three readers use the table: the register (`name`, `class`), the monthly fee (`student_id`, `class`) and the choice of the children's pool (`birth_date`). Give the response for each one and for the table.
:::
::: solucao
Register and fee: accept with a notice, because no column they use has changed. Children's pool: isolate. For the whole table, isolate, which is the highest grade.

Converting `birth_date` to `age` loses information: many dates become the same age, and an age goes out of date by itself. The second condition of the definition fails. Going back, from `age` to `birth_date`, is impossible. The question for the source: "can you keep both columns?".
:::

::: exercicio 2. Does it fit?
Say which changes keep every value: (a) 16-bit integer to 32-bit `float`; (b) 64-bit integer to `double`; (c) `decimal(10,2)` to `decimal(12,2)`; (d) `decimal(10,2)` to `decimal(10,4)`; (e) date to date with time.
:::
::: solucao
(a) Yes: $16 - 1 = 15 \le 24$. (b) No: $63 > 53$. (c) Yes: there are more digits in total and the same decimal places. (d) No: with the same total, two more decimal places take two digits from the whole part, and 12345678.90 no longer fits. (e) Yes as a value, with a hidden choice: which time do you put in? If it is midnight, "before midday on the 5th" now includes everything that happened on the 5th. The value fits, and the condition about meaning calls for a conversation.
:::

::: exercicio 3. Translate without guessing
Go back to the Volta e Meia chain. Write the query that works out what to pay for `"50%"` and `"£30"`, and leaves **empty** whatever it does not recognise.
:::
::: solucao
```sql rodar
create table arrived (item int, price int, payout text);
insert into arrived values
    (1, 100, '50%'), (2, 200, '£30'), (3, 80, '40%'),
    (4, 60, 'half');

select item, price, payout,
    case
        when regexp_full_match(payout, '[0-9]+%')
            then price * replace(payout, '%', '')::int // 100
        when regexp_full_match(payout, '£[0-9]+')
            then replace(payout, '£', '')::int
    end as to_pay
from arrived
order by item;
```
The `CASE` has no `ELSE`. "half" comes out empty, and that row goes to the tray alone, without dragging the shop along. An `ELSE price / 2` would pay the person today, and would hide every future format behind a guess.

Before you use it: who decides whether the fixed amount is per garment or per sale? The query assumes per garment.
:::

::: exercicio 4. The common schema of many files
A folder has files with different schemas. Write a function that works out the common schema: the union of the columns, with the wider type among integers and the word `conflict` when the types do not match. Show that the order of the files does not alter the result, including with three files.
:::
::: solucao
```python rodar
width = {"int32": 1, "int64": 2}


def join_types(a, b):
    if a == b or b is None:
        return a
    if a is None:
        return b
    if a in width and b in width:
        return max(a, b, key=width.get)
    return "conflict"


def common_schema(files):
    common = {}
    for fields in files:
        for name, kind in fields.items():
            common[name] = join_types(common.get(name), kind)
    return dict(sorted(common.items()))


jan = {"id": "int32", "amount": "int32"}
feb = {"id": "int64", "amount": "int32", "voucher": "text"}
mar = {"id": "int32", "amount": "text"}
print(common_schema([jan, feb, mar]))
print(common_schema([mar, feb, jan]))
```
`join_types` is a maximum in an order: absent, then `int32`, then `int64`, and `conflict` above everything. Text sits beside the integers, and the lowest grade above both is `conflict`. It remains to check that `conflict` is preserved. In both directions, `join_types("conflict", x)` returns `conflict` for any `x`: if they are equal, it returns the value itself; if not, `conflict` is not in `width` and falls to the last line. The function always returns the lowest grade that sits above both. That operation is commutative and associative in any order where it exists, and the sequence of files stops mattering.

A version that returned `text` on a conflict would not depend on the order either. It would only swap a warning for silence.
:::

::: exercicio 5. How long until the first fright
A source changes the type of `amount` to text on Monday. All the values are whole numbers, except those with pence, one row in 500. A hundred rows arrive each day. The package converts whole-number text and refuses the rest. (a) What is the chance that Monday's load gets through? (b) On average, on which day does the first refusal appear? (c) What do you change so as to know on Monday itself?
:::
::: solucao
(a) $(1 - 1/500)^{100} \approx 0.819$. It gets through four times out of five.

(b) The chance of a refusal on a given day is about $0.181$, and the number of days until the first follows the geometric distribution, with mean $1/0.181 \approx 5.5$ days. In 55% of cases, the first three days go by clean, and the refusal appears far from the cause.

(c) Compare the **schema** before writing. The change of type happened on Monday, for every row. Only the value that gives it away is rare.
:::

::: exercicio 6. Qualifying exam: the network that cannot stop
A fictional centre for 40 taxi cooperatives receives trips in a single table. Facts: (1) each cooperative chooses its own system, and there are 9 suppliers; (2) on average, a schema changes every 12 days; (3) drivers are paid every Friday at 4pm; (4) a demand analysis uses the table every hour and tolerates one missing day; (5) the column `passenger_phone` appeared in one cooperative last week; (6) the team has three people and nobody works at the weekend; (7) the director asks for "no load rejected".

Write the schema change policy on one page. Say what it does not solve.
:::
::: solucao
**Responses, by reader.** Payment uses four or five columns; they go on a list, and any change to them isolates that cooperative's load. The demand analysis accepts an extra column, and accepts a day without one cooperative, provided the screen says how many of the 40 got in.

**The clock.** The tray's maximum age comes from Friday at 4pm, and not from a round number. A load isolated on Thursday morning has a day. One isolated on Friday at 2pm has two hours: the cooperative is told that its payment will go out on Monday, with an amount worked out from the old format until then, if it agrees. At the weekend nobody looks, and the policy says so.

**The phone number.** It is not accepted with values. The centre records name, type and day, asks the cooperative why it sends it and requests that it stop. What has already been copied goes to the person responsible for data protection to decide.

**The director's sentence.** "No load rejected" can be met by accepting everything, and that makes payment worse. Propose another: "no driver finds the gap before we do".

**The 9 suppliers.** A change every 12 days across 40 cooperatives means the same supplier changes several at once. Agreeing notice with 9 companies yields more than with 40.

**What it does not solve.** Change of meaning; a cooperative that changes on Friday at 3:50pm; and the dependence on the list of payment columns, which somebody has to maintain.

**Marking, 0 to 10.** Separates the two readers (2). Takes the deadline from the payment calendar (2). Handles the phone number without copying values and without deciding the legal part (2). Answers the director with another indicator (1). Notices that the cause clusters by supplier (1). Says what happens at the weekend (1) and what the policy does not reach (1). Anyone who proposes "a single compulsory schema in 30 days" without saying with what power stays below 5.
:::

## A small study, with the log you already have
**Question.** In your organisation, which schema changes arrived over the last year, and how long did each take to be noticed by people?

**Method.** Read the schemas stored with each version of the table or with each file. Compare neighbouring versions and classify: extra column, missing column, widened type, changed type, changed name. For each change, look for the first message, task or correction that mentions it. The gap between the two dates is the time to notice.

**Data.** One row per change, with source, class, day it arrived, day somebody spoke of it and who spoke: the source, the data team or the users.

**Threats to validity.** A change of meaning leaves no trace in the schema, and falls outside the count. A change nobody has noticed to this day goes in with an unknown time; removing it makes the average time look shorter. Corridor conversations have no date.

**Why it is worth it.** The last column. If most changes were found by users, you have the argument for the conversation in [aula:confirmarorigem].

# lembrar
## What is proof, what was measured and what is choice
**Proved here.** The strongest response does not depend on the order of examination. An integer of $b$ bits fits in floating point when $b - 1 \le p$. Reading by number survives a change of name, provided no number is reused. No program that reads only the files can always decide whether the unit has changed.

**Observed here.** What `deltalake` 1.7.0 accepts and refuses, and what DuckDB reads by name and by number. Another version may change this.

**Measured by others.** Google's frequencies, in one company; the 100 problems in open projects; the tactics of 25 people interviewed. None of these numbers describes your source.

**Choice.** Isolating what nobody foresaw, recording an unknown column without its values and giving the tray a maximum age are recommendations of this lesson. They have a price, and you may disagree for good reasons.

**How far we read.** Of the 15 works in this lesson, three were read only in the abstract: the one on Hecataeus, the one on open source communities and the one on language models. Of the others, we read the parts named in the sources.

## The debate: tolerant or strict
::: debate Accept with tolerance or insist on the format?
**Tolerate.** Worlds with many sources and no shared boss depend on it. Whoever rejects everything stops receiving. The weak schema was used by 11 of the 25 people heard by Overeem, nearly always because it takes little work at the start [@overeem2021, p. 14].

**Insist.** An accepted defect becomes a habit, and others come to depend on it. The internet's architecture board describes this cycle and observes that systems tend towards one of two extremes: almost all strict or almost all permissive [@rfc9413, sections 4.1 and 4.2].

**Where each side wins.** The RFC itself separates two things the debate mixes up: tolerating the unexpected and planning for **extension**. A format that says beforehand what to do with an unknown field makes that field expected [@rfc9413, section 2.2]. That is what your list of responses does. It is neither tolerant nor strict: it is written beforehand.
:::

## Open questions
::: aberto When does a translation written by a model deserve trust?
Roman Malyi and Pavlo Serdyuk tested language models for recommending how to evolve a schema, and report that the type and quality of the context supplied change the answer a good deal [@malyi2025]. The two-worlds theorem holds for these models too: without outside information, the unit remains undecidable. A feasible study: gather real changes in which the source confirmed the meaning, ask a model for the translation without showing the answer, and count separately the errors of **form**, which a test catches, and those of **meaning**. The main threat is that the model has seen the open project the example came from.
:::
::: aberto How much does an isolated load cost per hour?
Teams measure errors in the table. The cost to those who wait in the tray hardly appears in any indicator. To measure it, link each isolated load to the decision it feeds and record what was delayed. The difficulty is the counterfactual: some isolated loads would have done greater harm had they got through.
:::

## What would make this lesson change its advice
- If almost every change from your source is a new, harmless column, human review of each one becomes a ritual. Automate it and look at a sample.
- If the tray is never opened within a day, isolating is worse than rejecting loudly. The right choice assumes somebody looks.
- If source and reader belong to the same team and are released together, a test before release replaces almost all of this.

## Five questions for Monday
1. Where is the agreed schema written down, and when was it last compared with what arrives?
2. Which columns decide somebody's money, deadline or rights? Do the people who change them know that?
3. What is the oldest isolated load today, and who is waiting inside it?
4. If a column with personal data arrives tomorrow, how far does it travel before anyone sees it?
5. Who found the last change: the source, the data team or the person harmed?
