# ideia
## Conforming means agreeing about each member, not about the names
In the first pass, districts written in two ways failed to meet. The defect gave itself away: no row had both numbers. This part deals with the case that doesn't give itself away, where the names are the same and the dashboard comes out complete and wrong.

::: definicao Conformed attribute
Two processes, $A$ and $B$, describe the same set of members $M$ (patients, products, shops). Process $A$ uses the function $a: M \to V$, which gives each member a value, for example the district. Process $B$ uses $b: M \to V$. The attribute is **conformed** between the two when $a(m) = b(m)$ for every member $m$ that appears in either of the facts.
:::

The definition doesn't mention the column's name or the list of values. It asks both sides to put **the same person in the same place**.

The Kimball Group's text says that two dimensions conform when the attributes have the same column names and the same domain contents [@kimballconforme]. Taken literally, "domain contents" could be only the list of allowed values. That reading is too weak, and the next part shows a case in which it approves a dashboard that reverses the order of the districts. The member-by-member reading is this lesson's, and we believe it is the one the method intends.

## The word was born in practice, and research both tightened and loosened it
To **drill across** is to run a separate query on each fact table, with the same conformed attributes as row headers, and then align the results [@kimballdrill]. The conformed dimension is what makes that alignment possible.

Two lines of research worked on the idea, in opposite directions.

**More rigour.** Luca Cabibbo and Riccardo Torlone started from a hard situation: data marts that already exist, built by teams that never spoke. They proposed a notion of **compatibility** between dimensions, studied its properties and tied it to the validity of the queries that cross facts. We read only the abstract [@cabibbo2004].

**More slack.** Alberto Abelló, in a doctoral thesis in Catalonia, considers that requiring the members to coincide exactly is a needless restriction. For him, what is needed is that the members chosen on one side **determine** members on the other. He describes four relationships that allow this: one dimension derived from the other, one more general than the other, two associated, and one that comes from the other along a process [@abello2002, p. 73 to 75 of the PDF].

The two positions fit together. The first says when the crossing is valid. The second reminds us that there is more than one way to get there.

## Four degrees of agreement, from the cheapest to the dearest to use
| Degree | What exists | What can be crossed | What it costs |
|---|---|---|---|
| The same table | both areas read the same dimension | any attribute in it | negotiating and keeping an owner |
| A subset | one area uses only part of the members or columns | whatever is in the subset | checking that the subset comes from the main table |
| One level up | the areas differ on the district and agree on the region | from the region upwards | lost detail |
| A bridge | each area keeps its own, with a table that links them | whatever the bridge covers, with error | maintaining the bridge and declaring the error |

The division is this lesson's own. It serves one question in a meeting: **which degree does this decision need?** It is hardly ever the first one for every attribute.

## The matrix records agreements, not tables
The bus matrix puts business processes in the rows and dimensions in the columns. The Kimball Group recommends reading it both ways: by row, to see whether a dimension is well defined for that process, and by column, to see where it needs to be conformed. It also recommends using it to agree priorities with management, delivering one row at a time [@kimballmatriz].

Notice what it does **not** say: at which level the areas agree, who decides when they disagree and since when. A mark in a cell means "uses patient". It doesn't mean "uses the same patient". A matrix full of marks may describe five different registers.

## Neighbours that solve something else
- **Master register**, in [aula:mestreerp]: decides whether two records are the same company. Conforming takes that answer for granted.
- **Canonical model**, in [aula:canonico]: a common format for messages between systems. Here the agreement is about what each member is, at the moment of analysis.
- **Metric definition**, in [aula:glossario] and [aula:semantica]: says what a "completed visit" is. Two processes can have the perfect dimension and count different things.
- **Bounded context**, in [aula:contexto2]: argues that each area should have its own model. Conforming a few attributes is what lets you keep the models apart and still compare.
- **Star, snowflake and corporate factory**, in [aula:estrelafloco]: discusses when to negotiate everything beforehand or process by process.

# imagine
## The underground map gets the station right and hides who paints the sign
The station with a single name shows what matters: the meeting point was agreed before anyone needed it.

The image misleads in three ways.

**On the underground, the station is a place.** If the signs differ, you can get off and look. In a dimension, nobody sees the mistake on the platform. The dashboard shows "Centre" on both sides, and only the list of people would reveal that they are different people.

**Some stations are linked by a long corridor.** The names are different, and a tunnel leads from one to the other. That is the bridge between two lists. It works, it takes time, and on a day of repairs someone gets lost.

**Somebody paints the signs.** Passengers never think about it. When a station changes its name, a team replaces signs, maps and recordings. In data, the question "who changes the signs?" tends to go unanswered until the day of the change.

# preveja
## The error you can see protects you; the one you can't see makes the decision
In the lesson, `CENTRE` and `Centre` produced empty rows. Many people learn from this that conforming means tidying text: capitals, accents, abbreviations. After the cleaning, the rows meet, and the relief feels like proof.

Cleaning solves the meeting of the **words**. It may even make things worse: before, two incompatible lists refused to join. Afterwards, they join.

## Three bets before you go on
1. Both areas use exactly the same list of districts. What chance is there that the **order** of the districts comes out reversed on the dashboard?
2. The areas disagree about the district of half the patients. Can anything still be compared?
3. A common list saves six hours a week across the three areas and takes three hours to maintain. Will it exist?

The answers are in the next parts. The third is the one that most surprises people who design systems.

# rodar
## Same list of districts, order reversed
All the cases in this lesson are fictional. The clinic records the district where the patient **lives**. The pharmacy records the district where they **collect** the medicine. Both columns are called `district` and accept the same two values.

::: experimento Where is more medicine used per visit?
The last column redoes the sum with the clinic's district on both sides.
```sql rodar
CREATE TABLE patients AS SELECT * FROM (VALUES
  (1, 'Lake', 'Lake', 40, 30), (2, 'Lake', 'Centre', 10, 60),
  (3, 'Centre', 'Centre', 90, 80), (4, 'Centre', 'Lake', 60, 10)
) AS t(id, clinic_district, pharmacy_district, visits, boxes);

WITH a AS (
  SELECT clinic_district AS district, sum(visits) AS visits
  FROM patients GROUP BY 1
), f AS (
  SELECT pharmacy_district AS district, sum(boxes) AS boxes
  FROM patients GROUP BY 1
), fair AS (
  SELECT clinic_district AS district, sum(boxes) AS conformed
  FROM patients GROUP BY 1
)
SELECT district, visits, boxes,
  round(boxes / visits, 2) AS ratio,
  conformed,
  round(conformed / visits, 2) AS conformed_ratio
FROM a JOIN f USING (district) JOIN fair USING (district)
ORDER BY district;
```
:::

According to the dashboard, Centre uses more medicine per visit, 0.93 against 0.80. With the same district on both sides, Lake uses three times as much as Centre, 1.80 against 0.60. The totals match, 200 visits and 180 boxes. No empty row was left. No text test would flag anything.

```svg alt="Two lines that cross: on the dashboard, Centre 0.93 and Lake 0.80; with the same district on both sides, Lake 1.80 and Centre 0.60" legenda="On the left, what the dashboard shows. On the right, the sum with the same district in both facts. The lines cross: the order of the districts flips."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="110" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">on the dashboard</text><text x="290" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">same district</text><path d="M110 36V214M290 36V214" stroke="#a9b7c6" stroke-width="2"/><path d="M110 135.6L290 47.6" stroke="#34d399" stroke-width="5" stroke-linecap="round"/><circle cx="110" cy="135.6" r="8" fill="#34d399"/><circle cx="290" cy="47.6" r="8" fill="#34d399"/><text x="98" y="151.6" fill="#34d399" font-size="16" text-anchor="end" font-weight="700">Lake 0.80</text><text x="302" y="53.599999999999994" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">Lake 1.80</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="0s" repeatCount="indefinite" path="M110 135.6L290 47.6"/></circle><path d="M110 124.2L290 153.2" stroke="#6aaeff" stroke-width="5" stroke-linecap="round"/><circle cx="110" cy="124.2" r="8" fill="#6aaeff"/><circle cx="290" cy="153.2" r="8" fill="#6aaeff"/><text x="98" y="120.16" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">Centre 0.93</text><text x="302" y="159.2" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">Centre 0.60</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-1.5s" repeatCount="indefinite" path="M110 124.2L290 153.2"/></circle><text x="200" y="238" fill="#a9b7c6" font-size="15" text-anchor="middle">boxes per visit</text></svg>
```

Neither area made a mistake. Both columns have a good definition, and they are **different** definitions with the same name. The repair starts by renaming: `home_district` and `pickup_district`. Only then does it make sense to ask which of them the comparison should use.

## The crossing is reliable exactly when the members agree
::: teorema Condition for crossing
Let $x_m$ and $y_m$ be the values of the two facts for member $m$. Row $v$ of the crossing shows $X_v = \sum_{a(m)=v} x_m$ and $Y_v = \sum_{b(m)=v} y_m$. The two numbers in every row refer to the same group of members, whatever $x$ and $y$ are, if and only if $a = b$ on $M$.
:::
::: demonstracao
**If** $a = b$, the sets $\{m : a(m) = v\}$ and $\{m : b(m) = v\}$ are equal for every $v$. **Only if**: suppose $a(m) \neq b(m)$ for some $m$. Take facts in which only that member has a value, $x_m = y_m = 1$. Row $a(m)$ shows 1 and 0, row $b(m)$ shows 0 and 1, and the group on each side is a different one.
:::

The proof also says why looking at the list of values is no use. The functions $a$ and $b$ in the experiment cover the same two districts, and no sum over the list notices the difference. Only the member-by-member comparison does.

## Agreement travels up the hierarchy, and not always down
Here is the answer to the second bet, and it is good news.

::: teorema Conformity goes up
Let $h: V \to W$ be the rule that takes each district to its region. If $a = b$, then $h \circ a = h \circ b$. The converse doesn't hold: there can be agreement on the region without agreement on the district.
:::
::: demonstracao
If $a(m) = b(m)$, applying $h$ to both sides keeps the equality. For the converse, take a member with $a(m) = $ Lake and $b(m) = $ Shore, both in the East region. The regions coincide, and the districts don't.
:::

::: experimento At which level do the areas agree?
Each area has its own dimension. The query compares member by member and also counts whoever exists on one side only.
```sql rodar
CREATE TABLE at_clinic AS SELECT * FROM (VALUES
  (1, 'Lake', 'East'), (2, 'Lake', 'East'),
  (3, 'Centre', 'West'), (4, 'Centre', 'West'),
  (5, 'Hill', 'East')
) AS t(id, district, region);
CREATE TABLE at_pharmacy AS SELECT * FROM (VALUES
  (1, 'Lake', 'East'), (2, 'Shore', 'East'),
  (3, 'Centre', 'West'), (4, 'Square', 'West'),
  (6, 'Hill', 'East')
) AS t(id, district, region);

SELECT
  count(*) FILTER (f.id IS NULL) AS clinic_only,
  count(*) FILTER (c.id IS NULL) AS pharmacy_only,
  count(*) FILTER (c.id = f.id) AS shared,
  count(*) FILTER (c.district = f.district) AS same_district,
  count(*) FILTER (c.region = f.region) AS same_region
FROM at_clinic AS c FULL JOIN at_pharmacy AS f USING (id);
```
:::

```svg alt="Four patients: for two, clinic and pharmacy give the same district; for the other two, different districts of the same region" legenda="Each column is a patient. In each pair, the clinic's district is on top and the pharmacy's below. Going up to the region, the difference disappears."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="200" y="24" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">region: 4 of 4 agree</text><rect x="70" y="34" width="110" height="34" rx="7" fill="#34d399"/><text x="125.0" y="57" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">East</text><rect x="222" y="34" width="110" height="34" rx="7" fill="#34d399"/><text x="277.0" y="57" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">West</text><path d="M53 118L125 68" stroke="#a9b7c6" stroke-width="2"/><rect x="8" y="118" width="90" height="34" rx="7" fill="#6aaeff"/><text x="53.0" y="141" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Lake</text><rect x="8" y="166" width="90" height="34" rx="7" fill="#6aaeff"/><text x="53.0" y="189" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Lake</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0.0s" repeatCount="indefinite" path="M53 118L125 68"/></circle><text x="53" y="222" fill="#6aaeff" font-size="15" text-anchor="middle">same</text><path d="M151 118L125 68" stroke="#a9b7c6" stroke-width="2"/><rect x="106" y="118" width="90" height="34" rx="7" fill="#6aaeff"/><text x="151.0" y="141" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Lake</text><rect x="106" y="166" width="90" height="34" rx="7" fill="#fb8b8b"/><text x="151.0" y="189" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Shore</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0.6s" repeatCount="indefinite" path="M151 118L125 68"/></circle><text x="151" y="222" fill="#fb8b8b" font-size="15" text-anchor="middle">differs</text><path d="M249 118L277 68" stroke="#a9b7c6" stroke-width="2"/><rect x="204" y="118" width="90" height="34" rx="7" fill="#6aaeff"/><text x="249.0" y="141" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Centre</text><rect x="204" y="166" width="90" height="34" rx="7" fill="#6aaeff"/><text x="249.0" y="189" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Centre</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1.2s" repeatCount="indefinite" path="M249 118L277 68"/></circle><text x="249" y="222" fill="#6aaeff" font-size="15" text-anchor="middle">same</text><path d="M347 118L277 68" stroke="#a9b7c6" stroke-width="2"/><rect x="302" y="118" width="90" height="34" rx="7" fill="#6aaeff"/><text x="347.0" y="141" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Centre</text><rect x="302" y="166" width="90" height="34" rx="7" fill="#fb8b8b"/><text x="347.0" y="189" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Square</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1.7999999999999998s" repeatCount="indefinite" path="M347 118L277 68"/></circle><text x="347" y="222" fill="#fb8b8b" font-size="15" text-anchor="middle">differs</text><text x="200" y="246" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">district: 2 of 4 agree</text></svg>
```

On the district, half the shared patients disagree. On the region, all of them agree. The comparison by region can go out today, and the one by district waits. This is the slack Abelló spoke of: rolling both sides up to a common level [@abello2002, p. 73 of the PDF].

It changes the meeting. Instead of "we need to unify the districts", the sentence becomes "does this week's decision need the district or the region?". If it is the region, the agreement already exists.

Marius-Octavian Olaru and Maurizio Vincini, of the University of Modena, use the same structure for the opposite journey. If the two dimensions agree on the city and only one knows the region, the region can be copied to the other. In their example, a city that exists only on the receiving side is left without a region, because there is nowhere to take the information from [@olaru2012, p. 282, 283].

## Small disagreements multiply when attributes are combined
A dashboard crosses by district, age band and health plan at once. Each attribute has 98% agreement. How many members land in the right row?

::: teorema Joint agreement
If each of $k$ attributes agrees on a fraction $p_1, \dots, p_k$ of the members, the fraction that agrees on **all of them** lies between $\max(0,\ 1 - \sum_i (1 - p_i))$ and $\min_i p_i$. If the disagreements are independent, it is $\prod_i p_i$.
:::
::: demonstracao
The set of those who agree on everything is contained in the set of those who agree on each attribute, which gives the ceiling. The fraction that disagrees on something is at most the sum of the fractions that disagree on each one, which gives the floor. In the independent case, the probabilities multiply.
:::

::: experimento What is left with three and with six attributes
```python rodar
from math import prod


def bounds(rates):
    floor = max(0, 1 - sum(1 - r for r in rates))
    return floor, prod(rates), min(rates)


print("attributes  floor  independent  ceiling")
for how_many, rate in ((1, 0.98), (3, 0.98), (6, 0.98), (6, 0.9)):
    floor, middle, ceiling = bounds([rate] * how_many)
    print(f"{how_many} at {rate:.0%} {floor:7.1%}{middle:12.1%}{ceiling:9.1%}")
```
:::

With six attributes at 90%, nearly half the members land in some wrong row if the failures are independent. A target of "90% per attribute" looks good in a quality report and ruins the crossing you wanted to make. The sum also suggests an order of work: conform well the few attributes that appear **together** in decisions, instead of all of them more or less.

# linhas
## The right query has three steps, and the date enters two of them
The query in the first pass summarises each fact on its own and only then joins. The reason for summarising first is in [aula:joindup]. The reason for the `FULL JOIN` is in the Hill example. A third condition is missing, one that is hardly ever written: both summaries need to look at the dimension **with the same rule of time**.

::: experimento A single table, and still not conformed
Patient 1 moved in April. Both areas read the same table of versions. The clinic uses the district at the time, and the pharmacy uses today's.
```sql rodar
CREATE TABLE versions AS SELECT * FROM (VALUES
  (1, 'Lake', DATE '2025-01-01', DATE '2026-04-01'),
  (1, 'Hill', DATE '2026-04-01', DATE '9999-12-31'),
  (2, 'Lake', DATE '2025-01-01', DATE '9999-12-31')
) AS t(id, district, valid_from, valid_to);
CREATE TABLE visits AS SELECT * FROM (VALUES
  (1, DATE '2026-02-10'), (1, DATE '2026-03-05'),
  (2, DATE '2026-03-09')
) AS t(id, day);
CREATE TABLE pickups AS SELECT * FROM (VALUES
  (1, DATE '2026-02-10', 4), (1, DATE '2026-03-05', 4),
  (2, DATE '2026-03-09', 1)
) AS t(id, day, boxes);

WITH a AS (
  SELECT district, count(*) AS visits
  FROM visits AS c JOIN versions AS v
    ON v.id = c.id AND day >= valid_from AND day < valid_to
  GROUP BY district
), f AS (
  SELECT district, sum(boxes) AS boxes
  FROM pickups AS u JOIN versions AS v
    ON v.id = u.id AND valid_to = '9999-12-31'
  GROUP BY district
)
SELECT district, visits, boxes
FROM a FULL JOIN f USING (district) ORDER BY district;
```
:::

Hill appears with 8 boxes and no visits. It looks like a district the clinic has abandoned. It is the same person, on the same day, read with two clocks. By the definition in the first part, $a(m) \neq b(m)$, although there is only one table. Choosing between the readings is the subject of [aula:scd]. Here the rule is shorter: **choose one, and the same one on both sides**.

## Empty and zero say different things
The `NULL` in the row without visits may have three origins. Nobody from the district had a visit. The district isn't served by the clinic. Or the process hasn't sent that month's data yet. Turning everything into zero with `coalesce` erases the difference.

A ratio makes the problem worse. Boxes divided by visits, with zero underneath, gives an error or infinity, depending on the database. With `NULL`, the row disappears from the chart without notice. Show the row and write the reason in a column of its own.

## Measuring conformity takes three counts
Before publishing a crossing, run the member-by-member comparison and keep three numbers per attribute:

1. **Coverage:** what share of the members that appear in the facts exists in both dimensions.
2. **Agreement:** among the shared ones, what share has the same value.
3. **Weight of the disagreement:** what share of the **measure** sits with the members who disagree.

The third number is the one that decides. Two per cent of the patients may collect 30% of the boxes. In this lesson's first experiment, half the patients disagree, and they carry 70 of the 180 boxes.

Aligning by code requires the code to mean the same thing. In Brazil, the electoral courts and IBGE, the national statistics institute, each have their own code for municipalities, and the Superior Electoral Court publishes the list that links one to the other [@tseibge]. It is the fourth degree in our table, the bridge, built by those with the authority to do so. Anyone who crosses votes with income using the name of the city redoes, with errors, a job already done. Philipp Ehrl, rebuilding the history of the municipalities, found only about 90% of names to be unique in the country; the most repeated one exists in five states [@ehrl2017, p. 221].

## A person is also a dimension to conform
Choosing the person's key comes before discussing the person's attributes. Brazil's Law 14,534, of 2023, made the CPF, the taxpayer number, the single and sufficient number to identify a citizen in the databases of public services. It gave public bodies twelve months to adopt the number and 24 for the registers to talk to each other [@lei14534, art. 1 and 9]. The second deadline is twice the first: the law itself separates **having** the key from **using it to link** databases.

When there is no common key, the nature of the work changes. In South Africa, Eduan Kotzé and Tiffany McDonald integrated sources from a public antiretroviral treatment programme. Each source had a different identifier, and some had none at all. They conformed the patient dimension through record linkage, the technique that estimates whether two records belong to the same person. The result was a view of each patient over time. We read only the abstract, which doesn't give the error rate of the links [@kotze2010]. The method and its errors are the subject of [aula:mestreerp].

## The matrix also plans the order of delivery
A dimension used by $n$ processes allows $n(n-1)/2$ crossings between pairs. Getting right a dimension with five processes unlocks ten pairs; one with two unlocks a single pair. That is the numerical argument for starting with date, person and place.

The order of the rows matters too. The total work is the same. What changes is when the first useful crossing appears.

::: experimento Two orders for the same matrix
Each step delivers a whole process. "Crossings" adds, for each pair of finished processes, how many dimensions the two share.
```python rodar
matrix = {
    "visit": {"date", "patient", "site", "clinician"},
    "pharmacy": {"date", "patient", "site", "medicine"},
    "vaccine": {"date", "patient", "site", "batch"},
    "stock": {"date", "site", "medicine", "supplier"},
    "purchase": {"date", "medicine", "supplier"},
}


def journey(order):
    ready, done, crossings = set(), [], 0
    for process in order:
        dims = matrix[process]
        crossings += sum(len(dims & matrix[d]) for d in done)
        new = len(dims - ready)
        ready |= dims
        done.append(process)
        yield process, new, len(ready), crossings


for order in ("visit pharmacy vaccine stock purchase", "purchase visit vaccine pharmacy stock"):
    for process, new, total, crossings in journey(order.split()):
        print(f"{process:<9} new {new}  ready {total}  crossings {crossings:>2}")
    print()
```
:::

In both orders the end is the same: seven dimensions and 23 crossings. After three deliveries, the first order has 9 crossings, and the second has 5. The sum ignores what weighs most in real life, which is the question someone needs answered first. Use it to break a tie, and not to decide.

The first row delivered pays for nearly all the negotiations. A schedule that gives the same time to every row will run late on the first and have time to spare at the end.

# quebre
## The perfect column that lied
Vila Clara is an invented town, and so are the numbers. The council wants to open a second public pharmacy. Joana, the deputy head of health, asks for a dashboard: boxes collected per visit, by district. Moacir coordinates the surgeries, Dulce the pharmacy and Rute the vaccinations. Anahí looks after the data.

The lists of districts have already been unified. Coverage is 100%, and no row is left empty. Centre shoots up. Moacir likes it: there is a building in Centre.

One number looks odd to Anahí. In the collections, 38% say "Centre". Among **the same patients**, the clinic's register says 17%. She shows Dulce, in private. Dulce closes the door: "the screen already comes up with Centre. The queue goes round the block, nobody changes it. I've known for a year. Don't put that on the slide".

The size of the problem can be estimated. If a fraction $d$ of the records keeps the default value, unrelated to the true district, the observed share of "Centre" is $p = c + d(1 - c)$, where $c$ is the true share. So
$$ d = \frac{p - c}{1 - c} = \frac{0.38 - 0.17}{0.83} \approx 0.25 $$

One record in four. The formula is this lesson's own and assumes that leaving the default doesn't depend on the district. If the queue is longer at the Centre site, the assumption fails, and so does the estimate.

Here the theory meets its limit. The column name is the same, the list is the same, every value is valid. Conformity of **form** is complete. What is missing is for the value to be true. A default value that belongs to the list is the hardest defect to see, because it passes every test of format.

### What each person has at stake
Dulce fears that the sentence "the pharmacy records it wrong" will fall on the counter staff, who do what the screen and the queue allow. She also knows she kept quiet for a year. Moacir isn't lying: he read a dashboard that confirmed what he already wanted. Joana has announced a date for the building work. Anahí heard something in confidence and holds a number that will decide where ill people will queue.

Anahí can publish the dashboard with a footnote. That keeps the date and the relationship with Dulce, and nobody reads the footnote. She can tell Joana alone. It is quick, and it teaches everyone that talking to Anahí is dangerous. What she can't do is let the number go out clean, because now she knows.

She goes back to Dulce's office: "The number can't go out like this, and I won't pretend I didn't see it. The screen comes filled in: that is a fault of the screen, and not of the counter staff. I'd like you to be the one to say it, with the fix already requested. If you'd rather I did, I will, and I'll say that you explained the cause. The one thing I can't do is say nothing. Can we take it in tomorrow?"

Dulce takes it in. The price is real. The pharmacy is delayed by two months, until there are records from a blank screen. Someone asks why nobody spoke earlier. Moacir is annoyed and starts asking for the numbers in advance, which makes work. And the blank screen slows the queue: each person served takes a few more seconds, which the counter staff feel and the dashboard doesn't show.

**One step up.** A principal starts including, in every agreement on a dimension, the question "what is the screen's default value?", and compares the frequency of each value between sources. Whoever runs the service looks at the year of silence. Dulce knew, and concluded that speaking cost more than keeping quiet. The next head of health who announces the date before seeing the data will buy another silence like it.

## A list everyone wants and nobody maintains
The second problem is less dramatic and more common. The single list of districts needs someone to add a new housing estate, decide whether Shore is a district or part of Lake, and tell those who use it. Rute, Moacir and Dulce agree that it is essential. None of the three wants to own it.

The first explanation tends to be lack of commitment. Do the sum first.

| | Per area | All three together |
|---|---|---|
| Gain with the list up to date | 2 hours a week | 6 hours a week |
| Cost to whoever maintains it | 3 hours a week | 3 hours a week |
| Balance of whoever offers | $2 - 3 = -1$ | $6 - 3 = +3$ |

The town gains three hours, and whoever raises a hand loses one. Declining is reasonable. Saying "the list belongs to everyone" doesn't change a single cell of the table. That is the answer to the third bet: as things stand, the list won't exist.

Olivia Benfeldt, John Persson and Sabine Madsen read data governance exactly this way, as a **collective action problem**: each part, looking after its own short-term gain, produces a worse result for all than cooperation would [@benfeldt2019, p. 8 of the manuscript]. They interviewed, in six groups, 34 people from 13 Danish municipalities. One of their observations fits our scene: the further the rule sits from the work of the person who has to follow it, the less sense it seems to make [@benfeldt2019, p. 15 of the manuscript]. The article also summarises a study of a master register in a local government, where everyone recognised the need for owners and the assigned tasks were avoided [@benfeldt2019, p. 6 of the manuscript]. These are municipalities in a rich country, heard in interviews. The study shows the mechanism and doesn't measure how often it occurs.

The economics of information came close earlier. Van Alstyne, Brynjolfsson and Madnick wrote, in 1993, that many efforts to centralise and standardise data fail because departments lack incentives or lack autonomy; we read only the abstract [@vanalstyne1993].

If the problem is the sum, the solution changes the sum:

- **Pay whoever maintains it.** Joana takes three hours from another of Rute's tasks, in writing. Saying that she "helps with the list" without taking anything away only changes who loses.
- **Give the list to whoever already needs it most.** If vaccination already reports by district, the extra cost to Rute is less than three hours.
- **Shrink the agreement.** If the decision needs the region, the list of regions has five rows and changes once in years. Its owner works ten minutes a month.

The third tends to be forgotten, and it is the one the theorem about conformity going up allows.

People who design services know the same deadlock. When nearly everyone needs to write to the same table, Neal Ford and others suggest giving a single service the writing, while the others send it requests [@ford2021, p. 252]. The list of districts works the same way: one person changes it, and the others ask.

```svg alt="Whoever offers gains 2 and spends 3, a balance of minus 1; all three areas together gain 6 and spend 3, a balance of plus 3" legenda="Red is cost, green is gain. The group gains and whoever raises a hand loses. That is why the list waits, with no ill will on anyone's part."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><text x="14" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">hours a week, with the list up to date</text><path d="M200 38V196" stroke="#a9b7c6" stroke-width="2"/><rect x="200" y="44" width="56" height="28" fill="#34d399"/><rect x="116" y="44" width="84" height="28" fill="#fb8b8b"/><text x="228" y="64" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">+2</text><text x="158" y="64" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">−3</text><text x="210" y="96" fill="#fb8b8b" font-size="18" text-anchor="start" font-weight="700">balance −1</text><text x="190" y="96" fill="#e6edf3" font-size="15" text-anchor="end">whoever offers</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-0s" repeatCount="indefinite" path="M116 77H256"/></circle><rect x="200" y="122" width="168" height="28" fill="#34d399"/><rect x="116" y="122" width="84" height="28" fill="#fb8b8b"/><text x="284" y="142" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">+6</text><text x="158" y="142" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">−3</text><text x="210" y="174" fill="#34d399" font-size="18" text-anchor="start" font-weight="700">balance +3</text><text x="190" y="174" fill="#e6edf3" font-size="15" text-anchor="end">all three areas</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-1s" repeatCount="indefinite" path="M116 155H368"/></circle><text x="158" y="216" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">cost</text><text x="260" y="216" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">gain</text></svg>
```

::: exercicio The meeting about the list
Joana says: "the list is too important to have a single owner, so it stays with all three areas". Write what you reply, in up to five sentences, without using the words "governance" and "responsibility".
:::
::: solucao
One version: "I agree that all three use it. If it stays with all three, in the week a new housing estate appears each one will think another has added it. I suggest Rute, who already reports by district, with three hours a week taken from the stock report, which Moacir takes over. Dulce and Moacir can challenge a change within five days, and you break the tie. In three months we look at whether it really was three hours."

**Marking, from 0 to 5.** Shows what happens in a concrete week, instead of quoting a principle (1). Gives a name and takes work away from somewhere (2). Says how those who aren't the owner can object (1). Sets a time to review it (1). If the proposal uses the time of someone absent from the room, take off a point: agree it beforehand.
:::

## The bridge keeps the total and invents the split
The pharmacy used to write "The Lake", and the new list separates Lake and Shore. A bridge with weights shares it out: 70% to one, 30% to the other.

::: experimento Two defects, only one reported
```sql rodar
CREATE TABLE before_change AS SELECT * FROM (VALUES
  ('The Lake', 100), ('Centre', 80), ('Hill', 20)
) AS t(district, boxes);
CREATE TABLE bridge AS SELECT * FROM (VALUES
  ('The Lake', 'Lake', 0.7), ('The Lake', 'Shore', 0.3),
  ('Centre', 'Centre', 1.0)
) AS t(old, new, weight);

SELECT new, sum(boxes * weight) AS boxes
FROM before_change JOIN bridge ON old = district
GROUP BY new ORDER BY new;

SELECT district, boxes, coalesce(sum(weight), 0) AS total_weight
FROM before_change LEFT JOIN bridge ON old = district
GROUP BY district, boxes
HAVING abs(coalesce(sum(weight), 0) - 1) > 0.001;
```
:::

The first query adds up to 180 where there were 200. Hill wasn't on the bridge and vanished without an error. The second query finds it: every origin needs weights that add up to 1.

Cynthia Huang formalised these checks in a paper not yet peer reviewed. The bridge is a relation with weights. It preserves the total when the weights of each origin add up to 1, and that only holds if every origin is covered [@huang2024, p. 5]. She also warns that an ordinary join silently drops the missing key [@huang2024, p. 8].

The second defect is reported by no query. **Where did the 70% come from?** With 50%, the total would still be right, and Lake would have 50 boxes instead of 70. Huang insists on this point: sharing a category out into several is estimating what would have been recorded, and not tidying data [@huang2024, p. 1, 2]. The weight is an assumption dressed as a table. It deserves a source, a date and a second version, to see whether the decision changes.

```svg alt="The Lake, with 100, is shared into Lake 70 and Shore 30; Centre goes through whole; Hill, with 20, has no link and is lost" legenda="Thickness is the weight. The total falls from 200 to 180 because Hill has no link. The weights 0.7 and 0.3 are an assumption, and no sum can check them."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="64" y="24" fill="#a9b7c6" font-size="16" text-anchor="middle" font-weight="700">before: 200</text><text x="336" y="24" fill="#a9b7c6" font-size="16" text-anchor="middle" font-weight="700">after: 180</text><path d="M122 70C190 70 200 56 278 56" fill="none" stroke="#facc15" stroke-width="9" opacity=".6"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.8s" begin="-0s" repeatCount="indefinite" path="M122 70C190 70 200 56 278 56"/></circle><text x="244" y="44" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">0.7</text><path d="M122 70C190 70 200 106 278 106" fill="none" stroke="#facc15" stroke-width="4" opacity=".6"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.8s" begin="-.8s" repeatCount="indefinite" path="M122 70C190 70 200 106 278 106"/></circle><text x="244" y="94" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">0.3</text><path d="M122 140C190 140 200 156 278 156" fill="none" stroke="#6aaeff" stroke-width="11" opacity=".6"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.8s" begin="-1.4s" repeatCount="indefinite" path="M122 140C190 140 200 156 278 156"/></circle><text x="244" y="144" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">1</text><rect x="8" y="52" width="114" height="36" rx="7" fill="#facc15"/><text x="65" y="76" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">The Lake 100</text><rect x="8" y="122" width="114" height="36" rx="7" fill="#6aaeff"/><text x="65" y="146" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Centre 80</text><rect x="8" y="192" width="114" height="36" rx="7" fill="#fb8b8b"/><text x="65" y="216" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Hill 20</text><rect x="278" y="38" width="114" height="36" rx="7" fill="#34d399"/><text x="335" y="62" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Lake 70</text><rect x="278" y="88" width="114" height="36" rx="7" fill="#34d399"/><text x="335" y="112" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Shore 30</text><rect x="278" y="138" width="114" height="36" rx="7" fill="#34d399"/><text x="335" y="162" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Centre 80</text><path d="M122 210H168" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="6 5"/><text x="178" y="215" fill="#fb8b8b" font-size="15" text-anchor="start">not on the bridge: lost</text></svg>
```

## When conforming costs more than it is worth
Dale Goodhue, Michael Wybo and Laurie Kirsch concluded, in a 1992 model, that the benefits of integrating data outweigh the costs only in certain situations, and probably not for all the data. We read only the abstract [@goodhue1992]. The lesson [aula:glossario] deals with the study.

Three signs that the agreement isn't worth the meeting:

- **Nobody crosses it.** The matrix has a mark in a single row. Leave it with whoever uses it.
- **The definitions serve different laws or contracts.** The electoral address and the delivery address won't coincide, and shouldn't. Give them two names.
- **The agreement destroys a useful difference.** The pharmacy separates "Shore" because the delivery motorbike takes another route. A single list that merges the two districts improves Joana's dashboard and worsens the everyday work. Keep the detail in the pharmacy and add it up on the dashboard.

The last case is the most unfair, because the cost falls on someone who wasn't in the meeting. Before merging two values, ask whoever separated them what they will no longer be able to do.

# agora
## The agreement on a dimension fits on one page
Fill in one for each dimension that appears in more than one process. The example is Vila Clara's.

| Item | Answer |
|---|---|
| Dimension and attribute | patient, **home** district |
| A sentence that settles cases | "the district on the latest electricity bill or statement shown at the counter" |
| Level at which we already agree | region; district only from March |
| Rule of time on shared dashboards | district on the date of the visit |
| The screen's default value | none; "not given" is a visible option |
| Who changes the list | Rute, with 3 hours a week taken from the stock report |
| How to object | message to Rute, reply within 5 days, Joana breaks the tie |
| Who needs to hear of a change | surgeries, pharmacy, the health department's dashboard |
| What stays different on purpose | the pharmacy separates Shore, because of the route |

The most important row is the last. An agreement that lists only what became equal hides the legitimate differences, and they come back as "errors" six months later.

## Exercises from basic to qualifying level
::: exercicio How much is each column worth?
A matrix has date in 6 processes, customer in 4, product in 3 and carrier in 1. How many pairs of processes does each dimension let you cross? Which dimension do you leave un-negotiated?
:::
::: solucao
By the formula $n(n-1)/2$: date, 15; customer, 6; product, 3; carrier, 0. The carrier stays with whoever uses it, without a meeting, until another process needs it.

The number measures possibility, and not value. If the quarter's decision is about product, its three pairs are worth more than the date's fifteen.
:::

::: exercicio Which degree does this decision need?
Give the cheapest degree of agreement that serves: (a) comparing spending by region with last year's; (b) telling each patient who has a visit and a medicine to collect on the same day; (c) comparing vaccination with another town's data, which uses another list of age bands; (d) showing the town councillors a single total per month.
:::
::: solucao
(a) One level up: agreement on the region is enough. (b) The same table, or at least the same key for the person, because the action is about each patient. A mistake here sends a health message to the wrong person. (c) A bridge between bands, with the weight declared as an estimate, or wider bands that fit both lists. (d) Only the date. It is the conformed dimension nobody remembers, and even so check whether both sides close the month on the same day.
:::

::: exercicio The region that isn't a function of the district
The theorem about conformity going up used a rule $h$ that gives **one** region to each district. Write the query that finds districts that break the rule in the dimension below. What happens to the total by region if nobody notices?
:::
::: solucao
```sql rodar
CREATE TABLE dim_patient AS SELECT * FROM (VALUES
  (1, 'Lake', 'East'), (2, 'Lake', 'East'),
  (3, 'Square', 'West'), (4, 'Square', 'East'),
  (5, 'Hill', NULL)
) AS t(id, district, region);

SELECT district, count(DISTINCT region) AS regions,
  count(*) FILTER (region IS NULL) AS no_region
FROM dim_patient
GROUP BY district
HAVING count(DISTINCT region) <> 1 OR no_region > 0
ORDER BY district;
```
The total by region still adds up correctly, because each patient has a single region. What breaks is the way up: starting from the total by district, you can't reach the total by region, and two dashboards built at different levels will differ on Square. The dependency between district and region is the one in [aula:normal].
:::

::: exercicio How much does the invented weight decide?
In the bridge example, the new pharmacy goes to the district with more boxes out of Lake (70% of The Lake's 100) and Hill (20 boxes), plus 45 boxes that Lake receives from another source and 90 that Hill receives. From which weight for Lake does the decision change? What do you write on the dashboard?
:::
::: solucao
Lake has $100w + 45$, and Hill has $20 + 90 = 110$. Lake wins when $100w + 45 > 110$, that is, $w > 0.65$. With the weight of 0.70, it wins by 5 boxes. The decision hangs on five percentage points of an estimate.

On the dashboard: "Lake overtakes Hill if more than 65% of the old collections for The Lake come from there. We used 70%, from a two-week count in March." Before deciding, a larger sample is worth the effort, because the right question now is the one about the weight.
:::

::: exercicio Equal lists, no agreement
Prove that, for any $n \ge 2$ members and two values, there are functions $a$ and $b$ with the same list of values that disagree on **every** member. What does this say about a test that compares only distinct values?
:::
::: solucao
Split the members into two non-empty groups, which is possible with $n \ge 2$. Make $a = $ Lake on the first and Centre on the second, and $b$ the other way round. The two functions use the same two values, and $a(m) \neq b(m)$ for every $m$.

The test on distinct values says "equal" for an agreement of 100% and for an agreement of 0%. It serves to find different spellings. It says nothing about agreement.
:::

::: exercicio Qualifying level: two cooperatives and a national dashboard
A fictional federation brings together 11 dairy cooperatives and wants to compare the price paid to the producer and the quality of the milk by municipality. (1) Nine use the official municipality code; two use a typed name. (2) The head of one of the two says, in private, that she mixes neighbouring municipalities because the lorry collects along a route. (3) One cooperative records the municipality of the **farm**, another that of the **tank** where the milk is cooled. (4) The federation has promised producers a ranking in 40 days. (5) There is £60,000 and two people. (6) The contract with the cooperatives forbids showing the price of an identifiable producer, and some municipalities have a single producer.

Decide what to publish in 40 days, what to postpone and who maintains the list. Say what you would ask first.
:::
::: solucao
**What is hidden in the request.** A ranking by municipality needs agreement on the municipality, and three things prevent it. The typed name is a defect of form, with a known repair. Farm and tank are two legitimate definitions. The mixing by route is a false value with perfect form, told in confidence.

**In 40 days.** Publish by **region**, where farm and tank nearly always coincide, after measuring that "nearly". Show price and quality side by side, without a ranking. Hide groups with few producers; the rule and the minimum number come from the contract and the lawyers, and not from the team.

**Postpone.** The municipality, until there are two fields with different names. For comparing quality, the tank makes sense, because that is where the sample is taken. For comparing price, the farm does.

**The confidence.** Go back to the head of the cooperative before publishing anything by municipality. The cause is the route, and the honourable way out is to record the route as it is: "collected in 3 municipalities". She tells them, or authorises you to tell the cause. Publishing by region lowers the pressure, and doesn't remove the duty to warn the federation that her municipality is no good.

**The list.** The official code already has an owner outside the federation. The internal work is linking farm and tank to it. Paying for hours from one of the nine that already use the code costs less than creating a team.

**Would ask first.** Which decision does the ranking change? Who loses from it? In how many municipalities are there fewer than five producers?

**Marking, from 0 to 10.** Separates form, definition and false value (3). Chooses a level where agreement exists and measures it (2). Protects the identifiable producer without inventing the rule (2). Treats the confidence with respect and without useless secrecy (2). Questions the ranking (1). Whoever delivers the ranking by municipality with a footnote stays below 4.
:::

## A small piece of research, with data you already have
**Question.** In two processes that share a dimension, what share of the measure sits with members they disagree about?

**Method.** Choose two processes and three attributes. Compare member by member and work out coverage, agreement and weight of the disagreement. Rebuild an existing dashboard with each of the versions and count how many rows change position.

**Threats to validity.** The members that exist on both sides may be the best looked after, and the agreement between them will look too high. Always report coverage beside it. If the dashboard doesn't change its order, that is a result too: perhaps the conformity meeting doesn't need to happen.

# lembrar
## What is proof, what is observation and what is choice
**Proved here:** the crossing is reliable for any values only when both areas put each member in the same place; agreement goes up the hierarchy and doesn't always come down; small disagreements in several attributes have a joint floor and ceiling.

**Observed by others:** people from thirteen Danish municipalities describe how hard it is to cooperate around data [@benfeldt2019]; a South African team conformed patients without a common identifier [@kotze2010].

**Choice:** the level of the agreement, the owner of the list and what stays different on purpose.

**How far we read.** Of the 16 works in this lesson, five were read only in the abstract: those by Cabibbo and Torlone, Kotzé and McDonald, Goodhue and others, Van Alstyne and others, and Cuzzocrea. The Kimball Group's pages are short and come from those who teach the method. We did not find, in this search, a study that measures how much companies gain with conformed dimensions compared with those that don't have them.

## The debate: agree beforehand or link afterwards?
::: debate Conform at the source or build bridges
**Agree beforehand.** Whoever defines the dimension once reuses it in every new fact. The Kimball Group promises consistency and lower development costs in future [@kimballconforme]. The promise assumes that the areas accept negotiating and that the agreement lasts.

**Link afterwards.** Data marts already exist, companies merge, public bodies have laws of their own. Cabibbo and Torlone start from there [@cabibbo2004], and Abelló widens the relationships that allow crossing [@abello2002]. The cost shows up in bridges to maintain and errors to declare.

**This lesson's reading.** The two sides describe moments. For a dimension being born now, agree beforehand, at the highest level that solves the problem. For two that already exist, measure the agreement, publish where it exists and build a bridge only for what a decision asks.
:::

## Open problems
::: aberto Who proposes the mapping, a person or a model?
Huang points out that language models can propose links between classifications, and that the structure of the bridge lets you check whether the proposal is valid in **form** [@huang2024, p. 13]. The Vila Clara scene shows what that check doesn't reach: a bridge of perfect form can link false values. **How to investigate:** ask a model and two people from the field to link the same hundred categories, and compare with a record checked case by case. **Threat:** if the people see the suggestion first, agreement rises without accuracy rising.
:::

::: aberto Crossing without revealing
Alfredo Cuzzocrea treats the crossing of facts together with the protection of privacy, on public health data; we read only the abstract [@cuzzocrea2025]. The more conformed attributes there are, the greater the chance of recognising someone. **How to investigate:** count, for each attribute you conform, how many groups on the dashboard end up with fewer than five people. **Data:** any dimension of people in your company, with authorisation from whoever answers for data protection. The subject continues in [aula:anonimo].
:::

## What would make this lesson change its advice
- A comparative study showing a high return on complete negotiation before the first dashboard.
- A change in the cost of maintenance: if the list starts to come ready-made from an official source, the owner's problem shrinks.
- Evidence that bridges make few errors in your sector. Then prior agreement becomes a luxury.

## For Monday
Choose the dashboard that crosses two areas and has the most readers. Take twenty members at random and compare the main attribute in both systems. If they all agree, look at the frequency of each value and search for one that appears too often. Then ask, without hurry, whoever does the typing: "what do you do when you don't know?".
