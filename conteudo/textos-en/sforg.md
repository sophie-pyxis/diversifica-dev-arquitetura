# ideia
## Sharing is a choice made on every floor
The first pass showed two companies in the same table. The technical name for this is **multitenancy**, and whoever rents the space is the **tenant**. The name is used for different things. A research group read the papers in the field up to 2012, gathered 43 definitions and found most of them badly worded or tied to one floor of the system: some spoke of machines, others of databases, others of programs [@kabbedijk2015, p. 14]. The definition they proposed works on any floor.

::: definicao A system with many tenants
A system has this property when several customers share its resources without noticing, to bring the cost down, and each can still configure it as though it were theirs alone. (A paraphrase of the definition by Kabbedijk and colleagues [@kabbedijk2015, p. 17].)
:::

That is three demands together: **share**, **not notice** and **configure**. Remove the third and you are left with a site with many users, where everyone sees the same screens. Remove the first and you are left with one installation per customer. The American standard that defines cloud lists the first among the essential characteristics, under the name of resource pooling [@nist800145, p. 2].

The useful question becomes: *what*, exactly, is shared? Dean Jacobs and Stefan Aulbach compared three answers for the database, in 2007 [@jacobs2007, p. 3-5].

| What is shared | What each customer has alone | What gets better | What gets worse |
|---|---|---|---|
| the machine | a whole database | strong separation; moving a customer out means moving files | few customers per server |
| the database process | their own tables | thousands per server | changing structure becomes a command in the database |
| the table | their own rows | almost no ceiling on customers | separation, statistics and moving out fall to the program |

Salesforce is on the last row. A thesis from the Federal University of Ceará, in Brazil, on databases with many tenants uses it as the example of this model, and recalls the price: the more you share, the more one customer interferes with another [@moreira2014, p. 20 and 21].

Notice who wrote the table. Jacobs and Aulbach did **not** recommend the third row. They thought it went too far, and backed the second [@jacobs2007, p. 5]. The company they themselves call a pioneer had already chosen the opposite. We will come back to that disagreement, because neither side was being stubborn.

## The generic drawer is older than the platform
Storing the name of a field as data was not born with CRM. Medical research records have the same problem: thousands of possible measurements, and only a few for each patient. The field's way out was a table with three columns, *entity, attribute, value*. A 2007 guide sums up the trade in a sentence that holds for this lesson: the data part becomes modest, and the **metadata** part becomes complex [@dinu2007]. The difficulty does not vanish. It moves to another table.

Electronic commerce reached the same place by another road. In 2001, an IBM team told what it had lived through building a marketplace for electronic parts from more than a thousand manufacturers. Each type of part had its own attributes, and new types kept arriving. Storing one row per value set the structure free. In exchange, writing queries became an ordeal, and they built a layer that showed people an ordinary table [@agrawal2001].

It is the same layer you saw on line 3 of the code. But there are two similar designs, and it helps not to mix them:

| | One row per value | One row per record, with drawers (*slots*, in the documentation) |
|---|---|---|
| Common name | pivot table, or entity-attribute-value | universal table |
| Reading a record with 20 fields | join 20 rows | read 1 row |
| Empty field | takes no room | takes a little room |
| Number of fields | no ceiling | the number of drawers |
| In the miniature | does not appear | `mt_data` |

The platform Salesforce describes uses both. Records live in drawers. **Indexes** live in pivot tables, to one side [@weissman2008; @sfvolume, p. 9]. In a moment you will see why.

## What is published and what is a miniature
The public description comes from the company itself, at three moments: the chief architect's talk in 2008 [@weissman2008], the 2009 paper at a database conference [@weissman2009] and the text on the site for architects, which we read on 30 December 2026. That last one is left off the list of works, because the site refused our automatic check of the address; when we use something only it tells, the text says so. The story is the same in all three. None is an independent assessment, and none offers a measurement that an outsider could repeat.

| Statement | Where it comes from |
|---|---|
| every row of the shared tables carries the organisation's identity | official text |
| tables and indexes are physically partitioned by organisation | official text; the talk says *hash* partitioning |
| creating an object or field writes metadata and creates no table | official text |
| the names `mt_objects`, `mt_fields`, `mt_data` | official text, which calls its figure simplified |
| three drawers, types in English, `org_honey` | invented for this lesson |
| how long a query takes | nobody publishes it; ask by measuring |

One caveat on scope. The official guide to large volumes, in the Winter '27 edition, says that the platform keeps separate tables for **standard** fields and **custom** fields, and that a query with both kinds ordinarily needs a join [@sfvolume, p. 7]. Our miniature only has the second kind.

What belongs to other lessons stays there: how much each transaction may spend, in [aula:sflimites]; who sees what inside an organisation, in [aula:sfacesso]; how to take metadata from test to production, in [aula:sfambientes]. And the same idea of a dictionary in another product, with real tables underneath, is in [aula:protheusdic].

# imagine
## What the clothes rail teaches and what it hides
The theatre's rail gets three things right. The item carries the group's label. The hook's number only makes sense with the list in your hand. And adding an accessory means writing on a list.

It hides four others.

- **Nobody runs a hand along the whole rail.** In the theatre, whoever wants a hat looks at every hook. With millions of items, you need a separate notebook that says where each one is. That notebook is the index, and it needs the label too.
- **The hooks run out.** The official description speaks of a number of drawers per row, from `Value0` to `ValueN`. An object does not take fields for ever. The ceiling in your contract is in the documentation on limits: check it before you promise.
- **The other group can fill the corridor.** Their items are apart from yours, and you wait all the same. Separating data and separating performance are two jobs.
- **Someone decides what gets written on the list.** In the theatre, each group has its own. When two groups merge, the list becomes one, and the question "what is a *hat*?" acquires an owner. That is the scene in the practical part.

# preveja
## "If the value is right, so is the comparison"
The drawer stores text, and the first pass warned you to convert before sorting. Filtering carries the same risk, and it is worse: when you sort, the wrong row appears out of place; when you filter, it comes in or drops out in silence. Predict what each query returns when Iara asks for the apiaries with **more than 10 hives**.

```sql rodar
CREATE TABLE mt_data (orgid VARCHAR, objid VARCHAR,
  guid INTEGER, name VARCHAR, value1 VARCHAR);
INSERT INTO mt_data VALUES
  ('org_honey', 'o1', 1, 'North', '40'),
  ('org_honey', 'o1', 2, 'South', '9'),
  ('org_honey', 'o1', 3, 'Ridge', '100'),
  ('org_pedal', 'o2', 4, 'Bike 7', 'blue');
CREATE TABLE mt_indexes (orgid VARCHAR, objid VARCHAR,
  fieldnum INTEGER, guid INTEGER, numvalue DOUBLE);
INSERT INTO mt_indexes
  SELECT orgid, objid, 1, guid, CAST(value1 AS DOUBLE)
  FROM mt_data WHERE orgid = 'org_honey';

SELECT name, value1 AS hives
FROM mt_data
WHERE orgid = 'org_honey' AND value1 > '10'
ORDER BY name;

SELECT d.name, d.value1 AS hives
FROM mt_indexes AS i
JOIN mt_data AS d ON d.orgid = i.orgid AND d.guid = i.guid
WHERE i.orgid = 'org_honey' AND i.objid = 'o1'
  AND i.fieldnum = 1 AND i.numvalue > 10
ORDER BY d.name;
```

The first brings South, which has 9 hives. As text, `9` comes after `10`. The second uses another table, where the same value was copied **already as a number**. That is how the platform describes itself: an ordinary index over the drawers would not serve, because the same column holds flowers, wheels and dates. So it copies the value, at the moment of storing, to a table of indexes that also holds the type of the data [@sfvolume, p. 9].

Two practical consequences follow. Indexing a field means writing one more row at each change. And, by default, an empty value stays out of the index: the Winter '27 guide says you have to ask support for an index that includes the empty ones [@sfvolume, p. 9]. Whoever filters by "blank field" on a large object often finds out late.

## "An identifier is an identifier"
Each Salesforce record has a 15-character code in which `aBc` and `AbC` are **different**. The programming interfaces return 18: the last three record which letters were capitals, so that the code survives in systems that do not tell them apart [@sfobjetos, p. 7]. What happens if someone exports with 15 and joins in a tool that ignores the difference?

```sql rodar
CREATE TABLE account (id VARCHAR, name VARCHAR);
INSERT INTO account VALUES
  ('001xx0000000aBc', 'Jatobá School'),
  ('001xx0000000AbC', 'Sun Market');
CREATE TABLE visit (account_id VARCHAR, day VARCHAR);
INSERT INTO visit VALUES ('001xx0000000aBc', '12/03');

SELECT v.day, c.name
FROM visit AS v JOIN account AS c ON c.id = v.account_id
ORDER BY c.name;

SELECT v.day, c.name
FROM visit AS v
JOIN account AS c ON lower(c.id) = lower(v.account_id)
ORDER BY c.name;
```

The school's visit turned up at the market too. One row became two, with no error. The manual gives Microsoft Access as an example of a program that confuses the two codes. In practice, the defect arrives looking like a "duplicate customer". The fix is to ask for 18 characters at the source. The codes in the example are invented.

## "Creating a field costs nothing"
For the machine, it costs one row. For people, it costs an explanation that someone will have to give for years: what the field means, who fills it in, who may change it. The platform removed the price that used to slow requests down, which was waiting for the database team. When the technical brake goes, what is left is the agreement. If there is none, the Account object reaches 400 fields, and three of them are called "Active".

# rodar
## The test of the neighbour who changes
How do you **prove** that a query shows nobody else's data? Looking at the result helps little: the leak may be in a row that does not exist today. There is a better question, borrowed from the field of security: *if the neighbour changes everything that is theirs, does my answer change?*

::: definicao Non-interference, in this lesson
Let $T$ be the content of the shared tables and $T_o$ the part labelled with organisation $o$. A query $q$, made on behalf of $o$, **suffers no interference** when, for any $T$ and $T'$ with $T_o = T'_o$, we have $q(T) = q(T')$.
:::

::: teorema Going through the door is enough
If $q$ reads the tables only through the filter $\sigma_o$, which returns the rows labelled $o$, then $q$ suffers no interference.
:::

::: demonstracao
By hypothesis, there is a function $g$ with $q(T) = g(\sigma_o(T))$ for every $T$. If $T_o = T'_o$, then $\sigma_o(T) = \sigma_o(T')$. So $q(T) = g(\sigma_o(T)) = g(\sigma_o(T')) = q(T')$.
:::

The proof is short, and its value lies in the hypothesis: **every** read goes through the filter, of data and of metadata alike. That is what the first pass's filtered view was trying to guarantee. The definition also becomes a test. Keep my data, draw the neighbour's twice and compare the answers.

```python rodar
import random

FIELDS = [("A", "o1", 0, "flower"), ("B", "o1", 0, "wheel")]


def right(rows, me):
    return sorted(
        (name, v)
        for org, obj, field, name in FIELDS
        for o, ob, v in rows
        if o == org == me and ob == obj
    )


def no_owner_on_data(rows, me):
    return sorted(
        (name, v)
        for org, obj, field, name in FIELDS
        for o, ob, v in rows
        if org == me and ob == obj
    )


def no_owner_on_metadata(rows, me):
    return sorted(
        (name, v) for org, obj, field, name in FIELDS for o, ob, v in rows if o == me and ob == obj
    )


def make(rng, org, n):
    return [(org, "o1", rng.randint(1, 9)) for _ in range(n)]


def leaks(query, rounds=200):
    rng = random.Random(7)
    for _ in range(rounds):
        mine = make(rng, "A", 3)
        x = query(mine + make(rng, "B", 2), "A")
        y = query(mine + make(rng, "B", 4), "A")
        if x != y:
            return "leaks"
    return "nothing changed"


for f in (right, no_owner_on_data, no_owner_on_metadata):
    print(f"{f.__name__:22} {leaks(f)}")
print(no_owner_on_metadata([("A", "o1", 5)], "A"))
```

The second function forgot the organisation on the **data**, and the test caught it. The third forgot the organisation on the **metadata**, and passed. The last line shows that it is wrong: a single value, `5`, came out under two names, the cooperative's flower and the hire shop's wheel.

Why did the test miss it? Because it varied the neighbour's data and left the list of fields still. The definition speaks of all the shared tables, and the test covered one. There is a second reason, and a more treacherous one: the defect only appears because the two objects in the example have the same code, `o1`. With different codes, the wrong query gets it right. An exercise at the end asks for the missing test.

```svg alt="Two worlds with the same data of mine, 40, 9 and 100, and different neighbour's data; in both the answer is 40 and 100" legenda="The yellow block is the same on both sides. The blue one changes entirely. If the green answers differed, there would be a leak."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="100" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">world 1</text><rect x="10" y="36" width="180" height="58" rx="8" fill="#3d3410" stroke="#facc15" stroke-width="2"/><text x="100" y="60" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">my data</text><text x="100" y="82" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">40, 9, 100</text><rect x="10" y="104" width="180" height="58" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 4"/><text x="100" y="128" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">neighbour's data</text><text x="100" y="150" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">26, 29</text><path d="M100 164V188" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M94 186h12l-6 9z" fill="#94a3b8"/><rect x="10" y="198" width="180" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="100" y="223" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">answer: 40, 100</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M100 164V190"/></circle><text x="300" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">world 2</text><rect x="210" y="36" width="180" height="58" rx="8" fill="#3d3410" stroke="#facc15" stroke-width="2"/><text x="300" y="60" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">my data</text><text x="300" y="82" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">40, 9, 100</text><rect x="210" y="104" width="180" height="58" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 4"/><text x="300" y="128" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">neighbour's data</text><text x="300" y="150" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">7, 1, 8, 3</text><path d="M300 164V188" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M294 186h12l-6 9z" fill="#94a3b8"/><rect x="210" y="198" width="180" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="300" y="223" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">answer: 40, 100</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M300 164V190"/></circle><text x="200" y="264" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">the same: the neighbour does not interfere</text></svg>
```

::: limite What this test does not prove
It looks for a difference in the **answer**. It does not see a difference in timing, in the error message or in what ended up in a debug log. And random draws find defects without ever guaranteeing that there are none.
:::

## The unique key that says too much
The error message deserves a case of its own. The platform accepts fields that may not repeat, such as a company number. The drawer belongs to everyone, so this guarantee also lives in a separate table, with a real database key [@weissman2008]. Someone builds the miniature and leaves the organisation out of the key:

```sql rodar falha
CREATE TABLE mt_unique (orgid VARCHAR, objid VARCHAR,
  fieldnum INTEGER, key_value VARCHAR,
  PRIMARY KEY (fieldnum, key_value));
INSERT INTO mt_unique VALUES ('org_pedal', 'o2', 0, 'ash');
INSERT INTO mt_unique VALUES ('org_honey', 'o1', 0, 'ash');
```

The cooperative tried to store the code `ash`, which is new to it, and was refused. The message reveals that **another company** already uses that code. Nobody read anyone else's data, and the information got through all the same. Whoever tries a list of company numbers finds out which ones are the neighbour's customers.

```sql rodar
CREATE TABLE mt_unique (orgid VARCHAR, objid VARCHAR,
  fieldnum INTEGER, key_value VARCHAR,
  PRIMARY KEY (orgid, objid, fieldnum, key_value));
INSERT INTO mt_unique VALUES ('org_pedal', 'o2', 0, 'ash');
INSERT INTO mt_unique VALUES ('org_honey', 'o1', 0, 'ash');
SELECT orgid, key_value FROM mt_unique ORDER BY orgid;
```

This is no oddity of a miniature. The PostgreSQL 19 manual warns, about its own row security: unique keys, primary keys and foreign keys do **not** obey the filter, on purpose, and may open a "covert channel" [@pgrls]. The same chapter holds another surprise: whoever owns the table normally does not go through the filter, unless you force it. Check which user your application connects as. If you build your own system with many tenants, those two sentences are worth an afternoon of testing.

# linhas
## Line 1: when writing on the list is not enough
Creating an empty field means adding a row. What about changing the type of a field that already holds data? The 2008 talk already mentioned a change of drawer in this case [@weissman2008]. The text on the site for architects gives the steps, with a list of options that becomes text: the platform sets aside a **new drawer**, copies the values and only then points the metadata at it. During the copy, people keep reading.

You know this design from [aula:expandir]: create alongside, copy, turn the key. The difference is the size of the turn. In an ordinary database, it touches programs. Here, it is a change of one number in `fieldnum`. The text does not say what happens to those who **write** during the copy. There are two known ways out, writing to both drawers or passing the changes on at the end, and we do not know which is used.

The swap protects the platform, not your numbers. An integration that expected a code from the list and began receiving free text will break all the same. Metadata changes in minutes; whoever reads the field does not.

## Line 4: one table, and your rows all over it
Line 4 reads `mt_data`, which belongs to everyone. Jacobs and Aulbach pointed out the problem: with the data mingled, one customer's rows spread over many pages of the disk [@jacobs2007, p. 4]. You can work out how many.

A database reads **pages**, blocks holding dozens of rows. Suppose there are $P$ pages and a customer with $n$ records, each landing on a page at random.

::: teorema Pages visited when the rows are scattered
If each of the $n$ records lands on one of $P$ pages, with equal chance and independently of the others, the expected number of different pages is $P\left(1 - \left(1 - \frac{1}{P}\right)^n\right)$.
:::

::: demonstracao
Fix a page. A record misses it with probability $1 - \frac{1}{P}$. The $n$ records are independent, so all of them miss it with probability $\left(1 - \frac{1}{P}\right)^n$. The page is visited otherwise. Let $X_i$ be 1 if page $i$ is visited and 0 if not. The total visited is $X_1 + \dots + X_P$, and the mean of a sum is the sum of the means, even when the terms depend on one another. There are $P$ equal terms.
:::

With the rows **packed**, it would be $n$ divided by what fits on a page, rounded up. The program compares the two cases with 1 million records on 10 thousand pages, and checks the formula with random draws.

```python rodar
import random


def scattered(n, pages):
    return pages * (1 - (1 - 1 / pages) ** n)


def draw(n, pages, times=30):
    rng = random.Random(3)
    total = 0
    for _ in range(times):
        read = {rng.randrange(pages) for _ in range(n)}
        total += len(read)
    return total / times


PAGES, PER_PAGE = 10_000, 100
print("  records  packed   scattered  in the draw")
for n in (50, 500, 5_000):
    packed = -(-n // PER_PAGE)
    print(f"{n:9} {packed:7} {scattered(n, PAGES):11.0f} {draw(n, PAGES):11.0f}")
```

The customer with 500 records reads 488 pages instead of 5. That is almost a hundred times the work for the same answer, and they did nothing wrong: they are small in a large table, that is all.

```svg alt="Two grids of 48 pages; in the top one, 11 pages hold one dot each; in the bottom one, the 11 dots fit in 2 pages" legenda="Each square is a page on disk, and each dot is one of the customer's records. Count the yellow squares: that is what the database has to read. A drawn example, with pages of 6 records."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">scattered: 11 pages</text><rect x="8.0" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="40.3" y="34" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="54.3" cy="45" r="3" fill="#facc15"/><rect x="72.6" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="34" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="118.9" cy="45" r="3" fill="#facc15"/><rect x="137.2" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="169.5" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="201.8" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="298.7" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="331.0" y="34" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="345.0" cy="45" r="3" fill="#facc15"/><rect x="363.3" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="8.0" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="40.3" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="72.6" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="60" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="118.9" cy="71" r="3" fill="#facc15"/><rect x="137.2" y="60" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="151.2" cy="71" r="3" fill="#facc15"/><rect x="169.5" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="201.8" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="298.7" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="331.0" y="60" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="345.0" cy="71" r="3" fill="#facc15"/><rect x="363.3" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="8.0" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="40.3" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="72.6" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="137.2" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="169.5" y="86" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="183.5" cy="97" r="3" fill="#facc15"/><rect x="201.8" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="298.7" y="86" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="312.7" cy="97" r="3" fill="#facc15"/><rect x="331.0" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="363.3" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="8.0" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="40.3" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="72.6" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="112" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="118.9" cy="123" r="3" fill="#facc15"/><rect x="137.2" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="169.5" y="112" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="183.5" cy="123" r="3" fill="#facc15"/><rect x="201.8" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="112" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="280.4" cy="123" r="3" fill="#facc15"/><rect x="298.7" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="331.0" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="363.3" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><text x="200" y="170" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">packed: 2 pages</text><rect x="8.0" y="180" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="14.0" cy="187" r="3" fill="#facc15"/><circle cx="22.0" cy="187" r="3" fill="#facc15"/><circle cx="30.0" cy="187" r="3" fill="#facc15"/><circle cx="14.0" cy="195" r="3" fill="#facc15"/><circle cx="22.0" cy="195" r="3" fill="#facc15"/><circle cx="30.0" cy="195" r="3" fill="#facc15"/><rect x="40.3" y="180" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="46.3" cy="187" r="3" fill="#facc15"/><circle cx="54.3" cy="187" r="3" fill="#facc15"/><circle cx="62.3" cy="187" r="3" fill="#facc15"/><circle cx="46.3" cy="195" r="3" fill="#facc15"/><circle cx="54.3" cy="195" r="3" fill="#facc15"/><rect x="72.6" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="137.2" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="169.5" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="201.8" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="298.7" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="331.0" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="363.3" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="8.0" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="40.3" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="72.6" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="137.2" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="169.5" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="201.8" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="298.7" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="331.0" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="363.3" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="8.0" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="40.3" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="72.6" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="137.2" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="169.5" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="201.8" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="298.7" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="331.0" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="363.3" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="8.0" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="40.3" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="72.6" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="137.2" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="169.5" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="201.8" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="298.7" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="331.0" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="363.3" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><text x="200" y="302" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">11 records of the same customer</text></svg>
```

The platform's answer is in the 2008 talk and in the current text: everything is partitioned by organisation, and a query looks only at its own part [@weissman2008; @sfvolume, p. 2]. The `orgid` column stops being one more filter and becomes the **address**. The random assumption is the worst possible one: in real life, a large load writes many rows side by side. The direction of the comparison does not change.

## Line 5: the average of them all describes none
To choose between using an index and reading everything, a database consults statistics: how many rows hold `open`? [aula:indice] shows that decision. Jacobs and Aulbach called what comes next the biggest problem of the shared table: statistics add together customers who are nothing alike [@jacobs2007, p. 5].

```sql rodar
CREATE TABLE cases AS
SELECT CASE WHEN i < 900000 THEN 'large'
            ELSE 'small' END AS orgid,
       CASE WHEN i < 900000 AND i % 100 = 0 THEN 'open'
            WHEN i >= 900000 AND i % 10 < 6 THEN 'open'
            ELSE 'closed' END AS status
FROM range(1000000) AS t(i);

SELECT 'all together' AS who,
       round(100 * avg((status = 'open')::INT), 1) AS pct
FROM cases
UNION ALL
SELECT orgid, round(100 * avg((status = 'open')::INT), 1)
FROM cases GROUP BY orgid
ORDER BY who;
```

Added together, 6.9% of cases are open. For the large customer, 1%. For the small one, 60%. The Winter '27 guide publishes when a custom index is considered: if the filter finds less than 10% of the first million records, plus 5% of whatever lies beyond [@sfvolume, p. 10]. Apply the rule customer by customer:

- **large**: 900 thousand records, a ceiling of 90 thousand. The filter finds 9 thousand. The index serves.
- **small**: 100 thousand records, a ceiling of 10 thousand. The filter finds 60 thousand. Better to read everything.
- **by the average**, 6.9% would fall below 10% for both, and the small customer would get the wrong plan.

That is why the platform keeps its own statistics, by organisation, by object and even by user, and makes a preliminary query before building the final one [@weissman2008]. The detail that catches teams out is on a nearby page: this counting runs **at night** [@sfvolume, p. 6]. After a large load, the same day's queries use yesterday's picture. The sum for a larger object, with 5 million records: 100 thousand from the first million plus 5% of 4 million, or 300 thousand in all, the same number as the guide's example.

## Line 6: what you control, and what becomes a request
The guide is direct about something that frustrates people who come from databases: the customer does not write the SQL that runs underneath, and the usual tuning techniques may not have the effect you expect [@sfvolume, p. 3].

| In a database of your own | On the platform, Winter '27 edition |
|---|---|
| create an index | an external code (`External ID`) creates one; others, by request to support or through a metadata file |
| two-column index | a specialised feature, with the same restrictions |
| summary table for a report | a "skinny table", created by support; change the report, make a new request |
| rewrite the slow SQL | no: the system generates it |

Source: [@sfvolume, p. 3, 7-11]. Put these requests in the schedule. A report that depends on support is not ready on Friday because someone worked over the weekend.

# quebre
## Five layouts measured on the same bench
Two years after the 2007 text, the Munich group, now with one of the authors at SAP, measured five ways of storing fields per customer. The bench imitated a CRM, and customer sizes followed figures published by Salesforce itself [@aulbach2009, p. 882].

| Layout | What they measured |
|---|---|
| each customer's own tables | the reference; with 195 customers, a change to 5 tables became 975 commands |
| extensions in a separate table | wide reads slower, because of the join; narrow reports faster |
| sparse columns in a shared table | as good as the reference or better in most cases; a ceiling near 400 customers |
| extra fields in XML | reads worse, in proportion to the number of fields |
| pivot table in HBase | one to two orders of magnitude worse than sparse columns |

Sources: [@aulbach2009, p. 885-887]. The case that teaches most is shortening a text field. With separate tables, it took about 9 minutes with a moderate drop. In the shared table, it took 2 minutes in which the system almost stopped [@aulbach2009, p. 885-886]. The text prefers the long shallow drop to the short deep one. Whoever answers the phone probably agrees.

Their conclusion was that the ideal database for this use did not yet exist, and that companies keeping the structure themselves ended up **rewriting a database from the outside**: index, statistics, optimiser [@aulbach2009, p. 882, 887]. Read again the list of what Salesforce says it built. It is the same list.

::: limite What this study allows you to say
The versions date from 2008 and 2009, HBase was new and ran on a single machine, and the authors warn that nothing there had been tuned for this use. One of them worked at SAP, a competitor of Salesforce. They did not measure Salesforce. The value today lies in the **reasons** for the differences, not in the milliseconds.
:::

## Two serious studies, two opposite conclusions
The IBM team, in 2001, saw the table with one row per value **beat** the wide table. The Munich group, in 2009, saw the pivot version **lose** badly. Who was wrong?

::: debate Why the same idea won and lost
In 2001, the test tables reached a thousand columns, with 5% or 10% of the values filled in, and the queries asked for few columns. The wide table loaded the whole row to use two [@agrawal2001]. In 2009, the bench opened a customer's **complete record**, 1, 50 or a thousand at a time, as a CRM screen does. The pivot had to rebuild the row from pieces, and part of the joining still ran outside the database [@aulbach2009, p. 882, 887]. Both results fit in the same sentence: storing by value helps whoever reads **few fields of many records** and hinders whoever reads **all the fields of a few**. The arrangement Salesforce describes, the whole row in drawers and the pivot only for searching, keeps the good half of each. That synthesis is this lesson's.
:::

## The neighbour did not read your data, and still slowed you down
Separating data and separating performance fail in different ways. A Microsoft team that studied rented databases argues that **priority** does not solve it: it only says who goes first, and what is left for you still depends on who else is there. A **maximum limit** does not either: it holds the neighbour back without promising you anything. What protects is a minimum reservation, with a measurement that shows whether it was honoured [@das2013, p. 37].

Salesforce describes maximum limits on processing, memory and number of operations [@weissman2008]. By the previous paragraph's yardstick, that protects the **platform** from you, and protects you indirectly. The public text does not mention a minimum reservation per organisation. That does not mean there is none. It means the question belongs in the contract: *what do you guarantee when the neighbour goes too far, and how do I find out?*

## "It is isolated" is a sentence with an expiry date
All the separation described here is applied by the platform's program. The 2015 mapping study already recorded the concern and asked, as future research, for tests showing the isolation at work [@kabbedijk2015, p. 20]. On the buyer's side, four reasonable requests remain: an independent audit report and the period it covers; what falls outside its scope; how quickly they tell you if your data appears to another customer; and what happens to backups when you leave. Whether the answer is good enough is for the security team to judge, with legal.

There is also a route that needs no failure of the platform at all: the report exported to someone's machine, or the integration user who can see everything. The wall between organisations does not protect you from those already inside.

# agora
## One organisation or two: three questions before the price
The first pass brought the cooperative and the factory together in one organisation. Here is the reasoning that supports that choice, or brings it down.

Jeanne Ross, Peter Weill and David Robertson propose two questions about any group of companies: does one area **depend on the data** of another to complete its own work? And does the group gain anything if the areas **work in the same way**? The answers are independent, so they form four cases [@ross2006, p. 29 and 30]. Flor de Cacto and Chapada share 300 customers, so the first answer is yes. Selling honey by the harvest and selling soap every month are different trades, so the second is no. The book calls this combination **coordination**: common data, separate processes.

That changes the work of the six weeks. You do not have to unite two whole sets of fields. You have to unite **the customer**, and leave each team its own way of selling. The book is academic consultancy, with cases from large companies, and the quadrants are a lens, not a measurement. A survey of 111 factories points in the same direction: integrated systems help more where the units depend heavily on one another and differ little [@gattiker2005]. We read the abstract, and the subject was ERP.

The third question is this lesson's: **what is the chance that you will have to separate again?** Write it in money. Let $U$ be the cost of uniting, $S$ the cost of separating one day, $q$ the chance of that happening within $T$ months, $I$ the cost of the integration and $m$ the extra monthly spending with two organisations. One organisation pays off only when

$$ U + qS < I + mT $$

With the invented numbers of the first pass, $I$ is 45 thousand and $m$ is 13.6 minus 12, or 1.6 thousand. Over 24 months, the right side comes to $45 + 1.6 \times 24 = 83.4$ thousand. Suppose a 25% chance that the factory is sold and 120 thousand to separate: $qS$ is 30 thousand. That leaves 53.4 thousand for the six weeks, or 8.9 thousand a week. If the consultancy charges 12 thousand, the sum has flipped, and the first pass's decision needs another argument. The argument exists, and it is the single customer record. But now it has a price.

In a guide on its site for architects, read on 30 December 2026, Salesforce itself recognises that groups end up with several organisations through acquisitions, regions, separate functions or history, and recommends reducing the number of instances of the data product that joins them. It is advice from the people who sell the product. The criterion is good; check the price.

## Who gets the name "Active"
Third week of the merger. Five people in the room. **Iara** sells the honey. **Otto** has administered Chapada's organisation for six years and created almost everything in it. **Zuleica** runs sales for both companies. **Renata** is from the consultancy. **Noa** looks after the architecture.

Renata puts a row of the spreadsheet on the screen: `Active__c`, exists in both, same type, "merge".

"It is the same field", she says. "We can close it today."

Otto asks what it means at the cooperative. Iara answers without thinking: bought in the last year. "The harvest is annual." Otto shakes his head: at the factory, it is whoever bought in the last 90 days. "Anyone past that is using somebody else's soap."

Zuleica wants to decide: "Ninety days for everyone. The board asked me for one number."

Noa asks for ten minutes and runs both rules on eight customers. The columns are the days since the last purchase of each product.

```sql rodar
CREATE TABLE customer (name VARCHAR, honey INTEGER, soap INTEGER);
INSERT INTO customer VALUES
  ('Moon Grocery', 210, 40), ('Sun Market', 330, NULL),
  ('Ash Tree Inn', 95, 95), ('Street Fair', 400, 20),
  ('Green House', NULL, 88), ('Sea Bistro', 300, 120),
  ('Rose Bakery', 15, 370), ('Clover Shop', NULL, 180);

SELECT name, honey, soap,
       coalesce(honey <= 365, false) AS active_honey,
       coalesce(soap <= 90, false) AS active_soap
FROM customer ORDER BY name;

SELECT count(*) FILTER (WHERE honey <= 365) AS honey_rule,
       count(*) FILTER (WHERE soap <= 90) AS soap_rule,
       count(*) FILTER (WHERE least(honey, soap) <= 90)
         AS ninety_days_for_all
FROM customer;
```

That is 5 active by one rule, 3 by the other, and 4 if the 90 days count for any product. The two rules agree on **two** customers: Moon Grocery, active in both, and Clover Shop, in neither. For the other six, the same word gives opposite answers.

```svg alt="Two overlapping sets: four customers only by the honey rule, two only by the soap rule, one in both and one outside" legenda="Whoever is in the middle or outside gets the same answer from both rules. The other six change status with the rule chosen."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><ellipse cx="142" cy="130" rx="130" ry="92" fill="#facc15" fill-opacity="0.13" stroke="#facc15" stroke-width="2.5"/><ellipse cx="266" cy="130" rx="122" ry="92" fill="#6aaeff" fill-opacity="0.13" stroke="#6aaeff" stroke-width="2.5"/><text x="112" y="26" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">honey: 12 months</text><text x="290" y="26" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">soap: 90 days</text><text x="78" y="94" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Sun Market</text><text x="78" y="120" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Ash Tree Inn</text><text x="78" y="146" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Sea Bistro</text><text x="78" y="172" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Rose Bakery</text><text x="328" y="120" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Green House</text><text x="328" y="146" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Street Fair</text><text x="207" y="126" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Moon</text><text x="207" y="146" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Grocery</text><text x="200" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">outside both: Clover Shop</text></svg>
```

Then someone remembers what the word sets off. At Chapada, an inactive customer gets 15% off to come back. With 90 days for everyone, Sun Market, Ash Tree Inn and Sea Bistro, which buy honey once a year and are up to date, would get a discount for a lapse that never happened.

**What each one defends.** Zuleica needs a number the board can understand, and her hurry is real. Renata has a six-week contract, and every field discussed for an hour threatens the date she signed. Iara and Otto protect a definition that works. And Otto protects something else, which nobody said: until yesterday, he could create a field in ten minutes. From now on, he will have to ask.

**What they decided.** Nobody kept the name. `Active__c` ceased to exist, and two fields with long names came in: `Bought_honey_12_months__c`, owned by Iara, and `Bought_soap_90_days__c`, owned by Otto. The board got another measure, "customers who bought from both in the last year", which was the reason for buying the factory. Fields about one product are created by the team that owns it, alone. Fields about the shared customer need both signatures, with an answer in two working days.

**What it cost.** Every report that used `Active__c` stopped and had to be redone: four days. Zuleica went back to the board without the number she had promised. Renata lost her slack. And Otto gained a fair rule and still has less freedom than he had. Telling him so is better than praising the "new governance".

There was another defensible answer: keep `Active__c` with the honey rule and tell the factory. It takes a day and serves the board. In exchange, the soap campaign arrives late: the customer who vanished in March only shows as inactive the following year. With tight cash and a single team, it may be the better one.

### What a similar case showed
Paul van Fenema and two colleagues followed a maker of equipment that replaced local systems with a single code in Singapore, Malaysia and other places. They held 16 interviews with 12 people [@vanfenema2007, p. 588]. Before, each site changed whatever it wanted. Afterwards, every request went to a committee, because a change in one place touched the others [@vanfenema2007, p. 591]. A report that used to take half a day came to take, at times, a week [@vanfenema2007, p. 593]. Otto would recognise the scene.

The study also found what fear hides: with one system, people doing the same job in different countries began helping one another without asking the boss [@vanfenema2007, p. 593]. It is one case, of one ERP, and most of the voices were IT staff and users chosen for the project. Those who lost ground may have been left out of the sample.

**One step up.** Whoever runs both companies would read the scene from another angle. The board asked for "one number", and the consultancy was hired for "one organisation". Both targets can be met without anybody agreeing on what an active customer is. It was the leadership that turned a business agreement into a spreadsheet row with a one-day deadline. The remedy is theirs too: put in the merger contract the list of words to agree on, with the name of whoever decides each, **before** the list of fields to move. [aula:glossario3] shows how to write that list, and [aula:mestreerp] continues the conversation when the second system is the ERP.

::: exercicio The message to Otto
You are Noa. Write to Otto, in up to six sentences, after the meeting. He needs to know what he lost, what is still his and how to disagree.
:::

::: solucao
*Otto, you lost something today, and I want to put that clearly in writing: fields about the shared customer now need Iara. The soap fields are still yours, with nobody to ask. Your 90 days stayed, under a name of their own, because the campaign depends on them. If a request of yours goes past two working days without an answer, it counts as approved, and the delay is mine. In 30 days I will count how many requests waited and bring you the number before I take it to Zuleica. What did we get wrong that I have not seen?*

One point for each item: it states the loss without decoration; it says what is still his; it gives a deadline that binds the writer; it brings a measure with a date; it ends with a question he can answer with a "no". Zero for a message that thanks him for his "partnership" and does not mention the loss.
:::

## Exercises
::: exercicio 1. To each their list
Pedal creates `Brake__c` in drawer 3. The cooperative already uses drawer 3 for `Altitude__c`. Is there a conflict? And what if Pedal itself tries to put `Make__c`, on the **same object**, in drawer 3?
:::

::: solucao
In the first case, no. The drawer belongs to the row, and the row belongs to one organisation; each list explains its own. In the second, yes: two fields of the same object in the same drawer would overwrite each other. The official talk shows one drawer serving fields of different objects [@weissman2008], and the text for architects completes it: two fields of the same object never share one. In a database, it would be a unique key on `(orgid, objid, fieldnum)` in `mt_fields`.
:::

::: exercicio 2. Will the index be used?
An object has 3 million records. An indexed custom field, `Priority__c`, is "high" in 180 thousand. By the Winter '27 rule, is the index considered? And if the 180 thousand are in an object with 1.5 million?
:::

::: solucao
The ceiling with 3 million: 10% of the first million, 100 thousand, plus 5% of 2 million, 100 thousand. That is 200 thousand, and 180 thousand falls below it: it may be used. With 1.5 million: 100 thousand plus 25 thousand, or 125 thousand. Now 180 thousand is over the ceiling, and only that index is set aside. The same number of rows gets a different answer because the rule is about **proportion**.
:::

::: exercicio 3. The missing test
The program with the neighbour's test let through the query that forgot the organisation on the metadata. Write the test that catches it. Then show that it fails if object codes never repeat.
:::

::: solucao
You also have to vary the neighbour's **list of fields**, and give their object the same code as mine.

```python rodar
import random


def no_owner_on_metadata(fields, rows, me):
    return sorted(
        (name, v) for org, obj, name in fields for o, ob, v in rows if o == me and ob == obj
    )


def right(fields, rows, me):
    return sorted(
        (name, v) for org, obj, name in fields for o, ob, v in rows if o == org == me and ob == obj
    )


def leaks(query, their_object):
    rng = random.Random(7)
    for _ in range(200):
        rows = [("A", "o1", rng.randint(1, 9))]
        mine = [("A", "o1", "flower")]
        x = query(mine, rows, "A")
        y = query(mine + [("B", their_object, "wheel")], rows, "A")
        if x != y:
            return "leaks"
    return "nothing changed"


for obj in ("o2", "o1"):
    print(
        "their object:",
        obj,
        "| right:",
        leaks(right, obj),
        "| faulty:",
        leaks(no_owner_on_metadata, obj),
    )
```

With `o2`, the faulty query passes. With `o1`, it is caught. The lesson holds for any test of separation: create **collisions on purpose**. In a system whose codes are unique across the world, the defect sleeps until a copied environment or a repeated import brings a code back.
:::

::: exercicio 4. Prove the low end
Show that the expected number of pages with scattered rows never exceeds $n$ or $P$, and that it stays close to $n$ when $n$ is much smaller than $P$.
:::

::: solucao
Each record visits one page, so the number of different pages never exceeds $n$; and only $P$ exist. Since that holds in every draw, it holds for the mean. For the second point, let $x = \frac{1}{P}$. The inequality $(1-x)^n \le 1 - nx + \frac{n(n-1)}{2}x^2$, which follows from the truncated expansion for $0 \le x \le 1$, gives an expected value of at least $n - \frac{n(n-1)}{2P}$. With $n = 50$ and $P = 10{,}000$, the loss is at most $\frac{50 \times 49}{20{,}000} \approx 0.12$ of a page. That is why the program showed 50.
:::

::: exercicio 5. Redo the sum with another chance
In the merger formula, keep $I$, $m$, $T$ and $S$. From what chance $q$ of separation does uniting stop paying off, if the six weeks cost 48 thousand?
:::

::: solucao
The equality is $48 + 120q = 83.4$, so $q = 35.4 / 120 = 0.295$. Above 29.5%, two organisations come out cheaper over 24 months. Take that number to whoever knows whether the factory is for sale. The question "is the chance above or below 30%?" gets an answer; "what is the chance?" does not.
:::

## Qualifying question
::: exercicio 6. The supplier that promises total separation
A fictional group of clinics, with 40 sites, compares two appointment systems. **Supplier A** uses a shared table with a filter per customer, costs 9 thousand a month and releases new features every week. **Supplier B** gives one database per customer, costs 21 thousand and updates twice a year, on an agreed date. The medical director demands "total separation". Finance wants A. Legal asks how to leave the contract. The clinics create 6 fields a month on average. An audit report on A covers the last 12 months and excludes the test environments.

Make a recommendation, on one page, with what would change your mind.
:::

::: solucao
Two answers are defensible.

**A, with conditions.** Six fields a month call for a structure that is cheap to change. The difference is 144 thousand a year. The conditions: test environments with no real data, because the audit excludes them; a written deadline for notice; the way out tested with a complete export before signing.

**B.** Health data does serious and irreversible harm if it appears to another clinic, and with a database of its own a forgotten filter does not reach the neighbour. The price is updating rarely: six months waiting for a fix is a risk too.

Marking, from 0 to 10. **Two points** for turning "total separation" into questions: data, performance, backups, the supplier's people with access. **Two** for noticing that the test environments are excluded. **Two** for recognising that B does not remove the supplier as a route of access. **One** for the sum of 144 thousand. **One** for the way out. **Two** for saying what evidence would switch the choice: for example, an audit that includes testing, or a clause for quarterly updates in B. Lose two points for treating A as unsafe by definition or B as safe by definition. Whether the processing of health data is lawful is for legal to decide, not for architecture.
:::

## A research project that fits in two months
**Question.** When two organisations merge, what share of the fields with the same name has the same meaning?

**Method.** Ask a company that has been through a merger for the list of fields from both origins, with no customer records at all. Draw 60 pairs with the same or similar names. Two people from each area write, separately, the definition of each field. Two others, who do not know the origin, say whether the definitions would lead to the same decision in five fictional cases.

**Measure.** The proportion of equivalent pairs, with an interval, and the agreement between the judges.

**Threats.** Whoever agrees to take part may have had a better merger than average. Memory changes the definition after the merger. One company does not represent the others. Metadata reveals strategy too: agree on what may be published before you receive the list.

# lembrar
## What is firm and what is the seller's word
| Statement | What kind of support it has |
|---|---|
| reading only through the filter keeps the neighbour from changing the answer | proof, with the hypothesis written down |
| scattered rows multiply the pages read | proof and random draws, under independence |
| pooled statistics mislead about different customers | an example you ran; an argument published in 2007 |
| generic layouts cost more on wide reads | measured in 2009, with that period's programs |
| the platform partitions everything by organisation | the supplier's description, repeated in three texts |
| the thresholds for using an index | Winter '27 documentation, with a date to reread it |
| when to merge organisations | judgement, with a sum that makes the guess open to discussion |

Of the 18 works on this lesson's list, five were read only as abstracts: Salesforce's 2009 paper, the Munich group's of 2008, the 2007 guide on clinical databases, the survey of 111 factories and the dissertation from the University of São Paulo. Where they appear, the text says only what the abstract says.

## The debate that is not over
::: debate Should the structure belong to the database or to the program?
The Munich group wanted **databases** to learn to handle many customers and fields per customer, so that each company could stop rewriting indexes and optimisers from the outside [@aulbach2009, p. 887]. The same group had already proposed a middle way in 2008: put the most-used fields in ordinary tables and the rest in generic pieces [@aulbach2008]. Salesforce describes the opposite path, with the whole structure in the program's hands. Each side protects something. In the database, many people benefit from a single solution. In the program, the company controls **when** the change happens, and that is what the shortened field showed to be missing from the databases measured.
:::

In Brazil, a dissertation from the University of São Paulo tackled a piece that database studies ignore: the **screen** per customer. Its author built a mechanism of hierarchical themes because the solutions on the market had no published architecture and no code to reuse [@manduca2014]. The message holds for this whole lesson: a good part of what is known about closed platforms is what they chose to tell.

## Open questions
::: aberto How does a customer check the separation without seeing the neighbour?
The 2015 mapping study asked for isolation tests [@kabbedijk2015, p. 20]. The test of the neighbour who changes requires control of **two** customers. A company can contract two test organisations and look for interference in answers, errors and timing. The evidence would be weak, because two among thousands do not represent the system, and the contract may forbid certain trials: read it first and ask for written permission.
:::

::: aberto When does the metadata become too large for anyone to understand?
Creating a field costs the machine almost nothing. The human cost is still to be measured: time to find the right field, wrong choices, reports redone. One possible experiment gives the same task in copies of an organisation with 50, 200 and 400 fields. The risk is measuring familiarity with the tool rather than size.
:::

## What would make this lesson change its advice
A new edition that changes the index thresholds or the nightly statistics; the publication of a minimum reservation per organisation; or an independent assessment of the platform with an open method. Reread the official sources at each edition. This lesson's were read on 30 December 2026, in version 68.0, Winter '27.

## Five questions for Monday
1. Which field exists twice with the same name and different meanings, and what does it set off?
2. Which of our queries filters by an empty field on a large object?
3. Which export still uses 15-character codes?
4. Does the separation test in our own systems create repeated codes on purpose?
5. Who lost autonomy in the last merger, and did anyone tell them so?
