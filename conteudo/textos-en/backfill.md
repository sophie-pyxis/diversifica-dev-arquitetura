# ideia
## Three reasons for redoing, and each one asks for something else
"Run it again" is a short phrase for three different requests. Redoing a past period, a **backfill**, may mean:

| Reason | What was wrong | What changes in the new run |
|---|---|---|
| It never ran | the task was missing, or it crashed | nothing: same rule, same input |
| It ran wrongly | the input arrived bent, or the load repeated | the input |
| The rule changed | nothing was wrong at the time | the rule |

The first case fills a hole. The other two **replace an answer somebody has already read**. The first pass taught the mechanical part, which serves all three: swap the whole period, in the same transaction. This lesson asks when that mechanism fails, how far the swap has to reach, how to prove it came out right, and what is owed to those who used the old number.

## Idempotent, deterministic and commutative are not synonyms
::: definicao Four properties of a task
Let $T$ be the task and $R$ the state of the target.
**Idempotent:** $T(T(R)) = T(R)$. Running twice leaves the target as running once does.
**Deterministic:** same input, same output.
**Commutes with $U$:** $T(U(R)) = U(T(R))$. The order of the two does not matter.
**Reproducible:** two years from now, the same input and the same rule can be put together.
:::

They come apart readily. Adding 75 to the total is deterministic and not idempotent. Writing "the rate right now" into day 3 may be idempotent within the same minute and is not reproducible tomorrow. Swapping day 3 and swapping day 4 commute. Calculating the stock for day 3 and for day 4, where one starts from the other, does not.

G. Ramalingam and Kapil Vaswani, at Microsoft Research, gave a formal definition for systems in which the process crashes and the message is repeated. The program is idempotent if everything seen from outside in a run with crashes and repeats could have been seen in one without them [@ramalingam2013, p. 252]. The definition looks at what **comes out**, which is why the first pass's email breaks the property even when the table is perfect. They also show what is gained: idempotence with retry amounts to a fault-tolerant workflow, without a central coordinator [@ramalingam2013, p. 249].

## What belongs to the neighbouring lessons
- Fetching what changed every day, with an overlap: [aula:incremental].
- Splitting a transformation into windows, with the tool: [aula:microbatch].
- Designing the sequence of tasks and the retries: [aula:dag] and [aula:antidag].
- Copying a whole database and resuming from where it stopped: [aula:migrarbanco].
- Repeating commands in distributed systems: [aula:entrega].

# imagine
## The whiteboard gets the gesture right and hides three things
The comparison gets the essential part right: you wipe the whole strip and you write the whole strip. Whoever is interrupted starts over without fear.

**The board has only one pen.** Two people who decide to fix Tuesday at the same moment bump into each other and talk. Two programs do not bump. The next part shows both finishing successfully, and Tuesday doubled.

**Tuesday's strip does not depend on Monday's.** If the board showed "rice left over", changing Tuesday would mean redoing Wednesday, Thursday and Friday.

**Nobody photographed the board.** Somebody may have seen the wrong Tuesday, noted it down and bought bread on the strength of it. Wiping the strip repairs the board and does not tell that person. That is this lesson's scene.

# preveja
## Two people fix the same day
The first pass's task is idempotent: running it twice, one after the other, gives 75. Now imagine two people on call, each at home, who see the same alarm and run the fix **at the same time**. Each uses `BEGIN`, `DELETE`, `INSERT` and `COMMIT`. What does 3 March come to?

We tested it with the day already filled and with the day empty, on three systems on our machine:

| System and setting | The day already had rows | The day was empty |
|---|---|---|
| PostgreSQL 18.7, factory settings (`read committed`) | **150, doubled** | **150, doubled** |
| PostgreSQL, `repeatable read` | the second gets an error; 75 | **150, doubled** |
| PostgreSQL, `serializable` | the second gets an error; 75 | the second gets an error; 75 |
| DuckDB 2.0.1 | the second gets an error; 75 | **doubled** |
| Delta table, with delta-rs 1.7.0 | the second gets an error; 75 | the second gets an error; 75 |

The first row surprises many people. Both transactions committed, with no warning, and the day doubled. Follow the second person. Their `DELETE` waits for the first to finish. When it wakes, the old rows it had found no longer exist, and it does not see the new ones, because at that level a command only finds what was committed **when it started** [@pgiso]. It deletes zero rows. Then it inserts its own.

The empty day is the most treacherous case. There is no row to compete for, so nobody bumps into anybody. And an empty day is the typical backfill: the period that never ran.

```svg alt="Two columns over time. Person 1 deletes 2 rows, writes 2 and commits. Person 2's DELETE waits, wakes, deletes zero and writes 2 more. The day ends with 4 rows and 150 meals" legenda="Read from top to bottom. The second person waited, as they should, and still did not see the new rows."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="105" y="28" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">person 1</text><text x="295" y="28" fill="#f472b6" font-size="17" text-anchor="middle" font-weight="700">person 2</text><path d="M105 38V262M295 38V262" stroke="#4b5b6e" stroke-width="2"/><rect x="23" y="48" width="164" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="105" y="70" fill="#e6edf3" font-size="15" text-anchor="middle">deletes 2 rows</text><rect x="213" y="72" width="164" height="34" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="295" y="94" fill="#e6edf3" font-size="15" text-anchor="middle">DELETE waits…</text><rect x="23" y="100" width="164" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="105" y="122" fill="#e6edf3" font-size="15" text-anchor="middle">writes 2 rows</text><rect x="23" y="148" width="164" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="105" y="170" fill="#e6edf3" font-size="15" text-anchor="middle">COMMIT</text><rect x="213" y="166" width="164" height="34" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="295" y="188" fill="#e6edf3" font-size="15" text-anchor="middle">wakes, deletes 0</text><rect x="213" y="212" width="164" height="34" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="295" y="234" fill="#e6edf3" font-size="15" text-anchor="middle">writes 2 more</text><text x="200" y="292" fill="#fb8b8b" font-size="17" text-anchor="middle" font-weight="700">3 March: 4 rows, 150 meals</text><text x="200" y="316" fill="#a9b7c6" font-size="15" text-anchor="middle">no error on the screen</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="4s" repeatCount="indefinite" path="M105 38V262"/></circle><circle class="pulso" r="5" fill="#f472b6"><animateMotion dur="4s" repeatCount="indefinite" path="M295 38V262"/></circle></svg>
```

Idempotence is a promise about runs **in sequence**. For runs at the same time, one more part is needed. Any of these will do:

- **A unique key** at the target, by day and identifier. In our test, the second person received `duplicate key value` and the day stayed at 75. It works if the row has a real key.
- **A lock named after the period**, taken before the `DELETE`. With `pg_advisory_xact_lock(20260303)`, the second one waited, deleted the two new rows and wrote the same ones: 75. The manual warns that the database obliges nobody to take the lock [@pglock]; whoever forgets goes round it. It also depends on the level: at `repeatable read`, with the day empty, the second one waited for the lock and doubled the day all the same, because its snapshot was taken before the wait.
- **A level that refuses**, with a retry in the program.

## "If the task went green, the day was redone"
Airflow's orchestrator offers three behaviours for a backfill: create only the missing runs, also redo the ones that failed, or redo them all [@airflowbackfill]. If 3 March ran "successfully" and wrote 7 instead of 75, the first two **skip** 3 March. The request ends green, and the error is still there.

Success, to the orchestrator, means that the program finished. When the reason is "it ran wrongly" or "the rule changed", the third is the one you need. The dry run, which lists the dates without running anything, costs a minute [@airflowbackfill]. Read the list before pressing the button.

# rodar
## The swap is only safe if everything going in fits what came out
The first pass warned that the filter of the `DELETE` and that of the `INSERT` have to be the same. That is still not enough. A condition on the **output** is missing.

::: teorema When swapping a period is idempotent
The task deletes from the target $R$ the rows that meet the condition $p$ and adds the output $O$, which does not depend on $R$. If every row of $O$ meets $p$, running again changes nothing. If $k$ rows of $O$ do not meet $p$, each extra run adds another copy of those $k$ rows.
:::
::: demonstracao
Write $R \setminus p$ for what is left after deleting. One run gives $R_1 = (R \setminus p) + O$, counting repeats.

*All of them meet it.* The second run deletes from $R_1$ the rows that meet $p$. They are exactly those of $O$, because none were left in $R \setminus p$. What remains is $R \setminus p$, and adding $O$ gives back $R_1$.

*Some do not.* Call the $k$ outside rows $F$. The second run deletes only the inside ones. What remains is $(R \setminus p) + F$, and adding $O$ gives $R_1 + F$. Each run repeats the step.
:::

How does an outside row appear? Nearly always through a change of rule that touches the **date**. The program redoes day 3 after the kitchen decided that meals served from 10 pm onwards count towards the next day.

```python rodar
from collections import Counter

# (id, day stored in bronze, hour, meals)
bronze = [(3, 3, 10, 50), (4, 3, 23, 25)]


def rule(row):
    number, day, hour, meals = row
    moves = hour >= 22  # the new rule: from 10 pm it counts as the next day
    return (number, day + 1 if moves else day, meals)


def redo(silver, day, guard):
    output = [rule(b) for b in bronze if b[1] == day]
    outside = [s for s in output if s[1] != day]
    if guard and outside:
        raise ValueError(f"outside day {day}: {outside}")
    return [s for s in silver if s[1] != day] + output


silver = []
for run in (1, 2, 3):
    silver = redo(silver, 3, guard=False)
    print("run", run, dict(Counter(silver)))
try:
    redo([], 3, guard=True)
except ValueError as error:
    print("with guard:", error)
```

The task reads day 3, deletes day 3 and writes a row in day 4. With each run, day 4 gains another copy, and whoever checks day 3 sees everything in order. A change of time zone produces the same defect.

The guard of two lines at the end of the program is the cheapest repair in this lesson. Some tools already have it: when part of a Delta table is replaced with a predicate, the write **fails** if any new row does not meet it [@deltars]. We tested it, and it refused. If your tool does not do this, write the guard. Then settle the rule: widen the swapped period to days 3 and 4, or choose the date that does not change for dividing the work.

## Updating row by row is not swapping the period
Some people redo with `MERGE`: update what exists, insert what is missing. It looks like the same thing. The difference shows when the correction **removes** a row. Record 9 was entered by mistake on day 3 and no longer exists in bronze:

```sql rodar
CREATE TABLE silver (day INT, id INT, meals INT);
INSERT INTO silver VALUES (3, 3, 5), (3, 4, 2), (3, 9, 8);
CREATE TABLE redone AS SELECT * FROM (VALUES
  (3, 3, 50), (3, 4, 25)) AS t(day, id, meals);

CREATE TABLE by_merge AS FROM silver;
MERGE INTO by_merge AS t USING redone AS s
  ON t.day = s.day AND t.id = s.id
WHEN MATCHED THEN UPDATE SET meals = s.meals
WHEN NOT MATCHED THEN INSERT;

CREATE TABLE by_swap AS FROM silver;
DELETE FROM by_swap WHERE day = 3;
INSERT INTO by_swap FROM redone;

SELECT 'merge' AS way, count(*) AS rows,
       sum(meals) AS meals FROM by_merge
UNION ALL
SELECT 'swap', count(*), sum(meals) FROM by_swap
ORDER BY way;
```

The `MERGE` does not find row 9 among the new ones and leaves it in peace. A phantom of 8 meals remains. It is idempotent: run it ten times, and the phantom is still there, always the same. **Idempotence does not guarantee that the result is right.** It guarantees that insisting does not make it worse.

Check what your tool does underneath. dbt's documentation, read on 30 December 2026, describes processing in windows as a replacement of the whole batch and lists the mechanism on each database: for Redshift and Snowflake, delete and insert; for PostgreSQL, `merge`, which updates or inserts [@dbtmicro]. The same page says that reprocessing always gives the same table for the same input. When the input has **lost** a row, the missing question is what happens to it. We did not test dbt. Test it yourself, with a removed row, before you trust it.

## Days that ignore each other can be redone in any order
::: teorema Separate periods commute
Let $T_a$ and $T_b$ be two swaps of periods with no row in common. If the output of each fits its own period and neither reads the target, then $T_a(T_b(R)) = T_b(T_a(R))$.
:::
::: demonstracao
$T_b$ deletes and writes nothing in period $a$, and the other way round. In both orders, period $a$ ends with $O_a$, period $b$ with $O_b$, and the rest stays as it was.
:::

Three freedoms follow. Running several days at the same time. Stopping on Friday and carrying on on Monday. And starting with the most recent days, which Airflow accepts as an option [@airflowbackfill]: people who use the dashboard tend to look at last week before May.

The assumption "neither reads the target" is the one most often broken. Today's balance is **yesterday's** balance plus what came in. Redoing May with April's balance still wrong writes a wrong May that looks fresh. A chain like that moves in single file, from the oldest to the newest, one day at a time. If that is expensive, keep the events and recalculate the balance from them. The price of each form is in [aula:fato].

# linhas
## Line 2: the date is only one of the inputs
The first pass took `current_date` out of the query, because the date has to come from outside. The same care applies to everything the task looks up that changes over time: the price list, the list of sites, the model that classifies, the version of the program itself.

March had a thousand meals, and the council paid 8 reais a meal. Today it pays 10. It turned out that 60 had been entered twice. How much is March worth?

```python rodar
sales = {"March": 1000}  # meals served
price = {"in March": 8, "today": 10}
rule = {
    "March's": lambda n: n,
    "corrected": lambda n: n - 60,  # drops 60 entered twice
}

print(f"{'rule':<12}{'March price':>15}{'price today':>15}")
for name, sums in rule.items():
    row = [sums(sales["March"]) * p for p in price.values()]
    print(f"{name:<12}{row[0]:>15}{row[1]:>15}")
```

There are four numbers, and three of them turn up in real meetings. **8,000** is what was published. **7,520** is March corrected, at March's price. **9,400** is what comes out for someone who fixes the rule and joins it to today's price list without noticing. They have the right rule and the wrong input. The published number **goes up** by 1,400 reais, when the true repair was to come down by 480.

The defect has an address. The query filters the sales by date and does **not** filter the price list. dbt's documentation shows the same design in an example: the table of visits is cut by the period, and the customers table, which declares no time column, goes in whole, as it is today [@dbtmicro]. Often that is what you want. It has to be a choice.

::: definicao Recipe for a rerun
Four items written **before** running: the period; the version of the program; the date as of which each auxiliary table should be read; and the reason, among the three in the first section. With all four, another person redoes your run and reaches the same number. Without the third, perhaps not even you.
:::

Keeping the history of prices and sites is the subject of [aula:scd]. Keeping the old version of a whole table, of [aula:viagem].

## Line 10: how far the repair of one day spreads
The first pass showed the neighbouring days standing still, and there they really did not change. A **seven-day average** is another story. Day 3 goes into the average of days 3 to 9. And an alert that looks at three averages in a row reaches day 11.

::: teorema The reach adds up the windows
A chain of tables $t_1, t_2, \dots, t_m$ starts from a table corrected on day $d$. Day $x$ of $t_i$ uses the previous table on days $x - a_i$ to $x$. Then, in $t_m$, only the days from $d$ to $d + a_1 + a_2 + \dots + a_m$ can change.
:::
::: demonstracao
By induction. Before the first table, only day $d$ changed. Suppose that in $t_{i-1}$ only days between $d$ and $d + s$ changed, with $s = a_1 + \dots + a_{i-1}$. Day $x$ of $t_i$ can only change if some day between $x - a_i$ and $x$ changed. That requires $x \ge d$ and $x - a_i \le d + s$, that is, $x \le d + s + a_i$.
:::

```python rodar
# what it reads, how many days back (None = all of them)
reads = {
    "silver": [],
    "by day": [("silver", 0)],
    "7-day average": [("by day", 6)],
    "3-day alert": [("7-day average", 2)],
    "stock balance": [("by day", None)],
}
TODAY = 30


def reach(corrected):
    redo = {"silver": set(corrected)}
    for table, sources in reads.items():
        if table == "silver":
            continue
        days = set()
        for source, back in sources:
            for d in redo[source]:
                end = TODAY if back is None else min(TODAY, d + back)
                days |= set(range(d, end + 1))
        redo[table] = days
    return redo


for table, days in reach({3}).items():
    print(f"{table:<17} days {min(days)} to {max(days)}: {len(days)}")
```

The last line decides the size of the job. A running total uses **all** the previous days, and the repair of day 3 reaches everything up to today. If your chain has a running total in the middle, correcting one day of March in December redoes nine months of whatever comes after it.

```svg alt="Four rows of 30 days. With day 3 corrected, the table by day changes on 1 day, the 7-day average on 7, the alert on 9 and the stock balance on 28" legenda="Each square is a day, and the coloured ones have to be redone. Windows add a few days; the running balance takes everything up to today."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="24" y="32" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">by day: 1 day</text><rect x="24.0" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="35.8" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="47.6" y="42" width="10" height="20" rx="2" fill="#34d399"/><rect x="59.4" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="71.2" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="83.0" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="94.8" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="106.6" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="118.4" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="130.2" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="142.0" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="153.8" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="165.6" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="177.4" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="189.2" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="201.0" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="212.8" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="224.6" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="236.4" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="248.2" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="260.0" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="271.8" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="283.6" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="295.4" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="307.2" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="319.0" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="330.8" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="342.6" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="354.4" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="366.2" y="42" width="10" height="20" rx="2" fill="#26313f"/><circle class="pulso" r="4" fill="#e6edf3"><animateMotion dur="3.6s" repeatCount="indefinite" path="M53 52H53"/></circle><text x="24" y="92" fill="#6aaeff" font-size="15" text-anchor="start" font-weight="700">7-day average: 7 days</text><rect x="24.0" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="35.8" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="47.6" y="102" width="10" height="20" rx="2" fill="#6aaeff"/><rect x="59.4" y="102" width="10" height="20" rx="2" fill="#6aaeff"/><rect x="71.2" y="102" width="10" height="20" rx="2" fill="#6aaeff"/><rect x="83.0" y="102" width="10" height="20" rx="2" fill="#6aaeff"/><rect x="94.8" y="102" width="10" height="20" rx="2" fill="#6aaeff"/><rect x="106.6" y="102" width="10" height="20" rx="2" fill="#6aaeff"/><rect x="118.4" y="102" width="10" height="20" rx="2" fill="#6aaeff"/><rect x="130.2" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="142.0" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="153.8" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="165.6" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="177.4" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="189.2" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="201.0" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="212.8" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="224.6" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="236.4" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="248.2" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="260.0" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="271.8" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="283.6" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="295.4" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="307.2" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="319.0" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="330.8" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="342.6" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="354.4" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="366.2" y="102" width="10" height="20" rx="2" fill="#26313f"/><circle class="pulso" r="4" fill="#e6edf3"><animateMotion dur="3.6s" repeatCount="indefinite" path="M53 112H123"/></circle><text x="24" y="152" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">3-day alert: 9 days</text><rect x="24.0" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="35.8" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="47.6" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="59.4" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="71.2" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="83.0" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="94.8" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="106.6" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="118.4" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="130.2" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="142.0" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="153.8" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="165.6" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="177.4" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="189.2" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="201.0" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="212.8" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="224.6" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="236.4" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="248.2" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="260.0" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="271.8" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="283.6" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="295.4" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="307.2" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="319.0" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="330.8" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="342.6" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="354.4" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="366.2" y="162" width="10" height="20" rx="2" fill="#26313f"/><circle class="pulso" r="4" fill="#e6edf3"><animateMotion dur="3.6s" repeatCount="indefinite" path="M53 172H147"/></circle><text x="24" y="212" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">stock balance: 28 days</text><rect x="24.0" y="222" width="10" height="20" rx="2" fill="#26313f"/><rect x="35.8" y="222" width="10" height="20" rx="2" fill="#26313f"/><rect x="47.6" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="59.4" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="71.2" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="83.0" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="94.8" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="106.6" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="118.4" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="130.2" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="142.0" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="153.8" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="165.6" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="177.4" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="189.2" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="201.0" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="212.8" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="224.6" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="236.4" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="248.2" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="260.0" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="271.8" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="283.6" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="295.4" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="307.2" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="319.0" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="330.8" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="342.6" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="354.4" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="366.2" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><circle class="pulso" r="4" fill="#e6edf3"><animateMotion dur="3.6s" repeatCount="indefinite" path="M53 232H371"/></circle><text x="24" y="276" fill="#a9b7c6" font-size="15" text-anchor="start">day 1</text><text x="376" y="276" fill="#a9b7c6" font-size="15" text-anchor="end">day 30</text><text x="200" y="276" fill="#e6edf3" font-size="15" text-anchor="middle">corrected: day 3</text></svg>
```

The right set of days is this one or a larger one. A smaller one leaves Thursday's average disagreeing with the table it came from. When the correction **moves a row to another day**, there are two starting days, the old and the new; the proof is in [aula:projeto8].

## How many nights, and at whose expense
Redoing 90 days competes for the machine with today's load. If the night has room for $c$ days of work and one of them is the usual one, $c - 1$ are left for the backlog, and the sum is $90/(c-1)$. With 4 a night, 30 nights. With 8, 13. The same formula appears when a copy tries to catch up with its source, in [aula:migrarbanco].

The detail that spoils the plan is in Airflow's documentation: once the backfill's runs have started, the scheduler does **not** give them a lower priority than the others. The limit on runs at the same time is the main control you have [@airflowbackfill]. Whoever fires off 90 days with no limit finds out at 7 am that today's report is queueing behind February.

And if it crashes halfway? Wilburt Labio and colleagues showed in 2000 that resuming from where it stopped, instead of redoing the whole load, cut recovery time by up to ten times, using only general properties of the transformations [@labio2000]. We read the abstract. In a backfill done in pieces, that resumption comes almost for free: the list of finished days is the stopping point, because each day is a complete swap.

Start with one day. Then seven. Only then the rest. And ask the source's owner at what time they accept being read, with the volume in your hand.

# quebre
## Four proofs, and what each one lets through
The day has been redone. How do you show it is right? Francisco Matias described, in his dissertation at the University of Évora, a **reprocessing test** used before taking loads to production: load the month, keep a copy, load the same month again and compare [@matias2008, p. 69-70]. It is rare to see that test written down, and it is worth adopting today.

The text defines success as "the same number of records". Its execution does more than the definition: it subtracts one table from the other in both directions, counts the rows on both sides and also looks for duplicates [@matias2008, p. 69-70, 89]. There is a reason for the caution. The program compares three right rows with two damaged versions. Zero means "saw no difference".

```sql rodar
CREATE TABLE right_one AS SELECT * FROM (VALUES
  ('Ana', 1), ('Beto', 2), ('Beto', 2)) AS t(who, dishes);
CREATE TABLE doubled AS FROM right_one UNION ALL FROM right_one;
CREATE TABLE swapped AS SELECT * FROM (VALUES
  ('Ana', 1), ('Ana', 1), ('Beto', 2)) AS t(who, dishes);

SELECT damage,
  total - (SELECT count(*) FROM right_one) AS by_count,
  as_set AS with_except, as_list AS with_except_all
FROM (
  SELECT 'doubled' AS damage,
    (SELECT count(*) FROM doubled) AS total,
    (SELECT count(*) FROM (FROM doubled EXCEPT FROM right_one))
      + (SELECT count(*) FROM (FROM right_one EXCEPT FROM doubled))
      AS as_set,
    (SELECT count(*) FROM (FROM doubled EXCEPT ALL FROM right_one))
      AS as_list
  UNION ALL
  SELECT 'swapped', (SELECT count(*) FROM swapped),
    (SELECT count(*) FROM (FROM swapped EXCEPT FROM right_one))
      + (SELECT count(*) FROM (FROM right_one EXCEPT FROM swapped)),
    (SELECT count(*) FROM (FROM swapped EXCEPT ALL FROM right_one))
      + (SELECT count(*) FROM (FROM right_one EXCEPT ALL FROM swapped))
) ORDER BY damage;
```

In the doubled version, plain `EXCEPT` saw nothing: it compares **sets**, and in a set repetition does not exist. In the swapped one, Ana appears twice and Beto once, when it was the other way round. The count matches, `EXCEPT` keeps quiet, and the dish went to the wrong person. Only `EXCEPT ALL`, which counts repeats, noticed both. The Oracle subtraction the dissertation uses is the one on sets, and so the count beside it was no exaggeration.

The fourth proof is missing. All three compare the target with **another table of yours**. If the rule is wrong, both agree on the mistake. The fourth compares with something from outside: the note signed by the kitchen, the statement, the count of plates.

## Show it before publishing it
There are two ways of swapping a period. In the first pass, everything happens in one transaction, and whoever queries sees the before or the after. Google's operations book describes another, in two stages: write the changes in a temporary place, let a separate check examine them, and only then apply them [@googledados].

The second way costs space and one more stage. It buys something the transaction does not give: **a person can look at the difference before it exists for everyone else**. For a day that never ran, the transaction is enough. For a month the board has already read, the difference is the subject of the meeting, and has to be ready beforehand.

## What the transaction does not undo
The table goes back. The email, the payment and the order to the supplier do not. Ramalingam and Vaswani describe a general recipe: give a unique identifier to each requested run, number the steps, and record, **together with the effect**, that the step has already happened, with the value it returned. Before each step, the program checks whether it has been done [@ramalingam2013, p. 253].

For a backfill, the hard question is which identifier to use. If it is "report for 3 March", the email goes out once in a lifetime, and nobody receives the corrected number. If it is "run 5821", an email goes out for each of the 90 days redone. What usually serves is **period and version**: "3 March, revision 2". And, when many days are reprocessed, the automatic notices are switched off, and one person sends a single one.

## March had already been signed
The Panela Aberta network, the people and the numbers are invented.

The network has nine community kitchens, and the council pays 8 reais for each meal served. On 6 April, Quitéria, who looks after the accounts, signed March: 1,000 meals at the Vila Nova kitchen, 8,000 reais. In May, Samuel, who looks after the data, finds a mistake. On 12 March the load crashed, he ran it again, and 60 meals went in twice. There are also 45 missing from the Morro Alto kitchen, whose spreadsheet arrived after the closing.

Samuel can redo March in four minutes, and wants to do it on Friday night, "when nobody is looking". It is not bad faith. The last time a number changed during the day, he spent the morning answering messages. Quitéria finds out beforehand, because he asks in passing whether she still uses the March table. "March is closed. Nobody touches March."

### Both have a whole institute on their side
IBGE, Brazil's statistics office, publishes its revision policy, and it supports each of them, in different cases.

**For Samuel**: the figures of several surveys come out as preliminary and are revised when new information arrives, such as a late record. The revised number replaces the earlier one, which ceases to be valid [@ibge2018, p. 10, 12]. That is the case of Morro Alto's 45 meals.

**For Quitéria**: the price indices used to adjust contracts, such as the IPCA, **are not revised**, to give legal certainty to those who signed on the strength of them [@ibge2018, p. 17]. The March account is used like that: the council paid on it.

The policy also separates two things Samuel was about to join in a single command. A **revision** is information that did not exist at the first release. A **release error** is a processing defect that would have been corrected had anyone seen it earlier, and it follows another procedure [@ibge2018, p. 10-11]. The 45 are a revision. The 60 are an error, and the error was his.

```svg alt="Two cards. Signed March, of 6 April, with a padlock. Revised March, with minus 480 for the load error and plus 360 for late data, a difference of minus 120, which an arrow takes to the settlement in May" legenda="On the left, what was promised. On the right, what is known today. The difference moves forward, with both reasons in writing."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="16" y="20" width="172" height="150" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="212" y="20" width="172" height="150" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="102" y="48" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">signed March</text><text x="102" y="76" fill="#e6edf3" font-size="15" text-anchor="middle">6 April</text><rect x="84" y="108" width="36" height="28" rx="4" fill="#facc15"/><path d="M91 108v-8a11 11 0 0 1 22 0v8" fill="none" stroke="#facc15" stroke-width="4"/><text x="102" y="158" fill="#a9b7c6" font-size="15" text-anchor="middle">nobody alters it</text><text x="298" y="48" fill="#34d399" font-size="17" text-anchor="middle" font-weight="700">revised March</text><text x="224" y="80" fill="#e6edf3" font-size="15" text-anchor="start">load error</text><text x="374" y="80" fill="#fb8b8b" font-size="16" text-anchor="end" font-weight="700">−480</text><text x="224" y="108" fill="#e6edf3" font-size="15" text-anchor="start">late data</text><text x="374" y="108" fill="#34d399" font-size="16" text-anchor="end" font-weight="700">+360</text><path d="M224 120H374" stroke="#4b5b6e" stroke-width="2"/><text x="224" y="144" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">difference</text><text x="374" y="144" fill="#facc15" font-size="17" text-anchor="end" font-weight="700">−120</text><path d="M298 172V206H200" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M208 199l-10 7l10 7" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="16" y="188" width="180" height="38" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="106" y="212" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">settled in May</text><text x="200" y="254" fill="#a9b7c6" font-size="15" text-anchor="middle">amounts in reais, invented</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M298 172V206H200"/></circle></svg>
```

### Three routes, and who pays for each
**Redo it in silence.** The data is right on Friday. On Monday, Quitéria has a signed document that the network itself cannot reproduce. If the council asks for a check, she finds out in front of them.

**Leave March as it is.** The signed account stands. The network keeps 480 reais it knows are not its own, and Morro Alto goes without 360 that are. A year from now, whoever adds up the days will not reach the total, and nobody will remember why.

**Keep both, with names.** *Signed March* becomes a version nobody alters, dated 6 April. *Revised March* is what the dashboards show, with two lines of explanation, one for each cause. The difference, 480 down and 360 up, goes into the May account as a settlement for March, and the council is told beforehand.

Quitéria and Samuel took the third to Rosane, who runs the network. The price showed quickly. Jandira, who coordinates Vila Nova, had already spent the 480, and her kitchen appears in the notice as the one with the error, having got nothing wrong. Samuel had to write "the load was run twice by me". And every report on March now has to say **which** March.

Jandira asked for a change to the sentence: instead of "Vila Nova reported 60 meals too many", "the system counted 60 of Vila Nova's meals twice". They are different facts, and only the second version is true.

### Does announcing a correction cost trust?
That was Samuel's fear, and Quitéria's too. Ana Galvão, James Mitchell and Johnny Runge studied something close to it, with about 3,000 people in the United Kingdom, allocated at random to six groups. Each group read the news of economic growth in a different way: as usual, or with a warning that the figure is uncertain. Showing the uncertainty improved people's understanding of why figures are revised, and did **not reduce** trust in the statistics office [@galvao2019, p. 5, 23-24].

The same study brings the uncomfortable part. In the group that read the usual news, only half put the revisions down to new information. For 31%, there were interests behind them, and 10% pointed to mistakes by the office [@galvao2019, p. 23]. Whoever does not explain the change leaves the reason to the reader's imagination.

There is a serious limit to this bridge. The experiment deals with expected revisions in official statistics, and not with somebody saying "I got it wrong". On admitting one's own mistake there is other research, in [aula:corrigirfonte]. What we take from here is more modest: warning that the number may change, **before** it changes, does not seem to cost trust.

::: exercicio Write the notice
You are Samuel. Write the notice about March for the council and the nine kitchens, in up to seven sentences. Both causes have to be there. Jandira will read it.
:::
::: solucao
One version: "The March accounts of the Panela Aberta network have two corrections. The system counted 60 of Vila Nova's meals twice, because the load of 12 March was repeated by me; the kitchen reported the right number. In addition, 45 meals from Morro Alto arrived after the closing and had not been counted. The total due falls by 120 reais: 480 down and 360 up. The document signed on 6 April will not be altered, and the settlement goes into the May account. The dashboards now show 'revised March', with the date. The load now refuses a repeated day; questions to me, by Friday."

**Marking, from 0 to 5.** Separates the error from the data that arrived late (1). Says whose error it was, without leaving the kitchen under suspicion (1). Closes the sum: $-480 + 360 = -120$ (1). Says what happens to the signed document (1). Says what changes so that it does not happen again (1). Loses a point for writing only "technical adjustments".
:::

**One step up.** A principal notices that the word "closed" meant "signed" to Quitéria and "loaded" to Samuel. She writes one page that separates the two and sets three rules: until when a month is preliminary, what is never altered, and from what amount a correction calls for a notice. Whoever runs the place sees something else. Rosane demanded the closing on the fifth working day, and Morro Alto always delivered on the eighth. She had chosen, without saying so, that every month would be born incomplete. The deadline is hers to change, and the phrase "March, preliminary until the 20th" would have saved almost the whole conversation.

# agora
## The plan for a rerun, on one page
Fill it in before running. The example is March.

| Item | Answer |
|---|---|
| Reason | ran wrongly (60) and late input (45) |
| Period requested | 12 March, Vila Nova; 1 to 31, Morro Alto |
| Reach | totals by day, averages up to 6 April, running total for the year |
| Recipe | March's rule; March's prices; spreadsheets received up to 14 May |
| Who else may be running | the nightly load; take the lock for the period |
| Effects outside the table | weekly notice to the kitchens: switched off in this run |
| Proof | `EXCEPT ALL` against the separate calculation; signed notes from both kitchens |
| Who has already used the number | the council, on 6 April; the management dashboard |
| Who authorises publication | Quitéria |
| How to go back | March version kept before the swap |

If the line "who has already used" stays empty, ask one more person. It is the one that is least often truly empty.

## Exercises, from the sum to the examining board
::: exercicio 1. Classify
For each task, say whether it is idempotent, whether it is deterministic and whether two days can change order: (a) delete day $d$ and write the sales of $d$; (b) an `UPDATE` that adds 1 to a counter; (c) write in day $d$ the exchange rate read from a service at the moment of the run; (d) balance of $d$ equal to the balance of $d - 1$ plus what came in on $d$, written by swap.
:::
::: solucao
(a) All three, if the input does not change and the output fits the day. (b) Deterministic, given the current value; not idempotent; the order does not matter, because additions commute. (c) Idempotent in the gesture of writing, and not in the content: another hour brings another rate. It is not deterministic in its declared inputs. Different days commute. (d) Running the same day twice gives the same result if the previous day has not changed. Neighbouring days do **not** commute: doing $d$ before $d-1$ uses the old balance.
:::

::: exercicio 2. The reach of your chain
A daily table feeds a 28-day average, which feeds a comparison with 7 days earlier, which feeds an alert of 5 days in a row. 10 June was corrected. Which days of the alert can change? And if there is a running total for the year in the middle?
:::
::: solucao
The reaches are 27, 7 and 4. The sum is 38: from 10 June to 18 July. For the comparison, day $x$ uses $x$ and $x - 7$, and the theorem uses the whole window; the result is a limit, and some days in the middle may not change. With a running total for the year, everything up to today's date, or up to 31 December if the total resets. From January on, only what passes through the windows that follow.
:::

::: exercicio 3. Find the hole
A colleague wrote: "I delete where `load_day = 3`, I write where `event_day = 3`. I tested it twice, and the total stayed the same." What test data would show the problem? What happens on the third run?
:::
::: solucao
An event from day 3 loaded on day 4, late. It is written with `load_day = 4`, if the column keeps the original load, and it is not deleted on the next run. By the swap theorem, each extra run adds a copy. If her test only had events loaded on the same day, the two conditions chose the same rows. The repair is to use the same column on both sides and a guard that refuses an outside row.
:::

::: exercicio 4. How many nights
The machine has room for 6 days of work a night. The normal load uses 1, and on Mondays it uses 3. There are 150 days to redo, starting on a Monday. How many nights? Is it worth keeping 1 day spare?
:::
::: solucao
Each week leaves $3 + 6 \cdot 5 = 33$ days. In four weeks, 132. That leaves 18: Monday does 3, Tuesday to Thursday do 15. It comes to $28 + 4 = 32$ nights. With 1 spare, $2 + 6 \cdot 4 = 26$ are left each week; in five weeks, 130, and 20 remain: 2 on Monday and 18 over the next five nights. It comes to $35 + 6 = 41$ nights. Nine more nights buy a morning load that is not late when something fails. If nobody is waiting for the old days, it is a good deal.
:::

::: exercicio 5. Prove that a lock is needed somewhere
Show that no program that only **reads the target, deletes and writes**, in two runs without a unique key, a lock or a refusal by the database, can guarantee the right day when the day is empty.
:::
::: solucao
Take two runs. Make both read before either writes. Both see the empty day, which is exactly what each would see if it were alone. Alone, each one **has** to write the day, or it would fail in the ordinary case. So both write. Without a unique key, a lock or a refusal, nothing prevents the two commits, and the day is doubled. The argument does not depend on how the program decides, only on its being unable to tell "I am alone" from "the other one has not written yet".
:::

::: exercicio 6. Qualifying level: the mark that has already become a grant
A fictional university finds out in August that the average of 2,300 students, used in January to award 400 grants, was calculated without the summer courses. The right calculation would change 37 grants: 37 people would come in, and 37 would go out. Seven months of grants have already been paid. The registry wants to "correct the system". The legal office asks that nothing change until its opinion is ready. The student representatives have heard about it.

Write one page: what is redone, what is not, in what order you speak to whom, and what number would change your mind.
:::
::: solucao
**One defensible answer.** Keep January's version unaltered, with the rule and the input of the time, because it is the proof of what was decided. Calculate the right version in a separate place, checked by another person and with a sample redone by hand. Do not publish the list of the 37 pairs before the decision, and do not hide that the error exists. The decision about the people belongs to the university, with the legal office, and not to whoever repairs the table. A proposal for the table: award the 37 new grants and do not take the old ones from those who received them in good faith, with the cost beside it.

**Another defensible answer.** Apply the right list from now on, with notice and a time limit, and nothing backwards. It costs less and takes the income of 37 people in the middle of the year for an error that was not theirs.

**Marking, from 0 to 10.** Separates the data from the decision taken with it (2). Preserves the old version (2). Describes an independent proof (1). Says who decides on the grants, and that there is a legal question (2). Thinks of the 74 people, and not only of the 37 who lost out (1). Gives early notice, without a list of names (1). Says the number that would change the choice, for example the cost of the 37 grants or the total falling from 37 to 2 after the check (1).
:::

## A research plan that fits in a month
**Question.** How many numbers already read by someone changed afterwards, in your organisation, and how often was there a notice?

**Data.** A daily copy of the ten most viewed indicators, for four weeks. For each one, the values of all the past days, and not only today's.

**Method.** Compare the same date in different copies. Count changes, their size and the age of the day that changed. Look for the matching notice. Classify each change as late data, error or new rule, with two people classifying separately.

**Threats.** Four weeks may not include a closing. People who know about the study may start giving more notices. And a list of changes without notice becomes an accusation if it goes out with names: publish by indicator, and not by person.

**What would change your mind.** If nearly all the changes fall in the first three days, a "preliminary" label for three days solves almost everything, and a revision process would be dead weight.

# lembrar
## What is firm, what was measured and what is a choice
- **Proved, with the assumptions in view.** Swapping a period is idempotent when the output fits it. Separate periods commute if nobody reads the target. The reach of a repair is, at most, the sum of the windows. Without a key, a lock or a refusal, two runs can double an empty day.
- **Measured by us.** PostgreSQL 18.7 with factory settings doubled the day in both situations. DuckDB 2.0.1 doubled only the empty day. delta-rs 1.7.0 refused the second write in both, and also refused the row outside the predicate. They are our versions and our tests, with two participants; your settings may answer differently.
- **Choice.** Until when a number is preliminary, what is never altered, and from what amount people are told.

How far we read: of the 11 works in this lesson, only the one from 2000, on resuming loads, was read in the abstract alone. Of the British study, the Évora dissertation and the paper on idempotence we read parts, and the note on each says which. Helland's paper, cited in the first pass's sources, refused automatic reading, and so it supports nothing in this long text.

## The debate: may the past change?
::: debate One number only, or one number for each date?
**One only, always the best that is known.** Whoever reads wants today's truth. Two versions confuse, and the wrong one keeps circulating. It is the logic of routine revision: the new number replaces the old one, which ceases to be valid [@ibge2018, p. 10].

**One for each release date.** Whoever decided in April decided with April's number. Without it, the decision cannot be judged nor the signature defended. In contracts, the certainty of those who signed weighs more than exactness, and the index is not revised [@ibge2018, p. 17].

The two live together in the same office, for numbers with different uses. The useful question stops being "which is the right one?" and becomes: **has anyone signed, paid or been assessed on the strength of it?** If so, keep the version. What to do with a company's published accounts has a standard of its own, and calls for an accountant; the start is in [aula:scd].
:::

## Open problems
::: aberto Proving that the reach is complete
The theorem on windows assumes that you know the windows. In a company, they are scattered over the queries of several teams, and somebody may have read the table into a spreadsheet. **Question:** what share of a table's consumers appears in the automatic lineage? **Method:** compare the tool's graph with a month's query log. **Threat:** the annual report does not appear in a month. **It would change the conclusion:** high and stable coverage, checked by someone who tried to find a case outside it. The subject continues in [aula:catalogo].
:::
::: aberto Does explaining the change alter the trust of those who lost out?
The British experiment asks readers of a news item, for whom the number does not touch their pocket [@galvao2019]. Jandira lost 480 reais. **Question:** does the same notice work for those who lose by the correction? **Method:** two wordings of the same notice, allocated at random among sites, with a question on trust afterwards. **Threat:** sites talk to each other. **It would change the conclusion:** if trust falls equally in both, the text matters less than settling the money.
:::

## For Monday
1. What happens if two people run the same fix right now?
2. Does our swap refuse a row that falls outside the period?
3. Which auxiliary tables do we read "as they are today" when we redo the past?
4. Which of our indicators has a running total somewhere along the way?
5. What was the last number that changed after being read, and who gave notice?

To go on, read IBGE's revision policy, in Portuguese, which has few pages and works as a mould for your own. Then try the two-person test on your database, on an empty day. The 5 minutes it takes are worth the lesson.
