# ideia
## Every number on a dashboard is made of six things
The first pass gave three precautions: open by group, compare with the same season, measure against the usual back and forth. They are not loose tricks. They come from a single question: **what is this number made of?**

Think of one team's good repairs in a month. The value on the screen depends on how much of the month has been recorded so far, on how "right" was defined, on how many working days there were and what season it was, on which roofs fell to the team, on chance and, finally, on the care of those who did the repairs. The meeting wants to talk about the last item. The number mixes all six.

::: definicao Reading a change
An **observed change** is the difference between two values of the same measure, at two moments or in two groups. To **read** the change is to divide that difference among six origins: **recording** (the data has not fully arrived), **definition** (the counting rule changed), **season** (time of year and calendar), **mix** (the make-up of what is counted changed), **chance** (the usual wobble) and **performance** (what you wanted to know). Only once the first five have been taken off does it make sense to look for the cause of the last.
:::

The division and the order belong to this lesson. Each piece has a tradition of its own, with authors who seldom cite one another. Those who study epidemics look after recording. Those who study the economy look after season. Demography looks after the mix, and quality control after chance. A company dashboard needs all four on the same morning.

## The order of the questions follows the price of the answer
The six origins can be examined in any order. One of those orders saves work.

```svg alt="Five questions in order, from cheapest to dearest: complete data, same measure, same season, mix and usual wobble; after them, look for the cause" legenda="Read from top to bottom. On the right is what it costs to answer. A change that stops at any step does not need a crisis meeting."
<svg viewBox="0 0 400 350" font-family="system-ui"><rect width="400" height="350" fill="#0f1419"/><rect x="14" y="12" width="372" height="44" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><circle cx="38" cy="34" r="13" fill="#6aaeff"/><text x="38" y="39" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">1</text><text x="60" y="39" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Has all the data arrived?</text><text x="376" y="39" font-size="15" text-anchor="end" fill="#a9b7c6">minutes</text><path d="M38 57v12" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="70" width="372" height="44" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2"/><circle cx="38" cy="92" r="13" fill="#c084fc"/><text x="38" y="97" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">2</text><text x="60" y="97" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Is it the same measure?</text><text x="376" y="97" font-size="15" text-anchor="end" fill="#a9b7c6">minutes</text><path d="M38 115v12" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="128" width="372" height="44" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><circle cx="38" cy="150" r="13" fill="#facc15"/><text x="38" y="155" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">3</text><text x="60" y="155" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Is it the same season?</text><text x="376" y="155" font-size="15" text-anchor="end" fill="#a9b7c6">an hour</text><path d="M38 173v12" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="186" width="372" height="44" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="2"/><circle cx="38" cy="208" r="13" fill="#f472b6"/><text x="38" y="213" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">4</text><text x="60" y="213" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Did the mix change?</text><text x="376" y="213" font-size="15" text-anchor="end" fill="#a9b7c6">an afternoon</text><path d="M38 231v12" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="244" width="372" height="44" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="38" cy="266" r="13" fill="#34d399"/><text x="38" y="271" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">5</text><text x="60" y="271" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Within usual wobble?</text><text x="376" y="271" font-size="15" text-anchor="end" fill="#a9b7c6">months of data</text><path d="M38 288v18" stroke="#94a3b8" stroke-width="2.5"/><path d="M38 316l-6 -11h12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M38 56V306"/></circle><text x="60" y="320" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">only now: look for the cause</text></svg>
```

Checking whether the data has arrived takes minutes and disposes of a share of the crises. Finding the cause of a change takes weeks and involves people. When the order is reversed, the team works hard and creatively to explain a number that was incomplete. And invented explanations do not vanish when the number is corrected: they become memory.

There is a second reason. The cheap questions accuse nobody. "Has yesterday's data fully arrived?" is a question about a system. "Why did you fall?" is about people. Starting with the first protects the conversation that may be needed later.

## Noise, seasonality and composition have different owners
The three names in the title often appear together in quick courses. They are phenomena of distinct kinds, and confusing them leads to the wrong remedy.

**Noise** is variation with no cause worth looking for. Repeat the month with the same team, the same roofs and the same care, and the number comes out different. The remedy is more data, or a band. How to build the band, and what to do when a point escapes it, is in [aula:controle].

**Seasonality** is the opposite of chance: a pattern that repeats and can be predicted. IBGE, Brazil's statistics office, describes it as behaviour that returns in equal, successive periods, with causes such as time of year, collective holidays, festivals and harvests [@ibge2022, p. 5]. The remedy is to compare with the same season or to remove the pattern with a method.

**Composition** is what changes when the thing measured is an average of unequal groups. No group needs to change. The size of each one does. The remedy is to open up by group, with the care explained in "Line by line".

| | Noise | Seasonality | Composition |
|---|---|---|---|
| Can it be predicted? | Only its size, not its sign | Yes, to a good extent | Yes, if you know the groups |
| Does it go away with more data? | It shrinks | No | No |
| Can one month show it? | No | No | Yes, if opened by group |
| Typical mistake | Explaining chance | Celebrating the summer | Rewarding whoever got the light cases |

The second row holds bad news. Gathering a whole year of data does not correct the comparison between North and South. With a thousand visits on each side and the same rota, the total would go on misleading, now with an air of certainty.

## Each type of number misleads in its own way
Before asking whether a number went up, ask what **type** of number it is. The type tells you which traps are possible and which need not even be looked for.

| Type | Example | The odd thing it does | What to ask for with it |
|---|---|---|---|
| Count | Repairs in the month | Grows only because the month has more days or the business is larger | Working days, size of the base |
| Proportion | 84% right | May reverse when groups are joined | The numerator and the denominator |
| Mean | Average pay | Changes when someone joins or leaves, with nobody changing | The count and the distribution |
| Median | The middle salary | Cannot be added up or shared out by groups | Each group's median, with its count |
| Running total | Sales this year to date | Almost always rises, even in a crisis | The value of the period on its own |
| Composite index | A score from 0 to 100 | Hides which part moved | The parts, in [aula:arvore] |

The row on proportions deserves a habit: always keep both numbers, never the division alone. "75%" cannot be joined to anything. "75 in 100" can be joined to next month, to the other team and to the whole year. That is why Olívia could redo the sum in five minutes: the sheet said 56 in 80, not 70%.

The one on running totals misleads boards. A chart of cumulative customers rises every month, including the month when nobody bought. The fall shows up as a gentler slope, which the eye reads as growth.

## Reversal is arithmetic, and paradox is surprise
Olívia's case was named after Edward Simpson, because of the 1951 article. The story is longer. Judea Pearl recalls that Karl Pearson, in 1899, and Udny Yule, in 1903, had already noticed a similar effect, and that the word "paradox" came with Colin Blyth, in 1972 [@pearl2014, p. 1].

Pearl proposes separating two things. **Reversal** is a fact of the sum: a ratio of totals may be ordered differently from the ratios of each part. There is no mystery in that. The **paradox** is people's surprise, and the surprise has a reason: we read numbers as causes. If the North team repairs better on each type of roof, how could it repair worse "overall"? No team can. What reversed was the table, not the care [@pearl2014, p. 4].

The consequence is practical. Those who treat the case as a mathematical curiosity learn to redo the sum. Those who treat it as a problem of cause learn to ask **which of the two sums answers the decision**. The second person is the one you want in a meeting.

## How often it happens
There are two answers in the literature, and the difference between them teaches us to distrust frequencies.

Kievit and colleagues cite a simulation in which tables are drawn at random: full reversal appears in 1.67% of them. For them that is cause for concern, because reported cases are far rarer than that [@kievit2013]. The Stanford philosophy encyclopaedia cites the **same** simulation and concludes that the phenomenon should not be frequent. It adds a warning: the practical value depends on real data resembling the draw, and an analyst can open up the groups in many ways [@sprenger2025].

Both readings are honest. For your dashboard, neither decides. Work data are not drawn at random: hard calls go to the experienced team, large customers to the long-serving manager. The rota that shares out the work **creates** unequal mixes on purpose. And full reversal is only the extreme. Far more common is a mix that shrinks or stretches a difference without changing its sign, and that too leads to bad decisions, with nobody surprised.

# imagine
## What the stalls show and what they hide
**Where they are right.** The average joined two things, the care and the fruit, and the banana stall took the blame for both. Comparing apples with apples undoes the knot.

**Where they mislead.** At the market, the fruit is in view. You look at the basket and understand. On a dashboard, the basket does not appear: only the percentage arrives. The person who receives the number does not know there is a question to ask. That is why the lesson for whoever **builds** the dashboard is greater than for whoever reads it: show the basket beside the rate.

**What they hide.** The story assumes that the mix fell from the sky. It hardly ever does. Someone sells bananas because the pitch is worse, because they arrived later or because that is what the neighbourhood buys. Splitting by fruit clears the stall, and rightly. But if the question is "why does this stall never manage to sell apples?", the type of fruit stops being a nuisance to be taken off and becomes the subject. Keep that difference in mind. It returns, with people in place of fruit, in the part on what goes wrong.

# preveja
## Opening the table does not open people's eyes
It is tempting to think that reversal misleads only those who have not seen the groups. Klaus Fiedler and colleagues tested this with a story like Olívia's: women with a lower overall admission rate, but better in each of the two universities. In five experiments, people were told everything. They knew one school was more demanding. They knew women applied to it more. Asked who did better in each school, they answered correctly. And they went on concluding that there was discrimination, on the basis of the total, according to the summary Kievit and colleagues give of that work [@kievit2013].

In the three experiments that followed, answers improved when the role of the other variable was made more salient and the order of events helped people see what was causing what [@fiedler2003].

For anyone who presents numbers, the translation is direct. A table opened by group, on its own, changes little. What changes things is the sentence about cause: "the hard visits went to North **before** anyone climbed on to the roof". Cida did this when she asked who took the church. She told the order of events.

## The average arrives first, and the variation is left outside
Olívia read 84 and 75 and saw two teams. She could have seen two clouds that overlap. Eli Awtrey and colleagues brought together five studies, with experiments and real data, and concluded that decision makers often forget the variation and the shape of the distribution when judging performance. They named the phenomenon **distribution neglect**. In one of the studies, basketball teams gave too much weight to the average and too little to consistency when agreeing contracts.

The fourth study matters more to those who build dashboards. People in work, recruited over the internet, compared pairs of salespeople using 26 weeks of results. The instruction was clear: a high average and consistency are worth the same to this company. Some saw tables and some saw histograms. With the table, consistency had no effect on the rating that could be told apart from zero. With the histogram it did, although a small one [@awtrey2021, p. 30-34]. Those reading the table had been given the order, had the data and did not use it.

Notice what the finding suggests. The drawing changed the decision. The authors themselves warn that judging dozens of people in a few minutes does not resemble a real appraisal [@awtrey2021, p. 32]. Even so, this lesson's hypothesis stands: a table with "average 84" asks for obedience. A figure with a bar for each week asks to be read.

## Colour helps people learn, and may alarm them for nothing
Many reports paint green what rose and red what fell. From what we have read so far, it looks like a bad idea: each month would have its colour, even when it meant nothing.

The experiment available complicates that prediction. Eddy Cardinaels, Stephan Kramer and Victor Maas compared managers who received reports with and without colour, in a task of allocating resources, with data that were more or less noisy. Noise made decisions worse. Colour **reduced** that harm. The explanation proposed is that it leads people to look at the history as a whole instead of one line at a time [@cardinaels2024].

The numbers call for calm. In the first experiment, with 86 students, noise brought accuracy down from 0.84 to 0.66 without colour, and from 0.78 to 0.76 with colour [@cardinaels2024, p. 1043]. In the second, with 287 people who had management experience, the pattern came back weaker: the combined effect passes only if you accept a false alarm rate of 10% instead of the customary 5% [@cardinaels2024, p. 1045-1046]. And across all the situations together, those who saw colour decided no better than those who did not. Colour served as protection against noise, not as a general improvement.

There is a way to reconcile this. In their task, the same person decided ten times in a row and learnt from the sequence. In a monthly meeting, people see a colour, once, and ask whose fault it is. That difference is our hypothesis, and the study did not test it. The prudent advice: **colour sequences, not isolated months**.

## Three rises in a row look like a story
"Up for the third consecutive month" is a phrase from annual reports. How much is it worth? Suppose a measure in which **nothing** is happening: twelve independent values, drawn from the same bag. Three rises in a row need four values in increasing order. Four values have $4! = 24$ possible orders, all equally likely, and only one is increasing. The chance is 1 in 24, close to 4%, for a stretch chosen **beforehand**.

Nobody chooses beforehand. People look at the whole year and point to the prettiest stretch. Counting all the orders of twelve values, the chance that a run of three rises exists somewhere is about 29%. More than one in four dead measures will, this year, have its quarter of glory. For two rises in a row, the chance is about 85%.

The sum assumes independent months with no trend. Real data usually have memory, and then runs become even more common. When you hear "third consecutive month", answer with a gentle question: how large were the rises, compared with the usual wobble? Three tiny steps in the same direction are not a staircase.

## Whoever searches twenty numbers finds one
There remains the commonest mistake among people with too many dashboards. Emanuel Zgraggen and colleagues gave 28 people a visualisation tool and **manufactured** data, in which the researchers knew what was true and what was chance. They asked them to note down their discoveries. More than 60% were wrong [@zgraggen2018].

The authors ask for the number to be read with caution, because it changes with the tool, the data and the people. The mechanism does not. Someone looking at twenty charts makes twenty comparisons. If each comparison has a 5% chance of a false alarm and the comparisons are independent, the chance of at least one alarm is

$$ 1 - 0.95^{20} \approx 0.64 $$

The most useful detail of the study concerns the cure. Checking the discovery **on the same data** still left 11% of false alarms, twice what the test promises. Checking on new data solved it [@zgraggen2018]. In other words: if a number caught your attention today, today's data are the worst witness to confirm it. Write down the suspicion with its date and look at the coming weeks.

::: experimento Make your team predict before it sees
Take a weekly measure with at least a year of data. Hide the last week. Ask each person for an interval, "from this to that", in which they bet the value fell, with nine chances in ten of being right. Reveal it. Repeat with nine other weeks drawn at random. If the intervals are right much less often than nine times in ten, the team is underestimating the wobble, and will see a crisis where there is routine. The exercise takes twenty minutes and changes the conversation more than a statistics class does.
:::

# rodar
## Dividing the difference between the rota and the care
Cida covered the total with her hand. We can do better and say **how much** of South's 9-point lead came from the rota and how much from the repairing. The technique was born in demography, to compare mortality between populations of different ages, and usually carries the name of the demographer Evelyn Kitagawa, who published it in the 1950s [@oaxaca2025].

Each total is a weighted average: the rate for each type of roof times the fraction of visits of that type. Call the rates $r$ and the weights $w$. For each type $i$, the difference between two products divides into two exact parts:

$$ w_i^N r_i^N - w_i^S r_i^S = \bar r_i\,(w_i^N - w_i^S) + \bar w_i\,(r_i^N - r_i^S) $$

The bar shows the average of the two teams. The first part is the **mix**: what the rota did, with equal rates. The second is **performance**: what the care did, with equal rotas.

::: demonstracao
Write $w^N = \bar w + d$ and $w^S = \bar w - d$; $r^N = \bar r + e$ and $r^S = \bar r - e$. North's product is $\bar w \bar r + \bar w e + d \bar r + d e$. South's is $\bar w \bar r - \bar w e - d \bar r + d e$. On subtracting, $\bar w \bar r$ and $de$ cancel, leaving $2 d \bar r + 2 e \bar w$. Since $2d = w^N - w^S$ and $2e = r^N - r^S$, the equality is proved, with nothing left over.
:::

With Olívia's numbers:

```python rodar
north = {"plain": (19, 20), "hard": (56, 80)}
south = {"plain": (72, 80), "hard": (12, 20)}


def summary(team):
    total = sum(n for _, n in team.values())
    rate = {t: c / n for t, (c, n) in team.items()}
    weight = {t: n / total for t, (_, n) in team.items()}
    return rate, weight


rate_n, weight_n = summary(north)
rate_s, weight_s = summary(south)
mix = repair = 0.0
for kind in north:
    mean_rate = (rate_n[kind] + rate_s[kind]) / 2
    mean_weight = (weight_n[kind] + weight_s[kind]) / 2
    mix += mean_rate * (weight_n[kind] - weight_s[kind])
    repair += mean_weight * (rate_n[kind] - rate_s[kind])

print(f"mix:    {100 * mix:+.1f} points")
print(f"repair: {100 * repair:+.1f} points")
print(f"total:  {100 * (mix + repair):+.1f} points")
```

North loses 16.5 points through the rota and recovers 7.5 through the repairing. The balance is the 9 that appeared on the sheet.

```svg alt="From South's total, 84%, the mix takes away 16.5 points and the repair gives back 7.5, down to North's total, 75%" legenda="Read from left to right. The pink column is what the rota did to the number. The green one is what the North team does better. The axis starts at 60%."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M20 250.0H384" stroke="#475569" stroke-width="2"/><rect x="26" y="77.2" width="66" height="172.8" rx="5" fill="#6aaeff"/><text x="59" y="67.19999999999999" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">84%</text><rect x="122" y="77.2" width="66" height="118.8" rx="5" fill="#f472b6"/><text x="155" y="216.0" font-size="16" text-anchor="middle" fill="#f472b6" font-weight="700">−16.5</text><rect x="218" y="142.0" width="66" height="54.0" rx="5" fill="#34d399"/><text x="251" y="132.0" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">+7.5</text><rect x="314" y="142.0" width="66" height="108.0" rx="5" fill="#facc15"/><text x="347" y="132.0" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">75%</text><path d="M92 77.2H122M188 196.0H218M284 142.0H314" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 4"/><text x="59" y="274" font-size="15" text-anchor="middle" fill="#e6edf3">South</text><text x="155" y="274" font-size="15" text-anchor="middle" fill="#e6edf3">mix</text><text x="251" y="274" font-size="15" text-anchor="middle" fill="#e6edf3">repair</text><text x="347" y="274" font-size="15" text-anchor="middle" fill="#e6edf3">North</text></svg>
```

Olívia now has two sentences instead of one. "The rota took 16.5 points from North" is about a decision made by management. "North gets 7.5 points more right on the same work" is about the teams. The first is settled with Rui and the calendar. The second becomes a curious question: what do you do differently?

::: limite Dividing is not explaining
The sum divides the difference, and does not say why. It also depends on the groups chosen: with "high and low roof" in place of "plain and hard", the parts change. And using the average of the weights is a convention. Other conventions give slightly different numbers, with a leftover interaction. Write beside the chart which one you used.
:::

## The same sum took another surname in economics
If you look for this division in an economics book, you may not find Kitagawa's name. There it is called **Oaxaca-Blinder**, after two 1973 articles that explained differences in pay. Ronald Oaxaca and Eva Sierminska went to check the family tie. The two economists did not know of each other's work, nor of hers. And Kitagawa's sum is a special case of theirs: the two coincide when the outcome is of the yes-or-no kind and the groups are categories [@oaxaca2025]. That is exactly the case of the roofs.

What the economists' version adds is the ability to take off many characteristics at once, including those that do not form groups, such as age. It replaces the table with a regression. The reasoning is still Olívia's: how much of the difference came from **who** is on each side, and how much from **how** each is treated.

A dissertation at the Federal University of Ceará shows the sum in use. Cássio Rodrigues compared the hourly pay of people living in rural Brazil in 2012 and in 2024, with data from PNAD Contínua, the national household survey. The difference, measured in logarithms, was 0.2547. Of that total, 0.1127, or 44%, came from composition: the 2024 workforce had a different profile, with more schooling. The other 0.1420, or 56%, came from what the market paid for each characteristic [@rodrigues2025, p. 54-55].

Turn that into a headline. "Rural pay rose by about 29%" is right, by our own conversion of the logarithm ($e^{0.2547} - 1$). But almost half of that is not a rise for any one person. It is different people, with more years of school, filling the jobs. Both halves are good news, and they call for different policies.

::: limite What is left over has no name
The piece that composition does not explain is usually called a price effect, performance or discrimination, depending on who is writing. The sum authorises none of the three names by itself. It measures what remained after taking off the characteristics **that were in the spreadsheet**. In Olívia's case, the 7.5 points of "repair" include the team's care and also the quality of the ladder, the time of the visits and everything nobody wrote down.
:::

## The comparison with last year arrives six months late
Comparing July with July takes care of the season. The price is hardly ever mentioned. The International Monetary Fund's manual on quarterly accounts warns that the annual comparison gives signals of events that are already past, and cites a calculation by Quenneville and Findley: it lags 5.5 months behind the comparison of one month with the previous one [@imf2017, p. 127].

The reason fits in a short proof. The twelve-month difference is the **sum** of the twelve monthly changes. In the month when business turns, eleven of the twelve parts still belong to the good times.

::: teorema With rise and fall at the same pace, year on year reports the turn only after six months
Suppose the level, with the season already removed, rises by $c$ a month until month $m$ and then falls by $c$ a month. With at least twelve months of rising before the turn, the difference from the same month a year earlier is positive until $m + 5$, zero at $m + 6$ and negative only from $m + 7$ on.
:::

::: demonstracao
In month $m + k$, with $0 \le k \le 12$, the twelve most recent changes include $k$ falls and $12 - k$ rises. The sum is $c\,(12 - k) - c\,k = c\,(12 - 2k)$. It is positive for $k < 6$, zero for $k = 6$ and negative for $k > 6$. The season does not appear because the two months compared share the same one.
:::

Here is an invented ice cream shop, where sales rise by 5 tubs a month until month 24 and then fall by 5 a month. On top of that there is a season:

```python rodar
season = [40, 35, 20, 5, -10, -25, -30, -25, -10, 5, 20, -25]


def level(month):
    return 500 + 5 * month if month <= 24 else 620 - 5 * (month - 24)


def sales(month):
    return level(month) + season[month % 12]


print("month  sales  against last month  against last year")
for month in range(22, 34):
    v = sales(month)
    short = v - sales(month - 1)
    long = v - sales(month - 12)
    print(f"{month:5d} {v:6d} {short:+19d} {long:+18d}")
```

The middle column jumps from side to side, because it measures the season. The one on the right is smooth and optimistic: +60 in the month of the turn, +50 a month later. It reaches zero only in month 30. For half a year, the owner receives a truthful report, with every number correct, that says "growing".

```svg alt="The level rises to a point and starts falling; the comparison with the year before crosses zero only six months later" legenda="Both lines share the same horizontal time. Between the red line and the green one, the business is already getting worse and the dashboard still shows growth."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="30" y="24" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">level, without the season</text><path d="M30.0 106.0L43.6 100.0L57.2 94.0L70.8 88.0L84.4 82.0L98.0 76.0L111.6 70.0L125.2 64.0L138.8 58.0L152.4 52.0L166.0 46.0L179.6 40.0L193.2 34.0L206.8 40.0L220.4 46.0L234.0 52.0L247.6 58.0L261.2 64.0L274.8 70.0L288.4 76.0L302.0 82.0L315.6 88.0L329.2 94.0L342.8 100.0L356.4 106.0" fill="none" stroke="#6aaeff" stroke-width="3"/><text x="30" y="166" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">year on year</text><path d="M30 224H372" stroke="#475569" stroke-width="2"/><path d="M30.0 188.0L43.6 188.0L57.2 188.0L70.8 188.0L84.4 188.0L98.0 188.0L111.6 188.0L125.2 188.0L138.8 188.0L152.4 188.0L166.0 188.0L179.6 188.0L193.2 188.0L206.8 194.0L220.4 200.0L234.0 206.0L247.6 212.0L261.2 218.0L274.8 224.0L288.4 230.0L302.0 236.0L315.6 242.0L329.2 248.0L342.8 254.0L356.4 260.0" fill="none" stroke="#facc15" stroke-width="3"/><path d="M193.2 40V276" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 5"/><path d="M274.8 130V276" stroke="#34d399" stroke-width="2" stroke-dasharray="5 5"/><circle cx="193.2" cy="34.0" r="6" fill="#fb8b8b"/><circle cx="274.8" cy="224" r="6" fill="#34d399"/><text x="193.2" y="294" font-size="15" text-anchor="middle" fill="#fb8b8b">turned</text><text x="288.79999999999995" y="294" font-size="15" text-anchor="middle" fill="#34d399">noticed</text></svg>
```

This does not condemn the annual comparison. It condemns using it **alone**. The way out is to remove the season and look at the level, with the reservation that the end of the series is the least reliable part of the adjustment: the same manual says that there it is hard to separate what is trend from what is irregular [@imf2017, p. 127]. Whoever wants speed accepts uncertainty. Whoever wants certainty accepts delay. Write in the report which of the two you chose.

## The last point on the chart is almost always wrong
There is an error that imitates a fall and has nothing to do with the business. The most recent data are incomplete.

Leonardo Bastos and colleagues, from Fiocruz and other institutions, describe the problem in the surveillance of dengue in Rio de Janeiro and of severe respiratory illness in Paraná. Days or weeks go by between a person falling ill and the case entering the system. Recent weeks look better than they are, exactly when the decision is urgent [@bastos2019, p. 1-3].

The problem has the shape of a **triangle**. Each row is a week in which things happened. Each column is how long the record took to arrive. The numbers are invented:

| Week | At once | 1 week later | 2 weeks later | Total |
|---|---|---|---|---|
| 1 | 60 | 30 | 10 | 100 |
| 2 | 63 | 31 | 11 | 105 |
| 3 | 61 | 32 | not yet | 93 so far |
| 4 | 60 | not yet | not yet | 60 so far |

Read the last column from top to bottom: 100, 105, 93, 60. It is a dramatic fall that never happened. The "at once" column tells another story: 60, 63, 61, 60. Nothing changed.

The simple repair is to divide by what has usually arrived by then. In the complete weeks, 60% arrived at once ($123/205$) and 90% within a week ($184/205$). Week 3 comes out close to $93/0.90 \approx 103$, and week 4 to $60/0.60 = 100$. Bastos and colleagues show that insurers use this same logic for claims not yet reported, and build a version that also states the uncertainty [@bastos2019, p. 4-5].

The problem exists wherever money is lent. In a thesis defended at the Federal University of São Carlos, João Flávio Silva treats the delay in reporting disease and the delay in loan defaults as the same problem: the outcome of a loan granted yesterday is known only months later. In the 2021 shock, according to the abstract, the method corrected the projected default rate from 12% to 15% eight months ahead of traditional models [@silva2026].

## Your share grows when the count of everyone else leaks
Incomplete data nearly always imitates a fall. In a proportion, it can imitate a win, and then nobody looks for the fault.

Olívia's company also takes emergency calls after heavy rain. The city publishes one bulletin per district with every call of the day. Rui puts the six bulletins into a spreadsheet and works out the company's share. The numbers are invented.

| | Last month | This month |
|---|---|---|
| The company's calls, from its own diary | 90 | 90 |
| The city's calls, from the bulletins | 600 | 450 |
| Share | 15% | 20% |

"We grew by five points," says Rui. He wants the number in the proposal that goes out on Thursday. Jonas looks at the city total and is puzzled: it rained as much as before. He opens the folder and finds four bulletins. Two districts did not publish. The company did the same work. What shrank was the world it compares itself with.

The numerator comes from one source and the denominator from another. When the second one fails, the share goes up. Statistical agencies know the mechanism. The European handbook says that, in systems fed by reports of events, a local institution that is late or does not report causes **undercoverage**, and that you can watch for it by counting the reports from each one [@ess2020, p. 101].

### Why good news gets through unsearched
Rui did not mean to mislead. He did a correct sum with a file that looked whole. He needs a good sentence for the proposal, and for months he has heard that his rota is the problem. Jonas has something to lose too: he was the one meant to download the bulletins, and speaking up now means saying he did not check.

Peter Ditto and David Lopez showed, in three experiments, that people examine information less strictly when it fits the conclusion they want, and need less of it to be convinced [@ditto1992]. We read the abstract. The judgements were about people and about a medical test, and not about spreadsheets. Carrying it over to a dashboard is our step, and it matches what one sees: a fall of five points would have set off a search the same day.

### Three ways out before Thursday
| Path | Gains | Loses |
|---|---|---|
| Publish 20% and correct it later | The strong sentence goes into the proposal | If somebody redoes the sum, the company loses more than five points |
| Publish nothing | No error | Rui arrives without a number, and learns not to show the next one |
| Publish the four complete districts, in both months, and say two are missing | A number that can be defended | A longer and less festive sentence |

Olívia chooses the third. Redone with only the four districts that are present, in both halves of the sum, the comparison is like with like again. And the bottom row of the board becomes permanent: "bulletins received: 4 of 6; days received: 30 of 30". This is the author's practice: **the coverage of the collection appears beside every proportion**, in the same size of type. The price is real. In some months coverage will take up the whole conversation, and the company will have no share to show.

Olívia's first sentence matters as well. "Jonas, you found this before the client did." If the conversation had opened with "who forgot the bulletins?", the next gap would be found by an outsider.

### Two screens for the same data
At 2 pm, Olívia's dashboard shows 22 repairs, against 40 on an ordinary day. "Down 45%", and the day still has four hours to go. The author's practice separates two uses. The **tracking dashboard** ends on the last complete day, because it exists to compare. The **work list** shows the present, because it exists to act: which visits are open and who needs help.

The tools already carry this distinction. Grafana, a dashboard program, offers "yesterday" and "today so far" as different periods [@grafanaperiodo]. Choosing between them falls to the person who designs the screen, and the second often gets in through carelessness. The cost of the separation shows on a bad day: whoever opens only the tracking dashboard learns of the problem the next morning. So Rui keeps the list, and Olívia keeps the dashboard.

::: exercicio The share that went up
A chain of language schools measures its part of the enrolments in the region. The total comes from a register that each school fills in. The share went from 12% to 16% in a month, with the same number of enrolments. Say what to check first, write the line that will sit beside the number, and the sentence for the colleague who has already prepared the announcement.
:::
::: solucao
With the same enrolments, the total fell to three quarters of what it was: $12/16 = 0.75$. Before talking about growth, count how many schools filled in the register each month. The line: "total from 24 of the 31 schools; last month, 31 of 31". To the colleague: "your text may be right. Seven schools have not filled it in yet. If the share is still larger among the 24 alone, I will sign it with you".

**Marking, from 0 to 5.** Sees that the total changed, and not the school (2). Checks coverage before looking for a cause (1). Compares the same set in both months (1). The sentence does not accuse, and says what would make the announcement hold (1).
:::

**One step up.** A principal asks where each half of a proportion comes from, and what happens to the result if one of the two fails. A director looks at the incentive: if only falls are investigated, the house is paying for optimistic errors. She asks for every rise outside the usual wobble to go through the same check.

## A whole meeting, read through the five questions
Put the pieces together in one case. The delivery cooperative Rota Viva is fictional, and the numbers are invented. On Tuesday, the dashboard wakes up red: **deliveries on time fell from 91% to 84%** in a week. The group chat already has a culprit, the new app.

**Has it all arrived?** Amara, who looks after the data, checks the load. Sunday's deliveries had not yet been confirmed, and a delivery without confirmation counts as late. Corrected, the value is 87%. Three points were recording. It cost four minutes.

**Is it the same measure?** The new app records the time at the door. The old one recorded it when the person got back to the motorbike, almost a minute later. So the new rule **favours** the number. Amara applies both to the same day and finds half a point. Under the old rule, the fall would be slightly larger. It is small, and now it is known.

**Is it the same season?** The previous week had a public holiday, with empty streets. Against the same week last year, also without a holiday, the reference would be 89%, not 91%.

**Did the mix change?** A new customer brought 300 deliveries in the hills, where the deadline has always been harder. In the centre, 91% on time, as before. In the hills, 71%, also as before. The hills' share went from 10% to 20%. The sum: $0.9 \times 91 + 0.1 \times 71 = 89$ before, and $0.8 \times 91 + 0.2 \times 71 = 87$ after. Two more points.

**Does it fit the wobble?** Add up: three from recording, two from the season, two from the mix. That makes the seven. What is left is the half point that the new rule was hiding. An ordinary week swings by two.

Nothing in this sum accuses the app or those who deliver. The crisis meeting becomes a commercial decision: the time promised in the hills was wrong in the contract. Whoever presents this does not say "it was nothing". They say: "the number fell for three reasons that are not the service, and one of them needs our signature by Friday".

Notice what would have happened in the reverse order. The team would have spent the week adjusting the app. The following week, with Sunday confirmed, the number would have risen. Everyone would have concluded that the adjustment worked.

::: experimento Find the age at which your data mature
For four weeks, take a copy of the same report every Monday. Compare how much the value for one fixed week changed from one copy to the next. When it stops changing, that is the age of maturity. On the dashboard, paint grey everything newer than that. Many teams have never taken this measurement, and every Monday they discuss a fall made of delay.
:::

# linhas
## When the mix can reverse a comparison, and when it cannot
Olívia's sheet had four lines of data and hid a condition. Not every mix can reverse a comparison. Knowing when it can spares you from opening twenty groups out of fear.

::: teorema Two locks against reversal
Suppose team A gets more right than team B on each of the two types of work. (1) If both have the **same mix**, A also wins on the total. (2) If A's **worst** group does at least as well as B's **best** group, A does not lose on the total with any mix.
:::

::: demonstracao
Each team's total is a weighted average of its rates, with weights that add up to 1.

(1) With the same weights $w_1$ and $w_2$, the difference between the totals is $w_1(a_1 - b_1) + w_2(a_2 - b_2)$. Both brackets are positive and the weights are not negative, with at least one positive. The sum is positive.

(2) A weighted average is never below the smallest of the values nor above the largest. A's total is at least $\min(a_1, a_2)$, and B's is at most $\max(b_1, b_2)$. If $\min(a_1,a_2) \ge \max(b_1,b_2)$, A's total is not below B's.
:::

Check the case. North gets 95% and 70% right; South, 90% and 60%. North's worst, 70, is below South's best, 90. The second lock is open, and the very different rota opens the first. Reversal was possible, and it happened.

The everyday use: before opening by a group, ask whether **the rate changes a lot** between the groups in that split and whether **the mix is different** between the sides being compared. If either is missing, the split explains nothing. If morning and afternoon visits do equally well, opening by shift is a waste of time, however uneven the shift rota may be.

## The direction of the arrow decides, and the table does not know it
Here comes the hardest question in the subject. Opening by type of roof was right. Would it be right to open by anything at all?

Dennis Lindley and Melvin Novick showed something uncomfortable in 1981: **the same numbers** may call for the total in one story and for the groups in another. Nothing in the four lines says which. The missing information is outside the table. Pearl reconstructs that argument and gives it a criterion: the answer depends on how the data came about, and a drawing of arrows lets you record it [@pearl2014, p. 2-3].

```svg alt="Three arrow drawings: roof type points to team and success; team points to time, which points to success; team and success both point to complaint" legenda="Follow the arrows from the coloured box. Their direction, not the table, decides whether you open the number up by that box."
<svg viewBox="0 0 400 366" font-family="system-ui"><rect width="400" height="366" fill="#0f1419"/><text x="200" y="116" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">came before: split</text><rect x="16.0" y="58" width="92" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="62" y="81" font-size="15" text-anchor="middle" fill="#e6edf3">team</text><rect x="292.0" y="58" width="92" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="338" y="81" font-size="15" text-anchor="middle" fill="#e6edf3">success</text><path d="M108 76L281.0 76.0" stroke="#94a3b8" stroke-width="2.5"/><path d="M292 76L281.0 82.0L281.0 70.0z" fill="#94a3b8"/><rect x="125.0" y="10" width="150" height="36" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="33" font-size="15" text-anchor="middle" fill="#e6edf3">roof type</text><path d="M140 46L96.7 55.6" stroke="#34d399" stroke-width="2.5"/><path d="M86 58L95.4 49.8L98.0 61.5z" fill="#34d399"/><path d="M260 46L303.3 55.6" stroke="#34d399" stroke-width="2.5"/><path d="M314 58L302.0 61.5L304.6 49.8z" fill="#34d399"/><text x="200" y="238" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">in between: do not split</text><rect x="16.0" y="156" width="92" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="62" y="179" font-size="15" text-anchor="middle" fill="#e6edf3">team</text><rect x="292.0" y="156" width="92" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="338" y="179" font-size="15" text-anchor="middle" fill="#e6edf3">success</text><rect x="132.0" y="156" width="136" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="179" font-size="15" text-anchor="middle" fill="#e6edf3">time on visit</text><path d="M108 174L121.0 174.0" stroke="#facc15" stroke-width="2.5"/><path d="M132 174L121.0 180.0L121.0 168.0z" fill="#facc15"/><path d="M268 174L281.0 174.0" stroke="#facc15" stroke-width="2.5"/><path d="M292 174L281.0 180.0L281.0 168.0z" fill="#facc15"/><path d="M14 124H386" stroke="#334155" stroke-width="1.5"/><text x="200" y="360" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">came after: do not filter</text><rect x="16.0" y="302" width="92" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="62" y="325" font-size="15" text-anchor="middle" fill="#e6edf3">team</text><rect x="292.0" y="302" width="92" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="338" y="325" font-size="15" text-anchor="middle" fill="#e6edf3">success</text><path d="M108 320L281.0 320.0" stroke="#94a3b8" stroke-width="2.5"/><path d="M292 320L281.0 326.0L281.0 314.0z" fill="#94a3b8"/><rect x="125.0" y="254" width="150" height="36" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="277" font-size="15" text-anchor="middle" fill="#e6edf3">complaint</text><path d="M86 302L129.3 292.4" stroke="#fb8b8b" stroke-width="2.5"/><path d="M140 290L130.6 298.2L128.0 286.5z" fill="#fb8b8b"/><path d="M314 302L270.7 292.4" stroke="#fb8b8b" stroke-width="2.5"/><path d="M260 290L272.0 286.5L269.4 298.2z" fill="#fb8b8b"/><path d="M14 246H386" stroke="#334155" stroke-width="1.5"/></svg>
```

**The arrow leaves the group.** The type of roof existed before the visit. It influenced which team was sent **and** it influences success. It is a common cause, and it contaminates the comparison. Split.

**The group is in the middle of the path.** Suppose North gets more right **because** it spends longer on each roof. If you compare only visits of the same length, its advantage disappears. The sum has erased precisely what it does well. Time is part of the effect. Do not split, unless the question is "by which path?".

**The arrows reach the group.** Imagine looking only at the visits that became a complaint. People complain when they are left with a leak, and they complain more when they were treated in a hurry. Filtering by complaint mixes the two causes and may manufacture a relationship where there was none. Pearl records this phenomenon under the name of Joseph Berkson [@pearl2014, p. 7]. Do not filter.

::: definicao Cida's question
Before opening a number by a group, complete the sentence: "this group was already settled **before** the team acted, and it influenced where the work went". If the sentence is true, open. If the group came about **during** or **after** the action, leave the total and treat the group as another question.
:::

The sentence covers most cases at work, not all. There are stories in which neither the total nor the groups give the answer, because a variable is missing that nobody recorded [@pearl2014, p. 7]. And Pearl shows that sequences can be built in which opening by one variable reverses the sign, opening by another reverses it back, and so on [@pearl2014, p. 8]. The moral: "I opened by everything" is no guarantee. It is a list of decisions somebody made, whether they noticed or not.

## Reading the same season takes a calendar, not a month
"Against the same month last year" seems settled. Look at February in Brazil, where Carnival closes much of the country. In 2025, Carnival Tuesday fell on 4 March. In 2026, on 17 February. Anyone comparing February with February compares a month without Carnival with a month that has it. The café on the beach will have grown, and the office will have shrunk, with nothing changed in either.

IBGE deals with this methodically. When adjusting its retail series, it removes the effects of Carnival, Corpus Christi and Easter, and of the number of each day of the week, **before** estimating the season [@ibge2022, p. 6]. A month with five Saturdays does not sell like one with four.

You do not need IBGE's software to begin. You need four lines written beside the number:

| What to check | Why |
|---|---|
| How many working days and how many Saturdays | The size of the month changes |
| Holidays that move | Carnival, Easter and Corpus Christi change month |
| Dates of payday and campaigns | A promotion moved by a week changes month |
| What was odd **in the previous year** | Last year's strike becomes this year's "growth" |

The fourth line is the most forgotten. Every annual comparison has two sides, and the surprise may lie on the old one. The IMF manual also points out that the seasonal pattern itself changes, because of climate, rules or habit [@imf2017, p. 128].

## Adding or multiplying the season changes the reading
Saying "July sells 200 more" and saying "July sells 40% more" are different models. In the first, the season is a fixed step. In the second, it grows with the business. IBGE describes both: the additive decomposition, $Y = T + S + I$, and the multiplicative one, $Y = T \times S \times I$, in which the size of the swing follows the trend [@ibge2022, p. 5]. $T$ is the trend; $S$, the season; $I$, what is left over.

Choosing wrongly creates ghosts. An ice cream shop that has doubled in size and always takes off the same 200 July tubs will see, in summer, an excess it will call success and, in winter, a hole it will call crisis. The test is visual: if the waves on the chart get taller as the line rises, multiply.

## Per cent of what
Three confusions over percentages turn up every week, and none depends on statistics.

**Points and per cent.** From 84% to 75% is 9 **points**. Relative to the 84, it is almost 11 **per cent** less. Both sentences are right, and the second is more alarming. Whoever writes chooses the alarm. Always give both values and let the reader divide.

**Falling and coming back is not coming back.** A shop loses 20% one month and gains 20% the next. It stands at $0.8 \times 1.2 = 0.96$ of where it began. To recover from a fall of 20%, it needs 25%. In general, going up and down by the same fraction $x$ leads to $1 - x^2$, always below the starting point. A report that adds monthly changes, "−20 and +20, that makes zero", hides a loss.

**The average of percentages is not the percentage.** One branch converted 1 visit in 2, or 50%. Another converted 90 in 1,000, or 9%. The average of the two rates is 29.5%. The company's rate is $91/1002 \approx 9.1\%$. The first sum gives the same weight to two people and to a thousand. It is the commonest mistake in spreadsheets that receive a ready-made column of rates, and the prevention is one you already know: carry numerator and denominator to the end, and divide only once.

There are occasions when the plain average of rates is the right choice. If the question is "how is a typical branch doing?", each branch counts as one. If it is "how is a typical customer doing?", each customer counts as one. Both are good questions. The number has to say which of them it answers.

## Smoothing the chart trades speed for calm
The moving average is the household remedy for wobble. Instead of the week's value, you show the average of the last four. The line grows tame and so does the meeting. The price is a delay that can be calculated.

::: teorema The average of the last $k$ weeks lags by $(k-1)/2$ weeks
If the level grows in a straight line, $L_t = a + bt$, the average of the values from $t-k+1$ to $t$ equals the level at $t - (k-1)/2$.
:::

::: demonstracao
The average of $a + b(t-j)$ for $j = 0, 1, \dots, k-1$ is $a + bt - b\,\frac{0 + 1 + \dots + (k-1)}{k}$. The sum $0 + 1 + \dots + (k-1)$ is $k(k-1)/2$. So the average is $a + b\left(t - \frac{k-1}{2}\right)$, which is the level at that earlier moment.
:::

A four-week average shows what was happening a week and a half ago. A twelve-month one, five and a half months ago. Do you recognise the number? It is the same 5.5 as in the IMF manual. The comparison with last year and the twelve-month average are relatives, and pay the same price.

With noise, the trade is worth it: the average of $k$ independent values swings $\sqrt{k}$ times less. Four weeks cut the wobble in half. But do not call the smooth line "the trend" without saying what date it refers to. And do not assess a change made on Monday with a chart that, by construction, looks at the weeks before it.

## How much Jonas's difference is worth
At minute 8, Olívia said that 20 visits were too few. How few is too few? On hard roofs, North got 56 right in 80 and South, 12 in 20. The difference is 10 points. The typical error of that difference is

$$ \sqrt{\frac{0.7 \times 0.3}{80} + \frac{0.6 \times 0.4}{20}} \approx 0.121 $$

A rough 95% range runs from 14 points **against** North to 34 **in its favour**. The data fit a North that is much better and fit a South that is slightly better. Olívia was right not to make a villain of Jonas, and would be wrong to make a heroine of North.

Now the surprising part. In the decision from the first pass, sharing half and half would give 50 hard roofs to each team. Would that be enough? The range would have 19 points on each side. Almost anything would still fit. To see, with reasonable confidence, a real difference of 10 points at this level of success, the usual sum asks for close to **350 hard visits per team**. That is seven months of roofs.

What is to be done with this? Giving up on learning is not the answer. There are three honest ways out:

1. **Decide without certainty, and say so.** Changing the rota is cheap and reversible. It does not require proof.
2. **Measure something more informative.** "Right or wrong" throws information away. Minutes until dry, number of tiles replaced or days until it drips again say more per visit.
3. **Ask.** An afternoon with both teams on the same roof teaches more about how to repair than seven months of percentages.

## Acting before you are sure is also a sum
The first way out, deciding without certainty, sounds like an invitation to rush. It has a rule. Suppose you give probability $q$ to the fall being real. Acting costs $C$, whether it is real or not. Not acting in the face of a real fall costs $D$. It is worth acting when

$$ q\,D > C, \quad \text{that is, when } q > \frac{C}{D} $$

Changing Rui's calendar costs a phone call. If leaving the wrong rota costs four homes with a leak, the ratio is tiny, and a suspicion of 10% already justifies the change. Dismissing someone costs a great deal, in money and in injustice, and can hardly be undone. There, a suspicion of 80% is still too little.

The mistake meetings make is to use **the same** yardstick for both: demanding proof for the phone call and settling for a chart for the dismissal. The table changes the conversation.

| Decision | Can it be undone? | How much evidence to ask for |
|---|---|---|
| Looking at ten cases | Yes | An odd colour on the dashboard |
| Changing the rota for a month | Yes | The five questions answered |
| Hiring or buying | In part | New data, gathered after the suspicion |
| Punishing, dismissing, closing | No | All of that, plus the account of those affected |

The right-hand column is this lesson's suggestion. The cost of repeated false alarms, when the decision comes up every week, is dealt with in [aula:controle].

::: limite The sum is an approximation
The range assumes independent visits and uses a formula that is crude with few cases. With 20 visits, better methods give slightly different numbers. The conclusion, a range too wide to choose a winner, does not change. The figure of 350 uses 5% of false alarms and an 80% chance of seeing the difference, which are custom and not law.
:::

# quebre
## Average pay rose while people were losing their jobs
The most instructive real case we found is Brazilian and fits on a single IBGE page. In 2020, the first year of the pandemic, the average earnings of those in work **rose** by 4.7% on 2019, after inflation. A possible headline: "Brazilians earn more". On the same page, the number of people in work fell by 7.9%, and total earnings, the sum of what everyone received, fell by 3.6% [@ibge2021, p. 7].

Check the sum: $1.047 \times 0.921 \approx 0.964$. The average rose, the number of people plunged, and the cake shrank. All three numbers are true. Only one of them sounds good.

How does an average rise in a crisis? One strong explanation is the mix: if those who lost their jobs earned less, the average of those who **stayed** goes up with nobody getting a rise. The IBGE page we read does not do that split, and so we treat the explanation as a hypothesis for Brazil. For the United States, it has been measured.

Economists at the Federal Reserve Bank of San Francisco saw median weekly pay grow by 10.4% in a year, in the second quarter of 2020. They repeated the sum with only those employed for the whole year. Growth came out almost 8 points lower. Half of those leaving employment came from the lowest quarter of pay. They call the official number an **illusion of growth** and tell the story of a restaurant: the owner earns 75,000 dollars, two servers earn 27,000 each, the average is 43,000. The servers are laid off. The average leaps to 75,000 [@frbsf2020].

The lesson goes beyond pay. **Every average of survivors improves when the fragile leave.** Customer satisfaction rises when the dissatisfied cancel. The class average rises when students drop out. Average length of service grows when hiring stops. Beside any average, put the **count** of those inside it. If the average rose and the count fell, find out who left before you celebrate.

## Two official sources, two different countries
The 2020 employment figures bring a second lesson, about the first two questions on the list. Brazil follows formal employment through two sources: a register that companies fill in, Caged, and a household survey, PNAD Contínua. From 2012 to 2018 they moved together, with a correlation of 0.91 [@corseuil2022, p. 584].

In the second quarter of 2020, the register showed a fall of less than 1.5 million formal jobs. The survey showed close to 3 million [@corseuil2022, p. 586]. Which country was the real one?

Both rulers had changed in the same year. The register moved to a new system in January. Marcelo Manzano and Arthur Welle, of Unicamp, point out that it began to include temporary contracts, which makes it unsuitable to compare 2020 with earlier years, and that companies that closed may not have reported their dismissals [@manzano2021, p. 2-3]. **Definition** and **recording**, side by side.

The survey, for its part, replaced visits with phone calls in March. Many interviews were lost, and of a specific kind: households due to enter for the first time, with no phone number on file. Carlos Henrique Corseuil and Felipe Russo, in a study published by Ipea, Brazil's institute for applied economic research, estimate that this loss changed the make-up of the sample and made something close to 1.5 million formal jobs vanish from the count in the quarter, a figure they ask us to treat as an approximation [@corseuil2022, p. 596]. The **mix** was inside the thermometer.

And the specialists disagreed about the sign. Manzano and Welle mention studies in which the same loss of interviews would have **inflated** formal employment in the survey [@manzano2021, p. 4]. Corseuil and Russo conclude the opposite. These are analyses made months apart, each with its own methods, on the same official data.

This also casts a shadow on our first case, because the 2020 average earnings came from the same survey. We are not withdrawing it: the direction makes sense, and the sum closes. But whoever quotes it should quote the telephone too.

For your own work, one cheap habit remains. When an important measure changes system, **keep both running for a few months** and publish the difference. Without that, the change of ruler and the change in the world stay stuck together for ever.

## Three parts that grow do not add up to a fall
The next case deals with deaths and with racism, and calls for care. A 2021 article, in a publication on public security, presents as Simpson's paradox the following data from the state of Mato Grosso do Sul: between the late 1990s and 2016-2019, deaths by assault grew by 51.9% among white people, 217.2% among mixed-race people and 163.4% among black people, while the **total** fell by 12.9% [@kahn2021].

Stop at the arithmetic. These are counts, not rates. Counts add up.

::: teorema A count does not reverse
If a total is the sum of the counts of all its groups and the count of each group increased, the total increased.
:::

::: demonstracao
The change in the total is the sum of the changes in the groups. A sum of positive numbers is positive.
:::

Simpson's reversal needs **averages or proportions**, in which the weights can change. With counts, it is impossible. If the total fell and three groups grew, then some part of the total lies **outside** those three groups, and it fell a great deal. The text does not say which. Our hypothesis, to be checked in the raw records: entries with no race stated, which would have fallen as forms were filled in better. If so, part of the "growth" in each group is people who used to die without anyone writing down their colour. A change in **definition and recording**, the second question on our list, read as a change in the world.

A rule remains that will serve you tomorrow: **add up the parts**. If they do not match the total, a group is missing, and the missing group is usually the news.

The same article later does a genuine analysis of composition. The share of the country's homicides that takes place in the states with the highest proportion of black and mixed-race people went from 13% to 41.3%. The author argues that part of the rise in deaths of black and mixed-race people follows that geographical shift. He acknowledges that, within each state, growth was generally greater among them, and that structural racism lies behind who lives where [@kahn2021].

Notice what "taking off the state" does to the question. If we want to know whether the police of one place treat people differently, comparing within the state helps. If we want to know why black people die more in Brazil, where they live is **part of the answer**, and taking it off hides what we were looking for. The sum is identical. The question decides whether it is fair.

## Every group improves, and nobody improved
Counts do not reverse. Averages do something even stranger: they can rise **in every group** while the total stands still and nothing changes in the world. It is the opposite of Olívia's case, and those who trust in opening by group fall for it readily.

Go back to the South team: 72 right in 80 plain roofs, 12 in 20 hard ones. Suppose someone rewrites the definition of "hard", and 20 roofs of medium slope, with 15 good repairs, change lists. No visit is redone.

| | Before | After the new definition |
|---|---|---|
| Plain | 72 in 80: 90% | 57 in 60: **95%** |
| Hard | 12 in 20: 60% | 27 in 40: **67.5%** |
| Total | 84 in 100 | 84 in 100 |

Both groups improved. The report by type, the same one that rescued North, now announces progress that did not take place.

::: teorema Moving those in the middle to the other group lifts both sides
Let A be a group with a higher average than group B. If a part of A, with an average below A's and above B's, moves to B, both averages rise and the total does not change.
:::

::: demonstracao
Taking from A a part that is below A's average leaves A with a higher average. Adding to B a part that is above B's average raises B's average. The sum of the results and the overall count are the same, because nobody came in or went out, and so the total does not change.
:::

Medicine knows the phenomenon well and calls it **Will Rogers**. Alvan Feinstein and colleagues compared people with lung cancer treated in 1977 with others treated between 1953 and 1964. Six-month survival was higher in every stage of the disease. But the new scans were finding metastases that had been invisible before, and sending those people to a worse stage. They were worse off than their old neighbours and better off than their new ones. Classified by symptoms, which the scan does not alter, the two groups had similar survival [@feinstein1985].

Peter Albertsen and colleagues did the cleanest test we found. They took the slides of 1,858 men diagnosed with prostate cancer between 1990 and 1992, in the state of Connecticut, and asked a pathologist to read them again a decade later, without seeing the original score. The average severity score rose from 5.95 to 6.8. They were the same people, with the same outcomes. Even so, mortality adjusted for the score looked 28% lower, and the apparent improvement held for every band [@albertsen2005]. We read both studies in abstract.

At work, reclassification happens every week and is seldom announced. The middling customer who moves to the small business portfolio. The call that stops being "critical". The student who changes class. The defence is the second question on the list, with a supplement: **when every group improves together, look at the total and at the count of each group**. If the total stood still and the counts changed, someone moved the border.

## Berkeley did not prove there was no discrimination
The example from the first pass deserves the same reading. In 1973, the overall admission rate for women at Berkeley was lower, and by department the difference almost vanished. Many people sum it up like this: "there was no discrimination, it was Simpson".

The study authorises less than that. The Stanford encyclopaedia summarises the finding: the overall rate **does not show** that any department discriminated. And it discusses the deeper problem, that of defining discrimination by a direct path when part of the effect passes through other things [@sprenger2025]. Why did women apply more to the departments that were hard to enter? What support had they had at school? Why did those particular departments have so few places? Splitting by department answers for the selection panel, and is silent about the rest of the path.

Cida's test helps, and also shows its own limit. The choice of department came **before** the panel's decision: split, if the question is about the panel. The same choice came **after** a lifetime of encouragement or its absence: do not split, if the question is about the life.

## Age in the middle of the path
In March 2020, the fatality rate of Covid-19 seemed higher in Italy than in China. Julius von Kügelgen, Luigi Gresele and Bernhard Schölkopf opened it up by age. In **every** band, Italy had the lower fatality. Among the Italian cases recorded, there were many more older people [@kugelgen2021, p. 1].

Which number holds? They exchange the question for more precise ones [@kugelgen2021, p. 4], and three are useful here. Do you want to know what happens to someone who moves country, at the age they are? Use the bands. Do you want to know how the country is doing overall, with the population it has? Use the total. Do you want to know how much of the difference passes through age? Divide it. Following the months after that, they found another surprise: around the middle of March, the part that did **not** pass through age changed sign, at the time when the collapse of Italian hospitals was reported [@kugelgen2021, p. 1].

A reading made in the first week of March would have been right and would have expired within a fortnight. Dividing once does not excuse you from dividing again.

::: limite What was being counted
The fatality rate divides deaths by **confirmed** cases. Whoever tested only seriously ill people manufactured high fatality. The mix of ages also measures who was tested. The first question on the list, whether the data had fully arrived, was still open while the world argued about the fourth.
:::

Brazilian research reached something similar with decades in place of weeks. Raphael Guimarães and Flávia Andrade studied the censuses of 1991 to 2010 by state. With all three censuses on one chart, birth and death rates rise together. Within each census, the relationship appears reversed [@guimaraes2021]. The year was the fruit in the basket.

Opening it up by income, poverty and inequality as well, the result depends on the date. In 1991 the correlation changed sign within the groups, and with statistical significance. In 2000 it changed sign without it. In 2010 the groups were already moving in the same direction as the whole [@guimaraes2021]. The units are few, the states and the Federal District, and several of the relationships did not pass the test. The message for those who read dashboards is modest and useful: the sum of the mix has an expiry date.

## Seasonal adjustment breaks too
Methods that remove the season learn from the past. When the past stops holding, they go wrong with elegance. If shops closed in April 2020, the program may conclude that April is a weak month **by nature** and "correct" later Aprils upwards. That is why these methods set extraordinary events aside before estimating the season. IBGE describes that step in its own method [@ibge2022, p. 6], and the IMF lists types of odd point, from an isolated month to a permanent change of level [@imf2017].

There is human judgement in this. Deciding that a month was "extraordinary" changes all the others. An adjusted series is not the clean data. It is the data plus an opinion, and the opinion ought to be written down.

Another consequence catches people unprepared: adjusted series **change backwards**. Each new month remakes the estimate of the season, and March's growth, published in April, may be another figure in August, through nobody's error. Keep the version that served each decision.

## Those who receive the number seldom see the chance
Kelly Schmidtke and colleagues examined 1,488 charts taken to the board meetings of 30 organisations in England's public health service. Only 88, or 6%, showed the role of chance, with a band or an error bar [@schmidtke2016]. These are hospitals, with statisticians in the building. The explanation cannot be a lack of technique. [aula:controle] discusses what is known about using these bands and where they fail.

One reading from this lesson: the band gets in the way of the story. A board that meets for two hours expects news, and "nothing changed" does not sound like news. Whoever prepares the report soon learns what gets people talking. Chance is taken off the chart out of courtesy.

## Opening too much is as dangerous as opening too little
Those who discover the paradox spend a month opening everything. By region, shift, product, age, channel. Each cut produces smaller groups, and a small group swings more. With 200 visits and five cuts of two options, there are 32 cells, with six visits on average. One of them will have 100% right. Someone will ask to copy what it does.

It is the problem of the twenty charts in different clothes. Three cheap protections:

- **Choose the cuts before you look.** Two or three, with Cida's sentence written for each.
- **Always show the count.** A rate without a count does not go on the slide.
- **Separate discovering from confirming.** What appeared in today's cut becomes a question for next month.

And beware of the convenient cut. Faced with a bad total, there is always a split in which some piece improved. "Leaving out the three bad branches, we grew" is a true sentence about a company that does not exist.

## The number nobody wants to open
Sometimes the mix is known and left out. The team that got the light cases knows it. So does the manager who handed them out. The total favours both, and the disadvantaged team complains alone, looking like someone who cannot accept losing.

Cida could speak because Olívia stopped writing. In another room, "who took the church roof?" would have sounded like an excuse. On hearing someone say "but our cases are harder", treat the sentence as a **testable hypothesis**, and ask for the data on the mix in the same minute. It may be an excuse. The sum settles that in an afternoon, without anyone needing to be brave.

# agora
## Exercises, from triage to proof

::: exercicio 1. At which step does the question stop?
For each sentence, say which of the five questions you would ask first and what data you would request. (a) "Yesterday's sales fell by 30%." (b) "Since we changed the system, urgent calls have doubled." (c) "March was better than February at the florist's." (d) "The average customer score rose after the price increase." (e) "Delivery time went from 41 to 42 minutes."
:::

::: solucao
(a) **Has all the data arrived?** Ask for the time of the last load and how much "yesterday" usually grows in the following days. (b) **Is it the same measure?** The new system may have an "urgent" field ticked by default. Ask for the old rule and the new one, applied to the same month. (c) **Is it the same season?** Mother's Day in Britain usually falls in March. Compare with last March, and check the date. (d) **Did the mix change?** Those who found it dear may have left. Ask for the number of customers and the score of those who stayed in both periods. (e) **Does it fit the wobble?** Ask for the weekly series and the usual variation.

Item (d) is the San Francisco restaurant in different clothes: the average improves because the dissatisfied no longer count.
:::

::: exercicio 2. The division done by hand
A shop converts visits into sales. In March, on computers: 1,000 visits and 50 sales; on phones: 1,000 visits and 20 sales. In April, on computers: 500 visits and 26 sales; on phones: 3,000 visits and 63 sales. (a) What happened to the overall rate? (b) And in each channel? (c) Divide the change between mix and performance.
:::

::: solucao
(a) March: $70/2000 = 3.5\%$. April: $89/3500 \approx 2.54\%$. It fell by almost 1 point. (b) Computers: from 5.0% to 5.2%. Phones: from 2.0% to 2.1%. Both **rose**.

(c) Weights in March: 0.5 and 0.5. In April: $500/3500 \approx 0.143$ and $0.857$. Mix: the average rate for computers, 5.1%, times $(0.143 - 0.5)$, plus that for phones, 2.05%, times $(0.857 - 0.5)$. That gives $-1.821 + 0.732 \approx -1.09$ points. Performance: average weight $0.321 \times 0.2 + 0.679 \times 0.1 \approx +0.13$ points. Sum: $-0.96$, equal to the fall.

Sales went from 70 to 89. The "fall in conversion" is the portrait of fifteen hundred extra visits. Anyone who cut the phone campaign to "recover the rate" would recover the rate and lose sales.
:::

::: exercicio 3. February against February
A stationery shop in an office district in Brazil sold 200,000 reais in February 2025 and 184,000 in February 2026. The owner speaks of a crisis. You know that Carnival fell on 4 March in 2025 and on 17 February in 2026, and that both months have 20 days from Monday to Friday. Suppose the Monday, the Tuesday and the Wednesday morning of Carnival bring no sales, which takes away 2.5 days. Redo the reading.
:::

::: solucao
Per effective working day: in 2025, $200/20 = 10$ thousand. In 2026, $184/17.5 \approx 10.5$ thousand. Per day open, sales **rose** by 5%.

Two reservations. Some purchases may have been brought forward or put off to neighbouring days, and dividing by day ignores that. Another way, plainer and better, is to compare **February and March added together** in both years: Carnival is inside both blocks, and the problem goes away. It requires waiting for March.
:::

::: exercicio 4. The month that has not finished arriving
Today is 1 September. The dashboard shows cancelled orders: May 200, June 198, July 170, August 90. A cancellation is entered in the month of the **purchase**. Historically, 45% of cancellations arrive by the end of the month itself and 85% by the end of the next month. (a) Estimate July and August. (b) The director wants to announce that "cancellations have fallen by half". Answer in two sentences.
:::

::: solucao
(a) July is at the end of the next month: $170/0.85 = 200$. August is at the end of its own month: $90/0.45 = 200$.

(b) "August cancellations are still arriving; at the usual pace, they should end close to 200, as in earlier months. We can confirm in October." Note that the second sentence carries a date. Without it, the answer sounds unhelpful.

The estimate assumes that the pace of arrival has not changed. Bastos and colleagues point out that the delay may shrink or grow precisely in periods of pressure. If the shop made cancelling simpler in August, the old fractions no longer hold.
:::

::: exercicio 5. To split or not to split?
The question is: "does the new training make the sales team sell more?". Say whether you would open by each variable, and why. (a) Years of service before the training. (b) Number of calls made after the training. (c) Having been promoted at the end of the year. (d) The region where the person works, knowing that the training began in the South.
:::

::: solucao
(a) **Yes.** It comes before, and may have influenced who was trained and how much is sold. (b) **No.** If the training works by making people call more, comparing those who called equally often erases the effect. (c) **No.** Promotion may be a consequence of selling well and of having the course on your record. Looking only at those promoted creates an artificial relationship between the two causes. (d) **Yes.** The region was settled beforehand and determined who received the training.

One detail about (d): if **all** of the South was trained and nobody else, opening by region does not help, because within each region there is nobody to compare with. The right variable may be impossible to use.
:::

::: exercicio 6. Proof
Prove that, with two groups, if team A is better than B in both and still loses on the total, then the mixes are different **and** there is a group of A that does worse than a group of B. Say why this is useful to someone who is not going to prove anything.
:::

::: solucao
Take the contrapositive of the two locks in "Line by line". If the mixes were equal, the first lock would give the win to A. Since A loses, they are different. If A's worst group did at least as well as B's best, the second lock would stop A from losing. Since A loses, there is a group of A below a group of B, and it can only be the **other** type of work, because on the same type A wins.

It is useful like this: on seeing a reversal, you already know there is some work on which even the better team does badly compared with the worse one on other work. There is a "church roof". Look for it, and find out who gets it.
:::

::: exercicio 7. The portfolio that improved by decree
A fictional bank divides customers into two portfolios. Premier has 400 customers and an average satisfaction of 8.2. Essential has 600 and an average of 6.5. In July, 100 Premier customers, with an average of 7.0, move to Essential. Nobody changes their mind. (a) Work out the three averages after the change. (b) The director of each portfolio asks for a bonus. What do you show them? (c) Which group, moved instead of that one, would make both averages **fall**?
:::

::: solucao
(a) Premier: $(400 \times 8.2 - 100 \times 7.0)/300 = 2580/300 = 8.6$. Essential: $(600 \times 6.5 + 100 \times 7.0)/700 = 4600/700 \approx 6.57$. Total, before and after: $(3280 + 3900)/1000 = 7.18$.

(b) The line for the total, standing still, and the counts, which went from 400 and 600 to 300 and 700. Then a fair average: the satisfaction of the **same people** in both months, whichever portfolio they are in today.

(c) For both to fall, the part moved has to worsen both sides. From Essential to Premier, the same kind of customer will do: above 6.5 and below 8.2. Essential loses people above its average, and Premier gains people below its own. Whoever inherits that decision starts the year with a "performance problem" that is a border problem.
:::

## A qualifying case: the school that fell in the league table
::: exercicio 8. Two pages for the secretary
The town of Vila Aurora, which is fictional, has two schools in the same neighbourhood. The secretary for education received the data below and wants to replace the head of Ipê School. The numbers are invented.

| | Ipê, last year | Ipê, this year | Jacarandá, this year |
|---|---|---|---|
| Students who sat the test | 120 | 180 | 118 |
| Enrolled in the year group | 150 | 190 | 160 |
| Overall average | 6.2 | 5.8 | 6.3 |
| Average of those at the school for over a year | 6.3 | 6.6 | 6.4 |
| Average of newcomers | 5.5 | 4.9 | 5.3 |
| Newcomers who sat the test | 15 | 85 | 12 |

Further facts. A nearby school closed in January, and Ipê received almost all of its students. The head of Ipê says "the test is unfair". The head of Jacarandá received an award. The local newspaper published the league table. This year's test had new reading questions.

Write the answer. Deal with: (1) what the fall from 6.2 to 5.8 means; (2) what can be said about Jacarandá; (3) what is still unknown; (4) what you recommend, with its price and a condition for review.
:::

::: solucao One defensible answer, with comments
**(1) The fall is one of mix.** Check: $(95 \times 6.6 + 85 \times 4.9)/180 \approx 5.80$. Last year, $(105 \times 6.3 + 15 \times 5.5)/120 = 6.20$. Those already at the school **improved** from 6.3 to 6.6. Newcomers went from 15 to 85. Dividing it: the change of composition takes away about 0.43 points, and performance gives back about 0.03, because the gain among the established students makes up, by a narrow margin, for the newcomers' lower score.

Take care with the word mix. The 85 are children who lost their school in January. Taking them off is fair for judging the head and would be cruel as policy: the score of 4.9 is the most important news in the table.

**(2) Jacarandá deserves a question before the award.** The test was sat by 118 of 160, 74%. At Ipê, 180 of 190, 95%. Who was missing? If it was those with the lowest scores, the average rises with nobody learning anything. This accuses nobody. Illness, transport and work also keep students out of the classroom. But 6.3 with 74% present and 5.8 with 95% are not comparable. The pressure that can lead to this is in [aula:goodhart].

**(3) What is missing.** The test changed, so no comparison between years is safe without knowing whether the new questions are harder. The average for the whole network in both years would help: if everyone fell, the ruler changed. Also missing is the score the 85 had **before** they arrived. If it was 4.5, Ipê did remarkable work in a year.

**(4) Recommendation.** Do not replace the head. Always publish the averages with three numbers beside them: attendance, newcomers and the average of those who stayed. Send Ipê, as early as March, two extra teachers and an agreement on transport. **Price:** money another school asked for, and a public note explaining the league table, which will annoy whoever won the award. **Review:** in six months, with a short assessment of the 85, compared with their own on arrival.

**Another answer also stands up.** Suspend the whole league table until the network has two years with the same test. It is cleaner and removes a political irritation. It costs the transparency that families asked for, and may be read as protection. It is preferable if there is no way to publish the three extra columns.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Sum | "The school got worse" | Shows the two groups | Divides the fall and checks the sum |
| Attendance | Does not notice | Notes the 74% | Says what would change and does not accuse |
| Ruler | Compares years with no reservation | Mentions the new test | Asks for the network average to test it |
| People | Takes off the 85 and moves on | Remembers them | Makes them the priority, with money and a date |
| Decision | "Wait for more data" | Decides about the head | Gives price, review and alternative |

## A research project that fits in one semester
**Question.** How much does the last point published on Brazilian public dashboards change in the following months, and do the dashboards warn readers?

**Method.** Choose 10 to 15 dashboards from governments or agencies that publish weekly or monthly series. Keep a copy every week, for four months, with date and time. Record beforehand what counts as a warning: text, colour, a dashed line or nothing.

**Data.** For each value, the sequence of versions. The main measure is the ratio between the first publication and the last one observed.

**Analysis.** A maturity curve for each dashboard, with the median and the range. Then the question that matters: in how many weeks did the last point suggest a fall that later disappeared?

**Threats to validity.** Four months may be too short for series that mature slowly. Dashboards that revise more may be the most honest, not the worst. A change of system in the middle of the period gets confused with delay: note down the announcements.

**Ethics.** Public, aggregate data. Tell the agencies the result before you publish, because the repair is cheap: painting the last points grey.

# lembrar
## What is in dispute today
**Is the paradox resolved?** Pearl says yes: we know why it surprises, when it occurs and which table to use [@pearl2014, p. 3-8]. The resolution carries a condition he states himself: you have to know the drawing of the arrows. In a company, nobody hands it over ready made. The discussion has moved from statistics to a harder question, that of who has the authority to say what causes what. People who repair roofs know things the analyst does not.

**Who should take off the season?** Official institutes have teams and standards for this. A company dashboard usually presses a button. The two reasonable positions: always adjust, because the season fools the eye; or show the raw data beside last year's and the adjusted level, because the adjustment embeds decisions the reader does not see. This lesson sides with the second, because of the cost of explaining a number that changes backwards.

**Letting the machine search.** Tools now sweep thousands of cuts and write "insights" in fluent prose. The Zgraggen study shows what happens when people make twenty comparisons. The machine makes twenty thousand and does not say how many. Before accepting an automatic discovery, ask for three things: how many comparisons were made, how many people or cases are in that cut, and whether the finding was repeated in later data.

## Three open questions and how to investigate each
::: aberto Does showing the mix change the decision?
**Why it is open:** Fiedler and colleagues saw people go wrong with all the information in view and get it right when the cause became salient [@fiedler2003]. Both results come from experiments, not from meetings with consequences.
**Method:** randomly assign managers to three versions of the same report: only the total; total and groups; total, groups and a sentence with the order of events.
**Data:** the decision taken and its justification, assessed by someone who does not know the version.
**Threat:** in a laboratory nobody loses their post over the conclusion.
**What would change the conclusion:** if the opened table alone already corrects the decisions of people who work with the subject, the sentence is dispensable.
:::

::: aberto Does colour help those who read once a month?
**Why it is open:** the gain measured by Cardinaels and colleagues came from a task repeated ten times, in which people learn from the sequence, and was weaker among people with management experience [@cardinaels2024, p. 1045-1046].
**Method:** compare real teams with monthly reports coloured by change, coloured only when the value leaves the band, and without colour.
**Data:** number of extra meetings, explanations requested and changes later undone.
**Threat:** teams talk to each other, and novelty attracts attention in the first weeks.
**What would change the conclusion:** if plain colour also reduces undone decisions at a monthly pace, this lesson's hypothesis is wrong.
:::

::: aberto How should data that are still arriving be shown?
**Why it is open:** there are methods for estimating the final value with uncertainty, from epidemiology to credit [@bastos2019; @silva2026]. We did not find, in this search, a study comparing ways of **drawing** this for people who decide in a company.
**Method:** four drawings of the same data: hide the last points, paint them grey, show the estimate with a band, or give no warning.
**Data:** correct answers to questions about the trend, and stated confidence.
**Threat:** understanding the drawing does not guarantee acting better.
**What would change the conclusion:** if hiding the last points works as well as the band, the plainer solution wins.
:::

## Take this to work on Monday
A reading sheet, with five questions, to fill in **before** the meeting at which someone will explain a number. This is the one Olívia wrote afterwards.

| Question | What Olívia wrote |
|---|---|
| Has it all arrived? | Yes. The month's visits closed on the 5th; two reopened |
| Is it the same measure? | Yes. "Right" still means it worked on the first visit |
| Is it the same season? | A rainy month for both. A comparison between teams, not between months |
| Did the mix change? | **Yes.** North with 80 hard ones, South with 20. It takes 16.5 points from North |
| Does it fit the wobble? | Hard roofs: a 10-point difference, range from −14 to +34. We cannot claim it |
| So what do I say? | "The rota explains the total. On the same work, North is ahead, without certainty" |
| What do I do? | Change the rota for a month. Bring the teams together on one roof on Thursday |

And a sentence to keep, with gaps for your organisation to fill: "**The number went from ___ to ___. After taking off what has not yet arrived, the season and the mix, the change is ___, and the usual wobble is ___. So, for now, we will ___, and we will look again on ___.**" It is long on purpose. The short version, "it fell by 5%, we must act", wins the meeting and loses the month.

**When not to use it.** Faced with danger to people, act first and divide later: a gas sensor does not wait for an analysis of the mix. When the decision is cheap and reversible, the full sheet costs more than the mistake. And if nobody is going to change anything because of the number, the best reading is to stop publishing it, as [aula:execpainel] discusses.
