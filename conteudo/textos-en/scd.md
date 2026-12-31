# ideia
## A dimension with history is a function of time
The first pass showed two rows for Téo and a join that chooses between them. It is worth naming the object we are storing, because every checking rule follows from it.

::: definicao Versioned attribute
For a person, shop or product $k$ and an attribute $a$, call $a_k(d)$ the value that held on day $d$. A **versioned dimension** stores this function in pieces: a list of rows $(v_i, s_i, e_i)$, which state that $a_k(d) = v_i$ for every day $d$ with $s_i \le d < e_i$.
:::

The definition already says what must not happen. A function gives **one** value for each day. Two rows covering the same day give two values, and no row gives no value at all. "Overlap" and "gap" are the practical names of these two defects.

Overwriting, type 1, fits the definition too. It stores a single row, which states that today's value has always held. The trouble with type 1 is that it makes a claim about the past that nobody checked.

## The type numbers date from 1996 and grew by accumulation
Margy Ross, of the Kimball Group, tells us that Ralph Kimball introduced the slowly changing dimension in 1996, with three responses: overwrite, add a row and add a column. Numbers 0, 4, 5, 6 and 7 were only fixed in the third edition of his book, in 2013, for techniques already in circulation without an agreed name. The author admits that descriptive names would have been better than numbers, and that it is now too late [@ross2013].

| Type | What it does | Question it answers |
|---|---|---|
| 0 | never changes the original value | what was it like on entry? |
| 1 | overwrites | what is it like today? |
| 2 | adds a row with validity dates | what was it like on the day of the fact? |
| 3 | adds a column with the previous value | how does it look in the old grouping and the new one? |
| 4 | moves the fast-changing attributes to a small dimension | which band was it in on the day of the fact? |
| 5 | type 4, plus the current band kept in the main dimension | which band was it in, and which is it in now? |
| 6 | type 2, with a current-value column updated on every row | both readings, in the same table |
| 7 | the fact stores two keys, for the version and for the person | both readings, without rewriting rows |

The descriptions follow Ross's note [@ross2013]. The column of questions is this lesson's own, and it is the one to choose by. Arguing about "type 6 or type 7" before stating the question is arguing about plumbing.

One detail of the history helps you not to treat the book as law. André Barbosa Rocha's dissertation, defended in Paraíba, Brazil, in 2000, records that Kimball wrote, in one book, that a type 2 dimension needed no effective date, because the fact already carries one [@rocha2000, p. 60]. In another, from the same period, he already accepted start and end dates on the row [@rocha2000, p. 61]. Rocha shows why the first position failed: a customer who marries and goes a year and a half without buying leaves no trace of the wedding in the fact table [@rocha2000, p. 60]. Today the dates are part of the definition of type 2 [@kimballtipo2].

## Temporal database researchers already had the vocabulary
While practitioners numbered types, database research had been studying tables with time since the early 1980s [@kulkarni2012, p. 34]. It separates two questions. **Valid time** says when the fact is true in the world. **Transaction time** says when the database learnt of it [@kulkarni2012, p. 35].

A type 2 dimension usually has a single axis, and often doesn't say which. If the start date came from the source system ("moved on the 15th"), it is valid time. If it came from the clock of the load ("the row appeared in the small hours of the 16th"), it is transaction time. Both columns are called `valid_from`, have the same format and answer different things. Write in the column's definition which of the two it is.

When both matter, the table is **bitemporal**. The case of a rule that changes backwards is in [aula:ibscbs], and that of a register read by two clocks is in [aula:vault2]. Here we stay with one axis and with the defects it already produces.

## The decision is per attribute, not per table
Rocha splits the attributes of a dimension into three groups: those that never change, those that change without consequence for the business, such as a phone number, and those that change with consequence, such as a shop's manager [@rocha2000, p. 53]. Only the third group calls for history.

The split looks obvious and tends to fail under pressure. "Let's make the customer table type 2" puts the phone, the email and the favourite colour under the same regime as the area that decides the payment. Every change of phone now creates a version, and the dimension grows through changes nobody will ask about.

## Neighbours it gets confused with
- **dbt snapshot**, in [aula:snapshot]: a tool that produces the type 2 table by comparing pictures. Here we deal with what that table has to guarantee, wherever it comes from.
- **CDC**, in [aula:cdc]: delivers every change in the source database. It is the raw material of the history, and not the history in order.
- **Lakehouse time travel**, in [aula:viagem]: goes back to the whole table as it stood on a day, for as long as the old files exist. It serves recent audits and undoing a mistake. It doesn't replace a dimension with validity dates, because the version disappears in the clean-up.
- **Data Vault satellite**, in [aula:vault]: keeps the history per source, without choosing which one holds.
- **Periodic snapshot**, in [aula:fato]: that is a fact table. It measures the state of something at intervals; the dimension describes who is being measured.

# imagine
## The address book gets the gesture right and hides who is writing
The address book shows the essential point well: crossing out with a date preserves what the rubber destroys. It misleads in three ways.

**In the address book, whoever writes is whoever knew.** You cross out the address on the day the person tells you. In a system, the change goes through a register, an overnight load and a comparison. The date that reaches the dimension may be that of the change, of the notice or of the load.

**The address book has one person per line.** If two friends move in together, or if one house becomes two, crossing out solves nothing. In some changes, the thing itself splits or merges. The section on moving boundaries deals with that.

**Nobody works out payments from the address book.** In the association, the old address decides where money goes. When history hands out money or credit, it stops being a memory and becomes an item for a meeting.

# preveja
## The same sentence hides two questions
In 2000, Alberto Mendelzon and Alejandro Vaisman opened a paper with an example from basketball. Someone asks for the total points scored by the players of a team. Is that every point in the career of whoever is in the team today? Or only the points scored in that shirt? A player who came from another team separates the two answers, and the systems of the time could not tell the questions apart, because they kept only the last value [@mendelzon2000, p. 242].

That is where the most common wrong prediction lies. Whoever asks for the report doesn't notice that they asked two questions, and whoever writes the query answers one of them without saying so. The language the two authors proposed had a different spelling for each reading. In everyday SQL, the difference stays hidden in one condition of the join.

## Three bets before you go on
Write down a guess for each. The answers appear in the next parts.

1. A shop changes region in July. You compare the last quarter with the first. How many different growth figures, all correct, can the same region have?
2. An attribute changes once a month on average, and the load runs once a month. What share of the changes gets recorded?
3. The report's grand total matches the total of the facts. Does that prove that every fact found the right version?

The third catches nearly everyone who has learnt to check totals. The total proves that every fact found **one** version. It doesn't prove that it found the **right** one.

# rodar
## Three readings of the same year, and none is a mistake
The Clear Water chain of laundries is fictional, and the numbers were invented. It has three branches and two regions. High Stone belonged to Hills and moved to Coast on 1 July 2026.

::: experimento How much did each region grow?
The query adds up the revenue of the first and last quarters, in thousands of pounds, in three ways. The `as_of` column says on which day to look at the register. Empty, it uses the day of each sale.
```sql rodar
CREATE TABLE branch AS SELECT * FROM (VALUES
  ('Newfield', 'Hills', DATE '2025-01-01', DATE '9999-12-31'),
  ('Harbour', 'Coast', DATE '2025-01-01', DATE '9999-12-31'),
  ('High Stone', 'Hills', DATE '2025-01-01', DATE '2026-07-01'),
  ('High Stone', 'Coast', DATE '2026-07-01', DATE '9999-12-31')
) AS t(name, region, valid_from, valid_to);
CREATE TABLE revenue AS SELECT * FROM (VALUES
  ('Newfield', DATE '2026-02-15', 200),
  ('Newfield', DATE '2026-11-15', 210),
  ('Harbour', DATE '2026-02-15', 240),
  ('Harbour', DATE '2026-11-15', 225),
  ('High Stone', DATE '2026-02-15', 90),
  ('High Stone', DATE '2026-11-15', 160)
) AS t(name, day, amount);

WITH rule(reading, as_of) AS (VALUES
  ('1. at the time', NULL),
  ('2. today', DATE '2026-12-31'),
  ('3. January', DATE '2026-01-01')
), sums AS (
  SELECT reading, region,
    sum(amount) FILTER (quarter(day) = 1) AS q1,
    sum(amount) FILTER (quarter(day) = 4) AS q4
  FROM revenue AS r CROSS JOIN rule
  JOIN branch AS b ON b.name = r.name
   AND coalesce(as_of, day) >= valid_from
   AND coalesce(as_of, day) < valid_to
  GROUP BY ALL
)
SELECT *, round(100.0 * (q4 - q1) / q1) AS growth
FROM sums ORDER BY reading, region;
```
:::

Coast grew by 60%, grew by 17% or shrank by 6%. All three sums start from the same six numbers, and the company total is 530 and 595 in every one.

```svg alt="Three bars for the same region: up 60% read at the time, up 17% with today's map and down 6% with January's map" legenda="Each bar uses the same sales and a different day to look at the map. None is wrong; each answers its own question."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="14" y="26" fill="#a9b7c6" font-size="15" text-anchor="start">Coast, first quarter → fourth</text><path d="M150 40V214" stroke="#a9b7c6" stroke-width="2"/><rect x="150" y="52" width="180.0" height="34" rx="4" fill="#6aaeff"/><text x="12" y="74" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">at the time</text><text x="320.0" y="75" fill="#0f1419" font-size="18" text-anchor="end" font-weight="700">+60%</text><text x="162" y="74" fill="#0f1419" font-size="15" text-anchor="start">240 → 385</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.6s" begin="-0.0s" repeatCount="indefinite" path="M150 92H330.0"/></circle><rect x="150" y="108" width="51.0" height="34" rx="4" fill="#34d399"/><text x="12" y="130" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">today</text><text x="211.0" y="131" fill="#34d399" font-size="18" text-anchor="start" font-weight="700">+17%</text><text x="267.0" y="130" fill="#a9b7c6" font-size="15" text-anchor="start">330 → 385</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" begin="-0.8s" repeatCount="indefinite" path="M150 148H210"/></circle><rect x="132.0" y="164" width="18.0" height="34" rx="4" fill="#fb8b8b"/><text x="12" y="186" fill="#fb8b8b" font-size="16" text-anchor="start" font-weight="700">January</text><text x="160" y="187" fill="#fb8b8b" font-size="18" text-anchor="start" font-weight="700">−6%</text><text x="216" y="186" fill="#a9b7c6" font-size="15" text-anchor="start">240 → 225</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.6s" begin="-1.6s" repeatCount="indefinite" path="M150 204H132.0"/></circle><text x="200" y="234" fill="#a9b7c6" font-size="15" text-anchor="middle">same sales, three maps</text></svg>
```

Each reading answers a question someone is entitled to ask:

- **At the time.** How much money went through each region in each quarter? It serves to check what was paid. It mixes growth with a change of boundary.
- **Today.** How did the set of branches each region has now perform? It serves to plan next year.
- **On a fixed date.** How did the set each region had in January perform? It serves to judge a target agreed in January.

The difference between the first and second readings is exactly High Stone: the 90 thousand of the first quarter, which one puts in Hills and the other in Coast. A good report writes that amount down instead of leaving it hidden in the percentage.

## The total matches in all three, so it proves nothing here
::: teorema Preserved total
Let $m(f)$ be the number of versions that fact $f$ finds in the join, and $x_f$ its amount. The sum after the join is $\sum_f m(f)\, x_f$. If every fact finds exactly one version, the total after the join equals the total of the facts, **whichever version was found**.
:::
::: demonstracao
The join produces one row per pair (fact, version found), and each pair carries $x_f$. Adding by fact, $x_f$ appears $m(f)$ times. With $m(f) = 1$ for every $f$, the sum is $\sum_f x_f$. At no step was the version's attribute value used.
:::

The last sentence of the proof is the lesson. Checking the total catches lost and duplicated facts, the defects of [aula:joindup]. It doesn't catch a fact hung on the wrong version. For that you have to check **inside**: pick a known change and see on which side the fact of the day before and the fact of the day itself landed.

## The history the load didn't see doesn't exist
The first pass warned you: two changes between two loads leave only the last. You can work out how much is lost.

::: teorema Share of the changes that become versions
An attribute changes at random, on average $\lambda$ times a day (a Poisson process), always to a value different from all earlier ones. The load compares pictures every $T$ days. The expected share of changes that become versions is
$$ \frac{1 - e^{-\lambda T}}{\lambda T} $$
:::
::: demonstracao
In an interval of $T$ days there are $\lambda T$ changes on average. The load records at most one version per interval, and records one when there was at least one change, because the final value is always new. That has probability $1 - e^{-\lambda T}$. Divide the expected number of versions by that of changes.
:::

::: experimento Three attributes, two rhythms
The draw repeats ten thousand years in the life of each attribute. The rates are invented.
```python rodar
import math
import random


def seen(per_year, days, years=10_000):
    rng = random.Random(11)
    changes = versions = 0
    t, picture, end = 0.0, -1, 365 * years
    while True:
        t += rng.expovariate(per_year / 365)
        if t > end:
            return versions / changes
        changes += 1
        if int(t // days) != picture:
            versions += 1
            picture = int(t // days)


def formula(per_year, days):
    x = per_year * days / 365
    return (1 - math.exp(-x)) / x


for name, per_year in (("address", 0.2), ("plan", 2), ("risk score", 12)):
    for days in (1, 30):
        print(
            f"{name:<14}{days:>3} days"
            f"  formula {formula(per_year, days):6.1%}"
            f"  draw {seen(per_year, days):6.1%}"
        )
```
:::

```svg alt="Curve that starts at 100% and falls: with a daily load, 98% of the score's changes become versions; with a monthly load, 64%" legenda="Read from left to right: the more changes fit between two loads, the smaller the share that leaves a trace. The dots are the risk score, which changes twelve times a year."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><g stroke="#2b3644" stroke-width="1.5"><path d="M56 35H374M56 117.5H374"/></g><path d="M56 22V200H374" fill="none" stroke="#a9b7c6" stroke-width="2"/><polyline points="56.0,35.0 61.3,39.1 66.6,43.0 71.9,46.8 77.2,50.5 82.5,54.0 87.8,57.5 93.1,60.8 98.4,64.0 103.7,67.1 109.0,70.2 114.3,73.1 119.6,75.9 124.9,78.7 130.2,81.3 135.5,83.9 140.8,86.4 146.1,88.9 151.4,91.2 156.7,93.5 162.0,95.7 167.3,97.8 172.6,99.9 177.9,102.0 183.2,103.9 188.5,105.8 193.8,107.7 199.1,109.5 204.4,111.2 209.7,112.9 215.0,114.5 220.3,116.1 225.6,117.7 230.9,119.2 236.2,120.7 241.5,122.1 246.8,123.5 252.1,124.8 257.4,126.1 262.7,127.4 268.0,128.7 273.3,129.9 278.6,131.1 283.9,132.2 289.2,133.3 294.5,134.4 299.8,135.5 305.1,136.5 310.4,137.5 315.7,138.5 321.0,139.4 326.3,140.3 331.6,141.3 336.9,142.1 342.2,143.0 347.5,143.8 352.8,144.7 358.1,145.5 363.4,146.2 368.7,147.0 374.0,147.7" fill="none" stroke="#34d399" stroke-width="4" stroke-linejoin="round"/><text x="48" y="41" fill="#a9b7c6" font-size="15" text-anchor="end">100%</text><text x="48" y="123" fill="#a9b7c6" font-size="15" text-anchor="end">50%</text><text x="48" y="205" fill="#a9b7c6" font-size="15" text-anchor="end">0</text><text x="56" y="220" fill="#a9b7c6" font-size="15" text-anchor="middle">0</text><text x="162" y="220" fill="#a9b7c6" font-size="15" text-anchor="middle">1</text><text x="268" y="220" fill="#a9b7c6" font-size="15" text-anchor="middle">2</text><text x="374" y="220" fill="#a9b7c6" font-size="15" text-anchor="middle">3</text><text x="215" y="245" fill="#a9b7c6" font-size="15" text-anchor="middle">changes expected between two loads</text><circle cx="59.5" cy="37.7" r="7" fill="#6aaeff"/><text x="73.49799999999999" y="27.692797945160066" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">daily: 98%</text><circle cx="160.5" cy="95.1" r="7" fill="#facc15"/><text x="172.51600000000002" y="85.08710524398957" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">monthly: 64%</text><text x="368" y="178" fill="#34d399" font-size="15" text-anchor="end" font-weight="700">share that becomes a version</text><circle class="pulso" r="5" fill="#f472b6"><animateMotion dur="4s" begin="0s" repeatCount="indefinite" path="M56.0 35.0 L77.2 50.5 L98.4 64.0 L119.6 75.9 L140.8 86.4 L162.0 95.7 L183.2 103.9 L204.4 111.2 L225.6 117.7 L246.8 123.5 L268.0 128.7 L289.2 133.3 L310.4 137.5 L331.6 141.3 L352.8 144.7 L374.0 147.7"/></circle></svg>
```

When $\lambda T$ is small, the loss is close to half of it. An attribute that changes twelve times a year, with a daily load, has $\lambda T = 0.033$ and loses about 1.6% of its changes. With a monthly load it loses more than a third. That is the answer to the second bet.

The model is optimistic on two points, and both remarks are this lesson's. Real changes come in clusters: someone types it wrong and fixes it ten minutes later. And a value that goes away and comes back between two pictures leaves no version at all, although the model assumes a new value every time. If you need every change, you have to read the log, in [aula:cdc].

The same picture gets the date wrong. If the change falls anywhere in the interval with equal chance, the load finds it $T/2$ days later on average. With a monthly load, that is fifteen days of facts hanging on the previous version, and the total matches.

## How many rows this costs
With $N$ people and a set of attributes that, added together, change $r$ times a year, the dimension has about $N(1 + r\,y)$ rows after $y$ years. The number in charge is $r$, and it is the sum of the rates. A single restless attribute decides the size of the whole table.

::: experimento The price of versioning everything
One million customers, five years. The address changes once every five years, and the risk score every month. The small type 4 dimension has 60 combinations of bands.
```python rodar
def rows(customers, years, address, score):
    return {
        "type 2 on everything": customers * (1 + (address + score) * years),
        "type 2 on address, score apart": customers * (1 + address * years) + 60,
        "full picture every month": customers * 12 * years,
        "full picture every day": customers * 365 * years,
    }


case = rows(1_000_000, 5, address=0.2, score=12)
for name, n in case.items():
    print(f"{name:<34}{n / 1e6:>7.0f} million")
```
:::

Taking **one** attribute out of type 2 brought the table from 62 million down to 2 million rows. The score wasn't lost: the small dimension holds the bands, and each fact points to its band on the day. What is lost is the exact score and the history of anyone who had no fact at all that month.

Rocha did a similar sum in 2000: ten million customers, 30% changing three times a year, nine million new rows [@rocha2000, p. 61]. His text speaks of 30% of the **attributes**, but the sum only works if it is 30% of the **customers**. It is a good reminder that the rate that matters is that of rows that change, and not of columns.

The daily picture looks absurd in the table, and is sometimes the right choice. It has no end date to close and no comparison to get wrong, and a rebuilt partition replaces the old one. For a dimension of ten thousand shops, that is 3.65 million rows a year, nearly all repeated, which a columnar format compresses well ([aula:colunar]). For a hundred million customers, the sum changes sides.

# linhas
## The `<` sign at the end has a short proof
The lesson's example includes the start day and excludes the end day. This isn't a matter of taste. The 2011 SQL standard adopted the same convention for periods and requires the end to be later than the start [@kulkarni2012, p. 35].

::: teorema A chain without gaps or overlaps
Let $s_1 < s_2 < \dots < s_n$ be the dates on which each version began, and $s_{n+1}$ a date later than all of them. With periods $[s_i, s_{i+1})$, every day $d$ with $s_1 \le d < s_{n+1}$ belongs to exactly one period.
:::
::: demonstracao
**It exists.** Let $i$ be the largest index with $s_i \le d$. Then $s_{i+1} > d$, and $d$ is in period $i$. **It is unique.** If $j < i$, then $s_{j+1} \le s_i \le d$, and period $j$ has already ended. If $j > i$, then $s_j \ge s_{i+1} > d$, and period $j$ hasn't begun.
:::

With `<=` on both sides, day $s_{i+1}$ belongs to two periods. Some people repair this by putting the end one day earlier. With whole dates it works. With date and time, the question remains of how much to subtract: a second, a millisecond? Anything that falls into that crack is left without a version. The half-open convention has no crack at any precision.

## The end is derived data, and that changes the load
The proof used only the **start** dates. The end of one version is the start of the next. Storing both is storing the same information twice, and repeated information can disagree, as you saw in [aula:normal].

Two ways of loading follow. The one most often taught is that of the lesson's challenge: close the current version and open another. The second stores only the events ("on 15 March, South") and works out the ends by sorting. They give the same result when everything arrives in order. And when it doesn't?

::: experimento Four changes, 24 orders of arrival
The first load closes the open row and opens another. The second stores the set of events and derives the periods. A healthy result has no gap and no overlap.
```python rodar
from itertools import permutations

END = "9999-12-31"
events = [
    ("2026-01-10", "North"),
    ("2026-03-15", "South"),
    ("2026-06-01", "East"),
    ("2026-08-20", "West"),
]


def close_and_open(arrivals):
    versions = []
    for start, area in arrivals:
        if versions:
            versions[-1][2] = start
        versions.append([area, start, END])
    return versions


def derive(arrivals):
    order = sorted(set(arrivals))
    ends = [start for start, _ in order[1:]] + [END]
    return [[a, s, e] for (s, a), e in zip(order, ends)]


def healthy(versions):
    v = sorted(versions, key=lambda x: x[1])
    return all(s < e for _, s, e in v) and all(a[2] == b[1] for a, b in zip(v, v[1:]))


def test(load):
    outputs = [load(p) for p in permutations(events)]
    distinct = {str(sorted(s)) for s in outputs}
    return len(distinct), sum(map(healthy, outputs))


for name, load in (("close and open", close_and_open), ("derive from the set", derive)):
    distinct, good = test(load)
    print(f"{name:<19} different ends: {distinct:>2}  healthy: {good:>2} of 24")
print("does repeating change anything?", derive(events + events[:2]) != derive(events))
```
:::

::: teorema Deriving doesn't depend on order or repetition
If the dimension is a function of the **set** of events, any order of arrival and any repeated deliveries produce the same dimension, provided there are no two different values for the same person at the same instant.
:::
::: demonstracao
A set has no order and no repetition, so every sequence of arrivals with the same events yields the same set. Sorting by instant is unique, because one person's instants are distinct. The rest is calculation over that list.
:::

The theorem's proviso is where the work lives. Two systems say different things about the same day: which wins? Write a stable tie-break, such as the source with priority and then the record number. Don't break ties by the time of the load, which changes with every rerun.

The second way has a price. It recalculates more rows on each load and requires you to keep the events. The first touches two rows and is the most widely used. If you stay with it, you need to treat the late change separately.

## A change that arrives late touches three places
In April, the association finds out that Téo lived in East from 1 February to 15 March. The Kimball Group calls this a late arriving dimension, and its guidance has two halves: insert the new row in the middle and **restate the associated facts** [@kimballatrasada]. The second half is the one people forget.

::: experimento Split the version and repoint the facts
Here the fact stores the `sk`, as in many warehouses. The three writes count together.
```sql rodar
CREATE TABLE dim_member AS SELECT * FROM (VALUES
  (1, 'Téo', 'North', DATE '2024-01-10', DATE '2026-03-15'),
  (2, 'Téo', 'South', DATE '2026-03-15', DATE '9999-12-31')
) AS t(sk, member, area, valid_from, valid_to);
CREATE TABLE donations AS SELECT * FROM (VALUES
  (1, DATE '2026-01-20', 30), (1, DATE '2026-02-20', 50),
  (2, DATE '2026-04-10', 70)
) AS t(sk, day, amount);

BEGIN;
INSERT INTO dim_member VALUES
  (3, 'Téo', 'East', '2026-02-01', '2026-03-15');
UPDATE dim_member SET valid_to = '2026-02-01' WHERE sk = 1;
UPDATE donations SET sk = 3
WHERE sk = 1 AND day >= '2026-02-01' AND day < '2026-03-15';
COMMIT;

SELECT d.sk, d.area, d.valid_from, d.valid_to,
  sum(g.amount) AS total
FROM dim_member AS d LEFT JOIN donations AS g USING (sk)
GROUP BY ALL ORDER BY d.valid_from;
```
:::

```svg alt="Two timelines: before, North and South; after, North, East and South, with the donation of 50 moving from North to East" legenda="The circles are facts and don't move. The new version goes in the middle, shortens the first and takes the fact of 50. Key 3 sits between 1 and 2."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="14" y="24" fill="#a9b7c6" font-size="16" text-anchor="start" font-weight="700">before</text><rect x="14" y="34" width="230" height="38" rx="6" fill="#6aaeff"/><text x="129.0" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">North · sk 1</text><rect x="248" y="34" width="138" height="38" rx="6" fill="#34d399"/><text x="317.0" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">South · sk 2</text><text x="14" y="136" fill="#a9b7c6" font-size="16" text-anchor="start" font-weight="700">after</text><rect x="14" y="146" width="118" height="38" rx="6" fill="#6aaeff"/><text x="73.0" y="171" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">North · 1</text><rect x="136" y="146" width="108" height="38" rx="6" fill="#f472b6"/><text x="190.0" y="171" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">East · 3</text><rect x="248" y="146" width="138" height="38" rx="6" fill="#34d399"/><text x="317.0" y="171" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">South · 2</text><circle cx="80" cy="100" r="17" fill="#facc15"/><text x="80" y="106" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">30</text><path d="M80 74V82M80 118V144" stroke="#a9b7c6" stroke-width="2"/><circle cx="190" cy="100" r="17" fill="#facc15"/><text x="190" y="106" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">50</text><path d="M190 74V82M190 118V144" stroke="#a9b7c6" stroke-width="2"/><circle cx="316" cy="100" r="17" fill="#facc15"/><text x="316" y="106" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">70</text><path d="M316 74V82M316 118V144" stroke="#a9b7c6" stroke-width="2"/><text x="134" y="206" fill="#f472b6" font-size="15" text-anchor="middle" font-weight="700">1 Feb</text><text x="246" y="206" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">15 Mar</text><circle class="pulso" r="5" fill="#f472b6"><animateMotion dur="1.8s" begin="0s" repeatCount="indefinite" path="M190 118V144"/></circle><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="1.8s" begin="-0.6s" repeatCount="indefinite" path="M80 118V144"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="1.8s" begin="-1.2s" repeatCount="indefinite" path="M316 118V144"/></circle></svg>
```

Notice that `sk` 3 comes **before** 2 in time. The surrogate key identifies a version and says nothing about the order of versions. Anyone who sorts by `sk` to find "the latest" is right for months and wrong at the first late arrival.

The experiment also shows a choice that hardly anyone records. Where is the version decided?

| Where | Gains | Pays |
|---|---|---|
| In the query, by person and date | a late change doesn't force you to touch the facts | every query has to remember the period |
| In the load, storing the `sk` in the fact | a short query, with equality | a late change forces you to redo facts |
| Both keys in the fact (type 7) | both readings, and the second doesn't age | two columns and care with the labels |

Kleppmann describes the second option from the side of stream processing: giving each version an identifier makes the join always give the same result when the work is repeated, and the price is having to keep every version [@kleppmann2017, p. 476].

## The database can refuse an overlapping period
The 2011 standard brought a key with a period "without overlaps" and a change valid only for one stretch, which splits the row into two or three when needed [@kulkarni2012, p. 36, 37]. PostgreSQL 18 accepts the first. The passage below is for reading and **was not executed in this lesson**; it follows the documentation [@postgres18].

```sql
CREATE EXTENSION btree_gist;
CREATE TABLE dim_member (
  sk bigint GENERATED ALWAYS AS IDENTITY UNIQUE,
  member_id integer NOT NULL,
  area text NOT NULL,
  validity daterange NOT NULL,
  PRIMARY KEY (member_id, validity WITHOUT OVERLAPS)
);
```

The last line swaps an overnight test for a refusal on the spot. It takes care of the overlap and **not** of the gap: a member with no version in February gets through. A foreign key with `PERIOD` catches part of that, because it requires the versions in the referenced table to cover the whole period of whoever refers to them [@postgres18]. Many analytical engines have none of this, and then the checking is yours.

::: experimento Four defects in one query
Ana is fine. Each of the others has one defect.
```sql rodar
CREATE TABLE dim_member AS SELECT * FROM (VALUES
  (1, 'Ana', DATE '2024-01-01', DATE '2025-01-01'),
  (2, 'Ana', DATE '2025-01-01', DATE '9999-12-31'),
  (3, 'Beto', DATE '2024-01-01', DATE '2025-06-01'),
  (4, 'Beto', DATE '2025-05-01', DATE '9999-12-31'),
  (5, 'Caio', DATE '2024-01-01', DATE '2025-01-01'),
  (6, 'Caio', DATE '2025-02-01', DATE '9999-12-31'),
  (7, 'Dora', DATE '2024-01-01', DATE '2025-03-01')
) AS t(sk, member, valid_from, valid_to);

WITH neighbours AS (
  SELECT *, lead(valid_from)
    OVER (PARTITION BY member ORDER BY valid_from) AS next_one
  FROM dim_member
)
SELECT member,
  count(*) FILTER (valid_to > next_one) AS overlapping,
  count(*) FILTER (valid_to < next_one) AS gap,
  count(*) FILTER (valid_to = '9999-12-31') AS still_open,
  count(*) FILTER (valid_from >= valid_to) AS empty
FROM neighbours
GROUP BY member
HAVING overlapping + gap + empty > 0 OR still_open <> 1
ORDER BY member;
```
:::

Dora has no open version. It may be a defect, and it may be a member who left. The query doesn't know, and the definition has to say. In dbt, for instance, a row deleted at the source is ignored by default, and there are options to close the version or to record the deletion [@dbtsnapshots]. Ignoring it keeps Dora as a member for ever.

## Several attributes in one row slice up the history
A type 2 row carries several attributes, and a new version is born when **any** of them changes. Whoever wants the history of a single one has to put neighbouring pieces with the same value back together.

::: experimento How many times did Téo move?
He changed plan once, went to South and came back to North.
```sql rodar
CREATE TABLE dim_member AS SELECT * FROM (VALUES
  (1, 'Téo', 'North', 'monthly',
    DATE '2024-01-10', DATE '2024-09-01'),
  (2, 'Téo', 'North', 'yearly',
    DATE '2024-09-01', DATE '2025-02-01'),
  (3, 'Téo', 'South', 'yearly',
    DATE '2025-02-01', DATE '2025-11-01'),
  (4, 'Téo', 'North', 'yearly',
    DATE '2025-11-01', DATE '9999-12-31')
) AS t(sk, member, area, plan, valid_from, valid_to);

SELECT count(*) - 1 AS by_row,
  count(DISTINCT area) - 1 AS by_value
FROM dim_member;

WITH marked AS (
  SELECT *, area IS DISTINCT FROM lag(area)
    OVER (PARTITION BY member ORDER BY valid_from) AS is_new
  FROM dim_member
), stretches AS (
  SELECT *, sum(is_new::INTEGER)
    OVER (PARTITION BY member ORDER BY valid_from) AS stretch
  FROM marked
)
SELECT member, area, min(valid_from) AS valid_from,
  max(valid_to) AS valid_to
FROM stretches
GROUP BY member, area, stretch ORDER BY 3;
```
:::

There were two changes of area. Counting rows gives three. Counting distinct values gives one. In temporal databases, putting the pieces back together is called *coalescing*. The step that makes it right is the numbering of the stretches: grouping by `area` alone would merge the two spells in North into one period that swallows the spell in South.

# quebre
## Correcting an error and recording a change are opposite acts
The lesson's summary fits in one sentence: overwrite to correct, create a version to record. Accounting needed the same distinction, with legal consequences, and its answer is finer than ours.

| What happened | What the standard says to do with the past | Equivalent in the dimension |
|---|---|---|
| An error in earlier periods was found | correct the old figures, as if the error had never occurred [@cpc23, items 5 and 42] | type 1, **on every version** affected |
| An estimate changed with new information | leave the past alone; it holds from now on [@cpc23, items 34 and 36] | type 2 |
| The company reorganised the segments it reports | redo earlier periods in the new division, unless the information is missing and the cost excessive, and say whether it did [@cpc22, item 29] | type 2, plus the "today" reading published |

The first two columns paraphrase the Brazilian accounting pronouncements, in the open versions given in the sources. The third is this lesson's own, and it isn't accounting advice.

The third row is the one missing from the summary sentence. A reorganisation isn't an error, and the past wasn't false. Even so, comparing years requires the same division in both. If the company doesn't redo the past, the standard asks it to show the current year in **both** divisions, with the same proviso about information and cost [@cpc22, item 30]. It is type 7 written by accountants.

One caution about type 1: summary tables calculated with the old value stay wrong until someone rebuilds them. The Kimball Group warns about this in the very definition of the technique [@kimballtipo1].

## The change that `<>` cannot see
The load compares the stored value with the one that arrived. If either is `NULL`, the comparison with `<>` is neither true nor false, and the change goes by without a version. The reason is in [aula:null].

::: experimento Two changes that vanish
```sql rodar
CREATE TABLE stored AS SELECT * FROM (VALUES
  ('Ana', 'North'), ('Beto', NULL),
  ('Caio', 'South'), ('Dora', NULL)
) AS t(member, area);
CREATE TABLE arrived AS SELECT * FROM (VALUES
  ('Ana', 'East'), ('Beto', 'South'),
  ('Caio', NULL), ('Dora', NULL)
) AS t(member, area);

SELECT member, s.area AS before, a.area AS now,
  coalesce(s.area <> a.area, false) AS with_unequal,
  s.area IS DISTINCT FROM a.area AS with_distinct
FROM stored AS s JOIN arrived AS a USING (member)
ORDER BY member;
```
:::

Beto gave his area for the first time, and Caio lost his. Only `IS DISTINCT FROM` saw both. Caio's case deserves a question before it becomes a version: did he stop having an area, or did the source stop sending it? If it is the second, the load will record, carefully dated, a change that never happened.

## A real case in which the ruler changed: a 32% fall that was 3%
In 1999, the United States began to classify causes of death under the tenth revision of the ICD, in place of the ninth. The new rule attributed to other diseases many deaths previously counted as pneumonia. To measure the effect, the team at the national centre for health statistics classified 1,852,671 deaths from 1996 under **both** revisions. For influenza and pneumonia, the new count was 0.6982 of the old one [@anderson2001, p. 5, 15].

| Age-adjusted rate, influenza and pneumonia | 1998 | 1999 | Change |
|---|---|---|---|
| as published in each year | 34.6 | 23.5 | down 32.1% |
| with 1998 converted to the new ruler | 24.2 | 23.5 | down 2.9% |

The figures are from the report's table G [@anderson2001, p. 20]. Almost the whole fall was a change of classification. Anyone who saw only the published series would celebrate a victory that didn't happen.

The case teaches something that no SCD type solves alone. Keeping the version of the ruler lets you read each year as it was read. **Comparing** the years took a study: classifying the same cases both ways. The authors call the results preliminary, because the sample covered 80% of the year's deaths and the rest depended on manual coding [@anderson2001, p. 5].

## When the thing itself splits, there is no row to close
Between 1872 and 2010, the number of Brazilian municipalities went from 642 to 5,565 [@ehrl2017, p. 216]. A new municipality can come out of up to five others [@ehrl2017, p. 221]. There is no "previous version" of it. Type 2 assumes a key that stays while the attributes change. Here it is the key that is born, disappears and mixes.

Philipp Ehrl follows the solution known as the **minimum comparable area**: gather into a single group everything that exchanged territory in the period. The group has a fixed boundary, and comparison holds again. The price is sharpness: from 1872 to 2010, 482 areas remain [@ehrl2017, p. 217].

::: experimento Group whatever exchanged territory
Seven invented municipalities. Barra was born from pieces of two.
```python rodar
origins = {
    "Vila Nova": ["Santa Rita"],
    "Barra": ["Santa Rita", "Pinhal"],
    "Lagoinha": ["Pedra Branca"],
}
today = ["Santa Rita", "Pinhal", "Pedra Branca", "Cedro", "Vila Nova", "Barra", "Lagoinha"]


def comparable_areas(today, origins):
    group = {name: {name} for name in today}
    for new, olds in origins.items():
        together = set(group[new])
        for old in olds:
            together |= group[old]
        for name in together:
            group[name] = together
    return {tuple(sorted(g)) for g in group.values()}


for area in sorted(comparable_areas(today, origins)):
    print(len(area), ", ".join(area))
```
:::

Pinhal lost nothing to Vila Nova, and yet the two end up in the same group, linked by Barra. That is the cost of the method: every crossed split swallows neighbours. The alternative is to share out by weight, "30% of Barra's population came from Pinhal", and then the number stops being a measurement and becomes an estimate. [aula:conforme] shows that calculation, with the care it needs.

Shops that split, accounts that merge and products sold in kits are the same problem on a smaller scale. Eder and Koncilia proposed keeping versions of the structure and **mappings** between them, for questions that span periods; we read only the abstract [@eder2001].

## The afternoon the credit changed region
Back to the Clear Water chain. People and numbers are fictional.

Ilda runs Hills. She took on High Stone when the branch was losing customers, changed the delivery contract and saw revenue rise from 90 to 130 thousand between the first and second quarters. In July, the branch moved to Coast, Otávio's region, because it was closer to his delivery route. The decision came from the board, and it made sense.

In January the yearly dashboard comes out. Nara, who looks after the branch dimension, had received a short request in August: "High Stone belongs to Coast now, sort it out there". She did, by overwriting. The dashboard shows Coast with 17% growth and Hills with 5%. In the meeting, Celina, the director, congratulates Otávio. Ilda says the number is wrong. Nara opens the query, checks the total and answers: "it adds up".

Both are right, and that is where the conversation jams. The total adds up. The reading is today's, and the question Celina asked aloud, "who made the chain grow?", was another.

**What each person has at stake.** Ilda lost the branch and is now losing its story. If she complains, it looks like a squabble over praise. Otávio didn't ask for the credit and noticed the mistake at once. He kept quiet, meaning to mention it later, and later it was too late. Celina promised the regions that the bonus would come "from the dashboard", without saying from which reading. Nara owns the table on paper. She never saw herself as the owner of the **rule**, and nobody told her there was one.

Nara has three ways out. She can switch to the reading at the time. Coast jumps to 60% and Hills falls by 28%, and the injustice only changes sign: now Ilda seems to have lost more than a quarter of her revenue. She can publish the three readings side by side. That is honest, and it hands the quarrel back to the meeting with more numbers. Or she can take Celina a question instead of a number: "does the bonus reward January's set, today's set or whatever each one had in each month?".

She chooses the third, with the table of all three underneath. The choice has a price. It delays the dashboard by a week. It exposes that she touched the past in August without telling anyone. And it forces Celina to decide aloud something she would rather the system had decided in silence. One possible message:

"Celina, in August I changed High Stone's region for the whole history, and not only from then on. That was my choice, made without telling anyone, and it changes who appears to be growing. The chain's total doesn't change. For the bonus, I need you to choose one of these three rules by Thursday. My suggestion is January's, because that is when the targets were agreed, with High Stone shown on a separate line. Whatever you decide goes in the dashboard's footnote."

### What the research says, and how far it goes
Kirk Smith, Eli Jones and Edward Blair studied the exchange of territories between salespeople. According to the abstract, which is what we read, the exchange tends to demotivate, and what management does while carrying it out changes the result. For those who gained potential, actions based on expectancy theory, which links effort to reward, worked better. For those who **lost** territory, actions tied to justice worked better [@smith2000]. It is a study of sales, from 2000, and not of dashboards. The bridge is this lesson's: for Ilda, the rule for the history is one of those acts of justice.

There is an argument on the other side, and it is a good one. The accounting standard says to redo the past in the new division, because readers need to compare [@cpc22, item 29]. Whoever defends today's reading isn't stealing anyone's credit. What the standard also asks for is to **say** that the past was redone. That was the part missing in August.

::: exercicio The August request, again
You look after the branch dimension. The message arrives: "High Stone belongs to Coast now, sort it out there". Write the reply, in up to five sentences, before you change any row.
:::
::: solucao
One version: "I'll sort it out today. One question first: does the change hold from 1 July, or should the branch be treated as if it had always been in Coast? If it's from July, the first-half reports stay with Hills, and Coast will show a jump that is nothing but the transfer. If it's from the beginning, the history of both regions changes, and I'll tell Ilda and Otávio beforehand. If I don't hear by noon tomorrow, I'll record it from July, which can be undone."

**Marking, from 0 to 5.** Asks for the valid date, and not only for the value (1). Shows the effect of each answer on what people will see (2). Brings whoever loses into the conversation (1). Says what happens in case of silence, choosing the path that preserves information (1). Take off a point if the reply explains SCD types to the person who asked: they need to choose a consequence, and not a technique.
:::

**One step up.** A principal hears "it adds up" and "it's wrong" and looks for the question each side answered, before opening the query. Whoever runs the company reads something else: by promising a bonus "from the dashboard", Celina handed a table a decision that was hers. The rule for branches that change hands fits on one line, and it needed to exist in January, when nobody knew who would gain from it.

## The history also keeps what the person asked you to erase
A type 2 dimension of members is a list of every address where someone has lived. It is more sensitive than the current register, and it usually gets less care, because nobody sees it as a register. An erasure request has to reach every version, and not only the current one. The rights and the exceptions are in [aula:titular], and the decision on how long to keep the data belongs to whoever answers for data protection.

One practice that helps, and which is this lesson's recommendation: keep in the dimension only the grain the question uses. The payment uses the area. The street needs no history.

# agora
## A script for choosing the type, attribute by attribute
Write one line per attribute. Stop at the first answer that settles it.

1. **Does anyone work out money, a target or an obligation with it?** Then history matters. Go on. If not, overwrite.
2. **Does the fact have a date, and is it the date of the event?** Without it, there is no way to choose a version. Solve that first.
3. **How many times a year does it change, per person?** Up to a few, type 2. Every month or more, a separate dimension or a fact table of its own.
4. **Will both readings be asked for?** Almost always. Store the person's key in the fact, as well as the version's key.
5. **Who decides the rule when the change comes from a reorganisation?** Write down the name. If nobody accepts, the rule doesn't exist yet.

```svg alt="Four reasons for change and their treatment: error, fix everything; the world changed, keep both; the grouping changed, two readings; split or merged, a weighted bridge" legenda="Start with the left-hand column. The reason for the change decides what to do with the past, and only then does a type number appear."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="78" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">what happened</text><text x="232" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">the past</text><text x="346" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">technique</text><rect x="8" y="36" width="142" height="38" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="79" y="61" fill="#e6edf3" font-size="15" text-anchor="middle">it was wrong</text><rect x="168" y="36" width="130" height="38" rx="7" fill="#fb8b8b"/><text x="233" y="61" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">fix everything</text><path d="M150 55H168M298 55H308" stroke="#fb8b8b" stroke-width="2.5"/><text x="312" y="61" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">type 1</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.0s" repeatCount="indefinite" path="M150 55H168"/></circle><rect x="8" y="86" width="142" height="38" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="79" y="111" fill="#e6edf3" font-size="15" text-anchor="middle">the world changed</text><rect x="168" y="86" width="130" height="38" rx="7" fill="#34d399"/><text x="233" y="111" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">keep both</text><path d="M150 105H168M298 105H308" stroke="#34d399" stroke-width="2.5"/><text x="312" y="111" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">type 2</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.45s" repeatCount="indefinite" path="M150 105H168"/></circle><rect x="8" y="136" width="142" height="38" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="79" y="161" fill="#e6edf3" font-size="15" text-anchor="middle">grouping changed</text><rect x="168" y="136" width="130" height="38" rx="7" fill="#6aaeff"/><text x="233" y="161" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">two readings</text><path d="M150 155H168M298 155H308" stroke="#6aaeff" stroke-width="2.5"/><text x="312" y="161" fill="#6aaeff" font-size="15" text-anchor="start" font-weight="700">type 6 or 7</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.9s" repeatCount="indefinite" path="M150 155H168"/></circle><rect x="8" y="186" width="142" height="38" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="79" y="211" fill="#e6edf3" font-size="15" text-anchor="middle">split or merged</text><rect x="168" y="186" width="130" height="38" rx="7" fill="#c084fc"/><text x="233" y="211" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">weighted bridge</text><path d="M150 205H168M298 205H308" stroke="#c084fc" stroke-width="2.5"/><text x="312" y="211" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">no type</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-1.35s" repeatCount="indefinite" path="M150 205H168"/></circle></svg>
```

## Exercises from basic to qualifying level
::: exercicio Which version does it fall in?
Lia's versions are: Centre, from 2025-02-01 to 2025-08-10; Harbour, from 2025-08-10 to 9999-12-31. Give the area for facts on 2025-02-01, 2025-08-09, 2025-08-10 and 2025-01-31.
:::
::: solucao
Centre, Centre, Harbour and none. The last is a fact earlier than the first version. It vanishes in an inner join. Either the fact has the wrong date, or Lia existed before anyone registered her. Don't stretch the first version backwards without asking: one honest way out is an "unknown" version that shows up in the report.
:::

::: exercicio Five attributes, five decisions
A music school has in its student dimension: date of birth, phone, type of scholarship, current teacher and a weekly attendance score. Choose the treatment of each and state the question that justifies it.
:::
::: solucao
**Date of birth**: type 1. It doesn't change; if it changed, it was wrong, and the correction holds backwards. **Phone**: type 1, because nobody asks which number was being rung in March. **Scholarship**: type 2, because it decides how much the school didn't charge in each month. **Current teacher**: type 2, with the person's key in the fact, because "today's students" and "students at the time" will both be asked for. **Weekly score**: it isn't an attribute, it is a measure. It goes into a fact table with one row per student and week ([aula:grao]).

Another defensible answer puts type 0 on the date of birth, provided there is a route for corrections. Whoever chose type 2 for everything got the answers right and the cost wrong: the score would create one version per student per week.
:::

::: exercicio Both readings without writing two queries
Build type 6: add an `area_now` column to Téo's and Lia's versions and show the total donations by both areas. Say which rows have to be rewritten at the next change.
:::
::: solucao
```sql rodar
CREATE TABLE dim_member AS SELECT * FROM (VALUES
  (1, 'Téo', 'North', DATE '2024-01-10', DATE '2026-03-15'),
  (2, 'Téo', 'South', DATE '2026-03-15', DATE '9999-12-31'),
  (3, 'Lia', 'North', DATE '2024-05-02', DATE '9999-12-31')
) AS t(sk, member, area, valid_from, valid_to);
CREATE TABLE donations AS SELECT * FROM
  (VALUES (1, 50), (2, 70), (3, 40)) AS t(sk, amount);

ALTER TABLE dim_member ADD COLUMN area_now VARCHAR;
UPDATE dim_member AS d SET area_now = a.area
FROM dim_member AS a
WHERE a.member = d.member AND a.valid_to = '9999-12-31';

SELECT area AS at_the_time, area_now AS today,
  sum(amount) AS total
FROM donations JOIN dim_member USING (sk)
GROUP BY ALL ORDER BY 1, 2;
```
At Téo's next change, **all** his versions are rewritten, because the current column repeats in each one. Type 7 avoids that with a second key in the fact. Notice the name `area_now`: Ross asks for clearly distinct labels for the two readings [@ross2013]. Two columns called "area" on a dashboard are an invitation to a mix-up.
:::

::: exercicio How much does a weekly load lose?
A plan changes four times a year on average. Compare a daily and a weekly load with the formula. Then say why the real figure may be worse.
:::
::: solucao
With a daily load, $\lambda T = 4/365 \approx 0.011$, and the share seen is about 99.5%. With a weekly load, $\lambda T = 28/365 \approx 0.077$, and the share seen is about 96.3%. The loss is close to $\lambda T / 2$: 0.5% and 3.8%.

It may be worse because changes don't fall at random. Someone who picks the wrong plan corrects it the same day. Nor does the formula count the back and forth, which disappears whole between two pictures.
:::

::: exercicio A test the total doesn't replace
Show an example with two people and two facts in which every fact finds exactly one version, the total matches and **all** the subtotals are wrong. Then propose a test that would catch the case.
:::
::: solucao
Ana moved from North to South and Beto from South to North, both on 1 March. Each donated in February, Ana 10 and Beto 30. The right answer is North 10 and South 30. If the load uses the current version, South gets 10 and North 30. The total is 40 in both cases.

The test: pick people with a known change and check the fact of the day before and that of the day itself. At scale, compare the version stored in the fact with the one the join by date would find, and count the differences. That test needs both keys, the version's and the person's.
:::

::: exercicio Qualifying level: the chain that bought another
A fictional chain of pharmacies, Kingfisher, bought Robin in May. You have 14 months of sales from both. (1) Robin had 40 shops; 6 were closed and their sales moved, in part, to nearby Kingfisher shops. (2) The two chains had different product categories, and the new list has only existed since July. (3) The commercial director wants "the year's growth, like for like". (4) The purchase contract provides for an extra payment to the former owners if Robin's shops grow by 8% **within the perimeter on the date of purchase**. (5) The person who knew Robin's categories leaves in three weeks.

Propose the model of the shop and product dimensions, say which numbers you publish and in what order you work. Point out what cannot be known.
:::
::: solucao
**Reading the case.** There are four problems with similar names. A shop that changes owner is an attribute that changes: type 2, valid from May. A shop that closes while its sales migrate is a split: no version repairs that. The new category is a change of ruler. The contract's perimeter is a fixed reading, on the date of purchase.

**Shop.** Type 2 for owner and region, the shop's key in the fact, and an attribute that never changes, `purchase_perimeter`, filled in on the date of the contract. It is type 0, and it exists so that nobody recalculates that list later. The exact definition of the perimeter comes from the contract, with the lawyers, and not from the data team.

**Product.** Keep each chain's old category and the new one, in separate columns. For the months before July, classify both chains' products under the new list. Where an old item splits into two new ones, measure on a sample, as they did with the ICD, and publish the conversion as an estimate.

**Numbers.** (a) Published sales, at the time. (b) Comparable sales: both chains added together over the 14 months, in the new grouping, with a notice that the past was redone. (c) The contract's perimeter, with a written rule. The growth of a Kingfisher shop that took in customers from a closed one doesn't separate merit from migration, and that gets written down.

**Order.** First the categories, because the knowledge walks out in three weeks. Then the perimeter list, because there is money and there are third parties. The comparable dashboard comes last.

**Marking, from 0 to 10.** Tells the four natures of the change apart (3). Freezes the perimeter and sends the definition to whoever answers for the contract (2). Publishes the conversion as an estimate, with a sample (2). Starts with what is about to be lost (1). Says what isn't known, above all the migration of customers (2). An answer that puts type 2 on everything and moves on stays at 3: it used the right tool on one of the four problems.
:::

## A piece of research that fits in a month
**Question.** What share of an attribute's changes does your dimension lose, and how late does it record those it sees?

**Method.** Choose two attributes, one calm and one restless. For thirty days, compare the stored versions with the change log at the source, with permission from whoever looks after it. Count changes, versions and the delay between the two dates. Compare with this lesson's formula.

**Threats to validity.** The source log may be incomplete. The thirty days may fall in a campaign season. If the result is worse than the formula, the likeliest candidate is change in clusters: test it by counting how many have another less than an hour away.

**What to do with the result.** If the loss changes no decision, write that in the table's definition and stop.

# lembrar
## What is proof, what is measurement and what is choice
**Proved here**, with the assumptions written down: periods that include the start and exclude the end cover each day once; a preserved total doesn't prove the right version; a dimension derived from the set of events doesn't depend on the order of arrival; the share of changes a picture sees, if they arrive at random.

**Measured by others:** the 32.1% fall that became 2.9% once the ruler was unified [@anderson2001, p. 20]; 5,565 municipalities that become 482 comparable areas [@ehrl2017, p. 216, 217].

**Choice:** which attributes deserve history, which reading the dashboard shows first, how long to keep it.

**How far we read.** The numbered techniques come from those who sell and teach them, the Kimball Group, and there is little independent measurement of them. A 2024 review, from Nicaragua, concludes that Kimball's types are widely used, nearly always with adaptations [@lanzas2024, p. 157]. It gathers few studies and doesn't measure results. Craig Stanfill compared five implementations of the type 2 load on a commercial platform and reports that they all grow with the machine. We read only the abstract, and the study was done in the environment it evaluates [@stanfill2012].

## The debate: more types, or a model with real time in it?
::: debate Number techniques or put time in the model
**For the types.** They are ordinary tables, which any database and any dashboard tool understand. The team talks in numbers, and the cost is known.

**For the temporal model.** Benhissen, Bentayeb and Boussaid point out that types 0 and 1 lose information, that type 3 doesn't serve repeated changes, because each one asks for another column, and that the small dimension solves a particular case [@benhissen2023, p. 42]. They put two times on each entity and **also on each link** between them. Ahmed and others propose a multidimensional model in which the analysis operations already carry time, and translate it into ordinary SQL; we read only the abstract [@ahmed2020].

**This lesson's reading.** The two sides answer different questions. The types say how to store. The temporal model says what the question means. Start with the second on paper, writing down the reading you want, and store it with the cheapest type that supports it.
:::

## Open problems
::: aberto When the measure itself changes
Goller and Berger draw attention to the other side: the formula of a measure also changes, like a recalibrated risk score, and the values before and after stop being comparable. They propose types of slowly changing measure, in the image of the dimensions. We read only the abstract [@goller2013]. **How to investigate:** in a company with a recalibrated score, count how many dashboards mix versions without notice. **Threat:** the count depends on the versions being recorded, and the problem lives where they aren't.
:::

::: aberto A change of shape, and not only of content
Columns are born, levels of a hierarchy disappear. In 2009, Golfarelli and Rizzi already separated changes of data from changes of schema in an overview of the field, and discussed open questions in the light of commercial tools; we read only the abstract [@golfarelli2009]. **How to investigate:** follow the changes of shape of a real dimension for a year and test how many old queries keep the same meaning, and not only whether they run.
:::

## What would make this lesson change its advice
- If your source already keeps reliable validity periods, copy them. Comparing pictures would only spoil a good history.
- If a study with several companies shows that the reading at the time is hardly ever asked for, type 2 by default stops paying for itself.
- If analytical engines come to refuse overlapping periods and gaps, part of the tests here becomes one line of a table definition.

## For Monday
Open your team's most used dimension and answer in writing: is the start date that of the world or that of the load? What happens to whoever disappears from the source? Which reading does the main dashboard show, and where does it say so? If the last answer is "nowhere", write a line of footnote today. The next step is getting two areas to use the same dimension, in [aula:conforme].
