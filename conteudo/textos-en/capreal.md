# ideia
## One word, four numbers
The first pass went down from 90 to 71 and from 71 to 48. A planning list usually carries a single number called capacity, and each person at the table reads something different into it. It is worth giving all four a name.

::: definicao Four capacities of a period
**Ceiling**: people multiplied by working days. At the coach company, 90 person-days.
**Free**: the ceiling minus the absences that already have a date. At the coach company, 71.
**Plannable**: the part of the free days that is usually left after the work that arrives unannounced. At the coach company, 48 on the average of its history.
**Promised**: how much of the plannable someone agrees to say out loud, knowing that 48 is an average. At the coach company, 41.
:::

The names belong to this lesson. What matters is that each step has a different nature. The ceiling is arithmetic. The free days are a calendar fact, and anyone can check them. The plannable days are a **forecast**, because the next period hasn't happened yet. The promise is a **decision**, because it depends on what it costs to be wrong in each direction.

When Samuel and Nadir argue about "capacity", they are often standing on different steps. He is talking about the ceiling, she is talking about the plannable days, and each thinks the other got the sum wrong.

There is a fifth use of the word, which is not the subject here. A **business capability** is the power an organisation has to produce an outcome, and it isn't measured in days. You will find it in [aula:capacidade].

## Time that is left and work that fits are different currencies
There are two traditions for answering "how much fits in the next period". Both work. Mixed together, they produce an error nobody notices at the time.

The first counts **time**. You start from hours or days, take away everything that isn't planned work and compare the rest with an estimate made in the same unit. This is the tradition of the Team Software Process, a method from Carnegie Mellon in which each person logs direct work and interruptions by the minute. It is also what the coach company's sheet does.

The second counts **results**. You look at how much work the team finished in past periods and assume the next one will be similar. This is velocity, from Extreme Programming. Martin Fowler sums it up like this: measure how much was done in previous periods and use the average of the last three as a guide, without treating the number as productivity or comparing teams by it [@fowler2013]. The subject belongs to [aula:pontos], and the simulation version to [aula:previsao].

The difference that matters here is what comes already baked in. Past velocity was achieved **with** the meetings, the support and the broken ticket reader. The interruptions are inside it.

::: teorema The double discount
Suppose the team produces $a$ units per day of planned work and a share $f$ of the free days $L$ goes off plan. Output per period is $v = a(1-f)L$. If you measure $v$ in the past and then multiply by $(1-f)$ to "allow for interruptions", you forecast $a(1-f)^2L$, which is too low by a factor of $1-f$.
:::

::: demonstracao
Observed output is already $v = a(1-f)L$, because only the days that stayed on plan produced the items counted. Multiplying by $(1-f)$ gives $a(1-f)^2L$. The ratio between the forecast and what the team usually does is $\dfrac{a(1-f)^2L}{a(1-f)L} = 1-f$.
:::

With $f = 0.32$, a team that discounts twice plans 68% of what it usually finishes. The same error has another way in. If you already include "the usual interruptions" in every task, compare the list with the 71 free days. If you compare it with the 48, you have discounted twice.

The rule fits on one line: **the discount goes in once, and the sheet says where**. What velocity does not carry is a change in the calendar. If the next period has leave that the earlier ones didn't, adjust velocity by the ratio of free days, and not by the history of urgent work.

$$ v_{\text{next}} = v_{\text{past}} \times \frac{L_{\text{next}}}{L_{\text{past}}} $$

The formula assumes that absences are spread across people more or less as before. If the person on leave is Iara, it fails, and the section on rare skills shows why.

## Half the time is a lot, and it depends on what you measure
Samuel was startled by 48 out of 90. How startling it is depends on the ruler.

William Nichols, who spent years leading data collection for the Team Software Process, describes his experience in a paper written as a conversation with Derek Jones. The material covers 61,817 tasks from 45 projects, with start and end times. **Direct** time, the kind you can attach to a specific product, is seldom more than 50% of the week. Anything above 35%, about 14 hours, is already good. Twenty hours is the best he saw, and a log showing more than 50% was treated as a sign of bad data [@jones2021, p. 14].

Compare with care. The coach company measures days that stayed on plan, including the conversations and reviews that belong to that work. Nichols measures minutes of hands-on work. They are different things, and the first is always larger. That is why a capacity percentage only travels with its definition attached. If you read "35%" in one place and "53%" in another and conclude that the second team is better, you have compared two rulers. Making two people count the same way is the subject of [aula:operacional].

::: limite What this evidence supports
Nichols's ranges are the judgement of someone who followed many teams, and the paper presents them that way, with no table to demonstrate them. The teams had chosen a method that requires people to log their own time. That makes them more disciplined than average, and probably different from yours.
:::

## A profession that wrote the discount into its rules
In technology the discount tends to be negotiated at every meeting. Nursing in Brazil turned it into a parameter with a name: the **technical safety index**. It is an addition to the calculated headcount, so that the rota still stands when someone is off sick or on leave.

The minimum was set in 2004 by Brazil's Federal Nursing Council at 15%. Of that, 8.33% covers expected absences, such as annual leave, and 6.67% covers unannounced ones [@guardalupe2025, p. 2]. The first part is arithmetic: one month in twelve is 8.33%. The second is the interesting one, because somebody had to choose a number.

Jéssica Guardalupe and colleagues, from the Federal University of Rio Grande do Sul, went to check. They gathered 29 studies carried out in Brazilian hospitals between 2004 and 2024. In 86.2% of them, absences exceeded what the index covers. Rates ran from 0% to 44.7% among nurses. The index each hospital would have needed ran from 8.3% to 53% [@guardalupe2025, p. 1]. The authors also note that they found no published explanation for the minimum that was chosen [@guardalupe2025, p. 2].

Three lessons carry over to any team:

1. **Separating the two parts is the advance.** One comes from the calendar, the other from history. The coach company did the same.
2. **One number does not serve different places.** The distance between 8.3% and 53% is itself the answer to anyone asking for "the standard market percentage".
3. **A written minimum protects and also settles in.** It prevents zero. It can also become a maximum, because a hospital that meets 15% is in order on paper even when people are missing every day.

::: limite Rule and research
The review only found studies of public services, with varied calculation methods, and the authors say that this prevented firmer sums [@guardalupe2025, p. 17]. As for the rule: the 2017 resolution was revoked in March 2024, and the council moved to an opinion that lists the index among the points to consider [@cofen2024]. We did not find the 15% minimum in that opinion. Anyone staffing a health team should consult the text in force and the regional council.
:::

## The courts did the sum the other way round
Another Brazilian rule starts from the same problem and chooses the opposite. The National Council of Justice defines a **benchmark staffing level**, the minimum number of staff in each court unit. The sum groups similar units, measures how many cases each closed per person in the previous year and picks a point on that list. The court may use the third quartile, a pace that only the most productive quarter reaches, or the median, or a weighted average [@cnj219, art. 6].

Look at what changes. The nursing index starts from the work that is needed and **adds** people to cover those who are away. Staffing by the third quartile starts from the pace of the best and **assumes** the other units will get there. By definition, three units in every four work below that point.

You can't say that one rule is right and the other wrong, because they answer different questions. The first asks how many people hold a rota together. The second asks how to share out, between courts, a number of people that is already fixed. The danger is using the second one to make promises. If you plan next month at the pace of your best quarter, you have chosen to fail in about three out of four months like the ones you measured. At the coach company, that would mean promising about 51 days, a number that three of the four periods did not reach.

The rule has one safeguard worth copying. When the gap between the staff a unit should have and the staff it has goes above 20%, the court must send immediate help, even remotely [@cnj219, art. 9-A]. It does not tell the unit to try harder. Write something similar on your sheet: the size of gap at which someone from outside is obliged to act.

## Slack: waste to some, insurance to others
What lies between the plannable and the promised has an old name in management: **organisational slack**. It means resources beyond the minimum needed for today's work. One school sees it as fat, because idle money earns nothing. Another sees it as a shock absorber, because it is what takes the blow.

Francis Daniel and colleagues pooled 66 studies, with 80 samples and 54,249 observations. They found a positive relationship between slack and financial performance for all three kinds of slack they analysed, and called for more research on what comes between the two [@daniel2004]. The result is about whole companies, measured from their accounts. It does not prove that 15% slack in a team of six pays off. It is enough to take the sentence "slack is always waste" off the table, because the evidence doesn't support it.

For a small team, the case for slack is a different one, and more direct: it comes from queues and from the cost of being wrong. Both are in the part that shows the drop taking place.

## Neighbours that capacity gets confused with
| Idea | Question it answers | At the coach company |
|---|---|---|
| Plannable capacity | How much time is usually left for the plan? | 48 person-days |
| Estimate | How much effort does this item need? | Delay board: 10 days |
| Commitment | What did someone promise, and to whom? | "The depots get the new records" |
| Throughput | How many items come out per period? | 6 items a fortnight |
| Utilisation | What share of the time is occupied? | 100% of the free days |
| Project buffer | How much delay can the deadline take? | Days kept at the end |

The difference between estimate and commitment belongs to [aula:estimativa]. The deadline's buffer belongs to [aula:buffer]. **Utilisation** misleads more than the others: the coach company had 100% of its free days occupied in all four periods, and even so only part of them became plan. Busy and available are almost opposites.

# imagine
## What the van shows and what it hides
**Where it is right.** The van's paperwork says 12, and the 12 is true. The mistake is using a true number to answer another question. Olívia's wheelchair is neither a surprise nor a loss: she is a passenger, and the van was made for her too. Leave, on-call duty and support hold the same place in a team's capacity. Calling them losses is already taking sides.

**Where it misleads.** The seats in the van are counted before the journey and don't change on the way. A team's capacity has one part like that, the calendar, and another that is only known at the end. For the van to be a closer match, one of the benches would have to break halfway on some journeys and not on others.

**What it hides.** An empty seat suits anyone. A free day doesn't. Beto's day does nothing for the ticket system. Nor does the van show who was left standing: when the plan bursts, the difference comes out of somebody's evening, and the spreadsheet records that everything fitted.

# preveja
## Most guesses stop on the first step
The question in the first pass offered 80, 65 and 50. People who answer 80 usually remember the bank holiday and the leave. People who answer 65 remember the on-call duty as well. Getting to 50 means using a line of the sheet that nobody announced as a deduction.

There is a reason for the pattern. An absence with a date has a face: the person, the trip, the day on the calendar. Work that arrives unannounced has none. Memory keeps the incident with the ticket reader and does not keep the twenty minutes spent on each query. If you look back using what you remember, you deduct the incident and forget the rest.

Maureen Tanner and Angela Mackinnon, from the University of Cape Town, listened to 20 people in three South African companies that used Scrum. One of them said they didn't know how long they really spent on anything, because bugs came up and they dropped what they were doing. Some people protected themselves by adding a hidden margin to their own estimates, sometimes doubling them, and the authors conclude that this hurt the whole team [@tanner2015]. The margin existed. It was kept where nobody could see it or discuss it.

Four wrong predictions come up often. The list and the names belong to this lesson.

- **"The next period will be a normal one."** Of the coach company's four periods, one came out at 32% and three were well away from it. Varying is what is normal.
- **"The average is what we can promise."** It is what you can promise if being late about half the time is acceptable.
- **"If there was time left over, the sum was wrong."** The sum expected some to be left over in some periods. Slack that is never left over isn't slack.
- **"Added up, it fits, so it fits."** That was the mistake of the 40 days against 48, with Iara in the middle.

## Even professionals give more weight to what they can see
A hospital that reserves an operating theatre faces Nadir's dilemma. Reserve too much and the theatre stands empty. Reserve too little and the staff work past their hours. Marcelo Olivares, Christian Terwiesch and Lydia Cassorla turned the question round: instead of working out the ideal reservation, they looked at the reservations made for cardiac surgery and worked out which weights would explain them. The hospital they studied gave more weight to the visible cost of an idle theatre than to the cost of overruns and long hours. Overconfidence and conflicting incentives helped to explain how often the day overran [@olivares2008].

It is one hospital and one kind of surgery, and we only read the abstract. The mechanism is recognisable in any office: the empty chair shows up on the spreadsheet of whoever pays, and the tiredness shows up at home with whoever did the work.

::: experimento Before you open the history
Ask each person on the team to write down, in private, what share of the last period went on work outside the plan. Then count what was recorded. Compare three things: the average of the guesses, the distance between the highest and the lowest, and the counted value. If the distance is large, the number isn't the main problem. People on the team are living through the same period in different ways, and someone is being interrupted far more than the others.
:::

# rodar
## A whole year's calendar already takes one day in ten
Before turning to history, it helps to take the first step down for a full year. Take 2027 and one person employed under Brazilian labour law, Monday to Friday.

The year has 261 weekdays. Six national holidays fall on them: 1 January, 21 April, 7 September, 12 October, 2 and 15 November. The list began with Law 662 of 1949 and has grown since [@lei662]. That leaves 255. Annual leave is 30 calendar days for anyone absent no more than five times in the period [@clt], which comes to about 22 working days. **233** are left, or 89% of the 261. City and state holidays, bridge days, training and illness still have to come off.

In the United Kingdom, someone who works five days a week is entitled to at least 28 days of paid leave a year, and the employer may count bank holidays within them [@ukleave]. There, 261 minus 28 also gives 233. The coincidence is only arithmetic, and it is a useful reminder: in two very different countries, anyone who plans on 100% of the weekdays is already wrong by more than 10% before the first emergency.

Illness has a number too. In the United Kingdom in 2025, an average of 4.4 working days were lost per worker. The rate is higher among women, older people, those with long-term health conditions and public sector staff [@ons2026]. A national average doesn't say who will fall ill on your team, and nobody should try to guess. It does say that zero is the one forecast sure to be wrong.

::: exemplo A month isn't a twelfth of the year
The 28 days missing from 261 are not spread evenly. In December and January, half the team may be away. In August, nobody. (In Brazil, those are the summer months and the school holidays.) A team that uses 89% all year round plans too much in the summer and too little in the winter. Take the calendar off with the name of the month, and keep the yearly percentage for the budget.
:::

## The average of the percentages and the percentage of the total
The coach company averaged 32, 25, 41 and 30. That treats the four periods as equals. If one of them had far fewer free days, the right sum is a different one: add up the days that went off plan and divide by the sum of the free days.

Suppose, with invented numbers, that the 41% period was January's, with 40 free days, and that the other three had 71. The days off plan were $0.32 \times 71 + 0.25 \times 71 + 0.41 \times 40 + 0.30 \times 71 = 78.2$, out of $253$ free. That is 30.9%, not 32%. The difference is small here. It grows when the bad periods are also the short ones, which happens a good deal: in a holiday week there are fewer people to handle the same support.

Notice what this suggests. Support may be a **quantity** that doesn't shrink when the team shrinks. If the coach company's passengers call as often in January, using a percentage underestimates the loss in the very month with the fewest people. Keep both numbers, the days off plan and the free days, and see which of the two is steadier. If the **days** vary less than the **percentage**, deduct days.

## Four periods say little, and you can work out how little
The coach company decided to promise 41 because it fits even in the worst of the four. That sounds safe. How safe?

::: teorema The next one may be the worst
If the $n$ past periods and the next one are **exchangeable**, and there are no ties, the probability that the next one is worse than all $n$ is $\dfrac{1}{n+1}$.
:::

::: demonstracao
Exchangeable means that changing the order of the periods doesn't change the probability of the set. Among the $n+1$ values, one is the worst. As no position is special, each of the $n+1$ positions has the same chance of holding it. The next period's position is one of them.
:::

With four periods, the chance of a worse one is 1 in 5. With nine, 1 in 10. With nineteen, 1 in 20. The result assumes no bell curve or any other shape. It is the idea behind **conformal prediction**, a set of techniques now used to give guarantees to machine learning forecasts [@angelopoulos2021].

So the coach company promised something that should fit in about four periods out of five. It is a good promise. It isn't "proof against the worst", as the sentence "it fits even in the worst of the four" makes it sound. The worst that has happened isn't the worst there is.

The word exchangeable carries all the weight. It fails if the system is ageing and emergencies are growing, if the next period includes the turn of the year, or if the team has changed. In those cases, four old periods describe a different team. It is the condition the decision section already gave: the history no longer looks the same, measure again.

## How much to promise depends on which mistake hurts more
Promising 48 or 41 looks like a matter of temperament. It is a sum with a name, the **newsvendor problem**: how many papers do you buy in the morning without knowing how many you will sell?

Call $C$ the days that will really be left, which nobody knows. You promise $q$. Each day promised too few costs $u$: useful work left out of the conversation. Each day promised too many costs $b$: someone was counting on it, and the news arrives late.

::: teorema The promise that costs least
If $C$ has a continuous distribution $F$, the promise $q^{*}$ that minimises expected cost satisfies
$$ F(q^{*}) = \frac{u}{u+b} $$
:::

::: demonstracao
Expected cost is $K(q) = u\,\mathbb{E}[(C-q)^{+}] + b\,\mathbb{E}[(q-C)^{+}]$, where $x^{+}$ is $x$ if it is positive and zero if it isn't.

Raise $q$ by a tiny amount. If $C$ is larger than $q$, which has probability $1-F(q)$, you save $u$ per unit. If it is smaller, with probability $F(q)$, you pay $b$. So $K'(q) = -u\,(1-F(q)) + b\,F(q) = (u+b)F(q) - u$.

That derivative rises with $q$, because $F$ rises, so $K$ is convex and the point where the derivative is zero is the minimum. Setting it to zero gives $F(q^{*}) = u/(u+b)$.
:::

$F(q)$ is the chance that real capacity falls below the promise. So the formula tells you how often it is worth failing. If the two mistakes hurt equally, $u = b$, promise the median and fail half the time. If a broken promise hurts three times as much, fail a quarter of the time. If it hurts nine times as much, one time in ten.

With the coach company's history in place of $F$, you can play with the weights. The numbers that come out are the days that would have fitted in each period and then, for each weight, the cheapest promise and its average cost.

```python rodar
free = 71
history = [32, 25, 41, 30]
fits = sorted(free * (100 - p) / 100 for p in history)


def cost(promise, idle, broken):
    total = 0
    for real in fits:
        total += idle * max(0, real - promise)
        total += broken * max(0, promise - real)
    return total / len(fits)


def best(broken):
    return min(range(36, 61), key=lambda d: cost(d, 1, broken))


print([round(c, 1) for c in fits])
for broken in (1, 3, 9):
    d = best(broken)
    print(broken, "->", d, round(cost(d, 1, broken), 1))
```

With equal weights, the sum says to promise 49. With weight 3, it says 42. With weight 9 it stays at 42, and that isn't a success: the history has only four values, and the sum can't see below the smallest of them. To promise more safely than that, data is missing, and the honest decision is to say so.

The model's greatest use is the question it forces. Instead of "are you an optimist or a pessimist?", Nadir can ask Samuel: **"if an item doesn't come out, what happens at the depots?"** If the answer is "nothing, we'll tell them the following week", promise close to 48. If it is "the coach leaves without a passenger list", promise less and protect that item. The weights can differ for different items on the same list.

## Where the 85% came from, and why it isn't a law
The coach company plans 85% of real capacity. The number turns up in books, tools and hospitals, and it is worth knowing what lies behind it.

One known origin is a study from 1999. Adrian Bagust, Michael Place and John Posnett simulated a hypothetical English hospital that takes emergencies. Up to 85% average occupancy, the risk of running out of beds was small. At 85%, beds would run short on about four days a year. Above 90%, crises became routine [@bagust1999]. The text is about that model, at that size.

The number left the paper and became a target. Nathan Proudlove gave the problem a name: the 85% fallacy. No ideal occupancy suits every place. Occupancy is the **result** of how much arrives, how long it takes and how many beds there are. What you choose is the level of access, and occupancy comes out of the sum. Groups with less variation can run at higher occupancy with the same access [@proudlove2019].

Size matters too, and you can see it with Erlang's formula, created for telephone exchanges. The model assumes that arrivals are random and that anyone who finds no place goes away. I fixed occupancy at 85% and changed only the size.

```svg alt="Five bars with the same 85% occupancy. With 5 places, 51% of requests find everything busy; with 10, 33%; with 20, 17%; with 50, 5%; with 200, 0.3%" legenda="Average occupancy is the same on all five lines. What changes is the size of the group. The smaller the group, the more often an arrival finds everything busy. The 85% target that works with 200 beds fails with 5. The lesson's own sums, using Erlang's formula."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">places</text><text x="388" y="24" font-size="15" fill="#a9b7c6" text-anchor="end">arrivals that find everything busy</text><text x="56" y="58" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">5</text><rect x="70" y="38" width="221" height="27" rx="4" fill="#fb8b8b"/><text x="299.02" y="58" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">51%</text><text x="56" y="94" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">10</text><rect x="70" y="74" width="141" height="27" rx="4" fill="#fb8b8b"/><text x="218.61" y="94" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">33%</text><text x="56" y="130" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">20</text><rect x="70" y="110" width="74" height="27" rx="4" fill="#fb8b8b"/><text x="152.39" y="130" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">17%</text><text x="56" y="166" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">50</text><rect x="70" y="146" width="23" height="27" rx="4" fill="#34d399"/><text x="100.78999999999999" y="166" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">5%</text><text x="56" y="202" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">200</text><rect x="70" y="182" width="3" height="27" rx="4" fill="#34d399"/><text x="81" y="202" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">0.3%</text><text x="200" y="242" font-size="15" fill="#facc15" text-anchor="middle">average occupancy: 85% on every line</text></svg>
```

A team of six is at the top of that drawing. It isn't a hospital, and people asking the coach company for help wait instead of leaving. The direction of the effect is the same: small groups need proportionally more slack. The queueing sums are in [aula:little] and [aula:cauda].

Cost accounting has a twin number, with an independent origin. Robert Kaplan and Steven Anderson needed to divide a department's cost by the time it really offers. As a rule of thumb, they suggested assuming that **practical capacity** is 80% to 85% of theoretical capacity: out of 40 hours, 32 to 35. For people they suggest 80%, with the other 20% for breaks, arriving and leaving, conversation and training [@kaplan2004]. In the same text they offer a more careful route: look through the history for the month with the highest volume handled without delay, loss of quality, overtime or exhausted staff.

The first half of the advice travelled further than the second. A master's dissertation at the Federal University of Minas Gerais, on the cost of admissions in public hospitals in Belo Horizonte, applies a fixed 80% adjustment to every resource and cites the method's literature as its basis [@colares2022, p. 61]. For comparing costs, it is a common and declared choice. For promising work it would be fragile: by the sum at the start of this part, holidays and leave alone take 11% of the year, and 9 points would be left for illness, meetings, training and all the urgent work.

Notice too what accounting does with the remainder. In the authors' example, the capacity nobody used appears in money, on a line of its own, as an opportunity for savings or growth [@kaplan2004]. It is a useful line. It is also the fastest way to lose your slack: whoever reads the report sees 106,400 unused minutes and doesn't see the emergency they were waiting for.

So why does the coach company use 85%? Because there the number has a different origin: 41 is what would fit in the worst period on record, and 41 is about 85% of 48. The percentage is the short way of telling the decision. If the history were 30, 31, 33 and 34, the same care would give more than 95%. If it were 10, 20, 40 and 58, it would give about 60%. **Copy the reasoning and leave the percentage.**

::: experimento Build your own drop in an hour
1. Take the last six periods, or as many as there are.
2. For each one, write down the free days, not the ceiling.
3. Add up what was planned and finished, in the unit the team estimates in.
4. The difference between the free days and those used on the plan is what went off plan. Write it in days and as a percentage.
5. See which of the two varies less between periods.
6. Write the sentence: "in four out of five periods like these, X days fit".

If there is no record at all, start today with a mark on paper for each request that arrives outside the plan, and a letter in place of the name of whoever handled it. Three periods later, the conversation with the directors changes tone.
:::

# linhas
## Holidays and leave: what the law decides for you
Whoever builds the sheet treats leave as a number. In Brazil it is a right with a deadline, and the deadline changes the plan. The rules below come from the Brazilian labour code, the CLT, read on 28 December 2026 [@clt].

- After twelve months of employment, the person acquires the right. The company has the following twelve months to grant it (articles 130 and 134).
- If it misses the deadline, it pays double (article 137).
- If the person agrees, leave can be split into up to three periods. One has at least 14 calendar days, and the others at least 5 each. Leave can't start in the two days before a public holiday or weekly rest day (article 134).
- The timing is whatever suits the company best (article 136), given in writing 30 days ahead (article 135).

Read this as a planner. The deadline means that **postponed leave doesn't disappear, it piles up**. A team that holds three people back in March because of a delivery will have all three away in the same half-year, or will pay double. The coach company's sheet shows 5 days in this period. A good sheet also shows the balance still to be granted, and by when.

Another change has a date. From 1 January 2027, paternity leave in Brazil goes to 10 days, then to 15 in 2028 and to 20 in 2029, the last step with a fiscal condition written into the law itself [@lei15371]. The sheet of a team with new fathers changes next week. The decent way to handle it is the same as for maternity leave: an absence the person announces when they wish, and that the plan absorbs without asking "now, of all times?".

This is reading for planning purposes, and not legal advice. Collective agreements, public service rules and individual contracts change the picture, and so does the country. Check with whoever looks after employment matters.

## On call: three things with the same name
The sheet takes off 8 days for on-call duty. Three situations sit under that name, and each weighs differently.

**Waiting at home.** The Brazilian code calls it *sobreaviso*, or standby. It created the figure for railway workers, and it counts those hours at a third of normal pay, in shifts of at most 24 hours (article 244) [@clt]. In 2012 the country's highest labour court adjusted its ruling number 428. Carrying the company's phone, by itself, isn't standby. Being on a rota, supervised remotely, ready to be called during rest time, is [@tst428]. Planners need to know that this time belongs to someone and has a price.

**Responding.** When the call comes, it is work, with a start time and an end time.

**Being ready during normal hours.** Whoever is on call at three in the afternoon works with one ear on the phone. The coach company's sheet takes that person out of the plan, and rightly so.

Google publishes the rule it uses in its reliability teams. At least half of the time goes to engineering. Of the rest, at most 25% of each person's time is on call. An incident takes 6 hours on average, including the investigation and the write-up, and so the limit is two per 12-hour shift [@googleoncall]. The figures are the choice of one very large company. The sum it does is useful to everyone.

::: exemplo How many people does continuous cover need?
Two people on call at once, in whole weeks, in a group of $N$. Each is on call for $2/N$ of the weeks. Requiring $2/N \le 0.25$ gives $N \ge 8$. With six people, the share is a third. With four, half.
:::

The coach company has six people. If it wanted to cover every night with two of them, each would spend a third of the year with the phone by the bed. No adjustment to a percentage on the sheet solves that. The capacity for continuous cover isn't there, and the honest thing is to say so, reduce the cover or share the rota with another group.

The cost of being on call doesn't fit into hours either. Carla Ziebertz and colleagues analysed 157 people in various occupations who were on call from home in the Netherlands. The number of hours and calls showed no link with fatigue. The **experience** of being on call did, above all the strain of not knowing when it will ring [@ziebertz2015]. It is a snapshot, of volunteers, and it doesn't prove cause. It still changes the question. Instead of "how many times did it ring?", ask "did you manage to rest while it wasn't ringing?".

## A separate reserve or a spread one? A hospital closed a theatre to find out
The team knows that about 23 days will go off plan. Where should they be kept? There are two designs.

- **Dedicated reserve.** One person per period handles only urgent work. The others are protected.
- **Spread reserve.** Everyone plans less, and whoever is free responds.

Surgery has studied precisely this, with far more data than software engineering has. At the Erasmus MC hospital in Rotterdam, a group simulated both designs: one theatre kept only for emergencies, or a little time reserved in every ordinary theatre. In the simulator, spreading won comfortably. Emergency waiting time fell from 74 to 8 minutes, and overtime fell by 20%. The hospital closed the emergency theatre [@wullink2007].

Jeroen van Oostrum's doctoral thesis, from the same university, shows the part that makes this design work. The hospital guarantees the scheduled operation, whatever happens that day, **provided** that theatre's schedule follows certain rules. One of them is to include planned slack. A department that builds its schedule without slack loses the guarantee [@vanoostrum2009, p. 108]. Slack stops being a favour and becomes the condition of an agreement.

Then came the check against real life. Elizabeth van Veen-Berkx and colleagues, one of the simulation's authors among them, compared 467,522 operations in three university hospitals, before and after. In the hospital that closed the theatre, use rose a little and **overtime rose too**, contrary to the simulation. The two hospitals that kept a dedicated theatre improved more, with less overtime and fewer cancellations. Their conclusion is the opposite of the earlier one: in daily practice, the dedicated theatre did better [@vanveen2016].

A Norwegian hospital went the other way. It moved from 17 mixed theatres to 14 for scheduled surgery and 3 for urgent cases, together with a new way of classifying and booking. It did 7.1% more operating time, with 26% less overtime on scheduled surgery. The authors themselves warn that several changes arrived together and that the effect of each can't be separated [@sandbaek2014].

Why was the simulator wrong? The abstract doesn't say, and the hypothesis that follows is this lesson's. In the model, spread slack stays put until the emergency arrives. In life, slack without an owner gets filled first: someone sees a gap on Tuesday and fits one more in. A reserve with an owner holds up better, because someone complains when it is taken away.

| | Dedicated reserve | Spread reserve |
|---|---|---|
| Wins when | Urgent work arrives all the time and is alike | Urgent work is rare or needs different skills |
| Loses when | The person on duty can't solve it and calls the others | Nobody protects the slack, and it gets filled |
| Sign of failure | Whoever is on duty interrupts the same two people | The slack is gone from the sheet by Monday |
| At the coach company | One person a week on triage | 30% of each person with no item assigned |

One person a week, in a group of six, is 15 days over three weeks, and urgent work averages 23. The dedicated design alone doesn't cover the coach company. The usual way out is a mixture: one person on triage, solving what they can, and a smaller slack for the others. Manuel Wiesche's interviews in four agile teams show something similar emerging without anyone ordering it. They channelled a customer's request to the colleague responsible for the subject, instead of letting it land on whoever was nearby [@wiesche2021, p. 5].

## When days can't be swapped: a short proof
Iara has 9 days, and three deliveries need 15 of hers. The first pass solved that by doing the sum per person. With more people and more skills, "per person" is no longer enough, because one day can serve two kinds of work. There is an exact condition.

Each kind of work $j$ needs $d_j$ days and can only be done by people who know how. Each person $i$ has $c_i$ free days. For a set $J$ of kinds, call $N(J)$ the people who can do **at least one** of them.

::: teorema When the list fits
The work can be shared out, with fractions of a day allowed, if and only if, for every set $J$ of kinds,
$$ \sum_{j \in J} d_j \;\le\; \sum_{i \in N(J)} c_i $$
:::

::: demonstracao
**If it fits, the condition holds.** All the work in $J$ is done by people in $N(J)$, and they don't spend more days than they have.

**If the condition holds, it fits.** Draw a network. From a source, arrows go to each kind $j$, with limit $d_j$. From each kind, arrows with no limit go to the people who can do it. From each person, an arrow goes to the destination, with limit $c_i$. The list fits when the largest possible flow equals the sum of all the $d_j$.

By the max-flow min-cut theorem, that flow equals the smallest cut. A cut of finite size can't pass through the arrows with no limit. So, if the kinds in $J$ stay on the source's side, all the people in $N(J)$ stay there too. The cut is then $\sum_{j \notin J} d_j + \sum_{i \in N(J)} c_i$. By the condition, the second term is at least $\sum_{j \in J} d_j$. So every cut is at least the sum of all the $d_j$. The cut that separates only the source is exactly that. Hence the maximum flow is the sum, and the list fits.
:::

At the coach company, take $J$ = {ticket system}. The requests add up to 15, and only Iara is in $N(J)$, with 9. The condition fails, and no rearrangement of the rest puts it right. The theorem also tells you where to look: the overload doesn't belong to a person, it belongs to a **set of skills** with too few people in it.

## Teaching a second person pays more than teaching everyone
If the problem is the set of skills, the temptation is to train everyone in everything. The car industry showed there is no need.

William Jordan, of General Motors, and Stephen Graves, of MIT, asked how many products each plant should be able to make when demand is uncertain. In their example, with ten plants and ten products, plants that each make one product sell 853 units on average. If all of them can make everything, 954. The finding is in between: adding ten links, in the right place, gives almost all of the gain [@jordan1995, p. 10 and 14]. The right place is to form a **chain**, in which each plant makes two products and shares one with its neighbour, until the loop closes.

```svg alt="Three panels with four people and four skills. In the first, each person links to one skill. In the second, each links to their own and to a neighbour's, and the loop closes. In the third, everyone links to everything" legenda="In the middle panel, each person knows two things and shares one with a neighbour. Too much work in any skill can be pushed along the chain to whoever has time. It comes close to the third panel with half the links."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><path d="M20 72L20 160" stroke="#6aaeff" stroke-width="2.4"/><path d="M51 72L51 160" stroke="#facc15" stroke-width="2.4"/><path d="M82 72L82 160" stroke="#34d399" stroke-width="2.4"/><path d="M113 72L113 160" stroke="#f472b6" stroke-width="2.4"/><circle cx="20" cy="50" r="6" fill="#6aaeff"/><path d="M11 72q9-18 18 0z" fill="#6aaeff"/><rect x="11" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="51" cy="50" r="6" fill="#facc15"/><path d="M42 72q9-18 18 0z" fill="#facc15"/><rect x="42" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="82" cy="50" r="6" fill="#34d399"/><path d="M73 72q9-18 18 0z" fill="#34d399"/><rect x="73" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="113" cy="50" r="6" fill="#f472b6"/><path d="M104 72q9-18 18 0z" fill="#f472b6"/><rect x="104" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><text x="66.5" y="26" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">one skill each</text><text x="66.5" y="200" font-size="15" fill="#a9b7c6" text-anchor="middle">4 links</text><path d="M152 72L152 160" stroke="#6aaeff" stroke-width="2.4"/><path d="M183 72L183 160" stroke="#facc15" stroke-width="2.4"/><path d="M214 72L214 160" stroke="#34d399" stroke-width="2.4"/><path d="M245 72L245 160" stroke="#f472b6" stroke-width="2.4"/><path d="M152 72L183 160" stroke="#6aaeff" stroke-width="2.4"/><path d="M183 72L214 160" stroke="#facc15" stroke-width="2.4"/><path d="M214 72L245 160" stroke="#34d399" stroke-width="2.4"/><path d="M245 72L152 160" stroke="#f472b6" stroke-width="2.4"/><circle cx="152" cy="50" r="6" fill="#6aaeff"/><path d="M143 72q9-18 18 0z" fill="#6aaeff"/><rect x="143" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="183" cy="50" r="6" fill="#facc15"/><path d="M174 72q9-18 18 0z" fill="#facc15"/><rect x="174" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="214" cy="50" r="6" fill="#34d399"/><path d="M205 72q9-18 18 0z" fill="#34d399"/><rect x="205" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="245" cy="50" r="6" fill="#f472b6"/><path d="M236 72q9-18 18 0z" fill="#f472b6"/><rect x="236" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><text x="198.5" y="26" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">the chain</text><text x="198.5" y="200" font-size="15" fill="#a9b7c6" text-anchor="middle">8 links</text><path d="M284 72L284 160" stroke="#6aaeff" stroke-width="2.4"/><path d="M284 72L315 160" stroke="#6aaeff" stroke-width="2.4"/><path d="M284 72L346 160" stroke="#6aaeff" stroke-width="2.4"/><path d="M284 72L377 160" stroke="#6aaeff" stroke-width="2.4"/><path d="M315 72L284 160" stroke="#facc15" stroke-width="2.4"/><path d="M315 72L315 160" stroke="#facc15" stroke-width="2.4"/><path d="M315 72L346 160" stroke="#facc15" stroke-width="2.4"/><path d="M315 72L377 160" stroke="#facc15" stroke-width="2.4"/><path d="M346 72L284 160" stroke="#34d399" stroke-width="2.4"/><path d="M346 72L315 160" stroke="#34d399" stroke-width="2.4"/><path d="M346 72L346 160" stroke="#34d399" stroke-width="2.4"/><path d="M346 72L377 160" stroke="#34d399" stroke-width="2.4"/><path d="M377 72L284 160" stroke="#f472b6" stroke-width="2.4"/><path d="M377 72L315 160" stroke="#f472b6" stroke-width="2.4"/><path d="M377 72L346 160" stroke="#f472b6" stroke-width="2.4"/><path d="M377 72L377 160" stroke="#f472b6" stroke-width="2.4"/><circle cx="284" cy="50" r="6" fill="#6aaeff"/><path d="M275 72q9-18 18 0z" fill="#6aaeff"/><rect x="275" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="315" cy="50" r="6" fill="#facc15"/><path d="M306 72q9-18 18 0z" fill="#facc15"/><rect x="306" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="346" cy="50" r="6" fill="#34d399"/><path d="M337 72q9-18 18 0z" fill="#34d399"/><rect x="337" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="377" cy="50" r="6" fill="#f472b6"/><path d="M368 72q9-18 18 0z" fill="#f472b6"/><rect x="368" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><text x="330.5" y="26" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">full overlap</text><text x="330.5" y="200" font-size="15" fill="#a9b7c6" text-anchor="middle">16 links</text><text x="200" y="224" font-size="15" fill="#facc15" text-anchor="middle">people on top, skills below</text></svg>
```

Translate that to the coach company. Beto learns the ticket system from Iara. Iara learns the records from someone else. Each person teaches one thing and learns another. The translation is this lesson's: plants don't forget what they learned or hand in their notice, and people have interests of their own in what they learn. Ask what each person **wants** to learn before you draw the chain.

The cost of teaching fits on the sheet too. Suppose teaching takes $t$ of Iara's days and $t$ days from the learner, and that the new person needs $1/e$ days for what Iara does in one. Iara has $9-t$ days left. That leaves $15-(9-t) = 6+t$ days of her work, which cost the learner $(6+t)/e$ days. The other side had 14 days to spare. The plan closes if

$$ t + \frac{6+t}{e} \le 14 $$

With $t = 1$ and the new person working at two thirds of the speed, it comes to $1 + 10.5 = 11.5$. It fits. At half the speed it comes to 15, and it doesn't. Teaching pays for itself within this period only if it is short and the task is within reach. Otherwise it is an investment, and one of the deliveries waits.

How concentrated is knowledge out there? Guilherme Avelino, Marco Tulio Valente and colleagues, from the Federal University of Minas Gerais in Brazil, worked out the **truck factor** of 133 popular GitHub projects: the smallest number of people whose departure would leave more than half of the files with nobody who knows them. In 65% of the projects it was one or two [@avelino2016, p. 1]. When they asked the teams whether the estimate made sense, 53% of valid answers agreed at least in part [@avelino2016, p. 9]. It is an approximate measure, made from file history. And the name, which imagines a road accident, has a better version: call it the **holiday factor**. The question is the same, and the answer matters every year.

## A completed sheet, and what stays off it
The coach company's sheet, with the two steps, the split by skill and what was left out:

| Line | Value | Where it came from |
|---|---|---|
| Ceiling | 6 × 15 = 90 | People and working days |
| Absences with a date | −19 | Team calendar |
| Free | 71 | |
| Expected off plan | −23, from 18 to 29 | Four periods: 25% to 41% |
| Plannable | 48, from 42 to 53 | |
| Promised | 41 | Decision taken with the directors |
| Ticket system, Iara only | 9 free, 15 requested | One delivery waits |
| Leave still to be granted | 40 days by June | Staff records |
| If there is time left | Delay board, first half | Nadir's priority |
| If there isn't enough | The receipt fix comes out | Agreed beforehand |
| Review | At the end of each period | |

The two lines before the review are the most useful. "If there isn't enough", written in advance, saves a tense meeting on the last day.

**What stays off it: the reason for the absence.** "Hospital appointment", "bereavement" and "treatment" don't help anyone plan. Health data is sensitive under Brazil's data protection law, and in the UK and Europe too, and the question about purpose is in [aula:lgpd]. Write "away, 3 days". Nor does the sheet carry each person's percentage. Anyone who reads a list with Iara's name and "9 useful days out of 15" will conclude that she gets little done, when the truth is that she looked after the ticket system for everyone.

## Two managers ask for the same person, and each request fits
The sheet for the period is fine. Beto's week isn't. He has 32 free hours. Nadir counted on 20 of them for the new customer register. The customer service department, which shares Beto with the team, counted on 21 for support. Each looked at her own request and saw that it fitted.

That is 41 hours requested out of 32 that exist. Beto notices on Monday and says nothing. On Thursday he delivers half of each thing, and both departments conclude that he is slow.

The interests are legitimate. Customer service has passengers on the line. Nadir has a date. Beto works for two people and doesn't want to choose between them. **Neither of them lied about the size of the request. What was missing was someone to add them up.**

The sum takes three lines, per person and per week, and only for people shared between departments:

| Beto, week of 9 March | Hours |
|---|---|
| Available | 32 |
| Requested: register 20, support 21 | 41 |
| Requests left over | 9 |

In the author's practice, when the load goes past the hours, the week becomes a **choice**, with three ways out: another person, another date or less scope. Working beyond the hours isn't on the list.

| Way out | In favour | Against |
|---|---|---|
| Set fixed days: Monday and Tuesday for support, the rest for the plan | Beto no longer has to choose at every phone call | A passenger who rings on Thursday waits until Monday, or speaks to someone else |
| Customer service trains one more person | It solves next month | It makes this week worse, because teaching costs hours |
| The register loses a module | The date holds | One department goes without what it asked for |

Who decides? Not Beto, because he governs neither priority. Not Nadir either, on her own. She took the table to the head of customer service and to Samuel, all three together, without blaming support: "each request fits; both together don't". They fixed the two days and dropped the reports module. Nobody chose the best option of all, because there wasn't one.

What is known about people who are shared? One study followed 1,875 people in a large organisation of knowledge workers for five years. When someone joined more teams, their performance rating **fell** in the period that followed. In the long run the relationship reversed, and being in more teams went along with better ratings. And there was a path in the other direction: people who did well were given more teams [@vandebrake2018]. These are associations, and the measure is the company's own rating, which can also be wrong. The last part deserves the attention of anyone who plans: overload goes looking for people who are good.

**The price of the choice.** Passengers waited longer on three days of the week, and that bill turned up in customer service, not in Nadir's plan. She put it on the sheet, so that nobody would celebrate an efficiency that was only waiting moved somewhere else.

::: exercicio Add up someone's week
Choose a person who serves two departments. With their help, write the three lines for next week. If it goes past the hours, write the message to both managers, in up to five sentences. Decide beforehand, with that person, what may be shown.
:::
::: solucao
One version: "Rosa has 30 hours next week, and the requests add up to 38. Each one fits on its own. We can set two fixed days for one department, pass the stock count to someone else or postpone the report by a week. The choice belongs to the two of you, and we need it by Friday. Until then, Rosa carries on with whatever is due first."

**Marking, from 0 to 5.** The sum was done with the person, and not about them (1). Shows that each request was reasonable on its own (1). Brings ways out that don't depend on overtime (1). Takes the choice to those who govern both priorities (1). Says what happens until the answer comes (1).
:::

**One step up.** A principal looks for the people who appear on more than one sheet, because no single sheet shows the excess. A director decides how many departments may share the same person, and who breaks a tie. Without that, the tie is broken by the politest person on the team, at nine in the evening.

# quebre
## An airline with pilots to spare cancelled two thousand flights
In September 2017, Ryanair announced that it would cancel flights for six weeks. It described itself as Europe's largest airline, and the cause was the sum in this lesson.

The company's leave year ran from April to March. The Irish aviation authority wanted it to run from January to December, and the two agreed a nine-month transition, from April to December 2017. The right to leave had to fit into that shorter period. The company allocated an exceptional volume of months off in September and October. Rosters were going out up to four weeks ahead with about 4% of duties uncovered. Some 2% of daily flights had nobody to fly them [@ryanair2018, p. 5].

The way out was to cancel about 2,000 of the 130,000 flights scheduled for the two months, according to the annual report [@ryanair2018, p. 5]. The statement made at the time speaks of 2,100 flights and 315,000 customers, with an expected cost of up to 25 million euros for the cancellations and another 25 million in vouchers. The company also flew 25 fewer aircraft over the winter, so that it could grant the leave [@ryanair2017].

Now for the detail that makes the case so useful. The same statement answers the question "are you short of pilots?". It says no: there are more than 4,200, over ten per aircraft, and each aircraft needs four a day [@ryanair2017]. Over the year as a whole, there were people to spare. **The ceiling was right, the total was right, and the month was wrong.** It is the mistake of 40 against 48, with time in Iara's place: a pilot who is free in February can't fly in October.

Read what the source leaves out, too. Both documents come from the company. The statement denies a pilot shortage, puts the criticism down to competitors and says it will not respond to anonymous letters or accept union involvement in its internal meetings. The pilots' version isn't in these documents, and it is missed. The report admits a systemic failure and points to what should have been done: recruit slightly more in the first half of the year [@ryanair2018, p. 5]. One point isn't in dispute. The absence had been known since the start of the year. Nobody was surprised by the leave. It wasn't in the sums of whoever was selling tickets.

::: exemplo The question that would have found the problem in April
"Add up the days of leave we still have to grant. Divide by the months that are left. In which month does that number go above what we can cover?" It takes an afternoon. Ask your own team the same question in July, about December.
:::

## Promising the average can destroy the average
Promising 48 looked honest: it is what history supports. It hides a trap that only shows after a few periods.

Nelson Repenning and John Sterman, from MIT, spent years in factories and design centres trying to understand why good improvements die. Their explanation has two gears. Working harder produces now. Improving the way you work produces later, and for a long time. When pressure rises, people cut the second to do the first. Results improve for a few weeks, because the process doesn't deteriorate on the same day. Then it does, pressure rises again, and the loop closes. They call it the **capability trap** [@repenning2001a, p. 70-73].

In another paper, Repenning used a model to show that firefighting can sustain itself. There is a tipping point. With a shock of 20% more work in a single year, the system returns to normal. With 25% it never returns, even if the load goes back to what it was [@repenning2001b, p. 13-14]. The busier the system, the smaller the shock that brings it down [@repenning2001b, p. 23].

You can see the idea with the coach company's numbers. The program below is a toy made for this lesson, with invented rules. The team has 71 free days per period and starts with 23 of urgent work. Whatever is left after the promise goes to prevention, up to 5 days. In each period urgent work grows by 3 days, because the system is ageing, and each day of prevention removes 0.8. The list shows urgent work over eight periods, and the last number is the total delivered. The `8` in the second column is an 8-day shock in the third period.

```python rodar
def simulate(promise, shock=0):
    urgent, line, done = 23, [], 0
    for period in range(1, 9):
        now = urgent + (shock if period == 3 else 0)
        delivered = min(promise, 71 - now)
        spare = 71 - now - delivered
        prevention = min(5, spare)
        done += delivered
        line.append(round(now))
        urgent = max(8, now + 3 - 0.8 * prevention)
    return line, round(done)


for promise in (48, 41, 36):
    for shock in (0, 8):
        line, done = simulate(promise, shock)
        print(promise, shock, line, done)
```

Read the first line. If you promise 48, nothing is left for prevention, and urgent work climbs from 23 to 44. The promise that was the historical average **stopped fitting because of itself**. If you promise 41 with no shock, urgent work falls to 16, and over eight periods more work comes out than with a promise of 48. With the shock, 41 enters the spiral too. Only the promise of 36 recovers without help.

```svg alt="Three lines of urgent work over eight periods, with a shock in the third. Promising 48, it climbs to 52 days. Promising 41, it climbs to 43. Promising 36, it falls from 29 to 24" legenda="All three lines take the same shock in period 3. Only the green one comes down again, because there is time left to deal with where the emergencies start. Toy numbers, from the program above."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M46 22V206H380" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="38" y="172.0" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><path d="M46 167H372" stroke="#334155" stroke-width="1"/><text x="38" y="133.0" font-size="15" fill="#a9b7c6" text-anchor="end">30</text><path d="M46 128H372" stroke="#334155" stroke-width="1"/><text x="38" y="94.0" font-size="15" fill="#a9b7c6" text-anchor="end">40</text><path d="M46 89H372" stroke="#334155" stroke-width="1"/><text x="38" y="55.0" font-size="15" fill="#a9b7c6" text-anchor="end">50</text><path d="M46 50H372" stroke="#334155" stroke-width="1"/><text x="46" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="87" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="128" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="169" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="210" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="251" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="292" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><text x="333" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><path d="M128 22V206" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 5"/><text x="122" y="36" font-size="15" fill="#a9b7c6" text-anchor="end">shock</text><path d="M46 155L87 144L128 101L169 89L210 77L251 66L292 54L333 42" fill="none" stroke="#fb8b8b" stroke-width="4"/><path d="M46 155L87 159L128 132L169 124L210 112L251 101L292 89L333 77" fill="none" stroke="#facc15" stroke-width="4" stroke-dasharray="10 4"/><path d="M46 155L87 159L128 132L169 136L210 140L251 144L292 148L333 151" fill="none" stroke="#34d399" stroke-width="4" stroke-dasharray="3 4"/><text x="238.70000000000002" y="49.849999999999994" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">promise 48</text><text x="296.1" y="120.3" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">promise 41</text><text x="251" y="184.55" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">promise 36</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">period (vertical axis: days of urgent work)</text></svg>
```

The tipping point comes out of the sum. Urgent work stands still when prevention is worth $3/0.8 = 3.75$ days. For that much to be left, urgent work $U$ has to satisfy $71 - P - U \ge 3.75$. With a promise of $P = 48$, the limit is 19.25, and the coach company starts above it. With 41, it is 26.25. With 36, it is 31.25.

The numbers are toys, and the structure comes from research. What changes in practice: the slack between 41 and 48 only protects you if it has a **destination**. If what is left becomes one more item on the list, you are on the first line.

::: limite Not every squeeze becomes a spiral
Melvin Chiang, in a master's thesis at MIT, modelled an engineering start-up where he expected to find permanent firefighting. He found little. He puts much of that down to flexibility: people changed tasks readily [@chiang2008, p. 2]. It is one company and one model. The spiral needs three ingredients together: prevention that can be put off, a delay between the cut and its consequence, and little to spare. Take one away, and it doesn't form.
:::

## Overtime: the sum that seems to add and stops adding
The architecture section in the first pass refused to cover the gap with overtime. The reasons given were cost and tiredness. There is a colder one.

John Pencavel, of Stanford, went back to data from the First World War. British munitions factories recorded hours and output, much of it from women whose pieces were counted one by one. Up to 49 hours a week, output was proportional to time. From there on, each hour gave less. The maximum was at about 63 hours, and output at 70 differed little from output at 56 [@pencavel2014, p. 15]. Weeks with no day of rest produced about 10% less than others with the same number of hours [@pencavel2014, p. 25].

```svg alt="Curve of output against weekly hours. It rises in a straight line up to 49 hours, bends, peaks near 63 and falls a little. The points at 56 and 70 hours are at the same height" legenda="The blue line is estimated output per week; the dashed one is what you would expect if every hour paid the same. The two yellow points are 14 hours apart and almost level. Drawn for this lesson with the coefficients published in the study's table."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M52 24V204H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M172 98L267 31" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M60.6 177.9L69.2 171.7L77.8 165.6L86.4 159.5L95.0 153.4L103.6 147.3L112.2 141.2L120.8 135.1L129.4 128.9L138.0 122.8L146.6 116.7L155.2 110.6L163.8 104.5L172.4 98.4L181.0 92.5L189.6 87.0L198.2 82.0L206.8 77.4L215.4 73.3L224.0 69.6L232.6 66.4L241.2 63.5L249.8 61.2L258.4 59.2L267.0 57.7L275.6 56.7L284.2 56.1L292.8 55.9L301.4 56.1L310.0 56.8L318.6 58.0L327.2 59.6L335.8 61.6L344.4 64.0L353.0 66.9L361.6 70.3L370.2 74.0" fill="none" stroke="#6aaeff" stroke-width="4"/><text x="95.0" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">40</text><text x="172.39999999999998" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">49</text><text x="232.6" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">56</text><text x="292.79999999999995" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">63</text><text x="353.0" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">70</text><circle cx="232.6" cy="66.4" r="6" fill="#facc15"/><path d="M232.6 74V204" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><circle cx="353.0" cy="66.9" r="6" fill="#facc15"/><path d="M353.0 75V204" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><rect x="189" y="105" width="208" height="24" fill="#0f1419"/><text x="292.79999999999995" y="121.57575757575758" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">almost the same output</text><text x="241.2" y="36" font-size="15" fill="#a9b7c6" text-anchor="end">at a constant rate</text><text x="60" y="190" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">output</text><text x="200" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">hours worked in the week</text></svg>
```

From 56 to 70 is 14 more hours in the week in exchange for almost nothing. And the spreadsheet would record 25% more capacity.

The distance between that work and a systems team's is enormous. A counted piece isn't code, and a war isn't an end-of-quarter delivery. The author himself says the threshold may differ for other kinds of work. We don't know where the curve bends for people who write programs. The lesson that carries over is the shape: **beyond some point, hours and capacity part company**, and anyone who plans with hours past that point is planning with a number that doesn't exist.

In Brazil, overtime also has a legal limit of two hours a day, by agreement, with at least 50% extra pay [@clt]. A capacity sheet that only closes with overtime every month doesn't describe an effort. It describes a vacancy nobody has advertised.

## Someone absorbs the difference, and not by chance
When the list doesn't fit and nobody says so, the difference doesn't evaporate. It goes into someone's evening, or into the tasks nobody wants. There is research on who ends up with those.

Linda Babcock, Maria Recalde, Lise Vesterlund and Laurie Weingart studied tasks that every group needs someone to do and that don't help the career of whoever does them. In a laboratory with anonymous groups, women volunteered about 50% more than men [@babcock2017, p. 717]. When the group had only women, or only men, the difference vanished [@babcock2017, p. 726]. That rules out the explanation that "they like it more". What changes behaviour is the **expectation** of who will give in. At one university, women were 24.7% of the academic staff and 37.5% of a committee of this kind [@babcock2017, p. 718].

These are undergraduates in a game and one university, in the United States. Support in a systems team has the same design: someone has to respond, everyone would prefer it to be someone else, and responding doesn't show up in the appraisal. The remedy that follows from the study is not to ask for volunteers. A **rota** doesn't depend on who gives in first.

A capacity sheet can show this or hide it. "32% went off plan" hides it. "23 days went off plan, and 14 of them came from two people" shows it. Do that sum in a team conversation, and not in a report to the people above.

## When measuring capacity turns into watching people
This lesson's sheet asks for data about people's time. The same data can be used to promise less or to demand more. Three signs that it has changed sides:

- **The unit went down.** It was per team and per period, and it became per person and per hour.
- **The off-plan share became a target.** Someone ordered it to "come down from 32% to 20%". The cheapest answer is to stop recording support. The number falls, and the support goes on.
- **The number left the room.** Another department uses the percentage to compare teams.

Nichols arrives at the same place from the side of the person collecting: a log with more than half the week in direct work made him distrust the data, and not applaud the person [@jones2021, p. 14]. A log that is too good is often a log made to please.

::: debate Should capacity be counted in time or in finished work?
**For time.** It shows leave, on-call duty and rare skills. It lets you ask where the day went. It works in the first week, with no history of deliveries.

**For finished work.** It doesn't require anyone to log hours. The interruptions are already inside it. It is harder to use against a person.

**Where each side is right.** For promising a date, finished work is wrong less often, as long as the items and the team resemble the earlier ones. For deciding whether to hire, cut on-call duty or teach someone, only time shows the cause. The coach company uses time on the sheet and checks, at the end, how many items came out. If the two sums disagree for three periods, one of them is measuring something else.
:::

# agora
## Exercises, from the sheet to the proof

::: exercicio 1. The neighbourhood library
A library has 5 people and is planning 20 working days. There is one bank holiday, 10 days of booked leave and a 4-day course for one person. In the last three months, 14 days out of 50 free went off plan, then 18 out of 44 and 12 out of 58. Work out the ceiling, the free days and the plannable days in two ways: by percentage of the total and by number of days. Which would you use?
:::

::: solucao
The ceiling is $5 \times 20 = 100$. The bank holiday takes 5, leave takes 10 and the course 4. The free days are 81.

**By percentage.** The days off plan were $14+18+12 = 44$ out of $50+44+58 = 152$. That is 28.9%. The plannable days are $81 \times 0.711 \approx 57.6$.

**By quantity.** On average $44/3 \approx 14.7$ days went off plan. The plannable days are $81 - 14.7 \approx 66.3$.

The percentages were 28%, 41% and 21%. Notice the order: the month with the fewest people lost the most, as a percentage **and** in days. That suggests the loss doesn't follow the size of the team. With 81 free days, far more than in earlier months, the percentage exaggerates the loss, and the quantity is the better guess. Three months don't settle it. The prudent answer is to promise about 58, say it may reach 66 and have the next item on the list ready.
:::

::: exercicio 2. Discounted twice?
A team finished an average of 24 items a fortnight over the last six months. The team lead writes: "as 30% of the time goes to support, let's plan 17". In the next period, one of the 6 people will be away for the whole fortnight. What would you write instead?
:::

::: solucao
The 24 items were done with support going on. Taking off another 30% charges for support twice. The adjustment that is missing is the calendar: 5 people in place of 6, or $24 \times 5/6 = 20$ items.

Two questions remain before you write 20. Is the person leaving the only one who can do any of the items? Does support shrink with the team, or stay the same size for five? If it stays the same size, 20 is optimistic.
:::

::: exercicio 3. The weight of the mistake
With the coach company's history (41.9; 48.3; 49.7; 53.2 days that would have fitted), the directors say: "promising one day too many costs four times as much as promising one day too few". What share does the formula tell you to use? What can it say with four data points?
:::

::: solucao
$F(q^{*}) = 1/(1+4) = 0.20$. The promise should fail in one period out of five.

With four data points, the history's function $F$ jumps from 0 to 0.25 at 41.9. The value 0.20 falls before the first jump, and the sum picks 41.9, the smallest one. The theorem about the next worst tells the same story by another route: if you promise the worst of the four, you fail about 1 time in 5. Both agree on 0.20. Without knowing it, the coach company was already acting like someone who thinks a broken promise hurts four times as much.
:::

::: exercicio 4. Does the list fit?
Three kinds of work: maps (12 days), records (10) and website (8). Rui can do maps and records, and has 9 days. Lena can do records and website, 11 days. Caio can do maps, 10 days. The total needed is 30, and the total free is 30. Does it fit? What if Caio has 6 days and Lena 15?
:::

::: solucao
Check the sets. Maps: 12 against Rui and Caio, 19. Records: 10 against Rui and Lena, 20. Website: 8 against Lena, 11. Maps and records: 22 against 30. Maps and website: 20 against 30. Records and website: 18 against 20. All three: 30 against 30. Every one holds, and it fits, with no slack at all. One arrangement: Caio does 10 of maps; Rui does 2 of maps and 7 of records; Lena does 3 of records and 8 of website.

In the second case the total is still 30. Maps: 12 against $9+6 = 15$, which holds. Maps and records: 22 against 30. Website: 8 against 15. Records and website: 18 against 24. It fits too: Caio does 6 of maps, Rui does 6 of maps and 3 of records, Lena does 7 of records and 8 of website.

In both cases it fits on paper at 100% occupancy. By the part about the drop, a team of three with nothing to spare will fail as soon as someone sneezes. The theorem's condition is **necessary** before you promise, and it is a long way from prudent.
:::

::: exercicio 5. Getting out of the spiral
In the coach company toy, with a promise of 41 and the shock in the third period, urgent work climbs to 43 and 292 days come out over eight periods. Someone proposes lowering the promise after the shock: 34 in periods 4 and 5, 36 in the 6th, 38 in the 7th and 41 in the 8th. Urgent work runs 23, 22, 29, 31, 30, 29, 28 and 27. How many days are delivered? What does that teach about renegotiating?
:::

::: solucao
In the first three, 41, 41 and 41, because $71-29 = 42$ is still enough. Then 34, 34, 36, 38 and 41. The total is 306. That is 14 more than insisting on 41, and urgent work ends at 27 instead of 43.

Promising less for a while delivered more. The gain doesn't show in period 4, when what people see is a promise falling from 41 to 34. It shows later, when nobody connects one thing with the other any more. That is why the reduction has to be agreed with a return date and with urgent work measured, so that the directors can see the cause. The conversation itself is the subject of [aula:renegociar].
:::

::: exercicio 6. Pooling slack (a proof)
Two teams have random urgent work $X_1$ and $X_2$ and slack $r_1$ and $r_2$. The work that spills over is $(X_i - r_i)^{+}$. Show that pooling the teams never increases the spill. Then explain why the hospital that pooled its slack ended up with more overtime.
:::

::: solucao
For any numbers $a$ and $b$, $(a+b)^{+} \le a^{+} + b^{+}$. If $a+b \le 0$, the left side is zero. If $a+b > 0$, it is $a+b$, and each term is at most its positive part. Take $a = X_1 - r_1$ and $b = X_2 - r_2$:

$$ (X_1 + X_2 - r_1 - r_2)^{+} \le (X_1 - r_1)^{+} + (X_2 - r_2)^{+} $$

The inequality holds for every possible outcome, and so on average too. It doesn't require independence.

The proof relies on three silent assumptions. Anyone can handle any urgent job. Changing tasks costs nothing. The slack stays put until the urgent work arrives. In the hospital, pooling meant spreading the reserve across many theatres, each with someone defending their own schedule. The third assumption is the most fragile. The theorem is right, and the operating theatre isn't the place it describes.
:::

## A qualifying case: the testing centre
::: exercicio 7. How much can the centre promise?
A fictional public centre for medical tests has 8 analysts and is planning a month of 20 days. The health department wants it to take on a backlog drive of 95 person-days. The data, all invented:

- **Calendar.** 24 days of absence with a date. Free: 136.
- **History, five months** (free, off plan): (130, 39), (142, 50), (120, 51), (138, 41), (128, 55).
- **Off plan.** Urgent requests from hospitals and machine breakdowns. The machine accounts for more than half in months 3 and 5.
- **Skills.** 40 of the drive's 95 days need validation, which only two people may sign. They have 30 free days between them.
- **Conflict.** The manager says the team is "dragging its feet" and shows that in one month last year 98 days came out. The team replies that everyone worked weekends that month, with no record.
- **Pressure.** If the centre declines, the drive goes to a contractor, and the department has already mentioned "reviewing the size of the team".

Write the reply to the department, on one page at most. Say how much you promise, at what risk, what you ask for in return and what you do with last year's figure.
:::

::: solucao A defensible answer, with comments
**The overall sum.** 236 days out of 658 went off plan, 35.9%. The plannable days are about 87. Month by month, with 136 free, between 77.6 and 95.6 would have fitted by percentage, and between 81 and 97 by quantity. The 95 requested would only fit in the best month. Promising 95 means promising something that fails most of the time.

**The sum that rules.** Validation needs 40 and has 30. Even if the total fitted, 10 days of signatures would be missing. No overtime from the other six people solves that. Anyone who starts with the average spends the whole page on the wrong sum.

**Last year's figure.** It proves that 98 came out once, with weekend work nobody recorded. That isn't the capacity of normal hours. It is also a liability: unrecorded work has to go to whoever handles employment matters, and the reply to the department shouldn't use it as a target. Answer without accusing: "that month included weekends; to compare, we need the hours".

**The proposal.** Promise 75 days this month, which fits even in the worst of the five, with 30 of validation. Use part of the time expected to be left to deal with the machine, which explains the two worst months. Ask for three things: permission to qualify a third person to validate, a decision on which test waits until the following month, and a review date. The remaining 20 days, 10 of them validation, go into the second month.

**The risk, stated.** With five months of history, and if the next is similar, there is about 1 chance in 6 of a month worse than all of them.

**Another answer also stands.** Accept the 95 with extra contracted help only for the steps that need no signature, and spread validation over two months. It protects the relationship with the department. It costs supervision, which comes out of the same two people, and so the validation promise would have to drop below 30. It is preferable if the threat of cuts is concrete and the contract can be short.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Number | 136, 95 or 87 with no range | 87 with a range and a smaller promise | Shows both sums and says which constraint rules |
| Rare skill | Absent | Sees that 10 days of validation are missing | Makes qualifying someone part of the proposal, with its cost |
| Last year's figure | Accepts it as a target or ignores it | Explains why it doesn't compare | Sees the unrecorded work as a problem to put right |
| Cause of the loss | "Reduce urgent work" | Notices the machine in months 3 and 5 | Sets days aside for it and says how to tell whether it worked |
| Pressure | Gives in or accuses | Offers an alternative | Gives the department a choice with a price on both sides |

## A small study that fits in one term
**Question.** In software teams, does the work that arrives unannounced follow the size of the team in the period (a percentage) or the size of the system it looks after (a quantity)?

**Why it matters.** The answer decides whether the sheet should take off 32% or 23 days, and the error is largest in the very months when people are on leave.

**Method.** An observational study with repeated measures. Between 8 and 12 teams, 12 periods each. In each period, record free days, planned days finished and unplanned requests. Fit two models per team, one with the loss proportional to free days and one with a constant loss, and compare their error when forecasting the following period, which neither has seen.

**Data.** The task system plus a short note at the end of each day. The paper by Morakot Choetkiertikul and colleagues shows that you can rebuild, from the public history of five open projects, what was committed and what was delivered in 3,834 iterations [@choetkiertikul2018, p. 1 and 4]. That is good practice for the method before you ask companies for access.

**Threats to validity.** Teams that agree to keep records are often those that already care about the subject. Recording changes behaviour. In holiday months the kind of request changes too, and not only the amount: compare the same months in different years, if you have them.

**Ethics.** No data about individuals leaves the team. The reason for an absence isn't collected. The team sees the result before any manager does.

# lembrar
## What is firm and what is a bet
**Proved, within the assumptions.** The double discount is wrong by a known factor. The next period has 1 chance in $n+1$ of being the worst of all. The best promise depends on the ratio between the costs of the two mistakes. The list fits precisely when every set of skills has enough people.

**Measured, elsewhere.** Past a certain point an hour gives less, in factories in 1915. High occupancy with variation produces shortages, in simulated hospitals. The task without prestige falls on whoever is expected to accept it, in a laboratory and at one university. Absences exceed the prescribed index in most studies of Brazilian nursing.

**A reasonable bet.** That these results hold for a systems team. That 41 is a better promise than 48 at the coach company. That giving slack a destination prevents the spiral. Each can be tested in your own team within a few months.

## What is still argued about
**A reserve with an owner, or a spread one.** It is the most instructive dispute in the lesson, because the same research group helped to produce both answers. The simulation said one thing, and the measurement said another [@wullink2007; @vanveen2016]. For software, we did not find in this search a study comparing the two designs with before-and-after data.

**How much of the off-plan work is a problem.** Wiesche found interruptions that hinder and others that help: a question at the right moment prevents days of wrong work [@wiesche2021, p. 1]. A team that loses 5% may be protected, or may have stopped listening to the people who use the system. A target of zero is a bad one even when it is achievable.

**Automating the sheet.** Models already exist that forecast an iteration's delivery from history [@choetkiertikul2018]. They use data from open projects, where capacity has no recorded leave and no on-call duty. A forecast that is right on average can be wrong every time Iara is away. Before you trust one, ask whether it knows who is on holiday.

## Three open questions and how to investigate each
::: aberto How much slack does a small team need?
**Why it is open:** Proudlove shows that there is no single ideal occupancy and that the answer depends on size and variation [@proudlove2019]. The curve for knowledge work is missing.
**Method:** follow teams of different sizes and measure, per period, the occupancy promised and the share of promises broken.
**Data:** a promise written at the start and the result at the end, for at least 12 periods.
**Threat:** teams with more slack may be those with more predictable work.
**What would change the conclusion:** if size doesn't matter, the analogy with beds fails, and the explanation lies in how people depend on one another.
:::

::: aberto Should the absence index be the same for everyone?
**Why it is open:** the nursing review found rates from 0% to 44.7% and calculation methods that can't be compared [@guardalupe2025, p. 1 and 17].
**Method:** recalculate the rates of several hospitals with a single formula and test an index per type of unit.
**Data:** rotas as planned and as worked, with no individual reasons.
**Threat:** hospitals with chronic shortages keep poorer records.
**What would change the conclusion:** if nearly all the variation is between methods, and not between places, a single index becomes defensible again.
:::

::: aberto Does a rota reduce inequality in invisible work?
**Why it is open:** the experiment by Babcock and colleagues explains why asking for volunteers shares work badly [@babcock2017]. It didn't test a rota in a real technology team.
**Method:** teams that move from volunteering to a rota on randomly drawn dates, so that before and after can be compared at different moments.
**Data:** who handled each request, by week, and who had been promoted a year later.
**Threat:** a rota on paper may hide that the same people are still being contacted by message.
**What would change the conclusion:** if the distribution doesn't change, the problem lies in who gets asked, and not in who volunteers.
:::

## Take this into Monday
One sheet, seven questions:

1. How many free days do we have, with the names and dates of absences, and without the reasons?
2. How much went off plan in recent periods, in days and as a percentage?
3. Is the discount already inside another number we are going to use?
4. Which item depends on a single person, and how many days does that person have?
5. If an item doesn't come out, what happens to whoever is waiting?
6. What leave still has to be granted, and by when?
7. Does the slack have an owner and a destination, or will it be filled by Tuesday?

**A sentence for the directors.** "We have 71 free days. Over four periods, between 42 and 53 of them stayed on plan. We promise 41, and the next item on the list is ready if there is time left. If there isn't enough, the first to come out is the receipt fix."

**When not to use it.** One person with three tasks doesn't need a sheet, but a list. A team that pulls one item at a time, with no promised date, gains more from the limit in [aula:wip]. And if the decision to cut people has already been taken, don't hand over a sheet full of percentages: it will become the justification.
