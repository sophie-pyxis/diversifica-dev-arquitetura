# ideia
## To forecast is to state a distribution, and the jar is one
A complete forecast isn't a date. It is a list of possible dates, each with its chance. Tilmann Gneiting, Fadoua Balabdaoui and Adrian Raftery open a much-cited article with that demand: forecasts reduce uncertainty and hardly ever remove it, so they should take the form of a probability distribution over what may happen [@gneiting2007, p. 243]. Meteorology has talked this way for decades. People who plan work still answer with a day.

Caetano's jar is the shortest way to reach that list. It assumes that each future week will be like one of the eight past ones, all with the same chance. With that, the question "when does it end?" becomes a sum about totals.

::: definicao Forecasting from throughput, in this lesson
Given the history $x_1, \dots, x_n$ of items finished per week and a list with $N$ items to do, the deadline is the smallest number of weeks $T$ in which the total of the future weeks reaches $N$:
$$ T = \min \{\, k : X_1 + X_2 + \dots + X_k \ge N \,\} $$
The forecast is the distribution of $T$, worked out as if each $X$ were drawn from the history, with replacement.
:::

The same sum answers two questions from the first pass. "In how many weeks?" fixes $N$ and looks for $k$. "How many items by the fair?" fixes $k$ and looks for $N$. Both read the same table from different sides, because finishing by week $k$ is the same as adding up to at least $N$ in $k$ weeks.

## Efron wanted to know something else
The technique of drawing from your own data with replacement has a name, the **bootstrap**, and the article that introduced it is by Bradley Efron, in 1979 [@efron1979]. The difference between his use and ours is worth noticing, because it explains a common mistake.

| | Efron's bootstrap | Caetano's jar |
|---|---|---|
| Question | How much would my mean change if I had collected other data? | When does the list end? |
| What varies | The history | The future |
| What is drawn | $n$ slips, the same size as the sample | As many as it takes to reach $N$ |
| What it ignores | The future | The doubt about the history |

The last row is the one that matters. The jar treats the eight weeks as if they were the whole truth about the team. Efron's bootstrap exists because they aren't. Later on, the two will be used together, and the chance promised to Dulce will go down.

## The method was born from a game of solitaire
Using chance to do sums also has a story with cards. Roger Eckhardt recovered notes by the mathematician Stanislaw Ulam, who told where he got the idea. In 1946, recovering from an illness, he was playing solitaire and wanted to know the chance of a game coming out. He tried to work it out by combinations and gave up. He then wondered whether it wouldn't be more practical to lay out the cards a hundred times or so and count the successes [@eckhardt1987]. A conversation with John von Neumann took the method to the first computers, and it was named after the casino at Monte Carlo.

The difference between Ulam's cards and Caetano's slips is the heart of this lesson. The pack has 52 cards, known one by one. Whoever shuffles properly draws from the real world, and more games mean more truth. Caetano's jar is a sample from a pack nobody has seen whole. More draws mean more truth about the sample.

## History is a view from outside
There are two ways to forecast a piece of work. In the **inside view** you look at the work: the tasks, the people, the risks, and you build a story of how it will go. In the **outside view** you look at similar work and ask how long it took. Bent Flyvbjerg describes the second in three steps: choose a class of similar cases, build the distribution of what happened to them and place the present case in that distribution [@flyvbjerg2006, p. 7].

He tells a story of Daniel Kahneman's that shows both in one afternoon. A team was writing a school curriculum. Each person wrote on a slip how many months were left, and the answers ran from 18 to 30. Then someone asked the group's expert to recall similar teams. About 40% of them had never finished. The others had taken seven to ten years. He himself hadn't used that memory when he gave his own guess. The group listened, went ahead and finished eight years later [@flyvbjerg2006, p. 7-8].

The jar is an outside view made with the team itself. The class of similar cases is its own weeks. That has one advantage, because nobody is more like the team than the team, and one weakness: the class has eight members and none of them is a catastrophe. Caetano's jar doesn't know that 40% of curricula are never finished.

## Neighbours it gets confused with
| Idea | Where the numbers come from | What it serves best |
|---|---|---|
| Forecasting from throughput | Items finished, counted | A list of similar items, with a team that already has a rhythm |
| PERT and three points | Opinion about each task | Work with no history; see [aula:pert] |
| A range with confidence | Any origin | The way of stating the result; see [aula:faixa] |
| Velocity in points | Estimated size of what was finished | Planning with uneven items; see [aula:pontos] |
| Little's law | Means of queue, arrival and departure | The mean time of one item, and not of a list; see [aula:littleproc] |

A Monte Carlo simulation can run on either of the first two rows. The name describes the drawing, and not the origin of the numbers. One of the cases in this lesson shows what happens when that difference disappears from the presentation.

## The conditions fit into one difficult word
The first pass listed conditions: similar items, the same team, a list that doesn't grow, future weeks like the past ones. Statistics gathers almost all of them into one idea, **exchangeability**. Weeks are exchangeable when their order carries no information: if someone shuffled the past and the future ones, you couldn't tell which were which.

Think how that can fail. If the team is improving, recent weeks are larger, and the order counts. If one bad week pulls another, the neighbourhood counts. If half the people travel in January, the calendar counts. Each failure has a different repair, and the part on how it works inside goes through them.

# imagine
## What the fisherman's jar gets right and what it hides
**Where it is right.** The fisherman doesn't try to explain the sea. He doesn't need to know why one week brought 3 kilos and another, 7. The jar carries the causes without naming them: wind, the price of ice, a sore back. It is a strength of the method, because nobody has to list the reasons for delay for them to enter the sum.

**Where it misleads.** The jar has no seasons. Summer slips and winter slips mix, and a draw can give eight weeks of summer in the middle of winter. Returning the slip also wipes out memory: at sea, one stormy week is often followed by another.

**What it hides.** In which weeks did he write a slip? If he only wrote when he went to sea, the jar doesn't contain the weeks when the boat was being repaired. The missing slip is always the most important one, and the jar has no way of saying that it is missing.

# preveja
## Why the sum with the mean lands in the middle
Almost everyone does 40 ÷ 5 and hears the 8 as a safe deadline. The mean splits the futures more or less in half, and being in the middle means failing in almost half of them. The mistake isn't in the arithmetic. It is in the question: the sum answers "when, if everything is average?", and the ear hears "when, for certain?".

The small surplus above half, 55 and not 50, has an explanation too. The work ends when the total **passes** 40, and the last week almost always finishes more items than were missing. If the question were reaching 41, the chance in 8 weeks would fall to 44 in 100. One item changes eleven points. Keep that number: it shows that arguing over whether the forecast is 55 or 57 is arguing over less than the size of one item.

## Ten thousand draws seem to know more than eight weeks
When the screen shows "93.3%", the decimal place conveys authority. It is true about the jar and says almost nothing about the world. Tim Hesterberg, a statistician who wrote a long guide to resampling for teachers, separates the two: more draws reduce the noise of drawing, and don't change the centre, the width or the shape of what is being drawn [@hesterberg2015, p. 28]. And he is direct about very small samples: the method doesn't overcome their weakness.

The noise of drawing, by the way, can be measured in one line. With 10,000 repetitions and a chance near 55%, it is about half a point to each side: $\sqrt{0.55 \times 0.45 / 10000} \approx 0.005$. The uncertainty that comes from having only eight weeks is more than ten times larger, as we will see. Doubling the draws is polishing the part that already shines.

## A mistake by the machine weighs more than a mistake by a person
Suppose Dulce accepts the 9 weeks and the team takes 10. What does she conclude? That the method is no good. If Igor had guessed 8, and the team had taken 10, she would say that he was optimistic and would ask him again next time.

Berkeley Dietvorst, Joseph Simmons and Cade Massey studied that reaction, in forecasting tasks with a prize for being right. People tend to abandon a model after seeing it err, even when it is right more often than they are. The remedy they found is curious: let people adjust the result a little. When they could change the forecast, even within tight limits, far more people chose to use it, and they came out with better forecasts. The size of the adjustment allowed hardly mattered [@dietvorst2018].

These are experiments with participants judging cases such as students' marks, and not directors with a date for a poster. The suggestion for the meeting is this lesson's inference, and it has two halves. Before: say that 9 weeks fail in about 7 of every 100 futures drawn, so that a failure doesn't look like a lie. During: accept a small adjustment, with the reason written down. "Dulce adds one week because of carnival" is a better forecast, and now it is hers.

## Asking for guesses doesn't give the same thing more cheaply
Igor asked whether everyone should guess for each item. Magne Jørgensen and colleagues measured what happens when professionals are asked for a minimum and a maximum with 90% confidence. In three real projects, the result fell inside the range in 33%, 44% and 21% of the activities [@jorgensen2004, p. 8]. The lesson [aula:faixa] deals with that overconfidence in full. Here it serves as a contrast: counting what was finished asks nobody to assess their own certainty. It is less work, and it takes a known source of error out of the room. The source doesn't vanish entirely, because someone still chooses what goes into the jar.

# rodar
## The whole table, without drawing anything
The jar has eight slips, and the possible totals are few. The exact chance can be worked out instead of drawn. The program keeps the chance of each total and, each week, spreads that chance over the eight slips.

```python rodar
jar = [4, 6, 5, 3, 7, 5, 6, 4]


def totals(jar, weeks):
    chance = {0: 1.0}
    for _ in range(weeks):
        new = {}
        for total, p in chance.items():
            for slip in jar:
                bigger = total + slip
                new[bigger] = new.get(bigger, 0) + p / len(jar)
        chance = new
    return chance


def finished(jar, items, weeks):
    every = totals(jar, weeks).items()
    return sum(p for total, p in every if total >= items)


for weeks in (7, 8, 9, 10):
    chance = 100 * finished(jar, 40, weeks)
    print(f"within {weeks} weeks: {chance:.1f} in 100")
```

The first pass announced 55 for week 8, and the exact sum gives 55.7. The difference is the noise of 10,000 draws, of the size we expected. Neither number is wrong, and neither deserves its decimal place in a meeting. Replace the list `jar` with your team's history and the 40 with the size of your list.

Drawing is still useful when the rules get complicated: the list grows, someone leaves in May, two teams depend on each other. The exact sum serves to check the drawing in the simple case.

## Half of the doubt is where the draw doesn't look
The jar answers one question: given that the team is **this**, how much can the luck of the coming weeks vary? The other is missing: is the team really this? Eight weeks gave a mean of 5. Another eight could have given 4.6 or 5.4.

::: teorema The two sources of uncertainty in a future total
Suppose independent weeks, with the same mean $\mu$ and the same variance $\sigma^2$. We observe $n$ and forecast the total of the next $K$ by $K\bar x$. The variance of the error is
$$ \mathrm{Var}\Big( \sum_{j=1}^{K} X_j - K \bar x \Big) = K\sigma^2 + \frac{K^2 \sigma^2}{n} = K \sigma^2 \Big( 1 + \frac{K}{n} \Big) $$
:::

::: demonstracao
The future total and the past mean use different weeks, so they are independent, and the variances add up. The total of $K$ independent weeks has variance $K\sigma^2$. The mean of $n$ weeks has variance $\sigma^2/n$, and multiplying it by $K$ multiplies the variance by $K^2$. Adding, $K\sigma^2 + K^2\sigma^2/n$.
:::

The first term is the luck of the future. The second is ignorance about the team, and the jar forgets it. The ratio between them is $K/n$, and it gives a rule that fits in a pocket: **when you forecast more weeks than you have observed, most of the uncertainty is in what you don't know about the team, and not in luck**. With eight weeks of history and nine of forecast, the forgotten part is 53% of the total.

How much does that change the promise? There are two ways to include the second term. The first uses a classical formula, with the t curve. The second is a **jar of jars**, which anyone can make with paper: before each future, draw eight slips with replacement to make a new jar; then draw the weeks from it. It is Efron's bootstrap inside the forecast.

| Deadline | Plain jar | Jar of jars | Formula with the t curve |
|---|---|---|---|
| 8 weeks | 56 in 100 | 54 in 100 | 54 in 100 |
| 9 weeks | 93 in 100 | 85 in 100 | 82 in 100 |
| 10 weeks | over 99 | 97 in 100 | 93 in 100 |

The middle deadline hardly moves. The safe end, which is the one people promise, loses 8 to 11 points. The jar of jars is still a little narrow, and the reason is known: the variance worked out inside a sample of $n$ is smaller than the true one by a factor of $(n-1)/n$ [@hesterberg2015, p. 22]. With $n = 8$, 12.5% of the variance is missing.

::: exemplo What to tell Dulce
"From what we have seen so far, 9 weeks are kept between 80 and 85 times in 100, and 10 weeks, well over 90. In three weeks I will know better." The sentence is less handsome than "93.3%". It is the one the history supports.
:::

```svg alt="Double bars for 8, 9 and 10 weeks: plain jar 56, 93 and 99; jar of jars 54, 85 and 97" legenda="The solid bar treats the eight weeks as certainty. The striped bar admits that they are a sample. The difference shows in the safe deadline, and not in the middle one."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">chance in every 100</text><rect x="60" y="38" width="18" height="18" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="86" y="53" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">plain jar</text><rect x="214" y="38" width="18" height="18" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="240" y="53" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">jar of jars</text><path d="M24 224H384" stroke="#94a3b8" stroke-width="2"/><rect x="36" y="151.2" width="38" height="72.8" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="55" y="144.2" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">56</text><rect x="80" y="153.8" width="38" height="70.2" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="99" y="146.8" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">54</text><path d="M82 175l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M82 189l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M82 203l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M82 217l34 -14" stroke="#facc15" stroke-width="1.5"/><text x="77" y="246" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">8 weeks</text><rect x="160" y="103.1" width="38" height="120.9" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="179" y="96.1" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">93</text><rect x="204" y="113.5" width="38" height="110.5" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="223" y="106.5" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">85</text><path d="M206 135l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M206 149l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M206 163l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M206 177l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M206 191l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M206 205l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M206 219l34 -14" stroke="#facc15" stroke-width="1.5"/><text x="201" y="246" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">9 weeks</text><rect x="284" y="95.29999999999998" width="38" height="128.70000000000002" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="303" y="88.29999999999998" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">99</text><rect x="328" y="97.89999999999999" width="38" height="126.10000000000001" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="347" y="90.89999999999999" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">97</text><path d="M330 119l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M330 133l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M330 147l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M330 161l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M330 175l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M330 189l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M330 203l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M330 217l34 -14" stroke="#facc15" stroke-width="1.5"/><text x="325" y="246" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">10 weeks</text></svg>
```

## The list grows, and the deadline runs away faster than it does
The condition "the list doesn't grow" is the one that fails most, and its effect has a treacherous shape. Suppose new items come in every week. The team has to finish the 40 and everything else that arrives.

| Come in per week | Mean balance | Middle deadline | Deadline with at least 85 in 100 |
|---|---|---|---|
| 0 | 5 | 8 weeks | 9 weeks |
| 1 | 4 | 10 weeks | 11 weeks |
| 2 | 3 | 14 weeks | 15 weeks |
| 5 | 0 | never | never |

The deadline is the list divided by the **balance**, and the balance is in the denominator. The first item a week costs two weeks. The second costs four. Near the point where as much comes in as goes out, one more request a week is worth months.

So count two things and not one: items finished and items that came in. The jar can carry both numbers on the same slip, "finished 5, came in 1", and the draw respects the weeks in which the two things happened together. Whoever takes the forecast to a meeting gains a concrete argument: "each new request a week costs two weeks of deadline, and the next one costs more". The conversation about what to cut is in [aula:renegociar].

## Every item on the list has its own chance
"Will we finish the 40 by the fair?" treats the list as a block. If it is in order of importance, the same table answers a better question: what is the chance of **this** item being ready in week 8? The item in position $j$ gets in when the total of the eight weeks reaches $j$.

| Position on the list | Chance of being ready in week 8 | How to talk about it |
|---|---|---|
| up to the 34th | 97 in 100 or more | count on it |
| 36th | 90 in 100 | likely |
| 38th | 76 in 100 | likely, no promise |
| 40th | 56 in 100 | heads or tails |
| 42nd | 33 in 100 | if there is time left |
| 44th | 16 in 100 | don't announce it |

The band of doubt is narrow: ten positions separate the almost certain from the unlikely. Thirty-four of the forty items don't even need a debate. The meeting can spend its time on the last six, which is where the order changes the result. And an essential item in position 40 is a problem of ordering, and not of speed: move it up, and its chance changes at once, without anyone working harder.

With the jar of jars, the band widens on both sides. Read the positions as regions, and not as borders.

## Counting items works when the mix repeats itself
"Items of similar size" sounds as if they all had to be equal. The demand is weaker, and it can be broken without anyone noticing: the **mix** still to come has to look like the mix that has gone. If the history has one large item in every four, the jar already includes their weight. The problem comes when the team finished the small ones first.

Suppose the 40 remaining items are, on average, one and a half times as large as those finished. The list is worth 60 of the old ones. The middle deadline goes from 8 to 12 weeks, and the one with 85 in 100, from 9 to 13. No number in the history gives warning. A question to the team does: "is what is left harder than what has already gone out?". If the answer is yes, separate the types, count the throughput of each one or slice the large ones before forecasting.

::: limite Do items count as well as points?
It is a frequent claim in texts by people who defend the method. The Siemens experience, which we will see later, reports that points had no relationship with the time each item took [@vacanti2014, p. 12]. It is one company's account. In this search we didn't find a controlled study comparing the two counts for forecasting dates. If your team already records both, compare them yourself, with the test in the next part.
:::

## Three things you can put on a slip
Caetano wrote "items per week". It isn't the only choice, and the others lead to jars with different faults.

| On the slip | How to draw | Where it fails |
|---|---|---|
| Items finished in the week | Take weeks until the total reaches the list | With few items a week, almost everything is 0 or 1 |
| Days between one finish and the next | Take one interval for each item left | Finishes recorded in batches become intervals of zero |
| Days each item took | Take one duration for each item | You have to assume how many move at the same time |

The third looks the most natural, and it is the most treacherous. An item that took ten days spent part of them standing still, while others moved. Adding durations counts the same wait several times. Miranda tested the three ideas and reached that conclusion: duration was the worst, with ranges so wide that they were useless, and the interval between finishes worked best for sets of items [@miranda2020, p. 63]. The first row of the table is a cousin of the second: counting how many finish in a week and measuring the time between finishes are two ways of watching the same exit gate.

The gate is the key. If you measure at the exit, you already include the queue, the pauses and the work in parallel, without having to understand them. If you measure each item from the inside, you need a model of how they live together.

What remains is choosing the size of the period. Days bring many slips with zero and the memory of Mondays. Months bring three slips a quarter. The week is usually a good middle, because it swallows the rhythm of the days. If your team closes everything at the end of a two-week cycle, use the cycle: a jar of weeks would have one full slip for each empty one, and the draw could take three full ones in a row, which never happens.

And the calendar? If the next nine weeks have two public holidays and a week when everyone is off, the jar doesn't know. Mark the short weeks before drawing. An honest way is to forecast in **working** weeks and only then put the dates on the real calendar, skipping the ones that don't exist. The nine-week deadline may become eleven on the wall.

## The date should sway, and it shouldn't run away
Redoing the forecast every Friday bothers people who wanted a firm date. "Last week it was 90 in 100, now it is 79?" It is worth showing how a healthy forecast behaves. Take the second future from the first pass, the one Heloisa drew: 4, 5, 3, 6, 4, 5, 4 and 6, ending in week 9. Each Friday, the table redoes the sum with what is left and with the same jar.

| After week | Finished | Left | Chance of ending by week 8 | Chance of ending by week 9 |
|---|---|---|---|---|
| start | | 40 | 56 | 93 |
| 1 | 4 | 36 | 44 | 90 |
| 2 | 5 | 31 | 43 | 92 |
| 3 | 3 | 28 | 18 | 79 |
| 4 | 6 | 22 | 27 | 90 |
| 5 | 4 | 18 | 12 | 84 |
| 6 | 5 | 13 | 8 | 88 |
| 7 | 4 | 9 | 0 | 80 |

The chance for week 9 goes up and down between 79 and 92, and that is information arriving. The one for week 8 falls early: by the third Friday it is already 18 in 100. Whoever had promised 8 weeks knew five weeks ahead that a conversation was needed. A single date would have stayed green until the day before.

::: teorema A coherent forecast has no foreseeable direction
Let $p_t$ be the chance of finishing by the deadline, worked out with everything known in week $t$. Then $E[p_{t+1} \mid \text{what is known at } t] = p_t$.
:::

::: demonstracao
Call $A$ the fact of finishing on time. We have $p_t = P(A \mid I_t)$, where $I_t$ is the information in week $t$. In the following week we know all of that plus the slip drawn. The law of total expectation says that the mean of $P(A \mid I_{t+1})$, taken over the possible slips and weighted by the chance of each, is $P(A \mid I_t)$. That mean is $p_t$.
:::

The proof is short, and the consequence works as an alarm. If the date slips back **every** Friday, always a little, it isn't bad luck. An honest forecast corrects itself in both directions. A slide always the same way gives away something outside the jar: items coming in unrecorded, a "done" that comes back, or the history of a team that has already changed. Write down the forecast date each week. Four slips in a row deserve the question "what doesn't the jar know?".

## Knowing within a month whether the forecast still holds
A forecast that nobody checks becomes an ornament. The jar itself says when to be suspicious. In four weeks, the expected total is 20. The chance of ending up with 15 or fewer, if nothing has changed, is 3 in 100. So agree beforehand: "if in four weeks we finish 15 or fewer, we stop to talk".

The agreement has two uses. It avoids the alarm over one bad week, because weeks of 3 happen on one in eight slips. And it avoids silence, because the limit was written when nobody was afraid. Crossing it doesn't prove that the team got worse: 3 times in 100 it goes off by itself. It proves that it is worth asking.

::: experimento Do it with paper, in twenty minutes
Write your team's last ten weeks on slips, zeros and all. In each round, make a new jar by drawing ten slips with replacement, and then take weeks until the list is done. Do twenty rounds and put the deadlines in order. The seventeenth in line is your 85-in-100 promise, in draft. Then compare it with what the team would have said before starting. The difference between the two numbers is the subject of the meeting.
:::

# linhas
## The slip that isn't in the jar
Line 1 of the sheet brings eight numbers, from 3 to 7. The jar never draws a 2, or a 0, or a 9. What is the chance of the future bringing a week worse than all those we have seen? You don't need to know the distribution to answer.

::: teorema The worst week may lie ahead
Suppose the $n$ past weeks and the $K$ future ones are exchangeable and there are no ties. The chance that the worst of all is among the future ones is $K/(n+K)$.
:::

::: demonstracao
There are $n+K$ weeks. With no ties, exactly one of them is the worst. As the order carries no information, each position has the same chance of holding it: $1/(n+K)$. The future ones fill $K$ positions, and the chance is $K/(n+K)$.
:::

With 8 weeks of history and 9 of forecast, that gives $9/17$, about 53%. It is **more likely than not** that the project goes through a week worse than any in the jar. With whole-number counts there are ties, and the chance of a strictly worse week is smaller; the order of magnitude still holds.

This doesn't bring the forecast down, because one bad week among nine moves the total little. It brings down the reading of "over 99 in 100". Very high chances live in the tail, and the tail is made of what a short history hasn't shown. A practical rule from this lesson: with fewer than twenty weeks, don't state any chance above 90.

## Weeks that pull one another
The draw is independent: week 3 doesn't know what happened in week 2. In real work, a serious fault takes up two weeks in a row, someone is ill for a month, a client disappears and then comes back with everything. When bad weeks come in groups, the totals vary more than the jar imagines.

The program below measures the size of the problem. It creates worlds in which the mean is always 5, with and without memory between weeks. In each one it builds the jar with what it saw, promises the 85-in-100 deadline and checks whether the future kept it.

```python rodar
import random


def world(luck, memory):
    """Weeks with a mean of 5. With memory, one pulls the next."""
    mood = 0
    while True:
        pull = luck.gauss(0, 2) * (1 - memory**2) ** 0.5
        mood = memory * mood + pull
        yield max(0, round(5 + mood))


def weeks_until(items, draw):
    total = weeks = 0
    while total < items:
        total += draw()
        weeks += 1
    return weeks


def kept(history, memory, trials=800):
    luck, hits = random.Random(17), 0
    for _ in range(trials):
        future = world(luck, memory)
        for _ in range(30):
            next(future)
        jar = [next(future) for _ in range(history)]
        draws = sorted(weeks_until(40, lambda: luck.choice(jar)) for _ in range(200))
        deadline = draws[169]
        hits += weeks_until(40, lambda: next(future)) <= deadline
    return 100 * hits / trials


for memory in (0, 0.7):
    for history in (8, 16, 30):
        score = kept(history, memory)
        print(f"memory {memory}, {history} weeks: {score:.0f}")
```

Read the first three lines: without memory, the jar promises 85 and delivers 79 with 8 weeks of history, 86 with 16 and 88 with 30. That is ignorance about the mean going down. It goes a little over 85 because deadlines are whole weeks, and the rounding plays in its favour.

Now the last three. With memory, it promises 85 and delivers close to 70. **Thirty weeks of history hardly help**, because the mistake isn't in the amount of data. It is in the assumption that the weeks don't know one another. These are invented worlds, with a strong memory. Your team may have less.

Statistics has a repair: drawing **blocks** of neighbouring weeks instead of loose weeks. Hans Künsch showed in 1989 that, under certain conditions, resampling blocks of consecutive observations works for data with dependence, provided the block grows with the sample and stays small beside it [@kunsch1989]. With paper: stick the weeks together two by two and draw pairs. With eight weeks, there are too few blocks to trust the result. It serves to see whether the deadline changes much. If it does, you have found out that memory matters.

## Which weeks go into the jar
More history reduces ignorance about the mean. Old history brings in a team that no longer exists. Both sentences are true, and they pull in opposite directions.

Imagine a team with 16 weeks: 6, 7, 5, 6, 8, 6, 5, 7, 6, 6 and, after two people left, 4, 3, 5, 4, 4, 4. There are 40 items to go. The numbers are invented.

| Jar | Mean | Middle deadline | Deadline with at least 85 in 100 |
|---|---|---|---|
| All 16 weeks | 5.4 | 8 weeks | 9 weeks |
| The last 6 | 4.0 | 10 weeks | 11 weeks |

Two weeks of difference, and the larger jar is the wrong one. No rule such as "always use the last twelve" solves it, because the choice depends on a fact outside the numbers: two people left. The right order of the questions is this:

1. What has changed in the team, in the work or in the way of counting? Cut the history there, and write down the reason.
2. Are fewer than six weeks left? Then the forecast is a draft. Say so and set a day to redo it.
3. Has nothing changed? Use everything.

The danger lies in reversing the order: looking at the numbers, finding a stretch that gives a handsome deadline and only then looking for the reason. Whoever cuts the history after seeing the result has chosen the result. Decide on the cut before doing the sum, and ask someone else to check it.

## A jar made from other people's work
And when the team has no history at all? The outside view accepts neighbours. This is a real jar: the 14 electronic auctions that Alessandro de Almeida and Hironobu Sano measured at the Natal Air Base, in Brazil, in 2014 [@almeida2018, p. 98]. Adding up the phases in the published table, the durations in days were:

82, 85, 90, 98, 99, 115, 115, 116, 131, 139, 140, 162, 177 and 191.

Someone is about to open the fifteenth, similar to these. What deadline should they promise? With few cases, there is a rule that needs neither a draw nor a curve.

::: teorema The queue rule
If the next case is exchangeable with the $n$ already seen, and there are no ties, the chance of it falling below the $k$-th smallest is $k/(n+1)$.
:::

::: demonstracao
Put the new case in the queue of the old ones, from the smallest to the largest. There are $n+1$ places, all with the same chance. It falls below the $k$-th smallest of the old ones when it lands in one of the first $k$ places. The chance is $k/(n+1)$.
:::

| Deadline | Position | How many of the 14 fitted | Chance for the next one |
|---|---|---|---|
| 116 days | 8th | 57% | $8/15 = 53\%$ |
| 162 days | 12th | 86% | $12/15 = 80\%$ |
| 177 days | 13th | 93% | $13/15 = 87\%$ |
| 191 days | 14th | 100% | $14/15 = 93\%$ |

Whoever reads the third column promises 162 days and believes they have 86%. The fourth says 80%, and anyone who wants 85 in 100 should promise 177. Not even the worst case ever seen guarantees everything: one in every fifteen new processes goes past 191, if nothing has changed. The rule is rough and honest. It only holds if the fifteenth auction really is similar, and that is an opinion nobody should hide inside the number.

```svg alt="Fourteen dots on a line from 80 to 200 days, with marks at 116, 162 and 177 days and the chances 53, 80 and 87 per cent" legenda="Each dot is an auction measured in 2014. The marks show the chance of the next one falling below that deadline, if it is similar to these. After the last dot there is still 1 chance in 15."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">the next one stays below…</text><path d="M20 178H384" stroke="#94a3b8" stroke-width="2"/><circle cx="44" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="53" cy="152" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="68" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="91" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="94" cy="152" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="140" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="140" cy="152" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="143" cy="136" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="186" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="210" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="212" cy="152" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="276" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="320" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="360" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><path d="M152 68V178" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="152" y="60" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">53%</text><path d="M285 68V178" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="285" y="60" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">80%</text><path d="M329 96V178" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="329" y="88" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">87%</text><text x="44" y="200" font-size="15" fill="#e6edf3" text-anchor="middle">82</text><text x="143" y="200" font-size="15" fill="#e6edf3" text-anchor="middle">116</text><text x="210" y="200" font-size="15" fill="#e6edf3" text-anchor="middle">139</text><text x="276" y="200" font-size="15" fill="#e6edf3" text-anchor="middle">162</text><text x="360" y="200" font-size="15" fill="#e6edf3" text-anchor="middle">191</text><text x="200" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">days taken by each auction</text></svg>
```

## Borrowing history, and giving it back little by little
A new team finished 7 items in its first week and 7 in its second. Its jar has two identical slips and promises 40 items in 6 weeks, with absolute certainty. The neighbouring teams, in similar beginnings, were close to 4 a week. Who is right? Neither, and there is a sum that weighs one against the other.

::: definicao Mean with borrowing
Treat the neighbours' experience as $b$ imaginary weeks with mean $m$. After observing $n$ weeks with mean $\bar x$, the estimate is
$$ \hat\mu = \frac{b\, m + n\, \bar x}{b + n} $$
:::

The formula is a weighted mean, and its weight tells the story. At the start, $n$ is small and the neighbours are in charge. With time, $n$ grows and they fade away, without anyone having to decide the day of the change. It is also the exact result of a classical model, in which the counts follow the Poisson distribution and the doubt about the mean follows the gamma distribution.

::: demonstracao
If the mean has a density proportional to $\mu^{bm-1}e^{-b\mu}$ and each week is Poisson with mean $\mu$, the chance of observing counts with total $S = n\bar x$ is proportional to $\mu^{S} e^{-n\mu}$. The product is proportional to $\mu^{bm+S-1}e^{-(b+n)\mu}$, which is another gamma. Its mean is $(bm+S)/(b+n)$.
:::

In the example, with the neighbours worth 4 weeks: $(4 \times 4 + 2 \times 7)/(4+2) = 5$ items a week. The same model gives the complete forecast, with the doubt about the mean already in it: 8 weeks have 50 chances in 100, and only 11 weeks reach 90. That is a long way from the 6 of the two-slip jar.

The delicate number is $b$. How many weeks are the neighbours worth? If they are very much like one another and like the new team, many. If each one is different, few. There is no escaping a judgement here. The advantage is that it is written down, has a unit of measure and loses strength every Friday. An ordinary guess does none of the three.

## The cases that never finished go in too
The queue of auctions has only those that reached the end. What about the ones that were cancelled? If they are left out without notice, the forecast answers another question: "how long does it take, **for those that finish**?". In the story of the curriculum, the sum would go like this: 60% finish, in seven to ten years. The middle deadline among those that finished would be close to eight and a half. But the chance of finishing within ten years, seen from today, is 60%, and no deadline reaches 85.

The rule is short to write and uncomfortable to use. Put the abandoned cases in the queue, at the end of it, with an infinite deadline. If the 85-in-100 position lands on one of them, the honest answer is "there is no deadline with that safety". The team that only keeps delivered projects is studying the survivors.

## Two teams, one date
The library app may depend on another team, which is preparing the register of readers. Suppose that, by week 9, Caetano's team finishes in 93 of every 100 futures, and the other one in 75. If one doesn't influence the other, both finish in $0.93 \times 0.75 \approx 0.70$: 70 out of every 100. Week 10 goes up to 87.

Neither report, read alone, shows 70. And the opposite mistake is adding the lists into a single jar, as if whoever finished first could help whoever is late. One jar per team, one draw for each, and the date is the last one's. The sum of who waits for whom is in [aula:dependencia].

## One promise alone and a portfolio of promises
The right chance also depends on how many bets you place. Whoever funds many projects can accept 50 in 100 on each, because what is left over in some pays for what is missing in others. Flyvbjerg recommends the half in that case and keeps the 80 or 90 for the project that stands alone, with no reserve to turn to [@flyvbjerg2006, p. 13].

The argument has a hidden condition: that the errors are independent and cancel out. That works with money, which moves from one project to another. With dates, it works badly. A school that opens two weeks early doesn't give back the two weeks to the one that opened late. And when the projects share the same people, one delay pushes the others. If you have ten dates promised at 50 in 100, expect to keep five, and know beforehand that the people harmed by the other five won't see the compensation.

## The last item isn't the delivery
The jar counts finished items. The public waits for the app to be live. Between the two there may be a general test, an approval, a publication in the app shop, a training session. Those stages aren't drawn from the history of items, because they aren't items, and they stay out of the forecast without anyone noticing.

Treat them as a separate stretch, with a wait of its own. If the end of the list has a deadline of 10 weeks and the approval usually takes one to three, the date is the sum, and the chance is that of the two together. A good test is to ask: "on the day the last item is ready, what still stops a person from using it?". The answer usually has more lines than expected, and the first part of [aula:dependencia] teaches how to write them.

## The right chance comes from the cost of being wrong
Line 5 says that whoever bears the delay chooses the chance. We can be more precise. If each week of delay costs $a$ and each week of waiting with the app ready costs $e$, the deadline that costs least on average is the one kept with chance $a/(a+e)$. Gneiting deals with the general case: when erring to one side and to the other have different prices, the best single answer is a point of the distribution set by that proportion [@gneiting2011]. The proof appears in the next part, and a complete example is in [aula:pert].

For Dulce's poster, the consequence fits in one sentence. Reprinting costs little: if being late costs the same as waiting, the right chance is 50%, and 8 weeks are fine. With guests travelling, if being late costs nine times as much, it is 90%, and the deadline is 10 weeks. "85 in 100" is a habit of the trade, and not a law. Ask the price before choosing the number.

## The test hardly anyone runs: forecasting the past
You don't have to wait three months to know whether the jar suits your team. Pretend you are in the past.

1. Choose a day six months ago. Hide everything that came later.
2. Build the jar with what was known on that day and ask: "in how many weeks would we finish 20 items?". Write down the 50 and the 85-in-100 deadlines.
3. Open what happened. Did it fit?
4. Move on one week and repeat, until you reach today.
5. Count. The 85 deadline should have been kept about 85% of the time, and the 50 one, about half.

What you are looking for is a correct count, and not a correct answer in each forecast. Gneiting and colleagues call this **calibration**, and add the second demand: among calibrated forecasts, prefer the **sharpest** [@gneiting2007, p. 243]. Always promising "between 1 and 40 weeks" is calibrated and useless. The same article shows that the first demand alone misleads: four very different forecasters, one ideal and three with faults, pass the most widely used test of calibration [@gneiting2007, p. 244-245]. How many hits it takes to suspect an "85" is in [aula:faixa].

One caution: forecasts made in neighbouring weeks share almost the same data. Twenty forecasts in a row are worth far less than twenty independent tests. If the test fails the jar, believe it. If it passes, celebrate quietly.

## The sheet that goes with the forecast
The sentence "93 chances in 100" loses its conditions between the room and the corridor. Always hand it over with this sheet, filled in here for the library.

| Field | Example |
|---|---|
| Question | When will the 40 items of the first version be finished? |
| We count as finished | Published and tested by someone from the library |
| History used | 8 weeks, from 3 to 7 items; none removed |
| Coming in per week | 0 assumed; 3 in total came in during the 8 weeks |
| What we know will change | Nothing until week 6; in week 7, Igor goes on holiday |
| Middle deadline | 8 weeks |
| Deadline we promise | 10 weeks, with a chance above 90 in 100 |
| Who chose the chance | Dulce, because the party has guests |
| What would change it | 15 items or fewer in 4 weeks; more than 1 coming in per week |
| We redo it on | Every Friday |

Two rows show problems in plain sight. The assumed arrivals are zero, and the history says three in eight weeks: either someone closes the door, or the assumption is wrong. And Igor's holiday is a known fact that the jar doesn't know. Writing both beside the number is half the work of forecasting.

# quebre
## What the two deleted weeks were costing
The first pass compared the middle deadlines: 8 weeks with the clean history, 10 with the full one. The safe deadline runs further away. With the two zeros in the jar, reaching 85 in 100 takes **12 weeks**, and not 9. Whoever deleted the bad weeks took three weeks off the promise without writing a line.

There is a case in between, and it always turns up. The long holiday has gone and there is no other in the period. The system outage may come back. The repair is to separate what is known from what is drawn:

- **A known fact** goes on the calendar. If week 5 has a holiday, it is a zero week marked in advance, and not a slip to be drawn.
- **Bad luck that repeats** stays in the jar. Outages, illnesses and emergencies don't announce their date.
- **A fact that won't come back** can leave, with the reason written down and signed by whoever decided.

The opposite mistake exists too: leaving the holiday's zero in the jar **and** marking the holiday on the calendar. Then the same week is taken off twice, and the plan becomes pessimistic by accident.

## Ninety per cent certain, and the bill was another
Edinburgh wanted a tram. The final business case, of December 2007, estimated 498.1 million pounds, with a reserve of 15% worked out by Monte Carlo simulation. It said that the chance of the reserve being enough was 90 in 100 [@flyvbjerg2018, p. 20]. The public inquiry, which ended in 2023, estimated the total cost at 835.7 million, for a line shorter than planned, opened in 2014 and not in 2011 [@railway2023].

The drawing machine was right. It was the jar that was made of opinions. The simulation drew the risks listed by the team itself, with chances and values it had given. The official reports had another jar available: what had happened in rail projects already built. On that list, covering 80 in 100 meant adding 57%, and covering 90, 68% [@flyvbjerg2018, p. 23].

| Document | Reserve | Stated certainty |
|---|---|---|
| 2005 version | 24% | Enough headroom in over 95 of every 100 cases |
| 2006 version | 12% | 90 in 100 |
| Final version, 2007 | 15% | 90 in 100 |
| Record of rail projects | 68% | 90 in 100 |

Read the middle column from top to bottom. From 2005 to 2007 the team studied its risks better, and the reserve ended up smaller than the first. The evaluation commissioned by the inquiry concludes that the risk analysis, instead of reducing optimism, seems to have increased it, and that stating a high certainty helped to keep it going [@flyvbjerg2018, p. 4]. Some people did give warning at the time: Scotland's transport agency thought the 12% reserve optimistic and said so in writing. The reply explained the risk management process [@flyvbjerg2018, p. 21].

```svg alt="Four reserve bars: 24, 12, 15 and 68 per cent. The first three are from the project team; the last, from the record of rail projects" legenda="The first three bars came from the team's list of risks. The last came from what happened in other projects. All were presented as numbers of high certainty."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="16" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">reserve on top of the cost</text><text x="16" y="58" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">2005, team</text><rect x="16" y="64" width="110.39999999999999" height="16" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="136.39999999999998" y="78" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">24%</text><text x="16" y="106" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">2006, team</text><rect x="16" y="112" width="55.199999999999996" height="16" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="81.19999999999999" y="126" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">12%</text><text x="16" y="154" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">2007, team</text><rect x="16" y="160" width="69.0" height="16" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="95.0" y="174" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">15%</text><text x="16" y="202" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">record of rail projects</text><rect x="16" y="208" width="312.79999999999995" height="16" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="338.79999999999995" y="222" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">68%</text></svg>
```

::: limite Who is telling this story
The 2018 report was written by Bent Flyvbjerg and Alexander Budzier for the inquiry. Flyvbjerg is the author of the method and of the database that the report recommends. He had an interest in this being the lesson, and the facts cited come from public project documents. The text itself admits that, even with a correct analysis, the tram could have fallen among the 10 worst cases in 100: one bad result, alone, doesn't condemn a forecast [@flyvbjerg2018, p. 24]. The inquiry pointed to many other causes, in contracts and in management. The 2007 and 2023 figures don't measure exactly the same work either.
:::

The question this case leaves applies to any simulation chart: **where did the slips come from?** If the answer is "from the people who want the project", the draw has repeated their opinion ten thousand times.

The same care applies to serious work. Helena Vilela, at the Federal University of Itajubá, in Brazil, combined Monte Carlo simulation with the cost and schedule indicators of a real building project. The optimistic, likely and pessimistic scenarios and the links between activities were given by one expert [@vilela2013, p. 7]. It is a legitimate use when there is no history, and she declares it. The result should be read as "what this expert believes, with the sums done", and not as "what usually happens".

## The Brazilian jar that stops at 25%
Brazil's federal audit court also wanted a jar for public works. In 2023, with German cooperation, it published a guide to reference class forecasting for transport. The schedule numbers are striking: in 193 road contracts, half were late by 76% or more over the contracted time, and one in five went past 147%. In 249 European projects, the half stood at 15% [@tcu2023, p. 19].

The most instructive finding is in the costs. In the Brazilian road contracts, all seemed to have overruns of up to 25%, with a pile-up right on that value. It isn't a law of nature. It is a law: above that limit, a new contract may be needed, and it doesn't have to mention the price or the time of the first [@tcu2023, p. 11]. The overrun doesn't disappear. It moves to another contract, and the history loses sight of it. Regrouping the contracts into whole works was only possible for railways, and there three cases were left [@tcu2023, p. 8 and 12].

It is the fisherman's missing slip, on a national scale. Anyone drawing from that jar would never take out a 60% overrun, and would conclude that it doesn't happen.

The guide warns that comparing contracts here with projects there gives no robust conclusion, and that the data should be read with caution [@tcu2023, p. 1]. It was prepared by a consultancy that sells the method. The two reservations don't wipe out the lesson, which fits any team: **look for the rule that makes bad cases change their name**. The item cancelled and reopened with another number. The defect recorded as a new request. The version 1.1 that contains half of 1.0. Each one makes the jar look better.

## A company that gave up estimates
The most cited account in favour of forecasting from history comes from Siemens Health Services, which made systems for hospitals. Daniel Vacanti, a consultant, and Bennet Vallet, from the company, tell how the teams limited work in progress, stabilised the time per item and started to simulate delivery dates with the history. The practice became promising the date closest to 85 in 100 [@vacanti2014, p. 11]. According to them, the model proved very predictive, and the company abandoned estimating in points [@vacanti2014, p. 12].

Read closely what is written and what is missing.

- **The order of events matters.** Before the limit, 85% of the items finished within 71 days; afterwards, within 43 [@vacanti2014, p. 8]. Only then did the history serve as a forecast. The jar works in a stable system, and the stability was won first.
- **There is no hit count.** The text says the forecasts were much more accurate, and doesn't show how many dates were promised or how many were kept.
- **The authors sell the method.** One of them provides consultancy in it, and the other led the change.
- **Everything changed together.** Limit, measure and forecast arrived in the same period. The gain can't be credited to one alone.

The account shows that it is possible to work this way in 15 teams spread over three cities. It doesn't measure how much the forecasting improved.

## A dissertation that measured, and what the measure hides
Pedro Miranda, at the University of Porto, compared drawing from history with people's estimates, on project data from the Fraunhofer institute. Over five sets of items, the simulation was off by 20% on average, and the estimates, by 134% [@miranda2020, p. 61]. It is an enormous advantage, and for that reason it deserves examination.

We redid the table. One of the published errors doesn't match: the project with a forecast of 95 hours and a result of 59 was off by 61%, and not 31%. The mean hardly changes, because another error was smaller than printed. The second observation weighs more: the range announced as 95% contained the result in **three of the five** cases. Five cases are few to condemn the method. They are enough to stop repeating "95%".

The third is the decisive one, and the author himself records it among the threats. The true hours had never been written down. The "real" value was **worked out** with the same assumptions that feed the simulation, such as eight hours a day split among the open items. The people were estimating something else. The study compared a ruler with itself, on one side, and with a different ruler, on the other. The dissertation is useful precisely because it shows this openly. The question for your team is: is the thing we forecast the thing we measure?

## When throughput becomes a target
On the day someone says "I want to see 6 a week", the jar begins to spoil. People don't have to lie. They can split one item in two, finish the quick ones first, leave the difficult one standing at the end of the list. The count goes up, the value delivered doesn't, and the forecast starts promising with numbers that no longer describe the work. This chain is the lesson's inference, and the general effect of a measure that becomes a target is in [aula:medirea].

Three protections cost little. Count by team, never by person: individual throughput measures who picks small items and punishes those who help. Show, together with throughput, the age of the oldest item, so that the difficult one doesn't vanish. And put in writing that the jar exists to choose dates. If it turns up in a performance review, the next batch of slips will already be different.

## When the forecast goes into the contract
Suppose Dulce, encouraged, writes in the contract for the next project: "the supplier will state the 85-in-100 deadline and pay a fine for each week of delay". It sounds rigorous. See what the supplier does.

If the fine only punishes delay, their best answer is the longest deadline that Dulce will accept. If the contract goes to whoever offers the shortest deadline, the best answer is the shortest they can defend. In neither case is the number stated the 85-in-100 one, and neither requires lying: there is always a history that suits the convenient answer.

::: teorema The price of the two errors decides the answer
Whoever loses $a$ per week of delay and $e$ per week promised in excess chooses, in order to spend least on average, the deadline kept with chance $a/(a+e)$. With $e = 0$, that chance is 1, and the deadline chosen is the longest possible.
:::

::: demonstracao
Increase the deadline by one week. If the work would end after the deadline, with chance $1-F$, you save $a$. If it would already have ended, with chance $F$, you lose $e$. Increasing pays while $(1-F)a > Fe$, that is, while $F < a/(a+e)$. The best deadline is the first at which $F$ reaches that value. With $e = 0$, the value is 1.
:::

To receive the 85-in-100 deadline, both errors have to cost something, in the proportion of 85 to 15. Gneiting relates this result to forms of payment that make it worthwhile to tell the truth [@gneiting2011]. Inside a company there is a cheaper route: separate whoever forecasts from whoever is held to account, keep the forecasts and show everyone how many were kept. A contract is a matter for legal advisers; the sum only shows which way each clause pushes.

## Who pays for the week the jar didn't see
A well-made forecast shares out risk. When Dulce chooses 8 weeks knowing that it is 55 in 100, she takes on the 45. What usually happens is different: the choice is hers, and the bill comes to the team, in evenings and Saturdays. The history then starts to include the overtime weeks, the mean goes up, and the next forecast already counts on Saturday as if it were normal.

Ask the jar where the weeks of 7 came from. If they came from effort nobody wants to repeat, they are a kind of data that needs a note, as much as the holiday does. Some people can't give up their Saturday: those who care for someone, those who study at night, those having medical treatment. A plan that only works with the week of 7 chooses, without saying so, who can stay on the team.

The sheet with "who chose the chance" exists for this. It puts a name beside the risk before it happens.

## "Don't send me that in writing"
A water company, fictional, is preparing the app in which residents report leaks. There are 60 items left. The last eight weeks yielded 3, 5, 6, 4, 7, 5, 2 and 6. Abílio, a superintendent, told four town councils that the app would be out in 11 weeks.

Thaís does the exact sum from the jar. Chance of finishing in 11 weeks: 8 in 100. In 12, 33. In 14, 88. She rings to tell him. Abílio listens, goes silent and says: "Understood. Don't send me that in writing".

### Why someone would rather not receive it
The hasty reading is that Abílio wants to deceive the councils. There are others, and they come first. The company answers freedom-of-information requests, and a draft with "8 in 100" can become a headline without the sentence that explains it. He has recently inherited the promise from a predecessor. And perhaps he wants a day to think before the matter has an owner.

There is also a human mechanism that needs no bad faith. Linh Vu and colleagues gathered 33,603 decisions by 6,531 participants in experiments where people could find out, at no effort, how their choice would affect someone else. **Four in ten preferred not to look.** And when the information could be avoided, generous choices fell by 15.6 percentage points compared with when it was shown [@vu2023, abstract]. The authors find signs consistent with the search for an excuse that preserves a good image of oneself.

These are experiments with small sums, largely in laboratories and online. An office has contracts, newspapers and careers. What carries over is the question Thaís asks herself: **what am I helping people not to know?** Maintenance crews will be rostered for week 11. Residents will hear that they can throw away the old phone number.

### Three answers, and what each one protects
Thaís can obey. It preserves the relationship and leaves a roster of 30 people resting on 8 chances in 100. On the day of the delay, it will be said that the technical side never warned anyone.

She can send the sheet anyway, with a copy to the board. It protects her own name. It turns a hesitant boss into an opponent, and the next forecast will be asked of someone else.

Or she can separate what he fears from what she needs to record. That is what she does, in the same call:

"I understand your caution about the wording. I need to record the forecast, because the maintenance roster depends on it. I can send three lines, with the condition in the first, and you read them beforehand. What you decide goes on the same sheet, with your reason. If you choose to keep 11 weeks, it is on paper that it was a choice, and not a mistake."

The three lines: "At the pace of the last eight weeks and with 60 items, 11 weeks has 8 chances in 100, and 14 has 88. With 45 items the sum changes, and we can redo it tomorrow. Decision and reason: ____".

Abílio answered two days later. He asked for the sum with 45 items, and withdrew the word "complete" from what the councils had been told. What to tell them next is in [aula:renegociar].

There is a limit that no conversational skill removes. If someone orders the deletion of a compulsory record, or the hiding of a risk to the health of people who use the service, it is no longer a question of style. The lesson doesn't solve that: the way is the legal department, internal audit or the ombudsman.

**The price of the choice.** For two weeks Abílio spoke to Thaís only when he had to. The word "complete" cost him a hard session at one of the councils. And she gained a name as someone who "writes everything down", which opens some doors and closes others.

::: exercicio The call that leaves no trace
The person who receives your forecast asks for it not to be recorded. Write what you say on the spot, in up to four sentences, and the three-line record. Then say which legitimate reason the person might have, and what would make you look for another channel.
:::
::: solucao
On the spot: "I can wait until tomorrow so that you read it first. I do need to record it, because there are people who will organise themselves around that date. Would you like to adjust the form with me?". Record: pace and list, the chance of the promised date and of an alternative, space for the decision. Legitimate reason: fear that the number will travel without its conditions. Another channel: an order to destroy a required record, or a risk to someone who hasn't been warned.

**Marking, from 0 to 5.** Acknowledges a possible reason without accusing (1). Says clearly that it will be recorded, and for whose sake (1). Gives the person time and influence over the form, and not over the number (1). The record has a condition, a chance and a place for the decision (1). Knows where the conversation ends and another channel begins (1).
:::

**One step up.** A principal agrees before the crisis that every forecast has a short record and an owner, so that writing doesn't look like an attack. A director asks herself why a superintendent is afraid of a piece of paper. If the last person who recorded a risk was called in to explain herself, and the one who stayed quiet was promoted, "don't send it in writing" is the policy of the house, only spoken in a low voice.

## When opinion is worth more than the jar
The outside view doesn't always win. Miranda recalls a review by Jørgensen in which 10 of 16 studies found expert opinion more accurate than formal models [@miranda2020, p. 8]. The reasons given help you decide: little data, many input variables and what the person knows about the case and the model doesn't.

::: debate Model or judgement
**For the model.** It doesn't tire, doesn't want to please and doesn't forget the bad weeks. The research tradition that Dietvorst and colleagues sum up finds models beating people in many fields, from school marks to diagnoses [@dietvorst2018].

**For judgement.** It knows that Igor is going on holiday, that the supplier has gone bankrupt, that item 31 is a project in disguise. No jar contains what happens for the first time.

**Where each one wins.** Work that repeats itself, honestly counted: start with the jar. New work or a new team: start with opinion, in three points, and replace it with counts week by week. In both cases, use the other as a challenge. When jar and person disagree a lot, the disagreement is the information: one of them knows something the other doesn't.
:::

If you are going to adjust the jar with judgement, set three limits, in writing and before seeing the deadline: the reason, the size and who proposed it. Then compare, at each delivery, the forecast with the adjustment and without it. In a few months you will know whether your adjustments help. Some probably do, and others only soothe.

## When not to forecast this way
- **A short list.** With three items, ask the people who will do them. The total of a few items depends too much on each one.
- **Discovery.** If nobody knows yet what will be done, there is no $N$. Forecast the end of the investigation, with a time limit, and not the end of the product.
- **One dependency rules.** If everything waits for a permit, the deadline is the permit's. The team's history doesn't hurry it; see [aula:dependencia].
- **The date won't change because of the forecast.** If the date is decided and nothing can come out, the sum only serves to hand out blame. First ask what would be done with a bad result.

# agora
## Exercises, from the jar to the panel
::: exercicio 1. Reading the table from both sides
A team's history is 3, 5, 2, 4, 6 and 4, and 24 items are left. The exact sum gave: 6 weeks in 56 of every 100 futures, 7 in 90 and 8 in 99. (a) What deadline comes out of the sum with the mean, and what chance does it have? (b) What deadline do you promise for at least 85 in 100? (c) The history has six weeks and you are forecasting seven. What does the $K/n$ rule say?
:::
::: solucao
(a) The mean is $24/6 = 4$, and $24/4 = 6$ weeks, with 56 in 100. Once more, the deadline from the mean lands in the middle.

(b) By the plain jar, 7 weeks.

(c) $K/n = 7/6$, more than 1. Most of the uncertainty is in what isn't known about the team, and the plain jar doesn't count it. The real chance of 7 weeks is lower than 90. The prudent answer promises 8 and sets a new sum for three weeks' time, when the jar will hold nine slips.
:::

::: exercicio 2. The queue rule
A school measured how long its last 9 classroom refurbishments took, in days: 20, 22, 25, 26, 30, 31, 35, 48 and 60. (a) What is the chance of the next one taking 48 days at most? (b) Can you promise a deadline with 95 in 100 using only these data? (c) A tenth refurbishment was abandoned halfway. What changes in (a)?
:::
::: solucao
(a) 48 is the eighth smallest of nine, and the chance is $8/10 = 80\%$.

(b) No. The longest time ever seen, 60 days, gives $9/10 = 90\%$. Reaching 95 would take at least 19 cases, because $19/20 = 95\%$. Any larger number requires an assumption about the shape of the tail, and it has to be stated.

(c) The abandoned refurbishment goes to the end of the queue, with an infinite deadline. There are ten cases, 48 is still eighth, and the chance falls to $8/11 \approx 73\%$.
:::

::: exercicio 3. The list that grows
A team finishes 6 items a week on average and has 60 on its list. (a) With nothing coming in, what is the mean deadline? (b) And with 1, 2, 3 and 4 arrivals a week? (c) Show that each extra arrival costs more than the previous one. (d) What would you say to someone who asks for "only one more a week"?
:::
::: solucao
(a) $60/6 = 10$ weeks.

(b) The balance is $6 - r$. With 1, $60/5 = 12$. With 2, $60/4 = 15$. With 3, $60/3 = 20$. With 4, $60/2 = 30$.

(c) Let $f(r) = N/(m - r)$, with $r$ smaller than $m$. The increase on going from $r$ to $r+1$ is
$$ f(r+1) - f(r) = \frac{N}{(m-r-1)(m-r)} $$
When $r$ grows, both factors in the denominator shrink, and the increase grows. In the example: 2, 3, 5 and 10 weeks.

(d) "The first costs two weeks; the fourth, ten. Which one are we on?" The answer requires counting the arrivals, and hardly anyone counts them.
:::

::: exercicio 4. Finding the direction
Over six Fridays, the forecast date of a project was: 10 May, 14 May, 17 May, 23 May, 28 May and 2 June. The manager says: "the forecast is working, it updates itself". Do you agree? Which three things would you look for first?
:::
::: solucao
No. A coherent forecast sways both ways. If each revision had the same chance of moving forward or back, five slips in a row would happen in $(1/2)^5$, about 3 in 100. The sum is approximate, because a revision may also leave the date unchanged, and it serves to justify the question.

Look for: items that came in without being counted; items given as done that came back; and a change in the team or in the kind of work after the weeks in the jar. The second is found by comparing today's list of finished items with the one from a month ago. The updating is good. What it is saying is that something is missing from the jar.
:::

::: exercicio 5. Why hitting 85% isn't enough
A forecaster answers, for any project, "85 in 100 chance of finishing within 3 years". They followed 200 projects, and 170 finished within 3 years. (a) Are they calibrated? (b) Are they useful? (c) Propose a way of comparing two forecasters that values both things.
:::
::: solucao
(a) Yes: $170/200 = 85\%$.

(b) Hardly. They say the same for a one-week repair and for a bridge. It doesn't help anyone choose or set priorities.

(c) First, check whether each one is calibrated. Among those that are, prefer the one with shorter deadlines or narrower ranges: it is the idea of sharpness subject to calibration [@gneiting2007, p. 243]. Another way is a score that punishes both faults at once, seen in [aula:faixa]. It isn't fair to compare forecasters who assessed different projects, because one may have had the simpler ones.
:::

## A qualifying question: the same jar, three deadlines
::: exercicio 6. The fair in twelve weeks' time
A fictional team maintains the system of a network of museums. There are 60 items left, and the fair is in 12 weeks. The throughput of the last twelve was 8, 7, 9, 6, 8, 2, 1, 7, 8, 4, 3 and 3. You find out that:

- The weeks of 2 and 1 came from an outage at the provider. The contract is the same, and nothing was done to avoid another.
- Before the last three weeks, two of seven people went to another project. The director says they "should be back soon".
- About one new item a week comes in. The official report doesn't show it.
- The manager presented the jar without the outage weeks, "which was an isolated case", and concluded: "98 in 100 of finishing everything".

The sums, by the plain jar:

| Jar | Mean | Middle deadline | 85 in 100 | Finishing the 60 in 12 weeks | The same, with 1 arrival a week |
|---|---|---|---|---|---|
| All 12 weeks | 5.5 | 11 | 13 | 76 in 100 | 28 in 100 |
| Without the outage | 6.3 | 10 | 11 | 98 in 100 | 72 in 100 |
| The last 3 | 3.3 | 18 | 19 | 0 in 100 | 0 in 100 |

Write one page for the director: which jar you use, what you recommend for the fair and what she needs to decide. Say what your answer doesn't know.
:::
::: solucao
**The manager's jar doesn't stand.** Removing the outage would require its cause to have gone, and it is still there. And the number ignores the arrivals: with them, even his jar falls from 98 to 72.

**The other two are defensible, and they answer different questions.** The 12-week one describes the team **if the two people come back soon**. The one with the last 3 describes the team **as it is today**, with only three slips, which is very few. The choice between them depends on a decision by the director, and not on statistics.

**A possible page.** "Today the team finishes close to 3 items a week. At that rate, the fair will have around 40 items before taking off those that come in. If the two people come back this week, the pace may rise to 5 or 6, and even then finishing the 60 is unlikely while one item a week keeps coming in: about 28 in 100. I recommend three decisions by Friday: (1) a written date for the return of the two people, or confirmation that they aren't coming back; (2) nothing new until the fair, except a serious fault; (3) the choice of the 35 items that can't be missing, done first. I will redo the sum in three weeks."

**What it doesn't know.** Whether the items left are larger than those finished. How much the people's return yields at first, because relearning takes time; see [aula:brooks]. Whether there will be another outage. And three weeks aren't enough to tell a slower team from a bad month.

**Marking criteria.** (i) Rejects the jar without the outage and explains why: 20%. (ii) Links the choice between the other two to the decision about the people: 25%. (iii) Includes the arrivals: 15%. (iv) Turns the forecast into essential items and into decisions with an owner and a date: 25%. (v) Declares what it doesn't know, including the size of the history: 15%. **Marks are lost** by presenting a single number, by averaging the three jars and by proposing overtime to close the sum without saying who will do it.
:::

## A half-hour script for the first forecast
1. **Agree on what finished means** (5 min). One sentence that two people would apply in the same way.
2. **Count the last ten to twenty weeks** (10 min). By date of completion. Zeros stay. Note the arrivals too.
3. **Ask what has changed** (5 min). Before doing any sum. Cut there, with the reason.
4. **Draw with a jar of jars** (5 min). Middle deadline and 85-in-100 deadline.
5. **Fill in the sheet** (5 min). Whoever chooses the chance signs it.

If there is only time for one of the steps, do the second. An honest history without a simulation helps more than a simulation without an honest history.

## A small study you can do
**Question.** In your team, does the jar forecast better than people's guesses?

**Method.** For twelve weeks, every Monday, record two forecasts for the same question: "how many items will we finish in four weeks, with an 85 in 100 chance of it being at least that?". One comes from the jar of jars. The other, from the mean of the answers that each person wrote in silence. Keep both in an envelope, with a date.

**Measure.** For each forecast, note whether it was kept and how many items were left between what was promised and what was delivered. The better method keeps close to 85 in 100 and leaves less over.

**Threats to validity.** The windows overlap, and twelve forecasts are worth three or four independent ones: treat the result as a clue. People may work to confirm their own guess: don't show the envelopes before the end. If someone counts the items knowing what was forecast, the definition of finished may give way: ask someone who hasn't seen it to count.

**What to publish.** Both scores, with the counts, and the cases in which the methods disagreed a lot. Those are the cases you learn from.

# lembrar
## What is firm and what is a bet
| Statement | Standing |
|---|---|
| The deadline from the mean is kept in close to half of the futures | Proved for the jar; holds for similar totals |
| The plain jar promises more than it knows | Shown here, by the $K/n$ term |
| More draws don't repair a short history | Proved, and an explicit warning in the literature |
| Bad weeks in groups break the promise | Measured in this lesson, in invented worlds |
| Counting items forecasts as well as adding points | One company's account; we found no controlled study |
| History forecasts better than opinion | It depends: there are reviews and cases on both sides |
| Using history makes the project go faster | Nobody should promise that; forecasting isn't speeding up |

## What is still open
::: aberto How much memory a team's weeks have
The damage measured here used a strong, invented memory. In this search we didn't find a survey of how much one week of throughput pulls the next in real teams. **How to investigate:** in a set of teams with two years of records, measure the correlation between neighbouring weeks after taking out holidays and changes of staff. **Threat:** the date on which someone closes the item in the system isn't the date it was ready, and closing everything on Fridays creates a false memory.
:::

::: aberto Whether one team's history serves another
Kula and colleagues show that a team's past performance helps to explain the deviation of its deliveries, and suggest models that learn from a recent window and forget old data [@kula2022, p. 3584 and 3587]. What remains is to know how much can be borrowed between teams when one of them is new. **How to investigate:** forecast new teams with their neighbours' jar and change little by little to their own. **Threat:** companies create new teams for difficult work.
:::

::: aberto Which promise people keep
A forecast changes what it forecasts. A loose deadline can make the work fill the slack, and a tight one can cut quality. Forecasting from history assumes that none of this happens. **How to investigate:** draw lots, among similar items, for whether the team is told the forecast. **Threat and ethics:** nobody should be deceived about a deadline that affects them; the design needs consent and a way of telling people afterwards.
:::

## What would change this lesson's conclusion
The recommendation to start with the jar would fall if a test with many teams showed that opinion, well collected, is right as often as it is. It would also change if counting items proved so open to inflation that no history survives six months of use. And the rule of including ignorance about the mean would lose importance in teams with years of stable records, where $K/n$ is small. In those, Caetano's plain jar is enough.

## Take this to work on Monday
- **When they ask for a date:** "what chance of failing do you accept, and who pays if we fail?".
- **When they show a simulation chart:** "where did the slips come from?".
- **When someone says 95 in 100:** "how many weeks of history do we have, and how many are we forecasting?".
- **When they delete a bad week:** "what guarantees that it won't come back?".
- **When the date slips again:** "what is happening that the jar doesn't know?".

The jar doesn't foresee the sea. Nor does it do us the favour of saying so by itself. Someone has to write beside the number what it assumes, and that line is usually the most useful part of the forecast.
