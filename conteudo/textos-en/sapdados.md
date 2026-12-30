# ideia
## Three different changes were given the same name
The first pass put two novelties into one sentence: the status moved into the order, and accounting began to share its row with costing. SAP's training material calls the first one **denormalisation** [@sapmodelo]. The name stuck, and it gets in the way. There are three distinct operations here, and each one swaps one risk for another.

| What changed | Example | What it is, precisely | What you gain | What you lose |
|---|---|---|---|---|
| two tables with the same key become one | `vbuk` goes into `vbak` | a vertical partition is undone | the case "order with no status" ends | changing the status now touches the order's row |
| tables of totals are no longer written | totals by account and by cost centre | derived data is now worked out at read time | the total cannot drift from the rows | every read pays for the sum |
| two parallel journals become one | accounting and costing in `acdoca` | two records of the same fact are merged | there is no second number for the same fact | one area loses the table that was its own |

The last column is the one presentations tend to skip. Its third row is about people, and it comes back later with a tile maker, a £120,000 repair and a person who was right.

## Joining on an equal key denormalises nothing
To check the word, you need the definition.

::: definicao Functional dependency and BCNF
In a table with columns $U$, the **functional dependency** $X \to Y$ holds when two rows that are equal in $X$ are always equal in $Y$. The table is in **Boyce and Codd normal form** (BCNF) when, in every non-trivial dependency $X \to Y$, the side $X$ already determines the whole row. The book by Abiteboul, Hull and Vianu sums up the intention in one short idea: do not write the same fact down twice [@abiteboul1995, p. 251].
:::

In the old `vbak`, client and number determine the amount. In `vbuk`, client and number determine the status. Put the two together: client and number determine the amount and the status. The left side is still the key. If the table was in BCNF, it still is. **No fact began to be written twice.** What existed before was a table cut in half, vertically, and the cut was undone.

The distinction has a practical consequence. Whoever hears "they denormalised it" expects the typical defect of denormalisation: the copy that goes stale. They look for the wrong defect. In this change the risk of a stale copy **went down**, because an order can no longer exist while its status does not.

There is, though, a hidden redundancy, and it does not show up in any dependency inside one table. If the header status sums up the status of the items, it is **derived** data: somebody could work it out again by reading the items. Martin Kleppmann splits systems into two roles: the system of record, which holds each fact once, and the derived one, which can be rebuilt from the first; denormalised values, indexes and materialised views are in the second group [@kleppmann2017, p. 386]. The overall status of the order was derived before and is derived still. It changed address.

::: teorema When the two queries in this lesson are the same
Let $K$ be the table of orders, with key $k$, and $S$ the table of statuses, with the column $k$ and the column $g$. The join $K \bowtie S$ returns exactly one row per order **if and only if** each key in $K$ appears in $S$ exactly once.
:::
::: demonstracao
An order with key $k$ produces, in the join, one row for each row of $S$ with the same key. Let $n_k$ be that number. The join has one row per order when $n_k = 1$ for every $k$ in $K$, and only then. If $n_k = 0$, the order disappears. If $n_k \ge 2$, it is repeated, and its amount is added $n_k$ times. Statuses whose key is not in $K$ produce no row and do not change the result.
:::

That is why "the business answer has not changed", from the first pass, carries a condition. It holds for data in which every status has an order and every order has one status. In twenty-year-old data, that condition is a hypothesis to be tested.

```sql rodar
CREATE TABLE sales_order (mandt VARCHAR, vbeln VARCHAR,
                     netwr INTEGER);
INSERT INTO sales_order VALUES
  ('300', '5001', 1200), ('300', '5002', 900),
  ('300', '5003', 400), ('300', '5004', 700);
CREATE TABLE order_status (mandt VARCHAR, vbeln VARCHAR,
                       gbstk VARCHAR);
INSERT INTO order_status VALUES
  ('300', '5001', 'C'), ('300', '5002', 'B'),
  ('300', '5003', 'A'), ('300', '5003', 'B');

SELECT 'INNER JOIN' AS query, count(*) AS rows,
       sum(netwr) AS amount
FROM sales_order JOIN order_status USING (mandt, vbeln)
WHERE gbstk <> 'C'
UNION ALL
SELECT 'LEFT JOIN', count(*), sum(netwr)
FROM sales_order
LEFT JOIN order_status USING (mandt, vbeln)
WHERE gbstk IS DISTINCT FROM 'C'
ORDER BY query;

SELECT vbeln, count(gbstk) AS statuses
FROM sales_order
LEFT JOIN order_status USING (mandt, vbeln)
GROUP BY vbeln HAVING count(gbstk) <> 1
ORDER BY vbeln;
```

The `INNER JOIN` shows 3 rows and loses order 5004, which has no status. Order 5003 appears twice. The `LEFT JOIN` brings 5004 back and still counts 5003 double. The last query is the one to run **before** migrating: it lists the keys for which $n_k$ is not 1. In the new model, a column inside the row cannot hold zero statuses or two of them, unless it accepts nulls. Migration did not mend the defect. Somebody had to decide what to put in that column, and that decision deserves to be recorded.

## Keeping the fact and working out the rest is older than SAP
In 1969, George Sorter was on a committee that was writing a basic theory of accounting. He told how the group reached the same recommendations by two paths. One side assumed that it knew what the users of the numbers needed, and wanted to hand over the finished value. The other, the **events** side, said that the role of accounting was to report the relevant economic facts, useful for decisions that nobody knows in advance [@sorter1969].

Thirteen years later, William McCarthy proposed a data model for accounting in a shared environment, where accountants and other areas need the same information. Its pieces are resources, events and agents, linked to one another [@mccarthy1982]. Dunn and McCarthy came back to the subject to clear up a confusion: events accounting, database accounting and the resources, events and agents model are very different things, although many people treat them as one [@dunn1997].

In 2009 and 2014, Hasso Plattner, one of the founders of SAP, defended the engineering version: an in-memory database, organised by column, adds up fast enough that totals need not be written along with each posting [@plattner2009; @plattner2014, p. 1722].

Seen along that line, `acdoca` answers a question from 1969 with a machine from 2014. The answer is partial. The posting row is already born with a ledger account: somebody interpreted the fact before writing it down. In McCarthy's design, the account would be a reading of the event, and not a part of it. This comparison is the lesson's own. It serves a concrete design question: **what can still be rebuilt from this row, and what had already been decided when it was written?**

## What belongs to the neighbouring lessons
The names of the units (client, company, plant) belong to [aula:saporg]. The product and its editions belong to [aula:sapmapa]. How a join adds up, and what the optimiser does, is in [aula:join]. The difference between row and column on disk is in [aula:colunar], and the one between transactional and analytical load is in [aula:oltp]. Taking the data out of the system is [aula:sapextrair]. What stays here is the shape of the tables, the proof that two queries say the same thing, and the people who win or lose by it.

# imagine
## The laundry gets the paper right and hides the counter
The bag with its status written on its own label gets the main thing right: the walk is gone, and so is the chance that the board is missing a line. Three things were left out of the picture.

**The board let two people work at the same time.** While one weighed the bag, another marked "ready" on the wall. With everything on one label, both want the same bag. In a database this has a name: contention for the row. The trade usually pays off, because reading the status is far more common than changing it, and "usually" is a word to be measured on your own load.

**Two laundries share the shelf.** Bag 17 from the training branch and the real bag 17 stand side by side. The number on the label does not say which is which. That is the client, and the new label solves nothing about it.

**There was a second board, in the office.** On it, the manager noted what each machine had cost that month, in her own way. When the owner orders everyone to use only the labels on the bags, the manager loses a board that nobody else understood and on which the work rota depended. The story of `acdoca` is more about the second board than the first.

# preveja
## Three predictions that almost everyone gets wrong
**"The new query is shorter, so the new system is simpler."** The query shrank because the work moved. Whoever wrote to two tables now writes to one. Whoever added up once per posting now adds up once per read. The length of the SQL measures what a person types, and not what the company pays.

**"If the old query breaks, I will know."** It depends on the table. SAP replaced several tables of totals, indexes and line items with **views of the same name**, precisely so that old reads would go on working [@sapconversao, p. 32]. A read of the old `coep` is redirected to a view, which fetches the data from the new tables [@sapvisoes, p. 5]. The old report runs, returns a number, and nobody learns that it now reads something else. Writing is different: those views are read-only, and any program of your own that wrote to them has to be replaced [@sapconversao, p. 41].

**"Without two tables, there is no more checking."** The check between those two is gone. SAP's own conversion guidance asks for a consistency check and a reconciliation between the areas before migrating, and warns that afterwards you still have to reconcile the data and test by hand [@sapconversao, p. 33].

## Before you read the result, count
One habit is worth more than memorising tables. Faced with any query on ERP data, write down four numbers before you run it:
1. how many clients there are in the data you are reading;
2. how many accounting ledgers there are in the journal;
3. how many currencies appear among the companies in the filter;
4. how many rows the whole key ought to return.

If the result comes out 2, 3 or 10 times larger than expected, the culprit is usually one of the first three. A whole multiple is the signature of a forgotten filter. An odd difference, of 50 in 500, has another cause.

# rodar
## One posting used to cost fifteen steps
Plattner describes what happened when somebody posted a supplier's invoice with three lines in the old design. The system made ten inserts and five updates: the header and the three lines in accounting, the same lines repeated in the lists of open items and of taxes, the header and the line in costing, and five totals added up in place. In the design without totals, four inserts are left: one header and three lines [@plattner2014, p. 1725].

```svg alt="On the left, fifteen squares: ten blue ones with a plus sign and five yellow ones with a return arrow. On the right, four blue squares" legenda="Each square is one step in posting the same invoice. The blue ones create a row. The yellow ones change a total that other people want to change too. Those are the ones that form a queue."
<svg viewBox="0 0 400 218" font-family="system-ui"><rect width="400" height="218" fill="#0f1419"/><text x="100" y="26" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">with totals</text><text x="306" y="26" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">without totals</text><path d="M206 12V214" stroke="#475569" stroke-width="2" stroke-dasharray="6 5"/><rect x="18" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M32 51v14M25 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="52" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M66 51v14M59 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="86" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M100 51v14M93 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="120" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M134 51v14M127 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="154" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M168 51v14M161 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="18" y="80" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M32 87v14M25 94h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="52" y="80" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M66 87v14M59 94h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="86" y="80" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M100 87v14M93 94h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="120" y="80" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M134 87v14M127 94h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="154" y="80" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M168 87v14M161 94h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="18" y="116" width="28" height="28" rx="5" fill="#3a3214" stroke="#facc15" stroke-width="2.5"/><path d="M26 133q6-12 12-3l-1 5" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="52" y="116" width="28" height="28" rx="5" fill="#3a3214" stroke="#facc15" stroke-width="2.5"/><path d="M60 133q6-12 12-3l-1 5" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="86" y="116" width="28" height="28" rx="5" fill="#3a3214" stroke="#facc15" stroke-width="2.5"/><path d="M94 133q6-12 12-3l-1 5" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="120" y="116" width="28" height="28" rx="5" fill="#3a3214" stroke="#facc15" stroke-width="2.5"/><path d="M128 133q6-12 12-3l-1 5" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="154" y="116" width="28" height="28" rx="5" fill="#3a3214" stroke="#facc15" stroke-width="2.5"/><path d="M162 133q6-12 12-3l-1 5" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="238" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M252 51v14M245 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="272" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M286 51v14M279 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="306" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M320 51v14M313 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="340" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M354 51v14M347 58h14" stroke="#6aaeff" stroke-width="2.5"/><text x="100" y="176" font-size="15" text-anchor="middle" fill="#6aaeff">10 inserts</text><text x="100" y="200" font-size="15" text-anchor="middle" fill="#facc15">5 updates</text><text x="306" y="102" font-size="15" text-anchor="middle" fill="#6aaeff">4 inserts</text><text x="306" y="126" font-size="15" text-anchor="middle" fill="#a9b7c6">0 updates</text><circle class="pulso" r="4" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M18 158H188"/></circle><circle class="pulso" r="4" fill="#e6edf3"><animateMotion dur="1.2s" repeatCount="indefinite" path="M238 80H368"/></circle></svg>
```

He measured the switch in a productive setting: the simplified posting, on an in-memory column database, was **2.5 times faster** than the classic one, on a row database on disk [@plattner2014, p. 1725]. Over a week of real use, updates fell to 0.5% of the load. Reads rose from 86% to 98% of execution time, because the total is now added up when it is read [@plattner2014, p. 1726].

Read that 2.5 slowly. The number of steps fell from 15 to 4, or 3.75 times. The time fell by less. The paper explains part of it: inserting a whole row into a column database is slower than into a row database [@plattner2014, p. 1724]. On the writing side, the gain came **in spite of** the column. The column is there to pay for the other half of the trade, which is adding up on read.

## The missing experiment has four corners
The measurement compares the corner "row, disk, with totals" with the corner "column, memory, without totals". Three things changed at once: how the data is organised, where it lives and how the tables are designed. The result does not say how much is due to each.

```svg alt="Two by two grid: row with totals and column without totals were measured; column with totals and row without totals are dashed, with no measurement" legenda="The columns change the database. The rows change the table design. The arrow shows the published comparison, along the diagonal: it changes both things at once."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="166" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">row, on disk</text><text x="312" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">column, memory</text><text x="84" y="86" font-size="15" text-anchor="end" fill="#a9b7c6">with totals</text><text x="84" y="176" font-size="15" text-anchor="end" fill="#a9b7c6">without</text><rect x="96" y="36" width="140" height="82" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="166" y="82" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">measured</text><rect x="242" y="36" width="140" height="82" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="7 5"/><text x="312" y="82" font-size="15" text-anchor="middle" fill="#a9b7c6">missing</text><rect x="96" y="126" width="140" height="82" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="7 5"/><text x="166" y="172" font-size="15" text-anchor="middle" fill="#a9b7c6">missing</text><rect x="242" y="126" width="140" height="82" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="312" y="172" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">measured</text><path d="M222 104L254 138" stroke="#facc15" stroke-width="4"/><path d="M258 143l-13-3 7-8z" fill="#facc15"/></svg>
```

A four-corner design would separate the effects. What is missing is the in-memory column database **with** the totals, and the row database **without** them. The second corner is not absurd. And in 2004 Graefe and Zwilling proposed techniques for keeping summary views inside the transaction while removing the contention between readers and writers, and among writers, in several cases [@graefe2004]. The underlying idea is that additions commute: adding 5 and then 3 gives the same as adding 3 and then 5, and the database can accept both without a queue.

That changes the sentence people repeat in meetings. "Stored totals were a necessary evil of the disk" is the thesis of someone who was selling the new database, with a good argument and an incomplete measurement. What the paper supports is more modest: **that whole package, in that company, became faster to write to and simpler to program.** One fact in its favour goes beyond the invoice: in the old version, each line inserted caused on average 3.4 inserts or changes in other tables of the same module [@plattner2014, p. 1726].

## Where the saving in space came from
The same paper shows an ERP of 7.1 TB that went down to 1.8 TB on the column database, and estimates 0.8 TB without totals, indexes and repetition [@plattner2014, p. 1727]. Presentations say "almost nine times smaller" and give the credit to the new design. Do the sum in stages.

The first stage divides by 3.9 and was measured. The second divides by 2.25 and is the author's **estimate**. To share out a multiplying gain, you use the logarithm:

$$ \frac{\ln(7.1/1.8)}{\ln(7.1/0.8)} = \frac{1.37}{2.18} \approx 63\% $$

Close to two thirds of the reduction come from storing by column, with compression. The design without repetition accounts for the third that was still a forecast. Sharing by logarithm is this lesson's choice; in terabytes, the first stage takes 5.3 of the 6.3 saved, and the imbalance is larger.

Why does compression yield so much in an ERP? Krueger and colleagues examined data from 12 companies that were SAP customers and saw that most columns in accounting and inventory use few distinct values [@krueger2011, p. 62]. That makes sense to anyone who has filled in a posting: account, company, currency and cost centre come from lists. Both papers have authors from the institute that Plattner founded. In this search we did not find an independent repetition of these measurements.

## A stored total can lie, and a computed total can only repeat
Run the small case. The table of totals was born right. Later, somebody inserted a row by a path that did not go through the update of the total.

```sql rodar
CREATE TABLE line (doc INTEGER, account VARCHAR,
                    cost_centre VARCHAR, region VARCHAR,
                    amount INTEGER);
INSERT INTO line VALUES
  (1, '6100', 'SHOP', 'SOUTH', 200),
  (2, '6100', 'REPAIR', 'SOUTH', 300),
  (3, '6200', 'SHOP', 'NORTH', 80);
CREATE TABLE account_total AS
  SELECT account, sum(amount) AS amount
  FROM line GROUP BY account;

INSERT INTO line VALUES (4, '6100', 'SHOP', 'NORTH', 50);

SELECT t.account, t.amount AS stored, sum(l.amount) AS computed
FROM account_total AS t JOIN line AS l USING (account)
GROUP BY t.account, t.amount ORDER BY t.account;

SELECT region, sum(amount) AS amount
FROM line GROUP BY region ORDER BY region;
```

The stored total says 500, and the rows add up to 550. With a computed total, that gap has nowhere to exist. The second query shows the other gain: nobody foresaw a total by region, and it came out all the same.

::: teorema The check that the new model makes unnecessary
Let $L$ be the set of rows in the journal, each with an account, a cost centre and an amount. If the total by account and the total by account and cost centre are sums over the **same** $L$, then, for every account $a$,
$$ \sum_{c} T(a, c) = T(a). $$
:::
::: demonstracao
The rows of account $a$ are divided among the values of the cost centre, counting "no cost centre" as a value. Each row falls into one part only. Adding up the parts is adding up all the rows of the account, in another order. The equality uses only the fact that a sum does not depend on order, and that no row is left out or counted twice.
:::

The theorem is almost trivial, and its strength lies in the hypothesis. **The same $L$.** If the costing report reads the leading ledger and the accounting one reads another, the equality falls. If one of them drops the rows with no cost centre, it falls too. The check between the areas was not replaced by a better control. It became an identity, for as long as both read the same rows.

And notice what the identity does not guarantee: that the rows are right. An invoice posted to the wrong cost centre looks wrong in both reports, in perfect agreement. In the old model, the gap between the tables sometimes gave away a typing error. That alarm, poor and cheap, no longer rings. Some other check has to take its place.

# linhas
## A join without the client goes wrong by a predictable amount
In the defect from the first pass, a training order lent its status to a real one. It was one extra row. On real data, you can work out how many there will be before you run anything.

::: teorema How many false rows
Let $V_1, \dots, V_m$ be the sets of document numbers of each client. If the query filters client 1 on one side and joins on the number only, with one status per document, the result has
$$ |V_1| + \sum_{j \ge 2} |V_1 \cap V_j| $$
rows before the filter on status.
:::
::: demonstracao
Fix a document $v$ in $V_1$. On the other side, there is one row with the number $v$ for each client that uses it. The one from client 1 itself is the right one. The others are one for each $j \ge 2$ with $v \in V_j$. Add up over $v$ and swap the order of the sum.
:::

The formula points to what makes the error serious. It is not the number of clients. It is the **overlap** of the numbers. A test client copied from production has almost all its numbers equal, and the query doubles. A training client, with its own numbering, barely disturbs anything, and the defect sleeps until the day of the next copy.

```sql rodar
CREATE TABLE sales_order AS
  SELECT m.mandt, 5000 + n AS vbeln
  FROM (VALUES ('300', 1000), ('800', 400), ('900', 100))
       AS m(mandt, how_many), range(1, 1001) AS r(n)
  WHERE n <= how_many;

SELECT 'whole key' AS join_on, count(*) AS rows
FROM sales_order AS k
JOIN sales_order AS s
  ON s.mandt = k.mandt AND s.vbeln = k.vbeln
WHERE k.mandt = '300'
UNION ALL
SELECT 'number only', count(*)
FROM sales_order AS k
JOIN sales_order AS s ON s.vbeln = k.vbeln
WHERE k.mandt = '300'
UNION ALL
SELECT 'number, no client', count(*)
FROM sales_order AS k
JOIN sales_order AS s ON s.vbeln = k.vbeln
ORDER BY rows;
```

Client 300 has 1,000 orders, client 800 repeats 400 of them and client 900 repeats 100. With the whole key, 1,000 rows. On the number only, $1000 + 400 + 100 = 1500$. With no client filter on either side, the sum changes. Each client with itself gives $1000 + 400 + 100 = 1500$, which repeats the figure above only by coincidence. Each pair with numbers in common produces rows in both directions: 300 with 800, 300 with 900 and 800 with 900. The total is $1500 + 2 \times (400 + 100 + 100) = 2700$.

## Who filters the client for you, and when they stop
SAP's sample documentation describes ABAP SQL as a language that takes care of the client implicitly: the program sees the client the person logged in to. In the database's native SQL that care does not exist, and whoever writes has to pass the client [@sapsql]. In classic ABAP the protection can be switched off with a clause; in the version of the language restricted to the cloud, it cannot.

The same design appears outside SAP. PostgreSQL has row policies, which add a filter to every query. The documentation warns who is left out: superusers, roles with permission to bypass the rule and, as a general case, the owner of the table [@pgrls]. Systems that host several companies in one database live with the same problem.

The lesson runs across products. **An automatic filter is a property of the path, and not of the data.** When the table is copied to a data lake, the data travels and the filter stays behind. The first layer of the lake needs it in writing, with a test. A cheap one: count the distinct clients in each table that arrives, and fail if there is more than one where one is expected.

## The accounting ledger has one rule for each kind
The first pass filtered `rldnr = '0L'` and avoided the doubled total. What is missing is why it would double, and when filtering a single ledger gives an **incomplete** answer.

SAP's material distinguishes two kinds. The **standard** ledger holds the full set of postings. Every system has one leading standard ledger, `0L` by default, and may have others in parallel, for example for a different accounting standard. A posting that is not specific to one ledger is written identically in every standard ledger. The **extension** ledger is different: it holds its own adjustments, and reading it adds to them whatever is in the standard ledger underneath [@saplivros].

| Question | Standard ledger (`0L`, `2L`) | Extension ledger |
|---|---|---|
| What is stored in it? | everything | the adjustments only |
| What do its rows give on their own? | the full view | a fragment with no meaning of its own |
| What does adding two of them give? | double, almost always | adjustments on different matters, mixed |
| How to read it properly in raw SQL | filter one | add its rows to those of the ledger underneath |

The last row of the table is this lesson's reading, for those who query the rows directly. The views that SAP publishes exist so that nobody has to assemble this by hand. In the example below, with invented figures, `EG` is the fictional name of an extension ledger on top of `0L`.

```sql rodar
CREATE TABLE journal (ledger VARCHAR, company VARCHAR,
                     currency VARCHAR, account VARCHAR,
                     amount INTEGER);
INSERT INTO journal VALUES
  ('0L', 'UK01', 'GBP', '6100', 500),
  ('0L', 'CL01', 'CLP', '6100', 90000),
  ('2L', 'UK01', 'GBP', '6100', 500),
  ('2L', 'UK01', 'GBP', '6100', -40),
  ('EG', 'UK01', 'GBP', '6100', 15);

SELECT 'no filter at all' AS reading, sum(amount) AS amount
FROM journal
UNION ALL
SELECT 'ledger 0L, currencies added', sum(amount)
FROM journal WHERE ledger = '0L'
UNION ALL
SELECT 'ledger 0L, UK01', sum(amount)
FROM journal
WHERE ledger = '0L' AND company = 'UK01'
UNION ALL
SELECT 'ledger 2L, UK01', sum(amount)
FROM journal
WHERE ledger = '2L' AND company = 'UK01'
UNION ALL
SELECT 'rows of EG only', sum(amount)
FROM journal
WHERE ledger = 'EG' AND company = 'UK01'
UNION ALL
SELECT 'EG on top of 0L, UK01', sum(amount)
FROM journal
WHERE ledger IN ('0L', 'EG') AND company = 'UK01';
```

There are six answers to "how much was account 6100", and three of them answer no question at all. The first adds everything. The second adds pounds to Chilean pesos and delivers 90,500 of nothing. The fifth reads the extension alone. The fourth, 460, is right for another question: that of the standard behind ledger `2L`. The accounting answer is 500. The management one, with the adjustment, is 515.

Currency deserves a paragraph. In the leading ledger, the currency follows the settings of each company [@saplivros]. A column of amounts "in company currency" can be added up inside one company, and nowhere else. The database gives no warning: to it, they are integers. The practical rule is to forbid the sum without grouping by currency, in code and in review.

## Reading the view and not the table: what the public list shows
Distribuidora Caju decided to read published views. The list behind that decision can be checked. In an open repository, SAP keeps a file with the state of every object. We opened the file for the private edition, version 2025 with the second feature pack, on 30 December 2026, and looked for the tables in this lesson [@saplista].

| Table | State in the list | Successor given |
|---|---|---|
| `VBAK` | not to be released | `I_SalesDocument` |
| `VBAP` | not to be released | `I_SalesDocumentItem` |
| `LIKP` | not to be released | `I_DeliveryDocument` |
| `BSEG` | not to be released | `I_OperationalAcctgDocItem` |
| `ACDOCA` | not to be released | three: `I_GLAccountLineItem`, `I_GLAccountLineItemRawData` and `I_JournalEntryItem` |
| `COBK` | not to be released | none given |
| `VBUK`, `COEP`, `GLT0` | not listed | none |

Three readings. The first: "not to be released" is firm information. There is no point in waiting for the table to gain a promise of stability. In the whole file we counted 266 tables in that state, and 261 carry at least one successor.

The second: `ACDOCA` has **three** successors. Swapping the table's name for a view's is not mechanical. Somebody has to decide which one answers the question in the report, and that is done by comparing results.

The third: `VBUK` and `COEP` are not in the file. A checker that consults only the list will have no successor to suggest. Being absent from the list does not mean that the object does not exist, nor that it is released. For those, the source is the simplification documentation of each area. What a stability grade is worth, and how it changes between versions, is the subject of [aula:saplimpo].

# quebre
## A sum that matches can lie as well
The interview question from the first pass, "how would you prove that the migrated report is right?", has a lazy answer: compare the count and the total. Here are four postings for which that test approves a wrong migration.

```sql rodar
CREATE TABLE old_rows (doc INTEGER, account VARCHAR,
                     cost_centre VARCHAR, amount INTEGER);
INSERT INTO old_rows VALUES
  (1, '6100', 'SHOP', 200), (2, '6100', 'REPAIR', 300),
  (3, '6200', 'SHOP', 80), (4, '6200', 'REPAIR', 80);
CREATE TABLE new_rows AS SELECT * FROM old_rows;
UPDATE new_rows SET cost_centre = 'REPAIR' WHERE doc = 3;
UPDATE new_rows SET cost_centre = 'SHOP', amount = 90
WHERE doc = 4;
UPDATE new_rows SET amount = 290 WHERE doc = 2;

SELECT 'count' AS test,
       (SELECT count(*) FROM old_rows) AS before,
       (SELECT count(*) FROM new_rows) AS after
UNION ALL
SELECT 'grand total',
       (SELECT sum(amount) FROM old_rows),
       (SELECT sum(amount) FROM new_rows);

SELECT coalesce(a.account, n.account) AS account,
       a.amount AS before, n.amount AS after
FROM (SELECT account, sum(amount) AS amount
      FROM old_rows GROUP BY 1) AS a
FULL JOIN
     (SELECT account, sum(amount) AS amount
      FROM new_rows GROUP BY 1) AS n
  ON n.account = a.account
WHERE a.amount IS DISTINCT FROM n.amount
ORDER BY account;

SELECT 'gone' AS side, * FROM
  (SELECT * FROM old_rows
   EXCEPT ALL SELECT * FROM new_rows)
UNION ALL
SELECT 'added', * FROM
  (SELECT * FROM new_rows
   EXCEPT ALL SELECT * FROM old_rows)
ORDER BY doc, side;
```

Same count, same grand total. In doc 2, 10 went missing; in doc 4, 10 appeared, and one error covered the other. The sum **by account** finds both. It does not see that docs 3 and 4 swapped cost centres. Only the row by row comparison shows everything.

::: teorema What a test by sums is able to see
A comparison of sums by group approves any change in which, inside each group, the rises and falls cancel out. Refining the groups never hides a difference that the coarser grouping already showed.
:::
::: demonstracao
Let $d_i$ be the difference in amount of row $i$. The test looks at $D_g = \sum_{i \in g} d_i$ and approves when every $D_g$ is zero, which includes the cases in which the $d_i$ cancel out. If the coarse group $G$ is the union of the fine ones $g_1, \dots, g_r$, then $D_G = \sum_j D_{g_j}$. If $D_G \neq 0$, some $D_{g_j}$ differs from zero. So whatever the coarse one reports, the fine one reports too.
:::

An order of work follows. Start at the finest level that fits in the time you have, and use the coarse one to **locate**, and not to approve. If you cannot compare each row, compare sums over many dimensions at once: account, cost centre, company, month and ledger. An error that cancels out in all of them is still possible. It is much less likely, and saying so is different from saying that it is proved.

For the before and after of an ERP there is a complication: the rows do not have the same shape. You need an agreed translation, account to account and cost centre to cost centre. Write that translation in a table, with an owner, and test it too. Half of the "migration differences" tend to live there. That is this lesson's experience, with no measurement behind it. The full method for matching two sides is in [aula:reconciliar].

## The gap of 110 thousand that was not a mistake
Cerâmica Umbuzeiro, which is invented, makes floor tiles. Dara looks after reports in the move to S/4HANA. She runs March on the old model and finds this, in thousands of pounds, in the maintenance account of the moulding section:

```sql rodar
CREATE TABLE posting (source VARCHAR, month INTEGER,
                         cost_centre VARCHAR, amount INTEGER);
INSERT INTO posting
VALUES ('accounting', 3, 'MOULDING', 120);
INSERT INTO posting
  SELECT 'costing', 3 + n, 'MOULDING', 10
  FROM range(0, 12) AS r(n);

SELECT m.month,
  sum(amount) FILTER (source = 'accounting') AS accounting,
  sum(amount) FILTER (source = 'costing') AS costing,
  sum(CASE source WHEN 'accounting' THEN amount
      ELSE -amount END) AS gap
FROM (VALUES (3), (6), (12), (14)) AS m(month)
JOIN posting AS l ON l.month <= m.month
GROUP BY m.month ORDER BY m.month;
```

In March, accounting has 120. Costing has 10. Dara writes in the project channel: "found a hole of 110 thousand in costing". Within ten minutes Caetano, who has looked after costing for nine years, replies to everyone: "it is not a hole. Whoever wrote that did not ask me".

He is right in the first sentence. In March the factory repaired a kiln for £120,000. Neide, in accounting, posted the expense in that month, by the rule the company follows. Caetano divided it by twelve on the costing side, ten thousand a month, so that March's tiles would not look twelve times worse than April's. The factory manager asked for this in writing. Neither number is wrong. **They answer different questions, and the separate table let both answers live without anyone having to explain.**

```svg alt="A straight line at 120 and a staircase that climbs ten a month; the distance between them is 110 in March, 20 in December and zero in February" legenda="The distance between the blue line and the yellow staircase is the gap that Dara found. It shrinks on its own. In December, when the year closes, 20 are still missing."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><path d="M46 170.0H390" stroke="#94a3b8" stroke-width="2"/><path d="M46 32.0H371" stroke="#6aaeff" stroke-width="4"/><path d="M46 158.5H71V147.0H96V135.5H121V124.0H146V112.5H171V101.0H196V89.5H221V78.0H246V66.5H271V55.0H296V43.5H321V32.0H346H371" fill="none" stroke="#facc15" stroke-width="4"/><path d="M283.5 34.3V52.7" stroke="#fb8b8b" stroke-width="4"/><text x="279.5" y="24.0" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">20</text><path d="M58 35.5V155.1" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><text x="66" y="98.7" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">110</text><text x="110" y="24.0" font-size="15" text-anchor="middle" fill="#6aaeff">accounting: 120</text><text x="270" y="140.1" font-size="15" text-anchor="middle" fill="#facc15">costing: 10 a month</text><text x="58" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">Mar</text><text x="133" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">Jun</text><text x="208" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">Sep</text><text x="283" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">Dec</text><text x="343.0" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">Feb</text><text x="218" y="214" font-size="15" text-anchor="middle" fill="#a9b7c6">running total, in thousands of pounds</text></svg>
```

The gap falls by ten a month and vanishes in February of the following year. In December, however, 20 are left. The factory's result for the year, seen through costing, is 20 thousand better than the accounting one. The manager's bonus uses the costing one. Nobody hid that, and nobody said it.

### What each person sees
Neide wants one number. At every close she spends two days explaining the gap to the auditors, and in January the question about the 20 thousand comes to her, and not to Caetano. To her, `acdoca` is relief.

Caetano sees something else. The costing table was the place where he could answer the factory without asking permission. In the new design every posting, internal or external, goes to a general ledger account [@sapjornal], and the account has an owner: Neide. What the presentation calls "the end of reconciliation" is, on his desk, **the end of a number that was his**. He has not said so in any meeting. He has said that the new report "is not mature".

Dara sees a deadline. And she notices late that the word "hole" turned a question into an accusation, in front of forty people.

### The conversation she has again
Does she delete it? No. Deleting would look like hiding. She replies underneath: "I used the wrong word. The gap is the kiln repair, spread over twelve months at the factory's request. It is documented. Caetano, may I come round and understand how it should appear in the new model?".

In his office she brings the table and asks a question that does not begin with "why": "if the new report showed 120 in March, what would go wrong at the factory?". Caetano answers at once. The manager would cut preventive maintenance in the second quarter to make up for it. Two years earlier, she did exactly that.

Now there is a requirement. The new model offers more than one way to meet it, and each one charges somebody:

**Post the spreading in the journal itself, in the open.** Sharing the cost over time becomes an accounting entry, if the rule allows it. The decision becomes Neide's, and it may be no. If it is no, that is the end of it.

**An extension ledger for the management view.** SAP mentions adjustments for internal reporting as one use of this kind of ledger [@saplivros]. Accounting keeps 120, management reads the same 120 with an adjustment of 110 on top, signed and visible. Caetano keeps the view. He loses the silence: anyone with access sees the adjustment and who made it. And the factory gains one more table to explain.

**Show 120 and change the conversation with the factory.** The report starts to separate recurring spending from extraordinary spending. There is no adjustment at all. The price falls on the manager and on whoever sets her bonus, because the year's target was worked out under the old rule.

Dara recommends the second, for one year, with a date for review. She writes down what is lost: there is once more a gap between the accounting view and the management one, and somebody will have to explain it. The distance from the old arrangement is that it is now a row, with a name, in the same journal. The recommendation goes out signed by her and by Caetano. Neide reads it before the meeting and adds a condition: no adjustment without a document attached.

This lesson does not say which accounting treatment is right for a repair. That belongs to whoever signs the accounts.

### What research saw in similar cases
Robert Scapens and Mostafa Jazayeri followed for years the implementation of SAP in the European division of a multinational. The management information in use changed little. The role of management accountants did change: routine tasks disappeared, line managers came to know accounting, and the information looked further ahead [@scapens2003]. Ariela Caglio, in another case, found ambiguous and often contradictory consequences for accountants, and concluded that the outcome can be neither predicted nor generalised [@caglio2003].

Both texts are from 2003, with one case each, and we read only the abstracts. They support the hypothesis that Caetano may **gain** a role, and not a promise to him that he will.

Lynne Markus compared three explanations for resistance to a system: the person, the system, and the interaction between the system's design and the organisation's context. In the case she analysed, the third explained more [@markus1983]. That is what happens here. Caetano does not resist technology. A feature of the design, one row for two areas, meets a feature of the company, a bonus tied to his number.

In Brazil, Álvaro Macêdo studied water companies in three north-eastern states. Those who answered the questionnaire and the interviews reported less rework and a faster close [@macedo2005, p. 7]. There are 34 valid questionnaires, a multiple case with no before and after measurement, and the author himself warns that it does not generalise [@macedo2005, p. 72, 103]. Luiz Carlos de Souza, in a dissertation on the role of the controller's office in implementation, carries a sentence that has aged well, taken from another Brazilian author: with the integrated system, reconciliations **do not cease to exist**, and become the responsibility of the areas that run the modules [@souza2003, p. 112]. The supplier says "eliminates". Practice says "changes hands". For Neide and Caetano, the second description is the one that matters.

::: exercicio Dara's message, before she sends it
Rewrite Dara's first message to the project channel, in no more than four sentences. She does not yet know the cause of the gap. Then say in one sentence what she should do **before** writing to the channel.
:::
::: solucao
One way: "In the maintenance account for moulding, March has 120 thousand in accounting and 10 thousand in costing. I do not know the cause yet, and it may be intentional. Caetano, Neide, does either of you recognise this gap? I will not treat it as an error until I understand it."

Before: ask Caetano, in private. He owns the number, and the doubt costs five minutes.

**Marking, from 0 to 5.** Shows both numbers, the account and the month (1). Says what is not yet known (1). Uses no word that judges, such as hole, error or inconsistency (1). Asks the two people who own the numbers (1). The final sentence speaks to the owner before the public (1). Take off a point if the message apologises for having found the gap: finding it was her job.
:::

**One step up.** A principal reads in this quarrel a requirement that nobody wrote down: the company needs two views of the same spending, and the old model delivered them by accident. For every table that is going to disappear, she asks **who was using this to disagree in peace**. A director needs to read her own name in the story. It was the board that tied the factory's bonus to the costing number, approved the target without asking why it differed from the accounting one and, for years, treated the gap as a matter for two people in the back office. Ordering everyone to "adopt the single number" settles the table. The target is still waiting for her.

## Other defects that arrive with no message
**The copy that rebuilds the dead table.** To avoid touching a report, somebody builds a `vbuk` from `vbak` every night. It works, and the company now maintains a structure that the supplier removed. The first pass turned that way out down. Add the deadline: if it is unavoidable for a month, it is born with a demolition date.

**The view that reads two sources.** `coep` was replaced by a view for certain value types only [@sapconversao, p. 32]. Whoever replicated the table out of the ERP has to find out whether they are now copying half a table. SAP devotes a whole guide to this problem in replication [@sapvisoes, p. 8].

**The report that began to read more.** If the query used to filter only client and account, and the old table held one ledger by construction, the new table returns every ledger. The amount doubles or trebles. It is the same filter that was missing in the exercise of the first pass, now in production.

**The short key that worked by luck.** Joining on the document number alone works in a company with one client and one sequence. A second company arrives, with its own numbering, and the query nobody touched starts to go wrong.

## When not to rewrite
A report that nobody opens is not migrated: it is retired. Before Distribuidora Caju spends its 360 hours, measure use for three months, taking care with annual reports, which look dead ten months a year. And a report that serves a single decision, once, can be answered with a query checked by two people, without becoming a product.

# agora
## The record of a table swap, filled in
Before you rewrite a report, fill in six lines. The example is the report of open orders at Distribuidora Caju, which is invented.

| Question | Answer |
|---|---|
| What does the person decide with it? | what to pick in the warehouse, at 7 am |
| Which tables does it read today? | `vbak` and `vbuk` |
| What changes in the new model? | the status is in `vbak`; the successor view is `I_SalesDocument` |
| Which filters must not disappear? | client, always; ledger and currency, if there is an accounting amount |
| Who loses or gains something? | nobody loses a number; the warehouse gains the order that had no status |
| How is it proved? | same key, row by row, on three different days, one of them at the close |

The fifth line is the one missing from ready-made templates. If the answer is "nobody" and you have asked nobody, the answer is "I do not know".

## Exercises, from the counter to the qualifying exam
::: exercicio How many rows are left
The production client has 200 orders. The quality client is a full copy of it. The training client has 50 numbers equal to production's. The query filters production on one side and joins on the number only. How many rows appear? And if nobody filters the client?
:::
::: solucao
With the filter on one side: $200 + 200 + 50 = 450$.

With no filter: each client with itself gives $200 + 200 + 50 = 450$. The pairs: production and quality share 200 numbers, production and training 50, quality and training 50. Each pair comes in twice: $2 \times (200 + 50 + 50) = 600$. The total is 1,050.

The client that does most harm is the copy, and not the training one.
:::

::: exercicio Which ledger answers
An invented journal has, for account 6300: ledger `0L`, 800; ledger `2L`, 800 and an adjustment of 25; ledger `EG`, an extension on top of `0L`, with $-60$. Give the amount (a) for the balance sheet under the standard of `0L`; (b) under the standard of `2L`; (c) for the management report in `EG`. Then explain what 1,565, which somebody found, means.
:::
::: solucao
(a) 800. (b) 825. (c) $800 - 60 = 740$.

1,565 is $800 + 825 - 60$, the sum of everything. It answers no question: it counts the same fact in two ledgers and then applies a management adjustment to the mixture.
:::

::: exercicio How much a larger posting shrinks
Plattner reports that each line inserted caused on average 3.4 additional changes [@plattner2014, p. 1726]. Suppose a posting with one header and $n$ lines. Write the ratio between the steps of the old model and those of the new one. Work it out for $n = 3$, compare it with the invoice example, and say what happens as $n$ grows.
:::
::: solucao
New: $1 + n$. Old: $1 + n + 3.4n = 1 + 4.4n$. The ratio is
$$ R(n) = \frac{1 + 4.4n}{1 + n}. $$
For $n = 3$: $14.2 / 4 = 3.55$. The paper's example gives $15/4 = 3.75$. They are close, and did not have to be equal: 3.4 is the average of a week, and the invoice is one case.

As $n$ grows, $R(n)$ tends to 4.4. The header stops mattering. This counts **steps**, and not time: the paper itself measured 2.5 times, because a step in the column database costs more.
:::

::: exercicio Adding up on write or on read
Invented figures. A company makes 200 thousand postings a day. In the old model, each one updates five totals, at 1 millisecond each. In the new one, a balance report adds up the rows in 0.2 seconds. There are 4 thousand balance reads on an ordinary day and 12 thousand on closing day. On which days does the new model spend less database time? What does this sum hide?
:::
::: solucao
Old writes: $200\,000 \times 5 \times 0.001 = 1\,000$ seconds. New reads: $4\,000 \times 0.2 = 800$ on an ordinary day and $2\,400$ at the close. The new one wins on an ordinary day and loses at the close. They break even at 5 thousand reads.

What is hidden: (1) **where** the time falls. A thousand seconds spread over one disputed total become a queue for everyone; seconds of reading can run in parallel. (2) The database can keep intermediate results, and then a repeated read costs less; the paper describes such a cache [@plattner2014, p. 1727]. (3) Reading tends to grow once it is cheap, as the paper itself points out [@plattner2014, p. 1726].
:::

::: exercicio The smallest fraud against two tests
You compare before and after by account **and**, separately, by cost centre. Both tests pass. Show the smallest number of cells (account, cost centre) that can be wrong at the same time, with an example, and prove that it cannot be done with fewer.
:::
::: solucao
An example with four cells: account 6100 in the shop, $+10$; account 6100 in repairs, $-10$; account 6200 in the shop, $-10$; account 6200 in repairs, $+10$. Each account adds up to zero, and so does each cost centre.

Proof: look at the table of differences. An account with any cell other than zero needs at least two of them, to add up to zero. Each of those two is in a cost centre, and each cost centre needs another non-zero cell, in another account. That is two cost centres with at least two cells each: four at the least.

The practical lesson: compare by account **and cost centre together**. The example shows up at once, with four differences of 10.
:::

::: exercicio Qualifying level: did the close get shorter because of the table?
An invented group says that the single journal "cut three days off the close". The data:

| Company | Moved to the new model? | Days to close, before | After |
|---|---|---|---|
| North | yes | 8 | 5 |
| South | yes | 9 | 6 |
| East | no | 8 | 6 |

In the same year, the group adopted a single closing calendar in all three. (a) Estimate the effect of the move. (b) List three threats to that estimate. (c) Say what data you would ask for. (d) Write the sentence you would take to the board.
:::
::: solucao
**(a)** Those that moved fell by 3 days on average. The one that did not fell by 2. A comparison of differences gives **1 day**, and not 3. The single calendar may explain the other 2.

**(b)** A single comparison company: one accident at East changes the whole answer. The paths may already have differed before. Those that moved first may have been the ones with the stronger teams. A change of system usually comes with data cleaning and extra people, and the effect may be theirs. What counts as a "day to close" may have changed.

**(c)** The previous 24 months and the following 12, by company. The hours spent on reconciliation between accounting and costing, separate from the rest. The list of tasks removed, with who did them and what they do now.

**(d)** "The close fell by three days where we moved and by two where we did not. What we can credit to the new system, with three companies, is close to one day, and with a lot of uncertainty. The single calendar did the rest, or most of it."

**Marking, from 0 to 10.** Uses the company that did not move as a comparison (3). Notices the calendar (2). Gives at least three threats of different kinds (2). Asks for a measurement of the task the table was meant to remove, and not only the total of days (2). The sentence to the board has a number and an uncertainty (1). Whoever concludes that "there was no effect" loses half: the data does not show that.
:::

## A research plan that fits in four weeks
**Question.** In queries written by people on data copied from an ERP, how often is the client or ledger filter missing, and how many of those omissions change the result?

**Method.** Gather 100 to 200 queries from an internal repository, with permission. Have two people classify each one, without seeing each other's answer, and measure agreement. Run each query as it is and with the filter added, on one day's data. Count the omissions and, among them, the ones that change the number.

**Threat.** If the copy already arrives with one client only, the omission is harmless today and dangerous tomorrow: report both counts. A query deleted after it went wrong does not appear in the sample.

**Care for people.** The result is about queries and about the copying layer, and not about who wrote them. Agree on that beforehand, and publish without names.

# lembrar
## What is proved, what was measured and what is a choice
| Statement | What kind of support it has |
|---|---|
| Merging tables with the same key creates no repetition | proof, from the definition |
| The two queries in the lesson give the same result if each order has one status | proof |
| The total by account and the detail by cost centre agree if they read the same rows | proof |
| Writing became 2.5 times faster in the new package | one measurement, by an author linked to the supplier, with three changes together |
| Space falls from 1.8 to 0.8 TB without repetition | estimate by the same author |
| The close gets shorter | reports from users; we found no measurement with a comparison group |
| Reading the published view is better than reading the table | a promise from the supplier and an architecture choice |

**How far we read.** Of the 22 works cited here, 8 were read in abstract only: the two texts on accounting work, the one on resistance to systems, the three on accounting theory, the one on summary views and the short paper from 2009. What the lesson says about them goes no further than the abstract does. The SAP documentation was opened on 30 December 2026, and the conversion guide cited is for version 1511, the first: it explains the mechanism, and the list of tables for your version has to be checked in the corresponding note.

## Open problems and how to approach them
::: aberto How much of the gain belongs to the design, and how much to the database?
We did not find a study that measures the four corners separately on an ERP load. **How to investigate:** build the invoice posting on a database that offers both organisations, with and without totals, and vary the number of sessions competing for the same account. **Threat:** a toy schema has few columns, and the width of the row changes the cost of the column. **What would change the conclusion:** if the corner "by row, without totals" comes close to the best, the phrase "only possible with the new database" loses its force.
:::
::: aberto Does the work of reconciling shrink or change hands?
The supplier says that it ends [@sapjornal]. A Brazilian dissertation records that it passes to the areas [@souza2003, p. 112]. **How to investigate:** a record of time by task, six months before and twelve after, including the areas outside accounting. **Threat:** migration brings extra work for months, and a short window measures the dust. **What would change the conclusion:** a fall in accounting with an equal rise in the areas.
:::
::: aberto Who keeps the second view?
When two areas begin to share the row, does the view that loses its table vanish, move to a spreadsheet or become a declared adjustment? The cases from 2003 show roles that change, and do not tell where the numbers went. **How to investigate:** interview whoever made the adjustment, before and a year later, and look for the spreadsheet. It is a question for ethnography, and not for a database.
:::

## Seven questions for Monday
1. Which of our reports read a table, and which read a published view?
2. How many clients exist in each table we copy?
3. Who adds amounts without grouping by currency?
4. Which ledgers exist, and who can say what each one is for?
5. Are there orders with zero or two statuses in today's data?
6. Which gap between accounting and costing do we explain every month, and what does it protect?
7. Whose target depends on a number that is about to change its definition?

The sixth and the seventh are not answered with SQL. Start with them.
