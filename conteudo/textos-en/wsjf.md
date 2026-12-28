# ideia
## The ratio was born in a factory, and your queue inherited its conditions
The rule Joana used has a proof, a date and an address. In 1956 Wayne Smith published one of the first papers in scheduling theory. He showed that, with a single machine and a cost of waiting per unit of time for each job, the smallest total cost comes from ordering by the ratio of cost to duration. The open book edited by Lenstra and Shmoys tells this story and records that nobody quite knows where the plainest case, "shortest first", came from [@lenstra2020, p. 92-93].

The same ratio goes by several names. People who study queues call it the **cµ** rule: $c$ is the cost of waiting, and $µ$ is the speed of service, which is the inverse of the duration. People who study machines call it **WSPT**, for "weighted shortest processing time" [@lee2022, p. 4]. Product development received it from Donald Reinertsen, who has argued for cost of delay since an article in 1983 [@goljan2021, p. 49, 57]. SAFe, a method for coordinating many teams, adopted the name WSJF and swapped money for scores [@mattis2021].

Knowing the origin has one practical use. A theorem holds inside its assumptions. Anyone who uses the ratio in a prioritisation meeting is claiming, without saying so, that the team resembles that machine.

::: definicao The problem the ratio solves
There are $n$ jobs ready to start and one team that does one at a time, with no gap between them. Job $j$ occupies the team for $p_j$ weeks and costs $w_j$ per week until it is ready, in week $C_j$. We are looking for the order that minimises
$$ \sum_{j=1}^{n} w_j C_j $$
The **ratio** of $j$ is $r_j = w_j/p_j$. The rule says to put the largest ratios at the front.
:::

Read the definition as a list of promises. Every job has already arrived. There is one team. The loss is the same every week. Durations are known. Nobody depends on anybody. Everything on the list will be done. Each broken promise calls for an adjustment, and the "Read it line by line" part takes them one at a time.

## The ratio answers "in what order", not "is it worth doing"
This is the most expensive misunderstanding in the use of WSJF, and it does not show in the formula. The sum $\sum w_j C_j$ assumes that **all** the jobs will be done. The order changes how much is lost while waiting. It does not change what is gained at the end, or what is spent on doing the work.

An invented example shows the difference. There are six weeks of team time before the contract ends, and whatever is not ready will be abandoned.

| Job | Value if delivered | Weeks | Value per week of team time |
|---|---|---|---|
| Report | 60 | 2 | 30 |
| Integration | 100 | 5 | 20 |

The ratio puts the report first. That leaves four weeks, the integration does not fit, and the total delivered is 60. Doing the integration alone delivers 100. Neither sum is wrong. The question has changed, from "who comes first" to "who gets in".

Choosing what gets in, with a limit on team time or money, is the knapsack problem, and for that the ratio is a good guess rather than a guaranteed answer. The set of projects is the subject of [aula:portfolio]. Deciding whether a project deserves to exist is the subject of [aula:vpl]. WSJF comes in after both conversations: with the list already accepted, who waits for whom?

One warning sign works in any meeting. If someone uses a position on the list to say "we are not doing this one", the tool has left its place.

## Duration is the time the queue stands still, and only that
The first pass showed the mistake of dividing by effort. What remains is to say what duration means when the work has pauses, and here many spreadsheets err in the other direction.

Imagine a screen that needs one week of the team and then spends five weeks under review at the partner bank. While the bank reviews it, the team does something else. On the calendar the duration is six weeks. The team was occupied for one.

::: teorema The tail stays out of the divisor
Suppose each job $j$ occupies the team for $p_j$ and then spends $q_j$ waiting outside it, without blocking the others. The best order uses the ratio $w_j/p_j$, and $q_j$ changes nothing.
:::

::: demonstracao
The job is ready at $C_j + q_j$, where $C_j$ is the week in which the team lets go of it. The total cost is $\sum w_j C_j + \sum w_j q_j$. The second sum is the same in any order. Minimising the total means minimising the first, and that is the problem in the definition.
:::

Check it with invented numbers. The screen loses 20 a week, occupies one week and waits five. A report loses 15 a week and occupies three, with no waiting. By the calendar, the ratios are $20/6 = 3.3$ and $15/3 = 5$, and the report would go first: $15 \times 3 + 20 \times 9 = 225$. By occupied time, the ratio of the screen is 20, and it goes first: $20 \times 6 + 15 \times 4 = 180$. The wait at the bank is a reason to start **early**, and the calendar sum turned it into a reason to start late.

| What someone reports | What it measures | Does it work as a divisor? |
|---|---|---|
| effort, in person-weeks | how much work there is | only if one person does it all alone |
| calendar time | from start to finish, pauses included | only if the team stops during the pauses too |
| occupied time | how long the others wait because of it | yes |
| points or relative size | a comparison within the group | with care; see [aula:wsjfconta] |

The article from the very company that maintains SAFe divides by **job size**, estimated by the people who will do the work [@mattis2021]. Size stands in for duration when there is only one team and it works on everything in the same way. If one job can be shared among three people and another cannot, the stand-in misleads, as it did with the dashboard.

## SAFe's numerator is a sum, and the theory does not authorise it
With cost of delay measured in money, the numerator is a speed: how much is lost each week. SAFe asks for three scores, from 1 to 20, and adds them: value to the user and the business, time criticality, and risk reduction or opportunity enablement [@mattis2021].

Add up the scores of two requests of the same size, with invented numbers:

| Request | Value | Time | Risk | Sum |
|---|---|---|---|---|
| New catalogue, which earns the same whether it is out now or in three months | 13 | 1 | 1 | 15 |
| Payment fix, which is losing sales every week | 5 | 8 | 1 | 14 |

The catalogue goes first. Yet its own description says that waiting costs almost nothing. The value score carried the request by itself, because a sum lets high value make up for a lack of urgency.

What follows is this lesson's reading. **Value** is a total, in pounds. **Cost of delay** is a loss per week. The second depends on the first, but it passes through a question: what part of the value disappears with each week of waiting? If the answer is "none", the cost of delay is zero, however valuable the request may be. A sum of scores cannot say zero. A product could, and it would bring other problems of scale, which are left for [aula:wsjfconta].

The sum can also count the same thing twice. Whoever gave 13 for value because "the client wants it by March" will give a high score for time for the same reason.

The SAFe text recognises an important limit: the list that comes out of the sum is not final, and dependencies and available people have to be looked at afterwards [@mattis2021]. The method's reference article sits behind a login. We read the open definition and the 2021 text, published by the same company.

::: debate Money or scores?
**For money.** James Goljan and colleagues, from the United States Air Force, criticise methods that rely on expert judgement and propose estimating the loss per week in dollars [@goljan2021, p. 49]. The unit obliges each person to show where the number came from.

**For scores.** Many losses have no market price: the time of people who wait, trust, safety. The same authors admit that intangible benefits do not fit into an estimate in dollars and recommend the sum as a complement [@goljan2021, p. 52]. Scores fit into an afternoon.

**Where each side is right.** Money wins when the loss is already running and leaves a record. Scores win when the real alternative is not talking at all. The common mistake is to use scores and then speak of them as if they were pounds.
:::

## Cousins that use the same division
| Idea | What it divides by what | What it is for |
|---|---|---|
| WSJF | loss per week ÷ occupied time | ordering what has already been accepted |
| Simple return | total gain ÷ spending | saying whether it pays; see [aula:roiarmadilha] |
| Value over effort | value score ÷ effort score | talking; see [aula:impactoesforco] |
| RICE | reach × impact × confidence ÷ effort | comparing product bets; see [aula:rice] |
| Cost per year of life gained | spending ÷ (improvement × years) | choosing treatments; the Oregon case appears further on |

The shared shape misleads. Only the first row has Smith's theorem behind it, because only that row measures a loss that runs while someone waits and the time during which the queue stands still.

# imagine
## What the photocopier teaches and what it hides
**Where it is right.** One machine, one person at a time, known times. It is almost the problem of 1956. Whoever is quick frees the others, and the sum of the waits falls without anybody working harder.

**Where it misleads.** The photocopier suggests that all three people are in the same hurry, and that size decides alone. If the person with half an hour of copying has an ambulance waiting at the door, they go ahead of everyone. Size is half of the sum. The other half is how much each person loses per minute.

**What it hides.** The queue at the stationer's comes to an end. Yours takes in new people all day long. If someone with one page walks in every two minutes, the person with half an hour will never be served, and the rule will be working perfectly. Nor does the story say who authorised the queue-jumping. At the stationer's, whoever gives up a place is right there, sees the reason and can say no. On a list of requests, the person sent to the back tends to find out months later.

# preveja
## Shortest first is a temptation, and doing it on your own initiative is costly
Many people predict that serving the quick jobs first always helps. The theory says something narrower: it minimises the average wait **if** all waits cost the same and **if** choosing takes no time.

Maria Ibanez, Jonathan Clark, Robert Huckman and Bradley Staats looked at the second condition. They analysed 2.4 million radiology readings. Each person's queue came ready-made, and they could change the order. The doctors brought forward similar scans and the ones they expected to finish sooner. Because the scans were assigned at random, the study could estimate cause, and the result goes against intuition: leaving the given order reduced productivity, and putting the shortest first was especially harmful [@ibanez2018].

We read the abstract, not the article. It points towards the explanation: exercising the choice takes time, and that time may exceed what the better order gains [@ibanez2018].

The study measures productivity, and Smith's rule promises less waiting. They are different things, and a queue can improve on one and worsen on the other. The lesson for your team is modest: **order once, at a set moment, and leave the list alone until the next one.** Anyone who reopens priorities every morning pays the price of choosing every day.

## Starting everything looks fairer, and makes everyone late
Another common prediction: if two requests are equally important, sharing the week between them pleases both. Do the sum with two identical jobs, four weeks each, losing 10 a week each. The numbers are invented.

- One after the other: the first is out in week 4 and the second in week 8. Cost: $40 + 80 = 120$.
- Alternating, one week each: the first is out in week 7 and the second in week 8. Cost: $70 + 80 = 150$.

The second request gained nothing from the sharing. The first lost three weeks. Lenstra and Shmoys's book gives the general result: for a single team, with every job available, interrupting does not improve any sum of costs that grows with the delivery date [@lenstra2020, p. 94].

Decio Coviello, Andrea Ichino and Nicola Persico took the idea to the work of one person who keeps receiving projects. In their model, handling too many projects at once reduces output and lengthens completion times. The second part of the article matters to anyone who prioritises: the excessive splitting may come from **lobbying**, because each client or colleague pushes to have their project worked on ahead of the others [@coviello2014]. Having started becomes a way of calming whoever is asking. The cost of switching tasks is in [aula:multitarefa].

## When nobody knows the duration, sharing stops being foolish
The opposite prediction fails too: "so one at a time is always better". The proof of the rule uses known durations. Take that away and the story changes.

There is a field that studies queues in which the duration is discovered only at the end. There, the best-known strategy is to give every job an equal slice of time. With one machine and equal weights, it never costs more than twice the best possible result, and no strategy without information can guarantee less than that [@lindermayr2022, p. 1].

The guarantee assumes that switching jobs costs nothing, which is true of a computer and false of people. A human version remains, and it is this lesson's reading: if the duration of three requests is a mystery, spend a day or two on each one **to discover the duration**, and order them only then. The time spent investigating is an equal slice, with a date to end.

## The largest loss does not make the largest difference alone
Edu predicted that the 80 for delivery would settle everything. Split the cost of the queue into two parts and see where the loss that order can avoid comes from.

::: teorema The unavoidable and the avoidable
For any order,
$$ \sum_j w_j C_j = \sum_j w_j p_j + \sum_{i \text{ before } j} p_i\, w_j $$
The first part is the same in every order.
:::

::: demonstracao
Job $j$ finishes after its own duration and the durations of whoever came before: $C_j = p_j + \sum_{i \text{ before } j} p_i$. Multiply by $w_j$ and add over $j$.
:::

At Sunflower Stores, the unavoidable part is $80 \times 4 + 40 \times 8 + 30 \times 1 = 670$. That money is lost in any queue, because the work takes as long as it takes. The rest depends on the order:

| Queue | Unavoidable | Avoidable | Total |
|---|---|---|---|
| coupon, delivery, accounts | 670 | 280 | 950 |
| delivery, coupon, accounts | 670 | 320 | 990 |
| delivery, accounts, coupon | 670 | 520 | 1,190 |
| accounts, delivery, coupon | 670 | 1,000 | 1,670 |

Seen this way, Joana's gain is larger than it looked. She cut the avoidable wait from 520 to 280, almost by half. And the table shows where the next gain lies: **seven tenths of the cost of the best queue do not depend on the order.** They depend on the size of the jobs. Splitting the accounts work into parts that are already useful to someone touches a share that no prioritisation can reach.

# rodar
## Why the ratio wins: the proof fits into one swap
Edu and Joana tested all six queues. With ten jobs there would be more than three million, and with twenty nobody tests anything. The proof does away with testing. It looks at two neighbouring jobs and asks what changes if they swap places.

::: teorema Smith's rule
With one team, every job available and a constant loss per week, an order is the cheapest if, and only if, the ratios $w_j/p_j$ do not increase from the front to the back of the queue.
:::

::: demonstracao
Take any order in which job $i$ comes right before $j$. Call $t$ the week in which $i$ starts.

**As it stands:** $i$ finishes at $t+p_i$ and $j$ at $t+p_i+p_j$. **Swapped:** $j$ finishes at $t+p_j$ and $i$ at $t+p_j+p_i$. Whoever came before them and whoever comes after finishes in the same week in both cases.

The difference between the swapped cost and the current cost is
$$ w_i\,p_j - w_j\,p_i = p_i\,p_j\,(r_i - r_j) $$
If $r_i < r_j$, the difference is negative, and swapping saves money. So an order with a pair of neighbours out of order is not the best. That proves the "only if".

Now start from an order with falling ratios and compare it with an optimal order. By the first part, the optimal one also has falling ratios. The two can differ in the ties, and swapping neighbours with the same ratio does not change the cost. Therefore the two cost the same.
:::

The argument is the one in Lenstra and Shmoys's book [@lenstra2020, p. 93], written here with other letters. Two things in it are worth more than the rule.

**The swap does not depend on the rest of the queue.** To know who comes first, the coupon or delivery, nobody needs to know about the accounts work. That is why each job can have a number of its own. When that independence is lost, the number of its own is lost too, and the queue has to be compared as a whole.

**The formula says what a mistake costs.** Putting $i$ ahead of $j$ by mistake, when they are neighbours, costs $p_i\,p_j\,(r_j - r_i)$. If the ratios are almost equal, the mistake is almost free. [aula:wsjfconta] starts from there.

## The queue is a drawing, and the cost is the area
The swap proof convinces. The drawing lets you see. Put time on the horizontal axis. On the vertical axis, put the loss per week of everything that is **not yet ready**. At the start, the shop loses 150 a week, because everything is missing. Each delivery brings the line down a step. The area under the line is the total lost.

```svg alt="Two descending staircases. In Edu’s, the line stays high for a long time and the area is 1,190. In Joana’s, the descent starts more steeply and the area is 950" legenda="The height is the loss per week of everything still missing. The area is the total cost. The yellow line is the slope of each job: the steepest ones at the front make the area smaller."
<svg viewBox="0 0 400 396" font-family="system-ui"><rect width="400" height="396" fill="#0f1419"/><rect x="20" y="36.0" width="104" height="126.0" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="124" y="103.2" width="208" height="58.8" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><rect x="332" y="136.8" width="26" height="25.2" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M20 36.0L124 103.2" stroke="#facc15" stroke-width="3" stroke-linecap="round"/><text x="72.0" y="152.0" font-size="15" fill="#e6edf3" text-anchor="middle">delivery</text><path d="M124 103.2L332 136.8" stroke="#facc15" stroke-width="3" stroke-linecap="round"/><text x="228.0" y="152.0" font-size="15" fill="#e6edf3" text-anchor="middle">accounts</text><path d="M332 136.8L358 162.0" stroke="#facc15" stroke-width="3" stroke-linecap="round"/><path d="M20 162.0H376" stroke="#a9b7c6" stroke-width="2"/><text x="20" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">By loss</text><text x="380" y="24" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">area 1,190</text><rect x="20" y="208.0" width="26" height="126.0" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><rect x="46" y="233.2" width="104" height="100.8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="150" y="300.4" width="208" height="33.6" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><path d="M20 208.0L46 233.2" stroke="#facc15" stroke-width="3" stroke-linecap="round"/><path d="M46 233.2L150 300.4" stroke="#facc15" stroke-width="3" stroke-linecap="round"/><text x="98.0" y="324.0" font-size="15" fill="#e6edf3" text-anchor="middle">delivery</text><path d="M150 300.4L358 334.0" stroke="#facc15" stroke-width="3" stroke-linecap="round"/><text x="254.0" y="292.4" font-size="15" fill="#e6edf3" text-anchor="middle">accounts</text><path d="M20 334.0H376" stroke="#a9b7c6" stroke-width="2"/><text x="20" y="196" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">By ratio</text><text x="380" y="196" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">area 950</text><rect x="20" y="350" width="13" height="13" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="40" y="362" font-size="15" fill="#e6edf3" text-anchor="start">green: coupon, 1 week</text><text x="20" y="386" font-size="15" fill="#a9b7c6" text-anchor="start">vertical: loss per week still running</text></svg>
```

Each job goes down the staircase with its own slope, which is the ratio: height of the step divided by width. The coupon goes down 30 in one week, and is the steepest. For the area to be small, the descent has to be fast at the beginning. Putting the strongest slopes first bends the curve inwards, and nothing goes deeper than that. The open book on scheduling presents the same figure and treats it as a geometric justification of the rule [@lenstra2020, p. 95].

The drawing answers questions that come up in meetings:

- **"Why not finish the big one straight away?"** Because the line stays high for all of its time.
- **"What if we cut the big one in two?"** The descent gains a step in the middle, and the area shrinks, provided the first part is already useful to someone.
- **"What if another team arrives?"** The figure shrinks horizontally. The gain reaches everything still in the queue, not only the next job.

## The same sum, redone by anyone who wants to change the numbers
The program below tests every order and compares the best one with the ratio's. Swap the losses and the weeks for your own. If the ratio stops winning, some assumption was broken on the way in.

```python rodar
from itertools import permutations

jobs = {  # loss per week, weeks
    "delivery": (80, 4),
    "accounts": (40, 8),
    "coupon": (30, 1),
}


def cost(queue):
    week = total = 0
    for name in queue:
        loss, length = jobs[name]
        week += length
        total += loss * week
    return total


def ratio(name):
    loss, length = jobs[name]
    return loss / length


queues = sorted(permutations(jobs), key=cost)
for queue in queues:
    print(cost(queue), " > ".join(queue))

by_ratio = sorted(jobs, key=ratio, reverse=True)
print("by ratio:", cost(by_ratio))
```

## The price of a one-week favour
"It is a quick one, only a week." The request arrives on Monday, and whoever asks believes it costs nothing beyond the week. The area of the drawing has the answer.

::: teorema What it costs to put someone at the front
Fitting a job of duration $p_k$ at the beginning of the queue makes the others lose
$$ p_k \sum_{j \text{ in the queue}} w_j $$
more, whatever their order.
:::

::: demonstracao
Every job already in the queue finishes $p_k$ weeks later. Each one pays $w_j$ per week of postponement. The sum does not depend on the order, because the postponement is the same for all.
:::

In the shop, a one-week favour costs $80 + 40 + 30 = 150$ thousand. If the favour is fitted in after the coupon, it costs 120. After delivery, 40. At the end of the queue, nothing for the others.

The sum changes the conversation from "can you do this?" to "is this worth 150 thousand?". Whoever asked did not know the price, and had no way of knowing it, because the price falls on other areas. Economics calls this an **externality**: a cost that one person imposes on others without it appearing in that person's decision. The person who organises the queue is the only one who can see every side, and saying the number out loud is part of the job.

The same calculation works for a week of holiday, a week of planning meetings and a week of changing tools. All of them may be worth it, and all of them cost the height of the staircase on that day. A stop at the beginning of the queue costs more than the same stop at the end. That is no reason to refuse anyone a holiday. It is a reason to book it early, and to keep the list from growing without limit, because the height of the staircase is the sum of everything that has been promised.

## A published case, with the numbers on the table
Goljan and colleagues applied the sum in a software factory of the United States Air Force, Kessel Run. They used four improvements to two applications. The loss per week came from the hours of work each improvement would save, multiplied by an official table of cost per hour [@goljan2021, p. 52-53].

| Improvement | Loss per week, in dollars | Weeks | Ratio |
|---|---|---|---|
| Jigsaw 2 | 1,140 | 1 | 1,140 |
| Chainsaw 1 | 483 | 3 | 161 |
| Jigsaw 1 | 456 | 3 | 152 |
| Chainsaw 2 | 24 | 1 | 24 |

The ratio's order costs 6,456 dollars, according to the article. Order of arrival would cost 9,479 [@goljan2021, p. 53]. We redid all 24 possible orders. The first number holds, and it is the smallest of all. **The second does not come out of any of the 24.** The order in which the table lists the improvements, starting with Jigsaw 1, gives 9,501. The difference is 22 dollars and does not change the conclusion. It does change what you learn: even an article about defensible sums has a sum that the reader needs to redo.

The case is valuable for another reason. The authors state its size clearly: four short items, small amounts, a proof of concept [@goljan2021, p. 54]. Two weeks of meetings to save three thousand dollars would be bad business. The method pays for itself when the list is long or the losses are large.

Notice too what was left out. The saving counted is hours of work by military staff. What those people would do with the hours, and what the software does in the world, do not enter the column. Every loss per week is a cut-out, and somebody chose the scissors.

## The one-hour meeting that produces a defensible queue
This plan is a proposal of the lesson. It works for up to twelve requests that have already been accepted.

1. **Set aside whatever has a date (10 min).** Law, contract, event. These go to the calendar, not into the sum.
2. **Join whatever depends (5 min).** Anything that is useful only after something else goes in as a block. The sum for the block is in the next part.
3. **Write the loss as a sentence before the number (15 min).** "Every week, the call centre takes 300 calls that the screen would avoid." Whoever cannot write the sentence does not have a number yet.
4. **Give the number a unit, an owner and a date (10 min).** Pounds per week, name, day.
5. **Ask how long the team stops for (10 min).** The people who do the work answer, without seeing the loss column.
6. **Order the list and read its ends (5 min).** Do the first and the last make sense? If they surprise you, look for the mistake or the news.
7. **Record the exceptions with a price (5 min).** "Delivery goes ahead. It costs 40 thousand, and Edu signed."

Step 5 has a reason. In the SAFe text, size is estimated separately, by the people who will deliver [@mattis2021]. The separation makes it harder for someone to adjust the duration until a favourite request rises. It does not prevent it, and that is why the name of whoever estimated stays in writing.

# linhas
## Six promises, and what to do when each one breaks
The definition brought a list of assumptions. This is the same list, in the order in which teams tend to trip over it.

| Assumption | Breaks when | What to do |
|---|---|---|
| everyone has arrived | a new request turns up in the middle | recalculate with what is **left**, not with the original size |
| known duration | all you have is a range | divide by the mean, not by the optimistic value |
| nobody depends on anybody | B is useful only after A | treat A and B as a block |
| one team | there are two or more queues | use the ratio as a starting point and test |
| same loss every week | there is a date, a window or an accelerating loss | take it out of the ratio; see the shapes in [aula:atrasocusto] |
| everything will be done | time runs out before the list does | choose the set first |

The first four have an answer with a sum. Let us take them.

## Work already started: divide by what is left
In week 10, Joana's team is in the middle of the accounts work. It started in week 5 and has five weeks done. A new request arrives, which loses 12 a week and occupies two. The ratio of the request is $12/2 = 6$. That of accounts was 5. Someone suggests stopping.

The right sum uses what is left. Accounts still lose 40 a week, and now three weeks remain: $40/3 = 13.3$. Accounts win. Finishing first costs $40 \times 3 + 12 \times 5 = 180$. Stopping costs $12 \times 2 + 40 \times 5 = 224$.

The SAFe text says the method ignores costs already spent. That is true **when** the divisor is redone with the remaining time. Whoever keeps the original size in the spreadsheet treats an almost finished job as if it were at zero, and with each arrival the team leaves something half done.

The rule has a pleasant effect: work in progress grows stronger every week, because the divisor shrinks and the loss does not. Finishing what you started stops being moral discipline and becomes a result of the sum. It also says when to stop: if the estimate of what is left **grows**, the ratio falls, and the job may fairly lose its place.

## Uncertain duration: the mean goes into the divisor, the optimistic guess does not
Rui, from infrastructure, says the migration takes "two weeks, if nothing goes wrong". Half of the time something does, and it takes ten. Which number goes into the divisor?

For a team that does not interrupt what it has started, the order that minimises the average cost uses the loss divided by the **mean** duration. The result is Michael Rothkopf's, from 1966, and the proof is the same swap of neighbours, done with averages [@terietmole2023, p. 1]. Here, the mean is $(2+10)/2 = 6$.

Suppose the migration and a report lose 30 a week each, and the report takes five weeks for certain. The ratios are $30/6 = 5$ and $30/5 = 6$. The report goes first, with an average cost of $30 \times 5 + 30 \times 11 = 480$. The migration first would cost $30 \times 6 + 30 \times 11 = 510$. With the guess of two weeks, the ratio of the migration would be 15, and it would go first with room to spare.

There is a second way to get it wrong. Working out the ratio of each scenario, $30/2 = 15$ and $30/10 = 3$, and averaging the two gives 9. That also puts the migration first. **Average the durations first, and divide afterwards.** The average of a division gives too much weight to the short scenarios.

The consequence is awkward for anyone who estimates with optimism: "if nothing goes wrong" buys a place in the queue. Ask for the range and use its mean. How to do that is in [aula:faixa].

## When it pays to peek at a job before taking it on
The mean works when the team learns the duration only at the end. Often you can find out sooner. A fault may be trivial and be gone in a week, or run deep and need ten. After the first week, you know.

Invented numbers: the fault and a screen lose 10 a week each. The screen takes four weeks. The fault takes one with a 50% chance and ten otherwise, with a mean of 5.5.

| Plan | Average cost |
|---|---|
| the fault to the end, then the screen | 150 |
| the screen, then the fault | 135 |
| one week on the fault; if it is not solved, the screen; then the rest | 125 |

The third plan wins because the first week on the fault has a 50% chance of ending a loss of 10. The ratio of that week is $10 \times 0.5/1 = 5$, against $10/4 = 2.5$ for the screen. If the fault was not solved, the ratio of what is left falls to $10/9 = 1.1$, and it goes back to the end.

This sum of the "best opening stretch" has a name, the **Gittins index**, and it is optimal when you know the distribution of the durations and can interrupt at no cost. It is the basis of the court experiment that appears in the next part [@bray2016, p. 547-548]. In a team's practice, it becomes a rule of thumb: **a short, time-boxed investigation goes first when it may kill the problem.** The time box is essential. An investigation with no end date is the plan in the first row under another name.

## Dependency: the block has a single ratio
A small, dull request may be the door to a valuable one. Suppose A loses 2 a week and takes three weeks, B loses 40 and takes two, C loses 12 and takes two. B can start only after A. The ratios are 0.67, 20 and 6.

By the ratio, B would come first, which is forbidden. Many teams then follow the list and skip whatever is stuck: they do C, then A, then B, and pay 314. The best is A, B, C, for 290.

::: teorema The block
If a sequence $s$ has to be done whole and with nothing in the middle, then, in comparison with its neighbours, it behaves like a job with loss $w(s)$ and duration $p(s)$, each added up inside it.
:::

::: demonstracao
Swap block $s$ with a neighbour $k$. Every job in $s$ now finishes $p_k$ later, which costs $w(s)\,p_k$. Neighbour $k$ now finishes $p(s)$ earlier, which saves $w_k\,p(s)$. It is the same difference as in Smith's rule, with the sums in place of the values of a single job.
:::

```svg alt="Two queues. In the first, A and B together and then C, cost 290. In the second, C, then A and B, cost 314" legenda="The width is the duration. On its own, A looks unimportant. Together with B, it goes ahead of C."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><text x="20" y="30" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">The block travels together</text><text x="380" y="30" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">cost 290</text><rect x="20" y="42" width="150" height="40" rx="6" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="95.5" y="68" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><rect x="173" y="42" width="99" height="40" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="223.0" y="68" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><rect x="275" y="42" width="99" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="325.0" y="68" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">C</text><rect x="14" y="36" width="261" height="52" rx="9" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="20" y="122" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Skipping whatever is stuck</text><text x="380" y="122" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">cost 314</text><rect x="20" y="134" width="99" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="70.0" y="160" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">C</text><rect x="122" y="134" width="150" height="40" rx="6" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="197.5" y="160" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><rect x="275" y="134" width="99" height="40" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="325.0" y="160" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><text x="200" y="204" font-size="15" fill="#a9b7c6" text-anchor="middle">A opens the door for B, which loses 40 a week.</text></svg>
```

The block of A and B loses 42 and takes five weeks: ratio 8.4, higher than C's 6. The idea of treating a chain as a compound job is in the scheduling book, with the full method for chains and trees [@lenstra2020, p. 101]. For arbitrary dependencies, the problem is hard in the technical sense, and the practical way out is to test a few orders.

The management lesson: **nobody asks for A.** A has no champion, because its loss is 2. When the list is ordered request by request, the work that unlocks the others ends up last and looks irrelevant. Ask of each valuable item: "what has to exist first?". The search for dependencies is in [aula:dependencia].

The block also explains an honest use of SAFe's "opportunity enablement" score. It tries to give A a little of B's value. When B is on the same list, building the block is better, because it avoids counting B's value twice.

## Two teams: the ratio becomes a good guess
With more than one queue, the rule loses its guarantee. Tsuyoshi Kawaguchi and Seiki Kyan studied the case of identical teams: whichever team is free takes the next job from the list ordered by ratio. They proved that the cost never exceeds $(1+\sqrt{2})/2$ of the optimum, or about 1.21 times, and that this limit cannot be improved [@kawaguchi1986].

A small example shows the loss. There are two teams and three jobs with the same ratio, 1: two that lose 1 and take one week, and one that loses 2 and takes two. Starting with the small ones, the cost is $1 + 1 + 2 \times 3 = 8$. Starting with the large one, it is $2 \times 2 + 1 + 2 = 7$. The ratio ties all three and gives no warning that the order matters.

A limit of 21% in the worst case is good news. It means that, with similar teams, you can use the list and spend your energy on something else. The guarantee assumes that any team can take any job. When only one person knows how to touch payments, there is a queue for them and a queue for the rest, and whatever is in their queue has to be ordered separately. If that person is the bottleneck for everything, the duration that counts is **their** time, not the team's; see [aula:restricao].

## Dates: the calendar first, then the ratio
The first pass took the legal change out of the sum and tried three places for it. You can do that without testing everything.

1. Mark the items with a date and the last week in which each one can **start** without being late.
2. Order the rest by ratio.
3. Fit each dated item into the latest possible place that still meets the deadline, with some slack for the uncertain duration.

In the shop, the law takes three weeks and is due in week 5, so it starts at the end of week 2 at the latest. The coupon fits before it, and delivery does not. The order comes out as coupon, law, delivery, accounts, at a cost of 1,310, the best of the three in the challenge.

The method is a good guess, not a theorem. With several tight deadlines, fitting one in may break another, and then you compare more than one queue. The slack in step 3 has a sum of its own, in [aula:atrasocusto].

Why not invent a high ratio for the law and leave it on the same list? Because its position would be right by accident. A big score puts the law first, and the coupon waits three weeks for no reason: 1,400 instead of 1,310. A constraint says "until when". A score can say only "how much".

## Splitting well is worth more than ordering well
The shop's unavoidable part, 670, falls only if the jobs change. The accounts work occupies eight weeks and loses 40 until the last day. Compare three ways of splitting it, always after the coupon and delivery. The numbers are still invented.

| Split of the accounts work | What each part solves | Cost of the queue |
|---|---|---|
| whole | 40 at the end of the eight weeks | 950 |
| half and half | 20 after four, 20 after another four | 870 |
| what hurts most first | 25 after two, 15 after another six | 800 |
| analysis and then construction | 0 after two, 40 after another six | 950 |

The third row saves 150, without changing the order of anything and without an extra hour of work. That is more than half of what Joana gained by reordering Edu's queue. The fourth row splits into the same sizes and saves nothing, because the first part does not stop any loss.

From this comes the right question for the large item whose turn never comes: **which piece of it, done in two weeks, would stop more than half of the loss?** Sometimes there is none. A database migration may be worth nothing until the last day. In that case the low ratio is true, and the work needs a reserved place, not an inflated score.

Splitting has a limit. If breaking up the work adds preparation, testing or deployment, each part carries that cost. In exercise 5, one week of preparation per item is enough to reverse the order.

## No other loss curve accepts one number per job
That leaves the assumption of constant loss. It would be good to have a formula for each shape: one for an accelerating loss, another for a closing window. Michael Rothkopf and Stephen Smith shut that door in 1984. They proved that only two families of cost allow a simple index per job that always gives the optimal order: the linear one, which is the one in this text, and a class of exponential functions, linked to the discounting of money over time [@rothkopf1984].

The result is a vaccine. Any formula that promises one score per item **and** accepts deadlines, windows, losses that accelerate and losses that level off cannot be optimal in general. It may be useful as a guess, and whoever sells it ought to say so.

The reason lies in the swap proof. It worked because week $t$ vanished from the difference. If the loss grows with the square of the wait, $t$ does not vanish, and the answer to "who comes first, A or B?" starts to depend on **when** the question is asked. Nikhil Bansal, Christoph Dürr, Nguyen Kim Thang and Óscar Vásquez study exactly that case, with cost $w_j C_j^{\beta}$. They write that the order between two jobs is no longer well defined, since it varies with their place in the queue, and that for $\beta \ne 1$ the computational difficulty of the problem is not known [@bansal2015, p. 1-2].

For your list, the consequence fits on one line: **when the loss changes over time, redo the order over time.**

## A sheet for challenging each input
The first pass ends with Joana writing names beside the numbers. This sheet does the same for both sides of the division. The case is the shop's.

| Field | Faster delivery | The question that knocks it down |
|---|---|---|
| What is lost, in one sentence | customers who give up on seeing "arrives in 9 days" | does that happen every week? |
| Quantity per week | 160 abandonments, counted at the basket | how many come back and buy later? |
| Value per unit | £500 of margin | is it margin or is it sales? |
| Loss per week | £80 thousand | who redoes the sum in three months? |
| Share that delivery avoids | we assumed 100% | are those who give up over price in here too? |
| What makes the loss stop | nothing scheduled | does the June sale put an end to it? |
| How long the team is occupied | 4 weeks | what does it do while waiting for the couriers? |
| Range of the duration | 3 to 7 | what is the mean, rather than the most common value? |
| What has to exist first | nothing | has the new contract been signed? |
| Who estimated, and when | Edu, 5 January | who gains if this number goes up? |

The values are fictional. The fifth row cuts the most: if half of the abandonments are over price, the 80 becomes 40, and the ratio falls from 20 to 10. The shop's order does not change, because accounts have 5. **Challenging an input is not the same as knocking down the order.** It is finding out which inputs hold the order up.

The last question is not suspicion. It is the rule used for any witness with an interest in the case. It applies to whoever runs the meeting as well.

# quebre
## A court changed only the order and gained 111 days per case
Almost everything written about prioritisation is a report by someone who sells the method. The best test we found came from an unexpected place, the labour court of appeal in Rome, and changed nothing but the sequence of the work.

Each case needed, on average, 2.3 hearings. The custom was to schedule one at a time: once the first was over, the second went to the end of the diary, months ahead. Robert Bray, Decio Coviello, Andrea Ichino and Nicola Persico modelled the diary as a choice among many jobs of unknown duration and looked at the data. The chance that a hearing would close the case **grew** with its number: 29% at the first, 37% at the second, 45% at the third, 50% at the fourth [@bray2016, p. 548-551]. A case already open was nearer its end than a new one. By the logic of the index, it ought to go ahead.

```svg alt="Four rising bars: 29%, 37%, 45% and 50% chance of closing the case at the first, second, third and fourth hearing" legenda="The chance of finishing rises with each hearing. So carrying on with an open case is worth more than opening another. Data from the court in Rome, before the change."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">Chance that a hearing closes the case</text><path d="M26 200H380" stroke="#a9b7c6" stroke-width="2"/><rect x="42" y="113" width="58" height="87" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="71" y="105" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">29%</text><text x="71" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">1st</text><rect x="130" y="89" width="58" height="111" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="159" y="81" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">37%</text><text x="159" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">2nd</text><rect x="218" y="65" width="58" height="135" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="247" y="57" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">45%</text><text x="247" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">3rd</text><rect x="306" y="50" width="58" height="150" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="335" y="42" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">50%</text><text x="335" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">4th</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">number of the hearing</text><text x="200" y="272" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">A case already open is nearer its end.</text></svg>
```

From January 2011, six judges began to schedule at once all the hearings expected for a case. Another 44 carried on as before. The study followed both groups for years and compared the difference before and after.

| Measure | Estimated effect |
|---|---|
| time between hearings | 48 days less |
| duration of the case | 111 days less, 12% |
| rulings taken to the supreme court | 3.8 percentage points fewer |

The numbers are in [@bray2016, p. 554-555]. The fall in appeals surprised the authors themselves. The explanation suggested by the people in the court was memory: with six weeks between hearings, instead of nine months, whoever was judging still remembered the case [@bray2016, p. 547, 554].

Read the limits with the same care.

- **The cases were assigned at random, and the judges were not.** The president of one of the groups heard about the research at a workshop, contacted the authors and persuaded her five colleagues. The article argues that the group is representative, because its make-up is almost arbitrary [@bray2016, p. 550-551, 556]. Even so, it was a group with someone keen at its head.
- **They are six people.** The authors reshuffled the groups 10 thousand times to see how often chance would give stronger effects on the first two measures. It happened 14 times in one model and 368 in another, more demanding one [@bray2016, p. 555-556]. That is rare, not impossible.
- **The gain is one of stock.** Changing the order does not make anyone work faster for ever. It empties the queue once, and the duration falls because the queue is shorter [@bray2016, p. 552].
- **Nobody used loss in money.** Every case weighed the same. The experiment tests the half of the ratio that speaks of duration.

The third point deserves a pause. A board that buys WSJF expecting more deliveries per quarter will be disappointed. The order decides **who waits**. The number of deliveries depends on capacity and on the size of the jobs.

## In health care, ordering helps those most in need and does not always shorten the queue
Planned surgery is the place where the order of a list has been studied most. Dimuthu Rathnayake, Mike Clarke and Viraj Jayasinghe gathered the work from 2014 to 2019 on ways of prioritising patients to reduce waiting. Out of more than 5 thousand records without duplicates, 17 studies remained [@rathnayake2021].

The result fits into three sentences, and all of them are useful to a technology team. Ordering by need seems to give faster access to those who need it most. The **total** wait does not always fall, as the authors themselves recall in the introduction. And the evidence is modest: none of the studies that tested a method assigned the groups at random, the designs were too different for a meta-analysis, and the results are mixed [@rathnayake2021].

The second sentence seems to contradict Smith's rule, and does not. The rule promises the smallest **weighted** loss. A surgical list that puts the severe and lengthy case first increases the average wait in days and may reduce the suffering added up. Anyone who measures the success of prioritisation by average delivery time will conclude that it made things worse on the day it works.

Choose the measure before changing the order. If the aim is the loss, track the open loss, which is the height of the staircase. If the aim is each person's wait, track the longest wait, not the average.

## Oregon did the division, got the sum right and threw the list away
In 1990 the state of Oregon needed to decide which treatments it would pay for on behalf of poor people. A commission built a list of pairs of condition and treatment and ordered them by a formula: the cost divided by the improvement in quality of life times the years of benefit. It is the WSJF ratio upside down, with the smallest at the front.

The technology assessment office of the United States Congress redid the example of chronic middle-ear infection. The treatment cost 1,500 dollars, improved quality of life by 0.241 on the scale and lasted 69 years. The division gives some 90 dollars per adjusted year of life [@ota1992, p. 43]. The sum is right. What it carries is another story.

| Input | Where it came from |
|---|---|
| cost | the midpoint of 1 of 14 ranges |
| improvement | estimates from clinical panels and a telephone survey |
| duration | an assumed median age and a life expectancy fixed at 75 years |

The origins are in the same report [@ota1992, p. 43]. The commission abandoned the formula and ended up with a list ordered by service category, by judgement and by adjustments made by hand. Almost a quarter of the pairs, 24%, moved up or down by at least a hundred lines in that adjustment [@ota1992, p. 76].

Tammy Tengs and colleagues compared the lists with two rulers. Against the state's own cost and effect data, the 1990 list had a correlation of 0.99: the division was done properly. Against estimates in the economic literature, the correlation was **−0.08** [@tengs1996]. We read the abstract of that study. It sums up in two numbers what this lesson repeats: the order was faithful to the inputs, and the inputs did not look like anyone else's.

```svg alt="Two bars. The 1990 list has a correlation of 0.99 with the state’s own data and minus 0.08 with those of the economic literature" legenda="The same list, measured with two rulers. The full bar says the sum was done properly. The nearly empty one says that the numbers that went in were different."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">The 1990 list compared with</text><text x="20" y="54" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">the state’s own data</text><rect x="60" y="66" width="290" height="26" fill="#17202c"/><rect x="60.0" y="66" width="287.1" height="26" rx="4" fill="#34d399"/><text x="394" y="54" font-size="17" fill="#34d399" text-anchor="end" font-weight="700">0.99</text><text x="20" y="112" font-size="15" fill="#a9b7c6" text-anchor="start">the division was done well</text><text x="20" y="144" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">estimates in the literature</text><rect x="60" y="156" width="290" height="26" fill="#17202c"/><rect x="36.8" y="156" width="23.2" height="26" rx="4" fill="#fb8b8b"/><text x="394" y="144" font-size="17" fill="#fb8b8b" text-anchor="end" font-weight="700">−0.08</text><text x="20" y="202" font-size="15" fill="#a9b7c6" text-anchor="start">the inputs are not confirmed</text><path d="M60 60V98M350 60V98M60 150V188M350 150V188" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 4"/><text x="20" y="240" font-size="15" fill="#a9b7c6" text-anchor="start">0 = no relation</text><text x="380" y="240" font-size="15" fill="#a9b7c6" text-anchor="end">1 = same order</text></svg>
```

The report to Congress points to a cause that every team will recognise. The pairs were too broad. "Medical or surgical treatment" put together a consultation and an operation, with very different costs and effects on the same line [@ota1992, p. 78]. It is the six-month epic with a single score. **The ratio of a mixed bundle does not describe any of its parts.** Separating comes before dividing.

The second lesson is about power. The adjustment by hand was not a flaw in the process. It was the place where people said what the formula did not see. The problem, according to the report, is that another commission would be unlikely to arrive at the same list [@ota1992, p. 76]. When your team changes the order, write down the reason. A recorded exception is information. A silent one is a favour.

## A Brazilian court that had the size on the form and did not use it in the queue
In her master's dissertation at the Federal University of Santa Catarina, Ramila Rossa tells how the state's courts came to choose changes to their case management system. Before 2016, priority often came from the political climate or from the rank of whoever asked [@rossa2019, p. 80]. A subcommittee of judges gathered the requests, classified them all in two ten-hour meetings and rejected 74 of the 263 [@rossa2019, p. 70].

The contract with the supplier allowed, per cycle, about 150 function points, a measure of size, give or take 25%. To build the queue, the group used the **GUT** matrix, from the Portuguese words for severity, urgency and tendency to get worse, each scored from 1 to 5 [@rossa2019, p. 70-71]. The form for each request carried the size estimate, in a field of its own [@rossa2019, p. 69-70].

Notice what happened, and the reading is the lesson's. The size was on the form and was the scarce resource of the contract. The formula for the queue does not use it. Two requests with the same GUT score, one of 10 points and one of 100, are tied, although the second uses up two thirds of the cycle and makes the others wait for the next one.

The three letters of GUT describe the numerator well. Severity is the size of the loss. Urgency is the time left. Tendency is the shape of the curve. The divisor is missing. Anyone already using GUT can take a step without changing method: put the size beside the score and ask, of the first two, how long each one makes the rest wait.

The dissertation also shows the gain that does not depend on a formula. Moving from "who asked" to one form for everybody changed what could be challenged. It describes the process and does not measure whether the choices improved.

## Who is left behind when the queue is efficient
The sum of the losses is a single number, and it does not say on whom it fell. Consider a list that receives, every week, a one-week request that loses 10. There is an old request with a ratio of 1. Every week, the new one wins. The old one will **never** be done, and the rule is right by its own measure: serving it would make the others lose more.

The law has dealt with this case. Brazil's Code of Civil Procedure of 2015 created a queue for court decisions: the order in which cases became ready, with a public list on the internet. Before the code came into force, another law inserted the word "preferably". The article also brings exceptions, among them legal preferences and urgent cases with a written reason [@cpc2015, art. 12]. Paulo Victor de Carvalho Mendonça studied the rule at the University of Brasília and ties it to equality and impartiality: keeping anyone from picking cases without giving a reason [@mendonca2022, p. 36-37].

Compare the two queues. The law's costs more total waiting. It buys something else: anyone can know their own place, and nobody goes ahead without leaving a trace. The dissertation suggests that buying it takes work. Of 13 judges' offices at the Superior Court of Justice that answered a questionnaire, 7 said they had no systematic method for looking after the duration of newly arrived cases [@mendonca2022, p. 57-58].

Ordinary people also expect order of arrival. Rongrong Zhou and Dilip Soman proposed, with three studies, that the strongest offence in a queue is to see someone go ahead. Unequal waiting time weighs only when order of arrival has been respected [@zhou2008, p. 262]. In the first study, 60 students in Hong Kong imagined a licence application that took longer than a friend's, with nobody jumping the queue, and satisfaction fell [@zhou2008, p. 267-268]. These are situations imagined by students, and what you can take from them is the direction of the effect.

A doctoral thesis from Amsterdam, by A. El Haji, tested a way out: what if those in a hurry **compensated** those who give up their place? In the laboratory, the people in the queue placed bids, and the amount paid stayed with the others. The efficiency of the queue rose under both rules tested. One of them treated the position as the property of whoever arrived first. The other auctioned each place among all of them, and it was the one judged fairer and preferred by 63% [@elhaji2017, p. 153, 157-158]. The result suggests that order of arrival is not sacred when those who wait receive something for it.

Inside a company, nobody pays for a place in cash. There are similar currencies: a guaranteed date for whoever gave way, the first slot of the next cycle, a stopgap while they wait.

::: exemplo The price of promising a date
At Sunflower Stores, accounts come last. Suppose the work has been postponed for three cycles in a row and Joana wants to guarantee that it goes out now, in first place. The queue accounts, coupon, delivery costs 1,630, against 950. The guarantee costs 680.

A weaker guarantee, "it goes second", with coupon, accounts, delivery, costs 1,430. That is still 480. And splitting the accounts work in two, with a first part of two weeks that already serves half of the people, may cost close to nothing. The number does not decide whether accounts deserve their turn. It shows that the third idea needs to be examined before the others.
:::

## The rule punishes what is large, and people learn that
Anyone who discovers that the divisor is in charge starts to divide. That is good when each part is useful to someone. It is bad when the first part is "analysis" and delivers nothing: the loss does not stop, and its ratio ought to be zero.

Three adjustments by people who want to win the queue, all fictional and all familiar:

- **Slicing without value.** "Phase 1" gets a high score and delivers a document. Ask: what loss stops on the day after phase 1?
- **Shrinking the duration.** The job goes in at two weeks and stays for ten. Ask: what was the average of this area's last five estimates?
- **Adding up everybody's loss.** The same unhappy customer appears in three requests. Ask: if we do the first, what is left of the loss in the second?

The text from the company that maintains SAFe gives advice that deserves a double reading: if you want your work prioritised, make it small and valuable in the eyes of whoever uses it [@mattis2021]. The advice is excellent for the product. It also teaches that declared size is a lever.

There is a cost that falls on one kind of work. Deep maintenance, accessibility, security and research tend to be long and to have losses that are hard to count. The ratio pushes them to the end, cycle after cycle, without anybody having decided to abandon them. The remedy is to keep them out of this queue. Reserve a share of capacity beforehand, as in [aula:alocar], and order what is inside it.

## When not to use the ratio
- **Fewer than five items.** Write out the possible orders and add up, or talk.
- **Everything fits into the same month.** The avoidable wait is small, and the meeting costs more than it does.
- **The list mixes things that do not compete.** If different teams do the items, there are several queues.
- **Risk to people.** Health triage, workplace safety and legal duties have criteria of their own. A clinical deadline is a constraint, not a high score.
- **The decision has already been made.** The formula will lend an air of method, and the next honest use will lose force.
- **Nobody is going to check.** If in three months none of the losses has been measured, the ratio rewards whoever exaggerates best.

# agora
## Exercises, from the warm-up to the proof

::: exercicio 1. The bicycle workshop
A workshop has one mechanic and four bicycles. The delivery one loses £60 a day while it is idle and takes 2 days. The racing one loses £10 and takes 1. The nursery's loses £45 and takes 3. The leisure one loses £5 and takes 1. What is the order, and what does it cost? How much of that can no order avoid?
:::

::: solucao
Ratios: delivery $60/2 = 30$; nursery $45/3 = 15$; racing $10/1 = 10$; leisure $5/1 = 5$. Delivery finishes on day 2, nursery on day 5, racing on day 6 and leisure on day 7. The cost is $120 + 225 + 60 + 35 = 440$ pounds.

The unavoidable part is $60 \times 2 + 45 \times 3 + 10 \times 1 + 5 \times 1 = 270$. The order accounts for 170. If the nursery walks the children in the meantime, its loss in pounds may be zero, and the children's loss is not. That fact has to come up before the division.
:::

::: exercicio 2. Three divisors for the same job
An integration needs 6 weeks of work, which two people from the team of four do in 3. Then it waits 4 weeks for external approval. While the two work on it, the other two cannot make progress on anything, because they depend on the same environment. Which number goes into the divisor? What if the other two could work on something else?
:::

::: solucao
The divisor is 3: for three weeks, nothing else moves. It is not 6, which is effort, nor 7, which is calendar time.

If the other two people can make progress on another item, there are two queues, each with two people. The divisor is still 3 inside that pair's queue. In the other queue, the integration does not appear. The exercise shows that the divisor is not a property of the job. It is a property of the job **in that organisation**. Separating the environments changes the priority of everything without touching a single estimate.
:::

::: exercicio 3. Stop or finish?
A report loses 24 a week and was estimated at 6 weeks. The team has already worked 4 and now says 5 are left. A request arrives that loses 18 and takes 3. Finish or swap? What would you say if the 2 weeks of the plan were left?
:::

::: solucao
With 5 weeks left, the ratio of the report is $24/5 = 4.8$, and that of the request is $18/3 = 6$. Swapping costs $18 \times 3 + 24 \times 8 = 246$. Finishing costs $24 \times 5 + 18 \times 8 = 264$. Swapping wins by 18, if picking the report up again costs nothing. A single week lost in picking it up wipes out the gain, because each extra week on the report costs 24.

If 2 were left, the ratio would be 12, and finishing would win. The 4 weeks spent do not enter either sum. What entered was the **news** that more is left than people thought.
:::

::: exercicio 4. The block and the door
Five requests: L loses 1 and takes 2 weeks, and unlocks M, which loses 30 and takes 3. N loses 16 and takes 2. O loses 9 and takes 1. P loses 4 and takes 4. Find the best order.
:::

::: solucao
The block L, M loses 31 and takes 5: ratio 6.2. The others are O 9, N 8 and P 1. The order is O, N, L, M, P.

They finish in weeks 1, 3, 5, 8 and 12. Cost: $9 + 48 + 5 + 240 + 48 = 350$. Compare with the block at the front: L 2, M 5, O 6, N 8, P 12, which costs $2 + 150 + 54 + 128 + 48 = 382$.

If someone had built the list without the block, L would have a ratio of 0.5 and would come last, and M, the most valuable request, would go out with it at the end: O, N, P, L, M costs $9 + 48 + 28 + 9 + 360 = 454$. The difference of 104 is the price of not asking what M needs.
:::

::: exercicio 5. Prove the version with set-up time
Suppose that every time the team starts a job it loses $s$ weeks getting ready, the same $s$ for all. Does the rule change? And what if the set-up exists only when you change client, and there are two jobs for client X and two for Y?
:::

::: solucao
With $s$ equal for all, each job now occupies $p_j + s$. The problem is the same, with another duration, and the swap proof holds unchanged. The rule uses $w_j/(p_j+s)$. The order **may** change: with $s = 0$, a job with a loss of 6 and one week (6) beats one with a loss of 20 and four weeks (5). With $s = 1$, they become $6/2 = 3$ and $20/5 = 4$, and the order is reversed. Expensive set-up favours large jobs.

With set-up per client, swapping neighbours is no longer local. Swapping two jobs can create or remove a set-up, and that pushes everyone who comes later. The independence that allowed one number per job is gone. With four jobs, there are 24 orders, and testing is the right answer.
:::

::: exercicio 6. What is information about the order worth?
Show that, with two jobs, what you lose by getting the order wrong is $\lvert w_1 p_2 - w_2 p_1 \rvert$. Then use the Kessel Run table to say what a week of discussion between Chainsaw 1 and Jigsaw 1 would be worth.
:::

::: solucao
In the order 1, 2, the cost is $w_1p_1 + w_2(p_1+p_2)$. In the order 2, 1, it is $w_2p_2 + w_1(p_1+p_2)$. The difference is $w_2p_1 - w_1p_2$. Its absolute value is the price of the mistake.

For the pair: $\lvert 483 \times 3 - 456 \times 3 \rvert = 81$ dollars. The whole list loses $1{,}140 + 483 + 456 + 24 = 2{,}103$ dollars a week while nobody is working. A week of discussion would cost 26 times what it could save. Choose either one and start.
:::

## A qualifying case: the Blue Ridge referral centre
::: exercicio 7. Five requests, one team and an audit
The Blue Ridge health consortium is fictional, and all the numbers were invented. One technology team serves nine towns. The losses are in thousands of pounds per week.

- **Single booking system.** Avoids missed appointments: 36, measured in three towns and extended to all nine. Occupies 6 weeks; the team says "between 4 and 12".
- **Clean patient register.** A loss of its own of 3. Occupies 2. The booking system does not work without it, and the person who asked for the booking system did not know that.
- **Dashboard for the health secretary.** 25, according to the secretary's office, with no source. Occupies 2. The secretary chairs the consortium.
- **Alert for abnormal test results.** Today a serious result reaches the surgery two days late. Occupies 1. Nobody wanted to give a value in pounds. It concerns about 15 people a week.
- **Audit report.** No loss until week 9; after that, a grant of 400 is suspended. Occupies 2.

The consultants delivered this queue, using the SAFe score: dashboard, booking, alert, report, register. Write your recommendation on one page. Deal with the order, with what is wrong in the list you received, with what you would change if each doubtful number fell and with who needs to be heard first.
:::

::: solucao A defensible answer, with comments
**What is wrong with the list.** It is impossible: booking comes before the register that holds it up. It puts the report in weeks 10 and 11, after the deadline: dashboard 2, booking 8, alert 9, report 11. And it treats the test-result alert as a request like any other.

**The alert.** It gets no price. It goes first because it occupies one week and deals with a risk to people. The cost of putting it at the front is one week of waiting for all the others: $36 + 3 + 25 = 64$ thousand, if the dashboard's number is true. That value appears in the text, and the clinical lead signs for the urgency. If someone thinks 64 thousand is too much, the conversation is about that, not about a score.

**The block.** Register and booking, together, lose 39. The duration of booking is not 6. With "between 4 and 12", a mean of 7 is reasonable. The block occupies 9, and the ratio is $39/9 = 4.3$.

**The dashboard.** Ratio $25/2 = 12.5$ with the secretary's number. It loses to the block if the true loss is below $4.3 \times 2 = 8.7$, a third of what was claimed. The question to ask: what decision did the secretary's office take last month that the dashboard would have changed?

**The report.** It has to start by week 7. After the alert and the dashboard, the team is at week 3. The whole block finishes at 12 and breaks the deadline. The report has to go in before booking or in the middle of the block.

**The order.** Alert (1), dashboard (3), register (5), report (7), booking (14). Putting the report between the register and booking delays booking by two weeks, at 36 each: 72 thousand to protect 400 thousand. The report finishes at 7, with two weeks of slack. Leaving it to start at 7 would mean interrupting booking in the middle.

**If the numbers fall.** If the dashboard is worth 5, it goes to the end, and the rest moves up two weeks. If booking is worth 20 and not 36, the block falls to 2.6 and still comes before the dashboard at 5, which has 2.5, by very little: it is a tie. If the register can serve three towns sooner, booking can too, and the block splits.

**Another answer that holds up.** Register right after the alert, dashboard after the report. It costs more by the sum with the 25, and it makes sense for someone who refuses to spend two weeks on a number with no source. That person needs to say that they are betting the dashboard is worth less than 9, not that it "is not strategic".

**Who to hear.** The surgeries that receive the late result; the six towns where the booking loss was assumed; the person who will clean the register; the secretary, with the question about the decision, and in private.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Feasibility | repeats the list | sees the register before booking | builds the block and recalculates its ratio |
| Deadline | gives the report a high score | puts it before week 9 | works out the price of the protection and the slack |
| Inputs | accepts 36 and 25 | points out the numbers with no source | says at what value each one changes the order |
| People | hides the alert in the list | takes the alert out of the sum | shows the cost of putting it first and who signs |
| Power | ignores who is in the chair | mentions the conflict | proposes a question the secretary can answer |

## A research project that fits into a term
**Question.** In an organisation that orders requests by WSJF, is the estimated loss per week confirmed after delivery?

**Method.** A retrospective study with every request delivered in a year, and also with those that were refused or dropped off the list. Before looking at the results, record for each request the sentence describing the loss, the estimated value, who estimated it and the source that would confirm it.

**Data.** When the sentence points to a record, such as calls, returns or hours, measure eight weeks before and eight after. When it does not, count that as a result: the share of losses that nobody can check.

**Analysis.** Compare the **orders**, and not only the values. How many pairs would swap places with the measured loss? How much did the difference cost, by the swap formula? Show each request as a point.

**Threats to validity.** What improves after delivery may have improved for another reason; use a longer series when there is one. Requests with a loss that can be measured readily are different from the others. And whoever estimated may influence the measurement, so two people check separately.

**Care.** The report speaks of types of loss, and never of who got it right or wrong. Without that agreement in writing, the next round of estimates will be made to keep a job.

# lembrar
## What is firm and what is a bet
**Firm.** With one team, jobs ready and a constant loss, the ratio gives the best order. It is a theorem, with a half-page proof. The divisor is the time during which the queue stands still. Outside the linear and the exponential families, no score per item is always optimal.

**Well supported.** Finishing what is close to its end shortens the queue. There is theory and one field experiment, in a court, with six people in the treated group.

**A bet.** That using WSJF in a software company improves results. In this search we did not find a study with a comparison group that shows it. We found reports by people who apply it and a proof of concept with four items.

## Open problems, and how to investigate each one
::: aberto How long should you spend learning the loss before ordering?
Dabeen Lee and Milan Vojnovic deal with the case in which the cost of waiting is unknown and appears little by little, while the jobs wait. The policy they analyse starts with a short phase, in which it switches jobs in order to observe, and then commits to the estimated order. They measure regret, which is the difference from someone who knew everything from the start, and show limits that almost meet [@lee2022, p. 1, 4]. **What is missing:** switching is expensive for people, and the team influences what it observes. **How to investigate:** record, in one team, the weekly loss of each waiting request for three months and simulate in which week the order stopped changing. **Threat:** measuring the loss makes people act on it. **What would change the practice:** if the order settles in a week, months of estimating are waste.
:::

::: aberto Does the order survive badly estimated durations?
Benjamin Moseley and colleagues look for policies that stay good when the distributions of durations are imperfect predictions, not the truth [@moseley2025]. We read the abstract. **What is missing:** taking the result to queues in which you cannot interrupt and in which the errors have a direction, because people almost always underestimate. **How to investigate:** redo the queue of a past year with the real durations and calculate what the difference cost. **Threat:** only the jobs that were done are on record.
:::

::: aberto What rule of fairness do people accept in a queue of work?
The studies we read use service queues and students [@zhou2008; @elhaji2017]. In a company, the "place" belongs to a request, and the one waiting is an area with unequal power. **How to investigate:** show the same list to people from different areas, ordered by ratio, by arrival and by ratio with a maximum date, and ask them to choose before they know where their own request ended up. **Threat:** choosing in a questionnaire is not the same as losing your turn. **What would change the conclusion:** if the maximum date is accepted by almost everyone, it is worth the price it costs.
:::

## What would make this lesson change its mind
**"Divide by the occupied time."** The rule assumes that the team stops for one job at a time. In teams that work well with two items in parallel, for want of tasks that can be shared, occupied time is hard to define, and the order of starting matters less than the limit on open items.

**"Take the obligation out of the sum."** This assumes that the date is real. If the fine is small and negotiable, it is a cost like the others, and the law becomes a step that enters the total. Whoever decides that is the legal department.

**"Estimate in money when you can."** If a study showed that scores and pounds lead to the same order in your area, scores would be the right choice, because they cost less.

## Take this to Monday
Take your team's current list and ask five questions about the first three items:

1. What loss stops on the day after delivery? Complete the sentence with a quantity.
2. For how many weeks does nobody else move forward because of this item?
3. What has to exist first, and where is that on the list?
4. Who loses by the position of the last item, and does that person know?
5. If we swapped the first and the second, how much would it cost?

The fifth question tends to surprise. If the answer is "almost nothing", the discussion can end, and the work can begin. How to tell whether the difference is real is in the next lesson, [aula:wsjfconta].
