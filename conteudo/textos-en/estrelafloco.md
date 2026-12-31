# ideia
## Three decisions arrive at the meeting under one name
The short part separated two questions: what shape the dimension has and what gets built first. In practice there is a third one, hidden behind the other two: **where the detail lives**.

| Decision | One side | The other side |
|---|---|---|
| Shape of the dimension | star: the whole hierarchy on the product row | snowflake: one table per level |
| Order of construction | one process at a time, all the way to the dashboard | an integrated base before the dashboards |
| Home of the detail | in the dimensional model, next to the summaries | in the normalised base; the slices come out of it |

The three are independent. You can have a central base in third normal form that delivers stars, or processes delivered one by one with snowflaked dimensions. "We are Kimball" and "we are Inmon" describe ready-made bundles of these answers. Ask for all three, and much of the argument ends in the first half hour.

Margy Ross, on Kimball's side, places the dispute in the last two rows of the table. For her, the fundamental differences are the requirement for a normalised structure before the dimensional model and the treatment of the finest data [@ross2004]. The shape of the dimension isn't even on the list.

## The shape has an exact definition
::: definicao Hierarchy, star and snowflake
A **hierarchy** is a chain of rules $A_0 \to A_1 \to \dots \to A_k$: each product has one category, and each category has one department. In the **star**, one table holds $A_0, A_1, \dots, A_k$ together. In the **snowflake**, there is one table for each arrow, linked to the next by a key.
:::

The arrows are the functional dependencies from [aula:normal]. Read this way, the star stops at second normal form, because department depends on category, which isn't a key. The snowflake goes on to the third.

Mark Levene and George Loizou gave the snowflake a theory of its own in 2003. For them, the schema is a tree with the fact at the root, and the star is the special case in which the tree has **height one** [@levene2003, p. 9]. They proved that, in a well-formed snowflake, each table can be updated on its own, as long as the references still hold, without the whole contradicting itself [@levene2003, p. 4 and 13]. That is the guarantee the star in the short part didn't have when someone wrote "books" in lower case.

They end with a sentence that defenders of the snowflake seldom quote. Since the fact dominates the size of the database, it isn't clear that normalising the dimensions makes up for the loss of simplicity [@levene2003, p. 19].

## Between the single table and the snowflake there is a scale
Daniel Moody and Mark Kortink show that star and snowflake are two points on a longer line. They start from the normalised model and apply one operation, **collapsing the hierarchy**: copying the level above into the level below. The more you collapse, the fewer tables and the more repetition [@moody2000, p. 5-6 and 5-11].

```svg alt="Five shapes in order: from one flat table, with much repetition, to the snowflake, with many tables and none" legenda="Each row is a point on Moody and Kortink's scale. The numbers of squares and circles are illustrative: they show the direction of the trade, not a measurement."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="150" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">tables</text><text x="300" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">repetition</text><text x="136" y="58" fill="#6aaeff" font-size="15" text-anchor="end" font-weight="700">one flat table</text><rect x="150" y="44" width="10" height="18" rx="2" fill="#6aaeff"/><circle cx="306" cy="53" r="6" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="322" cy="53" r="6" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="338" cy="53" r="6" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="354" cy="53" r="6" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="370" cy="53" r="6" fill="none" stroke="#6aaeff" stroke-width="3"/><text x="136" y="96" fill="#34d399" font-size="15" text-anchor="end" font-weight="700">terraced</text><rect x="150" y="82" width="10" height="18" rx="2" fill="#34d399"/><rect x="163" y="82" width="10" height="18" rx="2" fill="#34d399"/><rect x="176" y="82" width="10" height="18" rx="2" fill="#34d399"/><circle cx="306" cy="91" r="6" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="322" cy="91" r="6" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="338" cy="91" r="6" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="354" cy="91" r="6" fill="none" stroke="#34d399" stroke-width="3"/><text x="136" y="134" fill="#facc15" font-size="15" text-anchor="end" font-weight="700">star</text><rect x="150" y="120" width="10" height="18" rx="2" fill="#facc15"/><rect x="163" y="120" width="10" height="18" rx="2" fill="#facc15"/><rect x="176" y="120" width="10" height="18" rx="2" fill="#facc15"/><rect x="189" y="120" width="10" height="18" rx="2" fill="#facc15"/><rect x="202" y="120" width="10" height="18" rx="2" fill="#facc15"/><circle cx="306" cy="129" r="6" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="322" cy="129" r="6" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="338" cy="129" r="6" fill="none" stroke="#facc15" stroke-width="3"/><text x="136" y="172" fill="#c084fc" font-size="15" text-anchor="end" font-weight="700">star cluster</text><rect x="150" y="158" width="10" height="18" rx="2" fill="#c084fc"/><rect x="163" y="158" width="10" height="18" rx="2" fill="#c084fc"/><rect x="176" y="158" width="10" height="18" rx="2" fill="#c084fc"/><rect x="189" y="158" width="10" height="18" rx="2" fill="#c084fc"/><rect x="202" y="158" width="10" height="18" rx="2" fill="#c084fc"/><rect x="215" y="158" width="10" height="18" rx="2" fill="#c084fc"/><circle cx="306" cy="167" r="6" fill="none" stroke="#c084fc" stroke-width="3"/><circle cx="322" cy="167" r="6" fill="none" stroke="#c084fc" stroke-width="3"/><text x="136" y="210" fill="#f472b6" font-size="15" text-anchor="end" font-weight="700">snowflake</text><rect x="150" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="163" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="176" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="189" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="202" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="215" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="228" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="241" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="254" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="267" y="196" width="10" height="18" rx="2" fill="#f472b6"/><text x="300" y="210" fill="#a9b7c6" font-size="15" text-anchor="start">none</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="0s" repeatCount="indefinite" path="M143 40V232"/></circle><text x="200" y="254" fill="#a9b7c6" font-size="15" text-anchor="middle">collapse goes up; split goes down</text></svg>
```

The fourth point on the scale is a proposal of their own, the **star cluster**: a star that only splits into another table the piece of hierarchy that two dimensions share [@moody2000, p. 5-9]. "Line by line" shows why that piece deserves special treatment. For the authors, neither extreme, pure star or pure snowflake, is the best answer.

## Each school tells a weaker version of the other
It is worth reading both sides at the source, because the portrait each one paints of the other is what usually reaches meetings.

**Bill Inmon** returned to the subject in December 2025. For him, the essence of the corporate factory is having one place that gives the final word on which data is right, and that place is the only supplier of the slices. He admits that this is slow and laborious. He describes the first version of Kimball's architecture as copying data from the applications, quickly and without integration, and says that conformed dimensions came later and cover only some of the attributes [@inmon2025].

**Margy Ross** was already answering that in 2004. For her, Kimball's work plans the agreement between areas from the beginning. Normalising, in itself, puts no pressure on anyone to resolve differences: a model in third normal form can hold three customer registers that don't talk to one another. And storing the detail twice is expensive [@ross2004].

The two agree on one point, and it is worth more than the dispute: slices made by each area, with nothing agreed, don't last.

::: debate What each side is right to fear
**Inmon fears** that "we'll integrate later" never comes. The conformed dimension depends on an agreement that nobody is obliged to make, and [aula:conforme] shows why it fails.

**Ross fears** that the perfect base is built for nobody. She measures success by use, not by the quality of the model.

Both sell courses, books and consultancy. Neither text offers a measurement.
:::

## Neighbours it gets confused with
- **One wide table.** It is the left end of the scale. How much space it takes in real systems is in [aula:oltp].
- **Bronze, silver and gold**, in [aula:medallion]. They say what has been checked at each layer, not the shape of the tables.
- **Data mesh**, in [aula:mesh2]. It changes who the owner is; each owner still chooses the shape.
- **Data Vault**, in [aula:vault]. It is another answer for the integrated base: instead of deciding who is right before storing, it stores what each system said.

# imagine
## The pipes get the price right and the water wrong
The town with ten districts shows the trade well. Whoever digs the whole network pays for months before the first tap. Whoever goes district by district opens taps early and depends on everyone using the same pipe.

The picture misleads in three places.

**Water is the same everywhere.** Data isn't. The pipe can fit perfectly and bring a different definition of "customer" from each district. The size of the pipe is the cheap part of the agreement.

**A buried pipe is expensive to replace.** A star generated by a program can be deleted and rebuilt the same night, if the source is still kept. That makes the second strategy less risky than the roadworks suggest, and only while nobody edits the star by hand.

**Nobody asks who lives in the last district.** The order of deliveries is a decision about people. Whoever comes tenth spends years carrying buckets. The part "Watch it run" turns that wait into a calculation.

# preveja
## Three bets before you go on
1. What share of the space do you save by turning a dimension of 10 thousand products into a snowflake?
2. Do people understand a star better than an ordinary relational model? By how much?
3. One team delivers each area in two months. Another spends six months on the base and then one month per area. With eight areas, who finishes first? And who made the areas wait less?

The third has an answer that looks like a contradiction. It is in the next part.

## The space a snowflake saves is nearly always small
The star repeats the names of the upper levels on each member of the dimension. The cost is the number of members times the size of the names, and the number of sales doesn't enter into it.

```python rodar
def surplus(members, facts, name_bytes, fact_bytes=40):
    repeated = members * name_bytes
    total = facts * fact_bytes + members * (60 + name_bytes)
    return repeated, repeated / total


cases = {
    "products, 10 thousand": (10_000, 50_000_000),
    "customers, 2 million": (2_000_000, 50_000_000),
    "customers, 40 million": (40_000_000, 50_000_000),
}
for name, (members, facts) in cases.items():
    bytes_, share = surplus(members, facts, name_bytes=40)
    print(f"{name:<22}{bytes_ / 1e6:>8,.1f} MB{share:>8.2%}")
```

The sizes are made up and leave out compression. In the common case, the saving is two hundredths of one per cent. It only matters when the dimension has almost as many rows as the fact. Ney de Carvalho, in a 2003 master's dissertation at the Federal University of Pernambuco, in Brazil, reports the same criticism with Kimball and Ross's figures: dimensions would take less than 10% of the space, and the snowflake's saving wouldn't reach 1% [@carvalho2003, p. 55].

Anyone who defends the snowflake on disk space is using the weakest argument it has.

## "The star is easier to understand" was tested, and didn't win
The Kimball Group recommends avoiding snowflakes because people would find them hard to understand and navigate [@kimballfloco]. It is the opinion of people who have seen many projects. David Schuff, Karen Corral and Ozgur Turetken compared the star with the traditional relational schema in an experiment. The type of schema made no significant difference to how well people recognised what the model contained. In the task of **proposing changes** to the model, the relational one did slightly better. The authors note that this contradicts earlier findings [@schuff2011].

We read only the abstract, which doesn't say how many people took part or who they were. Nor does the study compare star with snowflake, or measure people who write queries every day. It removes the certainty from the claim; it doesn't reverse it. The experiment by Bowen and colleagues, in [aula:normal], points the other way: more expressiveness and more size made queries worse.

The practical rule that remains: don't decide on behalf of other people's understanding without showing both drawings to three of those who will use them.

# rodar
## Three joins don't cost three times one
In the bookshop example, the star made one join and the snowflake made three. Did the work triple too? It depends on the order.

Count **lookups**: each time a row needs to find its match in another table. If the query starts from the sales and climbs, each sale makes three lookups. If it starts from the tip, it first assembles the whole dimension, which is small, and each sale looks up once.

::: teorema A snowflake resolved first costs almost the same
Let $F$ be the number of facts and $D_0, D_1, \dots, D_k$ the number of rows at each level of the hierarchy, from the finest to the highest. Walking the hierarchy from the facts costs $(k+1)F$ lookups. Assembling the dimension first costs $D_0 + D_1 + \dots + D_{k-1}$ lookups, plus $F$.
:::
::: demonstracao
In the first case, each fact looks up the product, then the category, and so on up to level $k$: that is $k+1$ lookups per fact. In the second, each row at level $i$, with $i < k$, looks up its parent once. The result has one row per member of the finest level, and each fact looks into it once. The choice is between multiplying $F$ and adding up the levels.
:::

```python rodar
import duckdb

b = duckdb.connect()
b.execute("""
CREATE TABLE department AS SELECT range AS id FROM range(5);
CREATE TABLE category AS SELECT range AS id,
  range % 5 AS department_id FROM range(50);
CREATE TABLE product AS SELECT range AS id,
  range % 50 AS category_id FROM range(2000);
CREATE TABLE sale AS SELECT range % 2000 AS product_id,
  range % 7 AS amount FROM range(200000);
""")


def rows(table):
    request = f"SELECT count(*) FROM {table}"
    return b.execute(request).fetchall()[0][0]


s, p, c = map(rows, ("sale", "product", "category"))
print("sale first:     ", f"{s + s + s:>7,} lookups")
print("dimension first:", f"{c + p + s:>7,} lookups")
print("star:           ", f"{s:>7,} lookups")
```

That is 202,050 against the star's 200,000: 1% more. The program counts rows and applies the formula; it doesn't measure time. The difference you feel in a database comes from elsewhere: from whether the optimiser **finds** the good order.

Recent research has taken much of the weight off that part. Bailu Ding and colleagues studied star and snowflake queries with filters that discard rows early. Under assumptions they state (unique keys on the dimension side, filters without error, one family of plans), the best order is among $n + 1$ candidates, instead of a number that grows exponentially. The result is the same for both shapes [@ding2020, p. 5 and 7]. Junyi Zhao and colleagues put into DuckDB a technique that shrinks the tables before joining them. Among random orders of the same query, the worst took at most 1.6 times as long as the best, for queries without cycles, which include stars and snowflakes [@zhao2025].

This doesn't mean that your database already does it. It means that "snowflakes are slow" has become a statement about a product and a version, not about the shape. Measure it on yours.

## Whoever starts with the base may finish first and make people wait longer
Now the order of construction. A small model shows what is at stake.

- **Base first.** The base takes $B$ months. After that, each area takes $h$ months, because the data is already integrated.
- **In parts.** There is no base. Each area takes $k$ months, with $k > h$, because each one redoes a piece of the integration.

Measure two things: the month in which the last area receives its delivery, and the **total waiting**, the sum of the months each area spent with nothing.

::: teorema Two different break-even points
With $m$ areas delivered in a queue, base first **finishes** sooner when $m > \dfrac{B}{k-h}$. It only has lower **total waiting** when $m > \dfrac{2B}{k-h} - 1$.
:::
::: demonstracao
Area number $i$ receives in month $B + hi$ in one case and $ki$ in the other. For the last one, $i = m$, and $B + hm < km$ is equivalent to $m > B/(k-h)$. Adding up for $i$ from 1 to $m$, the waits are $mB + h\frac{m(m+1)}{2}$ and $k\frac{m(m+1)}{2}$. The first is smaller when $mB < (k-h)\frac{m(m+1)}{2}$, that is, $m + 1 > \frac{2B}{k-h}$.
:::

```python rodar
def waiting(areas, base, per_area):
    return sum(base + per_area * i for i in range(1, areas + 1))


print("areas  end: base  parts   waiting: base  parts")
for m in (2, 5, 6, 8, 11, 14):
    end_b, end_p = 6 + 1 * m, 2 * m
    wait_b, wait_p = waiting(m, 6, 1), waiting(m, 0, 2)
    print(f"{m:>5}{end_b:>11}{end_p:>7}{wait_b:>16}{wait_p:>7}")
```

```svg alt="Two bands by number of areas. The base finishes first beyond 6 areas and only makes areas wait less beyond 11" legenda="Between the dashed lines, both schools are right at the same time: one looks at the end of the works, the other at the waiting."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="40" y="60" width="132" height="52" fill="#34d399"/><rect x="172" y="60" width="198" height="52" fill="#6aaeff"/><rect x="40" y="150" width="242" height="52" fill="#34d399"/><rect x="282" y="150" width="88" height="52" fill="#6aaeff"/><text x="40" y="50" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">who finishes first</text><text x="40" y="140" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">who makes areas wait less</text><text x="106.0" y="92" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">in parts</text><text x="227.0" y="92" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">base</text><text x="106" y="182" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">in parts</text><text x="326.0" y="182" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">base</text><path d="M172 60V120M282 60V120M172 150V212M282 150V212" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="172" y="232" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">6</text><text x="282" y="232" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">11</text><text x="227.0" y="232" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">dispute</text><text x="40" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">1</text><text x="370" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">15</text><text x="200" y="256" fill="#a9b7c6" font-size="15" text-anchor="middle">number of areas</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="0s" repeatCount="indefinite" path="M40 218H370"/></circle></svg>
```

With eight areas, the base finishes in month 14 and the parts in month 16. Even so, the areas waited 84 months in total in one case and 72 in the other. That is the answer to the third bet. Between 6 and 11 areas, **both schools are right**: one about the end of the works, the other about the road there. Whoever runs the programme looks at the final date. Whoever runs an area looks at their own tap.

The model belongs to this lesson, and the numbers are made up. It leaves out three things. Long projects are sometimes cancelled, which favours whoever has delivered something. The agreement between areas may change and force parts to be redone, which favours the base. And $k$ isn't constant: with conformed dimensions, the second area reuses what the first one agreed, and $k$ falls towards $h$. Taken literally, conforming is what makes the second strategy pay.

# linhas
## "The same information" holds on two conditions
The Kimball Group says that the flattened dimension contains exactly the same information as the snowflake [@kimballfloco]. The first pass repeated the idea. It is true for the members in use, and it fails in a place that only shows when someone looks for what did **not** sell.

::: teorema When star and snowflake are equivalent
Join the snowflake's tables to form the star. The snowflake can be recovered from it, by projection, if and only if every member of each level has at least one descendant at the finest level.
:::
::: demonstracao
The join keeps the products, each with its category and its department, assuming no reference is missing. Projecting the star onto (category, department) gives back the pairs that have some product.

**If** every member has a descendant, no pair is missing. None is left over, because each row of the star came from pairs that exist in the snowflake. **Only if:** when a department has no product, it appears on no row of the star. The snowflake with that department and the snowflake without it generate the same star, and nothing in the star says which one it came from.
:::

```sql rodar
CREATE TABLE department AS SELECT * FROM (VALUES
  (1, 'Books'), (2, 'Stationery'), (3, 'Records')) AS t(id, name);
CREATE TABLE product AS SELECT * FROM (VALUES
  (1, 'Novel', 1), (2, 'Poetry', 1), (3, 'Notebook', 2))
  AS t(id, name, department_id);

CREATE TABLE star AS
SELECT p.id, p.name, d.name AS department
FROM product AS p JOIN department AS d ON d.id = p.department_id;

SELECT d.name AS department, count(s.id) AS products_in_star
FROM department AS d LEFT JOIN star AS s ON s.department = d.name
GROUP BY d.name ORDER BY d.name;

DELETE FROM star WHERE id = 3;
SELECT DISTINCT department FROM star ORDER BY department;
```

Records exists, has people hired and has no product yet. The star doesn't know about it. When the last notebook leaves the register, stationery disappears too. These are the insertion and deletion anomalies from [aula:normal], now on a dashboard: "departments with no sales" comes back empty, and everyone is delighted.

The repair doesn't require a snowflake on the dashboard. It requires the list of departments to exist somewhere besides the star.

## Each arrow of the snowflake is a chance to lose rows
The other side has its defect too. The definition of a hierarchy assumes that every product has a category. The product registered in a hurry doesn't.

```sql rodar
CREATE TABLE sale AS SELECT * FROM (VALUES
  (1, 30), (2, 50), (3, 20), (4, 60)) AS t(product_id, amount);
CREATE TABLE product AS SELECT * FROM (VALUES
  (1, 10), (2, 10), (3, 20), (4, NULL)) AS t(id, category_id);
CREATE TABLE category AS SELECT * FROM (VALUES
  (10, 'Books'), (20, 'Stationery')) AS t(id, dept);

SELECT coalesce(c.dept, 'TOTAL') AS dept, sum(s.amount) AS total
FROM sale AS s
JOIN product AS p ON p.id = s.product_id
JOIN category AS c ON c.id = p.category_id
GROUP BY ROLLUP (c.dept) ORDER BY total;

SELECT coalesce(c.dept, 'no category') AS dept,
       sum(s.amount) AS total
FROM sale AS s
JOIN product AS p ON p.id = s.product_id
LEFT JOIN category AS c ON c.id = p.category_id
GROUP BY ALL ORDER BY total;
```

160 went in, and the first report adds up to 100. Nobody received an error. In the star, the row for product 4 would exist with an empty department, and the sale would appear in a group with no name, ugly and visible.

When a sum for one level can be worked out from the sum for the level below, the field calls it **summarisability**. Carlos Hurtado, Claudio Gutierrez and Alberto Mendelzon dealt with the case in which members of the same level have ancestors of different kinds, and proposed rules that a program can check [@hurtado2005]. We read only the abstract.

In practice there are two remedies. Create a "no category" member at each level, with its own key, so that every reference finds a match. And at each load, check the total by department against the total with no join.

## Two dimensions that share a piece
A customer lives in a city. The shop is in a city too. Flatten both dimensions, and the hierarchy of city, county and region comes to exist twice, filled in by two loads. One day, one of them puts Hexham in another region, and "sales to people from the shop's own region" changes without anyone having moved house.

Moody and Kortink call the point where an entity is an ancestor in two dimensions a **fork**. Their rule: collapse the hierarchy until you find a fork; at the fork, stop and leave a separate table, holding it and everything above it [@moody2000, p. 5-9]. A program can find the forks.

```python rodar
parents = {
    "sale": ["customer", "shop", "product"],
    "customer": ["city", "profile"],
    "shop": ["city"],
    "product": ["category"],
    "category": ["department"],
    "city": ["county"],
}
FACT = "sale"


def above(name):
    found = {name}
    for parent in parents.get(name, []):
        found |= above(parent)
    return found


def forks():
    dims = {d: above(d) for d in parents[FACT]}
    shared = {n for n in set().union(*dims.values()) if sum(n in s for s in dims.values()) > 1}
    return {n for n in shared if not any(n in parents.get(o, []) for o in shared)}


found_forks = forks()
print("separate table:", sorted(found_forks))
apart = set().union(*(above(f) for f in found_forks))
for dim in parents[FACT]:
    print(f"{dim}:", sorted(above(dim) - apart))
```

```svg alt="Sale points to customer, shop and product; customer and shop point to the same city, which goes to a separate table" legenda="Follow the dots: two different paths reach the city. That is where collapsing stops. Product shares nothing and stays whole on one row."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M170 226L78 176M200 226V176M230 226L322 176M78 140L125 96M200 140L155 96M140 60V50" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><rect x="150" y="226" width="100" height="36" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200.0" y="249.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">sale</text><rect x="28" y="140" width="100" height="36" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="78.0" y="163.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">customer</text><rect x="150" y="140" width="100" height="36" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200.0" y="163.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">shop</text><rect x="272" y="140" width="100" height="36" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="322.0" y="163.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">product</text><rect x="90" y="60" width="100" height="36" rx="7" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><text x="140.0" y="83.5" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">city</text><rect x="90" y="14" width="100" height="36" rx="7" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="140.0" y="37.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">county</text><text x="208" y="84" fill="#f472b6" font-size="15" text-anchor="start" font-weight="700">fork: two arrows</text><text x="208" y="38" fill="#f472b6" font-size="15" text-anchor="start">a separate table</text><text x="262" y="250" fill="#c084fc" font-size="15" text-anchor="start">all on one row</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="3s" begin="0s" repeatCount="indefinite" path="M170 226L78 176V140L125 96"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" begin="-1.5s" repeatCount="indefinite" path="M200 226V140L155 96"/></circle></svg>
```

Product, category and department stay on a single row. City and county go out to one table, and both dimensions point to it. It is a snowflake in a single place, put there for a reason you can write in one sentence. The authors point out that a view can give the full star back to whoever is querying [@moody2000, p. 5-10].

## With history, the snowflake's advantage disappears
The challenge in the short part counted two rows to change in the star and one in the snowflake. That count holds when you **overwrite**. If the dashboard needs to show the name that held on each date, with a new version for each change ([aula:scd]), it turns the other way.

::: teorema The new version runs down the hierarchy
Suppose each fact reaches the hierarchy only by equality of keys, and that a new version receives a new key. If a member gains a version and old facts must stay on the previous one, every descendant of it that has facts on both sides of the date also needs a new version.
:::
::: demonstracao
Take a product with one fact before and one after the department's change. The two facts need to reach different versions of the department. If both used the same product key, they would follow the same path of equalities and reach the same department. So the product keys differ, and there are two versions of the product. The same argument holds for the category in the middle of the path.
:::

```python rodar
def versions(children, node):
    return 1 + sum(versions(children, c) for c in children.get(node, []))


def hierarchy(categories, products):
    children = {"Books": [f"c{i}" for i in range(categories)]}
    for c in list(children["Books"]):
        children[c] = [f"{c}-p{i}" for i in range(products)]
    return children


for categories, products in ((2, 1), (12, 50), (40, 200)):
    children = hierarchy(categories, products)
    print(
        f"{categories * products:>5} products:",
        f"star {categories * products:>5},",
        f"snowflake {versions(children, 'Books'):>5}",
    )
```

```svg alt="Two identical snowflakes. When overwriting, only the department changes. When keeping history, the department, two categories and four products get a new row" legenda="The squares at the bottom are products. A filled box is a row written. With one key per version, the change at the top runs down to the last level."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="100" y="24" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">overwrite</text><text x="300" y="24" fill="#f472b6" font-size="16" text-anchor="middle" font-weight="700">keep the history</text><path d="M100 74L54 110M100 74L146 110M54 146L34 184M54 146L76 184M146 146L124 184M146 146L166 184" stroke="#a9b7c6" stroke-width="2"/><rect x="54" y="38" width="92" height="36" rx="7" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="100.0" y="61.5" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">department</text><rect x="12" y="110" width="84" height="36" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="54.0" y="133.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">category</text><rect x="104" y="110" width="84" height="36" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="146.0" y="133.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">category</text><rect x="18" y="184" width="32" height="30" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><rect x="60" y="184" width="32" height="30" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><rect x="108" y="184" width="32" height="30" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><rect x="150" y="184" width="32" height="30" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="100" y="240" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">1 row changes</text><path d="M300 74L254 110M300 74L346 110M254 146L234 184M254 146L276 184M346 146L324 184M346 146L366 184" stroke="#a9b7c6" stroke-width="2"/><rect x="254" y="38" width="92" height="36" rx="7" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><text x="300.0" y="61.5" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">department</text><rect x="212" y="110" width="84" height="36" rx="7" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><text x="254.0" y="133.5" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">category</text><rect x="304" y="110" width="84" height="36" rx="7" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><text x="346.0" y="133.5" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">category</text><rect x="218" y="184" width="32" height="30" rx="5" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><rect x="260" y="184" width="32" height="30" rx="5" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><rect x="308" y="184" width="32" height="30" rx="5" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><rect x="350" y="184" width="32" height="30" rx="5" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><text x="300" y="240" fill="#f472b6" font-size="16" text-anchor="middle" font-weight="700">7 new rows</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="0s" repeatCount="indefinite" path="M300 74L254 110V146L234 184"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1.2s" repeatCount="indefinite" path="M300 74L346 110V146L366 184"/></circle></svg>
```

Changing the name of a department with 600 products creates 600 rows in the star and 613 in the snowflake: 1 department, 12 categories and 600 products. If every product sells on both sides of the date, the snowflake never writes less.

There is a way out, which is the theorem's assumption turned inside out: look up the department by a stable key **and a date**. The snowflake writes a single row, and every query then carries a period condition at each level. The work has moved from the load to whoever is asking.

## When the snowflake wins
| Situation | Why split | What to show to whoever queries |
|---|---|---|
| Two dimensions share a piece of hierarchy | one source for both | a view shaped as a star |
| The upper level changes every week and history doesn't matter | one row instead of thousands | a view shaped as a star |
| The dimension is almost the size of the fact | here the space does weigh | the table itself, if measured |
| The upper level has another owner | each owner writes to their own table | a view shaped as a star |
| There are levels with no members below | the star doesn't hold them | a separate list |

Look at the last column. It is nearly always possible to **store** apart and **show** together. The question "star or snowflake?" is usually two: one about writing, another about reading.

# quebre
## Fixing the spelling doesn't fix whoever writes
The repair in the short part generates the star again from the normalised tables. The question that decides whether it lasts is missing: **why did someone edit it by hand?** Nearly always because the dashboard was wrong at four in the afternoon and the proper route would take three days. Removing the permission without shortening the route produces a spreadsheet on the side.

Three questions show whether a star is really derived:
1. If I delete it today, does it come back the same tomorrow?
2. Does anyone have permission to write to it outside the load?
3. When a name is wrong, how many hours does the correction take to reach the dashboard by the official route?

The second is the one teams check. The third predicts what the answer to the second will be in six months.

## What the studies on Kimball and Inmon don't say
The most quoted comparison is Thilini Ariyachandra's. In her 2004 thesis, she interviewed experts and analysed answers from 235 companies with a central store, 105 with a dimensional bus and 44 with independent slices [@ariyachandra2004, p. 238]. The results on success are in [aula:quandovault]: the independent ones came out behind, and no difference appeared between the other two. What matters here is the limits, because the study tends to be used as a judge.

| What you hear | What the study lets you say |
|---|---|
| "Kimball is faster, it's proven" | the central store cost more and took longer, and it also had a wider scope; the author says the difference may come from the scope [@ariyachandra2004, p. 236] |
| "In a hurry, companies choose the bus" | that was the tendency observed, with only marginal significance, below 0.1 [@ariyachandra2004, p. 218] |
| "So the two are equal" | no difference appeared in her measures; the two architectures grew alike over the years [@ariyachandra2004, p. 235] |
| "The study says which one suits me" | the author writes that it doesn't answer that [@ariyachandra2004, p. 248] |

The sample wasn't random, and those who answered had often taken part in the choice. It dates from 2004: column stores and the cloud have changed the price of several parts since then.

An earlier study, by Barbara Wixom and Hugh Watson, heard pairs of people in 111 organisations. Management support, resources, user participation and a capable team appear linked to successful implementation. Varied sources with no standard increase the technical problems [@wixom2001]. We read only the abstract. Notice that the shape of the tables isn't among the factors it tested, so it neither acquits nor convicts it.

## Four mistakes that wear a school's name
**"We are Kimball, so each area makes its own."** That is the bookshop's third option, separate models, with a better name. With no agreed dimension, there is no bus.

**"We are Inmon, so nobody sees anything until the base is ready."** Not even Moody and Kortink, who start from the corporate model, ask for that: they recommend building the central base in stages, from the most important areas on [@moody2000, p. 5-11].

**"Snowflake, because normalised is more correct."** It is correct for writing. Whoever queries receives the map of all the tables and the task of not losing the way.

**"Star, because the Kimball Group says so."** Their text says "in general" when recommending that fixed-depth hierarchies be flattened [@kimballachatada]. A tree of job positions, with no fixed depth, is already outside the advice.

## The dashboard that was ready before the base
The Light Landing hostel group, the people and the numbers in this scene are fictional.

There are three houses and five systems. For ten months, Zuleica has been integrating everything into a central base. Two systems are ready, and nobody outside has seen anything yet. The first dashboard is due four months from now.

Benício looks after bookings. Every Thursday he sets the price of the weekend's empty beds, and he was doing it from memory. Samira, who works with him, got tired of waiting. In three weeks she built a star on her own computer: nights, houses and bed types. It works.

At the partners' meeting the director, Wanda, opened with Samira's number: "74% occupancy". Olavo, from finance, had another one in his hand: 67%.

```sql rodar
CREATE TABLE night AS SELECT * FROM (VALUES
  ('Hills', 120, 78, 12), ('Beach', 160, 118, 10),
  ('Centre', 120, 72, 6)) AS t(house, beds, paid, swaps);

SELECT sum(paid + swaps) AS occupied, sum(paid) AS paid,
       round(100 * sum(paid + swaps) / sum(beds)) AS pct_occupied,
       round(100 * sum(paid) / sum(beds)) AS pct_paid
FROM night;
```

The 28 beds of difference belong to volunteers, who swap work for lodging. For Benício, a bed with someone in it can't be sold. For Olavo, a bed that doesn't pay doesn't settle the loan instalment. Both numbers are right.

Zuleica said, quietly, but everyone heard: "that is what a base is for". Benício replied that he had been hearing that sentence for ten months.

### What each one is defending
**Zuleica** saw, in her previous job, eleven dashboards made by separate areas take two years to reconcile. She doesn't want to give Samira orders. She wants not to live through that again. And she knows that, if each area sorts itself out, the base's budget won't be renewed.

**Benício** loses money every Thursday without a number. He isn't against integrating. He is against being last.

**Samira** did the best work of her year and heard, in front of the partners, that it is a problem. She also hasn't told anyone about something that bothers her: she typed in the region of each house herself, from memory.

**Olavo** kept quiet about one fact. He uses the old spreadsheet and doesn't intend to give it up until someone proves that the new one balances.

### The most common explanation comes before the worst
It is tempting to read Samira's star as a fight over territory. Stefan Klotz and colleagues reviewed 107 publications on systems that departments build on their own. The reasons that appear most are official systems that don't meet the need and a lack of understanding between the department and IT, each in 41% of the texts. Slowness of the central team appears in 21%, and the department's loss of power, in 4% [@klotz2022, p. 23 to 25]. These are percentages of **texts that discuss the theme**, not of cases in the world. They help you choose where to start the conversation.

The same review doesn't side fully with Benício. Lack of integration and data that contradicts itself are among the risks most often cited, in 28% of the texts. Dependence on one or two people who know how to maintain the thing appears too [@klotz2022, p. 24 and 26]. On prohibition, the authors record that the effect may be limited [@klotz2022, p. 25].

### The star moves house
Zuleica could have asked for the dashboard to come down until the base was ready. She would have been right on form and lost the only enthusiastic reader the base had ever had. She could also have left things as they were and hoped. In a year, there would be five stars on five computers.

She called Samira before calling Benício. She asked what Samira would change if she had one more week. Samira told her about the regions. The register of houses, with region and owner, was one of the two things ready in the base. Nobody knew, because nobody had been told.

The agreement took up half a page:
- the star is now generated in the base, with the register of houses from there, and the code keeps Samira's name;
- "occupancy" leaves the vocabulary; **occupied beds**, Benício's, and **paid beds**, Olavo's, stay in the same table;
- the base stops being delivered by system and starts being delivered by dashboard, with bookings first.

The last item is the one that hurts. Laundry and maintenance, which were next, wait another five months. Zuleica went to say so to Ivo, from maintenance, who had lent a person counting on the date. He didn't like it, and he had reason not to.

Samira lost the freedom to change the table on a Thursday afternoon: now there is a review, and it takes up to two days. In August, a correction for a bank holiday didn't make it in time, and three nights were sold at the old price. Benício reminded everyone about it for weeks. In September, the paid beds dashboard matched Olavo's spreadsheet for the first time, and he retired it without announcing it.

::: exercicio Answer the question about three weeks
You lead the central base. The sales department showed the board a dashboard of its own, with a number you know to be incomplete. The director writes: "why did they manage it in three weeks and you haven't?". Answer in up to seven lines.
:::
::: solucao
One version: "Because they chose one question and we chose all of them. Their dashboard answers *how many beds are occupied* well and doesn't yet separate the ones that pay, which is why it differs from finance by 7 points. I propose bringing it into the base in two weeks, with the register of houses that is already ready, and with the name of the person who made it. I am also changing our plan: from now on, each stage ends in a dashboard that someone uses. The cost is that maintenance and laundry move to after March. I need you to confirm that order by Friday, because I had given Ivo another date."

**Marking, from 0 to 5.** Answers the question without defending itself or belittling the other team (1). Explains the difference in the number by what each one counts (1). Uses what the department made and gives the credit (1). Changes something in its own plan, not only in other people's (1). Says who loses with the new order and hands that choice back to whoever can make it (1).
:::

**One step up.** A principal reads "three weeks against ten months" as a warning about the size of their own deliveries, and looks for what is already finished and nobody knows about. Whoever is in charge looks at the question they didn't ask. Wanda approved fourteen months of work and never asked for the date of first use. Then she publicly praised the fastest number without asking what it counted. Both teams learnt from it: one, that integrating earns no applause; the other, that showing before agreeing does.

::: limite What these calculations don't guarantee
The waiting model assumes areas of equal size, delivered one at a time, with no cancellation. The count of lookups doesn't measure time: cache, compression and parallelism are left out. The cascade of versions holds for joins by equality of keys. We didn't find, in this search, a study that built the same set of data by both routes and measured both.
:::

# agora
## Exercises from basic to qualifying level
::: exercicio Separate the three decisions
A team describes what it does: "we load everything into normalised tables, one area at a time. Each dashboard reads a view with the fact and the flattened dimensions. The detail stays in the normalised tables, and the views reach down to it". State the shape, the order and the home of the detail. Is it Kimball or Inmon?
:::
::: solucao
**Shape:** star for those who read, normalised for those who write. **Order:** by area. **Detail:** stored once, in the normalised base, and visible through the dimensional views.

It is neither bundle. It has Inmon's normalised base, Kimball's delivery in parts and the detail reachable in dimensional form, which Ross demands. The name doesn't help. A more useful question is: who agrees what "customer" is when the second area arrives?
:::

::: exercicio Find the fork
A dance school has the fact **class taught**, linked to student, teacher and room. The student lives in a district, and the district has a city. The teacher lives in a district too. The room is in a branch, and the branch is in a city. Which tables leave the star, by Moody and Kortink's rule?
:::
::: solucao
Student and teacher share **district**. Room reaches city by another path, which goes through branch and not through district. So city is also common to the three dimensions.

District is a fork between student and teacher. City receives arrows from district and from branch, and is another fork. Two tables come out: district, and city with whatever is above it. District points to city.

The lesson's program would give only district, because it discards every shared member that has a shared child. It works when the dimensions meet only once. For the general case, count the **arrows** reaching each entity from inside the dimensions: two or more, and it is a fork.
:::

::: exercicio The two break-even points
The base takes 4 months, and each area takes 1 month after it. Without the base, each area takes 3 months. With how many areas does the base finish first? With how many is the total waiting lower? Check with three areas.
:::
::: solucao
It finishes first with $m > 4/(3-1) = 2$. Less waiting with $m > 2 \cdot 4/2 - 1 = 3$. With three areas, the base finishes in month 7 and the parts in month 9. The waiting is $5 + 6 + 7 = 18$ in both cases: an exact tie. Here the two limits almost touch, because integrating in each area comes out very expensive. The smaller the base and the larger the repeated work, the less room is left for the dispute.
:::

::: exercicio Did this star really come from a snowflake?
You have received a flattened dimension and want to recover the tables above. Write the query that says whether this is possible for the arrow category → department, and explain what to do with what it finds.
:::
::: solucao
```sql rodar
CREATE TABLE dim_product AS SELECT * FROM (VALUES
  (1, 'Poetry', 'Books'), (2, 'Novels', 'books'),
  (3, 'Novels', 'Books'), (4, 'Notebooks', 'Stationery'),
  (5, 'Diaries', 'Stationery'), (6, 'Diaries', 'Gifts'))
  AS t(id, category, dept);

SELECT category, list(DISTINCT dept ORDER BY dept) AS depts,
       count(*) AS products
FROM dim_product
GROUP BY category
HAVING count(DISTINCT dept) > 1
ORDER BY category;
```
Novels has two departments because of spelling. Diaries has two by decision: perhaps someone sells diaries as gifts. The first case is corrected at the source. The second says that the arrow doesn't exist, and that department is an attribute of the **product**. Normalising by force would erase that decision. The query points out both in the same way, and only a person tells them apart.
:::

::: exercicio When reuse changes the winner
In the lesson's model, each area without a base takes $k$ months. Now suppose that the extra work shrinks with reuse: area $i$ takes $h + g\,r^{\,i-1}$ months, with $0 < r < 1$. Prove that, if $B \ge \dfrac{g}{1-r}$, the base **never** finishes first, for any number of areas. Apply it to $B = 6$, $h = 1$, $g = 1$ and $r = 0.8$.
:::
::: solucao
Without the base, the last of $m$ areas receives in month
$$ mh + g\sum_{i=1}^{m} r^{\,i-1} = mh + g\,\frac{1 - r^m}{1 - r} < mh + \frac{g}{1-r} $$
With the base, in month $B + mh$. If $B \ge g/(1-r)$, the first expression is smaller for every $m$.

With the given numbers, $g/(1-r) = 5 < 6$. The base never catches up. Without reuse, with $r = 1$, it moved ahead after 6 areas. What decides is $r$, the share of the integration work that each area **still** needs to redo. Conformed dimensions are a name for lowering $r$. If nobody maintains the agreement, $r$ goes back to 1, and the strategy in parts loses its advantage without anyone noticing the moment.
:::

::: exercicio Qualifying level: the planetarium network
A fictional public network has 12 planetariums and five systems: ticket office, school bookings, shop, maintenance and donations. (1) The education office wants, in ten weeks, a dashboard of school visits by region; the renewal of an agreement depends on it. (2) The technical lead estimates 8 months for the base and 1 month per dashboard after that; without the base, 2.5 months per dashboard. He is the one who would lead the base. (3) The map of regions has changed twice this year. Ticket office and bookings use regions, each with its own list. (4) Two planetariums are under building works and had no visits; the council wants to see them in the report. (5) The only person who understands the bookings leaves in four months.

Propose the shape, the order and the home of the detail. Show the calculation and say where it doesn't decide.
:::
::: solucao
**The calculation.** With five dashboards, the base finishes in month $8 + 5 = 13$, and the parts, in $5 \times 2.5 = 12.5$. The break-even point is at $8/1.5 \approx 5.3$ areas. Half a month in thirteen decides nothing: a 10% error in any estimate reverses the result. The waiting does decide: $5 \cdot 8 + 15 = 55$ months against $2.5 \times 15 = 37.5$. And whoever made the estimate has an interest in one of the answers, which doesn't make him dishonest; ask another person for the same estimate.

**Order.** School bookings first, for two independent reasons: the agreement and the person who is leaving. Ten weeks is less than 2.5 months, so the first dashboard has to shrink: visits by region and month, with no shop or ticket office.

**Shape.** Region is a fork between bookings and ticket office, changes often and needs a single list. It stays in a table of its own, with a validity date if the agreement compares periods. Everything else can be flattened. Whoever queries reads a view shaped as a star.

**Planetariums under works.** The star assembled from the visits doesn't show them. The report starts from the list of planetariums, with zero and the reason.

**Home of the detail.** One row per booked visit, stored once. Two answers are defensible: normalised, if the ticket office comes soon after; dimensional, if the agreement is the only certainty. In both cases, keep the raw bookings file from the first week, because the knowledge about it is going away.

**What isn't known.** Whether the map of regions will change again, and who decides. That question is worth more than the choice between the schools.

**Marking, from 0 to 10.** Does both calculations and sees that the final date doesn't decide (3). Puts bookings first for both reasons and cuts the scope (2). Treats region as a separate table, with the reason (2). Shows the two planetariums (1). Notes the interest of whoever estimated without accusing him (1). Asks who decides the map (1). Anyone who answers "Kimball" or "Inmon" and stops there scores below 3.
:::

## Research that fits in three weeks
**Question.** In your organisation, do people who read the dimensions do better with the star or with the snowflake?

**Method.** Choose a dimension with three levels and build both versions, with the same data. Write eight questions: four on reading and four on change ("where would you put this field?"). Draw lots for who starts with which version. Measure right answers and time.

**Data.** From twelve to twenty people who query data at work. Separate those who write SQL from those who use a drag-and-drop tool.

**Threats.** Whoever already uses one of the shapes has a head start. The second version benefits from the first, which is why the order is drawn by lot. With twenty people, only large differences show.

**What would change the conclusion.** If the star wins on reading and loses on change, as the experiment by Schuff and colleagues suggests, keep the split version for those who model and show the joined one to those who ask.

# lembrar
## What is proof, what was measured and what is a choice
| Statement | What kind it is |
|---|---|
| The star gives back the snowflake if, and only if, every member has a descendant | proved in this lesson |
| The base can finish first and make the areas wait longer | proved, within a model with equal areas |
| With history and a key per version, the snowflake doesn't write less | proved, for joins by equality |
| Updating one snowflake table at a time creates no contradiction | proved by Levene and Loizou, with keys and references in order [@levene2003] |
| The star was no more understandable than the relational model | measured in one experiment, read in the abstract [@schuff2011] |
| Bus and central base didn't differ in success | measured by questionnaire, in 2004 [@ariyachandra2004] |
| Avoid the snowflake | recommendation from those who teach the method [@kimballfloco] |
| Who waits first | a choice, and it belongs to whoever is in charge |

**How far we read.** Of this lesson's 14 works, three were read only in the abstract: those by Schuff and colleagues, Hurtado and colleagues, and Wixom and Watson. The texts by Inmon, by Ross and by the Kimball Group come from interested parties, and serve to show what each side defends.

::: debate Does the shape still matter?
**Less than before.** Query plans for snowflake and star have the same complexity under certain assumptions [@ding2020], and there are techniques that make the order of joins almost irrelevant [@zhao2025]. Space was never a good argument. If the view hides the shape, whoever queries doesn't see it.

**It still matters.** Someone writes, someone corrects and someone proposes the next column. The shape decides how many people can change the same name. And a flattened dimension loses, without warning, the member that has no child.

**This lesson's reading.** The argument about speed has aged. The one about who writes hasn't.
:::

## Open questions
::: aberto Where to stop collapsing
Levene and Loizou leave open an efficient algorithm for building schemas in the form they propose, and note that a cost model for deciding the height of the tree is missing [@levene2003, p. 19]. **How to investigate:** record for a month the queries on one dimension and work out the cost of each point on the scale, from the single table to the snowflake. **Threat:** today's queries were shaped by today's form. **Would change the conclusion:** if the cost hardly varies, the choice is left to whoever writes.
:::

::: aberto The same data, two routes
A study is missing that builds the same set by both orders and follows it for years. Ariyachandra suggests testing the fit between architecture and circumstance, instead of looking for the best in general [@ariyachandra2004, p. 248]. **How to investigate:** follow units of the same company that start at the same time with different orders, measuring the month of first real use. **Threat:** the unit in a hurry chooses delivery in parts, and the hurry changes everything else too.
:::

::: aberto How much of the agreement is reused
The exercise showed that the winner depends on $r$, the share of the integration that each new area redoes. We didn't find, in this search, anyone who has measured it. **How to investigate:** in the repository's history, count for each area how many dimension tables were created and how many were only used. **Threat:** reusing a bad dimension also counts as reusing.
:::

## For Monday
Take your team's most used dimension and answer in writing: can it be deleted today and come back the same tomorrow? Is there an upper member it doesn't show? Who corrects a name, and in how many hours?

Then look at the queue of deliveries and ask a question that isn't in any of the books: **who is last, and has anyone told them?**

The next step is [aula:vault], which replaces the question "who is right?" with "who said it, and when?". The comparison of the three models, with the same case, is in [aula:tresmod].
