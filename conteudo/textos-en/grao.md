# ideia
## The grain is a promise about the world, not a list of columns
The short part asked for a sentence: "one row is...". What is missing is what the sentence promises, because it promises more than it seems to.

Think of the things the table is meant to describe: the payments the clinic received, all of them. On the other side are the rows. The grain is the rule that ties each row to one thing.

::: definicao Grain of a table
Let $C$ be the set of things in the world that the table describes and $T$ the set of rows. The table has **grain** $C$ when there is a rule $g$, from rows to things, with two properties:
- **no repeats:** two different rows never point to the same thing;
- **no gaps:** every thing in $C$ has its row.
The **identifier** of the grain is a set of columns that says which thing it is, and from which no column can be removed without it ceasing to identify.
:::

The Kimball Group, which made the term popular, calls declaring the grain the central step of the design and treats it as a contract [@kimballgrain]. On another page it writes the correspondence in both directions: at the finest level, one row is one measured event, and one measured event is one row [@kimballfato]. It is the definition above, in the words of people who design.

The two properties fail in different ways. When the first breaks, the total grows. When the second breaks, it shrinks. You can test the first by looking at the table. You can't test the second: the missing row leaves no mark. Only a count that comes from outside, from the till or the source system, can expose it.

Notice too what the definition does **not** say. It doesn't mention a primary key, an `id` column or a data type. A table can have a perfect `id` and no declared grain at all.

## "One row per id" identifies everything and says nothing
It is the most common statement of grain in documentation, and the emptiest. Every `id` the database generates is unique. The sentence is true by construction and doesn't help anyone add anything up.

Karayannidis, in a 2026 paper not yet peer reviewed, gives this difference a name. For him, a table can have several correct grains, equivalent when it comes to identifying rows. One of them is the **natural grain**: the one that, while identifying, also says who the row is about and at what moment. The other identifies and stays silent. Both are right, and one says more [@karayannidis2026, p. 11].

| Statement | Does it identify? | Does it help you decide on a sum? |
|---|---|---|
| one row per `id` | yes | no |
| one row per contract and instalment | so people thought; the short part showed it doesn't | yes, if it were true |
| one row per payment received, with the receipt number | yes | yes |

A quick test for your sentence: read it aloud to someone who works at reception, without showing the table. If they can say which event creates a new row, the sentence works. If they ask "what's an id?", there is more work to do.

## Four traditions look for the grain in different places
The idea has more than one author, and they don't agree on where to start.

| Who | Where the grain comes from | What they call a mistake |
|---|---|---|
| Kimball Group | the business process; it is declared before choosing dimensions and measures | mixing grains in one table |
| Moody and Kortink, 2000 | the company's entity model, read from top to bottom | starting from the user's question |
| Wickham, 2014 | the unit observed in the study | storing different types of unit together |
| Karayannidis, 2026 | the declared meaning of the type, with rules to work out the rest | having no theory that checks the declaration |

The Kimball Group's four steps are process, grain, dimensions and measures, in that order [@kimballpassos]. Moody and Kortink criticise the starting point. People's questions change and are hard to foresee, they say, and designing from them leads to aggregating too early and losing information [@moody2000, p. 5-4]. Their route is to classify the entities that already exist. Those that record an event at a moment in time, with something that can be added up, become fact tables [@moody2000, p. 5-5].

The quarrel is smaller than it looks, because both sides tell you to keep the detail. The Kimball Group recommends starting at the **atomic** grain, the finest the process captures, because it stands up to questions nobody foresaw [@kimballgrain]. What changes is whom you ask first: the person who uses the data or the person who records it. The short part showed why it pays to hear both. The documentation said instalment, and the front desk recorded payments.

Wickham comes from statistics. In tidy data, each variable is a column, each observation is a row and each type of observed unit is a table; he notes that this is third normal form told in another language [@wickham2014, p. 4]. Among the five most common defects of a messy dataset he lists the one that appears in "Break it on purpose": several types of unit in the same table [@wickham2014, p. 5]. The lesson [aula:normal] looks after normal forms.

Karayannidis complains that, over three decades of use, grain has remained prose, with no definition and no rule for calculating it [@karayannidis2026, p. 1]. The rules he proposes for joins belong to [aula:joindup]. What matters here is a sentence of his that seems to contradict his own programme: grain is a declaration made by someone who knows the subject, and not something to be read off the columns [@karayannidis2026, p. 3]. The machine checks the sum. It is still people who say what a row is.

## The combination of the dimensions may not be the grain
Many people learn a shortcut: the grain is the combination of the dimension keys. Moody and Kortink write it as a rule, the key of the fact table is the union of the keys of its components [@moody2000, p. 5-3 and 5-7]. The shortcut fails in a very ordinary case.

::: experimento Two identical coffees on the same day
Lia bought two coffees on Tuesday, one in the morning and one in the afternoon. The table stores day, customer and product. Say how many different combinations there are, and what total comes out after "removing the duplicates".
```sql rodar
CREATE TABLE sales AS SELECT * FROM (VALUES
  ('Tue', 'Lia', 'coffee', 6), ('Tue', 'Lia', 'coffee', 6),
  ('Tue', 'Rui', 'cake', 9)) AS t(day, customer, product, amount);

SELECT count(*) AS row_count,
       count(DISTINCT (day, customer, product)) AS combinations,
       sum(amount) AS sold
FROM sales;

SELECT sum(amount) AS without_repeats
FROM (SELECT DISTINCT * FROM sales);
```
:::

Lia's two rows are identical, and neither is surplus. The thing in the world is the receipt, and its number didn't come along. Whoever "cleans" the table deletes a coffee that was paid for.

The way out is to bring the receipt number into the table, even with nothing else to say about it. The Kimball Group calls this a **degenerate dimension**: an identifier that stays in the fact table because there is nothing left to describe in a table of its own [@kimballdegenerada]. The name is alarming and the idea is modest. It is the column that lets you keep the promise.

## What the grain is not
- **A primary key.** That is a constraint the database can enforce. The grain is the meaning the key ought to protect. Keys are in [aula:rel].
- **The size of the detail.** "Fine" and "coarse" compare two grains. They don't say which one the table has.
- **A partition.** Splitting files by day is a storage choice and doesn't change what a row is. See [aula:particao].
- **A filter.** "Card payments only" changes the set $C$, not the rule. Write the filter into the sentence: "one payment received **by card**".

# imagine
## The album gets the rule right and hides who was left out
The party scene gets the main point right. No photo is wrong, and the count fails because nobody agreed what a page stands for.

It hides three things.

**Who wasn't photographed.** With one photo per person, the album has 80 photos. Did 80 people come, or 95, with 15 dodging the camera? The album doesn't know. That is the second half of the definition, the "no gaps" one, and no rule of assembly guarantees it.

**What "the same person" means.** At a party, you can recognise a face. In a table, "the same customer" depends on a register that may hold two codes for one person. Grain rests on an identity somebody has already decided.

**That families change too.** The album was made in one evening. Tables live for years. A couple separates, and the rule "one photo per family" starts to give another number without anyone touching it. "Line by line" comes back to this.

# preveja
## The sum survives a change of grain, and the average doesn't
At the clinic, the four payments add up to 250. Add by instalment, by contract or by payment: it is always 250. Now predict the average at the three grains.

```sql rodar
CREATE TABLE receipts AS SELECT * FROM (VALUES
  (1, 'C1', 1, 100), (2, 'C1', 2, 60), (3, 'C1', 2, 40),
  (4, 'C2', 1, 50)) AS t(payment, contract, instalment, amount);

SELECT 'payment' AS grain, count(*) AS n, sum(amount) AS total,
       round(avg(amount), 2) AS mean FROM receipts
UNION ALL
SELECT 'instalment', count(*), sum(v), round(avg(v), 2)
FROM (SELECT sum(amount) AS v FROM receipts
      GROUP BY contract, instalment)
UNION ALL
SELECT 'contract', count(*), sum(v), round(avg(v), 2)
FROM (SELECT sum(amount) AS v FROM receipts GROUP BY contract)
ORDER BY n DESC;
```

They are 62.50, 83.33 and 125. Nobody made a mistake. The money is the same, and what changed was the number of things it is divided by. "The average amount at the clinic is 125" is only a complete sentence when it says *per contract*. When two teams bring different averages and equal totals, the first hypothesis is the grain, ahead of any loading error.

## Moving only the edge of the groups also changes the story
There is a more treacherous bet. A shop started a campaign on Monday 2 March 2026. The day before, a Sunday, there was a street fair, and the shop sold 60 instead of the usual 10. The two charts below have one row per week. One starts the week on Monday, the other on Sunday.

```sql rodar
CREATE TABLE sales AS
SELECT d::DATE AS day,
       CASE WHEN d::DATE = DATE '2026-03-01' THEN 60
            ELSE 10 END AS amount
FROM generate_series(DATE '2026-02-22', DATE '2026-03-14',
                     INTERVAL 1 DAY) AS t(d);

SELECT (date_trunc('week', day + 1) - INTERVAL 1 DAY)::DATE
         AS sunday_week, sum(amount) AS total
FROM sales GROUP BY ALL ORDER BY 1;

SELECT date_trunc('week', day)::DATE AS monday_week,
       sum(amount) AS total, count(*) AS days
FROM sales GROUP BY ALL ORDER BY 1;
```

With Sunday weeks, the record of 120 falls in the week of the campaign. With Monday weeks, it falls in the week before. The campaign did nothing in either case: it was the fair that sold. The grain has the same name, "week", and the same size. Only the edge moved by one day.

Geography has studied this for decades, with neighbourhoods in place of weeks. It is the **modifiable areal unit problem**: the result of an analysis depends on how the space was carved up. Openshaw and Taylor split it in two. The **scale** effect comes from changing the size of the units. The **zoning** effect comes from changing the edges while keeping the number. Alisson Silva's dissertation, at the University of Brasília, presents both and explains why the first one misleads: when units are joined, the extremes disappear, the groups become alike and correlations tend to grow [@silva2019, p. 11-13].

Duque, Laniado and Polo, at EAFIT University in Colombia, built a test to measure how much a variable suffers from aggregation, and report that many studies need to aggregate even when fine data exists [@duque2018, p. 1-2]. Silva tested a method that tries to recover fine-level relationships from aggregated data. It reduced the problem and didn't remove it [@silva2019, p. 9]. The lesson for a table is direct: store the day, and leave the week to the query. And write, in the definition of "week", which day it starts on.

When the very sign of the comparison flips between grains, it has another name, and the lesson [aula:groupby] explains it.

## Three sentences that look like a grain
| Sentence | Why it misleads | Question that takes it apart |
|---|---|---|
| "one row per customer" | the table keeps versions, and a customer who moved house has two | how many rows does someone who moved have? |
| "one row per day" | there is one per day **and per shop** | two places on the same day give how many rows? |
| "one row per order" | cancelled orders leave the table | where is the order that fell through? |

The first is covered in [aula:scd]. The second is the most common. The third doesn't miscount what stayed, and still misleads anyone who wants the cancellation rate.

# rodar
## One grain reaches another when each piece has a single owner
The pyramid in the short part climbs from payment to contract. Not every pair of grains makes a pyramid. What decides it is one question: does each fine thing belong to **one** coarse thing?

::: definicao Finer than
Grain $A$ is **finer** than grain $B$ when each thing in $A$ belongs to exactly one thing in $B$. If neither is finer than the other, they are **incomparable**.
:::

::: teorema When one summary can be worked out from another
Imagine the most detailed record possible, with one value on each unit. The table of totals by $B$ can be worked out from the table of totals by $A$, whatever the values, if and only if $A$ is finer than $B$.
:::
::: demonstracao
**If it is finer, it works.** Each thing in $A$ has one owner in $B$. Add the totals of $A$ that share an owner. Each detailed unit went into a single total of $A$ and, through it, into a single one of $B$.

**If it isn't, it doesn't.** Then some thing in $A$ contains two units, $u$ and $v$, that fall into different things in $B$. Build two worlds. In the first, $u$ is worth 1 and all the rest 0. In the second, $v$ is worth 1 and the rest 0. The table by $A$ is the same in both, because $u$ and $v$ live together. The table by $B$ is different. No calculation on the first table gets both worlds right.
:::

The proof is this lesson's own. The idea of arranging summaries in this order belongs to Harinarayan, Rajaraman and Ullman, who in 1996 used the drawing of dependencies between summaries to choose which of them are worth keeping ready [@harinarayan1996].

The most common example of incomparable grains sits on any dashboard: week and month. The week of 29 June 2026 has two days in June and five in July. From a total per week, nobody can extract the total for July.

```svg alt="Four time grains. The day reaches the cut week, which reaches the week and the month. Week and month do not reach each other; the month reaches the year" legenda="Follow the lines upwards and add. Between week and month there is no path either way: neither can be worked out from the other. The yellow piece is the coarsest grain that still serves both."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><path d="M200 246V206" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M165 166L95 128" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M235 166L305 128" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M305 90V54" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M150 108H250" stroke="#fb8b8b" stroke-width="2" fill="none" stroke-dasharray="5 5"/><rect x="140" y="246" width="120" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="200" y="270" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">day</text><rect x="100" y="168" width="200" height="36" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" opacity="1"/><text x="200" y="192" fill="#facc15" font-size="15" text-anchor="middle">week cut by the month</text><rect x="35" y="90" width="115" height="36" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" opacity="1"/><text x="92" y="114" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">week</text><rect x="250" y="90" width="115" height="36" rx="6" fill="#17202c" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="307" y="114" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">month</text><rect x="250" y="18" width="115" height="36" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2" opacity="1"/><text x="307" y="42" fill="#f472b6" font-size="15" text-anchor="middle" font-weight="700">year</text><path d="M192 101l16 14M208 101l-16 14" stroke="#fb8b8b" stroke-width="3"/><text x="60" y="232" fill="#34d399" font-size="15" text-anchor="middle">up: add</text><text x="335" y="232" fill="#fb8b8b" font-size="15" text-anchor="middle">no way down</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M200 246V206L305 128V54"/></circle></svg>
```

::: experimento How many pieces a year has
The coarsest grain that serves both questions is the pair: the piece of a week that falls in one month. Count how many there are in 2026.
```sql rodar
WITH days AS (
  SELECT unnest(generate_series(DATE '2026-01-01',
    DATE '2026-12-31', INTERVAL 1 DAY))::DATE AS d)
SELECT count(*) AS days,
       count(DISTINCT date_trunc('week', d)) AS weeks,
       count(DISTINCT month(d)) AS months,
       count(DISTINCT (date_trunc('week', d), month(d)))
         AS pieces
FROM days;
```
:::

There are 53 weeks, 12 months and 63 pieces. The extra 10 are the weeks cut by a change of month. There were eleven changes within the year, and one of them, June's, fell on a Monday and cut nothing.

The reasoning holds for any pair of questions. A grain serves $B_1$ and $B_2$ when it determines both, and therefore when it determines the pair. The pair is the coarsest possible, and anything finer serves too. If the dashboard asks for week and month, storing 63 rows per shop is enough, and 365 also work. The difference is that days serve the next question, and pieces serve only these two.

Dyreson, Evans, Lin and Snodgrass took this into SQL: they proposed operations that move an instant from one granularity to another, from days to months, for instance, and extended the language to mix them [@dyreson2000]. We read the abstract.

## How much is lost on the way up, in numbers
The short part claimed that from 200 in two instalments there is no way back to the payments. You can measure the size of the loss by counting how many different stories produce the same summary.

::: teorema Stories behind a total
A total of $n$ whole pounds, paid in $k$ goes, with at least 1 pound in each, may have been paid in
$$ \binom{n-1}{k-1} $$
ways, counting the order.
:::
::: demonstracao
Line up the $n$ pounds. Between them there are $n - 1$ gaps. Choosing where each payment ends, except the last, means choosing $k - 1$ gaps for a cut. Each choice gives one story, and each story comes from a single choice.
:::

```python rodar
from itertools import product
from math import comb


def stories(total, times):
    parts = range(1, total + 1)
    return sum(sum(p) == total for p in product(parts, repeat=times))


print("10 in 3, by counting:", stories(10, 3), comb(9, 2))
for times in (2, 3, 6, 12):
    n = comb(199, times - 1)
    print(f"200 in {times:>2} goes: {n:.2g}")
```

With three payments, the contract for 200 has 19,701 possible stories. With twelve, it passes a hundred quadrillion. The summary doesn't keep a blurred version of the detail: it keeps a number compatible with all of them.

That explains why the choice isn't symmetrical. If you store the fine and need the coarse, you spend processing. If you store the coarse and need the fine, you go back to the source system and hope it still has the data. Moody and Kortink use the argument to put individual transactions in the central warehouse [@moody2000, p. 5-11].

The summary has its place. The Kimball Group suggests treating it like an index: something that speeds up the query, chosen by the machine, and that the person doesn't need to know exists [@kimballagregado]. If someone has to decide between `sales` and `sales_month`, the change of grain is a risk again. How much a summary saves is in [aula:oltp].

# linhas
## Lines 1 to 3: the count that matches may be lying
The lesson's test compares `count(*)` with `count(DISTINCT ...)`. It has a trap involving missing values, and the trap changes with the way you write it.

```sql rodar
CREATE TABLE receipts AS SELECT * FROM (VALUES
  (1, 'C1', 1), (2, 'C1', 2), (3, 'C1', 2),
  (NULL, 'C2', 1), (NULL, 'C2', 1)
) AS t(payment, contract, instalment);

SELECT count(*) AS row_count,
       count(DISTINCT payment) AS payments,
       count(DISTINCT (payment, contract)) AS with_contract,
       count(*) FILTER (WHERE payment IS NULL) AS no_number
FROM receipts;
```

With one column, `count(DISTINCT payment)` ignores the missing values and gives 3. With the pair in brackets, a missing value goes in as one more value, and DuckDB counts the pair `(NULL, 'C2')` once: 4. The same table seems to hold 3 or 4 things, and it has 5 rows. The lesson [aula:null] explains where this comes from. For the grain, the rule is short: **a column that identifies can't be missing**, and that gets its own test.

An honest daily check has four questions:

| Question | What it catches | Where the answer is |
|---|---|---|
| Does any row repeat the identifier? | money counted twice | in the table |
| Is the identifier missing from any row? | a row that slips past the first test | in the table |
| Is the identifier padded? | an extra column that hides the repeat | in the table, removing one column at a time |
| Is anything from the world missing? | an incomplete load | outside it: till, source, the day's count |

The third deserves an example. Someone tests the grain with contract, instalment **and load time**. Since the load stamps a different time on each row, the test always passes, even with the same instalment saved twice. A column created by the load itself never goes into the identifier.

## Data can disprove a grain, and can never choose one
If the short part discovered the grain by comparing counts, why not let the machine test every combination and return the right one? Because there are always combinations that are unique by chance.

::: experimento Chance identifies too
The table has five columns and no receipt number. A set is listed when no two rows match on it and no column can be removed. Watch what happens to the list as rows arrive.
```python rodar
from itertools import combinations
from random import Random

COLUMNS = ["shop", "month", "seller", "product", "method"]
RANGES = [40, 12, 6, 30, 4]


def identifiers(rows):
    found = []
    for k in range(1, len(COLUMNS) + 1):
        for group in combinations(range(len(COLUMNS)), k):
            if any(set(a) <= set(group) for a in found):
                continue
            seen = {tuple(x[i] for i in group) for x in rows}
            if len(seen) == len(rows):
                found.append(group)
    return ["+".join(COLUMNS[i] for i in g) for g in found]


def draw(how_many, rng=Random(4)):
    return [[rng.randrange(f) for f in RANGES] for _ in range(how_many)]


table = draw(800)
for n in (5, 20, 80, 800):
    print(f"{n:>3} rows:", identifiers(table[:n]))
```
:::

None of these combinations means anything. The columns were drawn at random. With 5 rows, even `shop` passes on its own. With 20, there are seven candidates for the grain. With 800, only the full set of five columns is left, which is the same as saying "the whole row", and a few more sales would knock that one down too.

::: teorema Chance of a combination being unique by accident
If a combination of columns can take $D$ equally likely values and the $n$ rows are independent, the chance of there being no repeat is
$$ \prod_{i=1}^{n-1}\left(1 - \frac{i}{D}\right) \approx e^{-n(n-1)/(2D)} $$
:::
::: demonstracao
Place the rows one by one. Row number $i + 1$ has to avoid the $i$ values already used, and the chance of that is $1 - i/D$. Multiply. The approximation swaps $1 - x$ for $e^{-x}$ and adds $1 + 2 + \cdots + (n-1) = n(n-1)/2$. It is good when $n$ is well below $D$.
:::

A combination with a thousand values passes the test with 8 rows 97% of the time, and with 100 rows less than 1% of the time. That is why the grain you discover in the sample table doesn't hold for the real one.

In wide tables, the problem becomes enormous. Heise and colleagues wrote an algorithm to find every minimal unique combination and recall that the task is NP-hard: no method is known that is fast in every case [@heise2013, p. 301]. In a public protein database, with 20 columns, they found 92 minimal identifiers. With 70 columns in one of the experiments, there were 125,144 [@heise2013, p. 309-310]. One of them may be the grain. The search doesn't say which.

The role of data is that of a counterexample. One repeat knocks down "one row per instalment" for ever. A thousand days without a repeat don't prove "one row per instalment". They prove that it hasn't happened yet.

## Keeping the promise is the loader's job
In the front desk's database, the primary key is enforced: the second identical row is refused. In many analytical warehouses, it is only a note. Snowflake's documentation says that, on standard tables, primary keys, uniqueness and foreign keys can be declared and aren't checked; what is enforced is the ban on missing values and, today, the `CHECK` constraint. On its hybrid tables, the primary key is required and enforced [@snowflake].

An unenforced declaration works as documentation, and that is where the risk lives. Whoever reads `PRIMARY KEY (contract, instalment)` believes it. That is what happened with the clinic's sentence. Declare the key **and** test it, at load time, with the `HAVING count(*) > 1` from [aula:joindup]. Where to hang the test is the subject of [aula:dbtteste], and what to do when it fails, of [aula:gate].

## What fits in the row: the measure has to live there
The third question in the short part is about the contract discount, which doesn't fit in the payment row. It is worth saying why.

The discount is *determined* by the payment: each payment has one contract, and each contract has one discount. You can write the value in the row. The trouble shows up in the sum, because the discount lives on the contract and arrives repeated on each of its payments. Moody and Kortink describe the same case: the discount on a sale with three items, copied down to the items, is counted three times [@moody2000, p. 5-7].

```svg alt="Three measures facing one payment row: the amount paid fits, the contract discount repeats and the part colour has no single value" legenda="The middle row is the table. What lives there can be added up. What lives above arrives repeated. What lives below has several values for one row."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="14" y="16" width="372" height="64" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" opacity="1"/><text x="28" y="42" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">contract</text><text x="372" y="42" fill="#e6edf3" font-size="15" text-anchor="end">contract discount</text><text x="28" y="67" fill="#a9b7c6" font-size="15" text-anchor="start">repeats: split or separate</text><rect x="14" y="94" width="372" height="64" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="28" y="120" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">payment</text><text x="372" y="120" fill="#e6edf3" font-size="15" text-anchor="end">amount paid</text><text x="28" y="145" fill="#a9b7c6" font-size="15" text-anchor="start">lives here: add it</text><rect x="14" y="172" width="372" height="64" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2" opacity="1"/><text x="28" y="198" fill="#fb8b8b" font-size="16" text-anchor="start" font-weight="700">each item</text><text x="372" y="198" fill="#e6edf3" font-size="15" text-anchor="end">part colour</text><text x="28" y="223" fill="#a9b7c6" font-size="15" text-anchor="start">does not fit: new table</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.6s" repeatCount="indefinite" path="M200 80V92"/></circle><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="1.6s" repeatCount="indefinite" path="M200 172V158"/></circle></svg>
```

For whatever lives higher up, there are three routes:

| Route | When | Price |
|---|---|---|
| Split it across the rows | the business has a rule for dividing it | the allocation becomes a piece of data that somebody has to defend |
| A table of its own, at the measure's grain | nobody knows how to divide it, or dividing makes no sense | a second table, with the grain in its name |
| Keep it as a description, never summed | it works as a filter: "contracts with a discount" | one day somebody sums it |

The Kimball Group recommends the first for the delivery charge on an order header, with a rule supplied by the business, so that the amount can be seen by product [@kimballrateio]. The condition for the split to add up, and what to do with the leftover penny, are proved in [aula:joindup]. This lesson adds a caveat: allocation *invents* detail. A delivery charge of 30 split over three items was not measured at 10 each. If someone concludes that the light item "costs 10 to deliver", the table will have answered a question nobody measured. Write "allocated by weight" in the column name.

## The grain changes without the table changing
For two years, each instalment at the clinic was paid in one go. The sentence "one row per instalment" was false in principle and true in all the data. Then the front desk began to accept part payments. No column changed. The program is the same.

```sql rodar
CREATE TABLE receipts AS SELECT * FROM (VALUES
  ('2026-01', 'C1', 1), ('2026-01', 'C2', 1), ('2026-01', 'C3', 1),
  ('2026-02', 'C1', 2), ('2026-02', 'C2', 2), ('2026-02', 'C3', 2),
  ('2026-03', 'C1', 3), ('2026-03', 'C1', 3), ('2026-03', 'C2', 3),
  ('2026-04', 'C1', 4), ('2026-04', 'C1', 4), ('2026-04', 'C2', 4),
  ('2026-04', 'C2', 4)) AS t(month, contract, instalment);

SELECT month, count(*) AS row_count,
       count(DISTINCT (contract, instalment)) AS instalments,
       round(count(*) / count(DISTINCT (contract, instalment)), 2)
         AS rows_per_instalment
FROM receipts GROUP BY month ORDER BY month;
```

The last column is a cheap alarm. While it stays at 1, the sentence holds. In March it rises to 1.5, and in April to 2. Store that ratio every day. It doesn't say who is right. It says on which day the front desk changed its practice, and whom you need to talk to.

# quebre
## Two grains in one table make a new grain that nobody asked for
The mixed table in the short part has a `level` column. It is proof that somebody noticed the problem and stopped halfway. With it, you can declare a grain that is kept to the letter: "one row per level and per thing at that level". The sentence is true. Every sum without `WHERE level = ...` is wrong.

This is the point at which meeting the definition isn't enough. The Kimball Group forbids the mixture and sends each proposed grain to its own physical table [@kimballgrain]. The practical reason is that the compulsory filter lives in people's heads. A table that you can only read correctly if you know something will one day be read by someone who doesn't.

There is an exception that looks like the mixture and isn't: the result of `GROUPING SETS`, with labelled subtotals, made for a screen and not to be added up again. It appears in [aula:groupby]. The danger starts when somebody saves it as a table.

## Sometimes one single thing won't do
All this text assumes that you can choose *the* thing. In processes with many parts, the choice loses something in every direction.

People who study process records, in **process mining**, run into this all the time. Classic methods require each event to belong to one case: an order, for example. But one invoice may cover three orders, and one order may have two invoices. Berti, Montali and van der Aalst sum up the three defects of forcing the choice [@berti2023, p. 7]:

| Defect | What happens | In this lesson's language |
|---|---|---|
| Deficiency | events with no case vanish, like the request that never became an order | a row is missing |
| Convergence | one event is copied into several cases | one thing has two rows |
| Divergence | the same step appears several times within a case, with no visible link | the row says less than what happened |

The first two are the two halves of the definition of grain, broken. Their review covers records that store the event linked to several objects at once, instead of choosing one. The authors themselves say that adoption in real analyses is still limited [@berti2023, p. 1]. In an ordinary warehouse, the equivalent is one fact per event and a table linking events to orders. Nobody escapes writing "one row is..." for each of the two.

## The world also delivers rows with different precision
There is a mixture that doesn't come from carelessness. A library receives donations and notes the genre. Almost everyone writes "crime novel" or "historical novel". Some volunteers write only "novel". The row is the same thing in every case, one book. What varies is how much is known about it.

Pedersen, Jensen and Dyreson studied this with medical diagnoses, where some records carry the exact code and others only the family of the illness. They reject the usual solution, which is to "clean" everything to a single level before storing it: that creates translation errors and hides the true quality of the data [@pedersen1999b, p. 1 of the PDF]. They propose storing each row at the precision it has and returning three answers [@pedersen1999b, p. 8 of the PDF]:

```sql rodar
CREATE TABLE donations AS SELECT * FROM (VALUES
  ('crime', 40), ('historical', 10), ('novel only', 30)
) AS t(genre, books);

WITH c AS (
  SELECT sum(books) FILTER (WHERE genre <> 'novel only') AS known,
         sum(books) FILTER (WHERE genre = 'novel only') AS vague
  FROM donations)
SELECT genre, books AS for_certain,
       books + vague AS at_most,
       round(books + vague * books / known, 1) AS weighted
FROM donations, c WHERE genre <> 'novel only'
ORDER BY books DESC;
```

Between 40 and 70 crime novels, with 64 as the weighted guess. Between 10 and 40 historical ones, with 16. The guess assumes that the vague books divide up like the known ones, and that is a bet: perhaps volunteers write only "novel" precisely when the book is historical and hard to classify. The three columns side by side say more than any one of them. Notice too that the column of maximums can't be added up: it would give 110 books, and there are 80.

The lesson for the design fits in one column: `precision`, with the values "genre" or "subgenre". There is still a single grain. What changes is what you can ask of each row.

## The finest grain is also the one that exposes most
"Store the finest grain the process records" is good advice for adding up. When the row is about people, it meets a limit.

```python rodar
from collections import Counter
from random import Random

RANGES = {"area": 10, "age": 60, "shift": 4, "job": 6}


def draw(how_many, rng=Random(5)):
    return [tuple(rng.randrange(f) for f in RANGES.values()) for _ in range(how_many)]


people = draw(600)


def alone(key):
    groups = Counter(key(p) for p in people)
    return sum(v == 1 for v in groups.values()) / len(people)


for n in range(1, 5):
    columns = ", ".join(list(RANGES)[:n])
    print(f"{alone(lambda p: p[:n]):>4.0%}  {columns}")


def by_decade(p):
    return p[0], p[1] // 10, *p[2:]


print(f"{alone(by_decade):>4.0%}  same, age in decades")
```

There is no name, document or phone number. Even so, with four everyday columns, 95% of the invented people are alone in their combination. Anyone who knows those four things about a neighbour can find their row. Coarsening the age helps and doesn't solve it.

```svg alt="Bars showing the share of people who are unique in the table: 0% with area alone, 38% with age, 78% with shift and 95% with job" legenda="People drawn at random by the program above. Each bar adds one column to the grain. The height is the share of people left alone in their combination."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="200" y="24" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">the more columns, the less company</text><path d="M20 206H380" stroke="#a9b7c6" stroke-width="2" fill="none"/><rect x="32" y="203" width="66" height="3" rx="4" fill="#34d399"/><text x="65" y="195" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">0%</text><text x="65" y="228" fill="#e6edf3" font-size="15" text-anchor="middle">area</text><rect x="120" y="149.0" width="66" height="57.0" rx="4" fill="#facc15"/><text x="153" y="141.0" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">38%</text><text x="153" y="228" fill="#e6edf3" font-size="15" text-anchor="middle">+ age</text><rect x="208" y="89.0" width="66" height="117.0" rx="4" fill="#f472b6"/><text x="241" y="81.0" fill="#f472b6" font-size="16" text-anchor="middle" font-weight="700">78%</text><text x="241" y="228" fill="#e6edf3" font-size="15" text-anchor="middle">+ shift</text><rect x="296" y="63.5" width="66" height="142.5" rx="4" fill="#fb8b8b"/><text x="329" y="55.5" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">95%</text><text x="329" y="228" fill="#e6edf3" font-size="15" text-anchor="middle">+ job</text></svg>
```

With real data, it is worse. De Montjoye and colleagues studied fifteen months of mobile phone records from one and a half million people. With the hour and the mast, four points of place and time identified 95% of them. The authors also coarsened the grain in space and time, and protection grew very slowly: the share of unique traces falls roughly with the 1/10 power of the resolution [@montjoye2013, abstract and results]. Making the grain ten times coarser multiplies uniqueness by about 0.8.

Brazilian law puts the question the other way round from ours. The principle of **necessity** limits the processing of personal data to the minimum needed for the purpose [@lgpd, art. 6, III]. Faced with it, "it may be useful one day" is not a purpose. What satisfies both sides is deciding the grain in writing, with the question beside it: which decision requires one row per person? If none does, the finest grain *that somebody can justify* is a different one. The legal reading belongs to your organisation's data protection team, and the lesson [aula:kafkaseg] covers personal data that has already been published in events.

## The row per person that the depot wouldn't send
The recycling cooperative, the people and the numbers in this scene are fictitious.

Tadeu plans the lorry routes. He has to decide whether the cooperative rents a third lorry, for £1,500 a month. He asked the three depots for "one row per collection, with who collected, the street and the time". Two sent it. Iracema, who coordinates the North depot, sent one row per day: "Monday, 1,240 kilos".

Tadeu wrote that he couldn't work with that. Iracema replied that it was the data there was. Yara, who looks after the table, knew it wasn't: the North's app records every sack.

There was a story behind it. Two years earlier, a list of weight per person had ended up on the canteen wall. At the bottom of the list were two women who did the streets with steps and sorted glass, which weighs little in the sack and cuts your hands. One of them left the cooperative. Iracema wasn't hiding inefficiency. She was keeping a promise she had made that week, and she didn't tell Tadeu because she assumed he wouldn't ask.

And Tadeu was right in what he said. From a total per day, nobody finds out on which street the lorry fills up. Here is one trip, with a lorry that carries 600 kilos:

```sql rodar
CREATE TABLE stops AS SELECT * FROM (VALUES
  (1, 'Harbour Street', 210), (2, 'Market Square', 260),
  (3, 'New Street', 90), (4, 'High Steps', 170),
  (5, 'Bell Passage', 80)) AS t(position, street, kg);

SELECT position, street, kg,
       sum(kg) OVER (ORDER BY position) AS on_lorry,
       greatest(0, sum(kg) OVER (ORDER BY position) - 600) AS left_over
FROM stops ORDER BY position;

SELECT sum(kg) AS day_total FROM stops;
```

It fills up at the fourth stop, and High Steps is left with sacks on the pavement. The total, 810, hides that. But notice what the table does **not** have. No column says who collected, and the question about the lorry was answered.

Yara took the two of them three possible grains, and not three opinions:

| One row is | What it answers | What it costs |
|---|---|---|
| one collection, with the person | everything, including what nobody asked | there is once more a file that becomes a list on the wall in two clicks |
| one day at the depot | how much came in | £1,500 a month decided in the dark |
| one stop of the lorry, to the nearest hour | where and when it fills up | it doesn't say whether the effort is fairly shared between people |

They settled on the third. Iracema asked for two more things, and both went into the text: the hour travels without the minutes, because with the rota in hand the minutes give away who was there; and a new question about people goes back to a conversation with the group, and not into a column.

The price arrived within three months. The cooperative wanted to know whether the weight being carried was hurting anyone, and the table didn't know. They had to measure again, for two weeks, with the agreement of the people who do the carrying. Tadeu had warned that this would happen, and said so without much kindness. He was right about the cost. Iracema was right about the list.

### Measuring the group has already been tested
Ethan Bernstein put something similar to the test in a mobile phone factory in China. Four production lines, drawn from 32, were given a curtain around them. Output of good parts per hour rose on those lines and stood still on the others [@bernstein2012, p. 22-27 of the manuscript]. Before the curtain, when supervisors were nearby, people hid the tricks that sped up the work and did it the official way, which was slower [@bernstein2012, p. 11 of the manuscript]. Each shift counts as a line. The numbers and the design of the study are in [aula:metricaspessoas].

The detail that matters here is about grain. Output went on being measured the whole time, **per line**. What the curtain removed was the view of each person. The group stayed answerable for a number, without the number having a name on it.

There is another choice of grain in the same paper. He had the output of 32 lines, hour by hour, for months. For the most cautious test, he squeezed it all into two values per line, one before and one after, because consecutive hours on the same line are not independent evidence [@bernstein2012, p. 26-27 of the manuscript]. The fine grain was for seeing. The coarse one was for not being fooled about how much evidence there was.

It is one factory, in one country, and the curtain is not a table. The bridge to the cooperative is this lesson's. Nor does the study license the opposite of what Tadeu wanted: it doesn't show that individual data is useless. If someone is carrying twice the load, the group total hides exactly the person who needs help.

::: exercicio Write the grain that answers
A chain of school canteens throws food away. The company that supplies the meals asks for "one row per child and meal, with name, class and what was left on the plate". The nutritionist offers the monthly total. You look after the table. Write your proposed grain and the message to both of them, in up to eight lines.
:::
::: solucao
One version: "The question is *which dish is left over, at which school and on which day*. I propose **one row per school, day and dish served**, with portions made and kilos that came back. With that, the company changes the menu and the quantity. The child's name changes none of those decisions, so it stays out. The monthly total won't do either: it can't separate fish day from pasta day. What we lose: we won't know whether one child eats little every day. That is a matter of care, the school is the one that sees it, and it doesn't go through this table. We start with two schools for three weeks, and the nutritionist checks the weighing."

**Marking, from 0 to 5.** Writes the question before the grain (1). The sentence "one row is..." is complete and can be tested (1). Refuses the name for lack of purpose, and not by accusing the company (1). Explains why the total won't do either (1). Says what is lost and who takes care of it (1).
:::

**One step up.** A principal reads "it's the data there is" as a signal, and not as a lie: she asks what happened the last time that data went round. Then she turns the solution into a rule, with the question written beside every table that is about people. Whoever runs the place looks back. Somebody put the list on the wall, nobody took it down that day, and no one in charge told the team that it wouldn't happen again. Iracema protected the group with the only means she had, which was the grain.

::: limite What this lesson doesn't guarantee
The experiments with random draws use independent columns and equally likely values. Real data has linked columns, and there the repeats appear sooner. The shares of unique people hold for the 600 invented here. In this search we didn't find a study that measures how often the documentation of analytical tables gets the grain wrong. The clinic's story is plausible and isn't a statistic.
:::

# agora
## Exercises from basic to qualifying level
::: exercicio Complete the sentence
For each table, write "one row is..." and the identifier: (a) class attendance, with student, subject and date; (b) the temperature of an oven, measured every ten minutes; (c) library fines, where the same book can be late twice.
:::
::: solucao
(a) "One student's attendance in one subject on one day", identified by all three. If the subject has two classes on the same day, the time is missing. (b) "One measurement of one oven at one instant", identified by oven and instant. With a single oven, the instant is enough today, and stops being enough the day they buy a second. (c) "One late return of one loan", identified by the loan. Book and person won't do, because the same person can return the same book late again.
:::

::: exercicio Find the row that breaks the sentence
The table says "one row per class and week". Write a query that returns only the classes and weeks that break the sentence, with the number of rows for each.
:::
::: solucao
```sql rodar
CREATE TABLE sessions AS SELECT * FROM (VALUES
  ('A', 1, 20), ('A', 2, 22), ('B', 1, 15), ('B', 1, 3),
  ('B', 2, 14)) AS t(class, week, present);

SELECT class, week, count(*) AS row_count,
       list(present ORDER BY present) AS amounts
FROM sessions
GROUP BY class, week
HAVING count(*) > 1;
```
The list of values helps you investigate. Two equal values suggest a repeated load. Here, 3 and 15 suggest two different things: perhaps an extra session. In that case the mistake is in the sentence, and not in the data.
:::

::: exercicio Quarter and week
The board wants sales by quarter, and operations by week. How many rows per shop does the coarsest grain that serves both have in 2026? Answer with a calculation and then check.
:::
::: solucao
There are 53 weeks and three changes of quarter within the year: 1 April, 1 July and 1 October. In 2026, none falls on a Monday, so each one cuts a week. That makes 53 + 3 = 56.
```sql rodar
WITH days AS (
  SELECT unnest(generate_series(DATE '2026-01-01',
    DATE '2026-12-31', INTERVAL 1 DAY))::DATE AS d)
SELECT count(DISTINCT (date_trunc('week', d), quarter(d)))
         AS pieces,
       count(DISTINCT (date_trunc('week', d), month(d)))
         AS with_month
FROM days;
```
The grain of week and month, with 63 rows, also serves the quarter, because each month lives in a single quarter. The reverse doesn't hold.
:::

::: exercicio The order's delivery charge
An order has a delivery charge of 30 and three items, of 100, 50 and 50. The table has one row per item. Propose two ways to store the charge and, for each, name a question it answers badly.
:::
::: solucao
**Split it by value:** 15, 7.50 and 7.50. The sum comes to 30. It answers "how much does it cost to carry this item?" badly, because nobody measured that. If the item worth 100 is a feather and the ones worth 50 are dumbbells, the split is upside down.

**An orders table, with the charge there:** the delivery total is exact and nothing was invented. It answers "what is the margin per product after delivery?" badly, since that requires a split. Whoever asks will have to choose the rule, in full view of everyone.

There is no single answer. There is an owner of the rule, and that name should be in the column's description.
:::

::: exercicio How many rows until the coincidence
A combination of columns has 10 thousand equally likely values. With how many rows does the chance of it *looking* like an identifier fall below a half?
:::
::: solucao
We want $e^{-n(n-1)/(2 \cdot 10000)} < 0.5$. Taking logarithms, $n(n-1) > 20000 \ln 2 \approx 13863$, which gives $n$ close to 118. The exact product gives one more row:
```python rodar
def looks_like_key(rows, values):
    chance = 1.0
    for i in range(rows):
        chance *= 1 - i / values
    return chance


n = 1
while looks_like_key(n, 10_000) >= 0.5:
    n += 1
print(n, round(looks_like_key(n, 10_000), 3))
```
A sample of a hundred rows, which seems generous, still lets a false key through more than half the time.
:::

::: exercicio Qualifying level: the smallest grain for a set of questions
An organisation has questions $B_1, \dots, B_m$, each asking for totals at one grain. (a) Prove that there is a coarsest grain that serves them all and say which it is. (b) Show that it can have many more rows than each summary on its own. (c) Now add a constraint: no row may correspond to fewer than five people. What happens to the existence claim? Discuss a defensible decision.
:::
::: solucao
(a) A grain $A$ serves $B_i$ when it is finer than $B_i$, by the lesson's theorem: the thing in $A$ determines the one in $B_i$. Serving all of them means determining the list $(b_1, \dots, b_m)$. Take as the grain $P$ the lists that actually occur. $P$ determines each $b_i$, so it serves them all. And any $A$ that serves them all determines the list, so it is finer than $P$. Therefore $P$ is the coarsest.

(b) The number of rows in $P$ is the number of lists that occur. It lies between the largest of the summaries and the product of them all. With week and month, 63 against 53. With area, age, shift and job, up to 14,400 combinations against 60 for the largest single summary. Columns that move together, like week and month, cost little. Independent columns cost the product.

(c) The grain $P$ may stop being allowed, and every finer grain with it: putting fewer people in each row is what finer grains do. So there may be **no** grain that serves every question and respects the limit. The defensible ways out are: drop a question; coarsen one of them, with the loss in writing; or publish two separate summaries instead of a joint one. The third needs care, because subtracting summaries from each other can isolate a small group. A hidden cell with 4 people comes to light if the total and the other cells are published.

**Marking, from 0 to 10.** Proves that the list serves (2) and that it is the coarsest (2). Counts the rows and notes the role of dependence between columns (2). Sees that existence fails (2). Defends a way out by saying who loses, and spots the subtraction risk (2).
:::

## A study that fits in three weeks
**Question.** For what share of your organisation's analytical tables does a grain sentence exist, and for what share is it true?

**Method.** Draw 40 tables used in reports. For each one, copy the grain sentence from the documentation or note "none". Ask two people, without talking to each other, to write the sentence from the table. Test all three with a query.

**Data.** Four counts: no sentence; a false sentence; a true and empty sentence, of the "one row per id" kind; a true and useful sentence. Add how often the two people agreed.

**Threats.** Both may agree on the mistake. Report tables don't represent the rest. A sentence that is true today may fall tomorrow, so repeat the test on data from six months ago.

**What to do with the result.** Don't publish the list by team. Publish the mended sentences.

# lembrar
## What is proved, what was measured and what is a choice
| Claim | What kind it is |
|---|---|
| One summary can be worked out from another if, and only if, the first is finer | proved in this lesson |
| Week and month don't reach each other; the pair serves both | proved, and counted for 2026 |
| A combination of columns looks like a key by chance when there are few rows | proved for independent columns |
| Four points of place and time identify 95% of people | measured in one country, with mobile phone data [@montjoye2013] |
| Less individual exposure, with the group measured, produced more | measured in one factory [@bernstein2012] |
| Declare the grain before the dimensions | a recommendation from people who design [@kimballpassos] |
| Store the finest grain | a choice: it wins future questions and increases exposure |

**How far we read.** Of this lesson's 20 works, two were read only in abstract. Six are short pages from the Kimball Group, read in full: they say what the group recommends, and not what was measured.

::: debate Always the finest?
**For.** Detail answers questions that don't exist yet, and a summary doesn't go back. That is the Kimball Group's position [@kimballgrain] and also that of Moody and Kortink, who criticise where its method starts [@moody2000, p. 5-11].

**Against.** Detail about people is stored risk, and the law asks for a purpose [@lgpd, art. 6, III]. Detail nobody understands costs too: the click table with nine types of event has no grain sentence that fits on one line.

**What would settle it.** The question each row answers, in writing, and what happens to that row in five years. For money and stock, the fine grain usually wins. For people, it is whoever wants the row per person who has to explain.
:::

## Open questions
::: aberto Finding the grain the person meant
Algorithms find the identifiers the data allows, sometimes more than a hundred thousand of them [@heise2013, p. 310]. Karayannidis holds that no procedure recovers the intended grain from the schema alone [@karayannidis2026, p. 42]. Can the candidates be ranked by the chance of being the true one? **Method:** tables with the grain declared by the people who created them, column names and a model that ranks. **Data:** open catalogues with declared keys. **Threat:** declared keys are usually `id`, exactly the answer that doesn't help.
:::

::: aberto Noticing the change before the error
The ratio of rows to identifiers flags the change on the day it arrives. Is there an earlier signal, in the text of a new rule or in an altered screen? **Method:** link changes in the source system to breaks of uniqueness in the loads. **Threat:** the breaks are rare, and few organisations keep both histories.
:::

::: aberto Events with many owners
Records linked to several objects avoid choosing a case, and adoption in real analyses is still small [@berti2023, p. 1]. What isn't known is whether people add up better or worse when the link is in view. **Method:** the same questions on the two formats, with randomly drawn groups. **Threat:** people who already know ordinary tables start ahead on one of the sides.
:::

## Where to take this
- In [aula:fato], the same reality is stored at three grains of time: the event, the snapshot and the process.
- In [aula:scd], the question "one row per customer?" gets the answer "one per version".
- In [aula:joindup], the join changes the grain without asking permission, and there is a method to work out the new one.
- In [aula:confirmarorigem], the conversation with whoever records the data becomes a written agreement.

The sentence to keep is the same as in the short part, with a little added: before you create the table, complete "one row is..." and ask **"who can tell me that this is false?"**. At the clinic, it was reception.
