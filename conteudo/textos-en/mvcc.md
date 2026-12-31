# ideia
## A photograph is a rule for reading, not a copy
The first pass spoke of taking a photo of the database. No database copies everything when you start to read. What it does is give each value a date of birth and a date of death, and keep one number in your transaction: the instant of the photo.

::: definicao Version and snapshot
A **version** is a row's value together with an interval $[n, m)$: it is born at instant $n$, when the transaction that wrote it commits, and it dies at instant $m$, when another version takes its place or the row is deleted. The current version has $m = \infty$.

The **snapshot** at instant $s$ is a rule: see the version if $n \le s < m$.
:::

```svg alt="Three bands of life, 10, 9 and 8, placed end to end; a vertical pink line stands for the photo and crosses a single band" legenda="Each band is a version, from birth to death. The pink line is the photo. Wherever it stops, it cuts one band only, and that is the value read."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><rect x="60" y="58" width="110" height="26" rx="6" fill="#fb8b8b"/><text x="115.0" y="77" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">10</text><rect x="170" y="96" width="74" height="26" rx="6" fill="#facc15"/><text x="207.0" y="115" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">9</text><rect x="244" y="134" width="130" height="26" rx="6" fill="#34d399"/><text x="309.0" y="153" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">8</text><text x="12" y="30" fill="#a9b7c6" font-size="15" text-anchor="start">the row's value over time</text><text x="388" y="232" fill="#a9b7c6" font-size="15" text-anchor="end">instant of commit</text><path d="M60 184H380" stroke="#a9b7c6" stroke-width="2"/><path d="M60 178v12" stroke="#a9b7c6" stroke-width="2"/><text x="60" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">1</text><path d="M170 178v12" stroke="#a9b7c6" stroke-width="2"/><text x="170" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">4</text><path d="M244 178v12" stroke="#a9b7c6" stroke-width="2"/><text x="244" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">6</text><g><path d="M0 44V184" stroke="#f472b6" stroke-width="3" stroke-dasharray="6 4"/><circle cx="0" cy="184" r="7" fill="#f472b6"/><animateMotion dur="7s" repeatCount="indefinite" path="M84 0H350" keyPoints="0;0;0.47;0.47;1;1" keyTimes="0;0.25;0.35;0.6;0.7;1" calcMode="linear"/></g></svg>
```

```python rodar
# (value, instant of birth, instant of death)
row = [(10, 1, 4), (9, 4, 6), (8, 6, None)]


def visible(versions, photo):
    return [
        value for value, born, dies in versions if born <= photo and (dies is None or photo < dies)
    ]


for photo in (0, 1, 3, 4, 5, 6, 99):
    print(f"photo at instant {photo:>2}: {visible(row, photo)}")
```

The photo at instant 4 already sees the 9, because the death of the 10 and the birth of the 9 are the same instant. There is no moment without a value and no moment with two.

::: teorema The photo shows a state that existed
Suppose commits happen one at a time, at instants $1, 2, 3, \dots$, and each one closes the previous version and opens the new one at its own instant. Then the snapshot at $s$ returns, for each row, exactly what the database held right after commit $s$.
:::
::: demonstracao
By induction on $s$. At $s = 0$ no version has been born, and the database is empty. Suppose it holds for $s - 1$, and look at a row at commit $s$.

If commit $s$ didn't touch it, none of the row's intervals starts or ends at $s$. The condition $n \le s < m$ gives the same result as $n \le s - 1 < m$, and the value is the one from before.

If it did, the version that held at $s - 1$ gets $m = s$ and no longer satisfies $s < m$. The new one has $n = s$ and does. Older ones died earlier. Only the new one is left, which is what the database holds. If the row was deleted, none is left.
:::

The theorem keeps the promise of the analogy: the whole report uses numbers from **one single instant**, even if it takes an hour. It also shows the price, which fills the rest of the lesson. The rule only works if the version that held at $s$ is still being kept.

## A transaction's number isn't the time it finished
The definition above orders by commit. Many databases hand out the transaction number when it **starts** to write, and the order of finishing is different. Transaction 14 may finish after 19. If the photo kept only "I see everything below 20", it would see a change that may still be undone.

PostgreSQL solves this by also keeping the list of those still running. The documentation gives the example `10:20:10,14,15`: the lowest transaction still open is 10, the next one to be created is 20, and those open are 10, 14 and 15 [@pginfo, table 9.86].

```python rodar
next_number = 20
running = {10, 14, 15}


def by_number(x):
    return x < next_number


def by_photo(x):
    return x < next_number and x not in running


print("transaction  by number  by photo")
for x in (9, 10, 12, 14, 19, 20):
    a = "seen" if by_number(x) else "hidden"
    b = "seen" if by_photo(x) else "hidden"
    print(f"{x:>11}  {a:<9}  {b}")
```

The three rows where the columns disagree are the ones that stop you reading unfinished work. Notice the size of the photo: a few numbers and a list of open transactions. It doesn't depend on the size of the database. Taking the photo costs little; **holding on to it** is what costs.

## An idea from the 1970s with half the bill already paid
The first mention is in a thesis from the end of the 1970s, and the first implementation began in 1981, in InterBase. Oracle has had versions since 1984, and Postgres since 1985 [@wu2017, p. 781]. The technique looks expensive, but part of the bill was already paid: to undo a transaction that failed, the database has to keep the values from before. Those values are the old versions. Böttcher and colleagues still use that argument to store the versions in the undo record itself [@bottcher2019, p. 131].

The early designs gave the photograph only to those who **queried**. Writers used locks. In 1995, Berenson and colleagues extended the photo to writers too, with the rule that the second concurrent write to the same row is refused, and gave the whole thing a name: *snapshot isolation* [@berenson1995, section 4.2].

## Three words that get mixed up in meetings
| Word | What it is | Question it answers |
|---|---|---|
| **MVCC** | a mechanism: writing creates a new version, and the old one stays | where are the old values? |
| **Snapshot isolation** | a promise about what is read and which writes are refused | what does my transaction see? |
| **Serializable** | a stronger promise: the result is that of some queue, one transaction at a time | can I trust the business rule? |

Having the mechanism doesn't give you the promise. Picture three transactions that run **one after another**. The first creates rows $x$ and $y$. The second changes both. The third reads the old version of $x$ and the new one of $y$. Nothing ran in parallel, and still no queue over an ordinary database would give that reading: either the third comes after the second and sees both new ones, or it comes before and sees both old ones.

With several versions, someone has to choose **which** to read, and a bad choice spoils even a run with no concurrency. That is why Bernstein and Goodman needed a theory of its own for the correctness of multi-version databases [@bernstein1983]. The right comparison is with an imaginary database that has a single copy.

What the photo lets through when two transactions write to different rows, and how the serializable level catches it, is proved in [aula:corrida]. Here we follow another thread: who pays for the versions.

# imagine
## The photo weighs nothing in your pocket; it is the board that can't be wiped
The analogy gets the main thing right: the photo belongs to one instant, stays consistent and doesn't keep reception waiting. It misleads on three points.

**You don't take the picture away.** You take a slip of paper that says "9 am". Reception is the one that keeps what was true at 9 am. Every crossed-out number must stay legible until you hand the slip back, and the person working at the board is the one who runs out of room.

**One slip holds every board in the building.** The database doesn't know which boards you may still consult. To be safe, it keeps the crossings-out on all of them, including the rooms you never entered. The next part measures this.

**The oldest slip rules.** Ten people with recent photos are no trouble. One person who went to lunch with the 9 am slip in a pocket holds up the cleaning for everybody.

# preveja
## Four predictions that fail in a real database
For this part we ran PostgreSQL 18.7 on a desktop machine, with automatic clean-up switched off so that the result is always the same. Table `t` has 10,000 rows in 124 pages. One session changes every row twenty times and calls `VACUUM`, the clean-up, after each round. Another session does one of these four things **beforehand** and then sits still. Bet on the numbers before you read the next table.

1. It does nothing.
2. It opens a transaction in `REPEATABLE READ`, reads **another** table, with a single row, and stops.
3. It opens a transaction in `READ COMMITTED`, reads the other table and stops.
4. It opens a transaction in `READ COMMITTED`, **writes** one row in the other table and stops.

This is the script. It doesn't run on the page, because it needs two sessions and a server:

```sql
-- session A, in case 2
begin isolation level repeatable read;
select * from u;

-- session B, twenty times
update t set v = v + 1;
vacuum t;

-- session B, at the end
vacuum verbose t;
explain (analyze, buffers) select sum(v) from t;
```

| What the idle session did | Dead versions the clean-up couldn't remove | Pages a sum visits |
|---|---|---|
| 1. nothing | 0 | 247 |
| 2. transaction photo, another table | 200,000 | 2,593 |
| 3. only read, `READ COMMITTED` | 0 | 247 |
| 4. wrote one row in another table | 200,000 | 2,593 |

**"I only read another table."** Case 2 never touched `t`, and the sum over `t` went on to visit ten times more pages. The database doesn't guess what the transaction may still read.

**"An idle transaction always gets in the way."** Case 3 held nothing. In `READ COMMITTED`, each statement takes its own photo [@pgiso] and, once the statement ends, no photo is held. Anyone hunting for culprits with only the list of open transactions accuses innocent people.

**"Only a long read holds things up."** Case 4 has no photo at all. It holds because it is **still running**: every new photo has to note it on the list, and whatever died after it may still be seen by someone.

**"I closed the transaction, so the table is back to normal."** We closed the session in case 2 and cleaned up again. The 200,000 versions went, and the sum kept visiting 2,593 pages. The manual explains: the ordinary clean-up marks the space as reusable and, almost always, doesn't give it back to the system [@pgvacuum, section 24.1.2]. The bloat outlives its cause.

::: limite What this experiment doesn't say
It is a small table, one machine and twenty changes to every row, which exaggerates the effect on purpose. The factor of ten holds for this script. What carries over is the direction and the reason.
:::

## The photo isn't taken at BEGIN
Another bet that fails: opening the transaction, waiting, and thinking the photo dates from the opening. On the same server, we opened `REPEATABLE READ`, the other session changed 10 to 9, and only then did we read. We got 9. The manual says the photo is the one from the first statement that isn't transaction control [@pgiso]. The lesson's example, with SQLite, does the same. If the report has to hold "as of 9 am", it is the first read that must happen at 9 am.

# rodar
## How many versions are held, and how many had to be
The exercise in the first pass showed that one idle read stops the clean-up. What is missing is the sum. Call the instant of the oldest photo still open the **mark**. The most common clean-up uses nothing else: it removes what died up to the mark and keeps the rest.

::: teorema Versions held by one photo
A table has $N$ rows and receives $\lambda$ changes per second, each to a row drawn evenly at random. A photo stays open for $T$ seconds, and it is the only one. Then:
1. clean-up by the mark keeps $\lambda T$ dead versions;
2. the photo needs, on average, $N\left(1 - (1 - 1/N)^{\lambda T}\right) \approx N\left(1 - e^{-\lambda T/N}\right)$ of them, and never more than $N$.
:::
::: demonstracao
Each change kills exactly one version, the one that was current. Every version that dies after the photo has a death later than the mark, so it is kept. That makes $\lambda T$.

The photo reads one version per row. If the row hasn't changed, that version is the current one and isn't dead. If it has changed at least once, it is the first one to die after the photo. So the number of dead versions needed is the number of rows changed at least once. A row escapes all $\lambda T$ changes with probability $(1 - 1/N)^{\lambda T}$. Add up over the $N$ rows and use $1 - 1/N \approx e^{-1/N}$.
:::

The second sum has the same form as the one [aula:indice] uses for pages touched. The program draws the changes on a table of 10,000 rows, at 20 per second.

```python rodar
import math
import random


def simulate(rows, per_second, minutes):
    rng = random.Random(5)
    touched, held, table = set(), 0, []
    for minute in range(1, max(minutes) + 1):
        for _ in range(per_second * 60):
            held += 1
            touched.add(rng.randrange(rows))
        if minute in minutes:
            times = per_second * 60 * minute
            formula = rows * (1 - math.exp(-times / rows))
            table.append((minute, held, len(touched), formula))
    return table


print("minutes    held  needed  formula")
for m, held, needed, formula in simulate(10_000, 20, {1, 5, 10, 20, 40}):
    print(f"{m:>7}{held:>8}{needed:>8}{formula:>9.0f}")
```

```svg alt="A red straight line climbs to 48 thousand versions in 40 minutes; a green curve approaches 10 thousand and stops" legenda="They start together. The straight line grows for as long as the photo is open. The curve stops at the number of rows in the table, 10 thousand."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><path d="M52 20V196H380" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M52 196L372 36" stroke="#fb8b8b" stroke-width="4"/><polyline points="52,196.0 60,192.2 68,188.9 76,185.9 84,183.3 92,181.0 100,178.9 108,177.1 116,175.4 124,174.0 132,172.7 140,171.6 148,170.6 156,169.7 164,168.9 172,168.2 180,167.6 188,167.0 196,166.5 204,166.1 212,165.7 220,165.3 228,165.0 236,164.8 244,164.5 252,164.3 260,164.1 268,164.0 276,163.8 284,163.7 292,163.6 300,163.5 308,163.4 316,163.3 324,163.2 332,163.2 340,163.1 348,163.1 356,163.0 364,163.0 372,162.9" fill="none" stroke="#34d399" stroke-width="4"/><text x="196" y="68" fill="#fb8b8b" font-size="15" text-anchor="end">held by the mark</text><text x="372" y="150" fill="#34d399" font-size="15" text-anchor="end">really needed</text><text x="372" y="218" fill="#a9b7c6" font-size="15" text-anchor="end">40 minutes</text><text x="56" y="218" fill="#a9b7c6" font-size="15" text-anchor="start">0</text><text x="366" y="30" fill="#fb8b8b" font-size="15" text-anchor="end">48,000</text><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="5s" repeatCount="indefinite" path="M52 196L372 36"/></circle><circle class="pulso" r="6" fill="#34d399"><animateMotion dur="5s" repeatCount="indefinite" path="M52,196.0L60,192.2L68,188.9L76,185.9L84,183.3L92,181.0L100,178.9L108,177.1L116,175.4L124,174.0L132,172.7L140,171.6L148,170.6L156,169.7L164,168.9L172,168.2L180,167.6L188,167.0L196,166.5L204,166.1L212,165.7L220,165.3L228,165.0L236,164.8L244,164.5L252,164.3L260,164.1L268,164.0L276,163.8L284,163.7L292,163.6L300,163.5L308,163.4L316,163.3L324,163.2L332,163.2L340,163.1L348,163.1L356,163.0L364,163.0L372,162.9"/></circle></svg>
```

After 40 minutes, four in every five versions held are of use to nobody. In the PostgreSQL experiment the ratio was worse: 200,000 held for 10,000 needed. Small tables that change a lot, such as a balance, a queue or a counter, are where the difference hurts most.

## A long read makes itself longer
There is a second effect. Whoever has an old photo must walk along the chain of versions to find their own, and the chain grows while they walk. Böttcher and colleagues call this a vicious cycle and measured it in an in-memory database with a mixed workload: within minutes, with a single process writing and a single one querying, both throughputs fell to almost zero [@bottcher2019, p. 129-130].

::: teorema Duration of a read that walks the chain
On its own, the read would take $W$ seconds. Each extra version on the way costs the same as reading a row, times $\kappa$. Nobody removes versions from the middle of the chain. Then it lasts
$$ T = \frac{e^{\beta W} - 1}{\beta}, \qquad \beta = \frac{\kappa \lambda}{N} $$
:::
::: demonstracao
After $t$ seconds, each row has gained $\lambda t / N$ versions on average, and reading it costs $1 + \beta t$ times the usual. Let $w$ be the work already done, measured in seconds of reading on its own. Then $dt = (1 + \beta t)\, dw$. Separating the variables, $\int_0^T \frac{dt}{1 + \beta t} = \int_0^W dw$, or $\frac{1}{\beta}\ln(1 + \beta T) = W$. Solve for $T$.
:::

With 200 changes per second, 10,000 rows and $\kappa = 1$:

```python rodar
import math


def duration(work, beta):
    return (math.exp(beta * work) - 1) / beta


beta = 200 / 10_000
print("work on its own   with the chain growing   times")
for work in (30, 60, 120, 240):
    total = duration(work, beta)
    print(f"{work:>13} s{total:>22.0f} s{total / work:>10.1f}")
```

Eight times more work became almost 150 times more time. The model and the proof belong to this lesson, and two simplifications carry weight: changes spread evenly, and the chain starts at the newest version. Its value is qualitative. Time grows as an exponential of the size of the read, and so **dividing a long read pays more than speeding it up a little**. Only, dividing has a price that the next part collects.

## What you get in return
After so much counting of costs, it is worth recalling why almost every new database chooses versions. Larson and colleagues compared three in-memory engines with 24 transactions at once. A single long read brought the writes of the single-version engine with locks down by 75%, and those of the multi-version engines by 5%. With half the transactions being long reads, the multi-version ones wrote 80 times more [@larson2011, section 5.2.2]. With no long read, the single-version engine was the fastest. Versions always cost a little, to avoid a disaster sometimes.

# linhas
## A PostgreSQL page, with all three versions in sight
In the SQLite example, new versions go to the `WAL` file, and the photo is a position in it. In PostgreSQL they stay in the table itself, with birth and death written in the header of each. On our server, the row was born with 10 slots, a reader opened its photo, and another session wrote 9 and then 8. The `pageinspect` extension shows the raw page:

| Place | `t_xmin`, who created it | `t_xmax`, who killed it | `t_ctid`, where the next one is | Value |
|---|---|---|---|---|
| 1 | 754 | 755 | place 2 | 10 |
| 2 | 755 | 756 | place 3 | 9 |
| 3 | 756 | 0 | itself | 8 |

An `UPDATE` altered nothing in place: it wrote the new value further along and stamped the death on the old one. The reader, whose photo says the next transaction would be 755, reads place 1. A new session reads place 3. Place 2 is of use to **nobody**: no open photo falls between 755 and 756. Even so, the clean-up in the earlier experiment kept 190,000 versions like it.

## Where to put the old version is the choice that sets databases apart
Wu and colleagues organise multi-version databases by four choices: the concurrency protocol, where to keep the versions, how to clean up and how indexes point to them [@wu2017, p. 781]. The second is the one you meet most in daily work.

| Where the old one lives | Examples in the study | Who gains | Who pays |
|---|---|---|---|
| in the table itself, as a whole row | Postgres, Hekaton, MemSQL | the scan, which finds everything together | the writer, who copies every column, and the table, which bloats |
| in a separate area, with only what changed | Oracle, MySQL, HyPer | whoever reads the current value, and the table, which stays lean | whoever has an old photo and rebuilds the row column by column |
| in a second table, as a whole row | SAP HANA | the indexes, which don't change | the copy into the other table |

```svg alt="On the left, three versions on the same table page; on the right, the table has only the current one and the old ones sit in another area" legenda="Red is an old version. On the left it takes room in the table and weighs on every scan. On the right it is out of the way, and whoever has an old photo pays for the walk."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><text x="100" y="26" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">versions in the table</text><text x="300" y="26" fill="#c084fc" font-size="16" text-anchor="middle" font-weight="700">versions elsewhere</text><rect x="16" y="40" width="168" height="128" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="30" y="52" width="140" height="28" rx="5" fill="#fb8b8b"/><text x="100" y="71" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">10</text><rect x="30" y="90" width="140" height="28" rx="5" fill="#fb8b8b"/><text x="100" y="109" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">9</text><rect x="30" y="128" width="140" height="28" rx="5" fill="#34d399"/><text x="100" y="147" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">8</text><rect x="216" y="40" width="168" height="50" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="230" y="51" width="140" height="28" rx="5" fill="#34d399"/><text x="300" y="70" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">8</text><rect x="216" y="112" width="168" height="56" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="228" y="126" width="68" height="28" rx="5" fill="#fb8b8b"/><text x="262" y="145" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">9</text><rect x="304" y="126" width="68" height="28" rx="5" fill="#fb8b8b"/><text x="338" y="145" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">10</text><text x="100" y="192" fill="#a9b7c6" font-size="15" text-anchor="middle">every read passes them</text><text x="300" y="192" fill="#a9b7c6" font-size="15" text-anchor="middle">only old photos go there</text><text x="300" y="106" fill="#a9b7c6" font-size="15" text-anchor="middle">area for old ones</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3.6s" repeatCount="indefinite" path="M176 66V142"/></circle><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3.6s" repeatCount="indefinite" path="M376 64V140H234"/></circle></svg>
```

In their test, all the designs were put **inside the same prototype**, in memory. With 40 cores on TPC-C, the Postgres and Hekaton configurations had the worst throughput, because of versions kept in the table from oldest to newest. The Oracle and MySQL one was among the best. For scans the order turned round: the separate area had the worst delay, and the other two were 25% to 47% below it [@wu2017, p. 790-791].

::: debate Is PostgreSQL's design a mistake?
**Yes**, wrote researchers at Carnegie Mellon in 2023, linked to a company that sold automatic database tuning: nobody should start a database today with whole versions in the table. They list four problems: copying columns that didn't change, bloat, index maintenance and a clean-up that is hard to tune. In the same text, they say it is still their favourite database [@pavlo2023].

**It depends on what you read**, answers the experiment from the same group: the choice that loses on throughput wins on scanning. And PostgreSQL has defences that the prototype simplifies away. If the change touches no indexed column and fits on the same page, it creates no index entry and clears the leftovers during ordinary reads. The name is HOT [@pghot]. Among that company's customers, about 46% of changes benefited from it [@pavlo2023].

You don't choose a database on this item alone. It tells you **what to watch** in the one you already have: a bloated table on one side, a full version area on the other. Kim and colleagues found that both MySQL and PostgreSQL were still vulnerable to long transactions in 2020 [@kim2020].
:::

## Which version can go without anyone noticing
A clean-up is correct if no read, now or in the future, changes because of it. That can be proved.

::: teorema Safe clean-up and exact clean-up
Let $A$ be the set of instants of the open photos, and $a = \min A$. Every future photo will have an instant no earlier than the last commit.
1. Removing every version with death $m \le a$ changes no read.
2. Removing every dead version whose interval $[n, m)$ contains no element of $A$ changes no read either. After that, each row keeps at most $|A|$ dead versions.
3. If the database doesn't know which rows each transaction may still read, no correct clean-up removes more than the second one.
:::
::: demonstracao
**(1)** An open photo $s$ has $s \ge a \ge m$, and so does a future one, since the version died at a commit that has already happened. The rule requires $s < m$. Nobody sees it.

**(2)** No open photo is in the interval, by assumption. A future photo has $s \ge m$, because $m$ has already happened. Nobody sees it. As for the count, the intervals of one row don't overlap, so each element of $A$ is in at most one of them.

**(3)** Take a dead version whose interval contains $s \in A$. The transaction that owns $s$ may read that row in its next statement, and the right value is the one in that version. Without it, the answer would be wrong. Whoever removes it must know that the read won't come.
:::

```svg alt="Seven versions in a chain; the photo needs the second; the mark keeps six old versions and the exact clean-up keeps one" legenda="Yellow is what the photo still reads; red is what nobody will read again. The mark looks only at age, so it keeps the five in the middle."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="12" y="28" fill="#a9b7c6" font-size="15" text-anchor="start">versions of one row, oldest to current</text><rect x="14" y="44" width="42" height="34" rx="6" fill="#64748b"/><text x="35" y="67" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">v1</text><path d="M56 61h13" stroke="#a9b7c6" stroke-width="2"/><rect x="69" y="44" width="42" height="34" rx="6" fill="#facc15"/><text x="90" y="67" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">v2</text><path d="M111 61h13" stroke="#a9b7c6" stroke-width="2"/><rect x="124" y="44" width="42" height="34" rx="6" fill="#64748b"/><text x="145" y="67" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">v3</text><path d="M166 61h13" stroke="#a9b7c6" stroke-width="2"/><rect x="179" y="44" width="42" height="34" rx="6" fill="#64748b"/><text x="200" y="67" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">v4</text><path d="M221 61h13" stroke="#a9b7c6" stroke-width="2"/><rect x="234" y="44" width="42" height="34" rx="6" fill="#64748b"/><text x="255" y="67" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">v5</text><path d="M276 61h13" stroke="#a9b7c6" stroke-width="2"/><rect x="289" y="44" width="42" height="34" rx="6" fill="#64748b"/><text x="310" y="67" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">v6</text><path d="M331 61h13" stroke="#a9b7c6" stroke-width="2"/><rect x="344" y="44" width="42" height="34" rx="6" fill="#34d399"/><text x="365" y="67" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">v7</text><text x="12" y="112" fill="#facc15" font-size="15" text-anchor="start">the photo reads this</text><text x="388" y="112" fill="#34d399" font-size="15" text-anchor="end">current</text><text x="12" y="146" fill="#e6edf3" font-size="15" text-anchor="start">By the mark: keeps all that came after</text><rect x="14" y="156" width="24" height="18" rx="4" fill="#facc15"/><rect x="44" y="156" width="24" height="18" rx="4" fill="#fb8b8b"/><rect x="74" y="156" width="24" height="18" rx="4" fill="#fb8b8b"/><rect x="104" y="156" width="24" height="18" rx="4" fill="#fb8b8b"/><rect x="134" y="156" width="24" height="18" rx="4" fill="#fb8b8b"/><rect x="164" y="156" width="24" height="18" rx="4" fill="#fb8b8b"/><text x="200" y="171" fill="#a9b7c6" font-size="15" text-anchor="start">5 useless</text><text x="12" y="204" fill="#e6edf3" font-size="15" text-anchor="start">Exact: keeps only the one it reads</text><rect x="14" y="214" width="24" height="18" rx="4" fill="#facc15"/><text x="48" y="229" fill="#a9b7c6" font-size="15" text-anchor="start">plus the current one</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M365 38H90"/></circle></svg>
```

The program draws 300 rows with 31 versions each and three photos per row. It applies both clean-ups and compares each read with the original, including two future photos.

```python rodar
import random


def read(versions, photo):
    return [v for v, born, dies in versions if born <= photo < dies]


def by_mark(versions, photos):
    oldest = min(photos)
    return [x for x in versions if x[2] > oldest]


def exact(versions, photos):
    return [x for x in versions if x[2] == INF or any(x[1] <= photo < x[2] for photo in photos)]


INF = float("inf")


def experiment():
    rng = random.Random(11)
    left = {"mark": 0, "exact": 0}
    total = changed = 0
    for _ in range(300):
        cuts = sorted(rng.sample(range(1, 200), 30))
        versions = [(n, a, b) for n, (a, b) in enumerate(zip([0] + cuts, cuts + [INF]))]
        photos = rng.sample(range(200), 3)
        total += len(versions)
        for name, rule in (("mark", by_mark), ("exact", exact)):
            kept = rule(versions, photos)
            left[name] += len(kept)
            for photo in photos + [200, 500]:
                changed += read(versions, photo) != read(kept, photo)
    return left, total, changed


left, total, changed = experiment()
print("reads that changed:", changed)
print("versions before the clean-up:", total)
print("after, by the mark:", left["mark"])
print("after, exact:", left["exact"])
```

No read changed, and the exact one kept a sixth of what the mark kept. The theorem's ceiling, three dead plus the current one, would give 1,200.

If the exact one is so much better, why isn't it the rule? Because it has to compare each version with every open photo, while the mark compares two numbers. SAP HANA combines the two paths [@lee2016]. In Brazil, Oliveira took the photograph somewhere else: keeping the local memories of several servers of a distributed store consistent, without locking those who only read [@oliveira2017]. Steam, by Böttcher and colleagues, does the exact clean-up at the moment the chain would grow, with the chain already locked for writing, and so limits its length to the number of active transactions [@bottcher2019, p. 130, 134]. In theory, Ben-David and colleagues achieved constant cost per version, on average, while keeping at most a constant multiple of the versions needed, plus a term that depends on the number of processes [@bendavid2021, p. 2-3].

Item 3 holds a design idea. **Telling the database what you won't read is worth space.** HANA uses this when it knows a transaction's tables beforehand [@bottcher2019, p. 131].

## The counter goes full circle, and the past becomes the future
In PostgreSQL, the transaction number stored in each version has 32 bits. That is a little over 4 billion numbers, and after the last comes the first. The comparison "was born before" is made on a circle: for each number, half the others are in the past and half in the future [@pgvacuum, section 24.1.5].

```python rodar
LAP = 2**32


def came_before(a, b):
    return 0 < (b - a) % LAP < 2**31


born = 4_294_967_000
for passed in (1, 500, 2_147_483_647, 2_147_483_648):
    now = (born + passed) % LAP
    print(
        f"{passed:>13} transactions later, number {now:>10}:",
        "in the past" if came_before(born, now) else "IN THE FUTURE",
    )
for per_second in (100, 1000, 5000):
    days = 2**31 / per_second / 86_400
    print(f"{per_second} per second: {days:.1f} days")
```

```svg alt="A circle holding every transaction number; for the half after its birth the row counts as past, and in the other half as future" legenda="The white dot is the counter, going clockwise. For the first half of the lap, the row is in the past and shows up. Past the halfway point, the same number looks as if it were ahead."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><circle cx="130" cy="120" r="82" fill="none" stroke="#64748b" stroke-width="10"/><path d="M130 38A82 82 0 0 0 130 202" fill="none" stroke="#fb8b8b" stroke-width="12"/><path d="M130 38A82 82 0 0 1 130 202" fill="none" stroke="#34d399" stroke-width="12"/><circle cx="130" cy="38" r="10" fill="#facc15"/><text x="130" y="20" fill="#facc15" font-size="15" text-anchor="middle">the row was born here</text><text x="130" y="116" fill="#e6edf3" font-size="22" text-anchor="middle" font-weight="700">2³²</text><text x="130" y="138" fill="#a9b7c6" font-size="15" text-anchor="middle">numbers</text><rect x="240" y="58" width="14" height="14" rx="3" fill="#34d399"/><text x="262" y="71" fill="#34d399" font-size="15" text-anchor="start">the row is past</text><text x="240" y="92" fill="#a9b7c6" font-size="15" text-anchor="start">for 2 billion numbers</text><rect x="240" y="124" width="14" height="14" rx="3" fill="#fb8b8b"/><text x="262" y="137" fill="#fb8b8b" font-size="15" text-anchor="start">the row is future</text><text x="240" y="158" fill="#a9b7c6" font-size="15" text-anchor="start">and leaves the reads</text><circle class="pulso" r="7" fill="#e6edf3"><animateMotion dur="8s" repeatCount="indefinite" path="M130 38A82 82 0 0 1 130 202A82 82 0 0 1 130 38"/></circle></svg>
```

The change from "in the past" to "in the future" happens in a single transaction. A row nobody touched vanishes from the reads, although it is still on disk. To prevent this, the clean-up **freezes** old versions: it puts a mark on them that means "past, always". That is why every table must be cleaned at least once every 2 billion transactions, even one that never changes.

And that is why a forgotten transaction is dangerous in another way. What it holds isn't only space: it is the freezing. The manual for version 19 says the database warns when 100 million transactions are left and, with 3 million left, refuses every transaction that needs a new number. Reads carry on. The list of steps begins with ending prepared transactions, long transactions and abandoned replicas, **before** cleaning up [@pgvacuum, section 24.1.5]. Cleaning up while the mark is stuck achieves nothing.

## One message, two causes
The lesson warned that `database is locked` may mean "the photo is out of date". The error's technical name tells the cases apart, and each has a different fix.

```python rodar
import sqlite3


def connect(wait):
    return sqlite3.connect("clinic.db", isolation_level=None, timeout=wait)


writer, reader = connect(0), connect(0)
writer.execute("PRAGMA journal_mode = WAL")
writer.execute("CREATE TABLE slots (free INTEGER)")
writer.execute("INSERT INTO slots VALUES (10)")


def attempt(case):
    try:
        reader.execute("UPDATE slots SET free = 9")
    except sqlite3.OperationalError as error:
        print(f"{case}: {error} | {error.sqlite_errorname}")


writer.execute("BEGIN IMMEDIATE")
attempt("someone is writing")
writer.execute("COMMIT")
reader.execute("BEGIN")
reader.execute("SELECT free FROM slots").fetchone()
writer.execute("UPDATE slots SET free = 8")
attempt("the photo is out of date")
```

In the first case, waiting solves it: the other write will finish. In the second, waiting does no good at all. The photo only gets older, and you must let it go and start again [@sqliteiso]. A program that treats both with "try again in one second" stays stuck on the second for ever.

PostgreSQL has the same split. On our server, with the row changed from 10 to 8 by another session, `REPEATABLE READ` answered `could not serialize access due to concurrent update`. In `READ COMMITTED`, `UPDATE ... SET free = free - 1` was accepted and wrote 7, because it read the current row again. Both answers are correct for different promises. The logic of the second case is in [aula:corrida].

# quebre
## Splitting the read tears the photograph
The most repeated advice against a long read is to divide it. It works, and it has a cost that tends to show up months later, as a difference of pennies in a reconciliation. Each piece takes its own photo, and between one and the next the world moves on.

There are two health centres, with 60 and 40 doses of vaccine. Between counting one and counting the other, 30 doses go from North to South. None was given and none went missing.

```python rodar
import sqlite3


def connect():
    return sqlite3.connect("centres.db", isolation_level=None)


writer, reader = connect(), connect()
writer.execute("PRAGMA journal_mode = WAL")
writer.execute("CREATE TABLE vaccine (centre TEXT, doses INTEGER)")


def count(centre):
    return reader.execute("SELECT doses FROM vaccine WHERE centre = ?", (centre,)).fetchone()[0]


def report(one_photo):
    writer.execute("DELETE FROM vaccine")
    writer.execute("INSERT INTO vaccine VALUES ('North', 60), ('South', 40)")
    if one_photo:
        reader.execute("BEGIN")
    north = count("North")
    writer.execute("BEGIN")
    writer.execute("UPDATE vaccine SET doses = doses - 30 WHERE centre = 'North'")
    writer.execute("UPDATE vaccine SET doses = doses + 30 WHERE centre = 'South'")
    writer.execute("COMMIT")
    south = count("South")
    if one_photo:
        reader.execute("COMMIT")
    return north, south, north + south


print("a single photo:", report(True))
print("in two pieces: ", report(False))
```

```svg alt="Thirty doses go from the North centre to the South between two reads; the report in pieces adds up to 130 and the one from a single photo to 100" legenda="The 30 doses on the move were counted twice. Neither read is wrong; they belong to different instants."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="100" y="26" fill="#6aaeff" font-size="15" text-anchor="middle">North centre</text><text x="300" y="26" fill="#c084fc" font-size="15" text-anchor="middle">South centre</text><rect x="20" y="38" width="160" height="64" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="220" y="38" width="160" height="64" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="100" y="66" fill="#e6edf3" font-size="18" text-anchor="middle" font-weight="700">60 → 30</text><text x="300" y="66" fill="#e6edf3" font-size="18" text-anchor="middle" font-weight="700">40 → 70</text><text x="100" y="90" fill="#facc15" font-size="15" text-anchor="middle">read before: 60</text><text x="300" y="90" fill="#facc15" font-size="15" text-anchor="middle">read after: 70</text><path d="M182 70h34" stroke="#a9b7c6" stroke-width="2"/><path d="M212 64l8 6-8 6z" fill="#a9b7c6"/><g><rect x="-13" y="-10" width="26" height="20" rx="4" fill="#34d399"/><text x="0" y="6" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">30</text><animateMotion dur="4s" repeatCount="indefinite" path="M182 40C192 18 210 18 220 40"/></g><rect x="20" y="122" width="360" height="34" rx="6" fill="#fb8b8b" opacity=".3"/><text x="200" y="145" fill="#e6edf3" font-size="16" text-anchor="middle">two pieces: 60 + 70 = 130</text><rect x="20" y="164" width="360" height="34" rx="6" fill="#34d399" opacity=".3"/><text x="200" y="187" fill="#e6edf3" font-size="16" text-anchor="middle">one photo: 60 + 40 = 100</text></svg>
```

The total of 130 never existed. If the doses had travelled the other way, the report would say 70, and somebody would go looking for the 30 that are missing.

::: teorema When you can divide without tearing
A report adds up parts $f_1 + \dots + f_k$, and part $f_i$ is read from photo $s_i$, with $s_1 \le \dots \le s_k$. If, for every $i$, the rows that $f_i$ reads don't change between $s_i$ and $s_k$, the total is the same as a single photo at $s_k$ would give.
:::
::: demonstracao
If no row read by $f_i$ changes between $s_i$ and $s_k$, each of them has the same visible version in both photos. So $f_i$ gives the same value at $s_i$ and at $s_k$. Add up.
:::

The condition is about the **business**, not the database. A closed month, where any new entry carries today's date, can be read in pieces. A balance, a stock level or a queue can't. Cerone and Gotsman solved the general version of the problem: given the set of programs that run, they check which transactions can be chopped up, in a database with snapshots, without creating new behaviour [@cerone2018, p. 2-3].

| How to shorten | Keeps a single photo? | What it charges |
|---|---|---|
| divide by closed period | yes, if closed really means closed | someone to guarantee the closing |
| divide balances by region | no | totals that don't agree |
| store a ready-made summary and read that | yes, the summary's | work at each load, and the summary's age |
| move the read to another copy | yes, the copy's | what [aula:htap] works out |
| speed up the query with an index or fewer columns | yes | every write, or a change to the report |

## Two outages that began in the counter
**February 2019.** A messaging service stopped writing to one of its PostgreSQL databases at 5.35 am one day and was only back at 10.09 pm the next, more than 40 hours later. The counter had reached its limit, and the database shut itself off so as not to lose data. The highest estimate for the clean-up to finish was 40 days. The way out was to empty two large tables the service could do without; the clean-up ended about an hour later [@mandrill2019].

The account, written by the company itself, has two details no manual gives. In **November**, the team had seen the numbers reach half the limit. It concluded there was no urgency and opened a ticket to improve monitoring, which stayed in the queue. And the first error, in the small hours, was drowned out by exceptions from other systems: the investigation began more than six hours later.

**July 2015.** An error-tracking service was down for most of a working day for the same reason. There too the way out was to discard a huge, little-used table [@sentry2015].

These are two accounts from people who lived through the problem, not a sample. What they share is worth keeping as a checklist: heavy writing, a clean-up that didn't keep pace, no alarm on the **distance to the limit**, and a dispensable table in the way. Today's manual no longer asks you to take the server down, as was done at the time [@pgvacuum, section 24.1.5].

## Who may stop whose query
The mark is a shared resource. One photo holds it for everybody, and the person holding it is usually the last to know. The food bank, the people and the numbers in this scene are fictional.

On Friday, at 5.20 am, fourteen lorries are waiting at the dock. Rui looks up each hamper in the system, and the search, which used to take less than a second, takes six. Nair is on call and finds a session open since 4 pm the day before. She ends it. The dock only really improves at 9 am, after the table is reorganised.

At 8 am Celina arrives. The quarterly report, which the funding foundation expects by noon, was in that session. "Five hours of querying, and someone stopped it without telling me." Nair replies: "Your query brought the whole database to a halt". Both sentences are true as far as each of them can see.

### What the log showed
Celina's query had **finished at 9.10 pm**. The result was on her screen, unsaved. The analysis tool opens a transaction when it connects and only closes it when the window closes. For eight hours, the session read nothing. It held the mark in its sleep.

Nobody had chosen this. Celina didn't know the transaction existed. Nair didn't know the work was already done and could be saved with a phone call. And the house rule, "don't run anything heavy during dock hours", had been followed: at 4 pm there were no lorries.

### One limit for sleeping, another for working
| Rule | Who is protected | Who pays |
|---|---|---|
| A 5-minute ceiling for everyone | the dock | Celina: the quarterly report becomes impossible |
| Nobody is stopped without a phone call | Celina | Rui and fourteen drivers, while Nair looks for her number |
| Ten minutes for an **idle** session, six hours for a query **at work**, everything closed by 4.30 am | both | Celina changes how she saves, and the report has to fit the window |
| A copy only for reports | both | money the house now spends on food |

The third was chosen. PostgreSQL keeps the two limits apart: `idle_in_transaction_session_timeout` ends whoever sleeps with a transaction open, and `statement_timeout` interrupts the statement that overran [@pgclient]. We tested the first on our server with a one-second limit, and the idle session was ended.

The price showed up the following week. The report already took five hours and was going to grow. Celina proposed dividing it, and Nair, who the day before had been asking for exactly that, was the one to hold back: donations in the closed quarter could be read month by month, but the **stock of hampers** needed a single photo. Divided by warehouse, it would count twice whatever was on a lorry between two warehouses. They ended up with two queries, a long one in pieces and a short one kept whole.

### A rule imposed and a rule agreed
Elinor Ostrom listed what groups that looked after a shared resource well for a long time had in common. Two items serve here: those affected take part in the rule, and the penalty starts light and only grows with repetition [@ostrom2009, p. 422]. In an experiment she describes, participants who could talk and **decide** to have a system of fines reached 90% of the maximum gain, with the fines already taken off. When the fine came ready-made, with no conversation, the group spent so much on punishing that the net result fell [@ostrom2009, p. 424-425].

It is a laboratory game, played with tokens, and the step to a database is this lesson's. What can be applied is modest. Celina and Nair wrote the rule together, in three steps: a warning on screen after ten minutes of an idle session, an end to it after fifteen and, if it happens three times in a month, a conversation about the tool, not about the person.

There is a limit. At 5.20 am, with the dock at a standstill, Nair **must** end the session without asking anybody, and the rule says so. What she now owes is a message within the same minute, with the time, the reason and what can be recovered.

::: exercicio Two numbers for the same question
Celina's report says 1,240 hampers. The dock's dashboard says 1,180. The director writes to both: "which one is right?". The report's photo is from Thursday at 4 pm; the dashboard is from Friday at 7.30 am; four lorries left in between, with 15 hampers each. Write the single answer that both sign, in up to five sentences, and the line that will now sit at the top of the report.
:::
::: solucao
One version: "Both are. There were 1,240 hampers on Thursday at 4 pm, and there are 1,180 on Friday at 7.30 am; the difference is the 60 that left on four lorries. To account for the quarter, use 1,240. To decide how many lorries to load today, use 1,180. From today, every report states the time of its photo." At the top: "Stock position on 17 December, 4 pm. Later movements are not included."

**Marking, from 0 to 5.** Gives the instant of each number (1). Closes the sum for the difference, $1{,}240 - 60 = 1{,}180$ (1). Says which number serves which decision (1). Treats neither area as the one that got it wrong (1). The line at the top carries the time of the **photo**, not of printing (1). If the sum didn't close, the right answer would be "we don't know yet", with a date.
:::

**One step up.** A specialist looks at the tool: a default that opens a transaction without saying so will replay the scene with someone else, and the fix is in everybody's configuration. A principal publishes the age of the oldest photo on a dashboard both areas can see. A director finds her own signature: she accepted a three-day deadline from the foundation without asking how long the report takes. The dock's early morning paid for that answer.

## What these studies don't guarantee
**They are in-memory prototypes.** Wu, Larson and Böttcher measured engines that fit in memory. On disk, an old version costs slow reads, and the proportion changes. Freitag and colleagues start from the opposite point: since the great majority of transactions write little, almost all versions can live only in memory, even in a disk-based database [@freitag2022, p. 2799].

**The author of a comparison is often the author of a competitor.** Steam was compared with reimplementations of the other collectors, made by Steam's own group [@bottcher2019, p. 135]. It is the fair way to isolate one variable, and it also leaves choices in the hands of someone who wants to win. Wei and colleagues, from another group, repeated part of the comparison and concluded that no technique always wins in both time and space [@wei2022, p. 2].

**Product names age.** Wu's prototype imitated the databases of 2016. Before you repeat "such a database does it this way", check the manual for your version.

# agora
## Exercises, from the page to the proof
::: exercicio Who may leave
A row has versions A, born at 1 and dead at 3; B, from 3 to 6; C, from 6 to 8; D, from 8 to 12; and E, current since 12. Two photos are open, at instants 5 and 9. What does clean-up by the mark remove? And the exact one?
:::
::: solucao
The mark is 5. Only version A had died by 5. B, C, D and E stay.

The exact one asks who is read by some photo. The 5 falls in B, and the 9 falls in D. It removes A **and C**, which lies between the two photos. Three versions stay: two needed and the current one, within the theorem's ceiling.
:::

::: exercicio How long until the disk fills
A database receives 300 changes per second. Each dead version takes 2,000 bytes, counting table and indexes. There are 5 billion bytes free. A 3-hour report is about to start, with a single photo. Does it fit? When do you need to be warned?
:::
::: solucao
That is $300 \cdot 2000 = 600{,}000$ bytes per second. The disk lasts $5 \cdot 10^9 / 600{,}000 \approx 8{,}333$ seconds, or 2 hours and 19 minutes. It doesn't fit: the report would ask for 6.48 billion bytes.

A useful warning comes before the halfway point, with time to decide. An alarm on the **age of the oldest photo**, at 30 minutes, arrives with less than 1.1 billion bytes spent. An alarm on the disk at 90% of capacity may arrive with a few minutes to spare. And ending the report stops the growth without giving the space back to the system.
:::

::: exercicio Which limit for which session
Choose, for each case, a limit for a session idle in a transaction, a limit per statement, both or neither: (a) the till application; (b) one person's analysis tool; (c) the nightly backup, which opens a photo and reads everything; (d) the program that does the clean-up.
:::
::: solucao
(a) Both, short. No till screen waits a minute, and an idle transaction there is a fault.
(b) Both, with very different values: minutes for idle, hours for a statement, according to the agreed window.
(c) No limit per statement, which would kill the backup near the end. The control is the timetable and an alarm on duration. It holds the mark while it runs, and that goes into the disk sum.
(d) Neither. Interrupting the clean-up wastes what it has done and pushes the problem along.

The manual advises against putting the statement limit in the general configuration, because it affects every session, including (c) and (d) [@pgclient]. Set it per user or per application.
:::

::: exercicio Can it be divided?
Say whether each report can be read in pieces, each with its own photo: (a) last year's sales by month, in a system that enters corrections with today's date; (b) the same, in a system that alters the original sale; (c) how many people are in hospital, by ward; (d) the largest order ever placed, by shop, in a system that never alters or deletes an order.
:::
::: solucao
(a) Yes. Last year's rows no longer change.
(b) Not safely. A correction between two pieces changes a row already read, and the total mixes two instants. Either the period is really closed, or you read it from a single photo.
(c) No. Anyone who moves ward between the pieces is counted twice or not at all.
(d) Careful. The rows read don't change, but new ones arrive. The result is right for each shop at **its** instant. To compare shops, set a cut-off: orders up to midnight yesterday. With the cut-off, the theorem's condition holds.
:::

::: exercicio The counter's calendar
A PostgreSQL uses 1,200 transaction numbers per second, all day long. A forgotten session holds back the freezing from now on, when the database has only now frozen everything. How long until it refuses writes? How far ahead does the database's first warning come?
:::
::: solucao
The limit is $2^{31} = 2{,}147{,}483{,}648$ transactions away. The refusal comes when 3 million are left: $(2{,}147{,}483{,}648 - 3{,}000{,}000)/1200 \approx 1{,}787{,}070$ seconds, or 20.7 days.

The warning comes when 100 million are left. Between it and the refusal there are $97{,}000{,}000 / 1200 \approx 80{,}833$ seconds, 22 hours and 27 minutes. If the warning goes to a log nobody reads between Friday and Saturday, Saturday ends with no writes. Watch the age with `age(datfrozenxid)` and set your own alarm much earlier.
:::

::: exercicio Qualifying level: the price of not knowing
One collector knows only the mark $a$. Another knows the set $A$ of photos.
1. Show that the ratio between what the two keep, in dead versions, can be as large as you like, with a table of a single row.
2. A proposal: delay each read by up to 10 seconds, so that all those arriving in that interval take the same photo. If reads last $D$ seconds and keep arriving, how many distinct photos are open? What does this do to each collector?
3. What could the database ask of the program in order to keep less than the second collector?
:::
::: solucao
**1.** One photo at $s$ and, after it, $k$ changes to the same row. $k$ versions die, all after $s$. The mark keeps $k$. The exact one keeps one, the version that held at $s$. The ratio is $k$, without limit.

**2.** Photos are born every 10 seconds and each group lasts $D$. About $D/10 + 1$ distinct photos stay open, instead of one per read. The exact collector improves: the ceiling per row is $|A|$. The collector by the mark **gains nothing**, because the mark depends on the oldest one, and its age is still $D$. Worse, delaying the start adds up to 10 seconds of waiting. Böttcher and colleagues tried the idea in their exact collector and found a gain of a few per cent, with slower reads [@bottcher2019, p. 137].

**3.** By item 3 of the theorem, only with information about future reads: the list of tables the transaction will use, or a promise that it is a single statement. That is what `READ COMMITTED` gives for free, because the photo ends with the statement.

**Marking, from 0 to 10.** Item 1: 3 marks, with the example and the ratio. Item 2: 4 marks, 2 of them for noticing that the mark doesn't improve. Item 3: 3 marks, 1 of them for linking the answer to the proof.
:::

## A research plan that fits in three weeks
**Question.** In the database you look after, who holds up the clean-up: a query at work, a sleeping session, a backup or a replica?

**Data.** Every minute, store the age of the oldest photo (`age(backend_xmin)` and `age(backend_xid)`), the state of the session and the name of the application, from `pg_stat_activity`, and the age held by replicas, from `pg_replication_slots`. Store the dead versions per table as well. Don't store the text of queries without authorisation, because it may contain personal data.

**Method.** Assign each minute to whoever held the mark. Add up by cause. Then change **one** rule, such as the idle session limit, on days drawn at random, and compare.

**Threats to validity.** Month end brings reports and writes together. One sample a minute misses short transactions, which is acceptable here. And people who know they are being measured close the window: tell everyone, from the start, that the target is the tool, not the person.

**What would change your mind.** If most of the time comes from queries at work, an idle session limit solves nothing, and the subject becomes moving the read elsewhere, in [aula:htap].

# lembrar
## What is proved, what was measured and what is a choice
- **Proved, within the model.** Each photo shows a state that existed. Removing what died up to the oldest photo is safe. Exact clean-up keeps, per row, at most one dead version for each open photo, and without knowing future reads you can't keep less.
- **Measured by others, in memory.** A long read brings down the writes of a single-version engine far more than those of an engine with versions. With a mixed workload and clean-up by the mark, both throughputs can fall to almost zero.
- **Measured by us, on PostgreSQL 18.7.** An idle session that had read another table held 200,000 versions. The space didn't come back after it left.
- **A choice.** Where to keep the versions, how long a session may sleep, who ends whom, and what is written at the top of the report.

How far we read: of the 23 works in this lesson, 4 were read only as abstracts, and the note on each says so.

## Open problems
::: aberto Cleaning from the middle in a database that already exists
PostgreSQL used to have a way of limiting the damage: a setting that allowed versions still visible to old photos to be removed, making the read fail with "snapshot too old". It went away in version 17, and the notes say it may return if a better implementation appears [@pg17]. Kim and colleagues showed a prototype that keeps cleaning up in the presence of long transactions, integrated into MySQL 8.0 and PostgreSQL 12 [@kim2020].

**Question:** what does exact clean-up cost on disk, with indexes, for someone with no long read at all? **Method:** the same workload with and without an old photo, measuring writes and reads. **Threat:** test workloads change rows by an even draw, and real ones have hot rows. **Would change the conclusion:** a measurable cost in the common case would explain why databases haven't adopted it.
:::
::: aberto Guaranteed space and speed at the same time
Wei and colleagues reached collectors with a strong space guarantee and throughput close to that of the fastest, and concluded that the result still depends on the workload [@wei2022, p. 1-2]. The structures in the study are a tree and a hash table in memory. **Question:** does the guarantee survive secondary indexes and versions that go to disk? **Data:** a public workload that mixes short writes and long reads. **Threat:** measuring only the average space, not the worst moment.
:::
::: aberto When to chop a transaction without changing what it says
Cerone and Gotsman's analysis decides about a **known** set of programs [@cerone2018, p. 3]. In a company, analysis tools send queries nobody has listed. **Question:** can you warn, there and then, that two pieces of a report read a row that changed between them? **Method:** compare the first piece's photo with the birth of the versions read. **Would change the conclusion:** if real reports almost never cross a change, dividing is less risky than this lesson suggests.
:::

## What to take into Monday
Four questions for the database: how old is the oldest photo now, who holds it, what are they doing and how far away is the counter's limit. And one question for every report: **what time is this number from?**

To carry on, read the study by Böttcher and colleagues for the figures on its first two pages, then the one by Wu and colleagues, paying attention to what changes between throughput and scanning. For the theory, the path starts with Bernstein and Goodman's article.
