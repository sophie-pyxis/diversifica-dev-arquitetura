# ideia
## Every bill is quantity times price, and a third way out is missing
The first pass gave two routes: use less and pay less per unit. The list is right and incomplete. Anyone looking at a server can also **swap it for something else** that does the same work: a newer generation, another region, a service that charges per request, a machine the supplier may take back.

::: definicao Usage, rate and swap, in this lesson
**Reducing usage** is consuming fewer units of the same resource to deliver the same result.
**Reducing the rate** is paying less for the same unit of the same resource.
**Swapping** is getting the same result from another resource, with another unit and another price.
In all three, "the same result" is part of the definition. If the service became slower, less safe or less available, what happened was a cut, and it needs another name.
:::

That last sentence is the one most often lost in reports. Switching off the standby copy lowers the bill and changes what is delivered. It may be a good decision. It is not optimisation.

The FinOps Foundation's public text on utilisation asks for something similar: look at usage, efficiency and cost together, and change things where it pays economically. It allows for both directions. Sometimes average use **should** fall, because performance or availability is worth the expense [@fofuso].

## Economics separated these ideas in 1957
Michael Farrell wanted to compare the efficiency of firms and noticed that "efficient" mixed two things. A firm can waste, using more input than it needs for what it produces. Or it can waste nothing and choose the wrong combination of inputs for the prices that exist. Being free of the first failing is technical efficiency. Being free of the second he called price efficiency; today it is known as **allocative** efficiency [@coelli1995].

| Farrell's idea | In the cloud | Question |
|---|---|---|
| technical efficiency | reduce usage | can this be delivered with less of the same? |
| allocative efficiency | swap | given today's prices, is this the right resource? |
| outside the model: price is given | reduce the rate | can the price I am charged be changed? |

The third row shows a limit and a lesson. Farrell takes price as a fact. Whoever negotiates a discount acts on what he left fixed. And the first two rows say why so many teams get lost: it is possible to have servers 90% busy, with not a penny to spare, on the wrong type of server. Measuring usage raises no alarm, because the failing is not one of usage.

## The two savings are not of the same nature
The 180 the discount removes and the 400 the resizing removes appear in the same colour on the chart. Ask where each one came from.

| | Reducing usage | Reducing the rate |
|---|---|---|
| where the money comes from | from a machine that stops being occupied | from the supplier's margin, in exchange for a promise |
| who has to act | many people, in many systems | one person, once |
| when it appears | little by little | on the next bill |
| can it be undone | almost always, in minutes or days | only at the end of the term |
| does it come back by itself? | yes, usage grows again | no, until it expires |
| does it lower energy and emissions? | yes, if the machine is really released | no |
| what you need to know | why the thing has that size | how long it will last |

The emissions row tends to be forgotten in sustainability reports. A 30% discount switches off no machine at all. Adding the contract's financial saving to the carbon figures is a mistake nobody notices, because both numbers come from the same slide.

The row about undoing is the one that decides the **order**, and the rest of this lesson turns around it. What can be undone in minutes can be tried with little certainty. What ties you down for a year has to wait for information, or stay within the part where the information already exists.

```svg alt="Five bars in order of how long each action takes to undo: switch off, resize, swap, promise a year and redesign" legenda="From left to right, each action takes longer to undo. Those on the left can be tried early. Those on the right ask for the doubt to have shrunk already."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">time to undo</text><rect x="14" y="164" width="66" height="26" rx="5" fill="#34d399"/><text x="47" y="156" font-size="15" text-anchor="middle" fill="#34d399">minutes</text><text x="47" y="212" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">switch off</text><rect x="90" y="156" width="66" height="34" rx="5" fill="#34d399"/><text x="123" y="148" font-size="15" text-anchor="middle" fill="#34d399">minutes</text><text x="123" y="234" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">resize</text><rect x="166" y="124" width="66" height="66" rx="5" fill="#6aaeff"/><text x="199" y="116" font-size="15" text-anchor="middle" fill="#6aaeff">days</text><text x="199" y="212" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">swap</text><rect x="242" y="78" width="66" height="112" rx="5" fill="#facc15"/><text x="275" y="70" font-size="15" text-anchor="middle" fill="#facc15">a year</text><text x="275" y="234" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">promise</text><rect x="318" y="50" width="66" height="140" rx="5" fill="#fb8b8b"/><text x="351" y="42" font-size="15" text-anchor="middle" fill="#fb8b8b">not always</text><text x="351" y="212" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">redesign</text><path d="M12 191H388" stroke="#64748b" stroke-width="2"/><text x="200" y="266" font-size="15" text-anchor="middle" fill="#facc15">a little certainty will do → needs certainty</text></svg>
```

## If the surplus is so visible, why has nobody removed it?
Economists tell a joke about a hundred-pound note on the pavement: if it were real, somebody would have picked it up. Four hundred a month in almost empty servers looks like that note. It is worth asking why it is still there, because the answer decides what to do.

**First hypothesis: the note is a fake.** The slack serves something the report does not see. Whoever looks after the system knows, and nobody asked.

**Second: picking it up costs more than a hundred.** Resizing an old server may mean testing, warning customers and stopping in the small hours. The cost of the work is not in the savings report, and it should be.

**Third: whoever sees it gains nothing.** The person who can reduce it risks a bad night, and the saving goes to a number they have never seen. The theory of that mismatch is in [aula:finops].

**Fourth: nobody looked.** It happens, and it is the only hypothesis in which a dashboard solves the problem alone.

Recommendation tools always assume the fourth. A ten-minute conversation separates the other three, and the remedy for each is different: in the first, correct the report; in the second, add the effort; in the third, change who feels what. The sentence "the team is resisting" is usually the first or second hypothesis told by someone who did not ask.

## Neighbours that keep the rest
How to work out the right promise, with usage moving through the day, is the next lesson, [aula:compromisso]. Here the promise comes in for its place in the queue. The data bill has its own levers in [aula:custodados]. The sum that separates growth from waste is in [aula:finops], and the proof that there was a saving is in [aula:antifinops]. What should not be cut is in [aula:cortar]. And the method for ordering levers outside the cloud is in [aula:alavancas].

# imagine
## The lorry teaches the order and hides the road
**Where it gets things right.** The removal company is not lying. The 30% exists. The mistake lies in choosing the size **by the discount**, and not by the load. In the cloud, the equivalent sentence is "since there is a discount, let us keep the large one".

**Where it misleads.** A house move happens once, and you see all the boxes before you hire. A system changes its load every week, and part of it only appears in December. Nobody knows the right lorry from looking at the living room on a Tuesday.

**What it hides.** The empty space in the lorry is good for nothing. A server's empty space may be the place kept for when the other one breaks. From outside, the two look the same. The question that separates them is "what happens on the bad day?", and the answer is not on the bill.

# preveja
## Why 40% and 30% become 70% in so many heads
Kenji's slide is not a rare slip. Haipeng Chen and Akshay Rao studied how people put percentage changes together. Many add them as if they were whole numbers: two successive discounts of 25% are read as 50%, when the total discount is close to 44% [@chen2007]. A news item about the research tells of the same mistake with a rise followed by a fall. Going up 40% and down 30% sounds like gaining 10, and the result is losing 2.

Read the second part again with the cloud in mind. "Usage grew by 40% and we got a 30% discount" sounds like a bill 10% larger. It is a bill 2% **smaller**: $1.4 \times 0.7 = 0.98$. The mistake runs both ways. Sometimes it inflates the promise, sometimes it hides a good result.

The defence is to change the question. Instead of "how much does it save?", ask **"how much is left?"**. What is left multiplies with no trap: 0.6 times 0.7. Whoever writes the column of what is left cannot get the addition wrong, because there is no addition.

## The large discount draws more attention than the small bill
Go back to the question in the first pass. Most people feel that Kenji's order is the safer one. It has three attractions, and none of them is the year's cost.

**It shows sooner.** The bill of 700 arrives in 30 days. The one of 420 takes months. Anyone who has to show results this quarter prefers the first.

**It depends on one person.** Signing is one act. Reducing is dozens of conversations, each with someone who has a reason to put it off.

**It has a round number.** Thirty per cent is a headline. "Six hundred would meet demand, peaks included" is a sentence with a condition.

That is why the right order almost never happens by itself. Somebody has to write, next to each proposal, the cost **of the whole term**.

## Removing is the idea the mind forgets to list
Ask a group for suggestions to improve a system. The list will have a cache, a dashboard, a new tool. Did anyone suggest removing something? Gabrielle Adams and colleagues tested this in eight experiments, with toy buildings, texts, designs and travel plans. People looked first for something to **add**, and missed better solutions that consisted of taking away. It happened more when nobody reminded them that removing was allowed, and when the mind was already busy [@adams2021].

The finding was put to the test. One team repeated two of the tasks with 58 adults from Sweden and the United States and 58 children. It confirmed part of the results and saw the strength of the effect change with the task and the culture [@juvrud2024]. What remains is a tendency, not a law.

Read Kenji's proposal with those eyes. A contract is an addition: a new document, a date, a signature. Switching off four hundred servers' worth is a subtraction, and it has no ceremony. No supplier rings to offer it.

The remedy that was tested is cheap: **say out loud that removing counts**. In the template for proposing any new system, include the line "what can we switch off when this arrives?". In the cost meeting, ask each person for one thing to remove before accepting one to buy.

## Low average use looks like surplus
"Four in every ten servers run almost empty" sounds like an invitation. The lesson [aula:finops] showed large measurements of lightly used machines and the care needed to read the average. What matters here is the next step, the prediction: if I cut it in half, what happens?

Intuition says that a machine at 20% will go to 40%, and that 40% is still comfortable. The sum is right and incomplete. Half a machine also takes twice as long over each task. The next part shows that response time, in that case, becomes almost three times as long, with the processor still at 40%. Anyone predicting from occupancy will swear that nothing changed, until the first complaint.

# rodar
## When promising everything now would be right
The conversation ended with the promise of the floor, and the challenge showed that it beats both extremes: 6,240, against 6,780 and 8,400. Is that a coincidence of the numbers or a rule? You can find out without choosing any number.

Call $F$ the floor that will survive, $S$ the surplus that will be removed in $\tau$ months, $d$ the discount and $T$ the term of the promise. At Swallow, $F = 600$, $S = 400$, $\tau = 3$, $d = 0.3$ and $T = 12$.

::: teorema The order does not depend on the size of the surplus
Promising the floor now always costs less than waiting for the resizing, by $F\,d\,\tau$. And it costs less than promising everything now if, and only if, $\tau < (1-d)\,T$.
:::

::: demonstracao
Look at each slice separately. The floor will be used for the whole term. Promised now, it costs $F(1-d)T$. If you wait, it costs $F\tau$ in the first months and $F(1-d)(T-\tau)$ afterwards. The difference is $F\tau - F(1-d)\tau = F\,d\,\tau$, which is positive.
The surplus $S$ lives for $\tau$ months. At full price, it costs $S\tau$. Promised, it costs $S(1-d)T$, because the promise is due to the end. Full price is cheaper when $\tau < (1-d)T$.
:::

Check it against the sheet: $600 \times 0.3 \times 3 = 540$, the difference between 6,780 and 6,240. And $(1-0.3) \times 12 = 8.4$ months.

The 8.4 is the number to take away. **A slice of usage deserves the promise when it will live longer than $(1-d)T$.** Notice what does not appear in the rule: the size of the surplus, the value of the bill, the name of the system. With a larger discount, the requirement falls.

| Discount | 1-year term: has to live | 3-year term: has to live |
|---|---|---|
| 20% | 9.6 months | 28.8 months |
| 30% | 8.4 months | 25.2 months |
| 50% | 6.0 months | 18.0 months |
| 72% | 3.4 months | 10.1 months |

The last row uses the maximum discount that the AWS page advertises for its savings plans, with a commitment of one or three years, read on 28 December 2026 [@awsplanos]. It is an advertising ceiling, not the discount you will receive.

The table also shows when Kenji would be right. If the resizing takes nine months, not three, promising everything costs 8,400, and promising the floor costs $9 \times 820 + 3 \times 420 = 8{,}640$. **The right order depends on the speed of whoever does the resizing.** A team that has been promising to reduce "soon" for two years should sign on the basis of what it does, not of what it intends.

There is a third answer that the sum does not show. If nine months is how long resizing takes, perhaps the best investment is not the discount. It is finding out why it takes nine months.

## For four months, the worse plan looks better
Why does Kenji's proposal convince so many serious people? Add up the accumulated spending month by month and look at it as the reader of the report would.

| End of month | Promise all now, accumulated | Promise the floor now, accumulated | Who looks right |
|---|---|---|---|
| 1 | 700 | 820 | Kenji |
| 3 | 2,100 | 2,460 | Kenji |
| 4 | 2,800 | 2,880 | Kenji |
| 5 | 3,500 | 3,300 | Dalva |
| 12 | 8,400 | 6,240 | Dalva, by 2,160 |

At the close of the first quarter, the worse plan is 360 ahead. Anyone judging the result in March rewards the wrong decision. The turn only comes in the fifth month, when the conversation has moved on.

This explains a piece of the waste that looks inexplicable. Nobody got the sum wrong. **The assessment period was shorter than the contract.** The correction belongs to the calendar: every commitment enters the report with the cost of its whole term, and is looked at again halfway through, by someone who did not sign it.

```svg alt="Two lines of accumulated spending over twelve months. Promising everything starts lower and ends at 8,400. Promising the floor starts higher, crosses between the fourth and fifth month and ends at 6,240" legenda="Accumulated spending over twelve months. Anyone who looks only as far as the fourth month chooses the red line. The contract lasts to the end of the chart."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M56 220H376" stroke="#64748b" stroke-width="2"/><path d="M56.0 220.0L82.0 204.9L108.0 189.9L134.0 174.8L160.0 159.8L186.0 144.8L212.0 129.7L238.0 114.7L264.0 99.6L290.0 84.6L316.0 69.5L342.0 54.5L368.0 39.4" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><path d="M56.0 220.0L82.0 202.4L108.0 184.7L134.0 167.1L160.0 158.1L186.0 149.1L212.0 140.0L238.0 131.0L264.0 122.0L290.0 112.9L316.0 103.9L342.0 94.9L368.0 85.8" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="8 4"/><circle cx="167.4" cy="155.5" r="7" fill="#facc15" stroke="#0f1419" stroke-width="2"/><path d="M167.4 145.5V96" stroke="#facc15" stroke-width="1.5" stroke-dasharray="4 4"/><text x="163.42857142857144" y="72" font-size="15" text-anchor="middle" fill="#facc15">here the better</text><text x="163.42857142857144" y="90" font-size="15" text-anchor="middle" fill="#facc15">plan moves ahead</text><text x="362" y="34" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">8,400</text><text x="340" y="138" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">6,240</text><text x="300" y="60" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">all now</text><text x="300" y="176" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">floor now</text><text x="56" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="134" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="212" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="290" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="368" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="212" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">months of contract</text></svg>
```

And if the company grows? Usage does not stand still at 600. At 4% growth a month, the 600 is back to 1,000 in thirteen months, and the large promise fills up by itself. Growth lengthens the life of the surplus, and so it favours Kenji. It should enter the sum with a firm question: is that growth in the forecast the sales team signed, or did it appear on the spreadsheet to justify the contract? The driver-based forecast in [aula:preverc] is where that number should come from.

## Whose saving was it? It depends on who spoke first
The bill fell from 1,000 to 420. Dalva says she saved 400. Kenji says his contract, 30% of 1,000, is worth 300. The total is 700, and only 580 left the bill. Is somebody lying?

Nobody is. Each measures their own action as if it had come first. The program splits Dalva's action in two, switching off 20% and resizing away 25% of the rest, and works out each gain in every possible order.

```python rodar
from itertools import permutations

left = {"switch off": 0.80, "resize": 0.75, "discount": 0.70}


def gains(order, bill=1000):
    """How much each action removes, in this order."""
    taken = {}
    for action in order:
        taken[action] = bill * (1 - left[action])
        bill *= left[action]
    return taken


every = [gains(order) for order in permutations(left)]
for action in left:
    values = [g[action] for g in every]
    mean = sum(values) / len(values)
    print(f"{action}: from {min(values):.0f} to {max(values):.0f}, mean {mean:.1f}")
print(f"total: {sum(every[0].values()):.0f} in any order")
```

The discount is worth from 180 to 300 depending on its place in the queue. The total does not change. The average over the orders is an answer with a name: the **Shapley value**, from cooperative game theory, used to share a common gain by each participant's average contribution. Here it gives 150 for switching off, 192.5 for resizing and 237.5 for the discount. The logarithm method, explained in [aula:finops], reaches 149, 192 and 239, almost the same by another route.

What is this good for? For clearing the quarrel out of the way. Agree **beforehand** which method will share the credit, and stop arguing. Or, better, do not share it: publish the total, with both names. Divided credit creates a bad incentive. Kenji gains more if he signs before Dalva reduces, and the report would praise him for locking in the waste.

```svg alt="Two bars that go from 1,000 to 420. In the top one, use takes 400 and price takes 180. In the bottom one, price takes 300 and use takes 280" legenda="Both bars end in the same place. All that changed is who was counted first. Adding the two largest pieces, 400 and 300, gives a saving the bill never showed."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="46" font-size="15" text-anchor="start" fill="#a9b7c6">use counted first</text><rect x="20.0" y="56" width="149.2" height="46" rx="4" fill="#475569"/><text x="94.6" y="76" font-size="15" text-anchor="middle" fill="#fff" font-weight="700">left</text><text x="94.6" y="94" font-size="15" text-anchor="middle" fill="#fff">420</text><rect x="171.2" y="56" width="62.8" height="46" rx="4" fill="#6aaeff"/><text x="202.6" y="76" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">price</text><text x="202.6" y="94" font-size="15" text-anchor="middle" fill="#14181d">180</text><rect x="236.0" y="56" width="142.0" height="46" rx="4" fill="#34d399"/><text x="307.0" y="76" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">use</text><text x="307.0" y="94" font-size="15" text-anchor="middle" fill="#14181d">400</text><text x="20" y="136" font-size="15" text-anchor="start" fill="#a9b7c6">price counted first</text><rect x="20.0" y="146" width="149.2" height="46" rx="4" fill="#475569"/><text x="94.6" y="166" font-size="15" text-anchor="middle" fill="#fff" font-weight="700">left</text><text x="94.6" y="184" font-size="15" text-anchor="middle" fill="#fff">420</text><rect x="171.2" y="146" width="98.8" height="46" rx="4" fill="#34d399"/><text x="220.6" y="166" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">use</text><text x="220.6" y="184" font-size="15" text-anchor="middle" fill="#14181d">280</text><rect x="272.0" y="146" width="106.0" height="46" rx="4" fill="#6aaeff"/><text x="325.0" y="166" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">price</text><text x="325.0" y="184" font-size="15" text-anchor="middle" fill="#14181d">300</text><path d="M170.2 50V106M170.2 140V204" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="200" y="226" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">the bill is 420 either way</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">from 1,000 at the start</text></svg>
```

## A lower price calls for more use
The discount has been signed. What do people do when a machine hour becomes 30% cheaper? They use more. A report that was not worth running before is worth it now. This is the **rebound effect**, studied for decades in energy: part of the expected saving comes back as consumption.

The sum depends on elasticity, which says how much usage responds to price. With constant elasticity $\varepsilon$, multiplying the price by 0.7 multiplies spending by $0.7^{\,1-\varepsilon}$.

| Elasticity | Usage becomes | Spending becomes | Real saving |
|---|---|---|---|
| 0 | the same | 70% | 30% |
| 0.5 | 1.20 times | 84% | 16% |
| 0.94 | 1.40 times | 98% | 2% |
| 1.2 | 1.53 times | 107% | none: more is spent |

Where does the cloud stand in this table? A 2026 paper gathered estimates from other studies for virtual machines: 1.2 for the early market, in 2013; from 0.63 to 0.94, on average, per machine group, in recent work; close to 0.5 in a third [@elasticidade2026, p. 5]. I read those numbers in the review, not in the originals. They speak of the whole market, where new customers arrive when the price falls. Inside a company, with systems already chosen, the response may be much smaller.

In energy, where there is more measurement, one review concludes that the direct rebound tends to lie between 5% and 40%, with most studies from 5% to 25%, and that there is little support for the claim that efficiency increases total consumption [@gillingham2016].

Is rebound bad? Not always. If the cheaper hour allowed a report that helps someone, the company swapped money for value. The problem is promising 30% and delivering 16% without knowing why. **After a discount, watch the quantity, not only the bill.** A smaller bill is the best hiding place for growing usage.

## "It never went above 600" in fourteen days proves less than it seems
Dalva's measurement covered a period. How much does it guarantee about the days it did not see? There is a short sum for this, and it assumes no curve.

::: teorema What zero teaches
If days are independent and each has the same chance $q$ of going over the limit, observing $n$ days with none going over is compatible, at 95% confidence, with any $q$ up to $1 - 0.05^{1/n}$, which is close to $3/n$.
:::

::: demonstracao
The chance of seeing none in $n$ days is $(1-q)^n$. The values of $q$ that still leave that chance at 5% or more satisfy $q \le 1 - 0.05^{1/n}$. Since $0.05^{1/n} = e^{-3.0/n}$, approximately, and $1 - e^{-x}$ is close to $x$ when $x$ is small, the limit is close to $3/n$.
:::

| Days measured without going over | The chance per day may still be as high as |
|---|---|
| 7 | 35% |
| 14 | 19% |
| 30 | 10% |
| 60 | 5% |
| 90 | 3% |

Two clean weeks still fit with one bad day a week. And the sum is generous, because it assumes equal days. Month end falls outside a fourteen-day window half of the time, and year end falls outside almost all of them.

The way out is rarely to measure for a year. It is **to make the error cheap**. Reduce in steps: from 1,000 to 850, a week watching the service's response, then 720, then 600. Each step is a measurement made at the new size, worth more than any projection from the old one. If going back takes twenty minutes, your certainty can be smaller. If it takes a night, it has to be larger. What measurement does not prove, reversibility buys.

## Cutting in half or joining two: the same saving, with different waits
Dalva wants to reduce the servers by 40%. There are two ways to remove half the capacity of a service running at 20% occupancy. Swap the machine for one at half the speed. Or join two equal services on a single machine. Both take occupancy to 40% and cut the same expense.

Use the simplest queue model, with random arrivals and one server. The mean response time is the time to serve divided by $1 - \rho$, where $\rho$ is the occupancy.

| Occupancy before | After | Half the speed: response becomes | Two in one: response becomes |
|---|---|---|---|
| 10% | 20% | 2.3 times longer | 1.1 times |
| 20% | 40% | 2.7 times longer | 1.3 times |
| 30% | 60% | 3.5 times longer | 1.8 times |
| 40% | 80% | 6.0 times longer | 3.0 times |

::: demonstracao Where the two columns come from
Before, the response is $s/(1-\rho)$, with $s$ the time to serve. At half the speed, serving takes $2s$ and occupancy doubles: $2s/(1-2\rho)$. The ratio is $2(1-\rho)/(1-2\rho)$. Joining two, the time to serve stays $s$ and arrivals double: $s/(1-2\rho)$. The ratio is $(1-\rho)/(1-2\rho)$, exactly half of the other.
:::

The saving is equal, and the wait is double in one of them. Joining has its own prices: one service can disturb the other, one failure takes down both, and it becomes less clear who owns the machine. The model is the simplest there is, and your system is not a single queue. The direction holds: **a smaller machine is also a slower machine**, and that does not appear on the occupancy chart.

# linhas
## Line 2: "peaks included" hides four questions
"Measurement, peaks included: 600 would meet demand." Almost all of the plan's safety lives in that line. Before accepting it, ask.

**Which resource was measured?** The processor is the most visible. The documentation of AWS's recommendation tool warns that memory is only analysed on machines with a monitoring agent installed [@awsoptimizer]. Without it, the recommendation comes out all the same, with one side in the dark. A database at 12% processor may have its memory full on purpose, because that is what avoids reading the disk.

**What does peak mean?** Reports tend to show the 95th percentile, the value exceeded only 5% of the time. In a month of 720 hours, 5% is **36 hours**. If they are scattered, fine. If they are the whole of promotion Friday, you planned the system to work every day except the most important one.

**How often?** A five-minute average erases a ten-second burst, and it is in the burst that people wait. The longer the interval, the roomier the machine looks.

**Do the peaks fall together?** Two services peaking at 80, one by day and one at night, fit in little more than 80. Peaking at the same hour, they need 160. Adding each one's peak overestimates; adding the averages underestimates. Add the **curves**, hour by hour, and take the peak of the sum.

The past helps to answer. Eli Cortez and colleagues showed that the behaviour of virtual machines on Azure was fairly consistent over time, seen customer by customer, and that a system predicted the band of average processor use of a new machine with 81% accuracy [@cortez2017]. Eighty-one is a lot for someone who runs millions of machines and can be wrong about one in five. For your payment system, one in five is not a good way to open the conversation. Use history to choose **where to start**, not to do without the test.

## The slack that pays for the bad day has a formula
Part of the 400 that is left over may be insurance against failure. How much insurance is needed? Suppose $n$ equal machines sharing the work, and that you want to survive losing one without going over an occupancy ceiling $u$.

::: teorema Maximum occupancy with one loss
If the work of $n$ machines has to fit in $n-1$ without passing the ceiling $u$, the normal occupancy of each cannot exceed $u\,(n-1)/n$.
:::

::: demonstracao
At occupancy $\rho$, the total work is $n\rho$. After the loss, each of the remaining $n-1$ receives $n\rho/(n-1)$. Requiring that to be at most $u$ gives $\rho \le u(n-1)/n$.
:::

| Machines | Maximum occupancy, with a ceiling of 80% |
|---|---|
| 2 | 40% |
| 3 | 53% |
| 4 | 60% |
| 10 | 72% |

A pair of machines at 40% each has no surplus at all. An automatic report would say both are 60% idle. The table suggests a better route than cutting: **four small machines at 60% instead of two large ones at 40%**. The work is the same, the insurance is the same, and the capacity paid for falls by a third. That is a swap, not a reduction in usage, and it only holds if the system knows how to share the work.

## Line 3: the discount has at least four shapes
"Offer: 30% off a monthly amount promised for a year." That is one shape among several, and each asks for something different in return.

| Shape | What you hand over | What happens if you are wrong |
|---|---|---|
| promise of usage or spending | certainty | you pay for emptiness |
| capacity that can be taken back | the right not to be interrupted | the work starts again |
| volume band | concentration with one supplier | you lose strength to leave |
| negotiated contract | time, volume, sometimes publicity | it depends on the terms |

The second row is the least understood. The supplier rents out spare capacity cheaply and warns that it may ask for it back. The AWS page says that availability varies significantly from moment to moment and that interruption is always possible [@awsspot]. How much cheaper? Paulo Henrique Silva, at the Federal University of Pernambuco, analysed 14.8 million price records from three suppliers over twelve months, and found prices up to 90% lower than normal in certain regions and types [@silva2025]. "Up to" describes the best case. Gustavo Portella, at the University of Brasília, measured it in use: an application comparing sequences of the Covid-19 virus ran, on average, at 40% of the normal price, keeping the machine for eight hours [@portella2021].

When does interruption spoil the saving? Suppose a task takes $H$ hours, interruptions arrive at random, $\lambda$ per hour, and the task starts from zero each time.

::: teorema The cost of starting again
The mean time to finish is $\dfrac{e^{\lambda H} - 1}{\lambda}$. With a price equal to a fraction $s$ of normal, the saving exists while $s\,\dfrac{e^{\lambda H}-1}{\lambda H} < 1$.
:::

::: demonstracao
Let $m$ be the mean time. The task finishes without interruption with chance $e^{-\lambda H}$. The time spent in each attempt is the smaller of $H$ and the moment of interruption, with mean $(1 - e^{-\lambda H})/\lambda$. If it was interrupted, it starts again: $m = \frac{1-e^{-\lambda H}}{\lambda} + (1-e^{-\lambda H})\,m$. Isolate $m$: $m\,e^{-\lambda H} = \frac{1-e^{-\lambda H}}{\lambda}$, and multiply by $e^{\lambda H}$. The relative cost is $s\,m/H$.
:::

With a price of 30% of normal:

| Interruptions expected during the task | Final cost, compared with normal |
|---|---|
| 0.1 | 32% |
| 0.5 | 39% |
| 1 | 52% |
| 2 | 96% |
| 3 | 191% |

A 70% discount disappears when the task is interrupted twice, on average. The remedy is saving progress. A ten-hour task, with one interruption expected every ten, costs 52% without saving and 32% saving every hour, before counting the time to save. **The discount belongs to whoever prepared the system to be interrupted.** Without that work, it is a bet. That is why reducing the rate and changing the architecture are not always separate subjects.

## Line 4: the contract terms turn information into money
"The promise is charged even if unused." That sentence puts a price on ignorance. Go back to Luzia's decision. A system that uses 200 may leave in six months. Promising 600 costs 5,040 over the year either way. Promising 400 costs 4,560 if it leaves and 5,760 if it stays.

What chance of leaving makes the two equal? Let $p$ be that chance: $4{,}560\,p + 5{,}760\,(1-p) = 5{,}040$, and $p = 0.6$. Below 60%, promise 600. Above it, promise 400. Nobody needs to know the exact chance. You need to know **which side of 60% it is on**, and that is a five-minute conversation with whoever looks after the system.

How much is asking worth? If someone knew the answer today, they would choose 4,560 or 5,040, as the case may be. With a 60% chance, the average would be $0.6 \times 4{,}560 + 0.4 \times 5{,}040 = 4{,}752$. The best choice without knowing costs 5,040. The difference, **288 a year, is the most the answer is worth**, in people's time or in waiting. Now it is clear why "wait six months" loses in both futures: it buys the information for more than it is worth.

This gives committees a rule. Before postponing a decision "to get more data", work out how much the data can change the result. If it is less than the cost of waiting, decide today.

## Lines 5 and 6: the queue of the five actions
The two orders on the sheet are a case of a larger queue. The criterion is not the size of the saving. It is the relation between what is at risk and what is already known.

| Order | Action | What you need to know | If it goes wrong |
|---|---|---|---|
| 1 | switch off what has neither use nor owner | whether anyone complains | switch it on again in minutes |
| 2 | promise the certain floor | what will live longer than $(1-d)T$ | you pay for emptiness to the end |
| 3 | resize | peaks, memory, failure | go back to the old size |
| 4 | swap the type | performance per unit of work | go back, with effort |
| 5 | redesign | whether the system will exist in two years | months of work |

Step 2 appears before step 3, and that seems to contradict the first pass. It does not. What comes before resizing is the promise **of the floor**, the part resizing will not reach. The promise of the rest comes after. The order holds slice by slice, not for the whole bill.

Two cases turn the queue around. If there is an approved migration, with a date and money, step 5 has already happened on paper, and steps 3 and 4 in the old system may not pay off. And if the service is falling over, none of them comes first.

## Swapping asks for a sum per unit of work, not per hour
Suppose an old machine at 1.00 an hour, which serves a thousand requests a second, and a new one at 0.90, which serves 1,200. By the price list, the new one is 10% cheaper. Per unit of work done:

| | Price per hour | Requests per second | Price per thousand |
|---|---|---|---|
| old | 1.00 | 1,000 | 1.00 |
| new | 0.90 | 1,200 | 0.75 |

The saving is 25%. The opposite case exists: a machine 20% cheaper and 30% slower works out dearer. These numbers are made up, and the lesson is that **the price list does not contain the answer**. It only appears when you measure your own program on both. An hour's test on each side usually settles it.

Swapping is Farrell's allocative efficiency in practice, and it has a link with line 4: a promise tied to one type of machine turns every new generation into a problem. When signing, ask what happens if you change type halfway through.

## Paying per request or paying for the machine that stays on
The most common swap today is another one: leaving a machine that stays on for a service that charges by use. No requests, no bill. When does it pay?

Let $M$ be the machine's monthly cost and $c$ the price per thousand requests on the other service. The two break even at $M/c$ thousand requests a month. With made-up numbers, a machine at 100 and a service at 0.25 per thousand break even at 400,000 requests. Below that, pay per request. Above it, keep the machine.

The sum has three traps. **Growth crosses the line without warning**: a service born with 100,000 requests that doubles every six months passes the point within a year. Write down the break-even point and the date when the forecast reaches it. **The pattern matters more than the total**: 400,000 requests spread over the month fit on one machine, and the same 400,000 within two hours do not. And **the team's work moved elsewhere**: whoever stopped looking after the machine now looks after limits, queues and the service's waiting times.

The machine also has slack that the other service neither charges for nor offers. Switched on and paid for, it takes one more task free of charge.

## How far to go: the last cut worth making
You can optimise for ever. There is always one more disk, one more old version, one more server 5% too large. The queue needs a stopping point, and it comes from four numbers: the monthly saving $s$, the share that tends to be realised $r$, the months of life the system has left $h$ and the effort $e$, in money. The action is worth it while $r\,s\,h > e$.

The number most often forgotten is $h$. A resizing that saves 50 a month, with 60% realised, in a system that dies in eight months, is worth $0.6 \times 50 \times 8 = 240$. If it costs two people a day, it no longer pays. The same resizing in a system that will live for five years is worth 1,800.

There is also a cost that no field on the form shows: what those people did not do. A team that spent the quarter saving 3% may have put off the feature that would bring customers. When the list reaches the small actions, the question stops being "does this pay for itself?" and becomes "is this the best use of this week?". Stopping with a known, written surplus is a respectable decision. It is worth more than chasing zero waste, which does not exist.

## The same queue serves software licences
A good part of the technology bill is not even about machines. It is subscriptions per person. The three ways out still hold, under other names.

| Way out | In servers | In subscriptions |
|---|---|---|
| usage | switch off what nobody calls | take back the licence of anyone who has not logged in for 90 days |
| swap | another type of machine | a simpler plan for people who only read |
| rate | a one-year promise | a discount at renewal, by volume |

The trap in the order is the same. Whoever renews for three years before taking back idle licences pays for emptiness at a discount. And a care appears that servers did not ask for: the list of who has not logged in for 90 days is a list of **people**. It may include someone on maternity leave, off sick or on holiday. Ask the team instead of cutting by the list, and do not use it to judge anyone. The metrics of that market are in [aula:saas].

## The same order, before signing: a Brazilian public contract
The rule "usage first, then price" also holds for those who have not spent anything yet. In 2023 and 2024, Brazil's Federal Court of Accounts followed a joint purchase of cloud services and pointed to the missing record of how quantities had been calculated. When the sum was redone, one of the bodies reduced its share from R\$164 million to R\$84 million [@tcu2024].

Negotiating 10% off the 164 would have looked like a victory, and would have been worth 16 million. Reviewing the quantity removed 80. The proportion is Swallow's, on another scale. So is the caveat: a budget is a ceiling, and nobody knows how much would have been spent. For people who work with public tenders, the consequence is concrete: the quantities spreadsheet deserves more hours than the price survey. The legal framing is a matter for the contracting department, not for this lesson.

## How to ask the people who look after the system for a reduction
The report reaches the team with a list: "37 oversized machines, saving of 400". The answer is nearly always silence. The request has three defects. It accuses, it does not mention the risk and it offers no way back. Compare it with this one, made up:

"Dalva, your team knows the reason for each size, and I do not. I picked out the five machines with the largest apparent surplus. Which ones should I leave alone, and why? For the others, I suggest a 15% step on one of them, on Tuesday, with a way back in twenty minutes. I will be there with you. The saving goes on the dashboard under the team's name."

The request starts from what the other person knows. It turns 37 into five. It shares the risk, in the gesture of being there. And it gives back the credit. The "why" of the untouchable machines becomes documentation, and next quarter nobody asks again.

If the answer is "we have no time", treat it as true information. The choice goes back to whoever sets priorities: take something off the agenda, or accept the surplus in writing.

## The form for a proposed saving
Filled in for Swallow's resizing. It fits on half a page and travels with the request.

| Field | Filled in |
|---|---|
| Action and type | reduce servers from 1,000 to 600; usage |
| What stays the same for the people who use it | response within 300 ms at peak; survives losing one machine |
| Measured how | processor and memory, 60 days, minute by minute, including the last promotion |
| What was not measured | year end |
| Planned saving, on what is left | 400 a month, before the discount |
| How much was realised in the last three | 60% of the plan |
| Expected saving | 240 a month |
| Effort | three weeks of two people |
| How to undo it, and how fast | return to the previous size, 20 minutes |
| Who feels it if it goes wrong, and who decided | drivers using the app; Dalva |
| When to look again | 30 days later, with quantity and bill |

The realised field changes the conversation most, and the next part explains why. If your company does not have that number, the first piece of work is producing it.

# quebre
## After multiplying correctly, there is still reality to discount
Kenji corrected the slide from 70% to 58%. The number is now properly worked out. Will it happen? Research on energy saving has an uncomfortable answer, because there somebody measured.

In the United States, a public programme refurbishes the homes of low-income families so that they use less energy. Engineers calculate the saving beforehand. Meredith Fowlie, Michael Greenstone and Catherine Wolfram followed about 30,000 families in Michigan, drawing lots for who would be encouraged to take part. The projected saving was more than three times the one that happened [@fowlie2018]. In money, the models predicted more than 9,000 dollars per home over the life of the improvements. Some 2,400 came, for a cost of 4,580 [@jpal].

It was not one place's bad luck. A study in Illinois found 51% of the projection and gathered others: 38% in Michigan, 58% in Wisconsin, 73% in Massachusetts [@christensen2023, p. 2]. And it broke the gap down. Up to 41% came from optimistic models. Another 43% varied with the **quality of whoever did the work**. Rebound explained 6%.

Part of the distance may also be an effect of choosing, which the next section explains. The cloud is not a house. The parallel lies in the mechanism: the saving is calculated by a model, beforehand, by someone who will not measure afterwards. Translate the three causes.

| In the refurbishment | In the cloud, by this lesson's analogy |
|---|---|
| the model overestimated wall insulation | the tool recommends the size without seeing the memory |
| the work varied from crew to crew | one team resizes 30 machines, another resizes 4 and stops |
| people heated more | the team uses the room to run something else |

**Promise the plan times your own record of realisation.** If the last actions delivered 60%, Dalva's 400 becomes 240 on the board's spreadsheet, and the 400 stays as the team's goal. The first time, it hurts. By the second, your word is worth more than that of the colleague who promises double.

```svg alt="Four bars of realised saving compared with the projection: 38%, 51%, 58% and 73%, against a line at 100%" legenda="Each bar is a home refurbishment programme in the United States. The line at 100 is what the models promised. None got there. These are homes, not servers."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="30" font-size="15" text-anchor="start" fill="#e6edf3">Michigan</text><rect x="20" y="37" width="300" height="18" rx="4" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="20" y="37" width="114" height="18" rx="4" fill="#6aaeff"/><text x="332" y="52" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">38%</text><text x="20" y="78" font-size="15" text-anchor="start" fill="#e6edf3">Illinois</text><rect x="20" y="85" width="300" height="18" rx="4" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="20" y="85" width="153" height="18" rx="4" fill="#6aaeff"/><text x="332" y="100" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">51%</text><text x="20" y="126" font-size="15" text-anchor="start" fill="#e6edf3">Wisconsin</text><rect x="20" y="133" width="300" height="18" rx="4" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="20" y="133" width="174" height="18" rx="4" fill="#6aaeff"/><text x="332" y="148" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">58%</text><text x="20" y="174" font-size="15" text-anchor="start" fill="#e6edf3">Massachusetts</text><rect x="20" y="181" width="300" height="18" rx="4" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="20" y="181" width="219" height="18" rx="4" fill="#6aaeff"/><text x="332" y="196" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">73%</text><path d="M320 14V222" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="318" y="240" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">promised: 100%</text></svg>
```

## The list of the largest savings disappoints even without optimism
Suppose an honest tool. It errs upwards and downwards in equal measure, with no bias at all. You take the list of recommendations, sort it by saving and start with the largest. The result will still come in below the forecast. James Smith and Robert Winkler named the phenomenon: the **optimiser's curse**. The disappointment does not come from the estimate. It comes from the choice [@smith2006].

The mechanism fits in one sentence. Whatever sits at the top of the list is there, in part, because its estimate was wrong on the high side.

See the size of it. Imagine machines that would all save exactly 100, and a tool whose error has a deviation of 40. The top of the list will show:

| Machines on the list | Saving the first one promises, on average | True saving |
|---|---|---|
| 5 | 147 | 100 |
| 10 | 162 | 100 |
| 20 | 175 | 100 |
| 50 | 190 | 100 |

The longer the list, the larger the disappointment, with the same tool. A company with fifty candidates and one with five will reach opposite conclusions about its quality.

Smith and Winkler recommend correcting the estimate before sorting, with a disciplined scepticism: pull each number towards the group mean, and pull harder when the estimate is less certain. In a simple version, this lesson's own:

$$ \text{corrected} = \text{mean} + k\,(\text{estimate} - \text{mean}), \qquad k = \frac{\text{true variation}}{\text{true variation} + \text{error variation}} $$

The variations are variances. If true savings have a deviation of 30 and the error has a deviation of 40, then $k = 900/(900+1{,}600) = 0.36$. A recommendation of 175, in a group with mean 100, becomes $100 + 0.36 \times 75 = 127$. That is the one that goes into the plan.

If you do not know the variations, there is a short cut that uses what has already been done: the realisation rate of past actions, **measured on those that were at the top**. It already contains the curse, the optimism and the execution, all three together.

## A 25% saving that belonged to the billing rule
A dissertation at the University of Brasília proposed a system that switches machines on and off by forecasting the load. The abstract announces response time up to 70% shorter and cost about 25% lower than the cloud's common mechanism [@cavalcante2020]. The tables tell a more interesting story [@cavalcante2020, p. 73].

| Experiment | Billed by the **minute**: common | proposed | Billed by the **hour**: common | proposed |
|---|---|---|---|---|
| 1 | 51 | 55 | 240 | 120 |
| 2 | 91 | 137 | 360 | 300 |
| 3 | 170 | 256 | 420 | 300 |

Measured in machine minutes, the new system **used more** in all three experiments, up to 51% more. Billed by the full hour, it cost less in all three. How? The common mechanism switched machines on and off quickly, and each one paid a whole hour for a few minutes. The proposed one kept machines on for longer and made use of hours already paid for. The author says this clearly and warns that a change in the billing rule would mean adapting the solution.

The case shows something the theory only suggested: **usage and rate are not two independent dials**. The billing rule decides which behaviour is economical. When it changes, yesterday's optimisation becomes today's waste. So write next to each adjustment the rule that justified it. And read the table, not only the abstract.

## Low processor use, in the middle of an outage
On 4 January 2021, the messaging service Slack went down on the first working day of the year. The public account by the company's engineers carries a detail that is precious for this lesson. A network problem made the programs on the web servers wait longer for replies. A program that waits does not calculate, and processor use **fell**. The automatic system read the fall as surplus and began to **switch servers off** [@slack2021].

Soon afterwards, another indicator, the number of busy workers, went up and asked for more machines. The company tried to add 1,200 servers in fourteen minutes and ran into other limits. The automatic reduction did not cause the outage: that came from the supplier's network, saturated on the return from the holidays. It made a bad day worse, not least because it took down machines on which people were investigating the problem.

The sentence to keep: **low processor use means the machine is not calculating. It does not mean that nobody needs it.** Before reducing by occupancy, put next to it a measure of what the machine delivers: response time, queue, busy workers. The account is the company's own, which has an interest in how the story is told, and even so it exposes its own configuration errors.

## The list sorted by the best ratio puts the worst first
Every optimisation spreadsheet has a column that divides: saving per hour of effort, percentage reduction, return on investment. You sort by it and start at the top. Simon Taylor showed that a famous version of that gesture is wrong.

Governments rank actions against emissions by **cost per tonne avoided**. When the action costs money, it works: a lower cost per tonne is better. When the action **makes a profit**, the ratio goes haywire. Suppose two FinOps actions that each save 100 a month. The first avoids 10 kilos of carbon, and the second, 100. The first one's "cost per kilo" is −10, and the second one's is −1. The lowest number wins, and the list puts first the action that avoids **ten times less**. Taylor proves that no other single-score formula repairs this for profitable actions, and proposes comparing on both criteria without merging them [@taylor2012].

The everyday version is the percentage. "We cut test costs by 90%" beats "we cut the database by 15%". If tests cost 20 and the database 900, the first is worth 18 and the second 135. **Sort by the value left after the effort, and show the other criteria in separate columns.** An action that loses to another on everything leaves the list. Among those that remain, the choice belongs to people.

## Medicine is also trying to stop doing what does not help
Switching off what does not help has a well-studied relative. Hospitals have been trying for years to give up tests and drugs of little value, and the field earned the name **de-implementation**. It has two findings that serve anyone who wants to reduce servers.

The first is about how it gets done. A review of eleven randomised trials, on inappropriate prescribing in hospitals, found seven with a positive result. The most common and most effective device was the **reminder at the moment of decision**: as you prescribe, the screen prompts you. Meetings and teaching materials had mixed results. Reluctance to accept the recommendation appeared among the barriers [@dunsmore2023]. The translation is direct, although by analogy: the suggestion of a smaller size pays more on the screen where a person chooses the machine than in an awareness talk. The subject continues in [aula:custocodigo].

The second is a warning about the report. Another review examined 227 trials of this kind. Only 8% stated what the effort of giving up the practice had cost. Only 19% stated the effect on spending; among those, it fell in 63%, stayed the same in 33% and rose in 5% [@falkenbach2023]. Even where people draw lots and measure with care, the cost of stopping tends to stay out of the sum. In your savings report, which row holds the time of the people who did the reducing?

One difference weighs in favour of the cloud. A withdrawn drug may be missed by someone in a way that cannot be undone. A server can be switched on again.

## The discount that creates usage to justify itself
The first pass warned that an empty promise is charged. There is a second effect, more discreet. With the promise signed, using more seems free. The British competition authority recorded, in 2025, what a qualitative study heard from customers: companies that used certain cloud services with no business need, **only to meet the spending target**, and others that migrated more systems than they needed to for the same reason [@cmacsa, p. 3]. These are accounts from some customers, and the document does not say how many.

The indicator of how much of the promise is used reaches 100% and turns green. It does not tell usage that serves from usage that fills. The question that does is: "if this promise expired tomorrow, would I switch this on again?".

## The case in which the machine resizes better than people
The previous examples may give the impression that resizing is dangerous. The largest published case says the opposite. In 2020 Google described a system that sets the processor and memory limits of each task by itself. Tasks tuned by it had, on average, 23% slack, against 46% for those tuned by hand. And the number of tasks seriously hit by lack of memory fell tenfold [@rzadca2020]. **Less slack and less failure, at the same time.**

How? People ask for slack once, out of fear, and never look again. The system looks all the time. Read also what the text itself warns. Winning adoption took work: recommendations had to be shown before being applied, some categories were migrated automatically, and teams were allowed to use rules of their own. The main comparison is between tasks that used the system and tasks that did not, and those that do not may be different. And the authors work at the company they describe.

The conditions matter more than the numbers. There is fine measurement, there is a way to undo things in seconds, and there are thousands of tasks, so that one mistake is not news. A single system, with five-minute measurement and a database that takes an hour to restart, has none of the three.

## Who pays for the saving
**Whoever waits.** A response that goes from 100 to 270 milliseconds does not appear on the bill. It appears to people with an old phone and a poor connection, who were already waiting longer than the rest.

**Whoever is on call.** Without slack, a problem that used to absorb itself becomes a phone call. Count the calls before and after the resizing, and treat an increase as a cost.

**Whoever is left with the contract.** The person who signed for three years changes jobs in the second. The discount goes on their CV, and the empty promise on the budget of those who stayed. Record the assumptions along with the signature.

**Whoever cannot negotiate.** Volume discounts favour those who are already large. A small cooperative pays the full price list, and for it reducing usage is almost the only lever. Much of the advice about rates was written for another size of company.

## When not to use this queue
- **The service is unstable.** First it has to work. Reducing size in a system that keeps falling over mixes two causes and delays both solutions.
- **The whole saving fits in a day's work.** Switch off what has no owner and stop there.
- **The system ends in a few months.** Do not resize, do not promise and do not swap. Set the date to switch it off.
- **Nobody measures what the service delivers.** Without that you will not know whether you optimised or cut. Measure for two weeks first.

# agora
## A four-week plan
| Week | What to do | What to show at the end |
|---|---|---|
| 1 | list what has neither owner nor use; give notice; switch off without deleting | how many complained, and about what |
| 2 | find the floor: what will live longer than $(1-d)T$, with the name of whoever confirms it | a short list, with end-of-life dates |
| 3 | take the floor to whoever negotiates; choose five machines for the first step | a proposal with the cost of the whole term |
| 4 | take the first step on one; measure response and quantity; write the form | planned and realised, side by side |

In the fifth week, you will have the most valuable number on the list: your own realisation rate. With a single case, it is a guess. With ten, it is an argument.

**Switching off without deleting** is the detail that makes week 1 safe. Stop the machine, keep the disk, wait thirty days. The idle disk still costs a little, and that is the price of changing your mind.

## The spreadsheet of what is left
It replaces the column that misleads with one that multiplies. Five of Swallow's actions, with made-up numbers, in the order in which they will be done:

| Action | Type | What is left | Bill afterwards | Time to undo |
|---|---|---|---|---|
| switch off what has no owner | usage | 0.95 | 950 | minutes |
| resize | usage | 0.80 | 760 | twenty minutes |
| switch tests off at night | usage | 0.90 | 684 | minutes |
| change the machine generation | swap | 0.92 | 629 | days |
| promise what is left and certain | rate | 0.85 | 535 | a year |

Anyone adding the percentages would announce 58%: 5, 20, 10, 8 and 15. The bill fell by 46.5%. The last column does the work of ordering: the further down, the harder it is to go back. What is left after the contract is 0.85, not 0.70, because the 30% discount applies to only half of what remained, the certain part.

Add a column when the action ends: **what was left, measured**. It tends to be closer to 1 than the plan. The difference between the two columns, accumulated over a year, is your realisation rate.

## The meeting in which Kenji and Dalva stop competing
The dialogue is made up.

**Kenji:** "The supplier holds the 30% until Friday."
**Dalva:** "By Friday I will not have the 600 ready."
**Rogério:** "They do not have to be ready. They have to be certain. Which ones, Dalva, will still exist nine months from now, whatever happens?"
**Dalva:** "The database, the tracking and the invoicing. That makes 480. The other 120 I believe in, but I would not swear to it."
**Kenji:** "Then I sign for 480 on Friday. And the 120?"
**Rogério:** "That is 36 a month of discount we leave on the table if she is right, and a year of empty promise if she is wrong. We come back to the 120 in sixty days."
**Luzia:** "And what do I tell the directors?"
**Rogério:** "That the bill falls in two stages. The first has a date. The second has a range."

Notice the question that unlocked it: "what will still exist nine months from now?". It is the $(1-d)T$ rule in plain words, with the 8.4 rounded. Notice too that Dalva's certainty was not one single thing. There were 480 beyond doubt and 120 in doubt, and the spreadsheet said 600.

The 36 a month is 30% of 120, or 432 over the year. That is the price of the doubt, and it is worth comparing with what would be lost if the 120 vanished in three months. Exercise 2 does that sum.

## If you are the whole team
Many people read this lesson without having a Kenji, a Rogério or a Luzia. One person looks after the system, the bill and the contract, among other things. The queue shrinks to three gestures, once a quarter.

1. **Switch off what you do not recognise.** Stop it, write it down, wait thirty days.
2. **Ask what will still exist nine months from now.** If the answer is "almost everything" and the bill hurts, sign for a year on half of it. Half is a prudent guess, not a formula.
3. **Shrink one machine, the least frightening.** Watch for a week.

Leave the rest. With a small bill, your hour is worth more than the surplus. The dearest mistake at that size is not the oversized server: it is the three-year contract signed on a day of fright at the bill.

## Exercises, from the counter to the panel
::: exercicio 1. Usage, rate, swap or cut?
Classify and say what is still to be asked. (a) Moving tests to machines that can be taken back. (b) Reducing log retention from 90 to 30 days. (c) Renegotiating the support contract. (d) Moving afternoon reports to the small hours, on the same machine, and switching off the second.
:::
::: solucao
(a) Swap: the same type of machine, with another guarantee. You still need to know whether the test starts again or carries on.
(b) Cut: whoever investigates an old incident loses something. You still need to know who uses days 31 to 90, and whether the law sets a period.
(c) Rate, if the support is the same. If its level dropped, it is a cut with the name of a discount.
(d) Usage: the same work with one machine fewer. You still need to know whether anyone is waiting for the report at 17:00.
:::

::: exercicio 2. Dalva's 120
The discount is 30% for a year. (a) How much is lost over the year by not promising the 120, if they stay? (b) And how much is lost by promising them, if they vanish at the end of the third month? (c) With what chance of staying is promising worth it? (d) Rogério proposes deciding in sixty days. How much does that wait cost, if the 120 stay?
:::
::: solucao
(a) $120 \times 0.3 \times 12 = 432$.
(b) Promised, they cost $120 \times 0.7 \times 12 = 1{,}008$. At full price for three months, 360. The loss is 648.
(c) Promising gains 432 with chance $p$ and loses 648 with chance $1-p$. Break-even is $p = 648/(432+648) = 0.6$. Above 60%, promise.
(d) Two months without the discount: $2 \times 36 = 72$. That is cheap, if the doubt really shrinks within sixty days. If nobody does anything in that time, it is 72 thrown away.
:::

::: exercicio 3. Slack or surplus?
Three machines share a service, each at 45% processor at peak. The acceptable ceiling is 75%. The team wants to survive losing one. (a) Is there a surplus? (b) How much can traffic grow without touching anything? (c) A report proposes going down to two machines of the same size. What happens on the day of the failure?
:::
::: solucao
(a) The limit is $0.75 \times 2/3 = 50\%$. There are 5 points, or 10% of the occupancy allowed.
(b) $50/45 = 1.11$: about 11%.
(c) The total work is $3 \times 45 = 135\%$ of one machine. With two, 67.5% each. If one fails, the other receives 135%, more than it can do. The service stops on the day the slack was going to be useful. The saving of a third is real, and the report shows it without saying what it was buying.
:::

::: exercicio 4. A proof that added credit exceeds the total
Two actions leave fractions $a$ and $b$, between 0 and 1, of a bill $C$. Show that the sum of the declared savings, each measured on $C$, always exceeds the total saving, and work out the excess.
:::
::: solucao
Declared: $C(1-a) + C(1-b)$. Total: $C(1 - ab)$. The difference is $C(2 - a - b - 1 + ab) = C(1-a)(1-b)$, which is positive when both actions save something.
The excess is the product of the two savings. With 40% and 30%, it is 12% of $C$: exactly the distance between the slide's 70% and the true 58%. It grows when both actions are large, and is small when one of them is modest. That is why the mistake goes unnoticed for years and appears in the year of the big target.
:::

::: exercicio 5. The cheap machine that starts again
A processing job takes 6 hours. The machine that can be taken back costs 25% of the normal price, and there is on average one interruption every 4 hours. (a) Is it worth it without saving progress? (b) And saving every hour, with 5% more time to save? (c) If the result has to be out by 8:00, what changes?
:::
::: solucao
(a) $\lambda H = 1.5$. The factor is $(e^{1.5} - 1)/1.5 = 2.32$, and the cost is $0.25 \times 2.32 = 58\%$ of normal. It is worth it, on average.
(b) Each stretch has $\lambda c = 0.25$, with factor $(e^{0.25}-1)/0.25 = 1.136$. The cost is $0.25 \times 1.136 \times 1.05 = 30\%$.
(c) The average stops being the right measure. Without saving, the task takes almost 14 hours on average, and sometimes much longer. Saving, close to 7. With a deadline, save progress and keep a normal machine ready to take over from a certain hour. The price of that reserve enters the sum.
:::

## A qualifying question: the Umbu laboratory network
::: exercicio 6. Four advantages and one deadline
The fictional network Umbu runs medical tests in twelve towns. The data is made up and contradicts itself on purpose.

- The cloud bill is 200,000 a month: 120,000 in servers, 50,000 in databases, 30,000 in file storage. All at full price.
- A tool points to 45% surplus in the servers, or 54,000. It used average processor over 14 days. Memory is not monitored.
- Last year, the team forecast 20,000 a month of savings and measured 9,000. Two outages happened in the weeks after the reduction.
- The supplier offers 35% off for three years on 120,000, valid for ten days. The one-year offer, at 25%, has no deadline.
- A migration to a managed platform would remove 30% of the servers in nine months. The technical committee approved it. Its money is not in the budget.
- The sustainability director wants to announce the discount as a reduction in emissions.
- The finance director asked for 25% less by December.

Write the recommendation on one page: what to sign, what to reduce and in what order, how much to promise the finance director, and what to refuse.
:::
::: solucao
**How much the reduction should yield.** The team realised 45% of its forecast. The 54,000 becomes close to 24,000. And there is a larger doubt: without memory, with a fourteen-day average, the list serves to choose where to start.

**What lives long enough.** For one year at 25%, a slice has to live $(1-0.25) \times 12 = 9$ months. For three years at 35%, $0.65 \times 36 = 23.4$ months. If all the surplus identified goes, 66,000 is left. If the migration then takes 30% of that, 46,000 is left. That is the floor in the worst case.

**Defensible answer A: caution.** Sign for one year on 46,000. Saving: 11,500 a month, from the next bill. The next 20,000 may vanish in nine months, exactly the point where promising or not comes to the same. With no money for the migration, waiting for the budget decision is reasonable.

**Defensible answer B: the migration will not happen on time.** Projects approved without funds tend to slip. Sign for one year on 66,000: 16,500 a month. Whoever defends B has to say in writing what would make them regret it.

**The ten-day offer.** Three years on 120,000 costs 78,000 a month. If usage falls to 46,000, the network will pay 32,000 a month more than at full price. The short deadline is a sales technique. It is worth asking in writing for the same rate on a smaller amount.

**What to promise the finance director.** The request was 25%, or 50,000. What holds up: 11,500 certain from the contract, plus something close to 24,000 from resizing, arriving little by little. The two do not overlap, because the contract covers only the floor. That is about 35,000, or 18%, by December, with a range from 12% to 25%. Databases and files are 80,000 that nobody has looked at, and may close the gap. Say that, and not 25%.

**What to refuse.** Calling the discount a reduction in emissions: no machine was switched off. The reduction in usage can be announced, once measured.

**Last year's outages.** They came after the reduction, which does not prove that they came from it. Investigating costs little and changes the size of the first step. Medical tests have patients waiting. No first step on the system that releases results.

| Criterion | Marks |
|---|---|
| applies the realisation rate to the 54,000 | 2 |
| finds the floor and links it to the term of each offer | 2 |
| refuses the three years on 120,000, with a sum | 1 |
| notices the missing memory and the short window | 1 |
| promises less than 25%, with a range and a reason | 1 |
| separates discount from emissions | 1 |
| treats the outages as a question, and protects the critical system | 1 |
| points to the 80,000 outside the list | 1 |

Marks are lost for adding 45% and 35%, for signing so as not to miss the deadline and for ignoring the migration without saying so.
:::

## A research project that fits in a semester
**Question.** What fraction of the saving recommended by a resizing tool appears on the bill six months later?

**Method.** With permission from two or three companies, collect all the recommendations from one month. Record the predicted saving of each **before** any action. Draw lots so that half act now and half wait three months. Compare spending and quantity per service in the two groups.

**Measure.** The ratio between realised and predicted, with the whole distribution and not only the mean. Note also the reason for each recommendation refused: it is the data nobody publishes.

**Threats to validity.** Those who wait may act on their own. Services grow during the study, which is why you measure per unit of work. Companies that agree to take part tend to be the organised ones. And recommendations from the same system are not independent: draw lots by system, not by machine.

**Ethics.** No health, payment or emergency service enters the draw. Whoever looks after the system can refuse without justifying it to management.

# lembrar
## The debate: start with the price or with the usage?
::: debate In favour of starting with the price
A contract takes days and reaches the whole bill. Reducing usage depends on dozens of busy people and delivers half of what was promised. Each month without a discount on what will certainly stay is money lost, and this lesson's sum confirms it: $F\,d\,\tau$ is always positive. People who insist on "tidying the house first" tend to go for years with neither tidiness nor discount.
:::

::: debate In favour of starting with the usage
The discount calms everyone down. After it, the bill falls, the pressure goes, and the surplus is protected by contract. Usage is the only part that lowers both the bill and the emissions, and the only one that teaches something about the systems. Those who start with the price rarely come back.
:::

This lesson's position: each side defends its own slice. **The floor belongs to the first argument and the rest belongs to the second.** The common mistake is treating the bill as one block. And the second side's warning deserves a precaution: sign the floor in the same document in which the reduction of the rest gains an owner and a date.

## What is firm and what is a bet
| Claim | Standing |
|---|---|
| Savings in sequence multiply | arithmetic |
| Promising the floor now beats waiting | proved, if the floor really is a floor |
| Promising everything wins if resizing takes longer than $(1-d)T$ | proved, leaving out growth and price changes |
| A smaller machine responds more slowly | proved in the single-queue model; in your system, measure |
| Realised savings fall below projected ones | measured in homes, in several programmes; in the cloud, by analogy |
| A discount increases usage | likely; market estimates range from 0.5 to 1.2 |
| Automatic resizing reduces slack and failure | an account from one very large company |
| There is a typical percentage of savings | we found no independent measurement in this search |

The last row asks for attention. Reports by suppliers and consultancies speak of 20%, 30%, 40%. Whoever publishes them sells the service of finding the surplus, and the number is usually the predicted one.

## What is still open
::: aberto How much of the recommended saving is realised?
**Why it is open.** In energy, it took programmes with thousands of homes and decades of suspicion to measure the distance between projected and realised [@fowlie2018; @christensen2023]. In the cloud, we found no equivalent study in this search.
**How to investigate.** The project in the previous part.
**What would change the conclusion.** If realisation is close to 100%, the discount this lesson applies to promises is pessimism, and should go.
:::

::: aberto What is the rebound inside a company?
**Why it is open.** The estimates gathered in 2026 are for the market, for groups of virtual machines, and the authors themselves warn that they do not stand for computing in general [@elasticidade2026, p. 5].
**How to investigate.** Many contracts start on a date the teams do not know. Compare the quantity used before and after, in teams that see the price and in teams that do not.
**Threat.** The contract tends to be signed when the company already expects to grow.
:::

::: aberto Ordering actions when they interfere with each other
**Why it is open.** Taylor solves the case of independent, profitable actions, and his way out by double comparison does not give a complete order [@taylor2012]. In the cloud, resizing changes what is worth promising, and swapping changes what is worth resizing.
**How to investigate.** Formulate the queue as a decision problem in stages, with uncertainty about each saving, and compare it with this lesson's five-step queue on real bills.
**Threat.** The model demands probabilities that companies do not have. Test whether the order changes when they are wrong.
:::

## What would change this lesson's conclusion
If suppliers began to let promises be undone at no cost, line 4 would vanish, and signing for everything would be the natural first step. If resizing became automatic and instant, $\tau$ would be almost zero, and the floor would already be the usage. Both changes are under way to some extent, at different speeds depending on the service. Check the terms on the date you sign.

## Take this into Monday
- **When they show you a sum of percentages:** "how much is left after both?".
- **When they offer a discount:** "what part of this will still exist in $(1-d)T$ months?".
- **When a report says 'idle':** "what happens on the day the other one fails?".
- **When they promise a saving:** "how much was realised in the last three?".
- **When they ask for more time to decide:** "what will we know then, and how much can that change?".

Kenji had the right discount, and Dalva the right measurement. What was missing was the question that puts both in the same queue: what stays?
