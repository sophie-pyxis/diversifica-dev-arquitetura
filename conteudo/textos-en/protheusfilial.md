# ideia
## A Protheus table keeps two questions inside every row
The first pass gave the rule: for each table, only what is active and only the right branch. What remains is to say what kind of thing this rule is, because that decides where it ought to live.

In an ordinary database, the `customers` table contains the customers. A row exists or it does not. In Protheus, the physical table contains **candidates** for customer. Two columns decide which of them count for the person asking: the `D_E_L_E_T_` mark says whether the row still counts, and the branch column says for which unit it counts. The table people have in mind, "this shop's customers", is not stored anywhere. It is the result of a filter.

::: definicao Physical table, active part and visible table
Let $T$ be the physical table and $f$ the branch of the person asking. The **active part** is $A(T) = \sigma_{D\_E\_L\_E\_T\_ = \text{space}}(T)$, the rows with no mark. Let $g_T(f)$ be the branch text that table $T$ stores for someone in $f$: blank if the table is shared, $f$ if it is exclusive. The **visible table** for $f$ is $V_f(T) = \sigma_{\text{branch} = g_T(f)}(A(T))$. A query $Q$ is **well filtered** when its answer depends only on the visible tables: $Q(T_1,\dots,T_n) = Q(V_f(T_1),\dots,V_f(T_n))$. (This wording is the lesson's own.)
:::

The definition changes the conversation. "Adding the filter" sounds like good manners from someone who writes carefully. "Querying the visible table" is a matter of **which table** was queried. Whoever forgets the mark has not made an imprecise query about customers. They have made a precise query about a different set.

## The rule is fifty years old, and the ERP applies it only on the inside
In 1974, Michael Stonebraker and Eugene Wong described access control in INGRES, one of the first relational databases. The idea: the person's query is **modified** before it runs, so that the modified version has no way of violating access [@stonebraker1974]. The person asking writes about the whole table. The system adds the filter. Nobody depends on anybody's memory.

Thirty years later, Shariq Rizvi and colleagues started from the place where the market had stopped: row-level control often sits in application code, which has many drawbacks, and they propose declaring it in the database through authorisation views [@rizvi2004].

Protheus sits between the two. On the inside, TOTVS's public material shows parts that help people write the right query: the `FWxFilial` function gives the branch text for each table, `RetSQLName` gives the physical name, and the `%notDel%` macro turns into the deletion filter in embedded SQL blocks [@totvsquery; @totvsbanco]. A person still writes each of them. On the outside, whoever opens the database with a reporting tool has none of these. They find the physical table and a convention the database knows nothing about.

That is how one company can have correct screens and wrong dashboards over the same data. The screen queries visible tables. The dashboard queries physical ones.

## Three similar marks that answer different questions
| Mark | The question it answers | Who knows the answer |
|---|---|---|
| Logical deletion | Does this record still count? | The row, in `D_E_L_E_T_` |
| Branch | For which unit does it count? | The row and the dictionary, in `X2_MODO` |
| Block or cancellation | It counts, but may it be used? | A business field in the table |

The third row is the trap. TOTVS's public example for counting customers uses the two usual filters and also excludes those whose `A1_MSBLQL` equals `1`, with the comment "not blocked" [@totvspadroes]. A blocked customer is not a deleted customer: the record exists, appears on screen and has a history. Counting "active customers" without saying which of the two is meant produces two correct numbers and an argument. Which field each table uses, and with which values, is a question for the dictionary, in the lesson [aula:protheusdic].

The branch also has a neighbour that causes confusion. From the database's point of view, the design is several residents in one table, with a column saying whose each row is. Flávio Sousa, in a doctoral thesis at the Federal University of Ceará, describes this shared-table model, in which some rows belong to each tenant, and notes that detailed studies of its isolation and security were missing [@sousa2013, p. 22]. The lesson [aula:tenant] covers the choice between models. The difference here is that branches are not customers who are strangers to each other. They are parts of one company, and they sometimes **want** to see each other's rows. The filter separates by default, and not for secrecy.

# imagine
## The porter's book is right about the margin and hides who decides on the page
**Where it is right.** The asterisk does not remove the message, and the reading depends on the reader. The book is correct the whole time. The error happens in the voice of whoever reads it out.

**Where it misleads.** In the book, the eye sees the margin and the message together. In a query, the margin is a column that only appears if somebody asks for it. A report with twelve handsome columns does not show that the mark was there. There is another difference: at the porter's desk, the cancelled message and the new one are three lines apart. In the database, the old record and the new one have the **same code**, and the join picks up both without hesitating.

**What it hides.** The page of useful numbers "belongs to everybody" because somebody decided so. A block with its own caretaker may want its own page. In Protheus that decision has an address, the sharing mode of the table, and the Break it on purpose part shows what happens when two departments disagree about it.

# preveja
## The error nobody fixes is the one that returns a number
The question in the first pass had three answers, and the most treacherous was 300. It is the total of someone who remembers the repeated customer record and assumes that both invoices double. Only the one for 100 doubles: shop 01 has two records, one of them deleted, and shop 02 has a single one. Without the customer filter, branch 01 would add up to 250. Predicting the wrong value means knowing how many copies each row finds. The lesson [aula:joindup] shows the general calculation.

Toni Taipalus, Mikko Siponen and Tero Vartiainen analysed more than 33,000 queries written by 237 students on an introductory database course. One of their groups of defect is called expression error, and the member that appeared in all the queries they set was the **missing expression**: the condition nobody wrote [@taipalus2018, p. 17]. The share of queries with some error from this group ran from 9.3% to 59.5%, depending on the exercise [@taipalus2018, p. 20]. The authors observe that a syntax error is the one people find and fix with least effort, because there is a message [@taipalus2018, p. 21].

These are students, and not analysts with ten years in the job. What the research supports here is the mechanism: a missing condition is a **logical** error. The database has no way to warn you, because the query is valid and answers another question.

Stefan Brass and Christian Goldberg studied the opposite case, the condition that contradicts itself and always returns nothing. In one exam question they analysed, 10 out of 70 students wrote an impossible condition, and the databases of the day ran it without a warning [@brass2004, p. 1]. That is the colleague's case in this lesson's challenge: comparing a blank branch with `01` is not forbidden, only never true.

## Two of the five filters change nothing today
Before reading the output, try to predict it. The program below rebuilds the lesson's correct query and removes one filter at a time. Which removals change the total of 220?

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE SA1990 (A1_FILIAL, A1_COD, A1_LOJA, D_E_L_E_T_);
INSERT INTO SA1990 VALUES
  ('  ', '000001', '01', ' '),
  ('  ', '000001', '01', '*'),
  ('  ', '000001', '02', ' ');
CREATE TABLE SF2990 (F2_FILIAL, F2_DOC, F2_CLIENTE, F2_LOJA,
                     F2_VALBRUT, D_E_L_E_T_);
INSERT INTO SF2990 VALUES
  ('01', '000010', '000001', '01', 100, ' '),
  ('01', '000011', '000001', '02',  50, ' '),
  ('02', '000010', '000001', '01',  70, ' '),
  ('01', '000012', '000001', '01', 999, '*');
""")

FILTERS = {
    "active customer": "c.D_E_L_E_T_ = ' '",
    "customer branch": "c.A1_FILIAL = '  '",
    "customer shop": "c.A1_LOJA = n.F2_LOJA",
    "active invoice": "n.D_E_L_E_T_ = ' '",
    "invoice branch": "n.F2_FILIAL IN ('01', '02')",
}


def total(without=None):
    used = [f for name, f in FILTERS.items() if name != without]
    return db.execute(
        "SELECT sum(F2_VALBRUT) FROM SF2990 n JOIN SA1990 c"
        " ON c.A1_COD = n.F2_CLIENTE WHERE " + " AND ".join(used)
    ).fetchone()[0]


right = total()
print("with all five filters:", right)
for name in FILTERS:
    t = total(without=name)
    print(f"without {name:<16} {t:>5}  difference {t - right:>5}")
```

Three removals shout and two stay silent. Removing the customer branch changes nothing, because every record in this copy has a blank branch. Nor does removing the list of branches, because the list contains them all.

The silence is the problem. Anyone who tests the query today concludes that the two filters are decoration, deletes them, and the test stays green. On the day somebody makes the customer table exclusive, or opens branch 03, the report changes without a single line of it having changed. **A filter that makes no difference to today's data is a bet about tomorrow's data.** Brass and Goldberg say something similar about another defect: testing rarely finds it because it does not always happen, and if people assume that the data meets a condition nobody guarantees, the query passes in every test [@brass2004, p. 4].

# rodar
## The size of the error fits in a sum with two parts
The lesson's case goes from 220 to 3657, and somebody notices. The dangerous case is the small one. Its size can be predicted.

::: teorema How much is added in excess
Let $v_i$ be the value of each invoice in the physical table and $m_i$ the number of customer records it finds in the unfiltered join, and suppose every active invoice has exactly one active record. The unfiltered total exceeds the correct total by
$$ E = \sum_{i\ \text{deleted}} v_i\, m_i \;+\; \sum_{i\ \text{active}} v_i\,(m_i - 1) $$
:::
::: demonstracao
The join repeats invoice $i$ once for each record found, so the unfiltered total is $\sum_i v_i m_i$ over all invoices. The correct total is $\sum_{i\ \text{active}} v_i$, because each active invoice finds a single active record. Split the first sum into deleted and active and subtract. Every term is positive or zero when the values are positive: the two parts **never cancel out**. $\square$
:::

In the lesson's case, the three active invoices are worth 220 and find 3 records each, because the join uses the code alone. The second part is $220 \times 2 = 440$. The first is $999 \times 3 = 2997$. Together they make 3437, and $220 + 3437 = 3657$.

The last sentence of the proof matters. An error that sometimes adds and sometimes subtracts shows up as wobble, and somebody asks. This one only pushes upwards. A sales dashboard a few points above reality agrees with what everyone would like to see.

::: exemplo Two per cent, with its origin in view
An invented company has £10 million in active invoices this month. Deleted invoices add up to 1% of that, and customers with an old deleted record account for 1% of sales. With the full join key, the active invoices add $10.0 \times 0.01 = 0.1$ million. The deleted ones add 0.1 million, plus 1% of them doubled, which is 0.001. The dashboard shows 10.201 million, or 2.01% too much. That is the "2% error" the first pass predicted: neither cause, alone, would go beyond 1%.
:::

## Prove the query right with a row deleted on purpose
Checking the total against another system helps, when there is another system. There is a test that does not need the right answer. If the query is well filtered, **adding rubbish cannot change the result**. So add some.

::: teorema The deleted clone finds the missing filter
Let $Q$ be a count (`count(*)`) over inner joins, with equality conditions and row filters only, in which each table appears once. Suppose $Q$ mentions neither the internal record number nor the deletion mark of a table $T$. Choose an active row of $T$ that takes part in some row of the result, and copy it with the mark `*` and a new internal number. The count goes up.
:::
::: demonstracao
Take a result row formed by $t \in T$ and by rows from the other tables. The clone $t'$ has the same values as $t$ in every column except the mark and the internal number, which $Q$ does not mention. So $t'$ meets every condition that $t$ meets, with the same companions, and forms a new result row. The old ones are still there, because adding rows to an inner join never removes any. $\square$
:::

The theorem works against the usual expectation of a test. In general, a passing test proves little. Here, for this family of queries, **one clone per table** settles it: if the count did not change, the deletion filter is present for that table. The same reasoning serves for the branch, copying the row with another unit's code.

```python rodar
import sqlite3

INVOICES = [
    ("01", "000010", "000001", "01", 100, " "),
    ("01", "000011", "000001", "02", 50, " "),
    ("02", "000010", "000001", "01", 70, " "),
]
CUSTOMERS = [
    ("  ", "000001", "01", " "),
    ("  ", "000001", "02", " "),
]
JOINED = (
    "SELECT count(*) FROM SF2990 n JOIN SA1990 c"
    " ON c.A1_COD = n.F2_CLIENTE AND c.A1_LOJA = n.F2_LOJA"
)
QUERIES = {
    "naive": JOINED,
    "invoice filter only": JOINED + " WHERE n.D_E_L_E_T_ = ' '",
    "complete": JOINED + " WHERE n.D_E_L_E_T_ = ' ' AND c.D_E_L_E_T_ = ' ' AND c.A1_FILIAL = '  '",
}


def count(query, invoices, customers):
    b = sqlite3.connect(":memory:")
    b.execute(
        "CREATE TABLE SF2990 (F2_FILIAL, F2_DOC, F2_CLIENTE, F2_LOJA, F2_VALBRUT, D_E_L_E_T_)"
    )
    b.execute("CREATE TABLE SA1990 (A1_FILIAL, A1_COD, A1_LOJA, D_E_L_E_T_)")
    b.executemany("INSERT INTO SF2990 VALUES (?,?,?,?,?,?)", invoices)
    b.executemany("INSERT INTO SA1990 VALUES (?,?,?,?)", customers)
    return b.execute(query).fetchone()[0]


def deleted(row):
    return row[:-1] + ("*",)


print("query               base  +inv*   +cust*  verdict")
for name, q in QUERIES.items():
    base = count(q, INVOICES, CUSTOMERS)
    n = count(q, INVOICES + [deleted(INVOICES[0])], CUSTOMERS)
    c = count(q, INVOICES, CUSTOMERS + [deleted(CUSTOMERS[0])])
    ok = "passes" if base == n == c else "fails"
    print(f"{name:<19} {base:>4} {n:>6} {c:>8}  {ok}")
```

The second query is the most common in real life. Somebody had heard of the mark and put it on the main table. The invoice clone does not trouble it, and the customer clone gives it away.

```svg alt="An active row is copied with an asterisk; with the filter the count stays 3, without it the count becomes 5" legenda="Read from top to bottom. The rubbish is added on purpose. Only the query without the filter notices it."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><rect x="14" y="14" width="176" height="74" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="102" y="42" font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle">active row, copied</text><text x="102" y="70" font-size="15" fill="#34d399" text-anchor="middle">000001 | 01 | active</text><path d="M190 51H208" stroke="#94a3b8" stroke-width="2.5"/><path d="M218 51l-10-6v12z" fill="#94a3b8"/><rect x="220" y="14" width="166" height="74" rx="10" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 4"/><text x="303" y="42" font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle">same row, with *</text><text x="303" y="70" font-size="15" fill="#fb8b8b" text-anchor="middle">000001 | 01 | *</text><path d="M303 88V118H105V142M303 118V142" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M105 152l-6-10h12zM303 152l-6-10h12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M303 88V118H105V142"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M303 88V142"/></circle><rect x="14" y="154" width="182" height="90" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="105" y="188" font-size="16" fill="#e6edf3" text-anchor="middle">filter present</text><text x="105" y="222" font-size="20" font-weight="700" fill="#34d399" text-anchor="middle">3 stays 3</text><rect x="212" y="154" width="174" height="90" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="299" y="188" font-size="16" fill="#e6edf3" text-anchor="middle">filter missing</text><text x="299" y="222" font-size="20" font-weight="700" fill="#fb8b8b" text-anchor="middle">3 becomes 5</text></svg>
```

Three cautions. The test runs on a small **copy**, like the one in this program, and never on the ERP database. A `DISTINCT` or a `max` can swallow the clone and leave the test green with the filter missing, because those summaries ignore repetition. And the theorem speaks of tables that appear once: if the same table comes in twice, as customer and as carrier, the clone reveals that one of the two lacks a filter, without saying which.

Showing an error with only a few rows has also been studied. Zhengjie Miao, Sudeepa Roy and Jun Yang built a tool that, given a wrong query, looks for the smallest set of rows on which it and the correct query disagree, and they used it with an undergraduate class [@miao2019, p. 1-2]. The argument serves in your meeting: a colleague accepts four rows on a screen with more goodwill than a 0.8% difference in millions.

# linhas
## In an outer join, the place of the filter changes the question
In the first pass, the customer filters sat with the join, and the invoice filter sat in the `WHERE`. With an inner join it makes no difference: moving a condition from one place to the other returns the same rows. With a `LEFT JOIN`, which keeps the rows on the left even without a partner, the position decides the result.

Imagine two active invoices. The record of one of the customers was deleted after the sale.

```sql rodar
WITH invoices(doc, customer, amount) AS (
  VALUES ('000010', '000001', 100), ('000013', '000009', 40)
), customers(cod, name, deleted) AS (
  VALUES ('000001', 'Aurora Bakery', ' '),
         ('000009', 'Harbour Cafe', '*')
)
SELECT 'filter in WHERE' AS place, count(*) AS invoices,
       sum(amount) AS total
FROM invoices LEFT JOIN customers ON cod = customer
WHERE deleted = ' '
UNION ALL
SELECT 'filter in ON', count(*), sum(amount)
FROM invoices
LEFT JOIN customers ON cod = customer AND deleted = ' '
ORDER BY invoices;
```

With the filter in the `WHERE`, the deleted customer's invoice disappears, and the total drops from 140 to 100. The query wrote "bring me every invoice" and, straight afterwards, "only those with an active customer". The `LEFT JOIN` became an inner join without anybody deleting it. With the filter in the `ON`, the invoice stays, with the customer's name absent.

```svg alt="Invoice 10 has an active customer and invoice 13 a deleted one; the filter in WHERE returns 100 and the filter in ON returns 140" legenda="The dashed line links the invoice to the deleted record. In WHERE, the missing partner takes the invoice away. In ON, the invoice stays."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><g font-size="16" fill="#e6edf3" text-anchor="middle"><rect x="14" y="14" width="116" height="42" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="72" y="41">invoice 10</text><rect x="14" y="70" width="116" height="42" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="72" y="97">invoice 13</text><rect x="216" y="14" width="170" height="42" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="301" y="41">active customer</text><rect x="216" y="70" width="170" height="42" rx="8" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 4"/><text x="301" y="97">deleted customer</text></g><path d="M132 35H214" stroke="#34d399" stroke-width="3"/><path d="M132 91H214" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><g fill="#e6edf3"><rect x="14" y="130" width="372" height="48" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="28" y="160" font-size="16" font-weight="700">filter in WHERE</text><text x="372" y="160" font-size="16" fill="#fb8b8b" text-anchor="end">invoice 10 only: 100</text><rect x="14" y="190" width="372" height="48" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="28" y="220" font-size="16" font-weight="700">filter in ON</text><text x="372" y="220" font-size="16" fill="#34d399" text-anchor="end">both invoices: 140</text></g></svg>
```

The rule fits in a sentence. **The filter of the table that may be missing goes in the join condition; the filter of the table in charge goes in the `WHERE`.** The reverse also fails: putting the invoice's mark in the `ON` of a `LEFT JOIN` does not remove the deleted invoice, because the left side always comes back. That is why many people prefer to filter each table first, in a subquery or in a view. It then reads the same for both kinds of join, and the definition of the visible table is there on the page.

Notice what the right version did with the sale to a deleted customer: it counted it. The money came in. Deleting the record does not undo the invoice, and whether it appears as "customer removed" or stays out is for the department that uses the number to decide.

## The spaces in the field count, or do not, depending on the database
The lesson used two spaces for the branch. How many does yours have? TOTVS answers "it depends" in a curious place: the public schema of the order message records that a Protheus branch can have from 2 to 12 characters, according to the configuration [@ttalkorder]. In the dictionary example in the developer material, `A1_FILIAL` appears with 8 [@totvsdicionario].

If the field has eight spaces and the query compares with two, the result depends on the database underneath. The SQL Server manual says it follows the SQL-92 standard and pads the shorter string with spaces before comparing, so that `'abc'` and `'abc '` are equal in most comparisons, with `LIKE` as the exception [@mssqlespacos]. The PostgreSQL manual makes the difference depend on the **type** of the column: in `character(n)`, trailing spaces do not count; in `character varying` and `text`, they do [@pgcaracteres]. The program imitates the two behaviours with two comparison rules in SQLite.

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE strict (A1_FILIAL TEXT);
CREATE TABLE lenient (A1_FILIAL TEXT COLLATE RTRIM);
""")
for table in ("strict", "lenient"):
    db.execute(f"INSERT INTO {table} VALUES (?)", (" " * 8,))

print("spaces in filter    strict    lenient")
for n in (0, 2, 8):
    found = [
        db.execute(
            f"SELECT count(*) FROM {t} WHERE A1_FILIAL = ?",
            (" " * n,),
        ).fetchone()[0]
        for t in ("strict", "lenient")
    ]
    print(f"{n:>17} {found[0]:>8} {found[1]:>10}")
```

The strict column returns nothing to whoever got the number of spaces wrong. The lenient one forgives. A query that worked for years in one database can come back empty after being copied to another, with the same data and the same text. When you move tables to analytics, agree whether trailing spaces stay or go, in **every** table, before the first join. That is the subject of [aula:protheusextrair].

One difference is worth noting: with a blank branch, empty and spaces may be equal in one database and different in another. Whoever writes `= ''` today is testing the database, and not the rule.

The same doubt applies to the mark. A copying tool that trims spaces turns `' '` into `''`, and then `D_E_L_E_T_ = ' '` may find **no** active row. Switching to `<> '*'` looks safer and opens another door: if the copy stored an absence in place of the space, a comparison with an absence is not true, and the active rows vanish all the same. There is no magic form. Count the distinct values of the mark at the destination, once, and write the filter for what is there.

## The branch is a code with storeys
"Shared" and "exclusive" look like two options. The dictionary keeps three mode columns: `X2_MODO` for the branch, `X2_MODOUN` for the business unit and `X2_MODOEMP` for the company, each with `C` or `E` [@totvscolunas]. A group may want one product table for everyone, one customer table per company and stock per shop.

The program models the idea: a code in three parts, in which each shared part becomes blank. The size of the parts and the format are **choices made for this example**. Confirm with whoever administers the environment how your code is built.

```python rodar
SIZES = {"company": 2, "unit": 2, "branch": 4}


def stored_branch(code, modes):
    """The lesson's model: a level in mode C becomes blanks."""
    parts, start = [], 0
    for level, size in SIZES.items():
        piece = code[start : start + size]
        parts.append(piece if modes[level] == "E" else " " * size)
        start += size
    return "".join(parts)


CASES = {
    "fully shared": "CCC",
    "one per company": "ECC",
    "one per unit": "EEC",
    "one per branch": "EEE",
}
for name, letters in CASES.items():
    modes = dict(zip(SIZES, letters))
    a = stored_branch("01LN0001", modes)
    b = stored_branch("01LN0002", modes)
    print(f"{name:<19} [{a}]  same row for both? {a == b}")
```

```svg alt="Four ways to store the branch, with blank parts at the shared levels" legenda="Each row is a mode. A dashed box is blank space. Between all blank and all filled there are two halfway cases."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="196" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">company</text><text x="260" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">unit</text><text x="340" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">branch</text><text x="156" y="69" font-size="15" fill="#e6edf3" text-anchor="end">fully shared</text><rect x="166" y="42" width="60" height="40" rx="6" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><rect x="230" y="42" width="60" height="40" rx="6" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><rect x="294" y="42" width="92" height="40" rx="6" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><text x="156" y="121" font-size="15" fill="#e6edf3" text-anchor="end">per company</text><rect x="166" y="94" width="60" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="196" y="121" font-size="18" font-weight="700" fill="#6aaeff" text-anchor="middle">01</text><rect x="230" y="94" width="60" height="40" rx="6" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><rect x="294" y="94" width="92" height="40" rx="6" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><text x="156" y="173" font-size="15" fill="#e6edf3" text-anchor="end">per unit</text><rect x="166" y="146" width="60" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="196" y="173" font-size="18" font-weight="700" fill="#6aaeff" text-anchor="middle">01</text><rect x="230" y="146" width="60" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="260" y="173" font-size="18" font-weight="700" fill="#6aaeff" text-anchor="middle">LN</text><rect x="294" y="146" width="92" height="40" rx="6" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><text x="156" y="225" font-size="15" fill="#e6edf3" text-anchor="end">per branch</text><rect x="166" y="198" width="60" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="196" y="225" font-size="18" font-weight="700" fill="#6aaeff" text-anchor="middle">01</text><rect x="230" y="198" width="60" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="260" y="225" font-size="18" font-weight="700" fill="#6aaeff" text-anchor="middle">LN</text><rect x="294" y="198" width="92" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="340" y="225" font-size="18" font-weight="700" fill="#6aaeff" text-anchor="middle">0001</text></svg>
```

Two warnings follow. The first is that "blank" can be partial: `01LN` followed by four spaces is neither empty nor the branch. Whoever wrote "if it is blank, it applies to all" is wrong in that case. The second is that joining on the invoice's branch only works when both tables have the same mode. The dictionary itself records relationships between tables in `SX9`, with a column for the branch link, and TOTVS describes a setting in which both sides must have the same mode [@totvscolunas]. Whoever builds the report can read that information instead of guessing it.

## The order of the WHERE does not speed things up; the missing column slows them down
TOTVS's development material advises writing the `WHERE` conditions in the same order as the index columns, to help the optimiser [@totvsquery]. The advice makes the query more readable. As a performance rule it needs care. SQL describes the result, and the database chooses the path. The PostgreSQL manual says that the order in which the parts of an expression are evaluated is not defined [@pgexpressoes], and Brass and Goldberg point out that the optimiser ought to be free to choose it [@brass2004, p. 5].

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE SF2990 (F2_FILIAL TEXT, F2_DOC TEXT, F2_SERIE TEXT,
                     F2_VALBRUT INTEGER, D_E_L_E_T_ TEXT);
CREATE INDEX SF29901 ON SF2990 (F2_FILIAL, F2_DOC, F2_SERIE);
""")


def uses_index(predicate):
    sql = "EXPLAIN QUERY PLAN SELECT F2_VALBRUT FROM SF2990 WHERE "
    plan = db.execute(sql + predicate).fetchone()[-1]
    return "SF29901" in plan


ACTIVE = "D_E_L_E_T_ = ' '"
for name, predicate in {
    "in order": f"F2_FILIAL='01' AND F2_DOC='1' AND {ACTIVE}",
    "swapped": f"{ACTIVE} AND F2_DOC='1' AND F2_FILIAL='01'",
    "without branch": f"F2_DOC='1' AND {ACTIVE}",
}.items():
    print(f"{name:<14} uses the index? {uses_index(predicate)}")
```

The first two use the index. The third lost the index's **first column** and does not use it. In the indexes TOTVS lists as most common, the branch comes first [@totvsquery]. So forgetting the branch costs twice: it mixes the units and leaves the database searching without the index. The lesson [aula:indice] explains why the first column weighs so much.

::: limite What this test covers
The program shows SQLite's plan on an empty table. It refutes "the order of the text always matters", and does not measure time in SQL Server, Oracle or PostgreSQL. For your own database, read the plan there.
:::

## Deleting leaves the key taken, unless somebody says otherwise
If the deleted row is still in the table, what happens when the bakery is registered again under the same code? An ordinary unique key would refuse, because the old row is still there. A key that ignores deleted rows accepts. PostgreSQL calls this a partial unique index and defines it as uniqueness among the rows that meet a condition, without constraining the others [@pgparcial].

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE SA1990 (A1_FILIAL, A1_COD, A1_LOJA, A1_NOME,
                     D_E_L_E_T_, R_E_C_N_O_ INTEGER PRIMARY KEY);
CREATE UNIQUE INDEX ukey ON SA1990 (A1_FILIAL, A1_COD, A1_LOJA)
  WHERE D_E_L_E_T_ = ' ';
""")


def attempt(label, sql):
    try:
        db.execute(sql)
        print(f"{label:<28} accepted")
    except sqlite3.IntegrityError:
        print(f"{label:<28} refused: repeated key")


NEW = "INSERT INTO SA1990 VALUES ('  ', '000001', '01', "
attempt("old record", NEW + "'Bakery', ' ', 1)")
attempt("second active record", NEW + "'Bakery', ' ', 2)")
attempt(
    "delete the old one",
    "UPDATE SA1990 SET D_E_L_E_T_ = '*' WHERE R_E_C_N_O_ = 1",
)
attempt("new record", NEW + "'Aurora Bakery', ' ', 3)")
attempt(
    "bring the old one back",
    "UPDATE SA1990 SET D_E_L_E_T_ = ' ' WHERE R_E_C_N_O_ = 1",
)
```

The last line is the surprising one. Deletion seemed reversible: remove the asterisk and you are done. It stopped being so when the code was reused. Logical deletion promises an undo that holds **until somebody takes the seat**.

This also explains why one bakery has two records with the same key in the lesson's table. It is not dirt. It is the normal working of a system that marks instead of erasing, and in this copy it is the internal number, `R_E_C_N_O_`, that tells the two rows apart. How Protheus guarantees uniqueness inside each database is something we did not find described in the open pages we read. Ask whoever administers the environment before assuming.

# quebre
## Two of the supplier's examples that, together, return nothing
The colleague's mistake in the challenge also appears in material written by people who know the product. TOTVS's page on queries shows, as a model of the mandatory filter, customers with `A1_FILIAL = '01'` [@totvsquery]. The page on the dictionary, in the same repository, shows as a model answer a customer table **shared** at all three levels [@totvsdicionario]. Each example is right in its imagined environment. Whoever copies the filter from the first into the environment of the second gets zero rows.

The repository warns that the material was written for artificial intelligence agents, that it does not guarantee the final quality of the code and that human review is needed [@totvsrepo]. Take the warning seriously in both directions. It applies to the code an assistant writes from it, and it applies to the example you copy. The question that settles it is always the same: **what is the mode of this table, in this environment, today?**

There is a cheap way to tell "there were no sales" from "I filtered wrongly": next to the result, count the table's active rows without the branch filter. Zero in the first number and thousands in the second say that the branch did not match.

## Three places to keep the rule, and what each fails to protect
| Where the rule lives | What it guarantees | Where it leaks |
|---|---|---|
| In each query | Nothing, only the intention | One lapse, with no warning |
| In one view per table | Whoever uses the view sees the right table | Whoever can still reach the physical table |
| In a row policy, in the database | The filter enters every query of those subject to it | Owners, administrators and a wrong policy |

The third row is the direct descendant of the 1974 idea. In PostgreSQL, when row security is on and no policy has been written, the default is to deny: no row appears [@pgpolitica]. That is a good property, because the lapse becomes an absence, and somebody complains about an absence. The manual also warns that superusers and roles with the bypass attribute pass over the policies, and that the table's owner normally does too [@pgpolitica]. If the dashboard connects with the owner's account, the policy exists and does nothing.

There is one use in which the automatic filter does harm. The manual gives the example of a backup: it would be disastrous if it silently left rows out, and so there is a setting that makes the query fail instead of filtering [@pgpolitica]. Take the idea to reconciliation and audit. Whoever checks needs to be able to ask for the whole table, and to know that they asked.

And one warning that is not technical. Creating views or policies **inside** the ERP's database may change what the supplier supports. Many teams do it in a copy. Check the contract and whoever administers the environment before creating any object there.

## Marking is not deleting, and keeping everything is not allowed either
The first pass took the interview question to the person responsible for privacy. It is worth seeing what the texts say.

Brazil's General Data Protection Law (LGPD) defines **elimination** as the exclusion of data, or a set of data, stored in a database, whatever the procedure used [@lgpd2018, art. 5, XIV]. The same text orders data to be eliminated once processing ends and authorises keeping it in some cases, such as compliance with a legal obligation [@lgpd2018, art. 16]. Brazil's National Tax Code requires mandatory books and the evidence behind their entries to be kept until the related tax credits lapse [@ctn1966, art. 195, sole paragraph].

This reading is the lesson's, and not a legal opinion: an asterisk in a column does not exclude the data, which stays legible to anyone who queries the physical table and in every copy made earlier. At the same time, erasing a tax invoice for good because the customer asked may break another law. The answer is almost never per table. It is per **field and per period**: the contact telephone may go, the invoice document stays until the date set by the tax department. Whoever answers for this in the company writes the list, and the lesson [aula:lgpd] shows how.

The order of magnitude of the cost is also known. Supreeth Shastri and colleagues adapted three databases to the demands of European law and measured a slowdown of 2 to 5 times in common workloads, attributed mainly to logging and monitoring [@shastri2020, p. 1]. It was neither Protheus nor Brazilian law. It serves to make you doubt anyone who promises compliance "with no impact".

## A "C" or an "E" that divided three people
Aurora, the fictional chain, has bought two bakeries in other towns. The project needs an answer to one line on the consultancy's form: *customer table, branch mode*. You are the data reference between departments, and the question arrived as a technical query: "C or E?".

Before answering, do the sum nobody has done. The numbers are invented. The credit limit is £10,000 per customer, and one restaurant buys at three branches.

```python rodar
LIMIT = 10_000
orders = [
    ("01", 7_000),
    ("02", 6_000),
    ("03", 8_000),
    ("01", 4_000),
]


def release(orders, balance_key):
    balance, accepted = {}, []
    for branch, amount in orders:
        key = balance_key(branch)
        if balance.get(key, 0) + amount <= LIMIT:
            balance[key] = balance.get(key, 0) + amount
            accepted.append((branch, amount))
    return accepted, sum(balance.values())


for name, key in {
    "exclusive": lambda branch: branch,
    "shared": lambda branch: "group",
}.items():
    accepted, exposed = release(orders, key)
    print(f"{name}: sells {len(accepted)} orders, owes {exposed}")
    print("   ", accepted)
```

With the exclusive table, each branch sees its own customer and its own limit. The restaurant ends up owing £21,000 to a group whose limit, on paper, is £10,000. With the shared one, the first sale takes up the limit and the other three are refused: the group is protected and gives up £14,000 of sales to a customer who might have paid for everything.

The letter decides, then, **who carries the risk and who loses the sale**. And each person already knew this, in their own way.

Noêmia runs branch 02. She knows the customers by name, and her team's commission depends on whose customer it is. She has seen a single customer table at another company: head office changed a customer's delivery address, and the lorry went to the wrong place for a week. When she asks for exclusive, she is defending a service that works.

Caio looks after credit. Last year a customer went under owing money at two branches, and he was the one who explained the loss to the board. When he asks for shared, he is asking not to find out too late again.

Rute coordinates the consultancy. Merging three customer tables means matching thousands of repeated customers, and that is in neither the agreed deadline nor the agreed price. Exclusive goes live on the date. She said it was "the standard in this kind of project". It is true that it is common. It is also true that it solves her problem.

Nobody is lying. The sentence missing from the meeting belongs to someone with no side in the sum: this is not a setting, it is the group's credit and account policy, and it is being decided by whoever fills in the form.

### The sum that takes the quarrel out of taste
Let $m$ be the margin on the sale and $p$ the chance that the customer does not pay. Releasing an extra sale of value $V$ yields $mV$ if they pay and costs $(1-m)V$, what was spent on producing it, if they do not. The expected gain is
$$ (1-p)\,mV - p\,(1-m)V = V\,(m - p) $$
It is worth releasing when the chance of default is lower than the margin. With a 25% margin, the refused £14,000 is worth it for a customer with a 5% chance of not paying, and not for one with 30%. The sum assumes a total loss and ignores the effect of several debts added together, so it serves to open the conversation, and not to approve credit. What it shows is that Noêmia and Caio may both be right **about different customers**, and that a single letter treats them all alike.

### What to recommend, and what is lost
The most defensible recommendation is the shared table, with three written conditions: what belongs to the branch (delivery address, contact person, who serves them) is recorded per branch, in its own place; the limit belongs to the group, with a reserve that each manager can release on the spot; and each branch's accounts are defined by a commission rule, and not by who typed the record.

It has a price, which needs to be on the same page. The two bakeries go live later, by the time it takes to match the records. Noêmia loses the freedom to correct a customer without telling anyone. And a permanent job is left over, that of someone who answers for the single table, the subject of [aula:mestreerp].

Starting with exclusive and a date for merging is also a reasonable answer, if the group accepts the credit exposure until then in writing. What does not work is the date with no owner. Once each branch has two years of history under its own codes, matching the records costs more, and the temporary arrangement becomes the design.

### What the research says, on both sides
In 1983 Lynne Markus discussed why people resist a system. Some theories blame the person, others blame a badly made system. She argued, with a case, for a third: resistance is born of the **encounter** between the system's design and the organisation's distribution of power, and that explanation guides implementers better [@markus1983]. Replacing Noêmia with another manager would solve nothing, because the other one would have the same commission.

Dale Goodhue, Michael Wybo and Laurie Kirsch questioned the belief that integrating data always pays. Their model puts the organisation's coordination on one side and, on the other, the loss of local autonomy and flexibility, and concludes that integration pays only in certain situations, and probably not for all data [@goodhue1992]. It is an argument for the middle way above.

Thomas Gattiker and Dale Goodhue tested a version of that idea with a survey of 111 plants. Their theory predicts that an ERP fits better when the units depend on one another and resemble one another, and the data supported the main claims [@gattiker2005]. Olga Volkoff, Diane Strong and Michael Elmes followed an implementation for three years and found integration problems linked to the differences between units [@volkoff2005].

I read these four works in abstract only, and none of them studied sharing modes in Protheus. The bridge is the lesson's: three bakeries that share customers depend a great deal on one another for **credit** and little for **delivery**. The research suggests integrating the first and leaving the second close to those who deliver.

::: exercicio The answer to the technical query
Rute writes: "All I need is the C or the E by 5 pm, so the load is not held up." Reply in up to ten lines. You have no authority to decide the credit policy.
:::
::: solucao
One possible answer: "Rute, the letter defines whether the credit limit is per branch or for the group. In the example I ran, the same customer reaches £21,000 with a limit of £10,000. That is a decision for Caio and Noêmia, with the board, and neither mine nor yours. Today I am taking them one page with the two options and what each costs. So that you are not held up: the load of the tables that do not depend on this can go ahead, and the list is attached. If the date forces us to start with exclusive, I need the board to accept the exposure in writing and to say who merges the tables and when. I will be back at 5 pm with the decision or with the name of whoever still has to decide."

**Marking, from 0 to 5.** One point per item: turns the letter into a business consequence with a number; says whose decision it is; offers a way for her deadline not to stop; neither assumes bad faith nor treats the consultancy as an opponent; ends with a time and a person responsible. Take a point from anyone who answers only "C, to be safe": it is right on technique and it took a decision that was not theirs.
:::

**One step up.** Whoever is in charge may read the scene and ask Noêmia and Caio for more collaboration. Look first at what the board itself set up: commission per branch, losses charged to credit, and a consultancy contract paid by go-live date. All three did what the incentive asked. As long as commission depends on who owns the record, every conversation about records will be about commission, and the customer table will keep taking the blame.

# agora
## Exercises, from the counter to the qualifying exam
::: exercicio Which table was queried?
A dashboard shows 1,240 customers. The ERP screen shows 1,180. The table is shared. Give three possible explanations and a count that separates each one.
:::
::: solucao
**Deleted records on the dashboard.** Count the rows by value of `D_E_L_E_T_`. If 60 are marked, the dashboard forgot the mark. **Blocked customers.** The screen may hide those who are blocked, and the dashboard may not. Count by that field among the active ones. **Different grain.** The key is code plus shop. If the screen counts codes and the dashboard counts rows, compare `count(*)` with `count(DISTINCT code)`. Notice that all three could give 60, so count before you correct. Fixing the first hypothesis because the number "matches" is a common way of being right for the wrong reason.
:::

::: exercicio Find the defect
The query below wants every active invoice of branch 01, with the customer's name when there is one. The customer table is shared. Say what it returns wrongly and mend it.

`SELECT n.F2_DOC, c.A1_NOME FROM SF2990 n LEFT JOIN SA1990 c ON c.A1_COD = n.F2_CLIENTE AND c.A1_LOJA = n.F2_LOJA AND c.D_E_L_E_T_ = ' ' AND n.D_E_L_E_T_ = ' ' WHERE n.F2_FILIAL = '01' AND c.A1_FILIAL = '  '`
:::
::: solucao
Two defects in opposite directions. The invoice's mark is in the `ON` of an outer join: the deleted invoice comes back all the same, only without a customer. And the customer's branch is in the `WHERE`: every row without a customer is removed, because a comparison with an absent value is not true, as [aula:null] explains. The second defect hides the first. The deleted invoice loses its partner in the `ON` and is then removed by the `WHERE`. The visible effect is another: active invoices whose customer was deleted vanish. The repair: the invoice's mark goes to the `WHERE`, and the customer's branch goes to the `ON`. Whoever mends only the second makes the deleted invoice appear for the first time and will swear that the repair broke the report.
:::

::: exercicio A clone for the branch
Adapt the clone idea to test the **branch** filter on the invoice table in a report for branch 01. Which row do you insert? Does the test accuse the query that uses the list `('01', '02')`?
:::
::: solucao
Copy an active invoice of branch 01 with `F2_FILIAL = '02'` and any document number. In a report for 01 only, the count cannot change. In a report that lists both, the count **should** change, and the test, written that way, does not apply. Use an invented branch instead, such as `'99'`: it cannot enter either of them. This second clone is better, because it also proves that a new branch does not enter the report without somebody deciding, as the first pass asked.
:::

::: exercicio How much the dashboard exaggerates
In an invented company, deleted invoices add up to 0.4% of the value of the active ones, and 3% of sales are to customers with **two** old deleted records. The join uses the full key and filters nothing. How large is the exaggeration, as a percentage? Which filter should be mended first?
:::
::: solucao
Each sale to these customers finds 3 records and enters 2 extra times. The active invoices add $0.03 \times 2 = 6\%$. The deleted ones add $0.4\% \times (1 + 0.06) = 0.424\%$, assuming the same proportion among them. The total is 6.424%. The customer filter is worth about fifteen times the invoice filter, although most people remember the invoice first.
:::

::: exercicio Qualifying level: does the clone test have a limit?
The clone theorem assumes a count, inner joins, equality and one occurrence per table. (a) Give an unfiltered query in which the deleted clone does **not** change the result. (b) Prove that, for `sum(value)`, the clone still accuses if the value of the copied row is not zero. (c) What happens with `NOT EXISTS`?
:::
::: solucao
(a) `SELECT max(F2_VALBRUT)`, or `SELECT DISTINCT F2_FILIAL`: the copy repeats a value that was already there, and the missing mark does not show.

(b) By the proof of the theorem, the clone creates at least one new result row and removes none. If the summed column comes from the copied row, each new row adds the same value $v \ne 0$, and the sum changes by $kv$, with $k \ge 1$. If it comes from another table, each new row repeats the companion's value. With values of opposite signs among the companions, the parts could cancel. The claim holds, then, when the repeated values have the same sign, or when $k = 1$. Whoever answered "always" lost the hypothesis.

(c) `NOT EXISTS` **removes** rows when data is added. In "customers with no invoice", a deleted and unfiltered invoice makes the customer vanish from the list. A clone of an invoice belonging to someone who already has one changes nothing. The right test inserts a deleted invoice for a customer **without** any and demands that the customer stay on the list.

**Marking, from 0 to 10.** Three points for (a), with the reason; four for (b), two of them for finding the sign hypothesis; three for (c), one for noticing that the row to insert changes.
:::

## A research outline that fits in three weeks
**Question.** In a set of real queries on tables with logical deletion, which filter is missing more often: the main table's or the joined tables'? **Hypothesis.** The joined ones, because people think of the mark once per query. **Data.** Queries from your team's dashboards, with permission, without copying customer data. **Method.** A program lists, for each table in the query, whether there is a condition on the mark; another person checks a sample of 30 by hand. **Test.** Compare the two proportions within the same query, and not across different queries. **Threats.** Queries generated by a tool repeat the same text and count the same error several times; views that are already filtered look unfiltered. **What would sink the hypothesis.** Similar proportions after the repeated queries are removed.

# lembrar
## What is firm, what was measured and what is the lesson's reading
**Proved here.** Without the filters, the total errs only upwards when the values are positive. One deleted clone per table finds the missing filter, for counts over inner joins with each table once. Releasing extra credit pays, in a single-sale model, when the chance of default is lower than the margin.

**Documented by the maker of the product, read on 30 December 2026.** The deletion filter on every table in the join, the three mode columns in the dictionary, the branch with a length of 2 to 12 characters. These are TOTVS's public pages on GitHub. The official documentation, TDN, refuses automated reading, and was not opened for this lesson: confirm there whatever applies to your version.

**Measured by others, in another context.** A missing condition is a common error among students of SQL. Adapting databases to European law cost 2 to 5 times in performance in three systems.

**The lesson's reading.** The sharing mode is a decision about commercial policy. The sources on power and integration support the general idea, and none of them measured this case.

## Open questions
::: aberto Who ought to give the warning?
In 2004 Brass and Goldberg expected databases to start issuing warnings about suspicious queries [@brass2004, p. 1]. A join in which the table has a `D_E_L_E_T_` column and the query does not mention it is a case that a machine recognises quickly and a person tends to miss. **How to investigate:** switch such a checker on for a month in one team and count how many warnings became repairs. **Threat:** auditors have good reasons to query deleted rows, and a warning that always rings stops being read.
:::

::: aberto How long should a marked row live?
The mark postpones a decision. Too early, and the trail that an inspection may ask for is lost. Too late, and personal data outlives its purpose. For another family of databases, the work cited in the first pass shows that postponing has a cost in space and in privacy. In this search we did not find a study that measures it in ERPs. **What would change the conclusion:** a survey showing that marked rows are almost never consulted after a certain period.
:::

## For Monday
1. Choose the dashboard most people use. For each table in it, look for the mark and the branch. Write down the ones that are missing.
2. Ask the dictionary for the mode of each of those tables and write it alongside, with the date.
3. Build a ten-row copy and run the deleted clone, one per table.
4. Look for `LEFT JOIN` followed by a filter on the right-hand table in the `WHERE`.
5. Find out who decided whether the customer table is shared. If nobody knows, you have found a decision with no owner, and it is worth more than the four items above.

The next steps are in [aula:protheusdic], to find the mode and the block field, and in [aula:protheusextrair], to carry the mark along when the data leaves the ERP.
