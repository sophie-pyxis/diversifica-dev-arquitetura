# ideia
## A common format promises three things, and delivers them one at a time
People who hear "the bill now comes in the standard" tend to picture a single thing. There are three, and they arrive at different moments.

::: definicao The three layers of a data standard
**Form.** The columns have the same names, types and accepted values. A program checks it.
**Meaning.** Each name means the same to whoever writes it and whoever reads it. A program checks part of it. The rest requires reading the definition.
**Conduct.** Whoever generates the data commits to rules: what to deliver, how to correct, what to document. It is checked over time, and by complaining.
:::

The division belongs to this lesson. The FOCUS specification works on all three. It lists columns, defines each one and writes requirements with the words `MUST`, `SHOULD` and `MAY` in capitals, which have a fixed sense in technical documents: mandatory, recommended and permitted [@focusvisao]. A team that receives a file with the right names has gained the first layer. The arguments in meetings live in the second.

## What is in force today, and when this was read
The version in force is **1.5**, published on 3 December 2026. The check was made on 28 December 2026, in the official repository. The changelog says it adds 27 columns and one dataset compared with 1.4 [@focusmudancas].

The name "FOCUS" now covers five tables that link to each other [@focusmodelo]:

| Dataset | What it holds | Mandatory? |
|---|---|---|
| Cost and Usage | each charge and each use | always |
| Billing Period | the billing months and whether they are open or closed | when there are invoices to pay |
| Invoice Detail | the lines of the issued invoice, with due date and tax | when there are invoices to pay |
| Contract Commitment | the terms of the contracts | when there is a contracted commitment |
| SKU Price | the price list | it is a preview: it may change without notice in the next version |

The first table has 69 columns. Only 21 are mandatory in every case, 44 depend on how the supplier works and 4 are recommended [@focuscostusage]. That answers a common doubt: two files can both be right and have different columns. A supplier with no regions does not need to deliver the region column.

The lesson uses two of the 21. They are worth understanding in depth, because almost every wrong sum in FOCUS starts in the difference between them.

## Two clocks time the same purchase
**Billed cost** follows the clock of charging. **Effective cost** follows the clock of consumption. The specification names both sides of an advance purchase. The **covering charge** is the one that pays for others, such as Tide's annual commitment. The **covered charge** is the usage that leans on it [@focusfaturado; @focusefetivo]. The rules are short:

| Row | Billed | Effective |
|---|---|---|
| purchase that covers other usage | the amount charged | zero |
| fully covered usage | zero | the part of the purchase that belongs to this usage |
| ordinary usage, with no cover | the amount charged | equal to billed |
| tax and credit | the amount charged | equal to billed |

The word "credit" is confusing. In FOCUS a discount is not a negative row: it appears as a lower price in the charge itself. A credit is a separate incentive, with a row of its own.

```svg alt="At the top, a purchase of 1,200 in January with billed 1,200 and effective 0. Arrows run down from it to twelve monthly uses, each with billed 0 and effective 100" legenda="Follow the yellow dot. The money leaves in one go, at the top. The cost runs down to the months it covered. Add up either of the two rows over the year and the total is 1,200."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="90" y="16" width="220" height="74" rx="12" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="42" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">covering purchase</text><text x="200" y="66" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">billed 1,200</text><text x="200" y="84" font-size="15" text-anchor="middle" fill="#a9b7c6">effective 0</text><g stroke="#facc15" stroke-width="2.5" fill="none"><path d="M130 90L62 158"/><path d="M176 90L154 158"/><path d="M224 90L246 158"/><path d="M270 90L338 158"/></g><g fill="#facc15"><path d="M56 154l3 11 9-6z"/><path d="M149 155l3 11 8-7z"/><path d="M240 159l8 7 3-11z"/><path d="M332 159l9 6 3-11z"/></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M130 90L62 158"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M270 90L338 158"/></circle><g fill="#3b3413" stroke="#facc15" stroke-width="2.5"><rect x="16" y="168" width="84" height="66" rx="9"/><rect x="110" y="168" width="84" height="66" rx="9"/><rect x="206" y="168" width="84" height="66" rx="9"/><rect x="300" y="168" width="84" height="66" rx="9"/></g><g font-size="15" text-anchor="middle" fill="#e6edf3"><text x="58" y="188">Jan</text><text x="152" y="188">Feb</text><text x="248" y="188">...</text><text x="342" y="188">Dec</text></g><g font-size="16" text-anchor="middle" fill="#facc15" font-weight="700"><text x="58" y="210">100</text><text x="152" y="210">100</text><text x="248" y="210">100</text><text x="342" y="210">100</text></g><g font-size="15" text-anchor="middle" fill="#a9b7c6"><text x="58" y="228">billed 0</text><text x="152" y="228">billed 0</text><text x="248" y="228">billed 0</text><text x="342" y="228">billed 0</text></g><text x="200" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">twelve covered uses, effective 100 each</text></svg>
```

## The quarrel between the two numbers is older than computing
Accountants call the two clocks the **cash basis** and the **accrual basis**. In the first, you record when the money moves. In the second, when the event happens. The specification itself makes the link: billed serves cash accounts, and effective serves accrual accounts [@focusfaturado; @focusefetivo].

Why invent a second clock, if the money is a fact and spreading it over time is a choice? Ilia Dichev, an accounting scholar at Emory University, gives the short answer in an essay from 2025. Cash flow is the bedrock, and it is a poor measure of performance over short periods: money spent today on equipment brings benefits for years, and the month of the purchase looks terrible without being so. The accrual basis moves recognition to the period of use. He adds a warning that serves this lesson. Deferring a payment already made involves little estimation. Deciding *how much* of it belongs to each month may involve a lot [@dichev2025, p. 1-5].

In Tide's commitment the division is straightforward to defend: twelve months, twelve parts. In an hourly commitment that covers machines of different sizes, the one who chooses which usage was covered is the supplier, with a rule of its own. **Effective cost is a calculated number.** Billed cost also goes through sums, and it ends in a document that somebody pays.

In Brazil's public sector, the cost standard requires the cost of a period to be worked out on an accrual basis, at the moment of consumption, even if the payment happens on another date [@nbctsp34fo]. The budget uses a different rule. A dissertation from the University of Brasília describes the criterion in the 1964 law as a modified cash basis, in which spending belongs to the year in which it was committed, that is, promised [@monteiro2012, p. 20]. The same civil servant lives with three dates for one expense: the promise, the payment and the use. Nara and Téo's meeting, with two, is the light version.

The same dissertation tells how the United Kingdom handled the coexistence when it moved to accrual budgeting, in 2001. Each department's request carried the accrual budget, an **adjustment to cash** and the resulting need for money [@monteiro2012, p. 44]. It is the third option in this lesson's decision, in another handwriting: effective on the first line, and a bridge to billed.

Not everyone wants the second clock. In the same research, most of the Brazilian civil servants interviewed preferred to keep the current budget criterion [@monteiro2012, p. 6]. The resistance has reasons. Cash is hard to dispute, and accrual opens room for estimates. In its favour, the second clock shows what the first one hides. In the Swiss budget, it makes the cost of a building appear every year for the body that occupies it. Between 2007 and 2008, the depreciation of the defence property office fell by 95 million francs, mainly because it came to hold fewer assets [@monteiro2012, p. 47]. Cash, standing still, would have nothing to say about a building already paid for. Swap the building for a three-year commitment and the comparison works for the cloud.

## Why a standard, if each company could translate at home
Before FOCUS, each company wrote its own translator. The specification describes the situation in its introduction: proprietary schemas, inconsistent terms and an effort of normalisation repeated by every team [@focusvisao].

Count the translators. With $N$ suppliers and $M$ tools that read bills, with no standard there are up to $N \times M$ translations. With one format in the middle, there are $N + M$. Four suppliers and five tools make 20 against 9.

The economics of standards warns that the sum alone does not bring a standard into being. Farrell and Simcoe describe four paths to compatibility: war, in which the market chooses; negotiation, in a committee; the leader, whom others follow; and **converters**, which connect systems without an agreement [@farrell2011, p. 2]. Each charges in its own way.

| Path | Advantage | Price | In the world of bills |
|---|---|---|---|
| war | fast | losers with stranded investment | it did not happen: each cloud kept its own |
| committee | agreement more often, and technical scrutiny | delay, and incomplete versions | this is what FOCUS does |
| leader | a single decision | favours whoever leads | a dominant supplier would impose its format |
| converter | nobody has to agree beforehand | endless maintenance and lost detail | what each company did, and many still do |

The last column is this lesson's reading. The authors note that committees sometimes escape deadlock with partial standards, which leave options to each supplier [@farrell2011, p. 11]. The 44 conditional columns look like that. They also note that, in heavily used interfaces, a dedicated standard may do better than converters, which can fail for technical reasons [@farrell2011, p. 16].

There is also the question of why it took so long. Joseph Farrell and Garth Saloner studied in 1985 when an industry stays trapped in the old format even while wanting the new one. With complete information and identical preferences, excess inertia does not appear. With incomplete information, it can: each one waits to see whether the others will go [@farrell1985]. A public project, with open meetings and dated versions, attacks that wait. It obliges nobody. It makes visible who has already gone.

## A short history, told by the versions
The work began as a group on open billing inside the FinOps Foundation. In January 2023 it was decided to move it to a project of its own, in the Linux Foundation [@focusvisao]. The dates below are those of the changelog and of the releases page [@focusmudancas].

| Version | When | The most visible thing it brought |
|---|---|---|
| 0.5 | June 2023 | billed, effective and type of charge |
| 1.0 | June 2024 | first stable version, with contracted cost |
| 1.2 | May 2025 | invoice number and pricing currencies |
| 1.3 | December 2025 | cost split between resources, and contracts |
| 1.4 | June 2026 | invoice lines, open and closed months |
| 1.5 | December 2026 | price list as a preview, AI models, who requested the usage |

Notice two things. The standard grows out of need: each version answers a question that the previous one did not. And it **changes meaning**, besides growing. Version 1.4 removed the columns `ProviderName` and `PublisherName`. Version 1.5 rewrote the definition of list cost, and the changelog itself warns that savings queries may give a different result for some suppliers [@focusmudancas]. A 2027 report compared with one from 2025 has to state the version of each.

## Neighbours FOCUS is mistaken for
**Official accounting.** Effective cost looks like the month's expense, and does not replace it. Whether spending becomes an asset or an expense is an accounting rule, in [aula:capex]. The company's accountants close the books.

**Allocation.** FOCUS carries the tag; what gives it meaning is your rule. That is in [aula:alocar].

**Forecasting.** The format describes the past. Projecting is [aula:preverc].

**IT cost taxonomy.** Methods such as TBM classify spending by purpose, with people and buildings included. FOCUS describes billing rows. One can feed the other.

**Data contract.** The specification says what everyone delivers. The contract between your team and whoever uses your dashboard still has to exist.

# imagine
## Where the adaptor helps
The socket gets a point right that goes unnoticed: the adaptor changes the plug and does not change the power. FOCUS does not change price, discount or consumption either. The bill is the same, in a plug that suits everyone.

It is also right about the reason. Nobody buys an adaptor for a trip to one country. A company with one supplier and a finished report gains little on the first day.

## Where it misleads
**A socket has only one way to fit.** Data can fit and be wrong. The column has the right name, the right type, and the value of another month.

**The voltage is hidden.** Anyone who has plugged a 110-volt device into 220 knows that a perfect fit is the start of the accident. Here the voltage is the *meaning* of the column: adding up billed while thinking it is consumption fits very well.

**The adaptor does not age.** The specification gained two versions in 2026. Your supplier may be on one, your tool on another and your report on a third.

**Nobody complains to the socket.** A standard has people behind it, with interests. You can ask for a column, report a mistake and press the supplier. The image does not show that part.

# preveja
## Why so many people answer only 50, or only 150
The answer depends on the profession. Whoever pays the bills reads the sheet through the billed column. Whoever runs the systems reads it through the effective one. Each person sees one question, and the other looks like a distraction. The case has no arithmetic mistake, and even so it tends to produce an argument about who got it wrong.

There is a quick test to find out which clock you are on. Ask: "if the annual purchase had been made last December, would January's number change?". Billed would fall from 1,250 to 50. Effective would stay at 150.

## Four predictions that fail with data in the standard
**"Zero means free."** The billed cost of covered usage is zero because it was already paid in another row. The specification also separates zero from empty: it forbids putting 0 in place of an absent value [@focusnulo]. A zero is a statement. An empty cell is a question.

**"If it is in the standard, it is right."** There is a natural experiment on this, in accounting. In 2009, the regulator of the US capital market began to require financial statements in a machine-readable format, XBRL. Debreceny and colleagues examined the first round, from the 400 largest companies. **A quarter of the filings had addition errors**: totals that did not match the parts the file itself linked them to. The main cause was the wrong handling of debits and credits assumed in the definition [@debreceny2010]. The companies had auditors, a deadline and a law. The format was met and the meaning was not.

**"The newest version is the one I receive."** On 28 December 2026, the version in force was 1.5. AWS documented an export in 1.2 [@awslacunas]. Microsoft, a preview of 1.2 [@msresumo]. Google marked its own as a preview, without the terms of a finished product [@googlefocus]. Version 1.2 is from May 2025. Write your report for the version that arrives, not for the one that was announced.

**"With the same name, prices can be compared."** `ListCost` has the same definition at both suppliers, and one machine hour from one is not equal to a machine hour from the other. The standard makes the numbers *readable* together. Making them comparable takes a common unit of work, the subject of [aula:unitario].

# rodar
## Tide's whole year, with one bad month in the middle
The meeting stopped in February. Let us go on to December, with an accident: in August the publisher used only part of what it had contracted. The commitment covered 100 a month, and that month's usage was worth 70. The other 30 was paid for and served nobody. In the specification, that part appears in a usage row of its own, marked `Unused` [@focusefetivo].

The program uses FOCUS column names on made-up data. It simplifies: it has 7 of the 69 columns, and a month number in place of the dates. Look at the last column of the result.

```sql rodar
CREATE TABLE CostAndUsage (
  Month INT, ServiceProviderName TEXT, ChargeCategory TEXT,
  CommitmentDiscountStatus TEXT, BilledCost INT,
  EffectiveCost INT, ListCost INT);
INSERT INTO CostAndUsage VALUES
  (1, 'Cloud A', 'Purchase', NULL, 1200, 0, 1200);
INSERT INTO CostAndUsage
SELECT m, 'Cloud A', 'Usage', 'Used', 0,
       CASE WHEN m = 8 THEN 70 ELSE 100 END,
       CASE WHEN m = 8 THEN 98 ELSE 140 END
FROM range(1, 13) t(m);
INSERT INTO CostAndUsage VALUES
  (8, 'Cloud A', 'Usage', 'Unused', 0, 30, 30);
INSERT INTO CostAndUsage
SELECT m, 'Cloud B', 'Usage', NULL, 50, 50, 50
FROM range(1, 13) t(m);

WITH m AS (
  SELECT Month, sum(BilledCost) AS billed,
         sum(EffectiveCost) AS effective
  FROM CostAndUsage GROUP BY Month)
SELECT Month, billed, effective,
       sum(billed - effective) OVER (ORDER BY Month) AS prepaid
FROM m WHERE true
QUALIFY Month IN (1, 2, 8, 11, 12) ORDER BY Month;
```

The `prepaid` column accumulates the difference between the two clocks. In January it is 1,100: what Tide has paid and not yet consumed. It falls by 100 a month and reaches zero in December. The number that looked like a mistake between Nara and Téo has a name. It is a **balance**: service paid in advance, waiting to be used.

Notice August too. Effective stayed at 150, because the waste went into the month's cost. Whoever looks only at the total does not see that 30 was lost. Whoever separates by the status column does.

## The gap between the clocks is never a mystery
::: teorema The bridge is the prepaid balance
A purchase of amount $P$ is charged in full at the start and covers usage in periods $1, \dots, n$, with recognised parts $r_t \ge 0$ and $\sum r_t = P$, counting what goes unused. The other rows have billed equal to effective. Let $D_t$ be the sum, from the start to $t$, of billed minus effective. Then $D_t = P - (r_1 + \dots + r_t)$. This amount does not grow with $t$, is never negative and reaches zero at $n$.
:::

::: demonstracao
Rows with no cover contribute zero to the difference. The purchase contributes $P$ in the first period, because it has billed $P$ and effective zero. Each covered use contributes $-r_t$, because it has billed zero and effective $r_t$. Adding up to $t$ leaves $P - \sum_{s \le t} r_s$. As the parts are not negative, the amount does not grow. As they add up to $P$, it is always greater than or equal to zero and ends at zero.
:::

The theorem gives a test that anyone can run every month. Take the accumulated difference and compare it with what is left to consume from the commitments. If they do not match, a row is missing or one is repeated. The specification requires the sums to be equal by the end of the purchase's period, as long as both sides are in the same dataset [@focusefetivo].

The assumptions say when to expect something else. If the supplier charges for the commitment *after* the usage, consumption comes before payment and $D_t$ is negative: the company owes. If the purchase came before the first month in the file, the balance starts halfway and the totals never meet there. Neither case is a fault.

```svg alt="Two cumulative lines from January to December. The blue one, billed, starts at 1,250 and climbs slowly to 1,800. The yellow one, effective, starts at 150 and climbs to the same 1,800. The distance between them shrinks" legenda="The distance between the lines, in any month, is the service already paid for and not yet used. It starts at 1,100 and closes in December. Made-up numbers from the publisher."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="1.5"><path d="M60 40H380M60 130H380M60 220H380"/></g><g font-size="15" text-anchor="end" fill="#a9b7c6"><text x="52" y="225">0</text><text x="52" y="135">900</text><text x="52" y="45">1,800</text></g><path d="M72 95L363 40L363 40L72 205z" fill="#24324a"/><path d="M72 95L363 40" stroke="#6aaeff" stroke-width="4" fill="none"/><path d="M72 205L363 40" stroke="#facc15" stroke-width="4" fill="none" stroke-dasharray="9 5"/><path d="M98 95V185" stroke="#e6edf3" stroke-width="2"/><path d="M92 101l6-12 6 12zM92 180l6 12 6-12z" fill="#e6edf3"/><text x="110" y="122" font-size="15" fill="#e6edf3" font-weight="700">paid, not</text><text x="110" y="142" font-size="15" fill="#e6edf3" font-weight="700">yet used</text><text x="160" y="66" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">billed</text><text x="262" y="150" font-size="15" fill="#facc15" font-weight="700">effective</text><text x="72" y="243" font-size="15" text-anchor="middle" fill="#a9b7c6">Jan</text><text x="363" y="243" font-size="15" text-anchor="middle" fill="#a9b7c6">Dec</text><text x="216" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">running totals over the year</text></svg>
```

## The same saving comes out as 58%, 29% or 27%
Olívia asks how much the commitment saved over the year. The lesson's challenge worked that out for two months of full use. Now there are the purchase, the usage and the unused part. Three people do the sum, each with their own choice of rows. Compute had a list price of 140 a month, and 98 in August.

```sql rodar
CREATE TABLE lines (kind TEXT, status TEXT, effective INT, list INT);
INSERT INTO lines VALUES
  ('Purchase', NULL, 0, 1200), ('Usage', 'Used', 1170, 1638),
  ('Usage', 'Unused', 30, 30);

SELECT 'every row' AS sum_made, sum(list) AS list_total,
       sum(effective) AS effective,
       round(100 - 100.0 * sum(effective) / sum(list), 1) AS saving
FROM lines
UNION ALL
SELECT 'forgets the unused part', sum(list), sum(effective),
       round(100 - 100.0 * sum(effective) / sum(list), 1)
FROM lines WHERE status = 'Used'
UNION ALL
SELECT 'list of the used, all effective',
       sum(list) FILTER (status = 'Used'), sum(effective),
       round(100 - 100.0 * sum(effective)
             / sum(list) FILTER (status = 'Used'), 1)
FROM lines
ORDER BY saving DESC;
```

**58.2%** is a mistake. Adding up every row counts the list price twice: that of the purchase and that of the usage it paid for. The specification warns about this on the column's page: to compare with effective, leave out the covering charges; to compare with billed, leave out the covered ones [@focuslista].

**28.6%** is a subtler mistake. The rows are those of usage, and the unused part was left out. The discount looks better because the wasted part left the sum.

**26.7%** answers the question. The list price of what was *in fact used*, 1,638, against everything the commitment cost, 1,200. It is the calculation the specification gives as its example for commitment savings [@focuscomparar]. One detail catches even careful people. In the official example we read, the unused row also carries a list amount, equal to the commitment lost. Adding it to the list total would inflate the base with something nobody would have bought.

The distance between 58 and 27 is the size of the error that a handsome dashboard can carry with every column right. **The standard settles the name of the column. The choice of rows is still yours.**

## Three questions before adding up any column
The three results came from the same table, with the same sum function. The database field has studied for decades when a sum makes sense. Kit, Hachicha and Darmont give two bookshop examples: the book that belongs to two categories and enters the total twice, and the sale to an anonymous customer, which vanishes from the total by region. Both lead to wrong decisions [@kit2013, p. 1-2]. The three questions below are this lesson's version for bills, with one added.

| Question | If the answer is no | On the bill |
|---|---|---|
| does each amount go in only once? | it is counted twice | list price of the purchase and list price of the usage it paid for |
| are all the parts here? | a piece is missing | Service C's usage in another file |
| can this number be added up? | the total means nothing | hourly price, percentage, end-of-month balance |

The third fools people who trust the column's type. Unit price and cost are both decimals, and the tool adds them with the same willingness. The sum of twelve hourly prices is nothing. Their plain average misleads too, because a heavy hour and a light one count the same. For the average price, divide total cost by total quantity.

And the `prepaid` balance can be added across commitments within one month, and never across months: 1,100 in January and 1,000 in February are the same money, seen twice.

## Two correct files that only make sense together
Tide starts subscribing to a text-editing service, Service C, bought through Cloud A's marketplace. Cloud A does the charging. Service C knows the usage. Each sends its own file.

```sql rodar
CREATE TABLE f (source TEXT, month INT, kind TEXT, billed INT,
                effective INT);
INSERT INTO f VALUES
  ('Cloud A', 1, 'Purchase', 300, 0), ('Service C', 1, 'Usage', 0, 80),
  ('Service C', 2, 'Usage', 0, 100), ('Service C', 3, 'Usage', 0, 120);

SELECT coalesce(source, 'both together') AS file,
       sum(billed) AS billed, sum(effective) AS effective
FROM f GROUP BY ROLLUP (source)
ORDER BY source NULLS LAST;
```

Apart, both look broken. The first says something was paid for and nothing was consumed. The second, that something was consumed without payment. Together they give 300 and 300.

This is on purpose. Two rules avoid double counting when files are joined. Billed is zero for whoever does not issue the invoice [@focusfaturado]. Effective is zero for whoever did not originate the usage data [@focusefetivo]. The specification draws attention to the case of marketplaces and says that mismatched sums in a single file, there, are expected [@focuscomparar].

The practical mistake is for the team to load the cloud's file, forget the service's and conclude that it "costs nothing" in effective terms. For each covering purchase, ask: **where is the file from the other side?**

# linhas
## Line 1: who is who in a purchase
"Purchase of the annual commitment: billed 1,200." One question is missing that the sheet does not ask: bought *from whom*? The specification separates four roles [@focuspapeis]:

| Role | Question | Buying directly from Cloud A | Service C through Cloud A's marketplace |
|---|---|---|---|
| service provider | who provides it? | Cloud A | Service C |
| invoice issuer | who charges? | Cloud A | Cloud A |
| host | where does it run? | Cloud A | Cloud A |
| data generator | who wrote the row? | Cloud A | the purchase, Cloud A; the usage, Service C |

In a direct purchase, the four are the same company and the distinction looks excessive. With a reseller or a marketplace, it answers questions from different people. Accounts payable needs the issuer. Whoever negotiates needs the provider. Whoever assesses concentration risk needs the host: three services bought from three companies can go down together if they live in the same cloud.

Earlier versions used two columns for this, `ProviderName` and `PublisherName`, removed in 1.4 [@focusmudancas]. If your supplier delivers 1.2, you still receive them. The translation from one to the other is not automatic, because the new information is larger than the old.

## Line 2: what the part of 100 assumes
"Compute usage: billed 0, effective 100." Where did 100 come from? From 1,200 divided by 12. Three assumptions hide in that division.

**Equal months.** February has 28 days. In an hourly commitment, it recognises less: $1200 \times 28/365 = 92.05$, against 101.92 in January. A daily dashboard shows a flat line, and a monthly one shows a step that nobody caused.

**A single use.** If the commitment covers two systems and is not enough for both, someone chooses which one gets the low price. The rule belongs to the supplier. A team may see its own effective cost rise because *another* team switched on a machine that took the cover.

**A new purchase.** If the commitment started in October of the previous year, the purchase row is in another file.

The second assumption deserves numbers. Two teams at Tide use the same machine, 100 units each in the month. The ordinary price is 1.40. The commitment covers 100 units at 1.00. The total is 240, always. What changes is the split:

| Cover rule | Site | Archive |
|---|---|---|
| the site switched on first | 100 | 140 |
| the archive switched on first | 140 | 100 |
| half to each | 120 | 120 |

All three are defensible, all three close, and the file brings one of them ready-made. A team that receives 140 goes looking for waste that does not exist.

For anyone charging areas by effective cost, a team's cost comes to depend on its neighbour. Who shares out that gain is the subject of [aula:compromisso] and of [aula:showback].

## Line 3: when the two columns agree
"File usage: billed 50, effective 50." It is the control row. With no cover, the specification *requires* the two to be equal for usage, tax and credit [@focusefetivo]. That becomes a one-line test: look for usage with no commitment where billed and effective differ. Each find is a fault in the file or a cover that nobody recorded.

Rules of this kind have a rare quality: they can be checked by the receiver, without access to the sender's system. The project maintains a requirements model made for this, with each rule in the text turned into a check that a program runs [@focusrequisitos]. Here is the idea in miniature, on six made-up rows with three faults.

```sql rodar
CREATE TABLE f (id INT, supplier TEXT, kind TEXT, covered BOOL,
  covers BOOL, billed DECIMAL(9,2), effective DECIMAL(9,2),
  tag TEXT);
INSERT INTO f VALUES
  (1, 'Cloud A', 'Purchase', false, true, 1200, 100, NULL),
  (2, 'Cloud A', 'Usage', true, false, 0, 100, 'site'),
  (3, 'Cloud B', 'Usage', false, false, 50, 45, 'archive'),
  (4, NULL, 'Usage', false, false, 7, 7, 'site'),
  (5, 'Cloud B', 'Tax', false, false, 9, 9, NULL),
  (6, 'Cloud B', 'Usage', false, false, 20, 20, 'archive');

SELECT 'empty supplier' AS rule, id FROM f WHERE supplier IS NULL
UNION ALL
SELECT 'covered usage with a charge', id FROM f
  WHERE covered AND billed <> 0
UNION ALL
SELECT 'covering purchase with effective', id FROM f
  WHERE covers AND effective <> 0
UNION ALL
SELECT 'plain usage, values differ', id FROM f
  WHERE kind = 'Usage' AND NOT covered AND billed <> effective
UNION ALL
SELECT 'tax, values differ', id FROM f
  WHERE kind = 'Tax' AND billed <> effective
ORDER BY id;
```

Three rows fail, each for its own reason. Row 6 passed everything. Suppose its tag is wrong: the 20 belonged to the site, not to the archive. No rule raised it, and none could.

## How to read a requirement without skipping the part that matters
Requirements look like red tape until someone needs one. Read one of them slowly, in this lesson's words: the sum of effective for all linked charges, covering and covered, **must** equal the sum of billed for the same charges, within the period of the covering ones, when both sides are present in the dataset [@focusefetivo].

| Piece | What it decides | If you skip it |
|---|---|---|
| "must" | it is an obligation on the supplier, not a courtesy | you accept a file that does not close |
| "linked charges" | the sum is per purchase, not for the whole month | you compare totals that include other things |
| "within the period of the covering ones" | it closes only at the end of the contract | you complain in March about a correct difference |
| "when both sides are present" | the marketplace and the previous year are foreseen exceptions | you report a fault where a file is missing |

The next sentence in the text uses the word "may": one month's sum *may* differ. A "may" is not decoration. It takes away your right to complain.

When writing to the supplier, quote the requirement, the column and a sample row. "The effective cost is wrong" gets a stock reply. "On purchase number such-and-such, effective is 100, and the specification asks for zero when the purchase covers other usage" gets a fix.

## How much a correct sum can prove
Month end is often one sentence: "it matched the invoice". It is good news, and smaller than it looks.

::: teorema What checking by total lets through
A file has $n$ rows of free amount. You check whether $k$ sums, over groups that do not overlap and that cover every row, match known amounts. The errors that go unnoticed form a space of dimension $n - k$.
:::

::: demonstracao
Write the error in each row as $e_1, \dots, e_n$. The check accepts when the sum of the errors in each group is zero. These are $k$ linear equations. As the groups do not overlap and none is empty, they are independent. The set of solutions has dimension $n - k$.
:::

With 10,000 rows and a single invoice total, there are 9,999 independent ways of being wrong without being seen. The most common is swapping an amount between two systems. Checking by invoice line helps in proportion to $k$: with 40 lines, there are 40 groups. That is why 1.4 brought the table of invoice lines, which links to usage by issuer, by invoice number and, if there is one, by line number [@focusfatura].

The lesson is one of humility. **The total proves that nothing came in or went out. It does not prove that it is in the right place.** The place is proved by asking whoever uses it.

## It matched, with how many cents to spare?
Usage data has six decimal places, and the invoice has two. The sum never matches to the last cent. The specification set a tolerance: the greater of 100 cents and $0.5\sqrt{n}$ cents, with $n$ rows [@focustolerancia]. The text says it comes from probability. Let us check which probability.

Suppose each row was rounded to the cent before adding, and that the errors are independent and spread evenly between minus half and plus half a cent. The deviation of each is $1/\sqrt{12} = 0.289$ of a cent. That of the sum is $0.289\sqrt{n}$. The tolerance, when the second part governs, is worth

$$ \frac{0.5\sqrt{n}}{\sqrt{n/12}} = \sqrt{3} = 1.73 \text{ deviations} $$

On a bell-shaped curve, 8.3% of cases go beyond that.

| Rows | Tolerance, in cents | Deviations | Correct invoice that fails |
|---|---|---|---|
| 100 | 100 | 34.6 | none |
| 10,000 | 100 | 3.5 | 0.05% |
| 40,000 | 100 | 1.7 | 8.3% |
| 1,000,000 | 500 | 1.7 | 8.3% |

Two readings, which are this lesson's. Under that assumption, above 40,000 rows, one *correct* invoice in every twelve falls outside the tolerance through rounding alone. And below that the floor of 100 cents is wide: a missing charge of 0.90 gets through. If the supplier keeps six places and rounds only the total, the honest difference never reaches one cent, and any larger amount deserves a question. The tolerance is a useful agreement. **Find out how your supplier rounds before treating it as proof.**

## Translating loses detail, even when the sum closes
If the supplier delivers only its own format, someone translates. Think of the translation as a function that takes native rows to rows in the standard. It can preserve every sum and still have no way back. That happens when two different native rows become equal rows: looking at the result, nobody can say which was which.

A made-up example. The third supplier's native file separates "read" and "off-peak read", with different prices. The translation takes both to "read". The total is right. Six months later someone asks how much it would cost to move a process to the night, and the answer was erased in the conversion.

The specification asks the generator to avoid this in two ways: carry the native values in custom columns, without rounding or trimming, and include a key linking each row to the original one [@focuscompleto]. Copy the idea in your translation. **Keep the native file, and its key in each row.** The cost is storage. The benefit is being able to redo the translation when it is wrong, and in some month it will be.

## The bill in dollars, paid in reais
Many Brazilian companies receive the bill in one currency and pay in another. The standard separates up to three currencies: that of the **price**, in which the item is listed; that of **billing**, in which the invoice is calculated; and that of **payment**, which has appeared in the table of invoice lines since 1.4 [@focusfatura]. Billed and effective come in the billing currency [@focusfaturado].

See what happens with a made-up month. In January, 1,000 dollars at 5.00 make 5,000 reais. In February usage fell, and there are 980 dollars at 5.30: 5,194 reais. Engineering cut 2% and the treasury paid 3.9% more. Both people are right once again, and the column that separates them is now the exchange rate.

To split the difference of 194, freeze one thing at a time. Usage, at the old rate, gave $-20 \times 5.00 = -100$. The exchange rate, on the new usage, gave $980 \times 0.30 = 294$. They add up to 194. Freezing in the other order changes each part a little; choose an order and keep it. The method with no remainder, using logarithms, is in [aula:finops].

The rule for the dashboard: **follow usage in the billing currency and the budget in the payment currency**. A chart in reais, on its own, praises or blames engineering for the currency market. The accounting and tax treatment of the transfer is a conversation for the company's accountants.

## Lines 4 and 5: February may change in May
February's rows look closed. In May, the supplier finds that it forgot 20 of usage. Where does it go? When the billing month has already closed, the correction goes into an open month, with the `ChargeClass` column equal to `Correction`, and the **usage period** is still February [@focuscorrecao; @focusclasse].

| Report grouped by | February | May |
|---|---|---|
| billing month | does not change | gains 20 |
| usage month | goes from 150 to 170 | does not change |

It is the pair "as it was" and "as it is" from the lesson on owners, in [aula:alocar]. Choose one grouping, write it in the report and give notice when an old number changes.

There is a danger in the plumbing. The specification recognises three styles of delivery: **replace** the whole file, **append** only the difference, or **reverse and post again** [@focuscorrecao]. If the supplier replaces and your routine appends, a month of 500 corrected to 520 becomes 1,020. If the supplier appends and your routine replaces, the month becomes 20. Both mistakes come from a perfect file. Before the first load, ask in writing for the style of each table. The supplier is obliged to document it.

## Reread the last few weeks, and show what changed
February can change in May, and last week changes more often still. AWS documentation says that the cost report is updated at least once a day until it is finalised, that different services deliver usage at different times, and that even after it is finalised the month may be updated with refunds, credits or support fees [@awsrelatorio]. This is one provider's rule, read on 30 December 2026.

Whoever loads each day only once keeps its first version for ever. The author's practice is different: each run **rereads a few weeks**, replaces the values and notes what changed. The size of the window comes from your own history. If the oldest of the recent corrections was 40 days old, rereading 14 does not solve it. Whatever arrives older than the window comes in through a requested reload, which is the subject of [aula:backfill].

Rereading without saying so creates another problem. Nara closed March's presentation at 1,400 and, on Friday, the dashboard shows 1,370. "Somebody touched my number." Nobody did: a credit arrived. The line that prevents the quarrel sits at the top of the dashboard: "since the last reading, March changed by −30, from a Cloud A credit". For Nara, who needs a value that does not move, the version from closing day is kept, with its date. There are two numbers for March, and both have a name.

## The same word read twice: the case of language models
AI services charge by piece of processed text, the token. When a passage repeats, many charge less for the part already stored. The total of a made-up request: 1,000 thousand input tokens, of which 400 thousand came from what was stored.

There were two ways to write this in rows. In the first, one row carries the 1,000 and another the 400, and whoever wants the new tokens subtracts: 600. In the second, one carries 600 and the other 400, and whoever wants the total adds. Version 1.5 fixed the second: the consumed quantity cannot include tokens already counted in another row. The changelog warns that queries that subtract would subtract twice [@focusmudancas].

Apply the old query to the new data: $600 - 400 = 200$. The number is plausible, smaller than last month's, and wrong. It is the kind of change that only a side-by-side test catches.

## What the smallest row does not know
Each row sums up many uses in a period. The row for an hour of compute does not say which book was being processed. A paper from November 2026, not peer reviewed, gives shape to that intuition. Billing data joins many calls into one row, using only what the supplier can see. The link between a call and the customer's request is lost at that step, and cannot be recovered from the bill [@acharya2026f, p. 3].

Version 1.5 brought the target closer. It has columns to say *who* requested the usage, a person or a program [@focusmudancas]. The author notes that knowing the agent is not yet knowing the transaction, because one agent serves thousands [@acharya2026f, p. 3-4].

When someone asks for "the cost per order, straight from the bill", the answer is an architecture, not a query. Two records are needed: that of the charge and that of the usage measured inside the system, joined by a key that you create.

# quebre
## A score of 94% that does not say whether your invoice closes
Suppliers publish how far they follow the standard. It is a good and rare practice, and it deserves a careful reading. Microsoft published, dated February 2026, a score of 94% for its export in the 1.2 preview. The document warns that there is no official measure of conformance and explains the sum: requirements met count one, those partly met count half [@msrelatorio].

Redo the sum with the published table:

| Type of requirement | Met | Partly | Not met |
|---|---|---|---|
| `MUST`, mandatory | 325 | 16 | 8 |
| `SHOULD`, recommended | 28 | 5 | 1 |
| `RECOMMENDED`, suggested | 3 | 0 | 4 |
| `MAY`, permitted | 24 | 0 | 0 |

There are 414 applicable requirements. The score is $(380 + 0.5 \times 21)/414 = 94.3\%$. With the mandatory ones alone, and demanding full compliance, it is $325/349 = 93.1\%$. The alternative sums are this lesson's. The numbers stay close, and the problem lies elsewhere.

The problem is that **every requirement weighs the same**. Using a capital letter in the column name is worth one point. The invoice number is worth one point. In the summary of gaps for the same export, the invoice number appears as unavailable for one type of contract, and the "what to do" column says "none" [@msresumo]. For someone who needs to link usage and invoice, that absence defeats the purpose. For someone who wants to see spending by service, it makes no difference. The same document records a list cost of zero for certain reservation usage, and that ruins the savings sum in the previous section.

AWS publishes its list as columns that may come empty when they should not. One of the entries is of another kind. The consumed quantity carries the quantity **charged**, which includes minimums: a query that read 1 MB and has a minimum of 10 appears as 10 [@awslacunas]. The column is filled in, in the right type, and answers a different question. Whoever calculates waste from it will not find any.

What to do: **bring the list of gaps to your list of questions**. Write down the five decisions the report supports. Next to them, the columns each one depends on. Cross out those the supplier does not deliver. The score that matters is the fraction of decisions still standing.

## Two files in line with the standard that do not fit together
Research on standards has known this mismatch for a long time. Tineke Egyedi, of Delft University of Technology, studied in 2007 why products that follow the same standard fail to work together. From an institutional analysis, three cases and a debate between experts, she concluded that many causes arise while the standard itself is being written, and that separating "writing" from "implementing" makes little sense when the aim is for things to talk to each other [@egyedi2007].

The source of each mismatch in FOCUS can be pointed out. The classification is this lesson's.

| Source | Example | Who fixes it |
|---|---|---|
| permitted option | one supplier treats each price tier as an item, another uses the same code | the specification; 1.5 now requires one code per tier |
| different version | `PublisherName` in one file, missing from the other | your translation, with a date |
| extra column | each one creates `x_` something for the same concept | the committee, if many ask |
| declared gap | list cost of zero for reservations | the supplier |
| borderline category | is a database with search "database" or "artificial intelligence"? | your own agreement, in writing |

The second row has a parallel in economics: a standard that changes creates, in miniature, the problem it was solving. The third has data from another field.

## The version change that altered the past
The team at Tide receives a notice: Cloud A will move from 1.2 to a newer version. It looks like a change of plumbing. Three kinds of change arrive together, and each calls for its own care.

**A column that disappears.** A query breaks, and breaks loudly: an error appears, and someone fixes it. It is the least dangerous kind.

**A value that is split.** Version 1.5 separated "Bare Metal" from "Virtual Machines" in the compute subcategory [@focusmudancas]. The query for virtual machines still works and returns less. The chart falls, and someone celebrates.

**A definition that changes.** The new wording of list cost and contracted cost separates negotiated price from commitment programme [@focusmudancas]. No name changed, no error appears, and the calculated saving may be different.

The second and third kinds are silent. The defence is to run both versions **side by side for two months** and compare the totals by supplier, by service and by category. Every difference gets a written explanation or blocks the change. Keep the old files: without them, nobody can redo the comparison. And put a vertical line on the chart, in the month of the change, with the version number. Whoever opens the dashboard a year from now was not in the meeting.

## When everyone invents their own column
FOCUS accepts custom columns, as long as they start with `x_` [@focusvisao]. It goes further: it *obliges* the supplier to include the native columns that the standard does not cover, except for exclusions justified in public [@focuscompleto]. The argument is good. Without them, the team would need the old file and the new one would become double work.

The risk shows in XBRL, which also lets a company create a label when it cannot find its own on the list. A literature review reports what Debreceny and colleagues found in filings from 2009 and 2010: **40% of the extensions were unnecessary**, because an equivalent element was already on the official list [@ravula2021, p. 6]. New labels for old concepts break the comparison without anyone lying.

Count your `x_` columns every quarter. A custom column used in a board report is a candidate for a formal request to the supplier or to the project. One that nobody looks up can go.

And the tools that promise to map everything by themselves? The field has been studied for decades under the name of schema matching. Bernstein, Madhavan and Rahm, ten years after the paper that organised the subject, wrote that even the best algorithms make many mistakes, especially when no person is reviewing [@bernstein2011, p. 697]. The sentence is from 2011, and language models have changed the tools. The way to protect yourself remains: treat the suggested mapping as a draft and make it pass the rules.

## Those with no standard paid in the dark
There is a picture of the world without a common format, made by auditors. In 2023, the audit office of the US Congress asked the Department of Defense how much it spent on taking data out of the cloud. The department used several suppliers and had tools tied to each contract. Officials explained that comparing the fees was difficult because **each supplier labelled them differently**. The Army arrived at an amount it called a best guess [@gao2023focus, p. 14-15].

The spending measured where there was a measure was small, about 1% of cloud fees. The case does not prove a loss. It proves that a one-line question, asked by someone who can demand an answer, went without one in one of the largest organisations in the world. The report predates version 1.0 of FOCUS, and does not assess whether the standard would solve it: a go-between that delivers the amount already added up, like the one serving the Air Force, would still hide the detail.

## Does better data change any decision?
Here enthusiasm needs a brake. There is evidence on both sides, all of it from neighbouring fields.

::: debate A mandatory format changes the world
In Peru, electronic invoicing was required in waves, which allows a comparison. Bellon and colleagues estimated that declared sales, purchases and value added rose by more than 5% in the first year, with the effect concentrated in small firms and in sectors with more non-compliance [@bellon2019]. In Brazil, a dissertation from the Federal University of Rio Grande, with state data from 2008 to 2016, associated electronic invoices with an average rise of 9.05% in state sales tax revenue [@conceicao2019].
:::

::: debate Errors in the format change little
Travis Foshag, in a 2025 doctoral thesis at the University of Tennessee, looked for the harm done by XBRL errors in the capital market. He found no rise in information asymmetry and no worsening of price formation for filings with errors. The explanation he supports: the errors flagged by the rules are weakly linked to a loss of precision in what matters to investors [@foshag2025].
:::

The two results can live together. With invoices, the gain comes from a third party with power, the tax authority, which cross-checks the data and collects. In the thesis, the errors counted by rule were not the errors that mattered. For FinOps the translation is a hypothesis: the format pays off when someone with authority **uses the cross-check**, and a list of format faults measures risk poorly. In the Peruvian case, the authors themselves record that the revenue gain was held back by failures in the refund of the tax. Good data does not repair the rest of the process.

## Why a supplier would adopt it
A supplier that makes comparison less work helps the customer to leave. Why would it do so? Van de Kaa reviewed 22 empirical studies on the adoption of standards by companies. Among those that measured compatibility standards with statistics, **coercive pressure**, from a strong customer, a partner or a rule, appeared as a significant determinant in five. The network effect, the favourite of economic theory, in one [@vandekaa2023, p. 5]. These are few studies, from varied sectors, and counting significant results is a rough way to summarise. The direction is clear enough to act on: **ask in writing**. Put in the contract the version, the deadline for following the next one and the list of gaps.

The imbalance of information has two sides. A doctoral thesis from the Federal University of Campina Grande described, in 2015, the position of whoever contracts cloud: the supplier measures, calculates and issues the bill, and the customer who notices a failure has no clear means of proving it and contesting the charge [@dantas2015, p. 4-5]. The common format improves the reading of the bill. **The measuring still belongs to whoever charges.** For the large items, keep a measure of your own, even a rough one.

## Who loses
**Whoever buys from a small supplier.** A niche service delivers one PDF a month. The team that uses it looks disorganised on the dashboard, and the fault lies with the source.

**Whoever does the plumbing.** With each version, someone reviews queries, tests and gives notice. That work does not show up as a delivery. Put it in the plan, with a name and hours.

**Whoever appears in the data without knowing it.** Version 1.5 can say which person or credential requested each use. The specification itself warns that the dataset may carry personal data, in the columns about who requested and in the tags, and that complying with the law is up to the organisation that uses it [@focuscostusage]. Comparing people by AI spending is a new use for data collected to check a bill. Restrict the column before anyone has the idea. The precautions are in [aula:dadospessoastime].

**Whoever is not at the table.** The text prefers to align with what most of the large generators already deliver [@focusvisao]. That is sensible, because it speeds up adoption. It also means that less common ways of charging come in later. The project takes contributions in public. The chair exists, and someone needs the time to sit in it.

## What the evidence supports today
| Claim | What exists | Confidence |
|---|---|---|
| a mandatory format comes out with many errors at first | 400 large companies, first round of XBRL | high in the case, medium by analogy |
| following the standard does not guarantee that data fit together | case study and gaps published by suppliers | high |
| varied labels prevent answers to plain questions | one government audit | medium |
| requiring the standard speeds up adoption | review with few quantitative studies | medium |
| FOCUS reduces the teams' work | a claim by the project and by suppliers; we found no independent measurement in this search | low |
| FOCUS reduces spending | we found no study in this search | none |

# agora
## Twelve questions before trusting a new file
One person answers them in an afternoon, with the file and the supplier's documentation at hand. The middle column was filled in for Tide's Cloud A, with made-up data.

| Question | Tide | If the answer is bad |
|---|---|---|
| Which version arrives? | 1.2 | write it in the report's title |
| Where is the list of gaps? | public page, read on 28/12 | ask; without it, test everything |
| How many rows per month? | 38,000 | above 40,000, agree the tolerance |
| How are corrections made: replace, append or reverse? | replace | adjust the load before the first one |
| When does the month close? | on the 5th | nothing is final before that |
| Does the billed total match the invoice? | difference of 0.31 | stop until it is explained |
| Is tax in the usage or only on the invoice? | only on the invoice | compare without tax |
| Does the bridge match the commitment balance? | 1,100 | a row is missing or extra |
| Is there a covering purchase with no covered usage? | yes, Service C | ask for the other file |
| How much `Unused` is there? | 30 in August | take it to whoever signed the commitment |
| Which `x_` columns do we use? | two | record what they mean |
| Is there data about people? | no | restrict access |

The seventh question exists because of a rough edge in the text itself. The billed column asks for the sum of usage to match the payable amount [@focusfaturado]. The comparison with the invoice lines leaves tax out of the requirement [@focusfaturanota]. In practice, suppliers tend to put tax on the invoice and not in the usage. Find out how yours does it.

**When not to use it.** With one supplier, a report that works and no new question, converting is a cost. If the doubt is about a single service, the native file has more detail. And if the contract ends in two months, spend the energy on leaving.

## January's month end, in six steps
Bianca closes Tide's month on one sheet. The numbers are still those of the lesson, with made-up tax and cents.

| Step | What she does | Result |
|---|---|---|
| 1 | checks whether the billing month is closed | yes, on the 5th |
| 2 | adds up billed for the usage file, without tax | 1,250.31 |
| 3 | adds up the invoice lines, without tax | 1,250.00 |
| 4 | compares the difference with the tolerance | 0.31, below 1.00 |
| 5 | adds the tax on the invoice and checks the amount to pay | 125.00 and 1,375.00 |
| 6 | works out effective and writes the bridge | 150; the difference of 1,100 is the commitment still to be used |

Steps 2 to 5 serve Nara. Step 6 serves Téo and Olívia. The order matters: effective cost can be trusted only after billed, in the same file, has matched something from outside. A handsome effective cost on top of an incomplete file is the hardest mistake to find, because no invoice contradicts it.

If step 4 fails, look in this order: repeated rows from the last load, a correction to a closed month, a currency mixed in, a type of charge your query forgot. Each is tested with one query. The order is this lesson's suggestion, not the result of a study.

## Why the bill went up: four parts and a list beside them
The columns allow more than adding up. They let you split the difference between two months into parts that close.

A year later, Maré has grown. Effective cost went from 1,500 in April to 1,830 in May. The numbers are invented.

| Item | April | May |
|---|---|---|
| Compute | 1,000 hours at 1.00 = 1,000 | 1,200 hours at 1.10 = 1,320 |
| Files | 440 | 440 |
| Old search service | 60 | gone |
| New search service | did not exist | 70 |

The rise of 330 splits like this: **price**, $0.10 \times 1{,}000 = 100$; **quantity**, $200 \times 1.10 = 220$; **new item**, 70; **item that disappeared**, −60. The sum is $100 + 220 + 70 - 60 = 330$. Nothing is left over. There is a hidden convention: the 200 extra hours also cost the extra 0.10, and those 20 could go to price. Pick a side, write down which, and do not change it the following month.

The choice of columns decides the sum. `ServiceName` and the charge category separate what counts as an item. The price comes from cost divided by consumed quantity, in the same unit. If the new version split one category into two, you will see an "item that disappeared" and a "new item" that are the same thing under another name.

### "It was Téo's search"
Téo's team released the new search on 8 May. The curve rises in the same week. Nara opens the meeting with the two things on a single slide, and the sentence comes ready made: "the search cost us 330".

Nara is right to look for a cause, because she has to explain the overrun on Thursday. Téo is right to defend himself: last year he rolled back a good release over a coincidence like this one. What neither of them says is that the contract renewal, which raised the price, was signed by Nara's area.

Bianca shows the table. Swapping the search cost 10, net: 70 minus 60. That leaves 220 of quantity, and the decomposition does not say **why** there were more hours. It points to where to ask. Beside the table sits another part, headed "in the same week":

- new search released, on the 8th;
- new compute price, since the 1st;
- 9 thousand old covers converted to a new format, from the 6th to the 15th.

The author's practice keeps the two firmly apart: **the cause in money is calculated; the coincidence is listed**, and a person says whether it explains anything. Bianca asks production. Converting the covers used about 190 of the 200 hours. Nobody had mentioned it, because nobody knew that it showed up in a bill.

| Path | Gains | Loses |
|---|---|---|
| Roll the search back | An answer for Thursday | June's bill stays high for another reason, and the team hides the next release |
| Wait for the end of the investigation | More certainty | Nara gets to Thursday with nothing |
| Take the four parts, the list and what is still to be confirmed | An explanation that closes, with the doubt stated | A sheet that is harder to read than a culprit |

They went with the third. Olívia asks who approved the conversion. Bianca answers with the useful part: "it finished on the 15th; June should come back to about 1,600. I propose that large jobs go on the list before they start". What a coincidence allows you to conclude, and what it does not, is in [aula:causa].

::: exercicio Four parts and a suspect
A club's water bill went from 800, with 400 m³ at 2.00, to 990, with 450 m³ at 2.20. In the same week, the gardener changed. Split the difference, say how much the change could explain at most, and write the sentence for the meeting.
:::
::: solucao
Price: $0.20 \times 400 = 80$. Quantity: $50 \times 2.20 = 110$. Sum: 190. The gardener does not change the tariff, and so cannot explain more than 110. The sentence: "of the 190, 80 came from the tariff. The other 110 are 50 extra m³, and we do not know yet where from. In the same week the person looking after the garden changed. What else happened in those days? While we ask, let us read the garden meter for seven days".

**Marking, from 0 to 5.** The parts close at 190 (2). Limits what the coincidence could explain (1). The sentence points to no culprit (1). Proposes a short measurement (1).
:::

**One step up.** A principal makes sure that the decomposition comes ready from the same place every month, before anyone has a suspect. A director notices that the price signed by finance was the last thing to enter the room. Whoever presents the numbers chooses the order in which causes appear, and she asks for her own area to come first.

## A core of twelve columns to start with
Nobody needs all 69 for the first meeting. The choice below is this lesson's, and answers the questions of Nara, Téo and Olívia.

| Column | What for |
|---|---|
| `BillingPeriodStart` | group by billing |
| `ChargePeriodStart` | group by usage |
| `ServiceProviderName` | who provides it |
| `InvoiceIssuerName` | who charges |
| `InvoiceId` | link to the invoice, when it comes |
| `ServiceName` | what it is |
| `ChargeCategory` | separate usage, purchase, tax, credit and adjustment |
| `CommitmentDiscountStatus` | find the unused part |
| `BilledCost` | cash |
| `EffectiveCost` | cost of the period |
| `BillingCurrency` | never add up different currencies |
| `Tags` | whose it is |

List cost comes in on the day someone asks about savings. Before that it invites wrong sums. If the version that arrives is 1.2, use the two old supplier columns in place of the third and note the swap.

## A request a supplier can answer
"Hello. We use your export to check the invoice and to divide cost between areas. We need four answers by the 20th, because the renewal is decided on the 30th.
Which version of FOCUS does the export follow, and how long do you take to follow a new version?
Where is the list of requirements you do not meet published?
Does the invoice number come in every row? If not, in which rows is it missing?
When a closed month is corrected, do you replace the file or send the difference?"

The text works because it states the use, the deadline and the consequence. The art of asking is in [aula:pedido].

## The same row in four mouths
The dialogue is made up. The row is that of the purchase: billed 1,200, effective 0.

**Accounts payable:** "Due on the 30th. It matches the invoice, and I pay."
**Téo, engineering:** "Zero. I use nothing on this row."
**Accounting:** "It is a service paid in advance. I will recognise a hundred a month."
**Bianca:** "All three readings are right. I only need the dashboard to say which of them it is showing."

## Exercises, from basic to qualifying
::: exercicio 1. Which column, which rows?
State the column and the selection: (a) how much to set aside to pay in March; (b) how much it cost to keep the site running in March; (c) how much of the commitment was lost in the quarter; (d) the contract discount, leaving commitments out.
:::
::: solucao
(a) Billed, every row of the billing month, with tax, or the invoice total. (b) Effective, rows of the March usage period with the site's tag. (c) Effective of the usage rows marked `Unused`. (d) List cost against contracted cost, on usage rows. Contracted carries the negotiated price, before commitments.
:::

::: exercicio 2. Write the bridge
In March, a school paid 2,400 upfront for twelve months. The rest of the usage costs 80 a month and is charged in the same month. (a) Billed and effective for March. (b) The accumulated difference at the end of July. (c) The bridge sentence for the board in March.
:::
::: solucao
(a) Billed: $2400 + 80 = 2480$. Effective: $200 + 80 = 280$.
(b) Five months have passed, from March to July. What remains is $2400 - 5 \times 200 = 1400$.
(c) "March cost 280. The invoice was for 2,480 because it includes 2,400 paid for a year; 2,200 is still to be used by February."
:::

::: exercicio 3. The saving that became a loss
A commitment costs 1,000 a month. The covered usage would have cost 1,150 at list price. Usage falls by 20% and the commitment stays the same. What was the saving and what did it become?
:::
::: solucao
Before: $(1150 - 1000)/1150 = 13.0\%$. The covered usage falls to 920 at list price. Now: $(920 - 1000)/920 = -8.7\%$. The company pays more than it would without a commitment.
Whoever calculates with the effective cost of what was used sees something else. The used part receives 80% of the commitment, 800, against 920 at list price: a saving of 13.0%, as before. The number that stands still is the sign that the unused part was left out.
:::

::: exercicio 4. Fail it or not?
The invoice has 90,000 rows of usage. The difference between usage and invoice is 1.70. The supplier confirms that it rounds row by row. (a) What is the tolerance? (b) What is the chance of a difference like this, or larger, with everything right? (c) What do you do?
:::
::: solucao
(a) $0.5\sqrt{90000} = 150$ cents, or 1.50. The difference of 1.70 is above it.
(b) The deviation is $\sqrt{90000/12} = 86.6$ cents. The difference is $170/86.6 = 1.96$ deviations, and the chance is 5%.
(c) One time in twenty this happens with no fault. Do not hold up the payment for 1.70. Make a note and watch the next months: three differences in a row in the same direction point to cutting decimals instead of rounding them, and that is a systematic error.
:::

::: exercicio 5. When the balance goes negative
A commitment of amount $P$ is charged in instalments $b_1, \dots, b_n$ and recognised in $r_1, \dots, r_n$, with both sums equal to $P$. Prove that the accumulated difference $D_t$ is never negative if, and only if, at every moment the total charged is at least the total recognised. Give a real case where this fails and say what $D_t$ means there.
:::
::: solucao
The purchase rows have billed $b_t$ and effective zero; the covered ones, billed zero and effective $r_t$. So $D_t = \sum_{s\le t} b_s - \sum_{s \le t} r_s$. By definition, $D_t \ge 0$ for every $t$ is equivalent to $\sum_{s\le t} b_s \ge \sum_{s\le t} r_s$ for every $t$. At $t = n$ the sums are equal, and $D_n = 0$.
It fails when charging happens at month end. The usage takes place from the 1st to the 30th and the instalment is charged in the following month. During the month, $D_t < 0$: the company has consumed and not yet paid. It is a debt to the supplier, not an error.
:::

::: exercicio 6. Qualifying exam: the Araucária health cooperative
Fictional data, in conflict on purpose. There are four suppliers. The largest, with 55% of the spending, delivers version 1.2, with a conformance score of 94% and no invoice number for your type of contract. The second, with 30%, delivers 1.0. The third, 10%, has only its own file. The fourth, 5%, sends a PDF. The finance director wants "a single dashboard by March". The accountant says effective cost cannot go on the balance sheet. The team has one and a half people. A consultant proposes converting everything to 1.5 in-house. The renewal with the second supplier is in April. Write the recommendation on one page.
:::
::: solucao
**What the data say.** Two suppliers cover 85% of the spending in a similar format. Version 1.0 is a reasonable subset for both. The score of 94% does not help: the column that would link usage and invoice is missing at the larger of them. Converting to 1.5 creates columns that no source fills. The accountant and the director are talking about different things, and both are right.

**Defensible answer A: a dashboard with two levels.** The two largest in a common core of ten to twelve columns, in the lower version that both deliver. The third translated by a small table. The fourth typed in every month, with total and date. At the top: "effective cost, for management; this is not the accounting result". It delivers in March and fits the team.

**Defensible answer B: use the renewal first.** Tell the director that March will have the 55% and that the rest depends on April. Put the version, the deadline and the gaps in the second supplier's contract. In favour: work done by the supplier does not have to be maintained in-house. Against: March is incomplete and the promise may not be kept.

**What decides.** Which decision will be taken in March with the dashboard. If it is to cut spending, the two largest are enough. If it is to account for the total, the fourth supplier has to appear, even if in a single row.

| Criterion | Points |
|---|---|
| chooses the version by what arrives, not by what is newest | 2 |
| treats the missing invoice number as a decision problem, despite the 94% | 2 |
| separates management cost and accounting result on the dashboard itself | 2 |
| uses the April renewal | 1 |
| sizes the work for one and a half people | 1 |
| does not hide the 5% | 1 |
| says what would change their mind | 1 |

Points are lost for promising a complete single dashboard in March without saying what will be left out.
:::

## A research project that fits in one semester
**Question.** Does an export's conformance score predict how long a team takes to close the month with it?

**Method.** Gather 15 to 20 teams that use different exports. Run the same public rules over one month from each and calculate two scores: one that weighs every rule the same and one that weighs only the columns used at month end.

**Data.** Hours until the check closes, recorded during the month, and the number of manual corrections. The files stay with each team. Only the counts leave.

**Analysis.** Compare the order of the teams under the two scores with their order by time. With twenty cases, use rank correlation and show the interval, which will be wide.

**Threats to validity.** An experienced team closes quickly with bad data. The size of the bill affects everything. Those who agree to take part tend to be better organised.

**What would change the conclusion.** If the plain score predicts as well as the weighted one, this lesson's criticism of the 94% score loses strength.

**Ethics.** A bill reveals the business. Agree in writing what leaves the company, and remove columns about people before running anything.

# lembrar
## The debate: does the standard free the buyer or organise the seller?
::: debate It frees the buyer
With the same form for everyone, changing supplier no longer requires rewriting the reports. The small team gains what only the large one could afford. Published gaps become a negotiating argument.
:::

::: debate It organises the seller
The price, the data that is held and the team's knowledge stay where they were. Reports were the smallest cost of leaving. A common format also helps the supplier, which sells tools on top of it and writes part of the rules.
:::

This lesson's position: FOCUS lowers the cost of **understanding** and barely touches the cost of **leaving**. Both are useful and neither replaces the other. The size of the second is in [aula:lockin].

## What is still not known
::: aberto How much work does the common format save?
**Why it is open.** The project states the gain as an aim. Recent papers on AI agents for FinOps, not yet peer reviewed, still describe different formats and taxonomies as the basic challenge [@vo2025, p. 1]. We found no before-and-after measurement.
**How to investigate.** Record month-end hours in teams that migrate on different dates.
**Threat.** Teams that migrate tend to reorganise the process at the same time.
**What would change the conclusion.** An equal gain in teams that only reorganised the process would give the credit to the tidying up.
:::

::: aberto How should conformance be measured by use?
**Why it is open.** Microsoft records that there is no official measure [@msrelatorio], and the existing score weighs everything the same.
**How to investigate.** Link each requirement to the questions that depend on it and calculate the fraction of questions that survives the gaps.
**Threat.** One researcher's list of questions reflects the companies they know.
**What would change the conclusion.** If the two scores rank the suppliers in the same way, the plain one is enough.
:::

::: aberto Will the standard reach the transaction?
**Why it is open.** The paper on two ledgers proposes publishing the data of each call in the FOCUS format itself, with `x_` columns, and tests the idea in simulation [@acharya2026f, p. 1-2].
**How to investigate.** Apply it to a real process, with the total checked against the bill.
**Threat.** The volume of rows may cost more than the information is worth.
**What would change the conclusion.** A large share of spending with no link to any request would show that the target is wrong.
:::

## Four ideas to take away
**Right column, right rows.** The standard takes care of the first. The second is yours, and there a saving of 27% turns into 58%.

**The gap has a name.** Between billed and effective lives the service already paid for and not yet used. Check it every month.

**Matching the total proves little.** It proves that nothing went missing. For the right place, ask whoever uses it.

**Read the gaps before the score.** One missing column can bring down your decision inside a 94% file.
