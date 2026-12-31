# ideia
## Part of the program is written in table rows
The first pass used the dictionary the way you use a book's index: to find things. It is more than that. The TOTVS guide states that part of the Protheus source code **is in the form of a data dictionary** [@tdnguia]. It is worth taking the sentence literally.

When someone creates a field with the configuration tool, no line of code is written. A row goes into `SX3`. From then on the field appears on the screen, is stored and is validated, because the program **reads** the dictionary to know what to do. The documentation calls this an **active** data model: the definition changes, and the screens follow [@tdndic].

The word has a history. In 1980, the standards body of the United States government published a guide to data dictionary systems. It separated two kinds [@fips76, p. 6-7].

| | Passive dictionary | Active dictionary |
|---|---|---|
| Who reads it | people | people and programs |
| If the description changes | nothing happens in the system | the system changes with it |
| If the system changes | the description becomes wrong, without warning | the change went through it |
| Today's example | the team's spreadsheet of fields | `SX2`, `SX3` and `SIX`, for the Protheus programs |

That changes the treatment it deserves. A mistake in the passive spreadsheet confuses a person. A mistake in the active dictionary is a **program defect**. Changing a row in `SX3` calls for the same care as changing code: review, test, a record of who did it.

::: definicao A dictionary active for whom
A dictionary is **active with respect to a program** when that program gets the definition of its data from it, and from nowhere else. The definition is this lesson's, drawn from the 1980 guide. It carries a consequence: the same dictionary can be active for one and passive for another.
:::

For the ERP's screens, `SX3` is active. For the report that reads the database from outside, with field names typed into the text of the query, it is passive. If a field changes, the screen follows and the report breaks. **This lesson's problem lives in that difference.**

## Three catalogues describe the same table
Anyone who queries the database from outside finds three descriptions of `SF2990`, and each answers one question.

| Catalogue | Who maintains it | What it guarantees |
|---|---|---|
| The database's own catalogue | the database itself | which columns **exist**, with their physical type |
| `SX2`, `SX3`, `SIX` and relatives | Protheus and whoever configures it | what each column **means** and how the screen uses it |
| `TOP_FIELD` | DBAccess, the layer between Protheus and the database | how to turn the stored text into a date, number or logical value |

The third surprises newcomers. DBAccess keeps in `TOP_FIELD` the types that the database doesn't know, and the documentation gives a warning: if someone alters the table **directly in the database**, that information may drift from the physical table, and the system malfunctions [@tdnqueries]. Another page says that these internal tables should be handled only by DBAccess itself, and that their structure may change without notice [@tdninternas].

For the question "does the column exist?", the database has the last word. For "what does it mean?", it is `SX3`. When the two disagree there is a defect to investigate, and the next section shows a program that does the searching.

```svg alt="Three catalogues about table SF2990: SX3 says what it means, for the screens; TOP_FIELD how to convert, for DBAccess; the database what exists, for the outside report" legenda="Read each row from left to right: the catalogue, the question it answers and who depends on it. Those who read from outside get only the third row and have to fetch the first."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><rect x="14" y="14" width="166" height="50" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="26" y="35" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">SX3</text><text x="26" y="55" font-size="15" fill="#e6edf3" text-anchor="start">what it means</text><text x="392" y="44" font-size="15" fill="#e6edf3" text-anchor="end">ERP screens</text><path d="M184 39H244" stroke="#34d399" stroke-width="2.5"/><path d="M244 33l10 6l-10 6z" fill="#34d399"/><rect x="14" y="78" width="166" height="50" rx="9" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="26" y="99" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">TOP_FIELD</text><text x="26" y="119" font-size="15" fill="#e6edf3" text-anchor="start">how to convert</text><text x="392" y="108" font-size="15" fill="#e6edf3" text-anchor="end">DBAccess</text><path d="M184 103H244" stroke="#facc15" stroke-width="2.5"/><path d="M244 97l10 6l-10 6z" fill="#facc15"/><rect x="14" y="142" width="166" height="50" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="26" y="163" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">database</text><text x="26" y="183" font-size="15" fill="#e6edf3" text-anchor="start">what exists</text><text x="392" y="172" font-size="15" fill="#e6edf3" text-anchor="end">outside report</text><path d="M184 167H244" stroke="#6aaeff" stroke-width="2.5"/><path d="M244 161l10 6l-10 6z" fill="#6aaeff"/><path d="M97 194V214" stroke="#a9b7c6" stroke-width="2.5"/><rect x="14" y="214" width="372" height="48" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="244" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">SF2990: the stored table</text><text x="200" y="280" font-size="15" fill="#a9b7c6" text-anchor="middle">three descriptions, one object</text></svg>
```

## Two hands in the same notebook: the supplier's and the company's
To know what is standard and what was made in-house, there are two clues, and they answer different questions.

**The table's name.** The material for developers reserves for the company the tables with the prefix `ZZ` and others beginning with Z [@querybuilder]. The `SX2` page also names the prefixes `SZ` and `P` when it speaks of customised tables [@tdnsx2]. A list that is too short lets a company table pass for standard.

**The field's ownership.** In `SX3`, `U` marks a field created by the company. It is the more important clue, because much customisation lives **inside** a standard table. `A1_ZZROTA` is in `SA1`, beside the supplier's fields. Anyone who lists only `ZZ` tables concludes that the company hardly touched the system, and is wrong.

The mark fails too. The update rules provide for a field that is marked `U` at the customer and is, in reality, a TOTVS standard one [@tdnupd]. That happens, for example, when the company created by hand a field that the supplier later adopted. The dictionary records who **claimed** ownership. In an audit of customisations, treat `U` as a starting list, not as a result.

## Neighbours it is confused with
**Data catalogue.** Google's Goods gathers metadata about billions of datasets so that people can find them [@halevy2016]. It describes afterwards, from outside. The Protheus dictionary commands beforehand, from inside.

**Data contract.** The dictionary says how the table **is**. It doesn't promise how it will stay. A promise with a version and a notice period is another object, dealt with in [aula:protheusrest].

**Glossary.** `F2_VALBRUT` is "gross value" in its title. Whether freight is part of that gross, the dictionary doesn't answer. The rule lives in code, in a parameter or in someone's head.

The neighbouring lesson [aula:protheusfilial] looks after the two filters missing from every query in this one, for deleted records and for branches. Copying the data for analysis is in [aula:protheusextrair]. The subject here is the map.

# imagine
## The haberdasher's notebook sometimes moves the drawer
The picture of the notebook is right in almost everything: the code on the drawer says nothing, and the notebook does. It is also right about the buttons put together on the spot, which are the virtual fields.

It misleads on one important point. In the haberdashery, the notebook describes, and the drawers stay where they are. In Protheus, **writing in the notebook can move the drawer**. Crossing out a line and writing another, with the right tool, changes the table in the database. Crossing it out without the tool leaves notebook and drawer in disagreement. The documentation warns that some changes reach the database only when they are made through the configuration tool [@tdnsx3].

The comparison also hides **who is writing**. The haberdasher's notebook is in one hand. The dictionary has at least two: the supplier's, which updates it with each release, and the company's, which creates its own fields. Sometimes both write on the same line. The deepest part of this lesson deals with what happens then.

And the picture hides a third person: whoever knows why that line is there. The notebook says "ZZ1, routes". It doesn't say that route 4 exists only on Thursdays.

# preveja
## Four reasonable hunches that fail
**"I can tell what it is from the name."** Try: `F2_DOC`, `F2_CLIENTE`, `F2_LOJA`, which are document, customer and shop. Too gentle? Now `F2_VALBRUT` and `F2_ZZOBS2`. The limit has a cause. A field name in Protheus has at most ten positions: the table's prefix, an underscore and whatever is left. **Seven** letters are left when the table begins with S, as in `E1_CLIENTE`, and **six** in the others, as in `PA1_CLIENT` [@tdnsx3]. Ten positions force you to abbreviate.

**"An AI assistant understands those codes."** In part it does, and this has been measured. Jiani Zhang and colleagues built a test in which the program expands abbreviated column names, with 9,218 pairs checked by people. A model trained for the task came close to human performance. On the hardest examples, the best one got 54.7% right [@zhang2023, p. 13277].

Kyle Luoma and Arun Kumar went on to the effect on the query. They gathered nine real databases, and one of them is an **ERP**: the demonstration database of SAP Business One, with 2,588 tables and 90,477 columns [@luoma2025, p. 9]. It had the least natural names in the set: only 24% of the identifiers were clear words [@luoma2025, p. 19]. Replacing the names with more readable versions improved, in every model tested, the choice of the right tables and columns in that database. Across the databases, making the names even more obscure brought that choice down by about 20% [@luoma2025, p. 18].

The study has limits that its authors state: nine databases, correlations from weak to moderate, and models that age quickly [@luoma2025, p. 22]. It didn't test Protheus. The lesson to keep is practical: before asking an assistant for a query, give it the `SX3` rows for those tables. **The dictionary is the missing translation.**

**"The database tells me how the tables are linked."** In many systems, the link is declared as a foreign key, a rule of the database. In Protheus it isn't. The page about `SX9` explains: because the product runs on several databases, integrity between tables is defined **in the application**, and there is no need to create the rule in the database [@tdnsx9]. Anyone who opens the database looking for arrows between `SF2` and `SA1` finds none. They are in rows of `SX9`.

**"A date is a date, and a value is a value."** According to the DBAccess documentation, a date field is stored as text with eight digits, and a numeric one as floating point [@tdnqueries]. The page is from 2017. Confirm it in your own database's catalogue before you trust it, this sentence included.

## One hunch to have before running
The next section compares dictionary and database in a small table. There are seven names in all, counting both sides. How many do you expect to be **in both**?

Write the number down. Most people who know their own system answer "all of them, except the virtual ones". It is the answer that stops anyone from looking.

# rodar
## Compare what is described with what exists
The query joins the dictionary with the database's own catalogue. The `FULL JOIN` keeps the rows from both sides, including those with no partner. The data is invented, and DuckDB plays the part of the database.

```sql rodar
CREATE TABLE SX3 (field VARCHAR, type VARCHAR, context VARCHAR);
INSERT INTO SX3 VALUES
  ('F2_DOC', 'C', 'R'), ('F2_EMISSAO', 'D', ''),
  ('F2_VALBRUT', 'N', 'R'), ('F2_ZZNOME', 'C', 'V'),
  ('F2_ZZPESO', 'N', 'R');
CREATE TABLE SF2990 (F2_DOC VARCHAR, F2_EMISSAO VARCHAR,
  F2_VALBRUT DOUBLE, F2_ZZCARGA VARCHAR, D_E_L_E_T_ VARCHAR);

WITH db AS (
  SELECT column_name AS field, data_type AS physical
  FROM information_schema.columns
  WHERE table_name = 'SF2990'
)
SELECT coalesce(d.field, b.field) AS field,
       d.type, d.context, b.physical,
       CASE
         WHEN b.field LIKE '%\_' ESCAPE '\' THEN 'control'
         WHEN d.field IS NULL THEN 'database only'
         WHEN d.context = 'V' THEN 'screen only'
         WHEN b.field IS NULL THEN 'dictionary only'
         ELSE 'both' END AS place
FROM SX3 AS d FULL JOIN db AS b ON b.field = d.field
ORDER BY place, field;
```

Only **three** of the seven names are on both sides. The other four rows are four different stories.

- `D_E_L_E_T_` is a control field, created by DBAccess in every table [@tdnqueries]. Its absence from the dictionary is expected. The next lesson depends on it.
- `F2_ZZNOME` is virtual. Also expected.
- `F2_ZZPESO` is described and doesn't exist. Someone created the row, and the change never reached the database. A screen that tries to store that field will fail.
- `F2_ZZCARGA` exists and isn't described. It may be left over from a field deleted from the dictionary, or a column created directly in the database. It holds content that no screen shows.

Notice `F2_EMISSAO`: the context is blank, and yet the field is real. Blank means real [@tdnsx3]. A query that filtered on `context = 'R'` would lose the field without a warning. The right filter is `context <> 'V'`, with care for null values, if the database allows them.

These four classes exhaust the possibilities. Let $B$ be the set of the database's columns and $R$ the set of the dictionary's real fields. The healthy state is $B = R \cup C$, where $C$ is the set of control fields. Every deviation falls in $R \setminus B$, described without existing, or in $B \setminus (R \cup C)$, existing without a description. Two sets, two questions, and no third case.

::: experimento Look for the four classes in your own database
You don't need an ERP. Take any system with a description beside it: a Python model with its tables, a spreadsheet of fields, the documentation of an API. Extract the names from both sides and run the same full join.

Before you run it, write down how many deviations you expect. Then classify each one: control, screen only, description only, database only. If the last two come out at zero, change a name on purpose and run it again. A comparison that has never reported anything may be right, or may be comparing the wrong thing. **Test the alarm before you trust its silence.**
:::

## The other questions the dictionary answers
The first pass introduced three tables. The guide lists fourteen [@tdndic]. Five of them change life for whoever writes queries.

| Question | Table | Column that answers |
|---|---|---|
| What table is this, and is it split by branch? | `SX2` | `X2_NOME`, `X2_MODO` |
| Does the field exist, and what do the values `F` or `L` mean? | `SX3` | `X3_CONTEXT`, `X3_CBOX` |
| Which other table is it linked to? | `SX9` | `X9_EXPDOM`, `X9_EXPCDOM` |
| What fills this field in by itself? | `SX7` | `X7_CDOMIN`, `X7_REGRA` |
| Who else is affected if this code changes length? | `SXG` | the group in `X3_GRPSXG` |

The columns are in TOTVS's public reference [@colunas]. The last row is the least known and the widest in reach. Fields in different tables can belong to the same **group**. When the length of the product code changes in the group, all its fields change together, including those the company created and placed there [@tdnsx3]. It is an elegant idea for those inside. For the fixed-width file the carrier receives, it is a break that arrives by surprise.

## The dictionary can write the query for you
If the links are in table rows, a program can turn them into SQL. It is the idea of the active dictionary, applied to someone reading from outside: instead of typing the join, you **derive** it. The program uses three invented rows of `SX9`.

```python rodar
SX2 = {"SF2": "SF2990", "SA1": "SA1990", "ZZ1": "ZZ1990"}
SX9 = [
    ("SA1", "SF2", "A1_COD+A1_LOJA", "F2_CLIENTE+F2_LOJA"),
    ("ZZ1", "SA1", "ZZ1_ROTA", "A1_ZZROTA"),
    ("SA1", "SF2", "A1_COD+A1_LOJA", "STRZERO(F2_X,6)"),
]
FIELDS = {"A1_COD", "A1_LOJA", "A1_ZZROTA", "ZZ1_ROTA", "F2_CLIENTE", "F2_LOJA"}


def link(dom, cdom, e_dom, e_cdom):
    a, b = e_dom.split("+"), e_cdom.split("+")
    if len(a) != len(b) or not set(a + b) <= FIELDS:
        return f"-- {cdom} and {dom}: read by hand: {e_cdom}"
    pairs = " AND ".join(f"{dom}.{x} = {cdom}.{y}" for x, y in zip(a, b))
    return f"JOIN {SX2[dom]} AS {dom}\n  ON {pairs}"


print("SELECT ...\nFROM", SX2["SF2"], "AS SF2")
for row in SX9:
    print(link(*row))
```

The first join came out whole, with customer **and** shop. People who write it by hand often forget the shop, and the first pass showed what happens. The second goes from the customer to the route, a company table.

The third is the reason for not automating everything. The documentation says that the columns of `SX9` hold **expressions** in the ERP's language [@tdnsx9]. Many are only field names joined by `+`. Some call functions, and their text isn't SQL. The program recognises that it doesn't know and hands the row to a person. A generator that tried to guess would produce a query that runs and links the wrong things.

There is also what the row doesn't say. The generator needs two filters that aren't in `SX9`, and it treats every link as if it were certain. It writes the **draft**. The cardinality, in `X9_LIGDOM` and `X9_LIGCDOM`, warns you when the join multiplies rows: from 1 to N, a sum on the 1 side is repeated N times.

## One table that holds a hundred lists
`SX5` is the table of generic lists: states, document types, conditions. Instead of one table for each short list, Protheus keeps them all together. Two columns form the key: `X5_TABELA` says **which list**, and `X5_CHAVE`, which item [@colunas].

The saving is real, and so is the mistake it invites. Anyone who joins only on `X5_CHAVE` finds item `01` of the list of states and the `01` of all the others. If 40 lists have an item `01`, each invoice becomes 40 rows, and the total comes out 40 times larger. The rule: **in a generic table, the list is part of the key.** The number of the list often appears inside the field's validation, in `X3_VALID`. The documentation itself gives the example of a state field validated against list 12 [@tdnsx3].

## Finding the link when nobody wrote it down
`SX9` may lack the link for a table the company created. What remains is to look at the data. The idea has a name: **inclusion dependency**. If every value of column $X$ appears in column $Y$, you write $X \subseteq Y$, and that is a clue that $X$ points to $Y$.

The theory dates from 1982. Marco Antonio Casanova, Ronald Fagin and Christos Papadimitriou studied these dependencies and gave complete rules for deriving some from others [@casanova1982]. Jana Bauckmann and colleagues dealt with the practical side: in integration projects with undocumented sources, inclusion is an excellent basis for **guessing** foreign keys. They also show that SQL is a poor tool for searching for them in bulk [@bauckmann2006]. We read both abstracts.

```python rodar
from itertools import permutations

customers = [("000001", "01"), ("000001", "02"), ("000002", "01"), ("000003", "01")]
invoices = [("000001", "02"), ("000002", "01"), ("000003", "02"), ("000001", "01")]
routes = ["01", "02", "03", "04"]

columns = {
    "A1_COD": {c for c, _ in customers},
    "A1_LOJA": {f for _, f in customers},
    "F2_CLIENTE": {c for c, _ in invoices},
    "F2_LOJA": {f for _, f in invoices},
    "ZZ1_ROTA": set(routes),
}


def candidates():
    for a, b in permutations(columns, 2):
        if columns[a] <= columns[b]:
            yield a, b


for a, b in candidates():
    print(f"{a:<10} fits in {b}")

orphans = sorted(set(invoices) - set(customers))
print("invoice pairs with no customer:", orphans)
```

There are six inclusions among five columns, and only two make sense as a link from invoice to customer. The others are coincidence or upside down. `F2_LOJA` fits in `ZZ1_ROTA` because both use `01` and `02`. A hurried tool would say that every invoice has a route.

The last line repays the effort. Column by column, everything fits. The **pair** `('000003', '02')` isn't in the register. There is an invoice for a shop that nobody registered. The column check doesn't see it. Meihui Zhang and colleagues worked precisely on finding keys with several columns, noting that earlier work had concentrated on single ones [@zhang2010].

::: teorema When coincidence is likely
Let a domain have $N$ possible values, of which $M$ appear in the reference column. A column unrelated to it, with $k \le M$ distinct values drawn from the same domain, fits entirely inside the reference with probability $\binom{M}{k}/\binom{N}{k} \le (M/N)^k$.
:::
::: demonstracao
There are $\binom{N}{k}$ possible sets of $k$ values, equally likely, and $\binom{M}{k}$ of them lie inside the reference's $M$. The ratio is $\prod_{i=0}^{k-1} \frac{M-i}{N-i}$. Since $M \le N$, each factor satisfies $\frac{M-i}{N-i} \le \frac{M}{N}$: cross-multiplying, $N(M-i) \le M(N-i)$ is the same as $iM \le iN$. The product of $k$ factors is at most $(M/N)^k$.
:::

Use the two extremes. A six-digit customer code has a million possible values. If 2,000 are in use, an unrelated column with three values fits by chance about 8 times in a billion. A **shop** code that only varies from `01` to `06`, with five of those values in the register, accepts any two values with a 67% chance. **A long code proves. A short code coincides.** That is why the search for links starts with columns that have many values, and the shop only comes in accompanied.

::: limite Zero exceptions isn't a proof
Jean-Luc Hainaut, who spent decades recovering the structure of undocumented databases, gives a table for reading the result of this check. With no exceptions: it may be a link, or an accident that comes undone tomorrow. With a few: it may not be a link, may be a link with wrong data, or a link that holds only under a condition. With many: it isn't one, or it is conditional [@hainaut2002, section 5.5]. The count asks the question. The answer comes from the program that writes, the screen or a person.
:::

# linhas
## `X2_ARQUIVO`: two official pages explain the ending of the name in two ways
The first pass said to read the physical name in `X2_ARQUIVO`, and not to assemble it. There is one more reason, which appears when you compare the documentation with itself.

The `SX2` page describes the pattern as the table's key, plus the code of the **business unit**, plus the character zero [@tdnsx2]. The material for developers from the same TOTVS describes the ending as the code of the **company** followed by a zero that pads the branch, and gives `SA1010` as an example [@querybuilder]. The two descriptions produce the same name in a plain installation. In a group with several companies and units, they may not.

You needn't decide who is right. The name is stored in a column. **Reading a value is better than deducing it from a rule**, above all when the rule has two versions.

The dictionary table itself has a name to discover. The 2026 material says to query `sx3` with no ending, in lower case, and warns that the version with an ending, such as `sx3t10`, must **not** be used [@skilldic]. That holds for the tool in that material. In your own database, list the tables whose name begins with `SX` before you copy any query, including those in this lesson.

## `X3_CAMPO` and the filter that needs trimming
Codes are kept in fixed-length columns, with spaces on the right. The TOTVS material says to use `TRIM()` when comparing dictionary texts, because without it the query may come back empty [@skillsql].

In the dictionary, which is small, trimming costs little. In a table with millions of invoices, it costs a lot. Applying a function to the column usually stops the database from using that column's index, as [aula:indice] explains. The way out is to trim **the value you are looking for**, or to pad it with spaces, and leave the column alone. That advice is this lesson's: check the execution plan in your own database.

## `X3_TIPO`: the dictionary's letter and what the database stores
| Letter | What the screen shows | How the documentation says it is stored |
|---|---|---|
| `C` | text | text |
| `N` | number with decimal places | 8-byte floating point, as we read it |
| `D` | date | text with 8 positions |
| `L` | yes or no | text with 1 position |
| `M` | long text | large object |

The table comes from the page about queries [@tdnqueries]. For the number, the page speaks of floating point "with 8 digits" and explains that it is a binary form and holds far more than 8 figures. We read that as 8 bytes, and the interpretation is ours.

Two consequences show up in reports. A date in text sorts correctly when it is in year, month, day order, and it doesn't accept arithmetic: "thirty days later" needs a conversion. And money in floating point makes a total miss by the last penny.

```sql rodar
CREATE TABLE item (text_date VARCHAR, floating DOUBLE,
                   exact DECIMAL(10, 2));
INSERT INTO item
  SELECT '20261230', 0.10, 0.10 FROM range(10);

SELECT sum(floating) = 1.0 AS float_agrees,
       sum(exact) = 1.0 AS decimal_agrees,
       round(sum(floating), 2) = 1.0 AS rounded_agrees,
       typeof(max(text_date)) AS type_of_date
FROM item;
```

Ten instalments of ten cents do **not** add up to one in floating point, and they do in decimal. Comparing totals for equality, in the month-end report, produces differences that don't exist. Round to the cent after adding, or convert to decimal on reading. Whoever reconciles with the ERP has to agree **at which step** to round.

## `X3_CONTEXT`: why anyone would create a field that doesn't exist
A virtual field looks like a whim and is a good design decision. The documentation gives the reason: to show the customer's name beside the code, **without** storing the name again on every invoice, which avoids redundancy [@tdnsx3]. It is normalisation with comfort. If the name changes in the register, the screen shows the new one.

And there lies the question that billing will ask. An invoice from March, seen in December, shows which name? December's. When the law or the contract requires the name on the day of issue, a virtual field won't do, and someone must have stored the copy. **Virtual answers "now". Stored answers "on that day".** The difference between the two is the one that appears in [aula:erpcrm], between the register and the document.

A detail for anyone importing data: the value of a virtual field is born of a function, kept in `X3_RELACAO` or in `X3_INIBRW` [@tdnsx3]. If the report has to repeat the calculation, the recipe is there, in the ERP's language. Copying the recipe into SQL creates a second version of the rule, which will age on its own.

## Columns that can't be read as text
Not every column in the dictionary says what it seems to. `X3_USADO`, `X3_RESERV` and `X3_OBRIGAT` hold internal codes, and the reference says to interpret them with the ERP's own functions: `X3Uso`, `X3Reserv` and `X3Obrigat` [@colunas]. Those outside don't have these functions.

The same material carries a ready-made query that lists as mandatory the fields with `X3_OBRIGAT` filled in [@skillsql]. It is a useful approximation, not the definition. Treat the result as a hypothesis and check two fields on the screen. If the screen lets you save without one of them, your reading is incomplete.

The title columns, on the other hand, are generous: there is a title and a description in Portuguese, Spanish and English [@tdnsx3]. A report for a head office abroad can take its names from `X3_TITENG`, instead of a translation made in a hurry. Check first whether they are filled in for the company's own fields. Those are usually the forgotten ones, and that sentence is trade experience, with no study behind it.

## `X3_NIVEL`: the field hidden on the screen is open in the database
The dictionary has a column for level. When it builds the screen, Protheus compares the field's level with the user's, and some people see fields that others don't [@tdnsx3].

Notice **who** makes the comparison: the program that builds the screen. An SQL query doesn't go through it. The inference is this lesson's, and it is uncomfortable: permission to read the database may show a data analyst the salary or the credit limit that the ERP hides from almost everyone.

```svg alt="The user reaches the table through the screen and passes a lock, X3_NIVEL; the SQL report goes straight to the credit field" legenda="Follow the two routes to the table. The upper one passes the level check. The lower one doesn't. It is this lesson's inference about where the check happens."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="14" y="28" width="120" height="56" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="74" y="52" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">user</text><text x="74" y="72" font-size="15" fill="#e6edf3" text-anchor="middle">on screen</text><rect x="14" y="150" width="120" height="56" rx="9" fill="#3a1f2c" stroke="#fb8b8b" stroke-width="2"/><text x="74" y="174" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">report</text><text x="74" y="194" font-size="15" fill="#e6edf3" text-anchor="middle">by SQL</text><rect x="284" y="28" width="102" height="178" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="335" y="58" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">SA1990</text><rect x="296" y="76" width="78" height="30" rx="5" fill="#17202c"/><text x="335" y="96" font-size="15" fill="#e6edf3" text-anchor="middle">name</text><rect x="296" y="116" width="78" height="30" rx="5" fill="#17202c"/><text x="335" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">route</text><rect x="296" y="156" width="78" height="30" rx="5" fill="#3a3214"/><text x="335" y="176" font-size="15" fill="#facc15" text-anchor="middle">credit</text><path d="M136 56H186" stroke="#34d399" stroke-width="3"/><path d="M222 56H280" stroke="#34d399" stroke-width="3" stroke-dasharray="6 5"/><path d="M280 50l10 6l-10 6z" fill="#34d399" transform="translate(-8 0)"/><rect x="186" y="30" width="36" height="52" rx="9" fill="#3a3214" stroke="#facc15" stroke-width="2"/><path d="M196 54V47a8 8 0 0 1 16 0V54" fill="none" stroke="#facc15" stroke-width="3"/><rect x="194" y="54" width="20" height="16" rx="3" fill="#facc15"/><text x="204" y="104" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">X3_NIVEL</text><path d="M136 178H280" stroke="#fb8b8b" stroke-width="3"/><path d="M272 172l10 6l-10 6z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.4s" repeatCount="indefinite" path="M136 178H276"/></circle><text x="206" y="166" font-size="15" fill="#fb8b8b" text-anchor="middle">no lock</text><text x="200" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">the lock is on the screen, not the table</text></svg>
```

Care comes in three parts. Before publishing, compare the level of each field you use with the report's audience. Ask the security team for a view without the high-level fields, instead of access to the whole table. And write in the query's record which restricted fields it reads. The dictionary does **not** mark personal data: none of the columns we read in the reference serves for that [@colunas]. The person who knows is whoever answers for data protection, and the conversation with them comes before the query.

## `X3_TRIGGER` and `SX7`: the value nobody typed
A field with `S` in `X3_TRIGGER` fires rules when it is filled in. They are in `SX7`: source field, expression, target field, condition [@colunas]. The person types the customer, and the payment terms appear by themselves.

For anyone analysing, this changes the interpretation. "Every invoice has 30-day terms" may be the customers' preference, or the effect of a trigger that nobody corrects. Before concluding anything about people's behaviour, see whether the field is filled in **by** them.

For anyone writing, the warning is harsher. The TOTVS material records that writing directly with SQL does **not** fire the dictionary's validations and triggers [@querybuilder]. A load made from outside leaves a record that looks complete and lacks the fields the triggers would have filled. It is one of the reasons why this lesson deals only with reading.

## `SX6`: the rule that isn't in the data
Sometimes the value is right, the field is right, and the number doesn't agree with the ERP's. The rule may live in a **parameter**. `SX6` holds the system's parameters, with names beginning with `MV_`, a type, a description and content, and a branch column [@colunas].

A parameter can say how many decimal places to round to, which kind of invoice enters a calculation or which date counts as the close. Changing one alters the result of a routine **without touching any field**. If your report repeats one of the ERP's calculations, note which parameters the calculation uses, with the value read and the date. And copy `SX6` along with the rest: that is where the answer lives to "why did it change, if nobody touched the query?"

## `SIX`: the key is an expression, and order rules
The `CHAVE` column lists fields separated by `+`. The first pass showed that the customer was second on the list. The general case: an index sorted by branch, customer and shop helps those who give the branch; helps more those who give branch and customer; and helps little those who give only the shop. The proof is in [aula:indice].

The dictionary adds something the database doesn't give: **what** the index was created for, in `DESCRICAO`, and whether it belongs to the system or to the company, in `PROPRI` [@colunas]. A company index with no description is a request for a conversation with whoever created it.

## Seven queries before the first one
Someone given the task "make a report on invoices" can spend twenty minutes like this, in order:

1. Look for the word in `X2_NOME` and in `X3_TITULO`. Note the candidate tables.
2. Read `X2_UNICO`, the table's unique key, and `X2_MODO`, how it is shared.
3. List the **real** fields, with title, type and length.
4. Read `X3_CBOX` for the one-letter fields. That is where `F` becomes "final consumer" [@tdnsx3].
5. Look for the table on both sides of `SX9`.
6. Look at the indexes, and whether your filter starts at the beginning of one of them.
7. Compare with the database's catalogue and keep the difference, with the date.

Step 4 prevents the commonest embarrassment: a column of letters in the board's report, with an invented legend.

Inside the ERP, the route is different. The 2026 material forbids opening `SIX`, `SX2` and `SX3` directly in code, and points to functions such as `RetSqlName` and `FWSX3Util` [@querybuilder]. The `FWSX3Util` class returns the list of a table's fields, with the option of leaving out the virtual ones [@tdnfwsx3]. This lesson's reading by SQL is for those **outside**, with permission to read, and never for writing.

# quebre
## When both sides write on the same line
The company changed a field's title. Six months later, the new release of the ERP brings another title for the same field. Which one stays?

TOTVS publishes the rules, column by column, for the tool that updates `SX3`. The general rule respects the user: what the customer is allowed to change isn't overwritten, with exceptions [@tdnupd]. A **new** field goes in whole. For a field that already exists, three families of rule cover the essentials.

| Columns, for example | Standard rule |
|---|---|
| `X3_TIPO`, `X3_VALID` | the package always updates |
| `X3_CBOX`, `X3_WHEN` | the package updates if it brings content; an empty value doesn't erase what exists |
| `X3_RELACAO`, `X3_VLDUSER` | the package fills in only if the target is empty |

The program imitates the last two families and adds a third idea, the **three-way merge**. Each case has three values: the base, which is the supplier's original; the customer's value; and the new package's.

```python rodar
def company_wins(customer, new):
    return customer if customer else new


def package_wins(customer, new):
    return new if new else customer


def three_way(base, customer, new):
    if customer == base:
        return new
    if new == base or new == customer:
        return customer
    return "CONFLICT"


# property: (base, customer, new package)
cases = {
    "only package changed": ("A", "A", "N"),
    "only company changed": ("A", "C", "A"),
    "company cleared it": ("A", "", "A"),
    "both changed": ("A", "C", "N"),
    "same change": ("A", "N", "N"),
}
print(f"{'case':<21} company  package  three-way")
for name, (base, customer, new) in cases.items():
    r = [company_wins(customer, new), package_wins(customer, new), three_way(base, customer, new)]
    a, b, c = (x or "(empty)" for x in r)
    print(f"{name:<21} {a:<8} {b:<8} {c}")
```

Read the first two rows of the output. "Company wins" preserves what the company did, and loses the improvement that nobody had touched. "Package wins" brings the improvement, and erases the company's work. In the third row, the company had **cleared** a value on purpose, and both rules bring it back. Neither gets everything right, and that isn't carelessness on the part of whoever wrote them.

::: teorema Two ways are not enough
No rule that looks only at the customer's value and the package's value can both (1) keep the change when only the company changed and (2) apply the new value when only the package changed.
:::
::: demonstracao
Take two different values, $x$ and $y$. In world 1, the base was $y$, the company changed it to $x$ and the package kept $y$. Requirement (1) asks for the result $x$. In world 2, the base was $x$, the company left it alone and the package brought $y$. Requirement (2) asks for $y$. In both worlds, the rule receives the same input: customer $x$, package $y$. It would give the same answer in both, and the answers required are different. So no such rule exists.
:::

One piece of information is missing, and no effort replaces it: **what was there before**. The TOTVS documentation tells of exactly this discovery. In the old model, the tool didn't know whether the customer had really altered a property that they **could** alter. The solution was to download the standard dictionary for the customer's current release, compare, and record what the customer had in fact changed [@tdnref]. It is the reference dictionary: the base that was missing. Once it has been processed, the rule for several columns becomes "if the customer didn't alter it, update" [@tdnupd]. And from release 12.1.2410 onwards it is mandatory for updating [@tdnupgrade].

```svg alt="Base A splits into company C and package N, which meet in a conflict" legenda="Both sides started from the same value. The base is what shows that both changed, and the final answer is left to a person."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="140" y="12" width="120" height="46" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="32" font-size="15" fill="#a9b7c6" text-anchor="middle">base</text><text x="200" y="51" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><rect x="20" y="104" width="130" height="46" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="85" y="124" font-size="15" fill="#34d399" text-anchor="middle">company</text><text x="85" y="143" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">C</text><rect x="250" y="104" width="130" height="46" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="315" y="124" font-size="15" fill="#6aaeff" text-anchor="middle">package</text><text x="315" y="143" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">N</text><path d="M168 60L104 102M232 60L296 102" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><text x="112" y="84" font-size="15" fill="#a9b7c6" text-anchor="end">changed</text><text x="288" y="84" font-size="15" fill="#a9b7c6" text-anchor="start">changed</text><path d="M85 152V182H315V152M200 182V204" stroke="#facc15" stroke-width="2.5" fill="none"/><rect x="120" y="204" width="160" height="40" rx="9" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="200" y="230" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">conflict</text><text x="200" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">without the base, nobody knows who changed</text></svg>
```

### Even with three ways, one case is left for people
When both have changed, to different values, the base doesn't settle it. The program writes CONFLICT. The TOTVS rule decides in the customer's favour. Both choices are legitimate, and the second has a silent cost: the supplier's new value didn't go in, and perhaps nobody knows.

Comparing three versions is a problem that has been studied. Sanjeev Khanna, Keshav Kunal and Benjamin Pierce examined `diff3`, the classic tool for merging texts, and showed that natural intuitions about it are **false** in general. Running the merge twice, for example, may give a different result from running it once [@khanna2007, p. 493]. In texts, part of the difficulty is aligning the lines. In the dictionary, the key does that work: `X3_CAMPO` says which row is which. It is a simpler case than theirs, and the real conflict is still there.

### Two official pages, two pasts
A note on sources. The page about the reference dictionary uses the column `X3_F3` as its example and says that, in the old model, it would **not** be overwritten [@tdnref]. The page of rules lists the same column among those the package updates when it brings content [@tdnupd]. The two don't agree about the past. It may be a change over time, or an exception we didn't find. We read both on 30 December 2026. For a column that matters, a test in a staging environment is worth more than the reading, and TOTVS itself recommends updating there first [@tdnupgrade].

### The age of each page is information too
| What it supports in this lesson | Last change declared |
|---|---|
| Active dictionary and links in `SX9` | 2012 |
| Stored types and `TOP_FIELD` | 2017 |
| Columns of `SX3` | 2023 |
| Columns of `SX2` | 2025 |
| Update rules and releases | 2026 |

An old page isn't a wrong page. The dictionary's general design has changed little, and the 2012 text still agrees with the 2026 material. What ages first is the physical detail: where the dictionary sits, how a type is stored, which release demands what. It used to sit in files on the server. Since release 12.1.2210, it must be in the database [@tdnupgrade]. Use the age to decide **what to test**: a concept from an old page, read it; a physical detail from an old page, check it in your own environment.

## The repeated row that nobody saw
For many years, the dictionary accepted two rows for the same field. From release 12.1.2210, `SX2` and `SX3` have a unique key, and TOTVS recommends looking for duplicates before updating. Since 12.1.2410, repetition in `SX5` or `SX6` prevents the update from finishing [@tdnupgrade].

For those querying from outside, the duplicate had a treacherous effect. The join between `SX2` and `SX3` returned the field twice, and a total built on top of it doubled. No error appeared. The defence is one line: count the distinct fields and compare with the plain count **before** joining.

## Why the rule left the database, and what was lost
Leaving integrity in the application is a choice with a reason: a product that runs on PostgreSQL, SQL Server and Oracle avoids depending on the differences between them. The choice is common outside ERPs too.

Panos Vassiliadis and colleagues looked at the history of six open projects that used foreign keys. The six were the **only** ones with keys in a larger collection. In two of them, content publishing systems, the keys kept vanishing until none was left. In one, the comments in the code tell why: they caused trouble, and removing them was the shortest way out [@vassiliadis2019, p. 14-15]. The authors point to an illusion that fits well here. When the values come from lists on the screen, developers believe that the application guarantees consistency. The belief forgets those who write to the database from outside, and forgets the defects in the list itself [@vassiliadis2019, p. 15].

Dong Qiu, Bixin Li and Zhendong Su reached something similar in ten applications: the constraint between tables was hardly used [@qiu2013, p. 130]. They also measured the price of changing the schema. Each elementary change came with 10 to 100 lines of changed code, on average, and between 60% and 90% of the changes fell on 20% of the tables [@qiu2013, p. 132-133]. These are open programs, not ERPs. The second measure suggests where to put the watch: on few tables, the ones that change most.

### How a rule vanishes little by little
The case told in the study deserves two minutes. The project began without foreign keys, gained dozens and ended with none [@vassiliadis2019, p. 14-15]. Every step had a reason.

- First 22 went, because the column type on one side didn't match the other.
- Then 10, because some tables changed storage engine and others didn't.
- Then 3, with a comment that said, in short, that they made the writing fail and that someone should look into it.
- Then a few more, because the installation filled the tables in alphabetical order and one depended on another.

None of those people decided to give up consistency. Each solved the day's problem. The sum was an architecture decision that nobody took, and you can only see it by reading every version. A company's dictionary changes in the same way: a repeated field here, a validation switched off there. It is one more reason to keep the daily copies for years, and not only yesterday's.

### What is lost is the refusal
What is lost without the rule in the database is the **refusal**. The database accepts the invoice for the shop that doesn't exist. The error only shows in the report, months later, as a blank customer. The inclusion query from the previous section does, after the fact, what the rule would have done before.

## Other defects that arrive without a message
**The column that came to mean something else.** The field is the same, the type is the same, and option `R` gained another meaning in `X3_CBOX`. No comparison of names and types catches that. Include `X3_CBOX` and `X3_TITULO` in the daily copy.

**The real field that stopped being filled in.** It is in the dictionary and in the database, with values up to March. The screen moved to another field, and the report went on reading the old one. Measure, by month, how many rows have content.

**The change that locks the table.** Willie Lawrence da Paz Silva studied, in a real application and in experiments, schema changes that leave the data unavailable while they run. He calls them blocking operations. Solutions suggested by people in the industry were implemented and tested in the work [@silva2023]. We read the abstract. Creating a field is one row in the dictionary, and it may be a stoppage in an enormous table.

## The field that nobody defended
The Ipê distributor is going to update the system. Marta, from the consultancy, brings a good proposal: remove unused fields, because each of the company's 85 fields has to be tested again at every release. She ran a query and found **40 fields empty for the last 90 days**.

The list goes up on the screen at the meeting. One of the rows is `A1_ZZOBS2`, description "internal use". Someone laughs.

Rui doesn't laugh. He has looked after the system for fourteen years, and the description is his. "If you touch that, it'll stop," he says. Marta asks what will. "I don't remember now. But it will." Ana, from billing, looks at the floor. The silence is bad for both of them. Rui's sentence sounds like attachment. Marta's question sounds like an interrogation.

Joana, from the data team, is chairing. She could call for a vote. She calls for another query.

```sql rodar
CREATE TABLE field (name VARCHAR, description VARCHAR,
                    full_90d INTEGER, full_year INTEGER);
INSERT INTO field VALUES
  ('A1_ZZROTA', 'route', 98, 97),
  ('A1_ZZOBS2', 'internal use', 0, 3),
  ('F2_ZZTEMP', 'temp', 0, 0), ('F2_ZZSAFRA', 'harvest', 0, 41);
CREATE TABLE reference (name VARCHAR, place VARCHAR);
INSERT INTO reference VALUES
  ('A1_ZZROTA', 'index'), ('A1_ZZROTA', 'report'),
  ('A1_ZZOBS2', 'trigger'), ('A1_ZZOBS2', 'night label'),
  ('F2_ZZSAFRA', 'report');

SELECT c.name, c.full_90d, c.full_year,
       count(r.place) AS cited,
       CASE WHEN c.full_year = 0 AND count(r.place) = 0
            THEN 'candidate' ELSE 'ask' END AS step
FROM field AS c LEFT JOIN reference AS r ON r.name = c.name
GROUP BY 1, 2, 3
ORDER BY c.full_90d, c.full_year, c.name;
```

The field was empty for the 90 days and appears filled in 3 times in the year. It is cited in two places: a trigger and the night dispatch label. Joana telephones Bento, who runs that shift. "That's the one for dangerous goods," he answers. "When the customer receives solvent, the note goes on the label. We've used it three times this year. If it isn't there, the driver can't unload."

Rui was right about the fact and had no way of proving it. Marta was right about the cost and had measured the wrong thing. "Empty for 90 days" is a good definition of **infrequent**. The harvest field, `F2_ZZSAFRA`, was empty too, because it was December. Run on the whole list, the query shows that 25 of the 40 fields are cited somewhere.

### Ninety days see little
You can calculate how much Marta's window hides. Suppose a field is used $k$ times a year, on unrelated days. The chance that no use falls in the last 90 days is $(1 - 90/365)^k$.

| Uses per year | Chance of looking dead over 90 days |
|---|---|
| 1 | 75% |
| 3 | 43% |
| 12 | 3% |

A field like the one on the label looks dead almost half the time. To have a 95% chance of seeing a use that happens three times a year, the window needs some 230 days. And what is seasonal doesn't even follow this sum: the harvest has its month, and a 90-day window in December would **never** see it. Use at least twelve months, and ask about what happens every two years.

### The sum the proposal left out
Retesting a field costs half an hour, in two updates a year. Removing 40 fields saves 40 hours, or **R$6,000** a year, at R$150 an hour. The other side of the sum: a night of stopped dispatch costs R$18,000. If each field removed has a 2% chance of being the wrong one, unrelated to the others, the chance of hitting a wrong one in 40 is $1 - 0.98^{40}$, or **55%**. The expected loss, almost R$10,000, is more than the first year's saving.

Asking the users costs 15 minutes per field: 10 hours, R$1,500. If the question brings the chance of error down to 0.2% per field, the risk over the 40 falls to 8%, and the expected loss to about R$1,400. Removing **after asking** pays. Removing by the list doesn't. The amounts are invented, and the shape of the sum is what you take away: a small chance, repeated 40 times, stops being small.

### What was at stake for each of them
Marta has a deadline and a fixed-scope contract. Every field that stays is an hour she didn't charge for. Rui has fourteen years of decisions that nobody asked him to write down. The list on the screen, with laughter, turned his memory into a debt. Bento wasn't at the meeting, and he was the one who would have lost the night.

There is research on concentrated knowledge, on other ground. Guilherme Avelino and colleagues estimated, for 133 popular open projects, how many people would have to leave for the project to be in trouble. In 65% of them, **one or two** [@avelino2016, p. 1]. The people consulted named documentation as the most effective practice against this [@avelino2016, p. 10]. A second study by the group tempers the alarm: of the projects that lost their core people, 41% survived because others took over [@avelino2019, p. 1]. Those are open projects, with the code in everyone's sight. A field called "internal use" doesn't give a newcomer the same chance.

Joana had choices, and none came free. Keeping the 85 fields avoids the quarrel and postpones the bill. Removing the 40 on schedule proves the list right and risks the night. She proposed the third: remove only those that nobody cites and nobody filled in during the year, ask about the others, and **write the answer in the dictionary itself**. The price: two more weeks, and Marta has to explain the delay to whoever hired her. Rui needs free hours for a task that appears in no report.

What Joana said, in front of everyone, was short: "Rui, your objection prevented a stoppage. What's missing is for it not to depend on your being in the room. Marta, your proposal still stands, with a better filter."

::: exercicio A description and a message
Write the description of `A1_ZZOBS2` in up to 60 characters, so that an outsider decides correctly. Then write to Rui, in up to 70 words, asking for the descriptions of the other 24 cited fields. He felt exposed at the meeting.
:::
::: solucao
**Description:** "Dangerous goods note; prints on the night label (Bento)". That is 55 characters, counting spaces. The limit of 60 belongs to the exercise: check the column's length in your own environment.

**Message:** "Rui, the meeting put a list on the screen without saying where it came from, and that was my fault. You prevented a stoppage. I want your memory to count even when you're on holiday: I've set aside Thursday and Friday afternoon, already agreed with your manager, for us to write up the 24 fields together. You dictate, I type, and the record carries your name. Does that suit you, or would you prefer another way?"

**Marking, one point each.** Does the description say what breaks and who knows? Does it fit? Does the message own the writer's part? Does it offer real time, and not only praise? Does it leave Rui a choice? "Please document the pending fields by Friday" scores zero, however polite: it asks for the work and hides the time.
:::

**One step up.** A principal sees that the description "internal use" was accepted by the system, by the reviewers and by fourteen years of managers. The defect lies in the process, and one rule closes it: no new field goes in without a purpose and an owner. Those who lead can read one line further. The company paid Rui to fix things fast, and praised him when he did. It never paid for the record. Management bought speed for fourteen years and received the bill now, at a meeting where someone laughed at the wrong person.

# agora
## The daily copy that warns before things break
The first pass's decision was to copy the dictionary every day and compare. This is the smallest design that works.

**What to copy.** `SX2`, `SX3`, `SIX`, `SX7`, `SX9` and the database's own list of columns. Only the tables that some published query uses. Keep the date on every row.

**What to compare.** Six questions, from the most serious to the least:

| Change | What to do with the publication |
|---|---|
| A field in use vanished from the database | block |
| The type changed | block |
| The length changed, or the field's group changed | block fixed-width exports; warn the rest |
| The field went from real to virtual, or the reverse | block |
| The title or the list options changed | warn, and a person reads |
| New field | record, without a warning |

**What each query declares.** The list of fields it uses, in a file beside it. Without that, the comparison warns about everything, and within a month nobody reads it.

**Who answers.** One name per table. A warning with no owner is noise with a date.

**How many tables to watch.** Start with the ones that hurt. Suppose 60 tables in use and 100 changes a year. If the concentration is the one Qiu and colleagues saw, 60% to 90% of the changes on 20% of the tables [@qiu2013, p. 133], watching the 12 most active catches 60 to 90 of the 100. The other 48 cost four times as much and deliver the rest. The proportion comes from open projects: use it to start, and count your own.

**How many warnings fit.** A warning is only worth something if someone reads it. If 200 warnings a month bring 4 that matter, the person learns that warnings are noise: she is right 98% of the time when she ignores them. Cut by the list of declared fields until about ten are left, with 4 good ones. The work of tuning warnings isn't a finishing touch. It decides whether there is a fifth month.

## One request from start to finish: "sales by route, by Friday"
The logistics manager asks for the value of invoices by delivery route. Joana follows the seven queries.

1. **Word.** "Rota", route, appears in `X2_NOME` for `ZZ1` and in `X3_TITULO` for `A1_ZZROTA`. A company table and a company field. The route is on the **customer**, not on the invoice.
2. **Key.** `X2_UNICO` for `SA1` gives branch, code and shop. The route can change by shop.
3. **Real fields.** `A1_ZZROTA` is real, text of 2. `F2_VALBRUT` is real, numeric.
4. **Options.** `X3_CBOX` for `A1_ZZROTA` is empty. The names of the routes are in `ZZ1`.
5. **Link.** `SX9` links `SA1` to `SF2` by code and shop. `ZZ1` to `SA1`, by route.
6. **Index.** The request is by period. No index she found starts with the date. A heavy query: better at dawn, or on the copy.
7. **Database.** The columns exist.

In twenty minutes she has the draft of the query and **one question that changes the result**: the customer's route is today's. A shop that moved from route 2 to route 5 in October takes the whole year's invoices to route 5. The report is good for planning the week and misleads anyone who wants to assess route 5 over the year.

Joana writes before coding: "the value comes out by the customer's **current** route. For the route on the day of delivery, we need the dispatch record. Which of the two do you want?" The dictionary didn't give the answer. It showed that the question existed.

Brazilian research has already dealt with both ends. Gilmar Kavalco studied, in 2001, automatic control of the evolution of the schemas that feed a data warehouse from operational systems [@kavalco2001]. Alexandre Almeida proposed, in 2010, a component that generates and evolves an information system's database from a model of business objects, with ready-made operations for the changes [@almeida2010]. We read both abstracts. The first observes the change from the receiving side. The second governs it from the creating side. The active dictionary of Protheus belongs to the second family, and your daily copy to the first.

## The record of a field made in-house
A sixty-character description doesn't tell the whole story. For the fields that someone defends, a record outside the dictionary is worthwhile, with its address in the description. This is the one for `A1_ZZOBS2`, completed.

| Question | Answer |
|---|---|
| What it is for | to warn that the customer receives dangerous goods |
| Who decided, and when | night dispatch, after an unloading was refused |
| Who fills it in, and how often | customer registration; about 3 times a year |
| What breaks if it goes | the label comes out without the warning, and the driver doesn't unload |
| Where it is cited | a trigger and the label template |
| Who confirms its end | the head of night dispatch |
| Review at | the next change of label system |

The fourth row is the one that decides. If nobody can fill it in, the field is a candidate for removal, and the doubt goes to those who work with it. A written "I don't know" is worth more than "internal use".

## When not to build all this
- **One query, once.** Read the seven queries in the previous section, note the date and carry on.
- **There is a published API that brings the data.** It hides the dictionary from you, and that is an advantage. Compare the cost in [aula:protheusrest].
- **Nobody has permission to read the database.** Settle that in writing first. Reading without authorisation isn't a technical short cut, it is an incident.
- **The team has nobody to read the warnings.** One warning a week that is read is worth more than sixty a day that are filed.

## Exercises
::: exercicio 1. Read three rows
What do you conclude from each `SX3` row, and what question would you ask? (a) `A1_ZZCRED`, type `N`, blank context, ownership `U`. (b) `F2_ZZLUCRO`, type `N`, context `V`. (c) `B1_ZZCOR`, type `C`, options `A=Blue;V=Green`, and in the database there are rows with `R`.
:::
::: solucao
(a) A company field, numeric and **stored**: blank means real. Question: who fills it in, and in what unit? (b) A company field that exists only on the screen. Don't look for the column. Question: which function works it out, and which cost does it use? (c) There is a value outside the list. Either option `R` existed and was withdrawn, or someone wrote from outside. Question: what date are those rows? If they are old, the list changed. If they are from yesterday, there is a door open.
:::

::: exercicio 2. Calculate the coincidence
A company field holds 4-digit codes, from `0000` to `9999`. A reference table has 3,000 codes from the same domain. The suspect column has 5 distinct values, all in the reference. What is the upper limit for the chance that this is an accident, if the values were drawn at random? And with 3,000 replaced by 9,000?
:::
::: solucao
The limit is $(M/N)^k = (0.3)^5 = 0.24\%$. The inclusion is a good clue. With 9,000, $(0.9)^5 = 59\%$. The same observation means almost nothing, because the reference occupies almost the whole domain. Two warnings: real values aren't drawn at random, and codes created in sequence from `0001` include one another far more often. Compare with a column that you **know** to be unrelated.
:::

::: exercicio 3. Merging with a base
For each case (base, customer, package), give the three-way result: ("10", "10", "12"); ("10", "15", "10"); ("10", "15", "12"); ("10", "12", "12"); ("", "15", ""). Then say in which of them someone has to be told.
:::
::: solucao
"12": only the package changed. "15": only the company. Conflict: both changed. "12": the same change, with no dispute. "15": the company filled in what was empty. The warning is compulsory in the third case. It is worth warning in the fourth too: the company maintained an adaptation that is now standard, and can delete it from its own list.
:::

::: exercicio 4. Prove the limit of the daily comparison
Show that comparing yesterday's copy with today's doesn't detect a change made and undone on the same day. Give an example in which that causes damage, and a remedy.
:::
::: solucao
The comparison is a function of the two copies alone. If today's dictionary equals yesterday's, it returns "nothing changed", whatever path lay between the two. Damage: at 10 am someone reduces a field's length, the write cuts the texts, and at 4 pm the length goes back. The dictionary is the same, and the texts are lost. Remedy: record the **event**, with who and when, in the tool where the change is made. The daily photograph confirms the state. It doesn't tell the story.
:::

::: exercicio 5. Choose the source
A manager asks: "Does the customer's CNPJ, the Brazilian company number, fit in our new field if it has letters?" Say in what order you consult database, `SX3`, `SXG` and a person, and why.
:::
::: solucao
`SX3` first: the **declared** type and length. If it is `C`, letters fit; if there is a mask or a validation, they may refuse them, and they are in the neighbouring columns. `SXG` next: if the field is in a group, changing one changes all. Then the database: the **physical** length and a real example value. The person last, with the right question: "which outside systems receive this field, and at what width?" No dictionary knows who is on the other side of the file. The rule for the number with letters is in [aula:nfe].
:::

## A qualifying case: the update that broke nothing
::: exercicio 6. The Taquari Mill
The company, which is fictional, updated its ERP on Saturday. All the tests passed. On Thursday, the cost of freight on the dashboard fell by 12%. The facts:
- The daily comparison reported nothing.
- No field changed its name or type.
- `F2_ZZFRETE` belongs to the company, is real, and is filled in by a trigger in `SX7`.
- The new release brought a standard field for the same purpose, and the screen now shows both.
- Since Monday, 30% of the invoices have the new field filled in and the old one empty.
- The dashboard reads only the old one.
- The analyst who created the field left two years ago. The description says "freight".

Explain what happened, what to do today, what to change in the process and how to tell the board. One page.
:::
::: solucao A defensible answer, with comments
**What happened.** The schema didn't change in a way the comparison could see. The **use** changed. Two doors to the same fact, and the dashboard looks at one. It remains to check whether the trigger still fires when someone fills in only the new field.

**Today.** Put a notice on the dashboard with the date the problem began. Count how many invoices have only the new one, only the old one, both and neither. In those with both, see whether the values agree: if they don't, the fields are **not** the same fact, and adding or swapping them would be a second mistake. Only then correct the query, with the rule written down.

**Who decides.** The question "which field counts?" belongs to billing and logistics. The data team shows the count and the consequences. If it decides alone, it again creates a field without a history.

**In the process.** Add three signals to the comparison: a new field in a watched table now raises a warning **in the week of the update**; the proportion filled in for each field in use, with an alarm on a sudden drop; and options and titles. Write the description of `F2_ZZFRETE` with origin, rule and owner.

**To the board.** "Freight didn't fall. Since Monday, 3 in every 10 invoices record the amount in a field that the dashboard didn't read. The right number comes out tomorrow at 10 am. The update worked as planned, and our watch didn't measure what changed. It now will." Without blaming the analyst who left, or the new release.

**Marking criteria, two points each.** Does it distinguish a change of schema from a change of use? Does it test whether the two fields say the same thing **before** joining them? Does it leave the decision about meaning with the business areas? Does it propose a signal that would have caught the case? Does the message start with what the board needs to know? Anyone who blames the supplier for "creating a repeated field" misses the point about the process: a standard field was foreseeable, and it was on the list of new fields that nobody read.
:::

## A research project that fits into one semester
**Question.** Which signal in the dictionary predicts that a field created by the company is really unused?

**Method.** In three companies that allow reading, list the fields with ownership `U`. For each one, record: use over 90 days and over 24 months; citation in index, trigger, relationship and report; quality of the description, judged by two people. Then ask the users.

**Measure.** How many fields "empty for 90 days" are declared to be in use, by type of signal. Agreement between the two people who judged the descriptions.

**Threats to validity.** Those who answer may defend a field out of habit. Three companies don't represent the market. Reading the code of the customisations is left out if the company doesn't allow it, and the missing citation may be there.

**Care.** Only field names and counts leave the company, with written authorisation. Field content, never: a note about a customer is somebody's data.

# lembrar
## What is firm, what was measured and what is a choice
**Firm, by documentation.** The Protheus dictionary is active: the screens read it. A blank context means a real field. The links between tables are in `SX9`, not in the database. `SX2` and `SX3` have had a unique key since release 12.1.2210. There are published rules for who wins in each column. All read on 30 December 2026, on pages of very different ages: some are from 2012 and 2017.

**Firm, by proof.** Looking only at the customer's value and the package's, no rule gets both simple cases right. An accidental inclusion is unlikely when the domain is large and likely when it is small. Comparing two photographs doesn't show what was done and undone between them.

**Measured, with a limit.** Obscure names hamper language models in choosing tables and columns, in nine databases, one of them an ERP's. Schema changes pull 10 to 100 lines of code with them, in ten open projects. Foreign keys are rare in open projects, and are sometimes removed because they cause trouble.

**This lesson's choice.** The seven queries, the table of severity, the sum for the 40 fields and the text of the message to Rui. They are proposals. The numbers in the case are invented.

**How far we read.** Of this lesson's 32 sources, 8 were read only in the abstract: Halevy and colleagues; Bauckmann and colleagues; Casanova and colleagues; Zhang and colleagues, from 2010; Aulbach and colleagues; Kavalco; Almeida; Silva. Of these we state what the abstract states. None of the academic studies deals with Protheus: **we didn't find, in this search, peer-reviewed research on its dictionary.** What is said of the product comes from TOTVS itself.

## The underlying debate: describing inside or outside the database
Putting the definition of the data in the application's own tables solves a problem that the database solves badly: letting each customer extend the system without touching the code. Stefan Aulbach and colleagues describe the same situation in programs rented over the internet, where many customers share a database. Since the database doesn't offer extension, sharing and evolution, the application builds them on top, and the database becomes a **store** that keeps without managing [@aulbach2011]. They see a loss in this, because ready-made database functions have to be rebuilt, and they propose that the database should learn to do the work. We read the abstract.

Those who defend the application's route answer with the result: very different companies use the same product, on three databases, and each has its own fields. The company with 85 fields exists because this works.

The two positions agree on who pays: **those who read from outside**. For them, the database no longer tells the whole story. That is this lesson's reason for being. And it is also an argument for not reading from outside when there is a published contract.

### Is the idea worth imitating in your own system?
People who see the dictionary for the first time often want one. Three questions cool the wish or confirm it.

**Who will create fields: customers or your team?** If it is the team, a change of code with a test is cheaper and safer than a system for changing the system. An active dictionary pays for itself when many people outside need to extend without programming.

**Do you accept rebuilding part of the database?** Types, validation, links between tables, evolution: whatever the application takes on, the database stops checking. The work doesn't vanish, it changes place.

**Will those who read from outside have a contract?** If the answer is no, you are creating for another team the problem that this lesson teaches people to work around.

## Open questions
::: aberto Does an assistant that receives the dictionary make fewer mistakes?
The study by Luoma and Kumar proposes views with more natural names and measured the gain in its own databases [@luoma2025, p. 22]. We found no test with the dictionary of a Brazilian ERP. **How to investigate:** the same 50 questions, with and without the rows of `SX3`, `SX9` and `X3_CBOX`, with the answer checked by someone who knows the business. **Threat:** the query that runs and answers wrongly is the commonest kind, and counting only those that fail hides the problem.
:::
::: aberto Can a change of meaning be detected?
Same name, type and length, different use. The distribution of the values changes, and it also changes at Christmas. **How to investigate:** inject swaps of meaning into real anonymised data and measure how many a distribution monitor finds, and how many false alarms it gives in a year. **Threat:** invented swaps are sharper than those of real life.
:::
::: aberto Who writes the description, and what makes it survive?
Avelino and colleagues heard that documentation is the best defence [@avelino2016, p. 10]. Hearing isn't measuring. **How to investigate:** choose fields at random to receive a description with purpose, owner and what breaks; two years later, count those removed by mistake or kept without use. **Threat:** those who take part begin to look after all the fields better, including the ones not chosen.
:::

## What would make this lesson change its advice
- If TOTVS published the dictionary as a contract with a version and notice of change, the daily copy would become a museum piece.
- If the links in `SX9` came to be declared in the database as well, half the search by inclusion would lose its use.
- If a study showed that assistants get obscure names right without help, the translation would still be useful to people, who read too.

## Six habits to take away
1. Ask the dictionary what it means, and the database what exists.
2. Read the table's name, instead of assembling it.
3. Treat a blank context as real.
4. Distrust inclusion in a short code.
5. Before deleting, look for citations and ask whoever works at night.
6. Write in the description what breaks and who knows.

Now that the map has been read, the two filters are missing without which every query in this lesson lies in production: the deleted record and the branch. Go on to [aula:protheusfilial].
