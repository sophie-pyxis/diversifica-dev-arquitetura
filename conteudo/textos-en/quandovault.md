# ideia
## The question is about three quantities, and none of them is volume
The "vault or not" discussion usually starts from the size of the data. That is the wrong start. What the model buys is the ability to **add** without touching what already exists. How much that is worth depends on three quantities.

::: definicao The three quantities of the decision
**Overlapping sources** ($S$): how many systems describe the same entities. **Change** ($\lambda$): how many structural changes arrive per year, counting new sources, new columns and relationships that change. **Proof** ($P$): how often someone demands to know what was known on a given date, and which system it came from.
:::

Ten terabytes from a single source, stable and never audited, don't call for a vault. A hundred megabytes from fifteen clinic systems that contradict each other may well do. Volume comes in later, as a cost.

## People who used it report a threshold, and it isn't a law
There are few field studies, and it is worth knowing what each one saw.

| Study | Setting | What it says about when to use it |
|---|---|---|
| Giebler and colleagues, 2019 | one large manufacturer, three areas; production had more than 600 systems | flexibility useful in all three areas, with five problems the method's reference didn't solve [@giebler2019, p. 6-10] |
| Vines and Tanasescu, 2024 | eight professionals, all with more than ten years' experience | the best case would have around ten source systems; the reporting layer stays dimensional [@vines2024, p. 3601-3602] |
| Gribova, 2022 | review of 14 papers | cites Naamane and Jovanovic: environments with high compliance demands and frequent change [@gribova2022, p. 7] |
| Arab, 2026 | conceptual comparison, with no measurement | no method is always best; the vault calls for automation and a consumption layer on top [@arab2026, p. 19] |

The number "ten" needs care. It comes from eight interviews, with people who work for multinationals in Romania and used the same database. The authors themselves declare the limitation of the sample [@vines2024, p. 3603]. Treat it as an informed guess, useful for doubting a project with two sources, and not enough to approve one with eleven.

The short part arrived at four, with made-up hours. The gap between four and ten isn't a contradiction to be settled: the threshold depends on your prices, and the "Watch it run" part shows how much it moves.

## Vault and audit aren't synonyms
The most repeated argument for the vault is auditing. The study by Giebler and colleagues has a table comparing the vault with the dimensional model and with a versioned third normal form. In the "auditability" row, **all three** get a "yes" [@giebler2019, p. 12-13]. A star with type 2 history ([aula:scd]) keeps versions too. What sets the vault apart, in that table, is integrating many sources, loading in parallel and changing structure.

That forces us to refine the question. An audit may ask for four things, and each has its own minimum cost.

| What the audit asks for | The minimum that meets it |
|---|---|
| The value published on a date | keep the published report |
| The history of an attribute | a type 2 dimension |
| What each system sent, and when | an immutable raw archive, with date and source |
| What was known, across sources, on any date and often | a vault, or an equivalent history area |

Only the last row calls for a structure you can query by source and by date. The other three have cheaper answers. Jovanović and colleagues, in fact, treat the vault as **one** of the ways to build a permanent history area, alongside the anchor model [@jovanovic2012, p. 121].

## What this decision is not
**It isn't vault against star.** Whoever adopts the vault builds the star as well, because querying it directly is slow and hard. The real choice is between "raw and star" and "raw, vault and star".

**It isn't for the whole company.** The method lets you use a vault in one core and shorter models elsewhere. The question is answered area by area.

**It isn't final.** With the raw data kept, the choice can be reviewed. That is the most important part of Aurora's decision, and "Line by line" proves why.

# imagine
## The oven explains the fixed cost and hides the option
The industrial oven gets one point right: there is a cost you pay before the first loaf, and it is only diluted by quantity. The comparison misleads in three others.

**Loaves can be counted; sources can't.** Two hundred loaves an hour are all alike. Two sources can be gentle or dreadful. A system with a clean key and documentation costs a fraction of a spreadsheet maintained by three people. Counting sources is a first approximation, not a measurement.

**The oven doesn't change recipe on its own.** In a bakery, tomorrow's menu is known. In data integration, surprise is what you are buying cover for: the vault is insurance against changes that don't have a name yet. Insurance is worth it only when the risk exists and the loss is large.

**You can store the flour.** The picture suggests choosing the oven today and living with it. With data, keeping the original ingredient costs little and leaves both doors open. Whoever stores the flour can bake at home now and buy the oven later.

# preveja
## The count in the example is a ceiling
The code in the short part assumes that every source talks about every entity. Most don't. The test system knows patient and test, and knows nothing about insurers. Call **coverage** $c$ the fraction of the source and entity combinations that really exist. With $E$ entities, $R$ relationships and $S$ sources, the number of tables is

$$ V(S) = E + R + c \cdot E \cdot S $$

```python rodar
def tables(entities, relationships, sources, coverage):
    satellites = round(entities * sources * coverage)
    return entities + relationships + satellites


print("sources  coverage 100%  coverage 40%")
for sources in (1, 2, 6, 12):
    high = tables(5, 4, sources, 1.0)
    low = tables(5, 4, sources, 0.4)
    print(f"{sources:>7}  {high:>14}  {low:>13}")
```

With 40% coverage, twelve sources give 33 tables, not 69. The slope of the line is $c \cdot E$: each new source brings, on average, two tables instead of five. Before discussing the model, fill in that matrix of sources by entities. It fits on one sheet and usually changes the conversation.

The formula also shows what it ignores. Satellites can be split by speed of change and by sensitivity, which raises the count. Relationships brought by several sources gain satellites of their own. And twenty tables generated from the same template don't cost twenty times one table.

## Estimates tend to err in the same direction
An estimate of hours is a prediction, and there is data on how it goes wrong. Moløkken and Jørgensen gathered the surveys available up to 2003: between 60% and 80% of software projects went over their planned effort or schedule, and the average overrun was between 30% and 40% [@molokken2004, p. 1 of the PDF]. The same authors distrust larger numbers, such as the 89% of a much-quoted consultancy.

The consequence for the decision isn't intuitive. If both alternatives overran in the same proportion, the break-even point wouldn't move: multiplying both sides by 1.35 preserves the equality. What changes the decision is an **unequal** overrun. And there is reason to expect inequality: a team knows one technique better than the other. Vines and Tanasescu's interviewees report delays from underestimating the testing period and difficulties from lack of knowledge of the method [@vines2024, p. 3602]. Someone who has never built a vault tends to misjudge it more.

## Will more sources arrive?
"The business changes all the time" is the standard argument for flexibility. How often does a database's structure really change? Vassiliadis studied the schema history of open source projects. Of the 327 repositories copied, 70% showed no change or very little change over their lives [@vassiliadis2021, p. 6 of the PDF]. In an earlier study, with eight databases, he and Zarras gave the tendency a name: gravitation to rigidity. Developers avoid changing tables because the code around them breaks [@vassiliadis2017, p. 2 of the PDF].

::: limite What these numbers don't say
These are databases of open source applications, not corporate sources of a data warehouse. An integrated database receives the changes of **all** its sources: with 12 sources, each with a 10% chance of changing in a month, the chance that at least one changes is $1 - 0.9^{12}$, or 72%. The stability of each part lives alongside the instability of the whole.
:::

The useful exercise is to look back. How many sources came in over the last three years? How many changed structure? A team that answers "one and none" is buying insurance against something that hasn't happened.

# rodar
## The break-even point has a formula, and it is unstable
Call $F_v$ and $F_e$ the starting costs of the vault and the star, and $m_v$ and $m_e$ the costs per source. The two costs meet at

$$ S^* = \frac{F_v - F_e}{m_e - m_v} $$

With the made-up numbers from the short part, $S^* = (300 - 100)/(70 - 20) = 4$. See what happens when only one of the four numbers changes, the vault's cost per source:

| Vault's cost per source | Break-even point |
|---|---|
| 20 h | 4.0 sources |
| 30 h | 5.0 |
| 40 h | 6.7 |
| 50 h | 10.0 |
| 60 h | 20.0 |
| 70 h or more | never |

The difference between the two costs per source is in the denominator. When they get close, the break-even point runs off into the distance. That is why the code generator settles the matter: without it, the vault's cost per source climbs towards the star's, and the advantage vanishes. The difference between "four sources" and "ten sources" fits into a 30-hour mistake in the estimate.

```svg alt="Curve of the break-even point by the vault's cost per source: 4 sources at 20 hours, 5 at 30, 6.7 at 40, 10 at 50 and 20 at 60" legenda="Across, the vault's cost per source. Upwards, from how many sources it pays off. The closer to the star's cost, 70 hours, the more the curve shoots up."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M60 30V215H385" fill="none" stroke="#64748b" stroke-width="2.5"/><path d="M76.8 182.7L79.6 182.4L82.4 182.1L85.2 181.7L88.0 181.4L90.8 181.1L93.6 180.7L96.4 180.4L99.2 180.0L102.0 179.6L104.8 179.3L107.6 178.9L110.4 178.5L113.2 178.1L116.0 177.7L118.8 177.2L121.6 176.8L124.4 176.4L127.2 175.9L130.0 175.5L132.8 175.0L135.6 174.5L138.4 174.0L141.2 173.5L144.0 173.0L146.8 172.5L149.6 171.9L152.4 171.4L155.2 170.8L158.0 170.2L160.8 169.6L163.6 169.0L166.4 168.3L169.2 167.7L172.0 167.0L174.8 166.3L177.6 165.6L180.4 164.9L183.2 164.1L186.0 163.3L188.8 162.5L191.6 161.7L194.4 160.8L197.2 159.9L200.0 159.0L202.8 158.1L205.6 157.1L208.4 156.1L211.2 155.0L214.0 153.9L216.8 152.8L219.6 151.6L222.4 150.4L225.2 149.1L228.0 147.8L230.8 146.4L233.6 145.0L236.4 143.5L239.2 142.0L242.0 140.3L244.8 138.6L247.6 136.9L250.4 135.0L253.2 133.0L256.0 131.0L258.8 128.8L261.6 126.6L264.4 124.2L267.2 121.7L270.0 119.0L272.8 116.2L275.6 113.2L278.4 110.0L281.2 106.6L284.0 103.0L286.8 99.1L289.6 95.0L292.4 90.6L295.2 85.8L298.0 80.6L300.8 75.0L303.6 68.9L306.4 62.3L309.2 55.0L312.0 47.0L314.8 38.2" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M368.0 30V215" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="360.0" y="204" fill="#fb8b8b" font-size="15" text-anchor="end">cost of the star</text><circle cx="88.0" cy="181.4" r="7" fill="#facc15"/><text x="78.0" y="171.4" fill="#facc15" font-size="16" text-anchor="end" font-weight="700">4</text><circle cx="200.0" cy="159.0" r="7" fill="#facc15"/><text x="190.0" y="149.0" fill="#facc15" font-size="16" text-anchor="end" font-weight="700">6.7</text><circle cx="256.0" cy="131.0" r="7" fill="#facc15"/><text x="246.0" y="121.0" fill="#facc15" font-size="16" text-anchor="end" font-weight="700">10</text><circle cx="312.0" cy="47.0" r="7" fill="#facc15"/><text x="302.0" y="37.0" fill="#facc15" font-size="16" text-anchor="end" font-weight="700">20</text><text x="88.0" y="235" fill="#a9b7c6" font-size="15" text-anchor="middle">20 h</text><text x="200.0" y="235" fill="#a9b7c6" font-size="15" text-anchor="middle">40 h</text><text x="312.0" y="235" fill="#a9b7c6" font-size="15" text-anchor="middle">60 h</text><text x="222" y="258" fill="#e6edf3" font-size="15" text-anchor="middle">vault's cost per source</text><text x="66" y="22" fill="#e6edf3" font-size="15" text-anchor="start">break-even point, in sources</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="5s" repeatCount="indefinite" path="M76.8 182.7L93.6 180.7L110.4 178.5L127.2 175.9L144.0 173.0L160.8 169.6L177.6 165.6L194.4 160.8L211.2 155.0L228.0 147.8L244.8 138.6L261.6 126.6L278.4 110.0L295.2 85.8L312.0 47.0"/></circle></svg>
```

## Instead of one number, a share of scenarios
Since nobody knows the four costs, ask in how many plausible scenarios the vault wins. The program multiplies each estimate by 0.7, 1, 1.4 or 1.9, in all 256 combinations. The factors are this lesson's choice: a little slack downwards and more upwards, because overruns are more common than savings.

```python rodar
from itertools import product

FACTORS = (0.7, 1.0, 1.4, 1.9)


def vault_wins(sources, errors):
    a, b, c, d = errors
    vault = 300 * a + 20 * b * sources
    star = 100 * c + 70 * d * sources
    return vault < star


def share(sources):
    cases = list(product(FACTORS, repeat=4))
    wins = sum(vault_wins(sources, errors) for errors in cases)
    return wins / len(cases)


for sources in (1, 2, 3, 4, 6, 8, 12):
    part = f"{share(sources):.0%}"
    print(f"{sources:>2} sources: vault in {part} of cases")
```

Read the result as a map, not as a probability: the scenarios aren't equally likely in the world. The map has three regions. With one or two sources, the vault loses in at least three quarters of the scenarios. With eight or more, it wins in at least three quarters. Between three and six, the sum of hours **doesn't decide**, and pressing on with more decimal places is a waste of time. There, what decides is the proof required, the team and the chance of growth.

The middle band explains why competent teams disagree. They aren't doing the sums wrong. They are in a region where the sum has no answer.

## The cost of asking grows with the size of the question
The short part counted 10 joins for three entities and two sources. The general rule, for a path with $q$ entities and $s$ satellites on each, is: $q$ hubs, $q - 1$ links and $q \cdot s$ satellites, which gives $q + (q - 1) + qs - 1 = q(s + 2) - 2$ joins.

```python rodar
def joins(entities, satellites, with_hub=True):
    hubs = entities if with_hub else 0
    links = entities - 1
    return hubs + links + entities * satellites - 1


print("entities  2 satellites  skipping the hub  star")
for q in (2, 3, 5):
    print(f"{q:>8}  {joins(q, 2):>12}", f"{joins(q, 2, False):>16}  {q:>4}")
```

The third column shows a saving the example didn't use. The link and the satellite already store the hash key. If the query doesn't need the business code, it can skip the hub, and the total falls to $q(s + 1) - 2$. Even so, the star asks for $q$ joins. No shortcut changes the order of magnitude.

Does that turn into time? In a master's experiment with thirteen queries on a laptop, the vault was a little slower than the star with row storage, and several times slower with column storage. The lesson [aula:tresmod] redoes those sums and criticises the experiment. Vines and Tanasescu's interviewees call performance a bottleneck and recommend the dimensional layer for reporting [@vines2024, p. 3602].

## Space comes in as well
The same experiment gives a storage measurement. With the same data, the star took about 4.5 GB and the vault about 13 GB, with 18.5 million rows against 6.2 million [@schiller2016, p. 59-60]. That is 2.9 times the space, without any history: only repeated keys, dates and sources. It is one case, with a fact table that is huge next to the dimensions. Storage tends to be the cheap part of the bill. Reading all that space every day isn't.

# linhas
## Keeping the raw data leaves the vault's door open
Aurora chose to keep the data as it arrived and publish a star. The justification is usually given in one sentence: "if we need to, we'll build the vault later". Is that true? Under what conditions?

::: teorema The vault can be rebuilt from the raw data
Suppose the raw archive keeps **every** delivery, unchanged, each with its arrival date, source and content. Then the vault that would have been built day by day can be reconstructed in full, at any moment, and comes out the same.
:::
::: demonstracao
A vault load is a program that reads one delivery at a time, with its date and source, and changes hubs, links and satellites. The result depends only on the initial state, which is empty, and on the sequence of deliveries. The archive contains the complete sequence and the date of each delivery. Running the same program over it passes through the same states and reaches the same result.
:::

```python rodar
from collections import defaultdict

DELIVERIES = [
    ("1 Mar", "diary", {"patient": "P1", "plan": "A"}),
    ("1 Mar", "tests", {"patient": "P1", "allergy": "no"}),
    ("9 Mar", "diary", {"patient": "P1", "plan": "B"}),
    ("12 Mar", "diary", {"patient": "P1", "plan": "B"}),
    ("12 Mar", "diary", {"patient": "P2", "plan": "A"}),
]


def build_vault(deliveries):
    hub, satellites = {}, defaultdict(list)
    for day, source, row in deliveries:
        key = row["patient"]
        hub.setdefault(key, (day, source))
        data = {c: v for c, v in row.items() if c != "patient"}
        versions = satellites[(source, key)]
        if not versions or versions[-1][1] != data:
            versions.append((day, data))
    return hub, satellites


hub, satellites = build_vault(DELIVERIES)
print("hub:", hub)
for key, versions in sorted(satellites.items()):
    print(key, versions)
```

The delivery of 12 March for patient P1 produced no version, because nothing had changed. The program found that out on its own, by reading the history. The proof is short, and it is the **hypotheses** that take work:
- **Every delivery.** If the source sends only the day's state and a load failed, that day won't come back.
- **Unchanged.** Whoever "corrects" a raw file destroys the proof. A correction is a new delivery.
- **With arrival date and source.** An archive without those two fields is a pile of data with no history.
- **Readable.** A format nobody opens any more, or a column whose meaning has been lost, counts as missing. Keep the schema with it.

The opposite path doesn't exist. From a star with overwritten attributes, you can't recover what each source said. That is why Aurora's third option, "star only", was rejected: it is the only one that closes a door.

```svg alt="From the sources, data goes to the raw archive. From the raw archive two solid arrows leave: to the star and to the vault. From the star back to the raw archive there is a crossed-out arrow" legenda="Follow the arrows. From the raw data you can rebuild the star and the vault. From the star there is no way back."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="10" y="96" width="92" height="54" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="56.0" y="129.0" fill="#a9b7c6" font-size="16" text-anchor="middle" font-weight="700">sources</text><rect x="150" y="86" width="100" height="74" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200.0" y="120.0" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">raw</text><text x="200.0" y="141.0" fill="#e6edf3" font-size="15" text-anchor="middle">complete</text><rect x="296" y="24" width="94" height="54" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="343.0" y="57.0" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">star</text><rect x="296" y="170" width="94" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="343.0" y="203.0" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">vault</text><path d="M103 123H146" stroke="#a9b7c6" stroke-width="3"/><path d="M251 108L292 60" stroke="#6aaeff" stroke-width="3"/><path d="M251 140L292 190" stroke="#34d399" stroke-width="3"/><path d="M137 116l10 7l-10 7" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M281 63l12-4l0 12" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M292 179l1 13l-12 -4" fill="none" stroke="#34d399" stroke-width="3"/><path d="M193 73l7 10l7-10" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M296 38H200V82" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><path d="M230 28l20 20M250 28l-20 20" stroke="#fb8b8b" stroke-width="4"/><text x="120" y="44" fill="#fb8b8b" font-size="15" text-anchor="middle">there is no</text><text x="120" y="64" fill="#fb8b8b" font-size="15" text-anchor="middle">way back</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M103 123H146"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M251 108L292 60"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M251 140L292 190"/></circle><text x="200" y="248" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">keep the raw data and you can change your mind</text></svg>
```

## When waiting is worth more than being right
With the raw data kept, starting with the star is a bet with a way out. How much is the way out worth? Use the made-up hours from the short part. There are two sources today. With chance $p$, $k$ new sources will arrive.

- Starting with the vault costs 340 hours, plus $20k$ if the sources arrive.
- Starting with the star costs 240. If the sources arrive, there are two ways out: extend the star, for $70k$, or switch to the vault, for $T$ hours. You choose the smaller.

Starting with the vault pays off when $340 + 20kp < 240 + p \cdot \min(70k, T)$, that is, when

$$ p > \frac{100}{\min(70k, T) - 20k} $$

and it never pays off if the denominator is 100 or less.

```python rodar
def minimum_chance(new, switch):
    beyond_the_star = min(70 * new, switch)
    gain = beyond_the_star - 20 * new
    return 100 / gain if gain > 100 else None


print("new sources  switching costs  start with the vault if")
for new in (2, 4, 10):
    for switch in (250, 400, 700):
        p = minimum_chance(new, switch)
        text = "never" if p is None else f"chance > {p:.0%}"
        print(f"{new:>11}  {switch:>13} h  {text}")
```

Three readings come out of the table. With two new sources, not even certainty of growth justifies starting with the vault. With four, the chance has to exceed a half, and the cost of switching hardly matters, because extending the star is cheaper than switching. Only with ten new sources **and** an expensive switch does a small chance, of 20%, already justify the vault today.

The model leaves three things out. Switching later catches the system in use, with people depending on it, and that costs more than hours. Waiting brings information: in a year, the team knows the sources and makes fewer mistakes. And, in ten weeks, Aurora needs a dashboard. The first factor pulls towards the vault, and the other two pull towards waiting. The general idea, of matching the rigour of a decision to the cost of going back, is in [aula:reversivel].

## A generated table doesn't cost the same as a written one
The vault has many tables and few **templates**. Every hub is loaded in the same way, and the same goes for links and satellites. If $a$ is the cost of building and testing a template and $b$ that of configuring each table, the total is $3a + bV$ with a generator. Without one, it is $dV$, where $d$ is the cost of writing and testing a load by hand. The generator pays off when $V > 3a/(d - b)$.

With made-up numbers, $a = 40$, $b = 1$ and $d = 7$ hours, the limit is 20 tables. Aurora, with 19, would be on the border. With a ready-made tool, $a$ falls and turns into licence fees and learning time.

What evidence is there that automation works? Oliveira, in a dissertation at ISCTE, in Lisbon, used an automation tool to build a repository in third normal form and five dimensional areas in eight weeks, with one person [@oliveira2019, p. 64]. The result is impressive and proves less than it seems to. The author herself notes that there was no equal project, done by hand, to compare it with, and that the opinion survey had 19 answers [@oliveira2019, p. 67]. And one detail matters to this lesson: with automation, one person delivered a star and a repository **without** a vault. The tool lowers the cost of every model, not only the vault's.

Automation also has a border. Krneta and colleagues, who propose an algorithm to derive dimensional areas from a vault, recognise that defining measures and dimensions requires the participation of the users [@krneta2016, p. 475]. The template writes the load. It doesn't discover the business key or the meaning of "active patient".

## Between the two extremes there are four stops
The discussion usually sets vault against star, and leaves out the models in the middle. They deserve a row each, because sometimes they are the answer.

| Alternative | What it keeps of the past | What it costs | When to look at it |
|---|---|---|---|
| Raw and star | everything in the raw archive, versions in the dimension | answering rare questions takes programming | few sources, small team |
| Third normal form with versions | every change, in head and version tables | the structure changes when the source does | few sources, rich in relationships |
| The open table's own versions | snapshots of the whole table ([aula:viagem]) | lasts only as long as the retention period | undoing a recent mistake |
| A vault only in the disputed core | everything, per source, where it matters | two techniques under one roof | two or three entities coming from many sources |
| Full vault | everything, per source | tables, templates and a team | many sources, frequent change and proof |

The second row is the one most often forgotten. Giebler and colleagues compared it with the vault: it too is independent of the use case and allows auditing, but it suffers from structural change and from dependence between loads [@giebler2019, p. 12-13]. If the sources are two and stable, those weaknesses hardly show.

The third is deceptive. An open table lets you read yesterday's state, and some conclude that history is taken care of. It keeps snapshots for a period, for operational use, and the regular clean-up deletes them. It serves to repair this week's accident, not to answer an audit about three years ago.

The fourth is often the best answer for a large company with a single point of conflict. If patient and insurer come from nine systems and everything else from one, the vault of two entities has 2 hubs, 1 link and up to 18 satellites. The rest takes the short road. The cost is maintaining two ways of working, and it requires one written sentence saying which criterion sends an entity to one side or the other.

## How companies actually choose
So far, the decision has been treated as a sum. Ariyachandra investigated, in a PhD thesis, how it happens. She interviewed experts and then analysed 384 responses from companies that already had a data warehouse, spread over three architectures: independent areas, Kimball's bus and a central repository [@ariyachandra2004, p. 163 and 238].

The factors with the greatest predictive power were three: seeing the data warehouse as strategic infrastructure, the perceived ability of the team and the availability of resources [@ariyachandra2004, p. 213]. None is a property of the data.

And the result? The independent areas came out below the others in quality and benefit. Between the bus and the central repository there was **no significant difference** in success, although the repository cost more and took longer [@ariyachandra2004, p. 233-236]. The author offers an explanation: the two architectures copied ideas from each other until they became alike.

For our decision, the study suggests two things and proves neither, because it dates from 2004 and doesn't include the vault. The first: between two architectures that integrate data with discipline, the choice may matter less than the existence of the discipline. The second: if the team is what predicts the choice, it is as well to ask about it out loud. The answers were given from memory, by people who took part in the choice, which favours generous assessments [@ariyachandra2004, p. 234].

## The rule asks for the result, and hardly anyone has got there
The Basel principles for risk data ask for an architecture that supports aggregation in normal times and in crisis, and for data reconciled with its sources [@bcbs239]. They name no table model. They even ask for something the vault, on its own, doesn't give: a dictionary of concepts, so that data has the same definition across the bank, and an effort towards one authoritative source for each type of risk [@bcbs239, paragraphs 36 and 37]. The vault keeps what each system said. Deciding who is right is another step. Anyone who says "the regulator requires Data Vault" is selling something.

The 2023 progress report shows where the difficulty lies. Of 31 banks of global importance, **two** fully complied with all the principles, and no principle was met by all of them [@bcbs559, p. 3]. Among the obstacles, supervisors point to old systems, the lack of a common vocabulary and incomplete lineage, as well as boards that give the subject neither budget nor attention [@bcbs559, p. 5]. A model with the source on every row helps with lineage. A common vocabulary and the board's attention don't come with any model.

# quebre
## Six ways for a vault to go wrong, with the sign of each
| What happens | Sign that shows early | What to do |
|---|---|---|
| A vault without a star, with BI connected to it | dashboards with more than five joins | publish the dimensional layer before the third dashboard |
| A hub per system, not per concept | two patient hubs | go back to the business and define the key |
| Business rules everywhere | the same calculation in two loads | separate raw from calculated, with an owner |
| Templates nobody understands | only one person can change a load | stop creating tables and train the team |
| A vault with one source | every satellite comes from the same system | freeze the vault and serve from the raw data |
| Money already spent as an argument | "now that we've started..." | redo the sum with only what remains to be spent |

The second and third signs have a basis in the field. In the study by Giebler and colleagues, the problems not covered by the method's reference were five: codes that were ambiguous between sources, rules that weren't clearly technical or business (currency conversion, for example), sensor data in volume, roles in a relationship (billing and delivery address) and where to store the results of analyses [@giebler2019, p. 9-10]. The authors conclude that the model serves, **provided that** the company writes its own complementary rules [@giebler2019, p. 11]. A team of two has to put that work into the bill.

The last sign is the most common and the most human. The 300 hours already spent won't come back, and don't enter today's decision. What enters is: how much remains for the vault to be useful, against how much remains for the alternative to be useful, starting from what exists now.

## Leaving a vault is a project too
Whoever has inherited a vault that doesn't pay for itself has three ways out, in increasing order of cost.

1. **Freeze it.** No new tables. New sources go to the raw archive and the star, and what exists keeps loading. It costs little and already stops the growth.
2. **Empty it from above.** The star starts reading from the raw archive, one dimension at a time, with both versions running in parallel until the totals match. The vault loses readers until it has none.
3. **Archive and switch off.** Export the satellites to the raw archive, with date and source, and delete the loads. The history stays, the maintenance ends.

The step you can't skip is checking whether the raw archive covers the vault's period. In many projects, the vault was created before there was a raw archive, and it is the only copy of the past. In that case, the satellites **are** the archive, and deleting them is the mistake with no way back.

## Whoever announced the vault needs a door to leave by
The three exits above are technical. There is nearly always a fourth difficulty: someone promised the vault in public. The scene is composite and fictional, with made-up numbers.

A company runs four toll roads under a concession. Fourteen months ago, at the annual meeting, Gilberto, a director, announced "a vault that will answer any question about any day". There were three sources. There are still three. Nobody has yet asked what was known on a given date. Nilo, who looks after the dashboards, has waited five months for the traffic numbers from the toll plazas.

Anahí led the build. She does the sum again, as the table instructs, **only with what is left to spend**:

| Path | Hours left | When Nilo gets his numbers |
|---|---|---|
| Finish the vault and build the star on top | 900 | in seven months |
| Freeze the vault (120) and build the star from the raw data (260) | 380 | in three months |

The 2,900 hours already spent are not in the table, and that is the first thing Gilberto notices. "So we threw away 14 months?"

### All three have something to lose
**Gilberto** gave his word. If the vault stops, his next promise will be worth less, including the budget he defends for the team. **Anahí** learned the method at night, on her own account, and the project is the proof that she knows it. She is the one who brought the sum that ends it, which takes courage and is hardly ever noticed. **Nilo** is right about the deadline, and talks about it with an irony that shuts the conversation down.

Look at Gilberto's objection after the pause: "and if they buy another concession?". It may be a technical argument, and the part "Line by line" teaches how to treat it: with what chance, and how many sources? It may also be a way of not saying "I promised". There is no need to guess. Answer the technical question seriously and make room for the other one.

### The research isn't all on one side
Roth, Robbert and Straus gathered 98 measurements and concluded that the effect of past spending exists, with a size that depends on the type of decision [@roth2014]. We read the abstract.

"Take it to the committee" doesn't solve it alone either. In Brazil, Paraboni and colleagues gave five situations to 190 students, who answered alone, in pairs or in threes. One of them: put 3 million reais more into a project that has already cost 15, when another company is already advertising a more modern model. Those who would continue were 76.5% of the people alone, 90% of the pairs and almost all the threes. The tests as a whole did not allow the authors to say that groups decide better or worse [@paraboni2019, sections 4 and 5]. These are students, imaginary money and small groups, limits the authors declare.

On the other side, McAfee, Mialon and Mialon argue that taking past spending into account can be **rational**, for three reasons: spending brings information, giving up affects reputation, and there are limits of time and money [@mcafee2010]. Again we read only the abstract. It is a theoretical argument, and it helps here. Gilberto's reputation is a real cost. The mistake would be to let it act in hiding, dressed up as "and if they buy another concession?".

### One more line in the table
Anahí adds the missing line: "cost of turning back in public". And she proposes freezing, with three written conditions:

1. the vault reopens if a fourth source is contracted, or if two audits ask what was known on a date;
2. the current loads stay alive, because the raw data has existed for only eight months, and the vault is the only copy of the six months before that;
3. Gilberto announces the change at the next meeting, with what was learned.

There is a price. Two ways of working live side by side for more than a year, and the frozen vault still asks for 18 hours a month. If the purchase happens in January, they will have lost time. Anahí no longer has the project she was known for, and someone needs to talk to her about the next one.

::: exercicio Write the speech of the person who promised
Write what Gilberto will say at the meeting, in up to six sentences. He can't pretend the plan was always this one, or turn the speech into an apology with no content.
:::
::: solucao
One version: "Last year I announced a vault to answer any question about any day. I expected more sources and more audits, and they didn't come. Carrying on would cost 900 hours; stopping here and publishing the dashboards costs 380. We will stop extending the vault, keep what it holds and deliver the plaza traffic in three months. Anahí did the sum that changed my decision. If a fourth source comes in, I will bring this subject back."

**Marking, from 0 to 5.** Says what was promised and that the decision has changed (1). Says what was expected and did not happen, without blaming the team (1). Shows the sum with what is left, not with what has gone (1). Gives credit to the person who brought the bad news (1). States the sign that reopens the subject (1). Writing "as we always planned" loses a mark.
:::

**One step up.** A principal would have written the exit condition on the day of the announcement, when it cost nobody any pride. A director looks at what the annual meeting itself rewards. If only promises with no review date appear there, every review will look like a retreat, and the next Anahí will keep the sum in a drawer.

## The raw archive fails too
The alternative recommended in this lesson has its own ways of failing, and it would be dishonest to keep quiet about them.

**The archive nobody reads.** Keeping everything without a catalogue produces a lumber room. If answering an audit question takes three weeks of programming, the proof exists in theory. A test: once a quarter, pick a date and a patient and time the answer.

**The dimension that loses versions.** A star with type 2 history keeps only what the load saw. If an attribute changed twice between two loads, the version in the middle doesn't exist anywhere. The vault has exactly the same limit, because it too depends on the delivery. Anyone who needs every change has to read the source database's log ([aula:cdc]).

**The rule that changed.** Rebuilding last year's star with today's rule gives a different number from the one published. Keep the version of the rule with the result. The raw data lets you recalculate, and doesn't say which calculation was used.

**The person who asks to leave.** Immutable and "delete my data" contradict each other. The usual way out is to encrypt each person's data with a key of its own and destroy the key. That holds for the raw archive and for the vault, and has to be designed beforehand.

## What is weak in the evidence for and against
**Who writes.** The method has a book, certification and consultancy. The method's authors are the source of many of the claims about its advantages. Gribova, who reviewed papers only, notes the scarcity of research and of points of view [@gribova2022, p. 12].

**Who answers.** Vines and Tanasescu's interviews were with people who **used** the vault. Those who assessed it and gave up aren't in the sample. That is survivorship bias, and it favours the method.

**What is compared.** We found, in this search, no study that built the same data warehouse with and without a vault and measured effort over years. That is the comparison that would settle the question, and it is expensive. The existing experiments measure query time, which is the part where the vault was already known to lose.

**What is said against.** The criticisms are fragile too. "It's too complex" usually comes from someone who saw a badly run project. A bad project with a vault doesn't prove that the star would have gone better with the same team and the same deadline.

::: limite Where this lesson leans on opinion
The recommendation "raw and star to begin with" combines a proof (the vault can be rebuilt), a model with made-up hours and the author's judgement about small teams. The proof is solid, the model depends on your numbers, and the judgement may be wrong in your case.
:::

# agora
## Exercises from basic to qualifying level
::: exercicio The matrix of sources
A school has four entities (pupil, teacher, class and subject), three relationships and three systems. Enrolment talks about pupil, class and subject. Payroll talks about teacher. Marks talks about pupil and subject. How many satellites would the vault have? And by the ceiling formula?
:::
::: solucao
Adding up the matrix: 3 + 1 + 2 = 6 satellites. The ceiling would be $4 \cdot 3 = 12$. Coverage is 50%. The vault would have $4 + 3 + 6 = 13$ tables, not 19.
:::

::: exercicio Your team's break-even point
A team estimates: vault with 200 starting hours and 45 per source; star with 80 starting hours and 60 per source. Find the break-even point. Then suppose the team underestimates the vault's cost per source by 40%. What happens?
:::
::: solucao
$S^* = (200 - 80)/(60 - 45) = 8$ sources. With 40% more, the vault's cost per source rises to 63 hours, more than the star's. The denominator turns negative, and the break-even point ceases to exist: the star is cheaper for any number of sources. An estimate that goes from "eight" to "never" on a common mistake shouldn't decide anything on its own.
:::

::: exercicio Four audit requests
Give the minimum that meets each request. (a) "Show the report you sent on 30 June." (b) "What address did this patient have in May?" (c) "Prove that the laboratory sent this result on the 12th." (d) "Every week, for any date, compare what the eight systems said about the insurer."
:::
::: solucao
(a) The file of the published report, kept with its date. (b) A dimension with type 2 history. (c) The raw delivery of the 12th, unchanged, with source and date. (d) Here the request is frequent, crosses eight sources and accepts any date. This is the case where a vault, or an equivalent history per source, tends to pay for itself.
:::

::: exercicio Start now or wait
A team has two sources. The costs are the lesson's, and switching later would cost 500 hours. Management says there is a 40% chance of buying a chain that would bring eight sources. Do you start with the vault? And if switching cost 700 hours?
:::
::: solucao
With $k = 8$, extending the star costs $70 \cdot 8 = 560$ hours. With switching at 500, the cheaper way out is 500. The gain is $500 - 160 = 340$, and the limit, $100/340 = 29\%$. Since 40% exceeds 29%, the model recommends the vault. With switching at 700, the cheaper way out becomes extending, 560; the gain is 400 and the limit, 25%. The recommendation stands. Notice that it leans on one number, 40%, which came out of a conversation. Before spending an extra 100 hours, it is worth asking what will be known two months from now.
:::

::: exercicio Find the hole in the guarantee
A team says: "we keep the raw data, we can rebuild everything". The source sends, every night, the current state of the contracts. Last week the load failed for three nights. Besides that, an analyst corrected by hand a file with swapped dates. Which of the theorem's hypotheses were broken, and what can still be stated?
:::
::: solucao
Two. "Every delivery" failed: three snapshots don't exist, and a change that appeared and vanished in those days is invisible. "Unchanged" failed too: the corrected file no longer proves what the source sent. You can still state the state on every other night, and that any change that persisted was seen in the first load afterwards, with a date up to three days late. Measures: ask the source to resend with the original date, if it has it; block writing to the folder; record the correction as a new delivery.
:::

::: exercicio A rule of regret
When nobody will give a probability, one criterion is **regret**: in each future, the difference between the cost of your choice and that of the best possible choice. With $k = 10$ and switching at 400 hours, work out the maximum regret of starting with the vault and of starting with the star. Then show for which values of the switching cost $T$ the criterion changes its choice, assuming $T \le 700$.
:::
::: solucao
If the sources don't come, the vault costs 340 and the star 240. The vault's regret is 100, and the star's, 0. If they come, the vault costs $340 + 200 = 540$, and the star, $240 + 400 = 640$. The vault's regret is 0, and the star's, 100. The maxima are equal, 100 and 100: the criterion is indifferent.

In general, if the sources come, the star costs $240 + T$ and the vault, 540. The star's regret is $\max(0,\ T - 300)$, and the vault's, if they don't come, is always 100. The criterion chooses the star when $T < 400$ and the vault when $T > 400$. It is prudent and ignores probability: it treats a likely future and an unlikely one as equally worrying. Use it when the chance really is unknown, not when it is uncomfortable to estimate.
:::

::: exercicio How much a better forecast is worth
Suppose that, for 30 hours of investigation, the team finds out for certain whether the ten sources will come. Switching costs 700 hours, and today the team believes in a 30% chance. Is it worth investigating? Write the general condition in $p$.
:::
::: solucao
Without investigating, compare the expected costs. Vault: $340 + 0.3 \cdot 200 = 400$. Star: $240 + 0.3 \cdot 700 = 450$. The best choice is the vault, at 400.

Knowing beforehand: if the sources come, you choose the vault, 540; if not, the star, 240. The expected cost is $0.3 \cdot 540 + 0.7 \cdot 240 = 330$. The information saves 70 hours and costs 30. It is worth it.

In general, without information the cost is $\min(340 + 200p,\ 240 + 700p)$, and with information it is $240 + 300p$. The value of the information is $\min(100 - 100p,\ 400p)$. It grows up to the point where the two choices tie, $p = 0.2$, where it is worth 80 hours, and falls after that. Investigating for 30 hours pays off when $400p > 30$ and $100 - 100p > 30$, that is, for $p$ between 7.5% and 70%. The lesson is general: information is worth most when you are in doubt, and little when the answer is already almost certain.
:::

## A script for deciding in one afternoon
1. Fill in the matrix of sources by entities and work out the coverage.
2. List the requests for proof from the last two years and place each one in the table from "The idea".
3. Count the sources that came in and the structural changes over the last three years.
4. Estimate the four costs and vary each by 40%. If the choice changes, the sum doesn't decide.
5. Ask who, by name, can maintain each alternative when the main person leaves.
6. Write down the decision, the reason for rejecting the others and the sign that reopens it. The lesson [aula:adr] shows the format.

## A small and feasible piece of research
The question: **how much effort does a new source cost, with and without a vault?** Choose two projects, open source or internal, one with a vault and the other with a star over raw data. In the repository's history, separate the changes linked to the arrival of each source. For each, count files **created** and files **modified**, and the days between the first and the last change. The method's prediction is clear and can fail: in the vault, modified files should stay close to zero, and in the star they should grow with the number of sources already present. Threats: different teams, sources of different difficulty and few cases. With two dozen sources you can describe, not generalise.

# lembrar
## What holds up each part of the decision
| Statement | Support |
|---|---|
| The vault can be rebuilt from the complete raw archive | proof, with four hypotheses |
| The break-even point is unstable when the costs per source get close | a sum |
| Ten sources is the typical case for the vault | opinion of eight people interviewed |
| The bus and the central repository don't differ in success | survey with 384 responses, from 2004, self-assessed |
| Automation reduces effort | one case with no comparison and 19 answers |
| The vault takes more space | one experiment: 2.9 times, without history |
| Most open source schemas change little | measured in 327 repositories |

## Open questions and how to attack them
::: aberto Does the vault really reduce the cost of change?
It is the central promise, and the evidence is anecdotal. Gribova found the claim repeated in several papers and recorded that its price is complexity [@gribova2022, p. 11]. **Method:** follow for a year the arrival of sources in projects of both kinds. **Data:** repository changes and recorded hours. **Threat:** whoever chooses the vault expects more change and prepares better for it. **What would change the conclusion:** if the effort per source in the star over raw data doesn't grow with the number of sources, the main argument for the vault loses force.
:::

::: aberto Does automation change the choice or only the speed?
If generating code has become cheap for any model, the vault's advantage, having few templates, may shrink. **Method:** build the same case with both structures and the same generator, by teams drawn at random. Oliveira proposes a comparison of this kind between automation and development by hand [@oliveira2019, p. 68]. **Threat:** learning between the first build and the second. **What would change the conclusion:** similar times in building and different ones in maintenance, or the reverse.
:::

::: aberto Language models that read the model
When the one querying is a program that writes SQL, the difficulty of a schema with many joins changes in nature. We found, in this search, no study comparing the two models in that use. **Method:** the same 50 questions, with checked answers, over the star and over the vault. **Threat:** table names help more than structure. **What would change the conclusion:** equal accuracy on both, which would weaken the argument for the dimensional layer as an interface.
:::

## What would change our mind
A good decision carries the condition that overturns it. For Aurora, "raw and star" falls if the fourth source comes in, if a real audit takes more than a few days to answer or if the team gains a generator and experience. For those who already have a vault, the decision falls if, in two years, no source has come in and no question about the past has been asked. In both cases, the sign can be observed, and someone has to be responsible for looking.

To see the three models answer the same questions, go on to [aula:tresmod]. For loading and querying the vault, go back to [aula:vault2].
