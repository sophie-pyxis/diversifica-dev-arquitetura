# ideia
## Good for what is the part of the question that tends to vanish
The first pass asked whether the indicator is good. That sentence is missing a piece. A number can be good for the street team and useless to the resident, good for the annual report and dreadful for tomorrow's plan.

Erica Barbazza, Niek Klazinga and Dionne Kringos, from the University of Amsterdam, set out to learn what an "actionable" indicator means. They read the literature and interviewed 16 experts from eight countries and 16 people who use health indicators at work, in seven countries. They came back with two questions instead of one. Does the indicator **serve the purpose**, that is, a decision somebody has to make? And does it **serve the use**, that is, does it reach the right person, at the right time, in a form they understand? [@barbazza2021]

Their example helps. Someone who prescribes antibiotics at a health centre needs to look at their own practice every three months. Whoever pays for the service wants to know, once a year, whether the guidelines were followed. Whoever makes public policy wants the volume per 100,000 inhabitants, compared with other countries. The subject is the same, and none of the three numbers replaces the others [@barbazza2021].

::: definicao A good indicator, in this lesson
A measure is a **good indicator for a person and a decision** when that person, on seeing it change, has a reason to switch action, and the switch tends to improve what matters. Take away the person or the decision, and the word "good" loses its meaning.
:::

The definition belongs to this lesson. It puts the decision at the centre because, as a sum further on will show, all the value of the number comes from the decision. What separates any metric from a key indicator is the subject of [aula:kpi]; here the candidate is already on the table and somebody has to say yes or no.

## The lists of criteria have authors, dates and a motive
Anyone who looks for "criteria for a good indicator" finds dozens of similar lists. They were not born together, and they do not answer the same question.

**The list for objectives.** One of the most repeated is the acronym SMART, usually spelled out as specific, measurable, achievable, relevant and time-bound. Sergei Kaganski, in a doctoral thesis at Tallinn University of Technology, recalls that Doran's 1981 proposal was a way of writing **objectives**. Other authors stretched it to SMARTER and began to use it for indicators as well [@kaganski2018, p. 31]. The move left a trace. "Achievable" makes sense for a target. For a measure it means nothing: a thermometer is not achievable.

**The factory list.** Andy Neely and colleagues, from Cambridge, started from a different irritation. Badly designed measures lead people to act badly, often because of the way they are calculated. Their answer was a record sheet that makes you write down the purpose, the source and other items for each measure, and that serves both to create measures and to audit the ones you already have [@neely1997].

**The list from Brazilian social policy.** In 2005 Paulo Jannuzzi published, in Brazil's civil service journal, a table with 12 properties. They include relevance, validity, reliability, coverage, sensitivity, specificity, transparency, ease of communication, how often the number can be updated and comparability over time [@jannuzzi2005, p. 139-142]. He warns that almost no indicator has them all, and that they fight each other: the most valid one is not always the most reliable, nor the most sensitive, nor the one you can get for the place and the date you need [@jannuzzi2005, p. 142-143].

**The health list.** Peter Jones and colleagues gathered the existing tools for assessing health indicators. They found 12, with a median of 14 attributes and between 8 and 17. They merged everything into 23 attributes, and a panel of 16 experts rated all of them from moderately to extremely important [@jones2014].

**The software list.** In 2004 Cem Kaner and Walter Bond proposed ten questions to put to any software engineering metric. They begin with purpose and scope and end with this one: what side effects can you foresee once somebody starts using this number? [@kaner2004, p. 4-6]

| List | Born for | What is distinctive about it |
|---|---|---|
| SMART | Writing objectives | A deadline and the chance of getting there |
| Neely's record sheet | Factories, designing measures | The formula and the behaviour it provokes |
| Jannuzzi | Social programmes in Brazil | Coverage and breakdown by group of people |
| Jones | Quality in health care | A panel that rated each attribute |
| Kaner and Bond | Software engineering | The question "how do we know it measures this?" |
| Barbazza | Use of health indicators | Who uses it, in what context, with what support |

The differences between the lists can be read usefully. Each field wrote down what had already given it trouble.

## What the lesson's five criteria cover and what they leave out
The five criteria from the first pass are a summary made for this course. It is worth holding them up against the lists above, so that nobody treats them as a standard.

| Lesson criterion | Relative in the lists | What stays hidden |
|---|---|---|
| Relevant | Relevance; measuring what matters | Validity: does the number really represent that? |
| Controllable | Alignment of accountability | What to do about the part nobody controls |
| Sensitive | Sensitivity to change | Reliability: does it also change by itself? |
| Actionable | Possibility of action | Who decides, with what authority and resources |
| Owned | Accountability | How much power the owner has |

Four absences are serious, and the lesson will deal with them one at a time: **validity**, **reliability**, **coverage** (who does not appear in the data) and **the cost of measuring**. A fifth, what people do once the number carries a reward or a punishment, belongs to [aula:goodhart].

Why not go straight to 23 attributes? Because a long list has a cost too. In the Jones study, emergency specialists assessed six candidates with the full tool and took a median of 190 minutes. By direct judgement they took 17.5. The order of the candidates changed after the tool [@jones2014]. The study shows that the extra work alters the result. It does not show that the new order was better, and only four people took part in that stage. One way out, from this lesson: put every candidate through the five criteria and take to the long analysis only what is still standing.

## "Relevant" holds two questions, and the second is the harder one
An indicator can deal with an important subject and still measure something else. The first part is **relevance**: does the subject matter? The second is **validity**: does this number represent the subject?

Jannuzzi gives the example of hunger. The share of people on very low incomes is used to follow it. Birth weight, or the food a family really eats, is closer to what you want to know. It is also dearer and slower to collect, and so income wins the place in month-by-month monitoring [@jannuzzi2005, p. 139-140]. Equal relevance, different validity, and an honest reason for choosing the second-best option. The mistake is to forget that you chose the second-best option.

Abigail Jacobs and Hanna Wallach organised the problem with an idea from the social sciences. What interests us is usually a **construct**, a thing nobody sees directly: quality, safety, satisfaction, health. The indicator is an **operationalisation**, a path from the construct to something you can count. That path always includes assumptions, and many of the harms blamed on decision systems arise from the distance between the two ends [@jacobs2021, p. 1-2]. They add a warning: some constructs are contested. When two people disagree about what "good service" is, the sum does not settle it, because the quarrel is about values and has to be treated as one [@jacobs2021, p. 2].

Kaner and Bond run the test on a metric that looks direct: a program's mean time to failure. The mean mixes people who use it every day with people who use it now and then. The time may be clock time or time in use. A "failure" may be a frozen screen or a confusing message. After opening up each word, they conclude that almost nothing in software is measured directly and that every metric needs validating, including the one that seems not to [@kaner2004, p. 2-4].

Apply that to Clear Lake. "Repairs in 48 hours" looks after speed. The construct that interests Joana, the resident, may be "walking at night without fear". Research on street lighting shows why the distance counts. In Philadelphia, replacing 34,374 lamps with brighter ones came with 15% less outdoor crime at night over the first ten months. The installation was not randomised, which weakens the conclusion about cause, and the text says so [@macdonald2025]. The same article reports an earlier study, covering about 300,000 lamp failures in another city: the dark street did not hold the problem, which spilled over into neighbouring streets [@macdonald2025]. Anyone who looks only at the address of the lamp post misses the effect round the next corner.

## What goes in, what gets done or what comes out
Before you compare candidates, it is worth knowing which family each one belongs to. The most widely used division in health care separates **structure** (what exists: teams, vehicles, stock), **process** (what gets done: visits, deadlines, checks) and **outcome** (what changes for people). In the review by Schang and colleagues, 68% of the studies used these three families [@schang2021].

| Family | Example in Clear Lake | Strong on | Weak on |
|---|---|---|---|
| Structure | Lamps in stock | Control: buying depends on the department | Relevance: a full stock room lights no street |
| Process | Repairs in 48 hours | Action: the route changes on Monday | Validity: speed is not safety |
| Outcome | People who walk at night in the area | Relevance: it is what you want | Control and time: it changes slowly, for many causes |

The table explains a common frustration. Anyone looking for an indicator that shines on all five criteria is looking for something the families do not offer: what is close to the team tends to be far from the resident, and the other way round. The way out is to use the process one to act every week and the outcome one, a few times a year, to check whether acting that way is serving anyone.

The authors of the review give a warning that hardly anybody follows. The three families say **what kind** of measure it is, and not **what subject** it deals with. A board with structure, process and outcome can talk about nothing but speed, three times over [@schang2021].

## "Controllable" is a rule of fairness, and economics disagrees with it
Management accounting teaches the **controllability principle**: a person should be assessed on what they control. The idea seems plain common sense, and it has a respectable rival.

In 1979 Bengt Holmström studied a contract in which one party acts and the other cannot see the effort. He derived the necessary and sufficient condition for imperfect information to improve a contract based on the result alone [@holmstrom1979]. The translation that stayed in the field is that a signal is worth using when it **informs** about somebody's action, even if that person does not control the signal. The example is this lesson's: nobody controls the rain in Clear Lake. If it rains across the whole region and the neighbouring town held at 80%, Clear Lake's fall to 60% tells one story. If the neighbour fell to 58%, it tells another. The neighbour's number is uncontrollable and very informative.

The economic argument has a limit as well. Pierre Chaigneau, Alex Edmans and Daniel Gottlieb showed that a signal can inform about effort and still be worth nothing to the contract when pay cannot go below zero: the bad news arrives and there is nothing left to take away [@chaigneau2014].

Each tradition is right on its own ground, and the division helps you to decide:

- **To judge or pay someone**, the uncontrollable part has to be dealt with, either by removing it or by comparing with others who went through the same.
- **To decide what to do**, the indicator may depend on a great deal that the team does not control, as long as they have a response. The weather forecast is the pure case: nobody controls it, and everyone changes clothes because of it.

That is why Clear Lake's zero for "controllable" removes general satisfaction from the **street team's board**. It does not remove it from the mayor's office.

## "Sensitive" means three things
The word is used in three senses, and each one asks for its own proof.

1. **It reacts to the right cause.** If the service improves, does the number move? This is Jannuzzi's sensitivity, which he places beside specificity: moving with the programme's action and not with anything else [@jannuzzi2005, p. 141].
2. **It reacts in time.** Does the signal arrive while there is still something to do? A yearly number can be valid and arrive late.
3. **It reacts above its own noise.** How much does it swing when nothing has changed? That swing decides whether a fall of 5 points can be seen. How to read these oscillations is the subject of [aula:lermetrica]; the point here is to **choose** a number that is not condemned to swing.

The score of 2 for "repairs in 48 hours" on sensitivity was given in the second sense. The first pass, under **Your turn**, showed that in the third sense the weekly number is weak. The criterion had a single name for two exams, and the candidate passed one of them.

## Adding scores or giving the zero a veto: two schools
The rule in Edson's department has a name in decision theory. A **compensatory** rule lets a high score cover a low one. A **conjunctive** rule demands a minimum on each criterion. The first is the sum; the second is the zero that blocks.

The compensatory school has serious work behind it. Kaganski asked 10 production experts to compare, two at a time, the SMARTER criteria and 13 factory indicators. From those judgements he calculated weights, and each indicator's final score is the sum of what it earned on each criterion. Relevant received the largest weight, 0.227. First place went to actual production time [@kaganski2018, p. 33-37]. The method organises the conversation and leaves the weights in view. It also has a crack that the thesis itself records: the experts' judgements about the criteria went over the usual limit for consistency, 0.133 against a maximum of 0.10, and were accepted because they were close [@kaganski2018, p. 35].

The underlying problem is different. In that sum, an indicator can finish near the top with almost nothing for "relevant", provided it shines elsewhere. For choosing among good candidates, that is acceptable. For deciding what goes on the board, it is not. The part called **Watch it unfold** shows, with a sum, why certain criteria behave like factors in a multiplication and not like items in an addition. When weights really help is the subject of [aula:ponderar].

# imagine
## The poster is right about the irritation and hides two streets
**Where it is right.** The poster about 9,000 calls is true and does not help. That combination is the hardest to turn down in a meeting, because nobody can accuse the number of lying.

**Where it misleads.** The picture suggests that there is one right number for everybody, and that the council chose badly. Edson, Raí, Joana and Inês make different decisions. Probably no single number serves all four. The question "what is the best indicator?" sometimes has "whose?" for an answer.

**What it hides.** The poster counts the people who rang. There is also the street where the lamp failed and nobody called: because nobody knew the number, because last time it made no difference, because the person works nights and sleeps by day. That street is not in the 9,000, nor in the 50% within 48 hours, nor in any indicator that starts from a call. The part called **Break it on purpose** comes back to it with data.

# preveja
## People who choose by eye choose fast and change their minds when they write
In the first pass, the question was whether a gap of one point separated anything. Many people answer that both pass. It makes sense: 7 and 8 are close scores. The slip is to think that the score carries the information that matters.

The study by Jones and colleagues tested something similar with professionals. Four emergency specialists ranked six indicators in two ways, by general impression and with the 23-attribute tool. The orders came out different [@jones2014]. That is too few people to generalise from, and the abstract does not say which order worked better afterwards. What you can take from it is modest: a general impression and an examination by parts are different instruments, and a team that uses only the first never finds out that it would disagree with itself.

## Three shortcuts that lead to the wrong indicator
**The number already exists.** Ziad Obermeyer and colleagues noted that the cost of care is well measured and sits ready in insurance records, while health is hard to sum up in one variable [@obermeyer2019, p. 451]. The shortcut is to swap what you want to know for what is already in the table. The full case comes later, and the swap was costly for people who were ill.

**The number is large.** Nine thousand impresses more than 50%. Counts that only grow have a dangerous advantage: they never bring bad news.

**The number is what others use.** Jannuzzi asks that the choice come from a critical assessment of the properties, and not from the tradition of use [@jannuzzi2005, p. 143]. Copying from another town solves the comparison and may miss the goal. Gustavo Thiel, in the dissertation that built a set of indicators for street lighting in the Brazilian city of Joinville, compared his with 16 found in the literature. Thirteen had a close relative in the city's model. Three were left out, among them the one on the growth of local shops, because they were not considered essential there [@thiel2017, p. 90-91]. The author warns that the finished model should not be copied by another town: each one has to walk the path again [@thiel2017, p. 94].

## The prediction worth practising
Before you adopt a number, write one sentence: "if it goes up 10% next month, I will ____; if it goes down 10%, I will ____". Four results appear.

- **Both gaps stay empty.** It is not an indicator for you.
- **Both have the same action.** The number decides nothing, because you have already decided.
- **Only one has an action.** It works as an alarm. Write down the limit that sets it off.
- **Two different actions.** There is a candidate. What remains is whether the number notices the change in time.

The second situation is the most common in meetings and the least discussed. The next part proves that it is worth zero, however good the data are.

# rodar
## Almost half of the high sums hide a zero
Clear Lake's team nearly approved calls this year because it added up to 7. Was that bad luck? You can count. Five criteria, each with a score of 0, 1 or 2, make 243 possible profiles.

```python rodar
from itertools import product


def count(minimum):
    high = [p for p in product((0, 1, 2), repeat=5) if sum(p) >= minimum]
    with_zero = [p for p in high if 0 in p]
    return len(high), len(with_zero)


for minimum in (6, 7, 8, 9):
    total, bad = count(minimum)
    print(f"sum >= {minimum}: {total} profiles, {bad} with some zero")
```

With a cut-off of 7, 51 profiles pass, and 25 of them carry a zero. Raising the cut-off to 8 leaves 5. For the sum alone to rule out zeros, you have to demand 9 out of 10. And then the rule starts to block "repairs in 48 hours", which has 8 and no zero.

```svg alt="Bars by cut-off score. Sum of 6 or more: 31 profiles with no zero and 65 with one. Sum 7: 26 and 25. Sum 8: 16 and 5. Sum 9: 6 and none" legenda="The dashed part shows profiles the sum approves in spite of a zero. It disappears only at 9 out of 10, and by then almost nothing passes."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Profiles that pass at each cut-off score</text><text x="84" y="67" font-size="15" fill="#a9b7c6" text-anchor="end">sum ≥ 6</text><rect x="94.0" y="46.0" width="83.7" height="30.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="135.85" y="67" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">31</text><rect x="179.7" y="46.0" width="175.5" height="30.0" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="267.45" y="67" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">65</text><text x="84" y="109" font-size="15" fill="#a9b7c6" text-anchor="end">sum ≥ 7</text><rect x="94.0" y="88.0" width="70.2" height="30.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="129.1" y="109" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">26</text><rect x="166.2" y="88.0" width="67.5" height="30.0" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="199.95" y="109" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">25</text><text x="84" y="151" font-size="15" fill="#a9b7c6" text-anchor="end">sum ≥ 8</text><rect x="94.0" y="130.0" width="43.2" height="30.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="115.6" y="151" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">16</text><rect x="139.2" y="130.0" width="13.5" height="30.0" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="164.7" y="151" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">5</text><text x="84" y="193" font-size="15" fill="#a9b7c6" text-anchor="end">sum ≥ 9</text><rect x="94.0" y="172.0" width="16.2" height="30.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="122.2" y="193" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">6</text><rect x="60.0" y="226.0" width="22.0" height="16.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="90" y="240" font-size="15" fill="#e6edf3" text-anchor="start">no zero</text><rect x="220.0" y="226.0" width="22.0" height="16.0" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="250" y="240" font-size="15" fill="#e6edf3" text-anchor="start">some zero</text></svg>
```

This does not mean that half of real indicators have a hidden zero. The 243 profiles are not equally likely in life. The count shows a property of the rule: the sum and the veto answer different questions, and no cut-off turns one into the other.

## The value of a number is what it changes in the decision
Why does the zero deserve a veto? There is a theory for that, the theory of the **value of information**. It compares two situations: deciding without the data and deciding with them. The difference between the expected results is what the data are worth. In health care, the international society for health economics has published good-practice guidance for this calculation, which sets the value of new information against the cost of getting it [@rothery2020].

An invented example for Clear Lake. In any given week, there is a 20% chance that the team's route is stuck. If it is and nobody touches it, the town loses 100 nights of dark street. Redoing the route costs the equivalent of 20 nights, because it takes people away from repairs, and avoids 60 of the 100.

- **Never redo it.** Expected loss: $0.20 \times 100 = 20$ nights.
- **Always redo it.** Expected loss: $20 + 0.20 \times 40 = 28$ nights.

With no indicator, the best choice is to leave it alone, for a loss of 20. Now bring in an indicator that flags a stuck route 80% of the time when it is stuck and gives a false alarm 10% of the time when it is not. The chance of being stuck after an alarm is $0.16 / 0.24 \approx 67\%$, and redoing is worth it. Without an alarm it drops to about 5%, and staying put is worth it. The expected loss falls to 15.2. The indicator is worth 4.8 nights a week.

The program below does the same sum and sets one thing at a time to zero.

```python rodar
def value(p, loss, avoids, cost, hits, false):
    def least(q):
        stay = q * loss
        act = cost + q * (1 - avoids) * loss
        return min(stay, act)

    alarm = p * hits + (1 - p) * false
    after = p * hits / alarm
    calm = p * (1 - hits) / (1 - alarm)
    using = alarm * least(after) + (1 - alarm) * least(calm)
    return round(least(p) - using, 1)


cases = {
    "the indicator in the example": (0.2, 100, 0.6, 20, 0.8, 0.1),
    "nobody cares about the subject": (0.2, 0, 0.6, 20, 0.8, 0.1),
    "the action avoids nothing": (0.2, 100, 0, 20, 0.8, 0.1),
    "cannot tell weeks apart": (0.2, 100, 0.6, 20, 0.5, 0.5),
    "barely tells them apart": (0.2, 100, 0.6, 20, 0.3, 0.25),
    "perfect indicator": (0.2, 100, 0.6, 20, 1, 0),
}
for name, c in cases.items():
    print(f"{name}: worth {value(*c)}")
```

Read the lines in the middle. Taking away relevance (no loss), taking away the action (nothing avoided) or taking away sensitivity (the same alarm in both situations) brings the value to zero, even if the rest stays excellent. There is no compensation. The fifth line teaches the most: the number does tell the weeks apart a little, and it is still worth zero, because the difference never gets far enough to change the decision.

```svg alt="Bars: a perfect indicator is worth 8, the example is worth 4.8 and four variations are worth zero" legenda="Each row changes one thing from the second row. Relevance, action and the power to distinguish multiply: zero in one means zero in the result."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Remove one factor and all the value goes</text><text x="200" y="66" font-size="15" fill="#e6edf3" text-anchor="end">perfect indicator</text><rect x="210.0" y="48.0" width="144.0" height="26.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="362" y="67" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">8</text><text x="200" y="108" font-size="15" fill="#e6edf3" text-anchor="end">the example</text><rect x="210.0" y="90.0" width="86.4" height="26.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="304.4" y="109" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">4.8</text><text x="200" y="150" font-size="15" fill="#e6edf3" text-anchor="end">nothing at stake</text><path d="M212 132V158" stroke="#fb8b8b" stroke-width="3"/><text x="222" y="151" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0</text><text x="200" y="192" font-size="15" fill="#e6edf3" text-anchor="end">action avoids nothing</text><path d="M212 174V200" stroke="#fb8b8b" stroke-width="3"/><text x="222" y="193" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0</text><text x="200" y="234" font-size="15" fill="#e6edf3" text-anchor="end">cannot distinguish</text><path d="M212 216V242" stroke="#fb8b8b" stroke-width="3"/><text x="222" y="235" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0</text><text x="200" y="276" font-size="15" fill="#e6edf3" text-anchor="end">barely distinguishes</text><path d="M212 258V284" stroke="#fb8b8b" stroke-width="3"/><text x="222" y="277" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0</text><text x="200" y="316" font-size="15" fill="#a9b7c6" text-anchor="middle">nights avoided per week (invented example)</text></svg>
```

::: teorema If the best action is the same for every result, the indicator is worth zero
Let $a$ be an action, $\theta$ the real situation and $C(a,\theta)$ the cost. Let $s$ be the result of the indicator. If a single action $a^*$ minimises $E[C(a,\theta) \mid s]$ for every possible result $s$, then deciding with the indicator has the same expected cost as deciding without it.
:::

::: demonstracao
The expected cost of deciding with the indicator is the average, over $s$, of the smallest conditional cost. By hypothesis, that smallest cost is always the one for $a^*$. The average over $s$ of $E[C(a^*,\theta) \mid s]$ is $E[C(a^*,\theta)]$, by the law of total expectation. It remains to see that $a^*$ is also the best action without the data. For any other action $a$, $E[C(a,\theta) \mid s] \ge E[C(a^*,\theta) \mid s]$ for every $s$; taking the average, $E[C(a,\theta)] \ge E[C(a^*,\theta)]$. The two costs are equal, and the difference is zero.
:::

The proof uses nothing but the average, so it holds for any distribution and any number of actions. It translates the second situation from the previous part, the two gaps with the same action. And it supplies the reason that the department's rule was missing: relevance, action and the power to distinguish are conditions that multiply. Zero in one, zero in the product.

"Owned" and "controllable" come in by another door. They do not appear in the formula; they appear in the premise that somebody carries out the chosen action. Without an owner, the "act" column exists on paper and never happens.

::: limite What this theory cannot see
The value here is the value for **deciding**. Numbers also serve to give an account, to reassure, to learn slowly and to recognise work. The 9,000 calls are worth zero in Monday's decision and may be worth a lot in a public hearing. The mistake is to demand one use with the argument for the other.
:::

## When the signal is small inside the number
There is a way for relevance to mislead even experts: what matters is inside the number, and takes up little room there.

Hospital mortality looks like the most relevant indicator a hospital could have. Alan Girling and colleagues, in England and the United States, asked the next question: how much of the variation between hospitals comes from **preventable** deaths? They started from published estimates. Six per cent of deaths would be preventable. The preventable rate varies by 40% around its mean between hospitals, and the total rate by 20%. Adjusting for how ill the patients are explains 80% of the total variation [@girling2012].

The limit they derive can be rebuilt in one line. The part of the variance that matters is $(\xi c_V)^2$; the part left over after the adjustment is $c_M^2(1-R^2)$:

$$ Q^2 \le \frac{\xi^2 c_V^2}{c_M^2 (1-R^2)} = \frac{0.06^2 \times 0.4^2}{0.2^2 \times 0.2} = 0.072 $$

At most 8% of the variation in the indicator, by their sums, speaks about what you want to know. Suppose you investigate the hospital that is among the worst 2.5% on the indicator. The chance that it is also among the worst 2.5% for preventable deaths is no more than 9%: out of every 11 alarms, at least 10 would be false [@girling2012]. This lesson redid that step with a normal distribution in two variables and arrived at the same 9%. If preventable deaths were 15% of the total, the chance would rise to about 30%.

It is a model, and not a measurement: the parameters come from few studies, and the authors ask for more research on the preventable share. The reasoning, however, travels well. Ask of any grand indicator: **what part of its variation comes from what my team does?** General satisfaction with the town, company profit and an app's rating in the store tend to share the defect of overall mortality. The remedy suggested in the article is to go down to where the preventable part is large, such as specific conditions and smaller units [@girling2012].

## The meeting to choose, in ninety minutes
Clear Lake's meeting went well because somebody asked the awkward question. A script does not depend on Raí being in the room. The times are this lesson's suggestion.

1. **Write the decision (10 min).** "Every Monday, Raí decides the week's route." Without a sentence like that, close the meeting and come back when there is one.
2. **Say who reads it and what that person can do (10 min).** If the reader has no authority to act, the subject is a different one.
3. **Gather three to five candidates (10 min).** Include one the team already uses and one proposed by the people who receive the service.
4. **Fill in the two gaps for each (15 min).** What changes if it rises, what changes if it falls.
5. **Scores apart, then together (15 min).** Each person scores alone. The disagreements are the best subject of the meeting.
6. **Look for the zeros (5 min).** Whatever has a zero leaves or is rewritten.
7. **Test with old data (15 min).** Work out the number for the last eight weeks. In which of them would you have acted? Would it have been a good thing?
8. **Write the record sheet and the date of the next review (10 min).** The model is in the next part.

If there is time for only one step, do the seventh. It is the only one in which reality gets a vote.

# linhas
## The record sheet filled in, field by field
The first pass asked for a record sheet. Here is Clear Lake's, written to the end. The fields follow the idea of Neely and colleagues, of recording purpose, source and method of calculation [@neely1997]; the format and the extra fields are this lesson's, and the data are fictional.

| Field | What Edson and Raí wrote |
|---|---|
| Name | Repairs in 48 hours |
| Decision it feeds | Choosing, every Monday, the week's route and parts |
| Who reads it and acts | Raí, with authority to change the route without asking |
| What it represents | The speed of repair; it does not represent the safety of the street |
| Who goes in | Every call about a dark lamp opened in the week before last |
| Who stays out | Repeat calls about the same post, counted once; posts on regional roads |
| Formula | Repaired within 48 hours ÷ all that went in |
| Start and end | From the resident's call until the light is on, checked by photo |
| Source | Call system; the photo comes from the team's phone |
| Frequency | Weekly, on Mondays, 8 am |
| How much it swings by itself | From 72% to 84% over the eight test weeks |
| What we do | Below 72%: review the route the same day. Two weeks in a row: review the stock |
| What to look at alongside | Repeat calls within 30 days; streets with no call this year |
| Owner | Raí. Deputy: Celina |
| Bad effect we fear | Closing the call before the light comes on |
| Review on | Three months, or sooner if the parts contract changes |

Four fields do nearly all the work and tend to be left blank: **what it does not represent**, **who stays out**, **how much it swings** and **the bad effect we fear**. The last is the tenth question from Kaner and Bond, the one on foreseeable side effects [@kaner2004, p. 6]. Writing it beforehand costs less than discovering it later.

The "start and end" field looks bureaucratic. Compare: from the **call** to the light, or from **receipt by the team** to the light? If sorting the calls takes a day, the two numbers describe different towns. The first is Joana's time. The second is Raí's time.

## From impression to score: a scale two people read alike
Line 1 of the case says that 0 is "no", 1 is "partly" and 2 is "yes". That still leaves each person with a private "partly". The scale below is this lesson's and describes what has to be on the table for each score. It has not been validated in the field.

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| Relevant | Nobody can say which outcome it follows | On the subject, with doubts about whether it represents the outcome | On the subject, and someone has explained the path to the outcome |
| Controllable | No action by the team has moved it in old data | It moves, along with outside causes | It moves, and outside causes are small or known |
| Sensitive | It changes only after the decision has passed | It changes in time and swings almost as much as the change you seek | It changes in time and above its own swing |
| Actionable | Both gaps stay empty | One gap has an action | Both have different, named actions |
| Owned | Nobody, or a committee | A person without authority, or two sharing | One person with authority and time |

With the scale, "repairs in 48 hours" drops from 2 to 1 for sensitive: the normal swing from 72% to 84% is larger than the 5 points the team wanted to notice. The sum goes from 8 to 7 and ties with calls this year. The veto still separates the two, and the next task becomes visible: gather more calls for each measurement.

Ask two people to score separately. Where they differ, correct the scale before you correct the person.

## The denominator decides more than the numerator
The first pass, under **Break it on purpose**, showed the same case at 80% and at 50%. The record sheet above settles it with one choice: only calls that have had the chance to meet or miss the 48 hours go in. What remains is to understand what happens when someone wants **today's** number, with recent calls inside.

Call $n$ the total of calls opened, $k$ those repaired on time, $f$ those repaired late, $u$ those past 48 hours and still open, and $a$ those still within the deadline and open. Then $n = k + f + u + a$.

::: teorema What you can state today is a range
The final share of repairs on time will lie between $k/n$ and $(k+a)/n$. The share worked out only among finished calls, $k/(k+f)$, is never below the one worked out among calls past their deadline, $k/(k+f+u)$, and is larger whenever $k>0$ and $u>0$.
:::

::: demonstracao
The $f$ and the $u$ have already failed, and nothing changes that. The $a$ may still succeed or not. In the worst case none does: $k/n$. In the best, all do: $(k+a)/n$. For the second part, the numerators are equal and the denominator $k+f$ is less than or equal to $k+f+u$. Dividing the same $k$ by less gives a value greater or equal, and strictly greater when $k$ and $u$ are positive.
:::

In the eight calls of the example, $k=4$, $f=1$, $u=3$ and $a=0$. The range is a single point, 50%. If two more calls arrived today, it would run from 40% to 60%. Publishing "between 40% and 60%, two still to close" is honest and fits on one line.

The second part of the theorem has an unpleasant consequence. In the wrong formula, **abandoning** an overdue call improves the result compared with repairing it. A late repair adds 1 to the denominator; leaving it open adds nothing. Nobody in Clear Lake needs bad intentions for this to work. The board silently rewards whoever leaves the oldest street for later.

## Check the source before you trust the sum
A perfect formula over a poor record gives a wrong number with a good appearance. Three questions fit on any record sheet.

1. **Does the person typing gain from the result?** If so, someone from outside checks a part of it.
2. **Is the record born of the work or filled in afterwards?** What people remember on Friday tends to be tidier than what happened.
3. **What happens to a case with no record?** Does it vanish, or appear as "no information"?

Checking does not call for an audit. It calls for a draw. If a fraction $q$ of the records is wrong and you draw $m$ of them, the chance of finding at least one error is

$$ 1 - (1-q)^m $$

With 10% of records wrong, 22 calls drawn give a 90% chance of finding at least one. With 5% wrong, you need 45. Raí rings 22 residents and asks one thing: "did the light come on, and on what day?". Two afternoons on the phone tell you whether the board deserves trust. If no error turns up, that does not prove there are none; it says that they are probably fewer than 10%.

## The 48-hour cut-off throws half of the data away
"Within 48 hours" turns a time into a yes or no. The sentence becomes clear, and that is worth a great deal on a poster. The price is seldom mentioned: 49 hours and 9 days become the same thing.

You can measure the loss. Suppose that repair times, on some convenient scale, follow a normal curve with standard deviation $\sigma$, and that all the work gets a little slower, shifting the mean $\mu$. Someone who follows the mean estimates $\mu$ with variance $\sigma^2/n$. Someone who follows the share $p$ below the cut-off has to translate the change: the share moves by $\varphi(z)/\sigma$ for each unit of $\mu$, where $z$ is the position of the cut-off and $\varphi$ the height of the curve at that point. The variance of the share is $p(1-p)/n$. Converted to the scale of $\mu$, it becomes $\sigma^2 p(1-p)/(n\,\varphi(z)^2)$. The ratio of the two variances says how much of the information is left:

$$ \text{information kept} = \frac{\varphi(z)^2}{p(1-p)} $$

| Usual share within the deadline | Information kept |
|---|---|
| 50% | 64% |
| 80% | 49% |
| 90% | 34% |
| 95% | 22% |

```svg alt="Four columns. With 50% on time, 64% of the information is left; with 80%, 49%; with 90%, 34%; with 95%, 22%" legenda="The dashed column is what the full times would tell you. The better the service, the less a yes or no can warn that it got worse."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">How much of the data survives the cut-off</text><rect x="44.0" y="46.0" width="56.0" height="150.0" rx="4" fill="#17202c" stroke="#475569" stroke-width="2" stroke-dasharray="5 4"/><rect x="44.0" y="100.0" width="56.0" height="96.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="72" y="92.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">64%</text><text x="72" y="216" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">50%</text><rect x="130.0" y="46.0" width="56.0" height="150.0" rx="4" fill="#17202c" stroke="#475569" stroke-width="2" stroke-dasharray="5 4"/><rect x="130.0" y="122.5" width="56.0" height="73.5" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="158" y="114.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">49%</text><text x="158" y="216" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">80%</text><rect x="216.0" y="46.0" width="56.0" height="150.0" rx="4" fill="#17202c" stroke="#475569" stroke-width="2" stroke-dasharray="5 4"/><rect x="216.0" y="145.0" width="56.0" height="51.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="244" y="137.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">34%</text><text x="244" y="216" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">90%</text><rect x="302.0" y="46.0" width="56.0" height="150.0" rx="4" fill="#17202c" stroke="#475569" stroke-width="2" stroke-dasharray="5 4"/><rect x="302.0" y="163.0" width="56.0" height="33.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="330" y="155.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">22%</text><text x="330" y="216" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">95%</text><text x="200" y="240" font-size="15" fill="#facc15" text-anchor="middle">share already meeting the deadline</text><text x="200" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">blue: information kept about a decline</text></svg>
```

In Clear Lake, with about 80% on time, half of the information goes. To see the same decline, the team needs twice as many calls as it would need by following the typical time. At 95%, it would need more than four times as many.

::: limite What the sum assumes
It deals with a shift of the whole curve. If the decline happens only in the tail, with some repairs going from 3 to 15 days, both the mean and the 48-hour cut-off may miss the problem, and it is better to follow the slowest cases. Repair times tend to be skewed; in that case the sum holds on the logarithmic scale, with the median in place of the mean.
:::

The practical way out uses both. The cut-off goes on the poster, because a person in the dark wants a promise. The time of the faster half and the time of the slowest 10% go to Raí's table, because he needs to see.

## One number per team may not separate teams
Edson wants the indicator for each street team, to know which does better. The question before that one is whether the number can tell them apart.

John Adams and colleagues ran the examination with doctors in Massachusetts, using records from four insurers. **Reliability**, there, is the fraction of the variation between people that comes from a real difference:

$$ r = \frac{\sigma^2_{\text{between}}}{\sigma^2_{\text{between}} + \sigma^2_{\text{error}}} $$

The results were harsh. The median reliability of the cost profile went from 0.05 in vascular surgery to 0.79 in gastroenterology. Among the people assessed, 59% had a profile below 0.70, a limit in common use. If the profile were used to separate "low cost" from "high cost", 22% would go into the wrong group [@adams2010]. The study covers a single state, with patients on commercial plans.

Bring it to Clear Lake. Suppose the teams really differ, with a standard deviation of 5 percentage points around 80%. The error of a share based on $m$ calls has variance $1600/m$, in squared points.

| Calls per team in the period | Reliability |
|---|---|
| 25 | 0.28 |
| 50 | 0.44 |
| 100 | 0.61 |
| 150 | 0.70 |
| 400 | 0.86 |

With 25 calls per team in the week, 72% of the variation in the league table is chance. The ranking changes every Monday, and people learn not to believe it. With 400 in a quarter, the comparison begins to be worth something. The right number for the week's route is the one for the whole town; for comparing teams, only the accumulated one.

Kate Walker and colleagues found the same problem when the English health service published results for individual surgeons. In some specialties each person does few operations a year, and the chance of identifying a poor result is low. The danger they point to is false reassurance: reading "nothing unusual" as "all is well". They recommend using more frequent outcomes and, when numbers are low, assessing the hospital instead of the person [@walker2013].

## Part of the choice has already been made by law
In a Brazilian public service, the meeting room does not decide everything. Law 13,460, of 2017, applies to the federal government, the states, the Federal District and the municipalities. It orders them to publish a service charter that states, for each service, the **expected maximum time** [@lei13460, art. 7]. And it orders them to assess five aspects: users' satisfaction, the quality of how people are dealt with, whether commitments and deadlines are met, the number of comments and complaints, and the measures taken to improve. The satisfaction survey happens at least once a year, or another method is used that ensures statistical significance, and the result has to be published in full [@lei13460, art. 23].

Reread the case with that in hand. If Clear Lake were a real Brazilian town, "repairs in 48 hours" would be the measure of the time promised in the charter. The satisfaction that Inês defended would be compulsory too, with one difference: the law speaks of satisfaction **with the service provided**, and not with the whole town. Her indicator was one word away from being useful. Even the number of calls appears on the list.

The team's veto still holds in its own place, which is Monday's board. The law says what has to be assessed and published; it does not say which number Raí should look at to choose the route. We checked the updated text on the website of the Chamber of Deputies on 28 December 2026. To apply the law to a real case, consult the municipality's legal office.

## The same examination in a platform team
The case of the lamps travels to technology without losing its shape. A team looks after the platform that other teams use to put programs live. The company and the candidates are fictional.

- **Number of releases per month.** If it rises, that may be frequent delivery or one fix on top of another. Both gaps stay empty: zero for actionable.
- **Satisfaction survey scores, once a year.** The subject matters, and June's decision does not wait for December: zero for sensitive.
- **Defects found per person.** This is the metric Kaner and Bond examine in detail. It punishes whoever helps colleagues and rewards the superficial find [@kaner2004, p. 9]. The zero is in validity, which the five criteria do not name.
- **Requests for an environment met with no human intervention, within an hour.** There is an action on both sides: if it falls, open the records of the requests that got stuck; if it rises, move on to the second most common kind of request. The denominator has to include whoever gave up and messaged someone they knew. It is the street that does not ring, inside the building.

The last candidate is the most defensible starting point, and its hardest piece of data is who left by the side door. Measuring a platform with more care is the subject of [aula:metricaplataforma].

## A good set is not a collection of good indicators
The first pass chooses one. In life three or four go in, and a question appears that the five criteria do not ask: together, do they cover the subject?

Laura Schang, Iris Blotenberg and Dennis Boywitt reviewed 62 studies of sets of health indicators. Their premise sums up this section: having valid indicators does not guarantee a valid set. A set fails by **omission**, when a part of the subject is missing; by **excess**, when one part dominates; and by **contamination**, when something that does not belong gets in. Only 9 of the 62 studies looked after all three [@schang2021]. The authors work at the German federal institute for quality and transparency in health care, which gives them experience and also a point of view.

A ten-minute test: write on a sheet of paper the parts of the service that matter to the people who receive it. In lighting, perhaps speed, how long the repair lasts, coverage and respect when dealing with people. Put each indicator on the board into one part. Empty parts are omission. One part with five numbers is excess. An indicator with no part is contamination. Linking those parts to a larger result, with arrows and sums, is the work of [aula:arvore].

# quebre
## Case 1: the fair exception that grew larger than the rule
Every indicator of an essential service faces the same question: what do you do about the storm? The Brazilian electricity sector answered with care, and what happened next teaches more than any list of criteria.

The **DEC** is the average time, in hours, that each connected customer spent without power in a period. You multiply the length of each interruption by the number of customers it reached, add everything up and divide by the total number of customers [@tcu2026, p. 4]. Since not every interruption is the distributor's fault, the rule allows certain situations to be taken out of the sum; Brazilians call these removals **expurgos**. One of them is the interruption in an emergency, the ISE: an outside event, usually the weather, that exceeds the capacity to respond at once [@tcu2026, p. 5-6]. It is the controllability principle written into regulation.

In 2026 the technical staff of the Brazilian federal audit court examined a distributor in Rio de Janeiro whose concession was about to be renewed. One of the conditions of renewal is precisely to meet the DEC limit. The table in the opinion shows, in hours [@tcu2026, p. 10]:

| Year | Limit | Official DEC | Removed as emergency |
|---|---|---|---|
| 2020 | 10.16 | 11.24 | 3.96 |
| 2021 | 9.94 | 9.88 | 3.97 |
| 2022 | 9.63 | 9.60 | 7.27 |
| 2023 | 9.19 | 9.00 | 21.07 |
| 2024 | 9.14 | 9.13 | 15.77 |

```svg alt="Stacked columns from 2020 to 2024. The official value stays near 9 to 11 hours; the part removed for emergencies rises from 4 hours in 2020 and 2021 to 7, 21 and 16" legenda="Blue is the official indicator, right up against the red limit line since 2021. The dashed yellow was also lived through by people in the dark. Data from the audit court's opinion, rounded."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Hours without power: counted and removed</text><path d="M30 262H390" stroke="#94a3b8" stroke-width="2"/><rect x="42.0" y="187.8" width="46.0" height="74.2" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><rect x="42.0" y="159.7" width="46.0" height="26.1" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="65" y="230.90800000000002" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">11</text><text x="65" y="178.748" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">4</text><text x="65" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2020</text><path d="M35 194.9H95" stroke="#fb8b8b" stroke-width="3"/><rect x="112.0" y="196.8" width="46.0" height="65.2" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><rect x="112.0" y="168.6" width="46.0" height="26.2" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="135" y="235.39600000000002" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">10</text><text x="135" y="187.691" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">4</text><text x="135" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2021</text><path d="M105 196.4H165" stroke="#fb8b8b" stroke-width="3"/><rect x="182.0" y="198.6" width="46.0" height="63.4" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><rect x="182.0" y="148.7" width="46.0" height="48.0" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="205" y="236.32" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">10</text><text x="205" y="178.649" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">7</text><text x="205" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2022</text><path d="M175 198.4H235" stroke="#fb8b8b" stroke-width="3"/><rect x="252.0" y="202.6" width="46.0" height="59.4" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><rect x="252.0" y="61.5" width="46.0" height="139.1" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="275" y="238.3" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">9</text><text x="275" y="137.06900000000002" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">21</text><text x="275" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2023</text><path d="M245 201.3H305" stroke="#fb8b8b" stroke-width="3"/><rect x="322.0" y="201.7" width="46.0" height="60.3" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><rect x="322.0" y="95.7" width="46.0" height="104.1" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="345" y="237.871" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">9</text><text x="345" y="153.70100000000002" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">16</text><text x="345" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2024</text><path d="M315 201.7H375" stroke="#fb8b8b" stroke-width="3"/><rect x="14.0" y="296.0" width="18.0" height="14.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="38" y="309" font-size="15" fill="#e6edf3" text-anchor="start">official</text><rect x="116.0" y="296.0" width="18.0" height="14.0" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="140" y="309" font-size="15" fill="#e6edf3" text-anchor="start">removed: emergency</text><path d="M310 303H332" stroke="#fb8b8b" stroke-width="3"/><text x="338" y="309" font-size="15" fill="#e6edf3" text-anchor="start">limit</text></svg>
```

From 2021 on, the official number was always below the limit, by gaps of 0.01 to 0.19 of an hour. In the same period, what left the sum grew until it was more than double what stayed in it, in 2023. According to the opinion, customers spent on average almost 25 hours without power in 2024, against about 9 in the indicator [@tcu2026, p. 11]. Adding the critical days as well, the columns of the table give 25.8.

Three details weigh on the reading. The distributor itself calculates and declares the indicator, removals included [@tcu2026, p. 4, 11]. The regulator's inspection of January 2022 to March 2023 concluded that part of the removals did not meet the rule, and a later analysis accepted some of the company's arguments [@tcu2026, p. 8-9]. The company challenged the method, saying it was stricter than the written rule. And the opinion states that nobody can certify whether the indicators for 2022 to 2024 are reliable [@tcu2026, p. 14].

::: limite What is not known about this case
The document is the opinion of the technical staff, and not the court's final ruling. The administrative proceedings were still running when it was written. The rise in removals also coincides with harsher weather, and the opinion itself acknowledges that [@tcu2026, p. 11]. Nothing here allows anyone to say that there was fraud.
:::

The lesson for anyone who designs indicators does not depend on blame. "Only what we control counts" moves the dispute from the service to the border of what is controllable, and the party that declares the border is the interested one. The repair is this lesson's and has three pieces: always publish **both** numbers, with and without the exceptions; put a limit on the size of the exceptions, above which the indicator is suspended; and hand the classification to someone who does not gain from it.

In Clear Lake that becomes one line on the record sheet: "repairs in 48 hours: 78%; without discounting storms: 61%". The first part assesses the team. The second is Joana's life.

## Case 2: the accurate indicator that measured something else
In the United States, health plans and hospitals use computer programs to choose who enters a special follow-up scheme, with dedicated nurses and more appointments. Ziad Obermeyer and colleagues had access to one of them, in wide use, with data on 43,539 white patients and 6,079 Black patients from a large teaching hospital [@obermeyer2019, p. 447-448].

The program was good at predicting what it promised to predict: the **cost** of care in the following year. On that test there was no distortion between the groups [@obermeyer2019, p. 449-450]. The problem appeared on looking at **health**. At the same risk score, Black patients were more ill. At the cut-off for automatic entry they had 4.8 chronic conditions on average, against 3.8 for white patients [@obermeyer2019, p. 448]. The explanation lies halfway along: for the same burden of illness, less was spent on Black patients, about 1,800 dollars a year, because of barriers to access and the way they are treated [@obermeyer2019, p. 450]. With the gap corrected, the share of Black patients selected would rise from 17.7% to 46.5% [@obermeyer2019, p. 449].

Put it through the five criteria. Relevant? The subject is. Sensitive, actionable, owned? Yes to all. The defect does not appear in any of the five, because it is one of **validity**: cost in place of need. The authors call it label choice bias and they tested the swap. In the highest-risk group, 14.1% were Black when the program predicted cost and 26.7% when it predicted chronic conditions, although the predictions closely resembled each other [@obermeyer2019, p. 451-452].

There were people along the way. Doctors saw the cases above a certain point and could decide otherwise. They corrected a small part of the distortion, much less than changing what was predicted would have done [@obermeyer2019, p. 452]. Anyone who counts on readers' good sense to repair a bad indicator is counting on little.

The question that stays for the record sheet: **is there a group for whom this number is systematically lower for the same need?** If there is, the indicator hands out money against that group, with a fine statistical appearance.

## Case 3: the street that does not ring
Go back to the street with no call, from the part called **Imagine**. Constantine Kontokosta and Boyeong Hong compared, in Kansas City, the complaints received on the council's telephone line with an inspection of the real state of the streets. They used more than 21,000 responses to a satisfaction survey and the assessment of almost 30,000 stretches of street [@kontokosta2021, p. 2].

They divided the city into squares of 500 metres and worked out how many complaints the state of the road surface would lead you to expect. In 407 squares fewer arrived than expected; in 583, more. Those that complained less had worse streets: an average score of 48, against 68, on a scale from 0 to 100 [@kontokosta2021, p. 6]. They had a median income of 35,626 dollars, against 76,768, and many more Black residents [@kontokosta2021, p. 7].

Now the part that touches our indicator. Between the complaint and the repair of the pothole, the median time was **the same** in both groups: 4 days [@kontokosta2021, p. 7-8]. A board showing "repairs within 4 days" would show a fair city. The inequality sat before the first record, in who did not ring.

"Repairs in 48 hours" has the same blind spot. That is why Clear Lake's record sheet gained, on the line "what to look at alongside", the streets with no call this year. Silence may be a good street or people who gave up. Only a round of visits can tell, and a round by sample, in twenty streets drawn at random, fits into an afternoon.

::: limite Another city, another service
The study covers one city in the United States and deals with road surfaces. The count of expected complaints depends on the authors' assumptions about how the state of a street becomes a phone call. In this search we did not find an equivalent study of lighting in a Brazilian town.
:::

## Case 4: the high sum that paid for what mattered little
Talita do Nascimento examined, in a master's dissertation at Fundação Getulio Vargas, 20 public-private partnership contracts for street lighting overseen by the state of São Paulo's court of accounts. There were 335 indicators. Each one was scored on four dimensions: measurability, verifiability, relevance to the quality of the service and link to payment [@nascimento2026].

The aggregate average was 10.32 points out of 12, and 16 of the 20 contracts fell in the highest band. By the sum, a success. Looked at by dimension, the weakness was concentrated in **relevance**. Sixty-four indicators of low relevance moved the company's payment. Thirty-two of high relevance had an incomplete link to payment, or none [@nascimento2026].

It is Edson's case at life size, and with money in it. Measuring well and checking well made up, in the sum, for the lack of importance. The author warns that she analysed the documents, and not the service delivered, and that her instrument still needs validating. We read the abstract, and not the whole dissertation; the details of each contract are for whoever opens the original.

## Controllability settles less than it promises
If assessing only what is controllable were as fair as it looks, that should show in the people assessed. Two Brazilian studies went to look.

Ilse Beuren and colleagues heard from 63 people in management posts, from companies on a list of the best to work for. Use of the principle did not directly raise performance or the general sense of fairness. The only link confirmed was with **fairness of the process**, that is, with the way the assessment is conducted [@beuren2015]. Thais Roth and colleagues applied the questionnaire from a German study in a producers' cooperative and analysed 50 responses. The principle had no relevant impact on performance. What went along with worse performance was not knowing quite what one's own role is [@roth2014, p. 2, 9].

These are small samples, with each person's opinion of themselves, and the second model explained little of what it observed [@roth2014, p. 12]. They do not overturn the principle. They suggest where to put the effort: explaining how the sum is done and making clear who answers for what may yield more than arguing over each storm.

## Measuring costs, and somebody pays with their own time
Christopher Ittner and David Larcker, from Wharton, tell the story of a bank that began to assess branch managers with several measures. The time spent by area directors went from less than one day to six days a quarter. They also tell of an energy company, winner of a quality prize, that ended up cutting indicators, because people felt that preparing and presenting numbers was taking the place of serving customers [@ittner2000]. These are examples chosen by the authors, with no comparison group. They give a name to a risk: **measurement disintegration**, when there are so many numbers that none gives direction.

Put the cost into the value of information. If collecting Clear Lake's indicator takes from the team the equivalent of 5 street nights a week, it is worth 4.8 and costs 5. It is better not to measure, or to measure in a cheaper way.

## One number with two masters
Indicators have uses that get in each other's way. In the survey by Barbazza and colleagues, the same kind of measure lets a person improve their own practice, management compare units, an insurer pay for performance and the public choose where to be treated [@barbazza2021]. Someone who uses it to learn wants to see the error early. Someone who is judged by it wants the error not to appear.

Kaner and Bond bring the same tension to software: an imprecise measure, shared among colleagues in order to learn, can be valuable; used to assess people, it demands far more validation [@kaner2004, p. 4-5].

This lesson's suggestion is to write **one** use on the record sheet, and to treat any new use as the adoption of a new indicator, with another meeting. Six months later, Clear Lake heard a proposal to pay a bonus on the 48-hour number. Under the record sheet, that reopens everything: who checks the photo, what to do about the storm, how many calls per team. The number is the same; the decision is not.

## Who loses when the choice is good
Even an indicator that passes all five criteria hands out power. Four questions help you see where it goes.

- **Who was not in the room?** In Schang's review, 48% of the studies involved the people who provide the service and 39%, patients [@schang2021]. In Clear Lake, Joana was not invited.
- **What work stops counting?** The team that teaches neighbours to report loose wires repairs nothing in 48 hours. Kaner and Bond saw the equivalent in software: counting defects per person punishes whoever helps colleagues and whoever looks for difficult problems [@kaner2004, p. 9].
- **Does the number follow the service or watch the person?** The time on the photo of the repair also says where Raí was. Data collected for the route can turn into a time sheet. If nobody wants that, write on the record sheet that the use is forbidden.
- **Who can change the indicator?** If only the people assessed notice that it has gone bad, and only the assessors can replace it, it will last too long.

## Where this lesson's five criteria break
It would be odd to demand validation from others and spare our own tool.

- The scores from 0 to 2 are an order, and not a quantity. Adding them is already a liberty.
- The veto of the zero depends on two people giving a zero for the same reason. Without a written definition, the veto becomes a weapon: whoever dislikes the indicator finds a zero.
- The criteria look at one indicator alone and do not see repetition between several.
- We do not know of a study showing that teams that use these five decide better. Their justification is the argument from the value of information, and not a field trial.
- Some zeros are good signs. An indicator that nobody controls today may show that the team lacks power. The right thing may be to change the power, and keep the number.

# agora
## Exercises, from first contact to a qualifying exam

::: exercicio 1. The two gaps
A health centre follows "number of appointments in the month". Fill in: "if it goes up 10%, I will ____; if it goes down 10%, I will ____". Then rewrite the indicator so that the gaps have different actions.
:::

::: solucao
With the original number, the manager hesitates: a rise may be better access or an epidemic; a fall may be holidays, a missing doctor or a healthier neighbourhood. One possible rewrite is "out of every 100 people who asked for a non-urgent appointment, how many were seen within seven days, counting those who gave up". If it falls, open extra hours the following week. If it rises, give part of the hours to home visits. The rewrite swapped volume for a promise kept and put those who gave up in the denominator. Other answers serve, as long as the two actions are different and within reach of whoever reads the number.
:::

::: exercicio 2. Today's range
There are 40 calls opened. Twenty-two were repaired on time and 6 late. Five are past 48 hours and still open. Seven are still within the deadline. Work out: the share among finished calls, the share among calls past their deadline and the range of the final share.
:::

::: solucao
Among finished calls: $22/(22+6) = 78.6\%$. Among those past the deadline: $22/(22+6+5) = 66.7\%$. The final share lies between $22/40 = 55\%$ and $(22+7)/40 = 72.5\%$. Notice that the first number is **outside** the possible range: not even the best ending reaches 78.6%. That is the quickest way to show someone that the formula with finished calls is wrong.
:::

::: exercicio 3. The indicator that gains value when acting gets cheap
In the route example, the cost of redoing falls from 20 to 10 nights. The rest stays the same. What is the best decision with no indicator? How much is the indicator worth now?
:::

::: solucao
Never redoing still costs 20. Always redoing costs $10 + 0.20 \times 40 = 18$. With no indicator, the best choice is now to redo always. With it: after an alarm (24% of weeks), the chance of a stuck route is 66.7%, and redoing costs $10 + 0.667 \times 40 \approx 36.7$; without an alarm (76%), the chance is 5.26%, and staying put costs 5.26. The average is $0.24 \times 36.67 + 0.76 \times 5.26 = 12.8$. The indicator is worth $18 - 12.8 = 5.2$ nights, a little more than the 4.8 of before. If acting cost almost nothing, the value would fall, because you would always act. The indicator yields most when the decision is in doubt.
:::

::: exercicio 4. The veto does not depend on the scale; the sum does
Replace the scores 0, 1, 2 with 0, 1, 3, keeping the order. Show that the veto of the zero approves exactly the same indicators and that the sum can reverse the order of two of them.
:::

::: solucao
The veto asks whether there is any zero. The swap takes 0 to 0 and takes 1 and 2 to positive values. So a profile has a zero after the swap if, and only if, it had one before, and the approved set is the same. That holds for any swap that preserves the zero and keeps the rest positive.

For the sum, compare $A = (1,1,1,1,1)$ and $B = (2,2,0,0,0)$. With 0, 1, 2: $A$ adds up to 5 and $B$ to 4. With 0, 1, 3: $A$ adds up to 5 and $B$ to 6. The order reversed. Since the scores are an order, and nobody can prove that "yes" is worth twice as much as "partly", the sum carries a decision that nobody took.
:::

::: exercicio 5. How many calls to compare teams
In the reliability sum, the error variance is $1600/m$. Find the smallest $m$ that reaches 0.70 when the teams differ with a standard deviation of 5 points, and when they differ with one of 3 points. Interpret.
:::

::: solucao
From $r = s^2/(s^2 + 1600/m)$ you get $m = 1600\,r / (s^2 (1-r))$. With $s=5$: $1120/7.5 = 149.3$, so 150 calls. With $s=3$: $1120/2.7 = 414.8$, so 415. The more alike the teams, the more data you need to separate them. There is an irony in that: if the training works and all of them improve together, the indicator loses its ability to compare them. Adams and colleagues make the same remark about cost profiles [@adams2010].
:::

::: exercicio 6. How much signal a grand indicator needs
With Girling's parameters, what fraction of deaths would have to be preventable for half of the variation in the indicator to come from what you want to measure?
:::

::: solucao
Set $Q^2 = 0.5$ in the formula: $\xi = \sqrt{0.5 \times 0.04 \times 0.2}/0.4 = \sqrt{0.004}/0.4 \approx 0.158$. Almost 16% of deaths, against the estimate of 6%. The formula gives an **upper** limit for $Q^2$; so 16% is the minimum needed, and not a guarantee.
:::

::: exercicio 7. The draw that found nothing
A team drew 30 records and found no error. The head concludes: "our data are perfect". What is the largest share of errors that would still be compatible with this result at least 5% of the time?
:::

::: solucao
The chance of finding no error in 30 draws is $(1-q)^{30}$. Look for the $q$ at which it equals 0.05: $1-q = 0.05^{1/30} \approx 0.905$, so $q \approx 9.5\%$. Up to almost 10% of the records may be wrong, and a draw like that would still come out clean one time in twenty. There is a shortcut you can do in your head: with zero errors in $m$ draws, the ceiling is close to $3/m$, here 10%. It comes from $\ln 0.05 \approx -3$. The honest sentence for the head is "if there are errors, they are probably fewer than one in ten".
:::

## Qualifying case: the platform everyone approves of and three teams left
**The case is fictional.** Banco Alameda has a platform team that serves 12 teams. The board wants an indicator to decide, each quarter, where that team should work. These data arrive.

| Data | Last quarter | Quarter before |
|---|---|---|
| A. Environments created with no human intervention | 91% | 84% |
| B. Time from request to environment ready, median | 6 hours | 7 hours |
| B2. The same time, in the slowest 10% | 9 days | 4 days |
| C. Satisfaction from 0 to 5 | 4.3 (22% answered) | 4.1 (35% answered) |
| D. Help requests opened | 120 | 200 |
| E. Teams that asked for at least one environment | 9 | 12 |

The head of the platform team defends A. The finance director prefers D, because it fell by 40%. The lead of one of the three teams that disappeared says, in private, that she built her own solution.

Write a recommendation of up to two pages: which indicator to adopt, with what formula, what to look at alongside, what to refuse and what you need to find out before you commit.

::: solucao
**What the data say and what they keep quiet.** Three teams left the sum. A, B, C and D are worked out over those who stayed. If the teams with the difficult requests were the ones that left, A rises, D falls and C improves without anything having improved. It is the same mechanism as the old call that stays open. B2 tells another story: the slow cases got worse, from 4 to 9 days. Satisfaction rose while the response rate fell from 35% to 22%; nobody knows who stopped answering.

**One defensible recommendation.** Adopt "of the environments the 12 teams needed, how many were ready through the platform within one day". The denominator includes those built outside it, which means asking the 12 teams every month, in five minutes. The actions: if it falls, open the cases left out and tackle the most common kind; if it rises, extend to the next kind of request. Look alongside at B2 and the number of active teams. Refuse D on its own, because fewer help requests may be people giving up.

**Another defensible recommendation.** Adopt no indicator this quarter. First, talk to the three teams that left. With three cases, a week of conversation tells you more than any series. Set the choice for 30 days later, with the reasons in hand. This answer is strong if it says what it will do with each result of the conversations.

**A weak answer.** Choosing A because it rose, or building a weighted average of A to E. The average would hide that E fell.

**Marking criteria (10 points).**
- Notices that four of the numbers depend on who stayed (3).
- Writes the decision, who decides and the formula with its denominator (2).
- Deals with the contradiction between B and B2 (1) and the fall in the response rate for C (1).
- Says what is still unknown and how to find out, without exposing the lead who spoke in private (2).
- Foresees a bad effect of the indicator itself (1).
:::

## A research project that fits into one semester
**Question.** Do teams that choose indicators with a veto for the zero choose differently from those that use a sum, and are the indicators chosen used more three months later?

**Method.** Gather 20 to 30 teams from similar services, for example departments of towns of the same size. Draw the rule at random. All receive the same material and the same five criteria; only the way of combining the scores changes. Record the choice. After three months, read the minutes and count the decisions that cite the indicator.

**Data.** The list of candidates, the individual scores, the choice and the minutes. Two people classify the minutes without knowing each team's rule.

**Threats to validity.** With 30 teams, only a large difference shows; treat it as a pilot and publish the interval. Teams may talk to each other. A mention in the minutes is not the same as deciding better. Those who agree to take part may already like indicators. Agree with each department that the results will not be used to assess people.

# lembrar
## Where serious people still disagree
**Statistical rigour or use?** Barbazza and colleagues ask for a better balance between statistical merit and fit to purpose, because an indicator that is perfect on paper may help nobody decide [@barbazza2021]. Girling and colleagues show the opposite risk: an indicator that everyone understands and uses, and that accuses the wrong hospital in ten out of every eleven alarms [@girling2012]. The two positions fit together once you look at the consequence of the error. For changing a route, a bad signal costs a morning. For punishing a hospital, it costs a reputation. Kaner and Bond were already saying that the more there is at stake, the more validation matters [@kaner2004, p. 4-5].

**Few or enough?** A board with a single number forces a choice. Schang and colleagues point out that cutting indicators for the sake of brevity can remove parts of the subject and weaken the conclusion [@schang2021]. One path is to separate the functions: one number per decision, and a larger set, reviewed calmly, per subject.

**Standard or made to measure?** An indicator that is the same for all allows comparison. An indicator made with the person who decides, like the one in Joinville, is understood and accepted, and its author warns that it does not travel [@thiel2017, p. 94]. The choice depends on whether there is a decision that needs the comparison.

## Open questions and how to tackle them
::: aberto What makes an indicator used, and not merely approved?
Barbazza and colleagues ask for their list of considerations to be tested in concrete situations, because it came from literature and interviews [@barbazza2021]. **Possible method:** follow indicators from adoption and record when a decision cites them. **Data:** minutes and decision records. **Threat:** decisions taken for another reason and justified with the number afterwards.
:::

::: aberto How does the purpose change what the set should cover?
Schang and colleagues leave the question: should measuring to give an account and measuring to improve lead to different sets? [@schang2021] **Method:** ask comparable groups to build a set for each end, from the same list. **Threat:** people may repeat what they already know.
:::

::: aberto What part of the result is preventable?
Girling and colleagues depend on a number that almost nobody has measured, the share of deaths that the right care would have prevented [@girling2012]. The equivalent exists in any service: how many of the slow calls could the team have shortened? **Method:** a review of a sample of cases by two people, separately. **Threat:** judging after knowing the ending.
:::

::: aberto Fair exception or back door?
The energy case leaves a question of rule design: what kind of exception recognises the storm without rewarding whoever declares it? **Method:** compare distributors before and after a change in the rule. **Data:** the regulator's public series, with and without the removals. **Threat:** years of different weather and companies that prepare for the change.
:::

## What would change my mind
The veto rule would fall, for this lesson, in the face of a study with teams assigned at random in which the sum led to better decisions. It is already weak in one known case: when all the candidates have a zero and the decision cannot wait. Then you adopt the least bad, with the zero written beside it and a date to resolve it.

The distrust of comparisons between teams would shrink if services had high volumes and large differences. The reliability sum says when.

## How to tell the choice to whoever defended the other number
Edson changed his mind because the conversation preserved what he wanted to show: the team's work. A choice of indicator that humiliates someone is back on the table within two months. This is a model message, using the fictional case:

"We have decided to use repairs in 48 hours on Monday's board, because it changes the week's route. Calls this year shows the size of the work and will open the annual report. It stayed off the board for one reason: we could not find what to do when it rises. If anyone finds it, it comes back. The new number has a defect we know about: it does not see the street that does not ring. Raí answers for it, and we will review the choice in three months."

Notice the parts: the decision the number feeds, a dignified place for the number refused, the reason, the condition for its return, the defect of the one chosen, the name and the date. Saying the defect out loud shows the person who lost that the winner was examined too. That is this lesson's opinion, with no study behind it.

## For Monday morning
Take **one** indicator that your team already looks at every week and spend half an hour with it.

1. Write the decision it feeds. If there is none, ask who would miss it if it vanished.
2. Fill in the two gaps, for the rise and for the fall.
3. Look for the five zeros.
4. Read the denominator aloud. Who is not there?
5. If there are exceptions, ask for the number with them and without them, side by side.
6. Write the bad effect it may provoke.
7. Set the review date and say who may propose its removal.

Do not use this script when the matter is legal or contractual and the indicator is compulsory: follow the rule, record the defect and look for whoever can change it. Do not use it to assess a person. And, if the team has three customers, talk to all three. Ending what no longer serves, with a rule agreed beforehand, is the subject of [aula:matar].
