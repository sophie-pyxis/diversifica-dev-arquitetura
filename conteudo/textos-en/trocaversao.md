# ideia
## "Support has ended" can mean seven different things
The first pass separated the end of support from the end of the system: it is still switched on the next day. What remains is to separate what, exactly, stops. "Support" is a bundle of promises, and they tend to end on different dates.

::: definicao End of support, in this lesson
The day on which one of the supplier's promises about a version stops being valid. The most common promises are seven: new features, correction of defects, correction of security flaws, changes required by law, compatibility with databases and operating systems, a tool for moving to the next version, and someone who answers. Always say **which one** has ended.
:::

The list is this lesson's own. Four suppliers show why it matters. We read the pages on 30 December 2026; check yours, because they change.

| Supplier | What it promises for the older version | What is left afterwards |
|---|---|---|
| SAP, Business Suite 7 | standard to the end of 2027; extended, optional and paid, to the end of 2030 [@sapmanut] | customer-specific maintenance, with tighter limits from 2031 for third-party databases and Java [@sap2026] |
| Oracle, E-Business Suite 12.2 | main support until at least December 2037, with continuous updates [@oracle2026, p. 7] | sustaining support with no end date, no new corrections, no new security alerts and no new tax changes [@oracle2026, p. 2] |
| Microsoft, fixed policy | at least five years of main support, and extended support for some products [@msfixa]. For Dynamics AX 2012 R3, they ended in October 2021 and January 2023 [@msax] | the product page points to migration |
| TOTVS, Protheus line | corrections and legal changes in the current release or the previous one, if not yet expired [@totvs2026] | questions answered, with a contract in good standing; corrections only with the Extended Warranty, when available [@totvs2026] |

Read the third column from top to bottom. Anyone who hears "lifetime support" imagines someone fixing defects for ever. Oracle's text says the opposite quite clearly: there is someone who answers, and there are no new corrections. For a company in Brazil, the word to look for in any contract is **legislation**. A United Nations report from 2012 described SAP's last stage as one with no legal changes [@jiu2012, p. 19]; ask, in writing, what it will be for you in 2031. A system without new tax changes can become unlawful while working perfectly.

```svg alt="Table of five promises across three vendors after main support ends. New features: no in all three. Fixes and security: limited at SAP. Law: ask SAP. All three: no at Oracle and only paid at TOTVS. Someone answers: yes in all three" legenda="What is left in the last stage: SAP from 2031, Oracle in sustaining support, TOTVS with an expired release. “Paid” is the Extended Warranty, when it exists. “Limited” sums up customer-specific maintenance, whose reach is confirmed in the contract. Read on 30 December 2026."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="190" y="26" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">SAP</text><text x="190" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">2031</text><text x="270" y="26" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">Oracle</text><text x="270" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">sustain.</text><text x="350" y="26" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">Totvs</text><text x="350" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">expired</text><text x="142" y="83" font-size="15" fill="#e6edf3" text-anchor="end">new features</text><rect x="152" y="60" width="76" height="36" rx="6" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="190" y="83" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">no</text><rect x="232" y="60" width="76" height="36" rx="6" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="270" y="83" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">no</text><rect x="312" y="60" width="76" height="36" rx="6" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="350" y="83" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">no</text><text x="142" y="125" font-size="15" fill="#e6edf3" text-anchor="end">new fixes</text><rect x="152" y="102" width="76" height="36" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="190" y="125" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">limited</text><rect x="232" y="102" width="76" height="36" rx="6" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="270" y="125" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">no</text><rect x="312" y="102" width="76" height="36" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="350" y="125" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">paid</text><text x="142" y="167" font-size="15" fill="#e6edf3" text-anchor="end">new security</text><rect x="152" y="144" width="76" height="36" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="190" y="167" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">limited</text><rect x="232" y="144" width="76" height="36" rx="6" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="270" y="167" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">no</text><rect x="312" y="144" width="76" height="36" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="350" y="167" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">paid</text><text x="142" y="209" font-size="15" fill="#e6edf3" text-anchor="end">new law</text><rect x="152" y="186" width="76" height="36" rx="6" fill="#12253c" stroke="#6aaeff" stroke-width="2"/><text x="190" y="209" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">ask</text><rect x="232" y="186" width="76" height="36" rx="6" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="270" y="209" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">no</text><rect x="312" y="186" width="76" height="36" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="350" y="209" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">paid</text><text x="142" y="251" font-size="15" fill="#e6edf3" text-anchor="end">someone answers</text><rect x="152" y="228" width="76" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="190" y="251" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">yes</text><rect x="232" y="228" width="76" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="270" y="251" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">yes</text><rect x="312" y="228" width="76" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="350" y="251" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">yes</text><text x="200" y="296" font-size="15" fill="#a9b7c6" text-anchor="middle">Someone answers. Who fixes is another question.</text></svg>
```

## Who sets the date, and why it exists
There is an honest technical explanation for a version ending. Each living version needs tests, people who know it and corrections made again and again. Keeping ten is expensive, and the money comes out of the next product.

Economists add another. Jeremy Bulow showed, in a model, that a monopolist prefers products with a shorter life than would be efficient, in order to sell again [@bulow1986]. Glenn Ellison and Drew Fudenberg dealt with software and identified conditions in which the supplier releases new versions even when society as a whole would be better off without them [@ellison2000]. These are models: they say what is possible under certain assumptions, not what a company did. We read the abstracts.

::: debate Is the date care or pressure?
**It is care.** Correcting security flaws in old code is difficult and risky. A date known years in advance makes planning possible.

**It is pressure.** In interviews and questionnaires with 23 large organisations, most of them in the United Kingdom and Ireland, five said they upgraded even with no improvement in the new version, so as not to lose support. Another five stayed on the old one and reported slow service and high prices [@feldman2016, p. 11 and 12 of the manuscript].

**What counts.** Both things live in the same date. The productive question is what your company gains besides continuing to be served. If the answer is "nothing", that does not permit you to ignore the date. It permits you to spend the minimum.
:::

The date moves too. The end of maintenance for ECC, the core of Business Suite 7, was 2025 and moved to 2027 in February 2020 [@mushayi2021, p. 16]. Those who had hurried paid to arrive early; those who bet on a postponement won, that time. In October 2026, SAP wrote that the current dates have not changed [@sap2026]. A company may hope for another postponement. Its plan may not.

## A large system lives longer, and that is not praise
It would be natural to suppose that the heaviest system is the first to go. Burton Swanson and Enrique Dans examined 758 systems from 54 organisations and found the opposite: the larger the system, the **more** years of life managers expected of it. They also found a balance. Maintenance effort follows life expectancy: people take less care of what they mean to retire [@swanson2000].

The second finding describes a trap, and the reading that follows is this lesson's. The directors decide, without announcing it, that the ERP will go "at some point". Maintenance shrinks. The system gets worse. The decline becomes an argument for leaving, and the deadline is still open. For years the company has the worst of both worlds: a neglected system and no project. The people who work in it notice first, because their request for a repair always gets the same reply: "that is going to be replaced".

The way out is to give the old system a **written date and a budget up to it**. "It stays until June 2028, and until then we repair whatever stops the factory." The sentence protects people and forces the project to exist.

## Brazilian law has a name for this
Brazil's Software Act, from 1998, uses the expression **technical validity** (*validade técnica*). The licence contract and the tax document must show, legibly, the period of technical validity of the version sold. During that period, whoever markets the program in the country must provide the technical services that keep it working, and the duty continues even if the product is withdrawn from sale, except for fair compensation [@lei9609, arts. 7 and 8].

TOTVS uses the same expression on its lifecycle page [@totvs2026]. Many people who manage a system have never looked for that period in their own contract. Look for it. What the law guarantees in your case, with a signed contract and its amendments, is a question for whoever handles your legal affairs. We read the text published in 1998 and did not check how the courts apply it.

In Europe, the rule changed in 2026. The Commission made SAP's commitments binding, worldwide and for ten years, on software installed at the customer's own premises. Among them: clarifying the conditions for splitting the landscape between providers, allowing customers to terminate licences for products in the final stage of maintenance, with reduced service, and abolishing the fee for those who come back after leaving [@ce2026, p. 1]. The Commission recorded a preliminary concern, not a finding of guilt. For anyone negotiating, the commitments are a list of requests the supplier has already accepted in writing.

## What stays with the neighbouring lessons
Running the old and the new together, and switching off the old, belongs to [aula:dualrun]. The size of the switch belongs to [aula:bigbang]. What it costs to leave a supplier belongs to [aula:lockin]. SAP's editions and the rhythm of each are in [aula:sapmapa]. Here the question is another: **what to decide when another company has set the date, and when to decide it**.

# imagine
## What the lift shows and what it hides
**Where it is right.** The cabin goes up the next day. What has changed is on a shelf far away, and it is noticed only at the first missing part. The residents' calm is real and proves nothing.

**Where it misleads.** A good workshop can copy a lift part. A security correction depends on someone who knows the code, and a new tax rule depends on someone who reads it every month. The alternative workshop exists for software too. Ask what it is able to copy.

**What it hides.** The building has a manager who decides and a resident on the tenth floor who cannot take the stairs. The meeting is about price. The person who depends most on the lift is often the one least seen at the meeting. At Três Ribeiras, that person is whoever receives the milk at four in the morning.

# preveja
## The threat of the date moves fewer people than you would think
The common prediction is that the end of support pushes everyone along. Precious Mushayi tested a version of that idea in South Africa, with 84 valid answers from people in companies that use SAP. Coercive pressure, which includes the supplier's deadline, did **not** appear as a significant factor, either among those who had migrated or among those who had not. Imitation of others and the norms of the field did [@mushayi2021, p. 30, 43, 48 and 49]. Companies seem to look at their neighbour more than at the calendar.

Do not read that as proof that deadlines do not work. The sample was hand-picked, only 26 in every 100 people invited reached the end, and the research dates from 2021, with the deadline still far off. It supports a useful suspicion: if your only argument to the directors is "it ends in 2027", perhaps it will move nobody.

## Three predictions that tend to be wrong
- **"Converting is the option with no change."** It is the one that changes the process least. Even so, it replaces the data model and the database, calls for cleaning up custom programs and brings compulsory simplifications [@sapconversao]. Whoever promises "nobody will notice" will be held to it.
- **"Users will like the new features."** Huoy Min Khoo, Daniel Robey and Srinivasan Rao followed two upgrades, one of SAP and one of Windows. Each has two essential costs: implementing and **relearning**. And not everyone feels a benefit; it depends on the person actually adopting a new function that serves them [@khoo2011].
- **"If we wait, the tool will improve."** Sometimes it does. Sometimes it ends. SAP has warned that the conversion tool for those using a third-party database will be available only until the end of 2030; after that, only a new implementation will be left [@sap2026]. **Waiting can wipe one of the paths off the table.** The Três Ribeiras sheet does not say which database it uses. That is the first missing question.

# rodar
## Two rehearsals, one line, and how many years of history fit in 36 hours
Tales brought two numbers: with 14 years of data, the rehearsal stopped the system for 60 hours; with two years, for 30. The meeting used only the comparison. There is more information in there.

Suppose the stoppage has a fixed part $f$, the same at any volume, and a part $v$ for each year of history carried. Then $P(n) = f + v\,n$, and the two rehearsals give two equations:

$$ f + 14v = 60 \qquad f + 2v = 30 $$

Subtract, and $12v = 30$. Each year weighs 2.5 hours, and the fixed part is 25 hours. **Even carrying no history at all, the factory stops for 25 hours.** Anyone trying to solve everything by cutting data would find that out late.

Now turn it round. How many years fit within the 36-hour limit? $(36-25)/2.5 = 4.4$ years. Since nobody should plan at the limit, keep four hours in reserve for the unexpected: $(32-25)/2.5 = 2.8$ years. The choice of "two years" stops being a guess and gains a reason. Eunice, who wanted more history, can ask for the third year knowing what it costs.

```svg alt="A line rising from 25 hours, with no data, through 30 hours with 2 years and 60 hours with 14 years. The limit line, 36 hours, crosses it at 4.4 years" legenda="The yellow points are the two rehearsals. The blue band is the downtime that exists even with no history carried. The crossing with the dashed line says how many years fit, if the relation really is a straight line."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M50 234H384M50 234V36" stroke="#a9b7c6" stroke-width="2" fill="none"/><rect x="50" y="159" width="308" height="75" fill="#1b2f4a" opacity=".7"/><text x="259.0" y="204" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">25 h fixed</text><path d="M50 159L358 54" stroke="#34d399" stroke-width="3"/><path d="M50 126H384" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><text x="382" y="144" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">limit: 36 h</text><circle cx="94" cy="144" r="7" fill="#facc15"/><circle cx="358" cy="54" r="7" fill="#facc15"/><text x="106" y="156" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">30 h</text><text x="344" y="50" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">60 h</text><path d="M146.8 126V234" stroke="#e6edf3" stroke-width="2"/><text x="153.8" y="226.5" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">4.4 years</text><text x="50" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="94" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="358" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">14</text><text x="12" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">hours of downtime</text><text x="217" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">years of history carried</text></svg>
```

::: limite Two points always make a line
With two rehearsals, any line passes through both, and nothing warns us if the relation is curved. Before trusting the 2.5, run a third rehearsal, with five or six years. The line predicts 37.5 hours for five years. If you get 45, the assumption has fallen, and it is better for it to fall in a rehearsal.
:::

There is a shortcut that changes the sum instead of obeying it: **carry the history later**. The new system goes live with two years, and the others come in little by little or stay in an archive for consultation. The stoppage shrinks. In exchange, for a while the question "how much have we bought from this supplier since 2015?" has two partial answers, and someone has to warn whoever asks.

## The option to wait is worth something, and it has an expiry date
Robert McDonald and Daniel Siegel showed that, when an investment cannot be undone and the future is uncertain, it pays to wait beyond the point at which it starts to be profitable. In simulations with reasonable values, the best course was to wait until the benefit reached **twice** the cost [@mcdonald1986]. Ivone, who wants to wait, has financial theory on her side. The full reasoning lives in [aula:opcoes].

The same theory shows when she stops being right. Waiting has value if three things are true: the wait brings new information, the option is still available, and standing still costs little. With support, the second fails on a known date. And the first deserves a direct question: **what will we know in 2029 that we do not know today?** If nobody answers, you are not waiting. You are putting it off.

::: teorema The last safe date to start
Let $D$ be the deadline at which a path ceases to exist, $L$ the length of the project and $A$ the delay, an uncertain quantity. Starting at $s$ finishes in time with probability of at least $p$ exactly when
$$ s \le D - L - A_p $$
where $A_p$ is the smallest delay that is not exceeded with probability $p$.
:::

::: demonstracao
The project finishes in time when $s + L + A \le D$, that is, $A \le D - L - s$. The probability of that event is at least $p$ if, and only if, $D - L - s \ge A_p$, by the definition of $A_p$. Isolate $s$.
:::

The theorem is almost a subtraction, and it corrects a very common mistake: using the promised length and forgetting the term $A_p$. The program does the sum for Três Ribeiras, with invented chances of delay: 40% of finishing on time, 25% of being three months late, 20% six, 10% a year, 5% a year and a half.

```python rodar
from math import ceil

LIMIT, STANDARD, PROJECT = 48, 12, 18  # months from January 2027
DELAYS = {0: 40, 3: 25, 6: 20, 12: 10, 18: 5}  # months: chance in %


def cover(end):
    return 200 * max(0, ceil((min(end, LIMIT) - STANDARD) / 12))


print("start      fits by 2030   average cover")
for name, start in [
    ("Jan 2027", 0),
    ("Jan 2028", 12),
    ("Jul 2028", 18),
    ("Jan 2029", 24),
    ("Jul 2029", 30),
]:
    chance = cost = 0
    for delay, weight in DELAYS.items():
        end = start + PROJECT + delay
        chance += weight if end <= LIMIT else 0
        cost += weight * cover(end) / 100
    print(f"{name}   {chance:11}%   {cost:11.0f}k")
```

The money column grows slowly and stops at 600 thousand, because after 2030 the cover is not for sale. The chance column stays at 100% for a long time and collapses within six months, from 85% to 40%. **The cost of waiting does not appear in the budget. It appears as the sudden loss of an option.** That is why waiting looks cheap at every meeting, until the last one.

```svg alt="Bars of the chance of finishing by the end of 2030 by start month: 100% in January 2027 and 2028, 95% in July 2028, 85% in January 2029 and 40% in July 2029" legenda="The chance hardly moves for two years and loses 45 points in six months. The chances of delay are invented; the step appears with any list in which finishing on time is the most common case."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><text x="12" y="26" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">chance of finishing by 2030</text><rect x="18" y="62.0" width="62" height="150.0" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="49" y="84.0" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">100%</text><text x="49" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">Jan 27</text><rect x="93" y="62.0" width="62" height="150.0" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="124" y="84.0" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">100%</text><text x="124" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">Jan 28</text><rect x="168" y="69.5" width="62" height="142.5" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="199" y="91.5" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">95%</text><text x="199" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">Jul 28</text><rect x="243" y="84.5" width="62" height="127.5" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="274" y="106.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">85%</text><text x="274" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">Jan 29</text><rect x="318" y="152.0" width="62" height="60.0" rx="4" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="349" y="174.0" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">40%</text><text x="349" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">Jul 29</text><text x="200" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">start month</text></svg>
```

## Four futures on the same sheet
The meeting compared paths assuming everything would go as planned. Another way to decide is to ask, for each path, **how much the company would regret it** if the future were different. The table shows the total cost of each pair, in millions, with invented figures.

| Path | all as planned | factory sold in 2028 | one-year delay | conversion unavailable in 2031 |
|---|---|---|---|---|
| take part now | 8.2 | 8.2 | 9.4 | 8.2 |
| convert now | 7.5 | 7.5 | 8.5 | 7.5 |
| stay and decide in 2030 | 8.6 | 0.2 | 9.8 | 11.6 |

Under "convert", 1.3 million was added for the cost spreadsheet that carries on and for the 540 programs still being tested. The 11.6 is the price of starting again from nothing, because the conversion tool no longer exists, plus the cover.

Regret is the distance to the best in each column:

| Path | planned | sold | delay | no conversion | greatest regret |
|---|---|---|---|---|---|
| take part now | 0.7 | 8.0 | 0.9 | 0.7 | 8.0 |
| convert now | 0 | 7.3 | 0 | 0 | 7.3 |
| stay and decide in 2030 | 1.1 | 0 | 1.3 | 4.1 | 4.1 |

A surprise: by the rule of reducing the greatest regret, **staying** wins. The cause is a single column, the sale. If the chance of selling the factory is real, Ivone is right, and her silence in the meeting may have been hiding that conversation. If a sale is out of the question, remove the column. The greatest regret of staying is still 4.1, that of taking part falls to 0.9 and that of converting to zero.

And converting? It wins almost everything in the table and was rejected. **The table holds only money.** The 60-hour stoppage does not fit in it, and the constraint comes before the comparison. If a new rehearsal with less data fits in 36 hours, converting comes back to the table with good reason, as the first pass warned.

Use the table to discover which question is still unasked, and of whom. Here there was only one, and it fitted into a lunch: "is the factory for sale?".

## Relearning has a price too, and it falls in bad weeks
Khoo and colleagues put people's learning beside implementation, as one of the two essential costs of an upgrade [@khoo2011]. In proposals, it is usually a line called "training". Try to calculate it as what it is: hours of work that yield less.

Suppose 120 people use the Três Ribeiras system. In the first six weeks, each loses 40 minutes a day on average looking for where things have gone. That is $120 \times 30 \times 40 = 144,000$ minutes, or 2,400 hours, or 300 days of work. Invented figures. The planned training was one day per person: 120 days. **Relearning costs two and a half times the training**, and it is in no proposal.

The sum changes the choice of date. Three hundred days of slowness in October, with production at full tilt and year end approaching, cost more than the same three hundred in February. And it changes the choice of path. Converting keeps screens and rules, and may halve the 40 minutes; starting again may double them. Put the line in the comparison, with its uncertainty in view, before someone discovers the cost on the overtime sheet.

## Replacing the bus engine before it breaks
John Rust studied a similar and much older decision: when to replace the engine of a bus. He modelled the choices of the maintenance superintendent at a company in Madison, in the United States, who weighed the cost of keeping an old engine against that of replacing it now, looking ahead [@rust1987]. The model works because wear is measured in miles, and the new engine is the same as the old one.

An enterprise system breaks both conditions. The wear is not on the odometer; it comes from outside, when the law changes or the supplier leaves. And the new version is different from the old. Celeste Ng got there by another road. In a case study, she concluded that the replacement models made for custom programs and for equipment do not cope with a purchased ERP. Customers upgrade in search of benefit. And the new version can **reduce** the changes the customer maintains and the legal patches. On average, those patches cost almost as much as the improvements users asked for [@ng2001].

Keep the last sentence for the conversation with Ivone. Part of what the company spends today maintaining the old version is the price of staying, and it does not appear under that name.

# linhas
## Lines 1 to 3: the paths have salespeople's names and engineering contents
"Brownfield", "greenfield" and "bluefield" appear in every proposal. The words came from construction and hide what is being decided. Translate each path by what it **keeps**:

| Path | Data | Custom programs | Configuration | What is decided afresh |
|---|---|---|---|---|
| convert | all | all, adjusted | kept | the compulsory minimum |
| start again | balances and master data | none, as a rule | new | everything |
| take part, from the shell | chosen | chosen | kept | what was left out |
| take part, from nothing | chosen | some | new, with pieces of the old | most of it |

The last two lines are in SAP's own material. In the first, you copy the system **without the data**, convert that shell and then bring in what matters; it suits cases where most processes carry on. In the second, you install a new system and transfer pieces of the old; it suits cases where most will be redesigned [@sapseletiva]. Três Ribeiras goes by the first: sales and production work, and only costing is redone.

Before the choice there is another distinction, an older one. An upgrade can be **technical**, to go on being served with the same processes, or **functional**, to work in another way [@feldman2016, p. 6 of the manuscript]. The WHO, the UN health agency, with support ending in the same year as a major reform, separated them: first the technical one, then the change projects. The UN inspectors disagreed and recommended using the occasion to simplify processes [@jiu2012, p. 18 and 19]. Both pieces of advice are defensible. The first reduces what can go wrong in one day. The second avoids paying twice for the same disturbance. What does not work is failing to say which of the two you are doing, and discovering at go-live that each department expected a different one.

## Line 4: "it didn't run" depends on how long you looked
Of the 900 programs, 540 did not run in a year. The first pass told you to check year-end closing. You can say how much risk is left.

Suppose a program is used, on average, once every two years, with no fixed date: a report for an inspection, a correction for a rare error. The chance that it does not appear in one year of observation is $e^{-0.5} \approx 61\%$. In two years, 37%. If it is used once every five years, the chance of not appearing in a year rises to 82%. **A year of silence rules out what is monthly quite well, and almost nothing of what is rare.**

The model assumes independent uses, with no calendar. A program that runs every December will certainly appear in twelve months. The danger lies in what is rare **and** irregular: an insurance claim, a product recall, a lawsuit, an audit. In a dairy, recalling a contaminated batch is the rare use that cannot fail.

That is why the 540 deserve three destinations, not one:

1. **Discard**: nobody recognises it, and nothing calls it. The source code is kept; it takes up little room.
2. **Switch off with a bell**: instead of deleting, block it with a message that says whom to call. Six months of a silent bell are worth more than a year of logs.
3. **Carry as insurance**: a few, chosen by those who answer for food safety, tax and legal matters.

The bell works **in the old system, before the switch**, while turning a program back on costs a minute. It is the cheapest work in the whole project and can begin tomorrow, whatever the path.

## Line 5: keeping is not carrying, and carrying is not keeping
The 14 years have three readers with different needs. **Operations** want speed and two years. **Obligation** wants the right document, whole, for as long as the law requires. **Curiosity** wants to compare 2016 with 2026.

James Mensching and Gail Corbitt studied archiving in three large companies and warned that removing data from an ERP is a complex and risky task [@mensching2004]. The reason lies in the way the system stores things: an invoice points to the customer, who points to the address, which has changed. Take out the invoice without the address of the time and you have a document that cannot explain itself.

The test of the archive fits into an afternoon. Ask Eunice for three documents: one from twelve years ago, one that was cancelled and one from a customer whose name has changed. If she can **read and explain** all three without the old system switched on, the archive works. If she needs Raul to build a query, the archive still depends on a person who may not be there.

Two cautions. The period for each document varies with its type and with any dispute about it: those who answer for tax, employment and legal matters define it. And keeping things for ever also has a legal cost when there is personal data; the rules are in [aula:lgpd] and [aula:descarte].

## Line 6: what to redesign, and what to leave alone
The cost of cheese is redone in a spreadsheet every month. Everyone agrees that it has to change, and that is where replacement projects put on weight. Since we are touching costs, why not pricing? And sales targets?

One criterion holds the list down: **redesign now what fails today and already has an owner; the rest comes in after go-live, with a date.** Costing fails every month, and its owner is Ivone. Pricing is an irritation, and nobody has answered who would decide the new rule. It waits.

There is a second sieve, less obvious. Ask whether the redesign **needs** to happen inside the ERP. The costing spreadsheet may have been born because the system stores milk in litres, and the cost depends on the fat. If so, the problem is in the data going in, and a new calculation on the same data will repeat the spreadsheet inside the system, at a higher price. The person who redoes the spreadsheet every month knows the answer. Sit beside them for a morning before you design anything.

## The 360 that stay will not all travel alike
"Carrying 360 programs" sounds like a change of address. In a conversion, the data model changes, and a program that read an old table may read something else. SAP puts cleaning up custom code as the first step, before everything [@sapconversao].

Sort the 360 into four piles, with the person who uses each one and the person who knows the code:

- **the standard already does it**: the new version may have the function that was missing in 2012. The rule in [aula:implantarerp] applies again, from a different starting point;
- **it reads and shows**: reports. Many can leave the ERP and live in a query layer;
- **it writes through the front door**: it uses the published interfaces. Test it and carry it;
- **it writes underneath**: it writes straight into the supplier's tables. This pile is small and holds the risk. Rebuild it, with the technique in [aula:nucleo].

The count that convinces directors is the last pile. If there are 25 programs, the project has 25 points where the switch can corrupt data without warning, and each deserves a test of its own and a name.

## Line 7: operations set the limit, and so does the supplier's supplier
Dalva's 36 hours are the visible constraint. There is another, not on the sheet: **the system does not live alone**. It depends on a database, an operating system, a language, a certificate. Each part has its own date.

SAP's notice of October 2026 is a rare example of a supplier explaining that chain in public. At the end of 2030, extended maintenance ends together with the agreements the company holds with database manufacturers and for Java. After that, not even customer-specific maintenance fully covers a problem in those parts, because the right to repair them is not SAP's [@sap2026].

This holds for any system. A table of five lines, with part, version, owner, date and "what happens the next day", tends to reveal that the true deadline is not the one in the presentation. **The deadline of a set is that of the part that ends first among those you cannot replace separately.**

## One rehearsal answers one question at a time
The Três Ribeiras plan speaks of a "rehearsal", in the singular. There are at least four different questions, and a rehearsal that tries to answer them all answers none.

| Rehearsal | Question | What may be left out |
|---|---|---|
| technical | does the tool reach the end with our data? | the people |
| timing | in how many hours, on the real equipment? | part of the screen tests |
| working | can those who receive milk, invoice and close the month do it? | the full volume |
| dress | everything together, against the clock, with a way back | nothing |

The first can happen early, with an imperfect copy, and its job is to fail while failing is cheap. HMRC places a proof of that kind, with the full set of data, among the assumptions of its plan [@hmrc2026, section 1.6]. The second counts only on the final equipment: 30 hours on a borrowed machine say nothing about Dalva's 36. The third is the one most often cut and the one that finds most surprises. It asks for a day from people who have other work to do.

From each, keep three things: how long every step took, every error message copied, and **what was done by hand to get through**. The last one tends to vanish. It is the one you miss at three in the morning on the real day. The runbook for the night is in [aula:corte].

## The missing line: who still knows
The sheet has programs, data and hours. It has no people. Raul has looked after the 900 programs for ten years. If he leaves in the middle of the 18 months, the 8 million figure stops being true.

The United Kingdom's tax authority wrote that into its own replacement plan: there is a risk that the market takes away the people with the necessary knowledge, and the first reason for rejecting "do nothing" was **losing access to specialists** who solve today's problems [@hmrc2026, sections 2.1 and 5.4]. The support that ends first is often sitting in your own office. The subject has its own lesson in [aula:pessoachave].

# quebre
## A tax authority and the 800 billion argument
In July 2026, the United Kingdom's tax authority, HMRC, published the summary of its business case for replacing its central system. It is an SAP ECC, from 2005, that processes more than £800 billion a year. The document is short, public and deals with the same paths as Três Ribeiras. It is worth reading with a pencil.

**What was rejected, and why** [@hmrc2026, section 2.1]:

- *Staying without support*: it would lose specialists, and a critical failure could stop payments in both directions.
- *Hiring third-party support and not migrating*: it does not resolve the risks of staying on an old platform.
- *Changing supplier*: more than £700 million extra, and more than ten years.

**What was chosen**: extending support for the old one **while** migrating, at a cost between £452.5 million and £536.7 million. Go-live is planned for May 2029, a year and a half after standard maintenance ends [@hmrc2026, sections 2.3, 4.1 and 5.2]. It is the Três Ribeiras design: paying to stay, with a project under way.

There is good practice in it. The plan reduces the size of the database before migration. A test conversion, with the full set of data, is there to knock down assumptions [@hmrc2026, sections 1.3 and 1.6]. The dress rehearsal is set for November 2028, six months before the cutover.

Now the pencil. In its list of benefits, the document sets the protection of the £800 billion collected each year "against" a maximum cost of £536 million [@hmrc2026, section 2.3]. With that division, any project pays for itself a thousand times over. The value that passes through the system is not the value the project saves. The benefit is the **reduction in expected loss**: the chance of a serious stoppage without the project, minus the chance with it, times what would be lost in that stoppage. Tax that is a week late is not tax lost.

::: exemplo The same mistake, factory-sized
Três Ribeiras sells 400 million a year through its ERP. Writing "the project protects 400 million" ends the conversation and informs nobody. Suppose a serious stoppage costs 3 million, that the yearly chance rises from 2% to 10% without support, and that the project prevents that rise. The benefit is $0.08 \times 3 = 0.24$ million a year, or 240 thousand. Invented figures.

Against 8 million, that is little. The project needs another justification: the costing spreadsheet that disappears, the 540 programs nobody tests any more, the tax rule that would never arrive. It is better to find that out while writing the proposal than to hear it from Ivone.
:::

The same summary has more honest benefits, of £173.3 million to £604 million in efficiency [@hmrc2026, section 2.3]. The range is wide, and publishing it wide is a virtue. The outcome is not yet known: the project is beginning.

## The sentence "doing nothing is not an option"
Another British programme, which gathers four departments, states in every version of its business case that there **is no** feasible option of doing nothing: the technology of three of them is reaching the end of support [@synergy2026, section 1.2]. It may be true. The sentence calls for care because it changes the conversation: from "why spend" to "how much to spend".

Always write the "stay" line, with its price and consequence, even if the recommendation is to leave. It is the ruler for the others. And it protects whoever proposes: if the project is cut in half in 2028, the company already knows what happens to those who stay.

## The shared date that brought nobody together
When the deadlines of many systems fall close together, a seductive idea appears: replace them all at once with one. The British government saw that window at the start of the decade, with the systems of several departments reaching the end of their life or contract, and designed five clusters to take advantage of it [@nao2026, p. 14].

In March 2026, the auditor's verdict was mixed. There was no single person with a mandate to secure the departments' entry, and the commitment of two of them, which already had modern systems, was not clear [@nao2026, p. 9 and 11]. For someone who has recently invested, other people's date is no date at all. Joining would mean losing functions and paying again.

The lesson serves corporate groups and holding companies. **A shared deadline creates an occasion, not a shared interest.** Before proposing "let's take the chance to unify", list who has recently invested. Those units will pay for your saving. Either they get something in return, or they have a date of their own, later, agreed from the start. How each cluster adopted the same standard and diverged is in [aula:implantarerp].

## What is known about running without corrections
There is little public research on unsupported ERPs, and those who talk most about the subject sell the solution. Two measurements from elsewhere help to give a sense of proportion.

The first is about devices connected to the internet, such as routers. Dingding Wang and colleagues gathered 294 security flaws in discontinued models from one manufacturer. More than half, 182, were discovered **after** the end of support. Some repairs still came out, with no set rule and for part of the models [@wang2021, p. 1 to 3 of the manuscript]. The end of support does not freeze the number of known flaws. A router exposed on the street, though, is not an ERP behind three doors.

The second corrects the optimism of those who are up to date. Raviv Murciano-Goroff, Ran Zhuo and Shane Greenstein followed the servers of more than 150 thousand organisations in the United States, from 2000 to 2018. In 57% there was software with a severe flaw **when a corrected version already existed** [@murciano2024]. Having support and applying the correction are different things. If your company takes eight months to install a package, part of the difference between "supported" and "unsupported" has already been lost, and recovering it is cheaper than any project in this lesson.

## The outside workshop: what it repairs and what it does not
There are companies that maintain old versions for less than the manufacturer charges. The European Commission recorded that they compete with SAP, often on better commercial terms [@ce2026, p. 2]. For a company that is going to close a factory in three years, it may be the right choice.

Before signing, go through the seven promises in the definition, one by one. Who reads the law and delivers the tax rule? In how many days? Who repairs the core, if the code is not theirs? Does the current contract allow someone from outside to access the system? What happens to the right to future versions? And the one about leaving day: if we want to go back to the manufacturer, how much does it cost? With the 2026 commitments, the last answer has improved for SAP software installed on the customer's premises. HMRC assessed this path and rejected it, because it did not deal with the reason for the replacement. Their reason may not be yours.

In this search, we did not find an independent study comparing the results of those who left for a third party with those who stayed.

## The cloud does away with the date, not with the work
"Go to the cloud and never upgrade again" sums up the promise. What disappears is the choice of day. In Microsoft's Dynamics 365, for example, there are four updates a year, and the company has to accept at least two [@msonever].

Elise Bjelland and Moutaz Haddara interviewed 15 users from ten Norwegian organisations, and staff of the supplier, about a cloud ERP that updates itself four times a year. Nobody wanted to go back to the old model [@bjelland2018, p. 6 and 14]. And the problems were concrete: an update two days before a tax deadline, a function that stopped working, notes that were too technical. Only seven of the 15 read the release notes [@bjelland2018, p. 10, 13 and 16]. One person compared the situation to driving by the rear-view mirror, and twelve of 14 did not feel in control [@bjelland2018, p. 15].

One of the authors worked for the supplier under study, as the article shows on its first page. The uncomfortable results gain weight for that; the praise calls for a discount.

What changes is the shape. Building works of 18 months every ten years become one afternoon a quarter, for ever. Someone needs to have that afternoon, a set of tests that runs by itself and a calendar that sets updates against the closing of the books. A company that moves to the cloud and lets that person go has traded one large date for forty small ones.

## In Brazil: the new version arrives, and the asset department complains
Brazilian research on upgrades is scarce. Alexandre Rizzuto de Oliveira studied the arrival of version 12 of Protheus in the asset department of Dataprev, a public technology company, in 2016. The impact was large, both positive and negative, and gaps remained between people's routine and what the system did [@oliveira2018]. Onivaldo Valentim, at the Federal University of São Carlos, began with a question that still holds: why does upgrading R/3, SAP's earlier generation, demand almost as much effort as implementing it? [@valentim2010]. The full texts would not open, and we report only what the abstracts say.

Both point to the same place: an upgrade is sold as maintenance and lived as an implementation. If your training budget for "only a change of version" is zero, reopen the spreadsheet.

## Those who stay to look after the old one
For 18 months Três Ribeiras will have two teams: that of the new system and the one that keeps the milk coming in through the old. The first learns, travels and appears in the presentation. The second answers the phone. In the study by Mehrizi and colleagues, keeping technical people on the old product took a major effort of persuasion, because they saw colleagues working on the new one and felt they were being left behind [@mehrizi2019, appendix A].

There are three possible arrangements, and none comes free. **Separate teams** give focus and create two classes of people. **Everyone does both** looks fair, and the phone always beats the project. **Rotating each quarter** shares the learning and costs a handover four times.

Tales takes the third to Raul and the team, and hears an objection he had not foreseen: the person who best knows month-end closing does **not** want to join the project. They like what they do and are four years from retirement. The rotation becomes an invitation, with a condition that applies to all: whoever chooses to stay with the old system will have the same access to courses, and their name in the same presentation. And the directors write down, before anything begins, what will happen to those posts in the week after the switch-off. If the answer is bad, it is better that it comes from the company than from the corridor.

## The error nobody wrote down and the change nobody had asked for
The scene is composite and fictional. In March, the Três Ribeiras plan gained a new line: **"prerequisite: upgrade the milk collection database before July"**. The collection system is a different one. It runs in the lorries, talks to the ERP and belongs to Osmar, who answers the drivers in the small hours.

Osmar found out from the minutes and wrote to Tales.

**From Osmar to Tales:** "Good morning. I read that I'm going to replace the collection database in June. June is peak season: 140 lorries. Who decided, and why?"

The message is curt and has two legitimate questions. Tales went looking for the answer before he wrote. February's rehearsal had failed when the two systems were connected. The consultancy concluded that the collection database was too old. The error was not copied anywhere. The connector's documentation, opened that day, **did not require** a minimum version.

Tales had three possible replies. Defend the plan, which had been approved, and win the argument by rank. Withdraw the line quietly, which would leave the project not knowing why it had failed. Or admit that the reason did not exist in writing, and propose a proof.

**From Tales to Osmar:** "Osmar, you are right to ask. The request came from a rehearsal that failed, and nobody kept the error message. The manual doesn't ask for a new database. I won't ask you to touch anything on that basis. I propose repeating the rehearsal on a copy, with you watching, in whichever week suits you best. If it passes, the line leaves the plan. If it fails, I'll bring you the message, the smallest path there is and a date that fits the season. And if one day the database does have to be replaced, I'll be awake that night too."

Osmar offered a copy and set a condition: route data without the drivers' phone numbers. The rehearsal failed again, in three minutes, and this time someone copied the message. It was an expired certificate **on the project's side**. Once that was dealt with, the connection worked with the old database.

| | replace the database in June | repeat the proof |
|---|---|---|
| who gains if it works | the project | both |
| who answers if it goes wrong | Osmar, with 140 lorries | nobody: it is a copy |
| certain cost | 25 days of the team | 4 days |
| what is learned | nothing, if it works by chance | the cause |

**The price of the choice.** It took four days, and the consultancy was exposed. Tales dealt with that in private and asked for a rule, not an apology: a failed rehearsal produces a copied message, the time and the version, on the same day. The next minutes record "cause: project certificate; the collection database stays". Writing down the right cause, even when it is yours, is what makes the next "I need you to change" worth hearing.

This is the author's practice: before asking another team to take a risk, show that there is no path without it. The five lines of such a request are in [aula:partesplano]. Here there was an aggravating factor peculiar to version changes. **The supplier's date lends authority to any request.** "It's because support is ending" closes discussions that ought to begin.

::: exercicio Answer the request that came through the minutes
You look after the payroll system. The minutes of an ERP replacement project say: "payroll moves to the new version in November (prerequisite)". Nobody has spoken to you. Write the reply, in at most six sentences.
:::
::: solucao
One version: "I saw in the minutes that payroll goes in as a prerequisite in November. I want to help you meet your date, and I need to understand the reason: which test failed, with what message, and what does the manual require? November has the first instalment of the year-end salary, and a mistake there hits everyone at once. I can offer a copy of the environment to repeat the test next week. If the change really is necessary, I propose February. Until then, please have the minutes say 'under assessment with payroll'."

**Marking, from 0 to 5.** Recognises the other side's goal (1). Asks for evidence, not justification (1). Explains the risk with a fact from the calendar (1). Offers a concrete path (1). Corrects the record (1). Lose one mark if the reply only says "I was not consulted": it is true, and it moves nothing.
:::

**One step up.** A principal looks through the plan for every task whose owner was not in the room. A director notices that the project has a budget, and milk collection has none. As long as that is so, every prerequisite will be a cost pushed onto someone who was not heard, and the answer will be "no" until it becomes a fight. Project money for the neighbouring teams buys more cooperation than an order does.

## When the date becomes a sales argument
Those who sell the replacement have a motive to show the date large and the rest small. The UN inspectors had already noticed that suppliers release versions every four or five years and stop serving the old ones shortly afterwards [@jiu2012, p. 6]. You will hear it from the salesperson, from the consultancy and, sometimes, from your own technology team, who also want to learn the new system.

That makes nobody dishonest. It makes each of them a source with an interest, including those who sell third-party support and those who would rather have no project at all. Four questions take the hurry out of the sentence:

1. **Which promise ends, and where is it written?** Ask for the address of the page, not the slide.
2. **Does the date apply to my version?** In SAP's case, the page speaks of the three latest enhancement packages [@sapmanut]. Anyone on an earlier one needs to ask.
3. **What changes if we decide in six months?** If there is an answer, it is a deadline. If there is none, it is an end-of-quarter discount.
4. **What condition comes with it?** HMRC's document says that extended maintenance exists for customers who commit to migrating [@hmrc2026, section 1.1]. SAP's public page describes the customer who needs longer to convert and does not state that condition [@sapmanut]. The two sentences do not say the same thing. It is your contract that decides.

## "It's an attic": ten years of someone's work
At the Três Ribeiras meeting, it was Raul himself who called the 900 programs an attic. Few noticed. Two weeks later, in a presentation to the directors, a consultant repeated the word, with a photograph of a room full of boxes. Raul was in the second row.

It is the same word, and it is not the same sentence. Said by him, it was tiredness with a dose of humour. Said by someone who arrived a month ago, it is a verdict on ten years of month-end nights.

Mohammad Mehrizi, Joan Rodon Modol and Milad Zafar Nezhad followed four software companies that abandoned an old technology. In two of them, young or newly hired developers were in a hurry to discredit **everything** that was old. Managers had to spend time separating what was obsolete from what was still useful [@mehrizi2019, p. 148 and 149]. And, to move the data to the new system, it was necessary to learn **more** about the old one, not less [@mehrizi2019, p. 161]. The switch-off side is in [aula:dualrun]. What matters here is who holds that learning: the person who has seen their work in a photograph of a storeroom.

Tales notices that Raul has stopped answering questions. Nothing hostile: right answers, short ones, at the end of the day. He considers asking Raul's manager to press him. He considers public praise, which would sound like a patch. He chooses something else. He sits down with Raul and asks: "of these 360 that stay, which would you build again in the same way?". There are 41. Raul explains why one of them exists: in 2019, the standard rounded the milk by tank, and the producers' cooperative lost money until he corrected it.

The list of 41 goes into the plan with Raul's name and the reason for each. The other 319 become ordinary work. And the presentation gains a correction from Tales, spoken in the same room where the photograph appeared: "that room paid the producers the right amount for seven years. Let's take what it knows and leave the boxes".

**What it cost.** A week of Tales's time and some irritation from the consultant. And it did not settle the question Raul did not ask aloud: **what will I do afterwards?** If the company does not know yet, the honest answer is "I don't know, and by March I will". Asking someone to help close down their own work, without speaking of the day after, is asking too much.

::: exercicio Correct it in the same room
In a presentation, someone on your team called a "bodge" a solution maintained for years by a person who is present. You are chairing. Write what you say in that minute, in at most three sentences, and what you do the next day.
:::
::: solucao
At the time: "One correction: that solution held month end together for six years, with what there was. It has limits, and we are going to talk about them. Bete, what must not be lost when we replace it?" The next day: a conversation with the person who spoke, without an audience, about the effect of the word; and one with Bete, about what she wants to do in the new system.

**Marking, from 0 to 5.** Corrects it in the place where it happened (2). Does not deny the solution's limits (1). Gives the person a role of knowledge, not of tribute (1). Talks about the future with her, without promising what cannot be promised (1).
:::

**One step up.** A principal includes a "who knows" column in the plan and treats that person's departure as a project risk. A director asks why the knowledge of 900 programs sat with one person for ten years. Someone saved on a second hire every year. The bill has arrived now, and it is not Raul's.

# agora
## The date sheet, filled in
One page, updated once every six months, with an owner. This is the one for Três Ribeiras; whatever is not SAP's is invented.

| Question | Answer |
|---|---|
| Which promise ends, and when? | standard maintenance, at the end of 2027; extended, at the end of 2030 |
| Where is it written, and when was it read? | SAP's maintenance page, on 30 December 2026; confirmation requested by letter |
| Which part ends earlier, among those that hold up the system? | to be confirmed: maker and version of the database |
| Which path ceases to exist, and on what date? | conversion, at the end of 2030, if the database is third-party |
| How long can operations stand still? | 36 hours; 32 in the plan |
| What is used? | 360 programs; 540 under observation, with a bell |
| Last safe date to start | January 2029 minus the delay we do not want to risk |
| What would make us change path? | sale of the factory; a conversion rehearsal within 32 hours |
| Who knows, and what will they do afterwards? | Raul; conversation booked for March |

The seventh line uses the theorem in part 4. Eighteen months before the end of 2030 is July 2029. With a possible delay of six months, the chance is 85% starting in January 2029. For 95%, July 2028. The directors choose the chance; the date follows from it.

## The first thirty days
1. **Week 1. Read.** The contract, its amendments and the supplier's page. Note the seven promises and the period of technical validity.
2. **Week 1. Switch on the counter.** The usage log needs time, and a month lost does not come back.
3. **Week 2. Draw up the table of parts**: database, operating system, Java, certificates, connectors, with owner and date.
4. **Week 2. Ask operations** how many hours they can manage, and in which weeks of the year the answer is zero.
5. **Week 3. Measure a stoppage**, even with an old copy. A poor number is better than an adjective.
6. **Week 4. Write the paths on one sheet**, with the "stay" line filled in, and take the directors three questions, not a proposal.

None of this commits the company to a path, and almost none of it needs a supplier. A commercial proposal received after those thirty days is read in a different way.

## When paying to stay is the right answer
- **The company or the factory will be sold, merged or closed**, and that has a date.
- **Another large change is in the middle.** In Brazil, the two systems of consumption tax live side by side for years; a tax change and a version change in the same half-year compete for the same people. See [aula:ibscbs].
- **People are short now, and there is a hire with a name and a month.**
- **The system is small, isolated and has no changing rule**, and a copy for consultation would do if it stopped.

In every case, the decision to stay carries three things in writing: the reason, the date on which it will be reviewed and the fact that would overturn it sooner. Without all three, it is postponement with a pretty name.

## A conversation with the person who pays
Ivone opens: "Convince me this isn't fear of the supplier".

One possible answer, in a minute: "The system doesn't stop in January 2028. What stops is having changes in the law included in the normal price, and that costs 200 thousand a year until 2030. What worries me is another date: at the end of 2030, depending on our database, one of the paths disappears, and the one that is left costs 11 million. To get there with slack, we need to start by the middle of 2028. I'm not asking for the 8 million today. I'm asking for 90 thousand and thirty days to measure four numbers. If they say we can wait, I'll defend the wait myself."

Notice what it does. It gives the cost of staying before being asked. It replaces the supplier's date with the date that matters. It asks for little. And it says what would make the speaker agree with Ivone. The next question is usually "and if we're sold?", which is the one Tales wanted to hear.

## If you are the whole team
In a small company, the ERP is usually rented or maintained by a partner, and the date arrives by e-mail. Three things settle almost everything. Ask the partner, in writing, **until when legal changes will be delivered** for your version. Once a year, export your master data, balances and invoices in a format someone else can open, and open it. And mark in the diary the worst week of the year for a change, so that you can say no to it in January.

## Exercises
::: exercicio 1. Which promise ended?
Say which of the seven promises failed in each case and who should be called: (a) the tax invoice started being rejected after a rule changed; (b) the new server will not accept the system's installation; (c) a researcher published a flaw, and there is no correction; (d) the help desk answers "that was solved in the next version".
:::
::: solucao
(a) Change required by law: tax team and supplier, with a deadline in hours. (b) Compatibility: infrastructure; perhaps an old virtual machine will gain months. (c) Security correction: information security decides what to isolate now. (d) Correction of defects: someone answers, and the promise to repair has ended. Many people confuse (d) with "we still have support".

**Marking:** one mark per item, and one for saying that (a) is the only one that can stop invoicing on the same day.
:::

::: exercicio 2. How many years fit?
With 10 years of data, a rehearsal stopped for 44 hours. With 4 years, 26 hours. The limit is 30, and the plan wants 3 hours in reserve. How many years should be carried? What should a third rehearsal test?
:::
::: solucao
Each year weighs $(44-26)/(10-4) = 3$ hours; the fixed part is $26 - 12 = 14$. In the plan, $14 + 3n \le 27$, so $n \le 4.33$: four years, at 26 hours, which have already been measured. The third rehearsal tests whether the relation is a straight line: with seven years, the prediction is 35 hours. **Marking:** slope (1), fixed part (1), reserve used (1), choice of four (1), third point away from the first two (1).
:::

::: exercicio 3. The program that did not appear
A program is used on average once every three years, with no calendar. What is the chance that it does not appear in 18 months of logs? How many years of logs would it take for that chance to fall to 5%? What would you do instead of waiting?
:::
::: solucao
The chance is $e^{-1.5/3} = e^{-0.5} \approx 61\%$. For 5%, $e^{-t/3} = 0.05$ gives $t = 3\ln 20 \approx 9$ years. Nobody will wait nine years. You ask those who look after emergencies, tax and legal matters, and you use the bell: block with a message, while turning it back on is cheap. **Marking:** both sums (2), saying that the log does not settle the rare case (1), naming the right people (1) and a reversible mechanism (1).
:::

::: exercicio 4. Prove when waiting is not worth it
A path costs $C$ today and will still cost $C$ next year, with probability $1-q$. With probability $q$, it ceases to exist, and the substitute costs $C + X$. Staying for a year costs $m$. Waiting brings information that, on average, saves $I$. Show when waiting pays. Apply it to $q = 0$ and $q = 1$.
:::
::: solucao
Starting today costs $C$. Waiting costs, on average, $m + (1-q)C + q(C+X) - I = C + m + qX - I$. Waiting pays exactly when $I > m + qX$.

With $q = 0$, the condition is $I > m$: waiting is worth it if the information pays for the cover. With $q = 1$, it is $I > m + X$, and $X$ is usually large. At Três Ribeiras, $m = 0.2$ and $X = 11 - 6 = 5$ million. In the last year before the tool ends, only information worth more than 5.2 million justifies waiting. **Limit:** the model has a single decision and ignores discounting over time and the chance of delay.
:::

::: exercicio 5. The benefit that is not a benefit
A proposal says: "the 5 million project protects revenue of 600 million a year". Rewrite the sentence with expected loss. Use: a serious stoppage costs 4 million; without the project, a chance of 12% a year; with it, 3%.
:::
::: solucao
"The project costs 5 million and reduces the expected loss from serious stoppages by 360 thousand a year: 9 points of chance times 4 million. On its own, that does not pay for it in ten years. It is justified if we add..." and here come the other benefits, with figures. **Marking:** the sum (2), admitting that on its own it does not pay for the project (2), saying where the probabilities came from (1). If nobody knows, present a range and say at what chance the decision flips.
:::

## A case with more than one defensible answer
::: exercicio 6. The network of blood centres
The Ipê Network, which is fictional, has 11 public blood centres and a management system whose version loses support in 14 months. The facts of the case disagree, on purpose.

- The supplier says the new version "is the same, with a different face". The list of changes has 212 pages.
- Technology asks for 9 months. At the last upgrade, it promised 6 and took 11.
- The medical director says she will not accept a stoppage of more than 4 hours. The records show two stoppages of 7 hours last year, with work done on paper.
- An outside provider offers to maintain the old version for 40% of the price. Its contract does not mention changes required by the health regulator.
- Nilza, who maintains the links with the laboratories, retires in 10 months. Nobody else knows the code.
- The usage log shows 70% of reports idle. Among them is the one that traces blood bags in case of contamination.
- This year's money has to be used within 5 months. Next year's is not guaranteed.
- A nurse warned, by e-mail, that the screen for releasing bags has a different order in the new version. The e-mail was answered with "this will be covered in training".

What do you recommend? Write one page: the path, the first two actions and what would make you change your mind.
:::
::: solucao
**What has to appear in any answer.** Tracing the bags is the rare use that cannot fail: idle in the log, and compulsory. The order of the release screen is a risk to patients, and the reply given to the nurse will not do; she needs to test with real cases, and someone with clinical authority needs to approve the screen. Nilza is the shortest deadline: 10 months, before the 14.

**Path A: upgrade, starting now.** It uses the money, benefits from Nilza and finishes at the limit: 9 months promised and 11 by the record leave three of slack. It calls for agreement on the stoppage, and the honest number may lie between the 4 hours requested and the 7 lived through on paper, with a rehearsed paper plan.

**Path B: stay with the provider for a year, with a project.** Defensible if the contract comes to include the health regulator's changes and if Nilza starts passing on her knowledge now. It loses this year's money, and the second year's may not come.

**A weak answer:** choosing B on price, without noticing the regulatory gap; or A on time, without noticing the screen.

**Two possible first actions:** sit the nurse in front of the new version this week, and agree with Nilza on someone to work beside her two days a week, with her consent and without asking her to postpone her retirement.

**Marking, from 0 to 10.** Protects the tracing (2). Takes the nurse's warning seriously (2). Uses the record, not the promise (1). Notices Nilza's deadline and treats the person with respect (2). Sees the gap in the provider's contract (1). Says what would change the recommendation (2). In a real case, the clinical decision belongs to those who answer for it.
:::

## A research project that fits in one term
**Question.** How long before the end of support do companies begin to change version, and what sets apart those who begin early?

**Method.** Short interviews with 20 Brazilian companies of similar size, reconstructing dates from documents: first mention in minutes, approved budget, contract, go-live.

**Data.** The four dates, the version, the number of custom programs and who took the subject to the directors.

**Analysis.** Distribution of lead times and a qualitative comparison between the five earliest and the five latest.

**Threats.** Those who ran very late are less likely to accept the invitation. Memory tidies up dates; that is why the document is worth more than the recollection. Twenty companies serve to raise hypotheses, not to estimate the country.

# lembrar
## What is firm and what is a bet
**Proved.** The last safe date to start is the deadline minus the length minus the delay you accept. Two rehearsals let you estimate the fixed and variable parts of the stoppage, and only a third tests the line. Waiting pays when the information is worth more than the cover plus the risk of losing the path.

**Read at the source, on 30 December 2026.** The dates and conditions of SAP, Oracle, Microsoft and TOTVS. They change. Read them again before you decide.

**Observed, with limits.** Suppliers influence the decision by withdrawing support, in 23 organisations [@feldman2016]. The deadline did not appear as a significant factor in 84 answers in South Africa [@mushayi2021]. Having a correction available does not guarantee that it is applied [@murciano2024].

**This lesson's bet.** Measuring use, stoppage and parts before asking for a proposal improves the decision. It seems sensible, and in this search we did not find a study comparing companies that did so with companies that did not.

**How far we read.** Of the 32 works in this lesson, 12 were read only in abstract. Of those we said only what the abstract says. The suppliers' pages were read in full or in the parts cited.

## What is still debated
::: debate Is the decision technical, or does it belong to the business?
**It belongs to the business.** In two cases at a large company, business need was one of the main internal motives, beside the policy on risk, and scarce resources postponed what could be postponed [@khoo2007].

**It is imposed from outside.** The same study shows that depending on the package gives the supplier influence over the decision [@khoo2007].

**How to join them.** The supplier sets the **when no longer**. The business decides the **what for**. Projects in which only the first half was answered deliver a new system that does the same as the old one.
:::

::: debate Are many small changes better than one large one?
**Yes.** Those who update constantly never face the 18-month building works, and the team does not lose the habit.

**It depends on who absorbs them.** The Norwegian accountants preferred the cloud and lost evenings near the tax deadline [@bjelland2018].

**What decides.** If the company has tests that run by themselves and someone with that task in their job, small ones. If not, the first building works are to create that.
:::

## Open problems
::: aberto What does it really cost to run an ERP without support?
There are opinions from those who sell, and little independent measurement. **How to investigate:** with insurers or auditors, compare incidents and fines in companies of the same sector, with and without cover, controlling for size and age of the system. **Threat:** those who go without support tend to differ in many other things.
:::

::: aberto What does the company lose when it discards the 540?
Projects count the programs eliminated and seldom come back to see what was missed. **How to investigate:** record for two years every ticket caused by something discarded. **Threat:** the person who misses it may rebuild it in a spreadsheet and not say so.
:::

## What would make this lesson change its advice
Suppliers who made conversion reversible, or contracts that guaranteed the tool with no end date: waiting would be cheap again. An independent study showing that companies with third-party support do as well as the others, including on changes in the law. Or tools that rewrote and tested custom programs with so little human checking that the attic no longer weighed anything.

## If you keep four sentences
1. Ask which promise ends. "Support" is seven of them.
2. The date that matters is that of the path that disappears, not the one on the poster.
3. What did not run for a year may be what you cannot afford to lose; fit a bell before you delete.
4. Stay only if you can say what you will know later that you do not know today.
