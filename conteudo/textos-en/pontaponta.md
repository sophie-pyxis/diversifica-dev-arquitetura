# ideia
## The chain is the tidy case of a graph
The first pass agreed on something to begin with: each order with at most one shipment, and each shipment with at most one invoice. In that miniature, a sale is a straight line. Outside it, one order leaves in two trips, one lorry carries two orders, and one deposit pays three and a half invoices.

::: definicao Document flow
A set of **documents**, each with a type, a date and a value, and a set of **links**. A link says "this document was born of that one, for this part of the value". When every link goes from an older document to a newer one, nobody can walk in a circle: the drawing is a directed graph without cycles.

The **chain** of the first pass is the case in which each document has at most one link on each side.
:::

The change looks small and has a practical consequence. In the chain, keeping "the number of the previous one" in a column is enough. In the graph it is not: an invoice that gathers two shipments needs two numbers, each with its own value. The link becomes a table.

```svg alt="Graph: order P1 links to shipments S1, with 24, and S2, with 12; order P5 links to S2, with 8; S1 leads to I1, S2 to I2; deposit M1 receives 24 from I1 and 6 from I2" legenda="Read from left to right. The value lives on the line, and not in the box: S2 is worth 20, but only 12 belong to order P1. I2 still owes 14."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="50" y="22" font-size="15" fill="#a9b7c6" text-anchor="middle">order</text><text x="150" y="22" font-size="15" fill="#a9b7c6" text-anchor="middle">shipment</text><text x="250" y="22" font-size="15" fill="#a9b7c6" text-anchor="middle">invoice</text><text x="350" y="22" font-size="15" fill="#a9b7c6" text-anchor="middle">deposit</text><path d="M76 80L124 60" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="100" y="60" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">24</text><path d="M76 80L124 150" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="88" y="120" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">12</text><path d="M76 180L124 150" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="108" y="186" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">8</text><path d="M176 60L224 60" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="200" y="50" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">24</text><path d="M176 150L224 150" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="200" y="140" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">20</text><path d="M276 60L324 105" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="306" y="70" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">24</text><path d="M276 150L324 105" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="306" y="150" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">6</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M76 80L124 150H224L324 105"/></circle><rect x="24" y="61" width="52" height="38" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="50" y="86" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">P1</text><rect x="24" y="161" width="52" height="38" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="50" y="186" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">P5</text><rect x="124" y="41" width="52" height="38" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="150" y="66" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">S1</text><rect x="124" y="131" width="52" height="38" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="150" y="156" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">S2</text><rect x="224" y="41" width="52" height="38" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="250" y="66" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">I1</text><rect x="224" y="131" width="52" height="38" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="250" y="156" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">I2</text><rect x="324" y="86" width="52" height="38" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="350" y="111" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">M1</text><text x="200" y="224" font-size="15" fill="#e6edf3" text-anchor="middle">Shipment S2 carries two orders</text><text x="200" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">figures on the links: thousands</text></svg>
```

Keeping the number of the previous one has an old name among people who connect systems. Gregor Hohpe and Bobby Woolf call the key that a reply carries, to say which request it answers, a **correlation identifier**. Without it, whoever asked has to guess from the order of arrival, and the order is not guaranteed [@hohpewoolf2003, p. 163-165]. An invoice that cites its shipment plays the same part, with months between the question and the answer.

## Process mining tripped over the same graph
There is a field of research that rebuilds processes from the records of systems: **process mining**. The classic record requires each event to belong to **one** case. Wil van der Aalst and Alessandro Berti show why that fails in real sales. If the case is the order, picking three items appears as the same activity three times in the same case, which they call *divergence*. If the case is the item, placing an order with three items has to be copied into three cases, which they call *convergence* [@vanderaalst2020, p. 7]. Anyone who counts events after that counts wrongly.

The review by Berti, Marco Montali and van der Aalst adds a third defect, *deficiency*: the event that fits in no case and vanishes. Their example is the purchase requisition that never became an order, invisible to anyone who chose the order as the case [@berti2023, p. 7]. It is Duna Hotel under another name. The way out they propose is to let each event point to several objects of different types.

For the check in this lesson, the message fits in one sentence: **choosing the starting table is choosing what will not be seen**. The section "Line by line" turns that sentence into a theorem.

## The chain has two clocks: one for documents and one for money
"From order to cash" and "from purchase to payment" look like two separate processes. For the cash desk, they are one. The company pays for the wood, waits for it to become a table, waits for the table to leave, waits for the invoice, waits for the payment.

In 1980 Verlyn Richards and Eugene Laughlin proposed looking at that whole interval, the **cash conversion cycle**, instead of a snapshot of the balance on one day. The abstract argues that the resources tied up at each stage take different times to turn into money, and that treating them as equal misleads us about how much slack the company has [@richards1980].

The example sum is short. Jean-Noël Barrot and Ramana Nanda put it in a footnote: a company that pays for inputs on delivery, holds stock for 15 days and is paid 30 days after the sale has 45 days to finance [@barrot2017, p. 5]. Each stalled link adds to that number. When Duna Hotel waits nine days for an invoice nobody issued, its 30-day term starts only on the ninth. Casa Jatobá has lent nine days for free, without ever deciding to.

## Complete and true are two questions, in opposite directions
Auditors have long known the difference between the two queries in the first pass. The United States standard on evidence separates what a company asserts in its figures. **Existence or occurrence**: what is recorded happened. **Completeness**: everything that should be recorded is [@pcaob1105].

| Question | Start from | Look for | What it finds |
|---|---|---|---|
| Does every invoice match a delivery? | invoices | the shipment behind | a charge without a delivery |
| Was every delivery charged? | shipments | the invoice ahead | a delivery without a charge |

The "start from" column is this lesson's application of the standard's idea. Both searches use the same tables and the same join. What changes is the side in command. A company that runs only the first never invents revenue and may lose a lot of it. One that runs only the second charges for everything and may charge for what it did not deliver.

## In the Brazilian public sector, the three ways have been law since 1964
Comparing order, receipt and bill looks like an invention of software. Brazil's Law 4,320, of March 1964, already required it of the federal government, states and municipalities, under other names:

1. **Empenho** (commitment): the act that creates the obligation to pay. Without a prior commitment, there is no spending [@lei4320, art. 58 and 60].
2. **Liquidação** (verification): checking the right of whoever is charging, on the basis of documents. For goods or services there are three: the contract, the commitment note and the proof of delivery [@lei4320, art. 63].
3. **Pagamento** (payment): only after proper verification [@lei4320, art. 62].

Article 63 also says what the check must establish: the origin and object of what is being paid, the exact value, and who should be paid. It is a better specification of a check than many written today, because it includes the third question. The query in the first pass compares quantity and price, and does not check **which account** the money goes to.

We read the text as first published, on the Senate's website. Later amendments were not checked here, and anyone working with public spending needs the rule in force and the department responsible.

# imagine
## The bucket that became two
**Where the image is right.** Asking "did it pass through your hands?" in the order of the path finds the place of the fall. Asking only at the end finds the size of the loss.

**Where it misleads.** Buckets do not divide. If the second person pours half the bucket into another, the right question stops being "did it pass?" and becomes "how much passed, and in which buckets?". With partial shipments, an order may have a shipment **and** still be short. The `NULL` does not appear, and the sale looks whole.

**What it hides.** Nobody counted how many buckets left the well. If someone filled one and took it home, all five people answer truthfully, and the count along the line closes. The first link of any chain depends on something outside: a stock count, a gate, a customer who complains.

And there is the person in the middle, the one who dropped it. A question asked aloud, in front of the other four, produces one more thing besides the answer. Next time, that person will say the bucket was already empty. The sections "Break it on purpose" and "Your turn" return to this point, with a name and a telephone.

# preveja
## "Four orders, four rows"
The answer in the first pass was right because of a promise in the design, and not because of the `LEFT JOIN`. That join guarantees **at least** one row per order. The "at most" came from the tables.

When order P1 leaves in two shipments, it takes up two rows. If the query also shows `o.amount`, the 36 thousand appears twice, and the column adds up to 72 thousand. The mechanism, the remedies and the proofs are in [aula:joindup]. Here there is a single rule of use: before you join two steps of the chain, **add up each side by the other's key**, and compare values instead of looking for `NULL`.

| What is asked | In the straight chain | In the graph |
|---|---|---|
| Has the order left? | is there a shipment? | how much of the order has left? |
| Where did it stop? | first `NULL` | first step whose accumulated value is smaller than the one before |
| How many breaks are there? | count `NULL` | add up what is missing at each step |

## "It wasn't in the report, so there is no problem"
An empty report has three causes: there is no break; the query cannot see the break; the query did not run. All three give the same screen. So the check must always show a fourth piece of information: **how many documents it examined**. "0 breaks in 412 shipments" and "0 breaks in 0 shipments" deserve different reactions.

The second cause is the most treacherous. One empty value in the column used by `NOT IN` makes the query return nothing, with no error. The exercise "One empty value hides every gap" practises this case, and [aula:null] explains why the database behaves like that.

## "If the quantities match, you can pay"
The three ways compare papers. If whoever received the goods copied the quantity from the order without counting the boxes, receipt and order always match, and the check confirms the copy. The independence of the three documents is an assumption about **people and routine**, and no query verifies it by looking at quantities alone.

You can be suspicious from outside. If in 500 purchases the receipt is identical to the order in 500, either the suppliers are perfect or nobody counts. A little difference is a sign of health.

# rodar
## Follow every path, without knowing how many steps there are
With the links in a table of their own, the query no longer has one `JOIN` per step. It repeats the same step until there are none left. In SQL this is a recursive query: the first part picks the orders, and the second goes down one link at a time. The data is invented: order P1 leaves in two shipments, S2 also carries order P5, and deposit M1 pays one whole invoice and part of another.

```sql rodar
CREATE TABLE links (
  parent VARCHAR, child VARCHAR, amount INTEGER);
INSERT INTO links VALUES
  ('P1', 'S1', 24000), ('P1', 'S2', 12000), ('P5', 'S2', 8000),
  ('S1', 'I1', 24000), ('S2', 'I2', 20000),
  ('I1', 'M1', 24000), ('I2', 'M1', 6000);

WITH RECURSIVE descent(root, doc, step, path) AS (
  SELECT DISTINCT parent, parent, 0, [parent]
  FROM links WHERE parent LIKE 'P%'
  UNION ALL
  SELECT d.root, k.child, d.step + 1,
         list_append(d.path, k.child)
  FROM descent AS d JOIN links AS k ON k.parent = d.doc
  WHERE NOT list_contains(d.path, k.child)
)
SELECT root, step, doc,
       array_to_string(path, ' > ') AS path
FROM descent WHERE step > 0 ORDER BY root, path;
```

Read the `path` column. Deposit M1 appears three times, because there are three paths to it. That is a good answer to "which documents have to do with P1?", the question of someone investigating. Do **not** add up values over this result: M1 would count three times.

The line with `list_contains` refuses to go back to a document already visited. In a correct flow it never acts. A data entry mistake can create a circle, such as a return linked to its own sale in both directions, and without that line the query would never finish.

## Whose money has arrived?
The hotel deposits 12 thousand and, days later, 8 thousand. Three invoices are open. No deposit says which invoice it pays. The most common rule is to apply it to the oldest first.

Doing this with a loop is natural. SQL has an elegant way: lay the invoices in line along a ruler, each taking up a stretch of its own size, and the payments along another ruler of the same kind. What a payment applies to an invoice is the **piece where the two stretches overlap**.

```sql rodar
CREATE TABLE invoices (id VARCHAR, day INTEGER, amount INTEGER);
CREATE TABLE paid (id VARCHAR, day INTEGER, amount INTEGER);
INSERT INTO invoices VALUES
  ('I1', 1, 10000), ('I2', 5, 6000), ('I3', 9, 9000);
INSERT INTO paid VALUES ('M1', 12, 12000), ('M2', 20, 8000);

WITH i AS (
  SELECT *, sum(amount) OVER (ORDER BY day, id) AS upto
  FROM invoices
), m AS (
  SELECT *, sum(amount) OVER (ORDER BY day, id) AS upto
  FROM paid
)
SELECT i.id AS invoice, m.id AS payment,
       least(i.upto, m.upto)
         - greatest(i.upto - i.amount, m.upto - m.amount)
       AS applied
FROM i JOIN m
  ON least(i.upto, m.upto)
     > greatest(i.upto - i.amount, m.upto - m.amount)
ORDER BY i.upto, m.upto;
```

```svg alt="Two aligned rulers. Above, invoices of 10, 6 and 9; below, payments of 12 and 8. The shared parts measure 10, 2, 4 and 4, and 5 is missing" legenda="Follow the dashed lines down. Each stretch between them belongs to one invoice and one payment. The red stretch has no payment below it. Values in thousands."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">invoices in line, oldest on the left</text><rect x="20" y="34" width="142.0" height="44" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="92.0" y="61" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">I1: 10</text><rect x="164.0" y="34" width="84.4" height="44" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="207.2" y="61" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">I2: 6</text><rect x="250.4" y="34" width="127.6" height="44" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="315.2" y="61" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">I3: 9</text><text x="20" y="206" font-size="15" fill="#a9b7c6" text-anchor="start">payments in line</text><rect x="20" y="146" width="170.8" height="40" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="106.4" y="171" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">M1: 12</text><rect x="192.8" y="146" width="113.2" height="40" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="250.4" y="171" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">M2: 8</text><path d="M20.0 78V146" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M164.0 78V146" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M192.8 78V146" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M250.4 78V146" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M308.0 78V146" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M380.0 78V146" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><text x="92.0" y="118" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">10</text><text x="178.4" y="118" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">2</text><text x="221.6" y="118" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">4</text><text x="279.2" y="118" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">4</text><text x="344.0" y="118" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">5 short</text><text x="200" y="234" font-size="15" fill="#e6edf3" text-anchor="middle">In yellow, what each payment covers</text></svg>
```

Deposit M1 settles I1 and puts 2 thousand into I2. M2 completes I2 and leaves 4 thousand in I3, which still owes 5 thousand.

::: teorema The ruler applies everything it can, and nothing more
Let there be invoices with positive values $f_1, \dots, f_n$ and positive payments $g_1, \dots, g_m$, with totals $F$ and $G$. If $a_{ij}$ is the length shared by the stretch of invoice $i$ and that of payment $j$, then no invoice receives more than it is worth, no payment applies more than it holds, and the total applied is $\min(F, G)$.
:::
::: demonstracao
The invoices' stretches cover the interval from $0$ to $F$ without overlapping, and those of the payments cover $0$ to $G$ in the same way. For a fixed invoice, the parts shared with different payments do not overlap and lie inside its stretch; their sum does not exceed $f_i$. The argument for payments is the same. Each point between $0$ and $\min(F, G)$ lies in exactly one stretch of each ruler, except for the borders, which have no length. Each point above $\min(F, G)$ is missing from one of the two. So the total shared length is $\min(F, G)$.
:::

The theorem speaks of arithmetic. **Which invoice** the money pays is agreed with the customer, and sometimes the law or the contract decides. If the hotel wrote "for I3" on the deposit, the oldest-first rule is wrong, and I1 remains open for a reason the hotel may want to explain. The ruler is good for proposing. The confirmed connection should be saved as a link, with the name of whoever confirmed it.

## Every living chain has missing links
Tonight's list shows 60 shipments without an invoice. Is that a lot? Without one more number, there is no way to know.

Little's law says that, in a steady state, the quantity waiting is the arrival rate times the average wait [aula:little]. If 40 shipments leave per day and the invoice takes a day and a half on average, there will always be $40 \times 1.5 = 60$ on the list. Nobody has made a mistake. The day the list shows 20 may be the strange one: perhaps few shipments left.

The same sum gives the value of the delay. At 4 thousand per shipment, 60 waiting are 240 thousand in furniture delivered and not charged. Cutting the wait to half a day brings the list down to 20 and brings 160 thousand forward. That gain happens **once**: cash goes up a step and stays there. Whoever promises the directors "160 thousand a month" will have a difficult conversation in the second month.

## Sort by surprise, and not by value
If gaps are normal, the list has to say **which** gaps are strange. A fixed limit, such as two days, does for a start. History does better. For each open shipment, ask: of the past shipments, how many waited at least this long?

```sql rodar
CREATE TABLE waits AS
  SELECT i AS shipment,
         CASE WHEN i % 10 < 6 THEN 0 WHEN i % 10 < 9 THEN 1
              WHEN i % 100 = 99 THEN 9 ELSE 3 END AS days
  FROM range(1, 401) AS t(i);
CREATE TABLE open_ones (
  shipment INTEGER, age INTEGER, amount INTEGER);
INSERT INTO open_ones VALUES (901, 0, 9000), (902, 1, 30000),
  (903, 4, 2000), (904, 12, 20000), (905, 2, 7000);

SELECT o.shipment, o.age, o.amount,
       round(100 * avg((w.days >= o.age)::INTEGER), 1)
         AS got_this_far
FROM open_ones AS o CROSS JOIN waits AS w
GROUP BY ALL ORDER BY got_this_far, o.amount DESC;
```

The table `waits` is an invented history of 400 shipments: most invoiced the same day or the next, some in three days, four in nine. Shipment 902 is the most valuable, at 30 thousand, and 40% of the old ones waited as long as it has. It is an ordinary Tuesday. Shipment 904 has gone beyond anything seen before. Shipment 903 is worth only 2 thousand, and 1% of the old ones reached four days. It deserves a look, because its cause may be in others too.

::: limite When history misleads
If invoicing has got worse little by little, history has learned from the delays and finds everything normal. Use a period the team considers good, and keep a fixed limit too, one that nobody may pass. A shipment that is still open does not enter the history either, because its wait is not over. If many are open, the comparison comes out optimistic.
:::

## The three ways change their answer with the day
The table in the first pass had one receipt and one bill per purchase. In practice, the screws arrive in three boxes, and the bill comes in the middle. The question "may I pay?" now has a date.

```sql rodar
CREATE TABLE facts (
  purchase VARCHAR, day INTEGER, kind VARCHAR, qty INTEGER);
INSERT INTO facts VALUES
  ('C2', 3, 'receipt', 200), ('C2', 5, 'bill', 500),
  ('C2', 8, 'receipt', 200), ('C2', 15, 'receipt', 100),
  ('C7', 4, 'bill', 60), ('C7', 6, 'bill', 60),
  ('C7', 9, 'receipt', 60);

SELECT purchase, day, kind, qty,
       sum(CASE kind WHEN 'receipt' THEN qty ELSE -qty END)
         OVER (PARTITION BY purchase ORDER BY day) AS balance,
       CASE WHEN balance < 0 THEN 'hold' ELSE 'release' END
         AS status
FROM facts ORDER BY purchase, day;
```

The `balance` column is what came in less what was billed, up to that day. On purchase C2, the bill on day 5 asks for 500 when only 200 had arrived. It is held until day 15, when the last box closes the sum. Purchase C7 is different: two bills of 60 and one receipt of 60. The balance ends at −60. It may be a repeated bill or a delivery nobody recorded, and the query does not know which.

In an ERP, this column may exist as a ledger account. In SAP's training material, a bill posted before the receipt goes to a clearing account between goods and invoice, and a receipt of the same quantity later brings it back to zero [@saplearning2026]. An old balance in that account is the same question as C7, asked of the whole company.

# linhas
## No query on invoices finds the invoice that was never born
The break in the first pass looked like carelessness by whoever wrote the query. It is a limit, and it can be proved.

::: teorema The missing link is invisible from one side
Let $R$ be the table of shipments and $F$ the table of invoices. Consider any query $q$ that reads $F$ and the payments, and does not read $R$ or the orders. There is no $q$ that says, in every case, whether there is a shipment without an invoice.
:::
::: demonstracao
Take a company in which every shipment has an invoice. Create a second company, the same in everything, with one more shipment and no invoice for it. The invoice and payment tables of the two are identical. A query that reads only those tables gets the same input and returns the same answer. But the right answer is "no" for the first company and "yes" for the second. So $q$ is wrong in at least one of them.
:::

The argument does not mention SQL. It holds for a spreadsheet, a dashboard and a machine learning model trained on invoices. If the information is not in the input, no cleverness brings it back.

Two consequences:
1. **The owner of the report chooses the blind spot.** A finance dashboard built only from finance tables cannot show lost revenue. When someone says "nothing has ever come up", ask which table the query starts from.
2. **The theorem applies again, one step earlier.** Goods that left without a shipment are in no table of the ERP. There the independent source lies outside the system: the stock count, the gate, the scales, the complaint of someone who received too much. Every chain has a first link that only the physical world can check.

```svg alt="Two companies side by side. In A, two shipments linked to two invoices. In B, the same ones and a third shipment without an invoice, marked with a question mark" legenda="Cover the shipment columns with your hand. What is left is identical in both companies: that is why no query on invoices can tell A from B."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="104" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Company A</text><text x="59" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">shipments</text><text x="149" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">invoices</text><rect x="28" y="66" width="62" height="32" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="59" y="88" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">S1</text><rect x="118" y="66" width="62" height="32" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="149" y="88" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">I1</text><path d="M90 82H118" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="28" y="110" width="62" height="32" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="59" y="132" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">S2</text><rect x="118" y="110" width="62" height="32" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="149" y="132" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">I2</text><path d="M90 126H118" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="296" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Company B</text><text x="251" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">shipments</text><text x="341" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">invoices</text><rect x="220" y="66" width="62" height="32" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="251" y="88" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">S1</text><rect x="310" y="66" width="62" height="32" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="341" y="88" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">I1</text><path d="M282 82H310" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="220" y="110" width="62" height="32" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="251" y="132" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">S2</text><rect x="310" y="110" width="62" height="32" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="341" y="132" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">I2</text><path d="M282 126H310" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="220" y="154" width="62" height="32" rx="8" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="251" y="176" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">S3</text><rect x="310" y="154" width="62" height="32" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="341" y="176" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><path d="M200 14V196" fill="none" stroke="#475569" stroke-width="2" stroke-dasharray="4 5"/><text x="200" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">The invoice columns are the same.</text><text x="200" y="244" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Only shipments show the difference.</text></svg>
```

## At which step it stopped, with values and no `NULL`
With partial deliveries, the question "where did the sale stop?" becomes a comparison between accumulated values. For each order, add up what left, what was invoiced and what was paid. In a flow without returns, those values can only shrink:

$$ \text{ordered} \ge \text{left} \ge \text{invoiced} \ge \text{paid} $$

Each inequality says a different thing when it is **strict** and when it is **reversed**.

| Comparison | Strict | Reversed |
|---|---|---|
| ordered and left | still to deliver | more left than was ordered |
| left and invoiced | still to charge | charged for what did not leave |
| invoiced and paid | still to collect | the customer overpaid, or paid early |

The middle column is usually waiting. The right-hand one is usually an error. A check that looks only for gaps ignores half the table. [aula:erpcrm] shows that the three pieces in the middle add up exactly to the difference between ordered and received, which gives a test for the query itself: if they do not add up, the query is wrong.

When a shipment gathers two orders, the sum per order needs the value **of the link**, and not that of the shipment. S2 is worth 20 thousand; 12 thousand belong to order P1. If the system keeps only the number of the previous one, that division is lost, and any later apportioning is a guess with decimal places.

## What "matches" means
Comparing three numbers takes three decisions that the query in the first pass made for you.

**In which unit?** The order speaks of boxes, the receipt of pieces, the bill of kilos. The conversion must come from the product record. A difference of exactly 12 or 1,000 times is nearly always a unit.

**By line or in total?** A bill with one item over and another under may close in total. SAP's material describes a check by item and records a hard choice: if **one** item goes over the upper limit, the whole bill is blocked for payment, and somebody has to release it in a separate step [@saplearning2026].

**With how much slack?** The same material explains why a tolerance exists: very small variances are not worth investigating. Within the limit, the bill passes with no message. Above the upper limit, it can be posted and is blocked. The limit may be a value, a percentage or both [@saplearning2026]. The right figure is not in the manual, and the next section shows what it hides.

## Check before, during or after
The lesson's decision checked at night, on a copy. The same control may sit in three places, and each fails in its own way.

| Place | Prevents or warns | Who stops if it is wrong | What it does not see |
|---|---|---|---|
| lock on leaving | prevents | the lorry | what left through another door |
| block on paying | prevents | the supplier | what has already been paid |
| nightly check | warns | nobody | what nobody opens in the morning |

The lock has a cost that does not appear in the project. When it stops legitimate work, somebody invents a path: a shipment for one pound, a receipt recorded before the load arrives. The record is perfect, and the information gets worse. A check that warns produces fewer lies than a lock that stops, as long as somebody reads it.

So the two are combined by the value of the error. Lock what is expensive and rare. Warn about what is cheap and frequent. Review the border when the nightly list keeps showing the same cause.

# quebre
## Slack is an invitation to those who know about it
A 2% tolerance looks neutral: a little wrong on either side. Look at two invented suppliers, with 60 bills each. The first errs at random. The second charges, on average, half a per cent too much.

```python rodar
import random
from math import comb

random.seed(7)


def bill(bias, n=60):
    return [random.gauss(bias, 0.6) for _ in range(n)]


suppliers = {"Tupi": bill(0.0), "Rio": bill(0.5)}
for name, gaps in suppliers.items():
    above = sum(d > 0 for d in gaps)
    held = sum(d > 2 for d in gaps)
    n = len(gaps)
    luck = sum(comb(n, k) for k in range(above, n + 1)) / 2**n
    mean = sum(gaps) / n
    print(f"{name}: {held} held, {above} of {n} above, mean {mean:+.2f}%, luck {luck:.4f}")
```

None of the 120 bills was held. The control worked as designed in both cases and did not tell one from the other. What tells them apart is the **side** of the error. For the second supplier, 45 of 60 gaps are upwards. If each gap were an honest coin, 45 or more heads in 60 tosses would come up about once in ten thousand.

The test does not prove intent. The supplier may have raised its price list, and Casa Jatobá's record may be out of date. It says where to look. Two rules of use: add up the **accepted** differences per supplier, every quarter, and look at the sign; and remember that, when you test a hundred suppliers, one or another will look strange by luck. Demand a rarer result, or repeat the sum the following quarter.

## Paying twice, in 1984
The audit office of the United States government examined a payment centre of the agency that provides services to the other agencies. The method fits in one query: look for payments with the same supplier, the same bill number, the same value and the same source document [@gao1985, p. 4].

In about 86 thousand transactions, 502 suspects appeared. The team examined the 82 of 500 dollars or more. When the auditors stopped requiring the same bill number, another 1,864 suspects came up. They examined seven, in which the number seemed to have been altered, and handed the rest to the agency [@gao1985, p. 4-5]. The two searches confirmed 25 repeated payments, one of them of 1.1 million. With what surfaced in other ways, there were 32, adding up to 1.3 million [@gao1985, p. 5].

Repeat their choice with invented data. Each row of the output brings a weaker clue than the one before.

```sql rodar
CREATE TABLE paid (
  id INTEGER, supplier VARCHAR, bill VARCHAR,
  amount INTEGER, day INTEGER);
INSERT INTO paid VALUES
  (1, 'A', '1001', 5000, 1), (2, 'A', '1001', 5000, 30),
  (3, 'B', 'NF-77', 1200, 3), (4, 'B', '0077', 1200, 9),
  (5, 'C', '501', 800, 2), (6, 'C', '502', 800, 32),
  (7, 'D1', '88', 9000, 4), (8, 'D2', '88', 9000, 6);

SELECT a.id AS first, b.id AS second,
       CASE
         WHEN a.supplier = b.supplier AND a.bill = b.bill
           THEN '1 all the same'
         WHEN a.bill = b.bill THEN '2 different record'
         WHEN a.supplier = b.supplier THEN '3 different number'
       END AS clue
FROM paid AS a JOIN paid AS b
  ON a.id < b.id AND a.amount = b.amount
  AND (a.supplier = b.supplier OR a.bill = b.bill)
ORDER BY clue, first;
```

The first pair is identical. The second has the same bill and the same value, with two records for the same supplier. The last two show the price of loosening: 3 and 4 are the same bill typed in two ways, and 5 and 6 are two legitimate monthly charges of 800. The query cannot separate one from the other. Of the 89 the auditors examined, 25 were real, less than a third, and nearly all of those examined had come from the **strict** rule.

The report points to three causes that no later query repairs. The system compared a new payment with those **already recorded**, and two repeats in the same batch went through together. The same supplier had several record numbers. And letters from suppliers returning money were thrown away without being logged [@gao1985, p. 6-7]. Of the 25 confirmed cases, 21 were recovered, mainly because the supplier itself gave notice [@gao1985, p. 5].

That last point deserves to stay. The best source on your errors may be whoever received too much, if there is anyone listening.

## 35 billion in lost links
Twenty years later, the same office described what happens when nobody follows up the gaps. The United States Department of Defense recorded in suspense accounts the payments it could not link to their source of funds. The documents aged and got lost, and Congress authorised a write-off. The department reported writing off **35 billion dollars** in absolute value, or **629 million** in net value [@gao2005, p. 4].

The distance between the two figures is the lesson. Net value adds money in and money out, and errors cancel each other. Absolute value adds the size of each one. The report warns that not even the 35 billion is reliable: many systems already recorded entries offset against one another, and a single line of 326 million could not be opened up at all [@gao2005, p. 4]. The write-off did not correct the original records either, and dealing with the past took people away from the problems of the present [@gao2005].

Three rules for Casa Jatobá's check follow. Always show the sum of the sizes, and never only the balance. Do not offset a gap against a surplus. And give each gap a deadline while the document still exists.

## A year of purchases at a paint manufacturer
In 2019, a research competition published more than 1.5 million purchasing events from a multinational paint company, with 251,734 items. A team from the consultancy CKM Analytix studied the data [@ckm2019, p. 2]. It is a competition report, and not a peer-reviewed article, and the team worked without access to the company's people. Four findings speak to this lesson.

**The order varies, and the system allows it.** In the most common type of purchase, the bill may arrive before the goods, and payment is blocked until the receipt. In 91% of the complete cases, the goods arrived first or at the same time [@ckm2019, p. 5].

**The unnecessary block costs days.** In that group, which needed no release, 21% went through one anyway. The median time between order and payment went from 72 to 91 days [@ckm2019, p. 5]. It is an association: the cases released by hand may be more complicated for other reasons.

**Services do not let themselves be counted.** Compliance was 43.7% for service purchases, against more than 80% for the other types [@ckm2019, p. 6]. Nobody counts boxes of consultancy.

**One person in two roles.** In 3,384 complete cases, the same person created the order item and recorded the receipt. That is 1.7% of the cases and 8.6% of the value, 61.4 million euros [@ckm2019, p. 22]. The team treats this as a risk to investigate, and not as fraud found. For the three ways, it is a warning about logic: two of the three papers have the same origin.

Mieke Jans, Michael Alles and Miklos Vasarhelyi reached something similar with purchasing data from a large bank. According to the abstract, following the event records revealed payments without approval and breaches of the separation of duties that internal auditors, with the usual procedures and the same data, had not found [@jans2014]. In Brazil, Ricardo Fujiwara's dissertation tried tools of this kind on events built from open data on public works and identified anomalies, some of them in the activities that measure the work done [@fujiwara2021]. We read both in the abstract.

## The held bill has someone at the other end
Every purchase check is written from the point of view of whoever pays. Holding looks like the prudent, free choice. The cost exists, and it falls on another company.

Barrot and Nanda studied a reform that speeded up, from 30 to 15 days, the United States government's payments to small contractors. In the manuscript we read, each accelerated dollar of sales was linked to almost 7 cents more in annual payroll after four years, mostly through hiring. Fifteen days made a difference even with a safe debtor [@barrot2017, p. 3-7]. The same study brings the counterweight: where few people were looking for work, the companies that did not benefit hired less, and the total effect was close to zero [@barrot2017, p. 5].

In the United Kingdom, Elizabeth Chuk, Ben Lourie and Il Sun Yoo saw companies obliged to publish their payment practices reduce their late payments. The abstract also says that the bad payers lost suppliers [@chuk2021]. Delay, then, is a choice that changes when it becomes visible.

And where does delay come from? Liliane de Menezes interviewed four managers of departments that process payments at the Federal University of Rio Grande do Norte. In the most common flow, the main difficulty was the time units took to **certify** the bill, that is, to say that they had received the goods [@menezes2026, p. 63]. In the warehouse, high volume and few people made the bills travel together, at the end of the period [@menezes2026, p. 62]. It is four interviews in one university, and the work itself proposes repairs to the flow, and not to the people. It gives you a hypothesis for your own company: the bill held for "quantity" may be waiting for a record, and not for goods.

## A list with names changes what it measures
The nightly check sends each gap to whoever looks after the step. If the subject line says "Davi's pending items", within two weeks there will be fewer pending items. Part of that will be work. Another part will be records made ahead of time, so that the line disappears.

The answer is not to hide who is responsible. It is to separate two uses. The **queue** has an owner, and serves to act today. The **report** groups by cause, and serves to change the process. The same person may appear in the queue and need not appear in the report. The scene in the next section begins when somebody puts the two together.

# agora
## "Can you tell me whether I delivered?"
**Monday, 7:40 am.** The check you built ran overnight and sent the usual e-mail. Nine bills from Rio Screws are on "hold: quantity". They add up to 14 thousand. The subject line says *Goods-in pending items: Davi*. The consultants suggested adding the name, "to create accountability".

**9:10.** Graça, who owns Rio Screws, rings Inês in finance. Her company has seven people. "I have been waiting for 26 days. I delivered everything. Can you tell me whether I delivered?" It is an excellent question. Inês cannot answer it, and passes the call to you, because "the system held it".

**9:30.** You go to goods-in. Davi is alone on a shift that used to have three people. He opens the e-mail on his phone and says nothing. Then he shows you the notebook: the missing boxes came in through **gate 2**, the one used for building works, where there is no computer. Whoever was there signed Graça's paper and put the boxes on the shelf. The paper is in a folder. He was going to type it in at the end of the month.

**10:15.** Ruben, who runs the warehouse, arrives annoyed. Not with Davi. With you. "You built a system that tells me my people make mistakes. Did anyone tell you they closed the shift?"

Stop here and listen to each side before you decide.

**Inês** held the bills for a good reason. Last year she paid the same one twice, and her manager asked in front of everyone why she had not checked. **Davi** is protecting the only thing he controls, which is not recording what he has not seen. Recording the gate 2 receipts without having counted them would be worse. **Graça** is financing Casa Jatobá and is afraid of complaining too much to her largest customer. **Ruben** has asked for people twice. To him, the list is proof that the system was heard and his request was not. **The consultants** delivered what was contracted: three ways, with a block, as the product comes.

Nobody here has lied. Nor has the system: on C2, 500 billed and 400 recorded do not match.

### Three things you can do by midday
**Release all nine.** Graça is paid tomorrow. If one of the boxes never arrived, the company pays for it, and Inês is left with her signature underneath. From then on the rule applies to those who do not ring.

**Hold until Davi types it in.** The rule stays whole. Graça waits until the end of the month, because of a gate that is not her problem. Davi types in a rush, and his next receipt will be worth less.

**Check today and pay whatever has a signed paper.** You and Davi go to the shelves with the folder. Suppose eight of the nine match. Those are recorded with the date they came in, which shows the delay instead of hiding it, and Inês releases them. The ninth stays on hold, with a reason that can be explained to Graça. The price: your morning, Davi's, and some discomfort, because the record will show 26 days.

This lesson takes the third, and it mends a morning. What mends the month is another list: a way of recording at gate 2; Davi's name off the subject line; held bills also shown **by how long the supplier has waited**, and not only by what the company is missing. And a conversation about the shift, which is not yours to settle and is yours to raise, with the figures in hand: nine bills, 14 thousand, 26 days, one person where there used to be three.

Research supports part of this. The university case, in the section "Break it on purpose", shows volume and a lack of people behind bills that travel together at the end of the period [@menezes2026, p. 62]. And Barrot and Nanda measure, in another country, what fifteen days are worth to a small company [@barrot2017, p. 4]. Neither of them tested the way out we chose.

::: exercicio Answer aloud: ninety seconds with Graça
You are going to ring back at 11:50. Eight bills will be paid tomorrow, 13 thousand. The ninth, for one thousand, is waiting for a box nobody has found. Record your answer in up to 90 seconds. Rules: do not blame Davi, do not blame "the system" and do not promise what depends on someone else. Listen to the recording before you read the model.
:::
::: solucao
"Graça, this is Casa Jatobá. The answer to your question is yes: you delivered, and we did not record it. The boxes came in through a gate where we do not write things down at the time. The failure is ours.

Eight bills, 13 thousand, go out tomorrow. The ninth, number 214, is for one thousand. We have your signed paper and cannot find the box. Do you have the name of whoever received it, or a photograph? If you don't, that is all right, the search is still ours. I will ring on Thursday by 5 pm, with or without the box.

And if another bill goes past ten days, ring me directly. You need not wait for 26."

**Marking, one point each.** Did it answer the question she asked, with a yes or a no, in the first sentence? Did it take the failure as the company's, without a name and without "the system"? Did it separate what is settled from what is not, with values? Did it give a day and a time for what is left, within what you control? Did it leave a path for next time? Take off a point if it asked for "patience": she has already had 26 days of it.
:::

**One step up.** A principal notices that the check was measuring the company's failure and charging it to the supplier, and that the name in the subject line turned a shortage of people into one person's shortcoming. A director should reread their own signatures. The cut to the shift and the "zero discrepancies" target were approved in the same quarter, by people who were not in the same room. The system made the two meet on Davi's desk, at 7:40 on a Monday morning.

## The record card of a check
Fill it in before you write the query. This is the model for "shipment without an invoice":

| Field | Answer |
|---|---|
| Starts from | the day's shipments, 412 examined |
| Looks for | a linked invoice, with values added up |
| Normal up to | 1 day; only one in ten reaches 2 |
| Does not see | goods that left without a shipment |
| Goes to | the invoicing queue, with no name in the subject line |
| If nobody acts in 5 days | goes up to Inês, with the probable cause |
| Who is waiting at the other end | nobody; on a purchase, it would be the supplier |
| Stops running when | three months with no finding and a planted test found |

The last field asks for a **planted test**: a false shipment, agreed beforehand, without an invoice. If the check does not find it, the silence of recent months is worth nothing.

## Exercises
::: exercicio 1. Read the chain
Order P9 is worth 10 thousand. 6 thousand left, and then another 5 thousand. 6 thousand was invoiced and 7 thousand was paid. Write the four values in order and say what each comparison tells you.
:::
::: solucao
Ordered 10, left 11, invoiced 6, paid 7. More left than was ordered, by one thousand: a picking error, or an addition agreed and not recorded. More left than was invoiced, by 5 thousand: delivery without a charge. More was paid than was invoiced, by one thousand: an advance, a mistake or a payment for another invoice.

The two reversals have the same value. It may be coincidence. It may be that the customer knows about the addition and has already paid for it, in which case they are better informed than the company. Ring before you charge 5 thousand.
:::

::: exercicio 2. How much does the wait cost?
25 shipments leave per day, at 2 thousand each. The list of shipments without an invoice has 100 rows on average. How long does the invoice take? How much more money comes in if the wait drops to one day, and how many times?
:::
::: solucao
By Little's law, the average wait is $100 / 25 = 4$ days. At one day, the list drops to 25 rows. That is 75 fewer shipments, or 150 thousand, brought forward a single time. After that, the monthly income goes back to what it always was, three days earlier. The gain that repeats is the cost of financing 150 thousand: at 1.5% a month, 2,250 a month. That is the figure to compare with the price of the project.
:::

::: exercicio 3. Prove the other side
Adapt the theorem in the section "Line by line" to show that no query that reads only shipments and orders finds an **invoice without a shipment**.
:::
::: solucao
Take a company in which every invoice has a shipment. Create another, the same, with one more invoice that points to no shipment. The order and shipment tables are identical in both. A query that reads only those tables gives the same answer, and the right answer is different. So it is wrong in one of the two. The proof is the same with the parts swapped, and that is why completeness and existence need two queries.
:::

::: exercicio 4. How many suppliers will look strange by luck?
A team applies the side-of-the-error test to 200 honest suppliers and calls suspect anyone whose result has less than a 1% chance of coming up at random. How many will be called? Suggest a better rule.
:::
::: solucao
On average, up to $200 \times 0.01 = 2$, all innocent. Dividing the limit by the number of tests ($0.01/200 = 0.00005$) reduces the chance of **any** false alarm to at most 1%, and lets moderate deviations through. Another way is to ask for confirmation in the following quarter: two independent results below 1% come up at random once in ten thousand. In both, the words on the screen should be "check the price list", and not "suspect".
:::

::: exercicio 5. From SQL to the law
A city council receives 100 computers. There is a contract and a commitment note for 100. The inspector managed to test only 60 and signs for 100 so as not to delay the supplier. Which part of the three-way match did she undo? What would you propose that respects both the supplier and the law?
:::
::: solucao
She undid the independence of the third way. The paper says "100 delivered", and what she knows is "100 boxes arrived, 60 tested". Verification rests on the proof of delivery [@lei4320, art. 63], and the proof has come to repeat the contract.

A path to take to the department responsible: record the two facts separately, arrival of 100 and acceptance of 60, with a date for the other 40; provide in the contract for acceptance by batch, so that payment moves with what was accepted; staff the testing properly. Whether only a part may be paid is a question for the council's lawyers and accountants, and this lesson does not answer it.
:::

## A qualification case: three lists and one meeting
Verdal, which is fictional, sells frozen food to restaurants. On Monday, three departments bring three figures for the same month, in thousands.

- **Logistics**: 2,400 left. "It is all recorded."
- **Invoicing**: 2,310 invoiced, and "no invoice pending on our dashboard".
- **Finance**: 1,900 received; 350 not yet due; 90 overdue.

The stock count at the end of the month found 40 less than the system said. The invoicing system was down for a day. The director wants to know "how much money we lost".

Write your answer on one page: what closes, what does not, how much may be a loss and what to do first.

::: solucao
**What closes.** $1{,}900 + 350 + 90 = 2{,}340$, and not 2,310. There are 30 too many on finance's side. Before anything else, that needs a name: an advance payment, invoices from another month or a deposit applied twice.

**What does not close and has a probable explanation.** 90 more left than was invoiced. The invoicing dashboard starts from invoices and **cannot** show it, which this lesson's proof guarantees. The day offline is a candidate. The first query is shipments without an invoice, by date. If the 90 are concentrated on that day, it is a queue to issue, and not a loss.

**What no list shows.** The 40 missing from stock have no shipment. They may be breakage, expired product thrown away without a record, a counting error, goods leaving without a document or theft. Only the physical count revealed it, and only a physical enquiry will settle it. Frozen food spoils, so start with what was thrown away.

**How much may be a loss.** Overdue amounts are not a loss: they are for collection. What may be a loss today lies between zero and 130, the 90 plus the 40, with the best bet well below the ceiling. Giving a single number now would be making it up.

**What to do first.** Issue what is missing from the day offline, because the customer still remembers the delivery. Then finance's 30. Then the stock, with the head of the warehouse present, and not by e-mail.

**Marking, out of 10.** Finds the difference of 30 without anyone having pointed it out (2). Explains why the invoicing dashboard could not see the 90 (2). Separates the 40 as another kind of gap (2). Gives a range and refuses the single number, saying why (2). Orders the work by what goes stale, and treats the warehouse team as a source (2). Anyone who starts with the stock because it is the only one with no document is right too, if they say what they expect to lose by letting the 90 wait.
:::

## A small, workable piece of research
**Question.** Among bills held for a difference in quantity, what share is missing goods, and what share is a missing record?

**Method.** In one company, draw at random 60 bills held last quarter. For each, look for the signed paper, the goods and the date of the record. Sort them into three: did not arrive, arrived and was not recorded, overcharged. Two people sort them separately.

**Data.** Dates, quantities and the physical route of the delivery. No names of those who received it.

**Threats to validity.** What has already been released disappears from the list, and the old held bills are the hardest: the draw picks worse cases than average. The paper may have been signed without a count. One company does not speak for the others.

**What would change this lesson.** If nearly all of them are goods that did not arrive, holding is the right answer most of the time, and the gate 2 scene is an exception we have told too well.

# lembrar
## What is proved, what was measured and what is a choice
**Proved.** A query that does not read the previous step does not find the gap in the next one. The ruler applies the smaller of the total owed and the total paid. The comparison between accumulated values has two directions, with different meanings.

**Measured, with limits.** In a multinational paint company, unnecessary releases go together with slower payments. In a payment centre in 1984, less than a third of the suspects examined were true repeats. Paying earlier helped small companies to hire in the United States, with a total effect close to zero where few people were available. Four managers at a Brazilian university point to certification and volume as causes of delay.

**Choices of this lesson.** The record card of a check, the planted test, sorting by surprise and the way out of the gate 2 scene. They are proposals from practice, and none was tested in an experiment.

**How far we read.** Of the 16 works in this lesson, 4 were read only in the abstract: Richards and Laughlin; Jans and colleagues; Fujiwara; Chuk and colleagues. The others were read in part, as the list of works shows. Barrot and Nanda's study came out in a journal in 2020; the figures here are from the 2017 manuscript.

## The debate: mend the record or mend the case
Process mining promises to find deviations in what the system recorded. The gate 2 scene shows the limit: the record said that boxes sitting on the shelf were missing. Both positions can be defended. Those who trust the record gain scale, because nobody visits 251 thousand items. Those who go to the gate gain the cause.

This lesson proposes an order. Use the query to choose **where** to go, go to few places, and bring back a change to the record. A check that never changes the way things are recorded will find the same gaps for ever.

## Open questions
::: aberto Which common format lets us follow several objects at once?
A group of researchers and companies agreed on a small core for events linked to orders, items and invoices. Still under discussion are how to represent an object that changes and how to represent changes in the links themselves [@fahland2024, p. 14-18]. The review by Berti and colleagues notes that adoption in real analyses is still limited [@berti2023, p. 1]. **How to investigate:** export the same month of an ERP in two ways, count how many gaps each one reveals and measure how much work it took. **Threat:** whoever does the export already knows where the gaps are.
:::
::: aberto How much of the gap belongs to the record, and not to the process?
The analyses of purchasing data we read work with what was recorded. In this search we did not find a measure of how many quantity differences are goods present and unrecorded. The project in the previous section is a first attempt. **Threat:** the answer must vary a great deal with the kind of goods and with how many gates the company has.
:::
::: aberto Does showing how long the supplier has waited change the decision to hold?
Compulsory publication of payment practices changed the behaviour of companies in the United Kingdom [@chuk2021]. Inside a company, putting the column "days waiting" next to "reason" may have a similar effect, or none. **How to investigate:** draw at random which clerks see the column, for two months, and compare release times and payment errors. **Threat:** clerks talk to each other.
:::

## What would make this lesson change its advice
- If recording at the time became as cheap as not recording, the nightly check could become a lock without creating lies.
- If suppliers could see their own bill and the reason for the block, much of Graça's call would not happen, and the priority would be another screen.
- If your company makes twenty purchases a month, one person with a folder does this better than any query on this page.

## Four sentences to take away
1. Always start from the previous step: it knows what the next one has no way of knowing.
2. Gaps are normal; what matters is the gap that surprises.
3. Add up the size of the errors, and never only the balance.
4. Before you hold a payment, ask whether the goods are missing or the record.
