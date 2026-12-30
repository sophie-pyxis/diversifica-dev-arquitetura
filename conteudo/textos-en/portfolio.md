# ideia
## What changes when you swap the list for the whole
A priority list answers "which of these is worth more?". A portfolio answers "which combination, in this order, with these people, is worth more?". The two questions give the same answer in one case only: when the items do not touch each other.

Put it in letters. Let $v(S)$ be the value of carrying out a set $S$ of initiatives. If the items are independent, the value of the set is the sum of the values:

$$ v(S) = \sum_{i \in S} v(\{i\}) $$

Every individual score, however carefully made, assumes that equality. At Root it fails on the very first pair. Digital prescriptions do not work alone, and so $v(\{\text{prescriptions}\}) = 0$. With the record, they are worth 45 a week. The gap between the two sides of the equality has a name, **interaction**, and no adjustment to the scores recovers it.

::: definicao Portfolio, in this lesson
The set of everything that competes for the same capacity: new initiatives, work that maintains what already exists and small requests. With it come three pieces of information that do not live in any single item: **who depends on whom**, **how much of the capacity is already taken** and **what the items have in common when they go wrong**.
:::

The definition is wider than that of some manuals, on purpose. The Brazilian method for federal government technology, published in 2013 and based on the PMI standard, already speaks of projects, programmes and other work, under way or planned, related to one another or not [@sisp2013, p. 12]. The "other work" is the part that tends to vanish when the spreadsheet is drawn up, and it is half of this lesson.

## Portfolio, programme and queue are not the same thing
Three neighbouring words get mixed up in the same meeting, and the confusion has a price.

| Word | What it brings together | When it ends | Who decides |
|---|---|---|---|
| Project | One piece of work with a start, an end and a result | On delivery | Whoever answers for the result |
| Programme | Projects that give the benefit only together | When the benefit appears | Whoever answers for the shared benefit |
| Portfolio | Everything that competes for the same capacity | It does not | Whoever answers for the capacity |
| Queue | Requests waiting, in the agreed order | When it empties, if it ever does | Whoever serves it, with a rule |

The Aarhus review points out that much of the literature separates the two in the middle like this: in a portfolio, the projects would be independent; in a programme, they would share the same objective. It also records that some disagree, because the levels overlap [@hansen2018, p. 4-5]. Root shows the overlap. Record and prescriptions form a small programme, with a benefit that exists only with both. The shop is outside it. All three share a team, and so they are in the same portfolio.

The price of the confusion shows up in the budget. Treated as a portfolio, the pair is judged item by item, and the record loses. Treated as a programme, the shop goes into a package it has no technical relation with, and nobody can cancel it on its own. **Give the tie its right name before choosing who sits at the table.**

## The word came from finance and lost parts on the way
The idea of choosing the combination, and not the best item, became famous with Harry Markowitz in 1952. The risk of a portfolio depends on how the assets move **together**: two risky shares that fall on different days make a calmer portfolio than either alone. The review by Lars Kristian Hansen and Per Svejvig, of Aarhus University, records that the literature on project portfolios declares itself heir to that theory [@hansen2018, p. 4].

Hélio Rodrigues Costa took the inheritance seriously. In the doctoral thesis he defended at COPPE, in the Federal University of Rio de Janeiro, he adapted the model to software projects and listed what does not carry over [@costa2011, p. 54]. The table joins the differences he points out to two more, which are this lesson's own.

| In a share portfolio | In a project portfolio | Whose observation |
|---|---|---|
| There is a history of returns for estimating risk and correlation | Each project is unique, with no historical series | Costa |
| The investor does not change the price of the asset | The team acts on the risk and changes the result | Costa |
| You can buy 3% of a share issue | Three per cent of a single customer record is good for nothing | lesson |
| Buying one share does not stop another from existing | One project may be the condition for another | lesson |

The last row turns the advice around. In finance, the trouble with dependency is shared risk, and the way out is to spread. In projects, dependency is also **order**, and the way out is sequence.

## Five relations that hide behind the word "depends"
When somebody says "this depends on that", ask which of the five. Each calls for a different action.

| Relation | Test sentence | At Root | What to do |
|---|---|---|---|
| Precedes | "Without A ready, B does not start or does not work" | Record and prescriptions | Put in order; look for the smallest part of A that will do |
| Shares people | "A and B need the same person" | All three initiatives | Count hours; one at a time for the scarce person |
| Worth more together | "With A done, B yields more" | Prescriptions and shop, if the shop sells on prescription | Assess the pair, and not each one |
| Worth less together | "With A done, B yields less" | Two notices to the customer that say the same | Choose one |
| Fails together | "What brings A down brings B down" | Everything that uses the same supplier | Limit the exposure |

The list is this lesson's synthesis. Research has no single classification. Isabel del Águila, José del Sagrado and Alfonso Bosch, of the University of Almería, reviewed the similar problem of choosing requirements for the next version of a piece of software. They say that there is no unified set of types, that some are hard to understand and that for others no project can be found where they were used [@aguila2025, p. 3]. Prefer five sentences the team can test to twenty categories nobody can tell apart.

```svg alt="Five rows, one for each relation between A and B: an arrow; a person between the two; boxes side by side with a plus sign; overlapping boxes; a bolt that hits both" legenda="Each row is one meaning of the word depends. Before solving a dependency, say which of the five rows it is in: the action changes."
<svg viewBox="0 0 400 370" font-family="system-ui"><rect width="400" height="370" fill="#0f1419"/><text x="178" y="38" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">precedes</text><text x="178" y="60" font-size="15" fill="#a9b7c6" text-anchor="start">B waits for A</text><rect x="16" y="24" width="40" height="40" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="112" y="24" width="40" height="40" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="36" y="50" font-size="15" fill="#e6edf3" text-anchor="middle">A</text><text x="132" y="50" font-size="15" fill="#e6edf3" text-anchor="middle">B</text><path d="M58 44H102" stroke="#6aaeff" stroke-width="2.5"/><path d="M111 44l-10 -6v12z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M58 44H102"/></circle><path d="M16 78H384" stroke="#2b3644" stroke-width="1.5"/><text x="178" y="108" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">shares people</text><text x="178" y="130" font-size="15" fill="#a9b7c6" text-anchor="start">one person, two sides</text><rect x="16" y="94" width="40" height="40" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><rect x="112" y="94" width="40" height="40" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="36" y="120" font-size="15" fill="#e6edf3" text-anchor="middle">A</text><text x="132" y="120" font-size="15" fill="#e6edf3" text-anchor="middle">B</text><circle cx="84" cy="102" r="7" fill="#facc15"/><path d="M72 130q0 -18 12 -18t12 18z" fill="#facc15"/><path d="M16 148H384" stroke="#2b3644" stroke-width="1.5"/><text x="178" y="178" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">worth more together</text><text x="178" y="200" font-size="15" fill="#a9b7c6" text-anchor="start">1 + 1 makes 3</text><rect x="24" y="164" width="40" height="40" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><rect x="104" y="164" width="40" height="40" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="44" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">A</text><text x="124" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">B</text><text x="84" y="192" font-size="24" fill="#34d399" text-anchor="middle" font-weight="700">+</text><path d="M16 218H384" stroke="#2b3644" stroke-width="1.5"/><text x="178" y="248" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">worth less together</text><text x="178" y="270" font-size="15" fill="#a9b7c6" text-anchor="start">1 + 1 makes 1</text><rect x="40" y="230" width="48" height="40" rx="7" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><rect x="72" y="238" width="48" height="40" rx="7" fill="#2a2140" stroke="#c084fc" stroke-width="2.5" fill-opacity=".6"/><text x="54" y="254" font-size="15" fill="#e6edf3" text-anchor="middle">A</text><text x="106" y="266" font-size="15" fill="#e6edf3" text-anchor="middle">B</text><path d="M16 288H384" stroke="#2b3644" stroke-width="1.5"/><text x="178" y="318" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">fails together</text><text x="178" y="340" font-size="15" fill="#a9b7c6" text-anchor="start">one cause brings both down</text><rect x="16" y="310" width="40" height="36" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><rect x="112" y="310" width="40" height="36" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="36" y="334" font-size="15" fill="#e6edf3" text-anchor="middle">A</text><text x="132" y="334" font-size="15" fill="#e6edf3" text-anchor="middle">B</text><path d="M84 298L58 316M84 298L110 316" stroke="#fb8b8b" stroke-width="3"/><circle cx="84" cy="300" r="6" fill="#facc15"/></svg>
```

How common is this? Pär Carlshamre and colleagues studied five sets of 20 high-priority requirements, from five products at five companies. Only a few requirements had no relation to another. And about 20% of them accounted for 75% of the interdependencies [@carlshamre2001]. These are requirements within a product, and not initiatives of a company, and only a hundred items in all. The concentration is the useful part: not everything has to be mapped with the same care. Find the few items that many depend on.

## Two schools, and Root's meeting has both
Hansen and Svejvig compared the ten most cited texts of all time with the ten most cited between 2013 and 2018. The first treat the portfolio as an instrument of control: criteria, phases, optimal selection. In the recent ones, the word that grows most is **uncertainty**, and negotiation, politics and people appear [@hansen2018, p. 27-31]. Twenty texts are few, and the authors say so. The tension they describe will be familiar to anyone who has sat on a committee.

- For the **selection school**, the portfolio is a decision problem. What is missing is information and method. If the sum is good, the decision will be.
- For the **practice school**, the portfolio is a place where departments negotiate. The sum comes in as an argument, and influential people protect pet projects.

Julian Kopmann, Alexander Kock and Catherine Killen propose a bridge. Strategy walks on two feet, they say, citing Mintzberg and Waters: one planned and one that emerges from what people do. The portfolio has to cascade the intention and also **notice** what has turned up without being asked for [@kopmann2017, p. 5-6]. The six small requests in the exercise are that. They may be noise. They may be four sales assistants saying, each in their own way, that the sales system no longer serves.

## What is left to the neighbours
Sorting spending into maintaining, evolving and innovating is the subject of [aula:investir]. The rule of the ratio between loss and length, with its limits, is in [aula:wsjf] and [aula:wsjfconta]. The effect of opening too many fronts belongs to [aula:wip] and [aula:multitarefa]. How to find the dependency nobody mentioned is in [aula:dependencia]. And the decision to stop has a lesson of its own, [aula:matar]. What stays here is what appears only when three things are on the same table: order, reserve and sum.

# imagine
## What the move teaches and what it does not show
**Where it is right.** Nobody gives the bookcase a score. It is not urgent, it is not pretty and it will not serve dinner. Even so, it leaves first. Its value, that morning, is the path it opens. The same happens with the single customer record.

**Where it misleads.** On moving day, everybody can see the sofa in front of the box. In a company, the dependency lives in two people's heads, and one of them is on holiday. The move also has an end: at six in the evening the flat is empty. A portfolio does not empty. New boxes arrive while you carry the others.

**What it hides.** Somebody has to go on cooking, minding the children and answering the phone on moving day. The story does not mention that person. In the portfolio, they are the support work. When the plan forgets them, whoever does that work carries boxes after hours.

# preveja
## With the dependency on the sheet, most people still get it wrong
The question on the first pass gives all the information in five lines. Many people answer "the shop". There is research on this kind of mistake, and it brings a surprise about the remedies.

Catherine Killen, of the University of Technology Sydney, gave postgraduate students a fictional portfolio of 26 linked projects and 15 minutes to cut the budget by 10%. One answer was better than all the others. The groups, assigned at random, received the same dependencies in three formats: a list in a table, a matrix and a network drawing, with nodes and arrows.

| Format | Correct in the 2013 study (104 people) | Correct in the 2017 study (480 people) |
|---|---|---|
| List in a table | 16.7% | 17% |
| Dependency matrix | 27.0% | 16% |
| Network drawing | 35.1% | 33% |

The numbers come from the two articles [@killen2013, p. 25; @killen2017, p. 27-28]. Read three things.

1. **Two thirds got it wrong with the best format.** The drawing helps and does not solve it.
2. **The network held up.** With a sample nearly five times larger, its advantage remained, with a statistically clear difference.
3. **The matrix did not hold up.** In the first study it looked better than the list. In the second, it tied. Anyone who bought the matrix in 2013 would have bought noise.

These are students, with invented projects, dependencies all alike and little time. The author says so clearly [@killen2017, p. 1]. The result supports a cheap habit, drawing the network before voting, and not a promise.

::: experimento Test it at the next meeting
Choose ten items from your plan and ask three people to write down, separately, the dependencies between them. Compare the lists. The number of arrows that only one person knew about is the best measure of the risk the plan does not show. Then draw the single network and redo the order. Note how many positions changed.
:::

## "It will fit" is the other prediction that fails
The slide with 100% use is not born of bad faith. Whoever plans can see the projects, which have names, and cannot see the routine, which has none. The data that corrects the intuition has existed for decades.

Magne Kristoffer Davidsen and John Krogstie, of the Norwegian University of Science and Technology, repeated in 2008 a survey carried out in the country in 1993, 1998 and 2003. Seventy-nine organisations answered, and 67 answers were usable. The time of the systems department was split like this: 34.9% on maintenance and 21.1% on development. The rest went on operations, user support and other tasks [@davidsen2010, p. 713-714]. And part of the "development" was replacing an old system with a new one: of the 94 systems being built, 60 took the place of an existing one [@davidsen2010, p. 712].

Across the long series the authors put together, maintenance is nearly always between half and two thirds of the combined work of maintaining and developing, from the American study of 1980 to the Norwegian one of 2008, with very different technologies [@davidsen2010, p. 712-713]. The response rate was 28%, in one country only. Even so, the message for the prediction is strong: **if your plan says that routine takes 5%, the question is not whether it is wrong, but where the routine is hidden.**

Two cautions. A good part of that maintenance is improvement asked for by users, and not repair. Treating the number as waste is a mistake the authors themselves argue against [@davidsen2010, p. 707-708]. And your team's share may be different. Root's 30% is invented, and Norway's is Norway's.

## Whoever comes first tends to be overestimated
One prediction fails even when nobody exaggerates. Suppose three initiatives that are truly worth 20 a week each. The estimates are off by 10, up or down, with equal chance and no bias at all. The portfolio picks the highest estimate.

The chance that at least one of the three came out at 30 is $1 - (1/2)^3 = 7/8$. So the winner's number is 30 seven times out of eight, and 10 the other time: on average, $30 \times 7/8 + 10 \times 1/8 = 27.5$. The true value is still 20. The choice has turned honest error into an inflated promise, because **picking the largest number also picks the largest upward error**.

The effect grows with the number of candidates and with the size of the uncertainty. Two defences cost little. A year later, compare what was promised with what was measured for the approved ones, and use the average gap as a discount the following year. And distrust a first place won on a rough estimate more than a second place with a measured figure behind it.

## Small looks free
The third intuition that fails is about size. A one-week request does not deserve a meeting. Neither do six one-week requests, because each is still one week long. The sum appears nowhere, since nobody owns it.

The economist Alfred Kahn named the phenomenon in 1966: the **tyranny of small decisions**. The ecologist William Odum tells his example. Most residents of Ithaca, in New York State, would have preferred to keep the train. Each of them, on each journey, chose a car, a plane or a bus. The train ended, and nobody was ever asked "do we want the train?" [@odum1982, p. 728]. Odum applies the idea to wetlands drained plot by plot: nobody decided to lose half of them.

In a portfolio, the question that was not asked is "do we want to spend a quarter on the sales system?". Perhaps the answer is yes. The trouble is that it was given without anyone hearing the question.

# rodar
## Vera's sum is a problem known for half a century
What Root settles in a meeting has a name in scheduling theory: a single machine, jobs with a weight and a length, and some that have to come before others. The weight $w_j$ is the loss per week, $p_j$ is the length, and $C_j$ is the week in which the job is finished. The aim is the order that minimises

$$ \sum_j w_j\, C_j $$

For the queue record, prescriptions and shop: $30 \times 10 + 45 \times 15 + 20 \times 20 = 1{,}375$, the number from the first pass.

Without dependencies, the best order is that of the ratio $w_j/p_j$, from highest to lowest, a rule known by the name of Smith [@correa2005, p. 1005].

::: demonstracao Why the ratio works without dependencies
Take two neighbouring jobs in the queue, $a$ before $b$, and swap them. The others do not change date. Job $a$ finishes $p_b$ weeks later and costs $w_a p_b$ more. Job $b$ finishes $p_a$ weeks sooner and costs $w_b p_a$ less. The swap pays when $w_b p_a > w_a p_b$, that is, when $w_b/p_b > w_a/p_a$. If the queue is not in ratio order, there is a pair of neighbours whose swap improves it. So the optimal queue is in ratio order.
:::

The proof shows where the dependency gets in the way. Swapping neighbours is no longer allowed when one needs the other. The prescriptions' ratio of 9 is still true and can no longer be used.

## What goes into the sum is the block, and not the item
Vera joined record and prescriptions and divided: $75/15 = 5$. It was no trick. In 1975, Jeffrey Sidney proved that this is the shape of the problem [@correa2005, p. 1007].

Call an **initial set** a group of jobs that already carries inside it everything it needs. {Record} is initial. {Record, prescriptions} is initial. {Prescriptions} is not. The ratio of a group is the sum of the losses divided by the sum of the lengths.

::: teorema Sidney's decomposition [@correa2005, p. 1007]
Among all initial sets, take one with the highest ratio. There is an optimal queue that does the whole of that set before the rest. Repeat with what is left.
:::

At Root, the initial sets have these ratios: {record}, 3; {shop}, 4; {record, prescriptions}, 5; {record, shop}, $50/15 \approx 3.3$; all three, $95/20 = 4.75$. The highest is 5. Record and prescriptions go first, together.

The intuition comes from the same swap of neighbours, made with blocks instead of items. A block with a higher ratio deserves to go ahead of another with a lower one, as long as it carries its prerequisites inside.

The theorem has a consequence for the conversation. **The enabler does not earn a score of its own. It changes group.** Debating whether the record "is worth 3 or worth 8" is a waste of time. The question is who it travels with.

## Six initiatives, 60 possible queues
With three items, you can test everything on the board. With more, intuition gets lost. The program adds three invented initiatives to Root: a partner health plan that needs the prescriptions, a home delivery service that needs the shop and a short notice that needs nothing. In the code, "scripts" stands for the prescriptions. It lists every queue that respects the dependencies and compares the best with the one produced by the item-by-item rule, which always picks, among the free items, the one with the highest ratio.

```python rodar
from itertools import permutations

items = {  # loss per week, weeks, depends on
    "record": (30, 10, []),
    "scripts": (45, 5, ["record"]),
    "partner": (50, 8, ["scripts"]),
    "shop": (20, 5, []),
    "delivery": (24, 4, ["shop"]),
    "notice": (6, 1, []),
}


def waiting(queue):
    time = total = 0
    for name in queue:
        loss, weeks, _ = items[name]
        time += weeks
        total += loss * time
    return total


def allowed(queue):
    return all(queue.index(d) < queue.index(n) for n in queue for d in items[n][2])


def item_by_item():
    queue = []
    while len(queue) < len(items):
        free = [n for n in items if n not in queue and all(d in queue for d in items[n][2])]
        queue.append(max(free, key=lambda n: items[n][0] / items[n][1]))
    return queue


def every():
    return [f for f in permutations(items) if allowed(f)]


queues = every()
print("allowed queues:", len(queues), "of 720")
for name, f in (
    ("best", min(queues, key=waiting)),
    ("worst", max(queues, key=waiting)),
    ("ratio, item by item", item_by_item()),
):
    print(f"{name}: {waiting(f)}")
    print("  ", " > ".join(f))
```

The item-by-item rule grabs the shop at the very start, because 4 is more than 3. It costs 3,741, against 3,628 for the best queue. The record appears only after ten weeks, and behind it 95 a week of prescriptions and partner plan are waiting.

Check it with Sidney. The blocks are {notice}, with ratio 6; {record, prescriptions, partner}, with $125/23 \approx 5.4$; and {shop, delivery}, with $44/9 \approx 4.9$. In that order, you get the queue the program found by testing all 60.

```svg alt="Two queues of 33 weeks. In the best one, the record, the prescriptions and the partner plan come before the shop and the delivery. In the other, shop and delivery come first, and the prescriptions finish in week 25" legenda="Each queue holds the same 33 weeks of work. The blue parts travel together because one piece needs the other. The flag shows when the prescriptions are ready."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The whole block goes first</text><text x="15" y="56" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">best queue: 3,628</text><rect x="15.0" y="94" width="11.2" height="38" fill="#5a5320" stroke="#facc15" stroke-width="2"/><rect x="26.2" y="94" width="112.0" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="82.2" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">record</text><rect x="138.2" y="94" width="56.0" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="166.2" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">scripts</text><path d="M194.2 94V68" stroke="#facc15" stroke-width="2"/><text x="188.2" y="82" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">scripts at 16</text><rect x="194.2" y="94" width="89.6" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="239" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">partner</text><rect x="283.8" y="94" width="56.0" height="38" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="311.8" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">shop</text><rect x="339.8" y="94" width="44.8" height="38" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M15 140H385"/></circle><path d="M15 140H385" stroke="#64748b" stroke-width="2"/><text x="15" y="158" font-size="15" fill="#a9b7c6" text-anchor="start">0</text><text x="384.6" y="158" font-size="15" fill="#a9b7c6" text-anchor="end">33 weeks</text><text x="15" y="180" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">item by item: 3,741</text><rect x="15.0" y="218" width="11.2" height="38" fill="#5a5320" stroke="#facc15" stroke-width="2"/><rect x="26.2" y="218" width="56.0" height="38" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="54.2" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">shop</text><rect x="82.2" y="218" width="44.8" height="38" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><rect x="127.0" y="218" width="112.0" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="183" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">record</text><rect x="239.0" y="218" width="56.0" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="267" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">scripts</text><path d="M295.0 218V192" stroke="#facc15" stroke-width="2"/><text x="289" y="206" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">scripts at 25</text><rect x="295.0" y="218" width="89.6" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="339.8" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">partner</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M15 264H385"/></circle><path d="M15 264H385" stroke="#64748b" stroke-width="2"/><text x="15" y="282" font-size="15" fill="#a9b7c6" text-anchor="start">0</text><text x="384.6" y="282" font-size="15" fill="#a9b7c6" text-anchor="end">33 weeks</text><text x="200" y="304" font-size="15" fill="#facc15" text-anchor="middle">yellow: notice; unnamed pink: delivery</text></svg>
```

The gap between the best and the worst queue is 9%. With these numbers, getting the order wrong costs little compared with getting the **list** wrong. It is a good reminder for anyone who spends weeks polishing priorities: first test whether the order changes anything worth the meeting.

## When what is missing is room, two tenths decide
The queue answers in what order. The earlier question is still missing, the one from the 100% slide: **what fits?** It is a close relative, the knapsack problem. You choose the set of greatest value whose size does not exceed the capacity, with one more rule: nobody goes in without their prerequisites.

$$ \max_{S} \; v(S) \quad \text{subject to} \quad \sum_{i \in S} t_i \le K \quad \text{and} \quad \text{every prerequisite of } i \in S \text{ is also in } S $$

At Root, the sizes are 12, 7 and 5 person-months, and the capacity after the routine is $K = 24 - 7.2 = 16.8$. Look at all the sets allowed.

| Set | Person-months | Does it fit in 16.8? | Solves per week |
|---|---|---|---|
| Shop | 5 | yes | 20 |
| Record | 12 | yes | 30 |
| Record and shop | 17 | no, by 0.2 | 50 |
| Record and prescriptions | 19 | no | 75 |
| All three | 24 | no | 95 |

The first pass chose the record alone. The table shows how fragile that answer is: by **two tenths** of a person-month, some four days of one person, the shop is left out. No estimate of routine is that precise.

Do not squeeze the number until it fits. Look for the decision that does not depend on it. One way out is to start the record, leave the shop next in line and agree the date on which the team looks at the real routine: "if by week 8 it has used less than 4, the shop goes in". It is a choice that waits for the information instead of pretending to have it, the reasoning of [aula:opcoes].

The knapsack also punishes whoever chooses by ratio. Sorting by value for size and filling until nothing more fits leaves gaps, and a set with a worse ratio may fill better. With few initiatives, write the whole table. It is three more rows and no surprises.

## How far the sum goes
José Correa, of Universidad Adolfo Ibáñez in Chile, and Andreas Schulz, of MIT, sum up the state of the question. With arbitrary dependencies, the problem is hard in the strong sense: no fast method is known that guarantees the best queue, and probably none exists. There is a guarantee of another kind. Algorithms consistent with Sidney's decomposition never exceed **twice** the optimum [@correa2005, p. 1005-1007].

Translate that for the meeting room. The decomposition reduces the puzzle to blocks. Inside a large, tangled block, the order can still be hard. With fewer than ten items per block, the computer tests everything. With more, the conversation about which dependencies are real is worth more than a better algorithm.

::: limite What this model assumes
A single team, with no parallel work. Known lengths. A constant loss per week, from the first day to the last, with no date on which everything ends. No learning along the way. When the loss has a date, such as a law coming into force, the ratio stops working: meet the date and order the rest. When the length is a guess, redo the sum with the range and see whether the order changes, as in [aula:wsjfconta].
:::

::: experimento Change one number at a time
In the program, raise the length of the record from 10 to 16 weeks. Its block falls to $125/29 \approx 4.3$, below the 4.9 of shop with delivery, and the best queue switches. Find the exact length at which the switch happens: it is the solution of $125/(13 + x) = 44/9$, which gives $x \approx 12.6$. If the record team says "between 10 and 14 weeks", the order is not settled yet, and the missing research is about that length.
:::

# linhas
## How much is an enabler worth? Three honest answers
Somebody will pay for the record, and somebody will ask how much it earns. Three sums are in circulation, and each serves one question.

**Alone.** The record is worth the 30 a week it solves on its own account. This is the right sum for the question "and if the prescriptions are cancelled?".

**With everything it unlocks.** It is worth $30 + 45 = 75$. This is the right sum for "what do we lose if it is not done?". The first pass says that the enabler inherits the value of what it unlocks. That holds for deciding the **order**, with the length of both under the division line.

**Shared out.** If the two departments present their gains, 75 for the record and 45 for the prescriptions, the total is 120, and the chain gains only 75. The 45 was counted twice. This is where benefit presentations swell without anyone lying.

To share out without double counting, there is a method from the 1950s, the **Shapley value** [@shapley1953]. The idea: imagine that the initiatives come in one by one, in every possible order, and that each receives the gain it adds on entering. Then take the average.

| Order of entry | Record adds | Prescriptions add |
|---|---|---|
| Record, then prescriptions | 30 | 45 |
| Prescriptions, then record | 75 | 0 |
| Average | 52.5 | 22.5 |

The total is 75, with nothing left over. Each keeps half of what exists only because both exist.

::: demonstracao Why the surplus splits in half in this case
Let $a$ be the value of the enabler alone and $b$ the value the other initiative produces only with it. Then $v(H) = a$, $v(O) = 0$ and $v(H,O) = a + b$. In the order H, O: H receives $a$, and O receives $b$. In the order O, H: O receives 0, and H receives $a + b$. The averages are $a + b/2$ for H and $b/2$ for O. The total is $a + b$.
:::

```svg alt="Two columns. In the first, 75 for the record and 45 for the prescriptions add up to 120 and pass the line of what exists, 75. In the second, 52.5 and 22.5 add up to 75" legenda="In thousands of pounds a week. The yellow line is the gain the chain really has. The dashed red outline is what was counted twice."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The same 45 appear twice</text><rect x="60" y="127" width="100" height="109" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><rect x="60" y="62" width="100" height="65" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 4"/><text x="110" y="180.9" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">75</text><text x="110" y="207" font-size="15" fill="#6aaeff" text-anchor="middle">record</text><text x="110" y="91" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">45</text><text x="110" y="114.2" font-size="15" fill="#fb8b8b" text-anchor="middle">scripts</text><rect x="240" y="160" width="100" height="76" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><rect x="240" y="127" width="100" height="33" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="290" y="192.5" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">52.5</text><text x="290" y="215.7" font-size="15" fill="#6aaeff" text-anchor="middle">record</text><text x="290" y="149" font-size="15" fill="#34d399" text-anchor="middle">scripts 22.5</text><path d="M30 236H372" stroke="#94a3b8" stroke-width="2"/><path d="M164 127H236" stroke="#facc15" stroke-width="3"/><text x="200" y="118.25" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">real: 75</text><text x="110" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">counted by each area</text><text x="290" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">shared out</text><text x="110" y="280" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">total: 120</text><text x="290" y="280" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">total: 75</text></svg>
```

**With more dependants, the enabler grows.** If ten initiatives, independent of one another, work only with it, each worth $b$, it keeps $a + 10b/2$. That is a quantitative argument in favour of platforms, and it demands that the ten initiatives be real. A platform justified by ten ideas nobody asked for has $b = 0$ in all of them.

Use Shapley to **count benefit** and to split cost between departments. Do not use it to put things in order: 52.5 divided by 10 weeks gives 5.25, and that ratio predicts nothing, because it separates what the theorem told you to join.

## Why nobody defends the record
In Root's meeting, Mirela defends the prescriptions and Otto the shop. Paulo reminds them that the record exists. The silence around the enabler is not absent-mindedness. It is the predictable result of who pays and who receives.

Suppose three departments would use the same enabler, which costs 12. Each would gain 7 once it is ready. Together they gain 21, and building it is a good deal. Now look from inside one department. Paying alone costs 12 and yields 7: not worth it. Waiting for another to pay costs nothing and yields 7. All three think alike, and all three wait. Economics calls this the **free-rider problem**, and it appears whenever the benefit spreads and the bill arrives at one address.

Amal Sakr and colleagues, from engineering schools in France, describe the same impasse in telecommunications networks. Whoever installs the infrastructure is reluctant to pay for all of it, because the revenue goes to those who offer services on top. The way out they study is joint investment, with costs and revenues shared among all [@sakr2025, p. 2-3]. It is a mathematical model, and not an observation of companies. The shape of the problem is ours.

| Way out | How it looks at Root | Where it fails |
|---|---|---|
| Common budget | The record is paid for by whoever answers for the portfolio | If that person only passes on the departments' money |
| Sharing by benefit | Shapley, or a simpler rule agreed beforehand | If each department can swear it will not use it |
| One owner with a target for the whole | Vera answers for 75, and not for 30 | If she cannot say no to anyone |
| Built into the first user | The prescriptions carry the whole record | The second to arrive does not pay, and learns to wait |

The fourth row is the most common, and the most unfair to whoever arrives first. The project that needs the platform before the others looks expensive, runs late and is sometimes cancelled. The ones that follow look cheap. If you see an initiative that costs far more than similar ones, ask what it is building for the others.

## The smallest piece that unlocks
In the situation you judged, Paulo proposed building in 4 weeks the part of the record that the prescriptions use. The gain was 70 thousand. The general form shows when that idea is a good one.

Call the length of the whole enabler $c$, that of the slice $s$, that of the unlocked item $r$, and the extra weeks of rework $\delta$. The weights are $w_H$ for the enabler, $w_O$ for the unlocked item and $w_L$ for everything that comes after. Comparing the two queues:

$$ \text{gain} = \underbrace{w_O\,(c - s)}_{\text{the other arrives sooner}} - \underbrace{w_H\,(r + \delta)}_{\text{the enabler is delayed}} - \underbrace{w_L\,\delta}_{\text{the rest waits for the rework}} $$

With Root's numbers: $45 \times 6 - 30 \times 6 - 20 \times 1 = 270 - 180 - 20 = 70$. It matches.

The formula tells you where to look. The slice pays when the unlocked item loses a lot per week, when the slice is much smaller than the whole and when what comes behind is small. It stops paying when the rework grows: with $\delta = 2$, the gain falls to 20; with $\delta = 3$, it becomes a loss of 30. **The estimate that deserves suspicion is the one for rework**, and it is the only one that people tend not to write down.

There is a term the formula does not have, and which the reading in the lesson warned about: the "rest" that never comes back. If the enabler stays half-built for ever, the team inherits two records. Treat the rest as an initiative, with an owner and a date, or say out loud that it has been cancelled.

## A contract moves the dependency somewhere else
The slice cuts the dependency in time. The other way out cuts it in space: agree early how the two parts will talk to each other and let them move in parallel. The prescriptions do not need the record. They need an answer to the question "whose identity number is this?". If the format of the question and of the answer is agreed, the prescriptions team works with a pretend answer until the real one arrives.

The gain exists only if there are **people** for the parallel work. Root has one team, and the contract does not create a second. That is the difference between the first two rows of the table of relations: the precedence goes, and the competition for people stays.

The cost exists too. Whoever agrees early agrees with less information. If the contract changes halfway, both sides redo work. And somebody has to be responsible for joining the parts. The British case in the next part shows the price of not naming that person.

## How much to reserve for the routine
The first pass sets aside 30% and asks you to measure your own team. Suppose they did. Over the last twelve quarters, the routine took these amounts of person-months, out of a total of 24 (invented numbers): 5.1; 6.4; 5.8; 7.9; 6.2; 9.6; 5.5; 7.1; 6.9; 12.3; 6.0; 7.4. The average is 7.2, the same 30%.

Reserving the average sounds sensible. Whoever reserves the average overruns in many quarters; here, in 4 out of 12. The better question compares two errors. If the reserve falls **short**, a promised project stops, and that is expensive. If the reserve is in **excess**, a few weeks have no large project, and that costs less, because there is always technical debt and study waiting.

This is the newsvendor's problem: deciding in the morning how many papers to buy without knowing how many will sell. The MIT lecture notes derive the rule by asking whether one more unit is worth it [@mit2014, p. 2]. Applied to the reserve, with $f$ the cost of falling one person-month short and $s$ that of having one too many:

$$ \text{reserve until} \quad \Pr[\text{routine} \le R] \ge \frac{f}{f + s} $$

::: demonstracao
Suppose the reserve is at $R$ and think of one more unit. If the routine exceeds $R$, that unit avoids a shortfall and saves $f$. If it does not, the unit is left over and costs $s$. It is worth adding while $f \cdot \Pr[\text{routine} > R] > s \cdot \Pr[\text{routine} \le R]$. Replace $\Pr[\text{routine} > R]$ with $1 - \Pr[\text{routine} \le R]$ and isolate: it is worth adding while $\Pr[\text{routine} \le R] < f/(f+s)$. Stop at the first $R$ where that is no longer true.
:::

If falling short costs three times more than having too much, the fraction is $3/4$: reserve what would have been enough in nine out of twelve quarters.

```python rodar
history = [5.1, 6.4, 5.8, 7.9, 6.2, 9.6, 5.5, 7.1, 6.9, 12.3, 6.0, 7.4]
SHORT, EXCESS = 3, 1


def cost(reserve):
    short = sum(max(0, r - reserve) for r in history)
    excess = sum(max(0, reserve - r) for r in history)
    return round((SHORT * short + EXCESS * excess) / 12, 3)


average = round(sum(history) / 12, 1)
print(f"average routine: {average} of 24 person-months")
for reserve in (0, 6.0, average, 7.4, 7.9, 9.6, 12.3):
    enough = sum(r <= reserve for r in history)
    print(
        f"reserve {reserve:4} ({reserve / 24:4.0%}): "
        f"enough in {enough:2} of 12, cost {cost(reserve)}"
    )
lowest = min(map(cost, history))
print("lowest cost:", [r for r in sorted(history) if cost(r) == lowest])
```

The cheapest reserve runs from 7.4 to 7.9, a little above the average. Reserving for the worst quarter, 12.3, costs nearly twice as much as the best. Reserving nothing, which is what the 100% slide does, costs nearly eight times more.

```svg alt="A curve like a tilted bowl. The cost falls fast up to a reserve of 7.4, stays level to 7.9 and rises slowly to 12.3" legenda="Figures invented for this lesson. Left of the valley, promises break; to the right, people are left over. The descent is steeper than the climb because falling short costs three times more."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><path d="M50 40V232H384" fill="none" stroke="#64748b" stroke-width="2"/><rect x="195" y="60" width="16" height="172" fill="#173a30"/><polyline points="50,63 53,67 57,71 60,75 63,79 66,83 70,87 73,91 76,95 80,99 83,103 86,107 90,111 93,115 96,119 100,123 103,127 106,131 109,135 113,140 116,144 119,148 123,151 126,155 129,158 132,162 136,165 139,168 142,171 146,174 149,177 152,179 156,181 159,183 162,185 166,186 169,188 172,189 175,190 179,192 182,193 185,194 189,194 192,194 195,195 198,195 202,195 205,195 208,195 212,195 215,194 218,194 222,194 225,193 228,193 232,192 235,192 238,191 241,191 245,190 248,190 251,189 255,189 258,189 261,188 264,188 268,187 271,186 274,185 278,185 281,184 284,183 288,182 291,181 294,180 298,179 301,178 304,177 307,176 311,176 314,175 317,174 321,173 324,172 327,171 330,170 334,169 337,168 340,167 344,167 347,166 350,165 354,164 357,163 360,162 364,160 367,159 370,158 373,156 377,155" fill="none" stroke="#6aaeff" stroke-width="4"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50 63L63 79L76 95L90 111L103 127L116 144L129 158L142 171L156 181L169 188L182 193L195 195L208 195L222 194L235 192L248 190L261 188L274 185L288 182L301 178L314 175L327 171L340 167L354 164L367 159"/></circle><text x="46" y="30" font-size="15" fill="#a9b7c6" text-anchor="start">cost</text><text x="217" y="304" font-size="15" fill="#a9b7c6" text-anchor="middle">reserve, in person-months</text><text x="203.45" y="52" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">best: 7.4 to 7.9</text><text x="50" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="149" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="248" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="356.9" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">12.3</text><text x="384.9" y="276" font-size="15" fill="#facc15" text-anchor="end">worst quarter</text><text x="58" y="222" font-size="15" fill="#fb8b8b" text-anchor="start">shortage hurts</text><text x="386" y="130" font-size="15" fill="#c084fc" text-anchor="end">excess costs too</text></svg>
```

Three warnings for use.

- **The fraction is a business decision.** What does it cost to break a promise here? If the answer is "nothing, we are always late", the sum tells you to reserve little. The number is honest; the culture it describes may not be a good one.
- **The 12.3 quarter deserves a conversation, and not an average.** If it was an outage that can come back, the defence is an emergency plan that says which project stops. Keeping people idle all year for that would mean paying twice.
- **Twelve points are few.** The rule shows the direction: above the average when falling short hurts more. It does not give you the second decimal place.

## The routine is a portfolio too
Setting aside 30% solves the plan and may create a hiding place. Inside the reserve there is room for the repair that prevents an outage, the report nobody reads and the large improvement that did not want to face the queue. Once a quarter, open the reserve into three rows:

| Inside the reserve | Question | If it grows |
|---|---|---|
| Keeping it standing | What stops if we do not do it? | Look for the cause; a project may reduce it |
| External duty | Which law, contract or supplier required it? | Get ahead of it; there was nearly always a date |
| Small improvement | Who asked, and how many from the same department? | Add up by department and take it to the table |

The first row holds a circle that may be good or bad. Routine that grows eats projects, including the ones that would reduce the routine. If a 6 person-month project cuts the routine from 7.2 to 5.4 a quarter, it pays for itself in $6/1.8 \approx 3.3$ quarters in capacity alone. Write that sum down. The project that gives capacity back seldom has a director to defend it.

## The new request in the middle of the quarter
The interview question on the first pass, the directorate that wants to jump the queue, has a one-line sum. Suppose a new item with a loss of $w_n$ a week and a length of $p_n$. Placed at the front of the queue, it delays everything behind it by $p_n$ weeks. Placed at the end, it waits the time $T$ of the whole queue. If $W$ is the sum of the weekly losses of what is waiting:

$$ \text{jumping the queue pays when} \quad w_n\, T > W\, p_n $$

At Root, with the whole queue ahead, $T = 20$ and $W = 95$. A 2-week request pays if it loses more than $95 \times 2 / 20 = 9.5$ a week. The directorate can debate whether the request loses that much. It no longer needs to debate whether it is important.

::: demonstracao
Cost with the item at the end: the queue costs $C$, and the item waits $T + p_n$. Total: $C + w_n (T + p_n)$. Cost with the item at the front: it waits $p_n$, and each initiative finishes $p_n$ later. Total: $C + W p_n + w_n p_n$. The second option is smaller when $W p_n < w_n T$.
:::

The sum has three warnings. It assumes that nothing has been started. If the team is halfway through the record, add the cost of stopping and picking it up again, the subject of [aula:multitarefa]. It compares only the two ends; the best place may be in the middle, and the ratio rule says where. And a request that jumps the queue every week is not an exception: it is a second queue, without a name.

**Swap, do not add.** The Brazilian federal method puts it in writing: if new work comes in, it may be necessary to take out other work that had already been authorised [@sisp2013, p. 34]. The sentence makes the directorate look at the victim of the swap, which has an owner, a promise and people waiting.

## The sum of the small ones, with a rule and without policing
The cut-off at 5 on the first pass is an example. A policy that works answers three questions.

**How much can the fast lane spend in total?** Set a ceiling, and not a size per request. With 24 person-months in the quarter, for example, 2 for small requests. While there is a balance, whoever receives the request decides on the spot. Once the balance is gone, the next one waits for the next quarter or goes to the table. The ceiling controls the sum without anyone having to watch each item.

**When does triage cost more than the request?** Suppose that taking a request to the table uses 3 days of work, adding preparation and people's waiting, and that the request takes 2 days. The table is too expensive. Below that point, let it through and count it afterwards. Counting is cheap; judging is not.

**What is the sum saying?** Four requests from sales that exceed the size of the shop may have a single cause. Before assessing the package, ask whether there is a 2 person-month fix that makes all four unnecessary. Sometimes the package is the wrong project and the best diagnosis of the quarter.

::: exemplo Splitting to fit
Once a per-request ceiling is announced, requests shrink. An improvement of 6 arrives as "phase 1", "phase 2" and "final adjustments". It is not necessarily bad faith: the person has learnt that small pieces get through. A ceiling on the **sum by department** removes the reward for slicing, because three pieces add up to the same as the whole.
:::

## How often to open the portfolio
A portfolio that never reopens carries out an old plan. One that reopens every week carries out no plan at all. The right interval depends on two speeds: that of change outside and that of delivery inside.

A rule of thumb, this lesson's own: **the interval between two reviews should not be shorter than the typical length of a useful delivery.** If the smallest slice that changes something takes four weeks, reviewing every two is judging half-finished work. Whoever defends a half-finished item makes promises, and whoever attacks it guesses. If the slices take four weeks and the review is yearly, the portfolio spends eleven months obeying an opinion from January.

Between reviews, leave written triggers. Three cover most cases:

1. **Length.** "If the slice of the record goes beyond 6 weeks, we reopen."
2. **Routine.** "If the routine exceeds the reserve for two weeks running, we reopen."
3. **World.** "If a new rule with a date comes out, we reopen the same day."

The trigger protects both sides. The team knows that nobody will change the order because of a chat in the corridor. The directorate knows that it need not wait three months to act when something truly changes.

## What the items have in common when they go wrong
The sum of expected values hides the risk of the whole. Suppose three initiatives with a 20% chance of failing each. The expected number of failures is 0.6 in any case. The chance of losing **all three** varies a great deal:

- If the reasons are independent, $0.2^3 = 0.008$, less than 1%.
- If all three depend on the same supplier, and it is the supplier that fails, it reaches 20%.

The two portfolios get the same score in any spreadsheet that adds. One of them can finish off the year. This was one government's argument for choosing the fifth place on a list instead of the second, a case told in [aula:ponderar].

In practice, a table with two columns solves most of it: **common cause** and **how many initiatives fall with it**. The usual causes are the same supplier, the same person who knows the old system, the same external approval, the same date. If one row brings down more than half the plan, it is the largest risk in the portfolio, and it does not appear in any project's risk register.

## The single sheet the table looks at
| Block | Initiatives | Loss per week | Length | Depends on | Common cause | Owner |
|---|---|---|---|---|---|---|
| Routine | 7.4 person-months reserved per quarter | not measured this way | continuous | | | Paulo |
| A | Record (slice), prescriptions | 75 together | 9 weeks | identification format agreed | one person knows the old system | Mirela |
| A, rest | Complete record | 30 | 7 weeks | date set: week 16 | the same person | Paulo |
| B | Shop | 20 | 5 weeks | | payment supplier | Otto |
| Fast lane | ceiling of 2 person-months per quarter | counted by department | days | | | whoever receives it |

Under the table, four sentences. **What did not fit**, with names. **What changes the order**: "if the record goes beyond 12 weeks, redo it". **What leaves if something new comes in**. **Who decides** when the plan and reality disagree between one meeting and the next. The case is still fictional.

## Before the queue comes the strategy, and you know it by what it refuses
Vera now answers for the whole technology and data area at Root, and the chief executive asks for "the strategy". She receives the team's draft: "to be a reference in innovation, with a focus on the customer, efficiency and data". Nobody disagrees. That is the flaw.

::: definicao Area strategy, in this lesson
A short text that says **which problem** the area will attack, **why that one** and not its neighbour, **with which bets**, and **what will not be done** because of them. The test is the opposite: if the reverse sentence would be absurd in the mouth of a serious person, yours has chosen nothing.
:::

"We want quality" has no defensible opposite. "This year the physical shop comes before the app" does, and someone at the table will defend it. That person is the proof that there was a choice.

Vera's sheet gained a half that the draft did not have.

| We will not do this year | Who loses, and what | Why, even so | What would make us review it |
|---|---|---|---|
| A chat assistant for customers | Marketing, which announced it internally | A wrong record would make the assistant wrong with more people | A complete record, and 95% of prescriptions with no doubt about identity |
| Replacing the human resources system | People, which does the payroll by hand on the 30th | It works, and replacing it would consume a whole quarter | A change in the law that it cannot meet |
| Made-to-measure reports for each shop | Twelve managers who asked for them | Twelve versions of the same number have already caused quarrels | Two shops showing the same decision stuck |

The numbers and the areas are fictional. Notice the second column. **A refusal without the name of who loses is a hidden postponement.** The person finds out in October, from the silence.

**The conversation that costs.** Lúcia, director of marketing, promised the assistant to the supervisory board. Vera has two reasonable answers. The first is "it goes into the second half of the year, if we can". It buys peace for five months, and Lúcia plans a campaign on something that will not come. The second is "not this year, and I want to go with you to tell the board why, and on what condition". It costs a bad meeting, and Lúcia may take the case to the chief executive and win. Vera chooses the second. If she loses, at least the decision to swap the record for the assistant will have been taken by someone, with the price in sight. How to disagree and then deliver is in [aula:discordar].

::: debate Is it worth writing a plan?
**It is.** Bert George, Richard Walker and Joost Monster gathered 87 correlations from 31 studies. Formal planning went together with better performance, at a modest size: 0.23. The link was strongest with reaching goals and weakest with efficiency, in companies and in the public sector [@george2019, p. 814-816].

**It is worth less than it seems.** The studies that measured plan and result with separate sources found smaller links. One of the tests pointed to publication bias, and the other did not [@george2019, p. 815]. And those who are doing well have more time to plan.

**The surprise.** Plans made with a lot of participation had a *weaker* link with performance than formal ones [@george2019, p. 815]. That goes against the advice to call everybody in. The authors do not conclude that listening gets in the way; they suggest that how one listens matters.
:::

This lesson's reading: listen to many people about the **problem** and to few about the **choice**, and say so in the invitation. Anyone called in to give an opinion who discovers it was to decide, or the other way round, leaves deceived in both cases.

## The area's budget is a portfolio that gives an account of itself
Vera's strategy has £10 million a year. Before defending it, she separates the money by what happens if it goes missing.

| Block | £ million | If it is cut |
|---|---|---|
| Obligation: law, contract, security | 1.2 | Someone answers for it, by name |
| Keeping what already works | 5.3 | The loss appears months later, in another area |
| Changing: the year's bets | 2.9 | Next year will be the same as this one |
| Declared reserve | 0.6 | Every shock becomes a request for money |

The chief executive asks for 10% less. "Everyone cuts 10%" sounds fair and hides the choice. As the first two blocks hardly give way within twelve months, the million comes out of the bets: $1.0 / 2.9 = 34\%$ of them. Cutting a tenth of the area means cutting a third of the change. **Take that sentence, and not a lament.** With it, three versions: the cut in the bets alone, with the name of the one that falls; a cut in upkeep, with the risk in writing and who accepts it; and something in between. The chief executive decides the version. Vera makes sure that he knows what he is deciding. The games a budget provokes are in [aula:preverc], and the cut that turns out expensive, in [aula:cortar].

**Giving an account is another conversation.** Explaining the spending answers "where did it go?". Giving an account answers "why was it right to spend like this, and what did we learn?". The British government has a stern form of it. In each body, one person answers to Parliament for the money and must test significant proposals against four standards [@hmt2023, p. 8]: **regularity** (is there a legal basis and a budget?), **propriety** (does it stand up in daylight?), **value** (is it better than the alternatives and than doing nothing?) and **feasibility** (can it be done well, on time?). If the proposal does not pass and whoever is in charge insists, the person asks for a **written direction** [@hmt2023, p. 5]. The decision remains possible. It changes owner, in full view.

It looks perfect on paper. The audit office went to check. Of the large programmes that may have needed this assessment, 139, it found a published summary for 52, or 37%. Many of those published carried little evidence [@nao2022, p. 5-6]. Among 13 bodies that replied, 12 said the assessment was valuable. Liking the rule and following it are separate things.

A company has no Parliament, and can copy the gesture. Vera adopts one page a quarter: what we promised, what happened, what we stopped, what we decided against our own recommendation and on whose order. The fourth line is the hard one. Written as a complaint, it destroys the relationship. Written as a fact ("the chief executive decided to keep both records until March; the cost is £40,000 a month"), it protects both sides, including the one who decided.

**One step up:** a director reads an area's budget as a confession. The text says what the priority is. The money says whether it is true.

# quebre
## Everything ready, except the piece everything depended on
In 2020 the United Kingdom's audit office gathered what it had seen go wrong in major programmes. One of the four roots is poor management of interdependencies [@nao2020, p. 5]. The example it chose is an aircraft carrier group.

The Ministry of Defence built two ships, received the aircraft on schedule and finished the berths and most of the facilities. The team tracked progress, monitored risks and identified interdependencies. The new radar was 18 months late. The main contractor and the ministry learnt of the subcontractor's delay only when it was too late [@nao2020, p. 17]. To operate far from the coast, the group also needs support ships, and there was only one suitable. The ministry had long known it [@nao2020, p. 20].

Notice the detail that knocks down the convenient explanation. **They had mapped the dependencies.** The map existed, and the warning did not arrive, because the information lived two contracts further on. A dependency map without somebody who phones the other side every week is a drawing.

The same report shows another frequent failure. Integration is expected to grow out of goodwill between the parties, and nobody has the authority to order the joining [@nao2020, p. 18]. On Root's board, the equivalent question is: who gets the call when the digital prescriptions query the record and it answers wrongly?

These are examples chosen by auditors to illustrate lessons, and the text itself warns that they do not represent the overall performance of the departments.

## The old goes on costing while the new does not arrive
The second case joins dependency and support work. Britain's emergency services use a radio network called Airwave. In 2015 the government contracted a new network, cheaper and with mobile data, in order to switch the old one off. For the change to happen, several pieces have to work **together**: mobile coverage, the software with the push-to-talk button, the handsets, the control rooms, the remote areas [@nao2023, p. 5].

| Planned date for switching off the old network | When it was planned |
|---|---|
| 2020 | before 2018 |
| 2022 | 2018 |
| 2026 | 2021 |
| after 2026, no date | 2023 |

Between April 2015 and March 2023, forecast spending was £2.0 billion on the new network and **£2.9 billion keeping the old one** [@nao2023, p. 6]. The support work cost more than the project that was going to end it.

```svg alt="Two bars: 2.0 billion pounds on the new network and 2.9 billion on the old one. Below, the switch-off date moves from 2020 to 2022, 2026 and no date" legenda="Bars: forecast spending to March 2023, according to the British audit office. Below: the date for switching off the old network, further and further away."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Keeping cost more than replacing</text><text x="16" y="60" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">New network</text><rect x="16" y="68" width="176" height="24" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="202" y="86" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">2.0 billion</text><text x="16" y="118" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Old network</text><rect x="16" y="126" width="255" height="24" rx="4" fill="#3d3517" stroke="#facc15" stroke-width="2.5"/><text x="281.2" y="144" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">2.9 billion</text><text x="16" y="180" font-size="15" fill="#a9b7c6" text-anchor="start">pounds, from 2015 to 2023</text><path d="M16 194H384" stroke="#2b3644" stroke-width="1.5"/><text x="16" y="216" font-size="15" fill="#a9b7c6" text-anchor="start">switch off in</text><circle cx="50" cy="244" r="9" fill="#34d399"/><text x="50" y="276" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2020</text><path d="M64 244H130" stroke="#94a3b8" stroke-width="2.5"/><path d="M138 244l-10 -6v12z" fill="#94a3b8"/><circle cx="148" cy="244" r="9" fill="#facc15"/><text x="148" y="276" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2022</text><path d="M162 244H228" stroke="#94a3b8" stroke-width="2.5"/><path d="M236 244l-10 -6v12z" fill="#94a3b8"/><circle cx="246" cy="244" r="9" fill="#f59e0b"/><text x="246" y="276" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2026</text><path d="M260 244H326" stroke="#94a3b8" stroke-width="2.5"/><path d="M334 244l-10 -6v12z" fill="#94a3b8"/><circle cx="344" cy="244" r="9" fill="#fb8b8b"/><text x="344" y="276" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">no date</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="5s" repeatCount="indefinite" path="M50 244H344"/></circle></svg>
```

The supplier of the central software left in December 2022. The government does not expect to use anything it delivered when the new network is live, although it says it obtained some value from the work. With that departure, other parts stopped, because they depended on the missing piece [@nao2023, p. 6-7]. And there was a conflict seldom seen in writing: the same company owned the old network and profited while it stayed on. The report says the government saw in that a disincentive to finish [@nao2023, p. 5]. The auditors do not assign blame, and the story had not ended at the date of the text.

The lesson for the spreadsheet: **a replacement project has two lines of cost, and the second grows with the delay of the first.** If the plan shows only the project's line, delay looks free. The bill for maintaining two worlds has a lesson of its own, [aula:dualrun].

## With no slack, one shock becomes a way of life
The slide with 100% use does not fail little by little. It has a point of no return. Larsson sums up Nelson Repenning's idea: firefighting can feed itself, because the repair made in a hurry on one project creates problems that pull people from the next [@larsson2006, p. 1536]. A small model, this lesson's own, shows the shape of the problem.

The team has 24 person-months. The normal routine takes 6. Let $F$ be the slack the plan left and $E_t$ the excess in quarter $t$, the work that did not fit and was done in a hurry. Each unit done in a hurry creates $k$ units of extra routine in the following quarter, in patches and support calls:

$$ E_{t+1} = \max(0,\; k\,E_t - F) $$

Along comes a shock of 4 person-months. The numbers are invented.

| Quarter | No slack, $k = 0.5$ | No slack, $k = 1.2$ | Slack of 2, $k = 1.2$ |
|---|---|---|---|
| 1 | 4.0 | 4.0 | 2.0 |
| 2 | 2.0 | 4.8 | 0.4 |
| 3 | 1.0 | 5.8 | 0 |
| 4 | 0.5 | 6.9 | 0 |

In the middle column, the team never recovers from a shock that lasted one quarter. In the last, the same team, with the same shock and the same patches, is fine within six months. The difference is slack of 8% of capacity.

::: teorema The size of shock that brings the team down
With $k > 1$ and slack $F$, the excess grows every quarter if it exceeds $F/(k-1)$, and shrinks to zero if it stays below that.
:::

::: demonstracao
The excess grows when $kE_t - F > E_t$, that is, when $E_t(k-1) > F$, or $E_t > F/(k-1)$. In that case, $E_{t+1}$ is also above the limit, and the argument repeats. Below the limit, $E_{t+1} < E_t$. The fall gets larger at each step, because the distance to the limit is multiplied by $k$, and it reaches zero in a finite number of quarters.
:::

With $F = 2$ and $k = 1.2$, the limit is 10. With no slack, the limit is zero: **any** shock grows. The model ignores a great deal, such as people who leave and projects that get cancelled. It serves for a question nobody asks when the plan is approved: what is the largest shock this team can recover from on its own?

The $k$ is a choice too. If each hurried repair creates more than one repair, there are two levers besides slack: fixing the cause, which lowers $k$, and cutting a project early, which gives slack back the same day.

## Eighty per cent is not a target
In 2025, the United States government's audit office recorded that federal agencies spend more than 100 billion dollars a year on technology and that, by what they themselves typically report, about 80% goes on operating and maintaining what already exists. Of the ten old systems named in 2019 as those most in need of modernisation, three were finished by February 2025 [@gao2025].

The number circulates in presentations with two bad uses.

- **As a disgrace.** "We spend 80% maintaining the past." Part of the spending pays for taxes collected and benefits delivered. Maintaining is not the opposite of delivering value. It is the delivery that has already been promised.
- **As a benchmark.** "Everybody spends 80%, we are fine." The figure is about money, from one government, reported by itself. The Norwegian study measures **people's time** and finds much less. Money and people are not the same fraction.

Brazilian research brings the view from under pressure. Rogério de Lima, in a master's dissertation at the University of Brasília, asked 112 technology staff at the Ministry of the Economy how to prioritise spending on a tight budget. Among the conclusions are concentrating money on operations, maintenance and services and renegotiating contracts [@lima2023]. In a crisis, support work stops being what is left over. It comes first. These are opinions from one ministry, gathered by questionnaire.

## The projects the directors do not know they have
Frederik Larsson interviewed managers at six companies in Denmark and the United States that made products with mechanics and electronics. Two remarks stay in the memory. At one company, a survey of who was doing what found projects staffed before approval, one of them with 210 people. At another, the table was debating whether to develop a product when the research manager mentioned that the prototype was already being tested [@larsson2006, p. 1534].

The author rests the explanation on two other researchers, Blichfeldt and Eskerod: smaller projects, which senior management does not recognise, drain the people who had been promised to the recognised ones [@larsson2006, p. 1537]. Six companies do not represent a sector, and he says so. The case teaches the **mechanics**. The official plan runs late, the directors conclude that the team yields little, they ask for more control of the official plan, and the invisible work becomes more invisible still.

The answer of forbidding tends to fail. The same text records Patterson's position: some freedom to experiment is desirable, provided it is openly part of the portfolio [@larsson2006, p. 1537]. The ceiling on the fast lane is one way of doing that.

## The optimiser chose without knowing that one item needs another
Luis Augusto Ribeiro, also at the University of Brasília, built a method for Brazil's Federal Public Prosecution Service. Specialists compared criteria, a second method ranked 12 technology requests and an optimisation chose the set that fitted the budget, the team and the risk. The result was a portfolio of 7 or 8 requests [@ribeiro2023].

The most useful finding is in one sentence of the abstract. The author varied the budget from R\$ 650,000 to R\$ 900,000, and **six requests went in under every scenario**. That is the firm core of the portfolio. The debate can focus on the others. Asking the same question of your plan costs little: what goes in with 20% fewer people, and what goes in with 20% more? What appears in both can start tomorrow.

A limit is visible too. We looked in the text for a constraint on dependency between requests and did not find one. The optimisation took care of budget, team and risk. If one request were the condition for another, the model described could choose the second without the first.

Costa's thesis has the neighbouring limit, and the author declares it: his method chooses **which** projects go in and not the order or the timing, and the allocation of people is outside the sum [@costa2011, p. 98]. In the studies, he compared the tool's choices with those of five participants, and the tool's did better on the index that it optimises itself [@costa2011, p. 88-92]. The distance between "optimal in the model" and "possible on Monday" is the size of what the model left out.

## The official method puts the sum in the opposite order
The Brazilian federal method of 2013 is clear and well organised. It recognises that unexpected and unscheduled work turns up [@sisp2013, p. 11] and lists among the ills to avoid too many projects at the same time [@sisp2013, p. 14]. Notice the sequence, though. First come criteria, selection and prioritisation. Then, in the balancing step, the team surveys the capacity and assesses the interdependencies [@sisp2013, p. 26].

Root's record would not survive the first half. It would reach the balancing step at the bottom of the list, or already off it. Whoever uses this method, or any other like it, gains from a small adjustment: **survey dependencies and capacity before the score**, and give the score to the block. The international portfolio standard, in its public presentation, says that the guidance is meant to be adapted to each organisation's environment [@iso21504]. Adapting is not disobedience. The full text of the standard is paid for, and we have not read it.

## Hardly anyone does this well, and the cause is not a lack of spreadsheets
Costa also asked 64 software organisations in Brazil what level they had reached in portfolio management, from 1 to 5. Half came out, on average, at level 2, and another 12 at level 1. None reached 5 [@costa2011, p. 41-43]. Respondents graded their own company, and 30 of them were project managers. The picture predates 2011.

It is tempting to conclude that what is missing is maturity and to buy a process. The evidence recommends calm. Jadena Bechtel, Carsten Kaufmann and Alexander Kock analysed 378 projects in 100 portfolios. Agile practices went along with better teamwork and more success. And three classic portfolio practices, formal business case, strategic clarity and operational control, **weakened** that relation [@bechtel2021, p. 2]. The data come from a single moment and do not prove cause, as the authors warn [@bechtel2021, p. 29]. The practical warning is that portfolio control has a cost, and that it falls on those who deliver.

## Who loses when the whole is in charge
Looking at the whole seems neutral. Three groups tend to pay.

**Those who maintain.** The reserve makes routine work visible as a grey block of 30%, without names. Whoever spends the night restoring the sales system appears on the board as capacity that was "left over" or "short". Put what was done there in the same presentation where the projects appear.

**Those who ask for little.** Adding requests by department gives power to large departments, which have many, and silences the small one, which has one. A section of three people with a single two-week request never passes the cut-off and never reaches the table. Read the list of those who have waited longest, and not only that of those who add up to most.

**Those who wait in silence.** Root's loss per week measures money. The queue of unreadable paper also harms the person who receives the wrong dose, and that was not in the 45. When an item deals with safety, law or rights, it does not compete on the ratio. It goes in first, as a minimum, by the reasoning in [aula:ponderar].

::: debate Portfolio as a sum or as a conversation
**In favour of the sum:** without it, whoever speaks loudest wins. The dependency and the total of the small ones appear only when somebody works them out.

**In favour of the conversation:** the numbers in the sum come from people with an interest in them. What is outside the model, such as trust, tiredness and fear, decides a good part of the result.

**Where each side is right:** the sum is strong at **eliminating** impossible plans, those that exceed capacity or skip a dependency. It is weak at choosing between two possible and similar plans. There, with a 9% gap between the best and the worst queue, the conversation is worth more. Do both, in that order.
:::

# agora
## Exercises, from the right relation to a plan you can defend

::: exercicio 1. Which relation is this?
A waste pickers' cooperative is planning to: (a) buy digital scales and launch payment by app, which uses the recorded weight; (b) refurbish the shed and train the team, both with the same coordinator; (c) sell cardboard to one factory and plastic to another in the same group; (d) open a second collection point and expand the fleet. Classify each pair under one of the five relations and say what to do.
:::

::: solucao
(a) Precedes. An app without a recorded weight pays nobody. Look for the slice: perhaps a sheet filled in at the old scales will do for the first month. (b) Shares people. The two initiatives have no technical relation. The fix is to take one part off the coordinator's hands or to put them in sequence. (c) Fails together. If the group pays late, both incomes fall in the same month. Look for a third buyer, even a smaller one. (d) Worth more together: each yields little alone. Assess the pair.

Item (d) can also be read as "precedes", if the current fleet is already stretched. The right classification is the one the team can defend with a fact.
:::

::: exercicio 2. The order with a block
A school has four improvements, one team and these weekly losses and lengths: wireless network (10; 4), digital register (40; 3), which needs the network, family portal (18; 3) and replacing light bulbs (5; 1). Find the best queue and its cost.
:::

::: solucao
Ratios of the initial sets: {network}, 2.5; {portal}, 6; {bulbs}, 5; {network, register}, $50/7 \approx 7.1$; {network, register, portal}, $68/10 = 6.8$. The highest is {network, register}. Then the portal with 6 and the bulbs with 5.

Queue: network (week 4), register (7), portal (10), bulbs (11). Cost: $40 + 280 + 180 + 55 = 555$. The item-by-item rule would start with the portal: portal (3), bulbs (4), network (8), register (11), with $54 + 20 + 80 + 440 = 594$.

The register, with a ratio of 13.3, pulls the network to the front. Alone, the network has the lowest ratio on the sheet.
:::

::: exercicio 3. Share out the platform's benefit
A data platform earns nothing on its own. With it, two dashboards earn 60 and 40 a month. (a) How much does each receive by Shapley? (b) The marketing directorate wants to present its dashboard as a gain of 60. What do you say? (c) A third dashboard, worth 20, is cancelled. What changes for the other two?
:::

::: solucao
(a) Each dashboard is independent of the other, and the sum separates. The platform receives half of each: $30 + 20 = 50$. The dashboards receive 30 and 20. Total: 100.

(b) The number 60 is right as an answer to "what does the company lose without this dashboard?". It cannot be added to the platform's. Propose writing: "60 a month, jointly with the platform". If each department adds its own, the presentation promises 200, and the bank account will see 100.

(c) For the two, nothing. The platform loses 10. If it was approved counting on all three, the justification has to be redone, and somebody has to be told. It is the kind of effect nobody follows up when a small project is cancelled.
:::

::: exercicio 4. The reserve of a team that cannot fail
A health centre has 10 person-days a week of technical staff. Over ten weeks, the routine used 2, 3, 2, 4, 3, 3, 5, 2, 4 and 7. Falling short costs 9 times more than having too much. (a) How much should be reserved? (b) The manager says the week of 7 was a power cut. Do you take it out?
:::

::: solucao
(a) The fraction is $9/10$. In order: 2, 2, 2, 3, 3, 3, 4, 4, 5, 7. The value that was enough in nine out of ten weeks is 5. Reserve half the team.

(b) Not because it is rare. Ask whether it can come back. If it can, there are two defences, and the reserve is the more expensive one: a generator, or a written agreement on which project stops that week. Removing the point without either is forgetting that it happened. With the written agreement, the reserve of 5 stays, and the week of 7 becomes an exception with a plan.

Half the team in reserve looks excessive to anyone looking at the project board. It is the price of having said that falling short costs nine times more. If the manager does not accept the price, she does not believe the nine.
:::

::: exercicio 5. When the slice does not pay
Use the gain formula. An enabler takes 12 weeks and loses 20 a week. The slice takes 8, with 3 weeks of rework. The unlocked item loses 30 and takes 6. Behind them, other initiatives lose 40 a week. (a) Is slicing worth it? (b) What maximum rework would make the slice pay? (c) What would change if the rest of the enabler were never done?
:::

::: solucao
(a) $30 \times 4 - 20 \times 9 - 40 \times 3 = 120 - 180 - 120 = -180$. It is not worth it.

(b) $120 - 20(6 + \delta) - 40\delta = -60\delta$. It only breaks even with $\delta = 0$, and never gains. The slice is too large, and the unlocked item does not lose enough.

(c) The sum improves on paper: the delay of the rest disappears, and the initiatives behind move sooner. In exchange, the 20 a week the enabler would solve on its own go on being lost **for ever**, and the team maintains a half-built solution. Cancelling the rest may be the right decision. It has to be a decision, with a name and a date, and not something forgotten.
:::

## Qualification case: Cooperativa Aurora's table
Cooperativa Aurora is fictional, and the numbers are invented. It sells produce from 400 farming families. The technology team has 6 people: 18 person-months in the quarter. Four initiatives want to come in.

| Initiative | Loss per week (£ thousand) | Person-months | Depends on |
|---|---|---|---|
| Producer record | 8 | 6 | nothing |
| Payment within 2 days | 40 | 5 | record |
| Website for restaurants | 25 | 5 | nothing |
| Invoice in the new format | a duty, with a date | 3 | nothing |

The facts conflict:

1. The tax rule takes effect in 11 weeks. The accountant says there is a chance of postponement, "like last time".
2. The routine took 5, 6, 4, 9, 5 and 7 person-months in the last six quarters. The coordinator says the 9 was "the migration" and does not count. The record shows that three of the nine were requests from sales.
3. The sales department has five open requests, adding up to 4 person-months. None went through the table.
4. Payment loses 40 a week on the spreadsheet. The number came from the person defending it. The survey of producers says that late payment is the main reason for leaving, with 31 answers out of 400.
5. Only one person knows the current record system. She goes on holiday in week 6.
6. The directors have already announced the website at a trade fair.

::: exercicio 6. Build the quarter and defend it at the table
Propose the plan. Show what goes in, in what order, what stays out and what would make you change. Write as well the sentence you would say to the directors about the website.
:::

::: solucao Solution with comments
**First, the capacity.** In order, the routine was 4, 5, 5, 6, 7 and 9. The average is 6. Taking out the sales requests hidden in the 9, that quarter becomes 6, and the series is 4, 5, 5, 6, 6 and 7. A reserve of 6 would have been enough in five of the six quarters. The sales requests leave the routine and get a ceiling of their own. That leaves 12.

**Second, what does not compete.** The invoice is a duty with a date. It goes in with 3, and before week 11. The chance of postponement does not pay for the risk. If the postponement is published, the 3 come back to the table. Check the date and the scope of the rule with the accountants. That leaves 9.

**Third, the block.** Record and payment together lose 48 and use 11. The website loses 25 and uses 5. On the ratio, the website wins: 5 against 4.4. On capacity, the whole block does not even fit in 9.

**The question that unlocks.** Which part of the record does the payment use? Probably the identification and the bank account of the person being paid. If the slice costs 3, the block falls to $3 + 5 = 8$ and fits. Its ratio rises to $40/8 = 5$, level with the website's, without counting the 8 of the complete record, which are left for the next quarter.

**The plan.** Slice of the record in the first weeks, because of the holiday in week 6, with a second person alongside, learning. Invoice in parallel, with another pair. Then payment. Total: $3 + 3 + 5 = 11$, out of 12. The person-month left is the ceiling for the fast lane, and the five sales requests, with 4, go to the table as a package. Out: the website and the rest of the record.

**The sentence for the directors.** "The website that was announced does not fit this quarter together with payment within two days. We can swap one for the other. What we cannot do is promise both. If the fair brought contacts, a page with a waiting list can be up in two days and will hold the interest."

**The fragile number.** With the ratios level, everything depends on the 40, which came from an interested party. With 31 answers, the survey shows direction and does not measure money. Before closing, compare how much the producers who left used to sell. If the real loss is 25, the block's ratio falls to 3.1, and the website moves ahead.

**Another defensible answer.** Website and invoice now, adding up to 8, with the slice of the record taking 3 and payment opening the next quarter. It honours what was announced, uses the same 11 and gains time to measure the 40. The price is one more quarter of slow payment for 400 families, and somebody has to tell them.

**A weak answer.** All four in parallel, "with an effort from the team". Or the order by loss, with payment first, without noticing that it does not work without the record.

**Marking criteria (10 points).** Reserve worked out from the data, with the treatment of the 9 explained (2). Legal duty kept outside the ratio (1.5). Dependency respected and slice proposed with what it contains (2). Sum of the sales requests (1). Risk of the single person handled in the calendar (1). What stayed out named, with the sentence for the directors (1). Fragile number identified, with the value that reverses the decision (1.5).
:::

::: exercicio 7. The sheet that says no
Aurora asks you, now directing the area, for a one-page strategy and a budget of £4 million: 0.5 of obligation, 2.3 of upkeep, 0.9 of bets and 0.3 of reserve. The chief executive wants the website, already announced, and a cut of 8%. The finance director suggests, in private, entering part of the upkeep as a new project, "which gets through more smoothly". Write: two refusals with who loses and what would bring a review; the effect of the cut, as a sum; the answer to the finance director; and the lines of the account you give for the first quarter.
:::

::: solucao A defensible answer, with comments
**Refusals.** "We will not build our own app for producers. The field team, which asked for it, loses. We review this if half of them stop answering the telephone." "We will have no made-to-measure report for each restaurant. The sales area loses. We review this when two of them pay for it." An acceptable refusal has someone who would disagree with it.

**The cut.** Eight per cent is £320,000. If obligation and upkeep do not give way within the year, it comes out of the bets: $0.32/0.9 = 36\%$. Wiping out the reserve covers nearly all of it, and at the first surprise the cut comes back, with no choice. Show both versions and recommend one.

**To the finance director.** "If it is upkeep, it goes in as upkeep. If the amount does not get through under its right name, I prefer the chief executive to say no to it." There is a limit that is not negotiable: classifying spending in a way that misleads the reader may breach the accounting rule, the subject of [aula:ativo]. Perhaps he only wanted to help. Answer without accusing and keep the name.

**The account.** We promised the slice of the register and payment in two days; the slice came out, and the payment was three weeks late. We stopped the report per restaurant. The chief executive decided to keep the website against our recommendation, and the consequence was pushing the complete register into the next quarter.

**Criteria (10 points).** Refusals with a loss and a condition (3). The cut translated into a share of the bets (2). Refuses the false label without turning the colleague into an enemy (2). Writes what ran late before what went right, or beside it (2). Records the contrary decision as a fact (1).
:::

## A research project that fits into six months
**Question.** How much of the capacity promised to projects goes on work that was not in the plan, and what size are those pieces of work?

**Method.** A study of three to five teams, with two sources that check each other. The first is the history of the task and version control systems for two quarters. The second is a short record, one minute a day, for six weeks. Compare with the plan written at the start of the quarter.

**Measures.** Fraction of time on planned projects, recognised routine and unforeseen work. Distribution of the size of the unforeseen. Number of active initiatives the managers did not know about, in an interview with the list in hand.

**Threats to validity.** Recording time changes what people do and what they say. Those who do invisible work may have good reasons not to show it. Teams that agree to take part tend to be better organised. And "unplanned" depends on the quality of the plan: a vague plan plans everything.

**Care.** The data are about the team, never about a person. Agree in writing, beforehand, that they do not enter performance reviews. No result is released with fewer than five people in a group.

# lembrar
## What is in dispute
**Is the dependency a given or a choice?** The models in this lesson receive the arrows ready-made. Whoever designs systems knows that many arrows are the consequence of an old decision and can be undone. So the optimal order, with today's arrows, may be worse than an ordinary order after cutting one arrow. We did not find, in this search, a study that compares the two efforts in the same organisation: improving the ordering or reducing dependencies. It is a question of architecture as much as of management.

**Does more portfolio process help?** Kopmann, Kock and Killen cite studies in which formal processes go along with portfolio success [@kopmann2017, p. 7]. Bechtel, Kaufmann and Kock show formal practices that weaken the gain of agile teams [@bechtel2021, p. 2]. One author is on both texts, which is a good sign: the conclusion changed with the data. Both may hold, because they measure different results. The first looks at the portfolio. The second, at the project and the team.

**Does maintenance grow without end?** The sentence appears in every presentation about old systems. Davidsen and Krogstie looked at fifteen years of surveys and found stability since 1998, after a jump linked to the turn of the year 2000. They write that this contradicts those who claim continuous growth [@davidsen2010, p. 707]. The survey is from 2008. Since then have come the cloud, open source dependencies and constant security updates. The current number is open.

## Open problems and how to tackle each one
| Question | How to investigate | Main threat |
|---|---|---|
| Does drawing the dependency network improve real decisions, and not only classroom ones? | Committees assigned at random to receive the network or the list, with blind assessment of the decisions | Few committees; each portfolio is different |
| Does reserving capacity reduce delays or only change what we call a delay? | Series of promises and deliveries before and after the reserve, in several teams | Teams adopt the reserve when they are already improving |
| What part of the portfolio is invisible to senior management? | A short time record plus an interview with the list in hand | Whoever hides has a reason to go on hiding |
| How can interactions between items be recorded so that an ordinary team can use them? | Compare agreement between pairs of people with short and long lists of types | High agreement on plain cases |

The last question comes from a limit that del Águila and colleagues point out: there are many types of interaction and unclear definitions [@aguila2025, p. 3]. The authors treat requirements selection as an open research area. The other three are this lesson's proposals, based on the limits that the cited studies declare.

## What would change this lesson
- If a field study showed that committees decide the same with or without the network, the habit of drawing it would fall from recommendation to taste.
- If the loss per week can be measured, and not guessed, the sum gains strength against the conversation. Today it tends to come from whoever defends the initiative.
- If your organisation has separate teams for each initiative, half of the lesson changes. The competition for people goes, and what is left is precedence and shared risk.

## Questions for Monday morning
1. Which initiative does nobody defend while three others need it?
2. What is the smallest part of it that already serves the next one?
3. How much of the team went on routine in each of the last six quarters? Does anyone know?
4. Which department adds up, in small requests, to more than our smallest project?
5. Which single cause brings down more than half the plan?
6. What goes into the plan with 20% fewer people? And with 20% more?
7. Which old project goes on costing because the new one has not arrived? Are both numbers on the same sheet?
8. Did the people who do the routine have a voice in this meeting?

**When not to use it.** With three people and five tasks, talk standing up, looking at the board. With an emergency under way, solve the emergency. And, when the decision has already come down ready-made, do not build a portfolio to justify it: record the order, what left and who decided.
