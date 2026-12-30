# ideia
## A join is a filtered product, and the count comes from a sum
In relational algebra, a **relation** is a set of rows with the same columns. The most general definition of a join starts from the Cartesian product, which combines every row of $R$ with every row of $S$, and keeps the combinations for which a condition holds.

::: definicao Join with a condition
Given tables $R$ and $S$ and a condition $\theta$ on the columns of both, the join $R \bowtie_\theta S$ is the set of pairs $(r, s)$, with $r$ in $R$ and $s$ in $S$, for which $\theta(r, s)$ is true. When $\theta$ contains only equalities, it is called an **equijoin**.
:::

The definition says *what* comes out and nothing about *how* to work it out. No database builds the whole product when it can avoid doing so. Even so, the definition already answers the question in this lesson's aim: how many rows will come out.

For an equijoin on a key $k$, let $r_k$ be the number of rows of $R$ with key $k$, and $s_k$ the same number in $S$. Each row on one side meets every row on the other with the same key:

$$ |R \bowtie S| = \sum_{k} r_k \, s_k $$

The sum runs over the non-null keys. Three consequences follow directly:
- If the key is unique in $S$, every $s_k$ is 0 or 1. The result then has at most $|R|$ rows: the join doesn't multiply $R$.
- If, in addition, every row of $R$ has a key that is filled in and has a match in $S$, the result has exactly $|R|$ rows. That is the guarantee a mandatory foreign key gives you.
- If a key repeats on both sides, its contribution is a rectangle, $r_k$ by $s_k$. The size of either table doesn't cap it: only the product $|R| \cdot |S|$ does.

```svg alt="Grid of five rows of R by five rows of S. Key a fills a block of 3 by 2, key b a block of 1 by 2, and keys c and d fill none" legenda="Each shared key fills a rectangle of matches. Add up the areas to predict the count: repeated rows on one side multiply those on the other."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="205" y="22" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">rows of S</text><text x="48" y="154" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">rows</text><text x="48" y="173" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">of R</text><text x="137" y="50" fill="#c084fc" font-size="16" text-anchor="middle">a</text><text x="171" y="50" fill="#c084fc" font-size="16" text-anchor="middle">a</text><text x="205" y="50" fill="#c084fc" font-size="16" text-anchor="middle">b</text><text x="239" y="50" fill="#c084fc" font-size="16" text-anchor="middle">b</text><text x="273" y="50" fill="#c084fc" font-size="16" text-anchor="middle">d</text><text x="104" y="85" fill="#6aaeff" font-size="16" text-anchor="middle">a</text><rect x="122" y="64" width="30" height="30" rx="4" fill="#34d399" stroke="#34d399"/><text x="137" y="85" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="156" y="64" width="30" height="30" rx="4" fill="#34d399" stroke="#34d399"/><text x="171" y="85" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="190" y="64" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="224" y="64" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="258" y="64" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><text x="104" y="119" fill="#6aaeff" font-size="16" text-anchor="middle">a</text><rect x="122" y="98" width="30" height="30" rx="4" fill="#34d399" stroke="#34d399"/><text x="137" y="119" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="156" y="98" width="30" height="30" rx="4" fill="#34d399" stroke="#34d399"/><text x="171" y="119" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="190" y="98" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="224" y="98" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="258" y="98" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><text x="104" y="153" fill="#6aaeff" font-size="16" text-anchor="middle">a</text><rect x="122" y="132" width="30" height="30" rx="4" fill="#34d399" stroke="#34d399"/><text x="137" y="153" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="156" y="132" width="30" height="30" rx="4" fill="#34d399" stroke="#34d399"/><text x="171" y="153" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="190" y="132" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="224" y="132" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="258" y="132" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><text x="104" y="187" fill="#6aaeff" font-size="16" text-anchor="middle">b</text><rect x="122" y="166" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="156" y="166" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="190" y="166" width="30" height="30" rx="4" fill="#facc15" stroke="#facc15"/><text x="205" y="187" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="224" y="166" width="30" height="30" rx="4" fill="#facc15" stroke="#facc15"/><text x="239" y="187" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="258" y="166" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><text x="104" y="221" fill="#6aaeff" font-size="16" text-anchor="middle">c</text><rect x="122" y="200" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="156" y="200" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="190" y="200" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="224" y="200" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="258" y="200" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><text x="306" y="110" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">3 × 2 = 6</text><text x="306" y="186" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">1 × 2 = 2</text><text x="306" y="220" fill="#a9b7c6" font-size="16" text-anchor="start">c, d: 0</text><text x="200" y="250" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">total: 8 matches</text></svg>
```

The next experiment checks the formula. The query works out the sum of products without doing the join, then does the join and counts.

::: experimento The sum of the rectangles equals the join
Run it and change the values in the lists. Try to push the join past 20 rows without adding rows to either table.
```sql rodar
CREATE TABLE r AS SELECT unnest(['a', 'a', 'a', 'b', 'c']) AS k;
CREATE TABLE s AS SELECT unnest(['a', 'a', 'b', 'b', 'd']) AS k;

WITH nr AS (SELECT k, count(*) AS n FROM r GROUP BY k),
     ns AS (SELECT k, count(*) AS n FROM s GROUP BY k)
SELECT nr.k, nr.n AS in_r, ns.n AS in_s, nr.n * ns.n AS rectangle
FROM nr JOIN ns ON ns.k = nr.k
ORDER BY nr.k;

SELECT count(*) AS join_rows FROM r JOIN s ON s.k = r.k;
```
:::

The two rectangles add up to 6 + 2 = 8, the same number the join returns. Keys `c` and `d` contribute zero. The first `SELECT` stays cheap even on large tables, because it groups each side before joining. That makes it a good check to run before a join you have doubts about.

## Codd defined the join as a reconstruction, not as a filter
The 1970 paper that proposed the relational model doesn't start from the filtered product. Codd asks under what conditions two relations can be combined into a third **without losing information**. With $R$ between supplier and part, and $S$ between part and project, a join of $R$ with $S$ is *any* ternary relation $U$ that gives back $R$ and $S$ when projected [@codd1970, p. 383].

There may be several. The one he calls the **natural join** is one of them:

$$ R * S = \{ (a, b, c) : R(a, b) \wedge S(b, c) \} $$

::: teorema The natural join is the largest of them all
Every join $U$ of $R$ with $S$, in Codd's sense, is contained in $R * S$.
:::
::: demonstracao
Let $(a, b, c)$ be a row of $U$. Since the projection of $U$ on its first two columns is $R$, we have $R(a, b)$. Since the projection on its last two is $S$, we have $S(b, c)$. So $(a, b, c)$ satisfies the definition of $R * S$. The proof is this lesson's own; the paper gives the definition and examples.
:::

This changes how you read a query result. The natural join doesn't discover which combinations are true in the world. It returns **every combination compatible** with the two tables. Codd calls a value with more than one partner on both sides a *point of ambiguity*: it is what allows more than one join [@codd1970, p. 383-384]. It is the rectangle from the previous section with both sides longer than 1.

The same paper names the mistake that grows from there, the **connection trap**. If a supplier supplies part 1, and project X uses part 1, following the two links leads you to conclude that the supplier serves project X. In general that is false: the project's part 1 may have come from another supplier [@codd1970, p. 385]. SQL gives no warning, because the join did what it was asked to do.

::: exemplo The trap in a co-operative
A co-operative has two lists: which gardens grow each vegetable, and which markets sell each vegetable. Two gardens grow kale, and kale is sold at two markets. Joining on the vegetable returns 4 "garden, market" rows. Each garden may well deliver to a single market. The question "which garden delivers to which market" needs a third table, the deliveries. No query over the first two can recover it.
:::

Codd also describes the **cyclic join** of three relations, in which the last column of one becomes the first of another again [@codd1970, p. 384]. Keep that shape in mind. It comes back later in this text as the triangle query, the case that showed, almost forty years on, that joining tables two at a time can be a poor route in principle.

## Three communities use the same word with different rules
If you read an algebra book, an SQL manual and a theory paper, you meet three similar joins. The differences decide whether a theorem applies to your query.

| Who defines it | Repeated rows | Condition | Nulls |
|---|---|---|---|
| Codd, 1970 | don't exist: a relation is a set | equality on the common column | don't appear in the paper |
| SQL, as formalised by Guagliardo and Libkin | count: a table is a multiset | any expression | three-valued logic |
| Theory of size bounds | don't exist | equality between attributes | don't appear |

Guagliardo and Libkin wrote a formal semantics for the core of SQL, with multisets and nulls, and validated it by comparing its results with real databases on 100,000 randomly generated queries [@guagliardo2017, p. 27 and 33]. The authors of the size bound we will see later work with natural joins, and point out that their results carry over to equijoins but not to arbitrary conditions [@atserias2013, p. 2 of the open version].

The practical consequence: the formula $\sum r_k s_k$ holds in SQL, repeats and all. A bound proved for sets, on the other hand, only holds for your table if it has no repeated rows, or if you multiply by the repeats at the end.

## The outer join keeps the leftovers and changes the rules of the algebra
A left join puts two results together: the matches, and the rows on the left without a match, padded with nulls. Writing $R \bowtie^{\ell} S$ for the left join and $R \triangleright S$ for the **antijoin** (the rows of $R$ with no match in $S$):

$$ |R \bowtie^{\ell} S| = |R \bowtie S| + |R \triangleright S| $$

The **semijoin** $R \ltimes S$ is the missing sibling: the rows of $R$ with at least one match, each counted once, with no column from $S$. The semijoin and the antijoin split $R$ into two groups, so $|R \ltimes S| + |R \triangleright S| = |R|$. They never multiply rows.

::: experimento Eight joins over the same two tables
The tables are the ones from the lesson, with one person whose `id` is null and one signup without a person. Before you run it, write down the eight counts.
```sql rodar
CREATE TABLE people (id INTEGER, name VARCHAR);
INSERT INTO people VALUES (1, 'Ana'), (2, 'Bruno'), (3, 'Célia'),
  (4, 'Davi'), (NULL, 'Eva');
CREATE TABLE signups (person_id INTEGER, activity VARCHAR);
INSERT INTO signups VALUES
  (1, 'canoe'), (1, 'hike'), (2, 'hike'), (5, 'canoe'),
    (NULL, 'canoe');

SELECT 1 AS n, 'INNER' AS type, count(*) AS row_count
  FROM people JOIN signups ON id = person_id
UNION ALL SELECT 2, 'LEFT', count(*)
  FROM people LEFT JOIN signups ON id = person_id
UNION ALL SELECT 3, 'RIGHT', count(*)
  FROM people RIGHT JOIN signups ON id = person_id
UNION ALL SELECT 4, 'FULL', count(*)
  FROM people FULL JOIN signups ON id = person_id
UNION ALL SELECT 5, 'SEMI', count(*)
  FROM people SEMI JOIN signups ON id = person_id
UNION ALL SELECT 6, 'ANTI', count(*)
  FROM people ANTI JOIN signups ON id = person_id
UNION ALL SELECT 7, 'CROSS', count(*)
  FROM people CROSS JOIN signups
UNION ALL SELECT 8, 'INNER matching nulls', count(*)
  FROM people JOIN signups ON id IS NOT DISTINCT FROM person_id
ORDER BY n;
```
:::

Check the identities: 6 = 3 + 3 (left: matches plus antijoin), 2 + 3 = 5 people, and 8 = 3 matches + 3 people without a match + 2 signups without a match. The last row uses `IS NOT DISTINCT FROM`, the comparison that treats two nulls as equal. It joins Eva to the ownerless signup, a match that almost never makes sense in the world: two "don't knows" are not the same person. `SEMI JOIN` and `ANTI JOIN` are DuckDB spellings; in other databases, use `EXISTS` and `NOT EXISTS`.

Two useful properties of the inner join are lost in the outer one:
- **Monotonicity.** Adding a row to one of the tables never removes rows from an inner join. In a left join it does: when Célia makes her first signup, the row "Célia, NULL" disappears and another takes its place. Anyone who keeps the result up to date bit by bit has to know how to retract what was already published. The lesson "Join two streams" deals with that cost on data that never stops arriving.
- **Freedom of order.** The inner join is associative and commutative: the database can choose where to start. The outer join allows the swap only under conditions, which we will prove in "Line by line".

## What a join is not
Some neighbours get mistaken for it, and each mix-up produces a different error.

| Neighbour | How it differs | The mistake people make |
|---|---|---|
| Union (`UNION`) | stacks rows of the same shape; a join puts columns side by side | joining January and February on the date and losing almost everything |
| Foreign key | is a rule the database enforces on writing; a join neither needs it nor checks it | assuming a match exists because "the tables are related" |
| Spreadsheet lookup | returns the first match; a join returns them all | being surprised that the table grew |
| Relationship in the model | is a fact about the world; a join is only a compatible combination | falling into the connection trap |

The foreign key deserves one more sentence. You don't need it in order to join, but it tells you about the result: with it, you know the count before you run anything. The query planner uses that information too, as we will see. The lesson "Entity, key and relationship" shows how to declare it.

# imagine
## The day trip gets repetition right and hides three things
The scene with the two sheets gets the essential point right: anyone with two matches is called twice, and what happens to anyone without a match depends on a decision. It is also right that the decision is yours, not the sheet's.

It misleads in three ways.

**Only one side repeats.** Each person appears once on the group list. If the list had two rows for Ana, one with the old phone number and one with the new, and she had two signups, there would be four calls, and no row would be "wrong". The dangerous case is the rectangle, and the day trip only shows a single file.

**There is only one way to search.** Running your finger down the people and scanning the other sheet for every name is an algorithm, called nested loops. If both sheets were in number order, you could move down the two together, never going back: that is a merge join. If the signups were in a card index with a divider for each number, you would go straight to the right divider: that is a hash join. All three give the same result, and the work can differ by a factor of hundreds.

**There are only two sheets.** With six sheets (people, signups, activities, leaders, coaches, allergies), someone decides which two to cross-check first. Starting with the allergy sheet, which has three names, saves almost all the work. Starting with coaches and activities, which have nothing in common, creates a pile of useless combinations. Finding a good order has been studied at least since System R, in 1979 [@selinger1979].

There is one more thing the sheet can't show: the blank number. In real life, you would ask whose signup it was. The database doesn't ask. It compares with null, doesn't get "true" and carries on.

# preveja
## Getting joins wrong is common, and the mistake tends to stay
Taipalus and Perälä examined the final answers of 744 students from three cohorts of a database course in Finland: 8,773 queries, of which 2,765 were incorrect. They were interested in **persistent** errors, the ones left in the submitted answer even though the correct table was visible on screen the whole time [@taipalus2019, p. 199-200].

In the exercises with more than one table, logical join errors show up almost everywhere. In the exercise that asked for columns from more than one table, 40% of the wrong answers had a faulty join and 34% had a *missing* join [@taipalus2019, p. 200, table 2]. Syntax errors, which produce a message, were corrected more often than logical ones, which don't. That is why this lesson insists on predicting the count: the database isn't going to tell you.

Read the numbers within the limits of the study. These are cohorts from one university, with exercises designed to provoke certain errors, and the frequencies are out of wrong answers, not out of all answers. One result in the same study shows how much that matters: self-joins had success rates of 41% and 62% in two exercises, against 24% in earlier work by other authors [@taipalus2019, p. 201].

A later study asked 249 students at six universities, in four countries, what they were thinking when they chose an answer. All the misconceptions tested were present to some extent, from 1% to 52% [@miedema2023, p. 1-3]. One of them matters here: some people believe that the condition `ON c.id = s.id` **merges** the two columns into one, so they see no ambiguity in asking for `id` without a prefix [@miedema2023, p. 8]. The condition compares and does nothing else. Both columns are still there, and in an outer join they can hold different values: one filled in, the other null.

The same paper carries a lesson in method. Its question about forgotten joins was ambiguous and too long for the screen, and the authors warn that its result can't be relied on [@miedema2023, p. 9]. We don't use it.

## With nulls, intuition and the standard disagree
A survey with 175 participants, three quarters of them practitioners, asked them to build the answer they would like to get from queries involving nulls. Of the 175, 94 reached the end [@toussaint2022, p. 2613 and 2616]. For queries without negation, including joins, more than 90% agreed with SQL on each item. With `NOT IN`, only 15.4% agreed: 84.5% wanted more rows than SQL returns [@toussaint2022, p. 2619-2620, table 3].

The next experiment shows why. Both queries seem to say "people without a signup".

::: experimento Two similar questions, two answers
Predict how many rows come out of each. The data are the same, with one signup from a null person.
```sql rodar
CREATE TABLE people AS SELECT *
  FROM (VALUES (1, 'Ana'), (2, 'Bruno'), (3, 'Célia'), (4, 'Davi'))
    AS t(id, name);
CREATE TABLE signups AS SELECT *
  FROM (VALUES (1), (1), (2), (5), (NULL)) AS t(person_id);

SELECT name FROM people WHERE id NOT IN (SELECT person_id
  FROM signups);

SELECT name FROM people AS p
WHERE NOT EXISTS (SELECT 1
  FROM signups AS s WHERE s.person_id = p.id)
ORDER BY name;
```
:::

`3 NOT IN (1, 1, 2, 5, NULL)` amounts to "3 is different from 1, and from 2, and from 5, and from null". The last term is unknown, the conjunction never reaches true, and nobody gets through. A single null in a table of millions of rows empties the result. `NOT EXISTS` only asks whether some row satisfied the condition, and null doesn't satisfy it. That is the antijoin the person wanted.

There is a deeper discussion behind this. Libkin and Peterfreund show that the core of SQL could use ordinary two-valued logic without losing expressive power, and report that the people they consulted preferred that reading. The authors themselves treat the consultation as an initial confirmation, and ask for a larger study before anyone changes the language [@libkin2020, p. 1-2]. Until the standard changes, prefer `NOT EXISTS`.

## Four questions predict the count
Before you run a join, answer these in order:
1. On each side, is the key unique? If it is on one of them, the join doesn't multiply the other.
2. Are there null keys? They never match with `=`.
3. Does every key on one side exist on the other? If not, the leftovers decide between `INNER` and `LEFT`.
4. What does each row of the result represent? If you can't complete "one row per...", the query isn't ready.

The third question has a counting trap. In a left join, `count(*)` counts the row kept without a match, and `count(right_hand_column)` doesn't.

```sql rodar
CREATE TABLE people AS SELECT *
  FROM (VALUES (1, 'Ana'), (2, 'Bruno'), (3, 'Célia'))
    AS t(id, name);
CREATE TABLE signups AS SELECT *
  FROM (VALUES (1, 'canoe'), (1, 'hike'), (2, 'hike'))
    AS t(person_id, activity);

SELECT p.name, count(*) AS row_count, count(s.activity) AS signups
FROM people AS p LEFT JOIN signups AS s ON s.person_id = p.id
GROUP BY p.name ORDER BY p.name;
```

Célia has 1 row and 0 signups. A report using `count(*)` would say she had signed up for something. When what you are adding up is money, the multiplication has a lesson of its own, "The join that duplicates money".

# rodar
## The same result, three amounts of work
SQL describes the result. The database chooses among three families of algorithm:
- **Nested loops.** For each row of $R$, go through the whole of $S$. This makes $|R| \cdot |S|$ comparisons and accepts any condition, inequalities included.
- **Sort and merge.** Sort both sides by the key and move through the two together. It takes advantage of any order that already exists.
- **Hash.** Build a hash table from one side, called the **build** side, and look up each row of the other, the **probe** side, in it. It only works for equality.

The program below counts the steps of each in two cases. It is in Python because we want to see the loops, which SQL hides. It doesn't measure time: it measures comparisons and visits, which don't change from one machine to another.

::: experimento Count steps instead of seconds
Predict: in which case does the hash join lose its advantage?
```python rodar
def loops(r, s):
    steps = rows = 0
    for a in r:
        for b in s:
            steps += 1
            rows += a == b
    return steps, rows


def hashing(r, s):
    table, steps, rows = {}, 0, 0
    for a in r:
        steps += 1
        table[a] = table.get(a, 0) + 1
    for b in s:
        steps += 1 + table.get(b, 0)
        rows += table.get(b, 0)
    return steps, rows


def merging(r, s):
    r, s = sorted(r), sorted(s)
    i = j = steps = rows = 0
    while i < len(r) and j < len(s):
        steps += 1
        if r[i] < s[j]:
            i += 1
        elif r[i] > s[j]:
            j += 1
        else:
            key, m, n = r[i], 0, 0
            while i < len(r) and r[i] == key:
                i, m = i + 1, m + 1
            while j < len(s) and s[j] == key:
                j, n = j + 1, n + 1
            steps += m * n
            rows += m * n
    return steps, rows


cases = {
    "unique key in R": (list(range(1000)), list(range(1000)) * 5),
    "a single key": ([7] * 1000, [7] * 5000),
}
for name, (r, s) in cases.items():
    for algorithm in (loops, hashing, merging):
        steps, rows = algorithm(r, s)
        label = f"{name:17} {algorithm.__name__:9}"
        print(f"{label} steps {steps:>9} rows {rows:>8}")
```
:::

In the first case, 5 million comparisons become 11 thousand steps. In the second, nobody wins: the **result** itself has 5 million rows, and producing them already costs that much. The merge count leaves out the sorting, which adds work of the order of $n \log n$ on each side that arrives out of order.

The cost model to take away, for an in-memory hash equijoin, is this:

$$ \text{cost} \approx |R| + |S| + |R \bowtie S| $$

The first two terms are unavoidable for anyone who reads the tables. The third is the one that explodes. No algorithm avoids it when it is the final answer. When it is only a step along the way, avoiding it is possible, and that is what almost all the research in "Line by line" is about.

## The planner has to guess the size before it joins
To choose the algorithm and the order, the database estimates the **cardinality**, meaning the number of rows, of each intermediate result. The classic formula already appears in System R, in 1979, as a selectivity factor [@selinger1979, table 1], and is still used in PostgreSQL. With $d_R$ and $d_S$ distinct key values on each side:

$$ \text{estimate} = \frac{|R| \cdot |S|}{\max(d_R, d_S)} $$

It follows from two assumptions. **Uniformity:** each value appears the same number of times, so $r_k = |R|/d_R$ and $s_k = |S|/d_S$. **Inclusion:** every value on the side with fewer distinct values exists on the other, so there are $\min(d_R, d_S)$ keys in common. Substituting into the sum of rectangles:

$$ \min(d_R, d_S) \cdot \frac{|R|}{d_R} \cdot \frac{|S|}{d_S} = \frac{|R| \cdot |S|}{\max(d_R, d_S)} $$

A third assumption comes in when there are filters. **Independence:** the fraction that passes two filters is the product of the fractions. Leis and others list the three as the basis of the PostgreSQL estimator [@leis2015, p. 206].

The formula is right when a foreign key points to a primary key. It fails when keys are uneven. In the next experiment, 998 rows are spread over 100 keys, with key 1 appearing 200 times, key 2 appearing 100 times, key 3, 66 times, and so on. The table is joined with copies of itself, always on the same key.

::: experimento The error multiplies with every join
The `error` column is how many times larger the actual size is than the estimate.
```sql rodar
CREATE TABLE visits AS
SELECT k FROM range(1, 101) AS keys(k), range(0, 200 // k)
  AS copies(i);

SELECT count(*) AS row_count, count(DISTINCT k) AS keys,
  max(n) AS largest_group
FROM (SELECT k, count(*) OVER (PARTITION BY k) AS n FROM visits);

WITH groups AS (SELECT k, count(*)::DOUBLE AS n
  FROM visits GROUP BY k),
     total AS (SELECT sum(n) AS row_count, count(*) AS keys
       FROM groups)
SELECT j AS joins,
       sum(n ^ (j + 1))::BIGINT AS actual_size,
       round(max(row_count ^
         (j + 1) / keys ^ j))::BIGINT AS estimated,
       round(sum(n ^ (j + 1)) / max(row_count ^
         (j + 1) / keys ^ j), 1) AS error
FROM groups, total, range(1, 6) AS steps(j)
GROUP BY j ORDER BY j;

SELECT count(*) AS check_with_2_joins
FROM visits AS a JOIN visits AS b ON b.k = a.k
  JOIN visits AS c ON c.k = a.k;
```
:::

With one join, the error is a factor of 6.5. With three, it passes 1,700. With five, 600 thousand. The chart uses a logarithmic scale, and the gap between the lines grows almost in a straight line: the error is multiplied by a factor at each step, not added to.

```svg alt="Chart on a logarithmic scale: from one to five joins, the actual size rises from 65 thousand to 65 trillion and the estimate from 10 thousand to 99 million" legenda="Each horizontal band is a thousand times the one below. The two almost straight lines show that the error factor multiplies with every join."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M66 238H350" stroke="#33445a"/><text x="62" y="243.0" fill="#a9b7c6" font-size="15" text-anchor="end">1e3</text><path d="M66 185H350" stroke="#33445a"/><text x="62" y="190.2" fill="#a9b7c6" font-size="15" text-anchor="end">1e6</text><path d="M66 132H350" stroke="#33445a"/><text x="62" y="137.39999999999998" fill="#a9b7c6" font-size="15" text-anchor="end">1e9</text><path d="M66 80H350" stroke="#33445a"/><text x="62" y="84.6" fill="#a9b7c6" font-size="15" text-anchor="end">1e12</text><path d="M74 206 L140 168 L206 128 L272 88 L338 48" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="74" cy="206" r="4.5" fill="#fb8b8b"/><circle cx="140" cy="168" r="4.5" fill="#fb8b8b"/><circle cx="206" cy="128" r="4.5" fill="#fb8b8b"/><circle cx="272" cy="88" r="4.5" fill="#fb8b8b"/><circle cx="338" cy="48" r="4.5" fill="#fb8b8b"/><path d="M74 220 L140 203 L206 185 L272 168 L338 150" fill="none" stroke="#6aaeff" stroke-width="3" stroke-dasharray="7 5"/><circle cx="74" cy="220" r="4.5" fill="#6aaeff"/><circle cx="140" cy="203" r="4.5" fill="#6aaeff"/><circle cx="206" cy="185" r="4.5" fill="#6aaeff"/><circle cx="272" cy="168" r="4.5" fill="#6aaeff"/><circle cx="338" cy="150" r="4.5" fill="#6aaeff"/><text x="262" y="62" fill="#fb8b8b" font-size="16" text-anchor="end" font-weight="700">actual size</text><text x="350" y="182" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">estimated</text><text x="74" y="260" fill="#a9b7c6" font-size="15" text-anchor="middle">1</text><text x="140" y="260" fill="#a9b7c6" font-size="15" text-anchor="middle">2</text><text x="206" y="260" fill="#a9b7c6" font-size="15" text-anchor="middle">3</text><text x="272" y="260" fill="#a9b7c6" font-size="15" text-anchor="middle">4</text><text x="338" y="260" fill="#a9b7c6" font-size="15" text-anchor="middle">5</text><text x="206" y="281" fill="#a9b7c6" font-size="15" text-anchor="middle">number of joins</text></svg>
```

Ioannidis and Christodoulakis proved this behaviour in 1991: under their model, the maximum error in the result grows exponentially with the number of joins [@ioannidis1991, p. 268 and 271]. A short version of the argument fits here.

::: teorema Relative errors multiply
Suppose an estimate is obtained as a product, $\widehat{n} = c_0 \cdot f_1 \cdots f_j$, in which each estimated factor differs from the true one by a factor of at most $1 + d$, with $d > 0$. Then the estimate can differ from the actual value by $(1 + d)^{j+1}$, and that limit is reached.
:::
::: demonstracao
Write each estimated factor as the true one times $e_i$, with $1/(1+d) \le e_i \le 1 + d$. The ratio of the estimate to the actual value is $e_0 e_1 \cdots e_j$, which lies between $(1+d)^{-(j+1)}$ and $(1+d)^{j+1}$. If all the errors point the same way, with $e_i = 1+d$ for every $i$, the upper limit is reached. The proof is this lesson's own, for a simpler model than the one in the paper.
:::

This has an uncomfortable consequence. If each factor is off by only 20%, ten factors already allow an error of $1.2^{10}$, about 6 times. Errors can also cancel out, and often do. The theorem speaks of the worst case, not the typical one.

## In real data, the errors have a size and a direction
Leis and others measured this with a film data set of 21 tables and 113 queries with 3 to 16 joins. They compared five systems and more than 100,000 estimates with the true sizes. In PostgreSQL, the share of estimates wrong by a factor of 10 or more was 16% with one join, 32% with two and 52% with three. All the systems tended to **underestimate** [@leis2015, p. 205-208].

The cause they point to is correlation that crosses the join. Actors born in Paris appear in French films more often than average. One column is in the table of people, the other in the table of films, and no single-table statistic sees the link [@leis2015, p. 210].

The program below builds a case of this kind and asks DuckDB what it expected and what it found. A festival has 1,000 pieces, 100 of them choral, and 1,000 artists, 100 of them sopranos. In the cast list, a choral piece only has sopranos, and sopranos only sing in choral pieces.

::: experimento Estimated and actual in the database's plan
The query asks for the cast rows in which the piece is choral and the voice is soprano. Read it from the bottom up: the scans come before the joins.
```python rodar
import json

import duckdb

db = duckdb.connect()
db.execute("SET threads = 1")
db.execute("""
CREATE TABLE pieces AS
  SELECT i AS id, CASE WHEN i < 100 THEN 'choral' ELSE 'other' END
    AS type
  FROM range(1000) t(i);
CREATE TABLE artists AS
  SELECT i AS id, CASE WHEN i < 100 THEN 'soprano' ELSE 'other' END
    AS voice
  FROM range(1000) t(i);
CREATE TABLE casting AS
  SELECT p.id AS piece_id, a.id AS artist_id
  FROM pieces p JOIN artists a
  ON (p.id < 100) = (a.id < 100) AND (p.id + a.id) % 10 = 0;
""")
query = """
SELECT count(*) FROM casting c
JOIN pieces p ON p.id = c.piece_id
JOIN artists a ON a.id = c.artist_id
WHERE p.type = 'choral' AND a.voice = 'soprano'
"""
total = db.execute("SELECT count(*) FROM casting").fetchone()[0]
print("rows in casting:", total)
text = db.execute("EXPLAIN (ANALYZE, FORMAT JSON) " + query)
plan = json.loads(text.fetchone()[1])


def show(node, indent=0):
    extra = node.get("extra_info", {})
    if "Estimated Cardinality" in extra:
        table = extra.get("Table", "").split(".")[-1]
        name = "  " * indent + node["name"] + " " + table
        estimated = extra["Estimated Cardinality"]
        actual = node["intermediate_rows"]
        print(f"{name:27} estimated {estimated:>6} actual {actual:>6}")
        indent += 1
    for child in node.get("children", []):
        show(child, indent)


show(plan["operator"][0])
```
:::

Compare the two columns. The database expected 19,285 rows from the top join and found 1,000. If it had known the exact proportions, 1,000 in 82,000 for each filter, and assumed independence, it would have expected $82000 \cdot (1000/82000)^2 \approx 12$ rows. One sum errs on the high side and the other on the low side, because neither knows that the two filters pick **the same** rows. The estimated numbers belong to the version of DuckDB used here and may change in another. The actual one won't.

Notice the scan of the cast list too: it returns 1,000 rows, not 82,000. The database used the keys it had already found in the small tables to drop rows during the scan, before joining. That is the semijoin idea at work inside the plan, and we will come back to it. To read plans at leisure, see "Indexes and the query plan" and, for Spark, "Read the execution plan".

# linhas
## `ON` and `WHERE` only part ways in the outer join
In an inner join, moving a condition from `ON` to `WHERE` doesn't change the result: both filter pairs. In an outer join, `ON` acts before the padding with nulls and `WHERE` acts after it. "Break it on purpose" showed the effect. Here is the exact rule.

Say that a condition $p$ **rejects nulls** on $S$ when it isn't true for any row whose $S$ columns are all null. `activity = 'hike'` does. `activity IS NULL` doesn't, and neither does `coalesce(activity, 'hike') = 'hike'`.

::: teorema When a left join becomes an inner join
If $p$ rejects nulls on $S$, then filtering $R \bowtie^{\ell} S$ by $p$ gives the same as filtering $R \bowtie S$ by $p$.
:::
::: demonstracao
The result of $R \bowtie^{\ell} S$ is the pairs of $R \bowtie S$ plus one row for each $r$ without a match, with the $S$ columns null. On the rows of the second group, $p$ isn't true, by assumption, and the filter drops them all. On the first group, both sides filter the same rows by the same condition. So the results are equal.
:::

The theorem explains the mistake in the lesson and gives the database a correct rewrite: swap the outer join for the inner one, which has more freedom of order. The program shows DuckDB doing it. It reads from the plan the join type the database chose.

```python rodar
import duckdb

db = duckdb.connect()
db.execute("SET threads = 1")
db.execute("""
CREATE TABLE people AS SELECT i AS id FROM range(1000) t(i);
CREATE TABLE signups AS
  SELECT i % 500 AS person_id, i % 7 AS day FROM range(3000) t(i);
""")
base = """SELECT count(*) FROM people p
LEFT JOIN signups s ON s.person_id = p.id """
conditions = ("", "WHERE s.day = 3", "WHERE s.day IS NULL", "WHERE coalesce(s.day, 3) = 3")
for condition in conditions:
    plan = db.execute("EXPLAIN " + base + condition).fetchone()[1]
    kind = plan.split("Join Type:")[1].split()[0]
    rows = db.execute(base + condition).fetchone()[0]
    name = condition or "(no filter)"
    print(f"{name:29} join {kind:6} {rows:>5} rows")
```

Only the filter that rejects nulls turned into `INNER`. The `RIGHT` type in the other cases is the same left join with its sides swapped: the database preferred to build the hash table from the other side. With `coalesce`, 929 rows come out: 429 signups for day 3 and the 500 people with no signup, whom `coalesce` passed off as signed up for day 3. This is a real defect in reports, created by someone trying to "deal with the null".

## The outer join is associative only under a condition
For the inner join, $(R \bowtie S) \bowtie T = R \bowtie (S \bowtie T)$ when each condition uses only the tables within its reach. For the outer join, the counterexample has one row in each table.

```sql rodar
CREATE TABLE r AS SELECT 1 AS a;
CREATE TABLE s AS SELECT 2 AS b, 7 AS c;
CREATE TABLE t AS SELECT 9 AS d;

SELECT 'r with s first' AS join_order, a, b, c, d
FROM (r LEFT JOIN s ON a = b) LEFT JOIN t ON c = d OR c IS NULL
UNION ALL
SELECT 's with t first', a, b, c, d
FROM r LEFT JOIN (s LEFT JOIN t ON c = d OR c IS NULL) ON a = b;
```

In the first order, the row of `r` finds no match in `s`, reaches the second join with `c` null, and the condition `c IS NULL` matches it with `t`. In the second, `s` and `t` are joined earlier, and `c` is 7: there is no match with `t`. Both queries are valid and answer different questions.

::: teorema A sufficient condition for regrouping left joins
Let $p$ be a condition between $R$ and $S$, and $q$ a condition between $S$ and $T$ that rejects nulls on $S$. Then
$$ (R \bowtie^{\ell}_p S) \bowtie^{\ell}_q T = R \bowtie^{\ell}_p (S \bowtie^{\ell}_q T) $$
:::
::: demonstracao
Take a row $r$ of $R$ and see what it produces on each side.

**Case 1: $r$ has matches in $S$.** On the left, each pair $(r, s)$ goes on to the second join and produces $(r, s, t)$ for every $t$ with $q(s, t)$, or $(r, s, \text{nulls})$ if there is none. On the right, $S \bowtie^{\ell}_q T$ has, for the same $s$, exactly those endings. Since $p$ only looks at $r$ and $s$, the join with $r$ keeps them all. The two sides agree, with the same repeats.

**Case 2: $r$ has no match in $S$.** On the left, the first join produces $(r, \text{nulls})$. Since $q$ rejects nulls on $S$, no $t$ matches, and the result is $(r, \text{nulls}, \text{nulls})$. On the right, every row of $S \bowtie^{\ell}_q T$ carries a genuine $s$, because $S$ is the side that is kept. So $p$ fails on all of them, and the same row comes out.
:::

Case 2 shows what the assumption is for: without it, $T$ could match a row that doesn't exist. The result is known in the literature on query planning. Moerkotte's book gives it along with the other equivalences, and notes that the original proofs, by Galindo-Legaria, held only for sets [@moerkotte2026, p. 262-263]. The proof above keeps track of repeats and holds for SQL tables.

PostgreSQL uses this freedom: its documentation says that most cases of `LEFT JOIN` or `RIGHT JOIN` can be rearranged to some extent, and that only `FULL JOIN` fixes the order completely [@pgjoin]. For the person writing the query, a reading rule remains: after a `LEFT JOIN`, every condition on the right-hand table, including one in the `ON` of a later join, has to answer the question "and if it is null?".

### Sometimes the whole join is redundant
If the key is unique in $S$ and the query uses no column from $S$, the left join does nothing.

::: lema A left join with no effect
If `S.k` is unique, then $R \bowtie^{\ell} S$, projected on the columns of $R$, is equal to $R$, with the same repeats.
:::
::: demonstracao
Each row of $R$ has zero matches or one in $S$. With one, it comes out once. With none, it also comes out once, padded with nulls. The columns of $R$ don't change in either case.
:::

The inner join needs more: every row of $R$ must have a match, which a mandatory foreign key guarantees. This is how a declared constraint becomes information about performance. Queries generated by reporting tools often join dimensions nobody asked for, and the lemma says when they can go.

The lemma allows the database to remove the join. It doesn't force it to. In the tests run for this lesson, DuckDB 2.0.1 kept the join in the plan even with the primary key declared. Check your own database's plan before you count on it. If the join is still there, take it out of the query by hand: the lemma guarantees that the result doesn't change.

## Inside the hash join: the memory you need is a square root
An in-memory hash join has two phases. The build reads the smaller side and stores each row at the position given by a function $h$ of the key. The probe reads the other side and, for each row, looks only at position $h(k)$. Rows with equal keys land in the same position, so no match is lost. Different keys may collide, which is why the actual key is compared at the end.

What if the smaller side doesn't fit in memory? The idea, developed in the Japanese GRACE project and refined by Shapiro, is to **partition**: apply another hash function to both sides and write each of them out in $B$ pieces. Rows with the same key go to the partition with the same number, so partition $i$ of $R$ only has to meet partition $i$ of $S$.

```svg alt="Tables R and S are split into four partitions by the same function. Each partition of R meets only the one with the same number from S. The third partition of R is much larger than the others" legenda="Rows with the same key land in the partition with the same number, so each pair of partitions is settled on its own in memory. The one in red shows when the plan fails."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="48" y="26" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">R</text><text x="352" y="26" fill="#c084fc" font-size="17" text-anchor="middle" font-weight="700">S</text><text x="200" y="26" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">pairs of partitions</text><rect x="22" y="40" width="52" height="204" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="1.5"/><rect x="326" y="40" width="52" height="204" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="1.5"/><path d="M74 142 C100 142 100 57.0 122 57.0" fill="none" stroke="#6aaeff" stroke-width="1.5"/><path d="M326 142 C300 142 300 57.0 278 57.0" fill="none" stroke="#c084fc" stroke-width="1.5"/><rect x="124" y="40" width="64" height="34" rx="4" fill="#6aaeff" opacity=".32"/><rect x="212" y="40" width="64" height="34" rx="4" fill="#c084fc" opacity=".32"/><text x="156" y="63.0" fill="#e6edf3" font-size="15" text-anchor="middle">R1</text><text x="244" y="63.0" fill="#e6edf3" font-size="15" text-anchor="middle">S1</text><path d="M188 57.0H212" stroke="#34d399" stroke-width="3"/><path d="M74 142 C100 142 100 99.0 122 99.0" fill="none" stroke="#6aaeff" stroke-width="1.5"/><path d="M326 142 C300 142 300 99.0 278 99.0" fill="none" stroke="#c084fc" stroke-width="1.5"/><rect x="124" y="82" width="64" height="34" rx="4" fill="#6aaeff" opacity=".32"/><rect x="212" y="82" width="64" height="34" rx="4" fill="#c084fc" opacity=".32"/><text x="156" y="105.0" fill="#e6edf3" font-size="15" text-anchor="middle">R2</text><text x="244" y="105.0" fill="#e6edf3" font-size="15" text-anchor="middle">S2</text><path d="M188 99.0H212" stroke="#34d399" stroke-width="3"/><path d="M74 142 C100 142 100 163.0 122 163.0" fill="none" stroke="#6aaeff" stroke-width="1.5"/><path d="M326 142 C300 142 300 163.0 278 163.0" fill="none" stroke="#c084fc" stroke-width="1.5"/><rect x="124" y="124" width="64" height="78" rx="4" fill="#6aaeff" opacity=".32"/><rect x="212" y="124" width="64" height="40" rx="4" fill="#c084fc" opacity=".32"/><text x="156" y="169.0" fill="#e6edf3" font-size="15" text-anchor="middle">R3</text><text x="244" y="150" fill="#e6edf3" font-size="15" text-anchor="middle">S3</text><path d="M188 144H212" stroke="#fb8b8b" stroke-width="3"/><path d="M74 142 C100 142 100 227.0 122 227.0" fill="none" stroke="#6aaeff" stroke-width="1.5"/><path d="M326 142 C300 142 300 227.0 278 227.0" fill="none" stroke="#c084fc" stroke-width="1.5"/><rect x="124" y="210" width="64" height="34" rx="4" fill="#6aaeff" opacity=".32"/><rect x="212" y="210" width="64" height="34" rx="4" fill="#c084fc" opacity=".32"/><text x="156" y="233.0" fill="#e6edf3" font-size="15" text-anchor="middle">R4</text><text x="244" y="233.0" fill="#e6edf3" font-size="15" text-anchor="middle">S4</text><path d="M188 227.0H212" stroke="#34d399" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M74 142 C100 142 100 57 122 57"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M326 142 C300 142 300 57 278 57"/></circle><text x="200" y="266" fill="#fb8b8b" font-size="15" text-anchor="middle">R3 is large: one concentrated key</text></svg>
```

::: teorema Memory that suffices for two passes
Let $|R|$ be the size of the smaller side in disk blocks and $M$ the memory in blocks. If the partitions come out the same size, two passes are enough when $M$ is about $\sqrt{|R|}$.
:::
::: demonstracao
In the first pass, each partition needs one block of memory to collect rows before writing them. So the number of partitions is at most $M$. In the second, each partition of $R$, of size $|R|/M$, has to fit in $M$ blocks. That requires $|R|/M \le M$, or $M \ge \sqrt{|R|}$. The extra block for reading the input and the slack in the hash table change the constant, not the root.
:::

The size of the larger side doesn't appear: it is streamed against the partition's table. Shapiro gives the same order of magnitude and an example from the time: with 4 MB of memory, you could join a smaller relation of up to 325 MB [@shapiro1986, p. 240]. His **hybrid** algorithm keeps the first partition in memory instead of writing it out, and dominates the others the paper compares, in the paper's analytical model, for large relations [@shapiro1986, p. 239 and 250].

The fragile assumption is "partitions of the same size". A key that holds half the rows puts half the table in a single partition, and no hash function splits rows with equal keys. It is the same rectangle as before, now as a memory problem. If the database often spills to disk, look at the most repeated key before you ask for more memory.

::: debate Sort or hash?
The dispute is almost fifty years old, and the answer has changed with the machine and with the question.

**1979.** System R chose only between nested loops and merging sorted scans. It cited a study according to which, except for very small relations, one of the two was always the best or nearly so [@selinger1979, section 5]. The hash join wasn't among the options.

**1986.** Shapiro concludes that, with enough memory and large relations, the hash algorithms are the most efficient. He observes that the commercial systems of the day didn't have them [@shapiro1986, p. 240].

**2013.** With instructions that compare several values at once, other groups were predicting the return of sorting. Balkesen and others reimplemented both families with equal care, and the partitioned hash join stayed ahead in most cases. Sorting only comes close with very large inputs [@balkesen2013, p. 85 and 96].

**2021.** Bandle, Giceva and Neumann put the partitioned hash join inside a complete system and measured the 59 joins of TPC-H. It brought a noticeable gain in **one**. The isolated experiments used narrow rows that almost always had a match, and real queries have wide rows, many without one [@bandle2021, p. 168-169].

The last two studies don't contradict each other. One asks which algorithm is faster on its own, the other which one pays off in a system. If you are choosing a database, the second question is the one that matters. Sorting is still useful when the data already arrive in order, when the output needs an order and for inequality conditions.
:::

## With inequalities, the way you write it chooses the algorithm
Hashing doesn't help when the condition is "the visit fell within the campaign period". Two nearby keys go to positions that have nothing to do with each other. Sorting helps, because whatever satisfies `a.x < c.x` sits together, at the start or the end of the sorted list.

The experiment asks DuckDB for five joins between the same tables and shows the operator it chose. The last two conditions are **equivalent**: the distance between the numbers is at most 2.

::: experimento Five conditions, four operators
Predict which of the five forces the database to compare everything with everything.
```python rodar
import re

import duckdb

db = duckdb.connect()
db.execute("SET threads = 1")
db.execute("""
CREATE TABLE a AS SELECT i AS x, i + 5 AS y FROM range(3000) t(i);
CREATE TABLE c AS
  SELECT i * 2 AS x, i * 2 + 3 AS y FROM range(3000) t(i);
""")
conditions = (
    "a.x = c.x",
    "a.x < c.x",
    "a.x <= c.y AND c.x <= a.y",
    "abs(a.x - c.x) <= 2",
    "a.x BETWEEN c.x - 2 AND c.x + 2",
)
for condition in conditions:
    query = "SELECT count(*) FROM a JOIN c ON " + condition
    plan = db.execute("EXPLAIN " + query).fetchone()[1]
    operator = re.search(r"─ ([A-Z][A-Za-z ]* Join) ", plan)[1]
    rows = db.execute(query).fetchone()[0]
    print(f"{condition:32} {operator:21} {rows:>8}")
```
:::

`Blockwise Nl Join` is nested loops, in blocks. The database fell back on it for `abs(a.x - c.x) <= 2` because the function mixes columns from both sides, and nothing is left to sort. The same question written with `BETWEEN` leaves one column on each side of the comparison, and the database used an interval operator, which works on the tables in sorted order. Both return 7,499 rows. With 3,000 rows per table, you can't see the difference. With 3 million, one of them makes 9 trillion comparisons.

The rule to keep: **on each side of the comparison, isolate the columns of a single table**. It is the join version of what "Indexes and the query plan" shows with a function applied to an indexed column. Notice, too, the count for `a.x < c.x`: 6.7 million rows out of 3,000 and 3,000. With a loose inequality, a large share of the product gets through, and no algorithm makes that cheap. Almost always, a limit on the other side is missing.

## Choosing the order is a truly hard problem
With two tables, there is one join. With ten, the number of possible trees passes 17 billion.

::: teorema How many join trees there are
The number of binary trees with $n$ tables at the leaves, counting as different those that swap the sides of a join, is
$$ \frac{(2n-2)!}{(n-1)!} $$
:::
::: demonstracao
By induction. For $n = 1$ there is one tree, and the formula gives $0!/0! = 1$. A tree with $n - 1$ leaves has $2n - 3$ nodes, counting leaves and joins. To include table $n$, choose one of those nodes and place above it a new join between the subtree that was there and table $n$, which can go on the left or on the right. That makes $2(2n-3)$ choices, and each tree with $n$ leaves arises exactly once: remove leaf $n$ and the join that held it, and you are back at the tree it came from. So the total is multiplied by $2(2n-3)$ at each step. And
$$ \frac{(2n-2)!}{(n-1)!} = \frac{(2n-2)(2n-3)}{n-1} \cdot \frac{(2n-4)!}{(n-2)!} = 2(2n-3) \cdot \frac{(2n-4)!}{(n-2)!} $$
which completes the induction.
:::

The formula appears in Moerkotte's book with a table of values: 1,680 for five tables and 17,643,225,600 for ten [@moerkotte2026, p. 42 and 45].

System R showed that you don't have to visit them all. The observation is that, once a set of tables has been joined, the cost of what remains doesn't depend on the order used *inside* the set. So the best plan for a set uses the best plans of its subsets. This is **dynamic programming**: solve the pairs, then the triples, and keep the winner for each set. The paper stores at most $2^n$ solutions, times the number of useful sort orders [@selinger1979, section 5].

::: experimento A planner in twenty lines
The cost of a plan is the sum of the sizes of the intermediate results and the final one. We run the same algorithm twice: with the true selectivities and with one of them wrong.
```python rodar
from itertools import combinations

ROWS = {"A": 1_000, "B": 10_000, "C": 10_000, "D": 1_000}
ACTUAL = {"AB": 1_000, "BC": 100, "CD": 10_000}
ESTIMATED = ACTUAL | {"BC": 1_000_000}


def size(group, divide):
    total = 1
    for table in group:
        total *= ROWS[table]
    for pair, divisor in divide.items():
        if set(pair) <= set(group):
            total //= divisor
    return total


def best_plan(tables, divide):
    best = {t: (0, t) for t in tables}
    for k in range(2, len(tables) + 1):
        for group in map("".join, combinations(tables, k)):
            options = []
            for m in range(1, k):
                for side in map("".join, combinations(group, m)):
                    rest = "".join(sorted(set(group) - set(side)))
                    a, b = best[side], best[rest]
                    cost = a[0] + b[0] + size(group, divide)
                    options.append((cost, f"({a[1]} {b[1]})"))
            best[group] = min(options)
    return best[tables]


print("with the actual numbers:", *best_plan("ABCD", ACTUAL))
print("with the wrong estimate:", *best_plan("ABCD", ESTIMATED))
steps = [size(g, ACTUAL) for g in ("BC", "BCD", "ABCD")]
print("the second plan, in real life:")
print(" + ".join(map(str, steps)), "=", sum(steps))
```
:::

The algorithm did everything right both times. With the wrong estimate, it thought it was paying 120 and paid 1,200,000, against 111,000 for the best plan. An error in **one** selectivity cost almost eleven times as much. No more thorough search can fix that, because the search was already exhaustive.

```svg alt="Two join trees for tables A, B, C and D. The one on the left joins A with B and C with D and adds up to 111 thousand rows. The one on the right starts with B and C, produces a million rows and adds up to 1.2 million" legenda="The number in each box is the actual size of that join. Both trees end in the same answer. What changes is what gets produced before it."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M200 20V282" stroke="#33445a"/><text x="100" y="26" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">real numbers</text><text x="300" y="26" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">wrong estimate</text><path d="M100 74L54 124" stroke="#a9b7c6" stroke-width="1.5"/><path d="M100 74L148 124" stroke="#a9b7c6" stroke-width="1.5"/><path d="M54 154L30 194" stroke="#a9b7c6" stroke-width="1.5"/><path d="M54 154L78 194" stroke="#a9b7c6" stroke-width="1.5"/><path d="M148 154L124 194" stroke="#a9b7c6" stroke-width="1.5"/><path d="M148 154L172 194" stroke="#a9b7c6" stroke-width="1.5"/><rect x="54.0" y="44" width="92" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="100" y="65" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">100,000</text><rect x="15.0" y="124" width="78" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="54" y="145" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">10,000</text><rect x="109.0" y="124" width="78" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="148" y="145" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">1,000</text><circle cx="30" cy="209" r="15" fill="#6aaeff" opacity=".3"/><text x="30" y="215" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">A</text><circle cx="78" cy="209" r="15" fill="#6aaeff" opacity=".3"/><text x="78" y="215" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">B</text><circle cx="124" cy="209" r="15" fill="#6aaeff" opacity=".3"/><text x="124" y="215" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">C</text><circle cx="172" cy="209" r="15" fill="#6aaeff" opacity=".3"/><text x="172" y="215" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">D</text><path d="M330 74L296 98" stroke="#a9b7c6" stroke-width="1.5"/><path d="M330 74L372 104" stroke="#a9b7c6" stroke-width="1.5"/><path d="M296 128L268 152" stroke="#a9b7c6" stroke-width="1.5"/><path d="M296 128L338 158" stroke="#a9b7c6" stroke-width="1.5"/><path d="M268 182L244 215" stroke="#a9b7c6" stroke-width="1.5"/><path d="M268 182L292 215" stroke="#a9b7c6" stroke-width="1.5"/><rect x="280.0" y="44" width="92" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="326" y="65" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">100,000</text><rect x="244.0" y="98" width="92" height="30" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="290" y="119" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">100,000</text><rect x="218.0" y="152" width="100" height="30" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="268" y="173" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">1,000,000</text><circle cx="376" cy="118" r="15" fill="#6aaeff" opacity=".3"/><text x="376" y="124" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">A</text><circle cx="344" cy="172" r="15" fill="#6aaeff" opacity=".3"/><text x="344" y="178" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">D</text><circle cx="244" cy="230" r="15" fill="#6aaeff" opacity=".3"/><text x="244" y="236" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">B</text><circle cx="292" cy="230" r="15" fill="#6aaeff" opacity=".3"/><text x="292" y="236" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">C</text><text x="100" y="278" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">sum: 111,000</text><text x="300" y="278" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">sum: 1,200,000</text></svg>
```

The general problem is NP-hard. Ibaraki and Kameda proved it for one kind of tree and cost, and the case with arbitrary trees is hard as well. For chain queries without Cartesian products, there is a polynomial algorithm. Some cases in between still have no answer, such as tree-shaped queries with plans of any shape [@moerkotte2026, p. 45-46]. That is why systems limit the search. PostgreSQL uses, by default, a genetic algorithm from 12 `FROM` items upwards [@pggeqo].

Two master's dissertations at the Federal University of Paraná, in Brazil, studied this trade-off inside PostgreSQL. Lange compared the genetic algorithm with the two-phase method on synthetic queries over 10 to 100 relations. On chain, circle and grid queries with 20 or more relations, the two-phase method found better plans. On stars, it lost quality relative to the genetic method as the number of relations grew [@lange2010, p. 82 and 85-86]. Bini adapted Kruskal's algorithm, from spanning trees, and stressed **predictability**: the genetic method draws at random, and the same query can receive very different plans [@bini2009, p. viii and 61]. Neither method always wins, and the shape of the query decides.

## A guaranteed ceiling comes from the sorted frequencies
The classic estimate can miss in either direction. To make sure it never comes out too low, store more than the size and the number of distinct values. Store the **degree sequence**: the key frequencies from largest to smallest, without saying which key they belong to. It is the statistic SafeBound uses [@deeds2022, p. 2-3].

::: teorema Ceiling from the degree sequence
Let $f_1 \ge f_2 \ge \cdots$ and $g_1 \ge g_2 \ge \cdots$ be the degree sequences of the key in $R$ and in $S$, padded with zeros. Then
$$ |R \bowtie S| \le \sum_i f_i\, g_i \le \sqrt{\sum_i f_i^2} \cdot \sqrt{\sum_i g_i^2} $$
:::
::: demonstracao
The actual size is $\sum_k r_k s_k$, where the $r_k$ are the $f_i$ in some order and the $s_k$ are the $g_i$ in another. Suppose two keys for which $r$ is larger on the first and $s$ is larger on the second. Swapping the two values of $s$ between them changes the sum by $(r_1 - r_2)(s_2 - s_1) \ge 0$, so it doesn't decrease it. Repeat until the two lists are sorted together. The final sum is $\sum f_i g_i$. The second inequality is Cauchy-Schwarz.
:::

The first ceiling is the best possible with that information: the two tables really may share their most frequent keys. The second trades precision for economy, because it reduces each column to a single number. LpBound follows this route with several norms at once, and the AGM bound reappears there as the case in which only the table sizes are known [@zhang2025, p. 6-7 and 10].

::: experimento Three tables the classic statistics can't tell apart
All three have 1,000 rows and 10 keys. In `same`, the concentrated key is the same as in `r`. In `opposite`, it is another one. In `uniform`, there is no concentration.
```sql rodar
CREATE TABLE r AS
SELECT CASE WHEN i < 991 THEN 0 ELSE i - 990 END AS k
FROM range(1000) AS t(i);
CREATE TABLE sides AS
SELECT 'same' AS kind, k FROM r
UNION ALL SELECT 'opposite', 9 - k FROM r
UNION ALL SELECT 'uniform', i % 10 FROM range(1000) AS t(i);

WITH f AS (SELECT count(*) AS n,
                  row_number() OVER (ORDER BY count(*) DESC) AS i
           FROM r GROUP BY k),
     g AS (SELECT kind, count(*) AS n,
                  row_number() OVER (PARTITION BY kind
                                     ORDER BY count(*) DESC) AS i
           FROM sides GROUP BY kind, k),
     actual AS (SELECT kind, count(*) AS size
                FROM r JOIN sides USING (k) GROUP BY kind)
SELECT kind, 1000 * 1000 // 10 AS estimated,
       any_value(size) AS actual_size,
       sum(f.n * g.n)::BIGINT AS ceiling
FROM f JOIN g USING (i) JOIN actual USING (kind)
GROUP BY kind ORDER BY kind;
```
:::

The estimate is 100,000 in all three cases. The ceiling is exact for `same` and `uniform`, and never falls below the actual size. For `opposite`, it says 982,090 for a join of 1,990 rows. That is the price of a ceiling: it doesn't know *which* keys are frequent, only *how* frequent. It prevents the disastrous plan and, now and then, alarms the planner for no reason. The debate in the last part comes back to this choice.

## In cycles, joining two at a time is a mistake in principle
So far, a bad plan was bad luck or a wrong estimate. There is a case in which **every** two-at-a-time plan is bad. It is Codd's cyclic join: three tables, $R(a,b)$, $S(b,c)$ and $T(a,c)$. If all three are the list of connections in a network, the result is the triangles.

The ceiling on the size of that result was established by Atserias, Grohe and Marx. The version for the triangle has a short proof.

::: teorema The triangle bound
If $R$, $S$ and $T$ have no repeated rows, then $|R(a,b) \bowtie S(b,c) \bowtie T(a,c)| \le \sqrt{|R| \cdot |S| \cdot |T|}$.
:::
::: demonstracao
Write $R(a,b) = 1$ if the row exists and 0 if it doesn't, and likewise for the others. The size of the result is
$$ Q = \sum_{(b,c) \in S} w(b,c), \qquad w(b,c) = \sum_a R(a,b)\, T(a,c) $$
The Cauchy-Schwarz inequality says that the square of a sum of products is at most the product of the sums of the squares. Applied to the sum over the $|S|$ rows of $S$, with factors 1 and $w$:
$$ Q^2 \le |S| \cdot \sum_{b,c} w(b,c)^2 $$
Applied again, inside $w$, and using $0^2 = 0$ and $1^2 = 1$:
$$ w(b,c)^2 \le \Big( \sum_a R(a,b) \Big) \Big( \sum_a T(a,c) \Big) $$
The first factor depends only on $b$, and the second only on $c$. Summing over all $b$ and $c$, the product of the sums is $|R| \cdot |T|$. So $Q^2 \le |S| \cdot |R| \cdot |T|$.
:::

The bound is reached: if $a$, $b$ and $c$ have $m$ values each and all three tables hold every combination, each table has $m^2$ rows and the result has $m^3 = \sqrt{m^2 \cdot m^2 \cdot m^2}$.

With $N$ rows in each table, the result has at most $N^{3/2}$ rows. But the first join of an ordinary plan can have of the order of $N^2$. Ngo, Ré and Rudra give the family of examples we will use, a **star** network in which a single vertex is linked to all the others. On it, any two-at-a-time plan produces a quadratic intermediate result for a linear answer [@ngo2013, section 2.1].

::: experimento The intermediate result nobody asked for
Each size $m$ creates a network with $2m + 1$ connections, without repeats. `middle` is what the first join produces, and `ceiling` is $N^{3/2}$.
```sql rodar
CREATE TABLE network AS
WITH sizes AS (SELECT unnest([100, 200, 400, 800]) AS m)
SELECT m, 0 AS src, i AS dst FROM sizes, range(0, m + 1) AS t(i)
UNION
SELECT m, i, 0 FROM sizes, range(0, m + 1) AS t(i);

WITH connections AS (SELECT m, count(*) AS n
  FROM network GROUP BY m),
     paths AS (SELECT r.m, count(*) AS middle
               FROM network r
               JOIN network s ON s.m = r.m AND s.src = r.dst
               GROUP BY r.m),
     closed AS (SELECT r.m, count(*) AS triangles
                FROM network r
                JOIN network s ON s.m = r.m AND s.src = r.dst
                JOIN network t ON t.m = r.m AND t.src = r.src
                AND t.dst = s.dst GROUP BY r.m)
SELECT m, n, middle, triangles, floor(n ^ 1.5)::BIGINT AS ceiling
FROM connections JOIN paths USING (m) JOIN closed USING (m)
ORDER BY m;
```
:::

When the network doubles, `triangles` doubles and `middle` quadruples. With 1,601 connections, the first join produces 642,401 rows to deliver 2,401.

```svg alt="On the left, a star network with a vertex 0 linked to all the others. On the right, three bars: each table with 1,601 rows, the first join with 642,401 and the answer with 2,401" legenda="The first join lists every path of two connections, and any pair of ends makes one through the centre. The wide middle gives the diamond problem its name. Bars not to scale."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M104 128L182 128" stroke="#33445a" stroke-width="2"/><circle cx="182" cy="128" r="8" fill="#6aaeff"/><path d="M104 128L172 167" stroke="#facc15" stroke-width="4"/><circle cx="172" cy="167" r="8" fill="#facc15"/><path d="M104 128L143 196" stroke="#33445a" stroke-width="2"/><circle cx="143" cy="196" r="8" fill="#6aaeff"/><path d="M104 128L104 206" stroke="#33445a" stroke-width="2"/><circle cx="104" cy="206" r="8" fill="#6aaeff"/><path d="M104 128L65 196" stroke="#33445a" stroke-width="2"/><circle cx="65" cy="196" r="8" fill="#6aaeff"/><path d="M104 128L36 167" stroke="#33445a" stroke-width="2"/><circle cx="36" cy="167" r="8" fill="#6aaeff"/><path d="M104 128L26 128" stroke="#33445a" stroke-width="2"/><circle cx="26" cy="128" r="8" fill="#6aaeff"/><path d="M104 128L36 89" stroke="#facc15" stroke-width="4"/><circle cx="36" cy="89" r="8" fill="#facc15"/><path d="M104 128L65 60" stroke="#33445a" stroke-width="2"/><circle cx="65" cy="60" r="8" fill="#6aaeff"/><path d="M104 128L104 50" stroke="#33445a" stroke-width="2"/><circle cx="104" cy="50" r="8" fill="#6aaeff"/><path d="M104 128L143 60" stroke="#33445a" stroke-width="2"/><circle cx="143" cy="60" r="8" fill="#6aaeff"/><path d="M104 128L172 89" stroke="#33445a" stroke-width="2"/><circle cx="172" cy="89" r="8" fill="#6aaeff"/><circle cx="104" cy="128" r="17" fill="#fb8b8b"/><text x="104" y="134" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">0</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M36 89L104 128L172 167"/></circle><text x="104" y="244" fill="#facc15" font-size="15" text-anchor="middle">every path goes through 0</text><rect x="280.0" y="56" width="40" height="12" rx="4" fill="#6aaeff"/><text x="300" y="48" fill="#a9b7c6" font-size="15" text-anchor="middle">each table</text><text x="300" y="87" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">1,601</text><rect x="212.0" y="118" width="176" height="12" rx="4" fill="#fb8b8b"/><text x="300" y="110" fill="#a9b7c6" font-size="15" text-anchor="middle">first join</text><text x="300" y="149" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">642,401</text><rect x="278.0" y="180" width="44" height="12" rx="4" fill="#34d399"/><text x="300" y="172" fill="#a9b7c6" font-size="15" text-anchor="middle">answer</text><text x="300" y="211" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2,401</text></svg>
```

The triangle bound is one case of a general theorem. Think of the query as a set of attributes, with each table covering some of them. A **fractional cover** gives each table $i$ a weight $x_i \ge 0$, so that every attribute receives a total weight of at least 1.

::: teorema The AGM bound
For every fractional cover $x$ of the query, $|Q| \le \prod_i |R_i|^{x_i}$. With the best cover, the bound can't be lowered by more than a factor that depends only on the query.
:::
::: demonstracao Idea of the upper half
Draw a row of the result at random, all equally likely. The **entropy** of that draw, a measure of its uncertainty in bits, is $\log_2 |Q|$. Look only at the columns of table $i$: what you see is a row of $R_i$, so the entropy of that part is at most $\log_2 |R_i|$. Shearer's lemma says that, when the weights cover every attribute, the entropy of the whole is at most the weighted sum of the entropies of the parts. So $\log_2 |Q| \le \sum_i x_i \log_2 |R_i|$, and raising 2 to both sides gives the bound.
:::

The statement, the full proof and the construction showing that the bound is tight are in Atserias, Grohe and Marx [@atserias2013, p. 2-8 of the open version]. For the triangle, the weights $1/2, 1/2, 1/2$ give each attribute two halves, one from each table that contains it, and return the root of the product. For an ordinary join $R(a,b) \bowtie S(b,c)$, only the weights $1, 1$ cover $a$ and $c$, and the bound is $|R| \cdot |S|$: for two tables, the worst case really is the product.

## Joining by attribute, rather than by table, reaches the bound
Is there an algorithm whose time is proportional to the bound? Ngo, Porat, Ré and Rudra gave the first one for all natural joins, in 2012 [@ngo2012, p. 1]. Soon after, Veldhuizen showed that the algorithm already used in a commercial system, *leapfrog triejoin*, had the same guarantee, up to a logarithmic factor [@veldhuizen2012, p. 1].

The shared idea is to change the unit of work. Instead of completing one table at a time, fix one **attribute** at a time: choose a value of $a$, then a compatible one of $b$, then the values of $c$ that are in both remaining lists at once. For that last stage, walk along the **shorter** list and look things up in the longer one.

::: teorema Time of the attribute-by-attribute join on the triangle
With indexes ready, fixing $a$, then $b$, and walking the shorter of the two lists of $c$ costs, not counting the fixing of the pairs $(a,b)$, at most $\sqrt{|R| \cdot |S| \cdot |T|}$ steps.
:::
::: demonstracao
For each $(a,b)$ in $R$, the cost is the minimum of $s_b$, the number of rows of $S$ with that $b$, and $t_a$, the number of rows of $T$ with that $a$. The minimum of two numbers is no greater than the root of their product, so the total cost is at most $\sum_{(a,b) \in R} \sqrt{s_b\, t_a}$. By Cauchy-Schwarz, with a factor 1 for each row of $R$, that is at most $\sqrt{|R|} \cdot \sqrt{\sum_{(a,b) \in R} s_b\, t_a}$. The inner sum only grows if we include every pair $(a,b)$, and then it equals $\big(\sum_b s_b\big)\big(\sum_a t_a\big) = |S| \cdot |T|$.
:::

The program counts steps on the same star network.

```python rodar
def compare(m):
    network = {(0, i) for i in range(m + 1)}
    network |= {(i, 0) for i in range(m + 1)}
    neighbours = {}
    for src, dst in network:
        neighbours.setdefault(src, set()).add(dst)
    two_at_a_time = sum(len(neighbours[b]) for a, b in network)
    by_attribute = triangles = 0
    for a, b in network:
        lists = neighbours[b], neighbours[a]
        shorter, longer = sorted(lists, key=len)
        by_attribute += 1 + len(shorter)
        triangles += len(shorter & longer)
    return len(network), two_at_a_time, by_attribute, triangles


print("connections  two at a time  by attribute  triangles")
for m in (100, 200, 400, 800):
    print("{:11} {:14} {:13} {:10}".format(*compare(m)))
```

From 642,401 down to 4,002 steps on the largest network. The gain didn't come from guessing better: the algorithm used no statistics at all. It chooses the shorter side for each value, and so treats the concentrated vertex one way and the others another. Ngo, Ré and Rudra read the result like this: the cause of the problem is the old **skew** of the keys, and these algorithms are an optimal way of getting around it [@ngo2013, p. 2].

That doesn't make them the default choice. Freitag and others put an algorithm of this kind into the Umbra system. Replacing every join with it made the ordinary TPC-H and JOB queries slower than two-at-a-time joins, because the structures for all the tables have to be built. Their version decides case by case, and only uses the multi-way join when the intermediate result would grow. Even when looking for triangles in small networks, Umbra's own ordinary plan drew level with it. The difference showed on the four-vertex pattern and on the large networks [@freitag2020, p. 1899-1900]. Later proposals try to erase the border. Free Join treats the two styles as extremes of a single family of plans [@wang2023, p. 1]. Another line splits each join into "find the matches" and "expand the matches", and puts off the expansion [@birler2024, p. 3215]. Kaboli, in a master's thesis at the University of Edinburgh, extends the unification to both hash-based and sort-based implementations [@kaboli2024].

## Without cycles, you can clean the tables first
When the query has no cycles, an even better guarantee holds, known since 1981. **Yannakakis's algorithm** uses semijoins to remove from each table the rows that take part in no result, and only then joins [@yannakakis1981; @koutris2026, p. 1].

::: experimento Clean before you join
Three tables in a chain. The last has only 5 rows, and almost nothing in the first two survives it.
```sql rodar
CREATE TABLE r AS SELECT i AS a, i % 10 AS b
  FROM range(1000) AS t(i);
CREATE TABLE s AS SELECT i % 10 AS b, i AS c
  FROM range(1000) AS t(i);
CREATE TABLE t AS SELECT i * 100 AS c, i AS d
  FROM range(5) AS t(i);

SELECT (SELECT count(*)
  FROM r JOIN s USING (b)) AS middle_uncleaned,
       (SELECT count(*)
         FROM r JOIN s USING (b) JOIN t USING (c)) AS result;

CREATE TABLE s_clean AS SELECT * FROM s SEMI JOIN t USING (c);
CREATE TABLE r_clean AS SELECT *
  FROM r SEMI JOIN s_clean USING (b);

SELECT (SELECT count(*) FROM s_clean) AS s_clean,
       (SELECT count(*) FROM r_clean) AS r_clean,
       (SELECT count(*)
         FROM r_clean JOIN s_clean USING (b)) AS middle_clean,
       (SELECT count(*)
         FROM r_clean JOIN s_clean USING (b)
           JOIN t USING (c)) AS result;
```
:::

The intermediate result fell from 100,000 rows to 500, the size of the answer. A return pass, from $R$ to $T$, would complete the cleaning in the general case. Here it would change nothing.

::: teorema After a full clean, no step exceeds the answer
If the tables have no repeated rows, the query is acyclic and returns all the columns, and every row of every table takes part in some result, then every partial join of neighbouring tables in the tree has at most as many rows as the answer.
:::
::: demonstracao
Take a row of the partial join of a connected set of tables in the tree. Choose a neighbouring table still outside the set. Since the query is acyclic, the columns it shares with the set are all in the table it is attached to. The row of that table inside the partial join takes part in some result, so it has a match in the neighbour. The partial join extends. Repeating this, it reaches a complete result. Two different partial rows differ in some column, and the extensions keep that column, so they produce different answers. There is, therefore, at least one answer for each partial row.
:::

The total cost becomes proportional to the input plus the output, for **any** instance, and without relying on estimates. That is a stronger promise than the worst-case one. Even so, no mainstream system implements the original algorithm: the three passes are expensive, and an experiment cited by the authors of a 2026 review measured 2.4 times the running time, on average, of ordinary joins [@koutris2026, p. 1].

The practical version replaces the exact semijoin with a **Bloom filter**, a small summary that answers "may be there" or "definitely not there". Zhao and others put this idea into DuckDB and drew 200 random join orders per query. Without it, the worst order for a JOB query, among linear plans, cost up to 371 times the best. With it, up to 1.6 times; with plans of any shape, up to 7.7 [@zhao2025, p. 2 and 7]. The guarantee holds for acyclic queries, which were 94% of those evaluated. The paper's title speaks of debunking the myth of join ordering. The result supports a more modest sentence: for acyclic queries, in this system and in these tests, the order came to matter little.

### What a "maybe" costs
A Bloom filter is a row of $m$ bits, all zero at the start. To store a key, $h$ hash functions choose $h$ positions, which are set to 1. To test a key, look at its positions: if any of them is 0, the key wasn't stored. If they are all 1, perhaps it was, or perhaps other keys switched those bits on.

With $n$ keys stored, each bit escapes all $hn$ draws with probability $(1 - 1/m)^{hn} \approx e^{-hn/m}$. Treating the bits as independent, the chance of a false "maybe" is

$$ \Pr[\text{false maybe}] \approx \left( 1 - e^{-hn/m} \right)^h $$

```python rodar
from hashlib import sha256
from math import exp


def positions(key, bits, functions):
    for f in range(functions):
        digest = sha256(f"{f}:{key}".encode()).digest()
        yield int.from_bytes(digest[:8], "big") % bits


def measure(per_key, functions, stored=2000, outside=20000):
    bits = per_key * stored
    bloom = bytearray(bits)
    for key in range(stored):
        for p in positions(key, bits, functions):
            bloom[p] = 1
    mistakes = 0
    for key in range(stored, stored + outside):
        places = positions(key, bits, functions)
        mistakes += all(bloom[p] for p in places)
    return mistakes / outside


print("bits per key  measured  predicted")
for per_key, functions in ((4, 3), (8, 6), (10, 7), (16, 11)):
    predicted = (1 - exp(-functions / per_key)) ** functions
    measured = measure(per_key, functions)
    print(f"{per_key:12} {measured:9.2%} {predicted:10.2%}")
```

Ten bits per key let through about 1% of the useless rows. An 8-byte key takes 64 bits, so the filter costs less than a sixth of the list of keys. And the error has only one side: it may keep a row too many, which the join drops later, but it never throws away a row that was needed. That asymmetry is what lets you use an imprecise test inside an exact calculation. It is lost if the filter has to carry values for a sum, a limit the 2026 review also points out [@koutris2026, p. 2].

## With many machines, the cost is what travels
In a cluster, the expensive part is no longer the comparison but the network. There are two ways to join two tables: copy the small one to everyone, or split both by the key. The lessons "Shuffle: the cost of regrouping" and "Join strategies" show how Spark does it and how it chooses. What matters here is what is **possible**.

The model of Beame, Koutris and Suciu has $p$ servers and counts two things: the number of rounds of exchange and the **load**, the largest amount of data any server receives in a round [@koutris2015; @beame2013, p. 3]. For the triangle, the usual plan takes two rounds and sends the giant intermediate result across the network. The HyperCube algorithm does it in one.

Arrange the $p$ servers in a cube with side $p^{1/3}$. Each server has an address with three coordinates, one for $a$, one for $b$, one for $c$. A row $(a, b)$ of $R$ knows two coordinates, $h_1(a)$ and $h_2(b)$, and doesn't know the third. So it is copied to the $p^{1/3}$ servers in that line. The triangle $(a, b, c)$ comes together at server $(h_1(a), h_2(b), h_3(c))$, which received all three rows.

```svg alt="Cube of 4 by 4 by 4 servers. A line of four, sharing the coordinates of a and b, is highlighted" legenda="Each small square is a server. Row (a, b) knows two coordinates and is copied along the third. The right server for each triangle receives its three rows."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="138" y="44" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="172" y="44" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="206" y="44" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="240" y="44" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="138" y="78" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="172" y="78" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="206" y="78" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="240" y="78" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="138" y="112" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="172" y="112" width="30" height="30" rx="4" fill="#facc15" stroke="#facc15" stroke-opacity="1" fill-opacity="1"/><rect x="206" y="112" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="240" y="112" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="138" y="146" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="172" y="146" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="206" y="146" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="240" y="146" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="112" y="64" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="146" y="64" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="180" y="64" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="214" y="64" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="112" y="98" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="146" y="98" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="180" y="98" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="214" y="98" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="112" y="132" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="146" y="132" width="30" height="30" rx="4" fill="#facc15" stroke="#facc15" stroke-opacity="1" fill-opacity="1"/><rect x="180" y="132" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="214" y="132" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="112" y="166" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="146" y="166" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="180" y="166" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="214" y="166" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="86" y="84" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="120" y="84" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="154" y="84" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="188" y="84" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="86" y="118" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="120" y="118" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="154" y="118" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="188" y="118" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="86" y="152" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="120" y="152" width="30" height="30" rx="4" fill="#facc15" stroke="#facc15" stroke-opacity="1" fill-opacity="1"/><rect x="154" y="152" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="188" y="152" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="86" y="186" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="120" y="186" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="154" y="186" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="188" y="186" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="60" y="104" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="94" y="104" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="128" y="104" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="162" y="104" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="60" y="138" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="94" y="138" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="128" y="138" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="162" y="138" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="60" y="172" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="94" y="172" width="30" height="30" rx="4" fill="#facc15" stroke="#facc15" stroke-opacity="1" fill-opacity="1"/><rect x="128" y="172" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="162" y="172" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="60" y="206" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="94" y="206" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="128" y="206" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="162" y="206" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="172" y="112" width="30" height="30" rx="4" fill="#facc15" stroke="#0f1419" stroke-width="2"/><rect x="146" y="132" width="30" height="30" rx="4" fill="#facc15" stroke="#0f1419" stroke-width="2"/><rect x="120" y="152" width="30" height="30" rx="4" fill="#facc15" stroke="#0f1419" stroke-width="2"/><rect x="94" y="172" width="30" height="30" rx="4" fill="#facc15" stroke="#0f1419" stroke-width="2"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.4s" repeatCount="indefinite" path="M109 187L187 127"/></circle><text x="126" y="264" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">h2(b)</text><text x="54" y="178" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">h1(a)</text><text x="242" y="226" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">h3(c)</text><path d="M198 234L276 174" stroke="#6aaeff" stroke-width="2"/><text x="392" y="122" fill="#facc15" font-size="15" text-anchor="end" font-weight="700">row (a, b)</text><text x="392" y="142" fill="#facc15" font-size="15" text-anchor="end">goes to 4 of</text><text x="392" y="162" fill="#facc15" font-size="15" text-anchor="end">64 servers</text></svg>
```

The load works out like this: there are $3N$ rows, each with $p^{1/3}$ copies, shared among $p$ servers.

$$ \frac{3N \cdot p^{1/3}}{p} = \frac{3N}{p^{2/3}} $$

::: experimento The load with and without a concentrated key
There are 64 servers in a cube of side 4. In the first network, no key repeats. In the second, every row of $R$ has the same $b$. The program simulates only the addressing, with no network or disk.
```python rodar
import random
from collections import Counter

N, SIDE = 6000, 4
SERVERS = SIDE**3
draw = random.Random(7)


def shuffled():
    return draw.sample(range(N), N)


def pairs():
    return list(zip(shuffled(), shuffled()))


def load_by_splitting(r, s):
    h = shuffled()
    received = Counter(h[b] % SERVERS for a, b in r)
    received.update(h[b] % SERVERS for b, c in s)
    return max(received.values())


def load_on_the_cube(r, s, t):
    h1, h2, h3 = shuffled(), shuffled(), shuffled()
    got = Counter()
    for x in range(SIDE):
        got.update((h1[a] % SIDE, h2[b] % SIDE, x) for a, b in r)
        got.update((x, h2[b] % SIDE, h3[c] % SIDE) for b, c in s)
        got.update((h1[a] % SIDE, x, h3[c] % SIDE) for a, c in t)
    return max(got.values())


def measure(name, r, s, t):
    print(name)
    print(f"  split R and S by b:   {load_by_splitting(r, s):>5}")
    print(f"  cube with R, S and T: {load_on_the_cube(r, s, t):>5}")


print("predicted load on the cube:", 3 * N // SIDE**2)
measure("no repeats", pairs(), pairs(), pairs())
concentrated = list(zip(range(N), [0] * N))
measure("one concentrated b", concentrated, pairs(), pairs())
```
:::

Without repeats, the cube receives close to the predicted 1,125. Splitting by $b$ looks better, but it does only the first of two joins. With the concentrated key, splitting by $b$ sends the whole of $R$ to one server, while the cube's load only doubles: rows with the same $b$ are still spread out by the values of $a$ and by the copies. Koutris's thesis shows that HyperCube resists concentration better than the usual parallel plans [@koutris2015, abstract].

### Treat the heavy keys separately
For a join of two tables, the usual way out of concentration is an old one: find the heavy keys and treat them differently [@koutris2015, p. 55]. A row of the large table with a heavy key can stay on any server, as long as the corresponding row of the small table goes to all of them.

When is a key heavy? The ideal load for each server is $|R|/p$. A key with more rows than that overloads a server on its own, however good the hash. That is the natural threshold, and it has a welcome consequence: there can't be more than $p$ keys above it, because each uses up more than $|R|/p$ of the $|R|$ rows. The list of exceptions is always short.

```python rodar
import random
from collections import Counter

SERVERS = 64
draw = random.Random(7)
sales = [0] * 30_000
sales += draw.choices(range(1, 1000), k=30_000)
customers = list(range(1000))
target = draw.sample(range(1000), 1000)


def load(threshold):
    heavy = {k for k, n in Counter(sales).items() if n > threshold}
    received = Counter()
    for i, k in enumerate(sales):
        received[(i if k in heavy else target[k]) % SERVERS] += 1
    for k in customers:
        copies = range(SERVERS) if k in heavy else [target[k]]
        received.update(c % SERVERS for c in copies)
    return max(received.values()), len(heavy), sum(received.values())


ideal = len(sales) // SERVERS
print("ideal load:", ideal)
options = {"hash only": len(sales), "threshold": ideal}
for name, threshold in options.items():
    largest, heavy, total = load(threshold)
    print(f"{name:10} largest {largest:>6}  heavy {heavy}  total {total}")
```

One key holds half the sales. With hashing alone, one server receives over 30 times the ideal load, and the other 63 wait for it. With the threshold, the largest load stays close to the ideal, at the price of 63 extra copied rows. In this example, with numbers invented for the lesson, the gain is almost free. It stops being so when the key is heavy **on both sides**: then the result itself is an enormous rectangle, and all you can do is share it out among servers.

### There is a floor for a single round
Beame, Koutris and Suciu also prove a floor. In one round, the load of a connected query can't fall below about $N / p^{1/\tau^*}$, where $\tau^*$ is the query's **fractional vertex cover**: weights on the attributes instead of weights on the tables. For the triangle, $\tau^* = 3/2$, and the cube reaches the floor on data without concentration [@beame2013, p. 3-4]. Doubling the number of machines, then, divides the load by $2^{2/3}$, about 1.6, and not by 2. No tool escapes this in a single round.

At the other end is the common case of the data warehouse: one enormous fact table with several dimensions. Brito, in a doctoral thesis at the University of São Paulo, showed that on Hadoop the bottleneck of these star joins was spilling to disk and the network. By combining Spark with Bloom filters or with broadcasting, the thesis cut the time by at least 38%, on a cluster of 21 nodes [@brito2017]. It is the same idea of cleaning before you join, applied to the network.

# quebre
## Six defects that produce no message
The filter in the wrong place belongs to a family. All the cases below run without an error.

| Defect | What you see | Test that catches it |
|---|---|---|
| Filter on the right-hand table in `WHERE` | too few rows | compare `count(*)` with the count of the left-hand table |
| Repeated key where it should be unique | too many rows, sums too high | count the keys with more than one row |
| Part of the key forgotten | too many rows, in regular groups | compare with the declared key of the tables |
| Null in `NOT IN` | empty result | swap for `NOT EXISTS` and compare |
| Keys written in different ways | too few rows | antijoin in both directions |
| Join on the wrong column of the same name | a plausible number | write the condition out in full with `ON` |

The fifth is the usual one when systems are integrated: `007` on one side and `7` on the other, a trailing space, an accent typed in two ways. Counting tests don't point to the cause, but the antijoin shows the leftover rows, and ten of them usually reveal the pattern. The sixth comes from `NATURAL JOIN`, which joins on **all** columns of the same name. If someone adds the column `updated_on` to both tables, the join changes its meaning without anyone editing the query.

```sql rodar
CREATE TABLE shops AS SELECT *
  FROM (VALUES (1, 'Centre', '2026-01-05'),
    (2, 'North', '2026-01-05')) AS t(shop_id, name, updated_on);
CREATE TABLE sales AS SELECT *
  FROM (VALUES (1, 30, '2026-01-05'), (1, 45, '2026-01-06'),
    (2, 20, '2026-01-06')) AS t(shop_id, amount, updated_on);

SELECT count(*) AS row_count, sum(amount) AS total
  FROM sales NATURAL JOIN shops;
SELECT count(*) AS row_count, sum(amount) AS total
  FROM sales JOIN shops USING (shop_id);
```

The total fell from 95 to 30, and 30 is a number nobody would find odd.

## The total that fell and pleased everybody
The fifth defect in the table, seen up close, has an expensive version: the row that does not find its **price**. The outing is now monthly. One table holds how many people went to each activity, and another the price per person. In April abseiling made its debut, and nobody entered it in the price table. The amounts are invented.

```sql rodar
CREATE TABLE outings AS SELECT *
  FROM (VALUES ('March', 'trail', 30), ('March', 'canoe', 30),
    ('April', 'trail', 32), ('April', 'canoe', 24),
    ('April', 'abseil', 14)) AS t(month, activity, people);
CREATE TABLE prices AS SELECT *
  FROM (VALUES ('trail', 60), ('canoe', 90)) AS t(activity, price);

SELECT month, sum(people * price) AS total
FROM outings JOIN prices USING (activity)
GROUP BY month ORDER BY month DESC;

SELECT month, count(*) AS items, count(price) AS priced,
       CASE WHEN count(*) = count(price)
            THEN sum(people * price) END AS total
FROM outings LEFT JOIN prices USING (activity)
GROUP BY month ORDER BY month DESC;
```

The first query says that spending fell from 4,500 to 4,080, about 9%. Abseiling dropped out because an inner join discards whatever has no match. The second keeps every item, counts how many have a price and publishes the total only when coverage is complete. For April, it shows 3 items, 2 with a price and no total.

Now the scene. Davi coordinates the outings and received the first number on Friday. On Saturday, he told the association that he had saved money. Célia looks after the cost report: she chooses neither the activities nor the prices, and she answers for the number. On Monday, she found the gap. The price of abseiling was 110, which makes 1,540 more. April had cost 5,620: a **rise** of almost 25%.

Notice that nobody questioned the fall. If the total had gone up by 9%, somebody would have opened the spreadsheet the same day. Peter Ditto and David Lopez studied this in three experiments: information that agrees with the conclusion people want is examined less critically, and those who received a bad medical test result took longer to accept it and were more likely to want it repeated than those who received a good one [@ditto1992]. We read the abstract. These were tests and people in a laboratory, and the step to a cost report is ours. The rule that follows costs a minute: **check good news as strictly as you would check bad news.**

Célia had an uncomfortable choice. She could correct the number in silence in May's report, and let Davi find out in public. She could write to everybody and correct him in front of the association. She rang him first. She told him what had happened, with the amount, and said that the corrected report would go out at 5 p.m. Davi was angry, and with some reason: the wrong number had come from her desk. She said so before he did. The correction went out at 5 p.m., signed by both.

The cost of telling him first is time. For four hours, the association went on holding the wrong information. If somebody had been about to decide something with it that afternoon, the right order would have been different: tell everyone at once, and Davi in the same minute.

One question was left that the query does not answer: **whose is the price table?** Bruno does the hiring and said that he only negotiates. Davi said that he only chooses. Célia, who only uses it, was becoming the owner for want of anyone else. It is common: people who refuse a piece of data are often refusing the blame that comes with it. What unblocked it was replacing "owner of the table" with a task of known size: whoever closes the hiring records the price on the same day, two minutes, about three times a month. Bruno accepted that. What he had refused was something without an end.

They also agreed what the screen does when a price is missing. It does not show a smaller total. It shows **the last closed month**, with the month's name and the notice "April open: 1 price missing out of 3 items". The report is sometimes late, and that is the part Davi does not like. In the author's practice, which is experience and not research, a delay with a written reason wears down trust less than a number that changes after it has been celebrated. When to block and when to go on with a warning is in [aula:gate].

::: exercicio Célia's call
Write the first three sentences Célia says to Davi. He has already told the association about the saving.
:::

::: solucao
"Davi, the April number I sent you on Friday was wrong, and the error was in the report. The price of abseiling was missing: spending was 5,620, not 4,080, so it went up instead of down. I want to tell you before I correct it for the others, at 5 p.m., and agree with you how the association finds out."

**Criteria.** Does the fact come in the first sentence? Does the right amount appear? Does she own her part without blaming Bruno, who is not in the conversation? Is there a set time, which does not depend on Davi agreeing? Anyone who began with "you know that number?" made the other person guess. Anyone who asked "is it all right if I correct it?" put to a vote something that is not voted on.
:::

One step up, a principal does not go looking for the next gap by hand: the count of items without a price becomes a test in every report that multiplies. A director asks the question nobody asked on Saturday, preferably out loud and about good news: "and what was left out of this calculation?".

## The worst plan comes from trusting a low estimate too much
When the estimate says "one row", nested loops look like the cheapest choice. If a hundred thousand turn up, the database goes through the other table a hundred thousand times. Leis and others isolated this case in PostgreSQL 9.4. The queries that didn't finish in reasonable time almost all had a nested-loop join, without an index, chosen because of an estimate that was far too low. Forbidding that option got rid of the runaway cases and left no query slower. With one more change, a hash table that grows during execution, fewer than 4% of the queries took more than twice the time obtained with the true numbers [@leis2015, p. 209].

The lesson is one of engineering, not statistics: a small gain doesn't pay for the risk of an enormous loss. It has a limit too. This was with indexes on primary keys only. With indexes on foreign keys as well, 40% of the queries went past twice the time [@leis2015, p. 210]. More indexes improve performance overall, according to the authors, and make the planner's task harder. If you create an index and see **another** query get worse, you aren't imagining things.

There is a guarantee for anyone who can cap the error. Call the factor between the estimate and the actual value the **q-error**, always greater than or equal to 1. Moerkotte, Neumann and Steidl proved that, if all the intermediate estimates have a q-error of at most $q$, the chosen plan costs at most $q^4$ times the best one, under the paper's cost assumptions [@moerkotte2009, p. 982]. With $q = 2$, that is already 16 times. The theorem shows why the error is measured as a ratio, and also why guarantees of this kind offer little comfort.

## What the literature has corrected in itself
A field that measures machine time gets things wrong too. Four cases help you read the next paper with care.

**A result was corrected.** The authors of the 2015 study say, ten years later, that the numbers on the search for join orders in the conference version were wrong because of a data-handling problem, and that the journal version has the right ones [@leis2025, p. 5532]. Many people still cite the first. This lesson uses only its parts on estimation and execution.

**A trend reversed on other data.** On the film data set, systems underestimate. On SQLStorm, with more than 18,000 queries generated by a language model over real data, the same authors observe the opposite: overestimation as the number of joins grows [@leis2025, p. 5533; @schmidt2025, p. 4144]. The new queries have aggregations, outer joins and even incorrect join conditions, which the old set didn't [@schmidt2025, p. 4153]. "Databases underestimate joins" is a sentence about one test, not a law.

**A gain vanished when the evaluation became fair.** Lehmann, Sulimov and Stockinger standardised the way learned query planners are trained and tested. Depending on how the queries are divided between training and test, ordinary PostgreSQL won almost every experiment [@lehmann2024, p. 1565].

**The average hid the loss.** Praciano, in a master's dissertation at the Federal University of Ceará, in Brazil, put a learned model in place of the PostgreSQL estimator. The estimates improved. In the query with the largest gain, the time fell from over 40 thousand to about 5 thousand, in the units of the chart. In the one with the largest loss, it rose from 70 thousand to 160 thousand, and the overall gain was no more than 2.5% [@praciano2020, p. 101]. A report showing only the best query would tell a different story.

::: limite What these studies don't say about your database
Almost all of them use one machine, data that fit in memory and read-only queries, with no writing at the same time. The film data set is 3.6 GB of text. Its own authors write that it isn't representative of real workloads and that it is too small for distributed systems [@leis2025, p. 5533]. Use the studies to learn **what to measure**. The number that decides is the one from your query, on your data.
:::

## When not to join
A join has a cost that isn't always worth paying:
- **If you only want to know whether a match exists**, use `EXISTS`. The semijoin doesn't multiply rows, and it removes the need for a `DISTINCT` added later to repair the multiplication.
- **If both sides have many rows per key**, aggregate first. Joining payments to visits by person creates the rectangle; joining total payments to total visits creates one row per person.
- **If the same join runs thousands of times a day over data that change little**, store the result and accept the job of updating it. You are trading reading for writing, and the stored copy can go stale.

# agora
## Exercises from the basics to qualifying-exam level
Try each one before you open the solution. The first ask for counts, the middle ones for queries and estimates, and the last ones for proofs.

::: exercicio Count without running
Table `students` has 30 rows, with a unique `id`. Table `marks` has 100 rows: 90 point to 25 different students, 6 point to a student who doesn't exist and 4 have a null `student_id`. How many rows come out of `INNER`, `LEFT` (students on the left), `RIGHT`, `FULL`, `SEMI` and `ANTI` (students on the left)?
:::
::: solucao
`INNER`: 90, one per matched mark, because `id` is unique. `ANTI`: 30 - 25 = 5. `SEMI`: 25. `LEFT`: 90 + 5 = 95. `RIGHT`: 100, because each mark comes out exactly once, with or without a student. `FULL`: 90 + 5 + 10 = 105. Check with the identities: 25 + 5 = 30 and 95 + 10 = 105.
:::

::: exercicio The limits on the size
$R$ has 1,000 rows and 50 distinct keys. $S$ has 200 rows and 20 distinct keys. No key is null. What are the smallest and the largest possible sizes of $R \bowtie S$? What is the classic estimate?
:::
::: solucao
The smallest is 0, if no key coincides.

For the largest, concentrate the repeats on a shared key. $R$ needs at least one row for each of the other 49 keys, so the concentrated key has up to 951 rows. In $S$, 19 keys are left over, and the concentrated one has up to 181. If the other 19 keys of $S$ also exist in $R$, each contributes 1. The total is $951 \cdot 181 + 19 = 172{,}150$.

It is the maximum because moving a row from key $i$ to key $j$ in $R$ changes the sum by $s_j - s_i$. So it pays to move everything you can to the key with the largest $s$, and the argument is symmetrical for $S$.

The classic estimate is $1000 \cdot 200 / 50 = 4{,}000$. The true range runs from 0 to 172,150. The four statistics in the question say no more than that.
:::

::: exercicio Repair and prove
This query should list **every** shop with its total sales for March. It loses shops. Repair it in two ways and say why the two are equivalent.
```sql
SELECT p.name, sum(v.amount) AS total
FROM shops AS p LEFT JOIN sales AS v ON v.shop_id = p.id
WHERE v.month = 3
GROUP BY p.name;
```
:::
::: solucao
```sql rodar
CREATE TABLE shops AS SELECT *
  FROM (VALUES (1, 'Centre'), (2, 'North'), (3, 'South'))
    AS t(id, name);
CREATE TABLE sales AS SELECT *
  FROM (VALUES (1, 3, 30), (1, 3, 45), (2, 2, 20))
    AS t(shop_id, month, amount);

SELECT p.name, coalesce(sum(v.amount), 0) AS total
FROM shops AS p
  LEFT JOIN sales AS v ON v.shop_id = p.id AND v.month = 3
GROUP BY p.name ORDER BY p.name;

SELECT p.name, coalesce(sum(v.amount), 0) AS total
FROM shops AS p LEFT JOIN (SELECT *
  FROM sales WHERE month = 3) AS v ON v.shop_id = p.id
GROUP BY p.name ORDER BY p.name;
```
They are equivalent because a pair $(p, v)$ satisfies `v.shop_id = p.id AND v.month = 3` if and only if $v$ is in the filtered table and satisfies the equality. The matches are the same, so the shops without a match are too. This holds for conditions that look only at the table that is **not** kept. A condition on `shops` in the `ON` doesn't remove any shop: it only leaves it without a match.

Grouping by name assumes unique names. If there are two shops called "Centre", group by `p.id, p.name`.
:::

::: exercicio A ceiling from a single statistic
You know $|R|$, $|S|$ and the largest frequency of the key on each side, $r_{\max}$ and $s_{\max}$. Give a ceiling for $|R \bowtie S|$ and prove it. Then compare it with the root-of-squares ceiling from "Line by line", on the visits table joined with itself.
:::
::: solucao
Each row of $R$ meets at most $s_{\max}$ rows, so $|R \bowtie S| \le |R| \cdot s_{\max}$. For the same reason, $|R \bowtie S| \le |S| \cdot r_{\max}$. The smaller of the two holds. When the key is unique in $S$, $s_{\max} = 1$, and the ceiling becomes $|R|$: the rule at the start of the lesson is a case of this one.
```sql rodar
CREATE TABLE visits AS
SELECT k FROM range(1, 101) AS keys(k), range(0, 200 // k)
  AS copies(i);

WITH g AS (SELECT k, count(*) AS n FROM visits GROUP BY k)
SELECT sum(n * n)::BIGINT AS actual_size,
       (sum(n) * max(n))::BIGINT AS ceiling_from_max,
       round(sqrt(sum(n * n)) * sqrt(sum(n * n)))::BIGINT
         AS ceiling_from_squares
FROM g;
```
The ceiling from the squares is exact when the table is joined with itself, because the two sequences are proportional, the condition for equality in Cauchy-Schwarz. The one from the maximum is three times the actual size, but it uses a number any database can get by counting rows per key and taking the largest. In a long join, ceilings are chained by multiplication, and so is their slack: that is why it pays to store more than the maximum.
:::

::: exercicio Find the AGM bound
Work out the best fractional cover and the bound, with $N$ rows in each table, for: (a) the chain $R(a,b) \bowtie S(b,c) \bowtie T(c,d)$; (b) the four-cycle $R(a,b) \bowtie S(b,c) \bowtie T(c,d) \bowtie U(d,a)$; (c) the star $R(a,b) \bowtie S(a,c) \bowtie T(a,d)$.
:::
::: solucao
**(a)** Only $R$ contains $a$ and only $T$ contains $d$, so $x_R = x_T = 1$. With that, $b$ and $c$ are already covered, and $x_S = 0$. The bound is $N^2$.

**(b)** Adding up the four requirements ($x_R + x_U \ge 1$, $x_R + x_S \ge 1$, $x_S + x_T \ge 1$ and $x_T + x_U \ge 1$), each weight appears twice, so the sum of the weights is at least 2. The weights $1/2$ reach 2. The bound is $N^2$. The four-cycle, unlike the triangle, doesn't get below $N^2$.

**(c)** The attributes $b$, $c$ and $d$ each appear in one table, so all three weights are 1, and the bound is $N^3$. It is reached when $a$ has a single value.

To prove that a cover is the best, find weights on the **attributes** that add up to the same total and don't exceed 1 in any table. This is linear programming duality. In (a), put 1 on $a$ and on $d$. In (b), $1/2$ on each of the four. In (c), 1 on $b$, $c$ and $d$.
:::

::: exercicio Qualifying level: when it is correct to aggregate first
Let $R(k, x)$ and $S(k, y)$ have repeats on both sides and no nulls. Prove that, for each $k$,
$$ \sum_{(r, s) \in R \bowtie S,\; r.k = k} r.x = s_k \cdot \sum_{r \in R,\; r.k = k} r.x $$
Use the result to say exactly when the sum of $x$ after the join is right. Then decide whether the same holds for `max(x)` and for `avg(x)`.
:::
::: solucao
Fix $k$. The pairs with that key are all the combinations of the $r_k$ rows of $R$ with the $s_k$ rows of $S$. Each row $r$ appears in exactly $s_k$ pairs. Swapping the order of the sum, each $r.x$ goes in $s_k$ times, which gives the equality.

The total sum after the join is $\sum_k s_k X_k$, with $X_k$ the sum of $x$ for key $k$. It equals $\sum_k X_k$ for **any** values of $x$ if and only if $s_k = 1$ for every key of $R$. If some $s_k \ne 1$, put $x = 1$ in one row with that key and 0 in the others, and the sums differ. So summing afterwards is safe exactly when the key is unique in $S$ and every key of $R$ has a match.

For `max`, repeating values doesn't change the maximum. The only requirement is that no key is lost, that is, $s_k \ge 1$. For `avg` within a key, numerator and denominator are both multiplied by $s_k$, and the mean is preserved if $s_k \ge 1$. The **overall** mean isn't: it now weights each key by $s_k$. A key with a hundred matches dominates the result, and no odd-looking total appears to warn you.
:::

## A research plan that fits in four weeks
The question: *in the queries your team runs, for which kind of query is the database's estimate furthest off?* It is small, uses data you already have and has rarely been answered for your organisation.

1. **Sample.** Draw 50 queries with three joins or more at random from a week of the query log. Draw them, rather than choosing the slow ones: slowness is an effect of the error, and choosing by it biases the answer.
2. **Measurement.** For each operator in the plan, collect estimated and actual rows with `EXPLAIN ANALYZE`, on a copy of the data. Work out the q-error and record the direction: too high or too low.
3. **Classification.** For each join, note whether the key is unique on one side, whether there is a filter on both tables, whether there are nulls in the key and how deep it sits in the plan. Do this before you look at the error.
4. **Reading the results.** Show the median and the 90th and 95th percentiles per group. Means of the q-error are dominated by a single extreme case.
5. **Intervention.** Choose one cause and change one thing: refresh the statistics, create multi-column statistics, declare a key. Measure the same queries again, including those that shouldn't change.

PostgreSQL allows statistics on dependencies between columns of the same table [@pgstats]. They don't cover correlation that crosses the join. If your largest error is there, you have arrived at the open problem in the next part.

There are three threats to validity. One week may not represent the month. Repeated queries count several times, so group the identical ones. And queries cancelled for taking too long, which are the most interesting, never finish and have no actual number: record how many there were, because dropping them silently makes the database look better than it is.

# lembrar
## What is proved, what was measured and what is a choice
| Statement | What kind it is | What would overturn it |
|---|---|---|
| An inner join has $\sum_k r_k s_k$ rows | proof | nothing, for equality |
| A filter that rejects nulls turns a left join into an inner one | proof | nothing, with the definition given |
| Two-at-a-time plans can cost $N^2$ for an answer of size $N$ | proof, with an example | nothing, for cyclic queries |
| Systems underestimate joins | measurement, on one data set | no longer true on SQLStorm |
| The partitioned hash join pays off | measurement, dependent on context | row width, share of rows with a match, the surrounding system |
| Prefer `NOT EXISTS` to `NOT IN` | recommendation | a column declared `NOT NULL`, where the two coincide |

::: debate Estimate better, cap from above or stop depending on it?
Three groups answer the same problem, choosing a plan without knowing the sizes.

**Estimate better, by learning.** Kipf and others trained a network on queries and their true sizes, aiming at correlation that crosses joins, and report much better estimates [@kipf2018, p. 1]. Han and others put the methods inside PostgreSQL. Those that model the data brought a remarkable gain, most of the others hardly improved on the baseline, and the q-error was a poor predictor of query time [@han2021, p. 1-2]. Wang and others conclude that the models are more accurate on data that stand still, but expensive to train, and that they can't keep up with fast updates [@wangx2021, p. 1640].

**Cap from above.** A guaranteed ceiling avoids the disaster of an estimate that is far too low. SafeBound uses the degree sequence of the key, meaning how many times each value repeats, and reports total running time up to 80% lower than PostgreSQL's [@deeds2022, p. 1]. LpBound condenses the degrees into norms and solves a linear programme, along the lines of the AGM bound. Its authors acknowledge that it doesn't yet handle range conditions between tables or nested queries, and that it can overestimate considerably [@zhang2025, p. 1 and 25].

**Depend on it less.** Perron and others propose stopping halfway, counting and planning again, with a 27% gain on the 20 longest queries in the test [@perron2019, p. 1]. The filters of the Yannakakis family make the order almost irrelevant for acyclic queries [@zhao2025].

Leis and others, ten years after the study that reopened the subject, observe that learned methods haven't yet been widely adopted, that heuristic estimates are often closer to the true value than the ceilings, and that run-time techniques still do best when the order is good. They expect a combination [@leis2025, p. 5534-5535]. On the other side, Wu reports, in a 2026 doctoral thesis, lightweight predictors in use in commercial databases, designed together with the system rather than to win on accuracy [@wu2026]. The two statements can both be true: adoption in places is not wide adoption.
:::

This lesson's own reading, which isn't that of any of the studies: the three groups trade one type of error for another. The first reduces the typical error, the second removes one direction of error, and the third lowers the price of being wrong. For a system that serves people, the tail matters more than the average, and that favours the last two.

## Open problems and how to approach them
::: aberto Correlation that crosses the join
**Question.** What small, updatable summary of the data allows you to estimate a join filtered on both sides, with bounded error?
**State.** The 2015 study called the subject a frontier [@leis2015, p. 210]. The 2025 retrospective says a robust solution is still missing [@leis2025, p. 5534].
**Method.** Compare summaries of the same size in bytes, not models of any size you like. Measure planning time, time after an update and the 99th percentile, not only the median q-error.
**Data.** The film data set, STATS and an anonymised real query log.
**Threat.** Fitting to the test: the authors of JOB warn of that risk in their own set [@leis2025, p. 5535].
**What would change the conclusion.** A lower bound: a proof that summaries below a certain size can't do it.
:::

::: aberto Do we still need the planner?
**Question.** If instance-optimal algorithms make the order matter little, what is left for the planner?
**State.** A 2026 review records the debate: one method does well with any plan, and in others a better plan still runs faster. Using all the available indexes also remains open [@koutris2026, p. 4].
**Method.** Fix the system and vary only the order, with and without semijoin reduction, on queries with indexes, aggregation and outer joins.
**Data.** Acyclic and cyclic queries, kept apart, with the share of unmatched rows controlled.
**Threat.** If almost every row has a match, cleaning is wasted effort. The result depends on that share, which must be reported.
**What would change the conclusion.** Real workloads in which the order is still worth more than a factor of two after the reduction.
:::

::: aberto Finding one triangle in almost linear time
**Question.** Is there an algorithm that decides whether there is **any** triangle among $m$ connections in time almost proportional to $m$?
**State.** Deciding is different from listing. With fast matrix multiplication of exponent $\omega$, you can decide in about $m^{2\omega/(\omega+1)}$, which would come down to $m^{4/3}$ if $\omega$ were 2. Almost linear time is believed to be impossible, but that is a hypothesis, and many limits on cyclic queries depend on it [@mengel2025, p. 5].
**Method.** Theory: reductions between problems and new algorithms.
**What would change the conclusion.** An almost linear algorithm would bring down the hypothesis and the limits that rest on it.
:::

::: aberto Which queries have a polynomial-time best order?
**Question.** Finding the best tree of any shape, without Cartesian products, for queries whose graph is a tree: polynomial or NP-hard?
**State.** The 2026 edition of Moerkotte's book marks the case as open, between the chain, which is polynomial, and the general graph, which is NP-hard [@moerkotte2026, p. 45].
**Method.** Look for a reduction from a partition problem, or for an exchange property that allows the branches to be put in order.
**Threat.** The result depends on the cost function. A theorem for "sum of the intermediate results" may not hold for a cost with limited memory.
:::

In 2018 Ngo gathered other theoretical questions, among them whether the bound based on entropy, the tightest of all, is even computable [@ngo2018, p. 19]. The list is some years old: before you invest in one of them, look for who has cited it since.

## How to go on studying
Three open readings, in this order. The 2015 paper by Leis and others shows how to isolate the parts of a system in an experiment [@leis2015]. The survey by Ngo, Ré and Rudra presents the optimal algorithms starting from the triangle [@ngo2013]. Moerkotte's book, still under construction and free to read, has the proofs of the equivalences and the complexity tables [@moerkotte2026].

In this course, "The join that duplicates money" deals with the rectangle when values are involved, "Indexes and the query plan" teaches you to read the database's choice, and "Join strategies" takes the decision to Spark.
