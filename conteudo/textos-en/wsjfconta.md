# ideia
## Three different doubts fit into the question "does the order hold?"
The first pass nudged the scores and saw first place change hands. That gesture answers one doubt out of three, and each has its own test and its own repair.

::: definicao A stable order, in three senses
**Stable to noise.** The order holds when each score varies as much as it usually varies among well-informed people.
**Stable to scale.** The order holds when the labels of the scores change and the opinions do not.
**Stable to model.** The order holds when the formula is swapped for another that can also be defended.
:::

| Doubt | Question | Test | Repair |
|---|---|---|---|
| noise | would another team give these scores? | vary the scores, or keep each person's vote | more votes, or accept the tie |
| scale | does the winner depend on the labels? | change the labels, keeping the order | measure in real units |
| model | is division the right sum here? | compare with what the formula assumes | take out of the formula whatever does not fit |

The third doubt belongs to the neighbouring lesson, [aula:wsjf]: deadlines, dependencies, two teams. Here we deal with the first two and with a fourth question, which almost nobody asks: **if the order is wrong, what does it cost?** The answer tends to be reassuring, and may bring the meeting to a close.

## A score says who comes first, and division asks for more than that
Sunny Vale uses the scale 1, 2, 3, 5, 8, 13, 20. What does the 8 mean? If it means "more than 5 and less than 13", the score is **ordinal**: it keeps the order and nothing else. If it means "eight times the unit", it is a **ratio** measure, like kilos or pounds.

The difference comes from measurement theory, and the classification into four types of scale is S. S. Stevens's, from the 1940s. The criterion is a question: which changes of numbers leave everything you know intact? With kilos, you may only multiply by a constant, as when you move to grams. With an ordinal score, any change that keeps the order will do. A statement is **meaningful** when it stays true after every permitted change [@velleman1993, p. 65-66].

"Enrolment has 2.67 and parking has 2.60" is meaningful if the scores are ratio measures. If they are ordinal, changing the labels may reverse the sentence, as the example of the buses and the nursery did. What is left, then, of a table of scores?

::: teorema What a table of ordinal scores guarantees
Two requests have delay scores $c_1, c_2$ and size scores $p_1, p_2$, on two ordinal scales. Request 1 wins on the ratio **under every** change of labels that keeps the order if, and only if, $c_1 \ge c_2$ and $p_1 \le p_2$, with at least one of the two inequalities strict.
:::

::: demonstracao
**If.** A change that keeps the order keeps $c_1 \ge c_2$ and $p_1 \le p_2$. With positive scores, $c_1/p_1 \ge c_2/p_2$, and the difference is strict if either of the two is.

**Only if.** Suppose the condition fails and the requests do not have both scores equal. Then either request 2 is the one with the advantage on both scores, and always wins by the first part, or there is a conflict. In a conflict, say $c_1 > c_2$ and $p_1 > p_2$. Choose labels in which $c_1$ is worth 100 times $c_2$ and $p_1$ is worth 1.01 times $p_2$: request 1 wins. Now choose 1.01 for delay and 100 for size: request 2 wins. Both choices respect the order of the scores. The case $c_1 < c_2$ and $p_1 < p_2$ is the same, with the roles swapped.
:::

Apply it to the council, on the original scale:

| Pair | Delay | Size | Who wins under any labels |
|---|---|---|---|
| enrolment and tree care | 8 against 5 | 3 against 5 | enrolment |
| parking and tree care | 13 against 5 | 5 against 5 | parking |
| enrolment and parking | 8 against 13 | 3 against 5 | nobody: the labels decide |

The table **knows** that tree care comes last, provided the opinions are right. And it knows nothing about the first two. The 2.67 against 2.60, which looked like a narrow victory, is a question with no answer on that scale.

```svg alt="Plane with three points. Enrolment and parking point to tree care with green arrows. Between the two there is a dashed line with a question mark" legenda="Upwards, more delay; to the right, more size. A green arrow links whoever wins on any scale. The yellow line marks the pair the table does not decide."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#e6edf3" text-anchor="start">Above and to the left wins without argument</text><path d="M50 46V236H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="250" y="190" width="134" height="46" fill="#34d399" opacity=".14"/><path d="M128 138L238 184" stroke="#34d399" stroke-width="3"/><path d="M243 188l-12 1 5 -10z" fill="#34d399"/><path d="M250 92V174" stroke="#34d399" stroke-width="3"/><path d="M250 183l-6 -11h12z" fill="#34d399"/><path d="M126 122L238 82" stroke="#facc15" stroke-width="3" stroke-dasharray="6 6"/><circle cx="118" cy="132" r="9" fill="#6aaeff"/><circle cx="250" cy="78" r="9" fill="#f472b6"/><circle cx="250" cy="194" r="9" fill="#a9b7c6"/><text x="60" y="160" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">enrolment</text><text x="266" y="83" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">parking</text><text x="266" y="212" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">tree care</text><text x="70" y="78" font-size="15" fill="#facc15" text-anchor="start">? the labels decide</text><text x="56" y="58" font-size="15" fill="#a9b7c6" text-anchor="start">more delay</text><text x="384" y="258" font-size="15" fill="#a9b7c6" text-anchor="end">more size</text><text x="20" y="282" font-size="15" fill="#a9b7c6" text-anchor="start">Green arrows: order guaranteed on any scale.</text></svg>
```

The theorem gives scores an honest use. Draw the requests on a plane, with delay going up and size going right. Whoever is above and to the left of another wins without argument. The remaining pairs need conversation, measurement or luck.

## The argument of those who disagree: the ban does not work
If scores are ordinal, is dividing them forbidden? Stevens suggested that the type of scale says which sums are allowed. The rule made its way into many textbooks. Paul Velleman and Leland Wilkinson gathered the objections, some from giants of statistics such as Frederic Lord and John Tukey, and concluded that using Stevens's types to choose or forbid methods is inappropriate and often wrong [@velleman1993, p. 65].

Three of their arguments are useful in a prioritisation meeting.

- **The type is not glued to the number.** In a raffle, ticket 126 was a name for someone checking whether she had won, and became a count when she remarked that there did not seem to be 126 people in the room. The type depends on the question [@velleman1993, p. 69].
- **Pure theory does not decide alone.** Experience shows "forbidden" sums that give results useful for deciding [@velleman1993, p. 68].
- **Demoting throws information away.** Tukey observed that imperfect data treated as mere orderings lose whatever quantity they had [@velleman1993, p. 67].

::: debate May you divide scores?
**You may not.** A score of 4 is not twice a score of 2. The winner changes with the labels, and the minutes hide it.

**You may, if it works.** Whoever uses the scale 1, 2, 3, 5, 8 is saying that the steps grow. There is a rough idea of proportion in there. The right question is an empirical one: is the order that comes out of the sum better than the one from the conversation?

**Where each side is right.** To state that a request **won**, the rigour of the first applies: outside dominance, the table proves nothing. To **begin** a conversation, the second applies: an imperfect sum, repeated in the same way for everyone, brings disagreements to light. The mistake is to use the licence of the second and speak with the certainty of the first.
:::

This lesson takes a practical position. Divide, look at the result and ask the two questions: if we change the labels, does it change? With one step of disagreement, does it change? Whatever survives both may go into the minutes.

## One step is worth some 60%, and that explains the shock
Why did tree care, with a ratio of 1.00, win some rounds? Look at the steps of the scale as proportions: 2.0; 1.5; 1.67; 1.60; 1.62; 1.54. As a geometric mean, each step multiplies by 1.65.

Now add up the effects. If delay goes up one step and size goes down one, the ratio is multiplied by something close to $1.65^2 = 2.7$. If everything goes wrong, it is divided by the same amount. So the ratio of a request can wander over a range whose top is some seven times its bottom. That is what the heat map in the first pass showed for enrolment: from 1.00 to 6.50.

The scale with wide steps was made to avoid arguments over 6 or 7, and that is a virtue when estimating. The price appears when ordering. **A difference smaller than one step does not exist on the scale, and the division manufactures it.** Seven levels on each score generate 49 pairs and 39 different ratios. The calculator hands 39 positions to someone who could say only seven things.

## Neighbours that get confused with this subject
| Name | What it asks | Where it is |
|---|---|---|
| sensitivity to the scores | does the order change if a score varies? | here |
| sensitivity to the weights | does the order change if a criterion counts for more? | [aula:ponderar] |
| calibration | do your 90%s happen 90% of the time? | [aula:faixa] |
| reliability | do different people give the same score? | here, in the part on votes |
| validity | does the score measure what it claims to measure? | [aula:wsjf], in challenging the inputs |

Reliability and validity part company in a cruel case: five people may agree on a wrong number. Nudging the scores measures the first. Nothing in this lesson repairs the second. Harvey Goldstein and David Spiegelhalter said as much about schools and hospitals: no statistical juggling makes up for data that are inadequate or lack integrity [@goldstein1996, p. 389].

# imagine
## What the scales show, and the defect they do not have
**Where it is right.** The wobble is the fault of neither the orange nor the apple. It belongs to the instrument. Weighing again shows how large it is, and any difference smaller than that does not separate the fruit.

**Where it misleads.** The scales wobble equally in both directions, and that is why the average of many weighings settles the matter. The scores of a meeting carry another kind of error. If everyone heard the director say "this is urgent", ten people will err upwards together. Weighing ten times does not help when somebody's hand is on the pan.

**What it hides.** An error that hits both fruits in the same way does not spoil the comparison. If the scales read 10% too high for everything, the apple is still ahead of the orange. The "Read it line by line" part shows that the ratio has the same protection, and where it fails. Nor does the kitchen say what is at stake. For a pie, it makes no difference which one weighs more. Before buying better scales, ask what changes in the pie.

# preveja
## The thousand rounds were a draw, and the full count gives another score
Íris's test used a thousand draws. There is a way to do it without luck. Each score has three possible values, and there are six scores. That gives $3^6 = 729$ combinations, all equally likely. They can all be listed.

```python rodar
from itertools import product

scale = [1, 2, 3, 5, 8, 13, 20]
scores = {"enrolment": (8, 3), "parking": (13, 5), "trees": (5, 5)}


def near(score):
    i = scale.index(score)
    return scale[max(0, i - 1) : i + 2]


def count_wins():
    wins = dict.fromkeys([*scores, "tie"], 0)
    options = [near(n) for pair in scores.values() for n in pair]
    for a, b, c, d, e, f in product(*options):
        ratios = [a / b, c / d, e / f]
        top = max(ratios)
        if ratios.count(top) > 1:
            wins["tie"] += 1
        else:
            wins[list(scores)[ratios.index(top)]] += 1
    return wins


board = count_wins()
total = sum(board.values())
print("combinations:", total)
for name, n in board.items():
    print(f"{name}: {n} ({n / total:.0%})")
```

Read slowly, because there is a surprise. Enrolment wins outright in 312 combinations, and parking in **314**. The one that leads the table by 2.67 to 2.60 loses the count by two. And in 71 combinations, one in ten, there is an exact tie for first place.

Where, then, did the 496 in the spreadsheet come from? The spreadsheet had to put someone first in the ties as well, and the usual habit is to keep whoever appears earlier in the list. Counting the ties that way, enrolment gets 377 of the 729, or 52%. The 496 in a thousand is within what luck does to that value. A decision that nobody took, the order of the rows in the spreadsheet, gave enrolment a lead it did not have.

**The tie-breaker was part of the result and was not written down.** This happens in real systems. When a list comes out of a tool, ask how it orders equal scores: by date, by code, alphabetically? Somebody is gaining by it, and probably does not know.

## Almost everyone thinks a small difference is still a difference
The 2.67 looks larger than the 2.60, and it is, as a number. The wrong prediction lies in assuming that the order of the numbers is the order of the things. How much of a difference can you count on?

A sum helps. Suppose each of the four scores of two requests is off by a factor: two thirds of the time, the true value lies between the score divided by $k$ and the score multiplied by $k$. Suppose too that the errors are independent. The chance that the runner-up is in fact the better one depends only on $k$ and on how many times larger the first ratio is than the second.

| First ratio ÷ second | error of 10% | error of 25% | error of 50% | error of 2 times |
|---|---|---|---|---|
| 1.03 | 44% | 47% | 49% | 49% |
| 1.2 | 17% | 34% | 41% | 45% |
| 1.5 | 2% | 18% | 31% | 39% |
| 2 | less than 1% | 6% | 20% | 31% |
| 3 | less than 1% | 1% | 9% | 21% |
| 5 | less than 1% | less than 1% | 2% | 12% |

The first row is enrolment and parking. With any realistic error, it is a coin toss. The last column is the most useful. If the loss per week may be wrong by a factor of two, which is not rare for a new product, a ratio **three times** larger still loses one time in five.

Turning the table round: to be 90% confident in the order of two requests, the leading ratio needs to be 1.3 times the one behind with an error of 10%; 1.8 times with 25%; 2.8 times with 50%; 5.9 times with an error of two times. Keep the numbers in the middle. They are a better guide than the 20% of the first pass, which was a choice made by the lesson.

::: limite What the table assumes
Independent errors, of the same size in all four scores and symmetrical in proportion. The standard deviation of the difference between the logarithms of the ratios is $2\ln k$, and the chance comes from the normal curve. If the same people underestimate every size, the true confidence is higher than the table's, for the reason the next part explains. If someone inflated a score on purpose, the table is of no use.
:::

## The longer the list, the less first place is worth
Another prediction fails: that a longer list gives a more convincing winner, because it beat more people. The opposite happens. Each extra competitor is an extra chance for someone to have been lucky.

Suppose items that truly differ, with each ratio 1.2 times the next. Add the same error as in the previous table. How often does the truly best one appear in first place? We made 60 thousand draws for each case.

| Items on the list | error of 25% | error of 50% |
|---|---|---|
| 2 | 66% | 59% |
| 3 | 58% | 47% |
| 5 | 55% | 40% |
| 10 | 55% | 38% |

The fall stops at about five items, because those far behind no longer have a chance of leaping to the front. If the items were stuck together, with no difference at all, the chance would be one in $n$: 10% with ten items. Your list is somewhere between the two situations.

This reading changes what gets said at the end of the meeting. "Item X is our number one priority" is a sentence that, with an error of 50% and five items like those in the table, is wrong six times out of ten. "Item X is among our best" is almost always true, and serves equally well for starting work.

There is a consequence for anyone celebrating or lamenting. First place tends to be taken by someone good **and** with the error in their favour. When the avoided loss is measured, it will tend to disappoint a little. The phenomenon has a sum of its own in [aula:vpl]. What matters here is the version for order: do not redo the whole queue because the first one disappointed, since the second would have disappointed too.

## Comparing looks safer than measuring, and has tricks of its own
The usual defence of relative scores is that people compare better than they measure. Magne Jørgensen tested comparisons of effort in software and found problems of their own: tasks tend to be judged more alike than they are, the similarity changes with the **direction** of the comparison, and asking for the difference gives a result distinct from asking for the ratio [@jorgensen2013]. We read the abstract of the article.

Put that together with our table. If people bring closer what is different, the sizes end up squeezed into the middle of the scale. The enormous request looks merely large, the tiny one looks merely small, and the ratios come out closer than they should. False ties appear between things that are not tied.

The correction costs little: instead of "how much bigger is this than that?", ask in both directions, at different moments. "B is how many times A?" and, ten minutes later, "A is what fraction of B?". If the answers do not fit together, you have measured your own $k$.

# rodar
## Keep the votes: consensus erases the information you are looking for
The one-step test assumes the same error for every score. The council's team had something better and threw it away. Dalva told us: "half of us said 3, half said 5". The minutes recorded 3. The disagreement, which was the best measure of the noise, vanished at the moment it became consensus.

The change fits on one line: **each person writes down their score before hearing the others, and all the scores go into the spreadsheet.** The agreed number still exists. Beside it stand the votes.

With the votes, you can ask Íris's question without inventing the size of the error: *if another five people similar to these had been in the room, who would come first?* The program below answers. It builds every group of five that can be formed by repeating people from the original group and works out the winner in each one. The technique is called the **bootstrap**, and here there is no draw, because with five votes every case can be counted. The votes are invented.

```python rodar
from itertools import combinations_with_replacement
from math import exp, factorial, log, prod

delay = {"enrolment": [5, 8, 8, 8, 13], "parking": [8, 13, 13, 20, 8], "trees": [5, 5, 8, 5, 3]}
size = {"enrolment": [3, 3, 5, 3, 5], "parking": [5, 5, 3, 8, 5], "trees": [5, 5, 5, 3, 8]}


def ratio(request, group):
    # geometric mean of the votes of the people in the group
    total_log = sum(log(delay[request][i] / size[request][i]) for i in group)
    return exp(total_log / len(group))


def count_wins():
    wins = dict.fromkeys(delay, 0)
    total = 0
    # groups of 5, with repeats, drawn from the same 5 people
    for group in combinations_with_replacement(range(5), 5):
        times = factorial(5) // prod(factorial(group.count(i)) for i in range(5))
        best = max(delay, key=lambda p: ratio(p, group))
        wins[best] += times
        total += times
    return wins, total


for request in delay:
    print(request, round(ratio(request, range(5)), 2))
wins, total = count_wins()
for request, n in wins.items():
    print(f"{request}: first in {n / total:.0%} of groups")
```

The result tells a different story from the first. Tree care never wins, because nobody put it near the front. The contest between the first two is still open, 57 to 43. And notice: with these votes, the geometric mean puts **parking** ahead. The score agreed in the room, 3 instead of a value between 3 and 5, had put enrolment in the lead.

Two warnings. Five votes are few, and the 57% is itself imprecise. And the sum sees only the disagreement among **these** people. If someone was missing from the room, such as whoever staffs the enrolment desk, no program knows it.

This is the method of a study about research money, which appears in the next part. There, the consequences were careers.

## What it costs to get the order wrong: the sum that deflates the argument
Dalva and Nuno are arguing over seven hundredths. Suppose, for a moment, that the scores were true quantities: losses per week and weeks of work. What would be the damage from choosing the wrong order?

The neighbouring lesson showed that swapping two neighbours changes the cost by $\lvert c_1 p_2 - c_2 p_1 \rvert$. Here:
$$ \lvert 8 \times 5 - 13 \times 3 \rvert = 1 $$
The whole queue, in the order enrolment, parking, tree care, costs $8 \times 3 + 13 \times 8 + 5 \times 13 = 193$. The other order costs 194. **The argument was worth half of one per cent.**

::: teorema A tie is cheap
If two neighbouring jobs have ratios $r_1$ and $r_2$, swapping their order changes the cost by $p_1 p_2 \lvert r_1 - r_2 \rvert$. As the ratios come closer, with fixed durations, the cost of the mistake goes to zero.
:::

::: demonstracao
Write $c_i = r_i p_i$ in the difference: $\lvert r_1 p_1 p_2 - r_2 p_2 p_1 \rvert = p_1 p_2 \lvert r_1 - r_2 \rvert$. With $p_1$ and $p_2$ fixed, the value is proportional to the distance between the ratios.
:::

This is the best news in the lesson. **The decision that is hardest to get right is the one that costs least to get wrong.** When the table does not separate two requests, that is also a sign that choosing either of them tends to cost little.

The theorem has a crack, and it is honest to show it. It speaks of the **true** ratios. The table shows the estimated ones. Estimated ratios may tie while the true ones are far apart. If parking's delay were 20, the order with enrolment first would cost 249, and the other, 229: a mistake of 9%. So the right question is how much is lost **on average**, taking the possible errors into account.

The 729 combinations answer it. Imagine that each one were the truth, all equally likely:

| Plan | Average cost |
|---|---|
| enrolment, parking, tree care, always | 222.0 |
| parking, enrolment, tree care, always | 222.7 |
| tree care first, always | 294.9 or more |
| knowing the truth before choosing | 206.3 |

```svg alt="Bars of average cost: knowing the truth 206.3; enrolment first 222.0; parking first 222.7; tree care first 294.9" legenda="A shorter bar is a cheaper queue. The two green ones are almost equal: that choice is worth little. The red one shows a mistake worth avoiding. Scores treated as quantities, for illustration."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">Average cost of the queue, over 729 combinations</text><text x="20" y="56" font-size="15" fill="#e6edf3" text-anchor="start">knowing the truth</text><rect x="20" y="62" width="210" height="18" rx="4" fill="#c084fc"/><text x="238.42600000000002" y="77" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">206.3</text><text x="20" y="108" font-size="15" fill="#e6edf3" text-anchor="start">enrolment first</text><rect x="20" y="114" width="226" height="18" rx="4" fill="#34d399"/><text x="254.44" y="129" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">222.0</text><text x="20" y="160" font-size="15" fill="#e6edf3" text-anchor="start">parking first</text><rect x="20" y="166" width="227" height="18" rx="4" fill="#34d399"/><text x="255.154" y="181" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">222.7</text><text x="20" y="212" font-size="15" fill="#e6edf3" text-anchor="start">tree care first</text><rect x="20" y="218" width="301" height="18" rx="4" fill="#fb8b8b"/><text x="328.798" y="233" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">294.9</text><text x="200" y="274" font-size="15" fill="#a9b7c6" text-anchor="middle">Between the two in the middle, a 0.3% difference.</text></svg>
```

Three readings follow. Between Dalva and Nuno, the difference is 0.7, or 0.3%: nobody ought to spend the afternoon on it. Putting tree care first would cost 33% more: **that** part of the order deserves defending. And knowing the truth would save 15.7, or 7%: that is the ceiling on what better estimates are worth paying for.

The last number has a name in decision theory, the value of perfect information. Real information is imperfect and worth less. If the queue costs 222 thousand, the council should not spend more than 16 thousand on refining the scores. And two weeks of study with the team standing still would cost $2 \times (8 + 13 + 5) = 52$. The third option in "Decide", measuring the loss for two weeks, pays only if someone measures **while** the team works.

::: limite What this sum pretends
It treats scores as quantities, which the first part of this lesson criticised. It serves to show the order of magnitude and the reasoning. With losses in pounds, redo it and use the result.
:::

## A ruler for saying whether the order is good: compare it with chance
"Our queue costs 990 thousand" does not say whether it is good. There is nothing to compare it with. Puck te Rietmole and Marc Uetz propose a ruler between two extremes: the best possible order and the worst [@terietmole2023, p. 5]. The point in the middle has a pleasing meaning.

::: teorema Chance lands exactly in the middle
If the order is drawn at random, with every queue equally likely, the average cost is the average of the cost of the best order and that of the worst.
:::

::: demonstracao
The cost of a queue is the fixed part $\sum c_j p_j$ plus, for each pair, $p_i c_j$ if $i$ comes before $j$, or $p_j c_i$ otherwise. In the best order, each pair contributes the smaller of the two values. The worst is the best one back to front, and in it each pair contributes the larger. In the draw, each pair comes out either way with a chance of one half, and contributes on average the average of the two. Add over all the pairs.
:::

Check it with Sunflower Stores, from [aula:wsjf]. The best queue costs 950, the worst 1,670, and the average of the six is 1,310, the exact middle. On the ruler, zero is the optimum and 100% is the worst:

| Queue | Cost | Position on the ruler |
|---|---|---|
| Joana's, by the ratio | 950 | 0% |
| the exception Edu signed for | 990 | 6% |
| Edu's, by the largest loss | 1,190 | 33% |
| a draw, on average | 1,310 | 50% |
| the worst | 1,670 | 100% |

The ruler brings order to a confused conversation. Edu's rule was imperfect, and **well** ahead of chance. The exception he asked for hardly moves. And an expensive prioritisation method needs to show that it lands well below 50%, because a six-sided die gets there for free.

The same authors warn that getting there is not automatic. If each duration is known from a single past example, there are cases in which ordering by it is arbitrarily worse than drawing lots. The trouble appears when there is a job that is almost always short and, on rare occasions, gigantic [@terietmole2023, p. 3-4]. It is the migration that "took two days last time".

## Mirror requests: does the team agree with itself?
The votes measure the disagreement between people. What is missing is a person's disagreement with themselves, on different days. A laboratory trick settles it: **repeat, without announcing the reason, three requests that were scored in the last cycle**, with the same description and another place on the list.

Compare the two scores. If most stayed the same or moved by one step, a one-step nudge is a good imitation of the team's noise. If there were leaps of two or three steps, the order from any meeting is, in part, the order of that day.

There are three cautions. Tell the team, afterwards, that the mirrors existed and why; measuring in secret spoils the trust that the test wants to build. Choose requests whose situation has not changed, because a different score may be news rather than noise. And show the group's result, never one person's.

With three mirrors per cycle, in four cycles you have twelve pairs of scores. That is little for a thesis and enough to answer Íris's question with a number of your own, instead of a number from a lesson.

## A twenty-minute test for your list
1. **Dominance (3 min).** Which requests lose to another on both scores? They go behind, without argument.
2. **Votes (5 min).** Where did the room disagree by more than one step? Mark it.
3. **Nudge (5 min).** Move by one step only the marked scores. Which positions change?
4. **Price (5 min).** For the pairs that changed, work out $\lvert c_1 p_2 - c_2 p_1 \rvert$ and compare it with the cost of the queue.
5. **Decision (2 min).** Low price: choose for another reason and move on. High price: go and find **the** score that decides, and only that one.

Step 3 touches only what was in doubt. Nudging everything, as Íris did, is a harder test and is useful when nobody kept the votes.

# linhas
## An error that everyone makes cancels out; an error that one makes decides
The kitchen gave a clue: scales that read 10% too high do not change the order of the fruit. The ratio has the same protection.

::: teorema What does not change the order
If all the delays are multiplied by the same positive constant, and all the sizes by another, the order of the ratios does not change.
:::

::: demonstracao
With $c_j' = a\,c_j$ and $p_j' = b\,p_j$, the new ratio is $(a/b)\,r_j$. All of them are multiplied by the same positive number, and the comparison between any two holds.
:::

This absolves a good deal of bad estimating. The team that always estimates half of the real time can order well. The business area that inflates **all** the losses by 50% does no harm to the queue. What does harm is a difference in treatment: area A inflates, B does not; the team estimates well what it knows and badly what is new.

| Error | Example | Effect on the order |
|---|---|---|
| common factor | every size halved | none |
| common sum | every size 2 weeks short | changes it, by flattering the small ones |
| factor by area | only sales inflates | favours sales |
| individual noise | each score errs its own way | shuffles those close together |

The second row deserves care. If every job carries two weeks of deployment that nobody counted, the ratio of the small ones is more inflated than that of the large ones. A job "of 1" is really 3, three times as much. One "of 10" is 12.

The theorem also corrects the table in the previous part. Errors that people make **together** cancel out in the comparison. What matters is the part of the error that varies from one request to another. To measure it, look at the history: divide actual by estimated for ten jobs. If all ten came out close to 2, your common error is large and your $k$ is small, and the order deserves trust.

## A guarantee for the worst day
How much worse can the queue become because of wrong estimates? There is a ceiling, and the proof is short.

::: teorema The ceiling on the damage
Suppose that, for every job, the estimated loss lies between $a$ and $b$ times the true one. The queue ordered by the estimates costs, in true loss, at most $b/a$ times the best queue. The same holds for durations, and the two factors multiply.
:::

::: demonstracao
Write the cost of an order as the sum, over the pairs in which $i$ comes before $j$ or is $j$ itself, of $p_i\,c_j$. Call $K(\pi)$ the true cost of order $\pi$ and $\hat K(\pi)$ the cost with the estimates. If each estimated loss lies between $a c_j$ and $b c_j$, then $a K(\pi) \le \hat K(\pi) \le b K(\pi)$ for every order.

Let $\hat\pi$ be the best order by the estimates and $\pi^*$ the truly best one. Then
$$ K(\hat\pi) \le \tfrac{1}{a}\hat K(\hat\pi) \le \tfrac{1}{a}\hat K(\pi^*) \le \tfrac{b}{a} K(\pi^*) $$
The middle step uses the fact that $\hat\pi$ is the best by the estimates. With estimated durations between $a'$ and $b'$ times the true ones, each term $p_i c_j$ picks up both factors, and the ceiling is $(b/a)(b'/a')$.
:::

With losses that may be off by 25% either way, between $0.8$ and $1.25$ times the true one, the ceiling is $1.56$. The typical case is far below, because errors rarely conspire. The ceiling serves another purpose: it depends on the **ratio** $b/a$, not on the size of the error. Exaggerating every loss tenfold gives $b/a = 1$. It is the previous theorem, seen from the other side.

The guarantee holds for the formula applied to quantities. For ordinal scores there is no "times the true one", and the ceiling does not exist.

## Which score holds up the order?
Nudging everything together gives a portrait and hides the cause. To know where to spend your energy, nudge one score at a time and ask: **how much would it have to change, alone, to change the winner?**

The sum is direct. The first one loses its place when its ratio falls to the other's. If the lead is $R$ times, any one of the four scores, alone, reverses the order when it is wrong by a factor of $R$ in the right direction.

| Pair | Lead | What would reverse it | Is it believable? |
|---|---|---|---|
| enrolment and parking | 1.03 times | any score being 3% off | yes, for any of the four |
| enrolment and tree care | 2.67 times | enrolment's size being 8 and not 3 | did anyone say 8? |
| parking and tree care | 2.6 times | parking's delay being 5 and not 13 | did anyone say 5? |

The last column turns a sum into a conversation. Among the invented votes of the previous part, nobody gave 8 to enrolment's size or 5 to parking's delay. Tree care can stay last without further debate.

The method has a blind spot: it changes one score at a time, and errors like company. Two small errors, of 1.6 times each, exceed 2.5 together. That is why the two tests complete each other. One at a time says **where to look**. All together says **whether to worry**.

## An uncertain score should weigh less than a firm one
The table treats the ratios as if they all had the same quality. They almost never do. Enrolment has already happened ten times, and the school counts the queues. The new app is a bet by someone who came back excited from an event.

| Request | Estimated ratio | Error of each score | Where it came from |
|---|---|---|---|
| Enrolment | 2.67 | 1.25 times | ten years of records |
| Neighbourhood app | 4.00 | 2 times | one conversation |

By the ratio, the app wins comfortably. Before accepting, ask a question about the past: **how much do this council's requests usually turn out to be worth?** Suppose the typical ratio is 1.5 and that true requests are spread around it by a factor of 2.

A firm estimate should be taken almost at face value. A loose one says little, and the best guess stays close to the typical value. Statistics calls this **shrinking towards the mean**, and the sum, with logarithms, gives each estimate a weight between 0 and 1:
$$ \text{weight} = \frac{T^2}{T^2 + S^2} $$
$T$ is the true spread of the requests, and $S$ the error of the estimate, both in logarithms. For enrolment, $T = \ln 2 = 0.69$ and $S = \sqrt{2}\,\ln 1.25 = 0.32$, and the weight is 0.83. The shrunken ratio is $1.5 \times (2.67/1.5)^{0.83} = 2.4$. For the app, $S = \sqrt{2}\,\ln 2 = 0.98$, the weight is 0.33, and the ratio is $1.5 \times (4.00/1.5)^{0.33} = 2.1$.

The order was reversed. The app did not get worse. What is known about it is that little is known.

::: teorema When shrinking changes the order
If all the estimates have the same error, shrinking towards the mean does not change the order. The order can change only between items with different errors.
:::

::: demonstracao
With the same weight $h > 0$ for all, the shrunken logarithm is $m + h(x_j - m)$, where $m$ is the typical logarithm and $x_j$ that of each item. It is an increasing function of $x_j$, and increasing functions preserve order. With different weights, the function changes from item to item, and the example above shows a reversal.
:::

The Swiss method for research fellowships and that of Goldstein and Spiegelhalter for schools use this kind of model [@heyard2022, p. 3-5; @goldstein1996, p. 392]. They call for statistics. A team can keep the idea: **write beside each ratio whether it came from a record or from a guess, and demand a larger lead from the guess.**

There is an ethical risk in this sum. It favours those who already have a history. The neighbourhood that never had an app has no record to show, and will always be shrunk. The way out is the one used with any bet: reserve part of the capacity for finding out, with small tests that turn a guess into a record.

## Adding three scores hides weights that nobody chose
In SAFe, delay is the sum of three columns: value, time and risk [@mattis2021]. It is common to score one column at a time and give 1 to the smallest item in it. The effect of that anchor appears when the list changes.

Three requests of the same size, with invented quantities in two columns. The first table divides each column by its smallest value:

| Request | Value | Time | Sum with X, Y and Z on the list |
|---|---|---|---|
| X | 8 | 2 | 8 + 1 = 9 |
| Y | 5 | 6 | 5 + 3 = 8 |
| Z | 1 | 2 | 1 + 1 = 2 |

X wins. Now Z is cancelled. The smallest value in the first column becomes 5, and the column is rewritten:

| Request | Value ÷ 5 | Time ÷ 2 | Sum without Z |
|---|---|---|---|
| X | 1.6 | 1 | 2.6 |
| Y | 1 | 3 | 4 |

Y wins. **Nobody changed their mind about X or about Y.** What left the list was a request that was last and in contention for nothing.

The reason is in the first theorem of this part. Multiplying **one** whole delay column does not change the order. Multiplying one of the terms of a sum changes its weight. The anchor defines how many points "one value" is worth, and changing the anchor changes the weights in silence. Weights chosen on purpose are the subject of [aula:ponderar]. These were chosen by the smallest item on the list.

The correction is to fix the anchors outside the list. The SAFe text suggests reference examples for scores of 2, 8 and 20, taken from work already done [@mattis2021]. With fixed references, Z's departure does not touch X and Y. A single column of loss in pounds settles it for good.

## Few scores, many ties in disguise
The calculator hides how many levels really exist. Compare three common methods:

| Method | Combinations of scores | Different results |
|---|---|---|
| ratio with 7 levels on each score | 49 | 39 |
| GUT, three scores from 1 to 5 multiplied | 125 | 30 |
| failure analysis, three scores from 1 to 10 multiplied | 1,000 | 120 |

The first two rows are our own sums. The third is in the study by Nada Shebl, Bryony Dean Franklin and Nick Barber of hospitals, which returns further on. They recall that results such as 60, 72 and 120 can each come from 24 different combinations, with different meanings for the risk [@shebl2012].

The second row has a Brazilian case. A subcommittee of the courts of Santa Catarina classified 263 requests and rejected 74 [@rossa2019, p. 70]. For the courts of first instance, 119 requests remained, to be ordered with the GUT matrix, which multiplies severity, urgency and tendency to get worse. If all of them were scored, 119 requests share 30 possible values. By the pigeonhole principle, some value has at least four. The queue needed a tie-breaker before it began. The dissertation describes the matrix and does not say what it was.

Luís Augusto Vieira Ribeiro's dissertation, at the University of Brasília, brings a tie with a name and a price. Twelve technology requests of Brazil's Federal Prosecution Service were ordered by a multi-criteria method. "IT services" and "citizen helpdesk" ended up with exactly the same score, −0.0818. The first cost 50,843 reais and the second, 458,879 [@ribeiro2023, p. 52-53, 62]. The score did not separate what the price separates ninefold. In the next stage, with limits on budget and staff, the first entered the portfolio and the second did not. The tie was settled by information that lay outside the score, and it was well settled.

## Bands help, and they too have arbitrary edges
The first pass swapped positions for 20% bands. That is progress, and you should know the flaw. Look at four invented ratios: 2.67; 2.20; 1.80; 1.48. Each is some 18% from the one before. By the rule, band 1 goes down to 2.14 and keeps the first two. Band 2 keeps the others.

The distance between 2.20 and 1.80 is the same as between the rest, and the edge fell there. If the first value were 2.20, the bands would be different. "I cannot tell A from B, or B from C" does not allow you to conclude that A and C are equal. **Being indistinguishable does not pass along.** Every band cuts a chain at some link.

```svg alt="Four points linked in a chain, 1.48, 1.80, 2.20 and 2.67. The edge of the band cuts the link between 1.80 and 2.20" legenda="Each ratio is some 18% from its neighbour. The edge separates 2.20 from 1.80, which are as close as the others. Invented numbers."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">Every link is the same size</text><rect x="237" y="66" width="151" height="90" rx="8" fill="#173a30"/><rect x="60" y="66" width="173" height="90" rx="8" fill="#1b2f4a"/><text x="287.15200000000004" y="58" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">band 1</text><text x="110" y="58" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">band 2</text><path d="M264 110H349" stroke="#a9b7c6" stroke-width="4"/><path d="M171 110H240" stroke="#a9b7c6" stroke-width="4"/><path d="M97 110H147" stroke="#a9b7c6" stroke-width="4"/><circle cx="361" cy="110" r="10" fill="#facc15"/><text x="361.04" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">2.67</text><circle cx="252" cy="110" r="10" fill="#facc15"/><text x="260.00000000000006" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">2.20</text><circle cx="159" cy="110" r="10" fill="#facc15"/><text x="159.20000000000002" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">1.80</text><circle cx="85" cy="110" r="10" fill="#facc15"/><text x="84.96000000000001" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">1.48</text><path d="M235 62V168" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><text x="237.15200000000004" y="188" font-size="15" fill="#fb8b8b" text-anchor="middle">the edge fell here: 2.14</text><text x="200" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">The ends of the chain are quite different.</text></svg>
```

There are three ways of living with this.

- **Edges with slack.** Whoever is within one step of the edge is discussed on both sides.
- **Cutting where there is a gap.** Look for the largest drop between neighbours and cut there. If there is no gap, there are no natural bands, and that is a finding.
- **Asking only what the decision needs.** If two items fit into the quarter, the only edge that matters is between the second and the third. Whoever is far from it has already been decided, one way or the other.

The third option is the best, and it is the one that research agencies adopted.

## An interval for the rank, and not only for the score
A score with a margin of error is common. A **rank** with a margin is rare, and it is what the meeting needs to hear: "enrolment is between first and second place; tree care is third".

Goldstein and Spiegelhalter proposed showing this by simulation: generate many plausible versions of the values, order each one and see the range of places each item takes. They warn that ranks are particularly sensitive to chance [@goldstein1996, p. 391]. That is what the program with the votes did.

Magne Mogstad and colleagues gave the problem a more demanding treatment. They separate three questions that a table mixes up [@mogstad2023, p. 3]:

| Question | Type of answer | In a list of requests |
|---|---|---|
| Where is **this** item? | an interval for one rank | the owner of the request wants to know |
| Where are they **all**? | intervals that hold together, and are wider | someone is going to publish the list |
| Who may be among the **top k**? | a set of candidates | two fit into the quarter |

Answering the second with the interval of the first is a frequent mistake. With twenty items and 90% intervals for each one, it is likely that one or two lie outside their own interval. In most meetings, the third question is the one that matters, and it is the one that can be answered most honestly: "these three are contending for the two places; the others are not".

## A list that says what it knows and what it does not
This is a template to replace the "position" column. The data are the case's, with the invented votes of the previous part.

| Request | Ratio | Possible places | Where the scores come from | What decides |
|---|---|---|---|---|
| Enrolment | 2.2 | 1st or 2nd | record of queues; five votes | the January date |
| Parking | 2.4 | 1st or 2nd | the area's estimate; five votes | can start in February |
| Tree care | 1.0 | 3rd | the area's estimate; five votes | the score itself |

Three details do the work. The ratio has one decimal place, because the second means nothing with these scores. The column of places keeps anyone from reading the order of the rows as a verdict. And the last column separates the cases in which the score decided from the cases in which a person decided. Whoever wants to challenge it knows where to knock: at tree care's score or at enrolment's date.

The list is longer than a ranking and answers in advance the questions that a ranking provokes. If your tool accepts only one number per request, use the number of the band and put the reason in the description.

# quebre
## Six out of ten winners could have lost
Íris's test has been done on a national scale, with real money. Nicholas Graves, Adrian Barnett and Philip Clarke took the scores of all the health research projects judged in Australia in 2009: 2,705 proposals, 45 panels, with seven to thirteen people on each. The rule was the usual one: take the average, order, fund from the top down until the money runs out.

They redid the judgement many times, redrawing the scores within each panel, with repeats. It is the same procedure as in the program with the votes. Then they counted what became of each proposal [@graves2011].

| Outcome as the panel varies | Proposals | Share |
|---|---|---|
| always funded | 255 | 9% |
| sometimes funded | 788 | 29% |
| never funded | 1,662 | 61% |

Of the 620 that received money, **59% would lose in some of the simulated panels**. In the most unstable panel, one and the same proposal could go from fifth place to last.

```svg alt="A bar split in three: 9% always funded, 29% sometimes, 61% never" legenda="The assessment decides well at the ends. In the yellow block, the outcome depended on who was on the panel. Data from 2009, Australia."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="20" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">2,705 proposals, with the panel varying</text><rect x="20" y="44" width="31" height="58" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="35.92" y="79" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">9%</text><rect x="54" y="44" width="102" height="58" rx="5" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="105.22" y="79" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">29%</text><rect x="159" y="44" width="218" height="58" rx="5" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="268.12" y="79" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">61%</text><rect x="20" y="122" width="14" height="14" rx="3" fill="#34d399"/><text x="42" y="135" font-size="15" fill="#e6edf3" text-anchor="start">always funded (255)</text><rect x="20" y="148" width="14" height="14" rx="3" fill="#facc15"/><text x="42" y="161" font-size="15" fill="#e6edf3" text-anchor="start">sometimes (788)</text><rect x="20" y="174" width="14" height="14" rx="3" fill="#a9b7c6"/><text x="42" y="187" font-size="15" fill="#e6edf3" text-anchor="start">never (1,662)</text><text x="20" y="212" font-size="15" fill="#facc15" text-anchor="start">the funding line runs through the middle</text></svg>
```

Read too what was left standing, because it is the forgotten half of the result. Seven in ten proposals had a certain outcome, at the top or at the bottom. **The method separates the ends well and the middle badly.** With tree care, at the council, it was the same. A table of priorities is reliable where you needed it least, and fragile at the cut-off line, which is where the meeting takes place.

The study has limits declared by its authors. The scores of a panel are not independent, because two people usually lead the discussion. If all of them were swayed in the same direction, the true instability is greater than the one measured. And "could have lost" does not mean "did not deserve it". The study measures whether the decision repeats, not whether it is good.

Enlarging the panel improved things, and only a little. Going from nine to eleven people cost about 800 thousand Australian dollars and decided 43 more proposals well. Compare that with 48 million in total cost, 85% of it paid by the applicants, in working time [@graves2011]. The proportion holds a lesson for any company: the process of choosing consumes more from those who ask than from those who choose, and that cost does not appear in anyone's spreadsheet.

## Switzerland accepted the tie and gave it its name: a lottery
What should you do with the middle of the list? The Swiss science agency took the sentence "they are tied" seriously. Rachel Heyard and colleagues, from the agency itself and from universities, proposed a method in three steps. Estimate the position of each proposal with its uncertainty. Draw the line where the money runs out. The proposals whose interval **crosses** the line go into a lottery [@heyard2022, p. 6-7].

In one round of fellowships in 2020, the panels arrived at different results. In the humanities, the social sciences and biology, the data separated well, and there was no lottery. In medicine, five proposals went straight through, five fell, and two were drawn from four. In science and engineering, four went through, ten fell, and another two were drawn from four [@heyard2022, p. 9-10].

The design has three lessons for a list of requests.

**The lottery is small.** Only those sitting on the line go in. Most of the list was decided by the assessment.

**Its size was a political choice.** The authors used 50% intervals and say that the option kept the group in the lottery small [@heyard2022, p. 7]. With 90%, many more people would go into the draw. There is no neutral number, and they wrote down which one was theirs.

**It saves bad conversation.** The argument is that long discussions about indistinguishable proposals increase the risk of bias [@heyard2022, p. 16]. When merit does not separate, what separates is charm, accent or the rank of whoever is speaking up.

Would you draw lots for a company's priorities? Probably not, and there is a reason: in a company there is usually **another** ground, such as the January date. A lottery is what remains when there is none left. It is worth imagining all the same, as a test. If the idea of tossing a coin between the first two causes outrage, the outraged person knows something that is not in the score. Ask them to say it.

## Brazilian law already has a tie band, with a width and a way out
Anyone who thinks that "tied within 10%" is a teacher's invention can open Brazil's Complementary Law 123, of 2006. In public tenders, it defines a **tie** as the case in which the bid of a micro or small enterprise is equal to, or up to 10% higher than, the best-placed one. In reverse auctions, the band is 5% [@lc123, art. 44].

The law's tie is not a statistical one. A price is an exact number, and nobody doubts that 105 is more than 100. The legislator decided that, **for the purpose of making room for small firms**, a difference of that size should not decide. It is a band of public policy, and the law says so by creating it as a preference.

Notice how the rule goes on, because it settles what many meetings leave hanging [@lc123, art. 45].

1. The best-placed small firm in the band may beat the best offer. The tie gives a **second chance**, not the victory.
2. If it does not want to, the chance passes to the next one.
3. If two small firms have equal amounts within the band, there is a **draw** to define who offers first.
4. If nobody beats it, the bid that had won stands.

The procurement law of 2021 brings another list for the ordinary tie, in order: a final round of bids, performance in earlier contracts, action on equity between men and women at work and an integrity programme [@lei14133, art. 60]. And Brazil's Statute of Older Persons orders that the first tie-breaker in public service examinations be the greater age [@lei10741, art. 27].

Compare that with your spreadsheet. The law writes down before the game four things that teams improvise afterwards: the **width** of the band, **who** may use it, the **order** of the criteria and what happens **if nothing settles it**. The width of 10% is open to debate. What is not debated, on the day the envelopes are opened, is what the width is.

The parallel has a limit. A tender chooses a contract, with rights at stake, and an internal queue chooses an order. Copy the structure, not the formality. And in a real tender, talk to the legal department: the rules have conditions that this summary does not include.

## Two hospitals multiplied three scores, and the most common problem was not even on the list
Nudging scores tests what was written down. An English case shows what the test does not reach. Failure mode analysis is WSJF's older cousin: the team lists what may go wrong, gives three scores from 1 to 10, for severity, probability and difficulty of detection, multiplies them and tackles the largest numbers.

Shebl, Franklin and Barber followed two teams from large teaching hospitals that applied the method to the use of two antibiotics. Then they compared the result with three years of recorded incidents. The comparison is modest: only 22 incidents were usable. Even so, what turned up is uncomfortable [@shebl2012].

- The probability scores bore little relation to the frequency of the records.
- The teams gave severities well above those recorded after the incidents.
- Nine of the 22 incidents were of types the teams had not listed. Seven of them were **doses that were not given**, the most common type in the records.

The third finding is the one that matters here. No sensitivity test on the rows of the table would reveal the row that is missing. The stability of the order is a property of the list. Before nudging the scores, ask the people on the front line: "what else happens here that nobody put in the spreadsheet?".

It is also right to be fair to the method. A recorded incident is not the same as an incident that happened, and both measures may be wrong. The authors consider the tool useful for mapping the process, and advise against depending on it alone to prioritise.

## When the top is solid: the counterexample
It would be a mistake to leave this lesson thinking that every ordered list is noise. Mogstad and colleagues tested two famous lists. In the international student assessment of 2018, the conclusion about which developed countries are at the top and at the bottom **survived** the uncertainty. Few countries could be among the first three or the last three. In the list of places in the United States where poor children climb furthest in income, the conclusions survived for the 50 largest and collapsed in the full national list [@mogstad2023, p. 3].

At the other extreme, Diaa Al Mohamad, Jelle Goeman and Erik van Zwet compared 61 Dutch hospitals by mortality after aneurysm surgery. The intervals of rank covered practically the whole list: by that indicator, the hospitals cannot be told apart [@almohamad2018, p. 12-13].

What separates the cases? Two numbers: how much the items **truly** differ and how much the measure errs. Countries differ a great deal and have thousands of tests each. Hospitals with similar results and few deaths do not. A list of requests in which the ratios go from 0.3 to 40 is of the first type, and the sum is worth a lot. A list with everything between 1 and 3 is of the second.

| If the list has | Then |
|---|---|
| ratios spread over ten times or more | trust the ends and carry on |
| a clear gap in the middle | cut there |
| everything within two or three times | the score does not choose; decide by another criterion |

## The last on the list is a person too
Goldstein and Spiegelhalter analysed a table that the state of New York published with the names of heart surgeons, ordered by mortality. They redid the intervals of rank for seventeen of them. In the most favourable sums, it was possible to say of five whether they were in the upper or the lower half. In a single year, according to another study they cite, 46% had moved from one half to the other. A doctor who came last, out of 87, told a newspaper that he would like to tell the next unlucky one not to panic [@goldstein1996, p. 402-403].

Requests have owners, and a published list becomes a list of people. "Dalva's area came fifth" is what gets said in the corridor. The same pair of authors show the other consequence: after publication, the recording of risk factors that improved a position grew, such as heart failure, from 1.7% to 7.6% in two years [@goldstein1996, p. 403-405]. Part of it may be better recording. Part of it looks like people who learnt the rule.

Three precautions follow, and they are the lesson's proposal:

- **Publish bands, not positions**, when the list leaves the room.
- **Show the reason for the tie-break** beside the name.
- **Do not add up positions over the year.** "Last three times" may be the same noise three times.

## A tie can be a weapon too
So far the test has appeared on the side of honesty. It has worse uses.

**Paralysing.** Whoever dislikes the result asks for one more round of sensitivity, and then another. The theorem of the cheap tie is the answer: if the order hardly matters, the delay matters more.

**Choosing the nudge.** With one step of error, there is a tie. With half a step, there is a winner. Whoever defines the size of the wobble **after** seeing the order chooses the result. Define it beforehand, from the history or from the votes.

**Erasing whoever won.** "Everything is tied, so let us go with the strategic one" hands the decision back to those in charge, with a varnish of rigour. In a true tie, the criterion that comes in has to be said out loud and apply next time as well.

**Hiding the common error.** Everyone agrees, the nudge is small, the order is firm and the whole room is wrong. Agreement measures the group, not the world.

Marcos Coitinho's dissertation, at the University of São Paulo, describes a way out through language. In a capital goods manufacturer, he compared a traditional multi-criteria method with another that records the **ignorance** of those who judge. With the second, the chosen alternative could be understood as the most likely, and not as certainly the best [@coitinho2006]. We read the abstract. The sentence fits into any minutes: "enrolment is the most likely choice, with what we know today".

## When not to run the test
- **Everything will be done in a few weeks, in any order.** The largest possible damage is already small.
- **One item dominates the others on both scores.** There is nothing to nudge.
- **The decision is by date, law or safety.** The score takes no part.
- **The inputs are made up.** Testing the stability of numbers with no origin gives a guess the look of science. The origin first, with [aula:wsjf].

# agora
## Exercises, from the table to the proof

::: exercicio 1. Who has already been decided?
Four requests, with scores for delay and size: A (13, 3), B (8, 5), C (8, 8), D (20, 13). Without working out any ratio, say which pairs are decided under any labels. What questions are left for the meeting?
:::

::: solucao
A against B: more delay and less size, A always wins. A against C: likewise. B against C: same delay, less size, B always wins. D against A: more delay and more size, open. D against B and D against C: open.

The order A, B, C is ready. **The only question for the meeting is where D goes.** By the ratios on the scale used, 4.33, 1.60, 1.00 and 1.54, it would sit between B and C, six hundredths from B. Instead of discussing four requests, the room discusses one, and can start on A in the meantime.
:::

::: exercicio 2. Count a duel by hand
Two requests: A with delay 8 and size 2; B with delay 5 and size 3. Each score may stay the same, go up or go down one step. In how many of the 81 combinations does A win outright? What does that say about the lead of 4.00 against 1.67?
:::

::: solucao
A's ratio uses delay in {5, 8, 13} and size in {1, 2, 3}. B's uses delay in {3, 5, 8} and size in {2, 3, 5}. B wins or ties only when A is weak and B strong.

A's worst case is $5/3 = 1.67$. The ratios of B that reach it are $3/2$ (no), $5/2$, $8/2$, $5/3$ and $8/3$, with $8/5 = 1.6$ left out. So, against $5/3$, there are 3 defeats and 1 tie. Against $5/2 = 2.5$: defeats to 4 and to $8/3$; a tie with $5/2$. Against $8/3$: a defeat to 4; a tie with $8/3$. Against $8/2 = 4$: a tie with 4. A's other ratios, 5, 8, 13, $13/2$ and $13/3$, always win.

That makes 6 defeats and 4 ties, and A wins in **71 of 81**, or 88%. A ratio 2.4 times larger stood up well to one step. Compare it with the near coin toss of enrolment and parking, in which each side wins 37 of the 81.
:::

::: exercicio 3. The anchor that moves
Three requests of the same size have, in value and in time, the quantities P (12, 3), Q (6, 9) and R (2, 3). Each column is divided by its smallest value, and the two are added. Who wins with all three on the list? And if R is taken off? What rule would you propose?
:::

::: solucao
With R, the anchors are 2 and 3: P makes $6 + 1 = 7$; Q makes $3 + 3 = 6$; R makes 2. P wins.

Without R, the anchor for value becomes 6: P makes $2 + 1 = 3$; Q makes $1 + 3 = 4$. Q wins.

One rule that holds up: fix the anchor on an example that does not change with the list, chosen beforehand. Another: abandon the columns and estimate a single loss per week. One that does **not** solve it is "always keep R on the list". It freezes the choice of weights without anybody knowing it was made.
:::

::: exercicio 4. How much of a lead is enough?
A team's history shows that durations are off by a factor of 1.25 two thirds of the time, and losses by a factor of 1.5. The errors are independent. What proportion between two ratios gives 90% confidence in the order? Use 1.28 as the point on the normal curve that leaves 10% on one side.
:::

::: solucao
The logarithm of each ratio has variance $(\ln 1.25)^2 + (\ln 1.5)^2 = 0.0498 + 0.1644 = 0.2142$. The difference between two has twice that, 0.4284, and a standard deviation of 0.6545. The limit is $e^{1.28 \times 0.6545} = e^{0.838} = 2.3$.

The first ratio needs to be 2.3 times the second. Notice where the problem comes from: 77% of the variance belongs to the losses. Improving the estimates of duration to perfection would bring the limit down only to $e^{1.28 \times 0.5734} = 2.1$. Hours spent refining sizes, with guessed losses, buy almost nothing.
:::

::: exercicio 5. The price of stubbornness
The losses and durations are real ones: F loses 30 a week and takes 5; G loses 42 and takes 6; H loses 8 and takes 4. The director wants F first. What does it cost? What would it cost if she wanted H? What would you say in each case?
:::

::: solucao
The ratios are 6, 7 and 2. The best order is G, F, H: $42 \times 6 + 30 \times 11 + 8 \times 15 = 252 + 330 + 120 = 702$.

F, G, H costs $150 + 42 \times 11 + 120 = 732$: 30 more, or 4%. H, G, F costs $32 + 42 \times 10 + 30 \times 15 = 32 + 420 + 450 = 902$: 200 more, or 28%.

In the first case: "it fits, it costs 30, and I will record the reason". In the second: "I can do it, it costs 200, and I want to understand what you are seeing". The worst order, H, F, G, costs $32 + 270 + 630 = 932$. On the ruler between 702 and 932, F first stands at 13%, and H first at 87%, well behind a random draw.
:::

::: exercicio 6. Prove the ceiling for durations
Show that, if the losses are exact and every estimated duration lies between $a$ and $b$ times the true one, the queue by the estimates costs at most $b/a$ times the optimal one. Then explain why "everybody estimates half" does not make the queue worse.
:::

::: solucao
The cost of an order is $\sum p_i c_j$ over the pairs with $i$ before $j$ or $i = j$. Replacing $p_i$ with the estimate multiplies each term by a number between $a$ and $b$. So the estimated cost of any order lies between $a$ and $b$ times the true one, and the chain of inequalities in the text repeats word for word.

If everyone estimates half, $a = b = 0.5$, and $b/a = 1$: the queue is optimal. The schedule, on the other hand, will be wrong by a factor of two. **A team can order well and promise badly, with the same numbers.** They are two questions, and the second is in [aula:estimativa].
:::

::: exercicio 7. Record or guess?
The typical ratio of a cooperative's requests is 2, with a spread of a factor of 2. Three new requests: U, ratio 3, with scores that err by 1.25; V, ratio 5, with scores that err by 2; W, ratio 2.2, with scores that err by 1.25. Shrink the ratios and order them. What would you do with V?
:::

::: solucao
The weights are those in the text: 0.83 for U and W, 0.33 for V. The shrunken ratios are $2 \times 1.5^{0.83} = 2.8$ for U, $2 \times 2.5^{0.33} = 2.7$ for V and $2 \times 1.1^{0.83} = 2.2$ for W.

V fell from first place to a tie with U. The ratio of 5 was not disproved. It was discounted, for having little support. The next step is cheap: if a short test confirms the ratio of 5 with scores that err by 1.25, the shrunken one rises to $2 \times 2.5^{0.83} = 4.3$, and V goes ahead comfortably. If the test brings 2, V goes to the end. **It is on the promising and uncertain item that a week of investigation pays most**, not on the item that is already well known.
:::

## A qualifying case: Clear Stone's arts fund
::: exercicio 8. Twelve projects, money for five
The town of Clear Stone is fictional, and the numbers were invented. A panel of five people assessed twelve arts projects. Each person gave a score for impact and one for cost, from 1 to 5, and the spreadsheet divided the average of one by the average of the other. The result, from first to twelfth:

2.90; 2.75; 2.10; 1.95; **1.90**; 1.88; 1.85; 1.80; 1.30; 1.20; 0.90; 0.70.

There is money for five. The facts that came up afterwards:

- The individual votes were kept. Redoing the panel with repeats, the first two are among the five in 97% of the groups; the third to the eighth, between 35% and 65%; the last four, in fewer than 5%.
- The sixth-placed is a collective from the outskirts that has never received funding. The fifth is a festival that has received it for nine years.
- One assessor is a cousin of the organiser of the fourth. She gave it top marks.
- The published call says: "the five projects with the highest scores will be funded".
- The local newspaper has already asked for the full list, with positions.

The head of culture asks for your recommendation on one page, for tomorrow. Say who receives, what changes in the next call and what gets published.
:::

::: solucao A defensible answer, with comments
**What the data say.** Two projects won. Four lost. Six are contending for three places, and the panel did not separate them: from 2.10 to 1.80 there is a distance of 14%, and the votes show frequent swaps. The difference of 0.02 between the fifth and the sixth is not information.

**The assessor.** Before any statistics, her score for the fourth comes out, and everyone's scores for the others stay. It is a conflict of interest, not noise. If the town's rules require it, her whole assessment comes out. The position of the fourth is recalculated with four votes, and the case is recorded. Whoever decides on its validity is the legal department.

**The published rule.** This is the hardest point. The call promised the five highest scores. Changing the criterion after seeing the names is worse than a bad rule: nobody would trust the next one. The recommendation is to honour the call with the corrected scores. **A statistical tie does not authorise changing the rule that people accepted when they applied.**

**And the collective?** The argument in its favour is strong and was outside the call. The legitimate ways out are to seek extra funding for those left in the zone of contention or to create, in the next call, a quota or a first-time criterion, published beforehand. Putting it in the place of the fifth now, with the tie as justification, would use statistics as a disguise for a political choice, even if a good one.

**The next call.** Three changes: keep the votes as a rule; provide for a zone of contention, with its size defined beforehand; and say how ties are broken, by first-time participation, by district or by a public draw. The panel declares conflicts before seeing the proposals.

**What to publish.** Three groups in alphabetical order, with the explanation of the zone of contention, the five funded and the criterion used. If local law gives access to the scores, they are handed over, with the same explanation. Hiding how fragile the middle of the list is would be the worst way to go.

**Another answer that holds up.** Annul and start again, if the conflict of interest reached the discussion of all the projects. It costs twelve groups several months and may be the only clean way out. Whoever defends it has to show that the damage was not confined to one score.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Reading the votes | "1.90 is higher than 1.88" | recognises the zone of contention | says who is outside it, on both sides |
| Conflict | treats it as noise | removes the score | separates bias from noise and refers it to whoever decides |
| Rule | changes the criterion in silence | honours the call | explains why honouring it costs and why it is worth it |
| Fairness | ignores the collective | defends the collective | proposes a legitimate route, set beforehand |
| Publication | positions from 1 to 12 | bands | bands, criterion and access to the scores |

## A research project that fits into a term
**Question.** How much of the order of a backlog repeats when another team, with the same information, gives the scores?

**Method.** Choose 20 real requests that have already been described. Form four groups of four people who know the product, at random. Each person votes alone; then the group agrees a score. Half of the groups use the stepped scale, and half estimate loss per week and occupied time.

**Data.** Individual scores, agreed scores, minutes spent and each group's top five.

**Analysis.** How many of the top five are the same across groups? What share of the variation is between requests, between people and between groups? The cost of the disagreement, with the losses estimated in pounds, as a proportion of the cost of the best queue.

**Threats to validity.** Groups from the same company share the same delusions, and the agreement may belong to the environment. Twenty similar requests will look like noise, and twenty very different ones will look like precision: report the spread. And repetition is not accuracy. If possible, follow three requests through to delivery.

**Care.** Agree that no individual score will be shown to managers. Someone who knows they will be compared starts voting like the group, and the data lose what made them valuable.

# lembrar
## What is firm and what is a bet
**Firm.** Outside dominance, ordinal scores do not decide who wins. A factor common to all the items does not change the order. With fixed durations, the closer the ratios, the less it costs to get their order wrong. A random draw lands exactly halfway between the best and the worst queue.

**Well supported.** Assessments by panel separate the ends and get muddled in the middle. That appeared in thousands of research proposals and in another country's fellowships. Carrying it over to lists of software requests is this lesson's inference.

**A bet.** That keeping votes and publishing bands improves a company's decisions. It makes sense, and in this search we did not find a study that measured it.

## Open problems, and how to investigate each one
::: aberto An order that regrets little in any scenario
Instead of the best order for the average case, look for the one that **loses least** in the worst case, when each duration lies within an interval. The problem looks small and is hard: Maciej Drwal and Roman Rischke recall that it is computationally hard even with one machine and equal losses, and prove that it gets worse with parallel machines [@drwal2016, p. 1-2]. **What is not known in practice:** for lists of ten to twenty items, is the order by the ratio of the means already almost the safest? **How to investigate:** work out both on real lists and compare the regrets. **Threat:** the intervals people report tend to be too narrow.
:::

::: aberto Which prediction error matters?
Alexander Lindermayr and Nicole Megow criticise measuring the quality of a prediction by the error in the durations. A prediction may be far out on the durations and get the order right. They propose predicting the **order** and measuring the error by what it costs in the queue [@lindermayr2022, p. 2-3]. **What is missing:** testing with people. **How to investigate:** ask half of a group to estimate durations and the other half to order directly, and compare the cost of the two queues with the real durations. **What would change the practice:** if ordering directly is as good, the spreadsheet of estimates loses one of its reasons to exist.
:::

::: aberto Does an acknowledged tie protect against bias?
The Swiss proposal states that avoiding long discussions about indistinguishable proposals may reduce bias and cost [@heyard2022, p. 16]. It is an argument, and the article does not measure it. **How to investigate:** compare, in rounds with and without a lottery zone, the profile of those who receive among proposals with similar scores. **Threat:** knowing there will be a lottery may change the scores people give. **What would change the conclusion:** equal profiles in both cases.
:::

## What would make this lesson change its mind
**"A tie is cheap."** The sentence holds when both will be done one after the other. If only one fits and the other will be abandoned, what is at stake is the whole value of one of them, and the tie may be very expensive. The case of the arts fund is like that. Ask first whether the decision is about order or about admission.

**"Keep the votes."** If keeping votes makes people vote in fear, the measure spoils what it measures. Start with unsigned votes and see whether the disagreement grows.

**"Scores prove nothing outside dominance."** If a study showed that a team's scores track measured losses in proportion, and not only in order, division would earn the right it borrows today.

## Take this to Monday
Four sentences that fit into a meeting, with what each one buys:

1. **"Before speaking, everyone writes down their score."** Buys the measure of the noise, for free.
2. **"If one step reverses it, it is a tie."** Takes the argument over hundredths off the table.
3. **"What does it cost if we are wrong?"** Compares the delay with the risk.
4. **"What criterion is written down for next time?"** Turns the tie-break into a rule, not a favour.

And minutes that Íris would sign, with the numbers of the case:

| Field | Text |
|---|---|
| What the score separates | tree care comes after the other two |
| What the score does not separate | enrolment and parking |
| What it costs to get those two wrong | less than 1% of the cost of the queue, by today's scores |
| Decision | enrolment first |
| Reason | applications open in January, and the date does not move |
| Who decided | name and post |
| What would reopen it | the parking work getting a date, or January's moving |

The fifth row is the shortest and the one that took the most work. It quotes no number, and that is why anyone in the town can disagree with it.
