# ideia
## An incremental load swaps work for a promise from the source
Copying everything asks nothing of anybody. Fetching only what changed asks the source to **tell** what changed, and to tell all of it. Thomas Jörg and Stefan Deßloch, of the University of Kaiserslautern, describe the price in programmers' effort: the machine gain comes with separate and more complex programs, one for the first load and another for those that follow [@jorg2009, p. 328].

::: definicao Three parts of a load by mark
- The **change column** $s$ is a value the source writes in each row and that grows with time: a time of day, a version number.
- The **mark** $w$ is a value kept by the target. The next load asks for the rows with $s \ge w - h$.
- The **overlap** $h$ is how far the load goes back on purpose.
:::

The same authors say what a change column **cannot** tell, however good it is: deletions, the value the row had before and, when there is a single column, whether the row is new or altered. They call the result **partial** change data [@jorg2009, p. 332 and 335]. Many of the defects in this lesson are born of treating partial data as complete.

## Two different things are called a watermark
In a batch load, the mark says **how far I have read**. It is a memory held by the target. In streaming systems, the same expression means something stronger: an indication that nothing older is still to come. Akidau and colleagues define it as a function that never goes backwards and that always stays below the time of every event yet to arrive [@akidau2021, p. 3136].

The lesson's mark only becomes the second thing if somebody subtracts the maximum lateness. Some engines do exactly that: they keep the latest time seen and subtract a grace period. The authors call that version non-conformant, because lateness greater than the grace period proves it wrong [@akidau2021, p. 3136]. It is the overlap, under another name. The streaming case is in [aula:marca].

## The subject has thirty years of research, under another name
People who study databases call the problem incremental view maintenance: there is a table calculated from others, and you want to update it without recalculating. In 1995, Zhuge and colleagues warned that separating the source from the warehouse breaks the known methods, because the source goes on changing while the warehouse calculates; we read the abstract [@zhuge1995]. Jörg and Deßloch add that these methods assume all the changes are known, old values included, which capture by column does not give [@jorg2009, p. 329 and 330]. In 2000, Luciane Agner, at the Federal University of Paraná in Brazil, proposed an algorithm for several sources whose advantage, in her words, was letting the user choose how often to update [@agner2000, p. 62].

## Neighbours that live in other lessons
- **How often to run**: [aula:lote].
- **Reading the database's log instead of the column**: [aula:cdc]. It brings deletions and old values.
- **Redoing a whole period**: [aula:backfill].
- **Finding what is missing by comparing both sides**: [aula:reconciliar], with the blind spot of each check.
- **Keeping the versions instead of overwriting**: [aula:scd].

# imagine
## The messaging app knows all of them; your load does not
The picture gets the gesture right: carry on from the mark and scroll up a little. It hides three differences.

**In the group, the late message appears on the screen.** You see it as you pass. In the load, it goes into a position that nobody will ever look at again, and nothing flashes.

**A deleted message leaves a trace.** Many apps write "this message was deleted". A row deleted from a table leaves nothing, and absence has no time.

**The app writes the time, in the same way for everyone.** In a company system, the time of the change may be written by the screen, by an overnight program or by nobody. The mark trusts a column that another team fills in. This lesson's scene is about that.

# preveja
## "If I load more often, I lose less"
A team used to load once a day and seldom noticed anything missing. It began to load every 5 minutes, to have newer data, and the gaps appeared. Is the defect new?

::: teorema When a record is lost
Loads start every $I$ minutes. Each one reads what has $s \ge w - h$, where $w$ is the start time of the previous load. A record receives the time $s$ and only becomes visible $L$ minutes later. If the time of the change falls at any point of the interval with the same chance, the record is lost with probability
$$ \min\left(1, \max\left(0, \frac{L - h}{I}\right)\right) $$
:::
::: demonstracao
Let $r$ be the start of the first load in which the record is visible, and $V$ the time between its becoming visible and $r$. Then $r = s + L + V$, with $V$ uniform between $0$ and $I$. That load reads from $r - I - h$. The record is left out when $s < r - I - h$, that is, when $L + V > I + h$, or $V > I - (L - h)$. The chance of this is $(L - h)/I$, limited to between 0 and 1.

The loads that follow start reading from points that are newer still. Whatever was left out of the first is left out of them all.
:::

::: experimento The same lateness, three rhythms
Most records become visible in seconds; 1.9% take 3 minutes; one in a thousand takes 40. Place a bet: how many times what the daily load loses does the 5-minute load lose, with no overlap?
```python rodar
import random

# (lateness in minutes, share of the records)
LATENESS = [(0.1, 0.980), (3, 0.019), (40, 0.001)]


def loss(interval, overlap):
    total = 0
    for late, share in LATENESS:
        chance = (late - overlap) / interval
        total += share * max(0, min(1, chance))
    return total


def simulate(interval, overlap, n=100_000):
    draw = random.Random(6)
    values, weights = zip(*LATENESS)
    lost = 0
    for late in draw.choices(values, weights, k=n):
        until_load = draw.uniform(0, interval)
        lost += late + until_load > interval + overlap
    return lost / n


print("interval | overlap | lost in 1 million | draw")
for interval in (1440, 60, 5):
    for overlap in (0, 15, 40):
        p = loss(interval, overlap)
        s = simulate(interval, overlap)
        print(f"{interval:8} | {overlap:7} | {p * 1e6:17.0f} |", f"{s * 1e6:5.0f}")
```
:::

With no overlap, the daily load loses 135 in a million, and the 5-minute one 32 thousand: more than 200 times as many. The defect was there from the start. Loading once a day hid it, because only what is in transit at the instant of the cut is at risk, and the frequent load has 288 cuts a day. The last line of each rhythm shows the other half: with an overlap equal to the greatest lateness, the loss is zero in all of them.

**When you raise the frequency of a load, review the overlap on the same day.**

## "I have never seen a delay of more than an hour"
Seen where? If it was measured at the target, it could not have shown anything else. A record that reached the target met $L + V \le I + h$, so its lateness is at most $I + h$. The greater ones are not there to be measured.

::: experimento Measuring lateness where it does not show
Here lateness varies a great deal, with an average of 20 minutes. The load runs every hour.
```python rodar
import random


def loads(overlap, interval=60, n=20_000):
    draw = random.Random(2)
    arrived, lost = [], []
    for _ in range(n):
        late = draw.expovariate(1 / 20)
        until_load = draw.uniform(0, interval)
        if late + until_load <= interval + overlap:
            arrived.append(late)
        else:
            lost.append(late)
    return arrived, lost


for overlap in (0, 30):
    arrived, lost = loads(overlap)
    everything = arrived + lost
    print(
        f"overlap {overlap}: greatest lateness at the target",
        f"{max(arrived):.0f},",
        f"at the source {max(everything):.0f},",
        f"lost {len(lost)} of {len(everything)}",
    )
```
:::

```svg alt="Lateness bars that shrink; those up to 60 minutes are green, the longer ones are red and lie behind a line" legenda="Illustrative heights. Whoever measures at the target has only the green bars, and concludes that the red ones do not exist."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><rect x="127" y="30" width="247" height="130" fill="#3b1d22"/><path d="M34 160H380" stroke="#64748b" stroke-width="2"/><rect x="35" y="40" width="13" height="120" fill="#34d399"/><rect x="50" y="78" width="13" height="82" fill="#34d399"/><rect x="66" y="104" width="13" height="56" fill="#34d399"/><rect x="81" y="122" width="13" height="38" fill="#34d399"/><rect x="97" y="134" width="13" height="26" fill="#34d399"/><rect x="112" y="142" width="13" height="18" fill="#34d399"/><rect x="128" y="148" width="13" height="12" fill="#fb8b8b"/><rect x="143" y="152" width="13" height="8" fill="#fb8b8b"/><rect x="159" y="154" width="13" height="6" fill="#fb8b8b"/><rect x="174" y="156" width="13" height="4" fill="#fb8b8b"/><rect x="190" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="205" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="220" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="236" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="251" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="267" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="282" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="298" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="313" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="329" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="344" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="360" y="157" width="13" height="3" fill="#fb8b8b"/><path d="M127 24V166" stroke="#facc15" stroke-width="3"/><text x="135" y="50" font-size="15" fill="#facc15">the target sees up to here</text><text x="135" y="84" font-size="15" fill="#fb8b8b">these never arrive</text><text x="34" y="182" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="127" y="182" font-size="15" fill="#a9b7c6" text-anchor="middle">60</text><text x="219" y="182" font-size="15" fill="#a9b7c6" text-anchor="middle">120</text><text x="312" y="182" font-size="15" fill="#a9b7c6" text-anchor="middle">180</text><text x="207" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">lateness, in minutes</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3s" repeatCount="indefinite" path="M359 140H136"/></circle></svg>
```

Whoever measures at the target sees 59 minutes and concludes that an hour is the limit. They raise the overlap, and the "greatest lateness" rises with it. The sign that the overlap is short is this: the greatest value observed presses up against the most the load is able to see. Measure at the source, comparing the time of the change with the time the transaction was committed, or do a full load and look at the ones that were missing.

# rodar
## The tie that is lost at the turn of the page
The lesson showed why to use `>=`. The case in which the tie is large is still missing. Somebody corrects 5 thousand rows in a single command, and all of them receive the same time. The load reads in pages, so as not to ask for everything at once.

::: experimento Five rows with the same time, pages of three
The first rule carries on from the latest time read. The second carries on from the pair (time, number). Look at which numbers each one fetches on the second page.
```sql rodar
create table source (id int, changed time);
insert into source values
  (1, '09:40'), (2, '10:00'), (3, '10:00'),
  (4, '10:00'), (5, '10:00'), (6, '10:20');

with page1 as (
  select * from source order by changed, id limit 3),
last_read as (
  select changed, id from page1
  order by changed desc, id desc limit 1),
time_only as (
  select o.id from source o, last_read f
  where o.changed > f.changed order by o.changed, o.id limit 3),
pair as (
  select o.id from source o, last_read f
  where (o.changed, o.id) > (f.changed, f.id)
  order by o.changed, o.id limit 3)
select 'page 1' as reading, string_agg(id::text, ' ') as numbers
from page1
union all select 'page 2 by time only', string_agg(id::text, ' ')
from time_only
union all select 'page 2 by the pair', string_agg(id::text, ' ')
from pair;
```
:::

By time, the second page skips 4 and 5. Swapping `>` for `>=` does not save it: the page would go back to the start of the tie and, if the tie is larger than the page, the reading would never get out of there. The pair works because it **does not tie**: two different records never have the same pair. That is the general rule. The reading position needs to be a unique value, and a time almost never is.

## A mark the database guarantees
An overlap in time depends on a number nobody promises. There is another mark, which swaps the time for the transaction number. Databases that keep versions, such as PostgreSQL, can answer: **which is the oldest transaction that has not finished yet?** The documentation calls that value the `xmin` of the snapshot [@pgsnapshot, section 9.27].

::: teorema Below the horizon, nothing new appears
Each row keeps the number $x$ of the transaction that last wrote it, and numbers are given in increasing order when transactions begin to write. Let $H$ be the number of the oldest one still open at the instant of a snapshot. The load reads, in that snapshot, the rows with $H_0 \le x < H$, where $H_0$ is the horizon of the previous load. Then every committed write is read by some load, or a newer version of the same row is.
:::
::: demonstracao
Every transaction with a number below $H$ has already finished, because $H$ is the oldest one open. The committed ones are visible in the snapshot, and no new one will arise with a number below $H$, since the next numbers are larger.

Take a committed write with number $x$. The horizons grow from one load to the next and go past $x$ once $x$ and those before it finish. In the first load with $H > x$, we have $H_0 \le x < H$, and the row is visible with $x$, or it was rewritten by a later transaction $x' > x$. In the second case, the same argument holds for $x'$.
:::

We ran this on a PostgreSQL 18.7. The transaction of order 3 began, wrote and stayed open for three seconds. In the meantime, orders 1 and 2 came in and the first load went by. The script does not run on the page, because it needs a server and two connections at the same time:

```sql
create table orders (
  id int primary key, amount int,
  changed timestamptz default clock_timestamp(),
  tx xid8 default pg_current_xact_id());

-- at each load: store the horizon together with the data
select pg_snapshot_xmin(pg_current_snapshot());
select * from orders where tx >= :previous and tx < :horizon;
```

| | Mark by time | Mark by transaction |
|---|---|---|
| Load 1, with order 3 open | read 1 and 2; mark at the time of 2 | horizon 753, the transaction of 3; read nothing |
| Load 2, after the commit | read 2 | read 1, 2 and 3 |
| Order 3 | lost for ever | arrived |

```svg alt="Timeline: the transaction of order 3 starts before and ends after load 1; orders 1 and 2 fit inside it" legenda="The yellow bar crosses the first load. One mark prefers not to wait and loses 3; the other waits for it."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M238 24V170M350 24V170" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><text x="238" y="18" font-size="15" fill="#a9b7c6" text-anchor="middle">load 1</text><text x="350" y="18" font-size="15" fill="#a9b7c6" text-anchor="middle">load 2</text><text x="92" y="55" font-size="16" fill="#facc15" text-anchor="end">order 3</text><rect x="110" y="36" width="190" height="26" rx="4" fill="#facc15"/><text x="92" y="99" font-size="16" fill="#6aaeff" text-anchor="end">order 1</text><rect x="160" y="80" width="14" height="26" rx="4" fill="#6aaeff"/><text x="92" y="143" font-size="16" fill="#6aaeff" text-anchor="end">order 2</text><rect x="205" y="124" width="14" height="26" rx="4" fill="#6aaeff"/><text x="115" y="55" font-size="15" fill="#14181d" font-weight="700">open transaction</text><text x="200" y="196" font-size="15" fill="#fb8b8b" text-anchor="middle">by time: 1 and 2 now, 3 never</text><text x="200" y="222" font-size="15" fill="#34d399" text-anchor="middle">by transaction: none now, 1, 2 and 3 later</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3.4s" repeatCount="indefinite" path="M110 170H350"/></circle></svg>
```

Notice the price, in the first row. Orders 1 and 2 were ready and **waited**, because an older transaction was still open. The mark by time prefers to be fast and may lose. The mark by transaction prefers not to lose and may stall: a forgotten open session, on any table of the database, freezes the horizon. It is the same culprit that prevents the clean-up in [aula:mvcc].

Three precautions. The default value only applies on insertion: for updates, a trigger needs to rewrite `tx`. A database restored on another machine may restart the numbering, and then the stored mark is not valid. And it is one more column in a table that has an owner.

# linhas
## Line 7: writing by key repairs the copy, and not what is worked out from it
Writing by `id` makes rereading harmless, as long as the newest version wins. The proof of that property is in [aula:sfcdc]. The problem begins one step further on, when the load does not write rows but **accumulates** a total.

Suppose the target stores sales by day. The load reads the new records, adds them up and puts them on top of the total. With an overlap, some records are read again. Now rereading is not harmless: it counts them twice. And, if an order of 100 became 80, adding 80 gives 180.

::: teorema Redoing the groups touched
A summary stores, for each group $g$, a value worked out from the group's rows. After a load, let $T$ be the set of groups that contain some row that was read, in its new version **or** in the old one. If the groups in $T$ are recalculated from the full copy and the others stay as they were, the summary equals the one you would get by recalculating everything.
:::
::: demonstracao
A group outside $T$ gained no row, lost no row and had no row altered: its rows are the same, and so is its value. A group in $T$ was recalculated from the current rows. The two cases cover all the groups.
:::

The detail "in the old one" is what people forget most. If a sale moved from the 3rd to the 4th, both days need to be redone. The change column shows only the new value, the 4th. To know about the 3rd, compare with the copy you already have **before** writing over it.

## When the result joins two tables, there are two marks
Another common case: the final table joins visits and owners. The load looks at the mark of the visits. The owner moved to another district, and no visit changed.

::: experimento The change that came in through the other table
Owner 1 moves to the South, and a new visit by owner 2 comes in. Compare the three rules with the full recalculation.
```sql rodar
create table visit (id int, owner int, amount int, changed int);
create table owner (id int, district text, changed int);
insert into owner values (1, 'Centre', 1), (2, 'North', 1);
insert into visit
  values (10, 1, 50, 1), (11, 2, 70, 1), (12, 1, 30, 1);
create view correct as
  select v.id, o.district, v.amount,
    v.changed as mv, o.changed as mo
  from visit v join owner o on o.id = v.owner;
create table stored as select * from correct;

update owner set district = 'South', changed = 5 where id = 1;
insert into visit values (13, 2, 20, 5);

create table one as select * from correct where mv > 1;
create table two as
  select * from correct where mv > 1 or mo > 1;
with rule as (
  select 'mark of the visits' as name, * from one
  union all select 'mark of the visits', * from stored
    where id not in (select id from one)
  union all select 'both marks', * from two
  union all select 'both marks', * from stored
    where id not in (select id from two)
  union all select 'recalculate all', * from correct)
select name, district, sum(amount) as total
from rule group by name, district order by name, district;
```
:::

The first rule leaves 80 in the Centre, where nobody lives any more. The grand total is the same in all three, 170, and so no check on totals raises the alarm.

Behind this lies an old identity, which Budiu and colleagues derive as a special case of a general theory [@budiu2023, p. 4 of the 2022 version]. If $A$ and $B$ are the tables **before** the change, and $\Delta A$ and $\Delta B$ are the rows added, the join changes by
$$ \Delta(A \bowtie B) = (\Delta A \bowtie B) \cup (A \bowtie \Delta B) \cup (\Delta A \bowtie \Delta B) $$
There are three pieces. Whoever looks at the mark of one table works out only the first and the third. For the one in the middle, you have to search, in the **large** table, for all the rows linked to the few changes of the small one. The authors sum up the price: the work is proportional to the change, and what is stored is proportional to the whole tables [@budiu2023, p. 2 of the 2022 version].

One honest choice is not to update: "the district is the one on the day of the visit". Then the first rule is right, and what is missing is writing it down. That decision is the one in [aula:scd].

## Changing one row in a thousand can rewrite everything
Incremental sounds like a synonym for cheap. Reading little is cheap. Writing depends on where the changes fall. In tables made of files, altering one row rewrites, by default, the whole file it is in [@deltavetores].

If each row changes with chance $f$, independently, and each file has $n$ rows, the share of files with at least one change is $1 - (1 - f)^n$.

::: experimento How much of the table is rewritten
Each file has 100 thousand rows. At what proportion of changes do you think half of the files have already been touched?
```python rodar
def files_touched(share, rows_per_file):
    return 1 - (1 - share) ** rows_per_file


print("changed per day | files rewritten")
for share in (0.000001, 0.00001, 0.0001, 0.001):
    touched = files_touched(share, 100_000)
    print(f"{share:15.4%} | {touched:15.1%}")
```
:::

```svg alt="Twelve files with twelve scattered changes, all marked; beside them, the same twelve changes in two files" legenda="There are twelve changes on both sides. What decides the cost of writing is how many files they fall in."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="104" y="24" font-size="16" fill="#e6edf3" text-anchor="middle">scattered</text><rect x="24" y="38" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="32" cy="56" r="3.500" fill="#facc15"/><rect x="66" y="38" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="74" cy="59" r="3.500" fill="#facc15"/><rect x="108" y="38" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="116" cy="64" r="3.500" fill="#facc15"/><rect x="150" y="38" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="158" cy="48" r="3.500" fill="#facc15"/><rect x="24" y="84" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="32" cy="108" r="3.500" fill="#facc15"/><rect x="66" y="84" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="74" cy="101" r="3.500" fill="#facc15"/><rect x="108" y="84" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="116" cy="95" r="3.500" fill="#facc15"/><rect x="150" y="84" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="158" cy="99" r="3.500" fill="#facc15"/><rect x="24" y="130" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="32" cy="143" r="3.500" fill="#facc15"/><rect x="66" y="130" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="74" cy="151" r="3.500" fill="#facc15"/><rect x="108" y="130" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="116" cy="155" r="3.500" fill="#facc15"/><rect x="150" y="130" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="158" cy="147" r="3.500" fill="#facc15"/><text x="104" y="198" font-size="15" fill="#fb8b8b" text-anchor="middle">12 of 12 rewritten</text><text x="296" y="24" font-size="16" fill="#e6edf3" text-anchor="middle">in recent days</text><rect x="216" y="38" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="258" y="38" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="300" y="38" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="342" y="38" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="216" y="84" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="258" y="84" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="300" y="84" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="342" y="84" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="216" y="130" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="258" y="130" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="300" y="130" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="308" cy="142" r="3.500" fill="#facc15"/><circle cx="317" cy="142" r="3.500" fill="#facc15"/><circle cx="326" cy="142" r="3.500" fill="#facc15"/><circle cx="308" cy="155" r="3.500" fill="#facc15"/><circle cx="317" cy="155" r="3.500" fill="#facc15"/><circle cx="326" cy="155" r="3.500" fill="#facc15"/><rect x="342" y="130" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="350" cy="142" r="3.500" fill="#facc15"/><circle cx="359" cy="142" r="3.500" fill="#facc15"/><circle cx="368" cy="142" r="3.500" fill="#facc15"/><circle cx="350" cy="155" r="3.500" fill="#facc15"/><circle cx="359" cy="155" r="3.500" fill="#facc15"/><circle cx="368" cy="155" r="3.500" fill="#facc15"/><text x="296" y="198" font-size="15" fill="#34d399" text-anchor="middle">2 of 12 rewritten</text></svg>
```

With 1 change in 10 thousand rows, practically every file is rewritten. The "incremental" load read 0.01% and wrote 100%, and paid for the search as well. In that case, recalculating everything costs the same and does not build up defects.

The sum assumes scattered changes. In real life, they tend to gather in recent days. If the table is organised by date, most of the old files are never touched, and incremental pays off again. There is also a feature that marks the old rows in a separate file and postpones the rewriting; whoever reads later joins the two [@deltavetores]. The cost changes place and time.

The dbt manual lists three things on which the choice of strategy depends: the volume, the trust you have in the unique key and what the platform accepts [@dbtestrategia]. Add a fourth: **where** the changes fall.

# quebre
## Three hundred and twelve phone calls about animals already vaccinated
The Bicho Solto chain of veterinary clinics, the people and the figures are fictional.

Zuleica, at the reception of one of the clinics, answered the fifth angry call of the morning. "You told me to bring the dog in for his vaccine. He had it in May, right there, with Dr Inês." She opened the system. There it was: 14 May. The list she had received from head office said otherwise.

The list came from Tainá, who looks after the data for analysis. Her load is the one in this lesson, with a mark, a two-hour overlap and writing by key. It had been running for eight months without a failure. That afternoon Tainá compared the two databases and found 1,940 animals with a different vaccine date. All of them had changed on the same night, 22 May. In none of them did the `changed_at` column record it.

The clinics' system belongs to Gaspar. In May, a batch of vaccine had been typed in with the wrong code, and he corrected 1,940 records with one command, at two in the morning. He did not touch `changed_at`, and he did so on purpose.

```svg alt="One column at the top and two readings: for Gaspar, tell the owner; for Tainá, read the row again" legenda="The same name, two promises. Neither was written down, and the May repair respected only the first."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><rect x="120" y="12" width="160" height="42" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="39" font-size="17" font-weight="700" fill="#facc15" text-anchor="middle">changed_at</text><path d="M150 54L96 86M250 54L304 86" stroke="#a9b7c6" stroke-width="2"/><rect x="12" y="86" width="180" height="78" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="102" y="108" font-size="16" font-weight="700" fill="#6aaeff" text-anchor="middle">Gaspar</text><text x="102" y="131" font-size="15" fill="#e6edf3" text-anchor="middle">the clinic changed it,</text><text x="102" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">tell the owner</text><rect x="208" y="86" width="180" height="78" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="298" y="108" font-size="16" font-weight="700" fill="#34d399" text-anchor="middle">Tainá</text><text x="298" y="131" font-size="15" fill="#e6edf3" text-anchor="middle">the row changed,</text><text x="298" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">read it again</text><text x="200" y="192" font-size="15" fill="#fb8b8b" text-anchor="middle">technical repair: 1,940 records, time unmoved</text><text x="200" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">right for one, invisible to the other</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M250 54L304 86"/></circle></svg>
```

### Why he did not touch the column
When `changed_at` moves, the system sends the owner a message: "your animal's record has been updated". The year before, a similar repair had woken six thousand people at three in the morning. Gaspar spent a week answering complaints, one by one. Since then, a technical repair does not touch that date. To him, `changed_at` meant **changed by the clinic, and the owner needs to know**.

To Tainá, it meant **the row changed**. She had never asked. She read the column's name, looked at a few examples and built eight months of reports on her reading of it. Nor had she ever told Gaspar that somebody depended on it.

The defect was not in the overlap, and no overlap would catch it. A change that does not write the time has infinite lateness.

### Who should have told whom
The first meeting went down that road. Lúcio, the director, asked why Gaspar did not give notice before touching the database. Gaspar asked whom he should have told.

Research knows the question. Lercher and colleagues interviewed 17 professionals from 11 companies about changes in services that other teams consume. Nine described problems of communication: not knowing whom to tell, forgetting, telling them wrongly. Seven had no record of who consumed what they made. Eight relied on somebody's memory [@lercher2023, p. 11 and 12 of the arXiv version]. It is a study of interfaces between services, with people who publish those interfaces on purpose. Gaspar did not even know that the column was one.

The same paper cites a limit to Lúcio's obvious solution: in another study, people said they were buried under change notices [@lercher2023, p. 11 of the arXiv version]. If Gaspar tells everyone everything, within a month nobody will read it. Cleidson de Souza, a Brazilian researcher, and David Redmiles followed two software teams from the inside and described the strategies by which people deal with the effect of other people's changes, which they called impact management; we read the abstract [@desouza2008]. The idea we take from that for the scene is that this care is work, and somebody needs to have time for it.

### Three repairs with three owners
Tainá wrote down the options, with who pays for each:

- **Gaspar touches the column every time.** It repairs the load within a day. The messages in the small hours come back, and the ones who pay are the animals' owners and himself.
- **A new column, `written_at`, filled in by the database itself.** It is the right solution: each question gets its own column. It costs two weeks of Gaspar's time, in the middle of the vaccination campaign, and a trigger on a table on which the eleven clinics depend all day long.
- **A full comparison once a week.** It asks nothing of Gaspar. It costs machine time, which is hers, and lets an error live for up to seven days.

They agreed on the third now, the second for after the campaign, with a date, and a one-line rule for the meantime: before a mass command, Gaspar writes in a channel which tables and how many records. Nothing more. Tainá runs the comparison the next day.

Nobody came out whole. Gaspar gained a task because of a dependency he never accepted. Tainá began to publish, beside each report, the date of the last full comparison, which reminds everyone that the other six nights are a bet. And there were the 312.

Lúcio wanted to correct the list and move on. Tainá asked to tell the clinics. She said that the failure had begun in May, that it was in her load, and that two other reports used the same base. The receptions rang the 312 owners to apologise. Zuleica made 41 of those calls, and asked, with reason, why the unpleasant part had landed on her. Lúcio had no good answer. He had it shared with head office.

::: exercicio Before trusting the column
You are going to build a load on the table `enrolments`, from the system of a swimming school. It has the column `updated_at`. The person who looks after the system is Noêmia, whom you do not know and who has little time. Write the message to her, in up to seven lines.
:::
::: solucao
One version: "Noêmia, I am on the reports team and I am going to start reading the `enrolments` table once an hour, from a copy, without weighing on the system. I depend on the `updated_at` column changing whenever the row changes. Three yes-or-no questions: (1) do repairs made directly in the database update that column? (2) is there an overnight routine that alters enrolments? (3) is a cancelled enrolment deleted from the table? If any answer is 'I don't know', that is fine: I will test it in the rehearsal environment and tell you what I find. And please make a note that my team depends on it. If one day it needs to change, let me know with whatever notice you can."

**Marking, 0 to 5.** Says what will be read and with what weight on the system (1). Says which behaviour it depends on (1). Asks about direct commands and about deletion, and not only "is the column reliable?" (2). Leaves on record that there is a dependency, with a name (1). Take off a point for asking her to change something before knowing whether there is a problem.
:::

**One step up.** A specialist tests the column before trusting it: changes a row in every possible way in rehearsal and watches what happens to the time. A principal sees that the clinics' system gained a customer without gaining a contract, and looks for how many others there are. The agreement that was missing is the one in [aula:confirmarorigem] and [aula:contrato]. Lúcio, who is in charge, had asked for the vaccine report "for yesterday", eight months earlier. The question to Gaspar would have taken two days, and Tainá, with the deadline in her hand, did not ask it. He only learned this because she wrote it in the timeline.

## Other ways for the mark to lie
| What you see | What happened | How to find out |
|---|---|---|
| zero rows, no error | nothing changed, or the filter is in the future | compare the mark with the source's clock; a mark ahead of it is a defect |
| the load rereads a lot, always | the mark lost its time and kept only the date | look at the stored value, and not at the one in the program |
| a gap of one hour a year | the column stores local time, and the clocks went back | store in UTC; check whether the source has ever had summer time |
| a whole day repeated | somebody moved the mark back by hand to repair something | record who changed the mark and why |
| rows from tomorrow | a device with a fast clock writes the time | never move the mark past the database's clock |

The last case deserves attention. A single row dated 2099 makes the mark leap that far, and the loads that follow end in silence, with zero rows, for ever. Limit the mark to the database's time at the start of the load, and set the strange row aside, as in [aula:gate].

# agora
## Exercises, from the mark to the qualifying exam
::: exercicio Who is left out
The loads run at 10:00 and at 11:00, with a 10-minute overlap on the start time of the previous one. Say in which load each record comes in, if it does: (a) changed 10:20, visible 10:21; (b) changed 9:55, visible 10:02; (c) changed 9:48, visible 10:03; (d) changed 9:30, visible 9:58.
:::
::: solucao
The 11:00 load reads from 9:50. (a) At 11:00. (b) At 11:00: 9:55 is inside the overlap. (c) Never: at 10:00 it was not visible, and at 11:00 it is already too old. Its lateness was 15 minutes. (d) At 10:00, because it was visible and the 10:00 load read from 8:50.
:::

::: exercicio How much overlap?
A load runs every 10 minutes. Measured at the source, 99% of the records become visible within 1 minute, and the rest in 25. There are 200 thousand records a day. (a) How many are lost per day with no overlap and with an overlap of 5? (b) How much is reread per day with an overlap of 25, if changes arrive evenly? (c) What do you choose?
:::
::: solucao
(a) With no overlap: $0.99 \cdot 1/10 + 0.01 \cdot 1 = 0.109$, in the worst case in which all of the 99% take a full minute: up to 21,800 a day. With an overlap of 5, the 99% are safe, and the others have $(25-5)/10 > 1$: all are lost, 2,000 a day.
(b) Each load rereads 25 minutes besides the 10 new ones. That is 2.5 times the day's volume, or 500 thousand extra reads.
(c) An overlap of 25 or more, because rereading is cheap and the loss does not show. If 500 thousand reads weigh on the source, an overlap of 5 in the ordinary loads and one of 2 hours in one load a day rereads far less and still picks up the late ones. The price is that a slow record appears only the next day.
:::

::: exercicio The total that grows by itself
A table stores sales by shop. The incremental load does `total = total + sum of the records read`. With an overlap of 1 hour, the totals rise a little every night. Explain, and give two repairs.
:::
::: solucao
The records of the last hour are read twice and added twice. **Repair 1:** store the sales one by one, written by key, and redo the total of the shops touched. **Repair 2:** store the total by shop **and day**, and replace the days reread instead of adding. The second takes less space, and only works if the overlap covers whole days and if a sale does not move from one day to another.
Removing the overlap also stops the total from growing, and swaps a visible defect for an invisible one.
:::

::: exercicio Two marks, one report
Orders load at 6:00 and customers at 6:30. The final table runs at 7:00 and uses as its mark the latest time of change **of the orders**. At 6:10, a new customer placed a first order. Describe what appears in today's report and in tomorrow's, for a join that discards whatever finds no match.
:::
::: solucao
Today: the 6:10 order was not loaded, because the orders load had already gone by. The customer was, at 6:30. Nothing looks wrong. Tomorrow, the order arrives and finds the customer. So far, so good.

The bad case is the reverse: customers at 6:00 and orders at 6:30. Today the order arrives without a customer, and the join discards it. Tomorrow the customer arrives, but the order is not new, and the orders' mark has already gone past it. It never comes in. Repairs: load first whatever is pointed at and then whatever points, keep the order with an "unknown" customer, or look at both marks. The order of reading in general is in [aula:reconciliar].
:::

::: exercicio Qualifying level: a proof with a hole
Somebody proposes swapping the overlap for a counter: a trigger gives each row written the next value of a sequence, `seq`, and the load reads `seq > largest seq already read`. "A sequence number does not tie and does not depend on a clock."
1. Show, with two transactions, that records are still lost.
2. The sequence has gaps, because transactions that are undone do not give numbers back. How do you tell a permanent gap from a record that is going to appear?
3. Prove that reading only up to the smallest number that may still appear removes the loss.
4. Compare the cost of this with an overlap in time.
:::
::: solucao
**1.** Transaction $P$ takes 101 and stays open. $Q$ takes 102 and commits. The load sees 102 and stores the mark 102. $P$ commits. 101 is below the mark and will never be read.

**2.** By looking only at the table, you cannot: the gap at 101 is the same in both cases. You have to ask the database which transactions are open. Without that, all that is left is to wait a while and bet, which is the overlap again.

**3.** Let $M$ be the smallest number reserved by a transaction still open, or the next one to be given, if none is open. The load reads $\text{seq} < M$. Every row with a number below $M$ belongs to a transaction that has already finished, so it is visible or was undone. New numbers are greater than or equal to $M$. So nothing below $M$ appears later, and the mark $M$ leaves nobody behind. It is the theorem of the horizon, with the sequence in place of the transaction number.

**4.** The overlap costs rereading every day and fails when lateness goes beyond it. The horizon rereads nothing and never fails through lateness, and it costs waiting: a 3-hour transaction holds every record for 3 hours. It also requires the source to tell which numbers are reserved, which the sequence alone does not do. That is why people use the transaction number, which the database already keeps track of.

**Marking, 0 to 10.** Builds the interleaving in item 1 (2). Sees that the gap cannot be decided from the table (2). Defines $M$ with the case in which nothing is open (1) and proves both halves: what has already finished and what is still to come (3). Compares the two costs and notes the waiting (2).
:::

## A research plan that fits in a month
**Question.** What share of the differences between a source and its incremental copy comes from lateness, from deletion and from changes that did not write the time?

**Method.** Choose three tables. Compare the copy with the whole source, with the source at rest or with the time noted on both sides. Classify each different row: missing with an old time (lateness), left over (deletion), present with a different value and the same time (silent change). Repeat for four weeks.

**Data and permission.** Only keys, times and a digest of the fields. Agree the timing with whoever looks after the source.

**Threats to validity.** Three tables do not represent a system. The comparison takes time, and rows change during it: reread the different ones at the end. The first comparison finds defects accumulated over months; count it separately.

**What would change the conclusion.** If almost nothing comes from the third cause, your source's column is more reliable than this lesson suggests, and the weekly comparison can become monthly.

# lembrar
## What is proof, what is measurement and what is choice
- **Proved, within the model.** The chance of losing a record is $(L - h)/I$, limited to between 0 and 1. Whoever loads more often with the same overlap loses more. Below the horizon of transactions, nothing new appears. Redoing the groups touched is equivalent to redoing everything.
- **Observed by us, on PostgreSQL 18.7.** The mark by time lost an order that the mark by transaction brought in, with a wait.
- **Reported by others.** In 17 interviews, seven people had no record of who consumes what they publish.
- **Choice.** The size of the overlap, how often to compare everything, and who gives notice before a mass command.

**How far we read.** Of the 10 works in this lesson, two were read only in the abstract: the one by Zhuge and colleagues and the one by Cleidson de Souza and David Redmiles. Three are product documentation, which changes; they were read on 30 December 2026.

::: debate Incremental by default or full by default?
**Incremental**, says most of the literature. Jörg and Deßloch call a full reload clearly inefficient when little changes. The same authors acknowledge the price in more complex programs [@jorg2009, p. 327 and 328].

**Full**, argues whoever has hunted in December for a defect from May. The full load forgets the previous day's errors. The incremental one keeps them.

Both answers depend on size and on place. A table of 50 thousand rows is copied in seconds: copy it all. One of a billion, which changes in 3% of recent days, calls for incremental. And, in between, the combination the scene showed is worth having: **incremental every day, full from time to time**, with the date of the last full one in plain sight.
:::

## Open problems
::: aberto Choosing automatically between redoing and updating
Recent theory knows how to derive the incremental version of rich queries, with joins, sums and recursion [@budiu2023, p. 1 and 2 of the 2022 version]. What is still missing is knowing, for each night, which of the two is cheaper. **Question:** does the number of files touched the day before predict today's cost? **Data:** the history of loads, with rows read and files written. **Threat:** the end of the month does not look like the day before.
:::
::: aberto Finding the change that did not write the time
A full comparison finds them all and is expensive. **Question:** how much is found by comparing a randomly drawn part each night, with more weight on the groups in which there have already been differences? **Method:** plant changes with no time in a copy and measure in how many nights each rule finds them. **Threat:** mass commands change thousands of neighbouring rows at once, which makes any draw optimistic. **Would change the conclusion:** if commands are nearly always mass ones, a small sample will do.
:::
::: limite What we did not find
In this search we did not find a measurement, across several companies, of how often the change column fails to be updated. The scene is invented, and only the comparison will tell the size of the problem in your house.
:::

## For Monday
Choose an incremental load of yours and answer three questions. What is the greatest lateness ever measured **at the source**, and how long is the overlap? When was the last full comparison? Does whoever looks after the source know that you read that column? If the third answer is no, write to them today. It is the cheapest of the three.

The next step is to swap the column for the database's own log, in [aula:cdc], which also tells you what was deleted.
