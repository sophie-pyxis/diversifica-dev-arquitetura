# ideia
## Three questions, three tables, and each one has a key
The short part said that the hub says who, the link says with whom and the satellite says how it was. This can be written precisely, and the precision shows what each piece does **not** say.

::: definicao Hub, link and satellite
A **hub** is a set of business keys, each with the date and source of the first time it appeared. A **link** is a set of combinations of keys from two or more hubs, also with the first date and the source. A **satellite** holds, for each pair (key, load date), the attributes that arrived in that load.
:::

The consequences come out of the word *set*.

| Piece | What a row states | What it doesn't state |
|---|---|---|
| Hub | "some system sent us this code" | that the code belongs to one person only, or that they are still a customer |
| Link | "some system sent us these codes together" | that the tie continues, or that there is only one |
| Satellite | "on this date, this source told us this" | that it was true |

The third column is the subject of this lesson. Nearly every mistake with Data Vault comes from reading a row as if it stated more.

## The vault stores what was said, and leaves the judgement for later
In [aula:estrelafloco], Inmon's central base is the place of the final word. The vault starts from a different idea. Ivan Bojičić and colleagues, from the University of Belgrade, describe the opposition like this: in the **single version of the truth**, someone chooses, before storing, which data represents the truth, and the rest is discarded. In the **single version of the facts**, everything the sources sent is stored, and each use decides later what to do with it [@bojicic2017, p. 172].

The trade has a clear price. Whoever opens the vault finds three phone numbers for the same person and no sign of which one to call. That is why the method separates two layers. The raw one applies only technical rules, which don't change the meaning of the data. The business one, which is optional, applies those that do, such as calculations and priorities [@giebler2019, p. 4]. At the manufacturer that Corinna Giebler and colleagues followed, the boundary turned out less sharp than on paper: is converting currency technical or business? The team ended up deciding for itself [@giebler2019, p. 7-8].

## A family of models that separate what changes from what stays
Data Vault isn't alone. Bojičić and colleagues compared it with three others, on the same criteria [@bojicic2017, p. 167 and 173].

| | Normalised | Data Vault | Anchor | Dimensional |
|---|---|---|---|---|
| Where the object lives | in its own table | in the hub | in the anchor | in the dimension |
| Where the attributes live | in the same table | in one or more satellites | one table per attribute | in the dimension |
| Copes with structural change | no | partly | partly | no |
| Traces the source | no | yes | yes | no |

The **anchor model** takes the separation to its limit, with one table for each attribute. Iuri Nogueira, Maram Romdhane and Jérôme Darmont, who chose the vault to organise the metadata of an industrial collection in France, sum up the difference: the anchor evolves a little more smoothly and produces far more tables. They also warn that their choice isn't final [@nogueira2018, p. 3-4 of the manuscript].

Look at the "partly" in the vault column. The authors don't repeat the advertising that it absorbs any change. The part "Line by line" shows one of the reasons.

## What isn't Data Vault
- **A password vault.** The name is similar, and the subject is another: see [aula:segredo8s].
- **A way of loading.** Hash keys, PIT and bridge belong to the next chapter, [aula:vault2]. You can understand the model without them.
- **An event record.** In [aula:sourcing], the application records what happened. The satellite records what a load **saw**, and misses what changed between two loads.
- **A guarantee of quality.** It stores the source's mistake as carefully as it stores what is right. That is on purpose.
- **An audit requirement.** When it pays, and when it doesn't, is the subject of [aula:quandovault].

# imagine
## The registry office is right about the books and has a registrar the vault lacks
The three books show the division well: people, ties and statements, and nothing is erased. The picture misleads in three places.

**At the registry office, someone asks for your papers.** Whoever records you checks who you are. The hub accepts the code that arrived. If two systems use CL2 for different people, the vault opens a single entry, and the statements of both go on the same page.

**The book of ties also records the end.** A divorce is entered. The link, as the short part showed it, only has the date when the tie appeared. If nobody creates a place for the end, every tie is eternal.

**The registry's date holds for third parties.** The load date is the clock of one of the company's own programs. It helps you rebuild the story and isn't, on its own, evidence against whoever controls the program. "Break it on purpose" returns to this.

# preveja
## Three bets before you go on
1. A new source arrives, and no old table is altered. Do all the old queries still give the same result?
2. The source system lets each policy have only one holder. Looking at the vault, can you find out that this rule exists?
3. One attribute changes every day, and a hundred others change once a year. How much does it cost to leave them in the same satellite?

## "On 10 March" depends on the time
Before the bigger bets, a small one. The satellite in the example has a column of type date. In a real system, the load has a time. The audit asks: "what was on record on 10 March?".

```sql rodar
CREATE TABLE sat_plan AS SELECT * FROM (VALUES
  ('h2', 'basic', TIMESTAMP '2026-03-10 09:00'),
  ('h2', 'full', TIMESTAMP '2026-03-10 23:40')) AS t(hk, plan, loaded);

SELECT q.question, s.plan, s.loaded
FROM (VALUES ('converted date', TIMESTAMP '2026-03-10'),
             ('end of the 10th', TIMESTAMP '2026-03-11'))
       AS q(question, until)
LEFT JOIN LATERAL (
  SELECT plan, loaded FROM sat_plan
  WHERE loaded < q.until ORDER BY loaded DESC LIMIT 1) AS s ON true
ORDER BY q.question;

SELECT hk, loaded::DATE AS day, count(*) AS versions
FROM sat_plan GROUP BY ALL HAVING count(*) > 1;
```

A date converted into an instant becomes midnight, and at midnight on the 10th nothing had arrived. At the end of the day, the answer is full. At noon, it would be basic. All three are "10 March".

The last query points to another danger. If the load column is of type date, these two versions tie. `ORDER BY loaded DESC LIMIT 1` picks one of them with no rule, and may pick the other tomorrow. Store the time, with its time zone, and write in the answer to the audit which instant was used.

# rodar
## The new source doesn't touch the tables, and still changes an answer
The challenge in the short part ended with "the old loads never noticed". That is true of the loads. For the queries, one caution is missing. In the challenge, the call centre knew CL1, who was already in the hub. This time, it also knows CL3, who only rang to ask the price.

```sql rodar
CREATE TABLE hub_customer AS SELECT * FROM (VALUES
  ('h1', 'CL1', 'app'), ('h2', 'CL2', 'app')) AS t(hk, customer, source);
CREATE TABLE sat_plan AS SELECT * FROM (VALUES
  ('h1', 'full', DATE '2026-03-01'), ('h2', 'basic', DATE '2026-03-01'),
  ('h2', 'full', DATE '2026-03-15')) AS t(hk, plan, loaded);
CREATE VIEW questions AS
SELECT (SELECT count(*) FROM hub_customer) AS customers_in_hub,
       (SELECT count(DISTINCT hk) FROM sat_plan) AS with_a_plan,
       (SELECT count(*) FROM sat_plan) AS plan_versions;

SELECT 'before' AS moment, * FROM questions;

CREATE TABLE sat_phone (hk VARCHAR, phone VARCHAR, loaded DATE);
INSERT INTO hub_customer VALUES ('h3', 'CL3', 'call centre');
INSERT INTO sat_phone VALUES
  ('h1', '5555', '2026-04-02'), ('h3', '7777', '2026-04-02');

SELECT 'after' AS moment, * FROM questions;
```

"How many customers do we have?" went from 2 to 3 on a night when nobody bought anything. Two questions stayed intact. The difference between them gives a theorem.

::: teorema What a new source can change
Suppose the new source's load creates tables of its own and, in the old ones, only adds rows to hubs. Then every query that reads only old links and satellites gives the same result. A query that reads a hub may gain rows. If it is built only from filters on values, joins and projections, it never loses any.
:::
::: demonstracao
A query is a function of the tables it reads. If none has changed, the result doesn't change, which gives the first part. For the second, filter, join and projection are **monotone** operations: each row of the result depends on the presence of certain input rows, and never on the absence of others. With more input rows, all the old ones are still justified.
:::

The condition on the form of the query isn't a detail. "Customers **without** a plan" uses an absence, and counts change in value. Those are the queries to review on the day a source comes in.

The repair is to decide where each question starts from. "How many customers do we have?" isn't a question for the hub. The hub knows how many codes have ever turned up here. Who has a contract is in a link, and who has a plan, in a satellite. That is the answer to the first bet: no, and the exception is precisely the hub.

## When splitting a satellite pays
The method suggests two splits: one satellite per source and, within it, one per pace of change, so that what is still isn't rewritten every time something restless moves [@giebler2019, p. 4]. The first prevents one source from overwriting another. The second is a calculation.

::: teorema Splitting by pace
One group of attributes takes $a$ bytes and changes $\lambda_a$ times a year. Another takes $b$ and changes $\lambda_b$ times. In $\gamma$ of those times, the two change together. Each row spends $c$ bytes on key, date and source. Two satellites write less than one when
$$ \lambda_a\, b + \lambda_b\, a \;>\; \gamma\,(a + b + c) $$
:::
::: demonstracao
With one satellite, there is one row per moment of change: $\lambda_a + \lambda_b - \gamma$ rows of $a + b + c$ bytes. With two, it is $\lambda_a(a + c) + \lambda_b(b + c)$. The first amount minus the second gives $\lambda_a b + \lambda_b a - \gamma(a + b + c)$.
:::

```python rodar
def written(calm, restless, together=0.0, key=40):
    (a, ra), (b, rb) = calm, restless
    one = (ra + rb - together) * (a + b + key)
    two = ra * (a + key) + rb * (b + key)
    return one, two


car = written((1600, 0.2), (16, 365))
form = written((60, 4), (40, 4), together=4)
for name, (one, two) in (("rental car", car), ("registration form", form)):
    print(f"{name:<18}one satellite {one:>9,.0f} bytes a year,", f"two {two:>7,.0f}")
```

```svg alt="In one satellite, the large description block repeats over eight days; in two, it appears once and only the thin strip repeats" legenda="The blue block is what hardly changes. In the single satellite, it is copied at every change of the yellow strip."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><text x="14" y="24" fill="#f472b6" font-size="16" text-anchor="start" font-weight="700">one satellite</text><text x="14" y="146" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">two satellites</text><rect x="14" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="14" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="14" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="61" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="61" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="61" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="108" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="108" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="108" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="155" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="155" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="155" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="202" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="202" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="202" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="249" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="249" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="249" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="296" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="296" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="296" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="343" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="343" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="343" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="14" y="156" width="38" height="58" rx="4" fill="#6aaeff"/><text x="64" y="178" fill="#6aaeff" font-size="15" text-anchor="start" font-weight="700">description: written once</text><text x="64" y="202" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">available: every day</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.2s" begin="0s" repeatCount="indefinite" path="M33 116H362"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.2s" begin="-1.6s" repeatCount="indefinite" path="M33 238H362"/></circle><text x="200" y="262" fill="#a9b7c6" font-size="15" text-anchor="middle">eight days, from left to right</text></svg>
```

The numbers are made up and leave out compression. The rental car has 1,600 bytes of description that hardly ever change and an availability that changes every day. Together, they write 29 times more. That is the answer to the third bet. On the registration form, both groups always change in the same visit to the counter. There, splitting writes **more** and adds a join as well.

The rule "split by pace" comes out of the formula with a caveat: what decides is $\gamma$, how many times the groups change together. Count that over a month of data before drawing the fourth satellite.

# linhas
## Line 2: the hub stores codes, and the world doesn't respect codes
The query starts from the hub, "who exists". What guarantees that one code is one person? Nothing in the model.

Bojičić and colleagues tell of two cases in Serbia. The public pension fund had two systems, in two cities, maintained with hardly any contact. The same person received two numbers, both valid. And in some cases the same number was given to more than one person [@bojicic2017, p. 174]. In the first case, the hub has two rows for one person. In the second, one row for two. The second is worse: the histories mix in the satellite, and no query can separate them afterwards.

What to do with each defect is in [aula:vault2]. The decision that two codes are the same person belongs to [aula:mestreerp]. Here is the test that comes before creating the hub: **ask two sources for twenty codes at random and find out, with whoever serves the public, whether they are the same twenty things.** It is an afternoon's work. The wrong hub costs you every satellite hanging from it.

## The link forgets how many there could be
The short part presents it as an advantage that the link accepts two holders without changing. Bojičić and colleagues show the other side of the same coin [@bojicic2017, p. 169-170].

::: teorema Cardinality doesn't survive
There are two source systems with different rules that produce exactly the same vault. So no query on the vault can find out the rule.
:::
::: demonstracao
System A forbids a second holder on the same policy. System B allows it. Take a day on which, in both, each policy has one holder, and the data is the same. The load reads data, not rules. It writes the same hubs, the same links and the same satellites. A query is a function of what is stored, so it gives the same answer in both cases.
:::

That is the answer to the second bet. The authors draw a strong conclusion from it: you can't go back from the vault to the source model, because the vault is semantically poorer [@bojicic2017, p. 170]. The **data** comes back. The **rules** don't.

The flexibility and the loss are the same property. The link doesn't break when the rule changes because it never knew about the rule. If the rule matters to someone, it needs to live somewhere else: written next to the link, with a date and an owner, and tested at each load. The test is in the exercises.

```svg alt="Two sources with different rules, one accepting a single holder and the other several, deliver the same pairs to the same link" legenda="The data that arrives is the same. Looking only at the link, you can't tell which of the two rules it came from."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><rect x="10" y="30" width="150" height="50" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85.0" y="60.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">at most one</text><rect x="10" y="150" width="150" height="50" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="85.0" y="180.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">several allowed</text><text x="85" y="20" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">source A</text><text x="85" y="140" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">source B</text><path d="M160 55L246 105M160 175L246 125" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><rect x="248" y="76" width="142" height="80" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="319" y="102" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">link</text><text x="319" y="124" fill="#e6edf3" font-size="15" text-anchor="middle">CL1, a7</text><text x="319" y="145" fill="#e6edf3" font-size="15" text-anchor="middle">CL2, a9</text><path d="M319 158V186" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><text x="319" y="206" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">which rule was it?</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.2s" begin="0s" repeatCount="indefinite" path="M160 55L246 105"/></circle><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2.2s" begin="-1.1s" repeatCount="indefinite" path="M160 175L246 125"/></circle></svg>
```

## A tie without a role counts wrong
An order has a billing address and a delivery address. A single link connects order and address. The two are often the same place.

```sql rodar
CREATE TABLE link_address AS SELECT * FROM (VALUES
  ('P1', 'Road A'), ('P2', 'Road B'), ('P2', 'Road C'))
  AS t(order_id, address);
CREATE TABLE link_by_role AS SELECT * FROM (VALUES
  ('P1', 'billing', 'Road A'), ('P1', 'delivery', 'Road A'),
  ('P2', 'billing', 'Road B'), ('P2', 'delivery', 'Road C'))
  AS t(order_id, role, address);

SELECT 'without role' AS model, order_id, count(*) AS row_count
FROM link_address GROUP BY order_id
UNION ALL
SELECT 'with role', order_id, count(*)
FROM link_by_role GROUP BY order_id
ORDER BY ALL;
```

In the link without a role, order P1 has one row and P2 has two. The link is a set, and the same pair doesn't go in twice. Anyone looking at P2 can't tell which road receives the bill. Giebler and colleagues met this case in finance, noted that the method's reference didn't cover it and preferred one link for each role [@giebler2019, p. 8].

The table with the `role` column, here, is a compact way of showing the two links together. The lesson is the one in [aula:grao]: before creating the link, complete the sentence "one row is...". "An order **billed** to an address" and "an order **delivered** to an address" are two sentences. And when the fact ties three things at once, the link has three keys, because three pairs don't rebuild it, as [aula:rel] proves.

## The end of the tie only shows if someone looks for the absence
CL1 is no longer a holder of policy a7. The source system doesn't send "it's over". It sends April's list, and CL1 isn't on it.

```sql rodar
CREATE TABLE list AS SELECT * FROM (VALUES
  (DATE '2026-03-01', 'a7', 'CL1'), (DATE '2026-03-01', 'a7', 'CL2'),
  (DATE '2026-04-01', 'a7', 'CL2'), (DATE '2026-04-01', 'a9', 'CL1')
) AS t(loaded, policy, customer);

CREATE TABLE link_holder AS
SELECT policy, customer, min(loaded) AS loaded
FROM list GROUP BY ALL;

SELECT * FROM link_holder ORDER BY ALL;

WITH days AS (SELECT DISTINCT loaded FROM list),
state AS (
  SELECT d.loaded, k.policy, k.customer,
    l.customer IS NOT NULL AS active
  FROM days AS d
  JOIN link_holder AS k ON k.loaded <= d.loaded
  LEFT JOIN list AS l ON l.loaded = d.loaded
    AND l.policy = k.policy AND l.customer = k.customer)
SELECT policy, customer, loaded, active
FROM state
QUALIFY active IS DISTINCT FROM lag(active) OVER (
  PARTITION BY policy, customer ORDER BY loaded)
ORDER BY ALL;
```

The first query shows three ties, and two of them belong to a7. Anyone counting holders from the link will say that the policy has two. The second builds a **satellite of the link**, with one row each time the tie appears or disappears: on 1 April, `false`. Robert Schiller's dissertation, from Rostock, lists this kind of satellite among the method's own: it serves to know until when a link was active [@schiller2016, p. 17].

The calculation has an assumption that needs to be written down: **each list arrives complete**. If the source sends only the changes, absence means nothing. And if a file arrives cut in half, half of the ties "end" that night. Compare the size of the list with the day before's prior to accepting a wave of endings.

## Line 5 and what "nothing is changed" lets through
The idea of this lesson says that nothing is changed. It is worth knowing that not every vault is like that. Schiller describes the satellite with a **load end date** and says that it is the only field that may be changed [@schiller2016, p. 16]. It is the same derived data as in [aula:scd]: the end of one version is the beginning of the next. Calculated in the query, with `lead()`, it does away with the `UPDATE`, and the table really can refuse changes.

If your vault stores the end date, the `UPDATE` permission exists, and the rule in the short part isn't in force. Restrict the permission to that column or start deriving it.

## Two sources disagree, and that is the model working
The app says that Ana's phone number ends in 5555. The call centre says 7777. In a dimension, one of the two wins at load time, and the other disappears. In the vault, each has its own satellite, and both stay.

Someone still needs to choose, and the choice is a rule with an owner: "the call centre's counts, because it was confirmed by voice; if it is more than a year old, the app's counts". It lives in the business layer, is calculated, and can change without a row of the raw layer moving. When it changes, you can say how many numbers the dashboard swapped because of the **rule**, and how many because of the **data**. None of the other models answers that without extra work.

Who decides whose word is final is in [aula:fonteverdade]. The vault postpones the question. A team that postpones and never comes back has a tidy storeroom.

# quebre
## Forbidding `UPDATE` prevents the accident, not the fraud
The repair in the short part takes the permission to change away from the load routine. That solves the mistake of whoever wanted to save space. What is missing is how far it goes.

Whoever administers the database can still do everything. The load date is written by one of the company's own programs. Giebler and colleagues report that the finance area valued the vault for making it possible to detect tampering with sensitive data [@giebler2019, p. 7]. The sentence holds for tampering **at the source**: if a balance changes in the source system, the satellite shows the before and the after. Against someone who alters the vault itself, the model offers nothing. For that there are chained records with an outside witness, and [aula:controleevidencia] shows how they work and where they fail.

Write the promise at its proper size: "this history shows what the sources sent us, according to our clock". That is a lot. It isn't a registry office.

## Perfect form passes every test
Heli Helskyaho and colleagues created 20 measures to assess whether a model follows the rules of Data Vault 2.0. Does each hub have one key? Does each satellite have at least two columns in its key? Does each link refer to two hubs or more? They tested five models of the same four-table database, one made by hand and four generated by a language model. The order of quality matched the one given by a human expert [@helskyaho2024, p. 5 to 8 and 13].

Andreea Vines and colleagues went further and set four language models to generate vaults, with 14 rules and two penalties. All the results were acceptable or better [@vines2025, p. 9, 10 and 22].

Read the list of rules in the two studies looking for these questions: does the chosen code identify the thing? Did "holder" and "beneficiary" become the same link? Is the app's CL2 the call centre's CL2? None of them is there. The rules check the **form**. Vines's group itself states that it assessed mainly the conformity of the schema, with few datasets, and that human oversight remains essential [@vines2025, p. 22].

The remark belongs to this lesson, and doesn't belittle the studies: checking form by machine frees time for what only people can check. The danger is treating the score as approval of the model.

## Five vaults that look right
| What you see | What is wrong | How to find out |
|---|---|---|
| One hub per source table | the sources don't meet anywhere | count hubs that receive from a single source |
| "Customers" counted in the hub | codes that only passed through become customers | compare with who has an active contract |
| A link with no satellite for the end | eternal ties | ask for the ones that ended last month |
| One satellite with all the sources mixed | the "most recent" version jumps from one source to another | look at the source of consecutive versions of the same key |
| Personal data scattered over several satellites | nobody can fulfil a request for erasure | choose a person and list where they appear |

The last one is the one that costs later. Putting personal data in a satellite of its own, as the short part suggests, helps you restrict and erase. What to do when erasing contradicts "nothing is erased" is in [aula:medallion] and in [aula:titular].

## "What did the company know on 10 March?"
The Waterside Wheel, the people and the numbers in this scene are fictional.

On Saturday 14 March, the big wheel stopped with 60 people up in the air. It took three hours to bring the last one down. Nobody was hurt. On Monday, Nívea, from audit, asked the question in the heading.

Graça looks after the vault. The query is the one in this lesson, and the answer came in seconds: on 10 March, at 02:14, the reading "temperature above warning" arrived from the axle sensor. With date, time and source.

Nívea thanked her and wrote in her draft: "the company knew about the defect four days earlier".

Tobias, head of maintenance, read the sentence and went white. He had known nothing. The director, Heitor, rang Graça that evening. He didn't ask for anything scandalous, in his own mind: "that reading only started to count for us on the 12th, when it reached the dashboard. Put the dashboard's date on that record, or they'll crucify Tobias for something he never even saw".

### Everyone wants something fair
**Heitor** wants to protect a decent man from an unfair sentence. There is also something he didn't say: in January, Tobias asked for money to recalibrate the sensors, which were warning too often, and Heitor put it off to the next half-year.

**Nívea** has a deadline and a piece of evidence with a stamp on it. She isn't looking for a culprit. She wants the next stoppage not to happen, and a strong sentence helps to get money.

**Tobias** is afraid and angry, and can't speak of one without seeming to speak of the other.

**Graça** knows that changing the date would destroy the history for good, including for the questions in which it would defend someone. And she sees that the correct query, delivered on its own, is going to do harm. She has something to lose too: the dashboard runs two days late because the load of the star is hers.

### The load date belongs to a system, not to a person
"The company knew" put four moments into one word.

```sql rodar
CREATE TABLE clock AS SELECT * FROM (VALUES
  (1, 'sensor measured', TIMESTAMP '2026-03-10 01:58'),
  (2, 'entered the satellite', TIMESTAMP '2026-03-10 02:14'),
  (3, 'reached the dashboard', TIMESTAMP '2026-03-12 06:00'),
  (4, 'someone opened the screen', NULL)) AS t(seq, moment, at_time);

SELECT moment, at_time, round(date_diff('minute',
  min(at_time) OVER (), at_time) / 60, 1) AS hours_later
FROM clock ORDER BY seq;

CREATE TABLE warning AS
SELECT i AS warning, i = 41 AS stopped FROM range(1, 42) AS t(i);

SELECT count(*) AS equal_warnings,
       count(*) FILTER (WHERE stopped) AS followed_by_stoppage,
       round(100.0 * avg(stopped::INTEGER), 1) AS per_cent
FROM warning;
```

```svg alt="Four moments: the sensor measured and the satellite received on the 10th; the dashboard showed it on the 12th; there is no record of when someone saw it" legenda="Each line is a different clock. The word “knew” lumped the four together. The dashed line doesn't mean nobody saw it: it means nobody writes it down."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="24" y="30" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">sensor measured</text><text x="384" y="30" fill="#e6edf3" font-size="15" text-anchor="end">10 Mar, 01:58</text><path d="M28 48H376" stroke="#2b3644" stroke-width="3"/><path d="M28 48H28" stroke="#6aaeff" stroke-width="5"/><circle cx="28" cy="48" r="8" fill="#6aaeff"/><text x="24" y="88" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">entered the satellite</text><text x="384" y="88" fill="#e6edf3" font-size="15" text-anchor="end">10 Mar, 02:14</text><path d="M28 106H376" stroke="#2b3644" stroke-width="3"/><path d="M28 106H44" stroke="#34d399" stroke-width="5"/><circle cx="44" cy="106" r="8" fill="#34d399"/><text x="24" y="146" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">reached the dashboard</text><text x="384" y="146" fill="#e6edf3" font-size="15" text-anchor="end">12 Mar, 06:00</text><path d="M28 164H376" stroke="#2b3644" stroke-width="3"/><path d="M28 164H300" stroke="#facc15" stroke-width="5"/><circle cx="300" cy="164" r="8" fill="#facc15"/><text x="24" y="204" fill="#fb8b8b" font-size="16" text-anchor="start" font-weight="700">someone saw it</text><text x="384" y="204" fill="#e6edf3" font-size="15" text-anchor="end">no record</text><path d="M28 222H376" stroke="#2b3644" stroke-width="3"/><path d="M28 222H376" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 7"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.5s" begin="0s" repeatCount="indefinite" path="M28 164H300"/></circle></svg>
```

The last moment is empty, and that doesn't mean nobody opened it. It means nobody records it. The second query brings what Nívea's sentence lacked: in the previous four weeks, the same sensor had given 41 identical warnings. Forty came to nothing.

This doesn't absolve anyone. A sensor that is wrong 40 times out of 41 is a problem that someone knew about. It is another problem, with another owner.

### Once it has happened, the warning seems to have shouted
Kim Kamin and Jeffrey Rachlinski gave people the same case: should a city spend money to protect itself from a flood? One group decided without knowing the future. Three quarters thought the flood too unlikely to justify the expense. Another group received the case after the flood, in the form of a trial. The majority considered the same choice negligent. The procedure the authors tried in order to reduce the bias made no significant difference [@kamin1995].

Aileen Oeberst and Ingke Goeckenjan took the question to people who do this for a living. Judges who knew the outcome found the harm more foreseeable, and that led them to affirm negligence more often. The authors point out that the evidence with judges was sparse and inconsistent [@oeberst2016].

And the size? A meta-analysis of 95 studies found an average effect of 0.39 standard deviations. It was smaller in real cases than in almanac questions. And the studies that tried to reduce it didn't obtain smaller effects [@guilbault2004]. We read all three only in the abstract.

The bridge to the big wheel is ours. The studies don't say that the warning was weak. They say that Nívea, knowing about the stoppage, is the least suitable person to judge on her own whether it was strong. The 40 earlier warnings are the way to give her back what could be seen **before**.

### The record stays, and the answer grows
Graça said no to Heitor, with the short reason: "if I change that date today, the next time the record defends Tobias nobody will believe it". And she offered something else.

The next day, she sent Nívea the table of the four moments, the count of the 41 warnings and a sentence at the top: "the **system received** the reading on 10 March; there is no record of when a **person** saw it". She also included the line that hurt her: the dashboard runs up to 52 hours late, and the load is mine. Before sending it, she told Tobias what was going into the text, including the January request, which he himself authorised her to mention.

The report came out without the word "knew". The recommendation became a double one: recalibrate the sensor and record when a warning is read.

It didn't come free. Heitor had to explain the postponed request to the partners, and was short with Graça for weeks. Tobias's team gained an "I've seen the warning" button, one more task in a short shift. He accepted on one condition, which went into the text: the record keeps the **shift**, not the name, and serves to measure the warning, not the person. And the dashboard's load became daily, which cost Graça two nights on call a month.

::: exercicio The sentence that fits the evidence
A vaccine transport company finds out that a batch went above its temperature. The board asks: "since when did we know?". In the satellite, the reading arrived on Tuesday at 04:00. The analyst opened the file on Thursday. Write the answer in up to six lines.
:::
::: solucao
One version: "We received the reading on Tuesday, at 04:00, automatically. A person opened it on Thursday, at 09:00. Between the two, no alert was sent, because today the system doesn't send one. During the week there were another 12 readings above the limit, and I haven't yet checked how many were real. Both dates can be verified; I'm sending the query. The urgent decision is another one: the batch must be held until quality assesses it, and I have already asked for that."

**Marking, from 0 to 5.** Separates receiving from seeing, with both times (1). States the failure of the process without naming a culprit (1). Brings the similar warnings, or says that they still need counting (1). Offers the evidence (1). Puts first, or at least includes, the protection of whoever would receive the vaccine (1). Two points off for answering only "since Thursday": it is the most comfortable date, and it hides the other.
:::

**One step up.** A principal adds a line of definition to every record used in an audit: "this is the date of what?". And they distrust an answer that arrives in seconds to a question containing the word "knew". Whoever is in charge reads the January request. A warning that rings 41 times a month was, in practice, switched off by whoever postponed the calibration, not by whoever stopped looking. Heitor wanted to correct the date because it was the only repair that fitted into a phone call.

::: limite Where the evidence is weak
The model is defended mainly by those who teach it and use it. The most quoted field study comes from a single company [@giebler2019], and the test by Nogueira and colleagues used a small collection, of a few hundred items [@nogueira2018, p. 5 of the manuscript]. The comparison by Bojičić and colleagues is conceptual, and serves as the basis for the model they themselves propose. The proofs in this lesson hold for the model as defined here, not for every variation of it.
:::

# agora
## Exercises from basic to qualifying level
::: exercicio Hub, link or satellite?
A tool library lends drills and saws. Say where each thing lives: (a) the drill's asset number; (b) the drill's colour; (c) the loan of a tool to a person; (d) the date the tool is due back; (e) the fact that each tool can only be with one person at a time.
:::
::: solucao
(a) The tool hub. (b) The tool's satellite. (c) It depends on the sentence. If the same person can borrow the same drill twice, the pair (person, tool) doesn't tell the loans apart: either the loan has a number of its own and becomes a hub, or the link carries that number too. (d) The satellite of the link, or of the loan hub. (e) In none of the three. It is a rule, and the vault forgets it. It goes into the written definition and into a test.
:::

::: exercicio What changes with the new source?
A source called "promotions" enters the vault, bringing codes for people who left their contact details at a fair. It adds rows to `hub_person` and creates `sat_contact`. Say what happens to each query: (a) active contracts by city, starting from the contract link; (b) total people in the hub; (c) people without a contract; (d) the latest version of each person's address, from the address satellite.
:::
::: solucao
(a) and (d) don't change: they read only old links and satellites. (b) grows. (c) grows, and it is the most dangerous. "Without a contract" was a list of lost customers, used for a win-back campaign. Now it includes people who were never customers. The query uses an absence, and so the theorem doesn't protect it.

The repair for (c) is to say what the universe is: "people who **once had** a contract and don't have an active one".
:::

::: exercicio Split or not?
A property satellite has a description of 500 bytes, which changes once a year, and a price of 10 bytes, which changes 12 times. One of the price changes happens together with the description's. The key takes 40 bytes. Is it worth splitting? And what if the agent always rewrote the description when changing the price?
:::
::: solucao
$\lambda_a b + \lambda_b a = 1 \cdot 10 + 12 \cdot 500 = 6{,}010$. On the other side, $\gamma(a + b + c) = 1 \cdot 550 = 550$. It is worth it: one satellite writes $12 \cdot 550 = 6{,}600$ bytes a year, and two write $540 + 12 \cdot 50 = 1{,}140$.

If the description always changed together, there would be 12 changes on both sides, all together: $12 \cdot 10 + 12 \cdot 500 = 6{,}120$ against $12 \cdot 550 = 6{,}600$. It isn't worth it. Notice that the attributes are the same. What changed was one person's habit.
:::

::: exercicio Give the lost rule back
The source system guarantees a single active holder per policy. Write the test that flags the policy that breaks the rule, from a satellite of ties with one row per change.
:::
::: solucao
```sql rodar
CREATE TABLE tie AS SELECT * FROM (VALUES
  ('a7', 'CL1', DATE '2026-03-01', true),
  ('a7', 'CL2', DATE '2026-03-01', true),
  ('a7', 'CL1', DATE '2026-04-01', false),
  ('a9', 'CL1', DATE '2026-04-01', true),
  ('a9', 'CL3', DATE '2026-05-01', true)
) AS t(policy, customer, loaded, active);

WITH latest AS (
  SELECT * FROM tie
  QUALIFY row_number() OVER (
    PARTITION BY policy, customer ORDER BY loaded DESC) = 1)
SELECT policy, count(*) AS holders,
       list(customer ORDER BY customer) AS who
FROM latest WHERE active
GROUP BY policy HAVING count(*) > 1;
```
Policy a7 had two holders in March and has one today, so it doesn't appear. Policy a9 does. Before calling it an error, ask whether the rule changed at the source in May. If it did, the vault bore the change without complaint, and the test was the one that broke the news.
:::

::: exercicio Can the answer about the past change?
Prove that, if the satellite only receives rows and every new row has a load instant later than those already stored, the answer "latest version up to instant $d$" never changes again once a load later than $d$ has been stored. Then show two real situations in which it does change.
:::
::: solucao
Let $L_d$ be the set of rows loaded up to $d$. Once a row with a load later than $d$ is stored, every future row will have a later load still, and so later than $d$. Then $L_d$ gains no rows. As nothing is erased or changed, it loses none either. The answer is a function of $L_d$, and stays fixed. The instants are distinct, so the latest version is unique.

**It changes** when someone reloads an old file with the old date, which breaks the assumption of increasing instants. And it changes when there is a tie: with the column of type date, two versions from the same day are both "the latest", and the database chooses. A third: a request to erase personal data was fulfilled. That one is legitimate, and the record of the process needs to explain why today's answer differs from yesterday's.
:::

::: exercicio Qualifying level: three veterinary clinics
A fictional network has brought together three veterinary clinics. (1) Each one has its own **animal** code; two use the microchip number when there is one, and 40% of the animals have no chip. (2) An animal may have several carers; in clinic B's system, the field accepts only one, and reception writes the second in the notes. (3) The professional council asked, last year, for the history of a treatment "as it was recorded at the time". (4) Weight is measured at each visit; the breed hardly ever changes. (5) One carer has asked for her data to be erased, and the animal is still in treatment with the other carer. (6) There are two people in the data team.

Design the hubs, links and satellites. Say which rule is lost, what doesn't go into the vault and what you would ask first.
:::
::: solucao
**Animal hub.** The chip is a good key where it exists, and it is missing in 40% of cases. Using it as the only key leaves 40% out. One defensible answer: the clinic's code together with the clinic, and an equivalence link "this is the same animal", with a date and who stated it, filled in by the chip or by a person. The price is that, until someone links them, an animal treated at two clinics is two.

**Person hub and carer link**, with a satellite for start and end. Clinic B brings only one carer, and the vault doesn't show that the other is missing. That gets written down next to the link. Extracting the second name from the notes is a hypothesis, and goes into the business layer, marked as such.

**Satellites.** Weight is a measurement from a visit: it belongs to the visit, which deserves a hub or link of its own, not to a satellite of the animal. Breed goes in the animal's satellite, one per clinic, because they disagree.

**The carer.** Her personal data sits in a separate satellite, and the tie with the animal also identifies her. The clinical history belongs to the animal and has its own retention period. What to erase, keep or anonymise is a decision for the person responsible for data protection, with the legal team. The design only needs to make the decision possible to carry out.

**Lost rule.** "One carer" in B, and any limit the others have.

**Does it really need a vault?** Three sources, two people, one request for history in a year. A raw file with dates and a dimension with versions may do the job. Anyone who answers "no" with this argument is as right as anyone who designs it.

**Would ask first.** Who, in each clinic, can say whether two records are the same animal? Was the council's request about what the system received or about what the vet saw?

**Marking, from 0 to 10.** Deals with the missing chip and proposes equivalence with an author (2). Gives the tie an end (1). Recognises that weight isn't an attribute of the animal (1). Separates the carer's data and sends the decision to whoever is responsible (2). Says which rule was lost and where to keep it (1). Questions the need for the vault (2). Distinguishes receiving from seeing (1).
:::

## Research that fits in three weeks
**Question.** When someone uses the load date to answer "when did we know?", how far apart are the system's date and a person's?

**Method.** Choose a type of record that someone ought to look at: a complaint, a warning, a returned order. For thirty recent cases, note three instants: it entered the database, it appeared on the screen, a person acted. The third comes from a message, a ticket or a conversation.

**Data.** Thirty sets of three, with the source of each instant. Count how many times the third couldn't be found: that number is already a result.

**Threats.** Cases that became problems leave more of a trail than the others, so draw them by lot instead of choosing the ones people remember. Asking "when did you see it?" after the outcome invites memory to tidy itself up.

**Care.** Agree beforehand that the study measures the warning's path, and publish by type of record, never by person.

# lembrar
## What is proof, what was observed and what is a choice
| Statement | What kind it is |
|---|---|
| A new source doesn't alter queries that read only old links and satellites | proved in this lesson |
| Queries on the hub may grow, and those that use an absence may change their meaning | proved, and shown in an example |
| Cardinality rules from the source can't be recovered | proved here; the loss had been pointed out by Bojičić and colleagues [@bojicic2017] |
| Splitting by pace pays when the groups seldom change together | proved, leaving out compression |
| The method didn't cover roles, ambiguous codes or borderline rules | observed in one company [@giebler2019] |
| Those who know the outcome find the risk more foreseeable | measured many times, with a modest average effect [@guilbault2004] |
| Which source has the final word | a choice, and it needs an owner |

**How far we read.** Of this lesson's 9 works, three were read only in the abstract: those by Kamin and Rachlinski, Oeberst and Goeckenjan, and Guilbault and colleagues. The method's reference book is paid and wasn't read; what we say about its rules comes from those who describe them in an open article or dissertation.

::: debate Is storing everything prudence or postponement?
**Prudence.** Whoever discards before storing decides for people who haven't asked yet. The single version of the facts lets you redo the choice when the rule changes [@bojicic2017, p. 172].

**Postponement.** Storing three phone numbers doesn't tell you which to call. The layer that decides is optional in the method [@giebler2019, p. 4], and what is optional tends to wait. Meanwhile, each dashboard chooses in its own way, and the contradiction goes back into the hands of whoever is querying.

**What would settle it.** Ask, for each pair of sources that disagrees, who chooses and where the choice is written. If the answer exists, the vault is a memory. If it doesn't, it is a queue.
:::

## Open questions
::: aberto Measuring whether the key is right
The quality measures published for Data Vault check the form [@helskyaho2024; @vines2025]. One is missing that says whether the hub represents the right thing. **How to investigate:** draw a hundred codes present in two sources, ask two people from the business to say whether they are the same object and compare with what the hub states. **Threat:** whoever judges may use the code itself as a clue. **Would change the conclusion:** if the score for form and the correctness of the key go together, the score works as a first screening.
:::

::: aberto Keeping the rule together with the data
If cardinality is lost, what else is lost, and how much does it cost to keep it? Bojičić and colleagues propose another model to reduce the loss [@bojicic2017]. **How to investigate:** store the source's schema at each load as one more source and check, over a year, how many changes of rule it would have revealed before a test failed. **Threat:** many rules live on the screen, not in the schema.
:::

::: aberto An audit answer that doesn't mislead
We didn't find, in this search, a study comparing how people judge a case when they receive only the load date and when they receive the four moments and the count of warnings. **How to investigate:** the same case in two versions, with readers assigned by lot. **Threat:** attempts to reduce hindsight bias have been failing [@guilbault2004], and the result may be null. It would be useful to know.
:::

## For Monday
Open a table with history and choose the most used date column. Complete the sentence: "this is the date on which ____ ____". Who did what? The sensor, the load, the dashboard or a person?

Then choose a tie and ask: if it ended yesterday, where does that show?

The next step is [aula:vault2], with the calculated key, the repeatable load and the query as of a date. To decide whether your case needs all this, go to [aula:quandovault].
