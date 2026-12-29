# ideia
## The counter measures one thing, and the question was another
In the first pass, Edson's sheet said that Nina was down 40%. The sum was right. The mistake was to take a count of tasks as the answer to "how much does Nina contribute?". These are questions on different steps of a ladder.

| Step | What you see | At the insurer | Who notices first |
|---|---|---|---|
| **Activity** | What the person did with their hands | Lines written, commits, messages | The system |
| **Output** | What was finished | Tasks closed | The team's board |
| **Effect** | What changed for someone | A claim paid in 1 day, not in 3 | Those who use it |
| **Effect on others** | What colleagues became able to do | Leila does in 4 hours what took her 6 | Leila herself |

The lower the step, the cheaper it is to count and the further it is from what matters. The last step is what Edson's sheet does not have.

::: definicao Productivity, in this lesson
A result that somebody values, divided by what was spent to obtain it. The denominator, hours or money, is usually known. The difficulty lives in the **numerator**: in knowledge work, the result rarely comes in equal units, and rarely belongs to one person alone.
:::

The two difficulties are distinct, and each knocks the count down from one side. If the units are not equal, adding tasks is adding eggs to elephants. Emerson Murphy-Hill and colleagues, in a paper by researchers at Google and other companies, give the example in both directions: a productive person may fix a hard-to-find fault in one line, and an unproductive one may inflate the lines at will [@murphyhill2021, p. 2]. If the result belongs to several people, the sum gets worse: it still has to say **how much of it is whose**. This lesson deals mostly with the second, because it is less well known and no better counter will solve it.

## Three ways to answer "how much is Nina's?"
Go back to the week with 12 hours of help. The team delivered 25.5. There are at least three defensible ways of stating Nina's part.

**By the counter.** Nina closed 3 tasks. Each colleague closed 7.5.

**By the gap she would leave.** If Nina were not there, the three colleagues would go back to 5 each, and the team would deliver 15. With her, 25.5. The difference is 10.5.

**By the average over orders of arrival.** Imagine the team forming one person at a time, in every possible order, and note how much each arrival adds. The average of those sums is the **Shapley value**, from game theory. For Nina it is 7.25, and for each colleague, 6.08. The program that checks this is further on.

```svg alt="Three pairs of bars. By the counter, Nina 3 and each colleague 7.5. By the average of orders, Nina 7.25 and each colleague 6.08. By the gap left, Nina 10.5 and each colleague 7.5" legenda="The yellow bar is Nina; the blue one, each colleague. She falls behind only under the first question, and it is the only one the board answers."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">by the counter</text><text x="388" y="24" font-size="15" fill="#a9b7c6" text-anchor="end">how many tasks did she close?</text><rect x="100" y="32" width="66" height="22" rx="4" fill="#facc15"/><rect x="100" y="58" width="165" height="22" rx="4" fill="#6aaeff"/><text x="92" y="49" font-size="15" fill="#facc15" text-anchor="end">Nina</text><text x="92" y="75" font-size="15" fill="#6aaeff" text-anchor="end">colleague</text><text x="174" y="49" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">3</text><text x="273.0" y="75" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">7.5</text><text x="12" y="112" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">by the average of orders</text><text x="388" y="112" font-size="15" fill="#a9b7c6" text-anchor="end">what does each arrival add?</text><rect x="100" y="120" width="160" height="22" rx="4" fill="#facc15"/><rect x="100" y="146" width="134" height="22" rx="4" fill="#6aaeff"/><text x="92" y="137" font-size="15" fill="#facc15" text-anchor="end">Nina</text><text x="92" y="163" font-size="15" fill="#6aaeff" text-anchor="end">colleague</text><text x="267.5" y="137" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">7.25</text><text x="241.76" y="163" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">6.08</text><text x="12" y="200" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">by the gap left</text><text x="388" y="200" font-size="15" fill="#a9b7c6" text-anchor="end">how much is lost if she leaves?</text><rect x="100" y="208" width="231" height="22" rx="4" fill="#facc15"/><rect x="100" y="234" width="165" height="22" rx="4" fill="#6aaeff"/><text x="92" y="225" font-size="15" fill="#facc15" text-anchor="end">Nina</text><text x="92" y="251" font-size="15" fill="#6aaeff" text-anchor="end">colleague</text><text x="339.0" y="225" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">10.5</text><text x="273.0" y="251" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">7.5</text><text x="200" y="290" font-size="15" fill="#a9b7c6" text-anchor="middle">the same week, three questions</text></svg>
```

The three numbers use the same week and put Nina in opposite places: last by the counter, first by the other two. None is wrong as a sum. They answer different questions, and the counter's, "how many tasks passed under her name?", is the only one nobody had asked.

Notice something uncomfortable. If we add up the gap each person would leave, the total exceeds what the team delivered: Nina's 10.5 plus 7.5 for each colleague makes 33, and the team did 25.5. When people help one another, the parts "add up" to more than the whole. The sentence "she is responsible for 40% of the delivery" has, in this case, no single meaning.

## Counting lines was once reasonable, and the criticism is almost as old
Counting lines was not born of bad management. When programming meant filling in cards, with little variety of language, the line was an approximation of size, as the page is for a translator. The trouble began when a measure of the **program** became a measure of the **person**.

On 2 December 1988, in Austin, Edsger Dijkstra wrote that measuring programmers' productivity in lines per month is a costly unit, because it encourages insipid code. And he went further: if lines are to be counted, let them be counted as **lines spent**, not produced. Custom books them on the wrong side of the ledger [@dijkstra1988]. The image comes from accounting and is exact. Every line will have to be read, tested and maintained by somebody. It is a cost.

A story from 1982 shows the same idea at work. Andy Hertzfeld, who worked at Apple, tells how the managers of the Lisa project began to ask, every Friday, for a form with the lines each person had written that week. Bill Atkinson had recently rewritten the calculation of regions in the graphics library: it had become almost six times faster and some two thousand lines shorter. In the box for lines, he wrote **−2000**. A few weeks later, they stopped asking him to fill it in [@hertzfeld1982]. It is a recollection told by a colleague, not a study. It stands as the flesh-and-blood version of Nina's last place in the ranking.

## What stays with the neighbouring lessons
The general rule about measures that become targets, with the proofs, belongs to [aula:goodhart]. What to measure in its place, at team level, is in [aula:metricaspessoas]. How to assess people with evidence is the subject of [aula:expectativa], [aula:viesavaliar] and [aula:calibrar], and how each person can show their own effect, of [aula:impacto]. Numbers that impress and decide nothing are in [aula:vaidade]. This lesson keeps one question only: **what happens when work done together is counted per person?**

# imagine
## The scoreboard is right about the goal and misleading about the season
**Where it is right.** The goal is a fact, and somebody kicked the ball. The individual counter does not lie either: Nina closed three tasks. The unfairness appears when the last touch comes to stand for the ball's whole path. The analogy also shows why a prize for shots spoils the game. The long shot is good for the shot counter and bad for the team, and whoever is on the pitch knows it while kicking.

**Where it misleads.** Football has rules that the office lacks. Everyone sees the whole match, the teams are the same size, the result is out in ninety minutes. In a systems team, the tackle may have happened eight months ago, in a review nobody remembers. And in football the opponent is on the other side. An internal ranking puts the opponent **inside** your own team.

**What it hides.** Sport has already tried to solve this with more data. Peter Arcidiacono, Josh Kinsler and Joseph Price used professional basketball, where almost everything is recorded and the groups on court change all the time, and estimated that making the game easier for others plays an important part in a team's production. Even there, pay followed mostly a player's own production, with little weight given to that effect on colleagues [@arcidiacono2017]. If those with cameras, statistics and millions at stake still pay for the last touch, Edson's sheet is in plentiful company.

# preveja
## Those who lead think they already know what the counter will say
Edson looked at the sheet and predicted tiredness or a job offer. He predicted calmly and got it wrong. Such surprise is common among people who lead at close range too.

In the computing department of the Federal University of Rio Grande do Norte, in Brazil, four project leaders had to set, every month, an individual bonus for the people who programmed. Jalerson Lima, Christoph Treude, Fernando Figueira Filho and Uirá Kulesza calculated five measures for 48 people over twelve weeks and showed the numbers to seven leaders. Two of them could not explain why someone in their own team appeared with so many lines [@lima2015, p. 2]. Another asked why the same person writes a thousand lines in one week and sixty-four in the next. The number answered neither. It **opened** the question, and that may be its best use.

## Writing a lot and feeling productive barely go together
A common prediction among people who program: "on the days when I produce more code, I am more productive". At Google, Murphy-Hill and colleagues crossed 3,344 answers about how often a person feels highly productive with two counts: lines changed and changes accepted. Both moved with the feeling, and changes more than lines. But they explained **less than 3%** of the variation [@murphyhill2021, p. 4].

The other 97% is neither a mystery nor pure error. When the same group asked, in three companies, what is most associated with feeling productive, the top places went to enthusiasm for the job, colleagues' support for new ideas and useful feedback on one's own performance [@murphyhill2021, p. 1]. A feeling is not a result either, and the next section shows how far apart the two can be.

## Even those who do the work misjudge their own speed
In the first half of 2025, the METR institute randomised 246 real tasks by 16 people with long experience of open-source projects: on some they could use artificial intelligence; on others, not. Beforehand, they predicted a 24% saving in time. After finishing, they estimated they had saved 20%. The clock showed 19% **more** [@becker2025, p. 1].

The number aged quickly, and the institute's honesty helps. In February 2026 the authors reported that a repeat of the study pointed to a gain, with intervals that included zero, and that they did not trust it, because many people now refused to work without the tool [@metr2026]. Do not use the 19% as a picture of today. What remains is something else: the distance of almost 40 points between what competent people **felt** and what the clock showed. Asking "did you produce more?" does not replace the broken counter either.

## Will whoever came first this month come first next month?
This is the prediction that holds up every ranking. Magne Jørgensen, of the Simula institute in Oslo, gathered rare data with which to test it: groups of professionals who solved **the same** programming tasks, one by one, with the time recorded. In the two sets where each person did several tasks, one with 20 people and the other with 494, he separated the variation between people from each person's variation with themselves. Between 36% and 37% lay **within** the person [@jorgensen2023, p. 11-12].

Put another way: more than a third of what looks like talent in a single task is the day, the kind of problem or the luck of having seen something similar the week before.

In ordinary work the signal is weaker. John Flournoy, Carol Lee, Maggie Wu and Catherine Hicks analysed the time between opening and closing a ticket for more than 11 thousand people in 216 organisations. They found small associations with coding days per week and with collaboration, and a large unexplained variation, both between people and within one person from month to month. Their conclusion is that a single observation says little about typical performance [@flournoy2025, p. 1-2].

If your team's monthly ranking hardly changes, be suspicious as well: it may be measuring the **kind** of task each person is given, not the person.

# rodar
## Two worlds with the same sheet
Edson's conversation ended well because Leila happened to walk into the room. Without her, would there have been any way of discovering the help by looking harder at the board? No, and that can be proved.

::: teorema The individual board does not identify the contribution
There are two situations with exactly the same counts per person in which the gap the same person would leave is different. Hence no formula that uses only those counts can calculate the contribution.
:::

::: demonstracao
**World A.** This is the insurer's case. Nina helps for 12 hours. Counts: 3 for her and 7.5 for each colleague. Without Nina, the colleagues do 5 each. The gap she leaves is $25.5 - 15 = 10.5$.

**World B.** The three colleagues have more experience and do 7.5 each with no help at all. Nina took long tasks and closed 3. Counts: 3 for her and 7.5 for each colleague. Without Nina, they stay at 7.5. The gap she leaves is $25.5 - 22.5 = 3$.

The counts are identical. A formula given the same inputs returns the same output, and the right answer is 10.5 in one world and 3 in the other. It is wrong in at least one.
:::

The result holds for any sophistication applied to the same counts: averages, weights, trends, machine learning. What is missing is not arithmetic. It is **information about what one person changes in the others**, and that exists in only two places: in those who were helped and in periods when someone was away. Leila was the missing data.

## The average over orders, checked
The Shapley value is usually presented as the fair division. It is worth seeing where it comes from and what it assumes. The function `team` says how much each group would deliver. What changes if Nina's help yields only half a task more per colleague?

```python rodar
from itertools import permutations

PEOPLE = ["Nina", "Leila", "Otto", "Rui"]


def team(group):
    colleagues = len(group - {"Nina"})
    if "Nina" not in group:
        return 5 * colleagues
    if colleagues == 0:
        return 5
    return 3 + 7.5 * colleagues


def shapley():
    total = dict.fromkeys(PEOPLE, 0)
    orders = list(permutations(PEOPLE))
    for order in orders:
        present = set()
        for person in order:
            before = team(present)
            present = present | {person}
            total[person] += team(present) - before
    return {p: round(s / len(orders), 2) for p, s in total.items()}


everyone = set(PEOPLE)
gap = {p: team(everyone) - team(everyone - {p}) for p in PEOPLE}
print("average over orders:", shapley())
print("gap each one leaves:", gap)
```

The parts in the first line add up to 25.5, give or take rounding. Those in the second add up to 33. The first divides the total with nothing left over; the second says what is lost when each person leaves, and losses of that kind need not add up to the total.

Now the warning. To use this sum for real, somebody would have to know how much **every possible group** would deliver. With four people there are 15 groups, and the insurer observed only one. With ten, there would be 1,023. The function in the program was invented, like the whole case. The Shapley value is an excellent tool for **thinking** about contribution and a terrible software promise. If a supplier says it calculates each person's fair contribution from the repository, ask where the other 1,022 groups came from.

## Otto was right: carried to the end, the assumption turns absurd
The case assumes that every 6 hours of help take 1 hour off each of the colleagues' tasks. Continue the sum that Edson stopped at 12 hours.

| Hours of help | Nina | Each colleague | Team | If a task never falls below 4 h |
|---|---|---|---|---|
| 0 | 5 | 5 | 20 | 20 |
| 6 | 4 | 6 | 22 | 22 |
| 12 | 3 | 7.5 | 25.5 | 25.5 |
| 18 | 2 | 10 | 32 | 24.5 |
| 24 | 1 | 15 | 46 | 23.5 |
| 30 | 0 | 30 | 90 | 22.5 |

In the fourth column, Nina helps all week long, each colleague finishes in 1 hour what used to take 6, and the team delivers 90. Nobody believes that. The assumption served for a few hours and was stretched until it broke. In the fifth there is a floor: the task cannot be done in under 4 hours, however good the help. The curve rises, reaches its top at 12 hours and comes down.

The 4-hour floor is as invented as the rest. What can be used is the shape. **The contribution of someone who helps has a maximum**, and it lies in the middle, not at the end. Whoever concludes from the case that Nina should do nothing but help makes Edson's mistake in reverse: one simple number is exchanged for another. In practice, the top appears when colleagues stop improving with more help, and they are the first to notice.

## "Ten times better" depends on how many people are compared
The most famous sentence about individual productivity compares the best person with the worst. That ratio has a defect that depends on no data at all: it can only grow when more people come in.

::: lema The ratio between largest and smallest never falls
Let $r(S) = \max S / \min S$ for a group $S$ of positive times. If $S \subseteq T$, then $r(S) \le r(T)$.
:::

::: demonstracao
Every time in $S$ is in $T$. So $\max S \le \max T$ and $\min S \ge \min T > 0$. Dividing the smaller numerator by the larger denominator, $\max S/\min S \le \max T/\min T$.
:::

To see the size of the effect, the program draws times from a fixed population in which the typical person in the slow half takes **twice** as long as the typical person in the fast half. That difference of two to one is what Lutz Prechelt found to be typical across dozens of experiments, as the next part tells. The people never change. Only how many are compared does.

```python rodar
import math
import random
from statistics import median

draw = random.Random(7)
SPREAD = math.log(2) / (2 * 0.6745)


def ratio(people):
    times = [draw.gauss(0, SPREAD) for _ in range(people)]
    return math.exp(max(times) - min(times))


def typical(people, repeats=400):
    return median(ratio(people) for _ in range(repeats))


for people in (2, 6, 12, 50, 200):
    print(people, "people:", round(typical(people)), "to 1")
```

With two people, the slower takes about 2 times as long as the faster. With fifty, close to 10. Anyone who wants to announce a tenfold difference only needs a full room. The same population, measured by the slow half against the fast half, gives 2 in any room.

```svg alt="Line chart. The ratio between the worst and the best person rises from under 2, with 2 people, to about 10 with 50 and 16 with 200. The ratio between halves stays at 2" legenda="The population is the same at every point. The solid line changes because more people were compared. The dashed one compares the typical person in each half and does not move. Simulation for this lesson."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M50 30V216H380" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M50 161H380" stroke="#334155" stroke-width="1"/><text x="42" y="166" font-size="15" fill="#a9b7c6" text-anchor="end">5</text><path d="M50 106H380" stroke="#334155" stroke-width="1"/><text x="42" y="111" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><path d="M50 51H380" stroke="#334155" stroke-width="1"/><text x="42" y="56" font-size="15" fill="#a9b7c6" text-anchor="end">15</text><path d="M50 198L124 178L171 159L267 108L313 77L360 34" fill="none" stroke="#fb8b8b" stroke-width="4"/><path d="M50 194H360" stroke="#34d399" stroke-width="4" stroke-dasharray="8 5"/><circle cx="50" cy="198" r="5" fill="#fb8b8b"/><circle cx="124" cy="178" r="5" fill="#fb8b8b"/><circle cx="171" cy="159" r="5" fill="#fb8b8b"/><circle cx="267" cy="108" r="5" fill="#fb8b8b"/><circle cx="313" cy="77" r="5" fill="#fb8b8b"/><circle cx="360" cy="34" r="5" fill="#fb8b8b"/><text x="50.0" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="123.95379448154767" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="170.6134438094648" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="266.68070134416587" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">50</text><text x="360.0" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">200</text><text x="66" y="50" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">worst against best</text><text x="360.0" y="185" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">half against half</text><text x="215" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">people compared</text></svg>
```

## How many tasks does it take for first place to mean anything?
Put Jørgensen's proportion into a ranking. Let $\rho$ be the share of the variation that comes from differences between people. In his data, $\rho$ is about 0.64.

::: teorema How far one month's ranking predicts the next one
Suppose that the result of person $i$ on task $j$ is $h_i + e_{ij}$, where the skill $h_i$ has variance $\rho$ and the chance element $e_{ij}$ has variance $1-\rho$, all independent. The correlation between the average of $m$ tasks in one month and the average of another $m$ in the next is
$$ \frac{m\rho}{1 + (m-1)\rho} $$
:::

::: demonstracao
One month's average is $h_i$ plus the average of $m$ chance elements, which has variance $(1-\rho)/m$. The total variance is $\rho + (1-\rho)/m$, the same in both months. The covariance between the months comes from $h_i$ alone, because the chance elements are independent: it equals $\rho$. The correlation is $\rho \big/ \big(\rho + (1-\rho)/m\big)$. Multiplying top and bottom by $m$ gives $m\rho/(m\rho + 1 - \rho)$, which is the expression in the statement.
:::

In psychology this expression is called the Spearman-Brown formula, and it serves to say how many questions a test needs. With it and a simulation for this lesson, with 6,000 months drawn for each row, you can see what happens in a team of eight.

| Tasks in the month | Correlation with the next month | First place really is the best person |
|---|---|---|
| 1 | 0.64 | 55% |
| 2 | 0.78 | 63% |
| 4 | 0.88 | 74% |
| 10 | 0.95 | 82% |
| 40 | 0.99 | 90% |

Look at the last two columns together. With ten tasks, the correlation is 0.95, a number any report would call excellent, and the prize still goes to the wrong person in almost one month in five. The reason is that first place depends on the difference between first and second, which is usually small.

And the table is **generous**. It assumes tasks of equal difficulty, handed out at random, with no help between people. None of this holds at the insurer. With the real counter we do not know what the hit rate would be, and the two-worlds theorem says that looking at it will not tell us.

More tasks reduce the element of chance and do **not** reduce the error of measuring the wrong thing. It is the difference between an imprecise scale and a badly calibrated one, explained in [aula:viesavaliar]. Forty months of a ranking by lines give a very precise picture of who writes the most lines.

# linhas
## Lines 1 to 3: the three weeks tell a story that none of them tells alone
The first line of the sheet, with 5 tasks for each person, looks like the healthy week. The other two look like Nina's decline. The reading changes when the lines are read in pairs: between the first and the third, Nina lost 2 and her colleagues, together, gained 7.5. **The piece of data that matters is the joint variation**, and a board that shows one person at a time hides it by construction.

This gives a cheap test for any individual sheet. Before asking "what happened to her?", ask "**what changed in the others over the same period?**". If the answer is "nothing", the hypothesis of a problem gains strength. If it is "they improved", connect the two facts before booking the talk.

The test has a limit, and it is the one in the earlier theorem. Joint variation suggests help and does not prove it. The colleagues may have improved because a system became faster. What settles it is the account of those who were helped.

The assumption of the case, one hour less per task for every six hours of help, also deserves Otto's suspicion. Help has three possible fates. Sometimes it **teaches**, and the gain continues after it ends. Sometimes it **solves**, and the gain disappears on the day Nina goes on holiday. And sometimes it **gets in the way**, because the person helped stops trying. All three look the same on the board. The question that separates them is: "next time, can you do it without her?". When the answer is no for months, the subject changes its name and is in [aula:heroi] and [aula:pessoachave].

## Line 4: the target does not forbid helping, it charges for it
"Company target: 5 tasks per person." Nobody wrote "do not help". The rule does so through the price, and the price can be worked out.

::: teorema When helping stops paying
A person receives $b > 0$ per task of their own and $g \ge 0$ per task delivered by the team. A block of help costs them 1 task and gives each of the $n$ colleagues $a$ more tasks, with $na > 1$. Then the team gains from the help, and the person gains from it only if
$$ \frac{g}{b} > \frac{1}{na - 1} $$
With $g = 0$, helping always harms them, however large the team's gain.
:::

::: demonstracao
The help changes the team's total by $na - 1$, which is positive by hypothesis. The person's pay changes by $-b + g(na - 1)$. This is positive when $g(na-1) > b$. As $b > 0$ and $na - 1 > 0$, we can divide, and the condition follows. If $g = 0$, the change is $-b < 0$.
:::

With the insurer's figures, $n = 3$ and $a = 1$, the condition is $g/b > 1/2$: each team delivery has to be worth more than half of one's own. "Pay" here is anything the person wants, including not having a talk like Edson's.

A **ranking** is worse than a target. Under a target, helping costs one task. In a ranking, it costs the task **and** also pushes up those who compete with you for the place: one step back, and three rivals one step forward. Edward Lazear dealt with this in 1989: when the reward depends on comparison, bringing the prizes closer together reduces the uncooperative behaviour that harms the firm, and so some compression can be efficient [@lazear1989].

```svg alt="On the target, Nina loses 1 task and each of the three colleagues gains 1. In the ranking, each colleague moves 2 further ahead of Nina. The team gains 2" legenda="Above, what changes in each count. Below, how far each colleague moves away from Nina. On the target she loses one step; in the ranking, two to each rival."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="12" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">one block of help from Nina</text><text x="12" y="48" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">on the target: tasks</text><rect x="12" y="60" width="90" height="62" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="57" y="84" font-size="15" fill="#e6edf3" text-anchor="middle">Nina</text><text x="57" y="108" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">−1</text><rect x="107" y="60" width="90" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="152" y="84" font-size="15" fill="#e6edf3" text-anchor="middle">Leila</text><text x="152" y="108" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">+1</text><rect x="202" y="60" width="90" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="247" y="84" font-size="15" fill="#e6edf3" text-anchor="middle">Otto</text><text x="247" y="108" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">+1</text><rect x="297" y="60" width="90" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="342" y="84" font-size="15" fill="#e6edf3" text-anchor="middle">Rui</text><text x="342" y="108" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">+1</text><text x="12" y="154" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">in the ranking: gap to Nina</text><rect x="12" y="166" width="90" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="57" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">Leila</text><text x="57" y="214" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">+2</text><rect x="107" y="166" width="90" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="152" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">Otto</text><text x="152" y="214" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">+2</text><rect x="202" y="166" width="90" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="247" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">Rui</text><text x="247" y="214" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">+2</text><text x="345" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">the team:</text><text x="345" y="222" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">+2</text><text x="200" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">the same help, two different penalties</text></svg>
```

There is evidence outside the page. Robert Drago and Gerald Garvey used Australian workers' answers about how much their **colleagues** helped. Asking about the others was clever, because almost everybody says they are helpful. Where the prize for promotion was strong, there was less help and more effort on one's own work. Piece rates and profit sharing hardly changed the help. Variety of tasks came with more of it [@drago1998]. The piece-rate result goes against the simplest version of the theorem. In the preliminary version, the authors suggest a reason: among people who have worked together for years, reputation counts, and whoever refuses help today does not receive it tomorrow [@drago1998].

Hideshi Itoh showed the theoretical face of the same problem, with a conclusion that bothers those who like a middle way. When cooperation is possible, whoever designs the rules ends up wanting one of two extremes: strict specialisation, each to their own, **or** teamwork in earnest [@itoh1991]. It is a model, with its own assumptions. It serves as a warning against the solution "we keep the ranking and give a couple of points for collaboration".

## Line 5: Edson's note, rewritten
"Nina is down 40%. Book a talk." The fact is right, and the note already carries the sentence. Compare three versions.

| Note | What it assumes | How the talk begins |
|---|---|---|
| "Nina is down 40%" | The cause lies in Nina | "What is going on with you?" |
| "Closed 3; used to be 5. I do not know why" | Nothing | "Tell me how your week went" |
| "Closed 3; colleagues up 2.5 each. Is there a link?" | That the team is the unit | "What did you unblock?" |

The second is the safest when you have only one person's number. The third needs the others' data. The difference looks like one of style. It decides whether Nina comes into the room to defend herself or to explain, and people who are defending themselves do not say that they have been helping: it sounds like an excuse.

A fifteen-minute script, for when an individual number has already reached your desk:

1. **Say where the number came from** and what it does not show. "This board counts tasks closed. It does not see reviews, help or investigation."
2. **Ask about what does not appear.** "What have you done in these weeks that nobody counted?"
3. **Look for the effect in someone else.** "Who got faster because of it? May I ask them?"
4. **Ask whether the person wants it to go on like this.** Helping may be a choice, or it may have landed in their lap.
5. **Agree on the record.** What was said becomes a written expectation of the role, or becomes a limit: "up to six hours a week".

The fourth step protects against a common slip. On discovering that Nina helps, the company may conclude that she **must** help, always, without changing the rest of her load. Recognition turns into a task. The research on who ends up with this kind of work is in [aula:capreal].

## The example that replaces the count needs four parts
The option chosen in the first pass asks for examples per person. Examples can be done badly too. This format fits on half a page and can be checked.

::: exemplo Nina's half page, filled in
**What I did.** Between March and May I sat down with Leila, Otto and Rui twice a week, to go over how we test the claims calculation.

**What changed, and who says so.** Leila reports that her tasks fell from 6 to 4 hours and that she tested the last three on her own. Otto says he saved time and still calls me in cases of fraud. Rui noticed no difference.

**What I do not know.** The test server was replaced in April. Part of the gain may be due to that.

**What I stopped doing.** Two tasks of my own a week. The migration of the customer register moved to June, as agreed with Edson.
:::

The third part, "what I do not know", is often cut out of fear. It is the one that gives credit to the others. And the voice of those who were helped, including Rui's, who noticed nothing, is worth more than an adjective. The full format, with care not to inflate, is the subject of [aula:impacto].

The price has to be stated too. Reading eight half pages takes an afternoon, and judging texts brings in the biases of the reader. Replacing a number with a text **changes** the error; it does not remove it. The defences are in [aula:viesavaliar] and [aula:calibrar].

## When the board demands a number per person
Sometimes the decision is not yours. The request arrives ready-made: "I want everyone's productivity by Friday". Refusing wholesale usually ends with someone else making the spreadsheet. Three moves help more.

**Find the question behind it.** "What decision will you take with this?" The commonest answers are four, and only the last speaks of individuals: we are running late; costs have gone up; the department next door complained; I have to distribute a prize. For the first three, the right data are the team's.

**Deliver something on Friday.** Someone who asked for a number and gets a sermon will ask somebody else. Take the team's result, with its trend, and two or three explanations.

**Write the risk in one sentence, with an example from your own house.** This is a text to adapt.

::: exemplo Edson's reply to the board
"Here is what the team has delivered over the last six months: from 20 to 25.5 tasks a week, with the same number of errors reaching customers. I have left out the count per person, and here is why. In it, the colleague who did most to make the team grow appears in last place, down 40%. If we use that number, we teach the team to stop helping. For the half-year prize, I propose three examples per person, checked with those affected. I will deliver them in two weeks. If the decision is a different one, tell me which, and I will look for the data that answer it."
:::

The last sentence leaves the door open and hands the question back. If the number per person is demanded all the same, record in writing what it does not measure, ask that it should not become a ranking and tell the team **before** you deliver it. Counting in secret is what destroys trust the most, and data about people have rules of their own in [aula:dadospessoastime].

## When counting per person works
It would be dishonest to say that counting is never any good. Oriana Bandiera, Iwan Barankay and Imran Rasul followed a British fruit farm that changed the way it paid its pickers. Before, pay depended on each person's output **compared with the average** of colleagues in the same field. Afterwards, it depended only on their own picking. The productivity of the average person rose by at least 50%, with no loss of quality [@bandiera2005].

The study teaches two things at once, and it is common to quote only the first. Counting per person and paying for it worked, and by a lot. And the **relative** version, a cousin of the ranking, did badly for a human reason: going faster lowered the others' earnings, and people held back their pace, all the more when they worked alongside friends. A comparison between people who like one another can produce less out of **loyalty**, not laziness.

What fruit picking has and the insurer lacks fits in a list. Use it as a test before counting per person.

| Condition | Farm | Systems team |
|---|---|---|
| Are the units equal? | Yes: the same fruit | No |
| Can quality be seen at once? | Yes, in the crate | Months later |
| Does each result depend little on colleagues? | Yes | No |
| Is what is counted what somebody buys? | Yes | No |
| Does the difference between people outweigh the day's chance? | Plausibly | Nobody knows |

Five times "yes": counting tells you something, and even so, look at the load and the health of those who hurry. Two or more "no": count at team level. The table belongs to this lesson, built from the study, and is not a validated instrument. Notice that the question is not "is the work intellectual or manual?". A kitchen team has almost every "no".

# quebre
## How 12 people became "ten times better"
The most quoted figure on individual productivity in programming has a known origin, and it is a disappointment. In 1966, a systems company in the United States wanted to know whether programming at an interactive terminal was better than sending the work off and waiting two hours for the reply. Twelve experienced people wrote and debugged two programs, one each way. The study was not about differences between people [@dickey1981, p. 844].

On publishing, Harold Sackman and colleagues remarked that individual differences were more striking than the terminal, and showed the extremes: 170 hours to debug the same problem, against 6. The ratio, 28 to 1, was quoted at NATO's 1968 conference on software engineering, passed into the trade press and from there into books [@dickey1981, p. 844].

In 1981, Thomas Dickey went to the original data. The 170-hour person was working without a terminal and in machine language. The 6-hour one used the terminal and a high-level language. The ratio mixed three things: the way of working, the language and previous experience of the system. With those differences taken out, he attributes to the people something like **5 to 1** [@dickey1981, p. 844].

In 1999, Lutz Prechelt redid the sum in another way. With the groups separated, the maximum ratio is 14 to 1. Without the people who used machine language, 9.5 to 1. He himself observes that this would still allow talk of "an order of magnitude", and that the larger problem lies in the measure: comparing the best with the worst person gives any ratio you like, provided there are enough people [@prechelt1999, p. 3].

His contribution that deserves fame is the following. He gathered 61 tasks from many experiments, with 614 people, and replaced the extremes with something stable: the typical person in the slow half against the typical person in the fast half. The usual result was around **2 to 1**, a little more when the task was programming. Between the slowest and the fastest quarter, 2 to 3 to 1 [@prechelt1999, p. 6-10].

| What is compared | Ratio | From where |
|---|---|---|
| Worst with best, everything mixed | 28 to 1 | The famous sentence |
| Worst with best, same way of working | 14 to 1 | [@prechelt1999, p. 3] |
| The same, without machine language | 9.5 to 1 | [@prechelt1999, p. 3] |
| Attributable to people, by Dickey's sum | 5 to 1 | [@dickey1981, p. 844] |
| Slow half with fast half, 61 tasks | about 2 to 1 | [@prechelt1999, p. 10] |
| Half against half, 21 tasks, in productivity | 2.44 to 1 | [@jorgensen2023, p. 10] |

Two to one is no small thing. It is larger than the typical effect of the techniques those same experiments were testing, and the report says so clearly. There is a warning about validity too: most of the groups were students, and in practice, with more varied backgrounds, the difference may be larger [@prechelt1999, p. 22]. What the data do not support is the next step, that there is a type of person who is ten times better, always, and that Edson's sheet would find them.

::: limite What none of these figures measures
All of them are **the time of one person alone** on an exercise set by somebody else. None sees help, the choice of the right problem, or code that did not need to exist. The best person in the exercise may be the worst in the team, and the other way round.
:::

## The recent study confirms the difference and distrusts the ranking
The early studies hardly separated "she is fast" from "she was fast **that day**". Jørgensen's work does, and it is fair to tell all of it, because it gives arguments to both sides.

There are four data sets and 21 tasks, almost always with a quality requirement before the solution was accepted. The more productive half yielded, on average, **2.44 times** as much as the less productive half. That is of the same order as Prechelt found twenty-four years earlier. The person who outdoes 90% of the others yielded about four times as much as the one who outdoes 10% [@jorgensen2023, p. 9-10]. The difference exists, it is large, and the author concludes that it is worth assessing skill well **when hiring**, with samples of work.

On the other side, more than a third of that variation belongs not to the person but to the moment. People who always show very high productivity seem to be very few and are hard to find, because whoever comes top on one task probably had a good day as well. And length of experience did not come with more productivity [@jorgensen2023, p. 18-19].

The limits are those the author declares. The tasks were small and involved programming only. Left out were the design of the solution, conversation with clients and coordination with colleagues [@jorgensen2023, p. 19]. That is exactly the part on which Nina spends her twelve hours.

## Do stars exist? Two readings of the same charts
The discussion does not belong to computing alone. Ernest O'Boyle and Herman Aguinis gathered 198 samples, with 633,263 people, among scientists, artists, politicians and athletes, and concluded that performance does not follow the bell curve but a power law, in which few people produce an enormous share [@oboyle2012]. The paper serves as an argument for those who want to pay a lot to a few.

James Beck, Adam Beatty and Paul Sackett replied that the large departures could come **from the measure**. They list seven requirements for a measure to say anything about the distribution of performance, among them adding up several behaviours, including everybody and not only those who stood out, comparing comparable jobs and having a set period. When measures come closer to this, the bell curve describes the data better. Large departures, they conclude, are in many cases an artefact [@beck2013].

Jørgensen's programming data fall in the middle: the upper tail is thicker than the bell curve's and thinner than the power law's [@jorgensen2023, p. 18].

Both sides may be right about different things. Effects in the world are lopsided: one paper is read by millions and another by nobody. That does not license the claim that **people** are lopsided to the same degree, because luck, position and colleagues go into the effect. When someone shows a chart in which 10% of the team does 60% of the tasks, apply the requirements before talking about talent. The first to fail is usually the one about comparable jobs. This reading is the lesson's own.

And there is the question neither of them asks: what happens to the others when the star leaves? A study of scientists who died found that the loss felt is that of those who **helped**, and it is told in [aula:arquetipos].

## Natal: the bonus that wanted a number
The case of the computing department at the federal university in Natal deserves attention, because it shows serious people trying to do the right thing. The leaders wanted objective criteria for a good reason: the current way was slow, subjective and hard to justify. So they looked at the five measures with their own teams on the screen, and one by one they found the holes [@lima2015, p. 2-3].

- **Lines of code.** The counter read only one language. Those who built the screens could be penalised. And one leader noticed that modern techniques, which solve the problem with less code, would be too.
- **Complexity.** The implementation ignored cases where someone **reduced** the complexity. One of the best possible pieces of work was worth zero.
- **Faults introduced.** Six of the seven saw the same problem. The program blamed the last person to have touched the passage, and those who have been on the project longest have touched the most passages. The measure penalised the veterans.
- **Faults corrected.** The teams had one or two people dedicated to correcting. They always won, because of their role.

Hardly any of these holes is an arithmetical mistake. Each is a piece of information that the leaders had and the repository did not. Even so, several came out of the interview wanting to use the numbers, as long as never on their own, and one imagined they would help to **justify** the bonus. There lies the subtler risk: a number that is no use for deciding may serve very well to close the conversation. The study did not hear those who were measured, and this is declared as a limit [@lima2015, p. 4].

## When science was paid by the paper
The university is knowledge work, individual in name and collective in practice, and so it serves as a mirror. Wei Quan, Bikun Chen and Fei Shu gathered 168 sets of rules from 100 Chinese universities that paid cash for each paper published in international journals. The amounts went from 30 to 165 thousand dollars a paper. Under the rules the text sets out in detail, only the first person in the list of authors was paid, except in two journals of enormous prestige [@quan2017, p. 1 and 13].

The case shows three things the insurer will recognise. First: the rule picks **one** person in a piece of work by several. Second: the unit that is counted changes what gets done. The text mentions a researcher who, in five years, published 279 papers in the same journal and took more than half of all the prize money at his university. A long project would have earned less. Third: those who made the rule noticed and reacted. After 2008, many universities replaced the single price with prices that followed the journal's prestige, in order to reward impact and not quantity [@quan2017, p. 15-16].

Notice what the replacement did. The new number is harder to inflate and is still a number per person, tied to money. The study describes rules and records criticism. It does not measure how much of the change in Chinese science came from the prizes, and it would be wrong to use it as proof of that.

## "Then let us combine several counters"
The way out that looks mature is the composite index: a little of lines, a little of tasks, a little of reviews. The two-worlds theorem has already answered. If no component sees the effect on others, no combination of them does. The sum becomes more stable and stays blind in the same place.

A German dissertation offers an honest example. Thomas Wolter built a mark that combines lines, commits, fault correction and community activity, and tested it on eight open repositories. Of the people found, 101 received zero, and among the small contributions were people who had opened a single ticket to ask for help. The author points out that someone may deceive the system by producing too many commits, and suggests combining measurement and judgement [@wolter2022, p. 31-37].

The market for measures is large. Daniel de Vargas, at the Federal University of Santa Maria, in Brazil, reviewed 32 works and found **117** different measures of developers' productivity. Of these, 65% appeared in one work only. Lines of code were still among the three most used [@vargas2025, p. 54]. A field that had found the right measure would not have 117.

A study with participation from the Federal University of Amazonas may be read in defence of counters. Edson Oliveira and colleagues asked eight leaders, in two organisations, to rank the people in their teams, and compared that order with the measures' own. Those based on code resembled the leaders' opinion more than those based on commits [@oliveira2020]. Read what was compared: a measure with a **perception**, not a measure with a contribution. If the leader also notices those who write more, the two agree on the same blind spot.

## When the machine writes, the line loses its last meaning
If the line was already a cost and not a product, it is now a cost generated at the press of a button. Research on code assistants runs into this all the time. A 2026 meta-analysis gathered 23 studies, on productivity and learning, and found a moderate average gain in productivity ($g = 0.33$, interval 0.09 to 0.58), larger in the laboratory than in companies and open projects. The measures accepted were time on task, number of commits and lines of code [@maier2026, p. 2].

The METR team explains why the last two are fragile: the tool may make the code longer and the same in function, and may lead a person to split the work into smaller pieces, with nothing more getting finished [@becker2025, p. 1]. It is the month in which the insurer tripled its tasks and its customers received the same.

For the ranking of people the consequence is harsh, and this part is the lesson's inference. Those who accept everything the machine suggests go up. Those who read, cut and refuse go down. And the work of reviewing what the others accepted still has no counter.

## Counting the help also spoils the help
The option "every 6 hours of help are worth one task" was turned down in the first pass, and the reason deserves to be put more strongly. On the day that help earns points, three things may change. People help those who yield a record, not those who need it. The two-minute conversation in the corridor disappears, because it is not worth writing down. And whoever used to receive help freely now **owes**.

The same goes for the number of reviews. A hundred approvals in one minute count as a hundred. A review that prevented a disaster counts as one, and may even count against, because it delayed the delivery. That is why this lesson puts help into the **expectations of the role**, read through examples, and outside any scoreboard.

## Measuring only the team has a defect of its own
The other side has an argument. If only the total appears, why would anyone make an effort? This is the free-rider problem, proved by Bengt Holmström and worked through in [aula:raciprojeto]. It is real, and its strength depends on the place.

Alexandre Mas and Enrico Moretti measured, item by item, the cashiers of six supermarkets who were paid a fixed hourly wage. Anyone who went slowly pushed the queue on to colleagues and lost nothing. If free-riding dominated, a fast colleague nearby would make the others relax. The opposite happened: when the average productivity of colleagues on the shift rose by 10%, each cashier's rose by 1.5% [@mas2009]. And the effect came from those who were **being seen** by the fast colleague, not from those who were not.

The reading cuts both ways. The good side: in a small group, where people see one another, colleagues' eyes hold up part of what the counter claims to hold up. The other: this is called social pressure, and pressure has victims. A team with no scoreboard can be cruel to someone who is having a bad month. Leadership is still needed, to notice load and to ask for help on behalf of those who do not ask.

## Who loses when a person becomes a number
**Those who help, review, document and teach.** The count erases this work twice: on the day and at the assessment.

**Those who receive the difficult task.** In Natal, one leader defended a veteran with many faults under his name: he was looking after complex code [@lima2015, p. 3]. Had there been nobody to defend him, the lesson for everyone would have been to avoid what is difficult.

**Those who return from leave or work part time.** The denominator changes and the target does not.

**Those who have only recently arrived.** The first months are for learning, and that is when most is decided about a person.

People who do this work are wary. Andrew Begel and Thomas Zimmermann asked 607 engineering staff at Microsoft to rate questions that a data team could answer, from a list of 145. At the top of those labelled "unwise" was the one seeking individual measures linked to someone's productivity (25.5%). The one asking for metrics to compare people came third (21.3%) [@begel2014, p. 8]. These are minorities, in one company, and they are the strongest rejections on the list.

## When this advice does not apply
- **The work passes the five questions of the fruit farm.** Count, with care for load and quality.
- **The person asks for their own number**, to know themselves. The data is theirs, stays with them and does not enter the assessment.
- **There are signs that someone is not working.** A ranking does not prove it. A direct conversation, with facts and dates, does better, and the way to do it is in [aula:desempenho].
- **The law or a contract requires an individual record**, such as hours billed to a client. Record what is due and do not reuse it for comparison.
- **You have no time to read examples.** Then do not assess for now. A quick, wrong number is not a stopgap: it teaches the team while you are not looking.

# agora
## Exercises, from the sheet to the proof

::: exercicio 1. Which step is it on?
Classify as activity, output, effect or effect on others: (a) 42 commits in the week; (b) the monthly closing fell from three days to one; (c) the report was published; (d) two colleagues can now handle one kind of ticket on their own; (e) nine hours in meetings; (f) the number of messages answered in under five minutes.
:::

::: solucao
(a) Activity. (b) Effect. (c) Output. (d) Effect on others. (e) Activity. (f) Activity, and one of the most misleading: it looks like service, and someone who answers in five minutes all day long may be doing nothing else. If the person who asked solved the problem because of the answer, that is an effect, and the counter does not know.
:::

::: exercicio 2. The reviewer's part
A team of three delivers 12 changes a month, all useful. Without Davi, who only reviews, the other two would deliver 14, and 5 of them would come back with faults, of no use to the customer. (a) How much does the delivery counter give Davi? (b) In useful changes, what gap does he leave? (c) What would a board of "changes delivered" show in the month Davi left?
:::

::: solucao
(a) Zero. (b) Without him, $14 - 5 = 9$ useful. With him, 12. The gap is 3 useful changes a month. (c) An **improvement**, from 12 to 14. The board celebrates Davi's departure, and the customers' complaints arrive weeks later, in another system. If anyone connects the two, it will be through conversation.
:::

::: exercicio 3. Whom does the fault counter penalise?
Vera made 40 changes in the month, and 5% of them brought a fault. Ícaro made 5, with 20%. (a) Who "introduced" more faults? (b) Who goes wrong more often per change? (c) Vera looks after the calculation module and Ícaro, help texts. What changes?
:::

::: solucao
(a) Vera: 2 against 1. (b) Ícaro, four times more. (c) The proportion stops being a comparison too. A mistake in the calculation and a mistake in the text have different odds and different consequences. Besides, 1 fault in 5 changes is so small a number that next month may give zero. The useful question is not "who?" but "what kind of change lets faults through, and what would catch them earlier?".
:::

::: exercicio 4. The price of help
A team has 5 people. A block of help costs the helper 1 task and yields 0.5 of a task to each of the other four. (a) Does the team gain? (b) Each task of one's own is worth 100 points. How much must each team delivery be worth for helping to pay for the helper? (c) And if the block yielded 0.2 to each?
:::

::: solucao
(a) $na = 4 \times 0.5 = 2$. The team gains $2 - 1 = 1$ delivery. (b) $g/b > 1/(2-1) = 1$, that is, more than 100 points. The team's delivery has to be worth more than one's own. (c) $na = 0.8 < 1$. The team **loses** 0.2. The theorem's hypothesis fails, and the right thing is not to help in that way. Not all help is good for the whole, and the rule should not push people into it.
:::

::: exercicio 5. A larger room
A consultancy compared 6 people in your team and found 3 to 1 between the slowest and the fastest. In another company, with 80 people, it found 11 to 1, and concluded that "inequality of talent is greater there". Criticise this in three sentences and propose a valid comparison.
:::

::: solucao
The ratio between extremes can only grow when more people come in, and going from 6 to 80 people may already explain the whole difference. The lesson's program, with the **same** population, goes from 3 or 4 with 6 people to about 10 with 50. Besides, nobody knows whether the tasks were the same in both companies.

A valid comparison: the same task, in both, and the ratio between the typical person in the slow half and the one in the fast half. Or draw 6 of the 80, many times, and see where the 3 to 1 falls.
:::

::: exercicio 6. Measuring the gap by means of holidays
Someone proposes to estimate each person's contribution by comparing weeks when they were on holiday with weeks when they were present. (a) Which quantity does this estimate: the gap they leave or the Shapley value? (b) Give three reasons why the number will come out wrong. (c) Is there any honest use?
:::

::: solucao
(a) The gap they leave: it compares the full team with the team without that person. The Shapley value would also need what other subgroups would do. (b) Holidays are not drawn by lot: they tend to fall in quiet weeks. Effects are slow, and the absence of someone who teaches shows months later. The team puts off what depends on the person and makes up for it on their return, which hides the loss in one week and inflates the other. And, with few such weeks in a year, chance dominates.

(c) Yes, as a **question about risk**: "what stopped when she left?". The answer is a list of things to teach someone else. It does not work as a mark, and using it as one would penalise those who prepare their own absence well.
:::

::: exercicio 7. Prove it: no reward by the counter is neutral
A person divides $T$ hours between counted work, $x$, and help, $T - x$. The team is worth $V(x) = x + h(T - x)$, with $h$ differentiable, concave, increasing and $h'(0) > 1$. (a) Show that the best outcome for the team has positive help. (b) The person receives $s + b\,x$. Show that any $b > 0$ leads to zero help. (c) Which $b$ allows the best outcome for the team, and what does that answer assume about the person?
:::

::: solucao
(a) $V'(x) = 1 - h'(T - x)$. At $x = T$ it equals $1 - h'(0) < 0$. So reducing $x$ a little from $T$ increases $V$, and the optimum has $T - x > 0$.

(b) The pay $s + bx$ increases in $x$ when $b > 0$. The maximum is at $x = T$, with zero help, whether $b$ is large or minute.

(c) With $b = 0$, the person receives $s$ under any division and accepts the one the team agrees on. This assumes that they do not prefer one task to the other and that they act in good faith when nothing pushes them. It is the same structure as the work by Holmström and Milgrom told in [aula:goodhart]. The difference here is that the invisible task benefits **another person**, so not even satisfaction with one's own result makes up for the loss.
:::

## A qualifying case: the cooperative and the end-of-year prize
::: exercicio 8. Who receives it?
Rio Manso credit cooperative, which is fictional, has a data team of 6 people and a prize of R\$ 60,000 to distribute. The members' assembly asked for an "objective criterion". The manager, Zuleica, received this board for the year:

| Person | Tasks | Lines (net) | Reviews | Facts the board does not carry |
|---|---|---|---|---|
| Amara | 96 | +21,000 | 12 | Uses a code assistant for almost everything |
| Bento | 71 | +8,400 | 40 | Built the dashboard the board uses every week |
| Célia | 38 | −3,100 | 210 | Three colleagues mention her name without being asked |
| Dirceu | 22 | +1,900 | 9 | Four months of sick leave |
| Elza | 64 | +6,200 | 35 | Joined in May |
| Fábio | 15 | +700 | 18 | Alone on the regulatory migration, delivered on time |

The director suggests dividing in proportion to a mark: one third tasks, one third lines, one third reviews. One board member prefers equal shares. The union says it wants to see the criterion in writing. The deadline is ten days.

Write Zuleica's recommendation in no more than two pages. Deal with: (a) what the director's mark would reward; (b) what can and cannot be known; (c) how to distribute it this year; (d) what changes for next year.
:::

::: solucao One defensible answer, with comments
**(a) The mark.** Divide each column by its total. In the third for lines, Célia comes out **negative** for having made the system smaller, and Amara takes 60%. In the third for reviews, Célia has 210 of 324, almost two thirds, and next year everyone would approve reviews in one minute. Fábio, who delivered on his own the work with a legal deadline, would receive 4% of the prize, the smallest share of all. Dirceu would get 5%, largely for having fallen ill, which besides being unfair may be unlawful: **call the legal department before** any criterion that discounts sick leave. The mark is objective in the sense that anyone arrives at the same number. It is not objective in the sense of measuring what it says.

**(b) What is known.** That Bento, Fábio and Célia have effects which other people can confirm. That Amara closes a great deal, and the board does not say whether it is useful: those who use it have yet to be asked. That Elza, after eight months, cannot be compared on totals. What cannot be known, with this board and in ten days, is the order of the six.

**(c) This year.** Divide equally, R\$ 10,000 for each person, with Dirceu's leave and Elza's arrival treated according to the rule the legal department confirms. The written justification has three sentences: the result belonged to the group; the criterion was not agreed beforehand, and changing the rule after the match is unfair; the available data do not distinguish contribution. Individual recognition exists and is something else: a letter to each person, with what they did and its effect, Amara included, after listening to those who use her work.

**(d) Next year.** Agree it in January. A prize tied to two team results, with a limit on load. Half a page of examples per person, every four months, with written expectations of the role. Help goes into everyone's expectations, not only those of Célia, who today carries 65% of the reviews. The **price** is declared: the assembly will not have a ranking, and the manager will spend a few afternoons every four months.

**Another answer also holds up:** set aside a part, say R\$ 12,000, for Fábio and Célia, with published examples and the team's agreement. It recognises an effort that was extraordinary and real. It costs an explanation of why Bento was left out, and opens the door to a next year in which telling one's own story well is worth money.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| The mark | "It is unfair" | Works out the effect on Célia and Dirceu | Says what each person would start doing the following year |
| Limits of the data | Ranks the six all the same | Says that effects are missing | Separates what can be found out in ten days from what cannot |
| Law and people | Ignores the leave | Sees the problem | Sends it to the legal department first and avoids exposing the reason for the absence |
| Decision | "It depends" | A criterion for this year | A criterion, a written justification, a price and a rule agreed beforehand |

## A research project that fits in one term
**Question.** How much of the help people say they receive appears in any of the team's tools?

**Method.** A mixed-methods study in 6 to 10 volunteer teams. For four weeks, each person answers one question every Friday: "who unblocked your work this week, and on what?". In parallel, extract from the repository and the board what was recorded between the same pairs.

**Data.** Pairs of "who helped, who was helped", with the subject. Those who take part know, from the consent form onwards, that they may be mentioned, and nobody is compared.

**Analysis.** The share of reported help that leaves any trace, by type (question, review, teaching, unblocking with another department), with an interval that respects clustering by team.

**Threats to validity.** People remember the dramatic and forget the small. Friendship increases mentions. Teams that agree to take part may be the ones that help one another most. The weekly question may itself increase help: compare the first week with the last.

**Ethics.** Data on who helps is as dangerous as the ranking this lesson criticises. Publish only totals, destroy the pairs at the end and write in the consent form that managers will have no access. The project goes through an ethics committee.

# lembrar
## What is firm, what is measured and what is a bet
**Proved.** Counts per person do not determine the contribution, whatever the formula. The ratio between the best and the worst person never falls when the group grows. Rewarding only what is counted makes help cost the helper.

**Measured.** On equal tasks done alone, the slow half takes about twice as long as the fast one [@prechelt1999, p. 10], and more than a third of the variation lies within each person [@jorgensen2023, p. 12]. A strong prize for promotion comes with less help [@drago1998]. Counts of code explain very little of how productive a person feels [@murphyhill2021, p. 4].

**This lesson's bet.** That team results plus examples per person teach better than a ranking. The logic is strong. In this search we found no experiment in software teams comparing the two arrangements over a year.

## The present debate: measure better, or stop measuring people?
On one side are those who consider refusal a luxury. The bonus exists, promotion exists, and with no measure, likeability may win. The leaders in Natal wanted a number precisely in order to **be** fair. The argument is serious: judgement without criteria has victims too.

On the other are those who say the mistake lies in the unit. The group that proposed the SPACE framework holds that productivity is more than individual activity and does not fit into one metric [@forsgren2021]. If so, a number per person is not a poor measure to be improved. It is the right answer to a badly made question.

This lesson's position lies between the two, and in different places according to use. To **decide about someone**, judgement with a written criterion, examples that can be checked and more than one pair of eyes. To **improve the work**, measurement at team level. For **a person to know themselves**, whatever number they like, kept by them. What does not hold up is a single number serving all three.

## Three open questions and how to investigate each
::: aberto What does withdrawing an individual ranking change in a year?
**Why it is open:** the studies we found compare ways of paying on farms, supermarket cashiers and opinion surveys. In this search we did not find the case of knowledge work, with a before and an after.
**Method:** a company with many teams that is going to withdraw the ranking in any case; the order of withdrawal is drawn by lot.
**Data:** delivery time and errors per team, help reported by colleagues, resignations, satisfaction with the fairness of the assessment.
**Threat:** those who liked the ranking may leave, and the improvement would come from the change of people.
**What would change the conclusion:** a fall in results with no gain in help would vindicate those who defend the scoreboard.
:::

::: aberto How much does one person vary, and how much do people vary, in real work?
**Why it is open:** the best estimates we found come from small tasks of programming only, and their own author says that it is still not known how people would do in teams and in broader work [@jorgensen2023, p. 19]. The study with real tickets found a great deal of unexplained variation [@flournoy2025, p. 1].
**Method:** short real tasks, assigned by lot among people who agree, with several tasks per person.
**Data:** time, and acceptance under blind review.
**Threat:** only small tasks can be assigned by lot, and the value may lie in the large ones.
**What would change the conclusion:** if almost all the variation were between people, a ranking over a few months would make more sense than this lesson grants it.
:::

::: aberto Which measure is left when the machine writes most of it?
**Why it is open:** the 2026 meta-analysis found results that change with the context and studies that still use commits and lines [@maier2026, p. 2]. METR is changing its own design because it no longer gave a reliable signal [@metr2026].
**Method:** follow changes for twelve months and record how much of what was written is still in use, was rewritten or caused a fault.
**Data:** the repository's history, with no personal names, with the declared origin of the code.
**Threat:** code that nobody touches may be good or may be forgotten.
**What would change the conclusion:** if volume began to predict use well, Dijkstra's sentence would deserve a review.
:::

## What would make this lesson change its advice
- A long experiment in which teams with an individual scoreboard deliver more **and** help one another as much as before.
- A way of observing the effect on others without asking anyone and without surveillance.
- Evidence that assessing by examples produces greater injustice than the counter does, against the same people.

## For Monday
1. Find one number per person that circulates in your company. Write underneath it what it does **not see**.
2. Ask three colleagues who unblocked their work in the last month. Compare with the top of the board.
3. In the next conversation about someone, begin with "what changed in the others over the same period?".
4. Write help into everybody's role, with a limit in hours.
5. When someone says "ten times better", ask: **which two people were compared, on what task, and in a room of what size?**
