# ideia
## The total after the join is a weighted sum
The short part showed the symptom: 300 where 100 should be. The cause fits in one formula, and the formula also says when the error stays out of sight.

A **measure** is a numeric column that someone will add up, count or average. Its **grain** is the thing that has one value of that measure: labour has one value per job, the price has one value per part. Call $x_g$ the value of the measure for entity $g$, and $m_g$ the number of times $g$ appears in the result of the join.

::: definicao Multiplicity and grain
In a query $Q$, the **multiplicity** $m_g$ is the number of rows of $Q$ that carry entity $g$. The sum is at the right grain when $m_g = 1$ for every entity the question means to include.
:::

The sum the database works out goes over rows, and each entity goes in as many times as it appears:

$$ \sum_{\text{rows}} x = \sum_g m_g \, x_g \qquad\text{and the error is}\qquad \sum_g (m_g - 1)\, x_g $$

Mahran uses this account, from 2026, to define when a SQL aggregate is right: each entity at the measure's grain appears once in the relation the aggregate reads [@mahran2026, p. 2]. Three situations follow:
- $m_g > 1$: the value was repeated, and the total grows (if $x_g$ is positive).
- $m_g = 0$: the entity vanished in the join, and the total shrinks. This is what a `JOIN` does to a job that used no parts.
- Both at once: one job repeated and another lost. The errors have opposite signs and may cancel out.

The third case is the most treacherous. Look at the example, with three jobs of 100, 100 and 80.

::: experimento The right total for the wrong reason
Before you run it, say how many rows the join returns and which jobs are in it.
```sql rodar
CREATE TABLE jobs AS SELECT * FROM
  (VALUES (1, 100), (2, 100), (3, 80)) AS t(id, labour);
CREATE TABLE parts AS SELECT * FROM
  (VALUES (1, 'tyre'), (1, 'cable'), (3, 'saddle'))
    AS t(job_id, part);

SELECT (SELECT sum(labour) FROM jobs) AS correct,
       sum(j.labour) AS joined,
       count(*) AS line_count,
       count(DISTINCT j.id) AS jobs
FROM jobs AS j JOIN parts AS p ON p.job_id = j.id;
```
:::

The total matches: 280 and 280. The row count matches too, 3 and 3. Even so, job 1 went in twice and job 2 did not go in at all. Anyone who groups this result by customer will see two wrong customers under a right grand total. Only the last column, 2 distinct jobs where there were 3, gives the problem away. That is why the check in the challenge, which compares totals, is necessary and not sufficient: add the count of distinct entities to it.

## The theory calls this summarisability
The subject has an ugly name and a long history. **Summarisability** is the property that lets a coarse total be worked out correctly from finer totals. According to the review by Hachicha, Kit and Darmont, the notion came from Rafanelli and Shoshani, in statistical databases, and Lenz and Shoshani took it to data warehouses with three conditions [@hachicha2013, p. 2-3]:

| Condition | In words | How the join breaks it |
|---|---|---|
| Disjointness: the hierarchy is strict | each piece belongs to one group only | a job linked to three parts goes in three times |
| Completeness | every piece belongs to some group | the job with no parts vanishes in the `JOIN` |
| Type compatibility | the operation makes sense for the measure | adding temperatures, or adding balances from different months |

The first two correspond to $m_g > 1$ and $m_g = 0$. The third is of another kind: no row count detects it, because the problem is what the measure means. Italiano describes this distinction in a master's dissertation at the University of São Paulo with **additive** measures, which add up along any dimension, **semi-additive** ones, such as a balance, which adds up across accounts and not over time, and **non-additive** ones, such as a margin in per cent [@italiano2002, p. 33-35]. The lesson [aula:fato] deals with that third case. Here we stay with the first two.

Pedersen, Jensen and Dyreson write the same requirement from another angle, that of someone who wants to reuse totals already worked out: the paths of the hierarchy must have the same length, they cannot skip levels, each child has one parent only, and the relationship between fact and dimension is many to one. And they warn that real data often breaks these requirements; their case is a hospital, where one patient has several diagnoses [@pedersen1999, p. 2 of the PDF].

## Four schools, four places to put the rule
People who study the problem agree on the symptom and disagree on where the guarantee should live.

| Who | Where the rule is | What the check needs to see |
|---|---|---|
| Pedersen and colleagues, 1999 | in the data: transform the hierarchy until it behaves | the instances of the dimension |
| Simon and colleagues, 2021 | in properties noted on each column, carried from query to query | the metadata and the propagation rules |
| Karayannidis, 2026 | in the type of the table: the grain is declared and worked out step by step | the schema, with no data read |
| Mahran, 2026 | in the data the query reads, with its filters | the rows, with no declaration |

The disagreement is productive because each school points at the blind spot of the one before. Simon and colleagues note that the classic conditions assume that the measure depends on all the dimensions of the table, and that stops being true precisely after a join that puts a coarser measure next to a finer one [@simon2021, p. 7]. Karayannidis criticises testing on data: it shows that the defect exists in that data and never that it is absent [@karayannidis2026, p. 2]. Mahran answers from the other side: layers that depend on declarations do not help someone handed a raw database where nobody declared anything [@mahran2026, p. 1 and 4]. In the line-by-line part we shall see that the last two positions answer different questions, and that you can prove where they meet.

## Fan, chasm and bridge: three shapes of the same defect
The defect appears in three table designs.

**Fan trap.** A measure from the "one" side is added up after joining the "many" side. This is the case in the lesson. The multiplicity is the number of children.

**Chasm trap.** One parent has two kinds of children unrelated to each other, and the query joins both at once. Each child of one kind meets all those of the other.

**Bridge.** A table links many to many, such as product and tag. The price of the product is repeated once per tag.

```svg alt="Grid of three parts by two payments for job 1. Each of the six cells carries the labour charge of 100" legenda="Each cell is a row of the join. Count the cells to see how many times the labour goes in; count the columns to see how many times each part goes in."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="24" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">job 1: labour 100</text><text x="190" y="56" fill="#c084fc" font-size="16" text-anchor="middle" font-weight="700">cash 90</text><text x="300" y="56" fill="#c084fc" font-size="16" text-anchor="middle" font-weight="700">card 70</text><text x="116" y="93" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">tyre 30</text><rect x="138" y="68" width="104" height="40" rx="6" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="190" y="94" fill="#34d399" font-size="16" text-anchor="middle">+100</text><rect x="248" y="68" width="104" height="40" rx="6" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="300" y="94" fill="#34d399" font-size="16" text-anchor="middle">+100</text><text x="116" y="139" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">brake 20</text><rect x="138" y="114" width="104" height="40" rx="6" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="190" y="140" fill="#34d399" font-size="16" text-anchor="middle">+100</text><rect x="248" y="114" width="104" height="40" rx="6" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="300" y="140" fill="#34d399" font-size="16" text-anchor="middle">+100</text><text x="116" y="185" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">cable 10</text><rect x="138" y="160" width="104" height="40" rx="6" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="190" y="186" fill="#34d399" font-size="16" text-anchor="middle">+100</text><rect x="248" y="160" width="104" height="40" rx="6" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="300" y="186" fill="#34d399" font-size="16" text-anchor="middle">+100</text><text x="200" y="230" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">6 rows: labour ×6</text><text x="200" y="252" fill="#e6edf3" font-size="15" text-anchor="middle">each part ×2, each payment ×3</text></svg>
```

Suppose the workshop also keeps the payments, and that job 1 was paid in two goes. Three parts and two payments form six rows. The labour goes in six times, each part goes in twice and each payment goes in three times. None of the three measures comes out right, and neither of the two child tables, on its own, would give you a clue.

Take care with the names when you read other texts. Mahran calls the multiplication of two children a chasm and notes that a parent missing one of the children drops out of the join [@mahran2026, p. 3]. Karayannidis keeps that word for the loss of data and calls the case of two joined fact tables a fan [@karayannidis2026, p. 1-2]. Both describe real things. In a conversation at work, say "repeats" or "loses", and say which measure: it is safer than the name of the trap.

The three shapes are relatives of the connection trap, which Codd described in 1970 and which the lesson [aula:join] presents. There, the join made up a *relationship* that did not exist. Here, the matches may all be true. What does not exist is the *money* repeated in each one.

## What is not this defect
Four neighbours produce a larger total and need a different repair.

| Neighbour | What happens | How to tell it apart |
|---|---|---|
| Duplicate record at the source | the same job was recorded twice | the repetition exists before any join |
| One thing with two codes | "Sun Cycles" and "Sun Cycles Ltd" | the key is unique, and there are still two rows for one company |
| Semi-additive measure | balances from different months added up | each row is right, and the sum has no meaning |
| Repetition on purpose | "how many parts per 100-pound job" | the question wants to count parts |

The last is the most important. Repeating rows is not wrong in itself. In one week of queries from reporting tools on a commercial cloud, 16% of the joins returned more rows than the larger of their inputs [@szlang2025, p. 5131, table 10]. The authors measured size, not correctness: the number says that joins that grow are routine, and not that 16% of the reports are wrong. The defect is born when the measure being added lives at a coarser grain than the rows.

# imagine
## The stapled receipt gets the mechanism right and hides the original
The scene gets the main point right: the copy is not new money, and the sum of the copies grows without anyone making an arithmetic mistake.

It misleads in three places.

**On paper, you can recognise the copy.** The original has ink, the copy has a shadow. In the result of a join, the three rows are identical in everything that concerns the job. There is no "first" and no "real" one. Any repair that picks one of the rows needs a rule that the query does not have, so a good repair avoids the copy instead of trying to recognise it afterwards.

**There is only one kind of attachment.** The workshop stapled receipts to parts. If it also stapled to each part a copy of every proof of payment, the pile for job 1 would have six sets. Someone looking at six sheets could not say whether they were six parts, six payments or three times two.

**The scene only adds up.** If the person at the end of the month worked out the average of the receipts instead of the sum, the result would be a number between 80 and 100, looking like a right answer. The next part shows that this is where intuition fails most.

# preveja
## Each aggregate reacts to repetition in its own way
Predict six figures: count, sum, average, minimum, median and count of distinct jobs. Which ones change when the jobs table is joined to the parts table?

```sql rodar
CREATE TABLE jobs (id INTEGER, labour INTEGER);
INSERT INTO jobs VALUES (1, 100), (2, 80), (3, 100);
CREATE TABLE parts (job_id INTEGER, part VARCHAR);
INSERT INTO parts VALUES (1, 'tyre'), (1, 'brake'), (1, 'cable'),
  (2, 'chain'), (3, 'saddle');

SELECT '1 before' AS stage, count(*) AS n, sum(labour) AS total,
  round(avg(labour), 2) AS mean, min(labour) AS minimum,
  median(labour) AS median, count(DISTINCT id) AS jobs
FROM jobs
UNION ALL
SELECT '2 after', count(*), sum(labour),
  round(avg(labour), 2), min(labour),
  median(labour), count(DISTINCT id)
FROM jobs JOIN parts ON job_id = id
ORDER BY stage;
```

The count and the sum changed a lot. The mean changed little, from 93.33 to 96. The minimum and the count of distinct jobs did not change. The median stayed the same by luck: if job 2 had four parts, it would fall.

Yan and Larson split the aggregates into two classes when they studied how to bring a grouping forward. Those in **class C** need to be multiplied by the count of repeated rows, which they call the duplication factor: `SUM` and `COUNT`. Those in **class D** are insensitive to that factor: `MIN`, `MAX` and the aggregates with `DISTINCT` [@yan1995, p. 348]. The article puts the average in class D, and that holds only when all the rows in a group are repeated the same number of times. Eich, Fender and Moerkotte, who took the theory up again, put the average among those sensitive to duplication [@eich2017, p. 3 of the PDF]. The disagreement disappears once you look at the condition, and the condition has a formula.

::: teorema The drift of the mean
Let $x_1, \dots, x_n$ be the values of the entities and $m_1, \dots, m_n \ge 1$ their multiplicities. The mean worked out after the join is
$$ \bar{x}_{\text{after}} = \bar{x} + \frac{\operatorname{cov}(m, x)}{\bar{m}} $$
where $\bar{x}$ and $\bar{m}$ are plain means over the entities and the covariance divides by $n$.
:::
::: demonstracao
The mean after the join is $\sum_i m_i x_i \,/ \sum_i m_i$. Divide numerator and denominator by $n$: you get $\overline{mx} / \bar{m}$. By the definition of covariance, $\overline{mx} = \bar{m}\,\bar{x} + \operatorname{cov}(m, x)$. Substitute and cancel.
:::

The mean goes wrong only if the repetition is related to the value. If expensive jobs tend to have more parts, the mean goes up. If they have fewer, it goes down. If the number of parts has no linear relationship with the price, the mean comes out right, even with an absurd total. It is a case where checking the total reports an error and checking the mean does not.

::: experimento The average class of someone who studies in it
A school has three classes, with 10, 20 and 60 students. The mean is 30 per class. What mean comes out after joining classes to enrolments?
```sql rodar
CREATE TABLE classes AS SELECT * FROM
  (VALUES (1, 10), (2, 20), (3, 60)) AS t(id, students);
CREATE TABLE enrolments AS
  SELECT id AS class_id, n FROM classes, range(60) AS r(n)
  WHERE n < students;

WITH m AS (
  SELECT t.students AS x, count(*) AS m
  FROM classes AS t JOIN enrolments AS e ON e.class_id = t.id
  GROUP BY t.id, t.students
)
SELECT avg(x) AS per_class,
       round(sum(m * x) / sum(m), 2) AS after_the_join,
       round(avg(x) + covar_pop(m, x) / avg(m), 2) AS by_formula
FROM m;
```
:::

Neither number is false. Thirty is the mean of the classes. A little over 45 is the mean that a person drawn at random from the students would find around them. The join changed the question without saying so. Statistics studies the phenomenon as **size-biased sampling**: Patil and Rao show, for example, that asking students how many brothers and sisters they have overestimates the average size of families, because large families are more likely to be in the room [@patil1978]. Hyde and Fremlin reach the same point starting from SQL. In a join of customers with orders, the average age weights each customer by the number of orders, and which average is right depends on what the number is for [@hyde2024, p. 5-6].

## The wrong number seldom looks wrong
The workshop story helps beginners because the total triples. In practice the excess tends to be discreet. The best measurement we found comes from an audit of reference queries, those written by annotators to serve as the answer key for systems that translate questions into SQL.

Mahran tested, on the data itself, whether the rows read by each aggregate were repeated. In the BIRD set, 4.2% of the 1,534 development queries had an answer key distorted by repetition. Among answers with a single number, the wrong key was, at the median, 6.3 times the right one. In the training set, the median was 1.6 times [@mahran2026, p. 4-5]. And in 17% of the questions studied in depth the excess changed the answer by less than 10% [@mahran2026, p. 10]. In a company data warehouse, with queries taken from real logs, 22 of 92 answer keys were distorted, about 24% [@mahran2026, p. 5-6].

Read this with the limits of the study. It is the work of a single author, still a preprint on arXiv. Two language models decided whether the question meant to count repeats, and they agreed in 95% of the cases [@mahran2026, p. 4]. The company sample has two databases. There is, however, an independent check: the BIRD team revised the set on its own account, without using the audit, and changed the answer to 44% of the questions the audit points at, against 16% of the others [@mahran2026, p. 5].

Errors in the answer key do not come only from repetition. Jin and colleagues, with human experts making the final decision, found some annotation error in 52.8% of a sample of the same BIRD, adding up all causes [@jin2026, p. 1-2]. What matters for this lesson is where the error was: in the answer key of a set that served as the yardstick for a hundred systems [@jin2026, p. 3], and not in a learner's draft.

## Predicting with three questions
Before you write `sum`, answer:
1. **What is one row of this result?** Complete the sentence, as the lesson [aula:grao] asks. After joining jobs and parts, "one row is one part used in one job".
2. **This measure has one value per what?** Labour, per job. The price, per part.
3. **Are the two answers the same thing?** If so, add up. If the row is finer than the measure, there is repetition. If the row is coarser, someone already added up before you, and you need to know how.

Question 2 is the one people skip, because the column name does not answer it. Does `shipping` have one value per order or per item? Both designs are common. In the same study, the information that most reduced the models' errors was exactly this: saying the grain of each measure and how many rows each join repeats. In the study's synthetic set, generic warnings such as "one order can have many items" helped no more than plain statistics per column [@mahran2026, p. 8 and 11].

# rodar
## Two kinds of child spoil three totals at once
Go back to the workshop and add the payments table. Job 1 was paid in two goes, one in cash and one by card. The true totals are 280 for labour, 150 for parts and 430 for payments, and 280 + 150 = 430: the workshop received everything it charged.

::: experimento Join everything and lose the balance
Write down the four numbers you expect before you run it. Job 1 has 3 parts and 2 payments.
```sql rodar
CREATE TABLE jobs (id INTEGER, labour INTEGER);
INSERT INTO jobs VALUES (1, 100), (2, 80), (3, 100);
CREATE TABLE parts (job_id INTEGER, part VARCHAR,
  price INTEGER);
INSERT INTO parts VALUES (1, 'tyre', 30), (1, 'brake', 20),
  (1, 'cable', 10), (2, 'chain', 50), (3, 'saddle', 40);
CREATE TABLE payments (job_id INTEGER, method VARCHAR,
  paid INTEGER);
INSERT INTO payments VALUES (1, 'cash', 90), (1, 'card', 70),
  (2, 'cash', 130), (3, 'cash', 140);

SELECT count(*) AS line_count, sum(j.labour) AS labour,
       sum(p.price) AS parts_total, sum(y.paid) AS paid
FROM jobs AS j
JOIN parts AS p ON p.job_id = j.id
JOIN payments AS y ON y.job_id = j.id;
```
:::

Labour went from 280 to 780, parts from 150 to 210 and payments from 430 to 750. The factors differ: for job 1, labour was multiplied by 6, each part by 2 and each payment by 3. There is no single number by which to divide the report. And the relation that served as a cross-check, charged equals received, became 990 against 750, a gap that sends someone looking for a bad debt that never was.

## Four repairs that reach the same total
There is more than one right way. The block repeats the set-up and solves the problem in four ways.

::: experimento The same 280, 150 and 430, four times
Compare the text of the queries, and not only the results. Which one would you understand six months from now?
```sql rodar
CREATE TABLE jobs AS SELECT * FROM
  (VALUES (1, 100), (2, 80), (3, 100)) AS t(id, labour);
CREATE TABLE parts AS SELECT * FROM
  (VALUES (1, 'tyre', 30), (1, 'brake', 20), (1, 'cable', 10),
    (2, 'chain', 50), (3, 'saddle', 40))
    AS t(job_id, part, price);
CREATE TABLE payments AS SELECT * FROM
  (VALUES (1, 'cash', 90), (1, 'card', 70), (2, 'cash', 130),
    (3, 'cash', 140)) AS t(job_id, method, paid);

SELECT 'add up first' AS way, sum(j.labour) AS labour,
       sum(p.total) AS parts_total, sum(y.total) AS paid
FROM jobs AS j
LEFT JOIN (SELECT job_id, sum(price) AS total
  FROM parts GROUP BY job_id) AS p ON p.job_id = j.id
LEFT JOIN (SELECT job_id, sum(paid) AS total
  FROM payments GROUP BY job_id) AS y ON y.job_id = j.id
UNION ALL
SELECT 'subquery', sum(labour),
  sum((SELECT sum(price) FROM parts WHERE job_id = j.id)),
  sum((SELECT sum(paid) FROM payments WHERE job_id = j.id))
FROM jobs AS j
UNION ALL
SELECT 'stack', sum(work), sum(price), sum(paid)
FROM (SELECT labour AS work, 0 AS price, 0 AS paid FROM jobs
      UNION ALL SELECT 0, price, 0 FROM parts
      UNION ALL SELECT 0, 0, paid FROM payments)
UNION ALL
SELECT 'distinct key', sum(DISTINCT j.id * 1000 + labour)
    - sum(DISTINCT j.id * 1000),
  (SELECT sum(price) FROM parts),
  (SELECT sum(paid) FROM payments)
FROM jobs AS j JOIN parts AS p ON p.job_id = j.id;
```
:::

| Way | When it serves | What it costs or risks |
|---|---|---|
| Add up before joining | almost always; it is the standard repair | a filter on parts has to move inside the brackets |
| Subquery per row | few measures, databases that turn it into a join | it gets long and may get slow |
| Stack with `UNION ALL` | combining facts unrelated to each other | needs zeros or nulls in the columns that do not apply |
| Key inside the `DISTINCT` | a tool that generates SQL and cannot change the join | needs a unique key and numeric room, as we shall see |

The third deserves attention because it solves a case that the join does not. If parts and payments have only the month in common, group each table by month and stack them, or join the two summaries. Stacking also keeps a month that exists on one side only.

## When the question only filters, don't join
Many cases disappear with one observation: the table on the "many" side is often in the query only to **choose** the jobs, and none of its columns appears in the result. "How much was the labour on jobs that used some part of 20 pounds or more?" asks for no data about parts.

```sql rodar
CREATE TABLE jobs AS SELECT * FROM
  (VALUES (1, 100), (2, 80), (3, 100)) AS t(id, labour);
CREATE TABLE parts AS SELECT * FROM
  (VALUES (1, 'tyre', 30), (1, 'brake', 20), (1, 'cable', 10),
    (2, 'chain', 50), (3, 'saddle', 40))
    AS t(job_id, part, price);

SELECT sum(j.labour) AS with_join
FROM jobs AS j JOIN parts AS p ON p.job_id = j.id
WHERE p.price >= 20;

SELECT sum(j.labour) AS with_exists FROM jobs AS j
WHERE EXISTS (SELECT 1 FROM parts AS p
  WHERE p.job_id = j.id AND p.price >= 20);
```

`EXISTS` answers yes or no for each job, and never returns the job twice. It is the semijoin that the lesson [aula:join] defines. The defect here is harder to see than in the rest of the lesson, because it depends on the filter: with `p.price >= 25`, no job would have two approved parts, the join would give the right total, and the query would pass review. One day someone changes the limit to 20.

## The symmetric sum keeps the key inside the number
The fourth repair looks like a trick, and reporting tools use it in production. The Looker documentation, for example, describes the idea: generate a large, unique number for each primary key, add up the distinct values of "number plus amount" and subtract the distinct values of the number alone [@looker]. It works because `DISTINCT` starts to see the job, and not the price.

::: teorema When the symmetric sum is exact
Let $k$ be the key of the entity, $x_k$ an integer with $0 \le x_k < B$, and $h$ a function that gives a different integer to each key. If $H(k) = B \cdot h(k)$, then, for any repetition of rows,
$$ \sum_{\text{distinct}} \bigl(H(k) + x_k\bigr) - \sum_{\text{distinct}} H(k) = \sum_k x_k $$
:::
::: demonstracao
It remains to show that different keys give different numbers in both sums. For $H(k)$, this holds because $h$ does not repeat values. Suppose $H(k) + x_k = H(j) + x_j$. Dividing by $B$, the remainders on the two sides are $x_k$ and $x_j$, because both lie between 0 and $B - 1$, and the quotients are $h(k)$ and $h(j)$. So $h(k) = h(j)$, and then $k = j$. Each sum of distinct values therefore has exactly one term per key, and the difference is the sum of the $x_k$.
:::

The two hypotheses are conditions of use. If the key is not unique, two jobs become one. If the room $B$ is smaller than the values, sums for different jobs collide.

::: experimento The trick with too little room
The factor 1,000 leaves space for values up to 999. The factor 20 does not.
```sql rodar
CREATE TABLE jobs AS SELECT * FROM
  (VALUES (1, 100), (2, 80), (3, 100)) AS t(id, labour);
CREATE TABLE parts AS SELECT * FROM
  (VALUES (1), (1), (1), (2), (3)) AS t(job_id);

SELECT room,
       sum(DISTINCT id * room + labour)
         - sum(DISTINCT id * room) AS total
FROM jobs JOIN parts ON job_id = id,
     (VALUES (20), (1000)) AS e(room)
GROUP BY room ORDER BY room;
```
:::

With room 20, job 1 becomes 20 + 100 and job 2 becomes 40 + 80. Both give 120, one of them vanishes, and the total falls to 160. With a hash in place of the `id`, the first hypothesis also stops being certain and becomes a probability. If $h$ scatters $n$ keys at random over $2^b$ values, the chance of some collision is about $1 - e^{-n(n-1)/2^{b+1}}$, the birthday paradox calculation. For a million keys and 32 bits, it passes 99.9%. For a billion keys and 64 bits, it is close to 2.7%. With 128 bits, it is negligible. The price of the bits is another matter: enormous numbers, which need a wide decimal type and overflow in a long sum.

# linhas
## Adding up early is right by a theorem, and the theorem also speeds things up
The lesson [aula:join] proves, in its qualifying-level exercise, the case of a single join: adding up afterwards is safe exactly when the key is unique on the other side and every row has a match. The case with several children, the chasm, is still to do.

::: teorema Factors in the chasm
Let $P$ be a table with key $p$ and let $S_1, \dots, S_r$ be tables of children, each linked to $P$ by $p$. Write $n_i(p)$ for the number of children of $p$ in $S_i$ and $X_i(p)$ for the sum of the measure $x$ over those children. Then, in the join of them all,
$$ \sum_{\text{rows}} x_i = \sum_p X_i(p) \prod_{j \ne i} n_j(p) $$
and a measure $y$ of $P$ has sum $\sum_p y(p) \prod_j n_j(p)$.
:::
::: demonstracao
Fix $p$. The rows of the join with that parent are all the choices of one child in each table, that is, the Cartesian product of the sets of children. A given child in $S_i$ appears once for each choice of the other $r - 1$ children, and there are $\prod_{j \ne i} n_j(p)$ choices. Add $x_i$ over the children of $p$ and then over $p$. For the parent's measure, its row appears in all the choices, which number $\prod_j n_j(p)$.
:::

Check it with job 1: $n = (3, 2)$. Labour, $100 \cdot 3 \cdot 2 = 600$. Parts, $60 \cdot 2 = 120$. Payments, $160 \cdot 3 = 480$. Adding jobs 2 and 3, which have one child of each kind, we reach 780, 210 and 750.

The repair comes out of the theorem. Swap each $S_i$ for a summary with one row per $p$. Now every $n_j(p)$ is 1 or 0, the products multiply nothing, and each sum becomes $\sum_p X_i(p)$ over the parents that have a match. The `LEFT JOIN` looks after those that do not.

The same result interests people who write query planners, for a reason that has nothing to do with wrong reports. Grouping before joining **reduces the rows** that the join processes. Yan and Larson, and independently Chaudhuri and Shim, showed in 1994 and 1995 how to move a grouping below the join without changing the result [@yan1995, p. 356; @chaudhuri1994, p. 355]. When the summarised side does not contain the measure, you have to keep the row count of the group and multiply the sum by it [@yan1995, p. 348]: that is the $n_j(p)$ of the theorem. In a prototype of a commercial database, the technique applied to twelve of the seventeen queries in a standard test of the time and cut the running time of six, one of them by a factor of ten [@yan1995, p. 347].

Eich, Fender and Moerkotte extended the idea to outer joins. In one of their examples, grouping both sides before a `FULL JOIN` brought the time down from 54,797 to 55 milliseconds in a disk-based database [@eich2017, p. 1 of the PDF]. The difficulty is choosing where to group: a tree with $n$ tables offers $2n - 1$ places, and the number of combinations grows exponentially [@eich2017, p. 1 of the PDF].

Notice what the planner does *not* do. It preserves the result of the query you wrote. If the query multiplies the labour by six, the faster version multiplies by six sooner. No execution plan repairs a badly posed question, because, to the database, repeating is exactly what was asked for.

## Why some aggregates suffer and others don't: the answer is algebraic
There is a single reason behind classes C and D. Amsterdamer, Deutch and Tannen put it in general terms. Each row carries an annotation, the multiplicity, and joining tables multiplies annotations. Aggregating means combining pairs of "annotation and value", and that requires the values to form a **commutative monoid**: an operation that is associative, ignores order and has a neutral element. Sum, product, minimum and maximum are the article's examples [@amsterdamer2011, p. 2-4 of the PDF].

Write $\oplus$ for the operation and $m \odot x$ for $x \oplus x \oplus \cdots \oplus x$, with $m$ terms. For the sum, $m \odot x = mx$. For the maximum, $m \odot x = x$.

::: teorema Who ignores repetition
An aggregate defined by a commutative monoid $\oplus$ gives the same result for any multiplicities $m_g \ge 1$ if and only if $\oplus$ is **idempotent**, that is, $x \oplus x = x$ for every $x$.
:::
::: demonstracao
If $\oplus$ is idempotent, $m \odot x = x$ for every $m \ge 1$, by induction on $m$. Since order does not matter, gather the repeats of each entity: the result is $\bigoplus_g x_g$, with no $m$ in it.

In the other direction, take a single entity, with value $x$. With $m = 1$ the result is $x$. With $m = 2$ it is $x \oplus x$. If the aggregate ignores multiplicities, the two are equal. Since $x$ is arbitrary, $\oplus$ is idempotent. The proof is this lesson's. The article notes the same fact in other language: a monoid works over sets, without counting repeats, if and only if it is idempotent [@amsterdamer2011, p. 4 of the PDF].
:::

The theorem classifies aggregates you have not met yet. `bool_or` and `bool_and` are idempotent, so they are safe. Product is not. Joining text with `string_agg` is not. Counting distinct values is the size of a union of sets, and union is idempotent: that is why `count(DISTINCT j.id)` survives, and that is why it cannot be added up afterwards. The mean is not a monoid but a quotient of two sums; its drift is that of the theorem in the previous part.

The condition $m_g \ge 1$ is no detail. No aggregate, not even `MAX`, protects itself from the row that vanished. The minimum labour "of all jobs", worked out after a `JOIN` with parts, is the minimum of the jobs with parts.

## Adding over a join without building it
The chasm theorem and the monoid are two pieces of a larger idea. Swap each table for a **function**: for each combination of keys it returns a weight, and it returns "zero" when the row does not exist. A row of the join combines one weight from each table, and the aggregate combines the rows. There are two operations, and the relationship between them decides everything.

::: definicao Semiring and functional aggregate query
A **commutative semiring** has two operations, $\oplus$ and $\otimes$, both associative and commutative, with neutral elements $0$ and $1$, in which $a \otimes (b \oplus c) = (a \otimes b) \oplus (a \otimes c)$ and $a \otimes 0 = 0$. Given the functions $\psi_1, \dots, \psi_m$, each over some of the variables $x_1, \dots, x_n$, the query is
$$ \bigoplus_{x_1} \cdots \bigoplus_{x_n} \; \psi_1 \otimes \psi_2 \otimes \cdots \otimes \psi_m $$
:::

Abo Khamis, Ngo and Rudra call the general form, which allows a different aggregation for each variable, **FAQ**, short for functional aggregate query. They show that it covers problems in databases, logic, matrices and probabilistic models [@faq2015, p. 2-3 and 7]. Changing the question means changing the semiring:

| Question about the join | $\oplus$ | $\otimes$ | Weight of a row |
|---|---|---|---|
| How many rows? | sum | product | 1 |
| Is there any? | or | and | true |
| Which combination is cheapest? | minimum | sum | the price |
| What is the sum of the measure? | sum of pairs | product of pairs | the pair (1, value) |

The last row needs explaining. Carry at each step a pair $(c, s)$, a count and a sum. When two pieces are joined, each row of one meets all those of the other, so the counts multiply and each sum is multiplied by the neighbour's count: $(c, s) \otimes (c', s') = (cc',\; cs' + c's)$. It is the chasm theorem written as an operation.

::: lema The pair of count and sum is a semiring
With the sum taken entry by entry and the product above, pairs of numbers form a commutative semiring, with zero $(0, 0)$ and one $(1, 0)$.
:::
::: demonstracao
Write $(c, s)$ as the polynomial $c + s\varepsilon$ and agree that $\varepsilon^2 = 0$. Then $(c + s\varepsilon)(c' + s'\varepsilon) = cc' + (cs' + c's)\varepsilon$, which is the product defined. Polynomials add and multiply in an associative, commutative and distributive way, and throwing away the terms with $\varepsilon^2$ respects the three laws, because a discarded term only generates terms that would be discarded too. The neutral elements are checked directly.
:::

The distributive law is what allows the saving. In $ab + ac = a(b + c)$, the left side does two multiplications and the right side does one.

::: teorema Eliminate one variable at a time
Let $x_n$ be a variable that appears in no function other than $\psi_{m-1}$ and $\psi_m$. Then the result of the query does not change if the two functions are swapped for a single one, $\psi'$, which already comes aggregated over $x_n$:
$$ \psi' = \bigoplus_{x_n} \psi_{m-1} \otimes \psi_m $$
In a chain $\psi_1(x_0, x_1), \psi_2(x_1, x_2), \dots, \psi_m(x_{m-1}, x_m)$, repeating the swap from one end to the other works out the aggregate in a number of steps proportional to the sum of the sizes of the tables.
:::
::: demonstracao
Fix the values of the other variables. The product $A = \psi_1 \otimes \cdots \otimes \psi_{m-2}$ does not depend on $x_n$, so the distributive law, applied to all the values of $x_n$, gives $\bigoplus_{x_n} A \otimes \psi_{m-1} \otimes \psi_m = A \otimes \bigoplus_{x_n} \psi_{m-1} \otimes \psi_m$. Aggregating both sides over the remaining variables keeps the equality.

In the chain, start with the last table and aggregate over $x_m$: what is left is a function of a single variable, $f(x_{m-1})$, obtained with one step per row. Multiply each row of $\psi_{m-1}(x_{m-2}, x_{m-1})$ by $f(x_{m-1})$ and aggregate over $x_{m-1}$: again a function of one variable, with one step per row. Each table is read once.
:::

::: experimento One loop, four questions
A five-day journey passes through eight cities. Each day there are buses between some pairs, each with a price. How many itineraries are there, how much does the cheapest cost and how much does the average one cost? The function `eliminate` does not know which question it is answering.
```python rodar
from operator import add, mul


def eliminate(days, plus, times):
    onward, steps = None, 0
    for day in reversed(days):
        new = {}
        for (start, end), weight in day.items():
            steps += 1
            if onward is not None:
                if end not in onward:
                    continue
                weight = times(weight, onward[end])
            if start in new:
                weight = plus(new[start], weight)
            new[start] = weight
        onward = new
    total = None
    for weight in onward.values():
        total = weight if total is None else plus(total, weight)
    return total, steps


def build_everything(days):
    routes = list(days[0].items())
    for day in days[1:]:
        routes = [
            ((start, end), cost + p)
            for (start, middle), cost in routes
            for (here, end), p in day.items()
            if here == middle
        ]
    return [cost for _, cost in routes]


def make_day(t):
    return {
        (a, b): 20 + (3 * a + 5 * b + t) % 7 * 10
        for a in range(8)
        for b in range(8)
        if (a + b + t) % 4
    }


def reweigh(days, weight):
    return [{k: weight(v) for k, v in day.items()} for day in days]


def plus_pairs(x, y):
    return x[0] + y[0], x[1] + y[1]


def times_pairs(x, y):
    return x[0] * y[0], x[0] * y[1] + x[1] * y[0]


days = [make_day(t) for t in range(5)]
costs = build_everything(days)
print("building:", len(costs), min(costs), sum(costs))
ones = reweigh(days, lambda v: 1)
print("how many:", eliminate(ones, add, mul))
print("cheapest:", eliminate(days, min, add))
pairs = reweigh(days, lambda v: (1, v))
print("both:", eliminate(pairs, plus_pairs, times_pairs))
```
:::

Building the join creates 62,208 itineraries. Elimination goes through the 240 tickets and gives the same answers. With each extra day, the first bill is multiplied by six, and the second grows by 48.

This completes the story of the repair "add up before joining". It is not a trick for avoiding an error but a case of the distributive law: grouping the parts by job means eliminating the variable "part" before meeting the payments. Yan and Larson, with early grouping, and Yannakakis, with the semijoin cleaning seen in [aula:join], discovered pieces of the same map. The FAQ authors say so of the second: it is variable elimination in the "or, and" semiring [@faq2015, p. 4].

The map has borders.
- **Different aggregates do not swap places at will.** If $\psi(1,1) = \psi(2,2) = 1$ and the rest is zero, adding over $y$ and taking the maximum over $x$ gives 1; taking the maximum over $x$ and adding over $y$ gives 2. "The largest total per customer" and "the total of the largest" are different questions. Deciding which elimination orders are equivalent is the central technical contribution of the article [@faq2015, p. 5-6].
- **Cycles cost more.** In a chain or a tree, each message has one variable. In a triangle, eliminating one creates a function of the other two, which may be large. The cost becomes $N^{w}$, where $w$ is a width that depends on the shape of the query, and finding the best order is NP-hard in the size of the query [@faq2015, p. 4-5].
- **Not every aggregate fits.** The median is not the sum of any semiring with fixed-size weights that we know of, and counting distinct values means carrying the whole set.

## The join can be stored without repeating anyone
If the total does not need the join to be built, the join itself can be written in a way that repeats no values. Bakibayev and colleagues call this a **factorised database**: the relation becomes an expression of unions and products, and taking out what is repeated is, once more, the distributive law [@bakibayev2013, p. 1 and 3].

```svg alt="Tree for job 1. The root is a product of three branches: the labour of 100, the union of parts 30, 20 and 10 and the union of payments 90 and 70" legenda="The × sign combines each value of one branch with all those of the others; the ∪ sign sets alternatives side by side. Add within a branch for the right total; multiply by the counts of the other branches for the join's total."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M200 62L60 112" stroke="#a9b7c6" stroke-width="2"/><path d="M200 62L202 112" stroke="#a9b7c6" stroke-width="2"/><path d="M200 62L353 112" stroke="#a9b7c6" stroke-width="2"/><path d="M202 146L136 190" stroke="#a9b7c6" stroke-width="2"/><path d="M202 146L202 190" stroke="#a9b7c6" stroke-width="2"/><path d="M202 146L268 190" stroke="#a9b7c6" stroke-width="2"/><path d="M353 146L330 190" stroke="#a9b7c6" stroke-width="2"/><path d="M353 146L376 190" stroke="#a9b7c6" stroke-width="2"/><rect x="125.0" y="30" width="150" height="32" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="51" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">job 1: ×</text><rect x="10.0" y="112" width="100" height="32" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="60" y="133" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">labour 100</text><rect x="152.0" y="112" width="100" height="32" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="202" y="133" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">parts: ∪</text><rect x="297.0" y="112" width="96" height="32" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="345" y="133" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">paid: ∪</text><rect x="115.0" y="190" width="42" height="32" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="136" y="211" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">30</text><rect x="181.0" y="190" width="42" height="32" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="202" y="211" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">20</text><rect x="247.0" y="190" width="42" height="32" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="268" y="211" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">10</text><rect x="310.0" y="190" width="40" height="32" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="330" y="211" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">90</text><rect x="356.0" y="190" width="40" height="32" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="376" y="211" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">70</text><text x="200" y="252" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">6 values stored, each one once</text><text x="200" y="274" fill="#a9b7c6" font-size="15" text-anchor="middle">flat form: 1 × 3 × 2 = 6 rows</text></svg>
```

In flat form, job 1 takes six rows. In factorised form, it is a product: the labour, times the union of three parts, times the union of two payments. Each value appears once.

::: teorema Aggregating costs the size of the expression
Let $E$ be an expression made of values, unions of disjoint pieces and products of pieces with different columns. The row count and the sum of a column of the relation that $E$ represents can be worked out by visiting each node of $E$ once. For a parent with $n_1, \dots, n_r$ children of $r$ kinds, $E$ has on the order of $n_1 + \cdots + n_r$ values, and the flat relation has $n_1 \cdots n_r$ rows.
:::
::: demonstracao
At each node work out the pair $(c, s)$, from the bottom up. A value $v$ of the column being added gives $(1, v)$, and a value of another column gives $(1, 0)$. In a union of disjoint pieces, the rows come together without mixing, and the pairs add up. In a product, each row of one piece meets all those of the others, and the pairs multiply by the rule of the lemma. By induction on height, each node receives the pair of the relation it represents, and the root receives the result. The size of $E$ is one term per child plus those of the parent; the number of rows is that of the Cartesian product of the children.
:::

The rule for the sum in a product is in the article: the sum of the piece that has the column, times the product of the counts of the others [@bakibayev2013, p. 5].

::: experimento The join's total and the true total in the same tree
Look at the second calculation. It reads the same structure and forgets the neighbours' counts.
```python rodar
workshop = [
    {"labour": 100, "parts": [30, 20, 10], "paid": [90, 70]},
    {"labour": 80, "parts": [50], "paid": [130]},
    {"labour": 100, "parts": [40], "paid": [140]},
]


def in_the_join(pieces, column):
    rows = 1
    for children in pieces.values():
        rows *= len(children)
    return sum(pieces[column]) * rows // len(pieces[column])


values = flat = 0
pieces = [{c: v if isinstance(v, list) else [v] for c, v in job.items()} for job in workshop]
for p in pieces:
    values += sum(len(f) for f in p.values())
    flat += 3 * len(p["parts"]) * len(p["paid"])
print("values stored: factorised", values, "flat", flat)
for column in ("labour", "parts", "paid"):
    joined = sum(in_the_join(p, column) for p in pieces)
    right = sum(sum(p[column]) for p in pieces)
    print(f"{column:6} in the join {joined:>4} right {right:>4}")
```
:::

The factorised form stores 12 values where the flat one stores 24, and the gap grows with the number of children. More interesting is the second result. In the factorised structure, **both totals are at hand**, and the difference between them is whether or not you multiply by the siblings' counts. The flat form erased that information: only the repeated total is left in it.

How much is this worth in practice? Olteanu and Závodný proved tight bounds on the size of factorised forms and show that they can be exponentially smaller than the flat result [@olteanu2012, p. 1]. In an experiment by Bakibayev and colleagues, a join of 280 million rows fitted into 4.2 million values [@bakibayev2013, p. 10]. The same article carries the most useful caveat for users of ordinary databases: with the input data in normal tables and plans rewritten by hand to aggregate early, traditional databases performed much like the prototype [@bakibayev2013, p. 10]. The gain lay in aggregating early, and that is within your reach in any SQL.

The same sums feed machine learning. To fit a linear regression over a join of five tables, Schleich and colleagues needed 814 sums of products, and worked them out without building the training table, which can be ten times larger than the source data [@schleich2019, p. 1 and 3]. The price of not noticing the repetition, there, is training a model in which the customer with more orders counts for more. Sometimes that is what you want. The question "what is one row?" applies to the training set too.

## Grain can be worked out: the measure's key must determine all the others
So far, multiplicity was measured in the data. Can you tell, from the schema alone, whether it may go above 1?

You can, with **functional dependencies**. We write $A \to B$ when the value of $A$ determines that of $B$: the job's `id` determines its labour. In a join, the dependencies of each table hold and, for each equality $a = b$ in the `ON`, so do $a \to b$ and $b \to a$. Paulley's thesis, at the University of Waterloo, proves how each SQL operation keeps or adds dependencies, with nulls and outer joins included, and gives a polynomial-time algorithm to track them [@paulley2000, p. vii and 75-76]. The **closure** of a set of columns is everything you get by applying the rules until nothing new comes out.

::: teorema Grain test from the schema
Consider an inner join of $R_1, \dots, R_r$ on equalities, each $R_i$ with key $K_i$ and with no information other than the keys. A row of $R_i$ is never repeated in the result, whatever the data, if and only if the closure of $K_i$ contains all the keys $K_1, \dots, K_r$.
:::
::: demonstracao
**Sufficient.** Let $t$ and $u$ be two rows of the result that come from the same row of $R_i$. They agree on $K_i$. Each rule applied preserves agreement: if they agree on $A$ and $A \to B$ holds, they agree on $B$. So they agree on the whole closure, including each $K_j$. Then they came from the same row of each $R_j$, and are the same combination.

**Necessary.** Suppose some key is not in the closure $F$ of $K_i$. Build two rows of the result, $t$ and $u$, equal in the columns of $F$ and different in all the others: 0 in $t$ and 1 in $u$. Put into each $R_j$ the piece of $t$ and the piece of $u$ that belong to it. The keys are respected: if the two pieces agree on $K_j$, then $K_j$ is in $F$, the rule $K_j \to R_j$ puts all the columns of $R_j$ into $F$, and the pieces are the same row. So are the equalities in the `ON`: $a$ and $b$ are both in $F$ or both outside it. Hence $t$ and $u$ are in the result. They are different, because there is a key outside $F$, and they come from the same row of $R_i$, because $K_i$ and what it determines are in $F$. That row is repeated.
:::

The proof is short because the idea is old: it is the usual two-row argument of dependency theory, applied to this lesson's question. The result fits in a program.

::: experimento A grain checker in twenty lines
It takes the keys and the equalities and says from which tables the measures can be added up. It reads no data.
```python rodar
def closure(columns, rules):
    known, changed = set(columns), True
    while changed:
        changed = False
        for source, target in rules:
            if source <= known and not target <= known:
                known |= target
                changed = True
    return known


def addable(keys, equalities):
    rules = [({a}, {b}) for a, b in equalities]
    rules += [({b}, {a}) for a, b in equalities]
    every = set().union(*keys.values())
    return [t for t, k in keys.items() if every <= closure(k, rules)]


jobs = {"jobs": {"j.id"}}
parts = {"parts": {"p.job", "p.part"}}
paid = {"payments": {"y.job", "y.method"}}
jp, jy = ("j.id", "p.job"), ("j.id", "y.job")

print("jobs and parts:", addable(jobs | parts, [jp]))
print("plus payments:", addable(jobs | parts | paid, [jp, jy]))
sum_parts = {"parts": {"p.job"}}
sum_paid = {"payments": {"y.job"}}
print("parts summed first:", addable(jobs | sum_parts | paid, [jp, jy]))
print("both summed first:", addable(jobs | sum_parts | sum_paid, [jp, jy]))
```
:::

Read the four lines as a diagnosis. With jobs and parts, only the price of the parts is safe. With the three tables, **nothing** is safe, and the program knows it without seeing a single job. Summing the parts first saves the payments. Summing both first saves everything.

```svg alt="Two paths. From the key of the part you reach the key of the job, and the measure is safe. From the key of the job you reach only half of the key of the part, and the measure may repeat" legenda="Follow the arrows from the table that owns the measure. If they reach the whole key of every other table, the row cannot repeat."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="24" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">starting from the part</text><rect x="8" y="38" width="120" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="68.0" y="59" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">part</text><text x="68.0" y="79" fill="#e6edf3" font-size="15" text-anchor="middle">job, part</text><rect x="168" y="38" width="92" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="214.0" y="59" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">job</text><text x="214.0" y="79" fill="#e6edf3" font-size="15" text-anchor="middle">id</text><path d="M128 63H160" stroke="#34d399" stroke-width="2.5"/><path d="M158 57l10 6-10 6z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M128 63H164"/></circle><text x="274" y="60" fill="#e6edf3" font-size="15" text-anchor="start">reaches all:</text><text x="274" y="80" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">safe to add</text><path d="M12 124H388" stroke="#33445a"/><text x="200" y="152" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">starting from the job</text><rect x="8" y="166" width="120" height="50" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="68.0" y="187" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">job</text><text x="68.0" y="207" fill="#e6edf3" font-size="15" text-anchor="middle">id</text><rect x="168" y="166" width="92" height="50" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="214.0" y="187" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">part</text><text x="214.0" y="207" fill="#e6edf3" font-size="15" text-anchor="middle">job, ?</text><path d="M128 191H160" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M158 185l10 6-10 6z" fill="#fb8b8b"/><text x="274" y="188" fill="#e6edf3" font-size="15" text-anchor="start">part missing:</text><text x="274" y="208" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">may repeat</text><text x="200" y="252" fill="#a9b7c6" font-size="15" text-anchor="middle">the measure's key must reach them all</text></svg>
```

The theorem has three limits worth stating aloud. It speaks of what *may* happen: in practice, perhaps every job was paid in one go, and the sum is right today. It does not see loss, $m_g = 0$, which depends on every row having a match. And it believes the key you declared. Filters help: `WHERE y.method = 'cash'` fixes the method, which amounts to the rule "nothing at all determines `y.method`", and then the key of payments becomes the job alone.

The test is cheap because the question is narrow. In the dimension hierarchies of the classic literature, where levels may be missing and the rules are richer, deciding whether a total can be reused is a coNP-complete problem [@hachicha2013, p. 1]. That means no fast method is known for every case.

This is where the schools of the first part meet. Karayannidis decides from the schema, in time proportional to the length of the chain of queries, whether the grain that comes out is the one intended [@karayannidis2026, p. 4]. Mahran measures in the data, with the filters of the query, whether the repetition took place [@mahran2026, p. 4]. The first answer holds for ever and may report a risk that never materialises. The second is exact today and may change tomorrow. A serious process uses both: the schema check when someone writes the query, the data check every time it runs.

## Many to many: either share it out or give a warning
There is a case that no rearrangement of the query solves, because the difficulty is in the question. A 100-pound job was done by two mechanics. How much did each one bring in? If each gets 100, the sum per person gives 200. If someone gets 50, that had to be decided.

For these cases the Kimball Group recommends a bridge table and warns that grouping by the multivalued dimension over-counts, unless each row of the bridge has an allocation **weight** [@kimball166]. The condition the weight has to meet is exact.

::: lema An allocation that balances
Let $w_{ig}$ be the weight of fact $i$ in group $g$. The total per group, added over the groups, equals the total of the facts for any values $x_i$ if and only if $\sum_g w_{ig} = 1$ for every fact $i$.
:::
::: demonstracao
$\sum_g \sum_i w_{ig} x_i = \sum_i x_i \sum_g w_{ig}$. If each inner sum is 1, the result is $\sum_i x_i$. If for some $i$ it is not 1, take $x_i = 1$ and all other values equal to 0: the two totals differ.
:::

The condition covers a fact with no group at all, for which the sum of the weights is zero. It needs a "not stated" group, or the total shrinks.

Then there are the pennies. Splitting 100.00 three ways and rounding gives three shares of 33.33, and one penny disappears. The way out is to split in whole numbers and hand out the remainder.

```python rodar
def share(pennies, people):
    each, rest = divmod(pennies, people)
    return [each + (i < rest) for i in range(people)]


naive = [round(10000 / 3 / 100, 2)] * 3
print("rounding:", naive, "sum", round(sum(naive), 2))
exact = share(10000, 3)
print("with the rest:", exact, "sum", sum(exact))
```

Who gets the extra penny is an arbitrary rule, so it should be written down and repeatable: sort by the person's identifier, never by the order in which the rows arrived.

The other way out is not to share. "Jobs that Ana worked on" and "jobs that Bia worked on" are two legitimate questions, each with the answer 100. The mistake is adding them up. A report like that should show the true total worked out separately, without the bridge, and a warning that the rows overlap. Allocation is a business decision dressed up as a column. If nobody in the business can say where the weight came from, prefer the warning.

## Repeated rows also manufacture certainty
Anyone who uses the result of the join in a statistical test inherits a second problem, which shows up in no total. The standard error of a mean falls with the square root of the number of observations. If each observation was copied, the program believes there is more evidence than there is.

::: teorema How much the standard error shrinks
If each of the $n$ observations appears $m$ times, the standard error worked out over the $mn$ rows is the correct standard error multiplied by
$$ \sqrt{\frac{n - 1}{mn - 1}} \approx \frac{1}{\sqrt{m}} $$
:::
::: demonstracao
The mean does not change. Let $Q = \sum_i (x_i - \bar{x})^2$. The square of the correct standard error is $\frac{Q}{n-1} \cdot \frac{1}{n}$. With the copies, the sum of squares is $mQ$, there are $mn$ rows, and the square of the standard error is $\frac{mQ}{mn - 1} \cdot \frac{1}{mn} = \frac{Q}{n(mn-1)}$. The ratio between the two is $\frac{n-1}{mn-1}$. Take the square root.
:::

::: experimento False alarms manufactured by a join
There is no effect in the data: they are numbers drawn at random with mean zero. The test should report an effect about 5% of the time.
```python rodar
import random
from math import sqrt
from statistics import mean, stdev


def alarms(copies, tests=2000, n=30):
    draw = random.Random(8)
    false = 0
    for _ in range(tests):
        real = [draw.gauss(0, 1) for _ in range(n)]
        rows = real * copies
        error = stdev(rows) / sqrt(len(rows))
        false += abs(mean(rows) / error) > 1.96
    return false / tests


for copies in (1, 2, 4, 9):
    print(f"{copies} per row: {alarms(copies):.0%} alarms")
```
:::

```svg alt="Columns with the share of false alarms: 5% with 1, 18% with 2, 34% with 4, 53% with 9 rows per observation" legenda="The dashed line is the rate the test promises. The first column stays close to it; the others show how far repetition alone misleads."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="12" y="24" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">tests that report an effect that isn't there</text><rect x="52" y="193" width="54" height="13" rx="4" fill="#34d399"/><text x="79" y="185" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">5%</text><text x="79" y="227" fill="#e6edf3" font-size="16" text-anchor="middle">1</text><rect x="138" y="159" width="54" height="47" rx="4" fill="#fb8b8b"/><text x="165" y="151" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">18%</text><text x="165" y="227" fill="#e6edf3" font-size="16" text-anchor="middle">2</text><rect x="224" y="118" width="54" height="88" rx="4" fill="#fb8b8b"/><text x="251" y="110" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">34%</text><text x="251" y="227" fill="#e6edf3" font-size="16" text-anchor="middle">4</text><rect x="310" y="68" width="54" height="138" rx="4" fill="#fb8b8b"/><text x="337" y="60" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">53%</text><text x="337" y="227" fill="#e6edf3" font-size="16" text-anchor="middle">9</text><path d="M40 206H390" stroke="#a9b7c6"/><path d="M40 193H390" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="8" y="198" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">5%</text><text x="200" y="250" fill="#a9b7c6" font-size="15" text-anchor="middle">times each observation was copied</text></svg>
```

With nine items per order, more than half of the tests announce an effect that does not exist. With one row per observation, the rate stays close to the promised 5%.

Hurlbert gave this a name in ecology, in 1984: **pseudoreplication**, treating as independent measurements that are not. He examined 176 experimental studies and found it in 27% of them, or in 48% of those that used inferential statistics [@hurlbert1984, p. 187]. His case is that of ten samples from the same lake treated as ten lakes. The join's case is more extreme, because the copies are identical. The question to ask is the same: how many independent units are there here? It is the number of jobs, and not the number of rows.

# quebre
## A public case: 1.3 million tests too many
In 2020, the British government had a target of a hundred thousand covid tests a day. In a letter to a parliamentary committee the following year, the chair of the country's statistics authority told how the target was met: tests *sent out* were added to tests *completed*. According to him, the double counting was predictable and huge: some 1.3 million tests were eventually removed from the figures in August [@norgrove2021, p. 2].

We do not know which query produced that number, and the letter does not mention a join. The case is here for its structure, which is that of this lesson. One test had two rows, one on the way out and another on the way back, and the sum treated rows as tests. The letter also weighs a consequence that fits in no spreadsheet: the damage to trust in the number, which the author considers perhaps the most important point and which, in his view, seemed likely to go on undermining the credibility of the statistics [@norgrove2021, p. 2].

Notice that the word "test" did not change. The grain did. Someone reading the total had no way of knowing.

## The repeated row had already gone to the board
The British case shows the effect from a distance. Up close, the same defect has a morning, a telephone and a signature in the diary. The haulage cooperative, the people and the numbers in this scene are fictional.

Heitor, the commercial manager, presented March's revenue to the board: £1.84 million, a record. On that number Dalva, the director, approved the hire of two lorries, and the contract was to be signed on Friday. On Wednesday Samara went to find out why one customer appeared twice. The delivery had two invoices, and the query joined deliveries to invoices.

```sql rodar
CREATE TABLE deliveries AS SELECT * FROM
  (VALUES (1, 9000), (2, 7000), (3, 4000)) AS t(id, amount);
CREATE TABLE invoices AS SELECT * FROM
  (VALUES (1, 'A-10'), (1, 'A-11'), (2, 'A-12'), (3, 'A-13'))
    AS t(delivery_id, invoice);

SELECT sum(d.amount) AS reported,
       (SELECT sum(amount) FROM deliveries) AS correct
FROM deliveries AS d JOIN invoices AS n ON n.delivery_id = d.id;

SELECT d.id, count(*) AS invoices,
       (count(*) - 1) * d.amount AS excess
FROM deliveries AS d JOIN invoices AS n ON n.delivery_id = d.id
GROUP BY d.id, d.amount HAVING count(*) > 1;
```

In the full table, 46 deliveries had two invoices, and the excess was £320,000. March had closed at £1.52 million: an ordinary month. The query was Breno's, was two years old and had worked, because until February each delivery went out with a single invoice. One customer's tax rule changed, and the grain changed with it.

Look for a culprit and you will not find a good one. Breno wrote something correct for the data that existed. Heitor trusted a report that had never failed. Samara, who found the defect, had approved the dashboard in January. And a record is the kind of news nobody checks, which is the subject of the scene in [aula:join].

### Who hears first, and by what time
| Path | In favour | The price |
|---|---|---|
| Correct it at the April close, with a note | one adjustment, no alarm | on Friday the cooperative signs a contract resting on a number Samara knows is wrong |
| Write to Dalva straight away | she decides, and there is a deadline | Heitor learns from the director that he presented a wrong figure |
| Talk to Heitor now and tell him the text goes to Dalva at 3 pm | he comes to the conversation knowing, and the deadline does not depend on him | four hours in which someone may ask to "wait a bit" |

Samara chose the third because the signing was on Friday. Had it been at noon on Wednesday, the second would have been right.

Heitor did ask her to wait: "let me understand it first, or it will look as if I made it up". It was a human request. She replied: "At 3 pm goes what we already know, with your name among those who checked. Whatever you find later goes in the second message". He thought it harsh. At 2 pm, he was the one who sent the list of the 46 deliveries.

The message to Dalva had five lines:

"**March revenue was £1.52 million, and not 1.84.** The query counted twice 46 deliveries that went out with two invoices. It started in March; before that, I checked three months and the totals match. The lorry contract, on Friday, used the wrong number: the decision may still be a good one, but the sums need redoing. I don't yet know whether March commission was paid on it. I'll answer by 11 am tomorrow. Samara, with Heitor and Breno."

Dalva postponed the signing and hired one lorry instead of two. The booking fee for the second was £6,000, which did not come back. Commission had indeed been overpaid, to four people. Deciding whether they pay it back was not Samara's sum to do, and she said so: it went to finance and legal.

### Error and bad faith do not cost the same
Karen Hennes, Andrew Leone and Brian Miller studied companies that had to restate accounts already published. They separated the cases of error from those with signs of intent. When the announcement came out, shares fell 2% for errors and 14% for the others [@hennes2008]. We read the abstract.

Those are investors facing companies in the United States, and not a director facing an analyst. The bridge is ours, and it is a modest one: people who hear a correction try to work out which kind it is. The cause, the start date and what is still unknown are what let them answer. A number that changes in silence leaves the question open, and each person fills it in as they like. The two per cent counts as well: honest error is cheaper, and it is not free.

::: exercicio The first paragraph
A cinema chain announced 210,000 tickets in July to its board. You found that people who bought popcorn at the same time appear twice, and that the right number is 176,000. The director speaks to the sponsor tomorrow at 9 am, and it is 4 pm. Write the first paragraph of the message and say whom you telephone first.
:::
::: solucao
First, telephone whoever presented the number, and tell them the time at which the message goes out, for example 4.30 pm. With the meeting at 9 am, there is no whole afternoon to wait.

One version: "There were **176,000 tickets in July, and not 210,000**. The report counted twice those who bought a ticket and popcorn in the same purchase. The wrong number is in the material for the meeting with the sponsor, tomorrow at 9 am; the corrected page is attached. I have not checked June yet, and will say by 8 pm whether it changes too."

**Marking, from 0 to 5.** The right and the wrong number are in the first sentence (1). The cause fits in one sentence, without naming a culprit (1). Says which decision uses the number, and when (1). Says what is not known and when it will be (1). Whoever presented it is told first, with no power to hold the message back (1).
:::

**One step up.** A principal turns the excess, the one in the second query, into a test that runs before the dashboard updates, and asks how many other reports join deliveries to invoices. A director notices her own part: she approved two lorries on a record month and a single source. She starts asking, alongside any number that supports a contract, for the second number that ought to match it. The same day, she thanks Samara in front of Heitor, and Heitor in front of the others.

## Patches that swap one error for another
The `DISTINCT` in the lesson is the most common patch. There is a family of them.

| Patch | Why it seems to work | What it spoils |
|---|---|---|
| `sum(DISTINCT value)` | the total goes back to the right size | merges different entities with equal values |
| `SELECT DISTINCT` at the end | the repeated rows vanish from the screen | does not undo a sum that has already happened |
| Dividing the total by the average number of copies | right for the example tested | holds only if every entity is repeated equally |
| Swapping `sum` for `max` within the group | right with one job per group | with two jobs in the group, loses one |
| Numbering the rows and keeping the first | each job appears once | throws parts away, and their sum goes wrong |
| Swapping `LEFT JOIN` for `JOIN` | "cleans up the nulls" | adds loss to repetition |

The second has already appeared in a tool. Mahran reports a SQL generation system that detects many repeated rows in the *result* and adds `DISTINCT` to the outer query. An inflated total is a single row, so it passes that guard unnoticed [@mahran2026, p. 4].

The fourth deserves one more sentence, because it appears in good code. `max(j.labour)` grouped by `j.id` is correct: within the job, all the copies have the same value. The mistake begins when someone changes the grouping to customer and keeps the `max`. The safe version groups twice: first by job, with `max` or `any_value`, and then by customer, with `sum`.

## The defect that changes the order of the list
Not every repetition ends in a total. Queries of the "top five" kind sort by an aggregate and cut. If the aggregate was inflated, the list changes, and the column that would reveal the mistake may not even be on the screen.

```sql rodar
CREATE TABLE jobs AS SELECT * FROM
  (VALUES (1, 'Ana', 90), (2, 'Bia', 200), (3, 'Caio', 150))
    AS t(id, customer, labour);
CREATE TABLE parts AS SELECT * FROM
  (VALUES (1, 'tyre'), (1, 'brake'), (1, 'cable'), (2, 'chain'),
    (3, 'saddle'), (3, 'pedal')) AS t(job_id, part);

SELECT j.customer FROM jobs AS j
JOIN parts AS p ON p.job_id = j.id
GROUP BY j.customer ORDER BY sum(j.labour) DESC LIMIT 1;

SELECT customer FROM jobs
GROUP BY customer ORDER BY sum(labour) DESC LIMIT 1;
```

Bia paid the most, 200. The join puts Caio at the top, with 300, and even Ana passes Bia, with 270. In a campaign for the best customers, the prize goes to whoever changed the most parts.

## Tests that pass and prove nothing
The check in the challenge compares the total before and after. Three situations let a test like that pass with the defect present.

**The test data is too small.** With one part per job, the join is one to one, and the total matches. Karayannidis insists on this point: in small, well-behaved samples the duplication factor is one, and the defect stays invisible [@karayannidis2026, p. 2].

**The test data is a sample.** This is the least intuitive failure, and there is a calculation for it.

::: teorema Samples hide duplicates
A table has $d$ repeated keys, each with exactly two rows. Take a sample in which each row goes in with probability $f$, independently. The expected number of repeated keys *visible in the sample* is $d f^2$, and the chance of seeing none is $(1 - f^2)^d$.
:::
::: demonstracao
A repetition is visible only if both rows go in, which has probability $f^2$. Add over the $d$ keys to get the expected value. The keys involve different rows, so the events are independent, and the chance of missing them all is the product.
:::

With a thousand repeated keys and a 1% sample, you expect to see 0.1 of a repetition, and the chance of seeing none is 90%. The sample that serves to estimate means is dreadful for finding repeated keys, because visibility falls with the square of the fraction. To test uniqueness, sample **keys**, not rows: draw some keys and bring all the rows of each. That way, every repeated key drawn is seen whole.

**The defect depends on the filter.** A query with a `WHERE` may reduce each job to one part today and to two tomorrow. The test has to run with the query's filters, as Mahran's audit does [@mahran2026, p. 4], and every time the data changes. The lesson [aula:dbtteste] shows where to hang that test.

::: limite What the numbers in this lesson do not say
The rates of distorted answer keys come from sets made to assess the translation of natural language into SQL. They are not a sample of company reports, and in this search we found no study that measures how often the defect occurs in production reports. The highest rate, 24%, comes from 92 queries on a single warehouse. The time savings of Yan and Larson date from 1995, on a prototype. What does not depend on context is the theorems: the factor of each measure, the allocation condition and the grain test hold in any database that follows SQL.
:::

# agora
## Exercises from basic to qualifying level
::: exercicio Predict without running
A course has 4 classes. Class A has 2 teachers and 3 time slots; B, 1 and 2; C, 1 and 1; D, no teacher and 2 time slots. Each class has a room cost: 50, 40, 30 and 20. Someone joins classes, teachers and time slots with `JOIN` and adds up the cost. What does it come to? What should it come to?
:::
::: solucao
The multiplicities are the products: A, $2 \cdot 3 = 6$; B, $1 \cdot 2 = 2$; C, 1; D, $0 \cdot 2 = 0$. The sum is $6 \cdot 50 + 2 \cdot 40 + 30 + 0 = 410$. The right figure is $50 + 40 + 30 + 20 = 140$. Class D vanishes for lack of a teacher, so the count of distinct classes raises the alarm too: 3 instead of 4.
:::

::: exercicio A mean that rises, a mean that falls
Three orders have shipping of 10, 20 and 30. Give numbers of items, from 1 to 4 per order, so that the average shipping after the join (a) stays equal to the true one, with at least one order repeated; (b) is as large as possible. Use the drift formula.
:::
::: solucao
**(a)** The covariance between items and shipping must be zero. With $m = (2, 1, 2)$, the mean of $m$ is $5/3$ and that of $mx$ is $(20 + 20 + 60)/3 = 100/3$. So $\operatorname{cov} = 100/3 - (5/3) \cdot 20 = 0$, and the average stays at 20. Any $m$ symmetric around the middle shipping works, and so does a constant $m$.

**(b)** The mean after the join is a mean with weights $m$. To raise it, give the largest weight to the largest value and the smallest weight to the others: $m = (1, 1, 4)$ gives $(10 + 20 + 120)/6 = 25$. Giving weight 2 to the order of 20 would result in $170/7 \approx 24.3$, less than 25, because 20 is below the current mean. In general, raise the weight of a value only if it is above the mean obtained so far.
:::

::: exercicio Write the detector
Write a query that takes the join of jobs with parts and returns one row with four numbers: entities at the source, entities in the join, largest multiplicity and excess in money. It must report both repetition and loss, even when the totals cancel out.
:::
::: solucao
```sql rodar
CREATE TABLE jobs AS SELECT * FROM
  (VALUES (1, 100), (2, 100), (3, 80)) AS t(id, labour);
CREATE TABLE parts AS SELECT * FROM
  (VALUES (1, 'tyre'), (1, 'cable'), (3, 'saddle'))
    AS t(job_id, part);

SELECT count(*) AS at_source,
       count(*) FILTER (times > 0) AS in_join,
       max(times) AS largest_multiplicity,
       sum((times - 1) * labour) AS excess,
       sum(abs(times - 1) * labour) AS excess_uncancelled
FROM (
  SELECT j.id, j.labour, count(p.job_id) AS times
  FROM jobs AS j LEFT JOIN parts AS p ON p.job_id = j.id
  GROUP BY j.id, j.labour
);
```
The `excess` is zero, because the repeated job and the lost one are worth 100 each. The fifth column takes the absolute value before adding and shows 200. Use `count(p.job_id)`, not `count(*)`: for the job with no parts, the `LEFT JOIN` returns a row with nulls, and `count(*)` would count it as present. The rule for passing is: the two counts equal and the largest multiplicity equal to 1.
:::

::: exercicio Grain with a filter
In the join of jobs, parts and payments, the query has `WHERE p.part = 'tyre' AND y.method = 'cash'`. The key of parts is (job, part) and that of payments is (job, method). From which tables can the measures be added up? And if the key of parts is only the line number of the item?
:::
::: solucao
The filter fixes `p.part` and `y.method`, so both columns go into any closure, even that of the empty set. The closure of `j.id` gains `p.job` and `y.job` from the equalities. With the part and the method already in, it contains the three keys: labour can be added up. By the same reasoning, `p.job` leads to `j.id` and to `y.job`, and the measures of parts and payments can be added up too.

If the key of parts is the line number, nothing guarantees that a job has a single tyre. The closure of `j.id` does not contain that number, and the labour may be repeated. The measures of parts remain safe, because the line number determines the job, which determines the cash payment. Those of payments now run the same risk as labour. Completeness is missing here: jobs with no tyre or no cash vanish, and the closure does not show it. In this case it is what the question asked for.
:::

::: exercicio Break the symmetric sum
The team uses $h(k) = k \bmod 1000$ and $B = 10^6$, with values up to 999,999. Give the smallest number of jobs with which the method fails and work out the error. Then propose a test that detects the failure without knowing the true total.
:::
::: solucao
Two jobs are enough: numbers 1 and 1,001 have the same $h$. If the values are 30 and 50, the first sum has two distinct terms, $B + 30$ and $B + 50$, and the second has only one, $B$. The difference is $2B + 80 - B = 1{,}000{,}080$, an error of a million. If the values are equal, 30 and 30, the first sum loses a term too, and the result is 30 instead of 60. The same defect errs upwards or downwards depending on the data.

The test compares two counts in the join itself: `count(DISTINCT k)` and `count(DISTINCT h(k))`. If they differ, there was a collision. It costs one more count, and it is exact for the hypothesis about $h$ in the theorem.
:::

::: exercicio Variance without building the join
We want the variance of the cost of the journey's itineraries, without building all 62,208. The pair $(c, s)$ is not enough. Add the sum of squares, $q$, and find the rule for the product of two triples, assuming that the cost of the joined row is the sum of the costs of the two pieces. Check that the rule is distributive.
:::
::: solucao
One piece has the rows of cost $u$, with $c = \sum 1$, $s = \sum u$ and $q = \sum u^2$. The other has those of cost $v$, with $c', s', q'$. Each $u$ meets each $v$, and $\sum_{u,v} (u + v)^2 = \sum_{u,v} (u^2 + 2uv + v^2) = c'q + 2ss' + cq'$. The rule is
$$ (c, s, q) \otimes (c', s', q') = (cc',\; cs' + c's,\; cq' + 2ss' + c'q) $$
Each entry of the product is linear in $(c, s, q)$ when the other side is fixed, and the sum is taken entry by entry. Linearity is exactly the distributive law. You can see commutativity by swapping the sides. Associativity follows from the meaning: both orders work out the same three sums over the combinations of the three pieces.

The variance is $q/c - (s/c)^2$. A triple of numbers in each city replaces the list of itineraries. With this rule and the sums of products between pairs of columns, you can fit a linear regression.
:::

::: exercicio Qualifying level: when dividing repairs the sum
A query on the join $J$ of $P$ with the children $S_1, \dots, S_r$ tries to correct the sum of a measure $y$ of $P$ with windows: it adds up $y / c$, where $c$ is the number of rows of $J$ with the same $p$. Prove that the result is exact over the parents present in $J$, whatever the data. Then show that the same idea fails for the measure $x$ of $S_1$ if $c$ is worked out with `count(DISTINCT ...)` on a column of $S_2$ that is not a key, and say what the exact condition is.
:::
::: solucao
**Parent.** Fix $p$ present in $J$. There are $c(p) \ge 1$ rows with that parent, and in all of them $y$ is $y(p)$. The sum of $y/c$ over them is $c(p) \cdot y(p)/c(p) = y(p)$. Add over $p$. Nothing was assumed about the children, and the argument also holds with filters, as long as $c$ is counted **after** them. The arithmetic should use exact decimals or fractions, because floating-point division may leave a residue.

**Child.** By the chasm theorem, each child in $S_1$ appears $\prod_{j \ge 2} n_j(p)$ times. With $r = 2$, the right divisor is $n_2(p)$. Counting the distinct values of a column $z$ of $S_2$ gives $n_2(p)$ if and only if $z$ has no repeated or null values among the children of $p$ in $S_2$. Counterexample: two cash payments on the same job. `count(DISTINCT method)` gives 1, each part appears twice, and the sum of the parts comes out doubled.

**Condition.** The division is exact, for any values of $x$, if and only if, for every $p$ with children in both tables, $z$ is a key of $S_2$ within $p$. One direction is the calculation above. The other: if for some $p$ the distinct count is $d \ne n_2(p)$, take $x = 1$ in one child of $p$ and 0 in the rest. The sum gives $n_2(p)/d \ne 1$, or does not exist at all, if every value of $z$ is null and $d = 0$.

The moral is that of the lesson. Dividing is a repair that depends on knowing the key of the side that multiplies. Someone who knows the key could have summed that table first, with less risk.
:::

## A three-week study in your own team
The question: *what fraction of our team's queries adds up a measure at the wrong grain, and how large is the error?* In this search we found no published answer for production reports.

1. **Population.** List the scheduled queries that feed dashboards. Draw 60 at random. Don't choose the suspicious ones: the rate is worth something only if the sample is random.
2. **Declared grain.** For each measure added up, two people write, without talking, "one value per ___". Record how many they disagree on. That disagreement is already a result.
3. **Measurement.** For each sum, work out the excess with and without cancelling, with the query's own filters, using the detector from the exercise.
4. **Classification.** Fan, chasm, bridge, loss or none. Note whether there was a declared key and whether there was a uniqueness test.
5. **Analysis.** Give the proportion with a confidence interval. With 60 queries and 6 faulty ones, the proportion of 10% has a 95% interval of roughly 5% to 20%. Say that, and not "10%".

The threats to validity: whoever classifies knows who wrote the query, so hide the authorship; abandoned dashboards weigh as much as those that are read, so record the number of visits; and an excess equal to zero today does not prove correctness, so separate "no repetition in the data" from "no repetition possible under the schema".

# lembrar
## What is proof, what is measurement and what is choice
| Statement | Kind | What would overturn it |
|---|---|---|
| The sum after the join is $\sum_g m_g x_g$ | proof | nothing |
| A monoid aggregate ignores repetition only if it is idempotent | proof | nothing |
| Count, sum and minimum over a chain join cost the sum of the sizes of the tables | proof | a cycle in the query, or an aggregate that is not of a semiring |
| The closure of the key decides whether there can be repetition | proof | other declared rules, which change the closure |
| 4.2% of BIRD's answer keys are distorted | measurement, on one set | another criterion for "what the question meant" |
| Joins that grow are 16% of joins | measurement, on one cloud and one week | another set of customers |
| Add up before joining | recommendation | a language in which the measure carries its own grain |

::: debate Declare, measure or change the language?
**Declare.** Karayannidis argues that grain should be part of the type and that the error should be refused before anything runs. The strength is certainty. The weakness he recognises himself: grain is a declaration about the world, which cannot be read off the columns [@karayannidis2026, p. 3]. Someone has to write it, and maintain it.

**Measure.** Mahran takes the grain and the multiplicity from the data. The strength is that it works on databases without documentation, of which there are many: he cites 14 public projects in which the grain of 463 of 765 joins is unknown to the checking tool [@mahran2026, p. 4]. The weakness is that the measurement answers about today.

**Change the language.** Hyde and Fremlin propose that SQL should have **measures**, columns that know how to aggregate themselves. A measure is locked to the grain of the table where it was defined, and joining another table does not count it twice, as often happens with ordinary aggregates [@hyde2024, p. 4]. The strength is that the person querying needs to know nothing. The weakness is adoption: the proposal exists in two systems [@hyde2024, p. 1], and not in the standard the others follow.

The three positions do not exclude one another. Whoever defines the measure declares the grain, whoever runs the pipeline measures whether it holds, and the language can take away the chance of a mistake from whoever queries. The lesson [aula:semantica] treats the first part as team work.
:::

## Open questions and how to tackle them
::: aberto Warn about this query, not about the table
Giving a language model the grain of each table cut repetition errors from 18.4% to about 13% of runs, and did not eliminate them [@mahran2026, p. 1 and 9]. As a next step the author points to reporting the effect of the joins *in the query itself*, combining dependencies by rules [@mahran2026, p. 11].

*Question:* does a warning worked out for the query a person has only now written reduce the error more than a warning about the tables? *Method:* an experiment with three groups, using this lesson's closure checker to generate the warning. *Data:* queries by students or analysts, with known grain. *Threat:* the warning teaches, and the effect may come from learning; so vary the order of the tasks. *What would change the conclusion:* the same gain with a generic warning.
:::

::: aberto Check for loss, and not only for repetition
Working out the grain decides whether there can be repetition. Karayannidis warns that losing rows is a failure of the data, which his theory locates and does not decide [@karayannidis2026, p. 1 and 4].

*Question:* what share of the losses can be ruled out with mandatory foreign keys alone? *Method:* extend the closure with existence rules, "every job has at least one part", and measure on real schemas how many joins become guaranteed. *Data:* public schemas with declared constraints. *Threat:* analytical databases often declare no constraints, and the sample of public schemas may be more careful than reality. *What would change the conclusion:* finding that most losses come from filters, and not from a missing match.
:::

::: aberto How much of the progress is imitating the answer key
Even with all the help, the overall accuracy of the models on the real set rose by about three points, because many errors have other causes and because the set's own hints sometimes tell them to count repeats [@mahran2026, p. 2 and 10]. Jin and colleagues show that correcting answer keys moves systems by up to nine places in the ranking [@jin2026, p. 2].

*Question:* how much of the progress reported in translation to SQL is progress in imitating wrong answer keys? *Method:* reassess old and new systems on answer keys corrected by a data audit. *Data:* the corrected sets that the two studies published. *Threat:* whoever corrects also makes mistakes, and uses models similar to those being assessed. *What would change the conclusion:* the same order among systems before and after the correction.
:::

## How to go on
Read in this order. Section 2 of Mahran, two pages long, for the condition and the six trap designs. The first five pages of Simon and colleagues, which show an analysis session going wrong in three ways with data about cities. The article by Yan and Larson, to see the same algebra at the service of speed, and the first five pages of the one by Bakibayev and colleagues, who take it to the limit with a pizzeria example. And chapter 3 of Paulley's thesis, if you want to know what happens to the closure when nulls and outer joins come in.

Ribeiro, in a master's dissertation at the Federal University of São Carlos, takes another path from the same obstacle: instead of joining several fact tables, she proposes a technique for finding patterns across them together [@ribeiro2004]. It is a useful reminder. Sometimes the answer is not a better join.

Then go back to your own queries with one question: this measure has one value per what?
