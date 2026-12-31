# ideia
## Going back in time means not having thrown things away yet
The first pass showed that each commit leaves a version behind. The log keeps **lists of files**, and the lesson [aula:tabelaaberta] explains how it does so. What matters here comes afterwards: for how long an old list goes on being useful, and what it costs to make it last.

::: definicao Life of a file, and a version
A data file enters the table at version $e$ and leaves at version $s$. If it is still in use, $s = \infty$. **Version** $v$ is the set of files with $e \le v < s$.

Version $v$ **opens** if two conditions hold at once: the log can still rebuild its list, and every file on that list is still on disk.
:::

The rule $e \le v < s$ is the one [aula:mvcc] uses for rows. What changes is who decides when to clean up. A database knows which snapshots are open and does not delete what they can see. A table built on files is read by programs it knows nothing about. Without that information, it uses a **clock**: it waits for a set period and then deletes. The whole lesson grows out of that exchange of knowledge for time.

And there are two clocks, one for each condition. In the Databricks documentation, the log history lasts 30 days by default, and files that have left the table may be deleted after 7 [@databrickshist]. To go back a month, both have to reach that far. The same page warns of a newer limit: in recent versions of the product, asking for a version older than the file period is refused, even if the files still exist.

## Three actions that share one name
**Reading** an old version changes nothing, and someone else can read the current one at the same moment. **Restoring** writes a new commit with the old list, and everybody starts to see the past as the present. **Copying** takes the content of that version into another table, with a life of its own. All three use the same old files. Only the third stops depending on them, provided the copy is of the data and not of the list.

## The time machine of 1987 archived instead of deleting
The idea is almost forty years old. In the POSTGRES project, Michael Stonebraker proposed storage in which no data is ever overwritten, and a language in which you ask for someone's salary **at an instant** or over an interval [@stonebraker1987, p. 1, 4-5].

Notice two choices in that paper. The first: the process called the vacuum cleaner was not there to delete. It moved expired records from the expensive disk to an archive on optical disk, and the command stated the age: `vacuum EMP after "30 days"` [@stonebraker1987, p. 7-8]. The second: each table was given one of three labels when it was created, namely no history, history rarely used or history heavily used [@stonebraker1987, p. 6]. Somebody had to answer, table by table, whether its past mattered.

The feature did not survive. The PostgreSQL 6.4 documentation states that it was dropped in version 6.2 and gives three reasons: performance, the space taken up, and a file of times that grew without end. Anyone who needed the past could keep it with triggers, without charging everyone else for it [@postgres64].

Thirty years later the idea came back through another door. In object storage, files are not changed in place, so the old version is already there. Armbrust and colleagues give the reasons of the people who used it: loads that went wrong and had to be undone, and model training that had to repeat the data from before [@armbrust2020, p. 3417]. The name `VACUUM` stayed, and its meaning changed. **The one from 1987 moved the past elsewhere; today's destroys it.** And the three labels became one default number, the same for every table. That last comparison is made by this lesson, and the scene in "Break it on purpose" shows what it costs.

## Neighbours that time travel is confused with
| Mechanism | Question it answers | What it does not do |
|---|---|---|
| Time travel | what did **the table say** on that day? | last beyond the set period |
| Dimension with validity dates, [aula:scd] | what **was true in the world** on that day? | undo a wrong load |
| Entry with two dates, [aula:fato] | what was true, as far as we knew? | come for free: someone has to model it |
| Backup | how do I rebuild everything if the place disappears? | answer a question quickly |

The first and second rows often clash. The laboratory measures a well in January and, in March, corrects the reading. Travelling back to February shows the **wrong** value, because that is what the table said. It is excellent for explaining an old report, and terrible for studying the well. As for the last row, the documentation itself advises against using the history as a long-term archive [@databrickshist]. Whoever deletes the folder deletes the table and all its versions together.

# imagine
## The choir's box keeps sheets, not whole books
The analogy gets the essentials right: the past takes up room, it has a time limit, and binding loose sheets is a separate job. It misleads in three ways.

**The box holds no complete copies.** A sheet that has not changed since March serves both the March book and today's, and exists only once. So the room taken by the past does not depend on how many rehearsals there were. It depends on how many sheets were **replaced**.

**Whoever empties the box cannot see who is singing.** If someone is rehearsing from the March book, the person clearing up has no way of knowing. They look at the date and trust that nobody takes that long.

**The date is the day it was put away.** If the choir moves to a new hall and rewrites the labels, they all start to show the day of the move. The sheets are still right, and the question "how did we sing it in March?" loses its answer.

# preveja
## The oldest version is not the first to go
A table receives three days of data, loses day 2 and then receives day 4. After that, the clean-up deletes whatever has left the list, with no waiting period. There are five versions, from 0 to 4. Before running it, place your bet: which ones still open?

```python rodar
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

PATH = "lake/wells"


def write(day):
    row = pa.table({"day": [day], "level": [day * 10]})
    write_deltalake(PATH, row, mode="append")


def opened(version):
    table = DeltaTable(PATH, version=version)
    try:
        data = table.to_pyarrow_table(engine="datafusion")
        return f"{data.num_rows} rows"
    except Exception:
        return "does not open"


for day in (1, 2, 3):
    write(day)
DeltaTable(PATH).delete("day = 2")
write(4)
DeltaTable(PATH).vacuum(
    retention_hours=0,
    dry_run=False,
    enforce_retention_duration=False,
)
for version in range(5):
    print("version", version, opened(version))
```

Most people expect a cut-off line: from here back, nothing. What appears is a **hole**. Version 0 opens, 1 and 2 do not, and 3 opens. Version 0 needs only the file for day 1, which is still in use today. Versions 1 and 2 need the file for day 2, the only one deleted.

Age does not break a version. What breaks it is having relied on a file that **left**.

## Three more bets that fail
**"I only ever add rows, so my past disappears in seven days."** If nothing leaves the list, nothing is deleted, and the clean-up closes no version. The other clock keeps ticking: when the old log is removed, the list is lost.

**"Compacting deletes nothing, so it does not touch the past."** It does not delete at the time. But it takes every file it merged off the list, and the period for all of them starts running in the same minute. In the example above, we compacted and cleaned up again: every version before the compaction stopped opening, including 0. In a table that only grows, it is usually the maintenance that closes the past.

**"A short period only hurts people who travel in time."** It also hits whoever is writing **now**. A program writes the files first and announces them in the commit. Until it does, they look the same as rubbish. The documentation recommends at least 7 days and gives jobs that run for days as the reason [@databricksvac].

# rodar
## The period counts from leaving, not from birth
The hole in the previous part follows an exact rule. Suppose the clean-up runs all the time and deletes each file $R$ days after it left the table.

::: teorema When a version stops opening
Let $\tau_f$ be the day file $f$ left. Version $v$ opens until day
$$ D_v = R + \min_{f \in v} \tau_f $$
where the minimum runs over the files of $v$ that have already left. If none has, it goes on opening. As a consequence, **every version that was in force at some moment in the last $R$ days opens**.
:::
::: demonstracao
The version opens while all its files exist. File $f$ exists until $\tau_f + R$. The first to vanish decides, and that is the one with the smallest $\tau_f$.

For the consequence, let $v$ be the version in force at an instant $t$, with $t > \text{today} - R$. The files of $v$ were all in use at $t$. So each one left after $t$, or has not left. Hence $\tau_f + R > t + R > \text{today}$, and they all exist.
:::

```svg alt="Four files as bars across five versions; the one for day 2 was deleted, and only versions 1 and 2, which relied on it, do not open" legenda="Read by column. A version opens when every bar crossing it exists. The hole is in the middle, not at the start."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="12" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">Life of each file, by version</text><rect x="156" y="38" width="120" height="152" fill="#fb8b8b" opacity=".16"/><text x="12" y="63" fill="#e6edf3" font-size="15" text-anchor="start">day 1</text><rect x="98" y="44" width="296" height="26" rx="6" fill="#34d399" opacity=".85"/><text x="12" y="99" fill="#e6edf3" font-size="15" text-anchor="start">day 2</text><rect x="158" y="80" width="116" height="26" rx="6" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><text x="12" y="135" fill="#e6edf3" font-size="15" text-anchor="start">day 3</text><rect x="218" y="116" width="176" height="26" rx="6" fill="#34d399" opacity=".85"/><text x="12" y="171" fill="#e6edf3" font-size="15" text-anchor="start">day 4</text><rect x="338" y="152" width="56" height="26" rx="6" fill="#34d399" opacity=".85"/><text x="216" y="99" fill="#fb8b8b" font-size="15" text-anchor="middle">deleted</text><text x="126" y="210" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">0</text><text x="126" y="232" fill="#34d399" font-size="15" text-anchor="middle">opens</text><text x="186" y="210" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">1</text><text x="186" y="232" fill="#fb8b8b" font-size="15" text-anchor="middle">no</text><text x="246" y="210" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">2</text><text x="246" y="232" fill="#fb8b8b" font-size="15" text-anchor="middle">no</text><text x="306" y="210" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">3</text><text x="306" y="232" fill="#34d399" font-size="15" text-anchor="middle">opens</text><text x="366" y="210" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">4</text><text x="366" y="232" fill="#34d399" font-size="15" text-anchor="middle">opens</text><text x="12" y="210" fill="#a9b7c6" font-size="15" text-anchor="start">version</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M96 194H396"/></circle></svg>
```

The theorem separates the **guarantee** from the **luck**. The guarantee covers the window of $R$ days. Outside it, a version may open because nobody has replaced its files, and it stops opening on the day somebody does. The program creates 200 tables in which corrections hit the recent days, and checks both things.

```python rodar
import random

PERIOD = 7


def opens(version, lives, today):
    return all(
        left is None or left + PERIOD > today
        for entered, left in lives
        if entered <= version and (left is None or version < left)
    )


def draw(days, rng):
    lives = [[0, None]]
    for day in range(1, days + 1):
        if rng.random() < 0.3:
            live = [v for v in lives if v[1] is None]
            rng.choice(live[-3:])[1] = day
        lives.append([day, None])
    return lives


def check(tables, days, rng):
    failures = extras = holes = 0
    for _ in range(tables):
        lives = draw(days, rng)
        opened = [opens(v, lives, days) for v in range(days + 1)]
        failures += not all(opened[days - PERIOD :])
        extras += sum(opened[: days - PERIOD])
        pairs = zip(opened, opened[1:])
        holes += any(older and not newer for older, newer in pairs)
    return failures, extras, holes


failures, extras, holes = check(200, 40, random.Random(4))
print("tables where the 7-day guarantee failed:", failures)
print("older versions that still open, out of 6,600:", extras)
print("tables with a hole in the past, out of 200:", holes)
```

The guarantee never failed. Almost half of the older versions still opened, and in **every** table there was a good old version followed by a newer broken one. That is how the sentence "I managed to open the February one yesterday" comes about. It was true yesterday, and it promised nothing about today. It also becomes clear why a product refuses a request outside the period even when the files exist [@databrickshist]: a refusal that is always the same confuses people less than success by chance. That reading of the motive is this lesson's.

## A period is only safe for those who are quicker than it
::: teorema Period and duration
If every read and every write lasts less than $R$, the clean-up disturbs none that starts on the current version. If some may last longer than $R$, there is a moment of cleaning that breaks it.
:::
::: demonstracao
A read starts on day $t$, on the current version, and finishes before $t + R$. Its files were in use at $t$, so none is deleted before $t + R$. A write creates its files after it starts and announces them before $R$ is up, and an unannounced file is only deleted when its age passes $R$.

In the other direction, take a read that lasts longer than $R$ and leaves one file for the end. Right after the start, someone replaces that file. After $R$ days it is deleted, and the read has not reached it yet.
:::

Oh and colleagues call this a limit of open formats: safety depends on a period, and a job longer than the period loses its files halfway through [@oh2026, p. 6]. They propose giving back to the table the knowledge that a database has. A reader registers a **session** that points to the version, and the session expires if the program stops giving signs of life [@oh2026, p. 7]. It is a prototype, and it protects only those who agree to register.

Until that reaches your tool, the practical rule is to measure. Find the longest job of the month, including the one that runs once a quarter, and set the period comfortably above it. Read the 7-day period as an assumption about **you**.

There is one more detail when cleaning. In this lesson's package, the ordinary mode only looks at what the log knows. We put a stray file in the folder, like one from a load that died halfway: the ordinary mode listed 5 files to delete, and the full mode, 6. The lite mode at Databricks has the same blind spot, stated in the documentation [@databricksvac]. Anyone who uses only the lite one piles up the remains of dead loads.

## Compacting has three prices, and policies trade one for another
A table receives one small file a day for a year. What do you do with them?

- **Never** join them: 365 files to open.
- Join **everything**, every day: a single file.
- **Doubling**: join only files of the same size, like adding in binary. Two of size 1 become one of 2, two of 2 become one of 4.
- Join the small ones **up to a target**, here 8 days, and never touch again what is ready.

The program counts the files left over, the volume rewritten in the year and the old volume still taking up disk with a 30-day period. The unit is one day's file.

```python rodar
def never(files):
    return files, 0


def everything(files):
    total = sum(files)
    return [total], total if len(files) > 1 else 0


def doubling(files):
    new, stack = files[-1], files[:-1]
    start = new
    while stack and stack[-1] == new:
        new += stack.pop()
    return stack + [new], new if new > start else 0


def up_to_eight(files):
    loose = sum(a for a in files if a < 8)
    if loose < 8:
        return files, 0
    return [a for a in files if a >= 8] + [loose], loose


def simulate(policy, days, period):
    files, per_day = [], []
    for _ in range(days):
        files, rewritten = policy(files + [1])
        per_day.append(rewritten)
    return len(files), sum(per_day), sum(per_day[-period:])


print("policy          files  rewritten  old ones on disk")
for policy in (never, everything, doubling, up_to_eight):
    a, r, v = simulate(policy, 365, 30)
    print(f"{policy.__name__:<12}{a:>9}{r:>11}{v:>17}")
```

```svg alt="Four compaction policies on a chart: the fewer files are left, the more volume was rewritten" legenda="Each point is a policy, with the number of files left. Both scales grow by multiplication. Moving down costs more files; moving left costs rewriting."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M50 28V214H388" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="58" y="26" fill="#a9b7c6" font-size="15" text-anchor="start">rewritten in the year</text><text x="388" y="236" fill="#a9b7c6" font-size="15" text-anchor="end">files at year end</text><path d="M64 44 L152 123 L256 152 L354 204" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 5" fill="none"/><circle cx="64" cy="44" r="9" fill="#fb8b8b"/><text x="80.0" y="49.0" fill="#fb8b8b" font-size="16" text-anchor="start" font-weight="700">all: 1</text><circle cx="152" cy="123" r="9" fill="#6aaeff"/><text x="168.07106546703258" y="116.88057685856174" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">doubling: 6</text><circle cx="256" cy="152" r="9" fill="#34d399"/><text x="272.2892219277828" y="146.4203118936793" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">up to 8: 50</text><circle cx="354" cy="204" r="9" fill="#c084fc"/><text x="338.0" y="209.0" fill="#c084fc" font-size="16" text-anchor="end" font-weight="700">never: 365</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M64 44 L152 123 L256 152 L354 204"/></circle></svg>
```

::: teorema The price of joining
$n$ files of size 1 arrive.
1. Joining everything at each arrival rewrites $\frac{n(n+1)}{2} - 1$.
2. Doubling leaves at most $\log_2 n + 1$ files, and each row is rewritten at most $\log_2 n$ times.
3. Joining up to a target $A$ rewrites each row once, and leaves about $n/A$ files.
:::
::: demonstracao
**(1)** At arrival $t \ge 2$, the new file contains all $t$ days. The sum $2 + 3 + \dots + n$ gives the result.

**(2)** After $t$ arrivals, the sizes are distinct powers of 2 that add up to $t$: this is $t$ written in binary, with at most $\log_2 t + 1$ digits. Each time a row is rewritten, its file at least doubles. It starts at 1 and never passes $n$, so it doubles at most $\log_2 n$ times.

**(3)** A file that has reached the target is not touched again, and the loose ones are only joined when they add up to $A$.
:::

Item 2 is the binary transform that Bentley and Saxe studied in 1980. Mathieu and colleagues take it up again for current systems and recall that the trade between how many pieces you read and how much you rewrite is the best possible, up to small terms [@mathieu2024, p. 2]. The same paper shows that a default policy of a widely used system, Bigtable, can rewrite a **quadratic** volume even with regular arrivals [@mathieu2024, p. 6]. That is the second row of our table, in production.

The cost in their model is reading and rewriting. The last column is missing, because they do not assume that the old data is kept. With time travel, **each volume rewritten is paid for again, in disk space, for the whole period**. Joining everything daily, with 30 days of history, keeps 10,515 old units for a table of 365. That is 29 copies of the whole table, all with the same content.

The fourth policy is the one most like the products. The original `OPTIMIZE` aimed for 1 GB files [@armbrust2020, p. 3418], and running it again finds nothing to join. Where the target size comes from is the subject of [aula:particao]. Whether joining pays off in your case is a sum for [aula:numlake], and the answer is sometimes no.

# linhas
## Line 11: asking for a number and asking for a date are different requests
`version=1` points to a commit. A date has to be translated: what counts is the last commit made up to that moment. The translation depends on knowing what time each commit happened, and that time may live in two places.

Without a dedicated feature, Delta uses the modification time of the log file. With the *in-commit timestamps* feature, the time is written inside the commit, always increasing [@deltaprotocolo, section In-Commit Timestamps]. The difference shows on the day someone copies the folder somewhere else.

```python rodar
from datetime import datetime


def version_at(commits, asked):
    before = [v for v, time in commits if time <= asked]
    return max(before) if before else "none"


def day(d, h=0):
    return datetime(2026, 3, d, h)


original = [(0, day(2, 8)), (1, day(9, 8)), (2, day(16, 8))]
copied = [(v, day(20, 10)) for v, _ in original]
asked = day(10)
print("original log:", version_at(original, asked))
print("copied log, file time:", version_at(copied, asked))
print("9 March, no time given:", version_at(original, day(9)))
```

All three versions are intact. It is the question "what did it look like on the 10th?" that has lost its answer, because every log file was born again on the 20th. The documentation describes the same fault and recommends the feature to anyone who copies or replicates tables [@databrickshist].

The last line brings another warning. Someone who asks for "the 9th" may get the version from the day before, because the commit on the 9th was at 8 a.m., and a date with no time means midnight. Add to that the time zone of whoever is asking. **In a report, keep the version number, not the date.** The number does not change with copies, time zones or clocks.

## Line 9: joining files while others are working
Compacting reads a list of files, writes the larger file and asks the log for the swap. Between the reading and the request, the table has moved on. What happens depends on what changed.

```python rodar
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

PATH = "lake/samples"


def write(well):
    write_deltalake(PATH, pa.table({"well": [well]}), mode="append")


def compact(table):
    try:
        done = table.optimize.compact()
        return f"joined {done['numFilesRemoved']} files"
    except Exception as error:
        return type(error).__name__


for well in range(6):
    write(well)

table = DeltaTable(PATH)
write(6)
print("a new row arrived:", compact(table))

for well in range(7, 10):
    write(well)
table = DeltaTable(PATH)
DeltaTable(PATH).delete("well = 8")
print("someone deleted a row:", compact(table))
print("again, from the current version:", compact(DeltaTable(PATH)))
```

New rows do no harm: the swap only concerns old files. A deleted row does, because one of the files the compaction read is no longer valid. If the package accepted the swap, the deleted row **would come back** inside the large file. It refuses, and the work done is thrown away. The way forward is to start again from the current version. The mechanism that detects this belongs to [aula:tabelaaberta].

The loser of the race tends to be the bigger job. Gruenheid and colleagues tested two ways of joining files with writes going on at the same time. With the whole table as the unit, 44 compactions ran into conflicts in four of the hours of the test. With smaller units, none did [@gruenheid2025, p. 9]. It is a synthetic workload, and the total of 44 was added up by this lesson. The direction is general: **join parts that nobody is changing**, such as days already closed, and do it in pieces.

## Correcting one row in a hundred thousand replaces more than half the files
The cost of the past depends on the fraction $w$ of the **files** replaced per day, not on the fraction of the rows. The two can be very different. If each row is corrected with probability $q$, independently of the others, a file of $m$ rows escapes with probability $(1-q)^m$. So $w = 1 - (1-q)^m$. It is the sum for pages touched from [aula:mvcc], now with files of a hundred thousand rows.

```python rodar
ROWS = 100_000  # in each file


def scattered(one_in):
    return 1 - (1 - 1 / one_in) ** ROWS


print("corrected one in    files replaced   tables in 30 days")
for one_in in (10_000_000, 1_000_000, 100_000, 10_000):
    w = scattered(one_in)
    print(f"{one_in:>16}{w:>19.0%}{1 + 30 * w:>20.1f}")
```

The right-hand column assumes that each correction rewrites the file and that the history lasts 30 days. With one row corrected in every hundred thousand, scattered about, 63% of the files are rewritten each day, and the table with its past takes up almost twenty times its own size. The same corrections, side by side, would replace one file in a hundred thousand.

Two levers follow. The first is order: grouping what changes together, the subject of [aula:particao]. The second is not to rewrite. A **deletion vector** is a small file that lists the rows that are no longer valid. The large file stays where it is, and the reader subtracts. The cost does not vanish; it moves to another time: reading always pays a little, and compaction pays for the rewriting later. For someone who has asked to be deleted, there is a serious consequence. The "deleted" row is still inside the **current** file, and the documentation asks for a separate rewriting step before the clean-up [@databricksvac].

## Not every version deserves the same period
A single period treats the version that closed the accounts in the same way as the one that lasted four minutes in the small hours. The alternative is to keep a short window for everything and, beyond it, a few chosen versions: the **landmarks**.

::: teorema What the landmarks cost
Each day, each file is replaced with probability $w$, independently of the others. You keep a window of $p$ days and $K$ landmarks, $\Delta$ days apart, the newest at the start of the window. The expected space, in table sizes, is
$$ 1 + w\,p + (K-1)\left(1 - (1-w)^{\Delta}\right) $$
Keeping everything for the same stretch costs $1 + w\,\big(p + (K-1)\Delta\big)$, which is never less.
:::
::: demonstracao
Count by place in the table, where files succeed one another. There is 1 current file. In the window there are $w\,p$ replacements on average, and each leaves one old file kept. The newest landmark uses files that are either in use or left within the window, and costs nothing.

Take an earlier landmark. Its file only adds space if it is not the same as that of the next landmark, that is, if there was some replacement in the $\Delta$ days between them. That has probability $1 - (1-w)^{\Delta}$. Add up the $K - 1$.

Keeping everything holds on to each replacement in the stretch, $w$ a day. The comparison follows from $1 - (1-w)^{\Delta} \le w\Delta$, the chance of **some** replacement being bounded by the sum of the chances.
:::

```python rodar
import random

WINDOW, LANDMARKS, STEP = 7, 12, 30


def formula(w):
    continuous = 1 + w * (WINDOW + (LANDMARKS - 1) * STEP)
    per_landmark = 1 - (1 - w) ** STEP
    return continuous, 1 + w * WINDOW + (LANDMARKS - 1) * per_landmark


def measure(w, rng, files=400):
    today = LANDMARKS * STEP + WINDOW
    dates = [today - WINDOW - STEP * i for i in range(LANDMARKS)]
    kept = 0
    for _ in range(files):
        born = 0
        for day in range(1, today + 1):
            if rng.random() < w:
                recent = day > today - WINDOW
                marked = any(born <= m < day for m in dates)
                kept += recent or marked
                born = day
    return 1 + kept / files


print("replaced  all  landmarks  simulated")
for w in (0.001, 0.01, 0.1):
    everything, landmarks = formula(w)
    s = measure(w, random.Random(8))
    print(f"{w:>9.1%}{everything:>6.1f}{landmarks:>12.1f}{s:>10.1f}")
```

```svg alt="Above, a continuous one-year band; below, a seven-day window with twelve monthly landmarks spaced out" legenda="The upper band keeps every replacement. The lower one keeps one snapshot a month and the last few days in full, for a third of the space."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="12" y="24" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">Keep everything for a year</text><rect x="20" y="36" width="360" height="40" rx="6" fill="#fb8b8b" opacity=".75"/><text x="200" y="62" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">34.7 tables</text><text x="12" y="112" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">A 7-day window and 12 landmarks</text><path d="M20 152H380" stroke="#a9b7c6" stroke-width="3"/><rect x="336" y="126" width="44" height="52" rx="6" fill="#34d399" opacity=".85"/><g><path d="M336 126V178" stroke="#facc15" stroke-width="4"/><circle cx="336" cy="126" r="6" fill="#facc15"/></g><g><path d="M308 126V178" stroke="#facc15" stroke-width="4"/><circle cx="308" cy="126" r="6" fill="#facc15"/></g><g><path d="M279 126V178" stroke="#facc15" stroke-width="4"/><circle cx="279" cy="126" r="6" fill="#facc15"/></g><g><path d="M250 126V178" stroke="#facc15" stroke-width="4"/><circle cx="250" cy="126" r="6" fill="#facc15"/></g><g><path d="M222 126V178" stroke="#facc15" stroke-width="4"/><circle cx="222" cy="126" r="6" fill="#facc15"/></g><g><path d="M194 126V178" stroke="#facc15" stroke-width="4"/><circle cx="194" cy="126" r="6" fill="#facc15"/></g><g><path d="M165 126V178" stroke="#facc15" stroke-width="4"/><circle cx="165" cy="126" r="6" fill="#facc15"/></g><g><path d="M136 126V178" stroke="#facc15" stroke-width="4"/><circle cx="136" cy="126" r="6" fill="#facc15"/></g><g><path d="M108 126V178" stroke="#facc15" stroke-width="4"/><circle cx="108" cy="126" r="6" fill="#facc15"/></g><g><path d="M80 126V178" stroke="#facc15" stroke-width="4"/><circle cx="80" cy="126" r="6" fill="#facc15"/></g><g><path d="M51 126V178" stroke="#facc15" stroke-width="4"/><circle cx="51" cy="126" r="6" fill="#facc15"/></g><g><path d="M22 126V178" stroke="#facc15" stroke-width="4"/><circle cx="22" cy="126" r="6" fill="#facc15"/></g><text x="20" y="204" fill="#facc15" font-size="15" text-anchor="start">one landmark a month</text><text x="380" y="204" fill="#34d399" font-size="15" text-anchor="end">7 days</text><text x="200" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">12.2 tables, with 10% replaced a day</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M20 152H380"/></circle></svg>
```

These are twelve monthly landmarks, against keeping the whole year. If the table hardly replaces any files, both cost the same, and careful choosing is work with no reward. If 10% are replaced a day, the landmarks cost a third. The reason is in the formula: each landmark costs at most **one** table, however much it changed along the way.

Formats handle this in different ways. Iceberg has tags stored in the table itself: a name points to a version and carries its own expiry period [@icebergspec, sections Snapshot References and Snapshot Retention Policy]. This lesson's package accepts the list at the moment of cleaning:

```python rodar
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

PATH = "lake/bulletin"
for month in range(1, 7):
    data = pa.table({"well": [17], "reading": [month * 10]})
    write_deltalake(PATH, data, mode="overwrite")


def openable():
    good = []
    for v in range(DeltaTable(PATH).version() + 1):
        table = DeltaTable(PATH, version=v)
        try:
            table.to_pyarrow_table(engine="datafusion")
            good.append(v)
        except Exception:
            pass
    return good


print("before:", openable())
deleted = DeltaTable(PATH).vacuum(
    retention_hours=0,
    enforce_retention_duration=False,
    dry_run=False,
    keep_versions=[0, 3],
)
print("files deleted:", len(deleted))
print("after:", openable())
```

Versions 0 and 3 survived, and those not on the list closed. Version 5 was the current one, and 6 and 7 are records of the clean-up itself. There are two traps. The list is not written in the table: the next person who cleans up without it deletes the landmarks. And the log has its own period. In another test, we kept the files and let the package remove the expired log; the old versions began to answer that they did not exist. The data was on disk, and nothing knew which files were which.

So, for a period of years, **copy the landmark's data into a table of its own**. It costs more space and does not depend on anyone remembering.

## Repeating yesterday's number takes more than the version
Fixing the version is a necessary condition for redoing a report. It is not sufficient. You also need:

- **the version of every table read.** Sales at version 40 and prices at today's version give a third number, which was never published. This is the consistent cut from [aula:htap];
- **the program and its parameters**, in the version that ran;
- **the libraries**, because a rounding rule changes between two editions;
- **whatever does not come from the table**: today's date inside the query, a random draw with no seed, a tie settled by the order of the files. Compacting changes that order.

João Felipe Pimentel and colleagues, at the Universidade Federal Fluminense in Brazil, tried to run more than 860 thousand published analysis notebooks again: 24.11% finished, and 4.03% gave the same result [@pimentel2019, p. 1]. The most common causes were missing dependencies, hidden state and inaccessible data [@pimentel2019, p. 8]. They are public notebooks, many never meant to last. Even so, only the third cause is solved by time travel.

There is also the question of the schema. The old version opens with the columns **of that day**. A program from today that asks for a column created last week fails in the past. Renata Galante dealt with this meeting in 2003, in her thesis at the Universidade Federal do Rio Grande do Sul: a model in which the history of the data and the history of the schema are kept together, with queries that cross versions [@galante2003]. We read the abstract. The practical lesson fits on one line: when you record the version number, record the code that read it too.

# quebre
## Restoring repairs the table, not those who have already read it
The challenge in the first pass restored the good version. The table was right again. Now put a second program in the scene: it follows the log and adds up whatever arrives.

```python rodar
import json
from pathlib import Path

import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

PATH = "lake/till"


def news(version):
    log = Path(PATH, "_delta_log", f"{version:020}.json")
    actions = [json.loads(x) for x in log.read_text().splitlines()]
    return sum(
        json.loads(a["add"]["stats"])["numRecords"]
        for a in actions
        if "add" in a and a["add"]["dataChange"]
    )


for amount in (50, 30, 20):
    data = pa.table({"amount": [amount]})
    write_deltalake(PATH, data, mode="append")
DeltaTable(PATH).optimize.compact()
DeltaTable(PATH).restore(1)
print("version  operation  rows seen as new")
history = reversed(list(DeltaTable(PATH).history()))
for version, done in enumerate(history):
    print(f"{version:>7}  {done['operation']:<9}{news(version):>3}")
```

Three rows came in, one at a time. The compaction brought nothing new, and the log says so with a field, `dataChange` set to false, which exists so that readers can ignore it [@deltaprotocolo, section Add File and Remove File]. Restoring to version 1 brought **two** rows marked as new. Whoever adds up from the log counts five rows. The table has two.

The documentation warns that restoring changes data and may duplicate it for anyone reading as a stream [@databrickshist]. Before restoring a table that others consume, answer in writing: who has already read the bad version, what each of them wrote with it, and how each of them goes back. Redoing without duplicating is in [aula:backfill].

If the mistake hit only a few rows, there is a narrower path: correct those alone, by joining the current table with the old version. This is the use shown by the authors of Delta [@armbrust2020, p. 3417]. It keeps the good things that arrived after the mistake, which restoring throws away.

## Deleting the data leaves the name in the log
Someone asks to be taken out of the table. We delete the row and clean up the files, with no waiting period.

```python rodar
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq
from deltalake import DeltaTable, write_deltalake

PATH = "lake/people"


def where(name):
    data = sum(
        name in str(pq.read_table(p)["name"].to_pylist()) for p in Path(PATH).glob("*.parquet")
    )
    log = sum(name in p.read_text() for p in Path(PATH, "_delta_log").glob("*.json"))
    return f"{data} data file(s), {log} of the log"


for name in ("Iara", "Bento"):
    data = pa.table({"name": [name], "well": [17]})
    write_deltalake(PATH, data, mode="append")
print("at the start:  ", where("Iara"))
DeltaTable(PATH).delete("name = 'Iara'")
print("after deleting:", where("Iara"))
DeltaTable(PATH).vacuum(
    retention_hours=0,
    enforce_retention_duration=False,
    dry_run=False,
)
print("after cleaning:", where("Iara"))
```

No data file contains Iara's name any longer. Two log files do. The first kept the smallest and largest value of each column, to speed up reads, and the name was there. The second kept the **order to delete**, with the name written in the filter. The log is only cleaned by its own clock.

Keeping the past and deleting a person are opposite orders, given to the same table by people with good reasons. How to carry out the second one properly is the subject of [aula:apagardelta]. What belongs here is the part that falls to whoever sets the periods: **each extra day of history is an extra day of waiting for the person who asked to leave**, and each landmark is a copy of the name.

## The clean-up that deleted 112,697 people who should have stayed
On 9 January 2021, a clean-up routine ran on the Police National Computer in the United Kingdom. The law required the deletion of records of cases that had not been taken further. The routine also deleted those of 112,697 people who should have stayed, and 26,329 DNA records in a neighbouring system [@homeoffice2021, p. 4].

The report of the independent review tells what came before. The change had been requested in 2007, work began in 2019, it was applied in February 2020 and only ran in November, marking what would be deleted in January [@homeoffice2021, p. 4]. The direct cause was an error in the code. The underlying causes, according to the review, were others: incomplete requirements, tests that did not cover the connected systems, and a team so long-standing and close that its work was accepted rather than checked [@homeoffice2021, p. 5].

Three details are useful to anyone who cleans up tables.

1. **It was the neighbour who noticed.** Without the warning from the fingerprint and DNA teams, the review says it is not clear when the mistake would have been spotted [@homeoffice2021, p. 4].
2. **There was a way back.** All the records could be restored, in a job of fifteen weeks [@homeoffice2021, p. 4]. A clean-up with no cooling-off period would not have had those weeks.
3. **A brake was missing.** Among the recommendations is the automatic suspension of a process according to limits, such as a ceiling on the number of deletions [@homeoffice2021, p. 13].

The third item is cheap in a table. `dry_run=True` returns the list of what would go. Compare its size with that of recent weeks, and stop if it is more than double. The "double" is this lesson's suggestion: choose your own by looking at the history.

## The clean-up that everybody approved
The water-testing consortium, the people and the figures in this scene are fictional.

In November, Everaldo, who looks after the platform, wrote in the channel: "I am going to switch on table clean-up. The storage bill drops by 95%." Eight people reacted with a thumbs-up, among them Noêmia, who signs the laboratory's bulletins. He switched it on with the period that came with the tool, 7 days. The bill went from £7,440 to £408 a month, and the director, Valquíria, praised it in a meeting.

On 12 March, a town council disputed the January bulletin. The paper said 11 for well 17. The table said 9. Noêmia went to open the January version and got an error.

"You deleted my evidence," she said. "I announced it in November, and you approved," he replied. The channel's record bore him out. Except that, to Noêmia, *clean-up* meant taking out the rubbish, and nobody asks whether the rubbish will be missed. The message gave the gain with a number and did not give the loss. **Everaldo did not know about the loss either.** To him, history was something left over that the table piled up. The two of them had approved different words.

And the right value was the 9: the instrument had been recalibrated, and the laboratory corrected the reading in February. Noêmia had done good work and could not show it.

### A default is a decision with no signature
Who chose 7 days? Nobody at the consortium. Jon Jachimowicz and colleagues brought together 58 sets of data, with more than 73 thousand participants, on options that come already ticked. Ticking an option in advance raised the choice of it by 27 percentage points, on average, in the yes-or-no studies. The effect varied a great deal, and it was larger when the option looked like a **recommendation** from whoever designed it, or looked like the normal state of things [@jachimowicz2019, section General discussion].

Those are decisions about consumption, health and the environment, and no study deals with table periods. The bridge is ours. A number that comes with the tool looks like a recommendation and like the normal state at once. The documentation itself explains the 7 by the length of jobs in progress [@databricksvac], not by anyone's need to prove a bulletin.

### Three legitimate requests for the same table
A third voice joined the meeting. Tainá is responsible for personal data. The table holds the name and telephone number of whoever lives beside the well, and two families had asked to be taken out. "If you keep a year, I spend a year telling those families *not yet*."

The table is 2 TB and replaces 10% of its files a day. The price, invented, is £120 per TB a month.

```python rodar
TB, REPLACED, PRICE = 2, 0.1, 120


def monthly(copies):
    return copies * TB * PRICE


options = {
    "no clean-up, 300 days": 1 + REPLACED * 300,
    "90 days for everything": 1 + REPLACED * 90,
    "7 days and 3 landmarks": 1 + REPLACED * 7 + 2 * (1 - 0.9**30),
    "7 days": 1 + REPLACED * 7,
}
for name, copies in options.items():
    print(f"{name:<22}{copies:>5.1f} tables  £{monthly(copies):>5.0f}")
```

| Way out | Who is better off | Who pays |
|---|---|---|
| 90 days for everything | Noêmia, for three months | the bill goes up six times, and the families wait 90 days |
| 7 days and one landmark per bulletin | Noêmia, for a third of the price | the families stay in the landmarks, with name and telephone number |
| 7 days, and the bulletin starts to record the rows it used, without names | Noêmia, for years; the families | Everaldo and Noêmia, two weeks of work; and new questions to the past go unanswered |

They took the third. Each bulletin records, in a small table, the well's code, the value, the date of the reading and the number of the version read. The general period stayed at 7 days. The difference is that somebody has now **chosen** it, and the entry says who and why.

The price was not only the fortnight. In June, a researcher asked what turbidity had looked like in March, before the correction. Turbidity was not in the bulletins, and the answer was "we did not keep it". Noêmia remembered the meeting: she had agreed to that. And the January bulletin was defended with the instrument's logbook, on paper, because the digital evidence never came back.

::: exercicio Rewrite the November notice
Write the message Everaldo should have sent, in up to eight lines. He does not yet know who uses the history.
:::
::: solucao
One version: "Our tables currently keep every old version, and that costs £7,440 a month. I propose deleting whatever left the table more than 7 days ago: the bill drops to £408. **What we lose:** after that, nobody can see what the table looked like a month ago, or redo an old report with that day's data. I do not know who depends on this. If you sign reports, answer auditors or compare old results, reply to me by the 20th with the name of the table. I will speak in person to the laboratory and to finance. Tables with no reply go in on the 21st, with 30 days in the first month and 7 after that."

**Marking, from 0 to 5.** States the loss in the words of the people who use it, without "retention" or "VACUUM" (2). Gives the gain with a number (1). Seeks out those who probably depend on it, instead of waiting for the channel (1). Starts with a step that can be undone, such as a longer period at first (1). A message that only adds "any objections?" scores 1.
:::

**One step up.** A specialist keeps a rule: a clean-up notice without the words "what we lose is" has not been given. A principal gives tables back the three labels of 1987 and asks, when each is created, who will need the past and for how long. A director recognises herself in the praise. Valquíria publicly rewarded a 95% saving and did not ask what was in the 95. After that, the next person to notice a loss would have to spoil a piece of good news from the top.

## What these sums do not guarantee
**Random replacement.** The landmark theorem assumes that every file has the same chance of changing. In real tables, recent days change a lot, and old ones hardly at all. So the cost of keeping falls, and old versions open more often than the guarantee promises.

**One case does not measure frequency.** The British report describes a system from the 1970s, not an open table. It teaches where a clean-up fails, not how many fail.

**Product numbers change.** The defaults of 7 and 30 days were read on 30 December 2026. The behaviour of our programs is that of the `deltalake` package, version 1.7.0.

# agora
## Exercises, from the box of sheets to the examining board
::: exercicio Which versions open?
The period is 10 days, and today is day 40. The table had one commit a day. File A entered on day 0 and is still in use. B entered on day 5 and left on day 12. C entered on day 12 and left on day 33. D entered on day 33 and is still there. The log is complete. Which versions open?
:::
::: solucao
Whatever left by day 30 has been deleted: only B. The versions that use it break, from 5 to 11. C left 7 days ago and still exists.

Versions 0 to 4 open, needing only A, and so do all those from 12 onwards. The 10-day guarantee covered only the versions in force since day 30. The others open by luck: on day 43, versions 12 to 32 stop opening.
:::

::: exercicio The price of six months
A 5 TB table replaces 4% of its files a day. Compare: 7 days for everything; 180 days for everything; and 7 days with monthly landmarks covering six months, that is, 7 landmarks. Answer in TB.
:::
::: solucao
Seven days: $1 + 0.04 \cdot 7 = 1.28$, or 6.4 TB. One hundred and eighty days: $1 + 7.2 = 8.2$, or 41 TB. With landmarks: each one beyond the first costs $1 - 0.96^{30} \approx 0.706$. There are six: $1.28 + 4.24 = 5.52$, or 27.6 TB.

The landmarks save a third, not almost everything, because at 4% a day a table is already nearly a different one after a month. Before paying for 21 TB for six snapshots, ask which columns anyone will look at. A copy of three columns may cost a hundred times less.
:::

::: exercicio What changed between two reports
The table has the version the report used and the current one. Show, well by well, what came in, what went out and what changed value.
:::
::: solucao
```python rodar
import duckdb
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

PATH = "lake/wells"


def write(wells, readings):
    data = pa.table({"well": wells, "reading": readings})
    write_deltalake(PATH, data, mode="overwrite")


def read(version):
    table = DeltaTable(PATH, version=version)
    return table.to_pyarrow_table(engine="datafusion")


write([15, 16, 17], [7, 8, 11])
write([15, 17, 18], [7, 9, 6])
before, now = read(0), read(1)
rows = duckdb.sql("""
    SELECT well, a.reading AS was, b.reading AS became
    FROM before AS a FULL JOIN now AS b USING (well)
    WHERE a.reading IS DISTINCT FROM b.reading
    ORDER BY well""").fetchall()
for row in rows:
    print(row)
```
`FULL JOIN` keeps whatever exists on one side only, and `IS DISTINCT FROM` compares without tripping over empty values. Well 16 went, 17 changed from 11 to 9, and 18 came in. Well 15 does not appear, because it stayed the same. This query, with the numbers of both versions, is the best first page for a dispute. It depends on the old version still opening.
:::

::: exercicio The nine-day job
A full reload takes nine days, writes files all the time and makes a single commit at the end. The period is 7 days, and the full clean-up runs every night. (a) What happens? (b) And if the clean-up is the lite kind, which only looks at the log? (c) Give two repairs and state the price of each.
:::
::: solucao
(a) On the eighth day, the files from the first pass 7 days without being announced. They are deleted. On the ninth, the commit announces files that no longer exist, and reads break.

(b) The lite clean-up does not know about the new files and spares them. The danger changes sides: if the reload **reads** a version of the table that someone replaced halfway through, the old files are in the log and may vanish.

(c) Raise the table's period to 14 days: you pay for more disk for everything, always. Split the reload into smaller commits, one per month of data: no file waits more than hours, and whoever reads in the middle sees half a table. To avoid that, write to a separate table and swap at the end. Suspending the clean-up during the reload also works, with someone responsible for switching it back on.
:::

::: exercicio Compacting without running anyone over
A table receives 96 loads a day, each with one 4 MB file, into the current day. Corrections delete rows from the last three days. The target is 128 MB. Design the compaction routine and estimate how many files a day are left.
:::
::: solucao
The day adds up to 384 MB: three files of 128 MB instead of 96. Compact **one day at a time**, only days four or more days old, once a night. Nobody touches them, so the conflict seen in the lesson does not occur, and each row is rewritten once.

The price: the four recent days add up to 384 small files. If the screens read precisely those days, join yesterday as well, and accept trying again when a correction arrives halfway through. Compacting the current day at each load would be the "everything" policy: it would rewrite $2 + 3 + \dots + 96 = 4{,}655$ files to keep 96.
:::

::: exercicio Qualifying level: choosing the landmarks
Each file of a table has a life interval $[e, s)$, and a file that has left never returns. Keeping a set $S$ of versions costs $c(S)$, the size of the union of their files.
1. Show that $c(S \cup \{v\}) - c(S)$ never increases when versions are added to $S$. What does that say about buying landmarks one by one?
2. With $S = \{v_1 < \dots < v_K\}$, show that $c(S) = |v_1| + \sum_{i=2}^{K} |v_i \setminus v_{i-1}|$.
3. Use item 2 to find, in polynomial time, the cheapest $K$ landmarks that include the first and the last version.
4. Which operation in this lesson breaks the assumption, and what changes?
:::
::: solucao
**1.** The increase is the size of the files of $v$ that are not in the union of $S$. If $S \subseteq S'$, the union of $S'$ contains that of $S$, so fewer files of $v$ are left outside it. The cost of each landmark falls as neighbours are already kept. Charging each department the price of its landmark on its own charges more than the total costs.

**2.** A file of $v_i$ absent from $v_{i-1}$ is also absent from all the earlier ones. It has $s > v_i$. If it were in $v_j$, with $j < i - 1$, it would have $e \le v_j < v_{i-1} < s$, and would be in $v_{i-1}$. So each file is counted once, at the first landmark where it appears.

**3.** Let $m(k, j)$ be the lowest cost of $k$ landmarks ending at $j$. Then $m(1, 1) = |v_1|$ and $m(k, j) = \min_{i < j}\, m(k-1, i) + |v_j \setminus v_i|$. There are $Kn$ states and $n$ options in each: $O(Kn^2)$, after working out the differences.

**4.** Restoring. The file leaves and comes back, and its life stops being an interval. Item 2 then counts twice whatever came back, and the result becomes an upper bound. Item 1 still holds, because it speaks only of unions. Bhattacherjee and colleagues study the general problem, with branches and with versions kept as differences. Most of the variants are NP-hard [@bhattacherjee2015, p. 1347].

**Marking, from 0 to 10.** Item 1: 2 marks, with the consequence. Item 2: 3, one of them for using the interval. Item 3: 3. Item 4: 2.
:::

## A research plan that fits in four weeks
**Question.** How far back do people in your organisation really travel, and how much is paid beyond that?

**Data.** The query record, with the table, the version or date requested and its age at that moment. For each table, the current size and the size of whatever has left the list. Do not keep the text of the queries without permission.

**Method.** Plot the curve of the ages requested. Mark the current period on it. Then interview whoever made the three oldest requests, and whoever signs reports that never appeared in the list.

**Threats to validity.** Anyone who needed it and failed does not show up as a request: look for the errors too. One quarter does not see the annual audit. And an absence of requests may mean that nobody knows the feature exists.

**What would change your mind.** If every request is less than two days old, the short window is defensible, and the subject becomes the signed report, which calls for a table of its own.

# lembrar
## What is proved, what was measured and what is a choice
- **Proved, within the model.** Every version in force during the last $R$ days opens. Beyond that, it lasts until the first of its files vanishes. Joining everything at each load rewrites a quadratic volume. A landmark costs at most one table.
- **Seen in our program, with `deltalake` 1.7.0.** An old version opens and the next one does not. Compaction loses to whoever deleted a row. Restoring makes old rows look new. The log keeps the name of the person who was deleted.
- **Measured by others.** Compacting in smaller units avoided the conflicts in a synthetic workload. Options ticked in advance pull the choice, with a widely varying effect.
- **Choice.** The period for each table, the landmarks, who is told, and what the organisation agrees to forget.

How far we read: of the 15 works in this lesson, one was read only in its abstract, and its note says so.

::: debate Should the table be the organisation's archive?
**Yes, by design**, was Stonebraker's bet: when the application needs history, it makes more sense for the database to look after it than each program on its own [@stonebraker1987, p. 18].

**No**, answers the current documentation: the history should not serve as a long-term archive [@databrickshist]. And the PostgreSQL team removed the feature because the cost fell on everyone while few people used it [@postgres64].

Both sides accept the same premise, that somebody has to pay. In 1987, the label on each table decided who. What our scene suggests is a middle way: the table looks after **regret**, which is measured in days, and a record of its own looks after **evidence**, which is measured in years.
:::

## Open problems
::: aberto Cleaning up while knowing who is reading
Oh and colleagues show a catalogue that counts references between tables, copies and sessions, and deletes only what nobody can reach [@oh2026, p. 6-7]. They acknowledge that the catalogue cannot stop an engine from going on reading after it has lost the reference [@oh2026, p. 7]. **Question:** what share of real readers would agree to register? **Method:** compare, over a month, the accesses seen in storage with those seen in the catalogue. **Threat:** those who read from outside are the ones who show up least. **Would change the conclusion:** if almost everyone went through the catalogue, the period could fall from days to minutes.
:::
::: aberto Joining files with an eye on what will be kept
The policies studied by Mathieu and colleagues balance reading and rewriting [@mathieu2024, p. 4]. In the parts we read, the space of old versions does not enter the sum. **Question:** with a period $p$, which policy minimises reading, rewriting and old space at the same time? **Method:** add a term proportional to the volume rewritten in the last $p$ days and compare the lesson's four policies. **Threat:** arrivals of equal size favour the doubling one.
:::
::: aberto Versions that never stop arriving
Bhattacherjee and colleagues solve the case in which all the versions are already known, and leave for later the case in which they arrive one by one [@bhattacherjee2015, p. 1347]. **Question:** when should today's version be promoted to a landmark, without knowing whether anyone will ask for it? **Data:** the curve of ages from the plan above. **Would change the conclusion:** if old requests always fall at month ends, a calendar rule beats any algorithm.
:::

## What to take into Monday
Four questions for each important table: who signs something based on it? What is the longest job that reads or writes it? Who can ask to be taken out of it? And **who chose the current period?** If the last answer is "it came like that", you have found a decision waiting for an owner.

To go on, read Stonebraker's paper, which is short and full of choices stated out loud, and then the first six pages of Mathieu and colleagues. The lesson [aula:lakehouse] takes up the question left out here: what happens when the change has to hold in two tables at the same time.
