# ideia
## A catalogue is a database whose subject is other data
Every relational database already has an internal catalogue: a list of tables, columns and types that it consults before running your query. The catalogue in this lesson is larger. It cuts across an organisation's databases, files, programs and dashboards, and keeps what none of them knows alone: who answers for the data, what the name means, who may read it, where it came from and who depends on it.

::: definicao Data catalogue
A catalogue is a set of (property, value) pairs attached to an identified **asset**. The asset may be a table, a column, a file, a model or a dashboard. The property may have been **declared** by a person, **harvested** from a system or **inferred** by a program.
:::

The part about pairs follows the formulation of Subramaniam and others, who treat a catalogue as a store of metadata items, written and looked up by a key [@subramaniam2023, p. 3]. The split between declared, harvested and inferred belongs to this lesson. It matters because each kind ages differently. What was harvested can be read again tomorrow. What was declared depends on somebody remembering. What was inferred carries a doubt that ought to show on the screen.

Google's Goods system shows all three living together. It keeps six groups of metadata: basic (size, format, permissions), content-based (schema, possible keys), provenance, user-supplied description, team and project, and change history [@goods2016, p. 4]. Size is harvested. A description is declared. The schema, though, is often inferred, because the file does not say which format it was written in, and the program may return several candidates with a score for each [@goods2016, p. 5].

## Lineage is a graph, and its shape depends on what a point is
The lesson kept lineage in a dictionary. The general form is a directed graph.

::: definicao Lineage graph
Let $V$ be a set of assets and $E \subseteq V \times V$ a set of edges. The edge $(a, b)$ says that the content of $a$ was used to produce $b$. The **origins** of $b$ are the points with no incoming edge from which there is a path to $b$. The **impact** of $a$ is the set of points reachable from $a$.
:::

Nothing in this definition says what a point is. If a point is a table, the graph is small and serves to warn teams. If it is a column, it says whether a change to the telephone reaches the sum of the fines. If it is a row, it says which three loans made up that total.

| Point in the graph | Question it answers | What it costs |
|---|---|---|
| Table | whom do I warn before changing the register? | reading the execution log |
| Column | does this personal field reach any dashboard? | understanding the code of each transformation |
| Row | which records made up this number? | annotating data while it is processed |

Cui and Widom call the first view coarse-grained, or schema-level, lineage and the last one fine-grained, or instance-level, lineage [@cui2001, p. 2]. The distinction is more than twenty years old and still organises the market: almost every product promises the first two, and almost none keeps the third switched on all the time. The reason appears in the part on the lines of code.

```svg alt="Three stacked bands. In the top one, the people box linked to the fines box. In the middle one, the district column linked to district and the telephone column with no link. In the bottom one, two loan rows linked to the total 27" legenda="The same transformation seen at three granularities. From top to bottom, the answer becomes more precise and capture becomes more expensive."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="14" y="26" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Table</text><text x="14" y="122" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Column</text><text x="14" y="236" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Row</text><rect x="20" y="40" width="130" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85" y="62" text-anchor="middle" font-size="15" fill="#e6edf3">people</text><rect x="250" y="40" width="130" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="315" y="62" text-anchor="middle" font-size="15" fill="#e6edf3">fines</text><path d="M152 57L246 57M237.9 53.1L246 57L237.9 60.9" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><rect x="20" y="134" width="130" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85" y="156" text-anchor="middle" font-size="15" fill="#e6edf3">district</text><rect x="250" y="134" width="130" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="315" y="156" text-anchor="middle" font-size="15" fill="#e6edf3">district</text><path d="M152 151L246 151M237.9 147.1L246 151L237.9 154.9" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><rect x="20" y="176" width="130" height="34" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="85" y="198" text-anchor="middle" font-size="15" fill="#e6edf3">telephone</text><text x="166" y="198" font-size="15" fill="#fb8b8b" text-anchor="start">never arrives</text><rect x="20" y="248" width="130" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85" y="270" text-anchor="middle" font-size="15" fill="#e6edf3">l1 = 12</text><rect x="20" y="288" width="130" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85" y="310" text-anchor="middle" font-size="15" fill="#e6edf3">l2 = 15</text><rect x="250" y="268" width="130" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="315" y="290" text-anchor="middle" font-size="15" fill="#e6edf3">total = 27</text><path d="M152 265L246 281M238.7 275.8L246 281L237.4 283.5" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M152 305L246 289M237.4 286.5L246 289L238.7 294.2" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M152 57H240"/></circle></svg>
```

## Four things that look like lineage
The terms get mixed up in meetings, and the confusion has a price: people buy a tool that answers a different question.

| Name | What it records | What it does not say |
|---|---|---|
| Lineage | which data this data was made from | whether the value is right |
| Provenance | the history: entities, activities and those responsible | it goes beyond derivation, but does not judge quality |
| Audit trail | who did which action, and when | how one value became another |
| Execution dependency | which task waits for which | whether the task did read the previous one's output |

The last row misleads the most. In an orchestrator, task B may wait for A for scheduling reasons, without reading anything from it. The opposite also happens: B reads a table that A writes, and nobody declared the wait. The graph of tasks is not the graph of the data, a subject that [aula:dag] takes up. Provenance with people, sources and dates is the theme of the next lesson, [aula:fatofonte].

In the database literature, "lineage" and "provenance" often appear as synonyms. Cheney, Chiticariu and Tan open their review using both names for the same information [@cheney2009, p. 380]. The OpenLineage model uses an operational sense: observations of job runs, stitched into a graph through the datasets they have in common [@olobjeto].

## The authors disagree about who should fill in the catalogue
::: debate Collect afterwards, publish first or agree on the vocabulary
**Collect afterwards.** Halevy and colleagues reject asking teams to change their habits. Goods crawls file systems and execution logs and builds the catalogue without interrupting anyone [@goods2016, p. 1]. The price is uncertainty, which they accept as a design challenge [@goods2016, p. 3].

**Offer a common service.** Hellerstein and colleagues say traditional metadata is too narrow. They propose keeping the whole context in three parts: application (how to interpret the bytes), behaviour (how the data was created and used) and change (the versions) [@ground2017, p. 2]. In that design, lineage is a slice of behaviour, and context is never erased: updating it would be erasing history [@ground2017, p. 3].

**Agree on a small vocabulary.** Subramaniam and colleagues go for a different point. For them, a free schema lets people write without effort and makes searching hard; a large ontology does the reverse [@subramaniam2023, p. 2]. The proposal is to divide everything into who, what, when, where, why, how and relationships.
:::

Each is right under one condition. The first writes from a place with more than 26 billion datasets and 1.6 billion paths created each day [@goods2016, p. 3]. No form-filling campaign catches up with that. The third is about people from different areas looking for the same information, and there no crawler finds out the "why". A practical reading, which is the lesson's own: **harvest everything a machine can know, and spend people's attention on four fields it does not know: owner, meaning, purpose and warnings about use.**

Between organisations the problem changes again, because catalogues need to talk to each other. DCAT, a W3C recommendation at version 3 since August 2024, defines a common vocabulary for datasets, distributions, services and series [@dcat3, sections 1 and 4]. A master's dissertation at UFMG, in Brazil, records that the federal government planned to adopt an adaptation called DCAT-BR, not yet in place in November 2024 [@oliveira2024, p. 120].

## The banking rule asks for the effect, and not for the word
People often say that "BCBS 239 requires lineage". We searched the English text of the document, from January 2013: the word *lineage* does not appear once, nor does *provenance*, nor *traceability*. What it asks for is what lineage helps to prove. Paragraph 33 asks for integrated taxonomies and architecture, with information on the characteristics of the data. Paragraph 36 asks for risk data to be reconciled with its sources. Paragraph 37 treats a dictionary of concepts as a precondition [@bcbs2392013, paras. 33, 36 and 37].

The word comes in ten years later, in the progress report. Of 31 global systemically important banks assessed on data as of June 2022, two complied with every principle, and the text points out that several still lacked a common taxonomy and complete lineage [@bcbs2023, pp. 1 and 5]. In an interview, the precise sentence is: "the principle asks for reconciliation, a dictionary and an owner; lineage is the evidence I use to show all three".

# imagine
## The line map gets the route right and hides the journey
The comparison with the station is right on two points. The map carries no passengers, and the catalogue carries no data. And the same drawing serves both directions: backwards you look for the cause, forwards you count the damage.

It misleads on three.

**The railway line exists before the train.** In lineage it is the other way round. An edge is usually discovered after a program has read and written. A route nobody travelled this month may be missing from the map, and still exist in code that runs once a year.

**A passenger leaves as they came in.** Data does not. On the way it is added up, filtered and replaced by a code. So "it passed through here" does not yet mean "the defect was born here", and column lineage separates what became the value from what only decided which rows would go in.

**The map on the wall is timeless.** It shows that two stations are connected, not whether the 8 o'clock train met the 9 o'clock one. A table corrected on Tuesday does not mend the dashboard that read it on Monday. The part "Break it on purpose" turns this difference into code.

# preveja
## People who assess their own map tend to mark it too high
The lesson's question has an exact answer because the dictionary is complete. In real life, the first prediction to make is about the map itself: how much of it is missing? There is a public hint that this prediction comes out optimistic. In the Basel Committee's follow-up, banks saw themselves as further ahead in adopting the principles than supervisors did. Some declared themselves fully compliant while running multi-year programmes to correct quality problems [@bcbs2023, p. 6].

The report does not measure lineage on its own, nor does it explain the cause of the gap. It notes that most of those banks read the principles more narrowly than the problems they faced. The lesson for your prediction is one of method: before trusting "there are two sources", ask how anyone would know there is a third.

## People do not look for metadata where you put it
Another prediction that fails is that a field, once filled in, will be found. Subramaniam and colleagues gathered 155 questions that data workers ask [@subramaniam2023, p. 3]. They then took 27 of them to a survey with 160 participants, who said in which part of the catalogue they would look for each piece of information [@subramaniam2023, pp. 7 and 10]. They compared three divisions: their own, one derived from Google Cloud's catalogue and one derived from DataHub.

When two people choose different places for the same information, the search fails without raising an error. The measure used was the entropy of the answers, divided by the largest possible: 0 means everybody chose the same place, and 1 means the choices were spread evenly. The average was 0.60 for the division by questions, 0.73 for DataHub's and 0.79 for Google's [@subramaniam2023, p. 10]. The answer "I don't know where it would be" came up in 20%, 30% and 33% of cases, in that order [@subramaniam2023, p. 10].

Read the result from both sides. The new division does better, and 0.60 is still a lot of disagreement. The authors of the study are also the authors of the winning proposal, and the other two schemes were deduced from what the products showed at the time. The number compares vocabularies, and not whole products.

## Looking for data is more than typing a name
Koesten and colleagues interviewed 20 people from varied professions and analysed searches on a large data portal. They describe the hunt as a process that includes the task, the search, the assessment of the candidate and the use [@koesten2017]. In the review by Chapman and colleagues, dataset search rests almost entirely on keywords over published metadata, with a distance between what exists, what the person needs and what they manage to find and trust [@chapman2019, p. 2 of the open version].

For the lesson's prediction, this changes the order of the work. The function `origins` only starts after somebody has found the right table. If three tables are called "fines", the perfect lineage of the wrong table is a wrong answer, and a very convincing one.

# rodar
## The question "where did it come from" is a transitive closure
The lesson's function walks from table to table until there is nobody left. In mathematics, it computes the **transitive closure** of the graph: the smallest relation that contains the edges and that, whenever it contains $(a,b)$ and $(b,c)$, also contains $(a,c)$. If $R^{+}$ is the closure of $E$, then

$$ \mathrm{impact}(a) = \{\, b \mid (a, b) \in R^{+} \,\} \qquad \mathrm{origins}(b) = \{\, a \mid (a, b) \in R^{+} \ \text{and no edge enters } a \,\} $$

An ordinary join walks a fixed number of steps. That is why the one-step query in the part "Break it on purpose" fails: it computes $E$, and the question was about $R^{+}$. SQL solves it with recursion, the form that [aula:cte] introduces.

::: experimento Impact in SQL, with a cycle in the middle
The edge table is the lesson's, with one edge more: the fines table feeds back into the people table. This happens when a calculated indicator returns to the register. Predict: does the query finish?
```sql rodar
CREATE TABLE edge (src VARCHAR, dst VARCHAR);
INSERT INTO edge VALUES
  ('bronze_register', 'silver_people'),
  ('bronze_loans', 'silver_loans'),
  ('silver_people', 'gold_fines'),
  ('silver_loans', 'gold_fines'),
  ('gold_fines', 'fines_dashboard'),
  ('gold_fines', 'silver_people');

WITH RECURSIVE ahead(name) AS (
  SELECT 'bronze_register'
  UNION
  SELECT e.dst FROM ahead AS a JOIN edge AS e ON e.src = a.name
)
SELECT name FROM ahead
WHERE name <> 'bronze_register' ORDER BY name;
```
:::

It finishes, and the reason is one word. `UNION` throws away repeated rows, and only new rows feed the next round. As the number of tables is finite, a round arrives with nothing new. With `UNION ALL`, the pair fines and people would produce rows for ever. The same defect lives in the lesson's recursive function: it assumes a graph without cycles and, with the extra edge, would call itself until Python gave up with a `RecursionError`.

Keeping the distance needs care. If the row becomes (table, steps), the same table at 2 and at 5 steps is two different rows, and `UNION` stops protecting you. The fix is to mark the visited ones, as in the next program.

## Without memory, the work grows with the paths, and not with the tables
The lesson's function also repeats work. When two paths reach the same table, it walks everything behind it twice. On a small map, nobody notices. The experiment uses an invented layered map: each table is made from both tables of the previous layer, a common shape in models with many joins.

::: experimento Thirty-seven tables, half a million visits
Count the visits of each version. Both answer correctly; only one answers in time.
```python rodar
def network(layers):
    comes_from = {"dashboard": ["t1a", "t1b"]}
    for i in range(1, layers):
        for side in "ab":
            comes_from[f"t{i}{side}"] = [f"t{i + 1}a", f"t{i + 1}b"]
    return comes_from


def no_memory(comes_from, name):
    return 1 + sum(no_memory(comes_from, p) for p in comes_from.get(name, []))


def with_memory(comes_from, start):
    seen, stack = {start}, [start]
    while stack:
        for parent in comes_from.get(stack.pop(), []):
            if parent not in seen:
                seen.add(parent)
                stack.append(parent)
    return len(seen)


print("layers  tables    no memory  with memory")
for n in (2, 5, 10, 18):
    m = network(n)
    print(f"{n:6}  {2 * n + 1:6}  {no_memory(m, 'dashboard'):11}  {with_memory(m, 'dashboard'):11}")
```
:::

There are two choices per layer, so the number of paths doubles with each one. Counting the visits in between as well, the version without memory makes $2^{n+1}-1$ calls for $n$ layers, and the other visits the $2n+1$ tables once. A record of the visited turns an exponential cost into one proportional to the size of the map.

```svg alt="Network of four layers with two tables in each, all linked to the next layer. On the right, two counters: 9 tables and 31 visits without memory" legenda="Each layer has only two tables and doubles the number of paths to the dashboard. Compare the two counters: the one with memory grows by adding, the other grows by doubling."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M40 70L72 70" stroke="#6aaeff" stroke-width="2"/><path d="M40 70L72 150" stroke="#6aaeff" stroke-width="2"/><path d="M40 150L72 70" stroke="#6aaeff" stroke-width="2"/><path d="M40 150L72 150" stroke="#6aaeff" stroke-width="2"/><path d="M104 70L136 70" stroke="#6aaeff" stroke-width="2"/><path d="M104 70L136 150" stroke="#6aaeff" stroke-width="2"/><path d="M104 150L136 70" stroke="#6aaeff" stroke-width="2"/><path d="M104 150L136 150" stroke="#6aaeff" stroke-width="2"/><path d="M168 70L200 70" stroke="#6aaeff" stroke-width="2"/><path d="M168 70L200 150" stroke="#6aaeff" stroke-width="2"/><path d="M168 150L200 70" stroke="#6aaeff" stroke-width="2"/><path d="M168 150L200 150" stroke="#6aaeff" stroke-width="2"/><path d="M232 70L270 110" stroke="#6aaeff" stroke-width="2"/><path d="M232 150L270 110" stroke="#6aaeff" stroke-width="2"/><circle cx="24" cy="70" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="24" cy="150" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="88" cy="70" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="88" cy="150" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="152" cy="70" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="152" cy="150" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="216" cy="70" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="216" cy="150" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="266" y="92" width="36" height="36" rx="5" fill="#3b3413" stroke="#facc15" stroke-width="3"/><text x="284" y="150" font-size="15" fill="#facc15" text-anchor="middle">dashboard</text><text x="120" y="34" font-size="15" fill="#a9b7c6" text-anchor="middle">4 layers</text><text x="352" y="70" font-size="30" fill="#34d399" text-anchor="middle" font-weight="700">9</text><text x="352" y="92" font-size="15" fill="#34d399" text-anchor="middle">tables</text><text x="352" y="184" font-size="30" fill="#fb8b8b" text-anchor="middle" font-weight="700">31</text><text x="352" y="206" font-size="15" fill="#fb8b8b" text-anchor="middle">visits</text><text x="24" y="216" font-size="15" fill="#a9b7c6" text-anchor="start">origins on the left</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M270 110L216 70L152 150L88 70L24 150"/></circle></svg>
```

## Walk on demand or keep it ready
There is an alternative to walking: keep the whole closure in a table and query it with a filter. The price shows in a sum. In a chain of $n$ tables, each is reached by all the earlier ones, and the closure has

$$ \sum_{i=1}^{n} (i-1) = \frac{n(n-1)}{2} $$

pairs, against $n-1$ edges. A thousand tables in a line give 999 edges and 499,500 pairs. One new edge in the middle can create hundreds of thousands of pairs.

Goods faced this choice with enormous execution logs. The team traded completeness for efficiency: it processed a sample of the accesses and kept only the relations a few hops away, instead of the true closure [@goods2016, p. 5]. For more complex path queries, it exported the catalogue every day to a graph system [@goods2016, pp. 10-11]. The consequence deserves a warning on the screen: **an impact list that comes from a partial closure is a floor, and not the total.**

Try it at home: change `network` to a map with three tables per layer and predict the count before running it. The geometric sum of ratio 3 gives $(3^{n+1}-1)/2$.

# linhas
## Why the search with memory is right
The version with memory is short. What remains is to show that it returns every table behind, and only those.

::: lema The search visits exactly what is reachable
In a finite graph, with or without cycles, `with_memory` terminates and the set `seen` equals the set of points reachable from the start. Each point enters the stack at most once.
:::
::: demonstracao
**It terminates.** A point only enters the stack when it is not in `seen`, and it enters both at the same instant. As nothing leaves `seen`, each point enters the stack at most once. Each turn of the loop removes a point, so there are at most $|V|$ turns.

**Only reachable ones.** The start is reachable from itself. If `seen` holds only reachable points and a new point $p$ enters, it is because there is an edge between $p$ and a point taken from the stack, which is reachable. So $p$ is too.

**All the reachable ones.** Suppose a reachable point is outside `seen` at the end. On the path from the start to it, take the first point $p$ that is outside. The point $q$ that comes before it is in `seen`, so it entered the stack and left it. On leaving, the loop looked at every neighbour of $q$, including $p$, and would have added it. Contradiction.
:::

Each edge is looked at once, when its point leaves the stack. The total cost is proportional to $|V| + |E|$. Line 9 of the lesson's prediction brings the caveat no proof covers: the theorem speaks of the **recorded** graph. If an edge is missing, the search gets the answer right for the wrong question.

## From column to column: what became the value and what chose the rows
In column lineage, the same word "depends" holds two relations. Take the total of overdue fines per district. The column `fine` became the total. The column `status` does not appear in the result, but changing what counts as overdue changes the number.

The OpenLineage standard separates the two. **Direct**: the output value was derived from the input column, by copy, transformation or aggregation. **Indirect**: the column influenced the result without being derived into it, through a join, filter, grouping, sort, window or condition [@olcoluna]. LineageX makes the same division under other names: columns that contribute and columns that are referenced [@lineagex2025, p. 3].

::: experimento Extracting column lineage from the text of the SQL
DuckDB can return the tree of a query as JSON. The program walks that tree and gathers the references to columns. It is a minimal extractor, made to show the mechanism: it does not handle subqueries, CTEs or unions.
```python rodar
import json
import duckdb


def refs(node, found):
    if isinstance(node, dict):
        if node.get("class") == "COLUMN_REF":
            found.add(".".join(node["column_names"]))
        if node.get("class") == "STAR":
            found.add("*")
        for child in node.values():
            refs(child, found)
    elif isinstance(node, list):
        for child in node:
            refs(child, found)
    return sorted(found)


def lineage(sql):
    con = duckdb.connect()
    text = con.execute("SELECT json_serialize_sql(?)", [sql]).fetchone()[0]
    node = json.loads(text)["statements"][0]["node"]
    for column in node["select_list"]:
        name = column["alias"] or refs(column, set())[0]
        print(f"{name:10} direct:", refs(column, set()))
    others = [node["from_table"], node["where_clause"], node["group_expressions"]]
    print("all        indirect:", refs(others, set()))


lineage("""
    SELECT p.district, sum(l.fine) AS total
    FROM loans l JOIN people p ON l.person_id = p.id
    WHERE l.status = 'overdue'
    GROUP BY p.district""")
print()
lineage("SELECT * FROM loans l WHERE l.fine > 0")
```
:::

The first query comes out right: `total` comes from `fine`, and four columns influence everything indirectly. The second shows the classic hole. The asterisk does not say which columns exist, and the text alone has no way of knowing. You need the table's schema **at that moment**, in other words a catalogue. LineageX was born of this problem: it resolves the asterisk by first processing the query that created the table mentioned, and uses the database's plan when there is a connection [@lineagex2025, pp. 2-4].

The name `p.district` appears as both direct and indirect, and that is right. The district is copied to the output and also decides the groups.

::: teorema The table exaggerates, and does not forget
Let $G_c$ be the graph of columns, with direct and indirect edges, and $G_t$ the graph of tables that has the edge $(T, U)$ when some column of $T$ is linked to some column of $U$. If there is a path from a column of $T$ to a column of $U$ in $G_c$, there is a path from $T$ to $U$ in $G_t$. The converse is false.
:::
::: demonstracao
**Forwards.** Take the path $c_0, c_1, \dots, c_k$ and call $t(c_i)$ the table of $c_i$. Each edge $(c_i, c_{i+1})$ creates, by definition, the edge $(t(c_i), t(c_{i+1}))$. The sequence of tables is a path in $G_t$.

**Backwards.** The people table has `telephone` and `district`. The fines table copies only `district`, and the dashboard reads fines. In the graph of tables, people reaches the dashboard. In the graph of columns, `telephone` reaches nothing.
:::

The consequence is one of use. For **warning people**, table lineage is safe: at worst, somebody gets a message for nothing. For **proving that a personal field did not reach a dashboard**, it is useless, because it accuses almost all of them. And the protection of the forward half depends on including the indirect edges. A tool that keeps only the direct ones may say that touching `status` affects nothing.

## From row to row: one sum that serves several questions
At the fine grain, the question is which input rows support an output row. The answer depends on what is known about the transformation. Cui and Widom define three classes [@cui2001, p. 4]:

- **dispatcher**: each input row produces its outputs on its own, like a filter. The lineage is the row that produced it;
- **aggregator**: the input divides into groups, one per output, like a sum per district. The lineage is the group;
- **black box**: nothing is known. The lineage is the whole input.

In studies they call informal, about 95% of the transformations in real warehouses belonged to the first two classes or to compositions of them [@cui2001, p. 4]. The number comes with neither sample nor method. Take it as an impression from specialists, from a time with no language models or learning libraries inside the pipeline.

### Add the ways, multiply the needs
Knowing which rows took part is still not much. A district's total may exist because of two independent loans, or because of one loan that needs one register entry. Green, Karvounarakis and Tannen found an algebra that keeps this difference. Each input row receives a label. When the query **joins** two rows, multiply the labels: both are needed. When it **gathers** alternatives, add: any of them will do [@green2007, p. 3].

::: definicao Commutative semiring
It is a set $K$ with two operations, $+$ and $\cdot$, and two elements, $0$ and $1$. Both are associative and commutative, $0$ is neutral for the sum, $1$ is neutral for the product, the product distributes over the sum and $0 \cdot a = 0$. Subtraction is missing: that is what separates it from a ring.
:::

::: experimento One query, four questions
There are three loans (`l1` to `l3`) and two register entries (`r1`, `r2`). The query joins the two and projects the district. Its code does not change. What changes is the meaning of adding and multiplying. The confidence of each row is an invented number from 0 to 1.
```python rodar
def query(loans, people, plus, times):
    out = {}
    for (person, book), x in loans.items():
        for (code, district), y in people.items():
            if person == code:
                mark = times(x, y)
                if district in out:
                    mark = plus(out[district], mark)
                out[district] = mark
    return dict(sorted(out.items()))


loans = {("p1", "Emma"): "l1", ("p1", "Middlemarch"): "l2", ("p2", "Middlemarch"): "l3"}
people = {("p1", "Centre"): "r1", ("p2", "Village"): "r2"}


def label(table, values):
    return {row: values[n] for row, n in table.items()}


def run(title, values, plus, times):
    lo, pe = label(loans, values), label(people, values)
    print(f"{title:10}", query(lo, pe, plus, times))


ids = ["l1", "l2", "l3", "r1", "r2"]
run("how", {i: i for i in ids}, lambda a, b: f"{a} + {b}", lambda a, b: f"{a}·{b}")
run("count", {i: 1 for i in ids}, lambda a, b: a + b, lambda a, b: a * b)
confidence = dict(zip(ids, [0.9, 0.4, 0.8, 0.7, 1.0]))
run("confidence", confidence, max, min)
without_l1 = {i: int(i != "l1") for i in ids}
run("without l1", without_l1, lambda a, b: a + b, lambda a, b: a * b)
```
:::

Read the Centre. The expression `l1·r1 + l2·r1` says: it exists because register entry `r1` met loan `l1`, or because it met `l2`. With 1 everywhere, it counts 2 rows. With the minimum for the product and the maximum for the sum, it gives the confidence of the best route, 0.7, limited by the register. With `l1` worth 0, it answers what is left if that loan is deleted: the Centre stays, because of `l2`.

```svg alt="Two routes to the Centre row: one multiplies l1 by r1 and the other multiplies l2 by r1, and a plus sign gathers the two" legenda="Read from bottom to top. The times sign asks for both rows; the plus sign accepts either route. Register entry r1 is on both, so without it the Centre vanishes."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="130" y="14" width="140" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="36" text-anchor="middle" font-size="15" fill="#e6edf3">Centre</text><circle cx="200" cy="88" r="17" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="95" font-size="22" fill="#facc15" text-anchor="middle" font-weight="700">+</text><text x="226" y="93" font-size="15" fill="#facc15" text-anchor="start">or</text><path d="M200 70L200 52M196.1 60.1L200 52L203.9 60.1" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><circle cx="100" cy="150" r="17" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="100" y="157" font-size="22" fill="#c084fc" text-anchor="middle" font-weight="700">×</text><path d="M117 144L185 100M176.1 101.1L185 100L180.3 107.7" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><circle cx="300" cy="150" r="17" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="300" y="157" font-size="22" fill="#c084fc" text-anchor="middle" font-weight="700">×</text><path d="M283 144L215 100M219.7 107.7L215 100L223.9 101.1" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><text x="200" y="156" font-size="15" fill="#c084fc" text-anchor="middle">both together</text><rect x="20" y="210" width="96" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="68" y="232" text-anchor="middle" font-size="15" fill="#e6edf3">l1</text><rect x="152" y="210" width="96" height="34" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="232" text-anchor="middle" font-size="15" fill="#e6edf3">r1</text><rect x="284" y="210" width="96" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="332" y="232" text-anchor="middle" font-size="15" fill="#e6edf3">l2</text><path d="M70 208L92 168M84.7 173.2L92 168L91.5 177.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M180 208L114 166M118.7 173.7L114 166L122.9 167.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M220 208L286 166M277.1 167.0L286 166L281.3 173.7" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M330 208L308 168M308.5 177.0L308 168L315.3 173.2" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><text x="68" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">loan</text><text x="200" y="262" font-size="15" fill="#fb8b8b" text-anchor="middle">register</text><text x="332" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">loan</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M200 208L286 166L300 150L210 95L200 52"/></circle></svg>
```

Why does a single expression answer everything? Because swapping the labels before or after the query gives the same thing.

::: teorema Swapping labels commutes with the query [@green2007, p. 4]
Let $h: K \to K'$ be a function between commutative semirings with $h(0)=0$, $h(1)=1$, $h(a+b)=h(a)+h(b)$ and $h(a \cdot b)=h(a)\cdot h(b)$. For every query $q$ made of selection, projection, join and union, $q(h(R)) = h(q(R))$.
:::
::: demonstracao
By induction on the number of operations in $q$. With no operation at all, both sides are $h(R)$. Suppose it holds for the smaller parts, with labels $R_1(t)$ and $R_2(t)$ for the row $t$.

**Union.** The label of $t$ is $R_1(t) + R_2(t)$, and $h(R_1(t) + R_2(t)) = h(R_1(t)) + h(R_2(t))$, which is the label computed after the swap.

**Projection.** The label is the sum of the labels of the rows that become $t$. The sum is finite, so the union argument is repeated. If no row becomes $t$, the label is $0$ and $h(0)=0$. A row whose label becomes $0$ after the swap adds zero and changes nothing.

**Join.** The label is $R_1(t_1) \cdot R_2(t_2)$, and $h$ preserves the product.

**Selection.** The label is multiplied by $1$ if the row passes, or by $0$. As $h(1)=1$ and $h(0)=0$, the result is the same.
:::

In practice: keep the expression once and later answer questions nobody had asked. It is the row-level version of the lesson's advice to keep the path and not only the answer.

### Where the algebra stops
Three limits are known.

**The form of the query matters.** Two equivalent queries can give different expressions. Cheney and colleagues show a case in which a redundant join changes the expression from $t$ to $t^2 + t \cdot t'$ [@cheney2009, p. 387]. What survives rewriting is the set of minimal witnesses: the smallest groups of rows that suffice to produce the output [@cheney2009, p. 385].

**Aggregating breaks the model.** Labelling only rows works until the sum of the `fine` column. The value depends on which rows exist, and Amsterdamer, Deutch and Tannen prove that the original construction does not extend to aggregates while keeping both the swapping of labels and the usual behaviour on sets and bags [@amsterdamer2011, p. 2]. Their way out is to label the values inside the row as well. The subject is still alive: a 2026 paper proposes to handle `HAVING` inside semirings with a difference operation, without the extra operators [@sen2026, p. 1].

**Keeping it is expensive.** That is the next subject.

## Capturing: read the code, watch the run or mine the logs
| Route | Sees | Does not see |
|---|---|---|
| Reading the code | everything written, including what runs once a year | a table name built at run time, code in another language |
| Watching the run | what was in fact read and written, with the time | what did not run in the period |
| Mining the logs | the past, with nothing instrumented | what the log did not keep |

OpenLineage recognises the first two in its own format: there are run events, emitted when the job runs, and design events, emitted by a compiler or a pipeline and with no associated run [@olobjeto]. The two complete each other. Comparing one with the other is also a test: what is in the code and never ran, and what ran and is in no known code.

At the fine grain, cost dominates the decision. The measurements below come from different studies, with different loads and machines. They serve for order of magnitude, and not for a podium.

| System | Where it captures | Reported cost |
|---|---|---|
| Titian (2015) | inside Spark | rarely above 30% of the time [@titian2015, p. 216] |
| RAMP rebuilt in the same study | outside the engine | 2.3 times Spark's time, on average [@titian2015, p. 218] |
| Newt in the same study | external database | up to 86 times [@titian2015, p. 218] |
| Smoke (2018) | inside the operators, in memory | lineage queries in under 150 ms in visualisations [@smoke2018, p. 1] |

The pattern across the table: **capturing inside the engine is cheap and ties you to it; capturing outside is portable and expensive.** Schabasser reached the same dilemma by another road. At TU Wien he built an external collector, reusable across engines, and concluded that it struggles as lineage grows. In a word count, the lineage increased tenfold, and its volume can exceed that of the original data [@schabasser2024, pp. 83-84]. He ends by recommending built-in solutions and filters that restrict capture to the suspect part [@schabasser2024, pp. 63 and 84].

There is a middle way at application level. Veloso, at UFMG, attached event listeners to the layer that writes to the database of a laboratory system, and stored entities, activities and agents as nodes of a graph [@veloso2024, pp. 32-35 and 65]. The dissertation describes the capture as non-intrusive because of its architecture; in the parts we read there is no time measurement that would allow a comparison with the table above.

# quebre
## One missing edge spoils more than one edge
The lesson's mistake is looking only one step ahead. The next mistake, harder to see, is walking every step on an incomplete map. Suppose the tool records each edge with probability $p$, independently. If the origin is $d$ steps away along a single path, it is only found when all $d$ edges were recorded:

$$ \Pr[\text{find the origin}] = p^{\,d} $$

::: experimento Ninety per cent per edge becomes a third at the origin
Compare the formula with 20 thousand draws. The seed is fixed, so the output repeats.
```python rodar
import random


def finds_origin(steps, capture, draw):
    return all(draw.random() < capture for _ in range(steps))


def simulate(steps, capture, times=20_000):
    draw = random.Random(8)
    found = sum(finds_origin(steps, capture, draw) for _ in range(times))
    return found / times


print("steps   capture  formula  simulated")
for capture in (0.99, 0.95, 0.90):
    for steps in (1, 5, 10):
        formula = capture**steps
        print(f"{steps:6}  {capture:7.2f}  {formula:7.3f}  {simulate(steps, capture):9.3f}")
```
:::

A capture rate of 90% looks good in a report. At ten steps, it finds the origin about a third of the time. This changes what to ask of a supplier: the percentage of edges does not tell you the percentage of paths. Independence is an assumption of the lesson. Failures usually cluster in a system nobody instrumented, and then certain origins always vanish while others always appear.

## The known holes in a real tool
The documentation for lineage in Databricks, updated on 23 December 2026, lists its own limits. It makes a good script of questions for any product [@databrickslin]:

- lineage **does not survive a change of name** of a catalogue, schema, table, view or column;
- RDDs and global temporary views are not captured;
- user-defined functions appear at table level, and what is inside their body does not appear;
- changes made by `UPDATE`, `DELETE` or `MERGE` to a temporary table do not get in;
- the system tables keep, by default, a rolling window of 395 days. The catalogue's screen keeps more: everything captured since 1 September 2024.

The first item deserves a drawing of its own, because it is a modelling error. The graph uses the **name** as identity. When `gold_fines` becomes `gold_penalties`, a point is born with no past. The cure is the one [aula:rel] teaches for any entity: an identifier that does not change, with the name as an attribute that has dates. While the tool does not do this, changing a name is a change to announce and to record.

The last item creates a conflict with anyone who audits by query. A yearly job runs once every 365 days; if it is a little over a month late, the previous run has already left the system tables. Whoever queries by program sees less than whoever looks at the screen, and may conclude that the job does not exist.

## A path on the map does not prove the data went through
The lesson's graph has no dates. Suppose somebody corrected the register on Tuesday, day 2, and wants to know which dashboards already show the correction.

::: experimento The same map, with and without a calendar
Each run read one table and wrote another on one day. The program compares the reach that ignores the days with the reach that respects their order.
```python rodar
runs = [  # (day, read, written)
    (1, "silver_people", "gold_fines"),
    (2, "bronze_register", "silver_people"),
    (3, "gold_fines", "fines_dashboard"),
    (4, "silver_people", "gold_fines"),
]


def ahead_without_time(start):
    reach = {start}
    for _ in runs:
        for _, read, written in runs:
            if read in reach:
                reach.add(written)
    return sorted(reach - {start})


def ahead_in_time(start, until):
    arrived = {start: 0}
    for day, read, written in sorted(runs):
        if day <= until and read in arrived:
            arrived.setdefault(written, day)
    arrived.pop(start)
    return arrived


print("without time:", ahead_without_time("bronze_register"))
print("up to day 3: ", ahead_in_time("bronze_register", 3))
print("up to day 4: ", ahead_in_time("bronze_register", 4))
```
:::

Without time, everything looks affected. With it, on day 3 only `silver_people` has the correction: the fines table was written on day 1, before it, and the dashboard read that old version. On day 4 the correction reaches the fines, and the dashboard has not run again yet.

The theory of temporal networks has a name for this. In a network with dates, being connected stops being transitive: if $A \to B$ only happens after $B \to C$, nothing passes from $A$ to $C$ [@holme2012, p. 2 of the open version]. The path that counts is the one that **respects time**, with dates in order.

```svg alt="Four-day timeline with four lanes: register, people, fines and dashboard. The correction leaves the register on day 2 for people and reaches fines on day 4. On day 3 the dashboard reads fines, still in the old version" legenda="The correction is the green arrow. Follow it from left to right: on day 3 the dashboard read fines before the correction got there, and kept the old value."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M140 42V244" stroke="#2b3444" stroke-width="2"/><text x="140" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">day 1</text><path d="M210 42V244" stroke="#2b3444" stroke-width="2"/><text x="210" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">day 2</text><path d="M280 42V244" stroke="#2b3444" stroke-width="2"/><text x="280" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">day 3</text><path d="M350 42V244" stroke="#2b3444" stroke-width="2"/><text x="350" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">day 4</text><text x="10" y="75" font-size="15" fill="#e6edf3" text-anchor="start">register</text><path d="M108 70H384" stroke="#334155" stroke-width="2"/><text x="10" y="125" font-size="15" fill="#e6edf3" text-anchor="start">people</text><path d="M108 120H384" stroke="#334155" stroke-width="2"/><text x="10" y="175" font-size="15" fill="#e6edf3" text-anchor="start">fines</text><path d="M108 170H384" stroke="#334155" stroke-width="2"/><text x="10" y="225" font-size="15" fill="#e6edf3" text-anchor="start">dashboard</text><path d="M108 220H384" stroke="#334155" stroke-width="2"/><path d="M140 120L140 164M143.9 155.9L140 164L136.1 155.9" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M280 170L280 214M283.9 205.9L280 214L276.1 205.9" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M210 70L210 114M213.9 105.9L210 114L206.1 105.9" fill="none" stroke="#34d399" stroke-width="2.5" /><path d="M350 120L350 164M353.9 155.9L350 164L346.1 155.9" fill="none" stroke="#34d399" stroke-width="2.5" /><path d="M210 120H350" stroke="#34d399" stroke-width="5"/><circle cx="280" cy="220" r="7" fill="#fb8b8b"/><circle cx="350" cy="170" r="7" fill="#34d399"/><circle cx="210" cy="120" r="7" fill="#34d399"/><text x="272" y="264" font-size="15" fill="#fb8b8b" text-anchor="middle">read the old version</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M210 70V120H350V170"/></circle></svg>
```

Two lineages come out of this, and the team needs both. The **design** one answers for future impact: if I change this, what may be hit? The **run** one, with version and time, answers for the past: this number, published on Wednesday, was made from which version? Goods already kept the first and the last time each dependency was seen [@goods2016, p. 5]. Table formats with versions, the theme of [aula:viagem], make it possible to note the exact version that was read.

## Taking part is not being to blame
Finding the source rows does not close the investigation either.

::: experimento Six rows in the lineage, one responsible
The average fine rose to 207.50. The lineage returns all six rows. The program measures how much the average would change without each one.
```python rodar
fines = {"f1": 12, "f2": 15, "f3": 11, "f4": 14, "f5": 1180, "f6": 13}


def mean(values):
    return sum(values) / len(values)


total = mean(fines.values())
print("average on the dashboard:", round(total, 2))
print("lineage of the average:", sorted(fines))
print("how much the average changes without each row:")
for name in fines:
    rest = [v for n, v in fines.items() if n != name]
    print(f"  {name}: {mean(rest) - total:+8.2f}")
```
:::

All six are sources with equal right, and one of them pulls almost 200 pounds. Lineage **limits where to search**; influence **orders the search**. Removing one row at a time is the most direct measure, and it fails when two wrong rows hide each other. Schabasser reports the same tension from the side of volume: the fine lineage of a large job may be bigger than the data itself [@schabasser2024, p. 62].

## The point painted red had a name and an extension number
The library network, the people and the numbers in this scene are fictional.

Monday, 8.52 am. The fines dashboard woke up 74% higher: £14,640, against £8,400 on Friday. Tainan, from the data team, walked backwards along the graph and nine minutes later wrote in the general channel, with 140 people in it: "We found the origin. The error comes from Registration". Underneath was the image from the catalogue, with one point in red and what the catalogue shows beside every point: *owner: Iolanda, extension 212*.

By eleven, three directorates had rung 212.

At four in the afternoon the cause turned up. On Friday, Tainan's own team had changed the cleaning step that turns `register` into `people`. An empty field, which meant "exemption under review", had started to become "not exempt". That was 312 people, at £20 each: the £6,240 difference. The register had not changed a line. **The defect was in the arrow, and the red was on the point.**

Tainan corrected the rule and said so in his own team's channel, with nine people in it. On Tuesday, Iolanda wrote: "Take my tables off the map. Anyone who needs to know what depends on me can ring me".

### What the map loses when a point hides
She was entitled to ask. The tables belong to her area, and whoever lacks permission sees a closed point and stops there. Gilmar, from loans, only understood the size of the request when he simulated it.

```python rodar
feeds = {
    "register": ["people"],
    "loans": ["fines", "active"],
    "people": ["fines", "active"],
    "active": ["letters", "bid"],
    "fines": ["fines_dashboard", "collection"],
    "bid": ["council_dashboard"],
}
iolandas = {"register", "people", "active"}


def impact(start, closed=frozenset()):
    seen, stack = set(), [start]
    while stack:
        for t in feeds.get(stack.pop(), []):
            if t not in seen and t not in closed:
                seen.add(t)
                stack.append(t)
    return seen


everything = impact("loans")
left = impact("loans", iolandas)
print("open map:  ", len(everything), sorted(everything))
print("closed map:", len(left), sorted(left))
print("vanished:  ", sorted(everything - left))
```

The list of those Gilmar has to warn before changing a code falls from seven to three. The table `active`, which is Iolanda's, goes. So do three things that are not hers and can only be reached through her: the letters to readers, the council bid and the dashboard the council opens. One area's request shortened another's view.

### Four reasons, none of them absurd
**Iolanda** has a team of two. She agreed to put her name in the *owner* field because she was told it would help people with questions. She got three calls from directorates over somebody else's error, and the correction was read by nine people.

**Tainan** had been taken to task the month before for spending two days on a similar case. Nine minutes looked like the right answer to that. He did not write "blame". He wrote "origin", the correct word in the graph, and the directorates read another.

**Gilmar** changes codes every quarter and has already left the council without a dashboard once.

**Samira**, the director, had replied to Monday's message with "excellent, that was quick!".

### Origin in the graph, blame in the head
Why did "the origin is the register" turn into "the register is to blame"? Part of the answer lies in how we share out responsibility along a chain. Vanessa Cheung and colleagues described to people in the United Kingdom crimes in which one person gives the order and another carries it out. In four studies, with 90, 256, 136 and 384 participants, more weight fell on the one who carried it out, the link closest to the harm [@cheung2026, pp. 12, 17, 24, 34 and 42 of the manuscript]. Intention weighed more than closeness. In 2008, David Lagnado and Shelley Channon had already seen ratings of cause and blame rise for intentional actions and for events later in the sequence [@lagnado2008]. Of that last one we read the abstract.

These are stories of crime and accident, judged by outsiders, and not dashboards. The bridge is this lesson's, and it points to a risk on both sides. The graph highlights the **start** of the chain. Intuition highlights the **last person** who touched it. Neither examined the transformation in the middle, which was where the error was born.

Christopher Hood discussed what happens when transparency meets the fear of blame. The result may be the opposite of what was intended [@hood2007], also read in abstract. Iolanda's request is that, at the scale of four desks. A map that exposes without care teaches people to leave the map.

### Three answers to the request
- **Close the tables.** It respects Iolanda and costs Gilmar four warnings he will not even know were missing.
- **Keep it open and ask for patience.** It costs nothing this week. Next quarter, the *owner* field will say "registration-team", a mailbox nobody reads, and no line will say what the empty field meant.
- **Keep it open and change what gets published.** The alert goes out at once and says what is known: "the fines dashboard is wrong, do not use it; the path goes through four tables; next news at 11". A table's name appears only once the cause is confirmed on real cases, and the owner is heard first. The arrow gets an owner too: whoever maintains the transformation. And the correction goes out on the same channel, to the same people, signed by whoever made the mistake.

They chose the third. Tainan wrote to all 140: "On Monday I said the error came from Registration. It did not. I was the one who changed the rule, on Friday. Registration was right". Iolanda left the tables visible and replaced her name with an area rota, with a telephone somebody answers.

The price showed up in May. In a real error by Registration, the conversation with the owner delayed the cause by forty minutes, and the dashboard stood still until then. Samira lost the sentence "in nine minutes we know whose it is". And, months later, one of the directorates was still ringing extension 212 whenever a number looked odd. The correction reached the same people. It did not erase the first image.

::: exercicio Rewrite the 8.52 alert
You have walked backwards along the graph. The enrolment dashboard is 30% below normal, and the path goes through three tables: `applications`, which belongs to the School Office; `classes`, which your team transforms; and `dashboard`. You do not know the cause yet. Write the message to the general channel, in up to five sentences, and the private message to the School Office, in up to three.
:::
::: solucao
**General channel:** "The enrolment dashboard has been about 30% below normal since early this morning. Please do not use the number until further notice; yesterday's, from 6 pm, is on the home page. The data's path has three stages, and we are checking all of them, starting with our own. We do not know the cause yet. Next news at 10.30, even if nothing has changed."

**To the School Office:** "The dashboard has dropped 30%, and `applications` is on the path. That does not mean the error is yours. Has anything changed since yesterday, and could you check three applications that vanished with me?"

**Marking, from 0 to 5.** Says what is wrong and what to use instead (1). Does not name a table or an area as the cause before there is proof (1). Includes its own transformation among the suspects (1). Sets the time of the next news (1). Approaches the owner with a question that can be checked on cases, and not with an accusation (1). Loses a mark for writing "problem at source".
:::

**One step up.** A principal notices that the catalogue asks for an owner for every table and for no arrow, and that every transformation error therefore lands on whoever keeps the data. She changes the form before the next incident. Whoever runs the place rereads her own "excellent, that was quick!". Samira rewarded the speed of pointing, and not of being right, and complained about the previous month's two days without asking what had used them up. The three calls to extension 212 also came from the directors' desks.

## A flawless list of mandatory fields and a loose vocabulary
Brazil's public catalogue offers a documented case. Oliveira examined the Brazilian Open Data Portal in October 2024 and counted 66 metadata fields in use, 46 of them mandatory. Every mandatory field in the official guide was there [@oliveira2024, p. 123]. Even so, the filter by file format showed formats that do not exist, probably typing errors, because the field accepted any text [@oliveira2024, pp. 120-121]. And among the desirable fields she did not find is methodology: precisely how the data was made [@oliveira2024, p. 123].

The case separates two measures that get confused: a field **filled in** and a field that is **useful**. A closed list of values is worth more than a mandatory free-text field. Outside Brazil, Neumaier, Umbrich and Polleres automated this kind of measure across more than 260 portals, with 1.1 million datasets, translating the metadata of three different programs into the DCAT vocabulary [@neumaier2016]. In Brasília, Reis Júnior brought provenance close to publication: an architecture that collects, with the PROV model, the path of a university's open data and publishes it alongside [@reis2020].

## The language model reads the code, and the mark depends on the ruler
Reading code written in several languages is the weak point of parsers. It is tempting to hand the task to a language model. Three recent studies seem to contradict one another.

::: debate More than 97% or less than 60%?
**Li and colleagues (2025)** report more than 97% accuracy on operator-level lineage with a model of 405 billion parameters and elaborate instructions [@li2025, p. 12]. The cases were synthetic, generated by models from scripts, partly from the TPC-H benchmark [@li2025, p. 9]. In the same test, the traditional parser scored 98.62% in Python and 97.23% in SQL [@li2025, p. 12].

**Yin and colleagues (2025)** used 50 production programs from Microsoft, in SQL, Python and C#, with 1,700 lineages annotated by specialists. Their score drops to zero when the set of source columns is not exactly right [@yin2025, pp. 3 and 5].

**Chen and colleagues (2026)**, from the same group and with the same ruler, give 0.58 to GPT-4o and 0.67 to the best model in the table, averaged over pipelines held out for testing [@chen2026, p. 3].
:::

There is no contradiction. What changed was the material (synthetic or from production), the task (one query or a whole program in several languages) and the ruler (accuracy per case or a composite score with zero for an error). The 0.58 does not mean 58% of lineages right. The useful question for your decision is another: **with my code, how often does the model invent a source, and who notices?** The 2026 result also brings a measure of usefulness. An agent that writes SQL got 27.4% of lineage-dependent questions right without receiving the lineage, 75.0% with the lineage extracted by the small model and 100% with the specialists' [@chen2026, p. 4]. Partial lineage helped a great deal, and its error showed up in full in the result.

## The catalogue itself fails
The catalogue is a system in production, with data that ages. The Goods team tells how, on two occasions, it had to switch off the crawlers and the analysis modules for several days, because the catalogue had bloated with entries for temporary data already deleted [@goods2016, p. 8]. Deleting has a cost too: a temporary file may be the only link between two important datasets. If its provenance is lost, there is nothing to recompute it from [@goods2016, p. 11].

And the map gives away secrets. Knowing that `payroll` feeds `redundancy_dashboard` already tells you something. In the Databricks catalogue, whoever has no permission sees a masked point and cannot expand the graph from it [@databrickslin]. The consequence is practical: an impact analysis made by one person shows what **that person** may see. Before a large change, ask somebody who can see everything to run the query.

# agora
## Exercises, from the first step to the qualifying exam
::: exercicio Read the map
An organisation records: `a` feeds `c`; `b` feeds `c` and `d`; `c` feeds `e`; `d` feeds `e`. What are the origins of `e`? What is the impact of `b`? Which table can be deleted without affecting `d`?
:::
::: solucao
Origins of `e`: `a` and `b`, the only points with no incoming edge that reach it. Impact of `b`: `c`, `d` and `e`. For `d`, only `b` matters, so `a`, `c` and `e` can go without affecting it. Careful: `e` depends on `c`, and the question was about `d`.
:::

::: exercicio How accurate does the capture need to be?
A regulatory report sits 10 steps from its origins, along a single path. You want to find each origin with a probability of at least 95%. What capture rate per edge is needed, assuming independence? And if a project shortened the path to 4 steps?
:::
::: solucao
You need $p^{10} \ge 0.95$, so $p \ge 0.95^{1/10} \approx 0.9949$. With 4 steps, $p \ge 0.95^{1/4} \approx 0.9873$. The errors allowed go from 5 to almost 13 in every thousand edges. Shortening the path pays as much as improving the tool, and also reduces the places where the data can be spoiled.
:::

::: exercicio To warn or to prove
People's telephone numbers go into `silver_people`. Table lineage says this table reaches 40 dashboards. The data protection officer asks which dashboards contain a telephone number. What do you answer with what you have, and what do you need to look for?
:::
::: solucao
With table lineage, you can only state the negative side: dashboards **outside** the list receive no telephone number by recorded paths. About the 40, it does not decide. You need column lineage, with direct edges, to find copies and transformations, and with the indirect ones, to find uses in filters and joins. There are two cautions: the search only holds for what was captured, and a telephone number copied into a free-text field changes its name. A sweep of the dashboards' content checks the result by another route.
:::

::: exercicio Estimating what nobody saw
The execution log shows 180 edges. A code analyser finds 150. They have 135 in common. How many edges are there in all? What makes the estimate go wrong?
:::
::: solucao
If the two captures are independent, the share of the code's edges that the log also saw estimates the log's rate: $135/150 = 0.90$. As it saw 180, the total is close to $180/0.90 = 200$. The union has 195, so about 5 would be missing.
```python rodar
log = {f"a{i}" for i in range(1, 181)}
code = {f"a{i}" for i in range(1, 136)} | {f"a{i}" for i in range(181, 196)}

shared = len(log & code)
seen = len(log | code)
estimate = len(log) * len(code) / shared
print("log:", len(log), "| code:", len(code), "| shared:", shared)
print("seen by someone:", seen)
print("estimated total:", round(estimate))
print("capture rate of the log:", round(shared / len(code), 2))
```
Independence usually fails, and always to the same side. What is hard for one tool tends to be hard for the other, and a spreadsheet exported by hand escapes both. The captures come out too alike, and the sum **underestimates** the total. Read 200 as a floor.
:::

::: exercicio Two counts, one inside the other
A museums foundation is about to switch off a server with 340 tables. Following the code of the reports, lineage reaches 72. The record of reads over five weeks shows 41, and all of them are among the 72. (a) Which tables do you take? (b) What error does each method make? (c) Seven of the 72 exist only on the old server and come from no source. What are they? The numbers are made up.
:::
::: solucao
**(a)** The 72, with the difference handled separately. The 31 that the code mentions and nobody read are questions, and not rubbish.

**(b)** The code counts reports nobody opens any more. The record misses what did not run in five weeks, such as the annual accounts. The errors point in opposite directions, and that is why one list fitting inside the other gives confidence: if a read **outside** the 72 turned up, there would be a consumer the code does not show, and the larger list would fall. Here, both methods can fail together in one case: the query made by hand, once a year.

**(c)** They are probably a result, and not a source: tables calculated right there, whose recipe lives in a program on the server. Copying the content takes a number frozen in time. You need to take the recipe and rebuild them at the destination. Confirm it with whoever maintained the program before calling them a result.

What remains to be written next to the list is the blind spots: what the tracing does not open, and which period the reads do not cover. A forgotten table can come in later. A blind spot nobody wrote down becomes a surprise.
:::

::: exercicio Two equal queries, two histories
Consider $Q(x,y) \leftarrow R(x,y)$ and $Q'(x,y) \leftarrow R(x,y), R(x,z)$. In $R$ there are $(1,2)$, with label $t$, and $(1,3)$, with label $u$. Work out the expression for $(1,2)$ in both. Show that they give the same answer to "does the row exist?" and different answers to "how many times?".
:::
::: solucao
In $Q$, the expression is $t$. In $Q'$, $z$ can be 2 or 3, and the expression is $t \cdot t + t \cdot u$. The example is the one in Cheney and colleagues [@cheney2009, pp. 385 and 387].

**Does it exist?** Swap for true or false, with "or" for the sum and "and" for the product: $(t \wedge t) \vee (t \wedge u) = t \vee (t \wedge u) = t$, by absorption. They are equal for any value of $u$.

**How many times?** With $t = u = 1$ in the natural numbers, the first gives 1 and the second gives 2. The queries are equivalent on sets and not on bags. That is why lineage needs to say for which of the two questions it was made.
:::

::: exercicio Qualifying exam: impact without recomputing everything
The catalogue keeps the closure $R^{+}$ of a graph $E$. The new edge $(a, b)$ arrives. (a) Give a formula for the new closure that does not walk the graph. (b) Prove it. (c) Explain why removing an edge has no equally short formula, and what the expression with sums and products offers.
:::
::: solucao
**(a)** Let $P$ be the set of $a$ with everything that reaches $a$, and $S$ the set of $b$ with everything that $b$ reaches. The new closure is $R^{+} \cup (P \times S)$.

**(b)** Every pair in $P \times S$ is connected: go to $a$, use the new edge, carry on from $b$. So it belongs to the new closure. For the other inclusion, take a pair $(x, y)$ in the new closure and a path between them. If the path does not use $(a,b)$, the pair was already in $R^{+}$. If it does, consider the stretch before the **first** use: it goes from $x$ to $a$ with old edges only, so $x \in P$. The stretch after the **last** use goes from $b$ to $y$ with old edges only, so $y \in S$. The argument also holds when there are cycles.

**(c)** On removing $(a,b)$, a pair in $P \times S$ may still be connected by another path, and the closure does not keep how many paths there were. You have to search again or to have kept more. With one expression per pair, in a graph without cycles, removal is swapping the edge's label for 0 and seeing whether the result is 0: the swap commutes with the query. The price is the size of the expression, which grows with the number of paths.
:::

## A research plan that fits in a month
**Question.** What fraction of a team's real lineage does its catalogue see, and where are the holes?

1. Choose 5 to 10 published numbers that somebody uses to decide. Draw them at random; do not choose the tidiest.
2. For each, rebuild the lineage with the person who maintains the process, back to the origins. This is the reference, and it errs too: ask a second person to redo two of them.
3. Compare with the catalogue, edge by edge. Count hits, misses and extras, separated by granularity.
4. Classify each miss: changed name, manual file, language not read, outside the window, no permission.
5. Report the fraction of edges **and** that of complete paths back to the origin. The second is the one the decision uses.

**Threats to validity.** There are few cases, from a single team. Whoever does the rebuilding may copy the catalogue without meaning to, so do step 2 before opening it. And lineage changes during the study: fix a date.

# lembrar
## What is settled and what is still argued about
**How far we read.** Of this lesson's 31 works, five were read only in abstract: those by Koesten and colleagues, by Neumaier and colleagues, by Reis Júnior, by Lagnado and Channon and by Hood. The others were read in full or in the parts each reference states.

Walking the graph is settled. For queries of selection, projection, join and union, row-level theory is mature. What remains in dispute lies at the edges: aggregation, code that is not SQL, cost and, above all, people.

One criterion helps to separate promise from capability. Always ask about four things: the **granularity** (table, column or row), the **type of edge** (direct, indirect), the **time** (design or run, and kept for how long) and the **coverage** (measured how, against which reference). Whoever can answer all four knows what they bought.

::: aberto Row lineage in queries with aggregation and conditions
**State.** The work of Sen and colleagues, from 2026, defines the provenance of queries with `HAVING` in semirings with a difference and implements it in ProvSQL, with performance the authors call viable on a real dataset [@sen2026, p. 1].
**How to investigate.** Measure time and size of the expressions on the queries your organisation does run, and not only on those of a benchmark.
**Threat.** A small dataset hides the growth of the expressions.
**What would change the conclusion.** A cost close to that of the query without lineage, under large loads, would move fine lineage from exception to default.
:::

::: aberto Extraction from code in several languages
**State.** Chen and colleagues point to evaluation with separate families of pipelines, and to signals from the graph and the execution rather than only the text of the answer, as next steps [@chen2026, p. 4].
**How to investigate.** Combine what the model reads with what the execution records. Where the two disagree, call a person. Measure how many disagreements were the model's error and how many were code that no longer runs.
**Threat.** Similar programs in training and in testing inflate the score.
**What would change the conclusion.** A model that says "I don't know" at the right moment is worth more than a few points of average.
:::

::: aberto What makes a dataset important
**State.** Goods uses the number of dependants as a sign of importance and warns that it over-favours data consumed indirectly by many processes, even when useless to most people. The authors treat the factors of importance as a research problem [@goods2016, p. 9].
**How to investigate.** Compare the order given by the graph with people's choices in real tasks, in more than one organisation.
**Threat.** Past use reinforces itself: what appears first gets used more.
**What would change the conclusion.** A signal independent of use, such as certification by the owner, that predicts the choice better.
:::

::: limite What we did not find
In this search, we did not find an independent study that measures, across several companies, the fraction of real lineage that commercial products capture. The percentages in this text come from research prototypes or from the authors' own tests. Absence from the search does not prove the study does not exist.
:::

## For Monday
1. Choose a number that somebody uses to decide. Walk backwards to the origin, with the catalogue and with a person. Note where the two disagree.
2. Along the same path, write who owns each table **and who maintains each arrow**. The arrows are usually empty.
3. Ring one of the owners. Does she know her name is there?
4. Read the last error message your team published. Did it point to an area before there was proof? Was the correction read by the same people?

## The sentence to take away
In the lesson, backwards is the cause and forwards is the impact. Now there is room for a third part: **and the map has its own margin of error, which grows with every step.** Whoever presents a lineage should say how far it can see. It is the same care that the next lesson asks for every single statement, with a source and a date.
