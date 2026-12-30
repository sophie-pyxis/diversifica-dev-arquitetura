# ideia
## Evolving a platform means choosing which layer changes and which stay still
"We need to evolve the data platform" sounds like the announcement of a project. It is a sentence with no object. A platform has at least four things that can change separately: the **data** stored, the **definition** of what each number counts, the **delivery** (the route and the speed to the screen) and the **screen** people open. Each proposal touches some and leaves the others as they are.

At Universidade Aroeira, "active enrolments" has two values. The defect lives in the definition. Put the three proposals into this grid and half of the interview is solved.

| Proposal | Data | Definition | Delivery | Screen |
|---|---|---|---|---|
| cache in front | stays | **stays** | changes | stays |
| shared metrics layer | stays | **changes** | changes a little | stays, for the most part |
| replace everything with a new tool | stays | changes only if someone decides | changes | changes entirely |

```svg alt="Four stacked layers: screen, delivery, definition and data. The cache changes only delivery. The shared layer changes delivery and definition. Replacing the tool changes screen and delivery. The definition, where the defect lives, is touched only by the shared layer" legenda="A filled circle says that the proposal touches that layer. Look for who has a mark on the yellow row, where the defect in the brief is."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="250" y="24" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">cache</text><text x="311" y="24" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">layer</text><text x="370" y="24" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">replace</text><rect x="8" y="38" width="216" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="1.5"/><text x="116" y="58" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">screen</text><text x="116" y="76" font-size="15" text-anchor="middle" fill="#a9b7c6">what people open</text><circle cx="250" cy="61" r="11" fill="none" stroke="#6aaeff" stroke-width="2"/><circle cx="311" cy="61" r="11" fill="none" stroke="#34d399" stroke-width="2"/><circle cx="370" cy="61" r="11" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><path d="M365 61l4 5l7 -9" stroke="#0f1419" stroke-width="2.5" fill="none"/><rect x="8" y="94" width="216" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="1.5"/><text x="116" y="114" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">delivery</text><text x="116" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">route and speed</text><circle cx="250" cy="117" r="11" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><path d="M245 117l4 5l7 -9" stroke="#0f1419" stroke-width="2.5" fill="none"/><circle cx="311" cy="117" r="11" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M306 117l4 5l7 -9" stroke="#0f1419" stroke-width="2.5" fill="none"/><circle cx="370" cy="117" r="11" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><path d="M365 117l4 5l7 -9" stroke="#0f1419" stroke-width="2.5" fill="none"/><rect x="8" y="150" width="216" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="116" y="170" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">definition</text><text x="116" y="188" font-size="15" text-anchor="middle" fill="#a9b7c6">what the number counts</text><circle cx="250" cy="173" r="11" fill="none" stroke="#6aaeff" stroke-width="2"/><circle cx="311" cy="173" r="11" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M306 173l4 5l7 -9" stroke="#0f1419" stroke-width="2.5" fill="none"/><circle cx="370" cy="173" r="11" fill="none" stroke="#f472b6" stroke-width="2"/><rect x="8" y="206" width="216" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="1.5"/><text x="116" y="226" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">data</text><text x="116" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">what was stored</text><circle cx="250" cy="229" r="11" fill="none" stroke="#6aaeff" stroke-width="2"/><circle cx="311" cy="229" r="11" fill="none" stroke="#34d399" stroke-width="2"/><circle cx="370" cy="229" r="11" fill="none" stroke="#f472b6" stroke-width="2"/><text x="116" y="278" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">yellow: where the defect is</text></svg>
```

The cache row shows why it does not solve this: it speeds up the right layer for a different problem. The last row is the one that misleads most people. Replacing the tool forces 150 screens to be rebuilt and **forces nobody to choose** which of the two sums counts. It is possible to finish the whole migration and have, in the new tool, the same two old numbers.

::: definicao Evolution rubric
It is an agreement written before looking at the proposals, with five parts: the **criteria**, what **each score** means in observable facts, the **minimum** for the mandatory criteria, the **evidence** behind each score and the **present situation** judged by the same ruler.
:::

The definition belongs to this lesson. The first three parts were already on Pilar's sheet. The last two are what almost every comparison table lacks, and they are at the centre of what follows.

## The three ways are less at odds than they look
The brief presents cache, layer and replacement as rivals. They answer different questions, and so they can be combined.

The British government's guide to appraising public proposals treats this with method. It splits each option into parts, what will be done, with which solution, by whom, at what pace and with what money, discards the choices that miss what is indispensable and **recombines those that remain** [@greenbook2026, § 5.13 and 5.21]. Applied to Aroeira:

- **Scope:** one metric, the twelve that diverge or all of them.
- **Solution:** shared definition, quick copy, new tool.
- **Pace:** all at once or in waves.
- **Who does it:** the central team, the departments or both.

Suddenly there are dozens of options, not three. "A shared layer for the metrics that diverge, in waves, with a cache only at peak time" is one of them, and it was not in the brief. Showing in one minute that the list you were given can be opened is a strong sign of seniority. Opening the whole list and not choosing is the opposite mistake.

## Nobody evolves a platform from nothing
"Replace everything" has a charm the other options lack: a clean design. Research on information infrastructures explains why it usually disappoints.

Ole Hanseth and Kalle Lyytinen studied systems that grow while shared and open, such as the internet, and describe two problems that pull in opposite directions. The first is **getting started**: at the beginning, the new thing has to be useful to the first people, even without the others. The second is **adapting**: the local design has to withstand a size and uses that nobody knows. The rules they propose answer each one: simplicity and immediate usefulness for the first, modular parts for the second [@hanseth2010]. The paper was read in the abstract, and the comparison with Aroeira is ours.

Run the three proposals past these two questions. The new tool becomes useful only when the 150 dashboards arrive, or nearly all: it has a problem getting started. The cache is useful on the first day and prepares nothing: it has a problem adapting. The shared layer in waves is useful with **one** metric and accepts the second without redoing the first. That is the shortest defence of Pilar's choice, and it uses no scores at all.

## Where the idea of defining a metric once came from
The shared layer is not a supplier's novelty. Julian Hyde and John Fremlin tell the story in a 2024 paper. The analysis tools of the 1990s brought a model of their own, separate from the database. The main contribution of that layer, they say, was not the cube. It was the ability to define the calculations central to the business **a single time**. The price was having to use each supplier's language. The authors propose putting the measure into SQL itself, as a new kind of column [@hyde2024, section 2].

Microsoft reached the same place from the side of experiments. Craig Boucher and colleagues describe the earlier state: the metric was written by hand, in the language of each engine, and there was no reliable way to share the definition, nor to use it both in an experiment and on a dashboard. Changing engine meant rewriting everything, with cost and error. They separated the definition from the calculation and kept the definitions in a single repository [@boucher2019, p. 1 to 3].

Notice what the second story says about Aroeira: **whoever defines the metric outside the tool makes the next change of tool cheap**. The shared layer and the new tool are more than compatible. One prepares the other. How to write a metric this way is in [aula:semantica], and where it can live is in [aula:camadasemantica].

## What stays with the neighbouring lessons
- What a weight is, how to draw weights from a group and what the sum assumes are in [aula:ponderar]. Who scores and how far people agree is in [aula:rubrica]. Testing all the weights is in [aula:matrizestilo].
- Copying a database in service is in [aula:migrarbanco]. A report with two sources is in [aula:doislagos]. Paying for two systems at once is in [aula:dualrun]. Designing waves is in [aula:ondas], and knowing how much has migrated, in [aula:medirmig].
- Investigating why two numbers diverge is in [aula:conflitonumero], and the conversation about many dashboards and little trust, in [aula:casepainel].
- Dividing the forty-five minutes is in [aula:metodosd], and opening the conversation, in [aula:abrircaso].

What stays here is the part in the middle: **comparing ways to evolve honestly, on your feet, in front of someone who disagrees**.

# imagine
## What the cake contest gets right and what it does not have
The sheet printed before the first cake teaches the most important rule of the lesson. The warning about the underbaked cake teaches the second: some defects are not paid for by decoration.

The picture fails in three places, and all three appear in the case.

The contest has finished cakes. Pilar is judging **recipes**. The 3 for "one number" on the shared layer is a forecast, because the layer does not exist yet. A contest sheet does not need a column for evidence. Pilar's does.

In the contest, somebody has to win. At Aroeira, "no cake" is an option and has a score: it is the present situation. Anyone who forgets to judge it does not notice when a proposal draws level with doing nothing.

And one cake does not turn into another. A way of evolving can begin as one thing and end as another, and that is often how it becomes good.

# preveja
## "Active enrolment is a fact; one of the tools is wrong"
It is almost everyone's first hypothesis, and it is usually wrong. Read what Inep, Brazil's education statistics institute, tells institutions about the higher education census. Someone who has left and no longer holds a place is reported as unlinked and does not pass to the following year's census. Someone who has suspended their enrolment **still has their place secured** and is carried forward [@inep2026].

So is a person who suspended active? For reserving a place, yes. For counting how many meals to serve in August, no. Suppose Aroeira has 12,000 people attending classes and 900 with a suspended enrolment. One dashboard says 12,000, the other says 12,900, both did the sum correctly, and the 7.5% difference goes to the newspaper as a mistake. The figures are invented.

The problem also begins before the dashboard. Rodrigo Ferreira studied the quality of the records that the State University of Bahia sends to that census. Among the academic coordinators who answered the questionnaire, 67% showed that they did not know the census or what it implies for the evaluation of courses [@ferreira2018]. The study was read in the abstract, which does not say how many people replied. It is enough for a question in any interview about a divergent number: **do the people who type it know what it is for?**

## "New tool, new number"
Changing the tool copies the formulas along with the screens. Anyone converting 150 dashboards to a tight deadline reproduces what each one calculated, because the proof that the conversion worked is that the number is **the same as the old one**. The migration's success test preserves the divergence.

There is only one moment at which the replacement solves it: when somebody stops and decides the definition. That work is the shared layer's, done inside a larger project, more expensive and in more of a hurry.

## "The cache will answer 80%"
The challenge in the first pass assumes 80% hits. It is a good number for practising the sum and an optimistic number to promise.

In the Amazon Redshift fleet, about 80% of queries repeat in half of the databases. The result cache, however, hits about 20% across the fleet. Repeated queries miss the cache for everyday reasons: the table changed, the query uses today's date, the transaction also writes [@vanrenen2024, p. 3695, 3700 and 3701]. Repeating and reusing are different things.

A university dashboard has an advantage: the data change once a night, and people open the same screens. The hit rate may be far higher than the fleet's. It may. The right sentence is "I assume 80%, and I would measure it in the first week", and further on we work out the hit rate below which the plan breaks.

## "If it is better in the test, it is better here"
In 2020, Rodrigo Silveira compared, at the University of Brasília, the relational database that served academic analysis with a distributed architecture. The result depends on size, and in a way that reverses the choice.

| Records | Queries in which the old one was faster | Sum of the five times, old | Sum, new |
|---|---|---|---|
| 7 million | 5 of 5 | 18 s | 43 s |
| 58 million | 1 of 5 | 649 s | 262 s |

The times are from the dissertation [@silveira2020, p. 66 and 67]; the sums are ours. The database had about 13 million records in 2019 [@silveira2020, p. 42]. The work was investigating future growth and concluded, rightly, that the new architecture wins as volume rises. Someone who read only the conclusion, without the size column, might replace a system that was faster **at that moment**.

Every performance score has to come with the volume, the date and the query. Without the three, it is an opinion with decimals.

# rodar
## The row missing from the table: leave it as it is
Edson accepted Pilar's sheet and asked a question she did not expect: "what would doing nothing score?".

She fills it in on the spot. One number: 0, because that is today's defect. Way back: 4, because there is nowhere to come back from. Cost: 4. Time: 4.

| Option | One number (3) | Way back (3) | Cost (2) | Time (2) | Sum |
|---|---|---|---|---|---|
| leave it as it is | 0 | 4 | 4 | 4 | **28** |
| cache in front | 0 | 4 | 4 | 4 | **28** |
| shared layer | 3 | 3 | 2 | 2 | 26 |
| replace everything | 4 | 0 | 1 | 1 | 16 |

The cache has exactly the score of doing nothing. The sum that seemed to reward a good idea was rewarding the **absence of effort**: three of the four criteria measure how much the change disturbs. Whoever changes nothing gets top marks in them.

That is the strongest reason for judging the present situation. The British guide says to take "business as usual" to the final comparison in every case, even when it does not meet the objectives, because it serves as a reference. The other options that do not meet them leave earlier [@greenbook2026, § 2.16 and 5.18]. And it warns that carrying on is not standing still: continuing also has cost, benefit and risk [@greenbook2026, § 4.15]. At Aroeira, continuing costs the time of whoever reconciles the two numbers before each meeting.

Keep the test: **if a proposal gets the same score as doing nothing, either it is no use or a criterion is missing.**

## The fourth option is born from the table
Look at the rows again. The floor eliminated three and left one. When only one option passes, there are two readings: the choice is clear, or the list was weak. The same guide suggests taking about five options to the comparison, so that there is a real choice, and includes among them the one that does **the minimum necessary** [@greenbook2026, § 5.17 and 5.18].

Pilar proposes hers: a shared definition only for the twelve metrics that appear with two formulas. The others stay where they are.

| Option | One number | Way back | Cost | Time | Sum |
|---|---|---|---|---|---|
| minimum layer, twelve metrics | 2 | 4 | 3 | 3 | **30** |
| shared layer, complete | 3 | 3 | 2 | 2 | 26 |

The minimum passes the floor and wins on the sum. That does not overturn the decision in the first pass, which was to go in waves: it shows which is the first wave and gives it a stopping point. If the divergence ends after the twelve metrics, the university can decide **to stop there**, with three months of work instead of six. The complete layer stops being the plan and becomes the continuation, approved only if the first part shows that it is worth it.

The scores and the three months are invented. The move is what matters: the table served to invent an option better than those received.

## The conversation, with the evidence requested
The dialogue is invented and covers ten minutes of the in-depth stretch.

**Edson:** "You gave the layer a 3 for 'one number'. Why not 4?"

**Pilar:** "Because 4 means that both tools show the same value for every metric. The layer guarantees that only for the ones it defines. Somebody can still create a sum on their own screen."

**Edson:** "And how do you know it is not 1?"

**Pilar:** "Today I don't. It is a forecast. The evidence is cheap: in a week, one person defines active enrolments once, connects it to both tools and compares by course. If the courses match, I keep the 3. If one of the tools cannot read the definition, the score falls to 1, the layer misses the minimum, and I come back here with no approved option."

**Edson:** "You would risk your favourite option in a week?"

**Pilar:** "It is better than risking six months. It is the only score on the sheet that can bring me down, so it is the first one I test."

**Edson:** "Vânia, from technology, wants the new tool. What do you tell her?"

**Pilar:** "That she may be right a year from now. Her zero is for the way back, and it exists because the formulas are locked inside the dashboards. With the definitions outside, changing the tool becomes changing screens. Her score goes up, and then it is worth comparing again."

**Edson:** "And if I say that the old tool's contract ends in eight months?"

**Pilar:** "The rubric changes, and I say where. Time becomes mandatory: everything has to be out of it in eight months. The twelve metrics in three months still fit, and five are left to rebuild that tool's screens. The order stays the same. What changes is that stopping after the first wave is no longer allowed."

Three things are worth marks in that conversation. She separated **what she knows from what she forecasts**. She tested first the score that would bring her down. And, when the brief changed, she touched the ruler out loud, instead of touching the scores in silence.

## The week of evidence: an equal total is not an equal number
Pilar promised a one-week test. The wrong way to do it is to compare the totals and celebrate. See what two tools may return, with invented data.

```sql rodar
create table readout (course text, screen_a int, screen_b int);
insert into readout values
  ('Languages', 420, 450), ('Physics', 180, 150),
  ('Dance', 90, 90), ('Computing', 610, 610);

select sum(screen_a) as total_a, sum(screen_b) as total_b,
       sum(abs(screen_a - screen_b)) as out_of_place
from readout;

select course, screen_b - screen_a as difference
from readout where screen_a <> screen_b order by course;
```

The totals match: 1,300 and 1,300. Thirty students are in the wrong courses, and the sum of the absolute differences gives 60 away. Whoever runs Physics lost a sixth of the class on the second screen.

The acceptance criterion has to say **at what level of detail** the numbers must match. For Aroeira: by course, by month and by enrolment status, with zero difference or one explained in writing. If the level is left for later, the test passes, and the complaint arrives from the person who knows their own class. The strongest proofs of equality, for whole databases, are in [aula:migrarbanco] and [aula:reconciliar].

## Where to begin: freeing dashboards is not choosing famous metrics
The first wave needs a list. The common guess is to define the most cited metrics. A dashboard, however, is free of the divergence only when **all** its metrics are ready.

```python rodar
from itertools import combinations

DASHBOARDS = [  # metrics it uses, openings per day
    ({"enrolments"}, 50),
    ({"enrolments", "dropout"}, 90),
    ({"enrolments", "marks"}, 80),
    ({"enrolments", "places"}, 70),
    ({"grants", "cost"}, 100),
    ({"grants", "cost"}, 60),
]
METRICS = sorted(set().union(*(m for m, _ in DASHBOARDS)))


def freed(ready):
    return sum(n for uses, n in DASHBOARDS if uses <= set(ready))


def demand(metric):
    return sum(n for uses, n in DASHBOARDS if metric in uses)


famous = sorted(METRICS, key=lambda m: (-demand(m), m))
for k in range(1, 5):
    best = max(combinations(METRICS, k), key=freed)
    print(
        f"{k}: the most cited free {freed(famous[:k])};"
        f" the best choice, {freed(best)}:"
        f" {', '.join(best)}"
    )
```

With one metric, the choice is the expected one: enrolments. It is what the rector's office asked for, and it settles their dashboard. With two, intuition stumbles. The most cited are enrolments and cost, and together they free nothing beyond what enrolments already freed, because no dashboard uses both. Grants with cost frees 160 openings a day, three times more.

Notice too that the best pair is not inside the best trio. **The best first wave may not be the start of the best second one.** That is why you cannot build the queue by choosing the best each time and be sure of the result. The next part shows that this difficulty is not a lack of cleverness.

## How long people spend seeing the wrong number
Two proposals can finish in the same month and do very different damage along the way. Measure the area, not only the final date: add up, month by month, the share of openings that still show a divergent value.

The program assumes that use falls with a dashboard's position in the list, so that the second most opened has half the openings of the first, and that the team frees 25 dashboards a month.

```python rodar
DASHBOARDS, MONTHS = 150, 12
use = [1 / rank for rank in range(1, DASHBOARDS + 1)]
TOTAL = sum(use)


def divergent(ready_in_month):
    total = 0
    for month in range(MONTHS):
        ready = ready_in_month(month)
        total += 1 - ready / TOTAL
    return total


plans = {
    "waves, most opened first": lambda m: sum(use[: 25 * m]),
    "waves, least opened first": lambda m: sum(use[::-1][: 25 * m]),
    "all at the end of month 6": lambda m: TOTAL * (m >= 6),
    "replace the tool in 12": lambda m: 0,
}
print(f"the first 20 have {sum(use[:20]) / TOTAL:.0%} of the use")
for name, plan in plans.items():
    print(f"{name}: {divergent(plan):.1f} months of divergence")
```

```svg alt="Four bars with equivalent months of divergence in a year: waves by most opened, 1.7; waves by least opened, 5.3; all at the end of the sixth month, 6; replacing the tool in twelve months, 12" legenda="A shorter bar is better. The first three finish in the same month. What changes is how many people saw the wrong number while they waited. Dashboard use is invented."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Months seeing the wrong number, in a year</text><text x="14" y="56" font-size="15" text-anchor="start" fill="#a9b7c6">waves, most opened first</text><rect x="14" y="63" width="48" height="20" rx="4" fill="#34d399"/><text x="70" y="79" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">1.7</text><text x="14" y="110" font-size="15" text-anchor="start" fill="#a9b7c6">waves, least opened first</text><rect x="14" y="117" width="148" height="20" rx="4" fill="#facc15"/><text x="170" y="133" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">5.3</text><text x="14" y="164" font-size="15" text-anchor="start" fill="#a9b7c6">all at the end of month 6</text><rect x="14" y="171" width="168" height="20" rx="4" fill="#facc15"/><text x="190" y="187" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">6</text><text x="14" y="218" font-size="15" text-anchor="start" fill="#a9b7c6">replace the tool in 12</text><rect x="14" y="225" width="336" height="20" rx="4" fill="#fb8b8b"/><text x="358" y="241" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">12</text></svg>
```

The first three rows end in the sixth month and cost the same. The first exposes people to 1.7 months of divergence; the third, to 6. The order of the waves is worth more than speeding up the team, and it costs nothing. For the proposal to replace everything, the calculation assumes that nobody sees an improvement before the end, which is what happens when there is a single switch.

Take the sentence with you: "with the same team and the same deadline, the order cuts the exposure to less than a third".

## The sheet on the other side of the table
Edson has a rubric too. Knowing its shape helps you practise and, if one day you lead the interview, to be fair. This is a proposal of the lesson, with anchors that describe what is heard.

| What is assessed | 0 | 2 | 4 |
|---|---|---|---|
| cause | compares solutions without stating the defect | states the defect when asked | links each option to the cause it touches |
| ruler | scores without saying what the scores mean | has criteria and weights | has minimums written beforehand, and judges the present situation |
| uncertainty | presents a forecast as a fact | admits doubt in general | points to the score that would bring them down, and the test |
| route | describes only the destination | divides it into stages | has a first delivery, a stopping point and a way back |
| people | do not appear | mentions users | says who loses and what was agreed with that person |

Notice what was left out: product names, the number of boxes in the drawing and speed of speech. Someone who prefers another option and defends it with cause, ruler and test gets a 4 in everything. If your interview rubric does not allow that, it measures agreement with you. How well an interview like this predicts the work is in [aula:contratar].

# linhas
## Line 1: a score is a sentence that someone can prove wrong
"Way back: 3." Three what? Without the sentence, the score is a mood. A good anchor describes a fact that another person could check without asking you.

| Criterion | 0 | 2 | 4 | Cheapest evidence |
|---|---|---|---|---|
| one number | each tool computes its own | the most used metrics match, by course and by month | all match, and creating another sum is blocked | one metric, two tools, one week |
| way back | there is none | within a month, with work | on the same day, with nothing redone | undo it on purpose on one dashboard |
| cost | more than 12 new person-months a year | from 6 to 12 | almost nothing beyond today | a written quote and the sum for whoever maintains it |
| time | more than a year until the first person notices | up to six months | up to one month | the date someone uses it, not the date it is ready |

The bands are invented and serve as a model. The last column is the one usually missing. It swaps an argument about the score for a small task. When two people disagree between 1 and 3, the useful question is **which one-week experiment would show who is right?**

A review of studies on rubrics in higher education comes close to this: clarity of language is a central concern for validity, and a well-used rubric leads different people to similar readings [@reddy2009]. It deals with assessing students. The step to architecture choices is ours.

Write a letter beside each score as well: **M** for measured, **R** for another organisation's report, **P** for predicted. Aroeira's shared layer has P in nearly everything. That does not eliminate it. It shows where to spend the first week.

## Line 2: the floor does not fit inside the sum, and that can be proved
Somebody will propose a simplification: "instead of a minimum, raise the weight of the important criterion". It looks equivalent. It is not, and the difference has a size.

::: teorema How much weight a minimum demands
Scores are whole numbers from 0 to $M$. One mandatory criterion has weight $w$, and the others have total weight $W$. The weighted sum guarantees that **any** option meeting the minimum ranks above **any** option missing it only if
$$ w > M\,W $$
:::

::: demonstracao
Take the worst case. One option meets the minimum by one point and scores 0 in everything else. The other is one point below the minimum and scores $M$ in everything else. The difference between the sums is $w - M W$. It is positive only when $w > MW$. In any other pair, the advantage in the mandatory criterion is at least one point and the disadvantage in the rest is at most $MW$, so the condition is also sufficient.
:::

On Pilar's sheet, $M = 4$ and the other criteria add up to 7. The weight would have to go above 28, instead of 3. That would be 80% of the decision in a single criterion, and the other three would become tie-breakers. Whoever wants a floor and uses a weight ends up with a ruler that ignores almost everything.

With two mandatory criteria, the situation is worse.

::: teorema Two minimums do not fit in the same sum
Suppose two mandatory criteria, with minimums $b_1$ and $b_2$ below the top score $M$. No pair of weights makes the weighted sum put every option that meets both above every option that misses one.
:::

::: demonstracao
Let $w_1$ and $w_2$ be the weights. Compare an option that barely meets both minimums, with $b_1$ and $b_2$ and zero in the rest, with another that scores $b_1 - 1$ in the first and the top score in the second. For the first to win we need $w_1 > (M - b_2)\,w_2$. Swapping the roles, we need $w_2 > (M - b_1)\,w_1$. Since the minimums are below $M$, both factors are at least 1. So $w_1 > w_2$ and $w_2 > w_1$, which is impossible.
:::

Aroeira has two mandatory ones. **No adjustment of weights would make the sum respect both.** The minimum is not a whim of method: it is information the sum cannot hold.

The distinction has an old name. In 1970, Hillel Einhorn called *noncompensatory* those ways of judging in which one quality does not pay for the lack of another, and showed that they described certain decision data better than the sum [@einhorn1970]. People already think this way. It is the spreadsheet that forgets.

There is a price to declare. The floor treats 1 and 2 as different worlds and 2 and 3 as almost equal. If the score has an error of one point, the floor turns that error into elimination. That is why the evidence comes first for the mandatory criteria, and for the options that landed **close** to the line.

## Lines 3 to 5: what to ask once the floor has eliminated
An option eliminated by a criterion deserves a last question: **what would have to change for it to pass, and what would that cost?**

- *Cache.* It would have to touch the definition. Then it would no longer be only a cache. It becomes a complement to the layer.
- *Replace everything.* The zero is for the way back. If the 150 dashboards stay live in both tools during the change, there is a way back, and the score rises. The cost score falls, because the university pays for both. The sum for that coexistence is in [aula:dualrun].
- *Leave it as it is.* It would need an agreement between departments on which dashboard counts in each situation. That costs two meetings. Sometimes it is the best option of the year, and almost nobody dares to propose it in an interview.

The exercise is cheap and has a good side effect: whoever was defending the eliminated option hears the way back in, and not only the refusal.

## What leaving it as it is costs, in hours
"Cost: 4" for the present situation means that nothing new is paid. It does not mean that it is free. Do the sum before Edson asks.

Suppose twelve people spend two hours a week reconciling numbers before meetings. That is 24 hours a week. The minimum layer asks for three people for three months, about 1,440 hours. On saved hours alone, it pays for itself in **sixty weeks**, if it ends all the reconciling, which will not happen.

The result is uncomfortable and useful. The productivity argument is weak, and a careful person does not use it as the main one. What sustains the project is something else: the rector's office answers for that number in public, and a wrong value taken to the ministry or to the newspaper costs more than the hours. Say so in those words, instead of inflating the hours until the sum works. Turning that kind of risk into a decision is in [aula:casodados].

## The middle of the road gets a score too
The scores on the sheet describe the destination. People will live for months in the transition, and in it "one number" may get **worse** before it gets better.

Today, active enrolments has two values. When the shared layer arrives, the first dashboards start to show the new value. Those that have not changed keep the old ones. During those weeks there are **three** numbers for the same question. If nobody gives notice, the rector's office concludes that the project created one more problem.

| Moment | Values live | What to agree beforehand |
|---|---|---|
| today | 2 | say which one counts in each meeting |
| wave under way | up to 3 | mark each dashboard as "new definition" or "under review" |
| end of the wave | 1 for the wave's metrics | delete the old formulas |
| if you stop halfway | 1 in part, 2 in the rest | a public list of what was left out |

The table suggests a rule for building the waves: change **all the dashboards of a metric in the same week**, instead of spreading a metric over three waves. It clashes with the rule of starting with the most opened dashboards, and the clash is real. The tie-break we use: a metric that goes public changes all at once; the others follow use.

In an interview, ask yourself for the score of the **worst month**, as well as the final score. If the worst month gets zero in a mandatory criterion, the route needs another design, even if the destination is good.

## The way back has an expiry date
The 3 for "way back" holds at the start and shrinks. In the first week, going back means reconnecting the old formula. After three months, somebody has already built reports on the new definition, and going back breaks those too. When the old formulas are deleted, going back becomes a project.

Write the date beside the score: "back in a day until the end of the wave; after that, in a month". And choose the day you lose the way back **on purpose**, with a condition: two weeks with no unexplained difference by course. Keeping the way back for ever has a price, which is looking after two sums. Losing it without noticing has another. Degrees of reversal and how to prove them are in [aula:reversivel].

## What it is worth to be able to stop halfway
The minimum layer gained an extra point for "way back". Its value also appears in another sum.

::: teorema When starting small pays
Doing everything at once costs $a + b$. Doing first the part that costs $a$ allows stopping with chance $p$; if it is necessary to go on, the second part costs $b$ plus rework $r$. Starting small is cheaper, on average, when
$$ p > \frac{r}{b + r} $$
:::

::: demonstracao
The average cost of starting small is $a + (1-p)(b + r)$. It is less than $a + b$ when $(1-p)(b+r) < b$, that is, $1 - p < \frac{b}{b+r}$, which is equivalent to $p > \frac{r}{b+r}$.
:::

With nine person-months in each half and two of rework, the limit is $2/11 = 18\%$. If there is one chance in five that the divergence ends with twelve metrics, starting small already pays. Note that the formula does not even count what is learnt along the way.

The rework decides. If the first part is done in a way that has to be redone, $r$ grows, and the limit rises: with $r = 9$, a 50% chance of stopping would be needed. That is why the first wave uses the **same** way of defining metrics as the complete layer, with fewer metrics, and not a different shortcut. The value of being able to give up has a theory of its own in [aula:opcoes].

## Choosing the first wave is truly hard
The program in the previous part tested every combination. With six metrics, there are few. With sixty, choosing twenty gives more than four thousand trillion combinations.

::: teorema Freeing the most dashboards is hard
Given dashboards, the metrics each one uses and a limit of $k$ metrics, deciding whether at least $q$ dashboards can be freed is an NP-hard problem, even if each dashboard uses only two metrics and all have the same importance.
:::

::: demonstracao
Start from the clique problem, which is NP-hard: given a drawing of points and lines, are there $k$ points all joined to one another? Turn each point into a metric and each line into a dashboard that uses the two metrics at its ends. Ask whether $k$ metrics free $q = k(k-1)/2$ dashboards. Among $k$ points there are at most $k(k-1)/2$ lines, and that number is reached only when all are joined to one another. The answer is yes exactly when the clique exists. A fast method for the dashboards would give a fast method for the clique.
:::

The general problem, with different values and costs, has been studied under the name of set-union knapsack. Olivier Goldschmidt, David Nehme and Gang Yu showed that it stays hard even in very restricted cases, and mention the partitioning of databases among its applications [@goldschmidt1994].

What do you do with this in an interview? Three practical things. First: distrust anyone who presents the perfect order. Second: with up to about twenty metrics, the computer tests everything in seconds. Third: with more, group the dashboards that use the same set and choose **groups**, not loose metrics. That is what "grants and cost" taught.

## The cache sums, with the number worth memorising
The cache came back in the challenge of the first pass, in the right role. It remains to know how far it can miss.

By the reasoning in [aula:little], the average number of open queries is what escapes the cache per second, times the duration. If $\lambda$ is the arrival rate, $s$ the duration, $h$ the hit rate and $C$ the database's limit, the sum works when $\lambda (1-h) s \le C$. Isolate the hit rate:

$$ h^\ast = 1 - \frac{C}{\lambda s} = 1 - \frac{30}{48 \times 2} \approx 69\% $$

The plan that "has 80%" has eleven points of slack. And the mean does not tell everything, because queries arrive in clusters.

```python rodar
from math import exp

PER_SECOND, LASTS, FIT = 48, 2, 30


def goes_over(limit, mean):
    term = total = exp(-mean)
    for n in range(1, limit + 1):
        term *= mean / n
        total += term
    return 1 - total


print(f"lowest hit rate: {1 - FIT / (PER_SECOND * LASTS):.0%}")
for hit in (0.8, 0.75, 0.7, 0.4, 0.2, 0):
    running = PER_SECOND * (1 - hit) * LASTS
    print(
        f"hit rate {hit:.0%}: {running:.0f} open on average,"
        f" over {FIT} for {goes_over(FIT, running):.0%}"
        " of the time"
    )
```

The program assumes independent arrivals, in which case the number of open queries follows the Poisson distribution. With an 80% hit rate, the database goes over its limit for about 1% of the time. With 75%, for 10%. With 70%, which still fits on average, for more than a third. **Between "comfortable" and "stuck" there are ten points of hit rate.**

```svg alt="Bar chart: with a hit rate of 80% the database is over its limit for 1% of the time; with 75%, for 10%; with 70%, for 37%; with 40%, all the time" legenda="Read from left to right. From 80% to 70% the hit rate falls ten points and the time over the limit shoots up; the last bar jumps to 40%. The 69% line is where the mean draws level with the limit."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Time with the database over its limit</text><rect x="30" y="193" width="60" height="3" rx="3" fill="#34d399"/><text x="60" y="185" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">1%</text><text x="60" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">80%</text><rect x="122" y="182" width="60" height="14" rx="3" fill="#facc15"/><text x="152" y="174" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">10%</text><text x="152" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">75%</text><rect x="214" y="144" width="60" height="52" rx="3" fill="#fb8b8b"/><text x="244" y="136" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">37%</text><text x="244" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">70%</text><rect x="306" y="56" width="60" height="140" rx="3" fill="#fb8b8b"/><text x="336" y="48" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">100%</text><text x="336" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">40%</text><path d="M20 196H390" stroke="#94a3b8" stroke-width="1.5"/><path d="M290 60V200" stroke="#c084fc" stroke-width="2" stroke-dasharray="5 4"/><text x="284" y="58" font-size="15" text-anchor="end" fill="#c084fc">the mean breaks even at 69%</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">cache hit rate</text></svg>
```

Two times of day bring the hit rate down. One is the first hour of the morning, after the nightly load, when everything that was stored has gone stale: the hit rate starts at zero and 96 queries compete for 30 places. The other is enrolment day, when everyone filters by their own course and nobody repeats anybody's question. For the first there is a cheap remedy, which is to have a program open the twenty most used dashboards before eight.

## What changes on the sheet when the reader changes
The rubric was written to decide. The same sheet, read by the rector's office, answers another question. Prepare three versions of the same line:

- For **Ciro**, from the rector's office: "in a month, enrolments will have a single value, and you will know what it counts".
- For **Vânia**, from technology: "the definitions come out of the tools; the replacement you want gets cheaper".
- For **Ubiratan**, from analysis: "your dashboards stay; twelve sums will come ready-made, and you say if any of them is wrong".

They are three sentences about the same decision, with none contradicting another. If you can write only two, there is someone who loses with the plan and has not been told yet.

# quebre
## The university that replaced everything and lost the telephone
There is a case study almost with Aroeira's brief. A private university in the United States had three systems that did not talk to each other, with paper carrying information from one to the next. The leadership chose a single integrated warehouse. Michael Curran interviewed, for ninety minutes each, four people who ran academic units and lived through the change [@curran2012, p. 17 to 19].

On paper, the criterion "one number" was met. In practice, three effects appeared:

- **Less access.** Data that these people used to look up alone became visible only to their superiors. One of them said that, unable to get the data for a daily report on students at risk, they began to make the numbers up [@curran2012, p. 20].
- **More error.** A student with the full name in one database and an initial in the other became two people. Those who saw the error could not correct it [@curran2012, p. 20].
- **Isolation.** The system replaced the phone calls that used to settle the exceptions. More than a year later, their satisfaction had not come back [@curran2012, p. 22].

All four say they received adequate training and that the problems were visible from the first day, and nobody wanted to hear [@curran2012, p. 23]. The system went through a six-month pilot, according to one of them [@curran2012, p. 21].

It is a small study, with people chosen by convenience, and the researcher himself had taken part in the migration and knew them. It does not measure how often this happens. It shows **which criterion was missing from the sheet**: no row asked who would lose access, nor who could correct an error. Add a mandatory question to your rubric: *after the change, does anyone who can do their own work today stop being able to?*

## The opposite case: replace the engine and hold the screen
The University of Brasília dissertation tells the other half. The proposal replaced the database underneath and had one requirement: to keep the analysis tools that people already used. The reason is written down. They had taken months to adapt and were already building their own reports without help [@silveira2020, p. 69]. Compatibility with the in-house tool weighed in the choice of the new database [@silveira2020, p. 40 and 41].

It is this lesson's rubric in action, with a mandatory criterion that was not technical. The same work shows a limit of method. The decision between two candidate databases was taken by comparing advantages and disadvantages, with no performance test between them, and one was eliminated because it could not run one of the queries [@silveira2020, p. 39]. That is a floor, well applied: there is no point in measuring the speed of something that does not answer the question.

The study does not report use in production. We do not know whether the replacement took place or what people thought of it.

## The right sum for the generic problem
Neal Ford, Mark Richards, Pramod Sadalage and Zhamak Dehghani describe a trap that fits our table entirely. Someone compares two solutions on many criteria, and one wins comfortably. When the context of that specific problem is added, most of the criteria stop mattering and the choice reverses [@ford2021, p. 405 to 407].

Aroeira's cache is that. In "solutions for improving dashboards", it does well at almost everything. In "two values for active enrolments", three of the four criteria hardly speak about the problem. The defence is one question per row: **would this criterion stay on the sheet if the brief were a different one?** If it would stay in any brief, it describes your taste. It may remain, as long as it does not decide alone.

## The ruler that changes length when the favourite walks in
Pilar thought of touching the weight and gave up. The temptation has been measured. In experiments by Eric Uhlmann and Geoffrey Cohen, people assessing applications came to consider more important the quality that the preferred candidate had. Those who committed to the criteria **before** seeing the applications did not show that preference, in the experiment that tested the remedy [@uhlmann2005, p. 476 and 478]. The details of the study and what it says about gender are in [aula:ponderar].

The equivalent for architecture costs a minute: write criteria, minimums and the date, show them to whoever will decide and only then open the proposals. In an interview, say out loud: "before comparing, I want to agree with you what cannot be missing". The listener becomes a witness to the ruler.

## "Score and weight" is advised against
A serious objection deserves space. The 2026 edition of the British guide **advises against** deciding by a plain criteria analysis, the kind with scores and weights, because it lacks an objective basis and can reduce transparency. It accepts a more rigorous version, in which the weight comes from the size of the difference between the worst and the best option, with a specialist leading, and only for making the shortlist [@greenbook2026, § 5.14 and 5.15].

::: debate Then is this lesson's rubric bad practice?
**Against the rubric.** Weights such as 3 and 2 were chosen because they looked reasonable. Nobody asked how much money a point of "way back" is worth. The final number gives an opinion the air of a measurement.

**In favour.** The guide is about public spending, with months of analysis and specialised people. Pilar has forty-five minutes. The real alternative to her table is not a cost-benefit analysis: it is the preference of whoever speaks loudest.

**Where we stand.** The objection hits the sum and spares the floor. In this lesson, what decides is the minimum, and it does not depend on any weight. The sum only ranks those that passed, and the decision between two approved options deserves a sentence with a reason, not the difference between 30 and 26. If the choice involves a lot of money or people outside, do the rigorous version.
:::

## The row "leave it as it is" also pulls
Putting the present situation in the table corrects one defect and can bring another. People tend to stay with the option already in force, for the very fact that it is in force.

William Samuelson and Richard Zeckhauser showed this in 1988. In 2021, Qinyu Xiao and colleagues repeated four of the situations with more than three hundred people in each of two experiments registered before collection. The effect reappeared in three, among them one about dividing a budget. In one, choosing the colour of a car, there was no substantial support [@xiao2021]. The new study was read in the abstract, and the 1988 one through it.

On Pilar's sheet, the risk is that someone looks at the 28 in the first row and sighs with relief. Two defences, from this lesson: write the present situation **with what it costs per month**, not only with high scores; and ask "if we already had the shared layer, would anyone propose going back to two numbers?". If nobody would, the strength of the first row comes from habit.

## The shared layer breaks too
The chosen option has to hear the same harshness.

**It becomes a queue.** If every new metric goes through three people, the departments wait or flee. Fleeing means recreating the sum on their own screen, and the divergence comes back under another name. Who looks after the rules and who does the work is the subject of [aula:sdlake].

**It can erase a legitimate difference.** The teaching office and the university canteen do need different counts. "One number" cannot mean one question. The right thing is two names: *enrolments with a place* and *enrolments in class*. Pilar's criterion, well written, is "one name, one value".

**It gives power.** Whoever chooses the definition chooses what shows. If a suspended enrolment counts as active, dropout looks smaller. That decision belongs to whoever answers for the number before society, not to the team that writes the SQL.

**It requires everyone to read from it.** A tool that cannot query the definition stays out, and its dashboards with it. Find out in the first week.

## The new argument: machines that answer questions about data
Since 2023 there has been one more reason to define metrics outside the screens. Juan Sequeda and colleagues put 43 business questions to a language model about an insurer's database. Reading only the tables, it got 16.7% right. With a formal description of what the data mean, 54.2% [@sequeda2023, p. 2]. The authors worked at a company that sells that kind of description, and almost half of the answers were still wrong.

A 2026 study, by a single author, without peer review and with a hundred questions about artificial data, adds an important caveat. Giving the model the definitions helped it get the metric right and **did not prevent** it from showing data that the person was not allowed to see. Each query had to be checked against the access rule [@pillai2026, abstract]. Defining well and protecting well are two jobs.

If the rector's office asks for "an assistant that answers questions about enrolments", the honest answer joins the two ends: without a definition, the assistant picks one of the two sums for you, and does not say which.

## The gauge: living together is also a plan
Martin Kleppmann recalls a migration from the nineteenth century. English railways had tracks of different widths. Once the standard was chosen, in 1846, the way out was to put a **third rail** on the old lines. Both kinds of train ran on the same route, and the old rail came out when nobody needed it any more. It was expensive and took years, which is why non-standard gauges still exist today [@kleppmann2017, p. 496].

The shared layer is the third rail. Both tools run on it. The warning at the end of the story also applies: **the old rail comes out only if someone has the job of removing it.** Put into the decision the date on which the old formulas will be deleted from the dashboards, and the name of the person who deletes them.

## When a rubric gets in the way
- **There is only one possible option.** A contract that expires, a law with a date. Write the plan and the risks. The table would be theatre.
- **The cause is still unknown.** If nobody knows why the numbers diverge, compare hypotheses, not solutions.
- **You can test both.** When trying costs less than arguing, try.
- **Whoever decides has already decided.** A rubric used to decorate a finished choice spends the trust that the next one will need.

# agora
::: exercicio Warm-up: the score of doing nothing
A fictional health centre compares three ways forward for its vaccine dashboard. The criteria are correct data (weight 4, mandatory, minimum 2), cost (2) and time (2), with scores from 0 to 4. The supplier proposes a prettier dashboard: scores 1, 3 and 3. Score the present situation, in which the data have the same error, and compare.
:::
::: solucao
Today: correct data 1, cost 4, time 4. Sum $4 + 8 + 8 = 20$. The proposal adds up to $4 + 6 + 6 = 16$. It ranks **below** doing nothing, and both miss the minimum.

The conclusion for the meeting: neither will do, and an option that touches the data is missing. If the supplier says that the new dashboard helps to find the error, ask them to show how, and then the 1 changes for a reason.
:::

::: exercicio Write the anchor
Rewrite the score "4 for ease of use" as a fact that another person could check in an afternoon.
:::
::: solucao
One version: "five people who have never seen the dashboard find the number of enrolments in their own course in under two minutes, with no help". The 2 would be "three of the five"; the 0, "none".

The quality test for the anchor: would two people who dislike each other reach the same score? "Intuitive interface" does not pass that test.
:::

::: exercicio Where the floor becomes a sum
With scores from 0 to 4 and a single mandatory criterion with minimum 2, the other criteria have total weight 5. (a) Which weight would guarantee the floor through the sum? (b) What share of the decision would it take? (c) With a scale from 0 to 10, what happens?
:::
::: solucao
*(a)* $w > 4 \times 5 = 20$, so 21 with whole weights. *(b)* $21/26 \approx 81\%$. *(c)* $w > 50$, or more than 91% of the total. The finer the scale, the more the mandatory criterion has to swallow the others. The explicit floor does the same job without touching any weight, on any scale.
:::

::: exercicio The cache on enrolment day
On the first day of enrolment, 2,000 people arrive at 9am, instead of 1,200. The rest of the sum from the first pass does not change: each opens a dashboard every 300 seconds, with 12 queries of 2 seconds, and the database can handle 30 at once. (a) What is the lowest hit rate for the cache? (b) Is it realistic? (c) What do you propose besides the cache?
:::
::: solucao
*(a)* There are $2{,}000 \times 12 / 300 = 80$ queries a second. $h^\ast = 1 - 30/(80 \times 2) = 81.25\%$. That draws the mean level with the limit; for slack similar to an ordinary day's, with a mean near 19, it would be 88%.

*(b)* It is unlikely. On that day each person filters their own course, and repetition falls exactly when the load rises.

*(c)* Reducing the queries per screen from 12 to 4 cuts the load to a third and lowers the minimum hit rate to about 44%. Publishing a plain page with the day's numbers, generated every ten minutes, takes out of the queue those who want only the total. And agree what appears when it does not fit: the last result, with the time in view.
:::

::: exercicio The misleading pair
Add to the waves program a dashboard that uses grants and enrolments, with 30 openings. (a) Does the best pair change? (b) Prove that always choosing the metric that frees the most at that moment can end up as far from the ideal as you like.
:::
::: solucao
*(a)* No. Enrolments and grants now free $50 + 30 = 80$, still below the 160 of grants and cost.

*(b)* Take one dashboard that uses only metric $a$, with 1 opening, and another that uses $b$ and $c$ together, with $X$ openings. There is budget for two metrics. In the first step, $a$ frees 1, and $b$ and $c$ alone free 0. The greedy rule chooses $a$. In the second step, no single metric completes the large dashboard. The result is 1; the ideal is $X$. Since $X$ can be any number, the distance has no limit. $\blacksquare$

The practical remedy is to let the rule choose **bundles**: evaluate at once the set of metrics each dashboard requires.
:::

::: exercicio Repair the statement
Rewrite in up to three sentences: "I'd go for a semantic layer, because it's best practice and solves governance, and then we migrate the dashboards."
:::
::: solucao
One version: "The problem is that active enrolments has two formulas, so the first thing that changes is the definition, not the tool. I start with twelve metrics that diverge, in three months, and stop there if the divergence ends. The score that would bring me down is whether both tools can read the same definition, and I test that in the first week."

What changed: "best practice" became a cause; "then we migrate" became a scope with a stopping point; and the test that would make the person give up appeared.
:::

::: exercicio Qualifying level: the rubric of those who have already lost
The fictional Instituto Federal do Vale do Jacuí has 90 dashboards in a tool whose contract ends in ten months. Renewal costs double. These papers arrived.

| Source | What it says |
|---|---|
| Leadership | A rubric with five criteria. "Meeting the contract" has weight 5; access for the coordinators does not appear. |
| Technology | "We converted 10 dashboards in a month. The 90 take nine months." The ten were the simplest. |
| Coordinators | A letter: "in the last replacement we lost the dropout reports for a semester". |
| Usage log | 22 dashboards have 85% of the openings. Another 41 were not opened in the last twelve months. |
| Audit | Two dropout dashboards with different values. One of them goes to the ministry. |

The leadership asks for a one-page recommendation. (a) What is missing from the rubric? (b) Is technology's deadline reliable? (c) Which way do you propose, with minimums and dates? (d) What would make you change your mind?
:::
::: solucao
**There is more than one defensible answer.** This is one.

*(a)* Three rows are missing. The present situation, which includes paying double. Access: *no coordinator is left without the reports they use*, as a minimum, because the letter shows that this has already happened. And the definition: the dashboard that goes to the ministry needs a single value. "Meeting the contract" is a deadline, and becomes a minimum with a date instead of a weight of 5.

*(b)* No. Ten in a month was the speed for the simple ones. If the others take twice as long, the remaining 80 need 16 months. The number also answers the wrong question: 41 dashboards were not opened in a year, and perhaps do not need converting.

*(c)* First month: archive a copy of the 41, notify the owners and give thirty days for anyone to complain. Define dropout once, with the person who answers to the ministry. Months 2 to 5: convert the 22 most opened, with the coordinators checking their own reports before the old screen goes. Months 6 to 8: the remaining 27. Two months of slack are left. In the fifth month there is a scheduled decision: if fewer than 22 have been accepted, negotiate a short extension for a few users right away, instead of finding out in the tenth.

The sum: 49 dashboards to convert, ten already done. If all ten are among them, 39 are left, about six a month up to the eighth. That is fewer than the ten already demonstrated, with a margin for the difficult ones.

*(d)* I would change it if most of the ten converted were among the 41 with no use; if any of the 41 were required by law once a year or less, which a twelve-month log may not show; or if the supplier accepted a cheap extension, which turns the deadline into a cost.

**Marking criteria.** A good answer (1) judges not changing, with the doubled price; (2) turns access into a minimum; (3) distrusts the sample of simple dashboards; (4) does not convert what nobody uses, and protects rare and mandatory use; (5) separates the definition of dropout from the change of tool; (6) sets a decision point before the end. Marks are lost by those who add up the scores of the rubric received without questioning it.

**Another defensible answer:** renew for a year, paying double, and use the time to define metrics first. It is good if double is small next to the cost of getting the ministry's number wrong. It has to come with the date on which the second renewal will be refused.
:::

## The sheet Pilar would bring, ready to copy
| Field | Filled in for Aroeira |
|---|---|
| Problem, in one sentence | "active enrolments" has two values, and the rector's office does not know which to state |
| What cannot be missing | one name, one value; a way back within a month; nobody loses access to what they use |
| Present situation, by the same ruler | misses the first; passes the other two |
| Options, with who loses in each | minimum layer, complete layer, cache, replacement, as it is |
| The score that brings me down, and the test | can both tools read the same definition? one week, one person |
| First delivery | enrolments, in thirty days, with an owner and a date |
| Stopping point | three months: if the divergence has ended, do not go on out of habit |
| What will be deleted, when and by whom | the old formulas in the wave's dashboards, at the end of each wave |
| What would make me redo this sheet | a contract that ends, a new ministry rule, a tool that cannot read the definition |

## A small study that fits in a semester
**Question.** Does adding the present situation as a row of the table change the choice of people assessing architecture options?

**Design.** Sixty people who work with data receive the same fictional case, with three options and four criteria. Half, drawn at random, receive the table with a fourth row, "leave it as it is", already scored. All give their recommendation and write the reason.

**Measures.** How many choose the option that does not solve the problem. How many ask for a new option. Whether they mention the original defect in the reason.

**Analysis.** Difference of proportions with an interval. With thirty per group, only large differences show: for example, 50% against 15%. Treat it as a pilot and publish the result even if it is null.

**Threats to validity.** One more row also gives more reading time; a third group with a neutral row would help to separate the effects. Volunteers from one community do not represent real committees. Ready-made scores may suggest the answer, and a second study should ask people to fill them in.

# lembrar
## What is firm and what is a bet
**Firm**, because it can be proved: a minimum does not fit in a reasonable weight, and two minimums fit in no weight at all; choosing the metrics that free the most dashboards is hard in the general case; there is a cache hit rate below which the sum does not work.

**Observed, with few people or in one place only:** the loss of access and contact after total integration; the reversal of performance with volume; the formal definition that helps machines get more right.

**A bet:** that Aroeira's shared layer will reach 3 for "one number". That is why Pilar set the test for the first week.

## Debates that continue
**Define at the centre or in the departments?** A single definition reduces the divergence and creates a queue. Definition by department runs faster and diverges again. The texts read here describe the gains of centralising through the eyes of those who built the layer [@boucher2019; @hyde2024]. We did not find, in this search, an independent study that measured both forms side by side.

**Should the definition live in the database or in a separate service?** Hyde and Fremlin defend SQL itself, because everyone already speaks the language [@hyde2024, section 1]. Those who sell separate layers argue that a company has more than one database. Both positions have an interest in the result. The deciding question is local: how many engines need to read the same metric?

## Open problems
- **What does divergence cost?** Everyone feels it, and almost nobody measures it. *How to investigate:* record for a quarter, in a few organisations, the hours spent reconciling numbers before meetings. *Threat:* those who record start to reconcile less, or to notice more.
- **Does the rubric improve the decision or only the explanation of it?** *How to investigate:* follow platform decisions for two years, with and without a ruler written beforehand, and compare how many were redone. *Threat:* organised teams use rubrics and also decide better for other reasons.
- **Who loses access after an integration?** Curran's study heard four people [@curran2012]. *How to investigate:* compare, before and after, the permissions and queries of each post. The record already exists in almost every database.
- **Does guidance for the census remove the divergence within institutions?** Ferreira proposed a manual for the coordinators at the university in Bahia [@ferreira2018]. *How to investigate:* measure the corrections sent before and after the manual is used.

## What would make this lesson change its advice
- If analysis tools came to read each other's definitions through an open standard, the separate layer would lose much of its reason.
- If a study showed that teams with an explicit floor often turn down good options, because of uncertain scores, the floor would apply only after the test.
- If changing tools became almost free, with automatic conversion and a guaranteed return, the zero for "way back" would vanish, and Vânia's option would deserve another afternoon.

## On Monday
1. Take your team's last platform decision and score "leave it as it is". Compare.
2. Find a number with two values. Write the two definitions in one line each. Ask whether both can exist under different names.
3. Beside each score in your next table, write M, R or P. Choose the P most likely to bring you down and schedule the test.
4. Count how many dashboards nobody has opened in a year, and ask about them before migrating them.
5. Write down the name of whoever loses access with the change. Call that person.

## For a panel, in four sentences
"The defect is in the definition, so the first thing that changes is the definition. The cache gets the same score as doing nothing, and the replacement has no way back; that is why they stay out for now. I start with twelve metrics in three months, and stop there if the divergence ends. The assumption that brings me down is that both tools can read the same definition: in a week I will be back with the answer."
