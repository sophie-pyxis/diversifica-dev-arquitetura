# ideia
## Four clocks show different times for the same data
The first pass separated fresh data from data in time. Those are two ideas, and two more are missing. Without all four, a meeting about "lateness" brings together people who measure different things and believe they disagree about the result.

Statistics agencies met this problem before data teams did, because they publish to a calendar and the public complains. The European handbook on quality reports gives each measure a name. **Timeliness** is the time between the event and the data being available [@ess2020, p. 141]. **Punctuality** is the time between the actual delivery and the promised date, summed up as the percentage of releases that came out on schedule [@ess2020, p. 143]. An office can be very punctual and not at all timely: it publishes on the appointed day, a year after the fact.

The measure Genaro cares about is missing. He did not ask when the list was ready or when the team had promised it. He asked whether it was there at 6 am.

::: definicao Four measures of time, in this lesson
**Age** is the time between the event and the moment someone looks at the data.
**Lag** is the time between the event and the data being available.
**Punctuality** compares the delivery with the promise.
**Usefulness** compares the delivery with the decision: was the data available, and whole enough, when the person had to choose?
:::

The first three names have a tradition behind them. The fourth is this lesson's own. Brazilian public health uses the word *oportunidade* in a similar sense, and it is a good one: opportune data arrives while there is still something to be done.

| Measure | Compares the delivery with | Who can measure it alone | What it does not see |
|---|---|---|---|
| Age | the moment of reading | whoever has the time stamp of the event | whether anyone read it |
| Lag | the event | the data team | whether the lag gets in the way |
| Punctuality | the promise | the data team | whether the promise is any use |
| Usefulness | the hour of the decision | nobody; you have to ask | what the decision is worth |

Look at the third column. The two measures in the middle come out of the process log, with no conversation. The last one means talking to the baker. That is one possible explanation for what dashboards show: people measure what the log provides. This reading is the lesson's, and you can check it. Open your team's dashboard and count how many indicators have a decision in the denominator.

```svg alt="A line with four moments: the order at 11 pm, the list ready at 5.30, the promise at 5.45 and the decision at 6.00. Below it, arrows for lag, age when used, punctuality and usefulness" legenda="Each arrow starts and ends at a different moment. Lag and punctuality end before the baker comes in. Usefulness ends at the decision. The spacing is not to scale."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M20 70H384" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="36" cy="70" r="8" fill="#6aaeff"/><text x="40" y="48" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">11 pm</text><text x="50" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">order</text><circle cx="172" cy="70" r="8" fill="#34d399"/><text x="172" y="48" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">5.30</text><text x="172" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">ready</text><circle cx="246" cy="70" r="8" fill="#c084fc"/><text x="246" y="48" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">5.45</text><text x="246" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">promised</text><circle cx="330" cy="70" r="8" fill="#facc15"/><text x="330" y="48" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">6.00</text><text x="330" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">decision</text><path d="M36 116H163" stroke="#34d399" stroke-width="3"/><path d="M172 116l-11 -6v12z" fill="#34d399"/><text x="104.0" y="108" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">lag</text><path d="M36 156H321" stroke="#6aaeff" stroke-width="3"/><path d="M330 156l-11 -6v12z" fill="#6aaeff"/><text x="183.0" y="148" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">age when used</text><path d="M172 188H246" stroke="#c084fc" stroke-width="3"/><path d="M246 188l-11 -6v12z" fill="#c084fc"/><text x="256" y="193" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">punctuality</text><path d="M172 226H330" stroke="#facc15" stroke-width="4"/><path d="M330 226l-12 -7v14z" fill="#facc15"/><text x="251" y="218" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">usefulness</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M36 70H330"/></circle><text x="200" y="262" font-size="15" text-anchor="middle" fill="#e6edf3">only the last arrow needs a chat with the baker</text></svg>
```

## Quality was defined by the people who use data, and the definition hardly reached the dashboards
The phrase "data is good when it serves" has an address. In 1996, Richard Wang and Diane Strong asked data consumers what quality meant to them. They posted 1,500 questionnaires and got 355 usable ones back, 24% of those that were delivered [@wang1996, p. 12]. People scored 118 attributes, which the authors reduced to twenty dimensions and then grouped into four families [@wang1996, p. 22].

Two results tend to be only half told. Accuracy stayed at the top of the list: users do want the right number. And a family appeared that the literature had not recognised as such, **contextual quality**, which can only be judged against the task. Completeness and timeliness belong to it.

This has a strong consequence. "98% complete" is not a property of the list, in the way that weight is a property of a loaf. It is a relationship between the list and what someone is going to do with it. Change the task, and the same file changes quality without a single cell being touched.

::: limite What the 1996 study lets you say
Three in every four people did not reply. The sample is North American, from before the commercial web, and it measures opinions about importance rather than effects on decisions. It shows that users have a wider idea of quality than producers do. It does not show that meeting that idea improves the outcome.
:::

The same line of research recorded the bakery's mismatch inside a bank. Leo Pipino, Yang Lee and Richard Wang report that, at a major US bank, the people looking after the data thought it highly timely, and the people consuming it disagreed [@pipino2002, p. 211]. Their proposal was to put the two measures side by side, the objective one and the perceived one, and to investigate precisely where they part [@pipino2002, p. 215]. Priscila and Genaro did that with a sheet of paper and a notebook.

## Data is worth what it changes
"Serve" is still a vague word. Decision theory makes it exact, and the sum fits on one line.

Let $s$ be what the data says, $a$ the action and $u(a,\theta)$ the outcome of the action when the world is in state $\theta$. Without the data, the person picks the action that is best on average. With the data, they choose after looking. The value of the data is the difference:

$$ V = \mathbb{E}\Big[\max_a \mathbb{E}[u(a,\theta) \mid s]\Big] - \max_a \mathbb{E}[u(a,\theta)] $$

::: teorema Data that changes no action is worth zero
If the person deciding follows the rule above and is free to ignore what they read, then $V \ge 0$. And $V = 0$ exactly when a single action $a^*$ remains the best for every message $s$ that can occur.
:::

::: demonstracao
Let $a^*$ be the best action without the data. For each message $s$, $\max_a \mathbb{E}[u(a,\theta)\mid s] \ge \mathbb{E}[u(a^*,\theta)\mid s]$, because $a^*$ is one of the options. Average both sides over the messages. The right-hand side becomes $\mathbb{E}[u(a^*,\theta)]$, which is the value without the data. So $V \ge 0$.

The difference is an average of terms that are never negative. It is zero only if every term with positive probability is zero, that is, if $a^*$ ties with the best action for every possible message. In the other direction, if one action is best for every message, it is also best without the data, and the difference disappears.
:::

The result is old and well known. It opens the door to a theorem by David Blackwell, from the 1950s, which answers a question for anyone buying data: when is one source better than another **for any decision whatsoever**? The answer: when the second can be obtained from the first by scrambling it, with no new information about the world [@tamuz, p. 3]. Outside that case, the ranking depends on the decision. A complete list at 6.15 and a partial list at 5.50 have no universal winner. For the accountant closing the month, the first wins. For the oven, the second does.

::: exemplo The weather table from the first pass
Weather was used in 300 decisions a month, with faults in 2% of them. Suppose Genaro bakes the same amount in sun or in rain, because the oven is already at full capacity. The table is consulted every day, has excellent quality and is worth zero to that decision. "Used in 300 decisions" really meant "opened before 300 decisions". The number does not tell the two apart, and the section on the steps of use comes back to this.
:::

The theorem assumes that reading costs nothing and confuses nobody. In real life it costs minutes and sometimes it does confuse. So one more piece of data can be worth less than zero, and this has been observed in the laboratory, as you will see in "Predict".

## Where the idea of measuring timeliness came from
Three trades reached the same question by separate roads, and each left a tool behind.

**Information engineering** treated data as a product ageing on the shelf. Donald Ballou and colleagues proposed, in 1998, a score that falls with age:

$$ T = \max\Big(0,\ 1 - \frac{\text{age}}{\text{shelf life}}\Big)^{s} $$

Shelf life is how long the data stays true, and the exponent $s$ is chosen by the analyst [@pipino2002, p. 215]. The score sits between 0 and 1 and fits on a dashboard. What 0.64 means, nobody can say.

**Customer management** answered with a probability. Bernd Heinrich, Marcus Kaiser and Mathias Klier assume that each value in a field "expires" at a rate you can estimate. If 20% of contact numbers expire each year, the chance that a number stored a year and a half ago is still good is

$$ e^{-0.20 \times 1.5} \approx 0.74 $$

A date of birth has a rate of zero and never ages [@heinrich2007, p. 92-93]. Here the number means something: of every hundred contacts of that age, expect 74 to be valid.

**Network engineering** studied cars that tell one another where they are. From there came the **age of information**, the time since the newest update you hold was generated. It grows by a minute every minute and drops when a new update lands, in the shape of a saw blade [@yates2020, p. 1]. "Watch it unfold" uses a surprising result from this field.

None of the three asks for the hour of the decision. The first wants a shelf life, the second a rate, the third a time stamp. The bakery's question is still your job.

## What belongs to the neighbouring lessons
The dimensions of quality, one by one, are in [aula:dimensoes]. Alerts for lateness, volume and format, in [aula:frescor]. The written agreement between producer and user, in [aula:contrato], and the badge for consumers, in [aula:confiardado]. Targets with tolerance and an error budget belong to [aula:slo]. How to choose an indicator is covered in [aula:bomkpi]; how a target bends behaviour, in [aula:goodhart]; and how to read noise and seasonality, in [aula:lermetrica]. This lesson looks after one link only: the one between timeliness, quality and use.

# imagine
## What the oven teaches and what it hides
**Where it is right.** The oven has an hour. After six, the information loses almost all its value at once, and no amount of perfection brings it back. Many decisions are like that: closing the payroll, bidding at an auction, staffing the night shift, the order that must reach the supplier by 5 pm.

**Where it misleads.** Not every decision has an oven. The price of an insurance policy, the choice of area for the next shop and the annual report can take a week's delay with little loss. Anyone who learns only from the baker starts to demand everything "in real time", and pays dearly for minutes nobody uses. The shape of the loss has to be asked about, case by case.

**What it hides.** At a quarter past six the list is no use **to the oven**. It still tells Valdir how many loaves he will receive, lets the till charge for the orders and guides the week's flour purchase. The same data has several clocks, one per decision. Throwing the late list away would be another mistake.

The story is also silent about Lúcia. She sends her order at eleven at night, when she closes the till. The list exists only because she typed after a full day's work. When a data team talks about "late input data", it is nearly always talking about the end of somebody's shift.

# preveja
## The average works only when minutes can be swapped
The answer in the first pass was three. Almost everyone senses that the average misled, and few can say when it would **not** mislead. It can be proved.

Let $x$ be the minute the list arrives, negative if before 6 am, and $\ell(x)$ the loss this causes. For the baker, the loss is a step: zero until 6 am, 120 loaves after. For a team paid overtime while it waits, the loss climbs minute by minute.

::: teorema The average is sufficient if, and only if, the loss is a straight line
Suppose the expected loss depends only on the average delay, for any distribution of arrivals. Then $\ell(x) = c + kx$ for constants $c$ and $k$. The converse also holds.
:::

::: demonstracao
If $\ell(x) = c + kx$, the expected loss is $c + k\,\mathbb{E}[x]$ and depends only on the average.

In the other direction, pick any two minutes $x$ and $y$ and a weight $\lambda$ between 0 and 1. Compare two routines. In the first, the list arrives at $x$ with probability $\lambda$ and at $y$ with probability $1-\lambda$. In the second, it always arrives at $z = \lambda x + (1-\lambda) y$. Both have the same average, so by assumption they have the same expected loss:

$$ \ell(\lambda x + (1-\lambda)y) = \lambda\,\ell(x) + (1-\lambda)\,\ell(y) $$

This holds for every pair and every weight. A function with that property matches its chord on every interval, and is therefore a straight line.
:::

The theorem says more than "beware of averages". It tells you which question to ask before choosing the indicator: **if the list comes ten minutes early on Monday and ten minutes late on Tuesday, is the person no worse off?** If the answer is yes, use the average. If it is no, count the days on the wrong side of the line.

```svg alt="Two graphs of loss by arrival time. On the left, a step: zero before 6.00 and high after. On the right, a straight line. In each one, an early day and a late day, with a ring at the average loss" legenda="Green is an early day, red a late one, and the ring sits at the average time of the two. On the right the ring sits on the line: the average time tells you the loss. On the left the ring floats in mid-air: no real day looks like the average."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><path d="M28 44V164H180" fill="none" stroke="#64748b" stroke-width="2"/><path d="M28 140H100V60H172" fill="none" stroke="#facc15" stroke-width="4"/><text x="104" y="30" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">a step</text><text x="104" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">oven</text><path d="M100 44V164" stroke="#e6edf3" stroke-width="1.5" stroke-dasharray="4 5"/><text x="100" y="184" font-size="15" text-anchor="middle" fill="#e6edf3">6.00</text><path d="M228 44V164H380" fill="none" stroke="#64748b" stroke-width="2"/><path d="M228 164L372 60" fill="none" stroke="#6aaeff" stroke-width="4"/><text x="304" y="30" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">a line</text><text x="304" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">staff waiting</text><path d="M300 44V164" stroke="#e6edf3" stroke-width="1.5" stroke-dasharray="4 5"/><text x="300" y="184" font-size="15" text-anchor="middle" fill="#e6edf3">6.00</text><circle cx="60" cy="140" r="7" fill="#34d399"/><circle cx="120" cy="60" r="7" fill="#fb8b8b"/><circle cx="260" cy="140.9" r="7" fill="#34d399"/><circle cx="320" cy="97.6" r="7" fill="#fb8b8b"/><circle cx="290" cy="119.2" r="8" fill="none" stroke="#e6edf3" stroke-width="3"/><circle cx="90" cy="100" r="8" fill="none" stroke="#e6edf3" stroke-width="3"/><text x="200" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">ring: average loss of the two days</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">on the line, it matches the average time</text></svg>
```

| Shape of the loss | Example | Measure that fits |
|---|---|---|
| Step | oven, auction, payroll | share of decisions with the data in time |
| Straight line | a team standing idle | average delay, or total minutes |
| Curve that speeds up | escalating fine, contagion | high percentiles and worst case |
| Curve that flattens | trend report | average age |

## Ten days say less than they seem to
Priscila crossed out the average and wrote 70%. The question got better. Now comes another prediction error: treating 7 out of 10 as the truth about the process.

Over ten days, a process whose true rate is 70% shows 9 or 10 hits in 15% of ten-day windows. A process that hits 90% of the time shows 7 or fewer in 7% of them. The program below works out the range of rates compatible with what was seen, using Wilson's method, and redoes the "what if the process started earlier?" sum.

```python rodar
from math import sqrt

minutes = [-30, -40, -25, 15, -35, -50, 20, -30, -45, 10]


def interval(k, n, z=1.96):
    p, d = k / n, 1 + z * z / n
    middle = (p + z * z / (2 * n)) / d
    radius = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return middle - radius, middle + radius


print("start earlier | in time | 95% interval")
for early in (0, 10, 15, 20):
    k = sum(m - early <= 0 for m in minutes)
    a, b = interval(k, len(minutes))
    print(f"{early:>9} min | {k:>2} of 10 | {a:.0%} to {b:.0%}")

for k, n in ((21, 30), (63, 90)):
    a, b = interval(k, n)
    print(f"{k} of {n}: {a:.0%} to {b:.0%}")
```

Seven in ten is compatible with any rate between 40% and 89%. Even ten hits out of ten leave open the possibility of a failure on one day in four. With ninety days and the same proportion, the range narrows to something between 60% and 78%.

::: exemplo The rule of three
If nothing failed in $n$ days, a quick upper limit for the failure rate is $3/n$. Twenty days with no failure let you say "under 15%". Sixty days, "under 5%". The exact figure for twenty days is 13.9%, and for sixty, 4.9%. It is handy for cooling second-week celebrations.
:::

Both sums assume that one day does not influence the next. Delays tend to come in clusters, at month end or before a bank holiday, and then the true range is wider still.

## Does a warning about poor data help? Two studies disagree
The third option in the decision asked for the estimate to be marked as an estimate. It seems plain that a warning improves the choice. The research is less settled.

Craig Fisher, InduShobha Chengalur-Smith and Donald Ballou studied quality tags shown next to the data. Use of the tag grew with experience, from novice to professional, and the group recommends offering it to managers with no close knowledge of the subject [@fisher2003]. Eight years later, Rosanne Price and Graeme Shanks designed the tags with more care and found no change in the preferred option. They found slower decisions and signs of less consensus [@price2011].

We read both abstracts, not the full texts. They do not cancel out: one asks who uses the tag, the other what it does to the choice. The lesson's reading is that a warning costs attention, and pays off only when it comes with an instruction. "Reliability: 0.82" asks Genaro to stop and think at 5.58. "Estimate from last Tuesday; usually up to 40 loaves out" already tells him what to do.

# rodar
## The bakery has a name in the literature
Genaro's sum has been studied for decades as the **newsvendor problem**: choosing a quantity before demand is known, when leftovers are lost and shortages also cost. It is more than a metaphor. Jakob Huber and colleagues tested methods for this decision with till data from a large German bakery chain. In the abstract, they report that machine learning beat the traditional methods when there was enough data, and that the gain came mainly from better forecasting rather than from the method's other refinements [@huber2019].

Let us use the model to put a price on one late day. Let $h$ be the cost of a loaf left over and $p$ that of a loaf short. The best quantity is not average demand. It is the one that meets demand on a fraction $q = p/(p+h)$ of days. If running short hurts three times as much as having leftovers, $q = 0.75$, and the sensible baker bakes **more** than he expects to sell. Leftover bread can be a sign of good arithmetic, not of error.

When uncertainty about demand is bell-shaped, with spread $\sigma$, the expected cost of the best choice is

$$ C(\sigma) = (h+p)\,\varphi(z_q)\,\sigma $$

where $z_q$ is the point on the bell that corresponds to $q$ and $\varphi$ is the height of the bell there. What matters is the form: **cost is proportional to the uncertainty that remains**. Data is not valuable for being data. It is worth the amount of $\sigma$ it removes before 6 am.

```python rodar
from statistics import NormalDist

bell = NormalDist()
left_over, short = 1, 3
q = short / (short + left_over)
z = bell.inv_cdf(q)


def cost(spread):
    return (left_over + short) * spread * bell.pdf(z)


full_list, last_week, memory = cost(20), cost(50), cost(100)
print(f"list {full_list:.1f} | same day last week {last_week:.1f} | memory {memory:.1f}")

for rate in (0.70, 0.80, 0.90, 1.00):
    list_only = rate * full_list + (1 - rate) * memory
    with_plan = rate * full_list + (1 - rate) * last_week
    print(f"{rate:.0%} in time: {list_only:.1f} a day, with a plan B {with_plan:.1f}")

same = (memory - (0.7 * full_list + 0.3 * last_week)) / (memory - full_list)
print(f"the plan B is worth being in time on {same:.0%} of days")
```

The spreads (20, 50 and 100 loaves) and the costs are invented. What the model teaches does not depend on them.

```svg alt="Three bars. 70% on time without a plan B costs 55.9 loaves a day; 90% on time without a plan B, 35.6; 70% with a plan B, 36.9" legenda="Compare the two lower bars. Raising punctuality from 70% to 90% and writing a plan B give almost the same relief. Figures from the lesson's model, with made-up inputs."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="12" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">expected cost per day, in loaves</text><text x="12" y="60" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">70% on time, no plan B</text><rect x="12" y="68" width="302" height="24" rx="5" fill="#fb8b8b"/><text x="323.86" y="86" font-size="18" text-anchor="start" fill="#fb8b8b" font-weight="700">55.9</text><text x="12" y="122" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">90% on time, no plan B</text><rect x="12" y="130" width="192" height="24" rx="5" fill="#6aaeff"/><text x="214.24" y="148" font-size="18" text-anchor="start" fill="#6aaeff" font-weight="700">35.6</text><text x="12" y="184" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">70% on time, with plan B</text><rect x="12" y="192" width="199" height="24" rx="5" fill="#34d399"/><text x="221.26000000000002" y="210" font-size="18" text-anchor="start" fill="#34d399" font-weight="700">36.9</text></svg>
```

With 70% of days in time, the cost is 55.9 a day. A modest plan B brings it down to 36.9. To get the same from punctuality alone, the team would have to go from 70% to 89%. **Improving the worst day can pay as well as making it rare**, and often costs less. It is the numerical version of the third option in "Watch it unfold".

The model also shows the limit of the plan B. With 100% of days in time, it yields nothing. And it is any good only if last Tuesday resembles this one. Before a bank holiday the spread of 50 becomes 150, and the estimate is worse than Genaro's memory, which remembers holidays.

## The right slack depends on two prices
The first option in the decision closed the orders earlier. How much earlier? You gain safety and lose the people who order late. Let $g$ be the slack in minutes, $a$ the cost of each minute of slack and $b$ the cost of a day with no list. If $F$ describes the distribution of delays,

$$ \text{cost}(g) = a\,g + b\,\big(1 - F(g)\big) $$

The derivative is zero when $f(g) = a/b$: add slack while the next minute rescues late days at a higher rate than the ratio of the prices. When data is scarce, a direct comparison works better.

At the bakery, half an hour of slack costs 15 loaves a day, the ones ordered too late. A day in the dark costs 120. The slack breaks even when $120 \times \text{rate} = 15$, that is, with delays on 12.5% of days. At 30%, it pays. But look at the third option: with the plan B, each bad day costs 40, and the break-even rises to 37.5%. **With 30% of days late, having the plan B makes the slack unnecessary.** The options in the decision are not independent, and choosing two may mean paying twice.

The sum treats a loaf Lúcia could not order as equal to a loaf left over. If she loses her morning customers, it is not.

## Whole but later, or partial now?
There is a fourth way out that the decision in the first pass did not offer: closing the list at 5.50 with whatever is there. To assess it, join two curves. One says how much of the list has arrived by each minute. The other says what it costs to decide with that part.

Suppose the share of loaves already known grows as below, with invented figures, and that the spread of what is missing shrinks in proportion. The cost uses the newsvendor formula, with a spread of 100 with no list and 20 with the full one.

| Cut-off | Loaves already listed | Spread that remains | Cost per day |
|---|---|---|---|
| 5.20 | 60% | 52 | 66.1 |
| 5.35 | 80% | 36 | 45.8 |
| 5.50 | 95% | 24 | 30.5 |
| wait for the last row | 100%, on 70% of days | 20 or 100 | 55.9 |

A fixed cut-off at 5.50 costs 30.5 a day, every day. Waiting for the perfect list costs 55.9, because the wait sometimes fails. **A list that is nearly whole and certain beats a list that is perfect and uncertain.** The result depends on the curve: if the city centre shop is always the last to arrive, at 5.50 the missing loaves are precisely the ones that weigh, and the second column collapses. That is why it counts loaves, not rows.

The cut-off carries an obligation. The 5.50 list must say what is not in it: "north side and station missing". A partial list without that notice is read as a total, and the error moves elsewhere instead of going away.

## Updating more often can make the data older
If the 6 am list arrives late, someone will suggest: "let us run it every five minutes". The theory of the age of information shows why that can make things worse.

Picture updates that join a queue, one at a time, with irregular arrivals and processing times. If $\rho$ is the share of time the processor is busy and processing takes 1 minute on average, the average age of the data is

$$ \Delta = 1 + \frac{1}{\rho} + \frac{\rho^2}{1-\rho} $$

| Busy | Average age, in minutes |
|---|---|
| 10% | 11.0 |
| 30% | 4.5 |
| 53% | 3.5 |
| 80% | 5.5 |
| 95% | 20.1 |

The best point is near 53%, with the processor idle almost half the time [@yates2020, p. 7]. With few updates, the data ages waiting for the next one. With many, it ages **in the queue**, behind the earlier ones. Anyone chasing 100% machine use delivers old information from a full machine.

::: limite When the result does not apply
The formula holds for a single queue, served in order of arrival, with random, memoryless arrivals and service times. If a new update may discard the one waiting, the problem almost disappears. If the process is a daily batch, the queue is a different one. The part that travels is qualitative: frequency and freshness are not synonyms. Queues in general are in [aula:littleproc].
:::

## A half-hour script with the person who decides
The figures above exist only after a conversation. This is the one Priscila would have with Genaro, with the questions in an order where each helps the next.

1. **"What was the last choice you made with this?"** Ask for the last one, not the general case. The last one had a date, a time and a result.
2. **"At what time can you no longer wait?"** Note the hour and the reason. If there is no reason, there may be no deadline.
3. **"What do you do when it does not come?"** The answer is the plan B that already exists. There nearly always is one, and nobody had measured it.
4. **"What did it cost last time?"** Accept loaves, hours, complaints. Do not force it into pounds.
5. **"If half of it came, which half would you want?"** This is where the weight of each row is born.
6. **"What on this list do you never look at?"** A kind question for finding work that can stop.

Take the written answer back to the person, in three sentences, and ask if that is it. The lessons [aula:contrato] and [aula:papeldado] show how the agreement becomes a document and who signs it.

# linhas
## Line 1: finding the zero on the ruler when nobody knows the hour
"Hour of the decision: 6 am" is the most valuable line on the sheet and the one least often seen in real life. Three situations need care.

**The decision has no hour.** Someone opens the dashboard "when needed". Look at the access log and mark the time by which nine in ten reads have already happened, or the time of the day's first read. It is a guess backed by data. Take the guess to the person for confirmation.

**There are several decisions.** The oven at 6 am, the till at 9, the flour purchase on Friday. Measure one usefulness per important decision. A single hour "for everyone" becomes either the earliest, which is costly, or the latest, which fails somebody.

**A program decides.** A risk model consumes the table at 3 am and does not complain. If the data does not arrive, it uses yesterday's and carries on. Nithya Sambasivan and colleagues interviewed 53 artificial intelligence practitioners in India, African countries and the United States. No fewer than 92% had lived through at least one **data cascade**: a problem at the source that builds up, in silence, until it surfaces far downstream [@sambasivan2021, p. 2]. The slowest took up to two or three years to show [@sambasivan2021]. These are practitioners' accounts, not failures counted in logs. Even so, the lesson for the ruler is direct: where there is no Genaro, the warning has to be programmed.

## Lines 2 and 3: late against which delivery?
"30 before, 15 after" assumes the list arrives once, whole. A lot of data arrives in pieces. Shops close at different times, test results come back on different days, invoices trickle in all month. "Arrived at 5.30" may mean the first row, the last one, or the empty file the process created so as not to break.

Brazil's surveillance of respiratory disease publishes an exemplary answer. The InfoGripe bulletin, from Fiocruz, carries in each issue a section on the timeliness of data entry. It does not give an average. It says how many weeks you must wait for 80%, 90% and 95% of each week's hospital admissions to be in the system [@infogripe2025, p. 16]. The reader knows how much of the photograph is still to develop.

::: definicao Completeness time
For data that arrives gradually, $T_{90}$ is the time, from the event, until 90% of that period's records have arrived. Usefulness is then written with two numbers: "at 6 am, with at least 90% of the loaves".
:::

The second number prevents an unintended trick. Without it, the 6 am target is met by publishing whatever is there.

```svg alt="A table with four weeks of events as rows and weeks of delay as columns. Upper left cells hold counts; the lower right triangle holds question marks" legenda="Each row is a week of cases. Green cells have arrived. Dashed red ones have happened and nobody has typed them in yet. Reading week 4 as if it were complete gives the impression of a fall. Made-up figures."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><text x="236" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">weeks until it was typed in</text><text x="146" y="50" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">0</text><text x="208" y="50" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">1</text><text x="270" y="50" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><text x="332" y="50" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><text x="12" y="87" font-size="15" text-anchor="start" fill="#e6edf3">week 1</text><rect x="118" y="62" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="146" y="86" font-size="16" text-anchor="middle" fill="#e6edf3">60</text><rect x="180" y="62" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="208" y="86" font-size="16" text-anchor="middle" fill="#e6edf3">25</text><rect x="242" y="62" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="270" y="86" font-size="16" text-anchor="middle" fill="#e6edf3">10</text><rect x="304" y="62" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="332" y="86" font-size="16" text-anchor="middle" fill="#e6edf3">5</text><text x="12" y="129" font-size="15" text-anchor="start" fill="#e6edf3">week 2</text><rect x="118" y="104" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="146" y="128" font-size="16" text-anchor="middle" fill="#e6edf3">55</text><rect x="180" y="104" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="208" y="128" font-size="16" text-anchor="middle" fill="#e6edf3">28</text><rect x="242" y="104" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="270" y="128" font-size="16" text-anchor="middle" fill="#e6edf3">12</text><rect x="304" y="104" width="56" height="36" rx="6" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="332" y="128" font-size="16" text-anchor="middle" fill="#fb8b8b">?</text><text x="12" y="171" font-size="15" text-anchor="start" fill="#e6edf3">week 3</text><rect x="118" y="146" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="146" y="170" font-size="16" text-anchor="middle" fill="#e6edf3">62</text><rect x="180" y="146" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="208" y="170" font-size="16" text-anchor="middle" fill="#e6edf3">24</text><rect x="242" y="146" width="56" height="36" rx="6" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="270" y="170" font-size="16" text-anchor="middle" fill="#fb8b8b">?</text><rect x="304" y="146" width="56" height="36" rx="6" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="332" y="170" font-size="16" text-anchor="middle" fill="#fb8b8b">?</text><text x="12" y="213" font-size="15" text-anchor="start" fill="#e6edf3">week 4</text><rect x="118" y="188" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="146" y="212" font-size="16" text-anchor="middle" fill="#e6edf3">58</text><rect x="180" y="188" width="56" height="36" rx="6" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="208" y="212" font-size="16" text-anchor="middle" fill="#fb8b8b">?</text><rect x="242" y="188" width="56" height="36" rx="6" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="270" y="212" font-size="16" text-anchor="middle" fill="#fb8b8b">?</text><rect x="304" y="188" width="56" height="36" rx="6" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="332" y="212" font-size="16" text-anchor="middle" fill="#fb8b8b">?</text><text x="200" y="256" font-size="15" text-anchor="middle" fill="#e6edf3">today: week 4 shows 58, and it is not over</text></svg>
```

## Line 4: can you add qualities together?
The ten-day average added minutes that did not add up. Quality dashboards do something similar on a larger scale: 98% completeness, 91% validity, 70% punctuality, "overall index of 86%".

Pipino, Lee and Wang warned in 2002 that a single index would inherit all the faults of indices such as the Dow Jones: subjective weights and scales that do not match [@pipino2002, p. 217]. Heinrich and colleagues went further and argued, one by one, for properties a measure needs if it is to support a decision. Three help from day to day.

**The scale must have intervals that mean something.** One of their examples shows the damage. A known measure compares the stored surname with the right one, letter by letter. "Jefersonn" in place of "Jefferson" scores 16.67%. "Jones" in place of "Adams" scores 20% [@heinrich2018, p. 2]. The typing slip scored worse than the wrong person. Anyone writing to everybody from 20% upwards would write to the wrong person.

**The sum of the parts must give the whole.** If you split the table into suburban shops and city centre shop, the score for the whole must not depend on the split. A plain average of the scores fails here; a weighted one passes [@heinrich2018, p. 20].

::: exemplo The same list, two splits
By rows, 98 filled in out of 100. Split it into two groups: suburbs (98 of 98, 100%) and centre (0 of 2, 0%). The plain average of the groups says 50%. Split it into three: northern suburbs (49 of 49), southern suburbs (49 of 49) and centre. The plain average becomes 67%. Nothing changed in the list. With weights equal to the number of rows, both splits give 98%. With weights in loaves, both give 33%. The weight is a choice; the split must not be.
:::

**Measuring has to be worth it.** The expected gain from using the measure must exceed the cost of obtaining it [@heinrich2018, p. 14]. There is an accuracy measure that needs the true value of every field. Anyone who already knows it should correct the field rather than compute the score.

The practical rule that follows: **do not publish an overall quality index.** Publish, for each decision, the worst of the conditions it needs. If the list is complete, valid and late, then for the oven it is bad. The minimum says so, and the average hides it.

## Line 5: the target written from the producer's side
"Arrive, on average, before 6 am" has an owner, a deadline and a number. It would pass a hurried check for a good indicator. The flaw is in the verb: **arriving** is what the process does. **Deciding with the list** is what the bakery needs.

A quick test for any data target is to swap the subject of the sentence.

| Target from the producer's side | The same, from the user's side |
|---|---|
| The process ends at 5.40 on 99% of days | Genaro decides with the list on 95% of days |
| 98% of rows filled in | The list covers 90% of the loaves, including the centre |
| Zero format errors | No batch baked again because of an error in the list |
| 40 tables documented | 40 decisions know where the number came from |

The right-hand column is harder to measure and may show a lower number. It also carries a risk: the data team starts to answer for things it does not control. If Lúcia closes the till later in December, the target drops without anyone having failed. So the two columns live together. The left one helps the team find the fault. The right one tells you whether it is worth repairing. One that never appears beside the other is half a measure.

## The steps of use
"Who uses it?" was Priscila's last question, and systems answer it too fast. The access log says who **opened** it. Between opening and improving a decision there are steps, and each one loses people.

1. **Exists:** the table is published.
2. **Was opened:** some person or program read it.
3. **Was understood:** the person can say what the number includes.
4. **Was weighed:** they considered the number before choosing.
5. **Changed something:** without the data, they would have chosen otherwise.
6. **Improved something:** the different choice gave a better result.

```svg alt="Six steps that get narrower as they rise: exists, opened, understood, weighed, changed, improved" legenda="Read from the bottom up. In blue, what the system records on its own. In purple, what only asking reveals. In yellow, where the data starts to be worth something. The widths illustrate the idea and are not measurements."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="14" y="212" width="252" height="29" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="26" y="232" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">1. exists</text><rect x="14" y="178" width="226" height="29" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="26" y="198" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">2. opened</text><rect x="14" y="144" width="200" height="29" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="26" y="164" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">3. understood</text><rect x="14" y="110" width="174" height="29" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="26" y="130" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">4. weighed</text><rect x="14" y="76" width="148" height="29" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="26" y="96" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">5. changed</text><rect x="14" y="42" width="122" height="29" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="26" y="62" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">6. improved</text><text x="386" y="198" font-size="15" text-anchor="end" fill="#6aaeff">the log stops here</text><text x="386" y="96" font-size="15" text-anchor="end" fill="#facc15">value starts at step 5</text></svg>
```

The theorem in "The idea" speaks of the fifth step: that is where value begins. The access log stops at the second. What lies between them appears only when you ask, and the lesson [aula:cincodecisoes] teaches how to follow a decision to the end.

There is a cheap way to estimate the fifth step. On the days the list failed, what happened? Every delay is an experiment nobody planned. Compare the leftovers of the three days in the dark with those of the seven days with a list: 120 more loaves. **That is the value of the list, measured.** Keep the results of the bad days before someone treats them as days to forget.

::: limite A caution about this experiment
The late days may differ from the others for a reason that also changes sales. If the list is late when there are too many orders, the days in the dark are precisely the busy ones. An honest comparison uses similar days: the same weekday, the same month. With three delays, treat the number as a first clue.
:::

## The deadline at the end is made of the deadlines in the middle
Priscila's list passes through hands and machines: the shops type, the system gathers, the process cleans, the file is sent. Each stage has someone who says "I deliver 95% of the time". The final promise is not 95%.

::: teorema In series, deadlines multiply or, at worst, failures add up
If the data arrives in time only when all $n$ stages meet their deadlines, with probabilities $p_1, \dots, p_n$, then the chance of arriving in time is at least $1 - \sum (1-p_i)$. If the stages are independent, it is the product $p_1 p_2 \cdots p_n$.
:::

::: demonstracao
The data fails when some stage fails. The probability that at least one fails is at most the sum of the probabilities of each failure, which gives the bound. When the stages are independent, the chance that all succeed is the product.
:::

With five stages at 95%, the product is 77%. With eight, 66%. To promise 95% at the end of five independent stages, each one needs 99%. Two practical consequences. First: **measure a stage by what it owes to the end**, and not by one round number for all. Second: taking a stage out of the path improves the deadline without anyone running. The path back to the source, and who answers for each stretch, is in [aula:papeldado].

The product assumes each stage is hindered only by its own failures. If an early stage makes up for the next, reality is better than the sum. If all depend on the same server, failures come together, and the additive bound is the more prudent one.

## Who pays for the delay, and who could prevent it
Why did Priscila's target end up on the producer's side? Carelessness explains little. The data team spends hours to bring the list forward. The 120 leftover loaves weigh on the bakery's books. The people who can prevent the delay do not feel it.

Economics calls this an **externality**: a cost that falls on someone who took no part in the choice. Goodwill does not remove it, and there are three known routes. The first is to inform: put the lost loaves on the same dashboard as the minutes. The second is to agree: a deal in which the bakery accepts an earlier closing and the team guarantees the hour. The third is to join: one person answers for the whole list, from typing to baking, as in a data product ([aula:dataproduct]). Fines between departments are the fourth, and they tend to be costly, because both sides start arguing about whose fault it was.

Applying this to data deadlines is the lesson's own step. A quick test: ask the producing team what the last delay cost. If nobody knows, the cost is invisible to those who could reduce it.

## A card for each important piece of data
These are the lines from Priscila's sheet, rewritten. It fits on half a page, and each field exists for a reason you have already seen.

| Field | List of orders |
|---|---|
| Decision | How many loaves to bake |
| Who decides | Genaro; on Sundays, Alice |
| Latest hour | 6 am, because the oven takes 50 minutes and the shop opens at 7 |
| Whole enough | 90% of the loaves, with the city centre shop present |
| Shape of the loss | Step: 120 loaves per day with no list |
| Plan B | Same day last week, marked as an estimate; usually 40 loaves out |
| Main measure | Days with a sufficient list at 6 am |
| Result | 21 of 30; range from 52% to 83% |
| The team's measure | Finishing time and $T_{90}$, by shop |
| Last effect seen | The 12th: with no list, 130 loaves left over |
| Who warns if it fails | Automatic message at 5.45 to Genaro and Priscila |
| Review | In three months, or when the oven's hours change |

The field most often forgotten is "whole enough". The most useful for defending a budget is "last effect seen", because it tells what the data changes. The figures belong to the fictional case. If you want to publish the measures alongside the dataset, so that other tools can read them, W3C's DQV vocabulary offers a format in which each value points to the metric that produced it. The document itself says it does not define quality: it gives each person the means to judge whether the data suits their purpose [@dqv].

# quebre
## Fifteen thousand complete cases, in the wrong place
The bakery example has a real and serious sibling. In late September 2020, England's health authority gathered covid-19 test results in spreadsheets. One file reached its row limit, and whatever went past the limit was cut off without warning. Between 25 September and 2 October, 15,841 positive cases were left out of the statistics and of the system that traced each sick person's contacts. They were around 20% of the cases in the period [@fetzer2021].

Look at who used the data. **The people tested received their results as normal.** For them, usefulness was perfect. The tracing teams received nothing, and around 48,000 close contacts were not warned in time. The same data, on the same day, served one decision and failed another. A dashboard measuring "results delivered" would have stayed green.

Thiemo Fetzer and Thomas Graeber noticed that the cut hit different areas by chance, and that this made it possible to measure the price of delay. They compared 315 areas, before and after, according to the share of cases that arrived late. The conservative estimate: tracing at normal speed was associated with 63% fewer subsequent infections and 66% fewer deaths, over the following six weeks, relative to cases that arrived 6 to 14 days late [@fetzer2021].

::: limite How to read this number
The study is the closest thing to an experiment that the subject offers, and it has declared limits: it holds for England, with a centralised system, at that moment of the epidemic. The estimate measures the effect of the **tracing** that did not happen, not of the data itself. The late data was the cause of the cause. A country with no tracing teams could have a perfect spreadsheet and no result at all.
:::

That last sentence is the most important one for people who work with data. Timeliness is worth only what the action at the other end is worth. And a plain alarm would have gone off: comparing the count leaving the laboratory with the count entering the tracing system. Checking totals between the two ends costs one line, and the topic is in [aula:frescor] and [aula:disjuntordados].

## When the data does not arrive, you can estimate what is missing
Not every delay can be repaired. An admission in a small town may take weeks to be typed in, because the form travels on paper or because the same person sees patients, admits them and types. The InfoGripe bulletin lists these causes without blaming the people who type [@infogripe2025, p. 16].

Leonardo Bastos, of Fiocruz, and colleagues attacked the problem from the other side. If the pattern of delay is known, you can estimate how many cases have already happened and have not yet appeared. The technique is related to the one insurers use to set money aside for accidents that have occurred and not been reported. It is called nowcasting, predicting the present.

In the autumn of 2017 in Paraná, in southern Brazil, the number of severe respiratory cases typed in was still below the alert threshold. The corrected estimate already showed that it had been crossed. The official data confirmed it only two weeks later [@bastos2019]. The paper was written by the method's creators and shows a favourable episode. Even so, the route is instructive: **the team did not speed up the typing; it changed what could be decided with what had already arrived.** It is the bakery's plan B, with statistics.

The condition for it to work is in the same bulletin: the pattern of delay must be stable. A place that types in three days now and thirty later spoils the estimate. A constant, known delay is more useful than a shorter, unpredictable one. That reverses a common intuition and has a budget consequence: sometimes the best investment is to make the process regular, not fast.

## The user who found out alone
On 10 December 2021, systems at Brazil's Health Ministry went down, in an episode attributed to an attack. The omicron variant was arriving. Specialists interviewed by Agência FAPESP said that the shortage of tests and the data "blackout" made it impossible to estimate the size of the wave. A group at Imperial College London that calculated the speed of contagion for several countries stopped calculating Brazil's in December and resumed later. When it came back, the figure was the highest since July 2020 [@fapesp2022].

This is a news report, not a study, and it does not measure the damage. It leaves a lesson about use. On the list of who depended on that data, "a group in London" was almost certainly not written down. All public data has users its owner does not know. Inside a company the same thing happens under another name: somebody's spreadsheet that copies the table every morning.

Two defences cost little. The first is a fixed place that says "today's data has not arrived, and we expect it at such a time", which anyone can consult without being on a list. The second is the date inside the data itself. A stalled table with no date looks like a table that is up to date. **The worst delay is the one that looks like normality.**

## The price of haste, measured in GDP
On the other side of the scales sits accuracy. Rafael Cusinato, André Minella and Sabino Pôrto Júnior assembled, at Brazil's central bank, the collection of everything published about the country's GDP between 1996 and 2008, in the version of each date. Then they compared the first release with the last.

The average revision to quarterly growth, up or down, was 0.7 percentage points [@cusinato2010, p. 3]. The knock-on effect was larger. The output gap, a derived measure that guides interest rate decisions, changed **sign** in 30% of cases or more, under three of the four methods tested [@cusinato2010, p. 6]. An overheated economy became a cool one, or the reverse, only because the data matured.

The authors say clearly that revising is not a mistake: the institution chooses between releasing early and releasing precisely, and those who decide need the data early [@cusinato2010, p. 7]. Three practices for your card follow.

- **Keep the version that was seen.** A March decision should be judged by the March number. Without versions, every old choice looks foolish.
- **Measure the revision.** "The first figure usually moves by 0.7 points" is more useful quality information than any accuracy score.
- **Look at the derived measure.** A small error at the source can flip the sign further on. Test the decision, not the table.

## Complete on average, empty where it hurts
The two empty rows from the city centre shop may be bad luck. Often they are not. Data goes missing for a reason, and the reason tends to be related to what you want to measure.

Brazil's death records offer a case that is well studied and, in part, a happy one. Between 2000 and 2015, missing race or colour in the death records of older people fell from 8.4% to 2.8%, on the national average. By the study's scale, excellent. In that same year, 2015, 1,622 municipalities, 29% of the total, were still outside that band, with more difficulty in small ones and in those of the north-east [@racasim2019]. Whoever looks at the average concludes that the problem is over. Whoever studies inequality in a small town finds that the very data they need is missing.

Retail has its own example. Nicole DeHoratius and Ananth Raman examined nearly 370,000 stock records in 37 shops of one retailer and found 65% of them wrong [@dehoratius2008]. According to the abstract, the variation in error lay far more between product categories (26.4%) than between shops (2.7%). A league table of shops "with the best data" would have pointed the wrong way.

::: exemplo How much a gap hides: limits without guessing
The two city centre rows are empty. How many of the loaves does the list cover? With no other source, all you know is that each shop ordered something between zero and what fits in the oven, say 8,000. So coverage lies between $4{,}900/4{,}900 = 100\%$ and $4{,}900/20{,}900 = 23\%$.

The range is enormous, and it is the honest answer. If past orders say the centre asks for between 4,000 and 6,000 per shop, it narrows: between 29% and 38%. Notice what happened. The information that narrowed the range did not come from the table. It came from someone who knows the city centre shop.
:::

Three questions separate luck from pattern. Is the gap concentrated in some group? Is the missing group the one that weighs most in the decision? Do the people who should fill it in have time, a screen and a reason to do so? The third usually holds the answer.

## Timely and inconsistent at once
Otávio Lima's master's dissertation, at the Federal University of Espírito Santo, assessed Brazil's national tuberculosis records from 2015 to 2019, following a US guide for surveillance systems. By the criterion adopted, a dimension was acceptable above 70%. The system was judged timely: 24.76% of the 360,344 records were entered seven days or more after diagnosis, so the rest went in sooner. It was also judged inconsistent [@lima2022, p. 28-30].

Look at the other side of the same percentage. That is **89,223 records** of tuberculosis that took a week or more. Approved by the 70% ruler, the figure still describes a great many people. A pass mark chosen by habit turns a question into a stamp. The ruler should come from the decision: within how many days does the health team need to know, in order to protect those who live in the same home?

Another dissertation, by Laianny Pereira at the Federal University of Rio Grande do Norte, shows what happens when the deadline loses to routine. In Caicó, between 2010 and 2015, 45.3% of infant and foetal deaths were investigated, most of them long after the 120 days laid down [@pereira2016]. The deadline existed, was written in a regulation and had a noble purpose. These are 55 deaths in one municipality, and the study does not claim to speak for the country. It is a reminder that writing the deadline is the cheap part.

## A shop with no orders and a shop that did not send look the same
A row that never arrived leaves no visible hole. The list gets shorter, and the total smaller. Whoever adds it up cannot tell whether the harbour shop sold nothing or sent nothing.

Public health solved this with a small gesture. In Brazil, a 2016 ministerial order defines **negative compulsory notification**: every week, the establishment reports that it did **not** find any of the diseases on the list [@portaria204, art. 2]. "Nothing here" becomes a record. Silence is then left with a single meaning, that the notice failed. The rule has changed place over the years; we cite the definition, and not what is in force today.

In the author's practice, the coverage of whoever collects is a measure of its own, with three written parts:

- **who should send**, a list of names that somebody maintains;
- **who sent**, including those who sent zero;
- **how many days** of the period were collected.

The first part is the one usually missing, and it is the only one that cannot be drawn from the data itself. A process that checks only what it received will say "100% of rows valid" on the day it received one shop.

### "So now I show up in red?"
Priscila draws up the list: 20 shops expected, 17 sent, one sent zero, two were silent. One of them is the harbour shop, run by Denise, which goes silent once a week. The board goes up on the head-office wall with the shop in red.

Denise rings. "I send the list at half past five, on my own, with the first customer knocking on the door. Now I am the late one of the chain?" Priscila hears unwillingness. Genaro, who bakes the bread, recalls the other side: on Tuesday 60 loaves were left over at the harbour shop, and nobody could explain it.

Every interest here is legitimate. Priscila needs a total that can be trusted. Genaro needs to know which shops are in the dark before 6 am. Denise does not want a measure of the collection to become a mark on a person. And there is something she only tells when asked: the shop's tablet loses its signal near the oven, and the screen does not say that the sending failed.

| Path | Gains | Loses |
|---|---|---|
| A board with the shops in red | The gap shows today | Whoever fears the colour sends any number |
| Only head office knows, and rings those missing | Nobody is exposed | One person becomes a debt collector, every day at 5.45 am |
| A "no orders today" button, a confirmation on screen, and the board shows only "18 of 20" | Silence gains a meaning, and the failure shows to the sender | Building the button, and one more tap for Denise |

They went with the third. It costs more in the first weeks, and the name of the missing shop goes to Genaro, who acts, and not to the wall. The second path stays as the plan for days when more than one is missing.

There is a risk the choice does not remove. The button can become a reflex: Denise presses "none" to get rid of the screen. One check a month, comparing the zeros with the till, shows whether the zero is true.

::: exercicio Zero and silence
A network of community gardens adds up the weekly harvest of 12 gardens. This week the total fell by 30%. Nine reports arrived, one of them with zero. Write the coverage line, say whether the total can be compared with last week's, and draft the message to the three that did not reply.
:::
::: solucao
"Gardens that reported: 9 of 12, one of them with a harvest of zero." The total cannot be compared as a whole. Compare the nine with themselves in the week before, and show the three separately. The message: "We did not receive this week's report. If the harvest was zero, reply 'zero': that helps us too. If something got in the way of sending, tell us, because it may be the same for the other two".

**Marking, from 0 to 5.** Tells zero from missing (2). Compares the same group (1). The message accepts zero as an answer (1). Asks about the obstacle instead of chasing (1).
:::

**One step up.** A principal asks for the list of who should send before discussing the quality of what arrived, and asks who maintains it. A director notices who carries the cost: the shop types, and head office reaps the benefit. If she wants complete data, she pays for it, with a tablet that works and five minutes in Denise's rota.

## The dashboard hardly anyone opened
The MetroHealth network, in Cleveland, gave each primary care clinician a dashboard with their patients and each one's outstanding needs. It was one click away, inside the medical record. There was training in person and a monthly reminder. The system also counted how often each person opened it.

In five months, 31 of the 120 clinicians never opened the dashboard. The median was **two** visits. One person opened it 222 times. And visits had no relationship with improvement in the indicators: a correlation of 0.06 for cancer screening, with an interval from $-0.13$ to $0.25$, and of $-0.05$ for diabetes [@twohig2019].

The group itself points out the limits. Five months is short, and nobody measured the visits of nurses and managers, who may have been doing the work. With 120 people, a weak relationship would go unnoticed. What the study knocks down is the strong promise: publishing the data is not enough to change care.

A second study helps to see why. Natasha Alvarado and colleagues followed a quality dashboard across five English health organisations, with 148.5 hours of observation and access logs. It had been designed **with** the people who would use it. In places that already had support staff and reports of their own, the dashboard was set aside. One of the reasons: its data was less current than the local system's [@alvarado2021]. People compared timeliness and chose the better one. The access log would show "low adoption". Observation showed a sensible decision.

## Why data that nobody uses gets produced
If so much data sits idle, why do people ask for more? Martha Feldman and James March answered in 1981, in an article we read only in abstract. Organisations gather more information than they use and keep asking. A plain theory of decisions, like the theorem in "The idea", does not predict that. For both authors, the use of information is tied to social norms, which make it highly symbolic [@feldman1981]. The office translation is this lesson's: asking for a report shows that a person is careful, even if nobody reads it.

Alexander Kroll's doctoral thesis, at the University of Potsdam, measured something close by. He sent questionnaires to 954 managers in German cities, with a 29.8% response, and asked what they used day to day to decide. On a scale from 1 to 7, internal conversations scored 5.01. Performance reports, 3.49. Within the reports, data on outcomes for the public came last, at 2.54 [@kroll2012, p. 85]. Another finding is a design clue: those who took part early in building the measure tended to use it more later [@kroll2012, p. V].

These are answers about oneself, from one kind of administration, and correlation does not prove that taking part causes use. Even so, the two readings together suggest questions for the gifts table.

| Suspicion | Sign | What to do |
|---|---|---|
| Nobody needs it any more | Whoever asked has moved department | Agree a date to switch it off |
| It serves as proof, not as a guide | Opened only at audits or at year end | Keep it cheap, at the right frequency |
| It serves as decoration | It appears in the presentation, and the decision came first | Talk to the presenter |
| The person decides from another source | "I ring Valdir" | Learn from Valdir what the table lacks |

::: debate So is measuring use pointless?
**For measuring.** The access log costs next to nothing and finds dead tables. Without it, the repair queue obeys whoever complains loudest.

**Against.** Opening becomes a target, and the team starts sending reminders to raise the number. Data opened once a year, when an accident is investigated, looks like rubbish.

**Where each is right.** The log is for **opening the conversation** about the extremes: what nobody opens and what everybody opens. It is not for handing out marks. Absence of access is a question. So is presence.
:::

## And when timely information is worth little
This lesson has defended timeliness with chosen cases. Honesty asks for the opposite.

Gérard Cachon and Marshall Fisher calculated how much a supply chain gains when the supplier can see each shop's sales. According to the abstract, the average gain was 2.2% of cost, with a maximum of 12.1%. Cutting delivery times nearly in half yielded 21%. Halving batch sizes, 22% [@cachon2000]. The model assumes stable demand and identical shops, the case in which the usual order already tells almost everything. In that world, the faster lorry beats the faster data.

At the opposite pole is a fish market. Robert Jensen studied the arrival of mobile phones on the coast of Kerala, in India, between 1997 and 2001. According to the abstract, adoption of the phone by fishers and wholesalers came with a sharp fall in price differences between markets, the end of waste and gains for sellers and buyers alike [@jensen2007].

The contrast helps to predict where timeliness pays, and the explanation that follows is the lesson's. With fish, the product spoils, demand varies from one market to another and **there is still time to change destination**. In stable supply, tomorrow's order looks like yesterday's. Before promising a return, ask three questions: is something lost by waiting? Does the answer change from one day to the next? Can the person still act differently? Three times "yes" justifies the investment. One "no" already calls for caution.

A review of twelve years of articles on the value of information in supply chains confirms that the subject is poorly covered: almost everything compares having the data with not having it, and the effect of timeliness has been little studied [@nguyen2018, p. 1].

## Who loses when data becomes a target
**Those who type.** Demanding the list earlier pushes work into Lúcia's night. The target improves on the central team's dashboard, and the cost shows up far from there. Always ask who will work different hours for the number to rise.

**Those who are hard to count.** Weighting by volume puts the city centre shop on top and the suburban ones at the bottom. That is right for the oven and wrong for the neighbourhood left without bread. Whenever you weight, write down who got a small weight and give that group a floor.

**Those who are observed.** Measuring use means recording what people did, with a name and a time. Brazil's data protection law, the LGPD, requires processing to be limited to the minimum needed for a stated purpose, and the same list of principles defines data quality as accuracy, clarity, relevance and currency **according to need and purpose** [@lgpd, art. 6]. The legal text arrived at the same idea as Wang and Strong. To know whether a table is used, count by team and by month. A list of who did not open the dashboard is something else: it is workplace monitoring, and it needs a different conversation. This is not legal advice; consult your data protection officer.

## What the evidence supports today
| Claim | Strength | Why |
|---|---|---|
| Delay can do serious harm when action is waiting | good, in one context | natural experiment in England |
| Average delay misleads when the loss is a step | proved | demonstration in "Predict" |
| Average completeness hides groups | good | national records, many municipalities |
| Opening the dashboard does not guarantee improvement | moderate | one small study, backed by observation |
| Warning about quality improves the choice | uncertain | studies disagree |
| Taking part in building the measure raises use | suggestive | questionnaire, correlation |
| More frequent is not always fresher | proved in the model | single queue, strong assumptions |

# agora
## The first two weeks
The sum in the first pass put four tables in order. In a real company there are four hundred, and nobody has the decisions written down. This plan fits into ten working days for one person, and the timings are the lesson's suggestion.

1. **Day 1: cut.** From the access log, take the twenty most-read tables and twenty that nobody has read in ninety days. The rest can wait.
2. **Days 2 to 5: conversations.** Run the half-hour script with the people who use the first ten. Write down the last decision for each.
3. **Day 6: clocks.** For each decision, record the latest hour and what counts as "whole enough". Start keeping, every day, the time at which that condition was met.
4. **Day 7: the past.** Recalculate the last ninety days with the new ruler. This is where the "met" target turns into 70%.
5. **Day 8: plan B.** For each piece of data with a deadline, write down what is done without it, and how far out that usually is.
6. **Day 9: the never-read.** Ask whoever requested them. Propose a date for switching off, with notice and with a way back.
7. **Day 10: one page.** Three decisions, three measures, one repair chosen and one refused, with the reason.

Step 6 needs care. A table unread for ninety days may serve the yearly closing, an audit or a duty to keep records. Switch off the **process** before deleting the **data**, leave a notice in its place and wait for a full business cycle. Retention and disposal have rules of their own, and the question goes through legal and the data protection officer.

## How to order the repairs without fooling yourself
The queue in the first pass used decisions times fault rate. The full sum has two more factors, which came from the theorem and from the oven:

$$ \text{loss per month} = \text{decisions} \times \text{fault rate} \times \text{chance of changing the choice} \times \text{cost of the error} $$

The third factor separates the table that is opened from the table that is used. The fourth stops a thousand tiny decisions from going ahead of one big one. Neither will be known precisely. Write a range, do the sum at both ends and see whether the order changes. If it does not, stop debating precision and start the repair. If it does, you have found the question worth investigating.

| Table | Decisions | Faults | Chance of changing | Cost of the error | Loss per month |
|---|---|---|---|---|---|
| Orders | 300 | 30% | 90% | 40 loaves | 3,240 |
| Stock | 60 | 40% | 50% | 500 loaves | 6,000 |
| Weather | 300 | 2% | 5% | 40 loaves | 12 |
| Gifts | 0 | 50% | ? | ? | 0 |

With these invented figures, stock overtakes orders. The order in the first pass assumed equal decisions, and said so.

## When not to use it
- **Data for exploring.** Someone looking for a new question has no hour and no decision. Measuring usefulness there kills curiosity. Measure whether the data could be found and understood.
- **Legal duties.** The report to the regulator is worth its deadline and its accuracy, whether or not it changes any internal choice.
- **A team of three.** If Priscila and Genaro see each other every day, the conversation is the indicator.
- **Data that protects someone.** The record of violence opened five times a year does not compete with the sales one. Number of uses does not measure importance.

## Exercises, from basic to qualifying level

::: exercicio 1. Four clocks
A school closes the month's attendance on the last working day, promises to publish it by the 5th and publishes it on the 4th. The coordinator rings the families of pupils who missed a lot, and does so on the 2nd, because exams begin on the 3rd. Calculate or describe age, lag, punctuality and usefulness.
:::

::: solucao
The lag is four days for the last lesson of the month and more than thirty for the first. The age, on the 4th, runs from four to thirty-four days, depending on the absence. Punctuality is perfect: it was delivered a day before the promise. Usefulness is zero: on the 2nd the list did not exist. The school can celebrate its deadline while the coordinator works in the dark. The cheap repair is not to speed up the closing. It is to deliver, on the 1st, a partial list up to the 25th, which already shows who missed a lot.
:::

::: exercicio 2. Which measure fits?
Choose between average delay, share of decisions in time and the 95th percentile of delay: (a) drivers standing in the yard waiting for their route; (b) sending the allergy list to the hospital kitchen by 10 am; (c) a gas leak alert.
:::

::: solucao
(a) Average delay, or total hours standing: each minute costs about the same, and the theorem's straight line applies. (b) Share of decisions in time: after 10 am the food has gone out. Add a wholeness condition of 100%, because one missing allergy weighs more than all the others that are present. (c) The 95th percentile, with the worst case beside it: the loss speeds up with time, and the average hides the one alert that took an hour.
:::

::: exercicio 3. Slack or plan B
Each minute of slack costs half a loaf. A day with no list costs 120 loaves, or 40 with a plan B. The chance of delay falls with slack: 30% with none, 18% with 10 minutes, 8% with 20, 3% with 30 and 2% with 40. Find the best slack without and with the plan B.
:::

::: solucao
| Slack | Without a plan B | With a plan B |
|---|---|---|
| 0 | 36.0 | 12.0 |
| 10 | 26.6 | 12.2 |
| 20 | 19.6 | 13.2 |
| 30 | 18.6 | 16.2 |
| 40 | 22.4 | 20.8 |

Without a plan B, the best slack is 30 minutes. With one, it is none. The cost falls from 18.6 to 12.0 and nobody had to order earlier. The order of the questions matters: whoever sets the slack before asking about the plan B buys safety they did not need.
:::

::: exercicio 4. Prove it
A team wants to sum up the week by its **worst** delay. Show that, for a step-shaped loss, the worst delay is not sufficient either. Give two weeks with the same worst delay and different losses.
:::

::: solucao
Week A: four early days and one that is 20 minutes late. Week B: five days that are 20 minutes late. The worst delay is 20 in both. With the step, the loss is 1 day in the first and 5 in the second. So no function of the worst delay can return the loss. By the same route, no single percentile works, with one exception: knowing **at which percentile** the latest hour falls. That is another way of saying "share of days in time".
:::

::: exercicio 5. The experiment nobody planned
In the quarter's 90 days, the list was late on 27. On those days, 118 loaves were left over on average; on the others, 31. The manager concludes: "delay costs 87 loaves a day". Give two reasons for doubt and one way to improve the comparison.
:::

::: solucao
First reason: a common cause. The days before bank holidays have more orders, which delays the list, and less certain sales, which raises leftovers even with a list. Second: adaptation. If Genaro notices at 5.50 that the list is not coming, he rings the city centre, and the leftovers observed already include the plan B. The cost with no reaction at all would be higher.

To improve it, compare each late day with days that were on time on the same weekday, leaving holidays out. If a delay came from a failure unrelated to sales, such as a power cut at the server, set those days apart: they are the best experiment. It is the logic of the English study, where chance chose the areas.
:::

## A qualifying case: one repair, three tables
::: exercicio 6. The Vila Serena network
Vila Serena, which is fictional, has 12 health centres and money for one repair this half-year. The secretary of health wants an "overall data quality index" above 95% and a two-page recommendation. The facts, all invented:

- **Vaccine stock.** Used to decide, at 7 am, which centre gets extra supplies. It was ready in time on 48 of the last 60 days. On each late day, about 30 families went home without a vaccine. The driver says that, when the list does not come, he rings "the usual two centres".
- **Children with overdue vaccines.** A weekly list, ready in time in 57 of 60 weeks. It has 960 of the 1,000 children expected, a completeness of 96%. The 40 missing are all from the rural centre, which serves 50.
- **The directors' dashboard.** Updated every day, without a single failure. It was opened 22 times last month, always by the same automatic program that generates a PDF.
- **Who types.** At the rural centre, a nursing technician sees patients, vaccinates and types at night, at home, because the centre's internet drops out.

Write the answer. Address these points: (1) what the index would hide; (2) what the timeliness figures let you state; (3) which table to repair and how; (4) what to do with the dashboard; (5) who pays for the repair.
:::

::: solucao One defensible answer, with comments
**(1) The index.** The plain average of the three indicators (80%, 96% and 100%) is 92%. If stock rises from 80% to 89%, the average reaches the 95% target without anyone looking at the rural centre. The index rewards the repair that moves the average most, not the one that moves somebody's life most. And 96% completeness hides that the rural centre has 10 of 50 children on the list, **20%**. Refuse the index with an alternative ready: three sentences, one per decision, each with its worst condition.

**(2) Timeliness.** 48 of 60 is 80%, with a range from 68% to 88%. You can state that the problem is real and not rare. You cannot say it got worse or better over the month. 57 of 60 weeks is good, and answers the wrong question: the list arrives in time without the children who need it most.

**(3) The choice.** In sixty days, the stock table's twelve delays affected nearly 360 visits. The rural centre's gap affects 40 children, every week. The two numbers do not add up: a lost visit is usually rebooked; nobody goes looking for a child who is not on the list. The answer defended here is to **repair the rural records** and give stock a plan B at once. The driver already has one. What remains is to write it down, replace "the usual two centres" with a minimum stock list and make the call at 6.40. Cost: close to nothing. The money goes to the rural centre: an app that saves without internet, and paid hours for typing.

**(4) The dashboard.** Twenty-two openings by a program are zero human decisions. Ask whoever receives the PDF which choice it last changed. With no answer, move it to weekly, with a date for switching off.

**(5) The bill.** The technician already pays for the failure, with her own nights. A repair that asks her to type more improves the number and worsens the job. The recommendation includes hours within the working day and a check of the list with the community health workers, who know the families.

**Another answer also stands:** repair stock first, if the search for the 40 children can start tomorrow, on foot, with a notebook. A list settled on paper by one person is worth more than a system in August. What does not stand is choosing by the index, or treating the 40 as 4%.

**What would change the conclusion.** Knowing how many of the 360 visits came back the same week. Knowing whether the 40 children really are overdue or only unrecorded.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Index | Calculates and accepts it | Refuses the average | Shows which cheap route the target rewards |
| Completeness | Repeats 96% | Finds the rural centre | Turns it into 20% and asks why it is missing |
| Uncertainty | Treats 80% as exact | Gives a range | Separates what the data states from what it does not |
| Decision | "Improve everything" | Chooses one | Chooses, gives the other a plan B and says what would change the choice |
| People | Do not appear | Mentions the technician | Redesigns her work instead of pressing her |

## A research project that fits in one semester
**Question.** Does telling data producers the hour of the decision change timeliness, with no change in technology?

**Method.** Staggered introduction. Gather 12 to 20 datasets in one organisation, each with a known decision. Draw lots for the order in which each team receives a card with the decision, the hour and the effect of the last delay. Every two weeks, one more group receives it. Those who have not received it yet serve as the comparison.

**Data.** The daily time at which the "whole enough" condition was met, for sixteen weeks. A short diary from the person deciding: used it, did not use it, what they did.

**Analysis.** Compare the share of days in time before and after, with an effect for each dataset and each week. Declare beforehand what difference would matter. With few datasets, only large effects show: work out the smallest detectable effect before you begin.

**Threats to validity.** Teams talk, and the card leaks to those who have not received it. Measuring with a diary already changes behaviour. Those who agree to take part may be the ones who already cared about deadlines. And improvement may come from pushing work into another hour: ask about that in the diary.

**Ethics.** Measure datasets, not people. Agree in writing that nothing will be used in performance reviews.

# lembrar
## What is in dispute today
**Does quality belong to the data or to the use?** Wang and Strong argued that a good part of it depends on the task. The practical objection is serious: someone looking after a thousand tables cannot measure a thousand uses, and the same table serves decisions that do not exist yet. Pipino, Lee and Wang already separated measures that depend on the task from those that do not [@pipino2002, p. 211]. This lesson's position is that the general ones are for screening and the ones tied to use are for deciding. If time is short, sacrifice the general ones on the tables that have a Genaro.

**The consumer is a model.** When the machine decides, the person who would complain at 6.05 disappears. An experiment with 19 algorithms deliberately dirtied the data in six dimensions and measured the fall. The effect changed with the dimension, the task and the algorithm [@mohammed2022, p. 44]. The dirt was artificial, one dimension at a time, which the authors state. For now, there is no table saying "95% completeness is enough for a model". The way out is the bakery's: test with the decision, not with the data. The subject continues in [aula:slomodelo].

**Fast or regular?** The surveillance bulletin prefers a stable delay. The oven prefers a short one. The choice depends on having an estimate: with a good plan B, regularity is worth more; without one, speed is.

## Three open questions and how to investigate each
::: aberto What is the punctuality of data worth?
**Why it is open:** the review by Nguyen Quoc Viet and colleagues, of articles from 2006 to 2017, says the effect of information timeliness has been little studied [@nguyen2018, p. 1]. This lesson's search found models, such as the one in Heung-Kyu Kim's thesis on information shared with a delay [@kim2003], and few measurements.
**Method:** use accidental failures, as in the English case, in companies that keep the arrival time of each piece of data.
**Data:** delivery time, decision taken and result, for at least a hundred days.
**Threat:** the delay may share its cause with the poor result.
**What would change the conclusion:** if late days turn out like the others, once compared by weekday, the deadline was a habit.
:::

::: aberto Does the quality tag help or hinder?
**Why it is open:** Fisher and colleagues recommend it for some users [@fisher2003]; Price and Shanks saw no change in the choice and saw slower decisions [@price2011].
**Method:** an experiment with three versions of the same warning: a score, a word and an instruction on what to do.
**Data:** choice, time and accuracy, with people who make this decision at work.
**Threat:** in the laboratory, nobody has a hot oven.
**What would change the conclusion:** if the instruction beats the score on accuracy without costing time, the problem was the design of the tag.
:::

::: aberto What share of a company's tables supports any decision?
**Why it is open:** in this search we did not find a peer-reviewed study that had counted unused tables and followed what happened when they were switched off. There are texts by vendors, who sell the solution.
**Method:** draw tables at random rather than choosing the suspects; interview those who opened them; climb the six steps.
**Data:** last access, last decision, monthly cost.
**Threat:** people remember use better than disuse.
**What would change the conclusion:** if almost every table drawn has a known decision, this lesson's concern is an exaggeration.
:::

## Take this with you on Monday
Choose **one** piece of data your team delivers and take five questions on a sheet of paper:

1. Who decides what with it, and at what hour can they no longer wait?
2. What does that person do when it does not come?
3. How much of it has to be there to be useful, and which part weighs most?
4. In the last thirty days, on how many was it there, like that, at that hour?
5. Who works different hours for that number to rise?

If you can do only one thing, ask the second question. It reveals the plan B that already exists, the value of the data and the person you should be talking to.
