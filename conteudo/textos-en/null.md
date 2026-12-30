# ideia
## `NULL` is a marker, not a value
The first pass said that `NULL` means "I don't know". It remains to say what is not known. Three situations end up in the same empty field:
- **It exists and is missing.** Some amount of rain fell on Wednesday, and nobody measured it.
- **It does not apply.** The table has a "gauge repair date" column, and the gauge has never broken.
- **Not even that is known.** The column came from another system, and there is no record of why it is empty.

Theory separated the three long ago. Zaniolo is cited as the origin of this division, and before him an ANSI committee had listed 14 possible interpretations of a null [@toussaint2022, p. 2618 and 2622]. SQL kept a single mark.

People who use databases have all of them in mind. Toussaint and colleagues surveyed 175 people, almost three quarters of them practitioners. "The value does not exist" was ticked by 84.4%; "nothing is known about it", by 64.2%; "the value exists and could be anything", by 30.1% [@toussaint2022, figure 4]. Each person could tick several options. The sample was recruited through mailing lists and forums, so it measures those who chose to answer, not the whole profession.

Notice the irony: the interpretation most studied by theorists, that of a value which exists and is missing, is the least popular of the three. This lesson uses that interpretation when it needs to prove something, and says so.

::: definicao Three-valued logic
Write true as 1, false as 0 and unknown as ½. A comparison in which one side is `NULL` is worth ½. The connectives are:

$$ p \wedge q = \min(p, q), \qquad p \vee q = \max(p, q), \qquad \neg p = 1 - p $$
:::

This is Kleene's logic, the one SQL uses [@guagliardo2017, p. 28]. The two tables you will see in the part to remember come entirely from these three calculations. `false AND NULL` is $\min(0, \tfrac12) = 0$. `true OR NULL` is $\max(1, \tfrac12) = 1$. And `NOT NULL` is $1 - \tfrac12 = \tfrac12$: negating a doubt does not settle it.

## The mark arrived after the language
The 1974 paper that introduced SQL, then SEQUEL, does not deal with missing values. Two years later, System R already had the null value: a field not provided in an insertion became null, and the creation of the table could forbid this column by column [@astrahan1976, p. 105 and 106]. That is today's `NOT NULL`.

The idea of going beyond three answers is also old, and some of the work was done in Brazil. In 1988, Babatunde Oresotu defended at the Federal University of Paraíba, on its Campina Grande campus, a system with a logic of **four** values. It separated "unknown" from "possible", to improve the answer given to the person [@oresotu1988, p. 38 to 40]. We shall return to whether extra values pay off.

## One word, four rules
What confuses people in SQL is not only the third answer. It is that each part of the language treats it in its own way. Libkin and Peterfreund point out three different uses [@libkin2020, p. 1], and the summary functions add a fourth:

| Where | What it does with null | Consequence |
|---|---|---|
| `WHERE`, `ON`, `HAVING` | only true gets through | "I don't know" counts as no |
| `CHECK`, foreign key | only false is stopped | "I don't know" counts as yes |
| `GROUP BY`, `DISTINCT`, `EXCEPT` | two nulls are equal | they form a single group |
| `sum`, `avg`, `count(column)` | skip the null | "I don't know" vanishes from the total |

::: experimento The four rules in a single table
Predict each result. The table accepts values greater than zero and stores two nulls.
```sql rodar
CREATE TABLE t (x INTEGER CHECK (x > 0));
INSERT INTO t VALUES (5), (NULL), (NULL);

SELECT count(*) AS pass_the_where FROM t WHERE x > 0;
SELECT count(*) AS accepted_by_check FROM t;
SELECT count(*) AS groups_out FROM (SELECT x FROM t GROUP BY x);
SELECT sum(x) AS total, count(x) AS counted FROM t;
```
:::

The same condition, `x > 0`, let three rows in and let one out. This is not a defect in DuckDB. The PostgreSQL documentation says the same: a `CHECK` constraint is satisfied when the result is true **or null** [@pgconstraints].

```svg alt="Two doors. Only true gets through the WHERE door; true and null get through the CHECK door" legenda="The same three answers reach both doors. The yellow line makes the difference: WHERE stops it and CHECK lets it in."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="100" y="28" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">WHERE</text><rect x="112" y="42" width="8" height="150" fill="#a9b7c6"/><rect x="14" y="49" width="66" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="47" y="72" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">true</text><path d="M84 66H172" stroke="#34d399" stroke-width="3"/><path d="M170 59l13 7-13 7z" fill="#34d399"/><rect x="14" y="99" width="66" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="47" y="122" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">NULL</text><path d="M84 116H106" stroke="#facc15" stroke-width="3" stroke-dasharray="5 4"/><rect x="14" y="149" width="66" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="47" y="172" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">false</text><path d="M84 166H106" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="5 4"/><text x="100" y="222" fill="#a9b7c6" font-size="15" text-anchor="middle">only true gets through</text><text x="300" y="28" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">CHECK</text><rect x="312" y="42" width="8" height="150" fill="#a9b7c6"/><rect x="214" y="49" width="66" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="247" y="72" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">true</text><path d="M284 66H372" stroke="#34d399" stroke-width="3"/><path d="M370 59l13 7-13 7z" fill="#34d399"/><rect x="214" y="99" width="66" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="247" y="122" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">NULL</text><path d="M284 116H372" stroke="#facc15" stroke-width="3"/><path d="M370 109l13 7-13 7z" fill="#facc15"/><rect x="214" y="149" width="66" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="247" y="172" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">false</text><path d="M284 166H306" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="5 4"/><text x="300" y="222" fill="#a9b7c6" font-size="15" text-anchor="middle">only false is stopped</text><path d="M200 20V235" stroke="#33445a" stroke-width="2"/></svg>
```

## Neighbours that pass for null
| Neighbour | What it is | How it misleads |
|---|---|---|
| `0` | a measurement | it enters the mean and pulls it down |
| `''`, empty text | a text of length zero | in Oracle it **is** null; in other databases it is not |
| `NaN` | the result of a meaningless calculation in floating point | DuckDB says `NaN = NaN` is true; Python says it is false |
| `99.99`, `-9999`, `1900-01-01` | an ordinary number that someone agreed to use as "missing" | it goes through every calculation without warning |
| a row that does not exist | Wednesday is not even in the table | `IS NULL` does not find it |

Oracle documents that it treats empty text as null and recommends not relying on this, because it may change [@oraclenulls]. The last case but one, that of the agreed number, has a name: **sentinel value**. It deserves a true story, which comes in the next part.

# imagine
## The garden notebook hides a fourth case
The scene gets the essential right: looking and seeing zero is not the same as not looking. It simplifies the reason for the gap. In real life, many people leave the field blank precisely because **it did not rain** and they thought there was nothing to write down.

This happens in rainfall data all over the world. The daily station file maintained by NOAA, an agency of the United States, uses 0 for "no measurable rain" and 99.99 for "missing". The documentation warns: many stations do not report zero on dry days, so 99.99 often appears on those days [@noaagsod].

Stop and think what that does to a mean:
- Whoever adds up 99.99 as a number invents a storm. The value is in inches, about two and a half metres of water in one day.
- Whoever drops the missing days throws away mostly dry days, and concludes that it rains more than it does.
- Whoever swaps missing for zero is right about the stations that do not write down dry days and wrong about those whose instrument was broken.

None of the three calculations is right on principle. What decides is knowing **why** the value is missing. Another collection from the same agency even has a code for "missing presumed zero" [@noaaghcn].

# preveja
## Even those who work with this disagree about the result
If you answered `false`, you thought as in other languages. Research shows that people's expectations depend on the kind of question. In the study with 175 participants, they saw a query and built the answer they would like to receive [@toussaint2022, p. 2619 to 2621]:

| Query with nulls | What people wanted |
|---|---|
| joins, `IN`, `EXISTS`, without negation | more than 90% wanted the same as SQL, for each query |
| `NOT IN` | 84.5% wanted **more** rows than SQL returns |
| `NOT EXISTS` | 78.3% wanted the same as SQL |
| `GROUP BY` with nulls produced by an outer join | 63.2% would prefer another answer |

The researchers tried to predict each person's preference from their job, their practice with SQL and the meaning they give to null. They did no better than chance [@toussaint2022, p. 2623]. In other words, there is no point in looking for "the right intuition". The way forward is to know the rules.

The case of `NOT IN` is explained, with the calculation, in [aula:join]. Here is the principle: negation is the place where "I don't know" surprises most.

## A test with six questions
::: experimento Write down six answers before you run it
Each column is an expression. The possible answers are true, false, null or a value.
```sql rodar
SELECT NULL = NULL AS a,
       NULL IS NOT DISTINCT FROM NULL AS b,
       NULL * 0 AS c;
SELECT 5 IN (5, NULL) AS d,
       3 IN (5, NULL) AS e,
       3 NOT IN (5, NULL) AS f;
```
:::

Letter `c` bothers anyone who remembers that every number times zero is zero. SQL applies a single rule to arithmetic: if one side is missing, the result is missing. It does not examine whether the calculation would have the same answer for any number. Keep this deliberate laziness in mind, because it explains almost everything that follows.

Letters `d` and `e` show the opposite. `5 IN (5, NULL)` means "5 = 5 or 5 = NULL", and one true decides the `OR`. In `e`, neither side decides.

## Four bets that fail in silence
| Bet | What happens | Rule |
|---|---|---|
| `x = 5` and `x <> 5` cover every row | those with a null `x` are left over | both comparisons give ½ |
| `sum(a) + sum(b)` equals `sum(a + b)` | it may be larger | `a + b` vanishes whole if one of the two is missing |
| `UNIQUE` prevents repeats | it accepts several nulls, in most databases | two nulls are not equal to it |
| `CHECK (x > 0)` guarantees a positive number | it guarantees positive **or** missing | only false is stopped |

# rodar
## When the database says `true` about a row, you can trust it
SQL's laziness looks like a defect. It also gives a guarantee, which is worth proving.

Suppose null means "a value exists, and it is missing". A row with nulls then describes several possible rows, one for each way of filling the gaps. Call each of them a **completion**. A condition is **certain** for the row when it is true in every completion.

::: teorema True is certain, and so is false
Take a condition made of comparisons between columns and constants, linked by `AND`, `OR` and `NOT`, without `IS NULL`. If SQL evaluates it as true on a row, it is true in every completion of the row. If SQL evaluates it as false, it is false in every completion.
:::
::: demonstracao
By induction on the size of the condition. **Comparison:** if one side is null, the result is ½ and there is nothing to prove. If neither is null, completing changes nothing. **Negation:** $\neg p$ is worth 1 exactly when $p$ is worth 0, and $p$ is then false in every completion, by hypothesis. The other case is the same. **`AND`:** $\min(p, q) = 1$ requires both to be 1, and both are true in every completion. And $\min(p, q) = 0$ requires one of them to be 0. That one is false in every completion, and so is the conjunction. **`OR`:** swap the roles of 0 and 1.
:::

The converse does not hold, and the counterexample is small. `mm = 0 OR mm <> 0` is true for any rainfall you can imagine. With a null `mm`, SQL works out ½ or ½ and answers ½. Libkin uses this example to show that SQL hides certain answers [@libkin2016, p. A:1].

::: experimento Check the theorem against every completion
The program evaluates five conditions in two ways: with three-valued logic, and by trying the values 0 to 5 in place of the null.
```python rodar
HALF = 0.5


def equal(a, b):
    return HALF if a is None or b is None else float(a == b)


def negate(p):
    return 1 - p


conditions = {
    "x = 0": lambda x: equal(x, 0),
    "x = 0 AND 1 = 2": lambda x: min(equal(x, 0), equal(1, 2)),
    "x = 0 OR 1 = 1": lambda x: max(equal(x, 0), equal(1, 1)),
    "x = 0 OR NOT x = 0": lambda x: max(equal(x, 0), negate(equal(x, 0))),
    "x = 0 AND x = 1": lambda x: min(equal(x, 0), equal(x, 1)),
}
names = {1: "true", 0: "false", HALF: "NULL"}
for text, c in conditions.items():
    worlds = {c(v) for v in range(6)}
    sure = names[worlds.pop()] if len(worlds) == 1 else "depends"
    sql = names[c(None)]
    print(f"{text:20} SQL: {sql:6} every case: {sure}")
```
:::

In the first three, SQL gets it right: it says `NULL` when it depends, and decides when a decision is possible. In the last two it says "I don't know" about something that is known. The worst never happens, which would be to say `true` or `false` and be wrong.

```svg alt="A null value opens into three completions, 0, 1 and 8. The condition mm = 0 changes its answer; the condition mm = 0 or mm different from 0 is always true; SQL answers null for both" legenda="Each blue row is a possible completion. For the first condition the doubt is real. For the second, the answer is the same in all of them, and SQL does not notice."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="16" y="108" width="104" height="46" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="68" y="137" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">mm = NULL</text><path d="M122 131L158 74" stroke="#a9b7c6" stroke-width="2"/><rect x="160" y="56" width="62" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="191" y="80" fill="#e6edf3" font-size="15" text-anchor="middle">mm = 0</text><text x="264" y="80" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">true</text><text x="350" y="80" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">true</text><path d="M122 131L158 130" stroke="#a9b7c6" stroke-width="2"/><rect x="160" y="112" width="62" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="191" y="136" fill="#e6edf3" font-size="15" text-anchor="middle">mm = 1</text><text x="264" y="136" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">false</text><text x="350" y="136" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">true</text><path d="M122 131L158 186" stroke="#a9b7c6" stroke-width="2"/><rect x="160" y="168" width="62" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="191" y="192" fill="#e6edf3" font-size="15" text-anchor="middle">mm = 8</text><text x="264" y="192" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">false</text><text x="350" y="192" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">true</text><text x="264" y="30" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">mm = 0</text><text x="350" y="22" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">mm = 0 OR</text><text x="350" y="40" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">mm &lt;&gt; 0</text><text x="264" y="232" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">depends</text><text x="350" y="232" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">certain</text><text x="100" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">what it really is:</text><text x="100" y="256" fill="#a9b7c6" font-size="15" text-anchor="middle">what SQL says:</text><text x="264" y="256" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">NULL</text><text x="350" y="256" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">NULL</text></svg>
```

## With a whole table, the guarantee can be lost
The theorem speaks of one row and one condition. When the query subtracts one table from another, SQL may assert what is not certain.

::: experimento A row that SQL returns without being able to guarantee it
A cooperative wants to know which plots have not been inspected yet. One inspection record has the plot left blank.
```sql rodar
CREATE TABLE plots (plot INTEGER);
CREATE TABLE inspections (plot INTEGER);
INSERT INTO plots VALUES (1);
INSERT INTO inspections VALUES (NULL);

SELECT plot AS not_inspected FROM plots
EXCEPT SELECT plot FROM inspections;

SELECT plot AS not_inspected FROM plots p
WHERE NOT EXISTS
  (SELECT 1 FROM inspections i WHERE i.plot = p.plot);
```
:::

Both queries assert that plot 1 has not been inspected. But the blank record may be precisely that plot's. Libkin describes the cause: inside the subquery, "I don't know" and "false" become the same thing, an absent row. When `NOT` flips the result, both become true [@libkin2016, p. A:3].

Guagliardo and Libkin went to measure whether this happens off the page. They took four queries with negation, inspired by a well-known benchmark, and put nulls at random in the data. With 2% of nulls, between 1.5% and 20% of the returned rows were assertions without a guarantee. In one of the queries, almost 100% were [@guagliardo2016, p. 2]. The nulls were random, and in real data they concentrate in some columns, which may improve or worsen the figure.

### The `NOT IN` that everyone avoids is the only one that does not lie
The same question can be written in three ways, and now there is a yardstick to judge them by. Call **certain** a row that is in the answer in every completion of both tables.

::: teorema When "it is not in the other table" is certain
Let $R$ and $S$ be tables with one column, and $r$ a non-null value of $R$. The row $r$ is in $R - S$ in every completion if, and only if, no value of $S$ is equal to $r$ and $S$ has no nulls.
:::
::: demonstracao
If some value of $S$ is equal to $r$, the row disappears in every completion. If $S$ has a null, fill it with $r$: in that completion the row disappears. In the remaining cases, $S$ does not change when completed and does not contain $r$, while $r$ stays in $R$.
:::

That is, word for word, the condition under which `r NOT IN (SELECT ... FROM S)` is true. For this question, with null read as a value that is missing, `NOT IN` returns exactly the certain rows. `NOT EXISTS` and `EXCEPT` return those that **seem** absent.

So why did 84.5% of the people in the survey want more rows? Because they wanted something else: the list of what nobody recorded, even with doubtful records in the middle. For that list, the recommendation in [aula:join] holds: use `NOT EXISTS`. Both are useful. Show them separately:

```sql rodar
CREATE TABLE plots (plot INTEGER);
CREATE TABLE inspections (plot INTEGER);
INSERT INTO plots VALUES (1), (2), (3);
INSERT INTO inspections VALUES (2), (NULL);

SELECT p.plot,
       CASE WHEN EXISTS (SELECT 1 FROM inspections i
                         WHERE i.plot = p.plot) THEN 'inspected'
            WHEN EXISTS (SELECT 1 FROM inspections i
                         WHERE i.plot IS NULL)
              THEN 'may be missing'
            ELSE 'missing' END AS status
FROM plots p ORDER BY p.plot;
```

With one inspection lacking its plot, no plot can be declared "missing". When someone fills in the blank record, the answer improves by itself.

## A condition divides the table into three, and that finds defects in databases
If every condition answers true, false or null, three filters cover the table with nothing left over and nothing repeated:

$$ R = \sigma_{p}(R) \;\cup\; \sigma_{\neg p}(R) \;\cup\; \sigma_{p\ \text{IS NULL}}(R) $$

The union here adds up the copies. It is the correct version of the bet that fails, the one that `x = 5` and `x <> 5` would be enough.

::: experimento Three parts that add up to the whole
```sql rodar
CREATE TABLE rain (day INTEGER, mm INTEGER);
INSERT INTO rain VALUES (1, 12), (2, 0), (3, NULL), (4, 8);

SELECT count(*) AS total,
       count(*) FILTER (WHERE mm > 5) AS yes,
       count(*) FILTER (WHERE NOT (mm > 5)) AS no,
       count(*) FILTER (WHERE (mm > 5) IS NULL) AS dont_know
FROM rain;
```
:::

Rigger and Su turned this identity into a tool. Their program draws a table and a condition at random, runs the whole query and the three parts, and compares. If they do not match, the database has a defect, and nobody needed to know what the right answer was. They found 175 defects in widely used databases, 77 of them of the kind that returns a wrong result without warning [@rigger2020, p. 1 and 3].

The lesson serves your own work. When you divide a table by a condition, add up the parts and compare with the total. If rows are missing, look for the nulls.

# linhas
## Why SQL does not try to be right every time
The theorem in the previous part left a question. If `mm = 0 OR mm <> 0` is always true, why does the database not notice? Because noticing, in general, is too expensive.

::: teorema Deciding whether a condition is certain is coNP-complete
Given a row with nulls and a condition with comparisons, `AND`, `OR` and `NOT`, deciding whether the condition is true in every completion is coNP-complete in the size of the condition.
:::
::: demonstracao
**It is hard.** Take a formula of propositional logic with variables $v_1, \dots, v_n$. Create a row with $n$ integer columns $x_1, \dots, x_n$, all null, and replace each $v_i$ with `x_i = 1`. Filling the column with 1 makes $v_i$ true, and with any other number, false. The completions run through every combination of values of the variables. The condition is certain if, and only if, the formula is true in every combination, that is, if it is a tautology. Deciding tautologies is coNP-complete.

**It is no worse than that.** To show that the condition is **not** certain, a completion in which it fails serves as proof, and checking it is quick. That completion can use small numbers: one value per region between the constants of the condition, by the same argument as the finite-test lemma in [aula:select], with extra room for comparisons between two columns.
:::

For whole queries, with subtraction of tables, the problem remains coNP-hard even when the query is fixed and only the data grow. SQL's evaluation, by contrast, fits in a class of very cheap problems. The two cannot coincide, and an unavoidable conclusion follows: SQL has to hide certain answers or return uncertain ones [@libkin2016, p. A:2]. It does both.

## The third value can be thrown away without losing anything
If `WHERE` lets only true through, was the third answer needed? No.

::: teorema Every filter fits into true and false
For each condition $\varphi$ there is a condition $\varphi^+$, of size proportional to that of $\varphi$, which never gives null and is true exactly on the rows where $\varphi$ is true.
:::
::: demonstracao
Build two conditions at the same time: $\varphi^+$, which tests "$\varphi$ is true", and $\varphi^-$, which tests "$\varphi$ is false". Treat `x = NULL`, on its own, as false. Write $N(a, b)$ for `a IS NOT NULL AND b IS NOT NULL`.

- Comparison `a = b`: $\varphi^+$ is `a = b AND` $N(a,b)$, and $\varphi^-$ is `a <> b AND` $N(a,b)$. The other comparisons follow in the same way.
- $\neg\varphi$: swap the two. $(\neg\varphi)^+ = \varphi^-$ and $(\neg\varphi)^- = \varphi^+$.
- $\varphi \wedge \psi$: $(\varphi \wedge \psi)^+ = \varphi^+ \wedge \psi^+$ and $(\varphi \wedge \psi)^- = \varphi^- \vee \psi^-$.
- $\varphi \vee \psi$: the same, with the roles swapped.

Each line of the list copies the calculation of $\min$, $\max$ and $1-p$ for the cases 1 and 0. By induction, the two conditions do what they promise. Each comparison in the original condition appears only once in the result, which gives the proportional size.
:::

Guagliardo and Libkin proved this for the core of SQL, with subqueries [@guagliardo2017, p. 27 and 28]. Libkin and Peterfreund extended it to summaries, grouping and recursion [@libkin2020, p. 2]. And they went further: in 120 of the 121 queries of two famous benchmarks, the answer is the same with two or with three logical answers [@libkin2020, p. 8]. People who write with care already avoid the difference.

And extra values, such as Oresotu's four? The same paper proves that no reasonable logic with more values lets SQL say something it does not already say [@libkin2020, p. 9]. The gain from a fourth value, if there is one, lies in the answer the person reads, and not in the power of the language.

## The finite test returns with one more point
In [aula:select], two conditions with constants could be compared with a small number of test rows, as long as there were no nulls. Now the caveat can be removed.

::: lema One point per region, plus null
Take conditions built with `AND`, `OR`, `NOT`, `IS NULL` and comparisons of a column with a constant. Add null to the test points of each column. Two conditions give the same result, among true, false and null, on every possible row if, and only if, they agree on the combinations of those points.
:::
::: demonstracao
Any row has, in each column, a null or a value in some region. Replace each value with the representative of its region and leave the nulls. Each comparison and each `IS NULL` keeps its result, and the connectives depend only on those results. So the conditions give on the replaced row the same as on the original one.
:::

::: experimento Which rewrites survive null?
The program tests four pairs, with one constant. In the last column the question is weaker: whether both choose the same rows in a `WHERE`.
```python rodar
def op(f):
    return lambda a, b: None if None in (a, b) else f(a, b)


equal, differ = op(lambda a, b: a == b), op(lambda a, b: a != b)
negate = lambda p: None if p is None else not p


def either(p, q):
    if p is True or q is True:
        return True
    return None if p is None or q is None else False


pairs = {
    "NOT x = 5 / x <> 5": (lambda x: negate(equal(x, 5)), lambda x: differ(x, 5)),
    "x = x / true": (lambda x: equal(x, x), lambda x: True),
    "x = x / x IS NOT NULL": (lambda x: equal(x, x), lambda x: x is not None),
    "x = 5 OR x <> 5 / true": (lambda x: either(equal(x, 5), differ(x, 5)), lambda x: True),
}
for name, (f, g) in pairs.items():
    tests = [(f(x), g(x)) for x in (4, 5, 6, None)]
    same = all(a is b for a, b in tests)
    in_where = all((a is True) == (b is True) for a, b in tests)
    print(f"{name:24} always: {same!s:6} in WHERE: {in_where}")
```
:::

The third pair is the most instructive. `x = x` and `x IS NOT NULL` choose the same rows in a filter, but they are not the same condition: the first gives null where the second gives false. Swapping one for the other inside a `NOT` or a `CHECK` changes the result.

## When the same gap appears twice
Two empty fields in SQL are always two independent "I don't know"s. Sometimes more is known. Ana and Bia share the same rain gauge: we do not know how much it showed, but we know the number is the same for both.

Theory solves this with **marked nulls**: each gap is given a name, and the same name in two places means the same unknown value. Oresotu used the notation `#1` for this [@oresotu1988, p. 19 and 20]. With the mark, `#1 = #1` is true, and the condition `ana.mm = bia.mm` is certain, although nobody knows the value. SQL's null cannot even recognise itself: in a table with one row, `WHERE b = b` does not return the row if `b` is null [@libkin2016, p. A:4].

The repair available in SQL is to store the mark as data. Instead of leaving `mm` empty on both rows, both point to the same reading, in a table of readings, and it is the reading that has the missing value. The join on the reading works, and when the number turns up it is written in a single place. A good part of the work of modelling, in [aula:rel] and [aula:normal], is finding these things that deserved a name.

## Line 2 and line 3: the price of each question
The two questions in the query look alike and are not. `mm = 0` needs the value. `mm IS NULL` needs only the mark, which can be stored separately. PostgreSQL, for example, reserves a map with one bit per column at the start of each row that has some null [@pgpage]. With the mark stored separately, the type of the data does not change. In the pandas library, by contrast, with the types inherited from NumPy, an integer column with a missing value becomes floating point, because the mark is a special number [@pandasna].

`IS NOT DISTINCT FROM` sits in the middle: it compares values and, if both are missing, answers true. Use it when the question is "are these two fields the same?", as when comparing the old and the new version of a record. Do not use it to join people: two "I don't know"s are not the same person.

## Where nulls end up in a sort
Line 5 sorts by day, which is always filled in. If it sorted by `mm`, where would day 3 go? The standard lets each database choose, and they choose differently.

```sql rodar
CREATE TABLE rain (day INTEGER, mm INTEGER);
INSERT INTO rain VALUES (1, 12), (2, 0), (3, NULL), (4, 8);

SELECT string_agg(coalesce(mm::VARCHAR, 'NULL'), ' '
  ORDER BY mm DESC) AS descending FROM rain;
SELECT string_agg(coalesce(mm::VARCHAR, 'NULL'), ' '
  ORDER BY mm DESC NULLS FIRST) AS on_request FROM rain;
```

In DuckDB, nulls go to the end in both directions. In PostgreSQL, they sort as if they were larger than everything: in descending order, they come first [@pgorder]. A report of the "heaviest rains" with `LIMIT 10` may come out full of unmeasured days when it moves to another database. Write `NULLS LAST` and the doubt is over.

# quebre
## The same slip in places that do not look like a `WHERE`
The query with `= NULL` returns zero rows, and one day somebody finds it odd. Its relatives are more discreet, because the answer looks normal.

::: experimento Three plausible and wrong answers
```sql rodar
CREATE TABLE market
  (stall INTEGER, morning INTEGER, afternoon INTEGER);
INSERT INTO market VALUES (1, 10, 20), (2, 30, NULL),
  (3, NULL, 5);

-- the sum of sums loses the stall that missed one shift
SELECT sum(morning) + sum(afternoon) AS by_shift,
       sum(morning + afternoon) AS by_stall
FROM market;

-- the CASE label sends "I don't know" to the ELSE
SELECT stall,
       CASE WHEN afternoon >= 15 THEN 'good'
            ELSE 'weak' END AS label
FROM market ORDER BY stall;

-- UNIQUE accepts two nulls
CREATE TABLE gauges (serial INTEGER UNIQUE);
INSERT INTO gauges VALUES (NULL), (NULL);
SELECT count(*) AS registered FROM gauges;
```
:::

The second query is the most dangerous of the three. Stall 2 did not report its afternoon and was labelled "weak". An `ELSE` means "false or I don't know". If the difference matters, write the line `WHEN afternoon IS NULL THEN 'no data'` before the others.

In the case of `UNIQUE`, the PostgreSQL documentation states that the standard leaves the choice to each database, and that `NULLS NOT DISTINCT` changes its own behaviour [@pgconstraints]. The SQLite page, in an old survey of several databases, already showed products on both sides [@sqlitenulls].

### The foreign key by halves
A foreign key with two columns promises that the pair exists in the other table. If one of the two is null, the promise is not enforced, not even for the part that is filled in. The PostgreSQL documentation says so and offers `MATCH FULL`, which refuses the mixture [@pgconstraints].

```sql rodar
CREATE TABLE rooms (building INTEGER, room INTEGER,
  PRIMARY KEY (building, room));
CREATE TABLE bookings (building INTEGER, room INTEGER,
  FOREIGN KEY (building, room) REFERENCES rooms (building, room));

INSERT INTO bookings VALUES (99, NULL);
SELECT count(*) AS bookings_with_no_building FROM bookings;
```

Building 99 does not exist anywhere. The usual remedy is to declare both columns `NOT NULL`.

### Crossing an API, null can turn into an order
In a JSON document, "the field came as null" and "the field did not come" are different things, and there is an internet standard that uses the difference. In the partial update format of RFC 7396, a null field is an order to **remove** the value, and an absent field means leave it as it is [@rfc7396, section 1]. A program that reads a row from the database and sends everything, nulls included, may erase on the other side what only it did not know. Before connecting two systems, write down in one sentence what null means in each.

### A new column is born with an empty past
When a column is added, the old rows are null in it. System R already did this in 1976 [@astrahan1976, p. 107]. That null does not mean "the person did not answer", but "we were not asking yet". A completion rate calculated over the whole table mixes the two. Count only from the date when the column began to exist.

## Swapping for zero means choosing the worst case
`coalesce(mm, 0)` looks neutral. A short calculation shows what it does to the mean.

::: teorema Bounds on the mean with missing values
Suppose every value, seen or not, lies between $L$ and $U$. If a fraction $\pi$ was observed, with mean $m$, the true mean $\mu$ satisfies

$$ \pi m + (1-\pi)L \;\le\; \mu \;\le\; \pi m + (1-\pi)U $$

and no tighter bound holds without another hypothesis.
:::
::: demonstracao
The mean of everything is $\pi m + (1-\pi) f$, where $f$ is the mean of the missing ones. Since each missing value lies between $L$ and $U$, so does $f$. Both extremes really occur, when all the missing values are $L$ or all are $U$, and the observed data do not tell these cases apart.
:::

In the lesson's table, three days out of four were measured, with mean 20/3. If no day can exceed 100 mm, the true mean lies between 5 and 30. Swapping for zero gives exactly 5: `coalesce(mm, 0)` is not a middle way, it is the **lower bound**. And `avg(mm)`, which gives 6.67, assumes that the unmeasured days resemble the others.

```svg alt="A ruler from 0 to 30 millimetres with a blue band from 5 to 30; the mean without the missing value sits at 6.67, near the start" legenda="Swapping the missing value for zero lands on the left end of the band. The data do not say where in the band the mean lies."
<svg viewBox="0 0 400 200" font-family="system-ui"><rect width="400" height="200" fill="#0f1419"/><path d="M30 110H380" stroke="#a9b7c6" stroke-width="2"/><path d="M30 104V116" stroke="#a9b7c6" stroke-width="2"/><text x="30" y="136" fill="#a9b7c6" font-size="15" text-anchor="middle">0</text><path d="M130 104V116" stroke="#a9b7c6" stroke-width="2"/><text x="130" y="136" fill="#a9b7c6" font-size="15" text-anchor="middle">10</text><path d="M230 104V116" stroke="#a9b7c6" stroke-width="2"/><text x="230" y="136" fill="#a9b7c6" font-size="15" text-anchor="middle">20</text><path d="M330 104V116" stroke="#a9b7c6" stroke-width="2"/><text x="330" y="136" fill="#a9b7c6" font-size="15" text-anchor="middle">30</text><rect x="80" y="98" width="250" height="24" rx="5" fill="#6aaeff" opacity=".35"/><path d="M80 48V110" stroke="#fb8b8b" stroke-width="2"/><circle cx="80" cy="110" r="6" fill="#fb8b8b"/><text x="80" y="40" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">5: swap for 0</text><path d="M97 76V110" stroke="#facc15" stroke-width="2"/><circle cx="97" cy="110" r="6" fill="#facc15"/><text x="97" y="68" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">6.67: avg</text><path d="M330 48V110" stroke="#fb8b8b" stroke-width="2"/><circle cx="330" cy="110" r="6" fill="#fb8b8b"/><text x="372" y="40" fill="#fb8b8b" font-size="15" text-anchor="end" font-weight="700">30: ceiling</text><text x="205" y="168" fill="#6aaeff" font-size="15" text-anchor="middle">the true mean is in the blue band</text><text x="205" y="190" fill="#a9b7c6" font-size="15" text-anchor="middle">millimetres per day, ceiling of 100 on day 3</text></svg>
```

```sql rodar
CREATE TABLE rain (day INTEGER, mm INTEGER);
INSERT INTO rain VALUES (1, 12), (2, 0), (3, NULL), (4, 8);

SELECT avg(coalesce(mm, 0)) AS lowest,
       round(avg(mm), 2) AS measured_only,
       avg(coalesce(mm, 100)) AS highest,
       count(mm) / count(*) AS share_measured
FROM rain;
```

Publishing the four columns is honest and costs one line. The width of the band is $(1-\pi)(U-L)$: it depends only on how much is missing and how far the value can vary. No volume of data shrinks it. Statistics calls this partial identification, and current research looks for weak assumptions that narrow the band without feigning certainty [@daly2023].

## The zero of those who have nowhere to complain
The lesson's garden grew and became a network of four. The council, which pays for maintenance, asked for a quarterly board showing complaints about the water. The board showed: North, 6; East, 0; South, 0; West, 0. The council wanted to know what was wrong with North.

There was nothing wrong with North. It had a complaints book at the entrance, and so did East. South and West had never had anywhere to complain. The data is invented.

```sql rodar
CREATE TABLE gardens AS SELECT *
  FROM (VALUES ('North', true, 6), ('East', true, 0),
    ('West', false, NULL), ('South', false, NULL))
    AS t(garden, has_book, complaints);

SELECT garden, coalesce(complaints, 0) AS old_board,
       CASE WHEN has_book THEN complaints::varchar
            ELSE 'not yet measured' END AS new_board
FROM gardens ORDER BY garden;

SELECT count(complaints) AS measured, count(*) AS gardens
FROM gardens;
```

The `coalesce` turned "I do not know" into "all is well". In the author's practice, which is experience and not research, an agreed indicator that cannot be measured yet **stays on the board**, with three things: the words "not yet measured", the reason and what would unblock it. Zero looks like a result. Removing the row looks like forgetfulness, or like a trick.

Institutions that publish tables settled this long ago. The rules of IBGE, Brazil's statistics office, have a sign for each situation [@ibge1993, p. 18]:

| Sign | What it means |
|---|---|
| `-` | The number is truly zero, and not through rounding |
| `..` | Does not apply |
| `...` | The figure is not available |
| `x` | It exists and was left out so as not to identify anyone |

The dash is a surprise: on many company boards it means "we do not have it", and in the IBGE rules it means zero. If you use a sign, write the key underneath. Words are better.

Now the people. Luana puts the board together. Zeca coordinates the South garden and asked her, politely, to leave the zero: "If it says 'not measured', they will think I am hiding something". He was not. He knew that the council compares the gardens, and that nobody reads footnotes. Irene, from North, rang the same day: "I put a book by the door, and I am the one who ends up looking like the problem?".

Both requests were fair and pulled in opposite directions. The zero protected Zeca and **punished Irene for having asked**. If nothing changed, North's book would be gone by the end of the year, and the network would have zero complaints in every garden.

Luana did not think Zeca meant any harm, and research suggests that silence misleads even without it. Ginger Zhe Jin, Michael Luca and Daniel Martin set up a game in which one person knew a number and could show it or keep quiet. Those with a good number showed it; those with a bad one kept quiet. And many of those who received the silence were less suspicious than they should have been [@jin2021]. We read the abstract. In the game, keeping quiet was a choice, and in the South garden it was not. The effect on the reader is what matters to us: **the person on the other side will not guess that the zero is a silence.** Somebody has to write it.

She had two honest ways out. Take the indicator off the board until all four gardens had a book: nobody would be embarrassed, and North's real complaint, a rusty pipe, would vanish too. Or publish with the right words and put up with the conversation. She chose the second and changed the order of the board. The first line became "**2 of 4 gardens have somewhere to complain**". Below, South and West: "not yet measured; the book is missing and arrives on 10 May". It was Zeca who gave the date.

The price fell on Luana. The council asked why the previous board said zero, and she answered that it had been her mistake: swapping the empty value for zero so that the calculation would not fail. It was a bad morning. In July, with four books, South appeared with 4 complaints. Zeca was the first to send in his number.

::: exercicio Answer Zeca
He writes: "Put zero, please. Nobody complained anyway". Answer in up to four lines.
:::

::: solucao
"Zeca, it may be that nobody complained, and it may be that they found nowhere to do it. With a zero, the council will conclude that the water there is fine, and I cannot vouch for that. I will write 'not yet measured: the book is missing' and, beside it, the date it arrives. Which date can I put? That way it is clear that it is not carelessness on your part."

**Criteria.** Does it give him the benefit of the doubt? Does it explain what the zero would make someone else conclude? Does it keep the right words despite the request? Does it offer something that settles his worry, which is looking negligent? An answer that says "the database does not allow it" runs away from the conversation, and is not even true.
:::

One step up, a principal changes the source: the table gains the `has_book` column, and the board no longer depends on Luana's memory. A director looks at Irene. The quickest way to put an end to bad news is to treat badly whoever brings it first.

## Bias has a formula, and it explains when the mean misleads
When is it safe to ignore the missing ones? In 1976 Rubin gave the classification still in use today [@pereira2014, p. 13]:
- **Missing completely at random** (MCAR): the absence has nothing to do with anything. The notebook got wet.
- **Missing at random, given what is seen** (MAR): the absence depends on something recorded. Nobody measures on days off, and the rota is in the table.
- **Missing because of the value itself** (MNAR): the absence depends on what was not seen. The heavy rain knocked the gauge over.

::: teorema Size of the error when using only the observed values
Let $Y$ be the value of a randomly drawn row, and $R$ equal to 1 if it was observed and 0 if not, with $\pi = \Pr[R=1] > 0$. Then

$$ E[Y \mid R=1] - E[Y] = \frac{\operatorname{Cov}(Y, R)}{\pi} $$
:::
::: demonstracao
Since $R$ is only 0 or 1, $E[YR] = \pi\,E[Y \mid R=1]$. By the definition of covariance, $\operatorname{Cov}(Y,R) = E[YR] - E[Y]\,\pi$. Substitute the first into the second and divide by $\pi$.
:::

The error vanishes only when being present is unrelated to the value. And note what does not appear in the formula: the size of the table.

::: experimento Three causes, the same amount of nulls
These are 200 thousand simulated days, with a fixed seed. In all three cases about a fifth of the days is missing. In the second, one day in five is a day off, it rains more on it by construction, and that is the one that goes unmeasured.
```python rodar
import random


def simulate(n=200_000):
    r = random.Random(3)
    days = []
    for i in range(n):
        off = i % 5 == 0
        typical = 12 if off else 6
        days.append((off, r.expovariate(1 / typical)))
    cut = sorted(mm for _, mm in days)[int(0.8 * n)]
    by_chance = [mm for _, mm in days if r.random() > 0.2]
    days_off = [mm for off, mm in days if not off]
    heavy_rain = [mm for _, mm in days if mm < cut]
    mean = lambda v: round(sum(v) / len(v), 1)
    return [mean([mm for _, mm in days]), mean(by_chance), mean(days_off), mean(heavy_rain)]


names = ("true mean", "missing by chance", "missing on days off", "missing in heavy rain")
for name, value in zip(names, simulate()):
    print(f"{name:22}{value}")
```
:::

All three `avg` calls run without an error and give no warning. In the case of days off there may be a repair inside the table, if some days off have a measurement.

::: teorema The repair by groups
Let $G$ be a column that is always filled in. If, within each group, being present is unrelated to the value, and every group has some observation, then

$$ E[Y] = \sum_g \Pr[G=g]\; E[Y \mid G=g, R=1] $$
:::
::: demonstracao
It always holds that $E[Y] = \sum_g \Pr[G=g]\,E[Y \mid G=g]$. Within group $g$, the covariance between $Y$ and $R$ is zero by hypothesis. By the previous theorem applied to the group, $E[Y \mid G=g] = E[Y \mid G=g, R=1]$.
:::

In SQL there are two stages: the mean of those present in each group, and then the mean weighted by the number of **rows**, measured or not.

```sql rodar
CREATE TABLE days (off BOOLEAN, mm INTEGER);
INSERT INTO days VALUES (false, 6), (false, 4), (false, 5),
  (false, 5), (true, 12), (true, NULL), (true, NULL),
  (true, NULL);

SELECT avg(mm) AS direct FROM days;

SELECT sum(mean * n) / sum(n) AS by_group
FROM (SELECT off, avg(mm) AS mean, count(*) AS n
      FROM days GROUP BY off);
```

The direct mean gives 6.4 and the corrected one, 8.5. The second relies on a single day-off measurement to stand for four days: the correction trades bias for uncertainty, and both should be stated. In the simulation not even this is left, because no day off was measured.

In the third case, the data alone do not solve it. Looking only at the table does not, in general, separate the third case from the second either, since the difference lies precisely in what was not seen.

A recent review observes that most imputation methods are studied for the first case, which is the most tractable, while the other two are less understood [@zhou2024, p. 1 and 2].

## Before any calculation, look for nulls in disguise
No rule in this lesson protects you from 99.99, because to the database it is a number. An inspection query helps: values that repeat too often and lie far from the rest deserve a question to the owner of the data.

```sql rodar
CREATE TABLE readings AS
  SELECT i AS day, CASE WHEN i % 7 = 0 THEN 99.99
                        ELSE (i * 13 % 50) / 10 END AS inches
  FROM range(1, 71) t(i);

SELECT inches, count(*) AS times,
       round(inches - (SELECT max(inches) FROM readings
                       WHERE inches < r.inches), 2) AS jump
FROM readings r
GROUP BY inches
ORDER BY times DESC, inches LIMIT 2;

SELECT round(avg(inches), 2) AS in_disguise,
       round(avg(nullif(inches, 99.99)), 2) AS undisguised
FROM readings;
```

`nullif(a, b)` returns null when the two are equal, and it is the way back: it turns the sentinel into a declared absence. Do it as early as possible, where the data come in, and write it down. Apply it only to columns where the agreed number cannot be a real measurement.

## Filling in is a decision for whoever analyses, not for whoever stores
Filling gaps with an estimate is called **imputation**. In Brazil there is work directly on the subject of this lesson. Valiana Teodoro's thesis, at the University of São Paulo, compared ways of filling in daily rainfall series, with models that use the month, the year and gridded rainfall data [@teodoro2019]. Edna Pereira's dissertation, at the University of Brasília, dealt with the same problem in exams: a blank question may mean lack of time or lack of knowledge, and marking it as wrong mixes the two [@pereira2014, p. 13].

The practical rule for a shared table is to keep the null, keep the reason in another column when it is known, and fill in only in the query or in a new column, with a name that tells the truth, such as `mm_estimated`. Whoever erases the null at the source takes away everyone else's chance to do it differently.

::: limite What changes from one database to another
Everything that ran here is DuckDB. Three documented differences tend to bite in migrations. Oracle treats empty text as null [@oraclenulls]. SQL Server has an old option in which `= NULL` works like `IS NULL`, outside the standard [@mssqlnulls]. And the position of nulls in a sort varies. Test all three before changing databases.
:::

# agora
## Exercises from the basics to qualifying level
::: exercicio Work it out without running
With `a` null and `b` equal to 3, give the value of: (a) `a > 1 OR b = 3`; (b) `a > 1 AND b = 4`; (c) `NOT (a > 1 AND b = 3)`; (d) `a = a`; (e) `coalesce(a, b) = 3`.
:::
::: solucao
Replace with numbers. (a) $\max(\tfrac12, 1) = 1$: true. (b) $\min(\tfrac12, 0) = 0$: false. (c) $1 - \min(\tfrac12, 1) = \tfrac12$: null. (d) null, although any value is equal to itself: it is a certain answer that SQL does not see. (e) `coalesce` returns 3, and the comparison is true.
:::

::: exercicio Balance the books
A table of 1,000 people has 620 with `age >= 18` and 310 with `age < 18`. A report says "38% are minors". What happened, and what are the lowest and highest possible percentages of minors?
:::
::: solucao
70 people are missing, those whose age is absent. The report counted all of them as minors: $(310 + 70)/1000 = 38\%$. The true percentage lies between $310/1000 = 31\%$, if none of the 70 is a minor, and $38\%$, if all of them are. Among those who gave their age, it is $310/930 = 33.3\%$. An honest text says: "31% stated that they are minors; 7% did not say".
:::

::: exercicio A rule that stops what you want to stop
A table of payments has `method` and `cheque_number`. The business rule: if the method is cheque, the number is required. Someone wrote `CHECK (method <> 'cheque' OR cheque_number > 0)`. Show a wrong row that gets through and mend it.
:::
::: solucao
With the method cheque and a null number, the condition is "false or null", which gives null, and `CHECK` accepts it. The repair asks the question about absence explicitly, and also forbids a null method.
```sql rodar
CREATE TABLE before_fix (method VARCHAR, number INTEGER,
  CHECK (method <> 'cheque' OR number > 0));
INSERT INTO before_fix VALUES ('cheque', NULL);
SELECT count(*) AS wrongly_accepted FROM before_fix;

CREATE TABLE after_fix (method VARCHAR NOT NULL, number INTEGER,
  CHECK (method <> 'cheque'
         OR (number IS NOT NULL AND number > 0)));
INSERT INTO after_fix VALUES ('card', NULL), ('cheque', 7);
SELECT count(*) AS rightly_accepted FROM after_fix;
```
With the second table, inserting `('cheque', NULL)` gives an error.
:::

::: exercicio Translate to two answers
Write the condition $\varphi^+$ for `NOT (mm > 5 AND wind = 0)`, using the construction from the line-by-line part. Check on which rows it differs from `mm <= 5 OR wind <> 0`.
:::
::: solucao
$(\neg(p \wedge q))^+ = (p \wedge q)^- = p^- \vee q^-$. So: `(mm <= 5 AND mm IS NOT NULL) OR (wind <> 0 AND wind IS NOT NULL)`. As a `WHERE` filter, it chooses the same rows as `mm <= 5 OR wind <> 0`: in both, it is enough for one of the parts to be true, and a comparison with null never is. The difference appears outside `WHERE`. Negate both again: the first never gives null, and its negation starts to hold on the rows where the answer is not known.
:::

::: exercicio Measure a bias
In a survey, 80% gave their income, with mean 3,000. Those who did not answer have, in fact, mean 5,000. Calculate the true mean, the error of using only the respondents, and $\operatorname{Cov}(Y, R)$. Check the theorem.
:::
::: solucao
True mean: $0.8 \cdot 3000 + 0.2 \cdot 5000 = 3400$. Error: $3000 - 3400 = -400$. Covariance: $E[YR] - E[Y]\,\pi = 0.8 \cdot 3000 - 3400 \cdot 0.8 = 2400 - 2720 = -320$. Dividing by $\pi$: $-320/0.8 = -400$. It checks. The negative sign says that being present goes with a lower income.
:::

::: exercicio Qualifying level: how far the guarantee goes
Consider queries made of filter (without `IS NULL`), projection and join, without repeats, without subtraction, `NOT IN` or `NOT EXISTS`. Nulls are values that exist and are missing. (a) Prove that every row **without nulls** returned by SQL is in the answer in any completion of the database. (b) Show that SQL may fail to return a certain row. (c) Say at which step the proof of (a) breaks if the query has `EXCEPT`.
:::
::: solucao
**(a)** Write the query as a projection of a filter $\varphi$ over the combination of the rows of the tables. Let $u$ be a returned row, without nulls. It comes from rows $t_1, \dots, t_n$ of the tables, on which $\varphi$ is true by three-valued logic. Complete the database with $h$. The rows $h(t_1), \dots, h(t_n)$ are in the completed database. By the theorem in the part that runs, applied to the combined row, $\varphi$ is true on them. So the query returns the projection of $h(t_1), \dots, h(t_n)$, which is $h(u)$. Since $u$ has no nulls, $h(u) = u$. This is what Libkin states for unions of conjunctive queries [@libkin2016, proposition 3.2].

**(b)** A table with `id` 1 and a null `mm`, and the query `SELECT id WHERE mm = 0 OR mm <> 0`. Row 1 is certain and does not come out.

**(c)** The proof uses the fact that returned rows remain returned after completing. With `EXCEPT`, the row comes out because it did **not** appear on the other side, and filling a null may make it appear. The experiment with the plots is exactly this.
:::

## A research plan that fits in a month
**Question.** In public data sets on one subject in your country, for example health or climate, how many absences are written as null and how many as a sentinel value?

1. Choose ten files from the same body, with a data dictionary.
2. For each numeric column, list the most frequent values and the extremes. Mark as suspect those that repeat too often and lie far from the rest, such as 99, 999 and -1.
3. Check each suspect in the dictionary. Record: documented, not documented, real value.
4. Redo one published statistic treating the sentinels as absences, and compare.

**Threats to validity.** Ten files from one body do not represent the government. A 99 may be a real age. The choice of suspects depends on your threshold: publish the rule and have a second person repeat the marking.

# lembrar
## What is proved, what was measured and what is a choice
| Statement | Kind | Where it stops holding |
|---|---|---|
| A SQL `true` on a row holds in every completion | proved in this lesson | with `IS NULL` in the condition; if null means "does not apply" |
| Finding every certain answer is expensive in general | proved | small conditions |
| The third value does not add to the power of SQL | proved by others | no known counterexample, within the core studied |
| `avg` is off by $\operatorname{Cov}(Y,R)/\pi$ | proved in this lesson | never; the difficulty is not knowing the covariance |
| People prefer more rows from `NOT IN` | measured with up to 175 people | a voluntary sample |
| Queries with negation return rows without a guarantee | measured with random nulls | data in which nulls concentrate |
| Declare `NOT NULL` whenever it is true | recommendation | when absence is information |

## Three ways out of the same discomfort
::: debate Forbid, simplify or enrich?
**Forbid.** There is a tradition, linked to Date and Darwen, which recommends avoiding nulls and proposes languages without them. Libkin and Peterfreund cite it and reply that, in large volumes of data, absence is hard to avoid [@libkin2020, p. 1]. The data support both. Almost 70% of the survey's participants frequently declare columns `NOT NULL` [@toussaint2022, p. 2618]. And in a large analytics service there are columns with more than 99% nulls [@vanrenen2024, p. 9 of the PDF].

**Simplify.** Libkin and Peterfreund's proposal is to evaluate comparisons with null as false from the start. In a survey of 57 people, two-answer results were preferred by about three to one for the queries where the two logics diverge. The authors themselves ask for caution with this number [@libkin2020, p. 9]. The price is silent: `NOT (x = 5)` would start to include the rows with a missing `x`.

**Enrich.** Guagliardo and Libkin suggest an optional mode that returns only guaranteed answers. The measured cost was below 4% for some queries and halved the speed of another [@guagliardo2016, p. 2]. But the survey of users points against what this line assumes: people complain of receiving too few rows, not too many [@toussaint2022, p. 2622].

This lesson's reading is that the three answer different questions. Forbidding serves columns where absence is an error. Simplifying serves those who write. Enriching serves decisions in which one wrong row is costly. In the databases mentioned in this lesson, we did not find all three.
:::

## Open problems and how to attack them
::: aberto What is a certain answer when there are sums and means?
If one value is missing, no sum is certain, and almost all are possible. Console, Libkin and Peterfreund show that the two extremes are useless for numbers and propose treating each absence as a probability distribution. Calculating the exact probabilities is intractable, and they give approximations [@console2022, p. 1].

**Question:** is a band, such as that of the bounds theorem, more useful to a decision-maker than a probability? **Method:** the same decision presented in three ways to randomly assigned groups. **Threat:** a made-up decision has no consequences. **What would change the conclusion:** if people ignored the band and used only its midpoint.
:::

::: aberto Querying with the cause of absence in mind
A 2026 preprint by Bertossi, Toumani and Buron brings together the two communities in this lesson. The reason for the absence enters as a graph of causes, and the database becomes a set of possible worlds with weights. They obtain cases in which the answer comes in reasonable time and others in which it is hard [@bertossi2026, p. 1 to 3].

**What is missing:** the authors leave out, as separate work, discovering the graph and checking whether it fits the data [@bertossi2026, p. 2]. **A viable step:** with simulated data in which the cause is known, measure how much the answer worsens when the graph is wrong in one arrow. **Threat:** one's own simulation tends to favour the method. **What would change the conclusion:** if a slightly wrong graph were worse than ignoring the cause.
:::

::: aberto How to store the reason without complicating the query
The survey found more than twenty combinations of meanings for null and concluded that there is no satisfactory solution ready [@toussaint2022, p. 2623].

**Question:** does a reason column alongside reduce mistakes of interpretation? **Method:** two versions of the same table, with and without the reason, and analysis questions for people in the field. **Data:** correct answers and time. **Threat:** the reason draws attention to the problem during the test, which would not happen day to day. **What would change the conclusion:** if the reason column also came out null in most rows, which is likely outside the laboratory.
:::

## Where to take this
The rule of `GROUP BY`, in which two nulls form one group, continues in [aula:groupby]. The null row born of a left join is in [aula:join]. If your tool is Python, [aula:pandas] shows the marks it uses. And the habit of counting absences before trusting a number returns in [aula:dimensoes].
