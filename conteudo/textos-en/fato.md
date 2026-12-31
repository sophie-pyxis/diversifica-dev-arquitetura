# ideia
## Three tables keep three relationships with time
The short part gave an example of each kind. Here they get a definition, because the difference isn't in the columns. It lies in *when* a row is born.

::: definicao Transaction, periodic snapshot and accumulating snapshot
Consider a process observed over time.
- In a **transaction** table, the row is an event at an instant $t$. It is born when something happens and doesn't change afterwards.
- In a **periodic snapshot**, the row is a pair (thing, period), and keeps how the thing stood at the end of the period or what added up during it. It is born when the clock says so, whether or not anything happened.
- In an **accumulating snapshot**, the row is one run of the process, from start to finish. It is born at the first milestone and is changed at each milestone after that.
:::

| | Transaction | Periodic snapshot | Accumulating snapshot |
|---|---|---|---|
| What creates the row | an event in the world | the calendar | the start of the process |
| Does the row change? | no | no | yes, at each step |
| What it means to have no row | nothing happened, or the load failed | the load failed | the process hasn't started |
| Natural question | what happened? | how did it stand? | how long did it take? |

The third line of the table is the one people forget most. Silence means different things in each. That is why the Kimball Group describes the periodic snapshot as uniformly dense: you insert the row even in a quiet period, with zero or null [@kimballperiodica]. And it describes the transaction table as dense or sparse, because there is a row only if there was a measurement [@kimballtransacao].

People who formalise it reach the same place by another route. Karayannidis classifies tables by the shape of the identifier. An event is "thing and instant". A snapshot is the complete set at one instant, and the extra condition he demands of it is precisely **coverage**: everything present in every snapshot [@karayannidis2026, p. 22-24]. He warns that this condition can't be deduced from the columns: it is declared, and it is the load that keeps it [@karayannidis2026, p. 25].

## Accounting already separated stock from flow
Economists have used the same division for a long time. The System of National Accounts, the international standard behind the calculation of GDP, calls a position at an instant a **stock**, and notes that it results from the build-up of earlier transactions and other flows [@sna2008, p. 39]. We read the 2008 edition.

The word "other" deserves attention. The standard doesn't say that the stock is the sum of the transactions. It says that more things change the stock, such as a loss in a disaster or a change in prices. Anyone who builds a snapshot and a transaction table finds the same residual. At the station in the short part, it is the bikes the team moves by van and nobody records.

That separates two species of periodic snapshot, which manuals sometimes put under the same name:

| Species | Example | Does it add up over time? |
|---|---|---|
| Snapshot of a **level** | bikes docked at night; balance at the end of the day | no |
| Snapshot of a **period total** | hires in the day; sales in the month | yes |

The Kimball Group's text speaks of a row that *summarises many events in the period* [@kimballperiodica], which is the second species. The field's most famous example, the balance, belongs to the first. The two can live in the same row, at the same grain. Each column has to say which species it is.

## From the flow comes the stock, and from the stock only the difference
::: teorema Adding and subtracting undo each other
Let $S_t$ be the level at the end of day $t$ and $F_t$ the sum of everything that changed the level during day $t$. Then
$$ S_t = S_0 + \sum_{i=1}^{t} F_i \qquad\text{and}\qquad F_t = S_t - S_{t-1} $$
From $S_0$ and the flows you get the whole series of snapshots. From the series of snapshots you get each day's net sum, and nothing beyond it.
:::
::: demonstracao
The second equality is the definition of $F_t$. Adding it from 1 to $t$, the middle terms cancel and $S_t - S_0$ is left, which is the first. For the last sentence, note that two days with the same $F_t$, one with 5 arrivals and 5 departures and another with no movement, produce the same snapshot.
:::

Budiu and colleagues built on this idea a theory for keeping queries up to date. They call the two operations integration and differentiation, say that one is the inverse of the other and write the transaction as the difference between two snapshots of the database [@budiu2023, p. 1]. Their theory holds for whole tables, and not only for numbers.

```sql rodar
CREATE TABLE movement AS SELECT * FROM (VALUES
  (1, 4), (2, -2), (4, 3), (4, -3), (5, -1)) AS t(day, change);

WITH flow AS (
  SELECT d.day, count(m.day) AS events,
         coalesce(sum(m.change), 0) AS net
  FROM range(1, 6) AS d(day)
  LEFT JOIN movement AS m ON m.day = d.day
  GROUP BY d.day)
SELECT day, events, net,
       10 + sum(net) OVER (ORDER BY day) AS snapshot
FROM flow ORDER BY day;
```

Compare days 3 and 4. The snapshot is the same, 12, and the net is zero on both. On day 3, nobody came to the station. On day 4, three bikes left and three arrived. If you only have the snapshot, you can't tell an empty square from a square full of people.

## There are facts without a number and facts with an expiry date
**A fact with no measure.** A class attended has no amount to add up. It still deserves a row: student, class, day. The Kimball Group calls this table *factless*, and shows its best use, which is finding what did **not** happen [@kimballsemfato]. There are two tables: one with the possibilities and one with what took place. The answer is the difference.

```sql rodar
CREATE TABLE enrolled AS SELECT * FROM (VALUES
  ('Ana', 'guitar'), ('Bia', 'guitar'), ('Caio', 'singing'))
  AS t(person, class);
CREATE TABLE attended AS SELECT * FROM (VALUES
  ('Ana', 'guitar', 1), ('Caio', 'singing', 1),
  ('Ana', 'guitar', 2), ('Bia', 'guitar', 2)) AS t(person, class, week);

SELECT s.week, i.person AS absent
FROM enrolled AS i CROSS JOIN range(1, 3) AS s(week)
ANTI JOIN attended AS p
  ON p.person = i.person AND p.week = s.week
ORDER BY 1, 2;
```

**A fact with a period.** When the level changes little, the daily snapshot writes the same thing hundreds of times. The Kimball Group accepts, for isolated cases, a row with start and end dates [@kimballperiodo]. It is the technique from [aula:scd] applied to a measure. "Watch it run" works out how much it saves.

## Neighbours the three are confused with
- **The database's change log.** It says that a table's row changed, and not what happened in the business. See [aula:cdc].
- **An event topic.** It is a way of transporting transactions, with a date on which they vanish. See [aula:logkafka].
- **A dbt snapshot.** It keeps versions of a row that changes, and has the name of a snapshot without being a picture of everything. See [aula:snapshot].
- **An old version of the table.** Going back in time returns what the table used to say, and that lasts as long as the old files do. See [aula:viagem].

# imagine
## The gate, the camera and the card, and who looks after each
The scene gets the division right: happened, stood, took. It misleads on three points.

**The gate doesn't see everything.** It notes whoever takes a bike. A bike the van carries to another square doesn't go through it. The camera, at night, shows one fewer. When the two disagree, the first idea is that one is broken. Often both work and a third record is missing.

**The camera has a time.** It takes its picture at night, with the docks quiet. At 8 am, the station may have had no bikes at all. Whoever chooses the hour of the photo chooses what it hides.

**The card has an owner.** The gate and the camera are machines. The card is filled in by people with deadlines. The exit date is written by the person who is held to it. "Break it on purpose" shows where that leads, without anyone needing to lie.

# preveja
## A level accepts four summaries, and they answer different questions
A workshop owes its supplier 900 for almost the whole month. On day 29, it pays 800. The monthly report carries a single number. Which one?

```sql rodar
CREATE TABLE balance AS
SELECT day, CASE WHEN day <= 28 THEN 900 ELSE 100 END AS owed
FROM range(1, 31) AS t(day);

SELECT sum(owed) AS total,
       round(avg(owed)) AS mean,
       max(owed) AS highest,
       max(owed) FILTER (WHERE day = 30) AS latest
FROM balance;
```

| Summary | Value | What it is good for |
|---|---|---|
| latest | 100 | saying how much is owed now |
| mean | 847 | working out interest, setting a limit |
| highest | 900 | knowing how much the till had to bear |
| sum | 25,400 | nothing, on its own |

The latest is the one people ask for, and the one that depends most on the date. Whoever shows only the end of the month can pay on day 29 and look free of debt all year. There is no need to assume bad faith: perhaps the customers are paid on day 28. Show the mean beside the latest, and the question comes up by itself.

The sum looks useless, and it is half of a good calculation. It is 25,400 "pounds times days". Divided by the 30 days, it becomes the mean.

::: teorema The right average is weighted by time
If the level is $s_i$ for $d_i$ days, the average over time is
$$ \frac{\sum_i s_i\, d_i}{\sum_i d_i} $$
It matches the average of the snapshots when there is exactly one snapshot per day. If the snapshots are unevenly spaced, their plain average gives too much weight to stretches with many snapshots.
:::
::: demonstracao
With one snapshot per day, the value $s_i$ appears $d_i$ times. The sum of the snapshots is $\sum_i s_i d_i$, and their number is $\sum_i d_i$. With uneven spacing, the value $s_i$ appears $n_i$ times, and the average of the snapshots is $\sum_i s_i n_i / \sum_i n_i$, which matches the average over time for all values only if $n_i$ is proportional to $d_i$.
:::

The practical case: the system takes a snapshot every working day and skips the weekend. Friday's balance ought to weigh three days, and weighs one.

## Additive, semi-additive and non-additive: the question is "along what?"
The Kimball Group sorts measures into three: those that add across any dimension, those that add across some, like a balance, and those that don't add, like a ratio. For these last ones, it tells you to store the numerator and the denominator [@kimballaditiva]. Horner, Song and Chen proposed, in 2004, a more detailed classification and asked for it to be kept as metadata, so as to stop the wrong query before it runs [@horner2004]. We read the abstract.

Simon and colleagues give an example that helps you predict. The population of several cities adds up within one year, and not across years, because the same residents would be counted again. The cities' unemployment rate neither adds nor has a plain average in any direction [@simon2021, p. 2].

Before you write `sum`, ask two things about the column:
1. **If I look at the same place tomorrow, might I find the same things?** If so, it doesn't add over time.
2. **Is it already the result of a division?** If so, look for the two parts.

Bikes docked: yes and no. Hires in the day: no and no. Occupancy as a percentage: yes and yes. Why the average of averages goes wrong is the subject of [aula:groupby], and publishing the rule in a single place, of [aula:semantica].

# rodar
## The three tables measure the same area
The three answers look independent. When no record is lost, they are tied to one another by an equality.

::: teorema The sum that links the three
Take a period that starts and ends with the workshop empty. A repair that comes in on day $a$ and leaves on day $b$ appears in the snapshots of days $a, a+1, \dots, b-1$. Then
$$ \underbrace{\sum_{t} S_t}_{\text{snapshots}} \;=\; \underbrace{\sum_{k} (b_k - a_k)}_{\text{cards}} \;=\; \underbrace{\sum_{\text{exits}} t \;-\; \sum_{\text{entries}} t}_{\text{transactions}} $$
:::
::: demonstracao
Draw a grid with one row per repair and one column per day. Fill a cell when the repair is in the workshop that night. Adding by column gives the snapshots. Adding by row gives the length of each card. The filled cells are the same. The last equality is the sum of the lengths with the exit days and entry days kept apart.
:::

```sql rodar
CREATE TABLE card AS SELECT * FROM (VALUES
  (1, 1, 4), (2, 2, 7), (3, 2, 3), (4, 5, 8))
  AS t(repair, received, returned);
CREATE TABLE event AS
  SELECT repair, received AS day, 1 AS change FROM card
  UNION ALL SELECT repair, returned, -1 FROM card;
CREATE TABLE snapshot AS
  SELECT d.day, coalesce(sum(t.change), 0) AS in_workshop
  FROM range(1, 9) AS d(day)
  LEFT JOIN event AS t ON t.day <= d.day GROUP BY d.day;

SELECT string_agg(in_workshop::INT, ' ' ORDER BY day) AS snapshots
FROM snapshot;
SELECT (SELECT sum(in_workshop) FROM snapshot) AS by_snapshots,
       (SELECT sum(returned - received) FROM card) AS by_cards,
       (SELECT -sum(day * change) FROM event)
         AS by_transactions;
```

```svg alt="Grid with four repairs and eight days. The filled cells add up to 3, 5, 1 and 3 by row and to 1, 3, 2, 1, 2, 2, 1 and 0 by column; both totals are 12" legenda="Each filled cell is one repair in the workshop on one night. Add across and you get the cards. Add down and you get the snapshots. The cells are the same, and so is the total."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="12" y="22" fill="#a9b7c6" font-size="15" text-anchor="start">repair</text><text x="388" y="22" fill="#facc15" font-size="15" text-anchor="end">days in the workshop</text><text x="24" y="56" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">1</text><rect x="44" y="34" width="33" height="30" rx="4" fill="#6aaeff"/><rect x="81" y="34" width="33" height="30" rx="4" fill="#6aaeff"/><rect x="118" y="34" width="33" height="30" rx="4" fill="#6aaeff"/><rect x="155" y="34" width="33" height="30" rx="4" fill="#17202c"/><rect x="192" y="34" width="33" height="30" rx="4" fill="#17202c"/><rect x="229" y="34" width="33" height="30" rx="4" fill="#17202c"/><rect x="266" y="34" width="33" height="30" rx="4" fill="#17202c"/><rect x="303" y="34" width="33" height="30" rx="4" fill="#17202c"/><text x="366" y="56" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">3</text><text x="24" y="92" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2</text><rect x="44" y="70" width="33" height="30" rx="4" fill="#17202c"/><rect x="81" y="70" width="33" height="30" rx="4" fill="#34d399"/><rect x="118" y="70" width="33" height="30" rx="4" fill="#34d399"/><rect x="155" y="70" width="33" height="30" rx="4" fill="#34d399"/><rect x="192" y="70" width="33" height="30" rx="4" fill="#34d399"/><rect x="229" y="70" width="33" height="30" rx="4" fill="#34d399"/><rect x="266" y="70" width="33" height="30" rx="4" fill="#17202c"/><rect x="303" y="70" width="33" height="30" rx="4" fill="#17202c"/><text x="366" y="92" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">5</text><text x="24" y="128" fill="#c084fc" font-size="16" text-anchor="middle" font-weight="700">3</text><rect x="44" y="106" width="33" height="30" rx="4" fill="#17202c"/><rect x="81" y="106" width="33" height="30" rx="4" fill="#c084fc"/><rect x="118" y="106" width="33" height="30" rx="4" fill="#17202c"/><rect x="155" y="106" width="33" height="30" rx="4" fill="#17202c"/><rect x="192" y="106" width="33" height="30" rx="4" fill="#17202c"/><rect x="229" y="106" width="33" height="30" rx="4" fill="#17202c"/><rect x="266" y="106" width="33" height="30" rx="4" fill="#17202c"/><rect x="303" y="106" width="33" height="30" rx="4" fill="#17202c"/><text x="366" y="128" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">1</text><text x="24" y="164" fill="#f472b6" font-size="16" text-anchor="middle" font-weight="700">4</text><rect x="44" y="142" width="33" height="30" rx="4" fill="#17202c"/><rect x="81" y="142" width="33" height="30" rx="4" fill="#17202c"/><rect x="118" y="142" width="33" height="30" rx="4" fill="#17202c"/><rect x="155" y="142" width="33" height="30" rx="4" fill="#17202c"/><rect x="192" y="142" width="33" height="30" rx="4" fill="#f472b6"/><rect x="229" y="142" width="33" height="30" rx="4" fill="#f472b6"/><rect x="266" y="142" width="33" height="30" rx="4" fill="#f472b6"/><rect x="303" y="142" width="33" height="30" rx="4" fill="#17202c"/><text x="366" y="164" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">3</text><path d="M44 184H338" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="60" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">1</text><text x="97" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">3</text><text x="134" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">2</text><text x="171" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">1</text><text x="208" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">2</text><text x="245" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">2</text><text x="282" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">1</text><text x="319" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">0</text><text x="366" y="206" fill="#34d399" font-size="18" text-anchor="middle" font-weight="700">12</text><text x="190" y="232" fill="#e6edf3" font-size="15" text-anchor="middle">night snapshot</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M60 190H350"/></circle></svg>
```

Twelve, by all three routes. Divide the 12 by the eight days and you have the average number of bikes in the workshop, 1.5. Divide by the four repairs and you have the average length, 3 days. The ratio between the two is the rate of arrival, half a repair per day. It is Little's law, which the lesson [aula:little] proves even when the period doesn't start empty. Little and Graves show that, with the period empty at both ends and nobody lost along the way, the equality is exact, whatever the traffic [@littlegraves2008, p. 8-12 of the PDF].

For the person who looks after the tables, it is a **reconciliation test** that hardly anyone writes. Three loads, from three systems, have to give the same number. If they don't, one of them has lost something. And the difference, in "bikes times days", gives an idea of the size of the loss.

## What the snapshot missed has a minimum size
::: teorema Movement hidden between two snapshots
Between two consecutive snapshots, at levels $S$ and $S'$, there were $e$ entries and $s$ exits, of one unit each. Then the number of events is
$$ e + s = |S' - S| + 2\min(e, s) $$
It is at least $|S' - S|$, and what is missing from the total is always even.
:::
::: demonstracao
Since $S' - S = e - s$, we have $|S' - S| = \max(e, s) - \min(e, s)$. Add $2\min(e, s)$ to both sides: that gives $\max(e, s) + \min(e, s)$, which is $e + s$.
:::

Each hire offset by a return vanishes as a pair. The further apart the snapshots, the more pairs fit in the gap. The program draws 720 events, entries or exits with equal chance, and counts how many can be deduced from the snapshots.

```python rodar
from random import Random


def seen(per_snapshot, events=720):
    rng = Random(8)
    level = photo = total = 0
    for n in range(1, events + 1):
        level += rng.choice((1, -1))
        if n % per_snapshot == 0:
            total += abs(level - photo)
            photo = level
    return total


for gap in (1, 4, 24, 120):
    v = seen(gap)
    print(f"{gap:>3} per snapshot: {v:>3} of 720, {v / 720:.0%}")
```

```svg alt="Bars showing the share of movement visible in the snapshots: 100% with one snapshot per event, 38% with four, 17% with 24 and 3% with 120" legenda="Result of the program above, with 720 randomly drawn events. The further apart the snapshots, the more arrivals and departures cancel out without leaving a mark."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="200" y="24" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">how much movement the snapshot notices</text><path d="M20 196H380" stroke="#a9b7c6" stroke-width="2" fill="none"/><rect x="32" y="61.0" width="66" height="135.0" rx="4" fill="#34d399"/><text x="65" y="53.0" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">100%</text><text x="65" y="218" fill="#e6edf3" font-size="16" text-anchor="middle">1</text><rect x="120" y="144.7" width="66" height="51.300000000000004" rx="4" fill="#6aaeff"/><text x="153" y="136.7" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">38%</text><text x="153" y="218" fill="#e6edf3" font-size="16" text-anchor="middle">4</text><rect x="208" y="173.05" width="66" height="22.950000000000003" rx="4" fill="#facc15"/><text x="241" y="165.05" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">17%</text><text x="241" y="218" fill="#e6edf3" font-size="16" text-anchor="middle">24</text><rect x="296" y="191.95" width="66" height="4.050000000000001" rx="4" fill="#fb8b8b"/><text x="329" y="183.95" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">3%</text><text x="329" y="218" fill="#e6edf3" font-size="16" text-anchor="middle">120</text><text x="200" y="242" fill="#a9b7c6" font-size="15" text-anchor="middle">events between two snapshots</text></svg>
```

With 24 events between snapshots, less than a fifth of the movement is left. With 120, 3%. These figures come from a draw with no trend. At a station that only empties in the morning, the midday snapshot sees nearly everything. The shape of the loss depends on the process, and the direction doesn't: a snapshot never sees extra movement.

## How many rows each table costs
Count before you create. For $C$ things over $D$ days, with $m$ changes per thing in the period:

| Table | Rows |
|---|---|
| Transaction | one per event |
| Daily snapshot | $C \times D$, with or without movement |
| Row with start and end dates | about $C \times (m + 1)$ |

```sql rodar
CREATE TABLE snapshot AS
SELECT c AS account, d AS day,
       100 * c + 10 * (d // (20 * c)) AS balance
FROM range(1, 6) AS a(c), range(1, 366) AS b(d);

WITH marked AS (
  SELECT *, balance IS DISTINCT FROM lag(balance) OVER (
    PARTITION BY account ORDER BY day) AS changed
  FROM snapshot)
SELECT count(*) AS snapshot_rows,
       count(*) FILTER (WHERE changed) AS rows_with_period
FROM marked;
```

Here, 1,825 rows become 45. The snapshot only loses badly when the level changes little. If the account changes every day, the row with a period saves nothing and complicates the query as well: "how much was there on day 10?" becomes a search by interval, and "how much was there on each day?" asks you to rebuild the snapshot. In columnar files, repeated values compress well, and the difference on disk shrinks; see [aula:colunar]. Count rows to estimate, and measure bytes to decide.

# linhas
## Lines 1 and 2: a transaction is corrected by another transaction
The short part warns that updating a transaction erases what happened. It remains to say what to do when it was recorded wrongly.

Helland sums up the practice with an image from accounting: bookkeepers don't use erasers. The wrong entry stays, and another goes in to correct it [@helland2015, p. 1]. That makes two extra rows: one that undoes and one that redoes.

The gain appears when there are **two dates**: the date of the event and the date on which the table found out.

```sql rodar
CREATE TABLE sale AS SELECT * FROM (VALUES
  (1, 1, 1, 100), (2, 2, 2, 80),
  (3, 1, 4, 30),
  (4, 2, 5, -80), (5, 2, 5, 60)
) AS t(entry, happened, known, amount);

SELECT f.closed AS report_of_day, happened AS day,
       sum(amount) AS total
FROM sale JOIN (VALUES (2), (5)) AS f(closed)
  ON known <= f.closed
GROUP BY ALL ORDER BY 1, 2;
```

Entry 3 is a sale from day 1 that only arrived on day 4. Entries 4 and 5 swap 80 for 60. The report taken on day 2 said 100 and 80. The one from day 5 says 130 and 60. Both can be rebuilt today, from the same table, and the difference between them has an explanation row by row. With an `UPDATE`, the first report would become a number that nobody can reproduce.

Research on temporal databases calls the two dates **valid time**, when the fact held in the world, and **transaction time**, when it was recorded. Jensen, Soo and Snodgrass treat them as two independent axes [@jensen2000, ch. 6]. The lessons [aula:sourcing] and [aula:saldoreal] show the same idea in a ledger.

A sale that arrives late brings one more precaution. The Kimball Group points out that it should link to the version of the dimension that applied on the day it happened, and not to the current one [@kimballtardio]. If the shop changed region on day 3, the sale from day 1 belongs to the old region.

## Lines 4 to 7: the snapshot promises that everyone is in it
The daily sum only holds if every station is in every snapshot. A missing row gives no error. It gives a smaller number.

```sql rodar
CREATE TABLE snapshot AS SELECT * FROM (VALUES
  (1, 'North', 10), (1, 'South', 6), (2, 'North', 8),
  (3, 'North', 9), (3, 'South', 0)) AS t(day, station, bikes);

SELECT day, sum(bikes) AS docked
FROM snapshot GROUP BY day ORDER BY day;

SELECT d.day, e.station, f.bikes,
       CASE WHEN f.day IS NULL THEN 'row missing'
            WHEN f.bikes = 0 THEN 'docks empty'
            ELSE 'normal' END AS reading
FROM range(1, 4) AS d(day)
CROSS JOIN (SELECT DISTINCT station FROM snapshot) AS e
LEFT JOIN snapshot AS f ON f.day = d.day AND f.station = e.station
WHERE f.day IS NULL OR f.bikes = 0
ORDER BY 1, 2;
```

The first query shows 16, 8 and 9, and it looks as if day 2 was the worst. On day 2, the South camera failed. It is day 3 that had truly empty docks. Write the zero, and let absence mean one thing only: the load failed.

The list of stations in the example comes from the snapshot itself, which has a hole in it: a station that never appeared is missed by nobody. In production, the list comes from the register.

## Lines 9 to 11: the card needs a process that moves forward
The accumulating snapshot has one date column for each milestone. The Kimball Group recommends it for processes with a defined start, predictable steps and a defined end [@kimballacumulada]. The three conditions are limits.

**The durations don't need a column each.** With $n$ milestones there are $n(n-1)/2$ possible intervals. The Kimball Group suggests storing only each milestone's lag from the first, because any other comes out by subtraction [@kimballatraso]. It works for a reason one line long: $t_j - t_i = (t_j - t_1) - (t_i - t_1)$. With 10 milestones, 9 columns give all 45 intervals. The caveat is the calendar. In working days, the subtraction only holds if every lag counts by the same rule.

**If the process goes back, the column is overwritten.** Part arrived, assembled, tested, failed, assembled again. The `assembled` column holds a single date. Which one? The first tells when it started, the last tells when it worked, and both hide that there was a return. The honest minimum is to store the first, the last and **how many times**. If the returns matter, the card alone won't do: the transaction table, with one row per pass, comes first, and the card is worked out from it.

**The row forgets who it was.** Yesterday repair 2 was open. Today the row has an exit date, and nowhere says how the table looked yesterday. Anyone who wants to rebuild yesterday's report needs the transactions, or a copy.

## The average of the finished ones favours the quick
The exercise in the short part works out the average of the finished repairs. With the workshop running, that average has a defect that doesn't show in the result.

::: teorema Whoever has finished by today is quicker
Entries arrive at a constant rate from day 0, with lengths that don't depend on the day. The average length of those finished by day $T$ is never greater than the true average, and it is smaller if the lengths vary and some may not fit within the period.
:::
::: demonstracao
A repair of length $w$ appears among the finished ones if it came in by day $T - w$. The number of entries in that stretch is proportional to $p(w) = \max(T - w, 0)$. The observed average is $E[W\,p(W)] / E[p(W)]$, and its difference from the true average is $\operatorname{cov}(W, p(W)) / E[p(W)]$. Since $p$ only goes down as $w$ goes up, the covariance is not positive. It is negative when $W$ varies over a stretch where $p$ really does go down.
:::

```sql rodar
CREATE TABLE card AS
SELECT d AS received, d + takes AS returned
FROM range(1, 61) AS a(d), (VALUES (3), (20)) AS b(takes);

SELECT today,
  count(*) FILTER (WHERE returned <= today) AS finished,
  round(avg(returned - received)
    FILTER (WHERE returned <= today), 1) AS mean_of_finished,
  count(*) FILTER (WHERE returned > today) AS open
FROM card, (VALUES (10), (21), (30), (60)) AS h(today)
WHERE received <= today GROUP BY today ORDER BY today;

SELECT avg(returned - received) AS mean_by_cohort,
       count(*) FILTER (WHERE returned > 60) AS open
FROM card WHERE received <= 40;
```

Every day one repair of 3 days and one of 20 come in. The true average is 11.5. On day 10, the table swears it is 3. On day 30, 7.6. On day 60, 10. Someone watching the dashboard would see the workshop "get worse" for two months, with nothing having changed.

The fix is to group by **entry date**, and to publish only cohorts old enough for everyone to have left. The second query does that with whoever came in by day 40, and gets it right: 11.5, with none open. The price is that the news arrives late. The age of the open ones, which arrives on time and tells another story, is in [aula:littleproc].

# quebre
## Adding snapshots already has a fix; three loads that disagree don't
The mistake in the short part, adding up nights, goes away once the person understands what a level is. The defect that persists is another: each table is right on the inside, and together they don't add up.

England's health service publishes the three views of its waiting list: who joined in the month, who completed the pathway and how many were waiting at the end of the month. The list at the start, plus entries, minus exits, ought to give the list at the end. It doesn't. The residual is called **unreported removals**, and since 2021 it has amounted to 14% of all removals [@nhse2026, summary]. Its size and the public discussion are in [aula:littleproc].

What matters here is one of the causes, because it is a table design. The note explains that each hospital can only report exits that happened within the month itself. When it discovers, in May, a case that ended in February, it takes the person off the May list. The February exit doesn't enter the May count, and the note says that these removals are lost to reporting [@nhse2026, background]. There is an optional revision every six months, for those who wish to correct the old figures.

Translate that into this lesson's vocabulary. **The late fact enters the stock and doesn't enter the flow.** May's snapshot was corrected. February's transaction will only be written if somebody goes back to do it. With the two dates from the previous part, the event's and the record's, the exit would fit: it happened in February, we found out in May. The reading is this lesson's. The note lists other causes, such as duplicate records and a change of system, that no date column will solve.

The lesson holds for any trio of tables. Publish the residual, with its name, beside the other three. A residual that somebody follows is a measure of quality. A residual that only one analyst has seen is a rumour.

## Five designs that look good
| Design | Why it appeals | Where it fails |
|---|---|---|
| Updating the transaction to "correct" it | the table stays clean | yesterday's report ceases to exist |
| A snapshot of changes only, called a snapshot | saves rows | the day's sum shrinks in silence |
| A card for a process that goes round again | one row per case | the second pass erases the first |
| Average of those finished in the month | ready at once | favours whoever was quick |
| Snapshot level and day total in one `quantity` column | fewer columns | half the rows add over time and the other half don't |

The second can be mended: call the table "level changes" and offer a view that fills in the days. The fifth can't. Separate the columns.

## The date that was written again
The farm machinery hire company, the people and the numbers in this scene are fictitious.

Ruth looks after the repair cards. Osvaldo runs the workshop, and his target is to return each machine within 3 days, on average. The dashboard showed 2.5. Celina deals with the farmers and brought another story: one of them had spent almost two weeks with the combine harvester going back and forth.

The table has six rows in March. Machine M1 appears three times.

```sql rodar
CREATE TABLE visit AS SELECT * FROM (VALUES
  ('M1', 1, 3), ('M1', 5, 9), ('M1', 11, 14),
  ('M2', 2, 4), ('M3', 6, 8), ('M4', 3, 5)
) AS t(machine, received, returned);

SELECT count(*) AS visits, avg(returned - received) AS days_per_visit
FROM visit;

WITH v AS (
  SELECT *, received - lag(returned) OVER (
    PARTITION BY machine ORDER BY received) AS gap
  FROM visit),
p AS (
  SELECT *, count(*) FILTER (WHERE gap IS NULL
      OR gap > 7) OVER (
    PARTITION BY machine ORDER BY received) AS problem FROM v),
problems AS (
  SELECT machine, problem, max(returned) - min(received) AS days
  FROM p GROUP BY ALL)
SELECT count(*) AS problems, max(days) AS longest,
       avg(days) AS days_per_problem FROM problems;
```

Per visit to the workshop, 2.5 days. Per problem for the farmer, counting a return within seven days as the same problem, 4.75. The longest took 13. Both calculations read the same six rows.

Celina said the workshop "opened a new card to reset the clock". Osvaldo replied that the second visit was because of a belt, and the first had been the engine: "that's two repairs, and I did them both". He had the job sheets. She had the farmer's phone number. They were both telling the truth.

Ruth proposed that somebody define, in writing, when a repair **ends**. At that point nobody wanted to. Osvaldo said it was a matter for customer service. Celina said it was a matter for the workshop. Both suggested that Ruth decide, "since the table's yours". It was the most dangerous invitation of the week. Whoever picks the rule alone, inside the query, becomes the person who changed the workshop's bonus.

```svg alt="Two timelines for machine M1. The workshop one has three stretches, of 2, 4 and 3 days. The farmer one is a single band of 13 days" legenda="The same machine, the same days. Above, the clock stops at each exit. Below, it stops only when the machine no longer comes back."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="24" y="26" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">the workshop's clock</text><rect x="24" y="38" width="54" height="38" rx="5" fill="#6aaeff"/><text x="51.0" y="63" fill="#14181d" font-size="15" text-anchor="middle" font-weight="700">2 days</text><rect x="132" y="38" width="108" height="38" rx="5" fill="#6aaeff"/><text x="186.0" y="63" fill="#14181d" font-size="15" text-anchor="middle" font-weight="700">4 days</text><rect x="294" y="38" width="81" height="38" rx="5" fill="#6aaeff"/><text x="334.5" y="63" fill="#14181d" font-size="15" text-anchor="middle" font-weight="700">3 days</text><text x="200" y="98" fill="#a9b7c6" font-size="15" text-anchor="middle">9 days on the bench, in three visits</text><text x="24" y="134" fill="#f472b6" font-size="16" text-anchor="start" font-weight="700">the farmer's clock</text><rect x="24" y="146" width="351" height="38" rx="5" fill="#f472b6"/><text x="200" y="171" fill="#14181d" font-size="16" text-anchor="middle" font-weight="700">13 days</text><path d="M24 204H375" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="24" y="226" fill="#a9b7c6" font-size="15" text-anchor="start">day 1</text><text x="375" y="226" fill="#a9b7c6" font-size="15" text-anchor="end">day 14</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M24 204H375"/></circle></svg>
```

She took three routes to Anselmo, who runs the company:

| Route | Who is better off | What is lost |
|---|---|---|
| One row per problem, and the old one goes | Celina and the farmers | Osvaldo's team goes from 2.5 to 4.75 overnight, with a bonus riding on it |
| One row per visit, as it stands | Osvaldo | the farmer with 13 days still exists in no number at all |
| Both, with different names and an owner for each | both sides recognise themselves | Anselmo now has two numbers to explain, and somebody has to judge what "the same problem" is |

They settled on the third. **Days in the workshop** belongs to Osvaldo, one row per visit. **Days until solved** belongs to Celina, one row per problem. What links a return to the earlier visit is the farmer's complaint, copied down as it was spoken, and not the part that was changed. Once a month, the two of them reread ten randomly drawn cases together and alter the link when they disagree with it. Entries are now added, and never overwritten.

The choice had a cost. The quarter's bonus was paid under the old rule, because nobody changes the ruler for a race already run, and Celina thought that unfair to the people left without a machine. Osvaldo spent three months explaining why the new number was worse although the workshop was the same. And the history before March couldn't be rebuilt: in some cases the exit date had been overwritten, and the first date no longer existed.

### Not every adjusted clock is a trick
Gwyn Bevan and Richard Hamblin studied the British target of reaching the most serious emergencies within 8 minutes. They found both sides of this scene. In practice, services started the clock at different moments [@bevan2008, section 3.4]. A new analysis of the data found times "corrected" by hand in around a third of England's services. The same passage judges that the most glaring corrections would explain at most 6 points of the result, against an improvement of up to 20 [@bevan2008, section 3.5]. There were tidied clocks **and** faster ambulances.

Steven Kelman and John Friedman looked for distortions in another English target, the four hours in accident and emergency, with data from 155 hospitals. They found a large improvement in waiting times and no sign of the ill effects they tested for [@kelman2007]. We read the abstract. One study doesn't refute the other: the targets, the services and the ways of recording are different.

The bridge to the workshop is ours. It helps you not to open the conversation with an accusation. Ruth had no way of knowing, from the table, whether the new card was habit, an old rule or cunning. She did have a way of designing a table in which that would matter less, because both calculations are in plain view.

::: exercicio When does it end?
A music school hires out instruments. The dashboard says maintenance takes 4 days. The families say it takes three weeks. The repair bench counts from when the instrument reaches it. The families count from when they hand it in at the office. Nobody wants to own the definition. Write the message to the head, in up to eight lines, and say which table you propose.
:::
::: solucao
One version: "Both numbers are right and measure different stretches. Between the office and the bench there is a wait that nobody measures today. I propose **one row per instrument handed in**, with four dates: handed in, on the bench, ready, given back. From it come *days on the bench*, which belongs to the repairers, and *days without the instrument*, which belongs to the office. I ask you to name the office as owner of the second, because it is the office that meets the family. The bench won't be held to account for the wait. The price: the office will note two more dates, and the number that goes to families rises from 4 to about 20 days. I suggest telling them first. A return within 30 days for the same fault counts as the same hand-in."

**Marking, from 0 to 5.** Shows that the two numbers measure stretches, without blaming anyone (1). Designs the row and the milestones (1). Asks for an owner from whoever has the authority to name one, and doesn't take on the definition herself (1). Deals with the return for the same fault (1). Says what the change costs and to whom (1).
:::

**One step up.** A principal notices that the word "finished" decides bonuses, contracts and reputation, and that it was living in a column with no owner. She doesn't choose the rule: she lists the words that are worth money and brings, with each one, the name of the person who ought to answer for it. Whoever runs the place recognises their own share. Anselmo set the 3-day target and never asked "3 days of what?". While the question wasn't his, each team answered the version that suited it, and the message reaching the analyst was to pick a side in silence.

::: limite What these sums don't guarantee
The examples have few rows and invented numbers. The equality between the three tables holds for periods that are empty at both ends and with nothing lost; outside that, there is an edge term, which is in [aula:little]. The theorem about the finished ones assumes constant entry and lengths that don't change over time. In this search we didn't find a measure of how many organisations check the three views against each other.
:::

# agora
## Exercises from basic to qualifying level
::: exercicio Which table answers?
Choose the kind of table for each question: (a) how many people came into the gym at 6 pm? (b) how many active memberships were there on the last day of each month? (c) how much time passes between the visit and joining? (d) which classes had no absences at all?
:::
::: solucao
(a) Transaction: one row per pass through the door. (b) Periodic snapshot of a level, monthly. Don't add up the months. (c) Accumulating snapshot: one row per person interested, with visit and joining. Anyone who hasn't joined yet has an empty date, and drops out of the average if you aren't paying attention. (d) A fact with no measure plus the list of possibilities: the answer is what didn't happen.
:::

::: exercicio The average that weighs the days
A warehouse takes a stock snapshot only on working days. Friday, 300 boxes. Monday, 60. Tuesday, 60. Work out the plain average of the three snapshots and the average over time, from Friday to Tuesday, assuming that Friday's level held over the weekend.
:::
::: solucao
Plain: (300 + 60 + 60)/3 = 140. Over time, Friday weighs three days: (3 × 300 + 60 + 60)/5 = 204.
```sql rodar
CREATE TABLE snapshot AS SELECT * FROM (VALUES
  (1, 300), (4, 60), (5, 60)) AS t(day, boxes);

WITH weighted AS (
  SELECT *, coalesce(lead(day) OVER (ORDER BY day), 6) - day
    AS days_held
  FROM snapshot)
SELECT avg(boxes) AS plain,
       sum(boxes * days_held) / sum(days_held) AS over_time
FROM weighted;
```
The number 6 is the day after the last one in the period. Forgetting it leaves Tuesday out of the sum.
:::

::: exercicio How many went by unseen
In the 8 am snapshot there were 12 bikes. In the 9 am one, 7. The counter on the gate shows 31 movements in the hour. How many came in and how many went out?
:::
::: solucao
The difference is 5, and $31 - 5 = 26 = 2\min(e, s)$. The smaller of the two is 13. Since the level fell, more went out: 18 exits and 13 entries. Check: 18 + 13 = 31, and 12 + 13 − 18 = 7. If the counter showed 30, the sum wouldn't work, because what is missing from the total has to be even. Some record would be wrong.
:::

::: exercicio Correcting without an eraser
A sale of 90, on day 3, was entered as 9. It was discovered on day 10. Write the entries and show the day 3 reports as they were on day 5 and as they are on day 10.
:::
::: solucao
```sql rodar
CREATE TABLE sale AS SELECT * FROM (VALUES
  (1, 3, 3, 9), (2, 3, 10, -9), (3, 3, 10, 90)
) AS t(entry, happened, known, amount);

SELECT v.seen_on, sum(amount) AS total_for_day_3
FROM sale JOIN (VALUES (5), (10)) AS v(seen_on)
  ON known <= v.seen_on
WHERE happened = 3 GROUP BY v.seen_on ORDER BY 1;
```
A single entry of 81 would give the same total. With two, the reader sees what was undone and what took its place.
:::

::: exercicio A card with a return
An order goes through picked, checked and sent. Sometimes the check fails and it goes back to be picked again. From the transactions, work out for each order the first picking, the last, how many there were and the date it was sent.
:::
::: solucao
```sql rodar
CREATE TABLE step AS SELECT * FROM (VALUES
  ('P1', 'picked', 1), ('P1', 'checked', 2),
  ('P1', 'picked', 3), ('P1', 'checked', 4),
  ('P1', 'sent', 5),
  ('P2', 'picked', 2), ('P2', 'checked', 3)
) AS t(order_id, stage, day);

SELECT order_id,
  min(day) FILTER (WHERE stage = 'picked') AS first_pick,
  max(day) FILTER (WHERE stage = 'picked') AS last_pick,
  count(*) FILTER (WHERE stage = 'picked') AS times,
  max(day) FILTER (WHERE stage = 'sent') AS sent
FROM step GROUP BY order_id ORDER BY order_id;
```
The card has become a query. If it gets slow, store the result, and keep the transaction table as the source.
:::

::: exercicio Qualifying level: rebuilding with what is missing
You have daily snapshots $S_0, \dots, S_n$, the complete table of entries and an incomplete one of exits: each exit was recorded with unknown probability $q$, unrelated to the day. (a) Estimate $q$. (b) Can you estimate the average length of the repairs without a single card? Under which assumptions? (c) Some of the gaps are concentrated on the day the system was replaced. What changes? (d) What table would you create so as never to have this problem again?
:::
::: solucao
(a) The true exits are $X = S_0 + E - S_n$, where $E$ is the total of entries. If $R$ were recorded, then $\hat{q} = R / X$. With each exit recorded by an independent draw, the standard error is about $\sqrt{q(1-q)/X}$. The calculation needs the snapshots and the entries to be right, which is an assumption, and not a fact.

(b) Yes, in aggregate. The sum of the snapshots is the sum of the days spent inside the window. If the period starts and ends empty, divide by the number of entries and you have the average length, by the lesson's theorem. If it doesn't start empty, the sum includes days of those already there and cuts off those of the ones who stayed, and the error is of the order of the cases that cross the ends. Long windows dilute that term. The average comes out. The distribution doesn't: many distributions have the same sum.

(c) The assumption of random gaps falls. The overall $\hat{q}$ still describes the total proportion, and no longer serves to correct one day. Work it out by day: $X_t = S_{t-1} + E_t - S_t$ against $R_t$. The day of the replacement shows up as a jump. Treat it separately, and don't spread it over the others.

(d) A transaction table with the two dates, the event's and the record's, in which an exit found late has a place. And a daily row with the residual $X_t - R_t$, published with the rest, with an owner.

**Marking, from 0 to 10.** Gets $X$ from the balance (2) and the assumption it hides (1). Uses the equality of areas in (b) and recognises the edge term (2). Says that the distribution can't be recovered (1). Redoes it by day in (c) (2). Proposes two dates and a residual with an owner (2).
:::

## A study that fits in one month
**Question.** In your organisation, how far do the three views of the same process disagree, and why?

**Method.** Choose a process with a start and an end: tickets, orders, enrolments. For 30 days, work out the balance each morning: open yesterday, plus entries, minus exits, minus open today. For each residual, find ten cases and note the cause.

**Data.** The daily residual, as a number and as a share of exits, with the cause in five groups: late record, deleted item, duplicated item, return from finished, other.

**Threats.** People who know they are being measured tidy up their records that month. Ten cases a day won't find rare causes. One month doesn't see the quarter end.

**Before publishing.** Show it first to the teams that do the recording. The most common cause is often a screen that won't accept a past date, and that can be fixed without a meeting about discipline.

# lembrar
## What is proved, what was measured and what is a choice
| Claim | What kind it is |
|---|---|
| Snapshots come from the flows; from a snapshot only the net comes out | proved in this lesson |
| The three tables add up to the same area when nothing is lost | proved, with a period empty at both ends |
| The average of those finished by today favours the quick | proved, with constant entry |
| The English waiting list has 14% of removals that the flows don't explain | measured by the service itself [@nhse2026] |
| A time target improves the service and also tampers with the clock | measured in one country [@bevan2008]; another study didn't find the distortion [@kelman2007] |
| Store the transaction first | a choice: it costs rows and gives you the history back |

**How far we read.** Of this lesson's 19 works, two were read only in abstract. Eight are short pages from the Kimball Group, read in full: they bring recommendations from people who design, and not measurements.

::: debate Store only the events and work out the rest?
**For.** The transaction produces snapshot and card, and neither of the two produces the transaction. Helland sums up the position in one sentence: the truth is the log, and the database is a cache of it [@helland2015, p. 1].

**Against.** That assumes the log sees everything. The van that moves bikes, the case found three months later and the process deleted by mistake change the level without generating an event. The national accounts standard keeps a place for these "other flows" [@sna2008, p. 39].

**What would settle it.** Measure the residual. If it is zero for months, the snapshot can be worked out. If it isn't, the snapshot is a second witness, and dismissing it destroys the proof that something is missing.
:::

## Open questions
::: aberto Stopping the wrong sum at the right moment
There are proposals for storing, with each measure, the directions in which it can be added [@horner2004; @simon2021]. What isn't known is whether the warning changes what people do. **Method:** draw teams at random, with and without the warning, on the same questions. **Data:** right answers and warnings ignored. **Threat:** too many warnings teach people not to read.
:::

::: aberto Processes that don't fit on a card
When one order splits into three deliveries and one invoice joins two orders, there is no row per case. Object-centric process mining works on this, and the lesson [aula:grao] tells of the three defects of forcing a single case. What is missing is a table design that dashboard users can add up without help.
:::

::: aberto Saying how far to trust a snapshot
A snapshot could carry, beside the level, the share of movement it probably missed. The theorem gives the minimum. An estimate needs a model of the process. **Method:** processes with complete snapshots and transactions; hide some of the transactions and estimate. **Threat:** the model that suits bikes doesn't suit hospital beds.
:::

## Where to take this
- In [aula:grao], the sentence "one row is..." that each of the three has to have.
- In [aula:littleproc], what to do with the age of whatever is still open.
- In [aula:backfill], how to rebuild an old snapshot without duplicating it.
- In [aula:semantica], where the rule for each measure comes to live.

One question for the next meeting in which somebody shows an average time: **"the average of those who have finished, or of those who came in?"**. And another, for when they show three numbers that don't add up: "what is the residual called, and whose is it?".
