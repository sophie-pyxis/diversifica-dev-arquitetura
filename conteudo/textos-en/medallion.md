# ideia
## A layer is a promise that can be tested
The short part says that each layer makes a promise. It does not say what counts as one. "Good-quality data" does not count, because nobody can show you a table that breaks it. "No `id` appears twice" does: either it is true, or someone finds the repeated `id`.

::: definicao Layer and layer contract
The **contract** of a layer is a set of five answers: what may come in; which conditions every row and every table satisfy (the **invariant**); what each row stands for; who may read it; how long the data stays and who erases it. A table **belongs** to the layer when it satisfies the contract, whatever the schema it was written to is called.
:::

The second sentence of the definition changes practice the most. A table called `silver.sales` that has never been tested against the invariant has the layer's name and nothing else. The name is a label; the contract is a property. This reading is the lesson's own: vendor documentation describes what each layer typically holds, but does not treat it as a condition to verify.

For the shop's sales, the contract fits in one table:

| Question | Bronze | Silver | Gold |
|---|---|---|---|
| What comes in | anything the source sends | rows from bronze | rows from silver |
| Invariant | same as received, with time and source | unique `id`, whole-number `amount`, standard shop name | total agrees with silver |
| One row is | a delivery | a sale | a shop |
| Who reads it | whoever maintains the load | analysts and other tables | the finance dashboard |
| Kept for | set by purpose | as long as the sale | rebuilt every day |

Look at the third row. Bronze counts **deliveries**, and silver counts **sales**. Whoever adds up bronze is not wrong for lack of cleaning; they are adding up something else. It is the subject of [aula:grao] seen from another angle: moving to another layer often changes what a row stands for.

## The word is new, the division is old
Keeping arriving data apart from integrated data and from ready data was warehouse practice long before the lakehouse. The reference architecture of a warehouse already has a staging area, an integrated core and departmental extracts [@schneider2024plataformas, p. 2 of the PDF]. What the data lake changed was the fate of the raw data. In the classic warehouse, staging was a corridor. In the lake, raw data stays.

Keeping everything untreated did not work either. In 2015 Terrizzano and colleagues, at IBM, argued that a lake of raw data alone brings no agility: the work of preparing it is postponed, sometimes to a time far removed from when the data was obtained, and whoever received it no longer remembers the context [@terrizzano2015, p. 2 of the PDF]. The answer in the literature was to keep intermediate stages too, so that the same preparation is not repeated for each use [@giebler2020, p. 2 of the PDF]. Those stages have gone by several names:

- **Ponds**, proposed by Inmon: five separate areas, with each piece of data in only one at a time. When the data moves on, the original is lost [@giebler2020, p. 4 of the PDF].
- **Zones**: data is copied from one area to the next, or seen through a stored query, and the raw data remains [@giebler2020, p. 4 of the PDF].
- **Medallion**: three zones named after medals, in the documentation of Databricks and Microsoft [@databricksmedallion; @fabricmedallion].

A 2023 survey of data lakes recognises those same two families, ponds and zones [@hai2023, p. 4]. In that classification, the medallion is a zone model with three of them.

## Authors disagree on how many zones there are, and on what each one allows
In 2020 Giebler and colleagues compared five zone models with needs drawn from four real uses in a large manufacturer: finance, quality, manufacturing and customer service. There were seven functional needs, such as clean data, integrated data, governed data and the chance to write results back. Each was met by at least one model, and no model met them all. None of the five came with an assessment of its own [@giebler2020, p. 4-5 of the PDF].

The authors then proposed the **zone reference model**, with six: landing, raw, harmonised, distilled, explorative and delivery. Any of them may be left out except raw [@giebler2020, p. 6 of the PDF]. Compare them with the three medals (the mapping is ours, not the authors'):

| Zone | Closest layer | What is lost by merging |
|---|---|---|
| Landing | none, or bronze | the buffer for bursts |
| Raw | bronze | nothing |
| Harmonised | silver | nothing |
| Distilled | silver or gold | the border between what fits everyone and what fits some |
| Explorative | none | a place with a short life and few rules for trying things out |
| Delivery | gold | nothing |

```svg alt="Six zones from top to bottom: landing, raw, harmonised, distilled, explorative and delivery. Bars beside them show bronze on the first two, silver on harmonised and part of distilled, gold on the rest of distilled and on delivery. Explorative has no layer. A dashed line runs between harmonised and distilled" legenda="Start with the dashed line. Above it, the data still fits any use; below it, it has been shaped for some. The three medals do not mark that line. The mapping between the two models is made by this lesson."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="20" y="20" width="150" height="32" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="95.0" y="41.0" fill="#e6edf3" font-size="15" text-anchor="middle">Landing</text><rect x="20" y="62" width="150" height="32" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="95.0" y="83.0" fill="#e6edf3" font-size="15" text-anchor="middle">Raw</text><rect x="20" y="104" width="150" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="95.0" y="125.0" fill="#e6edf3" font-size="15" text-anchor="middle">Harmonised</text><rect x="20" y="146" width="150" height="32" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="95.0" y="167.0" fill="#e6edf3" font-size="15" text-anchor="middle">Distilled</text><rect x="20" y="188" width="150" height="32" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="95.0" y="209.0" fill="#e6edf3" font-size="15" text-anchor="middle">Explorative</text><rect x="20" y="230" width="150" height="32" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="95.0" y="251.0" fill="#e6edf3" font-size="15" text-anchor="middle">Delivery</text><rect x="188" y="20" width="12" height="74" rx="4" fill="#fb8b8b"/><text x="210" y="62.0" fill="#fb8b8b" font-size="16" text-anchor="start" font-weight="700">Bronze</text><rect x="188" y="104" width="12" height="46" rx="4" fill="#6aaeff"/><text x="210" y="132.0" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">Silver</text><rect x="188" y="150" width="12" height="28" rx="4" fill="#facc15"/><rect x="188" y="230" width="12" height="32" rx="4" fill="#facc15"/><text x="210" y="251.0" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">Gold</text><text x="210" y="170" fill="#facc15" font-size="15" text-anchor="start">part of each</text><text x="210" y="209" fill="#c084fc" font-size="15" text-anchor="start">no layer</text><path d="M12 141H388" stroke="#e6edf3" stroke-width="2" stroke-dasharray="6 5"/><text x="388" y="112" fill="#a9b7c6" font-size="15" text-anchor="end">fits</text><text x="388" y="133" fill="#a9b7c6" font-size="15" text-anchor="end">any use</text><text x="388" y="235" fill="#a9b7c6" font-size="15" text-anchor="end">shaped for</text><text x="388" y="256" fill="#a9b7c6" font-size="15" text-anchor="end">some uses</text></svg>
```

The dashed line is that work's most useful gift to anyone using a medallion. The zones above it are **use-case independent** and preserve the original information; those below are **use-case dependent** and accept losing information to serve one group better [@giebler2020, p. 6 of the PDF]. In the authors' prototype, the per-minute average of a sensor's readings falls below the line: it is useful, but no longer serves anyone who needs each reading [@giebler2020, p. 10 of the PDF].

Other disagreements also change a design:

| Issue | One position | Another position |
|---|---|---|
| Do analysts read bronze? | no, it feeds silver [@databricksmedallion] | data scientists may read the raw zone [@giebler2020, p. 7-8 of the PDF] |
| Is bronze a copy? | yes, appended little by little [@databricksmedallion] | not always: a shortcut to the source avoids copying [@fabricmedallion] |
| Is bronze immutable? | yes: it is kept as it arrived, unchanged [@fabricmedallion] | no: volume and law force changes and deletions [@giebler2020, p. 6-7 of the PDF] |
| Does silver have a set model? | modelling commonly starts there [@databricksmedallion] | yes, one standard, such as dimensional or Data Vault [@giebler2020, p. 8 of the PDF] |

The shortcut deserves attention. If bronze points to the source's file instead of copying it, it stops being evidence of what arrived: the source changes, and "bronze" changes with it. The shortcut saves space and gives up the layer's main promise. It suits a source that already keeps its own history.

## Five things the layer is confused with
**With the environment.** Development, test and production separate versions of the program. Bronze, silver and gold separate states of the data. There is a bronze in every environment.

**With the data model.** Saying "gold" does not say whether the table is a star, a wide table or a cube. The case study by Schneider and colleagues in a manufacturer found zones working well with informal modelling, done case by case and denormalised on purpose [@schneider2024caso, p. 5 of the PDF]. Fischer's master's thesis uses Data Vault in silver and a star in gold [@fischer2025, p. 85]. Both use layers; the model is another decision, covered in [aula:tresmod].

**With secrecy.** Bronze does not mean "secret", nor gold "cleared". The reference model puts a protected part **inside each zone**, and personal data travels from protected part to protected part until it is desensitised [@giebler2020, p. 6-7 of the PDF].

**With importance.** A dataset may be gold for one team and raw material for another. In organisations with several domains, one domain's gold becomes its neighbour's input.

**With lineage.** Knowing that a table is silver does not tell you which rows it came from. That is a separate record, the subject of [aula:catalogo].

## What rests on evidence, and what is a recommendation
Databricks itself writes that following the medallion is a recommended best practice, not a requirement [@databricksmedallion]. In this search we found no controlled study comparing teams that use three layers with teams organised in another way. What we found was more modest:

- the zone model was derived from the uses of a single manufacturer and tested in a prototype built by its own authors [@giebler2020, p. 9-10 of the PDF];
- a case study, with two interviews of 45 to 60 minutes in one company, reported satisfaction with the zones after some months of use [@schneider2024caso, p. 2-5 of the PDF];
- a master's thesis had its design reviewed by an experienced architect, who thought **two** zones enough for most analyses in that field [@fischer2025, p. 81].

The last item teaches the most, because it disagrees. The honest conclusion is that layers solve a well-described problem, repeated preparation, and that the number three has no proof in its favour. The next parts replace the recommendation with sums you can redo with your own numbers.

# imagine
## The kitchen gets the order right and the consumption wrong
The analogy is right on three points. Preparation happens once and serves several dishes. The spoiled vegetable is set aside where people can see it, and does not vanish. And whoever gets the sauce wrong goes back one stage, not to the start of the chain.

It misleads on one important point: **ingredients run out, data does not**. Once cut, the whole carrot is gone. The clean sale still exists, dirty, in bronze. That is why the restaurant cannot remake Tuesday's dish and you can rebuild Tuesday's gold, provided you kept two things: what arrived and that day's recipe. The pantry alone rebuilds nothing. The code that transforms needs versions too.

The same difference has an awkward side. Old food gives a warning: it smells, it takes up room, someone throws it out. Old data gives none. The name and address of someone who bought once, eight years ago, are still on the bottom shelf, and nobody walks past. The part "Break it on purpose" returns to this.

What the analogy hides completely is **who decides**. In a kitchen, everyone recognises a spoiled vegetable. In data, "spoiled" is a choice: is the sale of 400 pounds a typing error or the best customer of the month? The worktop does not discover the answer. It applies the one somebody wrote down.

# preveja
## "It removed the repeats" often means less than people think
The prediction in the short part works because the two deliveries of sale 1 are **identical** in `id`, `shop` and `amount`. `DISTINCT` compares the whole row. If the source sends the sale again with a corrected amount, the two rows become different, and both stay. Before running this, predict the two totals:

```sql rodar
CREATE TABLE bronze (id TEXT, amount TEXT, received_at TEXT);
INSERT INTO bronze VALUES
  ('1', '30', '2026-03-02 08:00'),
  ('1', '35', '2026-03-02 09:10'),
  ('2', '45', '2026-03-02 08:00');
SELECT 'DISTINCT' AS rule, count(*) AS row_count,
       sum(CAST(amount AS INTEGER)) AS total
FROM (SELECT DISTINCT id, amount FROM bronze)
UNION ALL
SELECT 'latest per id', count(*), sum(CAST(amount AS INTEGER))
FROM (SELECT * FROM bronze
      QUALIFY row_number() OVER
        (PARTITION BY id ORDER BY received_at DESC) = 1)
ORDER BY rule;
```

`DISTINCT` counted three sales and added up to 110. The rule by key counted two and added up to 80. Both queries "remove repeats", and only the second guarantees the invariant that matters, a unique `id`. The general lesson: write the promise as a condition on the **key** and test the condition, instead of trusting the name of the operation. The rule must also say which row wins, and "the latest received" is a choice: if deliveries arrive out of order, the latest received may be the oldest at the source. The lesson [aula:incremental] deals with that.

## What disappears silently is the row that cannot be compared
Another prediction that fails: separate the accepted rows with a condition, the rejected ones with its negation, and assume the two add up to the total.

```sql rodar
CREATE TABLE bronze (id INTEGER, amount INTEGER);
INSERT INTO bronze VALUES (1, 30), (2, -5), (3, NULL);
SELECT
  (SELECT count(*) FROM bronze) AS came_in,
  (SELECT count(*) FROM bronze WHERE amount > 0) AS accepted,
  (SELECT count(*) FROM bronze
   WHERE NOT (amount > 0)) AS with_not,
  (SELECT count(*) FROM bronze
   WHERE (amount > 0) IS NOT TRUE) AS with_is_not_true;
```

Three rows came in. One was accepted, one was rejected by `NOT (amount > 0)`, and the third is nowhere. Comparing an absence with zero gives "unknown", and both `WHERE condition` and `WHERE NOT condition` let through only what is true. It is the logic of [aula:null] at work on a table of rejects. `IS NOT TRUE` collects the false and the unknown, and the sum closes.

## Data errors are seen late, and mostly by someone else
Sambasivan and colleagues interviewed 53 artificial intelligence practitioners in India, African countries and the United States. They gave the name **data cascade** to the chain of bad effects that a data problem causes further on. Of those interviewed, 92% reported at least one, and 45.3% reported two or more in the same project [@sambasivan2021, p. 2 of the PDF]. The property that matters here is the first the authors list: cascades are **opaque**, with no clear indicator pointing to the origin [@sambasivan2021, p. 5 of the PDF].

The study has limits worth stating. It is what people reported, not a measurement; the sample was chosen from high-stakes fields, such as health and conservation; and it is about machine learning, not dashboards. It supports the claim that the problem is common and late, not that layers solve it. What a layer can offer, and this is the lesson's inference, is a halfway point at which the question "was it already wrong here?" has an answer.

# rodar
## How many readers does silver need to pay for itself?
An extra layer costs something: it writes, takes up space and adds delay. It saves when several ready tables would repeat the same preparation. You can work out the turning point.

Let $k$ be the number of ready tables fed by the same source. In units of cost per run, $R_b$ is reading bronze, $C$ is cleaning, $W$ is writing silver and $R_s$ is reading silver. Without the layer, each table reads and cleans for itself. With it, reading and cleaning happen once.

$$ \text{without} = k\,(R_b + C) \qquad \text{with} = R_b + C + W + k\,R_s $$

Silver pays off when

$$ k > \frac{R_b + C + W}{R_b + C - R_s} $$

as long as the denominator is positive, that is, as long as reading silver costs less than reading bronze and cleaning it. If it does not, the layer never pays for itself on this criterion.

With made-up numbers: $R_b = 10$, $C = 6$, $W = 4$, $R_s = 3$. The threshold is $20/13 \approx 1.54$, and the layer is worth it from **two** tables. Now a trivial clean-up of data that already arrives well formed: $R_b = 10$, $C = 1$, $W = 4$, $R_s = 9$. The threshold rises to $15/2 = 7.5$, and it takes **eight**. The question "two layers or three?" has a different answer for each source, and one company may have both.

Writing is no detail. In a portrait of the Amazon Redshift fleet, statements that create a table from a query were 1.9% of the queries and 16.4% of total run time [@vanrenen2024, p. 3696]. The study is by a vendor about its own product, and does not say which of those tables were layers. It shows where to look for the cost: in those who write, and not only in those who query.

One item is left out of the sum because it is hard to measure: the cost of $k$ teams writing the same rule in $k$ ways. Suppose, as an illustration, that each team reproduces the rule correctly with probability 0.9, without consulting the others. With eight teams, the chance that all agree is $0.9^8 \approx 0.43$. Disagreement is more likely than agreement. Silver is worth having for that reason too, even when the machine cost does not add up.

## Delays add up, and the clock weighs more than the processing
How many minutes separate the sale at the till from the number on the dashboard? Many people add up the run time of the stages. What is missing is the **wait**.

If a stage runs every $P$ minutes and data arrives at any moment in that interval, it waits $P/2$ on average. The stage then takes $d$ to finish. With three stages on independent clocks:

$$ \text{average delay} = \sum_{i=1}^{3} \left( \frac{P_i}{2} + d_i \right) $$

If the second stage starts when the first ends, and the third when the second ends, there is only one wait:

$$ \text{average delay} = \frac{P_1}{2} + \sum_{i=1}^{3} d_i $$

```python rodar
from random import Random


def age(periods, durations, chained, rounds=40000):
    rng = Random(7)
    total = 0.0
    for _ in range(rounds):
        t = born = rng.uniform(0, 10_000)
        for i, (p, d) in enumerate(zip(periods, durations)):
            if i == 0 or not chained:
                phase = rng.uniform(0, p)
                t += (phase - t) % p
            t += d
        total += t - born
    return total / rounds


periods, durations = [60, 60, 60], [5, 10, 5]
print("average minutes from event to gold")
for name, together in (
    ("three clocks", False),
    ("one clock, then a chain", True),
):
    estimate = sum(durations) + (30 if together else 90)
    measured = age(periods, durations, together)
    print(f"{name}: estimate {estimate}, simulated {measured:.0f}")
```

Processing adds up to 20 minutes in both cases. Waiting adds up to 90 minutes in one and 30 in the other. Chaining cut the delay by more than half without buying a machine. The simulation draws the position of each clock on every round; in real life the positions are fixed, and the delay may be worse or better than the average, depending on the luck of the chosen times. The lesson [aula:agendadado] shows how to start a stage when the previous one ends.

```svg alt="Two time bars. The top one alternates three waits of 30 minutes with processing of 5, 10 and 5, a total of 110. The bottom one has a single wait of 30 and the same processing, a total of 50" legenda="Compare the hollow stretches only, which are waiting. Processing, the solid part, is the same in both bars. The whole difference comes from the clocks."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="16" y="36" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">Three clocks</text><rect x="16.0" y="46" width="98.9" height="34" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="66.2" y="69" fill="#fb8b8b" font-size="15" text-anchor="middle">30</text><rect x="116.4" y="46" width="15.2" height="34" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="133.1" y="46" width="98.9" height="34" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="183.3" y="69" fill="#fb8b8b" font-size="15" text-anchor="middle">30</text><rect x="233.5" y="46" width="32.0" height="34" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="266.9" y="46" width="98.9" height="34" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="317.1" y="69" fill="#fb8b8b" font-size="15" text-anchor="middle">30</text><rect x="367.3" y="46" width="15.2" height="34" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="16" y="118" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">One clock, then a chain</text><rect x="16.0" y="128" width="98.9" height="34" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="66.2" y="151" fill="#fb8b8b" font-size="15" text-anchor="middle">30</text><rect x="116.4" y="128" width="15.2" height="34" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="133.1" y="128" width="32.0" height="34" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="166.5" y="128" width="15.2" height="34" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="191.27272727272728" y="151" fill="#e6edf3" font-size="15" text-anchor="start">50 min</text><text x="384" y="98" fill="#e6edf3" font-size="15" text-anchor="end">110 min</text><rect x="16" y="196" width="18" height="18" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="42" y="210" fill="#a9b7c6" font-size="15" text-anchor="start">average wait for the next run (30)</text><rect x="16" y="222" width="18" height="18" fill="#34d399"/><text x="42" y="236" fill="#a9b7c6" font-size="15" text-anchor="start">processing (5, 10, 5)</text></svg>
```

The industrial case already mentioned made the opposite choice, to save money. Its stages were built for continuous processing, but the team switched them on at intervals, once a day for example, because the use was in no hurry [@schneider2024caso, p. 4 of the PDF]. Delay is something you buy: the question is who needs less of it and what that is worth.

## Two finished gold tables may have read different silvers
The sales gold finished at 6.10 am. The commission gold finished at 6.40. Between the two, silver received a correction. Both tables are right about what they read, and the commission does not match the sales. No test inside either table notices.

A layer promises things about **one** table. Consistency **between** tables is another promise, and has to be written down separately. There are two common ways of keeping it. The first is to pin the version: the routine notes silver's version at the start, and every gold table in that run reads that version, which [aula:viagem] makes possible. The second is to let the engine look after the order: in a set of layers declared together, the system updates each one against a snapshot of the previous ones that has already been committed. The guarantee, in the Enzyme paper, covers dependencies **within** the same set [@yadav2026, p. 3 of the PDF]. Gold tables owned by different teams are back to needing an agreement.

Either way, record in gold the version of silver that produced it. It is one column, and it turns "the numbers don't match" into a comparison of two whole numbers. The lesson [aula:lakehouse] shows what is missing for the guarantee to cover several tables at once.

## Rebuilding is the proof that bronze is good for something
Bronze's most expensive promise is that the past can be read again. Test it. Below, rule 1 understands only numbers; weeks later someone finds that one shop writes `£45`, and publishes rule 2.

```sql rodar
CREATE TABLE bronze AS
SELECT * FROM (VALUES (1, '30'), (2, '£45'), (3, '20'))
  AS t(id, amount);
CREATE TABLE silver_v1 AS
SELECT id, TRY_CAST(amount AS INTEGER) AS amount
FROM bronze WHERE TRY_CAST(amount AS INTEGER) IS NOT NULL;
CREATE TABLE silver_v2 AS
SELECT id, CAST(replace(amount, '£', '') AS INTEGER) AS amount
FROM bronze;
SELECT 'v1' AS rule, count(*) AS sales, sum(amount) AS total
FROM silver_v1
UNION ALL
SELECT 'v2', count(*), sum(amount) FROM silver_v2
ORDER BY rule;
```

With bronze kept as text, sale 2 comes back: from 50 to 95. Had the load converted the amount on the way in and thrown away whatever did not turn into a number, sale 2 would exist in no layer at all. That is why Databricks recommends keeping most bronze fields as text or in a flexible type [@databricksmedallion], and why the team in the industrial case wrote each whole message into **one** text column, so that no risky conversion happened on arrival [@schneider2024caso, p. 4 of the PDF].

Try it on your own data: choose a silver table, delete a copy of it in a test environment and rebuild everything from bronze. If the result is not the same, bronze is not silver's source, and it is better to find that out before you need it. The lesson [aula:backfill] covers the procedure.

# linhas
## What silver can answer is settled on the line that throws something away
Look at silver's `SELECT` as a function: a bronze goes in, a silver comes out. When two different bronzes produce the **same** silver, the difference between them has been erased. No query made on silver alone can recover it. This observation has a name and a theory.

::: definicao Determinacy [@nash2010]
A layer $f$ **determines** a question $q$ when, for any two databases $B_1$ and $B_2$, if $f(B_1) = f(B_2)$, then $q(B_1) = q(B_2)$.
:::

In words: whoever sees only the result of $f$ has enough information to know the answer to $q$. Nash, Segoufin and Vianu study the case in which $f$ is a set of stored queries, which describes a layer very well [@nash2010, p. 1 of the PDF].

::: teorema The question fits the layer if, and only if, the layer determines it
There is a function $r$ with $q(B) = r(f(B))$ for every database $B$ if, and only if, $f$ determines $q$.
:::
::: demonstracao
If $r$ exists and $f(B_1) = f(B_2)$, then $q(B_1) = r(f(B_1)) = r(f(B_2)) = q(B_2)$. So $f$ determines $q$.

In the other direction, suppose that $f$ determines $q$. For each value $s$ that $f$ can produce, choose a database $B$ with $f(B) = s$ and define $r(s) = q(B)$. The choice does not matter: any other database $B'$ with $f(B') = s$ gives $q(B') = q(B)$, by hypothesis. Then $r(f(B)) = q(B)$ for every $B$.
:::

The program shows two worlds with the same gold by shop. Whoever has only gold cannot say how much was sold on Monday, because the two worlds give different answers to that question and the same table by shop:

```python rodar
def by_shop(sales):
    total = {}
    for shop, day, amount in sales:
        total[shop] = total.get(shop, 0) + amount
    return dict(sorted(total.items()))


def by_day(sales):
    total = {}
    for shop, day, amount in sales:
        total[day] = total.get(day, 0) + amount
    return dict(sorted(total.items()))


world_a = [("centre", "Mon", 30), ("north", "Tue", 45)]
world_b = [("centre", "Tue", 30), ("north", "Mon", 45)]
print("gold by shop:", by_shop(world_a), by_shop(world_b))
print("same gold?   ", by_shop(world_a) == by_shop(world_b))
print("by day:      ", by_day(world_a), by_day(world_b))
```

::: teorema The reach only shrinks
If gold is computed from silver alone, every question determined by gold is determined by silver. If silver is computed from bronze alone, every question determined by silver is determined by bronze.
:::
::: demonstracao
Let $g(f(B))$ be gold and suppose that $g \circ f$ determines $q$. If $f(B_1) = f(B_2)$, then $g(f(B_1)) = g(f(B_2))$, and therefore $q(B_1) = q(B_2)$. So $f$ determines $q$. The second case is the same, with bronze in place of silver.
:::

```svg alt="Two sales tables with the days swapped point to the same gold table by shop, centre 30 and north 45. Below, the Monday sales are 30 in one case and 45 in the other" legenda="Follow the two arrows to the same box. If different sources arrive at the same place, whatever set them apart was erased on the way."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="95" y="24" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">World A</text><text x="305" y="24" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">World B</text><rect x="20" y="34" width="150" height="66" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="95" y="61" fill="#e6edf3" font-size="15" text-anchor="middle">centre, Mon, 30</text><text x="95" y="86" fill="#e6edf3" font-size="15" text-anchor="middle">north, Tue, 45</text><rect x="230" y="34" width="150" height="66" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="305" y="61" fill="#e6edf3" font-size="15" text-anchor="middle">centre, Tue, 30</text><text x="305" y="86" fill="#e6edf3" font-size="15" text-anchor="middle">north, Mon, 45</text><rect x="115" y="146" width="170" height="66" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="173" fill="#e6edf3" font-size="15" text-anchor="middle">centre: 30</text><text x="200" y="198" fill="#e6edf3" font-size="15" text-anchor="middle">north: 45</text><text x="200" y="136" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">Gold</text><path d="M95 102L150 144" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M95 102L150 144"/></circle><path d="M305 102L250 144" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M305 102L250 144"/></circle><text x="200" y="242" fill="#a9b7c6" font-size="15" text-anchor="middle">How much was sold on Monday? A: 30. B: 45.</text><text x="200" y="264" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">Gold cannot tell which world it is in</text></svg>
```

Three practical consequences follow:

1. **"Higher quality" and "more information" run in opposite directions.** Gold is more reliable and knows less. Whoever asks for a new breakdown almost always has to go back a layer.
2. **There is a test for "can I delete bronze?".** Ask whether any legitimate future question depends on something silver erased. If none does, bronze has already done its job.
3. **The test also works the other way round, for confidentiality.** If the published gold determines a person's income, publishing gold is publishing the income. The authors mention this use, in which you want the information **not** to be enough [@nash2010, p. 1 of the PDF].

Can the question be automated? In general, no. For queries made of unions of joins with equality filters, deciding whether a set of queries determines another is already **undecidable**: no program gets it right every time. For joins without unions, the problem was still open when the paper was published [@nash2010, p. 2 of the PDF]. And there is a surprise: even when the layer determines the answer, the query that computes it from the layer may need a richer language than the one used to write the layer and the question [@nash2010, p. 3 of the PDF]. "The information is there" and "I can write it in the SQL I wanted" are different things.

## `DISTINCT`, `TRY_CAST` and `WHERE`: what each line erases
Go back to the prediction code with that lens.

| Line | What it erases | A question that no longer has an answer |
|---|---|---|
| `SELECT DISTINCT` | how many times the row arrived, and when | is the source resending more than yesterday? |
| `lower(trim(shop))` | the original spelling | which system writes with a space? |
| `CAST(amount AS INTEGER)` | the form of the text | were there pennies? |
| `WHERE TRY_CAST(...) IS NOT NULL` | the whole row | what was rejected, and why? |

The first three losses are acceptable while bronze is still there. The fourth is different: the row disappears **without leaving a reason**. `TRY_CAST` answers with an absence instead of stopping, and the `WHERE` straight after it throws away the only clue. The cure is to give every row an outcome instead of filtering:

```sql rodar
CREATE TABLE bronze
  (line INTEGER, id TEXT, shop TEXT, amount TEXT);
INSERT INTO bronze VALUES
  (1, '1', ' centre ', '30'), (2, '1', ' centre ', '30'),
  (3, '2', 'North', '45'), (4, '3', 'north', 'ten'),
  (5, '4', 'Centre', '20'), (6, NULL, 'Centre', '12'),
  (7, '3', 'North', '10');
CREATE TABLE parsed AS
SELECT *, TRY_CAST(amount AS INTEGER) AS number FROM bronze;
CREATE TABLE judged AS
SELECT *, CASE
    WHEN TRY_CAST(id AS INTEGER) IS NULL THEN 'no id'
    WHEN number IS NULL THEN 'amount not a number'
    WHEN row_number() OVER (PARTITION BY id, number IS NULL
      ORDER BY line) > 1 THEN 'repeated'
    ELSE 'accepted' END AS outcome
FROM parsed;
SELECT outcome, count(*) AS row_count,
       list(line ORDER BY line) AS which
FROM judged GROUP BY outcome ORDER BY outcome;
```

Seven rows came in and seven have an outcome. The column `which` lets you open the case. Notice a detail that trips up hurried versions of this code: sale 3 arrived first with the amount `ten` and then with `10`. If the numbering of repeats also counted the invalid rows, the second delivery would be "number 2" and go to the repeats, and the sale would vanish. That is why the partition separates those that have a number from those that do not.

::: teorema Conservation of rows
If each bronze row receives exactly one outcome, then the sum of the counts by outcome is the number of rows in bronze.
:::
::: demonstracao
A `CASE` with an `ELSE` returns one value, and only one, for each row. The outcomes divide the rows into groups with no overlap and none left out. The counts of such a division add up to the total.
:::

The theorem looks small, and its use is large: the equality holds by construction in the table `judged`, but does **not** hold by construction when accepted and rejected rows are written by two separate statements, which is the common case. There it is a real test, one that can fail. What to do with the rejects, whether to stop, warn or set them aside, is the subject of [aula:gate].

## Some answers do not depend on the choice, and you can find them
A repeated key with different values, such as sale 1 with 30 and with 35, leaves bronze at odds with the promise of a unique `id`. Silver settles it by choosing one of the rows. Database theory proposes another way out: do not choose, and ask what holds **under any choice**.

::: definicao Repair and consistent answer [@arenas2002, p. 2]
A **repair** is a database that respects the rules and differs from the original by a minimal change. An answer is **consistent** when it appears in every repair.
:::

The number of repairs can grow exponentially [@arenas2002, p. 2]: with 40 sales resent once each, there are already $2^{40}$ silvers, more than a trillion. For the sum, there is no need to look at them all.

::: teorema Range of the sum with a repeated key
If each `id` has a set of candidate values and silver keeps exactly one value per `id`, the smallest possible sum is the sum of the smallest candidates, and the largest is the sum of the largest.
:::
::: demonstracao
The choices for different values of `id` are independent. In any silver, the value chosen for each `id` is at least its smallest candidate; adding up, the total is at least the sum of the smallest. Choosing the smallest for every `id` is an allowed silver and reaches that value. For the largest, replace "smallest" with "largest".
:::

```python rodar
from itertools import product

versions = {1: [30, 35], 2: [45], 4: [20, 200]}
silvers = [sum(v) for v in product(*versions.values())]
print("silvers with one row per sale:", len(silvers))
print("possible totals:", sorted(silvers))
low = sum(min(v) for v in versions.values())
high = sum(max(v) for v in versions.values())
print(f"by the direct sum: from {low} to {high}")
for limit in (90, 100):
    certain = all(total > limit for total in silvers)
    print(f"'sold more than {limit}' is certain?", certain)
```

The sentence "sold more than 90" is true in every silver, and can be published without waiting for the decision on the repeats. "Sold more than 100" depends on the choice. A gold table that showed the range beside the total would tell the director whether the pending issue matters to her decision. Computing the range costs one read grouped by `id`. The theorem holds for the sum because it treats each `id` separately; with joins, filters and rules between rows, the consistent answer can be much harder to compute.

## Recognising the same person is silver's most expensive promise
"Matching customer records across systems" appears as one item on silver's list [@fabricmedallion]. It is the hardest one there. Without a shared key, all that is left is comparing names, dates and addresses, and the number of pairs grows with the square of the number of records [@binette2022, p. 6].

The sum shows why high accuracy per pair still gives a poor result:

```python rodar
records, repeated_people = 10_000, 500
pairs = records * (records - 1) // 2
print(f"{pairs:,} pairs for {repeated_people} repeats")
for error in (0.001, 0.0001, 0.000001):
    false = error * (pairs - repeated_people)
    right = 0.95 * repeated_people
    precision = right / (right + false)
    print(
        f"error of {error:.4%} per pair: {false:>8,.0f}",
        f"false merges, {precision:.1%} of merges right",
    )
```

Ten thousand records make almost 50 million pairs, and only 500 are the same person. A matcher that gets one pair in a thousand wrong, and finds 95% of the repeats, produces about 50 thousand false merges: fewer than 1% of the merges made are right. For nine in ten to be right, the error per pair has to be one in a million. That is why people first restrict the comparison to records with something in common, such as the same date of birth. The numbers are the lesson's; the calculation holds for any dataset.

The classic theory of this problem, by Fellegi and Sunter, does not force a decision between "is" and "is not". There is a third answer, "possibly", and the best procedure is the one that respects the chosen error limits with the fewest "possibly" answers [@binette2022, p. 13]. Take that to the layer: silver needs a place for doubt. Merging two people by mistake shows one of them the other's history, and undoing the merge requires knowing which rows came from whom. Keep the original record and the **link** between records, with the rule and the date, instead of overwriting.

## Rebuilding gives the same result only if the recipe is deterministic
The sentence "silver can be rebuilt at any time" hides an assumption. The same bronze and the same code must give the same silver. Three things break that in everyday SQL:

- **the current time**: `WHERE date > current_date - 30` changes its result tomorrow;
- **the tie**: `row_number() OVER (PARTITION BY id ORDER BY received_at)` picks any one when two rows have the same time;
- **the outside world**: a lookup of an exchange rate or an address, or a call to a language model, answers one thing today and another tomorrow.

The remedy for the first two is to bring the decision into the data: record the reference date as a column or parameter, and break ties with a unique column. For the third, treat the answer as data that arrived and keep it in bronze.

This is more than tidiness. Systems that update layers little by little depend on it. The 2026 paper describing Enzyme, Databricks' engine for this, says that functions such as the one for the current time do not fit the general theory and need treatment of their own, and that, faced with a non-deterministic user function, the system gives up and recomputes everything [@yadav2026, p. 5 of the PDF].

## Updating little by little: when $f(A + B) = f(A) + f(B)$
Today's sales have arrived. Does the whole of bronze have to be processed again? It depends on the shape of the function.

```python rodar
def clean(rows):
    return [v for v in rows if v is not None]


def no_repeats(rows):
    return sorted(set(rows))


def average(rows):
    return [sum(rows) / len(rows)]


yesterday, today = [10, 20, 30], [30, 70]
for f in (clean, no_repeats, average):
    whole = f(yesterday + today)
    parts = f(yesterday) + f(today)
    verdict = "same" if whole == parts else "different"
    print(f"{f.__name__}: at once {whole}, in parts {parts},", verdict)
```

::: teorema Row-by-row cleaning is incremental
If $f$ decides what to do with each row by looking at that row alone, then, for any batches $A$ and $B$, applying $f$ to both together gives the same as applying $f$ to each and stacking the results.
:::
::: demonstracao
By hypothesis there is a function $h$ that takes a row to zero or more rows, and $f(A)$ is the stack of $h(x)$ for $x$ in $A$. Then $f(A + B)$ stacks $h(x)$ for $x$ in $A$ and then for $x$ in $B$, which is $f(A)$ followed by $f(B)$.
:::

Conversion, standardisation and rejection by row have this shape. Removing repeats and computing an average do not, as the program showed. They can still be done little by little, provided you keep a **state** larger than the result:

```python rodar
from collections import Counter


def combine(state, batch):
    total, count = state
    return total + sum(batch), count + len(batch)


batches = [[10, 20, 30], [30, 70], [5]]
state = (0, 0)
for batch in batches:
    state = combine(state, batch)
    print("state", state, "average", round(state[0] / state[1], 2))
everything = [v for batch in batches for v in batch]
print(
    "at once, average",
    round(sum(everything) / len(everything), 2),
)

seen = Counter()
for batch in batches:
    seen.update(batch)
print("distinct:", sorted(seen))
seen.subtract([30])
print("remove one 30:", sorted(+seen))
seen.subtract([30])
print("remove the other:", sorted(+seen))
```

Averages do not combine, but sum and count do, and the average comes out of them. Enzyme makes the same swap: it keeps the sum and the count in the table behind and shows the average in front [@yadav2026, p. 3 of the PDF]. For distinct values, you have to keep **how many times** each value appeared; without the count, on deleting one of the two 30s nobody would know whether 30 is still on the list.

There is a general theory for this: Budiu and colleagues present an algorithm that turns queries in a broad language, with joins, aggregation and recursion, into versions that process only the change [@budiu2022]. That it is always possible does not mean it is always worth it. In the standard test of the Enzyme paper, updating little by little brought large gains over recomputing everything in six of eight tables. In one it was worse: more than 95% of the people reappeared in each load, and a column with the date they were last seen forced almost every row to be rewritten. In the other, a small one, the gain was limited [@yadav2026, p. 11 of the PDF]. These are the maker's numbers about its own product. The guilty column is a design lesson: writing "last seen on" inside silver makes the whole table change every day.

# quebre
## "Clean" silver is one of several possible silvers
The error in the short part has a right answer: the repeated sale is a repeat. Many of silver's choices do not. Is the resent sale worth 30 or 35? Does the sale with no amount leave the average, or count as zero? Are four hundred pounds a mistake, or the best customer? Does the cancelled sale count? Each answer can be defended, and each combination of them produces a different silver.

Steegen and colleagues gave this a name in psychology: a **multiverse** of datasets. Instead of choosing one path of preparation and showing one result, you walk every reasonable path and show the set. Redoing a published study with 502 participants, they reached 210 possible preparations; the effect on religiosity came out as significant in 88 of them, or 42%. In the smaller study, with 275 participants, in 7 of 120 [@steegen2016, p. 703-707]. The original study had reported a single path.

The same goes for a shop's average sale:

```python rodar
from itertools import product

sales = [
    (1, 30, "paid"),
    (1, 35, "paid"),
    (2, 45, "paid"),
    (3, None, "paid"),
    (4, 20, "paid"),
    (5, 400, "paid"),
    (6, 25, "cancelled"),
    (7, 40, "test"),
]
repeat = {"first": 0, "last": -1}
no_amount = {"drop": None, "zero": 0}
huge = {"keep": 10**9, "cut at 300": 300}
status = {
    "paid only": {"paid"},
    "all but tests": {"paid", "cancelled"},
}


def average(which, empty, ceiling, accepted):
    by_id = {}
    for id_, amount, state in sales:
        if state in accepted:
            by_id.setdefault(id_, []).append(amount)
    amounts = [v[which] for v in by_id.values()]
    amounts = [empty if v is None else v for v in amounts]
    good = [v for v in amounts if v is not None and v <= ceiling]
    return sum(good) / len(good)


results = {}
for a, b, c, d in product(repeat, no_amount, huge, status):
    results[a, b, c, d] = average(repeat[a], no_amount[b], huge[c], status[d])
ranked = sorted(results.values())
print(len(ranked), "possible silvers, one bronze")
print(f"average sale: from {ranked[0]:.2f} to {ranked[-1]:.2f}")
for name, options, i in (
    ("repeat", repeat, 0),
    ("no amount", no_amount, 1),
    ("huge", huge, 2),
    ("status", status, 3),
):
    groups = [[v for k, v in results.items() if k[i] == o] for o in options]
    m = [sum(g) / len(g) for g in groups]
    print(f"{name:>9}: moves the average by {abs(m[0] - m[1]):6.2f}")
```

Sixteen silvers, all of them justifiable, and the average sale runs from 23.75 to 125 pounds. The lines below say what matters most: the choices do **not** all weigh the same. Deciding about the huge sale moves the average by 75.86; deciding which of the repeats wins moves it by 1.16. The meeting should spend its time on the first. These are eight rows made up for the lesson; with more data the distance shrinks, but the technique is the same.

The layer does not remove that choice. It makes the choice happen **once, in a visible place**, instead of eight times in secret. That has a price which is seldom mentioned: if the choice is bad, everyone is wrong together, and the agreement between dashboards gives false confidence. Eight dashboards reading the same silver are not eight confirmations.

::: limite What a shared silver guarantees
It guarantees that the numbers **agree**. It does not guarantee that they are right. Agreement becomes evidence only when there is a comparison with something outside, such as the source system's total or the bank statement.
:::

## The test passed every day, and nobody wanted to sign for silver
What is missing is who answers when silver's choice was a bad one. The scene is composite and fictional, with made-up numbers.

A dairy cooperative pays 340 farmers by the volume they deliver. The lorry weighs the milk at the farm, and each weighing goes to bronze. Silver promises "one row per farmer per day". Gold adds up the month, and finance pays.

August was very hot, and 27 farmers had **two** collections on the same day. Silver kept the last one and threw the other away as a repeat. That left out 41,300 litres, or £16,520 at £0.40 a litre. The single-row test passed every day. It was the promise that was wrong.

In the meeting, all three tell the truth:

- **Zuleide, from collection:** "we sent everything. It's in bronze, have a look".
- **Bento, from data:** "we applied the rule we were given. Nobody mentioned a second collection".
- **Eneida, from finance:** "we paid what gold told us".

Bronze has an owner and gold has an owner. When Eneida asks who answers for silver, nobody speaks.

### Silence is information too
Zuleide knows about the second collection, which happens every summer. Nobody showed her the rule. She is afraid of signing something she can't read, and rightly so.

Bento knows how to change the program and doesn't know what a normal day on a farm looks like. He fears that "owner of silver" means "culprit for silver", because that is how it went last time.

Eneida takes the call from whoever went without the money. She wants a name, and her hurry to have one is what makes the other two step back.

### Who should be the owner, according to research
Van Alstyne, Brynjolfsson and Madnick treated data ownership as an **incentive**. Whoever maintains data and gains nothing from it tends to take less care; the authors compare it with a rental car [@vanalstyne1995, p. 4 of the manuscript]. It is an economic theory with cases, and the comparison is an argument, with no measurement. The most useful part for the cooperative is the one that complicates things: when more than one group is indispensable and the data is only worth something together, **no** division of ownership gives everyone the ideal incentive [@vanalstyne1995, p. 26 of the manuscript]. Zuleide holds the rule, and Bento holds the program. Looking for "the right owner" is looking for something that doesn't exist there. What remains is choosing which cost to accept.

And the fear of answering for the result? Chang and colleagues followed more than a thousand people who made forecasts for ten months. Some answered for the result, some for the process, some for both. Those who answered for the result were wrong by less than those who answered for the process, which goes against much earlier advice. The process group shared what it knew better, and the mixed group came between the two in accuracy [@chang2017, p. 610, 618 and 622]. There, the right answer was clear and came back soon. In silver, an error may take a month to show. The authors themselves leave open whether the finding holds with less feedback.

### Three small signatures instead of one large one
| Design | What it gains | What it costs |
|---|---|---|
| Bento owns everything | a single person to call | the rule goes back to being written by someone who doesn't know the farm |
| Zuleide owns everything | the rule stays with whoever knows | she answers for a program she can't change |
| Zuleide signs the rule; Bento, the running and the alert; Eneida, the difference that stops the payment | each answers for what they can change | changing the rule goes from one day to one week, and the payment may stop on a Friday |

They choose the third and write two more sentences. The first says what signing **means**: "whoever signs gives warning and repairs; the loss belongs to the cooperative". Without it, nobody would have signed. The second is a test that was missing: litres in bronze minus litres in silver, per farmer, with the reason for each difference. In August, it would have shown names on the first hot day.

Before any of this, they pay the 27 farmers and tell them what happened. Silver's owner can wait a week. Their money can't.

::: exercicio Write down what the signature means
You need a colleague to sign the rule of a layer, and she has said: "if it goes wrong, I'll be the one to blame". Write the answer in up to six sentences.
:::
::: solucao
One version: "I understand, and last time it did go that way. What I am asking is that you sign the rule 'every collection counts, even on the same day', because you are the one who knows what happens at the farm. If the rule turns out to be wrong, your part is to say what the right one is; mending the program is Bento's. The loss belongs to the cooperative, and management has already written that on the sheet, here. Every month you get the list of differences per farmer. What is missing from this sheet for you to feel safe signing it?"

**Marking, from 0 to 5.** Recognises the worry as reasonable (1). Says precisely what she signs and what she doesn't (2). Shows who guaranteed the protection, in writing (1). Asks what is missing (1). If management has guaranteed nothing, don't promise: go and get the guarantee first.
:::

**One step up.** A principal recognises a layer with no owner by the silence in the meeting, and distrusts a green test that nobody from the business area has read. A director asks herself why "owner" sounds like a threat in her company. If the last person to sign was punished for giving warning, no table of responsibilities will be filled in sincerely.

## Cleaning can make things worse
"Cleaner is better" seems to need no proof. It has been tested. Li and colleagues trained seven kinds of model on 14 real datasets, with and without cleaning, and counted in how many experiments cleaning helped, made no difference or did harm [@li2021, p. 1, 7-9]:

| Problem treated | Helped | No difference | Harmed |
|---|---|---|---|
| Missing values | 49% | 27% | 24% |
| Outliers | 31% | 61% | 8% |
| Inconsistent spellings | 12% | 88% | 0% |
| Duplicates | 11% | 67% | 22% |

Removing duplicates did harm twice as often as it helped. On examining the cases, the authors saw that the detectors marked as repeated many examples that were not, and the model lost information [@li2021, p. 9]. Three cautions when using the table: these are classification experiments, not reports; the percentage counts experiments, and several come from the same dataset; and a duplicate there is a **similar** record found by an algorithm, while ours is a delivery with the same `id`. With a reliable key, the risk falls a great deal.

The consequence for a design is direct. A single silver with everything "clean" imposes on the data scientist the choices made for finance. There are two ways out: **mark instead of deleting**, with a `suspect` column that each reader may or may not filter on, and accept that the scientist reads an earlier layer. That is the position of the zone reference model, which opens the raw zone to data scientists [@giebler2020, p. 8 of the PDF].

## Erasing a person cuts across every layer
Iara asks for her data to be erased. If it was processed on the basis of her consent, the LGPD, Brazil's data protection law, gives her that right, with the exceptions in article 16 (art. 18, VI); and, even without a request, it orders data to be erased when processing ends (art. 16) [@lgpd]. "Keep everything for ever because bronze is the evidence" is not one of the exceptions listed. What a legal basis is, and when each applies, is in [aula:lgpd].

How many places hold Iara in a design with two layers?

```python rodar
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq
from deltalake import DeltaTable, write_deltalake


def read(table):
    return DeltaTable(table).to_pyarrow_table(engine="datafusion").to_pylist()


def on_disk(table):
    found = 0
    for file in Path(table).rglob("*.parquet"):
        names = pq.read_table(file)["customer"].to_pylist()
        found += "Iara" in names
    return found


def report(moment):
    for layer in ("bronze", "silver"):
        names = [row["customer"] for row in read(layer)]
        print(
            f"{moment:<13} {layer} shows {names},",
            f"files with Iara: {on_disk(layer)}",
        )


purchases = pa.table({"customer": ["Iara", "Davi"], "amount": [30, 45]})
write_deltalake("bronze", purchases)
write_deltalake("silver", purchases)
report("before")
DeltaTable("bronze").delete("customer = 'Iara'")
report("DELETE bronze")
DeltaTable("silver").delete("customer = 'Iara'")
report("DELETE silver")
for layer in ("bronze", "silver"):
    DeltaTable(layer).vacuum(
        retention_hours=0,
        dry_run=False,
        enforce_retention_duration=False,
    )
report("VACUUM")
```

Read it in blocks. After the deletion in bronze, silver still shows Iara: **a copy does not know that its source has changed**. After the deletion in silver, no query shows her, and the two files with her name are still on disk, waiting for someone to ask for the old version. Only physical clean-up removes them. The program uses a retention of zero and switches off the protection so as to fit in the lesson; in production that can break reads in progress, as [aula:viagem] explains.

```svg alt="Four moments as rows and four columns: query and disk in bronze, query and disk in silver. Before, the person appears in all four. After the DELETE in bronze she leaves only the bronze query. After the DELETE in silver she also leaves the silver query. Only after VACUUM does she leave both disks" legenda="The figure of a person means that Iara is still there; the X means she has gone. Read down the disk columns: they change only in the last row."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="190" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">query</text><text x="250" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">disk</text><text x="310" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">query</text><text x="365" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">disk</text><text x="220" y="48" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">Bronze</text><text x="338" y="48" fill="#cbd5e1" font-size="16" text-anchor="middle" font-weight="700">Silver</text><rect x="8" y="66" width="384" height="42" rx="6" fill="#17202c"/><text x="16" y="93" fill="#e6edf3" font-size="15" text-anchor="start">Before</text><circle cx="190" cy="79" r="6" fill="#fb8b8b"/><path d="M180 101q0-14 10-14t10 14z" fill="#fb8b8b"/><circle cx="250" cy="79" r="6" fill="#fb8b8b"/><path d="M240 101q0-14 10-14t10 14z" fill="#fb8b8b"/><circle cx="310" cy="79" r="6" fill="#fb8b8b"/><path d="M300 101q0-14 10-14t10 14z" fill="#fb8b8b"/><circle cx="365" cy="79" r="6" fill="#fb8b8b"/><path d="M355 101q0-14 10-14t10 14z" fill="#fb8b8b"/><rect x="8" y="116" width="384" height="42" rx="6" fill="#17202c"/><text x="16" y="143" fill="#e6edf3" font-size="15" text-anchor="start">DELETE bronze</text><path d="M183 130l14 14M197 130l-14 14" stroke="#34d399" stroke-width="3"/><circle cx="250" cy="129" r="6" fill="#fb8b8b"/><path d="M240 151q0-14 10-14t10 14z" fill="#fb8b8b"/><circle cx="310" cy="129" r="6" fill="#fb8b8b"/><path d="M300 151q0-14 10-14t10 14z" fill="#fb8b8b"/><circle cx="365" cy="129" r="6" fill="#fb8b8b"/><path d="M355 151q0-14 10-14t10 14z" fill="#fb8b8b"/><rect x="8" y="166" width="384" height="42" rx="6" fill="#17202c"/><text x="16" y="193" fill="#e6edf3" font-size="15" text-anchor="start">DELETE silver</text><path d="M183 180l14 14M197 180l-14 14" stroke="#34d399" stroke-width="3"/><circle cx="250" cy="179" r="6" fill="#fb8b8b"/><path d="M240 201q0-14 10-14t10 14z" fill="#fb8b8b"/><path d="M303 180l14 14M317 180l-14 14" stroke="#34d399" stroke-width="3"/><circle cx="365" cy="179" r="6" fill="#fb8b8b"/><path d="M355 201q0-14 10-14t10 14z" fill="#fb8b8b"/><rect x="8" y="216" width="384" height="42" rx="6" fill="#17202c"/><text x="16" y="243" fill="#e6edf3" font-size="15" text-anchor="start">VACUUM</text><path d="M183 230l14 14M197 230l-14 14" stroke="#34d399" stroke-width="3"/><path d="M243 230l14 14M257 230l-14 14" stroke="#34d399" stroke-width="3"/><path d="M303 230l14 14M317 230l-14 14" stroke="#34d399" stroke-width="3"/><path d="M358 230l14 14M372 230l-14 14" stroke="#34d399" stroke-width="3"/></svg>
```

Databricks' documentation describes exactly this path: delete first in bronze, pass the change on to silver and gold, and then remove the old files, which by default stay for another seven days [@databricksgdpr]. It also warns that the automatic path has a gap: a table that reads the previous one as a stream, and is set to ignore changes, does **not** receive the deletion, and the row has to be deleted there separately.

Three pieces of research help to show the size of the problem:

- Abiteboul and Stoyanovich wrote in 2019 that deletion must be permanent and **deep**, that is, reach what was derived from the data, and that production systems typically have no record of origin strong enough for that [@abiteboul2019, p. 6 of the PDF].
- Sun and colleagues analysed European penalties for failures in the right to be forgotten: 205 in the law's first five years. Among common practices that turned into traps are using personal data as a primary key, leaving it untagged and getting the depth of deletion wrong [@sun2026, p. 1, 8-9].
- In Maciel's master's thesis, at UFPE in Brazil, the problem appears from inside the data lake: the flow through many zones creates several copies of the same data and makes lineage hard to control [@maciel2022, p. 22]. She proposes a metadata model for answering LGPD requests; 12 of the 13 professionals consulted found it sufficient [@maciel2022, p. 70]. That is an opinion of the model, not a test in a real lake.

Going down the chain, from bronze to gold, is the manageable direction: it requires knowing which tables depend on which. Going up is another story. If someone wants a row to disappear from a derived table, deleting as little as possible at the source and affecting nothing else, the general problem is computationally hard: Buneman, Khanna and Tan proved that deciding whether a deletion with no side effect exists is NP-hard for queries with joins and projection [@buneman2002, p. 2 of the PDF]. The practical recommendation fits in one sentence: keep the person's key in every layer that has a row per person, so that you never need to work backwards.

And aggregated gold? If the shop sold to three thousand people, the total identifies nobody. If it sold only to Iara that day, the day's total **is** her purchase. Aggregating does not anonymise by itself, and the LGPD stops treating data as personal only when it cannot be reversed with reasonable efforts (art. 12) [@lgpd].

## A layer that only copies
The most common case of a layer with no function is the silver with `SELECT *`. It appears when the pattern becomes company policy: every source goes through all three, whether it needs to or not. The test is the definition at the start of the lesson. Write down the invariants of the lower layer and those of the upper one. If the lists are the same, the layer promises nothing new, and what it adds is waiting, writing and one more place from which to erase Iara.

The documentation lets you skip: the pattern is recommended, not required [@databricksmedallion]. The reference model goes further and says that any zone may be missing except raw [@giebler2020, p. 6 of the PDF]. And a master's thesis from PUC-Rio shows the opposite movement, when there is a reason for **more** areas: in an architecture for Brazilian electricity companies, the author separates landing, raw, trusted, refined and a testing area, with raw serving as a backup [@carvalho2024, p. 39]. The number of layers is a result of the promises you need to make. Starting from the number turns the sum upside down.

# agora
## Exercises, from the contract to the proof
::: exercicio 1. Whose table is this?
Say in which layer each table satisfies the lesson's contract, or why it satisfies none: (a) messages from the card machine, as text, with arrival time; (b) sales with a unique `id` and a whole-number amount, never tested; (c) total by shop computed straight from bronze; (d) sales with a unique, tested `id`, for the centre shop only.
:::
::: solucao
(a) Bronze. (b) None for now: the invariant is plausible, but nobody has checked it. Add the test and it becomes silver. (c) None. It has the shape of gold, and gold's contract requires agreement with silver. (d) It depends on the contract as written. The row invariants hold, but filtering one shop is already use-case dependent. If silver's contract promises **all** valid sales, it breaks it.
:::

::: exercicio 2. The nine o'clock dashboard
The bronze load runs every hour and takes 5 minutes. Silver runs every 30 minutes, on its own clock, and takes 4. Gold runs when silver finishes and takes 1. What is the average delay of a sale? And the worst case?
:::
::: solucao
Average: $30 + 5$ for bronze, $15 + 4$ for silver, $0 + 1$ for gold, 55 minutes in all. Worst case: waiting out the full intervals, $60 + 5 + 30 + 4 + 1 = 100$ minutes. Gold has no wait because the previous stage starts it. The average assumes that the clocks are not aligned; if silver always starts 5 minutes after bronze, its wait falls to almost zero.
:::

::: exercicio 3. What is the layer worth?
Reading bronze costs 8, cleaning costs 3, writing silver costs 5 and reading it costs 4. There are three dashboards. Is it worth it? And if one of them asks for a different clean-up?
:::
::: solucao
Threshold: $(8 + 3 + 5)/(8 + 3 - 4) = 16/7 \approx 2.29$. With three dashboards, it is worth it: without the layer the cost is $3 \times 11 = 33$; with it, $16 + 12 = 28$. If one dashboard cannot use silver, two readers are left: $16 + 8$ for the layer plus $11$ for the separate dashboard gives $35$, against $33$. The layer no longer pays for itself in machine cost. It may still be worth having for the single rule, and that is a decision to write down, not to assume.
:::

::: exercicio 4. The sum closes and is wrong
Every day, a team checks that accepted plus rejected rows equal the number of rows in bronze. The sum has closed for a year. Give two errors it does not catch, and a check that would catch each one.
:::
::: solucao
First: bronze received fewer rows than the source sent. The sum closes over what arrived. Check: compare the count and the sum with a total supplied by the source. Second: the conversion changed the amount without rejecting the row, such as reading `1.234` as a whole number and losing the scale. The count does not change. Check: compare silver's **sum** with the sum computed another way, or with the control total.
:::

::: exercicio 5. What gold knows
Gold keeps, by shop and month, the sum and the count of sales. Say which questions it determines: (a) average by shop over the year; (b) largest sale of the month; (c) total by week; (d) whether the shop sold anything in the month. Prove one of the negatives.
:::
::: solucao
It determines (a), by adding up the sums and the counts of the twelve months and dividing, and (d), by a count greater than zero. It does not determine (b) or (c). Proof for (b): two sales of 50 and 50, or of 90 and 10, give a sum of 100 and a count of 2; gold is the same, and the largest sale is 50 in one case and 90 in the other. By the definition, gold does not determine the question. For (c), put the same sale in the first or in the second week.
:::

::: exercicio 6. A qualifying question
Silver keeps, for each `id`, the row with the largest `received_at`, with no ties. (a) Prove that, if bronze only receives new rows, silver can be updated using only the current silver and the new batch. (b) Prove that this stops being possible when rows can be deleted from bronze. (c) Say what else to keep so that it becomes possible again.
:::
::: solucao
(a) Write $m(A)$ for the silver of bronze $A$. Fix an `id`. The winning row in $A + B$ is the one with the latest time among the rows of $A$ and those of $B$. That maximum is the larger of the maximum of $A$ and the maximum of $B$, because the maximum of a union is the largest of the maxima. So $m(A + B) = m(m(A) + m(B))$, which uses only the current silver $m(A)$ and the batch $B$. If the `id` appears on one side only, the argument holds with the other side empty.

(b) Take $A_1 = \{(1, 8h, 30), (1, 9h, 35)\}$ and $A_2 = \{(1, 9h, 35)\}$. Both have the same silver, the 9 o'clock row. Delete the 9 o'clock row from each. The correct silver becomes the 8 o'clock row in the first case and empty in the second. The current silver and the change are identical in both cases, and the answers differ. No function of those two inputs gets both right.

(c) You have to keep, per `id`, all the rows still present, or read them from bronze when the winner is deleted. Keeping only the two latest postpones the problem: two deletions in a row bring it back. That is why erasing a person costs more than inserting one, and why many systems recompute the whole group from the layer below.
:::

## A research plan that fits in a month
**Question.** How much of the final number depends on cleaning choices that nobody recorded?

**Method.** Choose a gold table that someone uses to decide. List the decisions of the silver that feeds it and, for each, an alternative that a colleague in the field would accept as reasonable. Generate every combination, as in the multiverse program, and compute the measure in each. Rank the decisions by how much they change the result.

**Data.** A copy of bronze for a closed period, in a test environment, with no personal data beyond what is necessary.

**Threats to validity.** Whoever chooses the alternatives decides the size of the multiverse: ask two people to list them separately and compare. Combinations may contradict each other; the authors of the method excluded those that did [@steegen2016, p. 706]. And a measure that is stable this month may not be next month.

**What to deliver.** One page with the range of the measure, the two decisions that weigh most and who should take them. If the range is narrow, that is a result too: the cleaning is not where the risk is.

# lembrar
## Today's debate: write the layers or describe them
For years, a layer meant a table written by a scheduled program. Platforms now offer another way: you write the query that defines each layer, and the system decides when and how to update it. Microsoft presents this as a way of building the medallion without writing the orchestration [@fabricmedallion], and Enzyme was made for that use [@yadav2026, p. 1 of the PDF].

::: debate Three positions with good arguments
**Declared layers.** The definition is the query, the order comes from the dependencies and the engine chooses the cheap way. It suits transformations in deterministic SQL and a company that accepts depending on the engine.

**Programmed layers.** The team controls each step, tests before publishing and changes platform with less pain. It suits logic outside SQL, or a requirement to prove step by step what happened.

**Fewer written layers.** A layer can be a stored query, with no copy. The zone reference model already allowed this: the harmonised zone may be a copy **or a view** of the raw one [@giebler2020, p. 8 of the PDF]. It suits cases with few readers, or where erasing in many places is expensive.
:::

The sum in "Watch it run" helps to choose between the second and the third. It does not settle the first, which is also a decision about depending on a vendor.

## Open problems
::: aberto How many layers, and with what effect
**Question:** do teams with three layers deliver data that is more correct or faster than teams with two? **Method:** compare similar projects in the same company, before and after merging or splitting layers. **Data:** incidents, time to correct, cost per run. **Threat:** whoever changes architecture tends to change team and tool as well, and the effects mix. In 2024, Schneider and colleagues said that little was known about medium- and long-term experience and planned to compare their case with others [@schneider2024caso, p. 1, 5 of the PDF].
:::

::: aberto Cleaning for one use without harming another
**Question:** how can you make sure that a clean-up made for a report does not make a model worse? **Method:** measure the effect of each silver rule on at least two uses. **Data:** the same bronze, with and without the rule. **Threat:** the result varies a great deal between datasets. Li and colleagues ask for a theory that quantifies the impact of cleaning, along the lines of what already exists for queries over inconsistent data [@li2021, p. 11].
:::

::: aberto Proving that the erasure reached the end
**Question:** after a request, how do you show that no layer, old version or forgotten table still holds the person? **Method:** plant fictional people at the source, ask for their erasure and look for them everywhere once the period is over. **Data:** an inventory of tables and files, with their dependencies. **Threat:** the inventory finds only what is in it. Sun and colleagues caution that their method does not guarantee full compliance [@sun2026, p. 10].
:::

::: aberto Deciding whether a layer is enough for a set of questions
**Question:** given silver's SQL and a list of questions, can a program say which ones it determines? **Method:** look for restricted classes of SQL in which an answer is always possible. **Threat:** the class may be too restricted for real SQL. The 2010 paper left open the case of plain joins over finite databases [@nash2010, p. 2-3 of the PDF]; we did not check here what has been proved since.
:::

## What would change this lesson's conclusion
The lesson argues for contracts per layer, with the number of layers coming out of the contracts. Three findings would weaken it. A comparative study in which standardising on three layers, by itself, reduced incidents, even with layers that only copy: uniformity would then be worth more than the saving. A cost of writing so low that the sum in "Watch it run" no longer told cases apart. Or a reliable way of proving erasure across copies, which would take away a complete bronze's greatest risk.

Until any of that appears, three questions settle most meetings: **what does this table promise, who tested the promise, and who erases the data when its purpose ends?**
