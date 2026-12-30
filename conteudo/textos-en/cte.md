# ideia
## A CTE gives a name to a query inside another
Programmers know the construction by another route: it is the local variable. `WITH totals AS (...)` binds a name to an expression, and the name is valid until the end of the statement. The difference is that the expression, here, is a whole table.

::: definicao CTE without recursion
In `WITH v AS (q) p`, the result is that of query `p` with each mention of `v` replaced by `(q)`. The name `v` is valid in the later steps and in the final query, and does not exist outside the statement.
:::

The definition by **substitution** is the shortest and settles almost every doubt in reading. It says that a CTE is not a step in time. There is no moment when `totals` "runs" before `busiest`. There is one long text, written in named pieces.

The manuals, however, do not all describe the same thing. Compare four descriptions:

| Source | What a CTE is | The picture it leaves |
|---|---|---|
| SQLite | a view that lasts one statement [@sqlitewith] | a definition |
| Neumann and Leis, 2024 | transient views [@neumann2024, p. 2 of the PDF] | a definition |
| PostgreSQL 19 | temporary tables that exist for one query [@pgwith] | a result |
| El-Helw and colleagues, 2015 | a temporary table that exists for one query, to avoid repeating the execution [@elhelw2015, p. 1704] | a result |

Definition or result? For an ordinary query the two pictures give the same answer, and choosing is a matter of taste. They part company in three cases: when the expression can give different values each time, when it changes data, and when you ask how much the query costs. All three come back in this lesson, and in each one the two pictures make opposite predictions.

## Naming doesn't widen what you can ask, and it shrinks the text
Does a CTE without recursion add any power to SQL? By the definition, no: whatever you write with it you can write without it, swapping names for brackets. What changes is the size.

::: teorema The price of having no names
There is a family of queries with $n$ steps, each written in a text of fixed size, whose version without CTEs, obtained by substitution, contains $2^n$ copies of the first step.
:::
::: demonstracao
Let $e_0$ be any query and, for $i = 1, \dots, n$, let $e_i$ be a step that mentions $e_{i-1}$ twice, such as a join of it with itself. The text with names has $n + 1$ steps of fixed size. Let $c_i$ be the number of copies of $e_0$ in the text of $e_i$ after substitution. Then $c_0 = 1$ and $c_i = 2 c_{i-1}$, which gives $c_n = 2^n$.
:::

```svg alt="On the left, four steps in sequence, each linked twice to the next. On the right, the same query opened out: one box at the top, then two, four and eight copies of the first step" legenda="Compare the last row. With names, step e0 is written once; without names, eight times. Each extra step doubles the bottom row."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="62" y="28" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">with names</text><text x="260" y="28" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">without names</text><path d="M124 14V256" stroke="#33445a"/><path d="M62 85Q38 98 62 111" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M62 85Q86 98 62 111" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M62 141Q38 154 62 167" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M62 141Q86 154 62 167" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M62 197Q38 210 62 223" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M62 197Q86 210 62 223" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="43.0" y="55" width="38" height="30" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="62" y="75" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">e3</text><rect x="43.0" y="111" width="38" height="30" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="62" y="131" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">e2</text><rect x="43.0" y="167" width="38" height="30" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="62" y="187" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">e1</text><rect x="43.0" y="223" width="38" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="62" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><path d="M262 85L200 111" stroke="#a9b7c6" stroke-width="1.5"/><path d="M262 85L324 111" stroke="#a9b7c6" stroke-width="1.5"/><path d="M200 141L169 167" stroke="#a9b7c6" stroke-width="1.5"/><path d="M200 141L231 167" stroke="#a9b7c6" stroke-width="1.5"/><path d="M324 141L293 167" stroke="#a9b7c6" stroke-width="1.5"/><path d="M324 141L355 167" stroke="#a9b7c6" stroke-width="1.5"/><path d="M169 197L154 223" stroke="#a9b7c6" stroke-width="1.5"/><path d="M169 197L184 223" stroke="#a9b7c6" stroke-width="1.5"/><path d="M231 197L216 223" stroke="#a9b7c6" stroke-width="1.5"/><path d="M231 197L246 223" stroke="#a9b7c6" stroke-width="1.5"/><path d="M293 197L278 223" stroke="#a9b7c6" stroke-width="1.5"/><path d="M293 197L308 223" stroke="#a9b7c6" stroke-width="1.5"/><path d="M355 197L340 223" stroke="#a9b7c6" stroke-width="1.5"/><path d="M355 197L370 223" stroke="#a9b7c6" stroke-width="1.5"/><rect x="248.0" y="55" width="28" height="30" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="262" y="75" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">e3</text><rect x="186.0" y="111" width="28" height="30" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="200" y="131" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">e2</text><rect x="310.0" y="111" width="28" height="30" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="324" y="131" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">e2</text><rect x="155.0" y="167" width="28" height="30" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="169" y="187" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">e1</text><rect x="217.0" y="167" width="28" height="30" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="231" y="187" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">e1</text><rect x="279.0" y="167" width="28" height="30" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="293" y="187" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">e1</text><rect x="341.0" y="167" width="28" height="30" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="355" y="187" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">e1</text><rect x="140.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="154" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><rect x="170.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="184" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><rect x="202.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="216" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><rect x="232.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="246" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><rect x="264.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="278" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><rect x="294.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="308" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><rect x="326.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="340" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><rect x="356.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="370" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text></svg>
```

Ten short steps become a text with 1,024 copies of the first. Nobody would write that by hand, but tools that generate SQL come close. The figure shows what the name does: the query with CTEs is a **graph**, in which one step may feed several. The expanded query is a **tree**, in which each use has its own copy. The theorem is about the text. If the database also works out each copy, the problem stops being one of reading and becomes one of cost, the subject of the "run it" part.

```python rodar
def expand(steps):
    ready = {}
    for name, text in steps:
        for older, body in ready.items():
            text = text.replace(older, "(" + body + ")")
        ready[name] = text
    return text


for n in (1, 2, 5, 10):
    steps = [("e0", "SELECT * FROM trips")]
    for i in range(1, n + 1):
        before = f"e{i - 1}"
        steps.append((f"e{i}", f"SELECT * FROM {before} UNION ALL SELECT * FROM {before}"))
    with_names = sum(len(text) for _, text in steps)
    opened = expand(steps)
    print(
        f"{n:>2} steps: {with_names:>4} letters with names,",
        f"{len(opened):>6} without,",
        opened.count("trips"),
        "copies",
    )
```

## The word `RECURSIVE` changes the nature of the thing
There is a second construction with almost the same spelling. In `WITH RECURSIVE`, the step may mention **itself**. Substitution no longer works as a definition, because it would never end. The PostgreSQL manual marks the border well: without the word, `WITH` is a convenience of writing; with it, it does what standard SQL could not do otherwise [@pgwith]. Following a hierarchy of unknown depth is the classic example.

Recursion entered the SQL standard in 1999 and, according to Hirn and Grust, made the language able to express any computation [@hirn2023, p. 1]. Neumann and Leis think the name is unfortunate: the construction runs a base case and then repeats a step on the previous result, which is **iteration**, and not recursion as in other languages [@neumann2024, p. 2 of the PDF]. The lesson [aula:recursao] shows real recursion in Python. Keep the difference in mind, because one of the errors in the line-by-line part comes from it.

## Neighbours the CTE is confused with
| Neighbour | How long it lasts | Does it store data? | Use it when |
|---|---|---|---|
| Subquery in the `FROM` | the place where it is written | no | the step is short and used once |
| CTE | one statement | the database decides | the query has steps that deserve a name |
| View | until someone drops it | no | several queries need the same rule |
| Temporary table | the session | yes | several queries use the same result, or you want an index and statistics |
| Materialised view | until someone drops it | yes, and it goes stale | many reads, and an acceptable delay |
| Function with a parameter | until someone drops it | no | the step varies with an input value |

The last row points at a basic limitation. Neumann and Leis compare views and CTEs to functions without parameters: they give a name and allow reuse, but do not let you pass a table as an argument [@neumann2024, p. 1 of the PDF]. If you write three almost identical CTEs, one per region, you are hitting that limit. The way out lies outside the `WITH`: one more column in the grouping, a table function or, in projects, the models of the lesson [aula:dbt] and the macros of the lesson [aula:macro].

# imagine
## The bowls get reading right and mislead about the work
The kitchen gets right what matters to a reader: each bowl has a name, holds one thing only, and the next step uses it without reopening the packets of ingredients.

It misleads in four places.

**The bowl exists; the CTE may not.** On the worktop, the onion was chopped once and there it is. In the database, the step may be worked out once and stored, worked out again at each use, or dissolved into the final query to the point where there is no moment when it exists.

**The order of the text is not the order of the work.** A cook follows the recipe from top to bottom. The database may start from the end: if the final query wants only the Blue route, it takes that filter down to the reading of the table and never adds up the Green one.

**A forgotten bowl is still work.** If nobody uses the sauce, someone made it for nothing. In a database, a step that nobody mentions can be removed without changing the result, and so can one that only that step depended on [@elhelw2015, p. 1710-1711]. The exception is steps that modify data, which run to the end even if nobody reads them [@pgwith].

**Leftovers go in the fridge.** Those of a CTE do not. The next statement starts with an empty worktop, as the "break it" part showed.

# preveja
## What has been measured about people and steps
The statement "a CTE makes the query more readable" is in manuals, in style guides and in the short part of this lesson. What evidence is there?

We looked for an experiment comparing how people read the same query with CTEs and with nested subqueries, and **found none in this search**. There are four studies around the question, and each measures something else.

**Writing in steps helped in one experiment.** Davulcu and colleagues gave 24 students two long tasks, described step by step. In one, the person used ordinary SQL. In the other, SQL in disguise: `name = (query);`, one line per step, which underneath becomes a `WITH`. With the disguise, people took 52% of the time [@davulcu2023, p. 428 and 434]. The most curious detail is in the observations: nobody used `WITH` in the ordinary SQL tasks, although the group had studied it [@davulcu2023, p. 432-433].

Read carefully what this proves. The fast version was the invented syntax, not the CTE. The tasks were chosen because they are made of steps, which favours any writing in steps. And the authors themselves point out that presenting something new creates an urge to use it [@davulcu2023, p. 435]. The study suggests that naming steps helps people to *write* long queries. About *reading*, it says nothing.

**A more procedural language has won before.** In 1981, Welty and Stemple compared SQL with a language in which the query is written as a sequence of operations. On difficult questions, those who used the sequential language wrote better answers [@welty1981].

**The syntax of `WITH` gets in beginners' way.** Neumann and Leis examined 130,998 queries typed into a website used mainly by students. In the whole set, 38% gave an error. Among those containing `WITH`, only 45% were correct, that is, 55% were not [@neumann2024, p. 1-2 of the PDF]. The comparison needs care: whoever uses `WITH` is probably attempting something harder. The errors they list are about punctuation: no comma between steps, a comma after the last one, `WITH` repeated, missing brackets.

**Nested queries seem difficult to students.** In an opinion survey in Obaido's thesis, in South Africa, with 161 students, 96.3% agreed that nested queries are difficult [@obaido2022, p. 107]. That is perception, not performance.

Put the pieces together and the recommendation survives on other grounds. There is some evidence that thinking in steps helps people write. There is certainty that the construction is common: in one week of queries from reporting tools on a commercial cloud, 25% used CTEs [@szlang2025, p. 5128]. That it helps reading is a reasonable belief, widely shared, waiting for an experiment. The "now you" part proposes one.

## Three predictions that often fail
**The name may hide a table.** What does the query below count?

```sql rodar
CREATE TABLE trips (route VARCHAR, passengers INTEGER);
INSERT INTO trips VALUES ('Blue', 30), ('Blue', 20),
  ('Green', 40), ('Green', 45), ('Pink', 10), ('Pink', 15);

WITH trips AS (
    SELECT * FROM trips WHERE passengers >= 20
)
SELECT count(*) AS line_count FROM trips;
```

Inside the brackets, `trips` is the table, because the step does not exist yet. Outside them, it is the step. The answer is 4. The query is valid, and someone who reads only the last line counts 6. It works as in any language where a local name covers a global one, and the repair is the same: don't reuse the name. `full_trips` costs five letters.

**The step promises no order.** An `ORDER BY` inside the CTE does not oblige the final query to return the rows in that order. A step is a table, and a table has no order. The last `SELECT` does the sorting, as the lesson has already said, and the apparent exception is `ORDER BY` with `LIMIT`, where the order chooses *which* rows go in.

**The step may be worked out more than once.** Here the two pictures from the first part separate. Draw a random number in a step and use it twice. Do the two uses see the same number?

::: experimento Definition or result?
Predict `true` or `false` for each query. The second asks the database not to store the step.
```sql rodar
WITH draw AS (SELECT random() AS r)
SELECT a.r = b.r AS same_number FROM draw AS a, draw AS b;

WITH draw AS NOT MATERIALIZED (SELECT random() AS r)
SELECT a.r = b.r AS same_number FROM draw AS a, draw AS b;
```
:::

The first answers `true`: the step was worked out once, and both uses read the result. The second answers `false`: the definition was copied, and each copy drew its own. The two extra words, `NOT MATERIALIZED`, look like a performance setting and changed the **answer**. The DuckDB documentation lists the presence of a volatile function among the reasons not to inline a step on its own initiative [@duckwith], and PostgreSQL's also inlines only queries without functions of that kind [@pgwith]. An explicit order overrode the protection.

# rodar
## Store or inline: the sum the database does
Faced with a step used $n$ times, the database has two routes. **Inline**: copy the definition into each use and let each copy adapt to the place where it landed. **Materialise**: work it out once, store it and read it $n$ times.

::: teorema Break-even point
Let $C$ be the cost of working out the step, $W$ that of writing the result and $L$ that of reading it, with $L < C$. If every use needs the whole step, materialising is cheaper exactly when
$$ n > \frac{C + W}{C - L} $$
:::
::: demonstracao
Inlining costs $nC$. Materialising costs $C + W + nL$. The inequality $C + W + nL < nC$ is equivalent to $C + W < n(C - L)$, and $C - L$ is positive.
:::

```svg alt="Chart of cost by number of uses. Inlining starts at zero and rises 40 per use; storing starts at 100 and rises 20 per use. The lines cross at 5 uses, at a cost of 200" legenda="Working it out costs 40, writing 60 and reading 20, invented values. To the left of the yellow dot, copying is cheaper; to the right, working it out once and rereading."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M56 238H380" stroke="#33445a"/><text x="48" y="243" fill="#a9b7c6" font-size="15" text-anchor="end">0</text><path d="M56 178H380" stroke="#33445a"/><text x="48" y="183" fill="#a9b7c6" font-size="15" text-anchor="end">100</text><path d="M56 118H380" stroke="#33445a"/><text x="48" y="123" fill="#a9b7c6" font-size="15" text-anchor="end">200</text><path d="M56 58H380" stroke="#33445a"/><text x="48" y="63" fill="#a9b7c6" font-size="15" text-anchor="end">300</text><path d="M56 238.0L344 46" stroke="#fb8b8b" stroke-width="3"/><path d="M56 178L373 72" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><circle cx="236" cy="118" r="7" fill="#facc15"/><text x="221.6" y="81" fill="#fb8b8b" font-size="16" text-anchor="end" font-weight="700">inline</text><text x="99.19999999999999" y="142" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">store</text><text x="246.79999999999998" y="148" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">level at 5 uses</text><text x="92" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">1</text><text x="128" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">2</text><text x="164" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">3</text><text x="200" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">4</text><text x="236" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">5</text><text x="272" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">6</text><text x="308" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">7</text><text x="344" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">8</text><text x="210" y="280" fill="#a9b7c6" font-size="15" text-anchor="middle">number of uses of the step</text><text x="8" y="22" fill="#a9b7c6" font-size="15" text-anchor="start">cost</text></svg>
```

The right-hand side is always greater than 1, so materialising a step used only once never pays in this model. El-Helw and colleagues adopt that as a fixed rule in the planner they describe: a step with one use is always inlined [@elhelw2015, p. 1710]. If the result is small and expensive to work out, such as a grouping of millions of rows into a hundred, $W$ and $L$ are almost nil, and two uses already pay for the writing.

The hypothesis "every use needs the whole step" is the one that fails in practice. If one of the uses filters, the inlined copy can work out only its own piece. With $C_i$ for the cost of the copy adapted to use $i$, the comparison becomes one between $\sum_i C_i$ and $C + W + nL$. One of the $C_i$ may be a thousand times smaller than $C$.

## The same result with different amounts of work
You can see the two strategies in the plan. The program builds 10,000 trips on 100 bus routes, numbered from 0 to 99, and asks DuckDB how many trips each strategy added up.

::: experimento Count trips added instead of seconds
The step adds up the passengers per bus route. The four endings filter in different ways. Predict the most economical case and the most expensive one.
```python rodar
import json

import duckdb

db = duckdb.connect()
db.execute("SET threads = 1")
db.execute("""CREATE TABLE trips AS
SELECT i % 100 AS route, i % 7 AS passengers
FROM range(10000) AS t(i)""")


def added(query):
    text = db.execute("EXPLAIN (ANALYZE, FORMAT JSON) " + query).fetchone()[1]
    queue, total, stored = json.loads(text)["operator"], 0, False
    while queue:
        node = queue.pop()
        queue += node.get("children", [])
        stored |= node["name"] == "CTE"
        if "HASH_GROUP_BY" in node["name"]:
            total += node["children"][0]["intermediate_rows"]
    return total, "stored" if stored else "inlined"


step = """WITH totals AS {} (SELECT route,
  sum(passengers) AS total FROM trips GROUP BY route) """
pair = """SELECT count(*) FROM totals AS a
JOIN totals AS b ON a.total > b.total"""
endings = {
    "one use, filtered": "SELECT total FROM totals WHERE route = 5",
    "two uses, no filter": pair,
    "two uses, one filter": pair + " WHERE b.route = 5",
    "two uses, two filters": pair + " WHERE b.route = 5 AND a.route = 7",
}
for name, ending in endings.items():
    for mode in ("", "MATERIALIZED", "NOT MATERIALIZED"):
        rows, way = added(step.format(mode) + ending)
        print(f"{name:21} {mode or 'free':16} {way:7} {rows:>6}")
```
:::

Read the right-hand column by groups.

**One use.** The database inlined the step and took the filter `route = 5` *through* the grouping, down to the reading: a hundred trips added instead of ten thousand. That is correct because the filter uses the `GROUP BY` column, and a whole group passes or does not.

**Two uses without a filter.** This is the case of the theorem: storing adds each trip once, and two copies would add twice as many. The last line of the group is a surprise. We said not to store, and the plan stored. After copying the definition, the planner found two identical fragments and gathered them into a step it created itself. This elimination of repeated fragments exists in other systems and works even in queries with no `WITH` at all [@elhelw2015, p. 1712-1713].

**Two uses, one filtered.** The copies are no longer equal, and `NOT MATERIALIZED` does what it says. The filtered copy costs almost nothing, so inlining loses by little. If the stored copy were expensive to write, inlining would win.

**Two uses, two filters.** Here DuckDB stored the step and still added only 200 trips. It joined the two filters with an "or", took `route = 5 OR route = 7` inside the step and applied each filter again on the way out. This is the technique El-Helw and colleagues describe for storing without needless work [@elhelw2015, p. 1710]. The PostgreSQL 19 manual warns that this does not happen there: a step with several uses is worked out as it was written [@pgwith].

The experiment also shows why it is unwise to learn the manual's rule by heart. The DuckDB 2.0 documentation gives, among the conditions for inlining, that the step should perform no grouped aggregation [@duckwith]. In our first case it did, and it was inlined. The plan shows what happened; the manual describes the intention. The lesson [aula:indice] teaches how to read the plan calmly.

## How much this weighs in a large system
El-Helw and colleagues measured the effect on a distributed database of eight machines, with 5 terabytes and the 48 queries of a standard test that contain CTEs. Their planner, which decides case by case, took 43% less total time than the previous one, which always inlined [@elhelw2015, p. 1714]. In the 34 queries where the choice made a difference, always inlining was on average 44% worse, and four times worse in the extreme case. But never inlining has its failure too: in two queries, whose step shrank to a few hundred rows after the filter, not inlining doubled the time [@elhelw2015, p. 1715].

These are a manufacturer's numbers, about its own product, on a synthetic test. The authors say they did not compare with other databases and that some queries got worse, because of errors in the estimates [@elhelw2015, p. 1714]. What you can keep is the shape of the result: **neither of the two fixed rules always wins**.

There is also a third route, which avoids both the copy and the writing. Bruno and colleagues show, for Amazon Athena, that certain queries with two uses of the same step can be **fused** into a single pass. Their main example is well known: working out a total per group and joining it back to compare each row with the group's average. A window function does the same reading the data once, and the change cut the latency of that query by 48% [@bruno2022, p. 2 of the PDF]. If you know the lesson [aula:janela] you can make the change by hand, and the text gets shorter as well.

## The advice ages faster than the syntax
In 2015, El-Helw and colleagues described PostgreSQL as a database that treats the CTE as a means of **isolating** part of the query: worked out separately, receiving no filters from outside [@elhelw2015, p. 1706]. Many people used that on purpose, as a barrier against bad choices by the planner. The manual for version 19 describes another rule [@pgwith]:

| Situation | PostgreSQL 19 | DuckDB 2.0 |
|---|---|---|
| One use, no volatile function | inlines | inlines, with exceptions |
| Two uses or more | stores | stores |
| `AS MATERIALIZED` | stores | stores |
| `AS NOT MATERIALIZED` | inlines | inlines, and may merge equal copies |
| Step that modifies data | runs once, to the end | recommends `MATERIALIZED` |

The two documents agree today, and that may change. The lesson for anyone who reads articles and hears advice is to ask *which database and which version*. "CTEs are slow" was a good warning on one database, at one time. "CTEs are free" is the wrong sentence of the moment.

And one piece of writing advice that does not age: use the words `MATERIALIZED` and `NOT MATERIALIZED` only after seeing the plan, with a comment that says why. They freeze a decision that depended on the volume of the data, and the volume changes.

# linhas
## Swapping a name for its definition is an equality, under a hypothesis
The definition by substitution promises that storing and inlining give the same answer. The random draw in the previous part broke the promise. Here is the condition.

::: teorema Storing and inlining coincide
Let $q$ be a **deterministic** query: evaluated twice on the same data, it returns the same table. Then, in a statement that reads a single state of the database and does not change it, evaluating $q$ once and reading the result $n$ times gives the same as evaluating $q$ in each of the $n$ uses.
:::
::: demonstracao
All the uses occur on the same state. By hypothesis, each evaluation of $q$ returns the same table $T$. In the first mode, the final query receives $T$ in the $n$ places, because it reads the stored copy. In the second, it receives $T$ in the $n$ places, because each evaluation produces it. The final query has the same inputs in both modes. For several steps, apply the argument to one at a time, in the order in which they appear.
:::

Each word of the hypothesis has its own way of failing:
- **Volatile functions.** `random()`, identifier generators and sequence counters.
- **`LIMIT` without a complete order.** `SELECT * FROM trips LIMIT 10` is not deterministic: any group of ten rows obeys the request. Used twice and inlined, it may deliver two groups. Put a key that breaks ties in the `ORDER BY`.
- **Floating-point sums.** The order of the terms changes the last digits, and in parallel execution the order varies. Two calculations of the same total may differ in the last place, and comparing them with `=` fails. Use a decimal type.

The same equivalence serves as a testing instrument. Niu and colleagues wrote the same step as a view, as a CTE and as a temporary table, compared the answers and, where they differed, found a defect in the database. There were 64 defects in four well-known systems, 63 confirmed by the people who maintain them [@niu2026, p. 1]. Changing the wording and comparing is within reach of anyone who distrusts a result.

## Steps that modify data are not views
In PostgreSQL and, since version 2.0, in DuckDB, a step can be an `INSERT`, `UPDATE` or `DELETE` that returns the affected rows. It is useful for moving rows from one table to another in a single statement. And it is where the picture of a recipe, one thing after another, misleads most.

In PostgreSQL, all the parts of the statement see the same snapshot of the database, taken at the start. If a step raises the prices and the final query reads the **table**, it sees the old prices. To see the new ones, it has to read what the step **returned** [@pgwith]. Let us see DuckDB.

```sql rodar
CREATE TABLE products AS SELECT * FROM
  (VALUES (1, 10), (2, 20)) AS t(id, price);

WITH updated AS (
    UPDATE products SET price = price * 2 RETURNING *
)
SELECT (SELECT sum(price) FROM updated) AS from_the_step,
       (SELECT sum(price) FROM products) AS from_the_table;
```

In version 2.0.1, both routes gave 60. From what the PostgreSQL manual describes, there the second column would be 30. The same text, two databases, two numbers, no error. The recommendation holds in both: in a statement with a step that modifies data, **read only what it returns**, and never the table it touched.

## Choosing what to store is a hard problem
With one step, the decision is the break-even inequality. With $k$ steps that use one another, there are $2^k$ combinations, and the decision about one changes the sums for the others. The program below tries them all for three steps in sequence. The costs are invented for the lesson.

::: experimento Storing one step changes the value of storing another
The final query uses `ranking` twice, `summary` once and `clean` once. The step `clean` is large: writing it costs 80 and reading it costs 40. Which of the eight options wins?
```python rodar
from itertools import combinations

work = {"clean": 100, "summary": 40, "ranking": 5}
uses = {"clean": [], "summary": ["clean"], "ranking": ["summary"]}
final = ["ranking", "ranking", "summary", "clean"]
write = {"clean": 80, "summary": 6, "ranking": 6}
read = {"clean": 40, "summary": 2, "ranking": 2}


def cost(stored):
    def get(s):
        return read[s] if s in stored else make(s)

    def make(s):
        return work[s] + sum(get(u) for u in uses[s])

    setup = sum(make(s) + write[s] for s in stored)
    return setup + sum(get(s) for s in final)


options = [g for n in range(4) for g in combinations(work, n)]
for g in sorted(options, key=cost):
    print(f"{cost(g):>4}  store: {', '.join(g) or 'nothing'}")
```
:::

On its own, storing `clean` looks like a good deal: it brings the cost down from 530 to 470. But once `summary` is stored, storing `clean` makes the bill *worse*, from 262 to 322, because hardly anyone needs it any more. The benefit of a step depends on what has already been stored. Someone deciding step by step, without going back, may stop at a bad combination.

The problem has a name, **multi-query optimisation**, and a long literature. Roy and colleagues recall that the search space grows doubly exponentially with the size of the queries, and that for this reason the technique was considered impractical. Their proposal is greedy: store first the step that saves most, work out the benefits again and repeat [@roy1999, p. 1-2]. They also note that the best joint plan may use, for one of the queries, a plan that would not be the best on its own, only to create a part in common [@roy1999, p. 2].

Zhou and colleagues attacked another part: discovering by itself the *similar* fragments, and not only the equal ones, and building a step that covers them all [@zhou2007]. The subject is alive. In 2026, Bruno, Galindo-Legaria and Joshi still describe as limited the ability of planners to reuse almost identical fragments, which are born of queries written bit by bit and of partial reuse through `WITH` [@bruno2026, p. 623]. For whoever writes, the consequence is direct: two steps that differ by a filter may be worked out twice. One wider step, with the filter in the uses, helps the database to notice.

## Why the database may freeze waiting for itself
A stored step creates one producer and several consumers inside the same plan. In parallel execution, that opens the door to a **deadlock**. El-Helw and colleagues give the example of a join that asks first for the rows on the left side. If the left side only reads the step, and the step is hung on the right side to be worked out there, the left waits for the right, and the right starts only when the left finishes. There is a worse case, which depends on the data: if a filter returns nothing, the database skips the other side of the join, and with it the working out of the step that a third place is going to read [@elhelw2015, p. 1708].

Their solution is an operator that obliges the step to finish before the rest begins. It costs a little parallelism and buys the guarantee. It is the same trade that appears in any system with queues, and a good example of how "work it out once and store it" hides engineering decisions.

## What no query without recursion can answer
The question "from which cities can you reach which others, with any number of stops" seems to ask for only one more join. It asks for infinitely many. It is worth understanding why, because the argument says where the ordinary CTE ends and the recursive one begins.

::: teorema A fixed number of joins does not reach every distance
No query made of selections by equality, projections, joins and unions, with or without CTEs and without recursion, returns on every graph exactly the pairs $(a, b)$ with a path from $a$ to $b$.
:::
::: demonstracao
Substitute the CTEs. What is left is a union of queries, and in each one the table of links is mentioned a fixed number of times. Let $k$ be the largest of those numbers. Each row of the answer is born of a choice of at most $k$ links.

Take a graph that is a line of $k + 1$ links, from $a$ to $b$. If the query is right, it returns $(a, b)$ using at most $k$ links. At least one is left unused. Delete it. The links used are still there, and the query has no way of noticing the absence, because it only combines rows that exist. It still returns $(a, b)$. But the path has been cut, and the answer is wrong.
:::

The theorem does not rule out an answer for each size. Doubling the distance at each step lets $k$ CTEs reach distance $2^k$, and the names are what stop the text from exploding.

```python rodar
import duckdb

db = duckdb.connect()
db.execute("""CREATE TABLE links AS
SELECT i AS source, i + 1 AS target FROM range(20) AS t(i)""")
for steps in range(6):
    text = "WITH c0 AS (SELECT * FROM links)"
    for i in range(1, steps + 1):
        text += f""", c{i} AS (SELECT * FROM c{i - 1} UNION
  SELECT a.source, b.target FROM c{i - 1} AS a
  JOIN c{i - 1} AS b ON b.source = a.target)"""
    pairs, far = db.execute(f"""{text}
  SELECT count(*), max(target - source) FROM c{steps}""").fetchone()
    print(f"{steps} steps: {pairs:>3} pairs, up to {far:>2}")
```

With five steps, a line of 20 links is solved, with its 210 pairs. One of 33 would not be. To use this device you need to know the size before you write, and recursion is what spares you from knowing.

The argument of the deleted link holds only for queries that combine rows. SQL has more: it negates, groups, counts and does arithmetic. With that, it answers questions that pure relational algebra does not, such as comparing the sizes of two tables. Might some trick with `COUNT` and arithmetic decide whether there is a path? Libkin observed that the general belief that there is none was, for a long time, cited with proofs that dealt only with pure algebra [@libkin2003, p. 3 of the PDF]. The proof for SQL with aggregation came through another idea, that a query is short-sighted.

::: definicao Local query
The **radius** of sight of a query on graphs is a number $r$ such that the answer for a pair $(a, b)$ depends only on the drawing of the graph up to distance $r$ from $a$ and from $b$, without telling equal drawings apart. Distance counts links without looking at the direction of the arrows. A query is **local** if it has one radius that serves for all graphs.
:::

Libkin proves that every graph query in an algebra that models basic SQL, with grouping and any aggregate and arithmetic functions, is local, provided the identifiers of the nodes can only be compared for equality [@libkin2003, p. 9 and 13 of the PDF]. What is missing for the conclusion fits in a paragraph.

::: teorema Having a path is not a local question
There is no radius that serves to decide, on every graph, whether there is a path from one node to another.
:::
::: demonstracao
Suppose $r$ serves. Take a long line, with all the arrows pointing right, and two nodes: $a$ and, further on, $b$, separated by at least $2r + 2$ links and both more than $r$ from the ends. Up to distance $r$, what you see around $a$ is a stretch of line with $r$ nodes on each side. Around $b$ you see the same thing. The two stretches do not touch.

So the drawing seen from the pair $(a, b)$ is equal to the one seen from $(b, a)$: swap one stretch for the other. The query has to give the same answer for both pairs. But there is a path from $a$ to $b$, and none from $b$ to $a$.
:::

```svg alt="A line of nodes with arrows to the right. Two dashed stretches, around a and around b, show identical drawings and do not touch" legenda="A short-sighted query sees only inside the dashed areas. As the two are equal, it cannot tell which comes first."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><path d="M10 96H388" stroke="#a9b7c6" stroke-width="2"/><rect x="38" y="62" width="132" height="68" rx="14" fill="#17202c" stroke="#6aaeff" stroke-width="2" stroke-dasharray="7 5"/><path d="M38 96H170" stroke="#a9b7c6" stroke-width="2"/><text x="104" y="52" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">what a sees</text><rect x="230" y="62" width="132" height="68" rx="14" fill="#17202c" stroke="#c084fc" stroke-width="2" stroke-dasharray="7 5"/><path d="M230 96H362" stroke="#a9b7c6" stroke-width="2"/><text x="296" y="52" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">what b sees</text><circle cx="8" cy="96" r="5" fill="#e6edf3"/><path d="M23 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="40" cy="96" r="5" fill="#e6edf3"/><path d="M55 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="72" cy="96" r="5" fill="#e6edf3"/><path d="M87 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="104" cy="96" r="8" fill="#6aaeff"/><path d="M119 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="136" cy="96" r="5" fill="#e6edf3"/><path d="M151 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="168" cy="96" r="5" fill="#e6edf3"/><path d="M183 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="200" cy="96" r="5" fill="#e6edf3"/><path d="M215 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="232" cy="96" r="5" fill="#e6edf3"/><path d="M247 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="264" cy="96" r="5" fill="#e6edf3"/><path d="M279 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="296" cy="96" r="8" fill="#c084fc"/><path d="M311 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="328" cy="96" r="5" fill="#e6edf3"/><path d="M343 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="360" cy="96" r="5" fill="#e6edf3"/><path d="M375 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="392" cy="96" r="5" fill="#e6edf3"/><text x="104" y="122" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">a</text><text x="296" y="122" fill="#c084fc" font-size="16" text-anchor="middle" font-weight="700">b</text><text x="200" y="168" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">radius 2: the two drawings are equal</text><text x="200" y="192" fill="#facc15" font-size="15" text-anchor="middle">there is a path from a to b, not from b to a</text></svg>
```

Put the two parts together and it is proved that SQL without recursion, under these conditions, does not decide whether there is a path, whatever aggregate you use. The condition matters, and Libkin insists on it. If the identifiers can also be compared with $<$, as in any real database, the proof stops being valid. Showing that SQL remains incapable would separate complexity classes that nobody knew how to separate [@libkin2003, p. 25-27 of the PDF]. And with arithmetic on fractions and unlimited numeric functions, every computable query becomes expressible, at the price of encoding the whole database in a number with thousands of digits [@libkin2003, p. 28-29 of the PDF]. The honest sentence is: without recursion, *no query is known* of fixed size and reasonable use that answers, and there is a proof that none exists when the identifiers have no order.

## The iteration in `WITH RECURSIVE` is a loop with a short memory
Now the second construction. Hirn and Grust describe the execution as a loop, the same as in the manuals [@hirn2023, p. 1-2]:
1. Run the initial query. Put the rows in the result and in a **working table**.
2. Run the recursive step reading *only* the working table.
3. Put the new rows in the result. They become the new working table.
4. Repeat until the working table is empty.

With `UNION`, rows that have already appeared are thrown away. With `UNION ALL`, they are not. That decides whether the loop ends.

::: teorema When the iteration stops
If the recursive step returns only values that already exist in a finite set $D$, and the step has $c$ columns, the version with `UNION` stops after at most $|D|^c$ rounds that produce any row.
:::
::: demonstracao
Every possible row is a sequence of $c$ values from $D$, and there are $|D|^c$ of them. With `UNION`, each round that does not empty the working table adds at least one unseen row to the result. An unseen row can be added only once. So the number of productive rounds does not exceed the number of possible rows.
:::

The hypothesis about $D$ is often broken without anyone noticing. A column `distance + 1` creates new values on every round. The PostgreSQL manual warns: with a depth column, swapping `UNION ALL` for `UNION` does not interrupt the loop in a graph with a cycle [@pgwith].

::: experimento A walk on a map with a way back
The links go from A to B, from B to C, from C back to A and from C to D. The first query ends. The second ends only because we limited the steps.
```sql rodar
CREATE TABLE links AS SELECT * FROM
  (VALUES ('A', 'B'), ('B', 'C'), ('C', 'A'), ('C', 'D'))
    AS t(source, target);

WITH RECURSIVE reach(place) AS (
    SELECT 'A'
    UNION
    SELECT l.target FROM reach AS r
    JOIN links AS l ON l.source = r.place
)
SELECT string_agg(place, ' ' ORDER BY place) AS places
FROM reach;

WITH RECURSIVE walk(place, steps) AS (
    SELECT 'A', 0
    UNION ALL
    SELECT l.target, w.steps + 1 FROM walk AS w
    JOIN links AS l ON l.source = w.place WHERE w.steps < 9
)
SELECT place, count(*) AS times, min(steps) AS shortest_distance
FROM walk GROUP BY place ORDER BY place;
```
:::

The second query visits A four times and D three. With `UNION ALL`, each row is a **path**, and not a place. If the next step added up a value per place, it would add once per path: that is the defect of the lesson [aula:joindup] in other clothes. In a list of a product's components, counting paths is exactly what you want, because the same part goes into two assemblies. In an organisation chart, it is not.

::: exemplo How many bolts are in a bicycle
A bicycle has 2 wheels and 1 frame. Each wheel takes 4 bolts, and the frame takes 6. The recursive step multiplies the quantities on the way down, and the final sum gathers the paths.
```sql rodar
CREATE TABLE assembly AS SELECT * FROM
  (VALUES ('bicycle', 'wheel', 2), ('bicycle', 'frame', 1),
    ('wheel', 'bolt', 4), ('frame', 'bolt', 6))
    AS t(item, part, quantity);

WITH RECURSIVE inside(part, quantity) AS (
    SELECT part, quantity FROM assembly WHERE item = 'bicycle'
    UNION ALL
    SELECT m.part, d.quantity * m.quantity
    FROM inside AS d JOIN assembly AS m ON m.item = d.part
)
SELECT part, count(*) AS paths, sum(quantity) AS total
FROM inside GROUP BY part ORDER BY part;
```
That is $2 \cdot 4 + 1 \cdot 6 = 14$ bolts, by two paths. Swapping in `UNION` would be a mistake waiting for a coincidence: if the two paths gave the same quantity, one of them would vanish.
:::

## Why the standard distrusts aggregation inside the recursion
The sum in the example is **outside** the recursion, and not as a matter of style. Several databases refuse `GROUP BY` or `NOT EXISTS` on the step inside the recursive step. The reason is what "result" means when something is defined in terms of itself.

See the step as the solution of an equation, $T = F(T)$: the set that, passed through the calculation, gives itself back. An equation may have several solutions or none. When $F$ is **monotone**, that is, when more rows going in never take rows away from what comes out, there is a solution that is the smallest of all, and the loop finds it.

::: teorema The smallest solution, found from the bottom up
Let $F$ be a monotone function on the subsets of a finite set of rows. The sequence $N_0 = \varnothing$, $N_{i+1} = F(N_i)$ grows until it stops at a set $N$ with $F(N) = N$, and $N$ is contained in any other solution of $T = F(T)$.
:::
::: demonstracao
**It grows.** $N_0 = \varnothing \subseteq N_1$. If $N_{i-1} \subseteq N_i$, monotonicity gives $F(N_{i-1}) \subseteq F(N_i)$, that is, $N_i \subseteq N_{i+1}$. **It stops.** A growing sequence of subsets of a finite set can increase only a finite number of times; when $N_{i+1} = N_i$, we have $F(N_i) = N_i$. **It is the smallest.** Let $S = F(S)$. Then $N_0 = \varnothing \subseteq S$ and, if $N_i \subseteq S$, monotonicity gives $N_{i+1} = F(N_i) \subseteq F(S) = S$. So $N \subseteq S$.
:::

Without monotonicity, the guarantee is gone. The rule "a row is in $T$ if it is not in $T$" corresponds to $F(T) = D \setminus T$, which has no solution at all. The loop would keep switching between everything and nothing. Aggregations break monotonicity too: when a new row arrives, the old count stops being valid and would have to be withdrawn.

Hirn and Grust see in this requirement the origin of the writing restrictions that make recursion in SQL painful, and propose abandoning the reading as an equation and taking the loop as the definition [@hirn2023, p. 1]. It is a real trade: you gain freedom and lose the certainty that the result does not depend on the order of the rounds. The safe way out, accepted by all seven databases in a recent survey, is **stratified aggregation**: finish the recursion in one step and aggregate in the next [@herlihy2025, p. 5:5], as we did with the bolts.

## How far recursion reaches
The smallest solution is also a yardstick. If the step returns only values that are already in the database, the stopping theorem says there are at most $|D|^c$ rounds, and each round is an ordinary query. The total work is a polynomial in the size of the data: it may be large, and it never explodes like $2^n$.

The most beautiful result in the area says that the converse holds too. Immerman and, independently, Vardi showed in the early 1980s that relational calculus with a least fixed point operator, on data with a total order, expresses *exactly* the queries that can be answered in polynomial time [@immerman1986, p. 1-2 of the PDF; @green2013, p. 126]. On one side there is a definition from logic, with no clock and no memory. On the other, a measure of machine time. They are the same set of questions.

The order is indispensable. Without it, the fixed point cannot decide whether a table has an even number of rows [@immerman1986, p. 5 of the PDF]. In SQL that sounds absurd, because `count(*) % 2` answers. The point is that SQL comes with counting and order built in, and the languages of the theory do not. It helps to keep the controls apart:

| Language | Reaches | Does not reach |
|---|---|---|
| Joins and unions, without recursion | paths up to a fixed length | "is there a path?" |
| SQL with aggregation, without recursion, identifiers without order | comparing counts, averages | "is there a path?" |
| Fixed point, without order | "is there a path?" | parity |
| Fixed point, with order | every polynomial-time problem | what needs more than polynomial time |
| `WITH RECURSIVE` that creates new values | any computation | a guarantee that it ends |

The last row explains an apparent contradiction. We read that recursive SQL can perform any computation and also that recursion with `UNION` always ends. Both hold, for different uses. While the step only copies values, the universe is finite and stopping is guaranteed. When it works out `n + 1` or concatenates text, the universe is infinite, and with full power comes the loop that may never end. If your recursion does not need to create values, don't create them: that is the difference between the last two rows.

::: lema Linear recursion is a walk
Consider a recursive step with `UNION` in which the step appears once in its own body, with no aggregation or negation on it. Build a graph whose nodes are all the possible rows, with an arrow from $t$ to $u$ when the body, applied to row $t$ alone, returns $u$. The result is the set of nodes that can be reached from the rows of the initial query.
:::
::: demonstracao
Since the step appears once, each new row is born of a single row from the previous round, combined with ordinary tables. Going back from parent to parent you reach an initial row, and that is a path in the graph. In the other direction, if there is a path of $i$ arrows, the row at its end is produced by round $i$, by induction on $i$. `UNION` only avoids repeating nodes already visited.
:::

So "is there a path?" is not *one* use of linear recursion. It is the only one, seen at the scale of rows. The question that ordinary SQL does not answer is exactly the one that the standard's `WITH RECURSIVE` adds. Whatever depends on splicing two recursive results lies beyond: a move to linear form exists only for restricted classes of queries [@shaikhha2026, p. 1].

Immerman also proved that a single application of the fixed point is sufficient for everything that several interleaved applications express [@immerman1986, p. 1-2 of the PDF]. There is a modest version of this within reach of anyone who writes SQL. Most databases refuse two steps that mention each other [@shaikhha2026, p. 1], and the way out is to merge them into one, with a column that says which of the two the row belongs to.

::: exemplo Two mutual recursions in one
We want the places reached from A in an even number of steps and those reached in an odd number. "Even" depends on "odd", and vice versa.
```sql rodar
CREATE TABLE links AS SELECT * FROM
  (VALUES ('A', 'B'), ('B', 'C'), ('C', 'A'), ('C', 'D'))
    AS t(source, target);

WITH RECURSIVE arrives(kind, place) AS (
    SELECT 'even', 'A'
    UNION
    SELECT CASE a.kind WHEN 'even' THEN 'odd' ELSE 'even' END,
           l.target
    FROM arrives AS a JOIN links AS l ON l.source = a.place
)
SELECT kind, string_agg(place, ' ' ORDER BY place) AS places
FROM arrives GROUP BY kind ORDER BY kind;
```
The loop A-B-C-A has three steps, so going round it once changes parity, and every place appears in both lists. There are two kinds and four places, so at most eight rows: the loop stops.
:::

## The short memory is right only for linear steps
The recursive step reads only the rows of the previous round. Why does that lose nothing?

::: teorema The working table is sufficient for linear steps
Let $P$ be the recursive step, seen as a function of sets, with $P(A \cup B) = P(A) \cup P(B)$. Let $N_0 = q$ and $N_{i+1} = q \cup P(N_i)$ be the calculation that rereads **everything** on each round. Let $U_0 = \Delta_0 = q$, with $\Delta_{i+1} = P(\Delta_i) \setminus U_i$ and $U_{i+1} = U_i \cup \Delta_{i+1}$, be the calculation that reads only the working table. Then $U_i = N_i$ for every $i$.
:::
::: demonstracao
By induction, with the hypothesis $U_i = N_i$ and $U_{i-1} = N_{i-1}$. Since $U_i = U_{i-1} \cup \Delta_i$, the property of $P$ gives $P(N_i) = P(N_{i-1}) \cup P(\Delta_i)$. Then $N_{i+1} = q \cup P(N_{i-1}) \cup P(\Delta_i) = N_i \cup P(\Delta_i)$. On the other side, $U_{i+1} = U_i \cup (P(\Delta_i) \setminus U_i) = U_i \cup P(\Delta_i)$, which is the same thing. For $i = 0$, $N_1 = q \cup P(q)$ and $U_1 = q \cup P(q)$.
:::

The property used holds when the step appears **once** in the recursive part, in a join with ordinary tables. If it appears twice, $P(A \cup B)$ includes matches with one side in $A$ and the other in $B$, which are neither in $P(A)$ nor in $P(B)$. Those matches are what is lost.

::: experimento Eleven paths where there are fifteen
Five links in a line: A-B-C-D-E-F. That makes fifteen "from, to" pairs. The second query tries to be clever and splices paths already found with one another, to get there in fewer rounds.
```sql rodar
CREATE TABLE links AS SELECT * FROM (VALUES ('A', 'B'),
  ('B', 'C'), ('C', 'D'), ('D', 'E'), ('E', 'F'))
    AS t(source, target);

WITH RECURSIVE c(source, target) AS (
    SELECT * FROM links
    UNION
    SELECT c.source, l.target
    FROM c JOIN links AS l ON l.source = c.target
)
SELECT count(*) AS one_at_a_time FROM c;

WITH RECURSIVE c(source, target) AS (
    SELECT * FROM links
    UNION
    SELECT x.source, y.target
    FROM c AS x JOIN c AS y ON y.source = x.target
)
SELECT count(*) AS splicing FROM c;

WITH RECURSIVE c(source, target) AS (
    SELECT * FROM links
    UNION
    SELECT x.source, y.target FROM c AS x
    JOIN recurring.c AS y ON y.source = x.target
)
SELECT count(*) AS with_memory FROM c;
```
:::

```svg alt="Triangular table of the fifteen pairs in the line from A to F, with the distance of each. Those at distance 1, 2 and 4 were found; those at distance 3 and 5 were lost" legenda="Each cell is a pair, and the number is the distance. Only powers of 2 appear, because each round splices only what the previous round has newly found."
<svg viewBox="0 0 400 308" font-family="system-ui"><rect width="400" height="308" fill="#0f1419"/><text x="200" y="22" fill="#a9b7c6" font-size="15" text-anchor="middle">to</text><text x="14" y="166" fill="#a9b7c6" font-size="15" text-anchor="start">from</text><text x="129" y="50" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">B</text><text x="171" y="50" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">C</text><text x="213" y="50" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">D</text><text x="255" y="50" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">E</text><text x="297" y="50" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">F</text><text x="92" y="87" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">A</text><rect x="110" y="62" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="129" y="87" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">1</text><rect x="152" y="62" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="171" y="87" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2</text><rect x="194" y="62" width="38" height="38" rx="6" fill="#3a1d22" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="213" y="87" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">3</text><rect x="236" y="62" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="255" y="87" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">4</text><rect x="278" y="62" width="38" height="38" rx="6" fill="#3a1d22" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="297" y="87" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">5</text><text x="92" y="129" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">B</text><rect x="152" y="104" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="171" y="129" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">1</text><rect x="194" y="104" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="213" y="129" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2</text><rect x="236" y="104" width="38" height="38" rx="6" fill="#3a1d22" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="255" y="129" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">3</text><rect x="278" y="104" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="297" y="129" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">4</text><text x="92" y="171" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">C</text><rect x="194" y="146" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="213" y="171" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">1</text><rect x="236" y="146" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="255" y="171" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2</text><rect x="278" y="146" width="38" height="38" rx="6" fill="#3a1d22" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="297" y="171" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">3</text><text x="92" y="213" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">D</text><rect x="236" y="188" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="255" y="213" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">1</text><rect x="278" y="188" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="297" y="213" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2</text><text x="92" y="255" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">E</text><rect x="278" y="230" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="297" y="255" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">1</text><text x="70" y="296" fill="#34d399" font-size="15" text-anchor="start">solid: found</text><text x="220" y="296" fill="#fb8b8b" font-size="15" text-anchor="start">dashed: lost</text></svg>
```

No message. The first round splices links of length 1 and finds those of length 2. The second sees only those of length 2 and finds those of 4. Those of length 3 would require splicing one of 1 with one of 2, and those of 1 have already left the working table. The third query uses `recurring.c`, a DuckDB extension that gives access to everything found so far, and recovers the fifteen.

The defect does not belong to one product. Shaikhha, Herlihy and Ngo report that DuckDB, Hyper, MonetDB and ClickHouse accept this query and silently return an incomplete result, while PostgreSQL refuses it [@shaikhha2026, p. 4]. The SQL standard admits only the linear form [@shaikhha2026, p. 1]. In a survey of seven databases, Herlihy and colleagues separate *supported* features from features merely *accepted by the syntax*, and DuckDB's non-linear recursion is in the second column [@herlihy2025, p. 5:4]. The practical rule: in the recursive part, mention the step once only.

## A filter can enter the recursion if the column does not change
In a hierarchy, you almost always want the team of *one* person. There are two ways to write it: work out everyone's teams and filter at the end, or start from that person. The results are equal; the work is not.

::: teorema Push the filter to the start
Suppose the recursive step copies column $c$ without changing it and that what it does with a row depends on that row alone. Then filtering the final result by a condition on $c$ gives the same as filtering the initial query.
:::
::: demonstracao
Each row of the result descends from an initial row by a chain of steps. Since $c$ is copied at each step, the final row has the same $c$ as the initial one, and the condition holds in one if and only if it holds in the other. Filtering at the end keeps exactly the chains that start in approved rows, and those are the ones produced when you filter at the start. The other rows do not interfere, because each step looks at one row at a time.
:::

```sql rodar
CREATE TABLE people AS
SELECT i AS id, CASE WHEN i > 0 THEN (i - 1) // 3 END AS boss
FROM range(1093) AS t(i);

WITH RECURSIVE team(top, id) AS (
    SELECT id, id FROM people
    UNION ALL
    SELECT e.top, p.id FROM team AS e
    JOIN people AS p ON p.boss = e.id
)
SELECT count(*) AS rows_created,
       count(*) FILTER (top = 4) AS for_person_4 FROM team;

WITH RECURSIVE team(top, id) AS (
    SELECT id, id FROM people WHERE id = 4
    UNION ALL
    SELECT e.top, p.id FROM team AS e
    JOIN people AS p ON p.boss = e.id
)
SELECT count(*) AS rows_created FROM team;
```

The first creates 7,108 rows to use 121. The second creates the 121. Burzańska, in a thesis at the University of Warsaw, turned this change into automatic rules and called the copied column the tree invariant. In her tests, on three databases, the rewritten queries were about ten times faster when the depth went beyond three [@burzanska2011, p. 76-82]. The tables are small and the machines are from around 2010; the factor depends on how much the filter cuts.

Don't count on the database to do this by itself. Write the filter in the initial query.

## When the column changes, work out first who matters
The previous theorem asks the step to copy the filter's column. Many useful recursions copy none. Ask who is at the same level of the hierarchy as person 400. The natural definition is: the overall boss is at the same level as herself, and two people are at the same level if their bosses are. The step changes both columns, and the filter `x = 400` cannot go in at the start, where only person 0 exists.

The way out, from the 1980s, is named like a trick: **magic sets**. Bancilhon, Maier, Sagiv and Ullman proposed rewriting the rules so that bottom-up calculation produces fewer irrelevant facts [@bancilhon1985]. The idea fits in one sentence: before working out the answer, work out *about whom* the answer is going to be asked. To know the level of 400, you will need to know that of the boss of 400, that of the boss's boss, and of nobody else. That set is a recursion too, and a small one.

::: experimento The same answer with five hundred times fewer rows
There are 1,093 people on seven levels, three reports per boss. `relevant` is the magic set. The only change in `same_level` is a join with it.
```sql rodar
CREATE TABLE people AS
SELECT i AS id, CASE WHEN i > 0 THEN (i - 1) // 3 END AS boss
FROM range(1093) AS t(i);

WITH RECURSIVE same_level(x, y) AS (
    SELECT 0, 0
    UNION ALL
    SELECT p.id, q.id FROM same_level AS n
    JOIN people AS p ON p.boss = n.x
    JOIN people AS q ON q.boss = n.y
)
SELECT count(*) AS rows_created,
       count(*) FILTER (x = 400) AS peers_of_400 FROM same_level;

WITH RECURSIVE relevant(x) AS (
    SELECT 400
    UNION
    SELECT p.boss FROM relevant AS i
    JOIN people AS p ON p.id = i.x WHERE p.boss IS NOT NULL
),
same_level(x, y) AS (
    SELECT 0, 0
    UNION ALL
    SELECT p.id, q.id FROM same_level AS n
    JOIN people AS p ON p.boss = n.x
    JOIN relevant AS i ON i.x = p.id
    JOIN people AS q ON q.boss = n.y
)
SELECT (SELECT count(*) FROM relevant) AS who_matters,
       count(*) AS rows_created,
       count(*) FILTER (x = 400) AS peers_of_400 FROM same_level;
```
:::

The first creates 597,871 pairs to use 729. The second finds the 7 people who matter and creates 1,093 pairs. We checked in the plan that DuckDB 2.0.1 does not make this change by itself: with `WHERE x = 400` at the end, the recursion still produced the 597,871 rows, and the filter came afterwards.

The general recipe uses the rule language of Datalog. A rule $H \leftarrow B_1, \dots, B_n$ reads "$H$ holds if $B_1$ to $B_n$ hold". For each fact $A$, write $m(A)$ for "someone asked about $A$", keeping only the columns known at the time of asking.

::: definicao Magic transformation
Given a program $P$ and a question $Q$, the magic program has: (1) for each rule of $P$, the rule $H \leftarrow m(H), B_1, \dots, B_n$; (2) for each $B_i$, the rule $m(B_i) \leftarrow m(H), B_1, \dots, B_{i-1}$; (3) the fact $m(Q)$. This is the simple form used by Drabent [@drabent2010, p. 3].
:::

Rule 2 says: if someone asked about $H$, and the first $i - 1$ steps worked, $B_i$ is going to be asked about. In the example, $m$ is the table `relevant`.

::: teorema The transformation does not change the answer
A fact $A$ that answers $Q$ is deduced by the magic program if and only if it is deduced by $P$.
:::
::: demonstracao
**Nothing extra.** In a deduction by the magic program, erase the facts $m(\cdot)$. The rules of type 1 become rules of $P$. What is left is a deduction in $P$.

**Nothing missing.** We show something stronger: if $P$ deduces $A$ and the magic program deduces $m(A)$, then it deduces $A$. By induction on the size of the deduction of $A$ in $P$. The last rule used was $A \leftarrow B_1, \dots, B_n$, and each $B_i$ has a smaller deduction. From $m(A)$ and rule 2 comes $m(B_1)$; by the induction hypothesis, $B_1$ follows. From $m(A)$ and $B_1$ comes $m(B_2)$, and then $B_2$. Going on in this way, all the $B_i$ come out, and rule 1 gives $A$. For the question, $m(Q)$ is given by rule 3. The proof is this lesson's; Drabent gives another, also short, which describes the magic program as the record of the questions asked by a top-down execution [@drabent2010, p. 3-4].
:::

Drabent's observation is the best way to remember the technique. An execution that starts from the question visits only what matters, and repeats work. One that starts from the data does not repeat, and visits everything. The magic set takes the visiting list of the first to the second.

The gain is not guaranteed. Working out the set and joining it on each round has a cost and, if almost everyone matters, only the cost remains. The reference text by Green and colleagues warns that a poor choice of what information to pass on, and in what order, can leave the query slower than the original [@green2013, p. 144-145]. Wassell measured both sides in a master's thesis in Cape Town: the same rewriting brought the time down from 1,025 to 206 seconds on data shaped like a tree and only from 300 to 237 on data shaped like a cylinder [@wassell1990, p. 112]. The times are from 1990. What lasts is the dependence on the shape of the data.

The technique moved from Datalog to SQL in 1990. Mumick, Pirahesh and Ramakrishnan extended it to programs with repeated rows and aggregation, which classic Datalog lacks [@mumick1990, p. 264-265], and a sister article, from the same year, reports from experiments that it is often better than the usual techniques even in queries *without* recursion [@mumick1990b]. You already know the version without recursion: joining with a list of relevant keys before grouping a large table. When you write a CTE `customers_this_month` and use it to restrict the ones that follow, you are making a magic set by hand.

Burzańska compares the two ideas in this part. Hers filters in the first round and accepts any condition; the magic one creates extra tables and joins and filters in every round; and they can be used together [@burzanska2011, p. 86]. In short: if the filter's column is copied, filter at the start. If it changes, work out who matters.

## Recursion is still being redesigned
People who write graph algorithms in SQL run into two nuisances: the result only grows, and the step forgets everything that is not in the working table. Hirn and Grust propose variants in which the result works as a dictionary, with rows replaced by key. To find the connected parts of six real graphs, the variant with a key stored one row per node, where the standard version reached more than a hundred million, and the time fell by factors from 9 to 278 [@hirn2023, p. 3-4]. Müller, in a master's thesis from the same group, adds to PostgreSQL several working tables, stacks and hash tables, to avoid the copying of rows that the short memory forces [@muller2023, p. v]. Some of these ideas reached DuckDB, with `USING KEY` and the `recurring` access of the experiment.

# quebre
## Defects that pass without a message
The mistake in the lesson, using the step in the next statement, has the virtue of failing out loud. These do not.

| Defect | What you see | How to prevent it |
|---|---|---|
| Step with the name of a table | smaller counts, with no explanation | a prefix or a name that describes the content |
| Recursion that mentions the step twice | incomplete result | one mention per step; check with a small case |
| `UNION ALL` on data with a cycle | a query that does not end | `UNION`, or keep the path travelled |
| `UNION ALL` on data with two paths | repeated totals | know whether a row is a place or a path |
| Volatile function in a step used twice | numbers that disagree with each other | store it in a temporary table |
| Reading the table that another step modified | old or new value, depending on the database | read only what `RETURNING` gives back |
| `SELECT *` in every step | columns that appear or vanish when the source changes | list the columns in the first step |
| Step that changes the grain without saying so | a total multiplied further on | comment "one row per" on each step |

The last one links this lesson to the previous one. Each step is a table, and each table has a grain. A query with six steps has six chances of changing what the row stands for. The habit that helps most costs one line per step:

```sql rodar
CREATE TABLE trips AS SELECT * FROM
  (VALUES (1, 'Blue', 30), (2, 'Blue', 20), (3, 'Green', 40))
    AS t(id, route, passengers);
CREATE TABLE notices AS SELECT * FROM
  (VALUES (1, 'delay'), (1, 'crowding'), (3, 'delay'))
    AS t(trip_id, kind);

WITH
-- one row per trip
with_notices AS (
    SELECT v.id, v.route, v.passengers,
           count(a.kind) AS notices
    FROM trips AS v
    LEFT JOIN notices AS a ON a.trip_id = v.id
    GROUP BY v.id, v.route, v.passengers
),
-- one row per bus route
by_route AS (
    SELECT route, sum(passengers) AS passengers,
           sum(notices) AS notices
    FROM with_notices GROUP BY route
)
SELECT * FROM by_route ORDER BY route;
```

The comment can be verified: `SELECT count(*), count(DISTINCT id) FROM with_notices` has to give two equal numbers. A test born of a comment is worth more than the two apart.

## The name of the step says what the query was doing in silence
Splitting into steps forces you to give each one a name. Sometimes the name reveals a rule nobody had said out loud. The music scholarship foundation, the people and the numbers in this scene are fictional.

Otília was handed a query of 140 lines, all nested, that produces the list of candidates for the panel. She was asked to make it readable. This is the core of what she wrote, with eight applications in place of 1,180:

```sql rodar
CREATE TABLE applications AS SELECT * FROM (VALUES
  (1, 'violin', true), (2, 'voice', true), (3, 'flute', false),
  (4, 'viola', true), (5, 'voice', false), (6, 'horn', true),
  (7, 'harp', false), (8, 'voice', true))
  AS t(id, instrument, has_proof);

WITH
-- one row per application that arrived in time
in_time AS (SELECT * FROM applications),
-- one row per application without proof of income
without_proof AS (
    SELECT * FROM in_time WHERE NOT has_proof
),
-- one row per application that goes to the panel
for_panel AS (
    SELECT * FROM in_time WHERE has_proof
)
SELECT (SELECT count(*) FROM in_time) AS in_time,
       (SELECT count(*) FROM without_proof) AS without_proof,
       (SELECT count(*) FROM for_panel) AS for_panel;
```

In the real data, the middle step held 212 people. The published rules do not say that a missing proof of income rules anyone out. They say the document "may be requested". Nobody had requested anything from the 212.

Otília had given the step the first name that came to her: `invalid`. She read it again and stopped. The word was a judgement, and she was the one making it.

### Three people, one condition
Valdir coordinates the scholarships. The rule is his, from 2023: "we can't ring two hundred people with two in the office, take out the incomplete ones". It was a solution for a difficult year, and nobody revoked it. Kauê wrote the original query and put the condition on line 97, without a comment, because the instruction came in a conversation. Marta chairs the panel and signs the minutes saying that it assessed "all who applied in time". She did not know.

When Otília showed the table, Valdir asked: "can't you merge that step with the one above? The query would be shorter". It would. The result would be the same, as the equality between steps proves. He was not plotting anything. He was afraid that, with a name and a number, the rule would look like a choice of his against those people, when to him it had been a shortage of staff.

| Name of the step | What it does to the reader |
|---|---|
| `invalid` | takes it as decided that the application does not count |
| `filter_2` | hides that there is a decision |
| `without_proof` | states the fact, and leaves the decision to whoever should make it |
| `removed_on_valdirs_orders` | turns a query into an accusation |

Otília kept `without_proof` and did not merge the steps. She explained to Valdir: "If I merge them, a year from now someone else finds the condition and thinks it was hidden. With the name, they can see you were short of hands". And they agreed to take the count to Marta, with two ways out.

The first was to ask the 212 for the document, with ten days to send it. The result would come out after the announced date, and the 968 complete applicants would wait for something they had not done. The second was to keep the calendar, publish the rule and the number, and open a period for appeals. Marta chose the first. A hundred and thirty-one documents came in. The opening class changed date, two teachers could not make it, and the office worked on the Saturday. The defect was old, and the year that found it was the year that paid.

### Whoever chooses the name chooses a point of view
Dror Feitelson and colleagues asked 334 people to name variables and functions in the same situations. The chance of two choosing the same name had a median of 6.9%. Yet, given a name, most understood what it meant [@feitelson2022]. Another team with an author in common redid parts of the study and reached the same picture. It sorts the concepts in a name into three: those everyone includes, those that show different views and the optional ones [@alpern2024, p. 1].

Put the two halves together. The situation does not force the name, so somebody chose it. And the reader accepts what it says without a second look. That is why `invalid` would have passed review. The experiments are about code, and not about scholarship rules. The political weight of the choice is this lesson's reading. So is the limit: an honest name showed the rule, and the person who changed it was Marta, who had the authority to do so.

::: exercicio Name the step
A query at a credit union takes people who live in three districts out of a loan campaign. The comment says "high risk". You are splitting the query into steps. Name the step and write, in up to five sentences, what you ask and whom.
:::
::: solucao
Name: `excluded_by_district`. It states the criterion the query uses. `high_risk` repeats a conclusion the query does not demonstrate.

One version: "Patrícia, while tidying up the campaign query I saw that it takes out 1,900 people because of the district they live in. The comment says 'high risk', and I couldn't find where that comes from. Who set the rule, and on what data? Meanwhile I'm keeping the step separate, with the count in view, without changing the result. Since a district can stand in for income or ethnicity, I'd also like to hear from compliance before the next campaign."

**Marking, from 0 to 5.** The name describes the criterion, without judging or hiding (1). Brings the number of people affected (1). Asks where the rule comes from without assuming bad intent (1). Neither changes the result alone nor leaves everything as it was in silence (1). Takes the risk of discrimination to the right channel (1).
:::

**One step up.** A principal asks that every step that takes people out should show its count in the result, and that the comment should say who decided and when the rule expires. A director hears something else: "we can't ring two hundred people" was a request for money, made in 2023 and answered by a `WHERE`. She goes looking for how many other requests of that kind are being met in silence by a query.

## When splitting into steps gets in the way
Splitting too much is a defect too, and it has signs.

**Steps that only pass things on.** A step that does `SELECT * FROM previous WHERE ...` and nothing else makes the reader open another name to find a filter. Merge the two, unless the name explains a business rule: `valid_trips` deserves to exist, `step2` does not.

**Steps used by other queries.** If three reports copy the same `WITH`, the rule has three owners. Move it to a view or to a model, as in the lesson [aula:dbt], and leave the `WITH` for what belongs to that query alone.

**Too many steps to test.** A CTE cannot be tested from outside. When the query goes beyond one screen, the cost shows up in the repair, and not in the reading. Shute and colleagues, who propose another syntax for SQL, point out two limits that hold even for people who will not adopt it: each step repeats the skeleton `WITH ... AS (SELECT * FROM ...)`, and inside each one the flow still goes from the inside out, starting at the `FROM` [@shute2024, p. 2 of the PDF].

**The false safety of syntax.** In queries generated by language models, splitting into testable steps helps. Pham and colleagues make the model write CTEs, run each one and correct it from the error. Without running the CTEs and the final query, accuracy fell from 70.4% to 57.8%; without running the final query only, it fell to 64.0% [@pham2026, p. 11 of the PDF]. The difference between the two cuts, about six points, suggests that *testing the steps* has a value of its own. A step that runs, however, is not a right step: all those in the table above run.

::: limite What these results do not cover
The performance measurements come from a synthetic test, in 2015, and from a manufacturer in 2022. The studies with people used students, in short sessions, with queries they would not have to maintain afterwards. The row counts in this lesson are from DuckDB 2.0.1, with small tables, and another version may decide otherwise. The equalities proved in the line-by-line part depend on none of this, as long as the hypotheses hold.
:::

# agora
## Exercises from basic to qualifying level
::: exercicio Give names to a nested query
Rewrite it with CTEs, without changing the result. Choose names that say what one row of each step is.
```sql
SELECT route FROM (
  SELECT route, sum(passengers) AS s FROM (
    SELECT * FROM trips WHERE passengers > 10) AS x
  GROUP BY route) AS y
WHERE s > (SELECT avg(passengers) FROM trips);
```
:::
::: solucao
```sql rodar
CREATE TABLE trips AS SELECT * FROM
  (VALUES ('Blue', 30), ('Blue', 20), ('Green', 40),
    ('Green', 45), ('Pink', 10), ('Pink', 15))
    AS t(route, passengers);

WITH full_trips AS (
    SELECT route, passengers FROM trips WHERE passengers > 10
),
total_per_route AS (
    SELECT route, sum(passengers) AS total
    FROM full_trips GROUP BY route
),
overall_mean AS (
    SELECT avg(passengers) AS mean FROM trips
)
SELECT t.route FROM total_per_route AS t
CROSS JOIN overall_mean AS m
WHERE t.total > m.mean ORDER BY t.route;
```
Writing the query in order reveals a doubt that the brackets were hiding: the mean uses **all** the trips, and the total uses only the full ones. Is that on purpose? The original query does not say. With the `overall_mean` step in view, someone will ask.
:::

::: exercicio Predict the rounds
In a line of $n$ places linked in sequence, without a cycle, how many rounds produce rows when all the "from, to" pairs are worked out in the linear form, starting from the links? How many rows does the result have? Check it against the experiment from A to F.
:::
::: solucao
There are $n - 1$ links, which are the pairs at distance 1. Round $i$ finds those at distance $i + 1$. The greatest distance is $n - 1$, so there are $n - 2$ productive rounds, plus an empty one that ends it. The pairs are all the $(a, b)$ with $a$ before $b$: $n(n-1)/2$. With $n = 6$, that is 4 rounds and 15 pairs, as in the experiment.
:::

::: exercicio Work out the break-even point
A step costs 40 to work out, 60 to write and 20 to read. From how many uses is it worth storing? And if one of the uses has a filter that brings its copy down to a cost of 2?
:::
::: solucao
$n > (40 + 60)/(40 - 20) = 5$. With five uses there is a tie, at 200. From six on, storing wins.

With the filtered use, inlining costs $40(n - 1) + 2$ and storing costs $100 + 20n$. The inequality $100 + 20n < 40n - 38$ gives $n > 6.9$: seven uses are needed. A single good filter put the decision off by one use. If the filter can also enter the stored step, the sum changes again, but only when *all* the uses have a filter: the "or" of a filter with "everything" is everything.
:::

::: exercicio A graph with a cycle and a distance column
The query should give the shortest distance from A to each place. Say why `UNION` does not save it, and repair it in a way that ends on any graph.
```sql
WITH RECURSIVE d(place, steps) AS (
  SELECT 'A', 0
  UNION
  SELECT l.target, d.steps + 1
  FROM d JOIN links AS l ON l.source = d.place)
SELECT place, min(steps) FROM d GROUP BY place;
```
:::
::: solucao
The rows `('A', 0)`, `('A', 3)` and `('A', 6)` are different, so `UNION` keeps them all. The column `steps` creates values without end, and the hypothesis of the stopping theorem fails.

A limit solves it, provided you know which. In a graph with $n$ places, a shortest path never repeats a place, so it has at most $n - 1$ steps.
```sql rodar
CREATE TABLE links AS SELECT * FROM
  (VALUES ('A', 'B'), ('B', 'C'), ('C', 'A'), ('C', 'D'))
    AS t(source, target);

WITH RECURSIVE places AS (
    SELECT source AS place FROM links
    UNION SELECT target FROM links
),
d(place, steps) AS (
    SELECT 'A', 0
    UNION
    SELECT l.target, d.steps + 1
    FROM d JOIN links AS l ON l.source = d.place
    WHERE d.steps < (SELECT count(*) - 1 FROM places)
)
SELECT place, min(steps) AS distance
FROM d GROUP BY place ORDER BY place;
```
The `UNION` now does a job: with `steps` limited to $n$ values, there are at most $n^2$ rows. With `UNION ALL`, the number of rows would be the number of paths, which can grow exponentially with $n$. Keeping the path in a list and refusing repeated places also ends, but it travels every simple path, and there may be many.
:::

::: exercicio The filter that cannot go in
In the team query, someone adds the column `level`, which starts at 0 and gains 1 at each step, and wants only the rows with `level = 2`. They put `WHERE level = 2` in the initial query. What happens? Which hypothesis failed? And the condition `level <= 2`, where can it go?
:::
::: solucao
The initial query has only rows at level 0. The filter removes them all, the working table starts empty, and the result is empty. The hypothesis that failed is that the column is copied without change: `level` changes at each step, and the initial value says nothing about the final one.

`level <= 2` is not an invariant either, but it has another property: since the level only grows, a row that has passed 2 generates only rows above 2. So the filter can go into the **recursive step**, as `WHERE e.level < 2`, and prune the iteration. In general, a condition can prune the step when, once false, it stays false in all the descendants. The equality `level = 2` can be split between the two: prune with `< 2` in the step and filter with `= 2` at the end.
:::

::: exercicio Write a magic set
The step below works out all the "source, target" pairs, adding links on the **left**. Only the targets from A matter. Show that the filter cannot go into the initial query, find the magic set and rewrite.
```sql
WITH RECURSIVE c(source, target) AS (
  SELECT source, target FROM links
  UNION
  SELECT l.source, c.target
  FROM links AS l JOIN c ON c.source = l.target)
SELECT target FROM c WHERE source = 'A';
```
:::
::: solucao
The step swaps `source` for `l.source`. Filtering the initial query by `source = 'A'` would leave only the links that leave A, and the long paths are born of links that leave other places.

To answer for A, the step asks about A's neighbours, then about their neighbours. The magic set is that of the places reachable from A.
```sql rodar
CREATE TABLE links AS SELECT * FROM (VALUES ('A', 'B'),
  ('B', 'C'), ('X', 'Y'), ('Y', 'Z'), ('Z', 'W'))
    AS t(source, target);

WITH RECURSIVE relevant(place) AS (
    SELECT 'A'
    UNION
    SELECT l.target FROM relevant AS i
    JOIN links AS l ON l.source = i.place
),
c(source, target) AS (
    SELECT l.source, l.target FROM links AS l
    JOIN relevant AS i ON i.place = l.source
    UNION
    SELECT l.source, c.target FROM links AS l
    JOIN relevant AS i ON i.place = l.source
    JOIN c ON c.source = l.target
)
SELECT string_agg(target, ' ' ORDER BY target)
         FILTER (source = 'A') AS targets,
       count(*) AS rows_created FROM c;
```
The pairs in the stretch X-Y-Z-W, of which there are six, were not worked out. And there is a useful irony: the magic set itself, without A, is already the answer. Written on the right, the recursion copies the column `source`, the filter goes in at the start and the magic is unnecessary. Before applying the technique, see whether the recursion can be written in the other direction. The one for the same level cannot, because it grows on both sides.
:::

::: exercicio Qualifying level: when the short memory loses
Consider the non-linear step $P(X) = X \circ X$, which splices pairs: $(a, c)$ is in $X \circ X$ if there is a $b$ with $(a, b)$ and $(b, c)$ in $X$. The initial data are the links of a line of $n$ places. The execution reads only the working table. (a) Determine exactly which distances appear in the result. (b) How many pairs are lost with $n = 6$? (c) Write the correct step using the working table $\Delta$ and the accumulated $U$, and prove that it loses nothing.
:::
::: solucao
**(a)** Claim: the working table of round $i$ holds exactly the pairs at distance $2^i$. For $i = 0$ they are the links. If the table holds those at distance $2^i$, splicing two of them gives distance $2^{i+1}$, and every pair at that distance is obtained by going through the midpoint. None of them is a repeat, because the distance is new. So the result has the distances that are **powers of 2** and no others.

**(b)** In a line of 6 places there are $6 - k$ pairs at distance $k$. Distances 1, 2 and 4 give $5 + 4 + 2 = 11$. Distances 3 and 5 are missing, with $3 + 1 = 4$ pairs. The experiment confirms it: 11 of 15.

**(c)** The correct step is $P'(\Delta, U) = (\Delta \circ U) \cup (U \circ \Delta)$, where $U$ already includes $\Delta$. We need to show that every new pair in $U_i \circ U_i$ is in it or has already been found. Write $U_i = U_{i-1} \cup \Delta_i$. Then
$$ U_i \circ U_i = (U_{i-1} \circ U_{i-1}) \cup (\Delta_i \circ U_i) \cup (U_i \circ \Delta_i) $$
because a pair formed by one element from each part falls into one of the last two terms. The first term was already worked out in the previous round, so it is in $U_i$. Hence $U_i \cup P'(\Delta_i, U_i) = U_i \cup (U_i \circ U_i)$: each round amounts to rereading everything, and equality with the full calculation follows by induction, as in the linear case.

The experiment with `recurring.c` used only $\Delta \circ U$ and got it right. That was not luck. For this problem, one term is sufficient on any graph: by induction, $U_i$ holds all the pairs at distance up to $2^i$. A pair $(a, c)$ with distance $k$ between $2^i + 1$ and $2^{i+1}$ goes through a place $b$ at the exact distance $2^i$ from $a$, on a shortest path. The pair $(a, b)$ was found in the last round, because before it there were only smaller distances, and is in $\Delta_i$. The pair $(b, c)$ has distance $k - 2^i \le 2^i$ and is in $U_i$. For other non-linear steps, dropping a term needs a proof of its own.
:::

## An experiment that is missing, and fits in a term
The question: *is the same query understood faster, or with fewer errors, when written with CTEs or with nested subqueries?*

1. **Material.** Eight queries of two to five steps, each in two versions with the **same result** and the **same names**. This point decides the study: a subquery also accepts an alias, and comparing a CTE with a name against a subquery without one would measure the name.
2. **Task.** The person reads and says what comes out for a small table. Another task: finding a planted defect. Reading and repairing may give different results.
3. **Design.** Each participant sees both versions, on different queries, in random order. That way, each person is compared with themselves.
4. **Sample.** Run a pilot with ten people to estimate the variation and only then work out the size. Register the analysis before collecting the data.
5. **Analysis.** Time and accuracy together. A version that makes people answer quickly and wrongly has not won.

Threats to validity: students who learnt one form first; short queries, where nothing makes a difference; and the layout, which has to be equally careful in both. A null result would be valuable. Many style rules rest on this belief.

# lembrar
## What is proof, what is measurement and what is choice
| Statement | Kind | What would overturn it |
|---|---|---|
| Without recursion, the CTE does not widen what you can ask | proof | nothing, by the definition through substitution |
| Without names, the text can grow like $2^n$ | proof, with an example | nothing |
| Storing and inlining give the same answer | proof, under a hypothesis | volatile function, `LIMIT` without a tie-break, step that modifies data |
| The working table loses no rows | proof, for a linear step | mentioning the step twice |
| Joins and unions in fixed number do not decide whether there is a path | proof | nothing |
| SQL without recursion does not decide whether there is a path | proof, if identifiers can only be compared for equality | with order, the question amounts to separating complexity classes |
| Working out first who matters does not change the answer | proof | nothing; the gain in time does depend on the data |
| Deciding case by case beats fixed rules | measurement, on a standard test | another volume, another database |
| Writing in steps is faster | measurement, with 24 students and another syntax | a task that is not made of steps |
| A CTE is more readable than a subquery | common belief | the experiment in the "now you" part |

::: debate Repair SQL from inside, from outside or leave it as it is?
**From inside.** Shute and colleagues, at Google, add to SQL a chaining with `|>`, in which each operation receives the table from the one before. The query is then read in the order in which the data flows, and many a `WITH` is no longer needed. Their argument is about adoption: new languages have not displaced SQL, so it is better to extend it [@shute2024, p. 1-2 of the PDF].

**From outside.** Neumann and Leis think the problem is the irregular grammar and propose another language on the same foundations, with functions that receive tables. Their argument is about abstraction: naming is not enough if the step takes no parameters [@neumann2024, p. 1 of the PDF].

**As it is.** In favour of `WITH` there is a weighty fact: it already works in almost every database, and a quarter of reporting queries use it [@szlang2025, p. 5128].

The three positions agree on one point. What helps is that the query can be read as a sequence of named tables. They disagree on how much that is worth in exchange for a migration. None presents an experiment with people that compares all three, and the first two come from those proposing the change.
:::

## Open questions and how to tackle them
::: aberto Recognise almost identical steps
Query planners exploit identical fragments and still have little ability to merge similar ones [@bruno2026, p. 623].

*Question:* in real queries, how much of the repeated work comes from steps that differ only by a filter or a column? *Method:* put the plans from a query log into a standard form, group the similar ones and estimate the saving of a shared step. *Data:* your own team's log, because the largest recent survey did not publish the queries, for privacy [@szlang2025, p. 5127]. *Threat:* an estimated saving is not a measured saving. *What would change the conclusion:* finding that writing the shared step costs more than the repetition avoided.
:::

::: aberto Warn when the recursion is wrong
Herlihy and colleagues show that a type checker can refuse, before execution, recursive queries that would give an error, a wrong result or an endless loop. The guarantee holds for those who write the query inside their language [@herlihy2025, p. 5:1-5:3].

*Question:* can the same checks be made on SQL as text, and with what rate of false alarms? *Method:* a checker that looks for a double mention of the step, a growing column and a missing `UNION`, applied to queries published in open projects. *Data:* repositories with `WITH RECURSIVE`. *Threat:* published queries have already been corrected, and the defects show up less than during writing. *What would change the conclusion:* many cases in which the double mention is harmless.
:::

::: aberto Steps written by machines, read by people
Systems that generate SQL already use CTEs to correct themselves [@pham2026, p. 1 of the PDF]. Their assessment looks at the final result.

*Question:* does a query generated in steps let a person find the error more often than one generated in a single go? *Method:* give analysts generated queries, half of them with a defect, in both forms. *Data:* wrong answers from public systems. *Threat:* well-named steps may inspire a confidence they do not deserve, so you also need to measure the right queries refused and the wrong ones accepted. *What would change the conclusion:* more errors accepted in the stepwise form.
:::

## How to go on
Start with your database's manual, on the `WITH` page: those of PostgreSQL and SQLite are short and include the hierarchy and graph examples. Then read the first two pages of Hirn and Grust, which put the four loops side by side. The article by El-Helw and colleagues is the way in to the planner, and sections 1 and 6 alone will change how you read a plan. For the theory, start with the first four pages of Libkin, written for people who come from practice, and with the second and third chapters of Green and colleagues. Anyone who wants evidence that recursion in SQL can compete with dedicated systems will find in Shaikhha and colleagues a recent portrait, with the limits of each database.

And the next time you write `WITH`, ask two questions of each step: what is one row here, and what would change if the database worked this out twice?
