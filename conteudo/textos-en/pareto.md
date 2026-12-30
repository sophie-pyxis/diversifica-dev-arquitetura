# ideia
## A sorted list carries three decisions that nobody announced
The first pass showed that the order changes when the measure changes. Whoever draws the chart makes two other decisions before that, and hardly ever says them aloud. The first is what counts as one case. The second is where one cause ends and the next begins. Only then comes the measure.

Leland Wilkinson described the chart in an article that proposes to repair it: frequency bars in order, the tallest on the left, with a line that adds up the heights. He records that the drawing is widely used to find the critical factors of a defect and that it has problems to remedy [@wilkinson2006]. The drawing is so familiar that it looks neutral. It seems to show what is there, and it shows what somebody decided to count, group and weigh.

::: definicao Pareto analysis, in this lesson
A ranking of categories by a consequence. It depends on four choices: the **unit** (what one case is), the **partition** (how cases become categories), the **weight** (what each case is worth) and the **window** (from when to when). Changing any one of them can change the winner without any data changing.
:::

The definition is the lesson's own. It is there so that an argument about "which is the biggest problem" becomes an argument about four questions that have answers.

## Pareto did not invent the principle, and the author of the name confessed
The story is a good one and teaches humility. The person who named the principle was Joseph Juran, a quality engineer. In 1974 he published a retraction with a Latin title: my fault. He says that, in the 1920s, he noticed that a few types of defect accounted for most of the failures, as many people had already noticed. He saw the same in absences from work and in the causes of accidents [@juran1974, p. 1].

Years later, on a visit to General Motors, he came across Vilfredo Pareto's work on the distribution of wealth. In the late 1940s, writing a handbook, he needed a short name and used the economist's. The caption of the figure implied that Pareto had stated a general law. He had not. His models dealt with wealth and were not made for other fields [@juran1974, p. 2-3].

The second mistake was about the drawing. The curve that climbs by adding slices belongs to Max Lorenz, who created it in 1905 to measure the concentration of wealth. Juran admits that he should have credited him [@juran1974, p. 3]. So the "Pareto chart" joins an idea of Juran's, a curve of Lorenz's and the name of a third man.

There is one last detail on the same page. Juran used to speak of the vital few and the **trivial** many. Later he changed it to the **useful** many [@juran1974, p. 3]. One changed word has a consequence. "Trivial" tells Jair that the sixty doors do not matter. "Useful" says that they can wait, and that somebody goes on looking after them.

## Eighty and twenty are two numbers about different things
The popular version says that 80% of effects come from 20% of causes. Notice that the two numbers measure different things: one is a share of the effect, the other a share of the causes. They do not have to add up to 100. They could be 80 and 10, or 60 and 20. The pair became famous because a round sum helps the memory.

The first pass has four causes. Twenty per cent of four causes is less than one. With so few categories, the rule cannot even be stated. The engine is 25% of the causes and accounts for 58% of the hours. That is concentration, and the word already says everything the data allow.

And when there are many causes? There is a model in which 80/20 is exact, and it is useful for showing how particular that case is. Mark Newman, a physicist, explains that many quantities in the world roughly follow a **power law**: enormous values are rare, but not as rare as in a bell curve. If wealth follows this law with a certain exponent, the share $W$ held by the richest fraction $P$ is a power of $P$ [@newman2005, p. 11]. In the most common form:

$$ W(P) = P^{\,(a-1)/a} $$

The number $a$ measures inequality. The closer to 1, the more concentrated.

::: exemplo What it takes to give 80/20
We want $W(0.2) = 0.8$. Taking logarithms, $a = \ln 5 / \ln 4 \approx 1.16$. With $a = 1.5$, the top 20% hold 58%. With $a = 2$, 45%. With $a = 3$, 34%.

When 80/20 holds exactly, the rule repeats inside the top: the top 4% hold 64%, and the top 0.8%, 51%.
:::

Eighty and twenty is therefore one point on a continuous scale. Nor does the model hold everywhere. Aaron Clauset, Cosma Shalizi and Newman rigorously tested 24 data sets in which a power law had been claimed. In 17, the law was plausible. In 7, it could be firmly ruled out. Among those ruled out is wealth, Pareto's own subject [@clauset2009, p. 23].

## What is found when somebody counts
The question "is it 80/20?" has been asked with data. The answers vary a good deal.

| Where | What was counted | The top 20% |
|---|---|---|
| Telecommunications software, 5 releases | Defects found before release | 63% to 80% of the defects [@grbac2013, p. 11] |
| The same, after release | Defects found in use | 58% to 81% [@grbac2013, p. 13] |
| Health spending, review of 55 studies | Cost per person in a year | The top 10% take 68% [@wammes2018] |
| Health spending in the United States, 2021 | Cost per person in a year | The top 1% take 24%, and the bottom half, less than 3% [@hernandezviver2024] |
| Five large intensive care trials | Patients recruited per hospital | Reaching 80% took 41% to 70% of the hospitals [@ramanan2020] |

Concentration appears in every row. The exact proportion does not. The last case is the most instructive. Mahesh Ramanan and colleagues expected to find the rule, because everyone repeats it. They concluded that the distribution was uneven **and** that the principle did not hold in any of the five trials.

The right attitude is to treat 80/20 as a question. "Is it concentrated?" can be answered with your own data in ten minutes. "How much?" can too. Neither of them needs a memorised number.

## With more drawers than cases, concentration is compulsory
There is a source of false 80/20 that depends on no law at all. Suppose there are 500 files in a system and 60 defects, each falling into a file at random. At best, 60 files have a defect. So 100% of the defects are in at most 12% of the files. Nobody wrote bad code. There were more drawers than marbles.

The sum holds for streets and accidents, schools and prizes, customers and complaints. Whenever the cases are few compared with the categories, most categories will have zero, and the minority will have everything. Before announcing concentration, compare it with what chance would do with the same number of cases and drawers. If the draw gives almost the same picture, you have discovered the size of the sample.

The garage chart does not suffer from this: there are four categories and a hundred cases. A list of forty causes with fifty occurrences does, and that is a common list.

## Why so many things become concentrated
If concentration is so common, there must be reasons. There are several, and knowing which one is at work changes what to do.

**A common cause.** Ten doors from the same batch of hinges fail together. The bar is tall because a single reason repeated itself. It is the best possible news: one repair settles many cases.

**Those who have receive more.** Newman describes processes in which each new item attaches itself to what is already large. A much-cited article is found more often, and so it is cited more. The mechanism has different names in each field, such as cumulative advantage [@newman2005, p. 18]. In systems, a module full of rules attracts the next rule, because that is where people are used to making changes. Removing today's bar achieves little, because the process builds another.

**Exposure.** The most used route breaks down most. The concentration is in the use, and not in the defect. Dividing by use makes it disappear.

**Recording.** One team writes everything down, and another, nothing. The bar measures discipline.

All four produce the same picture. Before spending, ask which of them made the first bar. The first calls for a repair. The second calls for changing the rule that makes things grow. The third calls for another denominator. The fourth calls for the same sheet for everyone.

## The other Pareto, who helps more than people imagine
The same economist gives his name to a second idea, which many people confuse with the first. An option is **dominated** when another is at least as good in everything and better in something. Those that are left form the Pareto frontier.

Apply it to the bus sheet, with times and hours as two measures of seriousness. The display has 10 times and 5 hours. The door has 60 and 18. The door is worse on both, so the display can wait without any argument. The tyre has 20 and 20. The engine has 10 and 60. The door has more times, the engine has more hours, and the tyre sits in the middle: more hours than the door, more times than the engine. None of the three dominates another.

This step is modest and honest. It takes off the table what nobody defends and leaves visible what is a choice of values. A sorted list, by contrast, always produces a winner, even when the victory comes from a preference that nobody declared.

## Neighbours that Pareto is confused with
| Idea | Question | Difference |
|---|---|---|
| Pareto analysis | Where is the weight? | It describes what has already happened |
| [aula:wsjf] | What should be done first? | It puts effort and the cost of waiting into the sum |
| [aula:matrizrisco] | What may happen? | It speaks of events that may never have occurred |
| [aula:restricao] | What limits the whole? | Improving the greatest weight may not increase the flow |
| [aula:percentil] | What is the worst case for those who use it? | It looks at the distribution inside one category |

Pareto is usually a part of the analysis stage of a larger project, like the one in [aula:dmaic]. It says where to dig. The others say whether it is worth it, with what tool and when to stop.

# imagine
## The notebook is right about the change of question and misleading about how smooth it is
**Where it is right.** Coffee and fridge are in the same notebook and tell opposite stories. Whoever sorts by lines cuts the coffee and is disappointed at the end of the month. A change of measure is a change of question, and the notebook gives no warning.

**Where it misleads.** In the notebook, the consequence has a single unit, money, and it is written alongside. In a company, the consequence of a stopped bus is the time of those waiting, the wages of those repairing, a fine, fear and, sometimes, a job lost through lateness. Putting it all in one column demands a trade that the notebook never asked for: how many hours of waiting is a repair worth?

**What it hides.** The fridge repair has already happened. Being the largest expense does not make it avoidable. The coffee is smaller and lies entirely within reach of whoever keeps the notes. The list measures weight. It does not measure how much of that weight can be removed, and that is the difference between a good chart and a good decision.

# preveja
## What repeats itself looks bigger than it is
Jair replaces a door nearly every day. Ask him which is the biggest problem, and the answer will come ready and sincere. Those who do the work see the **frequency** close up. They see the duration once per occurrence, and they do not see the passenger at the stop.

Solange has the opposite bias. Nobody rings to say that the door was slow. They ring when the bus does not come. Her telephone is a filter that lets through only the serious. Each person at the meeting has a sample that is true and partial, and each one's list comes out different.

Peter Knights, studying mining equipment in Chile, separated the two ways of being serious with names that help the conversation. A failure is **chronic** when it happens a lot and costs little each time. It is **acute** when it happens seldom and costs a lot. The bar of the chart adds everything and erases the difference: it shows the total and hides whether it came from many times or from much time [@knights2001].

```svg alt="Map with times on the bottom axis and hours per stop on the left axis. Engine top left, door bottom right, tyre in the middle, display bottom left" legenda="The further right, the more frequent; the higher up, the longer each stop. The axes multiply instead of adding. Engine and door are serious in opposite ways."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="60" y="20" width="160" height="100" fill="#33202a"/><rect x="220" y="120" width="165" height="100" fill="#1a2a3d"/><path d="M60 20V220H385" fill="none" stroke="#64748b" stroke-width="2"/><text x="212" y="40" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">acute</text><text x="378" y="140" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">chronic</text><circle cx="118" cy="53" r="18" fill="#fb8b8b" fill-opacity=".85"/><text x="141.72688004119703" y="57.801121488347746" font-size="15" text-anchor="start" fill="#e6edf3">engine</text><circle cx="306" cy="187" r="13" fill="#6aaeff" fill-opacity=".85"/><text x="306.3865521760472" y="215.30631836431445" font-size="15" text-anchor="middle" fill="#e6edf3">door</text><circle cx="191" cy="133" r="13" fill="#34d399" fill-opacity=".85"/><text x="209.23766648012813" y="137.77777777777777" font-size="15" text-anchor="start" fill="#e6edf3">tyre</text><circle cx="118" cy="164" r="10" fill="#a9b7c6" fill-opacity=".85"/><text x="118.33333333333331" y="189.2946805405755" font-size="15" text-anchor="middle" fill="#e6edf3">display</text><text x="118.33333333333331" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="191.0822489521288" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="306.3865521760472" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><text x="54" y="57.801121488347746" font-size="15" text-anchor="end" fill="#a9b7c6">6 h</text><text x="54" y="137.77777777777777" font-size="15" text-anchor="end" fill="#a9b7c6">1 h</text><text x="54" y="191.51809326492358" font-size="15" text-anchor="end" fill="#a9b7c6">0.3</text><text x="222" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">times in the quarter</text><text x="200" y="287" font-size="15" text-anchor="middle" fill="#e6edf3">The size of the circle is the total hours.</text></svg>
```

His way out is to draw both axes. One shows how many times; the other, how long each time lasts. The two families call for different treatment. The chronic kind usually yields to a better part or a change in use. The acute kind calls for diagnosis, parts in stock and a plan for the day it happens.

## A hospital where the most frequent was not the most expensive
The garage case is invented. A similar one was measured. In a university hospital in Taiwan, Yu-Wen Kuo and colleagues examined 14,181 safety events recorded in 424,635 admissions, from 2010 to 2015. The three most common categories were falls (26.4%), problems with tubes and lines (18.8%) and medication (15.9%) [@kuo2020].

The list by count says to start with falls. Then they compared each group with similar patients who had no event. For falls, cost and length of stay were alike on all 14 reference days. For tubes and lines, the cost was higher on 86% of them. Second place by number was first by consequence.

Read it with care. The study measures cost to the hospital and days of stay. A fall may leave a fear of walking, and that is not in the sum. And an association does not prove that the tube caused the expense. What the case shows firmly is that the order by frequency and the order by cost were different, and that this was known only because somebody measured the second.

## In a mine, the greatest waste was a misunderstanding
Nicolás Velásquez and colleagues, from universities in Chile and the United States, studied the maintenance of the loaders in the largest underground copper mine in Chile. They listed eleven situations that delay repairs, with cases and hours per year. Four of them show the change of order [@velasquez2023, p. 15].

| Situation | Cases per year | Hours per year | Place by cases | Place by hours |
|---|---|---|---|---|
| Waiting to go back into operation | 2,590 | 2,978 | 1st | 3rd |
| Thinking it could be repaired on the spot, when it could not | 2,516 | 679 | 2nd | 6th |
| Asking for a tow without needing it | 2,267 | 8,076 | 3rd | 1st |
| Repair interrupted by another emergency | 1,854 | 7,600 | 4th | 2nd |

The two largest by hours add up to two thirds of the 23,851 hours lost. Neither is a broken part. The first is a mistaken diagnosis between those who operate and those who repair. The second is one machine's emergency stealing another's time. Anyone with only a list by component, with engine, tyre and brake, would never see them: the category did not exist.

The study suggests training operators and bringing the two teams closer. Read the numbers with an important reservation: part of the data was simulated from interviews, because the mine did not record everything. The order is a good working hypothesis, and the last digit deserves no trust.

## The memorised rule makes you see what is not there
Those who have learned 80/20 tend to find it. The reason lies in the shape: in any sorted list, the cumulative curve climbs fast and then flattens. It has that shape by construction, because the largest were put in front.

The exercise part of the first pass showed a number worth repeating in another way. With five **equal** causes and 20 cases, the largest has 6 or more 80% of the time. Seeing a winner with 30% tells you almost nothing. For the surprise to be rare, at about 5% or less, it would need to have 9 of the 20.

There is also the opposite prediction, equally wrong: that the distribution is uniform and that everyone deserves the same share of the money. The third option in the challenge, dividing by four, assumes this without saying so. Between faith in 80/20 and faith in equality, the way is to count.

# rodar
## Each bar is a product, and the chart shows only the result
Kelly multiplied before sorting. It is worth writing down what she did, because the sum explains why two true lists disagree. Call $n_i$ the number of cases of cause $i$, and $m_i$ the average consequence of each. The weight of the cause is

$$ C_i = n_i \times m_i $$

Sorting by times uses $n_i$. Sorting by hours uses $C_i$. The two lists agree when the average consequence is similar across all causes. On the bus sheet, $m$ runs from 0.3 to 6 hours, a twentyfold difference. The list by times assumes, without saying so, that this number would be 1.

That gives a quick test for your own case. If the largest average consequence is little more than the smallest, count and be done. If it is five or ten times larger, counting means choosing wrongly with correct data.

## The winner depends on where you cut
Now the least discussed choice, the categories. "Engine" brings together oil, belt and sensor. Suppose each of them had cost 20 hours. If the workshop records the three separately, the list looks like this: oil 20, belt 20, sensor 20, tyre 20, door 18, display 5. The winner has vanished. Not one bus stopped less.

::: teorema The partition decides who comes first
Take three or more causes with positive weights. (a) Joining two causes never reduces the weight of the largest category. (b) Splitting the largest never increases it. (c) If a cause $x$ does not have the tallest bar, there is always a way of joining the **others** that leaves it even further behind, and a way of splitting them that puts it first, provided that each can be divided into pieces as small as you like.
:::

::: demonstracao
**(a)** The new category weighs the sum of the two, and the sum is larger than each part. The rest do not change. So the maximum does not fall. **(b)** Each piece weighs at most what the whole weighed, and the other bars are smaller than or equal to the original largest. The new maximum does not exceed the old one. **(c)** Joining all the others gives a bar larger than the previous largest. For the second case, divide each cause larger than or equal to $x$ into pieces smaller than $x$. No remaining bar reaches $x$, and it becomes the first.
:::

The result looks small and has a serious consequence. **Whoever defines the categories can choose the winner.** There is no need to lie about a single case. The workshop that does not want to see the engine in first place opens the category up. The department that wants money for the engine keeps it closed.

The defence is to write the list of categories **before** seeing the totals, and to use a criterion that does not depend on the result. A good criterion is the action: cases that the same repair would settle stay together. Oil and belt call for different things. Separate them. Front door and back door use the same reinforcing part. Join them.

## Is the first really larger than the second?
Before using the computer, there is a test that fits in the margin of the sheet. It compares the two tallest bars, when they are **counts**.

::: teorema The difference that chance explains
If two causes have the same chance, and one had $a$ cases and the other $b$, with $a + b$ fixed, then $a - b$ has mean zero and standard deviation $\sqrt{a+b}$.
:::

::: demonstracao
Given that a case belongs to one of the two, it belongs to the first with chance 1/2. With $n = a + b$ independent cases, $a$ has mean $n/2$ and variance $n/4$. Since $a - b = 2a - n$, the mean is $2(n/2) - n = 0$ and the variance is $4 \times n/4 = n$. The standard deviation is $\sqrt{n}$.
:::

The rule that follows: **only take seriously a difference larger than twice the root of the sum**. Door and tyre, 60 and 20: the difference is 40, and twice the root of 80 is about 18. It is not chance. Now 9 and 4: the difference is 5, and the limit, 7.2. It may be chance. Even 20 against 10 falls below the limit, 11.

The test needs two cautions. The two bars were chosen **because they are** the largest, and that inflates the difference; treat the limit as a minimum. And it does not serve for hours or money, where one case can weigh a hundred times another. For those, the next section uses another way out.

## The same garage, another quarter
The engine had ten stops that add up to 60 hours. An average of 6. What the average does not tell is how the hours were shared out. The program assumes, with invented numbers, that nine cases were moderate and one took 33 hours, because the part came from far away. Then it repeats the quarter a thousand times, drawing a hundred stops from among those that happened. The technique is called **resampling**: it uses the sheet itself to imagine the sheets that could have come out.

```python rodar
import random

# Hours of each stop. The engine adds up to 60 in ten cases,
# and one of them, alone, took 33.
engine = [1, 1, 2, 2, 2, 3, 4, 5, 7, 33]
stops = (
    [("door", 0.3)] * 60
    + [("tyre", 1.0)] * 20
    + [("engine", h) for h in engine]
    + [("display", 0.5)] * 10
)


def first(items):
    total = {}
    for cause, hours in items:
        total[cause] = total.get(cause, 0) + hours
    return max(sorted(total), key=total.get)


def repeat(items, times=1000):
    die = random.Random(17)
    count = {}
    for _ in range(times):
        other = [items[int(die.random() * len(items))] for _ in items]
        top = first(other)
        count[top] = count.get(top, 0) + 1
    return {c: round(100 * n / times) for c, n in sorted(count.items(), key=lambda x: -x[1])}


print("as it was:", first(stops))
print("repeating the quarter:", repeat(stops))
rest = [p for p in stops if p[1] != 33]
print("without the 33 h stop:", first(rest), repeat(rest))
```

The engine stays first in 88 of every 100 imagined quarters. The meeting's conclusion holds up. It is only not certain: in 12 of every 100, another cause would win by pure chance. Without the 33-hour stop, the engine still leads, with 27 hours against 20 for the tyre, and the certainty falls to 68 in 100.

This is the kind of number that changes the tone of the conversation. "The engine is the biggest problem" becomes "the engine is probably the biggest, and more than half of its weight is in a single stop". The next question is a good one: can that stop happen again? If the cause was a missing part, the repair is in the stockroom, and the engine does not even need opening.

::: limite What resampling does not see
It only draws what has already happened. If the garage's most serious failure has not occurred yet, no repetition will show it. And it assumes independent stops: if ten doors broke because of the same batch of hinges, there is less information than it seems.
:::

## An hour of waiting is not twelve waits of five minutes
Adding hours assumes that the trouble grows in a straight line. Sixty door stops, at 18 minutes each, are worth 18 hours. A single stop of 18 hours would be worth the same. For the cost spreadsheet, perhaps. For those waiting, no.

There are two ways to correct this. The first is a **threshold**: count only what exceeds the interval between two buses. If the next one comes in 20 minutes, an 18-minute stop left nobody behind, and the door drops off the list of those who use the service. The second is to make the weight grow faster than the time. Squaring the duration, for example, makes a 4-hour stop worth sixteen times a 1-hour one.

With the sheet from the simulation, the sum of the squares gives 1,202 for the engine, 20 for the tyre, 5.4 for the door and 2.5 for the display. The order is the same as in the list by hours. The distance went from three to sixty times, and almost all of it comes from one stop. The square is as debatable a choice as any other. The useful exercise is to change the curve and see whether the winner resists. If it resists every reasonable curve, you can stop arguing about the curve.

## From weight to money: the sum that puts the winner last
The challenge in the first pass asked where the money goes. The chart answers where the weight is. To decide, three numbers are missing: how much of the weight can be removed, with what chance and at what price. The expected gain from tackling cause $i$ is

$$ G_i = C_i \times r_i \times q_i $$

where $r_i$ is the removable share and $q_i$ the chance that the repair works. The program tries every combination that fits each budget. The values are invented, and the prices are in thousands of pounds.

```python rodar
from itertools import combinations

# cause: (hours, share that can be removed, chance, price)
causes = {
    "engine": (60, 0.4, 0.50, 30),
    "door": (18, 0.9, 0.95, 8),
    "tyre": (20, 0.5, 0.80, 5),
    "display": (5, 0.8, 0.90, 4),
}


def hours(c):
    h, share, chance, _ = causes[c]
    return h * share * chance


def best(budget):
    groups = [
        g
        for n in range(5)
        for g in combinations(causes, n)
        if sum(causes[c][3] for c in g) <= budget
    ]
    return max(groups, key=lambda g: sum(map(hours, g)))


for c in causes:
    v, r = hours(c), hours(c) / causes[c][3]
    print(f"{c:<8}{v:5.1f} h, {r:.2f} per thousand pounds")
for budget in (10, 17, 30, 47):
    g = best(budget)
    print(f"budget {budget}: {' + '.join(g)},", f"{sum(map(hours, g)):.1f} h")
```

With £30,000, the company could pay for the engine investigation and remove 12 expected hours. For the same money, repairing door, tyre and display removes 27, and £13,000 is left over. **The tallest bar on the chart gives the worst return per pound.** It only comes in when there is money for everything.

```svg alt="Two lists of bars. By weight: engine 60, tyre 20, door 18, display 5. By return: door 1.92, tyre 1.6, display 0.9, engine 0.4" legenda="Follow the engine from left to right: it goes from first place to last. The prices and chances are invented for the lesson."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="100" y="26" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">weight, in hours</text><text x="300" y="26" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">hours per £1,000</text><rect x="12" y="62" width="132" height="18" rx="4" fill="#fb8b8b"/><text x="12" y="57" font-size="15" text-anchor="start" fill="#e6edf3">Engine</text><text x="150.0" y="76" font-size="15" text-anchor="start" fill="#a9b7c6">60 h</text><rect x="12" y="112" width="44" height="18" rx="4" fill="#34d399"/><text x="12" y="107" font-size="15" text-anchor="start" fill="#e6edf3">Tyre</text><text x="62.0" y="126" font-size="15" text-anchor="start" fill="#a9b7c6">20 h</text><rect x="12" y="162" width="40" height="18" rx="4" fill="#6aaeff"/><text x="12" y="157" font-size="15" text-anchor="start" fill="#e6edf3">Door</text><text x="57.6" y="176" font-size="15" text-anchor="start" fill="#a9b7c6">18 h</text><rect x="12" y="212" width="11" height="18" rx="4" fill="#a9b7c6"/><text x="12" y="207" font-size="15" text-anchor="start" fill="#e6edf3">Display</text><text x="29.0" y="226" font-size="15" text-anchor="start" fill="#a9b7c6">5 h</text><rect x="214" y="62" width="119" height="18" rx="4" fill="#6aaeff"/><text x="214" y="57" font-size="15" text-anchor="start" fill="#e6edf3">Door</text><text x="339.03999999999996" y="76" font-size="15" text-anchor="start" fill="#a9b7c6">1.92</text><rect x="214" y="112" width="99" height="18" rx="4" fill="#34d399"/><text x="214" y="107" font-size="15" text-anchor="start" fill="#e6edf3">Tyre</text><text x="319.2" y="126" font-size="15" text-anchor="start" fill="#a9b7c6">1.6</text><rect x="214" y="162" width="56" height="18" rx="4" fill="#a9b7c6"/><text x="214" y="157" font-size="15" text-anchor="start" fill="#e6edf3">Display</text><text x="275.8" y="176" font-size="15" text-anchor="start" fill="#a9b7c6">0.9</text><rect x="214" y="212" width="25" height="18" rx="4" fill="#fb8b8b"/><text x="214" y="207" font-size="15" text-anchor="start" fill="#e6edf3">Engine</text><text x="244.8" y="226" font-size="15" text-anchor="start" fill="#a9b7c6">0.4</text><path d="M200 40V240" stroke="#334155" stroke-width="2"/><text x="200" y="266" font-size="15" text-anchor="middle" fill="#e6edf3">First by weight is last by return.</text><text x="200" y="288" font-size="15" text-anchor="middle" fill="#e6edf3">Both lists use the same sheet.</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M188 71C200 90 188 200 208 221"/></circle></svg>
```

::: teorema When sorting by return is best
If each repair can be done in part, with gain and price in the same proportion, spending first where $G_i/p_i$ is largest gives the greatest possible gain for any budget.
:::

::: demonstracao
Suppose an optimal plan spends an amount $\varepsilon$ on cause $j$ while there is still something to buy on cause $i$, with $G_i/p_i > G_j/p_j$. Move that $\varepsilon$ from $j$ to $i$. The gain changes by $\varepsilon\,(G_i/p_i - G_j/p_j)$, which is positive. The plan was not optimal, which contradicts the assumption. So every optimal plan exhausts the causes in order of return.
:::

Repairs can seldom be divided: nobody fits half a reinforcing part. Then the rule becomes a good approximation that can go wrong. With a budget of £10,000, it suggests the door and leaves £2,000 idle. If there were two £5,000 repairs worth 8 hours each, together they would give 16 and beat the door. With few options, try them all, as the program does. The cost of waiting, which this sum ignores, is in [aula:wsjf].

Does this mean that Pareto was wrong? No. It answered another question. And there is an argument in favour of the engine that the table does not show: the 50% chance and the 40% share are guesses. A small investigation, at £3,000, may say whether they are 90% or 5%. The best purchase may be the answer, and not the repair.

## Public health has already had this argument
Weight or removable share? The question has divided health economics for decades. On one side, ranking diseases by the burden they cause, in deaths and in years lived with limitation. On the other, ranking **actions** by what each pound manages to prevent.

Virginia Wiseman and Gavin Mooney are the most direct critics of the first. For setting the priority of services, they write, the estimate of the burden is irrelevant, except perhaps as part of a criterion of equity. If need is understood as capacity to benefit, it matters even less [@wiseman1998]. Translated to the garage: the height of the engine bar does not say how much the next pound does for it.

Kristian Hansen and Glyn Chapman worked with both things in Zimbabwe, in 1997. They calculated the cost of 65 health interventions. HIV was one of the country's largest burdens. Within it, treating other sexually transmitted infections, to avoid new cases, cost 129 Zimbabwe dollars per healthy year of life gained. Giving medicine to prevent opportunistic infections in those who already had the disease cost 9,959, in the district hospital [@hansen2008]. The same bar contained actions whose cost differed by a factor of 77. Choosing by burden and by cost, the proposed package would avert 26% of the burden with a tenth of the budget.

The number does not close the question, and it is good that it does not. The expensive action was for people who were already ill. A sum that buys only the cheapest would leave them with nothing, and the price of medicines in 1997 is not today's. Efficiency and duty to those suffering now are two criteria. The method shows the price of each choice. It has no authority to choose.

## When the consequence has two measures
And if the company wants to consider times and hours? The temptation is to create a score. Give weight $w$ to times and $1-w$ to hours, with each measure as a fraction of the total. The door gets $0.60w + 0.175(1-w)$, and the engine, $0.10w + 0.583(1-w)$. The two are equal when

$$ 0.50\,w = 0.408\,(1-w) \quad\Rightarrow\quad w \approx 0.45 $$

With $w = 0.4$, the engine wins. With $w = 0.5$, the door wins. The whole argument between Jair and Solange fits in the distance between 0.4 and 0.5, and nobody at the meeting would know how to defend one against the other.

```svg alt="Two lines that cross. The engine line falls and the door line rises as the weight of the count grows; they cross at 45%" legenda="To the left of the yellow dot, the engine wins. To the right, the door. Whoever chooses the weight chooses the winner."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M56 24V214H380" fill="none" stroke="#64748b" stroke-width="2"/><path d="M56 163L376 40" stroke="#6aaeff" stroke-width="4"/><path d="M56 45L376 185" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="10 5"/><path d="M200 108V214" stroke="#facc15" stroke-width="2" stroke-dasharray="4 5"/><circle cx="200" cy="108" r="7" fill="#facc15"/><text x="370" y="32" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">door</text><text x="84" y="38" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">engine</text><text x="207.68" y="206" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">45%</text><text x="56" y="234" font-size="15" text-anchor="start" fill="#a9b7c6">hours only</text><text x="380" y="234" font-size="15" text-anchor="end" fill="#a9b7c6">times only</text><text x="218" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">importance given to the count</text><text x="200" y="284" font-size="15" text-anchor="middle" fill="#e6edf3">The score does not decide: the weight does.</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M56 45L200 108L376 40"/></circle></svg>
```

The first pass turned down the single score because it hides the choice inside the weights. The sum shows the size of the hiding place. If you are obliged to use a score, publish the turning point with it: "the door wins if we give more than 45% of the importance to the count". Whoever disagrees with the weight then disagrees in public, and that is progress.

# linhas
## The unit: what one line of the sheet is
The first pass replaced alerts with stops, and the order changed. The problem is more general than a system that repeats messages. Every count chooses a unit, and sometimes the whole conclusion lives in that choice.

The best example comes from software. Neil Walkinshaw and Leandro Minku examined a hundred public systems to find out whether 20% of the files concentrate 80% of the defects. The answer was yes, with a condition that changes everything: the principle holds **if** a defect repaired in several files is counted once in each of them. Counting each defect once only, the rule does not hold up in the same way. They also saw that the files at the top are usually repaired together with many others that are repaired less often, and concluded that focusing attention on the 20% would probably be misguided [@walkinshaw2018].

Double counting is a common defect and an almost invisible one. In the garage, a stop may have two causes noted: the display went dark because the battery failed. There are three possible rules, and each serves a purpose.

| Rule | How it counts | What it is good for |
|---|---|---|
| One cause per stop | The one that started it is chosen | Adding hours without repetition; the totals close |
| Every cause | The stop goes into each one | Planning the workshop; the totals exceed 100% |
| Divided | Half a stop for each | Budgets; hard to explain |

Write the rule in the footer of the chart. If the sum of the bars exceeds the total number of cases, say why. Readers assume the first.

## The partition: cause, symptom and place do not mix
A common list in workshops goes like this: door, engine, route 12, rain, new driver. These are four different natures. Door and engine are parts of the bus. Route 12 is a place. Rain is a condition. New driver is a person, and almost always also a way of ending the conversation.

A stop may be a door stop, on route 12, in the rain. It fits into three bars, and the choice of whoever takes the note decides which of them grows. The repair is to use one column for each question: **what** failed, **where**, **in what condition**. Each column gives its own chart, and the same sheet answers them all.

For well-made categories, three tests:

- **Does a case fit into only one?** Ask two people to classify the same twenty stops. Where they disagree, the definition is loose. The method is in [aula:operacional].
- **Does the category suggest an action?** "Electrical fault" tells nobody what to do. "Loose connector" does.
- **Is "other" small?** If it is the second tallest bar, the list is half finished. Always leave it at the end, even when it is large, and open it before deciding.

## The weight: whose consequence
Hours off the road is a good measure. It still treats alike an hour at three in the afternoon and one at six in the morning, a route with a bus every five minutes and another with one an hour. On the second, missing a bus means arriving late for work.

The choice of weight defines **whose** problem it is. See the same sheet with three possible weights.

| Weight | Who is heard | What tends to rise |
|---|---|---|
| Workshop hours | Those who repair and those who pay the wages | The door |
| Hours off the road | The operation | The engine |
| People left at the stop, times minutes | Those who depend on the bus | Whatever fails at peak time and on routes with no alternative |

The third weight takes more work. A rough estimate already helps: average load at that time multiplied by the wait for the next bus. An approximate number for the right thing usually decides better than an exact number for the wrong one. Say that it is an estimate and show the sum.

## The window: when it starts and when it ends
A quarter with heavy rain has more electrical faults. A year dilutes the wave, and also hides that the problem ended in March. Three precautions settle almost everything.

1. **Fix the period before** looking at the result. "Since the new fleet arrived" is a window. "Since April, which is when it gets worse" is a conclusion in disguise.
2. **Compare two windows.** If the winner was another one in the previous quarter, say so before asking for money.
3. **Divide by use.** Route A had 30 stops, and B, 15. If A ran 300,000 kilometres and B, 75,000, that is 10 and 20 stops per 100,000 kilometres. The route with fewer stops fails twice as much.

The third point brings down many rankings. Whoever works more shows up more. The bus that never leaves the garage is the most reliable in the fleet.

## Dividing by use sets a new trap
The third precaution has a side effect that surprises even those who work with numbers. When you sort by **rate**, the small units take up both ends of the list.

Suppose that every route has exactly the same quality, 10 stops per 100,000 kilometres. A short route ran 20,000 and should have 2. By chance, it will have 4 or more in 14% of the quarters, which would give twice the rate and first place among the worst. In another 14%, it will have zero, and will be praised as an example. A long route, with 1 million kilometres, should have 100. Reaching 200 by chance is practically impossible.

The result is a list in which the worst and the best are almost always small, with no difference at all between them. Visiting the winner to learn its secret is visiting luck.

Two defences work. Show the number of cases beside the rate, and do not rank anything with fewer than about ten expected occurrences. Or join quarters until the small route has enough cases. If neither is possible, deal with the small ones in conversation, one by one.

## Open the tallest bar before spending
When the first bar has been chosen, make a second Pareto **inside** it. That was what the meeting decided when it said that "engine" was not a repair yet. The second chart uses cases, and not opinions: open the ten work orders and read.

With ten cases, reading is better than counting. A table with the date, the bus, what was replaced, how long it waited for a part and how long the repair took shows what the chart does not. The 33-hour stop may have had 2 hours of repair and 31 of waiting. In that case, the true name of the tallest bar is "a part that was not there".

Separating the time into **waiting** and **work** is almost always the most useful discovery at this stage. The way to find waits is in [aula:vsm].

## A meeting of forty minutes that reaches a decision
The chart usually appears ready-made, and the room argues about the first bar. A better order starts before it. The script is a proposal of this lesson.

1. **Five minutes, with no chart.** Each person writes down which cause they think is the largest and what measure they had in mind. The answers reveal the hidden weights. Jair will write "door, in times". Solange, "the bus that does not come".
2. **Five minutes for the rule.** Whoever prepared it reads out the unit, the categories and the period. The rule can be corrected only now, while nobody has seen the order.
3. **Ten minutes for the two lists**, by count and by consequence, side by side. The question is "what changed places, and why?".
4. **Five minutes for what is missing.** What was not recorded? What leaves the queue?
5. **Ten minutes for the money.** For each candidate: how much can be removed, at what price, with what certainty.
6. **Five minutes for the price.** Those who are left waiting hear it in the room, with a review date.

The first step is the one that changes the conversation most. Those who wrote down a guess discover that they were measuring something else, and not that they were wrong.

## When the sheet is an alerting system
In technology, the count comes for free, and with it an extra precaution. A single fault can generate hundreds of alerts, because twenty services depend on the one that went down. A Pareto of alerts puts in first place the most **connected** service, and not the most fragile.

The correction has three parts. Group alerts that began in the same window and have the same origin, and count the group once. Record the duration from the point of view of those who use the service, and not that of the alert, which may have been silenced. And keep a category for the alert that called for no action at all. If that is the tallest bar, the first repair is in the alerting system itself. Investigating what keeps coming back is the subject of [aula:itil].

There is an advantage that the garage does not have: the sheet can be redone every night. The risk comes with it. A dashboard that reorders itself changes the team's priority every morning, by chance. Fix the review on a date, as with the paper sheet.

## The honest drawing
The classic chart has two scales: the height of the bars on the left and the cumulative percentage on the right. It has traps known to those who use it.

- **Start the bars at zero.** Cutting the base turns a small difference into an abyss.
- **Write the numbers.** With six bars, there is room. Readers should not have to estimate.
- **Make the two scales end at the same point.** The total on the left at the height of the 100% on the right. That way the line starts at the top of the first bar, and the figure closes.
- **State unit, period, rule and number of cases** in the footer.
- **Put the safety cases outside**, in a list alongside, with a date and an owner.
- **Doubt the cut at 80%.** Nothing happens there. The line does not change its nature when it crosses that number.

The cumulative line answers one question: how many causes would I have to settle to get to this much? If that is not the question, a list with bars alone communicates better.

## A sheet filled in
The template below fits on one page and goes with the chart. The case is the fictional garage.

| Field | Filled in |
|---|---|
| Question the list answers | Where does the fleet lose most road hours? |
| Unit | One stop: a bus out of service for more than 10 minutes |
| Rule for two causes | The one that started it stays; the other goes under remarks |
| Categories | Door, tyre, engine, display; defined in January, before the count |
| Weight | Hours between leaving and returning to the road |
| Window | April to June; the previous quarter is on the back |
| Cases | 100 stops; 103 hours |
| The largest single case | Engine, 33 hours; without it, the engine is still first |
| Firmness of the lead | 88 in 100 under resampling |
| Outside the queue | Brakes, steering, fire and access lift: handled the same day |
| Who loses with this order | The workshop, with one more quarter of doors |
| Next reading | 5 October, under the same rule |

The rows "the largest single case", "outside the queue" and "who loses" are the lesson's additions. They answer the three most common objections before they appear.

## What eight bus companies had and did not have
Oscar Melgar, in a master's dissertation at the Federal University of Santa Catarina, assessed the maintenance of eight urban bus companies in Salvador and Florianópolis. The practices most present, in the best as in the worst, were information systems and outsourced services. The least used, again in both groups, were **training** and incentive policies. And the greatest distance in results between leaders and laggards was in drivers' complaints, far fewer among the leaders [@melgar2008, p. 85].

The author used these data to compare companies, and not to build a Pareto. The reading that follows is the lesson's. A list of stops by part would never have a bar called "training", because nobody writes that on a work order. And those who drive notice the fault before it becomes a stop. A driver's complaint is a piece of data that arrives early, for free, and is usually treated as noise. It deserves a column.

## A Brazilian case: the same chart, two builders
Daniel Cruz, in a master's dissertation at the Federal University of Goiás, analysed the requests for technical assistance made after residential buildings were handed over in Goiânia. In one company, water and sewage installations led with 28% of the requests, and wooden doors had 14%. In the other, it was the opposite: doors with 27%, water and sewage with 19% [@cruz2013].

Two lessons follow. The first is not to import your neighbour's list. Same industry, same city, different winners. The second is in the next step of the research: after the Pareto by count, he assessed the severity, probable cost and difficulty of each repair, because the count alone did not indicate the priority. A leak and a door that scrapes the floor are not the same trouble for the people who live there.

# quebre
## The chart counts what was written down
The first pass dealt with a system that records too much. The opposite case is more common and more dangerous: what nobody recorded. A cause with no record has a bar of height zero, and the chart looks complete.

Elena Ramírez and colleagues assessed the incident reporting system of a large hospital in Spain. They compared the reports with the rate of adverse events estimated in a national study and concluded that about **82%** were not reported [@ramirez2018]. A Pareto made from that database ranks the 18% that appeared. If every cause were left out in the same proportion, the order would still be right. There is no reason to assume so. What gets reported most is what is visible, what brings no punishment and what has a ready field on the form.

In the same hospital, the reporting rate went from 0.39 to 3.4 per thousand days of stay in three years. The number of reports followed the safety workshops. The study itself reads the increase as a sign of a better culture, and not of a more dangerous hospital [@ramirez2018]. Anyone looking at the bars alone would see a disaster.

::: exemplo Three questions for the bar that does not exist
**What do we repair without writing it down?** Jair tightens a screw in two minutes and moves on. It never becomes a line.
**Who would get into trouble by writing it down?** A light bump in the yard vanishes from the sheet if it is taken out of someone's wages.
**Which complaint has no field on the form?** "The driver did not wait for me to sit down" is neither door, nor tyre, nor engine.
:::

## Those who are not in the data are not in the queue
Omission has a direction. Joanne Goldman and colleagues have begun a study of this in Canada. Their starting point is that harm to patients falls more on certain groups, and that reporting systems were not designed to see that inequality; they may even hide it or reinforce it [@goldman2025]. It is a protocol, with results still to come. The question is already useful.

Think of the garage. The access lift for wheelchairs failed three times in the quarter, two hours in all. In the list by times, it comes behind the display. In the list by hours, too. In any Pareto made for the fleet as a whole, it is last, because few people use it. And few use it, in part, because it fails.

Here the law decides before the chart. Brazil's inclusion law, Lei Brasileira de Inclusão, determines in articles 46 and 48 that public transport vehicles in operation must be accessible, to guarantee their use by everyone, and secures the right to transport on equal terms [@lei13146]. An obligation does not compete for money with a convenience. The lift leaves the queue by the same door as the brakes.

::: definicao Outside the queue
An item leaves the ranking when its consequence cannot be traded for hours or money: risk to life, a right guaranteed by law, harm that cannot be undone. It gets its own owner and deadline. The list of these items is short, written beforehand and signed by somebody who can be held to account. If everything goes into it, it protects nothing.
:::

Medicine lives with this dilemma in rare diseases. About 80% of people with a rare disease have one of 149 diseases. Alexandra Berger and colleagues examined German medical education and recommend that it include the most frequent of that group, since not everything fits. The argument is sensible, and the study itself acknowledges the limit: the ultra-rare ones stay outside [@berger2024]. For the other 20%, a well-calculated priority has the face of a closed door. Pareto helps to spend the first budget well. Somebody has to answer for the second.

## "Split my bar into three"
A trading centre that buys flowers from small farms and delivers to florists lost 270 thousand reais in one half-year. The case is fictional, and the numbers are invented. This is the chart that was going to the directors on Thursday.

| Cause | Loss (thousand R\$) | Share |
|---|---|---|
| Cold room | 96 | 36% |
| Picked at the wrong point | 70 | 26% |
| Transport | 60 | 22% |
| Cancelled order | 44 | 16% |

On Tuesday, Gaspar, who looks after the cold room, asks for a correction: "the cold room is three different faults. Compressor, 38. Door left open, 33. Sensor, 25. Whoever fixes one does not fix the other". Berenice, who built the sheet, redraws it. The new first bar is picking, with 70.

The trouble is that picking has nobody in the room. It is done by 37 families, and the fix is already in the minutes: take money off the payment for any flower that arrives too open.

### Gaspar is right, and that does not settle it
His argument is the one in this lesson: a cause that is fixed in three ways is three causes. He also has a reason he did not mention. Last half-year, the first bar was his, and the meeting ended with the sentence "maintenance is not coping". Nobody asked about the compressor, which is 14 years old.

Berenice has a reason too for wanting to finish quickly. This is the third version of the sheet, and any change made after seeing the order looks like a fix. She goes to Honorina, who receives the flowers and talks to the farms every day. "Take money off whom?", asks Honorina. "Of the 70, about 34 come from people who joined this year and never received the table with the picking point. Another 21 were in the week of the rain."

Berenice then applies the same knife to every bar: **split when the fix and the person who fixes it change**.

| Cause, with the same cut | Loss (thousand R\$) |
|---|---|
| Cancelled order | 44 |
| Compressor | 38 |
| Wait at the dock | 36 |
| New farms with no guidance | 34 |
| Cold room door left open | 33 |
| Sensor | 25 |
| Unsuitable box | 24 |
| Week of rain | 21 |
| Fragile variety | 15 |

The new leader is a line nobody was discussing: cancellation, which did not split because it has a single rule, owned by sales. And the distance between the first few is so small that the order decides almost nothing. What decides is the price of each fix. A door spring costs 6 thousand and goes after 33. A visit to the new farms costs less.

**The price of the choice.** The handsome chart, with one tall bar, died. The directors wanted a culprit and received nine lines. Sales, which had thought the meeting was about other people, left annoyed. Gaspar won the split and lost his cover: the 14-year-old compressor is now on the list under its own name, and the open door is a habit of his team.

### Choosing the rule after seeing the result
Nobody here lied. Linda Babcock and George Loewenstein reviewed studies in which people judged what was fair in a dispute. The judgement leaned towards their own side, and part of that came from weighing the information selectively. The bias appeared in the laboratory and also in pay negotiations between teachers' unions and school boards in Pennsylvania. There were ways to reduce it [@babcock1997]. We read the abstract. These are negotiations, and not charts. The bridge is ours: a category cut is a decision about who pays, and each person finds natural the cut that spares them. Berenice included, in her hurry to finish.

That gives a working order. Write the rule for the cut before the totals, as the completed sheet asks. If somebody contests it later, the challenge is welcome on two conditions: it applies to every bar, and both versions stay on the back.

::: exercicio A bar asks to leave the stage
A haulage company's delays, in hours: sorting 80, traffic 65, wrong address 55. The head of sorting asks to split her bar into "conveyor" (45) and "label reading" (35). Traffic would move to first place. The drivers, who are contractors, are not at the meeting. What do you answer, and what do you do with the other bars?
:::
::: solucao
"The split makes sense if the person who fixes the conveyor is not the one who fixes the reading. I will apply it, and I will put the same question to the other two. In traffic, I want to separate routes we planned badly from streets that were blocked. In addresses, what came wrong from the customer and what we typed wrong. I will show both versions, say that the rule changed after we saw the order, and bring in one of the drivers before deciding anything about them."

**Marking, from 0 to 5.** Accepts what is right in the request (1). Applies the same cut to every bar (1). Says that the rule changed after the order and keeps both versions (1). Notices who would rise to the top without being present, and invites them (1). Does not accuse the head of sorting of a manoeuvre (1).
:::

**One step up.** A principal watches who ends up with the first bar after each change of cut; if it is always somebody outside the room, there is a problem with the list. A director remembers how she received the last one. She asked the tallest bar "why are you not coping?", and taught every manager to arrive with a knife.

## The first bar shrank, and the others "grew"
The engine was repaired. In the next quarter it costs 0, and the rest stays the same: tyre 20, door 18, display 5. Total, 43. The new chart shows the door with 42% of the hours. In the previous one, it had 17%.

The wrong headline writes itself: "door problems more than double". The door cost the same 18 hours. What fell was the total. A percentage is a fraction, and the denominator changed.

So, when comparing two periods, use **hours**, side by side, on the same scale, and keep the order of causes from the first chart. Reordering the second makes the reader compare positions, and position is the weakest information in the figure. A percentage serves within a period. Between periods, it misleads.

There is a natural end to the method. After a few repairs, the bars look alike. The flattened chart looks like a failure and is a sign of success: the large causes are gone. From there on, tackling one cause at a time yields little, and the question becomes what they all have in common, such as the age of the fleet or the time spent on training.

## Yesterday's winner may not be tomorrow's
Setting priorities by the past assumes that it repeats itself. Sometimes it does, and sometimes it does not.

The review by Joost Wammes and colleagues of high-cost patients gathers 55 studies. The top 10% concentrated 68% of the spending in a year. The following year, only 24% to 48% of those people were still in the group [@wammes2018]. A programme that picks this year's most expensive will follow many people whose spending would fall on its own. Avoidable spending was estimated at 10% at most. It is the difference between weight and removable share, measured across health systems. This automatic fall has a name and is dealt with in [aula:dmaic].

In software, there is a more surprising case. Norman Fenton and Niclas Ohlsson studied two releases of a large commercial system. A few modules concentrated most of the defects found in testing. A few concentrated most of the defects in use. And they were not the same ones. The modules with most defects before release were among those that gave least trouble afterwards, and the reverse was true as well [@fenton2000].

One possible explanation is that the most tested had their defects removed. Whatever the reason, the manager who ranks by defects found in testing and orders reinforcement at the top is protecting those already protected. The replication by Tihana Galinac Grbac and colleagues, years later, in another system, confirmed the concentration and warned that there is still no good way of predicting where it will fall [@grbac2013].

## Does settling the small ones prevent the big ones?
There is a tradition that disagrees with this lesson, and it deserves a hearing. In the 1930s, Herbert Heinrich proposed that serious accidents are preceded by many minor ones, in a more or less stable proportion, and that the causes are similar. The image is a pyramid. If it is right, tackling the frequent is a way of preventing the serious, and Jair has a better argument than he thought.

Two large studies tested parts of this. Patrick Yorio and Susan Moore used data from more than 25,000 mines in the United States over 13 years. More minor incidents at a mine were linked to a higher chance of a death there in the following years, and the triangle shape appeared, depending on how severity was defined [@yorio2018]. Pablo Marshall and colleagues examined more than 50,000 companies in Chile over 28 months. The fixed proportion was rejected by the statistics, by a difference so small that, in practice, the pyramid serves [@marshall2018]. The authors recall that a fall in minor accidents has not always been followed by an equal fall in serious ones.

What remains: the frequent is a good **signal** of the general state of a place. That is different from being the **cause** of the serious. Reducing cut fingers does not prevent an explosion, if the explosion has another mechanism. For the garage, the question is concrete. Do a door that fails and an engine that fails have something in common, such as postponed maintenance or poor parts? If they do, treating what they share settles both. If they do not, a door is only a door.

## Multiplied numbers that are not numbers
When measures are missing, many people give scores from 1 to 10 for severity, frequency and difficulty of detection, multiply the three and sort the result. The method is common in the car industry and has a name: risk priority number.

John Bowles showed why this is flawed. The scores are **ranks**: 8 is more serious than 4, and nothing guarantees that it is twice as much. Multiplying assumes that it is. The final scale, from 1 to 1,000, has enormous holes, because many values cannot come out of products of 1 to 10. Very different items tie. And a change of one point in one score can move the result a little or a lot, depending on the other two [@bowles2003].

::: exemplo The same 120
A failure with severity 10, frequency 3 and detection 4 is worth 120. Another with severity 2, frequency 10 and detection 6 is worth 120. The first can kill and is rare. The second is a daily nuisance. The Pareto chart of these scores puts them side by side, with bars of the same height.
:::

Louis Anthony Cox found problems of the same kind in coloured risk matrices. They can give a higher score to a smaller risk, and, when frequency and severity move in opposite directions, they can be worse than drawing lots [@cox2008]. That opposite direction is precisely the garage's: what happens a lot lasts a short time. Nijs Jan Duijm, more conciliatory, accepts matrices that are built with care and proposes, as an alternative, a diagram with continuous scales [@duijm2015, p. 2-3]. The full conversation is in [aula:matrizrisco].

The practical rule fits on one line: if a measure exists, use the measure. Hours are awkward to collect and honest. Scores are quick and invent precision.

## The slogan quoted without checking
Barry Boehm and Victor Basili published in 2001 a list of ten statements about software defects. Three have the form of a Pareto. About 80% of avoidable rework comes from 20% of the defects. About 80% of the defects come from 20% of the modules, with studies between 60% and 90%. And about 90% of downtime comes from at most 10% of the defects; in nine products of one large company, 0.3% of the defects accounted for close to 90% of the downtime [@boehm2001, p. 135-136].

The third is the most useful and the least repeated. It is the story of the engine: almost all defects are doors, and a handful are engines. If a team's work list is sorted by number of tickets, it is optimising the part that does not bring the system down.

The second became a slogan and lost its range. Those who say "80% of the defects are in 20% of the files" usually erase the "between 60 and 90" and the question of what a defect is. Walkinshaw and Minku's hundred systems show that the unit decides [@walkinshaw2018]. The sentence is still useful as a hypothesis to check in your own system. As an argument for cutting tests on the other 80% of the files, it is dangerous.

Something similar happens in retail, and the reason can be seen with no model at all. Observe identical customers for a week: some buy, others do not, and the list already looks concentrated. Observe them for a year, and the difference almost disappears.

## The end of the list can be the business too
In selling products, cutting the bottom 80% once looked like the natural decision. Erik Brynjolfsson, Yu Jeffrey Hu and Duncan Simester compared the channels of a single retailer. Online, sales were less concentrated than in the catalogue, **even** with the same products and prices. In the printed catalogue, the 80% of products that sold least made up 43% of sales; online, 47% [@brynjolfsson2011, p. 13]. Search and recommendation tools were associated with a larger share for niche products [@brynjolfsson2011].

So the concentration was not a property of the products. It depended on what it cost to find them. Change the environment, and the curve changes. Anyone who had removed the slow sellers on the basis of the old catalogue would have cut what search would make grow.

The lesson holds outside retail. A report that nobody opens may be useless, or may be hidden in a menu. Before retiring the end of the list, ask whether it is small for lack of value or for lack of a path.

## When the list becomes a target
Suppose management starts to hold the workshop to account for engine hours. In two months, they fall. Look closely. The bus goes back on the road in two hours, stops again the next day, and each stop is short. Engine hours fell, and people are still at the stop.

Nobody cheated. The workshop responded to what was measured. A chart used to **understand** survives this pressure better than a chart used to **demand**, because in the second case everybody has a reason to choose the category, the start time and what counts as a stop.

Three rules hold back a good part of the problem. A stop by the same bus, for the same cause, within 48 hours, is the same stop. The start time is that of the driver's report, and not of arrival at the workshop. And the measure of those who wait, such as journeys not made, stays alongside, collected by another department. The rules are the lesson's suggestion, and the third protects most: it is hard to improve one number without improving the other.

## The "trivial" ones have names
Go back to the end of the meeting. Jair asked whether he would go on replacing doors for another three months, and the answer was yes. This is the part of the method that manuals skip. Every priority creates a de-prioritisation, and it falls on somebody.

The word weighs. In many companies, whatever ended up below the 80% line starts to be called noise. So does the work of those who look after it. The person who keeps sixty doors working makes the fleet run while the money goes to the engine. If he stops, the door becomes the first bar within a week.

There is a second, slower effect. The cause that never reaches the top is never repaired. Small in each quarter, it may be the largest sum over five years. Eighteen hours a quarter is 360 in five years, and more than a thousand door replacements in the hands of the same team.

Three inexpensive commitments reduce the harm. They are proposals of this lesson.

- **A written review date**, as Jair asked. Without a date, "later" means never.
- **A small share of the money**, for example a tenth, for whatever the workshop chooses. It knows two-hour repairs that no chart shows.
- **A counter of years.** If a cause has been on the list for eight quarters with no action, it goes up for a decision, whatever the size of the bar.

::: debate Is it worth ranking, or is it better to repair everything little by little?
**In favour of concentrating.** Money spread thin finishes nothing. One whole repair to the engine gives back more buses than four half-finished repairs.

**In favour of spreading.** What is cheap and certain should be done now, wherever it is on the list. The budget sum showed three small repairs beating the large one. And many small improvements teach the team to improve.

**Where each is right.** Concentrate when the repair only works whole and when the same person would have to handle everything. Spread when the repairs are independent, cheap and done by different people. The chart does not settle this choice, because it knows neither the price nor anybody's diary.
:::

# agora
## Exercises, from the sheet to the money
::: exercicio 1. Redo the order
A library recorded a semester's complaints: noise, 80 cases, 5 minutes each; slow computer, 30 cases, 40 minutes; book not found, 15 cases, 60 minutes; toilet closed, 2 cases, 3 days each. Sort by times and by time. Which case should not be on the list?
:::

::: solucao
**By times:** noise, computer, book, toilet. **By time, in minutes:** computer, $30 \times 40 = 1200$; book, $15 \times 60 = 900$; noise, $80 \times 5 = 400$. The toilet adds up to 6 days; with 10 opening hours a day, that is 3,600 minutes, and it leaps to first place.

It also changes in nature. The other three measure one person's time. The closed toilet affects everyone in the building, and may drive out those who have a health condition, a small child or a whole shift of study ahead. It is a candidate for leaving the queue. If it stays, the right weight is people times time.
:::

::: exercicio 2. Build whichever winner you like
Stops of a system, in hours: database 24, network 20, expired certificate 9, full disk 9, release error 18. (a) Join categories so that "lack of routine" comes first. (b) Split so that the network comes first. (c) Which of the versions would you defend?
:::

::: solucao
**(a)** Expired certificate and full disk are forgotten routine tasks: 18. Add release error, saying that a checklist was missing too: 36. "Lack of routine" wins. **(b)** Database can be "slow query", 13, and "out of space", 11. The network comes first with 20. **(c)** Use the repair criterion. Certificate and disk are settled by the same alarm: joining them is fair, 18. Release error calls for something else and stays separate, 18. Database is split only if the two cases have different repairs. The answer depends on opening the cases, and not on preferring a version. Notice that none of the changes was a lie.
:::

::: exercicio 3. What concentration is this?
In a power law with $a = 1.5$, what share of the effect falls to the top 10%? And to the top 1%? Compare with the 68% and 24% of the review of health spending.
:::

::: solucao
The exponent is $(1.5 - 1)/1.5 = 1/3$. So $W(0.1) = 0.1^{1/3} \approx 46\%$ and $W(0.01) = 0.01^{1/3} \approx 22\%$. The health data have 68% in the 10% and 24% in the 1%. The very top looks like the model, and the middle is much more concentrated. To get 68% in the top 10%, the exponent would have to be $\log_{10}(1/0.68) \approx 0.167$, and the top 1% would then have 46%, almost twice what was observed. A single number does not describe the distribution. Conclusion: use the model to understand the idea, and the data to decide.
:::

::: exercicio 4. The turning point
Two causes. Alpha: 40% of the cases, 20% of the cost. Beta: 15% of the cases, 50% of the cost. With weight $w$ for cases and $1-w$ for cost, when does Alpha win? What would you say to someone who proposes $w = 0.5$?
:::

::: solucao
Alpha wins if $0.40w + 0.20(1-w) > 0.15w + 0.50(1-w)$, that is, $0.25w > 0.30(1-w)$, and $w > 0.30/0.55 \approx 0.545$. With 0.5, Beta wins, by 0.325 to 0.30. The margin is small. I would say two things. The half-and-half weight looks neutral and is a choice: it states that one point of share in cases is worth the same as one point in cost. And the decision changes at $w = 0.55$; if nobody can defend 0.50 against 0.55, the score does not decide. Go back to the two lists and discuss the consequence.
:::

::: exercicio 5. Prove it or knock it down
"If cause A is ahead of B in two separate quarters, in hours per stop, then it is ahead when the two are joined." True or false?
:::

::: solucao
False. A counterexample. First quarter: A has 2 stops of 10 hours on average, and B, 20 stops of 9. Second: A has 20 stops of 2 hours, and B, 2 stops of 1. A wins in both, 10 against 9 and 2 against 1. Joined: A has $(20 + 40)/22 \approx 2.7$ hours per stop, and B, $(180 + 2)/22 \approx 8.3$. B moves ahead. The joint average depends on how many stops each quarter had.

For **sums** of hours, the statement is true: if $A_1 > B_1$ and $A_2 > B_2$, then $A_1 + A_2 > B_1 + B_2$. It is one more reason to rank by total and keep the averages for diagnosis.
:::

## A qualifying case: Banco Alameda's list
::: exercicio 6. Where to put the only team
Banco Alameda is fictional, and so are the numbers. There is one team free for a quarter to reduce incidents. The support department brought this table for the half-year.

| Cause | Incidents | Hours stopped | Customers affected per incident |
|---|---|---|---|
| Password and access | 420 | 210 | 1 |
| Slowness in the app | 90 | 180 | 4,000 |
| Failure in Pix, the instant payment system | 6 | 9 | 250,000 |
| Internal report late | 60 | 300 | 15 |
| Screen reader does not work | 11 | not measured | not measured |

Other facts:

- Support argues for starting with passwords: "they are 72% of the tickets".
- One of the six Pix incidents lasted 6 of the 9 hours.
- "Slowness" brings together two screens and three versions of the app.
- The ticket system requires the password in order to open a ticket.
- The 11 complaints about the screen reader, used by blind people, came by letter and through the ombudsman.
- Halving the password cases costs two weeks. The other repairs have no estimate.

Write one page for the board: the order you propose, what leaves the queue, what is not known and how the team uses the twelve weeks.
:::

::: solucao A defensible proposal, with comments
**The order depends on the weight, and the right weight is people times time.** Assuming that the average duration holds for each incident: password, 210 person-hours. Report, $300 \times 15 = 4500$. Slowness, $180 \times 4000 = 720000$. Pix, $9 \times 250000 = 2250000$. The list turns upside down: the one with 72% of the tickets becomes last among those measured. The sum is rough, because slowness is not a complete stop. If it troubles people a tenth as much as a stop does, Pix leads by even more.

**The caveat about Pix.** One incident concentrates 6 of the 9 hours. Without it, 750,000 person-hours are left, and Pix ties with slowness. The lead is likely, and not certain. Six cases are few: read the six, instead of counting them.

**What leaves the queue.** The screen reader. Without it, blind people cannot use the bank. Brazil's inclusion law also deals with accessibility in digital services, and the legal department should say what applies and by when. The number 11 does not measure the problem: the complaints came by letter because the ordinary channel did not work for those complaining.

**What is not known.** Those who cannot get in do not open a password ticket, because the system requires a password. The 420 may be too few. "Slowness" may be a single screen. The price and the chance of almost every repair are missing.

**The twelve weeks.** Weeks 1 and 2: the password repair, cheap and certain, which gives time back to support. In parallel, one person reads the six Pix cases and another tests the app with people who use a screen reader, paying them for that work. Week 3: a decision with these findings. Weeks 4 to 12: Pix or the slowest screen, depending on what was found. **Price:** the internal report goes on running late, and its department needs to hear that now, with a review date. **What would change the order:** a demand from the regulator, or the discovery that the six Pix cases came from outside the bank.

**Another answer holds up:** all twelve weeks on Pix, without the password, if the team loses a lot by changing subject. What does not hold up is opening with "72% of the tickets" and stopping there.
:::

| Criterion | Weak | Good | Excellent |
|---|---|---|---|
| Weight | Uses the count | Calculates person-hours | States the assumption and tests the order |
| Data | Accepts the table | Notices the 6-hour case | Shows who cannot appear in the data |
| Rights | Screen reader in last place | Takes it out of the queue | Explains why 11 does not measure it and involves those who use it |
| Decision | "Start with the largest" | Combines cheap and serious | Gives a price, a date and what would change the order |

## A research project that fits in one semester
**Question.** How often does the first cause of a published Pareto stay first when the count is replaced by the consequence?

**Method.** A review of Brazilian dissertations and articles that give, in the same table, quantity and time or cost per cause. The national thesis database returned 90 results for "diagrama de Pareto" in our search of 28 December 2026. Define beforehand the inclusion criteria and what counts as a tie.

**Data.** For each table: number of categories, total cases, the order under both measures and the weight of the largest case, when given. Two people extract separately.

**Analysis.** The proportion of changes in first place, with an interval. Relate it to the ratio between the largest and the smallest average consequence. This lesson's prediction is that changes grow with that ratio.

**Threats to validity.** Those who publish both measures may already distrust the count. Academic work shows cases that went well. And a cost estimated by the company itself carries the interest of whoever estimated it.

**Ethics.** The works are public. Criticise tables, and not people, and tell the authors if you find an error that changes the conclusion.

# lembrar
## What is in dispute today
**Is concentration a law or a habit of looking?** Juran said he had recognised a universal pattern [@juran1974, p. 2]. Studies of software find concentration again and again [@grbac2013]. Ramanan and colleagues show an uneven case that does not obey the proportion [@ramanan2020], and Clauset and colleagues rule out the power law where it looked safest [@clauset2009]. The positions settle like this: inequality is common, the proportion of 80 to 20 is not, and the exact mathematical form needs a test.

**Can you act on the top?** Knowing that few modules concentrate defects only helps if they can be pointed out **beforehand**. Fenton and Ohlsson, Grbac and colleagues, and Walkinshaw and Minku reach the same warning by different paths: basic measures do not point well [@fenton2000; @grbac2013; @walkinshaw2018]. Boehm and Basili are more optimistic and list factors that usually help in each context [@boehm2001, p. 136].

**Is adding different consequences technique or politics?** People who work with risk have argued for years over whether it is worth keeping scores and colours, with adjustments [@duijm2015], or whether they can make the decision worse [@cox2008]. The lesson takes the side of showing both lists and discussing the trade aloud. That costs a longer meeting. The single score shortens it and hands the choice to whoever made the spreadsheet.

## Three open questions and how to investigate each
::: aberto Does what is missing from the data change the order?
**Why it is open:** the omission is known to be large [@ramirez2018], and a study under way asks how it is spread among groups of patients [@goldman2025].
**Method:** compare, in the same place and period, the list made from reports and the list made by direct observation of a sample of shifts.
**Data:** the same categories in both methods, with the omission rate of each.
**Threat:** being observed changes behaviour, and costly observation covers few days.
**What would change the conclusion:** if the omission is similar in every category, the order from the reports serves, even with the totals wrong.
:::

::: aberto Do people decide better with the uncertainty on the chart?
**Why it is open:** Wilkinson's article proposes revisions to the drawing to improve diagnosis [@wilkinson2006]. We did not find, in this search, an experiment comparing the decisions taken with each version.
**Method:** a randomised experiment. Half receive the ordinary chart, and half receive the chart with the firmness of the lead written alongside.
**Data:** the choice made, the confidence stated and the regret after seeing the next quarter simulated.
**Threat:** those who take part with no money at stake may take more risks.
**What would change the conclusion:** if the choices are the same, the phrase "88 in 100" serves honesty, and not the decision.
:::

::: aberto What happens to the causes that never reach the top?
**Why it is open:** the studies read here look at the start of the list. We did not find, in this search, one that follows its end for years.
**Method:** follow one organisation's quarterly lists for five years.
**Data:** the accumulated cost of each cause, how many quarters it waited and who looked after it.
**Threat:** categories change names along the way; a table of correspondence will be needed.
**What would change the conclusion:** if the accumulated cost of the small ones is less than that of a single large one, waiting was the right choice.
:::

## Take this to Monday
Faced with a Pareto chart, yours or somebody else's, ask eight questions:

1. What is one case, and can a case appear twice?
2. Who defined the categories, and was it before seeing the totals?
3. The height of the bar is a consequence for whom?
4. How much of the first bar comes from a single case?
5. What is not here because nobody wrote it down?
6. What left the queue, and who answers for it?
7. How much of this bar can be removed, at what price, with what chance?
8. Who will go on with the work of the small bars, and until when?

**When not to use it.** With fewer than about twenty occurrences, read each case. When the categories are mixed, tidy the sheet before drawing. When the decision is about a rare and serious risk, a short past does not teach. And when the money already has an owner, do not ask for a chart to confirm it: somebody in the room replaced sixty doors this quarter and will know.
