# ideia
## One small file decides what many large files mean
[aula:objeto] ended with a limit: the storage changes one key at a time, and never two together. A table has thousands of files. How can a change that touches thirty of them count as a whole or not at all?

The answer fits into one sentence. **Do not change the thirty. Change a single one, which says which thirty count.**

::: definicao Table with a log
A table is a set of data files that never change, plus a sequence of entries $c_0, c_1, \dots$ Each entry brings sets of files that come in, $E_v$, and that go out, $R_v$. The **state** at version $v$ is
$$ S_v = (S_{v-1} \setminus R_v) \cup E_v, \qquad S_{-1} = \emptyset $$
The table at version $v$ is the rows in the files of $S_v$, and nothing else.
:::

The end of the definition is the part most often forgotten. A file in the folder that is not in $S_v$ **is not part of the table**, even if it is full of perfect rows.

```python rodar
log = [
    [("in", "A")],
    [("in", "B")],
    [("out", "A"), ("in", "C")],
]


def state(log, version):
    valid = set()
    for commit in log[: version + 1]:
        for action, file in commit:
            if action == "in":
                valid.add(file)
            else:
                valid.remove(file)
    return sorted(valid)


disk = {"A", "B", "C", "X"}
for v in range(len(log)):
    valid = state(log, v)
    print(f"version {v}: valid {valid}, left over {sorted(disk - set(valid))}")
```

File `X` is on the disk and appears in no version. Somebody wrote it and crashed before making the entry. The Delta specification describes that path in two phases: first the data files, optimistically; then the entry, which creates the version [@deltaprotocolo]. A crash in the middle leaves litter, and not an error.

## The trick is older than the cloud
In 1977, Raymond Lorie proposed that a database keep two maps between pages and their place on the disk: one of the state being changed and another of the last good state. New pages go to new places and, at the end, the map is switched, with no data merged [@lorie1977]. We read the abstract. It is the same move: write to one side and switch the pointer.

Today's version keeps the map next to the data, in open files, with no database server in front. That is where the name comes from. The table is **open** because any program that can read the log and the files can use it, and because the rule for reading is published. "Break it on purpose" shows what that word does not promise.

The authors of Delta Lake tell why they needed it. Between 2014 and 2016, about half of their company's more serious support cases came from corrupting, mixing up or losing performance with loose files in the cloud, such as undoing the damage of a load that crashed halfway [@armbrust2020, p. 3411]. The account is informal, they say so themselves, and it comes from those who sell the solution.

## Where the deciding point sits
The formats agree on the idea and disagree about **where** the indivisible switch lives.

| Format | What is switched | Who makes sure only one succeeds |
|---|---|---|
| Delta Lake | the next numbered file in the log | the storage, with "write only if it does not exist" |
| Iceberg | the pointer to the current metadata file | a lock or a catalogue |
| Hudi | an entry on a timeline | a lock |
| DuckLake | rows in an ordinary database | the database's transaction |

The first three rows follow the comparison by Jain and colleagues, from 2023 [@jain2023, p. 2 and 3]. The fourth is from 2025 [@ducklake2025]. The world did not stop: the Delta specification now also accepts tables in which a catalogue ratifies each entry [@deltaprotocolo]. Choosing between formats is the subject of [aula:iceberg].

## Neighbours it gets confused with
- **Bucket versioning.** It keeps versions of **one** object. It does not know that thirty of them changed together.
- **Backup.** The log lets you go back while the old files exist, in the same folder. Whoever deletes the folder loses everything.
- **The database's change record.** It says which rows changed, for another system to follow. See [aula:cdc].
- **The Delta log from the inside.** Rebuilding it action by action is in [aula:deltalog], and not re-reading all of it, in [aula:checkpointdelta].

# imagine
## The book rules over the shelf
The scene with the incident book is right about what matters. Nobody tears out a page, and whoever reads from the start knows what counts.

It misleads in four ways.

**The block of flats has a porter.** Only the porter writes. An open table has no porter at all. Several people reach the book at once, each with their line ready, and all of them want to write on line 8. What settles it is the paper itself, which accepts only one. "Line by line" shows how.

**The key that went out is still on the shelf.** Whoever walks into the room and counts the keys, without opening the book, counts wrong. That is the most common defect with open tables.

**The book grows thick.** One day, reading from the start takes longer than fetching the key. Then somebody writes a summary up to page 200, and reading starts from there.

**The book has a language.** One day, somebody starts making entries with a new sign, which saves time. Whoever does not know the sign has to stop and ask. If they pretend to have understood, they hand over the wrong key.

# preveja
## The folder adds up wrong, and gives no warning
The table in the short part has two valid orders: 50 and 20. A colleague opens the folder with DuckDB and reads every Parquet file. What sum do they find?

```python rodar
import duckdb
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

lake = "lake/orders"
first = pa.table({"id": [1, 2], "amount": [50, 30]})
write_deltalake(lake, first)
new = pa.table({"id": [3], "amount": [20]})
write_deltalake(lake, new, mode="append")
DeltaTable(lake).delete("id = 2")

total = "SELECT count(*), sum(amount) FROM "
files = f"read_parquet('{lake}/*.parquet')"
print("by the folder:", duckdb.sql(total + files).fetchall()[0])
table = DeltaTable(lake)
current = table.to_pyarrow_table(engine="datafusion")
print("by the log:   ", duckdb.sql(total + "current").fetchall()[0])
```

By the folder, four rows and 150. Order 1 appears twice, once in the old file and once in the one that replaced it. Order 2, which was deleted, has come back. By the log, two rows and 70.

Nobody gets an error. The files are valid, and so is the query. And in the table's first week of life, before any deletion, reading the folder would have given the **right** answer. The habit forms while it works, and charges later.

## Four bets
**"Deleting a row shrinks the table."** On the day, it grows. The new file comes in, and the old one stays until the clean-up.

**"If two programs write at the same time, one of them loses its work."** It loses the race, and not the work. The data files are already written. Often only the entry has to be redone, with the next number [@armbrust2020, p. 3416].

**"Transaction means I can update orders and items together."** Not here. Each table has its own log, and there is no indivisible switch between two logs. "Break it on purpose" comes back to this.

**"Open means any program can read it."** Any program that knows **every feature the table requires**. The list of requirements lives in the log, and can grow with one command.

# rodar
## A reader picks a photo, and it holds steady
You opened version 1 and are adding up. In the middle of the sum, somebody deletes an order and creates version 2. What happens to your calculation?

::: teorema Reading is stable
If data files never change once written, and if no file of $S_v$ is taken off the disk, then a read of version $v$ always returns the same rows, however many versions appear during or after it.
:::
::: demonstracao
The set $S_v$ depends only on the entries from 0 to $v$. They too are files that do not change, so $S_v$ is the same at any moment. The rows come from the files of $S_v$, which exist and have the content they always had. No later version appears in that calculation.
:::

It is the snapshot reading of [aula:mvcc], obtained without keeping versions of rows: whole files are kept. The second assumption is the one that fails in real life. Cleaning up old files takes off the disk what a long read still wanted. The time allowed between the two is the subject of [aula:viagem].

```svg alt="Three versions on the left and three files on the right; version 1 points to A and B, and version 2 points to B and C" legenda="A version is a list of arrows. Version 2 creates new arrows and does not erase the old ones, which is why a read of version 1 holds steady."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><rect x="12" y="14" width="104" height="38" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="64" y="39" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">version 0</text><rect x="12" y="62" width="104" height="38" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="64" y="87" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">version 1</text><rect x="12" y="110" width="104" height="38" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="64" y="135" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">version 2</text><rect x="230" y="60" width="42" height="52" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="251" y="93" fill="#6aaeff" font-size="20" text-anchor="middle" font-weight="700">A</text><rect x="282" y="60" width="42" height="52" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="303" y="93" fill="#34d399" font-size="20" text-anchor="middle" font-weight="700">B</text><rect x="334" y="60" width="42" height="52" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="355" y="93" fill="#facc15" font-size="20" text-anchor="middle" font-weight="700">C</text><path d="M116 33Q200 34 246 57" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M116 81H226" stroke="#6aaeff" stroke-width="3"/><path d="M116 87Q200 130 282 114" stroke="#6aaeff" stroke-width="3" fill="none"/><path d="M116 129Q240 160 303 116M116 129Q260 176 355 116" stroke="#facc15" stroke-width="2" fill="none" stroke-dasharray="5 4"/><text x="12" y="192" fill="#6aaeff" font-size="15" text-anchor="start">a reader of 1 uses A and B to the end</text><text x="12" y="216" fill="#facc15" font-size="15" text-anchor="start">2 swaps A for C, and leaves A alone</text><circle class="pulso" r="6" fill="#6aaeff"><animateMotion dur="3s" repeatCount="indefinite" path="M116 81H226"/></circle><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M116 129Q260 176 355 116"/></circle></svg>
```

## How many writes a second fit into one log
The price of this plainness is in the queue. Every write to the table competes for the **same** next entry.

::: teorema The ceiling of one log
If creating an entry takes $L$ seconds, and each writer only tries version $v+1$ after seeing $v$ created, the table accepts at most $1/L$ writes a second, with any number of writers.
:::
::: demonstracao
Version $v+1$ only starts to be created after $v$ exists, and takes $L$. So at least $L$ seconds pass between two consecutive versions, and at most $1/L$ of them fit into a second.
:::

The authors of Delta Lake give the order of magnitude: writing to the storage takes tens to hundreds of milliseconds, which limits the table to a few transactions a second. They also say this serves almost every use they have seen, because one job gathers a lot of data into a single entry [@armbrust2020, p. 3417].

::: teorema The work lost in a contest
Suppose $k$ writers start together, each with one entry, and try in rounds: in each round, one succeeds and the others try the next number. The total number of tries is $k(k+1)/2$.
:::
::: demonstracao
In the first round there are $k$ tries, in the second $k-1$, and so on down to 1. The sum is $k(k+1)/2$.
:::

Ten writers make 55 tries for 10 entries. A hundred make 5,050. The model belongs to this lesson and is pessimistic: in practice, they do not march in step. It explains why the answer to many small writers is hardly ever to retry faster. It is to **gather**: ten orders in one entry cost one try. [aula:lote] deals with that choice.

The type of write changes what happens after losing. Whoever only appends tries again with the same file. Whoever deletes "id = 2" has to look at what the winner did, because the row may have moved to another file. That examination is optimistic control, in [aula:occ].

## Measured by others, and who measured it
Götz and colleagues put simultaneous clients on the same table, with small operations. With two there was already no gain: the throughput of Delta Lake and Iceberg stood still [@gotz2026, p. 3216]. In a sales test, with four clients and several tables, the systems based on those formats aborted **every** transaction, and DuckLake 99.98% [@gotz2026, p. 3225].

Read the footnote before alarming anyone. It is the workload of a shop till, set up to provoke conflict, on formats made for analysis. And the authors are presenting a system of their own, which aborted 21.92%. The study shows where the tool does not fit. It does not show that the tool is bad at what it promises.

# linhas
## Line 9: the instant when the change comes into being
`write_deltalake` with `append` does many things. Only one of them counts. The Delta article lists the path: find the latest version, read whatever is needed, write the new files with random names and, in the fourth step, create the next entry **if nobody has created it** [@armbrust2020, p. 3416]. Before the fourth step, the table has not changed. After it, all of it has.

::: teorema One switch is enough, provided it is unique
Suppose every entry $v$ is created with an operation that only succeeds if the entry does not exist yet. Then: (a) each version has a single author; (b) the versions form one sequence, the same for everyone; (c) a crash at any point leaves the table at the previous version or at the new one.
:::
::: demonstracao
(a) If two people created entry $v$, the second would have succeeded with it already there, against the assumption. (b) Each number has one content only, and readers apply the numbers in order; so everyone works out the same $S_v$. (c) The data files written before the entry belong to no $S_v$. If the crash comes before the creation, the state is the previous one. The creation is indivisible, so there is no middle. After it, the state is the new one.
:::

The "if it does not exist yet" is not a detail. Take it away and see.

::: experimento The same contest, with and without the condition
The account starts at 100. Ana and Bia read version 0 and write 20 and 7.
```python rodar
import json

bucket = {}


def put(key, text, if_absent):
    if if_absent and key in bucket:
        return False
    bucket[key] = text
    return True


def total(version):
    rows = [json.loads(bucket[f"{v:020}"]) for v in range(version + 1)]
    return sum(row["amount"] for row in rows)


def latest():
    return max(int(key) for key in bucket)


def write(who, amount, seen, if_absent):
    tries = 1
    text = json.dumps({"who": who, "amount": amount})
    while not put(f"{seen + 1:020}", text, if_absent):
        seen, tries = latest(), tries + 1
    return tries


for if_absent in (False, True):
    bucket.clear()
    put(f"{0:020}", '{"who": "opening", "amount": 100}', True)
    seen = latest()
    n = [write(q, v, seen, if_absent) for q, v in (("Ana", 20), ("Bia", 7))]
    print("with condition:" if if_absent else "no condition:", "tries", n, "sum", total(latest()))
```
:::

```svg alt="On the left, Bia's entry 1 covers Ana's and the sum is 107; on the right, Ana keeps 1, Bia gets 2, and the sum is 127" legenda="Both had read version 0 and wanted number 1. The condition lets only one of them have it, and the other moves on to 2."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="100" y="24" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">no condition</text><text x="300" y="24" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">with condition</text><path d="M200 12V214" stroke="#33445a" stroke-width="2"/><rect x="12" y="40" width="176" height="34" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="22" y="62" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">0</text><text x="178" y="62" fill="#e6edf3" font-size="15" text-anchor="end">100</text><rect x="212" y="40" width="176" height="34" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="222" y="62" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">0</text><text x="378" y="62" fill="#e6edf3" font-size="15" text-anchor="end">100</text><rect x="12" y="80" width="176" height="34" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="22" y="102" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">1</text><text x="178" y="102" fill="#fb8b8b" font-size="15" text-anchor="end">Ana: 20</text><rect x="24" y="92" width="164" height="34" rx="5" fill="#2a1f27" stroke="#facc15" stroke-width="2"/><text x="34" y="114" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">1</text><text x="178" y="114" fill="#facc15" font-size="15" text-anchor="end">Bia: 7</text><rect x="212" y="80" width="176" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="222" y="102" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">1</text><text x="378" y="102" fill="#34d399" font-size="15" text-anchor="end">Ana: 20</text><rect x="212" y="120" width="176" height="34" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="222" y="142" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">2</text><text x="378" y="142" fill="#facc15" font-size="15" text-anchor="end">Bia: 7</text><text x="100" y="184" fill="#fb8b8b" font-size="17" text-anchor="middle" font-weight="700">107</text><text x="300" y="184" fill="#34d399" font-size="17" text-anchor="middle" font-weight="700">127</text><text x="100" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">Ana vanished</text><text x="300" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">both count</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M100 162V129"/></circle><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M300 162V156"/></circle></svg>
```

With no condition, the sum is 107. Ana wrote, received confirmation, and her entry was covered by Bia's. The 20 vanished without an error. With the condition, Bia is refused, looks at what is new, tries the next number, and the sum comes to 127.

It is the conditional write of [aula:objeto], now with an important job. In 2020, S3 did not offer it, and the authors of Delta kept a separate service whose only task was to say who had won [@armbrust2020, p. 3416]. Today it does [@s3condicional]. A whole piece of architecture became unnecessary because the supplier added a condition to a request.

## The storage really has to be able to say no
"S3-compatible" is a salesperson's phrase until you test that operation. In a 2025 dissertation, in Germany, Fischer built a lakehouse with Delta Lake on a storage that called itself compatible. Delta stopped with a 501 error, "not implemented", and the text does not say which operation was missing. He changed products and wrote tests for the new one [@fischer2025, p. 68].

A 501 error is the best failure possible. The worst is the product that ignores the condition and answers success: the table works for months, until two loads coincide. Test with two writers before you choose, and not after.

## Line 10: to open is to re-read
`DeltaTable(path)` looks cheap because the table is new. Opening means working out $S_v$, and that calls for every entry. With one write a minute, there are 1,440 a day. So Delta's writers record, usually every ten versions, a **summary** of the state up to that point [@armbrust2020, p. 3416]. Readers take the last summary and only the entries that came after it.

Notice that the summary is not part of the truth. If writing it fails, nothing is lost: the log is still complete. It is a principle worth copying. The part that decides should be as small as possible, and everything that serves to speed things up should be able to vanish without harm.

## The log also knows how to skip
Each file that comes in is recorded with the minimum and maximum of its columns. Whoever looks for order 3 discards, with the log alone, the files that go from 1 to 2. It is the second rung on the ladder in [aula:particao], and the reason why a table with a log can be faster than the same folder without one: the plan is made without visiting file after file.

# quebre
## Tidying the folder destroys the table
The mistake in the short part, text in a column of numbers, was stopped before it became a version. That is the table working. The real damage comes from people who treat the folder as a folder.

| The gesture | The intention | What happens |
|---|---|---|
| delete the oldest Parquet files | free up space | if one of them still counts, every read fails; age says nothing about counting |
| copy a Parquet file in | "add" data | nothing: the log does not know it |
| delete `_delta_log` | "clean up metadata" | the table ceases to exist, leaving files with repeated and deleted rows |
| copy the folder during a write | make a backup | the copy may have the entry without the file, or the reverse |
| edit a file in the log | correct a value | two people start seeing different histories |

One rule covers all five: in a table's folder, only those who speak to the log may write. Give people permission to read, and leave the writing to programs.

## One table is whole; two are not
The transaction ends at the edge of one log. An order goes into `orders`, and its items go into `items`, in two entries. Between one and the other, whoever reads both tables sees an order without items. If the program crashes there, the situation stays.

Götz and colleagues tested this in an orderly way, with a list of known anomalies. Delta Lake and Iceberg, used on their own, failed most of the tests, because each table commits for itself [@gotz2026, p. 3224]. Three ways out, without having to change format:
- **A single table.** If the two things always change together, perhaps they are one. Designing the data is in [aula:grao].
- **A batch number.** Both writes carry the same load number. A third table, with one row, says which is the last complete batch, and readers filter by it. It is the trick of this lesson, one floor up.
- **A coordinator.** A catalogue or a database that commits both. It settles the matter and adds a part on which everything depends.

## The feature that closed the open table
The table carries, in its log, the list of features you must know in order to read it. The specification is strict: a reader must implement **and respect** every feature listed [@deltaprotocolo]. One of them is the **deletion vector**: instead of rewriting a large file to take out one row, a list of the rows that no longer count is written beside it.

The package you used in this lesson has two reading engines. Only one of them knows that feature.

::: experimento One command, and one of the readers is left outside
```python rodar
import pyarrow as pa
from deltalake import DeltaTable, TableFeatures, write_deltalake
from deltalake.exceptions import DeltaProtocolError

lake = "lake/deliveries"
write_deltalake(lake, pa.table({"id": [1, 2]}))


def show(when):
    table = DeltaTable(lake)
    needs = table.protocol()
    print(when, "| reader", needs.min_reader_version, "| features", needs.reader_features)
    for name in ("datafusion", "pyarrow"):
        try:
            rows = table.to_pyarrow_table(engine=name)
            print("  ", name, "read", rows.num_rows, "rows")
        except DeltaProtocolError:
            print("  ", name, "refused to read")


show("before")
DeltaTable(lake).alter.add_feature(
    TableFeatures.DeletionVectors, allow_protocol_versions_increase=True
)
show("after ")
```
:::

No row was deleted. No data changed. A requirement changed, and a program that read the table in the morning stopped reading it in the afternoon. The requirement also weighs on those who did not know it existed.

### The Friday of the 62
The consortium, the people and the numbers in this scene are fictional.

A consortium of three towns keeps its bus trips in an open table. Noemi looks after the requests from people who want their travel history deleted. Each request meant rewriting months of files, and took 40 minutes. There were 300 in the queue, and the deadline promised to those people was nine days away. On Thursday afternoon she switched on deletion vectors. The whole queue went through in an hour.

On Friday, at 6 am, the program that works out the payment to 62 small minibus firms did not run. It dates from 2022, was written by a contractor who has since left, and uses an old reader. The message said the table required an unknown feature. Josué, who answers for the payments, had until 11 am to send the file to the bank. "It worked yesterday. Who touched it?"

```svg alt="The trips table, with a new feature, serves Noemi, is refused by Josué's program and feeds a temporary copy" legenda="The same requirement sped up one job and stopped another. The copy got the payment going again and created one more place where the data exists."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><rect x="12" y="80" width="120" height="80" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="72" y="106" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">trips</text><text x="72" y="130" fill="#e6edf3" font-size="15" text-anchor="middle">requires a</text><text x="72" y="150" fill="#e6edf3" font-size="15" text-anchor="middle">new feature</text><rect x="214" y="14" width="174" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="224" y="38" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">Noemi</text><text x="224" y="60" fill="#e6edf3" font-size="15" text-anchor="start">300 requests in 1 h</text><rect x="214" y="92" width="174" height="58" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="224" y="116" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">Josué</text><text x="224" y="138" fill="#e6edf3" font-size="15" text-anchor="start">62 payments: stopped</text><rect x="214" y="170" width="174" height="58" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="224" y="194" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">copy for 90 days</text><text x="224" y="216" fill="#e6edf3" font-size="15" text-anchor="start">without the feature</text><path d="M132 100L210 46" stroke="#34d399" stroke-width="3"/><path d="M132 120H196" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><path d="M190 110l12 20M202 110l-12 20" stroke="#fb8b8b" stroke-width="4"/><path d="M132 142L210 196" stroke="#c084fc" stroke-width="3"/><circle class="pulso" r="6" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M132 100L210 46"/></circle><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="2.6s" repeatCount="indefinite" path="M132 120H188"/></circle><circle class="pulso" r="6" fill="#c084fc"><animateMotion dur="2.6s" repeatCount="indefinite" path="M132 142L210 196"/></circle></svg>
```

Noemi had asked beforehand. On Monday she wrote to the platform group: "I am going to switch on deletion vectors in `trips`, does anyone see a problem?". Three people answered with a thumbs up. Josué is not in that group. Nobody knew his program read the table, because it read the files directly: it was open.

The room's first reaction was to ask her to switch it off. Here the technology did not help. Switching the feature off does not lower the requirement [@databrickscompat]. It has to be **dropped**, and not every feature can be. This one can, in recent versions of the Databricks engine: it rewrites the files that used the feature, and old readers can read again from then on, though not the versions in between. If an old program also **writes** to the table, the full route takes two steps at least 24 hours apart and erases the history older than a day [@databricksretirar]. At the consortium, rewriting what 300 requests had marked would take some eight hours. The documentation itself warns that most of these changes have no way back, and tells you to check every tool first, today's and tomorrow's [@databrickscompat].

### The refusal was the part that worked
Imagine that the 2022 program were more "tolerant": not knowing the feature, it ignored the requirement and read anyway.

```python rodar
file = [("Ana", 50), ("Bia", 30), ("Caio", 20)]
log = {
    "needs": {"deletion vectors"},
    "add": {"file": file, "deleted": {1}},
}


def reader(knows, checks):
    missing = log["needs"] - knows
    if checks and missing:
        return "refuses: does not know " + ", ".join(missing)
    out = log["add"]["deleted"] if not missing else set()
    rows = [l for i, l in enumerate(file) if i not in out]
    total = sum(v for _, v in rows)
    return f"{len(rows)} rows, sum {total}"


print("new:              ", reader({"deletion vectors"}, True))
print("old, that checks: ", reader(set(), True))
print("old, that ignores:", reader(set(), False))
```

The reader that ignores finds Bia's row, which was deleted, and adds up 100 instead of 70. At the consortium, it would have worked out payments with deleted trips, at 6:02, in green. Nobody would have known. The program that stopped gave everyone five hours to act.

In 2023 the Internet Architecture Board published a document about this choice. The traditional rule said: be strict when sending and tolerant when receiving. The text argues that tolerance of the unexpected, used without judgement, spreads defects: whoever comes later has to imitate the mistakes the others already accept, and the protocol decays [@rfc9413, section 4]. It adds that the advice applies where programs can be updated with some regularity [@rfc9413, section 3]. Josué's could not. That is where the right rule hurts.

### What each one was defending
**Noemi** was defending 300 people who had asked for something they may be entitled to, and a deadline she had not invented. **Josué** was defending 62 families who live on that payment, and his word to them. **Clarice**, who runs the platform, had sold the consortium the idea of an open table with one phrase, "anybody can read it", and was now hearing the phrase come back.

Christopher Bogart and colleagues studied three open-source communities facing the same problem: a change that is good for one side breaks the other. Each community spreads the cost in its own way, and the differences are largely explained by the **values** of each. Their suggestion is to bring those values and trade-offs into view [@bogart2016]. We use only the abstract here; [aula:mapa] tells more of the study. The consortium had an answer to "who pays when the table changes?". The answer was "whoever finds out last", and nobody had chosen it.

### Three ways out at 7:40 am
| Way out | Gains | Loses |
|---|---|---|
| Drop the feature | Josué can read again, by late afternoon | today's payment, and deletion requests go back to 40 minutes each |
| Update the 2022 program | the problem ends | three weeks, and a contract nobody had planned for |
| Write a copy without the feature, for the old reader | the payment goes out today at 10 am | there is a second copy of the data people asked to have deleted |

They took the third. Clarice set a limit: 90 days, with her name on it, and the update of the program contracted that same week. The copy is rebuilt from nothing every night, out of the table, so that no deletion waits more than a day.

Noemi was left with the thankless part. The reply she sends to people said "your data has been deleted". It now says "it will be deleted from every copy by tomorrow". It is less pretty and it is true. The time during which the old files still hold the rows, in the table itself, is another part of that answer, and it is in [aula:apagardelta]. Deadlines and rights, in a real case, are for the data protection team.

The price that was not in the table of options appeared in August. The update ran late, the 90 days became 140, and the "temporary" copy gained two new readers, who found it handier to read. Clarice had to switch it off twice.

And Josué did something he need not have done. He sent the group a list of the other two programs of his that read the table, before anyone asked.

::: exercicio A thumbs up is not an answer
You want to switch on a feature that changes how a table used by several teams is read. Write the notice, in up to eight lines, and say how you will know who needs to receive it.
:::
::: solucao
**Who receives it:** whoever has read the table in the last 90 days, according to the storage's access log, and not according to the message group. Month-end and quarter-end jobs may fall outside a short window.

**One version:** "On the 14th, at 2 pm, the table `trips` will start requiring readers that know deletion vectors. Anyone on an old version will get an error and stop. The log shows 11 programs reading the table, and yours, `van_payments`, is on the list. There is a test copy in `trips_test`, already with the feature: run against it by the 10th and answer 'read' or 'stopped'. Without your answer, I do not switch it on. If yours stopped, I postpone and we look at it together. The change is hard to undo, so there is less hurry than it seems."

**Marking, from 0 to 5.** Finds the readers through a log, and not from memory (1). States the consequence in the reader's language (1). Offers a place to test first (1). Treats silence as "no", and not as "yes" (1). Warns that going back is expensive (1). Zero for merely announcing the date.
:::

**One step up.** A principal stops writing "open table" in the design and writes three things instead: which features it requires, who reads it, and who may change the requirement. Whoever leads looks at the 2022 program. It paid 62 firms every Friday, and had had no owner since the contract ended. The table only revealed that. Paying someone to look after it cost less than that Friday morning, and the decision not to pay never crossed anybody's desk as a decision.

# agora
## Exercises, from the book to qualification
::: exercicio Which files count?
The log has: v0 A in, B in; v1 A out, C in; v2 D in; v3 B out, C out, E in. Give $S_1$ and $S_3$. Which files can a clean-up delete, if nobody needs to go back before version 2?
:::
::: solucao
$S_1 = \{B, C\}$. $S_2 = \{B, C, D\}$. $S_3 = \{D, E\}$. To keep versions 2 and 3 readable you have to keep B, C, D and E. Only A can go.
:::

::: exercicio Test the folder
Write a check that says whether reading the folder directly would give the same result as the table. When it says "the same", may you read the folder?
:::
::: solucao
Compare the set of Parquet files in the folder with $S_v$. If they are equal, the direct read is right **today**. It authorises nothing for tomorrow: the next deletion, or a write that crashes halfway, changes the answer. The right outcome of the check is "read through the log", always. It is useful for something else: measuring how much space is taken by files that no longer count.
:::

::: exercicio How much fits?
Creating an entry takes 150 ms. (a) How many a second, at most? (b) 400 changes arrive every second. How large does each batch have to be? (c) Eight writers start together, in rounds. How many tries? How many were wasted?
:::
::: solucao
(a) $1/0.15 \approx 6.7$. (b) At least $400 \times 0.15 = 60$ changes per entry, with no slack at all. With slack, a few hundred, or one entry every few seconds. (c) $8 \cdot 9/2 = 36$ tries, 28 of them lost. A single program that gathers the work of all eight makes one try.
:::

::: exercicio The version number as a lock
A colleague suggests replacing the conditional write with: "list the log, see the highest number, write the next one". Show the sequence that loses data. Does it get better or worse if the listing is always up to date?
:::
::: solucao
Ana lists and sees 7. Bia lists and sees 7. Ana writes 8. Bia writes 8 on top. Ana's entry is gone. The listing was up to date both times, so that does not solve it: between looking and writing there is an interval, and another person fits into it. Only the operation that looks **and** writes in one go closes the door. It is the same problem as booking the last seat by first asking whether there is a seat.
:::

::: exercicio Two tables, one batch
Design the "batch number" solution for `orders` and `items`. Prove that whoever reads by batch never sees an order without items, and say what happens if the load crashes halfway and starts again.
:::
::: solucao
Each load has a number $n$. It writes the orders with batch $n$, then the items with batch $n$, and last of all changes, in the table `ready`, the current number to $n$. Readers first take the number $p$ in `ready` and filter both tables by batch up to $p$.

**Proof.** If `ready` holds $p$, load $p$ finished writing both tables, because the change is the last step, and so did the earlier ones. The rows with batch up to $p$ are already in both. Those of later batches are filtered out. Readers see complete loads.

**Crash.** If it crashes before the change, $n$ never appears to anyone. On starting again with the same $n$, the load has to delete what it left behind, or use a new number; otherwise the rows come out twice. It is the safe repetition of [aula:idem].

**Limit.** It works for appending. If the load changes or deletes old rows, the filter by batch does not hide the change, and readers must also fix the version of each table.
:::

::: exercicio Qualification level: a log in files or in a database?
A state department has 900 tables, 40 of them updated every minute by sensors, and the rest nightly. Five programs from different suppliers read the data. The team has three people, and one knows how to look after a database. The law asks that the data be able to leave the supplier. Compare keeping the metadata in files with keeping it in a database, and recommend.
:::
::: solucao
**For files.** Nothing to keep running. The table is self-contained: whoever receives the folder receives everything, which helps with the demand to be able to leave. Five different readers are more likely to know an older format already.

**For a database.** Forty tables a minute in files produce many small files and many entries, with constant clean-up. A database does that well and commits several tables together.

**What does not decide.** One entry a minute is far below the ceiling of a few a second. The speed argument does not apply here, on either side.

**One recommendation.** Files, in a format that all five readers have been shown to read, with the 40 tables written every five minutes, if those who use them accept it. Reasons: five readers, one person who knows databases, and the demand to be able to leave. **What would change it:** needing to update several tables together, or having a database service that another team already runs.

**Another defensible one.** A managed database for the 40, files for the rest. It pays for two ways of working with a team of three.

**Marking, from 0 to 10.** Tests the five readers, instead of assuming (2). Works out the rate and discards the argument that does not apply (2). Weighs the team (2). Treats leaving as something to rehearse (1). Says what the chosen option loses (2). Gives a sign for reviewing it (1).
:::

## A piece of research that fits into three weeks
**Question.** How many programs read your open tables without going through the log?

**Method.** Switch on the storage's access log for ten tables, for 15 days. A correct reader opens log files before the data. Separate those that open Parquet without having opened the log in the same session.

**Data.** The list of programs, the owner of each, and the difference between their sum and the table's.

**Threats.** A program may have read the log an hour earlier and kept it. Fifteen days do not see the end of the quarter. And the record may identify people: agree beforehand on what it is for.

# lembrar
## What is proof, what was measured and what is choice
| Claim | What kind it is |
|---|---|
| One unique creation per version makes the table change whole or not at all | proved in this lesson |
| Whoever reads a version is not affected by the later ones | proved, if its files are still on the disk |
| A table accepts at most $1/L$ entries a second | proved, in the model; Delta's authors speak of a few a second [@armbrust2020] |
| With many small writes, these formats abort a great deal | measured, on a workload made for it, by those proposing another system [@gotz2026] |
| Something "S3-compatible" may not serve | observed in one project [@fischer2025] |
| Refusing what you do not know | choice: it prefers stopping to being wrong |

**How far we read.** Of the 12 works in this lesson, two were seen only in the abstract: Lorie and Bogart. The documentation pages and the specification were read on 30 December 2026. The specification changes often.

::: debate Metadata in files or in a database?
**In a database.** Raasveldt and Mühleisen argue that the file-based formats ended up depending on a database anyway, in the catalogue, to switch the pointer. If it is there, why not keep all the metadata in it? You gain transactions across tables and small changes with no small files [@ducklake2025].

**In files.** Götz and colleagues answer that an outside coordinator weakens what made open formats useful, which is any program joining in without arranging it with anyone. Their system makes transactions across tables with the storage alone [@gotz2026, p. 3216 and 3217].

**What decides.** Both sides have a product to defend. Ask who is going to read, and not only who is going to write. Many readers you do not control pull towards files. Many small changes, made by a few programs of your own, pull towards the database.
:::

## Open questions
::: aberto Transactions across tables with no coordinator
The path taken by Götz and colleagues uses markers and records in the storage itself, with a published formal model [@gotz2026, p. 3223]. **What is missing** is to see what happens when half the programs follow the new rule and half do not. **Method:** mix old and new readers in the same workload and count impossible reads. **Threat:** in a laboratory, everyone behaves.
:::

::: aberto Knowing who reads before you change
The documentation tells you to check every current and future reader [@databrickscompat], and does not say how. **Question:** what share of an open table's readers appears in some catalogue? **Data:** access log against catalogue, in a few organisations. **What would change the conclusion:** if almost all of them appear, a notice through the catalogue is enough.
:::

## Where to take this
- In [aula:viagem], how long you can go back and how to join files up.
- In [aula:occ], what to examine after losing a race.
- In [aula:iceberg], the comparison between the formats.
- In [aula:contrato], where to write down the reading requirement and who may change it.

Two questions for Monday. **"Who reads this folder without going through the log?"** and "if we switch this feature on, which program stops, and who gets the phone call?".
