# ideia
## The board answers three similar questions, and the division serves one of them well
The level 14 lesson [aula:little] proves why the law holds and what it asks of a computer service. The subject here is different: what one person can honestly tell another, starting from the counts on a board. The difficulty lies in the families' question. "How long does it take?" sounds like one question. It is three.

1. **How long did it take for those already finished?** This is a question about the past. The finished requests answer it.
2. **How long have the ones still waiting been here?** This is a question about the present. The age of what is open answers it.
3. **How long will mine take, starting today?** This is a question about the future. Nobody has that figure; it can only be forecast.

When the board has been balanced for a long time, the first and the third have the same average, and dividing 24.8 by 6 speaks for both. Away from balance the three answers drift apart, and further on you will see a public case in which one institution publishes three different times, all of them correct.

Half a century after the article that gave the law its name, John Little drew the line between past and future: the equality is exact after the fact, once the record exists. It belongs to the business of measuring, not of forecasting. Anyone who wants to forecast gathers many periods and uses ordinary statistics [@little2011, p. 538].

::: definicao The counts of a board
Choose a start point and a finish point for the items. Observe a period of length $T$.

- $L$ is the average, over time, of the number of items started and not finished.
- $\theta$ is the **throughput**: items finished in the period, divided by $T$.
- $W_k$ is the time of item $k$, from start to finish. The average among those finished is $\overline{W}$.
- $a_k$ is the **age** of an open item: the time from its start until now.
:::

The definitions follow the four mandatory measures of the Kanban Guide: work in progress, throughput, age and cycle time. The guide points out that start and finish are the team's choice [@kanbanguide2025]. The difference from the server room lies in $\theta$. There, arrivals usually come from outside, and they are what gets measured. On a board, what can be counted with confidence is what went out.

John Little and Stephen Graves dealt with this swap. Using departures in place of arrivals is the habit of operations management, and it needs two guarantees that the supermarket of the classic example had for nothing. The first is **conservation**: everything that comes in is finished and leaves, and the two average rates are equal. The second is less well known: the **average age** of the work in progress must be neither growing nor shrinking [@littlegraves2008, p. 92-94]. The office in our case checked the first. It had no way of checking the second, because it kept no dates. There is a formula for what that costs, and it appears in the part where the numbers run.

```svg alt="A vertical line marks today. On the left, a complete bar for a finished request. In the middle, a bar that began earlier and reaches today. On the right, a dashed bar that begins today." legenda="Each bar is a request. The blue one has finished and its duration is known. The yellow one is open: only its age is known. The dashed pink one starts today: its duration is a forecast. Asking how long it takes without saying which of the three mixes past, present and future."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M200 34V200" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 5"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">today</text><rect x="30" y="66" width="130" height="24" rx="5" fill="#6aaeff"/><text x="30" y="58" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">already out</text><text x="212" y="83" font-size="15" fill="#a9b7c6" text-anchor="start">duration is known</text><rect x="84" y="118" width="116" height="24" rx="5" fill="#facc15"/><text x="30" y="110" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">still open</text><text x="212" y="135" font-size="15" fill="#a9b7c6" text-anchor="start">only its age is known</text><rect x="200" y="170" width="150" height="24" rx="5" fill="none" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="8 5"/><text x="212" y="162" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">enters today</text><text x="188" y="187" font-size="15" fill="#a9b7c6" text-anchor="end">forecast</text><text x="200" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">each bar is one request</text></svg>
```

## Other fields discovered the same sum, and each of them brought a warning
Dividing a stock by a flow is an old idea with many names. The warnings each field wrote beside it are the useful part.

| Field | The stock | The flow | The time | The warning |
|---|---|---|---|---|
| Epidemiology | existing cases | new cases a year | duration of the illness | the population must be in a steady state [@freeman1980] |
| Courts | pending cases | cases closed in the year | turnover time | it shows the present; the trend is in another index [@castelliano2023, introduction] |
| Surgical waiting list | people on the list | people treated | average wait | outside the steady state, you cannot get from one measure to the other [@dixon2009, p. 10-12] |
| Factory | parts in process | finished parts | time to get through | parts must not get lost, and the age must not change [@littlegraves2008, p. 93-94] |

**In epidemiology**, Jonathan Freeman and George Hutchison wrote in 1980 that, in a stable population, any two of the three numbers give you the third. They added an idea that suits any board: people who study *existing* cases and people who study *new* cases see durations with different distributions, and a comparison between two treatments can even change sign depending on the series chosen [@freeman1980]. Moving that to our subject: two teams compared by what is open on the board can come out in the reverse order when compared by what they finished.

**In the courts**, the sum even has a surname. Caio Castelliano and Tomas Guimaraes report that the backlog index, pending cases divided by resolved cases, is also called the Cappelletti-Clark index, and that the European commission for the efficiency of justice uses it across more than forty countries, because case-by-case data are very hard to obtain [@castelliano2023, introduction and section 1]. It is the office's reason too: people divide because the dates are missing.

**On surgical lists**, the economists Huw Dixon and Luigi Siciliani derived the equality period by period and noted that it is "intuitively expected". What interested them came next: the distribution of those on the list and the distribution of those treated are different, and public targets tended to look at the first [@dixon2009, p. 10 and 14].

None of these fields uses the sum as proof that the service is doing well. All of them use it as a cheap stand-in for a record that does not exist.

## Where the clock starts changes the number, and changes whose wait it is
Suppose a family asks for a transfer on a Monday. The office writes it in a notebook, and the following Monday somebody moves the request to the board. The card stays there for four weeks. The office will say four. The family will say five. Both numbers obey the law, each with its own boundary.

::: teorema Boundaries that fit together
If every item goes through a wait outside and then through the board, and if the averages exist, then, with the same throughput $\theta$ in both parts,
$$ \frac{L_{\text{outside}} + L_{\text{board}}}{\theta} = \frac{L_{\text{outside}}}{\theta} + \frac{L_{\text{board}}}{\theta} = W_{\text{outside}} + W_{\text{board}} $$
:::
::: demonstracao
The number of items in the two parts together is, at every instant, the sum of the two numbers. The time average of a sum is the sum of the averages. As every item crosses both parts, the throughput leaving one is what enters the other and, in a steady state, it is the same. Apply the law to each part and to the whole. $\blacksquare$
:::

The proof is short and has a political consequence. A team can halve $W_{\text{board}}$ by holding requests in the notebook. The sum does not change, and the dashboard improves. That is why it is worth asking, of any published average time: **does the clock start when the person asks or when the team accepts?**

The Kanban Guide allows more than one start and finish point [@kanbanguide2025]. This lesson suggests measuring both. The inner one helps the team to improve. The outer one is what you tell the person who is waiting.

::: limite What the sum does not separate
The division gives a length of stay. It does not say how much of it was work and how much was waiting, nor whether the waiting was needed. For that you have to follow requests from beginning to end, the subject of [aula:vsm]. Nor does it say what happens if the team opens fewer items at once: the lesson [aula:wip] deals with that effect.
:::

# imagine
## The nursery gets it right because somebody decided to replant
**Where it is right.** Thirty seedlings, five a week, six weeks. Both numbers can be seen from the door, and nobody needed a label.

**Where it misleads.** In the nursery, a seedling comes in only when another goes out. The owner built that balance. In an office, families decide what comes in, and balance is a coincidence that has to be checked every week.

**What it hides.** Imagine that three of the thirty seedlings belong to a species nobody buys. They stay in the bed for years. The nursery still has thirty, still sells five a week, and the sum still gives six. For the seedlings that move, the time is shorter: 27 divided by 5, or 5.4 weeks. For the three forgotten ones there is no end in sight. The average of six describes none of them. Little and Graves tell a similar story, with dolls in a shop, and the conclusion is the same: look at the age of what is standing still, as well as at the quantity [@littlegraves2008, p. 94-95].

# preveja
## Highly educated people get the balance between inflow and outflow wrong
The right answer to the prediction was 4 weeks, and the step that entitles you to it is comparing arrivals with completions. That step looks trivial. Research shows that it fails a great deal.

Matthew Cronin, Cleotilde Gonzalez and John Sterman showed 173 graduate students at MIT a chart of the people entering and leaving a shop each minute. Most had technical training, and all had studied calculus. Almost all of them read the chart well: 96% found the minute with most people entering and 95% the minute with most people leaving. When asked in which minute there were **most people inside**, 44% got it right. For the minute with fewest people, 31% [@cronin2009, baseline experiment and table 1].

The mistake has a pattern. About 29% answered that the shop is fullest when the *difference* between entering and leaving is greatest. The authors call this the correlation heuristic: supposing that the stock has the same shape as the flow [@cronin2009, baseline experiment]. The shop keeps filling as long as more people come in than go out, even if the difference is shrinking. The peak comes at the instant the two curves cross.

The authors tried to help. They used fewer points, replaced the chart with a table and with text, and changed the shop into a bathtub and into cars. Performance stayed low [@cronin2009, experiments 1 and 2]. In their view the cause is neither lack of attention nor trouble with charts.

::: exemplo The same mistake in a Monday meeting
"Nine came in last week and seven this week. The queue is getting shorter." With 6 completions a week, the queue grew by 3 and then grew by 1. What fell was the speed of growth. The correct sentence is: "the queue is still growing, more slowly".
:::

::: limite How far this study goes
These are paper tasks, with students at elite universities and no large prize for getting them right. The study shows that education does not protect people from the mistake. It does not measure how often teams go wrong with their own board on the wall.
:::

## Intuition about the queue fails at national scale too
It seems safe to predict that more completions shrink the queue. Michael Goldacre, Anthony Lee and Bernard Don tested the idea on admission lists at English hospitals and published the result in 1987. They did not find the simple relation they expected. When admissions from the list rose, the size of the list tended, if anything, to rise as well. Among the explanations they consider, one is likely, in their view: the ability to treat leads patients and doctors to turn into a request a need that had gone unspoken [@goldacre1987].

Eight years later, John Newton and colleagues asked again with national data from 1987 to 1994, and separated the two flows. Admissions moved together with new additions, with a correlation of 0.84. Once the effect of additions was removed, more admissions did come with a shorter list: a correlation of −0.62. The study concludes that admitting more people improved waiting times and did not reduce the size of the list, because additions rose at the same time [@newton1995].

Together the two studies teach a better way to predict. The question "if we finish more, will the queue fall?" is incomplete. What is missing is: **"what happens to arrivals when people notice that we are finishing more?"**

## What the team's memory offers in place of the sum
In the lesson's case, Marta said ten weeks and Edson two. Each answered with the last memorable request. This lesson's reading is that both answered a different question from the one they were asked: which case comes to mind, and not what the typical time is. We did not look here for a study that measures this mistake in front-desk teams.

The record has the opposite flaw. The time of a single request carries little information about the next one. John Flournoy and colleagues analysed more than 55,000 monthly observations of cycle time in 216 software organisations, and concluded that any single observation is a weak signal of typical performance, so much does the time vary between people and within the same person [@flournoy2025, abstract]. Marta's ten-week case did happen. It is no forecast for whoever arrives next.

# rodar
## What the division charges to those who finish
Ravi divided the average number open by the completions. The level 14 lesson proves a version with leftovers, computed over those who *arrive*. On a board, what you have to hand is those who *leave*. The leftover changes shape too, and takes on a meaning that helps you manage.

::: teorema Little's law for a board that never empties
In a period of length $T$, $n$ items are finished. Let $\overline{W}$ be the average of their complete times, counted from their true start, even if it came before the period. Let $A_0$ be the sum of the ages of the items open at the beginning, and $A_T$ the sum of the ages of those open at the end. Then
$$ \frac{L}{\theta} = \overline{W} + \frac{A_T - A_0}{n} $$
:::
::: demonstracao
Every item present during the period ages by one day a day while it is open. The time an item spends inside the period is therefore its age on leaving observation minus its age on entering it.

For a finished item, the final age is $W_k$. For an item still open, it is its age at $T$. The initial age is zero for those that began during the period. Adding up all the items, the total time spent on the board is
$$ \int_0^T N(t)\,dt = \sum_{\text{finished}} W_k + A_T - A_0 $$
The left-hand side is $L\,T$. Divide everything by $n = \theta\,T$. $\blacksquare$
:::

Read the result in words. The division gives the average time of those that finished **plus the ageing of what was left behind**, shared among those that finished. There is no assumption about chance, order or stability. It is bookkeeping.

Three consequences come out of the same line.

- **Constant summed age.** The leftover is zero, and the division gives the average time of the finished items. This is Little and Graves's second guarantee, now with a size [@littlegraves2008, p. 94].
- **The team picks the quick ones.** The hard ones age, $A_T$ rises, and the division gives a number **larger** than the average of the finished items. If the dashboard shows 3 weeks and the division shows 5, somebody is growing old on the board.
- **The team clears the old ones.** $A_T$ falls, and the division gives **less** than the average of the finished items. The published time gets worse in the very month when the queue improved.

## Brazil's courts publish all three answers
The third consequence looks like a curiosity until you open *Justiça em Números 2025* (Justice in Numbers), the report of Brazil's National Council of Justice, with data for 2024. For the whole country, it gives:

- 80.6 million cases pending at the end of the year, against 85.2 million at the end of the year before [@cnj2025, p. 246 and 248];
- 39.4 million new cases and 44.8 million closed [@cnj2025, p. 246];
- **a turnover time of 1 year and 10 months**, defined as pending divided by closed [@cnj2025, p. 247];
- **an average time for closed cases of 2 years and 6 months** [@cnj2025, executive summary];
- **an average age of pending cases of 4 years**, against 4 years and 1 month in 2023 [@cnj2025, p. 275].

How long does a court case take in Brazil? A year and ten months, two and a half years or four years? All three numbers are official and appear in the same document. A journalist in a hurry picks one. You already know that they are three questions. The theorem lets you go further and ask whether the three agree.

```python rodar
START, END = 85.2, 80.6  # millions of open cases
NEW, RETURNED, CLOSED = 39.4, 2.2, 44.8
AGE_START, AGE_END = 4 + 1 / 12, 4.0  # years, on average


def in_months(years):
    months = round(years * 12)
    return f"{months // 12} y {months % 12} m"


expected = START + NEW + RETURNED - CLOSED
print(f"expected stock {expected:.1f}, published {END}")

turnover = END / CLOSED
average_stock = (START + END) / 2
ratio = average_stock / CLOSED
ageing = END * AGE_END - START * AGE_START
print("turnover time            ", in_months(turnover))
print("average stock ÷ closures ", in_months(ratio))
print(f"summed age changed by {ageing:.0f} million years")
print("time of those closed     ", in_months(ratio - ageing / CLOSED))
```

The last line used the stock, the closures and the ages, and nothing about how long the closed cases had lasted. It came to 2 years and 5 months. The report publishes 2 years and 6 months. Numbers for one country, gathered by different routes, meet with a month between them.

The leftover explains what looked like a contradiction. In 2024 the courts closed many old cases, under a specific policy for tax enforcement that took 5.5 million of them out of the stock [@cnj2025, p. 246]. The summed age fell by about 26 million years. Closing old cases pushes up the average time of closed cases and pulls down the turnover time. The report reads its own data in this way: the oldest cases were the ones pushed forward that year [@cnj2025, p. 275].

::: limite What this check does not guarantee
The sum is this lesson's, not the report's. It uses averages rounded to months, and half a month of rounding in each age moves the result by up to two months. The average stock was approximated by the mean of two photographs, December to December. The age of pending cases excludes the enforcement of criminal sentences [@cnj2025, p. 272]. Suspended cases count in the stock. The agreement is a good sign about the coherence of the data. It does not prove that each part is right.
:::

## The first test is the balance, and it seldom closes
Before dividing, Ravi added up. The equivalent in the national report is the first line of the program: 85.2 million, plus 39.4 that came in, minus 44.8 that went out, gives 79.8. The figure published is 80.6. The report explains the direction of the difference: some closed cases go back into progress without counting as new, and there were 2.2 million of them in 2024 [@cnj2025, p. 247]. With those added, the expected figure becomes 82.0, and now 1.4 million are missing on the other side. The text does not comment on this second difference. There is even a slip that illustrates the point: the fall in the stock appears as 3.5 million on one page and as 4.5 million on the next [@cnj2025, p. 246-247]. Subtracting the numbers in the chart gives 4.6.

```svg alt="Bars in steps: it starts at 85.2 million, rises by 39.4 new and 2.2 reactivated, falls by 44.8 closed and reaches 82.0 expected, against 80.6 published" legenda="Millions of cases, Brazil, 2024. Read from left to right. The green bars come in, the pink one goes out. The gap between the dashed line and the top of the last bar, 1.4 million, is what the published counts do not explain."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="18" y="92.0" width="58" height="98.0" rx="3" fill="#6aaeff"/><text x="47" y="85.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">85.2</text><text x="47" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">open</text><text x="47" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">end 2023</text><rect x="94" y="46.7" width="58" height="45.3" rx="3" fill="#34d399"/><text x="123" y="39.7" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+39.4</text><text x="123" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">new</text><rect x="170" y="44.2" width="58" height="2.5" rx="3" fill="#34d399"/><text x="199" y="37.2" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+2.2</text><text x="199" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">return</text><rect x="246" y="44.2" width="58" height="51.5" rx="3" fill="#f472b6"/><text x="275" y="37.2" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">−44.8</text><text x="275" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">closed</text><rect x="322" y="97.3" width="58" height="92.7" rx="3" fill="#6aaeff"/><text x="351" y="90.3" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">80.6</text><text x="351" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">open</text><text x="351" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">end 2024</text><path d="M246 95.7H392" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 4"/><text x="351" y="67.7" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">82.0</text></svg>
```

A difference of 1.4 million is less than 2% of the stock. For a system with dozens of courts, that is a good result. What matters is the habit: **whoever publishes the balance shows the size of what they do not know.**

England has given this difference a name. Every month its health service publishes how many people joined the waiting list, how many completed their pathway and how many are still there. The three counts do not close, and the leftover is called **unreported removals**: opening stock, plus arrivals, minus completions, minus closing stock [@nhse2026, summary]. On average they were 17% of all removals before the pandemic and 14% since 2021 [@nhse2026, summary].

What is inside the leftover? According to the service: treatments recorded too late for the month, duplicate entries, missed first appointments, referrals that were declined, a change of system [@nhse2026, background]. The Nuffield Trust, a research centre, looked at the same number from another angle. It calculated about 245,000 unreported removals a month between April 2023 and March 2025, and pointed out that the list had fallen by fewer than 30,000 between April and May 2025. The fall being celebrated is much smaller than the part that goes unexplained [@nuffield2025]. The text accuses nobody of fraud. It says that, without knowing what is in the leftover, the suspicion will remain.

The two readings are compatible. A leftover can be entirely legitimate and still stop an outsider from trusting the fall.

::: experimento Balance your own board
Write down the items open today. In two weeks, count again, together with those that came in and those that were finished. Work out: open before, plus arrivals, minus finished, minus open now. If it does not come to zero, go after every card. The usual finds are an item that was deleted, an item split into three, an item that came back from "done", an item born straight into the middle column. Each one is a counting rule that nobody had agreed.
:::

## The law tests a target before anyone promises it
A director asks for three things at once: at most 30 items open, 10 finished a week and an average time of two weeks. Each request sounds reasonable. Together they are impossible in a steady state: $30/10 = 3$, not 2. Among the three averages there are two free choices, and the third is a consequence. A target that fixes all three is either redundant or contradictory.

The test takes a minute and avoids a bad year, because a contradictory target pushes people towards the only place where it can be met: the definition of what counts. If 30 and 10 are guaranteed and two weeks are demanded, somebody will start the clock later.

Apply the test to the national case. The report compares Brazil's turnover time, 1 year and 10 months, with Europe's, 7 months [@cnj2025, p. 262]. What would it take to match it?

- **Keeping the closures of 2024**, 44.8 million a year, the stock would have to fall to $\text{44.8} \times 7/12 \approx \text{26.1}$ million, about a third of today's. At the pace of 2024, the largest fall in the series, 4.6 million a year, that would take some twelve years.
- **Keeping the stock**, closures would have to rise to $\text{80.6} \times 12/7 \approx 138$ million a year, three times as many.

The sum is this lesson's; it supposes a constant pace and ignores the fact that countries count cases in different ways. Castelliano and Guimaraes reach a similar conclusion by another route: to reach the European average, Brazilian courts would have to close more than they receive for several years running, and the pressure that sustains that pace eases as the stock falls [@castelliano2023, conclusions]. **The law does not say whether the target is a good one. It says what else has to change for the target to be possible.**

## Six weeks of counts leave a wide margin
The office used six weeks. How far would the result move with a different six? The simulation below creates a board with a true average time of four weeks. Requests always arrive on Monday, six on average, and each needs one, two, three or ten whole weeks. The program draws two hundred histories of six weeks and applies Ravi's division to each. The numbers are invented for the lesson.

```python rodar
from random import Random

DAYS, WEEKS = 5, 6


def board(seed, counting_day):
    """Six weeks of counts from a stable board."""
    draw = Random(seed)
    items, photos, done = [], [], 0
    for day in range((60 + WEEKS) * DAYS):
        measuring = day >= 60 * DAYS
        if day % DAYS == 0:
            arriving = sum(draw.random() < 0.6 for _ in range(10))
            items += [draw.choice((5, 10, 15, 50)) for _ in range(arriving)]
        items = [left - 1 for left in items]
        ready = sum(left == 0 for left in items)
        items = [left for left in items if left > 0]
        if measuring:
            done += ready
            if day % DAYS == counting_day:
                photos.append(len(items))
    return sum(photos) / done


def summary(counting_day):
    cases = [board(s, counting_day) for s in range(200)]
    cases.sort()
    return cases[10], sum(cases) / 200, cases[190]


print("true time: 4.0 weeks")
for name, day in (("Monday", 0), ("Friday", 4)):
    low, middle, high = summary(day)
    print(f"counting on {name}: mean {middle:.1f}, from {low:.1f} to {high:.1f} in 90% of cases")
```

There are two lessons here. The first is the size of the margin: counting on Monday, in 90% of the histories the estimate fell between 3.2 and 5.1 weeks. The office's 4.1 deserves to be stated as "between three and five".

The second is the bias. Someone who counts on Friday afternoon, after the completions and before the arrivals, sees the board at its emptiest. The estimate comes out a week short, *every time*, and six more weeks of data do not correct it. The case was exaggerated on purpose, with everything arriving on Monday and leaving on Friday. The remedy is well known: count every day, or vary the day. The office's sheet records the end of each week, so its 24.8 may be below the true average.

# linhas
## Each column and each type of request has its own sum
The board with three columns showed one, two and one week. Why are you allowed to add them? Because each column is a boundary, and the theorem on boundaries that fit together holds for as many parts as you like. The condition is that every request passes through all of them once.

With rework, the condition fails. Suppose that one request in two goes back from issuing to analysis, once. Analysis then handles 1.5 passes per request on average. With nine cards in the column and six requests finished a week, the column accounts for $9/6 = \text{1.5}$ weeks **of the request**, in one and a half passes. Each pass lasts a week. Dividing by the number of *passes* measures the stage; dividing by the number of *finished requests* measures how much the stage costs each family. Both sums are correct, and only the second can be added to the other columns.

The other way to divide is by type of request.

::: teorema The overall average is weighted by completions
If the items are of types $j$, with average number open $L_j$, throughput $\theta_j$ and average time $W_j$, and if the law holds for each type, then
$$ \frac{L}{\theta} = \sum_j \frac{\theta_j}{\theta}\, W_j $$
:::
::: demonstracao
$L = \sum_j L_j$, because each open item is of one type only. By the law within each type, $L_j = \theta_j W_j$. Divide by $\theta$. $\blacksquare$
:::

Suppose that, of the six requests a week, five are simple and take two weeks, and one depends on another school and takes fourteen. The number open is $5 \times 2 + 1 \times 14 = 24$. The average is four. **No family waits four weeks.** And more than half of the cards on the wall, 14 out of 24, are of the rare type. Looking at the board, you conclude that the office's work is made of hard cases. Looking at the completions, you conclude that almost everything is simple. Both are looking at the same service.

The practical rule is to split by type whenever the difference would change the answer you give. Two numbers, "two weeks for a simple one, fourteen when it depends on another school", are worth more than one. If there are many types, each count becomes small, and the margin from the previous simulation grows.

## A real team, measured column by column
Miika Leskinen's dissertation, at Aalto University, measured four systems teams in a Finnish transport agency. The second has seven columns, with the average time in each [@leskinen2015, p. 75-76].

| Column | Mean, in days | Median, in days |
|---|---|---|
| Product backlog | 23.2 | 7.8 |
| To do | 2.8 | 1.1 |
| In development | 4.5 | 1.2 |
| Waiting for acceptance testing | 5.3 | 5.0 |
| Acceptance testing | 0.6 | 0.0 |
| Done, waiting to move on | 13.4 | 1.1 |
| Ready for production | 7.5 | 0.7 |

The means add up to 57.3 days, exactly the average total time that the dissertation publishes for the team [@leskinen2015, p. 72]. Development accounts for 4.5 of them, or 8%. Anyone wanting to speed this team up by hiring programmers would be touching a twelfth of the problem.

The table teaches two more things. The **medians do not add up**: their sum is 16.9 days, and that is neither the median of the total nor anything else. Only the mean has that property, which is why the law speaks of it. And the distance between the two columns gives forgotten cases away. In the backlog, half of the items stay up to 7.8 days, and the mean is three times that.

One interviewee pointed to acceptance testing as the team's bottleneck. Its two columns add up to 5.9 days. The wait after "done" has 13.4 [@leskinen2015, p. 75]. The opinion was not absurd, and the measurement showed a bigger place to look. How to choose where to act is the subject of the next lesson, [aula:restricao].

The first team in the same study illustrates the other danger. Over 180 days, unresolved items fell from about 280 to 130, a victory on the chart of quantities. Their average age was rising [@leskinen2015, p. 73]. The dissertation warns that this team's board was not kept up to date during the work, so treat the case as a sign and not as proof.

## In a growing queue, those leaving and those arriving live through different times
The short part shows the notice that went out of date on the door. The division there was by 6, the completions. Why not by 9, the arrivals? In balance it makes no difference. Away from balance, each divisor answers a different person.

::: teorema Two times in a growing queue
Requests come in at a constant rate $\lambda$ and leave at a constant rate $\mu < \lambda$, in order of arrival. At the start $N_0$ are open. Treat the quantities as continuous. At instant $t$, with $N(t) = N_0 + (\lambda - \mu)t$ open:

- whoever **arrives** at $t$ will wait $N(t)/\mu$;
- whoever **leaves** at $t$, if they arrived after the start, has waited $N(t)/\lambda$.
:::
::: demonstracao
Whoever arrives at $t$ leaves when the $N(t)$ found there have left. That takes $N(t)/\mu$.

Whoever leaves at $t$ arrived at some $s$. In order of arrival, those open at $t$ are exactly those who came after them, between $s$ and $t$. There are $\lambda(t - s)$ of them. So $N(t) = \lambda(t-s)$, and their time, $t - s$, is $N(t)/\lambda$. $\blacksquare$
:::

Apply it to the enrolment counts, with 24 at the start, 9 coming in and 6 going out.

| End of week | Open | Those leaving this week have waited | Those arriving now will wait |
|---|---|---|---|
| 4 | 36 | 4.0 weeks | 6.0 weeks |
| 6 | 42 | 4.7 weeks | 7.0 weeks |
| 8 | 48 | 5.3 weeks | 8.0 weeks |

In the eighth week, an office that publishes the average of *finished* requests will say 5.3. The truth for the person at the counter is 8. The ratio between the two columns is always $\mu/\lambda$, here two thirds. **A perfect measure of the past brings the news late when the queue is growing.** The other way round, with the queue shrinking, the measure of the past frightens people more than it should.

```svg alt="Two lines rise on a chart of cumulative totals. Between them, two horizontal segments at the same moment, week eight: one to the left, 5.3 weeks long, and one to the right, 8 weeks long." legenda="The vertical axis is the cumulative total; the horizontal axis is weeks. The pink line is arrivals and the blue one departures. At week 8, go left from the departures: 5.3 weeks is what the person leaving has waited. Go right from the arrivals: 8 weeks is what the person arriving will wait."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M46 24V212H388" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M46 180.32L274 37.75999999999999" stroke="#f472b6" stroke-width="4"/><path d="M46 212.0L369 77.35999999999999" stroke="#6aaeff" stroke-width="4" stroke-dasharray="10 5"/><path d="M198 85.28V148.64" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 4"/><path d="M198 148.64H96.7" stroke="#facc15" stroke-width="3.5"/><path d="M198 85.28H350" stroke="#facc15" stroke-width="3.5"/><circle cx="198" cy="148.6" r="5" fill="#facc15"/><circle cx="198" cy="85.3" r="5" fill="#facc15"/><text x="190" y="140.64" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">out: 5.3</text><text x="296.79999999999995" y="77.28" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">in: 8</text><text x="194" y="56.23999999999998" font-size="15" fill="#f472b6" text-anchor="end" font-weight="700">arrivals</text><text x="281.6" y="138.07999999999998" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">departures</text><text x="198" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">weeks (today is week 8)</text></svg>
```

The theorem supposes order of arrival, constant completions and no abandoned request. If the office gets help tomorrow, the forecast of 8 will be too high. It is a conditional forecast: "if nothing changes".

## Hospitals paid to discover the same difference
Emergency departments in the United States advertise their waits on billboards and on the internet. The custom is to publish a **rolling average** of what the last patients seen had waited. Erjie Ang and colleagues compared this method with four others, on data from four hospitals. The rolling average errs on the low side when the wait is long. At the San Mateo hospital, in California, one in twenty lower-severity patients waited over an hour and a half **longer** than the best rolling average predicted [@ang2016, p. 17].

They also tested the pure division, the amount of work ahead over the rate of treatment. One version multiplies each professional's rate by the number on duty, and lost to the best rolling average in all four hospitals. The other uses the total rate of the service, and won in three. What won in all of them was a statistical combination that uses both as ingredients, together with the time of day and the number of professionals. Mean squared error fell by 12% to 33% against the best rolling average [@ang2016, p. 16-17 and table 3].

The same article contains a criticism that applies to the office. Many hospitals mix into the average the severe patients, seen within minutes, with the lower-severity ones, who are the only people for whom the sign is of use. The average comes out too low for its readers [@ang2016, p. 9]. It is the theorem on types, charged to people in pain.

Rouba Ibrahim's 2018 survey organises the field. Predicting from the recent wait works well in large, congested systems. It works badly in systems that are small, lightly loaded or subject to demand that changes over time [@ibrahim2018, p. 4 of the PDF]. A team's board is small and usually has changing demand. The same survey carries a warning that goes against intuition: better information does not always improve the system, because people react to the notice [@ibrahim2018, p. 4 of the PDF].

## The age of what is open is not the time of what was finished
The justice report has pending cases with an average age of 4 years and closed cases with 2 and a half. The pending ones have not even finished, and they are already older. Two effects are pulling against each other. The open item was caught **halfway through**, which shortens the measurement. And slow items stay on the board for longer, so they **appear more often** in any photograph, which lengthens it.

::: teorema Average age in a steady state
On a board in a steady state, let $\overline{W}$ be the average time of the items and $c$ the standard deviation of those times divided by the average. The average age of the open items is
$$ \overline{a} = \frac{\overline{W}}{2}\,(1 + c^2) $$
So the open ones are, on average, older than the average completion time exactly when $c > 1$.
:::
::: demonstracao
An item that lasts $w$ has, over its life, every age from 0 to $w$. The sum of its ages over time is $\int_0^w a\,da = w^2/2$. In a steady state, $\theta$ items enter per unit of time, and the average sum of the ages present is $\theta\,E[W^2]/2$. The average number present is $\theta\,\overline{W}$. The ratio is $E[W^2]/(2\overline{W})$. Use $E[W^2] = \overline{W}^2(1 + c^2)$. $\blacksquare$
:::

The first part of the sum uses the same cost argument as the lesson [aula:little]. The consequence is a diagnosis without a stopwatch. If $\overline{a} = 4$ and $\overline{W} = \text{2.5}$, then $1 + c^2 = \text{3.2}$ and $c \approx \text{1.5}$: very unequal times. Brazil's stock of cases is not in a steady state, so read that 1.5 as an order of magnitude and not as a measurement.

Dixon and Siciliani explain the same tug of war through the **chance of leaving each month**. If it is constant, the two effects cancel out, and the averages coincide. If it falls with time, the forgotten ones pile up, and the list looks older than those treated. If it rises, the list looks younger [@dixon2009, p. 15-16]. In the English data for 2004 to 2006, the last case held. In general surgery, in one quarter, those on the list had waited 2.60 months on average and those treated, by the authors' estimate, 2.87. The share past six months was 8.2% on the list and 13% among those treated [@dixon2009, p. 23]. A target written about the list told the prettier story.

The two countries sit on opposite sides of the same formula. What separates them is what happens to old cases: in the England of those years there was a target pulling them through, and the chance of being treated rose near the six-month mark [@dixon2009, p. 25]; in the Brazilian stock, many stood still.

## How long is left for someone who has already waited eight days
A mother returns to the counter. Her request went in eight days ago, at an office like the one in the challenge, with an average of 15.7 days. The tempting answer is "about eight to go". Use the challenge's own list, with 318 requests, and work out the average again for those that passed each age.

| Already waited more than | How many get this far | Their average total time | How much is left, on average |
|---|---|---|---|
| 0 days | 318 | 15.7 | 15.7 |
| 3 days | 258 | 18.6 | 15.6 |
| 5 days | 204 | 22.3 | 17.3 |
| 8 days | 149 | 27.5 | 19.5 |
| 12 days | 111 | 32.8 | 20.8 |
| 20 days | 57 | 45.0 | 25.0 |

Those who have waited longer have, on average, **more** ahead of them. Waiting does not bring the end closer: it reveals that the request is of the slow type. The effect appears when the mixture contains very different cases, and vanishes when they are all alike.

```svg alt="Six horizontal bars. The stretch already waited grows from 0 to 20 days, and the stretch still to go grows too, from 15.7 to 25.0 days." legenda="Each row is a request that reached that age. The grey stretch has passed; the yellow one is how much is left, on average. If waiting brought the end closer, the yellow would shrink from top to bottom. It grows."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="72" y="26" font-size="15" fill="#a9b7c6" text-anchor="end">gone</text><text x="96" y="26" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">still to go, on average</text><text x="72" y="58" font-size="15" fill="#e6edf3" text-anchor="end">0 days</text><rect x="84" y="40" width="85" height="25" rx="3" fill="#facc15"/><text x="126.39" y="58" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">15.7</text><text x="72" y="92" font-size="15" fill="#e6edf3" text-anchor="end">3 days</text><rect x="84" y="74" width="16" height="25" fill="#4b5968"/><rect x="100" y="74" width="84" height="25" rx="3" fill="#facc15"/><text x="142.32" y="92" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">15.6</text><text x="72" y="126" font-size="15" fill="#e6edf3" text-anchor="end">5 days</text><rect x="84" y="108" width="27" height="25" fill="#4b5968"/><rect x="111" y="108" width="93" height="25" rx="3" fill="#facc15"/><text x="157.71" y="126" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">17.3</text><text x="72" y="160" font-size="15" fill="#e6edf3" text-anchor="end">8 days</text><rect x="84" y="142" width="43" height="25" fill="#4b5968"/><rect x="127" y="142" width="105" height="25" rx="3" fill="#facc15"/><text x="179.85000000000002" y="160" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">19.5</text><text x="72" y="194" font-size="15" fill="#e6edf3" text-anchor="end">12 days</text><rect x="84" y="176" width="65" height="25" fill="#4b5968"/><rect x="149" y="176" width="112" height="25" rx="3" fill="#facc15"/><text x="204.96" y="194" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">20.8</text><text x="72" y="228" font-size="15" fill="#e6edf3" text-anchor="end">20 days</text><rect x="84" y="210" width="108" height="25" fill="#4b5968"/><rect x="192" y="210" width="135" height="25" rx="3" fill="#facc15"/><text x="259.5" y="228" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">25.0</text><text x="200" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">those who waited longer have longer to go</text></svg>
```

Out of this comes a rule for the counter that the single average would never give. Once a request passes 20 days, the sentence "it is nearly there" is false. The honest one is: "your case is of the slow type; I am going to find out at which stage it stopped". The age of the card sets a person in motion. The Kanban Guide places age among its four mandatory measures [@kanbanguide2025], and the lesson [aula:kanban] deals with how to show it on the wall.

# quebre
## Completions change when the queue changes
The lesson's recall question asks how many items may stay open for the time to fall from four to two weeks. The answer is twelve, *if throughput holds*. That condition deserves more suspicion than it usually gets, because people work differently in front of different queues.

The courts supply the longest evidence. Adalmir Gomes's thesis, at the University of Brasília, summarises studies from several countries in which a heavier load per judge goes along with more rulings per judge. One of them, from Israel, went further: appointing new judges reduced the pressure and, with it, the output of those already there [@gomes2014, p. 32]. In Gomes's own sample, 600 first-instance judges in the state of São Paulo in 2012, total workload was the variable most closely tied to the number of rulings among those in the chosen model, with a standardised coefficient of 0.33. The whole model explains about 40% of the variation [@gomes2014, p. 66 and 70].

What does that do to the sum? Suppose the team finishes 6 a week with 24 open, and that each item fewer on the board slows the pace a little. With 12 open, perhaps 5 come out. The time falls to 2.4 weeks, not to 2. The law remains true at both moments. It is the forecast that used an old number.

::: limite An association, and not a recipe
The São Paulo study is a picture of a single year, made with regression. Courts with more cases may have more rulings for reasons the model does not see, such as the type of dispute. And more rulings do not mean better justice. Interviews in the same thesis record the complaint that chasing targets too hard compromises quality [@gomes2014, abstract]. Filling the board to "motivate" people is not a conclusion this study allows.
:::

Completions can also rise for the wrong reason. Diwas KC and colleagues studied six years of data from an emergency department. Under heavier load, doctors tended to choose the simpler cases. The shift's throughput seemed to improve. Adjusted for the complexity of what was treated, it was worse, and learning from the hard cases diminished [@kc2020].

Put this together with the ageing theorem. When the team runs to the quick items, $\theta$ rises, and the division improves in the short term. The hard ones age and keep $A_T$ climbing. Months later, the bill arrives. **Throughput that rises together with the age of the oldest item is a warning, and not a victory.**

## The shortest way to a lower average is to leave the hard one until last
The finding from the emergency department has a mathematical reason. Suppose one person, a pile of requests already open and a known duration for each. In what order should they work for the average wait to be as small as possible?

::: teorema From shortest to longest
With one server and $n$ requests available from the start, increasing order of duration minimises the average time to completion and, therefore, the average number of open requests.
:::
::: demonstracao
Take an order in which a request of duration $x$ comes right before another of duration $y$, with $x > y$, and suppose the pair begins at instant $s$. They finish at $s + x$ and $s + x + y$. Swap them: they now finish at $s + y$ and $s + x + y$. The sum of the finishing times falls by $x - y > 0$, and no other request changes. As long as a neighbouring pair is out of order, swapping improves things. The best order is the increasing one. The total period does not change, and so neither does the throughput over it. By the law, a shorter average time with the same throughput means fewer open on average. $\blacksquare$
:::

With durations of 10, 1 and 1 days, taking the long one first gives finishing times of 10, 11 and 12, an average of 11. Short ones first gives 1, 2 and 12, an average of 5. **The average more than halved without anybody working harder.** The long request finishes on day 12 instead of day 10. When short requests keep arriving, it may never start.

This is a legitimate choice when it is stated and when the long ones have a deadline to protect them. It is a problem when nobody notices that it was made. The internal audit of INSS, Brazil's social security institute, examined the queue of claims between 2021 and 2023 and described this picture without the mathematics: for want of transparent priority criteria, the reduction in stocks went to services that did not have the longest waits, at the expense of claims that had stood still for longer [@inss2023, p. 17]. In the report's extract, ordinary appeals had built up 2.2 million claims with an average age of 733 days. Rural old-age pensions, in the same unit, had 152,000 and 59 days [@inss2023, p. 18].

The same document shows how the boundary of the clock appears in a real service. The time calculated by the audit **leaves out** the periods in which INSS is waiting for a document from the claimant [@inss2023, p. 12]. The choice can be defended for assessing the institute. For the person waiting for a pension, the days left out passed all the same.

Brazil's federal audit court used the division in this lesson as a public argument. In June 2021 there were 745,000 pension compensation claims at a standstill; with the staff and productivity of the time, they would take about twelve years to analyse [@tcu2022]. Nobody believes the queue will last exactly twelve years. The number serves to make visible that the pace is no match for the stock, and that is why it appeared in the decision that demanded an action plan.

## Waiting weighs more on those with less power
The formula treats every minute as equal. Sociology shows that minutes are not equally shared out. Barry Schwartz argued in the 1970s that waiting follows power: the more important the person, the more access to them is regulated, and the more others wait. The statement reaches us here through the article by Javier Auyero, who discusses it [@auyero2011, p. 3 of the PDF].

Auyero spent six months in the waiting room of the main welfare office in Buenos Aires. He describes people who wait for hours without knowing whether there will be an answer, who come back several times for the same claim and who learn that the virtue required of them is patience. The title plays on the word: instead of citizens, they become *patients* of the State [@auyero2011, abstract].

It is an ethnography of one place. It does not measure how long people wait in others. What it adds to the sum is the question of **uncertainty**. Two queues may have the same average of four weeks. In one, the person knows their position and the reason for the delay. In the other, they hear "come back on Thursday". Little's law sees no difference between the two.

So the school's notice has more to offer than a number. It can say what happens at each stage, what depends on the family, whom to contact if the time is exceeded and which cases go first. None of this changes $L$, $\theta$ or $W$. It changes who holds information in the conversation.

## A short list can be a closed door
In 2014, the inspectorate of the United States Department of Veterans Affairs published its report on the hospital in Phoenix, Arizona. It is the best documented public case we found of what can go wrong with an average waiting time.

The system had an official electronic list for first primary care appointments. On 22 April 2014, there were about 1,400 people on it. The inspection identified 3,500 more who were waiting **outside** it, most of them on unofficial lists: printed sheets and a report of requests that nobody used to call people back [@vaoig2014, p. 34-35]. Time spent off the list did not enter the official data [@vaoig2014, p. 35].

There was also the change of start point. The wait was counted from the "desired date". Thirty members of staff said they used a wrong date, which made the wait appear as zero. Eleven said that they "fixed", or were told to fix, appointments with waits of more than 14 days: they rebooked them for the same day and time, with a later desired date [@vaoig2014, executive summary]. In the hospital's official figure, 86% of primary care appointments took place within 7 days of the desired date. The inspection worked it out again from the first sign of a request and estimated 59%. The estimate did not even include those still waiting [@vaoig2014, p. 59].

The report describes poor quality of care in the cases it reviewed and says, as plainly, that it was unable to assert conclusively that the delay caused the deaths investigated [@vaoig2014, executive summary]. Repeat both sentences together. The second does not absolve the first.

```svg alt="Above a dashed line, fourteen figures of people on the official list. Below the line, thirty-five figures of people who were waiting outside it." legenda="Above the line is what the dashboard measured. Below it, those who were waiting without appearing. A division made with the number above is right as arithmetic and wrong as an answer: the boundary left most of the queue outside."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="28" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">on the official list: 1,400</text><circle cx="30" cy="50" r="6" fill="#6aaeff"/><path d="M22 69q8-15 16 0z" fill="#6aaeff"/><circle cx="56" cy="50" r="6" fill="#6aaeff"/><path d="M48 69q8-15 16 0z" fill="#6aaeff"/><circle cx="82" cy="50" r="6" fill="#6aaeff"/><path d="M74 69q8-15 16 0z" fill="#6aaeff"/><circle cx="108" cy="50" r="6" fill="#6aaeff"/><path d="M100 69q8-15 16 0z" fill="#6aaeff"/><circle cx="134" cy="50" r="6" fill="#6aaeff"/><path d="M126 69q8-15 16 0z" fill="#6aaeff"/><circle cx="160" cy="50" r="6" fill="#6aaeff"/><path d="M152 69q8-15 16 0z" fill="#6aaeff"/><circle cx="186" cy="50" r="6" fill="#6aaeff"/><path d="M178 69q8-15 16 0z" fill="#6aaeff"/><circle cx="212" cy="50" r="6" fill="#6aaeff"/><path d="M204 69q8-15 16 0z" fill="#6aaeff"/><circle cx="238" cy="50" r="6" fill="#6aaeff"/><path d="M230 69q8-15 16 0z" fill="#6aaeff"/><circle cx="264" cy="50" r="6" fill="#6aaeff"/><path d="M256 69q8-15 16 0z" fill="#6aaeff"/><circle cx="290" cy="50" r="6" fill="#6aaeff"/><path d="M282 69q8-15 16 0z" fill="#6aaeff"/><circle cx="316" cy="50" r="6" fill="#6aaeff"/><path d="M308 69q8-15 16 0z" fill="#6aaeff"/><circle cx="342" cy="50" r="6" fill="#6aaeff"/><path d="M334 69q8-15 16 0z" fill="#6aaeff"/><circle cx="368" cy="50" r="6" fill="#6aaeff"/><path d="M360 69q8-15 16 0z" fill="#6aaeff"/><path d="M0 96H400" stroke="#facc15" stroke-width="3" stroke-dasharray="9 5"/><text x="380" y="90" font-size="15" fill="#facc15" text-anchor="end">the dashboard stops here</text><text x="20" y="120" font-size="16" fill="#f472b6" text-anchor="start" font-weight="700">off the list: 3,500</text><circle cx="30" cy="142" r="6" fill="#f472b6"/><path d="M22 161q8-15 16 0z" fill="#f472b6"/><circle cx="56" cy="142" r="6" fill="#f472b6"/><path d="M48 161q8-15 16 0z" fill="#f472b6"/><circle cx="82" cy="142" r="6" fill="#f472b6"/><path d="M74 161q8-15 16 0z" fill="#f472b6"/><circle cx="108" cy="142" r="6" fill="#f472b6"/><path d="M100 161q8-15 16 0z" fill="#f472b6"/><circle cx="134" cy="142" r="6" fill="#f472b6"/><path d="M126 161q8-15 16 0z" fill="#f472b6"/><circle cx="160" cy="142" r="6" fill="#f472b6"/><path d="M152 161q8-15 16 0z" fill="#f472b6"/><circle cx="186" cy="142" r="6" fill="#f472b6"/><path d="M178 161q8-15 16 0z" fill="#f472b6"/><circle cx="212" cy="142" r="6" fill="#f472b6"/><path d="M204 161q8-15 16 0z" fill="#f472b6"/><circle cx="238" cy="142" r="6" fill="#f472b6"/><path d="M230 161q8-15 16 0z" fill="#f472b6"/><circle cx="264" cy="142" r="6" fill="#f472b6"/><path d="M256 161q8-15 16 0z" fill="#f472b6"/><circle cx="290" cy="142" r="6" fill="#f472b6"/><path d="M282 161q8-15 16 0z" fill="#f472b6"/><circle cx="316" cy="142" r="6" fill="#f472b6"/><path d="M308 161q8-15 16 0z" fill="#f472b6"/><circle cx="342" cy="142" r="6" fill="#f472b6"/><path d="M334 161q8-15 16 0z" fill="#f472b6"/><circle cx="368" cy="142" r="6" fill="#f472b6"/><path d="M360 161q8-15 16 0z" fill="#f472b6"/><circle cx="30" cy="173" r="6" fill="#f472b6"/><path d="M22 192q8-15 16 0z" fill="#f472b6"/><circle cx="56" cy="173" r="6" fill="#f472b6"/><path d="M48 192q8-15 16 0z" fill="#f472b6"/><circle cx="82" cy="173" r="6" fill="#f472b6"/><path d="M74 192q8-15 16 0z" fill="#f472b6"/><circle cx="108" cy="173" r="6" fill="#f472b6"/><path d="M100 192q8-15 16 0z" fill="#f472b6"/><circle cx="134" cy="173" r="6" fill="#f472b6"/><path d="M126 192q8-15 16 0z" fill="#f472b6"/><circle cx="160" cy="173" r="6" fill="#f472b6"/><path d="M152 192q8-15 16 0z" fill="#f472b6"/><circle cx="186" cy="173" r="6" fill="#f472b6"/><path d="M178 192q8-15 16 0z" fill="#f472b6"/><circle cx="212" cy="173" r="6" fill="#f472b6"/><path d="M204 192q8-15 16 0z" fill="#f472b6"/><circle cx="238" cy="173" r="6" fill="#f472b6"/><path d="M230 192q8-15 16 0z" fill="#f472b6"/><circle cx="264" cy="173" r="6" fill="#f472b6"/><path d="M256 192q8-15 16 0z" fill="#f472b6"/><circle cx="290" cy="173" r="6" fill="#f472b6"/><path d="M282 192q8-15 16 0z" fill="#f472b6"/><circle cx="316" cy="173" r="6" fill="#f472b6"/><path d="M308 192q8-15 16 0z" fill="#f472b6"/><circle cx="342" cy="173" r="6" fill="#f472b6"/><path d="M334 192q8-15 16 0z" fill="#f472b6"/><circle cx="368" cy="173" r="6" fill="#f472b6"/><path d="M360 192q8-15 16 0z" fill="#f472b6"/><circle cx="30" cy="204" r="6" fill="#f472b6"/><path d="M22 223q8-15 16 0z" fill="#f472b6"/><circle cx="56" cy="204" r="6" fill="#f472b6"/><path d="M48 223q8-15 16 0z" fill="#f472b6"/><circle cx="82" cy="204" r="6" fill="#f472b6"/><path d="M74 223q8-15 16 0z" fill="#f472b6"/><circle cx="108" cy="204" r="6" fill="#f472b6"/><path d="M100 223q8-15 16 0z" fill="#f472b6"/><circle cx="134" cy="204" r="6" fill="#f472b6"/><path d="M126 223q8-15 16 0z" fill="#f472b6"/><circle cx="160" cy="204" r="6" fill="#f472b6"/><path d="M152 223q8-15 16 0z" fill="#f472b6"/><circle cx="186" cy="204" r="6" fill="#f472b6"/><path d="M178 223q8-15 16 0z" fill="#f472b6"/><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">each figure stands for about 100 people</text></svg>
```

Little's law was not broken in Phoenix. Each boundary had its own sum. The failure lay in publishing the sum for the small boundary under the name of the large one. Notice who was left out: those who asked and were not recorded. These are people who do not complain about the wait, because as far as the system is concerned they do not exist.

::: exemplo Three questions that would have shown the door
**How many people have asked and are not yet on the list?** Compare the way in, by telephone, counter or form, with the board.

**Who can change the start date, and does that leave a trace?** A date that can be edited with no history is no use as a clock.

**Who gains if this number improves?** In Phoenix, better access counted in the performance assessment of the hospital's leadership [@vaoig2014, p. 55].
:::

## Leaving the list without being seen can be good, and it needs to be said
Not every shorter list is window dressing. In Brazil, Sabrina Gadenz and colleagues evaluated a project that supported the management of specialist referrals in the public health system in the state of Amazonas, in Belo Horizonte and in Porto Alegre, between 2019 and 2020. In six months, the cases on the lists analysed fell by 89%, 77% and 55% [@gadenz2021, results]. The authors' explanation: many referrals could be resolved within primary care, with support from doctors at a distance [@gadenz2021, discussion].

Waiting time did not fall to the same extent. The median went from 159 to 59 days in Amazonas and from 241 to 127 in Belo Horizonte. In Porto Alegre, with more than half of the list gone, it stood at 218 days at the beginning and at the end. The improvement there appeared in the high-risk cases [@gadenz2021, table 3 and results].

Anyone who reads Little's law as "half the list, half the wait" is surprised by Porto Alegre. The full reading asks what else changed. If the requests that left the list were ones that would have been seen quickly, or if the slots were directed to severe cases, the typical wait for the rest may stay where it was. The article does not separate these causes; the hypothesis is this lesson's.

It is a before-and-after study, with no comparison group. The authors themselves warn that they could not measure the earlier trend or rule out other changes at the same time [@gadenz2021, limitations]. A second group, in the state of Rio Grande do Sul, compared oral medicine referrals with and without the programme. The median wait fell from 212 to 131 days [@rados2025]. That text is a preprint, and only its abstract was read here.

The difference between Phoenix and the Brazilian project does not lie in the size of the fall. It lies in the record: for each person who leaves the list without an appointment, is there a clinical reason written down and somebody who answers for it? **Count departures in at least three boxes: seen, resolved in another way, gave up or was removed.** Add the three so that the balance closes. Publish all three.

## A waiting target works, and charges a price
Faced with cases like these, some conclude that it is better to have no target. The evidence is more awkward.

Carol Propper and colleagues compared England, which adopted waiting targets with sanctions for managers, with Scotland, which did not. The proportion of people waiting beyond six, nine and twelve months fell in England relative to Scotland, whichever of the data sources was used [@propper2008, abstract]. The target worked on what it measured.

Gwyn Bevan and Christopher Hood agree that there was improvement, and show the other side. In Bristol, the ophthalmology service met the target for first appointments by cancelling and delaying follow-ups, which had no target. At least 25 people are estimated to have lost vision over two years. Patients were kept in ambulances until the emergency department was sure of meeting the four hours, because the clock started at the door [@bevan2006, table 2 and text].

Where the two groups part is on what to do. For Propper and colleagues, the measured effect is real. Bevan and Hood reply that, when the published number meets the target, neither the government nor the public can tell "all is well" from "the number was arranged". They ask for two things: uncertainty about how the measure will be checked, and independent audit [@bevan2006].

For an office, the equivalent fits on one line: once a month, someone from outside draws ten finished requests and reconstructs the dates from the family's first contact.

## The sum said ninety-one days, and the secretary had already said thirty
Two hundred and thirty-four open requests. Eighteen finished per week, nineteen arriving. $234 \div 18 = 13$ weeks, or 91 days. Quitéria did it three times. The division was not the problem. The day before, Heitor, the state secretary, had promised on the radio: "an inspection within thirty days".

The service is fictional. It inspects the safety of small guest houses before the season. The numbers are invented. Quitéria looks after the board. Valdir coordinates the inspectors and will present the results on Monday, with Heitor at the table. On Saturday he sends the slides back with a request: "take out the 91 one. Put in the 18 per week, which is a record".

### What each of them is holding
**Valdir** does not want to deceive anybody. The record is true, and the team worked two Saturdays for it. The last time he showed a bad number, he spent forty minutes explaining why he had not warned them sooner. **Heitor** made the promise after asking in the car "can we say thirty?" and hearing "we will work towards it". He heard a yes. **Quitéria** signs the spreadsheet. If somebody asks in March who knew, her name is on the file.

And there is **Neide**, who owns six rooms in the hills. She heard the radio and took bookings for next month.

### The same law, turned towards the promise
A number that only says "no" leaves Heitor with nothing to do. Quitéria turns the sum three ways, for a promise of 30 days.

| If we want 30 days | What would have to be true | Today |
|---|---|---|
| With the same team | At most 77 open requests | 234 |
| With the same queue | Almost 55 inspections per week | 18 |
| Only for some | Up to 77 guest houses that open first, in a queue of their own | No such queue exists |

The third row is a way out, and it has a price: while 18 inspections a week go to those 77, the other 157 do not move.

### Change the conversation, and keep the number
Taking out the slide protects Valdir until somebody outside does the same division. Springing it on them, with Heitor at the table, protects Quitéria and corners the other two. She chooses a third way, which asks somebody else to be brave. She tells Valdir: "the record stays on the first slide. The 91 stays too, because I sign the spreadsheet. Shall we talk to him on Sunday? I will come with you".

Valdir did not like it. He rang all the same. Heitor went quiet and asked: "how long have you known?". On Monday he went back on the radio: thirty days for those opening before the holiday, with the list published, and an estimate of three months for the rest. Two newspapers wrote "climbdown".

**The price of the choice.** Heitor paid in public for a sentence that nobody corrected in time. Valdir went a month without being invited into the car. And Neide, whose guest house was not among the 77, had to cancel bookings. She found out in January, and not the day before. That was what the sum could give her.

### The risk has been measured, and is more than a feeling
Ethan Burris asked whether a manager's reaction depends on the way people speak up. In one field study and two experiments, those who spoke to **challenge** what exists were seen as worse performers, and their ideas got less support, than those who spoke to **support** what exists. A sense of threat and of disloyalty helped to explain the effect [@burris2012]. We read the abstract.

There is a wrong way to use this finding: to conclude that Quitéria should wrap up the 91 until it sounds nice. The study measures how managers react, and not whether they decide better. What can be changed honestly is what comes with the number: the hour, the company, the ways out. The number stays.

::: exercicio The promise that does not fit the queue
A service centre has 120 open requests and finishes 8 per week. The director announced "four weeks" at the all-staff meeting. Write her a message, in up to six sentences, before anybody asks.
:::
::: solucao
One version: "Before the date gets around, I need to show you a sum. With 120 open and 8 leaving per week, somebody who joins today waits about 15 weeks on average. Four weeks would take 30 per week, or at most 32 open. We can keep to four for a small group, and I have brought a rule for choosing it. The price is that the others wait longer. Would you rather correct it in the channel today, or shall I prepare the text?"

**Marking, from 0 to 5.** Does the sum correctly, 15 weeks (1). Turns the law round to show what the promise would require (1). Offers a way out and says who pays for it (1). Arrives before the complaints, without blaming whoever promised (1). Keeps the number whole, without softening it (1).
:::

**One step up.** A principal has the division ready before the announcement, because afterwards the same sum becomes an accusation. A director looks again at the question she asked. "Can we say thirty?", in a car, to somebody who depends on her, is not a consultation. And the slide Valdir wanted to remove was written by those forty minutes: she had taught him the price of a bad number.

## The board knows what somebody remembered to move
One source of error involves no bad faith at all. The numbers come from cards, and cards are moved by busy people. In Angelica Santos's dissertation, at the Federal University of São Carlos, on the use of boards in Brazilian software start-ups, one finding is that teams tend to make spoken agreements and not update the board. Another is that some people are frustrated by the effort of maintaining it [@santos2022, p. 48-49]. It is a qualitative study of a few companies, and serves to raise the suspicion, not to say how often it happens.

A finished card that has not been moved enters the error twice. It raises $L$ and lowers $\theta$. Both push the estimated time up. If 2 of the 24 cards are in fact done, and one completion a week is recorded late, in the following period, the division goes from $22/7 = \text{3.1}$ to $24/6 = 4$. Before concluding that the team is slow, spend five minutes in front of the board asking of every card: "is this still open?".

## The average on the door does not satisfy the law
In Brazil, those who provide a public service must inform people of the time it takes. Lei 13.460, the 2017 statute on the rights of users of public services, requires the Service Charter to give, for each service, the **expected maximum time** for providing it, and to detail the expected waiting time [@lei13460, art. 7, § 2, IV and § 3, II].

Maximum is the word that matters. In the lesson's challenge the average is 15.7 days, and 35% of requests go past it. A state school that published only the average would be reporting something else. The maximum time is a commitment, and it is the leadership that makes it, on the basis of the full history and of the rules binding the service. The average and a percentile help to choose a time that will be kept.

The school in the case is fictional, and this reading is not legal advice. Municipal, state or federal regulations may add requirements. Anyone responsible for a real service should check with their legal department.

## When those who tell the success story also sell the method
The most quoted account of using the law on software boards is that of Siemens Health Services. The authors report that 85% of stories finished within 71 days, and that, after they limited work in progress, 85% came to finish within 43 and later within 41 [@vacanti2014, p. 5 and 8]. The result is large and plausible.

Read it with three cautions. The authors took part in the change. There is no comparison team, and other things may have changed from one release to the next. And the text states that reducing work in progress reduces time, with the proviso that certain assumptions are met [@vacanti2014, p. 4]. The assumption that matters most is the one about throughput. The most useful numbers in the account do not even depend on the law: they are percentiles of measured times, item by item. The law served to choose where to act, and the history served to find out whether it had worked. It is the same order that the office in this lesson chose.

# agora
::: exercicio 1. Three questions, three sums
A testing laboratory has 80 tests open on average and delivers 20 a day. Arrivals and completions have been in balance for months. (a) How long does a test take, on average? (b) The manager wants to promise "4 days" at the counter. What does she still need to know? (c) Simple tests are 15 a day and take 1 day. How long do the others take?
:::
::: solucao
(a) $80/20 = 4$ days.

(b) The distribution. The average does not say how many go past it. She also needs to know where the clock starts: when the sample is taken or when the doctor asks for it.

(c) The simple ones occupy $15 \times 1 = 15$ places. That leaves $80 - 15 = 65$ for the others, which come out at a rate of 5 a day. So $65/5 = 13$ days. Check with the weighted average: $\frac{15}{20} \times 1 + \frac{5}{20} \times 13 = \text{0.75} + \text{3.25} = 4$. "Four days" describes no test at all.
:::

::: exercicio 2. The hidden ageing
Watch a board for four weeks. At the beginning there are two items: A, 2 weeks old, and B, 6. At the start of week 2, C comes in; at the start of week 3, D comes in. Item A finishes at the end of week 1. C finishes at the end of week 3. B and D stay open. Work out $L$, $\theta$, $\overline{W}$ and the summed ages, and check the theorem. What would the dashboard say to someone who looks only at the finished items?
:::
::: solucao
Time spent on the board during the window: A, 1 week; B, 4; C, 2; D, 2. The sum is 9 and $L = 9/4 = \text{2.25}$. Two were finished, so $\theta = 2/4 = \text{0.5}$ a week and $L/\theta = \text{4.5}$ weeks.

The finished items took: A, $2 + 1 = 3$ weeks; C, 2. The average is $\overline{W} = \text{2.5}$. The ages at the beginning add up to $2 + 6 = 8$. At the end, B is 10 and D is 2: they add up to 12. The theorem gives $\text{2.5} + (12 - 8)/2 = \text{4.5}$, as it should.

The dashboard of finished items shows 2.5 weeks and looks excellent. B has been there for ten. The difference of two weeks between the two sums is the ageing of B and D, charged to each item that left.
:::

::: exercicio 3. A notice that serves whoever arrives
A bicycle workshop has 30 repairs open, takes in 10 a week and finishes 8, in order of arrival. (a) How many will there be in five weeks? (b) How long will the one leaving at that moment have waited? (c) How long will the one arriving wait? (d) Write the notice.
:::
::: solucao
(a) $30 + 5 \times 2 = 40$.

(b) $40/10 = 4$ weeks. The formula applies because whoever leaves in the fifth week arrived in the first, after the start.

(c) $40/8 = 5$ weeks.

(d) One possible version: "If nothing changes, a bicycle handed in today will be ready in about five weeks. Those that left this week took four. The queue is growing." The last sentence is the one that helps the person decide.
:::

::: exercicio 4. Prove the bias of choosing the quick ones
A board receives $f$ quick and $d$ hard requests a week. The team finishes all the quick ones within a week and none of the hard ones. Show that the average time of the finished items stays at 1 for ever, while $L/\theta$ grows without limit.
:::
::: solucao
Every finished item is of the quick type and takes a week, so $\overline{W} = 1$ in any period. After $t$ weeks there are about $f + d\,t$ items open: the week's quick ones and all the hard ones that have piled up. The throughput is $f$. In week $t$, the division gives $(f + d\,t)/f = 1 + (d/f)\,t$, which grows with $t$ without limit, for any $d > 0$.

Check with the theorem over one week: the summed age of the hard ones grows by a week for each of the $d\,t$ items. Divided by the $f$ that left, it gives $(d/f)\,t$. It is the same leftover. The moral: **the average time of finished items is blind to what never finishes.** A dashboard must also show the age of the oldest item.
:::

::: exercicio 5. A target to check in one minute
A support team has 60 tickets open, finishes 20 a week and receives 20. The directors announce: "within three months, an average time of one week, with no new staff". (a) Which combinations of open tickets and throughput satisfy the target? (b) If throughput stays at 20 and arrivals do too, can the target be met? (c) Describe two ways of meeting the target on paper without anybody waiting less, and how to find them out.
:::
::: solucao
(a) All those with $L = \theta \times 1$. With 20 a week, 20 open. With 60 open, 60 a week.

(b) No, if nothing else changes. With arrivals equal to completions, the number open stays at 60, and the time at three weeks. Getting down to 20 open means, for a while, finishing 40 more than come in. Over twelve weeks, that is about 3.3 a week above arrivals. The target has to say where that difference will come from: fewer repeat tickets, a temporary push, a cause removed.

(c) First: starting the clock when somebody accepts the ticket. You find out by comparing the date of first contact with the start date. Second: closing tickets without a solution and asking the person to open another. You find out by counting reopenings and successive tickets from the same customer. In both cases, the balance with three boxes of departures and the age of the oldest item give the change away.
:::

::: exercicio 6. Qualifying question: the complaints office that improved
The complaints office of a fictional city council publishes its balance for the quarter, of 90 days. The numbers are invented.

| Measure | Value |
|---|---|
| Complaints open at the start | 900 |
| Came in during the quarter | 1,200 |
| Answered during the quarter | 1,050 |
| Open at the end | 780 |
| Average time of those answered | 45 days |
| Average age of those open at the start | 120 days |
| Average age of those open at the end | 95 days |

The press release says: "queue 13% shorter, answers in 45 days". A councillor asks you for a one-page opinion. The head of the department claims that "Little's law confirms the numbers". Assess this. Say what the data prove, what they suggest and what to ask for.
:::
::: solucao
**The balance.** $900 + 1{,}200 - 1{,}050 = 1{,}050$. The figure published is 780. There are 270 complaints missing, a quarter of the number answered. They left the queue without being recorded as answered.

**The plain division.** The average stock, approximated from the ends, is 840. With 1,050 answers in 90 days, $840/(1{,}050/90) = 72$ days. Already that does not agree with 45. The difference proves nothing by itself: the age of the stock changed, and the leftover may be large.

**The theorem with ages.** The summed age went from $900 \times 120 = 108{,}000$ to $780 \times 95 = 74{,}100$ days. It fell by 33,900. The total time spent in the queue during the quarter was $840 \times 90 = 75{,}600$ days. Together, $75{,}600 + 33{,}900 = 109{,}500$ days must be the complete time of all the complaints that left, through any door.

The 1,050 answered account for $1{,}050 \times 45 = 47{,}250$. That leaves $62{,}250$ days for the 270 that vanished: **about 231 days each**.

**What the data prove.** If the seven measures are right and the average stock is close to 840, the 270 are not recent duplicates. They are, on average, the oldest in the office. By the rules of arithmetic, the queue shrank because old cases left with no recorded answer. "Answers in 45 days" describes those who were answered and excludes those who waited longest.

**What the data do not prove.** Bad faith. They may be complaints transferred to another body, filed for lack of contact or answered in another system. The average stock was approximated too: if it were 700 instead of 840, the average time of the 270 would fall to about 184 days. The qualitative conclusion stands.

**The head of department's sentence.** The law does not confirm the numbers. It confronts them, and the leftover has a name and an age.

**What to ask for.** The list of the 270, with date of entry, date and reason for leaving and who authorised it. Twenty of them, drawn at random, so that the people can be contacted. From the next quarter, three counts of departures: answered, forwarded, closed without an answer. And time measured from the first contact to any of the three.

**Marking criteria (10 points).** Doing the balance and finding 270 (2). Using the ages, and not only the division (3). Reaching the order of 230 days and saying which premises it depends on (2). Separating proof from suspicion, without accusing (2). Asking for a piece of data that settles the question (1). Anyone who accepts 45 days as "the office's time" loses half, and so does anyone who declares fraud.
:::

::: experimento A small and feasible research plan
**Question.** On the public boards of open-source projects, how far does the division $L/\theta$ stray from the average time of finished items, and how much of that does ageing explain?

**Data.** Opening and closing dates of items in 30 projects, over three years. They are public and require contact with nobody. Choose the projects at random within size bands, and register the list before looking at the results.

**Method.** For each project and quarter, compute $L$, $\theta$, $\overline{W}$ and $(A_T - A_0)/n$. The equality is exact, so the sum has to close; if it does not, there is a mistake in your program. The finding is in the distribution of the leftover: its size, its sign and its relation to campaigns that clear out old items.

**Threats to validity.** A reopened item has two possible durations; decide the rule beforehand. Closing for inactivity is not finishing. An open-source project does not have an office's obligations, and the conclusion does not travel there on its own.

**What would change your practice.** If the leftover exceeds 20% of the average time in a good share of the quarters, publishing only the average of the finished items becomes hard to defend.
:::

# lembrar
## Three sentences on what has changed since the first pass
- The division measures the time of those that finished **plus** the ageing of those that stayed. Without looking at age, you do not know which of the two you are seeing.
- When the queue is growing, those leaving tell a shorter story than those arriving will live. For the counter, divide by **completions**.
- A shrinking number may be people seen, people resolved in another way or people erased. The balance shows that somebody is missing; only the record says who.

## What is still being argued about
::: debate Is it worth publishing a waiting time?
**For.** Information lets people organise themselves. At the San Mateo hospital, the authors report that the prediction shown at triage improved the experience of waiting [@ang2016, p. 27]. In Brazil, for a public service, informing people is a legal duty [@lei13460, art. 7].

**Against, or with care.** Ibrahim's survey gathers models in which more information can make the whole worse, because everyone runs to the same place or gives up at the same time [@ibrahim2018, p. 4 of the PDF]. The San Mateo authors raise an ethical risk: someone with a mild symptom and a serious illness may see the long wait on the internet and stay at home [@ang2016, p. 28].

**This lesson's reading.** The arguments against are about *where* and *whom* to inform, more than about *whether*. A time given by someone who can assess the case is different from a sign by the motorway.
:::

::: debate What does cycle time measure in knowledge work?
Flournoy and colleagues, with data from 216 organisations, found associations that were small and in the expected direction. People who code on more days a week have a shorter cycle; those with more comments per review, a longer one. Almost all of the variation went unexplained [@flournoy2025, abstract and p. 32]. The authors conclude that acting on the system pays more than pressing individuals.

Those who defend flow measures, such as the authors of the Siemens case, reply with the gain in predictability after limiting open work [@vacanti2014, p. 8]. Both positions may be true: a team limit is a change to the system. What the large study rules out is using cycle time to compare individuals.
:::

## Open problems, and how to attack each one
::: aberto Predicting the wait in small, changing systems
The wait of the last person served is a good predictor in large call centres, and a poor one in systems that are small or have variable demand [@ibrahim2018, p. 4 of the PDF]. Team boards are exactly that. **Question:** with 10 to 50 items open, which simple predictor errs least for whoever arrives: dividing by recent completions, the percentile of the history or a mixture? **Method:** repeat forecasts week by week on past data, without letting the future leak in. **Data:** board histories of at least two years. **Threat:** the boards that survive belong to the teams that keep good records.
:::

::: aberto How far arrivals respond to the queue
The English studies show additions and admissions rising together [@newton1995], and do not say which pulls which. **Question:** when a service shortens its wait, how many new requests appear that would never have been made before? **Method:** compare units that gained capacity on different dates, for reasons unrelated to demand. **Threat:** capacity tends to go where demand was already growing. The result would change this lesson's advice: if the response is large, finishing more does not shorten the queue, and it may still be the right thing to do, because it serves people who had been silent.
:::

::: aberto What is inside the leftover
England's health service describes the kinds of unreported removal and compares them with more detailed individual data [@nhse2026]. The Nuffield Trust maintains that, with the public data, there is no telling how much of the leftover is care delivered [@nuffield2025]. **Question:** what share of unrecorded departures did receive care? **Method:** an audit by sample, drawn at random, with contact. **Threat:** the people who are hardest to find are the ones who matter most to the answer.
:::

## What to do on Monday
1. Write down where the clock starts and where it stops, as seen by the person asking. Stick the sentence on the board.
2. Count what is open, what came in and what went out. Do the balance. Chase every missing unit.
3. If arrivals and completions differ little, divide, and state the result as a range: "between three and five weeks".
4. If the queue is growing, divide by completions and warn people that it is growing.
5. Note the start date of the items already open, even if approximate. From then on, you can follow age.
6. Set the day on which the estimate retires. With three months of dates, move on to the history, as the lesson [aula:previsao] teaches.

**When not to use it.** With fewer than about ten items finished in the period, the margin swallows the answer. When every item has a start and a finish date, measure. When the question is about *one* case, go after the case. And never use the number to assess a person: it describes a queue, and queues have many owners.

## A completed notice, for you to adapt
The notice below belongs to the fictional school, in the quiet season. Each line answers a problem seen in this lesson.

| Line of the notice | Why it is there |
|---|---|
| "We count the time from the day you made your request." | The clock starts with the person asking |
| "Simple requests: usually between one and three weeks." | A range for each type, because the count is small |
| "Requests that depend on another school: allow more than three months." | The rare type fills the board and deserves its own sentence |
| "Maximum time: the date is written on your receipt." | A commitment is different from an average |
| "Today 24 requests are open. The oldest has been here for 13 weeks and is waiting for a document." | The age of the oldest, with the reason |
| "If the date passes, speak to Noemi, at counter 2." | A person answers for it |
| "Worked out on 4 March, from the six weeks before." | The number has a shelf life |

During enrolment, the second and third lines come off and one goes up in their place: "the queue is growing by about three requests a week; if you join today you may wait some eight weeks". The notice fits on half a page, and whoever writes it needs to know by heart the reason for each line: people will ask.

## What would change this lesson's conclusion
The lesson argues for publishing the estimate and starting to record dates. A study showing families worse off with a published average than with no information at all would change the advice. We did not find that study in the searches made here, and the absence may be the search's. Until it appears, the case rests on two things: the person waiting is already making decisions with some number, and the one from memory at the counter ranges from two to ten weeks.
